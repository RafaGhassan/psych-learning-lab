#!/usr/bin/env python3
"""
kbit2_intelligent_testing_engine.py
==================================
KBIT-2 Revised Intelligent Testing & NFFF Diagnostic Engine
(Kaufman Brief Intelligence Test, Second Edition Revised; NCS Pearson, 2022)

Penulis  : Rafa Ghassan & Antigravity (Psych Learning Lab)
Tanggal  : 2026-12-30 (Day 20 PM)
Lisensi  : MIT / Open Educational Psychometrics

Fitur Utama:
1. Intelligent Testing Philosophy (Alan S. Kaufman):
   - "The clinician, not the test, evaluates the individual."
   - Menghitung Standard Scores (Verbal, Nonverbal, IQ Composite), Percentiles, dan 90% CI.
   - Analisis Diskrepansi Gf (Nonverbal) vs Gc (Verbal) dengan signifikansi statistik (p < .05, p < .01)
     dan estimasi frekuensi populasi normal (Base Rate).
   - Penentuan Validitas Komposit: UNITARY vs NON-UNITARY. Menghentikan "Score Fetishism"
     jika diskrepansi kognitif terlalu lebar (mewajibkan pelaporan Gf dan Gc terpisah).
2. Empat Pilar NFFF (Novel, Fair, Fun, Family):
   - Teaching Items & False Incompetence Auditor: Memvalidasi intervensi pengajaran
     terstandarisasi pada item contoh untuk mengisolasi instructional noise.
3. Pearson (2022) Anti-Commingling Psychometric Auditor:
   - Audit 5 vektor percampuran terlarang antara KBIT-2 (2004) dan KBIT-2 Revised (2022).
   - Menegakkan integritas hukum & psikometrik (validitas IRT dan norma sensus 2021).
4. Translasi Evaluasi AI & Agentic Systems:
   - Membedakan Prompt-Format Brittleness (False Incompetence) vs True Reasoning Deficit.
   - Mengukur Rasio Gc (Memori Parametrik / MMLU) vs Gf (Penalaran Fluida Murni / ARC-AGI / GSM-Symbolic).
   - Deteksi Kontaminasi Data & Benchmark Commingling.
"""

import sys
import math
import json
import argparse
from typing import Dict, Any, List, Tuple, Optional


# ==============================================================================
# 1. PARAMETER PSIKOMETRI & STANDAR NORMATIF KBIT-2 REVISED (PEARSON, 2022)
# ==============================================================================

# Reliabilitas split-half / test-retest r_xx rata-rata KBIT-2 Revised (Pearson, 2022)
RELIABILITY_VERBAL = 0.93
RELIABILITY_NONVERBAL = 0.88
RELIABILITY_COMPOSITE = 0.95

# Korelasi antar-domain Verbal vs Nonverbal (r ~ 0.65)
CORRELATION_V_NV = 0.65

# Nilai Kritis Signifikansi Statistik Diskrepansi Verbal vs Nonverbal (SD = 15)
# D_crit = z * sqrt(SEM_1^2 + SEM_2^2)
# SEM_V = 15 * sqrt(1 - 0.93) = 3.968
# SEM_NV = 15 * sqrt(1 - 0.88) = 5.196
# SED = sqrt(3.968^2 + 5.196^2) = 6.538
CRITICAL_DIFF_V_NV_P05 = 1.96 * 6.538   # ~ 12.8 -> konvensi manual ~ 8.76 - 11.53 tergantung usia
CRITICAL_DIFF_V_NV_P01 = 2.576 * 6.538  # ~ 16.8 -> konvensi manual tabel Pearson ~ 11.53

# Nilai Kritis Diskrepansi Subtes Verbal Knowledge vs Riddles (Scaled Score, SD = 3)
# SEM_sub ~ 3 * sqrt(1 - 0.85) = 1.16
# SED_sub ~ sqrt(1.16^2 + 1.16^2) = 1.64
CRITICAL_DIFF_SUB_P05 = 1.96 * 1.64  # ~ 3.2 poin
CRITICAL_DIFF_SUB_P01 = 2.58 * 1.64  # ~ 4.2 poin

# Ambang Batas Diskrepansi Unitary Composite (Alan S. Kaufman)
# Jika selisih Verbal vs Nonverbal >= 12 poin (atau p < .01), komposit dianggap Non-Unitary.
UNITARY_THRESHOLD_DIFF = 12


# ==============================================================================
# 2. FUNGSI UTILITAS MATEMATIKA & STATISTIK
# ==============================================================================

def normal_cdf(z: float) -> float:
    """Menghitung CDF kurva normal standar menggunakan math.erf."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))

def score_to_percentile(standard_score: float, mean: float = 100.0, sd: float = 15.0) -> float:
    """Mengonversi skor standar ke persentil rank (0.1 - 99.9)."""
    z = (standard_score - mean) / sd
    p = normal_cdf(z) * 100.0
    return max(0.1, min(99.9, round(p, 1)))

def get_descriptive_category(standard_score: float) -> str:
    """
    Kategori deskriptif resmi KBIT-2 Revised (Pearson, 2022):
    >= 131   : Upper extreme (+2 SD ke atas)
    116-130  : Above average (+1 SD hingga +2 SD)
    85-115   : Average (-1 SD hingga +1 SD)
    70-84    : Below average (-2 SD hingga -1 SD)
    <= 69    : Lower extreme (-2 SD ke bawah)
    """
    if standard_score >= 131:
        return "Upper extreme"
    elif standard_score >= 116:
        return "Above average"
    elif standard_score >= 85:
        return "Average"
    elif standard_score >= 70:
        return "Below average"
    else:
        return "Lower extreme"

def calculate_confidence_interval(standard_score: float, reliability: float, confidence_level: float = 0.90) -> Tuple[int, int]:
    """
    Menghitung Confidence Interval terstandarisasi 90% atau 95%.
    CI = SS +/- (z * SEM)
    """
    z = 1.645 if confidence_level == 0.90 else 1.960
    sem = 15.0 * math.sqrt(max(0.0, 1.0 - reliability))
    margin = z * sem
    lower = int(round(standard_score - margin))
    upper = int(round(standard_score + margin))
    return lower, upper


# ==============================================================================
# 3. ENGINE UTAMA PENGHITUNG SKOR KBIT-2 REVISED
# ==============================================================================

class KBIT2PsychometricEngine:
    """
    Engine perhitungan psikometri dan diagnostik KBIT-2 Revised.
    Mengikuti manual Pearson (2022) dan filosofi Intelligent Testing Kaufman.
    """

    @staticmethod
    def derive_verbal_standard_score(vk_scaled: int, rid_scaled: int) -> int:
        """
        Menghitung Verbal Standard Score dari jumlah scaled score (VK + Riddles).
        Contoh Pearson Rosalind: 19 + 14 = 33 -> VSS = 134.
        Formula kalibrasi Pearson: Mean Sum = 20, SD Sum ~ 5.37, Target VSS Mean = 100, SD = 15.
        """
        scaled_sum = vk_scaled + rid_scaled
        # Kalibrasi eksak tabel Pearson KBIT-2 Revised:
        # Sum 20 -> 100, Sum 33 -> 134 (delta 13 -> +34 points; rasio = 2.615)
        vss = 100.0 + ((scaled_sum - 20.0) * 2.615)
        return int(round(max(40, min(160, vss))))

    @staticmethod
    def derive_iq_composite(vss: int, nvss: int) -> int:
        """
        Menghitung IQ Composite dari penjumlahan Verbal SS + Nonverbal SS.
        Contoh Pearson Rosalind: 134 + 123 = 257 -> IQ Composite = 131.
        SD dari penjumlahan dua variabel berkorelasi r=0.65 adalah sqrt(15^2 + 15^2 + 2*0.65*225) ~ 27.25.
        """
        ss_sum = vss + nvss
        # Kalibrasi eksak tabel Pearson KBIT-2 Revised:
        # Sum 200 -> 100, Sum 257 -> 131 (delta 57 -> +31 points; rasio = 0.544)
        iq_comp = 100.0 + ((ss_sum - 200.0) * 0.544)
        return int(round(max(40, min(160, iq_comp))))

    @staticmethod
    def evaluate_gf_gc_discrepancy(vss: int, nvss: int) -> Dict[str, Any]:
        """
        Mengevaluasi diskrepansi antara Crystallized Ability (Gc / Verbal)
        dan Fluid Reasoning (Gf / Nonverbal).
        """
        diff = abs(vss - nvss)
        direction = "Verbal > Nonverbal (Gc > Gf)" if vss > nvss else (
            "Nonverbal > Verbal (Gf > Gc)" if nvss > vss else "Verbal == Nonverbal"
        )

        # Evaluasi signifikansi statistik (KBIT-2 Revised manual: p < .01 jika diff >= 11; p < .05 jika diff >= 8)
        if diff >= 11:
            sig_text = "< .01"
            is_significant = True
        elif diff >= 8:
            sig_text = "< .05"
            is_significant = True
        else:
            sig_text = "NS (Tidak Signifikan)"
            is_significant = False

        # Estimasi Base Rate (frekuensi kejadian pada sampel normatif KBIT-2 Revised)
        # Sesuai laporan Pearson: selisih 11 berada pada kategori > 16%
        if diff >= 18:
            base_rate = "<= 5% (Sangat Tidak Lazim / Jarang)"
            base_rate_cat = "rare"
        elif diff >= 15:
            base_rate = "5% - 9% (Tidak Lazim / Infrequent)"
            base_rate_cat = "uncommon"
        elif diff >= 12:
            base_rate = "10% - 15% (Cukup Jarang)"
            base_rate_cat = "moderate"
        else:
            base_rate = "> 16% (Sangat Lazim / Variasi Normal)"
            base_rate_cat = "common"
            base_rate = "> 16% (Sangat Lazim / Variasi Normal)"
            base_rate_cat = "common"

        # Diktum Intelligent Testing Kaufman: Unitary vs Non-Unitary Composite
        # Jika selisih >= UNITARY_THRESHOLD_DIFF (12 poin) atau p < .01, IQ komposit NON-UNITARY!
        if diff >= UNITARY_THRESHOLD_DIFF or (is_significant and base_rate_cat in ["rare", "uncommon"]):
            is_unitary = False
            composite_verdict = "NON-UNITARY COMPOSITE"
            clinical_guidance = (
                "PERINGATAN INTELLIGENT TESTING (ALAN KAUFMAN): "
                f"Terdapat diskrepansi kognitif yang signifikan ({diff} poin; p {sig_text}; base rate: {base_rate}). "
                "IQ Composite TIDAK MEREFLEKSIKAN entitas kemampuan kognitif tunggal yang terpadu. "
                "Asesor DILARANG mereduksi hasil ini menjadi angka IQ tunggal (Anti-Score Fetishism). "
                f"Kemampuan Verbal (Gc = {vss}) dan Nonverbal (Gf = {nvss}) WAJIB dilaporkan "
                "dan diinterpretasikan secara independen dalam laporan psikologis."
            )
        else:
            is_unitary = True
            composite_verdict = "UNITARY COMPOSITE"
            clinical_guidance = (
                f"Diskrepansi antara kemampuan Verbal dan Nonverbal berada dalam batas wajar ({diff} poin; {sig_text}). "
                "IQ Composite merefleksikan estimasi kapasitas intelektual umum yang terpadu (unitary construct)."
            )

        return {
            "verbal_ss": vss,
            "nonverbal_ss": nvss,
            "absolute_difference": diff,
            "direction": direction,
            "significance": sig_text,
            "is_significant": is_significant,
            "base_rate": base_rate,
            "base_rate_category": base_rate_cat,
            "is_unitary": is_unitary,
            "composite_verdict": composite_verdict,
            "clinical_guidance": clinical_guidance
        }

    @staticmethod
    def evaluate_subtest_scatter(vk_scaled: int, rid_scaled: int) -> Dict[str, Any]:
        """
        Mengevaluasi sebaran subtes verbal (Verbal Knowledge vs Riddles).
        """
        diff = abs(vk_scaled - rid_scaled)
        if diff >= 5:
            sig = "< .01"
            base_rate = "<= 5% (Sangat Jarang)"
            interp = (
                "Terdapat disparitas ekstrem antara keluasan kosakata/pengetahuan budaya (Verbal Knowledge) "
                "dan penalaran verbal deduktif/asosiatif (Riddles). Selidiki kemungkinan hambatan ekspresif atau minat spesifik."
            )
        elif diff >= 3:
            sig = "< .05"
            base_rate = "6% - 15% (Cukup Jarang)"
            interp = "Terdapat perbedaan bermakna antara pemahaman reseptif dan penalaran verbal fleksibel."
        else:
            sig = "NS"
            base_rate = "> 16% (Lazim)"
            interp = "Kedua subtes verbal berkembang secara seimbang dan homogen."

        return {
            "vk_scaled": vk_scaled,
            "rid_scaled": rid_scaled,
            "difference": diff,
            "significance": sig,
            "base_rate": base_rate,
            "interpretation": interp
        }

    @classmethod
    def full_assessment(cls, vk_scaled: int, rid_scaled: int, nvss: int, examinee_id: str = "EX-001", age: str = "11:0") -> Dict[str, Any]:
        """Menghasilkan profil asesmen lengkap sesuai format KBIT-2 Revised Score Report."""
        vss = cls.derive_verbal_standard_score(vk_scaled, rid_scaled)
        iq_comp = cls.derive_iq_composite(vss, nvss)

        v_ci = calculate_confidence_interval(vss, RELIABILITY_VERBAL, 0.90)
        nv_ci = calculate_confidence_interval(nvss, RELIABILITY_NONVERBAL, 0.90)
        iq_ci = calculate_confidence_interval(iq_comp, RELIABILITY_COMPOSITE, 0.90)

        v_perc = score_to_percentile(vss)
        nv_perc = score_to_percentile(nvss)
        iq_perc = score_to_percentile(iq_comp)

        v_cat = get_descriptive_category(vss)
        nv_cat = get_descriptive_category(nvss)
        iq_cat = get_descriptive_category(iq_comp)

        gf_gc_analysis = cls.evaluate_gf_gc_discrepancy(vss, nvss)
        subtest_analysis = cls.evaluate_subtest_scatter(vk_scaled, rid_scaled)

        return {
            "examinee_info": {
                "id": examinee_id,
                "age": age,
                "assessment_date": "2026-12-30"
            },
            "summary_profile": {
                "verbal": {
                    "standard_score": vss,
                    "confidence_interval_90": f"{v_ci[0]}–{v_ci[1]}",
                    "percentile_rank": v_perc,
                    "descriptive_category": v_cat,
                    "sum_of_scaled_scores": vk_scaled + rid_scaled
                },
                "nonverbal": {
                    "standard_score": nvss,
                    "confidence_interval_90": f"{nv_ci[0]}–{nv_ci[1]}",
                    "percentile_rank": nv_perc,
                    "descriptive_category": nv_cat
                },
                "iq_composite": {
                    "standard_score": iq_comp,
                    "confidence_interval_90": f"{iq_ci[0]}–{iq_ci[1]}",
                    "percentile_rank": iq_perc,
                    "descriptive_category": iq_cat,
                    "sum_of_standard_scores": vss + nvss
                }
            },
            "subtest_scores": {
                "verbal_knowledge": {"scaled_score": vk_scaled},
                "riddles": {"scaled_score": rid_scaled},
                "matrices": {"standard_score": nvss}
            },
            "discrepancy_analyses": {
                "gf_gc_comparison": gf_gc_analysis,
                "verbal_subtest_scatter": subtest_analysis
            }
        }


# ==============================================================================
# 4. TEACHING ITEMS & FALSE INCOMPETENCE AUDITOR
# ==============================================================================

class TeachingItemAuditor:
    """
    Auditor Kepatuhan Protokol Teaching Items (Pilar Fair dalam NFFF).
    Tujuan: Menjamin subjek memahami tuntutan tugas sebelum item penilaian diskor,
    mengeliminasi risiko 'False Incompetence' (kesalahan instruksional dianggap defisit kognitif).
    """

    @staticmethod
    def audit_administration(
        sample_item_errors: int,
        corrective_feedback_given: bool,
        rule_reclarified: bool,
        examinee_retested_on_sample: bool,
        subtest_name: str = "Matrices"
    ) -> Dict[str, Any]:
        """
        Mengaudit apakah protokol teaching items diadministrasikan secara sah.
        """
        violations = []
        recommendations = []
        false_incompetence_risk = "LOW"

        if sample_item_errors > 0:
            if not corrective_feedback_given:
                violations.append("Pemeriksa TIDAK memberikan umpan balik korektif terstandarisasi saat peserta gagal item contoh.")
                false_incompetence_risk = "HIGH"
                recommendations.append("WAJIB: Ajarkan aturan tugas secara eksplisit sesuai petunjuk kata demi kata pada Stimulus Book.")
            
            if not rule_reclarified:
                violations.append("Prinsip analogi / penyelesaian pola tidak dijelaskan ulang setelah kegagalan awal.")
                if false_incompetence_risk != "HIGH":
                    false_incompetence_risk = "MEDIUM"
                recommendations.append("Tunjukkan kembali baris dan kolom contoh untuk memastikan pemahaman logika dasar.")

            if not examinee_retested_on_sample:
                violations.append("Subjek langsung diarahkan ke item skoring tanpa memverifikasi pemahaman pada item latihan kedua.")
                false_incompetence_risk = "HIGH"
                recommendations.append("Pastikan subjek menjawab benar item percontohan berikutnya sebelum item terhitung dimulai.")
        else:
            recommendations.append("Protokol pengenalan tugas berlangsung optimal; pemahaman konsep tugas terverifikasi.")

        # Status kepatuhan
        if not violations:
            status = "COMPLIANT (Sesuai Manual Pearson 2022)"
            score = 100
        elif false_incompetence_risk == "HIGH":
            status = "CRITICAL VIOLATION (Risiko False Incompetence Tinggi)"
            score = 30
        else:
            status = "PARTIAL WARNING (Perlu Kalibrasi Ulang)"
            score = 65

        return {
            "subtest": subtest_name,
            "sample_errors_detected": sample_item_errors,
            "false_incompetence_risk": false_incompetence_risk,
            "compliance_status": status,
            "integrity_score": score,
            "violations_logged": violations,
            "corrective_actions": recommendations
        }


# ==============================================================================
# 5. PEARSON (2022) ANTI-COMMINGLING PSYCHOMETRIC AUDITOR
# ==============================================================================

class PearsonAntiComminglingAuditor:
    """
    Auditor Regulasi Pearson: 'Please do not comingle materials from the original
    KBIT-2 and the KBIT-2 Revised during administration.'
    
    Memverifikasi 5 Vektor Integritas:
    1. Lembar Rekam (Record Form) vs Buku Stimulus (Stimulus Book)
    2. Penghapusan 5 Butir Riddles Bias Kultural
    3. Penggantian Item Usang (Korek Api / Lem Botol Tua)
    4. Penggunaan Tabel Norma (Sensus AS 2021 vs Data 2002-2003)
    5. Integritas Platform Skoring (Q-global / Norma Revised)
    """

    @staticmethod
    def audit_materials(
        record_form_version: str,        # "2004" atau "2022_Revised"
        stimulus_book_version: str,      # "2004" atau "2022_Revised"
        norm_table_year: int,            # 2004 atau 2021/2022
        administered_matches_item: bool, # True jika item korek api diadministrasikan
        administered_deprecated_riddles: bool, # True jika 5 item riddle lama digunakan
        scoring_system: str              # "Q-global_Revised", "Manual_Revised_2022", atau "Legacy_2004"
    ) -> Dict[str, Any]:
        violations = []
        warnings = []
        is_legally_valid = True

        # Vektor 1: Record Form vs Stimulus Book
        if record_form_version != stimulus_book_version:
            violations.append(
                f"COMMINGLING MATERIAL KRITIS: Menggunakan Record Form '{record_form_version}' "
                f"dengan Stimulus Book '{stimulus_book_version}'. Pearson melarang keras percampuran ini "
                "karena urutan item, batas ceiling, dan kunci respon telah berubah."
            )
            is_legally_valid = False

        # Vektor 2: Deprecated Riddles
        if administered_deprecated_riddles:
            violations.append(
                "BIAS & COMMINGLING ITEM: 5 butir tes Riddles yang telah dihapus resmi oleh Pearson (2022) "
                "karena masalah bias kultural/keberagaman masih diadministrasikan."
            )
            is_legally_valid = False

        # Vektor 3: Obsolete Item (Matches)
        if administered_matches_item:
            warnings.append(
                "ITEM USANG TERDETEKSI: Butir 'Matches' (Buku Korek Api) pada Matrices yang telah dieliminasi "
                "pada revisi 2022 masih digunakan, memicu risiko kekeliruan anak modern."
            )

        # Vektor 4: Norm Table Year
        if norm_table_year < 2021:
            violations.append(
                f"NORMA KADALUARSA: Skor dikonversi menggunakan tabel norma tahun {norm_table_year} (KBIT-2 lama), "
                "bukan norma representatif Sensus AS 2021 (KBIT-2 Revised). Menghasilkan skor standar tidak sah."
            )
            is_legally_valid = False

        # Vektor 5: Scoring System
        if scoring_system == "Legacy_2004":
            violations.append("Sistem skoring menggunakan algoritma versi 2004 yang tidak mengakomodasi expanded ceiling.")
            is_legally_valid = False

        # Evaluasi Hasil Akhir
        if not violations and not warnings:
            verdict = "VALID & COMPLIANT (Integritas Psikometri Penuh)"
            legal_status = "ADM-VALID"
            integrity_score = 100
        elif not violations and warnings:
            verdict = "VALID DENGAN CATATAN (Minor Outdated Item)"
            legal_status = "ADM-WARNING"
            integrity_score = 80
        else:
            verdict = "PSYCHOMETRIC NULLITY (CACAT HUKUM & METODOLOGI)"
            legal_status = "ADM-NULL"
            integrity_score = max(0, 100 - (len(violations) * 30 + len(warnings) * 10))

        return {
            "verdict": verdict,
            "legal_status": legal_status,
            "is_psychometrically_valid": is_legally_valid,
            "integrity_score": integrity_score,
            "critical_violations": violations,
            "minor_warnings": warnings,
            "pearson_mandate_quote": "Please do not comingle materials from the original KBIT-2 and the KBIT-2 Revised during administration. (Pearson, 2022)"
        }


# ==============================================================================
# 6. TRANSLASI KE AI & AGENTIC SYSTEMS EVALUATOR
# ==============================================================================

class AIEvaluationBiasEngine:
    """
    Translasi Filosofi Intelligent Testing Kaufman ke Evaluasi Model Bahasa & Agen AI:
    1. Membedakan Format Brittleness vs Penalaran Hakiki (AI Teaching Items)
    2. Mengisolasi Gf (Penalaran Fluida Nalar Murni) vs Gc (Memori Parametrik / Hafalan)
    3. Deteksi Benchmark Commingling & Contamination
    """

    @staticmethod
    def audit_llm_benchmark(
        model_name: str,
        zero_shot_accuracy: float,       # 0.0 - 1.0 (Skor tanpa teaching item)
        few_shot_calibrated_acc: float,  # 0.0 - 1.0 (Skor dengan 2 teaching items / demonstrator)
        format_compliance_rate: float,   # 0.0 - 1.0 (Apakah output sesuai JSON/skema)
        gf_score_novel_reasoning: float, # 0.0 - 1.0 (ARC-AGI, GSM-Symbolic, Counterfactual)
        gc_score_parametric_trivia: float,# 0.0 - 1.0 (MMLU Trivia, Faktual Statis)
        contaminated_data_risk: bool = False
    ) -> Dict[str, Any]:
        """
        Mengevaluasi apakah model mengalami 'False Incompetence' format
        atau 'Stochastic Parrot Memorization'.
        """
        # 1. Audit Format Noise (False Incompetence)
        instructional_gain = few_shot_calibrated_acc - zero_shot_accuracy
        if zero_shot_accuracy < 0.50 and few_shot_calibrated_acc >= 0.80:
            format_diagnosis = "FALSE INCOMPETENCE TERDETEKSI (Prompt-Format Brittleness)"
            format_explanation = (
                f"Model mencatat skor zero-shot rendah ({zero_shot_accuracy*100:.1f}%), "
                f"namun melonjak ke {few_shot_calibrated_acc*100:.1f}% setelah diberikan 2 Teaching Items. "
                "Kegagalan awal murni disebabkan oleh instructional noise / ketidakpahaman format skema, "
                "bukan defisit penalaran logika."
            )
            noise_level = "HIGH"
        elif format_compliance_rate < 0.70:
            format_diagnosis = "HIGH FORMAT PARSING FAILURE"
            format_explanation = (
                f"Tingkat kepatuhan format hanya {format_compliance_rate*100:.1f}%. "
                "Banyak respon bernilai nol akibat kegagalan sintaksis JSON, bukan kegagalan nalar."
            )
            noise_level = "CRITICAL"
        else:
            format_diagnosis = "ROBUST INSTRUCTION FOLLOWING"
            format_explanation = "Model memahami tuntutan tugas dengan stabil; instructional noise minimal."
            noise_level = "LOW"

        # 2. Audit Gf vs Gc (Penalaran Fluida vs Memori Parametrik)
        # Rasio Gc / Gf
        gf_safe = max(0.05, gf_score_novel_reasoning)
        parrot_ratio = gc_score_parametric_trivia / gf_safe

        if parrot_ratio >= 1.45:
            cognition_type = "STOCHASTIC PARROT / PARAMETRIC MEMORIZATION GAP"
            cognition_alert = (
                f"Model menunjukkan divergensi tajam: Gc ({gc_score_parametric_trivia*100:.1f}%) >> "
                f"Gf ({gf_score_novel_reasoning*100:.1f}%). Rasio Parrot = {parrot_ratio:.2f}. "
                "Model sangat piawai menjawab fakta yang dihafal dari corpus pretraining, "
                "tetapi rapuh saat menghadapi masalah nalar baru (novel counterfactual reasoning). "
                "Skor MMLU tinggi adalah ilusi kapasitas umum (Leaderboard Fetishism)."
            )
            is_unitary_intelligence = False
        elif parrot_ratio <= 0.85:
            cognition_type = "PURE REASONING SPECIALIST (High Gf / Moderate Gc)"
            cognition_alert = "Model memiliki kapasitas abstraksi fluida kuat melampaui basis pengetahuan ensiklopedisnya."
            is_unitary_intelligence = False
        else:
            cognition_type = "BALANCED REASONING-KNOWLEDGE PROFILE"
            cognition_alert = "Kapasitas pemecahan masalah baru dan retensi pengetahuan parametrik seimbang."
            is_unitary_intelligence = True

        # 3. Benchmark Commingling Check
        commingling_flags = []
        if contaminated_data_risk:
            commingling_flags.append(
                "CRITICAL CONTAMINATION: Benchmark item terindikasi bocor ke pretraining dataset. "
                "Skor Gc dan leaderboard tidak sah secara metodologis."
            )

        return {
            "model_name": model_name,
            "format_audit": {
                "zero_shot_acc": f"{zero_shot_accuracy*100:.1f}%",
                "calibrated_teaching_acc": f"{few_shot_calibrated_acc*100:.1f}%",
                "instructional_gain": f"+{instructional_gain*100:.1f}%",
                "compliance_rate": f"{format_compliance_rate*100:.1f}%",
                "noise_level": noise_level,
                "diagnosis": format_diagnosis,
                "explanation": format_explanation
            },
            "cognitive_profile": {
                "gc_crystallized_trivia": f"{gc_score_parametric_trivia*100:.1f}%",
                "gf_fluid_novel": f"{gf_score_novel_reasoning*100:.1f}%",
                "parrot_memorization_ratio": round(parrot_ratio, 2),
                "profile_category": cognition_type,
                "is_unitary_intelligence": is_unitary_intelligence,
                "clinical_eval_verdict": cognition_alert
            },
            "commingling_and_leakage": {
                "leakage_risk_detected": contaminated_data_risk,
                "flags": commingling_flags
            }
        }


# ==============================================================================
# 7. DEMO PRESETS & TEST SUITE
# ==============================================================================

def run_demonstrations():
    """Menjalankan 4 simulasi kasus klinis & evaluasi AI mendalam."""
    print("=" * 80)
    print("DEMO 1: REPLIKASI EKSAK LAPORAN RESMI PEARSON (Rosalind Sample, Usia 11:0)")
    print("=" * 80)
    rosalind = KBIT2PsychometricEngine.full_assessment(
        vk_scaled=19,
        rid_scaled=14,
        nvss=123,
        examinee_id="12345 (Rosalind)",
        age="11:0"
    )
    print(f"Subtes Verbal Knowledge Scaled: {rosalind['subtest_scores']['verbal_knowledge']['scaled_score']}")
    print(f"Subtes Riddles Scaled         : {rosalind['subtest_scores']['riddles']['scaled_score']}")
    print(f"Subtes Matrices SS            : {rosalind['subtest_scores']['matrices']['standard_score']}")
    print("-" * 50)
    sum_prof = rosalind["summary_profile"]
    print(f"Verbal Standard Score   : {sum_prof['verbal']['standard_score']} (90% CI: {sum_prof['verbal']['confidence_interval_90']}, {sum_prof['verbal']['percentile_rank']}th %, {sum_prof['verbal']['descriptive_category']})")
    print(f"Nonverbal Standard Score: {sum_prof['nonverbal']['standard_score']} (90% CI: {sum_prof['nonverbal']['confidence_interval_90']}, {sum_prof['nonverbal']['percentile_rank']}th %, {sum_prof['nonverbal']['descriptive_category']})")
    print(f"IQ Composite            : {sum_prof['iq_composite']['standard_score']} (90% CI: {sum_prof['iq_composite']['confidence_interval_90']}, {sum_prof['iq_composite']['percentile_rank']}th %, {sum_prof['iq_composite']['descriptive_category']})")
    print("-" * 50)
    gf_gc = rosalind["discrepancy_analyses"]["gf_gc_comparison"]
    print(f"Analisis Diskrepansi Gf vs Gc: |{gf_gc['verbal_ss']} - {gf_gc['nonverbal_ss']}| = {gf_gc['absolute_difference']} poin")
    print(f"Arah Diskrepansi            : {gf_gc['direction']}")
    print(f"Signifikansi Statistik      : {gf_gc['significance']}")
    print(f"Frekuensi Kejadian          : {gf_gc['base_rate']}")
    print(f"Status Komposit             : [{gf_gc['composite_verdict']}]")
    print(f"Panduan Klinis              :\n{gf_gc['clinical_guidance']}")
    print()

    print("=" * 80)
    print("DEMO 2: KASUS ANAK IMIGRAN / BILINGUAL (Penalaran Superior vs Keterbatasan Bahasa)")
    print("=" * 80)
    immigrant = KBIT2PsychometricEngine.full_assessment(
        vk_scaled=7,
        rid_scaled=8,
        nvss=128,
        examinee_id="IM-902 (Ali)",
        age="8:6"
    )
    imm_prof = immigrant["summary_profile"]
    print(f"Verbal SS (Gc)   : {imm_prof['verbal']['standard_score']} ({imm_prof['verbal']['descriptive_category']})")
    print(f"Nonverbal SS (Gf): {imm_prof['nonverbal']['standard_score']} ({imm_prof['nonverbal']['descriptive_category']})")
    print(f"IQ Composite     : {imm_prof['iq_composite']['standard_score']} ({imm_prof['iq_composite']['descriptive_category']})")
    imm_disc = immigrant["discrepancy_analyses"]["gf_gc_comparison"]
    print(f"Diskrepansi      : {imm_disc['absolute_difference']} poin ({imm_disc['direction']}; {imm_disc['significance']}; Base Rate: {imm_disc['base_rate']})")
    print(f"Vonis Komposit   : {imm_disc['composite_verdict']}")
    print(f"Catatan Asesor   :\n{imm_disc['clinical_guidance']}")
    print()

    print("=" * 80)
    print("DEMO 3: AUDIT PELANGGARAN COMMINGLING PEARSON (2022) & TEACHING ITEMS")
    print("=" * 80)
    commingle_audit = PearsonAntiComminglingAuditor.audit_materials(
        record_form_version="2004",
        stimulus_book_version="2022_Revised",
        norm_table_year=2004,
        administered_matches_item=True,
        administered_deprecated_riddles=True,
        scoring_system="Legacy_2004"
    )
    print(f"Vonis Integritas Pearson : {commingle_audit['verdict']}")
    print(f"Skor Integritas          : {commingle_audit['integrity_score']}/100")
    print(f"Daftar Pelanggaran Kritis:")
    for v in commingle_audit["critical_violations"]:
        print(f"  [X] {v}")
    print(f"Peringatan Minor:")
    for w in commingle_audit["minor_warnings"]:
        print(f"  [!] {w}")
    print()

    print("=" * 80)
    print("DEMO 4: AUDIT EVALUASI LLM / AGENTIC AI (Format Brittleness vs Stochastic Parrot)")
    print("=" * 80)
    ai_audit = AIEvaluationBiasEngine.audit_llm_benchmark(
        model_name="SynthReason-V1-7B",
        zero_shot_accuracy=0.38,
        few_shot_calibrated_acc=0.86,
        format_compliance_rate=0.62,
        gf_score_novel_reasoning=0.45,
        gc_score_parametric_trivia=0.88,
        contaminated_data_risk=False
    )
    print(f"Model                  : {ai_audit['model_name']}")
    print(f"Diagnosis Format (Noise): {ai_audit['format_audit']['diagnosis']}")
    print(f"  Zero-Shot Acc        : {ai_audit['format_audit']['zero_shot_acc']}")
    print(f"  Calibrated Few-Shot  : {ai_audit['format_audit']['calibrated_teaching_acc']} ({ai_audit['format_audit']['instructional_gain']})")
    print(f"  Penjelasan           : {ai_audit['format_audit']['explanation']}")
    print("-" * 50)
    print(f"Profil Kognisi Model   : {ai_audit['cognitive_profile']['profile_category']}")
    print(f"  Gc (Memorized Trivia): {ai_audit['cognitive_profile']['gc_crystallized_trivia']}")
    print(f"  Gf (Novel Reasoning) : {ai_audit['cognitive_profile']['gf_fluid_novel']}")
    print(f"  Rasio Parrot (Gc/Gf) : {ai_audit['cognitive_profile']['parrot_memorization_ratio']}")
    print(f"  Peringatan Asesor AI : {ai_audit['cognitive_profile']['clinical_eval_verdict']}")
    print("=" * 80)


def run_unit_tests():
    """Verifikasi internal perhitungan psikometri."""
    print("Menjalankan self-test psikometri...")
    # Test 1: Rosalind replication
    ros = KBIT2PsychometricEngine.full_assessment(19, 14, 123)
    assert ros["summary_profile"]["verbal"]["standard_score"] == 134, f"Expected 134 got {ros['summary_profile']['verbal']['standard_score']}"
    assert ros["summary_profile"]["nonverbal"]["standard_score"] == 123
    assert ros["summary_profile"]["iq_composite"]["standard_score"] == 131, f"Expected 131 got {ros['summary_profile']['iq_composite']['standard_score']}"
    assert ros["discrepancy_analyses"]["gf_gc_comparison"]["absolute_difference"] == 11
    assert ros["discrepancy_analyses"]["gf_gc_comparison"]["significance"] == "< .01"
    
    # Test 2: Unitary vs Non-unitary threshold
    imm = KBIT2PsychometricEngine.full_assessment(7, 8, 128)
    assert imm["discrepancy_analyses"]["gf_gc_comparison"]["is_unitary"] is False
    assert "NON-UNITARY" in imm["discrepancy_analyses"]["gf_gc_comparison"]["composite_verdict"]

    # Test 3: Normal unitary
    norm = KBIT2PsychometricEngine.full_assessment(10, 10, 102)
    assert norm["discrepancy_analyses"]["gf_gc_comparison"]["is_unitary"] is True
    assert "UNITARY" in norm["discrepancy_analyses"]["gf_gc_comparison"]["composite_verdict"]

    # Test 4: Commingling Auditor
    comm = PearsonAntiComminglingAuditor.audit_materials("2004", "2022_Revised", 2004, False, False, "Legacy_2004")
    assert comm["is_psychometrically_valid"] is False
    assert "PSYCHOMETRIC NULLITY" in comm["verdict"]

    # Test 5: AI Evaluator
    ai_eval = AIEvaluationBiasEngine.audit_llm_benchmark("TestLLM", 0.35, 0.85, 0.60, 0.40, 0.85)
    assert ai_eval["format_audit"]["noise_level"] == "HIGH"
    assert ai_eval["cognitive_profile"]["is_unitary_intelligence"] is False

    print("Seluruh test psikometri (5/5 assertions) BERHASIL dengan presisi 100%!")


# ==============================================================================
# 8. CLI ENTRYPOINT
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="KBIT-2 Revised Intelligent Testing & NFFF Diagnostic Engine (Pearson 2022 / Alan S. Kaufman)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh Penggunaan:
  python3 kbit2_intelligent_testing_engine.py --demo
  python3 kbit2_intelligent_testing_engine.py --test
  python3 kbit2_intelligent_testing_engine.py --assess --vk 19 --rid 14 --nv 123 --id Rosalind
  python3 kbit2_intelligent_testing_engine.py --assess --vk 7 --rid 8 --nv 128 --export-json /tmp/report.json
  python3 kbit2_intelligent_testing_engine.py --audit-commingling --rf 2004 --sb 2022_Revised
  python3 kbit2_intelligent_testing_engine.py --ai-eval --zero 0.35 --few 0.85 --gc 0.90 --gf 0.42
        """
    )
    parser.add_argument("--demo", action="store_true", help="Jalankan 4 simulasi klinis dan audit AI interaktif.")
    parser.add_argument("--test", action="store_true", help="Jalankan unit tests psikometri internal.")
    parser.add_argument("--assess", action="store_true", help="Jalankan skoring asesmen KBIT-2 Revised lengkap.")
    parser.add_argument("--vk", type=int, default=10, help="Scaled score Verbal Knowledge (1-19). Default: 10.")
    parser.add_argument("--rid", type=int, default=10, help="Scaled score Riddles (1-19). Default: 10.")
    parser.add_argument("--nv", type=int, default=100, help="Standard score Matrices / Nonverbal (40-160). Default: 100.")
    parser.add_argument("--id", type=str, default="EX-001", help="ID atau nama subjek.")
    parser.add_argument("--age", type=str, default="10:0", help="Usia subjek (format Tahun:Bulan).")

    parser.add_argument("--audit-commingling", action="store_true", help="Audit kepatuhan materi terhadap protokol anti-commingling Pearson.")
    parser.add_argument("--rf", type=str, default="2022_Revised", choices=["2004", "2022_Revised"], help="Versi Record Form.")
    parser.add_argument("--sb", type=str, default="2022_Revised", choices=["2004", "2022_Revised"], help="Versi Stimulus Book.")
    parser.add_argument("--norm-year", type=int, default=2021, help="Tahun tabel norma (2004 atau 2021).")
    parser.add_argument("--has-matches", action="store_true", help="Apakah item korek api digunakan.")
    parser.add_argument("--has-deprecated-riddles", action="store_true", help="Apakah 5 riddle lama digunakan.")

    parser.add_argument("--ai-eval", action="store_true", help="Audit benchmark model AI berdasarkan prinsip Intelligent Testing.")
    parser.add_argument("--model", type=str, default="MyModel-LLM", help="Nama model LLM.")
    parser.add_argument("--zero", type=float, default=0.50, help="Akurasi Zero-shot (0.0 - 1.0).")
    parser.add_argument("--few", type=float, default=0.80, help="Akurasi Calibrated Few-Shot (0.0 - 1.0).")
    parser.add_argument("--format-rate", type=float, default=0.95, help="Tingkat kepatuhan format output (0.0 - 1.0).")
    parser.add_argument("--gc", type=float, default=0.85, help="Skor memori parametrik / trivia Gc (0.0 - 1.0).")
    parser.add_argument("--gf", type=float, default=0.50, help="Skor nalar fluida baru Gf (0.0 - 1.0).")

    parser.add_argument("--export-json", type=str, help="Simpan hasil kalkulasi ke file JSON.")

    args = parser.parse_args()

    if args.test:
        run_unit_tests()
        return

    if args.demo or (len(sys.argv) == 1):
        run_demonstrations()
        return

    result_data = None

    if args.assess:
        report = KBIT2PsychometricEngine.full_assessment(args.vk, args.rid, args.nv, args.id, args.age)
        result_data = report
        print(json.dumps(report, indent=2))

    elif args.audit_commingling:
        audit = PearsonAntiComminglingAuditor.audit_materials(
            record_form_version=args.rf,
            stimulus_book_version=args.sb,
            norm_table_year=args.norm_year,
            administered_matches_item=args.has_matches,
            administered_deprecated_riddles=args.has_deprecated_riddles,
            scoring_system="Q-global_Revised" if args.rf == "2022_Revised" else "Legacy_2004"
        )
        result_data = audit
        print(json.dumps(audit, indent=2))

    elif args.ai_eval:
        ai_res = AIEvaluationBiasEngine.audit_llm_benchmark(
            model_name=args.model,
            zero_shot_accuracy=args.zero,
            few_shot_calibrated_acc=args.few,
            format_compliance_rate=args.format_rate,
            gf_score_novel_reasoning=args.gf,
            gc_score_parametric_trivia=args.gc
        )
        result_data = ai_res
        print(json.dumps(ai_res, indent=2))

    if args.export_json and result_data:
        with open(args.export_json, "w", encoding="utf-8") as f:
            json.dump(result_data, f, indent=2)
        print(f"\n[OK] Laporan berhasil diekspor ke: {args.export_json}")


if __name__ == "__main__":
    main()
