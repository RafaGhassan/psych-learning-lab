# Day 11 (18:00 WIB) — Cognitive Screener vs Full Battery Concurrency Auditor: Discrepancy Margin Engine ($SE_{\text{diff}}$), Glass's $\Delta$ Score Inflation Normalizer, & Two-Tier AI Benchmark Gating Suite

> **Domain:** Psikometri Kognitif Empiris × AI Benchmark Auditing & MLOps CI/CD Gating  
> **Mata Kuliah / Sumber:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) — `DergiPark_2022_Concurrent_Validity_KBIT-2_and_WISC-IV.pdf` (Sait Uluç & Ferhunde Öktem, 2023, *Psikoloji Çalışmaları - Studies in Psychology*, 43(1), 117–140)  
> **Companion Deliverables:**  
> 1. [screener_battery_concurrency_auditor.py](./screener_battery_concurrency_auditor.py) *(Python CLI Mini-Tool — zero-dependency, stdlib only)*  
> 2. [test_screener_battery_concurrency_auditor.py](./test_screener_battery_concurrency_auditor.py) *(Unit Test Suite — 8 tests, 100% pass)*  
> 3. [index.html](./index.html) *(Interactive Single-File HTML Simulator & Visual Auditor)*  
> 4. [agent_concurrency_guardrails.json](./agent_concurrency_guardrails.json) *(Structured AI Agent Prompt, Negative Constraints, & Few-Shot Rubric)*  

---

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│               ARSITEKTUR AUDIT VALIDITAS KONKUREN & TWO-TIER EVALUATION GATING         │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ TIER 1: FAST COGNITIVE SCREENER (15–30 Menit)                                          │
│ KBIT-2 Composite / Quick Proxy AI Evals (MMLU-mini, 5-shot GSM8K)                     │
│ • Fokus sempit: Pengetahuan Leksikal (Gc) & Penalaran Matriks (Gf)                    │
│ • Untimed, stimulus-in-view, bebas beban eksekutif aktif                              │
│ • Rerata Sampel: 98,58 (SD = 10,83) ──► INFLASI SISTEMATIK: +9,02 Poin                │
│                                                                                        │
│                                │ (Triage: Pruning Checkpoint Gagal)                   │
│                                ▼                                                       │
│ ┌────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ MESIN KALIBRASI DISKREPANSI EMPIRIS (Uluç & Öktem, 2023)                           │ │
│ │ • Effect Size: Glass's Δ = +0,634 SD (> 0,6 SD / Cohen's d = 0,723)                │ │
│ │ • Standar Galat Diskrepansi: SE_diff = √(SEM_s² + SEM_b²) = 3,84 Poin              │ │
│ │ • Batas Kritis Disparitas: Crit_95 = 7,52 Poin | Crit_99 = 9,90 Poin               │ │
│ │ • Koreksi Prediksi Regresi: WISC' = 0,8711(KBIT) + 3,69 (R² = 0,41)                │ │
│ │ • Executive Cognitive Drag: (VCI + PRI)/2 - (WMI + PSI)/2                          │ │
│ └────────────────────────────────────────────────────────────────────────────────────┘ │
│                                │ (Audit Batas Kritis Diskrepansi)                     │
│                                ▼                                                       │
│ TIER 2: COMPREHENSIVE BATTERY CERTIFICATION (60–90+ Menit)                             │
│ WISC-IV FSIQ / Frontier Multi-Turn Agentic Suite (SWE-bench Verified)                 │
│ • Spektrum Lengkap CHC: Gc, Gf, Working Memory (Gsm), Processing Speed (Gs)          │
│ • Menanggung 'State-Tax' / Pajak Eksekutif: Memori multi-turn & latensi eksekusi     │
│ • Rerata Sampel: 89,56 (SD = 14,74) ──► Menarik turun skor (Cognitive Drag)           │
│ • KEPUTUSAN: PASSED_CONGRUENT (Siap Rilis) vs TIER_2_BLOCKED (Kontaminasi / Overclaim) │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

```mermaid
flowchart TD
    subgraph Input["Input Data Asesmen"]
        S["Skor Screener Ringkas<br/>(KBIT-2 Composite / Fast AI Proxy)"]
        B["Skor Baterai Penuh<br/>(WISC-IV FSIQ / Frontier Suite)"]
        SubIdx["Sub-Indeks Baterai:<br/>VCI (Gc), PRI (Gf/Gv), WMI (Gsm), PSI (Gs)"]
    end

    subgraph Engine["Mesin Kalkulasi Diskrepansi Psikometrik"]
        Diff["Selisih Absolut: Δ = Screener - Battery"]
        Glass["Glass's Delta:<br/>Δ / SD_battery (SD = 14,74)"]
        SEDiff["Standard Error of Difference:<br/>SE_diff = √(SEM_s² + SEM_b²) = 3,84"]
        Drag["Executive Drag (Pajak Kognitif):<br/>(VCI+PRI)/2 - (WMI+PSI)/2"]
        Reg["Prediksi Regresi Linier:<br/>WISC' = 0,8711(KBIT) + 3,69"]
    end

    subgraph Decision["Evaluasi Batas Kritis & Two-Tier Gating"]
        Crit95{"|Δ| > 1,96 × SE_diff<br/>(> 7,52 Poin?)"}
        Crit99{"Δ > 2,58 × SE_diff<br/>(> 9,90 Poin?)"}
        Pass["✅ PASSED_CONGRUENT<br/>Tier 2 Certified / Siap Rilis"]
        Warn["⚠️ SYSTEMATIC_INFLATION_WARNING<br/>Flagged Review / Koreksi Penempatan"]
        Block["🚨 CRITICAL_CONTAMINATION_OR_OVERCLAIM<br/>Tier 2 Blocked / Dugaan Kebocoran Benchmark"]
    end

    S & B --> Diff
    B --> Glass
    S & B --> SEDiff
    SubIdx --> Drag
    S --> Reg

    Diff & SEDiff --> Crit95
    Crit95 -- "Tidak" --> Pass
    Crit95 -- "Ya" --> Crit99
    Crit99 -- "Tidak (7,52 < Δ ≤ 9,90)" --> Warn
    Crit99 -- "Ya (Δ > 9,90)" --> Block
```

---

## 1. Apa yang Dibangun & Masalah yang Diselesaikan

Dalam slot pagi (Day 11 06:00 WIB), kita membedah studi seminal oleh **Sait Uluç & Ferhunde Öktem (2023)** yang menguji validitas konkuren antara instrumen skrining kognitif ringkas (*KBIT-2*, 20 menit) dan baterai diagnostik penuh (*WISC-IV*, 90 menit) pada 103 anak sekolah.

Studi tersebut mengungkap paradoks psikometri yang sangat krusial:
1. Meskipun kedua instrumen memiliki **korelasi linier yang kuat** ($r = 0{,}64, p < 0{,}001$),
2. Screener ringkas menghasilkan **inflasi skor sistematik yang sangat masif**: peserta mencetak rerata **$+9{,}02$ poin lebih tinggi** pada KBIT-2 ($98{,}58$) dibanding WISC-IV ($89{,}56$), dengan *effect size* **Glass's $\Delta = 0{,}634$** ($> 0{,}6$ SD / $t = 8{,}20, p < 0{,}001$).
3. Penyebab utamanya adalah **Blind Spot Konstruk**: screener hanya menguji pengetahuan leksikal ($Gc$) dan penalaran visual bebas waktu ($Gf$), tetapi **membebaskan peserta dari beban eksekutif aktif**—yaitu Memori Kerja (*Working Memory Index / Gsm*) dan Kecepatan Pemrosesan (*Processing Speed Index / Gs*).

### Masalah Praktis yang Diselesaikan
- **Di Dunia Psikologi Klinis & Pendidikan:**  
  Praktisi sering tergoda menggunakan skor KBIT-2 secara naif sebagai pengganti WISC-IV karena hemat waktu (15 menit vs 90 menit). Kesalahan ini sangat berbahaya: seorang anak dengan FSIQ riil $68$ (Disabilitas Intelektual) dapat mencetak skor $77$ pada screener, sehingga haknya atas intervensi pendidikan khusus dicabut secara keliru (*false negative diagnosis*).
- **Di Dunia AI Benchmarking & MLOps:**  
  Tim AI sering mengalami **"The Fast Proxy Benchmark Illusion"**: model berukuran 7B/8B yang mencetak akurasi $80\%$ pada benchmark pilihan ganda cepat (MMLU-mini atau 5-shot QA) langsung dipromosikan ke publik sebagai "setara GPT-4", namun begitu dideploy ke tugas *multi-turn agentic* (seperti SWE-bench atau manipulasi repositori nyata), performanya anjlok ke $30\%$. Model mengalami keruntuhan karena benchmark cepat membebaskan model dari **Pajak Eksekutif Komputasional (*The Missing State-Tax*)**.

Untuk menyelesaikan kedua masalah ini secara terintegrasi, kita membangun **Cognitive Screener vs Full Battery Concurrency Auditor**:
1. **Python CLI Mini-Tool (`screener_battery_concurrency_auditor.py`):** Mesin kalkulasi berstandar industri berbasis Python stdlib murni untuk mengaudit profil kognitif, mengkuantifikasi Glass's $\Delta$, menghitung batas kritis $SE_{\text{diff}}$, mendeteksi *Executive Cognitive Drag*, dan mensimulasikan *Two-Tier MLOps Evaluation Gating*.
2. **Interactive HTML Simulator (`index.html`):** Dasbor interaktif visual satu berkas (*zero dependency*) dengan slider interaktif, meteran diskrepansi real-time, visualisasi alur *Two-Tier Gating*, dan pemuat preset kasus nyata.
3. **Structured AI Agent System Prompt & Guardrails (`agent_concurrency_guardrails.json`):** Skema aturan evaluasi mesin dengan batasan negatif ketat (*negative constraints*) dan contoh *few-shot* evaluasi model AI.

---

## 2. Komponen Teknis & Cara Menggunakan Artefak

### A. Python CLI Mini-Tool (`screener_battery_concurrency_auditor.py`)

Skrip ini dibangun sepenuhnya menggunakan pustaka standar Python 3 (`argparse`, `dataclasses`, `math`, `json`, `sys`, `typing`, `enum`) tanpa ketergantungan pihak ketiga.

#### 1. Menampilkan Bantuan & Dokumentasi Argumen
```bash
python3 days/day-11-pm-screener-battery-concurrency-auditor/screener_battery_concurrency_auditor.py --help
```

#### 2. Menjalankan Preset Sampel Empiris Uluç & Öktem (2023)
```bash
python3 days/day-11-pm-screener-battery-concurrency-auditor/screener_battery_concurrency_auditor.py --preset uluc-normative
```
*Output mencakup:*
- Selisih Skor: $+9{,}02$ Poin
- Glass's Delta: $+0{,}612$ SD (Acuan SD WISC = $14{,}74$)
- Standard Error of Difference ($SE_{\text{diff}}$): $3{,}84$ Poin
- Nilai Kritis 95% ($1{,}96 \times SE_{\text{diff}}$): $7{,}52$ Poin *(SIGNIFIKAN)*
- Nilai Kritis 99% ($2{,}58 \times SE_{\text{diff}}$): $9{,}90$ Poin
- Estimasi Prediksi Regresi FSIQ: $89{,}56$
- Status Gating: `[TIER_2_FLAGGED_REVIEW]` (Verdik: `SYSTEMATIC_INFLATION_WARNING`)

#### 3. Mengaudit Profil Klinis Mandiri (Single Profile Audit)
```bash
python3 days/day-11-pm-screener-battery-concurrency-auditor/screener_battery_concurrency_auditor.py \
  --audit \
  --screener 114.0 \
  --battery 92.0 \
  --vci 112.0 \
  --pri 116.0 \
  --wmi 74.0 \
  --psi 72.0 \
  --id "subjek-klinis-01" \
  --label "Kasus ADHD / Defisit Memori Kerja"
```
*Hasil:* Terdeteksi **Executive Drag** sebesar $+41{,}0$ poin $((112+116)/2 - (74+72)/2)$, dan selisih $+22{,}0$ poin memicu verdik `CRITICAL_CONTAMINATION_OR_OVERCLAIM` (Status: `TIER_2_BLOCKED`).

#### 4. Menjalankan Simulasi Two-Tier MLOps Gating Pipeline
```bash
python3 days/day-11-pm-screener-battery-concurrency-auditor/screener_battery_concurrency_auditor.py \
  --simulate-ai-gating \
  --num-checkpoints 15 \
  --tier1-cutoff 72.0
```

#### 5. Ekspor Hasil ke Format JSON atau Markdown
```bash
# Ekspor semua preset ke JSON:
python3 days/day-11-pm-screener-battery-concurrency-auditor/screener_battery_concurrency_auditor.py --all-presets --json

# Simpan laporan markdown terstruktur:
python3 days/day-11-pm-screener-battery-concurrency-auditor/screener_battery_concurrency_auditor.py --all-presets --report-md /tmp/laporan_audit.md
```

---

### B. Unit Test Suite (`test_screener_battery_concurrency_auditor.py`)

Seluruh logika matematika dan alur keputusan diuji secara komprehensif melalui 8 modul pengujian unit:
```bash
python3 days/day-11-pm-screener-battery-concurrency-auditor/test_screener_battery_concurrency_auditor.py -v
```
*Hasil Verifikasi:*
```
test_adhd_critical_verdict ... ok
test_cli_execution_json ... ok
test_executive_drag ... ok
test_frontier_balanced_preset ... ok
test_regression_prediction ... ok
test_sem_and_se_diff_calculation ... ok
test_simulation_pipeline ... ok
test_uluc_normative_preset ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.062s

OK (100% Passed, 0 Errors)
```

---

### C. Interactive HTML Simulator (`index.html`)

Berkas `index.html` adalah dasbor web visual interaktif satu berkas tanpa *dependency*, tanpa pustaka eksternal, dan dapat langsung dibuka di browser apa pun:
- **Slider Interaktif:** Atur skor *Screener* (40–160) dan *Battery* (40–160), serta dekomposisi 4 indeks WISC-IV (VCI, PRI, WMI, PSI).
- **Live Discrepancy Gauge:** Menghitung selisih poin ($\Delta$), Glass's $\Delta$, nilai $SE_{\text{diff}}$, dan *Executive Cognitive Drag* secara instan saat slider digeser.
- **Dynamic Verdict Banner:** Berubah warna otomatis (Hijau: `PASSED_CONGRUENT`, Kuning: `SYSTEMATIC_INFLATION_WARNING`, Merah: `CRITICAL_CONTAMINATION_OR_OVERCLAIM`).
- **Interactive MLOps Table:** Menampilkan tabel simulasi 10 checkpoint model AI dengan tombol muat ulang interaktif.
- **One-Click Presets:** Muat kasus empiris Uluç & Öktem (2023), profil ADHD, model AI 7B terkontaminasi, hingga model *Frontier Golden*.

---

### D. Structured AI Agent Guardrails (`agent_concurrency_guardrails.json`)

Berkas ini menyediakan spesifikasi JSON Schema dan instruksi sistem untuk agen AI yang bertugas mengaudit performa model bahasa:
- **Negative Constraints:** Larangan keras meloloskan model hanya bermodal skor screener cepat; larangan merata-ratakan skor jika diskrepansi signifikan; larangan memotong evaluasi *Working Memory*.
- **Two-Tier Pipeline Architecture:** Spesifikasi batas waktu, biaya komputasi, dan kriteria kelulusan untuk Tier 1 (Fast Screener Gate) dan Tier 2 (Full Battery Certification).
- **Few-Shot Examples:** 2 skenario evaluasi lengkap dengan *reasoning traces* dan verdik audit.

---

## 3. Formulasi Matematika & Dasar Psikometrik

### 1. Effect Size Inflasi: Glass's $\Delta$
Karena varians instrumen skrining ringkas KBIT-2 ($SD = 10{,}83$) berbeda secara signifikan dengan instrumen baku WISC-IV ($SD = 14{,}74$), indeks *effect size* yang valid secara metodologis adalah **Glass's $\Delta$** (menggunakan standar deviasi instrumen kontrol/baku sebagai penyebut):

$$\text{Glass's } \Delta = \frac{M_{\text{screener}} - M_{\text{battery}}}{SD_{\text{battery}}} = \frac{98{,}58 - 89{,}56}{14{,}74} = +0{,}634\text{ SD}$$

### 2. Standar Galat Diskrepansi ($SE_{\text{diff}}$)
Untuk menguji apakah perbedaan antara dua skor tes pada individu yang sama merupakan perbedaan riil atau sekadar fluktuasi galat pengukuran:

$$\text{SEM}_{\text{screener}} = SD_s \sqrt{1 - r_{xx,s}} = 10{,}83 \sqrt{1 - 0{,}93} \approx 2{,}865$$
$$\text{SEM}_{\text{battery}} = SD_b \sqrt{1 - r_{yy,b}} = 14{,}74 \sqrt{1 - 0{,}97} \approx 2{,}553$$
$$SE_{\text{diff}} = \sqrt{\text{SEM}_s^2 + \text{SEM}_b^2} = \sqrt{2{,}865^2 + 2{,}553^2} \approx 3{,}838\text{ Poin}$$

- **Nilai Kritis $95\%$ ($p < 0{,}05$):** $1{,}96 \times SE_{\text{diff}} = 7{,}52\text{ Poin}$
- **Nilai Kritis $99\%$ ($p < 0{,}01$):** $2{,}58 \times SE_{\text{diff}} = 9{,}90\text{ Poin}$

### 3. Persamaan Prediksi Regresi Linier Empiris
Dari korelasi konkuren $r = 0{,}64$, kemiringan regresi ($b$) dan konstanta ($a$) dihitung:

$$b = r \times \frac{SD_Y}{SD_X} = 0{,}64 \times \frac{14{,}74}{10{,}83} \approx 0{,}8711$$
$$a = M_Y - (b \times M_X) = 89{,}56 - (0{,}8711 \times 98{,}58) \approx 3{,}69$$
$$\widehat{\text{WISC}} = 0{,}8711 \times (\text{KBIT}) + 3{,}69$$

### 4. Executive Cognitive Drag (Pajak Eksekutif)
$$\text{Core Cognitive Index (CCI)} = \frac{\text{VCI} + \text{PRI}}{2}$$
$$\text{Executive Tax Index (ETI)} = \frac{\text{WMI} + \text{PSI}}{2}$$
$$\text{Executive Drag} = \text{CCI} - \text{ETI}$$

---

## 4. Koneksi ke AI & Agentic Systems

```
+---------------------------------------------------------------------------------------+
│                 PARALELISME PSIKOMETRI EMPIRIS × REKAYASA SISTEM AGEN AI              │
+---------------------------------------------------------------------------------------+
│ Psikometri Kognitif (Uluç & Öktem, 2023)    │ Rekayasa Sistem Agen AI (MLOps CI/CD)   │
+---------------------------------------------+-----------------------------------------+
│ Brief Screener (KBIT-2, 20 Menit)           │ Fast Proxy Benchmark (MMLU-mini, 5-shot)│
│ Full Battery (WISC-IV, 90 Menit)            │ Frontier Agentic Suite (SWE-bench)      │
│ Inflasi Skor Screener (+9 Poin / 0,63 SD)   │ Proxy Score Inflation (+20-40% Akurasi) │
│ Absennya Working Memory (Gsm)               │ Missing Multi-Turn Context Tracking     │
│ Absennya Processing Speed (Gs)              │ Missing Tool-Execution & Latency Loops  │
│ Method Variance (R² = 37-45%)               │ Prompt Format Sensitivity & MCQ Hacks   │
│ False Normal Risk (IQ 68 dihitung 77)       │ Catastrophic Deployment Failure (7B/8B) │
│ Two-Tier Assessment Architecture            │ CI/CD Checkpoint Pruning Pipeline       │
+---------------------------------------------------------------------------------------+
```

### 1. Ilusi Fast-Proxy Benchmark & Amnesia Konteks Multi-Turn
Dalam pengembangan model AI modern, mengevaluasi model pada baterai agen penuh (seperti SWE-bench atau WebArena) memakan biaya ratusan dolar dan waktu berjam-jam per *run*. Akibatnya, tim rekayasa beralih ke *fast proxy benchmarks* (seperti MMLU-mini atau kuis pilihan ganda 100 soal).

Model berukuran kecil (7B/8B) sering kali mencetak akurasi mengagumkan ($80\%$) pada *proxy* tersebut. Namun, persis seperti anak yang mencetak IQ tinggi di KBIT-2 tetapi anjlok di WISC-IV, model 7B tersebut **hanya unggul karena dibebaskan dari Pajak Eksekutif (*State-Tax Free*)**:
- Pada proxy benchmark, konteks hanya 10–20 baris token, satu giliran (*single-turn*), dan tanpa manipulasi state eksternal.
- Pada sistem agen nyata, model harus mengelola KV-cache puluhan ribu token, melacak perubahan variabel di berbagai berkas, dan menahan interferensi instruksi panjang. Model kecil tanpa kapasitas representasi *Working Memory* laten ($Gsm$ AI) akan mengalami **amnesia konteks katastropik**.

### 2. Arsitektur Two-Tier Evaluation Gating
Untuk mencegah rilis model yang mengalami ilusi ini, suite `screener_battery_concurrency_auditor.py` mengimplementasikan arsitektur *Two-Tier MLOps Evaluation Gating*:
1. **Tier 1 (Fast Screener Gate):** Menjalankan evaluasi berbiaya rendah ($<\$1$, durasi $<5$ menit) untuk memangkas (*pruning*) $80\%-90\%$ kandidat checkpoint latihan yang gagal sintaksis atau defisit pengetahuan dasar.
2. **Tier 2 (Comprehensive Battery Certification):** Menguji $10\%-20\%$ kandidat terbaik pada baterai interaktif multi-turn.
3. **Audit Margin Diskrepansi ($SE_{\text{diff}}$):** Jika selisih antara performa Tier 1 dan Tier 2 melampaui $2{,}58 \times SE_{\text{diff}}$, sistem CI/CD **langsung memblokir rilis model** (`TIER_2_BLOCKED`) dan menandai adanya kontaminasi data pelatihan (*benchmark leakage*) atau kerapuhan memori eksekutif.

---

## 5. Catatan Proses & Refleksi

Membangun instrumen praktis untuk Day 11 slot sore ini mempertegas satu pelajaran fundamental: **efisiensi yang mengorbankan konstruk adalah ilusi yang berbahaya.**

Dalam psikometri klasik, tergoda oleh tes 15 menit yang berkorelasi $r = 0{,}64$ dengan tes 90 menit bisa berujung pada malpraktik klinis yang mengubah jalan hidup seorang anak. Nilai korelasi yang tampak meyakinkan ternyata menyembunyikan selisih 9 poin IQ dan *effect size* Glass's delta sebesar $0{,}634$—sebuah deviasi yang melampaui separuh standar deviasi.

Di ekosistem kecerdasan buatan, kita menyaksikan pengulangan sejarah yang identik. Papan peringkat (*leaderboards*) dipenuhi model-model yang mengklaim keunggulan superlatif berdasarkan benchmark kilat, sementara di lapangan para insinyur mengeluhkan model yang "amnesia" dan "berputar-putar tanpa solusi" saat diserahi tugas dunia nyata. Ketiadaan *Working Memory* ($Gsm$) dan *Processing Speed* ($Gs$) dalam evaluasi kilat adalah akar dari semua kekacauan ini.

Dengan memadukan formula psikometrik klasik ($SE_{\text{diff}}$, Glass's $\Delta$, dan dekomposisi regresi CHC) ke dalam perkakas CLI mandiri dan simulator web interaktif, kita tidak hanya mendokumentasikan teori, tetapi menciptakan alat audit operasional yang dapat langsung dipakai untuk menjaga integritas sistem evaluasi AI modern.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Post X (Twitter)
> 🚨 Kenapa model AI 7B yang skor MMLU-nya 80%+ sering langsung lumpuh saat disuruh ngoding di repo nyata?
> 
> Riset psikometri Sait Uluç & Ferhunde Öktem (2023) punya jawabannya: "The Fast Proxy Illusion".
> 
> Saat tes ringkas 20 mnt (KBIT-2) dibandingkan dg tes lengkap 90 mnt (WISC-IV):
> • Korelasinya kuat (r = 0.64)
> • TAPI skor screener menggelembung +9.02 POIN LEBIH TINGGI (Glass's Δ = 0.634 SD / p < .001)!
> 
> Kenapa? Karena screener bebas dari 'Pajak Kognitif' Working Memory (Gsm) dan Processing Speed (Gs).
> 
> Untuk Day 11 (18:00 WIB) di psych-learning-lab, saya merilis "Cognitive Screener vs Full Battery Concurrency Auditor":
> 1. CLI tool (Python stdlib murni): hitung Glass's Δ, SE_diff (3.84 pts), & Executive Drag.
> 2. Single-file interactive HTML simulator lengkap dengan slider & live gauge.
> 3. Two-Tier MLOps Gating Pipeline buat ngeblok model terkontaminasi sebelum rilis!
> 
> Cek kodenya di repo: https://github.com/RafaGhassan/psych-learning-lab
> 
> #Psychometrics #AIEvals #LLM #MLOps #AgenticAI #BuildInPublic

### Draf Konten IG Story (3 Slides)
- **Slide 1 (Hook & Fenomena):**
  - *Visual:* Tangkapan layar dasbor `index.html` dengan gauge merah bertuliskan "+9.02 Poin Discrepancy (Glass's Δ = 0.634)".
  - *Teks:* "Tes kognitif 20 menit bikin skor peserta 9 poin lebih tinggi dibanding tes 90 menit? Studi Uluç & Öktem (2023) membuktikan korelasi r = 0.64 tidak menjamin kesetaraan absolut!"
- **Slide 2 (Akar Masalah Kognitif & AI):**
  - *Visual:* Diagram dekomposisi CHC: Core Cognitive (Gc + Gf) vs Executive Drag (Working Memory Gsm + Speed Gs).
  - *Teks:* "Kenapa skornya melonjak? Karena screener membebaskan peserta dari 'Pajak Memori Kerja'. Di AI, model 7B juga tampak jenius di kuis pilihan ganda statis, tapi langsung amnesia saat harus ngoding multi-turn di SWE-bench!"
- **Slide 3 (Solusi Rekayasa & Call-to-Action):**
  - *Visual:* Terminal CLI yang menjalankan `screener_battery_concurrency_auditor.py` dengan verdik `TIER_2_BLOCKED`.
  - *Teks:* "Solusi: Two-Tier MLOps Gating & formula ambang batas SE_diff! Checkpoint yang melonjak di proxy benchmark langsung diblokir sebelum masuk produksi. Live tool & simulator Day 11 (18:00 WIB) sudah tayang di GitHub `psych-learning-lab`!"
</details>
