"""Run every SQL file in order against branch_ops.db and write results.md (first 12 rows of each result)."""
import sqlite3, re, glob
con=sqlite3.connect("branch_ops.db"); out=[]
def stmts(sql):
    parts=[];buf=[];title=None
    for line in sql.splitlines():
        buf.append(line)
        if line.strip().endswith(";"):
            s="\n".join(buf).strip(); buf=[]; parts.append(s)
    return parts
for f in sorted(glob.glob("sql/0[2-4]*.sql")):
    out.append(f"\n# {f}\n")
    for s in stmts(open(f).read()):
        m=re.search(r"^-- ((?:Q|S|DQ)\d+\.[^\n]*)",s,re.M)
        body="\n".join(l for l in s.splitlines() if not l.strip().startswith("--")).strip()
        if not body: continue
        cur=con.execute(body)
        if cur.description is None: con.commit(); continue
        rows=cur.fetchall(); cols=[d[0] for d in cur.description]
        out.append(f"\n## {m.group(1) if m else body[:60]}\n")
        out.append("| "+" | ".join(cols)+" |\n|"+"---|"*len(cols)+"\n")
        for r in rows[:12]: out.append("| "+" | ".join("" if v is None else str(v) for v in r)+" |\n")
con.commit(); open("results.md","w").write("".join(out)); print("".join(out))
