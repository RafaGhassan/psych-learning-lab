#!/usr/bin/env python3
"""
test_star_interview_guide_studio.py
===================================
Unit test suite untuk StarGuideLinter, StarGuideGenerator, dan InterviewStateSimulator.
Menggunakan Python stdlib unittest.
"""

import json
import unittest
from pathlib import Path

from star_interview_guide_studio import (
    StarGuideLinter,
    StarGuideGenerator,
    InterviewStateSimulator,
    export_agent_system_prompt,
)


class TestStarInterviewGuideStudio(unittest.TestCase):
    def setUp(self):
        self.base_dir = Path(__file__).resolve().parent
        self.good_guide_path = self.base_dir / "sample_guide_good.json"
        self.bad_guide_path = self.base_dir / "sample_guide_pathological.json"

    def test_hypothetical_drift_detection(self):
        hypo_text = "Jika terjadi konflik antara dua bawahan Anda, apa yang akan Anda lakukan?"
        diag = StarGuideLinter.diagnose_question(hypo_text, stage="Action")
        pat_ids = [p["id"] for p in diag.pathologies]
        self.assertIn("HYPOTHETICAL_DRIFT", pat_ids)
        self.assertGreaterEqual(diag.penalty_points, 25)

    def test_leading_cueing_detection(self):
        leading_text = "Bukankah seorang pemimpin yang adil pasti selalu mengutamakan objektivitas data?"
        diag = StarGuideLinter.diagnose_question(leading_text, stage="Action")
        pat_ids = [p["id"] for p in diag.pathologies]
        self.assertIn("LEADING_OR_CUEING", pat_ids)

    def test_double_barreled_detection(self):
        db_text = "Apa kendala utama proyek itu, bagaimana respon klien, dan berapa kerugiannya?"
        diag = StarGuideLinter.diagnose_question(db_text, stage="Situation")
        pat_ids = [p["id"] for p in diag.pathologies]
        self.assertIn("DOUBLE_BARRELED", pat_ids)

    def test_philosophical_detection(self):
        phil_text = "Menurut Anda seberapa pentingkah transparansi komunikasi dalam tim kerja?"
        diag = StarGuideLinter.diagnose_question(phil_text, stage="Probing")
        pat_ids = [p["id"] for p in diag.pathologies]
        self.assertIn("PHILOSOPHICAL_ABSTRACT", pat_ids)

    def test_closed_dichotomous_detection(self):
        closed_text = "Apakah Anda berhasil mencapai target penjualan tahun lalu?"
        diag = StarGuideLinter.diagnose_question(closed_text, stage="Result")
        pat_ids = [p["id"] for p in diag.pathologies]
        self.assertIn("CLOSED_DICHOTOMOUS", pat_ids)

    def test_good_sample_guide_audit(self):
        data = json.loads(self.good_guide_path.read_text(encoding="utf-8"))
        report = StarGuideLinter.audit_protocol(data)
        self.assertGreaterEqual(report.quality_score, 90.0)
        self.assertIn("Gold Standard", report.grade)
        self.assertTrue(report.has_kami_trap_countermeasure)
        self.assertTrue(report.has_vague_star_countermeasure)

    def test_pathological_sample_guide_audit(self):
        data = json.loads(self.bad_guide_path.read_text(encoding="utf-8"))
        report = StarGuideLinter.audit_protocol(data)
        self.assertLess(report.quality_score, 50.0)
        self.assertIn("Invalid Protocol", report.grade)
        self.assertGreater(len(report.diagnoses[0].pathologies), 0)

    def test_guide_generator(self):
        for comp in ["Analytical Thinking", "Conflict Resolution", "Strategic Leadership"]:
            guide = StarGuideGenerator.generate_guide(competency_name=comp, target_level=3)
            self.assertEqual(guide["target_level"], 3)
            self.assertGreaterEqual(len(guide["probing_funnel"]), 5)
            self.assertGreaterEqual(len(guide["counter_probes"]), 2)
            report = StarGuideLinter.audit_protocol(guide)
            self.assertGreaterEqual(report.quality_score, 90.0, f"Generator {comp} harus lolos linter dengan skor >= 90")

    def test_candidate_kami_trap_simulation(self):
        utterance = "Waktu itu kami tim teknis sepakat mengubah arsitektur cloud kami."
        turn = InterviewStateSimulator.get_next_assessor_turn(
            stage="Action - Personal Micro Steps",
            candidate_utterance=utterance,
            guide_data={"counter_probes": [{"trigger": "KAMI_TRAP", "probe": "Isolasi peran Anda sendiri."}]}
        )
        self.assertEqual(turn["next_action"], "TRIGGER_COUNTER_PROBE")
        self.assertEqual(turn["trigger_reason"], "KAMI_TRAP_DETECTED")

    def test_agent_system_prompt_exporter(self):
        guide = StarGuideGenerator.generate_guide()
        prompt = export_agent_system_prompt(guide)
        self.assertIn("ZERO HYPOTHETICAL QUESTIONS", prompt)
        self.assertIn("BREAK THE 'KAMI-TRAP' IMMEDIATELY", prompt)
        self.assertIn("INVERTED PROBING FUNNEL", prompt)


if __name__ == "__main__":
    unittest.main()
