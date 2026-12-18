# Day 09 (06:00) — Validitas Inkremental & Arsitektur Bifaktor RIAS-2: Pembuktian Dominasi Faktor g (Nelson & Canivez), Jebakan Kontaminasi Gc pada Penalaran Nonverbal, dan Kalibrasi Multi-Task Benchmark AI

> **Mata Kuliah / Domain:** RIAS-2 NU (Psikometri & Asesmen Kognitif) · **Artefak Pendamping:** [`eval_rubric_bifactor_incremental_validity.json`](./eval_rubric_bifactor_incremental_validity.json)

---

## Inti Konsep

Pada Day 08, laboratorium kita membedah filosofi desain elegan dari ***Reynolds Intellectual Assessment Scales, Second Edition – Normative Update* (RIAS-2 NU)** yang berhasil memisahkan hambatan motorik dan memori kerja dari estimasi faktor kecerdasan umum (*Composite Intelligence Index* / CIX). Namun, dalam literatur psikometri independen, terbitnya sebuah instrumen baru selalu memicu pertanyaan epistemologis paling kritis: **Apakah pembagian sub-indeks (seperti Verbal Intelligence Index / VIX dan Nonverbal Intelligence Index / NIX) benar-benar mengukur dimensi kognitif independen yang bermakna klinis, ataukah seluruh daya prediksinya semata-mata digerakkan oleh satu faktor kecerdasan umum ($g$)?**

Pertanyaan ini dijawab secara mendalam melalui rangkaian studi psikometri independen berskala besar oleh **Jason M. Nelson & Gary L. Canivez (2012)** (*Journal of Psychoeducational Assessment*, $N = 521$), **Stefan C. Dombrowski, Marley W. Watkins, & Kaitlyn Brogan (2009)** (*Journal of Psychoeducational Assessment*, $N = 2.438$), serta pedoman asesmen diagnostik dari **SpLD Assessment Standards Committee (SASC, 2023)**.

```mermaid
flowchart TD
    subgraph ModelResmi["Model Resmi Manual RIAS (Reynolds & Kamphaus)"]
        F1["Faktor 1: Verbal (VIX)"] --> GWH1["Guess What (GWH)"]
        F1 --> VRZ1["Verbal Reasoning (VRZ)"]
        F2["Faktor 2: Nonverbal (NIX)"] --> OIO1["Odd-Item Out (OIO)"]
        F2 --> WHM1["What's Missing (WHM)"]
        F1 <-.->|"Korelasi diasumsikan 0 pada EFA Varimax<br/>⚠️ Mengabaikan Positive Manifold"| F2
    end

    subgraph BifaktorSL["Arsitektur Bifaktor Sejati (Schmid & Leiman, 1957; Nelson & Canivez, 2012)"]
        G_FACTOR["🎯 FAKTOR UMUM (g / CIX)<br/>Menyerap 75% - 85% Varians Bersama"]
        
        G_FACTOR ==> GWH2["Guess What (GWH)"]
        G_FACTOR ==> VRZ2["Verbal Reasoning (VRZ)"]
        G_FACTOR ==> OIO2["Odd-Item Out (OIO)"]
        G_FACTOR ==> WHM2["What's Missing (WHM)"]
        
        V_SPEC["Faktor Spesifik Verbal (s_v)<br/>Residual Varians: ~8-12%"] --> GWH2
        V_SPEC --> VRZ2
        
        NV_SPEC["Faktor Spesifik Nonverbal (s_nv)<br/>Residual Varians: ~3-7% ⚠️"] -.-> OIO2
        NV_SPEC -.-> WHM2
    end
```

---

### 1. Dekomposisi Varians Bifaktor: Prosedur Schmid & Leiman (1957)

Dalam manual standardisasi asli RIAS (Reynolds & Kamphaus, 2003, 2015), struktur internal instrumen dijustifikasi menggunakan analisis faktor eksploratori tingkat pertama (*first-order EFA*) dengan rotasi ortogonal (*Varimax*). Pendekatan ini dikritik keras oleh Dombrowski & Mrazik (2008) serta Dombrowski et al. (2009) karena melanggar hukum fundamental psikometri kognitif: **The Positive Manifold** (temuan Charles Spearman bahwa seluruh tes kecerdasan berkorelasi positif satu sama lain). Memaksa rotasi ortogonal pada tingkat pertama menciptakan ilusi bahwa dimensi verbal dan nonverbal berdiri sendiri, padahal korelasi inter-faktornya sangat tinggi ($r > 0{,}70$).

Untuk membongkar struktur laten sejati, Nelson & Canivez (2012) dan Dombrowski et al. (2009) menerapkan **transformasi Schmid & Leiman (1957)**:
1. Melakukan faktorisasi tingkat pertama dengan rotasi oblik (*Promax* / *Oblimin*), membiarkan faktor-faktor berkorelasi secara wajar.
2. Mengekstraksi faktor tingkat kedua (faktor $g$) dari matriks korelasi antar-faktor primer.
3. Mentransformasikan kembali pembebanan faktor (*factor loadings*) sehingga varians setiap subtes didekomposisi secara ortogonal menjadi dua bagian murni:
   $$\text{Varians Subtes} = h^2 (\text{Varians Komun}) + u^2 (\text{Varians Unik/Galat})$$
   $$h^2 = \lambda_g^2 + \lambda_{\text{spesifik}}^2$$
   di mana $\lambda_g$ adalah kontribusi langsung faktor kecerdasan umum, dan $\lambda_{\text{spesifik}}$ adalah kontribusi independen faktor kelompok (verbal atau nonverbal) setelah varians $g$ dikeluarkan secara tuntas.

**Temuan Kunci Dekomposisi Schmid-Leiman pada RIAS:**
- **Faktor $g$ menyerap 75% hingga 85% varians bersama** dari 4 subtes inti RIAS.
- **Faktor spesifik Verbal ($s_v$)** hanya menyumbang sekitar 8% hingga 12% varians residual.
- **Faktor spesifik Nonverbal ($s_{nv}$)** berada pada titik yang sangat rapuh, hanya menyumbang 3% hingga 7% varians residual.
- Artinya, hampir seluruh performa subtes nonverbal sebenarnya mencerminkan kapasitas intelektual umum ($g$), bukan kemampuan penalaran nonverbal otonom.

---

### 2. Jebakan Kontaminasi $G_c$ pada Tes Nonverbal (*Odd-Item Out*)

Salah satu temuan paling mengejutkan dari Nelson & Canivez (2012) adalah kegagalan subtes **Odd-Item Out (OIO)** dalam menunjukkan validitas konvergen dengan ukuran inteligensi cair (*Fluid Intelligence / Gf*):
- OIO dirancang sebagai tes nonverbal murni: peserta melihat 5–7 gambar dan menunjuk satu gambar yang tidak termasuk dalam kelompok.
- Namun, dalam analisis korelasi konvergen dan *Joint Confirmatory Factor Analysis* (CFA) bersama baterai *Woodcock-Johnson III Tests of Cognitive Abilities* (WJ-III COG) dan *Peabody Picture Vocabulary Test-4* (PPVT-4):
  - Subtes OIO berkorelasi **sama kuat atau bahkan lebih kuat dengan tes kosakata dan pengetahuan kristalisasi ($G_c$)** daripada dengan tes penalaran induktif fluida ($G_f$ seperti WJ-III *Analysis-Synthesis* dan *Concept Formation*).

```
Mengapa Tes Visual Bergambar Mengukur Pengetahuan Verbal (Gc)?
1. Tuntutan Mediasi Semantik Internal (Covert Naming):
   Untuk menentukan gambar mana yang "aneh" (misal: sendok, garpu, sumpit, piring, pisau lipat), 
   otak peserta tes secara spontan melakukan pelabelan leksikal bahasa ('alat makan' vs 'alat serbaguna/senjata').
2. Ketergantungan pada Skema Konseptual Budaya:
   Peserta yang memiliki kosakata semantik terbatas atau latar belakang budaya berbeda akan gagal 
   bukan karena penalaran relasionalnya lemah, melainkan karena ketiadaan taksonomi leksikal di memori jangka panjang.
3. Kesimpulan Psikometrik:
   Odd-Item Out adalah "tugas pemecahan masalah nonverbal yang dimediasi secara berat oleh bahasa".
```

---

### 3. Pengujian Validitas Inkremental: Hierarchical Multiple Regression

Untuk menguji apakah sub-indeks VIX dan NIX memiliki kegunaan praktis dalam memprediksi performa nyata di luar CIX, Nelson & Canivez (2012) menjalankan **analisis regresi linier berganda hierarkis** terhadap 11 subtes prestasi akademik *Woodcock-Johnson III Tests of Achievement* (membaca kata, kelancaran membaca, matematika, ejaan, pemecahan masalah terapan, dan pemahaman mendengarkan):

| Langkah Regresi | Prediktor yang Dimasukkan | Porsi Varians Prestasi Akademik yang Dijelaskan ($R^2$ / $\Delta R^2$) | Signifikansi & Makna Klinis |
| :--- | :--- | :--- | :--- |
| **Langkah 1** | **Composite Intelligence Index (CIX / $g$)** | **$R^2 = 11{,}2\% \text{ s.d. } 42{,}3\%$** (Terkoreksi variabilitas: **$35\% \text{ s.d. } 60\%+$**) | **$p < 0{,}001$ (Sangat Signifikan)**. CIX adalah penggerak utama seluruh prestasi membaca, kalkulasi, dan nalar akademik. |
| **Langkah 2** | **Verbal Intelligence Index (VIX)** & **Nonverbal Intelligence Index (NIX)** | **$\Delta R^2 = 0{,}9\% \text{ s.d. } 7{,}6\%$** (Rata-rata di sebagian besar subtes prestasi: **$< 2\%$**) | **Trivial secara statistik dan klinis**. Setelah CIX diketahui, penambahan VIX dan NIX hampir tidak menambah akurasi prediksi. |

> [!IMPORTANT]
> **Hukum Parsimoni Klinis:** Karena penambahan skor VIX dan NIX hanya memberikan kontribusi inkremental sebesar $\approx 1\text{–}2\%$, praktisi dan asesor **dilarang keras membuat kesimpulan diagnostik atau program intervensi yang terisolasi** semata-mata berdasarkan selisih skor VIX dan NIX. Skor CIX harus menjadi jangkar utama interpretasi.

---

### 4. Ilusi Diagnostik *Subtest Scatter* & Pedoman SASC (2023)

Sering kali klinisi yang kurang cermat tergoda melakukan *profile analysis* (menganalisis naik-turunnya grafik skor subtes) dan menyimpulkan: *"Siswa ini memiliki gaya belajar visual murni karena skor subtes nonverbalnya lebih tinggi daripada verbal!"*

Literatursains menolak keras praktik ini:
1. **Reliabilitas Skor Selisih yang Rendah ($r_{\text{diff}}$):**
   Farmer & Kim (2020) membuktikan bahwa reliabilitas selisih skor antar-subtes pada instrumen kognitif singkat sering kali berada di bawah $0{,}70$. Sebagian besar "puncak" (*peaks*) dan "lembah" (*valleys*) pada grafik subtes hanyalah galat pengukuran acak (*sampling error*).
2. **Mitos Gaya Belajar (*The Learning Styles Neuromyth*):**
   Tidak ada bukti empiris bahwa memisahkan instruksi ke dalam modalitas visual murni atau auditori murni meningkatkan hasil belajar. Otak manusia bekerja optimal melalui *dual coding* (mengintegrasikan stimulus verbal dan representasi visual).
3. **Pedoman SASC (Desember 2023):**
   *SpLD Assessment Standards Committee* (UK) mengeluarkan panduan resmi mengenai RIAS-2:
   - RIAS-2 sangat efektif untuk mengukur kapasitas intelektual umum dalam 20–25 menit.
   - Namun, RIAS-2 **TIDAK BOLEH digunakan secara berdiri sendiri untuk mendiagnosis gangguan belajar spesifik (SpLD) seperti disleksia atau diskalkulia**.
   - Subtes verbal RIAS-2 mengukur nalar dan kosakata, **bukan kesadaran fonologis (*phonological awareness*)**. Diagnosis disleksia mewajibkan baterai diagnostik fonologis spesifik (misal CTOPP) dan tes membaca terstandarisasi.

---

### 5. Ekstraksi Faktor yang Ketat: HPA & MAP vs. Aturan Kaiser

Mengapa manual tes psikologi dan suite benchmark sering kali mengeklaim memiliki banyak faktor dimensi? Salah satu penyebab utamanya adalah penggunaan **Aturan Kaiser (Eigenvalue > 1)**:
- Aturan Kaiser mempertahankan faktor apa pun yang memiliki eigenvalue $> 1{,}0$. Namun, pada data empiris riil yang mengandung noise, faktor kedua atau ketiga sering memiliki eigenvalue $1{,}05$ semata-mata karena fluktuasi acak.
- **Horn's Parallel Analysis (HPA; Horn, 1965):** Membandingkan eigenvalue data riil dengan persentil ke-95 dari eigenvalue matriks data acak sintetis (simulasi Monte Carlo). Faktor hanya dipertahankan jika varians empirisnya melampaui data acak.
- **Velicer's Minimum Average Partial (MAP; Velicer, 1976):** Menghitung rata-rata kuadrat korelasi parsial setelah varians faktor dikeluarkan secara bertahap. Titik minimum menentukan jumlah komponen laten sejati.

Ketika Nelson & Canivez (2012) menerapkan HPA dan MAP pada 4 subtes inti RIAS, **kedua metode tersebut secara tegas hanya merekomendasikan ekstraksi 1 FAKTOR TUNGGAL**. Dimensi "nonverbal terpisah" pada analisis manual tes terbukti merupakan artefak metodologis dari aturan Kaiser yang terlalu longgar.

---

## Koneksi ke AI & RLHF

Pelajaran dari dekonstruksi psikometrik RIAS-2 oleh Nelson, Canivez, dan Dombrowski memberikan fondasi ilmiah yang sangat krusial bagi arsitektur evaluasi model bahasa besar (LLM), *LLM-as-a-Judge*, dan sistem agen otonom:

```mermaid
flowchart LR
    subgraph Psychometrics["Psikometri Manusia (RIAS-2 NU)"]
        P1["Positive Manifold Spearman"]
        P2["Bifactor Schmid-Leiman"]
        P3["Kontaminasi Gc pada Odd-Item Out"]
        P4["Validitas Inkremental Delta R^2 < 2%"]
        P5["Reliable Change Index (Jacobson-Truax)"]
    end

    subgraph AIEvals["Evaluasi AI & Alignment (LLM Benchmarking)"]
        A1["Korelasi Silang Tinggi Antar-Benchmark AI"]
        A2["Dekomposisi g_LLM vs Dimensi Khusus"]
        A3["Kebocoran Pretraining pada Puzel Penalaran (ARC/GSM)"]
        A4["Audit Metrik Palsu pada Scorecard Evaluasi"]
        A5["Verifikasi Signifikansi Checkpoint Pasca-RLHF"]
    end

    P1 ==> A1
    P2 ==> A2
    P3 ==> A3
    P4 ==> A4
    P5 ==> A5
```

### 1. *The Bifactor Illusion* pada Leaderboard AI

Di komunitas AI, para peneliti sering melihat scorecard model di berbagai benchmark: MMLU-Humanities, MMLU-STEM, GSM8K, HumanEval, dan ARC. Ketika sebuah model fine-tuning atau checkpoint pasca-RLHF memperoleh skor 3 poin lebih tinggi pada coding tetapi turun 2 poin pada etika, pengembang sering membuat narasi spektakuler: *"Teknik alignment kami berhasil mempertajam logika simbolik namun mengorbankan kecerdasan sosial!"*

Analisis bifaktor membongkar bahwa klaim ini umumnya adalah **ilusi diagnostik**:
- Performa model bahasa besar di puluhan benchmark didominasi oleh satu faktor kecerdasan umum buatan ($g_{\text{LLM}}$), yang digerakkan oleh kapasitas parameter, skala komputasi pretraining, dan kepadatan representasi semantik dasar.
- Fluktuasi kecil pada sub-benchmark tertentu sering kali hanyalah variasi format prompt, *sampling variance* (ketika $\text{temperature} > 0$), atau pergeseran distribusi token, bukan bukti adanya "modul penalaran independen".

### 2. Kebocoran Korpus Pretraining ($G_c$ Leakage) pada Tolok Ukur Penalaran ($G_f$)

Sama seperti subtes *Odd-Item Out* yang dikira mengukur penalaran fluida nonverbal padahal dimediasi oleh kosakata semantik ($G_c$), banyak benchmark penalaran AI (seperti ARC, GSM8K, atau puzel kode) yang dikira mengukur kemampuan inferensi baru (*novel induction*) ternyata **terdistorsi oleh *pattern retrieval* dari data pretraining**:
- Model menyelesaikan soal logika bukan karena melakukan deduksi langkah-demi-langkah dari prinsip pertama (*first principles*), melainkan karena pernah melihat template semantik serupa di GitHub, StackOverflow, atau Wikipedia Indonesia.
- **Protokol Audit Kontrafaktual & Kata Semu:** Untuk mengukur $G_f$ AI secara murni, evaluator wajib menggunakan teknik perturbasi psikometrik: mengganti entitas dunia nyata dengan kata semu (*pseudowords*, misal *"Semua glorpik adalah zentol..."*) atau membalik premis menjadi kontrafaktual (*"Semua presiden adalah lumba-lumba..."*). Model yang mengandalkan hafalan semantik ($G_c$) akan gagal total karena mengalami *belief bias*.

### 3. Uji Validitas Inkremental Sebelum Menambah Metrik Scorecard Baru

Banyak organisasi AI menambahkan puluhan metrik baru ke dasbor mereka: *"Agentic Score"*, *"Empathy Index"*, *"Multi-hop Reasoning Quotient"*.
Sebelum metrik tersebut disahkan, tim evaluasi wajib menerapkan **regresi hierarkis inkremental**:
1. Masukkan skor model dasar ($g_{\text{LLM}}$, misal MMLU / LMSYS Elo) pada Langkah 1 untuk memprediksi keberhasilan model pada tugas dunia nyata (penyelesaian tiket masalah, akurasi asisten medis, dll.).
2. Masukkan metrik baru pada Langkah 2.
3. Jika $\Delta R^2 < 0{,}02$ (peningkatan prediksi kurang dari 2%), metrik tersebut tidak memiliki validitas inkremental. Menampilkannya di dasbor hanyalah pemborosan komputasi evaluasi.

### 4. *Reliable Change Index* (RCI Jacobson-Truax) untuk Evaluasi Post-Training

Bagaimana membuktikan bahwa teknik alignment RLHF baru benar-benar meningkatkan penalaran model, dan bukan sekadar *lucky seed*?
Gunakan formula **Reliable Change Index (RCI)**:
$$\text{RCI} = \frac{X_{\text{post}} - X_{\text{pre}}}{S_{\text{diff}}}$$
$$S_{\text{diff}} = \sqrt{2 \cdot \text{SEM}^2} = \sqrt{2 \cdot \left(\text{SD} \cdot \sqrt{1 - r_{xx}}\right)^2}$$
Sebuah perolehan performa checkpoint pasca-RLHF hanya boleh diklaim valid secara ilmiah jika $|\text{RCI}| > 1{,}96$ ($p < 0{,}05$) setelah dikoreksi dengan margin variansi decoding.

---

## Catatan Proses & Refleksi

Mempelajari karya Nelson & Canivez (2012) dan Dombrowski et al. (2009) memberikan pengalaman yang sangat mencerahkan sekaligus menenangkan bagi seorang peneliti yang bergerak di antara psikometri dan evaluasi AI. 

Dalam psikologi manusia, ada kecenderungan kuat di kalangan praktisi untuk ingin "melihat keunikan individual" secara berlebihan—mencari-cari makna di setiap selisih skor subtes, menciptakan label "tipe pembelajar visual vs auditori", atau mendiagnosis disfungsi spesifik dari instrumen skrining 20 menit. Nelson & Canivez hadir sebagai pengingat ilmiah yang sangat berani: **data empiris tidak berbohong.** Jika 80% varians digerakkan oleh faktor umum $g$, dan validitas inkremental sub-indeks kurang dari 2%, maka over-interpretasi klinis adalah sebuah bentuk kesombongan metodologis (*methodological hubris*).

Dalam dunia rekayasa kecerdasan buatan kontemporer, kita melihat histeria yang persis sama terulang kembali. Setiap minggu muncul leaderboard baru dengan klaim bahwa sebuah model "ahli dalam penalaran kritis tetapi buruk dalam penalaran spasial", padahal perbedaan skornya hanya 1–2 poin persentase dan diuji pada dataset yang bocor. Membawa ketelitian analisis bifaktor Schmid-Leiman dan uji validitas inkremental ke dalam ekosistem benchmark LLM bukan sekadar latihan akademis—ini adalah benteng pertahanan utama kita melawan halusinasi benchmarking dan sains semu dalam evaluasi AI.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Postingan X (Twitter)
> 🚨 Kenapa klaim "Model AI ini jago logika tapi bego bahasa" sering kali cuma ilusi statistik?
> 
> Hari ini di @psych-learning-lab Day 09, gue bedah paper psikometri legendaris Nelson & Canivez (2012) ttg dekomposisi bifaktor RIAS-2:
> 
> 1. Prosedur Schmid-Leiman membuktikan faktor kecerdasan umum (g) menyerap 75-85% varians bersama. Sub-indeks spesifik cuma nyumbang sisa < 10%!
> 2. Tes visual bergambar kayak Odd-Item Out ternyata terkontaminasi berat oleh kosakata verbal (Gc). Otak kita diam-diam ngelakuin covert naming!
> 3. Uji validitas inkremental: nambahin skor sub-indeks cuma naikin akurasi prediksi prestasi akademik sebesar < 2% (Delta R² trivial).
> 
> Di dunia AI, leaderboard sering ngeklaim spesialisasi modul model padahal 90% varians didorong oleh satu hal: g-factor LLM (parameter scale + pretraining compute). 
> 
> Jangan over-interpret subtest scatter tanpa uji RCI & Schmid-Leiman!
> 
> 📂 Artefak mini-benchmark 8 kasus evaluasi AI: github.com/RafaGhassan/psych-learning-lab/tree/main/days/day-09-am-validitas-inkremental-bifaktor-rias2
> 
> #Psychometrics #AIEvals #MachineLearning #RLHF #BuildInPublic

---

### Draf Story Instagram (3 Slide)

**Slide 1: Hook / Dilema Ilusi Skor**
- *Visual:* Grafis skor profil tes IQ / AI Leaderboard yang naik turun tajam (garis zigzag merah dan hijau).
- *Teks Utama:* "Skor nonverbal tinggi, skor verbal rendah = 'Pasti tipe pembelajar visual'? Eits, jangan tertipu ilusi grafik!"
- *Sub-teks:* "Psikometri modern membuktikan bahwa selisih skor subtes sering kali cuma noise pengukuran."

**Slide 2: Bedah Sains (Schmid-Leiman & Nelson-Canivez)**
- *Visual:* Diagram bifaktor interaktif: satu lingkaran raksasa (Faktor g) menyerap 80% lingkaran kecil, dengan kontaminasi kosakata pada tes gambar.
- *Teks Utama:* "Faktor g Menyerap 80%+ Varians!"
- *Poin Penting:* 
  - Tes gambar (Odd-Item Out) ternyata dimediasi oleh bahasa di otak.
  - Validitas inkremental sub-indeks cuma $< 2\%$ di luar faktor umum.
  - Aturan Kaiser (eigenvalue > 1) terbukti bikin over-factoring palsu.

**Slide 3: Implikasi Nyata untuk Dunia AI & Call to Action**
- *Visual:* Cuplikan kode JSON evaluasi dan perbandingan model AI pasca-RLHF.
- *Teks Utama:* "Stop Pseudosains Leaderboard AI!"
- *Sub-teks:* "Sebelum ngeklaim model lo 'spesialis penalaran baru', uji dulu dengan Reliable Change Index & kontrol kontaminasi pretraining."
- *Sticker Link:* `github.com/RafaGhassan/psych-learning-lab`
</details>
