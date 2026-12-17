# Day 07 (18:00) — CHC Cognitive Screener & Discrepancy Analyzer: Profiling Inteligensi Kristalisasi ($G_c$) vs Fluida ($G_f$), Deteksi Split Klinis, dan Guardrail Anti-Overclaim Evaluasi AI

> **Mata Kuliah:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) · **Slot:** Sore (18:00 WIB — Practical Mini-Tool / Simulator Slot)  
> **Artefak Utama:** [`chc_analyzer.py`](./chc_analyzer.py) (CLI Tool Stdlib) · [`test_chc_analyzer.py`](./test_chc_analyzer.py) (Test Suite) · [`agent_guardrails.json`](./agent_guardrails.json) (Guardrail Schema) · [`index.html`](./index.html) (Interactive Single-File Simulator) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi/Praktis yang Diselesaikan

Pada slot pagi ([`Day 07 AM`](../day-07-am-skrining-kognitif-chc-kbit2/README.md)), kita membedah fondasi psikometri instrumen inteligensi legendaris karya Kaufman & Kaufman yang diperbarui Pearson pada Agustus 2022: ***Kaufman Brief Intelligence Test, Second Edition Revised* (KBIT-2 Revised)** dan teori kognitif tiga lapis **Cattell–Horn–Carroll (CHC)**.

Pada slot praktis sore ini, kita merekayasa perangkat operasional lengkap: **CHC Cognitive Screener & Discrepancy Analyzer** — sebuah mesin kalkulator psikometri dan auditor berbasis pustaka standar Python 3 murni (zero external dependencies), skema guardrail evaluasi AI ([`agent_guardrails.json`](./agent_guardrails.json)), serta kokpit simulator interaktif berbasis web mandiri ([`index.html`](./index.html)).

```mermaid
flowchart TD
    InputScores["Input Skor Partisipan / AI Model<br/>(Verbal SS, Nonverbal SS, Subtest Scaled Scores)"] --> Engine["CHCCognitiveAnalyzer Engine"]

    subgraph ModulPsikometri["Komputasi Psikometri Terstandarisasi Pearson 2022"]
        Engine --> M1["1. Konversi Distribusi Normal<br/>(Percentile Rank via math.erf & Klasifikasi Normatif)"]
        Engine --> M2["2. Derivasi Komposit Bivariat<br/>(Formula Bivariat Pearson r=0.65 untuk Estimasi g)"]
        Engine --> M3["3. Kalkulasi Interval Kepercayaan<br/>(SEM Verbal=4.50, Nonverbal=5.20, Comp=3.97 pada 90% & 95% CI)"]
    end

    subgraph AuditKlinis["Audit Diskrepansi & Validitas Konstruk"]
        Engine --> D1["Analisis Diskrepansi Gc vs Gf<br/>(|V - NV| Significance p < .05 / p < .01 & Base Rate)"]
        D1 --> D2{"Hukum Kesatuan Kaufman<br/>|V - NV| >= 15 Poin (1 SD)?"}
        D2 -- Ya --> D2A["🚨 INVALIDASI KOMPOSIT<br/>IQ Composite Menyesatkan!<br/>Wajib Interpretasi Terpisah Gc & Gf"]
        D2 -- Tidak --> D2B["✅ KOMPOSIT UNITARY<br/>IQ Composite Sah Mencerminkan g"]
        Engine --> D3["Analisis Subtes Verbal<br/>(|VK - Riddles| Scaled Score Discrepancy)"]
    end

    subgraph GuardrailEtika["Guardrail Operasional & AI Audit"]
        Engine --> G1["Audit Telepractice Pearson 2022<br/>(Layar >= 15 Inci, Larangan Smartphone, Q-global Resmi)"]
        Engine --> G2["Audit Overreach Diagnostik<br/>(Larangan Diagnosis ID/ADHD Tunggal dari Screener 20 Menit)"]
        Engine --> G3["AI Reasoning Auditor (--eval-ai)<br/>(Deteksi Screener-to-Generalization Fallacy & Indeks CFDI)"]
    end

    ModulPsikometri --> OutputReport["Laporan Diagnostik (CLI / JSON / Web Cockpit)"]
    AuditKlinis --> OutputReport
    GuardrailEtika --> OutputReport
```

---

### Masalah Psikologi & Praktis yang Diselesaikan

1. **Ilusi Angka Tunggal IQ (*The Myth of a Unitary Score*):**
   Masyarakat dan banyak praktisi pemula kerap mereduksi kecerdasan menjadi satu angka tunggal ("IQ 115"). Padahal jika seseorang meraih skor Verbal 130 (Upper Extreme) namun Nonverbal 85 (Average), merata-ratakannya menjadi IQ 108 adalah **pembunuhan informasi psikometrik**. Angka 108 adalah artefak statistik yang menutupi kelemahan visual-spasial serius (pola *Nonverbal Learning Disability*). Tool ini secara otomatis mendeteksi split ini dan menerapkan **Kaufman Unitary Rule**: membatalkan keabsahan interpretasi komposit jika selisih $\ge 15$ poin (1 SD).
2. **Pengabaian Kesalahan Pengukuran (*Standard Error of Measurement / SEM*):**
   Skor tes psikologi bukanlah titik eksak (*point estimate*), melainkan rentang probabilistik. Tool ini menghitung interval kepercayaan 90% dan 95% berbasis $SEM$ empiris ($SEM = SD \times \sqrt{1 - r_{xx}}$), mencegah pelabelan kaku atas skor mentah.
3. **Analisis Disosiasi Subtes Verbal ($VK$ vs $Riddles$):**
   *Verbal Knowledge* mengukur rekognisi reseptif pasif berbasis gambar, sedangkan *Riddles* mengukur penalaran deduktif leksikal aktif di bawah kendala ganda (*multi-constraint*). Tool ini menghitung signifikansi selisih scaled score dan memberikan interpretasi kognitif terkait *word-finding* vs *abstract semantic flexibility*.
4. **Pelanggaran Ekuivalensi Stimulus Telepractice (Pearson 2022):**
   Asesmen jarak jauh pasca-pandemi kerap diadministrasikan secara serampangan menggunakan ponsel pintar atau materi fotokopi yang disorot webcam. Tool ini menyediakan modul audit kepatuhan (*telepractice compliance audit*) yang menolak hasil tes jika layar $< 15"$ diagonal atau jika menggunakan perangkat terlarang (smartphone/iPad mini).
5. **Overreach Diagnostik dari Alat Skrining 20 Menit:**
   KBIT-2 Revised dirancang murni untuk triase cepat, kontrol riset, atau rujukan awal. Menggunakan tes 20 menit ini sendirian untuk menjustifikasi diagnosis klinis Disabilitas Intelektual atau ADHD adalah pelanggaran etika serius. Tool ini memiliki guardrail bawaan yang langsung memicu peringatan etik saat kata kunci diagnosis klinis diinputkan.
6. **The Screener-to-Generalization Fallacy pada Evaluasi AI:**
   Banyak rilis pers AI mengeklaim *"Model kami meraih IQ 145 setara jenius"* hanya berdasarkan 15–20 pertanyaan kuis pilihan ganda. Tool ini mengintegrasikan mode evaluasi AI (`--eval-ai`) untuk menghitung *Crystallized-Fluid Disparity Index* ($CFDI$) dan menandai pelanggaran metodologis jika klaim IQ generalis didasarkan pada tes skrining singkat.

---

## 2. Cara Menjalankan & Menggunakan Artefak

### A. Menjalankan Unit Test Suite
Suite pengujian otomatis berbasis `unittest` Python stdlib menguji 10 parameter kunci (konversi persentil, formula bivariat komposit, interval kepercayaan, aturan Kaufman, audit telepractice, hingga evaluasi AI):

```bash
python3 days/day-07-pm-chc-cognitive-analyzer/test_chc_analyzer.py -v
```

*Hasil Pengujian:*
```
test_ai_evaluation_mode (__main__.TestCHCCognitiveAnalyzer.test_ai_evaluation_mode) ... ok
test_cli_execution_and_json_output (__main__.TestCHCCognitiveAnalyzer.test_cli_execution_and_json_output) ... ok
test_composite_derivation_official_sample (__main__.TestCHCCognitiveAnalyzer.test_composite_derivation_official_sample) ... ok
test_confidence_interval (__main__.TestCHCCognitiveAnalyzer.test_confidence_interval) ... ok
test_descriptive_categories (__main__.TestCHCCognitiveAnalyzer.test_descriptive_categories) ... ok
test_discrepancy_and_kaufman_rule (__main__.TestCHCCognitiveAnalyzer.test_discrepancy_and_kaufman_rule) ... ok
test_ethical_screener_guardrails (__main__.TestCHCCognitiveAnalyzer.test_ethical_screener_guardrails) ... ok
test_ss_to_percentile (__main__.TestCHCCognitiveAnalyzer.test_ss_to_percentile) ... ok
test_subtest_scaled_scores (__main__.TestCHCCognitiveAnalyzer.test_subtest_scaled_scores) ... ok
test_telepractice_compliance_audit (__main__.TestCHCCognitiveAnalyzer.test_telepractice_compliance_audit) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.080s

OK
```

---

### B. Menjalankan CLI Evaluator

#### 1. Menjalankan Demo 4 Kasus Utama:
```bash
python3 days/day-07-pm-chc-cognitive-analyzer/chc_analyzer.py --demo
```
*Mencakup:*
- **Kasus 1:** Profil Resmi Sampel Pearson (Rosalind Sample, 11 tahun).
- **Kasus 2:** Pola Khas Disparitas Ekstrem $G_c \gg G_f$ (Pola NVLD / LLM Brittle Reasoning) dengan pemicuan *Kaufman Rule*.
- **Kasus 3:** Audit Pelanggaran Etika Diagnostik & Pelanggaran Telepractice Layar HP.
- **Kasus 4:** Audit Nalar AI & Deteksi *Screener-to-Generalization Fallacy*.

#### 2. Menganalisis Profil Skor Kustom:
```bash
python3 days/day-07-pm-chc-cognitive-analyzer/chc_analyzer.py \
  --verbal-ss 130 \
  --nonverbal-ss 95 \
  --vk-scaled 16 \
  --riddles-scaled 15 \
  --confidence 95 \
  --name "Kandidat A"
```

#### 3. Output JSON Terstruktur (Untuk Integrasi Pipeline / MLOps):
```bash
python3 days/day-07-pm-chc-cognitive-analyzer/chc_analyzer.py \
  --verbal-ss 125 \
  --nonverbal-ss 118 \
  --json
```

#### 4. Audit Nalar Model AI (Mode `--eval-ai`):
```bash
python3 days/day-07-pm-chc-cognitive-analyzer/chc_analyzer.py \
  --eval-ai \
  --ai-name "MegaModel-70B" \
  --ai-gc 94.0 \
  --ai-gf 41.0 \
  --ai-prompts 20 \
  --ai-claimed-iq 146
```

#### 5. Audit Kepatuhan Telepractice:
```bash
python3 days/day-07-pm-chc-cognitive-analyzer/chc_analyzer.py \
  --audit-telepractice \
  --screen-size 15.6 \
  --device "Laptop Windows" \
  --qglobal \
  --facilitator "trained_observer"
```

---

### C. Menjalankan Simulator Interaktif Berbasis Web (`index.html`)

Buka file [`index.html`](./index.html) langsung di browser modern (Google Chrome, Firefox, Safari, Edge). Tidak memerlukan server web atau build step (`npm`/`node`):

- **Tab 1 — Profil & Diskrepansi CHC:** Slider real-time untuk Verbal SS, Nonverbal SS, dan Subtes. Kurva normal (*Bell Curve*) SVG digambar ulang secara dinamis dengan penanda deviasi standar, kartu persentil, interval kepercayaan, dan spanduk peringatan merah jika *Kaufman Unitary Rule* terpicu.
- **Tab 2 — Audit Telepractice Pearson 2022:** Verifikasi kepatuhan perangkat, resolusi layar, lisensi Q-global, dan peran fasilitator secara visual.
- **Tab 3 — Evaluasi Nalar AI & CFDI:** Uji disparitas model bahasa besar antara kemampuan retrieval fakta ensiklopedis ($G_c$) vs induksi aturan baru ($G_f$).

---

### D. Skema Guardrails AI ([`agent_guardrails.json`](./agent_guardrails.json))
File konfigurasi JSON standar mesin yang memuat taksonomi Stratum II CHC, empat batasan negatif (*negative constraints* `NC-001` s.d. `NC-004`), sistem prompt evaluator berstandar psikometri, serta contoh evaluasi *few-shot* untuk sistem *LLM-as-a-Judge*.

---

## 3. Koneksi ke AI & Agentic Systems

Penerapan teori Cattell-Horn-Carroll dan psikometri KBIT-2 Revised memberikan lensa analisis yang sangat tajam bagi arsitektur kecerdasan buatan modern:

```mermaid
graph LR
    subgraph LLMArchitecture["Arsitektur Model AI Modern"]
        Pretraining["Pre-training Triliunan Token Internet<br/>(Ensiklopedia, Buku, Wikipedia, Paper)"] --> GcSystem["Kapasitas Gc Super-Tinggi<br/>(Retrieval Semantik & Kosakata MMLU > 90%)"]
        PromptInduction["Penalaran Kontekstual In-Context<br/>(Few-shot Rule Induction)"] --> GfSystem["Kapasitas Gf Rapuh<br/>(ARC-AGI, Teka-Teki Matriks Baru ~30-50%)"]
    end

    GcSystem -.->|Kesenjangan Ekstrem CFDI >= +35| GfSystem
    GfSystem --> Failure["Halusinasi Nalar Spontan<br/>Saat Aturan Simbolik Diubah"]
```

### 1. Dekonstruksi 'Kecerdasan Semu' LLM: Raksasa $G_c$ dengan Nalar $G_f$ yang Rapuh
Model bahasa raksasa (LLM) pada hakikatnya adalah **mesin penyerap $G_c$ terbesar dalam sejarah peradaban manusia**. Dengan menelan triliunan token internet, model dengan mudah meraih skor di atas 90% pada benchmark pengetahuan seperti MMLU, LegalBench, dan USMLE.

Namun, ketika diuji pada domain **$G_f$ murni** (misalnya *Abstraction and Reasoning Corpus* / ARC-AGI karya François Chollet, di mana aturan logika grid harus diinduksi secara spontan tanpa referensi internet):
- Model memperlihatkan kebingungan mendasar (*brittle reasoning*).
- Dalam metrik tool kita, disparitas ini diukur melalui **Crystallized-Fluid Disparity Index (CFDI = $G_c - G_f$)**. Nilai CFDI yang melompat di atas $+20$ membuktikan bahwa model bukanlah agen otonom umum yang cerdas, melainkan mesin *information retrieval* yang sangat fasih.

### 2. Bahaya *Screener-to-Generalization Fallacy*
Dalam riset AI, godaan untuk melempar klaim sensasional (*"Model ini memiliki IQ 150!"*) sangat marak. Mengadopsi prinsip etika Kaufman:
- Alat skrining 20 menit (atau kuis 20 prompt) hanya valid untuk triase anomali kasar, bukan untuk mengeklaim kepintaran umum (*general intelligence*).
- Menilai kecerdasan agen otonom menuntut baterai multidimensional yang mengukur eksekusi alat (*tool use*), perencanaan jangka panjang (*working memory / Gwm*), dan adaptabilitas aturan lingkungan baru.

### 3. Integritas Ekuivalensi Stimulus Multimodal
Pedoman telepractice Pearson 2022 membuktikan bahwa ukuran stimulus visual memengaruhi validitas pengukuran kognitif. Pada model multimodal (VLM):
- Pemotongan resolusi (*patch compression*) saat gambar diumpankan ke model sering kali merusak relasi spasial halus pada matriks logika.
- Tanpa standarisasi stimulus, evaluator AI rentan salah menilai: kegagalan model yang diakibatkan degradasi resolusi input (*construct-irrelevant difficulty*) disalahartikan sebagai kelemahan nalar ($G_f$).

---

## 4. Catatan Proses & Refleksi

- **Evolusi Laboratorium:** Dari enam hari pertama mendalami wawancara perilaku di tempat kerja (*Behavioral Event Interview*), beralih ke instrumen psikometri formal (*KBIT-2 Revised*) memberikan apresiasi mendalam terhadap matematika pengukuran manusia. Jika BEI membedah rekam jejak perilaku masa lalu (*past behaviors*), teori CHC membedah arsitektur dasar kapasitas kognitif.
- **Keindahan Aturan Kesatuan Kaufman (*Kaufman Unitary Rule*):** Salah satu prinsip paling elegan dalam psikometri adalah keberanian untuk berkata: *"Skor gabungan ini tidak boleh dibaca karena ia menyembunyikan kebenaran"*. Aturan bahwa selisih $\ge 15$ poin membatalkan IQ komposit adalah pengingat etis yang luar biasa bagi dunia rekayasa AI: hindari mereduksi sistem kompleks menjadi satu metrik tunggal (*single scalar metric trap*).
- **Membangun Perangkat Bebas Dependensi:** Mengimplementasikan fungsi distribusi normal kumulatif ($CDF$) murni dengan `math.erf` pustaka standar Python dan visualisasi kurva lonceng berbasis SVG murni di peramban web membuktikan bahwa aplikasi komputasi psikometri presisi tinggi tidak memerlukan pustaka eksternal yang membengkak (*zero bloated dependencies*).

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf X (Twitter)
> Day 07 (18:00 WIB) — Membangun CHC Cognitive Screener & Discrepancy Analyzer di GitHub lab! 🧠📊
>
> Kenapa banyak klaim "AI ini punya IQ 145" itu secara psikometrik omong kosong?
>
> 1. LLM itu raksasa Gc (Crystallized/Hafalan), tapi rapuh di Gf (Fluid/Nalar Matriks Baru). Nilai MMLU tinggi cuma membuktikan internet retrieval, bukan AGI.
> 2. Kaufman Unitary Rule: Kalau selisih Verbal vs Nonverbal >= 15 poin (1 SD), skor "IQ Composite" TIDAK VALID dan menyesatkan!
> 3. Screener Fallacy: Tes 20 menit dilarang dipakai buat klaim diagnosis apalagi kualifikasi AGI.
>
> Aku rilis CLI tool (Python stdlib murni), unit test suite, dan simulator web interaktif dengan kurva normal SVG dinamis untuk mengaudit disparitas kognitif manusia & evaluasi AI.
>
> Repo: github.com/RafaGhassan/psych-learning-lab

---

### Draf Instagram Story (3 Slide)

**Slide 1:**
- *Visual:* Screenshot antarmuka [`index.html`](./index.html) dengan kurva lonceng normal SVG dan kartu skor Verbal 134 vs Nonverbal 123.
- *Teks:* *"Day 07 (18:00 WIB) — Meluncurkan CHC Cognitive Screener & Discrepancy Analyzer! Mengapa skor IQ tunggal sering kali merupakan kebohongan statistik?"*

**Slide 2:**
- *Visual:* Peringatan merah menyala di simulator: *"PERINGATAN VALIDITAS PSIKOMETRIK: Kaufman Unitary Rule Triggered (|V - NV| >= 15 poin)"*.
- *Teks:* *"Ketika inteligensi kristalisasi (Gc) dan fluida (Gf) jomplang, merata-ratakannya menjadi satu angka komposit adalah kesalahan fatal. Praktisi wajib menganalisis kekuatan dan kelemahannya secara terpisah!"*

**Slide 3:**
- *Visual:* Terminal screenshot menjalankan `chc_analyzer.py --eval-ai` dengan temuan *Screener-to-Generalization Fallacy*.
- *Teks:* *"Menjembatani psikometri ke AI: Membedah kesenjangan CFDI model bahasa besar. Rilis lengkap di GitHub: CLI tool stdlib + 10 unit tests + simulator web interaktif!"*

</details>
