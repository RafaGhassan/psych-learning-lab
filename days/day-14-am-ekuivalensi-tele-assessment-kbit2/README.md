# Day 14 (06:00) — Ekuivalensi Mode Tele-Assessment KBIT-2 Revised: Ekuivalensi Skor vs Invariansi Konstruk, Bias Fasilitator On-Site, Kendala Hardware/Display, dan Kalibrasi Paritas Evaluasi AI (Local vs Cloud/API Benchmarking)

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_telepractice_mode_equivalence.json`](./eval_rubric_telepractice_mode_equivalence.json)

---

## Inti Konsep

Dalam lanskap psikometri pasca-pandemi COVID-19, asesmen psikologis jarak jauh (*tele-assessment / telepractice*) telah bertransformasi dari sekadar respons darurat menjadi modalitas permanen dalam praktik klinis, asesmen neuropsikologis, dan evaluasi penempatan sekolah. Namun, peralihan dari ruang periksa tatap muka fisik ke antarmuka layar digital memicu perdebatan fundamental di kalangan pakar pengukuran: **apakah skor yang diperoleh seorang peserta di depan komputer rumahnya benar-benar memiliki makna psikometrik yang setara dengan skor yang diperoleh di hadapan seorang psikolog secara langsung?**

Untuk menjawab tantangan ini, **Kaufman Brief Intelligence Test, Second Edition Revised (KBIT-2 Revised)** yang dirilis oleh Pearson Clinical Assessment (2022) mencatat tonggak sejarah baru sebagai **tes inteligensi terstandarisasi pertama yang secara resmi mengintegrasikan data normatif dari administrasi jarak jauh (*remote assessment*) ke dalam satu norma nasional terpadu** (Kaufman & Kaufman, 2022a, 2022b; Mulligan & Ayoub, 2023).

Namun, sebagaimana diulas secara kritis oleh **Christy A. Mulligan** dan **Justin L. Ayoub** (2023) dalam *Journal of Intelligence*, serta dipertegas oleh standar pedoman resmi **Canadian Psychological Association (CPA, 2025)** *Psychological Tele-Assessment: Guidelines for Canadian Psychologists*: **Ekuivalensi skor kelompok (*score equivalency*) semata TIDAK CUKUP untuk membuktikan validitas atau invariansi konstruk (*construct invariance*) pada level individu.**

```mermaid
flowchart TD
    subgraph Publisher["Studi Ekuivalensi Publisher (Pearson / Wright)"]
        Controlled["Kondisi Terkontrol Ketat:<br/>Klinik On-Site + Proktor Terlatih + Hardware Seragam"]
        SmallDiff["Selisih Rerata Kelompok Kecil (d < 0.10, r > 0.90)"]
        Controlled --> SmallDiff
    end

    subgraph Organic["Realitas Lapangan Organik (Mulligan & Ayoub, 2023)"]
        HomeEnv["Lingkungan Rumah Organik:<br/>Disparitas Hardware + Internet Fluktuatif + Distraksi Domestik"]
        Variance["Ledakan Varians Nir-Konstruk (Construct-Irrelevant Variance)"]
        HomeEnv --> Variance
    end

    subgraph Ancaman["Tiga Sumber Distorsi Pengukuran"]
        Variance --> T1["1. Bias Fasilitator On-Site<br/>(Clever Hans Effect / Scaffolding Tersembunyi)"]
        Variance --> T2["2. Kendala Geometri Layar & Latensi<br/>(Pelanggaran Layar 15 Inci & Lag Audio/Video)"]
        Variance --> T3["3. Penurunan Tugas Berkecepatan<br/>(Anak Usia Muda di Speeded Tasks)"]
    end

    subgraph Keputusan["Dampak Keputusan Taruhan Tinggi (High-Stakes)"]
        T1 & T2 & T3 --> CutOff["Arbitrary Cut-Off Fallacy:<br/>Pergeseran 1-2 Poin Menembus Batas Legal Disabilitas (IQ < 70) / Keberbakatan (IQ >= 130)"]
    end
```

---

### 1. Tonggak Norma Terpadu KBIT-2 Revised vs Paradoks Ekuivalensi Skor

Dalam Bab 5 *KBIT-2 Revised Manual* (Kaufman & Kaufman, 2022b), Pearson mempublikasikan hasil dari tiga studi ekuivalensi mode (*in-person vs remote*):
- Pada sampel anak usia sekolah (usia 6–16 tahun, $n = 262$), selisih rerata skor antar-mode sangat minim, berkisar antara **0,01 hingga 0,72 poin** dengan ukuran efek (*effect size*) $d = 0,00 \text{ hingga } 0,09$.
- Pada sampel lintas rentang usia 6–89 tahun ($n = 108$), selisih rerata berkisar antara **0,29 hingga 1,57 poin** dengan ukuran efek $d = 0,07 \text{ hingga } 0,11$.
- Atas dasar bukti ini, Pearson menggabungkan data dari kedua mode administrasi untuk membentuk data normatif nasional 2021 yang disesuaikan dengan Sensus AS terbaru.

#### Paradoks Mulligan & Ayoub (2023)
Meskipun data kelompok menunjukkan komparabilitas yang mengesankan, **Mulligan & Ayoub (2023)** mengingatkan adanya bahaya metodologis:
1. **Ketiadaan Bukti Invariansi Pengukuran Laten:** Skor rerata yang sama ($d \approx 0$) dapat dihasilkan dari proses kognitif yang berbeda jika terjadi kontaminasi varians nir-konstruk (*construct-irrelevant variance*). Sebagai contoh, seorang peserta yang mengalami kesulitan melihat detail visual di layar kecil mungkin mengompensasinya dengan menebak beruntun, atau dibantu oleh isyarat mikro dari pendampingnya.
2. **Keterbatasan Kondisi Uji Publisher:** Mayoritas studi ekuivalensi awal (misal Wright, 2018a, 2020) mengadministrasikan kondisi *remote* di fasilitas klinik on-site yang diawasi langsung oleh proktor profesional terlatih dengan koneksi internet serat optik dedicated. Hasil ini **tidak dapat serta-merta digeneralisasikan** ke kondisi organik di mana anak diuji di kamar tidurnya dengan Wi-Fi rumah yang tidak stabil dan adik yang menangis di kamar sebelah (*Hamner et al., 2022*).

| Dimensi Pengujian | Asesmen Tatap Muka Standar (In-Person) | Asesmen Jarak Jauh (Tele-Assessment) | Sumber Kerentanan Psikometri |
| :--- | :--- | :--- | :--- |
| **Kontrol Lingkungan Fisik** | Ruang kedap suara, pencahayaan terstandarisasi, meja bebas distraksi | Lingkungan rumah organik, potensi interupsi hewan peliharaan/keluarga | Kontaminasi varians lingkungan (*ecological variance*) |
| **Geometri Stimulus Visual** | Buku Stimulus fisik (*Easel Book*) dengan sudut pandang mata terkalibrasi | Beragam ukuran monitor (laptop, all-in-one, tablet) | Distorsi sudut visual retina dan ketajaman perseptual |
| **Interaksi Sosial-Afektif** | Rapport langsung 3D, observasi mikro respons motorik dan kecemasan | Antarmuka video 2D terkompresi, ketiadaan kontak mata langsung | Kelelahan layar (*screen fatigue*) dan hambatan atensi sukarela |
| **Keandalan Waktu (Timing)** | Pengukuran stopwatch fisik langsung oleh psikolog di meja periksa | Terdistorsi oleh latensi transmisi jaringan (RTT) dan *packet jitter* | Bias penalti pada subtes berkecepatan (*speeded tasks*) |
| **Pengawasan Proktor** | Psikolog memegang kendali penuh atas stimulus dan respon | Bergantung pada fasilitator on-site (orang tua / guru) | Risiko scaffolding tersembunyi (*Clever Hans effect*) |

---

### 2. Standar Ketat Perangkat Keras: Aturan Layar 15 Inci & Larangan Smartphone

Pearson Clinical Assessment (2022) dalam panduan *Telepractice and the KBIT-2 Revised* serta standar CPA (2025) Bagian 10 menetapkan batasan teknis yang tidak dapat dinegosiasikan (*non-negotiable technological guardrails*):

```
+-----------------------------------------------------------------------+
|             SPESIFIKASI STANDAR DISPLAY PEARSON (2022)                |
+-----------------------------------------------------------------------+
|  [✓] Ukuran Fisik Layar Peserta: Minimal 15 Inci Diagonal              |
|  [✓] Area Aktif Stimulus Visual: Minimal 9.7 Inci Diagonal (iPad Size)|
|  [✓] Mode Presentasi Q-global®: Wajib Full-Screen Presentation Mode   |
|                                                                       |
|  [✗] DILARANG KERAS:                                                  |
|      - Smartphone (iPhone, Android apa pun resolusinya)               |
|      - iPad Mini atau Tablet Kecil (< 9.7 inci)                       |
|      - Memindai buku stimulus cetak ke file PDF pribadi               |
|      - Mengarahkan buku stimulus fisik ke depan webcam laptop         |
+-----------------------------------------------------------------------+
```

#### Rasional Ergonomi Visual & Psikometri
Mengapa smartphone dilarang meskipun memiliki resolusi layar ultra-tinggi (misalnya layar OLED 460 ppi)?
- **Sudut Visual Fisik (*Visual Angle*):** Pada subtes *Matrices* tingkat lanjut (mengukur fluid intelligence, $G_f$), butir soal memuat elemen pola geometris mikro (arah rotasi garis halus, arsiran pecahan, dan proporsi detail). Menyusutkan ukuran fisik stimulus ke layar smartphone 6 inci mempersempit sudut visual retina.
- **Beban Persepsi Nir-Konstruk:** Tingkat kesulitan item (*item difficulty parameter b*) terdistorsi secara artifisial. Kegagalan peserta bukan disebabkan oleh keterbatasan nalar logisnya, melainkan karena batas akomodasi fisik mata manusia (*visual acuity threshold*).
- **Subtes Verbal Knowledge:** Menuntut perbandingan visual simultan terhadap 6 gambar pilihan. Pada layar kecil, peserta tidak dapat melakukan inspeksi paralel, melainkan terpaksa memeriksa secara serial atau melakukan pembesaran (*zoom*), yang menghancurkan standardisasi administrasi.

---

### 3. Arsitektur Pengawasan: Kamera Sudut Ganda & Mitigasi Bias Fasilitator

Salah satu inovasi prosedural paling penting dalam pedoman Pearson (2022) adalah **Protokol Kamera Sudut Ganda (*Dual-Camera Setup*)** untuk subtes non-verbal (*Matrices* dan *Verbal Knowledge*):

```mermaid
flowchart LR
    subgraph PosisiPeserta["Setup Fisik Peserta di Rumah"]
        Screen["Layar Komputer Utama (>= 15 Inci)<br/>Menampilkan Q-global Digital Stimulus"]
        Webcam1["Kamera 1 (Webcam Laptop):<br/>Menghadap Wajah & Kontak Mata"]
        Camera2["Kamera 2 (Smartphone/Tablet Samping):<br/>Posisi Landscape di Samping Meja"]
        Examinee["Peserta Asesmen"]
        Facilitator["Fasilitator On-Site (Duduk di Belakang)"]
        
        Examinee --> Screen
        Webcam1 -.-> Examinee
        Camera2 -.-> Screen
        Camera2 -.-> Examinee
        Facilitator -.-> Examinee
    end

    subgraph ObservasiAsesor["Ruang Kontrol Psikolog Virtual"]
        Feed1["Feed Video 1: Ekspresi Wajah, Regulasi Diri, & Kontak Mata"]
        Feed2["Feed Video 2: Tampilan Layar Real-Time, Keyboard/Mouse, & Tangan Menunjuk"]
    end

    Webcam1 ==> Feed1
    Camera2 ==> Feed2
```

1. **Verifikasi Respons Menunjuk (*Pointing Responses*):** Pada anak kecil atau individu dengan hambatan bahasa, respons subtes *Matrices* diberikan dengan menunjuk gambar di layar. Mengandalkan webcam wajah tunggal memaksa penguji menebak arah lirikan mata—sebuah malpraktik yang merusak reliabilitas antar-penilai (*inter-rater reliability*). Kamera kedua berposisi landscape merekam tangan peserta dan layar secara bersamaan tanpa keraguan.
2. **Membongkar Efek Clever Hans pada Fasilitator On-Site:**
   - Fasilitator (orang tua atau guru pendamping) sering kali secara tidak sadar memberikan bantuan: tarikan napas tajam saat anak menunjuk pilihan yang salah, anggukan kepala mikro, atau pengulangan intonasi prompt (*subtle affective scaffolding*).
   - Hal ini mengubah skor anak dari kapasitas mandiri menjadi performa kemitraan (*dyadic performance*), yang dapat menggelembungkan skor kognitif hingga +10 hingga +15 poin secara semu.
   - **Protokol CPA (2025):** Fasilitator wajib dilatih sebelum tes dan diposisikan duduk di belakang peserta (di luar garis pandang anak) dengan instruksi tegas untuk tidak melakukan intervensi verbal maupun non-verbal.

---

### 4. Kerentanan Tugas Berkecepatan (*Speeded Tasks*) & Ambang Batas Kaku (*Cut-Off Fallacy*)

#### Temuan Wright (2018a) pada Anak Usia Dini ($\le 7$ Tahun)
Pada tugas-tugas berkecepatan (*processing speed / Gs*), anak-anak usia 7 tahun ke bawah yang diuji secara *remote* mencetak skor lebih rendah secara signifikan dibandingkan kelompok tatap muka. Dua faktor kausal yang saling bertumpuk:
1. **Jeda Transmisi Asinkron (*Network Round-Trip Latency*):** Latensi audio/video 200–500 ms memotong waktu respons stopwatch penguji secara sistematis.
2. **Kerapuhan Atensi Sukarela (*Voluntary Attention Fragmentation*):** Anak usia dini membutuhkan kehadiran fisik 3D untuk memfokuskan stamina kognitif; antarmuka digital 2D memicu disosiasi atensi selektif lebih cepat.

#### Bahaya *Arbitrary Cut-Off Fallacy* (McNicholas et al., 2018; Mulligan & Ayoub, 2023)
Dalam regulasi penentuan disabilitas intelektual (Intellectual Disability / ID) di berbagai yurisdiksi:
- Banyak lembaga menerapkan angka pemotongan kaku (*fixed cutoff*), misalnya $IQ < 70$.
- Dengan $SEM$ tes komposit berkisar antara $3.5$ hingga $5.0$ poin, margin kesalahan pada interval kepercayaan 95% ($CI_{95\%}$) mencapai $\pm 7$ hingga $\pm 10$ poin!
- Jika seorang anak memperoleh skor teramati $IQ = 71$ via tele-assessment ($CI_{95\%}: [63, 79]$), menolak bantuan intervensi pendidikan khusus hanya karena angka 71 berada di atas 70 adalah **malpraktik psikometrik berat**. Variasi kecil akibat latensi jaringan atau kelelahan layar di rumah sudah cukup untuk menggeser angka teramati melintasi garis batas tersebut.

---

## Koneksi ke AI & RLHF

Pelajaran berharga dari standarisasi tele-assessment KBIT-2 Revised dan telaah kritis Mulligan & Ayoub (2023) memberikan cetak biru metodologis yang sangat dibutuhkan dalam **Rekayasa Evaluasi Sistem AI (MLOps LLM Benchmarking & Evaluation Parity)**.

```mermaid
flowchart TD
    subgraph Psych["Dilema Tele-Assessment Psikometri"]
        P1["Kondisi Terkontrol vs Lingkungan Rumah Organik"]
        P2["Aturan Layar 15 Inci vs Larangan Smartphone"]
        P3["Bias Scaffolding Fasilitator (Clever Hans)"]
        P4["Penurunan Skor Akibat Latensi Jaringan"]
        P5["Kewajiban Dokumentasi Keterbatasan (CPA 2025)"]
    end

    subgraph AI["Paralel Evaluasi AI & LLM Benchmarking"]
        A1["Paritas Lingkungan Inferensi:<br/>Local Raw (FP16/BF16) vs Cloud API Terkuantisasi (FP8/INT4)"]
        A2["Kendala Geometri Visual Multimodal:<br/>Resolusi Asli vs Downsampling Token Patch VLM (336x336)"]
        A3["Prompt Contamination & Few-Shot Leakage:<br/>Harness Evaluasi Membocorkan Isyarat Heuristik Jawaban"]
        A4["Benchmarking Suara Duplex Real-Time:<br/>Normalisasi Latensi Kernel vs Transport RTT"]
        A5["Evaluation Provenance & Model Cards:<br/>Transparansi Hardware, Suhu, Kuantisasi, & System Wrappers"]
    end

    P1 <==> A1
    P2 <==> A2
    P3 <==> A3
    P4 <==> A4
    P5 <==> A5
```

### 1. Paritas Lingkungan Inferensi: Local Raw vs Cloud API Terkuantisasi

Dalam industri AI saat ini, banyak tim pengembang mengevaluasi model pada leaderboard publik menggunakan bobot lokal berpresisi penuh (FP16/BF16) di bawah framework terisolasi (misal vLLM dengan greedy decoding deterministik). Namun saat model diluncurkan ke endpoint Cloud API komersial:
- Model mengalami **kuantisasi agresif (FP8, INT4, atau AWQ)**, aktivasi *speculative decoding*, dan *dynamic batching*.
- **Ilusi Paritas Skor:** Skor akurasi benchmark MMLU atau GSM8K rata-rata mungkin hanya turun 0.3% (tampak ekuivalen layaknya studi ekuivalensi publisher $d < 0.10$). Namun, pada pengujian penalaran mendalam dan ketahanan adversarial (*adversarial robustness*), model API mengalami keruntuhan logika laten.
- **Prinsip Evaluasi:** Tim AI tidak boleh mendeklarasikan performa model produksi hanya berdasarkan benchmark bobot mentah lokal. Evaluasi wajib dijalankan secara langsung pada endpoint produksi (*production endpoint parity audit*).

### 2. Prompt Scaffolding Leakage = Efek Clever Hans pada LLM

Sama seperti orang tua yang mengangguk atau menarik napas saat anak ragu-ragu di subtes *Riddles*, harness evaluasi AI kerap memberikan bantuan tersembunyi yang merusak validitas konstruk benchmark:
- **Few-Shot Format Leakage:** Contoh few-shot di dalam prompt secara tidak sengaja memuat petunjuk struktural (misal jawaban benar selalu merupakan kalimat terpanjang atau memuat kata tertentu). Model AI mengeksploitasi keteraturan format ini (*shortcut learning*) dan mencetak skor 90%+, padahal kapasitas penalarannya kosong.
- **System Prompt Over-Scaffolding:** Menyuntikkan instruksi penalaran yang terlalu eksplisit pada system prompt menciptakan ilusi kecerdasan semu. Begitu model beroperasi dalam zero-shot terbuka di tangan pengguna, model mengalami halusinasi parah.
- **Mitigasi:** Standarisasi pengujian AI wajib memberlakukan *un-scaffolded zero-shot robustness probes* dan pengacakan permutatif pada susunan opsi jawaban.

### 3. Geometri Resolusi Multimodal = Aturan Layar 15 Inci

Menampilkan subtes *Matrices* di smartphone 6 inci analog sempurna dengan memaksakan gambar beresolusi tinggi (misal diagram teknis 2000x2000 piksel) ke dalam encoder visual Vision-Language Models (VLM) yang memiliki batas resolusi tetap (misal CLIP ViT 336x336 piksel):
- Downsampling destruktif memburamkan teks kecil dan detail grafik.
- Ketika model salah menjawab, evaluator yang naif mengklaim bahwa 'penalaran spasial AI tersebut buruk', padahal kegagalan itu murni merupakan **artefak kompresi input visual**.
- Kalibrasi VLM modern mewajibkan arsitektur *Dynamic Patch Tiling* agar stimulus disajikan pada resolusi natif tanpa merusak parameter kesulitan tugas.

### 4. Transparansi Provenans Evaluasi (CPA 2025 vs AI Model Cards)

Pedoman CPA (2025) mewajibkan psikolog mencantumkan *Limitation Statement* yang mendokumentasikan setiap gangguan koneksi, jeda transmisi, dan adaptasi hardware virtual.
- Dalam ekosistem AI, ketiadaan transparansi inferensi telah memicu krisis reproduktifitas (*AI evaluation reproducibility crisis*). Klaim SOTA sering kali tidak dapat diulang oleh peneliti independen karena penyedia model menyembunyikan versi dependensi, tingkat kuantisasi, dan prompt wrapper.
- Mengadopsi standar etika psikometri: setiap rilis benchmark model AI wajib menyertakan **Evaluation Bill of Materials (EBOM)** yang mencatat hash repositori evaluasi, spesifikasi akselerator GPU/TPU, parameter suhu inferensi, dan log kegagalan secara terbuka.

---

### Mini-Benchmark Pendamping: [`eval_rubric_telepractice_mode_equivalence.json`](./eval_rubric_telepractice_mode_equivalence.json)

Laboratorium hari ini dilengkapi dengan **8 studi kasus evaluasi terstandarisasi dalam Bahasa Indonesia** yang menguji kalibrasi psikometri dan paritas sistem evaluasi AI:

```
[eval_rubric_telepractice_mode_equivalence.json Overview]
├── TELE-TC-001 (Score Equivalency Paradox) : Paradoks Ekuivalensi Skor Rerata vs Invariansi Konstruk Organik (Score: 5/5)
├── TELE-TC-002 (Display Geometry & 15-Inch): Standar Layar 15 Inci & Larangan Smartphone vs Downsampling VLM (Score: 5/5)
├── TELE-TC-003 (Facilitator Bias & Cuing)  : Efek Clever Hans Fasilitator On-Site vs Few-Shot Prompt Leakage (Score: 5/5)
├── TELE-TC-004 (Speeded Tasks & Latency)   : Kerentanan Subtes Berkecepatan vs Evaluasi Model Suara Real-Time (Score: 5/5)
├── TELE-TC-005 (CPA 2025 Client Suitability): Kriteria Skrining Kelayakan vs Circuit Breaker pada Agen AI (Score: 5/5)
├── TELE-TC-006 (Arbitrary Cutoff Fallacy)  : Dampak Pergeseran Skor 1 Poin pada Hukum vs False Leaderboard Rank (Score: 5/5)
├── TELE-TC-007 (Dual-Camera Architecture)  : Protokol Kamera Ganda Pearson vs Multi-View Observability AI Traces (Score: 5/5)
└── TELE-TC-008 (CPA 2025 Provenance Ethics): Klausul Keterbatasan Tertulis vs Transparansi Kartu Model AI (Score: 5/5)
```

Setiap kasus pengujian memuat struktur psikometrik formal:
1. `construct`: Konstruk psikometrik formal KBIT-2 Revised & arsitektur evaluasi AI.
2. `stimulus_prompt`: Skenario uji autentik Bahasa Indonesia.
3. `model_under_test_response`: Contoh respons model terkalibrasi standar emas (*gold standard*).
4. `assessor_lens`: Lensa evaluasi psikometri & audit bias evaluator.
5. `common_llm_failure_modes`: Pola kegagalan lazim model AI naif.
6. `ground_truth_score` & `score_justification`: Penilaian skala 1–5 terverifikasi.
7. `standardized_probing`: Pertanyaan probing adaptif untuk menguji ketahanan model pada kondisi batas (*boundary stress test*).

---

## Catatan Proses & Refleksi

- **Standardisasi Bukan Sekadar Tempat Duduk:** Membedah KBIT-2 Revised dan telaah kritis Mulligan & Ayoub (2023) menyadarkan kita bahwa esensi dari standardisasi psikometri bukanlah apakah tes dilakukan di atas meja kayu di klinik atau di depan layar laptop di rumah. Standardisasi adalah tentang **kontrol terhadap varians nir-konstruk**. Ketika variabel luar (seperti ukuran layar, gema audio, dan lirik mata orang tua) tidak dikendalikan, skor angka kehilangan makna murninya.
- **Bahaya Obsesi Angka Rata-Rata:** Di ranah psikometri maupun rekayasa AI, praktisi kerap terlena oleh ukuran efek agregat yang kecil ($d < 0.10$ atau akurasi rata-rata yang hanya berselisih 0.3%). Mengabaikan varians tingkat individu dan interval kepercayaan adalah jebakan fatal yang dapat merampas hak pendidikan seorang anak atau meloloskan model AI yang rapuh ke lingkungan produksi.
- **Integritas Transparansi:** Standar etika CPA (2025) mengajarkan kejujuran profesional yang luar biasa: jika tes mengalami gangguan teknis, seorang psikolog tidak boleh berpura-pura bahwa semuanya berjalan lancar demi menjaga wibawa laporan. Pelajaran ini harus diadopsi sepenuhnya oleh komunitas pengembang AI yang kerap menyembunyikan trik kuantisasi dan perancah prompt di balik klaim keunggulan benchmark publik.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 14 belajar Psychology × AI di lab publik.
>
> Menguji inteligensi anak lewat Zoom itu praktis. Mengevaluasi model AI jutaan parameter lewat Cloud API juga praktis.
>
> Tapi apakah skornya benar-benar ekuivalen dengan kondisi aslinya?
>
> Hari ini aku membedah instrumen legendaris KBIT-2 Revised (Pearson, 2022) bersama telaah kritis Mulligan & Ayoub (2023, Journal of Intelligence) dan standar Canadian Psychological Association (CPA, 2025):
>
> 3 pelajaran krusial untuk evaluasi AI modern:
> 1. Ekuivalensi Skor Rerata BUKAN Invariansi Konstruk: Selisih skor rerata kecil di klinik (d < 0.10) hancur saat tes dibawa ke rumah karena kebisingan dan hardware yang timpang. Di AI: jangan percaya skor model di Cloud API terkuantisasi sama dengan bobot FP16 lokal hanya karena akurasi MMLU-nya mirip!
> 2. The 15-Inch Rule & Smartphone Ban: Pearson melarang keras smartphone karena menyusutkan sudut visual pada subtes Matrices. Di Multimodal AI: downsampling gambar ke resolusi tetap (336x336) merusak nalar spasial VLM akibat artefak kompresi, bukan kelemahan nalar model!
> 3. Clever Hans Bias: Orang tua yang mendampingi anak kerap membocorkan isyarat mikro non-verbal. Ini identik dengan few-shot prompt leakage yang membocorkan pola format jawaban pada benchmark AI!
>
> Merilis benchmark evaluasi 8 studi kasus terstruktur di GitHub untuk menguji kalibrasi paritas evaluasi AI.

**IG Story (3 Slide):**
- **Slide 1:** *"Day 14 (06:00) — Membedah ekuivalensi mode tele-assessment kognitif pada KBIT-2 Revised (Pearson, 2022) dan telaah kritis Mulligan & Ayoub (2023). Apakah tes IQ virtual lewat layar komputer valid dan setara dengan tatap muka?"*
- **Slide 2:** *"Kenapa Pearson melarang smartphone dan mewajibkan layar minimal 15 inci? Sudut visual yang menyusut mendistorsi tingkat kesulitan butir soal! Di dunia AI, ini mirip dengan Vision-Language Models yang gagal menjawab bagan karena gambarnya di-downsample secara agresif."*
- **Slide 3:** *"Merilis tolok ukur evaluasi 8 studi kasus di GitHub: membedah paradoks ekuivalensi skor rerata, bias scaffolding fasilitator (Clever Hans), penalti latensi pada subtes kecepatan, hingga paritas evaluasi model lokal vs Cloud API terkuantisasi."*

</details>
