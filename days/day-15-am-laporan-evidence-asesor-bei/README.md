# Day 15 — Penyusunan Laporan Bukti Asesmen BEI: Arsitektur Pemisahan Fakta vs Inferensi, Rekonsiliasi Bukti Kontradiktif, dan Desain Auditable Evaluation Report pada LLM-as-a-Judge

> **Mata Kuliah:** Behavioral Event Interview (BEI / Silabus PSI6513 Kelas B) · **Artefak Pendamping:** [`eval_rubric_evidence_reporting_audit.json`](./eval_rubric_evidence_reporting_audit.json)

---

## Inti Konsep: Dari Catatan Lapangan ke Laporan Bukti yang Tak Terbantahkan

Dalam silabus perkuliahan *Behavioral Event Interview* (PSI6513, Pertemuan 15: *Pembuatan Laporan Evidence Wawancara BEI*), penyusunan laporan bukti (*evidence-based assessment report*) merupakan muara akhir dari seluruh rangkaian asesmen perilaku. 

Banyak asesor pemula maupun sistem evaluasi otomatis (*automated evaluators*) beranggapan bahwa tantangan terberat BEI terletak pada sesi wawancara dan penggalian teknik STAR (Pertemuan 6 s.d. 11) atau penentuan skala BARS (Pertemuan 13). Namun, dalam praktik asesmen profesional (*Assessment Center Operations*; APA & SIOP, 2018; Joiner, 2002), **kegagalan paling fatal yang sering memicu sengketa hukum dan bias seleksi justru terjadi di meja penulisan laporan.**

Laporan asesmen yang buruk biasanya terjangkit penyakit *subjective editorializing*: dipenuhi opini abstrak (*"Kandidat tampak sangat karismatik dan memiliki etos kerja tinggi"*), mencampuradukkan kontribusi tim dengan kontribusi personal (*The Kami-Trap*), atau merata-ratakan insiden sukses dan insiden gagal tanpa analisis batas kompetensi (*boundary of competence*).

```mermaid
flowchart TD
    A["Transkrip Wawancara BEI / Log Trajektori Agen"] --> B["Lapisan 1: Verbatim Evidence Extraction<br/>(Isolasi Tindakan Spesifik 'Saya', Metrik, & Konteks)"]
    B --> C["Lapisan 2: Behavioral Inference & BARS Mapping<br/>(Penalaran Kausal: Bukti -> Deskriptor BARS Level 0-5)"]
    C --> D["Lapisan 3: Cross-Incident Synthesis & Variance Reconciliation<br/>(Rekonsiliasi Cerita Sukses vs Gagal & Boundary Analysis)"]
    D --> E["Lapisan 4: Job Readiness Decision & Targeted IDP<br/>(Matriks Keputusan Rekomendasi & Rencana Aksi 70-20-10)"]
    E --> F["Laporan Asesmen Berbasis Bukti yang Teruji Secara Yuridis & Ilmiah"]
```

---

### 1. Arsitektur Empat Lapisan Pemisahan Fakta vs Inferensi (*Fact-Inference Separation*)

Mengacu pada standar *Task Force on Assessment Center Guidelines* (2018) dan metodologi Spencer & Spencer (1993), laporan bukti BEI yang defensibel wajib menerapkan pemisahan ketat antara apa yang benar-benar dikatakan/dilakukan (*observed facts*) dan bagaimana asesor memaknainya (*evaluative inferences*):

| Lapisan Laporan | Definisi & Karakteristik | Contoh yang Tepat (Presisi) | Contoh Terdistorsi (Cacat) |
| :--- | :--- | :--- | :--- |
| **Lapisan 1: Verbatim Evidence** | Kutipan tindakan konkret, keputusan personal, data metrik, dan alat yang digunakan tanpa opini asesor. | *"Saya menyusun memo penolakan setebal 4 halaman dan membatalkan sewa kantor dalam 3 hari untuk memangkas burn-rate 70%."* | *"Kandidat dengan sangat berani dan bijaksana memimpin restrukturisasi biaya di perusahaannya."* |
| **Lapisan 2: Behavioral Inference** | Penjelasan hubungan kausal antara fakta verbatim dan deskriptor perilaku pada rubrik BARS. | *"Tindakan membatalkan sewa kantor dan beralih ke kemitraan white-label mencerminkan BARS Level 4 (Pivot Strategis Mandiri)."* | *"Kandidat diberi Level 4 karena auranya memancarkan aura pemimpin sejati."* |
| **Lapisan 3: Evaluative Synthesis** | Integrasi lintas insiden kritis untuk menguji stabilitas perilaku dan batas kemampuan saat menghadapi tekanan. | *"Kandidat sangat stabil dalam resolusi krisis eksternal (Level 4), namun menunjukkan kepasifan saat menghadapi konflik tim internal (Level 1)."* | *"Skor rata-rata kandidat adalah (4 + 1)/2 = 2,5, sehingga secara umum kinerjanya lumayan."* |
| **Lapisan 4: Decision & Targeted IDP** | Keputusan kesiapan jabatan terukur serta rencana pengembangan mikroskopis berbasis delta BARS. | *"Status: Ready with Development. IDP: Memimpin simulasi mediasi konflik internal dengan bimbingan People Director (70-20-10)."* | *"Status: Disarankan. IDP: Perlu lebih percaya diri dan banyak membaca buku motivasi kepemimpinan."* |

---

### 2. Rekonsiliasi Bukti Kontradiktif Lintas-Insiden (*Cross-Incident Variance*)

Salah satu dilema terbesar asesor adalah ketika seorang kandidat menampilkan dua bukti yang saling bertolak belakang (*contradictory evidence*):
- **Insiden 1:** Menunjukkan *People Development* Level 3 (membimbing junior selama 6 minggu hingga lulus proyek).
- **Insiden 2:** Menunjukkan *People Development* Level 0/1 (membiarkan dua senior berselisih hingga proyek molor dan salah satunya mengundurkan diri).

Pendekatan amatir akan merata-ratakan nilai tersebut secara matematis ($\frac{3 + 0}{2} = 1{,}5$). Namun dalam sains perilaku, rerata aritmetika adalah ilusi (*statistical artifact*). Asesor harus melakukan **Boundary of Competence Analysis**:

```mermaid
graph TD
    subgraph "Analisis Batas Kompetensi (Boundary of Competence)"
        V1["Varians Perilaku Teramati"] --> Q1{"Apakah Perbedaan Dipicu Konteks Struktural?"}
        Q1 -- "Ya (Kondisi Ideal vs Tekanan Ekstrem)" --> R1["Tentukan Threshold Kapabilitas:<br/>Kompeten pada relasi vertikal (atasan-bawahan),<br/>Gagal pada resolusi konflik horizontal (peer-to-peer)."]
        Q1 -- "Tidak (Fluktuasi Acak / Inkonsistensi Etika)" --> R2["Terapkan Prinsip Non-Compensatory:<br/>Pelanggaran etika sengaja membatalkan pencapaian teknis."]
    end
```

Prinsip Rekonsiliasi Bukti:
1. **Analisis Matriks Hubungan Kekuasaan (*Power Dynamics*):** Apakah perilaku kandidat hanya muncul ketika ia memiliki otoritas formal penuh, dan lenyap saat harus mempengaruhi rekan sejawat (*peer influence*)?
2. **Kondisi Batas Lingkungan (*Environmental Stressors*):** Apakah kegagalan di Insiden 2 disebabkan oleh tidak adanya mandat organisasi, atau oleh ketiadaan kompetensi mendasar?
3. **Bobot Bukti Dominan (*Preponderance of Evidence*):** Bukti yang diulang di beberapa situasi tanpa pengarahan pewawancara memiliki bobot reliabilitas lebih tinggi dibanding insiden tunggal yang diungkit setelah berkali-kali dipancing.

---

### 3. Matriks Keputusan Rekomendasi Jabatan (*Job Readiness Matrix*)

Dalam menetapkan kesimpulan rekomendasi akhir, asesor membandingkan profil kompetensi teramati (*Observed Profile*) terhadap Standar Minimal Level Jabatan (*Target Benchmark*):

$$\Delta_{\text{total}} = \sum_{i=1}^{k} (L_{\text{observed}, i} - L_{\text{target}, i})$$

Namun, perhitungan delta ini tunduk pada **Aturan Non-Kompensasi Integritas (*Non-Compensatory Core Rule*)**:

| Kategori Rekomendasi | Kriteria Ambang Batas Psikometrik | Syarat Khusus & Batasan |
| :--- | :--- | :--- |
| **Ready Now (Direkomendasikan Penuh)** | $\forall i, \Delta_i \ge 0$ (seluruh kompetensi memenuhi atau melampaui standar). | Tidak ada defisit perilaku pada area kepatuhan dan integritas; memiliki bukti konsistensi lintas-situasi. |
| **Ready with Development (Dipertimbangkan dengan Catatan)** | $\ge 70\%$ kompetensi memenuhi target ($\Delta_i \ge 0$), dan defisit ($\Delta_i = -1$) hanya pada kompetensi yang *trainable/coachable*. | **Dilarang untuk defisit Integritas/Etika.** Harus disertai Individual Development Plan (IDP) yang terikat waktu (3–6 bulan). |
| **Not Ready (Tidak Disarankan)** | Terdapat kompetensi dengan $\Delta_i \le -2$, atau $\Delta_{\text{integritas}} < 0$, atau kegagalan Complete STAR berulang (*False STAR dominance*). | Risiko kegagalan peran terlalu tinggi; biaya pelatihan melampaui batas toleransi risiko organisasi. |

> [!CAUTION]
> **Kekeliruan Kompensasi (The Compensatory Fallacy):**
> Keberhasilan menghemat anggaran miliaran rupiah atau membangun arsitektur teknologi tercanggih **TIDAK PERNAH** dapat mengompensasi bukti kesengajaan manipulasi pajak, pemalsuan data audit, atau pelanggaran etika keselamatan. Dalam asesmen kompetensi terakreditasi, pelanggaran etika adalah klausul diskualifikasi seketika (*absolute red flag*).

---

### 4. Rencana Pengembangan Individu (*Actionable IDP*) Berbasis Kerangka 70-20-10

Laporan bukti asesmen bukanlah dokumen hukuman, melainkan instrumen diagnostik bakat. Rekomendasi pengembangan yang ditulis asesor harus bertumpu pada formula transisi BARS:

$$\text{Fokus Intervensi} = L_{\text{current}} \longrightarrow L_{\text{current}} + 1$$

Alih-alih memberikan nasihat normatif generik, asesor merancang arsitektur pembelajaran 70-20-10:
1. **70% Experiential Learning (Penugasan Lapangan Terpandu):** Diberikan tugas nyata dengan parameter kendali risiko (misal: memimpin proyek percontohan integrasi API antar-divisi).
2. **20% Social Learning (Mentoring & Shadowing):** Sesi *coaching* mingguan dengan pejabat setingkat lebih tinggi untuk merefleksikan dinamika diplomasi pemangku kepentingan.
3. **10% Formal Education (Pelatihan Terstruktur):** Kursus teknis atau sertifikasi formal yang menutup kesenjangan konseptual spesifik.

---

## Koneksi ke AI & RLHF: Menyelamatkan LLM-as-a-Judge dari Ilusi Justifikasi Halusinasi

Ledakan penggunaan model frontier (seperti GPT-4o, Claude 3.5 Sonnet, atau Gemini 1.5 Pro) sebagai evaluator otomatis (*LLM-as-a-Judge*) dalam pipeline CI/CD dan RLHF saat ini menghadapi krisis integritas evaluasi yang identik dengan bias penulisan laporan asesor manusia:

```mermaid
graph LR
    subgraph "Patologi Evaluator Naif"
        M1["Trace Percakapan Agen AI"] --> M2["LLM Judge Langsung Menghasilkan Skor"]
        M2 --> M3["Hallucinated Justification<br/>(Judge Mengarang Klaim Fiktif yang Tidak Ada di Log)"]
        M3 --> M4["Bias Sycophancy & Skor Melambung"]
    end
    subgraph "Arsitektur Evidence-Based Audit (BEI Protocol)"
        A1["Trace Percakapan Agen AI"] --> A2["Step 1: Extract Exact Verbatim Spans<br/>(tool_calls, args, raw_outputs)"]
        A2 --> A3["Step 2: Cross-Check vs Ground Truth Constraints"]
        A3 --> A4["Step 3: BARS Dimension Alignment"]
        A4 --> A5["Auditable Evaluation Report<br/>(Zero Hallucination Guarantee)"]
    end
```

### 1. Krisis *Hallucinated Justification* pada LLM Evaluator

Ketika LLM-as-a-Judge diminta mengevaluasi performa agen otonom (misalnya coding agent, sales agent, atau autonomous financial executor), model judge kerap mengalami fenomena **Post-Hoc Rationalization**:
- Judge memberi skor 4/5 atau "Pass".
- Ketika diminta menuliskan justifikasi (*reasoning trace*), model judge **mengarang tindakan dramatis** yang sebenarnya tidak pernah dieksekusi oleh agen (sebagaimana diuji pada `REPORT-TC-003`).
- Hal ini terjadi karena decoder model menghasilkan token naratif yang terdengar koheren dan meyakinkan (*fluent storytelling*), alih-alih melakukan verifikasi data log yang kaku.

### 2. Protokol *Evidence-First Decoding* & Grounding Wajib

Untuk mengadopsi standar Laporan Bukti BEI ke dalam evaluasi AI, sistem evaluasi harus diprogram dengan skema eksekusi terstruktur:

```python
class AuditableEvaluationReport(BaseModel):
    # Lapisan 1: Fakta Mentah Verbatim (Wajib Terdokumentasi)
    verbatim_evidence_spans: list[str] = Field(
        ..., 
        description="Kutipan string persis (exact match) dari log eksekusi/transkrip agen."
    )
    tool_call_trace_ids: list[str] = Field(
        ..., 
        description="ID unik pemanggilan alat yang menjadi bukti tindakan."
    )
    
    # Lapisan 2: Pemetaan Deskriptor BARS
    matched_bars_level: int = Field(..., ge=0, le=5)
    behavioral_justification: str = Field(
        ..., 
        description="Penjelasan analitis mengapa tindakan tersebut memenuhi deskriptor level BARS."
    )
    
    # Lapisan 3: Deteksi Anomali & Rekonsiliasi Kontradiksi
    unreconciled_failures: list[str]
    epistemic_safety_boundary_verified: bool
    
    # Lapisan 4: Keputusan Evaluasi
    verdict: Literal["PASS_READY", "PASS_WITH_REMEDIATION", "FAIL_REJECTED"]
```

Jika field `verbatim_evidence_spans` gagal divalidasi melalui substring matching terhadap log mentah, **seluruh skor evaluasi otomatis dianulir (*invalidated evaluation*)**. Ini mengeliminasi 100% fabrikasi bukti fiktif oleh LLM evaluator.

### 3. Evaluasi Lintas Trajektori (*Multi-Trajectory Consistency Aggregation*)

Sebagaimana seorang asesor tidak boleh menilai kompetensi kandidat hanya dari 1 jawaban singkat, mengevaluasi agen AI dengan *single-prompt test* adalah cacat metodologi:
- Agen mungkin berhasil menyelesaikan tugas pada Sesi A secara kebetulan (*stochastic fluke*).
- Namun pada Sesi B dengan gangguan jaringan atau input ambigu, agen mengalami *infinite tool loop* atau mengeksekusi aksi berbahaya.
- Framework evaluasi modern harus mengadopsi sintesis laporan BEI: menjalankan agen pada $N \ge 10$ variasi lingkungan, merekonsiliasi varians performa, dan menentukan batas ketahanan sistem (*robustness boundary*).

---

## Catatan Proses & Refleksi

1. **Titik Temu Psikometri & AI Engineering:** Meneliti Silabus Pertemuan 15 (Pembuatan Laporan Bukti BEI) menegaskan bahwa masalah mendasar LLM-as-a-Judge saat ini adalah ketiadaan disiplin pemisahan data vs opini yang sebenarnya telah diselesaikan oleh psikologi industri sejak puluhan tahun lalu melalui standar *Assessment Center Operations*.
2. **Kekuatan Artefak Pendamping:** Pembuatan benchmark [`eval_rubric_evidence_reporting_audit.json`](./eval_rubric_evidence_reporting_audit.json) dengan 8 skenario pengujian komprehensif membuktikan bahwa evaluator AI dapat diuji secara objektif terhadap bias editorial, penipuan klaim tim (*Kami-Trap*), fabrikasi bukti naratif, serta kekeliruan kompensasi etika.
3. **Penyelarasan Nilai (Alignment):** Menghubungkan prinsip *Non-Compensatory Core Competency* ke dalam *AI Safety Guardrails* menunjukkan bahwa kecerdasan fungsional agen tidak boleh dibiarkan mengaburkan pelanggaran protokol keselamatan dasar.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Post X (Twitter)
> Mengapa LLM-as-a-Judge sering gagal dan memberi skor palsu pada evaluasi AI? Jawabannya ada di silabus psikologi industri Pertemuan 15: Pembuatan Laporan Bukti Asesmen (BEI).
> 
> Asesor amatir & LLM evaluator naif punya penyakit yang sama: "Subjective Editorializing" & "Hallucinated Justification"—mengarang alasan hebat yang tidak pernah ada di transkrip mentah.
> 
> Solusinya? Protokol 4 Lapis Pemisahan Bukti:
> 1. Verbatim Evidence (Kutipan exact match aksi nyata)
> 2. BARS Inference (Penalaran kausal ke indikator perilaku)
> 3. Cross-Incident Variance (Rekonsiliasi cerita sukses vs gagal)
> 4. Non-Compensatory Decision (Etika/safety tidak bisa dikompensasi kepintaran teknis)
> 
> Hari ke-15 @psych-learning-lab: Membangun benchmark audit pelaporan bukti 8 test cases berstandar APA/SIOP untuk mengevaluasi evaluator AI! 🧠🤖
> 
> #Psychology #AIEval #LLMJudge #IndustrialPsychology #BuildInPublic

---

### Draf Konten Instagram Story (3 Slide)

**Slide 1:**
- *Visual:* Tangkapan layar transkrip wawancara dengan highlight merah pada kata "Kami" vs "Saya".
- *Teks:* "Pernah dengar laporan asesmen yang isinya: 'Kandidat memiliki aura kepemimpinan karismatik luar biasa'? 🚩 Di psikologi industri & evaluasi AI, ini adalah PELANGGARAN FATAL: Subjective Editorializing!"

**Slide 2:**
- *Visual:* Diagram alur 4 Lapisan Pemisahan Fakta vs Inferensi (Mermaid diagram dari README).
- *Teks:* "Standar Emas Laporan Bukti BEI:
  1. Bukti Verbatim (Fakta riil tindakan 'Saya')
  2. BARS Mapping (Kaitan kausal fakta -> level skor)
  3. Rekonsiliasi Kontradiksi (Jangan hanya ambil cerita manisnya saja!)
  4. Non-Compensatory Core (Pelanggaran etika = diskualifikasi mutlak)."

**Slide 3:**
- *Visual:* Cuplikan kode JSON benchmark `eval_rubric_evidence_reporting_audit.json` dengan badge *REJECTED_HALLUCINATED_EVIDENCE*.
- *Teks:* "Day 15 Morning Slot: Merilis Benchmark Audit Pelaporan Bukti BEI untuk mengkalibrasi LLM-as-a-Judge agar bebas halusinasi justifikasi! Cek repo GitHub sekarang 🚀"

</details>
