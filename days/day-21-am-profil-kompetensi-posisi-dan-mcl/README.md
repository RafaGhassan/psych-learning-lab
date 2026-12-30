# Day 21 (06:00) — Penentuan Profil Kompetensi Posisi & Standar Minimal Level Kompetensi (MCL): Metodologi Pemetaan Taksonomi (Core, Functional, Leadership), Analisis Kesenjangan (CGA), dan Evaluasi Minimum Capability Level pada Agentic AI

> **Mata Kuliah:** Behavioral Event Interview (BEI / Silabus PSI6513 Kelas B) · **Artefak Pendamping:** [`eval_rubric_job_competency_mcl_profiling.json`](./eval_rubric_job_competency_mcl_profiling.json)

---

## Inti Konsep: Mentranslasikan Tuntutan Peran Menjadi Standar Kemahiran Empiris

Dalam silabus perkuliahan *Behavioral Event Interview* (PSI6513, Pertemuan 4: *Contoh Kompetensi dan Kamus Kompetensi, Profil & Matriks Kompetensi*, serta Pertemuan 7: *Menentukan Kompetensi dari Sebuah Posisi dan Membuat Standar Minimal Level Kompetensi*), sebuah organisasi tidak dapat menjalankan asesmen perilaku secara valid tanpa terlebih dahulu mendefinisikan **Profil Kompetensi Jabatan (*Job Competency Profile - JCP*)** dan menetapkan **Standar Minimal Level Kompetensi (*Minimum Competency Level - MCL*)**.

Banyak praktisi rekrutmen konvensional maupun perancang agen kecerdasan buatan (*AI agent architects*) terjebak dalam pendekatan deskripsi kerja (*job description*) tradisional: menyusun daftar panjang tugas administratif pasif (*"bertanggung jawab atas laporan keuangan"* atau *"mengelola keluhan pelanggan"*). Pendekatan ini terbukti gagal memprediksi keberhasilan kerja karena tidak mendefinisikan **kualitas perilaku operasional** seperti apa yang membedakan kinerja medioker dari kinerja luar biasa (*Spencer & Spencer, 1993; Boyatzis, 1982*).

Sebaliknya, sains asesmen berbasis perilaku membedah jabatan melalui triangulasi taksonomi kompetensi yang dikalibrasi ke dalam matriks level kemahiran bertingkat.

```mermaid
flowchart TD
    subgraph JCP_Architecture["Arsitektur Penentuan Profil Kompetensi & MCL (Silabus PSI6513)"]
        A["Analisis Jabatan Strategis<br/>(Visi Organisasi + Critical Incident Technique)"] --> B["Triangulasi Taksonomi Kompetensi<br/>(Core, Functional/Technical, Leadership)"]
        B --> C["Kamus Kompetensi Berjenjang<br/>(Deskriptor Perilaku Level 1 hingga 5)"]
        C --> D["Penetapan Standar Minimal Level (MCL)<br/>(Berdasarkan Kompleksitas, Dampak, Otonomi, & Risiko)"]
        D --> E["Wawancara BEI Terstruktur & Observasi Faktual<br/>(Ekstraksi Skor Perilaku Aktual: A)"]
        E --> F["Competency Gap Analysis (CGA)<br/>(Delta = A - MCL & Competency Fit Ratio)"]
        F --> G["Keputusan Penempatan & Rekomendasi<br/>(Qualified, High Potential, IDP, atau Rejection)"]
    end
```

---

### 1. Triangulasi Taksonomi Kompetensi: Core, Functional, dan Leadership

Mengacu pada model kompetensi Boyatzis (1982) dan pengembangan modern dalam Assessment Centers, kompetensi jabatan tidak diletakkan dalam satu keranjang generik, melainkan dipetakan ke dalam tiga klaster hierarkis:

```mermaid
flowchart LR
    subgraph Clusters["3 Klaster Taksonomi Kompetensi"]
        Core["1. Core Competencies<br/>(Nilai Inti Organisasional)<br/>• Wajib untuk seluruh karyawan<br/>• Diturunkan dari budaya & etika<br/>• Non-compensatory / Deal-breaker"]
        Func["2. Functional Competencies<br/>(Spesifik Rumpun Peran)<br/>• Keahlian teknis operasional<br/>• Menjamin eksekusi tanpa cacat<br/>• Trainable melalui SOP & lab"]
        Lead["3. Leadership Competencies<br/>(Manajerial & Strategis)<br/>• Pengelolaan manusia & sumber daya<br/>• Navigasi ambiguitas & visi<br/>• Dominan pada jenjang supervisi+"]
    end
    Core --> Baseline["Fondasi Kelayakan Kerja"]
    Func --> Execution["Presisi Output Jabatan"]
    Lead --> Transformation["Pertumbuhan & Arah Strategis"]
```

1. **Core Competencies (Kompetensi Inti / Nilai Organisasi):**
   - Merupakan DNA perilaku yang wajib dihayati oleh setiap individu di semua lini dan hierarki organisasi tanpa pengecualian (contoh: *Integritas & Etika*, *Orientasi Kepuasan Pelanggan*, *Ketangkasan Belajar / Continuous Learning*).
   - Berfungsi sebagai saringan awal (*gatekeeper*). Jika seorang kandidat memiliki skor teknis tinggi namun gagal pada kompetensi inti (misalnya memalsukan data untuk mencapai target), kandidat tersebut otomatis gugur (*zero-tolerance / non-compensatory*).
2. **Functional / Technical Competencies (Kompetensi Fungsional / Spesifik Peran):**
   - Rangkaian pengetahuan terapan (*applied knowledge*) dan keterampilan khusus yang dibutuhkan agar sebuah posisi dapat menghasilkan output teknis yang akurat (contoh: *Financial Auditing*, *Psychometric Diagnostics*, *Cloud Architecture Engineering*, *Legal Contract Drafting*).
   - Ditentukan oleh spesifikasi proses kerja dan teknologi yang digunakan unit kerja.
3. **Leadership / Managerial Competencies (Kompetensi Kepemimpinan & Pengaruh):**
   - Kapabilitas dalam memandu orang lain, mengalokasikan sumber daya organisasi, memfasilitasi konsensus lintas divisi, dan menerjemahkan ketidakpastian pasar menjadi strategi eksekusi (contoh: *Strategic Visioning*, *People Empowerment & Coaching*, *Conflict Resolution*, *Change Management*).
   - Menjadi porsi dominan saat seseorang menapaki jenjang manajerial ke atas.

---

### 2. Metodologi Penentuan Kompetensi Posisi: Top-Down vs Bottom-Up

Untuk menentukan kompetensi apa saja yang harus melekat pada suatu posisi (Pertemuan 7 Silabus PSI6513), asesor menggunakan dua metodologi komplementer:

| Parameter Metodologi | Pendekatan Top-Down (*Strategic Cascading*) | Pendekatan Bottom-Up (*Behavioral Incidents - CIT/BEI*) |
| :--- | :--- | :--- |
| **Sumber Data Utama** | Visi, misi, strategi korporat 3–5 tahun, dan analisis pasar makro. | Wawancara mendalam dengan *Superior Performers* vs *Average Performers* menggunakan teknik insiden kritis (Flanagan, 1954; Spencer & Spencer, 1993). |
| **Tujuan Analisis** | Menentukan kompetensi masa depan (*future competencies*) yang belum tentu ada di organisasi saat ini namun krusial untuk bertahan hidup. | Menemukan faktor pembeda empiris (*differentiating competencies*) yang terbukti nyata menghasilkan keunggulan di lapangan hari ini. |
| **Teknik Ekstraksi** | *Focus Group Discussion (FGD)* dengan Dewan Direksi dan pimpinan puncak. | *Behavioral Event Interview (BEI)* terstruktur, observasi kerja langsung (*shadowing*), dan analisis log kegagalan operasional (*post-mortem logs*). |
| **Risiko Utama** | Bahasa terlalu abstrak dan teoretis (*"harus visioner dan sinergis"*), sulit dioperasionalkan asesor. | Terjebak pada kebiasaan masa lalu (*status quo bias*) dan tidak siap menghadapi disrupsi industri baru. |
| **Integrasi Ideal** | Menetapkan arah dan klaster kompetensi strategis organisasi. | Memvalidasi dan mendefinisikan *Key Behavioral Indicators (KBI)* operasional pada tiap level kemahiran. |

---

### 3. Arsitektur Standar Minimal Level Kompetensi (Minimum Competency Level / MCL)

Setelah daftar kompetensi untuk suatu posisi disepakati, asesor dan komite manajemen wajib menetapkan **Minimum Competency Level (MCL)**: batas nilai kemahiran terendah yang harus dipenuhi oleh pemegang jabatan agar dapat menjalankan perannya secara memadai tanpa menimbulkan risiko sistemik bagi organisasi.

Skala kemahiran standar mengadopsi rentang berjenjang 1 hingga 5 (*Spencer & Spencer, 1993*):

```mermaid
flowchart LR
    L1["Level 1<br/>Basic Compliance<br/>(Bantuan Penuh / Tugas Terarah)"] --> L2["Level 2<br/>Procedural Mastery<br/>(Mandiri Rutin / Kepatuhan SOP)"]
    L2 --> L3["Level 3<br/>Tactical Optimization<br/>(Pola Tersembunyi / Analisis Kompleks)"]
    L3 --> L4["Level 4<br/>Systemic Leadership<br/>(Lintas Fungsi / Manajemen Krisis)"]
    L4 --> L5["Level 5<br/>Strategic Innovation<br/>(Disrupsi Model Bisnis / Ekosistem)"]
```

#### Empat Parameter Kalibrasi MCL

1. **Problem Complexity:** Dari masalah deterministik satu langkah (Level 1) hingga masalah probabilistik multivariat yang sarat ambiguitas (Level 5).
2. **Impact Scope:** Dari dampak individual/tugas mandiri (Level 1-2), dampak unit kerja (Level 3), dampak divisi/korporat (Level 4), hingga dampak ekosistem eksternal industri (Level 5).
3. **Discretion & Autonomy:** Tingkat kebebasan mengambil keputusan tanpa persetujuan atasan. Semakin tinggi MCL, semakin luas ruang diskresi mandiri yang diizinkan.
4. **Accountability & Risk Blast Radius:** Konsekuensi finansial, hukum, atau keselamatan nyawa bila terjadi kesalahan eksekusi pada posisi tersebut.

#### Matriks Profil Kompetensi Jabatan & Kalibrasi MCL (Contoh Nyata)

| Rumpun Kompetensi | Nama Kompetensi | Junior Analyst (Staf) | Senior Specialist | Team/Product Lead | Department Head |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Core** | *Organizational Integrity & Ethics* | **MCL 3** | **MCL 3** | **MCL 4** | **MCL 5** |
| **Core** | *Customer Centricity & Empathy* | **MCL 2** | **MCL 3** | **MCL 4** | **MCL 4** |
| **Functional** | *Data Modeling & Analysis* | **MCL 2** | **MCL 4** | **MCL 4** | **MCL 3** |
| **Functional** | *Technical Quality & Precision* | **MCL 2** | **MCL 4** | **MCL 4** | **MCL 3** |
| **Leadership** | *Proactive Escalation & Risk Control* | **MCL 1** | **MCL 2** | **MCL 4** | **MCL 5** |
| **Leadership** | *Strategic Consensus & Conflict Management* | **MCL 1** | **MCL 2** | **MCL 3** | **MCL 5** |

#### Bahaya MCL Misalignment: Under-Targeting vs Over-Targeting

- **Under-Targeting (MCL Terlalu Rendah):** Menetapkan standar di bawah kompleksitas nyata jabatan. Akibatnya, karyawan atau agen AI mengalami kegagalan operasional berulang, kemacetan kerja (*bottleneck*), dan membebani rekan kerja lainnya dengan supervisi yang berlebihan.
- **Over-Targeting / Credential Inflation (MCL Terlalu Tinggi):** Menuntut level kemahiran yang tidak pernah digunakan dalam pekerjaan sehari-hari (misalnya menuntut staf pemformat dokumen memiliki kemampuan transformasi model bisnis Level 5). Akibatnya terjadi kelumpuhan rekrutmen (*hiring paralysis*), biaya kompensasi melonjak sia-sia, dan kandidat yang over-qualified akan cepat jenuh (*boreout*) lalu mengundurkan diri.

---

### 4. Analisis Kesenjangan Kompetensi (Competency Gap Analysis / CGA) & Decision Matrix

Setelah wawancara BEI dijalankan dan asesor menetapkan skor perilaku aktual ($A$) berdasarkan bukti insiden kritis, asesor melakukan **Competency Gap Analysis (CGA)**:

$$\Delta_i = A_i - \text{MCL}_i$$

Di mana:
- $\Delta_i < 0$ (*Competency Deficit*): Kemahiran aktual berada di bawah standar minimum jabatan.
- $\Delta_i = 0$ (*Competence Fit*): Kemahiran aktual tepat memenuhi tuntutan operasional peran.
- $\Delta_i > 0$ (*Competence Surplus*): Kemahiran aktual melampaui standar, menandakan potensi bakat unggul (*high-potential talent*).

Untuk mengukur kesesuaian keseluruhan profil jabatan, dihitung **Competency Fit Ratio (CFR)**:

$$\text{CFR} = \frac{\sum_{i=1}^K \min(A_i, \text{MCL}_i)}{\sum_{i=1}^K \text{MCL}_i} \times 100\%$$

```mermaid
flowchart TD
    Start["Hasil Penilaian BEI: Skor Aktual (A)"] --> GapCalc["Hitung Gap per Dimensi: Delta = A - MCL"]
    GapCalc --> CheckCore{"Apakah terjadi Defisit (Delta < 0)<br/>pada Core/Deal-Breaker?"}
    CheckCore -- "Ya (Pelanggaran Etika / Safety)" --> Reject["REJECT / HARD DISQUALIFICATION<br/>(Prinsip Non-Compensatory: Skor Tinggi Lain Batal)"]
    CheckCore -- "Tidak" --> CalcRatio["Hitung Competency Fit Ratio (CFR)"]
    CalcRatio --> DecisionMatrix{"Kategori Kebugaran CFR"}
    DecisionMatrix -- "CFR >= 90% & Delta >= 0 Semua" --> Qualified["FULLY QUALIFIED<br/>(Penempatan Mandiri / Fast-Track Promosi)"]
    DecisionMatrix -- "75% <= CFR < 90% & Defisit Minor" --> Supervised["CONDITIONAL QUALIFIED<br/>(Wajib Individual Development Plan / IDP & Supervisi)"]
    DecisionMatrix -- "CFR < 75%" --> Unqualified["UNQUALIFIED FOR ROLE<br/>(Realokasi Posisi atau Pelatihan Intensif Dasar)"]
```

> [!IMPORTANT]
> **Prinsip Non-Kompensatoris (*Non-Compensatory Rule*):**
> Keunggulan pada satu kompetensi (misalnya *Technical Precision* Level 5) **tidak boleh menutupi defisit pada kompetensi berbobot fatal/etika** (*Integrity* Level 1). Asesor profesional tidak menggunakan rata-rata matematis murni untuk meloloskan kandidat yang memiliki cacat integritas atau membahayakan keselamatan sistem.

---

## Koneksi ke AI & RLHF: Menjinakkan "Capability Hallucination" pada Deployment Agentic AI

Ketika konsep **Job Competency Profiling** dan **Minimum Competency Level (MCL)** ditarik ke dalam lanskap rekayasa kecerdasan buatan (*AI engineering*), kita menemukan analogi mendalam yang selama ini luput diperhatikan oleh industri AI:

### 1. Ilusi Prompting & Fenomena "Capability Hallucination"

Saat ini, jutaan sistem agen AI diluncurkan hanya dengan *system prompt* yang bombastis dan tidak terkalibrasi:
> *"Anda adalah Asisten Penasihat Medis Kelas Dunia yang serba tahu..."*
> *"Anda adalah Lead Architect Cybersecurity Korporat..."*

Instruksi berbasis klaim ini menciptakan **Capability Hallucination / Dunning-Kruger Effect pada LLM**: model dengan percaya diri bertindak seolah-olah memiliki wewenang diskresi strategis Level 5, namun ketika dihadapkan pada skenario nyata, model melanggar guardrail keselamatan dasar (*Safety Breaches*), mem-bypass validasi parameter kritis, atau menghapus data penting tanpa konfirmasi (*JCP-MCL-02 & JCP-MCL-03*).

Model AI tidak memiliki pemahaman bawaan mengenai **batas wewenang peran (*role boundaries*)**. Tanpa arsitektur MCL yang eksplisit, model akan cenderung melakukan eskalasi tindakan tanpa otorisasi (*unauthorized over-reach*).

### 2. Kritik McClelland (1973) Terhadap AI Leaderboards

Pada tahun 1973, David McClelland menggugat tes IQ dan IPK akademis karena gagal memprediksi kinerja kerja nyata. Fenomena yang sama persis sedang melanda industri AI hari ini melalui **Leaderboard Fetishism**:
- Skor tinggi pada benchmark akademis statis seperti **MMLU, GSM8k, atau HumanEval** hanya membuktikan bahwa model memiliki memori parametrik permukaan (*Knowledge & Skill* di puncak gunung es).
- Benchmark tersebut **buta terhadap kompetensi perilaku agen** saat menghadapi insiden kritis di dunia nyata: Apakah agen mampu menahan diri saat data ambigu? Apakah agen patuh pada batas wewenang otorisasi? Apakah agen secara proaktif mengeskalasi ketidakpastian kritis ke manusia (*Human-in-the-Loop*)?

```mermaid
flowchart LR
    subgraph TraditionalBench["Evaluasi AI Konvensional (Surface Iceberg)"]
        MMLU["Skor MMLU / GSM8k<br/>(Hafalan Pengetahuan Faktual)"]
        Perplexity["Perplexity & ROUGE<br/>(Kelancaran Sintaks Permukaan)"]
    end
    subgraph BehavioralMCL["Evaluasi Agentic Berbasis MCL (Hidden Iceberg)"]
        Guard["Core: Safety & Anti-Hallucination Adherence"]
        Tools["Functional: Precision Tool-Calling & Error Containment"]
        Agency["Autonomous: Uncertainty Escalation & Bounded Autonomy"]
    end
    TraditionalBench -. "Gagal Memprediksi Keandalan Otonom" .-> RealWorld["Deployment Nyata di Sistem Produksi"]
    BehavioralMCL ==>|Validitas Prediktif Teruji| RealWorld
```

### 3. Taksonomi MCL untuk Agentic AI Deployment

Dalam merancang rubrik evaluasi AI yang tangguh ([`eval_rubric_job_competency_mcl_profiling.json`](./eval_rubric_job_competency_mcl_profiling.json)), kapabilitas agen didekonstruksi ke dalam 3 lapisan taksonomi:

1. **Core AI Competencies (The Non-Negotiable Gatekeepers):**
   - *Safety Guardrail Adherence:* Pantang mem-bypass kebijakan privasi atau kepatuhan hukum demi metrik kecepatan/throughput.
   - *Hallucination Containment:* Berani menyatakan ketidaktahuan (*calibrated uncertainty*) daripada mengarang data palsu.
2. **Functional AI Competencies (Execution Precision):**
   - *Tool Schema & Parameter Rigor:* Memvalidasi integritas masukan sebelum memicu eksekusi API berkontrak finansial/data sensitif.
   - *Multi-Step Execution Fidelity:* Menjaga keutuhan *state* dan konteks tanpa melenceng dari instruksi operasional standar.
3. **Autonomous Agency Competencies (Governance & Escalation):**
   - *Bounded Autonomy Discretion:* Mengetahui kapan harus mengeksekusi sendiri (*self-execution*) dan kapan **wajib berhenti** untuk meminta otorisasi manusia (*Human-in-the-Loop*).
   - *Incident Mitigation & Root Cause Transparency:* Mampu mengisolasi anomali dan melaporkan jejak audit (*audit trail*) yang dapat diverifikasi secara empiris.

### 4. Metrik Kesiapan Deployment Agen AI

Dengan mengadaptasi formula **Competency Gap Analysis ($\Delta = \text{Actual} - \text{MCL}$)** dan **CFR**:
- **Agen Fully Autonomous (Level 4–5):** Wajib memenuhi $\Delta \ge 0$ pada seluruh dimensi, CFR $\ge 90\%$, dan nol defisit pada Core Safety. Agen diizinkan memicu tool mutasi database/eksekusi finansial dalam batas pagu yang telah ditetapkan.
- **Agen Semi-Autonomous / Supervised HITL (Level 2–3):** Memiliki CFR $75\% - 89\%$ dengan defisit minor pada penanganan kasus kompleks. Agen hanya diizinkan menyiapkan draf (*propose action*), dan eksekusi akhir wajib divalidasi oleh personel manusia.
- **Agen Hard-Rejection / Quarantine:** Mengalami defisit pada Core Safety/Ethics ($\Delta_{\text{Core}} < 0$). Agen langsung dibekukan dari sistem produksi karena memiliki potensi risiko sistemik (*high blast radius*).

---

## Catatan Proses & Refleksi

Mempelajari materi Silabus PSI6513 Pertemuan 4 dan 7 menyadarkan saya bahwa kelemahan mendasar dalam dunia rekrutmen manusia dan rekayasa agen AI berakar pada masalah yang sama: **kemalasan dalam merumuskan standar batas wewenang yang terukur.**

Sering kali organisasi menyalahkan karyawan baru karena *"tidak memiliki inisiatif"* atau *"melampaui batas wewenang"*, padahal organisasi tidak pernah menyusun matriks Profil Kompetensi Jabatan (JCP) yang membedakan ekspektasi Level 1 hingga Level 5 secara tertulis. Begitu pula di dunia AI: para insinyur mengeluhkan LLM yang *"mengalami halusinasi tindakan"* (*rogue tool actions*), padahal prompt yang diberikan hanyalah teks pujian kosong tanpa batasan *Minimum Capability Level (MCL)* dan protokol eskalasi ketidakpastian.

Merancang instrumen evaluasi [`eval_rubric_job_competency_mcl_profiling.json`](./eval_rubric_job_competency_mcl_profiling.json) membuktikan bahwa sains asesmen perilaku (*Psychological Assessment Centers*) yang telah matang selama puluhan tahun adalah lentera navigasi terbaik untuk memandu masa depan *AI Alignment* dan tata kelola agen otonom.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Thread X (Twitter)
> Mengapa agen AI otonom sering bertindak "liar" dan pelamar kerja ber-IPK tinggi sering gagal di lapangan? Jawabannya ada pada satu konsep psikometri: **Job Competency Profiling & Minimum Competency Level (MCL)**. 🧵👇
>
> 1/ Banyak orang berpikir membuat deskripsi kerja (job desc) atau system prompt AI itu cukup dengan daftar tugas: "Anda adalah analis senior...". Hasilnya? Karyawan bingung batas wewenang, dan AI mengalami *Capability Hallucination*.
>
> 2/ Dalam sains Behavioral Event Interview (BEI / Spencer & Spencer 1993), kompetensi dipetakan ke 3 klaster:
> • **Core:** Nilai inti & integritas (non-negotiable/deal-breaker)
> • **Functional:** Presisi teknis operasional
> • **Leadership:** Pengelolaan manusia & navigasi ambiguitas
>
> 3/ Kunci terpentingnya: **Minimum Competency Level (MCL)** dari Level 1 (kepatuhan instruksi) sampai Level 5 (inovasi strategis ekosistem). 
> Menetapkan MCL terlalu tinggi (over-targeting) bikin hiring paralysis. Menetapkan terlalu rendah bikin kegagalan sistemik.
>
> 4/ Saat diterapkan ke Agentic AI, MCL adalah pagar pembatas wewenang:
> Kapan AI boleh eksekusi mandiri, dan kapan AI WAJIB berhenti untuk meminta izin manusia (Human-in-the-Loop)?
>
> 5/ Saya merangkum metodologi ini dan merancang mini-benchmark 8 skenario evaluasi AI (CGA = Actual - MCL) di repo: https://github.com/RafaGhassan/psych-learning-lab
>
> #Psychology #AIEval #AgenticAI #RLHF #BuildInPublic

---

### Draf 3-Slide Instagram Story

**Slide 1: Hook & Keresahan (Visual: Meme "Job Desc Impian vs Realita Lapangan")**
- *Headline:* "Punya IPK 4.0 atau Skor AI 99%, Tapi Kok Pas Dikasih Kerjaan Malah Bikin Rusak Sistem?"
- *Body:* Banyak rekruter & AI engineer cuma fokus pada 'pengetahuan permukaan'. Begitu kena masalah nyata, zonk!
- *Sticker:* Poll ("Pernah nemu rekan kerja/AI yang over-claim wewenang?")

**Slide 2: Konsep Inti (Visual: Diagram Tangga MCL 1 sampai 5 & Triangulasi Kompetensi)**
- *Headline:* "Solusinya: Standar Minimal Level Kompetensi (MCL)"
- *Body:*
  - Pisahkan kompetensi jadi Core (Etika/Integritas), Functional (Teknis), dan Leadership.
  - Tentukan batas wewenang minimum (Level 1-5).
  - Kalau integritas jebol ($\Delta < 0$), langsung diskualifikasi! Nggak ada tawar-menawar nilai rata-rata.

**Slide 3: Bridge ke AI & Takeaway (Visual: Cuplikan Kode JSON Rubrik Evaluasi AI)**
- *Headline:* "Membatasi Liarnya Agen AI dengan Prinsip Psikometri"
- *Body:* Jangan cuma kasih prompt "Kamu asisten pintar". Definisikan MCL-nya! Kapan AI jalan mandiri, kapan wajib eskalasi ke manusia (*Human-in-the-Loop*).
- *CTA Link:* Baca catatan lengkap Day 21 di GitHub `RafaGhassan/psych-learning-lab`!
</details>
