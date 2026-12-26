# Day 17 (06:00) — Sensitivitas Batas Bawah & Efek Lantai (Floor Effect) KBIT-2 Revised: Bahaya False Incompetence pada Populasi Khusus, Kerentanan Subtes Tunggal Matrices, serta Desain Mitigasi Zero-Score Collapse pada Evaluasi LLM

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_floor_effect_screener.json`](./eval_rubric_floor_effect_screener.json)

---

## Inti Konsep

Dalam praktik psikometri klinis dan neuropsikologi, instrumen skrining kognitif singkat (*brief cognitive screener*) seperti **Kaufman Brief Intelligence Test, Second Edition Revised (KBIT-2 Revised; Kaufman & Kaufman, 2022)** memegang peranan vital: memberikan estimasi cepat (±20 menit) kapasitas inteligensi kristal (*crystallized / Gc*) dan fluida (*fluid / Gf*) untuk rentang usia 4 hingga 90 tahun. Instrumen ini kerap menjadi standar emas dalam protokol triase klinis, seperti penyaringan kriteria inklusi IQ $\ge 70$ pada uji klinis stimulasi saraf trigeminal (TNS) untuk anak dengan ADHD dan Gangguan Spektrum Alkohol Fetal (FASD) (*PLOS ONE*, 2025), maupun studi profil kognitif neurokembang (*Scientific Reports*, 2024; Nature).

Namun, efisiensi waktu 20 menit membawa kompromi metodologis mendasar yang sering disalahartikan oleh praktisi non-psikometris: **ketiadaan sensitivitas pengukuran pada batas bawah distribusi (*floor effect*)** dan **kerentanan skala nonverbal yang hanya ditopang oleh satu subtes tunggal (*single-subtest fragility*)**. Mengabaikan dua batasan struktural ini dapat menjerumuskan evaluator ke dalam vonis *false incompetence* (ketidakmampuan semu) pada individu yang diuji.

```mermaid
flowchart TD
    subgraph KeterbatasanScreener["1. Kompromi Struktural Screener Singkat (±20 Menit)"]
        Screener["KBIT-2 Revised (3 Subtes)<br/>Skrining Cepat Gc & Gf"]
        VerbalScale["Skala Verbal (Gc)<br/>2 Subtes: Verbal Knowledge + Riddles<br/>(Reliabilitas r = .91, Saling Melengkapi)"]
        NonverbalScale["Skala Nonverbal (Gf)<br/>1 Subtes Tunggal: Matrices<br/>(Rentang Lantai Terbatas, Rawan Fatigue)"]
        Screener --> VerbalScale
        Screener --> NonverbalScale
    end

    subgraph PatologiPengukuran["2. Dua Anomali Pengukuran di Populasi Khusus"]
        FloorEffect["🔴 Efek Lantai (Floor Effect)<br/>Skor mentah 0-1 langsung dipetakan ke Skor Standar 40.<br/>Kehilangan varians laten (Loss of Variance) & False Incompetence"]
        SingleSubtest["⚠️ Kerentanan Subtes Tunggal (Matrices)<br/>Fluktuasi atensi sesaat (mis. ADHD) langsung meruntuhkan seluruh skor Nonverbal.<br/>Memicu Spurious Gc-Gf Discrepancy"]
        NonverbalScale --> FloorEffect
        NonverbalScale --> SingleSubtest
    end

    subgraph SolusiPsikometri["3. Protokol Triase & Eskalasi Bertingkat"]
        Protocol{"Evaluasi Profil Kognitif"}
        FloorEffect --> Protocol
        SingleSubtest --> Protocol
        Protocol -- "Skor Standar ≤ 45 / Curiga Floor Effect" --> Escalation["🟢 Eskalasi ke Baterai Penuh Berlantai Dalam<br/>KABC-II NU / WISC-V + Evaluasi Perilaku Adaptif (Vineland-3)<br/>Analisis Skor Pertumbuhan (Growth Scale Value)"]
        Protocol -- "Diskrepansi Gc-Gf Ekstrem (> 25 Poin)" --> Audit["🟡 Audit Faktor Perancu Non-Intelektual<br/>Cek atensi, stimulus visual, & kelelahan sebelum menyimpulkan defisit neurologis"]
    end
```

---

### 1. Paradoks Skrining Kognitif Singkat: Triase Efisien vs Kehilangan Dimensi Pengukuran

Berdasarkan kerangka teori **Cattell–Horn–Carroll (CHC)**, kapasitas inteligensi manusia tersusun atas struktur hierarkis dengan beragam domain kemampuan luas (*broad abilities*). Sebagaimana ditegaskan dalam *Sintesis Riset KBIT-2 Revised* (2022) dan ulasan independen *Buros Mental Measurements Yearbook*:

| Karakteristik | KBIT-2 Revised (Screener Singkat) | Baterai Diagnostik Komprehensif (KABC-II NU / WISC-V) |
| :--- | :--- | :--- |
| **Durasi Administrasi** | ± 15–20 menit | ± 60–90 menit |
| **Domain CHC Diukur** | Terbatas pada **2 domain**: *Gc* (Kristal) & *Gf* (Fluida) | **5–7 domain**: *Gc*, *Gf*, *Gsm/Gwm* (Memori Kerja), *Gs* (Kecepatan Pemrosesan), *Gv* (Visual), *Ga* (Auditori) |
| **Struktur Subtes Verbal** | 2 subtes (*Verbal Knowledge* & *Riddles*) | 3–4 subtes verbal (*Vocabulary*, *Information*, *Similarities*, *Comprehension*) |
| **Struktur Subtes Nonverbal** | **Hanya 1 subtes (*Matrices*)** | 3–5 subtes nonverbal (*Block Design*, *Matrix Reasoning*, *Visual Puzzles*, *Figure Weights*) |
| **Sensitivitas Batas Bawah** | Terbatas (lantai standar berkisar pada Skor Standar 40) | Memiliki rentang lantai diperluas (*extended floor* hingga skor mentah diferensial sangat rendah) |
| **Fungsi Utama** | Triase awal, penyaringan inklusi riset, pemeriksaan berkala | Diagnosis disabilitas intelektual, penempatan khusus (IEP), perencanaan intervensi klinis |

> **Prinsip Metodologis Kunci:**  
> KBIT-2 Revised dirancang sebagai instrumen triase (*screening tool*), **bukan** instrumen penetapan diagnostik (*diagnostic battery*). Menggunakan skor KBIT-2 Revised sebagai dasar tunggal untuk melabeli seseorang mengalami disabilitas intelektual merupakan pelanggaran berat terhadap standar etika psikometri (AERA/APA/NCME Standards; Buros Center for Testing).

---

### 2. Anatomi Efek Lantai (*Floor Effect*): Keterbatasan Rentang Bawah & *False Incompetence*

Salah satu temuan metodologis paling krusial dalam literatur asesmen kognitif populasi khusus dipublikasikan oleh **Esbensen, Schworer, & Fidler (2022)** serta dikonfirmasi dalam studi komparasi profil neurokembang oleh **Hocking et al. (2024, *Scientific Reports*)**:

#### A. Data Empiris: Fenomena Lantai 37% pada Sindrom Down
Pada studi evaluasi hasil klinis individu dengan disabilitas intelektual dan Sindrom Down (*Down Syndrome / DS*), ditemukan bahwa pada instrumen KBIT-2:
- Sebanyak **37% partisipan anak dan remaja** mencapai skor terendah mutlak (*floor standard score* = 40) pada skala standar.
- Ketika seorang anak memperoleh skor mentah (*raw score*) bernilai 0 atau 1 pada subtes *Matrices*, sistem konversi norma memetakan skor tersebut ke angka batas bawah standar terendah ($SS = 40$).

#### B. Dampak Fatal Efek Lantai terhadap Integritas Statistik
1. **Kehilangan Varians Laten (*Loss of Latent Variance*):**  
   Anak dengan kapasitas penalaran laten $\theta = -3.5$ dan anak dengan kapasitas $\theta = -5.0$ sama-sama menerima skor standar 40. Rentang perbedaan kemampuan kognitif yang sebenarnya ada menjadi rata (*compressed/censored*).
2. **Bahaya *False Incompetence*:**  
   Ketika seorang peserta memperoleh skor standar 40, praktisi awam sering menarik kesimpulan keliru bahwa subjek "tidak memiliki kemampuan penalaran sama sekali". Padahal, ketiadaan skor mentah pada item formal tes formal tidak membuktikan ketiadaan inteligensi dasar; item pembuka tes mungkin masih berada di luar ambang pemahaman instruksional subjek (*item difficulty too high*).
3. **Ketidakmampuan Mengukur Efektivitas Intervensi:**  
   Jika sebuah uji klinis (misal terapi wicara atau farmakoterapi) berhasil meningkatkan pemahaman visual anak dari mengenali bentuk dasar (skor mentah 0) menjadi mampu mencocokkan bentuk sederhana (skor mentah 2), skor standarnya mungkin tetap terkunci di angka 40 karena belum menembus ambang norma populasi normal. Intervensi yang sebenarnya bermanfaat akan dicap "gagal" akibat ketulian instrumen di batas bawah (*instrumental blindness at the floor*).

```
Dampak Efek Lantai pada Pemetaan Distribusi Skor:
Distribusi Sejati (Kemampuan Laten θ):
... [-4.0] ---- [-3.5] ---- [-3.0] ---- [-2.5] ---- [-2.0] ...
      │           │           │           │
      ▼           ▼           ▼           ▼
Distribusi Skor Standar KBIT-2 Teramati:
    [40]        [40]        [40]        [45] ...
     └─────────────┬─────────────┘
          ZONA EFEK LANTAI
   (Seluruh varians lenyap menjadi 40)
```

---

### 3. Kerentanan Subtes Tunggal (*Single-Subtest Fragility*): Anomali Skala Nonverbal

Perbedaan arsitektur paling mencolok antara Skala Verbal dan Skala Nonverbal pada KBIT-2 Revised terletak pada jumlah subtes penyusunnya:

#### A. Skala Verbal: Perlindungan Komposit Ganda
Skala Verbal dibangun dari gabungan dua subtes: *Verbal Knowledge* (kosakata reseptif berbasis gambar) dan *Riddles* (pemahaman verbal dan penalaran deduktif). Keduanya memiliki korelasi paralel yang kuat ($r = 0.75$) dan reliabilitas komposit tinggi ($r_{xx} \approx 0.91$). Jika seorang anak terdistraksi sesaat pada *Riddles*, skor *Verbal Knowledge* masih dapat menstabilkan estimasi *Gc*.

#### B. Skala Nonverbal: Kerapuhan Subtes Tunggal (*Single Point of Failure*)
Skala Nonverbal KBIT-2 Revised **HANYA diukur oleh 1 subtes tunggal, yaitu *Matrices***. 
Kondisi ini menimbulkan kerentanan psikometrik yang sangat serius:

1. **Sensitivitas Ekstrem terhadap Faktor Non-Kognitif:**  
   Sebagaimana disorot dalam protokol penelitian ADHD (*PLOS ONE*, 2025), anak-anak dengan defisit atensi sering mengalami kegagalan regulasi fokus sesaat (*momentary lapses of sustained attention*). Pada subtes *Matrices* yang menuntut analisis pola visual multi-elemen tanpa jeda, hilangnya atensi selama 2 menit dapat menyebabkan subjek menjawab sembarangan (*random guessing*) pada 4 item berturut-turut, memicu aturan penghentian tes (*discontinue rule* / 4 salah berturut-turut).
2. **Kelelahan Visual & Masalah Tampilan Layar (*Telepractice Artifacts*):**  
   Pada administrasi jarak jauh (*telepractice*), Pearson (2022) mensyaratkan layar minimal 15 inci dengan stimulus minimal 9.7 inci. Jika stimulus matriks ditampilkan pada layar kecil atau beresolusi rendah, detail matriks visual menjadi kabur. Peserta gagal bukan karena defisit penalaran fluida, melainkan karena distorsi stimulus visual (*construct-irrelevant difficulty*).
3. **Munculnya Diskrepansi Semu (*Spurious Gc-Gf Split*):**  
   Ketika skor Verbal berada di angka normal (misal $SS = 110$), namun skor Nonverbal anjlok ke $SS = 75$ murni akibat distraksi pada satu subtes *Matrices*, evaluator yang ceroboh akan mendiagnosis "diskrepansi kognitif parah" atau "defisit hemisfer kanan". Padahal, fenomena ini adalah artefak metode yang timbul karena tidak adanya subtes nonverbal kedua untuk memvalidasi performa.

---

### 4. Standar Penegakan Batasan Diagnostik (Buros MMY & DSM-5-TR)

Untuk mencegah malpraktik diagnostik, psikometrik modern menetapkan protokol triase yang ketat:

```
                  ┌─────────────────────────────────────┐
                  │    Administrasi KBIT-2 Revised      │
                  │   (Skrining Cepat 20 Menit)         │
                  └──────────────────┬──────────────────┘
                                     │
                                     ▼
                ┌─────────────────────────────────────────┐
                │          Apakah Ditemukan Anomali?      │
                │ • Skor Standar IQ Composite ≤ 70?       │
                │ • Diskrepansi Verbal vs Nonverbal ≥ 20? │
                │ • Skor Mentah Matrices ≤ 2 (Floor)?     │
                └────────────────────┬────────────────────┘
                                     │
                    ┌────────────────┴────────────────┐
                 TIDAK                                YA
                    │                                 │
                    ▼                                 ▼
      ┌───────────────────────────┐     ┌───────────────────────────┐
      │  Valid untuk Skrining     │     │  DILARANG MENEGAKKAN      │
      │  Inklusi Riset / Triase   │     │  DIAGNOSIS DEFINITIF!     │
      │  Kapasitas Kognitif Umum  │     └─────────────┬─────────────┘
      └───────────────────────────┘                   │
                                                      ▼
                                        ┌───────────────────────────┐
                                        │  ESKALASI KE BATERAI      │
                                        │  DIAGNOSTIK LENGKAP:      │
                                        │ 1. KABC-II NU / WISC-V    │
                                        │ 2. Uji Perilaku Adaptif   │
                                        │    (Vineland-3 / ABAS-3)  │
                                        │ 3. Analisis Kualitatif    │
                                        │    Atensi & Kelelahan     │
                                        └───────────────────────────┘
```

1. **Kriteria Eksklusi Riset vs Penegakan Diagnosis:**  
   Dalam protokol *PLOS ONE* (2025), KBIT-2 digunakan untuk **mengeksklusi** subjek dengan $IQ < 70$ agar sampel penelitian intervensi TNS bersifat homogen. Ini adalah penggunaan yang sah (*legitimate inclusion screening*). Namun, jika seorang subjek gagal memenuhi kriteria tersebut, peneliti dilarang menulis dalam rekam medis bahwa subjek menderita "Disabilitas Intelektual" tanpa pemeriksaan komprehensif lanjutan.
2. **Kewajiban Pengukuran Perilaku Adaptif:**  
   Sesuai kriteria DSM-5-TR, diagnosis disabilitas intelektual mewajibkan pembuktian adanya defisit signifikan pada fungsi intelektual **DAN** fungsi adaptif (*conceptual, social, and practical domains*). Skor IQ yang rendah pada screener 20 menit sama sekali tidak memuat informasi mengenai kemandirian fungsional subjek di kehidupan nyata.

---

## Koneksi ke AI & RLHF

Dilema psikometri antara *Brief Screener* dan *Diagnostic Battery*, fenomena *Floor Effect*, serta kerapuhan *Single-Subtest Evaluation* menjadi cerminan sempurna bagi krisis metodologis dalam evaluasi Model Bahasa Besar (LLM) dan agen AI otonom (*Agentic AI*).

```
┌───────────────────────────────────────────┬───────────────────────────────────────────┐
│     Psikometri Manusia (KBIT-2 Revised)   │        Evaluasi Model AI & RLHF           │
├───────────────────────────────────────────┼───────────────────────────────────────────┤
│ Screener Singkat (20 Menit, Gc & Gf)      │ Benchmark Cepat (MMLU, HumanEval 0-shot) │
│ Baterai Diagnostik Lengkap (KABC-II NU)   │ Comprehensive Multi-Tier Agentic Battery  │
│ Efek Lantai (Floor Effect / Score = 40)   │ Zero-Score Collapse pada Hard Benchmarks  │
│ False Incompetence (Anak Dicap Defisit)   │ False Incapability (Model Dicap Gagal)    │
│ Kerapuhan Subtes Tunggal (Matrices)       │ Kerapuhan Single-Regex / Strict Parser    │
│ Spurious Split (Artefak Atensi/Layar)     │ Prompt Formatting Artifacts & Failures    │
│ Triage Gating & Eskalasi Bertingkat       │ Multi-Tiered Evaluation Suite di CI/CD    │
└───────────────────────────────────────────┴───────────────────────────────────────────┘
```

### 1. Fenomena *Zero-Score Collapse* pada Benchmark Penalaran AI (The AI Floor Effect)

Ketika benchmark penalaran tingkat lanjut seperti **SWE-bench Verified**, **GPQA Diamond**, **ARC-AGI**, atau **LiveCodeBench Hard** diujikan pada model skala kecil/menengah (mis. 7B hingga 14B parameter) atau agen yang belum dioptimasi, penguji sering mendapati fenomena **Zero-Score Collapse**:
- Model mencatat akurasi **0% atau < 3%** (setara *random baseline*).
- Evaluator yang hanya melihat metrik akhir (*pass@1 binary*) menyimpulkan bahwa model "sama sekali tidak memiliki kapasitas penalaran logis atau pemrograman".
- **Kenyataan Tersembunyi (*Latent Capability*):** Melalui dekomposisi psikometrik, model tersebut mungkin berhasil merancang arsitektur algoritma yang benar, mengidentifikasi akar *bug* secara tepat, dan menyusun 90% kode yang valid, namun gagal murni karena kesalahan minor pada format impor library atau penamaan fungsi yang diuji oleh unit test kaku.
- Persis seperti efek lantai KBIT-2 pada anak dengan Sindrom Down, evaluasi *binary all-or-nothing* memusnahkan seluruh varians laten model dan menciptakan ilusi *false incompetence*.

### 2. Kerapuhan *Single-Regex Parsing* (Analogi Subtes Tunggal Matrices)

Banyak *eval harness* otomatis mengevaluasi penalaran kompleks hanya melalui satu saluran ekstraksi kaku (misalnya *regex matcher* yang mencari format `{"answer": <angka>}` atau `\boxed{...}`).
- Jika model menghasilkan penalaran deduktif yang brilian sepanjang 500 token, tetapi mengakhiri jawabannya dengan kalimat natural: *"Oleh karena itu, nilai akhirnya adalah 42"*, parser regex gagal mengekstrak angka tersebut dan menandai respons dengan nilai **0**.
- Inilah manifestasi langsung dari kerapuhan subtes tunggal *Matrices*: satu gangguan kecil pada saluran format output menghancurkan estimasi seluruh kapasitas penalaran model.

### 3. Jebakan *Sparse Reward* pada RLHF/DPO: *Gradient Starvation*

Dalam pelatihan *Reinforcement Learning from Human/AI Feedback* (RLHF, PPO, DPO), penggunaan fungsi *reward* biner yang mengalami *floor effect* berakibat fatal:
- Ketika 98% respons model bernilai 0, sinyal gradien menjadi sangat langka (*gradient starvation*). Algoritma optimasi kebijakan tidak dapat membedakan mana respons yang "hampir benar dan bernalar logis" dengan respons yang "berisi halusinasi acak".
- **Solusi Berbasis Psikometri:** Mengadopsi **Process Reward Models (PRM)** dan rubrik *partial credit* bergradasi (memeriksa premis, dekomposisi langkah, validitas inferensi, hingga sintaks akhir) persis seperti sistem penilaian berbobot pada baterai diagnostik komprehensif.

### 4. Arsitektur Evaluasi AI Multi-Tiered Berbasis Protokol Psikometri

Mengadopsi hierarki KBIT-2 $\rightarrow$ KABC-II NU, arsitektur evaluasi model AI modern wajib menerapkan gerbang triase adaptif:

```mermaid
flowchart TD
    Prompt["Kueri / Masalah Uji"] --> Tier1["Tier 1: Fast Screener Evaluation<br/>(Lightweight Probe, 10-20 Soal Representatif)"]
    
    Tier1 --> CheckTier1{"Evaluasi Akurasi Screener"}
    
    CheckTier1 -- "Akurasi 30% - 70% (Zona Terkalibrasi)" --> NormalVerdict["🟢 Estimasi Kapasitas Valid<br/>Model berada dalam rentang diskriminasi instrumen"]
    
    CheckTier1 -- "Akurasi < 10% (Zona Efek Lantai / Zero Collapse)" --> Tier2Floor["🔴 Bahaya Efek Lantai Terdeteksi!<br/>Eskalasi ke Probing Parsial & Dekomposisi Langkah (PRM)<br/>Pisahkan Kegagalan Logika vs Kegagalan Format"]
    
    CheckTier1 -- "Akurasi > 95% (Zona Efek Atap / Ceiling Saturation)" --> Tier2Ceiling["🔵 Bahaya Efek Atap Terdeteksi!<br/>Eskalasi ke Item Hard Out-of-Distribution (OOD)<br/>Uji Batas Penalaran Ekstrem"]
    
    Tier2Floor --> RobustVerdict["Integrasikan Skor Akhir Multi-Dimensi"]
    Tier2Ceiling --> RobustVerdict
```

---

## Catatan Proses & Refleksi

Mengkaji literatur empiris KBIT-2 Revised dari studi klinis ADHD (*PLOS ONE*, 2025) hingga riset neurokembang pada Sindrom Down (*Scientific Reports*, 2024; Esbensen et al., 2022) memberikan pelajaran mendalam tentang kerendahan hati dalam pengukuran (*humility in measurement*).

Sangat mudah bagi kita untuk terpikat oleh janji efisiensi: instrumen yang hanya butuh waktu 15–20 menit untuk memetakan kecerdasan manusia. Namun, kepraktisan selalu menuntut harga metodologis. Ketika kita mengukur individu di batas bawah kemampuan, ketiadaan butir soal yang cukup mudah membuat instrumen menjadi "buta". Menghukum seseorang dengan label tidak mampu hanya karena alat ukur kita terlalu kasar untuk menangkap kemampuannya adalah kegagalan fatal seorang evaluator.

Pelajaran ini sangat relevan ketika saya membangun sistem evaluasi untuk kecerdasan buatan. Kita sering membuat benchmark coding atau penalaran matematika yang sangat sulit, lalu dengan pongah menyimpulkan model berukuran 7B atau 8B "bodoh" ketika mereka mencatat skor 0%. Padahal, jika kita memeriksa proses penalarannya langkah demi langkah, model tersebut sering kali memahami masalah dengan sangat baik, namun tersandung pada dinding format penilaian biner yang kita bangun sendiri.

Psikometri mengajarkan kita bahwa ketika hasil tes bernilai nol, kita harus terlebih dahulu mengaudit alat ukur kita sebelum memvonis subjek yang kita uji.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Postingan X (Twitter)
> "Skor tes IQ 40 bukan berarti anak tidak punya kecerdasan sama sekali. 🧠⚠️
> 
> Riset pada tes KBIT-2 (Esbensen et al., 2022; Hocking et al., 2024) mengungkap fakta mengejutkan: 37% anak dengan Down syndrome membentur 'Floor Effect'—skor mentah 0 langsung dicap skor standar 40. Semua varians kemampuan asli musnah!
> 
> Ditambah lagi, skala Nonverbal KBIT-2 cuma punya 1 subtes (Matrices). Atensi teralihkan 2 menit saja di anak ADHD (PLOS ONE, 2025), skor nonverbal langsung anjlok bebas.
> 
> Di dunia AI, ini persis fenomena 'Zero-Score Collapse' pada benchmark LLM: model dapat nilai 0% bukan karena gagal mikir, tapi karena parser regex yang terlalu kaku!
> 
> Day 17 Lab: Membedah efek lantai, kerentanan subtes tunggal, dan rubrik mitigasi zero collapse pada AI eval. 🧵👇 #Psychometrics #AIEval #RLHF #KBIT2"

### Draf Slide Instagram Story (3 Slide)
- **Slide 1 (Hook - Pertanyaan Paradoks):**
  - *Teks:* "Dapat Skor IQ Terendah (40)... Beneran Nggak Bisa Apa-apa? 🤯"
  - *Subteks:* "Membongkar fenomena 'Floor Effect' pada tes inteligensi singkat KBIT-2 Revised. Kenapa alat ukur cepat sering bikin vonis palsu?"
- **Slide 2 (Inti Penjelasan - Efek Lantai & Subtes Tunggal):**
  - *Teks:* "Ketika Alat Ukur Menjadi 'Buta' di Bawah 📉"
  - *Subteks:* "Riset menunjukkan 37% anak populasi khusus mentok di skor lantai. Skala nonverbalnya cuma punya 1 subtes (Matrices)—anak ADHD hilang fokus 2 menit, skor langsung hancur. Bukan otaknya yang defisit, tapi tesnya yang kehilangan sensitivitas!"
- **Slide 3 (Koneksi AI & Refleksi):**
  - *Teks:* "Jangan Hukum AI dengan Ujian yang Salah! 🤖❌"
  - *Subteks:* "Di evaluasi LLM, banyak benchmark bikin model 7B dapat skor 0% cuma gara-gara salah format kurung kurawal. Day 17 pagi ini saya merilis rubrik evaluasi 8 kasus untuk mendeteksi False Incompetence pada manusia & AI. Cek repo di bio!"
</details>
