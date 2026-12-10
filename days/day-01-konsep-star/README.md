# Day 01 — Konsep STAR: Membedakan Cerita Nyata vs Jawaban Normatif

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Artefak:** [`fake-star-eval-rubric.json`](./fake-star-eval-rubric.json)

---

## Inti Konsep

Di wawancara **Behavioral Event Interview (BEI)**, ada satu prinsip dasar yang penting: **perilaku masa lalu adalah prediktor terbaik untuk perilaku masa depan.**

Metode **STAR** (*Situation/Task, Action, Result*) bukan sekadar format cerita agar jawaban terdengar rapi, melainkan alat untuk memverifikasi apakah pengalaman kandidat benar-benar terjadi atau hanya berhenti di level teori.

### Kerangka 5K untuk Menggali Cerita
Saat jawaban kandidat masih mengambang, kerangka **5K** membantu menggali detail yang konkret:
1. **Keadaan (K1):** Situasi spesifik apa yang sedang terjadi?
2. **Kapan (K2):** Kapan persisnya kejadiannya? *(bikin cerita nggak bisa dikarang sembarangan)*
3. **Karya (K3):** Tindakan konkret apa yang dilakukan?
4. **Kenapa (K4):** Apa pertimbangan atau alur berpikir di balik keputusan itu?
5. **Keluaran (K5):** Apa hasil akhirnya setelah tindakan itu dilakukan?

### Jebakan Terbesar: STAR Parsial vs STAR Palsu
Banyak pewawancara ketipu sama jawaban yang terdengar lancar dan pintar, padahal isinya kosong:

| Kategori | Ciri-Ciri | Contoh Jawaban |
| :--- | :--- | :--- |
| **STAR Parsial** | Tidak lengkap — ada S/T & Action tapi tanpa Result, atau ada Result tapi Action-nya kabur. | *"Waktu kuliah saya aktif di organisasi mahasiswa dan acara kami sukses."* |
| **STAR Palsu (Kabur)** | Terlalu umum, tidak menunjuk kejadian spesifik. | *"Kami telah sukses"*, *"Saya biasanya..."* |
| **STAR Palsu (Opini)** | Cuma klaim/pendapat tentang diri sendiri. | *"Menurut saya, saya seorang pekerja keras."* |
| **STAR Palsu (Teoritis)** | Ngomongin "seharusnya" atau rencana masa depan, bukan perilaku nyata. | *"Kalau ada konflik tim, kita seharusnya diskusi kepala dingin dan cari win-win solution."* |

### Teknik Probing Paling Ampuh: Pecah "Kami" Jadi "Saya"
Kandidat sering berlindung di balik kata **"kami"** (*"kami mengubah strategi"*). Tugas asesor adalah mengisolasi kontribusi personalnya:
> *"Tadi Anda menyebutkan 'kami mengubah strategi' — langkah spesifik apa yang **Anda secara pribadi** lakukan, dan apa pertimbangannya?"*

---

## Koneksi ke AI & RLHF

Kalau dilihat dari kacamata **AI Alignment & RLHF**, fenomena **STAR Palsu** ini mirip banget dengan masalah klasik LLM: **jawaban normatif yang terdengar meyakinkan tapi kosong substansi** (*generic filler*).

Kalimat seperti *"kita seharusnya diskusi kepala dingin dan cari win-win solution"* persis seperti gaya jawaban AI yang main aman tanpa bukti konkret.

Untuk menguji apakah LLM bisa menangkap nuansa ini dalam Bahasa Indonesia, aku menyusun mini-benchmark di [`fake-star-eval-rubric.json`](./fake-star-eval-rubric.json) berisi **8 contoh jawaban kandidat** (campuran *STAR Utuh*, *STAR Parsial*, dan 3 jenis *STAR Palsu*) lengkap dengan:
- Label klasifikasi dan elemen yang hilang
- Contoh pertanyaan *probing* berbasis **5K** untuk menguji ketepatan tindak lanjut model

---

## Catatan Proses & Refleksi

- **Insight utama:** Materi wawancara psikologi yang awalnya cuma berupa slide ternyata bisa diterjemahkan langsung menjadi rubrik evaluasi LLM yang konkret.
- **Bagian yang masih menantang:** Batas antara *STAR Parsial* dan *STAR Palsu* kadang tipis, terutama saat kandidat bercerita tentang kejadian nyata tetapi bersembunyi di balik kata *"kami"* sehingga kontribusi personalnya tidak terlihat.
- **Langkah selanjutnya:** Lanjut eksplorasi materi BEI berikutnya di Day 02.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 01 belajar Psychology × AI di publik.
>
> Hari ini bedah materi *Behavioral Event Interview (BEI)* — ternyata ada istilah **"STAR Palsu"**: jawaban yang terdengar keren (*"seharusnya kita diskusi kepala dingin"*), padahal kosong bukti perilaku nyata.
>
> Lucunya, ini persis penyakit klasik jawaban LLM yang normatif tapi nggak ada isinya. Jadi aku ubah materinya jadi mini-rubrik evaluasi AI (8 kasus Bahasa Indonesia) buat ngetes apakah AI bisa bedain cerita nyata vs opini kosong.

**IG Story (3 Slide):**
- **Slide 1:** *"Day 01 — Mulai mendokumentasikan proses belajar Psikologi + AI. Nggak harus sempurna, yang penting hari ini lebih baik dari kemarin."*
- **Slide 2:** *"Hari ini belajar soal 'STAR Palsu' di wawancara BEI. Kalimat kayak 'menurut saya, saya pekerja keras' atau 'seharusnya kita cari win-win solution' kedengeran keren, tapi sebenarnya kosong bukti perilaku."*
- **Slide 3:** *"Coba ubah materi kuliah jadi mini-rubrik evaluasi AI di GitHub. Masih belajar membedakan batas tipis antara STAR Parsial vs Palsu — lanjut pelan-pelan besok."*

</details>
