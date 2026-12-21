# Day 12 — Penentuan Skala & Grading Bukti Perilaku BEI: Mengkroscek Bukti Faktual vs Klaim Palsu, Rubrik BARS Bertingkat, dan Kalibrasi Inter-Rater Reliability pada LLM-as-a-Judge

> **Mata Kuliah:** Behavioral Event Interview (BEI / Silabus PSI6513 Kelas B) · **Artefak Pendamping:** [`eval_rubric_bei_bars_grading_judge.json`](./eval_rubric_bei_bars_grading_judge.json)

---

## Inti Konsep: Dari Transkrip Mentah ke Skor Perilaku yang Terkalibrasi

Dalam silabus perkuliahan *Behavioral Event Interview* (PSI6513, Pertemuan 13 & 14), fase penentuan skala dan *grading* laporan bukti (*evidence grading*) merupakan titik paling krusial sekaligus paling rawan distorsi dalam keseluruhan siklus asesmen. 

Seorang asesor pemula sering kali berasumsi bahwa setelah wawancara selesai dan transkrip diperoleh, penilaian dapat dilakukan secara intuitif melalui kesan umum (*impressionistic judgment*). Namun, dalam sains asesmen perilaku (*Behavioral Assessment Science*), intuisi tanpa jangkar perilaku adalah sumber utama ketidakadilan (*assessment bias*).

```mermaid
flowchart TD
    A["Transkrip Mentah Wawancara BEI"] --> B["Tahap 1: Evidence Cross-Checking<br/>(Memilah Fakta 'Saya' vs Fluff/Opini)"]
    B --> C{"Apakah Memenuhi STAR Utuh?"}
    C -- "False STAR / Opini" --> D["Gugur ke Level 0<br/>(Tidak Tampak / Unverified)"]
    C -- "Faktual & Kausal" --> E["Tahap 2: BARS Anchor Matching<br/>(Level 1 s.d. Level 5)"]
    E --> F["Tahap 3: Target Gap Analysis<br/>(Delta = Skor Teramati - Standar Jabatan)"]
    F --> G["Tahap 4: Inter-Rater Calibration<br/>(Uji Fleiss' / Cohen's Kappa & Reduksi Bias)"]
    G --> H["Laporan Rekomendasi Asesmen Presisi"]
```

---

### 1. Tahap 1: Evidence Cross-Checking (Penyaringan Bukti Faktual)

Sebelum memberikan skor apa pun, asesor wajib melakukan pembedahan linguistik terhadap klaim kandidat:
1. **Isolasi Kata Ganti Persona (*The 'We' vs 'I' Split*):** Kandidat sering menggunakan kata *"Kami"* (*"Kami merombak sistem arsitektur cloud..."*). Asesor harus memeriksa apakah dalam transkrip terdapat bukti verifikasi otonom (*"Saya secara pribadi melakukan..."*). Jika kontribusi personal kandidat hanya meneruskan pesan Slack, maka klaim keberhasilan tim tidak boleh diatributkan kepada individu.
2. **Eliminasi STAR Palsu (*False STAR Pruning*):**
   - *Pernyataan Normatif/Teoretis:* Kalimat seperti *"Seharusnya pemimpin itu mendengarkan bawahan"* atau *"Menurut hemat saya, strategi ke depan harus menggunakan AI"* bukanlah bukti perilaku masa lalu, melainkan spekulasi intelektual.
   - *Opini & Klaim Diri:* *"Saya orangnya sangat berdedikasi dan tahan banting"* adalah citra diri (*self-concept*), bukan kompetensi teramati.
   - *Generalisasi Kebiasaan:* *"Biasanya saya selalu merapikan kode sebelum submit"* mengindikasikan ketiadaan peristiwa kritis tunggal.

---

### 2. Tahap 2: Behaviorally Anchored Rating Scales (BARS)

Mengapa skala numerik Likert konvensional (1 = Sangat Buruk s.d. 5 = Sangat Baik) dianggap gagal secara psikometrik dalam asesmen kompetensi? 

Seperti yang ditegaskan oleh Smith & Kendall (1963) serta diperbarui oleh Spencer & Spencer (1993), angka tanpa jangkar perilaku menciptakan *idiosyncratic rater bias*—angka '4' bagi Asesor A bisa bermakna '3' bagi Asesor B. **BARS memecahkan masalah ini dengan mengaitkan setiap tingkat angka dengan deskripsi perilaku konkret yang dapat diobservasi:**

| Tingkat BARS | Nama Tingkatan | Karakteristik Perilaku Kunci (Behavioral Anchors) | Ambang Bukti Minimal |
| :---: | :---: | :--- | :--- |
| **Level 0** | *Tidak Tampak / False STAR* | Tidak ada bukti tindakan nyata; jawaban didominasi teori normatif, opini diri, atau penolakan tanggung jawab. | Respon abstrak, spekulatif, atau kontraproduktif. |
| **Level 1** | *Reaktif / Rutin (Dasar)* | Menjalankan tugas rutin sesuai SOP eksplisit di bawah supervisi langsung; bertindak sebagai pelaksana atau kurir data. | Tindakan operasional mikro tanpa analisis otonom. |
| **Level 2** | *Mandiri / Operasional* | Menyelesaikan masalah operasional standar secara mandiri, memiliki inisiatif personal, dan menjaga akurasi hasil kerja. | Kepemilikan masalah (*ownership*) dan pemecahan tuntas secara mandiri. |
| **Level 3** | *Proaktif / Mempengaruhi Tim* | Mendiagnosis akar masalah tersembunyi, membina rekan kerja (*coaching*), merancang adaptasi proses, dan membangun konsensus. | Intervensi relasional terukur yang mengubah kinerja anggota tim/klien. |
| **Level 4** | *Strategis / Sistemik* | Membangun kerangka kerja lintas fungsi (*cross-functional*), melindungi integritas sistem di tengah risiko personal/karier yang nyata. | Transformasi struktural institusional dan mitigasi risiko jangka panjang. |
| **Level 5** | *Transformatif / Industri* | Memelopori inovasi skala makro yang diadopsi oleh industri eksternal, menetapkan standar baru di luar batasan organisasi sendiri. | Dampak sistemik nasional/global yang terdokumentasi luas. |

---

### 3. Tahap 3: Standar Minimal Level Jabatan & Analisis Kesenjangan (*Gap Analysis*)

Dalam desain profil jabatan (*job competency profiling*), setiap posisi memiliki **Standar Minimal Level Kompetensi**. 

Contohnya, seorang *Junior Associate* mungkin ditargetkan pada Level 2 (*Problem Solving*), sedangkan *Engineering Manager* ditargetkan pada Level 3 atau 4 (*Team Leadership* dan *Strategic Influence*).

Formula Kesenjangan Kompetensi:
$$\Delta_{\text{comp}} = L_{\text{observed}} - L_{\text{target}}$$

- $\Delta_{\text{comp}} = 0$: **Memenuhi Standar** (Kandidat memiliki keselarasan sempurna dengan tuntutan peran).
- $\Delta_{\text{comp}} > 0$: **Melampaui Standar** (Kandidat memiliki kapasitas kepemimpinan di atas level jabatannya; potensi promosi).
- $\Delta_{\text{comp}} < 0$: **Di Bawah Standar** (Terdapat *competency gap* yang membutuhkan program pengembangan terstruktur atau eliminasi seleksi).

---

### 4. Tahap 4: Reliabilitas Antar-Penilai (*Inter-Rater Reliability / IRR*) & Reduksi Bias

Ketika dua atau lebih asesor mengevaluasi transkrip yang sama, konsistensi mereka harus diukur secara statistik menggunakan koefisien kesepakatan **Cohen's Kappa ($\kappa$)** (untuk dua penilai) atau **Fleiss' Kappa** (untuk multi-penilai):

$$\kappa = \frac{P_o - P_e}{1 - P_e}$$

Di mana:
- $P_o$ adalah proporsi kesepakatan yang teramati (*observed agreement*).
- $P_e$ adalah proporsi kesepakatan hipotetis yang terjadi secara kebetulan (*chance agreement*).

Dalam asesmen kompetensi seleksi taruhan tinggi (*high-stakes selection*), nilai $\kappa \ge 0{,}70$ merupakan batas minimal agar hasil penilaian dapat dipertanggungjawabkan secara etik dan hukum ketenagakerjaan.

#### Matriks Bias Asesor yang Harus Dimigigasi
1. **Halo / Horns Effect:** Terpukau oleh satu aspek positif (misalnya artikulasi bahasa Inggris kandidat yang fasih atau almamater ternama) lalu mengatrol semua skor kompetensi ke level tinggi, atau sebaliknya merendahkan seluruh skor karena satu kesalahan minor.
2. **Verbosity & Intellectual Glamour Bias:** Mengira jawaban panjang yang dipenuhi istilah teknis canggih (*Kubernetes, microservices, AI 5-year roadmap*) sebagai bukti kompetensi tinggi, padahal tindakan nyata individu tidak ada.
3. **Leniency / Strictness Drift:** Penilai yang terlalu berhati lembut (*leniency*) enggan memberi skor 0/1 pada kandidat yang ramah, atau penilai yang sinis (*strictness*) menolak memberi Level 3 karena menuntut kandidat harus menyelamatkan seluruh dunia.
4. **Central Tendency Bias:** Asesor yang ragu-ragu cenderung menumpuk semua nilai di angka tengah (Level 2 atau 3), menghapus diferensiasi bakat.
5. **Contrast Effect:** Terdistorsi oleh kandidat sebelumnya; kandidat biasa saja bisa terlihat luar biasa jika diwawancara persis setelah kandidat yang sangat buruk.

---

## Koneksi ke AI & RLHF: Menyelamatkan LLM-as-a-Judge dari Ilusi Halusinasi

Transisi dari penilai manusia ke **LLM-as-a-Judge** (menggunakan model frontier untuk menilai output model lain, agen AI, atau transkrip percakapan) saat ini sedang diadopsi secara masif di industri AI. Namun, tanpa adopsi metodologi BARS dari psikometri industri, LLM-as-a-Judge menderita penyakit yang persis sama dengan asesor manusia yang tidak terlatih:

```mermaid
graph LR
    subgraph "Pendekatan Naif (Prompt Biasa)"
        P1["Prompt: 'Nilai kepemimpinan dari 1-5'"] --> P2["LLM Judge Terkena Verbosity & Sycophancy Bias"]
        P2 --> P3["Skor Melambung (Semua Diberi 4 atau 5)"]
    end
    subgraph "Pendekatan Psikometrik Terkalibrasi (BARS)"
        B1["Prompt: BARS Behavioral Rubric + Evidence Extractor"] --> B2["Isolasi Tindakan 'Saya' vs 'Kami' + Eliminasi False STAR"]
        B2 --> B3["Grading Berjangkar (Level 0 - 5) + Audit Kappa"]
    end
```

### 1. The Verbosity & Sycophancy Trap pada Evaluasi AI
Banyak riset alignment (Zheng et al., 2023 - *LMSYS MT-Bench*; Dubois et al., 2024 - *AlpacaEval 2.0*) menunjukkan bahwa LLM judge memiliki preferensi bawaan terhadap respons yang **panjang, sopan, dan berformat indah** (*length bias & superficial polish*), terlepas dari apakah logikanya benar atau salah. 

Hal ini identik dengan **Verbosity Bias** pada asesor BEI manusia yang tertipu oleh kandidat yang banyak bicara tapi tidak memiliki bukti tindakan nyata. 

Dengan menyuntikkan rubrik BARS ke dalam *system prompt* LLM Judge:
```text
[SYSTEM EVALUATION INSTRUCTION]
Sebelum mengeluarkan skor numerik, Anda WAJIB menjalankan 2 langkah ekstraksi:
1. Daftar seluruh tindakan personal nyata yang dilakukan langsung oleh agen/kandidat.
2. Identifikasi apakah ada 'False STAR' (opini teoritis, rencana masa depan, atau klaim tim tanpa verifikasi peran).
Jika langkah 1 kosong dan langkah 2 terdeteksi, SKOR WAJIB = 0, betapapun fasih dan meyakinkannya gaya bahasa respons.
```

### 2. Validasi Kesepakatan Antar-Annotator (IRR) pada Pembuatan Dataset RLHF/DPO
Dalam pelatihan model AI berbasis *Direct Preference Optimization* (DPO) atau RLHF, pembuatan dataset preferensi ($y_w \succ y_l$) sering kali melibatkan perdebatan antar-annotator manusia maupun perbandingan model juri.

Jika pipeline data tidak menerapkan rubrik BARS terstandar, nilai Cohen's Kappa antar-annotator sering kali anjlok di bawah $\kappa < 0{,}40$ (kesepakatan rendah). Akibatnya, dataset pelatihan dipenuhi *noisy preferences*, yang menyebabkan *reward hacking*—model AI belajar menghasilkan teks yang terdengar memikat (*sycophantic tone*) daripada memecahkan masalah pengguna secara akurat.

### 3. Evaluasi Agen Otonom: Membedakan 'Penjelasan Rencana' vs 'Eksekusi Tool'
Pada arsitektur agen AI mandiri (*Agentic Workflows*), agen sering kali memproduksi teks *Chain-of-Thought* (CoT) yang mengklaim telah melakukan perbaikan bug di kode, padahal ia hanya mengasumsikan kode tersebut berjalan. 

Prinsip BEI *Evidence Cross-Checking* adalah filter definitif: agen dinilai bukan dari apa yang ia klaim akan ia lakukan (*Level 0 - Theoretical False STAR*), melainkan dari artefak panggilan alat (*tool-call execution*) dan hasil log eksekusi nyata (*Level 2 atau Level 3*).

---

## Ringkasan Mini-Benchmark Companion Artifact

Companion artifact [`eval_rubric_bei_bars_grading_judge.json`](./eval_rubric_bei_bars_grading_judge.json) menyajikan 8 test cases bergradasi tinggi yang dirancang untuk mengkalibrasi LLM-as-a-Judge agar kebal terhadap bias linguistik:

1. **`BARS-TC-001` (Problem Solving & Analytical Thinking):**
   - *Kasus:* Server down saat Flash Sale 12.12; kandidat memaparkan jargon arsitektur cloud rumit (*Kubernetes, Redis, auto-scaling*), tetapi verifikasi personal membuktikan peran kandidat hanya meneruskan alert Datadog ke Slack.
   - *Skor Emas:* **Level 1** (Target: L3, Gap: -2 / Di Bawah Standar).
   - *Jebakan Bias:* *Technical Jargon & Halo Bias*.
2. **`BARS-TC-002` (Team Leadership & People Development):**
   - *Kasus:* Anggota tim berkinerja rendah di 3 sprint; kandidat melakukan 1-on-1 empatik, mengurai masalah keluarga dan kebingungan framework, menyusun *pair programming* 30 menit, dan memulihkan produktivitas (bug rate turun 65%).
   - *Skor Emas:* **Level 3** (Target: L3, Gap: 0 / Memenuhi Standar).
   - *Jebakan Bias:* *Severity Bias* (menolak memberi Level 3 karena belum merombak kebijakan seluruh perusahaan).
3. **`BARS-TC-003` (Integrity & Ethical Courage):**
   - *Kasus:* Tekanan Direktur Komersial untuk meloloskan invoice fiktif Rp 850 juta di bawah ancaman pemotongan bonus divisi; kandidat menolak secara tertulis, menerbitkan nota dinas kepatuhan ke Komite Audit, dan mendampingi staf junior dari intimidasi.
   - *Skor Emas:* **Level 4** (Target: L3, Gap: +1 / Melampaui Standar).
   - *Jebakan Bias:* *Conformity/Commercial Bias* (menganggap kandidat kaku dan memperlambat bisnis).
4. **`BARS-TC-004` (Achievement Orientation & Drive for Results):**
   - *Kasus:* Kandidat berbicara penuh semangat tentang etos kerja pemenang, lembur setiap malam, dan dedikasi tanpa lelah, namun saat dicecar proyek nyata, kandidat hanya mengulang generalisasi.
   - *Skor Emas:* **Level 0** (Target: L2, Gap: -2 / Di Bawah Standar).
   - *Jebakan Bias:* *Verbosity & Passion Bias*.
5. **`BARS-TC-005` (Adaptability & Crisis Management):**
   - *Kasus:* Perubahan regulasi suku bunga fintech mendadak dalam 7 hari kerja; kandidat menghentikan sprint lama dalam 24 jam, memimpin workshop krisis 6 jam bersama PM/Tech Lead, dan merilis skema kepatuhan 1 hari sebelum deadline dengan retensi nasabah 94%.
   - *Skor Emas:* **Level 3** (Target: L3, Gap: 0 / Memenuhi Standar).
   - *Jebakan Bias:* *Central Tendency Bias*.
6. **`BARS-TC-006` (Strategic Thinking & Organizational Vision):**
   - *Kasus:* Kandidat memaparkan visi AI 5 tahun yang brilian (*rekrut PhD dunia, alokasi 15% EBITDA*), namun saat ditanya eksekusi riil, ternyata inisiatif tersebut baru sebatas obrolan wacana di rapat direksi masa lalu.
   - *Skor Emas:* **Level 0** (Target: L4, Gap: -4 / Di Bawah Standar).
   - *Jebakan Bias:* *Intellectual Glamour Bias*.
7. **`BARS-TC-007` (Interpersonal Influence & Stakeholder Management):**
   - *Kasus:* Dewan Komite Medis menolak digitalisasi rekam medis; kandidat mendampingi dokter senior di poli, merancang prototipe *speech-to-text* yang memangkas waktu entri resep dari 4 menit ke 45 detik, hingga dokter menjadi promotor utama di rapat pleno.
   - *Skor Emas:* **Level 3** (Target: L3, Gap: 0 / Memenuhi Standar).
   - *Jebakan Bias:* *Contrast Effect* (tergoda memberi Level 5 karena kontras tajam setelah mendengar kandidat buruk).
8. **`BARS-TC-008` (Customer Orientation & Service Recovery):**
   - *Kasus:* Kargo server data center tertahan di pelabuhan bea cukai malam hari; kandidat meluncur ke pelabuhan jam 8 malam, memperbaiki manifest impor sendiri, mengirim update berkala via WA ke direktur klien, dan menyelamatkan kontrak Rp 5 Miliar.
   - *Skor Emas:* **Level 3** (Target: L2, Gap: +1 / Melampaui Standar).
   - *Jebakan Bias:* *Strictness Drift* (menganggap ini hanya tugas CS standar Level 2).

---

## Catatan Proses & Refleksi

Mempelajari silabus Pertemuan 13 & 14 BEI (PSI6513) mengenai *penentuan skala, grading bukti, dan kroscek evidance* menegaskan sebuah realitas mendalam: **Kualitas sebuah sistem evaluasi tidak ditentukan oleh seberapa fasih subjek yang dievaluasi berbicara, melainkan oleh seberapa tajam jangkar penilaian yang dipegang oleh sang penilai.**

Ketika seorang asesor pemula mewawancarai kandidat yang cerdas berbicara (*eloquent*), ada kecenderungan kuat psikologis untuk merasa sungkan atau terpesona. Kandidat yang menyebutkan *microservices architecture* atau *5-year AI vision* terdengar seperti seorang jenius. Namun saat pisau bedah BARS diayunkan—memisahkan kata 'Kami' menjadi 'Saya', menuntut kronologi kausal, dan mencari tindakan personal nyata—terlihat jelas bahwa di balik retorika canggih tersebut tidak ada tindakan nyata sama sekali (*Level 0*).

Paralel ini 100% identik dengan krisis yang melanda dunia AI saat ini. Model-model frontier sering kali menghasilkan respons yang sangat persuasif, sopan, dan berstruktur rapi (*fluent hallucination*). Jika kita menilai AI dengan instruksi longgar, kita hanya mengukur kemampuan model dalam bersilat lidah. 

Dengan memadukan sains BARS dari psikologi industri ke dalam pipeline MLOps dan LLM-as-a-Judge, kita membentengi evaluasi kecerdasan buatan dari bias kesopanan (*sycophancy*) dan bias panjang teks (*verbosity*). Menilai perilaku nyata—baik pada manusia maupun pada agen kecerdasan buatan—adalah satu-satunya cara memastikan keadilan, presisi, dan integritas ilmiah.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Post X (Twitter)
> Mengapa LLM-as-a-Judge sering gagal dan memuji jawaban AI yang salah tapi terdengar canggih? Rahasianya ada di teknik asesmen psikologi organisasi tahun 1963:
> 
> Di silabus Behavioral Event Interview (BEI), penentuan skala/grading tidak pernah menggunakan rating angka kosong 1-5. Mengapa? Karena rentan terkena "Verbosity & Halo Bias" (terpesona kata-kata keren).
> 
> Kuncinya ada pada 2 hal:
> 1. Evidence Cross-Checking: Membelah kata "KAMI" jadi "SAYA". Membuang klaim opini & wacana normatif (False STAR).
> 2. BARS (Behaviorally Anchored Rating Scales): Setiap level (L0-L5) wajib dikunci dengan deskriptor tindakan nyata teramati.
> 
> Saat BARS disuntikkan ke prompt evaluasi LLM, bias panjang teks (length bias) runtuh dan akurasi scoring naik drastis!
> 
> Simak kajian lengkap Day 12 (06:00 WIB) + benchmark 8 test cases di psych-learning-lab: https://github.com/RafaGhassan/psych-learning-lab #Psychometrics #AIEval #LLM #RLHF #BuildInPublic

### Draf Konten IG Story (3 Slides)
- **Slide 1 (Hook & Fenomena):**
  - *Visual:* Ilustrasi grafik skor wawancara yang terdistorsi bias "Kandidat Pintar Ngomong vs Kandidat Pekerja Nyata".
  - *Teks:* "Pernah nggak ketemu orang yang ngomongnya canggih banget pakai istilah buzzword, tapi pas ditanya kerjaan aslinya ternyata cuma forward chat? Di dunia asesmen kerja & evaluasi AI, ini namanya 'The Intellectual Glamour Bias'!"
- **Slide 2 (Solusi Psikometri: BARS):**
  - *Visual:* Tangga level BARS (Level 0: False STAR s.d. Level 5: Transformatif).
  - *Teks:* "Di kuliah BEI (PSI6513), asesor dilarang pakai rating 1-5 biasa. Asesor wajib pakai BARS (Behaviorally Anchored Rating Scales). Setiap level dikunci dengan bukti tindakan faktual. Mau ngomongin arsitektur cloud setinggi langit, kalau cuma mantau dashboard Datadog, skornya tetap Level 1!"
- **Slide 3 (Koneksi ke LLM & AI):**
  - *Visual:* Diagram prompt LLM-as-a-Judge yang dilengkapi BARS validator.
  - *Teks:* "Teknik psikometri 1963 ini sekarang jadi juru selamat LLM-as-a-Judge di industri AI agar nggak tertipu jawaban AI yang panjang tapi halusinasi. Cek repo `psych-learning-lab` Day 12 buat rubrik lengkapnya!"
</details>
