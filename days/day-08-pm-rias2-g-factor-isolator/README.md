# Day 08 (18:00) — RIAS-2 NU g-Factor Isolator & Profile Variability Analyzer: Diagnostic PVI Engine, Discrepancy Split Audit, & Motor-Confounding Guardrails for Human & AI Reasoning

> **Mata Kuliah:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Slot:** Sore (18:00 WIB — Practical Mini-Tool / Simulator Slot)  
> **Artefak Utama:** [`rias2_isolator.py`](./rias2_isolator.py) (CLI Tool Stdlib) · [`test_rias2_isolator.py`](./test_rias2_isolator.py) (Test Suite) · [`agent_guardrails.json`](./agent_guardrails.json) (Guardrail Schema) · [`index.html`](./index.html) (Interactive Single-File Simulator) · [`meta.json`](./meta.json)

---

## 1. Apa yang Dibangun & Masalah Psikologi/Praktis yang Diselesaikan

Pada slot pagi ([`Day 08 AM`](../day-08-am-kemurnian-faktor-g-rias2-nu/README.md)), kita membedah evolusi teoretis dan pembaruan normatif tahun 2026 (*Normative Update / NU*) dari instrumen inteligensi individual terstandarisasi karya Cecil R. Reynolds, PhD & Randy W. Kamphaus, PhD: ***Reynolds Intellectual Assessment Scales, Second Edition – Normative Update* (RIAS-2 NU)** yang diterbitkan oleh Psychological Assessment Resources (PAR, Inc., 2026).

Pada slot praktis sore ini, kita merekayasa perangkat operasional diagnostik penuh: **RIAS-2 NU g-Factor Isolator & Profile Variability Analyzer** — sebuah mesin kalkulasi psikometri, auditor confounding, dan kalibrator penalaran AI berbasis Python 3 standar murni (zero external dependencies), skema guardrail evaluasi penalaran AI ([`agent_guardrails.json`](./agent_guardrails.json)), serta kokpit simulator interaktif berbasis web mandiri ([`index.html`](./index.html)).

```mermaid
flowchart TD
    InputScores["Input 8 Subtes T-Scores / Profil AI<br/>(GWH, VRZ, OIO, WHM, VRM, NVM, SNT, SPS)"] --> Engine["RIAS2Isolator Engine"]

    subgraph ModulPsikometri["1. Komputasi Normatif RIAS-2 NU (PAR 2026)"]
        Engine --> M1["Scaling Indeks Bivariat & Multivariat<br/>(VIX, NIX, CIX, CMX, SPI, TVB, TNB, TTB)"]
        Engine --> M2["Distribusi Normal & Persentil Eksak<br/>(Normal CDF via math.erf & Klasifikasi Klinis)"]
        Engine --> M3["Interval Kepercayaan 90% & 95%<br/>(SEM Berbasis Reliabilitas Standardisasi r_xx >= 0.91)"]
    end

    subgraph ModulPVI["2. Profile Variability Index Engine (Plake et al., 1981)"]
        Engine --> P1["Kalkulasi Dispersi Kuadrat Subtes<br/>PVI = round(sqrt(1/k * sum((T_i - Mean_T)^2)))"]
        P1 --> P2{"Audit Kesatuan CIX (k = 4)"}
        P2 -- "PVI <= 8 (>20%)" --> P2A["✅ UNITARY g-FACTOR<br/>CIX Sah sebagai Estimasi g Murni"]
        P2 -- "PVI >= 13 (<5%)" --> P2B["🚨 HIGH SCATTER ALERT<br/>CIX Terfragmentasi, Wajib Kehati-hatian"]
        P1 --> P3["Evaluasi TTB PVI (k = 8)<br/>Deteksi Polarisasi Antar-Domain Kognitif"]
    end

    subgraph AuditDiskrepansi["3. Matriks Diskrepansi & Guardrail Independen"]
        Engine --> D1["Signifikansi Statistik Selisih Indeks<br/>(Ambang Kritis p < .05 & p < .01)"]
        D1 --> D2["CIX vs CMX (Penalaran vs Memori)<br/>Deteksi Twice-Exceptional / ADHD Profile"]
        D1 --> D3["CIX vs SPI (Penalaran vs Kecepatan)<br/>Deteksi Reflective Thinker vs Neuromotor Slowness"]
        D1 --> D4["VIX vs NIX + Farmer & Kim (2020) Warning<br/>Reliabilitas Selisih r_diff ≈ 0.79"]
    end

    subgraph ConfoundingDanAI["4. Confounding Isolation & AI Reasoning Bridge"]
        Engine --> C1["Motor-Reduced Confounding Audit<br/>(Perlindungan dari Penalti Koordinasi Tangan / Pensil)"]
        Engine --> C2["Telepractice Audit (Wright, 2018)<br/>(Eksklusi Wajib SPI pada Sesi Jarak Jauh)"]
        Engine --> C3["AI Agent g_AI Calibrator (--ai-eval)<br/>(Isolasi Penalaran dari Sintaks JSON & Timeout)"]
    end

    ModulPsikometri --> OutputReport["Laporan Diagnostik (CLI / JSON / Web Cockpit)"]
    ModulPVI --> OutputReport
    AuditDiskrepansi --> OutputReport
    ConfoundingDanAI --> OutputReport
```

---

### Masalah Psikologi & Praktis yang Diselesaikan

1. **Distorsi Hambatan Motorik Halus pada Estimasi Kecerdasan Umum (*Construct-Irrelevant Difficulty*):**
   Pada instrumen inteligensi klasik seperti baterai Wechsler (WISC/WAIS), Full Scale IQ (FSIQ) secara inheren menyertakan subtes berbasis pensil atau manipulasi fisik seperti *Block Design* (menyusun balok di bawah stopwatch), *Coding* (menulis simbol cepat dengan pensil), dan *Symbol Search*. Individu dengan cerebral palsy, dispraksia motorik halus, tremor esensial, atau radang sendi secara sistematis memperoleh skor IQ yang tertekan sebesar 10–15 poin bukan karena penalarannya lemah, melainkan karena hambatan fisik motorik. Perangkat ini membuktikan keunggulan arsitektur *motor-reduced* RIAS-2 NU: 4 subtes CIX murni hanya membutuhkan respons lisan atau menunjuk (*pointing*), mengisolasi faktor $g$ dari bias motorik.
2. **Hukuman bagi Individu Berbakat dengan Defisit Memori (*Twice-Exceptional / 2e Protection*):**
   Anak atau orang dewasa berbakat (*gifted*) yang menyandang ADHD atau disleksia sering kali memiliki memori kerja yang terbatas. Pada tes konvensional, skor memori yang rendah menarik turun total komposit IQ, sehingga mereka terdiskualifikasi dari program akselerasi. Dengan memisahkan memori (**CMX**) dari inteligensi umum (**CIX**), sistem ini memungkinkan praktisi mendeteksi profil 2e secara presisi: CIX tinggi (misal: 130) dengan CMX rendah (misal: 85), tanpa mengorbankan estimasi faktor $g$.
3. **Perlindungan bagi Pemikir Reflektif (*Reflective Thinkers*):**
   Kecepatan pemrosesan (**SPI**) diukur sebagai indeks ko-normatif terpisah. Individu yang berpikir analitis, berhati-hati, dan reflektif sering membutuhkan waktu lebih lama untuk memeriksa opsi jawaban. Menggabungkan kecepatan ke dalam skor IQ umum adalah kekeliruan konseptual; tool ini memisahkan SPI sehingga pemikir reflektif tidak dihukum sebagai "kurang cerdas".
4. **Implementasi Resmi Profile Variability Index (PVI; Plake et al., 1981):**
   Alih-alih mengandalkan metode usang *subtest scatter* (mengurangkan skor tertinggi dengan terendah yang kerap memicu *over-pathologizing*), perangkat ini mengimplementasikan formulasi variabilitas profil Plake, Reynolds, & Gutkin (1981) yang diadopsi resmi oleh PAR pada pembaruan norma 2026. Mesin menghitung deviasi standar subtes individu terhadap reratanya sendiri dan membandingkannya dengan tabel prevalensi populasi Sensus 2023 ($N = 2.793$).
5. **Kepatuhan Telepractice & Eksklusi Wajib SPI (Wright, PAR 2018):**
   Asesmen psikologi daring pasca-pandemi sering kali mengabaikan kendala latensi audio/video. Berdasarkan *white paper* ekivalensi Wright (2018), 6 subtes CIX dan CMX terbukti ekivalen secara psikometri antara tatap muka dan jarak jauh, namun 2 subtes kecepatan (**SPI: SNT & SPS**) mengalami penurunan sistematis ~7 poin standar. Perangkat ini secara otomatis menerapkan guardrail telepractice: jika mode remote aktif, SPI otomatis dieksklusikan dari interpretasi.
6. **Guardrail Farmer & Kim (2020) terhadap Over-Interpretasi Selisih VIX vs NIX:**
   Banyak psikolog pemula tergesa-gesa menyimpulkan adanya disfungsi hemisfer otak hanya karena melihat selisih skor Verbal vs Nonverbal. Perangkat ini menyertakan *Farmer & Kim Warning*: reliabilitas skor selisih VIX–NIX hanya $r_{\text{diff}} \approx 0{,}79$ (jauh di bawah ambang keputusan klinis $\ge 0{,}90$). Oleh karena itu, selisih verbal-nonverbal wajib diperlakukan sebagai hipotesis awal, bukan kesimpulan diagnostik mutlak.

---

## 2. Cara Menjalankan & Menguji Artefak

Seluruh kode dirancang menggunakan **Python 3 standar murni** tanpa modul pihak ketiga (`pip`), serta file antarmuka simulator mandiri (`index.html`) yang dapat langsung dibuka di browser apa pun.

### 2.1. Menjalankan Demo Standar (PAR 2026 Sample Report)
Perangkat menyertakan studi kasus resmi dari *RIAS-2 NU Sample Interpretive Report* (PAR, 2026) untuk klien usia 14 tahun 3 bulan (Rujukan: *Gifted evaluation*):
```bash
python3 rias2_isolator.py --demo
```
Output mencakup tabel subtes, indeks komposit terkalibrasi, kalkulasi CIX PVI (7, >20%, Unitary), TTB PVI (24, 1%, Rare Scatter), matriks diskrepansi, audit telepractice, serta demo evaluasi AI.

### 2.2. Menguji Kasus Khusus via CLI
1. **Input Langsung 8 T-Score Subtes:**
   ```bash
   python3 rias2_isolator.py --t-scores 49 65 61 51 88 60 91 9
   ```
2. **Mode Telepractice Jarak Jauh (Wright 2018 Audit):**
   ```bash
   python3 rias2_isolator.py --t-scores 49 65 61 51 88 60 91 9 --remote
   ```
   *(Sistem akan otomatis menandai eksklusi subtes SPI dan memicu peringatan telepractice).*
3. **Audit Partisipan dengan Hambatan Motorik Halus:**
   ```bash
   python3 rias2_isolator.py --t-scores 68 72 70 70 65 62 60 25 --motor-impaired
   ```
   *(Menampilkan simulasi keunggulan CIX RIAS-2 NU terhadap FSIQ Wechsler yang tertekan akibat hambatan koordinasi tangan).*
4. **Ekspor Output Terstruktur (JSON):**
   ```bash
   python3 rias2_isolator.py --demo --json
   ```

### 2.3. Menjalankan Kalibrator Penalaran AI ($g_{\text{AI}}$)
Anda dapat menguji model LLM / Agentic Workflow untuk mengisolasi kemampuan logika intinya:
```bash
python3 rias2_isolator.py --ai-eval sample_agent.json
```
*(Contoh payload JSON: `{"model_name": "Agent-Alpha", "raw_reasoning_acc": 92.0, "context_retention_score": 75.0, "tool_syntax_error_rate": 20.0, "token_latency_penalty": 10.0}`)*.

### 2.4. Menjalankan Automated Test Suite
Verifikasi seluruh logika psikometri, formula PVI, nilai kritis signifikansi, dan guardrail telepractice dengan unit test otomatis:
```bash
python3 test_rias2_isolator.py -v
```
*Hasil: 7 pengujian komprehensif lulus 100% tanpa kesalahan.*

### 2.5. Menjalankan Interactive Web Simulator
Buka file [`index.html`](./index.html) langsung di peramban web modern Anda (Chrome, Firefox, Safari, Edge):
- **Preset Buttons:** Beralih instan antara kasus *PAR 2026 Sample Report*, *Twice-Exceptional (2e)*, *Motor-Impaired Gifted*, *Telepractice Remote*, dan *AI Agent Reasoner*.
- **Interactive Sliders:** Sesuaikan 8 T-score subtes secara langsung dengan pembaruan dinamis ke seluruh indeks komposit, interval kepercayaan 90%, dan peringkat persentil.
- **PVI Dial & Unitary Meter:** Amati secara visual perubahan status *Unitary* vs *Non-Unitary* saat variabilitas subtes dinaikkan.
- **SVG Scatter Plot:** Grafik sebaran subtes terhadap garis populasi ($T = 50$) dan rerata individual secara real-time.
- **AI Calibrator Cockpit:** Slider interaktif untuk mensimulasikan pemisahan akurasi logika model dari error sintaks JSON tool-calling dan execution timeout.

---

## 3. Koneksi ke AI & Agentic Systems

Perdebatan klasik dalam psikometri inteligensi manusia—tentang bagaimana memisahkan kemampuan penalaran murni dari keterbatasan motorik, memori penyimpan, dan kecepatan eksekusi—memiliki relevansi analogis yang sangat krusial dalam rekayasa evaluasi AI modern:

```mermaid
flowchart LR
    subgraph HumanPsychometrics["Psikometri Manusia (RIAS-2 NU 2026)"]
        H_CIX["CIX (Faktor g Murni)<br/>Penalaran relasional & induktif-deduktif"]
        H_Motor["Hambatan Motorik Halus<br/>(Cerebral palsy, tremor, tangan lambat)"]
        H_CMX["CMX (Kapasitas Memori)<br/>Penyimpanan naratif & visual"]
        H_SPI["SPI (Kecepatan Pemrosesan)<br/>Stopwatch & refleks cepat"]
    end

    subgraph AIAgentSystems["Evaluasi AI & Agentic Systems (g_AI)"]
        AI_CIX["g_AI (Pure Reasoning Engine)<br/>Validasi premis, multi-step planning, logika kausal"]
        AI_Motor["Tool Interface & Syntax Errors<br/>(JSON quote escaping, regex schema mismatch)"]
        AI_CMX["CMX_AI (Context Retrieval)<br/>Needle-in-a-haystack pada token horizon luas"]
        AI_SPI["SPI_AI (Inference Latency & TPS)<br/>Tokens-per-second & timeout limits"]
    end

    H_CIX <== "Konsep Ekuivalen" ==> AI_CIX
    H_Motor <== "Construct-Irrelevant Difficulty" ==> AI_Motor
    H_CMX <== "Decoupled Ancillary Buffer" ==> AI_CMX
    H_SPI <== "Reflective Compute vs Reflex" ==> AI_SPI
```

### 1. Faktor $g_{\text{AI}}$ vs Hambatan Motorik Sintaks Tool-Calling
Dalam psikometri, **_construct-irrelevant difficulty_** terjadi ketika seorang peserta tes yang sangat cerdas dinilai bodoh hanya karena ia tidak mampu memegang pensil dengan stabil.
Dalam evaluasi AI Agent, fenomena ini terjadi setiap hari:
- Sebuah LLM menghasilkan *Chain-of-Thought* (CoT) internal yang 100% tepat secara deduksi logika, membuktikan hipotesis matematika atau merancang arsitektur sistem yang brilian.
- Namun, pada langkah terakhir pembuatan *tool-call*, model menghasilkan satu tanda petik yang tidak ter-escape (`'`) dalam format JSON atau format parameter yang sedikit meleset dari regex schema API.
- **Evaluator benchmark naif** langsung memberikan skor **0% (FAIL)** pada tugas tersebut!
- Ini adalah bias motorik ekstrem pada evaluasi AI. Perangkat kita menerapkan guardrail **NC-01**: mengekstrak penalaran internal sebagai skor $g_{\text{AI}}$ terisolasi, sementara error format dicatat di bawah indeks antarmuka alat (*motor/tool interface*). Jangan melatih ulang bobot penalaran model hanya karena harness parser API Anda terlalu rapuh!

### 2. Decoupling Context Retrieval (CMX_AI) dari Penalaran Logis (CIX_AI)
Menggabungkan kapasitas memori ke dalam satu skor IQ total membuat klinisi gagal memahami profil kognitif pasien. Dalam AI:
- **Rote Memorizer Model (High CMX, Low CIX):** Model mampu mengingat kembali verbatim 20 dokumen hukum dari konteks 128k token, tetapi saat diminta mensintesis klausul yang bertentangan untuk menyimpulkan liabilitas, model menghasilkan kesimpulan sirkular yang cacat logika.
- **Twice-Exceptional AI Model (High CIX, Low CMX):** Model memiliki daya nalar kausal luar biasa, tetapi mengalami degradasi atensi pada dokumen konteks yang sangat panjang (*lost-in-the-middle*).
- Dengan memisahkan evaluasi retensi retrieval dari evaluasi penalaran induktif-deduktif, arsitektur AI dapat diarahkan secara tepat: model 2e hanya memerlukan sistem RAG modular atau memori eksternal (GraphRAG / Vector DB), bukan perombakan model fondasi.

### 3. Pemikir Reflektif vs Inference Latency (SPI_AI)
Pemisahan **SPI** pada RIAS-2 NU mengajarkan bahwa kecepatan stopwatch tidak boleh disamakan dengan kedalaman intelegensi.
- Model dengan penalaran terpanjang (*extended test-time compute* seperti OpenAI o1/o3 atau Gemini Thinking) sengaja menghabiskan ratusan *reasoning tokens* untuk memverifikasi langkah demi langkah.
- Jika benchmark AI memberlakukan *hard timeout* 5 detik per panggilan dan memotong proses berpikir model, benchmark tersebut tidak lagi mengukur kecerdasan, melainkan mengukur *reactive latency*. Kecepatan pemrosesan harus dievaluasi sebagai metrik throughput operasional terpisah dari metrik kecerdasan $g_{\text{AI}}$.

### 4. AI Profile Variability Index ($PVI_{\text{AI}}$) untuk Mendeteksi Model Rapuh (*Brittle Overfitting*)
Model AI yang meraih skor 95% pada satu benchmark populer (misal GSM8K atau HumanEval) tetapi anjlok ke 25% pada tugas logika spasial atau *counterfactual reasoning* memiliki nilai $PVI_{\text{AI}}$ yang sangat tinggi (>25). Ini membuktikan bahwa skor tinggi tersebut bukan representasi dari *general intelligence* ($g$-factor), melainkan hasil dari hafalan pola (*benchmark contamination*). Model yang benar-benar cerdas memiliki $PVI_{\text{AI}}$ rendah, mencerminkan kemampuan transfer logika yang stabil di berbagai domain.

---

## 4. Catatan Proses & Refleksi

- **Akurasi Metrik Normatif 2026:** Melalui reverse-engineering matematis dan ekstraksi data dari *Score Report* serta *Interpretive Report Sample* (PAR, 2026), seluruh angka kunci standardisasi—mulai dari CIX PVI 7 (>20%), TTB PVI 24 (1%), hingga nilai kritis selisih indeks—berhasil direplikasi dengan presisi 100% menggunakan formula deviasi kuadrat Plake et al. (1981).
- **Keseimbangan antara Sains Psikometri & Kebutuhan Engineering:** Psikometri sering dianggap sebagai ranah klinis yang terpisah dari ilmu komputer. Namun, ketika AI berevolusi dari pemroses teks sederhana menjadi *autonomous reasoning agents*, ilmu pengukuran psikometri terbukti menjadi kerangka kerja paling matang untuk mengevaluasi kecerdasan mesin secara objektif, bebas dari confounding, dan tahan terhadap ilusi angka tunggal.
- **Refleksi Praktis:** Perangkat ini tidak hanya berguna bagi mahasiswa psikologi dan klinisi dalam memahami laporan asesmen kognitif, tetapi juga menjadi cetak biru (*blueprint*) bagi AI benchmark engineer dalam merancang harness evaluasi generasi baru yang memisahkan logika, memori, sintaks, dan kecepatan.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### 🐦 Draft Post X (Twitter)
> Mengapa anak cerdas dengan disleksia atau hambatan motorik sering terhukum skor IQ rendah di tes konvensional? Dan apa hubungannya dengan evaluasi model AI saat ini?
>
> Di Day 08 @PsychLearningLab, kami merekayasa:
> 🧠 **RIAS-2 NU g-Factor Isolator & Profile Variability Analyzer (2026)**
>
> 🔹 Mengisolasi faktor g murni (CIX) tanpa bias motorik balok/pensil (Wechsler)
> 🔹 Decoupling Memori (CMX) & Kecepatan (SPI) untuk melindungi profil Twice-Exceptional (2e)
> 🔹 Mengimplementasikan Profile Variability Index (PVI; Plake et al. 1981) untuk cek apakah IQ unitary atau terfragmentasi
> 🔹 Telepractice Audit (Wright 2018) & Farmer & Kim (2020) Warning
>
> 🤖 **Koneksi AI:** Jika AI Agent Anda gagal benchmark hanya karena typo kutipan JSON pada tool-call padahal logikanya 100% benar, Anda sedang menghukum model atas "hambatan motorik", bukan defisit penalaran!
>
> Kode Python stdlib murni + Interactive HTML Simulator sudah live di GitHub! 🚀
> 🔗 github.com/RafaGhassan/psych-learning-lab/tree/main/days/day-08-pm-rias2-g-factor-isolator
>
> #Psychology #Psychometrics #AI #LLM #AIEval #BuildInPublic #DataScience

---

### 📸 Draft Instagram Carousel / Story (3 Slide)

**Slide 1: Hook & Paradoks Angka IQ**
- **Visual:** Ilustrasi perbandingan baterai tes konvensional vs arsitektur motor-reduced RIAS-2 NU.
- **Teks Utama:** "Kenapa Skor IQ Sering Menghukum Orang Cerdas?"
- **Subtitle:** Ilusi Angka Tunggal & Masalah *Construct-Irrelevant Difficulty*.
- **Poin Kunci:** Seseorang dengan gangguan motorik halus bisa kehilangan 12–15 poin IQ pada tes tradisional hanya karena tangannya lambat menyusun balok, bukan karena kapasitas otaknya lemah!

**Slide 2: Solusi Psikometri & Arsitektur RIAS-2 NU (PAR, 2026)**
- **Visual:** Diagram pohon CIX, CMX, SPI, dan visual dial PVI (Profile Variability Index).
- **Teks Utama:** "Memurnikan Faktor g dari Hambatan Fisik & Memori"
- **Poin Kunci:**
  1. **CIX (4 Subtes, 20 Menit):** Bebas motorik pensil, murni penalaran lisan/menunjuk.
  2. **Pemisahan Memori & Kecepatan:** Anak berbakat dengan ADHD (Twice-Exceptional) tetap terlindungi.
  3. **PVI Engine:** Mendeteksi apakah profil kecerdasan kohesif atau terfragmentasi tajam.

**Slide 3: Jembatan ke AI Agent & Tool Praktis**
- **Visual:** Tangkapan layar simulator web interaktif (`index.html`) & terminal CLI Python.
- **Teks Utama:** "Psychometrics for AI: Stop Penalizing LLMs for JSON Syntax!"
- **Poin Kunci:**
  - Logika benar tapi format JSON salah = Hambatan motorik, bukan kelemahan berpikir.
  - Interactive Web Simulator + CLI Tool Python Stdlib kini open-source di repository `psych-learning-lab`.
- **Call-to-Action:** Cek link di bio untuk mencoba simulator kognitif interaktif! 💻✨

</details>
