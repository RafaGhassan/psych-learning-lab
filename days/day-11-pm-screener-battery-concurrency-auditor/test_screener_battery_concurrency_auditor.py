#!/usr/bin/env python3
"""
Unit tests for screener_battery_concurrency_auditor.py
"""

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

from screener_battery_concurrency_auditor import (
    AuditVerdict,
    PsychometricProfile,
    PRESET_PROFILES,
    audit_profile,
    calculate_executive_drag,
    calculate_se_diff,
    calculate_sem,
    predict_battery_score,
    simulate_ai_gating_pipeline,
)

BASE_DIR = Path(__file__).resolve().parent
CLI_PATH = BASE_DIR / "screener_battery_concurrency_auditor.py"


class TestScreenerBatteryConcurrencyAuditor(unittest.TestCase):
    def test_sem_and_se_diff_calculation(self):
        # KBIT-2: SD=10.83, r=0.93 -> SEM = 10.83 * sqrt(0.07) ~= 2.865
        sem_kbit = calculate_sem(10.83, 0.93)
        self.assertAlmostEqual(sem_kbit, 2.8653, places=3)

        # WISC-IV: SD=14.74, r=0.97 -> SEM = 14.74 * sqrt(0.03) ~= 2.553
        sem_wisc = calculate_sem(14.74, 0.97)
        self.assertAlmostEqual(sem_wisc, 2.5530, places=3)

        # SE_diff = sqrt(2.8653^2 + 2.5530^2) ~= 3.8378
        se_diff = calculate_se_diff(sem_kbit, sem_wisc)
        self.assertAlmostEqual(se_diff, 3.8378, places=3)

    def test_regression_prediction(self):
        # At mean of KBIT (98.58), predicted WISC should equal mean of WISC (89.56)
        pred = predict_battery_score(98.58)
        self.assertAlmostEqual(pred, 89.56, delta=0.1)

        # Higher KBIT should predict higher WISC
        pred_high = predict_battery_score(115.0)
        self.assertGreater(pred_high, 89.56)

    def test_executive_drag(self):
        # Core Cognitive = (112 + 116)/2 = 114
        # Executive Tax  = (74 + 72)/2 = 73
        # Drag = 114 - 73 = 41
        drag = calculate_executive_drag(vci=112.0, pri=116.0, wmi=74.0, psi=72.0)
        self.assertIsNotNone(drag)
        self.assertEqual(drag, 41.0)

        # Incomplete data returns None
        self.assertIsNone(calculate_executive_drag(vci=110.0, pri=110.0, wmi=None, psi=80.0))

    def test_uluc_normative_preset(self):
        prof = PRESET_PROFILES["uluc-normative"]
        rep = audit_profile(prof)
        self.assertEqual(rep.metrics.score_difference, 9.02)
        self.assertEqual(rep.metrics.verdict, AuditVerdict.SYSTEMATIC_INFLATION_WARNING)
        self.assertTrue(rep.metrics.is_statistically_significant_95)
        self.assertFalse(rep.metrics.is_statistically_significant_99)
        self.assertEqual(rep.two_tier_gate_status, "TIER_2_FLAGGED_REVIEW")

    def test_adhd_critical_verdict(self):
        prof = PRESET_PROFILES["adhd-executive-drag"]
        rep = audit_profile(prof)
        # Diff = 114 - 92 = +22 points -> greater than 2.58 * 3.84 = 9.90
        self.assertEqual(rep.metrics.verdict, AuditVerdict.CRITICAL_CONTAMINATION_OR_OVERCLAIM)
        self.assertTrue(rep.metrics.is_statistically_significant_99)
        self.assertEqual(rep.two_tier_gate_status, "TIER_2_BLOCKED")
        self.assertGreater(rep.metrics.executive_drag, 30.0)

    def test_frontier_balanced_preset(self):
        prof = PRESET_PROFILES["frontier-balanced"]
        rep = audit_profile(prof)
        self.assertEqual(rep.metrics.verdict, AuditVerdict.PASSED_CONGRUENT)
        self.assertEqual(rep.two_tier_gate_status, "TIER_2_CERTIFIED")

    def test_simulation_pipeline(self):
        results = simulate_ai_gating_pipeline(num_checkpoints=10, seed=123)
        self.assertEqual(len(results), 10)
        for r in results:
            if not r.passed_tier1:
                self.assertEqual(r.verdict, AuditVerdict.REJECTED_TIER1)
                self.assertIsNone(r.tier2_battery_score)
                self.assertFalse(r.deployment_certified)
            else:
                self.assertIsNotNone(r.tier2_battery_score)

    def test_cli_execution_json(self):
        cmd = [
            sys.executable,
            str(CLI_PATH),
            "--preset",
            "uluc-normative",
            "--json",
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.assertEqual(res.returncode, 0, f"CLI stderr: {res.stderr}")
        data = json.loads(res.stdout)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["profile"]["id"], "uluc-normative")
        self.assertEqual(data[0]["metrics"]["score_difference"], 9.02)


if __name__ == "__main__":
    unittest.main()
