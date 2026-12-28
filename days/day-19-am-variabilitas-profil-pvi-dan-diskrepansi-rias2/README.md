# Day 19 (06:00) — Variabilitas Profil Kognitif (PVI) & Analisis Diskrepansi RIAS-2 NU: Dekomposisi Subtest Scatter (Plake et al., 1981), Prevalensi Base Rate (CIX vs CMX vs SPI), serta Deteksi 'Jagged Frontier' & Ragged Capability pada Evaluasi Model AI

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_rias2_pvi_jagged_frontier.json`](./eval_rubric_rias2_pvi_jagged_frontier.json)

---

## Inti Konsep

Dalam penilaian inteligensi manusia, salah satu godaan paling berbahaya bagi praktisi adalah **mereduksi kompleksitas arsitektur kognitif ke dalam satu angka agregat tunggal** (*Single-Score Fallacy* / *Ecological Aggregation Fallacy*). Mengatakan bahwa seorang individu memiliki "IQ 108" atau sebuah model AI memiliki "skor benchmark rata-rata 82%" tampak memuaskan secara birokratis, namun dapat menyembunyikan realitas fungsional yang bertolak belakang: apakah angka tersebut mencerminkan kapasitas yang terdistribusi merata dan stabil di seluruh domain, ataukah hasil kompensasi ekstrem antara kejeniusan di satu sisi dan defisit parah di sisi lain?

Pada edisi pembaruan normatif skala nasional tahun 2026, ***Reynolds Intellectual Assessment Scales, Second Edition – Normative Update* (RIAS-2 NU; Reynolds & Kamphaus, PAR 2026)** secara resmi melembagakan dua pilar psikometri canggih untuk membedah anatomi variasi intra-individual ini:
1. **Profile Variability Index (PVI)**: Metrik statistik baku untuk mengukur derajat sebaran subtes (*subtest scatter*) berbasis variansi penyimpangan kuadrat (*sum of squared deviations*) karya **Plake, Reynolds, & Gutkin (1981)**.
2. **Analisis Diskrepansi Kriteria Ganda (*Dual-Criteria Discrepancy Analysis*)**: Penilaian selisih antar-indeks kognitif yang membedakan secara tegas antara **signifikansi statistik ($p < .05, p < .01$)** berbasis standar error perbedaan ($SE_{\text{diff}}$) dan **abnormalitas klinis sejati** berbasis **prevalensi frekuensi populasi (*base rates*)**.

```mermaid
flowchart TD
    subgraph InputBaterai["1. Struktur Asesmen RIAS-2 NU (Reynolds & Kamphaus, 2026)"]
        CIX_Sub["4 Subtes Core Intelligence (CIX)<br/>GWH, VRZ, OIO, WHM"]
        CMX_Sub["2 Subtes Memory Co-Normed (CMX)<br/>Verbal (VRM) & Nonverbal (NVM)"]
        SPI_Sub["2 Subtes Speeded Processing (SPI)<br/>Speeded Naming (SNT) & Picture Search (SPS)"]
    end

    subgraph AnalisisScatter["2. Audit Variabilitas Profil (Plake et al., 1981)"]
        PVI_Calc["Kalkulasi PVI = Σ(T_i - Mean_T)²"]
        CIX_Sub --> PVI_Calc
        CMX_Sub --> PVI_Calc
        SPI_Sub --> PVI_Calc
        
        PVI_Calc --> PVI_CIX["PVI CIX (k=4)<br/>Homogen jika prevalensi > 20%<br/>Faktor g Utuh & Kohesif"]
        PVI_Calc --> PVI_TTB["PVI TTB (k=8 Total Battery)<br/>🔴 Scatter Ekstrem jika prevalensi < 1%<br/>Rerata Tunggal Menyamarkan Disparitas"]
    end

    subgraph AnalisisDiskrepansi["3. Kriteria Ganda Analisis Diskrepansi Indeks"]
        DiffPairs{"Komparasi Pasangan Indeks:<br/>CIX vs CMX | CIX vs SPI | VIX vs NIX"}
        
        DiffPairs --> StatSig["Uji Signifikansi Statistik (p < .05 / .01)<br/>Diff ≥ z_crit × SE_diff<br/>(Membuktikan selisih bukan noise ukur)"]
        DiffPairs --> BaseRate["Uji Prevalensi Base Rate Populasi<br/>Persentase Kemunculan di Sampel Normal 2026<br/>(Hanya abnormal jika < 5% atau < 1%)"]
        
        StatSig & BaseRate --> ClinVerdict["Pertimbangan Diagnostik & Intervensi Berbasis Bukti"]
    end

    subgraph EtikaKomunikasi["4. Translasi Laporan Umpan Balik (Feedback Report)"]
        ClinVerdict --> FeedbackReport["PAR 2026 Feedback Report Framework<br/>• Non-stigmatizing & Strengths-based<br/>• Edukasi Margin of Error (SEm 3-5 Poin)<br/>• Perlindungan Martabat & Hak Akomodasi Klien"]
    end
```

---

### 1. Formulasi Matematika & Psikometri Profile Variability Index (PVI)

Konsep *subtest scatter* (fluktuasi antarsubtes dalam baterai tes yang sama) telah lama menjadi perdebatan dalam literatur psikometri. Tanpa formulasi objektif, para klinisi kerap mengandalkan intuisi subjektif ketika melihat perbedaan skor mentah. Melalui karya fundamental **Plake, Reynolds, & Gutkin (1981)** yang diadopsi resmi dalam RIAS-2 NU (2026), derajat sebaran profil diukur secara matematis melalui rumus variansi intra-individual:

$$PVI = \sum_{i=1}^{k} \left( T_i - \bar{T} \right)^2$$

Di mana:
- $k$ adalah jumlah subtes dalam komposit yang dianalisis.
- $T_i$ adalah skor $T$ terstandarisasi untuk subtes ke-$i$ ($M = 50, SD = 10$).
- $\bar{T} = \frac{1}{k} \sum_{i=1}^k T_i$ adalah rata-rata skor $T$ dari individu yang bersangkutan.

Dalam laporan interpretatif resmi RIAS-2 NU (*Interpretive Report*, PAR 2026), PVI dilaporkan untuk dua tingkatan baterai dengan implikasi klinis yang berbeda secara diametral:

| Metrik Indeks | Jumlah Subtes ($k$) | Konstruk yang Dinilai | Ambang Normal (> 20% Prevalensi) | Ambang Ekstrem (< 1%–5% Prevalensi) | Implikasi Metodologis |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **CIX PVI** | 4 Subtes (GWH, VRZ, OIO, WHM) | Keseragaman penalaran umum ($g$) lintas modalitas verbal & spasial. | Nilai mentah $\le 10$ (Prevalensi umum di populasi). | Nilai mentah $\ge 22$ (Sangat jarang). | Menguji apakah estimasi faktor $g$ murni (*Composite Intelligence Index*) dapat diinterpretasikan sebagai konstruk uniter yang valid. |
| **TTB PVI** | 8 Subtes (Core + VRM, NVM, SNT, SPS) | Keseragaman di seluruh spektrum kognitif: penalaran, memori, dan kecepatan. | Nilai mentah $\le 14$ (Prevalensi umum). | Nilai mentah $\ge 24$ (Prevalensi $< 1\%$ di sampel standardisasi 2026). | **Peringatan scatter masif**: Menunjukkan bahwa total komposit global (*Total Test Battery*) tidak lagi bermakna sebagai skor tunggal karena mengaburkan disosiasi fungsional ekstrem. |

> **Prinsip Psikometri Reynolds & Kamphaus (2026):**  
> *"A high PVI value does not invalidate the composite score, but it indicates that interpreting only the summary score masks clinically meaningful intra-individual variations, requiring targeted sub-domain exploration."*  
> PVI tinggi bukan berarti tes tersebut "gagal", melainkan peringatan keras bagi asesor untuk **tidak berhenti pada angka rata-rata**.

---

### 2. Paradoks Metodologis: Signifikansi Statistik vs Prevalensi Base Rate

Kesalahan paling umum yang dilakukan oleh asesor pemula maupun sistem evaluasi otomatis adalah menyamakan **signifikansi statistik** dengan **keabnormalan klinis (*clinical abnormality*)**. 

Dalam psikometri modern, evaluasi diskrepansi antar-indeks kognitif menuntut penerapan **dua saringan kriteria independen**:

1. **Saringan 1: Uji Signifikansi Statistik ($p < .05$ atau $p < .01$)**
   - Menjawab pertanyaan: *Apakah selisih skor antara dua indeks cukup besar sehingga mustahil disebabkan oleh kesalahan pengukuran acak (*measurement error*) semata?*
   - Dihitung menggunakan Standar Error Perbedaan (*Standard Error of the Difference*):
     $$SE_{\text{diff}} = \sqrt{SE_{m1}^2 + SE_{m2}^2} = SD \cdot \sqrt{2 - r_{11} - r_{22}}$$
   - Selisih dikatakan signifikan jika $|Indeks_1 - Indeks_2| \ge z_{\alpha} \cdot SE_{\text{diff}}$.
   
2. **Saringan 2: Uji Prevalensi Base Rate (Frekuensi Sampel Standardisasi)**
   - Menjawab pertanyaan: *Seberapa sering selisih sebesar ini ditemukan pada populasi manusia normal yang sehat?*
   - Ditentukan dari tabel empiris sampel standardisasi RIAS-2 NU ($N = 2.793$, Sensus AS 2023).
   - **Aturan Emas Psikometri**: Suatu selisih skor dapat sangat signifikan secara statistik ($p < .05$) karena reliabilitas tes yang sangat tinggi, **namun sepenuhnya lazim terjadi pada 20%–25% orang normal**. Selisih baru memiliki makna diagnostik patologis jika prevalensinya tergolong langka (**$< 5\%$ atau $< 1\%$**).

#### Tabel Ringkasan Analisis Diskrepansi RIAS-2 NU (PAR, 2026):

| Pasangan Diskrepansi | Selisih Skor Standar | Signifikan Statistik? | Prevalensi Base Rate | Status Interpretasi Klinis |
| :--- | :---: | :---: | :---: | :--- |
| **VIX vs NIX** | $11\text{–}14$ Poin | Ya ($p < .05$) | **$> 20\%$ (Lazim)** | **Variasi Normal**: Perbedaan gaya kognitif (verbal vs nonverbal). Bukan bukti disfungsi neurologis atau ketidakmampuan belajar. |
| **CIX vs CMX** | $\ge 25\text{–}34$ Poin | Ya ($p < .01$) | **$\le 5\%$ (Jarang)** | **Disosiasi Penalaran-Memori**: Memori kerja/recall sangat melampaui penalaran (atau sebaliknya). Pemicu asesmen diferensial ADHD/TBI. |
| **CIX vs SPI** | $\ge 25\text{–}40$ Poin | Ya ($p < .01$) | **$< 2\%$ (Sangat Langka)** | **Disosiasi Kapasitas-Kecepatan**: Individu gifted dengan hambatan eksekusi grafomotor/kecepatan, atau gangguan pemrosesan informasi lambat. |
| **VRM vs NVM** | $\ge 22\text{–}28$ Poin | Ya ($p < .01$) | **$\le 5\%$ (Jarang)** | **Disosiasi Modalitas Memori**: Kapasitas auditori-verbal tidak selaras dengan rekognisi visual spasial. |
| **SNT vs SPS** | $\ge 35$ Poin $T$ | Ya ($p < .01$) | **$< 1\%$ (Ekstrem)** | **Disosiasi Neuropsikologis Spesifik**: Kecepatan *Rapid Automatized Naming* (RAN/leksikal) berbeda jauh dari *Visual Scanning / Spatial Filtering*. |
| **TVB vs TNB** | $\ge 30\text{–}50$ Poin | Ya ($p < .01$) | **$\le 1\%$ (Ekstrem)** | **Polarisasi Baterai Penuh**: Seluruh fungsi verbal (penalaran + memori) berlawanan tajam dengan seluruh fungsi visual-spasial. |

---

### 3. Etika Komunikasi Hasil Asesmen (*Feedback Report Framework*)

Berdasarkan *RIAS-2 NU Feedback Report Guide* (PAR, 2026) dan panduan American Psychological Association (APA), komunikasi hasil asesmen psikologis kepada klien, orang tua, dan institusi pendidikan adalah tanggung jawab klinis yang berbobot etis tinggi:

1. **Prinsip Non-Stigmatisasi & *Strengths-Based***:
   - Skor tes tidak boleh disajikan sebagai label permanen atau vonis reduktif (misal: "otak anak Anda lemah").
   - Laporan harus menyoroti kekuatan komparatif (*relative cognitive strengths*) yang dapat dimanfaatkan sebagai strategi kompensasi dalam belajar atau berkarier.
2. **Penegakan Margin of Error & Interval Kepercayaan**:
   - Skor standar tidak pernah berupa titik mutlak (*point estimate*), melainkan rentang estimasi probabilistik.
   - Mengkomunikasikan bahwa instrumen memiliki standar error pengukuran ($SE_m$) sekitar **$3\text{–}5$ poin standar** (misal skor 94 berada pada rentang CI 95% antara 88 hingga 100).
3. **Edukasi Diskrepansi Tanpa Alarmisme**:
   - Menjelaskan perbedaan antara CIX dan SPI bukan sebagai "kerusakan otak", melainkan sebagai kebutuhan waktu tambahan (*extended time accommodation*) agar potensi penalaran anak yang tinggi tidak terhambat oleh kecepatan pensil atau lisan.
4. **Batas Wewenang Profesional (Level C)**:
   - Tes psikologis seperti RIAS-2 NU setara dengan pemeriksaan medis laboratorium: hanya psikolog berlisensi yang memiliki kompetensi untuk menegakkan diagnosis komprehensif dengan mengintegrasikan riwayat tumbuh kembang, observasi perilaku, dan konteks sosio-kultural.

---

## Koneksi ke AI & RLHF

Pelajaran dari Profile Variability Index (PVI) dan analisis diskrepansi RIAS-2 NU memberikan cetak biru metodologis yang sangat revolusioner untuk memecahkan kelemahan terbesar evaluasi AI modern: **The Single-Score Fallacy of LLM Benchmarking**.

```mermaid
flowchart LR
    subgraph BenchmarkTradisional["Tradisi Evaluasi AI Saat Ini"]
        MMLU["MMLU Average: 82.5%"]
        Leaderboard["OpenLLM Leaderboard: Peringkat #1"]
        Blindspot["⚠️ Blind Spot Katastropik:<br/>Menyamarkan 'Jagged Frontier'<br/>Model 99% Coding tapi 40% Safety!"]
        MMLU --> Leaderboard --> Blindspot
    end

    subgraph ArsitekturPsikometrikAI["Framework Evaluasi AI Berbasis RIAS-2 NU"]
        CIX_AI["CIX_AI: Core Reasoning Score<br/>(Isolasi Logika Multi-step, Bebas Tekanan Latensi)"]
        CMX_AI["CMX_AI: Context Memory Score<br/>(Retensi Needle-in-a-Haystack & Multi-turn State)"]
        SPI_AI["SPI_AI: Speed & Throughput Score<br/>(Inference Latency & Sub-second Guardrails)"]
        
        PVI_AI["PVI_LLM: Metric Capability Scatter<br/>Σ(Domain_i - Mean)²"]
        
        CIX_AI & CMX_AI & SPI_AI --> PVI_AI
        
        PVI_AI --> StableDeploy["🟢 Model Kohesif (PVI Rendah)<br/>Aman Dideploy ke Produksi"]
        PVI_AI --> FragileDeploy["🔴 Model Jagged (PVI Ekstrem)<br/>Tinggi Risiko Catastrophic Failure!"]
    end
```

### 1. Menyingkap "The Jagged Technological Frontier" pada Model Bahasa Besar

Sebagaimana dibuktikan dalam studi empiris berskala luas oleh Harvard Business School dan Boston Consulting Group (*Dell'Acqua et al., 2023*), kapabilitas model frontier (seperti GPT-4, Claude 3.7, Gemini 1.5 Pro) tidak berkembang secara seragam, melainkan membentuk **"Jagged Technological Frontier"**:
- Pada tugas-tugas di dalam perbatasan kapabilitas (misal sintesis teks kreatif atau pemecahan kode standar), model menunjukkan performa superior yang melampaui manusia ahli (skor 95%–99%).
- Namun pada tugas yang sedikit bergeser dari perbatasan (misal logika relasional negatif, pemecahan teka-teki spasial sederhana, atau konsistensi aturan ketat), performa model anjlok secara katastropik ke angka 30%–40%.

Ketika dua model (misal **Model Alpha** dan **Model Beta**) sama-sama membukukan skor rata-rata benchmark **82.5%**:
- **Model Alpha** memiliki skor homogen (80%–85% di 8 sub-domain, $PVI_{\text{LLM}} = 16$).
- **Model Beta** memiliki skor timpang (99% pada Coding/Math, namun 41% pada Resolusi Ambiguitas dan Kepatuhan Regulasi, $PVI_{\text{LLM}} = 248$).

**Di lingkungan produksi berisiko tinggi (perbankan, kesehatan, otomasi hukum), Model Beta jauh lebih berbahaya daripada Model Alpha!** Skor 99% pada matematika memicu *automation bias* dan *competence projection*—manusia mengasumsikan model tersebut sempurna, sehingga tidak menyadari titik buta mematikan pada kepatuhan aturan yang berujung pada halusinasi finansial atau pelanggaran hukum.

Dengan mengadopsi rumus PVI ke dalam pipeline evaluasi:
$$PVI_{\text{LLM}} = \sum_{j=1}^m \left( Score_j - \overline{Score} \right)^2$$
Tim AI alignment dapat memberlakukan **Profile Scatter Penalty** pada leaderboard model:

$$\text{Production Readiness Score} = \overline{Score} - \lambda \cdot \sqrt{PVI_{\text{LLM}}}$$

Model dengan variabilitas kapabilitas yang tidak stabil akan otomatis terdegradasi dari daftar rekomendasi sistem otonom.

---

### 2. Arsitektur Evaluasi Tripartit Terisolasi: Memisahkan Penalaran, Konteks, dan Latensi

Salah satu patologi terbesar dalam pengujian agen otonom saat ini adalah **percampuran metrik (*metric entanglement*)**:
- Agen yang memecahkan masalah dalam 2 detik diberi skor lebih tinggi daripada agen yang berpikir 10 detik.
- Agen yang lupa rincian instruksi pada *turn* ke-50 langsung dicap tidak memiliki kemampuan nalar.

Percampuran ini memicu fenomena **Reward Hacking pada pelatihan RLHF / PPO**: model belajar memotong jalur penalaran reflektif (*Chain-of-Thought truncation*) demi mengejar *latency bonus*, yang akhirnya menurunkan integritas logika dan akurasi faktual model.

Mengadopsi pemikiran Reynolds & Kamphaus (2003, 2026), arsitektur benchmark AI generasi baru harus mengisolasi tiga pilar kognitif:

1. **$CIX_{\text{AI}}$ (Core Reasoning Capacity)**:
   - Dievaluasi pada tugas penalaran deduktif murni, pembentukan analogi baru, dan pemecahan masalah ilmiah *tanpa batasan waktu* dan *tanpa beban retrieval konteks masif*.
   - Mengukur faktor $g$ murni dari model.
2. **$CMX_{\text{AI}}$ (Contextual Memory & State Retention)**:
   - Dievaluasi secara independen pada *Long-Context Window*, pelacakan variabel multi-turn (*agentic state persistence*), dan ketahanan terhadap interferensi proaktif/retroaktif tanpa melibatkan logika penalaran baru.
3. **$SPI_{\text{AI}}$ (Speeded Processing & Latency Efficiency)**:
   - Mengukur kecepatan *Time-to-First-Token* (TTFT), *inter-token latency*, dan sub-detik responsivitas saringan keamanan (*guardrails*).

Dengan memisahkan ketiga scorecard ini, tim rekayasa AI dapat mendiagnosis kegagalan agen secara presisi: *Apakah agen gagal karena penalaran logikanya cacat ($CIX_{\text{AI}}$), memorinya mengalami degradasi konteks ($CMX_{\text{AI}}$), atau terjadi timeout komputasi ($SPI_{\text{AI}}$)?*

---

## Catatan Proses & Refleksi

Mempelajari evolusi dari standarisasi RIAS-2 tahun 2015 menuju pembaruan norma skala besar **RIAS-2 NU tahun 2026** memberikan perenungan mendalam tentang bagaimana sains pengukuran kognitif memandang keunikan manusia.

Selama puluhan tahun, institusi pendidikan dan korporasi terbiasa mengelompokkan manusia berdasarkan satu angka IQ tunggal. Pendekatan reduksionis ini tidak hanya memiskinkan potensi manusia, tetapi juga secara aktif merugikan mereka yang memiliki profil kognitif asimetris: anak-anak dengan penalaran brilian yang dicap bodoh hanya karena tangan mereka menulis lambat, atau individu dengan memori luar biasa yang gagal ketika dihadapkan pada pemecahan masalah novel.

Inovasi Cecil Reynolds dan Randy Kamphaus dalam merumuskan *Profile Variability Index (PVI)* dan menegakkan analisis diskrepansi berbasis base rate adalah seruan kemanusiaan dalam sains: **bahwa sebaran dan ketidakrataan bukanlah kesalahan pengukuran yang harus diratakan, melainkan sinyal penting yang menuntut perhatian khusus**.

Ketika saya mentranslasikan konsep ini ke dunia kecerdasan buatan, paralelitasnya terasa sangat mencolok. Kita saat ini sedang mengulang kesalahan psikometri abad ke-20 di dunia AI: kita tergila-gila dengan leaderboard satu angka. Kita bangga ketika model kita mencetak skor rata-rata 85% di MMLU, sembari menutup mata bahwa model tersebut memiliki jurang kegagalan (*jagged edges*) yang mengerikan pada akal sehat dasar atau etika keselamatan.

Masa depan evaluasi AI tidak terletak pada penciptaan satu angka agregat yang lebih tinggi, melainkan pada ketajaman kita dalam mengaudit variabilitas profil internal model, memetakan batas-batas perbatasan teknologinya, dan menyajikan laporan kapabilitas yang jujur, bertanggung jawab, dan transparan bagi peradaban manusia.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Postingan X (Twitter)
> "Skor rata-rata benchmark AI 82% itu sering kali MENIPU. 🚨🤖
> 
> Di psikometri (RIAS-2 NU 2026), ketika seorang anak punya IQ rata-rata 108 tapi sebaran subtesnya ekstrim (PVI prevalensi < 1%), psikolog dilarang pakai angka rata-rata tunggal. Rata-rata itu menyamarkan realitas!
> 
> Hal yang sama terjadi pada LLM: fenomena 'The Jagged Technological Frontier' (Harvard/BCG, 2023). Model bisa 99% jenius di coding & math, tapi anjlok ke 41% di kepatuhan regulasi. Di sistem perbankan/medis, model 'jagged' ini adalah bom waktu katastropik!
> 
> Solusinya? Kita pinjam rumus Profile Variability Index (Plake et al., 1981) & Analisis Diskrepansi Base-Rate RIAS-2 NU untuk mengaudit sebaran kapabilitas model AI.
> 
> Day 19 Lab: Membedah PVI, diskrepansi CIX vs CMX vs SPI, dan merilis rubrik evaluasi AI 8 kasus untuk mendeteksi 'Jagged Frontier'. 🧵👇 #Psychometrics #AIEval #RLHF #RIAS2NU #JaggedFrontier"

### Draf Slide Instagram Story (3 Slide)
- **Slide 1 (Hook - Jebakan Rata-Rata):**
  - *Teks:* "Jangan Tertipu Sama Nilai Rata-Rata! 📉🧠"
  - *Subteks:* "Kenapa skor rata-rata IQ 108 pada manusia—atau benchmark 82% pada AI—bisa menyembunyikan titik buta yang berbahaya? Membedah rahasia RIAS-2 NU 2026."
- **Slide 2 (Inti Teori - PVI & Jagged Frontier):**
  - *Teks:* "Ketika Jenius & Defisit Bertemu di Satu Profil ⚡"
  - *Subteks:* "Di psikometri, ada metrik PVI (Profile Variability Index). Jika sebaran skor subtes terlalu ekstrim (< 1% populasi), angka rata-rata batal punya makna! Pada AI, ini persis fenomena 'Jagged Frontier': model jago bikin kode 99%, tapi gagal paham aturan 41%."
- **Slide 3 (Koneksi AI & Call to Action):**
  - *Teks:* "Cetak Biru Evaluasi AI Generasi Baru 🛠️"
  - *Subteks:* "Memisahkan skor penalaran murni (CIX), memori konteks (CMX), dan latensi kecepatan (SPI) agar model AI tidak melakukan reward hacking saat dilatih RLHF. Cek rubrik 8 kasus lengkap di repo lab saya!"
</details>
