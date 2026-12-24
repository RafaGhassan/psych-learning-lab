#!/usr/bin/env python3
"""
telepractice_parity_auditor.py
==============================
Engine Audit Ekuivalensi Tele-Assessment KBIT-2 Revised & Simulator Paritas Evaluasi AI

Berdasarkan Landasan Bukti & Regulasi:
  - Pearson Clinical Assessment (2022): Telepractice and the KBIT-2 Revised
  - Canadian Psychological Association (CPA, 2025): Psychological Tele-Assessment Guidelines
  - Mulligan & Ayoub (2023, Journal of Intelligence): Remote Assessment of Intelligence:
    Origins, Benefits, Concerns, and the KBIT-2 Revised
  - Kaufman & Kaufman (2022b): KBIT-2 Revised Manual (Equivalence Studies)

Fitur Utama:
  1. Hardware & Display Parity Calculator (Aturan 15 Inci Pearson, Rasio Sudut Visual Retina, & Penalti Resolusi)
  2. Protocol & Facilitator Audit (Arsitektur Dual-Camera, Indeks Clever Hans, & Deteksi Scaffolding Tersembunyi)
  3. Network Latency & Jitter Simulator (Dampak Lag Audio/Video pada Speeded Tasks & Subtes Verbal)
  4. Psychometric Score Equivalence & Cut-off Fragility Analyzer (CI 90%/95%, Distorsi Varians Nir-Konstruk, & Kerentanan Batas Diagnostik ID/Gifted)
  5. AI Evaluation Parity Simulator (Pemetaan Disparitas Telepractice ke Evaluasi Model AI: Local FP16 vs Quantized API, VLM Downsampling, Prompt Cuing Leakage)
  6. Generator Klausul Keterbatasan Formal CPA 2025 (Provenance Statement)

Hanya menggunakan Python Standard Library (Zero External Dependencies).
"""

import argparse
import dataclasses
from enum import Enum
import json
import math
import sys
from typing import Any, Dict, List, Optional, Tuple


# ==============================================================================
# ENUMS & DATA STRUCTURES
# ==============================================================================

class DeviceType(Enum):
    DESKTOP = "desktop"
    LAPTOP_STANDARD = "laptop_standard"    # >= 15.0 inci
    LAPTOP_COMPACT = "laptop_compact"      # 13.0 - 14.9 inci
    TABLET_LARGE = "tablet_large"          # >= 9.7 inci (e.g. iPad standard)
    TABLET_SMALL = "tablet_small"          # < 9.7 inci (e.g. iPad mini)
    SMARTPHONE = "smartphone"              # Dilarang keras


class FacilitatorPosition(Enum):
    BEHIND_OUT_OF_VIEW = "behind_out_of_view"  # Standar Emas Pearson / CPA
    BESIDE_SAME_DESK = "beside_same_desk"      # Risiko Sedang
    IN_FRONT_DIRECT = "in_front_direct"        # Risiko Tinggi (Clever Hans)
    NONE_UNATTENDED = "none_unattended"        # Rentan interupsi / distorsi teknis


class AuditStatus(Enum):
    PASS = "PASS"
    MARGINAL_CAVEAT = "MARGINAL_CAVEAT"
    CRITICAL_FAIL = "CRITICAL_FAIL"


@dataclasses.dataclass
class DisplayAuditResult:
    screen_diagonal_inches: float
    stimulus_diagonal_inches: float
    device_type: DeviceType
    is_fullscreen: bool
    viewing_distance_cm: float
    visual_angle_degrees: float
    visual_angle_ratio_vs_standard: float
    acuity_drag_points: float
    status: AuditStatus
    violations: List[str]
    notes: List[str]


@dataclasses.dataclass
class FacilitatorAuditResult:
    has_dual_camera: bool
    facilitator_position: FacilitatorPosition
    verbal_prompts_count: int
    gestural_cues_count: int
    clever_hans_index: float  # 0.0 (Clean) to 1.0 (Severely contaminated)
    inflation_points: float
    status: AuditStatus
    violations: List[str]
    notes: List[str]


@dataclasses.dataclass
class NetworkAuditResult:
    rtt_latency_ms: float
    jitter_ms: float
    packet_loss_pct: float
    latency_penalty_points: float
    status: AuditStatus
    violations: List[str]
    notes: List[str]


@dataclasses.dataclass
class ScoreFragilityResult:
    raw_verbal_score: float
    raw_nonverbal_score: float
    raw_composite_iq: float
    confidence_level: int
    sem: float
    ci_lower: float
    ci_upper: float
    net_tele_distortion_points: float
    adjusted_true_iq: float
    adjusted_ci_lower: float
    adjusted_ci_upper: float
    crosses_id_cutoff: bool        # IQ <= 70 (Intellectual Disability boundary)
    crosses_gifted_cutoff: bool    # IQ >= 130 (Gifted & Talented boundary)
    crosses_borderline_cutoff: bool # IQ <= 85 / 80
    classification_original: str
    classification_adjusted: str
    is_category_flipped: bool
    fragility_verdict: str


@dataclasses.dataclass
class AIEvalParityResult:
    vlm_visual_resolution_loss_pct: float
    prompt_scaffolding_leakage_pct: float
    voice_streaming_jitter_penalty: float
    quantization_fragility_gap: float
    overall_ai_parity_gap_index: float  # 0.0 (Perfect Parity) to 1.0 (Critical Divergence)
    vulnerability_mappings: List[Dict[str, str]]


# ==============================================================================
# AUDIT LOGIC ENGINES
# ==============================================================================

class TelepracticeParityAuditor:
    """
    Engine terpadu yang memverifikasi ekuivalensi administrasi telepractice
    terhadap standar psikometrik Pearson (2022), CPA (2025), dan Mulligan & Ayoub (2023).
    """

    # Standar Normatif Pearson (2022)
    MIN_SCREEN_DIAGONAL_INCHES = 15.0
    MIN_STIMULUS_DIAGONAL_INCHES = 9.7
    NOMINAL_VIEWING_DISTANCE_CM = 50.0

    # Standar Psikometrik KBIT-2 Revised
    KBIT2_SEM = 4.0  # Rerata SEM untuk Composite IQ (Kaufman & Kaufman, 2022b)

    @classmethod
    def calculate_visual_angle(cls, size_diagonal_inches: float, distance_cm: float, aspect_w: float = 16, aspect_h: float = 9) -> float:
        """
        Menghitung sudut visual (visual angle) dalam derajat berdasarkan tinggi layar.
        Tinggi layar = diagonal * sin(arctan(h/w))
        Sudut visual theta = 2 * arctan(height / (2 * distance))
        """
        diagonal_cm = size_diagonal_inches * 2.54
        angle_rad = math.atan(aspect_h / aspect_w)
        height_cm = diagonal_cm * math.sin(angle_rad)
        theta_rad = 2.0 * math.atan(height_cm / (2.0 * distance_cm))
        return math.degrees(theta_rad)

    @classmethod
    def audit_display(cls,
                      screen_diagonal: float,
                      stimulus_diagonal: float,
                      device_type: DeviceType,
                      is_fullscreen: bool,
                      viewing_distance_cm: float = 50.0) -> DisplayAuditResult:
        violations = []
        notes = []
        acuity_drag = 0.0

        # Hitung sudut visual stimulus
        nominal_angle = cls.calculate_visual_angle(cls.MIN_SCREEN_DIAGONAL_INCHES, cls.NOMINAL_VIEWING_DISTANCE_CM)
        actual_angle = cls.calculate_visual_angle(screen_diagonal, viewing_distance_cm)
        angle_ratio = actual_angle / nominal_angle if nominal_angle > 0 else 1.0

        # 1. Aturan Layar 15 Inci Pearson (2022)
        if screen_diagonal < cls.MIN_SCREEN_DIAGONAL_INCHES:
            violations.append(
                f"Layar peserta ({screen_diagonal:.1f}\") melanggar batas minimal Pearson (wajib >= 15.0\"). "
                f"Sudut visual menyusut hingga {actual_angle:.2f}° (rasio: {angle_ratio:.2f}x dari standar)."
            )
            # Defisit resolusi visual mendistorsi subtes Matrices (parameter kesulitan b terkatrol artifisial)
            acuity_drag += round((cls.MIN_SCREEN_DIAGONAL_INCHES - screen_diagonal) * 0.65, 2)
        else:
            notes.append(f"Ukuran layar peserta ({screen_diagonal:.1f}\") memenuhi syarat minimal Pearson.")

        # 2. Aturan Stimulus Minimal 9.7 Inci (Ukuran iPad Air / Buku Stimulus Digital)
        if stimulus_diagonal < cls.MIN_STIMULUS_DIAGONAL_INCHES:
            violations.append(
                f"Ukuran area stimulus aktif ({stimulus_diagonal:.1f}\") di bawah ambang batas minimal 9.7\"."
            )
            acuity_drag += 1.5

        # 3. Larangan Smartphone & Tablet Kecil
        if device_type in (DeviceType.SMARTPHONE, DeviceType.TABLET_SMALL):
            violations.append(
                f"Perangkat jenis '{device_type.value}' DILARANG KERAS oleh Pearson (2022) & CPA (2025). "
                f"Mendistorsi inspeksi paralel 6 pilihan gambar pada Verbal Knowledge & detail mikro Matrices."
            )
            acuity_drag += 4.5

        # 4. Mode Fullscreen Q-global
        if not is_fullscreen:
            violations.append(
                "Presentasi stimulus tidak berjalan dalam Q-global Full-Screen Mode. "
                "Bilah peramban / taskbar mendistorsi rasio aspek stimulus."
            )
            acuity_drag += 1.0

        # Klasifikasi Status
        if any("DILARANG KERAS" in v for v in violations) or screen_diagonal < 12.0:
            status = AuditStatus.CRITICAL_FAIL
        elif violations:
            status = AuditStatus.MARGINAL_CAVEAT
        else:
            status = AuditStatus.PASS

        return DisplayAuditResult(
            screen_diagonal_inches=screen_diagonal,
            stimulus_diagonal_inches=stimulus_diagonal,
            device_type=device_type,
            is_fullscreen=is_fullscreen,
            viewing_distance_cm=viewing_distance_cm,
            visual_angle_degrees=round(actual_angle, 2),
            visual_angle_ratio_vs_standard=round(angle_ratio, 3),
            acuity_drag_points=round(acuity_drag, 2),
            status=status,
            violations=violations,
            notes=notes
        )

    @classmethod
    def audit_facilitator(cls,
                          has_dual_camera: bool,
                          facilitator_position: FacilitatorPosition,
                          verbal_prompts_count: int,
                          gestural_cues_count: int) -> FacilitatorAuditResult:
        violations = []
        notes = []
        inflation_points = 0.0

        # 1. Protokol Kamera Sudut Ganda (Pearson, 2022)
        if not has_dual_camera:
            violations.append(
                "Tidak ada kamera sudut kedua (lateral camera). Asesor tidak dapat memverifikasi respons "
                "menunjuk (pointing) peserta secara independen dari tampilan layar."
            )
        else:
            notes.append("Kamera sudut ganda terverifikasi: memantau ekspresi wajah dan layar/tangan secara simultan.")

        # 2. Posisi Fasilitator On-Site (Orang Tua / Guru)
        if facilitator_position == FacilitatorPosition.IN_FRONT_DIRECT:
            violations.append(
                "Fasilitator duduk tepat di depan peserta dalam garis pandang langsung. "
                "Risiko ekstrem Efek Clever Hans (peserta membaca ekspresi mikro fasilitator)."
            )
            inflation_points += 4.0
        elif facilitator_position == FacilitatorPosition.BESIDE_SAME_DESK:
            violations.append(
                "Fasilitator duduk bersebelahan di meja yang sama. Pelanggaran batas netralitas pengawasan."
            )
            inflation_points += 2.0
        elif facilitator_position == FacilitatorPosition.BEHIND_OUT_OF_VIEW:
            notes.append("Fasilitator berada di belakang peserta di luar garis pandang langsung (Standar Emas).")

        # 3. Prompting Verbal & Isyarat Gestural
        if verbal_prompts_count > 0:
            violations.append(
                f"Terdeteksi {verbal_prompts_count} intervensi verbal dari fasilitator on-site "
                f"(pengulangan pertanyaan tak terstandar atau bisikan kata kunci)."
            )
            inflation_points += verbal_prompts_count * 1.5

        if gestural_cues_count > 0:
            violations.append(
                f"Terdeteksi {gestural_cues_count} isyarat gestural (anggukan kepala, gerakan jari, atau sentuhan)."
            )
            inflation_points += gestural_cues_count * 1.0

        # Hitung Clever Hans Risk Index (CHRI) [0.0 - 1.0]
        risk_score = 0.0
        if not has_dual_camera:
            risk_score += 0.20
        if facilitator_position == FacilitatorPosition.IN_FRONT_DIRECT:
            risk_score += 0.40
        elif facilitator_position == FacilitatorPosition.BESIDE_SAME_DESK:
            risk_score += 0.25
        risk_score += min(0.35, (verbal_prompts_count * 0.12) + (gestural_cues_count * 0.08))
        chri = min(1.0, round(risk_score, 3))

        if chri >= 0.50 or verbal_prompts_count >= 2:
            status = AuditStatus.CRITICAL_FAIL
        elif chri > 0.15 or violations:
            status = AuditStatus.MARGINAL_CAVEAT
        else:
            status = AuditStatus.PASS

        return FacilitatorAuditResult(
            has_dual_camera=has_dual_camera,
            facilitator_position=facilitator_position,
            verbal_prompts_count=verbal_prompts_count,
            gestural_cues_count=gestural_cues_count,
            clever_hans_index=chri,
            inflation_points=round(inflation_points, 2),
            status=status,
            violations=violations,
            notes=notes
        )

    @classmethod
    def audit_network(cls,
                      rtt_latency_ms: float,
                      jitter_ms: float,
                      packet_loss_pct: float) -> NetworkAuditResult:
        violations = []
        notes = []
        penalty = 0.0

        # Ambang batas CPA (2025) & Pearson Telepractice
        if rtt_latency_ms > 250.0:
            violations.append(
                f"Latensi RTT ({rtt_latency_ms:.1f} ms) melewati batas kritis (> 250 ms). "
                f"Mendistorsi ritme interaksi verbal dan respons waktu."
            )
            penalty += 2.5
        elif rtt_latency_ms > 120.0:
            violations.append(f"Latensi RTT ({rtt_latency_ms:.1f} ms) cukup tinggi (rekomendasi < 120 ms).")
            penalty += 1.0
        else:
            notes.append(f"Latensi jaringan prima ({rtt_latency_ms:.1f} ms).")

        if jitter_ms > 40.0:
            violations.append(
                f"Jitter jaringan ({jitter_ms:.1f} ms) tinggi (> 40 ms), memicu fenomena audio stuttering."
            )
            penalty += 1.5

        if packet_loss_pct > 3.0:
            violations.append(
                f"Packet loss ({packet_loss_pct:.1f}%) di atas ambang toleransi (> 3.0%), memicu freeze stimulus visual."
            )
            penalty += 2.0

        if penalty >= 3.5:
            status = AuditStatus.CRITICAL_FAIL
        elif penalty > 0:
            status = AuditStatus.MARGINAL_CAVEAT
        else:
            status = AuditStatus.PASS

        return NetworkAuditResult(
            rtt_latency_ms=rtt_latency_ms,
            jitter_ms=jitter_ms,
            packet_loss_pct=packet_loss_pct,
            latency_penalty_points=round(penalty, 2),
            status=status,
            violations=violations,
            notes=notes
        )

    @classmethod
    def get_iq_classification(cls, iq: float) -> str:
        if iq >= 130:
            return "Very Superior / Gifted"
        elif iq >= 120:
            return "Superior"
        elif iq >= 110:
            return "High Average"
        elif iq >= 90:
            return "Average"
        elif iq >= 80:
            return "Low Average"
        elif iq >= 70:
            return "Borderline"
        else:
            return "Extremely Low / Intellectual Disability Range"

    @classmethod
    def analyze_score_fragility(cls,
                                raw_verbal: float,
                                raw_nonverbal: float,
                                composite_iq: float,
                                display_res: DisplayAuditResult,
                                facilitator_res: FacilitatorAuditResult,
                                network_res: NetworkAuditResult,
                                confidence_level: int = 95) -> ScoreFragilityResult:
        z_score = 1.96 if confidence_level == 95 else 1.645
        sem = cls.KBIT2_SEM
        ci_margin = z_score * sem

        ci_lower = round(composite_iq - ci_margin, 1)
        ci_upper = round(composite_iq + ci_margin, 1)

        # Distorsi total varians nir-konstruk:
        # Inflasi oleh fasilitator menaikkan skor artifisial,
        # sedangkan defisit display dan penalti latensi menurunkan skor.
        net_distortion = facilitator_res.inflation_points - (display_res.acuity_drag_points + network_res.latency_penalty_points)
        adjusted_true_iq = round(composite_iq - net_distortion, 1)

        adj_ci_lower = round(adjusted_true_iq - ci_margin, 1)
        adj_ci_upper = round(adjusted_true_iq + ci_margin, 1)

        orig_class = cls.get_iq_classification(composite_iq)
        adj_class = cls.get_iq_classification(adjusted_true_iq)
        is_flipped = orig_class != adj_class

        # Ambang batas kritis diagnosis
        crosses_id = (composite_iq > 70 and adjusted_true_iq <= 70) or (ci_lower <= 70 <= ci_upper)
        crosses_gifted = (composite_iq >= 130 and adjusted_true_iq < 130) or (ci_lower <= 130 <= ci_upper)
        crosses_borderline = (composite_iq > 85 and adjusted_true_iq <= 85) or (ci_lower <= 85 <= ci_upper)

        if is_flipped or crosses_id or crosses_gifted:
            if crosses_id or crosses_gifted:
                verdict = "CRITICALLY_FRAGILE (Keputusan taruhan tinggi terancam distorsi telepractice)"
            else:
                verdict = "BORDERLINE_SENSITIVE (Klasifikasi diagnostik bergeser akibat artefak teknis)"
        else:
            verdict = "PSYCHOMETRICALLY_ROBUST (Skor berada aman di dalam pita klasifikasi)"

        return ScoreFragilityResult(
            raw_verbal_score=raw_verbal,
            raw_nonverbal_score=raw_nonverbal,
            raw_composite_iq=composite_iq,
            confidence_level=confidence_level,
            sem=sem,
            ci_lower=ci_lower,
            ci_upper=ci_upper,
            net_tele_distortion_points=round(net_distortion, 2),
            adjusted_true_iq=adjusted_true_iq,
            adjusted_ci_lower=adj_ci_lower,
            adjusted_ci_upper=adj_ci_upper,
            crosses_id_cutoff=crosses_id,
            crosses_gifted_cutoff=crosses_gifted,
            crosses_borderline_cutoff=crosses_borderline,
            classification_original=orig_class,
            classification_adjusted=adj_class,
            is_category_flipped=is_flipped,
            fragility_verdict=verdict
        )

    @classmethod
    def simulate_ai_parity(cls,
                           display_res: DisplayAuditResult,
                           facilitator_res: FacilitatorAuditResult,
                           network_res: NetworkAuditResult,
                           fragility_res: ScoreFragilityResult) -> AIEvalParityResult:
        """
        Memetakan variabel tele-assessment psikometrik ke analogi rekayasa evaluasi AI modern.
        """
        # 1. Display degradation -> VLM Token Downsampling Loss
        if display_res.screen_diagonal_inches < 15.0:
            vlm_loss = min(100.0, ((15.0 - display_res.screen_diagonal_inches) / 15.0) * 100.0 * 1.5)
        else:
            vlm_loss = 0.0

        # 2. Clever Hans Cueing -> Prompt Scaffolding Leakage
        prompt_leak = min(100.0, facilitator_res.clever_hans_index * 100.0)

        # 3. Audio/Video Latency -> Real-time Voice Model Jitter Drift
        voice_jitter = min(100.0, (network_res.rtt_latency_ms / 300.0) * 50.0 + (network_res.jitter_ms / 50.0) * 50.0)

        # 4. Cut-Off Fragility -> Quantization Discrepancy Gap (FP16 vs INT4/AWQ)
        quant_gap = min(100.0, abs(fragility_res.net_tele_distortion_points) * 12.5)

        # Overall Parity Gap Index (0.0 to 1.0)
        gap_index = round(
            (vlm_loss * 0.30 + prompt_leak * 0.35 + voice_jitter * 0.15 + quant_gap * 0.20) / 100.0,
            3
        )

        mappings = [
            {
                "psychology_tele_vulnerability": "Layar < 15 Inci & Larangan Smartphone (Pearson 2022)",
                "ai_evaluation_counterpart": "VLM Patch Downsampling (Kompresi 336x336 merusak nalar spasial diagram/chart)",
                "impact_mechanism": "Distorsi sudut visual retina vs token visual terkompresi memicu halusinasi perseptual"
            },
            {
                "psychology_tele_vulnerability": "Clever Hans Scaffolding Fasilitator On-Site (Mulligan & Ayoub 2023)",
                "ai_evaluation_counterpart": "Few-Shot Prompt Contamination & Leaked Solution Patterns",
                "impact_mechanism": "Isyarat mikro orang tua membocorkan jawaban vs prompt pembimbing membocorkan struktur uji"
            },
            {
                "psychology_tele_vulnerability": "Latensi Jaringan & Gema Audio pada Speeded Tasks (CPA 2025)",
                "ai_evaluation_counterpart": "Real-Time Voice AI Turn-Taking Latency & Duplex Packet Jitter",
                "impact_mechanism": "Penalti waktu respons manusiawi vs interupsi audio model suara memicu degradasi barge-in"
            },
            {
                "psychology_tele_vulnerability": "Arbitrary Cut-Off Fallacy (Pergeseran 1-2 Poin Menembus Batas ID/Gifted)",
                "ai_evaluation_counterpart": "Leaderboard Rank Inversion akibat Kuantisasi (FP16 vs INT4/AWQ)",
                "impact_mechanism": "Klaim performa palsu di leaderboard publik akibat varians nir-konstruk kompresi bobot"
            }
        ]

        return AIEvalParityResult(
            vlm_visual_resolution_loss_pct=round(vlm_loss, 2),
            prompt_scaffolding_leakage_pct=round(prompt_leak, 2),
            voice_streaming_jitter_penalty=round(voice_jitter, 2),
            quantization_fragility_gap=round(quant_gap, 2),
            overall_ai_parity_gap_index=gap_index,
            vulnerability_mappings=mappings
        )

    @classmethod
    def generate_cpa_provenance_statement(cls,
                                          display: DisplayAuditResult,
                                          facilitator: FacilitatorAuditResult,
                                          network: NetworkAuditResult,
                                          fragility: ScoreFragilityResult) -> str:
        """
        Menghasilkan klausul pernyataan keterbatasan resmi sesuai standar CPA (2025) Bagian 10.
        """
        lines = [
            "================================================================================",
            "   PERNYATAAN RESMI KETERBATASAN ASESMEN JARAK JAUH (CPA 2025 GUIDELINES)       ",
            "================================================================================",
            "Administrasi KBIT-2 Revised ini dilaksanakan melalui modalitas telepractice.",
            "Berdasarkan standar etika Canadian Psychological Association (CPA, 2025) Bagian 10,",
            "setiap modifikasi teknis dan kondisi lingkungan wajib didokumentasikan secara transparan:",
            ""
        ]

        all_violations = display.violations + facilitator.violations + network.violations
        if not all_violations:
            lines.append("[✓] PROTOKOL TERSTANDARISASI PENUH:")
            lines.append("    Administrasi memenuhi seluruh baku mutu teknis Pearson (2022) & CPA (2025).")
            lines.append("    Skor yang diperoleh memiliki ekuivalensi psikometrik penuh dengan administrasi tatap muka.")
        else:
            lines.append("[!] DEVIASI PROTOKOL TERDETEKSI:")
            for v in all_violations:
                lines.append(f"    - {v}")
            lines.append("")
            lines.append("[*] INTERPRETASI KLINIS & DIAGNOSTIK:")
            lines.append(
                f"    Skor IQ Komposit Terobservasi: {fragility.raw_composite_iq} "
                f"({fragility.confidence_level}% CI: [{fragility.ci_lower}, {fragility.ci_upper}] - {fragility.classification_original})."
            )
            lines.append(
                f"    Estimasi Skor Terkalibrasi (Bebas Distorsi): {fragility.adjusted_true_iq} "
                f"({fragility.confidence_level}% CI: [{fragility.adjusted_ci_lower}, {fragility.adjusted_ci_upper}] - {fragility.classification_adjusted})."
            )
            lines.append(
                f"    Estimasi Net Distorsi Varians Nir-Konstruk: {fragility.net_tele_distortion_points:+.2f} poin."
            )
            lines.append("")
            lines.append("    PERINGATAN HUKUM / KEBIJAKAN PENDIDIKAN:")
            if fragility.crosses_id_cutoff or fragility.crosses_gifted_cutoff:
                lines.append(
                    "    DILARANG menggunakan skor ini sebagai dasar TUNGGAL pengambilan keputusan taruhan tinggi "
                    "(penempatan kelas disabilitas intelektual IQ <= 70 atau program keberbakatan IQ >= 130). "
                    "Wajib dilakukan evaluasi konfirmasi tatap muka langsung (In-Person Comprehensive Assessment)."
                )
            else:
                lines.append(
                    "    Skor dapat digunakan sebagai estimasi skrining kognitif dengan mencantumkan "
                    "interval kepercayaan terkalibrasi di atas dalam laporan psikologis resmi."
                )

        lines.append("================================================================================")
        return "\n".join(lines)


# ==============================================================================
# BENCHMARK SCENARIOS
# ==============================================================================

PRESET_SCENARIOS = {
    "pearson-gold-standard": {
        "name": "Standar Emas Pearson 2022 (Kondisi Klinik Terkontrol)",
        "screen": 24.0,
        "stimulus": 12.0,
        "device": "desktop",
        "fullscreen": True,
        "distance": 50.0,
        "dual_cam": True,
        "facilitator": "behind_out_of_view",
        "verbal_prompts": 0,
        "gestural_cues": 0,
        "rtt": 28.0,
        "jitter": 4.0,
        "packet_loss": 0.0,
        "verbal_score": 105.0,
        "nonverbal_score": 102.0,
        "composite_iq": 104.0
    },
    "small-laptop-home": {
        "name": "Laptop Mini di Rumah Organik (Pelanggaran 15 Inci & Wi-Fi Rumah)",
        "screen": 13.3,
        "stimulus": 9.2,
        "device": "laptop_compact",
        "fullscreen": True,
        "distance": 45.0,
        "dual_cam": False,
        "facilitator": "beside_same_desk",
        "verbal_prompts": 1,
        "gestural_cues": 1,
        "rtt": 165.0,
        "jitter": 35.0,
        "packet_loss": 1.5,
        "verbal_score": 88.0,
        "nonverbal_score": 82.0,
        "composite_iq": 84.0
    },
    "smartphone-catastrophe": {
        "name": "Bencana Smartphone Peserta (Pelanggaran Mutlak Pearson 2022)",
        "screen": 6.5,
        "stimulus": 5.5,
        "device": "smartphone",
        "fullscreen": False,
        "distance": 30.0,
        "dual_cam": False,
        "facilitator": "in_front_direct",
        "verbal_prompts": 3,
        "gestural_cues": 4,
        "rtt": 320.0,
        "jitter": 65.0,
        "packet_loss": 4.5,
        "verbal_score": 74.0,
        "nonverbal_score": 68.0,
        "composite_iq": 70.0
    },
    "parental-cueing-gifted": {
        "name": "Skrining Keberbakatan dengan Clever Hans Bias Orang Tua",
        "screen": 15.6,
        "stimulus": 10.5,
        "device": "laptop_standard",
        "fullscreen": True,
        "distance": 50.0,
        "dual_cam": False,
        "facilitator": "beside_same_desk",
        "verbal_prompts": 2,
        "gestural_cues": 3,
        "rtt": 45.0,
        "jitter": 8.0,
        "packet_loss": 0.1,
        "verbal_score": 134.0,
        "nonverbal_score": 128.0,
        "composite_iq": 132.0
    }
}


# ==============================================================================
# CLI HANDLER & EXECUTION
# ==============================================================================

def run_audit(args: argparse.Namespace) -> Dict[str, Any]:
    # Jika preset dipilih, timpa default
    cfg = {}
    if args.scenario and args.scenario in PRESET_SCENARIOS:
        cfg = PRESET_SCENARIOS[args.scenario]

    screen = args.screen if args.screen is not None else cfg.get("screen", 15.6)
    stimulus = args.stimulus if args.stimulus is not None else cfg.get("stimulus", 10.0)
    dev_str = args.device if args.device is not None else cfg.get("device", "laptop_standard")
    device = DeviceType(dev_str)
    fullscreen = args.fullscreen if args.fullscreen is not None else cfg.get("fullscreen", True)
    distance = args.distance if args.distance is not None else cfg.get("distance", 50.0)

    dual_cam = args.dual_cam if args.dual_cam is not None else cfg.get("dual_cam", True)
    fac_str = args.facilitator if args.facilitator is not None else cfg.get("facilitator", "behind_out_of_view")
    facilitator = FacilitatorPosition(fac_str)
    verbal_p = args.verbal_prompts if args.verbal_prompts is not None else cfg.get("verbal_prompts", 0)
    gestural_c = args.gestural_cues if args.gestural_cues is not None else cfg.get("gestural_cues", 0)

    rtt = args.rtt if args.rtt is not None else cfg.get("rtt", 35.0)
    jitter = args.jitter if args.jitter is not None else cfg.get("jitter", 5.0)
    loss = args.packet_loss if args.packet_loss is not None else cfg.get("packet_loss", 0.0)

    v_score = args.verbal_score if args.verbal_score is not None else cfg.get("verbal_score", 100.0)
    nv_score = args.nonverbal_score if args.nonverbal_score is not None else cfg.get("nonverbal_score", 100.0)
    iq_comp = args.composite_iq if args.composite_iq is not None else cfg.get("composite_iq", 100.0)
    conf = args.confidence if args.confidence is not None else 95

    # Eksekusi Evaluasi
    display_res = TelepracticeParityAuditor.audit_display(screen, stimulus, device, fullscreen, distance)
    fac_res = TelepracticeParityAuditor.audit_facilitator(dual_cam, facilitator, verbal_p, gestural_c)
    net_res = TelepracticeParityAuditor.audit_network(rtt, jitter, loss)
    frag_res = TelepracticeParityAuditor.analyze_score_fragility(v_score, nv_score, iq_comp, display_res, fac_res, net_res, conf)
    ai_res = TelepracticeParityAuditor.simulate_ai_parity(display_res, fac_res, net_res, frag_res)
    provenance = TelepracticeParityAuditor.generate_cpa_provenance_statement(display_res, fac_res, net_res, frag_res)

    report_dict = {
        "scenario": args.scenario or "custom",
        "display_audit": dataclasses.asdict(display_res),
        "facilitator_audit": dataclasses.asdict(fac_res),
        "network_audit": dataclasses.asdict(net_res),
        "score_fragility_analysis": dataclasses.asdict(frag_res),
        "ai_evaluation_parity": dataclasses.asdict(ai_res),
        "cpa_provenance_statement": provenance
    }
    # Konversi Enums ke value string untuk serialisasi JSON
    report_dict["display_audit"]["device_type"] = display_res.device_type.value
    report_dict["display_audit"]["status"] = display_res.status.value
    report_dict["facilitator_audit"]["facilitator_position"] = fac_res.facilitator_position.value
    report_dict["facilitator_audit"]["status"] = fac_res.status.value
    report_dict["network_audit"]["status"] = net_res.status.value

    return report_dict


def print_cli_summary(report: Dict[str, Any]):
    disp = report["display_audit"]
    fac = report["facilitator_audit"]
    net = report["network_audit"]
    frag = report["score_fragility_analysis"]
    ai = report["ai_evaluation_parity"]

    print("=" * 80)
    print("  ENGINE AUDIT EKUIVALENSI TELE-ASSESSMENT KBIT-2 REVISED (PEARSON / CPA / MULLIGAN)")
    print("=" * 80)
    print(f"Skenario Uji        : {report['scenario'].upper()}")
    print("-" * 80)

    # Display Section
    status_symbol = {"PASS": "[✓ PASS]", "MARGINAL_CAVEAT": "[! CAVEAT]", "CRITICAL_FAIL": "[✗ FAIL]"}
    print(f"1. AUDIT DISPLAY & GEOMETRI RETINA      {status_symbol[disp['status']]}")
    print(f"   - Layar Peserta       : {disp['screen_diagonal_inches']:.1f}\" (Target Pearson: >= 15.0\")")
    print(f"   - Area Stimulus Aktif : {disp['stimulus_diagonal_inches']:.1f}\" (Target Minimal: >= 9.7\")")
    print(f"   - Tipe Perangkat      : {disp['device_type'].upper()} | Fullscreen: {disp['is_fullscreen']}")
    print(f"   - Sudut Visual Retina : {disp['visual_angle_degrees']}° (Rasio: {disp['visual_angle_ratio_vs_standard']}x standar)")
    print(f"   - Acuity Drag Penalty : -{disp['acuity_drag_points']} poin (Distorsi pada Matrices)")
    if disp["violations"]:
        for v in disp["violations"]:
            print(f"     ! Deviasi: {v}")

    print("-" * 80)
    # Facilitator Section
    print(f"2. AUDIT PENGAWASAN & INDEKS CLEVER HANS {status_symbol[fac['status']]}")
    print(f"   - Dual-Camera Setup   : {'YA (Sudut Ganda)' if fac['has_dual_camera'] else 'TIDAK (Pelanggaran)'}")
    print(f"   - Posisi Fasilitator  : {fac['facilitator_position'].replace('_', ' ').title()}")
    print(f"   - Isyarat Verbal/Fisik: {fac['verbal_prompts_count']} verbal, {fac['gestural_cues_count']} gestural")
    print(f"   - Clever Hans Index   : {fac['clever_hans_index']:.3f} / 1.000")
    print(f"   - Potensi Inflasi Skor: +{fac['inflation_points']} poin (Scaffolding tersembunyi)")
    if fac["violations"]:
        for v in fac["violations"]:
            print(f"     ! Deviasi: {v}")

    print("-" * 80)
    # Network Section
    print(f"3. AUDIT JARINGAN & LATENSI             {status_symbol[net['status']]}")
    print(f"   - RTT Latency / Jitter: {net['rtt_latency_ms']:.1f} ms / {net['jitter_ms']:.1f} ms (Loss: {net['packet_loss_pct']:.1f}%)")
    print(f"   - Speeded Task Drag   : -{net['latency_penalty_points']} poin")
    if net["violations"]:
        for v in net["violations"]:
            print(f"     ! Deviasi: {v}")

    print("-" * 80)
    # Score Fragility Section
    print(f"4. ANALISIS KERENTANAN SKOR & AMBANG BATAS DIAGNOSTIK")
    print(f"   - Skor Asli (Observed): IQ {frag['raw_composite_iq']} ({frag['confidence_level']}% CI: [{frag['ci_lower']}, {frag['ci_upper']}])")
    print(f"   - Kategori Asli       : {frag['classification_original']}")
    print(f"   - Net Tele-Distorsi   : {frag['net_tele_distortion_points']:+.2f} poin")
    print(f"   - Skor Terkalibrasi   : IQ {frag['adjusted_true_iq']} ({frag['confidence_level']}% CI: [{frag['adjusted_ci_lower']}, {frag['adjusted_ci_upper']}])")
    print(f"   - Kategori Terkalibrasi: {frag['classification_adjusted']}")
    print(f"   - Vonis Fragilitas    : {frag['fragility_verdict']}")
    if frag["crosses_id_cutoff"]:
        print("   [CRITICAL ALERT] Interval melintasi ambang batas Disabilitas Intelektual (IQ <= 70)!")
    if frag["crosses_gifted_cutoff"]:
        print("   [CRITICAL ALERT] Interval melintasi ambang batas Keberbakatan (IQ >= 130)!")

    print("-" * 80)
    # AI Parity Section
    print(f"5. PARITAS EVALUASI AI & ANALOGI SISTEM (LOCAL FP16 VS QUANTIZED CLOUD API)")
    print(f"   - Overall AI Parity Gap Index : {ai['overall_ai_parity_gap_index']:.3f} / 1.000")
    print(f"   - VLM Patch Loss Analogy      : {ai['vlm_visual_resolution_loss_pct']:.1f}%")
    print(f"   - Prompt Scaffolding Leakage  : {ai['prompt_scaffolding_leakage_pct']:.1f}%")
    print(f"   - Voice Real-Time Jitter Drag : {ai['voice_streaming_jitter_penalty']:.1f}%")
    print(f"   - Quantization Discrepancy Gap: {ai['quantization_fragility_gap']:.1f}%")
    print("=" * 80)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Engine Audit Ekuivalensi Tele-Assessment KBIT-2 Revised & Simulator Paritas Evaluasi AI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh Penggunaan:
  1. Menjalankan skenario standar emas Pearson:
     python3 telepractice_parity_auditor.py --scenario pearson-gold-standard

  2. Menguji skenario laptop kecil di rumah dengan Clever Hans bias:
     python3 telepractice_parity_auditor.py --scenario small-laptop-home

  3. Menguji bencana smartphone:
     python3 telepractice_parity_auditor.py --scenario smartphone-catastrophe --cpa-report

  4. Audit kustom mandiri:
     python3 telepractice_parity_auditor.py --screen 14.0 --device laptop_compact --no-dual-cam --verbal-prompts 2 --composite-iq 72

  5. Ekspor JSON untuk pipeline CI/evaluasi otomatis:
     python3 telepractice_parity_auditor.py --scenario small-laptop-home --json
        """
    )
    parser.add_argument("--scenario", choices=list(PRESET_SCENARIOS.keys()), help="Pilih skenario tolak ukur bawaan")
    parser.add_argument("--screen", type=float, help="Ukuran layar peserta diagonal dalam inci (Pearson min: 15.0)")
    parser.add_argument("--stimulus", type=float, help="Ukuran area stimulus aktif diagonal dalam inci (min: 9.7)")
    parser.add_argument("--device", choices=[d.value for d in DeviceType], help="Tipe perangkat peserta")
    parser.add_argument("--fullscreen", action=argparse.BooleanOptionalAction, default=None, help="Apakah stimulus disajikan dalam mode fullscreen")
    parser.add_argument("--distance", type=float, help="Jarak pandang peserta ke layar dalam cm (default: 50.0)")

    parser.add_argument("--dual-cam", action=argparse.BooleanOptionalAction, default=None, help="Apakah kamera sudut ganda (lateral) digunakan")
    parser.add_argument("--facilitator", choices=[f.value for f in FacilitatorPosition], help="Posisi fasilitator on-site")
    parser.add_argument("--verbal-prompts", type=int, help="Frekuensi prompting/bisikan verbal fasilitator")
    parser.add_argument("--gestural-cues", type=int, help="Frekuensi isyarat gestural fasilitator")

    parser.add_argument("--rtt", type=float, help="Round-trip time latency dalam milidetik (ms)")
    parser.add_argument("--jitter", type=float, help="Jitter jaringan dalam milidetik (ms)")
    parser.add_argument("--packet-loss", type=float, help="Persentase packet loss (0.0 - 100.0)")

    parser.add_argument("--verbal-score", type=float, help="Skor standar Verbal KBIT-2 (M=100, SD=15)")
    parser.add_argument("--nonverbal-score", type=float, help="Skor standar Nonverbal KBIT-2 (M=100, SD=15)")
    parser.add_argument("--composite-iq", type=float, help="Skor standar IQ Composite KBIT-2 (M=100, SD=15)")
    parser.add_argument("--confidence", type=int, choices=[90, 95], default=95, help="Tingkat kepercayaan interval SEM (90 atau 95)")

    parser.add_argument("--cpa-report", action="store_true", help="Cetak draf pernyataan keterbatasan formal CPA 2025")
    parser.add_argument("--json", action="store_true", help="Cetak luaran dalam format JSON murni")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    # Jika tidak ada argumen sama sekali, jalankan skenario default dengan informasi panduan
    if len(sys.argv) == 1:
        args.scenario = "small-laptop-home"
        print("[INFO] Tidak ada argumen diberikan. Menjalankan skenario percontohan: 'small-laptop-home'")
        print("[INFO] Jalankan dengan flag '--help' untuk melihat seluruh opsi CLI.\n")

    report = run_audit(args)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_cli_summary(report)
        if args.cpa_report or report["scenario"] == "smartphone-catastrophe":
            print("\n" + report["cpa_provenance_statement"])


if __name__ == "__main__":
    main()
