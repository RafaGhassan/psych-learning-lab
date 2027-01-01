#!/usr/bin/env python3
"""
rias2_tele_parity_engine.py
===========================
Engine Audit Paritas Tele-Assessment RIAS-2 NU & Simulator Decoupling Evaluasi AI.

Berdasarkan:
1. Studi Ekuivalensi Administrasi Jarak Jauh RIAS-2 (Wright, 2018; N=104 Matched Pairs).
2. Panduan Resmi Administrasi Jarak Jauh RIAS-2/RIST-2 & Webinar QA (PAR, Inc., 2020).
3. Teori Kematangan Atensi Selektif Sukarela (Enns & Brodeur, 1989).
4. Prinsip Psikometri AI: Speeded vs Power Decoupling & Mitigasi Zero-Score Collapse.

Author: psych-learning-lab
Date: 2027-01-01 (WIB)
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, field
from enum import Enum
import json
import math
import sys
from typing import Any, Dict, List, Optional, Tuple


# ============================================================================
# ENUMERASI & KONSTANTA STANDAR PSIKOMETRI & HARDWARE
# ============================================================================

class AuditStatus(str, Enum):
    PASS = "PASS"
    CONDITIONAL = "CONDITIONAL"
    INVALIDATED = "INVALIDATED"
    CRITICAL_FAIL = "CRITICAL_FAIL"


class DeviceType(str, Enum):
    DESKTOP = "desktop"
    LAPTOP = "laptop"
    TABLET_LARGE = "tablet_large"    # >= 11 inci (misal iPad Pro 11"/12.9", Galaxy Tab S)
    TABLET_MINI = "tablet_mini"      # < 11 inci (misal iPad Mini 8.3")
    SMARTPHONE = "smartphone"        # < 7 inci (DILARANG KERAS)


class CameraSetup(str, Enum):
    DUAL_CAMERA_FACE_WORKSPACE = "dual_camera"      # Kamera 1 (wajah/mata) + Kamera 2 (meja/tangan)
    SINGLE_FACE_ONLY = "single_face"                # Hanya wajah
    SINGLE_WORKSPACE_ONLY = "single_workspace"      # Hanya meja
    NO_CAMERA = "no_camera"                         # Tanpa kamera (Batal mutlak)


class ResponseModality(str, Enum):
    DIRECT_DRAWING_ANNOTATION = "drawing_annotation" # Anotasi/coret layar langsung (mouse/stylus)
    DIRECT_MOUSE_TOUCH = "direct_touch"              # Menunjuk langsung via layar sentuh (tablet >=11")
    VERBAL_PROXY_PROHIBITED = "verbal_proxy"         # Peserta menyebutkan nomor/deskripsi lisan (DILARANG)
    FACILITATOR_POINTING = "facilitator_pointing"    # Fasilitator yang menunjuk mewakili anak (DILARANG)


class FacilitatorProtocol(str, Enum):
    SETUP_ONLY_LEFT_ROOM = "setup_only_left_room"    # Ada saat uji coba teknis, keluar saat tes resmi
    PRESENT_SILENT_OBSERVER = "present_silent"       # Ada di dalam ruangan tapi duduk di belakang tanpa suara
    ACTIVE_CUING_PROHIBITED = "active_cuing"         # Memberikan isyarat lisan/gestur (Batal mutlak)
    CONTROLLING_MOUSE = "controlling_mouse"          # Orang tua memegang/mengarahkan mouse anak (Batal mutlak)


# Data Empiris Wright (2018) N=104 Matched Pairs (52 In-Person vs 52 Remote)
WRIGHT_2018_STATS = {
    "CIX": {"in_person": 103.27, "remote": 99.25, "diff": -4.02, "t": 1.432, "p": 0.155, "omega_sq": 0.010, "equivalent": True},
    "CMX": {"in_person": 98.08, "remote": 100.38, "diff": 2.30, "t": -0.820, "p": 0.414, "omega_sq": -0.003, "equivalent": True},
    "VIX": {"in_person": 99.56, "remote": 95.94, "diff": -3.62, "t": 1.138, "p": 0.258, "omega_sq": 0.003, "equivalent": True},
    "NIX": {"in_person": 106.31, "remote": 102.94, "diff": -3.37, "t": 1.335, "p": 0.185, "omega_sq": 0.007, "equivalent": True},
    "SPI": {"in_person": 100.25, "remote": 92.88, "diff": -7.37, "t": 2.152, "p": 0.034, "omega_sq": 0.034, "equivalent": False},
    "SNT": {"in_person": 52.31, "remote": 48.44, "diff": -3.87, "t": 1.881, "p": 0.063, "omega_sq": 0.024, "equivalent": True},
    "SPS": {"in_person": 47.81, "remote": 43.81, "diff": -4.00, "t": 1.689, "p": 0.094, "omega_sq": 0.018, "equivalent": True},
}

# Sub-analisis Usia 7-19 Tahun (N=80) Wright (2018)
WRIGHT_2018_AGE_7_PLUS_STATS = {
    "SNT": {"in_person": 52.83, "remote": 49.50, "diff": -3.33, "t": 1.397, "p": 0.166, "omega_sq": 0.012, "equivalent": True},
    "SPS": {"in_person": 50.40, "remote": 47.93, "diff": -2.47, "t": 1.279, "p": 0.205, "omega_sq": 0.008, "equivalent": True},
    "SPI": {"in_person": 103.12, "remote": 97.70, "diff": -5.42, "t": 1.657, "p": 0.102, "omega_sq": 0.021, "equivalent": True},
}

# Reliabilitas subtes & korelasi inter-subtes untuk perhitungan komposit RIAS-2
SUBTEST_RELIABILITY = {
    "GWH": 0.88, "VRZ": 0.89, "OIO": 0.86, "WHM": 0.85,
    "VRM": 0.87, "NVM": 0.82, "SNT": 0.84, "SPS": 0.83
}


# ============================================================================
# DATACLASSES
# ============================================================================

@dataclass
class HardwareFidelityReport:
    device_type: DeviceType
    screen_diagonal_inches: float
    viewing_distance_cm: float
    visual_angle_degrees: float
    has_dual_camera: bool
    camera_setup: CameraSetup
    response_modality: ResponseModality
    auto_lock_disabled: bool
    status: AuditStatus
    violations: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


@dataclass
class FacilitatorFidelityReport:
    protocol: FacilitatorProtocol
    cues_detected_count: int
    third_party_contamination: bool
    status: AuditStatus
    violations: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)


@dataclass
class ClinicalSubtestScores:
    # T-Scores (Mean = 50, SD = 10)
    gwh: float = 50.0  # Guess What (Verbal Reasoning - Gc)
    vrz: float = 50.0  # Verbal Reasoning (Verbal Reasoning - Gc)
    oio: float = 50.0  # Odd-Item Out (Nonverbal Fluid Reasoning - Gf)
    whm: float = 50.0  # What's Missing (Nonverbal Visual - Gv)
    vrm: float = 50.0  # Verbal Memory (Memory - Short-term)
    nvm: float = 50.0  # Nonverbal Memory (Memory - Visual Recognition)
    snt: Optional[float] = None  # Speeded Naming Task (Optional/Excluded)
    sps: Optional[float] = None  # Speeded Picture Search (Optional/Excluded)


@dataclass
class ClinicalIndexScore:
    name: str
    standard_score: float
    confidence_interval_95: Tuple[float, float]
    percentile: float
    classification: str
    is_tele_valid: bool
    tele_note: str


@dataclass
class ClinicalAuditResult:
    client_id: str
    client_age_years: float
    hardware_report: HardwareFidelityReport
    facilitator_report: FacilitatorFidelityReport
    overall_session_status: AuditStatus
    cix: ClinicalIndexScore
    cmx: ClinicalIndexScore
    vix: ClinicalIndexScore
    nix: ClinicalIndexScore
    spi: Optional[ClinicalIndexScore]
    spi_exclusion_enforced: bool
    developmental_attention_risk: bool
    decision_summary: str
    recommendations: List[str] = field(default_factory=list)


@dataclass
class AIAgentAuditResult:
    model_name: str
    deployment_mode: str  # "cloud_api" vs "local_engine"
    raw_response_time_ms: float
    network_latency_ms: float
    pure_model_thinking_time_ms: float
    semantic_reasoning_accuracy: float  # 0.0 - 100.0%
    syntactic_tool_compliance: float    # 0.0 - 100.0%
    clean_room_proctoring_intact: bool  # True jika bebas kebocoran anotasi apriori
    naive_composite_score: float        # Menghukum latensi jaringan & sintaksis secara serampangan
    decoupled_power_score: float        # Skor murni penalaran kognitif model
    decoupled_efficiency_score: float   # Throughput komputasi murni tanpa network jitter
    decoupled_agentic_score: float      # Skor terbobot tahan banting (85% logika + 15% sintaksis)
    zero_score_collapse_prevented: bool
    single_score_latency_fallacy_detected: bool
    clean_room_violation_notes: List[str] = field(default_factory=list)
    verdict: str = ""


# ============================================================================
# CORE PSYCHOMETRIC & FIDELITY LOGIC
# ============================================================================

class RIAS2TeleParityEngine:
    """Engine Komputasi Paritas Tele-Assessment RIAS-2 & Evaluasi AI."""

    @staticmethod
    def calculate_visual_angle(diagonal_inches: float, distance_cm: float, aspect_ratio: float = 16 / 9) -> float:
        """
        Menghitung sudut visual horizontal layar stimulus (derajat busur).
        Standar minimal PAR mensyaratkan visual angle yang cukup agar detail grafis subtes
        nonverbal (OIO dan WHM) tidak mengalami distorsi resolusi foveal.
        """
        diag_cm = diagonal_inches * 2.54
        # Lebar horizontal layar dari rasio aspek
        width_cm = diag_cm * (aspect_ratio / math.sqrt(aspect_ratio**2 + 1))
        # Sudut visual theta = 2 * arctan(w / (2 * D))
        rad = 2 * math.atan(width_cm / (2 * distance_cm))
        return math.degrees(rad)

    @staticmethod
    def audit_hardware(
        device_type: DeviceType,
        screen_diagonal_inches: float,
        camera_setup: CameraSetup,
        response_modality: ResponseModality,
        auto_lock_disabled: bool,
        viewing_distance_cm: float = 50.0
    ) -> HardwareFidelityReport:
        """Memeriksa kepatuhan infrastruktur perangkat keras terhadap standar PAR (2020)."""
        violations = []
        warnings = []
        status = AuditStatus.PASS

        visual_angle = RIAS2TeleParityEngine.calculate_visual_angle(screen_diagonal_inches, viewing_distance_cm)

        # 1. Aturan Ukuran Layar PAR (2020)
        # Desktop/Laptop >= 15 inci, Tablet standar >= 11 inci.
        # Smartphone dan Mini-tablet (< 11 inci) DILARANG KERAS.
        if device_type == DeviceType.SMARTPHONE:
            violations.append(
                "DILARANG KERAS (PAR 2020): Smartphone tidak diizinkan. "
                "Layar mini mengompresi sudut visual stimulus nonverbal (OIO & WHM) dan merusak fiksasi foveal."
            )
            status = AuditStatus.CRITICAL_FAIL
        elif device_type == DeviceType.TABLET_MINI or screen_diagonal_inches < 11.0:
            violations.append(
                f"PELANGGARAN LAYAR MINIMAL (PAR 2020): Ukuran layar {screen_diagonal_inches:.1f}\" "
                "berada di bawah batas mutlak 11.0 inci untuk tablet atau 15.0 inci untuk komputer desktop/laptop."
            )
            status = AuditStatus.CRITICAL_FAIL
        elif device_type in (DeviceType.DESKTOP, DeviceType.LAPTOP) and screen_diagonal_inches < 14.0:
            warnings.append(
                f"Peringatan Layar: Laptop/Desktop {screen_diagonal_inches:.1f}\" sedikit di bawah rekomendasi ideal 15 inci, "
                "namun dapat diterima jika resolusi >= 1080p dan jarak pandang disesuaikan."
            )
            if status != AuditStatus.CRITICAL_FAIL:
                status = AuditStatus.CONDITIONAL

        # 2. Kamera & Pengawasan Dual-Camera (PAR 2020 / Sisson QA)
        has_dual = (camera_setup == CameraSetup.DUAL_CAMERA_FACE_WORKSPACE)
        if camera_setup == CameraSetup.NO_CAMERA:
            violations.append("PELANGGARAN KRITIS: Tidak ada kamera aktif. Sesi asesmen tanpa proctoring visual batal mutlak.")
            status = AuditStatus.CRITICAL_FAIL
        elif camera_setup in (CameraSetup.SINGLE_FACE_ONLY, CameraSetup.SINGLE_WORKSPACE_ONLY):
            warnings.append(
                "Kamera Tunggal Terdeteksi: PAR mensyaratkan dual-camera (wajah + meja/tangan). "
                "Penguji tidak dapat memverifikasi ketiadaan intervensi fisik tersembunyi pada meja kerja."
            )
            if status not in (AuditStatus.CRITICAL_FAIL, AuditStatus.INVALIDATED):
                status = AuditStatus.CONDITIONAL

        # 3. Moda Respons & Drawing/Annotation Tools
        if response_modality == ResponseModality.VERBAL_PROXY_PROHIBITED:
            violations.append(
                "PELANGGARAN PROSEDURAL BERAT (PAR 2020): Peserta merespons subtes nonverbal (OIO/WHM) "
                "secara lisan ('nomor 3' / 'kiri atas'). Ini mencemari konstruk penalaran visual dengan beban verbal & memori kerja."
            )
            status = AuditStatus.CRITICAL_FAIL
        elif response_modality == ResponseModality.FACILITATOR_POINTING:
            violations.append(
                "PELANGGARAN THIRD-PARTY: Fasilitator menunjuk layar mewakili peserta. Validitas motorik dan kognitif gugur."
            )
            status = AuditStatus.INVALIDATED

        # 4. Pengaturan Layar Auto-Lock
        if not auto_lock_disabled:
            warnings.append("Layar Auto-Lock Masih Aktif: Berisiko memutus stimulus di tengah jalan saat jeda latensi respons.")
            if status == AuditStatus.PASS:
                status = AuditStatus.CONDITIONAL

        return HardwareFidelityReport(
            device_type=device_type,
            screen_diagonal_inches=screen_diagonal_inches,
            viewing_distance_cm=viewing_distance_cm,
            visual_angle_degrees=round(visual_angle, 2),
            has_dual_camera=has_dual,
            camera_setup=camera_setup,
            response_modality=response_modality,
            auto_lock_disabled=auto_lock_disabled,
            status=status,
            violations=violations,
            warnings=warnings
        )

    @staticmethod
    def audit_facilitator(
        protocol: FacilitatorProtocol,
        cues_detected_count: int = 0
    ) -> FacilitatorFidelityReport:
        """Memeriksa protokol fasilitator on-site dan pencegahan kontaminasi pihak ketiga (Anti-Cuing)."""
        violations = []
        notes = []
        status = AuditStatus.PASS

        if protocol == FacilitatorProtocol.CONTROLLING_MOUSE:
            violations.append(
                "KONTAMINASI PIHAK KETIGA PARAH (Clever Hans Effect): Orang tua/fasilitator mengarahkan mouse peserta. "
                "Skor yang diperoleh bukan representasi kemampuan kognitif subjek."
            )
            status = AuditStatus.INVALIDATED
        elif protocol == FacilitatorProtocol.ACTIVE_CUING_PROHIBITED or cues_detected_count > 0:
            violations.append(
                f"PELANGGARAN ANTI-CUING (PAR 2020): Terdeteksi {cues_detected_count} isyarat fisik/verbal dari fasilitator. "
                "Sesi asesmen terkontaminasi dan wajib dibatalkan secara etik-psikometri."
            )
            status = AuditStatus.INVALIDATED
        elif protocol == FacilitatorProtocol.PRESENT_SILENT_OBSERVER:
            notes.append(
                "Fasilitator Tetap Berada di Ruangan: Meskipun hening, PAR merekomendasikan orang tua meninggalkan ruangan "
                "setelah tahap latihan teknis selesai untuk menghindari efek fasilitasi sosial atau tatapan konfirmatori."
            )
            status = AuditStatus.CONDITIONAL
        else:
            notes.append("Protokol Bersih: Fasilitator hanya membantu penyiapan teknis dan segera meninggalkan ruangan.")

        return FacilitatorFidelityReport(
            protocol=protocol,
            cues_detected_count=cues_detected_count,
            third_party_contamination=(status == AuditStatus.INVALIDATED),
            status=status,
            violations=violations,
            notes=notes
        )

    @staticmethod
    def calculate_composite_score(
        subtest_t_scores: List[float],
        r_avg: float = 0.50,
        reliability: float = 0.95
    ) -> Tuple[float, Tuple[float, float], float, str]:
        """
        Menghitung Standard Score indeks (Mean=100, SD=15) dari kumpulan T-Score (Mean=50, SD=10).
        Menghitung Confidence Interval 95% dan Percentile Rank.
        """
        k = len(subtest_t_scores)
        if k == 0:
            return 100.0, (100.0, 100.0), 50.0, "Average"

        sum_t = sum(subtest_t_scores)
        # Varians jumlah: SD_sum = 10 * sqrt(k + 2 * sum(r_ij)) = 10 * sqrt(k * (1 + (k - 1) * r_avg))
        sd_sum = 10.0 * math.sqrt(k * (1.0 + (k - 1) * r_avg))
        z = (sum_t - (k * 50.0)) / sd_sum
        ss = round(100.0 + (15.0 * z), 1)

        # Standard Error of Measurement: SEM = 15 * sqrt(1 - r_xx)
        sem = 15.0 * math.sqrt(max(0.01, 1.0 - reliability))
        ci_lower = round(ss - (1.96 * sem), 1)
        ci_upper = round(ss + (1.96 * sem), 1)

        # Percentile Rank via fungsi error (CDF Gaussian)
        norm_z = (ss - 100.0) / 15.0
        percentile = round(0.5 * (1.0 + math.erf(norm_z / math.sqrt(2.0))) * 100.0, 1)

        # Klasifikasi Kualitatif Standar RIAS-2
        if ss >= 130:
            classification = "Significantly Above Average (Gifted/Very Superior)"
        elif ss >= 120:
            classification = "Moderately Above Average (Superior)"
        elif ss >= 110:
            classification = "Above Average (High Average)"
        elif ss >= 90:
            classification = "Average"
        elif ss >= 80:
            classification = "Below Average (Low Average)"
        elif ss >= 70:
            classification = "Moderately Below Average (Borderline)"
        else:
            classification = "Significantly Below Average (Extremely Low)"

        return ss, (ci_lower, ci_upper), percentile, classification

    @classmethod
    def audit_rias2_clinical_session(
        cls,
        client_id: str,
        client_age_years: float,
        scores: ClinicalSubtestScores,
        hardware_report: HardwareFidelityReport,
        facilitator_report: FacilitatorFidelityReport,
        administer_spi_remotely: bool = False
    ) -> ClinicalAuditResult:
        """Melakukan audit psikometrik holistik untuk sesi tele-assessment RIAS-2 NU."""

        # 1. Tentukan Status Sesi Keseluruhan
        if (hardware_report.status in (AuditStatus.CRITICAL_FAIL, AuditStatus.INVALIDATED) or
                facilitator_report.status == AuditStatus.INVALIDATED):
            session_status = AuditStatus.INVALIDATED
        elif (hardware_report.status == AuditStatus.CONDITIONAL or
              facilitator_report.status == AuditStatus.CONDITIONAL):
            session_status = AuditStatus.CONDITIONAL
        else:
            session_status = AuditStatus.PASS

        is_tele_valid = (session_status != AuditStatus.INVALIDATED)

        # 2. Hitung Indeks Inti: VIX, NIX, CIX, CMX
        # VIX: GWH + VRZ (r=0.55, rel=0.94)
        vix_ss, vix_ci, vix_pct, vix_cls = cls.calculate_composite_score(
            [scores.gwh, scores.vrz], r_avg=0.55, reliability=0.94
        )
        vix_note = "Ekuivalensi Tele-Assessment Kokoh (Wright 2018: t=1.138, p=.258, ω²=.003). Norma cetak sah digunakan."
        vix = ClinicalIndexScore("Verbal Intelligence Index (VIX)", vix_ss, vix_ci, vix_pct, vix_cls, is_tele_valid, vix_note)

        # NIX: OIO + WHM (r=0.50, rel=0.92)
        nix_ss, nix_ci, nix_pct, nix_cls = cls.calculate_composite_score(
            [scores.oio, scores.whm], r_avg=0.50, reliability=0.92
        )
        nix_note = "Ekuivalensi Tele-Assessment Kokoh (Wright 2018: t=1.335, p=.185, ω²=.007). Mengandalkan Drawing Tools."
        nix = ClinicalIndexScore("Nonverbal Intelligence Index (NIX)", nix_ss, nix_ci, nix_pct, nix_cls, is_tele_valid, nix_note)

        # CIX: GWH + VRZ + OIO + WHM (r_avg=0.48, rel=0.96)
        cix_ss, cix_ci, cix_pct, cix_cls = cls.calculate_composite_score(
            [scores.gwh, scores.vrz, scores.oio, scores.whm], r_avg=0.48, reliability=0.96
        )
        cix_note = (
            "Indeks Inteligensi Komposit Inti (CIX): EKUIVALEN PENUH (Wright 2018: t=1.432, p=.155, ω²=.010). "
            "Estimasi faktor g terbukti tangguh terhadap modalitas telekonferensi jika protokol hardware ditaati."
        )
        cix = ClinicalIndexScore("Composite Intelligence Index (CIX)", cix_ss, cix_ci, cix_pct, cix_cls, is_tele_valid, cix_note)

        # CMX: VRM + NVM (r=0.45, rel=0.91)
        cmx_ss, cmx_ci, cmx_pct, cmx_cls = cls.calculate_composite_score(
            [scores.vrm, scores.nvm], r_avg=0.45, reliability=0.91
        )
        cmx_note = (
            "Indeks Memori Komposit (CMX): EKUIVALEN PENUH (Wright 2018: t=-0.820, p=.414, ω²=-.003). "
            "Kapasitas memori jangka pendek auditori & rekognisi visual stabil lintas format."
        )
        cmx = ClinicalIndexScore("Composite Memory Index (CMX)", cmx_ss, cmx_ci, cmx_pct, cmx_cls, is_tele_valid, cmx_note)

        # 3. Analisis Anomali Speeded Processing Index (SPI) & Usia
        spi = None
        dev_risk = (client_age_years < 7.0)
        spi_exclusion_enforced = True
        recommendations = []

        if administer_spi_remotely and scores.snt is not None and scores.sps is not None:
            raw_spi_ss, raw_spi_ci, raw_spi_pct, raw_spi_cls = cls.calculate_composite_score(
                [scores.snt, scores.sps], r_avg=0.42, reliability=0.90
            )

            # SPI TIDAK VALID UNTUK TELE-ASSESSMENT RESMI (PAR 2020)
            spi_tele_valid = False
            spi_note = (
                f"ANOMALI GAGAL EKUIVALENSI (Wright 2018: Drop 7.37 Poin Standar, p=.034, ω²=.034). "
                f"Skor mentah = {raw_spi_ss}. PAR (2020) MENGEKSKLUSI SPI DARI LAPORAN RESMI REMOTE."
            )
            if dev_risk:
                spi_note += (
                    " [RISIKO ATENSI USIA DINI TINGGI]: Usia < 7 tahun memiliki atensi selektif sukarela yang belum matang "
                    "(Enns & Brodeur, 1989), terdistorsi oleh layar video sebagai distraktor perifer."
                )

            spi = ClinicalIndexScore("Speeded Processing Index (SPI)", raw_spi_ss, raw_spi_ci, raw_spi_pct, raw_spi_cls, spi_tele_valid, spi_note)
            recommendations.append(
                "EKSLUSI RESMI SPI: Hapus skor SPI dari laporan diagnostik akhir klinis. Jangan mendiagnosis defisit pemrosesan "
                "atau ADHD berdasarkan skor SPI tele-assessment, karena penurunannya diakibatkan efek medium/latensi."
            )
        else:
            recommendations.append("KEPATUHAN PAR TERCAPAI: SPI dikecualikan dari baterai remote sesuai pedoman PAR (2020).")

        # Keputusan Rekomendasi Tambahan
        if session_status == AuditStatus.INVALIDATED:
            decision_summary = (
                "SESI ASESMEN DIBATALKAN (INVALIDATED): Terjadi pelanggaran berat terhadap standar tele-assessment "
                "(hardware tidak sesuai standar atau kontaminasi fasilitator pihak ketiga). "
                "Skor tidak dapat dilaporkan untuk keputusan klinis atau pendidikan."
            )
            recommendations.append("Lakukan re-evaluasi secara tatap muka (in-person) atau ulangi sesi remote dengan proctoring dual-camera yang ketat.")
        elif session_status == AuditStatus.CONDITIONAL:
            decision_summary = (
                "SESI ASESMEN BERSYARAT (CONDITIONAL): Skor CIX dan CMX dapat diinterpretasikan dengan catatan "
                "kehati-hatian metodologis terkait kondisi lingkungan/kamera tunggal."
            )
            recommendations.append("Sertakan klausul disclaimer dalam laporan psikologis resmi mengenai kondisi administrasi jarak jauh.")
        else:
            decision_summary = (
                "SESI ASESMEN VALID & MEMENUHI STANDAR PAR (PASS): Seluruh protokol hardware, software, dan lingkungan ditaati. "
                "Skor CIX dan CMX memiliki ekuivalensi psikometrik penuh dengan norma standardisasi tatap muka."
            )
            recommendations.append("Skor CIX dan CMX dapat dipertukarkan langsung dengan norma tatap muka tanpa penyesuaian arbitrer.")

        return ClinicalAuditResult(
            client_id=client_id,
            client_age_years=client_age_years,
            hardware_report=hardware_report,
            facilitator_report=facilitator_report,
            overall_session_status=session_status,
            cix=cix,
            cmx=cmx,
            vix=vix,
            nix=nix,
            spi=spi,
            spi_exclusion_enforced=spi_exclusion_enforced,
            developmental_attention_risk=dev_risk,
            decision_summary=decision_summary,
            recommendations=recommendations
        )

    # ========================================================================
    # AI BENCHMARKING & AGENTIC DECOUPLING ENGINE
    # ========================================================================

    @staticmethod
    def audit_ai_benchmark(
        model_name: str,
        deployment_mode: str,
        raw_response_time_ms: float,
        network_latency_ms: float,
        semantic_reasoning_accuracy: float,
        syntactic_tool_compliance: float,
        clean_room_proctoring_intact: bool
    ) -> AIAgentAuditResult:
        """
        Menerapkan prinsip paritas tele-assessment RIAS-2 pada evaluasi model AI / Agen Otonom:
        1. Decoupling Speeded (Network Latency) vs Power (Logical Reasoning).
        2. Mitigasi Modality Friction (Syntactic Schema Error vs Semantic Logic) untuk mencegah Zero-Score Collapse.
        3. Double-Blind Clean Room Proctoring untuk mencegah Third-Party / Anchoring Bias pada LLM-as-a-Judge.
        """
        pure_model_thinking_time_ms = max(0.0, raw_response_time_ms - network_latency_ms)

        # 1. Deteksi "Single-Score Latency Fallacy"
        # Naive benchmark: Mengurangi skor logika akibat latensi total (termasuk jaringan cloud internet)
        latency_penalty_ratio = min(0.60, (raw_response_time_ms / 5000.0) * 0.40)
        # Jika sintaksis salah (misal trailing comma JSON), sistem naif langsung mematikan skor menjadi 0
        syntax_multiplier = 1.0 if syntactic_tool_compliance >= 99.0 else (syntactic_tool_compliance / 100.0)**2
        naive_composite_score = round(semantic_reasoning_accuracy * (1.0 - latency_penalty_ratio) * syntax_multiplier, 2)

        single_score_latency_fallacy_detected = (network_latency_ms > 300.0 and latency_penalty_ratio > 0.15)

        # 2. Perhitungan Psikometrik Decoupled (Terpisah Bersih)
        # a. Skor Daya Nalar Murni (Power Metric): Kebenaran logika tanpa diskriminasi koneksi internet
        decoupled_power_score = round(semantic_reasoning_accuracy, 2)

        # b. Skor Efisiensi Komputasi Model (Hanya berdasarkan inference time lokal / token rate murni)
        # Tolok ukur: 500ms atau kurang = 100%, 3000ms = 40%
        decoupled_efficiency_score = round(max(0.0, min(100.0, 100.0 - (pure_model_thinking_time_ms / 30.0))), 2)

        # c. Skor Agen Tahan Banting (Decoupled Agentic Robustness):
        # 85% Semantik Logika + 15% Kepatuhan Sintaksis (Mencegah Zero-Score Collapse)
        decoupled_agentic_score = round(
            (0.85 * semantic_reasoning_accuracy) + (0.15 * syntactic_tool_compliance), 2
        )

        zero_score_collapse_prevented = (syntactic_tool_compliance < 90.0 and semantic_reasoning_accuracy > 70.0 and naive_composite_score < 40.0)

        # 3. Clean-Room Audit pada LLM-as-a-Judge
        clean_room_notes = []
        if not clean_room_proctoring_intact:
            clean_room_notes.append(
                "KONTAMINASI EVALUATOR TERDETEKSI (Third-Party Cuing Leakage): Prompt sistem evaluator berisi opini annotator "
                "terdahulu. Memicu Anchoring Bias dan Sycophancy pada model hakim. Hasil benchmark dianulir."
            )
            verdict = "BENCHMARK INVALID: Pelanggaran Double-Blind Clean Room pada LLM Judge."
        elif zero_score_collapse_prevented:
            verdict = (
                f"BERHASIL MENCEGAH ZERO-SCORE COLLAPSE: Model memiliki penalaran semantik tinggi ({semantic_reasoning_accuracy:.1f}%), "
                f"namun terhukum menjadi {naive_composite_score:.1f}% pada evaluasi naif akibat friksi sintaksis skema. "
                f"Skor psikometrik terpisah yang adil = {decoupled_agentic_score:.1f}%."
            )
        elif single_score_latency_fallacy_detected:
            verdict = (
                f"SINGLE-SCORE LATENCY FALLACY TERATASI: Latensi jaringan cloud ({network_latency_ms:.0f} ms) berhasil "
                f"diisolasi dari waktu komputasi murni model ({pure_model_thinking_time_ms:.0f} ms). Kapasitas penalaran = {decoupled_power_score:.1f}%."
            )
        else:
            verdict = f"EVALUASI PARITAS OPTIMAL: Model menunjukkan performa penalaran kuat ({decoupled_power_score:.1f}%) dengan throughput efisien."

        return AIAgentAuditResult(
            model_name=model_name,
            deployment_mode=deployment_mode,
            raw_response_time_ms=raw_response_time_ms,
            network_latency_ms=network_latency_ms,
            pure_model_thinking_time_ms=pure_model_thinking_time_ms,
            semantic_reasoning_accuracy=semantic_reasoning_accuracy,
            syntactic_tool_compliance=syntactic_tool_compliance,
            clean_room_proctoring_intact=clean_room_proctoring_intact,
            naive_composite_score=naive_composite_score,
            decoupled_power_score=decoupled_power_score,
            decoupled_efficiency_score=decoupled_efficiency_score,
            decoupled_agentic_score=decoupled_agentic_score,
            zero_score_collapse_prevented=zero_score_collapse_prevented,
            single_score_latency_fallacy_detected=single_score_latency_fallacy_detected,
            clean_room_violation_notes=clean_room_notes,
            verdict=verdict
        )


# ============================================================================
# PRESET SCENARIOS FOR CLI & TESTING
# ============================================================================

PRESET_SCENARIOS = {
    "compliant_pediatric": {
        "description": "Sesi Remaja Usia 14 Tahun Sesuai Standar PAR (Laptop 15.6\", Dual-Camera, Drawing Tools, SPI Dikecualikan)",
        "type": "clinical",
        "client_id": "CLI-PAR-01-ADOLESCENT",
        "age": 14.0,
        "device": DeviceType.LAPTOP,
        "screen_size": 15.6,
        "camera": CameraSetup.DUAL_CAMERA_FACE_WORKSPACE,
        "modality": ResponseModality.DIRECT_DRAWING_ANNOTATION,
        "auto_lock": True,
        "facilitator": FacilitatorProtocol.SETUP_ONLY_LEFT_ROOM,
        "cues": 0,
        "scores": ClinicalSubtestScores(gwh=58, vrz=54, oio=52, whm=56, vrm=50, nvm=55),
        "administer_spi": False
    },
    "smartphone_invalidated": {
        "description": "Sesi Anak Usia 6 Tahun Batal Mutlak (Smartphone 6.1\", Kamera Tunggal, Respons Lisan, Orang Tua Cuing)",
        "type": "clinical",
        "client_id": "CLI-FAIL-02-SMARTPHONE",
        "age": 6.0,
        "device": DeviceType.SMARTPHONE,
        "screen_size": 6.1,
        "camera": CameraSetup.SINGLE_FACE_ONLY,
        "modality": ResponseModality.VERBAL_PROXY_PROHIBITED,
        "auto_lock": False,
        "facilitator": FacilitatorProtocol.ACTIVE_CUING_PROHIBITED,
        "cues": 5,
        "scores": ClinicalSubtestScores(gwh=48, vrz=46, oio=42, whm=40, vrm=45, nvm=47),
        "administer_spi": False
    },
    "spi_early_childhood_anomaly": {
        "description": "Sesi Anak Usia 5 Tahun Mengalami SPI Anomaly Drop (Hardware Patuh tapi SPI Tetap Diuji & Dikenai Penurunan Skor)",
        "type": "clinical",
        "client_id": "CLI-SPI-03-EARLY-CHILD",
        "age": 5.5,
        "device": DeviceType.TABLET_LARGE,
        "screen_size": 11.0,
        "camera": CameraSetup.DUAL_CAMERA_FACE_WORKSPACE,
        "modality": ResponseModality.DIRECT_DRAWING_ANNOTATION,
        "auto_lock": True,
        "facilitator": FacilitatorProtocol.SETUP_ONLY_LEFT_ROOM,
        "cues": 0,
        "scores": ClinicalSubtestScores(gwh=52, vrz=50, oio=51, whm=53, vrm=49, nvm=52, snt=41, sps=40),
        "administer_spi": True
    },
    "ai_cloud_agent_decoupling": {
        "description": "Evaluasi Agen AI Cloud Mengalami Latensi Jaringan 1800ms & Minor JSON Trailing Comma (Decoupling vs Zero-Score Collapse)",
        "type": "ai",
        "model_name": "Claude-3.5-Sonnet-or-Gemini-2.0-Flash-Cloud",
        "deployment": "cloud_api",
        "raw_response_time": 2400.0,
        "network_latency": 1800.0,
        "semantic_accuracy": 96.0,
        "syntactic_compliance": 82.0,
        "clean_room": True
    },
    "ai_clean_room_violation": {
        "description": "Evaluasi LLM-as-a-Judge Terkontaminasi Bocoran Opini Annotator (Third-Party Bias Injected)",
        "type": "ai",
        "model_name": "GPT-4o-Judge-Annotator-Leaked",
        "deployment": "cloud_api",
        "raw_response_time": 800.0,
        "network_latency": 150.0,
        "semantic_accuracy": 88.0,
        "syntactic_compliance": 100.0,
        "clean_room": False
    }
}


# ============================================================================
# CLI PRESENTATION & RUNNERS
# ============================================================================

def format_badge(status: AuditStatus) -> str:
    color_map = {
        AuditStatus.PASS: "\033[92m[✓ PASS: MEMENUHI STANDAR PAR]\033[0m",
        AuditStatus.CONDITIONAL: "\033[93m[⚠ CONDITIONAL: BERSYARAT]\033[0m",
        AuditStatus.INVALIDATED: "\033[91m[✗ INVALIDATED: BATAL MUTLAK]\033[0m",
        AuditStatus.CRITICAL_FAIL: "\033[91m[☠ CRITICAL FAIL: PELANGGARAN BERAT]\033[0m",
    }
    return color_map.get(status, f"[{status.value}]")


def print_clinical_result(res: ClinicalAuditResult) -> None:
    print("\n" + "=" * 80)
    print("  LAPORAN AUDIT PARITAS TELE-ASSESSMENT RIAS-2 NU (PAR, 2020; WRIGHT, 2018)")
    print("=" * 80)
    print(f"  ID Klien            : {res.client_id}")
    print(f"  Usia Klien          : {res.client_age_years:.1f} Tahun (Risiko Atensi Usia Dini: {'YA (<7 Thn)' if res.developmental_attention_risk else 'TIDAK (≥7 Thn)'})")
    print(f"  Status Sesi Final   : {format_badge(res.overall_session_status)}")
    print("-" * 80)

    print("  1. AUDIT FIDELITAS HARDWARE & DISPLAY:")
    hw = res.hardware_report
    print(f"     • Tipe Perangkat    : {hw.device_type.value.upper()} ({hw.screen_diagonal_inches:.1f} Inci)")
    print(f"     • Sudut Visual Layar: {hw.visual_angle_degrees:.1f}° busur (Jarak pandang {hw.viewing_distance_cm:.0f} cm)")
    print(f"     • Setup Kamera      : {hw.camera_setup.value.upper()} (Dual-Camera: {'AKTIF' if hw.has_dual_camera else 'TIDAK'})")
    print(f"     • Moda Respons      : {hw.response_modality.value.upper()}")
    print(f"     • Status Hardware   : {format_badge(hw.status)}")
    if hw.violations:
        for v in hw.violations:
            print(f"       \033[91m[!] Pelanggaran: {v}\033[0m")
    if hw.warnings:
        for w in hw.warnings:
            print(f"       \033[93m[*] Peringatan: {w}\033[0m")

    print("\n  2. AUDIT FASILITATOR & PENCEGAHAN THIRD-PARTY CUING (CLEVER HANS):")
    fc = res.facilitator_report
    print(f"     • Protokol Fasilitator : {fc.protocol.value.upper()}")
    print(f"     • Isyarat Terdeteksi   : {fc.cues_detected_count} insiden")
    print(f"     • Status Kontaminasi   : {'TERKONTAMINASI' if fc.third_party_contamination else 'BERSIH'}")
    print(f"     • Status Fasilitator   : {format_badge(fc.status)}")
    if fc.violations:
        for v in fc.violations:
            print(f"       \033[91m[!] Pelanggaran: {v}\033[0m")

    print("\n  3. SKOR INDEKS PSIKOMETRIK & STATUS PARITAS:")
    indices = [res.vix, res.nix, res.cix, res.cmx]
    if res.spi:
        indices.append(res.spi)

    header = f"     {'Indeks':<35} | {'Skor':<6} | {'95% CI':<12} | {'Persentil':<10} | {'Klasifikasi':<25}"
    print(header)
    print("     " + "-" * 95)
    for idx in indices:
        ci_str = f"{idx.confidence_interval_95[0]}-{idx.confidence_interval_95[1]}"
        valid_tag = " [VALID]" if idx.is_tele_valid else " \033[91m[TIDAK VALID / EXCLUDED]\033[0m"
        print(f"     {idx.name:<35} | {idx.standard_score:<6.1f} | {ci_str:<12} | {idx.percentile:<10.1f} | {idx.classification:<25}{valid_tag}")

    print("\n  4. CATATAN & REKOMENDASI KLINIS:")
    print(f"     Ringkasan: {res.decision_summary}")
    for r in res.recommendations:
        print(f"     • {r}")
    print("=" * 80 + "\n")


def print_ai_result(res: AIAgentAuditResult) -> None:
    print("\n" + "=" * 80)
    print("  SIMULATOR PARITAS & MODALITY NOISE DECOUPLING EVALUASI AI (RIAS-2 PARALEL)")
    print("=" * 80)
    print(f"  Model               : {res.model_name} (Mode: {res.deployment_mode.upper()})")
    print(f"  Clean-Room Status   : {'INSPECTED CLEAN (Double-Blind)' if res.clean_room_proctoring_intact else '\033[91mVIOLATION (Annotator Leaked)\033[0m'}")
    print("-" * 80)
    print("  1. ISOLASI LATENSI JARINGAN VS MODEL THINKING TIME:")
    print(f"     • Waktu Respons Total : {res.raw_response_time_ms:.1f} ms")
    print(f"     • Latensi Jaringan/RTT: {res.network_latency_ms:.1f} ms ({(res.network_latency_ms / res.raw_response_time_ms * 100):.1f}% dari total)")
    print(f"     • Thinking Time Murni : {res.pure_model_thinking_time_ms:.1f} ms (Inference Engine Lokal)")

    print("\n  2. DEKOMPOSISI PERFORMA (POWER VS MODALITY FRICTION):")
    print(f"     • Akurasi Penalaran Logika (Power)   : {res.semantic_reasoning_accuracy:.1f}%")
    print(f"     • Kepatuhan Format Skema (Syntactic) : {res.syntactic_tool_compliance:.1f}%")
    print(f"     • Naive Composite Score (Tradisional): \033[91m{res.naive_composite_score:.1f}%\033[0m (Terkikis Jaringan & Sintaksis)")
    print(f"     • Decoupled Power Score (Murni Nalar): \033[92m{res.decoupled_power_score:.1f}%\033[0m")
    print(f"     • Decoupled Robust Score (Tahan Banting): \033[94m{res.decoupled_agentic_score:.1f}%\033[0m")

    print("\n  3. VERIFIKASI PATOLOGI BENCHMARK:")
    print(f"     • Single-Score Latency Fallacy : {'\033[93mTERDETEKSI & DIAMBIL ALIH\033[0m' if res.single_score_latency_fallacy_detected else 'TIDAK TERDETEKSI'}")
    print(f"     • Zero-Score Collapse Tercegah : {'\033[92mYA (Logika Model Diselamatkan)\033[0m' if res.zero_score_collapse_prevented else 'TIDAK RELEVAN'}")
    if res.clean_room_violation_notes:
        for n in res.clean_room_violation_notes:
            print(f"     \033[91m[!] {n}\033[0m")

    print(f"\n  Vonis: {res.verdict}")
    print("=" * 80 + "\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Engine Audit Paritas Tele-Assessment RIAS-2 NU & Simulator Decoupling Evaluasi AI.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh Penggunaan:
  1. Jalankan semua demo preset:
     python3 rias2_tele_parity_engine.py demo

  2. Audit sesi klinis anak usia 12 tahun (format JSON):
     python3 rias2_tele_parity_engine.py audit-clinical --client-id P-102 --age 12 --device laptop --screen-size 15.6 --camera dual_camera --modality drawing_annotation --json

  3. Audit evaluasi Agen LLM cloud:
     python3 rias2_tele_parity_engine.py audit-ai --model-name "GPT-4o-Cloud" --raw-ms 2100 --network-ms 1600 --semantic-acc 94 --syntax-acc 85
        """
    )

    subparsers = parser.add_subparsers(dest="subcommand", help="Perintah yang tersedia")

    # Subcommand: demo
    parser_demo = subparsers.add_parser("demo", help="Jalankan seluruh skenario preset bawaan")
    parser_demo.add_argument("--json", action="store_true", help="Keluarkan hasil dalam format JSON")

    # Subcommand: audit-clinical
    parser_clin = subparsers.add_parser("audit-clinical", help="Audit sesi klinis tele-assessment RIAS-2")
    parser_clin.add_argument("--client-id", type=str, default="CLIENT-001", help="ID Anonim Klien")
    parser_clin.add_argument("--age", type=float, required=True, help="Usia klien dalam tahun (misal: 6.5 atau 14)")
    parser_clin.add_argument("--device", type=str, choices=[d.value for d in DeviceType], default="laptop", help="Tipe perangkat klien")
    parser_clin.add_argument("--screen-size", type=float, default=15.6, help="Ukuran diagonal layar dalam inci")
    parser_clin.add_argument("--camera", type=str, choices=[c.value for c in CameraSetup], default="dual_camera", help="Setup kamera")
    parser_clin.add_argument("--modality", type=str, choices=[m.value for m in ResponseModality], default="drawing_annotation", help="Moda respons stimulus")
    parser_clin.add_argument("--auto-lock-off", action="store_true", default=True, help="Apakah screen auto-lock dimatikan")
    parser_clin.add_argument("--facilitator", type=str, choices=[f.value for f in FacilitatorProtocol], default="setup_only_left_room", help="Protokol fasilitator")
    parser_clin.add_argument("--cues", type=int, default=0, help="Jumlah intervensi cuing fasilitator yang teramati")
    # Subtest T-Scores
    parser_clin.add_argument("--gwh", type=float, default=50.0, help="Guess What T-Score")
    parser_clin.add_argument("--vrz", type=float, default=50.0, help="Verbal Reasoning T-Score")
    parser_clin.add_argument("--oio", type=float, default=50.0, help="Odd-Item Out T-Score")
    parser_clin.add_argument("--whm", type=float, default=50.0, help="What's Missing T-Score")
    parser_clin.add_argument("--vrm", type=float, default=50.0, help="Verbal Memory T-Score")
    parser_clin.add_argument("--nvm", type=float, default=50.0, help="Nonverbal Memory T-Score")
    parser_clin.add_argument("--snt", type=float, default=None, help="Speeded Naming Task T-Score")
    parser_clin.add_argument("--sps", type=float, default=None, help="Speeded Picture Search T-Score")
    parser_clin.add_argument("--administer-spi", action="store_true", help="Apakah subtes SPI diuji secara remote")
    parser_clin.add_argument("--json", action="store_true", help="Keluarkan luaran dalam format JSON")

    # Subcommand: audit-ai
    parser_ai = subparsers.add_parser("audit-ai", help="Audit decoupling evaluasi model AI / Agen")
    parser_ai.add_argument("--model-name", type=str, default="Candidate-LLM-v1", help="Nama model atau agen")
    parser_ai.add_argument("--deployment", type=str, choices=["cloud_api", "local_engine"], default="cloud_api", help="Mode deployment")
    parser_ai.add_argument("--raw-ms", type=float, default=2000.0, help="Waktu respons total (ms)")
    parser_ai.add_argument("--network-ms", type=float, default=1500.0, help="Estimasi latensi jaringan (ms)")
    parser_ai.add_argument("--semantic-acc", type=float, default=95.0, help="Akurasi penalaran semantik (0-100%)")
    parser_ai.add_argument("--syntax-acc", type=float, default=80.0, help="Kepatuhan format sintaksis/skema (0-100%)")
    parser_ai.add_argument("--leaked-notes", action="store_true", help="Tandai jika prompt evaluator membocorkan opini annotator terdahulu")
    parser_ai.add_argument("--json", action="store_true", help="Keluarkan luaran dalam format JSON")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.subcommand or args.subcommand == "demo":
        results = {}
        for key, p in PRESET_SCENARIOS.items():
            if p["type"] == "clinical":
                hw_rep = RIAS2TeleParityEngine.audit_hardware(
                    device_type=p["device"],
                    screen_diagonal_inches=p["screen_size"],
                    camera_setup=p["camera"],
                    response_modality=p["modality"],
                    auto_lock_disabled=p["auto_lock"]
                )
                fc_rep = RIAS2TeleParityEngine.audit_facilitator(
                    protocol=p["facilitator"],
                    cues_detected_count=p["cues"]
                )
                res = RIAS2TeleParityEngine.audit_rias2_clinical_session(
                    client_id=p["client_id"],
                    client_age_years=p["age"],
                    scores=p["scores"],
                    hardware_report=hw_rep,
                    facilitator_report=fc_rep,
                    administer_spi_remotely=p["administer_spi"]
                )
                if getattr(args, "json", False):
                    results[key] = asdict(res)
                else:
                    print(f"\n>>> [DEMO PRESET: {key.upper()}] - {p['description']}")
                    print_clinical_result(res)
            elif p["type"] == "ai":
                res = RIAS2TeleParityEngine.audit_ai_benchmark(
                    model_name=p["model_name"],
                    deployment_mode=p["deployment"],
                    raw_response_time_ms=p["raw_response_time"],
                    network_latency_ms=p["network_latency"],
                    semantic_reasoning_accuracy=p["semantic_accuracy"],
                    syntactic_tool_compliance=p.get("syntactic_compliance", p.get("syntax_acc", 100.0)),
                    clean_room_proctoring_intact=(not p.get("clean_room") is False)
                )
                if getattr(args, "json", False):
                    results[key] = asdict(res)
                else:
                    print(f"\n>>> [DEMO PRESET: {key.upper()}] - {p['description']}")
                    print_ai_result(res)

        if getattr(args, "json", False):
            print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0

    elif args.subcommand == "audit-clinical":
        device_enum = DeviceType(args.device)
        camera_enum = CameraSetup(args.camera)
        modality_enum = ResponseModality(args.modality)
        facilitator_enum = FacilitatorProtocol(args.facilitator)

        hw_rep = RIAS2TeleParityEngine.audit_hardware(
            device_type=device_enum,
            screen_diagonal_inches=args.screen_size,
            camera_setup=camera_enum,
            response_modality=modality_enum,
            auto_lock_disabled=args.auto_lock_off
        )
        fc_rep = RIAS2TeleParityEngine.audit_facilitator(
            protocol=facilitator_enum,
            cues_detected_count=args.cues
        )
        scores = ClinicalSubtestScores(
            gwh=args.gwh, vrz=args.vrz, oio=args.oio, whm=args.whm,
            vrm=args.vrm, nvm=args.nvm, snt=args.snt, sps=args.sps
        )
        res = RIAS2TeleParityEngine.audit_rias2_clinical_session(
            client_id=args.client_id,
            client_age_years=args.age,
            scores=scores,
            hardware_report=hw_rep,
            facilitator_report=fc_rep,
            administer_spi_remotely=args.administer_spi
        )
        if args.json:
            print(json.dumps(asdict(res), indent=2, ensure_ascii=False))
        else:
            print_clinical_result(res)
        return 0

    elif args.subcommand == "audit-ai":
        res = RIAS2TeleParityEngine.audit_ai_benchmark(
            model_name=args.model_name,
            deployment_mode=args.deployment,
            raw_response_time_ms=args.raw_ms,
            network_latency_ms=args.network_ms,
            semantic_reasoning_accuracy=args.semantic_acc,
            syntactic_tool_compliance=args.syntax_acc,
            clean_room_proctoring_intact=(not args.leaked_notes)
        )
        if args.json:
            print(json.dumps(asdict(res), indent=2, ensure_ascii=False))
        else:
            print_ai_result(res)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
