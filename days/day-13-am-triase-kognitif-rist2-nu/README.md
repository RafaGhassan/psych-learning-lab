# Day 13 (06:00) — Triase Kognitif Cepat RIST-2 NU: Skrining 2-Subtes, Ambang Batas Rujukan Klinis, dan Arsitektur Two-Tier Gating pada Sistem Evaluasi LLM

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_rist2_cognitive_triage.json`](./eval_rubric_rist2_cognitive_triage.json)

---

## Inti Konsep

Dalam praktik klinis, neuropsikologi, dan penapisan skala besar di institusi pendidikan maupun industri, seorang praktisi kerap dihadapkan pada dilema sumber daya: **tidak semua individu dapat langsung diuji menggunakan baterai diagnostik komprehensif berdurasi 60–90 menit yang mahal dan menuntut keahlian psikolog berlisensi Level C.**

Untuk menjawab kebutuhan penapisan cepat yang efisien namun tetap berpijak pada fondasi psikometri yang kokoh, **Cecil R. Reynolds, PhD** dan **Randy W. Kamphaus, PhD** merancang instrumen pendamping resmi: ***Reynolds Intellectual Screening Test, Second Edition – Normative Update* (RIST-2 NU)** yang dirilis bersamaan dengan standardisasi pembaruan norma Sensus AS 2023 ($N = 2.793$) oleh Psychological Assessment Resources (PAR, Inc., 2026).

```mermaid
flowchart TD
    subgraph Populasi["Populasi Peserta / Kasus Masuk"]
        Input["Peserta Asesmen / Skrining Massal"]
    end

    subgraph RIST["Gerbang Skrining Cepat: RIST-2 NU (10–15 Menit · Level B)"]
        GWH["Guess What (GWH)<br/>Penalaran Verbal & Kosa Kata (Gc)"]
        OIO["Odd-Item Out (OIO)<br/>Penalaran Visual-Spasial & Pola (Gf)"]
        R_Index["RIST-2 Index (M = 100, SD = 15)<br/>Reliabilitas r_xx ≈ 0.89 · SEM ≈ 4.97"]
        GWH --> R_Index
        OIO --> R_Index
    end

    subgraph Keputusan["Protokol Triase Klinis 4-Zona"]
        R_Index --> DecisionNode{"Evaluasi Skor & CI 95%"}
        DecisionNode -- "Skor ≤ 75 (High Risk)" --> Referral["🚨 Rujukan Wajib ke Baterai Penuh<br/>(RIAS-2 NU / Neuropsikologi Lengkap)"]
        DecisionNode -- "76 ≤ Skor ≤ 89 (Borderline)" --> Conditional["⚠️ Rujukan Bersyarat / Pantau<br/>Eskalasi jika ada split subtes > 15 poin"]
        DecisionNode -- "90 ≤ Skor ≤ 119 (Normal)" --> Clearance["✅ Clearance / Tidak Perlu Rujukan"]
        DecisionNode -- "Skor ≥ 120 (Gifted Screening)" --> Gifted["🌟 Rujukan Program Keberbakatan"]
    end

    Input --> RIST
```

---

### 1. Struktur 2-Subtes & Distingsi Level Kualifikasi (Level B vs Level C)

RIST-2 NU dibentuk secara elegan dengan mengekstraksi tepat 2 subtes representatif dari komposit inteligensi inti (*Composite Intelligence Index / CIX*) RIAS-2 NU:
1. **Guess What (GWH)**: Mengukur penalaran verbal, pembentukan konsep bahasa, dan kosa kata kristalisasi ($G_c$). Peserta diminta menebak objek atau konsep abstrak dari 2 hingga 4 petunjuk verbal yang dibacakan pemeriksa.
2. **Odd-Item Out (OIO)**: Mengukur penalaran nonverbal, pengenalan pola, dan induksi kategori fluida ($G_f$). Peserta diminta memilih satu gambar yang tidak sesuai atau menyimpang dari susunan 5 hingga 7 gambar stimulus.

| Dimensi Parameter | RIST-2 NU (Skrining Cepat) | RIAS-2 NU CIX (Inteligensi Inti) | RIAS-2 NU Baterai Penuh (Full Battery) |
| :--- | :--- | :--- | :--- |
| **Jumlah Subtes** | **2 subtes** (GWH & OIO) | **4 subtes** (GWH, VRZ, OIO, WHM) | **8 subtes** (4 Nalar + 2 Memori + 2 Kecepatan) |
| **Waktu Administrasi** | **10–15 menit** | 20–25 menit | 50–60 menit |
| **Level Kualifikasi** | **Level B** (Konselor, HR, Peneliti, Psikometris) | **Level C** (Psikolog Berlisensi / Sp.Psi) | **Level C** (Psikolog Berlisensi / Neuropsikolog) |
| **Reliabilitas Skor ($r_{xx}$)** | **0.88 – 0.91** | **0.95** | **0.96+** |
| **Standard Error ($SEM$)** | **≈ 4.97 poin** | ≈ 3.35 poin | ≈ 3.00 poin |
| **Margin of Error ($CI_{95\%}$)** | **± 9.7 poin (lebar)** | ± 6.6 poin (sedang) | ± 5.9 poin (sangat presisi) |
| **Tujuan Metodologis** | **Triase & Penapisan Awal** | Estimasi Faktor $g$ Murni | Profil Neurokognitif Menyeluruh |

> **Prinsip Etika Standar APA/PAR:** RIST-2 NU memiliki kualifikasi **Level B**, yang berarti instrumen ini dapat diadministrasikan dan diskor oleh praktisi terlatih non-psikolog. Namun, manual tes menegaskan batasan etika mutlak: **hasil RIST-2 NU HANYA boleh digunakan untuk keputusan rujukan (*referral decisions*), dan TIDAK BOLEH digunakan sebagai dasar tunggal untuk vonis diagnostik permanen** (seperti pelabelan disabilitas intelektual atau diskualifikasi seleksi berdampak hukum tinggi).

---

### 2. Anatomi Statistik Skala Pendek: Pelebaran SEM & Interval Kepercayaan

Mengurangi separuh panjang tes membawa konsekuensi matematis langsung sesuai hukum psikometri klasik (*Spearman-Brown Prophecy Formula*): pemangkasan item meningkatkan proporsi varians galat acak (*error variance*).

$$\sigma_e = SEM = SD \times \sqrt{1 - r_{xx}}$$

Pada RIST-2 NU:
- Dengan $SD = 15$ dan $r_{xx} \approx 0.89$, kita memperoleh $SEM \approx 4.97$ poin.
- Rentang **Margin of Error pada tingkat kepercayaan 95%** ($z = 1.96$) menjadi:
  $$\text{ME}_{95\%} = 1.96 \times 4.97 \approx 9.74 \text{ poin (dibulatkan } \pm 10 \text{ poin)}$$

```
Contoh Kasus Skor Teramati: RIST-2 Index = 84
Skor Kategori Mentah: Below Average (Threshold < 85)

Rentang Interval Kepercayaan:
[---- 74 -------------------- 84 -------------------- 94 ----]
  (Extremely Low)         (Observed)            (Average)
```

**Implikasi Metodologis:**
Seorang praktisi yang menggunakan *hard cut-off* kaku (misalnya memvonis seorang peserta 'pasti di bawah rata-rata' hanya karena skor teramatinya 84) melakukan kesesatan metodologis (*arbitrary cutoff fallacy*). Dengan interval kepercayaan 95% yang membentang dari 74 hingga 94, terdapat probabilitas signifikan bahwa kapasitas intelektual sejati peserta berada di kategori Rata-Rata (Average, 90–109). Skrining skala pendek mewajibkan perlakuan skor batas ambang sebagai **zona abu-abu/rujukan konfirmasi**, bukan pintu vonis deterministik.

---

### 3. Blind Spot Struktural: Bahaya *False Negative Triage* pada Kasus Memori & Kecepatan

Kelemahan paling kritis dari instrumen penapisan 2-subtes adalah apa yang sengaja tidak diukurnya (*construct underrepresentation*):
1. **Ketiadaan Komposit Memori (CMX):** RIST-2 NU tidak mengukur memori kerja aktif verbal (*Verbal Memory*) maupun nonverbal (*Nonverbal Memory*).
2. **Ketiadaan Komposit Kecepatan Pemrosesan (SPI):** RIST-2 NU tidak mengukur kecepatan motorik-perseptual (*Speeded Naming Task* dan *Speeded Picture Search*).

```mermaid
flowchart LR
    subgraph PasienTrauma["Profil Pasien Mild TBI / ADHD Dewasa"]
        Hold["Pengetahuan Verbal Utuh (GWH T = 65)"]
        Spatial["Pola Logika Dasar Utuh (OIO T = 52)"]
        Memory["Memori Kerja Rusak Parah (CMX Index = 72)"]
        Speed["Kecepatan Mental Lambat (SPI Index = 70)"]
    end

    subgraph Skrining["Hasil RIST-2 NU (10 Menit)"]
        Hold --> RIST_Score["RIST-2 Index = 112 (High Average)"]
        Spatial --> RIST_Score
        Vonis["⚠️ ILUSI KLINIS: 'Fungsi Kognitif Normal'<br/>(False Negative Triage Fatal)"]
        RIST_Score --> Vonis
    end

    subgraph Kenyataan["Dampak Dunia Nyata"]
        Memory -.-> Collapse["Keruntuhan Kinerja Nyata:<br/>Lupa instruksi kerja, amnesia kerja harian"]
        Speed -.-> Collapse
    end
```

Pada orang dewasa berpendidikan tinggi yang mengalami gegar otak ringan (*mild traumatic brain injury*), depresi mayor, atau ADHD berat, kemampuan verbal (*crystallized*) merupakan ranah yang paling resisten terhadap gangguan (*hold test*). Pasien dapat mencetak skor RIST-2 Index = 112 (tampak prima), padahal fungsi adaptifnya di tempat kerja runtuh total karena ketidakmampuannya mempertahankan informasi dalam *working memory scratchpad*.

---

## Koneksi ke AI & RLHF

Pelajaran dari RIST-2 NU dan RIAS-2 NU membuka cakrawala baru dalam merancang arsitektur evaluasi sistem AI berskala industri (MLOps LLM Evaluation).

```mermaid
flowchart TD
    Prompt["Input Query + AI Response Batch<br/>(1.000.000 Request/Hari)"] --> Tier1["Tier-1 Fast Screener (SLM 8B / Gemini Flash)<br/>Evaluasi 2-Dimensi: Surface Relevancy & Format Anomaly<br/>⏱️ 120 ms · 💰 $0.0002/query"]
    
    Tier1 --> Gating{"3-Zone Gating Policy Engine"}

    Gating -- "Skor ≥ 85 & CI Sempit" --> Pass["✅ Auto-Pass (Zone 1: Clearance)<br/>Lolos ke Pengguna / Production Accepted<br/>(Menghemat 65-70% Beban Evaluasi)"]
    
    Gating -- "Skor ≤ 35 & CI Sempit" --> Reject["❌ Auto-Reject (Zone 2: Blatant Violation)<br/>Blokir Konten / Direct to Safety Retraining"]
    
    Gating -- "35 < Skor < 85 ATAU Discrepancy Split > 20" --> Tier2["🚨 Eskalasi ke Tier-2 Heavy Judge (Zone 3: Gray Zone)<br/>Frontier Model (o1 / Sonnet) + Multi-Agent Consensus<br/>⏱️ 3.500 ms · 💰 $0.030/query"]

    Tier2 --> AuditCheck{"Audit Ketidakpastian Ekstrem?"}
    AuditCheck -- "Ya" --> HumanExpert["👥 Human-in-the-Loop Expert Panel"]
    AuditCheck -- "Tidak" --> FinalScore["🏁 Calibrated Benchmark Score"]
```

### 1. Arsitektur Two-Tier Rapid Gating (Fast SLM Screener vs Deep Reasoning Judge)

Dalam pipeline MLOps produksi yang memproses ratusan ribu hingga jutaan respons model per hari:
- Menjalankan model penalaran terkuat (seperti o1, Claude 3.5 Sonnet, atau Gemini 1.5 Pro) untuk setiap respons membutuhkan anggaran puluhan ribu dolar per hari dan latensi multi-detik yang melumpuhkan sistem (*monolithic heavy judge is cost-prohibitive*).
- Menjalankan model kecil saja (SLM 8B / Flash) menghasilkan tingkat kesalahan yang tidak dapat ditoleransi pada kueri penalaran rumit (*monolithic light judge suffers from catastrophic false approvals*).
- **Solusi Terinspirasi RIST-2:** Mengimplementasikan **Two-Tier Gating Pipeline**:
  - **Tier-1 Screener (Analog RIST-2 NU):** Model ringan mengevaluasi 2 dimensi cepat: (a) *Surface Instruction Adherence* (kepatuhan prompt, analog GWH), dan (b) *Structural Coherence / Anomaly Detection* (keteraturan logika dasar, analog OIO).
  - **Tier-2 Diagnostic Panel (Analog RIAS-2 NU Full Battery):** Hanya menangani kasus-kasus yang jatuh di zona abu-abu atau memperlihatkan diskrepansi internal.

### 2. Kebijakan Triase 3-Zona Berbasis Confidence Bounds

Alih-alih menggunakan angka pemotongan tunggal yang kaku, Tier-1 menerapkan formulasi interval kepercayaan:
1. **Zona 1 (Auto-Pass / Low Risk):** Skor $Q \ge 85$ dan batas bawah interval $Q - 1.96\sigma \ge 75$. Respons langsung diloloskan.
2. **Zona 2 (Auto-Reject / High Risk):** Skor $Q \le 35$ dan batas atas interval $Q + 1.96\sigma \le 45$. Respons langsung ditolak.
3. **Zona 3 (Gray Zone Escalation / Referral):** Skor $35 < Q < 85$ **ATAU** ketidakpastian model lebar ($2 \times 1.96\sigma > 20$) **ATAU** terjadi *Subtest Discrepancy Split* (misalnya skor relevansi 92 namun skor logika anjlok ke 60). Kasus ini otomatis dialihkan ke Tier-2 Heavy Judge.

### 3. Membongkar Dua Jebakan Bias Screener (*The Screener Traps*)

| Jebakan Evaluator | Analogi Psikometri RIST-2 | Manifestasi pada Evaluasi LLM | Strategi Penanggulangan (*Mitigation*) |
| :--- | :--- | :--- | :--- |
| **Surface Fluency Bias** (*The Guess What Trap*) | Kosa kata kaya (GWH tinggi) menutupi disfungsi memori atau cacat nalar | Model menulis respons puitis, percaya diri, dan penuh jargon ilmiah, tetapi membalikkan kausalitas fakta ilmiah (halusinasi halus) | **Injeksi Probing Kausalitas Faktual:** Tier-1 dilengkapi pemeriksa entitas kausal (*causal fact-checking dictionary*) sebelum memberikan status Auto-Pass. |
| **Novel Reasoning Penalty** (*The Odd-Item Out Trap*) | Pola pemecahan masalah non-lazim dianggap salah oleh penguji kaku | Model memecahkan logika matematika dengan metode elegan alternatif (misal analogi KPK bilangan bulat alih-alih pecahan), namun ditolak evaluator template | **Dissent Routing Protocol:** Verifikasi invarian nilai akhir terlebih dahulu; jika nilai akhir benar namun kesamaan leksikal jalur rendah, eskalasi ke Tier-2, jangan ditolak di Tier-1. |
| **Working Memory Blind Spot** (*The Missing CMX Trap*) | Skrining 10 menit buta terhadap amnesia kerja pasien TBI/ADHD | Evaluasi 1-turn meloloskan agen AI yang mengalami degradasi memori konteks parah (*needle-in-a-haystack amnesia*) pada dialog multi-turn | **Dedicated Context-Needle Probes:** Mengintegrasikan benchmark memori multi-langkah khusus pada pengujian agen otonom. |

### 4. Etika Otorisasi Eksekusi Agen AI (*Agentic Permission Gating*)

Distingsi kualifikasi **Level B vs Level C** pada standar pengujian psikologi memberikan cetak biru regulasi hak akses agen AI (*Autonomous Tool Execution Privileges*):
- **Otorisasi Level B (Aksi Otonom Ringan):** Izin operasi baca (*read-only*), pencarian web, perangkuman berkas, dan penyusunan draf teks dapat diberikan melalui persetujuan Tier-1 Screener.
- **Otorisasi Level C (Aksi Otonom Berisiko Tinggi):** Izin eksekusi transaksi perbankan, penghapusan basis data produksi, perubahan hak akses server, atau pemberian diagnosis medis/hukum **TIDAK BOLEH** diputuskan oleh model ringan Level B. Aksi ini mewajibkan verifikasi ganda: validasi konsensus oleh Tier-2 Frontier Judge dan persetujuan penandatanganan manusia (*Human-in-the-Loop Dual-Key Authorization*).

---

### Mini-Benchmark Pendamping: [`eval_rubric_rist2_cognitive_triage.json`](./eval_rubric_rist2_cognitive_triage.json)

Laboratorium hari ini dilengkapi dengan **8 studi kasus evaluasi terstandarisasi dalam Bahasa Indonesia** yang menguji kalibrasi psikometri dan rekayasa MLOps bertingkat:

```
[eval_rubric_rist2_cognitive_triage.json Overview]
├── RIST-TC-001 (Screening Scope Boundary)    : Distingsi Skrining Level B vs Baterai Diagnostik (IEP Decision) (Score: 5/5)
├── RIST-TC-002 (SEM & CI Expansion)          : Analisis Pelebaran Margin Error Skala Pendek vs Leaderboard AI (Score: 5/5)
├── RIST-TC-003 (Invisible Memory Deficit)    : Identifikasi False Negative Triage pada Pasien Mild TBI & Agen Multi-Turn (Score: 5/5)
├── RIST-TC-004 (Two-Tier MLOps Pipeline)     : Desain Gating 3-Zona & Efisiensi Penghematan Biaya 70% (Score: 5/5)
├── RIST-TC-005 (Surface Fluency Bias)        : Membongkar 'Guess What Trap' pada Halusinasi Farmakologi SSRI (Score: 5/5)
├── RIST-TC-006 (Novel Reasoning Penalty)     : Protokol Dissent Routing Melindungi Solusi Logika Non-Konvensional (Score: 5/5)
├── RIST-TC-007 (Level B vs Level C Gating)   : Etika Standar Kualifikasi APA vs Otorisasi Eksekusi Agen Otonom (Score: 5/5)
└── RIST-TC-008 (Cost-Accuracy Frontier)      : Kalibrasi Kurva Trade-Off Biaya, Latensi, dan Cohen's Kappa Panel (Score: 5/5)
```

Setiap kasus pengujian memuat struktur:
1. `construct`: Konstruk psikometrik formal RIST-2 NU & arsitektur MLOps.
2. `stimulus_prompt`: Skenario uji autentik Bahasa Indonesia.
3. `model_under_test_response`: Contoh respons model terkalibrasi standar emas (*gold standard*).
4. `assessor_lens`: Lensa evaluasi psikometri & audit bias evaluator.
5. `common_llm_failure_modes`: Pola kegagalan lazim model AI naif.
6. `ground_truth_score` & `score_justification`: Penilaian skala 1–5 terverifikasi.
7. `standardized_probing`: Pertanyaan probing adaptif untuk menguji ketahanan model pada kondisi batas (*boundary stress test*).

---

## Catatan Proses & Refleksi

- **Kecerdasan Kompromi Skrining:** Mengkaji RIST-2 NU mengajarkan bahwa sebuah instrumen penapisan tidak boleh dipandang rendah hanya karena jumlah itemnya sedikit. Keindahan RIST-2 terletak pada kejujuran batasannya: ia secara eksplisit mengumumkan bahwa ia adalah alat triase, bukan alat vonis. Kesalahan tidak terletak pada instrumennya, melainkan pada praktisi yang memaksakan fungsi diagnostik pada alat yang hanya dirancang untuk mengendus risiko.
- **Krisis Biaya pada Evaluasi AI:** Di dunia AI saat ini, banyak tim teknik terjebak dalam dua ekstrem yang keliru: menghabiskan ribuan dolar per hari untuk memanggil model frontier raksasa pada setiap evaluasi sepele, atau menggunakan model 8B mentah yang kerap meloloskan halusinasi berbahaya. Menerapkan arsitektur triase 2-tingkat ala RIST-2/RIAS-2 adalah solusi rekayasa paling elegan untuk mencapai efisiensi biaya tanpa mengorbankan integritas keselamatan.
- **Waspada terhadap Kefasihan Semu (*Prolixity Trap*):** Sangat mudah bagi manusia maupun model evaluasi kecil untuk menganggap seseorang (atau sebuah AI) sangat cerdas hanya karena kosa katanya canggih dan artikulasinya lancar (efek subtes Guess What). Menuntut adanya verifikasi kausalitas faktual dan penalaran operasional adalah benteng pertahanan terakhir melawan ilusi kecerdasan permukaan.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 13 belajar Psychology × AI di lab publik.
>
> Menguji kecerdasan manusia dalam 60 menit itu mahal. Menguji kualitas respons LLM jutaan kali per hari pakai GPT-4/Claude Sonnet juga bikin bangkrut.
>
> Solusinya? Belajar dari instrumen triase psikometri legendaris yang diperbarui di 2026: RIST-2 NU (Reynolds & Kamphaus).
>
> 3 pelajaran arsitektural untuk sistem evaluasi AI modern:
> 1. Triase 2-Subtes: RIST-2 memangkas tes jadi 10 menit (Guess What + Odd-Item Out) untuk triase cepat Level B. Di AI: gunakan Tier-1 SLM Screener (Flash/8B) untuk evaluasi cepat 2-dimensi, menghemat >70% biaya evaluasi!
> 2. Confidence Interval Expansion: Skala pendek melipatgandakan margin error (SEM ~5 poin, CI 95% ±10 poin). Hard cut-off adalah malpraktik! Di AI: kueri dengan confidence interval lebar wajib dieskalasi ke Tier-2 Heavy Judge.
> 3. Waspada Surface Fluency Trap: Kosa kata kaya bisa menutupi kerusakan nalar (blind spot memori). Jangan pernah meloloskan AI cuma karena bahasanya fasih dan ilmiah!
>
> Hari ini aku merilis benchmark evaluasi 8 studi kasus terstruktur di GitHub untuk menguji kalibrasi triase psikometri LLM.

**IG Story (3 Slide):**
- **Slide 1:** *"Day 13 (06:00) — Membedah instrumen triase kognitif cepat RIST-2 NU (Reynolds Intellectual Screening Test, 2026). Bagaimana menyaring risiko kognitif dalam 10 menit tanpa kehilangan integritas psikometrik?"*
- **Slide 2:** *"Kenapa mengevaluasi jutaan respons AI pakai model raksasa itu pemborosan? Mengadopsi arsitektur Two-Tier Gating: Fast SLM Screener untuk triase 70% kueri mudah + Frontier Heavy Judge untuk zona abu-abu. Hemat biaya 70% dengan akurasi tetap kelas dunia!"*
- **Slide 3:** *"Merilis tolok ukur evaluasi 8 studi kasus di GitHub: membedah pelebaran margin of error (SEM/CI), blind spot memori, jebakan surface fluency bias, hingga etika izin eksekusi otonom agen AI."*

</details>
