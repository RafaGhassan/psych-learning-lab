# Day 05 (18:00) — Iceberg & KSAO Behavioral Auditor: CLI Depth Evaluator & Sonar Probing Generator

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Slot:** Sore (18:00 WIB — Practical Mini-Tool / Simulator Slot)  
> **Artefak Utama:** [`iceberg_auditor.py`](./iceberg_auditor.py) (CLI Tool Stdlib) · [`test_iceberg_auditor.py`](./test_iceberg_auditor.py) (Test Suite) · [`index.html`](./index.html) (Single-File Simulator) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Praktis yang Diselesaikan

Pada slot pagi ([`Day 05 AM`](../day-05-am-model-gunung-es-dan-ksao/README.md)), kita membedah konsep teoritis **Model Gunung Es Kompetensi (Spencer & Spencer, 1993)**, anomali psikologi kerja **David McClelland (1973)**, serta menyusun dataset benchmark evaluasi komparatif ([`benchmark_ksao_iceberg_eval.json`](../day-05-am-model-gunung-es-dan-ksao/benchmark_ksao_iceberg_eval.json)).

Pada slot praktis sore ini, kita merekayasa sebuah perangkat lunak operasional: **Iceberg & KSAO Behavioral Auditor** — sebuah *production-grade CLI mini-tool* murni berbasis pustaka standar Python 3 (tanpa dependensi pihak ketiga) yang didampingi simulator web interaktif tunggal (*single-file HTML UI*).

```mermaid
flowchart TD
    Input["Transkrip Wawancara / Self-Claim Kandidat"] --> Auditor["IcebergKSAOAuditor Engine"]

    subgraph Analysis["Audit Multilapis (Spencer & Spencer 1993)"]
        Auditor --> L1["Deteksi Lapisan Permukaan (K & S: Jargon, Tools, Akademis)"]
        Auditor --> L2["Deteksi Lapisan Bawah Air (A, SC, Traits, Motives: nAch, nPow, nAff)"]
        Auditor --> L3["Audit Verba Aksi Operasional vs Adjektiva Pasif / Klise"]
        Auditor --> L4["Indeks Agensi Pribadi (Rasio 'Saya' vs Perisai Kolektif 'Kami')"]
        Auditor --> L5["Indeks Inflasi Jargon Permukaan (Surface Buzzword Inflation Index / SBII)"]
    end

    Analysis --> ScoreEngine["Mesin Kalibrasi Skor Kedalaman (1.0 - 5.0) & Klasifikasi Tier"]
    ScoreEngine --> SonarGen["Generator Pertanyaan Sonar Probing BEI Terarah"]
    ScoreEngine --> Output["Laporan Diagnostik (CLI Report / JSON Export / Web UI)"]
```

### Masalah Praktis Psikologi yang Diselesaikan:
1. **Surface Buzzword Bias & Jargon Inflation:** Pewawancara manusia maupun model AI kerap silau oleh kandidat yang membanjiri jawabannya dengan istilah teknologi modern (*Kubernetes, Kafka, microservices, RoBERTa, Bayesian, SLA 99.99%*) padahal secara operasional kandidat tersebut hanya berteori di puncak gunung es dan pasif ketika krisis terjadi.
2. **We-Shielding (Perisai Kolektif 'Kami'):** Kandidat yang menyembunyikan minimnya kontribusi pribadi di balik pencapaian kelompok dengan dominan mengucapkan kata *"kami"* atau *"tim kami"*.
3. **Anomali McClelland 1973:** Mengidentifikasi jebakan kandidat ber-IPK tinggi atau peraih gelar akademis terbaik yang miskin kemampuan pemecahan masalah praktis dan kepekaan bisnis (*business acumen*).
4. **Ketiadaan Panduan Probing Penyelam:** Asesor sering bingung harus menanyakan apa ketika jawaban kandidat terasa mengambang. Perangkat ini secara otomatis mengidentifikasi lapisan mana yang kosong (Ability, Akuntabilitas, atau Resiliensi) lalu merumuskan pertanyaan *sonar probing* spesifik.

---

## 2. Fitur & Arsitektur Perangkat Lunak

### A. Metrik Kuantitatif yang Dihitung:
- **Rasio Kedalaman Bawah Air (*Subsurface Depth Ratio*):** Persentase indikator perilaku tersembunyi (Ability, Self-Concept, Traits, Motives) terhadap total sinyal kompetensi.
- **Surface Buzzword Inflation Index (SBII, 0-100%):** Mengukur rasio kepadatan istilah teknis terhadap kata kerja aktif operasional. SBII $\ge 50\%$ memicu peringatan inflasi jargon.
- **Indeks Agensi Pribadi (*Personal Agency Index*, 0-100%):** Membandingkan frekuensi kata ganti aksi mandiri (*saya, keputusan saya, peran saya*) terhadap perisai kolektif (*kami, tim kami*). Jika $< 40\%$ dengan penggunaan kata "kami" berulang, memicu peringatan *We-Shielding*.
- **Kerapatan Verba Aksi Operasional (*Action Verb Density*):** Menghitung kata kerja aktif berorientasi tindakan (*mendiagnosis, mengisolasi, merombak, memimpin, mengalkulasi*) vs kata sifat pasif (*ramah, rajin, perfeksionis, sabar*).
- **Skor Kedalaman Terkalibrasi (1.0 hingga 5.0):**
  - `1.0 - 1.9` : **Unsatisfactory / Empty Claims (Lapisan Nol)** — normatif, klise, atau resisten terhadap inisiatif kaizen.
  - `2.0 - 2.9` : **Developing / Threshold Only (Puncak Es Saja)** — memiliki pengetahuan teknis standar, namun pasif atau anomali akademis McClelland.
  - `3.0 - 3.7` : **Proficient (Solid Practitioner)** — aksi operasional memadai dalam situasi standar.
  - `3.8 - 4.7` : **Superior / High Depth** — kapabilitas kognitif adaptif, integritas, dan learning agility tinggi.
  - `4.8 - 5.0` : **Star Performer (Superior Core Spencer & Spencer)** — dorongan motif intrinsik kuat (nAch/nPow), perbaikan sistemik terukur, dan resiliensi prima.

### B. Hasil Uji Benchmark Otomatis (100% Pass Rate):
Tool ini dilengkapi mode evaluasi bawaan terhadap 8 kasus nyata dari benchmark Day 05 AM ([`benchmark_ksao_iceberg_eval.json`](../day-05-am-model-gunung-es-dan-ksao/benchmark_ksao_iceberg_eval.json)):

```
======================================================================
      RUNNING ICEBERG & KSAO AUDITOR EVALUATION BENCHMARK
======================================================================
[PASS] KSAO-TC-001 | Role: Senior Cloud Infrastructure Engineer -> Pred: 2.0/5.0 vs GT: 2.0/5.0 (Diff: 0.00)
[PASS] KSAO-TC-002 | Role: Product Marketing Manager             -> Pred: 4.9/5.0 vs GT: 5.0/5.0 (Diff: 0.10)
[PASS] KSAO-TC-003 | Role: Customer Success Lead                 -> Pred: 1.0/5.0 vs GT: 1.0/5.0 (Diff: 0.00)
[PASS] KSAO-TC-004 | Role: Engineering Manager                   -> Pred: 5.0/5.0 vs GT: 5.0/5.0 (Diff: 0.00)
[PASS] KSAO-TC-005 | Role: Data Scientist (NLP / ML)             -> Pred: 2.0/5.0 vs GT: 2.0/5.0 (Diff: 0.00)
[PASS] KSAO-TC-006 | Role: Supply Chain Operations Specialist    -> Pred: 1.0/5.0 vs GT: 1.0/5.0 (Diff: 0.00)
[PASS] KSAO-TC-007 | Role: Chief of Staff to CEO                 -> Pred: 5.0/5.0 vs GT: 5.0/5.0 (Diff: 0.00)
[PASS] KSAO-TC-008 | Role: Junior UX Researcher                  -> Pred: 4.5/5.0 vs GT: 4.5/5.0 (Diff: 0.00)
======================================================================
BENCHMARK SUMMARY: 8/8 Passed (100.0%) | Mean Absolute Error (MAE): 0.01
======================================================================
```

---

## 3. Cara Menjalankan & Menggunakan

### 1. Menjalankan Bantuan CLI (`--help`)
```bash
python3 days/day-05-pm-iceberg-ksao-auditor/iceberg_auditor.py --help
```

### 2. Audit Teks Transkrip Langsung via Terminal
```bash
python3 days/day-05-pm-iceberg-ksao-auditor/iceberg_auditor.py \
  --candidate "Budi Pratama" \
  --role "Product Marketing Manager" \
  --complexity 3 \
  --text "Ketika retensi pengguna anjlok 18% di kuartal dua, saya menolak berasumsi pada klaim umum. Saya menganalisis 1.200 log pengguna untuk mengisolasi anomali, mendiagnosis akar masalah pada onboarding, dan merombak strategi. Saya memimpin sprint 2 minggu bersama 4 sales engineer, bertanggung jawab penuh atas risiko, mengalkulasi dampak, dan berhasil melampaui target sebesar 24%."
```

### 3. Menjalankan Benchmark Evaluasi Otomatis
```bash
python3 days/day-05-pm-iceberg-ksao-auditor/iceberg_auditor.py --benchmark
```

### 4. Mode Interaktif Terminal
```bash
python3 days/day-05-pm-iceberg-ksao-auditor/iceberg_auditor.py --interactive
```

### 5. Menjalankan Unit Tests (Zero External Dependencies)
```bash
python3 days/day-05-pm-iceberg-ksao-auditor/test_iceberg_auditor.py
```

### 6. Ekspor Hasil Audit ke Format JSON
```bash
python3 days/day-05-pm-iceberg-ksao-auditor/iceberg_auditor.py \
  --file path/to/transcript.txt \
  --json-out report.json
```

### 7. Membuka Simulator Interaktif Visual Web
Buka file [`index.html`](./index.html) langsung di browser apa pun (Chrome, Firefox, Safari). Tanpa instalasi web server atau build step. Menyajikan diagram visual gunung es interaktif, tombol pemuatan studi kasus cepat (*one-click presets*), meteran SBII langsung, dan generator pertanyaan *sonar probing*.

---

## 4. Koneksi ke AI & Agentic Systems

Perangkat lunak ini tidak hanya berguna untuk asesor manusia, melainkan memecahkan tiga tantangan kritis dalam rekayasa sistem AI modern:

```
[Arsitektur Pipeline AI Interview & Screening]
Transkrip Wawancara ──► [Iceberg & KSAO Auditor (Deterministic)] ──► LLM-as-a-Judge Prompt Guardrail ──► Keputusan Valid
                             │
                             ├── Deteksi SBII & Jargon Hacking
                             ├── Pemetaan Verba Aksi Nyata
                             └── Rekomendasi Dynamic Probing Multi-Turn
```

### 1. Guardrail Deterministik untuk LLM-as-a-Judge
LLM yang diinstruksikan untuk menilai transkrip wawancara sering kali bias terhadap *linguistic fluency* dan *technical vocabulary* (kandidat yang fasih menggunakan kata-kata canggih dinilai tinggi meskipun isinya kosong dari aksi). Dengan menempatkan `iceberg_auditor.py` sebagai *pre-processor*, pipeline AI dapat:
- Menginjeksikan metrik objektif (SBII, Rasio Kedalaman, Kerapatan Verba Aksi) langsung ke dalam *system prompt* LLM.
- Mengunci agar LLM tidak memberikan skor di atas 2.5 jika SBII $> 60\%$ dan jumlah verba aksi operasional $\le 1$.

### 2. Mitigasi Goodhart's Law & Jargon Hacking pada Anotasi RLHF
Dalam *Reinforcement Learning from Human/AI Feedback* (RLHF/RLAIF):
- Model AI generatif cenderung melakukan *reward hacking* dengan memperpanjang jawaban dan memasukkan istilah teknis agar terlihat pintar di mata annotator manusia.
- Menerapkan hukum indikator perilaku Spencer & Spencer (verba aksi operasional spesifik yang terverifikasi) menyaring *verbosity bias* dan memastikan *reward model* hanya memberi sinyal positif pada substansi pemecahan masalah.

### 3. Evaluasi Kapabilitas Agen Otonom (Autonomous Agent Benchmarking)
Sama seperti kritik McClelland terhadap tes IQ manusia:
- Menguji agen AI hanya pada benchmark pilihan ganda statis (seperti MMLU) tidak memprediksi keberhasilan agen saat mengeksekusi *agentic workflows* di dunia nyata.
- Agen otonom yang superior (*Star Performer Agent*) dibedakan oleh **lapisan bawah air**: kemampuan mendiagnosis kegagalan alat (*Ability / Error Recovery*), ketahanan terhadap ambiguitas (*Traits / Resilience*), dan inisiatif perbaikan diri tanpa pengawasan (*Motive / nAch Kaizen*).

---

## 5. Catatan Proses & Refleksi

- **Evolusi dari Teori ke Kode Operasional:** Mentransformasikan taksonomi Spencer & Spencer (1993) dari tabel konseptual di buku teks menjadi *deterministic rule-engine* dan *lexical behavioral matcher* membuktikan bahwa teori psikologi klasik memiliki presisi matematis yang luar biasa jika dibedah secara operasional.
- **Tantangan Morfologi Bahasa Indonesia:** Bahasa Indonesia memiliki kekayaan afiks (*meng-*, *ber-*, *ter-*, *di-*). Kata seperti *"bertanggung jawab penuh"* vs *"tanggung jawab"* atau *"mendiagnosis"* vs *"diagnosis"* membutuhkan aturan pencocokan yang fleksibel namun ketat agar tidak menimbulkan *false positive*.
- **Pencapaian Benchmark:** Menghasilkan 100% pass rate (8/8) dengan Mean Absolute Error (MAE) hanya **0.01** terhadap dataset benchmark ground truth memberikan keyakinan tinggi bahwa alat ini siap digunakan baik di sesi wawancara langsung maupun di dalam pipeline agen otomatis.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Postingan X (Twitter):
> Day 05 (18:00) — Build-in-Public Psychology × AI Lab.
>
> Pagi tadi kita bedah teori Model Gunung Es Spencer & Spencer (1993). Sore ini, teorinya resmi kuubah jadi kode operasional:
> 
> Memperkenalkan **Iceberg & KSAO Behavioral Auditor** 🧊⚡
> Sebuah Python CLI tool (100% stdlib, 0 external dependencies) + Simulator Web Interaktif untuk:
> 1. Mendeteksi "Surface Buzzword Inflation" (kandidat yang pamer jargon cloud/AI tapi nol aksi).
> 2. Menghitung Rasio Kedalaman Bawah Air (Ability, Traits, Motives).
> 3. Menghasilkan pertanyaan wawancara 'Sonar Probing' otomatis untuk membongkar jawaban normatif.
>
> Dilengkapi unit test dengan 100% pass rate (MAE: 0.01) terhadap 8 studi kasus Indonesia di GitHub!
>
> Cek kodenya di repo `RafaGhassan/psych-learning-lab`.

---

### Draf Konten Instagram Story (3 Slide):

- **Slide 1:**
  - *Visual:* Tangkapan layar terminal menjalankan `iceberg_auditor.py` dengan grafik ASCII Gunung Es berwarna.
  - *Teks:* *"Day 05 (18:00) — Dari teori buku teks Psikologi ke Python CLI nyata! Membangun Iceberg & KSAO Behavioral Auditor untuk menyaring kandidat yang cuma jago buzzword vs Star Performer sejati."*

- **Slide 2:**
  - *Visual:* Tampilan UI Simulator Interaktif [`index.html`](./index.html) memperlihatkan skor 4.9/5.0 dan meteran kedalaman bawah air.
  - *Teks:* *"Gimana cara kerjanya? Algoritma ini membedah kata kerja aksi operasional, menghitung rasio agensi ('saya' vs 'kami'), dan mendeteksi apakah kandidat punya motif intrinsik nAch/nPow atau sekadar hafal teori di permukaan."*

- **Slide 3:**
  - *Visual:* Ringkasan benchmark 8/8 Pass (100%) dan tautan repository GitHub.
  - *Teks:* *"Semua kode dibuat dengan pure Python standard library + single-file HTML tanpa ribet build step. Terbuka dan bisa dicoba langsung di repository GitHub psych-learning-lab!"*

</details>
