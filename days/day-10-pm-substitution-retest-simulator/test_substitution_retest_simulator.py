#!/usr/bin/env python3
"""
Unit Tests for substitution_retest_simulator.py
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

# Impor langsung dari modul
from substitution_retest_simulator import (
    ClinicalInput,
    AIEvalInput,
    calculate_gc_standard_score,
    calculate_fci_score,
    calculate_practice_effect,
    calculate_regression_to_mean,
    audit_clinical_substitution,
    audit_ai_benchmark_eval,
    simulate_pearson_table_1_3,
)

SCRIPT_PATH = Path(__file__).resolve().parent / "substitution_retest_simulator.py"


class TestSubstitutionRetestSimulator(unittest.TestCase):
    
    def test_gc_standard_score_calculation(self):
        # Mean sum SS = 20 -> standard score 100.0
        score_mean = calculate_gc_standard_score(20.0, "7-18")
        self.assertAlmostEqual(score_mean, 100.0, places=1)
        
        # High sum SS = 28 -> standard score > 120.0
        score_high = calculate_gc_standard_score(28.0, "7-18")
        self.assertGreater(score_high, 120.0)
        
        # Clamped limits (40 - 160)
        score_min = calculate_gc_standard_score(-5.0, "7-18")
        self.assertEqual(score_min, 40.0)
        score_max = calculate_gc_standard_score(45.0, "7-18")
        self.assertEqual(score_max, 160.0)

    def test_fci_score_calculation(self):
        scales_avg = [100.0, 100.0, 100.0, 100.0, 100.0]
        self.assertEqual(calculate_fci_score(scales_avg), 100.0)
        
        scales_mixed = [110.0, 90.0, 105.0, 95.0, 100.0]
        self.assertEqual(calculate_fci_score(scales_mixed), 100.0)

    def test_practice_effect_the_rich_get_richer(self):
        # Baseline IQ 130 vs Baseline IQ 70
        gain_rich, amp_rich = calculate_practice_effect(baseline_iq=130.0, interval_days=2.0)
        gain_poor, amp_poor = calculate_practice_effect(baseline_iq=70.0, interval_days=2.0)
        
        self.assertGreater(amp_rich, amp_poor)
        self.assertGreater(gain_rich, gain_poor)
        self.assertGreater(amp_rich, 1.5)  # High ability amplifier > 1.5
        self.assertLess(amp_poor, 0.6)     # Low ability amplifier < 0.6

    def test_practice_effect_temporal_decay(self):
        # Immediate retest (2 days) vs long retest (180 days)
        gain_immediate, _ = calculate_practice_effect(baseline_iq=100.0, interval_days=2.0)
        gain_delayed, _ = calculate_practice_effect(baseline_iq=100.0, interval_days=180.0)
        
        self.assertGreater(gain_immediate, gain_delayed)
        self.assertLess(gain_delayed, gain_immediate * 0.4)

    def test_regression_to_mean(self):
        # Extreme score (140) should regress towards 100
        rtm_140 = calculate_regression_to_mean(140.0, reliability=0.90)
        self.assertLess(rtm_140, 140.0)
        self.assertGreater(rtm_140, 100.0)

        # Low score (70) should regress upwards towards 100
        rtm_70 = calculate_regression_to_mean(70.0, reliability=0.90)
        self.assertGreater(rtm_70, 70.0)
        self.assertLess(rtm_70, 100.0)

    def test_clinical_audit_rules(self):
        # Case 1: Fresh retest within 2 days with high scores
        clin_input = ClinicalInput(
            age_group="7-18",
            subtest_vk=15.0,
            subtest_ri=15.0,
            interval_days=2.0,
        )
        res = audit_clinical_substitution(clin_input)
        self.assertEqual(res.temporal_validity_status, "OPTIMAL (Jeda Singkat: <= 60 Hari)")
        self.assertIn("HIGHLY RECOMMENDED SUBSTITUTION", res.verdict)
        self.assertGreater(res.the_rich_get_richer_factor, 1.3)
        self.assertGreater(res.composite_buffering_ratio, 2.0)  # FCI buffers discrepancy

        # Case 2: Expired testing interval (> 180 days)
        clin_input_expired = ClinicalInput(
            age_group="7-18",
            subtest_vk=10.0,
            subtest_ri=10.0,
            interval_days=210.0,
        )
        res_expired = audit_clinical_substitution(clin_input_expired)
        self.assertIn("KEDALUWARSA", res_expired.temporal_validity_status)
        self.assertIn("REJECT SUBSTITUTION", res_expired.verdict)

    def test_ai_benchmark_audit(self):
        # Frontier model with contamination
        ai_input = AIEvalInput(
            model_name="Test-LLM",
            model_tier="Frontier",
            baseline_capability_score=85.0,
            proxy_benchmark_score=80.0,
            leakage_contamination_rate=0.30,
            eval_interval_days=10.0,
        )
        res = audit_ai_benchmark_eval(ai_input)
        self.assertEqual(res.rich_model_amplifier, 1.95)
        self.assertGreater(res.contamination_gain, 15.0)
        self.assertIn("REJECT BENCHMARK PROXY", res.verdict)
        self.assertGreater(res.composite_buffering_protection, 3.0)

    def test_cohort_simulation_table_1_3(self):
        sim = simulate_pearson_table_1_3(sample_size=300, seed=123)
        self.assertIn("low_ability", sim)
        self.assertIn("high_ability", sim)
        self.assertIn("overall", sim)
        
        # In Table 1.3, FCI within <= 5 pts is >= 90%
        self.assertGreater(sim["overall"]["fci_le_5_pct"], 85.0)
        # Gc within <= 5 pts is lower than FCI
        self.assertLess(sim["overall"]["gc_le_5_pct"], sim["overall"]["fci_le_5_pct"])

    def test_cli_execution_json(self):
        cmd = [sys.executable, str(SCRIPT_PATH), "--mode", "both", "--json"]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(proc.stdout)
        
        self.assertIn("clinical_audit", data)
        self.assertIn("ai_eval_audit", data)
        self.assertIn("simulation_table_1_3", data)


if __name__ == "__main__":
    unittest.main()
