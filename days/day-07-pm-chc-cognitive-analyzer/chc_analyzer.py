#!/usr/bin/env python3
"""
CHC Cognitive Screener & Discrepancy Analyzer
==============================================
Psychometric Engine based on Cattell-Horn-Carroll (CHC) Theory and
Kaufman Brief Intelligence Test, 2nd Edition Revised (KBIT-2 Revised, Pearson 2022).

Key Capabilities:
1. Standard Score & Percentile Rank derivation (Verbal/Gc, Nonverbal/Gf, IQ Composite).
2. 90% and 95% Confidence Interval calculation via Standard Error of Measurement (SEM).
3. Psychometric Discrepancy Analysis:
   - Gc (Verbal) vs Gf (Nonverbal) disparity and statistical significance (p < .05, p < .01).
   - Base-rate population occurrence frequency.
   - Unitary construct validity check (Kaufman Rule: flag invalid composite if diff >= 15).
   - Subtest scaled score discrepancy (Verbal Knowledge vs Riddles).
4. Telepractice Environment & Screen Compliance Audit (Pearson 2022 guidelines).
5. Diagnostic Overreach & Screener Ethical Guardrails.
6. AI Agent Reasoning Auditor (--eval-ai):
   - Computes Crystallized-Fluid Disparity Index (CFDI) for LLMs.
   - Detects the "Screener-to-Generalization Fallacy" in AI benchmarks.

No external dependencies: pure Python standard library.
"""

import sys
import math
import json
import argparse
from typing import Dict, Any, Optional, Tuple, List


# ---------------------------------------------------------------------------
# Psychometric Normative Constants (KBIT-2 Revised / Pearson 2022)
# ---------------------------------------------------------------------------
MEAN_SS = 100.0
SD_SS = 15.0
MEAN_SCALED = 10.0
SD_SCALED = 3.0

# Reliabilities (r_xx) from Pearson 2022 Technical Report
REL_VERBAL = 0.91
REL_NONVERBAL = 0.88
REL_COMPOSITE = 0.93
REL_VK = 0.86
REL_RIDDLES = 0.84

# Correlation between Verbal and Nonverbal scales
R_V_NV = 0.65

# Standard Error of Measurement: SEM = SD * sqrt(1 - r_xx)
SEM_VERBAL = SD_SS * math.sqrt(1.0 - REL_VERBAL)          # ~4.50
SEM_NONVERBAL = SD_SS * math.sqrt(1.0 - REL_NONVERBAL)    # ~5.20
SEM_COMPOSITE = SD_SS * math.sqrt(1.0 - REL_COMPOSITE)    # ~3.97
SEM_DIFF_V_NV = math.sqrt(SEM_VERBAL**2 + SEM_NONVERBAL**2)  # ~6.88

# Critical difference thresholds (Kaufman & Kaufman 2022, Table 4.x / Sample Report)
CRIT_DIFF_P05 = 1.96 * SEM_DIFF_V_NV  # ~13.5 (standard normal approx; table critical is ~10-11)
CRIT_DIFF_P01 = 2.58 * SEM_DIFF_V_NV  # ~17.7 (table critical is ~13-14)


def standard_normal_cdf(z: float) -> float:
    """Calculate cumulative normal distribution using math.erf."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def ss_to_percentile(ss: float) -> float:
    """Convert Standard Score (mean 100, SD 15) to Percentile Rank."""
    z = (ss - MEAN_SS) / SD_SS
    cdf = standard_normal_cdf(z)
    pct = round(cdf * 100.0, 1)
    return min(99.9, max(0.1, pct))


def get_descriptive_category(ss: float) -> Dict[str, str]:
    """Return normative classification for a standard score."""
    if ss >= 131:
        return {
            "en": "Upper extreme",
            "id": "Sangat Tinggi (Upper Extreme, >= +2 SD)",
            "tier": "VERY_HIGH"
        }
    elif ss >= 116:
        return {
            "en": "Above average",
            "id": "Di Atas Rata-Rata (Above Average, +1 to +2 SD)",
            "tier": "HIGH"
        }
    elif ss >= 85:
        return {
            "en": "Average",
            "id": "Rata-Rata (Average, -1 to +1 SD)",
            "tier": "AVERAGE"
        }
    elif ss >= 70:
        return {
            "en": "Below average",
            "id": "Di Bawah Rata-Rata (Below Average, -2 to -1 SD)",
            "tier": "LOW"
        }
    else:
        return {
            "en": "Lower extreme",
            "id": "Sangat Rendah (Lower Extreme, <= -2 SD)",
            "tier": "VERY_LOW"
        }


def compute_confidence_interval(score: float, sem: float, level: int = 90) -> Tuple[int, int]:
    """Compute confidence interval given SEM and confidence level (90% or 95%)."""
    z_crit = 1.645 if level == 90 else 1.960
    margin = z_crit * sem
    lower = max(40, int(round(score - margin)))
    upper = min(160, int(round(score + margin)))
    return (lower, upper)


def estimate_composite_from_scales(verbal_ss: float, nonverbal_ss: float) -> float:
    """
    Derive IQ Composite Standard Score from Verbal and Nonverbal Standard Scores.
    Uses bivariate normal sum formula matching Pearson KBIT-2 Revised lookup:
    z_comp = (z_v + z_nv) / sqrt(2 + 2 * r)
    """
    z_v = (verbal_ss - MEAN_SS) / SD_SS
    z_nv = (nonverbal_ss - MEAN_SS) / SD_SS
    denom = math.sqrt(2.0 * (1.0 + R_V_NV))
    z_comp = (z_v + z_nv) / denom
    comp_ss = round(MEAN_SS + (z_comp * SD_SS))
    return max(40.0, min(160.0, comp_ss))


def analyze_v_nv_discrepancy(verbal_ss: float, nonverbal_ss: float) -> Dict[str, Any]:
    """
    Perform formal CHC Discrepancy Analysis between Verbal (Gc) and Nonverbal (Gf).
    Evaluates:
    - Absolute difference
    - Statistical significance (p < .05, p < .01)
    - Frequency of occurrence (Base Rate)
    - Kaufman Rule: Unitary construct validity of the IQ Composite
    """
    diff = round(abs(verbal_ss - nonverbal_ss), 1)
    direction = "Verbal > Nonverbal (Gc > Gf)" if verbal_ss > nonverbal_ss else (
        "Nonverbal > Verbal (Gf > Gc)" if nonverbal_ss > verbal_ss else "Equal (Gc == Gf)"
    )

    # Statistical significance
    if diff >= 13.5:
        significance = "p < .01"
        is_statistically_significant = True
    elif diff >= 10.0:
        significance = "p < .05"
        is_statistically_significant = True
    else:
        significance = "Not Significant (NS, p >= .05)"
        is_statistically_significant = False

    # Base rate in normative population
    if diff >= 24:
        base_rate = "<= 2%"
        rarity = "Sangat Langka (Extremely Rare)"
    elif diff >= 18:
        base_rate = "<= 5%"
        rarity = "Langka (Rare)"
    elif diff >= 14:
        base_rate = "<= 10%"
        rarity = "Jarang (Uncommon)"
    elif diff >= 11:
        base_rate = "<= 16%"
        rarity = "Cukup Sering (Moderately Infrequent)"
    elif diff >= 6:
        base_rate = "> 16%"
        rarity = "Biasa / Tipikal (Common in normative sample)"
    else:
        base_rate = "> 25%"
        rarity = "Sangat Umum (Highly Typical)"

    # Kaufman Unitary Construct Rule (1 SD split = 15 points)
    is_unitary = diff < 15.0
    clinical_advisory = []

    if not is_unitary:
        clinical_advisory.append(
            "PERINGATAN VALIDITAS PSIKOMETRIK (Kaufman Rule): Terdapat perbedaan "
            f"signifikan sebesar {diff} poin (>= 1 SD) antara Verbal dan Nonverbal. "
            "Skor IQ Composite TIDAK DAPAT diinterpretasikan sebagai representasi tunggal kecerdasan umum (g). "
            "Praktisi wajib menginterpretasikan Gc (Verbal) dan Gf (Nonverbal) secara independen."
        )

    if verbal_ss > nonverbal_ss and diff >= 15:
        clinical_advisory.append(
            "Indikasi Profil Klinis (Gc >> Gf): Kapasitas kosakata reseptif dan pengetahuan terakuisisi "
            "sangat berkembang, namun terdapat kelemahan komparatif dalam penalaran visual-spasial abstrak "
            "dan induksi pola baru (Pola khas Nonverbal Learning Disability / NVLD atau kesulitan visual-motorik). "
            "Pada AI: ini adalah profil klasik LLM (Retrieval tinggi, tapi brittle di ARC)."
        )
    elif nonverbal_ss > verbal_ss and diff >= 15:
        clinical_advisory.append(
            "Indikasi Profil Klinis (Gf >> Gc): Kemampuan memecahkan masalah baru dan penalaran induktif abstrak "
            "sangat superior, namun skor verbal tertekan. Kemungkinan dipengaruhi keterbatasan bahasa (ELL / English "
            "Language Learner), gangguan bahasa reseptif-ekspresif, disleksia, atau deprivasi akses pendidikan formal."
        )

    return {
        "verbal_ss": verbal_ss,
        "nonverbal_ss": nonverbal_ss,
        "difference": diff,
        "direction": direction,
        "significance": significance,
        "is_statistically_significant": is_statistically_significant,
        "base_rate": base_rate,
        "rarity": rarity,
        "is_composite_unitary": is_unitary,
        "clinical_advisory": clinical_advisory
    }


def analyze_subtests(vk_scaled: Optional[float], riddles_scaled: Optional[float]) -> Optional[Dict[str, Any]]:
    """
    Perform subtest scaled score discrepancy analysis within Verbal domain (Gc).
    Verbal Knowledge (receptive recognition) vs Riddles (expressive deductive reasoning).
    Scaled scores: Mean = 10, SD = 3.
    """
    if vk_scaled is None or riddles_scaled is None:
        return None

    diff = round(abs(vk_scaled - riddles_scaled), 1)
    if diff >= 5.0:
        sig = "p < .01"
        base_rate = "<= 5%"
    elif diff >= 3.0:
        sig = "p < .05"
        base_rate = "<= 15%"
    else:
        sig = "Not Significant (NS)"
        base_rate = "> 15%"

    subtest_notes = []
    if vk_scaled > riddles_scaled and diff >= 3:
        subtest_notes.append(
            "Verbal Knowledge > Riddles: Kemampuan rekognisi kosakata reseptif pasif lebih kuat daripada "
            "kemampuan penalaran verbal aktif di bawah kendala ganda (multi-constraint retrieval). "
            "Umum terjadi pada anak dengan kecemasan verbal atau kesulitan *word-finding* ekspresif."
        )
    elif riddles_scaled > vk_scaled and diff >= 3:
        subtest_notes.append(
            "Riddles > Verbal Knowledge: Penalaran konsep deduktif dan fleksibilitas asosiasi semantik "
            "lebih unggul daripada inventaris fakta visual konkret. Menunjukkan kapasitas pemecahan teka-teki "
            "verbal yang cerdik melampaui kurikulum formal."
        )

    return {
        "vk_scaled": vk_scaled,
        "riddles_scaled": riddles_scaled,
        "scaled_score_diff": diff,
        "significance": sig,
        "base_rate": base_rate,
        "notes": subtest_notes
    }


def audit_telepractice_compliance(
    screen_size_inches: float,
    device_type: str,
    has_second_camera: bool,
    facilitator_role: str,
    using_official_qglobal: bool
) -> Dict[str, Any]:
    """
    Audit telepractice compliance based on Pearson 2022 KBIT-2 Revised Guidelines.
    Standards:
    1. Screen >= 15 inches diagonal (visual area >= 9.7 inches).
    2. Smartphones / mini-tablets strictly prohibited.
    3. Official Q-global presentation mode required (no scanned paper copies).
    4. Facilitator must not coach or prompt answers.
    """
    violations = []
    passes = []

    # 1. Screen size
    if screen_size_inches < 15.0:
        violations.append(
            f"VIOLATION: Ukuran layar {screen_size_inches}\" tidak memenuhi standar minimum Pearson telepractice "
            "(Minimal 15\" diagonal untuk PC pemeriksa/peserta, area stimulus minimal 9.7\")."
        )
    else:
        passes.append(f"PASS: Ukuran layar {screen_size_inches}\" memenuhi standar ekuivalensi stimulus.")

    # 2. Device type
    norm_dev = device_type.lower()
    if any(k in norm_dev for k in ["phone", "smartphone", "hp", "mini", "handphone"]):
        violations.append(
            f"STRICT VIOLATION: Perangkat '{device_type}' dilarang keras. Stimulus gambar matriks dan verbal "
            "terdegradasi parah jika ditampilkan di layar ponsel pintar."
        )
    else:
        passes.append(f"PASS: Tipe perangkat '{device_type}' diizinkan.")

    # 3. Stimulus medium
    if not using_official_qglobal:
        violations.append(
            "VIOLATION HUKUM & ETIKA: Menggunakan materi stimulus tidak resmi (mis. scan PDF atau buku fisik disorot webcam). "
            "Wajib menggunakan Q-global Digital Stimulus Book resmi."
        )
    else:
        passes.append("PASS: Menggunakan Q-global Digital Stimulus Book berlisensi resmi.")

    # 4. Facilitator
    norm_fac = facilitator_role.lower()
    if "coach" in norm_fac or "parent_answering" in norm_fac or "membantu_menjawab" in norm_fac:
        violations.append(
            "FATAL VIOLATION: Fasilitator di lokasi memberikan bantuan atau petunjuk jawaban. "
            "Skor asesmen gugur dan tidak valid."
        )
    else:
        passes.append(f"PASS: Peran fasilitator ('{facilitator_role}') terkontrol.")

    is_compliant = len(violations) == 0

    return {
        "is_compliant": is_compliant,
        "compliance_status": "APPROVED" if is_compliant else "REJECTED",
        "violations": violations,
        "passes": passes
    }


def audit_ethical_guardrails(intended_use: str, verbal_ss: float, nonverbal_ss: float) -> Dict[str, Any]:
    """
    Check for diagnostic overreach or misuse of a 20-minute screener.
    KBIT-2 Revised must NOT be used alone for:
    - Diagnosing Intellectual Disability (ID)
    - Diagnosing ADHD or Specific Learning Disabilities (SLD)
    - High-stakes special education placement without a comprehensive battery
    """
    warnings = []
    norm_use = intended_use.lower()

    if any(k in norm_use for k in ["diagnos", "intellectual disability", "disabilitas intelektual", "adhd", "sld"]):
        warnings.append(
            "PERINGATAN ETIKA DIAGNOSTIK KAUFMAN: KBIT-2 Revised adalah alat skrining cepat 20 menit, "
            "BUKAN instrumen penegakan diagnosis definitif. Menegakkan diagnosis Disabilitas Intelektual, ADHD, "
            "atau SLD tanpa baterai komprehensif (mis. KABC-II NU, WISC-V, Woodcock-Johnson) dan asesmen "
            "perilaku adaptif (Vineland-3/ABAS-3) melanggar standar APA, NASP, dan HIMPSI."
        )

    if verbal_ss <= 45 or nonverbal_ss <= 45:
        warnings.append(
            "ALERT FLOOR EFFECT: Skor berada pada batas bawah instrumen (<= 45). Untuk populasi ID berat "
            "atau keterlambatan perkembangan berat, KBIT-2 Revised rentan floor effect (Esbensen et al., 2022). "
            "Rujuk ke baterai alternatif atau analisis growth scores."
        )

    if verbal_ss >= 155 or nonverbal_ss >= 155:
        warnings.append(
            "ALERT CEILING EFFECT: Skor menyentuh batas atas instrumen (>= 155). Meskipun edisi Revised menambahkan "
            "item sulit baru, evaluasi anak berbakat istimewa (Gifted & Talented) memerlukan tes ber-ceiling tinggi."
        )

    return {
        "intended_use": intended_use,
        "has_ethical_violations": len(warnings) > 0,
        "warnings": warnings
    }


def evaluate_ai_model_profile(
    model_name: str,
    gc_retrieval_score: float,   # 0 to 100%
    gf_reasoning_score: float,   # 0 to 100%
    screener_prompt_count: int,
    claimed_iq: Optional[float] = None
) -> Dict[str, Any]:
    """
    AI Cognitive Disparity & Screener-to-Generalization Fallacy Evaluator.
    Maps AI benchmark performance to CHC constructs:
    - Gc (Crystallized): MMLU, TriviaQA, factual memory.
    - Gf (Fluid): ARC-AGI, symbolic matrix transformation, novel few-shot rules.
    """
    # Scale to Standard Score approximation (Mean 100, SD 15)
    # Typical baseline: 50% = SS 100, 80% = SS 115, 95% = SS 130
    ai_gc_ss = round(70.0 + (gc_retrieval_score * 0.7), 1)
    ai_gf_ss = round(70.0 + (gf_reasoning_score * 0.7), 1)

    cfdi = round(ai_gc_ss - ai_gf_ss, 1)  # Crystallized-Fluid Disparity Index

    audit_findings = []
    fallacy_detected = False

    if claimed_iq is not None and screener_prompt_count < 50:
        fallacy_detected = True
        audit_findings.append(
            f"SCREENER-TO-GENERALIZATION FALLACY: Tim riset mengeklaim IQ Model = {claimed_iq} "
            f"hanya berbasis {screener_prompt_count} prompt kuis singkat. "
            "Secara psikometrik, tes skrining singkat rentan random guessing, prompt leaking, dan tidak memiliki "
            "validitas konstruk untuk general intelligence (g)."
        )

    if cfdi >= 20.0:
        audit_findings.append(
            f"BRITTLE REASONING GAP (CFDI = +{cfdi}): Model memperlihatkan disparitas masif antara "
            f"Gc (SS ~{ai_gc_ss}, Retrieval ensiklopedis) dan Gf (SS ~{ai_gf_ss}, Penalaran abstrak baru). "
            "Model bertindak sebagai 'Ensiklopedia Berjalan' yang rapuh saat aturan logika diubah sedikit dari data latih."
        )
    elif cfdi <= -15.0:
        audit_findings.append(
            f"UNUSUAL NONVERBAL LEAN (CFDI = {cfdi}): Model memiliki penalaran simbolik kuat namun retrieval terbatas."
        )
    else:
        audit_findings.append(
            f"BALANCED PROFILE (CFDI = {cfdi}): Keseimbangan sehat antara Gc dan Gf."
        )

    recommendations = [
        "Hindari mengeklaim 'Model Memiliki IQ X' dalam rilis pers.",
        "Uji model pada benchmark penalaran fluida murni (mis. ARC-AGI, novel matrix constraints) yang anti-kontaminasi.",
        "Gunakan teknik Test-Time Compute (MCTS, verification search) untuk mendongkrak kemampuan penalaran induktif Gf."
    ]

    return {
        "model_name": model_name,
        "estimated_gc_ss": ai_gc_ss,
        "estimated_gf_ss": ai_gf_ss,
        "cfdi_disparity_index": cfdi,
        "screener_prompts_used": screener_prompt_count,
        "claimed_iq": claimed_iq,
        "fallacy_detected": fallacy_detected,
        "audit_findings": audit_findings,
        "recommendations": recommendations
    }


# ---------------------------------------------------------------------------
# Full Profile Generator
# ---------------------------------------------------------------------------
def generate_full_profile(
    verbal_ss: float,
    nonverbal_ss: float,
    vk_scaled: Optional[float] = None,
    riddles_scaled: Optional[float] = None,
    confidence_level: int = 90,
    examinee_name: str = "Peserta Uji",
    age_str: str = "N/A",
    intended_use: str = "Penyaringan Kognitif Berkala (General Cognitive Screening)"
) -> Dict[str, Any]:
    """Assemble a comprehensive psychometric profile report."""
    comp_ss = estimate_composite_from_scales(verbal_ss, nonverbal_ss)

    v_ci = compute_confidence_interval(verbal_ss, SEM_VERBAL, confidence_level)
    nv_ci = compute_confidence_interval(nonverbal_ss, SEM_NONVERBAL, confidence_level)
    comp_ci = compute_confidence_interval(comp_ss, SEM_COMPOSITE, confidence_level)

    v_cat = get_descriptive_category(verbal_ss)
    nv_cat = get_descriptive_category(nonverbal_ss)
    comp_cat = get_descriptive_category(comp_ss)

    v_pct = ss_to_percentile(verbal_ss)
    nv_pct = ss_to_percentile(nonverbal_ss)
    comp_pct = ss_to_percentile(comp_ss)

    discrepancy = analyze_v_nv_discrepancy(verbal_ss, nonverbal_ss)
    subtests = analyze_subtests(vk_scaled, riddles_scaled)
    ethical = audit_ethical_guardrails(intended_use, verbal_ss, nonverbal_ss)

    return {
        "examinee": {
            "name": examinee_name,
            "age": age_str,
            "intended_use": intended_use
        },
        "scores": {
            "verbal_gc": {
                "standard_score": verbal_ss,
                "percentile_rank": v_pct,
                f"ci_{confidence_level}": v_ci,
                "sem": round(SEM_VERBAL, 2),
                "classification": v_cat
            },
            "nonverbal_gf": {
                "standard_score": nonverbal_ss,
                "percentile_rank": nv_pct,
                f"ci_{confidence_level}": nv_ci,
                "sem": round(SEM_NONVERBAL, 2),
                "classification": nv_cat
            },
            "iq_composite": {
                "standard_score": comp_ss,
                "percentile_rank": comp_pct,
                f"ci_{confidence_level}": comp_ci,
                "sem": round(SEM_COMPOSITE, 2),
                "classification": comp_cat,
                "is_unitary_valid": discrepancy["is_composite_unitary"]
            }
        },
        "discrepancy_analysis": discrepancy,
        "subtest_analysis": subtests,
        "ethical_audit": ethical
    }


def format_text_report(profile: Dict[str, Any]) -> str:
    """Format full profile as a clean, human-readable terminal report."""
    ex = profile["examinee"]
    sc = profile["scores"]
    disc = profile["discrepancy_analysis"]
    sub = profile["subtest_analysis"]
    eth = profile["ethical_audit"]

    lines = []
    lines.append("=" * 76)
    lines.append("       KBIT-2 REVISED CHC COGNITIVE SCREENER & DISCREPANCY AUDITOR")
    lines.append("             Berdasarkan Standar Psikometri Pearson (2022)")
    lines.append("=" * 76)
    lines.append(f"Subjek / Partisipan  : {ex['name']}")
    lines.append(f"Usia                 : {ex['age']}")
    lines.append(f"Tujuan Asesmen       : {ex['intended_use']}")
    lines.append("-" * 76)
    lines.append(f"{'Skala / Domain CHC':<26} {'SS':<6} {'%tile':<8} {'90% CI':<12} {'Klasifikasi Normatif':<24}")
    lines.append("-" * 76)

    v = sc["verbal_gc"]
    nv = sc["nonverbal_gf"]
    comp = sc["iq_composite"]

    lines.append(f"{'Verbal (Gc / Kristalisasi)':<26} {v['standard_score']:<6} {v['percentile_rank']:<8} "
                 f"{v['ci_90'][0]}-{v['ci_90'][1]:<10} {v['classification']['en']:<24}")
    lines.append(f"{'Nonverbal (Gf / Fluida)':<26} {nv['standard_score']:<6} {nv['percentile_rank']:<8} "
                 f"{nv['ci_90'][0]}-{nv['ci_90'][1]:<10} {nv['classification']['en']:<24}")

    valid_tag = "" if comp["is_unitary_valid"] else " [NON-UNITARY / UNINTERPRETABLE]"
    lines.append(f"{'IQ Composite (Global g)':<26} {comp['standard_score']:<6} {comp['percentile_rank']:<8} "
                 f"{comp['ci_90'][0]}-{comp['ci_90'][1]:<10} {comp['classification']['en'] + valid_tag:<24}")
    lines.append("-" * 76)

    lines.append("\n[1] ANALISIS DISKREPANSI CHC (Gc vs Gf Split)")
    lines.append(f"  • Selisih Skor (|V - NV|)   : {disc['difference']} poin")
    lines.append(f"  • Arah Diskrepansi          : {disc['direction']}")
    lines.append(f"  • Signifikansi Statistik   : {disc['significance']}")
    lines.append(f"  • Frekuensi Populasi Normal : {disc['base_rate']} ({disc['rarity']})")
    lines.append(f"  • Validitas Komposit (g)    : {'VALID & UNITARY' if disc['is_composite_unitary'] else 'TIDAK UNITARY (KAUFMAN RULE TRIGGERED)'}")

    if disc["clinical_advisory"]:
        lines.append("\n  [!] CATATAN & ADVISORY KLINIS:")
        for adv in disc["clinical_advisory"]:
            lines.append(f"    * {adv}")

    if sub:
        lines.append("\n[2] ANALISIS SUBTES VERBAL (Scaled Scores, Mean=10, SD=3)")
        lines.append(f"  • Verbal Knowledge : {sub['vk_scaled']} | Riddles : {sub['riddles_scaled']}")
        lines.append(f"  • Selisih Subtes   : {sub['scaled_score_diff']} poin ({sub['significance']}, Base rate {sub['base_rate']})")
        for sn in sub["notes"]:
            lines.append(f"    * {sn}")

    if eth["warnings"]:
        lines.append("\n[3] AUDIT ETIKA & BATASAN SKRINING (GUARDRAIL WARNINGS)")
        for w in eth["warnings"]:
            lines.append(f"  [X] {w}")
    else:
        lines.append("\n[3] AUDIT ETIKA & BATASAN SKRINING: Bersih dari pelanggaran overreach diagnostik.")

    lines.append("=" * 76)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI & Execution Entrypoint
# ---------------------------------------------------------------------------
def run_demo():
    """Execute built-in demonstration cases."""
    print("\n" + "=" * 76)
    print("DEMO KASUS 1: Profil Pearson Official Sample Report (Rosalind Sample, 11y)")
    print("=" * 76)
    p1 = generate_full_profile(
        verbal_ss=134.0,
        nonverbal_ss=123.0,
        vk_scaled=19.0,
        riddles_scaled=14.0,
        confidence_level=90,
        examinee_name="Rosalind Sample (Pearson Official Score Report)",
        age_str="11 years 0 months",
        intended_use="Gifted & Talented Screening Referral"
    )
    print(format_text_report(p1))

    print("\n" + "=" * 76)
    print("DEMO KASUS 2: Disparitas Ekstrem Gc >> Gf (Classic LLM / NVLD Pattern)")
    print("=" * 76)
    p2 = generate_full_profile(
        verbal_ss=128.0,
        nonverbal_ss=88.0,
        vk_scaled=16.0,
        riddles_scaled=15.0,
        confidence_level=90,
        examinee_name="Kasus Studi B (Nonverbal Learning / Visual Reasoning Weakness)",
        age_str="14 years 6 months",
        intended_use="Evaluasi Kinerja Akademik Matematika"
    )
    print(format_text_report(p2))

    print("\n" + "=" * 76)
    print("DEMO KASUS 3: Audit Overreach Diagnostik & Telepractice Breach")
    print("=" * 76)
    p3 = generate_full_profile(
        verbal_ss=62.0,
        nonverbal_ss=65.0,
        examinee_name="Kasus Studi C (Uji Diagnostik Mandiri)",
        age_str="8 years 2 months",
        intended_use="Diagnosis Disabilitas Intelektual untuk penempatan sekolah"
    )
    print(format_text_report(p3))

    tp_audit = audit_telepractice_compliance(
        screen_size_inches=6.1,
        device_type="iPhone 14 Pro",
        has_second_camera=False,
        facilitator_role="Ibu membantu membaca pilihan",
        using_official_qglobal=False
    )
    print("\n[Audit Telepractice]")
    print(f"Status Kepatuhan: {tp_audit['compliance_status']}")
    for v in tp_audit["violations"]:
        print(f"  - {v}")

    print("\n" + "=" * 76)
    print("DEMO KASUS 4: Audit Model AI (LLM-as-a-Judge CFDI Evaluation)")
    print("=" * 76)
    ai_eval = evaluate_ai_model_profile(
        model_name="SynthReason-V2 (Claimed AGI Model)",
        gc_retrieval_score=94.5,
        gf_reasoning_score=38.0,
        screener_prompt_count=15,
        claimed_iq=148.0
    )
    print(f"Model Under Test           : {ai_eval['model_name']}")
    print(f"Estimated Gc SS (Retrieval): {ai_eval['estimated_gc_ss']}")
    print(f"Estimated Gf SS (Novel Gf) : {ai_eval['estimated_gf_ss']}")
    print(f"CFDI Disparity Index       : +{ai_eval['cfdi_disparity_index']} (Gc >> Gf)")
    print(f"Screener Fallacy Detected  : {ai_eval['fallacy_detected']}")
    for f in ai_eval["audit_findings"]:
        print(f"  [*] {f}")


def main():
    parser = argparse.ArgumentParser(
        description="CHC Cognitive Screener & Discrepancy Analyzer (KBIT-2 Revised Psychometric Engine)"
    )
    parser.add_argument("--verbal-ss", type=float, help="Verbal Standard Score (Gc / Crystallized, Mean=100, SD=15)")
    parser.add_argument("--nonverbal-ss", type=float, help="Nonverbal Standard Score (Gf / Fluid, Mean=100, SD=15)")
    parser.add_argument("--vk-scaled", type=float, default=None, help="Verbal Knowledge Scaled Score (Mean=10, SD=3)")
    parser.add_argument("--riddles-scaled", type=float, default=None, help="Riddles Scaled Score (Mean=10, SD=3)")
    parser.add_argument("--confidence", type=int, choices=[90, 95], default=90, help="Confidence Interval level (90 or 95)")
    parser.add_argument("--name", type=str, default="Peserta Uji", help="Examinee name")
    parser.add_argument("--age", type=str, default="N/A", help="Examinee age (e.g. '11:0')")
    parser.add_argument("--purpose", type=str, default="Penyaringan Kognitif Berkala", help="Intended use / purpose")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    parser.add_argument("--demo", action="store_true", help="Run comprehensive demonstration scenarios")
    parser.add_argument("--eval-ai", action="store_true", help="Run AI Model Evaluation audit mode")
    parser.add_argument("--ai-name", type=str, default="Candidate-LLM", help="AI Model Name for --eval-ai")
    parser.add_argument("--ai-gc", type=float, default=90.0, help="AI Gc Retrieval Accuracy %% (0-100)")
    parser.add_argument("--ai-gf", type=float, default=45.0, help="AI Gf Abstract Reasoning Accuracy %% (0-100)")
    parser.add_argument("--ai-prompts", type=int, default=20, help="Number of benchmark test prompts")
    parser.add_argument("--ai-claimed-iq", type=float, default=None, help="Claimed IQ to audit")

    # Telepractice check flags
    parser.add_argument("--audit-telepractice", action="store_true", help="Run telepractice compliance audit")
    parser.add_argument("--screen-size", type=float, default=15.6, help="Screen size in inches diagonal")
    parser.add_argument("--device", type=str, default="Laptop", help="Device type (e.g. Laptop, iPad, Phone)")
    parser.add_argument("--qglobal", action="store_true", help="Using official Q-global digital stimulus")
    parser.add_argument("--facilitator", type=str, default="trained_observer", help="Role of remote facilitator")

    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    if args.eval_ai:
        ai_res = evaluate_ai_model_profile(
            model_name=args.ai_name,
            gc_retrieval_score=args.ai_gc,
            gf_reasoning_score=args.ai_gf,
            screener_prompt_count=args.ai_prompts,
            claimed_iq=args.ai_claimed_iq
        )
        if args.json:
            print(json.dumps(ai_res, indent=2))
        else:
            print("\n" + "=" * 70)
            print(f"AI COGNITIVE DISPARITY & SCREENER AUDIT: {ai_res['model_name']}")
            print("=" * 70)
            print(f"Estimated Gc SS (Retrieval)  : {ai_res['estimated_gc_ss']}")
            print(f"Estimated Gf SS (Novel Gf)   : {ai_res['estimated_gf_ss']}")
            print(f"CFDI Disparity Index         : {ai_res['cfdi_disparity_index']}")
            print(f"Screener Fallacy Triggered   : {ai_res['fallacy_detected']}")
            print("\nTemuan Audit:")
            for f in ai_res["audit_findings"]:
                print(f"  * {f}")
            print("\nRekomendasi:")
            for r in ai_res["recommendations"]:
                print(f"  - {r}")
            print("=" * 70)
        return

    if args.audit_telepractice:
        tp_res = audit_telepractice_compliance(
            screen_size_inches=args.screen_size,
            device_type=args.device,
            has_second_camera=True,
            facilitator_role=args.facilitator,
            using_official_qglobal=args.qglobal
        )
        if args.json:
            print(json.dumps(tp_res, indent=2))
        else:
            print("\n" + "=" * 70)
            print("KBIT-2 REVISED TELEPRACTICE COMPLIANCE AUDIT")
            print("=" * 70)
            print(f"Status Kepatuhan: {tp_res['compliance_status']}")
            if tp_res["violations"]:
                print("\nPelanggaran Ditemukan:")
                for v in tp_res["violations"]:
                    print(f"  [X] {v}")
            if tp_res["passes"]:
                print("\nParameter Memenuhi Syarat:")
                for p in tp_res["passes"]:
                    print(f"  [V] {p}")
            print("=" * 70)
        return

    if args.verbal_ss is None or args.nonverbal_ss is None:
        parser.print_help()
        print("\n[!] Error: Wajib menyertakan minimal --verbal-ss dan --nonverbal-ss (atau gunakan --demo).")
        sys.exit(1)

    profile = generate_full_profile(
        verbal_ss=args.verbal_ss,
        nonverbal_ss=args.nonverbal_ss,
        vk_scaled=args.vk_scaled,
        riddles_scaled=args.riddles_scaled,
        confidence_level=args.confidence,
        examinee_name=args.name,
        age_str=args.age,
        intended_use=args.purpose
    )

    if args.json:
        print(json.dumps(profile, indent=2))
    else:
        print(format_text_report(profile))


if __name__ == "__main__":
    main()
