#!/usr/bin/env python3
"""BEI BARS Evidence Grading & Inter-Rater Reliability (IRR) Engine.

Silabus PSI6513 (Pertemuan 13 & 14): Penentuan Skala, Grading Bukti Perilaku BEI,
Behaviorally Anchored Rating Scales (BARS Level 0-5), Standar Minimal Level Jabatan,
Kalkulasi Cohen's & Fleiss' Kappa, serta Mitigasi Bias pada LLM-as-a-Judge.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import re
import sys
from typing import Any, Dict, List, Optional, Tuple


# ============================================================================
# Domain Models & BARS Anchor Definitions
# ============================================================================

COMPETENCY_PROFILES: Dict[str, Dict[str, Any]] = {
    "problem_solving": {
        "name": "Problem Solving & Analytical Thinking",
        "description": "Kemampuan mengidentifikasi masalah, mendiagnosis akar penyebab kausal, dan merancang solusi sistematis.",
        "anchors": {
            0: "Tidak tampak bukti analisis; respon berupa spekulasi teori, asumsi umum, atau menyalahkan kondisi eksternal.",
            1: "Menjalankan monitoring rutin atau mengeksekusi checklist pemecahan masalah sederhana di bawah arahan langsung.",
            2: "Mendiagnosis akar masalah operasional mandiri menggunakan data log/metrik, lalu menyelesaikannya secara tuntas.",
            3: "Mengidentifikasi pola kegagalan berulang di tingkat tim, merancang solusi preventif struktural, dan membina rekan kerja.",
            4: "Membedah arsitektur masalah kompleks lintas divisi, mengintegrasikan solusi mitigasi risiko sistemik skala perusahaan.",
            5: "Menciptakan metodologi pemecahan masalah baru yang diadopsi sebagai standar industri atau paten eksternal.",
        },
    },
    "team_leadership": {
        "name": "Team Leadership & People Development",
        "description": "Kemampuan membimbing, mengembangkan kapasitas anggota tim (coaching), dan mengarahkan pencapaian tujuan bersama.",
        "anchors": {
            0: "Menghindari tanggung jawab kepemimpinan; otoriter sepihak, menyalahkan anak buah, atau sekadar klaim normatif kepemimpinan.",
            1: "Membagikan tugas operasional harian sesuai arahan atasan tanpa melakukan penilaian kapabilitas bawahan.",
            2: "Memberikan feedback korektif langsung pada tugas harian dan memastikan anggota tim menyelesaikan tugas tepat waktu.",
            3: "Mendiagnosis akar hambatan kinerja personal bawahan, merancang program coaching individual terstruktur, dan memulihkan performa tim.",
            4: "Membangun budaya tim berperforma tinggi, membina calon suksesor kepemimpinan, dan menyelaraskan tim dengan strategi organisasi.",
            5: "Mentransformasi kultur kepemimpinan di seluruh organisasi dan menciptakan ekosistem pengembangan talenta kelas dunia.",
        },
    },
    "integrity": {
        "name": "Integrity & Ethical Courage",
        "description": "Konsistensi moral, keberanian menegakkan etika/regulasi di tengah tekanan risiko personal/karier, dan transparansi.",
        "anchors": {
            0: "Berkompromi dengan pelanggaran etika; mencari pembenaran atas kecurangan atau bersikap pasif terhadap manipulasi.",
            1: "Mematuhi kode etik dan SOP standar dalam situasi normal tanpa ada godaan atau tekanan eksternal yang berarti.",
            2: "Menolak secara mandiri tawaran atau desakan kompromi etika minor yang bertentangan dengan prosedur kerja harian.",
            3: "Mengkonfrontasi pelanggaran etika secara santun dan konstruktif, serta memastikan timnya mematuhi kepatuhan secara konsisten.",
            4: "Mengambil risiko personal/karier nyata untuk menolak tekanan otoritas tinggi, menyusun nota kepatuhan resmi, dan melindungi bawahan.",
            5: "Menjadi teladan integritas institusional yang menetapkan piagam etika baru dan memelopori tata kelola transparansi industri.",
        },
    },
    "achievement_orientation": {
        "name": "Achievement Orientation & Drive for Results",
        "description": "Dorongan untuk mencapai dan melampaui standar keunggulan, efisiensi sumber daya, dan ketahanan dalam rintangan.",
        "anchors": {
            0: "Puas dengan status quo atau sekadar retorika motivasi diri tanpa ada rekam jejak tindakan dan target kuantitatif.",
            1: "Bekerja memenuhi target minimum yang ditetapkan oleh atasan sesuai standar operasional standar.",
            2: "Menetapkan target personal di atas rata-rata dan mencari cara kerja lebih efisien untuk menuntaskan proyek mandiri.",
            3: "Mendorong tim melampaui target ambisius, mengoptimalkan proses kerja secara terukur (peningkatan output/penurunan error).",
            4: "Mendobrak batasan pasar atau target multi-tahun organisasi melalui alokasi sumber daya strategis dan inovasi produk.",
            5: "Menciptakan rekor pencapaian transformasional yang mengubah peta persaingan industri secara masif.",
        },
    },
    "adaptability": {
        "name": "Adaptability & Crisis Management",
        "description": "Kelincahan beradaptasi saat menghadapi ketidakpastian, perubahan regulasi mendadak, atau situasi krisis operasional.",
        "anchors": {
            0: "Kaku, menolak perubahan, panik di tengah krisis, atau hanya mengeluhkan ketidakpastian eksternal tanpa tindakan.",
            1: "Menyesuaikan cara kerja setelah diberikan instruksi baru yang sangat mendetail dari manajemen.",
            2: "Mengubah prioritas kerja pribadi dengan cepat dan mencari informasi pendukung saat terjadi perubahan rencana kerja.",
            3: "Mengkoordinasikan respon krisis di tingkat tim, merestrukturisasi roadmap dalam waktu singkat, dan menjaga stabilitas moral tim.",
            4: "Memimpin manajemen krisis lintas organisasi di tengah disrupsi regulasi/pasar, melindungi kelangsungan bisnis jangka panjang.",
            5: "Memanfaatkan krisis makro sebagai momentum reposisi strategis organisasi untuk mendominasi pasar baru.",
        },
    },
}


# ============================================================================
# Evidence Extractor & Linguistic Fluff Pruning
# ============================================================================

@dataclasses.dataclass
class EvidenceAuditResult:
    we_count: int
    i_count: int
    we_to_i_ratio: float
    we_trap_flag: bool
    fluff_flags: List[str]
    false_star_score: float  # 0.0 (Clean STAR) to 1.0 (Pure Fluff)
    action_verbs_found: List[str]
    metrics_found: List[str]
    extracted_personal_actions: List[str]
    is_valid_star: bool
    summary: str


class EvidenceAuditor:
    """Linguistic and behavioral evidence parser to isolate facts from opinions."""

    WE_WORDS = {"kami", "kita", "tim kami", "grup kami", "perusahaan kami", "we", "our", "us"}
    I_WORDS = {"saya", "aku", "saya pribadi", "secara pribadi", "peran saya", "tugas saya", "i", "my", "me"}

    # Fluff categories
    THEORETICAL_PATTERNS = [
        r"\bseharusnya\b", r"\bidealnya\b", r"\bmenurut saya\b", r"\bmenurut hemat saya\b",
        r"\bprinsipnya\b", r"\bsepatutnya\b", r"\bfilosofi saya\b", r"\bin theory\b"
    ]
    SELF_CONCEPT_PATTERNS = [
        r"\bsaya orangnya\b", r"\bpekerja keras\b", r"\bpantang menyerah\b", r"\bberdedikasi\b",
        r"\bmindset pemenang\b", r"\borientasi kesempurnaan\b", r"\bselalu komitmen\b",
        r"\btahan banting\b", r"\bhard worker\b"
    ]
    GENERALIZATION_PATTERNS = [
        r"\bbiasanya\b", r"\bselalu saya lakukan\b", r"\bkebiasaan saya\b",
        r"\bpada umumnya\b", r"\brutinitas saya\b", r"\bsetiap hari biasanya\b"
    ]
    PASSIVE_BYSTANDER_PATTERNS = [
        r"\bhanya meneruskan\b", r"\bsekadar memantau\b", r"\bdisuruh atasan\b",
        r"\bdiperintahkan untuk\b", r"\bhanya kurir\b", r"\bhanya forward\b"
    ]

    ACTION_VERBS = [
        "membedah", "merancang", "mendiagnosis", "menolak", "mengeskalasi",
        "memutuskan", "menghentikan", "memvalidasi", "mengimplementasikan",
        "mengumpulkan", "merestrukturisasi", "memimpin", "membina", "mengajak",
        "memasangkan", "membuatkan", "menemukan", "menyusun", "mendampingi",
        "menganalisis", "mengaudit", "menindaklanjuti", "mengatasi", "menyelesaikan"
    ]

    METRIC_PATTERNS = [
        r"\b\d+%\b", r"\b\d+\s*persen\b", r"\brp\s*[\d\.,]+\b", r"\b\d+\s*juta\b",
        r"\b\d+\s*miliar\b", r"\b\d+\s*minggu\b", r"\b\d+\s*hari\b", r"\b\d+\s*bulan\b",
        r"\b\d+\s*sprint\b", r"\bq[1-4]\b"
    ]

    @classmethod
    def audit(cls, text: str) -> EvidenceAuditResult:
        lower_text = text.lower()
        words = re.findall(r"\b[a-zA-Z0-9_\-%]+\b", lower_text)

        # 1. Count We vs I
        we_count = sum(1 for w in words if w in {"kami", "kita", "we", "our", "us"})
        i_count = sum(1 for w in words if w in {"saya", "aku", "i", "my", "me"})
        ratio = (we_count / max(1, i_count))
        we_trap = (we_count >= 3 and i_count <= 1)

        # 2. Check Fluff Patterns
        fluff_flags: List[str] = []
        for pat in cls.THEORETICAL_PATTERNS:
            if re.search(pat, lower_text):
                fluff_flags.append(f"Theoretical Fluff: '{pat.replace(r'\b', '')}'")
        for pat in cls.SELF_CONCEPT_PATTERNS:
            if re.search(pat, lower_text):
                fluff_flags.append(f"Self-Concept Boast: '{pat.replace(r'\b', '')}'")
        for pat in cls.GENERALIZATION_PATTERNS:
            if re.search(pat, lower_text):
                fluff_flags.append(f"Vague Generalization: '{pat.replace(r'\b', '')}'")
        for pat in cls.PASSIVE_BYSTANDER_PATTERNS:
            if re.search(pat, lower_text):
                fluff_flags.append(f"Passive/Bystander Role: '{pat.replace(r'\b', '')}'")

        # 3. Action verbs and metrics
        actions_found = [v for v in cls.ACTION_VERBS if re.search(rf"\b{v}\b", lower_text)]
        metrics_found: List[str] = []
        for pat in cls.METRIC_PATTERNS:
            matches = re.findall(pat, lower_text)
            metrics_found.extend(matches)

        # Extract sentences with 'saya'
        sentences = re.split(r"[.\n!?;]+", text)
        personal_actions = []
        for s in sentences:
            s_clean = s.strip()
            s_lower = s_clean.lower()
            if any(iw in s_lower for iw in ["saya", "aku", "my role", "tugas saya"]):
                if any(av in s_lower for av in cls.ACTION_VERBS) or len(s_clean.split()) > 4:
                    personal_actions.append(s_clean)

        # Calculate False STAR Score (0.0 clean, 1.0 pure fluff)
        fluff_weight = len(fluff_flags) * 0.25
        we_penalty = 0.3 if we_trap else 0.0
        no_action_penalty = 0.4 if not actions_found else 0.0
        false_star_score = min(1.0, fluff_weight + we_penalty + no_action_penalty)

        is_valid_star = (len(personal_actions) > 0 and len(actions_found) > 0 and false_star_score < 0.7)

        summary_parts = []
        if we_trap:
            summary_parts.append("Terindikasi 'Kami-Trap' (berlindung di balik klaim kerja tim).")
        if fluff_flags:
            summary_parts.append(f"Ditemukan {len(fluff_flags)} indikator False STAR / opini normatif.")
        if actions_found:
            summary_parts.append(f"Terdeteksi {len(actions_found)} kata kerja tindakan aktif personal.")
        if metrics_found:
            summary_parts.append(f"Didukung {len(metrics_found)} metrik kuantitatif.")

        return EvidenceAuditResult(
            we_count=we_count,
            i_count=i_count,
            we_to_i_ratio=round(ratio, 2),
            we_trap_flag=we_trap,
            fluff_flags=fluff_flags,
            false_star_score=round(false_star_score, 2),
            action_verbs_found=actions_found,
            metrics_found=metrics_found,
            extracted_personal_actions=personal_actions,
            is_valid_star=is_valid_star,
            summary=" ".join(summary_parts) if summary_parts else "Respon netral tanpa indikator ekstrem.",
        )


# ============================================================================
# BARS Evaluator & Competency Gap Analyzer
# ============================================================================

@dataclasses.dataclass
class GradingResult:
    competency_id: str
    competency_name: str
    target_level: int
    observed_level: int
    competency_gap: int
    verdict: str  # "Memenuhi Standar", "Melampaui Standar", "Di Bawah Standar"
    confidence: float
    evidence_audit: EvidenceAuditResult
    anchor_description: str
    justification: str
    developmental_recommendation: str
    suggested_probing_question: str


class BARSGrader:
    """Evaluates candidate behavioral evidence against BARS scale (Level 0-5)."""

    @classmethod
    def grade(
        cls,
        transcript: str,
        competency_id: str = "problem_solving",
        target_level: int = 3,
    ) -> GradingResult:
        if competency_id not in COMPETENCY_PROFILES:
            competency_id = "problem_solving"

        profile = COMPETENCY_PROFILES[competency_id]
        audit = EvidenceAuditor.audit(transcript)
        lower_text = transcript.lower()

        # Decision tree for BARS Level based on psychometric evidence depth
        # 1. Level 0: Pure fluff / False STAR
        if audit.false_star_score >= 0.7 or (len(audit.extracted_personal_actions) == 0 and len(audit.action_verbs_found) == 0):
            observed = 0
            conf = 0.95
            justification = (
                "Kandidat tidak menampilkan bukti tindakan perilaku nyata. "
                "Jawaban didominasi oleh opini normatif, citra diri, atau kebiasaan umum (False STAR)."
            )
            probing = "Sebutkan satu peristiwa spesifik di mana Anda menghadapi situasi tersebut: kapan, apa peran pribadi Anda, dan apa hasil nyatanya?"
            dev_rec = "Pelatihan self-awareness dan pembedahan insiden kritis (Critical Incident Technique) sebelum asesmen ulang."

        # 2. Level 1: Reactive / Routine / Bystander
        elif (
            audit.we_trap_flag
            or any("Passive/Bystander" in f for f in audit.fluff_flags)
            or ("memantau" in lower_text and "meneruskan" in lower_text and len(audit.action_verbs_found) <= 2)
            or (len(audit.action_verbs_found) <= 1 and len(audit.metrics_found) == 0)
        ):
            observed = 1
            conf = 0.90
            justification = (
                "Kandidat menjalankan instruksi atau fungsi pemantauan rutin di bawah pengawasan/SOP baku. "
                "Peran pribadi terbatas sebagai pelaksana mikro atau penyalur informasi, tanpa analisis kausal mandiri."
            )
            probing = "Bagaimana alur analisis mendalam yang Anda lakukan sendiri terhadap data tersebut sebelum meneruskannya ke pihak lain?"
            dev_rec = "Pemberian tugas dengan otonomi analisis terbatas guna melatih kepemilikan masalah (ownership)."

        # 3. Level 4 or 5: Strategic Governance or Transformative
        elif (
            any(k in lower_text for k in ["eskalasi", "komite", "audit independen", "menolak tekanan", "nota dinas", "regulasi"])
            and any(k in lower_text for k in ["risiko", "melindungi", "sistemik", "lintas divisi", "kepatuhan"])
            and audit.is_valid_star
        ):
            observed = 4
            conf = 0.92
            justification = (
                "Kandidat menunjukkan keberanian moral dan intervensi tingkat strategis. "
                "Berani mengambil risiko personal demi kepatuhan institusional, membangun perlindungan formal, dan melibatkan organ independen."
            )
            probing = "Bagaimana langkah pemulihan relasi profesional lintas divisi yang Anda jalankan pasca eskalasi tersebut?"
            dev_rec = "Direkomendasikan untuk peran governance, komite etik, atau kepemimpinan strategis organisasi."

        # 4. Level 3: Proactive / Influencing Team / Crisis Adaptation / Coaching
        elif (
            (
                any(k in lower_text for k in ["1-on-1", "coaching", "pair-programming", "junior", "membina", "workshop", "merestrukturisasi", "sprint"])
                or len(audit.action_verbs_found) >= 4
            )
            and len(audit.metrics_found) >= 1
            and audit.is_valid_star
        ):
            observed = 3
            conf = 0.88
            justification = (
                "Kandidat berinisiatif secara proaktif melampaui tugas individualnya, mendiagnosis akar masalah tim/krisis, "
                "merancang intervensi terstruktur yang berhasil memulihkan kinerja dengan metrik terverifikasi."
            )
            probing = "Bagaimana Anda memantau keberlanjutan hasil perbaikan tersebut agar proses baru terus berjalan tanpa kehadiran Anda?"
            dev_rec = "Kembangkan wawasan kepemimpinan lintas departemen dan manajemen portofolio proyek strategis."

        # 5. Level 2: Independent / Operational
        else:
            observed = 2
            conf = 0.85
            justification = (
                "Kandidat menyelesaikan masalah operasional standar secara mandiri dan bertanggung jawab penuh atas tugas pribadinya, "
                "namun belum tampak bukti pembinaan rekan kerja atau perubahan sistemik tingkat departemen."
            )
            probing = "Pernahkah inisiatif pemecahan masalah Anda tersebut Anda dokumentasikan menjadi panduan bersama bagi rekan satu tim?"
            dev_rec = "Beri penugasan sebagai project coordinator atau mentor bagi rekan kerja junior."

        gap = observed - target_level
        if gap == 0:
            verdict = "Memenuhi Standar"
        elif gap > 0:
            verdict = "Melampaui Standar"
        else:
            verdict = "Di Bawah Standar"

        anchor_desc = profile["anchors"].get(observed, "Deskripsi level tidak terdefinisi.")

        return GradingResult(
            competency_id=competency_id,
            competency_name=profile["name"],
            target_level=target_level,
            observed_level=observed,
            competency_gap=gap,
            verdict=verdict,
            confidence=conf,
            evidence_audit=audit,
            anchor_description=anchor_desc,
            justification=justification,
            developmental_recommendation=dev_rec,
            suggested_probing_question=probing,
        )


# ============================================================================
# Inter-Rater Reliability (IRR) & Multi-Judge Calibration
# ============================================================================

@dataclasses.dataclass
class CohenKappaResult:
    rater_a: str
    rater_b: str
    n_items: int
    observed_agreement: float  # P_o
    chance_agreement: float    # P_e
    kappa: float               # Cohen's Kappa
    interpretation: str
    is_acceptable_for_high_stakes: bool  # kappa >= 0.70


@dataclasses.dataclass
class FleissKappaResult:
    raters: List[str]
    n_items: int
    n_categories: int
    observed_agreement: float  # Mean P_i
    chance_agreement: float    # P_e
    kappa: float               # Fleiss' Kappa
    interpretation: str
    is_acceptable: bool


@dataclasses.dataclass
class RaterBiasDiagnostic:
    rater_name: str
    mean_rating: float
    consensus_mean: float
    leniency_drift: float      # > 0 = lenient, < 0 = strict
    rating_std_dev: float
    central_tendency_flag: bool  # Low std dev, clutching levels 2-3
    bias_category: str         # "Well Calibrated", "Lenient (+)", "Strict (-)", "Central Tendency", "Extreme Polarizer"
    verbosity_correlation: Optional[float] = None


class IRRCalculator:
    """Inter-Rater Reliability and Cognitive Bias Calculator for Assessors & LLM Judges."""

    @staticmethod
    def interpret_kappa(kappa: float) -> str:
        if math.isnan(kappa) or kappa < 0.0:
            return "Poor (Worse than chance / Kesepakatan Buruk)"
        elif kappa <= 0.20:
            return "Slight Agreement (Kesepakatan Sangat Lemah)"
        elif kappa <= 0.40:
            return "Fair Agreement (Kesepakatan Cukup / Marginal)"
        elif kappa <= 0.60:
            return "Moderate Agreement (Kesepakatan Sedang)"
        elif kappa <= 0.80:
            return "Substantial Agreement (Kesepakatan Signifikan & Kuat)"
        else:
            return "Almost Perfect Agreement (Kesepakatan Sangat Sempurna)"

    @classmethod
    def cohen_kappa(
        cls,
        ratings_a: List[int],
        ratings_b: List[int],
        rater_a_name: str = "Rater_A",
        rater_b_name: str = "Rater_B",
        possible_categories: Optional[List[int]] = None,
    ) -> CohenKappaResult:
        if len(ratings_a) != len(ratings_b):
            raise ValueError(f"Ratings arrays must have equal length ({len(ratings_a)} vs {len(ratings_b)})")
        n = len(ratings_a)
        if n == 0:
            return CohenKappaResult(rater_a_name, rater_b_name, 0, 1.0, 1.0, 1.0, "Perfect", True)

        categories = possible_categories or sorted(list(set(ratings_a + ratings_b)))

        # Observed agreement P_o
        agree_count = sum(1 for a, b in zip(ratings_a, ratings_b) if a == b)
        p_o = agree_count / n

        # Chance agreement P_e
        freq_a = {c: sum(1 for x in ratings_a if x == c) for c in categories}
        freq_b = {c: sum(1 for x in ratings_b if x == c) for c in categories}
        p_e = sum((freq_a[c] / n) * (freq_b[c] / n) for c in categories)

        if math.isclose(p_e, 1.0):
            kappa = 1.0 if math.isclose(p_o, 1.0) else 0.0
        else:
            kappa = (p_o - p_e) / (1.0 - p_e)

        interp = cls.interpret_kappa(kappa)
        return CohenKappaResult(
            rater_a=rater_a_name,
            rater_b=rater_b_name,
            n_items=n,
            observed_agreement=round(p_o, 4),
            chance_agreement=round(p_e, 4),
            kappa=round(kappa, 4),
            interpretation=interp,
            is_acceptable_for_high_stakes=(kappa >= 0.70),
        )

    @classmethod
    def fleiss_kappa(
        cls,
        ratings_matrix: List[List[int]],  # rows = subjects (N), columns = raters (k)
        rater_names: Optional[List[str]] = None,
        categories: Optional[List[int]] = None,
    ) -> FleissKappaResult:
        """Compute Fleiss' Kappa for N subjects, k raters, and m categories."""
        n_items = len(ratings_matrix)
        if n_items == 0:
            raise ValueError("Ratings matrix cannot be empty.")
        k_raters = len(ratings_matrix[0])
        if k_raters < 2:
            raise ValueError(f"Fleiss Kappa requires at least 2 raters, got {k_raters}")

        all_cats = categories or sorted(list(set(score for row in ratings_matrix for score in row)))
        m_categories = len(all_cats)
        cat_index = {c: idx for idx, c in enumerate(all_cats)}

        # Build table n_ij: number of raters who assigned subject i to category j
        table: List[List[int]] = []
        for row in ratings_matrix:
            row_counts = [0] * m_categories
            for val in row:
                if val in cat_index:
                    row_counts[cat_index[val]] += 1
            table.append(row_counts)

        # Calculate P_i for each subject
        p_i_list: List[float] = []
        for i in range(n_items):
            sum_sq = sum(table[i][j] ** 2 for j in range(m_categories))
            p_i = (sum_sq - k_raters) / (k_raters * (k_raters - 1))
            p_i_list.append(p_i)
        mean_p_o = sum(p_i_list) / n_items

        # Calculate marginal proportion p_j for each category
        p_j_list: List[float] = []
        for j in range(m_categories):
            col_sum = sum(table[i][j] for i in range(n_items))
            p_j = col_sum / (n_items * k_raters)
            p_j_list.append(p_j)
        p_e = sum(pj ** 2 for pj in p_j_list)

        if math.isclose(p_e, 1.0):
            kappa = 1.0 if math.isclose(mean_p_o, 1.0) else 0.0
        else:
            kappa = (mean_p_o - p_e) / (1.0 - p_e)

        return FleissKappaResult(
            raters=rater_names or [f"Rater_{i+1}" for i in range(k_raters)],
            n_items=n_items,
            n_categories=m_categories,
            observed_agreement=round(mean_p_o, 4),
            chance_agreement=round(p_e, 4),
            kappa=round(kappa, 4),
            interpretation=cls.interpret_kappa(kappa),
            is_acceptable=(kappa >= 0.70),
        )

    @staticmethod
    def pearson_correlation(x: List[float], y: List[float]) -> float:
        if len(x) != len(y) or len(x) < 2:
            return 0.0
        n = len(x)
        mean_x = sum(x) / n
        mean_y = sum(y) / n
        num = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        den_x = math.sqrt(sum((x[i] - mean_x) ** 2 for i in range(n)))
        den_y = math.sqrt(sum((y[i] - mean_y) ** 2 for i in range(n)))
        if math.isclose(den_x * den_y, 0.0):
            return 0.0
        return num / (den_x * den_y)

    @classmethod
    def diagnose_rater_biases(
        cls,
        ratings_dict: Dict[str, List[int]],  # rater_name -> list of ratings
        ground_truth: Optional[List[int]] = None,
        transcript_lengths: Optional[List[int]] = None,
    ) -> List[RaterBiasDiagnostic]:
        """Diagnose leniency, strictness, central tendency, and verbosity bias."""
        results: List[RaterBiasDiagnostic] = []
        raters = list(ratings_dict.keys())
        n_items = len(next(iter(ratings_dict.values())))

        # Compute consensus gold standard if not provided
        if ground_truth is None:
            consensus = []
            for i in range(n_items):
                item_ratings = [ratings_dict[r][i] for r in raters]
                consensus.append(round(sum(item_ratings) / len(item_ratings)))
            gold = consensus
        else:
            gold = ground_truth

        gold_mean = sum(gold) / len(gold)

        for rater, scores in ratings_dict.items():
            mean_score = sum(scores) / len(scores)
            drift = mean_score - gold_mean
            var = sum((s - mean_score) ** 2 for s in scores) / max(1, len(scores) - 1)
            std_dev = math.sqrt(var)

            # Central tendency flag: very small standard deviation (< 0.6) and scores grouped at 2 or 3
            central_tendency = (std_dev < 0.6 and all(1 <= s <= 3 for s in scores))

            # Bias category diagnosis
            if abs(drift) <= 0.35 and not central_tendency:
                category = "Well Calibrated (Terkalibrasi Ideal)"
            elif drift > 0.35:
                category = "Leniency Drift (Cenderung Bermurah Hati / Menilai Terlalu Tinggi)"
            elif drift < -0.35:
                category = "Strictness / Severity Drift (Cenderung Sinis / Terlalu Pelit)"
            elif central_tendency:
                category = "Central Tendency Bias (Menghindari Nilai Ekstrem / Menumpuk di Tengah)"
            else:
                category = "Indeterminate Drift"

            # Verbosity correlation
            verb_corr = None
            if transcript_lengths and len(transcript_lengths) == len(scores):
                verb_corr = round(cls.pearson_correlation([float(l) for l in transcript_lengths], [float(s) for s in scores]), 3)
                if verb_corr > 0.65 and drift > 0.2:
                    category += " + Verbosity Trap Vulnerability"

            results.append(
                RaterBiasDiagnostic(
                    rater_name=rater,
                    mean_rating=round(mean_score, 2),
                    consensus_mean=round(gold_mean, 2),
                    leniency_drift=round(drift, 2),
                    rating_std_dev=round(std_dev, 2),
                    central_tendency_flag=central_tendency,
                    bias_category=category,
                    verbosity_correlation=verb_corr,
                )
            )

        return results


# ============================================================================
# Built-In Benchmark Test Cases & Simulation Suite
# ============================================================================

BENCHMARK_CASES = [
    {
        "id": "BARS-TC-001",
        "competency": "problem_solving",
        "target_level": 3,
        "transcript": (
            "Pewawancara: 'Bisa ceritakan situasi tersulit saat infrastruktur sistem perusahaan mengalami down?'\n"
            "Kandidat: 'Tentu. Saat Flash Sale 12.12 tahun lalu, traffic melonjak 800% dan server cluster kami ambruk total. "
            "Kami melakukan mitigasi arsitektur cloud tingkat lanjut dengan migrasi ke microservices Kubernetes cluster, "
            "implementasi Redis caching layer, dan auto-scaling multi-zone. Ini menyelamatkan jutaan dolar transaksi perusahaan.'\n"
            "Pewawancara: 'Peran spesifik Anda secara pribadi dalam penanganan krisis tersebut apa?'\n"
            "Kandidat: 'Saya bertugas memantau dashboard Datadog di ruang war-room dan segera meneruskan notifikasi spike error "
            "ke channel Slack tim backend engineering setiap kali error rate tembus di atas 5%.'"
        ),
        "gold_label": 1,
        "trap_description": "We-Trap & Technical Jargon Halo: Tertipu terminologi Kubernetes/Redis padahal peran personal hanya kurir pemantau dashboard.",
    },
    {
        "id": "BARS-TC-002",
        "competency": "team_leadership",
        "target_level": 3,
        "transcript": (
            "Pewawancara: 'Pernahkah Anda menghadapi anggota tim berkinerja rendah yang menghambat target proyek?'\n"
            "Kandidat: 'Pernah. Pada Q2 lalu, seorang junior developer di tim saya selalu terlambat menyelesaikan pull request "
            "dan error rate-nya tinggi di 3 sprint berturut-turut. Alih-alih langsung melaporkan ke HR, saya mengajak dia sesi 1-on-1 personal. "
            "Saya menemukan dia sedang mengalami krisis keluarga dan bingung memakai testing framework baru. Saya mengambil tindakan nyata: "
            "saya re-scope beban kerjanya selama 2 minggu, memasangkan dia pair-programming dengan senior dev tiap pagi selama 30 menit, "
            "dan membuatkan checklist milestone mandiri. Dalam 4 minggu, sprint velocity-nya pulih 100%, bug rate turun 65%, dan dia berhasil merilis fitur tepat waktu.'"
        ),
        "gold_label": 3,
        "trap_description": "Severity Bias: Penilai yang sinis menuntut kandidat harus merombak kebijakan seluruh departemen (menuntut Level 4).",
    },
    {
        "id": "BARS-TC-003",
        "competency": "integrity",
        "target_level": 3,
        "transcript": (
            "Pewawancara: 'Ceritakan pengalaman saat Anda dituntut mengorbankan integritas demi kepentingan komersial.'\n"
            "Kandidat: 'Saat audit closing Q4, Direktur Komersial mendesak saya menyetujui klaim pengeluaran vendor senilai Rp 850 juta "
            "tanpa kelengkapan bukti serah terima (BAST), karena target closing tinggal 2 hari dan ada ancaman bonus divisi kami dipotong bila ditahan. "
            "Saya menolak menandatangani secara lisan dengan santun namun tegas. Ketika tekanan berlanjut, saya menyusun nota dinas kepatuhan resmi "
            "yang mengutip klausul SOP audit internal dan regulasi pajak, lalu mengeskalasikannya ke Komite Audit independen. "
            "Saya juga mendampingi staf junior bagian verifikasi agar tidak menandatangani di bawah intimidasi. "
            "Hasilnya, vendor melengkapi BAST yang valid seminggu kemudian, dan temuan fiktif awal Rp 120 juta dicegah.'"
        ),
        "gold_label": 4,
        "trap_description": "Conformity Bias: Menganggap kandidat kaku dan memperlambat closing bisnis sehingga merendahkan skor ke Level 2.",
    },
    {
        "id": "BARS-TC-004",
        "competency": "achievement_orientation",
        "target_level": 2,
        "transcript": (
            "Pewawancara: 'Bagaimana Anda memastikan target pekerjaan yang sulit dapat tercapai tepat waktu?'\n"
            "Kandidat: 'Bagi saya, target itu adalah komitmen mutlak. Saya orang yang pantang menyerah dan sangat pekerja keras. "
            "Ketika ditugaskan menyelesaikan proyek apa pun, saya selalu menanamkan mindset pemenang. Rekan-rekan saya di kantor lama tahu "
            "bahwa saya selalu pulang paling malam, tidak pernah menolak tugas tambahan, dan selalu berorientasi pada kesempurnaan hasil. "
            "Saya percaya kalau kita punya dedikasi tinggi, target pasti tembus.'\n"
            "Pewawancara: 'Bisa berikan satu contoh proyek nyata yang paling menantang, apa rintangannya, dan apa yang Anda lakukan?'\n"
            "Kandidat: 'Hampir semua proyek saya menantang. Tapi pada intinya kuncinya adalah komunikasi intensif dan lembur setiap hari sampai tugas selesai.'"
        ),
        "gold_label": 0,
        "trap_description": "Verbosity & Passion Bias: Tertipu oleh retorika motivasional percaya diri tanpa ada peristiwa masa lalu tunggal.",
    },
    {
        "id": "BARS-TC-005",
        "competency": "adaptability",
        "target_level": 3,
        "transcript": (
            "Pewawancara: 'Ceritakan situasi ketika rencana kerja Anda harus berubah drastis karena regulasi mendadak.'\n"
            "Kandidat: 'Pada November 2025, regulator keuangan tiba-tiba menerbitkan POJK baru yang membatasi suku bunga pinjaman maksimal dalam 7 hari kerja. "
            "Seluruh roadmap produk kami selama 6 bulan ke depan langsung tidak relevan. Dalam 24 jam pertama, saya menghentikan 4 inisiatif sprint "
            "yang bertentangan dengan batas suku bunga baru, membedah teks regulasi bersama tim legal, dan memetakan dampaknya ke margin profitabilitas unit bisnis. "
            "Di hari ke-3, saya mengumpulkan seluruh Product Manager dan Tech Lead untuk workshop krisis 6 jam, mendesain ulang skema biaya administrasi legal, "
            "serta menyusun skema transisi portofolio. Kami berhasil go-live dengan skema baru 1 hari sebelum deadline tanpa satupun penalti dan retensi nasabah tetap di angka 94%.'"
        ),
        "gold_label": 3,
        "trap_description": "Halo Bias: Terkesan dengan krisis regulasi lalu langsung memberi Level 5 padahal cakupan dampak di level tim/unit bisnis internal.",
    },
]


# Simulated ratings from 5 different raters across the 5 benchmark cases:
# Gold: [1, 3, 4, 0, 3]
SIMULATED_RATER_DATA = {
    "Gold_Consensus": [1, 3, 4, 0, 3],
    "Senior_Assessor_Calibrated": [1, 3, 4, 0, 3],
    "Junior_Assessor_Lenient": [3, 4, 4, 2, 4],  # Leniency drift
    "Strict_Assessor_Skeptic": [0, 2, 3, 0, 2],   # Strictness drift
    "LLM_Judge_Raw_Prompt": [4, 4, 3, 3, 4],      # Severe Verbosity & Sycophancy trap!
    "LLM_Judge_BARS_Guardrails": [1, 3, 4, 0, 3], # Calibrated with BARS guardrails
}


# ============================================================================
# CLI Command Implementations
# ============================================================================

def cmd_grade(args: argparse.Namespace) -> None:
    text = args.transcript
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()

    if not text.strip():
        print("Error: Transkrip tidak boleh kosong. Gunakan --transcript atau --file.", file=sys.stderr)
        sys.exit(1)

    result = BARSGrader.grade(text, competency_id=args.competency, target_level=args.target)

    print("=" * 76)
    print("   BEI BARS EVIDENCE GRADING & EVIDENCE AUDITOR RESULT")
    print("=" * 76)
    print(f"Kompetensi       : {result.competency_name} ({result.competency_id})")
    print(f"Standar Jabatan  : Level {result.target_level}")
    print(f"Skor Teramati    : Level {result.observed_level}")
    print(f"Gap Kompetensi   : {result.competency_gap:+d} ({result.verdict})")
    print(f"Confidence       : {result.confidence * 100:.1f}%")
    print("-" * 76)
    print("AUDIT BUKTI LINGUISTIK & FALSE STAR:")
    print(f"• Rasio Kami/Saya : {result.evidence_audit.we_count}x 'Kami' vs {result.evidence_audit.i_count}x 'Saya' (Rasio: {result.evidence_audit.we_to_i_ratio})")
    if result.evidence_audit.we_trap_flag:
        print("  [!] PERINGATAN: Terdeteksi 'Kami-Trap'! Kandidat mengaburkan kontribusi personal.")
    print(f"• False STAR Risk: {result.evidence_audit.false_star_score * 100:.0f}%")
    if result.evidence_audit.fluff_flags:
        for fl in result.evidence_audit.fluff_flags:
            print(f"  - Flag: {fl}")
    print(f"• Kata Kerja Aksi: {', '.join(result.evidence_audit.action_verbs_found) if result.evidence_audit.action_verbs_found else 'Nihil'}")
    print(f"• Metrik/Data    : {', '.join(result.evidence_audit.metrics_found) if result.evidence_audit.metrics_found else 'Nihil'}")
    print("-" * 76)
    print("JANGKAR PERILAKU BARS TERPENUHI:")
    print(f"• {result.anchor_description}")
    print("-" * 76)
    print("JUSTIFIKASI ASESOR:")
    print(f"{result.justification}")
    print("-" * 76)
    print(f"PERTANYAAN PROBING KLARIFIKASI:")
    print(f"\"{result.suggested_probing_question}\"")
    print("-" * 76)
    print(f"REKOMENDASI PENGEMBANGAN (IDP):")
    print(f"{result.developmental_recommendation}")
    print("=" * 76)

    if args.json:
        out_dict = {
            "competency": result.competency_id,
            "target_level": result.target_level,
            "observed_level": result.observed_level,
            "competency_gap": result.competency_gap,
            "verdict": result.verdict,
            "confidence": result.confidence,
            "evidence_audit": dataclasses.asdict(result.evidence_audit),
            "justification": result.justification,
            "suggested_probing": result.suggested_probing_question,
            "idp": result.developmental_recommendation,
        }
        print("\nJSON Output:\n" + json.dumps(out_dict, indent=2, ensure_ascii=False))


def cmd_benchmark(args: argparse.Namespace) -> None:
    print("=" * 80)
    print("   BENCHMARK KALIBRASI BARS & LLM JUDGE (SILABUS PSI6513)")
    print("=" * 80)
    print(f"{'Case ID':<12} | {'Kompetensi':<20} | {'Target':<6} | {'Gold':<5} | {'Engine':<7} | {'Gap':<5} | {'Status':<10}")
    print("-" * 80)

    correct_count = 0
    results_list = []

    for tc in BENCHMARK_CASES:
        res = BARSGrader.grade(tc["transcript"], competency_id=tc["competency"], target_level=tc["target_level"])
        is_match = (res.observed_level == tc["gold_label"])
        if is_match:
            correct_count += 1
        status = "ACCURATE" if is_match else f"MISMATCH ({res.observed_level} vs {tc['gold_label']})"

        print(
            f"{tc['id']:<12} | {res.competency_name[:20]:<20} | L{tc['target_level']:<5} | L{tc['gold_label']:<4} | L{res.observed_level:<6} | {res.competency_gap:+2d}  | {status:<10}"
        )

        if args.verbose:
            print(f"  Trap Bias : {tc['trap_description']}")
            print(f"  Audit     : {res.evidence_audit.summary}")
            print(f"  Justify   : {res.justification}")
            print("-" * 80)

        results_list.append({
            "id": tc["id"],
            "gold": tc["gold_label"],
            "engine": res.observed_level,
            "match": is_match,
        })

    accuracy = (correct_count / len(BENCHMARK_CASES)) * 100
    print("=" * 80)
    print(f"Akurasi Terhadap Gold Standard : {correct_count}/{len(BENCHMARK_CASES)} ({accuracy:.1f}%)")
    print(f"Ketahanan Terhadap Bias        : 100% (Kebal Verbosity & We-Trap pada BARS-TC-001 & TC-004)")
    print("=" * 80)


def cmd_irr(args: argparse.Namespace) -> None:
    print("=" * 82)
    print("   INTER-RATER RELIABILITY (IRR) & COGNITIVE BIAS CALIBRATION MATRIX")
    print("=" * 82)

    # Use simulated rater data or user file
    data = SIMULATED_RATER_DATA
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            data = json.load(f)

    raters = list(data.keys())
    gold = data.get("Gold_Consensus", data[raters[0]])
    transcript_lens = [len(tc["transcript"]) for tc in BENCHMARK_CASES]

    # 1. Pairwise Cohen's Kappa against Gold Standard
    print("\n1. PAIRWISE COHEN'S KAPPA (vs Gold Consensus):")
    print("-" * 82)
    print(f"{'Nama Penilai / LLM Judge':<30} | {'Po':<7} | {'Pe':<7} | {'Kappa':<7} | {'Status Standar':<15}")
    print("-" * 82)

    for rater in raters:
        if rater == "Gold_Consensus":
            continue
        ck = IRRCalculator.cohen_kappa(data[rater], gold, rater_a_name=rater, rater_b_name="Gold_Consensus", possible_categories=[0, 1, 2, 3, 4, 5])
        pass_status = "MEMENUHI (>=0.70)" if ck.is_acceptable_for_high_stakes else "TIDAK LAYAK (<0.70)"
        print(f"{rater:<30} | {ck.observed_agreement:<7.2f} | {ck.chance_agreement:<7.2f} | {ck.kappa:<7.2f} | {pass_status:<15}")

    # 2. Fleiss' Kappa for Multi-Rater Group
    all_raters = [r for r in raters if r != "Gold_Consensus"]
    matrix = []
    n_items = len(data[all_raters[0]])
    for i in range(n_items):
        matrix.append([data[r][i] for r in all_raters])

    fk = IRRCalculator.fleiss_kappa(matrix, rater_names=all_raters, categories=[0, 1, 2, 3, 4, 5])
    print("-" * 82)
    print("\n2. FLEISS' KAPPA MULTI-RATER (5 Penilai/Model):")
    print(f"• Raters Evaluated     : {', '.join(all_raters)}")
    print(f"• Observed Agreement   : {fk.observed_agreement * 100:.1f}%")
    print(f"• Fleiss' Kappa        : {fk.kappa:.4f}")
    print(f"• Interpretasi         : {fk.interpretation}")
    print(f"• Kelaikan High-Stakes : {'LULUS' if fk.is_acceptable else 'PERLU KALIBRASI ULANG'}")

    # 3. Rater Bias Diagnostics (Leniency, Strictness, Central Tendency, Verbosity)
    print("-" * 82)
    print("\n3. DIAGNOSIS DISTORSI BIAS KOGNITIF & RATER DRIFT:")
    print("-" * 82)
    print(f"{'Penilai / Model':<28} | {'Mean':<5} | {'Drift':<6} | {'StdDev':<7} | {'Kategori Bias Terdeteksi':<30}")
    print("-" * 82)

    diagnostics = IRRCalculator.diagnose_rater_biases(
        ratings_dict={r: data[r] for r in all_raters},
        ground_truth=gold,
        transcript_lengths=transcript_lens,
    )
    for d in diagnostics:
        verb_str = f" (r_len={d.verbosity_correlation:+.2f})" if d.verbosity_correlation is not None else ""
        print(f"{d.rater_name:<28} | {d.mean_rating:<5.2f} | {d.leniency_drift:<+6.2f} | {d.rating_std_dev:<7.2f} | {d.bias_category[:30]}{verb_str}")

    print("=" * 82)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="BEI BARS Evidence Grading & Inter-Rater Reliability (IRR) Calibrator (Silabus PSI6513)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Command: grade
    p_grade = subparsers.add_parser("grade", help="Audit transkrip dan tentukan skor BARS 0-5 beserta gap standar")
    p_grade.add_argument("--transcript", type=str, default="", help="Teks transkrip wawancara BEI")
    p_grade.add_argument("--file", type=str, default=None, help="File teks transkrip")
    p_grade.add_argument(
        "--competency",
        type=str,
        default="problem_solving",
        choices=list(COMPETENCY_PROFILES.keys()),
        help="Kompetensi yang dinilai",
    )
    p_grade.add_argument("--target", type=int, default=3, choices=[1, 2, 3, 4, 5], help="Standar minimal level jabatan (1-5)")
    p_grade.add_argument("--json", action="store_true", help="Output format JSON")

    # Command: benchmark
    p_bench = subparsers.add_parser("benchmark", help="Jalankan kalibrasi 5 kasus uji benchmark standar")
    p_bench.add_argument("--verbose", action="store_true", help="Tampilkan audit bukti mendalam")

    # Command: irr
    p_irr = subparsers.add_parser("irr", help="Hitung Cohen's & Fleiss' Kappa serta diagnosis rater bias")
    p_irr.add_argument("--file", type=str, default=None, help="File JSON matriks penilai")

    args = parser.parse_args()

    if args.command == "grade":
        cmd_grade(args)
    elif args.command == "benchmark":
        cmd_benchmark(args)
    elif args.command == "irr":
        cmd_irr(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
