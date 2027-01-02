#!/usr/bin/env python3
"""
Contemporary Cognitive Assessment 2020s Engine:
Process Overlap Theory (POT), Psychometric Network Analysis,
Intra-Individual Variability (IIV), and Culture-Language Equity (C-LTC).

Berdasarkan:
1. deLeyer-Tiarks, Caemmerer, Bray, & Alan S. Kaufman (2024; J. Intell.):
   "Assessment of Human Intelligence—The State of the Art in the 2020s"
2. Holden & Tanenbaum (2023) / Kovacs & Conway (2016):
   Process Overlap Theory (POT) & Executive Function Bottleneck Modeling
3. McGrew, Kovacs, & van der Maas (2023):
   Psychometric Network Analysis & CHC Mutualism
4. Vaughan & Birney (2023):
   Within-Person Short-Term Intra-Individual Variability (IIV, ISD, MSSD)
5. Ortiz & Cehelyk (2024):
   Culture-Language Test Classifications (C-LTC) & Equity Matrix
6. AI / LLM Evaluation Translation:
   Anti-Single-Score AGI Fallacy & Executive Overhead Decoupling
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import random
import statistics
import sys
from typing import Any, Dict, List, Optional, Tuple


# ============================================================================
# 1. PROCESS OVERLAP THEORY (POT) MODULE
# ============================================================================

@dataclasses.dataclass
class ExecutiveProcessProfile:
    """Profil kapasitas proses eksekutif domain-umum (skor standar, mean=100, sd=15)."""
    working_memory: float       # Gwm / Kapasitas Memori Kerja
    inhibitory_control: float   # Inh / Kontrol Hambatan Distraktor
    cognitive_flexibility: float # Flex / Pengalihan Atensi & Fleksibilitas
    processing_speed: float     # Gs / Kecepatan Pemrosesan


@dataclasses.dataclass
class TaskRequirement:
    """Tuntutan proses eksekutif dan domain spesifik untuk suatu tugas/tes."""
    task_name: str
    gwm_demand: float      # Bobot 0.0 - 1.0
    inh_demand: float      # Bobot 0.0 - 1.0
    flex_demand: float     # Bobot 0.0 - 1.0
    speed_demand: float    # Bobot 0.0 - 1.0
    domain_type: str       # 'Gf' (Fluid), 'Gc' (Crystallized), 'Gv' (Visual), 'Gq' (Quantitative)
    domain_demand: float   # Bobot 0.0 - 1.0


class ProcessOverlapEngine:
    """
    Simulasi Process Overlap Theory (Holden & Tanenbaum, 2023; Kovacs & Conway, 2016).
    Membuktikan bahwa korelasi antar-tes (positive manifold Spearman) muncul karena
    tumpang-tindih proses eksekutif domain-umum, bukan karena satu entitas biologis g.
    """

    @staticmethod
    def calculate_task_performance(
        exec_profile: ExecutiveProcessProfile,
        domain_ability: float,
        task: TaskRequirement,
        noise_sd: float = 0.0
    ) -> Dict[str, Any]:
        """
        Menghitung performa tugas berdasarkan model non-kompensatoris bottleneck POT.
        Jika satu proses eksekutif penting tersaturasi/drop, seluruh performa tugas terseret turun.
        """
        # Konversi skor standar (100, 15) ke z-score
        z_gwm = (exec_profile.working_memory - 100.0) / 15.0
        z_inh = (exec_profile.inhibitory_control - 100.0) / 15.0
        z_flex = (exec_profile.cognitive_flexibility - 100.0) / 15.0
        z_speed = (exec_profile.processing_speed - 100.0) / 15.0
        z_domain = (domain_ability - 100.0) / 15.0

        # Identifikasi bottleneck eksekutif aktif pada tugas ini
        exec_demands = {
            "Working Memory (Gwm)": (z_gwm, task.gwm_demand),
            "Inhibitory Control (Inh)": (z_inh, task.inh_demand),
            "Cognitive Flexibility (Flex)": (z_flex, task.flex_demand),
            "Processing Speed (Gs)": (z_speed, task.speed_demand)
        }

        # Dalam POT, proses eksekutif bekerja secara konjungtif (bottleneck non-kompensatoris)
        # Efisiensi eksekutif dibatasi oleh proses dengan dampak defisit terbesar: deficit * demand
        weighted_drag = []
        for name, (z_val, demand) in exec_demands.items():
            if demand > 0.15:
                # Semakin negatif z_val dan semakin tinggi demand, semakin besar dampak bottleneck
                drag_impact = z_val * demand
                weighted_drag.append((drag_impact, name, z_val, demand))

        # Cari bottleneck terberat (nilai drag_impact terendah / paling negatif)
        weighted_drag.sort(key=lambda x: x[0])
        bottleneck_info = weighted_drag[0] if weighted_drag else (0.0, "None", 0.0, 0.0)

        # Perhitungan performa tugas:
        # Performa = (Domain Specific * w_domain) + (Executive Capacity * w_exec) - Bottleneck Drag Penalty
        exec_composite_z = (
            z_gwm * task.gwm_demand +
            z_inh * task.inh_demand +
            z_flex * task.flex_demand +
            z_speed * task.speed_demand
        ) / max(0.001, (task.gwm_demand + task.inh_demand + task.flex_demand + task.speed_demand))

        # Penalti bottleneck jika proses terlemah mengalami defisit signifikan pada tuntutan tinggi
        bottleneck_penalty = max(0.0, abs(bottleneck_info[0]) * 0.45) if bottleneck_info[0] < -0.35 else 0.0

        final_z = (
            (z_domain * task.domain_demand) * 0.55 +
            (exec_composite_z * (1.0 - task.domain_demand)) * 0.45 -
            bottleneck_penalty
        )
        if noise_sd > 0.0:
            final_z += random.gauss(0.0, noise_sd)

        predicted_standard_score = round(100.0 + final_z * 15.0, 1)

        return {
            "task_name": task.task_name,
            "predicted_score": predicted_standard_score,
            "domain_ability": round(domain_ability, 1),
            "domain_type": task.domain_type,
            "exec_composite_z": round(exec_composite_z, 3),
            "primary_bottleneck": bottleneck_info[1],
            "bottleneck_z": round(bottleneck_info[2], 3),
            "bottleneck_demand": bottleneck_info[3],
            "drag_penalty_applied": round(bottleneck_penalty * 15.0, 1),
            "pot_interpretation": (
                f"Skor {task.task_name} ({predicted_standard_score}) "
                + (f"terhambat oleh bottleneck {bottleneck_info[1]}!" if bottleneck_penalty > 0.2
                   else "mencerminkan penalaran murni tanpa distorsi bottleneck eksekutif.")
            )
        }

    @staticmethod
    def audit_battery_profile(
        exec_profile: ExecutiveProcessProfile,
        domain_abilities: Dict[str, float],
        tasks: List[TaskRequirement]
    ) -> Dict[str, Any]:
        """
        Audit baterai lengkap untuk menguji apakah variasi skor disebabkan oleh faktor g
        atau tumpang-tindih proses eksekutif (POT).
        """
        results = []
        scores = []
        for task in tasks:
            dom_score = domain_abilities.get(task.domain_type, 100.0)
            res = ProcessOverlapEngine.calculate_task_performance(exec_profile, dom_score, task)
            results.append(res)
            scores.append(res["predicted_score"])

        mean_score = statistics.mean(scores)
        sd_score = statistics.stdev(scores) if len(scores) > 1 else 0.0

        # Cari bottleneck dominan di seluruh baterai
        bottleneck_counts: Dict[str, int] = {}
        for r in results:
            b = r["primary_bottleneck"]
            bottleneck_counts[b] = bottleneck_counts.get(b, 0) + 1

        dominant_bottleneck = max(bottleneck_counts.items(), key=lambda x: x[1])[0]

        # Menghitung ilusi g vs POT
        # Jika korelasi positif terjadi karena Gwm/Inh rendah yang menyeret semua tugas:
        is_spurious_g_deficit = (
            min(exec_profile.working_memory, exec_profile.inhibitory_control) < 85.0 and
            max(domain_abilities.values()) >= 105.0
        )

        return {
            "battery_mean_score": round(mean_score, 1),
            "battery_sd": round(sd_score, 1),
            "dominant_bottleneck": dominant_bottleneck,
            "is_spurious_g_deficit": is_spurious_g_deficit,
            "pot_diagnosis": (
                "TEMUAN POT: Individu mengalami disosiasi proses eksekutif. "
                "Skor IQ komposit rendah adalah ilusi metodologis akibat saturasi bottleneck "
                f"{dominant_bottleneck}, bukan penurunan inteligensi umum (g)!"
                if is_spurious_g_deficit else
                "TEMUAN POT: Profil performa seimbang tanpa artefak bottleneck eksekutif yang dominan."
            ),
            "task_breakdown": results
        }


# ============================================================================
# 2. PSYCHOMETRIC NETWORK ANALYSIS & MUTUALISM MODULE
# ============================================================================

@dataclasses.dataclass
class NetworkNode:
    name: str
    dimension: str # 'Executive', 'Fluid', 'Crystallized', 'Visual', 'Speed'
    activation: float # 0.0 - 100.0
    capacity: float   # 100.0 max capacity


class PsychometricNetworkEngine:
    """
    Analisis Jaringan Psikometrik & Model Mutualisme CHC (McGrew et al., 2023; van der Maas et al.).
    Inteligensi dimodelkan sebagai jaringan interkoneksi dinamis, bukan piramida hierarkis Spearman.
    """

    DEFAULT_NODES = [
        NetworkNode("Gwm", "Executive", 50.0, 100.0),      # Working Memory
        NetworkNode("Inh", "Executive", 50.0, 100.0),      # Inhibitory Control
        NetworkNode("Flex", "Executive", 50.0, 100.0),     # Cognitive Flexibility
        NetworkNode("Gf", "Fluid", 50.0, 100.0),           # Fluid Reasoning
        NetworkNode("Gc", "Crystallized", 50.0, 100.0),    # Acquired Knowledge
        NetworkNode("Gs", "Speed", 50.0, 100.0),           # Processing Speed
        NetworkNode("Gv", "Visual", 50.0, 100.0),          # Visual Processing
    ]

    # Matriks bobot mutualistik awal antar-node (coupling strengths)
    DEFAULT_WEIGHTS = {
        ("Gwm", "Gf"): 0.35,   # Memori kerja memfasilitasi penalaran fluida
        ("Inh", "Gf"): 0.25,   # Hambatan distractor menjaga fokus induksi
        ("Flex", "Gf"): 0.30,  # Fleksibilitas mempermudah pergantian strategi
        ("Gc", "Gf"): 0.20,    # Skema pengetahuan membantu analogi baru
        ("Gf", "Gc"): 0.40,    # Penalaran fluida mempercepat akuisisi pengetahuan baru
        ("Gwm", "Gc"): 0.30,   # Memori kerja menampung input sebelum konsolidasi memori
        ("Gs", "Gwm"): 0.25,   # Kecepatan memproses mencegah decay memori kerja
        ("Gv", "Gf"): 0.30,    # Representasi visual mempermudah manipulasi matriks
        ("Inh", "Gwm"): 0.20,  # Inhibisi melindungi memori kerja dari interferensi
        ("Flex", "Inh"): 0.15, # Sinergi kontrol eksekutif
    }

    def __init__(self, nodes: Optional[List[NetworkNode]] = None, weights: Optional[Dict[Tuple[str, str], float]] = None):
        self.nodes = {n.name: dataclasses.replace(n) for n in (nodes or self.DEFAULT_NODES)}
        self.weights = dict(weights or self.DEFAULT_WEIGHTS)

    def compute_centrality(self) -> Dict[str, Dict[str, float]]:
        """
        Menghitung derajat keterhubungan (Degree Centrality / Strength) dan Bridge Centrality.
        """
        in_strength: Dict[str, float] = {k: 0.0 for k in self.nodes}
        out_strength: Dict[str, float] = {k: 0.0 for k in self.nodes}

        for (u, v), w in self.weights.items():
            if u in out_strength and v in in_strength:
                out_strength[u] += w
                in_strength[v] += w

        metrics = {}
        for k in self.nodes:
            tot_strength = in_strength[k] + out_strength[k]
            metrics[k] = {
                "in_strength": round(in_strength[k], 3),
                "out_strength": round(out_strength[k], 3),
                "total_strength": round(tot_strength, 3),
                "bridge_importance": round(out_strength[k] * 1.5 + in_strength[k], 3)
            }
        return metrics

    def simulate_dynamics(self, steps: int = 10, decay_rate: float = 0.05) -> List[Dict[str, float]]:
        """
        Simulasi persamaan mutualistik van der Maas:
        dx_i/dt = sum_{j != i} (w_ji * x_j * (1 - x_i / K_i)) - decay * x_i
        """
        history = []
        current = {k: n.activation for k, n in self.nodes.items()}
        history.append({k: round(v, 2) for k, v in current.items()})

        for _ in range(steps):
            next_state = {}
            for i_name, i_val in current.items():
                cap = self.nodes[i_name].capacity
                growth = 0.0
                for (src, tgt), w in self.weights.items():
                    if tgt == i_name and src in current:
                        # Pengaruh mutualistik dari node j terhadap node i
                        j_val = current[src]
                        growth += w * (j_val / 100.0) * (1.0 - i_val / cap) * 10.0

                decay = decay_rate * i_val
                new_val = max(0.0, min(cap, i_val + growth - decay))
                next_state[i_name] = new_val

            current = next_state
            history.append({k: round(v, 2) for k, v in current.items()})

        return history

    def simulate_intervention(self, target_node: str, boost: float = 30.0, steps: int = 10) -> Dict[str, Any]:
        """
        Menguji dampak intervensi pada node tertentu terhadap seluruh sistem jaringan kognitif.
        """
        base_engine = PsychometricNetworkEngine(
            nodes=list(self.nodes.values()),
            weights=self.weights
        )
        base_hist = base_engine.simulate_dynamics(steps=steps)

        boosted_nodes = [dataclasses.replace(n) for n in self.nodes.values()]
        for n in boosted_nodes:
            if n.name == target_node:
                n.activation = min(n.capacity, n.activation + boost)

        boosted_engine = PsychometricNetworkEngine(nodes=boosted_nodes, weights=self.weights)
        boosted_hist = boosted_engine.simulate_dynamics(steps=steps)

        base_final = base_hist[-1]
        boosted_final = boosted_hist[-1]

        network_gain = {k: round(boosted_final[k] - base_final[k], 2) for k in base_final}
        total_system_gain = round(sum(network_gain.values()), 2)

        return {
            "target_node": target_node,
            "boost_amount": boost,
            "total_system_gain": total_system_gain,
            "spillover_effects": network_gain,
            "highest_beneficiary": max([k for k in network_gain if k != target_node], key=lambda x: network_gain[x])
        }


# ============================================================================
# 3. SHORT-TERM INTRA-INDIVIDUAL VARIABILITY (IIV) MODULE
# ============================================================================

class IntraIndividualVariabilityAuditor:
    """
    Audit Variabilitas Intra-Individu Jangka Pendek (Vaughan & Birney, 2023).
    Membuktikan bahwa inteligensi bukan skor skalar statis, melainkan dispersi dinamis (ISD, MSSD).
    """

    @staticmethod
    def audit_time_series(trials: List[float]) -> Dict[str, Any]:
        if len(trials) < 3:
            raise ValueError("Audit IIV memerlukan minimal 3 observasi/trial berturut-turut.")

        n = len(trials)
        mean_val = statistics.mean(trials)
        isd = statistics.stdev(trials)
        icv = (isd / mean_val) if mean_val > 0 else 0.0

        # Mean Squared Successive Difference (MSSD)
        # MSSD mengukur fluktuasi cepat antar-trial berurutan (indeks ketidakstabilan atensi)
        successive_diffs = [(trials[i+1] - trials[i]) ** 2 for i in range(n - 1)]
        mssd = sum(successive_diffs) / (n - 1)
        root_mssd = math.sqrt(mssd)

        # Rasio MSSD / (ISD^2):
        # Mendeteksi apakah variabilitas berasal dari tren linear lambat / kelelahan (< 2.0)
        # atau berasal dari osilasi fluktuatif acak / perhatian putus-nyambung (~ 2.0)
        variance = isd ** 2
        autocorr_ratio = (mssd / (2.0 * variance)) if variance > 0 else 1.0

        # Trend analysis (Simple linear regression slope)
        x = list(range(n))
        x_mean = statistics.mean(x)
        slope = sum((x[i] - x_mean) * (trials[i] - mean_val) for i in range(n)) / sum((x[i] - x_mean) ** 2 for i in range(n))

        # Klasifikasi Pola Fluktuasi Kognitif
        if isd < 4.0:
            pattern = "STABLE_EXEMPLAR"
            desc = "Kinerja kognitif sangat konsisten dan stabil across trials."
        elif slope < -1.2:
            pattern = "COGNITIVE_FATIGUE"
            desc = "Kinerja menurun tajam seiring waktu (efek kelelahan kognitif / mental drain)."
        elif slope > 1.2:
            pattern = "WARMUP_LEARNER"
            desc = "Kinerja meningkat progresif (efek adaptasi strategi dan pemanasan)."
        elif autocorr_ratio >= 0.8:
            pattern = "ATTENTIONAL_LAPSING"
            desc = "Fluktuasi tinggi antar-trial berurutan (indikasi lapsing atensi sesaat / ADHD-like pattern)."
        else:
            pattern = "MODERATE_DISPERSION"
            desc = "Variabilitas dalam rentang batas wajar variasi manusia."

        return {
            "total_trials": n,
            "intra_mean": round(mean_val, 2),
            "intra_sd_isd": round(isd, 2),
            "individual_cv_icv": round(icv, 3),
            "mssd": round(mssd, 2),
            "rmssd": round(root_mssd, 2),
            "autocorr_ratio": round(autocorr_ratio, 3),
            "linear_slope": round(slope, 3),
            "pattern_classification": pattern,
            "clinical_interpretation": desc
        }


# ============================================================================
# 4. CULTURE-LANGUAGE TEST CLASSIFICATIONS (C-LTC) MODULE
# ============================================================================

@dataclasses.dataclass
class CLTCSubtest:
    name: str
    cultural_loading: str  # 'Low', 'Medium', 'High'
    linguistic_demand: str # 'Low', 'Medium', 'High'
    observed_score: float  # Skor Standar (Mean=100, SD=15)


class CulturalLinguisticEquityAuditor:
    """
    Matriks Keadilan Kultural & Linguistik C-LTC (Ortiz & Cehelyk, 2024).
    Memisahkan tuntutan bahasa & akulturasi dari kapasitas penalaran hakiki subjek.
    """

    LOAD_WEIGHTS = {"Low": 0.0, "Medium": 0.5, "High": 1.0}

    @classmethod
    def audit_profile(
        cls,
        subtests: List[CLTCSubtest],
        is_culturally_linguistically_diverse: bool = True
    ) -> Dict[str, Any]:
        """
        Menganalisis apakah penurunan skor mengikuti pola gradien C-LTC
        (skor menurun seiring tingginya cultural loading & linguistic demand).
        """
        results = []
        low_load_scores = []
        high_load_scores = []

        for st in subtests:
            c_w = cls.LOAD_WEIGHTS[st.cultural_loading]
            l_w = cls.LOAD_WEIGHTS[st.linguistic_demand]
            combined_burden = (c_w + l_w) / 2.0

            results.append({
                "subtest": st.name,
                "cultural_loading": st.cultural_loading,
                "linguistic_demand": st.linguistic_demand,
                "combined_burden": combined_burden,
                "observed_score": st.observed_score
            })

            if combined_burden <= 0.25:
                low_load_scores.append(st.observed_score)
            elif combined_burden >= 0.75:
                high_load_scores.append(st.observed_score)

        mean_low = statistics.mean(low_load_scores) if low_load_scores else None
        mean_high = statistics.mean(high_load_scores) if high_load_scores else None

        disparity = (mean_low - mean_high) if (mean_low is not None and mean_high is not None) else 0.0
        is_cltc_attenuated = (disparity >= 12.0) and is_culturally_linguistically_diverse

        # Adjusted Fair Cognitive Index (AFCI):
        # Mengembalikan estimasi kemampuan murni dengan memprioritaskan tes Low-Linguistic / Culture-Fair
        if low_load_scores:
            afci = round(statistics.mean(low_load_scores), 1)
        else:
            afci = round(statistics.mean([s.observed_score for s in subtests]), 1)

        return {
            "total_subtests": len(subtests),
            "mean_low_burden_score": round(mean_low, 1) if mean_low else None,
            "mean_high_burden_score": round(mean_high, 1) if mean_high else None,
            "attenuation_disparity_points": round(disparity, 1),
            "is_cltc_attenuated": is_cltc_attenuated,
            "adjusted_fair_cognitive_index": afci,
            "equity_ruling": (
                "PERINGATAN BIAS KULTURAL/LINGUISTIK: Subjek menunjukkan pola C-LTC klasik di mana "
                f"skor anjlok {disparity:.1f} poin pada tes bermuatan bahasa/budaya tinggi. "
                "Skor komposit konvensional TIDAK VALID. Gunakan Adjusted Fair Cognitive Index (AFCI)!"
                if is_cltc_attenuated else
                "PROFIL ADIL: Tidak ditemukan disparitas signifikan antara instrumen bermuatan bahasa tinggi vs rendah."
            ),
            "subtest_matrix": results
        }


# ============================================================================
# 5. AI / LLM AGENT BENCHMARK TRANSLATOR MODULE
# ============================================================================

class AIAgentCognitiveAuditor:
    """
    Translasi State of the Art Psikometri 2020-an ke Evaluasi AI & Agen Mandiri.
    Mendekonstruksi 'Single-Score AGI Fallacy' via POT, mengaudit IIV instabilitas prompt,
    dan mengisolasi token-tax penalty non-Inggris.
    """

    @staticmethod
    def audit_llm_benchmark(
        model_name: str,
        reasoning_score_gf: float,
        json_formatting_overhead_gwm: float,
        system_prompt_constraint_load_inh: float,
        temperature_trials: List[float],
        indonesian_token_fertility_ratio: float = 1.85
    ) -> Dict[str, Any]:
        """
        Audit komprehensif benchmark LLM:
        1. POT Decoupling: Memisahkan nalar logis murni dari beban format JSON & batas memori kerja token.
        2. IIV Audit: Mengukur dispersi stabilitas output antar-panggilan.
        3. Tokenizer Equity: Menghitung penalti komputasi bahasa lokal akibat fragmentasi subword.
        """
        # 1. POT Decoupling
        exec_profile = ExecutiveProcessProfile(
            working_memory=json_formatting_overhead_gwm,
            inhibitory_control=system_prompt_constraint_load_inh,
            cognitive_flexibility=100.0,
            processing_speed=100.0
        )
        task_req = TaskRequirement(
            task_name="Multi-Step Tool-Use Benchmark",
            gwm_demand=0.85,
            inh_demand=0.70,
            flex_demand=0.40,
            speed_demand=0.30,
            domain_type="Gf",
            domain_demand=0.90
        )
        pot_res = ProcessOverlapEngine.calculate_task_performance(
            exec_profile, reasoning_score_gf, task_req
        )

        # 2. IIV Audit
        iiv_res = IntraIndividualVariabilityAuditor.audit_time_series(temperature_trials)

        # 3. Tokenizer Equity Audit
        # Rasio fertilitas > 1.0 berarti teks non-Inggris membutuhkan lebih banyak token per kata,
        # membebani context window (Gwm) model secara artifisial.
        tokenizer_tax_penalty = round(max(0.0, (indonesian_token_fertility_ratio - 1.0) * 12.5), 1)
        adjusted_multilingual_score = round(pot_res["predicted_score"] - tokenizer_tax_penalty, 1)

        return {
            "model_name": model_name,
            "pure_reasoning_capability_gf": reasoning_score_gf,
            "raw_benchmark_score": pot_res["predicted_score"],
            "primary_bottleneck": pot_res["primary_bottleneck"],
            "format_drag_penalty": pot_res["drag_penalty_applied"],
            "prompt_stability_iiv": {
                "intra_sd_isd": iiv_res["intra_sd_isd"],
                "individual_cv_icv": iiv_res["individual_cv_icv"],
                "pattern": iiv_res["pattern_classification"]
            },
            "tokenizer_tax_audit": {
                "indonesian_fertility_ratio": indonesian_token_fertility_ratio,
                "token_tax_penalty_points": tokenizer_tax_penalty,
                "adjusted_multilingual_score": adjusted_multilingual_score
            },
            "architectural_recommendation": (
                f"Model '{model_name}' memiliki nalar inti Gf={reasoning_score_gf}, namun skor benchmark "
                f"merosot menjadi {pot_res['predicted_score']} karena saturasi pada {pot_res['primary_bottleneck']}. "
                "Rekomendasi: Alihkan parsing JSON dan negative constraints ke skema Structured Outputs (grammar-constrained decoding) "
                "agar kapasitas kognitif model sepenuhnya dicurahkan pada penalaran nalar murni."
            )
        }


# ============================================================================
# 6. CLI INTERFACE & PRESET DEMO RUNNER
# ============================================================================

def run_demo_suite() -> None:
    """Menjalankan demonstrasi komprehensif dari seluruh 5 pilar mutakhir 2020-an."""
    print("=" * 80)
    print("★ CONTEMPORARY COGNITIVE ASSESSMENT 2020s ENGINE — DEMO SUITE ★")
    print("  Berdasarkan Kaufman et al. (2024), Holden & Tanenbaum (2023), & McGrew et al. (2023)")
    print("=" * 80)

    # PILAR 1: PROCESS OVERLAP THEORY
    print("\n[PILAR 1] Process Overlap Theory (POT): Dekonstruksi 'Faktor g Palsu'")
    exec_profile = ExecutiveProcessProfile(
        working_memory=82.0,       # ADHD / Memori Kerja Terbatas
        inhibitory_control=80.0,   # Hambatan Distraktor Rendah
        cognitive_flexibility=115.0,
        processing_speed=95.0
    )
    domain_abilities = {
        "Gf": 128.0,  # Penalaran Fluida Sangat Superior (Gifted)
        "Gc": 122.0,  # Pengetahuan Kristalisasi Tinggi
        "Gv": 118.0
    }
    tasks = [
        TaskRequirement("KBIT-2 Matrices (Gf murni)", 0.3, 0.2, 0.4, 0.2, "Gf", 0.9),
        TaskRequirement("Complex Working Memory Span", 0.95, 0.8, 0.3, 0.4, "Gf", 0.3),
        TaskRequirement("Multi-Step Deductive Riddles", 0.85, 0.75, 0.5, 0.3, "Gc", 0.85),
        TaskRequirement("Rapid Picture Vocabulary", 0.2, 0.2, 0.2, 0.6, "Gc", 0.9)
    ]
    pot_audit = ProcessOverlapEngine.audit_battery_profile(exec_profile, domain_abilities, tasks)
    print(f"  • Rerata Skor Baterai : {pot_audit['battery_mean_score']} (SD: {pot_audit['battery_sd']})")
    print(f"  • Bottleneck Dominan  : {pot_audit['dominant_bottleneck']}")
    print(f"  • Diagnosa POT        : {pot_audit['pot_diagnosis']}")
    for tb in pot_audit["task_breakdown"]:
        print(f"    - {tb['task_name']:<30}: Prediksi Skor = {tb['predicted_score']:<5} (Drag: -{tb['drag_penalty_applied']} pts via {tb['primary_bottleneck']})")

    # PILAR 2: PSYCHOMETRIC NETWORK & MUTUALISM
    print("\n[PILAR 2] Analisis Jaringan Psikometrik & Teori Mutualisme CHC")
    net_engine = PsychometricNetworkEngine()
    centrality = net_engine.compute_centrality()
    print("  • Metrik Derajat Keterhubungan Jaringan (Strength & Bridge):")
    for k, v in centrality.items():
        print(f"    - Simpul {k:<5} [{net_engine.nodes[k].dimension:<13}]: Total Strength={v['total_strength']:<5} | Bridge Index={v['bridge_importance']}")

    intervention = net_engine.simulate_intervention("Gwm", boost=25.0, steps=8)
    print(f"  • Simulasi Intervensi Penguatan Simpul Bridge '{intervention['target_node']}' (+25 pts):")
    print(f"    - Total Penguatan Sistem (Mutualistic Spillover) : +{intervention['total_system_gain']} pts")
    print(f"    - Penerima Manfaat Terbesar di Jaringan          : Simpul '{intervention['highest_beneficiary']}' (+{intervention['spillover_effects'][intervention['highest_beneficiary']]} pts)")

    # PILAR 3: SHORT-TERM INTRA-INDIVIDUAL VARIABILITY (IIV)
    print("\n[PILAR 3] Audit Variabilitas Intra-Individu (IIV) Across 10 Trials")
    trials_adhd = [115.0, 85.0, 120.0, 78.0, 118.0, 82.0, 110.0, 76.0, 116.0, 80.0]
    trials_fatigue = [120.0, 118.0, 112.0, 108.0, 102.0, 95.0, 88.0, 82.0, 76.0, 70.0]
    iiv_audit = IntraIndividualVariabilityAuditor.audit_time_series(trials_adhd)
    print(f"  • Rerata Intra-Individu : {iiv_audit['intra_mean']} | ISD (Dispersi): {iiv_audit['intra_sd_isd']} | iCV: {iiv_audit['individual_cv_icv']}")
    print(f"  • MSSD (Labilitas Atensi): {iiv_audit['mssd']} | Slope Tren: {iiv_audit['linear_slope']}")
    print(f"  • Klasifikasi Pola       : {iiv_audit['pattern_classification']}")
    print(f"  • Makna Klinis           : {iiv_audit['clinical_interpretation']}")

    # PILAR 4: CULTURE-LANGUAGE TEST CLASSIFICATIONS (C-LTC)
    print("\n[PILAR 4] Matriks Keadilan Kultural & Linguistik C-LTC")
    cltc_subtests = [
        CLTCSubtest("Nonverbal Matrices (KBIT-2)", "Low", "Low", 124.0),
        CLTCSubtest("Block Design (Visual)", "Low", "Medium", 118.0),
        CLTCSubtest("Riddles (Verbal Inference)", "High", "High", 92.0),
        CLTCSubtest("Verbal Knowledge (Vocabulary)", "High", "High", 88.0)
    ]
    cltc_audit = CulturalLinguisticEquityAuditor.audit_profile(cltc_subtests, is_culturally_linguistically_diverse=True)
    print(f"  • Rerata Tes Beban Rendah : {cltc_audit['mean_low_burden_score']}")
    print(f"  • Rerata Tes Beban Tinggi : {cltc_audit['mean_high_burden_score']}")
    print(f"  • Disparitas Penalti      : {cltc_audit['attenuation_disparity_points']} poin")
    print(f"  • Indeks Adil (AFCI)      : {cltc_audit['adjusted_fair_cognitive_index']}")
    print(f"  • Status Keadilan         : {cltc_audit['equity_ruling']}")

    # PILAR 5: AI / LLM AGENT BENCHMARK TRANSLATION
    print("\n[PILAR 5] Audit Evaluasi AI / Agentic LLM (Anti-Single-Score AGI Fallacy)")
    ai_trials = [88.5, 72.0, 91.0, 68.5, 89.0, 70.5, 92.0, 69.0]
    ai_audit = AIAgentCognitiveAuditor.audit_llm_benchmark(
        model_name="CognitiveAgent-70B-Reasoning",
        reasoning_score_gf=130.0,
        json_formatting_overhead_gwm=75.0,
        system_prompt_constraint_load_inh=78.0,
        temperature_trials=ai_trials,
        indonesian_token_fertility_ratio=1.92
    )
    print(f"  • Model                  : {ai_audit['model_name']}")
    print(f"  • Nalar Murni (Gf)       : {ai_audit['pure_reasoning_capability_gf']}")
    print(f"  • Skor Benchmark Mentah  : {ai_audit['raw_benchmark_score']} (Bottleneck: {ai_audit['primary_bottleneck']}, Drag: -{ai_audit['format_drag_penalty']} pts)")
    print(f"  • Stabilitas Prompt (IIV): ISD={ai_audit['prompt_stability_iiv']['intra_sd_isd']} | Pola={ai_audit['prompt_stability_iiv']['pattern']}")
    print(f"  • Pajak Tokenizer Indo   : -{ai_audit['tokenizer_tax_audit']['token_tax_penalty_points']} pts (Skor Multilingual Adil: {ai_audit['tokenizer_tax_audit']['adjusted_multilingual_score']})")
    print(f"  • Rekomendasi Arsitektur : {ai_audit['architectural_recommendation']}")
    print("\n" + "=" * 80)


def main() -> None:
    base_parser = argparse.ArgumentParser(add_help=False)
    base_parser.add_argument("--json", action="store_true", help="Keluarkan hasil dalam format JSON terstruktur")

    parser = argparse.ArgumentParser(
        description="Contemporary Cognitive Assessment 2020s Engine: POT, Psychometric Networks, IIV, & C-LTC.",
        parents=[base_parser]
    )
    subparsers = parser.add_subparsers(dest="subcommand", help="Subcommand untuk eksekusi modul spesifik")

    # Subcommand: demo
    parser_demo = subparsers.add_parser("demo", parents=[base_parser], help="Jalankan rangkaian demonstrasi komprehensif 5 pilar")

    # Subcommand: pot
    parser_pot = subparsers.add_parser("pot", parents=[base_parser], help="Evaluasi Process Overlap Theory (POT) & Deteksi Bottleneck")
    parser_pot.add_argument("--gwm", type=float, default=85.0, help="Skor Working Memory (Gwm, mean 100, sd 15)")
    parser_pot.add_argument("--inh", type=float, default=85.0, help="Skor Inhibitory Control (Inh)")
    parser_pot.add_argument("--flex", type=float, default=100.0, help="Skor Cognitive Flexibility (Flex)")
    parser_pot.add_argument("--speed", type=float, default=100.0, help="Skor Processing Speed (Gs)")
    parser_pot.add_argument("--gf", type=float, default=120.0, help="Kemampuan Nalar Fluida Murni (Gf)")
    parser_pot.add_argument("--gc", type=float, default=115.0, help="Kemampuan Pengetahuan Kristalisasi (Gc)")

    # Subcommand: network
    parser_net = subparsers.add_parser("network", parents=[base_parser], help="Simulasi Jaringan Psikometrik & Intervensi Mutualistik")
    parser_net.add_argument("--steps", type=int, default=10, help="Langkah iterasi waktu dinamis")
    parser_net.add_argument("--intervene-node", type=str, default="Gwm", help="Simpul yang diintervensi (mis. Gwm, Gf, Gc)")
    parser_net.add_argument("--boost", type=float, default=20.0, help="Besaran penguatan aktivasi simpul")

    # Subcommand: iiv
    parser_iiv = subparsers.add_parser("iiv", parents=[base_parser], help="Audit Variabilitas Intra-Individu (IIV) Jangka Pendek")
    parser_iiv.add_argument("--trials", type=float, nargs="+", required=True, help="Daftar skor observasi berurutan (mis. 100 85 105 78)")

    # Subcommand: cltc
    parser_cltc = subparsers.add_parser("cltc", parents=[base_parser], help="Audit Keadilan Kultural & Linguistik C-LTC")
    parser_cltc.add_argument("--diverse", action="store_true", default=True, help="Status latar belakang kultural/linguistik beragam")

    # Subcommand: ai
    parser_ai = subparsers.add_parser("ai", parents=[base_parser], help="Audit Evaluasi LLM / Agen Kognitif Berbasis POT & IIV")
    parser_ai.add_argument("--model", type=str, default="LLM-Reasoner-2027", help="Nama model AI")
    parser_ai.add_argument("--gf", type=float, default=125.0, help="Nalar murni logika (Gf)")
    parser_ai.add_argument("--json-drag", type=float, default=75.0, help="Beban kapasitas memori format JSON (Gwm)")
    parser_ai.add_argument("--fertility", type=float, default=1.90, help="Rasio fertilitas tokenizer bahasa target vs Inggris")

    args = parser.parse_args()

    if not args.subcommand or args.subcommand == "demo":
        run_demo_suite()
        return

    if args.subcommand == "pot":
        exec_profile = ExecutiveProcessProfile(
            working_memory=args.gwm,
            inhibitory_control=args.inh,
            cognitive_flexibility=args.flex,
            processing_speed=args.speed
        )
        domain_abilities = {"Gf": args.gf, "Gc": args.gc, "Gv": 100.0}
        tasks = [
            TaskRequirement("Abstract Pattern Reasoning", 0.35, 0.25, 0.35, 0.2, "Gf", 0.9),
            TaskRequirement("Multi-Step Deductive Inference", 0.85, 0.80, 0.40, 0.3, "Gf", 0.8),
            TaskRequirement("Verbal Crystallized Knowledge", 0.25, 0.20, 0.20, 0.5, "Gc", 0.9),
        ]
        res = ProcessOverlapEngine.audit_battery_profile(exec_profile, domain_abilities, tasks)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"POT Battery Mean: {res['battery_mean_score']} (SD: {res['battery_sd']})")
            print(f"Dominant Bottleneck: {res['dominant_bottleneck']}")
            print(f"Diagnosis: {res['pot_diagnosis']}")

    elif args.subcommand == "network":
        net_engine = PsychometricNetworkEngine()
        centrality = net_engine.compute_centrality()
        intervention = net_engine.simulate_intervention(args.intervene_node, boost=args.boost, steps=args.steps)
        out = {"centrality": centrality, "intervention": intervention}
        if args.json:
            print(json.dumps(out, indent=2))
        else:
            print(f"Intervention on '{args.intervene_node}' (+{args.boost}): Total System Gain = +{intervention['total_system_gain']}")
            print(f"Highest Beneficiary: {intervention['highest_beneficiary']}")

    elif args.subcommand == "iiv":
        res = IntraIndividualVariabilityAuditor.audit_time_series(args.trials)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"IIV Audit: Mean={res['intra_mean']}, ISD={res['intra_sd_isd']}, MSSD={res['mssd']}")
            print(f"Pattern: {res['pattern_classification']} ({res['clinical_interpretation']})")

    elif args.subcommand == "cltc":
        sample_subtests = [
            CLTCSubtest("Matrices (Nonverbal)", "Low", "Low", 120.0),
            CLTCSubtest("Block Assembly", "Low", "Medium", 115.0),
            CLTCSubtest("Riddles", "High", "High", 92.0),
            CLTCSubtest("Vocabulary", "High", "High", 88.0),
        ]
        res = CulturalLinguisticEquityAuditor.audit_profile(sample_subtests, is_culturally_linguistically_diverse=args.diverse)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"C-LTC Attenuation: {res['is_cltc_attenuated']} (Disparity: {res['attenuation_disparity_points']} pts)")
            print(f"Adjusted Fair Cognitive Index (AFCI): {res['adjusted_fair_cognitive_index']}")
            print(f"Verdict: {res['equity_ruling']}")

    elif args.subcommand == "ai":
        trials = [85.0, 70.0, 88.0, 68.0, 86.0]
        res = AIAgentCognitiveAuditor.audit_llm_benchmark(
            model_name=args.model,
            reasoning_score_gf=args.gf,
            json_formatting_overhead_gwm=args.json_drag,
            system_prompt_constraint_load_inh=80.0,
            temperature_trials=trials,
            indonesian_token_fertility_ratio=args.fertility
        )
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"Model: {res['model_name']}")
            print(f"Raw Benchmark: {res['raw_benchmark_score']} (Bottleneck: {res['primary_bottleneck']})")
            print(f"Indo Adjusted Score: {res['tokenizer_tax_audit']['adjusted_multilingual_score']}")
            print(f"Recommendation: {res['architectural_recommendation']}")


if __name__ == "__main__":
    main()
