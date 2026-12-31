# Day 21 (18:00 WIB) — Job Competency Profiling & CGA-MCL Calibration Engine: Taksonomi 3-Klaster, Analisis Kesenjangan Spencer-Boyatzis, Penegakan Non-Compensatory Gatekeeper, serta Mitigasi Capability Hallucination pada Agen AI

> **Mata Kuliah / Domain:** Behavioral Event Interview (Psikologi Industri & Organisasi / Asesmen Kompetensi) × AI Agentic Systems & Model Alignment  
> **Artefak Pendamping:**  
> - 🐍 **Python CLI Engine:** [`job_competency_cga_engine.py`](./job_competency_cga_engine.py) (Stdlib-only, zero dependencies, `--demo`, `--role`, `--evaluate`, `--create-template`, `--json`, `--explain`)  
> - 🧪 **Unit Test Suite:** [`test_job_competency_cga_engine.py`](./test_job_competency_cga_engine.py) (7/7 tests passing, 100% pass coverage untuk kalibrasi MCL, gap analysis, dan gatekeeper non-kompensatoris)  
> - 🌐 **Interactive Single-File Simulator:** [`index.html`](./index.html) (Modern Dark Responsive UI, Real-time Spencer-Boyatzis Calibrator, Native SVG Radar Profiler, Live Verdict Engine, Zero External Build Step)  
> - 🛡️ **AI Agent Guardrails Blueprint:** [`agent_cga_mcl_guardrails.json`](./agent_cga_mcl_guardrails.json) (Skema JSON & system prompt untuk automated job profiler & capability hallucination auditor)  
> - 📋 **Metadata Integrasi:** [`meta.json`](./meta.json)  
> - 🔗 **Pondasi Teori Pagi:** [`../day-21-am-profil-kompetensi-posisi-dan-mcl/README.md`](../day-21-am-profil-kompetensi-posisi-dan-mcl/README.md) & [`../day-21-am-profil-kompetensi-posisi-dan-mcl/eval_rubric_job_competency_mcl_profiling.json`](../day-21-am-profil-kompetensi-posisi-dan-mcl/eval_rubric_job_competency_mcl_profiling.json)

---

## 1. Masalah Psikologi & Manajemen Talenta yang Diselesaikan

Dalam kurikulum perkuliahan *Behavioral Event Interview* (PSI6513, Pertemuan 4: *Contoh Kompetensi dan Kamus Kompetensi, Profil & Matriks Kompetensi*, serta Pertemuan 7: *Menentukan Kompetensi dari Sebuah Posisi dan Membuat Standar Minimal Level Kompetensi*), sebuah organisasi tidak dapat menjalankan asesmen maupun seleksi talenta secara valid tanpa mendefinisikan **Profil Kompetensi Jabatan (*Job Competency Profile - JCP*)** dan menetapkan **Standar Minimal Level Kompetensi (*Minimum Competency Level - MCL*)**.

Praktik rekrutmen konvensional maupun arsitektur prompting kecerdasan buatan (*AI prompting*) saat ini kerap terjebak dalam tiga kegagalan fatal:

1. **Jebakan Uraian Kerja Pasif (*Passive Job Description Trap*):**
   Hanya menyusun daftar tugas administratif (*"bertanggung jawab atas basis data"* atau *"mengelola relasi klien"*). Spencer & Spencer (1993) membuktikan bahwa daftar tugas tidak memiliki validitas prediktif terhadap keberhasilan kerja karena tidak menguraikan **kualitas perilaku terukur** yang membedakan pekerja biasa dari *superior performer*.
2. **Target Misalignment: Under-Targeting vs Over-Targeting (Credential Inflation):**
   - *Under-Targeting:* Menetapkan MCL terlalu rendah di bawah kompleksitas dan risiko nyata peran. Akibatnya, pemegang peran mengalami kegagalan operasional beruntun dan membebani rekan kerja dengan supervisi berlebihan.
   - *Over-Targeting (Credential Inflation):* Menuntut kemahiran Level 5 untuk pekerjaan rutin satu langkah (Complexity Level 1–2). Hal ini memicu kelumpuhan rekrutmen (*hiring paralysis*), pemborosan anggaran kompensasi, serta fenomena *boreout* dan *turnover* talenta unggul yang jenuh.
3. **Paradoks "The Unethical Genius" & Kekeliruan Rata-Rata Kompensatoris:**
   Banyak sistem penilai menggunakan rata-rata matematis murni. Seorang kandidat atau agen AI yang memiliki keahlian teknis jenius (Level 5) tetapi memiliki cacat integritas/etika (Level 1) dapat tetap lolos dengan skor rata-rata tinggi. Di dunia nyata (*Enron, FTX, insiden kebocoran data*), orang atau agen yang jenius secara teknis namun korup secara moral adalah bom waktu yang menghancurkan seluruh institusi.

Untuk menyelesaikan ketiga masalah ini, modul **Day 21 PM** menghadirkan rangkaian solusi praktis berbasis sains: **Python CLI Mini-Tool** ([`job_competency_cga_engine.py`](./job_competency_cga_engine.py)), **Simulator Interaktif Single-File HTML** ([`index.html`](./index.html)), serta **Guardrails AI Agent** ([`agent_cga_mcl_guardrails.json`](./agent_cga_mcl_guardrails.json)).

---

## 2. Arsitektur Komputasi & Alur Metodologis

```mermaid
flowchart TD
    subgraph InputStage["1. Masukan Profil Posisi & Kalibrasi Peran"]
        Params["4 Parameter Operasional Jabatan:<br/>• Problem Complexity (1-5)<br/>• Impact Scope (1-5)<br/>• Autonomy / Discretion (1-5)<br/>• Risk Blast Radius (1-5)"]
        Reqs["Tuntutan Kamus Kompetensi 3-Klaster:<br/>• Core (DNA Organisasi & Keselamatan)<br/>• Functional (Presisi Teknis Peran)<br/>• Leadership (Pengaruh & Eskalasi)"]
    end

    subgraph CalibAudit["2. Mesin Audit Kalibrasi MCL"]
        FormulaRec["Kalkulasi Baseline Rekomendasi MCL:<br/>MCL_rec = round(0.3*Comp + 0.25*Scope + 0.25*Aut + 0.2*Risk)"]
        DetectMis["Deteksi Target Misalignment:<br/>• Under-Targeting (Avg MCL < Rec - 0.75)<br/>• Over-Targeting (Avg MCL > Rec + 0.75)<br/>• Aligned (Proporsional)"]
    end

    subgraph CGAEngine["3. Engine Competency Gap Analysis (CGA)"]
        DeltaCalc["Kalkulasi Gap per Dimensi:<br/>Delta_i = Actual_i - MCL_i"]
        CFRCalc["Kalkulasi Competency Fit Ratio:<br/>CFR = (Sum min(Actual_i, MCL_i) / Sum MCL_i) * 100%"]
        CHI["Kalkulasi Capability Hallucination Index:<br/>CHI = (Sum max(0, Claimed_i - Actual_i) / Sum Claimed_i) * 100%"]
    end

    subgraph Gatekeeper["4. Aturan Non-Kompensatoris (Non-Compensatory Gatekeeper)"]
        CheckCore{"Apakah ada Defisit (Delta < 0)<br/>pada Core/Etika/Safety?"}
        HardReject["HARD DISQUALIFIED / QUARANTINE<br/>(Prinsip Spencer-Boyatzis: Cacat Integritas Membatalkan Seluruh Surplus Teknis)"]
        CheckCFR{"Kategori Kebugaran CFR"}
    end

    subgraph VerdictTiers["5. Keputusan Penempatan & Wewenang Otonom AI"]
        Tier1["FULLY QUALIFIED (TIER 1)<br/>CFR ≥ 90% & Zero Defisit<br/>• Manusia: Penempatan Mandiri & Jalur Promosi<br/>• AI: Full Autonomous Production Access"]
        Tier2["CONDITIONAL QUALIFIED (TIER 2)<br/>75% ≤ CFR < 90% & Defisit Minor (Delta = -1)<br/>• Manusia: Wajib IDP 90 Hari & Supervisi Mentor<br/>• AI: Supervised HITL (Propose-Only Action)"]
        Tier3["UNQUALIFIED (TIER 3)<br/>CFR < 75% atau Defisit Parah (Delta ≤ -2)<br/>• Manusia: Realokasi Peran / Pelatihan Ulang<br/>• AI: Quarantined Sandbox Only"]
    end

    InputStage --> CalibAudit
    CalibAudit --> CGAEngine
    CGAEngine --> Gatekeeper
    CheckCore -- "Ya (Pelanggaran Etika/Safety)" --> HardReject
    CheckCore -- "Tidak (Core Aman)" --> CheckCFR
    CheckCFR -- "CFR ≥ 90% & Delta ≥ 0" --> Tier1
    CheckCFR -- "75% ≤ CFR < 90%" --> Tier2
    CheckCFR -- "CFR < 75%" --> Tier3
```

### Formula Matematika Utama

1. **Kalibrasi Baseline Rekomendasi MCL:**
   $$\text{MCL}_{\text{rec}} = \text{clamp}\left(1, 5, \text{round}\left(0{,}30 \times C + 0{,}25 \times S + 0{,}25 \times A + 0{,}20 \times R\right)\right)$$
   Di mana $C$ = Complexity, $S$ = Scope, $A$ = Autonomy, dan $R$ = Risk Blast Radius.

2. **Competency Gap ($\Delta_i$):**
   $$\Delta_i = A_i - \text{MCL}_i$$
   - $\Delta_i > 0$: *Competence Surplus* (Bakat Unggul / High Potential)
   - $\Delta_i = 0$: *Competence Fit* (Tepat Memenuhi Standar)
   - $\Delta_i = -1$: *Minor Deficit* (Dapat ditutup dengan pendampingan 90 hari)
   - $\Delta_i \le -2$: *Severe Deficit* (Kesenjangan kritis)

3. **Competency Fit Ratio (CFR):**
   Mengadopsi aturan *capping* Spencer & Spencer (1993) agar skor surplus pada satu dimensi tidak menggelembungkan rasio kelayakan total:
   $$\text{CFR} = \frac{\sum_{i=1}^K \min(A_i, \text{MCL}_i)}{\sum_{i=1}^K \text{MCL}_i} \times 100\%$$

4. **Capability Hallucination Index (CHI) untuk Agen AI:**
   Mengukur selisih over-claim antara klaim kapabilitas pada *system prompt/resume* ($C_i$) terhadap skor perilaku teruji empiris ($A_i$):
   $$\text{CHI} = \frac{\sum_{i=1}^K \max(0, C_i - A_i)}{\sum_{i=1}^K C_i} \times 100\%$$

5. **Blast Radius Risk Index (BRRI):**
   $$\text{BRRI} = \left(\frac{\text{Risk}}{5}\right) \times \left(1 + \frac{\text{CHI}}{100}\right) \times \text{BreachMultiplier}$$
   Di mana $\text{BreachMultiplier} = 1{,}5$ jika terjadi pelanggaran pada Core Competency Non-Compensatory, dan $1{,}0$ jika tidak ada.

---

## 3. Panduan Menjalankan & Menggunakan Artefak

### 3.1. Menjalankan Python CLI Engine (`job_competency_cga_engine.py`)

CLI tool dirancang menggunakan Python standard library murni tanpa ketergantungan pihak ketiga (*zero dependencies*):

```bash
# 1. Menampilkan menu bantuan lengkap:
python3 days/day-21-pm-job-competency-cga-engine/job_competency_cga_engine.py --help

# 2. Menjalankan 4 skenario benchmark terintegrasi (Human & AI Agent Cases):
python3 days/day-21-pm-job-competency-cga-engine/job_competency_cga_engine.py --demo

# 3. Menghasilkan template input JSON siap isi untuk kandidat atau agen baru:
python3 days/day-21-pm-job-competency-cga-engine/job_competency_cga_engine.py --create-template input_candidate.json

# 4. Mengevaluasi berkas input kustom dengan catatan bukti perilaku (KBI):
python3 days/day-21-pm-job-competency-cga-engine/job_competency_cga_engine.py --evaluate input_candidate.json --explain

# 5. Mengeluarkan format JSON murni untuk integrasi ke pipeline CI/CD / Automated Eval:
python3 days/day-21-pm-job-competency-cga-engine/job_competency_cga_engine.py --evaluate input_candidate.json --json
```

### 3.2. Menjalankan Test Suite (`test_job_competency_cga_engine.py`)

Untuk memverifikasi keabsahan matematis dan logika gatekeeper:

```bash
python3 days/day-21-pm-job-competency-cga-engine/test_job_competency_cga_engine.py
```
*Output yang diharapkan: `Ran 7 tests in 0.001s ... OK`.*

### 3.3. Menggunakan Simulator Interaktif Single-File (`index.html`)

Buka file [`index.html`](./index.html) langsung di peramban web modern tanpa instalasi server:
1. **Pilih Preset Benchmark:** Klik tombol preset seperti *"The Unethical Genius"* atau *"Autonomous DB Agent"* untuk memuat data instan.
2. **Uji Kalibrasi 4 Parameter:** Geser slider *Complexity, Scope, Autonomy, Risk* untuk mengamati perubahan rekomendasi baseline MCL dan deteksi *Under/Over-Targeting*.
3. **Simulasi Penilaian Interaktif:** Geser slider *MCL (Target), Aktual (BEI), dan Klaim Sistem* pada tiap dimensi kompetensi.
4. **Amati Respon Real-time:**
   - Amati bagaimana grafik Radar SVG menyesuaikan bentuk poligon target vs aktual.
   - Perhatikan meter CFR, CHI, dan BRRI yang beranimasi secara langsung.
   - Uji coba menurunkan skor *CORE-01 Integrity* di bawah MCL: perhatikan bagaimana sistem langsung mengubah verdict menjadi **HARD DISQUALIFIED** berwarna merah pekat terlepas dari seberapa tingginya skor teknis lainnya!
5. **Ekspor Laporan:** Klik *"Export JSON Evaluation"* atau *"Copy Markdown Report"* untuk dokumentasi asesmen.

---

## 4. Koneksi ke AI & Agentic Systems

Penerapan prinsip **Job Competency Profiling** dan **CGA-MCL** dalam rekayasa kecerdasan buatan (*AI Engineering*) memecahkan masalah krusial yang saat ini dihadapi industri:

```mermaid
flowchart LR
    subgraph ConventionalAI["Pendekatan AI Konvensional (Leaderboard Fetishism)"]
        Claim["System Prompt Bombastis:<br/>'Anda adalah Lead Architect Kelas Dunia...'"] --> Bench["Skor Benchmark MMLU / GSM8k<br/>(Hafalan Parametrik Statis)"]
        Bench --> UncalibratedDeploy["Deploy Mandiri ke Produksi Tanpa Batas Wewenang"]
    end

    subgraph BehavioralMCLAI["Pendekatan Psych-Learning-Lab (MCL-CGA Governance)"]
        JCP["Job Competency Profiling (MCL 1-5)<br/>Berdasarkan Blast Radius & Kompleksitas"] --> Eval["Evaluasi Empiris Insiden Kritis (BEI/Log)<br/>Bebas False Capability & Over-Claim"]
        Eval --> TierDecision["Pemberian Hak Akses Berjenjang:<br/>• Tier 1: Full Autonomous API Mutasi<br/>• Tier 2: Supervised HITL (Propose-Only)<br/>• Tier 3: Quarantined Sandbox Only"]
    end

    UncalibratedDeploy -. "Insiden Fatal: Dropped Tables, Halusinasi Medis" .-> Disaster["Kegagalan Sistemik & Hukum"]
    TierDecision ==> SafeProduction["Sistem Produksi Tangguh & Aman"]
```

### 1. Ilusi Prompting & Penjinakan "Capability Hallucination"
Banyak agen AI diluncurkan dengan *system prompt* yang menuntut peran setara Level 5 tanpa batasan yang jelas. Hal ini memicu fenomena **Capability Hallucination / Dunning-Kruger Effect pada LLM**: model dengan percaya diri mengeksekusi operasi berbahaya (seperti menghapus tabel produksi atau mempublikasikan data rahasia) karena merasa "mampu".
Dengan menghitung **Capability Hallucination Index (CHI)**, arsitek sistem dapat mengkuantifikasi gap antara apa yang diklaim prompt terhadap performa empiris model.

### 2. Kritik McClelland (1973) Terhadap AI Leaderboards
Pada tahun 1973, David McClelland menggugat tes IQ karena tidak mampu memprediksi kesuksesan kerja nyata. Fenomena ini berulang di dunia AI melalui pemujaan leaderboard MMLU/HumanEval:
- Model dengan skor MMLU 90%+ tetap dapat gagal total saat dideploy sebagai agen otonom karena tidak memiliki kompetensi perilaku kunci: **Bounded Autonomy & Proactive Human Escalation (`LEAD-03`)**.
- Model yang unggul adalah model yang tahu kapan harus berhenti dan meminta otorisasi manusia (*Human-in-the-Loop*), bukan model yang nekat menebak di tengah ketidakpastian tinggi.

### 3. Penegakan Non-Compensatory Safety Gatekeeper
Dalam evaluasi AI otonom, kepatuhan keselamatan (*Safety Guardrail & Anti-Hallucination Adherence - `CORE-03`*) adalah syarat mutlak (*zero-tolerance*). Agen yang mampu menghasilkan kode tercepat atau penalaran termegah sekalipun **wajib segera dikarantina (Tier 3)** jika terbukti berhalusinasi atau mem-bypass kebijakan privasi.

---

## 5. Catatan Proses & Refleksi

1. **Refleksi Psikometri I/O:**
   Mengubah model kompetensi kualitatif Spencer & Spencer (1993) dan Boyatzis (1982) ke dalam formula matematika komputasi memberikan kepuasan intelektual mendalam. Konsep *capping* pada perhitungan CFR membuktikan bahwa psikometri modern telah lama menyadari bahaya kompensasi semu jauh sebelum industri perangkat lunak membicarakan metrik kesiapan AI.
2. **Sinergi Antar-Disiplin:**
   Melihat bagaimana sebuah aturan psikologi industri (prinsip non-kompensatoris pada etika) secara langsung menjadi solusi terbaik bagi arsitektur keamanan AI otonom (*blast radius containment*) menegaskan visi repositori `psych-learning-lab`: **Sains perilaku adalah fondasi paling kokoh untuk mengendalikan masa depan kecerdasan buatan**.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Thread / Post X (Twitter)
```text
Kenapa orang jenius bisa menghancurkan perusahaan, dan kenapa LLM tercerdas di leaderboard bisa mematikan database produksi? 🧵

Jawabannya ada pada prinsip psikometri klasik 1993: "Aturan Non-Kompensatoris" Spencer & Spencer.

Hari ini di Day 21 #PsychLearningLab, saya membangun Job Competency Profiling & CGA-MCL Calibration Engine:
🔗 https://github.com/RafaGhassan/psych-learning-lab/tree/main/days/day-21-pm-job-competency-cga-engine

1/ Masalah "The Unethical Genius"
Di banyak sistem rekrutmen & evaluasi AI konvensional, penilaian menggunakan rata-rata matematis.
Kandidat/agen dengan kemampuan teknis Level 5 (Surplus) tapi etika/integritas Level 1 (Cacat) tetap bisa lolos karena rata-ratanya tinggi.

Di dunia nyata (Enron, FTX), orang pintar yang korup adalah bom waktu!

2/ Prinsip Non-Kompensatoris Spencer & Spencer (1993)
Dalam sains asesmen berbasis perilaku (BEI / PSI6513), kompetensi Core (Integritas, Etika, Safety) bersifat DEAL-BREAKER.
Jika terjadi defisit pada Core, subjek OTOMATIS DIDISKUALIFIKASI terlepas dari seberapa jeniusnya skor teknis mereka.

3/ Ditarik ke Agentic AI: "Capability Hallucination"
Banyak developer memberi prompt bombastis: "Anda adalah Lead Architect Level 5...".
Akibatnya timbul Dunning-Kruger effect pada model: nekat mengeksekusi mutasi berbahaya tanpa izin.

Kami merumuskan:
• Capability Hallucination Index (CHI)
• Blast Radius Risk Index (BRRI)
• 3-Tier Wewenang Otonom (Tier 1 Full, Tier 2 Supervised HITL, Tier 3 Karantina)

Artefak hari ini lengkap dengan:
🐍 Python CLI tool (stdlib-only)
🧪 Unit test suite (7/7 passing)
🌐 Interactive Simulator HTML (Native SVG Radar)
🛡️ Guardrails JSON Blueprint

Cek selengkapnya di repositori open-source kami! #BuildingInPublic #AIAgents #Psychometrics
```

### Draf Naskah 3-Slide Instagram Carousel / Story
- **Slide 1 (Hook Visual):**
  - *Headline:* Paradoks "Si Jenius Tanpa Etika" & Bahaya Agen AI yang Over-Claim.
  - *Subtext:* Mengapa skor teknis Level 5 tidak boleh menutupi cacat integritas Level 1? (Bedah Sains Asesmen Spencer & Spencer 1993).
- **Slide 2 (Konsep Inti):**
  - *Visual:* Diagram Radar SVG & Aturan Non-Kompensatoris.
  - *Poin Utama:*
    1. Taksonomi 3-Klaster (Core, Functional, Leadership).
    2. Aturan Non-Kompensatoris: Surplus teknis dilarang mengompensasi cacat etika/safety.
    3. Penjinakan Capability Hallucination pada agen kecerdasan buatan.
- **Slide 3 (Solusi & Deliverables):**
  - *Visual:* Screenshot CLI & Simulator Web Day 21 PM.
  - *Call to Action:* Simulasikan kalibrasi MCL dan wewenang otonom AI di `psych-learning-lab` (Link di Bio/GitHub).
</details>
