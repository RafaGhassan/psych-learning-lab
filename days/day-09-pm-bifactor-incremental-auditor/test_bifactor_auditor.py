#!/usr/bin/env python3
"""
Unit tests for RIAS-2 NU Bifactor & Incremental Validity Suite (bifactor_auditor.py).
Ensures 100% test coverage of all mathematical and psychometric routines.
"""

import unittest
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from bifactor_auditor import (
    matrix_transpose,
    matrix_multiply,
    matrix_invert,
    f_distribution_p_value,
    BifactorDecomposer,
    IncrementalValidityEngine,
    GcContaminationAuditor,
    SASCGuardrailsAuditor,
    ReliableChangeEngine,
)


class TestLinearAlgebraHelpers(unittest.TestCase):
    def test_matrix_transpose(self):
        mat = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
        t = matrix_transpose(mat)
        self.assertEqual(len(t), 3)
        self.assertEqual(len(t[0]), 2)
        self.assertEqual(t[0][1], 4.0)

    def test_matrix_multiply(self):
        a = [[1.0, 2.0], [3.0, 4.0]]
        b = [[2.0, 0.0], [1.0, 2.0]]
        c = matrix_multiply(a, b)
        self.assertEqual(c[0][0], 4.0)
        self.assertEqual(c[0][1], 4.0)
        self.assertEqual(c[1][0], 10.0)
        self.assertEqual(c[1][1], 8.0)

    def test_matrix_invert(self):
        a = [[4.0, 7.0], [2.0, 6.0]]
        inv = matrix_invert(a)
        prod = matrix_multiply(a, inv)
        self.assertAlmostEqual(prod[0][0], 1.0, places=5)
        self.assertAlmostEqual(prod[0][1], 0.0, places=5)
        self.assertAlmostEqual(prod[1][0], 0.0, places=5)
        self.assertAlmostEqual(prod[1][1], 1.0, places=5)

    def test_f_distribution_p_value(self):
        p_val = f_distribution_p_value(8.48, 2, 517)
        self.assertTrue(p_val < 0.001)
        p_null = f_distribution_p_value(0.01, 2, 500)
        self.assertTrue(p_null > 0.90)


class TestBifactorDecomposer(unittest.TestCase):
    def test_nelson_canivez_decomposition(self):
        res = BifactorDecomposer.decompose_nelson_canivez_2012()
        self.assertEqual(len(res.subtests), 4)
        # g factor must explain majority (> 70%) of common variance
        self.assertGreater(res.percent_common_variance_g, 70.0)
        self.assertLess(res.percent_common_variance_nonverbal, 20.0)

        # Check orthogonality: communality = g_var + spec_var
        for st in res.subtests:
            self.assertAlmostEqual(st.communality_h2, st.g_variance + st.specific_variance, places=2)
            self.assertAlmostEqual(st.communality_h2 + st.uniqueness_u2, 1.0, places=2)

    def test_ai_benchmark_decomposition(self):
        tasks = [
            ("Python Coding", "Code", 0.85),
            ("Algorithmic Logic", "Code", 0.82),
            ("Reading Comprehension", "Language", 0.88),
            ("Linguistic Analogy", "Language", 0.79),
        ]
        res = BifactorDecomposer.decompose_ai_benchmark_suite("LLM Multi-Task Suite", tasks, inter_domain_r=0.75)
        self.assertGreater(res.percent_common_variance_g, 65.0)


class TestIncrementalValidity(unittest.TestCase):
    def test_nelson_canivez_regressions(self):
        results = IncrementalValidityEngine.run_nelson_canivez_benchmark()
        self.assertEqual(len(results), 3)

        # Total achievement should have Delta R^2 < 0.02 (trivial)
        total_ach = results[0]
        self.assertEqual(total_ach.criterion_name, "Total Achievement (WIAT-II Total)")
        self.assertLess(total_ach.delta_r2, 0.02)
        self.assertIn("TRIVIAL", total_ach.verdict)

        # Reading composite
        reading = results[1]
        self.assertGreaterEqual(reading.delta_r2, 0.02)
        self.assertLess(reading.delta_r2, 0.05)


class TestGcContaminationAuditor(unittest.TestCase):
    def test_odd_item_out_contamination(self):
        audit = GcContaminationAuditor.audit_task("RIAS-2 Odd-Item Out", 0.85, 0.75, 0.40)
        self.assertGreater(audit["semantic_mediation_score"], 0.60)
        self.assertIn("HEAVILY SEMANTIC-MEDIATED", audit["classification"])

    def test_raven_progressive_matrices(self):
        audit = GcContaminationAuditor.audit_task("Raven's Progressive Matrices", 0.15, 0.10, 0.90)
        self.assertLess(audit["semantic_mediation_score"], 0.30)
        self.assertIn("PURE FLUID REASONING", audit["classification"])

    def test_ai_reasoning_benchmark_audit(self):
        audit = GcContaminationAuditor.audit_ai_reasoning_benchmark(
            "Test-LLM",
            standard_accuracy=80.0,
            counterfactual_perturbed_accuracy=40.0,
            pseudoword_accuracy=42.0,
        )
        self.assertGreater(audit["average_perturbation_drop_pct"], 40.0)
        self.assertIn("SEVERE Gc PRETRAINING CONTAMINATION", audit["verdict"])


class TestSASCGuardrails(unittest.TestCase):
    def test_difference_reliability(self):
        # When subtests correlate r=0.65 with reliabilities 0.82 and 0.78:
        # r_diff = (0.82 + 0.78 - 2*0.65) / (2*(1 - 0.65)) = 0.30 / 0.70 = 0.428
        r_diff = SASCGuardrailsAuditor.calculate_difference_reliability(0.82, 0.78, 0.65)
        self.assertAlmostEqual(r_diff, 0.428, places=2)
        self.assertLess(r_diff, 0.70)

    def test_sasc_violations_detected(self):
        claims = {
            "diagnoses_dyslexia_from_rias": True,
            "phonological_battery_administered": False,
            "claims_visual_vs_verbal_learning_style": True,
            "interprets_subtest_scatter": True,
            "subtest_rxx": 0.80,
            "subtest_ryy": 0.80,
            "subtest_rxy": 0.65,
        }
        checks = SASCGuardrailsAuditor.audit_clinical_report(claims)
        statuses = {c.check_id: c.status for c in checks}
        self.assertEqual(statuses["SASC-01-DYSLEXIA"], "VIOLATION")
        self.assertEqual(statuses["SASC-02-LEARNING-STYLES"], "VIOLATION")
        self.assertEqual(statuses["SASC-03-SCATTER-RELIABILITY"], "WARNING")


class TestReliableChangeEngine(unittest.TestCase):
    def test_par_sample_client(self):
        results = ReliableChangeEngine.evaluate_par_2026_sample_client()
        self.assertEqual(len(results), 8)

        # CIX: 99 to 112 (+13 diff) -> statistically significant p < .01
        cix = next(r for r in results if "CIX" in r.name)
        self.assertEqual(cix.diff, 13.0)
        self.assertEqual(cix.sig_level, ".01")

        # NIX: 102 to 109 (+7 diff) -> ns (not significant)
        nix = next(r for r in results if "NIX" in r.name)
        self.assertEqual(nix.diff, 7.0)
        self.assertEqual(nix.sig_level, "ns")

        # SPI: 100 to 100 (0 diff) -> ns
        spi = next(r for r in results if "SPI" in r.name)
        self.assertEqual(spi.diff, 0.0)
        self.assertEqual(spi.sig_level, "ns")


if __name__ == "__main__":
    unittest.main()
