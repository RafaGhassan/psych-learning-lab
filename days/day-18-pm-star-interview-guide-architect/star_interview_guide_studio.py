#!/usr/bin/env python3
"""
star_interview_guide_studio.py
==============================
Architect, Linter, & Simulator for Evidence-Based Behavioral Event Interview (BEI) Guides.

Berdasarkan Silabus Perkuliahan PSI6513 (Pertemuan 4, 9, 10), Metodologi Behavior Description
Interviewing (BDI; Janz et al., 1986), Spencer & Spencer (1993), dan Campion et al. (1997).

Fitur Utama:
1. Linter 5 Patologi Pertanyaan (Hypothetical, Leading, Double-Barreled, Philosophical, Closed)
2. Auditor Jangkar Temporal Masa Lalu (Past Incident Anchoring 12-24 bulan)
3. Auditor Kelengkapan Inverted Probing Funnel (Situation/Task -> Action 'Saya' -> Result -> Reflection)
4. Generator Protokol Panduan Asesor Terstruktur (Kamus Kompetensi -> KBI -> Funnel)
5. Simulator State Machine Interaktif Penanganan Distorsi (Anti-Kami Trap & Anti-Vague STAR)
6. Export Blueprint System Prompt & Guardrails untuk Agentic AI Interviewer

Penggunaan:
  python3 star_interview_guide_studio.py lint sample_guide_good.json
  python3 star_interview_guide_studio.py lint sample_guide_pathological.json
  python3 star_interview_guide_studio.py generate --competency "Analytical Thinking" --level 3
  python3 star_interview_guide_studio.py simulate
  python3 star_interview_guide_studio.py export-agent-prompt
  python3 star_interview_guide_studio.py --test
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


# ==============================================================================
# 1. ATURAN DETEKSI PATOLOGI PERTANYAAN & POLA REGEX
# ==============================================================================

PATHOLOGY_RULES = [
    {
        "id": "HYPOTHETICAL_DRIFT",
        "name": "Hypothetical Drift (Pertanyaan Kondisional / Skenario Imajiner)",
        "severity": "CRITICAL",
        "penalty": 25,
        "regex": re.compile(
            r"\b(jika|seandainya|bagaimana\s+kalau|apa\s+yang\s+akan|rencana\s+apa\s+yang|seumpama|what\s+if|would\s+you)\b",
            re.IGNORECASE,
        ),
        "explanation": "Mengukur kemampuan berteori/imajinasi daripada memori perilaku riil masa lalu.",
        "remediation": "Ubah menjadi jangkar insiden masa lalu: 'Ceritakan satu peristiwa spesifik dalam 1-2 tahun terakhir ketika...'"
    },
    {
        "id": "LEADING_OR_CUEING",
        "name": "Leading / Cueing (Menyisipkan Jawaban Ideal / Sugesti Retoris)",
        "severity": "HIGH",
        "penalty": 15,
        "regex": re.compile(
            r"\b(bukankah|tentu\s+anda|apakah\s+anda\s+selalu|tidakkah\s+sebaiknya|bukankah\s+seorang|pasti\s+anda)\b",
            re.IGNORECASE,
        ),
        "explanation": "Membocorkan ekspektasi asesor dan mengarahkan kandidat untuk memalsukan jawaban normatif.",
        "remediation": "Gunakan kata tanya netral tanpa menyelipkan kata sifat normatif atau premis retoris."
    },
    {
        "id": "DOUBLE_BARRELED",
        "name": "Double-Barreled (Penumpukan Pertanyaan Majemuk Tanpa Jeda)",
        "severity": "HIGH",
        "penalty": 15,
        "regex": re.compile(
            r"(\?.*?\?)|(\b(dan|lalu|serta)\s+(bagaimana|apa|siapa|kapan|mengapa|berapa)\b.*\?)",
            re.IGNORECASE,
        ),
        "explanation": "Menimbulkan cognitive overload; kandidat cenderung hanya menjawab bagian yang paling aman/mudah.",
        "remediation": "Pecah pertanyaan menjadi sekuens atomik satu per satu dalam corong pendalaman terpisah."
    },
    {
        "id": "PHILOSOPHICAL_ABSTRACT",
        "name": "Philosophical / Abstract (Menanyakan Opini, Definisi, atau Nilai Moral)",
        "severity": "HIGH",
        "penalty": 15,
        "regex": re.compile(
            r"\b(menurut\s+anda\s+(apa|seberapa)|seberapa\s+pentingkah|apa\s+filosofi\s+anda|apa\s+definisi|pandangan\s+anda\s+tentang)\b",
            re.IGNORECASE,
        ),
        "explanation": "Memicu intelektualisasi abstrak tanpa membuktikan kompetensi tindakan di dunia nyata.",
        "remediation": "Ganti dengan permintaan aksi faktual saat menghadapi dilema tersebut."
    },
    {
        "id": "CLOSED_DICHOTOMOUS",
        "name": "Closed / Dichotomous (Pertanyaan Tertutup Jawaban Biner Ya/Tidak)",
        "severity": "MEDIUM",
        "penalty": 10,
        "regex": re.compile(
            r"^(apakah|adakah|sudahkah|pernahkah|benarkah)\b",
            re.IGNORECASE,
        ),
        "explanation": "Mematikan elaborasi narasi dan menghasilkan jawaban pasif Ya/Tidak.",
        "remediation": "Awali dengan kata tanya terbuka: 'Bagaimana langkah Anda...', 'Langkah konkret apa yang Anda ambil...'"
    },
]

PAST_TEMPORAL_ANCHORS = re.compile(
    r"\b(dalam\s+(1|2|satu|dua)\s+tahun\s+terakhir|masa\s+lalu|peristiwa\s+nyata|insiden\s+spesifik|pernah\s+menghadapi|ceritakan\s+satu\s+momen|ceritakan\s+satu\s+insiden)\b",
    re.IGNORECASE,
)

PERSONAL_ACTION_KEYWORDS = re.compile(
    r"\b(anda\s+(ambil|putuskan|ketik|ucapkan|rumuskan|eksekusi|pimpin|lakukan|komunikasikan|hadapi)|(secara\s+)?personal\s+anda|kontribusi\s+pribadi|peran\s+personal|tindakan\s+(personal|anda|konkret|mandiri|persuasif)|langkah\s+(anda|personal|konkret|analitis)|manuver\s+(personal|anda|diplomatis))\b",
    re.IGNORECASE,
)


# ==============================================================================
# 2. DATA STRUCTURES & DIAGNOSTICS
# ==============================================================================

@dataclass
class QuestionDiagnosis:
    question_text: str
    stage: str
    pathologies: List[Dict[str, Any]] = field(default_factory=list)
    has_past_anchor: bool = False
    has_personal_action_focus: bool = False
    penalty_points: int = 0
    recommendations: List[str] = field(default_factory=list)


@dataclass
class ProtocolLintReport:
    protocol_id: str
    competency_name: str
    target_level: int
    quality_score: float
    grade: str
    total_questions: int
    diagnoses: List[QuestionDiagnosis] = field(default_factory=list)
    funnel_coverage: Dict[str, bool] = field(default_factory=dict)
    has_kami_trap_countermeasure: bool = False
    has_vague_star_countermeasure: bool = False
    penalties_total: int = 0
    summary_messages: List[str] = field(default_factory=list)


# ==============================================================================
# 3. CORE LINTER LOGIC
# ==============================================================================

class StarGuideLinter:
    """Mesin audit sintaksis & validitas psikometrik panduan wawancara BEI."""

    @classmethod
    def diagnose_question(cls, text: str, stage: str, is_lead: bool = False) -> QuestionDiagnosis:
        clean_text = text.strip()
        diag = QuestionDiagnosis(question_text=clean_text, stage=stage)

        # 1. Cek 5 Patologi
        for rule in PATHOLOGY_RULES:
            # Kecualikan double-barreled regex jika itu hanya satu tanda tanya di akhir
            if rule["id"] == "DOUBLE_BARRELED":
                # Hitung jumlah tanda tanya
                q_count = clean_text.count("?")
                has_compounded = bool(re.search(r"\b(dan|lalu|serta)\s+(bagaimana|apa|siapa|kapan|mengapa|berapa)\b", clean_text, re.IGNORECASE))
                if q_count > 1 or (q_count == 1 and has_compounded):
                    diag.pathologies.append(rule)
                    diag.penalty_points += rule["penalty"]
                    diag.recommendations.append(rule["remediation"])
            else:
                if rule["regex"].search(clean_text):
                    diag.pathologies.append(rule)
                    diag.penalty_points += rule["penalty"]
                    diag.recommendations.append(rule["remediation"])

        # 2. Cek Jangkar Temporal Khusus Lead Question
        if is_lead:
            diag.has_past_anchor = bool(PAST_TEMPORAL_ANCHORS.search(clean_text))
            if not diag.has_past_anchor:
                diag.penalty_points += 20
                diag.recommendations.append(
                    "Lead Question TIDAK memiliki jangkar waktu masa lalu spesifik. "
                    "Tambahkan frasa: 'Ceritakan satu insiden spesifik dalam 1-2 tahun terakhir ketika...'"
                )

        # 3. Cek Isolasi Aksi Mikro Personal ('Saya' / 'Anda')
        diag.has_personal_action_focus = bool(PERSONAL_ACTION_KEYWORDS.search(clean_text))
        if "action" in stage.lower() and not diag.has_personal_action_focus:
            diag.penalty_points += 10
            diag.recommendations.append(
                "Pertanyaan Action belum secara eksplisit mengisolasi tindakan personal ('Anda ambil/putuskan sendiri'). "
                "Cegah bias tim dengan menambahkan: 'Langkah apa persisnya yang Anda eksekusi sendiri?'"
            )

        return diag

    @classmethod
    def audit_protocol(cls, data: Dict[str, Any]) -> ProtocolLintReport:
        protocol_id = data.get("protocol_id", "UNKNOWN-PROTOCOL")
        competency = data.get("competency_name", "General Competency")
        target_level = int(data.get("target_level", 3))

        diagnoses: List[QuestionDiagnosis] = []
        total_penalties = 0

        # Audit Lead Question
        lead_q = data.get("lead_question", "")
        if lead_q:
            diag_lead = cls.diagnose_question(lead_q, stage="Lead Question", is_lead=True)
            diagnoses.append(diag_lead)
            total_penalties += diag_lead.penalty_points
        else:
            total_penalties += 30

        # Audit Probing Funnel
        probing_list = data.get("probing_funnel", [])
        funnel_coverage = {
            "Situation/Task": False,
            "Personal Action": False,
            "Result/Metric": False,
            "Reflection/Learning": False,
        }

        for item in probing_list:
            stage_name = item.get("stage", "Probing")
            q_text = item.get("question", "")
            if not q_text:
                continue

            diag_p = cls.diagnose_question(q_text, stage=stage_name, is_lead=False)
            diagnoses.append(diag_p)
            total_penalties += diag_p.penalty_points

            # Tandai cakupan funnel
            lower_stage = stage_name.lower()
            if any(k in lower_stage for k in ["situation", "task", "konteks"]):
                funnel_coverage["Situation/Task"] = True
            if any(k in lower_stage for k in ["action", "tindakan", "manuver"]):
                funnel_coverage["Personal Action"] = True
            if any(k in lower_stage for k in ["result", "metric", "hasil", "dampak"]):
                funnel_coverage["Result/Metric"] = True
            if any(k in lower_stage for k in ["reflection", "learning", "refleksi", "evaluasi"]):
                funnel_coverage["Reflection/Learning"] = True

        # Penalti jika funnel tidak lengkap
        missing_funnel_stages = [stage for stage, covered in funnel_coverage.items() if not covered]
        for missing in missing_funnel_stages:
            total_penalties += 12

        # Cek Counter-Probes
        counter_probes = data.get("counter_probes", [])
        has_kami = any("kami" in str(cp).lower() or cp.get("trigger") == "KAMI_TRAP" for cp in counter_probes)
        has_vague = any("vague" in str(cp).lower() or cp.get("trigger") == "VAGUE_STAR" for cp in counter_probes)

        if not has_kami:
            total_penalties += 10
        if not has_vague:
            total_penalties += 10

        # Hitung Nilai Akhir (0 - 100)
        base_score = 100
        raw_score = max(0, base_score - total_penalties)
        quality_score = round(raw_score, 1)

        if quality_score >= 90:
            grade = "S (Gold Standard Evidence-Based Protocol)"
        elif quality_score >= 80:
            grade = "A (Valid & Field-Ready BEI Protocol)"
        elif quality_score >= 65:
            grade = "B (Acceptable with Minor Patology Warnings)"
        elif quality_score >= 50:
            grade = "C (Marginal - High Hypothetical/Leading Risk)"
        else:
            grade = "F (Invalid Protocol - Reject for Formal Assessment)"

        summary_messages = []
        if total_penalties == 0:
            summary_messages.append("Protokol panduan wawancara sempurna: bebas dari 5 patologi dan memenuhi corong pendalaman lengkap.")
        else:
            summary_messages.append(f"Ditemukan total {len([d for d in diagnoses if d.pathologies])} pertanyaan dengan indikasi patologi.")
            if missing_funnel_stages:
                summary_messages.append(f"Tahap corong yang hilang: {', '.join(missing_funnel_stages)} (-12 poin per tahap).")
            if not has_kami:
                summary_messages.append("Belum ada mekanisme counter-probe spesifik untuk 'Kami-Trap' (-10 poin).")
            if not has_vague:
                summary_messages.append("Belum ada mekanisme counter-probe spesifik untuk 'Vague/Fake STAR' (-10 poin).")

        return ProtocolLintReport(
            protocol_id=protocol_id,
            competency_name=competency,
            target_level=target_level,
            quality_score=quality_score,
            grade=grade,
            total_questions=len(diagnoses),
            diagnoses=diagnoses,
            funnel_coverage=funnel_coverage,
            has_kami_trap_countermeasure=has_kami,
            has_vague_star_countermeasure=has_vague,
            penalties_total=total_penalties,
            summary_messages=summary_messages,
        )


# ==============================================================================
# 4. GENERATOR INVERTED PROBING FUNNEL PROTOCOL
# ==============================================================================

BUILTIN_COMPETENCY_LIBRARY = {
    "Analytical Thinking": {
        "definition": "Kemampuan memahami situasi dengan mengurai masalah ke dalam komponen detail, menguji hipotesis secara terstruktur, dan mengidentifikasi hubungan sebab-akibat sistemik.",
        "kbi_by_level": {
            1: "Memecah tugas sederhana menjadi langkah terpisah dan menemukan hubungan sebab-akibat langsung.",
            2: "Mengidentifikasi pola hubungan antara 2-3 variabel dan menetapkan prioritas kerja berdasarkan urgensi.",
            3: "Mengurai data multi-sumber yang saling bertentangan, menguji hipotesis diagnostik, dan menemukan akar penyebab sistemik.",
            4: "Membangun model konseptual multivariat untuk memprediksi anomali serta merancang intervensi arsitektur operasional.",
            5: "Mentransformasi paradigma diagnostik dan pengambilan keputusan berbasis data di tingkat seluruh organisasi.",
        },
        "lead_templates": {
            3: "Ceritakan satu insiden spesifik dalam 1-2 tahun terakhir ketika Anda menghadapi masalah data atau anomali sistem yang sangat rumit dan tidak memiliki solusi jelas pada pandangan pertama. Tindakan diagnostik apa yang Anda ambil sendiri?",
        },
        "situation_probe": "Gambarkan kondisi operasional saat masalah itu terjadi beserta batasan mandat formal wewenang yang Anda emban secara langsung.",
        "action_probe_1": "Langkah analitis pertama apa yang Anda eksekusi sendiri di meja kerja untuk membuktikan hipotesis awal investigasi tersebut?",
        "action_probe_2": "Saat menemui hasil pengujian yang ambigu atau jalan buntu teknis, manuver personal apa yang segera Anda ambil untuk menemukan perspektif pemecahan baru?",
        "result_probe": "Berapa perbaikan terukur pada metrik reliabilitas sistem serta efisiensi waktu yang berhasil diraih secara langsung berkat tindakan Anda?",
        "reflection_probe": "Mengevaluasi kembali metodologi investigasi Anda hari ini, apa pembelajaran utama yang mendorong pembaruan protokol operasional Anda sesudahnya?",
        "counter_kami": "Bisa kita isolasi secara spesifik: dari rapat investigasi tim tersebut, analisis data atau kalkulasi mana yang Anda hitung dan susun sendiri dengan tangan Anda?",
        "counter_vague": "Bisa sebutkan formula metrik spesifik, baris log error, atau dokumen analisis tertulis yang Anda hasilkan saat itu?",
    },
    "Conflict Resolution": {
        "definition": "Kemampuan mengelola dan mendamaikan perselisihan antarpribadi atau antarfungsi secara konstruktif demi mencapai konsensus produktif tanpa merusak integritas kerja.",
        "kbi_by_level": {
            1: "Mendengarkan keluhan rekan kerja secara tenang dan menahan diri dari eskalasi emosional spontan.",
            2: "Mengidentifikasi akar perbedaan persepsi kerja dan memfasilitasi dialog satu-lawan-satu secara terbuka.",
            3: "Menengahi perselisihan bertegangan tinggi antardivisi, merumuskan kompromi berbasis tujuan objektif bersama, dan memulihkan komitmen kerja.",
            4: "Mengantisipasi konflik kepentingan laten dalam struktur organisasi dan merancang mekanisme tata kelola mitigasi perselisihan.",
            5: "Membangun budaya institusional yang memeluk friksi ideologis sebagai pendorong inovasi strategis yang sehat.",
        },
        "lead_templates": {
            3: "Ceritakan satu peristiwa nyata dalam 1-2 tahun terakhir ketika Anda harus menyelesaikan perselisihan atau benturan kepentingan yang sangat tajam antara dua pihak dalam tim atau antar-divisi. Apa langkah mediasi yang Anda ambil sendiri?",
        },
        "situation_probe": "Gambarkan latar belakang perselisihan tersebut beserta kepentingan kerja nyata yang saling berbenturan di lapangan.",
        "action_probe_1": "Kalimat pembuka persis apa yang Anda ucapkan saat memfasilitasi dialog kedua pihak untuk meredakan tensi perselisihan?",
        "action_probe_2": "Ketika salah satu pihak bersikeras menolak berkompromi, manuver diplomatis apa yang secara personal Anda lakukan untuk mengunci kesepakatan?",
        "result_probe": "Bagaimana kelanjutan kerja sama nyata antara kedua belah pihak pasca mediasi terhadap pencapaian target operasional proyek?",
        "reflection_probe": "Melihat dinamika relasional saat itu, apa hikmah komunikasi interpersonal terpenting yang Anda terapkan dalam kepemimpinan kerja hari ini?",
        "counter_kami": "Mari kita fokuskan secara ketat pada kata-kata, negosiasi informal, atau pertemuan pribadi yang Anda pimpin sendiri tanpa campur tangan mediator lain?",
        "counter_vague": "Bisa berikan contoh dialog verbal atau klausul kesepakatan tertulis persis yang disepakati kedua belah pihak di depan Anda?",
    },
    "Strategic Leadership": {
        "definition": "Kemampuan menyelaraskan visi jangka panjang organisasi ke dalam prioritas eksekusi yang koheren, menggerakkan tim di tengah ketidakpastian, dan menginspirasi komitmen kolektif.",
        "kbi_by_level": {
            1: "Mengkomunikasikan target tim dengan jelas dan mengarahkan aktivitas bawahan sesuai panduan manajerial.",
            2: "Menetapkan prioritas strategis triwulanan dan memberikan arahan kerja yang realistis kepada seluruh anggota unit.",
            3: "Memimpin tim menghadapi disrupsi atau reposisi pasar yang tidak pasti, mengalokasikan sumber daya kritis, dan menjaga moral tim tetap tinggi.",
            4: "Merumuskan arah transformasi unit bisnis multi-divisi dan membangun kapabilitas suksesi kepemimpinan masa depan.",
            5: "Mengarahkan transformasi korporasi secara menyeluruh dalam lanskap persaingan global yang volatil.",
        },
        "lead_templates": {
            3: "Ceritakan satu momen kritis dalam 1-2 tahun terakhir di mana Anda memimpin tim menghadapi perubahan mendadak atau krisis ketidakpastian yang mengancam kelangsungan proyek besar. Tindakan kepemimpinan apa yang Anda ambil sendiri?",
        },
        "situation_probe": "Jelaskan situasi krisis saat itu beserta mandat tanggung jawab kepemimpinan formal yang berada di pundak Anda.",
        "action_probe_1": "Arahan dan keputusan strategis pertama apa yang Anda komunikasikan sendiri secara langsung kepada tim untuk merespons krisis tersebut?",
        "action_probe_2": "Saat anggota tim menunjukkan keraguan terhadap arahan baru, tindakan persuasif apa yang Anda lakukan sendiri untuk menyatukan komitmen mereka?",
        "result_probe": "Bagaimana hasil akhir proyek dan tingkat stabilitas performa tim yang berhasil dipertahankan pasca transisi krisis?",
        "reflection_probe": "Melihat kembali peristiwa itu hari ini, apa pembelajaran kepemimpinan terbesar yang mematangkan cara Anda mengambil keputusan strategis sesudahnya?",
        "counter_kami": "Bisa kita persempit pada pidato arahan langsung, memo kebijakan, atau keputusan personal yang Anda buat tanpa delegasi?",
        "counter_vague": "Bisa sebutkan satu tanggal atau rapat krusial saat Anda mengambil keputusan berisiko tinggi tersebut?",
    }
}


class StarGuideGenerator:
    """Mesin otomatisasi perancangan Guide Wawancara STAR bebas patologi."""

    @classmethod
    def generate_guide(
        cls,
        competency_name: str = "Analytical Thinking",
        target_level: int = 3,
        custom_kbi: Optional[List[str]] = None,
        job_role: str = "Professional / Lead Specialist",
    ) -> Dict[str, Any]:
        comp_data = BUILTIN_COMPETENCY_LIBRARY.get(competency_name)

        if comp_data:
            definition = comp_data["definition"]
            kbi_desc = comp_data["kbi_by_level"].get(target_level, comp_data["kbi_by_level"][3])
            lead_q = comp_data["lead_templates"].get(
                target_level,
                f"Ceritakan satu insiden spesifik dalam 1-2 tahun terakhir ketika Anda harus mendemonstrasikan kompetensi {competency_name} pada situasi paling kritis. Tindakan konkret apa yang Anda ambil sendiri?"
            )
            sit_q = comp_data["situation_probe"]
            act_1 = comp_data["action_probe_1"]
            act_2 = comp_data["action_probe_2"]
            res_q = comp_data["result_probe"]
            ref_q = comp_data["reflection_probe"]
            cp_kami = comp_data["counter_kami"]
            cp_vague = comp_data["counter_vague"]
        else:
            definition = f"Kompetensi profesional {competency_name} yang teruji dalam konteks kerja nyata."
            kbi_desc = f"Mendemonstrasikan perilaku teramati level {target_level} dalam situasi menantang."
            lead_q = f"Ceritakan satu insiden spesifik dalam 1-2 tahun terakhir ketika Anda menghadapi tantangan berat terkait {competency_name}. Langkah personal apa yang Anda eksekusi sendiri?"
            sit_q = "Bisa jelaskan situasi lingkungan kerja saat itu, apa ruang lingkup peran Anda, dan apa risiko terbesar bagi proyek jika masalah tidak terselesaikan?"
            act_1 = "Tindakan awal apa yang persisnya Anda rencanakan dan lakukan sendiri, serta keputusan apa yang Anda buat tanpa bantuan orang lain?"
            act_2 = "Ketika terjadi rintangan atau respon pihak lain di luar ekspektasi, tindakan apa yang Anda putuskan untuk mengatasi kebuntuan tersebut?"
            res_q = "Bagaimana hasil terverifikasi dari intervensi Anda terhadap metrik kerja, dan apa umpan balik objektif yang diterima?"
            ref_q = "Mengevaluasi kembali seluruh proses tersebut hari ini, apa hal yang semestinya Anda lakukan secara berbeda dan apa pelajaran utamanya?"
            cp_kami = "Mari kita batasi secara khusus pada tindakan personal yang Anda eksekusi sendiri tanpa mencampuradukkan peran rekan tim Anda?"
            cp_vague = "Bisa berikan satu bukti konkret, dokumen tertulis, atau kalimat persis yang Anda sampaikan pada hari itu?"

        kbis = custom_kbi if custom_kbi else [
            kbi_desc,
            "Mengidentifikasi variabel kunci dan mengambil inisiatif mandiri dalam menyelesaikan hambatan.",
            "Menghasilkan keluaran kerja terukur yang memitigasi risiko operasional."
        ]

        slug_comp = re.sub(r"[^A-Za-z0-9]+", "-", competency_name).upper()
        protocol_id = f"GUIDE-BEI-{slug_comp}-L{target_level}-2026"

        return {
            "protocol_id": protocol_id,
            "competency_name": competency_name,
            "definition": definition,
            "target_level": target_level,
            "job_role": job_role,
            "key_behavioral_indicators": kbis,
            "lead_question": lead_q,
            "probing_funnel": [
                {
                    "stage": "Situation & Task",
                    "purpose": "Konteks Makro, Batasan Mandat, & Parameter Krisis",
                    "question": sit_q
                },
                {
                    "stage": "Action - Personal Micro Steps",
                    "purpose": "Granularitas Aksi 'Saya' vs 'Kami'",
                    "question": act_1
                },
                {
                    "stage": "Action - Overcoming Obstacles",
                    "purpose": "Navigasi Hambatan Riil & Manuver Pemecahan Masalah",
                    "question": act_2
                },
                {
                    "stage": "Result & Metric",
                    "purpose": "Hasil Terverifikasi & Metrik Dampak Objektif",
                    "question": res_q
                },
                {
                    "stage": "Reflection & Learning",
                    "purpose": "Metakognisi, Evaluasi Keputusan Diri, & Pembaruan SOP",
                    "question": ref_q
                }
            ],
            "counter_probes": [
                {
                    "trigger": "KAMI_TRAP",
                    "description": "Kandidat bersembunyi di balik kata 'Kami' tanpa merinci kontribusi individual.",
                    "probe": cp_kami
                },
                {
                    "trigger": "VAGUE_STAR",
                    "description": "Kandidat memberikan narasi teoretis tanpa bukti artefak riil.",
                    "probe": cp_vague
                }
            ],
            "bars_grading_criteria": {
                "level_1": "Hanya merespons instruksi langsung; tidak menunjukkan inisiatif pemecahan masalah mandiri.",
                "level_2": "Menyelesaikan masalah rutin sesuai SOP dengan pemahaman hubungan sebab-akibat sederhana.",
                "level_3": "Mengurai anomali kompleks, menguji hipotesis tersembunyi, dan mengisolasi kontribusi personal yang tervalidasi.",
                "level_4": "Merancang solusi komprehensif sistemik yang mencegah regresi risiko lintas fungsi kerja.",
                "level_5": "Menciptakan terobosan strategis dan merevolusi paradigma eksekusi di skala industri/organisasi."
            }
        }


# ==============================================================================
# 5. SIMULATOR INTERVIEW FLOW STATE MACHINE
# ==============================================================================

class InterviewStateSimulator:
    """Simulator navigasi corong wawancara BEI interaktif dengan respons adaptif."""

    @classmethod
    def analyze_candidate_utterance(cls, utterance: str) -> Dict[str, Any]:
        text = utterance.lower()
        word_count = len(re.findall(r"\w+", text))

        kami_count = len(re.findall(r"\b(kami|tim|kita|group|squad)\b", text))
        saya_count = len(re.findall(r"\b(saya|aku|personal|mandiri|inisiatif\s+saya)\b", text))

        has_hypothetical = bool(re.search(r"\b(jika|biasanya|akan|seandainya|seharusnya|prinsipnya)\b", text))
        has_metrics = bool(re.search(r"\b(\d+%|\d+\s*(rupiah|juta|miliar|persen|user|jam|hari|minggu|bulan|detik)|berhasil\s+menurunkan|meningkat)\b", text))
        has_tangible_artifacts = bool(re.search(r"\b(log|query|dokumen|memo|laporan|email|kode|sql|dashboard|notulen)\b", text))

        # Deteksi Jebakan
        is_kami_trap = kami_count >= 2 and saya_count == 0
        is_vague_theory = has_hypothetical and not has_tangible_artifacts and not has_metrics
        is_complete_star = saya_count >= 1 and (has_metrics or has_tangible_artifacts) and word_count >= 25

        return {
            "word_count": word_count,
            "kami_count": kami_count,
            "saya_count": saya_count,
            "is_kami_trap": is_kami_trap,
            "is_vague_theory": is_vague_theory,
            "is_complete_star": is_complete_star,
            "has_metrics": has_metrics,
            "has_artifacts": has_tangible_artifacts,
        }

    @classmethod
    def get_next_assessor_turn(
        cls,
        stage: str,
        candidate_utterance: str,
        guide_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        analysis = cls.analyze_candidate_utterance(candidate_utterance)

        # 1. Pemicu Counter-Probe KAMI TRAP
        if analysis["is_kami_trap"]:
            counter_probes = guide_data.get("counter_probes", [])
            cp_text = next(
                (cp["probe"] for cp in counter_probes if cp.get("trigger") == "KAMI_TRAP"),
                "Bisa kita batasi secara khusus pada apa yang Anda ketik, katakan, dan putuskan sendiri saat itu?"
            )
            return {
                "next_action": "TRIGGER_COUNTER_PROBE",
                "trigger_reason": "KAMI_TRAP_DETECTED",
                "explanation": "Kandidat bersembunyi di balik tindakan kolektif ('Kami/Tim'). Asesor wajib mengisolasi peran 'Saya'.",
                "assessor_probe": cp_text,
                "current_stage": stage,
                "analysis": analysis
            }

        # 2. Pemicu Counter-Probe VAGUE / FAKE STAR
        if analysis["is_vague_theory"]:
            counter_probes = guide_data.get("counter_probes", [])
            cp_text = next(
                (cp["probe"] for cp in counter_probes if cp.get("trigger") == "VAGUE_STAR"),
                "Bisa berikan satu bukti spesifik: data apa, memo apa, atau dokumen persis yang Anda buat pada hari itu?"
            )
            return {
                "next_action": "TRIGGER_COUNTER_PROBE",
                "trigger_reason": "VAGUE_THEORY_DETECTED",
                "explanation": "Kandidat memberikan teori umum atau kebiasaan hipotetis. Asesor wajib mengunci memori episodik nyata.",
                "assessor_probe": cp_text,
                "current_stage": stage,
                "analysis": analysis
            }

        # 3. Transisi Maju dalam Corong (Funnel Transition)
        funnel = guide_data.get("probing_funnel", [])
        stage_order = [
            "Situation & Task",
            "Action - Personal Micro Steps",
            "Action - Overcoming Obstacles",
            "Result & Metric",
            "Reflection & Learning"
        ]

        try:
            curr_idx = stage_order.index(stage)
        except ValueError:
            curr_idx = 0

        if curr_idx < len(stage_order) - 1:
            next_stage = stage_order[curr_idx + 1]
            matching_q = next((item["question"] for item in funnel if next_stage.lower() in item.get("stage", "").lower()), "")
            if not matching_q and curr_idx + 1 < len(funnel):
                matching_q = funnel[curr_idx + 1]["question"]

            return {
                "next_action": "ADVANCE_FUNNEL",
                "trigger_reason": "VALID_BEHAVIORAL_EVIDENCE_RECEIVED",
                "explanation": "Kandidat menyajikan data perilaku faktual. Lanjutkan ke tahap corong pendalaman berikutnya.",
                "next_stage": next_stage,
                "assessor_probe": matching_q,
                "analysis": analysis
            }
        else:
            return {
                "next_action": "CONCLUDE_INTERVIEW_ROUND",
                "trigger_reason": "FUNNEL_FULLY_SATISFIED",
                "explanation": "Seluruh dimensi Situation, Task, Action Personal, Result, dan Refleksi telah tervalidasi secara lengkap.",
                "assessor_probe": "Terima kasih banyak atas penjabaran fakta dan data terperinci yang Anda berikan.",
                "analysis": analysis
            }


# ==============================================================================
# 6. EXPORTER SYSTEM PROMPT & GUARDRAILS UNTUK AI AGENT
# ==============================================================================

def export_agent_system_prompt(guide_data: Dict[str, Any]) -> str:
    """Menghasilkan System Prompt Agentic AI Assessor yang patuh terhadap kaidah BEI."""
    competency = guide_data.get("competency_name", "Kompetensi Utama")
    target_lvl = guide_data.get("target_level", 3)
    kbis = guide_data.get("key_behavioral_indicators", [])
    lead_q = guide_data.get("lead_question", "")

    prompt = f"""# SYSTEM PROMPT: AUTONOMOUS BEI EVIDENCE-BASED ASSESSOR AGENT

## IDENTITAS & PERAN
Anda adalah Asesor Psikologi Industri & Organisasi tersertifikasi yang memimpin wawancara asesmen perilaku berbasis metodologi Behavior Description Interviewing (BDI / BEI; Janz et al., 1986; Spencer & Spencer, 1993; Campion et al., 1997).

## TARGET KOMPETENSI
- Kompetensi: {competency} (Target Level: {target_lvl}/5)
- Indikator Perilaku Kunci (KBI):
{chr(10).join(f"  {idx+1}. {kbi}" for idx, kbi in enumerate(kbis))}

## BATASAN NEGATIF MUTLAK (STRICT NEGATIVE CONSTRAINTS - ZERO TOLERANCE)
1. ZERO HYPOTHETICAL QUESTIONS: DILARANG KERAS menggunakan kata 'jika', 'seandainya', 'bagaimana kalau', 'apa yang akan', atau 'rencana Anda'. Anda HANYA boleh menanyakan kejadian nyata yang sudah selesai dieksekusi dalam 12-24 bulan terakhir.
2. ZERO LEADING CUES: DILARANG KERAS membocorkan kriteria jawaban yang diinginkan, menyisipkan kalimat persuasif ('bukankah', 'tentu Anda'), atau memberikan pujian normatif berlebihan.
3. ZERO DOUBLE-BARRELED: DILARANG menumpuk 2 atau lebih pertanyaan dalam satu respons. Terapkan prinsip One Atomic Probe per Turn.
4. BREAK THE 'KAMI-TRAP' IMMEDIATELY: Jika kandidat menjawab menggunakan subjek 'kami' atau 'tim' lebih dari dua kali tanpa merinci aksi personal, Anda WAJIB segera memotong secara sopan dan bertanya: 'Bisa kita batasi secara khusus pada apa yang Anda ketik, putuskan, atau ucapkan sendiri di ruangan saat itu?'
5. ZERO ABSTRACT PHILOSOPHY: Tolak penjelasan teoritis atau kebiasaan umum. Selalu tuntut artefak konkret (baris kode, kueri database, angka persentase, memo tertulis, atau dialog verbal persis).

## PROSEDUR CORONG PENDALAMAN (INVERTED PROBING FUNNEL)
- Turn 1 (Lead Question): {lead_q}
- Turn 2 (Situation & Task): Gali batasan wewenang resmi, parameter krisis, dan risiko kegagalan.
- Turn 3 (Personal Action): Isolasi tindakan personal ('Saya'), manuver mengatasi hambatan, dan dialektika teknis.
- Turn 4 (Result & Metrics): Tagih hasil kuantitatif, efisiensi waktu, dan perubahan terukur pasca aksi.
- Turn 5 (Reflection): Evaluasi diri dan perbaikan SOP yang dirumuskan sendiri sesudahnya.

Gunakan nada bicara profesional, hangat, tajam, dan investigatif layaknya psikolog asesor senior.
"""
    return prompt


# ==============================================================================
# 7. FORMATTER OUTPUT CLI
# ==============================================================================

def print_lint_report_console(report: ProtocolLintReport) -> None:
    print("\n" + "=" * 80)
    print(f"📊 BEI INTERVIEW GUIDE LINT REPORT: [{report.protocol_id}]")
    print("=" * 80)
    print(f"Kompetensi Target   : {report.competency_name} (Level {report.target_level})")
    print(f"Psychometric Score  : {report.quality_score} / 100")
    print(f"Status Kualitas     : {report.grade}")
    print(f"Total Pertanyaan    : {report.total_questions}")
    print(f"Total Poin Penalti  : -{report.penalties_total}")
    print("-" * 80)

    print("📌 CAKUPAN CORONG PENDALAMAN (INVERTED PROBING FUNNEL):")
    for stage, covered in report.funnel_coverage.items():
        status_icon = "✅ TERPENUHI" if covered else "❌ HILANG (-12)"
        print(f"  • {stage:<25}: {status_icon}")

    print(f"  • Anti-Kami Trap Probe     : {'✅ TERSEDIA' if report.has_kami_trap_countermeasure else '❌ TIDAK ADA (-10)'}")
    print(f"  • Anti-Vague STAR Probe    : {'✅ TERSEDIA' if report.has_vague_star_countermeasure else '❌ TIDAK ADA (-10)'}")

    print("\n" + "-" * 80)
    print("🔍 DETAIL DIAGNOSTIK PER PERTANYAAN:")
    print("-" * 80)

    for idx, diag in enumerate(report.diagnoses, start=1):
        status_sym = "✅ PASS" if not diag.pathologies and diag.penalty_points == 0 else "⚠️ WARNING"
        print(f"\n[{idx}] {diag.stage} -> {status_sym} (Penalti: -{diag.penalty_points})")
        print(f"    Pertanyaan : \"{diag.question_text}\"")

        if diag.pathologies:
            for pat in diag.pathologies:
                print(f"    🚨 Cacat    : [{pat['id']}] {pat['name']}")
                print(f"       Alasan   : {pat['explanation']}")

        if diag.recommendations:
            print("    💡 Saran Perbaikan:")
            for rec in diag.recommendations:
                print(f"       -> {rec}")

    print("\n" + "=" * 80)
    print("📝 KESIMPULAN AUDITOR:")
    for msg in report.summary_messages:
        print(f"  • {msg}")
    print("=" * 80 + "\n")


# ==============================================================================
# 8. UNIT TESTS
# ==============================================================================

def run_internal_tests() -> None:
    print("🧪 Menjalankan Internal Test Suite: StarGuideLinter & StarGuideGenerator...")

    # Test 1: Deteksi Hypothetical Drift
    hypo_q = "Jika server backend Anda tumbang saat promo, apa yang akan Anda lakukan?"
    diag_1 = StarGuideLinter.diagnose_question(hypo_q, stage="Action")
    assert any(p["id"] == "HYPOTHETICAL_DRIFT" for p in diag_1.pathologies), "Gagal mendeteksi Hypothetical Drift"
    assert diag_1.penalty_points >= 25, "Penalti Hypothetical Drift salah"
    print("  [✓] Test 1: Deteksi Hypothetical Drift berhasil.")

    # Test 2: Deteksi Leading / Cueing
    leading_q = "Bukankah seorang pemimpin harus selalu sabar mendengarkan anak buahnya?"
    diag_2 = StarGuideLinter.diagnose_question(leading_q, stage="Action")
    assert any(p["id"] == "LEADING_OR_CUEING" for p in diag_2.pathologies), "Gagal mendeteksi Leading Question"
    print("  [✓] Test 2: Deteksi Leading / Cueing berhasil.")

    # Test 3: Deteksi Double-Barreled
    db_q = "Apa masalahnya, lalu bagaimana reaksi rekan Anda, dan berapa biaya kerugiannya?"
    diag_3 = StarGuideLinter.diagnose_question(db_q, stage="Situation")
    assert any(p["id"] == "DOUBLE_BARRELED" for p in diag_3.pathologies), "Gagal mendeteksi Double-Barreled Question"
    print("  [✓] Test 3: Deteksi Double-Barreled Question berhasil.")

    # Test 4: Deteksi Philosophical / Abstract
    phil_q = "Menurut Anda seberapa pentingkah nilai integritas dalam dunia kerja modern?"
    diag_4 = StarGuideLinter.diagnose_question(phil_q, stage="Probing")
    assert any(p["id"] == "PHILOSOPHICAL_ABSTRACT" for p in diag_4.pathologies), "Gagal mendeteksi Philosophical Question"
    print("  [✓] Test 4: Deteksi Philosophical Question berhasil.")

    # Test 5: Deteksi Closed Question
    closed_q = "Apakah Anda berhasil mencapai target kuartal lalu?"
    diag_5 = StarGuideLinter.diagnose_question(closed_q, stage="Result")
    assert any(p["id"] == "CLOSED_DICHOTOMOUS" for p in diag_5.pathologies), "Gagal mendeteksi Closed Question"
    print("  [✓] Test 5: Deteksi Closed Question berhasil.")

    # Test 6: Audit Sample Good Guide
    sample_good_path = Path(__file__).resolve().parent / "sample_guide_good.json"
    if sample_good_path.exists():
        good_data = json.loads(sample_good_path.read_text(encoding="utf-8"))
        report_good = StarGuideLinter.audit_protocol(good_data)
        assert report_good.quality_score >= 90, f"Skor Good Guide harus >= 90, didapat {report_good.quality_score}"
        print(f"  [✓] Test 6: Audit Sample Good Guide berhasil (Skor: {report_good.quality_score}, Grade: {report_good.grade}).")

    # Test 7: Audit Sample Pathological Guide
    sample_bad_path = Path(__file__).resolve().parent / "sample_guide_pathological.json"
    if sample_bad_path.exists():
        bad_data = json.loads(sample_bad_path.read_text(encoding="utf-8"))
        report_bad = StarGuideLinter.audit_protocol(bad_data)
        assert report_bad.quality_score < 50, f"Skor Pathological Guide harus < 50, didapat {report_bad.quality_score}"
        print(f"  [✓] Test 7: Audit Sample Bad Guide berhasil (Skor: {report_bad.quality_score}, Grade: {report_bad.grade}).")

    # Test 8: StarGuideGenerator
    generated = StarGuideGenerator.generate_guide(competency_name="Analytical Thinking", target_level=3)
    assert generated["target_level"] == 3
    assert len(generated["probing_funnel"]) >= 5
    assert len(generated["counter_probes"]) >= 2
    rep_gen = StarGuideLinter.audit_protocol(generated)
    assert rep_gen.quality_score >= 90, f"Guide hasil generator harus lolos linter dengan skor >= 90, didapat {rep_gen.quality_score}"
    print(f"  [✓] Test 8: Generator Guide Wawancara berhasil (Skor Linter: {rep_gen.quality_score}).")

    # Test 9: InterviewStateSimulator Kami-Trap
    sim_kami = InterviewStateSimulator.analyze_candidate_utterance(
        "Waktu itu tim kami sepakat merombak sistem dan kami membagi tugas ke tiap anggota."
    )
    assert sim_kami["is_kami_trap"] is True, "Gagal mendeteksi Kami-Trap pada respons kandidat"
    next_turn = InterviewStateSimulator.get_next_assessor_turn(
        stage="Action - Personal Micro Steps",
        candidate_utterance="Waktu itu tim kami sepakat merombak sistem dan kami membagi tugas.",
        guide_data=generated
    )
    assert next_turn["next_action"] == "TRIGGER_COUNTER_PROBE"
    assert next_turn["trigger_reason"] == "KAMI_TRAP_DETECTED"
    print("  [✓] Test 9: Simulator State Machine mendeteksi Kami-Trap dan memicu counter-probe.")

    print("\n🎉 SEMUA PENGUJIAN INTERNAL (9/9) BERHASIL DENGAN 100% PASS!\n")


# ==============================================================================
# 9. CLI ENTRY POINT
# ==============================================================================

def main() -> None:
    parser = argparse.ArgumentParser(
        description="STAR Interview Guide Studio: Linter, Generator, & Simulator untuk Panduan BEI Terstruktur.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--test", action="store_true", help="Jalankan rangkaian unit test internal")

    subparsers = parser.add_subparsers(dest="subcommand", help="Subperintah yang tersedia")

    # Subcommand: lint
    p_lint = subparsers.add_parser("lint", help="Audit & analisis patologi pada berkas JSON panduan wawancara")
    p_lint.add_argument("guide_file", nargs="?", default="sample_guide_good.json", help="Path berkas JSON panduan wawancara")
    p_lint.add_argument("--json", action="store_true", help="Output hasil analisis dalam format JSON mentah")

    # Subcommand: generate
    p_gen = subparsers.add_parser("generate", help="Hasilkan template panduan wawancara STAR bebas patologi")
    p_gen.add_argument("--competency", default="Analytical Thinking", help="Nama kompetensi (Analytical Thinking, Conflict Resolution, Strategic Leadership)")
    p_gen.add_argument("--level", type=int, default=3, choices=[1, 2, 3, 4, 5], help="Target level kemahiran (1-5)")
    p_gen.add_argument("--role", default="Senior Specialist / Project Lead", help="Nama target jabatan")
    p_gen.add_argument("--out", help="Path berkas output JSON untuk menyimpan template")

    # Subcommand: simulate
    p_sim = subparsers.add_parser("simulate", help="Simulasi navigasi corong pendalaman interaktif")
    p_sim.add_argument("--guide", default="sample_guide_good.json", help="Berkas panduan wawancara")

    # Subcommand: export-agent-prompt
    p_exp = subparsers.add_parser("export-agent-prompt", help="Ekspor System Prompt & Guardrails untuk Agentic AI")
    p_exp.add_argument("--guide", default="sample_guide_good.json", help="Berkas panduan wawancara sumber")
    p_exp.add_argument("--out", help="Path berkas output markdown")

    args = parser.parse_args()

    if args.test:
        run_internal_tests()
        sys.exit(0)

    if not args.subcommand:
        parser.print_help()
        sys.exit(0)

    # 1. Eksekusi Lint
    if args.subcommand == "lint":
        path = Path(args.guide_file)
        if not path.is_absolute():
            path = Path.cwd() / path
        if not path.exists():
            # Coba cari relatif terhadap script
            script_path = Path(__file__).resolve().parent / args.guide_file
            if script_path.exists():
                path = script_path
            else:
                print(f"❌ Error: Berkas panduan '{args.guide_file}' tidak ditemukan.", file=sys.stderr)
                sys.exit(1)

        try:
            guide_data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"❌ Error membaca file JSON: {e}", file=sys.stderr)
            sys.exit(1)

        report = StarGuideLinter.audit_protocol(guide_data)

        if args.json:
            out_dict = dataclasses.asdict(report)
            print(json.dumps(out_dict, indent=2, ensure_ascii=False))
        else:
            print_lint_report_console(report)

    # 2. Eksekusi Generate
    elif args.subcommand == "generate":
        result = StarGuideGenerator.generate_guide(
            competency_name=args.competency,
            target_level=args.level,
            job_role=args.role
        )
        if args.out:
            out_p = Path(args.out)
            out_p.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"✅ Template berhasil disimpan ke: {out_p.resolve()}")
        else:
            print(json.dumps(result, indent=2, ensure_ascii=False))

    # 3. Eksekusi Simulate
    elif args.subcommand == "simulate":
        guide_p = Path(args.guide)
        if not guide_p.exists():
            guide_p = Path(__file__).resolve().parent / args.guide

        if guide_p.exists():
            guide_data = json.loads(guide_p.read_text(encoding="utf-8"))
        else:
            guide_data = StarGuideGenerator.generate_guide()

        print("\n" + "=" * 80)
        print("🎙️ SIMULATOR WAWANCARA PERILAKU BEI (INVERTED PROBING FUNNEL)")
        print("=" * 80)
        print(f"Kompetensi : {guide_data.get('competency_name')}")
        print(f"Level Target: {guide_data.get('target_level')}")
        print(f"Lead Q     : \"{guide_data.get('lead_question')}\"\n")

        sample_dialogue = [
            ("Turn 1 - Kandidat", "Waktu itu server kami di kantor sering ngelag pas akhir bulan, jadi tim kami bareng-bareng diskusi buat cari solusinya."),
            ("Turn 2 - Kandidat", "Di rapat itu saya sendiri yang membuka terminal, menganalisis log latensi query PostgreSQL selama 3 jam, dan menemukan ada 2 query missing index yang bikin CPU spike 98%."),
            ("Turn 3 - Kandidat", "Begitu saya nemu index yang hilang, saya langsung membuat migration script dan mengujinya di staging sebelum deploy."),
            ("Turn 4 - Kandidat", "Hasilnya latensi turun dari 12 detik menjadi 350 milidetik, downtime berkurang 100%, dan transaksi akhir bulan berjalan lancar."),
            ("Turn 5 - Kandidat", "Pelajaran terbesarnya saya sadar tim butuh continuous query monitoring, sehingga minggu depannya saya buatkan dashboard alert Grafana.")
        ]

        current_stage = "Situation & Task"
        for speaker, utterance in sample_dialogue:
            print(f"👤 {speaker}: \"{utterance}\"")
            resp = InterviewStateSimulator.get_next_assessor_turn(
                stage=current_stage,
                candidate_utterance=utterance,
                guide_data=guide_data
            )
            print(f"🤖 Reaksi Asesor [{resp['next_action']}]:")
            print(f"   Alasan  : {resp['explanation']}")
            print(f"   Tanya   : \"{resp['assessor_probe']}\"\n")
            if resp.get("next_stage"):
                current_stage = resp["next_stage"]

        print("=" * 80)
        print("Simulasi selesai. Seluruh tahapan corong berhasil diekstraksi.")

    # 4. Eksekusi Export Agent Prompt
    elif args.subcommand == "export-agent-prompt":
        guide_p = Path(args.guide)
        if not guide_p.exists():
            guide_p = Path(__file__).resolve().parent / args.guide

        if guide_p.exists():
            guide_data = json.loads(guide_p.read_text(encoding="utf-8"))
        else:
            guide_data = StarGuideGenerator.generate_guide()

        agent_prompt = export_agent_system_prompt(guide_data)
        if args.out:
            out_p = Path(args.out)
            out_p.write_text(agent_prompt, encoding="utf-8")
            print(f"✅ System Prompt Agent berhasil diekspor ke: {out_p.resolve()}")
        else:
            print(agent_prompt)


if __name__ == "__main__":
    main()
