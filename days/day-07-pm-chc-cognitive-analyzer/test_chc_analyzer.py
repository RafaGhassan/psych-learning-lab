#!/usr/bin/env python3
"""
Unit Test Suite for CHC Cognitive Screener & Discrepancy Analyzer
(chc_analyzer.py)
"""

import unittest
import subprocess
import json
import sys
import os

from chc_analyzer import (
    ss_to_percentile,
    get_descriptive_category,
    estimate_composite_from_scales,
    compute_confidence_interval,
    analyze_v_nv_discrepancy,
    analyze_subtests,
    audit_telepractice_compliance,
    audit_ethical_guardrails,
    evaluate_ai_model_profile,
    generate_full_profile,
    SEM_VERBAL,
    SEM_NONVERBAL,
    SEM_COMPOSITE
)


class TestCHCCognitiveAnalyzer(unittest.TestCase):

    def test_ss_to_percentile(self):
        """Verify normal distribution percentile conversions."""
        # At mean (SS = 100), percentile should be 50.0%
        self.assertAlmostEqual(ss_to_percentile(100.0), 50.0, places=1)
        # At +1 SD (SS = 115), percentile should be ~84.1%
        self.assertAlmostEqual(ss_to_percentile(115.0), 84.1, places=1)
        # At +2 SD (SS = 130), percentile should be ~97.7%
        self.assertAlmostEqual(ss_to_percentile(130.0), 97.7, places=1)
        # At -1 SD (SS = 85), percentile should be ~15.9%
        self.assertAlmostEqual(ss_to_percentile(85.0), 15.9, places=1)

    def test_descriptive_categories(self):
        """Verify Pearson normative classification tiers."""
        self.assertEqual(get_descriptive_category(135.0)["en"], "Upper extreme")
        self.assertEqual(get_descriptive_category(125.0)["en"], "Above average")
        self.assertEqual(get_descriptive_category(100.0)["en"], "Average")
        self.assertEqual(get_descriptive_category(78.0)["en"], "Below average")
        self.assertEqual(get_descriptive_category(65.0)["en"], "Lower extreme")

    def test_composite_derivation_official_sample(self):
        """
        Verify Composite derivation against official Pearson KBIT-2 Revised sample report:
        Verbal SS 134 + Nonverbal SS 123 -> IQ Composite 131.
        """
        comp = estimate_composite_from_scales(134.0, 123.0)
        self.assertEqual(comp, 131.0)

    def test_confidence_interval(self):
        """Verify SEM-based confidence interval calculation."""
        # 90% CI for Verbal 100 with SEM ~4.5 should be approximately 93 to 107
        lower, upper = compute_confidence_interval(100.0, SEM_VERBAL, level=90)
        self.assertTrue(lower < 100 < upper)
        self.assertEqual(upper - 100, 100 - lower)

    def test_discrepancy_and_kaufman_rule(self):
        """
        Verify Kaufman Unitary Construct Rule:
        - When |V - NV| < 15, composite is unitary (Valid summary).
        - When |V - NV| >= 15, composite is non-unitary (Kaufman Rule triggered).
        """
        # Case A: 11 points diff (Rosalind Sample) -> Unitary
        disc_a = analyze_v_nv_discrepancy(134.0, 123.0)
        self.assertEqual(disc_a["difference"], 11.0)
        self.assertTrue(disc_a["is_composite_unitary"])
        self.assertEqual(len(disc_a["clinical_advisory"]), 0)

        # Case B: 25 points diff -> Non-unitary
        disc_b = analyze_v_nv_discrepancy(130.0, 105.0)
        self.assertEqual(disc_b["difference"], 25.0)
        self.assertFalse(disc_b["is_composite_unitary"])
        self.assertTrue(any("Kaufman Rule" in adv for adv in disc_b["clinical_advisory"]))

    def test_subtest_scaled_scores(self):
        """Verify Verbal Knowledge vs Riddles scaled score analysis."""
        # Scaled score diff 5.0 points should be significant p < .01, base rate <= 5%
        sub = analyze_subtests(vk_scaled=19.0, riddles_scaled=14.0)
        self.assertIsNotNone(sub)
        self.assertEqual(sub["scaled_score_diff"], 5.0)
        self.assertEqual(sub["significance"], "p < .01")
        self.assertEqual(sub["base_rate"], "<= 5%")

    def test_telepractice_compliance_audit(self):
        """Verify telepractice guidelines compliance check."""
        # Compliant scenario
        pass_res = audit_telepractice_compliance(
            screen_size_inches=15.6,
            device_type="Desktop PC with 24 inch monitor",
            has_second_camera=True,
            facilitator_role="trained_silent_observer",
            using_official_qglobal=True
        )
        self.assertTrue(pass_res["is_compliant"])
        self.assertEqual(pass_res["compliance_status"], "APPROVED")

        # Non-compliant scenario (smartphone + unofficial material)
        fail_res = audit_telepractice_compliance(
            screen_size_inches=6.7,
            device_type="Samsung Galaxy Smartphone",
            has_second_camera=False,
            facilitator_role="parent_giving_hints",
            using_official_qglobal=False
        )
        self.assertFalse(fail_res["is_compliant"])
        self.assertEqual(fail_res["compliance_status"], "REJECTED")
        self.assertGreaterEqual(len(fail_res["violations"]), 3)

    def test_ethical_screener_guardrails(self):
        """Verify detection of diagnostic overreach from a 20-minute screener."""
        # Warning when attempting to diagnose Intellectual Disability
        eth_warn = audit_ethical_guardrails(
            intended_use="Diagnosis Disabilitas Intelektual untuk asesmen klinis",
            verbal_ss=60.0,
            nonverbal_ss=65.0
        )
        self.assertTrue(eth_warn["has_ethical_violations"])
        self.assertTrue(any("PERINGATAN ETIKA DIAGNOSTIK KAUFMAN" in w for w in eth_warn["warnings"]))

    def test_ai_evaluation_mode(self):
        """Verify AI Cognitive Disparity and Screener Fallacy detection."""
        ai_res = evaluate_ai_model_profile(
            model_name="Test-LLM",
            gc_retrieval_score=95.0,
            gf_reasoning_score=40.0,
            screener_prompt_count=10,
            claimed_iq=150.0
        )
        self.assertTrue(ai_res["fallacy_detected"])
        self.assertGreater(ai_res["cfdi_disparity_index"], 20.0)
        self.assertTrue(any("SCREENER-TO-GENERALIZATION FALLACY" in f for f in ai_res["audit_findings"]))

    def test_cli_execution_and_json_output(self):
        """Verify CLI executes properly with arguments and produces valid JSON."""
        cmd = [
            sys.executable,
            os.path.join(os.path.dirname(__file__), "chc_analyzer.py"),
            "--verbal-ss", "120",
            "--nonverbal-ss", "110",
            "--vk-scaled", "14",
            "--riddles-scaled", "12",
            "--json"
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.assertEqual(res.returncode, 0, f"CLI error: {res.stderr}")
        data = json.loads(res.stdout)
        self.assertEqual(data["scores"]["verbal_gc"]["standard_score"], 120.0)
        self.assertEqual(data["scores"]["nonverbal_gf"]["standard_score"], 110.0)
        self.assertEqual(data["discrepancy_analysis"]["difference"], 10.0)


if __name__ == "__main__":
    unittest.main()
