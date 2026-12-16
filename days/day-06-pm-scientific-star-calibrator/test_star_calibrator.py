#!/usr/bin/env python3
"""
Unit Tests for Scientific Assessor STAR Calibrator
File: days/day-06-pm-scientific-star-calibrator/test_star_calibrator.py
"""

import json
import sys
import unittest
from pathlib import Path

# Pastikan modul star_calibrator dapat diimpor baik dijalankan langsung atau dari root
TEST_DIR = Path(__file__).resolve().parent
if str(TEST_DIR) not in sys.path:
    sys.path.insert(0, str(TEST_DIR))

from star_calibrator import CalibrationResult, ScientificStarCalibrator, run_benchmark


class TestScientificStarCalibrator(unittest.TestCase):
    def setUp(self) -> None:
        self.calibrator = ScientificStarCalibrator()
        self.script_dir = Path(__file__).resolve().parent
        self.benchmark_path = (
            self.script_dir.parent
            / "day-06-am-blueprint-asesor-sains-perilaku"
            / "eval_rubric_scientific_blueprint.json"
        )

    def test_benchmark_suite_execution(self) -> None:
        """Memverifikasi bahwa benchmark 8 studi kasus Day 06 AM lolos 100% dengan MAE <= 0.05."""
        total, passed, mae, results = run_benchmark(self.benchmark_path)
        self.assertEqual(total, 8)
        self.assertEqual(passed, 8)
        self.assertLessEqual(mae, 0.05)

    def test_collective_shield_we_shielding(self) -> None:
        """Menguji deteksi perisai kolektif 'kami' pada insiden teknis (We-Shielding)."""
        transcript = (
            "Ketika database outage, tim kami segera membentuk war room. "
            "Kami meninjau log cluster, dan kelompok kami merestart node sampai normal."
        )
        res = self.calibrator.evaluate_transcript(transcript)
        self.assertTrue(res.is_collective_shield)
        self.assertEqual(res.personal_count, 0)
        self.assertGreaterEqual(res.collective_count, 3)
        self.assertLessEqual(res.calibrated_score, 2.0)
        self.assertTrue(any("Collective Credit Bias" in b for b in res.identified_biases))
        self.assertTrue(any("secara personal" in q for q in res.probing_recommendations))

    def test_vibe_trap_charisma_detection(self) -> None:
        """Menguji deteksi jebakan wawancara sebagai seni / vibe-check tanpa data empiris."""
        transcript = (
            "Bagi saya marketing adalah seni meraba jiwa konsumen. Saya mengandalkan intuisi tajam saya. "
            "Saya tebarkan energi positif, santai, dan mendesain konsep estetik yang berjiwa muda."
        )
        res = self.calibrator.evaluate_transcript(transcript)
        self.assertTrue(res.is_vibe_trap)
        self.assertEqual(res.calibrated_score, 1.0)
        self.assertTrue(any("Vibe-Check Trap" in b for b in res.identified_biases))
        self.assertTrue(any("metrik" in q.lower() for q in res.probing_recommendations))

    def test_hypothetical_textbook_trap(self) -> None:
        """Menguji deteksi jawaban hipotetis / teori buku teks (Pelanggaran Hukum Emas Flanagan)."""
        transcript = (
            "Kalau menurut teori, jika ada traffic spike atau serangan DDoS, seharusnya kita melihat CloudWatch "
            "dan sebaiknya menyalakan rate limiting. Di masa depan sistem akan lebih bagus jika autoscaling."
        )
        res = self.calibrator.evaluate_transcript(transcript)
        self.assertTrue(res.is_hypothetical_trap)
        self.assertLessEqual(res.calibrated_score, 2.0)
        self.assertTrue(any("Hukum Emas Flanagan" in b for b in res.identified_biases))
        self.assertTrue(any("kapan persisnya insiden nyata" in q.lower() for q in res.probing_recommendations))

    def test_lone_wolf_destructive_ego(self) -> None:
        """Menguji deteksi sindrom 'Lone Wolf' yang merusak konsensus organisasi."""
        transcript = (
            "Tim bisnis tidak paham teknologi dan tim engineering terlalu idealis. "
            "Saya tidak membuang waktu untuk rapat debat kusir. Saya menyusun rancangan sendiri "
            "selama akhir pekan, membawanya ke meja direktur tanpa memberitahu mereka, dan memo instruksi turun "
            "sehingga kedua tim terpaksa menurut."
        )
        res = self.calibrator.evaluate_transcript(transcript)
        self.assertTrue(res.is_lone_wolf)
        self.assertLessEqual(res.calibrated_score, 2.0)
        self.assertTrue(any("Blind to Systemic Health" in b for b in res.identified_biases))

    def test_star_performer_kaizen_gemba(self) -> None:
        """Menguji pengenalan kandidat Star Performer (Gemba walk kaizen pasca kegagalan)."""
        transcript = (
            "Itu kegagalan terbesar dalam karir saya. Alih-alih membela diri, saya langsung menyusun audit "
            "post-mortem dalam 24 jam. Saya membedah data telemetri, lalu secara personal turun ke gudang fisik "
            "selama 3 malam untuk mengamati alur sortir. Saya merombak SOP alur staging, mendesain ulang tata letak "
            "tanpa biaya tambahan, dan menguji coba sistem. Volume pengiriman naik namun keterlambatan nol persen."
        )
        res = self.calibrator.evaluate_transcript(transcript)
        self.assertTrue(res.kaizen_bonus)
        self.assertEqual(res.calibrated_score, 5.0)
        self.assertEqual(res.score_tier, "5.0 - Unggul / Star Performer")

    def test_star_breakdown_proportions(self) -> None:
        """Memverifikasi kalkulasi proporsi komponen STAR."""
        transcript = (
            "Ketika krisis H-3 rilis klien, backend dev resign. Saya mengunci backlog, membedah bug, "
            "mengambil alih dokumentasi, dan menegosiasikan fase rilis ke stakeholder."
        )
        res = self.calibrator.evaluate_transcript(transcript)
        breakdown = res.star_breakdown
        total_pct = sum(breakdown.values())
        self.assertAlmostEqual(total_pct, 100.0, places=1)
        self.assertGreaterEqual(breakdown["Action"], 30.0)


if __name__ == "__main__":
    unittest.main()
