#!/usr/bin/env python3
"""
Unit Tests for Reliable Change Evaluator
---------------------------------------
Pengujian presisi matematis SE_m, SE_diff, Jacobson-Truax RCI, Chelune practice correction,
Kelley True Score, serta CI/CD MLOps Gating Engine.
"""

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reliable_change_evaluator import (
    AIEvaluationEngine,
    PsychometricEngine,
    RIAS2_INDICES,
    classify_p_value,
    normal_cdf,
    z_to_p_value,
)


class TestPsychometricMath(unittest.TestCase):
    """Pengujian rumus psikometri baku."""

    def test_se_m_calculation(self):
        # r_xx = 0.95, SD = 15 -> SE_m = 15 * sqrt(0.05) = 15 * 0.2236068 = 3.3541
        se_m = PsychometricEngine.calc_se_m(0.95, 15.0)
        self.assertAlmostEqual(se_m, 3.3541, places=3)

        # r_xx = 0.89, SD = 15 -> SE_m = 15 * sqrt(0.11) = 15 * 0.3316625 = 4.9749
        se_m_nix = PsychometricEngine.calc_se_m(0.89, 15.0)
        self.assertAlmostEqual(se_m_nix, 4.9749, places=3)

    def test_se_diff_calculation(self):
        # r_xx = 0.95, SD = 15 -> SE_diff = 15 * sqrt(2 * 0.05) = 15 * sqrt(0.10) = 4.7434
        se_diff_cix = PsychometricEngine.calc_se_diff(0.95, 15.0)
        self.assertAlmostEqual(se_diff_cix, 4.7434, places=3)

        # r_xx = 0.89, SD = 15 -> SE_diff = 15 * sqrt(2 * 0.11) = 15 * sqrt(0.22) = 7.0356
        se_diff_nix = PsychometricEngine.calc_se_diff(0.89, 15.0)
        self.assertAlmostEqual(se_diff_nix, 7.0356, places=3)

        # r_xx = 0.92 (VIX), SD = 15 -> SE_diff = 15 * sqrt(2 * 0.08) = 15 * sqrt(0.16) = 6.0000
        se_diff_vix = PsychometricEngine.calc_se_diff(0.92, 15.0)
        self.assertAlmostEqual(se_diff_vix, 6.0000, places=3)

    def test_normal_cdf_and_p_value(self):
        # Z = 0 -> CDF = 0.5, p = 1.0
        self.assertAlmostEqual(normal_cdf(0.0), 0.5, places=5)
        self.assertAlmostEqual(z_to_p_value(0.0), 1.0, places=5)

        # Z = 1.95996 -> p ≈ 0.05
        p_05 = z_to_p_value(1.95996)
        self.assertAlmostEqual(p_05, 0.05, places=3)

        # Z = 2.57583 -> p ≈ 0.01
        p_01 = z_to_p_value(2.57583)
        self.assertAlmostEqual(p_01, 0.01, places=3)

    def test_par_case_01_cix_vs_nix_discrepancy(self):
        """Memverifikasi kasus resmi PAR 2026: CIX (+13) signifikan p < .01, sedangkan NIX (+7) ns."""
        res_cix = PsychometricEngine.evaluate_rias2_index("CIX", score_t1=99, score_t2=112, interval="6mo")
        self.assertAlmostEqual(res_cix.raw_z_rci, 13 / 4.7434, places=2)
        self.assertEqual(res_cix.raw_sig_label, ".01")
        self.assertLess(res_cix.raw_p_value, 0.01)

        res_nix = PsychometricEngine.evaluate_rias2_index("NIX", score_t1=102, score_t2=109, interval="6mo")
        self.assertAlmostEqual(res_nix.raw_z_rci, 7 / 7.0356, places=2)
        self.assertEqual(res_nix.raw_sig_label, "ns")
        self.assertGreater(res_nix.raw_p_value, 0.05)

    def test_chelune_practice_correction(self):
        """Memverifikasi bahwa kenaikan VIX (+14 poin) menjadi tidak signifikan setelah koreksi Chelune."""
        # VIX: T1=97, T2=111, delta=14, D_practice=4.5, r_xx=0.92, SE_diff=6.00
        res_vix = PsychometricEngine.evaluate_rias2_index("VIX", score_t1=97, score_t2=111, interval="6mo", custom_practice_effect=4.5)
        self.assertAlmostEqual(res_vix.raw_z_rci, 14.0 / 6.00, places=2)  # Z ≈ 2.33 (p < .05)
        self.assertEqual(res_vix.raw_sig_label, ".05")

        # Pasca koreksi: Delta_adj = 14 - 4.5 = 9.5 -> Z_adj = 9.5 / 6.00 = 1.5833
        self.assertAlmostEqual(res_vix.adj_z_rci, 1.5833, places=2)
        self.assertGreater(res_vix.adj_p_value, 0.05)  # ns / marginal weak
        self.assertIn("ARTEFAK EFEK LATIHAN", res_vix.verdict_summary)

    def test_kelley_true_score_and_rtm(self):
        """Memverifikasi estimasi skor sejati Kelley dan fenomena RTM pada kasus post-TBI."""
        # Baseline T1 = 76 (nyeri/akut), r_xx = 0.95, mean = 100
        # T_hat = 100 + 0.95 * (76 - 100) = 100 - 22.8 = 77.2
        true_t1 = PsychometricEngine.calc_kelley_true_score(76.0, 0.95, 100.0)
        self.assertAlmostEqual(true_t1, 77.2, places=2)

        # Ekspektasi pergeseran RTM: (1 - 0.95) * (100 - 76) = 0.05 * 24 = +1.20 poin
        rtm_shift = PsychometricEngine.calc_expected_rtm_shift(76.0, 0.95, 100.0)
        self.assertAlmostEqual(rtm_shift, 1.20, places=2)


class TestAIEvaluationEngine(unittest.TestCase):
    """Pengujian audit benchmark AI dan CI/CD Gating."""

    def test_mmlu_pro_panic_rollback_rejected(self):
        """Memverifikasi bahwa penurunan -0.65% pada N=12.000 tidak signifikan (Z ≈ -0.94, ns -> HOLD)."""
        res = AIEvaluationEngine.evaluate_benchmark(
            benchmark_name="MMLU-Pro",
            baseline_acc=0.6540,
            candidate_acc=0.6475,
            n_items=12000,
            seed_variance=0.000005,
        )
        self.assertAlmostEqual(res.delta_acc, -0.0065, places=4)
        self.assertEqual(res.sig_label, "ns")
        self.assertEqual(res.gating_action, "HOLD_INCONCLUSIVE")
        self.assertGreater(res.p_value, 0.05)

    def test_reliable_regression_triggers_auto_reject(self):
        """Penurunan drastis melampaui ambang batas Z < -1.96 harus memicu AUTO_REJECT."""
        res = AIEvaluationEngine.evaluate_benchmark(
            benchmark_name="GSM8K",
            baseline_acc=0.8500,
            candidate_acc=0.7500,
            n_items=1000,
            seed_variance=0.0,
        )
        self.assertLess(res.z_score, -3.0)
        self.assertEqual(res.gating_action, "AUTO_REJECT")

    def test_digital_practice_effect_detection(self):
        """Deteksi eksplorasi prompt regex / format overfitting saat satu benchmark melonjak dan yang lain stagnan."""
        benchmarks = [
            {"name": "GSM8K", "baseline": 0.74, "candidate": 0.85, "n_items": 1300, "seed_variance": 0.0},
            {"name": "MATH-500", "baseline": 0.35, "candidate": 0.34, "n_items": 500, "seed_variance": 0.0},
        ]
        suite = AIEvaluationEngine.evaluate_suite(
            model_name="Prompt-Hacked-Model",
            baseline_version="Base",
            candidate_version="Prompt-Tuned",
            benchmark_configs=benchmarks,
        )
        self.assertTrue(suite.prompt_exploit_flag)
        self.assertEqual(suite.composite_gating, "FLAG_FOR_REVIEW")


if __name__ == "__main__":
    unittest.main()
