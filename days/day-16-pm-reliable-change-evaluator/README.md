# Day 16 (18:00 WIB) — Engine & Simulator Evaluasi Perubahan Andal RIAS-2 NU: Reliable Change Index (RCI), Koreksi Efek Latihan Chelune, Dekomposisi RTM Kelley, serta Auditor Regresi & Drift Benchmark Model AI

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif) × Evaluasi Model AI (MLOps & Alignment)  
> **Artefak Pendamping:**  
> - 🐍 **Python CLI Engine:** [`reliable_change_evaluator.py`](./reliable_change_evaluator.py) (Stdlib-only, tanpa external dependencies, 100% test-passing suite)  
> - 🧪 **Unit Test Suite:** [`test_reliable_change_evaluator.py`](./test_reliable_change_evaluator.py) (9 skenario pengujian presisi analitis)  
> - 🌐 **Interactive Single-File Simulator:** [`index.html`](./index.html) (Modern Responsive UI, Canvas Bell Curve, Dual-Mode Manusia & AI, Zero Build Step)  
> - 📋 **Metadata Integrasi:** [`meta.json`](./meta.json)  
> - 🔗 **Pondasi Teori Pagi:** [`../day-16-am-indeks-perubahan-andal-rias2/README.md`](../day-16-am-indeks-perubahan-andal-rias2/README.md) & [`../day-16-am-indeks-perubahan-andal-rias2/eval_rubric_reliable_change_auditor.json`](../day-16-am-indeks-perubahan-andal-rias2/eval_rubric_reliable_change_auditor.json)

---

## 1. Masalah Psikometri & Praktis yang Diselesaikan

Dalam asesmen psikologi longitudinal (seperti evaluasi keberbakatan, pemantauan pasca-cedera otak, atau evaluasi terapi psikoedukasi) maupun dalam rekayasa evaluasi model AI (seperti benchmarking checkpoint LLM sebelum rilis ke produksi), praktisi sering terjebak dalam **Face-Value Delta Fallacy**—yaitu godaan naif untuk menganggap setiap selisih angka teramati ($\Delta = X_2 - X_1$) sebagai perubahan kapasitas sejati.

Pada kenyataannya, data empiris resmi dari standardisasi **RIAS-2 NU (Reynolds Intellectual Assessment Scales, Second Edition – Normative Update, PAR 2026)** dan evaluasi benchmark AI modern membuktikan adanya empat ilusi statistik fatal:

1. **Ilusi Selisih Poin Mentah vs Reliabilitas Komposit (*Composite Reliability Buffering*):**
   - Pada sampel resmi *PARiConnect Reliable Change Report* (anak 14 tahun, tes ulang 6 bulan untuk program *Gifted*), kenaikan **+13 poin** pada *Composite Intelligence Index* (CIX) dinyatakan sangat signifikan (**$p < .01$**), sementara kenaikan **+7 poin** pada *Nonverbal Intelligence Index* (NIX) berlabel **ns (not significant)**.
   - Pendidik atau asesor non-psikometris kerap mengklaim anak mengalami kemajuan nonverbal pesat hanya karena angka naik 7 poin, tanpa menyadari bahwa reliabilitas NIX yang lebih rendah ($r_{xx}=0.89$) menghasilkan sebaran galat ($SE_{diff}=7.04$) yang membutuhkan lonjakan minimal **14 poin** untuk mencapai taraf $p < .05$.
2. **Jebakan Efek Latihan (*The Practice Effect Trap*):**
   - Skor *Verbal Intelligence Index* (VIX) subjek naik **+14 poin** ($97 \to 111$). Sebelum dikoreksi, nilai ini tampak signifikan ($p = .05, Z = 2.33$).
   - Namun dengan interval re-test 6 bulan, remaja mengalami *Practice Effect* rerata sebesar $\bar{D}_{practice} = +4.5$ poin akibat ingatan strategi verbal. Menggunakan formula **Chelune et al. (1993)**, selisih terkoreksi menjadi $9.5$ poin, menghasilkan $Z_{adj} = 1.58$ (**$p = .11$, alias tidak signifikan!**). Mengabaikan koreksi latihan menghasilkan *false positive gifted placement*.
3. **Ilusi Pemulihan Palsu Pasca-Trauma & Regresi ke Rerata (*Kelley True Score & RTM*):**
   - Seorang pasien pasca-cedera kepala ringan (*Mild TBI*) memperoleh skor $CIX = 76$ saat nyeri akut, dan $CIX = 92$ (+16 poin) tiga bulan kemudian. Asuransi menolak terapi lanjutan dengan dalih "pemulihan tuntas".
   - Menggunakan formula estimasi skor sejati Kelley ($\hat{T} = \mu + r_{xx}(X - \mu)$), sebagian besar lonjakan tersebut adalah fenomena statistik **Regression to the Mean (RTM)** dan redanya rasa nyeri, bukan kembalinya kapasitas kognitif premorbid (yang sebelum cedera berada di level 110–120).
4. **Panic Rollbacks & Digital Practice Effects pada Evaluasi Model AI:**
   - Ketika akurasi model pada MMLU-Pro turun tipis dari 65.40% ke 64.75% (-0.65% pada $N = 12.000$), tim engineering sering panik dan melakukan rollback darurat. Padahal, dengan $SE_{diff} = 0.69\%$, nilai $Z = -0.94$ (**ns**)—murni fluktuasi stokastik sampling.
   - Sebaliknya, ketika teknik prompt injection membuat skor GSM8K melonjak drastis +9.3% ($Z = +5.63, p < .0001$) sementara MATH-500 stagnan/negatif, tim merayakan pencapaian semu. Ini adalah **Digital Practice Effect** (overfitting regex parsing / cheat format), bukan kemajuan faktor $g$ penalaran umum model.

Untuk mengatasi keempat patologi ini, paket perkakas **Day 16 PM** menghadirkan engine CLI Python mandiri dan simulator interaktif single-file HTML yang mengintegrasikan psikometri klasik dengan protokol CI/CD MLOps modern.

---

## 2. Arsitektur Komputasi & Alur Metodologis

```mermaid
flowchart TD
    subgraph DataMasuk["1. Pengukuran Berulang (Longitudinal Inputs)"]
        H_T1["Manusia (T1): Skor Baseline RIAS-2 NU"]
        H_T2["Manusia (T2): Skor Tes Ulang (Retest)"]
        AI_Base["AI (Baseline): Akurasi Model Lama (N, seed)"]
        AI_Cand["AI (Candidate): Akurasi Model Baru (N, seed)"]
    end

    subgraph CoreEngine["2. Psychometric & Statistical Engine"]
        SE_diff["Standard Error of Difference (SE_diff)<br/>Manusia: SD × √(2(1 - r_xx))<br/>AI: √2 × (p(1-p)/N + σ_seed²)"]
        MDC["Minimum Detectable Change (MDC)<br/>MDC_95 = 1.96 × SE_diff"]
        Chelune["Koreksi Latihan Chelune (1993)<br/>Δ_adj = (X2 - X1) - D_practice"]
        Kelley["True Score Kelley & RTM<br/>T_hat = μ + r_xx(X - μ)"]
        RCI["Reliable Change Index (Z-score)<br/>Z = Δ_adj / SE_diff"]
    end

    subgraph DecisionGating["3. Protokol Triase Keputusan"]
        Z_Val{"Evaluasi Nilai Z"}
        Z_Val -- "Z ≥ +1.96 (p < .05)" --> Promote["🟢 AUTO_PROMOTE<br/>Manusia: Kemajuan Kognitif Andal Sejati<br/>AI: Lolos Tier-1, lanjut ke Tier-2 Deep Eval"]
        Z_Val -- "-1.96 < Z < +1.96 (ns)" --> Hold["🟡 HOLD_INCONCLUSIVE (Jitter)<br/>Manusia: Kebisingan Pengukuran Stokastik<br/>AI: Tolak Rollback Panik; Hemat Anggaran Compute"]
        Z_Val -- "Z ≤ -1.96 (p < .05)" --> Reject["🔴 AUTO_REJECT<br/>Manusia: Regresi Kognitif Andal<br/>AI: Auto-Block PR CI/CD guna cegah degradasi"]
        
        Promote --> CrossAudit{"Audit Generalisasi Lintas Benchmark"}
        CrossAudit -- "Lonjakan Terisolasi & Domain Lain Stagnan" --> ExploitFlag["⚠️ FLAG_FOR_REVIEW<br/>Digital Practice Effect / Prompt Exploitation"]
    end

    H_T1 --> SE_diff
    H_T2 --> Chelune
    AI_Base --> SE_diff
    AI_Cand --> SE_diff
    SE_diff --> MDC
    Chelune --> RCI
    SE_diff --> RCI
    RCI --> Z_Val
```

### Parameter Standar Norma RIAS-2 NU (PAR, 2026)

| Kode | Indeks Kognitif | Subtes Pembentuk | Reliabilitas ($r_{xx}$) | $SE_m$ (Poin) | $SE_{diff}$ (Poin) | $MDC_{95}$ ($p < .05$) | Rerata Latihan 6-Bln ($\bar{D}_{prac}$) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **VIX** | Verbal Intelligence Index | GWH, VRZ | 0.92 | 4.24 | 6.00 | 11.76 | +4.5 |
| **NIX** | Nonverbal Intelligence Index | OIO, WHM | 0.89 | 4.97 | 7.04 | 13.79 | +3.0 |
| **CIX** | Composite Intelligence Index | GWH, VRZ, OIO, WHM | 0.95 | 3.35 | 4.74 | 9.30 | +4.0 |
| **CMX** | Composite Memory Index | VRM, NVM | 0.90 | 4.74 | 6.71 | 13.15 | +2.5 |
| **SPI** | Speeded Processing Index | SPS, SSS | 0.88 | 5.20 | 7.35 | 14.40 | +1.5 |
| **TVB** | Total Verbal Battery Index | GWH, VRZ, VRM | 0.93 | 3.97 | 5.61 | 11.00 | +3.5 |
| **TNB** | Total Nonverbal Battery Index | OIO, WHM, NVM | 0.91 | 4.50 | 6.36 | 12.47 | +2.5 |
| **TTB** | Total Test Battery Index | Seluruh 8 Subtes | 0.96 | 3.00 | 4.24 | 8.32 | +3.5 |

---

## 3. Cara Menjalankan & Menggunakan Artefak

### A. Python CLI Tool (`reliable_change_evaluator.py`)

Engine CLI dibangun **hanya menggunakan pustaka standar Python (Python Standard Library)** tanpa modul eksternal:

```bash
# Masuk ke direktori artefak
cd /home/antigravity/RafaGhassan/psych-learning-lab/days/day-16-pm-reliable-change-evaluator

# Berikan izin eksekusi jika belum
chmod +x reliable_change_evaluator.py

# 1. Menampilkan opsi bantuan lengkap
python3 reliable_change_evaluator.py --help

# 2. Menjalankan Demo Lengkap (PAR 2026 Sample Report & AI Benchmark Suite)
python3 reliable_change_evaluator.py demo

# 3. Evaluasi Asesmen Ulang RIAS-2 NU Lengkap (8 Indeks)
python3 reliable_change_evaluator.py rias2 --client "Murid-A (Gifted Eval)" --interval 6mo

# 4. Evaluasi 1 Indeks Spesifik (Contoh: Kenaikan CIX 99 -> 112)
python3 reliable_change_evaluator.py rias2 --index CIX --t1 99 --t2 112 --interval 6mo

# 5. Evaluasi 1 Benchmark Model AI (Contoh: MMLU-Pro Rollback Panic Check)
python3 reliable_change_evaluator.py ai-benchmark --name "MMLU-Pro" --base 0.6540 --cand 0.6475 --n 12000 --seed-var 0.000005

# 6. Kalkulator Murni Koreksi Efek Latihan Chelune (1993)
python3 reliable_change_evaluator.py chelune --t1 97 --t2 111 --rxx 0.92 --practice 4.5

# 7. Dekomposisi True Score Kelley & Regresi ke Rerata (RTM)
python3 reliable_change_evaluator.py rtm --score 76 --rxx 0.95 --mean 100
```

### B. Menjalankan Unit Test Suite (`test_reliable_change_evaluator.py`)

Suite pengujian otomatis memverifikasi 9 test case presisi analitis:

```bash
python3 test_reliable_change_evaluator.py
```
*Output terverifikasi: 9 tests passed dalam ~0.002 detik (100% OK).*

### C. Menggunakan Interactive Web Simulator (`index.html`)

Simulator web dibangun secara mandiri (*standalone single-file*, tanpa bundler, tanpa node_modules, responsive dark/light mode):

1. Buka file [`index.html`](./index.html) langsung di peramban web modern.
2. **Fitur Mode 1: Asesmen Longitudinal RIAS-2 NU**
   - Pilih preset skenario: *PAR 2026 Sample Case*, *Chelune VIX Effect*, *Post-TBI Recovery*, atau *CMX Ceiling*.
   - Ubah slider interval tes ulang (3 bulan, 6 bulan, 12 bulan) dan amati bagaimana nilai $Z_{adj}$ bergeser secara dinamis.
   - Canvas grafik interaktif secara otomatis merender kurva lonceng normal (PDF) dan menempatkan posisi nilai Z terhadap ambang kritis $\pm 1.96$ dan $\pm 2.58$.
3. **Fitur Mode 2: Audit Regresi Benchmark AI (CI/CD MLOps)**
   - Masukkan akurasi baseline, kandidat, ukuran dataset $N$, dan varians seed.
   - Lihat bagaimana kalkulator otomatis mendeteksi kebisingan binomial dan mencegah rollback darurat yang sia-sia.
   - Amati alarm *Digital Practice Effect* saat terjadi eksploitasi prompt formatting regex.
   - Klik tombol **"Salin Ringkasan Audit"** untuk menyalin rekapitulasi ke clipboard.

---

## 4. Koneksi ke AI & Agentic Systems

Penerapan prinsip psikometri kognitif ini secara langsung menyelesaikan problem fundamental dalam siklus pengembangan AI dan evaluasi agen otonom:

### 1. Two-Tier Statistical Gating pada Pipeline CI/CD MLOps
Banyak organisasi membuang puluhan ribu dolar untuk menjalankan evaluasi berbasis manusia atau *LLM-as-a-Judge* (misal: GPT-4o / Claude 3.5 Sonnet) untuk setiap *Pull Request* model baru. Dengan mengadopsi gerbang statistik RCI:
- **Tier 1 (Automated Benchmark Battery):** Evaluasi cepat berbasis metrik terprogram (MMLU-Pro, GSM8K, IFEval). Hitung $AI\text{-}RCI$.
  - Jika $|Z| < 1.96$ ($ns$): Tetapkan status `HOLD_INCONCLUSIVE`. Model tidak mengalami peningkatan maupun degradasi signifikan. Tolak eksekusi Tier 2 untuk **menghemat 70–80% biaya komputasi evaluasi**.
  - Jika $Z \le -1.96$ ($p < .05$): `AUTO_REJECT` di tingkat commit CI/CD sebelum merge.
  - Jika $Z \ge +1.96$ ($p < .05$): `AUTO_PROMOTE` ke evaluasi mendalam Tier 2.

### 2. Mitigasi "Prompt Practice Effect" & Goodhart's Law
Ketika arsitektur agen ditambahi prompt chaining yang rumit, agen sering tampak lebih pintar pada benchmark tertentu karena format parsing jawaban lebih rapi (*cue exploitation*). Ini adalah analogi digital dari seorang siswa yang menghafal format petunjuk subtes verbal. Sistem auditor ini mewajibkan uji transfer lintas-baterai (*cross-battery generalization*): kenaikan sejati faktor penalaran agen ($g$ AI) wajib terdistribusi secara positif di semua domain penalaran independen (*Spearman's positive manifold*).

---

## 5. Catatan Proses & Refleksi

Mengerjakan Day 16 slot sore ini melengkapi wawasan teoritis dari sesi pagi dengan alat komputasi yang konkret dan dapat langsung diuji. 

Salah satu momen paling menarik saat menulis engine ini adalah ketika memprogram **Dekomposisi RTM Kelley** dan **Koreksi Latihan Chelune**. Seringkali di dunia rekayasa perangkat lunak maupun psikologi terapan, kita terburu-buru merayakan kenaikan angka atau panik terhadap penurunan angka mentah. Membangun alat ini mengingatkan saya kembali bahwa **angka tanpa standar error adalah ilusi, dan angka tanpa koreksi bias latihan adalah jebakan**.

Metode psikometri yang dikembangkan oleh Jacobson, Truax, Chelune, Reynolds, dan Kamphaus ternyata menyediakan fondasi ilmiah yang sangat matang untuk mengatasi krisis reliabilitas evaluasi model kecerdasan buatan saat ini.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 🐦 Draft Post X (Twitter)
> 🧠 Sering panik saat skor benchmark LLM turun -0.65% pasca fine-tuning? Atau buru-buru selebrasi saat akurasi GSM8K naik drastis?
> 
> Hati-hati terjebak "Face-Value Delta Fallacy"!
> 
> Hari ini di Day 16 (18:00 WIB) Psych Learning Lab, saya merilis **Reliable Change Evaluator & AI CI/CD Gating Suite** berbasis standar psikometri RIAS-2 NU (PAR, 2026) & Jacobson-Truax RCI:
> 
> 1️⃣ Menghitung Standard Error of Difference ($SE_{diff}$) & ambang MDC 95%.
> 2️⃣ Koreksi Efek Latihan Chelune (1993): Membuktikan kenapa lonjakan VIX +14 poin bisa runtuh jadi 'ns' (tidak signifikan) pasca retest 6 bulan.
> 3️⃣ Detektor Digital Practice Effect: Membongkar tipuan prompt overfitting yang cuma jago di 1 benchmark tapi jeblok di generalisasi.
> 4️⃣ Interactive Single-File HTML Simulator dengan visualisasi normal bell curve interaktif!
> 
> Zero dependencies, 100% Python stdlib + HTML/JS offline.
> 
> 🔗 Repo & Code: https://github.com/RafaGhassan/psych-learning-lab
> 
> #BuildInPublic #Psychology #AIEval #MLOps #Psychometrics #MachineLearning

---

### 📸 Draft 3-Slide Instagram Story

- **Slide 1 (Hook / Fenomena):**
  - *Visual:* Tangkapan layar tabel resmi PARiConnect RIAS-2 NU: CIX naik 13 poin ($p < .01$), tapi NIX naik 7 poin ($ns$).
  - *Teks:* "Kenapa skor naik +7 poin dibilang NGGAK SIGNIFIKAN, tapi naik +13 poin dibilang SANGAT SIGNIFIKAN? 🤯 Selamat datang di hukum psikometri: Composite Reliability Buffering!"

- **Slide 2 (Inti Solusi / Sains):**
  - *Visual:* Cuplikan kalkulator CLI `reliable_change_evaluator.py` & grafik kurva normal di `index.html`.
  - *Teks:* "Setiap instrumen tes punya Standard Error of Difference ($SE_{diff}$). Ditambah lagi ada Efek Latihan (Practice Effect) & Regresi ke Rerata (Kelley RTM). Jangan telan mentah selisih skor—baik pada tes IQ manusia maupun benchmark AI MLOps!"

- **Slide 3 (Deliverables & Call to Action):**
  - *Visual:* Tampilan antarmuka interaktif simulator HTML (Tab 1 & Tab 2).
  - *Teks:* "Day 16 PM: Engine CLI Python stdlib + Web Simulator interaktif sudah rilis di GitHub `RafaGhassan/psych-learning-lab`. Lengkap dengan unit tests presisi tinggi! 🚀"
</details>
