# Day 14 (18:00) — Engine Audit Ekuivalensi Tele-Assessment KBIT-2 Revised: Kalkulator Paritas Hardware/Display, Detektor Clever Hans, Analisis Fragilitas Cut-Off, serta Simulator Paritas Evaluasi Model AI

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif Jarak Jauh) · **Artefak Praktis:** [`telepractice_parity_auditor.py`](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py), [`test_telepractice_parity_auditor.py`](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-pm-telepractice-parity-auditor/test_telepractice_parity_auditor.py), [`index.html`](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-pm-telepractice-parity-auditor/index.html), & [`agent_telepractice_parity_guardrails.json`](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-pm-telepractice-parity-auditor/agent_telepractice_parity_guardrails.json)

---

## Apa yang Dibangun & Masalah Praktis yang Diselesaikan

Pada sesi pagi ([Day 14 AM](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-am-ekuivalensi-tele-assessment-kbit2/README.md)), kita membedah fondasi konseptual di balik tonggak sejarah **KBIT-2 Revised (Pearson, 2022)** sebagai tes inteligensi terstandarisasi pertama dengan norma nasional terpadu untuk administrasi tatap muka (*in-person*) dan jarak jauh (*remote/telepractice*). Kita juga mengkaji kritik metodologis **Mulligan & Ayoub (2023)** dalam *Journal of Intelligence* serta pedoman resmi **Canadian Psychological Association (CPA, 2025)**: bahwa **ekuivalensi skor agregat ($d < 0.10$) tidak menjamin invariansi konstruk pada level peserta individual**.

Di lapangan, psikolog klinis, neuropsikolog, dan penguji sekolah sering menghadapi kendala nyata:
1. **Disparitas Perangkat Keras & Tampilan:** Peserta sering mengikuti tes menggunakan laptop kecil (13.3 inci), tablet mini, atau bahkan ponsel pintar (*smartphone*), melanggar aturan ketat Pearson (layar minimal 15.0 inci, area stimulus minimal 9.7 inci). Akibatnya, sudut visual retina menyusut dan parameter kesulitan butir soal ($b$-parameter) pada subtes *Matrices* dan *Verbal Knowledge* terdistorsi secara artifisial.
2. **Scaffolding Tersembunyi Fasilitator On-Site (*Clever Hans Effect*):** Orang tua atau pendamping yang duduk di samping peserta kerap memberikan isyarat mikro non-verbal (anggukan kepala, tatapan mata, tarikan napas) atau bisikan verbal tanpa disadari oleh psikolog di balik layar virtual.
3. **Latensi Transmisi Jaringan & Jitter Audio:** Fluktuasi koneksi internet rumah memicu kegagapan audio (*audio stuttering*) dan lag transmisi video yang memberikan penalti nir-konstruk pada subtes verbal berbatas waktu (*speeded/paced tasks*).
4. **Jebakan Ambang Batas Arbitrer (*Arbitrary Cut-off Fallacy*):** Distorsi teknis 1–3 poin dapat menyebabkan interval kepercayaan ($95\%\text{ CI}$) melintasi batas legal penentuan disabilitas intelektual ($\text{IQ} \le 70$) atau penerimaan kelas keberbakatan (*Gifted & Talented*, $\text{IQ} \ge 130$), menghasilkan konsekuensi hukum dan pendidikan yang fatal.

Untuk menjawab kebutuhan operasional ini, dibangun **Engine Audit Ekuivalensi Tele-Assessment KBIT-2 Revised & Simulator Paritas Evaluasi AI**: sebuah suite terpadu berbasis Python CLI (zero external dependencies) dan antarmuka web interaktif mandiri (*single-file HTML cockpit*).

```mermaid
flowchart TD
    subgraph InputAudit["Data Input Tele-Assessment / Evaluasi"]
        H[Hardware & Ukuran Layar]
        F[Pengawasan Fasilitator & Kamera]
        N[Latensi RTT & Jitter Jaringan]
        S[Skor KBIT-2 Terobservasi]
    end

    subgraph CoreEngine["Engine Kalkulasi Paritas (Python CLI / HTML Cockpit)"]
        D1["Display Engine:<br/>Sudut Visual Retina & Acuity Drag"]
        D2["Facilitator Engine:<br/>Indeks Clever Hans (CHRI) & Inflasi Skor"]
        D3["Network Engine:<br/>Penalti Latensi Speeded Tasks"]
        
        H --> D1
        F --> D2
        N --> D3
        
        D1 & D2 & D3 --> Aggregate["Kalkulator Net Distorsi Nir-Konstruk<br/>Δ = Inflasi - (Acuity Drag + Latency Drag)"]
    end

    subgraph OutputDecision["Luaran Diagnostik & Analogi AI"]
        Aggregate & S --> Fragility["Analisis Kerentanan Cut-off (IQ <= 70 / IQ >= 130)"]
        Fragility --> CPA["Draf Pernyataan Keterbatasan Formal CPA (2025)"]
        Aggregate --> AI["Simulator Paritas Evaluasi Model AI<br/>(Local FP16 vs Quantized Cloud API)"]
    end
```

---

## Arsitektur Fitur & Formula Psikometrik

### 1. Kalkulator Paritas Display & Sudut Visual Retina

Berdasarkan spesifikasi teknis Pearson (2022), area aktif stimulus visual digital wajib berukuran minimal **9.7 inci diagonal** dan layar komputer peserta wajib **minimal 15.0 inci diagonal**.

Besar sudut visual ($\theta$) yang dibentuk oleh stimulus pada retina mata peserta dihitung secara geometris:
$$\theta = 2 \cdot \arctan\left(\frac{h_{\text{stimulus}}}{2 \cdot d_{\text{jarak}}}\right) \cdot \frac{180}{\pi}$$
di mana tinggi layar $h = \text{diagonal} \cdot \sin(\arctan(9/16))$ untuk rasio aspek 16:9 standar.

Jika layar peserta lebih kecil dari 15.0 inci, peserta mengalami **Acuity Drag Penalty ($\Delta_{\text{acuity}}$)**:
$$\Delta_{\text{acuity}} = (15.0 - \text{diagonal}) \cdot 0.65 + \text{penalti perangkat}$$
Pada ponsel pintar (*smartphone*), Pearson melarang keras karena resolusi optik fisik menghalangi perbandingan simultan 6 gambar pilihan pada *Verbal Knowledge* dan pola kisi mikro pada *Matrices*, menambahkan penalti tetap sebesar $+4.5$ poin.

### 2. Indeks Risiko Clever Hans (*Clever Hans Risk Index / CHRI*)

Untuk mendeteksi risiko scaffolding fasilitator on-site sesuai pedoman CPA (2025) dan Pearson (2022):
$$\text{CHRI} = \min\left(1.0, \, w_{\text{cam}} + w_{\text{pos}} + 0.12 \cdot N_{\text{verbal}} + 0.08 \cdot N_{\text{gestural}}\right)$$
- $w_{\text{cam}} = 0.20$ jika tidak menggunakan arsitektur kamera sudut ganda (*dual-camera setup*).
- $w_{\text{pos}} = 0.40$ jika fasilitator duduk berhadapan langsung di depan peserta (*in front direct view*); $0.25$ jika duduk di meja yang sama (*beside same desk*); $0.00$ jika duduk di belakang peserta di luar garis pandang (*behind out of sight* - Standar Emas).
- Estimasi inflasi skor semu:
$$\Delta_{\text{infl}} = \text{posisi} + 1.5 \cdot N_{\text{verbal}} + 1.0 \cdot N_{\text{gestural}}$$

### 3. Penalti Latensi Jaringan (*Speeded Task Latency Drag*)

Pada subtes yang menuntut kelancaran verbal cepat (*Riddles*) atau waktu jeda respons:
- $\text{RTT} > 250\text{ ms}$: memicu penalti $2.5$ poin.
- $\text{Jitter} > 40\text{ ms}$: memicu kegagapan audio (*audio stuttering*), penalti $1.5$ poin.
- $\text{Packet Loss} > 3.0\%$: memicu jeda pembekuan layar (*stimulus freeze*), penalti $2.0$ poin.

### 4. Estimasi Skor Sejati Terkalibrasi & Kerentanan Batas (*Cut-Off Fragility*)

Net distorsi telepractice dihitung dari selisih efek inflasi dan defisit visual/jaringan:
$$\Delta_{\text{net}} = \Delta_{\text{infl}} - (\Delta_{\text{acuity}} + \Delta_{\text{latency}})$$
$$\hat{\text{IQ}}_{\text{adjusted}} = \text{IQ}_{\text{observed}} - \Delta_{\text{net}}$$

Interval kepercayaan $95\%$ ($\text{SEM} \approx 4.0$ poin untuk skor IQ Composite KBIT-2 Revised):
$$\text{CI}_{95\%} = \hat{\text{IQ}} \pm (1.96 \times 4.0) = \hat{\text{IQ}} \pm 7.84$$

Engine secara otomatis mengevaluasi **tiga batas hukum/diagnostik kritis**:
1. **Batas Disabilitas Intelektual ($\text{IQ} \le 70$):** Apakah batas atas interval kepercayaan melintasi ambang batas 70? Jika ya, skor diklasifikasikan sebagai `CRITICALLY_FRAGILE` dan dilarang digunakan untuk penempatan kelas tanpa evaluasi langsung.
2. **Batas Ambang Bawah / Borderline ($\text{IQ} \le 85$):** Menilai potensi misklasifikasi kebutuhan intervensi belajar.
3. **Batas Keberbakatan ($\text{IQ} \ge 130$):** Apakah scaffolding orang tua melambungkan peserta melewati batas 130 secara semu?

---

## Struktur Berkas & Panduan Menjalankan

### Struktur Direktori

```text
days/day-14-pm-telepractice-parity-auditor/
├── README.md                              # Dokumentasi komprehensif Bahasa Indonesia
├── meta.json                              # Metadata log pembelajaran harian
├── telepractice_parity_auditor.py         # Engine CLI utama (Python stdlib murni)
├── test_telepractice_parity_auditor.py    # Unit test suite terverifikasi (11 tests pass)
├── index.html                             # Single-file HTML simulator & cockpit interaktif
└── agent_telepractice_parity_guardrails.json # Schema guardrails AI evaluasi paritas
```

### 1. Menjalankan Python CLI Mini-Tool

Mini-tool ini dibangun menggunakan pustaka bawaan Python (`argparse`, `dataclasses`, `enum`, `json`, `math`) tanpa memerlukan `pip install`.

```bash
cd /home/antigravity/RafaGhassan/psych-learning-lab

# 1. Menampilkan menu bantuan lengkap
python3 days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py --help

# 2. Menjalankan Skenario Standar Emas Pearson 2022 (Klinik Terkontrol)
python3 days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py --scenario pearson-gold-standard

# 3. Menjalankan Skenario Laptop 13.3 Inci di Rumah Organik
python3 days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py --scenario small-laptop-home

# 4. Menguji Bencana Smartphone & Mencetak Draf Keterbatasan CPA 2025
python3 days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py --scenario smartphone-catastrophe --cpa-report

# 5. Audit Kustom Mandiri
python3 days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py \
  --screen 14.0 \
  --device laptop_compact \
  --no-dual-cam \
  --facilitator beside_same_desk \
  --verbal-prompts 2 \
  --composite-iq 72 \
  --cpa-report

# 6. Ekspor Luaran JSON Murni (Untuk Integrasi Pipeline CI / Agent Evaluator)
python3 days/day-14-pm-telepractice-parity-auditor/telepractice_parity_auditor.py --scenario small-laptop-home --json
```

### 2. Menjalankan Unit Test Suite

Suite pengujian mencakup 11 kasus uji otomatis yang memverifikasi keakuratan kalkulasi trigonometri sudut visual, aturan display Pearson, indeks Clever Hans, ambang batas latensi, analisis batas disabilitas intelektual, dan integrasi CLI.

```bash
python3 days/day-14-pm-telepractice-parity-auditor/test_telepractice_parity_auditor.py
```
*Hasil Verifikasi:* `Ran 11 tests in 0.093s — OK`.

### 3. Membuka Single-File Interactive HTML Simulator

Buka file [`index.html`](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-pm-telepractice-parity-auditor/index.html) langsung di peramban web tanpa memerlukan web server atau build step.
Fitur antarmuka meliputi:
- Pilihan skenario tolak ukur sekali klik (*Preset Scenarios*).
- Slider interaktif untuk ukuran layar, area stimulus, jarak pandang, RTT, dan jitter.
- Pengukur visual *Clever Hans Risk Index* real-time.
- Visualisasi garis kontinum IQ interaktif yang memperlihatkan pita interval kepercayaan ($95\%\text{ CI}$) terobservasi vs terkalibrasi relatif terhadap garis potong disabilitas ($\text{IQ} \le 70$) dan keberbakatan ($\text{IQ} \ge 130$).
- Generator otomatis dan tombol salin (*copy-to-clipboard*) untuk klausul pernyataan keterbatasan formal standar CPA (2025).

---

## Koneksi ke AI & Agentic Systems

Pelajaran dari ekuivalensi mode tele-assessment psikometrik memiliki analogi struktural 1:1 yang sangat mendalam dengan rekayasa evaluasi model AI modern (*LLM / Multimodal Evaluation Engineering*):

| Kerentanan Tele-Assessment Psikometri (Pearson / CPA) | Analogi Masalah Evaluasi Sistem AI | Mekanisme Kerusakan Pengukuran | Strategi Mitigasi Rekayasa AI |
| :--- | :--- | :--- | :--- |
| **Aturan Layar 15 Inci & Larangan Ponsel Pintar** | **VLM Visual Token Patch Downsampling** | Mengompresi diagram/grafik resolusi tinggi ke ukuran kisi tetap ($336 \times 336$) memicu halusinasi perseptual. Model gagal bukan karena nalar spasialnya lemah, melainkan keterbatasan resolusi input. | Melarang evaluasi penalaran visual pada gambar terkompresi; menggunakan arsitektur *native high-res tiling* atau multi-scale token patch. |
| **Bias Scaffolding Fasilitator (*Clever Hans Effect*)** | **Few-Shot Prompt Contamination & Leaked Cues** | Fasilitator on-site yang mengangguk saat anak ragu identik dengan prompt sistem yang membocorkan format solusi atau trik *few-shot* tersembunyi. | *Zero-shot audit* dan evaluasi adversarial tanpa struktur pembimbing untuk mengukur kompetensi penalaran intrinsik model. |
| **Latensi Jaringan & Gema Audio pada Speeded Tasks** | **Real-Time Voice AI Turn-Taking Latency & Jitter** | Latensi transmisi jaringan (RTT $> 250\text{ ms}$) mendistorsi tempo interaksi verbal pada model wicara dwiarah (*duplex streaming*), memicu pemotongan ucapan (*barge-in clash*). | Menerapkan *jitter buffer calibration* dan evaluasi terisolasi antara akurasi nalar linguistik dan performa transmisi WebRTC. |
| **Paradoks Ekuivalensi Skor Rerata ($d < 0.10$)** | **Paritas Semu Model Lokal FP16 vs Cloud API Terkuantisasi** | Skor agregat benchmark publik (MMLU/HumanEval) yang serupa menyembunyikan varians performa ekstrem pada butir batas (*edge cases*) akibat kuantisasi bobot (INT4/AWQ). | Wajib menguji *construct invariance* (stabilitas distribusi logprob token dan respons butir per butir), bukan sekadar rerata akurasi agregat. |
| **Arbitrary Cut-Off Fallacy ($\text{IQ} \le 70$ / $\text{IQ} \ge 130$)** | **False Leaderboard Ranking Inversion** | Perbedaan skor kecil yang berada di dalam margin of error ($\text{SEM}$) dijadikan klaim keunggulan model baru di leaderboard publik. | Menerapkan interval kepercayaan terkalibrasi dan uji signifikansi statistik (Bootstrap CI) sebelum mempublikasikan perbandingan peringkat model. |

Schema penjaga evaluasi formal telah dikompilasi ke dalam [`agent_telepractice_parity_guardrails.json`](file:///home/antigravity/RafaGhassan/psych-learning-lab/days/day-14-pm-telepractice-parity-auditor/agent_telepractice_parity_guardrails.json), menyediakan kerangka kerja 4-zona paritas bagi agen evaluator otomatis:
- **Tier 1: Parity Certified** (Standar terverifikasi, dapat dibandingkan dengan norma dasar).
- **Tier 2: Qualified with Caveats** (Deviasi minor, wajib mencantumkan klausul keterbatasan model).
- **Tier 3: Invalidation Recommended** (Kontaminasi varians nir-konstruk parah, hasil uji dikarantina).
- **Tier 4: Circuit Breaker Triggered** (Interval skor melintasi batas kritis keselamatan atau penempatan).

---

## Catatan Proses & Refleksi

- **Ilusi Kesederhanaan di Balik Layar:** Membangun kalkulator sudut visual retina menyadarkan kita betapa rapuhnya asumsi "tes online sama saja dengan tes tatap muka". Perbedaan diagonal layar dari 15.6 inci ke 13.3 inci saja menyusutkan luas tampilan stimulus sebesar hampir 27%. Pada tes inteligensi non-verbal seperti *Matrices*, detail terkecil (seperti arah arsiran garis atau sudut rotasi bentuk geometris) adalah penentu batas antara kemampuan inteligensi fluida murni dan keterbatasan akomodasi mata manusia.
- **Etika Transparansi CPA (2025):** Standar etika psikologi tele-assessment mengajarkan kejujuran metodologis yang sangat tinggi: ketika ada gangguan koneksi internet atau fasilitator yang mengintervensi, psikolog dilarang menyembunyikannya demi laporan yang mulus. Standar ini harus menjadi teladan bagi komunitas riset AI, di mana skor benchmark sering dipoles melalui pemilihan prompt tersembunyi (*cherry-picked prompts*) atau evaluasi pada API terkuantisasi tanpa dokumentasi transparan.
- **Kekuatan Zero-Dependency Python:** Membangun seluruh kalkulasi audit trigonometri, simulasi SEM, dan penanganan CLI hanya dengan modul bawaan Python membuktikan bahwa alat evaluasi yang kokoh dan portabel tidak memerlukan tumpukan pustaka pihak ketiga yang rumit. Kemandirian ini memungkinkan alat audit dijalankan di lingkungan produksi mana pun secara instan.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf X (Twitter):
> Day 14 (18:00) — Rilis Praktis: KBIT-2 Revised Telepractice Parity Auditor & AI Evaluation Cockpit 🛠️🧠
>
> Pagi tadi kita membedah bahaya paradoks ekuivalensi skor tele-assessment (Pearson 2022 / CPA 2025). Sore ini, aku mengubah teori tersebut menjadi artefak kode nyata di GitHub:
>
> 🚀 Yang dibangun hari ini:
> 1. Python CLI Mini-Tool (stdlib murni, zero dependency) untuk mengaudit kepatuhan layar 15 inci, rasio sudut visual retina, indeks Clever Hans pendamping, dan latensi jaringan.
> 2. Analisis Cut-Off Fragility: mendeteksi apakah distorsi teknis 1-2 poin membalikkan keputusan taruhan tinggi (disabilitas IQ <= 70 atau keberbakatan IQ >= 130) di dalam pita SEM 95% CI.
> 3. Simulator Paritas Evaluasi AI: memetakan defisit display tele-assessment ke token downsampling pada Vision-Language Models, serta Clever Hans bias ke few-shot prompt leakage!
> 4. Single-File HTML Cockpit interaktif dengan visualisasi garis kontinum IQ real-time dan generator draf pernyataan keterbatasan resmi CPA (2025).
>
> 11/11 unit tests pass. Open source & live di repo psych-learning-lab!
>
> #Psychology #AI #Psychometrics #EvaluationEngineering #BuildInPublic

### Draf Instagram Story (3 Slide):
- **Slide 1:** *(Cuplikan layar antarmuka cockpit `index.html` dengan dial Clever Hans dan grafik IQ)*  
  *"Day 14 (18:00) — Rilis praktis! Membangun KBIT-2 Revised Telepractice Parity Cockpit: kalkulator paritas display, detektor bias fasilitator (Clever Hans Index), dan analisis kerentanan skor taruhan tinggi."*
- **Slide 2:** *(Diagram Mermaid alur net distorsi nir-konstruk)*  
  *"Kenapa pergeseran 1-2 poin akibat Wi-Fi lag atau layar laptop kecil sangat berbahaya? Di dunia psikometri, ini bisa menggugurkan hak anak atas program pendidikan khusus (IQ <= 70). Di AI, ini memicu klaim palsu peringkat model di leaderboard publik!"*
- **Slide 3:** *(Terminal screenshot menjalankan `telepractice_parity_auditor.py` dengan luaran CPA 2025 report)*  
  *"Lengkap dengan Python CLI tool zero-dependency, 11 automated unit tests terverifikasi, dan guardrails evaluasi AI terstruktur. Cek kode lengkapnya di GitHub!"*

</details>
