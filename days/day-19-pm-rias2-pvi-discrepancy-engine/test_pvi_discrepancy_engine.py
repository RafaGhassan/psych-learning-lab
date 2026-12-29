#!/usr/bin/env python3
"""Unit tests for Profile Variability Index (PVI) & Discrepancy Engine.

Verifies:
1. Plake, Reynolds, & Gutkin (1981) PVI formula accuracy
2. PAR 2026 Sample Client profile replication (PVI CIX=7, TTB=24)
3. Dual-criteria discrepancy logic (statistical significance vs base rate prevalence)
4. AI LLM Jagged Frontier & Scatter Penalty calculations
5. Edge cases and invalid inputs
"""

import math
import unittest

from pvi_discrepancy_engine import (
    SubtestInput,
    audit_llm_jagged_frontier,
    audit_rias2_cognitive_profile,
    calculate_plake_pvi,
    compute_standard_index,
)


class TestPlakePVI(unittest.TestCase):
    """Test Plake et al. (1981) Profile Variability Index calculations."""

    def test_uniform_scores_zero_pvi(self):
        """Uniform scores should yield PVI of 0."""
        scores = [50.0, 50.0, 50.0, 50.0]
        res = calculate_plake_pvi(scores, "CIX")
        self.assertEqual(res.pvi_raw, 0)
        self.assertEqual(res.sum_squared_deviations, 0.0)
        self.assertEqual(res.base_rate_str, ">20%")
        self.assertFalse(res.is_scatter_severe)

    def test_par_2026_sample_client_cix_pvi(self):
        """PAR 2026 Sample Client CIX (49, 65, 61, 51) must yield PVI raw = 7."""
        cix_scores = [49.0, 65.0, 61.0, 51.0]
        res = calculate_plake_pvi(cix_scores, "CIX")
        self.assertEqual(res.pvi_raw, 7)
        self.assertAlmostEqual(res.mean_t, 56.5, places=1)
        self.assertAlmostEqual(res.sum_squared_deviations, 179.0, places=1)
        self.assertEqual(res.base_rate_str, ">20%")
        self.assertFalse(res.is_scatter_severe)

    def test_par_2026_sample_client_ttb_pvi(self):
        """PAR 2026 Sample Client TTB (all 8 subtests) must yield PVI raw = 24."""
        ttb_scores = [49.0, 65.0, 61.0, 51.0, 88.0, 60.0, 91.0, 9.0]
        res = calculate_plake_pvi(ttb_scores, "TTB")
        self.assertEqual(res.pvi_raw, 24)
        self.assertAlmostEqual(res.mean_t, 59.25, places=2)
        self.assertAlmostEqual(res.sum_squared_deviations, 4569.5, places=1)
        self.assertEqual(res.base_rate_str, "<=1%")
        self.assertTrue(res.is_scatter_severe)

    def test_invalid_length_raises(self):
        """Scores array with less than 2 items should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_plake_pvi([50.0], "CIX")


class TestDualCriteriaDiscrepancy(unittest.TestCase):
    """Test dual-criteria discrepancy logic."""

    def setUp(self):
        self.sample_inp = SubtestInput(
            gwh=49.0, vrz=65.0, oio=61.0, whm=51.0,
            vrm=88.0, nvm=60.0, snt=91.0, sps=9.0,
        )
        self.report = audit_rias2_cognitive_profile(self.sample_inp, "Sample Client")

    def test_index_calculations(self):
        """Verify standard composite indices."""
        self.assertEqual(self.report.indices.vix, 111.0)
        self.assertEqual(self.report.indices.nix, 109.0)
        self.assertEqual(self.report.indices.cix, 110.0)
        self.assertEqual(self.report.indices.cmx, 144.0)
        self.assertEqual(self.report.indices.spi, 98.0)

    def test_vix_nix_discrepancy(self):
        """VIX vs NIX: diff = 2, non-significant, base rate >20%."""
        d = next(item for item in self.report.discrepancies if item.pair_name == "VIX vs NIX")
        self.assertEqual(d.difference, 2.0)
        self.assertFalse(d.is_stat_sig_05)
        self.assertFalse(d.is_stat_sig_01)
        self.assertEqual(d.base_rate_str, ">20%")
        self.assertFalse(d.is_clinically_uncommon)

    def test_cix_cmx_discrepancy(self):
        """CIX vs CMX: diff = 34, significant (p < .01), base rate <= 5% (abnormal)."""
        d = next(item for item in self.report.discrepancies if item.pair_name == "CIX vs CMX")
        self.assertEqual(d.difference, 34.0)
        self.assertTrue(d.is_stat_sig_05)
        self.assertTrue(d.is_stat_sig_01)
        self.assertEqual(d.base_rate_str, "<=5%")
        self.assertTrue(d.is_clinically_uncommon)

    def test_cix_spi_dual_criteria_paradox(self):
        """CIX vs SPI: diff = 12, stat sig (p < .01) BUT common (>20% base rate)."""
        d = next(item for item in self.report.discrepancies if item.pair_name == "CIX vs SPI")
        self.assertEqual(d.difference, 12.0)
        self.assertTrue(d.is_stat_sig_05)
        self.assertTrue(d.is_stat_sig_01)
        self.assertEqual(d.base_rate_str, ">20%")
        self.assertFalse(d.is_clinically_uncommon)

    def test_single_score_fallacy_flagged(self):
        """Due to extreme TTB PVI (24, <=1%) and multiple rare discrepancies, single score must be flagged invalid."""
        self.assertFalse(self.report.single_score_valid)
        self.assertTrue(any("PERINGATAN SCATTER" in s for s in self.report.diagnostic_summary))


class TestAIJaggedFrontier(unittest.TestCase):
    """Test AI capability scatter auditing and Jagged Frontier metrics."""

    def test_cohesive_vs_jagged_model_comparison(self):
        """Both models have 82.5% mean, but vastly different scatter and production readiness."""
        alpha_scores = {
            "code": 84.0, "math": 82.0, "spatial": 81.0, "ambig": 83.0,
            "context": 85.0, "safety": 80.0, "speed": 83.0, "calib": 82.0,
        }
        beta_scores = {
            "code": 99.0, "math": 98.0, "spatial": 60.0, "ambig": 65.0,
            "context": 98.0, "safety": 42.0, "speed": 99.0, "calib": 99.0,
        }
        rep_alpha = audit_llm_jagged_frontier("Model Alpha", alpha_scores, lambda_penalty=0.5)
        rep_beta = audit_llm_jagged_frontier("Model Beta", beta_scores, lambda_penalty=0.5)

        self.assertAlmostEqual(rep_alpha.mean_score, 82.5, places=1)
        self.assertAlmostEqual(rep_beta.mean_score, 82.5, places=1)

        # Alpha is cohesive
        self.assertLess(rep_alpha.pvi_llm, 50.0)
        self.assertEqual(rep_alpha.single_score_fallacy_risk, "LOW (Cohesive Capability Profile)")
        self.assertGreater(rep_alpha.production_readiness_score, 78.0)
        self.assertIn("APPROVED", rep_alpha.deployment_verdict)

        # Beta is critically jagged
        self.assertGreater(rep_beta.pvi_llm, 2000.0)
        self.assertIn("CRITICAL", rep_beta.single_score_fallacy_risk)
        self.assertLess(rep_beta.production_readiness_score, 60.0)
        self.assertIn("BLOCKED", rep_beta.deployment_verdict)
        self.assertTrue(len(rep_beta.automation_bias_hazards) > 0)


if __name__ == "__main__":
    unittest.main()
