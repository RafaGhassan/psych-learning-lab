#!/usr/bin/env python3
"""
Unit tests for RIAS-2 NU g-Factor Isolator & Profile Variability Analyzer.
Verifies normative scoring, PVI calculation, discrepancy significance,
telepractice audits, and AI benchmarking calibration.
"""

import unittest
from rias2_isolator import (
    RIAS2Isolator,
    calculate_pvi,
    evaluate_cix_pvi,
    evaluate_ttb_pvi,
    z_to_percentile,
    classify_standard_score,
    calibrate_ai_reasoning_benchmark,
)


class TestRIAS2Isolator(unittest.TestCase):

    def setUp(self):
        self.isolator = RIAS2Isolator(is_remote=False)
        self.isolator.set_all_t_scores(
            gwh=49.0,
            vrz=65.0,
            oio=61.0,
            whm=51.0,
            vrm=88.0,
            nvm=60.0,
            snt=91.0,
            sps=9.0,
        )
        self.isolator.calculate_all(
            manual_index_overrides={
                "VIX": 111,
                "NIX": 109,
                "CIX": 112,
                "CMX": 146,
                "SPI": 100,
                "TVB": 145,
                "TNB": 91,
                "TTB": 121,
                "RIST2": 110,
            }
        )

    def test_pvi_calculation_par_sample(self):
        """Verifies PVI formula (Plake et al., 1981) produces 7 for CIX and 24 for TTB."""
        cix_subtests = [49.0, 65.0, 61.0, 51.0]
        ttb_subtests = [49.0, 65.0, 61.0, 51.0, 88.0, 60.0, 91.0, 9.0]

        self.assertEqual(calculate_pvi(cix_subtests), 7)
        self.assertEqual(calculate_pvi(ttb_subtests), 24)

    def test_pvi_normative_evaluations(self):
        """Verifies prevalence classification for CIX and TTB PVI."""
        cix_eval = evaluate_cix_pvi(7)
        self.assertEqual(cix_eval.prevalence, ">20%")
        self.assertTrue(cix_eval.is_unitary)

        ttb_eval = evaluate_ttb_pvi(24)
        self.assertEqual(ttb_eval.prevalence, "1%")
        self.assertFalse(ttb_eval.is_unitary)

    def test_composite_indexes_and_percentiles(self):
        """Verifies standard scores and percentile rankings."""
        cix = self.isolator.indexes["CIX"]
        self.assertEqual(cix.standard_score, 112)
        self.assertAlmostEqual(cix.percentile, 78.8, places=1)
        self.assertEqual(cix.classification, "Above Average")

        cmx = self.isolator.indexes["CMX"]
        self.assertEqual(cmx.standard_score, 146)
        self.assertAlmostEqual(cmx.percentile, 99.9, places=1)
        self.assertEqual(cmx.classification, "Significantly Above Average / Very Superior")

        spi = self.isolator.indexes["SPI"]
        self.assertEqual(spi.standard_score, 100)
        self.assertAlmostEqual(spi.percentile, 50.0, places=1)
        self.assertEqual(spi.classification, "Average")

    def test_discrepancy_analysis(self):
        """Verifies discrepancy critical values and significance flags."""
        disc_map = {d.comparison_key: d for d in self.isolator.discrepancies}

        # VIX vs NIX: diff = 2 -> Not significant
        vix_nix = disc_map["VIX_vs_NIX"]
        self.assertEqual(vix_nix.difference, 2)
        self.assertFalse(vix_nix.stat_sig_05)
        self.assertFalse(vix_nix.stat_sig_01)
        self.assertEqual(vix_nix.prevalence, ">20%")

        # CIX vs CMX: diff = 34 -> Significant at p < .01
        cix_cmx = disc_map["CIX_vs_CMX"]
        self.assertEqual(cix_cmx.difference, 34)
        self.assertTrue(cix_cmx.stat_sig_05)
        self.assertTrue(cix_cmx.stat_sig_01)
        self.assertEqual(cix_cmx.prevalence, "5%")

        # SNT vs SPS: diff = 82 -> Significant at p < .01, 1% prevalence
        snt_sps = disc_map["SNT_vs_SPS"]
        self.assertEqual(snt_sps.difference, 82)
        self.assertTrue(snt_sps.stat_sig_01)
        self.assertEqual(snt_sps.prevalence, "1%")

    def test_telepractice_readiness_audit(self):
        """Verifies Wright (2018) telepractice rule: remote mode excludes SPI."""
        in_person = self.isolator.check_telepractice_readiness()
        self.assertEqual(len(in_person.excluded_subtests), 0)

        remote_iso = RIAS2Isolator(is_remote=True)
        remote_iso.set_all_t_scores(49, 65, 61, 51, 88, 60, 91, 9)
        remote_iso.calculate_all()
        tele = remote_iso.check_telepractice_readiness()
        self.assertTrue(tele.is_remote)
        self.assertIn("SNT", tele.excluded_subtests)
        self.assertIn("SPS", tele.excluded_subtests)
        self.assertIn("PERINGATAN TELEPRACTICE", tele.telepractice_guidance)

    def test_confounding_audit_motor_impairment(self):
        """Verifies motor-reduced CIX protects examinee with physical handicap."""
        audit = self.isolator.audit_confounding(has_motor_issue=True)
        self.assertTrue(audit.motor_confound_present)
        self.assertEqual(audit.wechsler_fsiq_penalty_approx, 12)
        self.assertIn("FSIQ diestimasi tertekan sebesar -12 poin", audit.audit_summary)

    def test_ai_benchmark_calibrator(self):
        """Verifies that AI benchmark calibration isolates g_AI from syntax errors."""
        res = calibrate_ai_reasoning_benchmark(
            model_name="Test-Agent",
            raw_reasoning_acc=90.0,
            context_retention_score=85.0,
            tool_syntax_error_rate=25.0,  # 25% formatting syntax errors
            token_latency_penalty=5.0,
        )
        self.assertGreater(res.calibrated_g_ai_score, 120.0)
        self.assertGreater(res.construct_irrelevant_loss_points, 10.0)
        self.assertIn("HIGH MOTOR/SYNTAX CONFOUND", res.verdict)


if __name__ == "__main__":
    unittest.main()
