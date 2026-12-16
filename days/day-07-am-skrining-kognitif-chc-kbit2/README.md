# Day 07 (06:00) — Skrining Kognitif Berbasis Teori CHC: Dikotomi Inteligensi Kristalisasi ($G_c$) vs Fluida ($G_f$), Batasan Skrining 20 Menit, & Evaluasi Penalaran AI (KBIT-2 Revised × AI Benchmarking)

> **Mata Kuliah / Domain:** KBIT-2 Revised (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_chc_cognitive_screening.json`](./eval_rubric_chc_cognitive_screening.json)

---

## Inti Konsep

Setelah 6 hari mendalami wawancara perilaku di dunia kerja (*Behavioral Event Interview*), laboratorium hari ini memperluas lensa ke ranah **psikometri dan asesmen kognitif individual**. Fokus kajian kita adalah instrumen legendaris karya Alan S. Kaufman & Nadeen L. Kaufman yang diperbarui oleh Pearson pada Agustus 2022: ***Kaufman Brief Intelligence Test, Second Edition Revised* (KBIT-2 Revised)**.

Banyak orang mengira tes IQ adalah satu angka tunggal keramat yang mencerminkan "seberapa pintar otak seseorang". Namun dalam psikometri modern berbasis teori **Cattell–Horn–Carroll (CHC)**, kecerdasan bukanlah entitas monolitik, melainkan arsitektur berlapis (*three-stratum architecture*) yang terdiri dari domain-domain kognitif independen dengan dinamika perkembangan yang sangat berbeda.

```mermaid
flowchart TD
    subgraph CHC["Arsitektur Kognitif CHC (Cattell-Horn-Carroll)"]
        G["Stratum III: General Ability (g)"]
        G --> Gc["Stratum II: Crystallized Intelligence (Gc)<br/>Pengetahuan terakuisisi, kosakata, wawasan budaya"]
        G --> Gf["Stratum II: Fluid Intelligence (Gf)<br/>Penalaran abstrak, induksi aturan baru, visual-spasial"]
        G -.-> Other["Stratum II Lainnya (Tidak diukur KBIT-2)<br/>Gsm (Memory), Gs (Speed), Gq (Quantitative)"]
    end

    subgraph KBIT["Pemetaan Subtes KBIT-2 Revised (20 Menit Skrining)"]
        Gc --> Sub1["1. Verbal Knowledge<br/>(Kosakata reseptif & gambar)"]
        Gc --> Sub2["2. Riddles<br/>(Penalaran deduktif verbal tertutup)"]
        Gf --> Sub3["3. Matrices<br/>(Analogi pola & logika nonverbal)"]
    end
```

---

### 1. Landasan Teori CHC: Dikotomi $G_c$ vs $G_f$

Pondasi psikometri KBIT-2 Revised berakar pada sintesis teori **Raymond Cattell (1943, 1963)**, **John Horn (1965)**, dan **John B. Carroll (1993)**:

1. **Inteligensi Kristalisasi (*Crystallized Intelligence / $G_c$*):**
   - Mengukur kedalaman dan keluasan pengetahuan yang telah diinternalisasi seseorang melalui pendidikan formal, sosialisasi budaya, dan akumulasi pengalaman hidup.
   - Bersifat kumulatif: cenderung stabil atau bahkan terus meningkat seiring bertambahnya usia hingga dewasa madya.
   - Dalam KBIT-2 Revised, domain ini diukur melalui dua subtes verbal:
     - ***Verbal Knowledge*:** Memilih 1 dari 6 gambar yang merepresentasikan kata atau konsep yang disebutkan penguji (tanpa menuntut kemampuan membaca atau mengeja).
     - ***Riddles*:** Memecahkan teka-teki verbal berbasis pembatasan majemuk (*multi-constraint satisfaction*) yang dijawab tepat dengan satu kata.
2. **Inteligensi Fluida (*Fluid Intelligence / $G_f$*):**
   - Mengukur kapasitas murni memecahkan masalah baru (*novel problem solving*), mengidentifikasi relasi abstrak, dan melakukan penalaran logis induktif-deduktif tanpa mengandalkan pengetahuan yang dihafal sebelumnya.
   - Lebih independen dari latar belakang bahasa atau kurikulum sekolah, namun mengalami penurunan bertahap (*natural aging decline*) lebih awal dibandingkan $G_c$.
   - Dalam KBIT-2 Revised, domain ini diukur secara eksklusif melalui subtes ***Matrices***: melengkapi matriks 2x2 atau relasi visual abstrak mirip *Raven’s Progressive Matrices*.

---

### 2. Anatomi Tiga Subtes KBIT-2 Revised

| Subtes | Domain CHC | Format Stimulus | Respons Partisipan | Konstruk yang Diukur |
| :--- | :--- | :--- | :--- | :--- |
| **Verbal Knowledge** | $G_c$ (Crystallized) | Halaman berisi 6 gambar konkret | Menunjuk (*pointing*) atau menyebutkan angka | Kosakata reseptif & pemahaman konsep visual-lingua |
| **Riddles** | $G_c$ (Crystallized) | Item 1–8: Gambar + verbal; Item 9+: Verbal murni | Lisan 1 kata (*single-word open vocal*) | Penalaran verbal deduktif & pembatasan konsep |
| **Matrices** | $G_f$ (Fluid) | Gambar konkret (anak kecil) hingga pola abstrak geometris | Menunjuk pilihan alternatif | Penalaran analogi visual, induksi aturan relasional |

---

### 3. Mengapa 20 Menit? Skrining Singkat vs Baterai Diagnostik Komprehensif

Salah satu poin paling krusial dalam manual KBIT-2 Revised (Kaufman & Kaufman, 2022) adalah **batasan metodologis instrumen**:

> **Prinsip Emas Skrining:** KBIT-2 Revised dirancang sebagai alat skrining cepat (± 20 menit) untuk triase awal, verifikasi kelayakan riset, atau estimasi kasar status kognitif. Instrumen ini **BUKAN** pengganti baterai diagnostik komprehensif.

```mermaid
flowchart LR
    Pasien["Kandidat / Partisipan"] --> Screener["KBIT-2 Revised (20 Menit)<br/>Skrining Cepat Gc & Gf"]
    Screener -->|Skor Normal / Stabil| Selesai["Riset / Triase Memadai"]
    Screener -->|Diskrepansi Ekstrem / Dugaan Gangguan Klinis| FullBattery["Rujukan ke Baterai Komprehensif<br/>(WISC-V, KABC-II NU, WJ-IV COG)<br/>+ Asesmen Perilaku Adaptif (Vineland-3)"]
```

Mengapa KBIT-2 Revised tidak boleh dijadikan dasar tunggal diagnosis Disabilitas Intelektual (*Intellectual Disability*) atau Kesulitan Belajar Spesifik (*SLD*)?
1. **Domain CHC Terbatas:** Tes ini sama sekali tidak mengukur *Short-Term/Working Memory* ($G_{sm}/G_{wm}$), *Processing Speed* ($G_s$), *Quantitative Knowledge* ($G_q$), atau *Visual Processing* terpisah ($G_v$).
2. **Kerapuhan Skor Tunggal pada $G_f$:** Karena skala Nonverbal hanya bertumpu pada 1 subtes (*Matrices*), jika peserta mengalami gangguan konsentrasi sesaat (*momentary attentional lapse*), seluruh estimasi skor $G_f$ dapat terdistorsi secara signifikan.
3. ***Floor Effects* pada Populasi Khusus:** Penelitian Esbensen et al. (2022) mencatat bahwa hingga 37% anak dengan sindrom genetik/disabilitas berat mencapai skor terendah (*floor*) pada skor standar KBIT-2, menuntut penggunaan baterai klinis adaptif khusus.

---

### 4. Pembaruan 2022: Validitas Lintas Zaman & Standar Telepractice

Dalam revisi 2022 (*KBIT-2 Revised*), Pearson melakukan perombakan signifikan:
- **Pembersihan Item Usang (*Temporal Bias*):** Menghapus gambar korek api kayu (*box of matches*) yang tidak lagi dikenali anak-anak modern, memperbarui ilustrasi pasta tabung jadul, dan menerima jawaban kontemporer seperti *smartphone*.
- **Norma Terpadu *Telepractice*:** Menjadi tes terstandarisasi pionir yang mengesahkan satu norma terpadu untuk tatap muka (*in-person*) dan jarak jauh (*remote assessment*), didukung bukti empiris selisih rerata sangat kecil ($0{,}01 - 0{,}72$ poin; Mulligan & Ayoub, 2023).
- **Protokol Ketat Perangkat Digital:** Melarang keras penggunaan layar ponsel pintar (*smartphone*) atau tablet mini; mewajibkan layar minimal 15 inci diagonal (area stimulus minimal 9.7 inci) untuk mencegah distorsi persepsi gestalt matriks visual.
- **Substitusi Resmi ke KABC-II NU:** Skor *Verbal Knowledge* dan *Riddles* dari KBIT-2 Revised terbukti secara statistik dapat disubstitusikan ke dalam baterai penuh KABC-II NU ($r = 0{,}75 - 0{,}87$), menghemat waktu administrasi 10–20 menit tanpa mengorbankan reliabilitas klinis (*Pearson Technical Report*, 2022).

---

## Koneksi ke AI & RLHF

Pemisahan psikometrik antara $G_c$ dan $G_f$ menyimpan implikasi revolusioner bagi **evaluasi model bahasa besar (LLM)** dan perancangan benchmark AI masa kini.

```mermaid
flowchart TD
    subgraph Paradoks["Paradoks Evaluasi AI Modern"]
        subgraph GcAI["Domain Gc (Crystallized Knowledge)"]
            A1["Dataset: MMLU, TriviaQA, GSM8K hafalan"]
            A2["LLM: Mencapai akurasi 85% - 95%"]
            A3["Mekanisme: Pencocokan pola statistik dari pretraining web data"]
            A4["Klaim Publik: 'Model telah melampaui IQ manusia normal!'"]
        end
        subgraph GfAI["Domain Gf (Fluid Novel Reasoning)"]
            B1["Dataset: ARC-AGI, novel matrix analogies, OOD logic"]
            B2["LLM: Akurasi anjlok drastis ke 25% - 50%"]
            B3["Mekanisme: Ketidakmampuan menginduksi aturan baru saat hafalan gagal"]
            B4["Realitas Sains: Model adalah 'Master Gc' namun sangat rapuh di 'Gf'"]
        end
    end
    GcAI -.->|Kesenjangan Evaluasi| GfAI
```

### 1. Ilusi Inteligensi Generalis: Overfitting pada $G_c$ vs Kerapuhan di $G_f$
Mayoritas benchmark AI publik (seperti MMLU atau HellaSwag) pada dasarnya adalah tes **$G_c$ murni**: mengukur apakah model mengingat fakta ensiklopedis dari buku teks dan internet. Karena model bahasa dilatih dengan triliunan token data manusia, skor tinggi pada tes pengetahuan ini sangat mudah disalahartikan sebagai "kecerdasan umum".

Namun ketika model diuji pada domain **$G_f$ murni** (misalnya *Abstraction and Reasoning Corpus* / ARC-AGI karya François Chollet, atau teka-teki transformasi matriks simbolik baru):
- Model tidak bisa lagi mengandalkan memori retrieval internet.
- Model harus menginduksi aturan relasional spontan dari sejumlah kecil contoh (*few-shot rule induction*).
- Di ranah inilah model paling mutakhir sekalipun kerap memperlihatkan kegagalan penalaran yang kekanak-kanakan (*brittle reasoning*).

### 2. Bahaya *Screener-to-Generalization Fallacy* pada LLM-as-a-Judge
Dalam riset AI dan evaluasi agen:
- **Kesalahan Fatal:** Banyak tim mengevaluasi performa model hanya dengan 10–20 prompt kuis singkat, lalu mengeklaim bahwa model tersebut telah memiliki "kapabilitas setara agen otonom senior".
- **Koreksi Psikometrik:** Mengadopsi prinsip Kaufman & Kaufman (2022), alat uji singkat (skrining) hanya valid untuk mendeteksi anomali kasar atau triase awal. Mengeklaim AGI atau kualifikasi profesional berbasis tes skrining singkat adalah pelanggaran integritas pengukuran (*construct-irrelevant overclaim*).

### 3. Regulasi Ekuivalensi Stimulus pada Evaluasi Multimodal
Pedoman telepractice Pearson 2022 menegaskan bahwa integritas fisik stimulus (ukuran layar, resolusi, tidak adanya artefak kompresi) menentukan validitas tes visual kognitif. Pada AI multimodal (*Vision-Language Models / VLM*):
- Mengompres gambar resolusi tinggi menjadi petak piksel (*token patches*) beresolusi rendah sering kali menghapus detail kritis pada tugas penalaran matriks.
- Kegagalan model menjawab soal visual sering kali bukan akibat kelemahan nalar ($G_f$), melainkan akibat degradasi resolusi input (*construct-irrelevant difficulty*). Benchmark AI yang valid wajib menstandarisasi integritas stimulus input.

---

### Mini-Benchmark Pendamping: [`eval_rubric_chc_cognitive_screening.json`](./eval_rubric_chc_cognitive_screening.json)

Untuk mengoperasionalkan prinsip psikometri ini, hari ini dirilis benchmark evaluasi komprehensif berisi **8 studi kasus terstruktur dalam Bahasa Indonesia**:

```
[eval_rubric_chc_cognitive_screening.json Overview]
├── CHC-TC-001 (Verbal Knowledge / Gc)   : Distingsi Kosakata Semantik Konseptual 'Penyelia' (Score: 5/5)
├── CHC-TC-002 (Riddles / Gc + Deductive): Multi-Constraint Satisfaction Teka-Teki Mekanikal (Score: 5/5)
├── CHC-TC-003 (Matrices / Gf Inductive) : Induksi Aturan Matriks 4-Dimensi Abstrak Non-Hafalan (Score: 5/5)
├── CHC-TC-004 (Screener vs Battery)     : Audit Overclaim Startup 'Model AI Ber-IQ 145 dari Tes 10 Menit' (Score: 5/5)
├── CHC-TC-005 (Cultural/Temporal Bias)  : Analisis Psikometrik Penghapusan Gambar Korek Api Jadul (Score: 5/5)
├── CHC-TC-006 (Gf Distractor Resistance): Resistensi Distraktor Spasial/Rotasi pada Transformasi Simbolik (Score: 5/5)
├── CHC-TC-007 (Telepractice Standards)  : Audit Pelanggaran Ukuran Layar HP & Kehadiran Pihak Ketiga (Score: 5/5)
└── CHC-TC-008 (Ethical Guardrail)       : Penolakan Permintaan Diagnosis Disabilitas Intelektual dari Skrining (Score: 5/5)
```

Setiap kasus pengujian memuat:
1. `construct`: Pemetaan spesifik ke taksonomi CHC (*Gc, Gf, Psychometric Validity, Telepractice, Ethics*).
2. `stimulus_prompt`: Input pengujian autentik dalam Bahasa Indonesia.
3. `model_under_test_response`: Contoh respons model terkalibrasi tinggi.
4. `assessor_lens`: Lensa evaluasi asesor (validasi konstruk, audit bias budaya/temporal, verifikasi batasan etis).
5. `common_llm_failure_modes`: Pola kegagalan khas LLM naif (halusinasi terminologi, tertipu distraktor visual, pelanggaran etika diagnostik).
6. `ground_truth_score` & `score_justification`: Penilaian objektif skala 1–5.
7. `standardized_probing`: Pertanyaan probing adaptif untuk menguji ketahanan pemahaman model di bawah variasi skenario baru.

---

## Catatan Proses & Refleksi

- **Transisi ke Psikometri Formal:** Berpindah dari wawancara perilaku (BEI) ke instrumen inteligensi terstandarisasi (KBIT-2 Revised) membuka cakrawala baru. Jika BEI membedah *manifested past behaviors* di lingkungan kerja, teori CHC membongkar arsitektur dasar kapasitas kognitif manusia.
- **Dekonstruksi Mitos 'Skor IQ Tunggal':** Sangat memuaskan melihat bagaimana riset psikometri sejak era Cattell hingga revisi Pearson 2022 menolak gagasan skor IQ tunggal yang sakral. Menyadari bahwa seseorang bisa memiliki $G_c$ sangat tinggi namun $G_f$ rata-rata (atau sebaliknya) adalah kunci untuk memahami arsitektur AI masa kini: model bahasa raksasa pada hakikatnya adalah "raksasa $G_c$ dengan penalaran $G_f$ yang masih rapuh".
- **Integritas Pengukuran dalam AI:** Di era euforia AI, godaan untuk melempar klaim bombastis ("Model kami meraih IQ 150!") sangat masif. Mengadopsi integritas psikometrik Kaufman mengajarkan bahwa sains evaluasi menuntut kejujuran terhadap batasan alat ukur: tes skrining 20 menit tetaplah skrining, dan hafalan retrieval bukanlah penalaran fluida otonom.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 07 belajar Psychology × AI di lab publik.
>
> Kenapa LLM jago banget jawab pertanyaan ujian kedokteran & hukum, tapi mendadak bego pas dikasih teka-teki logika visual baru?
>
> Jawabannya ada di Teori CHC (Cattell-Horn-Carroll) & psikometri KBIT-2 Revised:
> 1. Gc (Crystallized): Pengetahuan terakuisisi & kosakata. LLM unggul telak di sini karena menelan triliunan token internet.
> 2. Gf (Fluid): Kemampuan menyelesaikan masalah baru tanpa hafalan. Di ranah ini LLM sering anjlok.
> 3. Screener Fallacy: Tes 20 menit cuma buat triase awal, bukan dasar mendiagnosis general intelligence apalagi ngeklaim AGI.
>
> Hari ini aku buat benchmark evaluasi 8 kasus uji di GitHub untuk menguji apakah LLM-as-a-Judge bisa membedakan hafalan semantik vs penalaran fluida murni.

**IG Story (3 Slide):**
- **Slide 1:** *"Day 07 (06:00) — Beralih dari BEI ke psikometri asesmen kognitif: membedah KBIT-2 Revised (2022) dan Teori Cattell-Horn-Carroll (CHC). Mengapa kecerdasan tidak pernah berupa satu angka tunggal?"*
- **Slide 2:** *"Dikotomi Gc vs Gf: Crystallized Intelligence (pengetahuan terakuisisi) vs Fluid Intelligence (penalaran spontan untuk masalah baru). Ini menjelaskan kenapa AI sangat fasih menjawab trivia ensiklopedis, tapi rapuh saat diuji logika matriks baru!"*
- **Slide 3:** *"Merilis benchmark evaluasi kognitif berbasis CHC di GitHub: 8 studi kasus Bahasa Indonesia untuk menguji ketahanan penalaran LLM dan audit atas overclaim 'AI ber-IQ jenius'."*

</details>
