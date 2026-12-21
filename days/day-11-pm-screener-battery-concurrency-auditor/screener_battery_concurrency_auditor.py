#!/usr/bin/env python3
"""
Cognitive Screener vs Full Battery Concurrency Auditor (Uluç & Öktem, 2023)
--------------------------------------------------------------------------
A dual psychometric and AI evaluation engine for auditing concurrent validity,
quantifying systematic score inflation (Glass's Delta), computing the Standard
Error of Difference (SE_diff), detecting Executive Friction / State-Tax drag,
and executing a Two-Tier MLOps Benchmark Gating Pipeline.

Author: Rafa Ghassan & Antigravity (Psych Learning Lab)
Date: 2026-12-21 (Day 11 Evening Slot)
Course: KBIT-2 Revised (Psikometri & Asesmen Kognitif)
License: MIT
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import asdict, dataclass, field
from enum import Enum
import json
import math
import random
import sys
from typing import Any, Dict, List, Optional, Tuple


# --- Normative & Empirical Constants (Uluç & Öktem, 2023) ---
EMPIRICAL_KBIT_MEAN = 98.58
EMPIRICAL_KBIT_SD = 10.83
EMPIRICAL_KBIT_REL = 0.93

EMPIRICAL_WISC_MEAN = 89.56
EMPIRICAL_WISC_SD = 14.74
EMPIRICAL_WISC_REL = 0.97

EMPIRICAL_CONCURRENT_R = 0.64
EMPIRICAL_PAIRED_T = 8.20
EMPIRICAL_GLASSS_DELTA = 0.634
EMPIRICAL_COHENS_D = 0.723

# Multiple regression empirical coefficients from Uluç & Öktem (2023)
# Predictors of KBIT Verbal (SZ): R = 0.67, R2 = 0.45
BETA_VOCABULARY = 0.32
BETA_SIMILARITIES = 0.23

# Predictors of KBIT Non-verbal (SOZ): R = 0.61, R2 = 0.37
BETA_MATRIX = 0.35
BETA_BLOCK_DESIGN = 0.19


class AuditVerdict(str, Enum):
    PASSED_CONGRUENT = "PASSED_CONGRUENT"
    SYSTEMATIC_INFLATION_WARNING = "SYSTEMATIC_INFLATION_WARNING"
    CRITICAL_CONTAMINATION_OR_OVERCLAIM = "CRITICAL_CONTAMINATION_OR_OVERCLAIM"
    ATYPICAL_DEFICIT = "ATYPICAL_DEFICIT"
    REJECTED_TIER1 = "REJECTED_TIER1"


@dataclass
class PsychometricProfile:
    id: str
    label: str
    screener_score: float  # e.g., KBIT-2 Composite or Fast AI Proxy Score (0-100 or IQ 40-160)
    battery_score: float   # e.g., WISC-IV FSIQ or Frontier Comprehensive Battery Score
    scale_type: str = "IQ_SCALE"  # "IQ_SCALE" (Mean 100, SD 15) or "PERCENTAGE_SCALE" (0-100)
    # Optional sub-index scores for WISC-IV / Comprehensive Battery:
    vci: Optional[float] = None  # Verbal Comprehension Index (Gc)
    pri: Optional[float] = None  # Perceptual Reasoning Index (Gf/Gv)
    wmi: Optional[float] = None  # Working Memory Index (Gsm)
    psi: Optional[float] = None  # Processing Speed Index (Gs)
    # Subtest scaled scores (Mean 10, SD 3) if available:
    vocabulary: Optional[float] = None
    similarities: Optional[float] = None
    matrix_reasoning: Optional[float] = None
    block_design: Optional[float] = None
    notes: str = ""


@dataclass
class DiscrepancyMetrics:
    score_difference: float
    glass_delta: float
    cohens_d: float
    sem_screener: float
    sem_battery: float
    se_diff: float
    critical_val_95: float
    critical_val_99: float
    z_discrepancy: float
    predicted_battery_score: float
    regression_residual: float
    executive_drag: Optional[float]
    is_statistically_significant_95: bool
    is_statistically_significant_99: bool
    verdict: AuditVerdict
    explanation: str


@dataclass
class AuditReport:
    profile: PsychometricProfile
    metrics: DiscrepancyMetrics
    two_tier_gate_status: str
    recommendations: List[str]


def calculate_sem(sd: float, reliability: float) -> float:
    """Calculate Standard Error of Measurement: SEM = SD * sqrt(1 - r)."""
    rel = max(0.0, min(0.999, reliability))
    return sd * math.sqrt(1.0 - rel)


def calculate_se_diff(sem1: float, sem2: float) -> float:
    """Calculate Standard Error of Difference: SE_diff = sqrt(SEM1^2 + SEM2^2)."""
    return math.sqrt(sem1**2 + sem2**2)


def predict_battery_score(
    screener_score: float,
    mean_screener: float = EMPIRICAL_KBIT_MEAN,
    sd_screener: float = EMPIRICAL_KBIT_SD,
    mean_battery: float = EMPIRICAL_WISC_MEAN,
    sd_battery: float = EMPIRICAL_WISC_SD,
    r_concurrent: float = EMPIRICAL_CONCURRENT_R,
) -> float:
    """
    Predict Full Battery score from Screener score using empirical linear regression:
    Y' = M_Y + r * (SD_Y / SD_X) * (X - M_X)
    """
    b = r_concurrent * (sd_battery / sd_screener)
    a = mean_battery - (b * mean_screener)
    return round((b * screener_score) + a, 2)


def calculate_executive_drag(
    vci: Optional[float],
    pri: Optional[float],
    wmi: Optional[float],
    psi: Optional[float],
) -> Optional[float]:
    """
    Calculate Executive Friction / Cognitive Drag:
    Core Cognitive Index (CCI) = (VCI + PRI) / 2
    Executive Tax Index (ETI)   = (WMI + PSI) / 2
    Executive Drag = CCI - ETI
    """
    if vci is None or pri is None or wmi is None or psi is None:
        return None
    cci = (vci + pri) / 2.0
    eti = (wmi + psi) / 2.0
    return round(cci - eti, 2)


def audit_profile(
    profile: PsychometricProfile,
    mean_screener: Optional[float] = None,
    sd_screener: Optional[float] = None,
    rel_screener: Optional[float] = None,
    mean_battery: Optional[float] = None,
    sd_battery: Optional[float] = None,
    rel_battery: Optional[float] = None,
    r_concurrent: float = EMPIRICAL_CONCURRENT_R,
) -> AuditReport:
    """
    Conduct a full psychometric & statistical discrepancy audit on a profile.
    """
    is_iq = profile.scale_type == "IQ_SCALE"

    # Set distribution parameters
    if is_iq:
        m_s = mean_screener if mean_screener is not None else EMPIRICAL_KBIT_MEAN
        s_s = sd_screener if sd_screener is not None else EMPIRICAL_KBIT_SD
        r_s = rel_screener if rel_screener is not None else EMPIRICAL_KBIT_REL

        m_b = mean_battery if mean_battery is not None else EMPIRICAL_WISC_MEAN
        s_b = sd_battery if sd_battery is not None else EMPIRICAL_WISC_SD
        r_b = rel_battery if rel_battery is not None else EMPIRICAL_WISC_REL
    else:
        # Standard percentage / normalized AI benchmark scale (Mean 70, SD 15)
        m_s = mean_screener if mean_screener is not None else 70.0
        s_s = sd_screener if sd_screener is not None else 15.0
        r_s = rel_screener if rel_screener is not None else 0.85

        m_b = mean_battery if mean_battery is not None else 60.0
        s_b = sd_battery if sd_battery is not None else 20.0
        r_b = rel_battery if rel_battery is not None else 0.95

    # Point difference (Screener minus Battery)
    diff = round(profile.screener_score - profile.battery_score, 2)

    # Glass's Delta (uses SD of control/gold-standard battery)
    glass_delta = round(diff / s_b, 3)

    # Pooled Cohen's d
    sd_pooled = math.sqrt((s_s**2 + s_b**2) / 2.0)
    cohens_d = round(diff / sd_pooled, 3)

    # SEM and SE_diff
    sem_s = calculate_sem(s_s, r_s)
    sem_b = calculate_sem(s_b, r_b)
    se_diff = calculate_se_diff(sem_s, sem_b)

    # Critical values
    crit_95 = round(1.96 * se_diff, 2)
    crit_99 = round(2.58 * se_diff, 2)

    # Standardized discrepancy z-score
    z_disc = round(diff / se_diff, 2)

    # Regression predicted battery score
    pred_battery = predict_battery_score(
        profile.screener_score,
        mean_screener=m_s,
        sd_screener=s_s,
        mean_battery=m_b,
        sd_battery=s_b,
        r_concurrent=r_concurrent,
    )
    reg_residual = round(profile.battery_score - pred_battery, 2)

    # Executive drag calculation
    exec_drag = calculate_executive_drag(profile.vci, profile.pri, profile.wmi, profile.psi)

    is_sig_95 = abs(diff) > crit_95
    is_sig_99 = abs(diff) > crit_99

    # Determine Verdict
    recs: List[str] = []
    gate_status = "TIER_2_PASSED"

    if diff > crit_99:
        verdict = AuditVerdict.CRITICAL_CONTAMINATION_OR_OVERCLAIM
        gate_status = "TIER_2_BLOCKED"
        recs.append("KRITIS: Terdeteksi overestimasi ekstrem (> 2.58 SE_diff / p < .01).")
        recs.append("Di domain klinis: Jangan gunakan skor screener untuk diagnosis atau sertifikasi disabilitas/giftedness!")
        recs.append("Di domain AI: Tahan rilis produksi! Lakukan N-Gram decontamination audit dan evaluasi context degradation (64k).")
        if exec_drag and exec_drag > 10.0:
            recs.append(f"Terdeteksi Executive Drag masif (+{exec_drag} poin): Screener mengabaikan kelemahan Working Memory / Speed.")
        explanation = (
            f"Skor screener ({profile.screener_score}) menggelembung sebesar +{diff} poin di atas baterai penuh "
            f"({profile.battery_score}). Nilai ini melampaui ambang batas kritis p < .01 ({crit_99} poin, Glass's Δ = {glass_delta}). "
            f"Menunjukkan ilusi fast-proxy atau kelemahan fungsi eksekutif berat."
        )
    elif diff > crit_95:
        verdict = AuditVerdict.SYSTEMATIC_INFLATION_WARNING
        gate_status = "TIER_2_FLAGGED_REVIEW"
        recs.append("PERINGATAN: Terjadi inflasi skor sistematik signifikan pada tingkat p < .05.")
        recs.append("Terapkan koreksi -9 poin atau gunakan regresi predicted score sebelum membuat keputusan penempatan.")
        recs.append("Di domain AI: Model menunjukkan penurunan performa di tugas multi-langkah ber-state.")
        explanation = (
            f"Skor screener melebihi baterai penuh sebesar +{diff} poin (ambang batas p < .05 adalah {crit_95} poin, Glass's Δ = {glass_delta}). "
            f"Konsisten dengan fenomena inflasi sistematik screener (Uluç & Öktem, 2023)."
        )
    elif diff < -crit_95:
        verdict = AuditVerdict.ATYPICAL_DEFICIT
        gate_status = "TIER_2_FLAGGED_REVIEW"
        recs.append("ANOMALI: Skor screener secara signifikan LEBIH RENDAH daripada baterai penuh.")
        recs.append("Di domain klinis: Cek faktor kelelahan, kurang motivasi saat screener, atau kelemahan spesifik kosa kata.")
        recs.append("Di domain AI: Evaluasi prompt-sensitivity atau kelemahan format pilihan ganda pada model.")
        explanation = (
            f"Skor screener ({profile.screener_score}) lebih rendah secara signifikan dibanding baterai penuh "
            f"({profile.battery_score}) sebesar {abs(diff)} poin. Kasus atipikal yang memerlukan asesmen kualitatif."
        )
    else:
        verdict = AuditVerdict.PASSED_CONGRUENT
        gate_status = "TIER_2_CERTIFIED"
        recs.append("VALID: Selisih skor berada dalam batas galat pengukuran normal (p > .05).")
        recs.append("Estimasi kemampuan kognitif bersifat kongruen antara instrumen ringkas dan baterai penuh.")
        recs.append("Di domain AI: Checkpoint lolos sertifikasi produksi dua tingkat (Two-Tier Gating).")
        explanation = (
            f"Selisih skor ({diff} poin) berada dalam batas toleransi statistik ({crit_95} poin). "
            f"Kemampuan terukur stabil dan terbebas dari bias format tes."
        )

    metrics = DiscrepancyMetrics(
        score_difference=diff,
        glass_delta=glass_delta,
        cohens_d=cohens_d,
        sem_screener=round(sem_s, 2),
        sem_battery=round(sem_b, 2),
        se_diff=round(se_diff, 2),
        critical_val_95=crit_95,
        critical_val_99=crit_99,
        z_discrepancy=z_disc,
        predicted_battery_score=pred_battery,
        regression_residual=reg_residual,
        executive_drag=exec_drag,
        is_statistically_significant_95=is_sig_95,
        is_statistically_significant_99=is_sig_99,
        verdict=verdict,
        explanation=explanation,
    )

    return AuditReport(
        profile=profile,
        metrics=metrics,
        two_tier_gate_status=gate_status,
        recommendations=recs,
    )


# --- Built-in Benchmark & Clinical Presets ---
PRESET_PROFILES: Dict[str, PsychometricProfile] = {
    "uluc-normative": PsychometricProfile(
        id="uluc-normative",
        label="Sampel Normatif Rerata Empiris (Uluç & Öktem, 2023)",
        screener_score=98.58,
        battery_score=89.56,
        scale_type="IQ_SCALE",
        vci=91.40,
        pri=93.20,
        wmi=87.10,
        psi=86.50,
        notes="Data rerata empiris 103 anak sekolah Ankara: inflasi +9.02 poin, Glass's Delta = 0.634.",
    ),
    "adhd-executive-drag": PsychometricProfile(
        id="adhd-executive-drag",
        label="Profil Kasus Klinis ADHD / Executive Dysfunction",
        screener_score=114.0,
        battery_score=92.0,
        scale_type="IQ_SCALE",
        vci=112.0,
        pri=116.0,
        wmi=74.0,
        psi=72.0,
        notes="Gc dan Gf sangat tinggi, tetapi diseret turun drastis oleh defisit Working Memory (74) dan Speed (72).",
    ),
    "leaked-7b-model": PsychometricProfile(
        id="leaked-7b-model",
        label="AI Checkpoint 7B: Kontaminasi Fast Proxy Benchmark vs SWE-bench",
        screener_score=84.5,
        battery_score=38.2,
        scale_type="PERCENTAGE_SCALE",
        notes="Skor MMLU-mini 84.5% akibat data leakage, namun akurasi eksekusi SWE-bench anjlok ke 38.2% akibat context amnesia.",
    ),
    "frontier-balanced": PsychometricProfile(
        id="frontier-balanced",
        label="AI Frontier Golden Checkpoint: Robust Two-Tier Alignment",
        screener_score=86.0,
        battery_score=82.5,
        scale_type="PERCENTAGE_SCALE",
        notes="Model frontier dengan retensi memori multi-turn solid dan efisiensi eksekusi alat tanpa retry loop berulang.",
    ),
    "borderline-false-normal": PsychometricProfile(
        id="borderline-false-normal",
        label="Profil Disabilitas Intelektual Terkamuflase (False Normal Screener)",
        screener_score=77.0,
        battery_score=67.0,
        scale_type="IQ_SCALE",
        vci=74.0,
        pri=76.0,
        wmi=63.0,
        psi=61.0,
        notes="Skor screener 77 mengaburkan diagnosis Disabilitas Intelektual (WISC FSIQ riil 67 < 70) dan mencabut hak intervensi khusus.",
    ),
    "gifted-congruent": PsychometricProfile(
        id="gifted-congruent",
        label="Profil Anak Berbakat (Giftedness) Terverifikasi Penuh",
        screener_score=132.0,
        battery_score=129.0,
        scale_type="IQ_SCALE",
        vci=130.0,
        pri=134.0,
        wmi=125.0,
        psi=120.0,
        notes="Kemampuan penalaran dan kapasitas memori kerja tinggi secara seimbang dan diverifikasi instrumen penuh.",
    ),
}


# --- Two-Tier MLOps Simulation Engine ---
@dataclass
class CheckpointSimulationResult:
    checkpoint_id: str
    tier1_proxy_score: float
    passed_tier1: bool
    tier2_battery_score: Optional[float]
    discrepancy: Optional[float]
    se_diff: float
    verdict: AuditVerdict
    deployment_certified: bool


def simulate_ai_gating_pipeline(
    num_checkpoints: int = 15,
    seed: int = 42,
    tier1_cutoff: float = 72.0,
    contamination_rate: float = 0.25,
) -> List[CheckpointSimulationResult]:
    """
    Simulate a 2-Tier MLOps Evaluation Pipeline across candidate model checkpoints:
    - Tier 1: Fast Cognitive Screener (cheap, rapid candidate triage)
    - Tier 2: Comprehensive Frontier Battery (expensive, state-tax active)
    """
    rng = random.Random(seed)
    results: List[CheckpointSimulationResult] = []

    sem1 = calculate_sem(15.0, 0.85)
    sem2 = calculate_sem(20.0, 0.95)
    se_diff = calculate_se_diff(sem1, sem2)
    crit_99 = 2.58 * se_diff

    for i in range(1, num_checkpoints + 1):
        cid = f"ckpt-v2.6-{i:03d}"
        # True underlying capability
        true_cap = rng.gauss(65.0, 12.0)
        true_cap = max(30.0, min(95.0, true_cap))

        # Check for benchmark memorization/leakage
        is_contaminated = rng.random() < contamination_rate
        if is_contaminated:
            tier1_score = min(96.0, true_cap + rng.uniform(15.0, 26.0))
        else:
            tier1_score = min(96.0, max(20.0, true_cap + rng.gauss(0.0, 3.5)))

        tier1_score = round(tier1_score, 1)
        passed_t1 = tier1_score >= tier1_cutoff

        if not passed_t1:
            results.append(
                CheckpointSimulationResult(
                    checkpoint_id=cid,
                    tier1_proxy_score=tier1_score,
                    passed_tier1=False,
                    tier2_battery_score=None,
                    discrepancy=None,
                    se_diff=round(se_diff, 2),
                    verdict=AuditVerdict.REJECTED_TIER1,
                    deployment_certified=False,
                )
            )
            continue

        # Tier 2 evaluation (Full frontier battery)
        tier2_score = round(max(15.0, min(95.0, true_cap + rng.gauss(-2.0, 4.0))), 1)
        discrepancy = round(tier1_score - tier2_score, 1)

        if discrepancy > crit_99:
            verdict = AuditVerdict.CRITICAL_CONTAMINATION_OR_OVERCLAIM
            certified = False
        elif discrepancy > 1.96 * se_diff:
            verdict = AuditVerdict.SYSTEMATIC_INFLATION_WARNING
            certified = False
        elif discrepancy < -1.96 * se_diff:
            verdict = AuditVerdict.ATYPICAL_DEFICIT
            certified = False
        else:
            verdict = AuditVerdict.PASSED_CONGRUENT
            certified = True

        results.append(
            CheckpointSimulationResult(
                checkpoint_id=cid,
                tier1_proxy_score=tier1_score,
                passed_tier1=True,
                tier2_battery_score=tier2_score,
                discrepancy=discrepancy,
                se_diff=round(se_diff, 2),
                verdict=verdict,
                deployment_certified=certified,
            )
        )

    return results


# --- Formatting & CLI Reporting Helpers ---
def format_text_report(report: AuditReport) -> str:
    p = report.profile
    m = report.metrics

    lines: List[str] = [
        "=" * 78,
        "  COGNITIVE SCREENER VS FULL BATTERY CONCURRENCY AUDITOR (Uluç & Öktem, 2023)  ",
        "=" * 78,
        f"Profile ID      : {p.id} ({p.label})",
        f"Scale Type      : {p.scale_type}",
        f"Screener Score  : {p.screener_score:.2f} (KBIT-2 Composite / Proxy Eval)",
        f"Battery Score   : {p.battery_score:.2f} (WISC-IV FSIQ / Frontier Battery)",
    ]

    if p.vci is not None and p.pri is not None and p.wmi is not None and p.psi is not None:
        lines.append(
            f"WISC-IV Indices : VCI={p.vci:.1f} | PRI={p.pri:.1f} | WMI={p.wmi:.1f} | PSI={p.psi:.1f}"
        )
    if m.executive_drag is not None:
        lines.append(f"Executive Drag  : {m.executive_drag:+.2f} Poin (Core Cognitive - Executive Tax)")

    lines.extend([
        "-" * 78,
        "STATISTIK DISKREPANSI & VALIDITAS KONKUREN:",
        f"  • Selisih Skor (Δ)       : {m.score_difference:+.2f} Poin",
        f"  • Glass's Delta (Δ_Glass): {m.glass_delta:+.3f} SD (Acuan SD Baterai)",
        f"  • Cohen's d Pooled       : {m.cohens_d:+.3f} SD",
        f"  • SEM Screener / Battery : {m.sem_screener:.2f} / {m.sem_battery:.2f}",
        f"  • SE of Difference       : {m.se_diff:.2f} Poin",
        f"  • Nilai Kritis 95% (1.96): {m.critical_val_95:.2f} Poin ({'SIGNIFIKAN' if m.is_statistically_significant_95 else 'TIDAK SIGNIFIKAN'})",
        f"  • Nilai Kritis 99% (2.58): {m.critical_val_99:.2f} Poin ({'SIGNIFIKAN' if m.is_statistically_significant_99 else 'TIDAK SIGNIFIKAN'})",
        f"  • Z-Discrepancy (Δ/SE)   : {m.z_discrepancy:+.2f}",
        f"  • Prediksi FSIQ Regresi  : {m.predicted_battery_score:.2f} (Residual: {m.regression_residual:+.2f})",
        "-" * 78,
        f"STATUS AUDIT / GATE       : [{report.two_tier_gate_status}]",
        f"VERDIK PSIKOMETRI         : {m.verdict.value}",
        f"PENJELASAN               : {m.explanation}",
        "-" * 78,
        "REKOMENDASI PROTOKOL:",
    ])
    for rec in report.recommendations:
        lines.append(f"  * {rec}")
    lines.append("=" * 78)
    return "\n".join(lines)


def format_markdown_report(reports: List[AuditReport]) -> str:
    md_lines: List[str] = [
        "# Laporan Audit Validitas Konkuren: Screener Kognitif vs Baterai Komprehensif",
        "",
        "> **Mesin Analisis:** `screener_battery_concurrency_auditor.py` (KBIT-2 Revised × WISC-IV Concurrency Engine)  ",
        "> **Landasan Teori:** Sait Uluç & Ferhunde Öktem (2023), *Psikoloji Çalışmaları*, 43(1), 117–140  ",
        "",
        "## 1. Rangkuman Metrik Diskrepansi",
        "",
        "| ID Profil | Screener | Battery | Selisih (Δ) | Glass's Δ | SE_diff | Sig (99%) | Status Gating | Verdik |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]

    for rep in reports:
        p = rep.profile
        m = rep.metrics
        sig_str = "Ya (p<.01)" if m.is_statistically_significant_99 else ("Ya (p<.05)" if m.is_statistically_significant_95 else "Tidak")
        badge = f"`{rep.two_tier_gate_status}`"
        md_lines.append(
            f"| **{p.id}** | {p.screener_score:.1f} | {p.battery_score:.1f} | **{m.score_difference:+.1f}** | "
            f"{m.glass_delta:+.2f} SD | {m.se_diff:.2f} | {sig_str} | {badge} | `{m.verdict.value}` |"
        )

    md_lines.extend([
        "",
        "---",
        "",
        "## 2. Rincian Klinis & Rekomendasi per Profil",
        "",
    ])

    for rep in reports:
        p = rep.profile
        m = rep.metrics
        md_lines.extend([
            f"### Profil: {p.id} — {p.label}",
            f"- **Catatan Subjek:** {p.notes or 'Tidak ada catatan khusus.'}",
            f"- **Skor Screener vs Battery:** `{p.screener_score:.1f}` vs `{p.battery_score:.1f}` (Selisih: `{m.score_difference:+.1f}` poin)",
            f"- **Glass's Delta:** `{m.glass_delta:+.3f}` SD (SD pembanding: 14.74)",
            f"- **Ambang Kritis ($SE_{{\\text{{diff}}}}$):** $95\\% = {m.critical_val_95}$, $99\\% = {m.critical_val_99}$",
            f"- **FSIQ Prediksi Regresi (Uluç & Öktem):** `{m.predicted_battery_score:.1f}` (Residual: `{m.regression_residual:+.1f}`)",
        ])
        if m.executive_drag is not None:
            md_lines.append(f"- **Executive Drag ($Gsm + Gs$ Penalty):** `{m.executive_drag:+.1f}` poin")
        md_lines.extend([
            f"- **Verdik:** `{m.verdict.value}`",
            f"- **Penjelasan:** {m.explanation}",
            "- **Rekomendasi:**",
        ])
        for r in rep.recommendations:
            md_lines.append(f"  - {r}")
        md_lines.append("")

    return "\n".join(md_lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Cognitive Screener vs Full Battery Concurrency Auditor (Uluç & Öktem, 2023) — Psychometric & AI Gating Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh Penggunaan:
  1. Audit profil tunggal (KBIT-2 vs WISC-IV):
     python3 screener_battery_concurrency_auditor.py --audit --screener 98.58 --battery 89.56 --vci 91.4 --pri 93.2 --wmi 87.1 --psi 86.5

  2. Jalankan preset kasus empiris:
     python3 screener_battery_concurrency_auditor.py --preset uluc-normative
     python3 screener_battery_concurrency_auditor.py --preset adhd-executive-drag
     python3 screener_battery_concurrency_auditor.py --preset leaked-7b-model

  3. Jalankan seluruh preset dan ekspor ke Markdown:
     python3 screener_battery_concurrency_auditor.py --all-presets --report-md audit_report.md

  4. Simulasi Two-Tier MLOps Evaluation Gating Pipeline (15 checkpoint model):
     python3 screener_battery_concurrency_auditor.py --simulate-ai-gating --num-checkpoints 15
        """,
    )

    group = parser.add_argument_group("Audit Single Profile")
    group.add_argument("--audit", action="store_true", help="Audit single profile provided via flags")
    group.add_argument("--id", type=str, default="user-profile-01", help="Profile ID")
    group.add_argument("--label", type=str, default="Evaluated Subject", help="Profile label/description")
    group.add_argument("--screener", type=float, help="Screener Score (KBIT-2 Composite or Fast AI Proxy)")
    group.add_argument("--battery", type=float, help="Comprehensive Battery Score (WISC-IV FSIQ or Frontier Battery)")
    group.add_argument("--scale", type=str, choices=["IQ_SCALE", "PERCENTAGE_SCALE"], default="IQ_SCALE", help="Scale metric")
    group.add_argument("--vci", type=float, help="WISC Verbal Comprehension Index")
    group.add_argument("--pri", type=float, help="WISC Perceptual Reasoning Index")
    group.add_argument("--wmi", type=float, help="WISC Working Memory Index")
    group.add_argument("--psi", type=float, help="WISC Processing Speed Index")

    preset_group = parser.add_argument_group("Preset Cases")
    preset_group.add_argument(
        "--preset",
        type=str,
        choices=list(PRESET_PROFILES.keys()),
        help="Run a built-in empirical or clinical preset",
    )
    preset_group.add_argument("--all-presets", action="store_true", help="Execute all built-in presets")

    sim_group = parser.add_argument_group("Two-Tier AI Evaluation Simulation")
    sim_group.add_argument("--simulate-ai-gating", action="store_true", help="Simulate MLOps Two-Tier Checkpoint Gating")
    sim_group.add_argument("--num-checkpoints", type=int, default=15, help="Number of simulated model checkpoints")
    sim_group.add_argument("--tier1-cutoff", type=float, default=72.0, help="Tier 1 Screener gating cutoff score")

    out_group = parser.add_argument_group("Output Options")
    out_group.add_argument("--json", action="store_true", help="Output results in JSON format")
    out_group.add_argument("--report-md", type=str, help="Save report to Markdown file")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    # If no substantive arguments provided, print help
    if not (args.audit or args.preset or args.all_presets or args.simulate_ai_gating):
        parser.print_help()
        return 0

    reports: List[AuditReport] = []

    # Handle single profile audit
    if args.audit:
        if args.screener is None or args.battery is None:
            print("Error: --screener dan --battery wajib disediakan untuk mode --audit.", file=sys.stderr)
            return 1
        prof = PsychometricProfile(
            id=args.id,
            label=args.label,
            screener_score=args.screener,
            battery_score=args.battery,
            scale_type=args.scale,
            vci=args.vci,
            pri=args.pri,
            wmi=args.wmi,
            psi=args.psi,
        )
        reports.append(audit_profile(prof))

    # Handle preset selection
    elif args.preset:
        prof = PRESET_PROFILES[args.preset]
        reports.append(audit_profile(prof))

    # Handle all presets
    elif args.all_presets:
        for p in PRESET_PROFILES.values():
            reports.append(audit_profile(p))

    # Handle MLOps simulation
    elif args.simulate_ai_gating:
        results = simulate_ai_gating_pipeline(
            num_checkpoints=args.num_checkpoints,
            tier1_cutoff=args.tier1_cutoff,
        )
        if args.json:
            print(json.dumps([asdict(r) for r in results], indent=2))
            return 0

        print("=" * 80)
        print("  TWO-TIER MLOPS BENCHMARK GATING SIMULATION (FAST PROXY VS FRONTIER BATTERY) ")
        print("=" * 80)
        print(f"Tier 1 Cutoff Score : {args.tier1_cutoff:.1f}% (Pruning Checkpoint Bawah)")
        print(f"Total Checkpoint    : {args.num_checkpoints}")
        print("-" * 80)
        print(f"{'Checkpoint':<15} {'Tier 1 Proxy':<14} {'Tier 2 Battery':<16} {'Discrepancy':<13} {'Status':<14} {'Verdict'}")
        print("-" * 80)

        passed_t1_count = 0
        certified_count = 0
        for r in results:
            t1_str = f"{r.tier1_proxy_score:.1f}%"
            t2_str = f"{r.tier2_battery_score:.1f}%" if r.tier2_battery_score is not None else "-"
            disc_str = f"{r.discrepancy:+.1f}%" if r.discrepancy is not None else "-"
            status_str = "CERTIFIED" if r.deployment_certified else ("REJECTED_T1" if not r.passed_tier1 else "BLOCKED_T2")

            if r.passed_tier1:
                passed_t1_count += 1
            if r.deployment_certified:
                certified_count += 1

            print(f"{r.checkpoint_id:<15} {t1_str:<14} {t2_str:<16} {disc_str:<13} {status_str:<14} {r.verdict.value}")

        print("-" * 80)
        print(f"Ringkasan Pipeline: {passed_t1_count}/{args.num_checkpoints} lolos Tier 1, hanya {certified_count} lolos sertifikasi rilis Tier 2!")
        print("=" * 80)
        return 0

    # Output formatting for reports
    if args.json:
        json_data = [
            {
                "profile": asdict(r.profile),
                "metrics": asdict(r.metrics),
                "two_tier_gate_status": r.two_tier_gate_status,
                "recommendations": r.recommendations,
            }
            for r in reports
        ]
        print(json.dumps(json_data, indent=2))
    else:
        for rep in reports:
            print(format_text_report(rep))
            print()

    if args.report_md:
        md_text = format_markdown_report(reports)
        with open(args.report_md, "w", encoding="utf-8") as f:
            f.write(md_text)
        print(f"[OK] Laporan Markdown tersimpan di: {args.report_md}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
