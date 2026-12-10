"""Generate the SYNTHETIC branch-operations database (seed 7) and CSV exports."""
import random, sqlite3, csv, datetime as dt, math, os
random.seed(7)
D0, D1 = dt.date(2025,1,1), dt.date(2025,12,31)
BR = [  # name, state, opened, cash accuracy, complaint speed (mean hrs), kyc issue prob
 ("Guwahati","Assam",2004,0.97,22,0.07),("Dibrugarh","Assam",2009,0.96,28,0.09),
 ("Silchar","Assam",2007,0.95,30,0.10),("Hailakandi","Assam",2012,0.93,38,0.12),
 ("Jorhat","Assam",2010,0.92,34,0.11),("Karimganj","Assam",2015,0.88,55,0.20)]
con=sqlite3.connect("branch_ops.db"); con.executescript(open("sql/01_schema.sql").read())
iso=lambda d:d.isoformat()
for i,(n,s,o,*_) in enumerate(BR,1): con.execute("INSERT INTO branches VALUES(?,?,?,?)",(i,n,s,o))
emps=[]; eid=1
for b in range(1,7):
    for role,k in [("Branch Manager",1),("Relationship Manager",2),("Teller",3),("Cash Officer",2)]:
        for _ in range(k):
            con.execute("INSERT INTO employees VALUES(?,?,?,?)",(eid,b,role,iso(dt.date(2016+random.randint(0,8),random.randint(1,12),random.randint(1,28)))))
            emps.append((eid,b,role)); eid+=1
cash_by_branch={b:[e for e,bb,r in emps if bb==b and r=="Cash Officer"] for b in range(1,7)}
BAD_OFFICER=cash_by_branch[6][0]            # one officer at Karimganj makes far more errors
# customers / accounts
cid=1; aid=1; accts=[]
for b in range(1,7):
    for _ in range(260):
        seg=random.choices(["Retail","SME","Senior Citizen"],[0.62,0.18,0.20])[0]
        kp=BR[b-1][5]; r=random.random()
        kyc="Verified" if r>kp else random.choice(["Pending","Expired"])
        jd=D0-dt.timedelta(days=random.randint(30,3000))
        con.execute("INSERT INTO customers VALUES(?,?,?,?,?)",(cid,b,seg,iso(jd),kyc))
        for _ in range(random.choices([1,2,3],[0.55,0.35,0.10])[0]):
            t=random.choices(["Savings","Current","Fixed Deposit","Recurring Deposit"],[0.55,0.18,0.17,0.10])[0]
            if seg=="SME": t=random.choices(["Current","Savings","Fixed Deposit"],[0.6,0.25,0.15])[0]
            base={"Savings":45000,"Current":180000,"Fixed Deposit":300000,"Recurring Deposit":60000}[t]
            bal=round(random.lognormvariate(math.log(base),0.9),2)
            if seg=="Senior Citizen" and t=="Fixed Deposit": bal*=1.6
            con.execute("INSERT INTO accounts VALUES(?,?,?,?,?)",(aid,cid,t,iso(jd+dt.timedelta(days=random.randint(0,400))),round(bal,2)))
            accts.append((aid,cid,t,bal)); aid+=1
        cid+=1
# transactions: ~15% of accounts go dormant (no txns after mid-Sep)
tid=1; rows=[]
for a,c,t,bal in accts:
    if t in("Fixed Deposit","Recurring Deposit") and random.random()<0.7: n=random.randint(0,3)
    else: n=random.randint(8,40)
    dormant=random.random()<0.15
    last=dt.date(2025,9,15) if dormant else D1
    span=(last-D0).days
    for _ in range(n):
        d=D0+dt.timedelta(days=random.randint(0,span))
        ch=random.choices(["Branch","ATM","UPI","Net Banking"],[0.20,0.22,0.43,0.15])[0]
        tt=random.choices(["Deposit","Withdrawal","Transfer","Bill Payment"],[0.22,0.28,0.35,0.15])[0]
        amt=round(random.lognormvariate(math.log(2500 if ch in("UPI","ATM") else 12000),1.0),2)
        rows.append((tid,a,iso(d),tt,ch,amt)); tid+=1
dups=random.sample(rows,12)                          # injected data-quality issue: duplicate rows
for r in dups: rows.append((tid,)+r[1:]); tid+=1
con.executemany("INSERT INTO transactions VALUES(?,?,?,?,?,?)",rows)
# daily cash reconciliation (Mon-Sat)
rid=1; d=D0
while d<=D1:
    if d.weekday()<6:
        for b in range(1,7):
            e=random.choice(cash_by_branch[b]); acc=BR[b-1][3]
            if e==BAD_OFFICER: acc=0.74
            tx=random.randint(180,520); cash=round(tx*random.uniform(3800,6200),-2)
            v=0 if random.random()<acc else random.choice([-1,1])*random.choice([100,200,500,500,1000,2000,5000])
            con.execute("INSERT INTO daily_cash_recon VALUES(?,?,?,?,?,?)",(rid,b,e,iso(d),cash,v)); rid+=1
    d+=dt.timedelta(days=1)
# complaints
CATS=[("Account Service",30),("ATM / Card",24),("UPI / Net Banking",20),("Cash Handling",10),("Loan Enquiry",8),("Staff Behaviour",8)]
cust=con.execute("SELECT customer_id,branch_id FROM customers").fetchall()
pid=1; crow=[]
for _ in range(1400):
    c,b=random.choice(cust)
    cat=random.choices([x for x,_ in CATS],[w for _,w in CATS])[0]
    pr=random.choices(["Low","Medium","High"],[0.45,0.40,0.15])[0]
    lg=dt.datetime.combine(D0+dt.timedelta(days=random.randint(0,360)),dt.time(random.randint(9,17),random.randint(0,59)))
    mean=BR[b-1][4]*(1.35 if cat in("ATM / Card","Cash Handling") else 1.0)*(0.7 if pr=="High" else 1.0)
    hrs=random.lognormvariate(math.log(mean),0.55)
    open_=(lg.date()>dt.date(2025,12,10) and True) or random.random()<0.03
    if open_: res=None; st="Open"; sat=None
    else:
        res=lg+dt.timedelta(hours=hrs); st="Resolved"
        sat=max(1,min(5,round(5-hrs/28+random.gauss(0,0.7)))) 
    crow.append([pid,c,b,cat,pr,lg.strftime("%Y-%m-%d %H:%M"),res.strftime("%Y-%m-%d %H:%M") if res else None,st,sat]); pid+=1
for r in random.sample(crow,6):                       # injected: resolved BEFORE logged
    lg=dt.datetime.strptime(r[5],"%Y-%m-%d %H:%M"); r[6]=(lg-dt.timedelta(hours=random.randint(2,30))).strftime("%Y-%m-%d %H:%M"); r[7]="Resolved"; r[8]=r[8] or 3
for r in random.sample([x for x in crow if x[7]=="Resolved"],9):  # injected: Resolved but no timestamp
    r[6]=None
con.executemany("INSERT INTO complaints VALUES(?,?,?,?,?,?,?,?,?)",crow)
con.commit()
os.makedirs("data",exist_ok=True)
for t in ["branches","employees","customers","accounts","transactions","daily_cash_recon","complaints"]:
    cur=con.execute(f"SELECT * FROM {t}"); 
    with open(f"data/{t}.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow([x[0] for x in cur.description]); w.writerows(cur)
    print(t,con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
print("bad officer emp_id:",BAD_OFFICER)
