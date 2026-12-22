# Day 12 (18:00 WIB) — BEI BARS Evidence Grading & Inter-Rater Reliability (IRR) Calibrator

> **Mata Kuliah:** Behavioral Event Interview (BEI / Silabus PSI6513 Kelas B, Pertemuan 13 & 14)  
> **Artefak Praktikal:**
> - Engine CLI (Python stdlib): [`bars_grading_irr_engine.py`](./bars_grading_irr_engine.py)
> - Unit Test Suite (9 Tests, 100% Pass): [`test_bars_grading_irr_engine.py`](./test_bars_grading_irr_engine.py)
> - Interactive Simulator & Calibration Studio: [`index.html`](./index.html)
> - Agent Guardrails & JSON Schema: [`agent_bars_irr_guardrails.json`](./agent_bars_irr_guardrails.json)
> - Metadata Entri: [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi/Praktis yang Diselesaikan

Dalam sains asesmen kompetensi industri dan organisasi (khususnya materi **Pertemuan 13 & 14 Silabus PSI6513 Kelas B** mengenai *Penentuan Skala, Grading Bukti Wawancara BEI, dan Pembuatan Laporan Evidance*), fase penilaian bukti (*evidence grading*) merupakan titik paling rentan terhadap distorsi subjektif. 

Asesor yang tidak terkalibrasi sering kali terjebak dalam:
1. **The "Kami-Trap" & Jargon Halo:** Tertipu oleh kandidat yang fasih menyebutkan istilah teknis mutakhir (*Kubernetes, multi-zone clustering, Big Data*) dan menggunakan kata majemuk *"Kami"*, padahal peran personal kandidat hanyalah kurir pemantau dashboard tanpa analisis otonom.
2. **Verbosity & Passion Bias:** Memberikan skor tinggi pada kandidat yang berbicara panjang lebar, antusias, dan menjual citra diri idealis (*"Saya orangnya pekerja keras dan berorientasi kesempurnaan"*), padahal respon tersebut adalah **False STAR** murni tanpa satu pun insiden masa lalu nyata.
3. **Idiosyncratic Rater Drift:** Angka pada skala Likert konvensional (1 s.d. 5) sangat rentan bias:
   - *Leniency Drift:* Asesor yang bermurah hati menaikkan semua nilai.
   - *Strictness / Severity Drift:* Asesor sinis yang menuntut kandidat harus menyelamatkan seluruh divisi sebelum diberi skor kompeten.
   - *Central Tendency Bias:* Asesor ragu-ragu yang menumpuk semua nilai di tengah (skor 2 atau 3).

```mermaid
flowchart TD
    A["Transkrip Wawancara Mentah"] --> B["1. Linguistic Evidence Auditor<br/>(Isolasi 'Saya' vs 'Kami' + Deteksi Fluff)"]
    B --> C{"Apakah Memenuhi Kriteria STAR?"}
    C -- "False STAR / Normatif" --> D["Level 0: Unverified / Fluff"]
    C -- "Tindakan Personal Faktual" --> E["2. BARS Anchor Matching<br/>(Level 1 s.d. Level 5)"]
    E --> F["3. Target Gap Analysis<br/>(Δ = Skor Teramati - Standar Jabatan)"]
    F --> G["4. Multi-Rater IRR Calibration Studio<br/>(Cohen's & Fleiss' Kappa + Diagnosis Bias)"]
    G --> H["Rekomendasi Keputusan Asesmen Presisi"]
```

Untuk memecahkan kebocoran psikometri ini, dibangun **BEI BARS Evidence Grading & Inter-Rater Reliability (IRR) Calibrator**, sebuah rangkaian alat terintegrasi yang mencakup:
- **Linguistic Evidence Auditor:** Mesin parsing teks yang menghitung rasio kata ganti personal (*I-Words* vs *We-Words*), mengidentifikasi 4 kategori False STAR (opini normatif, citra diri, generalisasi kebiasaan, dan peran pasif), serta mengekstraksi kata kerja aksi dan metrik kuantitatif.
- **BARS Rating Engine (Level 0–5):** Mengaitkan bukti perilaku dengan kamus jangkar perilaku eksplisit (*Behaviorally Anchored Rating Scales*, Smith & Kendall, 1963; Spencer & Spencer, 1993) pada 5 kompetensi inti: *Problem Solving*, *Team Leadership*, *Integrity & Ethical Courage*, *Achievement Orientation*, dan *Adaptability*.
- **Competency Gap Analyzer:** Menghitung selisih $\Delta = L_{\text{observed}} - L_{\text{target}}$ untuk menentukan status *"Memenuhi Standar"*, *"Melampaui Standar"*, atau *"Di Bawah Standar"*, serta merumuskan pertanyaan *probing* dan rekomendasi *Individual Development Plan (IDP)*.
- **Inter-Rater Reliability (IRR) & Bias Engine:** Menghitung koefisien kesepakatan **Cohen's Kappa ($\kappa$)** untuk pasangan penilai dan **Fleiss' Kappa** untuk panel multi-penilai (termasuk model AI), serta mendiagnosis deviasi rater drift secara otomatis.

---

## 2. Cara Menjalankan & Menggunakan Seluruh Artefak

### A. Menjalankan Python CLI Mini-Tool (`bars_grading_irr_engine.py`)

Aplikasi CLI ditulis menggunakan **100% Python Standard Library** tanpa dependensi eksternal:

```bash
# Masuk ke direktori entri
cd /home/antigravity/RafaGhassan/psych-learning-lab/days/day-12-pm-bars-grading-irr-engine

# 1. Menampilkan menu bantuan dan opsi perintah
python3 bars_grading_irr_engine.py --help

# 2. Menjalankan evaluasi transkrip langsung (contoh Problem Solving target Level 3)
python3 bars_grading_irr_engine.py grade \
  --transcript "Saat server down, saya membedah arsitektur bug di database dan menyelesaikannya dalam 2 hari." \
  --competency problem_solving \
  --target 3

# 3. Menjalankan pengujian 5 kasus benchmark standar secara mendalam
python3 bars_grading_irr_engine.py benchmark --verbose

# 4. Menghitung Inter-Rater Reliability (Cohen's & Fleiss' Kappa) dan diagnosis bias rater
python3 bars_grading_irr_engine.py irr
```

Output CLI menyediakan audit linguistik lengkap, deteksi perangkap bias, justifikasi terkalibrasi, hingga rekomendasi IDP.

### B. Menjalankan Unit Test Suite (`test_bars_grading_irr_engine.py`)

Suite pengujian unit mencakup 9 kasus uji independen yang memvalidasi ketepatan algoritma psikometri:

```bash
python3 test_bars_grading_irr_engine.py -v
```

Hasil verifikasi:
```text
test_all_benchmark_cases (__main__.TestBARSGraderAndBenchmark.test_all_benchmark_cases) ... ok
test_verdict_states (__main__.TestBARSGraderAndBenchmark.test_verdict_states) ... ok
test_clean_star_extraction (__main__.TestEvidenceAuditor.test_clean_star_extraction) ... ok
test_fluff_and_self_concept_detection (__main__.TestEvidenceAuditor.test_fluff_and_self_concept_detection) ... ok
test_we_trap_detection (__main__.TestEvidenceAuditor.test_we_trap_detection) ... ok
test_cohen_kappa_partial_agreement (__main__.TestIRRCalculator.test_cohen_kappa_partial_agreement) ... ok
test_cohen_kappa_perfect_agreement (__main__.TestIRRCalculator.test_cohen_kappa_perfect_agreement) ... ok
test_fleiss_kappa_calculation (__main__.TestIRRCalculator.test_fleiss_kappa_calculation) ... ok
test_rater_bias_diagnostics (__main__.TestIRRCalculator.test_rater_bias_diagnostics) ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.021s

OK
```

### C. Menggunakan Single-File Interactive Simulator (`index.html`)

Buka file [`index.html`](./index.html) langsung di peramban web modern tanpa proses build atau instalasi Node.js. Simulator ini menyediakan 4 tab interaktif:
1. **Live BARS Grader & Evidence Auditor:** Pemilih kasus benchmark siap pakai, live text editor, penghitung rasio Kami/Saya, meteran risiko False STAR, identifikasi kata kerja aksi/metrik kuantitatif, serta kalkulasi gap standar jabatan secara real-time.
2. **IRR & Multi-Judge Calibration Studio:** Matriks penilaian 5 penilai/model (Senior, Junior, Strict, LLM Raw, LLM Calibrated), kalkulasi langsung Fleiss' Kappa, Cohen's Kappa terhadap *gold consensus*, serta kartu diagnosis *rater drift*.
3. **BARS Competency Matrix Reference:** Tabel referensi lengkap jangkar perilaku Level 0 s.d. Level 5 untuk 5 kompetensi manajerial utama.
4. **AI Agent Prompt & Guardrails:** Template *system prompt* terstruktur dengan aturan batasan negatif (*negative constraints*) dan skema JSON yang dapat disalin dengan satu klik.

---

## 3. Koneksi ke AI & Agentic Systems

Penerapan metodologi BARS dan kalibrasi IRR ini memecahkan krisis fundamental dalam arsitektur AI modern, khususnya pada paradigma **LLM-as-a-Judge** dan pembuatan dataset **RLHF / DPO**:

```mermaid
graph LR
    subgraph "Sistem Evaluasi AI Naif"
        A1["Prompt LLM Judge Umum:<br/>'Nilai kemampuan pemecahan masalah dari 1-5'"] --> A2["Terkena Verbosity & Sycophancy Trap<br/>(Terpukau Jargon & Format Panjang)"]
        A2 --> A3["Skor Menggelembung (Fleiss' κ = -0.015)<br/>Evaluasi Tidak Reliabel"]
    end
    subgraph "Sistem Evaluasi AI Berjangkar (BARS)"
        B1["Prompt BARS Guardrails + Step CoT"] --> B2["Isolasi 'Saya' vs 'Kami' + Eliminasi False STAR"]
        B2 --> B3["Grading Berjangkar Level 0-5 (Cohen's κ = 1.00)<br/>Dataset RLHF/DPO Terkalibrasi"]
    end
```

### 1. Menjinakkan Verbosity & Length Bias pada LLM-as-a-Judge
Riset evaluasi LLM terkini (seperti MT-Bench oleh Zheng et al., 2023, dan AlpacaEval 2.0 oleh Dubois et al., 2024) membuktikan bahwa model bahasa frontier cenderung memenangkan respon yang panjang, fasih, dan terdengar intelektual, meskipun konten faktualnya kosong. 

Dalam simulasi benchmark tool ini:
- **LLM Judge Tanpa Guardrail (`LLM_Judge_Raw_Prompt`)** memberikan skor **Level 4** pada kasus `BARS-TC-001` (hanya karena kandidat memaparkan jargon Kubernetes) dan skor **Level 3** pada `BARS-TC-004` (hanya karena retorika semangat kerja keras). Akibatnya, nilai kesepakatan Cohen's Kappa model ini anjlok ke $\kappa = -0{,}39$ (lebih buruk daripada tebakan acak).
- Sebaliknya, dengan menyuntikkan artefak [`agent_bars_irr_guardrails.json`](./agent_bars_irr_guardrails.json), LLM Judge dipaksa mengekstraksi tindakan personal terlebih dahulu dan mendiskualifikasi klaim kosong ke **Level 0/1**, sehingga mencapai kesepakatan sempurna ($\kappa = 1{,}00$) terhadap konsensus ahli.

### 2. Standar Kelaikan Reliabilitas Data RLHF / DPO ($\kappa \ge 0{,}70$)
Saat melatih model menggunakan *Direct Preference Optimization (DPO)* atau *Reinforcement Learning from Human Feedback (RLHF)*, anotator manusia dan hakim AI harus memiliki kesepakatan antar-penilai yang tinggi. Jika Fleiss' Kappa berada di bawah $0{,}70$, *reward model* yang dilatih akan menyerap *rater noise* dan menghasilkan halusinasi evaluasi. Modul kalkulator IRR dalam repositori ini dapat dijadikan gating otomatis (*MLOps evaluation gate*) sebelum dataset training disetujui.

---

## 4. Catatan Proses & Refleksi

- **Integrasi Disiplin Psikologi Industri & Rekayasa Perangkat Lunak:** Membangun alat ini membuktikan bahwa tantangan terbesar evaluasi AI bukanlah pada ukuran model (*parameter scale*), melainkan pada ketajaman definisi operasional (*behavioral anchoring*). Skala Likert numerik tanpa jangkar perilaku menghasilkan kekacauan psikometrik, baik pada penilai manusia maupun agen LLM.
- **Isolasi Linguistik sebagai Filter Pertama:** Menambahkan deteksi otomatis terhadap *"Kami-Trap"* dan pemisahan kalimat tindakan aktif terbukti menjadi filter paling efektif untuk memangkas respon normatif (*false positives*) sebelum proses pencocokan level BARS dilakukan.
- **Kemandirian Stdlib Python:** Membangun kalkulasi statistik Cohen's Kappa, Fleiss' Kappa, analisis varians, dan korelasi Pearson murni menggunakan modul bawaan Python (`math`, `re`, `dataclasses`, `json`) memastikan alat ini dapat dijalankan di lingkungan produksi mana pun tanpa beban dependensi eksternal.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draft Postingan X (Twitter)
> Mengapa LLM-as-a-Judge sering gagal dan memberi skor tinggi pada respon yang sebenarnya kosong? 🤔
>
> Jawabannya ada di Psikometri Industri: **Verbosity Bias & The 'We'-Trap**. 
>
> Di Day 12 @psych-learning-lab, saya merilis **BEI BARS Evidence Grading & Inter-Rater Reliability (IRR) Calibrator** (Silabus PSI6513):
> 1. Membedah transkrip wawancara: memisahkan aksi nyata "Saya" vs klaim tim "Kami"
> 2. Eliminasi False STAR (retorika normatif & jargon)
> 3. Grading 6 level BARS (Level 0 s.d. 5) & Analisis Kesenjangan Standar Jabatan
> 4. Kalkulasi Cohen's & Fleiss' Kappa untuk mengaudit rater drift pada manusia & model AI.
>
> Dilengkapi CLI Python stdlib, 9 unit tests (100% pass), simulator interaktif HTML, dan JSON guardrails!
>
> 🔗 Repo & live demo: https://github.com/RafaGhassan/psych-learning-lab
>
> #Psychometrics #AIEval #LLMJudge #BehavioralEventInterview #BuildInPublic

---

### Draft Konten Instagram Carousel / 3-Slide Story
- **Slide 1 (Hook / Cover):**
  - *Headline:* "Kenapa Jawaban Panjang Sering Menipu Asesor & AI Judge?"
  - *Subtext:* Pembedahan Bukti Wawancara BEI & Solusi BARS (Silabus PSI6513).
  - *Visual:* Ilustrasi kontras antara kandidat yang berbicara penuh istilah keren vs kandidat yang punya tindakan konkret.
- **Slide 2 (The Core Framework):**
  - *Headline:* "Linguistic Audit & 6-Level BARS Anchor"
  - *Poin Utama:*
    - ⚠️ **Kami-Trap:** Klaim tim tanpa bukti peran personal = Maksimal Level 1.
    - 🛑 **False STAR:** Opini "saya orangnya rajin" = Level 0 (Unverified).
    - 🎯 **Gap Analysis:** $\Delta = \text{Skor Teramati} - \text{Standar Jabatan}$.
    - 📊 **Audit Kappa:** Skor valid hanya bila Cohen's / Fleiss' $\kappa \ge 0{,}70$.
- **Slide 3 (Takeaway & Action):**
  - *Headline:* "Praktikal & Open Source!"
  - *Isi:* Telah dirilis mini-tool CLI Python mandiri, simulator HTML interaktif tanpa build step, dan prompt guardrails untuk kalibrasi LLM-as-a-Judge.
  - *Call to Action:* Cek repositori `RafaGhassan/psych-learning-lab` (Day 12 PM)!

</details>
