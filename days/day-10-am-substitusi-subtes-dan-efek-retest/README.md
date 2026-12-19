# Day 10 (06:00) — Substitusi Subtes Lintas-Baterai, Efek Tes-Ulang (*Practice Effects*), dan Fenomena *"The Rich Get Richer"*: Kalibrasi Proxy Benchmark & Deteksi Kebocoran Evaluasi AI

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_proxy_substitution_and_retest_bias.json`](./eval_rubric_proxy_substitution_and_retest_bias.json)

---

## Inti Konsep

Dalam praktik asesmen psikologis dan psikoedukasi klinis, waktu adalah komoditas yang sangat terbatas. Seorang psikolog sekolah atau neuropsikolog klinis sering kali memulai asesmen dengan instrumen skrining ringkas seperti ***Kaufman Brief Intelligence Test, Second Edition Revised* (KBIT-2 Revised)** yang hanya memakan waktu 20 menit. Namun, ketika hasil skrining mengindikasikan adanya defisit kognitif spesifik atau kebutuhan diagnostik yang lebih mendalam, partisipan wajib dievaluasi menggunakan baterai komprehensif skala penuh, seperti ***Kaufman Assessment Battery for Children, Second Edition Normative Update* (KABC-II NU)** (Kaufman & Kaufman, 2018).

Di sinilah muncul dilema metodologis klasik: **Apakah kita harus mengadministrasikan ulang seluruh subtes dari nol?**

Jika subtes yang serupa diujikan kembali dalam selang waktu singkat, data yang diperoleh akan tercemar oleh **efek tes-ulang (*repeated administration / practice effects*)**. Sebaliknya, jika kita ingin menghemat waktu dengan mengambil skor dari tes skrining sebelumnya, bagaimana kita bisa yakin secara statistik bahwa skor tersebut setara dan tidak merusak validitas diagnostik baterai komprehensif?

Laporan teknis resmi Pearson (*KBIT-2 Revised and KABC-II NU Technical Report*, Pearson, 2022) memberikan jawaban psikometrik yang elegan melalui protokol **Substitusi Subtes Lintas-Baterai (*Cross-Battery Subtest Substitution*)**.

```mermaid
flowchart TD
    subgraph Screener["KBIT-2 Revised (Skrining 20 Menit)"]
        VK["Verbal Knowledge<br/>(Kosakata reseptif & visual)"]
        RI["Riddles<br/>(Penalaran deduktif tertutup)"]
        MAT["Matrices (Gf)<br/>(Skrining Penalaran Fluida)"]
    end

    subgraph Substitution["Protokol Substitusi Bentuk Paralel (Pearson, 2022)"]
        VK -.->|Bentuk Paralel Langsung<br/>r = 0,75| KABC_VK["KABC-II NU: Verbal Knowledge"]
        RI -.->|Bentuk Paralel Langsung<br/>r = 0,75| KABC_RI["KABC-II NU: Riddles"]
    end

    subgraph FullBattery["KABC-II NU (Baterai Komprehensif)"]
        KABC_VK & KABC_RI --> ScaleGc["Skala Knowledge / Gc<br/>(100% Bobot Substitusi)"]
        ScaleGsm["Sequential / Gsm<br/>(Number Recall, Word Order)"]
        ScaleGv["Simultaneous / Gv<br/>(Rover, Triangles, Face Recog)"]
        ScaleGlr["Learning / Glr<br/>(Atlantis, Rebus)"]
        ScaleGf["Planning / Gf<br/>(Pattern Reasoning, Story Comp)"]
        
        ScaleGc & ScaleGsm & ScaleGv & ScaleGlr & ScaleGf --> FCI["Fluid-Crystallized Index (FCI)<br/>Skor Global: 20% Bobot per Skala<br/>(Composite Buffering Effect: 95,2% <= +-5 Poin)"]
    end
```

---

### 1. Landasan Desain Bentuk Paralel & Keuntungan Klinis Substitusi

Subtes *Verbal Knowledge* dan *Riddles* pada KBIT-2 Revised sengaja dirancang oleh Alan S. Kaufman & Nadeen L. Kaufman sebagai **bentuk paralel (*parallel forms*)** dari subtes bernama sama pada skala *Knowledge/Gc* di KABC-II NU:
- Korelasi bentuk paralel antar subtes: $r = 0{,}75$ untuk *Verbal Knowledge* dan $r = 0{,}75$ untuk *Riddles*.
- Korelasi komposit verbal: $r = 0{,}87$ antara komposit *Verbal* KBIT-2 Revised dan skala *Knowledge/Gc* KABC-II NU.
- Korelasi global: $r = 0{,}77$ antara *IQ Composite* KBIT-2 Revised dan *Fluid-Crystallized Index* (FCI) KABC-II NU.

Melalui desain paralel ini, Pearson merekomendasikan **substitusi subtes**: skor berskala (*scaled scores*) dari KBIT-2 Revised dapat langsung dimasukkan ke dalam formulir KABC-II NU tanpa perlu mengadministrasikan ulang kedua subtes verbal tersebut.

Keuntungan klinisnya sangat nyata:
1. **Penghematan Waktu Klinis 10–20 Menit:** Memangkas beban administrasi baterai diagnostik penuh, memberikan ruang bagi psikolog untuk melakukan observasi kualitatif dan intervensi psikoedukasi.
2. **Mitigasi Kelelahan Partisipan (*Examinee Fatigue*):** Menjaga fokus, rapport, dan tingkat usaha (*effort*) anak tetap optimal saat menghadapi subtes memori (*Gsm/Glr*) dan penalaran visual (*Gv/Gf*) yang membutuhkan energi kognitif tinggi.
3. **Mencegah Kebosanan & Variasi Usaha:** Menghindarkan anak dari rasa frustrasi atau demotivasi akibat harus menjawab teka-teki kata yang baru saja mereka dengar beberapa hari sebelumnya.

---

### 2. Bahaya Efek Tes-Ulang & Fenomena *"The Rich Get Richer"* (Rapport et al., 1997)

Jika seorang klinisi mengabaikan pedoman substitusi dan bersikeras menguji ulang subtes yang sama, hasil asesmen akan terdistorsi oleh dua bahaya utama:
- **Pembelajaran Prosedural (*Procedural Learning*):** Peserta tes telah mempelajari strategi pemecahan masalah atau mengingat kata kunci jawaban (*item-specific memory retention*). Akibatnya, tes kedua tidak lagi mengukur kapasitas kognitif sejati, melainkan retensi memori tugas.
- **Fenomena Non-Linier *"The Rich Get Richer"*:** Temuan seminal oleh **Rapport, Brines, Theisen, & Axelrod (1997)** mengungkapkan bahwa efek tes-ulang (*practice effect*) **tidak terdistribusi merata** di seluruh spektrum inteligensi:

$$\Delta \text{Skor}_{\text{Retest}} = f(\text{Baseline Ability})$$

Peserta dengan kemampuan kognitif awal tinggi (*high baseline IQ*) memperoleh lonjakan skor tes-ulang yang **jauh lebih masif** dibandingkan peserta dengan kemampuan rata-rata atau rendah. Individu berkemampuan tinggi memiliki memori kerja lebih besar dan kapasitas meta-kognitif lebih cepat untuk mengeksploitasi struktur tugas pada paparan kedua. Sebaliknya, individu dengan hambatan kognitif tidak mampu menarik keuntungan prosedural dari pengujian ulang.

> **Peringatan Diagnostik:** Pengujian ulang yang tidak terkontrol secara artifisial **memperlebar jurang performa** (*widening disparity*) antar kelompok, memunculkan kesimpulan palsu bahwa individu berkemampuan tinggi mengalami lonjakan kecerdasan, padahal itu hanyalah artefak memori prosedural.

---

### 3. Matriks Diskrepansi Skor & Efek Peredaman Komposit (*Composite Buffering Effect*)

Dalam studi *counterbalanced* Pearson (2022; $N = 99$, rentang usia 7–18 tahun), perbandingan rerata skor antara kondisi administrasi langsung vs substitusi menunjukkan kesetaraan statistik yang luar biasa:
- **Skala Knowledge/Gc:** Langsung $= 99{,}9$ ($SD = 16{,}0$) vs Substitusi $= 100{,}0$ ($SD = 14{,}0$); selisih $= 0{,}09$ ($t = 0{,}07$, $p = 0{,}94$, Cohen's $d = 0{,}01$).
- **Fluid-Crystallized Index (FCI):** Langsung $= 102{,}5$ ($SD = 12{,}7$) vs Substitusi $= 102{,}1$ ($SD = 12{,}3$); selisih $= -0{,}36$ ($t = -0{,}67$, $p = 0{,}51$, Cohen's $d = -0{,}03$).

Namun, ketika Pearson membedah frekuensi selisih skor individual (Tabel 1.3), terungkap fenomena psikometrik yang sangat kontras:

| Komposit KABC-II NU | Selisih $\le \pm 3$ Poin | Selisih $\le \pm 5$ Poin | Selisih $\le \pm 7$ Poin |
| :--- | :---: | :---: | :---: |
| **Knowledge / Gc** (2 Subtes) | $35{,}4\%$ | $55{,}6\%$ | $65{,}7\%$ |
| **Fluid-Crystallized Index (FCI)** (10 Subtes) | **$79{,}0\%$** | **$95{,}2\%$** | **$100{,}0\%$** |

Mengapa FCI begitu stabil ($95{,}2\%$ berada dalam rentang toleransi ketat $\le \pm 5$ poin), sementara Knowledge/Gc hanya $55{,}6\%$?
1. **Dekomposisi Proporsi Bobot Varians:** Subtes substitusi menyumbang **$100\%$ varians** pada skala Knowledge/Gc, sehingga setiap fluktuasi galat pengukuran (*standard error of measurement*) langsung memukul skor skala secara penuh. Sebaliknya, pada FCI usia 7–18 tahun yang terdiri dari 5 skala kognitif (10 subtes), Knowledge/Gc hanya menyumbang **$20\%$ dari total varians**.
2. **Peredaman Galat (*Error Cancelling / Averaging Out*):** Sesuai Teori Tes Klasik (CTT), galat acak antar subtes yang independen cenderung saling meniadakan saat diagregasikan ke dalam indeks komposit global. Akibatnya, skor komposit global memiliki reliabilitas lebih tinggi ($r_{xx} > 0{,}95$) dan diredam dari variabilitas subtes tunggal.

---

### 4. Regresi Menuju Rerata & Pembusukan Validitas Temporal (*Interval Decay*)

Dua batasan psikometrik penting yang ditekankan dalam manual Pearson:
- **Regresi Menuju Rerata (*Regression to the Mean*):** Pada skor awal yang sangat ekstrim ($IQ > 130$ atau $IQ < 70$), komponen galat acak ekstrem cenderung meluruh pada pengujian kedua, menggeser skor mendekati rerata populasi ($M = 100$). Klinisi harus berhati-hati agar tidak salah mengartikan penurunan skor pada kelompok berbakat (*gifted*) sebagai kemunduran kognitif, atau kenaikan skor pada kelompok disabilitas sebagai kesembuhan intervensi.
- **Pembusukan Interval Waktu (*Testing Interval Decay*):** Substitusi subtes hanya valid jika interval pengujian singkat (hitungan hari atau minggu). Jika jeda pengujian melampaui **6 bulan**, laju perkembangan kognitif alami anak dan kejadian hidup (*intervening events*) membatalkan validitas temporal substitusi, sehingga baterai penuh wajib diadministrasikan ulang.

---

## Koneksi ke AI & RLHF

Fenomena psikometri dalam laporan teknis Pearson (2022) ini membuka pemahaman kritis terhadap arsitektur benchmarking model bahasa besar (LLM):

```
+-------------------------------------------------------------------------------+
|               PARALELISME PSIKOMETRI KOGNITIF & EVALUASI AI                   |
+-------------------------------------------------------------------------------+
| Psikometri Kognitif (Pearson / Kaufman)   | AI Benchmarking & LLM Evaluation  |
+-------------------------------------------+-----------------------------------+
| Efek Tes-Ulang (Practice Effects)         | Data Contamination & Leakage      |
| Fenomena "The Rich Get Richer"            | Frontier LLM Token Memorization   |
| Substitusi Subtes Lintas-Baterai          | Fast Proxy / Modular Benchmarking |
| Composite Buffering Effect                | Headline Metric Masking           |
| Procedural Learning vs Novel Reasoning    | Surface Heuristics vs Logic CoT   |
| Regresi Menuju Rerata pada Skor Ekstrim   | Hard-Subset Failure Tuning Bias   |
| Aturan Transparansi Formulir Rekam        | Standar Provenance Model Card     |
+-------------------------------------------------------------------------------+
```

### 1. Kontaminasi Benchmark sebagai "Practice Effects" pada AI
Ketika sebuah dataset evaluasi (seperti GSM8K, ARC, atau HumanEval) bocor ke dalam korpus *pretraining* atau *post-training* (SFT/RLHF), kenaikan skor model di leaderboard bukanlah bukti lompatan penalaran (*reasoning breakthrough*), melainkan manifestasi langsung dari efek tes-ulang. Model sekadar melakukan *retrieval* probabilitas token dari prosedur yang telah dihafal.

### 2. "The Rich Get Richer" pada Model Frontier vs Model Kecil
Model berparameter masif (70B–400B+ parameter) atau model dengan alokasi *test-time compute* panjang memiliki kapasitas representasi dimensi tinggi yang eksponensial. Ketika terpapar kebocoran data benchmark, model raksasa mampu mengingat dan mengeksploitasi struktur pola secara agresif (*the rich get richer in weights*), menghasilkan lompatan metrik 25–35%. Sebaliknya, model kecil (7B/8B) yang memiliki keterbatasan kapasitas bobot hanya mengalami kenaikan minimal. Ini menciptakan **ilusi kesenjangan kecerdasan** di puncak leaderboard publik.

### 3. Bahaya Substitusi Proksi AI Tanpa Validasi Psikometrik
Menjalankan evaluasi komprehensif skala penuh (seperti SWE-bench dengan 2.294 instans atau web-agent arena) membutuhkan biaya komputasi ribuan dollar. Banyak laboratorium AI tergiur menggantikannya dengan *fast proxy benchmark* (50–100 prompt ringkas). Namun, tanpa audit psikometrik formal (pembuktian korelasi paralel $r \ge 0{,}85$, selisih rerata $d \le 0{,}05$, dan batas diskrepansi ketat), penggunaan proksi ini menciptakan bahaya **Goodhart's Law**: model dioptimalkan untuk mengeksploitasi karakteristik permukaan proksi, sementara kapabilitas agenik aslinya di dunia nyata tidak teruji.

### 4. Ilusi Keamanan dari "Composite Buffering"
Sama seperti FCI yang meredam variabilitas subtes verbal, skor agregat global pada evaluasi AI (misalnya skor komposit 85% pada General Capability Index) dapat menyamarkan **keruntuhan performa pada domain keselamatan atau penalaran kritis** (*domain masking*). Evaluator yang hanya memantau skor ringkasan puncak akan mengalami ilusi keamanan palsu (*false sense of security*).

---

## Catatan Proses & Refleksi

Membaca laporan teknis resmi Pearson (*KBIT-2 Revised and KABC-II NU Technical Report*, 2022) bersama studi klasik Rapport et al. (1997) menyadarkanku betapa matangnya disiplin psikometri dalam mengelola galat pengukuran dan efisiensi pengujian.

Di dunia kecerdasan buatan hari ini, kita sering melihat klaim sensasional di media sosial: *"Model X melonjak 30% pada benchmark penalaran!"* Namun, nyaris tidak ada tim pengembang yang melakukan audit psikometrik dasar:
- Apakah model tersebut benar-benar mengalami peningkatan penalaran abstrak umum (*general factor g*), ataukah hanya menikmati keuntungan *retest practice effects* akibat kebocoran data latih?
- Ketika sebuah laboratorium AI merilis evaluasi cepat (*fast eval*), apakah mereka pernah mengukur matriks sebaran diskrepansi terhadap evaluasi penuh sebagaimana Pearson mengukur batas toleransi $\pm 3$, $\pm 5$, dan $\pm 7$ poin?

Melalui perancangan mini-benchmark [`eval_rubric_proxy_substitution_and_retest_bias.json`](./eval_rubric_proxy_substitution_and_retest_bias.json), aku berusaha menerjemahkan standar validasi Pearson ke dalam 8 studi kasus evaluasi AI terstruktur:
1. Kesetaraan bentuk paralel pada substitusi instrumen.
2. Isolasi fenomena *The Rich Get Richer* pada model berparameter besar.
3. Dekomposisi bobot varians dan audit *domain masking* pada metrik komposit.
4. Mitigasi bias seleksi dan regresi menuju rerata pada eksperimen *hard failure tuning*.
5. Pengendalian pembusukan validitas temporal (*interval decay* / *model drift*).
6. Perancangan 4 pilar kuantitatif untuk standarisasi *fast proxy benchmarks*.
7. Metodologi *Counterfactual Perturbation Probing* untuk membedakan penalaran sejati dari pembelajaran prosedural.
8. Standar transparansi pelaporan dan batas etika deployment pada *Model Card*.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Thread X (Twitter)
1/5 Kenapa skor AI di leaderboard sering menipu? Di psikometri kognitif, ada fenomena terkenal: efek tes-ulang (*practice effects*) dan "The Rich Get Richer" (Rapport et al., 1997). Model besar bukan selalu lebih pintar, bisa jadi mereka cuma lebih jago mengeksploitasi kebocoran soal! 🧠🧵

2/5 Laporan teknis Pearson (2022) menetapkan aturan resmi: subtes KBIT-2 Revised bisa menggantikan subtes KABC-II NU untuk hemat waktu 20 menit, asalkan memenuhi korelasi bentuk paralel (r = 0,75 - 0,87) dan selisih rerata d < 0,05. Mengulang tes yang sama justru memicu bias memori!

3/5 Temuan gilanya: peserta berkemampuan tinggi (*high IQ*) mengalami lonjakan skor tes-ulang jauh lebih masif dibanding kelompok bawah. Di LLM, frontier model (70B+) punya kapasitas memori bobot raksasa untuk menghafal pola benchmark yang bocor, memicu inflasi metrik semu di leaderboard.

4/5 Plus, hati-hati sama skor komposit agregat! Efek peredaman (*composite buffering*) membuat skor global tampak stabil padahal performa di satu pilar kritis (misal safety guardrail) anjlok parah. Jangan cuma lihat headline score, bedah sub-skalanya!

5/5 Hari ini aku rilis Day 10 di `psych-learning-lab`: sintesis lengkap Pearson Tech Report (2022) + mini-benchmark 8 studi kasus evaluasi AI & deteksi kebocoran retest. Cek kodenya di repo: https://github.com/RafaGhassan/psych-learning-lab #BuildInPublic #AIAlignment #Psychometrics #LLMEvaluation

---

### Draf Konten Instagram Story (3 Slide)

**Slide 1:**
- **Visual:** Tangkapan layar tabel Pearson Table 1.3 (Knowledge/Gc 55.6% vs FCI 95.2% discrepancy) dengan highlight warna kontras.
- **Teks Utama:** *"Kenapa tes IQ nggak boleh diulang dalam waktu dekat?"*
- **Subteks:** Bukan cuma bikin bosan, tapi memicu fenomena psikometri *"The Rich Get Richer"*: orang pintar dapat lonjakan skor semu lebih tinggi karena hafal prosedur tes!

**Slide 2:**
- **Visual:** Diagram alur konsep substitusi subtes KBIT-2 Revised ke KABC-II NU (penghematan 20 menit vs mitigasi kelelahan).
- **Teks Utama:** *"Solusi Pearson: Substitusi Subtes Lintas-Baterai!"*
- **Subteks:** Daripada tes ulang yang bikin bias, pakai skor subtes bentuk paralel yang setara secara statistik. Menghemat energi klinis tanpa mengorbankan akurasi diagnostik.

**Slide 3:**
- **Visual:** Mockup file JSON `eval_rubric_proxy_substitution_and_retest_bias.json` di VS Code.
- **Teks Utama:** *"Day 10 psych-learning-lab is Live! 🚀"*
- **Subteks:** Mentranslasikan psikometri Pearson 2022 ke evaluasi AI: mendeteksi kebocoran benchmark, mengkalibrasi proxy eval berbiaya murah, dan mencegah penyamaran metrik keselamatan. Link di bio!
</details>
