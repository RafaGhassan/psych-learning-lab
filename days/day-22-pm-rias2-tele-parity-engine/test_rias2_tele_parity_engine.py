#!/usr/bin/env python3
"""
test_rias2_tele_parity_engine.py
================================
Unit Test Suite untuk Engine Audit Paritas Tele-Assessment RIAS-2 NU & Simulator Decoupling AI
(rias2_tele_parity_engine.py).
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from rias2_tele_parity_engine import (
    AuditStatus,
    CameraSetup,
    DeviceType,
    FacilitatorProtocol,
    ResponseModality,
    ClinicalSubtestScores,
    RIAS2TeleParityEngine,
    PRESET_SCENARIOS,
    WRIGHT_2018_STATS,
)

SCRIPT_PATH = Path(__file__).resolve().parent / "rias2_tele_parity_engine.py"


class TestRIAS2TeleParityEngine(unittest.TestCase):

    def test_visual_angle_calculation(self):
        # Layar 15.6 inci pada jarak 50 cm
        deg_15 = RIAS2TeleParityEngine.calculate_visual_angle(15.6, 50.0)
        self.assertGreater(deg_15, 30.0)
        self.assertLess(deg_15, 45.0)

        # Layar tablet 11.0 inci pada jarak 50 cm harus lebih kecil
        deg_11 = RIAS2TeleParityEngine.calculate_visual_angle(11.0, 50.0)
        self.assertLess(deg_11, deg_15)
        self.assertGreater(deg_11, 20.0)

        # Layar smartphone 6.1 inci harus sangat sempit
        deg_phone = RIAS2TeleParityEngine.calculate_visual_angle(6.1, 50.0)
        self.assertLess(deg_phone, deg_11)

    def test_hardware_audit_compliant_laptop(self):
        hw = RIAS2TeleParityEngine.audit_hardware(
            device_type=DeviceType.LAPTOP,
            screen_diagonal_inches=15.6,
            camera_setup=CameraSetup.DUAL_CAMERA_FACE_WORKSPACE,
            response_modality=ResponseModality.DIRECT_DRAWING_ANNOTATION,
            auto_lock_disabled=True
        )
        self.assertEqual(hw.status, AuditStatus.PASS)
        self.assertEqual(len(hw.violations), 0)
        self.assertTrue(hw.has_dual_camera)

    def test_hardware_audit_smartphone_prohibited(self):
        hw = RIAS2TeleParityEngine.audit_hardware(
            device_type=DeviceType.SMARTPHONE,
            screen_diagonal_inches=6.1,
            camera_setup=CameraSetup.DUAL_CAMERA_FACE_WORKSPACE,
            response_modality=ResponseModality.DIRECT_DRAWING_ANNOTATION,
            auto_lock_disabled=True
        )
        self.assertEqual(hw.status, AuditStatus.CRITICAL_FAIL)
        self.assertTrue(any("DILARANG KERAS (PAR 2020)" in v for v in hw.violations))

    def test_hardware_audit_verbal_proxy_prohibited(self):
        hw = RIAS2TeleParityEngine.audit_hardware(
            device_type=DeviceType.DESKTOP,
            screen_diagonal_inches=24.0,
            camera_setup=CameraSetup.DUAL_CAMERA_FACE_WORKSPACE,
            response_modality=ResponseModality.VERBAL_PROXY_PROHIBITED,
            auto_lock_disabled=True
        )
        self.assertEqual(hw.status, AuditStatus.CRITICAL_FAIL)
        self.assertTrue(any("PELANGGARAN PROSEDURAL BERAT" in v for v in hw.violations))

    def test_camera_audit_single_and_none(self):
        # Single camera = CONDITIONAL
        hw_single = RIAS2TeleParityEngine.audit_hardware(
            device_type=DeviceType.LAPTOP,
            screen_diagonal_inches=15.6,
            camera_setup=CameraSetup.SINGLE_FACE_ONLY,
            response_modality=ResponseModality.DIRECT_DRAWING_ANNOTATION,
            auto_lock_disabled=True
        )
        self.assertEqual(hw_single.status, AuditStatus.CONDITIONAL)
        self.assertTrue(any("Kamera Tunggal Terdeteksi" in w for w in hw_single.warnings))

        # No camera = CRITICAL_FAIL
        hw_none = RIAS2TeleParityEngine.audit_hardware(
            device_type=DeviceType.LAPTOP,
            screen_diagonal_inches=15.6,
            camera_setup=CameraSetup.NO_CAMERA,
            response_modality=ResponseModality.DIRECT_DRAWING_ANNOTATION,
            auto_lock_disabled=True
        )
        self.assertEqual(hw_none.status, AuditStatus.CRITICAL_FAIL)

    def test_facilitator_clean_protocol(self):
        fc = RIAS2TeleParityEngine.audit_facilitator(
            protocol=FacilitatorProtocol.SETUP_ONLY_LEFT_ROOM,
            cues_detected_count=0
        )
        self.assertEqual(fc.status, AuditStatus.PASS)
        self.assertFalse(fc.third_party_contamination)

    def test_facilitator_active_cuing_and_mouse_control(self):
        # Cuing
        fc_cue = RIAS2TeleParityEngine.audit_facilitator(
            protocol=FacilitatorProtocol.ACTIVE_CUING_PROHIBITED,
            cues_detected_count=3
        )
        self.assertEqual(fc_cue.status, AuditStatus.INVALIDATED)
        self.assertTrue(fc_cue.third_party_contamination)

        # Mouse controlling
        fc_mouse = RIAS2TeleParityEngine.audit_facilitator(
            protocol=FacilitatorProtocol.CONTROLLING_MOUSE,
            cues_detected_count=0
        )
        self.assertEqual(fc_mouse.status, AuditStatus.INVALIDATED)
        self.assertTrue(any("Clever Hans Effect" in v for v in fc_mouse.violations))

    def test_composite_score_calculation(self):
        # T-Scores = 50 -> Standard Score harus 100.0, percentile ~50.0
        ss, ci, pct, cls_str = RIAS2TeleParityEngine.calculate_composite_score([50.0, 50.0], r_avg=0.55, reliability=0.94)
        self.assertAlmostEqual(ss, 100.0, places=1)
        self.assertAlmostEqual(pct, 50.0, places=1)
        self.assertEqual(cls_str, "Average")
        self.assertLess(ci[0], 100.0)
        self.assertGreater(ci[1], 100.0)

        # T-Scores tinggi
        ss_high, _, _, cls_high = RIAS2TeleParityEngine.calculate_composite_score([70.0, 70.0], r_avg=0.55, reliability=0.94)
        self.assertGreater(ss_high, 125.0)

    def test_spi_drop_anomaly_and_exclusion_rule(self):
        hw = RIAS2TeleParityEngine.audit_hardware(
            device_type=DeviceType.LAPTOP,
            screen_diagonal_inches=15.6,
            camera_setup=CameraSetup.DUAL_CAMERA_FACE_WORKSPACE,
            response_modality=ResponseModality.DIRECT_DRAWING_ANNOTATION,
            auto_lock_disabled=True
        )
        fc = RIAS2TeleParityEngine.audit_facilitator(
            protocol=FacilitatorProtocol.SETUP_ONLY_LEFT_ROOM
        )
        scores = ClinicalSubtestScores(gwh=50, vrz=50, oio=50, whm=50, vrm=50, nvm=50, snt=42, sps=40)

        # Administer SPI remotely
        res = RIAS2TeleParityEngine.audit_rias2_clinical_session(
            client_id="TEST-SPI",
            client_age_years=5.5,
            scores=scores,
            hardware_report=hw,
            facilitator_report=fc,
            administer_spi_remotely=True
        )
        self.assertIsNotNone(res.spi)
        self.assertFalse(res.spi.is_tele_valid)
        self.assertTrue("GAGAL EKUIVALENSI" in res.spi.tele_note)
        self.assertTrue(res.developmental_attention_risk)  # Usia 5.5 < 7
        self.assertTrue(any("EKSLUSI RESMI SPI" in r for r in res.recommendations))

    def test_wright_2018_empirical_constants(self):
        # Memastikan data Wright (2018) terdata akurat
        self.assertAlmostEqual(WRIGHT_2018_STATS["SPI"]["diff"], -7.37, places=2)
        self.assertAlmostEqual(WRIGHT_2018_STATS["SPI"]["p"], 0.034, places=3)
        self.assertAlmostEqual(WRIGHT_2018_STATS["SPI"]["omega_sq"], 0.034, places=3)
        self.assertFalse(WRIGHT_2018_STATS["SPI"]["equivalent"])

        self.assertTrue(WRIGHT_2018_STATS["CIX"]["equivalent"])
        self.assertTrue(WRIGHT_2018_STATS["CMX"]["equivalent"])

    def test_ai_benchmark_single_score_latency_fallacy(self):
        res = RIAS2TeleParityEngine.audit_ai_benchmark(
            model_name="Cloud-API-Model",
            deployment_mode="cloud_api",
            raw_response_time_ms=2500.0,
            network_latency_ms=2000.0,
            semantic_reasoning_accuracy=98.0,
            syntactic_tool_compliance=100.0,
            clean_room_proctoring_intact=True
        )
        self.assertTrue(res.single_score_latency_fallacy_detected)
        self.assertEqual(res.decoupled_power_score, 98.0)
        self.assertLess(res.naive_composite_score, 85.0)  # Naive score tertekan latensi jaringan

    def test_ai_benchmark_zero_score_collapse_prevention(self):
        res = RIAS2TeleParityEngine.audit_ai_benchmark(
            model_name="Tool-Agent-Minor-Syntax-Glitch",
            deployment_mode="local_engine",
            raw_response_time_ms=400.0,
            network_latency_ms=20.0,
            semantic_reasoning_accuracy=95.0,
            syntactic_tool_compliance=60.0,  # Schema compliance rendah (misal koma ekstra)
            clean_room_proctoring_intact=True
        )
        self.assertTrue(res.zero_score_collapse_prevented)
        self.assertLess(res.naive_composite_score, 40.0)  # Naive collapse
        self.assertGreater(res.decoupled_agentic_score, 85.0)  # Decoupled menyelamatkan logika

    def test_ai_clean_room_violation(self):
        res = RIAS2TeleParityEngine.audit_ai_benchmark(
            model_name="Judge-With-Leaked-Annotator-Priors",
            deployment_mode="cloud_api",
            raw_response_time_ms=500.0,
            network_latency_ms=50.0,
            semantic_reasoning_accuracy=90.0,
            syntactic_tool_compliance=100.0,
            clean_room_proctoring_intact=False
        )
        self.assertIn("BENCHMARK INVALID", res.verdict)
        self.assertTrue(len(res.clean_room_violation_notes) > 0)

    def test_cli_subcommand_json(self):
        cmd = [sys.executable, str(SCRIPT_PATH), "demo", "--json"]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(proc.stdout)
        self.assertIn("compliant_pediatric", data)
        self.assertIn("smartphone_invalidated", data)
        self.assertIn("ai_cloud_agent_decoupling", data)
        self.assertEqual(data["compliant_pediatric"]["overall_session_status"], "PASS")
        self.assertEqual(data["smartphone_invalidated"]["overall_session_status"], "INVALIDATED")


if __name__ == "__main__":
    unittest.main()
