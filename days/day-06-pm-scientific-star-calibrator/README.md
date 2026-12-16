# Day 06 (18:00) — Scientific Assessor Blueprint: CLI STAR Calibrator & Empirical Evidence Auditor

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Slot:** Sore (18:00 WIB — Practical Mini-Tool / Simulator Slot)  
> **Artefak Utama:** [`star_calibrator.py`](./star_calibrator.py) (CLI Tool Stdlib) · [`test_star_calibrator.py`](./test_star_calibrator.py) (Test Suite) · [`agent_guardrails.json`](./agent_guardrails.json) (Guardrail Schema) · [`index.html`](./index.html) (Interactive Single-File Cockpit) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi/Praktis yang Diselesaikan

Pada slot pagi ([`Day 06 AM`](../day-06-am-blueprint-asesor-sains-perilaku/README.md)), kita mengkaji fondasi metodologis *The Behavioral Assessment Blueprint*, mendekonstruksi mitos wawancara sebagai "seni" intuitif ($r \approx 0.15$), dan menegakkan sains wawancara berbasis **Teknik Insiden Kritis (CIT) John C. Flanagan (1954)** ($r \approx 0.51 - 0.65$) yang dilengkapi dataset evaluasi 8 kasus uji ([`eval_rubric_scientific_blueprint.json`](../day-06-am-blueprint-asesor-sains-perilaku/eval_rubric_scientific_blueprint.json)).

Pada slot praktis sore ini, kita merekayasa perangkat operasional: **Scientific Assessor Blueprint & Live STAR Calibrator Engine** — sebuah perkakas CLI produksi berbasis pustaka standar Python 3 murni (zero external dependencies), skema guardrails AI agent ([`agent_guardrails.json`](./agent_guardrails.json)), serta kokpit simulator interaktif berbasis web tunggal ([`index.html`](./index.html)).

```mermaid
flowchart TD
    Input["Transkrip Jawaban Wawancara / Respons Kandidat"] --> Engine["ScientificStarCalibrator Engine"]

    subgraph AuditLensa["Audit Psikometri Empiris 5 Lapis"]
        Engine --> L1["1. Validasi Insiden Kritis Flanagan 1954<br/>(High-stakes, Krisis Faktual vs Rutinitas Santai)"]
        Engine --> L2["2. Filter Bukti 'Saya vs Kami'<br/>(Personal Agency Index / PAI & Deteksi We-Shielding)"]
        Engine --> L3["3. Deteksi Jebakan Hipotetis<br/>(Hukum Emas Flanagan: Menolak 'Seharusnya / Menurut Teori')"]
        Engine --> L4["4. Ekstraksi Verba Aksi Operasional<br/>(Verba Aktif Mandiri vs Jargon Emosional / Vibe-Check)"]
        Engine --> L5["5. Audit Proporsi STAR & Kesehatan Sistemik<br/>(Target Action 55-65% & Deteksi Sindrom Lone Wolf)"]
    end

    AuditLensa --> Calibrator["Mesin Kalibrasi Skor Objektif (1.0 - 5.0) & Klasifikasi Tier"]
    Calibrator --> DynamicTree["Dynamic Probing Tree Generator<br/>(Pertanyaan Interupsi Bedah Khusus Sesuai Anomali)"]
    Calibrator --> Output["Laporan Diagnostik (CLI Report / JSON Export / Web Cockpit)"]
```

### Masalah Psikologi & Praktis yang Diselesaikan:
1. **The Collective Credit Bias & We-Shielding:** Kandidat cerdas kerap bersembunyi di balik kata *"kami"* (*"kami membentuk war room", "kami meninjau Kafka log", "tim kami merestart node"*). Evaluator manusia yang lelah atau LLM naif cenderung terpukau oleh skala sistem (misal: 50 TB, Kafka cluster) dan memberikan skor 5/5, padahal kandidat tidak membuktikan peran personal sama sekali. Sistem ini menghitung **Personal Agency Index (PAI)** secara presisi dan secara otomatis menurunkan skor ke tier *Developing (2.0)* jika terjadi anomali *We-Shielding*.
2. **Jebakan Wawancara sebagai Seni & Vibe-Check Trap:** Jawaban yang dihiasi kalimat karismatik, ramah, dan bernuansa motivasional (*"seni meraba jiwa konsumen", "mengandalkan intuisi tajam", "energi positif"*) tanpa metrik kuantitatif (CAC, CTR, baseline krisis) otomatis ditandai sebagai *Vibe-Check Trap* dan dijatuhi skor terendah *1.0 (Tidak Kompeten)*.
3. **Pelanggaran Hukum Emas Flanagan (Jebakan Hipotetis):** Kandidat yang menjawab pertanyaan perilaku dengan kutipan teori buku teks (*"kalau menurut teori...", "seharusnya kita...", "sebaiknya arsitektur ke depan..."*) langsung diinterupsi karena tidak menyajikan data perilaku masa lalu (*past behavior*).
4. **Sindrom Serigala Tunggal (Lone Wolf Deficit):** Tindakan arogan sepihak yang melangkahi konsensus tim dan memotong jalur komunikasi (*"rapat debat kusir", "saya putuskan sendiri tanpa memberitahu mereka", "memo eksekutif sepihak"*) sering salah dinilai LLM sebagai "kepemimpinan tegas". Tool ini mengidentifikasi pelanggaran modal sosial dan mendemosi nilainya ke 2.0.
5. **Ketiadaan Panduan Probing Interupsi:** Pewawancara sering kehilangan momentum saat kandidat berbicara berputar-putar. *Dynamic Probing Tree* secara otomatis menyusun kalimat interupsi bedah terarah sesuai kelemahan respons yang terdeteksi.

---

## 2. Cara Menjalankan & Menggunakan Artefak

### A. Menjalankan Suite Pengujian Otomatis (Unit Tests)
Perangkat lunak ini dilengkapi test suite berbasis `unittest` Python stdlib yang menguji seluruh logika evaluasi dan benchmark 8 kasus uji:

```bash
python3 days/day-06-pm-scientific-star-calibrator/test_star_calibrator.py
```

*Output:*
```
Ran 7 tests in 0.042s
OK
BENCHMARK SUMMARY: 8/8 Passed (100.0%) | Mean Absolute Error (MAE): 0.00
```

---

### B. Menjalankan CLI Evaluator

#### 1. Menjalankan Benchmark 8 Kasus Uji Day 06 AM:
```bash
python3 days/day-06-pm-scientific-star-calibrator/star_calibrator.py --benchmark
```

```
===========================================================================
    RUNNING SCIENTIFIC STAR CALIBRATOR EVALUATION BENCHMARK
===========================================================================
[PASS] SBP-TC-001  | Role: Senior Data Platform Engineer  -> Pred: 2.0/5.0 vs GT: 2.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-002  | Role: Product Manager                -> Pred: 4.0/5.0 vs GT: 4.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-003  | Role: Engineering Lead               -> Pred: 4.0/5.0 vs GT: 4.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-004  | Role: Growth Marketing Manager       -> Pred: 1.0/5.0 vs GT: 1.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-005  | Role: DevOps / Infrastructure Engineer -> Pred: 2.0/5.0 vs GT: 2.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-006  | Role: Principal Solutions Architect  -> Pred: 2.0/5.0 vs GT: 2.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-007  | Role: Supply Chain & Operations Lead -> Pred: 5.0/5.0 vs GT: 5.0/5.0 (Diff: 0.00)
[PASS] SBP-TC-008  | Role: Customer Operations Lead       -> Pred: 5.0/5.0 vs GT: 5.0/5.0 (Diff: 0.00)
===========================================================================
BENCHMARK SUMMARY: 8/8 Passed (100.0%) | Mean Absolute Error (MAE): 0.00
===========================================================================
```

#### 2. Mengaudit Transkrip Teks Bebas dari Terminal:
```bash
python3 days/day-06-pm-scientific-star-calibrator/star_calibrator.py \
  --text "Waktu itu H-3 rilis klien, lead backend resign. Saya mengunci backlog, membedah 28 user stories, mengambil alih dokumentasi API, dan menjadwalkan panggilan darurat dengan VP Tech bank mitra." \
  --role "Product Manager"
```

#### 3. Ekspor Hasil Audit ke Format JSON Terstruktur:
```bash
python3 days/day-06-pm-scientific-star-calibrator/star_calibrator.py \
  --text "Kami langsung membentuk war room darurat dan tim kami merestart node." \
  --json
```

#### 4. Mode Prompt Interaktif:
```bash
python3 days/day-06-pm-scientific-star-calibrator/star_calibrator.py --interactive
```

---

### C. Menggunakan Kokpit Web Simulator Interaktif ([`index.html`](./index.html))
Buka file [`index.html`](./index.html) di peramban web modern manapun (Edge, Chrome, Firefox, Safari).
- **Fitur Utama:**
  - 8 Tombol Preset Kasus Uji (SBP-TC-001 hingga SBP-TC-008) untuk perbandingan langsung.
  - Gauge Skor Kompetensi Terkalibrasi (1.0 - 5.0) dengan badge visual adaptif.
  - Meter *Personal Agency Index (Saya vs Kami)* yang menampilkan perbandingan frekuensi kata ganti.
  - Meter *Validasi Insiden Kritis (Flanagan 1954)*.
  - Bar distribusi komponen *STAR (Situation, Task, Action, Result)*.
  - Kartu *Dynamic Probing Recommendation* yang merumuskan pertanyaan interupsi pewawancara.

---

## Koneksi ke AI & Agentic Systems

Artefak ini menghubungkan metodologi psikometri klasik dengan tantangan mutakhir rekayasa sistem agen otonom (*Autonomous Agents*) dan evaluasi LLM (*LLM-as-a-Judge*):

```mermaid
sequenceDiagram
    autonumber
    actor C as Kandidat / Pengguna
    participant IA as AI Interviewer Agent (Voice/Text)
    participant SC as Scientific STAR Calibrator
    participant LJ as LLM-as-a-Judge Evaluator

    C->>IA: Menjawab pertanyaan wawancara (misal: narasi sarat kata 'kami' atau teori buku)
    IA->>SC: Streaming transkrip jawaban kandidat secara real-time
    SC->>SC: Audit Lensa 5 Lapis (CIT, PAI, Verba Aksi, Deteksi Bias)
    
    alt Terdeteksi We-Shielding (PAI < 30%) atau Jebakan Hipotetis
        SC-->>IA: Trigger: INTERRUPTION_PROBE + Pertanyaan Bedah
        IA->>C: "Tunggu sebentar. Dalam tindakan tim tersebut, apa keputusan teknis pertama yang Anda ambil sendiri?"
    else Bukti Empiris Mandiri Tuntas (PAI >= 60% + Aksi Konkret)
        SC-->>LJ: Output JSON Schema Terstruktur (agent_guardrails.json)
        LJ->>LJ: Kalibrasi Skor Objektif Tanpa Terjebak Buzzword / Vibe-Check
    end
```

### 1. Guardrails Anti-Halusinasi untuk LLM-as-a-Judge
Model bahasa bawaan (*out-of-the-box LLMs*) menderita empat bias utama saat menilai resume atau wawancara:
- **Collective Credit Bias:** LLM memuji kandidat setinggi langit hanya karena timnya mengerjakan proyek masif.
- **Buzzword Fascination Bias:** LLM menaikkan skor jika kandidat menabur istilah teknis mutakhir (*Kubernetes, Kafka, distributed lock, Zero Trust*) meski kandidat hanya bertindak sebagai penonton pasif.
- **Verbosity Bias:** Menilai jawaban panjang dan puitis lebih tinggi daripada jawaban singkat berbasis angka.
- **Failure Penalty Bias:** Memberikan penalti fatal pada kandidat yang mengakui kegagalan proyek, tanpa menyadari bahwa perbaikan pasca-kegagalan (*Kaizen post-mortem*) adalah cerminan kandidat bintang.

File [`agent_guardrails.json`](./agent_guardrails.json) menetapkan *negative constraints* eksplisit yang memaksa evaluator AI mematuhi hukum psikometri Flanagan 1954 dan Spencer & Spencer 1993.

### 2. Arsitektur Dynamic Probing Tree untuk AI Voice/Text Agent
Dalam agen pewawancara otonom, sistem tidak boleh bersikap statis layaknya form kuesioner. Dengan mengintegrasikan logika kalibrator ini, agen memiliki *runtime guardrails* untuk menyela kandidat yang berkelit:
$$\text{Trigger Condition: } \text{Count}(\text{"kami"}) \ge 3 \ \land \ \text{Count}(\text{"saya"}) = 0 \implies \text{INTERRUPT\_PROBE}$$

---

## Catatan Proses & Refleksi

- **Matematika di Balik Verba Aksi:** Sangat menarik melihat bagaimana transisi dari "wawancara sebagai seni" ke "wawancara sebagai sains" dapat dikuantifikasi secara matematis. Rasio verba aksi terhadap kata sifat pasif, dipadukan dengan *Personal Agency Index (PAI)*, menghasilkan akurasi pemilahan kandidat yang 100% konsisten dengan pertimbangan asesor manusia senior.
- **Menghindari Perangkap Sintesis Dangkal:** Alih-alih membuat skrip pembungkus API generik, perkakas ini dibangun dengan *zero-dependency stdlib* Python murni. Hal ini memastikan bahwa logika inti psikometri dapat diaudit secara transparan, dieksekusi secepat kilat ($< 0.05$ detik per transkrip), dan diintegrasikan ke *pipeline* CI/CD atau evaluasi offline tanpa risiko kegagalan dependensi jaringan.
- **Cakupan Materi Real Project:** Seluruh berkas materi perkuliahan dalam folder Google Drive `Behavioral Event Interview` kini telah memiliki artefak komprehensif, mulai dari konsep STAR dasar hingga mesin kalibrator saintifik tingkat lanjut. Folder mata kuliah baru dapat ditambahkan pengguna ke Google Drive `Real Project` untuk siklus eksplorasi berikutnya.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 06 (18:00 WIB) — Sore ini aku rilis practical companion tool di lab publik:
> 
> "Scientific Assessor Blueprint: CLI STAR Calibrator & Evidence Auditor" 🧪📊
> 
> Mengubah metodologi wawancara Flanagan (1954) & Spencer-Spencer (1993) jadi Python CLI tool stdlib murni + interactive cockpit simulator:
> 
> 1. Deteksi "We-Shielding": Mengkalkulasi Personal Agency Index (PAI) buat membedah siapa yang beneran kerja vs siapa yang cuma nebeng kata "kami".
> 2. Memotong jawaban hipotetis: Menolak jawaban "menurut teori / sebaiknya" dan menuntut bukti empiris masa lalu.
> 3. Dynamic Probing Tree: Otomatis memproduksi pertanyaan interupsi bedah saat jawaban kandidat mengambang.
> 
> 100% lulus benchmark 8 studi kasus evaluasi (MAE: 0.00). Open source di GitHub!

**IG Story (3 Slide):**
- **Slide 1:** *"Day 06 PM Practical Slot — Merilis Scientific STAR Calibrator di psych-learning-lab! Tool CLI Python murni + Single-File HTML Cockpit untuk mengaudit transkrip wawancara perilaku."*
- **Slide 2:** *"Fitur utama: Personal Agency Meter (Saya vs Kami), Validasi Krisis Flanagan 1954, Audit Proporsi STAR Action (target 55-65%), dan deteksi jebakan 'Vibe-Check' & 'Lone Wolf'."*
- **Slide 3:** *"Dilengkapi 8 skenario pengujian benchmark otomatis dan guardrails schema JSON untuk melatih AI Evaluator (LLM-as-a-Judge) agar kebal dari omong kosong korporat!"*

</details>
