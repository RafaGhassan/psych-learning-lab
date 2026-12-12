# Day 02 (06:00) — Pengantar BEI: Mengapa Wawancara Terstruktur Mengalahkan "Vibe Check"

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Artefak:** [`bei-question-quality-rubric.json`](./bei-question-quality-rubric.json)

---

## Inti Konsep

Salah satu masalah paling klasik dalam rekrutmen adalah *mismatch* antara kompetensi yang dibutuhkan organisasi dengan kapasitas aktual kandidat. Ketika proses seleksi gagal, bukan cuma perusahaan yang rugi — kandidat juga ikut terjebak di peran yang tidak cocok.

Akar dari banyak wawancara yang meleset sebenarnya sederhana: **pertanyaannya terlalu longgar, tidak terstruktur, dan menanyakan opini atau skenario masa depan** (*"apa yang akan Anda lakukan?"*), bukan perilaku nyata yang pernah terjadi.

### 3 Pilar Wawancara yang Reliabel
Untuk menaikkan akurasi prediksi kinerja, wawancara perlu dibangun di atas tiga pilar:
1. **Terstruktur:** Pertanyaan disiapkan sebelum wawancara dan distandarisasi agar semua kandidat dinilai dengan tolok ukur yang setara.
2. **Berbasis Kompetensi:** Setiap pertanyaan terikat langsung ke kamus kompetensi dan indikator rating yang jelas.
3. **Berfokus pada Perilaku (*Behavior-Based*):** Menggali tindakan nyata di masa lalu, bukan klaim kepribadian.

### Akar BEI: *Critical Incident* (Flanagan, 1954)
**Behavioral Event Interview (BEI)** berakar dari premis **John Flanagan (1954)** bahwa *kejadian-kejadian kritis* dalam pengalaman seseorang mencerminkan kompetensi sesungguhnya. Fokus BEI bukan sekadar "seberapa lancar kandidat bicara", melainkan:
- Apa situasi kritis yang benar-benar pernah dialami?
- Siapa saja yang terlibat?
- Apa yang **benar-benar dilakukan** (bukan yang *seharusnya* atau *akan* dilakukan)?
- Apa hasil akhirnya (termasuk bagaimana kandidat menghadapi kegagalan)?

### Perbandingan Singkat: Tidak Terstruktur vs BEI Terstruktur

| Dimensi | Wawancara Tidak Terstruktur | Behavioral Event Interview (BEI) |
| :--- | :--- | :--- |
| **Fokus Pertanyaan** | Fleksibel, sering jatuh ke opini/hipotetis | Terpola, menggali kejadian nyata di masa lalu |
| **Reliabilitas** | Rendah — sulit membandingkan antar kandidat | Tinggi — standar pertanyaan & rating kompetensi sama |
| **Risiko Bias** | Rentan *halo effect*, bias gender/kultur, atau kesan pertama | Lebih objektif karena berbasis bukti perilaku |
| **Trade-off Utama** | Cepat disiapkan, tapi akurasi rekrutmen rendah | Butuh pewawancara terlatih (*calibrated*) dan berisiko melewatkan aspek kerja rutin di luar situasi kritis |

---

## Koneksi ke AI & RLHF

Membaca perbandingan **wawancara tidak terstruktur vs BEI terstruktur** terasa persis seperti dunia **LLM Evaluation**:
- **Wawancara tidak terstruktur = *Ad-hoc Vibe Checking***. Kita melempar prompt acak ke model, terkesan karena bahasanya rapi, lalu merasa modelnya "bagus".
- **BEI terstruktur = *Standardized Behavioral Eval Harness***. Semua model diuji dengan skenario yang setara, indikator kompetensi yang jelas, dan rubrik penilaian objektif — persis seperti *calibration* pada asesor BEI.

Menariknya, kekurangan BEI juga muncul di AI Eval: kalau benchmark terlalu berfokus pada *edge cases* (situasi kritis ekstrem), kadang kemampuan rutin sehari-hari malah luput diukur (*critical-incident blind spot*).

Sebagai eksperimen hari ini, aku menyusun [`bei-question-quality-rubric.json`](./bei-question-quality-rubric.json) berisi **8 contoh pertanyaan wawancara Bahasa Indonesia** (campuran *BEI Valid*, *Hipotetis*, *Leading*, *Generik/Tidak Terstruktur*, dan *Berpotensi Bias*) untuk menguji apakah LLM mampu:
1. Mengklasifikasikan cacat pada pertanyaan wawancara secara tepat, dan
2. Menulis ulang pertanyaan yang lemah menjadi pertanyaan BEI yang netral, terstruktur, dan berbasis perilaku masa lalu.

---

## Catatan Proses & Refleksi

- **Insight utama:** Kunci objektivitas BEI ternyata sudah dimulai *sebelum* kandidat menjawab — yaitu dari kualitas pertanyaannya sendiri. Pertanyaan yang salah (hipotetis atau *leading*) otomatis menghasilkan data perilaku yang bias.
- **Bagian yang menarik untuk digali lanjut:** Trade-off BEI soal *pewawancara harus terlatih* dan *risiko melewatkan aspek kerja rutin*. Di sesi sore nanti (18:00 WIB), ini cocok banget diterjemahkan jadi mini-tool atau *prompt blueprint* untuk membantu latihan membuat pertanyaan BEI.
- **Catatan proses:** Masih membiasakan diri memetakan teori psikologi industri/organisasi ke format benchmark JSON yang rapi dan mudah dites ulang.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 02 belajar Psychology × AI di publik.
>
> Baru sadar: beda wawancara *unstructured* vs **Behavioral Event Interview (BEI)** ternyata persis kayak beda *vibe-checking* LLM vs *standardized eval harness*.
>
> Kalau pertanyaannya hipotetis (*"apa yang akan kamu lakukan?"*), baik kandidat maupun AI bakal gampang kasih jawaban ideal yang kosong bukti. Hari ini aku bikin mini-rubrik JSON (8 kasus Bahasa Indonesia) untuk ngetes apakah LLM bisa mendeteksi pertanyaan wawancara yang cacat (hipotetis, leading, bias) lalu menulis ulang jadi pertanyaan BEI yang terstruktur.

**IG Story (3 Slide):**
- **Slide 1:** *"Day 02 — Lanjut bedah materi Behavioral Event Interview (BEI). Ternyata kualitas asesmen dimulai bahkan sebelum kandidat buka suara: dari cara kita menyusun pertanyaannya."*
- **Slide 2:** *"Pertanyaan kayak 'apa yang akan Anda lakukan kalau...' atau 'Anda suka kerja tim kan?' itu rawan bias & cuma dapat jawaban teori. BEI (berakar dari Flanagan, 1954) fokus ke kejadian kritis nyata di masa lalu."*
- **Slide 3:** *"Materi PPT kuliah hari ini aku ubah jadi mini-rubrik evaluasi AI (8 kasus Bahasa Indonesia) di GitHub buat ngetes apakah AI bisa bedain pertanyaan wawancara yang bias vs BEI valid. Lanjut eksperimen mini-tool sore nanti!"*

</details>
