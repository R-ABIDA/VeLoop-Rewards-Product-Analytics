# VELOOP Rewards — Executive Presentation Update Notes

**Update date:** 1 December 2026  
**Purpose:** Content update notes for the existing `VELOOP_Rewards_Executive_Presentation.pptx`.

This file records the latest verified status to incorporate when refreshing the PowerPoint deck. The binary PPTX itself has not been edited by this commit. The source Markdown and these update notes are the editable content references; the PDF/PPTX exports still need regeneration and review.

## Recommended slide update: Dashboard verification

**Title:** Dashboard Runtime Verification

- Seven dashboard sections manually checked and confirmed working by the project owner.
- Neon PostgreSQL displayed as Connected; dashboard data source displayed as PostgreSQL.
- Date-range filters and reset behaviour passed.
- Charts and hover tooltips passed.
- Relevant charts updated after date-filter changes.
- CSV and Excel exports downloaded and opened correctly.
- Dashboard refresh/load completed without errors.

**Evidence boundary:** These results are owner-confirmed manual checks from the 1 December 2026 verification session, not an independent automated browser test or an uptime guarantee.

Detailed record: [Dashboard Runtime Verification](../07_tests_and_validation/dashboard_runtime_verification_2026-12-01.md).

## Recommended slide update: Data audit and reconciliation

| Measure | Audited result |
|---|---:|
| Users | 1,000 |
| Sessions | 7,913 |
| Feature events | 35,704 |
| Daily activity rows | 6,667 |
| Wallet accounts | 2,001 |
| Wallet ledger entries | 2,680 |
| Withdrawals | 180 |
| Referral relationship fixture rows | 250 |
| Event validation tests passed | 144 |
| Unbalanced wallet ledger transactions | 0 |
| Wallet account balance mismatches | 0 |
| Daily activity task-count exceptions | 423 |

All source and transaction data is simulated analytical test data. The 423 task-count exceptions remain documented; they were not silently corrected. PostgreSQL task_activity and milestones were empty in the audited snapshot, so metrics dependent on those tables must remain unavailable.

## Recommended slide update: Public deployment access

- Public Streamlit URL opened successfully in an incognito/private browser without signing in on 1 December 2026.
- This confirms point-in-time public access only; it is not an uptime guarantee or independent health-monitoring result.

## Recommended slide update: Verification status and limitations

**Passed in the tested session**
- Dashboard navigation across seven sections
- Neon PostgreSQL connection display
- Date filtering and reset
- Charts and tooltips
- CSV/Excel export
- Refresh/load without errors
- Wallet ledger balancing and account-balance reconciliation in the audited database snapshot

**Still requires separate evidence**
- Actual dashboard UI screenshots committed to the GitHub evidence folder
- Public deployment health/availability over time (incognito access was confirmed once; recurring monitoring is not established)
- Full independent automated browser testing
- File-fallback dashboard mode
- Production payment settlement and real-world referral conversion (not implemented/verified)

## Required integrity statement

**SIMULATED DATA — CREATED FOR ANALYTICAL TESTING**

Do not describe simulated wallet balances or withdrawals as real money/payouts, referral fixtures as real customer conversions, or a successful manual session as a guarantee of continuous public uptime.
