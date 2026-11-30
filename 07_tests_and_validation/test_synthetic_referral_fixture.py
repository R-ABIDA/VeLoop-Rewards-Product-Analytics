"""QA checks for the synthetic referral relationship fixture (not business data)."""
import csv
import unittest
from pathlib import Path


class SyntheticReferralFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "02_processed_data" / "referrals.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_fixture_has_250_unique_relationship_ids(self):
        self.assertEqual(len(self.rows), 250)
        ids = [row["referral_id"] for row in self.rows]
        self.assertEqual(len(ids), len(set(ids)))

    def test_status_distribution(self):
        expected = {
            "Link_Created": 50, "Invite_Sent": 50, "Registered": 60,
            "Activated": 50, "Reward_Disbursed": 40,
        }
        actual = {status: sum(row["status"] == status for row in self.rows)
                  for status in expected}
        self.assertEqual(actual, expected)

    def test_registration_and_activation_fields_follow_status(self):
        for row in self.rows:
            registered = row["status"] in {"Registered", "Activated", "Reward_Disbursed"}
            activated = row["status"] in {"Activated", "Reward_Disbursed"}
            self.assertEqual(bool(row["referee_user_id"]), registered)
            self.assertEqual(bool(row["registered_at"]), registered)
            self.assertEqual(bool(row["activated_at"]), activated)

    def test_reward_credit_only_on_disbursed_status(self):
        for row in self.rows:
            expected = "100" if row["status"] == "Reward_Disbursed" else "0"
            self.assertEqual(row["reward_xp_credited"], expected)

    def test_expected_funnel_rates(self):
        registered = sum(bool(row["referee_user_id"]) for row in self.rows)
        activated = sum(row["status"] in {"Activated", "Reward_Disbursed"} for row in self.rows)
        self.assertEqual(registered, 150)
        self.assertEqual(activated, 90)
        self.assertAlmostEqual(registered / len(self.rows) * 100, 60.0)
        self.assertAlmostEqual(activated / registered * 100, 60.0)

    def test_referrer_exists_before_referral_creation(self):
        users_path = Path(__file__).resolve().parents[1] / "01_raw_data" / "users_import_ready.csv"
        with users_path.open(encoding="utf-8", newline="") as handle:
            users = {row["user_id"]: row for row in csv.DictReader(handle)}
        from datetime import datetime
        parse = lambda value: datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
        for row in self.rows:
            referrer_registered = parse(users[row["referrer_user_id"]]["registration_datetime"])
            referral_created = parse(row["created_at"][:19])
            self.assertLess(referrer_registered, referral_created)
            if row["referee_user_id"]:
                referee_registered = parse(users[row["referee_user_id"]]["registration_datetime"])
                self.assertGreaterEqual(referee_registered, referral_created)


if __name__ == "__main__":
    unittest.main()
