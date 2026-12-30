#!/usr/bin/env python3
"""
test_kbit2_intelligent_testing_engine.py
========================================
Unit test suite untuk KBIT-2 Revised Intelligent Testing & NFFF Diagnostic Engine.

Menguji:
1. Replikasi Eksak Laporan Skor Resmi Pearson (Rosalind Sample, 11:0)
2. Akurasi Confidence Interval 90% dan Persentil
3. Evaluasi Diskrepansi Gf vs Gc dan Penentuan Unitary vs Non-Unitary Composite
4. Deteksi Pelanggaran Protokol Pearson (2022) Anti-Commingling
5. Protokol Teaching Items & Deteksi False Incompetence
6. AI Evaluation Bias Engine (Format Noise vs True Reasoning & Rasio Parrot)
"""

import sys
import os
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from kbit2_intelligent_testing_engine import (
    KBIT2PsychometricEngine,
    TeachingItemAuditor,
    PearsonAntiComminglingAuditor,
    AIEvaluationBiasEngine,
    score_to_percentile,
    get_descriptive_category,
    calculate_confidence_interval,
    RELIABILITY_VERBAL,
    RELIABILITY_NONVERBAL,
    RELIABILITY_COMPOSITE
)


class TestKBIT2PsychometricEngine(unittest.TestCase):

    def test_rosalind_pearson_official_replication(self):
        """Menguji kecocokan hasil dengan laporan resmi Pearson 2022 Rosalind Sample."""
        report = KBIT2PsychometricEngine.full_assessment(
            vk_scaled=19,
            rid_scaled=14,
            nvss=123,
            examinee_id="12345",
            age="11:0"
        )
        summary = report["summary_profile"]

        # 1. Standard Scores
        self.assertEqual(summary["verbal"]["standard_score"], 134)
        self.assertEqual(summary["nonverbal"]["standard_score"], 123)
        self.assertEqual(summary["iq_composite"]["standard_score"], 131)

        # 2. Descriptive Categories
        self.assertEqual(summary["verbal"]["descriptive_category"], "Upper extreme")
        self.assertEqual(summary["nonverbal"]["descriptive_category"], "Above average")
        self.assertEqual(summary["iq_composite"]["descriptive_category"], "Upper extreme")

        # 3. Percentiles
        self.assertGreaterEqual(summary["verbal"]["percentile_rank"], 98.0)
        self.assertGreaterEqual(summary["nonverbal"]["percentile_rank"], 93.0)
        self.assertGreaterEqual(summary["iq_composite"]["percentile_rank"], 97.0)

        # 4. Gf vs Gc Discrepancy
        gf_gc = report["discrepancy_analyses"]["gf_gc_comparison"]
        self.assertEqual(gf_gc["absolute_difference"], 11)
        self.assertEqual(gf_gc["significance"], "< .01")
        self.assertEqual(gf_gc["base_rate"], "> 16% (Sangat Lazim / Variasi Normal)")

        # 5. Subtest Scatter (Verbal Knowledge vs Riddles)
        sub_scatter = report["discrepancy_analyses"]["verbal_subtest_scatter"]
        self.assertEqual(sub_scatter["difference"], 5)
        self.assertEqual(sub_scatter["significance"], "< .01")
        self.assertEqual(sub_scatter["base_rate"], "<= 5% (Sangat Jarang)")

    def test_non_unitary_composite_immigrant_case(self):
        """Memverifikasi bahwa diskrepansi besar Gf-Gc memicu status NON-UNITARY."""
        report = KBIT2PsychometricEngine.full_assessment(
            vk_scaled=7,
            rid_scaled=8,
            nvss=128,
            examinee_id="IM-002"
        )
        gf_gc = report["discrepancy_analyses"]["gf_gc_comparison"]
        self.assertFalse(gf_gc["is_unitary"])
        self.assertEqual(gf_gc["composite_verdict"], "NON-UNITARY COMPOSITE")
        self.assertIn("PERINGATAN INTELLIGENT TESTING", gf_gc["clinical_guidance"])
        self.assertGreater(gf_gc["absolute_difference"], 20)

    def test_unitary_composite_normal_case(self):
        """Memverifikasi profil seimbang menghasilkan status UNITARY."""
        report = KBIT2PsychometricEngine.full_assessment(
            vk_scaled=10,
            rid_scaled=10,
            nvss=102,
            examinee_id="NORM-001"
        )
        gf_gc = report["discrepancy_analyses"]["gf_gc_comparison"]
        self.assertTrue(gf_gc["is_unitary"])
        self.assertEqual(gf_gc["composite_verdict"], "UNITARY COMPOSITE")

    def test_descriptive_categories(self):
        """Memverifikasi seluruh rentang klasifikasi deskriptif."""
        self.assertEqual(get_descriptive_category(135), "Upper extreme")
        self.assertEqual(get_descriptive_category(125), "Above average")
        self.assertEqual(get_descriptive_category(100), "Average")
        self.assertEqual(get_descriptive_category(78), "Below average")
        self.assertEqual(get_descriptive_category(65), "Lower extreme")

    def test_confidence_intervals(self):
        """Memverifikasi batas bawah dan atas CI 90%."""
        low, high = calculate_confidence_interval(100, RELIABILITY_COMPOSITE, 0.90)
        self.assertLess(low, 100)
        self.assertGreater(high, 100)
        self.assertAlmostEqual(high - low, 10, delta=2)


class TestTeachingItemAuditor(unittest.TestCase):

    def test_teaching_item_compliance(self):
        """Menguji kepatuhan penuh ketika tidak ada kesalahan sample."""
        res = TeachingItemAuditor.audit_administration(
            sample_item_errors=0,
            corrective_feedback_given=True,
            rule_reclarified=True,
            examinee_retested_on_sample=True
        )
        self.assertEqual(res["compliance_status"], "COMPLIANT (Sesuai Manual Pearson 2022)")
        self.assertEqual(res["false_incompetence_risk"], "LOW")
        self.assertEqual(res["integrity_score"], 100)

    def test_teaching_item_critical_violation(self):
        """Menguji deteksi risiko False Incompetence tinggi saat intervensi diabaikan."""
        res = TeachingItemAuditor.audit_administration(
            sample_item_errors=2,
            corrective_feedback_given=False,
            rule_reclarified=False,
            examinee_retested_on_sample=False
        )
        self.assertEqual(res["false_incompetence_risk"], "HIGH")
        self.assertIn("CRITICAL VIOLATION", res["compliance_status"])
        self.assertEqual(res["integrity_score"], 30)
        self.assertGreater(len(res["violations_logged"]), 0)


class TestPearsonAntiComminglingAuditor(unittest.TestCase):

    def test_full_compliance(self):
        """Memverifikasi materi murni KBIT-2 Revised lulus 100%."""
        res = PearsonAntiComminglingAuditor.audit_materials(
            record_form_version="2022_Revised",
            stimulus_book_version="2022_Revised",
            norm_table_year=2021,
            administered_matches_item=False,
            administered_deprecated_riddles=False,
            scoring_system="Q-global_Revised"
        )
        self.assertTrue(res["is_psychometrically_valid"])
        self.assertEqual(res["integrity_score"], 100)
        self.assertEqual(res["legal_status"], "ADM-VALID")
        self.assertEqual(len(res["critical_violations"]), 0)

    def test_commingling_nullity(self):
        """Memverifikasi percampuran form lama dan stimulus baru memicu pembatalan hukum."""
        res = PearsonAntiComminglingAuditor.audit_materials(
            record_form_version="2004",
            stimulus_book_version="2022_Revised",
            norm_table_year=2004,
            administered_matches_item=True,
            administered_deprecated_riddles=True,
            scoring_system="Legacy_2004"
        )
        self.assertFalse(res["is_psychometrically_valid"])
        self.assertEqual(res["legal_status"], "ADM-NULL")
        self.assertIn("PSYCHOMETRIC NULLITY", res["verdict"])
        self.assertGreater(len(res["critical_violations"]), 1)


class TestAIEvaluationBiasEngine(unittest.TestCase):

    def test_false_incompetence_detection_in_llm(self):
        """Menguji identifikasi model yang gagal zero-shot murni karena instructional noise."""
        ai_res = AIEvaluationBiasEngine.audit_llm_benchmark(
            model_name="FragileModel-7B",
            zero_shot_accuracy=0.35,
            few_shot_calibrated_acc=0.88,
            format_compliance_rate=0.60,
            gf_score_novel_reasoning=0.45,
            gc_score_parametric_trivia=0.85
        )
        self.assertEqual(ai_res["format_audit"]["noise_level"], "HIGH")
        self.assertIn("FALSE INCOMPETENCE TERDETEKSI", ai_res["format_audit"]["diagnosis"])

    def test_stochastic_parrot_divergence(self):
        """Menguji deteksi rasio parrot tinggi (Gc >> Gf)."""
        ai_res = AIEvaluationBiasEngine.audit_llm_benchmark(
            model_name="TriviaTitan-70B",
            zero_shot_accuracy=0.80,
            few_shot_calibrated_acc=0.85,
            format_compliance_rate=0.98,
            gf_score_novel_reasoning=0.35,
            gc_score_parametric_trivia=0.92
        )
        self.assertIn("STOCHASTIC PARROT", ai_res["cognitive_profile"]["profile_category"])
        self.assertFalse(ai_res["cognitive_profile"]["is_unitary_intelligence"])
        self.assertGreater(ai_res["cognitive_profile"]["parrot_memorization_ratio"], 1.5)


if __name__ == "__main__":
    unittest.main()
