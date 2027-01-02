#!/usr/bin/env python3
"""
Unit Test Suite for Contemporary Cognitive POT & Network Engine.
Memverifikasi ketepatan matematis model POT, Jaringan Psikometrik, IIV, C-LTC, dan Translasi AI.
"""

import sys
import unittest
from pathlib import Path

# Add script directory to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from contemporary_cognitive_pot_engine import (
    ExecutiveProcessProfile,
    TaskRequirement,
    ProcessOverlapEngine,
    NetworkNode,
    PsychometricNetworkEngine,
    IntraIndividualVariabilityAuditor,
    CLTCSubtest,
    CulturalLinguisticEquityAuditor,
    AIAgentCognitiveAuditor,
)


class TestContemporaryCognitivePOTEngine(unittest.TestCase):

    def setUp(self):
        self.exec_profile_adhd = ExecutiveProcessProfile(
            working_memory=80.0,
            inhibitory_control=78.0,
            cognitive_flexibility=110.0,
            processing_speed=95.0
        )
        self.exec_profile_balanced = ExecutiveProcessProfile(
            working_memory=105.0,
            inhibitory_control=102.0,
            cognitive_flexibility=100.0,
            processing_speed=98.0
        )

    # 1. Tests for Process Overlap Theory (POT)
    def test_pot_bottleneck_detection(self):
        task = TaskRequirement(
            task_name="Working Memory Heavy Task",
            gwm_demand=0.9,
            inh_demand=0.3,
            flex_demand=0.2,
            speed_demand=0.2,
            domain_type="Gf",
            domain_demand=0.8
        )
        res = ProcessOverlapEngine.calculate_task_performance(
            self.exec_profile_adhd, domain_ability=125.0, task=task
        )
        self.assertIn("Working Memory (Gwm)", res["primary_bottleneck"])
        self.assertGreater(res["drag_penalty_applied"], 0.0)
        self.assertLess(res["predicted_score"], 125.0)

    def test_pot_battery_audit_spurious_g(self):
        tasks = [
            TaskRequirement("Matrices", 0.3, 0.2, 0.4, 0.2, "Gf", 0.9),
            TaskRequirement("Working Memory Span", 0.9, 0.8, 0.3, 0.3, "Gf", 0.4),
            TaskRequirement("Deductive Riddles", 0.8, 0.7, 0.4, 0.3, "Gc", 0.8),
        ]
        domain_abilities = {"Gf": 125.0, "Gc": 120.0}
        audit = ProcessOverlapEngine.audit_battery_profile(
            self.exec_profile_adhd, domain_abilities, tasks
        )
        self.assertTrue(audit["is_spurious_g_deficit"])
        self.assertIn("TEMUAN POT", audit["pot_diagnosis"])

    def test_pot_balanced_profile(self):
        tasks = [
            TaskRequirement("Matrices", 0.3, 0.2, 0.4, 0.2, "Gf", 0.9),
            TaskRequirement("Deductive Riddles", 0.4, 0.3, 0.4, 0.3, "Gc", 0.8),
        ]
        domain_abilities = {"Gf": 105.0, "Gc": 102.0}
        audit = ProcessOverlapEngine.audit_battery_profile(
            self.exec_profile_balanced, domain_abilities, tasks
        )
        self.assertFalse(audit["is_spurious_g_deficit"])

    # 2. Tests for Psychometric Network Analysis & Mutualism
    def test_network_centrality(self):
        net = PsychometricNetworkEngine()
        centrality = net.compute_centrality()
        self.assertIn("Gwm", centrality)
        self.assertIn("Gf", centrality)
        self.assertGreater(centrality["Gwm"]["total_strength"], 0.0)
        self.assertGreater(centrality["Gf"]["bridge_importance"], 0.0)

    def test_network_simulation_and_intervention(self):
        net = PsychometricNetworkEngine()
        history = net.simulate_dynamics(steps=5)
        self.assertEqual(len(history), 6) # Initial + 5 steps

        intervention = net.simulate_intervention("Gwm", boost=20.0, steps=5)
        self.assertEqual(intervention["target_node"], "Gwm")
        self.assertGreater(intervention["total_system_gain"], 0.0)
        self.assertTrue(intervention["highest_beneficiary"] in net.nodes)

    # 3. Tests for Intra-Individual Variability (IIV)
    def test_iiv_stable_profile(self):
        trials = [100.0, 101.0, 99.0, 100.5, 99.5, 100.0]
        res = IntraIndividualVariabilityAuditor.audit_time_series(trials)
        self.assertEqual(res["pattern_classification"], "STABLE_EXEMPLAR")
        self.assertLess(res["intra_sd_isd"], 4.0)

    def test_iiv_fatigue_profile(self):
        trials = [120.0, 115.0, 110.0, 102.0, 95.0, 88.0, 80.0, 72.0]
        res = IntraIndividualVariabilityAuditor.audit_time_series(trials)
        self.assertEqual(res["pattern_classification"], "COGNITIVE_FATIGUE")
        self.assertLess(res["linear_slope"], -1.2)

    def test_iiv_attentional_lapsing(self):
        trials = [115.0, 80.0, 118.0, 78.0, 120.0, 82.0, 116.0, 79.0]
        res = IntraIndividualVariabilityAuditor.audit_time_series(trials)
        self.assertIn(res["pattern_classification"], ["ATTENTIONAL_LAPSING", "COGNITIVE_FATIGUE"])
        self.assertGreater(res["mssd"], 100.0)

    # 4. Tests for Culture-Language Test Classifications (C-LTC)
    def test_cltc_attenuation_disparity(self):
        subtests = [
            CLTCSubtest("Matrices", "Low", "Low", 125.0),
            CLTCSubtest("Block Assembly", "Low", "Medium", 120.0),
            CLTCSubtest("Riddles", "High", "High", 90.0),
            CLTCSubtest("Vocabulary", "High", "High", 85.0)
        ]
        res = CulturalLinguisticEquityAuditor.audit_profile(subtests, is_culturally_linguistically_diverse=True)
        self.assertTrue(res["is_cltc_attenuated"])
        self.assertGreaterEqual(res["attenuation_disparity_points"], 12.0)
        self.assertGreaterEqual(res["adjusted_fair_cognitive_index"], 120.0)

    def test_cltc_fair_profile(self):
        subtests = [
            CLTCSubtest("Matrices", "Low", "Low", 102.0),
            CLTCSubtest("Riddles", "High", "High", 100.0),
        ]
        res = CulturalLinguisticEquityAuditor.audit_profile(subtests, is_culturally_linguistically_diverse=True)
        self.assertFalse(res["is_cltc_attenuated"])

    # 5. Tests for AI Agent Translation
    def test_ai_benchmark_audit(self):
        trials = [85.0, 72.0, 90.0, 68.0, 88.0]
        res = AIAgentCognitiveAuditor.audit_llm_benchmark(
            model_name="TestModel-Reasoning",
            reasoning_score_gf=128.0,
            json_formatting_overhead_gwm=72.0,
            system_prompt_constraint_load_inh=75.0,
            temperature_trials=trials,
            indonesian_token_fertility_ratio=1.9
        )
        self.assertEqual(res["model_name"], "TestModel-Reasoning")
        self.assertGreater(res["tokenizer_tax_audit"]["token_tax_penalty_points"], 0.0)
        self.assertIn("Rekomendasi", res["architectural_recommendation"])


if __name__ == "__main__":
    unittest.main()
