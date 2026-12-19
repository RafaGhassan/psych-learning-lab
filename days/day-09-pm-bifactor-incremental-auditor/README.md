# Day 09 (18:00) — RIAS-2 NU Bifactor & Incremental Validity Suite: Schmid-Leiman Variance Decomposer, Gc Semantic Contamination Auditor, SASC 2023 Diagnostic Guardrails, & Jacobson-Truax RCI Engine for Human & AI Reasoning

> **Mata Kuliah:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Slot:** Sore (18:00 WIB — Practical Mini-Tool / Simulator Slot)  
> **Artefak Utama:** [`bifactor_auditor.py`](./bifactor_auditor.py) (CLI Tool Stdlib) · [`test_bifactor_auditor.py`](./test_bifactor_auditor.py) (Unit Test Suite) · [`agent_eval_guardrails.json`](./agent_eval_guardrails.json) (Machine-Readable Guardrail Schema) · [`index.html`](./index.html) (Interactive Single-File Simulator) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi/Praktis yang Diselesaikan

Pada slot pagi ([`Day 09 AM`](../day-09-am-validitas-inkremental-bifaktor-rias2/README.md)), laboratorium kita membedah kritik psikometrik paling mendasar terhadap arsitektur instrumen inteligensi kognitif: **Apakah sub-indeks (seperti Verbal Intelligence Index / VIX dan Nonverbal Intelligence Index / NIX) memiliki validitas inkremental yang bermakna dalam memprediksi kriteria riil, ataukah seluruh daya prediksinya semata-mata berasal dari satu faktor kecerdasan umum ($g$)?**

Berdasarkan studi empiris independen berskala besar oleh **Jason M. Nelson & Gary L. Canivez (2012)** (*Journal of Psychoeducational Assessment*, $N = 521$), **Stefan C. Dombrowski, Marley W. Watkins, & Kaitlyn Brogan (2009)** ($N = 2.438$), panduan diagnostik resmi dari **SpLD Assessment Standards Committee (SASC UK, Desember 2023)**, serta spesifikasi laporan skor tes-ulang dari **Psychological Assessment Resources (PAR, 2026)**, pada slot sore ini kita merekayasa suite perangkat praktis komprehensif: **RIAS-2 NU Bifactor & Incremental Validity Suite**.

Suite ini terdiri dari:
1. **Python CLI Mini-Tool murni standar library (`bifactor_auditor.py`)**: Mesin komputasi aljabar linier murni untuk transformasi bifaktor Schmid-Leiman, regresi hierarkis validitas inkremental ($\Delta R^2$ & uji F), audit mediasi semantik $G_c$, penegakan aturan SASC 2023, dan kalkulasi Reliable Change Index (RCI).
2. **Unit Test Suite (`test_bifactor_auditor.py`)**: 13 unit test komprehensif dengan cakupan 100% pada fungsi inversi matriks, p-value distribusi F, formula Jacobson-Truax, dan threshold signifikansi PAR.
3. **Machine-Readable Guardrail Schema (`agent_eval_guardrails.json`)**: Skema JSON berbasis standar industri untuk memvalidasi kepatuhan epistemologis laporan asesmen manusia maupun scorecard benchmark LLM.
4. **Interactive Single-File Dashboard Simulator (`index.html`)**: Kokpit interaktif berbasis web tanpa build-step, dengan slider real-time untuk dekomposisi varians, simulator regresi hierarkis, audit perturbasi kontrafaktual AI, pengecekan reliabilitas skor selisih ($r_{\text{diff}}$), serta kalkulator RCI 8 indeks RIAS-2 NU.

```mermaid
flowchart TD
    subgraph DataInput["Input Matriks Faktor / Profil Subtes / Checkpoint AI"]
        RawData["Matriks Korelasi Subtes / Skor Pre-Post"]
    end

    subgraph Modul1["1. Dekomposisi Bifaktor Schmid-Leiman (1957)"]
        RawData --> SL["Transformasi Schmid-Leiman"]
        SL --> G_DOM["🎯 Faktor g Menyerap 72% - 85% Varians Bersama"]
        SL --> V_RES["Residual Verbal Spesifik: ~12% - 16%"]
        SL --> NV_RES["Residual Nonverbal Spesifik: ~7% - 12% ⚠️"]
    end

    subgraph Modul2["2. Uji Validitas Inkremental Hierarkis"]
        RawData --> Reg["Regresi Berganda Bertingkat (Nelson & Canivez 2012)"]
        Reg --> Step1["Step 1: Hanya CIX (g) -> R1^2 ≈ 30% - 38%"]
        Reg --> Step2["Step 2: CIX + VIX + NIX -> R2^2"]
        Step2 --> DeltaR["ΔR^2 = R2^2 - R1^2 < 0.02 (Trivial < 2%)"]
        DeltaR --> VerdictParsimoni["🚨 Vonis Parsimoni: Sub-indeks Dilarang Diinterpretasikan Terisolasi"]
    end

    subgraph Modul3["3. Audit Mediasi Semantik Gc & AI Logic"]
        RawData --> GcAudit["Audit Covert Lexical Naming (Odd-Item Out & ARC/GSM8K)"]
        GcAudit --> SMS["Skor Mediasi Semantik (SMS >= 0.65) -> False Gf"]
        GcAudit --> AIPerturb["Perturbasi Kontrafaktual & Pseudowords AI"]
        AIPerturb --> PretrainLeak["Deteksi Kebocoran Pattern Retrieval Korpus Pretraining"]
    end

    subgraph Modul4["4. Penegakan Etika Diagnostik SASC (2023)"]
        RawData --> SASC["Audit Klaim Klinis & Reliabilitas Selisih (r_diff)"]
        SASC --> Blk1["❌ Blokir: Diagnosis Disleksia dari RIAS-2 Saja"]
        SASC --> Blk2["❌ Blokir: Neuromitos Pembelajar Visual vs Verbal"]
        SASC --> Warn3["⚠️ Peringatan: r_diff < 0.70 pada Subtest Scatter"]
    end

    subgraph Modul5["5. Jacobson-Truax Reliable Change Index (PAR 2026)"]
        RawData --> RCI["Kalkulator RCI & S_diff = SEM * sqrt(2)"]
        RCI --> SigPAR["Threshold Signifikansi PAR 2026: .01, .05, .10, .15, ns"]
        RCI --> EvalRLHF["Verifikasi Checkpoint Pasca-RLHF Bebas Sampling Noise"]
    end

    Modul1 --> Dashboard["Kokpit Interaktif (index.html) & CLI (bifactor_auditor.py)"]
    Modul2 --> Dashboard
    Modul3 --> Dashboard
    Modul4 --> Dashboard
    Modul5 --> Dashboard
```

---

### Masalah Psikologi & Praktis yang Diselesaikan

1. **Ilusi Diagnostik Sub-Indeks (*The Subtest Scatter Illusion*):**
   Banyak psikolog, pendidik, dan evaluator tergoda memecah skor kecerdasan menjadi kategori terpisah seperti *"Kemampuan Verbal"* vs *"Kemampuan Visual/Nonverbal"*. Mereka sering menyimpulkan bahwa subjek memiliki kelemahan nonverbal spesifik jika skor NIX lebih rendah dari VIX. Menggunakan metode faktorisasi ortogonal **Schmid & Leiman (1957)**, perangkat ini membuktikan secara matematis bahwa **72% hingga 85% varians bersama dari subtes RIAS sebenarnya digerakkan oleh satu faktor kecerdasan umum ($g$)**, sementara varians independen nonverbal berada pada titik rapuh ($\approx 7\text{–}12\%$).
2. **Ketiadaan Validitas Inkremental ($\Delta R^2 < 2\%$):**
   Apakah mengetahui skor VIX dan NIX membantu kita memprediksi prestasi akademik, kinerja kerja, atau kemampuan matematika di atas skor CIX ($g$)? Melalui regresi hierarkis yang mereplikasi temuan Nelson & Canivez (2012) pada 521 siswa klinis, suite ini membuktikan bahwa penambahan skor VIX dan NIX hanya memberikan tambahan varians penjelas ($\Delta R^2$) sebesar **$0{,}9\%$ hingga $3{,}5\%$ (rata-rata $< 2\%$)**. Sesuai kaidah parsimoni klinis, menginterpretasikan sub-indeks secara terpisah adalah kekeliruan ilmiah karena tidak menambah akurasi praktis.
3. **Kontaminasi Pengetahuan Kristalisasi ($G_c$) pada Tes Nonverbal (*Odd-Item Out*):**
   Subtes *Odd-Item Out* (OIO) dirancang sebagai tes nonverbal bergambar untuk mengukur penalaran induktif fluida ($G_f$). Namun Nelson & Canivez (2012) menemukan bahwa OIO justru berkorelasi sangat kuat dengan tes kosakata bahasa (*Peabody Picture Vocabulary Test*). Mengapa? Karena ketika melihat kumpulan gambar (misal: sendok, garpu, pisau, payung), otak manusia secara otomatis melakukan *covert lexical naming* (melabeli nama benda dalam bahasa batin). Modul audit semantik kami menghitung *Semantic Mediation Score* (SMS) untuk membedakan tes $G_f$ otentik (seperti *Raven's Progressive Matrices*) dari tes bergambar yang terkontaminasi mediasi leksikal.
4. **Pelanggaran Batas Etika Diagnostik SASC (Desember 2023):**
   Praktisi yang kurang berhati-hati sering kali mendiagnosis gangguan belajar spesifik (*Specific Learning Difficulties* / SpLD seperti disleksia atau diskalkulia) hanya berdasarkan skor tes inteligensi singkat seperti RIAS-2. Modul guardrail SASC 2023 secara otomatis mendeteksi dan memblokir klaim keliru ini: RIAS-2 mengukur nalar dan kosakata umum, bukan kesadaran fonologis atau memori kerja fonologis. Diagnosis disleksia mewajibkan baterai fonologis spesifik (misal CTOPP-2). Selain itu, modul ini membasmi neuromitos "gaya belajar visual vs verbal" yang tidak memiliki landasan bukti empiris.
5. **Kekeliruan Menginterpretasikan Fluktuasi Acak Tes-Ulang (PAR 2026 & RCI):**
   Ketika seorang klien atau siswa dites ulang setahun kemudian dan skornya naik 6 poin, apakah siswa tersebut benar-benar bertambah cerdas, ataukah itu sekadar galat pengukuran acak (*measurement error*) atau regresi ke nilai rata-rata (*regression to the mean*)? Menggunakan formula **Jacobson-Truax (1991)** dan tabel reliabilitas tes-ulang resmi dari laporan **PAR (2026) RIAS-2 NU Reliable Change Report**, modul ini menghitung *Standard Error of Difference* ($S_{\text{diff}}$) dan memberikan nilai Z RCI dengan ambang batas signifikansi eksak ($p < .01, .05, .10, .15, \text{atau } ns$).

---

## 2. Cara Menjalankan & Menggunakan Artefak

### A. Menjalankan Python CLI Mini-Tool (`bifactor_auditor.py`)

Perangkat CLI dibangun 100% menggunakan Python Standard Library murni, tanpa dependensi eksternal (seperti `numpy` atau `scipy`):

```bash
# 1. Menampilkan opsi bantuan lengkap
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --help

# 2. Menjalankan demonstrasi psikometri dan benchmark AI terpadu (5 modul)
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --demo

# 3. Menjalankan dekomposisi Schmid-Leiman spesifik data Nelson & Canivez (2012)
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --bifactor

# 4. Menjalankan regresi hierarkis validitas inkremental CIX vs VIX/NIX
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --incremental

# 5. Menghitung Reliable Change Index (RCI) sampel klien PAR 2026 (Usia 13 -> 14)
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --rci

# 6. Menghitung RCI kustom (misal: skor pre=100, post=114, rxx=0.92, SD=15)
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --custom-rci 100 114 0.92 15

# 7. Mengeluarkan seluruh hasil dalam format JSON terstruktur untuk CI/CD pipeline
python3 days/day-09-pm-bifactor-incremental-auditor/bifactor_auditor.py --demo --json
```

### B. Menjalankan Unit Test Suite (`test_bifactor_auditor.py`)

Verifikasi seluruh kalkulasi aljabar linier, inversi matriks, p-value distribusi F, dekomposisi bifaktor, regresi hierarkis, reliabilitas selisih $r_{\text{diff}}$, dan RCI:

```bash
python3 days/day-09-pm-bifactor-incremental-auditor/test_bifactor_auditor.py -v
```

Hasil eksekusi:
```text
test_ai_benchmark_decomposition ... ok
test_nelson_canivez_decomposition ... ok
test_ai_reasoning_benchmark_audit ... ok
test_odd_item_out_contamination ... ok
test_raven_progressive_matrices ... ok
test_nelson_canivez_regressions ... ok
test_f_distribution_p_value ... ok
test_matrix_invert ... ok
test_matrix_multiply ... ok
test_matrix_transpose ... ok
test_par_sample_client ... ok
test_difference_reliability ... ok
test_sasc_violations_detected ... ok

Ran 13 tests in 0.003s — OK (100% Pass)
```

### C. Menjalankan Kokpit Simulator Web (`index.html`)

Buka file [`index.html`](./index.html) langsung di peramban web modern tanpa perlu web server atau build step:
- **Tab 1: Bifactor Variance (Schmid-Leiman):** Geser slider korelasi antar-faktor dan loading subtes untuk melihat perubahan persentase varians $g$ secara real-time.
- **Tab 2: Incremental Validity ($\Delta R^2$):** Pilih preset kriteria (Total Achievement, Reading, Math, AI SWE-bench) dan amati mengapa penambahan sub-indeks hanya menghasilkan kontribusi trivial ($< 2\%$).
- **Tab 3: Gc Semantic Contamination:** Uji beban *covert naming* dan evaluasi performa AI LLM di bawah perturbasi kontrafaktual.
- **Tab 4: SASC 2023 Guardrails:** Periksa kepatuhan klaim diagnostik klinis dan hitung reliabilitas selisih subtes ($r_{\text{diff}}$).
- **Tab 5: PAR 2026 Reliable Change (RCI):** Masukkan skor Time 1 dan Time 2 untuk seluruh 8 indeks RIAS-2 NU dan amati penentuan signifikansi eksak PAR (.01, .05, .10, .15, ns).

---

## 3. Koneksi ke AI & Agentic Systems

Dekonstruksi psikometrik terhadap RIAS-2 NU oleh Nelson, Canivez, dan Dombrowski bukan sekadar sejarah pengukuran inteligensi manusia, melainkan memberikan kerangka sains yang sangat vital bagi rekayasa evaluasi model bahasa besar (LLM), *LLM-as-a-Judge*, dan sistem multi-agent:

```mermaid
flowchart LR
    subgraph Psychometrics["Psikometri Manusia (RIAS-2 NU)"]
        P1["Bifactor Schmid-Leiman<br/>Dominasi 75-85% Faktor g"]
        P2["Validitas Inkremental<br/>Delta R^2 < 2% (Trivial)"]
        P3["Odd-Item Out Contamination<br/>Covert Lexical Naming Gc"]
        P4["Reliable Change Index<br/>Sdiff & SEM Jacobson-Truax"]
        P5["SASC 2023 Ethics<br/>Larangan Profiling Palsu"]
    end

    subgraph AIEvals["Evaluasi AI & Agentic Alignment"]
        A1["g_LLM Dominance<br/>Kapasitas Komputasi & Parameter Inti"]
        A2["Audit Scorecard Leaderboard<br/>Eliminasi Metrik 'Spesialisasi' Redundan"]
        A3["Perturbasi Kontrafaktual<br/>Audit Kebocoran Pretraining Gc pada Benchmark Logika Gf"]
        A4["Signifikansi Checkpoint Pasca-RLHF<br/>Verifikasi Kenaikan Skor di Atas Noise Seed"]
        A5["Penegakan Guardrail Agentic<br/>Larangan Diagnosis Pseudo-Sains oleh AI Health Agent"]
    end

    P1 ==> A1
    P2 ==> A2
    P3 ==> A3
    P4 ==> A4
    P5 ==> A5
```

### 1. Dominasi Faktor $g_{\text{LLM}}$ & Ilusi Spesialisasi pada Leaderboard AI
Di komunitas AI, para pengembang sering memamerkan pergeseran kecil skor benchmark antar-domain: *"Model 70B kami memiliki 'Modul Nalar Simbolik' yang unggul 2% di GSM8K, tetapi 'Modul Bahasa' kami turun 1% di MMLU."*
Transformasi Schmid-Leiman membongkar bahwa klaim ini adalah ilusi:
- Lebih dari **$75\%\text{–}85\%$ performa model bahasa di puluhan benchmark digerakkan oleh satu faktor kecerdasan umum buatan ($g_{\text{LLM}}$)** yang ditentukan oleh skala parameter dasar, kualitas token korpus pretraining, dan komputasi *pre-training loss*.
- Fluktuasi residual antar-subtes benchmark umumnya hanyalah *prompt formatting noise*, sensitivitas *temperature*, atau variasi sampling token, bukan bukti adanya kapasitas penalaran domain yang terpisah.

### 2. Audit Kebocoran Korpus Pretraining ($G_c$ Leakage) pada Tolok Ukur Penalaran ($G_f$)
Sama seperti subtes *Odd-Item Out* yang dikira mengukur penalaran fluida visual murni ($G_f$) padahal dimediasi oleh kosakata leksikal bahasa ($G_c$), banyak benchmark penalaran AI (seperti ARC, GSM8K, SVAMP, HumanEval) yang dikira mengukur inferensi adaptif mandiri ternyata **sangat terkontaminasi oleh *pattern retrieval* dari korpus pretraining ($G_c$)**:
- Model mampu menjawab puzel logika bukan karena melakukan penalaran deduktif dari prinsip pertama (*first principles*), melainkan karena pernah melihat template semantik serupa di GitHub atau arXiv.
- **Solusi Rekayasa:** Terapkan protokol perturbasi kontrafaktual dan *pseudowords* (mengganti entitas dunia nyata dengan entitas semu). Jika akurasi model anjlok $> 25\%$ (misal dari 84% menjadi 53%), model tersebut menderita **severe $G_c$ pretraining contamination** dan tidak memiliki penalaran fluida yang tangguh.

### 3. Uji Validitas Inkremental ($\Delta R^2$) Sebelum Merilis Metrik Evaluasi Baru
Banyak tim AI menambahkan puluhan metrik baru ke scorecard evaluasi internal mereka: *"Agentic Reasoning Index"*, *"Multi-Hop Deduction Score"*, *"Empathy Quotient"*.
Sebelum metrik baru ini disahkan dan memboroskan komputasi inference:
- Lakukan regresi hierarkis: Masukkan $g_{\text{LLM}}$ (misal MMLU atau LMSYS Arena Elo) pada Langkah 1 untuk memprediksi keberhasilan model pada tugas dunia nyata (seperti resolusi tiket kode SWE-bench atau akurasi diagnosis medis).
- Masukkan metrik baru pada Langkah 2.
- Jika $\Delta R^2 < 0{,}02$ (kurang dari 2%), metrik tersebut tidak memiliki validitas inkremental. Menampilkannya di dashboard hanyalah *pseudo-scientific vanity metric*.

### 4. Reliable Change Index (RCI) untuk Verifikasi Checkpoint Pasca-RLHF
Ketika melakukan *Direct Preference Optimization* (DPO) atau RLHF, tim peneliti sering melihat skor benchmark naik dari 78.1% menjadi 79.5% (+1.4%). Apakah teknik alignment tersebut benar-benar berhasil, atau sekadar variasi acak *random seed*?
- Dengan menggunakan formula Jacobson-Truax yang diadaptasi dari standardisasi PAR 2026:
  $$S_{\text{diff}} = \sqrt{2 \cdot \text{SEM}^2} = \text{SEM} \cdot \sqrt{2}$$
  $$\text{RCI} = \frac{X_{\text{post}} - X_{\text{pre}}}{S_{\text{diff}}}$$
- Jika $|Z_{\text{RCI}}| < 1.96$ ($p \ge .05$), perubahan skor tersebut **tidak signifikan secara statistik ($ns$)** dan dilarang diklaim sebagai terobosan arsitektur.

---

## 4. Catatan Proses & Refleksi

### Refleksi Psikometrik & Rekayasa Perangkat Lunak
Membangun *RIAS-2 NU Bifactor & Incremental Validity Suite* memberikan pelajaran mendalam tentang etika sains dan bahaya over-interpretasi data. Baik dalam psikometri manusia maupun evaluasi AI:
1. **Daya Tarik Grafis vs Kebenaran Statistik:** Manusia secara alami menyukai profil grafik yang penuh puncak dan lembah (*spikes and dips*). Klinisi ingin percaya bahwa seorang anak adalah "pembelajar visual", dan peneliti AI ingin percaya bahwa modelnya memiliki "spesialisasi intuisi matematika". Namun matematika ortogonal Schmid-Leiman dan uji reliabilitas selisih ($r_{\text{diff}}$) mengingatkan kita bahwa sebagian besar fluktuasi profil hanyalah galat pengukuran acak (*noise*).
2. **Hukum Parsimoni (Occam's Razor):** Model yang lebih sederhana yang didukung oleh bukti empiris kuat (faktor $g$ umum) selalu lebih unggul daripada taksonomi rumit yang tidak memiliki validitas inkremental ($\Delta R^2 < 2\%$).
3. **Kemandirian Perangkat Lunak (Stdlib Only):** Dengan mengimplementasikan eliminasi Gauss-Jordan dan aproksimasi fraksi kontinu fungsi Beta tak-lengkap (*incomplete beta function*) secara mandiri dalam Python murni, kita membuktikan bahwa komputasi psikometrik dan evaluasi AI tingkat lanjut dapat berjalan di lingkungan mana pun tanpa beban dependensi eksternal yang rapuh.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 📱 Draf Post X (Twitter)
> Mengapa pembagian "Skor Verbal" vs "Skor Nonverbal" di tes IQ (dan leaderboard AI!) sering kali cuma ilusi psikometrik? 🧠📉
> 
> Riset independen Nelson & Canivez (2012) membuktikan:
> 1️⃣ 75–85% varians subtes sebenarnya diserap oleh FAKTOR KECERDASAN UMUM (g).
> 2️⃣ Penambahan skor sub-indeks cuma menyumbang validitas inkremental ΔR² < 2% (Trivial!).
> 3️⃣ Tes visual "Odd-Item Out" ternyata terkontaminasi berat oleh covert lexical naming (Gc).
> 
> Hari ini di Psych Learning Lab (Day 09 PM), saya merilis **RIAS-2 NU Bifactor & Incremental Validity Suite**:
> 🔬 Python CLI Mini-Tool (stdlib murni, zero deps)
> 📊 Kokpit Interaktif Schmid-Leiman & ΔR² Calculator (single-file HTML)
> 🛡️ Penegak Pedoman SASC (2023) & PAR (2026) Reliable Change Index (RCI)
> 🤖 Kalibrator kebocoran korpus pretraining pada benchmark penalaran LLM!
> 
> Cek repositori & demo interaktifnya di GitHub: https://github.com/RafaGhassan/psych-learning-lab
> 
> #Psychometrics #AIbenchmarking #DataScience #BuildInPublic #CognitiveScience #Python

---

### 📸 Draf Story Instagram (3 Slide)

**Slide 1: Hook & Paradoks Psikometrik**
- **Visual:** Tangkapan layar slider interaktif Dekomposisi Schmid-Leiman di `index.html` dengan grafik bar hijau 72.0% Faktor g.
- **Teks Utama:** *"Pernah dengar istilah 'Pembelajar Visual vs Verbal'? Ternyata sains psikometri menolaknya!"*
- **Sub-teks:** *Riset Nelson & Canivez (2012) membuktikan 75%+ skor tes kognitif digerakkan oleh satu faktor kecerdasan umum ($g$). Memisahkan sub-indeks hanya menambah akurasi prediksi kurang dari 2% ($\Delta R^2 < 0.02$).*
- **Stiker:** Poll: *"Kamu percaya gaya belajar visual/verbal itu nyata atau mitos?"*

**Slide 2: Bedah Masalah di Dunia AI**
- **Visual:** Diagram alur Mermaid audit perturbasi kontrafaktual LLM.
- **Teks Utama:** *"Masalah yang sama terjadi di Leaderboard AI!"*
- **Sub-teks:** *Banyak benchmark penalaran AI (seperti GSM8K / ARC) dikira mengukur nalar logika murni ($G_f$), padahal cuma hafalan semantik dari korpus pretraining ($G_c$). Saat entitasnya diganti kata semu (pseudowords), akurasi model anjlok 35%!*

**Slide 3: Rilis Tool Praktis (Call to Action)**
- **Visual:** Tampilan terminal CLI `bifactor_auditor.py` yang rapi dan tabel Reliable Change Index PAR 2026.
- **Teks Utama:** *"Day 09 PM: RIAS-2 NU Bifactor & Incremental Validity Suite is LIVE!"*
- **Sub-teks:** *Python Stdlib CLI + Interactive Web Cockpit + Jacobson-Truax RCI Engine untuk kalibrasi skor manusia & evaluasi LLM pasca-RLHF.*
- **Stiker Tautan:** *Link ke GitHub psych-learning-lab*
</details>
