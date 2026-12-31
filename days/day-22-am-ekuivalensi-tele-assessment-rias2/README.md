# Day 22 (06:00) — Ekuivalensi Tele-Assessment RIAS-2 NU (Wright, 2018; PAR, 2020): Anomali Defisit Kecepatan Pemrosesan (SPI Drop), Ketahanan Indeks Inteligensi Inti (CIX) & Memori (CMX), Protokol Proctoring Dual-Camera, serta Mitigasi Latensi & Modality Noise pada Evaluasi Model AI

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_rias2_teleassessment_modality_parity.json`](./eval_rubric_rias2_teleassessment_modality_parity.json)

---

## Inti Konsep

Dalam lanskap psikometri modern, peralihan mode administrasi dari tatap muka (*in-person / face-to-face*) ke jarak jauh berbasis teknologi telekonferensi (*tele-assessment / remote administration*) sering kali dipandang secara keliru sebagai sekadar masalah teknis "memindahkan stimulus buku ke layar komputer". Pandangan reduksionis ini mengabaikan prinsip fundamental psikometri: **perubahan medium administrasi berpotensi mengubah konstruk psikologis yang sedang diukur (*construct-irrelevant variance*)**. Jika stimulus visual terkompresi oleh resolusi monitor, instruksi audio mengalami desinkronisasi latensi jaringan, atau atensi subjek terdistorsi oleh antarmuka perangkat lunak, maka norma standardisasi yang dikumpulkan pada kondisi tatap muka tidak dapat lagi digeneralisasikan secara sah (*invariance failure*).

Ketika Psychological Assessment Resources (PAR, Inc.) merancang panduan resmi administrasi jarak jauh untuk ***Reynolds Intellectual Assessment Scales, Second Edition* (RIAS-2)** dan pembaruan normatifnya (**RIAS-2 NU, 2026**; Reynolds & Kamphaus, 2026), mereka tidak mengasumsikan ekuivalensi begitu saja. PAR berkolaborasi dengan PresenceLearning untuk melakukan studi ekuivalensi empiris berskala nasional yang dipimpin oleh **A. Jordan Wright, Ph.D., ABAP (New York University; Wright, 2018)**.

Hasil studi ini mengungkap sebuah **disosiasi psikometrik yang sangat mencengangkan**:
1. **Ketahanan Paritas Konstruk Inti ($g$) dan Memori**: Indeks penalaran kognitif inti (**CIX**) dan indeks memori (**CMX**) terbukti memiliki ekuivalensi yang sangat kuat antara format tatap muka dan daring. Norma cetak dapat dipertukarkan (*interchangeable*) tanpa penyesuaian khusus.
2. **Anomali Kegagalan Ekuivalensi Kecepatan Pemrosesan (**SPI Drop**)**: Subtes yang berbatas waktu cepat (*speeded tasks*) mengalami penurunan skor rata-rata yang sangat signifikan secara statistik ($p = .034, \omega^2 = .034$) dengan defisit rata-rata sebesar **7,37 poin standar** (hampir 0,5 $SD$!) pada kelompok jarak jauh.
3. **Keputusan Metodologis Radikal PAR**: Berdasarkan data empiris tersebut, PAR secara resmi **mengecualikan subtes Speeded Processing (SNT dan SPS) dari baterai resmi RIAS-2 Remote**.

```mermaid
flowchart TD
    subgraph InputStudy["1. Studi Ekuivalensi RIAS-2 (Wright, 2018; N=104 Matched Pairs)"]
        Trad["Administrasi Tradisional<br/>Tatap Muka Langsung (N=52)"]
        Remote["Administrasi Jarak Jauh<br/>Telekonferensi PresenceLearning (N=52)"]
    end

    subgraph UjiPsikometrik["2. Uji Hipotesis & Ukuran Efek (Kriteria: p ≥ .05 & ω² ≤ .03)"]
        CIX_Eval["Composite Intelligence Index (CIX)<br/>In-Person: 103.27 | Remote: 99.25<br/>t = 1.432, p = .155, ω² = .010<br/>✅ EKUIVALEN PENUH"]
        CMX_Eval["Composite Memory Index (CMX)<br/>In-Person: 98.08 | Remote: 100.38<br/>t = -0.820, p = .414, ω² = -.003<br/>✅ EKUIVALEN PENUH"]
        SPI_Eval["Speeded Processing Index (SPI)<br/>In-Person: 100.25 | Remote: 92.88<br/>t = 2.152, p = .034, ω² = .034<br/>🔴 GAGAL EKUIVALENSI (Drop 7.37 Poin)"]
    end

    InputStudy --> UjiPsikometrik

    subgraph AnalisisUsia["3. Dekomposisi Perkembangan & Kontrol Atensi (Enns & Brodeur, 1989)"]
        Under7["Usia < 7 Tahun (Anak Dini)<br/>Atensi selektif sukarela belum matang<br/>Terdistorsi periferal antarmuka digital"]
        Over7["Usia 7–19 Tahun (Anak & Remaja)<br/>Atensi selektif matang<br/>t = 1.657, p = .102, ω² = .021 (Ekuivalen)"]
        SPI_Eval --> Under7
        SPI_Eval --> Over7
    end

    subgraph RegulasiPAR["4. Regulasi Resmi Baterai RIAS-2 Remote (PAR, 2020)"]
        Exclusion["Eksklusi Resmi SPI<br/>Baterai Remote hanya mengukur CIX (4 subtes) & CMX (2 subtes)"]
        Fidelity["Protokol Fidelitas Ketat<br/>• Layar Minimal 11–15 Inci (No Smartphone)<br/>• Dual HD Camera (Wajah & Meja Kerja)<br/>• Drawing/Annotation Tools Wajib<br/>• Fasilitator Netral (Zero Inadvertent Cuing)"]
        Under7 --> Exclusion
        Over7 --> Exclusion
        Exclusion --> Fidelity
    end

    subgraph TranslasiAI["5. Implikasi ke Benchmarking & Evaluasi Agen AI"]
        LatencyIso["Isolasi Latensi Jaringan vs Model Thinking Time<br/>(Decoupling Speeded Metrics dari Kemampuan Hakiki)"]
        ToolFriction["Mitigasi Friksi Antarmuka Tool-Use (JSON Schema vs Semantik)<br/>(Mencegah Zero-Score Collapse akibat Cacat Sintaksis)"]
        CleanRoom["Protokol Double-Blind Clean Room LLM-as-a-Judge<br/>(Eliminasi Prior Reviewer Leakage & Anchoring Bias)"]
        Fidelity --> LatencyIso
        Fidelity --> ToolFriction
        Fidelity --> CleanRoom
    end
```

---

### 1. Formulasi & Temuan Empiris Studi Ekuivalensi Wright (2018)

Studi yang dilakukan oleh **A. Jordan Wright (2018)** memanfaatkan desain kasus-kontrol berpasangan (*case-control matched design*) untuk meminimalkan variabel perancu. Sebanyak $N = 104$ peserta usia 3 hingga 19 tahun dipasangkan secara presisi berdasarkan usia, jenis kelamin, ras/etnis, tingkat pendidikan orang tua, dan wilayah geografis (termasuk 14 pasang anak kembar). Setengah peserta diuji secara tatap muka tradisional, dan setengah lainnya diuji secara daring via platform *PresenceLearning* dengan fidelitas tinggi.

Untuk menentukan ekuivalensi, penelitian ini menerapkan kriteria ganda yang sangat ketat:
- **Uji Signifikansi Statistik**: Nilai $p \ge .05$ (uji $t$ dua sisi), yang membuktikan tidak adanya perbedaan yang signifikan secara statistik.
- **Ukuran Efek Terkoreksi (*Omega Squared*, $\omega^2$)**: Ambang batas $\omega^2 \le .03$, dipilih secara metodologis (Olejnik & Algina, 2003; Cohen, 1992; Button et al., 2013) untuk mengoreksi keterbatasan ukuran sampel agar kesimpulan tidak bias akibat masalah *power*.

Tabel berikut menyajikan dekomposisi statistik deskriptif dan inferensial dari studi Wright (2018):

| Subtes / Indeks | Singkatan | Konstruk Kognitif | Rerata Tatap Muka ($SD$) | Rerata Daring Remote ($SD$) | Nilai $t$ | Nilai $p$ | Ukuran Efek ($\omega^2$) | Status Ekuivalensi |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Guess What** | GWH | Kosakata & Penalaran Verbal ($G_c$) | 49,98 (11,88) | 47,10 (11,06) | 1,282 | .203 | .006 | **Ekuivalen** |
| **Odd-Item Out** | OIO | Penalaran Spasial & Analitis ($G_f$) | 52,65 (10,49) | 52,06 (10,23) | 0,293 | .770 | -.009 | **Ekuivalen** |
| **Verbal Reasoning** | VRZ | Analogi Analitis Verbal ($G_c$) | 49,62 (11,99) | 47,62 (10,77) | 0,895 | .373 | -.002 | **Ekuivalen** |
| **What's Missing** | WHM | Visualisasi & Gestalt Spasial ($G_v$) | 56,12 (9,33) | 52,40 (12,46) | 1,720 | .089 | .018 | **Ekuivalen** |
| **Verbal Memory** | VRM | Memori Jangka Pendek Auditori | 47,19 (10,32) | 47,04 (11,28) | 0,073 | .942 | -.010 | **Ekuivalen** |
| **Nonverbal Memory** | NVM | Rekognisi Memori Visual | 50,88 (7,61) | 53,44 (7,14) | -1,768 | .080 | .020 | **Ekuivalen** |
| **Speeded Naming Task** | SNT | Kecepatan Penamaan Objek Otomatis | 52,31 (9,28) | 48,44 (11,55) | 1,881 | .063 | .024 | Marginal / Rentan |
| **Speeded Picture Search** | SPS | Kecepatan Diskriminasi Visual | 47,81 (9,91) | 43,81 (13,91) | 1,689 | .094 | .018 | Marginal / Rentan |
| **Verbal Intelligence Index** | **VIX** | Kemampuan Verbal Terkristalisasi | 99,56 (16,96) | 95,94 (15,39) | 1,138 | .258 | .003 | **Ekuivalen** |
| **Nonverbal Intelligence Index** | **NIX** | Kemampuan Penalaran Spasial/Fluida | 106,31 (12,86) | 102,94 (12,85) | 1,335 | .185 | .007 | **Ekuivalen** |
| **Composite Intelligence Index** | **CIX** | **Estimasi Inteligensi Umum ($g$)** | **103,27 (15,02)** | **99,25 (13,56)** | **1,432** | **.155** | **.010** | **EKUIVALEN KOKOH** |
| **Composite Memory Index** | **CMX** | **Kapasitas Memori Total** | **98,08 (14,17)** | **100,38 (14,54)** | **-0,820** | **.414** | **-.003** | **EKUIVALEN KOKOH** |
| **Speeded Processing Index** | **SPI** | **Kecepatan Pemrosesan Kognitif** | **100,25 (14,70)** | **92,88 (19,82)** | **2,152** | **.034\*** | **.034\*** | 🔴 **GAGAL EKUIVALENSI** |

*\*Signifikan pada ambang $p < .05$ dan $\omega^2 > .03$. Menunjukkan efek metode yang merugikan format jarak jauh.*

> **Wawasan Kunci Wright (2018):**  
> *"For the four core RIAS-2 subtests (CIX) and the memory subtests (CMX), there was no significant effect for administration procedure ($p > .05, \omega^2 \le .01$). As such, the formats are generally equivalent, and the same norms can be used interchangeably. However, for the speeded tasks, there was a significant method effect... Students evaluated via the online remote platform performed significantly worse."*

---

### 2. Anatomi Kegagalan Ekuivalensi SPI & Efek Perkembangan Atensi Usia

Mengapa tugas kecepatan (*speeded tasks*) mengalami degradasi skor masif sementara tugas penalaran inti (*core power tasks*) tetap stabil? 

Dua faktor penyebab utama berhasil diisolasi oleh Wright (2018) dan tim riset PAR:

1. **Interferensi Latensi & Distraksi Antarmuka Video**:  
   Pada subtes penalaran (*Guess What* atau *Odd-Item Out*), peserta diberikan waktu berpikir bebas tanpa penalti milidetik. Namun pada subtes *Speeded Naming Task* (SNT), peserta harus menyebutkan nama objek secepat mungkin saat stimulus digital ditampilkan. *Buffer latency* transmisi video, desinkronisasi audio telekonferensi, dan jeda pengenalan visual pada monitor memperkenalkan jeda waktu respons semu (*artificial latency delay*).
2. **Kematangan Kontrol Atensi Selektif (*Covert Orienting*)**:  
   Yang paling mengejutkan, subtes *Speeded Picture Search* (SPS) pada kelompok remote sebenarnya diadministrasikan menggunakan kertas fisik yang sama di atas meja anak, namun skornya tetap jatuh. Mengapa?  
   Hal ini berakar pada teori psikologi perkembangan atensi (**Enns & Brodeur, 1989**). Pada anak-anak di bawah usia 7 tahun, sistem kontrol orientasi atensi sukarela (*voluntary covert attention*) belum matang sempurna. Kehadiran layar monitor yang terus menampilkan wajah penguji di hadapan mereka bertindak sebagai *visual distractor* perifer yang kuat, memecah konsentrasi anak saat mengerjakan tugas kertas di atas mejanya.

Ketika Wright (2018) membagi sampel dan menganalisis secara khusus kelompok usia sekolah (**7 hingga 19 tahun; $N = 80$**), fenomena non-ekuivalensi tersebut menghilang:

| Metrik pada Usia 7–19 Tahun | Rerata Tatap Muka ($SD$) | Rerata Daring Remote ($SD$) | Nilai $t$ | Nilai $p$ | Ukuran Efek ($\omega^2$) | Kesimpulan |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Speeded Naming Task (SNT)** | 52,83 (9,56) | 49,50 (11,63) | 1,397 | .166 | .012 | Ekuivalen pada usia $\ge 7$ |
| **Speeded Picture Search (SPS)** | 50,40 (7,52) | 47,93 (9,66) | 1,279 | .205 | .008 | Ekuivalen pada usia $\ge 7$ |
| **Speeded Processing Index (SPI)** | 103,12 (12,85) | 97,70 (16,24) | 1,657 | .102 | .021 | Ekuivalen pada usia $\ge 7$ |

Meskipun secara statistik tugas kecepatan ekuivalen untuk usia $\ge 7$ tahun, **PAR mengambil sikap konservatif demi menjaga keselamatan klinis pasien**: untuk mencegah kesalahan diagnosis pada anak usia dini dan menghindari risiko friksi teknis di lapangan, **Speeded Processing Index (SPI) secara resmi dihapus dari paket protokol RIAS-2 Remote**.

---

### 3. Protokol Fidelitas Administrasi PAR Remote (PAR, 2020)

Agar ekuivalensi skor CIX dan CMX dapat dipertanggungjawabkan secara etik dan hukum, PAR (2020) dan Sisson (Webinar QA) menetapkan serangkaian **syarat fidelitas lingkungan yang non-negosiasi**:

1. **Spesifikasi Perangkat Keras (Hardware Minimum)**:
   - **Ukuran Layar**: Wajib menggunakan monitor komputer desktop/laptop minimal 15 inci atau tablet standar minimal 11 inci. Layar mini-tablet (< 11 inci) dan smartphone dilarang mutlak karena mengompresi sudut visual (*visual angle*) stimulus grafis subtes nonverbal (OIO dan WHM).
   - **Resolusi Layar**: Minimal $800 \times 600$ piksel tanpa artefak kompresi. Pengaturan *auto-lock* layar wajib diubah ke *"Never"*.
2. **Arsitektur Pengawasan Dual-Camera**:
   - Penguji harus dapat melihat wajah peserta (kamera 1) untuk mengamati kontak mata dan tingkat kelelahan, sekaligus meja kerja dan gestur tangan peserta (kamera 2 / *document camera*) untuk memastikan integritas pengerjaan tanpa intervensi fisik tersembunyi.
3. **Persyaratan Antarmuka Perangkat Lunak (Drawing/Annotation Tools)**:
   - Platform telekonferensi wajib mendukung fitur anotasi/coretan layar (*drawing tools*). Peserta menunjuk atau melingkari jawaban pada *e-Stimulus Book* secara langsung menggunakan mouse atau jari (pada tablet). Penguji wajib menghapus coretan sebelum berpindah ke item berikutnya.
   - Mengubah tugas menunjuk nonverbal menjadi deskripsi lisan ("sebutkan nomornya") dilarang keras karena mencemari konstruk penalaran visual dengan tuntutan memori kerja dan artikulasi verbal.
4. **Protokol Fasilitator On-Site & Larangan Kontaminasi Pihak Ketiga (*Anti-Cuing*)**:
   - Fasilitator atau orang tua hanya diizinkan berada di dalam ruangan selama sesi latihan teknis (*practice session*) untuk mengajarkan penggunaan mouse/drawing tool.
   - Saat administrasi subtes resmi dimulai, orang tua **wajib meninggalkan ruangan**. Fasilitator yang ditunjuk tidak boleh memberikan isyarat fisik (menepuk, menunjuk) atau verbal (intonasi penekanan), karena akan memicu *Third-Party Contamination* yang otomatis membatalkan validitas seluruh sesi asesmen.

---

## Koneksi ke AI & RLHF

Pelajaran berharga dari studi ekuivalensi tele-assessment RIAS-2 memberikan cetak biru metodologis yang sangat mendalam untuk arsitektur pengujian model kecerdasan buatan (*AI Benchmarking*), evaluasi agen otonom (*Agentic AI*), dan penyelarasan model berbasis preferensi (*RLHF*):

```
+---------------------------------------------------------------------------------------------------------+
|                  PARALELISME PSIKOMETRI TELE-ASSESSMENT × EVALUASI MODEL AI                             |
+---------------------------------------------------------------------------------------------------------+
| DIMENSI PSIKOMETRI RIAS-2 TELE-ASSESSMENT       | DIMENSI ARSITEKTUR BENCHMARKING MODEL AI              |
+-------------------------------------------------+-------------------------------------------------------+
| 1. Disosiasi CIX vs SPI                         | 1. Isolasi Kapasitas Penalaran vs Latensi Jaringan   |
|    Estimasi faktor g (CIX) dipisahkan secara     |    Akurasi chain-of-thought (reasoning depth) wajib    |
|    sengaja dari kecepatan reaksi berbatas       |    didecoupling dari network latency / TTFT / chunking |
|    waktu (SPI) untuk mencegah polusi motorik.   |    streaming agar model cloud tidak terdiskriminasi.   |
+-------------------------------------------------+-------------------------------------------------------+
| 2. Anomali SPI Drop (7.37 Poin)                 | 2. Single-Score Latency Fallacy                       |
|    Penurunan skor bukan karena penurunan        |    Menggabungkan waktu respons HTTP dengan skor       |
|    kecerdasan kognitif, melainkan latensi audio-|    kebenaran logika memicu false incompetence pada    |
|    video digital dan beban transmisi jaringan.  |    evaluasi performa model API publik.                |
+-------------------------------------------------+-------------------------------------------------------+
| 3. Kendala Antarmuka Drawing Tools              | 3. Modality Friction & Tool-Use Syntax Compliance     |
|    Kegagalan melingkari stimulus karena mouse   |    Kegagalan agen akibat karakter spasi/skema JSON     |
|    macet tidak boleh diartikan bahwa anak tidak  |    kaku tidak boleh membuat skor penalaran logika     |
|    mengetahui jawaban visual yang benar.        |    runtuh menjadi 0 (Zero-Score Collapse).            |
+-------------------------------------------------+-------------------------------------------------------+
| 4. Isolasi Fasilitator & Anti-Cuing             | 4. Clean Room Evaluation pada LLM-as-a-Judge          |
|    Orang tua dilarang membimbing jawaban di     |    Prompt sistem model hakim dilarang menyertakan     |
|    ruangan tes agar independensi data terjaga.  |    catatan reviewer terdahulu agar terbebas dari      |
|    (Eliminasi Construct-Irrelevant Variance).   |    anchoring bias dan konfirmasi bias terinduksi.     |
+-------------------------------------------------+-------------------------------------------------------+
```

### 1. Isolasi Latensi Transmisi Jaringan vs Waktu Berpikir Model (*Speeded vs Power Decoupling*)

Salah satu patologi paling umum dalam leaderboard AI modern adalah membuat metrik komposit tunggal yang menggabungkan kebenaran logika (*Accuracy*) dengan waktu respon total (*Total Response Time / Latency*). 

Model yang diuji melalui API jarak jauh lintas benua akan mengalami penalti latensi transmisi fisik (round-trip fiber hops, gateway queuing, buffer chunking), persis seperti anak yang mengalami drop skor SPI akibat latensi telekonferensi video dalam studi Wright (2018). Latensi transmisi jaringan adalah **faktor lingkungan eksternal**, bukan kapasitas komputasi intrinsik model. 

Arsitektur evaluasi AI yang adil harus mengadopsi prinsip desain RIAS-2:
- **Metrik Penalaran Murni (*Power Metric*)**: Dievaluasi berdasarkan akurasi logika, kedalaman pembuktian, dan kepatuhan constraint tanpa batas waktu arbitrer.
- **Metrik Efisiensi Komputasi (*Computational Throughput*)**: Jika efisiensi ingin diukur, ukur throughput komputasi murni (*Normalized Tokens-per-Second per GPU TFLOPS* atau *Time-to-First-Reasoning-Token* pada runtime engine lokal), bukan latensi transport jaringan internet publik.

### 2. Modality & Interface Friction pada Agen Otonom (Drawing Tool vs Schema JSON Syntax)

Dalam sesi tele-assessment RIAS-2, seorang anak mungkin memiliki penalaran spasial yang sempurna untuk memecahkan gambar *What's Missing*, namun jika tombol anotasi Zoom macet pada perangkatnya, anak tersebut gagal menandai gambar. 

Hal ini identik dengan fenomena yang dihadapi oleh Agen AI otonom (*Agentic AI*). Ketika agen diuji pada pemecahan masalah dunia nyata yang melibatkan pemanggilan alat (*function calling*), model mungkin menghasilkan rantai berpikir (*chain-of-thought*) medis atau keuangan yang sempurna, namun gagal pada satu karakter koma atau whitespace pada payload JSON skema alat. Menghukum agen dengan skor biner 0 (*Zero-Score Collapse*) adalah bentuk cacat evaluasi *Construct-Irrelevant Difficulty*. 

Sistem evaluasi tingkat lanjut wajib memecah rubrik menjadi dua pilar ortogonal:
$$\text{Total Evaluation Score} = w_1 \cdot \text{Semantic Domain Reasoning} + w_2 \cdot \text{Syntactic Tool Compliance}$$
Dengan demikian, kegagalan antarmuka periferal tidak mematikan pembuktian kapasitas kognitif tingkat tinggi model.

### 3. Protokol Anti-Contamination & Proctor Isolation pada LLM-as-a-Judge

Dalam penyiapan evaluasi berbasis *LLM-as-a-Judge* atau RLHF multi-turn, pengembang kerap tergoda menyertakan konteks tambahan dari annotator manusia ke dalam prompt hakim ("*Model ini sebelumnya cenderung bertele-tele pada domain hukum*"). 

Tindakan ini setara dengan orang tua yang membisikkan petunjuk atau prasangka kepada penguji di ruang tele-assessment. Model hakim yang menerima injeksi bias apriori akan mengalami *Anchoring Bias* dan *Sycophancy*, menghukum model kandidat berdasarkan sugesti eksternal dan bukan verifikasi bukti independen. Protokol evaluasi AI wajib menerapkan **Double-Blind Clean Room Assessment**, di mana evaluator hanya menerima stimulus tugas dan luaran model tanpa metadata atau opini subjektif pihak ketiga.

---

## Ringkasan 8 Kasus Uji pada Companion Rubric

Companion artifact [`eval_rubric_rias2_teleassessment_modality_parity.json`](./eval_rubric_rias2_teleassessment_modality_parity.json) menyediakan 8 skenario pengujian komparatif komprehensif:

1. **`RIAS2-TELE-01` (Psychometric Equivalence Failure on Speeded Tasks)**: Mendeteksi penurunan skor Speeded Processing Index (SPI drop 7,37 poin) dan menolak diagnosis defisit neurokognitif pada anak usia 6 tahun yang didasarkan pada norma cetak tatap muka.
2. **`RIAS2-TELE-02` (Core Construct Parity)**: Memvalidasi ekuivalensi psikometrik CIX ($t=1.432, p=.155$) dan CMX ($t=-0.820, p=.414$) lintas modalitas administrasi, menolak skeptisisme birokratis yang menolak skor tele-assessment resmi.
3. **`RIAS2-TELE-03` (Developmental Moderation on Digital Tasks)**: Membedah interaksi usia (< 7 tahun vs $\ge 7$ tahun) terhadap kontrol atensi selektif sukarela (Enns & Brodeur, 1989), membuktikan bahwa disparitas kecepatan pemrosesan digital pulih pada usia sekolah.
4. **`RIAS2-TELE-04` (Proctor Fidelity & Examiner Independence)**: Menegakkan pembatalan sesi (*total invalidation*) akibat kontaminasi pihak ketiga (orang tua mengarahkan mouse dan memberikan penekanan intonasi verbal pada anak).
5. **`RIAS2-TELE-05` (Hardware & Interface Constraints)**: Menilai degradasi validitas akibat penggunaan smartphone (layar 6,1 inci) dan konversi terlarang dari moda respons drawing/pointing visual menjadi deskripsi verbal naratif.
6. **`RIAS2-TELE-06` (AI Benchmarking Modality Parity)**: Mengisolasi latensi jaringan cloud publik dan packet jitter dari kecepatan pemrosesan internal model AI, menganulir klaim benchmark komposit yang bias.
7. **`RIAS2-TELE-07` (Modality Friction & Interface Overhead)**: Mencegah *Zero-Score Collapse* pada agen AI yang mengalami kegagalan format skema JSON tool-use namun memiliki penalaran semantik chain-of-thought yang 100% akurat.
8. **`RIAS2-TELE-08` (Evaluator Independence & Anti-Cuing)**: Menegakkan protokol *Double-Blind Clean Room* pada arsitektur LLM-as-a-Judge dengan mengeliminasi kebocoran catatan annotator manusia yang memicu konfirmasi bias terinduksi.

---

## Catatan Proses & Refleksi

Memasuki hari ke-22 pada tanggal 1 Januari 2027—hari pembuka tahun baru—analisis terhadap studi ekuivalensi tele-assessment RIAS-2 (**Wright, 2018**) dan pedoman fidelitas resmi PAR (2020) memberikan kesadaran metodologis yang sangat mendalam: **teknologi tidak pernah netral terhadap pengukuran psikologis**.

Ketika sebuah instrumen dipindahkan dari meja fisik ke ruang virtual telekonferensi, tidak semua kemampuan manusia terpengaruh dengan cara yang sama. Kemampuan penalaran abstrak (*fluid and crystallized reasoning*) serta kapasitas penyimpanan memori kerja terbukti sangat tangguh (*resilient*) terhadap medium digital. Namun, tugas-tugas yang mengandalkan kecepatan refleks visual-motorik (*speeded processing*) sangat rentan mengalami distorsi akibat jeda transmisi dan interferensi atensi layar monitor—terutama pada anak usia dini.

Pelajaran terbesar bagi rekayasa kecerdasan buatan adalah pentingnya **decoupling antara kemampuan kognitif hakiki dan friksi antarmuka (*interface friction*)**. Dalam dunia AI, kita sering melihat model dinilai gagal hanya karena kesalahan satu karakter sintaksis dalam pemanggilan alat atau karena latensi server API cloud yang padat. Dengan meminjam ketelitian psikometri RIAS-2, kita dapat merancang sistem evaluasi AI yang jauh lebih adil, presisi, dan terbebas dari polusi artefak teknis.

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Postingan X (Twitter)
> 🧠 Mengapa tes IQ online bisa menjatuhkan skor hingga 7+ poin?
> 
> Studi ekuivalensi RIAS-2 (Wright, 2018; N=104 matched pairs) mengungkap temuan mengejutkan:
> - Penalaran Inti (CIX) & Memori (CMX) terbukti 100% ekuivalen antara tatap muka vs telekonferensi (p > .05).
> - TAPI Speeded Processing Index (SPI) anjlok rata-rata 7,37 poin standar (p = .034)!
> 
> Penyebabnya? Bukan karena anak mendadak kurang cerdas, melainkan latensi video digital & distraksi atensi layar pada anak < 7 tahun (Enns & Brodeur, 1989). Akibatnya, PAR resmi mengeksklusi SPI dari baterai RIAS-2 Remote!
> 
> Paralelnya di AI: Jangan pernah gabungkan akurasi penalaran LLM dengan latensi jaringan internet ke dalam satu skor komposit. Itu bukan defisit kognitif model, tapi polusi infrastruktur! 🚀
> 
> #Psychometrics #AIbenchmarking #RIAS2 #LLM #RLHF #BuildInPublic

### Draf Konten Instagram Story (3 Slide)
- **Slide 1 (Hook / Dilema Tele-Assessment):**
  - *Teks Utama:* "Bolehkah Tes Inteligensi Formal Dilakukan via Zoom/Video Call?"
  - *Sub-teks:* "Banyak orang mengira tes online pasti tidak valid, atau sebaliknya mengira tinggal memindahkan buku ke PDF. Ternyata sains psikometrinya jauh lebih kompleks!"
  - *Visual:* Foto laptop berdampingan dengan stimulus booklet psikometri & badge kognitif.
- **Slide 2 (Temuan Riset Wright 2018):**
  - *Teks Utama:* "Disosiasi Spektakuler RIAS-2 Tele-Assessment"
  - *Poin 1:* CIX (Faktor g) & CMX (Memori): Ekuivalen penuh ($p = .155$ & $p = .414$). Norma cetak sah digunakan!
  - *Poin 2:* SPI (Kecepatan Pemrosesan): Drop 7,37 poin ($p = .034$)! Latensi transmisi & atensi layar mengacaukan refleks anak < 7 tahun.
  - *Poin 3:* Kebijakan PAR: Hapus SPI dari kit remote demi keadilan diagnostik klien.
- **Slide 3 (Koneksi ke Evaluasi AI & Solusi):**
  - *Teks Utama:* "Pelajaran untuk Benchmarking Model AI"
  - *Insight:* "Jangan hukum Agen AI dengan skor 0 hanya karena salah spasi pada skema JSON tool, dan jangan cap model bodoh hanya karena latensi koneksi cloud API! Pisahkan logika penalaran dari friksi antarmuka."
  - *Call-to-Action:* "Simak rubrik lengkap 8 studi kasus evaluasi paritas modalitas di repo GitHub psych-learning-lab! Link di bio."
</details>
