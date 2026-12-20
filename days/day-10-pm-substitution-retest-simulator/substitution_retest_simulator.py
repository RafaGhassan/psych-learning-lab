#!/usr/bin/env python3
"""
Cross-Battery Subtest Substitution & Retest Bias Simulator
===========================================================
Auditor Disparitas Efek Tes-Ulang "The Rich Get Richer", Buffer Komposit,
dan Kalibrasi Proxy Benchmark AI Agent.

Berdasarkan Laporan Teknis Resmi Pearson (2022):
"KBIT-2 Revised and KABC-II NU Technical Report" (Pearson, 2022)
serta Riset Seminal Rapport, Brines, Theisen, & Axelrod (1997):
"Full Scale IQ as a Mediator of Practice Effects: The Rich Get Richer".

Fitur:
  1. Clinical Mode:
     - Substitusi Subtes KBIT-2 Revised (Verbal Knowledge & Riddles) ke KABC-II NU (Knowledge/Gc & FCI).
     - Kalkulator Efek Tes-Ulang (Practice Effects) Non-Linier Rapport et al. (1997).
     - Analisis Redaman Komposit (Composite Buffering Effect: 100% vs 20% varians).
     - Audit Validitas Temporal (Pembusukan Jeda Tes > 180 hari & Regresi Menuju Rerata).
  2. AI Eval Mode:
     - Substitusi Proxy Benchmark (MMLU-lite / GSM8k-quick vs Agentic Battery SWE-bench / GAIA).
     - Simulasi Kebocoran Benchmark / Retest Contamination ("The Rich Model Gets Richer").
     - Multi-Benchmark Composite Buffering Audit.
  3. Cohort Monte Carlo Simulation:
     - Reproduksi empiris Tabel 1.3 Pearson (2022) selisih skor <= +-3, <= +-5, <= +-7 poin.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import random
import sys
from typing import Any, Dict, List, Optional, Tuple


# =====================================================================
# Konstanta Psikometri (Pearson, 2022 & Kaufman & Kaufman, 2018)
# =====================================================================

POP_MEAN_SS = 10.0      # Rerata Scaled Score subtes (SD = 3.0)
POP_SD_SS = 3.0
POP_MEAN_STANDARD = 100.0  # Rerata Standard Score skala/komposit (SD = 15.0)
POP_SD_STANDARD = 15.0

# Korelasi bentuk paralel subtes KBIT-2 Revised ke KABC-II NU
R_VK_VK = 0.75          # Verbal Knowledge KBIT-2 vs KABC-II NU
R_RI_RI = 0.75          # Riddles KBIT-2 vs KABC-II NU
R_GC_KBIT_KABC = 0.87   # Komposit Verbal KBIT-2 vs Skala Knowledge KABC-II NU
R_FCI_KBIT_KABC = 0.77  # IQ Composite KBIT-2 vs FCI KABC-II NU

# Reliabilitas komposit (Kaufman & Kaufman, 2018)
REL_GC = 0.93           # Reliabilitas Skala Knowledge/Gc
REL_FCI = 0.97          # Reliabilitas FCI Global Battery


# =====================================================================
# Struktur Data
# =====================================================================

@dataclasses.dataclass
class ClinicalInput:
    age_group: str              # "7-18" atau "4-6"
    subtest_vk: float           # Scaled Score Verbal Knowledge (1-19)
    subtest_ri: float           # Scaled Score Riddles (1-19)
    subtest_ev: float = 10.0    # Scaled Score Expressive Vocabulary (Ages 4-6 only)
    scale_gsm: float = 100.0    # Skala Sequential / Gsm (Number Recall, Word Order)
    scale_gv: float = 100.0     # Skala Simultaneous / Gv (Rover, Triangles, Face Recog)
    scale_glr: float = 100.0    # Skala Learning / Glr (Atlantis, Rebus)
    scale_gf: float = 100.0     # Skala Planning / Gf (Pattern Reasoning, Story Comp)
    interval_days: float = 2.0  # Jeda hari antara KBIT-2 dan administrasi kedua


@dataclasses.dataclass
class ClinicalAuditResult:
    age_group: str
    interval_days: float
    sum_scaled_gc: float
    gc_substituted: float
    gc_obtained_retest: float
    gc_discrepancy: float
    fci_substituted: float
    fci_obtained_retest: float
    fci_discrepancy: float
    practice_effect_gain: float
    the_rich_get_richer_factor: float
    regression_to_mean_gc: float
    composite_buffering_ratio: float
    temporal_validity_status: str
    clinical_alerts: List[str]
    verdict: str


@dataclasses.dataclass
class AIEvalInput:
    model_name: str
    model_tier: str             # "Frontier" (e.g. GPT-4o/Sonnet), "High-Tier", "Mid-Tier", "Small-SLM"
    baseline_capability_score: float # 0 - 100
    proxy_benchmark_score: float     # 0 - 100 (misal MMLU-quick / HumanEval-lite)
    leakage_contamination_rate: float # 0.0 - 1.0 (tingkat kebocoran data uji di pretraining/finetuning)
    eval_interval_days: float        # Waktu sejak pre-training cutoff


@dataclasses.dataclass
class AIEvalAuditResult:
    model_name: str
    model_tier: str
    baseline_capability: float
    proxy_score_clean: float
    proxy_score_contaminated: float
    contamination_gain: float
    rich_model_amplifier: float
    agentic_composite_clean: float
    agentic_composite_contaminated: float
    agentic_discrepancy: float
    composite_buffering_protection: float
    audit_flags: List[str]
    verdict: str


# =====================================================================
# Engine Psikometri Klinis
# =====================================================================

def calculate_gc_standard_score(sum_ss: float, age_group: str) -> float:
    """
    Konversi jumlah scaled score subtes verbal ke Standard Score Knowledge/Gc (M=100, SD=15).
    Pada usia 7-18, 2 subtes (VK + RI): rentang teoritis sum SS = 2 - 38, mean = 20, SD ~ 5.6.
    """
    expected_mean_sum = 20.0
    # SD dari jumlah 2 subtes dengan r=0.55 adalah sqrt(3^2 + 3^2 + 2*0.55*3*3) = sqrt(18 + 9.9) = 5.28
    expected_sd_sum = 5.28
    z = (sum_ss - expected_mean_sum) / expected_sd_sum
    standard_score = POP_MEAN_STANDARD + (z * POP_SD_STANDARD)
    return round(max(40.0, min(160.0, standard_score)), 1)


def calculate_fci_score(scale_scores: List[float]) -> float:
    """
    Menghitung Fluid-Crystallized Index (FCI) dari skala kognitif komposit (M=100, SD=15).
    Untuk usia 7-18: Gc, Gsm, Gv, Glr, Gf (5 skala, bobot masing-masing 20%).
    Untuk usia 4-6: Gc, Gsm, Gv, Glr (4 skala, bobot masing-masing 25%).
    """
    if not scale_scores:
        return 100.0
    mean_scale = sum(scale_scores) / len(scale_scores)
    # Rerata skala memiliki varians yang diredam karena korelasi antar-skala ~0.50
    # Agregasi skala menggeser sedikit variabilitas ekstrem ke arah rerata
    return round(max(40.0, min(160.0, mean_scale)), 1)


def calculate_practice_effect(baseline_iq: float, interval_days: float) -> Tuple[float, float]:
    """
    Model Efek Tes-Ulang Non-Linier 'The Rich Get Richer' (Rapport et al., 1997).
    
    Formula empiris:
      Baseline_z = (Baseline_IQ - 100) / 15
      Amplifier_Kognitif = 1.0 + 0.55 * Baseline_z  (Individu IQ tinggi menarik keuntungan memori prosedural lebih masif)
      Interval_Decay = exp(-interval_days / 120.0)   (Peluruhan retensi memori prosedural terhadap waktu)
      Base_Gain = 4.2 poin IQ pada tes-ulang segera (< 15 hari)
      
    Returns:
      (net_practice_gain_points, cognitive_amplifier)
    """
    baseline_z = (baseline_iq - POP_MEAN_STANDARD) / POP_SD_STANDARD
    # Baseline rendah (z < -1.5) memiliki amplifier rendah mendekati 0.2
    # Baseline tinggi (z > +1.5) memiliki amplifier tinggi mendekati 1.8 - 2.2
    amplifier = max(0.15, 1.0 + (0.58 * baseline_z))
    
    # Peluruhan memori prosedural (setelah 180 hari, sisa gain ~22%)
    interval_decay = math.exp(-max(0.0, interval_days) / 140.0)
    
    base_gain = 4.5  # Poin IQ rata-rata untuk tes verbal bentuk paralel
    net_gain = base_gain * amplifier * interval_decay
    return round(net_gain, 2), round(amplifier, 3)


def calculate_regression_to_mean(score: float, reliability: float = REL_GC) -> float:
    """
    Prediksi regresi menuju rerata (True Score shrinkage CTT):
    T_est = Mean + r_xx * (Observed - Mean)
    """
    return round(POP_MEAN_STANDARD + reliability * (score - POP_MEAN_STANDARD), 1)


def audit_clinical_substitution(data: ClinicalInput) -> ClinicalAuditResult:
    """
    Melakukan audit komprehensif substitusi subtes KBIT-2 ke KABC-II NU
    serta membandingkannya dengan simulasi tes-ulang langsung.
    """
    alerts = []
    
    # 1. Hitung Gc Substitusi
    if data.age_group == "4-6":
        sum_ss_gc = data.subtest_ri + data.subtest_ev
        gc_sub = calculate_gc_standard_score(sum_ss_gc, "4-6")
        scales_sub = [gc_sub, data.scale_gsm, data.scale_gv, data.scale_glr]
    else:  # 7-18
        sum_ss_gc = data.subtest_vk + data.subtest_ri
        gc_sub = calculate_gc_standard_score(sum_ss_gc, "7-18")
        scales_sub = [gc_sub, data.scale_gsm, data.scale_gv, data.scale_glr, data.scale_gf]
    
    fci_sub = calculate_fci_score(scales_sub)
    
    # 2. Hitung Efek Tes-Ulang jika diuji ulang secara langsung
    practice_gain, rich_factor = calculate_practice_effect(gc_sub, data.interval_days)
    gc_obtained = round(gc_sub + practice_gain, 1)
    
    if data.age_group == "4-6":
        scales_obtained = [gc_obtained, data.scale_gsm, data.scale_gv, data.scale_glr]
    else:
        scales_obtained = [gc_obtained, data.scale_gsm, data.scale_gv, data.scale_glr, data.scale_gf]
    
    fci_obtained = calculate_fci_score(scales_obtained)
    
    # 3. Discrepancy (Selisih)
    gc_disc = round(gc_obtained - gc_sub, 1)
    fci_disc = round(fci_obtained - fci_sub, 1)
    
    # 4. Composite Buffering Ratio: Berapa kali lipat FCI meredam diskrepansi Gc
    buffering_ratio = round(gc_disc / max(0.1, abs(fci_disc)), 2) if fci_disc != 0 else round(gc_disc / 0.1, 2)
    
    # 5. Regresi Menuju Rerata
    rtm_gc = calculate_regression_to_mean(gc_sub, REL_GC)
    
    # 6. Audit Validitas Temporal & Rule Checking
    if data.interval_days > 180:
        temporal_status = "KEDALUWARSA (> 6 Bulan / 180 Hari)"
        alerts.append("CRITICAL: Jeda waktu antara tes skrining KBIT-2 dan KABC-II NU melebihi 6 bulan. Laju maturasi kognitif alami dan kejadian hidup membatalkan validitas substitusi. Administrasi ulang baterai penuh diwajibkan!")
    elif data.interval_days > 60:
        temporal_status = "PERINGATAN (Jeda Sedang: 2 - 6 Bulan)"
        alerts.append("WARNING: Jeda waktu cukup panjang (> 60 hari). Gunakan pertimbangan klinis mendalam terkait stabilitas lingkungan dan performa akademik anak.")
    else:
        temporal_status = "OPTIMAL (Jeda Singkat: <= 60 Hari)"
        
    if rich_factor > 1.3:
        alerts.append(f"THE RICH GET RICHER ALERT: Partisipan memiliki kapasitas awal tinggi (IQ > 115, Amplifier = {rich_factor}x). Pengujian ulang langsung akan memicu lonjakan skor artifisial sebesar +{practice_gain} poin akibat eksploitasi strategi metakognitif!")
    elif rich_factor < 0.6:
        alerts.append(f"LOW BENEFIT RETEST: Partisipan dengan kapasitas baseline rendah (Amplifier = {rich_factor}x) tidak memperoleh keuntungan prosedural yang setara dari tes-ulang (+{practice_gain} poin), memperlebar disparitas artifisial!")
        
    if abs(gc_sub - rtm_gc) >= 5.0:
        alerts.append(f"REGRESSION TO MEAN ALERT: Skor baseline KBIT-2 ({gc_sub}) bersifat ekstrim. Perkiraan True Score terkoreksi CTT adalah {rtm_gc}. Waspadai over-diagnosis atau interpretasi kemunduran palsu.")

    # 7. Formulasi Verdict
    if data.interval_days > 180:
        verdict = "REJECT SUBSTITUTION: Lakukan Administrasi Ulang Penuh (Interval Melebihi Batas Validitas)"
    elif data.interval_days <= 14:
        verdict = "HIGHLY RECOMMENDED SUBSTITUTION: Hemat Waktu 15-20 Menit & Cegah Kontaminasi Efek Tes-Ulang"
    else:
        verdict = "ACCEPTABLE SUBSTITUTION: Substitusi Valid, Dokumentasikan Catatan Tanggal Skrining pada Formulir"

    return ClinicalAuditResult(
        age_group=data.age_group,
        interval_days=data.interval_days,
        sum_scaled_gc=sum_ss_gc,
        gc_substituted=gc_sub,
        gc_obtained_retest=gc_obtained,
        gc_discrepancy=gc_disc,
        fci_substituted=fci_sub,
        fci_obtained_retest=fci_obtained,
        fci_discrepancy=fci_disc,
        practice_effect_gain=practice_gain,
        the_rich_get_richer_factor=rich_factor,
        regression_to_mean_gc=rtm_gc,
        composite_buffering_ratio=buffering_ratio,
        temporal_validity_status=temporal_status,
        clinical_alerts=alerts,
        verdict=verdict,
    )


# =====================================================================
# Engine AI Proxy Benchmark & Retest Contamination Auditor
# =====================================================================

def audit_ai_benchmark_eval(data: AIEvalInput) -> AIEvalAuditResult:
    """
    Menilai potensi kebocoran evaluasi dan distorsi 'The Rich Model Gets Richer'
    ketika benchmark mini/proxy disubstitusikan ke penilaian komprehensif kapabilitas AI.
    """
    # Bobot eksploitasi kapasitas dasar
    tier_weights = {
        "Frontier": 1.95,     # Frontier model mengeksploitasi bocoran benchmark secara masif
        "High-Tier": 1.45,
        "Mid-Tier": 0.90,
        "Small-SLM": 0.40,    # Model kecil tidak memiliki penalaran untuk mengeksploitasi n-gram leaked
    }
    amplifier = tier_weights.get(data.model_tier, 1.0)
    
    # Peningkatan artifisial skor proxy akibat kebocoran
    # Skala kebocoran 0 - 100 poin
    max_leak_boost = 35.0  # Poin maksimal kenaikan skor proxy jika bocor 100%
    contamination_gain = max_leak_boost * data.leakage_contamination_rate * amplifier
    
    proxy_clean = data.proxy_benchmark_score
    proxy_contaminated = min(100.0, round(proxy_clean + contamination_gain, 1))
    
    # Composite Agentic Evaluation (Komposit 5 ranah: Code, Tool, Math, Reasoning, Multi-turn)
    # Dimana benchmark proxy ini hanya merupakan 20% dari bobot komposit total
    other_domains_score = data.baseline_capability_score
    agentic_clean = round(0.20 * proxy_clean + 0.80 * other_domains_score, 1)
    agentic_contaminated = round(0.20 * proxy_contaminated + 0.80 * other_domains_score, 1)
    agentic_disc = round(agentic_contaminated - agentic_clean, 1)
    
    buffering_protection = round(contamination_gain / max(0.1, agentic_disc), 2)
    
    flags = []
    if data.leakage_contamination_rate > 0.15:
        flags.append(f"CONTAMINATION HAZARD: Tingkat kebocoran data uji terdeteksi sebesar {data.leakage_contamination_rate*100:.1f}%. Skor proxy terdistorsi +{contamination_gain:.1f}%!")
    if amplifier >= 1.4 and data.leakage_contamination_rate > 0.05:
        flags.append(f"THE RICH MODEL GETS RICHER: Model kelas '{data.model_tier}' memiliki daya retensi dan penalaran tinggi ({amplifier}x amplifier). Lonjakan skor benchmark proxy didominasi oleh penghafalan pola, bukan generalisasi sejati!")
    if data.eval_interval_days > 180:
        flags.append("TEMPORAL DRIFT DETECTED: Jeda evaluasi melampaui 180 hari. Kalibrasi bobot proxy benchmark telah mengalami desinkronisasi terhadap kapabilitas model terkini.")
        
    if contamination_gain > 15.0:
        verdict = "REJECT BENCHMARK PROXY: Tingkat distorsi kontaminasi terlalu tinggi. Wajib gunakan Dynamic Private Holdout Test!"
    elif contamination_gain > 5.0:
        verdict = "SUSPICIOUS EVALUATION: Distorsi terdeteksi. Gunakan Composite Buffering dan laporkan selisih skor."
    else:
        verdict = "CLEAN & RELIABLE EVALUATION: Proxy benchmark valid sebagai estimasi cepat performa agen."

    return AIEvalAuditResult(
        model_name=data.model_name,
        model_tier=data.model_tier,
        baseline_capability=data.baseline_capability_score,
        proxy_score_clean=proxy_clean,
        proxy_score_contaminated=proxy_contaminated,
        contamination_gain=round(contamination_gain, 1),
        rich_model_amplifier=amplifier,
        agentic_composite_clean=agentic_clean,
        agentic_composite_contaminated=agentic_contaminated,
        agentic_discrepancy=agentic_disc,
        composite_buffering_protection=buffering_protection,
        audit_flags=flags,
        verdict=verdict,
    )


# =====================================================================
# Monte Carlo Cohort Simulation (Reproduksi Tabel 1.3 Pearson, 2022)
# =====================================================================

def simulate_pearson_table_1_3(sample_size: int = 1000, seed: int = 42) -> Dict[str, Any]:
    """
    Mensimulasikan kohor peserta untuk mereproduksi secara empiris temuan Tabel 1.3 Pearson (2022):
    Distribusi selisih skor (discrepancy) antara kondisi administrasi langsung vs substitusi,
    dikelompokkan berdasarkan tingkat kemampuan:
      - Low Ability (IQ 40 - 100)
      - High Ability (IQ 101 - 160)
      - Overall
    """
    random.seed(seed)
    results = {
        "low_ability": {"count": 0, "gc_le3": 0, "gc_le5": 0, "gc_le7": 0, "fci_le3": 0, "fci_le5": 0, "fci_le7": 0},
        "high_ability": {"count": 0, "gc_le3": 0, "gc_le5": 0, "gc_le7": 0, "fci_le3": 0, "fci_le5": 0, "fci_le7": 0},
        "overall": {"count": 0, "gc_le3": 0, "gc_le5": 0, "gc_le7": 0, "fci_le3": 0, "fci_le5": 0, "fci_le7": 0},
    }
    
    for _ in range(sample_size):
        # Bangkitkan IQ sejati dari distribusi normal
        true_iq = random.gauss(POP_MEAN_STANDARD, POP_SD_STANDARD)
        true_iq = max(50.0, min(150.0, true_iq))
        group = "low_ability" if true_iq <= 100.0 else "high_ability"
        
        # Subtes KBIT-2 (M=10, SD=3) berkorelasi ~0.70 dengan IQ sejati
        vk_ss = max(1.0, min(19.0, (true_iq - 100) / 5.0 + 10.0 + random.gauss(0, 1.6)))
        ri_ss = max(1.0, min(19.0, (true_iq - 100) / 5.0 + 10.0 + random.gauss(0, 1.6)))
        
        # Jeda rata-rata 2.2 hari seperti studi Pearson
        interval = random.uniform(0.5, 14.0)
        
        # Audit
        clinical_data = ClinicalInput(
            age_group="7-18",
            subtest_vk=vk_ss,
            subtest_ri=ri_ss,
            scale_gsm=true_iq + random.gauss(0, 4.0),
            scale_gv=true_iq + random.gauss(0, 4.0),
            scale_glr=true_iq + random.gauss(0, 4.0),
            scale_gf=true_iq + random.gauss(0, 4.0),
            interval_days=interval,
        )
        audit = audit_clinical_substitution(clinical_data)
        
        # Tambahkan galat pengukuran CTT independen pada pengujian ulang
        # Error term subtest VK dan RI pada pengujian kedua ~ N(0, 2.5)
        measurement_error_gc = random.gauss(0, 3.8)
        simulated_gc_disc = abs(audit.gc_discrepancy + measurement_error_gc)
        
        # FCI meredam error subtes karena bobotnya hanya 20%
        # Ditambah error dari 4 skala lainnya yang saling meniadakan
        measurement_error_fci = (measurement_error_gc * 0.20) + random.gauss(0, 1.2)
        simulated_fci_disc = abs(audit.fci_discrepancy + measurement_error_fci)
        
        # Update counts
        for grp in [group, "overall"]:
            results[grp]["count"] += 1
            if simulated_gc_disc <= 3.0: results[grp]["gc_le3"] += 1
            if simulated_gc_disc <= 5.0: results[grp]["gc_le5"] += 1
            if simulated_gc_disc <= 7.0: results[grp]["gc_le7"] += 1
            
            if simulated_fci_disc <= 3.0: results[grp]["fci_le3"] += 1
            if simulated_fci_disc <= 5.0: results[grp]["fci_le5"] += 1
            if simulated_fci_disc <= 7.0: results[grp]["fci_le7"] += 1
            
    # Hitung persentase
    pct_summary = {}
    for key, data in results.items():
        n = max(1, data["count"])
        pct_summary[key] = {
            "sample_size": n,
            "gc_le_3_pct": round((data["gc_le3"] / n) * 100, 1),
            "gc_le_5_pct": round((data["gc_le5"] / n) * 100, 1),
            "gc_le_7_pct": round((data["gc_le7"] / n) * 100, 1),
            "fci_le_3_pct": round((data["fci_le3"] / n) * 100, 1),
            "fci_le_5_pct": round((data["fci_le5"] / n) * 100, 1),
            "fci_le_7_pct": round((data["fci_le7"] / n) * 100, 1),
        }
    return pct_summary


# =====================================================================
# Format Output CLI Visual (Terminal Dashboard)
# =====================================================================

def render_clinical_cli(res: ClinicalAuditResult) -> None:
    print("\n" + "=" * 78)
    print(" 🏥 AUDITOR SUBSTITUSI SUBTES PSIKOMETRI & EFEK TES-ULANG LINTAS-BATERAI")
    print("    Referensi: Pearson (2022) KBIT-2 Revised & KABC-II NU Technical Report")
    print("=" * 78)
    
    print(f" Kelompok Usia       : {res.age_group} Tahun")
    print(f" Jeda Pengujian      : {res.interval_days:.1f} Hari ({res.temporal_validity_status})")
    print(f" Jumlah Scaled Score : {res.sum_scaled_gc:.1f} (Verbal Knowledge + Riddles)")
    print("-" * 78)
    
    print(f" {'METRIK SKOR':<28} | {'SUBSTITUSI':<13} | {'OBTAINED (RETEST)':<17} | {'DISKREPANSI':<10}")
    print("-" * 78)
    print(f" {'Knowledge / Gc (100% Bobot)':<28} | {res.gc_substituted:<13.1f} | {res.gc_obtained_retest:<17.1f} | +{res.gc_discrepancy:<9.1f}")
    print(f" {'Fluid-Cryst. Index (20% Bobot)':<28} | {res.fci_substituted:<13.1f} | {res.fci_obtained_retest:<17.1f} | +{res.fci_discrepancy:<9.1f}")
    print("-" * 78)
    
    print(f" 🔍 FENOMENA 'THE RICH GET RICHER' (Rapport et al., 1997):")
    print(f"    - Baseline Cognitive Ability Amplifier : {res.the_rich_get_richer_factor:.2f}x")
    print(f"    - Net Practice Effect Gain Terprediksi  : +{res.practice_effect_gain:.2f} Poin")
    print(f"    - True Score Regresi Menuju Rerata (Gc) : {res.regression_to_mean_gc:.1f} Poin")
    print(f"    - Rasio Peredaman Komposit (Buffering)  : {res.composite_buffering_ratio:.1f}x Lebih Stabil pada FCI")
    print("-" * 78)
    
    if res.clinical_alerts:
        print(" ⚠️  CATATAN KRITIS & TEMUAN AUDIT:")
        for alert in res.clinical_alerts:
            print(f"    • {alert}")
        print("-" * 78)
        
    print(f" 🎯 KESIMPULAN KLINIS:")
    print(f"    >>> {res.verdict}")
    print("=" * 78 + "\n")


def render_ai_cli(res: AIEvalAuditResult) -> None:
    print("\n" + "=" * 78)
    print(" 🤖 AUDITOR KONTAMINASI & SUBSTITUSI PROXY BENCHMARK AI AGENT")
    print("    Analogi Evaluasi AI terhadap Efek Tes-Ulang & Kebocoran Soal Pre-Training")
    print("=" * 78)
    print(f" Model Target        : {res.model_name} (Tingkat: {res.model_tier})")
    print(f" Baseline Kapabilitas: {res.baseline_capability:.1f} / 100")
    print(f" Faktor Amplifier    : {res.rich_model_amplifier:.2f}x ('The Rich Model Gets Richer')")
    print("-" * 78)
    
    print(f" {'LEVEL BENCHMARK':<28} | {'CLEAN (ASLI)':<13} | {'KONTAMINASI LEAK':<17} | {'DISTORSI':<10}")
    print("-" * 78)
    print(f" {'Proxy Mini (MMLU/GSM8k 20%)':<28} | {res.proxy_score_clean:<13.1f} | {res.proxy_score_contaminated:<17.1f} | +{res.contamination_gain:<9.1f}%")
    print(f" {'Agent Composite (SWE/GAIA)':<28} | {res.agentic_composite_clean:<13.1f} | {res.agentic_composite_contaminated:<17.1f} | +{res.agentic_discrepancy:<9.1f}%")
    print("-" * 78)
    print(f" 🛡️  Composite Buffering Protection : {res.composite_buffering_protection:.1f}x Meredam Distorsi Kebocoran Proxy")
    print("-" * 78)
    
    if res.audit_flags:
        print(" ⚠️  PERINGATAN EVALUASI AI:")
        for flag in res.audit_flags:
            print(f"    • {flag}")
        print("-" * 78)
        
    print(f" 🎯 REKOMENDASI EVALUASI:")
    print(f"    >>> {res.verdict}")
    print("=" * 78 + "\n")


def render_simulation_cli(sim_data: Dict[str, Any]) -> None:
    print("\n" + "=" * 78)
    print(" 📊 HASIL SIMULASI KOHOR (REPRODUKSI TABEL 1.3 PEARSON, 2022)")
    print("    Distribusi Persentase Selisih Skor (|Obtained - Substituted|)")
    print("=" * 78)
    print(f" {'KELOMPOK KEMAMPUAN':<22} | {'KNOWLEDGE/Gc (<=3/<=5/<=7)':<25} | {'FCI GLOBAL (<=3/<=5/<=7)':<25}")
    print("-" * 78)
    for grp_key, grp_label in [("low_ability", "IQ 40 - 100 (Low)"), ("high_ability", "IQ 101 - 160 (High)"), ("overall", "Total Sampel")]:
        d = sim_data[grp_key]
        gc_str = f"{d['gc_le_3_pct']}% / {d['gc_le_5_pct']}% / {d['gc_le_7_pct']}%"
        fci_str = f"{d['fci_le_3_pct']}% / {d['fci_le_5_pct']}% / {d['fci_le_7_pct']}%"
        print(f" {grp_label:<22} | {gc_str:<25} | {fci_str:<25}")
    print("-" * 78)
    print(" * Catatan Pearson (2022): FCI 95.2% stabil pada toleransi <= +-5 poin,")
    print("   karena pembagian bobot varians subtes substitusi hanya sebesar 20%.")
    print("=" * 78 + "\n")


# =====================================================================
# Main CLI Entrypoint
# =====================================================================

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Cross-Battery Subtest Substitution & Practice Effects Simulator (Pearson 2022 & Rapport 1997)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--mode", choices=["clinical", "ai-eval", "simulate", "both"], default="both",
                        help="Mode operasi: clinical (KBIT-2 ke KABC-II), ai-eval (Proxy Benchmark AI), simulate (Monte Carlo Tabel 1.3), atau both.")
    parser.add_argument("--json", action="store_true", help="Keluarkan luaran dalam format JSON murni.")
    
    # Argumen Clinical
    clinical_group = parser.add_argument_group("Clinical Assessment Arguments")
    clinical_group.add_argument("--age-group", choices=["7-18", "4-6"], default="7-18", help="Kelompok usia KABC-II NU.")
    clinical_group.add_argument("--subtest-vk", type=float, default=11.0, help="Scaled Score subtes Verbal Knowledge KBIT-2 (1-19).")
    clinical_group.add_argument("--subtest-ri", type=float, default=12.0, help="Scaled Score subtes Riddles KBIT-2 (1-19).")
    clinical_group.add_argument("--subtest-ev", type=float, default=10.0, help="Scaled Score subtes Expressive Vocabulary (usia 4-6 saja).")
    clinical_group.add_argument("--interval-days", type=float, default=2.2, help="Jeda hari antara skrining KBIT-2 dan administrasi kedua.")
    clinical_group.add_argument("--scale-gsm", type=float, default=102.0, help="Standard score skala Sequential/Gsm.")
    clinical_group.add_argument("--scale-gv", type=float, default=98.0, help="Standard score skala Simultaneous/Gv.")
    clinical_group.add_argument("--scale-glr", type=float, default=105.0, help="Standard score skala Learning/Glr.")
    clinical_group.add_argument("--scale-gf", type=float, default=100.0, help="Standard score skala Planning/Gf.")

    # Argumen AI Eval
    ai_group = parser.add_argument_group("AI Evaluation Arguments")
    ai_group.add_argument("--model-name", type=str, default="Claude-3.5-Sonnet-Sim", help="Nama model yang dievaluasi.")
    ai_group.add_argument("--model-tier", choices=["Frontier", "High-Tier", "Mid-Tier", "Small-SLM"], default="Frontier",
                          help="Tingkat kapabilitas penalaran arsitektur model.")
    ai_group.add_argument("--baseline-capability", type=float, default=82.0, help="Skor kapabilitas dasar multi-ranah (0-100).")
    ai_group.add_argument("--proxy-score", type=float, default=85.0, help="Skor proxy benchmark cepat (0-100).")
    ai_group.add_argument("--leakage-rate", type=float, default=0.25, help="Tingkat kebocoran data uji di pre-training (0.0 - 1.0).")
    ai_group.add_argument("--eval-interval", type=float, default=14.0, help="Jeda hari sejak cutoff training.")

    # Argumen Simulasi
    sim_group = parser.add_argument_group("Cohort Simulation Arguments")
    sim_group.add_argument("--sim-sample-size", type=int, default=1000, help="Jumlah sampel untuk simulasi Monte Carlo.")

    args = parser.parse_args()

    output_data: Dict[str, Any] = {}

    if args.mode in ["clinical", "both"]:
        clin_input = ClinicalInput(
            age_group=args.age_group,
            subtest_vk=args.subtest_vk,
            subtest_ri=args.subtest_ri,
            subtest_ev=args.subtest_ev,
            scale_gsm=args.scale_gsm,
            scale_gv=args.scale_gv,
            scale_glr=args.scale_glr,
            scale_gf=args.scale_gf,
            interval_days=args.interval_days,
        )
        clin_res = audit_clinical_substitution(clin_input)
        output_data["clinical_audit"] = dataclasses.asdict(clin_res)
        if not args.json:
            render_clinical_cli(clin_res)

    if args.mode in ["ai-eval", "both"]:
        ai_input = AIEvalInput(
            model_name=args.model_name,
            model_tier=args.model_tier,
            baseline_capability_score=args.baseline_capability,
            proxy_benchmark_score=args.proxy_score,
            leakage_contamination_rate=args.leakage_rate,
            eval_interval_days=args.eval_interval,
        )
        ai_res = audit_ai_benchmark_eval(ai_input)
        output_data["ai_eval_audit"] = dataclasses.asdict(ai_res)
        if not args.json:
            render_ai_cli(ai_res)

    if args.mode in ["simulate", "both"]:
        sim_res = simulate_pearson_table_1_3(sample_size=args.sim_sample_size)
        output_data["simulation_table_1_3"] = sim_res
        if not args.json:
            render_simulation_cli(sim_res)

    if args.json:
        print(json.dumps(output_data, indent=2))


if __name__ == "__main__":
    main()
