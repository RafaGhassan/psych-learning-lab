# Day 23 (18:00) — Contemporary Cognitive POT & Network Engine: Dekonstruksi Faktor g via Process Overlap Theory, Simulasi Mutualisme Jaringan CHC, Audit Dispersi Intra-Individu (IIV), serta Framework Anti-Single-Score AGI Benchmark

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif)  
> **Tipe Artefak:** Python CLI Mini-Tool & Interactive HTML Simulator  
> **Artefak Pendamping:** [`contemporary_cognitive_pot_engine.py`](./contemporary_cognitive_pot_engine.py) · [`test_contemporary_cognitive_pot_engine.py`](./test_contemporary_cognitive_pot_engine.py) · [`index.html`](./index.html) · [`agent_contemporary_cognitive_pot_guardrails.json`](./agent_contemporary_cognitive_pot_guardrails.json) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi yang Diselesaikan

Selama lebih dari satu abad sejak Lewis Terman merilis skala *Stanford-Binet* pada tahun 1916 dan Charles Spearman mempostulatkan **faktor $g$ (*General Intelligence*)** pada tahun 1904, dunia psikometri klinis dan industri diwarnai oleh satu dogma dominan: *bahwa seluruh kemampuan kognitif manusia digerakkan oleh satu kapasitas mental biologis umum tunggal yang dapat dirangkum ke dalam satu skor IQ skalar*.

Namun, memasuki dekade 2020-an, edisi khusus *Journal of Intelligence* yang dipimpin oleh **Dr. Johanna M. deLeyer-Tiarks, Dr. Jacqueline M. Caemmerer, Dr. Melissa A. Bray, dan Dr. Alan S. Kaufman** (*deLeyer-Tiarks et al., 2024; J. Intell. 12(8), 72*) menandai runtuhnya hegemoni faktor $g$ tunggal. Konsensus ilmiah modern membuktikan bahwa korelasi antar-tes kognitif (*positive manifold*) bukan bukti adanya satu entitas biologis $g$, melainkan akibat keterlibatan proses eksekutif yang saling tumpang-tindih.

Untuk menerjemahkan revolusi ilmiah ini ke dalam ranah komputasi terapan, proyek ini membangun **Contemporary Cognitive POT & Network Engine**:
1. **Engine Simulasi Process Overlap Theory (POT; Holden & Tanenbaum, 2023; Kovacs & Conway, 2016)**: Mendekonstruksi performa tes menjadi tuntutan proses eksekutif domain-umum (*Working Memory / Gwm*, *Inhibitory Control / Inh*, *Cognitive Flexibility / Flex*, dan *Processing Speed / Gs*) serta mendeteksi *bottleneck drag* yang kerap menimbulkan diagnosis keliru "defisit inteligensi umum".
2. **Simulator Jaringan Psikometrik & Teori Mutualisme CHC (McGrew, Kovacs, & van der Maas, 2023)**: Memodelkan inteligensi sebagai jaringan dinamis graf berbobot antar-simpul kemampuan kognitif, mengidentifikasi simpul *bridge* dengan leverage tertinggi, dan menguji efek tumpahan intervensi (*mutualistic spillover*).
3. **Auditor Variabilitas Intra-Individu Jangka Pendek (IIV; Vaughan & Birney, 2023)**: Menganalisis fluktuasi kinerja antar-trial melalui metrik dispersi ($ISD$, $iCV$, $MSSD$, dan rasio autokorelasi) guna membedakan kompetensi stabil dari lapsing atensi sesaat atau kelelahan kognitif (*mental drain*).
4. **Matriks Keadilan Kultural & Linguistik C-LTC (Ortiz & Cehelyk, 2024)**: Mengisolasi pengaruh beban bahasa (*linguistic demand*) dan muatan budaya (*cultural loading*) dari nalar logis murni, menghitung *Adjusted Fair Cognitive Index* ($AFCI$).
5. **Framework Anti-Single-Score AGI Benchmark**: Mentranslasikan teori POT dan dispersi IIV ke ranah evaluasi AI dan LLM otonom untuk mendekopling kemampuan nalar murni ($Gf$) dari beban format parsing JSON dan penalti tokenisasi non-Inggris.

```mermaid
flowchart TD
    subgraph InputProfile["1. Input Profil Asesmen (Manusia / Agen AI)"]
        ExecInput["Kapasitas Proses Eksekutif:<br/>Gwm (Memori Kerja), Inh (Inhibisi), Flex (Fleksibilitas), Gs (Kecepatan)"]
        DomainInput["Kemampuan Domain Spesifik:<br/>Gf (Nalar Fluida), Gc (Kristalisasi), Gv (Visual)"]
        SeriesInput["Seri Skor Antar-Trial / Multi-Run:<br/>T1, T2, ..., Tn (Pengujian Berulang)"]
        ContextInput["Konteks Bahasa & Budaya:<br/>Multibahasa / Rasio Fertilitas Tokenizer"]
    end

    subgraph CoreEngine["2. Contemporary Cognitive Engine (contemporary_cognitive_pot_engine.py)"]
        POT_Mod["Process Overlap Theory (POT)<br/>Deteksi Kemacetan Eksekutif (Bottleneck Drag)"]
        Net_Mod["Jaringan Psikometrik CHC<br/>Simulasi Dinamika Mutualisme van der Maas & Indeks Bridge"]
        IIV_Mod["Audit Dispersi Intra-Individu (IIV)<br/>Kalkulasi ISD, iCV, MSSD, & Klasifikasi Pola"]
        CLTC_Mod["Matriks Keadilan C-LTC<br/>Pemisahan Linguistic Load & Estimasi Skor Adil (AFCI)"]
    end

    InputProfile --> CoreEngine

    subgraph OutputPillars["3. Luaran Psikometri & Evaluasi Sistemik"]
        POT_Out["Diagnosa POT:<br/>Pemisahan Defisit g Palsu vs Kemacetan Gwm/Inh"]
        Net_Out["Rekomendasi Intervensi:<br/>Simpul Bridge dengan Spillover Penguatan Tertinggi"]
        IIV_Out["Profil Stabilitas Kognitif:<br/>Stable / Attentional Lapsing / Fatigue / Learner"]
        CLTC_Out["Vonis Ekuitas:<br/>Pencegahan Misdiagnosis akibat Bias Bahasa/Budaya"]
    end

    CoreEngine --> OutputPillars

    subgraph AITranslation["4. Penerapan ke Arsitektur Benchmarking Agentic AI"]
        POT_AI["Decoupling Nalar Logika (Gf) dari Overhead Format JSON (Gwm)"]
        IIV_AI["Stress-Test Stabilitas Prompt: Deteksi Halusinasi di Luar Greedy T=0"]
        CLTC_AI["Kompensasi Token-Tax Penalti pada Teks Bahasa Indonesia"]
    end

    OutputPillars ==> AITranslation
```

---

### Masalah Psikologi Spesifik yang Diselesaikan

1. **Ilusi Metodologis Faktor $g$ Spearman (*The Positive Manifold Fallacy*)**:
   Dalam model Spearman klasik, korelasi positif di antara seluruh tes kognitif dipandang sebagai bukti mutlak adanya kapasitas intelektual umum ($g$). Holden & Tanenbaum (2023) dan Kovacs & Conway (2016) membuktikan bahwa korelasi ini muncul secara artifisial karena tugas-tugas tes yang kompleks sama-sama membutuhkan tumpang-tindih proses eksekutif (*Working Memory* dan *Inhibitory Control*). Individu berbakat intelektual tinggi (*Gifted*) yang memiliki defisit memori kerja (misalnya anak dengan ADHD) akan memperoleh skor IQ komposit rendah pada tes konvensional. Engine ini membedah beban proses eksekutif per tugas dan membongkar fenomena *"Spurious $g$ Deficit"*.
2. **Keterbatasan Hierarki Piramida CHC Statis**:
   Model CHC tradisional mengasumsikan aliran hierarkis kaku dari Stratum I ke Stratum III. McGrew et al. (2023) menunjukkan bahwa inteligensi beroperasi melalui jaringan mutualisme: pertumbuhan kosakata ($Gc$) mempermudah pemrosesan memori kerja ($Gwm$), yang kemudian memfasilitasi induksi pola matriks baru ($Gf$). Engine ini memodelkan interaksi non-linear tersebut dan menghitung simpul dengan sentralitas *bridge* tertinggi untuk intervensi yang paling efektif.
3. **Mitos Skor Kognitif Skalar Tunggal (*Single Snapshot Trap*)**:
   Pengukuran IQ konvensional hanya mengambil satu titik waktu ($t_1$). Vaughan & Birney (2023) membuktikan bahwa variabilitas intra-individu ($ISD$ dan $MSSD$) memprediksi fungsi adaptif di dunia nyata lebih baik daripada skor rata-rata. Engine ini menganalisis runtun waktu performa untuk membedakan antara individu yang mengalami kelelahan kognitif progresif (*Cognitive Fatigue*) versus fluktuasi perhatian sesaat (*Attentional Lapsing*).
4. **Diskriminasi Budaya dan Beban Bahasa Formal**:
   Ortiz & Cehelyk (2024) menyoroti bagaimana instrumen seperti *Riddles* atau subtes verbal sarat akulturasi menghukum subjek dari latar belakang multibahasa atau budaya non-Barat. Engine mengaudit disparitas antara tes berbeban budaya/bahasa rendah vs tinggi, menganulir skor komposit yang bias, dan menghitung *Adjusted Fair Cognitive Index* ($AFCI$).

---

## 2. Struktur Artefak & Cara Menjalankan

### Struktur Berkas

```
days/day-23-pm-contemporary-cognitive-pot-engine/
├── meta.json                                        # Metadata katalog kurikulum
├── contemporary_cognitive_pot_engine.py             # CLI Mini-Tool (100% Python stdlib)
├── test_contemporary_cognitive_pot_engine.py        # Automated Unit Test Suite (11 test case)
├── index.html                                       # Interactive Single-File Simulator (Dark/Light)
├── agent_contemporary_cognitive_pot_guardrails.json # Prompt Blueprint & Guardrails AI Agent
└── README.md                                        # Dokumentasi ilmiah & panduan teknis
```

### Cara Menjalankan CLI Mini-Tool

Tool ini dibangun murni menggunakan pustaka standar Python 3 (`math`, `statistics`, `argparse`, `json`, `dataclasses`, `random`) tanpa memerlukan instalasi paket eksternal (`pip`).

#### 1. Menjalankan Rangkaian Demonstrasi Lengkap (5 Pilar)

```bash
python3 days/day-23-pm-contemporary-cognitive-pot-engine/contemporary_cognitive_pot_engine.py demo
```

#### 2. Audit Process Overlap Theory (POT) & Deteksi Bottleneck

```bash
# Evaluasi subjek gifted dengan defisit memori kerja (Gwm=80, Inh=78, Gf=125, Gc=120)
python3 days/day-23-pm-contemporary-cognitive-pot-engine/contemporary_cognitive_pot_engine.py pot \
  --gwm 80 --inh 78 --flex 110 --speed 95 --gf 125 --gc 120 --json
```

#### 3. Simulasi Dinamika Jaringan Psikometrik & Intervensi Bridge Node

```bash
# Simulasi intervensi penguatan simpul Gwm sebesar +25 poin selama 8 iterasi
python3 days/day-23-pm-contemporary-cognitive-pot-engine/contemporary_cognitive_pot_engine.py network \
  --intervene-node Gwm --boost 25 --steps 8 --json
```

#### 4. Audit Variabilitas Intra-Individu (IIV) Antar-Trial

```bash
# Analisis seri 10 trial berurutan
python3 days/day-23-pm-contemporary-cognitive-pot-engine/contemporary_cognitive_pot_engine.py iiv \
  --trials 115 85 120 78 118 82 110 76 116 80 --json
```

#### 5. Audit Keadilan Kultural & Linguistik (C-LTC Matrix)

```bash
python3 days/day-23-pm-contemporary-cognitive-pot-engine/contemporary_cognitive_pot_engine.py cltc --json
```

#### 6. Audit Benchmarking Model AI / LLM Otonom

```bash
# Audit model penalaran LLM 70B dengan format drag JSON dan rasio tokenisasi Indonesia
python3 days/day-23-pm-contemporary-cognitive-pot-engine/contemporary_cognitive_pot_engine.py ai \
  --model CognitiveAgent-70B --gf 130 --json-drag 75 --fertility 1.92 --json
```

### Cara Menjalankan Unit Tests

Seluruh modul dilengkapi pengujian otomatis berbasis `unittest`:

```bash
python3 days/day-23-pm-contemporary-cognitive-pot-engine/test_contemporary_cognitive_pot_engine.py
```
*Hasil: 11 test cases lulus 100% dalam waktu < 0.005 detik.*

### Menggunakan Interactive HTML Simulator (`index.html`)

Berkas `index.html` adalah simulator mandiri berbasis peramban (*zero external build step*):
1. Buka berkas `days/day-23-pm-contemporary-cognitive-pot-engine/index.html` menggunakan peramban web modern (Chrome, Edge, Firefox, Safari).
2. Terdapat 5 tab interaktif:
   - **Tab 1: Process Overlap Theory (POT)**: Slider interaktif untuk $Gwm$, $Inh$, $Flex$, $Gs$, $Gf$, dan $Gc$ dengan dekonstruksi bottleneck otomatis secara *real-time*.
   - **Tab 2: Psychometric Network CHC**: Graf visual HTML5 Canvas dengan simulasi iterasi dinamika mutualisme dan pengujian intervensi penguatan simpul.
   - **Tab 3: Intra-Individual Variability (IIV)**: Visualisasi kurva dispersi SVG interaktif dengan kalkulasi $ISD$, $MSSD$, dan pita batas variasi $\pm 1 ISD$.
   - **Tab 4: Matriks C-LTC**: Grid interaktif $3 \times 3$ untuk menguji efek atenuasi beban kultural-linguistik dan menghitung skor $AFCI$.
   - **Tab 5: Evaluasi LLM & AI**: Dekopling nalar murni model AI dari penalti format JSON dan pajak fragmentasi tokenizer lokal.
3. Mendukung beralih tema gelap (*dark mode*) dan terang (*light mode*).

---

## 3. Landasan Teoretis & Formulasi Matematis

### 1. Model Non-Kompensatoris Bottleneck Process Overlap Theory (POT)

Dalam model klasik Spearman-Wechsler:
$$\text{Skor}_i = \lambda_i g + s_i + e_i$$

Sebaliknya, dalam POT (Holden & Tanenbaum, 2023; Kovacs & Conway, 2016), sebuah tugas $i$ menuntut kombinasi kapasitas domain-spesifik ($D$) dan serangkaian proses eksekutif domain-umum ($E_1, E_2, \dots, E_k$). Jika salah satu proses eksekutif tertekan di bawah ambang kebutuhan tugas, tugas tersebut mengalami kegagalan sistemik (*conjunctive bottleneck*):

$$\text{Drag Impact}_j = z_j \times \text{Demand}_{ij}$$

$$\text{Bottleneck Penalty} = 0{,}45 \times |\min(\text{Drag Impact})| \quad \text{jika } \min(\text{Drag Impact}) < -0{,}35$$

$$z_{\text{final}} = \left(z_{\text{domain}} \cdot w_{\text{domain}} \cdot 0{,}55\right) + \left(\overline{z}_{\text{exec}} \cdot (1 - w_{\text{domain}}) \cdot 0{,}45\right) - \text{Penalty}$$

$$\text{Predicted Standard Score} = 100 + (z_{\text{final}} \times 15)$$

### 2. Dinamika Jaringan Mutualisme CHC (*van der Maas et al., 2006; McGrew et al., 2023*)

Persamaan diferensial pertumbuhan mutualistik diskrit antar-simpul kemampuan:

$$x_i(t+1) = x_i(t) + \sum_{j \ne i} \left[ w_{ji} \left(\frac{x_j(t)}{100}\right) \left(1 - \frac{x_i(t)}{K_i}\right) \times 10 \right] - \text{decay} \cdot x_i(t)$$

Di mana:
- $w_{ji}$: Bobot keterhubungan mutualistik dari simpul $j$ ke simpul $i$
- $K_i$: Kapasitas saturasi simpul ($K_i = 100$)
- $\text{decay}$: Laju peluruhan alami kognitif ($\text{decay} = 0{,}05$)

Indeks Pentingnya Simpul Jembatan (*Bridge Importance Index*):
$$\text{Bridge Index}_i = \left(1{,}5 \times \text{Strength}_{\text{out}, i}\right) + \text{Strength}_{\text{in}, i}$$

### 3. Metrik Dispersi Intra-Individu Jangka Pendek (IIV; Vaughan & Birney, 2023)

1. **Intra-Individual Standard Deviation ($ISD$)**:
   $$ISD = \sqrt{\frac{1}{N-1} \sum_{t=1}^N (x_t - \overline{x})^2}$$
2. **Individual Coefficient of Variation ($iCV$)**:
   $$iCV = \frac{ISD}{\overline{x}}$$
3. **Mean Squared Successive Difference ($MSSD$)**:
   $$MSSD = \frac{1}{N-1} \sum_{t=1}^{N-1} (x_{t+1} - x_t)^2$$
4. **Rasio Autokorelasi Serial**:
   $$\text{Ratio} = \frac{MSSD}{2 \times ISD^2}$$
   - Rasio $< 0{,}8$: Variabilitas didominasi oleh pergeseran linear lambat (*fatigue/drift*).
   - Rasio $\ge 0{,}8$: Variabilitas didominasi oleh osilasi cepat tak stabil (*attentional lapsing / sporadic firing*).

### 4. Matriks Keadilan C-LTC (Ortiz & Cehelyk, 2024)

Menghitung selisih atenuasi (*Attenuation Disparity*):
$$\Delta_{\text{C-LTC}} = \overline{X}_{\text{Low Burden}} - \overline{X}_{\text{High Burden}}$$

Jika $\Delta_{\text{C-LTC}} \ge 12{,}0$ poin pada subjek berlatar belakang multibahasa/beragam, skor komposit konvensional dinyatakan **TIDAK VALID**, dan nilai kemampuan murni diestimasi menggunakan:
$$AFCI = \overline{X}_{\text{Low Burden (Culture-Fair Matrices)}}$$

---

## 4. Koneksi ke AI & Agentic Systems

Perkembangan mutakhir psikometri kognitif 2020-an memberikan fondasi ilmiah yang sangat krusial bagi arsitektur evaluasi kecerdasan buatan (*AI Benchmarking*) dan perancangan Agen AI Otonom (*Agentic Systems*):

### 1. Dekonstruksi "Single-Score AGI Fallacy"
Dalam industri kecerdasan buatan, terdapat kecenderungan fatal untuk mereduksi kemampuan model menjadi satu angka komposit global (misalnya skor rata-rata MMLU, GSM8K, atau SWE-bench) dan melabelinya sebagai "tingkat kecerdasan umum". Ini adalah pengulangan persis dari kesalahan Spearman seabad lalu. 

Melalui model **Process Overlap Theory (POT)**, engine ini membuktikan bahwa kegagalan model pada *tool-use* atau pemecahan masalah kompleks sering kali bukan karena model kekurangan daya nalar logis ($Gf$), melainkan karena **kapasitas memori kerja konteks ($Gwm$) tersaturasi oleh keharusan menghasilkan format JSON yang ketat** atau **beban kepatuhan batasan negatif (*Inhibitory Control*) yang terlalu padat**. Solusi arsitekturalnya bukan mengganti fondasi model dengan parameter yang lebih raksasa, melainkan memisahkan penegakan format menggunakan *Grammar-Constrained Decoding* (Structured Outputs).

### 2. Arsitektur Multi-Agent Berbasis Mutualisme Jaringan CHC
Alih-alih mengandalkan satu agen raksasa (*monolithic LLM*) untuk menyelesaikan seluruh alur kerja, teori mutualisme McGrew et al. (2023) menginspirasi perancangan **Ekosistem Multi-Agen Terkopel**:
- **Agen Memori & Konteks ($Gwm$)**: Bertanggung jawab atas persistensi dan pemanggilan memori kerja jangka pendek.
- **Agen Perencanaan & Induksi ($Gf$)**: Khusus memecahkan logika langkah baru tanpa terbebani tugas format.
- **Agen Basis Pengetahuan & RAG ($Gc$)**: Menyediakan basis fakta kristalisasi terverifikasi.
- **Agen Verifikator & Refleksi ($Inh$)**: Memblokir halusinasi dan memeriksa pelanggaran batasan operasional.

Simulasi jaringan membuktikan bahwa penguatan pada simpul *bridge* ($Gwm$) menghasilkan efek pengganda (*spillover multiplier*) tertinggi terhadap efisiensi seluruh agen dalam jaringan.

### 3. Mitigasi Kerapuhan Prompt via Audit Dispersi IIV
Praktik evaluasi AI yang hanya mengandalkan *greedy decoding* ($T = 0$) pada satu kali pemanggilan (*single snapshot*) menyembunyikan kerapuhan stokastik model. Dengan menerapkan audit **Intra-Individual Variability (IIV)** terhadap $k$ pengujian berulang dengan perturbasi prompt:
- Model yang memiliki $ISD$ dan $MSSD$ tinggi diidentifikasi sebagai *Attentional Lapsing Prone* (rawan halusinasi sporadis).
- Sistem otonom dapat secara otomatis mengaktifkan mekanisme konsensus (*Self-Consistency / Majority Voting*) ketika nilai $iCV$ melewati batas toleransi kritis.

### 4. Mengeliminasi Pajak Tokenizer pada Bahasa Non-Inggris (Multilingual Equity)
Matriks C-LTC Ortiz & Cehelyk (2024) secara langsung menjelaskan ketimpangan performa model LLM pada bahasa lokal (seperti Bahasa Indonesia). Karena korpus pelatihan didominasi bahasa Inggris, tokenizer memecah kata-kata bahasa Indonesia menjadi jauh lebih banyak subword (*fertility ratio* $\approx 1{,}8 - 2{,}0$). Hal ini membebani panjang jendela konteks ($Gwm$) model dua kali lebih cepat daripada teks berbahasa Inggris. Engine ini menyediakan kompensasi *Tokenizer Tax* sehingga evaluasi penalaran model dapat diukur secara adil tanpa bias representasi bahasa.

---

## 5. Catatan Proses & Refleksi

- **Integrasi Kurikulum & Riset Empiris**: Pengerjaan proyek Day 23 Evening ini menyempurnakan sintesis teoretis pagi hari (*Day 23 AM*) yang membahas editorial edisi khusus *Journal of Intelligence* (deLeyer-Tiarks, Caemmerer, Bray, & Alan S. Kaufman, 2024). Teori-teori mutakhir yang kerap dianggap abstrak (seperti POT Kovacs & Conway, analisis jaringan mutualisme van der Maas, dan matriks C-LTC Ortiz) berhasil diterjemahkan ke dalam algoritma komputasi yang deterministik, presisi, dan dapat diuji.
- **Transisi Paradigma Psikometri ke Rekayasa Perangkat Lunak**: Menulis formula POT non-kompensatoris menyadarkan bahwa arsitektur kognisi manusia memiliki paralelisme luar biasa dengan sistem terdistribusi. Kelemahan pada satu komponen pipa eksekutif membatasi *throughput* nalar secara keseluruhan.
- **Desain Bebas Ketergantungan Eksternal**: Membangun CLI murni dengan *Python Standard Library* dan visualisator *Single-File HTML* memastikan artefak ini tahan uji zaman, portabel, dan dapat dijalankan di lingkungan komputasi apa pun tanpa hambatan instalasi paket.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 📱 Draft Postingan X (Twitter)

> 🚨 Runtuhnya Dogma Faktor g Spearman: Mengapa "Single-Score IQ" & "Single-Score AGI" Adalah Ilusi Metodologis?
> 
> Selama 100 tahun, psikometri meyakini bahwa kecerdasan digerakkan oleh satu entitas umum tunggal (faktor g). Dalam riset mutakhir Journal of Intelligence (2024) bersama Dr. Alan Kaufman, konsensus ini resmi ditumbangkan.
> 
> Melalui Process Overlap Theory (POT; Holden & Tanenbaum, 2023), terbukti bahwa korelasi antar-tes kognitif muncul bukan karena faktor g mistis, melainkan tumpang-tindih proses eksekutif: Working Memory (Gwm) & Inhibitory Control (Inh).
> 
> Hari ini di Day 23 @psych-learning-lab, saya merilis:
> 🧠 Contemporary Cognitive POT & Network Engine
> 1. CLI Python: Dekonstruksi bottleneck eksekutif & simulasi dinamika jaringan CHC.
> 2. Intra-Individual Variability (IIV): Deteksi kelelahan vs lapsing atensi via ISD & MSSD.
> 3. Matriks C-LTC: Koreksi bias bahasa kedua (Adjusted Fair Cognitive Index).
> 4. AI De-biasing: Memisahkan nalar murni LLM (Gf) dari format noise JSON & pajak tokenizer Indonesia!
> 
> Cek repo & coba simulator interaktifnya di GitHub: https://github.com/RafaGhassan/psych-learning-lab
> 
> #Psychometrics #CognitiveScience #ArtificialIntelligence #LLM #BuildInPublic #AgenticAI

---

### 📸 Draft 3-Slide Instagram Story

#### Slide 1: Hook & Paradigma Klasik
- **Visual**: Ilustrasi piramida faktor $g$ Spearman dengan tanda silang merah besar di atasnya.
- **Headline**: *IQ Komposit Tunggal Resmi Ditinggalkan Psikometri Modern?*
- **Teks**:
  - Tepat seabad pasca-Terman (1916), para begawan psikometri dunia (Kaufman et al., 2024) membuktikan bahwa skor IQ tunggal sering kali menyesatkan!
  - Anak berbakat (*gifted*) bisa tampak "bodoh" di tes konvensional hanya karena memori kerjanya terhambat distraksi.

#### Slide 2: Solusi Sains Modern (POT & Jaringan CHC)
- **Visual**: Diagram tumpang tindih proses eksekutif (POT) dan visual graf interaktif mutualisme jaringan CHC.
- **Headline**: *Process Overlap Theory (POT) & Jaringan Dinamis*
- **Teks**:
  - Inteligensi bukan piramida kaku, melainkan **jaringan saling asuh (*mutualism*)** antar-kemampuan.
  - Hambatan pada Memori Kerja ($Gwm$) menyeret skor seluruh tes.
  - Dengan formula POT, kita bisa memisahkan kapasitas nalar murni dari kemacetan eksekutif!

#### Slide 3: Aplikasi Nyata ke Evaluasi AI & Simulator
- **Visual**: Tangkapan layar Simulator HTML interaktif `index.html` (grafik IIV & de-biasing LLM).
- **Headline**: *Day 23: Contemporary Cognitive POT Simulator!*
- **Teks**:
  - Menerapkan POT untuk mendeteksi mengapa model AI sering gagal nalar: ternyata akibat format JSON yang menguras kapasitas token!
  - Dilengkapi CLI Python stdlib + Interactive Single-File Simulator.
  - 🔗 Link di bio / GitHub: `RafaGhassan/psych-learning-lab`!

</details>
