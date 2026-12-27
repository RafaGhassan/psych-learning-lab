#!/usr/bin/env python3
"""
test_kbit2_floor_and_fragility_auditor.py
-----------------------------------------
Unit tests untuk kbit2_floor_and_fragility_auditor.py.
Memverifikasi:
- Konversi skor psikometri, SEM, CI 95%
- Deteksi Efek Lantai (Floor Effect) & Risiko False Incompetence
- Kerapuhan Subtes Tunggal Matrices vs Komposit Ganda Verbal
- Algoritma Triase Klinis 3-Tier
- Simulasi Monte Carlo Populasi Khusus (Esbensen et al., 2022)
- Auditor Zero-Score Collapse Evaluasi AI
"""

import sys
import unittest
from pathlib import Path

# Memastikan modul direktori lokal terbaca
sys.path.insert(0, str(Path(__file__).parent.resolve()))

from kbit2_floor_and_fragility_auditor import (
    KBIT2FloorAndFragilityAuditor,
    raw_to_scaled_score,
    raw_matrices_to_nonverbal_ss,
    simulate_population_floor,
    audit_llm_zero_score_collapse,
    SEM_VERBAL,
    SEM_NONVERBAL,
    SEM_COMPOSITE,
    SE_DIFF_GC_GF,
    CRIT_DIFF_P05,
    CRIT_DIFF_P01,
    PRESET_CASE_STUDIES,
    LLM_PRESET_EVAL_CASES,
)


class TestKBIT2Psychometrics(unittest.TestCase):

    def setUp(self):
        self.auditor = KBIT2FloorAndFragilityAuditor()

    def test_scaled_score_bounds(self):
        # Raw 0 harus menghasilkan skor batas bawah 1.0
        self.assertEqual(raw_to_scaled_score(0, 60, 10.0, "verbal_knowledge"), 1.0)
        # Raw maksimal harus berada di kisaran 18-19
        max_scaled = raw_to_scaled_score(60, 60, 10.0, "verbal_knowledge")
        self.assertTrue(17.0 <= max_scaled <= 19.0)

    def test_matrices_floor_truncation(self):
        # Sesuai norma KBIT-2 Revised, raw score 0 atau 1 pada Matrices menghasilkan flat SS=40
        self.assertEqual(raw_matrices_to_nonverbal_ss(0), 40.0)
        self.assertEqual(raw_matrices_to_nonverbal_ss(1), 40.0)
        # Raw score lebih tinggi harus di atas 40
        self.assertGreater(raw_matrices_to_nonverbal_ss(5), 40.0)

    def test_sem_and_critical_differences(self):
        self.assertAlmostEqual(SEM_VERBAL, 4.50, delta=0.1)
        self.assertAlmostEqual(SEM_NONVERBAL, 6.00, delta=0.1)
        self.assertAlmostEqual(SEM_COMPOSITE, 3.97, delta=0.1)
        self.assertAlmostEqual(SE_DIFF_GC_GF, 7.50, delta=0.1)
        self.assertAlmostEqual(CRIT_DIFF_P05, 14.7, delta=0.2)
        self.assertAlmostEqual(CRIT_DIFF_P01, 19.3, delta=0.2)


class TestClinicalAuditAndTriage(unittest.TestCase):

    def setUp(self):
        self.auditor = KBIT2FloorAndFragilityAuditor()

    def test_case_a_down_syndrome_floor_tier3(self):
        case_a = PRESET_CASE_STUDIES[0]
        rep = self.auditor.audit_subject(
            subject_id=case_a["subject_id"],
            age_years=case_a["age"],
            verbal_knowledge_raw=case_a["vk_raw"],
            riddles_raw=case_a["rid_raw"],
            matrices_raw=case_a["mat_raw"],
            clinical_profile=case_a["clinical_profile"],
        )
        self.assertTrue(rep.floor_effect_detected)
        self.assertEqual(rep.scales["nonverbal"].standard_score, 40.0)
        self.assertEqual(rep.triage_tier, 3)
        self.assertGreaterEqual(rep.false_incompetence_risk, 0.80)
        self.assertTrue(any("KABC-II NU" in t for t in rep.escalation_targets))
        self.assertTrue(any("Vineland-3" in t for t in rep.escalation_targets))

    def test_case_b_adhd_single_subtest_fragility_tier2(self):
        case_b = PRESET_CASE_STUDIES[1]
        rep = self.auditor.audit_subject(
            subject_id=case_b["subject_id"],
            age_years=case_b["age"],
            verbal_knowledge_raw=case_b["vk_raw"],
            riddles_raw=case_b["rid_raw"],
            matrices_raw=case_b["mat_raw"],
            clinical_profile=case_b["clinical_profile"],
        )
        self.assertFalse(rep.floor_effect_detected)
        self.assertTrue(rep.single_subtest_fragility_detected)
        self.assertTrue(rep.is_discrepancy_significant_p01)
        self.assertTrue(rep.is_discrepancy_abnormal)
        self.assertEqual(rep.triage_tier, 2)
        self.assertIn("PERINGATAN AUDIT", rep.triage_recommendation)

    def test_case_c_normative_pass_tier1(self):
        case_c = PRESET_CASE_STUDIES[2]
        rep = self.auditor.audit_subject(
            subject_id=case_c["subject_id"],
            age_years=case_c["age"],
            verbal_knowledge_raw=case_c["vk_raw"],
            riddles_raw=case_c["rid_raw"],
            matrices_raw=case_c["mat_raw"],
            clinical_profile=case_c["clinical_profile"],
        )
        self.assertFalse(rep.floor_effect_detected)
        self.assertFalse(rep.single_subtest_fragility_detected)
        self.assertFalse(rep.is_discrepancy_significant_p05)
        self.assertEqual(rep.triage_tier, 1)
        self.assertIn("SKRINING VALID", rep.triage_recommendation)


class TestMonteCarloAndLLMEval(unittest.TestCase):

    def test_monte_carlo_population_floor(self):
        sim = simulate_population_floor(
            population_name="Sindrom Down Test",
            n_samples=1000,
            true_theta_mean=-2.70,
            true_theta_sd=0.90,
            seed=123,
        )
        self.assertTrue(30.0 <= sim["kbit2_floor_truncation_rate_pct"] <= 45.0)
        self.assertLess(sim["deep_battery_floor_rate_pct"], 10.0)
        self.assertGreater(sim["variance_retention_ratio"], 0.8)

    def test_llm_zero_score_collapse_audit(self):
        res = audit_llm_zero_score_collapse(
            benchmark_name="Test-LLM-Benchmark",
            eval_cases=LLM_PRESET_EVAL_CASES,
        )
        self.assertEqual(res.total_test_items, 10)
        self.assertEqual(res.syntax_formatting_floor_errors, 4)
        self.assertGreater(res.latent_reasoning_rubric_score_pct, res.binary_accuracy_pct)
        self.assertTrue(0.0 <= res.variance_preservation_index <= 1.0)
        self.assertIn("SANGAT TINGGI", res.false_incompetence_model_label_risk)
        self.assertGreaterEqual(len(res.mitigation_guardrails), 4)


if __name__ == "__main__":
    unittest.main()
