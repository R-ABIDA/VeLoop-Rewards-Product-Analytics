# Synthetic Referral Relationship Test Dataset

**SIMULATED DATA — CREATED FOR ANALYTICAL TESTING.**

This fabricated QA fixture exercises the referral relationship model and dashboard. It is not a reconstruction of actual VELOOP referrals and must not be presented as real customer acquisition, conversion, or reward activity.

## Contents

- 250 synthetic relationship rows and 250 unique referral IDs.
- Referrer and referee IDs reference existing simulated users from `01_raw_data/users_import_ready.csv`.
- Status distribution: 50 Link_Created, 50 Invite_Sent, 60 Registered, 50 Activated, 40 Reward_Disbursed.
- Registered-or-later records include a referee user ID; pre-registration states leave it NULL.
- Only Reward_Disbursed rows carry a simulated reward credit of 100 XP.
- Referrer registration precedes referral creation; referee registration occurs at or after the relationship creation timestamp.

## Expected QA results

| Check | Expected |
|---|---:|
| Relationships | 250 |
| Distinct referral IDs | 250 |
| Invites sent or beyond | 200 |
| Registered referees | 150 |
| Activated referees | 90 |
| Rewards marked disbursed | 40 |
| Signup conversion | 60.0% |
| Activation / registered | 60.0% |

These are fixture expectations, not business KPIs. The CSV supports dashboard file-fallback QA. For PostgreSQL QA, review and execute `03_analysis_and_models/sql/07_seed_synthetic_referral_test_data.sql` only in the intended TEST database after confirming that the referenced users exist. The SQL seed is idempotent by referral_id and does not overwrite existing records.
