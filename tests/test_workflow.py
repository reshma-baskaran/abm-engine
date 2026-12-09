import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from abm_engine.library import SignalLibrary
from abm_engine.workflow import build_message_brief, run_account, score_evidence_payload, validate_evidence


ROOT = Path(__file__).resolve().parents[1]


class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.library = SignalLibrary.from_json(ROOT / "data" / "industry-agnostic-signals.json")

    def test_sparse_crm_input_fails_closed_without_message_brief(self):
        with TemporaryDirectory() as directory:
            out = Path(directory) / "attio"
            result = run_account(
                library=self.library,
                brief={},
                company_name="Attio",
                domain="attio.com",
                industry="B2B SaaS CRM",
                output_dir=out,
            )
            self.assertEqual("needs_input", result.status)
            self.assertIn("offer", result.missing)
            self.assertTrue((out / "account-manifest.json").exists())
            self.assertFalse((out / "message-brief.md").exists())
            manifest = json.loads((out / "account-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual("industry-agnostic-v1", manifest["signal_pack"])

    def test_complete_brief_moves_only_to_research(self):
        brief = {
            "seller_identity": "Named seller",
            "offer": "Documented offer",
            "buyer_role": "VP Marketing",
            "campaign_objective": "Validate fit",
            "desired_action": "Review one workflow",
            "operating_problem": "A source-backed operating problem.",
            "consequence": "A bounded consequence to validate.",
            "proof_points": ["Approved proof"],
        }
        with TemporaryDirectory() as directory:
            result = run_account(
                library=self.library,
                brief=brief,
                company_name="Attio",
                domain="attio.com",
                industry="B2B SaaS CRM",
                output_dir=Path(directory),
            )
        self.assertEqual("needs_research", result.status)

    def test_signal_recommendations_use_campaign_context(self):
        brief = {
            "seller_identity": "Named seller",
            "offer": "Governed AI workspace for marketing teams",
            "buyer_role": "VP Marketing",
            "campaign_objective": "Improve campaign research, messaging, and knowledge reuse",
            "desired_action": "Review one marketing workflow",
            "operating_problem": "Marketing research and campaign knowledge are fragmented across tools.",
            "consequence": "Slow campaign production and inconsistent messaging.",
            "proof_points": ["Approved proof"],
        }
        with TemporaryDirectory() as directory:
            out = Path(directory)
            run_account(
                library=self.library,
                brief=brief,
                company_name="Mixpanel",
                domain="mixpanel.com",
                industry="B2B SaaS product analytics",
                output_dir=out,
            )
            manifest = json.loads((out / "account-manifest.json").read_text(encoding="utf-8"))
        keys = [item["signal_key"] for item in manifest["recommended_signals"]]
        self.assertIn("content_topic_concentration", keys[:5])
        self.assertIn("market_narrative_change", keys[:5])
        self.assertNotIn("acquisition_or_merger", keys[:5])
        self.assertTrue(all("relevance_reason" in item for item in manifest["recommended_signals"]))

    def test_evidence_requires_https_dates_rationale_reviewer_and_approval(self):
        payload = {"items": [{"signal_key": "public_product_launch", "source_url": "http://x", "confidence": 2}]}
        errors = validate_evidence(payload, self.library)
        self.assertTrue(any("valid HTTPS" in error for error in errors))
        self.assertTrue(any("approval_status" in error for error in errors))
        self.assertTrue(any("confidence must be between" in error for error in errors))

    def test_only_approved_evidence_scores(self):
        base = {
            "signal_key": "public_product_launch",
            "observation": "Company announced a dated product launch.",
            "source_url": "https://example.com/launch",
            "source_date": "2026-08-01",
            "accessed_at": "2026-08-07",
            "confidence": 0.8,
            "confidence_rationale": "First-party announcement.",
            "reviewer": "Reviewer",
        }
        payload = {"account": "Example", "items": [
            {**base, "approval_status": "pending", "source_url": "https://example.com/unreviewed"},
            {**base, "approval_status": "approved"},
        ]}
        result = score_evidence_payload(payload, self.library)
        self.assertEqual(0.6, result["score"])
        self.assertFalse(result["contributions"][0]["approved"])

    def test_invalid_dates_and_duplicate_observations_are_rejected(self):
        item = {
            "signal_key": "public_product_launch",
            "observation": "Synthetic launch announcement.",
            "source_url": "https://example.com/launch",
            "source_date": "2026-02-30",
            "accessed_at": "2026-03-01",
            "confidence": 0.8,
            "confidence_rationale": "Synthetic example.",
            "reviewer": "Example reviewer",
            "approval_status": "approved",
        }
        errors = validate_evidence({"items": [item, item.copy()]}, self.library)
        self.assertTrue(any("real date" in error for error in errors))
        self.assertTrue(any("duplicates" in error for error in errors))

    def test_account_rerun_preserves_existing_evidence(self):
        with TemporaryDirectory() as directory:
            out = Path(directory)
            evidence = out / "evidence.json"
            evidence.write_text("reviewed evidence", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "new or empty"):
                run_account(library=self.library, brief={}, company_name="Example",
                            domain="example.com", industry="Services", output_dir=out)
            self.assertEqual("reviewed evidence", evidence.read_text(encoding="utf-8"))

    def test_message_brief_requires_approved_evidence_and_complete_campaign(self):
        campaign = {
            "seller_identity": "Named seller",
            "offer": "Documented offer",
            "buyer_role": "VP Marketing",
            "campaign_objective": "Validate fit",
            "desired_action": "Review one workflow",
            "operating_problem": "A source-backed operating problem.",
            "consequence": "A bounded consequence to validate.",
            "proof_points": ["Approved proof"],
            "prohibited_claims": ["Do not claim purchase intent."],
        }
        evidence = {
            "account": "Attio",
            "items": [{
                "signal_key": "public_product_launch",
                "observation": "Attio announced a dated product launch.",
                "source_url": "https://example.com/launch",
                "source_date": "2026-08-01",
                "accessed_at": "2026-08-07",
                "confidence": 0.8,
                "confidence_rationale": "First-party announcement.",
                "reviewer": "Reviewer",
                "approval_status": "approved",
            }],
        }
        rendered = build_message_brief(brief=campaign, evidence=evidence, library=self.library)
        self.assertIn("Attio announced a dated product launch.", rendered)
        self.assertIn("Do not claim adoption", rendered)
        pending = {**evidence, "items": [{**evidence["items"][0], "approval_status": "pending"}]}
        with self.assertRaisesRegex(ValueError, "approved evidence"):
            build_message_brief(brief=campaign, evidence=pending, library=self.library)


if __name__ == "__main__":
    unittest.main()
