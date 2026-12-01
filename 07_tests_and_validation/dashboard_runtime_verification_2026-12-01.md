# VELOOP Rewards — Dashboard Runtime Verification

**Verification date:** 1 December 2026  
**Environment:** Streamlit dashboard connected to Neon-hosted PostgreSQL  
**Database schema:** `veloop`  
**Data classification:** SIMULATED DATA — CREATED FOR ANALYTICAL TESTING

## 1. Scope and method

The dashboard was opened and tested interactively by the project owner. The results below record the owner's direct confirmation during the verification session. This is manual runtime evidence, not an automated browser test or an independent reproduction by the reviewer.

## 2. Dashboard navigation and connection

| Check | Result |
|---|---|
| Neon PostgreSQL connection indicator | PASS — displayed as Connected |
| Data source indicator | PASS — displayed as PostgreSQL |
| Overview section | PASS — owner confirmed all seven sections work |
| User Analytics section | PASS |
| Earning & Rewards section | PASS |
| Wallet & Withdrawal section | PASS |
| Referral & Virality section | PASS |
| Feature & Engagement section | PASS |
| Data Quality & Audit section | PASS |
| Dashboard refresh/load | PASS — owner confirmed no errors |

## 3. Interactive functionality

| Test | Result | Verification note |
|---|---|---|
| Date-range filter changes | PASS | Owner changed the date range; dashboard values updated as expected |
| Date-range reset | PASS | Owner confirmed original range and values could be restored |
| Charts render | PASS | Owner confirmed charts displayed correctly across the sections |
| Chart hover tooltips | PASS | Owner confirmed tooltips worked |
| Charts respond to date filter | PASS | Owner confirmed relevant chart values updated |
| CSV export | PASS | Owner confirmed download and file opening |
| Excel export | PASS | Owner confirmed download and file opening |
| Refresh and error handling | PASS | Owner confirmed dashboard loaded without errors |
| PostgreSQL connection after refresh | PASS | Owner confirmed Connected status remained visible |

## 4. Previously verified data and reconciliation checks

The following database checks were established during the project's Neon PostgreSQL audit and are recorded here as the current project verification context:

| Check | Result |
|---|---:|
| Users | 1,000 |
| Sessions | 7,913 |
| Feature events | 35,704 |
| Daily activity rows | 6,667 |
| Wallet accounts | 2,001 |
| Wallet ledger rows | 2,680 |
| Withdrawal rows | 180 |
| Structured referral relationship rows | 250 |
| Task activity rows | 0 |
| Milestone rows | 0 |
| Event validation tests | 144 passed |
| Unbalanced wallet ledger transactions | 0 |
| Wallet account balance mismatches | 0 |
| Daily activity task-count exceptions | 423 rows / 315 users / 519 excess completions |

The task-count exceptions remain documented data-quality exceptions; they were not silently corrected. Empty task-activity and milestone tables must not be represented as populated. All underlying records are simulated test data.

## 5. Evidence assets

The repository already contains analytical chart images under `08_evidence_charts/`. These are chart artifacts and are not substitutes for screenshots of the live dashboard UI.

The owner previously supplied screenshots of all seven dashboard sections in the ChatGPT project conversation. Those screenshots have **not** been uploaded as image files by this GitHub update. To make the visual evidence independently reviewable from the repository, add the actual screenshot files to:

```
07_tests_and_validation/evidence/dashboard/
```

Recommended filenames:

- `01_overview.png`
- `02_user_analytics.png`
- `03_earning_rewards.png`
- `04_wallet_withdrawal.png`
- `05_referral_virality.png`
- `06_feature_engagement.png`
- `07_data_quality_audit.png`
- `08_date_filter_test.png`
- `09_export_test.png`
- `10_neon_connection.png`

Do not use this report as a claim that those image files are already present.

## 6. Verification conclusion

**Dashboard interactive functionality: PASS based on owner-confirmed manual testing.**

Date filters, charts/tooltips, CSV/Excel exports, dashboard refresh, PostgreSQL connection display, and all seven dashboard sections were confirmed working by the owner on 1 December 2026.

**Evidence status:** written test record committed; dashboard screenshot files still need to be added to the repository for visual evidence.

**Deployment status:** this report does not independently verify public availability, uptime, or a public health check.
