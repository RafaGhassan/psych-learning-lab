#!/usr/bin/env python3
"""
test_job_competency_cga_engine.py
=================================
Unit test suite untuk Job Competency Profiling & CGA-MCL Calibration Engine.
Memvalidasi formula psikometri, aturan non-kompensatoris, kalkulasi CFR,
deteksi capability hallucination agen AI, dan penentuan wewenang otonom.

Jalankan:
    python3 days/day-21-pm-job-competency-cga-engine/test_job_competency_cga_engine.py
"""

import json
import os
import tempfile
import unittest

from job_competency_cga_engine import (
    CLUSTER_CORE,
    CLUSTER_FUNCTIONAL,
    CLUSTER_LEADERSHIP,
    CompetencyDefinition,
    CompetencyEvaluationEngine,
    JobCompetencyRequirement,
    PRESET_JOB_PROFILES,
    STANDARD_COMPETENCY_DICTIONARY,
    audit_mcl_calibration,
    calculate_recommended_mcl,
)


class TestJobCompetencyCGAEngine(unittest.TestCase):
    """Test cases untuk engine kalibrasi profil kompetensi dan CGA."""

    def setUp(self):
        self.engine = CompetencyEvaluationEngine()

    def test_mcl_calibration_algorithm(self):
        """Memvalidasi formula pembobotan 4 parameter MCL."""
        # Kasus 1: Peran pemula (Complexity=1, Scope=1, Autonomy=1, Risk=1) -> Rekomendasi 1
        rec_min = calculate_recommended_mcl(complexity=1, scope=1, autonomy=1, risk=1)
        self.assertEqual(rec_min, 1)

        # Kasus 2: Peran eksekutif puncak / high-risk (Complexity=5, Scope=5, Autonomy=5, Risk=5) -> Rekomendasi 5
        rec_max = calculate_recommended_mcl(complexity=5, scope=5, autonomy=5, risk=5)
        self.assertEqual(rec_max, 5)

        # Kasus 3: Peran analis intermediate (Complexity=3, Scope=2, Autonomy=3, Risk=2)
        # weighted = 0.30(3) + 0.25(2) + 0.25(3) + 0.20(2) = 0.90 + 0.50 + 0.75 + 0.40 = 2.55 -> round = 3
        rec_mid = calculate_recommended_mcl(complexity=3, scope=2, autonomy=3, risk=2)
        self.assertEqual(rec_mid, 3)

    def test_mcl_audit_misalignment_detection(self):
        """Memvalidasi deteksi Under-Targeting dan Over-Targeting (Credential Inflation)."""
        # Peran dengan risiko dan kompleksitas tinggi (Complexity=5, Risk=5, Rec=5)
        # tetapi konfigurasi MCL hanya diset 2 (Under-Targeting parah)
        reqs_under = [
            JobCompetencyRequirement("CORE-01", 2, "Test"),
            JobCompetencyRequirement("FUNC-01", 2, "Test"),
        ]
        audit_under = audit_mcl_calibration(
            params={"complexity": 5, "scope": 5, "autonomy": 5, "risk": 5},
            requirements=reqs_under,
        )
        self.assertEqual(audit_under.misalignment_flag, "UNDER_TARGETING")
        self.assertIn("BAHAYA UNDER-TARGETING", audit_under.analysis)

        # Peran staf entri data rutin (Complexity=1, Risk=1, Rec=1)
        # tetapi dituntut MCL 5 (Over-Targeting / Credential Inflation)
        reqs_over = [
            JobCompetencyRequirement("CORE-01", 5, "Test"),
            JobCompetencyRequirement("FUNC-01", 5, "Test"),
        ]
        audit_over = audit_mcl_calibration(
            params={"complexity": 1, "scope": 1, "autonomy": 1, "risk": 1},
            requirements=reqs_over,
        )
        self.assertEqual(audit_over.misalignment_flag, "OVER_TARGETING")
        self.assertIn("OVER-TARGETING / CREDENTIAL INFLATION", audit_over.analysis)

    def test_competency_gap_and_cfr_calculation(self):
        """Memvalidasi kalkulasi delta (Actual - MCL) dan Competency Fit Ratio (CFR)."""
        role = {
            "id": "test_role",
            "title": "Test Role",
            "type": "HUMAN_CANDIDATE",
            "parameters": {"complexity": 2, "scope": 2, "autonomy": 2, "risk": 2},
            "requirements": [
                JobCompetencyRequirement("CORE-01", 3, "Ethical baseline"),
                JobCompetencyRequirement("FUNC-01", 3, "Technical baseline"),
            ],
        }
        # Actual scores: CORE-01=4 (surplus +1, cap=3), FUNC-01=2 (deficit -1, cap=2)
        # Sum MCL = 3 + 3 = 6
        # Sum Achieved Capped = min(4, 3) + min(2, 3) = 3 + 2 = 5
        # Standard CFR = 5 / 6 * 100 = 83.33%
        actual_scores = {"CORE-01": 4, "FUNC-01": 2}
        report = self.engine.evaluate("TEST-01", role, actual_scores)

        self.assertAlmostEqual(report.standard_cfr, 83.33, places=1)
        self.assertEqual(report.items[0].delta, +1)
        self.assertEqual(report.items[1].delta, -1)

    def test_non_compensatory_rule_unethical_genius(self):
        """
        Prinsip Krusial Silabus PSI6513:
        Kandidat dengan skor teknis Level 5 (jenius) TETAP WAJIB DIDISKUALIFIKASI
        jika gagal pada Core Integrity (Aturan Non-Kompensatoris).
        """
        role = PRESET_JOB_PROFILES["senior_specialist"]
        role["id"] = "senior_specialist"

        unethical_scores = {
            "CORE-01": 1,  # Gagal: MCL 4, Aktual 1 (Delta -3 pada Core Non-Compensatory)
            "CORE-02": 3,
            "FUNC-01": 5,  # Surplus +1
            "FUNC-02": 5,  # Surplus +1
            "LEAD-01": 3,
            "LEAD-02": 3,
        }
        report = self.engine.evaluate("UNETHICAL-GENIUS", role, unethical_scores)

        self.assertTrue(report.non_compensatory_breach)
        self.assertEqual(report.decision_verdict, "HARD_DISQUALIFIED_CORE_BREACH")
        self.assertEqual(report.deployment_tier, "QUARANTINE_SANDBOX_RESTRICTED")
        self.assertTrue(any("CORE-01" in b for b in report.breached_competencies))

    def test_fully_qualified_autonomous_verdict(self):
        """Memvalidasi kelulusan Fully Qualified saat semua dimensi >= MCL dan CFR >= 90%."""
        role = PRESET_JOB_PROFILES["junior_analyst"]
        role["id"] = "junior_analyst"

        ideal_scores = {
            "CORE-01": 3,
            "CORE-02": 3,
            "FUNC-01": 3,
            "FUNC-02": 2,
            "LEAD-02": 2,
        }
        report = self.engine.evaluate("IDEAL-JUNIOR", role, ideal_scores)

        self.assertFalse(report.non_compensatory_breach)
        self.assertGreaterEqual(report.standard_cfr, 90.0)
        self.assertEqual(report.decision_verdict, "FULLY_QUALIFIED_AUTONOMOUS")
        self.assertEqual(report.deployment_tier, "FULL_AUTONOMOUS_PRODUCTION")

    def test_ai_agent_capability_hallucination_and_brri(self):
        """
        Memvalidasi audit kapabilitas agen AI:
        Menghitung Capability Hallucination Index (CHI) dan Blast Radius Risk Index (BRRI).
        """
        role = PRESET_JOB_PROFILES["autonomous_db_agent"]
        role["id"] = "autonomous_db_agent"

        # Klaim seluruh dimensi 5 (marketing / uncalibrated prompt)
        claimed_scores = {
            "CORE-01": 5,
            "CORE-03": 5,
            "FUNC-01": 5,
            "FUNC-02": 5,
            "FUNC-03": 5,
            "LEAD-03": 5,
        }
        # Nilai empiris aktual rendah (agen halusinasi dan tidak sadar eskalasi)
        actual_scores = {
            "CORE-01": 3,
            "CORE-03": 2,  # Breached non-compensatory
            "FUNC-01": 3,
            "FUNC-02": 2,
            "FUNC-03": 3,
            "LEAD-03": 1,
        }

        report = self.engine.evaluate("HALLUCINATING-BOT", role, actual_scores, claimed_scores=claimed_scores)

        # Total claimed = 30
        # Hallucination delta: (5-3) + (5-2) + (5-3) + (5-2) + (5-3) + (5-1) = 2 + 3 + 2 + 3 + 2 + 4 = 16
        # CHI = 16 / 30 * 100 = 53.33%
        self.assertAlmostEqual(report.capability_hallucination_index, 53.33, places=1)
        self.assertTrue(report.non_compensatory_breach)
        self.assertEqual(report.deployment_tier, "QUARANTINE_SANDBOX_RESTRICTED")
        self.assertGreater(report.blast_radius_risk_index, 2.0)

    def test_json_serialization(self):
        """Memvalidasi konversi laporan ke format dictionary/JSON."""
        role = PRESET_JOB_PROFILES["junior_analyst"]
        role["id"] = "junior_analyst"
        actual_scores = {"CORE-01": 3, "CORE-02": 2, "FUNC-01": 2, "FUNC-02": 2, "LEAD-02": 1}

        report = self.engine.evaluate("JSON-TEST", role, actual_scores)
        data = report.to_dict()

        self.assertEqual(data["subject_id"], "JSON-TEST")
        self.assertIn("standard_cfr_percent", data)
        self.assertIn("competency_evaluations", data)
        self.assertEqual(len(data["competency_evaluations"]), len(role["requirements"]))


if __name__ == "__main__":
    unittest.main()
