#!/usr/bin/env python3
"""Unit tests for BEI BARS Evidence Grading & Inter-Rater Reliability Engine."""

import math
import unittest

from bars_grading_irr_engine import (
    BARSGrader,
    BENCHMARK_CASES,
    EvidenceAuditor,
    IRRCalculator,
    SIMULATED_RATER_DATA,
)


class TestEvidenceAuditor(unittest.TestCase):
    def test_we_trap_detection(self):
        text = "Kami melakukan migrasi cloud dan tim kami berhasil menyelesaikan proyek kami. Peran saya hanya memantau."
        res = EvidenceAuditor.audit(text)
        self.assertGreaterEqual(res.we_count, 3)
        self.assertTrue(res.we_trap_flag)

    def test_fluff_and_self_concept_detection(self):
        text = "Menurut hemat saya, pemimpin itu seharusnya berdedikasi. Saya orangnya pekerja keras dan pantang menyerah."
        res = EvidenceAuditor.audit(text)
        self.assertGreater(len(res.fluff_flags), 0)
        self.assertGreaterEqual(res.false_star_score, 0.5)

    def test_clean_star_extraction(self):
        text = "Pada Q2, saya mendiagnosis bug payment gateway, membedah query database, dan menurunkan error rate hingga 65% dalam 2 minggu."
        res = EvidenceAuditor.audit(text)
        self.assertTrue(res.is_valid_star)
        self.assertIn("mendiagnosis", res.action_verbs_found)
        self.assertIn("membedah", res.action_verbs_found)
        self.assertGreater(len(res.metrics_found), 0)


class TestIRRCalculator(unittest.TestCase):
    def test_cohen_kappa_perfect_agreement(self):
        r1 = [1, 2, 3, 4, 5]
        r2 = [1, 2, 3, 4, 5]
        res = IRRCalculator.cohen_kappa(r1, r2, possible_categories=[0, 1, 2, 3, 4, 5])
        self.assertAlmostEqual(res.observed_agreement, 1.0)
        self.assertAlmostEqual(res.kappa, 1.0)
        self.assertTrue(res.is_acceptable_for_high_stakes)

    def test_cohen_kappa_partial_agreement(self):
        r1 = [1, 3, 4, 0, 3]
        r2 = [1, 3, 4, 2, 3]  # 4 out of 5 agree
        res = IRRCalculator.cohen_kappa(r1, r2, possible_categories=[0, 1, 2, 3, 4, 5])
        self.assertEqual(res.observed_agreement, 0.8)
        self.assertGreater(res.kappa, 0.6)

    def test_fleiss_kappa_calculation(self):
        # 3 subjects, 3 raters
        matrix = [
            [1, 1, 1],
            [2, 2, 2],
            [3, 3, 3],
        ]
        res = IRRCalculator.fleiss_kappa(matrix, categories=[1, 2, 3])
        self.assertAlmostEqual(res.observed_agreement, 1.0)
        self.assertAlmostEqual(res.kappa, 1.0)
        self.assertTrue(res.is_acceptable)

    def test_rater_bias_diagnostics(self):
        data = {
            "gold": [1, 3, 4, 0, 3],
            "lenient": [3, 4, 4, 2, 4],  # mean 3.4 vs gold 2.2 -> drift +1.2
            "strict": [0, 2, 3, 0, 2],   # mean 1.4 vs gold 2.2 -> drift -0.8
        }
        diagnostics = IRRCalculator.diagnose_rater_biases(
            {"lenient": data["lenient"], "strict": data["strict"]},
            ground_truth=data["gold"]
        )
        diag_map = {d.rater_name: d for d in diagnostics}
        self.assertGreater(diag_map["lenient"].leniency_drift, 0.5)
        self.assertIn("Leniency", diag_map["lenient"].bias_category)
        self.assertLess(diag_map["strict"].leniency_drift, -0.5)
        self.assertIn("Strictness", diag_map["strict"].bias_category)


class TestBARSGraderAndBenchmark(unittest.TestCase):
    def test_all_benchmark_cases(self):
        for tc in BENCHMARK_CASES:
            res = BARSGrader.grade(tc["transcript"], competency_id=tc["competency"], target_level=tc["target_level"])
            self.assertEqual(
                res.observed_level,
                tc["gold_label"],
                f"Case {tc['id']} failed: expected {tc['gold_label']} got {res.observed_level}",
            )
            # Verify gap calculation
            self.assertEqual(res.competency_gap, res.observed_level - res.target_level)

    def test_verdict_states(self):
        tc_meet = BENCHMARK_CASES[1]  # gold 3, target 3 -> gap 0
        res_meet = BARSGrader.grade(tc_meet["transcript"], competency_id=tc_meet["competency"], target_level=tc_meet["target_level"])
        self.assertEqual(res_meet.verdict, "Memenuhi Standar")

        tc_below = BENCHMARK_CASES[0]  # gold 1, target 3 -> gap -2
        res_below = BARSGrader.grade(tc_below["transcript"], competency_id=tc_below["competency"], target_level=tc_below["target_level"])
        self.assertEqual(res_below.verdict, "Di Bawah Standar")

        tc_exceed = BENCHMARK_CASES[2]  # gold 4, target 3 -> gap +1
        res_exceed = BARSGrader.grade(tc_exceed["transcript"], competency_id=tc_exceed["competency"], target_level=tc_exceed["target_level"])
        self.assertEqual(res_exceed.verdict, "Melampaui Standar")


if __name__ == "__main__":
    unittest.main()
