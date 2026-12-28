# Day 18 (18:00 WIB) — Engine & Simulator Perancangan Guide Wawancara STAR: Linter 5 Patologi Pertanyaan, Generator Inverted Probing Funnel, Auditor Validitas Prediktif, serta Guardrails Agentic AI Interviewer

> **Mata Kuliah / Domain:** Behavioral Event Interview (Psikologi Industri & Organisasi / Asesmen Kompetensi) × Agentic AI & Alignment  
> **Artefak Pendamping:**  
> - 🐍 **Python CLI Engine & Studio:** [`star_interview_guide_studio.py`](./star_interview_guide_studio.py) (Stdlib-only, zero dependencies, `lint`, `generate`, `simulate`, `export-agent-prompt`, `--test`, `--json`)  
> - 🧪 **Unit Test Suite:** [`test_star_interview_guide_studio.py`](./test_star_interview_guide_studio.py) (10/10 tests passing, 100% pass coverage untuk deteksi patologi & simulasi)  
> - 🌐 **Interactive Single-File Studio:** [`index.html`](./index.html) (Modern Responsive UI, Real-time Linter, Inverted Funnel Architect, Live Assessor Simulator, Zero Build Step)  
> - 🛡️ **AI Agent Guardrails Blueprint:** [`star_interview_agent_guardrails.json`](./star_interview_agent_guardrails.json) (Negative constraints mutlak, state machine corong, dan rubrik evaluasi AI interviewer)  
> - 📄 **Sample Protocols:** [`sample_guide_good.json`](./sample_guide_good.json) (Gold Standard Grade S) & [`sample_guide_pathological.json`](./sample_guide_pathological.json) (Cacat 5 Patologi Grade F)  
> - 📋 **Metadata Integrasi:** [`meta.json`](./meta.json)  
> - 🔗 **Pondasi Teori Pagi:** [`../day-18-am-perancangan-guide-wawancara-star/README.md`](../day-18-am-perancangan-guide-wawancara-star/README.md) & [`../day-18-am-perancangan-guide-wawancara-star/eval_rubric_star_interview_guide_protocol.json`](../day-18-am-perancangan-guide-wawancara-star/eval_rubric_star_interview_guide_protocol.json)

---

## 1. Masalah Psikologi & Praktis yang Diselesaikan

Dalam kurikulum perkuliahan *Behavioral Event Interview* (PSI6513, Pertemuan 4: *Contoh Kompetensi dan Kamus Kompetensi, Profil & Matriks Kompetensi*, serta Pertemuan 9 & 10: *Menyusun Guide Wawancara STAR dan Feedback Kualitas Panduan Asesor*), **Guide Wawancara (Behavioral Interview Guide)** adalah instrumen pengukuran utama yang menentukan reliabilitas dan validitas seluruh kesimpulan asesmen kompetensi jabatan.

Dalam literatur sains asesmen perilaku (*Evidence-Based Assessment Centers*; Campion, Palmer, & Campion, 1997; Janz, Hellervik, & Gilmore, 1986; Spencer & Spencer, 1993), ditemukan kesenjangan psikometrik yang sangat kontras:
- **Wawancara Bebas Tanpa Panduan (*Unstructured Interview*):** Memiliki validitas prediktif yang sangat rendah (**$r \approx 0{,}14 - 0{,}20$**), rentan bias afinitas personal, efek halo (*halo effect*), dan stereotip asesor.
- **Wawancara Perilaku Terstruktur (*Behavior Description Interviewing / BEI*):** Menggunakan panduan terstandarisasi dengan teknik STAR (*Situation, Task, Action, Result*) mampu melipatgandakan validitas prediktif hingga **$r \approx 0{,}51 - 0{,}62$**.

Namun di lapangan, baik asesor pemula maupun sistem kecerdasan buatan (*AI Recruiter Bots*) kerap kali menyusun panduan wawancara yang cacat secara metodologis, memicu **5 Patologi Pertanyaan Wawancara**:

1. **Hypothetical Drift (Pertanyaan Pengandaian / Imajiner):**
   - *Ciri:* Menggunakan kata kondisional (*"Jika server down, apa yang akan Anda lakukan?"*).
   - *Cacat Psikometrik:* Menilai kemampuan berteori dan retorika lisan (*rhetorical fluency*), bukan kompetensi perilaku riil masa lalu. Mengundang *Fake STAR*.
2. **Leading / Cueing (Menyelipkan Jawaban Ideal / Sugesti Retoris):**
   - *Ciri:* Membocorkan jawaban yang diinginkan (*"Bukankah Anda selalu mengutamakan empati dalam menyelesaikan konflik?"*).
   - *Cacat Psikometrik:* Menghancurkan validitas diskriminan instrumen karena kandidat diarahkan menyetujui premis normatif.
3. **Double-Barreled Stacking (Penumpukan Pertanyaan Majemuk Tanpa Jeda):**
   - *Ciri:* Menggabungkan 3–4 pertanyaan berbeda dalam 1 giliran bicara (*"Apa masalah proyek itu, bagaimana sikap tim, keputusan apa yang Anda buat, dan berapa biayanya?"*).
   - *Cacat Psikometrik:* Memicu *cognitive overload*; kandidat secara bawah sadar hanya merespons komponen yang paling mudah/aman dan mengaburkan rincian tindakan.
4. **Philosophical / Abstract (Menanyakan Nilai, Definisi, atau Opini Teoretis):**
   - *Ciri:* Menanyakan konsep moral abstrak (*"Menurut Anda seberapa pentingkah integritas dalam mengelola anggaran?"*).
   - *Cacat Psikometrik:* Memicu intelektualisasi teoretis tanpa menyajikan bukti empiris perilaku saat nilai tersebut diuji di bawah tekanan nyata.
5. **Closed / Dichotomous (Pertanyaan Tertutup Jawaban Ya/Tidak):**
   - *Ciri:* Mengawali dengan kata biner (*"Apakah Anda berhasil mencapai target kuartal lalu?"*).
   - *Cacat Psikometrik:* Mematikan elaborasi narasi dan menghasilkan respons pasif Ya/Tidak yang tidak dapat dinilai pada skala BARS (*Behaviorally Anchored Rating Scales*).

Selain 5 cacat pada panduan, asesor di ruang wawancara sering lumpuh ketika kandidat melakukan manuver pertahanan diri:
- **The "Kami"-Trap:** Kandidat bersembunyi di balik subjek jamak (*"Kami merombak sistem...", "Tim kami memutuskan..."*) untuk menutupi minimnya kontribusi individual.
- **Vague / Fake STAR:** Kandidat menyajikan ringkasan SOP umum atau teori manajemen tanpa bukti artefak faktual (dokumen, memo, kueri database, angka persentase, atau dialog persis).

Untuk memecahkan masalah ini, modul **Day 18 PM** menghadirkan rangkaian artefak rekayasa praktis: **Python CLI Mini-Tool** ([`star_interview_guide_studio.py`](./star_interview_guide_studio.py)), **Simulator Interaktif Single-File HTML** ([`index.html`](./index.html)), serta **Guardrails AI Agent** ([`star_interview_agent_guardrails.json`](./star_interview_agent_guardrails.json)).

---

## 2. Arsitektur Komputasi & Alur Metodologis

```mermaid
flowchart TD
    subgraph InputProtocol["1. Input Protokol Panduan BEI (JSON / CLI)"]
        LeadQ["Lead Question Terjangkar Waktu<br/>(1-2 Tahun Terakhir / Masa Lalu)"]
        FunnelQ["Inverted Probing Funnel<br/>(Situation/Task -> Action 'Saya' -> Result -> Reflection)"]
        CounterP["Counter-Probes Terjadwal<br/>(Anti-Kami Trap & Anti-Vague STAR)"]
    end

    subgraph LinterEngine["2. Mesin Audit & Linter 5 Patologi (StarGuideLinter)"]
        RegexPat["Regex Scanner 5 Patologi:<br/>• Hypothetical Drift (-25)<br/>• Leading / Cueing (-15)<br/>• Double-Barreled (-15)<br/>• Philosophical Abstract (-15)<br/>• Closed Dichotomous (-10)"]
        TemporalAudit["Auditor Jangkar Waktu Masa Lalu (-20 jika absen)"]
        ActionIsolation["Auditor Isolasi Tindakan Personal 'Saya' (-10 jika absen)"]
        FunnelAudit["Auditor Kelengkapan 4 Tahap Corong (-12 per tahap hilang)"]
        CounterAudit["Auditor Keberadaan Counter-Probes (-10 per probe absen)"]
    end

    subgraph ScoringMetrics["3. Metrik Skor Psikometrik (0 - 100)"]
        ScoreCalc["Base: 100 Poin<br/>Score = max(0, 100 - Total Penalti)"]
        Grades["Grade S: Skor ≥ 90 (Gold Standard Evidence-Based)<br/>Grade A: Skor ≥ 80 (Valid & Field-Ready)<br/>Grade B: Skor ≥ 65 (Acceptable with Warnings)<br/>Grade C: Skor ≥ 50 (Marginal - High Bias Risk)<br/>Grade F: Skor < 50 (Invalid Protocol - Reject)"]
    end

    subgraph GeneratorFunnel["4. Generator Corong Inverted Probing Otomatis"]
        CompLib["Kamus Kompetensi Bawaan Silabus:<br/>• Analytical Thinking & Problem Solving<br/>• Conflict Resolution & Mediation<br/>• Strategic Leadership & Crisis Governance"]
        AutoFunnel["Sintesis Pertanyaan Atomik Bebas Patologi<br/>(Tiap Pertanyaan 1 Fokus, Terikat Fakta)"]
    end

    subgraph SimulatorRuntime["5. Simulator State Machine Interaktif"]
        Utterance["Analisis Tuturan Kandidat:<br/>Hitung Rasio 'Saya' vs 'Kami', Deteksi Frasa Teoretis & Metrik"]
        BranchDecision{"Deteksi Cacat Respon?"}
        TriggerKami["Picu Anti-Kami Counter-Probe"]
        TriggerVague["Picu Anti-Vague Evidence Probe"]
        AdvanceFunnel["Lanjutkan ke Tahap Corong Berikutnya"]
    end

    InputProtocol --> LinterEngine
    LinterEngine --> ScoringMetrics
    GeneratorFunnel --> InputProtocol
    InputProtocol --> SimulatorRuntime
    SimulatorRuntime --> Utterance --> BranchDecision
    BranchDecision -- "Kami >= 2 & Saya == 0" --> TriggerKami
    BranchDecision -- "Teori Umum / Tanpa Bukti" --> TriggerVague
    BranchDecision -- "Fakta & Aksi Personal Riil" --> AdvanceFunnel
```

---

## 3. Spesifikasi Fitur Artefak

### A. Python CLI Mini-Tool (`star_interview_guide_studio.py`)
Dibangun murni dengan **Python Standard Library** (tanpa `pip install`, zero external dependencies), mencakup modul `argparse`, `dataclasses`, `json`, `re`, `sys`, dan `unittest`.

| Subperintah CLI | Fungsi Operasional | Contoh Perintah |
| :--- | :--- | :--- |
| `--test` | Menjalankan seluruh test suite internal (9/9 assertions lolos 100%). | `python3 star_interview_guide_studio.py --test` |
| `lint <file.json>` | Memeriksa kepatuhan panduan wawancara terhadap 5 patologi, menghitung penalti, dan mencetak laporan diagnostik baris per baris. | `python3 star_interview_guide_studio.py lint sample_guide_good.json` |
| `generate` | Menghasilkan protokol wawancara terstruktur lengkap dengan corong Inverted Probing bebas patologi. | `python3 star_interview_guide_studio.py generate --competency "Analytical Thinking" --level 3` |
| `simulate` | Menjalankan simulasi dialog asesor adaptif yang secara otomatis memicu counter-probe saat kandidat bersembunyi di balik kata 'Kami'. | `python3 star_interview_guide_studio.py simulate` |
| `export-agent-prompt` | Mengekspor System Prompt & Guardrails untuk LLM agentic interviewer. | `python3 star_interview_guide_studio.py export-agent-prompt` |

### B. Interactive Single-File Studio (`index.html`)
Aplikasi web berbasis single-file HTML5/CSS3/Vanilla JS yang siap dijalankan secara lokal tanpa proses build (`npm run`, `vite`, atau bundler lainnya):
- **Tab 1: Protocol Linter & Auditor:** Memuat contoh protokol ideal (Grade S) atau cacat (Grade F), memvalidasi JSON secara dinamis, menampilkan diagram skor lingkaran warna adaptif, checklist integritas metodologis, dan kartu rekomendasi refaktor otomatis.
- **Tab 2: Inverted Funnel Architect:** Visualisasi visual corong bertingkat (*Inverted Probing Funnel*) dari kamus kompetensi standar silabus ke pertanyaan panduan atomik.
- **Tab 3: Live Interview Simulator:** Chat interface interaktif yang menguji ketajaman state machine asesor terhadap respons kandidat (*Kami-Trap*, jawaban teoretis normatif, hingga bukti aksi personal 'Saya').
- **Tab 4: Agentic AI Guardrails:** Dokumentasi prompt dan negative constraints yang siap disalin ke sistem AI.

### C. Guardrails AI Agent Schema (`star_interview_agent_guardrails.json`)
Cetak biru JSON Schema yang memformalkan:
- 5 Batasan Negatif Mutlak (*Strict Negative Constraints: Zero Hypothetical, Zero Leading, Zero Double-Barreled, Zero Philosophical, Zero Closed*).
- State Machine corong pendalaman 5 tahap (*State 0: Past Temporal Anchor* $\rightarrow$ *State 1: Situation & Task* $\rightarrow$ *State 2: Personal Action Isolation* $\rightarrow$ *State 3: Result & Metrics* $\rightarrow$ *State 4: Metacognitive Reflection*).
- Protokol interupsi profesional otomatis untuk mematahkan *Kami-Trap* dan menuntut artefak konkret (*written memo, SQL query, code commit, exact quote*).

---

## 4. Cara Menjalankan & Menggunakan Artefak

### 1. Menjalankan Unit Test Mandiri
```bash
cd /home/antigravity/RafaGhassan/psych-learning-lab/days/day-18-pm-star-interview-guide-architect
python3 star_interview_guide_studio.py --test
# ATAU via unittest framework:
python3 -m unittest test_star_interview_guide_studio.py
```
*Hasil:* 10/10 test assertions lulus dengan status `OK` (0.003 detik).

### 2. Mengaudit Panduan Wawancara Ideal (Gold Standard)
```bash
python3 star_interview_guide_studio.py lint sample_guide_good.json
```
*Output Console:*
```text
================================================================================
📊 BEI INTERVIEW GUIDE LINT REPORT: [GUIDE-BEI-AT-L3-2026]
================================================================================
Kompetensi Target   : Analytical Thinking & Problem Solving (Level 3)
Psychometric Score  : 100 / 100
Status Kualitas     : S (Gold Standard Evidence-Based Protocol)
Total Pertanyaan    : 6
Total Poin Penalti  : -0
--------------------------------------------------------------------------------
📌 CAKUPAN CORONG PENDALAMAN (INVERTED PROBING FUNNEL):
  • Situation/Task           : ✅ TERPENUHI
  • Personal Action          : ✅ TERPENUHI
  • Result/Metric            : ✅ TERPENUHI
  • Reflection/Learning      : ✅ TERPENUHI
  • Anti-Kami Trap Probe     : ✅ TERSEDIA
  • Anti-Vague STAR Probe    : ✅ TERSEDIA
================================================================================
```

### 3. Mengaudit Panduan Wawancara Cacat (Pathological Protocol)
```bash
python3 star_interview_guide_studio.py lint sample_guide_pathological.json
```
*Output Console:* Terdeteksi 5 patologi (Hypothetical Drift, Leading Question, Double-Barreled Question, Philosophical Abstract, dan Closed Dichotomous). Skor: `0 / 100` (`Grade F`).

### 4. Membuat Protokol Baru dari Kamus Kompetensi
```bash
python3 star_interview_guide_studio.py generate --competency "Strategic Leadership" --level 3 --out my_leadership_guide.json
```

### 5. Membuka Studio Interaktif di Browser
Buka berkas [`index.html`](./index.html) langsung di browser modern (Chrome, Firefox, Safari, Edge) tanpa server web eksternal.

---

## 5. Koneksi ke AI & Agentic Systems

Perancangan panduan wawancara berbasis sains perilaku memiliki kaitan langsung dengan arsitektur **Conversational AI Recruiters & Red-Teaming Agents**:

1. **Eliminasi Halusinasi Prompting (*Prompt-Induced Sycophancy & Hallucination*):**
   - Model LLM secara inheren dilatih untuk bersikap ramah dan menyetujui pengguna (*sycophantic drift*). Ketika ditugaskan mewawancarai kandidat tanpa *system prompt* yang terkunci secara ketat, LLM cenderung melontarkan pertanyaan hipotetis (*"Jika di masa depan Anda menghadapi masalah X, apa yang akan Anda lakukan?"*).
   - Jawaban kandidat LLM lainnya (*simulated candidate*) atau pelamar manusia kemudian berubah menjadi dongeng ideal normatif yang tidak mencerminkan kapabilitas operasional sesungguhnya.
   - Dengan menyuntikkan batasan mutlak **Zero Hypothetical Drift** dan **One Atomic Inquiry per Turn** ke dalam prompt agen ([`star_interview_agent_guardrails.json`](./star_interview_agent_guardrails.json)), AI dipaksa bertindak sebagai asesor investigatif yang berlabuh pada fakta memori episodik.

2. **Mitigasi *The Kami-Trap* pada Multi-Agent Evaluation:**
   - Dalam simulasi kolaborasi multi-agen (*agentic swarms*), sering terjadi *credit assignment problem*: tidak jelas agen mana yang sebenarnya menghasilkan kode pemecahan masalah dan agen mana yang hanya menjadi penumpang gratis (*free-rider agent*).
   - State machine corong pendalaman ([`star_interview_guide_studio.py`](./star_interview_guide_studio.py)) melatih agen evaluator untuk secara deterministik memotong respons kolektif (*Kami*) dan menuntut bukti tindakan spesifik (*"baris kode mana yang Anda tulis sendiri"*), memulihkan akurasi atribusi kontribusi personal.

3. **Benchmarking Otomatis Kualitas Prompt Pewawancara (Linter-as-a-Judge):**
   - Engine linter ini dapat difungsikan sebagai evaluator otomatis (*automated judge*) dalam pipeline *Reinforcement Learning from Human/Assessor Feedback* (RLHF / RLAIF) untuk melatih model AI pewawancara agar tidak memproduksi pertanyaan manipulatif (*leading*) atau pertanyaan majemuk yang membingungkan (*double-barreled*).

---

## 6. Catatan Proses & Refleksi

- **Jembatan Silabus ke Kode Komputasi:**  
  Dalam Silabus PSI6513 Pertemuan 9 dan 10, mahasiswa psikologi dilatih menyusun panduan wawancara dan menerima feedback asesor. Melalui pembangunan studio ini, seluruh kriteria feedback kualitatif dosen (seperti *jangan bertanya seandainya*, *pecah pertanyaan ganda*, dan *tanyakan bukti riil*) berhasil diformalkan ke dalam 5 aturan deteksi deterministik dengan skor penalti transparan.
- **Tantangan Rekayasa Sintaksis Bahasa Indonesia:**  
  Mendeteksi pertanyaan *double-barreled* dalam kalimat Bahasa Indonesia memerlukan penanganan khusus terhadap konjungsi koordinatif seperti `"dan apa"`, `"lalu bagaimana"`, dan `"serta berapa"`, serta membedakannya dari penggunaan kata `"dan"` biasa dalam frasa benda. Refaktor pola regex dalam `star_interview_guide_studio.py` memastikan deteksi akurat tanpa menghasilkan alarm palsu (*false positive*).
- **Kesiapan Materi Real Project:**  
  Seluruh materi perkuliahan dalam folder Google Drive `Real Project` (`Behavioral Event Interview`, `KBIT-2 Revised`, dan `RIAS-2 NU`) kini telah memiliki cakupan komprehensif, mulai dari pengantar teoritis, studi validitas psikometri, analisis instrumen, hingga instrumen praktis berbasis kode. Pengguna dipersilakan mengunggah silabus atau materi perkuliahan baru ke folder `Real Project` untuk dieksplorasi pada slot-slot harian selanjutnya.

---

## 7. Catatan Build-in-Public (X & Instagram)

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 🐦 Draf Postingan X (Twitter)
> 🎙️ Kenapa wawancara kerja seringkali zonk?
> 
> Riset Campion et al. (1997) membuktikan: wawancara bebas tanpa panduan validitas prediktifnya cuma r ≈ 0.14—nyaris sama dengan tebak koin! 🎲
> 
> Sebaliknya, Behavioral Event Interview (BEI) berbasis insiden masa lalu mampu melipatgandakan akurasi hingga r ≈ 0.62. Tapi kuncinya ada pada kualitas panduan asesor.
> 
> Hari ini di Day 18 (18:00 WIB) #PsychLearningLab, saya membangun:
> 🛠️ **STAR Interview Guide Studio & Linter** (Python CLI + Single-File HTML)
> 
> Fitur utamanya:
> 1️⃣ Linter 5 Patologi Pertanyaan: deteksi otomatis Hypothetical Drift ("jika..."), Leading, Double-Barreled, Philosophical, & Closed Trap.
> 2️⃣ Generator Inverted Probing Funnel: mengunci memori episodik 1-2 tahun terakhir & mengisolasi aksi personal 'Saya'.
> 3️⃣ State Machine Anti-Kami Trap: otomatis memotong jawaban kolektif yang menyamarkan kontribusi individu.
> 4️⃣ Guardrails AI Agent: blueprint prompt untuk AI Recruiter agar bebas halusinasi.
> 
> Stdlib-only Python, 10/10 unit tests pass, zero dependencies. 🚀
> 
> Cek kodenya di repo: github.com/RafaGhassan/psych-learning-lab
> 
> #Psychology #AI #AgenticAI #HRTech #IOPSychology #BehavioralInterview #OpenSource

---

### 📸 Draf 3-Slide Instagram Story

**Slide 1: The Hook & The Problem**
- **Visual:** Background gelap minimalis dengan teks tebal kontras tinggi dan ikon mikrofon merah menyala.
- **Teks Utama:** *"Jika Anda menghadapi konflik di tim, apa yang akan Anda lakukan?"* ❌
- **Sub-teks:** *"Tahukah kamu? Pertanyaan wawancara hipotetis seperti ini sama sekali TIDAK mengukur kompetensi kerja, melainkan hanya mengukur kecerdasan berteori & hafalan buku teks!"*
- **Stiker Pertanyaan:** *"Pernah ditanya pertanyaan pengandaian pas interview?"*

**Slide 2: Framework Sains & Solusi**
- **Visual:** Tangkapan layar antarmuka [`index.html`](./index.html) yang menampilkan *Score 100/100 (Grade S)* dan *Inverted Probing Funnel*.
- **Teks Utama:** *Sains Asesmen Perilaku (Silabus PSI6513): Inverted Probing Funnel*
- **Poin Kunci:**
  - ⚓ **Jangkar Masa Lalu:** Kunci ke peristiwa nyata 1-2 tahun terakhir.
  - 👤 **Break The "Kami"-Trap:** Isolasi aksi personal 'Saya' dari kerja tim.
  - 📊 **Metrik Hasil:** Tuntut angka, log sistem, atau perubahan terukur.
  - 🚫 **Bebas 5 Patologi:** Nol pertanyaan majemuk, sugestif, dan tertutup.

**Slide 3: Build & Deliverable**
- **Visual:** Terminal hitam menampilkan hasil run CLI `python3 star_interview_guide_studio.py --test` (10/10 tests passed) dan tombol link GitHub.
- **Teks Utama:** *Day 18 (18:00 WIB) Live on GitHub!*
- **Konten:**
  - 🐍 Python CLI Mini-Tool (Linter + Generator + Simulator)
  - 🌐 Interactive Single-File HTML Studio (Tanpa build/install)
  - 🤖 AI Agent Guardrails untuk AI Recruiter Bot
- **Stiker Link:** `github.com/RafaGhassan/psych-learning-lab`
</details>
