#!/usr/bin/env python3
"""Unit tests for Iceberg & KSAO Behavioral Auditor CLI Tooling.

Uses Python standard library `unittest`. Zero external dependencies.
"""

import sys
import unittest
from pathlib import Path

# Add current folder to sys.path
CURRENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(CURRENT_DIR))

from iceberg_auditor import IcebergKSAOAuditor, run_benchmark


class TestIcebergKSAOAuditor(unittest.TestCase):
    def setUp(self):
        self.auditor = IcebergKSAOAuditor()

    def test_buzzword_inflation_detection(self):
        """Tests that high jargon without actions produces high SBII and a threshold score."""
        text = (
            "Sistem kami menggunakan Kubernetes, Kafka event bus, Istio service mesh, "
            "dan multi-region cloud AWS dengan SLA 99.99%. Kami selalu mengikuti SOP devops."
        )
        res = self.auditor.audit(text, target_role="Cloud Engineer", complexity_level=3)
        self.assertGreaterEqual(res.buzzword_inflation_index, 60.0)
        self.assertLessEqual(res.synthesized_score, 2.5)
        self.assertIn("SURFACE BUZZWORD INFLATION", " ".join(res.warnings))

    def test_star_performer_detection(self):
        """Tests that deep subsurface behavior with active verbs achieves high rating."""
        text = (
            "Ketika retensi pengguna anjlok 18%, saya menolak berasumsi pada klaim umum. "
            "Saya menganalisis data log untuk mengisolasi anomali, mendiagnosis akar masalah "
            "pada onboarding, dan merombak playbook. Saya bertanggung jawab penuh atas risiko, "
            "mengalkulasi dampak, dan berhasil melampaui target awal sebesar 24%."
        )
        res = self.auditor.audit(text, target_role="Product Lead", complexity_level=3)
        self.assertGreaterEqual(res.synthesized_score, 4.5)
        self.assertGreater(res.depth_ratio, 0.40)
        self.assertGreaterEqual(res.action_verb_count, 4)
        self.assertEqual(res.performance_tier, "Star Performer (Pembeda Superior Spencer & Spencer)")

    def test_passive_adjective_empty_claim(self):
        """Tests that self-praise clichés without events produce low score (Lapisan Nol)."""
        text = (
            "Saya adalah orang yang sangat ramah, rajin, disiplin, dan bertanggung jawab. "
            "Saya selalu bekerja keras, sabar, dan loyal kepada perusahaan."
        )
        res = self.auditor.audit(text, target_role="Staff", complexity_level=2)
        self.assertLessEqual(res.synthesized_score, 1.5)
        self.assertEqual(res.action_verb_count, 0)
        self.assertIn("KLAIM SIFAT PASIF", " ".join(res.warnings))

    def test_mcclelland_anomaly(self):
        """Tests that high academic brags with zero practical business impact are flagged."""
        text = (
            "Saya lulusan terbaik dengan predikat cum laude. Saya menguasai teori deep learning "
            "transformer dan membaca 15 paper arXiv. Secara matematis data berisik tidak akan konvergen optimal."
        )
        res = self.auditor.audit(text, target_role="Data Scientist", complexity_level=3)
        self.assertTrue(res.mcclelland_anomaly_detected)
        self.assertLessEqual(res.synthesized_score, 2.2)
        self.assertIn("ANOMALI MCCLELLAND 1973", " ".join(res.warnings))

    def test_we_shielding_detection(self):
        """Tests that excessive 'kami' without 'saya' triggers we-shielding warning."""
        text = (
            "Tim kami meluncurkan kampanye baru. Kami berdiskusi dengan manajemen, divisi kami "
            "mempersiapkan material, dan kami memutuskan untuk merilisnya bulan depan."
        )
        res = self.auditor.audit(text, target_role="Marketing Specialist", complexity_level=2)
        self.assertTrue(res.we_shielding_flag)
        self.assertLess(res.agency_index, 0.40)

    def test_sonar_probing_generation(self):
        """Tests that missing subsurface layers trigger relevant sonar probing questions."""
        text = "Saya mengerti teori scrum dan kanban serta menggunakan jira setiap hari."
        res = self.auditor.audit(text, target_role="Scrum Master", complexity_level=3)
        self.assertGreaterEqual(len(res.sonar_probing_questions), 2)
        # Should contain question probing for ability or accountability
        all_q = " ".join(res.sonar_probing_questions)
        self.assertTrue("akar masalah" in all_q or "peristiwa" in all_q or "tanggung jawab" in all_q)

    def test_benchmark_suite_pass_rate(self):
        """Tests that the full 8-case benchmark achieves 100% pass rate."""
        exit_code = run_benchmark(self.auditor)
        self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
