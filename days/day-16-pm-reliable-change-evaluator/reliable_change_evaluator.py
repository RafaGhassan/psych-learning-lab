#!/usr/bin/env python3
"""
Reliable Change Evaluator (RIAS-2 NU & AI Model Benchmark Gating Suite)
-----------------------------------------------------------------------
Implementasi standar psikometri Jacobson & Truax (1991), koreksi efek latihan
Chelune et al. (1993), estimasi true score Kelley, serta penerapannya pada
audit regresi benchmark model AI dan arsitektur CI/CD MLOps Gating.

Author: Antigravity (Psych Learning Lab)
License: MIT
Python: >= 3.8 (Zero external dependencies, standard library only)
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple


# ==============================================================================
# 1. MATEMATIKA STATISTIK & DISTRIBUSI NORMAL
# ==============================================================================

def normal_cdf(z: float) -> float:
    """Menghitung Cumulative Distribution Function (CDF) dari distribusi normal standar N(0, 1)."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def z_to_p_value(z: float, two_tailed: bool = True) -> float:
    """Menghitung p-value dari nilai Z (standar normal)."""
    abs_z = abs(z)
    p_one_tail = 1.0 - normal_cdf(abs_z)
    return 2.0 * p_one_tail if two_tailed else p_one_tail


def classify_p_value(p: float, z: float) -> Tuple[str, str, str]:
    """
    Mengklasifikasikan signifikansi statistik berdasarkan standar PAR & psikometri:
    Returns: (label_singkat, deskripsi, status_arah)
    """
    direction = "Improvement" if z > 0 else ("Decline" if z < 0 else "Invariant")
    if p < 0.01:
        return (".01", f"Highly Reliable {direction} (p < .01)", direction)
    elif p < 0.05:
        return (".05", f"Reliable {direction} (p < .05)", direction)
    elif p < 0.10:
        return (".10", f"Marginal Trend ({direction}, p < .10)", direction)
    elif p <= 0.15:
        return (".15", f"Inconclusive Weak Trend (p <= .15)", "Inconclusive")
    else:
        return ("ns", "Not Significant / Measurement Jitter (ns)", "Noise")


# ==============================================================================
# 2. PROFIL PSIKOMETRI RIAS-2 NU (2026 STANDARDIZATION)
# ==============================================================================

@dataclass(frozen=True)
class RIAS2IndexMeta:
    code: str
    name: str
    reliability: float  # r_xx
    subtests: List[str]
    description: str


RIAS2_INDICES: Dict[str, RIAS2IndexMeta] = {
    "VIX": RIAS2IndexMeta(
        code="VIX",
        name="Verbal Intelligence Index",
        reliability=0.92,
        subtests=["Guess What (GWH)", "Verbal Reasoning (VRZ)"],
        description="Penalaran verbal kristalisasi (Gc) dan kelancaran deduktif",
    ),
    "NIX": RIAS2IndexMeta(
        code="NIX",
        name="Nonverbal Intelligence Index",
        reliability=0.89,
        subtests=["Odd-Item Out (OIO)", "What's Missing (WHM)"],
        description="Penalaran fluida spasial nonverbal (Gf) bebas hambatan motorik",
    ),
    "CIX": RIAS2IndexMeta(
        code="CIX",
        name="Composite Intelligence Index",
        reliability=0.95,
        subtests=["GWH", "VRZ", "OIO", "WHM"],
        description="Indikator faktor g (general intelligence) komposit 4-subtes utama",
    ),
    "CMX": RIAS2IndexMeta(
        code="CMX",
        name="Composite Memory Index",
        reliability=0.90,
        subtests=["Verbal Memory (VRM)", "Nonverbal Memory (NVM)"],
        description="Memori kerja dan retensi representasi verbal/visual",
    ),
    "SPI": RIAS2IndexMeta(
        code="SPI",
        name="Speeded Processing Index",
        reliability=0.88,
        subtests=["Speeded Picture Search (SPS)", "Speeded Symbol Search (SSS)"],
        description="Kecepatan persepsi kognitif dan efisiensi pemrosesan",
    ),
    "TVB": RIAS2IndexMeta(
        code="TVB",
        name="Total Verbal Battery Index",
        reliability=0.93,
        subtests=["GWH", "VRZ", "VRM"],
        description="Baterai verbal diperluas dengan beban memori verbal",
    ),
    "TNB": RIAS2IndexMeta(
        code="TNB",
        name="Total Nonverbal Battery Index",
        reliability=0.91,
        subtests=["OIO", "WHM", "NVM"],
        description="Baterai nonverbal diperluas dengan beban memori visual",
    ),
    "TTB": RIAS2IndexMeta(
        code="TTB",
        name="Total Test Battery Index",
        reliability=0.96,
        subtests=["Semua 8 Subtes"],
        description="Komposit total komprehensif seluruh instrumen RIAS-2 NU",
    ),
}

# Rerata Practice Effects (D_practice) standar berdasarkan interval tes ulang (PAR 2026 / SASC)
DEFAULT_PRACTICE_EFFECTS: Dict[str, Dict[str, float]] = {
    "3mo": {
        "VIX": 3.5, "NIX": 4.0, "CIX": 4.0, "CMX": 3.0,
        "SPI": 2.0, "TVB": 3.0, "TNB": 3.5, "TTB": 3.5
    },
    "6mo": {
        "VIX": 4.5, "NIX": 3.0, "CIX": 4.0, "CMX": 2.5,
        "SPI": 1.5, "TVB": 3.5, "TNB": 2.5, "TTB": 3.5
    },
    "12mo": {
        "VIX": 2.0, "NIX": 1.5, "CIX": 2.0, "CMX": 1.0,
        "SPI": 0.5, "TVB": 1.5, "TNB": 1.0, "TTB": 1.5
    },
}


# ==============================================================================
# 3. STRUKTUR DATA HASIL EVALUASI
# ==============================================================================

@dataclass
class RCIResult:
    index_code: str
    index_name: str
    score_t1: float
    score_t2: float
    raw_delta: float
    reliability: float
    se_m: float
    se_diff: float
    mdc_95: float
    mdc_99: float
    raw_z_rci: float
    raw_p_value: float
    raw_sig_label: str
    raw_classification: str
    practice_effect: float
    adjusted_delta: float
    adj_z_rci: float
    adj_p_value: float
    adj_sig_label: str
    adj_classification: str
    kelley_true_score_t1: float
    kelley_true_score_t2: float
    expected_rtm_shift: float
    is_extreme_tail: bool  # Skor > 135 atau < 65
    verdict_summary: str


@dataclass
class AIBenchmarkAuditResult:
    benchmark_name: str
    baseline_acc: float
    candidate_acc: float
    delta_acc: float
    n_items: int
    seed_variance: float
    se_proportion: float
    se_diff: float
    mdc_95: float
    z_score: float
    p_value: float
    sig_label: str
    classification: str
    gating_action: str  # AUTO_PROMOTE, HOLD_INCONCLUSIVE, AUTO_REJECT
    is_exploit_suspect: bool
    notes: str


@dataclass
class AISuiteAuditResult:
    model_name: str
    baseline_version: str
    candidate_version: str
    benchmarks: List[AIBenchmarkAuditResult]
    composite_baseline: float
    composite_candidate: float
    composite_delta: float
    composite_z: float
    composite_p: float
    composite_gating: str
    prompt_exploit_flag: bool
    summary_verdict: str


# ==============================================================================
# 4. ENGINE PERHITUNGAN PSIKOMETRI & RCI
# ==============================================================================

class PsychometricEngine:
    """Engine kalkulasi Standard Error, RCI Jacobson-Truax, Chelune, dan Kelley."""

    POPULATION_MEAN = 100.0
    SCALE_SD = 15.0

    @classmethod
    def calc_se_m(cls, reliability: float, sd: float = SCALE_SD) -> float:
        """Standard Error of Measurement: SE_m = SD * sqrt(1 - r_xx)"""
        return sd * math.sqrt(max(0.0, 1.0 - reliability))

    @classmethod
    def calc_se_diff(cls, reliability: float, sd: float = SCALE_SD) -> float:
        """Standard Error of Difference: SE_diff = SD * sqrt(2 * (1 - r_xx))"""
        return sd * math.sqrt(max(0.0, 2.0 * (1.0 - reliability)))

    @classmethod
    def calc_kelley_true_score(cls, observed: float, reliability: float, mean: float = POPULATION_MEAN) -> float:
        """Estimasi Skor Sejati Kelley: T_hat = mu + r_xx * (X - mu)"""
        return mean + reliability * (observed - mean)

    @classmethod
    def calc_expected_rtm_shift(cls, observed_t1: float, reliability: float, mean: float = POPULATION_MEAN) -> float:
        """Pergeseran statistik yang diharapkan akibat Regresi ke Rerata: (1 - r_xx) * (mu - X1)"""
        return (1.0 - reliability) * (mean - observed_t1)

    @classmethod
    def evaluate_rias2_index(
        cls,
        index_code: str,
        score_t1: float,
        score_t2: float,
        interval: str = "6mo",
        custom_practice_effect: Optional[float] = None,
        custom_reliability: Optional[float] = None,
    ) -> RCIResult:
        meta = RIAS2_INDICES.get(index_code.upper())
        index_name = meta.name if meta else f"Custom Index ({index_code})"
        r_xx = custom_reliability if custom_reliability is not None else (meta.reliability if meta else 0.90)

        # Baseline error
        se_m = cls.calc_se_m(r_xx)
        se_diff = cls.calc_se_diff(r_xx)
        mdc_95 = 1.95996 * se_diff
        mdc_99 = 2.57583 * se_diff

        raw_delta = score_t2 - score_t1
        raw_z = raw_delta / se_diff if se_diff > 0 else 0.0
        raw_p = z_to_p_value(raw_z)
        raw_sig_label, raw_class, _ = classify_p_value(raw_p, raw_z)

        # Practice Effect (Chelune et al., 1993)
        if custom_practice_effect is not None:
            d_prac = custom_practice_effect
        else:
            d_prac = DEFAULT_PRACTICE_EFFECTS.get(interval, DEFAULT_PRACTICE_EFFECTS["6mo"]).get(index_code.upper(), 3.0)

        adj_delta = raw_delta - d_prac
        adj_z = adj_delta / se_diff if se_diff > 0 else 0.0
        adj_p = z_to_p_value(adj_z)
        adj_sig_label, adj_class, _ = classify_p_value(adj_p, adj_z)

        # Kelley true score & RTM
        t1_true = cls.calc_kelley_true_score(score_t1, r_xx)
        t2_true = cls.calc_kelley_true_score(score_t2, r_xx)
        rtm_shift = cls.calc_expected_rtm_shift(score_t1, r_xx)

        is_extreme = (score_t1 >= 135 or score_t2 >= 135 or score_t1 <= 65 or score_t2 <= 65)

        # Summary verdict
        if adj_p < 0.05 and adj_z > 0:
            verdict = (
                f"KEMAJUAN ANDAL SEJATI (Reliable Improvement, p < .05). "
                f"Lolos koreksi efek latihan ({d_prac:+.1f} poin)."
            )
        elif raw_p < 0.05 and adj_p >= 0.05:
            verdict = (
                f"ARTEFAK EFEK LATIHAN (False Positive Gain). Signifikan sebelum koreksi "
                f"(p = {raw_sig_label}), namun NS pasca koreksi Chelune (p = {adj_sig_label})."
            )
        elif raw_p >= 0.05 and raw_delta > 0:
            verdict = (
                f"KEBISINGAN PENGUKURAN (Measurement Jitter, ns). Selisih {raw_delta:+.0f} poin "
                f"berada di dalam rentang galat (MDC95 = {mdc_95:.1f} poin)."
            )
        elif adj_p < 0.05 and adj_z < 0:
            verdict = (
                f"KEMUNDURAN KOGNITIF ANDAL (Reliable Decline, p < .05). "
                f"Penurunan performa melampaui toleransi galat acak."
            )
        else:
            verdict = f"STABIL / TIDAK ADA PERUBAHAN SIGNIFIKAN (Status: {raw_sig_label})."

        if is_extreme and (score_t1 >= 135 or score_t2 >= 135):
            verdict += " [PERINGATAN: Wilayah Ceiling Effect (Skor > 135). Sensitivitas norma tipis]."

        return RCIResult(
            index_code=index_code.upper(),
            index_name=index_name,
            score_t1=score_t1,
            score_t2=score_t2,
            raw_delta=raw_delta,
            reliability=r_xx,
            se_m=se_m,
            se_diff=se_diff,
            mdc_95=mdc_95,
            mdc_99=mdc_99,
            raw_z_rci=raw_z,
            raw_p_value=raw_p,
            raw_sig_label=raw_sig_label,
            raw_classification=raw_class,
            practice_effect=d_prac,
            adjusted_delta=adj_delta,
            adj_z_rci=adj_z,
            adj_p_value=adj_p,
            adj_sig_label=adj_sig_label,
            adj_classification=adj_class,
            kelley_true_score_t1=t1_true,
            kelley_true_score_t2=t2_true,
            expected_rtm_shift=rtm_shift,
            is_extreme_tail=is_extreme,
            verdict_summary=verdict,
        )


# ==============================================================================
# 5. ENGINE AUDIT BENCHMARK MODEL AI & CI/CD GATING
# ==============================================================================

class AIEvaluationEngine:
    """Engine evaluasi regresi benchmark LLM, instabilitas seed, dan deteksi prompt exploitation."""

    @classmethod
    def evaluate_benchmark(
        cls,
        benchmark_name: str,
        baseline_acc: float,
        candidate_acc: float,
        n_items: int,
        seed_variance: float = 0.0,
    ) -> AIBenchmarkAuditResult:
        # Standard error binomial proporsi
        p_pool = (baseline_acc + candidate_acc) / 2.0
        p_pool = max(0.001, min(0.999, p_pool))
        se_p = math.sqrt((p_pool * (1.0 - p_pool)) / n_items)

        # Standard error difference dengan estimasi instabilitas seed stokastik
        se_diff = math.sqrt(2.0 * (se_p ** 2 + seed_variance))
        delta = candidate_acc - baseline_acc
        z = delta / se_diff if se_diff > 0 else 0.0
        p_val = z_to_p_value(z)
        sig_label, class_desc, direction = classify_p_value(p_val, z)
        mdc_95 = 1.95996 * se_diff

        # CI/CD Gating Decision
        if z >= 1.95996:  # Gain andal
            gating = "AUTO_PROMOTE"
            notes = f"Peningkatan andal (Z = {z:+.2f}, p < .05). Layak promosi ke Tier-2 deep eval."
        elif z <= -1.95996:  # Regresi andal
            gating = "AUTO_REJECT"
            notes = f"Regresi andal terdeteksi (Z = {z:+.2f}, p < .05). Auto-block PR di CI/CD."
        else:  # Jitter / noise
            gating = "HOLD_INCONCLUSIVE"
            notes = f"Fluktuasi stokastik dalam batas galat (Z = {z:+.2f}, status: ns). Tolak rollback panik; simpan komputasi."

        return AIBenchmarkAuditResult(
            benchmark_name=benchmark_name,
            baseline_acc=baseline_acc,
            candidate_acc=candidate_acc,
            delta_acc=delta,
            n_items=n_items,
            seed_variance=seed_variance,
            se_proportion=se_p,
            se_diff=se_diff,
            mdc_95=mdc_95,
            z_score=z,
            p_value=p_val,
            sig_label=sig_label,
            classification=class_desc,
            gating_action=gating,
            is_exploit_suspect=False,
            notes=notes,
        )

    @classmethod
    def evaluate_suite(
        cls,
        model_name: str,
        baseline_version: str,
        candidate_version: str,
        benchmark_configs: List[Dict[str, Any]],
    ) -> AISuiteAuditResult:
        results: List[AIBenchmarkAuditResult] = []
        tot_base = 0.0
        tot_cand = 0.0
        has_reject = False
        has_promote = False
        high_gain_benches = []
        zero_or_negative_benches = []

        for cfg in benchmark_configs:
            name = cfg["name"]
            base = float(cfg["baseline"])
            cand = float(cfg["candidate"])
            n = int(cfg.get("n_items", 1000))
            seed_var = float(cfg.get("seed_variance", 0.0))

            res = cls.evaluate_benchmark(name, base, cand, n, seed_var)
            results.append(res)
            tot_base += base
            tot_cand += cand

            if res.gating_action == "AUTO_REJECT":
                has_reject = True
            elif res.gating_action == "AUTO_PROMOTE":
                has_promote = True

            if res.z_score >= 3.0:
                high_gain_benches.append(name)
            elif res.delta_acc <= 0.001:
                zero_or_negative_benches.append(name)

        k = len(results)
        comp_base = tot_base / k if k > 0 else 0.0
        comp_cand = tot_cand / k if k > 0 else 0.0
        comp_delta = comp_cand - comp_base

        # Deteksi Prompt Format Exploitation / Digital Practice Effect
        # Jika satu benchmark melonjak sangat tinggi (Z >= 3.0), tetapi benchmark sejenis stagnan/negatif
        prompt_exploit = bool(high_gain_benches and len(zero_or_negative_benches) >= 1)

        for r in results:
            if r.benchmark_name in high_gain_benches and prompt_exploit:
                r.is_exploit_suspect = True
                r.notes += " [PERINGATAN: Diduga Digital Practice Effect / Cue Overfitting Format]."

        # Composite Gating logic
        if has_reject:
            suite_gating = "AUTO_REJECT"
            summary = "Gagal gate CI/CD: Terdapat regresi andal pada setidaknya 1 benchmark kritis."
        elif prompt_exploit and not has_reject:
            suite_gating = "FLAG_FOR_REVIEW"
            summary = (
                "Peringatan: Terdeteksi lonjakan terisolasi (Digital Practice Effect). "
                "Kemungkinan besar overfitting format prompt regex, bukan kenaikan kapasitas penalaran umum."
            )
        elif has_promote and not has_reject:
            suite_gating = "AUTO_PROMOTE"
            summary = "Lolos Tier-1: Kemajuan andal sejati terverifikasi lintas domain. Lanjutkan ke Tier-2 deep eval."
        else:
            suite_gating = "HOLD_INCONCLUSIVE"
            summary = "Status Inconclusive: Seluruh selisih performa berada dalam batas toleransi stokastik (ns)."

        return AISuiteAuditResult(
            model_name=model_name,
            baseline_version=baseline_version,
            candidate_version=candidate_version,
            benchmarks=results,
            composite_baseline=comp_base,
            composite_candidate=comp_cand,
            composite_delta=comp_delta,
            composite_z=0.0,  # diisi ringkasan
            composite_p=0.0,
            composite_gating=suite_gating,
            prompt_exploit_flag=prompt_exploit,
            summary_verdict=summary,
        )


# ==============================================================================
# 6. FORMATTER OUTPUT CLI (TERMINAL & MARKDOWN)
# ==============================================================================

class ReportFormatter:
    """Formatter untuk mencetak tabel ASCII profesional, JSON, dan Markdown."""

    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    @classmethod
    def format_rias2_table(cls, results: List[RCIResult], client_name: str = "Anonymous Client") -> str:
        lines = []
        lines.append(f"{cls.BOLD}============================================================================================{cls.RESET}")
        lines.append(f"{cls.CYAN}{cls.BOLD}  RIAS-2 NU RELIABLE CHANGE AUDITOR — PARiConnect Analytical Report Engine (2026){cls.RESET}")
        lines.append(f"  Subjek: {client_name} | Standar Norma: 2026 U.S. Census (N=2,793, SD=15, Mean=100)")
        lines.append(f"{cls.BOLD}============================================================================================{cls.RESET}")
        header = f"{'Indeks':<6} | {'T1':<4} | {'T2':<4} | {'Δ Abs':<6} | {'SE_diff':<7} | {'MDC95':<6} | {'Raw RCI':<8} | {'Raw Sig':<7} | {'Adj RCI':<8} | {'Adj Sig':<7} | {'Status Klasifikasi':<20}"
        lines.append(header)
        lines.append("-" * len(header))

        for r in results:
            color = cls.RESET
            if r.adj_sig_label in [".01", ".05"] and r.adj_z_rci > 0:
                color = cls.GREEN
            elif r.raw_sig_label in [".01", ".05"] and r.adj_sig_label not in [".01", ".05"]:
                color = cls.YELLOW  # Artefak latihan
            elif r.adj_z_rci < -1.96:
                color = cls.RED

            row = (
                f"{color}{r.index_code:<6}{cls.RESET} | "
                f"{r.score_t1:<4.0f} | "
                f"{r.score_t2:<4.0f} | "
                f"{r.raw_delta:<+6.0f} | "
                f"{r.se_diff:<7.2f} | "
                f"{r.mdc_95:<6.2f} | "
                f"{r.raw_z_rci:<+8.2f} | "
                f"{r.raw_sig_label:<7} | "
                f"{r.adj_z_rci:<+8.2f} | "
                f"{r.adj_sig_label:<7} | "
                f"{color}{r.adj_classification[:20]:<20}{cls.RESET}"
            )
            lines.append(row)

        lines.append("-" * len(header))
        lines.append(f"{cls.BOLD}Detail Diagnostik & Analisis Metodologis:{cls.RESET}")
        for r in results:
            lines.append(f" • [{r.index_code}] {r.index_name}:")
            lines.append(f"    - True Score Kelley: T1={r.kelley_true_score_t1:.1f}, T2={r.kelley_true_score_t2:.1f} (Ekspektasi RTM: {r.expected_rtm_shift:+.1f} poin)")
            lines.append(f"    - Koreksi Efek Latihan Chelune: D_prac={r.practice_effect:+.1f} poin -> Delta_adj={r.adjusted_delta:+.1f} poin")
            lines.append(f"    - Kesimpulan: {r.verdict_summary}")
        lines.append("=" * len(header))
        return "\n".join(lines)

    @classmethod
    def format_ai_suite_table(cls, suite: AISuiteAuditResult) -> str:
        lines = []
        lines.append(f"{cls.BOLD}============================================================================================{cls.RESET}")
        lines.append(f"{cls.CYAN}{cls.BOLD}  AI BENCHMARK RELIABLE CHANGE & CI/CD GATING AUDITOR{cls.RESET}")
        lines.append(f"  Model: {suite.model_name} | Baseline: {suite.baseline_version} -> Candidate: {suite.candidate_version}")
        lines.append(f"{cls.BOLD}============================================================================================{cls.RESET}")
        header = f"{'Benchmark':<16} | {'Baseline':<8} | {'Candidate':<9} | {'Δ Acc':<7} | {'SE_diff':<7} | {'Z-score':<8} | {'Status':<6} | {'Gating Action':<17} | {'Catatan'}"
        lines.append(header)
        lines.append("-" * 115)

        for b in suite.benchmarks:
            color = cls.RESET
            if b.gating_action == "AUTO_PROMOTE":
                color = cls.GREEN
            elif b.gating_action == "AUTO_REJECT":
                color = cls.RED
            elif b.gating_action == "HOLD_INCONCLUSIVE":
                color = cls.YELLOW

            row = (
                f"{b.benchmark_name:<16} | "
                f"{b.baseline_acc*100:>6.2f}% | "
                f"{b.candidate_acc*100:>7.2f}% | "
                f"{b.delta_acc*100:>+6.2f}% | "
                f"{b.se_diff*100:>5.2f}% | "
                f"{b.z_score:>+8.2f} | "
                f"{b.sig_label:<6} | "
                f"{color}{b.gating_action:<17}{cls.RESET} | "
                f"{b.notes}"
            )
            lines.append(row)

        lines.append("-" * 115)
        lines.append(f"{cls.BOLD}Ringkasan Skor Rerata Baterai:{cls.RESET}")
        lines.append(f" • Baseline Rerata:  {suite.composite_baseline*100:.2f}%")
        lines.append(f" • Candidate Rerata: {suite.composite_candidate*100:.2f}% (Selisih: {suite.composite_delta*100:+.2f}%)")

        gate_color = cls.GREEN if suite.composite_gating == "AUTO_PROMOTE" else (cls.RED if suite.composite_gating == "AUTO_REJECT" else cls.YELLOW)
        lines.append(f" • {cls.BOLD}Keputusan CI/CD Gating:{cls.RESET} {gate_color}{cls.BOLD}{suite.composite_gating}{cls.RESET}")
        lines.append(f" • {cls.BOLD}Justifikasi Metodologis:{cls.RESET} {suite.summary_verdict}")
        if suite.prompt_exploit_flag:
            lines.append(f" • {cls.YELLOW}{cls.BOLD}ALERT:{cls.RESET} Terdeteksi inkonsistensi antar-benchmark. Model menunjukkan gejala Digital Practice Effect (Overfitting Regex/Format).")
        lines.append("=" * 115)
        return "\n".join(lines)


# ==============================================================================
# 7. PRESET SCENARIOS & DEMO RUNNERS
# ==============================================================================

DEMO_SCENARIO_PAR_2026 = {
    "client_name": "Student A (Female, Age 13-14, 6-Month Retest for Gifted Placement)",
    "interval": "6mo",
    "scores": [
        {"code": "VIX", "t1": 97, "t2": 111},
        {"code": "NIX", "t1": 102, "t2": 109},
        {"code": "CIX", "t1": 99, "t2": 112},
        {"code": "CMX", "t1": 137, "t2": 146},
        {"code": "SPI", "t1": 100, "t2": 100},
        {"code": "TVB", "t1": 137, "t2": 145},
        {"code": "TNB", "t1": 81, "t2": 91},
        {"code": "TTB", "t1": 110, "t2": 121},
    ],
}

DEMO_AI_SUITE = {
    "model_name": "Antigravity-Reasoning-8B",
    "baseline_version": "v2.3 (Base)",
    "candidate_version": "v2.4 (DPO + Strategic Prompting)",
    "benchmarks": [
        {"name": "MMLU-Pro", "baseline": 0.6540, "candidate": 0.6475, "n_items": 12000, "seed_variance": 0.000005},
        {"name": "GSM8K", "baseline": 0.7420, "candidate": 0.8350, "n_items": 1319, "seed_variance": 0.00001},
        {"name": "MATH-500", "baseline": 0.3410, "candidate": 0.3380, "n_items": 500, "seed_variance": 0.00002},
        {"name": "HumanEval", "baseline": 0.7130, "candidate": 0.7195, "n_items": 164, "seed_variance": 0.00005},
    ],
}


# ==============================================================================
# 8. CLI INTERFACE (MAIN)
# ==============================================================================

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="reliable_change_evaluator.py",
        description="Reliable Change Evaluator: Jacobson-Truax RCI, Chelune Practice Correction, and AI Benchmark CI/CD Gating Suite.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    subparsers = parser.add_subparsers(dest="command", help="Pilih subperintah evaluasi")

    # Command: rias2
    p_rias = subparsers.add_parser("rias2", help="Evaluasi asesmen ulang longitudinal RIAS-2 NU (8 Indeks)")
    p_rias.add_argument("--client", default="Client Case", help="Nama atau ID klien")
    p_rias.add_argument("--interval", choices=["3mo", "6mo", "12mo"], default="6mo", help="Interval uji ulang")
    p_rias.add_argument("--index", choices=list(RIAS2_INDICES.keys()), help="Evaluasi 1 indeks spesifik (e.g. CIX, VIX)")
    p_rias.add_argument("--t1", type=float, help="Skor Waktu 1 (jika memilih 1 indeks)")
    p_rias.add_argument("--t2", type=float, help="Skor Waktu 2 (jika memilih 1 indeks)")
    p_rias.add_argument("--practice-effect", type=float, help="Koreksi efek latihan kustom (D_practice)")
    p_rias.add_argument("--json", action="store_true", help="Keluarkan hasil dalam format JSON")

    # Command: ai-benchmark
    p_ai = subparsers.add_parser("ai-benchmark", help="Evaluasi perubahan performa model AI pada 1 benchmark")
    p_ai.add_argument("--name", default="Benchmark-X", help="Nama benchmark (misal: MMLU-Pro)")
    p_ai.add_argument("--base", type=float, required=True, help="Akurasi baseline (0.0 - 1.0, misal: 0.654)")
    p_ai.add_argument("--cand", type=float, required=True, help="Akurasi kandidat (0.0 - 1.0, misal: 0.6475)")
    p_ai.add_argument("--n", type=int, default=1000, help="Jumlah soal/item uji (N)")
    p_ai.add_argument("--seed-var", type=float, default=0.0, help="Varians instabilitas stokastik lintas-seed")
    p_ai.add_argument("--json", action="store_true", help="Output format JSON")

    # Command: ai-suite
    p_suite = subparsers.add_parser("ai-suite", help="Evaluasi multi-benchmark AI suite dari file JSON")
    p_suite.add_argument("--file", help="Path file konfigurasi suite JSON (opsional, gunakan demo jika kosong)")
    p_suite.add_argument("--json", action="store_true", help="Output format JSON")

    # Command: chelune
    p_che = subparsers.add_parser("chelune", help="Kalkulator murni Jacobson-Truax & Chelune Practice-Adjusted RCI")
    p_che.add_argument("--t1", type=float, required=True, help="Skor Waktu 1")
    p_che.add_argument("--t2", type=float, required=True, help="Skor Waktu 2")
    p_che.add_argument("--rxx", type=float, default=0.90, help="Reliabilitas instrumen (r_xx)")
    p_che.add_argument("--sd", type=float, default=15.0, help="Standar deviasi skala (default: 15)")
    p_che.add_argument("--practice", type=float, default=0.0, help="Nilai efek latihan rerata (D_practice)")

    # Command: rtm
    p_rtm = subparsers.add_parser("rtm", help="Dekomposisi Regresi ke Rerata (RTM) Kelley True Score")
    p_rtm.add_argument("--score", type=float, required=True, help="Skor teramati")
    p_rtm.add_argument("--rxx", type=float, default=0.95, help="Reliabilitas tes (r_xx)")
    p_rtm.add_argument("--mean", type=float, default=100.0, help="Rerata populasi (default: 100)")

    # Command: demo
    p_demo = subparsers.add_parser("demo", help="Jalankan skenario benchmark komprehensif (PAR 2026 Sample & AI Suite)")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.command or args.command == "demo":
        # Jalankan skenario demo lengkap
        print("\n" + "=" * 92)
        print(" DEMO 1: REKAPITULASI RESMI PAR 2026 RELIABLE CHANGE REPORT SAMPLE (RIAS-2 NU)")
        print("=" * 92)
        results = []
        for item in DEMO_SCENARIO_PAR_2026["scores"]:
            res = PsychometricEngine.evaluate_rias2_index(
                index_code=item["code"],
                score_t1=item["t1"],
                score_t2=item["t2"],
                interval=DEMO_SCENARIO_PAR_2026["interval"],
            )
            results.append(res)
        print(ReportFormatter.format_rias2_table(results, DEMO_SCENARIO_PAR_2026["client_name"]))

        print("\n" + "=" * 92)
        print(" DEMO 2: AI BENCHMARK CI/CD GATING & DIGITAL PRACTICE EFFECT DETECTOR")
        print("=" * 92)
        suite_res = AIEvaluationEngine.evaluate_suite(
            model_name=DEMO_AI_SUITE["model_name"],
            baseline_version=DEMO_AI_SUITE["baseline_version"],
            candidate_version=DEMO_AI_SUITE["candidate_version"],
            benchmark_configs=DEMO_AI_SUITE["benchmarks"],
        )
        print(ReportFormatter.format_ai_suite_table(suite_res))
        return 0

    if args.command == "rias2":
        if args.index:
            if args.t1 is None or args.t2 is None:
                print("Error: Argumen --t1 dan --t2 wajib diisi saat mengevaluasi indeks spesifik.")
                return 1
            res = PsychometricEngine.evaluate_rias2_index(
                index_code=args.index,
                score_t1=args.t1,
                score_t2=args.t2,
                interval=args.interval,
                custom_practice_effect=args.practice_effect,
            )
            if args.json:
                print(json.dumps(asdict(res), indent=2))
            else:
                print(ReportFormatter.format_rias2_table([res], args.client))
        else:
            # Gunakan 8 indeks default standar
            results = []
            for item in DEMO_SCENARIO_PAR_2026["scores"]:
                res = PsychometricEngine.evaluate_rias2_index(
                    index_code=item["code"],
                    score_t1=item["t1"],
                    score_t2=item["t2"],
                    interval=args.interval,
                )
                results.append(res)
            if args.json:
                print(json.dumps([asdict(r) for r in results], indent=2))
            else:
                print(ReportFormatter.format_rias2_table(results, args.client))
        return 0

    if args.command == "ai-benchmark":
        res = AIEvaluationEngine.evaluate_benchmark(
            benchmark_name=args.name,
            baseline_acc=args.base,
            candidate_acc=args.cand,
            n_items=args.n,
            seed_variance=args.seed_var,
        )
        if args.json:
            print(json.dumps(asdict(res), indent=2))
        else:
            suite = AISuiteAuditResult(
                model_name="Candidate Model",
                baseline_version="Base",
                candidate_version="Candidate",
                benchmarks=[res],
                composite_baseline=res.baseline_acc,
                composite_candidate=res.candidate_acc,
                composite_delta=res.delta_acc,
                composite_z=res.z_score,
                composite_p=res.p_value,
                composite_gating=res.gating_action,
                prompt_exploit_flag=False,
                summary_verdict=res.notes,
            )
            print(ReportFormatter.format_ai_suite_table(suite))
        return 0

    if args.command == "ai-suite":
        if args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                data = json.load(f)
            suite = AIEvaluationEngine.evaluate_suite(
                model_name=data.get("model_name", "Model"),
                baseline_version=data.get("baseline_version", "v1"),
                candidate_version=data.get("candidate_version", "v2"),
                benchmark_configs=data.get("benchmarks", []),
            )
        else:
            suite = AIEvaluationEngine.evaluate_suite(
                model_name=DEMO_AI_SUITE["model_name"],
                baseline_version=DEMO_AI_SUITE["baseline_version"],
                candidate_version=DEMO_AI_SUITE["candidate_version"],
                benchmark_configs=DEMO_AI_SUITE["benchmarks"],
            )

        if args.json:
            print(json.dumps(asdict(suite), indent=2))
        else:
            print(ReportFormatter.format_ai_suite_table(suite))
        return 0

    if args.command == "chelune":
        se_m = PsychometricEngine.calc_se_m(args.rxx, args.sd)
        se_diff = PsychometricEngine.calc_se_diff(args.rxx, args.sd)
        raw_delta = args.t2 - args.t1
        adj_delta = raw_delta - args.practice
        raw_z = raw_delta / se_diff if se_diff > 0 else 0.0
        adj_z = adj_delta / se_diff if se_diff > 0 else 0.0
        raw_p = z_to_p_value(raw_z)
        adj_p = z_to_p_value(adj_z)

        print(f"\n--- KALKULASI RCI CHELUNE ET AL. (1993) ---")
        print(f"Skor T1: {args.t1:.1f} | Skor T2: {args.t2:.1f} | Selisih Mentah: {raw_delta:+.1f}")
        print(f"Reliabilitas (r_xx): {args.rxx:.3f} | Skala SD: {args.sd:.1f}")
        print(f"Standard Error of Measurement (SE_m): {se_m:.3f} poin")
        print(f"Standard Error of Difference (SE_diff): {se_diff:.3f} poin")
        print(f"Minimum Detectable Change (MDC 95%): {1.96 * se_diff:.2f} poin")
        print(f"---")
        print(f"Sebelum Koreksi: Z = {raw_z:+.3f} (p = {raw_p:.4f}, status: {classify_p_value(raw_p, raw_z)[0]})")
        print(f"Efek Latihan (D_prac): {args.practice:+.2f} poin -> Selisih Terkoreksi: {adj_delta:+.2f} poin")
        print(f"Setelah Koreksi: Z = {adj_z:+.3f} (p = {adj_p:.4f}, status: {classify_p_value(adj_p, adj_z)[0]})")
        return 0

    if args.command == "rtm":
        true_score = PsychometricEngine.calc_kelley_true_score(args.score, args.rxx, args.mean)
        expected_rtm = PsychometricEngine.calc_expected_rtm_shift(args.score, args.rxx, args.mean)
        print(f"\n--- ESTIMASI TRUE SCORE KELLEY & REGRESI KE RERATA ---")
        print(f"Skor Teramati (X): {args.score:.1f}")
        print(f"Rerata Populasi (μ): {args.mean:.1f} | Reliabilitas (r_xx): {args.rxx:.3f}")
        print(f"Estimasi Skor Sejati (T_hat): {true_score:.2f}")
        print(f"Deviasi dari Mean: {args.score - args.mean:+.2f} poin")
        print(f"Ekspektasi Pergeseran RTM pada Retest: {expected_rtm:+.2f} poin menuju rata-rata.")
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
