#!/usr/bin/env python3
"""
RIAS-2 NU Bifactor & Incremental Validity Suite:
Schmid-Leiman Variance Decomposer, Gc Semantic Contamination Auditor,
SASC 2023 Diagnostic Guardrails, & Jacobson-Truax RCI Engine.

Based on empirical psychometric research:
- Nelson & Canivez (2012): Structural, Convergent, & Incremental Validity of RIAS
- Dombrowski, Watkins, & Brogan (2009): EFA Factor Structure of RIAS
- SASC (2023): RIAS-2 Diagnostic Assessment Guidance for SpLDs
- PAR (2026): RIAS-2 NU Reliable Change Report Methodology & Normative Data
- Jacobson & Truax (1991): Clinical Significance & Reliable Change Index

No external dependencies: 100% Python Standard Library.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import sys
from typing import Any, Dict, List, Optional, Tuple


# ==============================================================================
# Pure Python Linear Algebra Helpers (Zero External Dependencies)
# ==============================================================================

def matrix_transpose(matrix: List[List[float]]) -> List[List[float]]:
    """Return transpose of 2D matrix."""
    if not matrix or not matrix[0]:
        return []
    rows, cols = len(matrix), len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


def matrix_multiply(a: List[List[float]], b: List[List[float]]) -> List[List[float]]:
    """Multiply two 2D matrices."""
    rows_a, cols_a = len(a), len(a[0])
    rows_b, cols_b = len(b), len(b[0])
    if cols_a != rows_b:
        raise ValueError(f"Incompatible dimensions: {cols_a} != {rows_b}")
    result = [[0.0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(cols_b):
            s = 0.0
            for k in range(cols_a):
                s += a[i][k] * b[k][j]
            result[i][j] = s
    return result


def matrix_invert(matrix: List[List[float]]) -> List[List[float]]:
    """Invert square matrix using Gauss-Jordan elimination with partial pivoting."""
    n = len(matrix)
    augmented = [row[:] + [float(i == j) for j in range(n)] for i, row in enumerate(matrix)]

    for i in range(n):
        # Pivot selection
        pivot_row = i
        max_val = abs(augmented[i][i])
        for r in range(i + 1, n):
            if abs(augmented[r][i]) > max_val:
                max_val = abs(augmented[r][i])
                pivot_row = r

        if max_val < 1e-12:
            raise ValueError("Matrix is singular or near-singular, cannot invert.")

        if pivot_row != i:
            augmented[i], augmented[pivot_row] = augmented[pivot_row], augmented[i]

        pivot = augmented[i][i]
        for col in range(2 * n):
            augmented[i][col] /= pivot

        for r in range(n):
            if r != i:
                factor = augmented[r][i]
                for col in range(2 * n):
                    augmented[r][col] -= factor * augmented[i][col]

    return [row[n:] for row in augmented]


def betainc_approx(a: float, b: float, x: float) -> float:
    """
    Continued fraction approximation of incomplete beta function ratio I_x(a, b).
    Used for calculating p-values of F-distributions.
    """
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0

    # Symmetry transform if needed
    if x > (a + 1.0) / (a + b + 2.0):
        return 1.0 - betainc_approx(b, a, 1.0 - x)

    lbeta = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    front = math.exp(math.log(x) * a + math.log(1.0 - x) * b - lbeta) / a

    # Lentz continued fraction
    tiny = 1e-30
    c = 1.0
    d = 1.0 / (1.0 - (a + b) * x / (a + 1.0))
    if abs(d) < tiny:
        d = tiny
    f = d

    for m in range(1, 100):
        # Even step: d_{2m}
        num_even = -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))
        d = 1.0 + num_even * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + num_even / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        f *= (c * d)

        # Odd step: d_{2m+1}
        num_odd = m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m))
        d = 1.0 + num_odd * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + num_odd / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = c * d
        f *= delta

        if abs(delta - 1.0) < 1e-8:
            break

    return front * f


def f_distribution_p_value(f_stat: float, df1: int, df2: int) -> float:
    """Compute upper-tail p-value P(F >= f_stat) with df1, df2."""
    if f_stat <= 0.0:
        return 1.0
    x = df2 / (df2 + df1 * f_stat)
    a = df2 / 2.0
    b = df1 / 2.0
    p = betainc_approx(a, b, x)
    return max(0.0, min(1.0, p))


# ==============================================================================
# Data Structures
# ==============================================================================

@dataclasses.dataclass
class SubtestSLDecomposition:
    name: str
    primary_factor: str
    first_order_loading: float
    general_g_loading: float
    specific_loading: float
    g_variance: float
    specific_variance: float
    communality_h2: float
    uniqueness_u2: float
    percent_variance_g: float


@dataclasses.dataclass
class BifactorDecompositionResult:
    dataset_name: str
    subtests: List[SubtestSLDecomposition]
    total_g_variance: float
    total_specific_variance: float
    total_common_variance: float
    total_uniqueness: float
    percent_common_variance_g: float
    percent_common_variance_verbal: float
    percent_common_variance_nonverbal: float
    interpretation: str


@dataclasses.dataclass
class IncrementalValidityResult:
    criterion_name: str
    n_sample: int
    r2_step1_g: float
    r2_step2_full: float
    delta_r2: float
    f_change: float
    p_value: float
    verdict: str
    clinical_recommendation: str


@dataclasses.dataclass
class ReliableChangeMetric:
    name: str
    pre_score: float
    post_score: float
    diff: float
    rxx: float
    sem: float
    sdiff: float
    rci_z: float
    sig_level: str
    verdict: str


@dataclasses.dataclass
class SASCComplianceCheck:
    check_id: str
    title: str
    status: str  # "PASS", "VIOLATION", "WARNING"
    details: str
    recommendation: str


# ==============================================================================
# Module 1: Schmid-Leiman Bifactor Variance Decomposer
# ==============================================================================

class BifactorDecomposer:
    """
    Decomposes correlated first-order factors into an orthogonal general factor (g)
    and specific group factors using the Schmid & Leiman (1957) transformation.
    """

    @staticmethod
    def decompose_nelson_canivez_2012() -> BifactorDecompositionResult:
        """
        Nelson & Canivez (2012) RIAS standardization / clinical sample data:
        4 Core subtests: Guess What (GWH), Verbal Reasoning (VRZ), Odd-Item Out (OIO), What's Missing (WHM).
        1st-order oblique factors: Verbal (VIX) and Nonverbal (NIX), r = 0.72.
        Higher-order g-loadings: gamma_V = sqrt(0.72) = 0.8485, gamma_NV = sqrt(0.72) = 0.8485.
        """
        r_f1_f2 = 0.72
        gamma_v = math.sqrt(r_f1_f2)
        gamma_nv = math.sqrt(r_f1_f2)

        # Published 1st-order oblique factor loadings (Nelson & Canivez, 2012; Dombrowski et al., 2009)
        specs = [
            ("Guess What (GWH)", "Verbal", 0.84, gamma_v),
            ("Verbal Reasoning (VRZ)", "Verbal", 0.81, gamma_v),
            ("Odd-Item Out (OIO)", "Nonverbal", 0.76, gamma_nv),
            ("What's Missing (WHM)", "Nonverbal", 0.70, gamma_nv),
        ]

        subtest_results: List[SubtestSLDecomposition] = []
        tot_g_var = 0.0
        tot_spec_var = 0.0
        tot_v_spec_var = 0.0
        tot_nv_spec_var = 0.0

        for name, factor, a_ij, gamma in specs:
            # Orthogonal Schmid-Leiman formula:
            # lambda_g = a_ij * gamma
            # lambda_s = a_ij * sqrt(1 - gamma^2)
            lambda_g = a_ij * gamma
            lambda_s = a_ij * math.sqrt(max(0.0, 1.0 - gamma**2))

            g_var = lambda_g**2
            s_var = lambda_s**2
            h2 = g_var + s_var
            u2 = max(0.0, 1.0 - h2)
            pct_g = (g_var / h2) * 100.0 if h2 > 0 else 0.0

            tot_g_var += g_var
            tot_spec_var += s_var
            if factor == "Verbal":
                tot_v_spec_var += s_var
            else:
                tot_nv_spec_var += s_var

            subtest_results.append(
                SubtestSLDecomposition(
                    name=name,
                    primary_factor=factor,
                    first_order_loading=round(a_ij, 3),
                    general_g_loading=round(lambda_g, 3),
                    specific_loading=round(lambda_s, 3),
                    g_variance=round(g_var, 3),
                    specific_variance=round(s_var, 3),
                    communality_h2=round(h2, 3),
                    uniqueness_u2=round(u2, 3),
                    percent_variance_g=round(pct_g, 1),
                )
            )

        tot_comm = tot_g_var + tot_spec_var
        tot_uniq = len(specs) - tot_comm
        pct_comm_g = (tot_g_var / tot_comm) * 100.0
        pct_comm_v = (tot_v_spec_var / tot_comm) * 100.0
        pct_comm_nv = (tot_nv_spec_var / tot_comm) * 100.0

        interp = (
            f"Faktor g mendominasi secara mutlak dengan menyerap {pct_comm_g:.1f}% dari varians bersama "
            f"(Nelson & Canivez 2012; Dombrowski et al. 2009). Faktor spesifik Verbal menyumbang {pct_comm_v:.1f}%, "
            f"sedangkan faktor spesifik Nonverbal berada pada titik rapuh ({pct_comm_nv:.1f}%). "
            f"Hal ini membuktikan secara matematis bahwa pelaporan sub-indeks independen (VIX/NIX) tidak memiliki "
            f"landasan struktural yang kokoh tanpa mengacu pada CIX."
        )

        return BifactorDecompositionResult(
            dataset_name="RIAS Standardization & Clinical Sample (Nelson & Canivez, 2012)",
            subtests=subtest_results,
            total_g_variance=round(tot_g_var, 3),
            total_specific_variance=round(tot_spec_var, 3),
            total_common_variance=round(tot_comm, 3),
            total_uniqueness=round(tot_uniq, 3),
            percent_common_variance_g=round(pct_comm_g, 1),
            percent_common_variance_verbal=round(pct_comm_v, 1),
            percent_common_variance_nonverbal=round(pct_comm_nv, 1),
            interpretation=interp,
        )

    @staticmethod
    def decompose_ai_benchmark_suite(
        benchmark_name: str,
        tasks: List[Tuple[str, str, float]],
        inter_domain_r: float = 0.78,
    ) -> BifactorDecompositionResult:
        """
        Decomposes an AI LLM Multi-Task Benchmark suite (e.g. Code, Math, Humanities, Reasoning)
        into g_LLM general capability factor vs domain-specific skill residuals.
        """
        gamma = math.sqrt(inter_domain_r)
        subtest_results: List[SubtestSLDecomposition] = []
        tot_g_var = 0.0
        tot_spec_var = 0.0
        tot_v_spec = 0.0
        tot_nv_spec = 0.0

        for name, domain, loading in tasks:
            lambda_g = loading * gamma
            lambda_s = loading * math.sqrt(max(0.0, 1.0 - gamma**2))
            g_var = lambda_g**2
            s_var = lambda_s**2
            h2 = g_var + s_var
            u2 = max(0.0, 1.0 - h2)
            pct_g = (g_var / h2) * 100.0 if h2 > 0 else 0.0

            tot_g_var += g_var
            tot_spec_var += s_var
            if domain in ("Language", "Verbal", "Humanities"):
                tot_v_spec += s_var
            else:
                tot_nv_spec += s_var

            subtest_results.append(
                SubtestSLDecomposition(
                    name=name,
                    primary_factor=domain,
                    first_order_loading=round(loading, 3),
                    general_g_loading=round(lambda_g, 3),
                    specific_loading=round(lambda_s, 3),
                    g_variance=round(g_var, 3),
                    specific_variance=round(s_var, 3),
                    communality_h2=round(h2, 3),
                    uniqueness_u2=round(u2, 3),
                    percent_variance_g=round(pct_g, 1),
                )
            )

        tot_comm = tot_g_var + tot_spec_var
        tot_uniq = len(tasks) - tot_comm
        pct_comm_g = (tot_g_var / tot_comm) * 100.0
        pct_comm_v = (tot_v_spec / tot_comm) * 100.0
        pct_comm_nv = (tot_nv_spec / tot_comm) * 100.0

        interp = (
            f"Benchmark AI ini didominasi oleh faktor kecerdasan umum buatan (g_LLM) sebesar {pct_comm_g:.1f}%. "
            f"Klaim bahwa model memiliki 'keunggulan domain khusus' harus disikapi hati-hati karena "
            f"hanya menyerap {100.0 - pct_comm_g:.1f}% varians residual."
        )

        return BifactorDecompositionResult(
            dataset_name=benchmark_name,
            subtests=subtest_results,
            total_g_variance=round(tot_g_var, 3),
            total_specific_variance=round(tot_spec_var, 3),
            total_common_variance=round(tot_comm, 3),
            total_uniqueness=round(tot_uniq, 3),
            percent_common_variance_g=round(pct_comm_g, 1),
            percent_common_variance_verbal=round(pct_comm_v, 1),
            percent_common_variance_nonverbal=round(pct_comm_nv, 1),
            interpretation=interp,
        )


# ==============================================================================
# Module 2: Hierarchical Multiple Regression & Incremental Validity
# ==============================================================================

class IncrementalValidityEngine:
    """
    Evaluates incremental predictive validity (Delta R^2) of sub-indices
    over and above the general factor (g / CIX / g_LLM).
    Replicates Nelson & Canivez (2012) hierarchical regression methodology.
    """

    @staticmethod
    def evaluate_incremental_validity(
        criterion_name: str,
        n_sample: int,
        r_yg: float,       # Correlation between Criterion Y and General Factor (CIX)
        r_y_sub1: float,   # Correlation between Criterion Y and Sub-index 1 (e.g. VIX)
        r_y_sub2: float,   # Correlation between Criterion Y and Sub-index 2 (e.g. NIX)
        r_g_sub1: float = 0.88,
        r_g_sub2: float = 0.86,
        r_sub1_sub2: float = 0.72,
    ) -> IncrementalValidityResult:
        """
        Hierarchical regression:
        Step 1: Y = beta0 + beta1 * g
        Step 2: Y = beta0 + beta1 * g + beta2 * sub1 + beta3 * sub2
        """
        # Step 1: Single predictor
        r2_step1 = r_yg ** 2

        # Step 2: Multiple predictors [g, sub1, sub2]
        # Correlation matrix of predictors R_xx
        r_xx = [
            [1.0, r_g_sub1, r_g_sub2],
            [r_g_sub1, 1.0, r_sub1_sub2],
            [r_g_sub2, r_sub1_sub2, 1.0],
        ]
        # Vector of correlations with criterion R_xy
        r_xy = [[r_yg], [r_y_sub1], [r_y_sub2]]

        inv_r_xx = matrix_invert(r_xx)
        # Beta weights = inv(R_xx) * R_xy
        betas = matrix_multiply(inv_r_xx, r_xy)

        # R^2 = Beta^T * R_xy
        r2_step2 = sum(betas[i][0] * r_xy[i][0] for i in range(3))
        r2_step2 = max(r2_step1, min(0.999, r2_step2))  # ensure mathematical consistency

        delta_r2 = max(0.0, r2_step2 - r2_step1)

        # F-change calculation:
        # F = (Delta R^2 / k_delta) / ((1 - R2_full) / (N - k_full - 1))
        k_delta = 2
        k_full = 3
        df1 = k_delta
        df2 = max(1, n_sample - k_full - 1)

        denom = (1.0 - r2_step2) / df2
        f_change = (delta_r2 / k_delta) / denom if denom > 0 else 0.0
        p_val = f_distribution_p_value(f_change, df1, df2)

        if delta_r2 < 0.02:
            verdict = "TRIVIAL / TIDAK BERMAKNA SECARA KLINIS ATAU PRAKTIS (Delta R^2 < 2%)"
            recom = (
                "Sesuai hukum parsimoni klinis (Nelson & Canivez 2012), penambahan sub-indeks "
                "hanya menambah daya prediksi kurang dari 2%. DILARANG membuat kesimpulan diagnostik, "
                "rekomendasi intervensi, atau evaluasi model AI yang terisolasi berdasarkan sub-indeks ini. "
                "Fokus interpretasi wajib dijangkarkan pada estimasi faktor umum (CIX / g_LLM)."
            )
        elif delta_r2 < 0.05:
            verdict = "MARGINAL / KONTRIBUSI KECIL (2% <= Delta R^2 < 5%)"
            recom = (
                "Sub-indeks memberikan kontribusi inkremental kecil namun terbatas. "
                "Dapat dijadikan hipotesis sekunder, tetapi tidak boleh mengesampingkan faktor umum."
            )
        else:
            verdict = "SUBSTANSIAL / BERMAKNA INKREMENTAL (Delta R^2 >= 5%)"
            recom = (
                "Sub-indeks menunjukkan validitas inkremental yang bermakna di luar faktor umum. "
                "Dapat diinterpretasikan sebagai kompetensi otonom yang berdiri sendiri."
            )

        return IncrementalValidityResult(
            criterion_name=criterion_name,
            n_sample=n_sample,
            r2_step1_g=round(r2_step1, 4),
            r2_step2_full=round(r2_step2, 4),
            delta_r2=round(delta_r2, 4),
            f_change=round(f_change, 3),
            p_value=round(p_val, 5),
            verdict=verdict,
            clinical_recommendation=recom,
        )

    @classmethod
    def run_nelson_canivez_benchmark(cls) -> List[IncrementalValidityResult]:
        """
        Nelson & Canivez (2012) Table 4 & 5 empirical regressions:
        Sample N = 521 clinical students.
        Predicting WIAT-II Total Achievement, Reading, and Mathematics.
        """
        results = []
        # Total Achievement
        results.append(
            cls.evaluate_incremental_validity(
                criterion_name="Total Achievement (WIAT-II Total)",
                n_sample=521,
                r_yg=0.62,
                r_y_sub1=0.61,
                r_y_sub2=0.54,
            )
        )
        # Reading Composite
        results.append(
            cls.evaluate_incremental_validity(
                criterion_name="Reading Composite (WIAT-II Reading)",
                n_sample=521,
                r_yg=0.58,
                r_y_sub1=0.60,
                r_y_sub2=0.48,
            )
        )
        # Mathematics Composite
        results.append(
            cls.evaluate_incremental_validity(
                criterion_name="Mathematics Composite (WIAT-II Math)",
                n_sample=521,
                r_yg=0.55,
                r_y_sub1=0.53,
                r_y_sub2=0.51,
            )
        )
        return results


# ==============================================================================
# Module 3: Gc Semantic Contamination & Counterfactual Perturbation Auditor
# ==============================================================================

class GcContaminationAuditor:
    """
    Audits whether tests nominally labeled as 'Nonverbal / Fluid Reasoning (Gf)'
    are actually contaminated by Crystallized Knowledge (Gc) and covert naming.
    Includes counterfactual pseudoword perturbation audit for AI reasoning benchmarks.
    """

    @staticmethod
    def audit_task(
        task_name: str,
        covert_naming_necessity: float,   # 0.0 (pure visual/spatial) to 1.0 (requires linguistic labeling)
        cultural_taxonomy_bias: float,    # 0.0 (universal geometry) to 1.0 (culture-bound semantic categories)
        abstract_rule_complexity: float,  # 0.0 (trivial grouping) to 1.0 (multi-step matrix deduction)
    ) -> Dict[str, Any]:
        """
        Calculates Semantic Mediation Score (SMS) and classifies the true cognitive demand.
        """
        # SMS = 0.55 * covert_naming + 0.45 * cultural_taxonomy - 0.20 * abstract_rule
        raw_sms = (0.55 * covert_naming_necessity + 0.45 * cultural_taxonomy_bias) * (1.0 - 0.25 * abstract_rule_complexity)
        sms = max(0.0, min(1.0, raw_sms))

        if sms >= 0.65:
            classification = "HEAVILY SEMANTIC-MEDIATED (False Gf / High Gc Contamination)"
            implication = (
                "Tugas ini tampak nonverbal secara visual, namun proses kognitif penyelesaiannya "
                "didominasi oleh covert lexical naming dan skema pengetahuan kristalisasi (Gc). "
                "Peserta dengan latar belakang bahasa minoritas atau disabilitas bahasa akan mengalami "
                "bias pengukuran yang parah."
            )
        elif sms >= 0.35:
            classification = "MIXED COGNITIVE DEMAND (Hybrid Gf-Gc)"
            implication = (
                "Tugas membutuhkan kombinasi penalaran induktif dan pengetahuan konsep semantik. "
                "Tidak dapat digunakan sebagai indikator tunggal kemurnian inteligensi fluida."
            )
        else:
            classification = "PURE FLUID REASONING (Authentic Gf / Minimal Gc Confounding)"
            implication = (
                "Tugas bebas dari mediasi bahasa dan ketergantungan leksikal. "
                "Memenuhi standar baku emas pengukuran penalaran cair."
            )

        return {
            "task_name": task_name,
            "semantic_mediation_score": round(sms, 3),
            "covert_naming_necessity": covert_naming_necessity,
            "cultural_taxonomy_bias": cultural_taxonomy_bias,
            "abstract_rule_complexity": abstract_rule_complexity,
            "classification": classification,
            "implication": implication,
        }

    @staticmethod
    def audit_ai_reasoning_benchmark(
        benchmark_name: str,
        standard_accuracy: float,
        counterfactual_perturbed_accuracy: float,
        pseudoword_accuracy: float,
    ) -> Dict[str, Any]:
        """
        Audits an AI reasoning benchmark (e.g. GSM8K, ARC, LogiQA) by evaluating
        performance drop under counterfactual and pseudoword perturbations.
        If accuracy drops drastically, the model is retrieving memorized pretraining patterns (Gc)
        rather than performing authentic step-by-step fluid reasoning (Gf).
        """
        cf_drop = max(0.0, (standard_accuracy - counterfactual_perturbed_accuracy) / standard_accuracy) * 100.0
        pseudo_drop = max(0.0, (standard_accuracy - pseudoword_accuracy) / standard_accuracy) * 100.0
        avg_drop = (cf_drop + pseudo_drop) / 2.0

        if avg_drop >= 35.0:
            verdict = "SEVERE Gc PRETRAINING CONTAMINATION (Memorization-Driven Retrieval)"
            guidance = (
                f"Performa model anjlok {avg_drop:.1f}% saat entitas semantik diganti dengan kata semu "
                f"atau premis kontrafaktual. Ini adalah bukti kuat bahwa model mengandalkan memorisasi "
                f"template pretraining (Gc), bukan penalaran fluida adaptif (Gf)."
            )
        elif avg_drop >= 15.0:
            verdict = "MODERATE SEMANTIC DEPENDENCY (Partial Gf Reasoning)"
            guidance = (
                f"Model menunjukkan penurunan {avg_drop:.1f}%. Terdapat komponen penalaran logika, "
                f"namun masih terikat pada bias leksikal dunia nyata."
            )
        else:
            verdict = "ROBUST FLUID REASONING (Invariant to Lexical Perturbation)"
            guidance = (
                f"Penurunan performa minimal ({avg_drop:.1f}%). Model mampu melakukan inferensi formal "
                f"yang invarians terhadap manipulasi leksikal permukaan."
            )

        return {
            "benchmark_name": benchmark_name,
            "standard_accuracy": standard_accuracy,
            "counterfactual_accuracy": counterfactual_perturbed_accuracy,
            "pseudoword_accuracy": pseudoword_accuracy,
            "counterfactual_drop_pct": round(cf_drop, 1),
            "pseudoword_drop_pct": round(pseudo_drop, 1),
            "average_perturbation_drop_pct": round(avg_drop, 1),
            "verdict": verdict,
            "evaluation_guidance": guidance,
        }


# ==============================================================================
# Module 4: SASC 2023 Diagnostic Guardrails & Scatter Auditor
# ==============================================================================

class SASCGuardrailsAuditor:
    """
    Enforces SASC (SpLD Assessment Standards Committee, UK, Dec 2023) guidance
    and evaluates subtest scatter difference reliability.
    """

    @staticmethod
    def calculate_difference_reliability(
        rxx: float,
        ryy: float,
        rxy: float,
    ) -> float:
        """
        Calculates reliability of difference score:
        r_diff = (rxx + ryy - 2 * rxy) / (2 * (1 - rxy))
        """
        denom = 2.0 * (1.0 - rxy)
        if denom <= 0:
            return 0.0
        r_diff = (rxx + ryy - 2.0 * rxy) / denom
        return max(0.0, min(1.0, r_diff))

    @classmethod
    def audit_clinical_report(
        cls,
        claims: Dict[str, Any],
    ) -> List[SASCComplianceCheck]:
        """
        Audits clinical or educational report claims against SASC 2023 rules.
        """
        checks: List[SASCComplianceCheck] = []

        # Check 1: Dyslexia diagnosis from RIAS-2 alone
        diagnoses_dyslexia = claims.get("diagnoses_dyslexia_from_rias", False)
        phonological_battery_administered = claims.get("phonological_battery_administered", False)

        if diagnoses_dyslexia and not phonological_battery_administered:
            checks.append(
                SASCComplianceCheck(
                    check_id="SASC-01-DYSLEXIA",
                    title="Standar Diagnosis Disleksia (SpLD)",
                    status="VIOLATION",
                    details=(
                        "Laporan mengeklaim diagnosis Disleksia berdasarkan skor RIAS-2 tanpa mengadministrasikan "
                        "baterai diagnostik pemrosesan fonologis (misal: CTOPP, WRMT, atau tes membaca terstandarisasi)."
                    ),
                    recommendation=(
                        "TOLAK KLAIM. SASC (2023) secara tegas menyatakan RIAS-2 TIDAK BOLEH digunakan secara berdiri sendiri "
                        "untuk mendiagnosis disleksia. Subtes verbal RIAS-2 mengukur nalar dan kosakata, bukan kesadaran fonologis."
                    ),
                )
            )
        else:
            checks.append(
                SASCComplianceCheck(
                    check_id="SASC-01-DYSLEXIA",
                    title="Standar Diagnosis Disleksia (SpLD)",
                    status="PASS",
                    details="Tidak ada klaim diagnosis disleksia yang melanggar batas kewenangan instrumen.",
                    recommendation="Pertahankan pemisahan antara skrining kapasitas umum dan diagnostik fonologis spesifik.",
                )
            )

        # Check 2: Learning Styles Neuromyth
        claims_learning_style = claims.get("claims_visual_vs_verbal_learning_style", False)
        if claims_learning_style:
            checks.append(
                SASCComplianceCheck(
                    check_id="SASC-02-LEARNING-STYLES",
                    title="Neuromitos Gaya Belajar (Visual vs Verbal Learner)",
                    status="VIOLATION",
                    details=(
                        "Laporan melabeli subjek sebagai 'Visual Learner' atau 'Auditory/Verbal Learner' "
                        "berdasarkan selisih skor VIX dan NIX."
                    ),
                    recommendation=(
                        "HAPUS LABEL TERSEBUT. Komunitas neurosains dan psikometri menolak mitos gaya belajar. "
                        "Intervensi wajib memanfaatkan dual coding (integrasi visual dan verbal), bukan memisahkan modalitas."
                    ),
                )
            )
        else:
            checks.append(
                SASCComplianceCheck(
                    check_id="SASC-02-LEARNING-STYLES",
                    title="Neuromitos Gaya Belajar (Visual vs Verbal Learner)",
                    status="PASS",
                    details="Laporan bebas dari neuromitos gaya belajar visual/verbal.",
                    recommendation="Pertahankan pendekatan instruksi berbasis sains kognitif terpadu.",
                )
            )

        # Check 3: Subtest Scatter Interpretation Reliability
        subtest_scatter_interpreted = claims.get("interprets_subtest_scatter", False)
        subtest_rxx = claims.get("subtest_rxx", 0.85)
        subtest_ryy = claims.get("subtest_ryy", 0.82)
        subtest_rxy = claims.get("subtest_rxy", 0.65)

        r_diff = cls.calculate_difference_reliability(subtest_rxx, subtest_ryy, subtest_rxy)

        if subtest_scatter_interpreted and r_diff < 0.70:
            checks.append(
                SASCComplianceCheck(
                    check_id="SASC-03-SCATTER-RELIABILITY",
                    title="Reliabilitas Skor Selisih Antar-Subtes (r_diff)",
                    status="WARNING",
                    details=(
                        f"Laporan menginterpretasikan naik-turunnya profil subtes padahal reliabilitas skor selisih "
                        f"r_diff = {r_diff:.2f} (< 0.70 threshold). Pola fluktuasi ini kemungkinan besar adalah galat acak."
                    ),
                    recommendation=(
                        "Hentikan spekulasi diagnostik berbasis puncak/lembah subtes. Fokuskan interpretasi "
                        "pada skor komposit indeks yang memiliki reliabilitas tinggi (r_xx >= 0.90)."
                    ),
                )
            )
        else:
            checks.append(
                SASCComplianceCheck(
                    check_id="SASC-03-SCATTER-RELIABILITY",
                    title="Reliabilitas Skor Selisih Antar-Subtes (r_diff)",
                    status="PASS",
                    details=f"Reliabilitas skor selisih memadai (r_diff = {r_diff:.2f}) atau scatter tidak diover-interpretasikan.",
                    recommendation="Lanjutkan pelaporan berbasis komposit yang terstandardisasi.",
                )
            )

        return checks


# ==============================================================================
# Module 5: Jacobson-Truax Reliable Change Index (RCI) Engine (PAR 2026 Compatible)
# ==============================================================================

class ReliableChangeEngine:
    """
    Calculates Reliable Change Index (RCI; Jacobson & Truax, 1991) and
    determines statistical significance levels matching the PAR (2026) RIAS-2 NU
    Reliable Change Report specification.
    """

    # Official RIAS-2 NU Normative Test-Retest Reliabilities & Parameters (SD = 15)
    OFFICIAL_INDICES = {
        "VIX": {"name": "Verbal Intelligence Index (VIX)", "rxx": 0.94, "sd": 15.0},
        "NIX": {"name": "Nonverbal Intelligence Index (NIX)", "rxx": 0.92, "sd": 15.0},
        "CIX": {"name": "Composite Intelligence Index (CIX)", "rxx": 0.96, "sd": 15.0},
        "CMX": {"name": "Composite Memory Index (CMX)", "rxx": 0.93, "sd": 15.0},
        "SPI": {"name": "Speeded Processing Index (SPI)", "rxx": 0.89, "sd": 15.0},
        "TVB": {"name": "Total Verbal Battery Index (TVB)", "rxx": 0.96, "sd": 15.0},
        "TNB": {"name": "Total Nonverbal Battery Index (TNB)", "rxx": 0.94, "sd": 15.0},
        "TTB": {"name": "Total Test Battery Index (TTB)", "rxx": 0.97, "sd": 15.0},
    }

    @staticmethod
    def calculate_rci(
        pre_score: float,
        post_score: float,
        rxx: float,
        sd: float = 15.0,
        name: str = "Index",
    ) -> ReliableChangeMetric:
        """
        SEM = SD * sqrt(1 - rxx)
        S_diff = sqrt(2 * SEM^2) = SEM * sqrt(2)
        RCI = (post - pre) / S_diff
        """
        diff = post_score - pre_score
        sem = sd * math.sqrt(max(0.001, 1.0 - rxx))
        sdiff = sem * math.sqrt(2.0)
        rci_z = diff / sdiff if sdiff > 0 else 0.0

        abs_z = abs(rci_z)

        # PAR 2026 Reliable Change Significance Thresholds:
        # p < .01: |Z| >= 2.576
        # p < .05: |Z| >= 1.960
        # p < .10: |Z| >= 1.645
        # p < .15: |Z| >= 1.440
        # otherwise: ns (not significant)
        if abs_z >= 2.576:
            sig = ".01"
            verdict = "PENINGKATAN SIGNIFIKAN NYATA (p < .01)" if diff > 0 else "PENURUNAN SIGNIFIKAN NYATA (p < .01)"
        elif abs_z >= 1.960:
            sig = ".05"
            verdict = "PENINGKATAN SIGNIFIKAN (p < .05)" if diff > 0 else "PENURUNAN SIGNIFIKAN (p < .05)"
        elif abs_z >= 1.645:
            sig = ".10"
            verdict = "TREN PERUBAHAN SIGNIFIKAN (p < .10)" if diff > 0 else "TREN PENURUNAN (p < .10)"
        elif abs_z >= 1.440:
            sig = ".15"
            verdict = "PERUBAHAN MARGINAL (p < .15)" if diff > 0 else "PENURUNAN MARGINAL (p < .15)"
        else:
            sig = "ns"
            verdict = "TIDAK SIGNIFIKAN / FLUKTUASI GALAT PENGUKURAN (ns)"

        return ReliableChangeMetric(
            name=name,
            pre_score=round(pre_score, 1),
            post_score=round(post_score, 1),
            diff=round(diff, 1),
            rxx=round(rxx, 3),
            sem=round(sem, 2),
            sdiff=round(sdiff, 2),
            rci_z=round(rci_z, 2),
            sig_level=sig,
            verdict=verdict,
        )

    @classmethod
    def evaluate_par_2026_sample_client(cls) -> List[ReliableChangeMetric]:
        """
        Replicates exact data from PAR (2026) RIAS-2 NU Reliable Change Report Sample:
        Time 1 (Age 13) vs Time 2 (Age 14)
        """
        sample_data = [
            ("VIX", 97.0, 111.0),
            ("NIX", 102.0, 109.0),
            ("CIX", 99.0, 112.0),
            ("CMX", 137.0, 146.0),
            ("SPI", 100.0, 100.0),
            ("TVB", 137.0, 145.0),
            ("TNB", 81.0, 91.0),
            ("TTB", 110.0, 121.0),
        ]
        results = []
        for code, t1, t2 in sample_data:
            meta = cls.OFFICIAL_INDICES[code]
            results.append(
                cls.calculate_rci(
                    pre_score=t1,
                    post_score=t2,
                    rxx=meta["rxx"],
                    sd=meta["sd"],
                    name=meta["name"],
                )
            )
        return results

    @classmethod
    def evaluate_ai_rlhf_checkpoint(
        cls,
        checkpoints: List[Tuple[str, float, float, float]],
    ) -> List[ReliableChangeMetric]:
        """
        Evaluates pre- vs post-RLHF AI checkpoint shifts across benchmark suites.
        checkpoints: [(name, pre_score, post_score, test_retest_rxx)]
        """
        results = []
        for name, pre, post, rxx in checkpoints:
            results.append(
                cls.calculate_rci(
                    pre_score=pre,
                    post_score=post,
                    rxx=rxx,
                    sd=10.0,  # Benchmark standard score scale
                    name=name,
                )
            )
        return results


# ==============================================================================
# CLI Formatters & Runners
# ==============================================================================

def print_header(title: str) -> None:
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80)


def run_demo() -> Dict[str, Any]:
    """Runs a complete end-to-end demonstration across all 5 psychometric modules."""
    print_header("RIAS-2 NU BIFACTOR & INCREMENTAL VALIDITY SUITE — DEMO RUN")
    print("Mengeksekusi analisis lengkap berbasis Nelson & Canivez (2012), SASC (2023), & PAR (2026)...")

    # 1. Bifactor Decomposition
    print_header("1. Dekomposisi Varians Bifaktor Schmid-Leiman (Nelson & Canivez, 2012)")
    bifactor_res = BifactorDecomposer.decompose_nelson_canivez_2012()
    print(f"Dataset: {bifactor_res.dataset_name}")
    print(f"{'Subtes':<25} | {'Faktor':<10} | {'Load-1':<7} | {'g-Load':<7} | {'s-Load':<7} | {'h2':<6} | {'% g':<6}")
    print("-" * 78)
    for st in bifactor_res.subtests:
        print(f"{st.name:<25} | {st.primary_factor:<10} | {st.first_order_loading:<7.2f} | {st.general_g_loading:<7.2f} | {st.specific_loading:<7.2f} | {st.communality_h2:<6.2f} | {st.percent_variance_g:<5.1f}%")
    print("-" * 78)
    print(f"Total Varians Faktor g     : {bifactor_res.total_g_variance:.2f} ({bifactor_res.percent_common_variance_g:.1f}% dari seluruh varians bersama)")
    print(f"Total Varians Spesifik V   : {bifactor_res.percent_common_variance_verbal:.1f}%")
    print(f"Total Varians Spesifik NV  : {bifactor_res.percent_common_variance_nonverbal:.1f}%")
    print(f"\nKesimpulan Struktural:\n{bifactor_res.interpretation}")

    # 2. Incremental Validity Regressions
    print_header("2. Uji Validitas Inkremental Hierarkis CIX vs VIX/NIX (Nelson & Canivez, 2012)")
    reg_results = IncrementalValidityEngine.run_nelson_canivez_benchmark()
    for reg in reg_results:
        print(f"\n[Kriteria: {reg.criterion_name}] (N = {reg.n_sample})")
        print(f"  Step 1 (Hanya CIX/g)     : R^2 = {reg.r2_step1_g:.4f} ({reg.r2_step1_g*100:.1f}% varians)")
        print(f"  Step 2 (+ VIX & NIX)     : R^2 = {reg.r2_step2_full:.4f} ({reg.r2_step2_full*100:.1f}% varians)")
        print(f"  Delta R^2 (Inkremental)  : {reg.delta_r2:.4f} ({reg.delta_r2*100:.2f}%) | F-change = {reg.f_change:.2f} (p = {reg.p_value:.4f})")
        print(f"  Status Validitas         : {reg.verdict}")
        print(f"  Pedoman Praktisi         : {reg.clinical_recommendation}")

    # 3. Gc Contamination Audit
    print_header("3. Audit Kontaminasi Semantik Gc & Puzel Penalaran AI")
    task1 = GcContaminationAuditor.audit_task("RIAS-2 Odd-Item Out (OIO)", 0.85, 0.75, 0.40)
    task2 = GcContaminationAuditor.audit_task("Raven's Progressive Matrices (RPM)", 0.15, 0.10, 0.90)
    for t in [task1, task2]:
        print(f"\n[Tugas: {t['task_name']}]")
        print(f"  Skor Mediasi Semantik (SMS) : {t['semantic_mediation_score']:.3f}")
        print(f"  Klasifikasi                 : {t['classification']}")
        print(f"  Analisis Proses             : {t['implication']}")

    ai_bench = GcContaminationAuditor.audit_ai_reasoning_benchmark(
        benchmark_name="LLM-Math-Reasoning-70B (GSM8K vs Perturbed)",
        standard_accuracy=84.2,
        counterfactual_perturbed_accuracy=53.1,
        pseudoword_accuracy=56.4,
    )
    print(f"\n[Audit AI Benchmark: {ai_bench['benchmark_name']}]")
    print(f"  Akurasi Standar      : {ai_bench['standard_accuracy']}%")
    print(f"  Akurasi Kontrafaktual: {ai_bench['counterfactual_accuracy']}% (Drop: {ai_bench['counterfactual_drop_pct']}%)")
    print(f"  Akurasi Pseudoword   : {ai_bench['pseudoword_accuracy']}% (Drop: {ai_bench['pseudoword_drop_pct']}%)")
    print(f"  Vonis AI Evaluator   : {ai_bench['verdict']}")
    print(f"  Rekomendasi          : {ai_bench['evaluation_guidance']}")

    # 4. SASC 2023 Guardrails Audit
    print_header("4. Penegakan Etika & Pedoman Diagnostik SASC (2023)")
    bad_claims = {
        "diagnoses_dyslexia_from_rias": True,
        "phonological_battery_administered": False,
        "claims_visual_vs_verbal_learning_style": True,
        "interprets_subtest_scatter": True,
        "subtest_rxx": 0.82,
        "subtest_ryy": 0.78,
        "subtest_rxy": 0.65,
    }
    checks = SASCGuardrailsAuditor.audit_clinical_report(bad_claims)
    for c in checks:
        icon = "[FAIL]" if c.status == "VIOLATION" else ("[WARN]" if c.status == "WARNING" else "[OK]")
        print(f"\n{icon} [{c.check_id}] {c.title} -> {c.status}")
        print(f"  Temuan : {c.details}")
        print(f"  Solusi : {c.recommendation}")

    # 5. Reliable Change Index Engine
    print_header("5. Jacobson-Truax Reliable Change Index (PAR 2026 Sample Client)")
    rci_results = ReliableChangeEngine.evaluate_par_2026_sample_client()
    print(f"{'Indeks RIAS-2 NU':<35} | {'Pre':<5} | {'Post':<5} | {'Diff':<5} | {'Sdiff':<6} | {'Z-RCI':<6} | {'Sig':<5}")
    print("-" * 78)
    for r in rci_results:
        print(f"{r.name:<35} | {r.pre_score:<5.0f} | {r.post_score:<5.0f} | {r.diff:<+5.0f} | {r.sdiff:<6.2f} | {r.rci_z:<+6.2f} | {r.sig_level:<5}")
    print("-" * 78)
    print("Keterangan Signifikansi PAR: .01 (p < .01), .05 (p < .05), .10 (p < .10), .15 (p < .15), ns (not significant)")

    return {
        "bifactor": dataclasses.asdict(bifactor_res),
        "incremental_validity": [dataclasses.asdict(r) for r in reg_results],
        "gc_audits": [task1, task2, ai_bench],
        "sasc_guardrails": [dataclasses.asdict(c) for c in checks],
        "rci_par_2026": [dataclasses.asdict(r) for r in rci_results],
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="RIAS-2 NU Bifactor & Incremental Validity Suite (Nelson & Canivez 2012 / SASC 2023 / PAR 2026)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--demo", action="store_true", help="Jalankan demonstrasi psikometri dan benchmark AI lengkap")
    parser.add_argument("--json", action="store_true", help="Keluarkan hasil demonstrasi dalam format JSON untuk integrasi CI/CD")
    parser.add_argument("--bifactor", action="store_true", help="Jalankan dekomposisi Schmid-Leiman data Nelson & Canivez (2012)")
    parser.add_argument("--incremental", action="store_true", help="Jalankan regresi hierarkis validitas inkremental CIX vs VIX/NIX")
    parser.add_argument("--rci", action="store_true", help="Hitung Reliable Change Index sampel klien PAR 2026")
    parser.add_argument("--custom-rci", nargs=4, metavar=("PRE", "POST", "RXX", "SD"), type=float,
                        help="Hitung RCI kustom: --custom-rci <pre> <post> <reliability_rxx> <standard_deviation>")

    args = parser.parse_args()

    if len(sys.argv) == 1 or args.demo:
        output_data = run_demo()
        if args.json:
            print("\n" + json.dumps(output_data, indent=2))
        return

    if args.bifactor:
        res = BifactorDecomposer.decompose_nelson_canivez_2012()
        if args.json:
            print(json.dumps(dataclasses.asdict(res), indent=2))
        else:
            print_header("Dekomposisi Schmid-Leiman Bifaktor RIAS-2")
            print(f"Faktor g menyerap {res.percent_common_variance_g}% dari varians bersama.")
            print(res.interpretation)

    elif args.incremental:
        res_list = IncrementalValidityEngine.run_nelson_canivez_benchmark()
        if args.json:
            print(json.dumps([dataclasses.asdict(r) for r in res_list], indent=2))
        else:
            print_header("Uji Validitas Inkremental CIX")
            for r in res_list:
                print(f"[{r.criterion_name}] Delta R^2: {r.delta_r2} (F = {r.f_change}, p = {r.p_value}) -> {r.verdict}")

    elif args.rci:
        rci_list = ReliableChangeEngine.evaluate_par_2026_sample_client()
        if args.json:
            print(json.dumps([dataclasses.asdict(r) for r in rci_list], indent=2))
        else:
            print_header("Sample Client PAR 2026 RCI")
            for r in rci_list:
                print(f"{r.name}: {r.pre_score} -> {r.post_score} (Diff = {r.diff}, Z = {r.rci_z}, Sig = {r.sig_level}) -> {r.verdict}")

    elif args.custom_rci:
        pre, post, rxx, sd = args.custom_rci
        res_custom = ReliableChangeEngine.calculate_rci(pre, post, rxx, sd, name="Custom Measure")
        if args.json:
            print(json.dumps(dataclasses.asdict(res_custom), indent=2))
        else:
            print_header("Kalkulasi RCI Kustom")
            print(f"Pre Score: {res_custom.pre_score} | Post Score: {res_custom.post_score} | Difference: {res_custom.diff}")
            print(f"SEM: {res_custom.sem} | S_diff: {res_custom.sdiff} | RCI Z: {res_custom.rci_z}")
            print(f"Signifikansi PAR: {res_custom.sig_level} ({res_custom.verdict})")


if __name__ == "__main__":
    main()
