#!/usr/bin/env python3
"""
test_telepractice_parity_auditor.py
===================================
Unit Test Suite untuk Engine Audit Ekuivalensi Tele-Assessment KBIT-2 Revised
& Simulator Paritas Evaluasi AI (telepractice_parity_auditor.py).
"""

import json
import subprocess
import unittest

from telepractice_parity_auditor import (
    AuditStatus,
    DeviceType,
    FacilitatorPosition,
    TelepracticeParityAuditor,
    PRESET_SCENARIOS,
    build_parser,
    run_audit
)


class TestTelepracticeParityAuditor(unittest.TestCase):

    def test_visual_angle_calculation(self):
        # Layar 15.6 inci pada jarak 50 cm
        angle = TelepracticeParityAuditor.calculate_visual_angle(15.6, 50.0)
        self.assertGreater(angle, 15.0)
        self.assertLess(angle, 30.0)

        # Layar lebih kecil pada jarak yang sama harus memiliki sudut pandang lebih sempit
        angle_small = TelepracticeParityAuditor.calculate_visual_angle(6.5, 50.0)
        self.assertLess(angle_small, angle)

    def test_display_audit_pearson_compliant(self):
        res = TelepracticeParityAuditor.audit_display(
            screen_diagonal=24.0,
            stimulus_diagonal=12.0,
            device_type=DeviceType.DESKTOP,
            is_fullscreen=True,
            viewing_distance_cm=50.0
        )
        self.assertEqual(res.status, AuditStatus.PASS)
        self.assertEqual(len(res.violations), 0)
        self.assertEqual(res.acuity_drag_points, 0.0)
        self.assertGreaterEqual(res.screen_diagonal_inches, 15.0)

    def test_display_audit_smartphone_prohibition(self):
        res = TelepracticeParityAuditor.audit_display(
            screen_diagonal=6.5,
            stimulus_diagonal=5.5,
            device_type=DeviceType.SMARTPHONE,
            is_fullscreen=False,
            viewing_distance_cm=30.0
        )
        self.assertEqual(res.status, AuditStatus.CRITICAL_FAIL)
        self.assertTrue(any("DILARANG KERAS" in v for v in res.violations))
        self.assertTrue(any("melanggar batas minimal Pearson" in v for v in res.violations))
        self.assertGreater(res.acuity_drag_points, 5.0)

    def test_facilitator_audit_clean_supervision(self):
        res = TelepracticeParityAuditor.audit_facilitator(
            has_dual_camera=True,
            facilitator_position=FacilitatorPosition.BEHIND_OUT_OF_VIEW,
            verbal_prompts_count=0,
            gestural_cues_count=0
        )
        self.assertEqual(res.status, AuditStatus.PASS)
        self.assertEqual(len(res.violations), 0)
        self.assertEqual(res.clever_hans_index, 0.0)
        self.assertEqual(res.inflation_points, 0.0)

    def test_facilitator_audit_clever_hans_contamination(self):
        res = TelepracticeParityAuditor.audit_facilitator(
            has_dual_camera=False,
            facilitator_position=FacilitatorPosition.IN_FRONT_DIRECT,
            verbal_prompts_count=2,
            gestural_cues_count=3
        )
        self.assertEqual(res.status, AuditStatus.CRITICAL_FAIL)
        self.assertGreaterEqual(res.clever_hans_index, 0.50)
        self.assertGreater(res.inflation_points, 4.0)
        self.assertTrue(any("Clever Hans" in v for v in res.violations))

    def test_network_audit_thresholds(self):
        # Jaringan prima
        res_ok = TelepracticeParityAuditor.audit_network(rtt_latency_ms=30.0, jitter_ms=5.0, packet_loss_pct=0.0)
        self.assertEqual(res_ok.status, AuditStatus.PASS)
        self.assertEqual(res_ok.latency_penalty_points, 0.0)

        # Jaringan rusak
        res_bad = TelepracticeParityAuditor.audit_network(rtt_latency_ms=320.0, jitter_ms=50.0, packet_loss_pct=4.0)
        self.assertEqual(res_bad.status, AuditStatus.CRITICAL_FAIL)
        self.assertGreater(res_bad.latency_penalty_points, 3.0)

    def test_score_fragility_id_cutoff(self):
        # Siswa dengan IQ terobservasi 71 (Borderline), namun pada layar smartphone dan latency tinggi
        disp = TelepracticeParityAuditor.audit_display(6.5, 5.5, DeviceType.SMARTPHONE, False)
        fac = TelepracticeParityAuditor.audit_facilitator(False, FacilitatorPosition.BESIDE_SAME_DESK, 0, 0)
        net = TelepracticeParityAuditor.audit_network(200.0, 30.0, 2.0)

        frag = TelepracticeParityAuditor.analyze_score_fragility(
            raw_verbal=72.0,
            raw_nonverbal=70.0,
            composite_iq=71.0,
            display_res=disp,
            facilitator_res=fac,
            network_res=net,
            confidence_level=95
        )
        # CI melintasi batas IQ 70 (Intellectual Disability)
        self.assertTrue(frag.crosses_id_cutoff)
        self.assertIn("CRITICALLY_FRAGILE", frag.fragility_verdict)

    def test_score_fragility_gifted_cutoff_clever_hans(self):
        # Siswa dengan IQ terobservasi 132 (Gifted), tetapi dibantu oleh fasilitator (+6 poin)
        disp = TelepracticeParityAuditor.audit_display(15.6, 10.0, DeviceType.LAPTOP_STANDARD, True)
        fac = TelepracticeParityAuditor.audit_facilitator(False, FacilitatorPosition.BESIDE_SAME_DESK, 2, 3)
        net = TelepracticeParityAuditor.audit_network(30.0, 4.0, 0.0)

        frag = TelepracticeParityAuditor.analyze_score_fragility(
            raw_verbal=134.0,
            raw_nonverbal=130.0,
            composite_iq=132.0,
            display_res=disp,
            facilitator_res=fac,
            network_res=net,
            confidence_level=95
        )
        self.assertTrue(frag.crosses_gifted_cutoff)
        # Skor terkalibrasi turun di bawah 130
        self.assertLess(frag.adjusted_true_iq, 130.0)

    def test_ai_eval_parity_simulator(self):
        disp = TelepracticeParityAuditor.audit_display(13.3, 9.0, DeviceType.LAPTOP_COMPACT, True)
        fac = TelepracticeParityAuditor.audit_facilitator(False, FacilitatorPosition.BESIDE_SAME_DESK, 1, 1)
        net = TelepracticeParityAuditor.audit_network(150.0, 25.0, 1.0)
        frag = TelepracticeParityAuditor.analyze_score_fragility(88.0, 84.0, 86.0, disp, fac, net)

        ai_res = TelepracticeParityAuditor.simulate_ai_parity(disp, fac, net, frag)
        self.assertGreater(ai_res.overall_ai_parity_gap_index, 0.1)
        self.assertLessEqual(ai_res.overall_ai_parity_gap_index, 1.0)
        self.assertEqual(len(ai_res.vulnerability_mappings), 4)

    def test_cpa_statement_generation(self):
        disp = TelepracticeParityAuditor.audit_display(6.5, 5.5, DeviceType.SMARTPHONE, False)
        fac = TelepracticeParityAuditor.audit_facilitator(False, FacilitatorPosition.IN_FRONT_DIRECT, 2, 2)
        net = TelepracticeParityAuditor.audit_network(300.0, 45.0, 3.5)
        frag = TelepracticeParityAuditor.analyze_score_fragility(70.0, 68.0, 69.0, disp, fac, net)

        statement = TelepracticeParityAuditor.generate_cpa_provenance_statement(disp, fac, net, frag)
        self.assertIn("CPA 2025 GUIDELINES", statement)
        self.assertIn("DEVIASI PROTOKOL TERDETEKSI", statement)
        self.assertIn("PERINGATAN HUKUM / KEBIJAKAN PENDIDIKAN", statement)

    def test_cli_json_integration(self):
        cmd = [
            "python3",
            "days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py",
            "--scenario", "pearson-gold-standard",
            "--json"
        ]
        out = subprocess.check_output(cmd, text=True)
        data = json.loads(out)
        self.assertEqual(data["scenario"], "pearson-gold-standard")
        self.assertEqual(data["display_audit"]["status"], "PASS")
        self.assertEqual(data["facilitator_audit"]["status"], "PASS")
        self.assertEqual(data["network_audit"]["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
