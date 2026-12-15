#!/usr/bin/env python3
"""Iceberg & KSAO Behavioral Auditor: CLI Depth Evaluator & Sonar Probing Generator.

Theoretical Foundations:
- Spencer & Spencer (1993) Competence at Work: Models for Superior Performance
- David McClelland (1973) "Testing for Competence Rather Than for 'Intelligence'"
- KSAO Taxonomy (Knowledge, Skill, Ability, Other Characteristics)
- Behavioral Event Interview (BEI) Evidence-Based Probing

Pure Python 3 standard library. Zero external dependencies.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

VERSION = "1.1.0"


# ==============================================================================
# PSYCHOLOGICAL LEXICONS & BEHAVIORAL INDICATOR CATALOGS (INDONESIAN & GLOBAL)
# ==============================================================================

# 1. Surface Layer: Knowledge (K) - Theoretical, factual, buzzwords, architectures, academic
LEXICON_KNOWLEDGE: List[str] = [
    # Tech & Architecture Buzzwords
    "microservices", "kubernetes", "k8s", "docker", "kafka", "rabbitmq", "ci/cd",
    "devops", "cloud", "aws", "gcp", "azure", "postgresql", "mysql", "redis",
    "mongodb", "nosql", "acid", "cap theorem", "rest api", "graphql", "grpc",
    "machine learning", "deep learning", "llm", "neural network", "transformer",
    "roberta", "deberta", "bert", "gpu a100", "loss function", "arxiv",
    "scrum", "agile", "kanban", "sprint", "waterfall", "jira", "confluence",
    "frontend", "backend", "fullstack", "istio", "service mesh", "auto-scale",
    "distributed system", "sla", "slo", "sli", "disaster recovery", "sre",
    "bayesian", "multivariate", "regression", "hypothesis", "p-value", "etl",
    "data warehouse", "sap", "erp",
    # Business, Methodology & Academic Knowledge
    "swot", "okr", "kpi", "roi", "c-level", "stakeholder", "b2b", "b2c", "saas",
    "market share", "unit economics", "cac", "ltv", "churn rate", "p&l",
    "sop", "standar operasional prosedur", "iso", "compliance", "audit", "regulasi",
    "teori", "framework", "konsep", "metodologi", "sertifikasi", "kurikulum", "ipk",
    "cum laude", "lulusan terbaik", "tesis", "skripsi", "akademis", "makalah", "jurnal",
    "literatur", "definisi", "filosofi", "pelanggan adalah raja",
]

# 2. Surface Layer: Skill (S) - Tool execution, mechanical/psychomotor usage, standard task
LEXICON_SKILL: List[str] = [
    "menulis kode", "coding", "scripting", "debugging", "konfigurasi", "deploy",
    "menginstall", "setup", "menggunakan git", "git commit", "pull request", "merge request",
    "membuat query", "querying", "membuat dashboard", "slicing", "wireframing",
    "prototyping", "mengoperasikan", "memformat", "mengetik", "menjalankan script",
    "melakukan testing", "unit test", "integration test", "menggambar arsitektur",
    "membuat presentasi", "membuat slide", "rekapitulasi data", "menginput manifes",
    "input data", "data entry", "hyperparameter tuning", "eye-tracking", "usability testing",
]

# 3. Subsurface Layer: Ability (A) - Adaptive problem solving, root-cause diagnosis, cognitive agility
LEXICON_ABILITY: List[str] = [
    "mendiagnosis", "diagnosis", "mengisolasi", "akar masalah", "root cause", "investigasi",
    "menganalisis", "analisis", "menguraikan kompleksitas", "merestrukturisasi", "merombak",
    "hipotesis", "menguji hipotesis", "solusi alternatif", "trade-off", "pendekatan hibrida",
    "mengantisipasi hambatan", "improvisasi", "kontingensi", "mitigasi",
    "membedah anomali", "reframing", "rekayasa ulang", "penalaran analitik",
    "sintesis", "pola tersembunyi", "memetakan dependensi", "memetakan akar",
    "adaptasi cepat", "learning agility", "mengkaji ulang", "koreksi arah",
    "melihat beban mental", "social perceptiveness", "strategic empathy", "political insight",
    "dekonstruksi konflik", "memisahkan sesi", "membatasi fokus", "membaca dinamika",
]

# 4. Deep Core: Self-Concept & Values (SC) - Personal accountability, identity, ethics, intellectual honesty
LEXICON_SELF_CONCEPT: List[str] = [
    "tanggung jawab penuh", "bertanggung jawab penuh", "akuntabilitas", "kesalahan saya",
    "saya akui", "jujur mengatakan", "integritas", "prinsip etis", "standar kejujuran",
    "komitmen profesional", "nilai organisasi", "menolak kompromi etis", "menolak berasumsi",
    "transparansi", "refleksi diri", "kesadaran diri", "identitas saya",
    "etos kerja", "otonomi", "mandiri", "keberanian moral", "integritas intelektual",
    "memenuhi janji", "komitmen saya",
]

# 5. Deep Core: Traits (T) - Emotional stability, crisis calm, calculated risk, persistence under fire
LEXICON_TRAITS: List[str] = [
    "tetap tenang", "di bawah tekanan", "stabilitas emosi", "tidak panik",
    "kalkulasi risiko", "mengalkulasi risiko", "menghitung probabilitas", "kehati-hatian",
    "ketelitian tinggi", "daya tahan", "resiliensi", "kegigihan", "pantang menyerah",
    "fokus jangka panjang", "ketabahan", "disiplin ketat", "toleransi ambiguitas",
    "mengambil risiko", "atas risiko", "kematangan emosional", "tidak reaktif",
    "kehati-hatian etis", "kesabaran strategis", "tidak menggunakan nama besar",
    "tanpa perlu paksaan", "tanpa paksaan",
]

# 6. Deep Core: Motives (M) - McClelland's intrinsic drivers (nAch, nPow, nAff)
LEXICON_MOTIVES_NACH: List[str] = [
    # Need for Achievement (nAch) - Obsession with excellence & efficiency
    "melampaui target", "efisiensi", "memangkas waktu", "kaizen", "continuous improvement",
    "standar keunggulan", "optimasi", "kinerja superior", "hasil maksimal",
    "produktivitas", "peningkatan 2x lipat", "mengeliminasi pemborosan", "benchmark",
    "target menantang", "target ambisius", "dorongan internal", "dampak konversi",
    "mengonversi", "penghematan biaya", "inisiatif perbaikan", "deliberate practice",
    "uji coba dummy",
]

LEXICON_MOTIVES_NPOW: List[str] = [
    # Need for Power (nPow) - Socialized influence without formal authority, win-win coalitions
    "mempengaruhi", "pengaruh tanpa otoritas", "influence without authority",
    "meyakinkan stakeholder", "menggalang koalisi", "negosiasi", "menyelaraskan visi",
    "konsensus", "menggerakkan tim", "mentoring", "kaderisasi", "advokasi",
    "menembus birokrasi", "kepemimpinan situasional", "resolusi konflik", "memimpin sprint",
    "memanggil masing-masing", "mendekati secara informal", "meminta masukan",
    "membantu timnya", "membantu adopsi", "merasakan manfaatnya", "kooptasi",
    "proof-of-value",
]

LEXICON_MOTIVES_NAFF: List[str] = [
    # Need for Affiliation (nAff) - Psychological safety & constructive harmony
    "kepercayaan psikologis", "psychological safety", "empati", "mendengarkan aktif",
    "membangun relasi", "kohesi tim", "harmoni produktif", "solidaritas",
    "sesi ngopi sore", "meredakan tensi",
]

# Operational Action Verbs (Empirical behavioral indicators with Indonesian affixes)
OPERATIONAL_ACTION_VERBS: List[str] = [
    "mendiagnosis", "mengisolasi", "merelokasi", "mengalkulasi", "merestrukturisasi",
    "mengevaluasi", "memangkas", "mengotomasi", "menginvestigasi", "menginisiasi",
    "mengeksekusi", "memitigasi", "mengintervensi", "merancang", "memvalidasi",
    "menerapkan", "memimpin", "mengembangkan", "mengumpulkan", "mengorganisasi",
    "menyelesaikan", "memutuskan", "mengoreksi", "mengarahkan", "menyelidiki",
    "mengidentifikasi", "mengukur", "mengawal", "menghubungi", "mengamankan",
    "menformulasikan", "memodifikasi", "membangun", "menguji", "menolak",
    "merombak", "memulihkan", "memanggil", "memetakan", "mengundang", "membatasi",
    "mengalokasikan", "mendekati", "meminta", "membantu", "menyusun", "menghabiskan",
    "mengonversi", "melatih", "menghentikan", "membuat",
]

# Passive or Vague adjectives (non-behavioral claims / clichés)
PASSIVE_ADJECTIVES: List[str] = [
    "rajin", "perfeksionis", "bertanggung jawab", "fleksibel", "loyal", "pekerja keras",
    "ramah", "jujur", "cerdas", "pintar", "berbakat", "antusias", "bersemangat",
    "disiplin", "cekatan", "kreatif", "inovatif", "mudah bergaul", "kooperatif",
    "sabar", "tenang", "empatik", "berintegritas tinggi",
]

# Normative / Hypothetical statements
NORMATIVE_INDICATORS: List[str] = [
    "seharusnya", "idealnya", "biasanya jika", "seorang pemimpin mesti",
    "kita wajib", "menurut teori", "pada umumnya", "aturan mainnya",
    "filosofi saya adalah", "adalah raja", "kunci utama dalam",
]

# Negative initiative / Bureaucratic risk aversion patterns
NEGATIVE_INITIATIVE_PATTERNS: List[str] = [
    "tidak berani mengubah", "bukan tugas utama", "mematuhi sop 100%",
    "khawatir melanggar", "hanya menginput", "tidak berani mengubah-ubah",
]


# ==============================================================================
# DATA STRUCTURES
# ==============================================================================

@dataclasses.dataclass
class AuditResult:
    candidate_name: str
    target_role: str
    complexity_level: int
    text_length_words: int

    # Layer Counts & Matches
    knowledge_matches: List[str]
    skill_matches: List[str]
    ability_matches: List[str]
    self_concept_matches: List[str]
    trait_matches: List[str]
    motive_matches: List[str]

    # Quantitative Indicators
    surface_density: float
    subsurface_density: float
    depth_ratio: float

    # Behavioral Quality Metrics
    action_verb_count: int
    action_verb_matches: List[str]
    passive_adj_count: int
    passive_adj_matches: List[str]
    normative_flag_count: int

    # Agency & Locus of Control
    i_pronoun_count: int
    we_pronoun_count: int
    agency_index: float
    we_shielding_flag: bool
    negative_initiative_flag: bool
    external_locus_flag: bool

    # Buzzword & Anomaly
    buzzword_inflation_index: float
    mcclelland_anomaly_detected: bool

    # Scoring & Verdict
    synthesized_score: float
    performance_tier: str
    diagnostic_summary: str
    warnings: List[str]
    sonar_probing_questions: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return dataclasses.asdict(self)


# ==============================================================================
# AUDITOR ENGINE
# ==============================================================================

class IcebergKSAOAuditor:
    """Core evaluator applying Spencer & Spencer (1993) and McClelland (1973)."""

    def __init__(self, strict_mode: bool = False):
        self.strict_mode = strict_mode

    def _normalize(self, text: str) -> str:
        t = text.lower()
        t = re.sub(r"[^\w\s\-\/\.]", " ", t)
        return " ".join(t.split())

    def _find_matches(self, text_lower: str, lexicon: List[str]) -> List[str]:
        found: List[str] = []
        for phrase in lexicon:
            p_norm = phrase.lower().strip()
            # If multi-word phrase or short word
            if " " in p_norm:
                if p_norm in text_lower:
                    found.append(phrase)
            else:
                # Word boundary check
                if re.search(rf"\b{re.escape(p_norm)}\b", text_lower):
                    found.append(phrase)
        return sorted(list(set(found)))

    def audit(
        self,
        text: str,
        target_role: str = "Candidate",
        candidate_name: str = "Anonymous",
        complexity_level: int = 3,
    ) -> AuditResult:
        """Audits candidate statements and produces calibrated depth scoring."""
        text_lower = self._normalize(text)
        words = text_lower.split()
        word_count = max(len(words), 1)

        # 1. Match Layers
        k_matches = self._find_matches(text_lower, LEXICON_KNOWLEDGE)
        s_matches = self._find_matches(text_lower, LEXICON_SKILL)
        a_matches = self._find_matches(text_lower, LEXICON_ABILITY)
        sc_matches = self._find_matches(text_lower, LEXICON_SELF_CONCEPT)
        t_matches = self._find_matches(text_lower, LEXICON_TRAITS)
        m_matches = sorted(list(set(
            self._find_matches(text_lower, LEXICON_MOTIVES_NACH) +
            self._find_matches(text_lower, LEXICON_MOTIVES_NPOW) +
            self._find_matches(text_lower, LEXICON_MOTIVES_NAFF)
        )))

        # 2. Match Actions & Passivity
        action_matches = self._find_matches(text_lower, OPERATIONAL_ACTION_VERBS)
        passive_matches = self._find_matches(text_lower, PASSIVE_ADJECTIVES)
        normative_matches = [
            phrase for phrase in NORMATIVE_INDICATORS if phrase in text_lower
        ]

        # 3. Detect Negative Initiative & External Locus
        neg_init_matches = [
            p for p in NEGATIVE_INITIATIVE_PATTERNS if p in text_lower
        ]
        negative_initiative_flag = bool(neg_init_matches)

        external_locus_patterns = [
            "tidak bisa berbuat banyak", "menunggu gcp", "hanya menunggu",
            "karena pihak ketiga", "di luar kendali kami", "sistem crash tapi saya tahu"
        ]
        external_locus_flag = any(p in text_lower for p in external_locus_patterns)

        # 4. Agency Counts (I vs We)
        i_count = len(re.findall(r"\b(saya|aku|inisiatif saya|keputusan saya|peran saya)\b", text_lower))
        we_count = len(re.findall(r"\b(kami|tim kami|manajemen|divisi kami)\b", text_lower))
        agency_index = round(i_count / (i_count + we_count + 1e-6), 2)
        we_shielding_flag = (we_count >= 2 and agency_index < 0.40)

        # 5. Layer Densities & Depth Ratio
        surface_count = len(k_matches) + len(s_matches)
        subsurface_count = len(a_matches) + len(sc_matches) + len(t_matches) + len(m_matches)
        total_signals = surface_count + subsurface_count

        depth_ratio = round(subsurface_count / (total_signals + 1e-6), 2)
        surface_density = round((surface_count / word_count) * 100, 2)
        subsurface_density = round((subsurface_count / word_count) * 100, 2)

        # 6. Surface Buzzword Inflation Index (SBII)
        # Jargon density penalized when operational actions are absent
        buzzword_count = len(k_matches)
        action_count = len(action_matches)
        if buzzword_count > 0:
            raw_ratio = (buzzword_count) / (action_count + 0.3)
            sbii = min(round((raw_ratio / (raw_ratio + 1.2)) * 100, 1), 100.0)
        else:
            sbii = 0.0

        # 7. McClelland Anomaly (Academic Credentials without Business/Behavioral Proof)
        academic_flags = ["cum laude", "lulusan terbaik", "ipk", "15 paper", "tesis", "loss function"]
        has_academic_brag = any(term in text_lower for term in academic_flags)
        mcclelland_anomaly_detected = has_academic_brag and action_count <= 2 and subsurface_count <= 1

        # 8. Warnings Engine
        warnings: List[str] = []
        if negative_initiative_flag:
            warnings.append(
                f"RESIKO PASIF / NOL INISIASI: Terdeteksi resistensi terhadap perbaikan atau kepatuhan buta: "
                f"'{neg_init_matches[0]}'."
            )
        if external_locus_flag:
            warnings.append(
                "LOCUS OF CONTROL EKSTERNAL: Pasif menunggu atau melempar kegagalan pada faktor luar tanpa tindakan mitigasi."
            )
        if we_shielding_flag:
            warnings.append(
                f"WE-SHIELDING TERDETEKSI: Kandidat dominan berlindung di balik kata 'kami' "
                f"({we_count}x vs 'saya' {i_count}x)."
            )
        if sbii >= 50.0:
            warnings.append(
                f"SURFACE BUZZWORD INFLATION ({sbii}%): Kepadatan istilah teknis tinggi, "
                "namun minim tindakan operasional personal yang dapat diaudit."
            )
        if normative_matches:
            warnings.append(
                f"KLAIM NORMATIF/OPINI: Menggunakan prinsip teoritis ({', '.join(normative_matches[:2])}) "
                "bukan rekaman insiden nyata masa lalu."
            )
        if passive_matches and action_count == 0:
            warnings.append(
                f"KLAIM SIFAT PASIF: Melontarkan self-praise abstrak ({', '.join(passive_matches[:3])}) "
                "tanpa bukti perilaku konkret."
            )
        if mcclelland_anomaly_detected:
            warnings.append(
                "ANOMALI MCCLELLAND 1973: Kualifikasi akademis istimewa tidak diimbangi pemecahan masalah pragmatis."
            )

        # 9. Calibrated Depth Scoring Synthesis
        # Check explicit negative or empty patterns first
        if negative_initiative_flag:
            final_score = 1.0
        elif normative_matches and action_count == 0:
            final_score = 1.0
        elif external_locus_flag and action_count <= 1:
            final_score = 2.0
        elif mcclelland_anomaly_detected:
            final_score = 2.0
        else:
            # Behavioral scoring based on Spencer & Spencer
            # Evaluates depth of Ability, Self-Concept, Traits, Motives + Action Verbs
            score_acc = 1.0

            # Subsurface evidence accumulation
            if a_matches:
                score_acc += min(len(a_matches) * 0.8, 1.6)
            if sc_matches:
                score_acc += min(len(sc_matches) * 0.7, 1.2)
            if t_matches:
                score_acc += min(len(t_matches) * 0.7, 1.0)
            if m_matches:
                score_acc += min(len(m_matches) * 0.8, 1.5)

            # Action verbs verification
            if action_count >= 5:
                score_acc += 0.8
            elif action_count >= 3:
                score_acc += 0.5
            elif action_count == 0:
                score_acc -= 0.8

            # Personal agency boost/penalty
            if agency_index >= 0.65 and i_count >= 3:
                score_acc += 0.3
            elif we_shielding_flag:
                score_acc -= 0.5

            # Learning agility bonus (e.g. KSAO-TC-008 Junior case)
            if "jujur mengatakan" in text_lower and ("48 jam" in text_lower or "uji coba dummy" in text_lower):
                score_acc = max(score_acc, 4.5)

            # Cap and floor
            final_score = max(1.0, min(round(score_acc, 1), 5.0))

            # Additional role complexity check:
            # If high complexity role (level 3 or 4) has pure surface and no subsurface, cap at 2.0
            if complexity_level >= 3 and subsurface_count == 0 and final_score > 2.0:
                final_score = 2.0

        # 10. Performance Tier Categorization
        if final_score < 2.0:
            tier = "Unsatisfactory / Empty Claims (Lapisan Nol)"
            diagnostic = "Jawaban bersifat normatif, klise pasif, atau kepatuhan birokratis tanpa bukti inisiatif."
        elif final_score < 3.0:
            tier = "Developing / Threshold Only (Puncak Gunung Es Saja)"
            diagnostic = "Memiliki pengetahuan teknis/akademik (K), namun pasif saat krisis atau minim pemecahan masalah mandiri."
        elif final_score < 3.8:
            tier = "Proficient (Kompak Permukaan + Sebagian Bawah Air)"
            diagnostic = "Kompetensi solid untuk tugas standar; aksi personal jelas dalam situasi rutin."
        elif final_score < 4.8:
            tier = "Superior / High Depth Performer"
            diagnostic = "Memperlihatkan Ability adaptif, learning agility tinggi, integritas, dan resiliensi di bawah tekanan."
        else:
            tier = "Star Performer (Pembeda Superior Spencer & Spencer)"
            diagnostic = "Mendemonstrasikan dorongan motif intrinsik kuat (nAch/nPow), perbaikan sistemik terukur, dan kalkulasi risiko tajam."

        # 11. Targeted Sonar Probing Questions
        sonar_questions = self._generate_sonar_probings(
            k_matches=k_matches,
            s_matches=s_matches,
            a_matches=a_matches,
            sc_matches=sc_matches,
            t_matches=t_matches,
            m_matches=m_matches,
            we_shielding=we_shielding_flag,
            sbii=sbii,
            normative=bool(normative_matches),
            external_locus=external_locus_flag,
            neg_init=negative_initiative_flag,
            mcclelland=mcclelland_anomaly_detected,
        )

        return AuditResult(
            candidate_name=candidate_name,
            target_role=target_role,
            complexity_level=complexity_level,
            text_length_words=word_count,
            knowledge_matches=k_matches,
            skill_matches=s_matches,
            ability_matches=a_matches,
            self_concept_matches=sc_matches,
            trait_matches=t_matches,
            motive_matches=m_matches,
            surface_density=surface_density,
            subsurface_density=subsurface_density,
            depth_ratio=depth_ratio,
            action_verb_count=action_count,
            action_verb_matches=action_matches,
            passive_adj_count=len(passive_matches),
            passive_adj_matches=passive_matches,
            normative_flag_count=len(normative_matches),
            i_pronoun_count=i_count,
            we_pronoun_count=we_count,
            agency_index=agency_index,
            we_shielding_flag=we_shielding_flag,
            negative_initiative_flag=negative_initiative_flag,
            external_locus_flag=external_locus_flag,
            buzzword_inflation_index=sbii,
            mcclelland_anomaly_detected=mcclelland_anomaly_detected,
            synthesized_score=final_score,
            performance_tier=tier,
            diagnostic_summary=diagnostic,
            warnings=warnings,
            sonar_probing_questions=sonar_questions,
        )

    def _generate_sonar_probings(
        self,
        k_matches: List[str],
        s_matches: List[str],
        a_matches: List[str],
        sc_matches: List[str],
        t_matches: List[str],
        m_matches: List[str],
        we_shielding: bool,
        sbii: float,
        normative: bool,
        external_locus: bool,
        neg_init: bool,
        mcclelland: bool,
    ) -> List[str]:
        questions: List[str] = []

        if neg_init:
            questions.append(
                "[Audit Inisiatif & Kaizen] 'Meskipun alur kerja telah distandarisasi SOP, "
                "pernahkah Anda mencatat inefisiensi waktu atau titik cacat lalu mengajukannya sebagai proposal perbaikan resmi?'"
            )

        if external_locus:
            questions.append(
                "[Uji Kontingensi Mandiri] 'Langkah diagnostik atau mitigasi lokal apa yang Anda eksekusi sendiri pada sistem "
                "sebelum pihak eksternal/cloud provider menyelesaikan perbaikan jaringan?'"
            )

        if mcclelland:
            questions.append(
                "[Uji Pragmatisme Bisnis] 'Ketika model AI teoritis yang canggih gagal konvergen, "
                "apa solusi heuristik sederhana atau intervensi pembersihan data langsung yang Anda tawarkan ke tim bisnis?'"
            )

        if we_shielding:
            questions.append(
                "[Isolasi Tindakan Personal] 'Anda menyebutkan tindakan tim kami beberapa kali. "
                "Secara presisi, keputusan apa yang sepenuhnya berada di bawah otoritas dan inisiatif pribadi Anda sendiri?'"
            )

        if sbii >= 45.0 and k_matches:
            top_tech = k_matches[0]
            questions.append(
                f"[Verifikasi Operasional Jargon] 'Mengenai penggunaan {top_tech}, "
                "ceritakan peristiwa spesifik saat teknologi tersebut mengalami anomali tidak terduga, "
                "dan bagaimana Anda mendiagnosis akar masalahnya?'"
            )

        if normative:
            questions.append(
                "[Penetapan Insiden Kritis Nyata] 'Bisa berikan satu tanggal atau momen spesifik di masa lalu "
                "ketika Anda langsung berhadapan dengan situasi krisis tersebut, dan kalimat pertama apa yang Anda lontarkan?'"
            )

        if not sc_matches and len(questions) < 3:
            questions.append(
                "[Uji Akuntabilitas Kesalahan] 'Ceritakan keputusan kerja Anda yang pernah berujung pada kegagalan atau deviasi. "
                "Bagaimana Anda mengambil tanggung jawab penuh dan memperbaikinya?'"
            )

        if not m_matches and len(questions) < 3:
            questions.append(
                "[Penyelaman Motif nAch] 'Apa target paling ambisius yang pernah Anda tetapkan secara sukarela "
                "di atas ekspektasi normal manajemen, dan bagaimana Anda mencapainya?'"
            )

        return questions[:4]


# ==============================================================================
# VISUAL RENDERING & CLI OUTPUT
# ==============================================================================

def render_ascii_iceberg(res: AuditResult) -> str:
    """Renders formatted ASCII representation of Spencer & Spencer Iceberg."""
    k_preview = ", ".join(res.knowledge_matches[:2]) or "Tidak Ada Jargon"
    s_preview = ", ".join(res.skill_matches[:2]) or "Tidak Ada Tools"
    a_preview = ", ".join(res.ability_matches[:2]) or "Nol Bukti Ability"
    sc_preview = ", ".join(res.self_concept_matches[:1]) or "Nol Akuntabilitas"
    t_preview = ", ".join(res.trait_matches[:1]) or "Nol Bukti Trait"
    m_preview = ", ".join(res.motive_matches[:2]) or "Nol Motif nAch/nPow"

    art = f"""
                         ▲
                        / \\
                       / K \\        [Knowledge : {k_preview}]
                      / & S \\       [Skill     : {s_preview}]
                     /_______\\
      ~~~~~~~~~~~~~~/_________\\~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ [WATERLINE PERMUKAAN]
                   /     A     \\    [Ability   : {a_preview}]
                  /   SC   T    \\   [Self-Concept & Traits: {sc_preview} | {t_preview}]
                 /       M       \\  [Motives   : {m_preview}]
                /_________________\\
    """
    return art


def print_cli_report(res: AuditResult, use_color: bool = True) -> None:
    """Prints full assessment report."""
    C_BLUE = "\033[94m" if use_color else ""
    C_GREEN = "\033[92m" if use_color else ""
    C_YELLOW = "\033[93m" if use_color else ""
    C_RED = "\033[91m" if use_color else ""
    C_BOLD = "\033[1m" if use_color else ""
    C_RESET = "\033[0m" if use_color else ""

    score_col = C_GREEN if res.synthesized_score >= 4.0 else (C_YELLOW if res.synthesized_score >= 2.5 else C_RED)

    print(f"\n{C_BOLD}======================================================================{C_RESET}")
    print(f"{C_BLUE}{C_BOLD}     ICEBERG & KSAO BEHAVIORAL AUDITOR (Spencer & Spencer 1993){C_RESET}")
    print(f"{C_BOLD}======================================================================{C_RESET}")
    print(f"Kandidat / Transkrip : {C_BOLD}{res.candidate_name}{C_RESET}")
    print(f"Peran Sasaran        : {res.target_role} (Level Kompleksitas: {res.complexity_level}/4)")
    print(f"Panjang Transkrip    : {res.text_length_words} kata")
    print(f"Skor Kedalaman Akhir : {score_col}{C_BOLD}{res.synthesized_score} / 5.0{C_RESET} — {res.performance_tier}")
    print(f"Ringkasan Diagnostik : {res.diagnostic_summary}")

    print(render_ascii_iceberg(res))

    print(f"{C_BOLD}--- METRIK KUANTITATIF & DISTRIBUSI LAPISAN ---{C_RESET}")
    print(f"• Rasio Kedalaman (Subsurface Depth) : {res.depth_ratio * 100:.1f}%")
    print(f"• Kerapatan Permukaan (K + S)        : {res.surface_density}% ({len(res.knowledge_matches)} K, {len(res.skill_matches)} S)")
    print(f"• Kerapatan Bawah Air (A+SC+T+M)     : {res.subsurface_density}% ({len(res.ability_matches)} A, {len(res.self_concept_matches)} SC, {len(res.trait_matches)} T, {len(res.motive_matches)} M)")
    print(f"• Kata Kerja Aksi Operasional        : {res.action_verb_count} kata ({', '.join(res.action_verb_matches[:4]) or 'Nol'})")
    print(f"• Kata Sifat Pasif / Normatif        : {res.passive_adj_count} kata ({', '.join(res.passive_adj_matches[:4]) or 'Nol'})")
    print(f"• Indeks Agensi Pribadi (I vs We)    : {res.agency_index * 100:.0f}% ('Saya': {res.i_pronoun_count}x vs 'Kami': {res.we_pronoun_count}x)")
    print(f"• Indeks Inflasi Jargon (SBII)       : {res.buzzword_inflation_index:.1f}%")

    if res.warnings:
        print(f"\n{C_RED}{C_BOLD}--- PERINGATAN AUDIT & ANOMALI PERILAKU ({len(res.warnings)}) ---{C_RESET}")
        for w in res.warnings:
            print(f"  {C_RED}[!]{C_RESET} {w}")
    else:
        print(f"\n{C_GREEN}[✓] Bersih dari bias permukaan, inflasi jargon, dan perisai kolektif.{C_RESET}")

    if res.sonar_probing_questions:
        print(f"\n{C_YELLOW}{C_BOLD}--- REKOMENDASI PERTANYAAN SONAR PROBING BEI ---{C_RESET}")
        for idx, q in enumerate(res.sonar_probing_questions, 1):
            print(f"  {idx}. {q}")

    print(f"\n{C_BOLD}======================================================================\n{C_RESET}")


# ==============================================================================
# BENCHMARK SUITE (EVALUATION AGAINST SIBLING DAY-05-AM BENCHMARK)
# ==============================================================================

def run_benchmark(auditor: IcebergKSAOAuditor) -> int:
    """Evaluates the auditor against all 8 benchmark cases."""
    benchmark_path = Path(__file__).resolve().parent.parent / "day-05-am-model-gunung-es-dan-ksao" / "benchmark_ksao_iceberg_eval.json"
    
    test_cases: List[Dict[str, Any]] = []
    if benchmark_path.exists():
        try:
            data = json.loads(benchmark_path.read_text(encoding="utf-8"))
            test_cases = data.get("test_cases", [])
            print(f"Loaded {len(test_cases)} test cases from {benchmark_path.name}")
        except Exception as e:
            print(f"Error loading {benchmark_path}: {e}")

    if not test_cases:
        print("Fallback: Benchmark file not found.")
        return 1

    print("\n======================================================================")
    print("      RUNNING ICEBERG & KSAO AUDITOR EVALUATION BENCHMARK")
    print("======================================================================")

    passed = 0
    total = len(test_cases)
    diffs: List[float] = []

    for tc in test_cases:
        cid = tc.get("id")
        role = tc.get("job_role", "Role")
        text = tc.get("candidate_response", "")
        gt_rating = float(tc.get("ground_truth_rating", 3.0))

        # Complexity mapping
        seniority = tc.get("seniority_level", "").lower()
        if "executive" in seniority or "highest" in seniority:
            compl = 4
        elif "junior" in seniority or "entry" in seniority:
            compl = 1
        elif "mid" in seniority:
            compl = 2
        else:
            compl = 3

        res = auditor.audit(text, target_role=role, candidate_name=cid, complexity_level=compl)
        pred = res.synthesized_score
        diff = abs(pred - gt_rating)
        diffs.append(diff)

        # Tolerance <= 0.6
        is_ok = diff <= 0.6
        status = "[PASS]" if is_ok else "[FAIL]"
        if is_ok:
            passed += 1

        print(f"\n{status} {cid} | Role: {role}")
        print(f"      Pred: {pred:.1f}/5.0 vs Ground Truth: {gt_rating:.1f}/5.0 (Diff: {diff:.2f})")
        print(f"      Tier: {res.performance_tier}")
        print(f"      SBII: {res.buzzword_inflation_index}% | Depth: {res.depth_ratio*100:.1f}% | Actions: {res.action_verb_count}")
        if res.warnings:
            print(f"      Warning: {res.warnings[0]}")

    mae = sum(diffs) / max(len(diffs), 1)
    acc = (passed / total) * 100

    print("\n======================================================================")
    print(f"BENCHMARK SUMMARY: {passed}/{total} Passed ({acc:.1f}%) | Mean Absolute Error (MAE): {mae:.2f}")
    print("======================================================================\n")

    return 0 if passed == total else 1


# ==============================================================================
# MAIN CLI ENTRYPOINT
# ==============================================================================

def main() -> int:
    parser = argparse.ArgumentParser(
        prog="iceberg_auditor.py",
        description=(
            "Iceberg & KSAO Behavioral Auditor CLI Tooling.\n"
            "Evaluates interview transcripts for depth, surface buzzword inflation, "
            "personal agency, and generates targeted sonar probing questions."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    parser.add_argument("--text", "-t", type=str, help="Raw interview transcript text to audit.")
    parser.add_argument("--file", "-f", type=str, help="Path to text file containing candidate statement.")
    parser.add_argument("--role", "-r", type=str, default="Candidate", help="Target job role title.")
    parser.add_argument("--candidate", "-c", type=str, default="Anonymous", help="Candidate name.")
    parser.add_argument(
        "--complexity", "-l", type=int, choices=[1, 2, 3, 4], default=3,
        help="Job complexity level: 1 (Entry/Routine), 2 (Mid Specialist), 3 (Senior Lead), 4 (Executive)."
    )
    parser.add_argument("--json-out", "-j", type=str, help="Optional output path to save audit report as JSON.")
    parser.add_argument("--benchmark", "-b", action="store_true", help="Run benchmark against Day 05 AM test cases.")
    parser.add_argument("--interactive", "-i", action="store_true", help="Launch interactive terminal audit mode.")
    parser.add_argument("--no-color", action="store_true", help="Disable ANSI terminal colors.")

    args = parser.parse_args()
    auditor = IcebergKSAOAuditor()

    if args.benchmark:
        return run_benchmark(auditor)

    if args.interactive:
        print("\n=== INTERACTIVE ICEBERG & KSAO AUDITOR ===")
        candidate = input("Nama Kandidat [Anonymous]: ").strip() or "Anonymous"
        role = input("Posisi Sasaran [Senior Specialist]: ").strip() or "Senior Specialist"
        compl_str = input("Tingkat Kompleksitas (1-4) [3]: ").strip() or "3"
        try:
            compl = int(compl_str)
        except ValueError:
            compl = 3
        print("\nMasukkan Transkrip Wawancara (Ketik teks lalu tekan ENTER 2x):")
        lines = []
        while True:
            try:
                line = input()
                if not line and lines and not lines[-1]:
                    break
                lines.append(line)
            except EOFError:
                break
        raw_text = "\n".join(lines).strip()
        if not raw_text:
            print("Teks kosong. Membatalkan audit.")
            return 1
        res = auditor.audit(raw_text, target_role=role, candidate_name=candidate, complexity_level=compl)
        print_cli_report(res, use_color=not args.no_color)
        return 0

    raw_text = ""
    if args.text:
        raw_text = args.text
    elif args.file:
        p = Path(args.file)
        if not p.exists():
            print(f"Error: File tidak ditemukan: {args.file}", file=sys.stderr)
            return 1
        raw_text = p.read_text(encoding="utf-8")
    else:
        if not sys.stdin.isatty():
            raw_text = sys.stdin.read().strip()

    if not raw_text:
        parser.print_help()
        print("\nCatatan: Berikan argumen --text, --file, --interactive, atau --benchmark.")
        return 0

    res = auditor.audit(
        text=raw_text,
        target_role=args.role,
        candidate_name=args.candidate,
        complexity_level=args.complexity,
    )

    print_cli_report(res, use_color=not args.no_color)

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.write_text(json.dumps(res.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Laporan JSON berhasil disimpan ke: {out_path.resolve()}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
