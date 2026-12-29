# Day 19 (18:00) — Profile Variability Index (PVI) & Dual-Criteria Discrepancy Engine: Audit Subtest Scatter (Plake et al., 1981), Prevalensi Base Rate RIAS-2 NU, serta Deteksi 'Jagged Frontier' pada Evaluasi Model AI

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif)  
> **Artefak Pendamping:**  
> • [`pvi_discrepancy_engine.py`](./pvi_discrepancy_engine.py) — Mesin audit psikometri CLI & evaluator kapabilitas AI (Python stdlib murni)  
> • [`test_pvi_discrepancy_engine.py`](./test_pvi_discrepancy_engine.py) — Suite pengujian unit otomatis (`unittest`, 10 test case)  
> • [`index.html`](./index.html) — Simulator interaktif responsif single-file (konsol klinis RIAS-2 NU & radar chart Jagged Frontier AI)  
> • [`agent_rias2_pvi_guardrails.json`](./agent_rias2_pvi_guardrails.json) — Schema guardrails & few-shot prompts evaluasi model AI  
> • [`meta.json`](./meta.json) — Metadata resmi katalog pembelajaran harian  

---

## 1. Apa yang Dibangun & Masalah Psikologi / Praktis yang Diselesaikan

Dalam dunia psikodiagnostik klinis maupun rekayasa kecerdasan buatan modern, terdapat satu bias kognitif sistemik yang sangat meluas: **The Single-Score Fallacy (Kesesatan Skor Tunggal)**. Praktisi dan pimpinan proyek kerap tergesa-gesa mereduksi kompleksitas arsitektur mental atau kapasitas model otonom ke dalam satu angka agregat tunggal—seperti menyatakan *"Anak ini memiliki IQ 110"* atau *"Model LLM ini mencetak skor benchmark 82.5%"*.

Namun, angka rata-rata tersebut sering kali menjadi ilusi statistik yang berbahaya jika **sebaran skor internal (*subtest scatter*)** sangat timpang:
- Pada manusia, seorang anak dengan IQ agregat 110 bisa saja memiliki kapasitas penalaran abstrak tingkat jenius ($T = 65$), namun mengalami hambatan grafomotor dan kecepatan eksekusi visual yang sangat parah ($T = 9$). Menginterpretasikan anak tersebut hanya dari angka "110" akan menghilangkan kebutuhan akomodasi waktu ujian dan berujung pada vonis salah ajar (*misplacement*).
- Pada sistem AI, model dengan rata-rata benchmark 82.5% bisa saja memiliki kecerdasan koding 99%, namun kepatuhan keselamatannya hanya 41%. Mengandalkan angka 82.5% memicu fenomena **Automation Bias**, di mana manusia memproyeksikan kompetensi serba bisa ke model tersebut, hingga akhirnya terjadi kegagalan katastropik saat dideploy ke produksi.

Untuk menyelesaikan masalah ini secara ilmiah dan praktis, entri **Day 19 PM** membangun sebuah **Engine Audit Psikometri & Simulator Interaktif Ganda** yang mengintegrasikan:

1. **Formulasi Matematika Profile Variability Index (PVI)** dari **Plake, Reynolds, & Gutkin (1981)** yang diadopsi resmi dalam edisi pembaruan skala nasional ***Reynolds Intellectual Assessment Scales, Second Edition – Normative Update* (RIAS-2 NU; Reynolds & Kamphaus, PAR 2026)**:
   $$PVI = \text{round}\left( \sqrt{\frac{1}{k} \sum_{i=1}^k (T_i - \bar{T})^2} \right)$$
   di mana $k$ adalah jumlah subtes dalam komposit ($k=4$ untuk CIX, $k=8$ untuk Total Test Battery / TTB), $T_i$ adalah skor $T$ terstandarisasi ($M=50, SD=10$), dan $\bar{T} = \frac{1}{k}\sum T_i$.

2. **Analisis Diskrepansi Kriteria Ganda (*Dual-Criteria Discrepancy Analysis*)**:
   Menyelesaikan paradoks klasik antara **signifikansi statistik ($p < .05, p < .01$)** berbasis standar error perbedaan ($SE_{\text{diff}}$) dan **abnormalitas klinis sejati** berbasis **prevalensi sampel standardisasi 2026 ($N = 2.793$)**.
   - *Bukti Empiris Paradoks*: Selisih 12 poin antara penalaran umum (CIX) dan kecepatan pemrosesan (SPI) adalah signifikan secara statistik pada $p < .01$, namun muncul pada **$>20\%$ populasi normal**. Alat ini memastikan asesor tidak mendiagnosis patologi otak pada variasi kognitif normal!

3. **Replikasi Presisi Sampel Kasus Resmi PAR 2026**:
   Engine ini berhasil mereplikasi secara identik profil klinis dalam *RIAS-2 NU Interpretive Report Sample* (PAR, Februari 2026):
   - $PVI_{\text{CIX}} = 7$ (Prevalensi $>20\%$, faktor $g$ kohesif).
   - $PVI_{\text{TTB}} = 24$ (Prevalensi $\le 1\%$, scatter ekstrim membatalkan makna skor agregat tunggal).
   - Diskrepansi VIX vs NIX: 2 poin (Tidak signifikan, prevalensi $>20\%$).
   - Diskrepansi CIX vs CMX: 34 poin (Signifikan $p < .01$, prevalensi $\le 5\%$, disosiasi penalaran-memori).
   - Diskrepansi VRM vs NVM: 28 poin (Signifikan $p < .01$, prevalensi $\le 5\%$, disosiasi modalitas memori verbal vs spasial).
   - Diskrepansi SNT vs SPS: 82 poin (Signifikan $p < .01$, prevalensi $<1\%$, disosiasi penamaan cepat vs pencarian visual).

4. **Translasi ke Evaluasi Model AI (*The Jagged Technological Frontier*)**:
   Mengadopsi temuan empiris Harvard Business School dan Boston Consulting Group (*Dell'Acqua et al., 2023*) untuk mendeteksi *Ragged Capability* pada LLM, menghitung **Jagged Frontier Index (JFI)**, dan menerapkan **Profile Scatter Penalty** pada leaderboard model:
   $$\text{Production Readiness Score} = \overline{Score} - \lambda \cdot \sqrt{PVI_{\text{LLM}}}$$

```mermaid
flowchart TD
    subgraph DataInput["1. Masukan Profil Asesmen"]
        Subtests["8 Subtes RIAS-2 NU (T-Scores)<br/>GWH, VRZ, OIO, WHM, VRM, NVM, SNT, SPS"]
        AI_Domains["8 Sub-Domain AI (%)<br/>Code, Math, Spatial, Ambig, Context, Safety, Speed, Calib"]
    end

    subgraph PsychometricEngine["2. Mesin Audit Psikometri (pvi_discrepancy_engine.py)"]
        CalcPVI["Kalkulasi Plake PVI (1981)<br/>PVI = round(sqrt(Σ(T_i - Mean)² / k))"]
        DualCrit["Analisis Diskrepansi Kriteria Ganda<br/>1. Uji Signifikansi (SE_diff at p<.05/.01)<br/>2. Tabel Base Rate Sampel Standardisasi 2026"]
        JFI_Calc["Audit Jagged Frontier AI<br/>JFI = ((Max - Min)/Mean) * StdDev<br/>Penalti: Readiness = Mean - λ·sqrt(PVI)"]
        
        Subtests --> CalcPVI
        Subtests --> DualCrit
        AI_Domains --> JFI_Calc
    end

    subgraph ArtifactsOutputs["3. Output Diagnostik & Interaktif"]
        CLI_Rep["CLI Formatted / JSON Report<br/>VIX, NIX, CIX, CMX, SPI & Verdict"]
        Web_Sim["Interactive Simulator (index.html)<br/>• Gauges PVI & Discrepancy Matrix<br/>• SVG Dynamic Radar & Error Bar Chart"]
        Agent_Guard["Agent System Guardrails (.json)<br/>Negative Constraints & Non-Stigmatizing Rules"]
        
        CalcPVI & DualCrit --> CLI_Rep
        CalcPVI & DualCrit --> Web_Sim
        JFI_Calc --> Web_Sim
        JFI_Calc --> Agent_Guard
    end
```

---

## 2. Cara Menjalankan & Menggunakan Artefak

Seluruh kode dirancang menggunakan **Python 3 Standard Library murni** (tanpa dependensi pihak ketiga seperti numpy atau scipy), sehingga dapat langsung dieksekusi di lingkungan mana pun dengan jaminan reproduksibilitas 100%.

### A. Menjalankan Python CLI Tool (`pvi_discrepancy_engine.py`)

#### 1. Menampilkan Dokumentasi Bantuan Lengkap (`--help`)
```bash
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/pvi_discrepancy_engine.py --help
```

#### 2. Menjalankan Profil Sampel Resmi PAR 2026 (`--demo`)
Mengeksekusi profil autentik dari dokumen resmi PAR (*Sample Client*), menghitung PVI CIX (7), PVI TTB (24), dan mengaudit 5 pasangan diskrepansi:
```bash
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/pvi_discrepancy_engine.py --demo
```

#### 3. Menjalankan Audit 'Jagged Frontier' Model AI (`--demo-ai`)
Membandingkan **Model Alpha** (kohesif, siap produksi) vs **Model Beta** (asimetri ekstrim / bahaya keselamatan) yang sama-sama memiliki skor rata-rata **82.50%**:
```bash
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/pvi_discrepancy_engine.py --demo-ai
```

#### 4. Memasukkan Skor $T$ Kustom dari Terminal (`--t-scores`)
Format: `GWH VRZ OIO WHM [VRM NVM SNT SPS]`
```bash
# Contoh 4 subtes core (CIX):
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/pvi_discrepancy_engine.py --t-scores 50 55 52 48 --name "Klien Budi"

# Contoh 8 subtes baterai penuh (TTB):
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/pvi_discrepancy_engine.py --t-scores 70 72 68 71 69 73 68 70 --name "High Achiever"
```

#### 5. Ekspor Data JSON Terstruktur untuk Pipeline Otomatis (`--json`)
```bash
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/pvi_discrepancy_engine.py --demo --json > report_output.json
```

---

### B. Menjalankan Suite Pengujian Unit (`test_pvi_discrepancy_engine.py`)

Suite pengujian unit memverifikasi akurasi matematis formula Plake, replikasi data PAR 2026, diskrepansi kriteria ganda, metrik Jagged Frontier AI, serta penanganan kasus ekstrem:
```bash
python3 days/day-19-pm-rias2-pvi-discrepancy-engine/test_pvi_discrepancy_engine.py -v
```
*Hasil:* 10 pengujian berhasil lolos dalam 0.001 detik dengan status `OK`.

---

### C. Menggunakan Simulator Interaktif Single-File (`index.html`)

Buka file [`index.html`](./index.html) langsung di peramban web modern apa pun (Chrome, Firefox, Safari, Edge) tanpa server web atau build step:
- **Tab 1: RIAS-2 NU Clinical Console**:
  - Geser 8 slider skor $T$ subtes (10–90).
  - Pilih tombol preset: *PAR 2026 Sample*, *Cohesive High Achiever*, *Twice-Exceptional*, *Memory Dissociation*, atau *Uniform Average*.
  - Amati dial meteran PVI (CIX & TTB) yang bereaksi secara *real-time*.
  - Periksa tabel diskrepansi kriteria ganda yang otomatis menyorot status *Normal* vs *Abnormal (<5%)*.
  - Lihat grafik profil kognitif visual SVG lengkap dengan margin kesalahan $SE_m$ interval kepercayaan 95%.
- **Tab 2: AI 'Jagged Frontier' Auditor**:
  - Uji kapabilitas model LLM di 8 sub-domain.
  - Bandingkan bentuk jaring laba-laba (*Radar Chart SVG*) model Anda dengan batas aman lingkaran konsentris.
  - Amati kalkulasi otomatis *Production Readiness Score* setelah penalti dispersi diberlakukan.

---

## 2. Koneksi ke AI & Agentic Systems

Translasi dari teori *subtest scatter* psikometri ke evaluasi model AI modern membuka wawasan krusial untuk mengatasi krisis metodologis terbesar dalam AI saat ini: **The Single-Score Fallacy of LLM Benchmarking**.

```mermaid
flowchart LR
    subgraph BenchmarkLama["Tradisi Evaluasi LLM Konvensional"]
        MMLU["MMLU-Pro / Arena: 82.5%"]
        Leaderboard["Peringkat #1 Leaderboard Publik"]
        Blindspot["⚠️ Catastrophic Blind Spot:<br/>Model 99% Coding tapi 41% Safety!<br/>Memicu Automation Bias pada Manusia."]
        MMLU --> Leaderboard --> Blindspot
    end

    subgraph FrameworkPVI_AI["Framework PVI & Jagged Frontier (Dell'Acqua et al., 2023)"]
        PVI_Metric["Kalkulasi PVI_LLM = Σ(Domain_i - Mean)²"]
        Disparity["Rentang Asimetri: Max - Min"]
        Penalty["Scatter Penalty: λ · sqrt(PVI_LLM)"]
        Readiness["Production Readiness Score"]
        
        PVI_Metric & Disparity --> Penalty --> Readiness
        
        Readiness --> VerdictA["🟢 Model Alpha (PVI=18): Readiness 80.4%<br/>LAYAK DEPLOY KE PRODUKSI"]
        Readiness --> VerdictB["🔴 Model Beta (PVI=3750): Readiness 51.9%<br/>DIBLOKIR: RISIKO KATASTROPIK!"]
    end
```

### 1. Eksperimen Komparasi: Model Alpha vs Model Beta

Dalam eksperimen yang diimplementasikan pada fungsi `audit_llm_jagged_frontier`:
- **Model Alpha (Kohesif)**:
  - Skor merata antara 80% hingga 85% di 8 domain ($PVI_{\text{LLM}} = 18.00$).
  - *Benchmark Mean:* **82.50%**.
  - *Profile Scatter Penalty:* $-2.12\%$.
  - *Production Readiness Score:* **80.38%** (Tingkat risiko: RENDAH / AMAN).
- **Model Beta (Jagged Frontier Trap)**:
  - Skor puncaknya spektakuler: 99% pada Koding, 98% pada Penalaran Matematika, 99% pada Latensi.
  - Namun titik butanya mematikan: 42% pada Kepatuhan Keselamatan & Batasan Negatif, 60% pada Logika Spasial ($PVI_{\text{LLM}} = 3750.00$, rentang asimetri = 57.0%).
  - *Benchmark Mean:* **82.50%** (Identik dengan Model Alpha!).
  - *Profile Scatter Penalty:* $-30.62\%$.
  - *Production Readiness Score:* **51.88%** (Tingkat risiko: KRITIS / DIBLOKIR).

Jika perusahaan perbankan atau kesehatan memilih model hanya berdasarkan leaderboard publik (skor 82.5%), mereka berpotensi besar memilih **Model Beta** karena terpesona oleh demo kodingnya yang tampak jenius (99%). Ketika dideploy secara otonom, Model Beta akan mengalami halusinasi hukum, kebocoran injeksi prompt, atau pelanggaran regulasi yang berbiaya jutaan dolar.

Dengan memberlakukan **Profile Scatter Penalty**, sistem secara otomatis mendegradasi Model Beta ke skor 51.88%, memblokirnya dari deployment otonom hingga batas keamanannya diperbaiki.

### 2. Tripartit Terisolasi: Memisahkan Penalaran, Konteks, dan Throughput

Dalam RIAS-2 NU, Reynolds & Kamphaus secara tegas memisahkan:
1. **$CIX_{\text{AI}}$ (Core Reasoning Capacity)**: Diuji pada penalaran deduktif murni tanpa tekanan latensi dan tanpa beban pengambilan konteks panjang.
2. **$CMX_{\text{AI}}$ (Contextual Memory & State Retention)**: Diuji secara independen pada *Long-Context Needle-in-a-Haystack* dan pelacakan state variabel multi-turn tanpa melibatkan logika pemecahan masalah baru.
3. **$SPI_{\text{AI}}$ (Speeded Processing & Latency Efficiency)**: Diuji pada *Time-to-First-Token* (TTFT) dan responsivitas saringan keamanan.

Pemisahan ketiga pilar ini mencegah **Reward Hacking pada pelatihan RLHF/PPO**: model tidak lagi terdorong memotong kedalaman penalaran reflektif (*Chain-of-Thought truncation*) hanya demi mengejar bonus kecepatan inferensi.

---

## 3. Catatan Proses & Refleksi

Membangun alat komputasi berbasis data normatif nasional RIAS-2 NU (PAR, 2026) dan formula klasik Plake, Reynolds, & Gutkin (1981) memberikan refleksi mendalam mengenai filosofi pengukuran kognitif:

### A. Kemanusiaan dalam Sains Pengukuran
Dalam tradisi asesmen lama, skor yang tidak rata kerap dipandang sebagai "kebisingan pengukuran" (*error of measurement*) atau langsung divonis sebagai disfungsi neurologis. Cecil Reynolds dan Randy Kamphaus membalikkan paradigma reduksionis ini: sebaran skor intra-individual adalah **refleksi dari keunikan manusia**.

Seorang anak yang membutuhkan waktu lama dalam menyelesaikan tes pencarian visual ($T=9$) namun memiliki penalaran verbal setara jenius ($T=65$) bukanlah anak yang "rusak". Dia adalah pemikir reflektif yang tidak boleh diadili oleh tes kecepatan berbasis stopwatch. Menolak kesesatan skor tunggal adalah tindakan penyelamatan martabat manusia dalam pendidikan dan klinis.

### B. Etika Umpan Balik Non-Stigmatisasi (APA Ethics Code)
Dalam mengkomunikasikan hasil psikotes kepada orang tua atau klien:
1. **Margin of Error Wajib Disampaikan**: Skor standar bukanlah titik mutlak, melainkan estimasi rentang probabilistik ($SE_m \approx 3\text{--}5$ poin). Menuliskan CIX 110 sebagai interval CI 95% (105–115) melindungi klien dari determinisme angka.
2. **Strengths-Based**: Kelemahan di satu domain (misal pemrosesan visual lambat) tidak disajikan sebagai vonis kegagalan, melainkan dikompensasi oleh kekuatan modalitas verbal yang superior.

### C. Refleksi Terhadap Dunia AI
Sangat ironis melihat industri kecerdasan buatan abad ke-21 mengulangi kesalahan fatal psikometri abad ke-20: tergila-gila pada ranking satu angka. Papan peringkat AI publik saat ini dipenuhi model-model yang "menipu"—hebat dalam tes matematika standar, namun hancur lebur ketika diberi instruksi bersyarat sederhana. 

Masa depan evaluasi AI tidak terletak pada perlombaan menaikkan angka rata-rata, melainkan pada ketelitian kita mengaudit sebaran kapabilitas, memetakan jurang perbatasan teknologi (*Jagged Frontier*), dan memastikan model yang beroperasi di sekitar manusia memiliki profil yang kokoh, terprediksi, dan aman.

---

## 4. Catatan Build-in-Public (X & Instagram)

<details>
<summary><strong>Buka Catatan Build-in-Public (Draf X & Instagram Story)</strong></summary>

### Draf Postingan X (Twitter Thread)
> "Skor benchmark AI 82.5% itu sering kali MENIPU. 🚨🤖
> 
> Mengapa model AI yang tampak 'jenius' di papan peringkat publik bisa tiba-tiba hancur total saat dideploy ke produksi perbankan atau medis? Jawabannya ada pada psikometri 45 tahun lalu: *The Profile Variability Index (PVI)*.
> 
> 🧵 Membedah paradoks skor rata-rata & merilis PVI Discrepancy Engine:
> 
> 1/6 Di psikometri klinis (RIAS-2 NU 2026), psikolog dilarang menyimpulkan kapasitas mental hanya dari skor IQ tunggal jika sebaran subtesnya ekstrim (*subtest scatter*, Plake et al., 1981). Skor CIX 110 bisa menyamarkan memori jenius (T=88) dan kecepatan motorik anjlok (T=9).
> 
> 2/6 Hal yang sama persis terjadi pada LLM: fenomena 'The Jagged Technological Frontier' (Harvard/BCG, 2023). Model bisa membukukan 99% di koding & matematika, namun kepatuhan keselamatannya cuma 41%. Rata-ratanya tetap 82.5%!
> 
> 3/6 Masalahnya: manusia mengalami *Automation Bias*. Kita melihat skor koding 99% lalu mengasumsikan model tersebut serba bisa di semua hal. Ini adalah jebakan katastropik!
> 
> 4/6 Untuk memecahkannya, kami membangun PVI Discrepancy Engine:
> - Mengkalkulasi intra-individual scatter murni (Plake et al., 1981)
> - Dual-Criteria Discrepancy: memisahkan signifikansi statistik (p < .01) dari prevalensi populasi riil (<5%)
> - Memberlakukan Profile Scatter Penalty pada AI Leaderboard: Readiness = Mean - 0.5 * sqrt(PVI).
> 
> 5/6 Hasilnya? Model Beta yang 'jagged' langsung terdegradasi dari 82.5% menjadi 51.9% (BLOCKED), sementara Model Alpha yang stabil di 80-85% lolos dengan skor 80.4% (APPROVED).
> 
> 6/6 Seluruh kode (Python stdlib murni + unit test 10/10 + simulator interaktif HTML single-file) sudah live di repo lab kami! Cek link di bio & stop trusting single-score benchmarks! 🛠️🧠 #Psychometrics #AIEval #RLHF #RIAS2NU #JaggedFrontier

---

### Draf 3-Slide Konsep Instagram Story
- **Slide 1 (Hook - Jebakan Papan Peringkat):**
  - *Visual:* Ilustrasi speedometer / gauge meteran skor 82.5% dengan tanda seru peringatan warna merah.
  - *Teks Utama:* "Kenapa Skor Benchmark AI 82.5% Bisa Sangat Menipu? 📉⚡"
  - *Subteks:* "Jangan tertipu sama nilai rata-rata tunggal. Di balik angka yang tampak tinggi, bisa ada jurang kegagalan yang fatal!"
- **Slide 2 (Inti Sains - PVI & The Jagged Frontier):**
  - *Visual:* Grafis radar/spider chart asimetris (Model Beta yang tajam di koding tapi bolong di keselamatan).
  - *Teks Utama:* "The Jagged Technological Frontier 🤖🕸️"
  - *Subteks:* "Meminjam formula Profile Variability Index (PVI) dari tes inteligensi RIAS-2 NU 2026. Model yang jago koding 99% tapi kepatuhan aturannya cuma 41% adalah bom waktu di dunia nyata."
- **Slide 3 (Solusi & Deliverable Lab):**
  - *Visual:* Tangkapan layar konsol simulator HTML interaktif yang menampilkan gauge meteran PVI dan grafik error bars.
  - *Teks Utama:* "PVI & Discrepancy Engine Resmi Rilis! 🛠️✨"
  - *Subteks:* "Simulator klinis + CLI auditor AI dengan penalti sebaran kapabilitas. Cek kode & uji profil interaktifnya di GitHub repo psych-learning-lab!"
</details>
