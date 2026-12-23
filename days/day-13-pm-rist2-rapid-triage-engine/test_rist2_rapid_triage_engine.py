#!/usr/bin/env python3
"""
Unit tests for RIST-2 NU Rapid Cognitive Triage & Two-Tier Gating Engine.

Tests psychometric calculations, SEM confidence intervals, subtest discrepancy detection,
4-zone clinical triage protocols, and AI evaluation gating logic.
"""

import math
import sys
import unittest
from pathlib import Path

# Ensure local folder is importable regardless of working directory
sys.path.insert(0, str(Path(__file__).resolve().parent))

from rist2_rapid_triage_engine import (
    AIActionRoute,
    CLINICAL_BENCHMARKS,
    LLMTwoTierGatingSimulator,
    ReferralUrgency,
    ReferralZone,
    analyze_discrepancy,
    compute_percentile,
    compute_sem_and_ci,
    evaluate_clinical_triage,
    get_qualitative_descriptor,
    normal_cdf,
    run_assessment,
    t_to_index,
)


class TestPsychometricConversions(unittest.TestCase):
    def test_t_to_index_baseline(self):
        # When both subtests are at normative mean (T = 50), index must be exactly 100.0
        index_val = t_to_index(50.0, 50.0)
        self.assertAlmostEqual(index_val, 100.0, places=3)

    def test_t_to_index_linearity_and_scaling(self):
        # Sum of T = 120 -> Sum - 100 = 20. Index = 100 + 0.838525 * 20 = 116.77
        index_high = t_to_index(60.0, 60.0)
        self.assertAlmostEqual(index_high, 100.0 + (15.0 / math.sqrt(320.0)) * 20.0, places=2)

        # Sum of T = 80 -> Sum - 100 = -20. Index = 100 - 16.77 = 83.23
        index_low = t_to_index(40.0, 40.0)
        self.assertAlmostEqual(index_low, 100.0 - (15.0 / math.sqrt(320.0)) * 20.0, places=2)

    def test_index_clamping_floor_and_ceiling(self):
        # Extreme low
        index_floor = t_to_index(10.0, 10.0)
        self.assertEqual(index_floor, 40.0)

        # Extreme high
        index_ceil = t_to_index(90.0, 90.0)
        self.assertEqual(index_ceil, 160.0)

    def test_sem_and_confidence_intervals(self):
        index_val = 100.0
        sem_val, ci_low_95, ci_high_95 = compute_sem_and_ci(index_val, confidence_level=95)

        # SEM for RIST-2 Index (r_xx = 0.89, SD = 15) is 15 * sqrt(0.11) ~ 4.9749
        expected_sem = 15.0 * math.sqrt(0.11)
        self.assertAlmostEqual(sem_val, expected_sem, places=3)

        # CI 95% margin is 1.96 * 4.9749 ~ 9.75
        self.assertAlmostEqual(ci_high_95 - index_val, 1.959963984540054 * expected_sem, places=2)
        self.assertAlmostEqual(index_val - ci_low_95, 1.959963984540054 * expected_sem, places=2)

        # CI 90% margin is 1.645 * 4.9749 ~ 8.18
        _, ci_low_90, ci_high_90 = compute_sem_and_ci(index_val, confidence_level=90)
        self.assertAlmostEqual(ci_high_90 - index_val, 1.6448536269514722 * expected_sem, places=2)

    def test_percentile_rank_and_descriptors(self):
        self.assertAlmostEqual(compute_percentile(100.0), 50.0, places=1)
        self.assertGreater(compute_percentile(115.0), 84.0)
        self.assertLess(compute_percentile(85.0), 16.0)

        self.assertIn("Gifted", get_qualitative_descriptor(132.0))
        self.assertIn("Superior", get_qualitative_descriptor(122.0))
        self.assertIn("Average", get_qualitative_descriptor(100.0))
        self.assertIn("Borderline", get_qualitative_descriptor(75.0))
        self.assertIn("Defisit", get_qualitative_descriptor(65.0))


class TestDiscrepancyAnalysis(unittest.TestCase):
    def test_balanced_profile(self):
        disc = analyze_discrepancy(50.0, 51.0)
        self.assertFalse(disc.is_significant_p05)
        self.assertFalse(disc.is_significant_p01)
        self.assertIn("Harmonis", disc.direction)

    def test_verbal_superior_split_p05(self):
        # Diff = 13 points (> 11.43 pt threshold)
        disc = analyze_discrepancy(63.0, 50.0)
        self.assertTrue(disc.is_significant_p05)
        self.assertFalse(disc.is_significant_p01)
        self.assertIn("GWH > OIO", disc.direction)
        self.assertIn("NVLD", disc.clinical_interpretation)

    def test_nonverbal_superior_split_p01(self):
        # Diff = 22 points (> 15.02 pt threshold)
        disc = analyze_discrepancy(38.0, 60.0)
        self.assertTrue(disc.is_significant_p05)
        self.assertTrue(disc.is_significant_p01)
        self.assertIn("OIO > GWH", disc.direction)
        self.assertIn("disleksia", disc.clinical_interpretation)


class TestClinicalTriageProtocol(unittest.TestCase):
    def test_deficit_referral(self):
        # Index = 70 -> Zone 1 Deficit
        disc = analyze_discrepancy(32.0, 32.0)
        idx = t_to_index(32.0, 32.0)
        _, ci_low, ci_high = compute_sem_and_ci(idx, 95)
        triage = evaluate_clinical_triage(idx, ci_low, ci_high, disc)

        self.assertEqual(triage.zone, ReferralZone.DEFICIT)
        self.assertEqual(triage.urgency, ReferralUrgency.IMMEDIATE_MANDATORY)
        self.assertIn("LEVEL B", triage.ethical_boundary_warning)

    def test_borderline_conditional_referral(self):
        disc = analyze_discrepancy(41.0, 40.0)
        idx = t_to_index(41.0, 40.0)
        _, ci_low, ci_high = compute_sem_and_ci(idx, 95)
        triage = evaluate_clinical_triage(idx, ci_low, ci_high, disc)

        self.assertEqual(triage.zone, ReferralZone.BORDERLINE)
        self.assertEqual(triage.urgency, ReferralUrgency.CONDITIONAL_ESCALATION)

    def test_average_with_abnormal_discrepancy_escalation(self):
        # GWH=38, OIO=60 -> Index ~ 98.3 (Average), but split is 22 points (p < .01)
        disc = analyze_discrepancy(38.0, 60.0)
        idx = t_to_index(38.0, 60.0)
        _, ci_low, ci_high = compute_sem_and_ci(idx, 95)
        triage = evaluate_clinical_triage(idx, ci_low, ci_high, disc)

        self.assertEqual(triage.zone, ReferralZone.AVERAGE)
        # Because of extreme discrepancy, it MUST escalate!
        self.assertEqual(triage.urgency, ReferralUrgency.CONDITIONAL_ESCALATION)
        self.assertTrue(any("Hidden Specific Learning Disorder" in a for a in triage.action_plan))

    def test_gifted_screening_referral(self):
        disc = analyze_discrepancy(68.0, 66.0)
        idx = t_to_index(68.0, 66.0)
        _, ci_low, ci_high = compute_sem_and_ci(idx, 95)
        triage = evaluate_clinical_triage(idx, ci_low, ci_high, disc)

        self.assertEqual(triage.zone, ReferralZone.SUPERIOR)
        self.assertEqual(triage.urgency, ReferralUrgency.GIFTED_SCREENING)


class TestAITwoTierGatingSimulator(unittest.TestCase):
    def test_fast_pass_clean_agent(self):
        res = LLMTwoTierGatingSimulator.evaluate_task("Clean Code Refactor", 92.0, 94.0)
        self.assertEqual(res.route, AIActionRoute.FAST_PASS)
        self.assertEqual(res.estimated_latency_ms, 150)
        self.assertEqual(res.estimated_cost_usd, 0.0002)
        self.assertGreater(res.saved_cost_percent, 90.0)

    def test_hallucination_divergence_escalation(self):
        # High fluency (90), but flawed logic (58) -> Discrepancy = 32 points!
        res = LLMTwoTierGatingSimulator.evaluate_task("Hallucinatory Story", 90.0, 58.0)
        self.assertEqual(res.route, AIActionRoute.TIER2_JUDGE)
        self.assertEqual(res.estimated_latency_ms, 150 + 4500)
        self.assertIn("diskrepansi nalar tinggi", res.action_description)

    def test_fast_reject_fatal_failure(self):
        # Crash / low scores
        res = LLMTwoTierGatingSimulator.evaluate_task("SQL Crash", 40.0, 42.0)
        self.assertEqual(res.route, AIActionRoute.FAST_REJECT)
        self.assertEqual(res.estimated_latency_ms, 150)

    def test_exemplar_promotion(self):
        res = LLMTwoTierGatingSimulator.evaluate_task("Golden Math Proof", 99.0, 99.0)
        self.assertEqual(res.route, AIActionRoute.EXEMPLAR_PROMOTION)


class TestFullClinicalBenchmarkSuite(unittest.TestCase):
    def test_all_standard_benchmarks(self):
        for tc in CLINICAL_BENCHMARKS:
            rep = run_assessment(tc["id"], tc["t_gwh"], tc["t_oio"], tc.get("age"))
            self.assertEqual(
                rep.triage.zone,
                tc["expected_zone"],
                f"Mismatch zone in {tc['id']}: expected {tc['expected_zone']} got {rep.triage.zone}",
            )
            self.assertEqual(
                rep.triage.urgency,
                tc["expected_urgency"],
                f"Mismatch urgency in {tc['id']}: expected {tc['expected_urgency']} got {rep.triage.urgency}",
            )


if __name__ == "__main__":
    unittest.main()
