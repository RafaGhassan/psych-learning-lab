# Day 22 (18:00) — Engine Audit Paritas Tele-Assessment RIAS-2 NU & Simulator Decoupling Evaluasi AI: Verifikator Fidelitas PAR (Layar 11-15 Inci, Dual-Camera, & Drawing Tools), Analisis Anomali SPI Drop (7,37 Poin; Wright 2018), Auditor Atensi Usia Dini (<7 Thn; Enns & Brodeur 1989), serta Mitigator Latensi Jaringan & Zero-Score Collapse pada Agen LLM

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif)  
> **Tipe Artefak:** Python CLI Mini-Tool & Interactive HTML Simulator  
> **Artefak Pendamping:** [`rias2_tele_parity_engine.py`](./rias2_tele_parity_engine.py) · [`test_rias2_tele_parity_engine.py`](./test_rias2_tele_parity_engine.py) · [`index.html`](./index.html) · [`agent_rias2_tele_parity_guardrails.json`](./agent_rias2_tele_parity_guardrails.json) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi yang Diselesaikan

Ketika seorang psikolog mengadministrasikan tes inteligensi secara jarak jauh (*tele-assessment*) melalui platform video telekonferensi, asumsi bahwa "medium digital tidak mengubah skor tes" adalah sebuah **ilusi metodologis yang berbahaya**. Dalam psikometri, medium administrasi bukan sekadar kabel transmisi yang pasif; medium dapat memperkenalkan **Construct-Irrelevant Variance** (faktor luar yang merusak validitas pengukuran) atau **Construct-Irrelevant Difficulty** (hambatan antarmuka buatan yang membuat subjek tampak kurang kompeten dari kapasitas aslinya).

Untuk membedah fenomena ini secara empiris dan aplikatif, proyek ini membangun sebuah sistem ganda komprehensif:
1. **Engine Audit Fidelitas Tele-Assessment RIAS-2 NU**: Memverifikasi pemenuhan standar regulasi resmi *Psychological Assessment Resources* (**PAR, 2020**) dan temuan riset ekuivalensi berskala nasional (**Wright, 2018; N=104 matched pairs**).
2. **Simulator Paritas & Decoupling Evaluasi AI**: Mengadaptasi prinsip psikometri pemisahan kecepatan vs daya nalar (*Speeded vs Power Decoupling*) ke dalam arsitektur benchmarking model bahasa besar (*Large Language Models*) dan Agen AI otonom (*Agentic AI*).

```mermaid
flowchart TD
    subgraph SesiTele["1. Input Sesi Tele-Assessment RIAS-2 NU"]
        HW["Hardware & Display<br/>(Desktop/Laptop ≥15'' / Tablet ≥11'')"]
        Cam["Setup Pengawasan<br/>(Dual-Camera: Wajah + Meja/Tangan)"]
        Mod["Moda Respons<br/>(Drawing/Annotation Tools vs Verbal Proxy)"]
        Proctor["Protokol Fasilitator<br/>(Tech Setup Only vs Cuing Contamination)"]
    end

    subgraph EngineAudit["2. Core Audit Engine (rias2_tele_parity_engine.py)"]
        DisplayCheck{"Verifikasi Sudut Visual<br/>& Layar Minimal PAR?"}
        ProctorCheck{"Bebas Kontaminasi<br/>Clever Hans Effect?"}
        SPI_Audit{"Apakah SPI Diuji<br/>secara Remote?"}
        AgeCheck{"Usia Klien < 7 Tahun?<br/>(Enns & Brodeur, 1989)"}
    end

    SesiTele --> DisplayCheck
    SesiTele --> ProctorCheck
    SesiTele --> SPI_Audit

    DisplayCheck -- "Layar Smartphone / Mini-Tablet" --> Disqualify["CRITICAL FAIL / INVALIDATED<br/>Kompresi Resolusi Foveal"]
    DisplayCheck -- "Layar Kompatibel (≥11-15'')" --> PassHW["Hardware Valid"]
    
    ProctorCheck -- "Fasilitator Cuing / Kontrol Mouse" --> Disqualify2["INVALIDATED (Total Batal)<br/>Third-Party Contamination"]
    ProctorCheck -- "Keluar Ruangan Pasca Latihan" --> PassProctor["Proctoring Bersih"]

    SPI_Audit -- "Ya (Diadministrasikan)" --> AgeCheck
    AgeCheck -- "Usia < 7 Thn" --> DevDrop["Flag Anomali Drop 7.37 Poin<br/>Distraksi Perifer Layar Monitor<br/>Eksklusi Wajib Ditegakkan"]
    AgeCheck -- "Usia ≥ 7 Thn" --> ParExcl["Ekuivalen Marginal tapi<br/>PAR Mengharuskan Eksklusi"]

    subgraph LuaranPsikometri["3. Laporan Indeks Psikometri Klinis"]
        CIX_Out["Composite Intelligence Index (CIX)<br/>✅ VALID & EKUIVALEN PENUH (Wright, 2018)"]
        CMX_Out["Composite Memory Index (CMX)<br/>✅ VALID & EKUIVALEN PENUH (Wright, 2018)"]
        SPI_Out["Speeded Processing Index (SPI)<br/>⛔ STATUS: EXCLUDED FROM REPORT"]
    end

    PassHW --> CIX_Out
    PassProctor --> CMX_Out
    DevDrop --> SPI_Out
    ParExcl --> SPI_Out

    subgraph AIParalel["4. Translasi ke Benchmarking AI (Power vs Modality Decoupling)"]
        NetDecouple["Isolasi Latensi Jaringan Cloud<br/>(Eliminasi Single-Score Latency Fallacy)"]
        SchemaDecouple["85% Nalar Semantik + 15% Sintaksis<br/>(Pencegahan Zero-Score Collapse)"]
        CleanRoom["Double-Blind Clean Room Judge<br/>(Pencegahan Anchoring Bias / Sycophancy)"]
    end

    LuaranPsikometri --> AIParalel
```

---

### Masalah Psikologi Spesifik yang Diselesaikan

1. **Anomali Kegagalan Ekuivalensi *Speeded Processing Index* (SPI Drop)**:
   Dalam studi ekuivalensi Wright (2018), sementara *Composite Intelligence Index* (CIX; $t=1.432, p=.155, \omega^2=.010$) dan *Composite Memory Index* (CMX; $t=-0.820, p=.414, \omega^2=-.003$) terbukti **ekuivalen kokoh**, subtes berbatas waktu cepat (SPI) mengalami penurunan skor yang sangat signifikan secara statistik:
   $$\Delta \overline{X}_{\text{SPI}} = -7,37 \text{ poin standar} \quad (p = .034, \; \omega^2 = .034)$$
   Engine ini secara otomatis mendeteksi apakah klinisi mengadministrasikan SPI secara jarak jauh, menghitung besaran defisit, dan **menegakkan regulasi resmi PAR (2020) yang mewajibkan eksklusi SPI dari laporan resmi tele-assessment**. Hal ini mencegah kesalahan fatal diagnosis defisit pemrosesan neurokognitif atau ADHD pada anak.

2. **Dekomposisi Kematangan Atensi Anak Usia Dini (< 7 Tahun)**:
   Berdasarkan teori psikologi perkembangan atensi (**Enns & Brodeur, 1989**), sistem orientasi atensi sukarela (*voluntary covert orienting*) belum matang sempurna pada anak di bawah usia 7 tahun. Layar monitor yang menampilkan wajah pemeriksa bertindak sebagai *visual distractor* perifer yang kuat ketika anak mengerjakan tugas kertas di mejanya (*Speeded Picture Search*). Engine mengidentifikasi klien berusia $< 7$ tahun dan membunyikan alarm kerentanan perkembangan atensi.

3. **Verifikasi Infrastruktur Hardware & Sudut Visual Layar**:
   PAR (2020) dan Sisson (Webinar QA) melarang keras penggunaan smartphone dan komputer tablet mini ($< 11$ inci). Engine menghitung sudut visual horizontal ($\theta = 2 \arctan(\frac{w}{2D}) \times \frac{180}{\pi}$) dan menganulir sesi yang melanggar batas sudut pandang foveal.

4. **Pencegahan Kontaminasi Fasilitator (*Clever Hans Effect*) & Pelanggaran Moda Respons**:
   Engine mengaudit setup kamera (wajib *dual-camera*: wajah + meja kerja) dan moda respons (wajib *direct drawing/annotation*). Jika peserta mendiktekan jawaban nonverbal secara lisan (*verbal proxy*), atau orang tua mengarahkan mouse (*parent cuing*), engine secara otomatis membatalkan seluruh sesi (*INVALIDATED*).

---

## 2. Struktur Berkas & Komponen Deliverables

Folder proyek [`days/day-22-pm-rias2-tele-parity-engine/`](./) terdiri atas 5 artefak saling terintegrasi:

| Berkas | Deskripsi & Fungsi |
| :--- | :--- |
| [`rias2_tele_parity_engine.py`](./rias2_tele_parity_engine.py) | **Python CLI Mini-Tool (Stdlib murni)**: Melakukan audit otomatis fidelitas hardware, kalkulator komposit CIX/CMX/VIX/NIX/SPI dengan interval kepercayaan 95%, penegakan aturan eksklusi PAR, serta decoupling benchmarking AI. |
| [`test_rias2_tele_parity_engine.py`](./test_rias2_tele_parity_engine.py) | **Unit Test Suite (14 Tests)**: Pengujian unit menyeluruh berbasis `unittest` untuk memverifikasi akurasi matematis sudut visual, aturan diskualifikasi hardware, deteksi Clever Hans, anomali SPI, dan decoupling latensi AI. |
| [`index.html`](./index.html) | **Interactive Single-File HTML Simulator**: Antarmuka visual responsif tanpa dependensi eksternal (zero-build step) dengan 2 tab lengkap: Audit Sesi Klinis RIAS-2 & Simulator Decoupling AI dengan slider interaktif, kartu skor real-time, dan ekspor JSON. |
| [`agent_rias2_tele_parity_guardrails.json`](./agent_rias2_tele_parity_guardrails.json) | **Structured AI Agent System Prompt & Guardrails**: Skema JSON formal berisi negative constraints (larangan single-score latency fallacy, larangan zero-score collapse, eksklusi SPI remote, protokol double-blind clean room) dan checklist evaluasi. |
| [`meta.json`](./meta.json) | **Metadata Proyek**: Pencatatan riwayat hari belajar, tanggal WIB (2027-01-01), mata kuliah, topik sumber, dan tipe artefak. |

---

## 3. Cara Menjalankan & Menggunakan Artefak

### A. Menjalankan Python CLI Mini-Tool

Skrip CLI ditulis menggunakan **Python standard library murni** (tanpa `pip install`), memiliki *shebang* executable, dan dilengkapi opsi `--help` serta sub-perintah yang fleksibel.

```bash
# Berpindah ke direktori proyek
cd /home/antigravity/RafaGhassan/psych-learning-lab/days/day-22-pm-rias2-tele-parity-engine

# 1. Menampilkan dokumentasi bantuan lengkap
python3 rias2_tele_parity_engine.py --help

# 2. Menjalankan seluruh demo preset bawaan (Pediatric Compliant, Smartphone Failure, SPI Early Childhood, AI Decoupling)
python3 rias2_tele_parity_engine.py demo

# 3. Menjalankan demo preset dengan luaran format JSON
python3 rias2_tele_parity_engine.py demo --json

# 4. Melakukan audit sesi tele-assessment klinis kustom
python3 rias2_tele_parity_engine.py audit-clinical \
  --client-id "KLIEN-TEST-01" \
  --age 14.0 \
  --device laptop \
  --screen-size 15.6 \
  --camera dual_camera \
  --modality drawing_annotation \
  --facilitator setup_only_left_room \
  --gwh 58 --vrz 54 --oio 52 --whm 56 --vrm 50 --nvm 55

# 5. Melakukan audit evaluasi model AI / Agen Otonom
python3 rias2_tele_parity_engine.py audit-ai \
  --model-name "Claude-3.5-Sonnet-Cloud" \
  --raw-ms 2400 \
  --network-ms 1800 \
  --semantic-acc 96.0 \
  --syntax-acc 82.0
```

### B. Menjalankan Unit Test Suite

Verifikasi integritas kode menggunakan rangkaian pengujian unit otomatis:

```bash
python3 test_rias2_tele_parity_engine.py
# atau:
python3 -m unittest -v days/day-22-pm-rias2-tele-parity-engine/test_rias2_tele_parity_engine.py
```
*Hasil yang diharapkan: 14 tests berjalan lancar dengan status `OK` (0 failure, 0 error).*

### C. Menggunakan Interactive HTML Simulator (`index.html`)

Berkas [`index.html`](./index.html) bersifat mandiri (*standalone single-file*). Anda dapat membukanya langsung di peramban web modern (Google Chrome, Firefox, Safari, atau Edge) tanpa server lokal maupun proses build:
- **Tab 1 (Klinis)**: Geser slider usia, pilih perangkat, aktifkan/nonaktifkan dual-camera, sesuaikan T-score subtes, dan perhatikan kartu skor CIX/CMX serta peringatan pelanggaran standar PAR yang terbarui seketika.
- **Tab 2 (Evaluasi AI)**: Geser latensi jaringan internet dan akurasi sintaksis skema alat untuk melihat bagaimana skor terpisah (*decoupled robust score*) menyelamatkan model dari kehancuran skor naif (*Zero-Score Collapse*).
- **Tombol Preset**: Muat skenario klinis atau pengujian AI dalam 1 klik.
- **Ekspor Laporan**: Salin ringkasan ke clipboard atau unduh berkas laporan dalam format JSON.

---

## 4. Koneksi ke AI & Agentic Systems

Pelajaran metodologis dari studi paritas tele-assessment RIAS-2 memberikan cetak biru arsitektural yang sangat krusial bagi sistem kecerdasan buatan modern:

```
+---------------------------------------------------------------------------------------------------------+
|                  PARALELISME PSIKOMETRI TELE-ASSESSMENT × EVALUASI MODEL AI                             |
+---------------------------------------------------------------------------------------------------------+
| DIMENSI PSIKOMETRI RIAS-2 TELE-ASSESSMENT       | DIMENSI ARSITEKTUR BENCHMARKING MODEL AI              |
+-------------------------------------------------+-------------------------------------------------------+
| 1. Disosiasi CIX vs SPI                         | 1. Isolasi Kapasitas Penalaran vs Latensi Jaringan   |
|    Estimasi faktor g (CIX) dipisahkan secara     |    Akurasi chain-of-thought (reasoning depth) wajib    |
|    sengaja dari kecepatan reaksi berbatas       |    didecoupling dari network latency / TTFT / chunking |
|    waktu (SPI) untuk mencegah polusi motorik.   |    streaming agar model cloud tidak terdiskriminasi.   |
+-------------------------------------------------+-------------------------------------------------------+
| 2. Anomali SPI Drop (7.37 Poin)                 | 2. Single-Score Latency Fallacy                       |
|    Penurunan skor bukan karena penurunan        |    Menggabungkan waktu respons HTTP dengan skor       |
|    kecerdasan kognitif, melainkan latensi audio-|    kebenaran logika memicu false incompetence pada    |
|    video digital dan beban transmisi jaringan.  |    evaluasi performa model API publik.                |
+-------------------------------------------------+-------------------------------------------------------+
| 3. Kendala Antarmuka Drawing Tools              | 3. Modality Friction & Tool-Use Syntax Compliance     |
|    Kegagalan melingkari stimulus karena mouse   |    Kegagalan agen akibat karakter spasi/skema JSON     |
|    macet tidak boleh diartikan bahwa anak tidak  |    kaku tidak boleh membuat skor penalaran logika     |
|    mengetahui jawaban visual yang benar.        |    runtuh menjadi 0 (Zero-Score Collapse).            |
+-------------------------------------------------+-------------------------------------------------------+
| 4. Isolasi Fasilitator & Anti-Cuing             | 4. Clean Room Evaluation pada LLM-as-a-Judge          |
|    Orang tua dilarang membimbing jawaban di     |    Prompt sistem model hakim dilarang menyertakan     |
|    ruangan tes agar independensi data terjaga.  |    catatan reviewer terdahulu agar terbebas dari      |
|    (Eliminasi Construct-Irrelevant Variance).   |    anchoring bias dan konfirmasi bias terinduksi.     |
+-------------------------------------------------+-------------------------------------------------------+
```

### 1. Speeded vs Power Decoupling (Mengatasi *Single-Score Latency Fallacy*)
Banyak leaderboard AI mengevaluasi model menggunakan metrik tunggal seperti "Total Task Completion Time". Jika Model A diuji melalui endpoint API jarak jauh lintas benua (latensi jaringan 1.800 ms) sedangkan Model B diuji secara lokal (latensi 20 ms), Model A akan dinilai lebih lambat dan kurang cerdas. 

Ini adalah analogi sempurna dari **anomali SPI Drop pada RIAS-2**. Anak yang diuji secara daring mengalami penurunan skor kecepatan pemrosesan bukan karena neuron otaknya bekerja lebih lambat, melainkan karena *buffer* telekonferensi video dan jeda visual monitor. 

Engine ini menerapkan **Decoupling Formula**:
- **Skor Daya Nalar Murni (*Power Metric*)**: $S_{\text{power}} = \text{Semantic Reasoning Accuracy}$ (0–100%), terbebas dari diskriminasi jaringan fisik.
- **Skor Efisiensi Komputasi Murni**: Dihitung murni dari waktu komputasi lokal (*Pure Model Thinking Time* / inference token rate), mengeliminasi *network transit jitter*.

### 2. Modality Friction Decoupling (Mencegah *Zero-Score Collapse*)
Dalam evaluasi agen otonom (*Agentic Tool-Use*), agen kerap memecahkan diagnosis penyakit atau kalkulasi portofolio keuangan dengan *chain-of-thought* yang sempurna, namun gagal pada satu karakter koma di ujung payload JSON alat. Sistem evaluasi naif memberikan skor biner 0 (*Zero-Score Collapse*).

Dalam sesi RIAS-2, seorang anak yang mengetahui jawaban *Odd-Item Out* namun mouse-nya macet tidak boleh didiagnosis memiliki disabilitas intelektual. Engine menerapkan formula pembobotan ortogonal:
$$S_{\text{decoupled\_agent}} = 0,85 \cdot S_{\text{semantic\_logic}} + 0,15 \cdot S_{\text{syntactic\_compliance}}$$
Dengan demikian, kapabilitas penalaran kognitif tingkat tinggi model tetap diakui, sementara friksi antarmuka diperbaiki sebagai masalah format sekunder.

### 3. Protokol Double-Blind Clean Room pada Evaluasi LLM-as-a-Judge
Ketika manusia menggunakan LLM sebagai evaluator (*LLM-as-a-Judge*), memasukkan catatan reviewer terdahulu ke dalam konteks prompt hakim identik dengan **orang tua yang membisikkan petunjuk di ruang tes tele-assessment (*Third-Party Cuing*)**. Model hakim akan mengalami *Anchoring Bias* dan *Sycophancy*, menyepakati prasangka reviewer dan bukan mengevaluasi fakta keluaran kandidat secara mandiri. Guardrail [`agent_rias2_tele_parity_guardrails.json`](./agent_rias2_tele_parity_guardrails.json) menegakkan protokol *Clean Room* di mana evaluator hanya menerima stimulus tugas dan luaran kandidat murni.

---

## 5. Catatan Proses & Refleksi

Memasuki hari ke-22 pada tanggal **1 Januari 2027**—menandai hari pembuka tahun baru—pembangunan artefak sore ini membawa perenungan yang sangat berharga mengenai **hakikat paritas medium pengukuran**.

Selama puluhan tahun, psikometri telah bergulat dengan pertanyaan: *Apakah tes yang sama tetap mengukur hal yang sama ketika mediumnya diubah?* Studi Wright (2018) pada RIAS-2 memberikan jawaban empiris yang bernuansa: **penalaran esensial manusia ($g$) sangat tangguh, namun tugas berkecepatan refleks motorik sangat rentan terdistorsi oleh antarmuka**.

Dalam era rekayasa kecerdasan buatan, kita sering tergesa-gesa membandingkan model tanpa memedulikan medium pengujian. Kita mencap sebuah model "kalah" hanya karena latensi jaringan cloud atau kelemahan parsing sintaksis periferal. Melalui pengawinan metodologi psikometri standar emas (PAR, 2020) dengan rekayasa perangkat lunak modern (Python stdlib CLI & HTML Simulator), kita membuktikan bahwa ketelitian pengujian psikologi manusia adalah kompas terbaik untuk membangun sistem evaluasi AI yang adil, tangguh, dan objektif.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Postingan X (Twitter)
> 🛠️ [Day 22/365 — Build In Public]
> Mengapa tes IQ online bisa menjatuhkan skor kecepatan hingga 7+ poin? Dan apa hubungannya dengan evaluasi model AI?
> 
> Hari ini saya menerbitkan **RIAS-2 Tele-Assessment Parity Engine & AI Decoupling Simulator**:
> 
> 🧠 **Konteks Psikometri:**
> Berdasarkan studi ekuivalensi Wright (2018; N=104 matched pairs), penalaran inti (CIX) dan memori (CMX) terbukti 100% ekuivalen antara tatap muka vs online. Namun Speeded Processing Index (SPI) anjlok rata-rata 7,37 poin standar (p = .034), terutama pada anak < 7 tahun akibat imaturitas kontrol atensi (Enns & Brodeur, 1989). Akibatnya, PAR resmi mengeksklusi SPI dari laporan remote!
> 
> 🤖 **Translasi ke Evaluasi AI:**
> Fenomena ini identik dengan evaluasi Agen AI:
> 1. Jangan satukan latensi jaringan internet dengan akurasi penalaran (Single-Score Latency Fallacy).
> 2. Jangan jatuhkan skor model jadi 0 hanya karena salah koma di skema JSON jika rantai logikanya 100% benar (Zero-Score Collapse).
> 
> 📦 Deliverables hari ini:
> - Python CLI Mini-Tool (stdlib, 14 unit tests pass)
> - Interactive Single-File HTML Simulator (Dual-Tab, Real-time Visual Angle & CI 95%)
> - Structured AI Agent Guardrails Schema
> 
> Seluruh kode & simulator open source di repo: `RafaGhassan/psych-learning-lab` 🚀
> 
> #Psychometrics #AIbenchmarking #RIAS2 #LLM #AgenticAI #BuildInPublic #Day22

---

### Draf Konten Instagram Story (3 Slide)

- **Slide 1 (Hook / Problem Setup):**
  - *Teks Header:* "Tes IQ Online Turun 7 Poin? Kok Bisa?!"
  - *Konten:* "Berdasarkan studi ekuivalensi resmi RIAS-2 (Wright, 2018), tes kognitif via video call punya paradoks unik: Daya nalar & memori tetap 100% stabil, tapi tes kecepatan pemrosesan (SPI) anjlok rata-rata 7,37 poin! Penyebabnya bukan anak mendadak bodoh, tapi latensi video & distraksi atensi layar pada anak di bawah 7 tahun."
  - *Sticker/Visual:* Screenshot antarmuka Tab 1 Simulator RIAS-2 dengan badge merah "SPI Drop Anomaly".

- **Slide 2 (The Solution & Tools Built):**
  - *Teks Header:* "Membangun Parity Auditor & AI Decoupling Simulator"
  - *Konten:* "Hari ini di Day 22 (18:00 WIB), saya merilis mini-tool psikometri + simulator web:
    ✅ Verifikator aturan layar minimal 11-15 inci (No Smartphone!)
    ✅ Dual-camera & anti-cuing proctoring detector
    ✅ Kalkulator komposit CIX, CMX, VIX, NIX + 95% Confidence Interval
    ✅ Penegak eksklusi resmi SPI sesuai regulasi PAR (2020)"
  - *Visual:* Foto terminal CLI menjalankan `rias2_tele_parity_engine.py demo` dengan badge warna-warni PASS/INVALIDATED.

- **Slide 3 (Koneksi ke AI & Call to Action):**
  - *Teks Header:* "Pelajaran Emas untuk Leaderboard AI"
  - *Konten:* "Prinsip yang sama berlaku untuk benchmarking model AI:
    • Jangan hukum model karena latensi koneksi internet!
    • Jangan beri nilai 0 pada Agen AI hanya karena salah spasi di JSON jika nalarnya benar.
    Pisahkan kemampuan berpikir murni dari friksi antarmuka!"
  - *Link Sticker:* "Coba Simulator Interaktif di GitHub! (Link di bio: psych-learning-lab)"
</details>
