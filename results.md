
# sql/02_data_quality.sql

## DQ1. Orphan accounts (account without a customer)
| orphan_accounts |
|---|
| 0 |

## DQ2. Non-positive transaction amounts
| bad_amounts |
|---|
| 0 |

## DQ3. Duplicate transactions (same account, date, type, channel, amount)
| duplicate_groups | extra_rows |
|---|---|
| 12 | 12 |

## DQ4. Complaints resolved before they were logged
| resolved_before_logged |
|---|
| 6 |

## DQ5. Complaints marked Resolved with no resolution time
| resolved_without_timestamp |
|---|
| 9 |

## DQ6. Complaint branch differs from the customer's home branch
| branch_mismatch |
|---|
| 0 |

## DQ7. Rows removed by the clean views
| txn_rows_removed | complaint_rows_removed |
|---|---|
| 12 | 15 |

# sql/03_analysis.sql

## Q1. Customer, account and balance footprint by branch
| branch_name | customers | accounts | balance_crore |
|---|---|---|---|
| Guwahati | 260 | 388 | 7.84 |
| Hailakandi | 260 | 389 | 7.59 |
| Karimganj | 260 | 403 | 7.58 |
| Jorhat | 260 | 406 | 7.14 |
| Silchar | 260 | 405 | 7.09 |
| Dibrugarh | 260 | 404 | 7.07 |

## Q2. Monthly transaction value with month-over-month growth (LAG)
| ym | txns | value_mn | mom_growth_pct |
|---|---|---|---|
| 2025-01 | 4490 | 42.35 |  |
| 2025-02 | 4070 | 39.18 | -7.5 |
| 2025-03 | 4357 | 42.54 | 8.6 |
| 2025-04 | 4230 | 42.03 | -1.2 |
| 2025-05 | 4368 | 39.77 | -5.4 |
| 2025-06 | 4303 | 40.59 | 2.1 |
| 2025-07 | 4430 | 42.65 | 5.1 |
| 2025-08 | 4362 | 41.62 | -2.4 |
| 2025-09 | 3879 | 36.83 | -11.5 |
| 2025-10 | 3514 | 35.47 | -3.7 |
| 2025-11 | 3381 | 31.82 | -10.3 |
| 2025-12 | 3477 | 31.39 | -1.4 |

## Q3. Channel mix by branch (% of transactions)
| branch_name | upi_pct | atm_pct | netbanking_pct | branch_pct |
|---|---|---|---|---|
| Silchar | 43.0 | 21.6 | 14.7 | 20.7 |
| Karimganj | 42.9 | 22.3 | 14.3 | 20.5 |
| Guwahati | 42.4 | 21.9 | 15.2 | 20.5 |
| Hailakandi | 43.9 | 21.6 | 14.9 | 19.7 |
| Dibrugarh | 43.0 | 22.5 | 15.0 | 19.5 |
| Jorhat | 42.6 | 22.5 | 15.6 | 19.3 |

## Q4. Cash accuracy and variance rate by branch
| branch_name | days | cash_accuracy_pct | abs_variance_inr | variance_rate_pct |
|---|---|---|---|---|
| Karimganj | 313 | 84.7 | 40900.0 | 0.0076 |
| Hailakandi | 313 | 92.3 | 13000.0 | 0.0024 |
| Jorhat | 313 | 92.7 | 32400.0 | 0.0059 |
| Silchar | 313 | 94.9 | 10600.0 | 0.0019 |
| Dibrugarh | 313 | 98.1 | 6200.0 | 0.0011 |
| Guwahati | 313 | 98.4 | 2700.0 | 0.0005 |

## Q5. Cash officers ranked by error rate within their branch (RANK) – who needs coaching?
| branch_name | emp_id | days_on_duty | error_rate_pct | rank_in_branch |
|---|---|---|---|---|
| Karimganj | 47 | 165 | 18.8 | 1 |
| Jorhat | 39 | 148 | 9.5 | 1 |
| Hailakandi | 32 | 168 | 8.3 | 1 |
| Silchar | 24 | 160 | 5.6 | 1 |
| Dibrugarh | 16 | 154 | 3.2 | 1 |
| Guwahati | 7 | 155 | 1.9 | 1 |

## Q6. Longest streaks of consecutive reconciliation days with a variance (gaps-and-islands)
| branch_name | start_date | end_date | streak_days |
|---|---|---|---|
| Jorhat | 2025-07-09 | 2025-07-11 | 3 |
| Karimganj | 2025-07-26 | 2025-07-29 | 3 |
| Hailakandi | 2025-01-13 | 2025-01-14 | 2 |
| Hailakandi | 2025-03-10 | 2025-03-11 | 2 |
| Karimganj | 2025-06-23 | 2025-06-24 | 2 |
| Karimganj | 2025-11-03 | 2025-11-04 | 2 |
| Karimganj | 2025-11-21 | 2025-11-22 | 2 |
| Guwahati | 2025-01-01 | 2025-01-01 | 1 |

## Q7. Worst rolling 7-day absolute variance per branch (window frame)
| branch_name | worst_7day_variance_inr | week_ending |
|---|---|---|
| Karimganj | 7100.0 | 2025-11-04 |
| Jorhat | 6200.0 | 2025-07-14 |
| Dibrugarh | 5000.0 | 2025-08-04 |
| Hailakandi | 3000.0 | 2025-01-14 |
| Silchar | 2500.0 | 2025-08-11 |
| Guwahati | 1000.0 | 2025-06-30 |

## Q8. Complaint volume, resolution time and SLA breach (>48h) by category
| category | complaints | avg_hours | sla_breach_pct |
|---|---|---|---|
| Cash Handling | 124 | 56.9 | 41.1 |
| ATM / Card | 286 | 50.6 | 38.8 |
| UPI / Net Banking | 235 | 43.2 | 28.5 |
| Loan Enquiry | 104 | 42.6 | 26.0 |
| Account Service | 413 | 40.7 | 25.9 |
| Staff Behaviour | 103 | 41.7 | 25.2 |

## Q9. Branch complaint performance incl. open backlog
| branch_name | complaints | avg_hours | sla_breach_pct | open_backlog | avg_satisfaction |
|---|---|---|---|---|---|
| Karimganj | 249 | 74.2 | 66.8 | 17 | 2.63 |
| Hailakandi | 239 | 50.9 | 34.4 | 24 | 3.27 |
| Jorhat | 202 | 44.4 | 29.6 | 13 | 3.41 |
| Silchar | 236 | 38.0 | 24.3 | 22 | 3.57 |
| Dibrugarh | 230 | 33.3 | 15.9 | 22 | 3.8 |
| Guwahati | 229 | 27.2 | 9.2 | 22 | 3.96 |

## Q10. Does faster resolution mean happier customers? (bucketing with CASE)
| speed_bucket | complaints | avg_satisfaction |
|---|---|---|
| 1) up to 24h | 324 | 4.29 |
| 2) 24-48h | 552 | 3.72 |
| 3) 48-72h | 198 | 2.85 |
| 4) over 72h | 191 | 1.7 |

## Q11. Top complaint category in every branch (RANK + CTE)
| branch_name | category | n |
|---|---|---|
| Dibrugarh | Account Service | 71 |
| Guwahati | Account Service | 70 |
| Hailakandi | Account Service | 73 |
| Jorhat | Account Service | 71 |
| Karimganj | Account Service | 78 |
| Silchar | Account Service | 79 |

## Q12. KYC risk: high-balance customers with Pending/Expired KYC, by branch
| branch_name | risky_customers | balance_lakh |
|---|---|---|
| Jorhat | 8 | 76.8 |
| Karimganj | 6 | 139.8 |
| Hailakandi | 5 | 60.4 |
| Guwahati | 5 | 35.2 |
| Silchar | 4 | 35.1 |
| Dibrugarh | 1 | 6.4 |

## Q13. Segment profile: accounts per customer and average balance
| segment | customers | accounts_per_customer | avg_account_balance |
|---|---|---|---|
| SME | 275 | 1.52 | 226097.0 |
| Senior Citizen | 298 | 1.46 | 202158.0 |
| Retail | 987 | 1.56 | 169024.0 |

## Q14. Dormant accounts: no transaction in the last 90 days of the data (LEFT JOIN + scalar subquery)
| account_type | dormant_accounts | idle_balance_lakh |
|---|---|---|
| Current | 87 | 177.4 |
| Savings | 199 | 124.3 |

## Q15. Customer value concentration: share of transaction value from the top 10% of customers (NTILE)
| decile | customers | share_of_value_pct |
|---|---|---|
| 1 | 152 | 25.0 |
| 2 | 152 | 17.0 |
| 3 | 152 | 13.7 |
| 4 | 152 | 11.5 |
| 5 | 152 | 9.6 |
| 6 | 152 | 8.1 |
| 7 | 152 | 6.5 |
| 8 | 151 | 4.8 |
| 9 | 151 | 3.1 |
| 10 | 151 | 0.7 |

## Q16. Do branches with more cash variance get more cash-handling complaints?
| branch_name | variance_days | cash_complaints |
|---|---|---|
| Karimganj | 48 | 35 |
| Hailakandi | 24 | 22 |
| Jorhat | 23 | 20 |
| Silchar | 16 | 13 |
| Dibrugarh | 6 | 22 |
| Guwahati | 5 | 23 |

## Q17. Month where each branch had its worst SLA breach rate (ROW_NUMBER)
| branch_name | ym | breach_pct | complaints |
|---|---|---|---|
| Karimganj | 2025-03 | 87.0 | 23 |
| Hailakandi | 2025-02 | 50.0 | 16 |
| Jorhat | 2025-03 | 42.9 | 21 |
| Silchar | 2025-11 | 30.8 | 26 |
| Dibrugarh | 2025-02 | 29.4 | 17 |
| Guwahati | 2025-08 | 19.0 | 21 |

# sql/04_scorecard_views_indexes.sql

## S1. Branch scorecard
| branch_name | cash_accuracy_pct | sla_breach_pct | avg_satisfaction | kyc_issue_pct |
|---|---|---|---|---|
| Guwahati | 98.4 | 9.2 | 3.96 | 10.0 |
| Dibrugarh | 98.1 | 15.9 | 3.8 | 7.7 |
| Silchar | 94.9 | 24.3 | 3.57 | 10.0 |
| Jorhat | 92.7 | 29.6 | 3.41 | 13.8 |
| Hailakandi | 92.3 | 34.4 | 3.27 | 12.7 |
| Karimganj | 84.7 | 66.8 | 2.63 | 19.2 |

## S2. Composite risk rank: average of the ranks on 3 risk measures (1 = healthiest)
| branch_name | r_cash | r_sla | r_kyc | avg_rank |
|---|---|---|---|---|
| Guwahati | 1 | 1 | 2 | 1.33 |
| Dibrugarh | 2 | 2 | 1 | 1.67 |
| Silchar | 3 | 3 | 2 | 2.67 |
| Jorhat | 4 | 4 | 5 | 4.33 |
| Hailakandi | 5 | 5 | 4 | 4.67 |
| Karimganj | 6 | 6 | 6 | 6.0 |

## S3. Query plan: shows the index is used
| id | parent | notused | detail |
|---|---|---|---|
| 3 | 0 | 0 | SEARCH transactions USING INDEX idx_txn_account_date (account_id=? AND txn_date>?) |
