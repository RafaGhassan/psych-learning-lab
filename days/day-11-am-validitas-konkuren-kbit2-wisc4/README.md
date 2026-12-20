# Day 11 (06:00 WIB) — Validitas Konkuren Screener Kognitif vs Baterai Komprehensif: Inflasi Skor Sistematik (+9 Poin), Blind Spot Memori Kerja/Kecepatan Pemrosesan, dan Kalibrasi Proxy Benchmark Evaluasi AI

> **Domain:** Psikometri & Asesmen Kognitif × AI Evaluation & LLM Benchmarking  
> **Mata Kuliah / Sumber:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) — `DergiPark_2022_Concurrent_Validity_KBIT-2_and_WISC-IV.pdf` (Uluç & Öktem, 2023, *Psikoloji Çalışmaları - Studies in Psychology*, 43(1), 117–140)  
> **Companion Artifact:** [eval_rubric_screener_vs_battery_concurrency.json](./eval_rubric_screener_vs_battery_concurrency.json) *(8 Mini-Benchmark Test Cases & Kalibrasi Two-Tier AI Gating)*

---

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        DIKOTOMI PSIKOMETRI & EVALUASI AI                               │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ INSTRUMEN SKRINING RINGKAS (15–30 Menit)   │ BATERAI DIAGNOSTIK PENUH (60–90+ Menit)   │
│ KBIT-2 / Quick Proxy AI Evals (MMLU-mini)  │ WISC-IV / Comprehensive Frontier Battery   │
├────────────────────────────────────────────┼───────────────────────────────────────────┤
│ • Fokus sempit: Pengetahuan Leksikal (Gc)  │ • Spektrum CHC Lengkap: Gc, Gf, Gv,      │
│   & Penalaran Matriks Visual (Gf)          │   Working Memory (Gsm), & Speed (Gs)      │
│ • Untimed, stimulus-in-view, bebas beban   │ • Ujian beban eksekutif aktif, batas     │
│   eksekutif manipulasi memori internal     │   waktu ketat, rentan kelelahan kognitif  │
│ • Rerata Skor: 98,58 (SD = 10,83)          │ • Rerata Skor: 89,56 (SD = 14,74)         │
│ • Menghasilkan INFLASI SKOR SISTEMATIK:    │ • Menarik turun skor (Cognitive Drag)     │
│   +9,02 Poin (t = 8,20, Glass's Δ = 0,634) │   karena penalti memori kerja & stres     │
│ • FUNGSI: Triase Awal / Checkpoint Pruning │ • FUNGSI: Diagnosis Definitif / Prod Cert │
└────────────────────────────────────────────┴───────────────────────────────────────────┘
```

```mermaid
flowchart TD
    subgraph KBIT2["KBIT-2: Brief Cognitive Screener (15-30 Min)"]
        VK["Verbal Knowledge<br/>(Gc / Glr: Leksikal Receptive)"]
        RD["Riddles<br/>(Gc / Gf: Konseptual Expressive)"]
        MT["Matrices<br/>(Gf / Gv: Induksi Visual)"]
        VK & RD --> KBIT_SZ["Sözel Zekâ (SZ / Verbal)<br/>Mean: 98,81 (SD: 11,87)"]
        MT --> KBIT_SOZ["Sözel Olmayan (SOZ / Non-verbal)<br/>Mean: 98,69 (SD: 11,67)"]
        KBIT_SZ & KBIT_SOZ --> KBIT_IQ["KBIT-2 FSIQ Composite<br/>Mean: 98,58 (SD: 10,83)"]
    end

    subgraph Disparity["Paradoks Disparitas Empiris (Uluç & Öktem, 2023)"]
        Corr["Korelasi Signifikan<br/>r = 0,64 (p < 0,001)<br/>Peringkat Konsisten"]
        Inflasi["INFLASI SKOR SISTEMATIK (+9,02 Poin)<br/>t(100) = 8,20, p < 0,001<br/>Glass's Delta = 0,634 (> 0,6 SD)"]
    end

    subgraph WISC4["WISC-IV: Comprehensive Battery (60-90 Min)"]
        VCI["Verbal Comprehension (VCI)<br/>Vocabulary (Gc), Similarities (Gf)"]
        PRI["Perceptual Reasoning (PRI)<br/>Matrix Reasoning (Gf), Block Design (Gv)"]
        WMI["Working Memory Index (WMI / Gsm)<br/>Digit Span, Letter-Number Seq<br/>(r = 0,21 - 0,31 terhadap KBIT)"]
        PSI["Processing Speed Index (PSI / Gs)<br/>Coding, Symbol Search<br/>(r = 0,22 - 0,32 terhadap KBIT)"]
        VCI & PRI & WMI & PSI --> WISC_IQ["WISC-IV Full Scale IQ (FSIQ)<br/>Mean: 89,56 (SD: 14,74)<br/>(Cognitive Tax / Executive Friction Drag)"]
    end

    KBIT_IQ -.->|Korelasi Kovarians| Corr
    WISC_IQ -.->|Korelasi Kovarians| Corr
    KBIT_IQ ==>|Selisih Rerata Masif| Inflasi
    WISC_IQ ==>|Selisih Rerata Masif| Inflasi
    WMI -.->|Absen di Screener| KBIT_IQ
    PSI -.->|Absen di Screener| KBIT_IQ
```

---

## Inti Konsep

Dalam literatur psikometri kognitif, pertanyaan abadi yang selalu dihadapi klinisi dan peneliti adalah: **Dapatkah tes intelegensi singkat (*brief intelligence screener*) menggantikan baterai diagnostik penuh (*comprehensive cognitive battery*)?** 

Melalui studi penting oleh **Sait Uluç & Ferhunde Öktem (2023)** dalam jurnal *Psikoloji Çalışmaları - Studies in Psychology*, instrumen *Kaufman Brief Intelligence Test - Second Edition* (KBIT-2; Kaufman & Kaufman, 2004; Öktem & Uluç, 2015) dibandingkan secara langsung (*concurrent validity*) dengan *Wechsler Intelligence Scale for Children - Fourth Edition* (WISC-IV; Öktem et al., 2011) pada 103 anak sekolah usia 6–15 tahun di Ankara.

Studi ini menghasilkan temuan empiris yang sangat elegan sekaligus membunyikan alarm keras bagi siapa pun yang tergoda jalan pintas dalam pengukuran kecerdasan.

---

### 1. Landasan Teori Validitas Konkuren & Kerangka Kerja CHC

Validitas konkuren (*concurrent validity*) menguji sejauh mana skor instrumen baru berkorelasi dengan instrumen baku (*gold standard*) yang telah diakui luas saat diadministrasikan dalam jendela waktu yang berdekatan (Bain & Jaspers, 2010; Homack & Reynolds, 2007). 

Revisi modern dari KBIT-2 dan WISC-IV keduanya dibangun di atas fondasi taksonomi **Cattell-Horn-Carroll (CHC) Theory of Cognitive Abilities** (McGrew & Flanagan, 1998):
- **KBIT-2 (15–30 menit):** Mengukur konstruk sempit yang terdiri dari 3 subtes:
  - *Verbal Knowledge:* Mengukur *Crystallized Intelligence* ($Gc$) leksikal-reseptif dan *Long-Term Retrieval* ($Glr$).
  - *Riddles:* Mengukur $Gc$ ekspresif konseptual dan *Verbal Fluid Reasoning* ($Gf$).
  - *Matrices:* Mengukur *Non-verbal Fluid Reasoning* ($Gf$) dan *Visual Processing* ($Gv$).
- **WISC-IV (60–90+ menit):** Mengukur spektrum kemampuan kognitif CHC yang komprehensif melalui 10 subtes inti yang diagregasikan ke dalam 4 indeks komposit:
  - *Verbal Comprehension Index (VCI / SKDP):* $Gc$ dan $Gf$ sözel.
  - *Perceptual Reasoning Index (PRI / AAYDP):* $Gf$ dan $Gv$ spasial.
  - *Working Memory Index (WMI / ÇBDP):* *Short-Term Working Memory* ($Gsm$) aktif.
  - *Processing Speed Index (PSI / İHDP):* *Cognitive Processing Speed* ($Gs$) dan *Reaction Time* ($Gt$) di bawah batas waktu ketat.

---

### 2. Paradoks Korelasi vs Kesetaraan Absolut: Fenomena Inflasi Skor (+9 Poin)

Analisis empiris Uluç & Öktem (2023) menghasilkan temuan yang membedah batasan statistik secara telanjang:

#### A. Korelasi Konkuren Signifikan ($r = 0{,}64$)
Terdapat korelasi Pearson yang signifikan antara skor total inteligensi KBIT-2 (*KBIT-IQ*) dan WISC-IV (*WISC-IQ*) sebesar:
$$r = 0{,}64 \quad (p < 0{,}001, \ N = 101)$$

Korelasi antar domain sejenis juga menunjukkan konvergensi konstruk yang solid:
- Domain Sözel: KBIT-2 Verbal (SZ) dengan WISC-IV VCI berkorelasi $r = 0{,}62$ ($p < 0{,}001$).
- Domain Non-verbal: KBIT-2 Non-verbal (SOZ) dengan WISC-IV PRI berkorelasi $r = 0{,}58$ ($p < 0{,}001$).
Temuan korelasi ini tidak berbeda secara statistik dengan studi normatif asli Amerika Serikat oleh Kaufman & Kaufman (2004; $r = 0{,}77$) maupun studi Mitchell (2005; $r = 0{,}76$), di mana uji transformasi Fisher's $r$-to-$z$ menghasilkan $z = 1{,}32$ ($p = 0{,}186$, tidak signifikan). Artinya, urutan relatif kemampuan peserta antar kedua tes konsisten secara lintas budaya.

#### B. Disparitas Nilai Rerata & Inflasi Skor Sistematik
Namun, saat peneliti melakukan uji beda eşlenmiş (*paired samples t-test*), terungkap fenomena diskrepansi yang dramatis:

| Instrumen Kognitif | Rerata Skor IQ ($M$) | Standar Deviasi ($SD$) | Karakteristik Pengukuran |
| :--- | :---: | :---: | :--- |
| **KBIT-2 (Screener Ringkas)** | **$98{,}58$** | $10{,}83$ | Untimed, stimulus-in-view, tanpa beban memori aktif |
| **WISC-IV (Baterai Penuh)** | **$89{,}56$** | $14{,}74$ | Timed, multi-baterai, beban working memory & speed |
| **Selisih Empiris ($\Delta$)** | **$+9{,}02$ Poin** | — | **$t(100) = 8{,}20, \ p < 0{,}001$** |

Karena standar deviasi kedua instrumen berbeda secara mencolok ($10{,}83$ vs $14{,}74$), peneliti menghitung *effect size* menggunakan **Glass's $\Delta$** (dengan menjadikan SD instrumen kontrol/baku WISC-IV sebagai penyebut):

$$\text{Glass's } \Delta = \frac{M_{\text{KBIT}} - M_{\text{WISC}}}{SD_{\text{WISC}}} = \frac{98{,}58 - 89{,}56}{14{,}74} = 0{,}634$$
$$\text{Cohen's } d = 0{,}723$$

> **Hukum Paradoks Psikometri:** Korelasi linier ($r = 0{,}64$) hanya menjamin konsistensi peringkat (*rank ordering*), tetapi **sama sekali tidak menjamin kesetaraan magnitudo absolut (*scale equivalence*)**. KBIT-2 secara sistematik menggelembungkan estimasi IQ subjek sebesar lebih dari **setengah standar deviasi ($> 0{,}6\text{ SD}$)**!

---

### 3. Mengapa Screener Menghasilkan Skor Lebih Tinggi? "Pajak Kognitif" yang Hilang

Mengapa anak-anak mencetak skor 9 poin lebih tinggi pada tes skrining ringkas daripada saat diuji baterai komprehensif seminggu sebelumnya?

Jawabannya terletak pada **Blind Spot Konstruk: Absennya Working Memory ($Gsm$) dan Processing Speed ($Gs$)**:

| Indeks WISC-IV | Domain CHC | Korelasi dg KBIT Sözel | Korelasi dg KBIT Nonverbal | Beban Kognitif yang Dituntut |
| :--- | :---: | :---: | :---: | :--- |
| **VCI (Sözel Kavrama)** | $Gc, Gf$ | **$r = 0{,}62^{**}$** | $r = 0{,}33^{**}$ | Pemahaman konsep dan pengetahuan leksikal |
| **PRI (Algısal Akıl Yürütme)** | $Gf, Gv$ | $r = 0{,}35^{**}$ | **$r = 0{,}58^{**}$** | Penalaran visual dan manipulasi spasial |
| **WMI (Çalışma Belleği)** | $Gsm$ | $r = 0{,}22^{*}$ | $r = 0{,}30^{**}$ | Manipulasi rentetan angka mental di bawah beban aktif |
| **PSI (İşlem Hızı)** | $Gs$ | $r = 0{,}23^{*}$ | $r = 0{,}31^{**}$ | Efisiensi grafik-motorik di bawah batas waktu ketat |

1. **Struktur Bebas Beban Kognitif pada KBIT-2:**
   - KBIT-2 adalah instrumen *stimulus-in-view* dan mayoritas *untimed*. Pada subtes Matrices dan Verbal Knowledge, gambar stimulus tetap berada di depan mata peserta. Tidak ada tuntutan menahan informasi dinamis di memori jangka pendek sambil melakukan operasi mental terbalik (seperti pada *Digit Span Backwards*).
   - Peserta yang memiliki kelemahan pemrosesan atau lambat berpikir tidak dihukum oleh waktu.
2. **Pajak Eksekutif (*Executive Friction / Cognitive Drag*) pada WISC-IV:**
   - Dalam WISC-IV, *Full Scale IQ* (FSIQ) dirakit dari kontribusi berimbang keempat indeks. Pada anak-anak dengan kecemasan, gangguan atensi (ADHD), atau kelelahan, skor WMI dan PSI sering kali anjlok ke rentang 75–85.
   - Anjloknya WMI dan PSI bertindak sebagai 'beban pemberat' yang menyeret turun skor FSIQ komposit WISC-IV ($M = 89{,}56$).
   - KBIT-2 memberikan 'tiket gratis' (*free pass*) terhadap defisit eksekutif tersebut: karena ia hanya menguji Gc dan Gf murni, anak yang lambat atau pelupa tetap dapat menunjukkan simpanan pengetahuannya secara maksimal tanpa penalti, sehingga skor kompositnya melonjak ke $98{,}58$.

---

### 4. Dekomposisi Regresi Multipel CHC

Melalui analisis regresi berganda (*forced entry*) dengan 10 subtes WISC-IV sebagai prediktor simultan, Uluç & Öktem (2023) membuktikan subtes mana yang secara unik menyumbang varians ke skor KBIT-2:

```
MODEL 1: Prediktor Sözel Zekâ (SZ) KBIT-2 (R = 0,67, R² = 0,45, F = 7,34, p < 0,001)
├── Sözcük Dağarcığı (Vocabulary) ───► β = 0,32, t = 3,08, p = 0,003 (Gc-VL / Glr)
├── Benzerlikler (Similarities) ─────► β = 0,23, t = 2,23, p = 0,028 (Gc / Gf-Verbal)
└── 8 Subtes Lainnya ────────────────► β tidak signifikan (p > 0,07)

MODEL 2: Prediktor Sözel Olmayan (SOZ) KBIT-2 (R = 0,61, R² = 0,37, F = 5,23, p < 0,001)
├── Mantık Yürütme Kareleri (Matrix) ─► β = 0,35, t = 3,19, p = 0,002 (Gf-Induction)
├── Küplerle Desen (Block Design) ───► β = 0,19, t = 1,84, p = 0,049 (Gv-Spatial / Gf)
└── 8 Subtes Lainnya ────────────────► β tidak signifikan (p > 0,10)
```

- **Interpretasi CHC Sözel:** Kosa kata (*Vocabulary*) dan penalaran konsep sözel (*Similarities*) menjelaskan **$45\%$ varians** skor verbal KBIT-2. Subtes pemahaman sosial praktis (*Comprehension*) tidak signifikan ($p = 0{,}078$), membuktikan KBIT-2 fokus pada leksikal-deduktif, bukan etika/sosial.
- **Interpretasi CHC Non-verbal:** Penalaran induktif matriks (*Matrix Reasoning*) dan manipulasi spasial balok (*Block Design*) menjelaskan **$37\%$ varians** skor nonverbal KBIT-2. Ini mengonfirmasi temuan Bain & Jaspers (2010) bahwa subtes matriks KBIT-2 tidak hanya menyerap $Gf$, melainkan juga membutuhkan pemrosesan visual spasial ($Gv$).
- **Sisa Varians Tak Terjelaskan ($55\%$ dan $63\%$):** Merefleksikan spesifisitas format tugas (*task-method variance*), eliminasi faktor waktu/kecepatan, dan galat pengukuran subtes tunggal (*measurement error*).

---

### 5. Batasan Operasional & Etika Asesmen Klinis

Temuan Uluç & Öktem (2023) menetapkan batas etis-metodologis yang tak boleh dilanggar:
1. **KBIT-2 Hanyalah Alat Triase / Skrining:** Sangat bermanfaat untuk deteksi dini risiko massal di sekolah atau Puskesmas, evaluasi awal cedera kepala/geriatri, atau studi epidemiologis.
2. **KBIT-2 Cacat untuk Diagnosis Klinis Definitif:** Tidak boleh digunakan untuk:
   - Menetapkan diagnosis Disabilitas Intelektual (karena overestimasi +9 poin akan menghapus hak anak ber-IQ riil 68 menjadi 77).
   - Menetapkan penempatan program Akselerasi/Giftedness (karena false positive akibat absennya beban kerja eksekutif).
   - Mendiagnosis Disleksia atau ADHD (karena tidak mengukur memori kerja dan kecepatan pemrosesan).

---

## Koneksi ke AI & RLHF

Fenomena psikometri dalam studi Uluç & Öktem (2023) ini menyediakan metafora analitis paling tajam untuk membongkar salah satu kelemahan terbesar ekosistem evaluasi model bahasa besar (LLM) modern: **"The Fast Proxy Benchmark Illusion"**.

```
+-------------------------------------------------------------------------------+
|             PARALELISME PSIKOMETRI KOGNITIF & EVALUASI AI FRONTIER            |
+-------------------------------------------------------------------------------+
| Psikometri Kognitif (Uluç & Öktem, 2023)  | AI Evaluation & LLM Benchmarking  |
+-------------------------------------------+-----------------------------------+
| Brief Screener (KBIT-2, 20 Min)           | Fast Proxy Evals (MMLU-mini, QA)  |
| Full Battery (WISC-IV, 90 Min)            | Frontier Agentic Suite (SWE-bench)|
| Inflasi Skor Screener (+9 Poin / 0,63 SD) | Proxy Benchmark Score Inflation   |
| Absennya Working Memory (Gsm)             | Missing Multi-Turn State Tracking |
| Absennya Processing Speed (Gs)            | Missing Tool-Execution Efficiency |
| Method / Format Variance (R² = 37-45%)    | Prompt Sensitivity & MCQ Tricks   |
| Diagnostic Boundary Distortion (IQ 70/130)| Deployment Failure of 7B Models   |
| Two-Tier Assessment Architecture          | CI/CD Checkpoint Pruning Pipeline |
+-------------------------------------------------------------------------------+
```

---

### 1. The Fast Proxy Evaluation Trap: Inflasi Skor ~0,6 SD pada Model AI

Di industri AI saat ini, menjalankan evaluasi penuh (*Frontier Evaluation Battery*)—seperti SWE-bench Verified (eksekusi repositori kode nyata), WebArena (interaksi browser langsung), atau live red-teaming multi-turn—sangat mahal ($>\$100$ per evaluasi) dan memakan waktu berjam-jam per checkpoint.

Akibatnya, tim pengembang AI beralih ke **Quick Proxy Evals** (analog KBIT-2):
- Menggunakan subset kecil (misal: 100 soal pilihan ganda MMLU-mini atau 5-shot GSM8K terkurasi).
- Evaluasi berjalan dalam 3 menit di 1 GPU node.

**Bahaya Overestimasi Sistematik:**  
Persis seperti KBIT-2 yang mencetak skor 9 poin lebih tinggi dibanding WISC-IV, model bahasa berukuran 7B atau 8B yang di-tune pada proxy evals sering mencetak skor $75\%-80\%$ di MMLU-mini (tampak setara Claude 3.5 Sonnet atau GPT-4 di atas kertas). Namun begitu model tersebut dideploy ke agen produksi nyata, akurasi tugas komprehensifnya anjlok ke rentang $30\%-40\%$. Ini adalah manifestasi nyata dari **Proxy Inflation Bias (+0,6 SD)**.

---

### 2. Missing State-Tax: Mengapa Model AI Gagal di Dunia Nyata

Mengapa model yang tampak cerdas di proxy benchmark langsung lumpuh di sistem produksi? Karena proxy benchmark membebaskan model dari **Pajak Eksekutif Komputasional (*The Missing State-Tax*)**:

1. **Padanan Komputasional Memori Kerja ($Gsm$ AI):**
   - Di KBIT-2, soal disajikan satu per satu di depan mata. Di proxy AI (MMLU/GSM8K), model hanya membaca prompt 10 baris dan menghasilkan token $A/B/C/D$.
   - Di dunia nyata (agen enterprise/coding), model harus mengelola KV-cache konteks 32k–128k token, melacak perubahan variabel di 20 file repositori, dan menahan interferensi instruksi panjang. Model kecil tanpa kapasitas representasi memori kerja laten akan mengalami *Catastrophic Context Amnesia*.
2. **Padanan Komputasional Kecepatan & Efisiensi Pemrosesan ($Gs$ AI):**
   - Di KBIT-2, tidak ada batas waktu per detik. Di proxy AI, latensi generasi token per langkah diabaikan.
   - Di sistem agen otonom, efisiensi eksekusi adalah kunci: jika model mengalami *circular retry loop* (mengulang perintah bash/API yang gagal 10 kali tanpa perbaikan), agen akan kehabisan budget token dan memicu timeout sistem.

---

### 3. Arsitektur Evaluasi Bertingkat (Two-Tier Gating Pipeline)

Menerapkan protokol psikometri bertingkat (Uluç & Öktem, 2023; CPA, 2025), tim MLOps wajib membangun pipeline evaluasi yang memadukan kecepatan screener dengan ketelitian baterai penuh:

```
[Ratusan Checkpoint Model Latihan]
              │
              ▼
┌─────────────────────────────────────────────────────────────┐
│ TIER 1: FAST COGNITIVE SCREENER GATE ('KBIT-2 AI')          │
│ • Durasi: 5 menit | Biaya: ~$1 | 300 Butir Terstandarisasi │
│ • Cakupan: Gc Faktual + Gf One-Step + Schema Compliance     │
│ • Kriteria Pruning: Singkirkan 90% checkpoint gagal         │
│   (Wajib: Akurasi Sintaksis > 98%, Baseline Gc > 75%)       │
└─────────────────────────────────────────────────────────────┘
              │ (Top 10% Lolos ke Tier 2)
              ▼
┌─────────────────────────────────────────────────────────────┐
│ TIER 2: FULL FRONTIER BATTERY CERTIFICATION ('WISC-IV AI') │
│ • Durasi: 6 jam | Biaya: ~$100 | Baterai Eksekutif Interaktif│
│ • Cakupan: Gsm (Long Context/Multi-Hop) + Gs (Tool Loops)   │
│   + Gq Kompleks + Adversarial Safety Probing                │
│ • Kriteria Rilis: Discrepancy Split Gate (Δ < 1.5 SD)       │
└─────────────────────────────────────────────────────────────┘
              │ (Hanya Golden Checkpoint)
              ▼
    [Production Deployment]
```

---

### 4. Formula Ambang Batas Diskrepansi Kritis ($SE_{\text{diff}}$) & Deteksi Kontaminasi

Untuk mendeteksi apakah lonjakan skor model pada proxy benchmark disebabkan oleh hafalan/kebocoran data (*benchmark memorization / contamination*), kita mengadaptasi formula psikometri **Standard Error of Difference ($SE_{\text{diff}}$)** (Uluç & Öktem, 2023):

$$\text{SEM}_{\text{proxy}} = SD_{\text{proxy}} \sqrt{1 - r_{\text{proxy}}}$$
$$\text{SEM}_{\text{comp}} = SD_{\text{comp}} \sqrt{1 - r_{\text{comp}}}$$
$$\text{SE}_{\text{diff}} = \sqrt{\text{SEM}_{\text{proxy}}^2 + \text{SEM}_{\text{comp}}^2}$$
$$\text{Critical Value}_{.01} = 2{,}58 \times \text{SE}_{\text{diff}}$$

**Aturan Audit Kontaminasi:**
Jika skor terstandarisasi model pada proxy benchmark melampaui skor pada baterai komprehensif melebihi batas kritis:
$$(Z_{\text{proxy}} - Z_{\text{comp}}) > \text{Critical Value}_{.01}$$

Maka auditor AI wajib **membekukan rilis model** dan menjalankan protokol audit:
1. *N-Gram Overlap Scan:* Memindai dataset pelatihan untuk mendeteksi 13-gram token dari butir benchmark proxy.
2. *Perturbation Test:* Menguji ulang model dengan soal yang diparafrasekan secara semantik dan angka diubah. Jika akurasi anjlok $> 25\%$, terbukti model hanya menghafal pola permukaan (*overfitting/leakage*).
3. *Context Degradation Test:* Menguji ketahanan penalaran saat konteks diperpanjang hingga 64k token untuk mengisolasi apakah diskrepansi disebabkan oleh defisit memori kerja (*Gsm collapse*).

---

## Ringkasan Mini-Benchmark Companion Artifact

Companion artifact [eval_rubric_screener_vs_battery_concurrency.json](./eval_rubric_screener_vs_battery_concurrency.json) menyajikan 8 test cases bergradasi tinggi:
- **CONC-TC-001 (Medium):** Dikotomi Skrining vs Diagnosis Komprehensif (Bain & Jaspers, 2010; Homack & Reynolds, 2007)
- **CONC-TC-002 (Hard):** Fenomena Inflasi Skor Screener & Disparitas Nilai Rerata (+9 Poin / Glass's $\Delta = 0{,}634$; Uluç & Öktem, 2023)
- **CONC-TC-003 (Hard):** Blind Spot Konstruk: Memori Kerja ($Gsm$) & Kecepatan Pemrosesan ($Gs$) sebagai Pajak Kognitif
- **CONC-TC-004 (Expert):** Dekomposisi Regresi Multipel CHC: Prediktor Unik Skor Screener dari 10 Subtes WISC-IV
- **CONC-TC-005 (Hard):** Translasi Psikometrik ke AI: The Fast Proxy Evaluation Illusion (Kasus Keputusan CTO Model 7B)
- **CONC-TC-006 (Hard):** Hukum Goodhart & Manipulasi Benchmark: The Missing State-Tax pada Agen AI
- **CONC-TC-007 (Expert):** Arsitektur Evaluasi Bertingkat (Two-Tier Gating System): Fast Screener vs Frontier Battery
- **CONC-TC-008 (Expert):** Kalibrasi Margin Diskrepansi ($SE_{\text{diff}}$) & Protokol Deteksi Kebocoran Data Evaluasi AI

---

## Catatan Proses & Refleksi

Mempelajari studi validitas konkuren KBIT-2 dan WISC-IV oleh Sait Uluç dan Ferhunde Öktem (2023) membuka wawasan yang sangat mendasar: **Korelasi tinggi sering kali menjadi selimut yang menidurkan evaluator.** 

Melihat nilai $r = 0{,}64$, orang awam akan berkata: *"Kedua tes ini sejalan, kita bisa pakai yang 20 menit saja!"* Namun saat data dibedah melalui kacamata uji beda berpasangan ($t = 8{,}20$) dan *effect size* Glass's delta ($0{,}634$), terlihat jelas jurang 9 poin IQ yang mengubah nasib seorang anak dari kategori disabilitas menjadi normal semu.

Di dunia kecerdasan buatan, kita sedang mengulangi persis ilusi yang sama. Leaderboard dipenuhi model-model berukuran 7B/8B yang merayakan skor MMLU tinggi, sementara komunitas engineer mengeluhkan kerapuhan model saat disuruh menjalankan tugas multi-langkah di repositori kode nyata. Kunci dari semua anomali ini adalah **State-Tax**: instrumen ringkas tidak membebankan pajak memori kerja dan kecepatan eksekusi, sehingga kecerdasan yang terukur adalah kecerdasan 'laboratorium vakum'. 

Membangun arsitektur evaluasi bertingkat (Two-Tier Gating) yang dilengkapi formula diskrepansi kritis ($SE_{\text{diff}}$) adalah kontribusi nyata psikometri klasik untuk menyelamatkan ekosistem AI dari bahaya Goodhart's Law dan overclaim performa.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Post X (Twitter)
> Mengapa model AI kecil (7B/8B) yang mencetak skor tinggi di benchmark ringkas sering kali hancur lebat saat dideploy ke produksi? Jawabannya ada pada psikometri 2023:
> 
> Riset Uluç & Öktem (2023) membandingkan KBIT-2 (screener 20 mnt) vs WISC-IV (baterai penuh 90 mnt).
> Hasilnya: Korelasinya kuat (r = 0.64), TAPI skor screener melonjak +9 POIN LEBIH TINGGI (Glass's delta = 0.63 / >0.6 SD)!
> 
> Mengapa? Karena screener membebaskan peserta dari 'Pajak Kognitif' Working Memory (Gsm) dan Processing Speed (Gs).
> 
> Di AI, MMLU-mini adalah KBIT-2, dan SWE-bench adalah WISC-IV. Model 7B tampak jenius di tes 1-langkah, tapi amnesia saat harus mengelola state multi-turn.
> 
> Solusinya? Two-Tier Gating System & formula diskrepansi SEdiff.
> 
> Simak kajian lengkap Day 11 (06:00 WIB) di psych-learning-lab: https://github.com/RafaGhassan/psych-learning-lab #Psychometrics #AIEval #LLM #RLHF #BuildInPublic

### Draf Konten IG Story (3 Slides)
- **Slide 1 (Hook & Fenomena):**
  - *Visual:* Grafis perbandingan tes 20 menit vs tes 90 menit dengan badge "+9 Poin IQ Selisih".
  - *Teks:* "Kenapa tes IQ kilat 20 menit (KBIT-2) bikin orang kelihatan jauh lebih pintar dibanding tes lengkap 90 menit (WISC-IV)? Studi Uluç & Öktem (2023) membuktikan ada inflasi skor hingga 0,6 Standar Deviasi!"
- **Slide 2 (Akar Masalah Kognitif):**
  - *Visual:* Ilustrasi Working Memory & Processing Speed sebagai beban pemberat yang hilang.
  - *Teks:* "Screener itu 'gratis pajak eksekutif'. Nggak ada tes mengingat deretan angka mental bolak-balik (Working Memory) dan nggak ada stopwatch ketat (Processing Speed). Di dunia AI, model 7B juga tampak jenius di kuis pilihan ganda, tapi langsung amnesia begitu disuruh ngoding di codebase nyata!"
- **Slide 3 (Solusi Rekayasa):**
  - *Visual:* Diagram Two-Tier Gating Pipeline (Screener Gate -> Frontier Battery Gate).
  - *Teks:* "Jangan rilis model AI cuma modal skor mini-eval. Gunakan Two-Tier Evaluation Gating: screener buat eliminasi cepat checkpoint rusak, baterai penuh buat sertifikasi rilis produksi! Cek repo `psych-learning-lab` Day 11 buat rubrik lengkapnya!"
</details>
