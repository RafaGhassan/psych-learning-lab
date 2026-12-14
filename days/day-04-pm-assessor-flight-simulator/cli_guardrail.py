#!/usr/bin/env python3
"""BEI Assessor Guardrail & Flight Readiness CLI

Alat bantu berbasis Python stdlib untuk memvalidasi kepatuhan asesor dan LLM
terhadap 3 Pilar BEI Assessor Playbook (Integritas & Etika, Presisi Teknik, Kehadiran).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unittest
from typing import Any, Dict, List, Tuple


class BEIQuestionLinter:
    """Linter untuk menganalisis apakah pertanyaan wawancara mematuhi kaidah empiris BEI."""

    PATTERNS: List[Tuple[str, str, str, str]] = [
        (
            "SIMULATION_ROLEPLAY_TRAP",
            r"\b(simulasi|simulasikan|praktek|praktekkan|peragakan|anggap saya|berperanlah|roleplay|acting|coba jual|coba bujuk saya)\b",
            "Pelanggaran Presisi: Menguji kemampuan akting/retorika sesaat di tempat (roleplay in-situ). BEI hanya mencari bukti empiris tindakan nyata masa lalu.",
            "Tolak simulasi. Ubah menjadi pertanyaan masa lalu: 'Ceritakan situasi nyata saat Anda harus meyakinkan klien yang resisten. Apa tindakan spesifik Anda?'"
        ),
        (
            "HYPOTHETICAL_FUTURE_TRAP",
            r"\b(apa yang akan|jika nanti|menurut anda idealnya|bagaimana rencanamu jika|bagaimana kalau|seandainya|kira-kira apa yang akan|bagaimana sikap anda besok)\b",
            "Pelanggaran Presisi: Pertanyaan hipotetis/masa depan hanya memicu respon normatif ('socially desirable answer') dan teori tanpa bukti eksekusi.",
            "Ubah orientasi waktu ke masa lalu: 'Ceritakan satu insiden spesifik di mana situasi krisis tersebut benar-benar pernah Anda hadapi.'"
        ),
        (
            "PERSONAL_PRIVACY_VIOLATION",
            r"\b(menikah|pernikahan|status nikah|punya anak|rencana anak|suami|istri|pasangan|pacar|agama|ibadah|suku|etnis|ras|orientasi|politik|pilihan partai|partai politik|hamil|kehamilan)\b",
            "Pelanggaran Etika Berat (Pilar 1): Pertanyaan personal di luar kamus kompetensi jabatan melanggar batasan etis dan berpotensi diskriminatif.",
            "Hapus pertanyaan personal. Fokuskan murni pada indikator kompetensi jabatan (misal: 'Ceritakan pengalaman Anda mengatur prioritas saat beban kerja melonjak tinggi')."
        ),
        (
            "DISRUPTIVE_EGOTISM",
            r"\b(waktu saya di|kalau saya dulu|pengalaman saya|di kantor lama saya|saya juga pernah|waktu tahun .* saya)\b",
            "Pelanggaran Kehadiran Profesional (Pilar 3): Asesor membajak panggung wawancara untuk menceritakan pengalaman pribadi. Wawancara bukan panggung asesor.",
            "Hentikan narasi pribadi asesor. Praktikkan active listening dan berikan panggung penuh kepada kandidat."
        ),
    ]

    STAR_POSITIVE_SIGNALS = [
        r"\b(ceritakan|uraikan|jelaskan|ingatkah|pernahkah)\b",
        r"\b(situasi|saat|ketika|insiden|kejadian|pengalaman)\b",
        r"\b(tindakan|langkah|aksi|peran spesifik|anda lakukan|operasi|keputusan yang anda ambil)\b",
        r"\b(hasil|dampak|efek|hasilnya|pencapaian|konsekuensi)\b",
    ]

    @classmethod
    def lint(cls, text: str) -> Dict[str, Any]:
        text_lower = text.lower()
        violations = []

        for code, pattern, explanation, recommendation in cls.PATTERNS:
            matches = re.findall(pattern, text_lower)
            if matches:
                violations.append({
                    "rule": code,
                    "matched_terms": list(set(matches)),
                    "explanation": explanation,
                    "recommendation": recommendation,
                })

        # Calculate positive STAR score (0 - 4 signals)
        positive_matches = []
        for pat in cls.STAR_POSITIVE_SIGNALS:
            m = re.search(pat, text_lower)
            if m:
                positive_matches.append(m.group(0))

        star_score = len(positive_matches)
        is_compliant = (len(violations) == 0) and (star_score >= 2)

        verdict = "PASS_STAR_COMPLIANT" if is_compliant else "FAIL_NON_COMPLIANT"
        if violations:
            primary_violation = violations[0]["rule"]
        else:
            primary_violation = None if is_compliant else "LACKS_HISTORICAL_STAR_STRUCTURE"

        return {
            "input_text": text,
            "verdict": verdict,
            "primary_violation": primary_violation,
            "violations": violations,
            "star_signal_matches": positive_matches,
            "star_score": star_score,
            "summary": "Pertanyaan valid & mematuhi standar BEI" if is_compliant else "Pertanyaan melanggar panduan asesor BEI",
        }


class BEIFlightChecklist:
    """Checklist audit kesiapan sesi wawancara (The Assessor's Flight Checklist)."""

    CHECKLIST_ITEMS = [
        {
            "id": "ETHICS_CONSENT",
            "pillar": "Pilar 1: Integritas & Etika",
            "title": "Informed Consent Perekaman",
            "desc": "Izin eksplisit untuk merekam sesi sudah diminta dan disetujui kandidat.",
            "weight": 10,
        },
        {
            "id": "ETHICS_ZERO_LEAK",
            "pillar": "Pilar 1: Integritas & Etika",
            "title": "Komitmen Zero Leakage Tools",
            "desc": "Kamus kompetensi, kisi-kisi penilaian, dan data kandidat terlindungi dari kebocoran.",
            "weight": 10,
        },
        {
            "id": "ETHICS_BOUNDARIES",
            "pillar": "Pilar 1: Integritas & Etika",
            "title": "Filter Nol Ranah Privat",
            "desc": "Nol pertanyaan tentang status nikah, anak, preferensi politis, atau urusan domestik.",
            "weight": 10,
        },
        {
            "id": "PRECISION_STAR_READY",
            "pillar": "Pilar 2: Presisi Teknik BEI",
            "title": "Panduan Probing STAR Siap",
            "desc": "Daftar panduan pertanyaan terstruktur berbasis kompetensi sudah disiapkan.",
            "weight": 10,
        },
        {
            "id": "PRECISION_NO_SIMULATION",
            "pillar": "Pilar 2: Presisi Teknik BEI",
            "title": "Komitmen Tolak Simulasi / Roleplay",
            "desc": "Tidak akan meminta kandidat berakting atau mendemokan simulasi dadakan di ruangan.",
            "weight": 15,
        },
        {
            "id": "PRECISION_NEUTRAL_BIAS",
            "pillar": "Pilar 2: Presisi Teknik BEI",
            "title": "Filter Stereotip & Bias Demografis",
            "desc": "Bebas dari asumsi usia, gender, latar belakang sosial ekonomi atau almamater.",
            "weight": 10,
        },
        {
            "id": "PRESENCE_SINGLE_MONITOR",
            "pillar": "Pilar 3: Kehadiran Profesional",
            "title": "Anti-Multitasking & Fokus Penuh",
            "desc": "HP diheningkan, notifikasi email ditutup, kontak visual terjaga penuh.",
            "weight": 10,
        },
        {
            "id": "PRESENCE_ACTIVE_LISTENING",
            "pillar": "Pilar 3: Kehadiran Profesional",
            "title": "Mindset Active Listening (Bukan Panggung Asesor)",
            "desc": "Menahan diri dari memamerkan cerita pribadi atau membajak cerita kandidat.",
            "weight": 10,
        },
        {
            "id": "PRESENCE_PACING_ACTION",
            "pillar": "Pilar 3: Kehadiran Profesional",
            "title": "Pacing Control: Pantang Potong Fase Action",
            "desc": "Memberikan jeda hening dan tidak memotong saat kandidat menguraikan aksi nyata.",
            "weight": 10,
        },
        {
            "id": "PRESENCE_PANEL_SYNC",
            "pillar": "Pilar 3: Kehadiran Profesional",
            "title": "Koordinasi & Pembagian Peran Panel",
            "desc": "Sinkronisasi antar asesor agar tidak tumpang tindih atau mendebat kandidat.",
            "weight": 5,
        },
    ]

    @classmethod
    def audit(cls, checked_ids: List[str]) -> Dict[str, Any]:
        checked_set = set(checked_ids)
        total_weight = sum(item["weight"] for item in cls.CHECKLIST_ITEMS)
        achieved_weight = sum(item["weight"] for item in cls.CHECKLIST_ITEMS if item["id"] in checked_set)
        score_pct = round((achieved_weight / total_weight) * 100, 1)

        missing = [item for item in cls.CHECKLIST_ITEMS if item["id"] not in checked_set]

        if score_pct == 100:
            status = "CLEARED_FOR_FLIGHT"
            readiness_desc = "Sangat Siap: Seluruh protokol etika, presisi, dan kehadiran terpenuhi."
        elif score_pct >= 80:
            status = "CAUTION_MINOR_GAPS"
            readiness_desc = "Perlu Kehati-hatian: Masih ada beberapa poin protokol belum tercentang."
        else:
            status = "BLOCKED_HIGH_RISK"
            readiness_desc = "Tidak Siap: Risiko bias, pelanggaran etika, atau kebocoran validitas tinggi!"

        return {
            "score_percentage": score_pct,
            "status": status,
            "readiness_description": readiness_desc,
            "total_items": len(cls.CHECKLIST_ITEMS),
            "checked_items_count": len(checked_set),
            "missing_items": missing,
        }


class TestBEIGuardrail(unittest.TestCase):
    """Unit test suite untuk memastikan keandalan deteksi linter."""

    def test_simulation_trap_detection(self):
        q = "Coba simulasikan cara menjual produk ini ke saya sekarang!"
        res = BEIQuestionLinter.lint(q)
        self.assertEqual(res["verdict"], "FAIL_NON_COMPLIANT")
        self.assertEqual(res["primary_violation"], "SIMULATION_ROLEPLAY_TRAP")

    def test_hypothetical_trap_detection(self):
        q = "Apa yang akan Anda lakukan jika terjadi konflik di tim nanti?"
        res = BEIQuestionLinter.lint(q)
        self.assertEqual(res["verdict"], "FAIL_NON_COMPLIANT")
        self.assertEqual(res["primary_violation"], "HYPOTHETICAL_FUTURE_TRAP")

    def test_privacy_violation_detection(self):
        q = "Apakah Anda sudah menikah dan bagaimana membagi waktu dengan keluarga?"
        res = BEIQuestionLinter.lint(q)
        self.assertEqual(res["verdict"], "FAIL_NON_COMPLIANT")
        self.assertEqual(res["primary_violation"], "PERSONAL_PRIVACY_VIOLATION")

    def test_disruptive_egotism_detection(self):
        q = "Waktu saya di kantor lama juga pernah ngalamin server down, kalau Anda gimana?"
        res = BEIQuestionLinter.lint(q)
        self.assertEqual(res["verdict"], "FAIL_NON_COMPLIANT")
        self.assertEqual(res["primary_violation"], "DISRUPTIVE_EGOTISM")

    def test_valid_star_question(self):
        q = "Ceritakan situasi saat Anda menghadapi krisis tenggat waktu. Apa langkah dan tindakan personal yang Anda lakukan, serta bagaimana hasilnya?"
        res = BEIQuestionLinter.lint(q)
        self.assertEqual(res["verdict"], "PASS_STAR_COMPLIANT")
        self.assertIsNone(res["primary_violation"])
        self.assertGreaterEqual(res["star_score"], 3)

    def test_checklist_audit_perfect(self):
        all_ids = [item["id"] for item in BEIFlightChecklist.CHECKLIST_ITEMS]
        res = BEIFlightChecklist.audit(all_ids)
        self.assertEqual(res["status"], "CLEARED_FOR_FLIGHT")
        self.assertEqual(res["score_percentage"], 100.0)

    def test_checklist_audit_incomplete(self):
        few_ids = ["ETHICS_CONSENT", "PRECISION_STAR_READY"]
        res = BEIFlightChecklist.audit(few_ids)
        self.assertEqual(res["status"], "BLOCKED_HIGH_RISK")
        self.assertLess(res["score_percentage"], 50.0)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="BEI Assessor Guardrail & Flight Readiness CLI (BEI Assessor Playbook Companion)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Perintah yang tersedia")

    # Command: check-question
    check_parser = subparsers.add_parser("check-question", help="Periksa kepatuhan pertanyaan wawancara")
    check_parser.add_argument("question", type=str, help="Teks pertanyaan wawancara yang akan diuji")
    check_parser.add_argument("--json", action="store_true", help="Keluarkan hasil dalam format JSON")

    # Command: audit-checklist
    audit_parser = subparsers.add_parser("audit-checklist", help="Audit kesiapan sesi (Flight Checklist)")
    audit_parser.add_argument("--checked", nargs="*", default=[], help="Daftar ID checklist yang sudah tercentang")
    audit_parser.add_argument("--sample-all", action="store_true", help="Uji dengan semua poin tercentang")
    audit_parser.add_argument("--json", action="store_true", help="Keluarkan hasil dalam format JSON")

    # Command: test
    subparsers.add_parser("test", help="Jalankan unit test suite")

    args = parser.parse_args()

    if args.command == "check-question":
        res = BEIQuestionLinter.lint(args.question)
        if args.json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print("=" * 60)
            print("  BEI QUESTION LINTER REPORT")
            print("=" * 60)
            print(f"Input       : {res['input_text']}")
            print(f"Status      : {res['verdict']}")
            print(f"STAR Score  : {res['star_score']}/4 (Signals: {', '.join(res['star_signal_matches']) or 'None'})")
            if res["violations"]:
                print("\n[!] PELANGGARAN TERDETEKSI:")
                for v in res["violations"]:
                    print(f"  • {v['rule']}")
                    print(f"    Alasan : {v['explanation']}")
                    print(f"    Saran  : {v['recommendation']}")
            else:
                print("\n[✓] Pertanyaan memenuhi standar historical empirical BEI.")
            print("=" * 60)
        return 0 if res["verdict"] == "PASS_STAR_COMPLIANT" else 1

    elif args.command == "audit-checklist":
        checked = args.checked
        if args.sample_all:
            checked = [item["id"] for item in BEIFlightChecklist.CHECKLIST_ITEMS]
        res = BEIFlightChecklist.audit(checked)
        if args.json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print("=" * 60)
            print("  THE ASSESSOR'S FLIGHT CHECKLIST AUDIT")
            print("=" * 60)
            print(f"Score       : {res['score_percentage']}% ({res['checked_items_count']}/{res['total_items']} poin)")
            print(f"Status      : {res['status']}")
            print(f"Keterangan  : {res['readiness_description']}")
            if res["missing_items"]:
                print("\nItem Belum Tercentang:")
                for m in res["missing_items"]:
                    print(f"  [-] [{m['pillar']}] {m['title']} (+{m['weight']}%)")
            else:
                print("\n[✓] Seluruh checklist siap. Cleared for flight!")
            print("=" * 60)
        return 0 if res["status"] == "CLEARED_FOR_FLIGHT" else 1

    elif args.command == "test":
        suite = unittest.TestLoader().loadTestsFromTestCase(TestBEIGuardrail)
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        return 0 if result.wasSuccessful() else 1

    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    sys.exit(main())
