#!/usr/bin/env python3
"""
RIST-2 NU Rapid Cognitive Triage & Two-Tier Gating Engine.

An original, zero-dependency psychometric scoring, clinical referral triaging,
and AI Agent two-tier evaluation gating engine based on the Reynolds Intellectual
Screening Test, Second Edition – Normative Update (RIST-2 NU, PAR Inc., 2026).

Author: Rafa Ghassan & Antigravity (Psych Learning Lab)
Date: 2026-12-23 (Evening Practical Slot)
License: MIT
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import sys
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple


# ============================================================================
# PSYCHOMETRIC NORMS & CONSTANTS (RIST-2 NU 2026 STANDARDIZATION)
# ============================================================================

NORM_MEAN_INDEX = 100.0
NORM_SD_INDEX = 15.0

NORM_MEAN_T = 50.0
NORM_SD_T = 10.0

# Subtest intercorrelation in standardization sample (r_12 between GWH and OIO)
R_GWH_OIO = 0.60

# Theoretical standard deviation of the sum of two T-scores:
# sigma_sum = sqrt(10^2 + 10^2 + 2 * 0.60 * 10 * 10) = sqrt(320) = 17.88854
SIGMA_SUM_T = math.sqrt(200.0 + 200.0 * R_GWH_OIO)

# Linear scaling slope to convert (T_GWH + T_OIO) to RIST-2 Index (SD=15)
INDEX_SLOPE = NORM_SD_INDEX / SIGMA_SUM_T  # ~0.8385255

# Reliability coefficients (PAR RIST-2 NU 2026 Standardization Sample)
RELIABILITY_INDEX = 0.89
RELIABILITY_GWH = 0.84
RELIABILITY_OIO = 0.82

# Standard Error of Measurement (SEM) for RIST-2 Index
SEM_INDEX = NORM_SD_INDEX * math.sqrt(1.0 - RELIABILITY_INDEX)  # ~4.9749 points

# SEM for subtest T-scores
SEM_GWH = NORM_SD_T * math.sqrt(1.0 - RELIABILITY_GWH)  # 4.00
SEM_OIO = NORM_SD_T * math.sqrt(1.0 - RELIABILITY_OIO)  # 4.2426

# Standard Error of the Difference (SE_diff) between GWH and OIO
SE_DIFF_SUBTESTS = math.sqrt(SEM_GWH**2 + SEM_OIO**2)  # sqrt(16 + 18) = sqrt(34) ~ 5.831

# Critical Difference thresholds for subtest split:
# p < .05 (z = 1.96) -> 1.96 * 5.831 = 11.43 (~12 points)
# p < .01 (z = 2.576) -> 2.576 * 5.831 = 15.02 (~15 points)
CRITICAL_DIFF_P05 = 1.96 * SE_DIFF_SUBTESTS
CRITICAL_DIFF_P01 = 2.576 * SE_DIFF_SUBTESTS

# Z-scores for Confidence Intervals
Z_90 = 1.6448536269514722
Z_95 = 1.959963984540054


class ReferralZone(str, Enum):
    DEFICIT = "Zone 1: Defisit / Risiko Tinggi (High Clinical Risk)"
    BORDERLINE = "Zone 2: Ambang Batas / Rujukan Bersyarat (Borderline / Monitor)"
    AVERAGE = "Zone 3: Rata-Rata / Clearance Fungsional (Average / Standard Clearance)"
    SUPERIOR = "Zone 4: Superior / Keberbakatan Intelektual (Superior / Gifted Potential)"


class ReferralUrgency(str, Enum):
    IMMEDIATE_MANDATORY = "🚨 Rujukan Wajib Segera (Immediate Full Battery Referral)"
    CONDITIONAL_ESCALATION = "⚠️ Rujukan Bersyarat / Eskalasi (Conditional Referral / Close Monitoring)"
    CLEARANCE = "✅ Clearance Fungsional (No Referral Needed)"
    GIFTED_SCREENING = "🌟 Rujukan Program Keberbakatan (Gifted / GATE Referral)"


class AIActionRoute(str, Enum):
    FAST_PASS = "FAST_PATH_PASS"
    TIER2_JUDGE = "TIER_2_ESCALATION"
    FAST_REJECT = "FAST_REJECT_RETRY"
    EXEMPLAR_PROMOTION = "EXEMPLAR_CACHE"


# ============================================================================
# CORE PSYCHOMETRIC CALCULATIONS
# ============================================================================

def normal_cdf(z: float) -> float:
    """Cumulative distribution function for standard normal distribution using error function."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def t_to_index(t_gwh: float, t_oio: float) -> float:
    """Convert Guess What and Odd-Item Out T-scores into RIST-2 Index (M=100, SD=15)."""
    sum_t = t_gwh + t_oio
    raw_index = NORM_MEAN_INDEX + INDEX_SLOPE * (sum_t - 100.0)
    # Standard psychometric truncation floor and ceiling [40, 160]
    return max(40.0, min(160.0, raw_index))


def compute_sem_and_ci(index_score: float, confidence_level: int = 95) -> Tuple[float, float, float]:
    """Calculate SEM and Confidence Interval bounds (lower, upper)."""
    z_val = Z_95 if confidence_level == 95 else Z_90
    margin = z_val * SEM_INDEX
    ci_lower = max(40.0, index_score - margin)
    ci_upper = min(160.0, index_score + margin)
    return SEM_INDEX, ci_lower, ci_upper


def compute_percentile(index_score: float) -> float:
    """Compute normative percentile rank from RIST-2 Index."""
    z = (index_score - NORM_MEAN_INDEX) / NORM_SD_INDEX
    pct = normal_cdf(z) * 100.0
    return max(0.1, min(99.9, pct))


def get_qualitative_descriptor(index_score: float) -> str:
    """PAR / Wechsler-aligned 7-tier qualitative classification."""
    if index_score >= 130.0:
        return "Sangat Superior / Keberbakatan Intelektual (Very Superior / Gifted Range)"
    elif index_score >= 120.0:
        return "Superior / Jauh di Atas Rata-Rata (Superior / Moderately Above Average)"
    elif index_score >= 110.0:
        return "Rata-Rata Atas (High Average)"
    elif index_score >= 90.0:
        return "Rata-Rata (Average)"
    elif index_score >= 80.0:
        return "Rata-Rata Bawah (Low Average)"
    elif index_score >= 70.0:
        return "Ambang Batas / Borderline (Borderline Intellectual Functioning)"
    else:
        return "Signifikan di Bawah Rata-Rata / Defisit (Extremely Low / Deficit Range)"


@dataclasses.dataclass
class DiscrepancyReport:
    raw_diff: float
    abs_diff: float
    direction: str
    is_significant_p05: bool
    is_significant_p01: bool
    base_rate_prevalence: str
    clinical_interpretation: str
    ai_interpretation: str


def analyze_discrepancy(t_gwh: float, t_oio: float) -> DiscrepancyReport:
    """Analyze subtest discrepancy (split) between verbal and nonverbal reasoning."""
    raw_diff = t_gwh - t_oio
    abs_diff = abs(raw_diff)
    sig_p05 = abs_diff >= 11.43
    sig_p01 = abs_diff >= 15.02

    if raw_diff > 2.0:
        direction = "GWH > OIO (Verbal-Gc Superior)"
        clin_interp = (
            "Penalaran kosa kata kristalisasi verbal (Gc) jauh lebih kuat dibanding penalaran induktif visual (Gf). "
            "Waspadai profil Nonverbal Learning Disability (NVLD), gangguan visuoperseptual, dispraksia visual, "
            "atau latar belakang verbal yang sangat terlatih namun lambat dalam menangkap pola abstrak baru."
        )
        ai_interp = (
            "Sintaks dan ekspresi verbal sangat fasih, namun penalaran algoritmik/logika internal rapuh. "
            "Tanda klasik fasih berhalusinasi (Superficial Fluency Trap)."
        )
    elif raw_diff < -2.0:
        direction = "OIO > GWH (Visual-Gf Superior)"
        clin_interp = (
            "Penalaran induktif pola nonverbal (Gf) jauh lebih kuat dibanding pemahaman bahasa verbal (Gc). "
            "Waspadai hambatan bahasa spesifik (SLI), risiko disleksia perkembangan, hambatan artikulatif, "
            "atau kendala bahasa kedua (ESL / kultural non-native)."
        )
        ai_interp = (
            "Logika dan struktur penalaran matematis/kode solid, namun artikulasi teks/instruksi terpotong atau canggung. "
            "Memerlukan pemolesan instruksional atau parser terstruktur."
        )
    else:
        direction = "GWH ≈ OIO (Harmonis / Balanced)"
        clin_interp = "Profil penalaran kognitif seimbang antara domain verbal dan visual nonverbal."
        ai_interp = "Keseimbangan harmonis antara pemahaman instruksi teks dan konsistensi nalar formal."

    # Base rate estimate
    if abs_diff >= 20.0:
        base_rate = "< 3.0% (Sangat Langka / Klinis Ekstrem)"
    elif abs_diff >= 15.0:
        base_rate = "≈ 8.2% (Signifikan Abnormal)"
    elif abs_diff >= 12.0:
        base_rate = "≈ 15.4% (Signifikan Statistik p < .05)"
    else:
        base_rate = "> 25.0% (Biasa Ditemukan di Populasi Normal)"

    return DiscrepancyReport(
        raw_diff=round(raw_diff, 2),
        abs_diff=round(abs_diff, 2),
        direction=direction,
        is_significant_p05=sig_p05,
        is_significant_p01=sig_p01,
        base_rate_prevalence=base_rate,
        clinical_interpretation=clin_interp,
        ai_interpretation=ai_interp,
    )


@dataclasses.dataclass
class TriageDecision:
    zone: ReferralZone
    urgency: ReferralUrgency
    rationale: str
    action_plan: List[str]
    ethical_boundary_warning: str


def evaluate_clinical_triage(
    index_score: float,
    ci_lower: float,
    ci_upper: float,
    discrepancy: DiscrepancyReport,
) -> TriageDecision:
    """Evaluate 4-Zone clinical referral decision with ethical guardrails."""
    # Ethical boundary strictly emphasized in PAR RIST-2 NU Manual:
    ethical_rule = (
        "PERINGATAN ETIKA KUALIFIKASI LEVEL B (APA/PAR): RIST-2 NU adalah instrumen skrining (triage screener), "
        "BUKAN instrumen penegak diagnosis definitif. Skor ini HANYA boleh digunakan untuk keputusan rujukan. "
        "Dilarang keras menetapkan disabilitas intelektual, kelayakan bantuan hukum, atau seleksi fatal "
        "hanya berdasarkan skor skrining 2-subtes ini."
    )

    # Zone 1: Deficit / High Risk
    if index_score <= 75.0 or ci_upper < 80.0:
        zone = ReferralZone.DEFICIT
        urgency = ReferralUrgency.IMMEDIATE_MANDATORY
        rationale = (
            f"Skor RIST-2 Index ({index_score:.1f}) berada pada rentang defisit intelektual (≤ 75). "
            f"Interval kepercayaan 95% [{ci_lower:.1f} – {ci_upper:.1f}] mengonfirmasi performa rendah secara konsisten."
        )
        actions = [
            "🚨 Rujuk segera ke psikolog berlisensi / spesialis neuropsikologi untuk asesmen komprehensif Level C.",
            "Administrasikan baterai lengkap RIAS-2 NU (8 subtes) guna membedah indeks memori (CMX) dan kecepatan pemrosesan (SPI).",
            "Lengkapi dengan asesmen fungsi adaptif multidimensi (Vineland-3 atau ABAS-3) di lingkungan rumah dan sekolah/kerja.",
            "Lakukan anamnesis medis dan konsultasi neurologis untuk memeriksa etiologi organik/neurologis.",
            "Terapkan intervensi pendampingan sementara tanpa melabeli individu secara permanen.",
        ]

    # Zone 2: Borderline / Conditional
    elif 76.0 <= index_score <= 89.0:
        zone = ReferralZone.BORDERLINE
        if ci_upper < 90.0 or discrepancy.is_significant_p01:
            urgency = ReferralUrgency.CONDITIONAL_ESCALATION
            rationale = (
                f"Skor RIST-2 Index ({index_score:.1f}) berada di rentang ambang batas (76–89). "
                f"Karena batas atas CI 95% ({ci_upper:.1f}) tidak mencapai rentang rata-rata (90) "
                f"atau terdapat diskrepansi subtes signifikan ({discrepancy.abs_diff:.1f} poin), "
                "eskalasi rujukan diagnostik direkomendasikan."
            )
            actions = [
                "⚠️ Lakukan eskalasi rujukan untuk pemeriksaan psikoedukasi mendalam dalam 30 hari ke depan.",
                "Eksplorasi riwayat performa akademis atau produktivitas kerja untuk melihat dampak fungsional riil.",
                "Uji fungsi memori kerja dan kecepatan pemrosesan yang tidak tercover oleh skriner 2-subtes ini.",
            ]
        else:
            urgency = ReferralUrgency.CONDITIONAL_ESCALATION
            rationale = (
                f"Skor RIST-2 Index ({index_score:.1f}) berada di batas bawah, namun CI 95% menyentuh zona rata-rata "
                f"[{ci_lower:.1f} – {ci_upper:.1f}] dan profil subtes relatif harmonis."
            )
            actions = [
                "ℹ️ Lakukan pemantauan aktif berkala (observasi 6–12 bulan).",
                "Jika ditemukan kesulitan belajar atau penurunan performa nyata, jadwalkan tes lengkap Level C.",
                "Hindari vonis prematur mengingat rentang kesalahan pengukuran (SEM ≈ 4.97 poin).",
            ]

    # Zone 4: Superior / Gifted Screening
    elif index_score >= 120.0:
        zone = ReferralZone.SUPERIOR
        urgency = ReferralUrgency.GIFTED_SCREENING
        rationale = (
            f"Skor RIST-2 Index ({index_score:.1f}) berada di rentang Superior hingga Sangat Superior (persentil {compute_percentile(index_score):.1f}%). "
            "Memenuhi kriteria skrining awal untuk program keberbakatan intelektual / akselerasi."
        )
        actions = [
            "🌟 Rujuk ke komite seleksi Gifted and Talented Education (GATE) atau program pengayaan bakat.",
            "Lakukan asesmen psikologi diferensial lengkap (RIAS-2 NU Full Battery atau WISC-V/WAIS-5) untuk verifikasi potensi multidimensi.",
            "Periksa kebutuhan sosio-emosional dan risiko asinkroni perkembangan (advanced intellectual vs emotional maturity).",
        ]

    # Zone 3: Average / Clearance
    else:
        zone = ReferralZone.AVERAGE
        if discrepancy.is_significant_p01:
            urgency = ReferralUrgency.CONDITIONAL_ESCALATION
            rationale = (
                f"Skor komposit ({index_score:.1f}) tampak rata-rata, TETAPI terdapat diskrepansi subtes abnormal "
                f"sebesar {discrepancy.abs_diff:.1f} poin (prevalensi {discrepancy.base_rate_prevalence}). "
                "Skor komposit tunggal membiaskan (masking) adanya ketimpangan kognitif spesifik!"
            )
            actions = [
                "⚠️ Waspadai 'Hidden Specific Learning Disorder' (disleksia tersembunyi atau NVLD).",
                "Rujuk untuk pemetaan neurokognitif terfokus meskipun skor komposit berada pada rentang normal.",
                "Jangan gunakan skor rata-rata komposit untuk menolak keluhan kesulitan belajar peserta didik.",
            ]
        else:
            urgency = ReferralUrgency.CLEARANCE
            rationale = (
                f"Skor RIST-2 Index ({index_score:.1f}) berada pada rentang rata-rata normal fungsional "
                f"tanpa ketimpangan subtes yang signifikan ({discrepancy.abs_diff:.1f} poin)."
            )
            actions = [
                "✅ Clearance skrining kognitif diberikan.",
                "Tidak ada indikasi rujukan neuropsikologis lanjutan saat ini.",
                "Arsipkan hasil skrining sebagai baseline pengukuran kognitif berkala.",
            ]

    return TriageDecision(
        zone=zone,
        urgency=urgency,
        rationale=rationale,
        action_plan=actions,
        ethical_boundary_warning=ethical_rule,
    )


# ============================================================================
# TWO-TIER LLM EVALUATION GATING ENGINE
# ============================================================================

@dataclasses.dataclass
class LLMTriageResult:
    case_name: str
    semantic_score: float  # Gc proxy: 0-100
    logic_score: float     # Gf proxy: 0-100
    composite_quality: float
    discrepancy: float
    route: AIActionRoute
    action_description: str
    estimated_latency_ms: int
    estimated_cost_usd: float
    saved_latency_percent: float
    saved_cost_percent: float


class LLMTwoTierGatingSimulator:
    """
    Simulates a production AI two-tier rapid triage pipeline.
    Tier 1 (Fast Screener, e.g., SLM 8B / Flash-Lite): 150ms, $0.0002/task
    Tier 2 (Deep Reasoning Judge, e.g., o1/o3/Gemini Pro CoT): 4,500ms, $0.0350/task
    """

    TIER1_LATENCY_MS = 150
    TIER1_COST = 0.0002

    TIER2_LATENCY_MS = 4500
    TIER2_COST = 0.0350

    @classmethod
    def evaluate_task(
        cls,
        case_name: str,
        semantic_score: float,
        logic_score: float,
        fast_pass_cutoff: float = 85.0,
        escalation_cutoff: float = 70.0,
        discrepancy_cutoff: float = 18.0,
    ) -> LLMTriageResult:
        """Evaluate an AI output step using two-tier triage gating."""
        composite = 0.5 * semantic_score + 0.5 * logic_score
        disc = abs(semantic_score - logic_score)

        # Baseline cost & latency if Tier 2 were run unconditionally
        base_latency = cls.TIER2_LATENCY_MS
        base_cost = cls.TIER2_COST

        if composite >= 97.5 and disc < 10.0:
            route = AIActionRoute.EXEMPLAR_PROMOTION
            desc = "Kualitas sempurna (Gold Standard). Output di-cache sebagai few-shot exemplar sistem."
            actual_latency = cls.TIER1_LATENCY_MS
            actual_cost = cls.TIER1_COST
        elif composite >= fast_pass_cutoff and disc < discrepancy_cutoff:
            route = AIActionRoute.FAST_PASS
            desc = "Lolos skrining cepat Tier 1. Bypass heavy judge, langsung kirim ke user/database."
            actual_latency = cls.TIER1_LATENCY_MS
            actual_cost = cls.TIER1_COST
        elif composite < escalation_cutoff and disc < discrepancy_cutoff:
            route = AIActionRoute.FAST_REJECT
            desc = "Gagal fatal di skrining awal Tier 1. Segera lakukan regenerate/fallback tanpa membuang biaya Tier 2."
            actual_latency = cls.TIER1_LATENCY_MS
            actual_cost = cls.TIER1_COST
        else:
            # Escalation to Tier 2
            route = AIActionRoute.TIER2_JUDGE
            if disc >= discrepancy_cutoff:
                desc = (
                    f"Eskalasi ke Tier 2 Heavy Judge karena diskrepansi nalar tinggi (|Gc - Gf| = {disc:.1f} poin). "
                    "Indikasi halusinasi fasih atau error logika tersembunyi."
                )
            else:
                desc = f"Eskalasi ke Tier 2 Heavy Judge karena skor berada di zona abu-abu ({composite:.1f})."
            actual_latency = cls.TIER1_LATENCY_MS + cls.TIER2_LATENCY_MS
            actual_cost = cls.TIER1_COST + cls.TIER2_COST

        saved_lat_pct = max(0.0, (base_latency - actual_latency) / base_latency * 100.0)
        saved_cost_pct = max(0.0, (base_cost - actual_cost) / base_cost * 100.0)

        return LLMTriageResult(
            case_name=case_name,
            semantic_score=round(semantic_score, 1),
            logic_score=round(logic_score, 1),
            composite_quality=round(composite, 1),
            discrepancy=round(disc, 1),
            route=route,
            action_description=desc,
            estimated_latency_ms=actual_latency,
            estimated_cost_usd=round(actual_cost, 5),
            saved_latency_percent=round(saved_lat_pct, 1),
            saved_cost_percent=round(saved_cost_pct, 1),
        )


# ============================================================================
# BENCHMARK SUITES (CLINICAL & AI PROFILES)
# ============================================================================

CLINICAL_BENCHMARKS = [
    {
        "id": "CASE-01",
        "name": "Profil Normal Harmonis",
        "age": 28,
        "t_gwh": 50.0,
        "t_oio": 50.0,
        "expected_zone": ReferralZone.AVERAGE,
        "expected_urgency": ReferralUrgency.CLEARANCE,
    },
    {
        "id": "CASE-02",
        "name": "Skrining Defisit Intelektual Akut",
        "age": 19,
        "t_gwh": 31.0,
        "t_oio": 33.0,
        "expected_zone": ReferralZone.DEFICIT,
        "expected_urgency": ReferralUrgency.IMMEDIATE_MANDATORY,
    },
    {
        "id": "CASE-03",
        "name": "Kandidat Program Keberbakatan (Gifted)",
        "age": 14,
        "t_gwh": 68.0,
        "t_oio": 66.0,
        "expected_zone": ReferralZone.SUPERIOR,
        "expected_urgency": ReferralUrgency.GIFTED_SCREENING,
    },
    {
        "id": "CASE-04",
        "name": "Zona Abu-Abu / Borderline Monitor",
        "age": 35,
        "t_gwh": 41.0,
        "t_oio": 40.0,
        "expected_zone": ReferralZone.BORDERLINE,
        "expected_urgency": ReferralUrgency.CONDITIONAL_ESCALATION,
    },
    {
        "id": "CASE-05",
        "name": "Suspek Disleksia / Hambatan Bahasa (Gf >> Gc)",
        "age": 10,
        "t_gwh": 38.0,
        "t_oio": 60.0,
        "expected_zone": ReferralZone.AVERAGE,  # Composite average, but split triggers escalation!
        "expected_urgency": ReferralUrgency.CONDITIONAL_ESCALATION,
    },
    {
        "id": "CASE-06",
        "name": "Suspek Nonverbal Learning Disability (Gc >> Gf)",
        "age": 16,
        "t_gwh": 62.0,
        "t_oio": 39.0,
        "expected_zone": ReferralZone.AVERAGE,  # Composite average, split triggers escalation!
        "expected_urgency": ReferralUrgency.CONDITIONAL_ESCALATION,
    },
]

AI_BENCHMARKS = [
    {
        "name": "Python Code Refactor Agent (Sintaks & Nalar Solid)",
        "semantic": 92.0,
        "logic": 94.0,
        "expected_route": AIActionRoute.FAST_PASS,
    },
    {
        "name": "Hallucinatory Creative Agent (Teks Fasih, Nalar Kontradiktif)",
        "semantic": 90.0,
        "logic": 58.0,
        "expected_route": AIActionRoute.TIER2_JUDGE,
    },
    {
        "name": "SQL Query Syntax Crash (Gagal Total di Tier 1)",
        "semantic": 45.0,
        "logic": 40.0,
        "expected_route": AIActionRoute.FAST_REJECT,
    },
    {
        "name": "Analisis Kontrak Hukum Rumit (Zona Abu-Abu)",
        "semantic": 78.0,
        "logic": 74.0,
        "expected_route": AIActionRoute.TIER2_JUDGE,
    },
    {
        "name": "Mathematical Proof Formal Verification (Exemplar)",
        "semantic": 99.0,
        "logic": 99.0,
        "expected_route": AIActionRoute.EXEMPLAR_PROMOTION,
    },
]


# ============================================================================
# COMPREHENSIVE PSYCHOMETRIC REPORT GENERATOR
# ============================================================================

@dataclasses.dataclass
class CompleteAssessmentReport:
    subject_id: str
    age: Optional[int]
    confidence_level: int
    t_gwh: float
    t_oio: float
    sum_t: float
    rist2_index: float
    sem: float
    ci_lower: float
    ci_upper: float
    percentile_rank: float
    qualitative_descriptor: str
    discrepancy: DiscrepancyReport
    triage: TriageDecision

    def to_dict(self) -> Dict[str, Any]:
        return {
            "subject_id": self.subject_id,
            "age": self.age,
            "confidence_level": self.confidence_level,
            "subtests": {
                "guess_what": {
                    "code": "GWH",
                    "domain": "Crystallized Intelligence (Gc) / Verbal Knowledge",
                    "t_score": self.t_gwh,
                    "sem": round(SEM_GWH, 2),
                },
                "odd_item_out": {
                    "code": "OIO",
                    "domain": "Fluid Intelligence (Gf) / Nonverbal Inductive Reasoning",
                    "t_score": self.t_oio,
                    "sem": round(SEM_OIO, 2),
                },
                "sum_of_t_scores": round(self.sum_t, 2),
            },
            "composite": {
                "index_name": "RIST-2 Index",
                "score": round(self.rist2_index, 1),
                "metric": "Standard Deviation-IQ (M=100, SD=15)",
                "sem": round(self.sem, 2),
                "confidence_interval": {
                    "level": self.confidence_level,
                    "lower": round(self.ci_lower, 1),
                    "upper": round(self.ci_upper, 1),
                },
                "percentile_rank": round(self.percentile_rank, 1),
                "qualitative_descriptor": self.qualitative_descriptor,
            },
            "discrepancy_analysis": {
                "difference": self.discrepancy.raw_diff,
                "absolute_difference": self.discrepancy.abs_diff,
                "direction": self.discrepancy.direction,
                "significant_at_p05": self.discrepancy.is_significant_p05,
                "significant_at_p01": self.discrepancy.is_significant_p01,
                "base_rate_prevalence": self.discrepancy.base_rate_prevalence,
                "clinical_implication": self.discrepancy.clinical_interpretation,
                "ai_agent_implication": self.discrepancy.ai_interpretation,
            },
            "triage_decision": {
                "referral_zone": self.triage.zone.value,
                "urgency": self.triage.urgency.value,
                "clinical_rationale": self.triage.rationale,
                "action_plan": self.triage.action_plan,
                "ethical_qualification_rule": self.triage.ethical_boundary_warning,
            },
        }

    def print_text_report(self) -> None:
        """Format and print an elegant CLI report."""
        print("=" * 80)
        print("   REYNOLDS INTELLECTUAL SCREENING TEST - 2ND EDITION, NORMATIVE UPDATE (2026)")
        print("                 RAPID COGNITIVE TRIAGE & REFERRAL REPORT")
        print("=" * 80)
        print(f"ID Subjek / Kasus   : {self.subject_id}")
        if self.age:
            print(f"Usia Kronologis     : {self.age} tahun")
        print(f"Interval Keyakinan  : {self.confidence_level}% CI (z = {Z_95 if self.confidence_level==95 else Z_90:.3f})")
        print(f"Standar Norma       : Sensus AS 2023 (N = 2,793, Standarisasi PAR 2026)")
        print("-" * 80)

        print("1. PROFIL SKOR SUBTES TERPANGKAS (M = 50, SD = 10)")
        print(f"   • Guess What (GWH - Penalaran Verbal Gc)      : T = {self.t_gwh:.1f}  (SEM = {SEM_GWH:.2f})")
        print(f"   • Odd-Item Out (OIO - Penalaran Spasial Gf)   : T = {self.t_oio:.1f}  (SEM = {SEM_OIO:.2f})")
        print(f"   • Jumlah Skor T (Sum of T-Scores)             : {self.sum_t:.1f}")
        print()

        print("2. KOMPOSIT RIST-2 INDEX & METRIK PSIKOMETRI (M = 100, SD = 15)")
        print(f"   • RIST-2 Index Score                          : {self.rist2_index:.1f}")
        print(f"   • Standard Error of Measurement (SEM)         : ±{self.sem:.2f} poin (r_xx = {RELIABILITY_INDEX:.2f})")
        print(f"   • {self.confidence_level}% Confidence Interval                : [{self.ci_lower:.1f} s.d. {self.ci_upper:.1f}]")
        print(f"   • Peringkat Persentil (Percentile Rank)       : {self.percentile_rank:.1f}%")
        print(f"   • Klasifikasi Kualitatif                      : {self.qualitative_descriptor}")
        print()

        print("3. ANALISIS DISKREPANSI SUBTES (COGNITIVE DISSOCIATION AUDIT)")
        print(f"   • Selisih Skor (|GWH - OIO|)                   : {self.discrepancy.abs_diff:.1f} poin ({self.discrepancy.direction})")
        print(f"   • Signifikansi Statistik (p < .05 / >11.4 pt) : {'YA (Signifikan)' if self.discrepancy.is_significant_p05 else 'TIDAK'}")
        print(f"   • Signifikansi Ekstrem (p < .01 / >15.0 pt)   : {'YA (Abnormal Klinis)' if self.discrepancy.is_significant_p01 else 'TIDAK'}")
        print(f"   • Prevalensi Populasi Normal                  : {self.discrepancy.base_rate_prevalence}")
        print(f"   • Catatan Klinis                              : {self.discrepancy.clinical_interpretation}")
        print()

        print("4. KEPUTUSAN TRIASE KLINIS 4-ZONA")
        print(f"   • Status Zona                                 : {self.triage.zone.value}")
        print(f"   • Urgensi Rujukan                             : {self.triage.urgency.value}")
        print(f"   • Rasional Triase                             : {self.triage.rationale}")
        print("   • Rencana Aksi Klinis yang Direkomendasikan   :")
        for idx, act in enumerate(self.triage.action_plan, 1):
            print(f"     {idx}. {act}")
        print()

        print("5. KONEKSI KE ARSITEKTUR TWO-TIER GATING SISTEM AI")
        print(f"   • Analisis Gating AI                          : {self.discrepancy.ai_interpretation}")
        print("-" * 80)
        print("BATASAN ETIKA PENTING:")
        print(f"   {self.triage.ethical_boundary_warning}")
        print("=" * 80)


def run_assessment(
    subject_id: str,
    t_gwh: float,
    t_oio: float,
    age: Optional[int] = None,
    confidence_level: int = 95,
) -> CompleteAssessmentReport:
    """Run complete psychometric triage evaluation."""
    idx_score = t_to_index(t_gwh, t_oio)
    sem, ci_low, ci_high = compute_sem_and_ci(idx_score, confidence_level)
    pct = compute_percentile(idx_score)
    qual = get_qualitative_descriptor(idx_score)
    disc = analyze_discrepancy(t_gwh, t_oio)
    triage = evaluate_clinical_triage(idx_score, ci_low, ci_high, disc)

    return CompleteAssessmentReport(
        subject_id=subject_id,
        age=age,
        confidence_level=confidence_level,
        t_gwh=t_gwh,
        t_oio=t_oio,
        sum_t=t_gwh + t_oio,
        rist2_index=idx_score,
        sem=sem,
        ci_lower=ci_low,
        ci_upper=ci_high,
        percentile_rank=pct,
        qualitative_descriptor=qual,
        discrepancy=disc,
        triage=triage,
    )


# ============================================================================
# CLI INTERACTION & DISPATCHER
# ============================================================================

def interactive_mode() -> None:
    """Run interactive CLI questionnaire."""
    print("=== MODE INTERAKTIF KALKULATOR TRIASE RIST-2 NU (2026) ===")
    sub_id = input("Masukkan ID Subjek / Inisial [Default: SUBJ-TEST]: ").strip() or "SUBJ-TEST"
    age_str = input("Masukkan Usia Kronologis (tahun) [Opsional, tekan enter]: ").strip()
    age = int(age_str) if age_str.isdigit() else None

    print("\nMasukkan Skor T Subtes (Standar Rata-rata M=50, SD=10):")
    while True:
        try:
            gwh_val = float(input("Skor T Subtes Guess What (GWH) [20 - 80]: "))
            break
        except ValueError:
            print("Masukkan angka yang valid!")

    while True:
        try:
            oio_val = float(input("Skor T Subtes Odd-Item Out (OIO) [20 - 80]: "))
            break
        except ValueError:
            print("Masukkan angka yang valid!")

    ci_choice = input("Pilih Confidence Interval (90 atau 95) [Default: 95]: ").strip()
    ci = 90 if ci_choice == "90" else 95

    report = run_assessment(sub_id, gwh_val, oio_val, age, ci)
    print("\n")
    report.print_text_report()


def run_clinical_benchmarks() -> None:
    """Execute all clinical benchmark profiles and verify classifications."""
    print("\n" + "=" * 95)
    print("                     EVALUASI BENCHMARK KASUS KLINIS RIST-2 NU (2026)")
    print("=" * 95)
    print(f"{'ID Kasus':<8} | {'Kasus Profil':<35} | {'GWH':<4} | {'OIO':<4} | {'Index':<6} | {'Split':<5} | {'Zona Hasil':<20}")
    print("-" * 95)

    all_passed = True
    for tc in CLINICAL_BENCHMARKS:
        rep = run_assessment(tc["id"], tc["t_gwh"], tc["t_oio"], tc.get("age"))
        zone_str = rep.triage.zone.name
        match_zone = rep.triage.zone == tc["expected_zone"]
        match_urgency = rep.triage.urgency == tc["expected_urgency"]
        passed = match_zone and match_urgency
        if not passed:
            all_passed = False

        status_flag = "✓" if passed else "✗ MISMATCH"
        print(
            f"{tc['id']:<8} | {tc['name']:<35} | {tc['t_gwh']:<4.0f} | {tc['t_oio']:<4.0f} | "
            f"{rep.rist2_index:<6.1f} | {rep.discrepancy.abs_diff:<5.1f} | {zone_str:<20} {status_flag}"
        )

    print("-" * 95)
    print(f"Status Uji Benchmark Klinis: {'SEMUA KASUS VALID (100% PASS)' if all_passed else 'TERDAPAT KASUS GAGAL'}\n")


def run_ai_benchmarks() -> None:
    """Execute AI two-tier gating simulation cases and show cost/latency savings."""
    print("\n" + "=" * 105)
    print("               SIMULASI TWO-TIER GATING SISTEM EVALUASI AI (SLM vs DEEP JUDGE)")
    print("=" * 105)
    print(f"{'Nama Tugas / Langkah Agent':<40} | {'Gc':<4} | {'Gf':<4} | {'Rute Aksi':<20} | {'Lat (ms)':<8} | {'Biaya ($)':<10} | {'Hemat'}")
    print("-" * 105)

    total_latency_no_gate = 0
    total_latency_with_gate = 0
    total_cost_no_gate = 0.0
    total_cost_with_gate = 0.0

    for ac in AI_BENCHMARKS:
        res = LLMTwoTierGatingSimulator.evaluate_task(ac["name"], ac["semantic"], ac["logic"])
        total_latency_no_gate += LLMTwoTierGatingSimulator.TIER2_LATENCY_MS
        total_latency_with_gate += res.estimated_latency_ms
        total_cost_no_gate += LLMTwoTierGatingSimulator.TIER2_COST
        total_cost_with_gate += res.estimated_cost_usd

        print(
            f"{res.case_name:<40} | {res.semantic_score:<4.0f} | {res.logic_score:<4.0f} | "
            f"{res.route.value:<20} | {res.estimated_latency_ms:<8} | ${res.estimated_cost_usd:<9.4f} | {res.saved_cost_percent:.0f}%"
        )

    saved_overall_lat = (total_latency_no_gate - total_latency_with_gate) / total_latency_no_gate * 100.0
    saved_overall_cost = (total_cost_no_gate - total_cost_with_gate) / total_cost_no_gate * 100.0

    print("-" * 105)
    print("REKAPITULASI EFISIENSI ARSITEKTUR TWO-TIER GATING:")
    print(f" • Total Latensi Tanpa Gating (Semua ke Tier 2 Heavy Judge) : {total_latency_no_gate} ms")
    print(f" • Total Latensi Dengan RIST-2 NU Gating Architecture      : {total_latency_with_gate} ms (Penghematan: {saved_overall_lat:.1f}%)")
    print(f" • Total Biaya Tanpa Gating (100% Heavy Judge)             : ${total_cost_no_gate:.4f}")
    print(f" • Total Biaya Dengan RIST-2 NU Gating Architecture        : ${total_cost_with_gate:.4f} (Penghematan: {saved_overall_cost:.1f}%)\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="RIST-2 NU Rapid Cognitive Triage & Two-Tier AI Gating Engine (PAR Inc. 2026 Norms)"
    )
    parser.add_argument("--gwh", type=float, help="T-score for Guess What (GWH) subtest (mean 50, SD 10)")
    parser.add_argument("--oio", type=float, help="T-score for Odd-Item Out (OIO) subtest (mean 50, SD 10)")
    parser.add_argument("--id", type=str, default="SUBJ-CLI", help="Participant or Task identifier")
    parser.add_argument("--age", type=int, default=None, help="Chronological age in years")
    parser.add_argument("--ci", type=int, choices=[90, 95], default=95, help="Confidence interval percentage (90 or 95)")
    parser.add_argument("--format", type=str, choices=["text", "json"], default="text", help="Output format")
    parser.add_argument("--interactive", action="store_true", help="Launch interactive CLI guided prompt")
    parser.add_argument("--benchmark", action="store_true", help="Execute clinical and AI benchmark test suites")
    parser.add_argument("--simulate-llm-gating", action="store_true", help="Run production AI two-tier triage simulation")

    args = parser.parse_args()

    if args.interactive:
        interactive_mode()
        return 0

    if args.benchmark or args.simulate_llm_gating:
        run_clinical_benchmarks()
        run_ai_benchmarks()
        return 0

    if args.gwh is not None and args.oio is not None:
        report = run_assessment(
            subject_id=args.id,
            t_gwh=args.gwh,
            t_oio=args.oio,
            age=args.age,
            confidence_level=args.ci,
        )
        if args.format == "json":
            print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
        else:
            report.print_text_report()
        return 0

    # Default if no arguments provided: print help and run benchmarks
    parser.print_help()
    print("\n[INFO] Menjalankan benchmark bawaan secara otomatis...\n")
    run_clinical_benchmarks()
    run_ai_benchmarks()
    return 0


if __name__ == "__main__":
    sys.exit(main())
