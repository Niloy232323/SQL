# Branch Operations & Customer Service Analytics (SQL Project)

A relational-database project that uses SQL to answer operational questions for a six-branch bank: how accurate is cash handling, how fast are complaints resolved, where is KYC risk concentrated, and which branches need attention first.

> **All data is synthetic.** It was generated with a fixed random seed (`generate_data.py`, seed 7) and is not from any real bank. Branch names are real towns only to make the scenario relatable.

## Database design (7 tables)
```
branches ─┬─< employees
          ├─< customers ─┬─< accounts ──< transactions
          │              └─< complaints
          ├─< daily_cash_recon  (also references employees)
          └─< complaints
```
| Table | Rows | Description |
|---|---|---|
| branches | 6 | Branch master |
| employees | 48 | Staff by branch and role |
| customers | 1,560 | Segment (Retail / SME / Senior Citizen) and KYC status |
| accounts | 2,395 | Savings, Current, Fixed and Recurring Deposits with balances |
| transactions | 48,873 | 2025 transactions by type and channel (UPI, ATM, Net Banking, Branch) |
| daily_cash_recon | 1,878 | One row per branch per working day with cash handled and variance |
| complaints | 1,400 | Category, priority, logged / resolved times, satisfaction score |

## How to run
1. Install SQLite (or use **DB Browser for SQLite**, free). Open `branch_ops.db`, which is already loaded.
2. Or rebuild from scratch: `python generate_data.py` then `python run_all.py` (Python 3, no extra packages).
3. Run the files in `sql/` in order: `01_schema` → `02_data_quality` → `03_analysis` → `04_scorecard_views_indexes`.
4. `results.md` shows the output of every query.

## What the SQL covers
- **Schema design:** primary and foreign keys, CHECK constraints, indexes, `EXPLAIN QUERY PLAN`.
- **Data quality (7 checks):** orphan keys, bad amounts, duplicates, impossible timestamps, with clean **views** so bad rows are excluded without deleting them.
- **Analysis (17 queries):** multi-table JOINs, GROUP BY / HAVING, CASE bucketing, CTEs, subqueries, window functions (`LAG`, `RANK`, `ROW_NUMBER`, `NTILE`, rolling `SUM` frame) and a gaps-and-islands streak query.
- **KPI views:** `v_branch_scorecard` and a composite risk rank.

## Data-quality issues found and handled
The generator deliberately includes dirty rows, as real data would have: **12 duplicate transactions**, **6 complaints resolved before they were logged**, and **9 complaints marked Resolved with no resolution time**. The clean views remove them, so analysis uses 48,861 transactions and 1,385 complaints.

## Key findings (on the synthetic data)
1. **Karimganj is the weakest branch on every measure.** Cash accuracy is 84.7% (best: Guwahati 98.4%), 66.8% of complaints breach the 48-hour SLA (Guwahati: 9.2%), and 19.2% of customers have pending or expired KYC. It ranks last on the composite scorecard (Q4, Q9, S2).
2. **One cash officer drives much of Karimganj's problem.** Employee 47 had a variance on 18.8% of 165 duty days, against 1.9%–9.5% for the top-ranked officers at other branches. Targeted coaching is a better first step than a branch-wide fix (Q5).
3. **Speed drives satisfaction.** Average satisfaction falls from 4.29 for complaints closed within 24 hours to 1.70 for those over 72 hours (Q10).
4. **Cash Handling and ATM / Card complaints are the slowest to resolve**, with SLA breach rates of 41.1% and 38.8% against about 25–28% for other categories (Q8).
5. **Most KYC exposure by value sits in Karimganj:** 6 high-balance customers with pending or expired KYC hold about ₹1.4 crore (Q12).
6. **Value is concentrated:** the top 10% of customers generate 25% of transaction value, and the top 30% generate about 56% (Q15).
7. **Cash variance and cash-handling complaints do not line up cleanly.** Karimganj has the most variance days (48) and the most cash complaints (35), but Guwahati and Dibrugarh have few variance days yet 22–23 cash complaints each (Q16). I would investigate before assuming a link.

## Limitations (read before presenting)
- The data is simulated, so findings describe the simulation, not a real bank. Branch differences were built in by design; the project demonstrates **method**, not discoveries.
- The decline in transaction value from September (Q2) and the dormant-account counts (Q14) come from how the generator creates inactive accounts, so do not present them as business trends.
- Channel mix (Q3) is nearly identical across branches by construction.
- The 48-hour SLA and ₹5 lakh KYC threshold are assumptions I chose.

## Tools
SQLite (SQL), Python (data generation), Markdown
