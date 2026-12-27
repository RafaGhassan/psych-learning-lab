# Day 17 (18:00 WIB) — Engine & Simulator Audit Efek Lantai (Floor Effect) & Kerapuhan Subtes Tunggal KBIT-2 Revised: Deteksi False Incompetence, Triase Eskalasi Baterai Penuh (KABC-II NU / WISC-V), serta Mitigasi Zero-Score Collapse pada Evaluasi AI

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) × Evaluasi Penalaran AI & Alignment  
> **Artefak Pendamping:**  
> - 🐍 **Python CLI Engine:** [`kbit2_floor_and_fragility_auditor.py`](./kbit2_floor_and_fragility_auditor.py) (Stdlib-only, zero dependencies, `--audit`, `--case-studies`, `--simulate-population`, `--llm-audit`, `--json`)  
> - 🧪 **Unit Test Suite:** [`test_kbit2_floor_and_fragility_auditor.py`](./test_kbit2_floor_and_fragility_auditor.py) (8/8 tests passing, verifikasi presisi psikometri & Monte Carlo)  
> - 🌐 **Interactive Single-File Simulator:** [`index.html`](./index.html) (Modern Responsive UI, Live Score Gauges, SVG Histogram Monte Carlo, Zero Build Step)  
> - 🛡️ **AI Agent Guardrails:** [`agent_zero_score_collapse_guardrails.json`](./agent_zero_score_collapse_guardrails.json) (Skema rubrik multi-tiered & mitigasi parsing artifacts)  
> - 📋 **Metadata Integrasi:** [`meta.json`](./meta.json)  
> - 🔗 **Pondasi Teori Pagi:** [`../day-17-am-floor-effect-dan-sensitivitas-screener/README.md`](../day-17-am-floor-effect-dan-sensitivitas-screener/README.md) & [`../day-17-am-floor-effect-dan-sensitivitas-screener/eval_rubric_floor_effect_screener.json`](../day-17-am-floor-effect-dan-sensitivitas-screener/eval_rubric_floor_effect_screener.json)

---

## 1. Masalah Psikometri & Praktis yang Diselesaikan

Dalam asesmen psikologi individual, instrumen skrining kognitif singkat seperti **Kaufman Brief Intelligence Test, Second Edition Revised (KBIT-2 Revised; Kaufman & Kaufman, 2022)** merupakan alat yang sangat populer karena mampu memberikan estimasi cepat inteligensi kristal (*crystallized / Gc*) dan fluida (*fluid / Gf*) hanya dalam waktu **±20 menit**. Instrumen ini sering menjadi andalan triase awal, seperti protokol penyaringan kriteria inklusi IQ $\ge 70$ pada uji klinis stimulasi saraf trigeminal (TNS) untuk anak dengan ADHD (*PLOS ONE*, 2025).

Namun, kompromi efisiensi waktu 20 menit membawa **dua cacat struktural** yang kerap memicu salah diagnosis fatal di tangan praktisi yang tidak memahami psikometri:

1. **Efek Lantai Mutlak (*Absolute Floor Effect*) & Bahaya *False Incompetence*:**
   - Norma standar KBIT-2 Revised memotong skor terendah pada **Skor Standar 40 ($SS = 40$)**.
   - Ketika anak dengan disabilitas intelektual, Sindrom Down, atau gangguan perkembangan neurokembang (*neurodevelopmental disorders*) memperoleh skor mentah 0 atau 1 pada subtes *Matrices*, sistem skoring otomatis memetakan nilainya langsung ke batas bawah flat $SS = 40$.
   - **Data Empiris Esbensen, Schworer, & Fidler (2022):** Sebanyak **37% partisipan anak dan remaja dengan Sindrom Down** tertahan di angka dasar $SS = 40$. Seluruh varians kemampuan laten ($\theta < -3.0$) lenyap (*censored/truncated*).
   - Praktisi non-psikometris kerap menarik kesimpulan keliru bahwa anak "sama sekali tidak memiliki kapasitas kognitif" (*false incompetence*). Padahal, item pembuka tes formal mungkin berada di luar jangkauan instruksional anak, sementara kapasitas belajar konkretnya sebenarnya masih ada dan dapat diukur jika menggunakan baterai berlantai dalam (*extended floor*).

2. **Kerapuhan Subtes Tunggal (*Single-Subtest Fragility*) pada Skala Nonverbal:**
   - **Skala Verbal (Gc):** Dilindungi oleh **dua subtes komposit** (*Verbal Knowledge* dan *Riddles*, $r_{xx} \approx 0.91$). Jika atensi anak terdistraksi pada satu subtes, subtes lainnya saling menstabilkan estimasi.
   - **Skala Nonverbal (Gf):** HANYA ditopang oleh **satu subtes tunggal, yaitu *Matrices*** ($r_{xx} \approx 0.84, SEM \approx 6.00$).
   - Akibat ketiadaan perlindungan komposit, fluktuasi atensi sesaat, kelelahan mata (*visual fatigue*), atau keengganan motorik menunjuk layar (*pointing*) pada anak ADHD langsung meruntuhkan seluruh skor *Gf* (misal dari potensi sejati 95 anjlok ke 70), memicu **diskrepansi Gc-Gf semu yang ekstrem ($> 25$ poin)**.

3. **Koneksi Kritis ke Evaluasi AI & LLM Reasoning Benchmark:**
   - Patologi efek lantai psikometri ini identik 100% dengan **Zero-Score Collapse** pada evaluasi Large Language Models (LLM).
   - Ketika model AI yang mengerjakan benchmark penalaran kompleks (seperti kalkulasi multi-tahap atau pemecahan masalah agen) dinilai secara biner *all-or-nothing exact match*, kesalahan kecil pada regex parsing string (misal model membungkus jawaban dalam format markdown ` ```json ` atau variasi LaTeX `\boxed{}`) langsung memberi model skor 0%.
   - Model yang telah merumuskan 95% alur penalaran logis yang brilian dicap "gagal total" (*False Incompetence pada AI*), menghancurkan varians gradien evaluasi dan mengaburkan perbedaan antara model cerdas vs model halusinasi.

Untuk memecahkan masalah ini, modul **Day 17 PM** menghadirkan **Python CLI Engine mandiri** ([`kbit2_floor_and_fragility_auditor.py`](./kbit2_floor_and_fragility_auditor.py)), **Simulator Interaktif Single-File HTML** ([`index.html`](./index.html)), serta **Skema Guardrails Evaluasi Agen** ([`agent_zero_score_collapse_guardrails.json`](./agent_zero_score_collapse_guardrails.json)).

---

## 2. Arsitektur Komputasi & Alur Metodologis

```mermaid
flowchart TD
    subgraph InputSkor["1. Input Skor Mentah & Data Klinis"]
        Raw_VK["Verbal Knowledge Raw (0–60)"]
        Raw_RID["Riddles Raw (0–48)"]
        Raw_MAT["Matrices Raw (0–46)<br/>⚠️ Skala Nonverbal Subtes Tunggal"]
        Age_Cond["Usia & Kondisi Klinis (Down Syndrome / ADHD / Normatif)"]
    end

    subgraph PsychometricEngine["2. Psychometric Calculation Engine"]
        Scales_V["Skala Verbal Komposit (Gc)<br/>M = 100, SD = 15, SEM = 4.50<br/>r_xx = 0.91 (2 Subtes Saling Menstabilkan)"]
        Scales_NV["Skala Nonverbal (Gf)<br/>M = 100, SD = 15, SEM = 6.00<br/>r_xx = 0.84 (Titik Rentan Subtes Tunggal)"]
        Composite_IQ["KBIT-2 IQ Composite<br/>SEM = 3.97, CI 95% = SS ± 7.78"]
        Discrepancy["Diskrepansi |Gc - Gf|<br/>SE_diff = 7.50 poin<br/>Signifikan: p < .05 (≥ 14.7) | p < .01 (≥ 19.3) | Langka (< 5%): ≥ 23.0"]
    end

    subgraph AuditAnomali["3. Mesin Audit Anomali Psikometri"]
        FloorAudit{"Cek Efek Lantai (Floor)?<br/>SS ≤ 45 ATAU Raw ≤ 1"}
        FragilityAudit{"Cek Kerapuhan Subtes Tunggal?<br/>Gc Utuh & Gf Drop Drastis (Δ ≥ 15, Mat ≤ 6)"}
        EsbensenRisk["Estimasi Risiko False Incompetence<br/>(Hingga 98% pada Populasi Khusus)"]
        VarianceLoss["Estimasi Kehilangan Varians Laten<br/>(Hingga 85% Varians Bawah Terpotong)"]
    end

    subgraph DecisionGating["4. Protokol Triase Klinis 3-Tier"]
        Tier1["🟢 TIER 1: SKRINING VALID & SUKUPI<br/>Skor > 70, Diskrepansi Normal, Raw > 1<br/>Hasil KBIT-2 valid untuk triase cepat / inklusi riset TNS"]
        Tier2["🟡 TIER 2: PERINGATAN AUDIT / ANOMALI<br/>Diskrepansi Gc-Gf Ekstrem (≥ 23 poin) atau Curiga Kelelahan Atensi ADHD<br/>Wajib audit faktor perancu sebelum mengambil keputusan"]
        Tier3["🔴 TIER 3: ESKALASI MANDATORI KE BATERAI PENUH<br/>Floor Effect Terdeteksi (SS ≤ 45)<br/>HUKUM ETIKA: Dilarang mendiagnosis ID hanya dari KBIT-2!<br/>Eskalasi ke KABC-II NU / WISC-V + Vineland-3"]
    end

    Raw_VK --> Scales_V
    Raw_RID --> Scales_V
    Raw_MAT --> Scales_NV
    Scales_V --> Composite_IQ
    Scales_NV --> Composite_IQ
    Scales_V --> Discrepancy
    Scales_NV --> Discrepancy

    Scales_NV --> FloorAudit
    Raw_MAT --> FloorAudit
    Discrepancy --> FragilityAudit

    FloorAudit -- "YA (Floor Hit)" --> EsbensenRisk
    EsbensenRisk --> VarianceLoss
    VarianceLoss --> Tier3

    FloorAudit -- "TIDAK" --> FragilityAudit
    FragilityAudit -- "YA (Fragile Drop)" --> Tier2
    FragilityAudit -- "TIDAK (Normal)" --> Tier1
```

### Parameter Standar Norma KBIT-2 Revised (Pearson, 2022)

| Skala / Indeks | Jumlah Subtes | Reliabilitas ($r_{xx}$) | $SEM$ (Poin) | $CI_{95\%}$ | Batas Lantai ($Floor$) | Titik Rentan Metodologis |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Verbal Scale ($Gc$)** | 2 subtes (*VK* + *Riddles*) | 0.91 | 4.50 | $\pm 8.8$ | $SS \approx 40$ | Muatan budaya & bahasa Inggris tinggi |
| **Nonverbal Scale ($Gf$)** | **1 subtes (*Matrices*)** | 0.84 | 6.00 | $\pm 11.8$ | **$SS = 40$** | **Titik kerapuhan tunggal; raw 0–1 langsung flat 40; rawan fatigue** |
| **KBIT-2 IQ Composite** | 3 subtes | 0.93 | 3.97 | $\pm 7.8$ | $SS = 40$ | Rata-rata terdistorsi jika salah satu skala terkena efek lantai |
| **Diskrepansi $Gc - Gf$** | — | — | **$SE_{diff} = 7.50$** | — | — | **Ambang $p < .05 = 14.7$; $p < .01 = 19.3$; Langka ($< 5\%$) $\ge 23.0$** |

---

## 3. Cara Menjalankan & Menggunakan Artefak

### A. Python CLI Mini-Tool (`kbit2_floor_and_fragility_auditor.py`)

Engine CLI dibuat sepenuhnya menggunakan pustaka standar Python (`stdlib-only`, tanpa butuh pip install):

```bash
# 1. Menampilkan opsi bantuan lengkap
python3 days/day-17-pm-floor-effect-fragility-auditor/kbit2_floor_and_fragility_auditor.py --help

# 2. Menjalankan audit kasus pasien klinis individu
python3 days/day-17-pm-floor-effect-fragility-auditor/kbit2_floor_and_fragility_auditor.py \
  --audit --subject "P-DOWN-01" --age 9.5 --vk 12 --riddles 4 --matrices 1 \
  --profile "Sindrom Down / Disabilitas Intelektual"

# 3. Menjalankan 3 Kasus Studi Klinis Bawaan (Down Syndrome, ADHD Fatigue, & TNS Pass)
python3 days/day-17-pm-floor-effect-fragility-auditor/kbit2_floor_and_fragility_auditor.py --case-studies

# 4. Menjalankan Simulasi Monte Carlo Efek Lantai (Mencerminkan Esbensen et al. 2022)
python3 days/day-17-pm-floor-effect-fragility-auditor/kbit2_floor_and_fragility_auditor.py --simulate-population --samples 1000

# 5. Menjalankan Audit Zero-Score Collapse pada Evaluasi AI / LLM Reasoning
python3 days/day-17-pm-floor-effect-fragility-auditor/kbit2_floor_and_fragility_auditor.py --llm-audit

# 6. Mode Output Mesin (JSON) untuk Integrasi Otomasi / Pipeline Asesor AI
python3 days/day-17-pm-floor-effect-fragility-auditor/kbit2_floor_and_fragility_auditor.py --case-studies --json
```

### B. Menjalankan Unit Test Suite (`test_kbit2_floor_and_fragility_auditor.py`)

Verifikasi seluruh formula komputasi, batas lantai, SEM, diskrepansi, dan simulasi Monte Carlo:

```bash
python3 -m unittest days/day-17-pm-floor-effect-fragility-auditor/test_kbit2_floor_and_fragility_auditor.py -v
```

Hasil verifikasi:
```text
test_case_a_down_syndrome_floor_tier3 ... ok
test_case_b_adhd_single_subtest_fragility_tier2 ... ok
test_case_c_normative_pass_tier1 ... ok
test_matrices_floor_truncation ... ok
test_scaled_score_bounds ... ok
test_sem_and_critical_differences ... ok
test_llm_zero_score_collapse_audit ... ok
test_monte_carlo_population_floor ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.002s

OK
```

### C. Simulator Interaktif Single-File HTML (`index.html`)

Buka berkas [`index.html`](./index.html) langsung di peramban web modern tanpa perlu server khusus:
- **Tab 1 (Kasus Pasien & Triage KBIT-2):** Geser slider skor mentah secara interaktif, amati pembaruan instan pada Skor Standar, $SEM$, $CI_{95\%}$, banner peringatan lantai merah, indikator kerapuhan subtes tunggal, dan kartu rekomendasi triase klinis.
- **Tab 2 (Simulasi Monte Carlo Populasi):** Visualisasi histogram interaktif SVG yang membandingkan kurva distribusi KBIT-2 (dengan penumpukan 37% di $SS = 40$) melawan kurva mulus baterai penuh berlantai dalam (KABC-II NU / WISC-V hingga $SS = 20$).
- **Tab 3 (Audit Zero-Score Collapse Benchmark AI):** Uji coba interaktif membandingkan akurasi biner *exact-match* vs rubrik bertingkat, serta penghitungan *Variance Preservation Index* (VPI).
- **Tab 4 (Panduan Metodologis):** Matriks komparasi psikometri dan pohon keputusan klinis.

---

## 4. Koneksi ke AI & Agentic Systems

Pelajaran metodologis dari efek lantai dan kerapuhan subtes tunggal KBIT-2 Revised memberikan cetak biru krusial bagi perancangan sistem evaluasi model kecerdasan buatan (*AI Benchmarking & Agent Evaluation*):

### 1. Dekonstruksi *Zero-Score Collapse* pada Benchmark Penalaran LLM
Pada benchmark penalaran kompleks seperti **MATH-500**, **HumanEval**, atau tugas penalaran multi-agen:
- Evaluator konvensional sering menggunakan **Exact Match Regex** yang memeriksa apakah token jawaban akhir tepat berada di dalam string `\boxed{jawaban}`.
- Jika model menghasilkan dekomposisi masalah yang sempurna (premis valid, teorema tepat, derivasi aljabar 10 langkah benar 100%), namun menuliskan jawaban akhir sebagai `Jawaban akhir adalah X` tanpa format `\boxed{}`, sistem evaluasi biner memberinya **skor 0**.
- **Dampak Psikometri:** Fenomena ini adalah *Artificial Floor Effect*. Evaluasi kehilangan varians laten model, memicu vonis **False Incompetence** pada model yang sebenarnya memiliki kapasitas nalar superior.

### 2. Kerapuhan Single-Probe (*Single-Probe Fragility*) vs Multi-Turn Verification
- Menilai kemampuan nalar 10 tahap model hanya melalui **satu turn generasi teks tunggal** sama rapuhnya dengan mengukur seluruh inteligensi nonverbal manusia hanya dengan satu subtes *Matrices*.
- Satu fluktuasi sampling suhu (*temperature jitter*) atau *token slip* minor meruntuhkan seluruh pengujian.
- **Solusi Rekayasa:** Terapkan verifikasi bertahap (*Step-by-Step Checkpoint Evaluation*) dan protokol *Interactive Reprobing* (Turn-2) jika model membuktikan rantai pemikiran yang valid namun hanya salah dalam format serialisasi JSON.

### 3. Skema Guardrails Evaluasi Multi-Tiered ([`agent_zero_score_collapse_guardrails.json`](./agent_zero_score_collapse_guardrails.json))
Artefak guardrails menyajikan schema evaluasi dengan dekomposisi bobot analitis:
$$\text{Skor Total} = 0.25(\text{Premis}) + 0.35(\text{Strategi}) + 0.25(\text{Eksekusi Komputasi}) + 0.15(\text{Format Output})$$

Dengan skema ini, *Variance Preservation Index* (VPI) model terjaga di atas **0.85**, mencegah distorsi kurva kemampuan laten pada papan peringkat model AI.

---

## 5. Catatan Proses & Refleksi

1. **Rendah Hati secara Metodologis (*Methodological Humility*):**  
   Kelebihan utama KBIT-2 Revised bukanlah kesempurnaannya dalam mengukur seluruh dimensi kognitif, melainkan **kesadaran akan batasannya sendiri**. Sebagai alat skrining 20 menit, KBIT-2 sangat andal untuk triase cepat populasi normal (misal kriteria inklusi IQ $\ge 70$ pada protokol ADHD *PLOS ONE*, 2025). Namun, menggunakannya untuk mendiagnosis disabilitas intelektual pada anak dengan Sindrom Down adalah pelanggaran etika psikometri berat.
2. **Kerapuhan Arsitektur Sistem:**  
   Pelajaran terbesar dari subtes tunggal *Matrices* adalah: **jangan pernah menggantungkan keputusan kritis pada satu titik kegagalan tunggal (*single point of failure*)**, baik dalam psikometri klinis maupun arsitektur agen AI. Komposit ganda verbal membuktikan bahwa redundansi terukur menghasilkan stabilitas estimasi yang jauh lebih tangguh.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 🐦 Draft Thread X (Twitter)

1/6 Pernahkah kalian melihat model AI pintar mendadak dapat skor 0% di benchmark penalaran matematika cuma gara-gara salah format `\boxed{}`? Di psikometri klinis, fenomena ini punya nama resmi: "Efek Lantai" (Floor Effect) & "False Incompetence". Hari ini di #PsychLearningLab Day 17 PM, kita membedah & membangun engine auditornya! 🧵👇

2/6 KBIT-2 Revised (Pearson, 2022) adalah alat tes IQ cepat (±20 menit) yang sangat populer. Tapi studi Esbensen et al. (2022) menemukan fakta mengejutkan: 37% anak dengan Sindrom Down tertahan di batas bawah terendah (Skor Standar 40). Seluruh varians kemampuan kognitif laten mereka lenyap!

3/6 Mengapa? Karena jika anak dapat raw score 0 atau 1 pada subtes Matrices, norma otomatis memotongnya ke SS=40. Praktisi non-psikometris sering menyimpulkan keliru bahwa anak "tidak punya kapasitas sama sekali" (False Incompetence). Padahal instrumennya yang tuli di batas bawah!

4/6 Masalah bertambah runyam karena Skala Nonverbal KBIT-2 cuma punya SATU subtes tunggal (Matrices). Anak ADHD yang terdistraksi sesaat langsung ambruk skor nonverbalnya, memicu diskrepansi ekstrem (>25 poin). Skala verbalnya selamat karena ditopang komposit 2 subtes.

5/6 Solusinya? Kami merilis paket lengkap:
🐍 Python CLI Engine mandiri (Monte Carlo simulation + Triage 3-Tier)
🌐 Interactive HTML Simulator (Visual histogram SVG pemotongan lantai 37%)
🛡️ JSON Guardrails Evaluasi AI (Multi-Tiered Rubric pencegah Zero-Score Collapse)

6/6 Cek repositori open source-nya di GitHub: `RafaGhassan/psych-learning-lab` (Day 17 PM). Stop menilai manusia maupun agen AI dengan kriteria biner yang menghancurkan varians laten! 🧠💻✨

---

### 📸 Draft Instagram Story (3 Slide)

**[Slide 1 — Pengantar & Masalah]**
- **Visual:** Background gelap laboratorium dengan grafis kurva lonceng terpotong garis merah vertikal di angka 40.
- **Teks Utama:** "Beda Tipis Antara 'Gak Bisa' vs 'Alat Ukurnya yang Tuli' 🧠📉"
- **Subteks:** "Kenapa 37% anak dengan Sindrom Down dapat skor terendah mutlak (SS=40) di tes KBIT-2? Membedah bahaya 'False Incompetence' di Day 17 PM Psych Learning Lab!"

**[Slide 2 — Analogi ke Evaluasi AI]**
- **Visual:** Tangkapan layar kode terminal Python CLI & perbandingan skor biner (0%) vs rubrik bertingkat (75%).
- **Teks Utama:** "Zero-Score Collapse pada Model AI 🤖❌"
- **Subteks:** "Model AI bernalar benar 95%, tapi salah regex regex tutup kurung -> langsung dinilai 0%! Sama persis dengan cacat efek lantai psikometri. Evaluasi yang adil butuh rubrik multi-tiered, bukan string parsing kaku!"

**[Slide 3 — Rilis Praktis & Call to Action]**
- **Visual:** Mockup preview `index.html` interaktif simulator dan tautan GitHub.
- **Teks Utama:** "Live: KBIT-2 Floor Effect & Fragility Simulator 🚀"
- **Subteks:** "Sudah live di GitHub `RafaGhassan/psych-learning-lab`! Dilengkapi simulator Monte Carlo & guardrails evaluasi agen AI. Link di bio!"
- **Sticker:** "Read on GitHub" / "Learn Psychometrics"

</details>
