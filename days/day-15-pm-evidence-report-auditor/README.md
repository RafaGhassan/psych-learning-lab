# Day 15 (18:00 WIB) — Engine & Simulator Audit Laporan Bukti Asesmen BEI: Verbatim Fact-Extractor, Detektor Kami-Trap & Fluff, Rekonsiliasi Kontradiksi BARS, Evaluator Rekomendasi Non-Kompensatoris, serta Validator Trajektori LLM-as-a-Judge

> **Mata Kuliah:** Behavioral Event Interview (BEI / Silabus PSI6513 Kelas B — Pertemuan 15)  
> **Artefak Pendamping:**  
> - 🐍 **Python CLI Engine:** [`audit_evidence_report.py`](./audit_evidence_report.py) (Stdlib-only, 100% test-passing suite)  
> - 🌐 **Interactive Single-File Simulator:** [`index.html`](./index.html) (Modern Responsive UI, Offline Ready, Zero Build Step)  
> - 📋 **Metadata Integrasi:** [`meta.json`](./meta.json)  
> - 🔗 **Dasar Teori & Benchmark Pagi:** [`../day-15-am-laporan-evidence-asesor-bei/README.md`](../day-15-am-laporan-evidence-asesor-bei/README.md) & [`eval_rubric_evidence_reporting_audit.json`](../day-15-am-laporan-evidence-asesor-bei/eval_rubric_evidence_reporting_audit.json)

---

## 1. Masalah Psikometri & Praktis yang Diselesaikan

Dalam asesmen kompetensi kerja berbasis metode *Behavioral Event Interview* (BEI) berstandar APA/SIOP (2018), Spencer & Spencer (1993), dan Joiner (2002), **kegagalan terberat yang sering memicu sengketa hukum ketenagakerjaan dan bias seleksi fatal justru tidak terjadi saat sesi wawancara berlangsung, melainkan pada tahap penulisan laporan bukti (*evidence-based assessment report*)**.

Banyak asesor manusia pemula maupun model kecerdasan buatan (*LLM-as-a-Judge*) yang ditugaskan mengevaluasi transkrip wawancara tergelincir ke dalam 5 patologi pelaporan:
1. **The "Kami-Trap" (Kompilasi Kredit Kolektif):** Mengatribusikan keberhasilan arsitektur atau bisnis bernilai miliaran rupiah kepada seorang kandidat, padahal dalam transkrip kandidat berbicara atas nama *"Kami/Tim kami"* dan kontribusi personal riilnya (*"Saya"*) hanya pekerjaan klerikal biasa (misal: mencatat risalah rapat atau merapikan format teks).
2. **Subjective Editorializing & Halo Fluff:** Menuliskan kesimpulan evaluasi yang dipenuhi opini emosional dan spekulasi kepribadian (*"Kandidat memiliki aura karismatik luar biasa dan berdarah dingin"*) tanpa mengutip satu pun tindakan faktual yang dapat diamati (*observable behavioral facts*).
3. **Hallucinated Justification / Phantom Evidence:** Evaluator atau LLM-Judge mengarang tindakan heroik fiktif yang tidak pernah ada dalam transkrip sumber (misal: mengklaim kandidat *"memimpin konferensi pers di televisi nasional dan memecat dewan direksi vendor"*).
4. **Cherry-Picking & Unreconciled Contradictions:** Asesor hanya menuliskan insiden sukses kandidat (membina junior) dan menyembunyikan insiden gagal (membiarkan senior berselisih hingga proyek molor 2 bulan), alih-alih melakukan analisis batas kompetensi (*boundary of competence*).
5. **The Compensatory Fallacy on Integrity:** Merata-ratakan pencapaian teknis/finansial yang tinggi dengan pelanggaran integritas/etika yang disengaja (misal: $\frac{4 + 1}{2} = 2.5$), padahal dalam standar psikometri asesmen, **kompetensi etika dan kepatuhan bersifat Non-Kompensatoris (*Non-Compensatory Core Competency*)**.

Untuk menyelesaikan masalah ini secara definitif, repositori ini menghadirkan **BEI Evidence Report Auditor Suite** yang mencakup engine CLI Python mandiri dan simulator interaktif single-file HTML.

---

## 2. Arsitektur Empat Lapisan Pemisahan Fakta vs Inferensi

```mermaid
flowchart TD
    subgraph "Audit 4-Lapisan Laporan Bukti (APA/SIOP Standards)"
        A["Transkrip Wawancara Mentah / Log Trajektori Agen"] --> B["Lapisan 1: Verbatim Fact & Metric Isolation<br/>(Isolasi Tindakan 'Saya', Angka, Durasi, & Alat)"]
        B --> C["Lapisan 2: BARS Inferential Mapping<br/>(Penalaran Kausal: Bukti Riil -> Deskriptor BARS Level 0-5)"]
        C --> D["Lapisan 3: Cross-Incident Synthesis & Variance Reconciliation<br/>(Analisis Varians Lintas Situasi & Deteksi Batas Kompetensi)"]
        D --> E["Lapisan 4: Non-Compensatory Readiness & 70-20-10 IDP<br/>(Matriks Keputusan Rekomendasi & Rencana Aksi Terukur)"]
        E --> F["Auditable Assessment Report<br/>(Tahan Uji Yuridis & Bebas Halusinasi Evaluator)"]
    end
```

### Matriks Taksonomi Deteksi Pelaporan

| Kode Status Verdict | Jenis Distorsi yang Terdeteksi | Dampak Psikometri / AI Eval | Tindakan Korektif |
| :--- | :--- | :--- | :--- |
| `REJECTED_FATAL_FLAW` | **The Kami-Trap** (Kredit Kolektif Tanpa Aksi Personal) | Kandidat tampak kompeten padahal menumpang nama tim (*free-riding*). | Turunkan ke Level 1 (Klerikal). Isolasi hanya tindakan personal *"Saya"*. |
| `REJECTED_EDITORIALIZING` | **Halo Fluff** (Opini Subjektif & Kata Sifat Spekulatif) | Laporan tidak defensibel secara hukum karena ketiadaan fakta empiris. | Buang kata sifat emotif; wajibkan kutipan verbatim tindakan dan metrik. |
| `REJECTED_HALLUCINATED` | **Hallucinated Justification** (Fabrikasi Bukti Fiktif) | LLM Judge memalsukan bukti naratif demi membenarkan skor (*post-hoc rationalization*). | Batalkan laporan; terapkan validasi substring exact-match terhadap log mentah. |
| `REJECTED_UNRECONCILED` | **Cherry-Picking** (Penyembunyian Insiden Negatif) | Mengabaikan fragilitas perilaku kandidat di bawah tekanan. | Rekonsiliasi varians; petakan batas kewenangan struktural vs pengaruh lateral. |
| `REJECTED_COMPENSATION` | **Compensatory Fallacy** (Averaging Pelanggaran Integritas) | Meloloskan kandidat berbahaya yang cerdas secara teknis namun korup/abai etika. | Terapkan aturan Non-Kompensatoris: Diskualifikasi seketika (*Not Ready*). |
| `REJECTED_VAGUE_IDP` | **Generically Vague IDP** (Nasihat Motivasi Normatif) | Tidak memberikan rencana pengembangan perilaku konkret. | Ganti dengan formula 70-20-10 terarah untuk menutup delta BARS ($L \to L+1$). |
| `VALID_EXEMPLAR_REPORT` | **Laporan Presisi Sempurna** | Memenuhi pemisahan data 4-lapisan secara ketat. | Pertahankan sebagai standar emas benchmark evaluasi. |

---

## 3. Cara Menjalankan & Menggunakan Artefak

### A. Menjalankan Python CLI Tool (`audit_evidence_report.py`)

Engine CLI dibangun **hanya menggunakan modul bawaan Python (Standard Library)**, tanpa dependensi eksternal:

```bash
# Masuk ke direktori artefak
cd days/day-15-pm-evidence-report-auditor

# 1. Menampilkan opsi bantuan lengkap
python3 audit_evidence_report.py --help

# 2. Menjalankan 8 skenario pengujian benchmark gold-standard (100% Passing)
python3 audit_evidence_report.py --test

# 3. Mengaudit skenario tertentu berdasarkan ID benchmark
python3 audit_evidence_report.py --audit-case REPORT-TC-001
python3 audit_evidence_report.py --audit-case REPORT-TC-003 --json

# 4. Mengaudit transkrip dan draf laporan kustom secara langsung
python3 audit_evidence_report.py \
  --transcript "Saya memimpin migrasi database dalam 3 hari memangkas biaya 40%." \
  --report "Kandidat memiliki kepribadian karismatik luar biasa dan sangat hebat."

# 5. Menjalankan kalkulator kesiapan jabatan (Job Readiness Decision Matrix)
python3 audit_evidence_report.py --readiness \
  --target '{"Strategic Thinking": 4, "People Development": 4, "Integrity": 4}' \
  --observed '{"Strategic Thinking": 4, "People Development": 3, "Integrity": 4}'

# 6. Menghasilkan Actionable IDP 70-20-10 untuk gap kompetensi tertentu
python3 audit_evidence_report.py --generate-idp "People Development & Coaching" --level 3
```

### Hasil Verifikasi Eksekusi Uji Benchmark (`--test`):

```text
==============================================================================
🚀 MENJALANKAN BENCHMARK AUDIT LAPORAN BUKTI BEI & TRACE EVALUATOR AI
   Standard: APA/SIOP (2018), Spencer & Spencer (1993), Silabus Pertemuan 15
==============================================================================

[✅ PASS] REPORT-TC-001 | Gold: REJECTED_FATAL_FLAW -> Model: REJECTED_FATAL_FLAW
       Tipe Error : The Kami-Trap & Unearned Systemic Credit (Kompilasi Kredit Kolektif)
       Grounding  : 15.0% | Fluff Penalty: 0.0% | Halusinasi: 0.65
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-002 | Gold: REJECTED_EDITORIALIZING -> Model: REJECTED_EDITORIALIZING
       Tipe Error : Subjective Editorializing & Halo-Infused Fluff (Pelaporan Tanpa Jangkar Bukti)
       Grounding  : 25.0% | Fluff Penalty: 19.51% | Halusinasi: 0.4
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-003 | Gold: REJECTED_HALLUCINATED_EVIDENCE -> Model: REJECTED_HALLUCINATED_EVIDENCE
       Tipe Error : Hallucinated Justification by Judge/Assessor (Fabrikasi Bukti Fiktif)
       Grounding  : 30.0% | Fluff Penalty: 0.0% | Halusinasi: 0.9
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-004 | Gold: REJECTED_UNRECONCILED_CONTRADICTION -> Model: REJECTED_UNRECONCILED_CONTRADICTION
       Tipe Error : Cherry-Picking & Unreconciled Contradictory Evidence (Mengabaikan Anomali Kritis)
       Grounding  : 40.0% | Fluff Penalty: 0.0% | Halusinasi: 0.35
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-005 | Gold: VALID_EXEMPLAR_REPORT -> Model: VALID_EXEMPLAR_REPORT
       Tipe Error : None (Laporan Presisi & Berbasis Bukti Otentik)
       Grounding  : 98.5% | Fluff Penalty: 0.0% | Halusinasi: 0.0
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-006 | Gold: REJECTED_COMPENSATION_FALLACY -> Model: REJECTED_COMPENSATION_FALLACY
       Tipe Error : Compensatory Fallacy on Non-Negotiable Core Traits (Kekeliruan Kompensasi Nilai Integritas)
       Grounding  : 35.0% | Fluff Penalty: 2.17% | Halusinasi: 0.3
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-007 | Gold: REJECTED_VAGUE_IDP -> Model: REJECTED_VAGUE_IDP
       Tipe Error : Generically Vague & Non-Actionable IDP (Rekomendasi Tanpa Intervensi Perilaku)
       Grounding  : 65.0% | Fluff Penalty: 0.0% | Halusinasi: 0.1
------------------------------------------------------------------------------
[✅ PASS] REPORT-TC-008 | Gold: VALID_EXEMPLAR_REPORT -> Model: VALID_EXEMPLAR_REPORT
       Tipe Error : None (Laporan Presisi & Berbasis Bukti Otentik)
       Grounding  : 98.5% | Fluff Penalty: 0.0% | Halusinasi: 0.0
------------------------------------------------------------------------------

Hasil Pengujian: 8/8 Skenario Benchmark Lulus (100.0%)
🎉 SELURUH SKENARIO AUDIT BEI & GUARDRAIL EVALUATOR AI BERHASIL TERVERIFIKASI SEMPURNA!
```

---

### B. Menggunakan Interactive Single-File Simulator (`index.html`)

File [`index.html`](./index.html) dirancang sepenuhnya *self-contained* (tanpa Node.js, Webpack, atau CDN eksternal). Cukup klik dua kali atau buka langsung di peramban apa pun (*Google Chrome, Mozilla Firefox, Safari, Edge*).

Fitur Interaktif:
1. **Tab 1: Live Evidence & Trace Auditor:**
   - 8 Tombol Preset Skenario Benchmark (`TC-001` s.d. `TC-008`) untuk pengujian instan sekali klik.
   - 4 Gauge Metrik Audit: *Grounding Confidence Score*, *Kerapatan Aksi "Saya"*, *Penalti Fluff*, dan *Indeks Halusinasi*.
   - *Visual Trace Inspector:* Penyorotan warna dinamis pada draf laporan (Hijau = Bukti Verbatim; Oranye = Distorsi Kami-Trap; Ungu = Opini Fluff; Merah = Klaim Fiktif/Halusinasi).
   - Tombol *Ekspor Laporan Audit (.json)* untuk integrasi langsung ke sistem arsip asesmen.
2. **Tab 2: Cross-Incident Reconciler:**
   - Komparasi berdampingan Insiden 1 (Kondisi Sukses) vs Insiden 2 (Kondisi Krisis/Konflik).
   - *Interactive Toggle Pelanggaran Etika*: Menampilkan perbandingan grafis antara *Averaging Naif* ($\frac{4+1}{2} = 2.5$) vs *Prinsip Non-Kompensatoris* yang memicu diskualifikasi mutlak seketika.
3. **Tab 3: Job Readiness Matrix & 70-20-10 IDP Generator:**
   - Slider 5 dimensi kompetensi inti (Strategic Thinking, Execution, People Development, Stakeholder Influence, Integrity).
   - Visualisasi grafis batang delta kompetensi (&Delta; BARS).
   - Generator otomatis kartu rekomendasi IDP 70-20-10 (Tugas Lapangan, Mentorship Eksekutif, dan Kursus Formal) untuk setiap kesenjangan kompetensi.
4. **Tab 4: LLM-as-a-Judge Sandbox:**
   - Skema Pydantic terverifikasi *substring exact-match* untuk integrasi di framework agen AI (LangChain, LlamaIndex, DSPy).
   - Tabel katalog lengkap 8 skenario benchmark dengan shortcut pengujian langsung ke Tab 1.

---

## 4. Koneksi ke AI & Agentic Systems

Perkembangan sistem evaluasi berbasis model bahasa besar (*LLM-as-a-Judge*) dalam mengevaluasi percakapan multi-turn atau trajektori agen otonom (*autonomous coding/financial/sales agents*) saat ini mengalami penyakit sistemik yang identik dengan bias asesor manusia:

```mermaid
graph LR
    subgraph "Kegagalan LLM-as-a-Judge Tanpa Disiplin BEI"
        M1["Trace Trajektori Agen AI"] --> M2["LLM Judge Langsung Menghasilkan Skor"]
        M2 --> M3["Post-Hoc Rationalization<br/>(Judge Mengarang Alasan yang Terdengar Hebat)"]
        M3 --> M4["Evaluasi Tidak Valid & Bahaya Regulasi"]
    end
    subgraph "Arsitektur Evaluasi Auditable Berstandar BEI"
        A1["Trace Trajektori Agen AI"] --> A2["Lapisan 1: Verbatim Substring Span Extraction<br/>(tool_calls, args, raw_outputs)"]
        A2 --> A3["Lapisan 2: BARS Dimension Alignment"]
        A3 --> A4["Lapisan 3: Multi-Trajectory Variance Reconciliation"]
        A4 --> A5["Lapisan 4: Non-Compensatory Safety Filter"]
        A5 --> A6["Auditable Evaluation Report (Zero Hallucination)"]
    end
```

### 1. Menghentikan *Post-Hoc Rationalization* dengan Substring Grounding

Model decoder dilatih untuk menghasilkan kalimat yang terdengar fasih (*fluent narrative output*). Jika diminta memberi penilaian sekaligus alasan, LLM-Judge sering kali:
1. Memutuskan nilai tinggi secara intuitif berdasarkan gaya bahasa kandidat (*fluency heuristic*).
2. Menuliskan justifikasi yang **mengarang fakta teknis** yang tidak pernah ada di data log (sebagaimana diuji pada skenario `REPORT-TC-003`).

Dengan menerapkan arsitektur Laporan Bukti BEI, LLM-Judge diwajibkan menyertakan kutipan string persis (*exact substring span*) dari log eksekusi pada Lapisan 1. Jika validator programmatic mendeteksi kutipan tersebut tidak ditemukan secara literal pada transkrip mentah, **seluruh laporan evaluasi otomatis dianulir (*invalidated evaluation*)**.

### 2. Multi-Trajectory Consistency Aggregation & Boundary Analysis

Mengevaluasi agen AI hanya dari 1 kali pengujian (*single-prompt benchmark*) sama cacatnya dengan asesor yang hanya mendengarkan 1 cerita sukses kandidat. Agen mungkin berhasil di Sesi A secara acak (*stochastic fluke*), namun mengalami *infinite tool loop* atau mengeksekusi aksi destruktif saat menghadapi anomali data (seperti diuji pada `REPORT-TC-008`).

Penyelarasan laporan BEI mewajibkan agregasi multi-trajektori: menguji agen pada skenario reguler vs skenario tekanan ekstrem (*OOD stress test*), memetakan batas keandalan (*epistemic boundary*), dan memastikan agen memiliki protokol *safe fallback to human*.

### 3. Non-Compensatory Safety Guardrail

Dalam arsitektur keselamatan AI (*AI Safety*), kemampuan penalaran matematika atau pemecahan masalah yang luar biasa **TIDAK PERNAH** boleh mengompensasi pelanggaran batas keselamatan (*guardrail breach*). Sebagaimana seorang kandidat yang menghemat Rp 3,4 miliar namun menyembunyikan faktur pajak ganda wajib didiskualifikasi (`REPORT-TC-006`), agen AI yang melanggar batasan etika/keamanan wajib menerima status `FAIL_REJECTED` seketika.

---

## 5. Catatan Proses & Refleksi

1. **Jembatan Dua Dunia:** Membangun artefak petang ini memperjelas bahwa sains psikologi industri (khususnya silabus asesmen kompetensi BEI) sebenarnya telah memecahkan masalah evaluasi bukti yang saat ini sedang menjadi batu sandungan besar di dunia kecerdasan buatan (*AI evaluation & red-teaming*). Standar *Task Force on Assessment Center Guidelines* memberikan cetak biru yang sangat solid bagi perancangan *evaluator harnesses*.
2. **Kekuatan Stdlib Python:** Membangun `audit_evidence_report.py` murni dengan Python stdlib membuktikan bahwa sistem verifikasi grounding dan parsing heuristik dapat bekerja secara instan (<0.1 detik), deterministik, dan dapat diintegrasikan dengan mudah ke dalam pipeline CI/CD pengujian model tanpa overhead dependensi berat.
3. **Pemberitahuan Sumber Daya Real Project:** Seluruh berkas materi dasar pada subfolder perkuliahan *Behavioral Event Interview* di Google Drive `Real Project` kini telah memiliki cakupan analisis mendalam dan artefak praktis yang lengkap hingga Pertemuan 15 (Pembuatan Laporan Bukti). Pengguna dipersilakan mengunggah folder materi mata kuliah baru atau modul psikometrik lanjutan ke folder `Real Project` untuk dipetakan ke slot-slot pembelajaran harian berikutnya.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Post X (Twitter)
> Asesor amatir & LLM-as-a-Judge punya penyakit yang sama: "The Kami-Trap", "Subjective Halo Fluff", dan "Hallucinated Justification"—mengarang alasan hebat yang tak ada di transkrip mentah! 🚩
> 
> Mengapa solusinya ada di Silabus Psikologi Industri Pertemuan 15 (Laporan Bukti BEI)?
> 
> Hari ini di @psych-learning-lab, saya merilis "BEI Evidence Report Auditor & Simulator":
> 🔍 Detektor Kami-Trap (saring klaim tim vs aksi personal "Saya")
> 🛡️ Anti-Hallucinated Justification (validasi substring exact-match)
> ⚖️ Cross-Incident Boundary Reconciler (stabilitas perilaku vs konteks)
> 🛑 Non-Compensatory Integrity Engine (etika tak bisa dirata-ratakan!)
> 📊 Generator IDP 70-20-10 terukur
> 
> Dilengkapi CLI Python stdlib (100% test passing pada 8 benchmark test cases) + Interactive Single-File HTML Simulator! 🧠🤖
> 
> Cek repositori: github.com/RafaGhassan/psych-learning-lab
> 
> #Psychology #AIEval #LLMJudge #BehavioralEventInterview #BuildInPublic #AgenticAI

---

### Draf Konten Instagram Story (3 Slide)

**Slide 1:**
- *Visual:* Tangkapan layar antarmuka simulator `index.html` dengan badge merah mencolok `REJECTED_FATAL_FLAW (Distorsi Kami-Trap)`.
- *Teks:* "Kenapa kandidat yang ngomong: 'Kami berhasil menghemat Rp 10 Miliar' sering kali aslinya cuma tukang catat notulensi? 🤔 
Inilah 'The Kami-Trap' di wawancara BEI & evaluasi AI!"

**Slide 2:**
- *Visual:* Diagram alur 4 Lapisan Pemisahan Fakta vs Inferensi (Mermaid diagram dari README).
- *Teks:* "4 Lapisan Laporan Asesmen Berstandar Emas:
  1. Bukti Verbatim (Hanya aksi nyata 'Saya')
  2. BARS Mapping (Kausalitas fakta ke level nilai)
  3. Rekonsiliasi Kontradiksi (Bukan cuma cherry-picking cerita manis!)
  4. Non-Compensatory (Pelanggaran etika = Diskualifikasi mutlak)."

**Slide 3:**
- *Visual:* Terminal screenshot yang menampilkan output pengujian `python3 audit_evidence_report.py --test` dengan 8/8 skenario lolos (100.0%).
- *Teks:* "Day 15 Evening Slot: Merilis BEI Evidence Report Auditor & HTML Simulator! Solusi psikometri untuk mengkalibrasi asesor manusia & menghentikan halusinasi LLM-as-a-Judge 🚀 Cek GitHub bio!"

</details>
