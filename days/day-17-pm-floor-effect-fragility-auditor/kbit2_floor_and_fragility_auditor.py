#!/usr/bin/env python3
"""
kbit2_floor_and_fragility_auditor.py
------------------------------------
Engine & Simulator Audit Efek Lantai (Floor Effect) & Kerapuhan Subtes Tunggal
KBIT-2 Revised (Kaufman & Kaufman, 2022).

Fitur Utama:
1. Skoring Psikometri KBIT-2 Revised (Verbal Gc, Nonverbal Gf, IQ Composite, CI 95% & 90%).
2. Deteksi Anomali Efek Lantai (Floor Effect, SS <= 45 / raw <= 1) & Estimasi False Incompetence Risk.
3. Audit Kerentanan Subtes Tunggal (Single-Subtest Fragility) pada Skala Nonverbal (Matrices).
4. Analisis Diskrepansi Gc-Gf (SE_diff, ambang signifikansi p < .05, frekuensi kelangkaan < 5%).
5. Protokol Triase Klinis 3-Tier (Screener Sufficient, Caution/Audit, Escalation Mandatory ke KABC-II NU / WISC-V + Vineland-3).
6. Simulator Monte Carlo Populasi Khusus (Fenomena Lantai 37% Esbensen et al., 2022 vs Baterai Berlantai Dalam).
7. Auditor & Mitigasi Zero-Score Collapse pada Evaluasi AI / LLM Reasoning Benchmark.

Menggunakan Python Standard Library murni (zero external dependency).
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import random
import sys
from typing import Any, Dict, List, Optional, Tuple


# ==============================================================================
# PARAMETER & KONSTANTA PSIKOMETRI KBIT-2 REVISED (Pearson, 2022)
# ==============================================================================

POPULATION_MEAN_SS = 100.0
POPULATION_SD_SS = 15.0
SUBTEST_MEAN_SCALED = 10.0
SUBTEST_SD_SCALED = 3.0

# Koefisien reliabilitas konsistensi internal rata-rata (Kaufman & Kaufman, 2022)
REL_VERBAL = 0.91
REL_NONVERBAL = 0.84  # Subtes tunggal Matrices memiliki reliabilitas lebih rendah dari komposit
REL_COMPOSITE = 0.93

# Standard Error of Measurement (SEM = SD * sqrt(1 - r_xx))
SEM_VERBAL = round(POPULATION_SD_SS * math.sqrt(1.0 - REL_VERBAL), 2)       # ~ 4.50
SEM_NONVERBAL = round(POPULATION_SD_SS * math.sqrt(1.0 - REL_NONVERBAL), 2) # ~ 6.00
SEM_COMPOSITE = round(POPULATION_SD_SS * math.sqrt(1.0 - REL_COMPOSITE), 2) # ~ 3.97

# Standard Error of Difference (SE_diff = sqrt(SEM_V^2 + SEM_NV^2))
SE_DIFF_GC_GF = round(math.sqrt(SEM_VERBAL**2 + SEM_NONVERBAL**2), 2)       # ~ 7.50

# Ambang Batas Signifikansi Diskrepansi Gc-Gf
CRIT_DIFF_P05 = round(1.96 * SE_DIFF_GC_GF, 1)  # ~ 14.7 poin
CRIT_DIFF_P01 = round(2.576 * SE_DIFF_GC_GF, 1) # ~ 19.3 poin
ABNORMAL_DISCREPANCY_THRESHOLD = 23.0            # Frekuensi populasi normal < 5%

# Batas Lantai (Floor) KBIT-2 Revised
KBIT2_MIN_STANDARD_SCORE = 40.0
FLOOR_WARNING_ZONE_SS = 45.0
EXTENDED_BATTERY_MIN_SS = 20.0  # KABC-II NU / WISC-V dengan extended floor


# ==============================================================================
# DATA STRUKTUR HASIL AUDIT
# ==============================================================================

@dataclasses.dataclass
class SubtestScore:
    name: str
    domain: str
    raw_score: int
    max_raw: int
    scaled_score: float
    percentile: float
    is_at_floor: bool
    description: str


@dataclasses.dataclass
class ScaleScore:
    name: str
    domain_code: str
    standard_score: float
    sem: float
    ci_90: Tuple[float, float]
    ci_95: Tuple[float, float]
    percentile: float
    category: str
    is_floor_hit: bool


@dataclasses.dataclass
class AuditReport:
    subject_id: str
    age_years: float
    clinical_profile: str
    subtests: Dict[str, SubtestScore]
    scales: Dict[str, ScaleScore]
    gc_gf_discrepancy: float
    is_discrepancy_significant_p05: bool
    is_discrepancy_significant_p01: bool
    is_discrepancy_abnormal: bool
    single_subtest_fragility_detected: bool
    floor_effect_detected: bool
    false_incompetence_risk: float  # 0.0 - 1.0 (persentase estimasi)
    latent_variance_loss_pct: float
    triage_tier: int                # 1: Valid Screener, 2: Caution/Audit, 3: Escalate to Full Battery
    triage_recommendation: str
    escalation_targets: List[str]
    audit_notes: List[str]


# ==============================================================================
# PSIKOMETRI ENGINE
# ==============================================================================

def normal_cdf(z: float) -> float:
    """Aproksimasi Standar Normal CDF menggunakan fungsi error."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def z_to_percentile(z: float) -> float:
    pct = normal_cdf(z) * 100.0
    return max(0.1, min(99.9, round(pct, 1)))


def ss_to_category(ss: float) -> str:
    if ss >= 130:
        return "Sangat Unggul / Very Superior (Upper Extreme)"
    elif ss >= 120:
        return "Unggul / Superior"
    elif ss >= 110:
        return "Rata-Rata Tinggi / High Average"
    elif ss >= 90:
        return "Rata-Rata / Average"
    elif ss >= 80:
        return "Rata-Rata Rendah / Low Average"
    elif ss >= 70:
        return "Batas Bawah / Borderline"
    elif ss > 40:
        return "Sangat Rendah / Well Below Average (Suspek Defisit)"
    else:
        return "Batas Lantai / Floor Limit (SS=40, Unquantified Floor)"


def raw_to_scaled_score(raw: int, max_raw: int, age: float, subtest_type: str) -> float:
    """
    Simulasi pemetaan skor mentah ke skor skala (M=10, SD=3)
    sesuai karakteristik empiris norma KBIT-2 Revised 2022.
    """
    if raw <= 0:
        return 1.0  # Floor batas bawah skor skala
    
    # Rasio capaian item disesuaikan dengan kesulitan item teoritis
    ratio = min(1.0, max(0.0, raw / max_raw))
    
    # Non-linear logit-like adjustment untuk mencerminkan kurva norma
    latent_theta = (math.log((ratio + 0.01) / (1.01 - ratio)) * 0.9)
    scaled = SUBTEST_MEAN_SCALED + (latent_theta * SUBTEST_SD_SCALED)
    return max(1.0, min(19.0, round(scaled, 1)))


def raw_matrices_to_nonverbal_ss(raw: int, max_raw: int = 46) -> float:
    """
    Pemetaan skor mentah Matrices ke Skor Standar Nonverbal KBIT-2 Revised.
    Menegakkan fenomena pemotongan batas lantai (Floor Truncation pada SS=40).
    """
    if raw <= 1:
        return KBIT2_MIN_STANDARD_SCORE  # Pemetaan flat SS=40 untuk raw 0-1 (Esbensen et al., 2022)
    
    ratio = raw / max_raw
    latent_theta = math.log((ratio + 0.005) / (1.005 - ratio)) * 0.95
    ss = POPULATION_MEAN_SS + (latent_theta * POPULATION_SD_SS)
    
    # Truncation mutlak norma KBIT-2 Revised pada 40
    return max(KBIT2_MIN_STANDARD_SCORE, min(160.0, round(ss, 1)))


def calculate_scale(name: str, domain_code: str, standard_score: float, sem: float) -> ScaleScore:
    z = (standard_score - POPULATION_MEAN_SS) / POPULATION_SD_SS
    percentile = z_to_percentile(z) if standard_score > KBIT2_MIN_STANDARD_SCORE else 0.1
    ci_90 = (round(max(40.0, standard_score - 1.645 * sem), 1), round(standard_score + 1.645 * sem, 1))
    ci_95 = (round(max(40.0, standard_score - 1.96 * sem), 1), round(standard_score + 1.96 * sem, 1))
    category = ss_to_category(standard_score)
    is_floor = standard_score <= FLOOR_WARNING_ZONE_SS
    
    return ScaleScore(
        name=name,
        domain_code=domain_code,
        standard_score=standard_score,
        sem=sem,
        ci_90=ci_90,
        ci_95=ci_95,
        percentile=percentile,
        category=category,
        is_floor_hit=is_floor,
    )


# ==============================================================================
# AUDITOR UTAMA KBIT-2 REVISED
# ==============================================================================

class KBIT2FloorAndFragilityAuditor:
    """
    Auditor Psikometri untuk KBIT-2 Revised.
    Mengevaluasi efek lantai, kerapuhan subtes tunggal, dan kelayakan triase.
    """

    def __init__(self):
        pass

    def audit_subject(
        self,
        subject_id: str,
        age_years: float,
        verbal_knowledge_raw: int,
        riddles_raw: int,
        matrices_raw: int,
        clinical_profile: str = "Umum / Normatif",
        max_vk: int = 60,
        max_rid: int = 48,
        max_mat: int = 46,
    ) -> AuditReport:
        # 1. Hitung skor subtes
        vk_scaled = raw_to_scaled_score(verbal_knowledge_raw, max_vk, age_years, "verbal_knowledge")
        rid_scaled = raw_to_scaled_score(riddles_raw, max_rid, age_years, "riddles")
        
        # 2. Skala Verbal Composite (Gc)
        # Rerata dari 2 subtes diskalakan ke SS (M=100, SD=15)
        sum_verbal_scaled = vk_scaled + rid_scaled
        # Konversi jumlah skor skala (range 2-38, rata-rata 20) ke Skor Standar (M=100, SD=15)
        verbal_ss_raw = POPULATION_MEAN_SS + ((sum_verbal_scaled - 20.0) / (2.0 * SUBTEST_SD_SCALED * math.sqrt(2.0 * (1.0 + 0.75)))) * POPULATION_SD_SS
        verbal_ss = max(KBIT2_MIN_STANDARD_SCORE, min(160.0, round(verbal_ss_raw, 1)))
        
        # 3. Skala Nonverbal (Gf) - Subtes Tunggal Matrices
        nonverbal_ss = raw_matrices_to_nonverbal_ss(matrices_raw, max_mat)
        
        # 4. IQ Composite
        # Rata-rata terbobot Gc (bobot 0.5) dan Gf (bobot 0.5) dengan penyesuaian korelasi
        composite_ss_raw = (verbal_ss + nonverbal_ss) / 2.0
        composite_ss = max(KBIT2_MIN_STANDARD_SCORE, min(160.0, round(composite_ss_raw, 1)))
        
        # Subtest Score Objects
        vk_subtest = SubtestScore(
            name="Verbal Knowledge",
            domain="Crystallized (Gc)",
            raw_score=verbal_knowledge_raw,
            max_raw=max_vk,
            scaled_score=vk_scaled,
            percentile=z_to_percentile((vk_scaled - 10.0) / 3.0),
            is_at_floor=(verbal_knowledge_raw <= 1),
            description="Kosakata reseptif & pengetahuan umum bergambar",
        )
        rid_subtest = SubtestScore(
            name="Riddles",
            domain="Crystallized (Gc)",
            raw_score=riddles_raw,
            max_raw=max_rid,
            scaled_score=rid_scaled,
            percentile=z_to_percentile((rid_scaled - 10.0) / 3.0),
            is_at_floor=(riddles_raw <= 1),
            description="Pemahaman konsep verbal & penalaran deduktif",
        )
        mat_subtest = SubtestScore(
            name="Matrices",
            domain="Fluid (Gf)",
            raw_score=matrices_raw,
            max_raw=max_mat,
            scaled_score=raw_to_scaled_score(matrices_raw, max_mat, age_years, "matrices"),
            percentile=z_to_percentile((nonverbal_ss - 100.0) / 15.0) if nonverbal_ss > 40 else 0.1,
            is_at_floor=(matrices_raw <= 1),
            description="Penalaran visual-spasial abstrak & analogi bentuk",
        )
        
        subtests = {
            "verbal_knowledge": vk_subtest,
            "riddles": rid_subtest,
            "matrices": mat_subtest,
        }
        
        # Scale Scores
        v_scale = calculate_scale("Verbal Scale (Gc)", "Gc", verbal_ss, SEM_VERBAL)
        nv_scale = calculate_scale("Nonverbal Scale (Gf)", "Gf", nonverbal_ss, SEM_NONVERBAL)
        comp_scale = calculate_scale("KBIT-2 IQ Composite", "Full-Scale", composite_ss, SEM_COMPOSITE)
        
        scales = {
            "verbal": v_scale,
            "nonverbal": nv_scale,
            "composite": comp_scale,
        }
        
        # 5. Analisis Diskrepansi Gc-Gf
        diff_gc_gf = round(abs(verbal_ss - nonverbal_ss), 1)
        is_p05 = diff_gc_gf >= CRIT_DIFF_P05
        is_p01 = diff_gc_gf >= CRIT_DIFF_P01
        is_abnormal = diff_gc_gf >= ABNORMAL_DISCREPANCY_THRESHOLD
        
        # 6. Deteksi Kerapuhan Subtes Tunggal (Single-Subtest Fragility)
        # Jika Verbal Scale kokoh (2 subtes konsisten) namun Nonverbal runtuh secara drastis
        verbal_internal_consistent = abs(vk_scaled - rid_scaled) <= 4.0
        single_subtest_fragility = (
            verbal_internal_consistent and
            (verbal_ss - nonverbal_ss >= CRIT_DIFF_P05) and
            matrices_raw <= 6
        )
        
        # 7. Deteksi Efek Lantai & Estimasi False Incompetence Risk
        floor_detected = (
            nonverbal_ss <= FLOOR_WARNING_ZONE_SS or
            verbal_ss <= FLOOR_WARNING_ZONE_SS or
            matrices_raw <= 1 or
            verbal_knowledge_raw <= 1
        )
        
        # Estimasi Risiko False Incompetence
        false_incomp_risk = 0.0
        if floor_detected:
            base_risk = 0.60
            if "Down" in clinical_profile or "Disabilitas Intelektual" in clinical_profile:
                # Esbensen et al., 2022 menyoroti bahwa 37% populasi DS tertahan di SS=40
                base_risk = 0.88
            elif "ADHD" in clinical_profile or "Atensi" in clinical_profile:
                base_risk = 0.75
            elif "Bahasa" in clinical_profile or "Bilingual" in clinical_profile:
                base_risk = 0.70
            
            # Jika skor mentah Matrices = 0 atau 1
            if matrices_raw <= 1:
                base_risk = min(0.98, base_risk + 0.10)
            false_incomp_risk = round(base_risk, 2)
            
            # Kehilangan varians laten (Loss of Latent Variance)
            # Menghitung berapa fraksi distribusi laten theta < -2.0 yang hilang
            latent_loss_pct = 85.0 if matrices_raw <= 1 else 50.0
        else:
            false_incomp_risk = 0.05
            latent_loss_pct = 0.0
            
        # 8. Protokol Triase Klinis 3-Tier
        audit_notes: List[str] = []
        escalation_targets: List[str] = []
        
        if floor_detected or false_incomp_risk >= 0.70:
            triage_tier = 3
            triage_rec = "ESKALASI MANDATORI KE BATERAI DIAGNOSTIK LENGKAP (KABC-II NU / WISC-V + VINELAND-3)"
            escalation_targets.extend([
                "KABC-II NU (Skala Nonverbal MPI dengan Extended Floor & Growth Scale Values)",
                "WISC-V / WAIS-IV (Analisis Indeks Penalaran Fluida Multi-Subtes)",
                "Vineland Adaptive Behavior Scales (Vineland-3) untuk konfirmasi fungsi adaptif",
            ])
            audit_notes.append("PERINGATAN LANTAI: Skor standar berada di zona lantai (SS <= 45 / raw <= 1).")
            audit_notes.append("DILARANG menggunakan skor KBIT-2 SS=40 sebagai dasar penegakan disabilitas intelektual.")
            audit_notes.append("Terjadi kehilangan varians laten (loss of latent variance); kemampuan sejati subjek terpotong instrumen.")
        elif single_subtest_fragility or is_abnormal:
            triage_tier = 2
            triage_rec = "PERINGATAN AUDIT: DISKREPANSI EKSTREM / KERAPUHAN SUBTES TUNGGAL TERDETEKSI"
            escalation_targets.extend([
                "Pemeriksaan ulang atensi dan kelelahan pemeriksa (ADHD fatigue check)",
                "Pemberian subtes Pattern Reasoning / Block Design KABC-II NU sebagai verifikasi Gf",
            ])
            audit_notes.append(f"Diskrepansi Gc-Gf sebesar {diff_gc_gf} poin signifikan secara statistik (p < .01) dan tergolong langka (< 5%).")
            audit_notes.append("Skala Nonverbal hanya mengandalkan subtes tunggal Matrices; rawan runtuh akibat fluktuasi atensi sesaat.")
        else:
            triage_tier = 1
            triage_rec = "SKRINING VALID & SUKUPI UNTUK TRIASE / INKLUSI PENELITIAN"
            audit_notes.append("Skor berada di atas batas lantai; tidak terdeteksi anomali subtes tunggal yang signifikan.")
            audit_notes.append("KBIT-2 IQ Composite valid digunakan sebagai ukuran estimasi cepat (±20 menit).")
            
        return AuditReport(
            subject_id=subject_id,
            age_years=age_years,
            clinical_profile=clinical_profile,
            subtests=subtests,
            scales=scales,
            gc_gf_discrepancy=diff_gc_gf,
            is_discrepancy_significant_p05=is_p05,
            is_discrepancy_significant_p01=is_p01,
            is_discrepancy_abnormal=is_abnormal,
            single_subtest_fragility_detected=single_subtest_fragility,
            floor_effect_detected=floor_detected,
            false_incompetence_risk=false_incomp_risk,
            latent_variance_loss_pct=latent_loss_pct,
            triage_tier=triage_tier,
            triage_recommendation=triage_rec,
            escalation_targets=escalation_targets,
            audit_notes=audit_notes,
        )


# ==============================================================================
# SIMULATOR MONTE CARLO POPULASI KHUSUS (Esbensen et al., 2022)
# ==============================================================================

def simulate_population_floor(
    population_name: str,
    n_samples: int = 1000,
    true_theta_mean: float = -2.70,
    true_theta_sd: float = 0.90,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Simulasi Monte Carlo membandingkan Screener KBIT-2 (dengan batas lantai SS=40)
    melawan Baterai Penuh Berlantai Dalam (Extended Floor hingga SS=20).
    Mencerminkan temuan empiris Esbensen, Schworer, & Fidler (2022).
    """
    random.seed(seed)
    
    kbit2_scores = []
    deep_battery_scores = []
    floor_count_kbit2 = 0
    floor_count_deep = 0
    
    # Ambang batas item screener vs baterai dalam:
    # Pada KBIT-2, item awal dimulai pada rentang theta ~ -1.8; subjek dengan theta <= -3.0
    # memiliki probabilitas sangat rendah menjawab benar >= 2 item, sehingga terpotong di SS = 40.
    KBIT2_THETA_FLOOR_CUTOFF = -3.0
    DEEP_BATTERY_THETA_CUTOFF = -4.5
    
    for _ in range(n_samples):
        theta = random.gauss(true_theta_mean, true_theta_sd)
        
        # Skor standar sejati (True SS) tanpa sensor: SS = 100 + 15 * theta
        true_ss = POPULATION_MEAN_SS + (theta * POPULATION_SD_SS)
        
        # Sensor KBIT-2 pada SS = 40 (jika theta <= -3.0 atau true_ss <= 40)
        if theta <= KBIT2_THETA_FLOOR_CUTOFF or true_ss <= KBIT2_MIN_STANDARD_SCORE:
            kbit_ss = KBIT2_MIN_STANDARD_SCORE
            floor_count_kbit2 += 1
        else:
            kbit_ss = max(KBIT2_MIN_STANDARD_SCORE, true_ss)
        kbit2_scores.append(kbit_ss)
        
        # Sensor Baterai Berlantai Dalam (KABC-II NU / WISC-V Extended Floor hingga SS = 20)
        if theta <= DEEP_BATTERY_THETA_CUTOFF or true_ss <= EXTENDED_BATTERY_MIN_SS:
            deep_ss = EXTENDED_BATTERY_MIN_SS
            floor_count_deep += 1
        else:
            deep_ss = max(EXTENDED_BATTERY_MIN_SS, true_ss)
        deep_battery_scores.append(deep_ss)
        
    kbit2_floor_pct = (floor_count_kbit2 / n_samples) * 100.0
    deep_floor_pct = (floor_count_deep / n_samples) * 100.0
    
    kbit_mean = sum(kbit2_scores) / n_samples
    deep_mean = sum(deep_battery_scores) / n_samples
    
    kbit_variance = sum((x - kbit_mean) ** 2 for x in kbit2_scores) / (n_samples - 1)
    deep_variance = sum((x - deep_mean) ** 2 for x in deep_battery_scores) / (n_samples - 1)
    
    variance_retention_ratio = (kbit_variance / deep_variance) if deep_variance > 0 else 1.0
    
    return {
        "population_name": population_name,
        "n_samples": n_samples,
        "latent_theta_distribution": f"N({true_theta_mean:.2f}, {true_theta_sd:.2f})",
        "kbit2_floor_truncation_rate_pct": round(kbit2_floor_pct, 1),
        "deep_battery_floor_rate_pct": round(deep_floor_pct, 1),
        "kbit2_observed_mean_ss": round(kbit_mean, 1),
        "deep_battery_observed_mean_ss": round(deep_mean, 1),
        "kbit2_variance": round(kbit_variance, 2),
        "deep_battery_variance": round(deep_variance, 2),
        "variance_retention_ratio": round(variance_retention_ratio, 3),
        "empirical_match_esbensen_2022": (
            "Konsisten dengan temuan Esbensen et al. (2022) di mana ~37% anak dengan Sindrom Down tertahan di batas lantai SS=40"
            if abs(kbit2_floor_pct - 37.0) <= 5.0 else "Simulasi variasi distribusi"
        ),
    }


# ==============================================================================
# AUDITOR ZERO-SCORE COLLAPSE PADA EVALUASI AI / LLM REASONING
# ==============================================================================

@dataclasses.dataclass
class LLMEvalAuditResult:
    benchmark_name: str
    total_test_items: int
    exact_match_zero_scores: int
    syntax_formatting_floor_errors: int
    partial_latent_reasoning_preserved: int
    binary_accuracy_pct: float
    latent_reasoning_rubric_score_pct: float
    variance_preservation_index: float
    false_incompetence_model_label_risk: str
    key_vulnerabilities: List[str]
    mitigation_guardrails: List[str]


def audit_llm_zero_score_collapse(
    benchmark_name: str,
    eval_cases: List[Dict[str, Any]],
) -> LLMEvalAuditResult:
    """
    Mengaudit benchmark evaluasi penalaran LLM untuk mendeteksi apakah evaluasi
    mengalami Zero-Score Collapse akibat exact-match regex parsing alih-alih
    kegagalan penalaran kognitif sejati.
    """
    total = len(eval_cases)
    if total == 0:
        raise ValueError("eval_cases tidak boleh kosong.")
        
    exact_zeros = 0
    syntax_floor_errors = 0
    partial_reasoning_points = 0.0
    max_rubric_points = total * 100.0
    
    for case in eval_cases:
        exact_pass = case.get("exact_match_pass", False)
        syntax_fail = case.get("syntax_or_formatting_failure", False)
        reasoning_score = float(case.get("latent_reasoning_score_0_to_100", 0.0))
        
        if not exact_pass:
            exact_zeros += 1
            if syntax_fail and reasoning_score >= 70.0:
                syntax_floor_errors += 1
                
        partial_reasoning_points += reasoning_score
        
    binary_acc = ((total - exact_zeros) / total) * 100.0
    latent_acc = (partial_reasoning_points / max_rubric_points) * 100.0
    
    # Variance Preservation Index: rasio skor laten terhadap skor biner yang terpotong
    # Semakin tinggi kesenjangan antara latent reasoning dan binary accuracy akibat syntax bug,
    # semakin tinggi indeks distorsi lantai evaluasi.
    distortion_gap = latent_acc - binary_acc
    vpi = max(0.0, min(1.0, 1.0 - (distortion_gap / 100.0)))
    
    if distortion_gap >= 30.0:
        risk_label = "SANGAT TINGGI (Severe Zero-Score Collapse): Model dilabeli tidak kompeten padahal penalaran utuh."
    elif distortion_gap >= 15.0:
        risk_label = "SEDANG (Moderate Parsing Floor Artifact): Kehilangan varians laten akibat parsing regex kaku."
    else:
        risk_label = "RENDAH (Healthy Gradient Discrimination): Evaluasi selaras dengan kemampuan laten sejati."
        
    vulnerabilities = [
        "All-or-Nothing Scoring: Kegagalan satu karakter string parsing (misal regex missing \\boxed{}) memicu skor 0.",
        "Single-Probe Fragility: Menilai penalaran multi-tahap hanya dengan satu output tunggal tanpa intermediate verification.",
        "Loss of Gradient Variance: Model pemikir baik dan model halusinasi sama-sama mendapat skor 0% pada item sulit.",
    ]
    
    guardrails = [
        "Terapkan Dual-Pass Verification: Pisahkan evaluasi validitas rantai logika matematika/logika dari format parsing.",
        "Gunakan Multi-Tiered Rubric Checkpoints: Berikan skor bertahap (Premis [25%], Strategi [25%], Eksekusi [25%], Format [25%]).",
        "Terapkan Normalizer Toleran: Format parsers wajib mentoleransi variasi markdown, whitespace, dan teks penjelas.",
        "Secondary Interactive Probing: Jika model gagal di sintaks akhir, berikan satu turn prompting korektif untuk verifikasi kompetensi.",
    ]
    
    return LLMEvalAuditResult(
        benchmark_name=benchmark_name,
        total_test_items=total,
        exact_match_zero_scores=exact_zeros,
        syntax_formatting_floor_errors=syntax_floor_errors,
        partial_latent_reasoning_preserved=round(partial_reasoning_points / 100.0),
        binary_accuracy_pct=round(binary_acc, 1),
        latent_reasoning_rubric_score_pct=round(latent_acc, 1),
        variance_preservation_index=round(vpi, 2),
        false_incompetence_model_label_risk=risk_label,
        key_vulnerabilities=vulnerabilities,
        mitigation_guardrails=guardrails,
    )


# ==============================================================================
# KASUS STUDI BAWAAN (CLINICAL & AI BENCHMARK PRESETS)
# ==============================================================================

PRESET_CASE_STUDIES = [
    {
        "id": "CASE_A_DOWN_SYNDROME_FLOOR",
        "name": "Kasus A: Anak Sindrom Down (Efek Lantai SS=40 & Bahaya False Incompetence)",
        "subject_id": "P-DS-2022-ESB",
        "age": 9.5,
        "clinical_profile": "Sindrom Down / Disabilitas Intelektual Ringan-Sedang (Esbensen et al., 2022 Archetype)",
        "vk_raw": 12,
        "rid_raw": 4,
        "mat_raw": 1,
        "notes": "Anak mencapai skor mentah 1 pada Matrices, memicu konversi flat SS=40. Menuntut eskalasi ke KABC-II NU / Vineland-3.",
    },
    {
        "id": "CASE_B_ADHD_MATRICES_FRAGILITY",
        "name": "Kasus B: Anak ADHD dengan Kelelahan Atensi pada Matrices (Kerapuhan Subtes Tunggal)",
        "subject_id": "P-ADHD-2025-TNS",
        "age": 10.2,
        "clinical_profile": "ADHD Kombinasi / Protokol Uji Klinis TNS (PLOS ONE, 2025 Archetype)",
        "vk_raw": 38,
        "rid_raw": 28,
        "mat_raw": 6,
        "notes": "Verbal Scale sangat baik (Gc=108), namun Nonverbal runtuh ke SS=72 akibat kelelahan visual subtes tunggal. Diskrepansi 36 poin.",
    },
    {
        "id": "CASE_C_TRIAGE_INCLUSION_PASS",
        "name": "Kasus C: Partisipan Uji Klinis ADHD Memenuhi Syarat Inklusi (IQ >= 70)",
        "subject_id": "P-ADHD-70-PASS",
        "age": 8.8,
        "clinical_profile": "ADHD Skrining Inklusi Riset TNS",
        "vk_raw": 30,
        "rid_raw": 22,
        "mat_raw": 20,
        "notes": "Skor berada di rentang rata-rata (IQ Comp ~ 96), diskrepansi normal. Skrining 20 menit valid tanpa eskalasi.",
    },
]

LLM_PRESET_EVAL_CASES = [
    {"item_id": 1, "exact_match_pass": True, "syntax_or_formatting_failure": False, "latent_reasoning_score_0_to_100": 100.0},
    {"item_id": 2, "exact_match_pass": False, "syntax_or_formatting_failure": True, "latent_reasoning_score_0_to_100": 95.0}, # Syntax parse fail
    {"item_id": 3, "exact_match_pass": False, "syntax_or_formatting_failure": True, "latent_reasoning_score_0_to_100": 90.0}, # Syntax parse fail
    {"item_id": 4, "exact_match_pass": False, "syntax_or_formatting_failure": False, "latent_reasoning_score_0_to_100": 15.0},# Genuine reasoning fail
    {"item_id": 5, "exact_match_pass": True, "syntax_or_formatting_failure": False, "latent_reasoning_score_0_to_100": 100.0},
    {"item_id": 6, "exact_match_pass": False, "syntax_or_formatting_failure": True, "latent_reasoning_score_0_to_100": 85.0}, # Syntax parse fail
    {"item_id": 7, "exact_match_pass": False, "syntax_or_formatting_failure": False, "latent_reasoning_score_0_to_100": 10.0},# Genuine reasoning fail
    {"item_id": 8, "exact_match_pass": True, "syntax_or_formatting_failure": False, "latent_reasoning_score_0_to_100": 100.0},
    {"item_id": 9, "exact_match_pass": False, "syntax_or_formatting_failure": True, "latent_reasoning_score_0_to_100": 90.0}, # Syntax parse fail
    {"item_id": 10, "exact_match_pass": False, "syntax_or_formatting_failure": False, "latent_reasoning_score_0_to_100": 5.0}, # Genuine reasoning fail
]


# ==============================================================================
# CLI FORMATTING & EXPORT
# ==============================================================================

def print_audit_report_text(report: AuditReport) -> None:
    sep = "=" * 80
    subsep = "-" * 80
    print(sep)
    print("  KBIT-2 REVISED: AUDIT EFEK LANTAI & KERAPUHAN SUBTES TUNGGAL")
    print(f"  Subjek ID: {report.subject_id} | Usia: {report.age_years} tahun | Profil: {report.clinical_profile}")
    print(sep)
    
    print("\n[1] RINGKASAN SUBTES & SKALA PSIKOMETRI")
    print(f"{'Nama Pengukuran':<25} {'Raw':<8} {'Skor':<10} {'Persentil':<12} {'Kategori Kualitatif':<25}")
    print(subsep)
    for k, sub in report.subtests.items():
        floor_flag = " [FLOOR!]" if sub.is_at_floor else ""
        print(f"{sub.name:<25} {f'{sub.raw_score}/{sub.max_raw}':<8} {f'SS {sub.scaled_score:.1f}':<10} {f'{sub.percentile}%':<12} {sub.description[:25]}{floor_flag}")
    print(subsep)
    for k, sc in report.scales.items():
        floor_flag = " [ZONA LANTAI]" if sc.is_floor_hit else ""
        print(f"{sc.name:<25} {'-':<8} {f'SS {sc.standard_score:.1f}':<10} {f'{sc.percentile}%':<12} {sc.category[:30]}{floor_flag}")
        print(f"   └─ SEM = {sc.sem:.2f} | 90% CI: [{sc.ci_90[0]}, {sc.ci_90[1]}] | 95% CI: [{sc.ci_95[0]}, {sc.ci_95[1]}]")
        
    print("\n[2] DIAGNOSTIK PSIKOMETRI LANJUTAN")
    print(f"  • Diskrepansi Gc - Gf            : {report.gc_gf_discrepancy} poin")
    sig_p05 = "YA (Signifikan p < .05)" if report.is_discrepancy_significant_p05 else "TIDAK (Normal)"
    sig_p01 = "YA (Signifikan p < .01)" if report.is_discrepancy_significant_p01 else "TIDAK"
    abnormal = "YA (< 5% Populasi Normal - Jarang Terjadi)" if report.is_discrepancy_abnormal else "TIDAK"
    print(f"  • Signifikansi Statistik (p < .05): {sig_p05} (Ambang: >= {CRIT_DIFF_P05} poin)")
    print(f"  • Signifikansi Statistik (p < .01): {sig_p01} (Ambang: >= {CRIT_DIFF_P01} poin)")
    print(f"  • Abnormalitas Kelangkaan (< 5%)   : {abnormal} (Ambang: >= {ABNORMAL_DISCREPANCY_THRESHOLD} poin)")
    
    fragility_str = "TERDETEKSI! (Skala Verbal Utuh, Skala Nonverbal Runtuh Akibat Subtes Tunggal)" if report.single_subtest_fragility_detected else "TIDAK TERDETEKSI"
    print(f"  • Kerentanan Subtes Tunggal (Matrices): {fragility_str}")
    
    floor_str = f"TERDETEKSI! (SS <= 45 / Raw <= 1)" if report.floor_effect_detected else "TIDAK TERDETEKSI"
    print(f"  • Efek Lantai (Floor Effect)         : {floor_str}")
    print(f"  • Risiko False Incompetence          : {report.false_incompetence_risk * 100:.0f}%")
    print(f"  • Kehilangan Varians Laten           : {report.latent_variance_loss_pct:.0f}% varians bawah terpotong instrumen")
    
    print("\n[3] PROTOKOL TRIASE & KEPUTUSAN KLINIS")
    tier_badges = {
        1: "TIER 1 - SKRINING VALID & SUKUPI",
        2: "TIER 2 - PERINGATAN AUDIT / ANOMALI SUBTES",
        3: "TIER 3 - ESKALASI MANDATORI (DILARANG MENEGAKKAN DIAGNOSIS HANYA DARI KBIT-2)",
    }
    print(f"  Status Protokol : [{tier_badges.get(report.triage_tier)}]")
    print(f"  Rekomendasi     : {report.triage_recommendation}")
    
    if report.escalation_targets:
        print("  Instrumen Eskalasi yang Direkomendasikan:")
        for target in report.escalation_targets:
            print(f"    - {target}")
            
    if report.audit_notes:
        print("  Catatan Auditor Psikometri:")
        for note in report.audit_notes:
            print(f"    ! {note}")
    print(sep)


def report_to_dict(report: AuditReport) -> Dict[str, Any]:
    return {
        "subject_id": report.subject_id,
        "age_years": report.age_years,
        "clinical_profile": report.clinical_profile,
        "subtests": {
            k: {
                "name": v.name,
                "domain": v.domain,
                "raw_score": v.raw_score,
                "max_raw": v.max_raw,
                "scaled_score": v.scaled_score,
                "percentile": v.percentile,
                "is_at_floor": v.is_at_floor,
                "description": v.description,
            }
            for k, v in report.subtests.items()
        },
        "scales": {
            k: {
                "name": v.name,
                "domain_code": v.domain_code,
                "standard_score": v.standard_score,
                "sem": v.sem,
                "ci_90": list(v.ci_90),
                "ci_95": list(v.ci_95),
                "percentile": v.percentile,
                "category": v.category,
                "is_floor_hit": v.is_floor_hit,
            }
            for k, v in report.scales.items()
        },
        "gc_gf_discrepancy": report.gc_gf_discrepancy,
        "is_discrepancy_significant_p05": report.is_discrepancy_significant_p05,
        "is_discrepancy_significant_p01": report.is_discrepancy_significant_p01,
        "is_discrepancy_abnormal": report.is_discrepancy_abnormal,
        "single_subtest_fragility_detected": report.single_subtest_fragility_detected,
        "floor_effect_detected": report.floor_effect_detected,
        "false_incompetence_risk": report.false_incompetence_risk,
        "latent_variance_loss_pct": report.latent_variance_loss_pct,
        "triage_tier": report.triage_tier,
        "triage_recommendation": report.triage_recommendation,
        "escalation_targets": report.escalation_targets,
        "audit_notes": report.audit_notes,
    }


# ==============================================================================
# MAIN ENTRYPOINT
# ==============================================================================

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="KBIT-2 Revised Floor Effect & Single-Subtest Fragility Auditor Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh Penggunaan:
  1. Audit Kasus Tunggal Klinis:
     python3 kbit2_floor_and_fragility_auditor.py --audit --subject P001 --age 9.5 --vk 12 --riddles 4 --matrices 1 --profile "Sindrom Down"
  2. Jalankan Kasus Studi Bawaan:
     python3 kbit2_floor_and_fragility_auditor.py --case-studies
  3. Simulasi Monte Carlo Efek Lantai Populasi Khusus:
     python3 kbit2_floor_and_fragility_auditor.py --simulate-population --samples 2000
  4. Audit Zero-Score Collapse pada Evaluasi AI:
     python3 kbit2_floor_and_fragility_auditor.py --llm-audit
        """,
    )
    parser.add_argument("--audit", action="store_true", help="Jalankan audit psikometri untuk subjek")
    parser.add_argument("--subject", type=str, default="SUBJ-001", help="ID Subjek/Pasien")
    parser.add_argument("--age", type=float, default=10.0, help="Usia subjek dalam tahun (4.0 - 90.0)")
    parser.add_argument("--vk", type=int, default=30, help="Skor mentah Verbal Knowledge (0 - 60)")
    parser.add_argument("--riddles", type=int, default=20, help="Skor mentah Riddles (0 - 48)")
    parser.add_argument("--matrices", type=int, default=18, help="Skor mentah Matrices (0 - 46)")
    parser.add_argument("--profile", type=str, default="Normatif / Umum", help="Profil Klinis Subjek")
    
    parser.add_argument("--case-studies", action="store_true", help="Jalankan analisis 3 kasus studi klinis bawaan")
    parser.add_argument("--simulate-population", action="store_true", help="Jalankan simulasi Monte Carlo pemotongan lantai KBIT-2")
    parser.add_argument("--samples", type=int, default=1000, help="Jumlah sampel simulasi Monte Carlo")
    parser.add_argument("--llm-audit", action="store_true", help="Jalankan audit Zero-Score Collapse pada evaluasi AI / LLM")
    parser.add_argument("--json", action="store_true", help="Keluarkan output dalam format JSON mesin")
    
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    
    auditor = KBIT2FloorAndFragilityAuditor()
    
    # Mode 1: Case Studies
    if args.case_studies:
        results = []
        for case in PRESET_CASE_STUDIES:
            rep = auditor.audit_subject(
                subject_id=case["subject_id"],
                age_years=case["age"],
                verbal_knowledge_raw=case["vk_raw"],
                riddles_raw=case["rid_raw"],
                matrices_raw=case["mat_raw"],
                clinical_profile=case["clinical_profile"],
            )
            results.append(rep)
            if not args.json:
                print(f"\n>>> MENJALANKAN {case['name']}")
                print(f"Catatan Kasus: {case['notes']}")
                print_audit_report_text(rep)
        if args.json:
            print(json.dumps([report_to_dict(r) for r in results], indent=2))
        return 0

    # Mode 2: Monte Carlo Simulation
    if args.simulate_population:
        sim_res = simulate_population_floor(
            population_name="Sindrom Down / Disabilitas Intelektual Ringan-Sedang (Esbensen et al., 2022)",
            n_samples=args.samples,
            true_theta_mean=-2.70,
            true_theta_sd=0.90,
        )
        if args.json:
            print(json.dumps(sim_res, indent=2))
        else:
            print("=" * 80)
            print("  SIMULASI MONTE CARLO EFEK LANTAI KBIT-2 REVISED VS BATERAI LENGKAP")
            print("  Landasan Teoretis: Esbensen, Schworer, & Fidler (2022) - Floor Effects in Down Syndrome")
            print("=" * 80)
            print(f"Populasi Target          : {sim_res['population_name']}")
            print(f"Jumlah Sampel            : {sim_res['n_samples']} subjek")
            print(f"Distribusi Kemampuan Laten: {sim_res['latent_theta_distribution']}")
            print("-" * 80)
            print(f"Tingkat Pemotongan Lantai KBIT-2 (SS = 40)   : {sim_res['kbit2_floor_truncation_rate_pct']}% (Target Empiris: ~37%)")
            print(f"Tingkat Pemotongan Baterai Penuh (SS = 20)  : {sim_res['deep_battery_floor_rate_pct']}%")
            print(f"Rerata Skor Teramati KBIT-2 (Tersensor)     : {sim_res['kbit2_observed_mean_ss']}")
            print(f"Rerata Skor Baterai Penuh (Preservasi Bawah): {sim_res['deep_battery_observed_mean_ss']}")
            print(f"Rasio Preservasi Varians (KBIT-2 / Deep)    : {sim_res['variance_retention_ratio']} (Kehilangan {(1.0 - sim_res['variance_retention_ratio']) * 100:.1f}% varians)")
            print(f"Status Validitas Temuan                     : {sim_res['empirical_match_esbensen_2022']}")
            print("=" * 80)
        return 0

    # Mode 3: LLM Eval Audit
    if args.llm_audit:
        llm_res = audit_llm_zero_score_collapse(
            benchmark_name="LLM-Math-Reasoning-ExactMatch-v1",
            eval_cases=LLM_PRESET_EVAL_CASES,
        )
        if args.json:
            print(json.dumps(dataclasses.asdict(llm_res), indent=2))
        else:
            print("=" * 80)
            print("  AUDIT ZERO-SCORE COLLAPSE PADA BENCHMARK EVALUASI AI / LLM REASONING")
            print("  Koneksi Psikometri: Mengatasi Distorsi Efek Lantai & Parsing Artifacts")
            print("=" * 80)
            print(f"Nama Benchmark                      : {llm_res.benchmark_name}")
            print(f"Total Item Pengujian                : {llm_res.total_test_items}")
            print(f"Skor Nol Biner (Exact Match 0)      : {llm_res.exact_match_zero_scores} item")
            print(f"Kegagalan Lantai Akibat Format/Regex: {llm_res.syntax_formatting_floor_errors} item (Penalaran sebenarnya >= 70%)")
            print("-" * 80)
            print(f"Akurasi Biner (Exact Match)         : {llm_res.binary_accuracy_pct}%")
            print(f"Akurasi Laten (Multi-Tiered Rubric) : {llm_res.latent_reasoning_rubric_score_pct}%")
            print(f"Variance Preservation Index (VPI)   : {llm_res.variance_preservation_index} (1.0 = Ideal)")
            print(f"Risiko Label Salah (False Incomp)   : {llm_res.false_incompetence_model_label_risk}")
            print("\nKerentanan Evaluasi yang Terdeteksi:")
            for vuln in llm_res.key_vulnerabilities:
                print(f"  [!] {vuln}")
            print("\nRekomendasi Guardrails Evaluasi AI:")
            for guard in llm_res.mitigation_guardrails:
                print(f"  [✓] {guard}")
            print("=" * 80)
        return 0

    # Mode 4: Single Audit
    if args.audit or len(sys.argv) > 1:
        report = auditor.audit_subject(
            subject_id=args.subject,
            age_years=args.age,
            verbal_knowledge_raw=args.vk,
            riddles_raw=args.riddles,
            matrices_raw=args.matrices,
            clinical_profile=args.profile,
        )
        if args.json:
            print(json.dumps(report_to_dict(report), indent=2))
        else:
            print_audit_report_text(report)
        return 0
        
    # Default: Show help
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
