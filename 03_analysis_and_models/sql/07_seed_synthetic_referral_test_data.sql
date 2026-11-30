-- VELOOP REWARDS — SYNTHETIC REFERRAL RELATIONSHIP TEST SEED
-- SIMULATED DATA — CREATED FOR ANALYTICAL TESTING. Not actual VELOOP referral activity.
-- Run only in a TEST database after confirming veloop.users is loaded.
-- Inserts 250 relationships using existing simulated users. Safe to rerun by referral_id.
BEGIN;

WITH ranked_users AS (
    SELECT
        user_id,
        referral_code,
        registration_datetime,
        ROW_NUMBER() OVER (ORDER BY user_id) AS rn
    FROM veloop.users
),
fixture AS (
    SELECT
        gs AS seq,
        referrer.user_id AS referrer_user_id,
        referee.user_id AS referee_user_id,
        referrer.referral_code,
        GREATEST(referrer.registration_datetime, referee.registration_datetime)
            - INTERVAL '1 day' AS created_at,
        CASE
            WHEN gs <= 50 THEN 'Link_Created'
            WHEN gs <= 100 THEN 'Invite_Sent'
            WHEN gs <= 160 THEN 'Registered'
            WHEN gs <= 210 THEN 'Activated'
            ELSE 'Reward_Disbursed'
        END AS status,
        CASE
            WHEN gs <= 100 THEN NULL
            ELSE GREATEST(referrer.registration_datetime, referee.registration_datetime)
        END AS registered_at,
        CASE
            WHEN gs <= 160 THEN NULL
            ELSE GREATEST(referrer.registration_datetime, referee.registration_datetime)
                 + INTERVAL '1 day'
        END AS activated_at
    FROM generate_series(1, 250) AS gs
    JOIN ranked_users AS referrer ON referrer.rn = gs
    JOIN ranked_users AS referee ON referee.rn = gs + 750
)
INSERT INTO veloop.referrals (
    referral_id, referrer_user_id, referee_user_id, referral_code,
    channel, status, created_at, registered_at, activated_at,
    reward_xp_credited
)
SELECT
    'SYN-REF-' || LPAD(seq::text, 4, '0'),
    referrer_user_id,
    CASE WHEN status IN ('Registered', 'Activated', 'Reward_Disbursed')
         THEN referee_user_id ELSE NULL END,
    referral_code,
    (ARRAY['In-App Share', 'WhatsApp', 'Telegram', 'Social Media'])
        [((seq - 1) % 4) + 1],
    status,
    created_at,
    registered_at,
    activated_at,
    CASE WHEN status = 'Reward_Disbursed' THEN 100 ELSE 0 END
FROM fixture
ON CONFLICT (referral_id) DO NOTHING;

COMMIT;

-- Expected fixture totals after a clean insert:
-- 250 relationships; 200 invite-sent-or-later; 150 registered;
-- 90 activated; 40 marked reward-disbursed.
-- These are synthetic QA metrics, not real business results.
