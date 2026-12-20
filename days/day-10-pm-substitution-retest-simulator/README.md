# Day 10 (18:00) — Cross-Battery Subtest Substitution & Retest Bias Simulator

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) · **Artefak Praktis:** [`index.html`](./index.html), [`substitution_retest_simulator.py`](./substitution_retest_simulator.py), [`test_substitution_retest_simulator.py`](./test_substitution_retest_simulator.py), [`agent_retest_guardrails.json`](./agent_retest_guardrails.json)

---

## 1. Apa yang Dibangun & Masalah Praktis yang Diselesaikan

Dalam asesmen psikologis klinis dan psikoedukasi, psikolog sering memulai evaluasi dengan instrumen skrining kognitif ringkas seperti **KBIT-2 Revised** (Kaufman & Kaufman, 2022) yang memakan waktu 20 menit. Ketika kebutuhan diagnostik lebih mendalam menuntut administrasi baterai komprehensif skala penuh seperti **KABC-II NU** (*Kaufman Assessment Battery for Children, Second Edition Normative Update*), muncul dilema:
1. **Beban Waktu & Kelelahan Partisipan:** Mengadministrasikan ulang seluruh subtes dari awal menambah beban waktu 15–20 menit yang menguras atensi, *rapport*, dan motivasi anak.
2. **Kontaminasi Efek Tes-Ulang (*Practice Effects*):** Mengulang tugas verbal yang sama dalam selang waktu singkat menyebabkan lonjakan skor palsu akibat pembelajaran prosedural (*procedural learning*) dan pengingatan butir soal.
3. **Distorsi Non-Linier *"The Rich Get Richer"* (Rapport et al., 1997):** Efek tes-ulang tidak terdistribusi merata; peserta dengan kemampuan kognitif awal tinggi (*high baseline IQ*) memperoleh lonjakan skor tes-ulang yang jauh lebih masif dibanding peserta berkemampuan rendah, memperlebar jurang performa secara artifisial.
4. **Analogi Kritis pada Evaluasi AI Agent:** Fenomena ini identik dengan evaluasi model bahasa besar (LLM): mengevaluasi model pada *benchmark proxy* ringkas (misal MMLU 5-shot subset) yang terdistorsi oleh kebocoran data (*contamination leakage*), di mana model penalaran tinggi (*Frontier models*) mengeksploitasi bocoran secara eksponensial lebih agresif dibanding SLM kecil.

Untuk mengatasi dilema ini, kami membangun **Cross-Battery Subtest Substitution & Retest Bias Simulator**, sebuah suite instrumen interaktif dan CLI berbasis standar resmi **Pearson (2022)** dan riset seminal **Rapport et al. (1997)**.

```mermaid
flowchart TD
    subgraph Input["Input Asesmen / Evaluasi"]
        KBIT["KBIT-2 Revised<br/>(VK: Verbal Knowledge, RI: Riddles)"]
        Interval["Jeda Waktu (Hari)"]
        Tier["Baseline Ability / Model Tier"]
    end

    subgraph Engine["Simulator & Engine Auditor"]
        SubstCalc["Substitusi Paralel Pearson (2022)<br/>Derived Knowledge/Gc & FCI"]
        RapportEngine["Model Rapport (1997)<br/>'The Rich Get Richer' Non-Linear Practice Effect"]
        Buffering["Composite Buffering Engine<br/>100% Varians Domain vs 20% Varians FCI"]
        Temporal["Audit Validitas Temporal<br/>Threshold > 180 Hari & Regresi RTM"]
    end

    subgraph Output["Output & Rekomendasi"]
        HTML["Interactive Single-File Simulator (index.html)"]
        CLI["Python CLI stdlib (substitution_retest_simulator.py)"]
        Guardrail["JSON Schema Guardrails (agent_retest_guardrails.json)"]
    end

    Input --> Engine
    Engine --> Output
```

---

## 2. Cara Menjalankan & Menggunakan Artefak

### A. Simulator Interaktif Single-File (`index.html`)
Simulator HTML ini sepenuhnya *self-contained* (tanpa dependensi eksternal, tanpa CDN, tanpa *build step*).
1. Buka file [`index.html`](./index.html) langsung di peramban web modern manapun (*browser*).
2. **Mode Psikometri Klinis:**
   - Geser *slider* subtes *Verbal Knowledge* dan *Riddles* KBIT-2.
   - Atur jeda hari pengujian (0 hingga 240 hari).
   - Amati pergeseran kurva non-linier *The Rich Get Richer*, rasio peredaman komposit (*Composite Buffering Ratio*), dan perubahan status putusan klinis (*Optimal*, *Warning*, atau *Expired Reject*).
3. **Mode AI Benchmark Auditor:**
   - Pilih *Model Tier* (Frontier, High-Tier, Mid-Tier, Small-SLM).
   - Atur tingkat kebocoran data uji (*Contamination Leak* 0–100%).
   - Amati bagaimana *Frontier model* mengalami lonjakan artifisial masif (+20–35%), dan bagaimana *Multi-Domain Agent Composite Index* meredam distorsi tersebut.
4. Klik tombol **"📋 Salin Ringkasan Audit"** atau **"💾 Unduh JSON"** untuk mengekspor laporan.

### B. Python CLI Mini-Tool (`substitution_retest_simulator.py`)
Menggunakan 100% Python Standard Library, tanpa instalasi *third-party package*.

```bash
# 1. Menampilkan menu bantuan lengkap
python3 days/day-10-pm-substitution-retest-simulator/substitution_retest_simulator.py --help

# 2. Menjalankan audit klinis lengkap (KBIT-2 ke KABC-II NU)
python3 days/day-10-pm-substitution-retest-simulator/substitution_retest_simulator.py \
  --mode clinical \
  --subtest-vk 14 \
  --subtest-ri 15 \
  --interval-days 3.5

# 3. Menjalankan audit kebocoran benchmark AI
python3 days/day-10-pm-substitution-retest-simulator/substitution_retest_simulator.py \
  --mode ai-eval \
  --model-name "Claude-3.5-Sonnet" \
  --model-tier Frontier \
  --proxy-score 88.0 \
  --leakage-rate 0.20

# 4. Menjalankan simulasi Monte Carlo untuk mereproduksi Tabel 1.3 Pearson (2022)
python3 days/day-10-pm-substitution-retest-simulator/substitution_retest_simulator.py \
  --mode simulate \
  --sim-sample-size 1000

# 5. Menjalankan seluruh mode sekaligus dengan keluaran JSON murni
python3 days/day-10-pm-substitution-retest-simulator/substitution_retest_simulator.py \
  --mode both --json
```

### C. Menjalankan Unit Tests
```bash
python3 days/day-10-pm-substitution-retest-simulator/test_substitution_retest_simulator.py
```
*Hasil: 9 unit tests tervalidasi sukses (100% passed).*

---

## 3. Landasan Matematis & Bukti Empiris

### A. Model Efek Tes-Ulang *"The Rich Get Richer"* (Rapport et al., 1997)
Rapport et al. (1997) membuktikan bahwa keuntungan pengujian ulang berbanding lurus dengan kapasitas kognitif awal subjek:

$$\text{Practice Gain} = \left(\text{Base Gain} \times \left(1 + \beta \cdot \frac{\text{Baseline IQ} - 100}{15}\right)\right) \times e^{-\frac{t}{\tau}}$$

- Subjek dengan $IQ = 130$ ($z = +2.0$) memiliki *Amplifier* $\approx 2.16\times$, memicu lonjakan skor tes-ulang hingga $+9.7$ poin pada interval singkat.
- Subjek dengan $IQ = 70$ ($z = -2.0$) memiliki *Amplifier* $\approx 0.15\times$, sehingga nyaris tidak memperoleh keuntungan prosedural ($+0.7$ poin).
- Akibatnya, pengujian ulang langsung memperlebar kesenjangan performa kelompok secara artifisial (*widening disparity artifact*).

### B. Mekanisme Peredaman Galat Komposit (*Composite Buffering Effect*)
Pada studi Pearson (2022; $N=99$), toleransi perbedaan skor substitusi vs tes langsung adalah sebagai berikut:

| Komposit / Indeks | Bobot Subtes Substitusi | Selisih $\le \pm 3$ Poin | Selisih $\le \pm 5$ Poin | Selisih $\le \pm 7$ Poin |
| :--- | :---: | :---: | :---: | :---: |
| **Knowledge / Gc** (Domain Tunggal) | **$100\%$** | $35{,}4\%$ | $55{,}6\%$ | $65{,}7\%$ |
| **FCI Global Battery** (10 Subtes) | **$20\%$** | **$79{,}0\%$** | **$95{,}2\%$** | **$100{,}0\%$** |

Mengapa FCI sangat tahan banting ($95{,}2\%$ kasus berada dalam batas ketat $\le \pm 5$ poin)?
1. **Dekomposisi Bobot Varians:** Varians subtes substitusi hanya berkontribusi $20\%$ pada FCI usia 7–18 tahun.
2. **Error Canceling (CTT):** Galat acak pengukuran ($SEM$) dari 4 skala lainnya ($Gsm, Gv, Glr, Gf$) saling meniadakan saat diagregasi, mendongkrak reliabilitas komposit hingga $r_{xx} = 0{,}97$.

---

## 4. Koneksi ke AI & Agentic Systems

```mermaid
graph LR
    subgraph HumanPsychometrics["Psikometri Manusia (Pearson, 2022)"]
        H1["Skrining Ringkas (KBIT-2 20 Menit)"]
        H2["Baterai Komprehensif (KABC-II NU)"]
        H3["Efek Tes-Ulang & Memorization"]
        H4["The Rich Get Richer (Rapport 1997)"]
        H5["FCI Composite Buffering (20% Bobot)"]
    end

    subgraph AIAgentSystems["Evaluasi AI & Agentic Systems"]
        A1["Proxy Benchmark Cepat (MMLU-mini, HumanEval-lite)"]
        A2["Full Agentic Suite (SWE-bench, GAIA, OSWorld)"]
        A3["Contamination Leakage di Pre-training"]
        A4["The Rich Model Gets Richer (Frontier Reasoning Spike)"]
        A5["Multi-Domain Agent Composite Index"]
    end

    H1 <==> A1
    H2 <==> A2
    H3 <==> A3
    H4 <==> A4
    H5 <==> A5
```

1. **Proxy Benchmark Substitution & Contamination Leakage:**
   Banyak pengembang AI menggantikan evaluasi agen komprehensif yang mahal (misal SWE-bench yang membutuhkan eksekusi lingkungan berjam-jam) dengan *proxy benchmark* cepat (misal subset MMLU atau GSM8k). Jika butir soal *proxy* ini bocor ke dalam data *pre-training* atau *fine-tuning*, hasil evaluasi menjadi tidak valid.
2. **"The Rich Model Gets Richer" dalam AI:**
   Model Frontier (seperti GPT-4o atau Claude 3.5 Sonnet) memiliki kapasitas penalaran dan representasi asosiatif tinggi, sehingga mampu mengeksploitasi petunjuk butir bocoran secara sangat agresif (mengalami lonjakan skor $+25–35\%$). Sebaliknya, model kecil (SLM 1B–3B) sering gagal memanfaatkan pola bocoran karena keterbatasan *reasoning context*. Mengukur kemajuan semata-mata dari *proxy* bocor akan memberikan ilusi bahwa model besar melompat jauh secara intelegensi, padahal itu murni artefak hafalan n-gram.
3. **Peredaman Komposit Evaluasi Agen (*Agentic Composite Buffering*):**
   Sama seperti FCI yang menyebarkan bobot ke 5 ranah CHC independen, evaluasi agen AI yang tangguh harus menggabungkan metrik *multi-domain* orthogonal:
   $$\text{Agent Composite} = 0{,}20(\text{Code}) + 0{,}20(\text{Tool Call}) + 0{,}20(\text{Multiturn Plan}) + 0{,}20(\text{Math}) + 0{,}20(\text{Safety})$$
   Jika salah satu benchmark *proxy* mengalami kebocoran atau *noise*, skor agregat komposit tetap stabil dan terlindungi hingga rasio $5\times$.

---

## 5. Catatan Proses & Refleksi

- **Integrasi Teori ke Kode:** Mengimplementasikan temuan Pearson (2022) bersama fungsi non-linier Rapport et al. (1997) memperlihatkan betapa berbahayanya pengujian ulang tanpa kontrol efek tes-ulang. Keputusan klinis untuk mensubstitusikan subtes terbukti jauh lebih aman dan hemat waktu dibanding memaksakan pengujian ulang.
- **Pentingnya Dual-Mode:** Membangun simulator dengan dua lensa (psikometri klinis anak dan rekayasa evaluasi AI) menjembatani sains perilaku klasik dengan tantangan kontemporer *AI Safety & Model Benchmarking*.
- **Desain Bebas Dependensi:** Mengembangkan simulator visual murni dengan HTML5 Canvas dan script Python Standard Library memastikan artefak ini dapat diaudit, dijalankan di lingkungan *air-gapped*, dan bertahan jangka panjang tanpa risiko keusangan dependensi.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 🐦 Draft X (Twitter) Post
> Hari ke-10 di Psych Learning Lab: Membangun **Cross-Battery Subtest Substitution & Retest Bias Simulator** 🧠💻
> 
> Pernah dengar fenomena psikometri *"The Rich Get Richer"* (Rapport et al., 1997)?
> Saat tes kognitif diulang dalam interval singkat, orang dengan IQ tinggi mendapat lonjakan skor tes-ulang jauh lebih masif dibanding orang dengan IQ rata-rata karena kapasitas metakognitif mereka mengeksploitasi struktur tugas.
> 
> Menariknya, hal ini 100% identik dengan evaluasi AI! Model Frontier (GPT-4o/Claude) yang terkena kebocoran benchmark mengalami lonjakan skor artifisial masif dibanding model kecil.
> 
> Solusinya? Protokol substitusi subtes paralel Pearson (2022) & Composite Error Buffering (meredam distorsi hingga 5x lipat).
> 
> Cek simulator interaktif & CLI tool open-source kami di: https://github.com/RafaGhassan/psych-learning-lab
> 
> #Psychometrics #CognitiveAssessment #LLMEval #BuildInPublic #AIAlignment

### 📸 Draft Instagram Story (3 Slide)
- **Slide 1 (Hook - Visual Masalah):**
  - *Teks:* "Kenapa menguji ulang tes kognitif bisa merusak diagnosis? Dan apa hubungannya dengan evaluasi model AI?"
  - *Sticker/Visual:* Tangkapan layar grafik perbandingan lonjakan skor *The Rich Get Richer*.
- **Slide 2 (Solusi Psikometri & Sains):**
  - *Teks:* "Protokol Pearson (2022) memungkinkan substitusi subtes KBIT-2 Revised ke KABC-II NU. Hemat waktu 20 menit, cegah anak kelelahan, dan manfaatkan *Composite Buffering Effect* yang membuat skor stabil 95.2%!"
  - *Sticker:* "Sains Perilaku + Matematika CTT".
- **Slide 3 (Showcase Artefak & Ajakan):**
  - *Teks:* "Day 10 PM sudah live! Dilengkapi simulator interaktif single-file HTML & CLI Python murni untuk mengaudit bias retest dan kebocoran benchmark AI. Link di bio!"
  - *Sticker Link:* `github.com/RafaGhassan/psych-learning-lab`.

</details>
