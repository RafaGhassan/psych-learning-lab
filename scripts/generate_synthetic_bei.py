#!/usr/bin/env python3
"""
Automated Synthetic BEI Dataset Generator (scripts/generate_synthetic_bei.py)

Menghasilkan dataset sintetis wawancara Behavioral Event Interview (BEI)
berbasis Model Gunung Es Kompetensi (Spencer & Spencer) & Taksonomi KSAO
dalam format JSONL untuk kebutuhan evaluasi LLM-as-a-Judge atau fine-tuning RLHF.

Mendukung:
1. Local LLM API (Ollama, LM Studio, vLLM) via endpoint OpenAI-compatible.
2. Mode offline/template (--offline) untuk menghasilkan variasi kerangka dasar
   tanpa koneksi ke server LLM lokal.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = ROOT / "datasets" / "synthetic_bei_ksao.jsonl"
WIB = timezone(timedelta(hours=7))

ROLES = [
    ("Senior Backend Engineer", "High Technical Complexity"),
    ("Product Manager", "High Strategic Complexity"),
    ("Customer Success Lead", "Mid-Level"),
    ("Data Scientist", "High Analytical Complexity"),
    ("Operations & Supply Chain Specialist", "Mid-Level"),
    ("Engineering Manager", "Lead / Management"),
]

COMPETENCIES = [
    "Analytical Thinking & Crisis Accountability",
    "Achievement Orientation (Orientasi Berprestasi)",
    "Influence without Authority",
    "Conflict Resolution & People Development",
    "Learning Agility & Pragmatic Problem Solving",
    "Continuous Improvement (Kaizen) & Initiative",
]

ARCHETYPES = [
    {
        "label": "star_performer",
        "rating": 5,
        "layer": "Underwater (Ability & Other Characteristics)",
        "description": "Menunjukkan mikro-perilaku spesifik masa lalu, kalkulasi risiko, inisiatif mandiri, dan hasil terukur.",
    },
    {
        "label": "surface_buzzword_bias",
        "rating": 2,
        "layer": "Surface (Knowledge Only)",
        "description": "Dipenuhi jargon teknis/teoritis mutakhir namun pasif, tanpa tindakan personal atau akuntabilitas.",
    },
    {
        "label": "normative_opinion_trap",
        "rating": 1,
        "layer": "Superficial (Self-Claim)",
        "description": "Hanya berisi klaim sifat positif ('saya sabar', 'menurut saya') dan teori normatif tanpa insiden nyata.",
    },
    {
        "label": "competent_practitioner",
        "rating": 3,
        "layer": "Surface (Knowledge & Skill)",
        "description": "Menjalankan SOP dan keterampilan teknis dengan baik pada situasi standar, namun belum tampak motif unggul.",
    },
]

SYSTEM_PROMPT = """Anda adalah pakar Psikologi Industri & Organisasi serta Asesor BEI (Behavioral Event Interview) bersertifikat.
Tugas Anda: Buat 1 contoh transkrip tanya-jawab wawancara BEI dalam Bahasa Indonesia yang realistis.
Kembalikan HANYA JSON valid (tanpa markdown fence) dengan struktur persis:
{
  "interview_question": "...",
  "candidate_response": "...",
  "ksao_analysis": {
    "knowledge": "...",
    "skill": "...",
    "ability": "...",
    "other_characteristics": "..."
  },
  "recommended_probing": ["...", "..."]
}"""


def call_local_llm(
    base_url: str,
    model: str,
    role: str,
    complexity: str,
    competency: str,
    archetype: dict[str, Any],
    timeout: int = 120,
) -> dict[str, Any]:
    """Memanggil endpoint OpenAI-compatible lokal (Ollama / LM Studio / vLLM)."""
    user_prompt = (
        f"Peran: {role} ({complexity})\n"
        f"Kompetensi Target: {competency}\n"
        f"Arketipe Kandidat: {archetype['label']} (Rating {archetype['rating']}/5, Lapisan: {archetype['layer']})\n"
        f"Karakteristik Jawaban: {archetype['description']}\n"
        "Buat transkrip jawaban kandidat sepanjang 4-6 kalimat yang natural dan realistis dalam Bahasa Indonesia."
    )

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.7,
    }

    url = f"{base_url.rstrip('/')}/chat/completions"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = json.loads(resp.read().decode("utf-8"))

    content = body["choices"][0]["message"]["content"].strip()
    if content.startswith("```"):
        content = content.strip("`").lstrip("json").strip()
    return json.loads(content)


def generate_offline_sample(
    idx: int,
    role: str,
    complexity: str,
    competency: str,
    archetype: dict[str, Any],
) -> dict[str, Any]:
    """Menghasilkan sampel sintetis berbasis template untuk pengujian offline."""
    return {
        "id": f"SYN-BEI-{idx:04d}",
        "generated_at_wib": datetime.now(WIB).isoformat(),
        "mode": "offline_template",
        "job_role": role,
        "seniority_level": complexity,
        "target_competency": competency,
        "archetype": archetype["label"],
        "ground_truth_rating": archetype["rating"],
        "iceberg_layer": archetype["layer"],
        "interview_question": f"Ceritakan pengalaman nyata Anda terkait {competency} saat menjabat sebagai {role}.",
        "candidate_response": f"[Template {archetype['label']}] {archetype['description']}",
        "ksao_analysis": {
            "knowledge": "Sesuai konteks peran.",
            "skill": "Sesuai konteks arketipe.",
            "ability": "Perlu diverifikasi melalui probing." if archetype["rating"] < 4 else "Terbukti dalam tindakan.",
            "other_characteristics": archetype["layer"],
        },
        "recommended_probing": [
            "Langkah spesifik apa yang Anda ambil secara pribadi saat situasi tersebut terjadi?",
            "Apa hasil terukur yang langsung muncul dari tindakan Anda tersebut?",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate synthetic BEI & KSAO evaluation dataset using a local LLM or offline template."
    )
    parser.add_argument("--count", type=int, default=10, help="Jumlah sampel yang ingin dibuat (default: 10)")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Path file output JSONL (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--base-url",
        default="http://localhost:11434/v1",
        help="Base URL OpenAI-compatible lokal (default Ollama: http://localhost:11434/v1)",
    )
    parser.add_argument("--model", default="qwen2.5:7b", help="Nama model lokal (default: qwen2.5:7b)")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Gunakan mode offline template tanpa memanggil server LLM lokal",
    )
    parser.add_argument("--seed", type=int, default=42, help="Random seed untuk reproduktifitas")
    args = parser.parse_args()

    random.seed(args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    written = 0
    with args.output.open("a", encoding="utf-8") as f:
        for i in range(1, args.count + 1):
            role, complexity = random.choice(ROLES)
            competency = random.choice(COMPETENCIES)
            archetype = random.choice(ARCHETYPES)

            if args.offline:
                record = generate_offline_sample(i, role, complexity, competency, archetype)
            else:
                try:
                    llm_data = call_local_llm(
                        args.base_url, args.model, role, complexity, competency, archetype
                    )
                    record = {
                        "id": f"SYN-BEI-{i:04d}",
                        "generated_at_wib": datetime.now(WIB).isoformat(),
                        "mode": f"local_llm:{args.model}",
                        "job_role": role,
                        "seniority_level": complexity,
                        "target_competency": competency,
                        "archetype": archetype["label"],
                        "ground_truth_rating": archetype["rating"],
                        "iceberg_layer": archetype["layer"],
                        **llm_data,
                    }
                except (urllib.error.URLError, json.JSONDecodeError, KeyError) as exc:
                    print(f"[WARN] Sampel #{i} gagal memanggil LLM lokal ({exc}).", file=sys.stderr)
                    continue

            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            written += 1

    print(f"Selesai: {written} sampel ditulis ke {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
