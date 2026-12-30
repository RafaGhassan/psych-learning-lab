# Day 20 (18:00) — Intelligent Testing & NFFF Diagnostic Engine: Audit Teaching Items, Analisis Diskrepansi Gf-Gc (Unitary Composite), Deteksi Pelanggaran Commingling KBIT-2 Revised, serta Eliminasi Format Noise pada LLM Benchmark

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif)  
> **Artefak Pendamping:**  
> • [`kbit2_intelligent_testing_engine.py`](./kbit2_intelligent_testing_engine.py) — Engine diagnostik CLI, kalkulator psikometri, & auditor evaluasi AI (Python stdlib murni)  
> • [`test_kbit2_intelligent_testing_engine.py`](./test_kbit2_intelligent_testing_engine.py) — Suite pengujian unit otomatis (`unittest`, 11 test case presisi 100%)  
> • [`index.html`](./index.html) — Simulator interaktif responsif single-file (konsol klinis KBIT-2 Revised, audit Teaching Items, detektor commingling, & radar AI)  
> • [`agent_kbit2_intelligent_testing_guardrails.json`](./agent_kbit2_intelligent_testing_guardrails.json) — Schema guardrails sistemik & few-shot prompts evaluator psikometrik AI  
> • [`meta.json`](./meta.json) — Metadata katalog pembelajaran harian  

---

## 1. Apa yang Dibangun & Masalah Psikologi / Praktis yang Diselesaikan

Dalam sejarah psikodiagnostik dan asesmen kecerdasan manusia, salah satu patologi metodologis yang paling merusak adalah **Score Fetishism**—reduksionisme birokratis yang memperlakukan angka IQ tunggal (*Full Scale IQ* atau *IQ Composite*) sebagai vonis statis dan fatalistik atas martabat kognisi seseorang (*Kaufman, 1979, 1994*). Ketika seorang anak imigran mendapat skor "IQ 88" atau seorang siswa ADHD mencetak skor "IQ 92", institusi pendidikan kerap tergesa-gesa melabeli mereka sebagai peserta didik di bawah rata-rata tanpa pernah mengaudit *bagaimana* anak tersebut memproses stimulus, apakah ada hambatan instruksional, atau apakah ada disparitas masif antardomain kognitif.

Krisis reduksionisme serupa kini melanda dunia kecerdasan buatan (*AI Benchmarking*): fenomena **Leaderboard Fetishism**, di mana model bahasa besar (LLM) diperingkat semata-mata berdasarkan persentase akurasi agregat (misalnya skor MMLU 84% atau GSM8K 92%), tanpa membedakan apakah model gagal karena keterbatasan penalaran logika hakiki atau sekadar **hambatan format output (*prompt-format brittleness*)**.

Untuk menuntaskan masalah fundamental ini, entri **Day 20 PM** menghadirkan **KBIT-2 Revised Intelligent Testing & NFFF Diagnostic Engine**: sebuah sistem perangkat lunak terintegrasi (CLI Engine + Simulator Interaktif + Guardrails JSON) yang mengoperasionalkan prinsip-prinsip mutakhir dari instrumen skrining kognitif berstandar emas dunia: ***Kaufman Brief Intelligence Test, Second Edition Revised* (KBIT-2 Revised; Dr. Alan S. Kaufman & Dr. Nadeen L. Kaufman, NCS Pearson, 2022)**.

```mermaid
flowchart TD
    subgraph InputData["1. Input Asesmen & Profil Subjek"]
        VK["Verbal Knowledge Scaled (1-19)<br/>Kosakata Reseptif & Pengetahuan Umum"]
        RID["Riddles Scaled (1-19)<br/>Penalaran Verbal Asosiatif & Fleksibilitas"]
        MAT["Matrices Standard Score (40-160)<br/>Penalaran Fluida Visual Murni (Gf)"]
        ADMIN["Protokol Administrasi Asesor<br/>Teaching Items, Versi Form, Stimulus"]
    end

    subgraph PsychometricEngine["2. KBIT-2 Revised Diagnostic Engine (kbit2_intelligent_testing_engine.py)"]
        VSS_Calc["Kalkulasi Verbal SS (Gc)<br/>Derivasi Sum of Scaled Scores (VK + RID)"]
        IQ_Calc["Kalkulasi IQ Composite<br/>Integrasi Sum of Standard Scores (r ~ 0.65)"]
        CI_Calc["Confidence Interval 90% & Persentil<br/>SEM = 15 · sqrt(1 - r_xx)"]
        
        VK & RID --> VSS_Calc
        VSS_Calc & MAT --> IQ_Calc
        VSS_Calc & MAT & IQ_Calc --> CI_Calc
        
        DiscEngine["Analisis Diskrepansi Gf vs Gc<br/>• Uji Signifikansi Statistik (p < .05 / .01)<br/>• Frekuensi Prevalensi Normatif (Base Rate)"]
        UnitaryCheck{"Uji Unitary Composite<br/>|VSS - NVSS| >= 12 poin<br/>atau Base Rate < 10%?"}
        
        VSS_Calc & MAT --> DiscEngine --> UnitaryCheck
        
        UnitaryCheck -- "Ya (Signifikan & Langka)" --> NonUnitary["NON-UNITARY COMPOSITE<br/>Dilarang Laporkan IQ Komposit Tunggal!<br/>Wajib Pisahkan Laporan Gf dan Gc"]
        UnitaryCheck -- "Tidak (Variasi Normal)" --> Unitary["UNITARY COMPOSITE<br/>IQ Composite Valid Merefleksikan Kapasitas Umum"]
    end

    subgraph IntegrityAudit["3. Modul Kepatuhan & Anti-Commingling"]
        TeachingAudit["Audit Teaching Items (Pilar Fair)<br/>Deteksi Instructional Noise & Eliminasi False Incompetence"]
        ComminglingAudit["Audit Anti-Commingling Pearson (2022)<br/>5 Vektor: Form, Stimulus, Item Matches, Deprecated Riddles, Norma 2021"]
        ADMIN --> TeachingAudit
        ADMIN --> ComminglingAudit
    end

    subgraph AIEvaluationBridge["4. Translasi ke Evaluasi Agen AI & LLM"]
        AITeaching["AI Teaching Items Calibration<br/>Membedakan Format Noise vs Reasoning Failure"]
        ParrotRatio["Stochastic Parrot Gap Auditor<br/>Rasio Memori Parametrik (Gc) / Nalar Fluida (Gf)"]
        ContamCheck["Audit Kebocoran & Commingling Benchmark"]
    end
```

### 4 Pilar Konstruksi NFFF & Mekanisme yang Diselesaikan Engine:

1. **Pilar N — NOVEL (Kebaruan Masalah & Penalaran Fluida Murni / Gf):**
   - Subtes *Matrices* mengukur kapasitas memecahkan analogi pola visual-abstrak tanpa bergantung pada hafalan kurikulum sekolah. Engine mengisolasi skor ini sebagai representasi *Fluid Intelligence (Gf)* murni.
2. **Pilar F — FAIR (Keadilan Pengujian & Eliminasi *False Incompetence*):**
   - **Teaching Items Auditor:** Pada item percontohan awal, asesor diwajibkan memberikan umpan balik korektif jika peserta salah. Engine mengaudit apakah pemeriksa melakukan intervensi terstandarisasi. Jika peserta gagal memahami aturan tugas dan langsung diskor nol, engine memicu peringatan kritis **FALSE INCOMPETENCE DETECTED** (kesalahan instruksional disalahartikan sebagai defisit kognitif).
   - **Pemisahan Gf vs Gc:** Memastikan subjek dari latar belakang bilingual atau pendidikan terbatas tidak dihukum pada subtes nonverbal.
3. **Pilar F — FUN (Keterlibatan Emosional & Efisiensi):**
   - Memitigasi kelelahan tes (*cognitive fatigue*) melalui efisiensi waktu administrasi (±20 menit) dan stimulus yang interaktif.
4. **Pilar F — FAMILY (Sinergi Klinis-Psikometri & Anti-Score Fetishism):**
   - Menghadirkan Diktum Alan Kaufman: *"The clinician, not the test, evaluates the individual."* Laporan hasil berorientasi pada intervensi praktis, bukan pelabelan fatalistik yang menstigma.

### Replikasi Eksak Laporan Resmi Pearson (Rosalind Sample, 11:0):
Engine ini dikalibrasi dan divalidasi terhadap laporan resmi *Pearson KBIT-2 Revised Score Report* (2022) untuk subjek Rosalind (ID: 12345, Usia 11:0):
- Subtes Verbal Knowledge Scaled Score = 19 (Age Equiv: 18:6).
- Subtes Riddles Scaled Score = 14 (Age Equiv: 17:6).
- Subtes Matrices Standard Score = 123 (Age Equiv: 18:6).
- **Hasil Engine:** Verbal Standard Score = 134 (90% CI: 127–141, Desil 99, Upper extreme), Nonverbal Standard Score = 123 (90% CI: 114–132, Desil 94, Above average), IQ Composite = 131 (90% CI: 125–137, Desil 98, Upper extreme).
- **Diskrepansi Gf vs Gc:** Selisih 11 poin ($p < .01$, Base Rate $> 16\%$, Unitary Composite).
- **Sebaran Subtes Verbal:** Selisih 5 poin ($p < .01$, Base Rate $\le 5\%$, disosiasi signifikan antara perbendaharaan kata reseptif dan penalaran verbal ekspresif).

### Penegakan Regulasi Pearson (2022) "Do Not Commingle":
Engine mengaudit 5 vektor pelanggaran fatal yang kerap terjadi di lapangan:
1. Pencampuran lembar rekam lama (2004) dengan buku stimulus baru (2022).
2. Pengadministrasian 5 butir tes Riddles yang telah resmi dihapus Pearson karena masalah bias kultural.
3. Penggunaan butir usang "Matches" (buku korek api) pada Matrices yang dieliminasi karena anak modern tidak mengenalnya.
4. Penggunaan tabel norma usang (2002-2003) alih-alih norma representatif Sensus AS 2021.
5. Penggunaan algoritma skoring usang tanpa pembaruan batas atas (*expanded ceiling*).
Jika salah satu pelanggaran kritis terdeteksi, engine menjatuhkan vonis **PSYCHOMETRIC NULLITY (ADM-NULL)**—hasil tes dinyatakan cacat hukum dan batal secara psikometrik.

---

## 2. Cara Menjalankan & Menggunakan Artefak

### A. Python CLI Mini-Tool (`kbit2_intelligent_testing_engine.py`)
Perangkat lunak ini dibangun dengan **100% Python Standard Library** (`math`, `json`, `argparse`, `sys`), tanpa ketergantungan paket eksternal (`pip`), sehingga siap dijalankan di lingkungan Linux/Mac/Windows apa pun.

```bash
# Pindah ke direktori entri
cd /home/antigravity/RafaGhassan/psych-learning-lab/days/day-20-pm-kbit2-intelligent-testing-nfff-engine

# 1. Menjalankan 4 simulasi kasus mendalam (Replikasi Pearson, Anak Imigran, Pelanggaran Commingling, & LLM Eval)
python3 kbit2_intelligent_testing_engine.py --demo

# 2. Menjalankan verifikasi internal self-test psikometri
python3 kbit2_intelligent_testing_engine.py --test

# 3. Menghitung asesmen klinis kustom
python3 kbit2_intelligent_testing_engine.py --assess --vk 19 --rid 14 --nv 123 --id "Rosalind" --age "11:0"

# 4. Melakukan audit diskrepansi ekstrem anak imigran dan ekspor ke JSON
python3 kbit2_intelligent_testing_engine.py --assess --vk 7 --rid 8 --nv 128 --id "Ali-Immigrant" --export-json /tmp/ali_assessment.json

# 5. Mengaudit kepatuhan materi terhadap protokol Anti-Commingling Pearson
python3 kbit2_intelligent_testing_engine.py --audit-commingling --rf 2004 --sb 2022_Revised --norm-year 2004

# 6. Mengaudit model AI untuk mendeteksi False Incompetence dan Rasio Parrot
python3 kbit2_intelligent_testing_engine.py --ai-eval --model "Llama-Reason-7B" --zero 0.38 --few 0.86 --gc 0.88 --gf 0.45
```

### B. Suite Pengujian Unit Otomatis (`test_kbit2_intelligent_testing_engine.py`)
Suite pengujian unit berbasis framework standar `unittest`:
```bash
python3 -m unittest test_kbit2_intelligent_testing_engine.py -v
```
Seluruh 11 pengujian unit mencakup:
- Replikasi presisi laporan resmi Pearson 2022 (Rosalind Sample).
- Uji ambang batas Unitary vs Non-Unitary Composite.
- Validasi rentang kategori deskriptif dan Confidence Interval 90%.
- Kepatuhan protokol Teaching Items dan isolasi instructional noise.
- Penegakan sanksi pembatalan hukum (*Psychometric Nullity*) pada commingling materi.
- Deteksi prompt brittleness dan rasio hafalan parametrik pada evaluasi AI.

### C. Simulator Interaktif Web Single-File (`index.html`)
Buka file [`index.html`](./index.html) langsung di peramban web modern tanpa instalasi server:
- **Tab 1: Skoring & Diskrepansi Gf-Gc:** Slider interaktif untuk subtes Verbal Knowledge, Riddles, dan Matrices; kalkulasi real-time persentil, CI 90%, pengujian signifikansi, serta banner dinamis **UNITARY COMPOSITE** vs **NON-UNITARY COMPOSITE**.
- **Tab 2: Audit Teaching Items:** Checklist simulasi intervensi asesor pada item contoh untuk memantau risiko *False Incompetence*.
- **Tab 3: Audit Anti-Commingling Pearson:** Formulir verifikasi kepatuhan 5 vektor materi KBIT-2 Revised dengan kalkulasi status legalitas administrasi.
- **Tab 4: Isolator Evaluasi Model AI (LLM):** Kalkulator pendeteksi format noise dan rasio *Stochastic Parrot* ($Gc / Gf$) pada benchmark AI.

### D. Blueprint Guardrails Agen AI (`agent_kbit2_intelligent_testing_guardrails.json`)
Schema JSON berstandar Draft 2020-12 yang dapat diimpor langsung ke arsitektur agentic (LangChain, LlamaIndex, Semantic Kernel) untuk mengunci peran asesor AI agar selalu patuh pada batasan negatif (*negative constraints*) dan tidak menghasilkan halusinasi skor IQ reduksionis.

---

## 3. Koneksi ke AI & Agentic Systems

Filosofi *Intelligent Testing* Alan & Nadeen Kaufman memberikan peta jalan ilmiah yang sangat mendalam untuk merevolusi bidang evaluasi model bahasa besar (*LLM Benchmarking*) dan sistem agen otonom:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│              PARALELISME PSIKOMETRI KAUFMAN VS EVALUASI MODEL AI             │
├───────────────────────────────────┬─────────────────────────────────────────┤
│       Patologi Evaluasi AI Modern │ Solusi Berbasis Intelligent Testing     │
├───────────────────────────────────┼─────────────────────────────────────────┤
│ 1. Leaderboard Fetishism          │ 1. Qualitative Process Auditing (CoT)   │
│    (Memuja angka MMLU/GSM8K)      │    Audit BAGAIMANA model bernalar       │
│                                   │                                         │
│ 2. Zero-Shot Format Brittleness   │ 2. AI Teaching Items (In-Context Few)   │
│    (Gagal parse JSON = skor nol)  │    Menghilangkan Instructional Noise    │
│                                   │                                         │
│ 3. Stochastic Parrot (Hafalan Gc) │ 3. Isolasi Penalaran Fluida Murni (Gf)  │
│    (Hafal data corpus pretraining)│    Stress-test kontrafaktual/ARC-AGI    │
│                                   │                                         │
│ 4. Benchmark Contamination        │ 4. Pearson Anti-Commingling Enforcement │
│    (Mencampur prompt train/test)  │    Isolasi versi dataset & no-leakage   │
│                                   │                                         │
│ 5. Pelabelan Biner Fatalistik     │ 5. Strengths-Based Targeted Debugging   │
│    ("Model ini bodoh/pintar")     │    Analisis profil kemampuan spesifik   │
└───────────────────────────────────┴─────────────────────────────────────────┘
```

1. **Eliminasi *False Incompetence* melalui AI Teaching Items:**
   Dalam pengujian zero-shot, sebuah model sering kali mendapat skor 0 pada soal matematika kompleks bukan karena gagal bernalar, melainkan karena menghasilkan output dengan tanda petik ganda yang merusak *JSON parsing*. Ini adalah analogi sempurna dari anak yang gagal item matriks pertama karena belum memahami instruksi penunjukan gambar. Dengan menerapkan **AI Teaching Items** (2 contoh demonstrasi interaktif dengan umpan balik korektif terstandarisasi sebelum evaluasi skoring), evaluator mengeliminasi *instructional noise*, sehingga akurasi yang diukur benar-benar mencerminkan kompetensi penalaran sejati.
2. **Isolasi Rasio Parrot ($Gc / Gf$):**
   Model bahasa besar memiliki kecenderungan bawaan menjadi perpustakaan kristalisasi raksasa (*extreme Gc*). Menguji model hanya dengan pertanyaan ensiklopedis (seperti MMLU) memicu ilusi kecerdasan semu. Engine ini merumuskan **Rasio Parrot ($Gc / Gf$)**: jika skor trivia model mencapai 90% namun skor nalar fluida barunya (ARC-AGI, GSM-Symbolic) hanya 40% (rasio > 1.5), model tersebut terbukti menderita *Parametric Memorization Gap*.
3. **Penegakan Regulasi Anti-Commingling pada Dataset Benchmark:**
   Sama seperti larangan keras Pearson mencampur materi 2004 dan 2022, tim evaluasi AI dilarang keras mencampuradukkan versi dataset evaluasi (misalnya menguji model pada GSM8K versi lama yang telah bocor ke corpus pretraining WebText). Pengujian harus memiliki integritas isolasi versi yang ketat.

---

## 4. Catatan Proses & Refleksi

Membangun engine ini menegaskan kembali pelajaran penting dalam ilmu pengukuran kognitif: **angka tidak pernah berbicara sendiri; manusia yang memberinya makna**. 

Ketika meneliti dokumen resmi Pearson KBIT-2 Revised (2022) dan membandingkannya dengan laporan skor Rosalind (Sample Score Report 2022), tampak keindahan arsitektur psikometrik Kaufman. Alan Kaufman tidak menciptakan tes untuk memberi label "bodoh" atau "pintar", melainkan untuk menemukan *kekuatan unik* setiap individu. Bagi anak imigran dengan keterbatasan bahasa (Verbal SS = 87), subtes Matrices (Nonverbal SS = 128) menjadi penyelamat masa depan mereka, membuktikan bahwa potensi nalar fluida mereka setara dengan kelompok berbakat (*gifted*). Jika seorang asesor terjebak dalam *Score Fetishism* dan hanya melaporkan IQ komposit 108, potensi luar biasa anak tersebut akan tenggelam dalam kategori "rata-rata biasa".

Di era AI, kita menyaksikan kesalahan yang persis sama diulang oleh para engineer: model dinilai dari skor leaderboard tunggal, lalu diberi vonis "cerdas" atau "halusinatif". Dengan mengadopsi kerangka kerja *Intelligent Testing*, kita membawa rigor metodologis psikologi ke dalam rekayasa perangkat lunak modern—membangun sistem evaluasi yang adil, presisi, dan berorientasi pada peningkatan kapabilitas yang bermakna.

---

## 5. Catatan Build-in-Public (X & Instagram)

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram) — Klik untuk melihat draf konten</strong></summary>

### 🐦 Draf Post X (Twitter)
> "IQ subjek 88" atau "Akurasi LLM 82%"—jangan pernah percaya skor tunggal sebelum audit diskrepansi internalnya! 🧠📉
> 
> Hari ini di Day 20 Psych Learning Lab, saya merilis **KBIT-2 Revised Intelligent Testing & NFFF Diagnostic Engine** (Pearson 2022 / Alan S. Kaufman).
> 
> Masalah klasik di psikometri & AI:
> 1️⃣ Score Fetishism: Mereduksi otak/model ke satu angka. Jika selisih Verbal (Gc) vs Nonverbal (Gf) >= 12 poin, IQ Composite wajib dinyatakan NON-UNITARY!
> 2️⃣ False Incompetence: Subjek diskor nol bukan karena defisit nalar, tapi gagal paham instruksi. Diatasi via *Teaching Items* (analogi Few-Shot Calibration di LLM).
> 3️⃣ Anti-Commingling: Pearson melarang keras mencampur materi 2004 & 2022 (batal secara psikometrik & hukum!).
> 
> 🛠️ Artefak lengkap:
> • CLI Engine (Python stdlib murni, 0 dependencies)
> • Simulator Web Interaktif Single-File
> • Unit test suite (11/11 lulus)
> • Schema Guardrails Agen AI
> 
> Cek implementasi kodenya di GitHub:
> github.com/RafaGhassan/psych-learning-lab/tree/main/days/day-20-pm-kbit2-intelligent-testing-nfff-engine
> 
> #Psychometrics #IntelligentTesting #AIEvaluation #LLM #CognitiveScience #BuildInPublic

---

### 📸 Draf Konten Instagram (3 Slides Story / Carousel)

- **Slide 1: Hook & Bahaya Score Fetishism**
  - *Headline:* Kenapa Skor IQ Tunggal & Leaderboard AI Sering Menipu?
  - *Visual:* Ilustrasi perbandingan "IQ Composite 108" vs Grafik Disparitas Ekstrem (Verbal 87 vs Nonverbal 128).
  - *Copy:* Di psikometri, mereduksi kecerdasan manusia menjadi satu angka disebut *Score Fetishism*. Alan S. Kaufman (arsitek KBIT-2) menegaskan: jika selisih kemampuan verbal dan nonverbal signifikan, komposit IQ adalah NON-UNITARY. Mengabaikannya bisa menghancurkan masa depan anak!

- **Slide 2: Solusi 4 Pilar NFFF & Teaching Items**
  - *Headline:* Pilar Fair: Menghapus False Incompetence
  - *Visual:* Cuplikan diagram Teaching Items & Audit Regulasi Anti-Commingling Pearson 2022.
  - *Copy:* Kaufman merancang *Teaching Items*: item latihan di mana asesor WAJIB mengajari aturan sebelum penilaian dimulai. Di dunia AI, ini setara dengan Few-Shot In-Context Calibration untuk membedakan apakah model gagal karena logika atau sekadar format JSON yang error.

- **Slide 3: Delivery & Open Source Tool**
  - *Headline:* Day 20 PM Psych Learning Lab: Live Simulator & CLI Engine
  - *Visual:* Tangkapan layar web simulator `index.html` dengan glowing badge "NON-UNITARY COMPOSITE" dan skor presisi Rosalind Sample Report.
  - *Copy:* Saya membangun engine diagnostik lengkap dengan Python murni + simulator single-file responsif + guardrails JSON untuk agen evaluasi AI.
  - *CTA:* Kode & simulator terbuka di GitHub `RafaGhassan/psych-learning-lab`. Link di bio! 🚀
</details>
