# Day 08 (06:00) — Kemurnian Faktor g RIAS-2 NU: Isolasi Penalaran dari Hambatan Motorik/Memori, Pembaruan Norma 2026, dan Kalibrasi Benchmark AI (RIAS-2 NU × AI Benchmarking)

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_rias2_g_factor_purity.json`](./eval_rubric_rias2_g_factor_purity.json)

---

## Inti Konsep

Jika pada Day 07 kita membedah instrumen skrining kognitif 20 menit (*KBIT-2 Revised*) berbasis teori CHC, hari ini laboratorium kita melangkah lebih dalam ke instrumen inteligensi individual terstandarisasi komprehensif yang dirilis dengan pembaruan norma skala besar pada tahun 2026: ***Reynolds Intellectual Assessment Scales, Second Edition – Normative Update* (RIAS-2 NU)** serta instrumen skrining pendampingnya, ***Reynolds Intellectual Screening Test, Second Edition – Normative Update* (RIST-2 NU)** karya **Cecil R. Reynolds, PhD** & **Randy W. Kamphaus, PhD** (diterbitkan oleh Psychological Assessment Resources / PAR, Inc., 2026).

RIAS-2 NU merupakan salah satu pencapaian psikometri paling elegan karena memecahkan sebuah dilema klasik dalam asesmen kecerdasan: **bagaimana mengukur kapasitas intelektual umum (faktor $g$) secara murni tanpa membiarkan skor tersebut terdistorsi oleh keterbatasan fisik motorik, kecepatan menulis, atau kapasitas memori kerja yang sempit.**

```mermaid
flowchart TD
    subgraph Wechsler["Tradisi Wechsler (WISC-V / WAIS-IV)"]
        FSIQ["Full Scale IQ (FSIQ)"]
        FSIQ --> W_VCI["Verbal Comprehension"]
        FSIQ --> W_VSI["Visual Spatial (Block Design)"]
        FSIQ --> W_FRI["Fluid Reasoning"]
        FSIQ --> W_WMI["Working Memory (Digit Span)"]
        FSIQ --> W_PSI["Processing Speed (Coding / Motor)"]
        W_VSI -.-> Confound1["⚠️ Menuntut koordinasi motorik halus"]
        W_PSI -.-> Confound2["⚠️ Sangat terdistorsi kecepatan pensil & tangan"]
        W_WMI -.-> Confound3["⚠️ Menghukum individu ADHD/disleksia"]
    end

    subgraph RIAS["Arsitektur Terisolasi RIAS-2 NU (Reynolds & Kamphaus, 2026)"]
        CIX["Composite Intelligence Index (CIX)<br/>🎯 ESTIMASI FAKTOR g MURNI (4 Subtes, 20-25 Menit)"]
        CIX --> VIX["Verbal Intelligence Index (VIX)<br/>• Guess What (GWH)<br/>• Verbal Reasoning (VRZ)"]
        CIX --> NIX["Nonverbal Intelligence Index (NIX)<br/>• Odd-Item Out (OIO)<br/>• What's Missing (WHM)"]
        
        CMX["Composite Memory Index (CMX)<br/>🧠 Co-normed, Terpisah dari CIX<br/>• Verbal Memory (VRM)<br/>• Nonverbal Memory (NVM)"]
        SPI["Speeded Processing Index (SPI)<br/>⚡ Co-normed, Terpisah dari CIX<br/>• Speeded Naming Task (SNT)<br/>• Speeded Picture Search (SPS)"]
    end
```

---

### 1. Filosofi Desain: Mengapa Memisahkan Motorik, Memori, dan Kecepatan dari Faktor $g$?

Sejak edisi pertamanya (2003) hingga pembaruan normatif 2026 (*RIAS-2 NU*), Reynolds & Kamphaus mempertahankan landasan teoretis yang sangat kokoh:

1. **Prinsip *Motor-Reduced* & *Speed-Independent* pada CIX:**
   - Dalam baterai kecerdasan tradisional seperti Wechsler (WISC/WAIS), seorang anak atau orang dewasa yang cerdas tetapi memiliki gangguan neuromuskular (misalnya *cerebral palsy*, dispraksia motorik halus, tremor esensial, atau radang sendi) akan memperoleh skor IQ yang tertekan secara artifisial karena subtes seperti *Block Design* (menyusun balok kubus) atau *Coding* (menulis simbol cepat dengan pensil).
   - Fenomena ini disebut dalam psikometri sebagai **_construct-irrelevant difficulty_**: peserta tes gagal bukan karena kapasitas penalarannya lemah, melainkan karena media eksekusi fisiknya terhambat.
   - RIAS-2 NU merancang 4 subtes CIX agar **bebas dari tuntutan motorik halus**: respons hanya berupa lisan 1–2 kata (*naming / reasoning*) atau menunjuk gambar (*pointing*).
2. **Pemisahan Memori (CMX) dari Indeks Intelegensi (CIX):**
   - Memori kerja (*working memory*) adalah proses kognitif penunjang (*ancillary/facilitative*), bukan konstituen inti dari penalaran relasional dan logika induktif-deduktif.
   - Menggabungkan memori ke dalam skor IQ global membuat individu dengan profil *twice-exceptional* (misalnya anak berbakat/gifted yang menyandang ADHD atau disleksia) terdiskualifikasi dari program akselerasi karena skor memori mereka yang rendah menarik turun total IQ.
   - Dengan mengukur memori sebagai indeks terpisah (**CMX**), klinisi memperoleh gambaran disosiasi fungsional yang objektif tanpa mengorbankan estimasi faktor $g$.
3. **Pemisahan Kecepatan Pemrosesan (SPI):**
   - Kecepatan pemrosesan kognitif diukur melalui **SPI** (*Speeded Processing Index*), namun tidak dimasukkan ke dalam CIX. Individu yang berpikir mendalam secara reflektif (*reflective thinkers*) tidak dihukum sebagai "kurang cerdas" hanya karena mereka tidak merespons secara impulsif di bawah detik.

---

### 2. Pembaruan Normatif 2026 (*Normative Update / NU*) & Fenomena *Flynn Effect*

Pada tahun 2026, Psychological Assessment Resources (PAR, Inc.) secara resmi merilis edisi **RIAS-2 NU**. Pembaruan ini adalah *re-norming* berskala nasional, bukan perombakan struktur instrumen:

| Dimensi | RIAS-2 (Edisi Legacy 2015) | RIAS-2 NU (Edisi Terbaru 2026) | Urgensi Psikometrik |
| :--- | :--- | :--- | :--- |
| **Sampel Standardisasi** | $N = 2.154$ (Sensus AS 2012) | **$N = 2.793$** (Sensus AS 2023) | Menutup kesenjangan 11 tahun pergeseran demografi |
| **Kalibrasi *Flynn Effect*** | Menggunakan patokan performa 2012 | **Dikalibrasi ulang ke populasi 2023–2026** | Mencegah inflasi skor IQ mentah (~3 poin per dekade) |
| **Metrik Variabilitas Profil** | Selisih rentang sederhana (*scatter range*) | **Profile Variability Index (PVI) Baru** | Mengadopsi formulasi statistik Plake, Reynolds, & Gutkin (1981) |
| **Dukungan Format** | Cetak & Remote (tambahan 2020) | **Digital Record Form (DRF) tatap muka pertama di PAR**, e-Stimulus Book, Remote, & Spanish Form | Digitalisasi protokol tanpa mengorbankan standarisasi |
| **Platform Skoring** | Manual & PARiConnect | **Wajib PARiConnect** (*hand scoring* ditiadakan) | Menghilangkan kesalahan kalkulasi manusia (*scoring drift*) |

> **Catatan Metodologis Kritis (Transisi 2026):**  
> Sebagaimana tercantum dalam *RIAS-2 NU Sample Interpretive Report* (PAR, 2026), seluruh indeks standar (VIX, NIX, CIX, CMX, SPI) dan PVI dihitung menggunakan norma baru 2026 ($N = 2.793$). Namun, tabel prevalensi diskrepansi (*discrepancy base rates*) dan skor opsional (jumlah kesalahan subtes SNT) masih mempertahankan sampel standardisasi asli 2015. Peneliti dan praktisi wajib memahami asimetri normatif ini agar tidak salah menginterpretasikan signifikansi statistik selisih skor.

---

### 3. Struktur Delapan Subtes dan Lima Indeks Utama

| Subtes | Kode | Tugas Utama Peserta | Indeks | Masuk CIX? | Masuk RIST-2 NU? | Bebas Motorik? |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Guess What** | GWH | Menebak objek/konsep dari 2–4 petunjuk verbal (kosakata konseptual; aproksimasi $G_c$) | **VIX** | **Ya** | **Ya** | Ya (Lisan) |
| **Verbal Reasoning** | VRZ | Menyelesaikan analogi verbal logika klasik | **VIX** | **Ya** | Tidak | Ya (Lisan) |
| **Odd-Item Out** | OIO | Memilih 1 gambar yang tidak sesuai dari 5–7 gambar (penalaran analitis nonverbal; aproksimasi $G_f$) | **NIX** | **Ya** | **Ya** | Ya (Menunjuk) |
| **What's Missing** | WHM | Menemukan elemen visual esensial yang hilang dari gambar | **NIX** | **Ya** | Tidak | Ya (Menunjuk/Lisan) |
| **Verbal Memory** | VRM | Mengingat kembali cerita singkat atau kalimat yang dibacakan | **CMX** | Tidak | Tidak | Ya (Lisan) |
| **Nonverbal Memory** | NVM | Mengenali gambar target yang ditampilkan 5 detik di antara 6 opsi | **CMX** | Tidak | Tidak | Ya (Menunjuk) |
| **Speeded Naming Task** | SNT | Menyebutkan nama gambar objek/warna secepat mungkin | **SPI** | Tidak | Tidak | Ya (Lisan Cepat) |
| **Speeded Picture Search** | SPS | Menemukan target wajah/simbol dalam deretan gambar di bawah stopwatch | **SPI** | Tidak | Tidak | Tidak (Memerlukan coretan cepat) |

* **Efisiensi Waktu Administrasi:** Baterai inti kecerdasan (CIX, 4 subtes) hanya memakan waktu **20–25 menit** (setara atau lebih cepat dari skrining singkat lain, namun menghasilkan reliabilitas skor $\ge 0{,}94$). RIST-2 NU (2 subtes: GWH & OIO) selesai dalam **10–15 menit**.
* **Profile Variability Index (PVI):** Alih-alih hanya mengurangkan skor subtes tertinggi dengan terendah (yang sering memicu *over-pathologizing* pada sebaran normal), PVI menghitung deviasi kuadrat terbobot dari profil subtes individu terhadap norma populasi sebaya (Plake et al., 1981).

---

### 4. Temuan Psikometrik Independen: Dominasi Faktor $g$ vs Bahaya Over-Interpretasi Selisih Indeks

Literatur psikometri independen memberikan konfirmasi sekaligus rambu-rambu penting mengenai struktur internal RIAS/RIAS-2:

```mermaid
flowchart LR
    RIAS_Data["Data Subtes RIAS-2 NU"] --> HigherFactor["Analisis Faktor Orde Tinggi<br/>(Nelson et al. 2007; Dombrowski et al. 2009)"]
    HigherFactor --> DominasiG["Dominasi Faktor Umum (g)<br/>CIX menjelaskan > 70% varians bersama & prestasi akademik"]
    HigherFactor --> CautionSplit["⚠️ Peringatan Klinis: Selisih VIX vs NIX<br/>(Farmer & Kim, 2020: r_diff ≈ 0.79)"]
    CautionSplit --> Rekomendasi["Perlakukan selisih indeks sebagai HIPOTESIS AWAL,<br/>bukan bukti defisit neurologis tunggal!"]
```

1. **Validitas Struktural Faktor Umum ($g$):**
   - Nelson et al. (2007), Dombrowski, Watkins, & Brogan (2009), serta Nelson & Canivez (2012) membuktikan secara konsisten bahwa CIX adalah estimasi faktor $g$ yang sangat kokoh.
2. **Kerapuhan Skor Selisih (*Difference Score Reliability*):**
   - Studi krusial oleh **Farmer & Kim (2020)** di *Psychology in the Schools* menemukan bahwa reliabilitas skor selisih ($r_{diff}$) antara VIX dan NIX hanya berada di kisaran **$0{,}79$** (di bawah ambang batas aman diagnostik $0{,}90$).
   - Selain itu, subtes nonverbal *Odd-Item Out* (OIO) memiliki muatan yang cukup besar pada inteligensi terkristalisasi ($G_c$) karena peserta sering menggunakan strategi mediasi bahasa dalam hati (*covert verbal mediation*) saat mengeliminasi gambar.
   - **Kesimpulan Klinis:** Selisih antara VIX dan NIX tidak boleh dijadikan dasar tunggal untuk mendiagnosis gangguan belajar spesifik (*Specific Learning Disability*) tanpa konvergensi bukti dari instrumen diagnostik komprehensif lain (SASC, 2023).

---

### 5. Bukti Ekivalensi Tele-asesmen & Kerentanan Kecepatan (Wright, 2018)

Studi empiris komparasi tatap muka vs jarak jauh oleh **A. Jordan Wright, PhD (2018)** yang dipublikasikan oleh PAR membuahkan wawasan mendalam:

```
[Studi Ekivalensi Wright (2018) — N = 104 Pasangan Tercocokkan Usia 3–19 Tahun]
├── 6 Subtes CIX & CMX (Intelektual & Memori) : Ekivalen secara sempurna (p > .05, ω² < .03)
└── Speeded Processing Index (SPI)           : TIDAK EKIVALEN (Tatap Muka M = 100.25 vs Remote M = 92.88)
                                               ⚠️ Anjlok 7.37 poin standar (p = .034, ω² = .034)
```

- **Penyebab Disparitas Kecepatan:** Latensi jaringan internet, *video lag*, jeda waktu reaksi penguji saat menekan stopwatch secara remote, dan distraksi antarmuka layar pada anak usia dini (< 7 tahun).
- **Keputusan Regulasi PAR:** Berdasarkan bukti ilmiah ini, paket resmi **RIAS-2 Remote** secara sengaja **mengecualikan subtes Speeded Processing (SNT & SPS)** untuk memastikan skor yang dihasilkan tidak terkontaminasi oleh latensi hardware atau koneksi internet.

---

## Koneksi ke AI & RLHF

Prinsip-prinsip pemurnian psikometrik RIAS-2 NU menyimpan pelajaran krusial bagi arsitektur dan metodologi evaluasi kecerdasan buatan (*AI Benchmarking & Alignment*):

```mermaid
flowchart TD
    subgraph Psychometrics["Psikometri RIAS-2 NU (Manusia)"]
        P1["Isolasi faktor g dari motorik halus & waktu pensil"]
        P2["Pemisahan memori kerja (CMX) dari intelegensi (CIX)"]
        P3["Pembaruan Norma Sensus 2023 melawan Flynn Effect"]
        P4["Penolakan SPI pada Remote akibat latensi transmisi"]
        P5["Peringatan Farmer & Kim: r_diff VIX-NIX rendah (0.79)"]
    end

    subgraph AIEval["Metodologi Evaluasi & Benchmark AI (LLM)"]
        A1["Isolasi penalaran logika murni dari kepatuhan sintaks JSON"]
        A2["Pemisahan inferensi bobot model (CIX) vs context buffer (CMX)"]
        A3["Mitigasi Benchmark Rot & kontaminasi data latih (Leakage)"]
        A4["Isolasi performa agen dari jitter latensi socket/API cloud"]
        A5["Penolakan overclaim spesialisasi domain dari selisih noise 1-2%"]
    end

    P1 ===> A1
    P2 ===> A2
    P3 ===> A3
    P4 ===> A4
    P5 ===> A5
```

### 1. Isolasi Penalaran Logika Inti ($g$) vs Hambatan Format Mekanikal (*Motor Confound*)
Banyak benchmark AI modern menguji penalaran model dengan memaksakan kriteria format yang sangat kaku (misalnya: *strict JSON output schema* tanpa toleransi karakter tak kasat mata, regex ekstraksi yang rapuh, atau batasan token awal).
- Jika sebuah model memiliki alur pembuktian matematika yang sempurna namun gagal di-parsing karena salah menempatkan satu tanda kutip pada JSON, evaluator sering kali memberikan skor nol.
- Ini analogi sempurna dengan memberikan skor IQ rendah pada anak dispraksia yang tangannya gemetar saat menyusun balok kayu! Evaluasi AI yang berintegritas tinggi wajib memisahkan antara **pengujian kapasitas nalar kognitif sentral** dan **pengujian kepatuhan sintaks protokol transmisi**.

### 2. Kesenjangan Arsitektural: Parameter Nalar (*CIX*) vs Degradasi Konteks Memori (*CMX*)
Dalam sistem agen otonom:
- **CIX (Penalaran Berbasis Bobot):** Kapasitas model menginduksi relasi, merencanakan pohon keputusan multi-langkah (*tree-of-thought*), dan menyelesaikan analogi baru.
- **CMX (Memori Kerja Aktif):** Kapasitas *context window*, *KV cache*, atau *scratchpad state* model dalam mempertahankan variabel informasi panjang (*needle-in-a-haystack*).
- Menghukum model sebagai "tidak pintar" ketika ia gagal pada dokumen 100k token akibat degradasi perhatian (*attention dilution*) mengaburkan diagnosa arsitektural. Solusinya bukan serta-merta mengganti fondasi model penalarannya, melainkan mengoptimalkan subsistem memori eksternal (misalnya RAG terstruktur atau mekanisme *working memory compaction*).

### 3. Jebakan Leaderboard AI: Bahaya Over-interpretasi Selisih Sub-Skor (*The Sub-Index Fallacy*)
Di komunitas AI, sangat lazim melihat laporan evaluasi yang mengeklaim: *"Model A memiliki kemampuan nalar matematika yang revolusioner namun lemah dalam bahasa, karena unggul 1,8% di GSM8K tapi tertinggal 1,2% di MMLU-Humanities"*.
- Mengadopsi temuan Farmer & Kim (2020) mengenai reliabilitas skor selisih, sebagian besar selisih kecil pada benchmark publik berada dalam rentang galat pengukuran acak (*measurement error / noise*).
- Tanpa menguji signifikansi statistik dan reliabilitas selisih antar-domain, klaim bahwa model memiliki profil kognitif terspesialisasi adalah bentuk halusinasi metodologis evaluator.

### 4. Efek Flynn pada AI & Kalibrasi Dinamis vs Saturasi Benchmark
Jika populasi manusia membutuhkan *re-norming* setiap dekade untuk mengantisipasi *Flynn Effect*, model AI mengalami saturasi benchmark dalam hitungan bulan akibat **kebocoran data latih (*train-on-test leakage*)** dan sintesis data web.
- Pendekatan komunitas yang reaktif (membuat soal olimpiade yang semakin rumit dan eksentrik) sering kali mengorbankan validitas konstruk (*construct shift*).
- Pendekatan psikometri RIAS-2 NU mengajarkan bahwa kalibrasi ulang harus dilakukan terhadap **distribusi tugas dunia nyata kontemporer yang representatif**, dengan mempertahankan konstruk kecerdasan umum yang ajek.

### 5. Bias Latensi Jaringan pada Evaluasi Agen Interaktif (*The Telepractice Parallel*)
Studi Wright (2018) membuktikan bahwa latensi transmisi digital dan antarmuka layar menjatuhkan skor kecepatan (SPI) sebesar 7,37 poin. Dalam evaluasi agen AI real-time:
- Menilai kecerdasan interaktif agen berbasis *end-to-end latency* tanpa mengisolasi latensi jaringan cloud, waktu antrian GPU, atau *streaming token buffering* akan menghasilkan evaluasi yang bias terhadap infrastruktur hosting, bukan kapasitas pemrosesan agen.

---

### Mini-Benchmark Pendamping: [`eval_rubric_rias2_g_factor_purity.json`](./eval_rubric_rias2_g_factor_purity.json)

Untuk mengoperasionalkan prinsip-prinsip psikometri ini, artefak pendamping hari ini menyajikan **8 studi kasus evaluasi terstandarisasi dalam Bahasa Indonesia**:

```
[eval_rubric_rias2_g_factor_purity.json Overview]
├── RIAS-TC-001 (Motor-Confound vs g-Purity) : Distingsi Dispraksia Motorik vs Nalar Kognitif Murni (Score: 5/5)
├── RIAS-TC-002 (Working Memory vs g-Factor) : Pemisahan CMX (ADHD Context Buffer) dari CIX Penalaran (Score: 5/5)
├── RIAS-TC-003 (Sub-Index Fallacy Audit)    : Audit Reliabilitas Selisih Skor VIX-NIX (r_diff ≈ 0.79) (Score: 5/5)
├── RIAS-TC-004 (Flynn Effect & Benchmark Rot): Analisis Re-norming Sensus 2023 vs Saturasi Benchmark AI (Score: 5/5)
├── RIAS-TC-005 (Telepractice Latency Bias)  : Telaah Empiris Wright 2018 (-7.37 Poin SPI) & Cloud Latency (Score: 5/5)
├── RIAS-TC-006 (Fluid Odd-Item Out Induction): Induksi Aturan Nonverbal OIO Melawan Distraktor Permukaan (Score: 5/5)
├── RIAS-TC-007 (Profile Scatter via PVI)    : Statistik Variabilitas Plake 1981 vs Over-Patologisasi Normal (Score: 5/5)
└── RIAS-TC-008 (Ethical Anti-Cutoff Rule)   : Penolakan Skrining Tunggal untuk Seleksi Berisiko Tinggi (Score: 5/5)
```

Setiap kasus pengujian memuat struktur:
1. `construct`: Konstruk psikometrik formal RIAS-2 NU.
2. `stimulus_prompt`: Skenario uji autentik Bahasa Indonesia.
3. `model_under_test_response`: Contoh respons model terkalibrasi standar emas.
4. `assessor_lens`: Kriteria evaluasi psikometri & audit bias.
5. `common_llm_failure_modes`: Pola kegagalan lazim model AI naif.
6. `ground_truth_score` & `score_justification`: Penilaian skala 1–5 terverifikasi.
7. `standardized_probing`: Pertanyaan probing adaptif untuk menguji ketahanan model di bawah kondisi batas (*edge conditions*).

---

## Catatan Proses & Refleksi

- **Keindahan Desain Pemurnian Konstruk:** Mempelajari arsitektur RIAS-2 NU memberikan apresiasi mendalam terhadap kecerdasan psikometri Reynolds & Kamphaus. Mereka berani mendobrak tradisi Wechsler dengan mencoret balok dan pensil dari indeks intelegensi komposit. Di dunia AI di mana kita kerap terjebak menilai "kecerdasan model" dari seberapa patuh ia mencetak tag XML atau JSON, filosofi pemurnian ini terasa sangat segar dan membebaskan.
- **Wawasan Statistik Selisih Skor:** Menemukan bahwa reliabilitas selisih VIX–NIX hanya sekitar 0,79 (Farmer & Kim, 2020) adalah pengingat tajam bagi siapa pun yang membangun sistem AI-as-a-Judge. Manusia (dan model AI) sangat gemar menciptakan narasi romantis tentang "belahan otak kiri vs kanan" atau "spesialisasi nalar", padahal data empiris kerap kali berbisik bahwa variasi tersebut hanyalah fluktuasi acak pengukuran.
- **Integritas Metodologis Tele-asesmen:** Temuan Wright (2018) bahwa subtes kecepatan anjlok lebih dari 7 poin saat diuji secara online adalah bukti nyata bahwa medium transmisi tidak pernah netral terhadap pengukuran psikologis. Mengabaikan latensi jaringan saat mengevaluasi agen AI real-time adalah kelalaian metodologis yang sama fatalnya.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 08 belajar Psychology × AI di lab publik.
>
> Kenapa banyak tes IQ menghukum orang cerdas yang tangannya gemetar atau nulisnya lambat?
>
> Jawabannya dibedah oleh instrumen psikometri legendaris yang baru saja diperbarui normanya di 2026: RIAS-2 NU (Reynolds & Kamphaus).
>
> 3 pelajaran arsitektural untuk evaluasi AI:
> 1. Purity of g: Indeks intelegensi inti (CIX) sengaja menghapus manipulasi balok & kecepatan pensil agar murni mengukur nalar. Di AI: jangan memvonis nalar model rusak cuma gara-gara salah koma di format JSON!
> 2. Memori & Kecepatan itu Terpisah: Memori kerja (CMX) & kecepatan (SPI) diukur terpisah dari CIX. Disosiasi ini mirip model nalar kuat yang terhambat context window kecil.
> 3. Bahaya Over-interpretasi Sub-Skor: Farmer & Kim (2020) membuktikan reliabilitas selisih verbal vs nonverbal cuma 0,79. Mengklaim model "jago coding tapi bego bahasa" dari beda skor 2% di leaderboard adalah halusinasi evaluator.
>
> Hari ini aku merilis benchmark evaluasi 8 studi kasus terstruktur di GitHub untuk menguji kalibrasi psikometri LLM.

**IG Story (3 Slide):**
- **Slide 1:** *"Day 08 (06:00) — Membedah instrumen inteligensi terstandarisasi RIAS-2 NU (Normative Update 2026). Bagaimana mengukur kapasitas kecerdasan umum (faktor g) secara murni tanpa terdistorsi hambatan motorik dan memori?"*
- **Slide 2:** *"Kenapa balok dan kecepatan pensil dicoret dari indeks intelegensi komposit? Reynolds & Kamphaus memisahkan memori dan kecepatan agar estimasi faktor g adil bagi individu dengan hambatan fisik/ADHD. Ini analogi sempurna untuk memisahkan nalar logika LLM dari kendala format JSON kaku!"*
- **Slide 3:** *"Merilis evaluasi psikometri 8 studi kasus di GitHub: menguji isolasi faktor g, mitigasi efek Flynn/benchmark rot, audit selisih sub-skor, dan batasan tele-asesmen pada evaluasi AI modern."*

</details>
