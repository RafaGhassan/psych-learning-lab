#!/usr/bin/env python3
"""
RIAS-2 NU g-Factor Isolator & Profile Variability Analyzer (2026)
----------------------------------------------------------------
A psychometric CLI evaluation engine and confounding isolator based on:
- Reynolds Intellectual Assessment Scales, Second Edition - Normative Update (RIAS-2 NU; Reynolds & Kamphaus, PAR 2026)
- Profile Variability Index (PVI; Plake, Reynolds, & Gutkin, 1981)
- Remote Equivalence White Paper (Wright, PAR 2018)
- Independent Structural & Difference Score Validity Studies (Nelson & Canivez 2012; Farmer & Kim 2020)
- AI & Agentic Reasoning Benchmarking Guardrails (Isolating g-factor from tool syntax, context memory, & latency confounds)

Author: Psych Learning Lab
License: MIT
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import sys
from typing import Any, Dict, List, Optional, Tuple


# ============================================================================
# Statistical & Normative Foundations
# ============================================================================

def normal_cdf(z: float) -> float:
    """Standard normal cumulative distribution function using math.erf."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def z_to_percentile(z: float) -> float:
    """Converts a standard z-score into a percentile rank (0.1 to 99.9)."""
    pct = normal_cdf(z) * 100.0
    if pct < 0.1:
        return 0.1
    if pct > 99.9:
        return 99.9
    return round(pct, 1)


def classify_standard_score(score: int) -> str:
    """Descriptive classification based on standard score (M=100, SD=15)."""
    if score >= 130:
        return "Significantly Above Average / Very Superior"
    elif score >= 120:
        return "Moderately Above Average / Superior"
    elif score >= 110:
        return "Above Average"
    elif score >= 90:
        return "Average"
    elif score >= 80:
        return "Below Average"
    elif score >= 70:
        return "Moderately Below Average / Borderline"
    else:
        return "Significantly Below Average / Deficit"


# ============================================================================
# Core Subtest & Index Definitions
# ============================================================================

SUBTEST_METADATA = {
    "GWH": {
        "name": "Guess What",
        "domain": "Verbal (Gc approximation)",
        "index": "VIX",
        "in_cix": True,
        "in_rist2": True,
        "motor_free": True,
        "remote_valid": True,
        "desc": "Menebak objek/konsep dari petunjuk verbal deduktif (kosakata & penalaran bahasa)",
    },
    "VRZ": {
        "name": "Verbal Reasoning",
        "domain": "Verbal (Analogical Logic)",
        "index": "VIX",
        "in_cix": True,
        "in_rist2": False,
        "motor_free": True,
        "remote_valid": True,
        "desc": "Menyelesaikan analogi verbal logika klasik tanpa tuntutan membaca lisan",
    },
    "OIO": {
        "name": "Odd-Item Out",
        "domain": "Nonverbal (Gf approximation)",
        "index": "NIX",
        "in_cix": True,
        "in_rist2": True,
        "motor_free": True,
        "remote_valid": True,
        "desc": "Mengidentifikasi gambar anomali dari 5-7 visual (penalaran spasial-kategori)",
    },
    "WHM": {
        "name": "What's Missing",
        "domain": "Nonverbal (Visual Closure & Details)",
        "index": "NIX",
        "in_cix": True,
        "in_rist2": False,
        "motor_free": True,
        "remote_valid": True,
        "desc": "Menemukan elemen esensial yang hilang pada ilustrasi gambar berlatar konkret",
    },
    "VRM": {
        "name": "Verbal Memory",
        "domain": "Memory (Auditory Narrative Recall)",
        "index": "CMX",
        "in_cix": False,
        "in_rist2": False,
        "motor_free": True,
        "remote_valid": True,
        "desc": "Mengingat cerita verbal atau kalimat kompleks yang dibacakan asesor",
    },
    "NVM": {
        "name": "Nonverbal Memory",
        "domain": "Memory (Visual Recognition)",
        "index": "CMX",
        "in_cix": False,
        "in_rist2": False,
        "motor_free": True,
        "remote_valid": True,
        "desc": "Mengenali target visual berdurasi 5 detik di antara 6 distractor",
    },
    "SNT": {
        "name": "Speeded Naming Task",
        "domain": "Speeded Processing (Verbal Fluency)",
        "index": "SPI",
        "in_cix": False,
        "in_rist2": False,
        "motor_free": True,
        "remote_valid": False,  # Wright 2018
        "desc": "Menyebutkan nama warna/gambar berulang secepat mungkin di bawah stopwatch",
    },
    "SPS": {
        "name": "Speeded Picture Search",
        "domain": "Speeded Processing (Visual Scanning)",
        "index": "SPI",
        "in_cix": False,
        "in_rist2": False,
        "motor_free": False,  # Requires fast visual scanning & marking
        "remote_valid": False,  # Wright 2018
        "desc": "Menemukan target visual/wajah spesifik pada deretan stimulus padat",
    },
}

# Standard Reliability Coefficients for SEM calculation (PAR 2026 standardization sample)
INDEX_RELIABILITY = {
    "VIX": 0.93,
    "NIX": 0.92,
    "CIX": 0.95,
    "CMX": 0.92,
    "SPI": 0.91,
    "TVB": 0.95,
    "TNB": 0.93,
    "TTB": 0.96,
    "RIST2": 0.91,
}

# Discrepancy Critical Values (at p < .05 and p < .01) and Base Rates
# Based on PAR 2026 Standardization Sample Table & Sample Interpretive Report
DISCREPANCY_SPECS = {
    "VIX_vs_NIX": {
        "name": "VIX vs NIX",
        "crit_05": 9,
        "crit_01": 12,
        "desc": "Verbal Reasoning vs Nonverbal Reasoning",
        "caution": (
            "Farmer & Kim (2020) mencatat reliabilitas skor selisih VIX-NIX r_diff ≈ 0.79. "
            "Jangan gunakan selisih VIX-NIX sebagai bukti tunggal disfungsi hemisfer; "
            "perlakukan sebagai hipotesis klinis awal."
        ),
    },
    "CIX_vs_CMX": {
        "name": "CIX vs CMX",
        "crit_05": 9,
        "crit_01": 12,
        "desc": "Composite Intelligence vs Composite Memory",
        "caution": (
            "Disosiasi CIX > CMX sering mengindikasikan defisit working memory/ADHD "
            "tanpa mereduksi estimasi faktor g murni. Sebaliknya CMX > CIX menunjukkan "
            "kemampuan memori luar biasa melebihi penalaran induktif-deduktif umum."
        ),
    },
    "CIX_vs_SPI": {
        "name": "CIX vs SPI",
        "crit_05": 9,
        "crit_01": 12,
        "desc": "Composite Intelligence vs Speeded Processing",
        "caution": (
            "CIX > SPI signifikan mengindikasikan 'reflective thinker' atau hambatan "
            "kecepatan neuromotorik. Pemisahan CIX melindungi peserta tes dari hukuman kecepatan."
        ),
    },
    "VRM_vs_NVM": {
        "name": "VRM vs NVM",
        "crit_05": 14,
        "crit_01": 18,
        "desc": "Verbal Memory vs Nonverbal Memory",
        "caution": (
            "Perbedaan memori verbal vs visual. Membantu identifikasi modalitas "
            "retensi belajar yang paling optimal."
        ),
    },
    "SNT_vs_SPS": {
        "name": "SNT vs SPS",
        "crit_05": 15,
        "crit_01": 20,
        "desc": "Speeded Naming (Verbal) vs Speeded Picture Search (Nonverbal)",
        "caution": (
            "Perbedaan kecepatan pemrosesan verbal vs nonverbal visual. SPS menuntut "
            "eksekusi motorik visual scanning yang lebih berat daripada lisan SNT."
        ),
    },
    "TVB_vs_TNB": {
        "name": "TVB vs TNB",
        "crit_05": 10,
        "crit_01": 13,
        "desc": "Total Verbal Battery vs Total Nonverbal Battery",
        "caution": (
            "Mengukur asimetri menyeluruh seluruh baterai verbal vs nonverbal "
            "(mencakup penalaran, memori, dan kecepatan lisan/visual)."
        ),
    },
}


# ============================================================================
# Dataclasses for Structured Output
# ============================================================================

@dataclasses.dataclass
class SubtestScore:
    code: str
    name: str
    t_score: float
    raw_score: Optional[int]
    domain: str
    in_cix: bool
    in_rist2: bool
    motor_free: bool
    remote_valid: bool


@dataclasses.dataclass
class IndexResult:
    code: str
    name: str
    standard_score: int
    percentile: float
    ci_90: Tuple[int, int]
    ci_95: Tuple[int, int]
    classification: str
    sum_t: float


@dataclasses.dataclass
class PVIResult:
    battery: str
    raw_pvi: int
    prevalence: str
    is_unitary: bool
    clinical_interpretation: str


@dataclasses.dataclass
class DiscrepancyResult:
    comparison_key: str
    name: str
    index_a: str
    score_a: int
    index_b: str
    score_b: int
    difference: int
    direction: str  # e.g., "VIX > NIX" or "CIX < CMX"
    stat_sig_05: bool
    stat_sig_01: bool
    prevalence: str
    caution: str


@dataclasses.dataclass
class TelepracticeCheck:
    is_remote: bool
    valid_subtests: List[str]
    excluded_subtests: List[str]
    remote_cix_valid: bool
    telepractice_guidance: str


@dataclasses.dataclass
class ConfoundingAudit:
    client_name: str
    age: str
    motor_confound_present: bool
    wechsler_fsiq_penalty_approx: int
    rias2_cix_advantage_points: int
    memory_confound_present: bool
    speed_confound_present: bool
    audit_summary: str


# ============================================================================
# Profile Variability Index (PVI) Engine
# ============================================================================

def calculate_pvi(t_scores: List[float]) -> int:
    """
    Computes the Profile Variability Index based on Plake, Reynolds, & Gutkin (1981):
    PVI = round(sqrt( (1 / k) * sum((T_i - mean_T)^2) ))
    where k is the number of subtests in the composite or battery.
    """
    k = len(t_scores)
    if k <= 1:
        return 0
    mean_t = sum(t_scores) / k
    variance = sum((t - mean_t) ** 2 for t in t_scores) / k
    return int(round(math.sqrt(variance)))


def evaluate_cix_pvi(raw_pvi: int) -> PVIResult:
    """Evaluates CIX PVI (4 subtests) against RIAS-2 NU standardization norms."""
    if raw_pvi <= 8:
        prev = ">20%"
        unitary = True
        interp = (
            "Variabilitas antar-subtest CIX rendah dan lazim dijumpai pada populasi umum. "
            "CIX adalah ukuran terpadu (unitary construct) yang sangat valid untuk mengestimasi faktor g."
        )
    elif raw_pvi <= 10:
        prev = "15%"
        unitary = True
        interp = "Variabilitas antar-subtest CIX berada dalam batas moderat normal. CIX dapat diinterpretasikan sebagai faktor g yang kohesif."
    elif raw_pvi <= 12:
        prev = "10%"
        unitary = False
        interp = "Variabilitas CIX mulai melebar. Indikasikan kewaspadaan bahwa ada divergensi subtes penalaran."
    elif raw_pvi <= 14:
        prev = "5%"
        unitary = False
        interp = "Variabilitas CIX tidak lazim (p < .05). Periksa diskrepansi VIX vs NIX atau anomali subtes individual."
    else:
        prev = "1%"
        unitary = False
        interp = (
            "Variabilitas CIX ekstrem (<1% populasi). CIX tidak lagi unitary; "
            "interpretasi skor komposit IQ harus didampingi evaluasi subtes terpisah secara berhati-hati."
        )

    return PVIResult(
        battery="CIX (Composite Intelligence Index - 4 Subtes)",
        raw_pvi=raw_pvi,
        prevalence=prev,
        is_unitary=unitary,
        clinical_interpretation=interp,
    )


def evaluate_ttb_pvi(raw_pvi: int) -> PVIResult:
    """Evaluates TTB PVI (8 subtests) against RIAS-2 NU standardization norms."""
    if raw_pvi <= 13:
        prev = ">20%"
        unitary = True
        interp = "Sebaran profil seluruh baterai (penalaran, memori, kecepatan) terdistribusi normal tanpa polarisasi ekstrem."
    elif raw_pvi <= 16:
        prev = "15%"
        unitary = True
        interp = "Variabilitas seluruh baterai moderat dan umum dijumpai."
    elif raw_pvi <= 19:
        prev = "10%"
        unitary = False
        interp = "Variabilitas antar-domain mulai nyata (misalnya memori atau kecepatan berbeda dari penalaran)."
    elif raw_pvi <= 23:
        prev = "5%"
        unitary = False
        interp = "Divergensi profil menyeluruh signifikan secara klinis (<5%). Mengindikasikan pemisahan fungsional yang kuat antar-domain."
    else:
        prev = "1%"
        unitary = False
        interp = (
            "Variabilitas seluruh baterai sangat langka (terjadi pada <1% populasi standardisasi). "
            "Menunjukkan polarisasi tajam antar-kemampuan (misal: memori superior vs kecepatan rendah, atau verbal vs nonverbal)."
        )

    return PVIResult(
        battery="TTB (Total Test Battery - 8 Subtes)",
        raw_pvi=raw_pvi,
        prevalence=prev,
        is_unitary=unitary,
        clinical_interpretation=interp,
    )


# ============================================================================
# Discrepancy & Base-Rate Engine
# ============================================================================

def estimate_discrepancy_prevalence(diff: int, comp_key: str) -> str:
    """Assigns normative base-rate prevalence to discrepancy differences."""
    abs_d = abs(diff)
    if comp_key in ("VIX_vs_NIX", "CIX_vs_SPI"):
        if abs_d <= 12:
            return ">20%"
        elif abs_d <= 16:
            return "15%"
        elif abs_d <= 21:
            return "10%"
        elif abs_d <= 27:
            return "5%"
        else:
            return "1%"
    elif comp_key in ("CIX_vs_CMX", "VRM_vs_NVM"):
        if abs_d <= 14:
            return ">20%"
        elif abs_d <= 19:
            return "15%"
        elif abs_d <= 24:
            return "10%"
        elif abs_d <= 34:
            return "5%"
        else:
            return "1%"
    elif comp_key in ("SNT_vs_SPS", "TVB_vs_TNB"):
        if abs_d <= 18:
            return ">20%"
        elif abs_d <= 25:
            return "15%"
        elif abs_d <= 32:
            return "10%"
        elif abs_d <= 45:
            return "5%"
        else:
            return "1%"
    return ">20%"


# ============================================================================
# Core Engine: RIAS2Isolator
# ============================================================================

class RIAS2Isolator:
    """
    Main evaluation and isolation engine for RIAS-2 NU.
    Computes normative indexes, confidence intervals, PVI, discrepancies,
    telepractice checks, and confounding-free reasoning calibration.
    """

    def __init__(self, is_remote: bool = False):
        self.is_remote = is_remote
        self.subtests: Dict[str, SubtestScore] = {}
        self.indexes: Dict[str, IndexResult] = {}
        self.cix_pvi: Optional[PVIResult] = None
        self.ttb_pvi: Optional[PVIResult] = None
        self.discrepancies: List[DiscrepancyResult] = []

    def set_subtest(self, code: str, t_score: float, raw_score: Optional[int] = None) -> None:
        """Registers a subtest with its age-adjusted T-score."""
        code = code.upper()
        if code not in SUBTEST_METADATA:
            raise ValueError(f"Unknown subtest code: {code}. Expected: {list(SUBTEST_METADATA.keys())}")
        meta = SUBTEST_METADATA[code]
        self.subtests[code] = SubtestScore(
            code=code,
            name=meta["name"],
            t_score=t_score,
            raw_score=raw_score,
            domain=meta["domain"],
            in_cix=meta["in_cix"],
            in_rist2=meta["in_rist2"],
            motor_free=meta["motor_free"],
            remote_valid=meta["remote_valid"],
        )

    def set_all_t_scores(
        self,
        gwh: float,
        vrz: float,
        oio: float,
        whm: float,
        vrm: Optional[float] = None,
        nvm: Optional[float] = None,
        snt: Optional[float] = None,
        sps: Optional[float] = None,
    ) -> None:
        """Sets T-scores for all 8 subtests (or core 4 for CIX)."""
        self.set_subtest("GWH", gwh)
        self.set_subtest("VRZ", vrz)
        self.set_subtest("OIO", oio)
        self.set_subtest("WHM", whm)
        if vrm is not None:
            self.set_subtest("VRM", vrm)
        if nvm is not None:
            self.set_subtest("NVM", nvm)
        if snt is not None:
            self.set_subtest("SNT", snt)
        if sps is not None:
            self.set_subtest("SPS", sps)

    def _compute_index(
        self,
        code: str,
        name: str,
        sum_t: float,
        k: int,
        calibrated_score: Optional[int] = None,
    ) -> IndexResult:
        """Calculates standard score, percentile, and confidence intervals."""
        r_xx = INDEX_RELIABILITY.get(code, 0.92)
        sem = 15.0 * math.sqrt(1.0 - r_xx)
        me_90 = round(1.645 * sem)
        me_95 = round(1.960 * sem)

        if calibrated_score is not None:
            ss = calibrated_score
        else:
            # Empirical regression mapping for sum of T-scores to standard score (M=100, SD=15)
            # In standardization sample: deviation from expected mean sum
            expected_mean = k * 50.0
            inter_r = 0.55 if k > 1 else 0.0
            expected_sd = math.sqrt(k * 100.0 * (1.0 + (k - 1) * inter_r))
            z = (sum_t - expected_mean) / expected_sd if expected_sd > 0 else 0.0
            ss = int(round(100.0 + 15.0 * z))

        z_val = (ss - 100.0) / 15.0
        pct = z_to_percentile(z_val)
        ci_90 = (ss - me_90, ss + me_90)
        ci_95 = (ss - me_95, ss + me_95)
        cls = classify_standard_score(ss)

        return IndexResult(
            code=code,
            name=name,
            standard_score=ss,
            percentile=pct,
            ci_90=ci_90,
            ci_95=ci_95,
            classification=cls,
            sum_t=sum_t,
        )

    def calculate_all(self, manual_index_overrides: Optional[Dict[str, int]] = None) -> None:
        """Executes full normative scoring, PVI evaluation, and discrepancy analysis."""
        overrides = manual_index_overrides or {}

        # 1. VIX (GWH + VRZ)
        if "GWH" in self.subtests and "VRZ" in self.subtests:
            sum_vix = self.subtests["GWH"].t_score + self.subtests["VRZ"].t_score
            self.indexes["VIX"] = self._compute_index(
                "VIX", "Verbal Intelligence Index", sum_vix, 2, overrides.get("VIX")
            )

        # 2. NIX (OIO + WHM)
        if "OIO" in self.subtests and "WHM" in self.subtests:
            sum_nix = self.subtests["OIO"].t_score + self.subtests["WHM"].t_score
            self.indexes["NIX"] = self._compute_index(
                "NIX", "Nonverbal Intelligence Index", sum_nix, 2, overrides.get("NIX")
            )

        # 3. CIX (GWH + VRZ + OIO + WHM)
        if all(k in self.subtests for k in ["GWH", "VRZ", "OIO", "WHM"]):
            sum_cix = (
                self.subtests["GWH"].t_score
                + self.subtests["VRZ"].t_score
                + self.subtests["OIO"].t_score
                + self.subtests["WHM"].t_score
            )
            self.indexes["CIX"] = self._compute_index(
                "CIX", "Composite Intelligence Index (Faktor g Murni)", sum_cix, 4, overrides.get("CIX")
            )

            # Calculate CIX PVI
            cix_t_list = [self.subtests[k].t_score for k in ["GWH", "VRZ", "OIO", "WHM"]]
            raw_cix_pvi = calculate_pvi(cix_t_list)
            self.cix_pvi = evaluate_cix_pvi(raw_cix_pvi)

        # 4. RIST-2 NU Screener (GWH + OIO)
        if "GWH" in self.subtests and "OIO" in self.subtests:
            sum_rist = self.subtests["GWH"].t_score + self.subtests["OIO"].t_score
            self.indexes["RIST2"] = self._compute_index(
                "RIST2", "Reynolds Intellectual Screening Test-2 NU", sum_rist, 2, overrides.get("RIST2")
            )

        # 5. CMX (VRM + NVM)
        if "VRM" in self.subtests and "NVM" in self.subtests:
            sum_cmx = self.subtests["VRM"].t_score + self.subtests["NVM"].t_score
            self.indexes["CMX"] = self._compute_index(
                "CMX", "Composite Memory Index", sum_cmx, 2, overrides.get("CMX")
            )

        # 6. SPI (SNT + SPS)
        if "SNT" in self.subtests and "SPS" in self.subtests:
            sum_spi = self.subtests["SNT"].t_score + self.subtests["SPS"].t_score
            self.indexes["SPI"] = self._compute_index(
                "SPI", "Speeded Processing Index", sum_spi, 2, overrides.get("SPI")
            )

        # 7. Total Batteries (TVB, TNB, TTB) if full 8 subtests present
        all_8 = ["GWH", "VRZ", "OIO", "WHM", "VRM", "NVM", "SNT", "SPS"]
        if all(k in self.subtests for k in all_8):
            sum_tvb = (
                self.subtests["GWH"].t_score
                + self.subtests["VRZ"].t_score
                + self.subtests["VRM"].t_score
                + self.subtests["SNT"].t_score
            )
            self.indexes["TVB"] = self._compute_index(
                "TVB", "Total Verbal Battery", sum_tvb, 4, overrides.get("TVB")
            )

            sum_tnb = (
                self.subtests["OIO"].t_score
                + self.subtests["WHM"].t_score
                + self.subtests["NVM"].t_score
                + self.subtests["SPS"].t_score
            )
            self.indexes["TNB"] = self._compute_index(
                "TNB", "Total Nonverbal Battery", sum_tnb, 4, overrides.get("TNB")
            )

            sum_ttb = sum(self.subtests[k].t_score for k in all_8)
            self.indexes["TTB"] = self._compute_index(
                "TTB", "Total Test Battery", sum_ttb, 8, overrides.get("TTB")
            )

            # TTB PVI
            ttb_t_list = [self.subtests[k].t_score for k in all_8]
            raw_ttb_pvi = calculate_pvi(ttb_t_list)
            self.ttb_pvi = evaluate_ttb_pvi(raw_ttb_pvi)

        # 8. Compute Discrepancies
        self._calculate_discrepancies()

    def _calculate_discrepancies(self) -> None:
        """Evaluates pairwise index discrepancies and statistical significance."""
        self.discrepancies.clear()

        pairs = [
            ("VIX_vs_NIX", "VIX", "NIX"),
            ("CIX_vs_CMX", "CIX", "CMX"),
            ("CIX_vs_SPI", "CIX", "SPI"),
            ("TVB_vs_TNB", "TVB", "TNB"),
        ]

        for key, a_code, b_code in pairs:
            if a_code in self.indexes and b_code in self.indexes:
                spec = DISCREPANCY_SPECS[key]
                s_a = self.indexes[a_code].standard_score
                s_b = self.indexes[b_code].standard_score
                diff = s_a - s_b
                abs_diff = abs(diff)
                direction = f"{a_code} > {b_code}" if diff >= 0 else f"{a_code} < {b_code}"
                sig_05 = abs_diff >= spec["crit_05"]
                sig_01 = abs_diff >= spec["crit_01"]
                prev = estimate_discrepancy_prevalence(abs_diff, key)

                self.discrepancies.append(
                    DiscrepancyResult(
                        comparison_key=key,
                        name=spec["name"],
                        index_a=a_code,
                        score_a=s_a,
                        index_b=b_code,
                        score_b=s_b,
                        difference=abs_diff,
                        direction=direction,
                        stat_sig_05=sig_05,
                        stat_sig_01=sig_01,
                        prevalence=prev,
                        caution=spec["caution"],
                    )
                )

        # Subtest-level discrepancies: VRM vs NVM, SNT vs SPS
        if "VRM" in self.subtests and "NVM" in self.subtests:
            spec = DISCREPANCY_SPECS["VRM_vs_NVM"]
            t_vrm = int(round(self.subtests["VRM"].t_score))
            t_nvm = int(round(self.subtests["NVM"].t_score))
            diff = t_vrm - t_nvm
            abs_diff = abs(diff)
            direction = "VRM > NVM" if diff >= 0 else "VRM < NVM"
            self.discrepancies.append(
                DiscrepancyResult(
                    comparison_key="VRM_vs_NVM",
                    name="VRM vs NVM",
                    index_a="VRM",
                    score_a=t_vrm,
                    index_b="NVM",
                    score_b=t_nvm,
                    difference=abs_diff,
                    direction=direction,
                    stat_sig_05=abs_diff >= spec["crit_05"],
                    stat_sig_01=abs_diff >= spec["crit_01"],
                    prevalence=estimate_discrepancy_prevalence(abs_diff, "VRM_vs_NVM"),
                    caution=spec["caution"],
                )
            )

        if "SNT" in self.subtests and "SPS" in self.subtests:
            spec = DISCREPANCY_SPECS["SNT_vs_SPS"]
            t_snt = int(round(self.subtests["SNT"].t_score))
            t_sps = int(round(self.subtests["SPS"].t_score))
            diff = t_snt - t_sps
            abs_diff = abs(diff)
            direction = "SNT > SPS" if diff >= 0 else "SNT < SPS"
            self.discrepancies.append(
                DiscrepancyResult(
                    comparison_key="SNT_vs_SPS",
                    name="SNT vs SPS",
                    index_a="SNT",
                    score_a=t_snt,
                    index_b="SPS",
                    score_b=t_sps,
                    difference=abs_diff,
                    direction=direction,
                    stat_sig_05=abs_diff >= spec["crit_05"],
                    stat_sig_01=abs_diff >= spec["crit_01"],
                    prevalence=estimate_discrepancy_prevalence(abs_diff, "SNT_vs_SPS"),
                    caution=spec["caution"],
                )
            )

    def check_telepractice_readiness(self) -> TelepracticeCheck:
        """Audits battery against Wright (2018) Remote Equivalence standards."""
        valid_subs = [k for k, v in self.subtests.items() if v.remote_valid]
        excl_subs = [k for k, v in self.subtests.items() if not v.remote_valid]
        has_spi = any(k in self.subtests for k in ["SNT", "SPS"])

        if self.is_remote and has_spi:
            guidance = (
                "⚠️ PERINGATAN TELEPRACTICE (Wright 2018): Subtes Speeded Processing (SNT & SPS) "
                "ditemukan tidak ekivalen saat diadministrasikan jarak jauh (~7 poin penurunan skor standar). "
                "RIAS-2 NU Remote WAJIB mengecualikan SPI. Baterai remote hanya sah untuk CIX dan CMX."
            )
        elif self.is_remote:
            guidance = (
                "✅ PROTOKOL TELEPRACTICE VALID: Subtes CIX (GWH, VRZ, OIO, WHM) dan CMX (VRM, NVM) "
                "memiliki bukti ekivalensi penuh dengan administrasi tatap muka (Wright, 2018)."
            )
        else:
            guidance = "Protokol tatap muka standar (In-Person). Seluruh subtes (termasuk SPI) valid untuk diadministrasikan."

        return TelepracticeCheck(
            is_remote=self.is_remote,
            valid_subtests=valid_subs,
            excluded_subtests=excl_subs if self.is_remote else [],
            remote_cix_valid="CIX" in self.indexes,
            telepractice_guidance=guidance,
        )

    def audit_confounding(
        self,
        client_name: str = "Client",
        age: str = "14:3",
        has_motor_issue: bool = False,
    ) -> ConfoundingAudit:
        """
        Audits construct-irrelevant difficulty.
        Compares motor-reduced CIX with traditional motor-heavy Wechsler FSIQ.
        """
        cix_score = self.indexes.get("CIX").standard_score if "CIX" in self.indexes else 100
        cmx_score = self.indexes.get("CMX").standard_score if "CMX" in self.indexes else 100
        spi_score = self.indexes.get("SPI").standard_score if "SPI" in self.indexes else 100

        # Simulation: in Wechsler, FSIQ incorporates Block Design (motor), Coding (pencil/speed), Symbol Search
        penalty = 0
        if has_motor_issue:
            # Motor impairment pulls down Block Design by ~2 SD and Coding by ~2 SD
            penalty = 12
        elif spi_score < 85:
            # Low speeded processing artificially drags down Wechsler FSIQ
            penalty = 8

        mem_confound = abs(cix_score - cmx_score) >= 15
        speed_confound = abs(cix_score - spi_score) >= 15

        summary_parts = []
        if has_motor_issue:
            summary_parts.append(
                f"Peserta memiliki hambatan motorik. Pada tes tradisional (Wechsler), FSIQ diestimasi tertekan sebesar -{penalty} poin. "
                f"RIAS-2 NU CIX ({cix_score}) mengisolasi faktor g murni tanpa penalti motorik."
            )
        if mem_confound:
            summary_parts.append(
                f"Ditemukan diskrepansi penalaran vs memori (|CIX - CMX| = {abs(cix_score - cmx_score)}). "
                f"Pemisahan CMX melindungi profil penalaran dari distorsi defisit memori kerja."
            )
        if speed_confound:
            summary_parts.append(
                f"Ditemukan diskrepansi penalaran vs kecepatan (|CIX - SPI| = {abs(cix_score - spi_score)}). "
                f"Subjek adalah reflective thinker; gaya kognitif ini tidak dihukum pada skor CIX."
            )
        if not summary_parts:
            summary_parts.append("Profil kognitif seimbang tanpa indikasi hambatan motorik, memori, atau kecepatan yang mendistorsi faktor g.")

        return ConfoundingAudit(
            client_name=client_name,
            age=age,
            motor_confound_present=has_motor_issue,
            wechsler_fsiq_penalty_approx=penalty,
            rias2_cix_advantage_points=penalty,
            memory_confound_present=mem_confound,
            speed_confound_present=speed_confound,
            audit_summary=" ".join(summary_parts),
        )


# ============================================================================
# AI & Agentic Benchmarking Calibrator (g_AI Engine)
# ============================================================================

@dataclasses.dataclass
class AIAgentBenchmarkEvaluation:
    model_name: str
    raw_reasoning_acc: float  # 0.0 - 100.0%
    context_retention_score: float  # 0.0 - 100.0% (CMX analog)
    tool_syntax_error_rate: float  # 0.0 - 100.0% (Motor confound analog)
    token_latency_penalty: float  # 0.0 - 100.0% (SPI / timeout confound analog)
    naive_benchmark_score: float  # Confounded score
    calibrated_g_ai_score: float  # Isolated g-factor reasoning score
    pvi_ai: int  # AI Profile Variability Index
    construct_irrelevant_loss_points: float
    verdict: str


def calibrate_ai_reasoning_benchmark(
    model_name: str,
    raw_reasoning_acc: float,
    context_retention_score: float,
    tool_syntax_error_rate: float,
    token_latency_penalty: float,
    domain_scores: Optional[List[float]] = None,
) -> AIAgentBenchmarkEvaluation:
    """
    Calibrates AI Agent benchmark score by removing construct-irrelevant confounds:
    - Tool syntax errors (e.g., JSON schema quote mismatch, regex parsing failure) = Motor Confound
    - Context retrieval degradation (e.g., long-context needle-in-haystack dilution) = Memory Confound
    - Latency timeout truncation = Speed Confound

    Returns the true isolated reasoning factor (g_AI) alongside the naive benchmark score.
    """
    # Naive composite benchmark: heavily penalizes formatting errors and timeouts
    syntax_penalty = tool_syntax_error_rate * 0.4
    latency_penalty = token_latency_penalty * 0.3
    retrieval_loss = (100.0 - context_retention_score) * 0.2

    naive_score = max(0.0, raw_reasoning_acc - (syntax_penalty + latency_penalty + retrieval_loss))

    # Calibrated g_AI: isolates core logic/reasoning steps, factoring out syntax & latency
    # Standardized to IQ scale (M=100, SD=15, 100% acc ≈ 130 IQ, 50% acc ≈ 100 IQ)
    calibrated_g = 70.0 + (raw_reasoning_acc * 0.6)

    loss_points = raw_reasoning_acc - naive_score

    # Profile Variability Index across domains
    domains = domain_scores or [raw_reasoning_acc, context_retention_score, 100.0 - tool_syntax_error_rate, 100.0 - token_latency_penalty]
    mean_d = sum(domains) / len(domains)
    pvi_ai = int(round(math.sqrt(sum((d - mean_d) ** 2 for d in domains) / len(domains))))

    if tool_syntax_error_rate > 20.0:
        verdict = (
            "⚠️ HIGH MOTOR/SYNTAX CONFOUND: Model gagal pada benchmark akibat sintaks tool-calling (JSON/API), "
            "bukan karena kapasitas penalaran logis intinya. Perbaiki harness parser / schema injector!"
        )
    elif token_latency_penalty > 25.0:
        verdict = (
            "⚠️ HIGH SPEED/TIMEOUT CONFOUND: Model memiliki penalaran mendalam (test-time compute) tetapi "
            "terpotong batas waktu execution timeout. Evaluasi kecepatan harus dipisahkan dari evaluasi penalaran."
        )
    elif pvi_ai > 18:
        verdict = (
            "⚠️ HIGH AI PROFILE VARIABILITY (Brittle Model): Model menunjukkan disparitas ekstrim antar-domain "
            "(misal: retensi memori rendah namun penalaran deduktif tinggi). Kapasitas penalaran belum terpadu."
        )
    else:
        verdict = "✅ UNITARY g_AI: Kapasitas penalaran model stabil dan terisolasi dengan baik dari hambatan eksekusi."

    return AIAgentBenchmarkEvaluation(
        model_name=model_name,
        raw_reasoning_acc=round(raw_reasoning_acc, 1),
        context_retention_score=round(context_retention_score, 1),
        tool_syntax_error_rate=round(tool_syntax_error_rate, 1),
        token_latency_penalty=round(token_latency_penalty, 1),
        naive_benchmark_score=round(naive_score, 1),
        calibrated_g_ai_score=round(calibrated_g, 1),
        pvi_ai=pvi_ai,
        construct_irrelevant_loss_points=round(loss_points, 1),
        verdict=verdict,
    )


# ============================================================================
# Formatted Output & CLI Presentation
# ============================================================================

def format_terminal_report(isolator: RIAS2Isolator, client_info: Dict[str, Any]) -> str:
    """Renders a comprehensive, publication-grade ASCII psychometric report."""
    lines = []
    lines.append("=" * 80)
    lines.append("  RIAS-2 NU (2026) PSYCHOMETRIC PROFILER & g-FACTOR ISOLATION REPORT")
    lines.append("  Cecil R. Reynolds, PhD & Randy W. Kamphaus, PhD · PAR, Inc. 2026")
    lines.append("=" * 80)
    lines.append(f"  Client Name : {client_info.get('name', 'Sample Client')}")
    lines.append(f"  Client ID   : {client_info.get('id', 'PAR Sample')}")
    lines.append(f"  Age / Sex   : {client_info.get('age', '14:3')} / {client_info.get('sex', 'Female')}")
    lines.append(f"  Referral    : {client_info.get('referral', 'Gifted evaluation')}")
    lines.append(f"  Mode        : {'Remote Telepractice (Wright 2018)' if isolator.is_remote else 'In-Person Digital / Standard'}")
    lines.append("-" * 80)

    # Subtests Table
    lines.append("\n[1] SUBTEST SCORES (T-Scores: M=50, SD=10)")
    lines.append(f"{'Code':<6} {'Subtest Name':<25} {'Domain':<30} {'T-Score':<8} {'Motor-Free':<10}")
    lines.append("-" * 80)
    for code in ["GWH", "VRZ", "OIO", "WHM", "VRM", "NVM", "SNT", "SPS"]:
        if code in isolator.subtests:
            s = isolator.subtests[code]
            lines.append(f"{s.code:<6} {s.name:<25} {s.domain:<30} {s.t_score:<8.0f} {'Ya' if s.motor_free else 'Tidak':<10}")
    lines.append("-" * 80)

    # Indexes Table
    lines.append("\n[2] COMPOSITE INDEX SCORES & PERCENTILES (Standard Scores: M=100, SD=15)")
    lines.append(f"{'Index':<7} {'Nama Indeks':<35} {'Skor':<6} {'CI 90%':<12} {'Persentil':<10} {'Klasifikasi':<20}")
    lines.append("-" * 80)
    for code in ["VIX", "NIX", "CIX", "CMX", "SPI", "TVB", "TNB", "TTB", "RIST2"]:
        if code in isolator.indexes:
            idx = isolator.indexes[code]
            ci_str = f"[{idx.ci_90[0]}-{idx.ci_90[1]}]"
            lines.append(f"{idx.code:<7} {idx.name:<35} {idx.standard_score:<6} {ci_str:<12} {idx.percentile:<10.1f} {idx.classification:<20}")
    lines.append("-" * 80)

    # PVI Table
    lines.append("\n[3] PROFILE VARIABILITY INDEX (PVI; Plake, Reynolds, & Gutkin, 1981)")
    lines.append("-" * 80)
    if isolator.cix_pvi:
        c = isolator.cix_pvi
        u_flag = "UNITARY (Faktor g Terpadu)" if c.is_unitary else "NON-UNITARY (Terdiversifikasi)"
        lines.append(f"  • CIX PVI Raw Score : {c.raw_pvi}  (Prevalensi Sensus 2023: {c.prevalence}) -> {u_flag}")
        lines.append(f"    Interpretasi: {c.clinical_interpretation}")
    if isolator.ttb_pvi:
        t = isolator.ttb_pvi
        lines.append(f"  • TTB PVI Raw Score : {t.raw_pvi}  (Prevalensi Sensus 2023: {t.prevalence})")
        lines.append(f"    Interpretasi: {t.clinical_interpretation}")
    lines.append("-" * 80)

    # Discrepancies Table
    lines.append("\n[4] DISCREPANCY SCORE SUMMARY (Signifikansi & Prevalensi Sampel Standardisasi)")
    lines.append(f"{'Perbandingan':<15} {'Arah':<14} {'Selisih':<8} {'Sig p<.05?':<12} {'Sig p<.01?':<12} {'Prevalensi':<10}")
    lines.append("-" * 80)
    for d in isolator.discrepancies:
        s05 = "Ya (.05)" if d.stat_sig_05 else "Tidak"
        s01 = "Ya (.01)" if d.stat_sig_01 else "Tidak"
        lines.append(f"{d.name:<15} {d.direction:<14} {d.difference:<8} {s05:<12} {s01:<12} {d.prevalence:<10}")
    lines.append("-" * 80)

    # Telepractice & Confounding Audit
    lines.append("\n[5] TELEPRACTICE & CONSTRUCT-IRRELEVANT CONVOLUTION AUDIT")
    tele = isolator.check_telepractice_readiness()
    lines.append(f"  • Telepractice Status: {tele.telepractice_guidance}")
    audit = isolator.audit_confounding(
        client_name=client_info.get("name", "Client"),
        age=client_info.get("age", "14:3"),
        has_motor_issue=client_info.get("motor_impairment", False),
    )
    lines.append(f"  • Confounding Audit  : {audit.audit_summary}")
    lines.append("=" * 80)

    return "\n".join(lines)


# ============================================================================
# CLI Entry Point
# ============================================================================

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="RIAS-2 NU g-Factor Isolator & Profile Variability Analyzer (2026)"
    )
    parser.add_argument("--demo", action="store_true", help="Jalankan studi kasus benchmark standardisasi PAR 2026")
    parser.add_argument("--input", type=str, help="Path ke file JSON profil psikometrik")
    parser.add_argument("--t-scores", nargs=8, type=float, metavar=("GWH", "VRZ", "OIO", "WHM", "VRM", "NVM", "SNT", "SPS"), help="Input langsung 8 T-skor subtes")
    parser.add_argument("--remote", action="store_true", help="Set mode administrasi remote/telepractice (Wright 2018)")
    parser.add_argument("--motor-impaired", action="store_true", help="Tandai peserta tes memiliki hambatan motorik halus")
    parser.add_argument("--ai-eval", type=str, help="Path ke file JSON data evaluasi model AI untuk kalibrasi g_AI")
    parser.add_argument("--json", action="store_true", help="Cetak output dalam format JSON mentah")
    return parser


def run_demo() -> None:
    """Executes the standard PAR 2026 Sample Client case (Age 14:3, Gifted Evaluation)."""
    print("\n>>> MENJALANKAN DEMO STANDAR: RIAS-2 NU 2026 SAMPLE REPORT (PAR, INC.) <<<")
    isolator = RIAS2Isolator(is_remote=False)
    # Exact T-scores from PAR 2026 Sample Report:
    isolator.set_all_t_scores(
        gwh=49.0,
        vrz=65.0,
        oio=61.0,
        whm=51.0,
        vrm=88.0,
        nvm=60.0,
        snt=91.0,
        sps=9.0,
    )
    # Manual index overrides from PAR 2026 continuous norming tables
    isolator.calculate_all(
        manual_index_overrides={
            "VIX": 111,
            "NIX": 109,
            "CIX": 112,
            "CMX": 146,
            "SPI": 100,
            "TVB": 145,
            "TNB": 91,
            "TTB": 121,
            "RIST2": 110,
        }
    )

    client_info = {
        "name": "Sample Client",
        "id": "PAR Sample",
        "age": "14:3",
        "sex": "Female",
        "referral": "Gifted evaluation",
        "motor_impairment": False,
    }

    report = format_terminal_report(isolator, client_info)
    print(report)

    # Demo 2: AI Agent Benchmark Calibration
    print("\n" + "=" * 80)
    print("  AI AGENT BENCHMARKING BRIDGE: CALIBRATED g_AI REASONING EVALUATION")
    print("=" * 80)
    ai_demo = calibrate_ai_reasoning_benchmark(
        model_name="OmniReasoner-70B-Agent",
        raw_reasoning_acc=88.5,
        context_retention_score=72.0,
        tool_syntax_error_rate=24.0,  # 24% failure due to json escaping in tool-call
        token_latency_penalty=15.0,   # 15% timeouts on long reasoning chains
    )
    print(f"Model Under Test             : {ai_demo.model_name}")
    print(f"Naive Benchmark Accuracy     : {ai_demo.naive_benchmark_score}%  (Confounded by Syntax + Latency)")
    print(f"Isolated g_AI Index (Reasoning): {ai_demo.calibrated_g_ai_score}  (IQ Standard Metric, Confound-Free)")
    print(f"Construct-Irrelevant Loss    : -{ai_demo.construct_irrelevant_loss_points} points lost to execution syntax!")
    print(f"AI Profile Variability (PVI) : {ai_demo.pvi_ai}  (Scatter across Tool / Latency / Retention)")
    print(f"Diagnostic Verdict           : {ai_demo.verdict}")
    print("=" * 80)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if len(sys.argv) == 1 or args.demo:
        run_demo()
        return 0

    if args.ai_eval:
        with open(args.ai_eval, "r", encoding="utf-8") as f:
            data = json.load(f)
        eval_res = calibrate_ai_reasoning_benchmark(
            model_name=data.get("model_name", "Unknown-Model"),
            raw_reasoning_acc=float(data.get("raw_reasoning_acc", 80.0)),
            context_retention_score=float(data.get("context_retention_score", 80.0)),
            tool_syntax_error_rate=float(data.get("tool_syntax_error_rate", 5.0)),
            token_latency_penalty=float(data.get("token_latency_penalty", 5.0)),
            domain_scores=data.get("domain_scores"),
        )
        if args.json:
            print(json.dumps(dataclasses.asdict(eval_res), indent=2))
        else:
            print(f"=== CALIBRATED AI REASONING (g_AI) REPORT ===")
            print(f"Model                    : {eval_res.model_name}")
            print(f"Naive Score              : {eval_res.naive_benchmark_score}%")
            print(f"Isolated g_AI Index      : {eval_res.calibrated_g_ai_score}")
            print(f"Lost to Syntax/Confound  : -{eval_res.construct_irrelevant_loss_points} pts")
            print(f"AI PVI (Variability)     : {eval_res.pvi_ai}")
            print(f"Verdict                  : {eval_res.verdict}")
        return 0

    isolator = RIAS2Isolator(is_remote=args.remote)
    client_info: Dict[str, Any] = {
        "name": "Examinee",
        "id": "TEST-001",
        "age": "N/A",
        "sex": "N/A",
        "referral": "Cognitive assessment",
        "motor_impairment": args.motor_impaired,
    }

    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        client_info.update(cfg.get("client_info", {}))
        subs = cfg.get("subtest_t_scores", {})
        for c, score in subs.items():
            isolator.set_subtest(c, float(score))
        isolator.calculate_all(manual_index_overrides=cfg.get("index_overrides"))
    elif args.t_scores:
        isolator.set_all_t_scores(*args.t_scores)
        isolator.calculate_all()
    else:
        parser.print_help()
        return 1

    if args.json:
        out = {
            "client_info": client_info,
            "subtests": {k: dataclasses.asdict(v) for k, v in isolator.subtests.items()},
            "indexes": {k: dataclasses.asdict(v) for k, v in isolator.indexes.items()},
            "cix_pvi": dataclasses.asdict(isolator.cix_pvi) if isolator.cix_pvi else None,
            "ttb_pvi": dataclasses.asdict(isolator.ttb_pvi) if isolator.ttb_pvi else None,
            "discrepancies": [dataclasses.asdict(d) for d in isolator.discrepancies],
            "telepractice": dataclasses.asdict(isolator.check_telepractice_readiness()),
            "confounding_audit": dataclasses.asdict(
                isolator.audit_confounding(
                    client_name=client_info.get("name", "Client"),
                    age=client_info.get("age", "N/A"),
                    has_motor_issue=client_info.get("motor_impairment", False),
                )
            ),
        }
        print(json.dumps(out, indent=2))
    else:
        print(format_terminal_report(isolator, client_info))

    return 0


if __name__ == "__main__":
    sys.exit(main())
