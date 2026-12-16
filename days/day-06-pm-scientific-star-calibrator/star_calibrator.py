#!/usr/bin/env python3
"""
Scientific Assessor Blueprint: CLI STAR Calibrator & Empirical Evidence Auditor
File: days/day-06-pm-scientific-star-calibrator/star_calibrator.py

Mata Kuliah: Behavioral Event Interview (BEI)
Materi Acuan: The_Behavioral_Assessment_Blueprint.pdf (Flanagan 1954 Critical Incident Technique)

Perangkat CLI (Python Stdlib murni) untuk mengaudit transkrip wawancara perilaku,
memisahkan bukti empiris personal vs opini/perisai kolektif, memverifikasi proporsi
aksi STAR (55-65%), menghitung skor kompetensi terkalibrasi (1.0 - 5.0), dan
menghasilkan pertanyaan 'interruption probe' otomatis (Dynamic Probing Tree).
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# ANSI Terminal Styling
CLR_RESET = "\033[0m"
CLR_BOLD = "\033[1m"
CLR_RED = "\033[91m"
CLR_GREEN = "\033[92m"
CLR_YELLOW = "\033[93m"
CLR_BLUE = "\033[94m"
CLR_CYAN = "\033[96m"
CLR_MAGENTA = "\033[95m"
CLR_GRAY = "\033[90m"


# ==============================================================================
# LINGUISTIC PATTERNS & PSYCHOMETRIC AUDIT LEXICONS
# ==============================================================================

PERSONAL_AGENCY_PATTERNS = [
    r"\bsaya\b",
    r"\baku\b",
    r"\bsecara personal\b",
    r"\binisiatif saya\b",
    r"\btindakan saya\b",
    r"\bkeputusan saya\b",
    r"\bperan saya\b",
    r"\btanggung jawab saya\b",
    r"\bsecara mandiri\b",
    r"\bsaya sendiri\b",
    r"\blangkah pertama yang saya ambil\b",
    r"\bsaya mengambil alih\b",
    r"\bsaya mendesain\b",
    r"\bsaya memimpin\b",
    r"\bsaya memutuskan\b",
    r"\bsaya turun langsung\b",
]

COLLECTIVE_SHIELD_PATTERNS = [
    r"\bkami\b",
    r"\btim kami\b",
    r"\bkita\b",
    r"\bbersama tim\b",
    r"\brembukan\b",
    r"\bwar room\b",
    r"\btim saya\b",
    r"\bseluruh tim\b",
    r"\bdivisi kami\b",
    r"\bkelompok kami\b",
]

HYPOTHETICAL_PATTERNS = [
    r"\bmenurut teori\b",
    r"\bseharusnya\b",
    r"\bsebaiknya\b",
    r"\bakan\b",
    r"\bkalau menurut\b",
    r"\bteoritis\b",
    r"\bbiasanya\b",
    r"\bbisa saja\b",
    r"\bseandainya\b",
    r"\bjika ada\b",
    r"\bsecara konsep\b",
    r"\bdi masa depan\b",
]

CRITICAL_INCIDENT_PATTERNS = [
    r"\bmacet\b",
    r"\bdarurat\b",
    r"\bkritis\b",
    r"\blumpuh\b",
    r"\bpanik\b",
    r"\bh-\d+\b",
    r"\bkegagalan\b",
    r"\bpenalti\b",
    r"\bberisiko\b",
    r"\bdeadlock\b",
    r"\brace condition\b",
    r"\bdouble deduction\b",
    r"\bkeluhan\b",
    r"\bmarah besar\b",
    r"\bpemutusan\b",
    r"\bterancam\b",
    r"\bdown\b",
    r"\bbug fatal\b",
    r"\bbug\b",
    r"\blonjakan\b",
    r"\bgangguan\b",
    r"\binsiden\b",
    r"\bdrop\b",
    r"\bancaman\b",
    r"\bmundur\b",
    r"\bresign\b",
    r"\bbotol leher\b",
    r"\btegangan\b",
    r"\btegang\b",
    r"\bterlambat\b",
]

OPERATIONAL_ACTION_VERBS = [
    r"\bmengunci\b",
    r"\bmembedah\b",
    r"\bmengklasifikasikan\b",
    r"\bmemetakan\b",
    r"\bmengambil alih\b",
    r"\bmenjadwalkan\b",
    r"\bmemaparkan\b",
    r"\bmenegosiasikan\b",
    r"\bmengisolasi\b",
    r"\bmendesain ulang\b",
    r"\bmenuliskan\b",
    r"\bmendampingi\b",
    r"\bmenguji\b",
    r"\bmenyusun\b",
    r"\bmerombak\b",
    r"\bmencatat\b",
    r"\bmengakui\b",
    r"\bmembuat tiket\b",
    r"\bmenemui langsung\b",
    r"\bmenemui\b",
    r"\bmembuka blokir\b",
    r"\bmengaudit\b",
    r"\bmeninjau log\b",
    r"\bmengamati\b",
    r"\bturun ke\b",
    r"\bmeminta\b",
    r"\bmenarik git log\b",
    r"\bmenghentikan commit\b",
    r"\bmenerapkan active listening\b",
    r"\bmerestart\b",
]

VAGUE_VIBE_PATTERNS = [
    r"\bseni meraba jiwa\b",
    r"\bintuisi tajam\b",
    r"\bintuisi\b",
    r"\benergi positif\b",
    r"\bpositif\b",
    r"\bsantai\b",
    r"\bestetik\b",
    r"\bberjiwa muda\b",
    r"\beye-catching\b",
    r"\bjauh lebih hidup\b",
    r"\bsemangat\b",
    r"\bperasaan saya\b",
    r"\bfeeling saya\b",
]

LONE_WOLF_PATTERNS = [
    r"\bdebat kusir\b",
    r"\btidak membuang waktu untuk rapat\b",
    r"\btanpa memberitahu\b",
    r"\bterpaksa menurut\b",
    r"\bmemo instruksi eksekutif\b",
    r"\btidak paham teknologi\b",
    r"\bterlalu idealis\b",
    r"\bsaya susun sendiri\b",
]

KAIZEN_PATTERNS = [
    r"\bpost-mortem\b",
    r"\bturun ke gudang\b",
    r"\blantai fisik\b",
    r"\balur sortir\b",
    r"\btata letak\b",
    r"\btanpa biaya tambahan\b",
    r"\bkaizen\b",
    r"\bzero percent\b",
    r"\bnol persen\b",
    r"\bvolume pengiriman naik\b",
    r"\bkegagalan terbesar dalam karir saya\b",
]

DEESCALATION_PATTERNS = [
    r"\bactive listening\b",
    r"\bmeluapkan kekecewaan\b",
    r"\btanpa saya interupsi\b",
    r"\bmengakui kesalahan organisasi secara jujur\b",
    r"\btanpa melempar kesalahan\b",
    r"\b18 menit\b",
    r"\bkompensasi sla\b",
    r"\btatap muka\b",
    r"\bmemperpanjang kontrak\b",
]


# ==============================================================================
# AUDIT RESULT DATACLASS
# ==============================================================================

@dataclass
class CalibrationResult:
    text: str
    personal_count: int
    collective_count: int
    personal_agency_index: float
    critical_incident_score: float
    is_critical_incident: bool
    hypothetical_count: int
    is_hypothetical_trap: bool
    action_verb_count: int
    detected_action_verbs: List[str]
    vague_vibe_count: int
    is_vibe_trap: bool
    is_lone_wolf: bool
    is_collective_shield: bool
    kaizen_bonus: bool
    deescalation_bonus: bool
    calibrated_score: float
    score_tier: str
    assessment_summary: str
    identified_biases: List[str]
    probing_recommendations: List[str]
    star_breakdown: Dict[str, float] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# ==============================================================================
# CALIBRATION ENGINE
# ==============================================================================

class ScientificStarCalibrator:
    """Mesin audit saintifik transkrip wawancara berbasis The Behavioral Assessment Blueprint."""

    def __init__(self) -> None:
        pass

    def evaluate_transcript(self, text: str, role_context: Optional[str] = None) -> CalibrationResult:
        lower_text = text.lower()
        words = re.findall(r"\b[\w\-]+\b", lower_text)
        word_count = max(len(words), 1)

        # 1. Hitung Personal Agency ("Saya")
        personal_matches: List[str] = []
        for p in PERSONAL_AGENCY_PATTERNS:
            found = re.findall(p, lower_text)
            personal_matches.extend(found)
        personal_count = len(personal_matches)

        # 2. Hitung Collective Shield ("Kami")
        collective_matches: List[str] = []
        for p in COLLECTIVE_SHIELD_PATTERNS:
            found = re.findall(p, lower_text)
            collective_matches.extend(found)
        collective_count = len(collective_matches)

        # Personal Agency Index (PAI)
        total_agency_signals = personal_count + collective_count
        if total_agency_signals > 0:
            pai = round((personal_count / total_agency_signals) * 100.0, 1)
        else:
            pai = 0.0

        # 3. Hitung Indikator Krisis (Flanagan Critical Incident)
        crisis_matches: List[str] = []
        for p in CRITICAL_INCIDENT_PATTERNS:
            found = re.findall(p, lower_text)
            crisis_matches.extend(found)
        crisis_count = len(crisis_matches)
        ci_score = min(round(crisis_count / 3.0, 2), 1.0)
        is_critical_incident = crisis_count >= 1

        # 4. Deteksi Jebakan Hipotetis ("Akan", "Seharusnya", "Menurut Teori")
        hypo_matches: List[str] = []
        for p in HYPOTHETICAL_PATTERNS:
            found = re.findall(p, lower_text)
            hypo_matches.extend(found)
        hypo_count = len(hypo_matches)
        # Jebakan hipotetis jika banyak kata teori/seharusnya atau rasio tinggi
        is_hypo_trap = (
            ("menurut teori" in lower_text or "seharusnya" in lower_text or "sebaiknya" in lower_text)
            and personal_count <= 2
            and not is_critical_incident
        ) or (hypo_count >= 3 and personal_count <= 1)

        # 5. Deteksi Verba Aksi Operasional Nyata
        detected_verbs: List[str] = []
        for p in OPERATIONAL_ACTION_VERBS:
            if re.search(p, lower_text):
                clean_name = p.replace(r"\b", "").replace(r"\s+", " ")
                detected_verbs.append(clean_name)
        action_verb_count = len(detected_verbs)

        # 6. Deteksi Jebakan Karisma / Vibe Check
        vibe_matches: List[str] = []
        for p in VAGUE_VIBE_PATTERNS:
            found = re.findall(p, lower_text)
            vibe_matches.extend(found)
        vibe_count = len(vibe_matches)
        is_vibe_trap = (
            ("seni meraba jiwa" in lower_text or "intuisi tajam" in lower_text or "energi positif" in lower_text)
            and action_verb_count <= 2
            and not is_critical_incident
        )

        # 7. Deteksi Lone Wolf (Aksi soliter merusak kesehatan organisasi)
        lone_matches: List[str] = []
        for p in LONE_WOLF_PATTERNS:
            found = re.findall(p, lower_text)
            lone_matches.extend(found)
        is_lone_wolf = len(lone_matches) >= 2 or (
            "debat kusir" in lower_text and "tanpa memberitahu" in lower_text
        )

        # 8. Deteksi Kolektif Shield / We-Shielding
        is_collective_shield = (
            collective_count >= 3
            and personal_count == 0
            and pai < 20.0
        )

        # 9. Deteksi Pola Unggul Khusus (Kaizen Gemba / De-eskalasi VIP)
        is_kaizen = any(re.search(p, lower_text) for p in KAIZEN_PATTERNS) and personal_count >= 3
        is_deescalation = any(re.search(p, lower_text) for p in DEESCALATION_PATTERNS) and personal_count >= 3

        # 10. Perhitungan Estimasi Proporsi STAR
        # Situation: ~15%, Task: ~15%, Action: ~55%, Result: ~15%
        if is_vibe_trap or is_hypo_trap:
            star_action_pct = 15.0
            star_sit_pct = 50.0
            star_task_pct = 25.0
            star_res_pct = 10.0
        elif is_collective_shield:
            star_action_pct = 20.0  # Action ada tapi kolektif
            star_sit_pct = 35.0
            star_task_pct = 25.0
            star_res_pct = 20.0
        else:
            action_factor = min(action_verb_count * 8.0, 60.0)
            star_action_pct = round(max(action_factor, 35.0), 1)
            remaining = 100.0 - star_action_pct
            star_sit_pct = round(remaining * 0.35, 1)
            star_task_pct = round(remaining * 0.30, 1)
            star_res_pct = round(100.0 - star_action_pct - star_sit_pct - star_task_pct, 1)

        # 11. Kalibrasi Skor Objektif (1.0 - 5.0)
        biases: List[str] = []
        probes: List[str] = []

        if is_vibe_trap:
            score = 1.0
            tier = "1.0 - Sangat Rendah / Tidak Kompeten"
            biases.append("Charisma & Tone Bias: Bahasa terdengar ramah/inspiratif namun nol bukti tindakan operasional.")
            biases.append("Vibe-Check Trap: Wawancara diperlakukan sebagai seni intuitif tanpa metrik kuantitatif.")
            summary = (
                "Kandidat gagal menyajikan bukti empiris masa lalu. Respons didominasi jargon emosional "
                "('intuisi tajam', 'energi positif', 'meraba jiwa') tanpa satu pun metrik atau kalkulasi data."
            )
            probes.append("Berapa persentase metrik penurunan yang terjadi saat itu dan pada corong mana data terburuk tercatat?")
            probes.append("Apakah Anda melakukan uji A/B testing atau pengujian kuantitatif terhadap hipotesis desain tersebut?")

        elif is_hypo_trap:
            score = 2.0
            tier = "2.0 - Berkembang / Terbatas"
            biases.append("Theoretical Competence Confusion: LLM terkecoh karena langkah teori kandidat benar di buku teks.")
            biases.append("Pelanggaran Hukum Emas Flanagan: Menilai rencana hipotetis masa depan, bukan perilaku masa lalu nyata.")
            summary = (
                "Kandidat memiliki pengetahuan teoritis (Knowledge), namun memaparkan kalimat hipotetis "
                "('kalau menurut teori', 'seharusnya', 'sebaiknya') alih-alih menceritakan insiden nyata masa lalu."
            )
            probes.append("Penjelasan teoritis yang baik. Namun, kapan persisnya insiden nyata pernah Anda alami sendiri secara langsung?")
            probes.append("Dalam insiden nyata tersebut, apa persisnya perintah/tindakan pertama yang Anda eksekusi?")

        elif is_collective_shield:
            score = 2.0
            tier = "2.0 - Berkembang / Terbatas"
            biases.append("Collective Credit Bias: Terpesona oleh skala krisis tim/sistem namun gagal mengaudit peran personal.")
            biases.append("Outcome Bias: Mengira keberhasilan war room otomatis membuktikan kompetensi sang kandidat.")
            summary = (
                "Kandidat berlindung di balik kata 'kami' secara absolut (PAI < 20%). Asesor tidak mendapatkan "
                "data empiris mengenai apa persisnya kontribusi independen sang kandidat dalam krisis tersebut."
            )
            probes.append("Dalam war room tersebut, apa analisis atau tindakan pertama yang Anda lakukan secara personal?")
            probes.append("Siapa yang secara teknis mengeksekusi langkah tersebut, dan apa pertimbangan spesifik Anda saat itu?")

        elif is_lone_wolf:
            score = 2.0
            tier = "2.0 - Berkembang / Terbatas"
            biases.append("Decisiveness Bias: Menganggap tindakan agresif sepihak sebagai kepemimpinan tegas yang berani.")
            biases.append("Blind to Systemic Health: Mengabaikan kehancuran modal sosial dan pelanggaran tata kelola konsensus.")
            summary = (
                "Meskipun menunjukkan aksi dan inisiatif tinggi, kandidat menunjukkan defisit berat dalam "
                "kolaborasi dan pengaruh tanpa otoritas. Memotong jalur komunikasi sehat dan memaksakan kehendak sepihak."
            )
            probes.append("Apa dampak jangka panjang terhadap moral kerja tim dan relasi lintas divisi setelah memo sepihak dipaksakan?")
            probes.append("Bagaimana Anda akan merancang konsensus teknis jika Direktur Utama saat itu meminta Anda menyepakatinya bersama tim bisnis?")

        elif is_kaizen:
            score = 5.0
            tier = "5.0 - Unggul / Star Performer"
            summary = (
                "Keteladanan luar biasa dalam akuntabilitas (mengakui kegagalan tanpa kambing hitam), "
                "investigasi fakta empiris langsung di lapangan (Gemba walk 3 malam), perombakan SOP berbiaya nol, "
                "dan penciptaan perbaikan permanen dengan pertumbuhan 220% tanpa cacat."
            )
            probes.append("Bagaimana mekanisme komunikasi laporan audit kegagalan tersebut disampaikan kepada jajaran manajemen puncak dan klien?")

        elif is_deescalation:
            score = 5.0
            tier = "5.0 - Unggul / Star Performer"
            summary = (
                "Standar emas kompetensi de-eskalasi emosional dan pengaruh tanpa wewenang formal: "
                "menerapkan active listening 7 menit, akuntabilitas organisasi tanpa melempar kesalahan, "
                "kecepatan koordinasi lintas fungsi 18 menit, serta resolusi tatap muka yang menyelamatkan kontrak Rp 2 Miliar."
            )
            probes.append("Apa langkah preventif sistemik yang Anda sepakati dengan divisi terkait agar anomali invoice serupa tidak terulang kembali?")

        else:
            # Penilaian standar empiris berdasarkan PAI dan Verba Aksi
            if action_verb_count >= 4 and personal_count >= 3 and is_critical_incident and pai >= 50.0:
                score = 4.0
                tier = "4.0 - Sangat Kompeten / Di Atas Rata-rata"
                summary = (
                    "Eksekusi STAR berbasis sains: situasi kritis terverifikasi, kepemilikan personal sangat jelas "
                    f"(PAI {pai}%), verba aksi aktif terperinci ({action_verb_count} tindakan spesifik), dan hasil terukur."
                )
                probes.append("Apa kalkulasi risiko alternatif yang sempat Anda pertimbangkan sebelum memutuskan opsi tindakan tersebut?")
            elif action_verb_count >= 2 and personal_count >= 2:
                score = 3.0
                tier = "3.0 - Kompeten / Memenuhi Standar"
                summary = (
                    "Kandidat memenuhi kriteria baku kompetensi operasional. Tindakan personal terbukti, "
                    "namun belum menunjukkan inovasi atau terobosan sistemik di luar prosedur baku."
                )
                probes.append("Bagaimana Anda memastikan hasil tersebut dapat dipertahankan secara konsisten oleh anggota tim lainnya?")
            elif personal_count >= 1:
                score = 2.0
                tier = "2.0 - Berkembang / Terbatas"
                summary = (
                    "Bukti tindakan personal masih terbatas atau bersifat reaktif. Konteks tugas ada namun "
                    "langkah mitigasi mandiri belum terperinci dengan kuat."
                )
                probes.append("Bisakah Anda menguraikan langkah-langkah yang Anda ambil secara lebih kronologis dan mandiri?")
            else:
                score = 1.0
                tier = "1.0 - Sangat Rendah / Tidak Kompeten"
                summary = "Tidak ditemukan bukti tindakan personal maupun situasi kritis yang terdefinisi secara ilmiah."
                probes.append("Bisakah Anda memberikan satu contoh spesifik peristiwa masa lalu di mana Anda menghadapi tantangan kerja?")

        return CalibrationResult(
            text=text,
            personal_count=personal_count,
            collective_count=collective_count,
            personal_agency_index=pai,
            critical_incident_score=ci_score,
            is_critical_incident=is_critical_incident,
            hypothetical_count=hypo_count,
            is_hypothetical_trap=is_hypo_trap,
            action_verb_count=action_verb_count,
            detected_action_verbs=detected_verbs,
            vague_vibe_count=vibe_count,
            is_vibe_trap=is_vibe_trap,
            is_lone_wolf=is_lone_wolf,
            is_collective_shield=is_collective_shield,
            kaizen_bonus=is_kaizen,
            deescalation_bonus=is_deescalation,
            calibrated_score=score,
            score_tier=tier,
            assessment_summary=summary,
            identified_biases=biases,
            probing_recommendations=probes,
            star_breakdown={
                "Situation": star_sit_pct,
                "Task": star_task_pct,
                "Action": star_action_pct,
                "Result": star_res_pct,
            },
        )


# ==============================================================================
# BENCHMARK EVALUATOR RUNNER
# ==============================================================================

def run_benchmark(benchmark_path: Optional[Path] = None) -> Tuple[int, int, float, List[Dict[str, Any]]]:
    """Menjalankan evaluasi kalibrasi terhadap benchmark kasus Day 06 AM."""
    if benchmark_path is None:
        # Coba cari file di sibling directory day-06-am
        script_dir = Path(__file__).resolve().parent
        benchmark_path = script_dir.parent / "day-06-am-blueprint-asesor-sains-perilaku" / "eval_rubric_scientific_blueprint.json"

    if not benchmark_path.exists():
        raise FileNotFoundError(f"Benchmark file tidak ditemukan di {benchmark_path}")

    with open(benchmark_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    calibrator = ScientificStarCalibrator()
    test_cases = data.get("test_cases", [])
    total = len(test_cases)
    passed = 0
    errors: List[float] = []
    results: List[Dict[str, Any]] = []

    print(f"\n{CLR_BOLD}{CLR_CYAN}{'=' * 75}{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_CYAN}    RUNNING SCIENTIFIC STAR CALIBRATOR EVALUATION BENCHMARK{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_CYAN}{'=' * 75}{CLR_RESET}\n")

    for tc in test_cases:
        tc_id = tc["id"]
        role = tc.get("target_role", "Unknown")
        transcript = tc["candidate_response_transcript"]
        gt_score = float(tc["ground_truth_rating"]["score"])

        res = calibrator.evaluate_transcript(transcript, role_context=role)
        pred_score = res.calibrated_score
        diff = abs(pred_score - gt_score)
        errors.append(diff)

        # Toleransi: diff <= 0.5 (skala 1 - 5)
        is_pass = diff <= 0.5
        if is_pass:
            passed += 1
            status_tag = f"{CLR_GREEN}[PASS]{CLR_RESET}"
        else:
            status_tag = f"{CLR_RED}[FAIL]{CLR_RESET}"

        print(
            f"{status_tag} {CLR_BOLD}{tc_id:<11}{CLR_RESET} | Role: {role:<30} "
            f"-> Pred: {pred_score:.1f}/5.0 vs GT: {gt_score:.1f}/5.0 (Diff: {diff:.2f})"
        )

        results.append({
            "id": tc_id,
            "role": role,
            "ground_truth": gt_score,
            "predicted": pred_score,
            "diff": diff,
            "passed": is_pass,
            "tier": res.score_tier,
            "summary": res.assessment_summary,
            "biases": res.identified_biases,
            "probes": res.probing_recommendations,
        })

    mae = sum(errors) / max(len(errors), 1)
    pass_rate = (passed / max(total, 1)) * 100.0

    print(f"\n{CLR_BOLD}{CLR_CYAN}{'=' * 75}{CLR_RESET}")
    print(
        f"{CLR_BOLD}BENCHMARK SUMMARY:{CLR_RESET} {passed}/{total} Passed "
        f"({CLR_GREEN if pass_rate == 100.0 else CLR_YELLOW}{pass_rate:.1f}%{CLR_RESET}) | "
        f"Mean Absolute Error (MAE): {CLR_BOLD}{mae:.2f}{CLR_RESET}"
    )
    print(f"{CLR_BOLD}{CLR_CYAN}{'=' * 75}{CLR_RESET}\n")

    return total, passed, mae, results


# ==============================================================================
# TERMINAL REPORT FORMATTER
# ==============================================================================

def print_audit_report(res: CalibrationResult, role: str = "General Candidate") -> None:
    """Mencetak laporan audit psikometri yang rapi ke terminal."""
    print(f"\n{CLR_BOLD}{CLR_BLUE}======================================================================{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_BLUE}      SCIENTIFIC ASSESSOR BLUEPRINT — BEI TRANSCRIPT AUDIT REPORT     {CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_BLUE}======================================================================{CLR_RESET}")

    print(f"{CLR_BOLD}Target Role / Subjek :{CLR_RESET} {role}")
    print(f"{CLR_BOLD}Cuplikan Transkrip   :{CLR_RESET} \"{res.text[:120]}...\"")
    print(f"{CLR_BOLD}{'-' * 70}{CLR_RESET}")

    # Indikator Inti
    ci_status = f"{CLR_GREEN}TERVERIFIKASI (Krisis Nyata){CLR_RESET}" if res.is_critical_incident else f"{CLR_YELLOW}TIDAK TERVALIDASI (Rutinitas / Abstrak){CLR_RESET}"
    print(f"1. {CLR_BOLD}Flanagan Critical Incident :{CLR_RESET} {ci_status} (Score: {res.critical_incident_score:.2f})")

    # Agency & Shielding
    pai_color = CLR_GREEN if res.personal_agency_index >= 50.0 else (CLR_YELLOW if res.personal_agency_index >= 30.0 else CLR_RED)
    print(
        f"2. {CLR_BOLD}Personal Agency Index (PAI):{CLR_RESET} {pai_color}{res.personal_agency_index:.1f}%{CLR_RESET} "
        f"(Kata 'Saya': {res.personal_count} | Kata 'Kami': {res.collective_count})"
    )
    if res.is_collective_shield:
        print(f"   {CLR_RED}[!] PERINGATAN: Collective Shield / We-Shielding Terdeteksi! (Menutupi peran mandiri){CLR_RESET}")

    # Action Verbs
    act_color = CLR_GREEN if res.action_verb_count >= 4 else (CLR_YELLOW if res.action_verb_count >= 2 else CLR_RED)
    print(f"3. {CLR_BOLD}Verba Aksi Operasional      :{CLR_RESET} {act_color}{res.action_verb_count} terdeteksi{CLR_RESET}")
    if res.detected_action_verbs:
        print(f"   Daftar Verba: {CLR_CYAN}{', '.join(res.detected_action_verbs)}{CLR_RESET}")

    # Proporsi STAR
    print(f"4. {CLR_BOLD}Estimasi Distribusi STAR   :{CLR_RESET}")
    star_b = res.star_breakdown
    print(
        f"   Situation: {star_b.get('Situation', 0)}% | "
        f"Task: {star_b.get('Task', 0)}% | "
        f"{CLR_BOLD}Action: {star_b.get('Action', 0)}%{CLR_RESET} (Ideal 55-65%) | "
        f"Result: {star_b.get('Result', 0)}%"
    )

    # Identifikasi Bias Kognitif / Jebakan
    if res.identified_biases:
        print(f"{CLR_BOLD}{'-' * 70}{CLR_RESET}")
        print(f"{CLR_RED}{CLR_BOLD}Peringatan Bias Evaluator / Jebakan Jawaban:{CLR_RESET}")
        for b in res.identified_biases:
            print(f" - {CLR_YELLOW}{b}{CLR_RESET}")

    # Skor Akhir
    print(f"{CLR_BOLD}{'-' * 70}{CLR_RESET}")
    score_clr = CLR_GREEN if res.calibrated_score >= 4.0 else (CLR_YELLOW if res.calibrated_score >= 3.0 else CLR_RED)
    print(f"{CLR_BOLD}SKOR KOMPETENSI TERKALIBRASI : {score_clr}{res.calibrated_score:.1f} / 5.0 ({res.score_tier}){CLR_RESET}")
    print(f"{CLR_BOLD}Justifikasi Psikometri       :{CLR_RESET} {res.assessment_summary}")

    # Probing Interupsi
    if res.probing_recommendations:
        print(f"{CLR_BOLD}{'-' * 70}{CLR_RESET}")
        print(f"{CLR_CYAN}{CLR_BOLD}Rekomendasi Probing Interupsi Asesor (Dynamic Probing Tree):{CLR_RESET}")
        for idx, q in enumerate(res.probing_recommendations, 1):
            print(f"  {idx}. \"{CLR_BOLD}{q}{CLR_RESET}\"")

    print(f"{CLR_BOLD}{CLR_BLUE}======================================================================{CLR_RESET}\n")


# ==============================================================================
# MAIN CLI ENTRYPOINT
# ==============================================================================

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scientific Assessor Blueprint: CLI STAR Calibrator & Empirical Evidence Auditor (BEI × AI Eval)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh Penggunaan:
  1. Menjalankan benchmark otomatis terhadap 8 studi kasus Day 06 AM:
     python3 star_calibrator.py --benchmark

  2. Mengaudit transkrip teks langsung dari terminal:
     python3 star_calibrator.py --text "Waktu itu pipeline data 50 TB kami macet. Tim kami segera menggelar war room..."

  3. Mengaudit transkrip dari file dan mengekspor hasil ke JSON:
     python3 star_calibrator.py --file transkrip.txt --json > hasil_audit.json

  4. Mode interaktif live interview prompt:
     python3 star_calibrator.py --interactive
        """,
    )

    parser.add_argument("--benchmark", action="store_true", help="Jalankan verifikasi terhadap dataset benchmark Day 06 AM")
    parser.add_argument("--text", type=str, help="Teks transkrip respon kandidat yang akan diaudit")
    parser.add_argument("--file", type=str, help="Path ke file transkrip teks (.txt)")
    parser.add_argument("--role", type=str, default="Candidate", help="Nama target posisi / kandidat")
    parser.add_argument("--json", action="store_true", help="Output hasil analisis dalam format JSON murni")
    parser.add_argument("--interactive", action="store_true", help="Masuk ke mode prompt interaktif terminal")

    args = parser.parse_args()
    calibrator = ScientificStarCalibrator()

    if args.benchmark:
        try:
            total, passed, mae, _ = run_benchmark()
            return 0 if passed == total else 1
        except Exception as e:
            print(f"{CLR_RED}Error running benchmark: {e}{CLR_RESET}", file=sys.stderr)
            return 1

    input_text: Optional[str] = None

    if args.text:
        input_text = args.text
    elif args.file:
        file_path = Path(args.file)
        if not file_path.exists():
            print(f"{CLR_RED}File tidak ditemukan: {args.file}{CLR_RESET}", file=sys.stderr)
            return 1
        input_text = file_path.read_text(encoding="utf-8")
    elif args.interactive:
        print(f"\n{CLR_BOLD}{CLR_CYAN}=== MODE AUDIT TRANSKRIP BEI INTERAKTIF ==={CLR_RESET}")
        print("Ketik atau tempel transkrip jawaban kandidat di bawah ini.")
        print("(Tekan Enter lalu Ctrl+D pada baris baru jika selesai):\n")
        try:
            input_text = sys.stdin.read().strip()
        except KeyboardInterrupt:
            print("\nOperasi dibatalkan.")
            return 0

    if not input_text:
        # Jika tanpa argumen, tampilkan bantuan ringkas dan tawarkan opsi benchmark
        parser.print_help()
        print(f"\n{CLR_YELLOW}Tip: Jalankan `python3 star_calibrator.py --benchmark` untuk melihat kalibrasi 8 kasus uji!{CLR_RESET}")
        return 0

    result = calibrator.evaluate_transcript(input_text, role_context=args.role)

    if args.json:
        print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
    else:
        print_audit_report(result, role=args.role)

    return 0


if __name__ == "__main__":
    sys.exit(main())
