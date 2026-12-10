# Day 01 — Konsep STAR: Cara Membedakan Cerita Nyata vs "Omong Kosong yang Terdengar Keren"

- **Mata Kuliah / Topik:** Behavioral Event Interview (BEI)
- **Sumber Konsep:** `Konsep STAR_2026` (Materi Kuliah BEI)
- **Output Hari Ini:** Bedah santai konsep STAR + Mini Eval Rubric ([`fake-star-eval-rubric.json`](./fake-star-eval-rubric.json))

---

## 1. Inti Materi (Versi Santai, Nggak Kaku)

Di wawancara **Behavioral Event Interview (BEI)**, ada satu prinsip dasar yang penting banget: **perilaku masa lalu adalah prediktor terbaik buat perilaku masa depan.**

Nah, metode **STAR** (*Situation/Task, Action, Result*) bukan cuma format jawaban wawancara biar rapi — tapi alat bantu buat ngecek apakah cerita kandidat itu **benar-benar terjadi** atau cuma **teori doang**.

### Rumus 5K (Cheat Code Menggali Cerita)
Biar nggak bingung harus nanya apa saat cerita kandidat masih ngambang, ada kerangka **5K** yang gampang diingat:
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

## 2. Sudut Pandang Psychology × AI / RLHF

Kalau dilihat dari kacamata **AI Alignment & RLHF**, fenomena **STAR Palsu** ini mirip banget dengan penyakit klasik LLM: **jawaban normatif yang terdengar meyakinkan tapi kosong substansi** (*generic filler / sycophancy*).

Contohnya, kalimat *"kita seharusnya diskusi kepala dingin dan cari win-win solution"* itu 100% mirip gaya jawaban AI yang main aman tanpa bukti konkret.

Karena itu, untuk Day 01 aku bikin mini-benchmark kecil di [`fake-star-eval-rubric.json`](./fake-star-eval-rubric.json) berisi **8 contoh jawaban kandidat dalam Bahasa Indonesia** (campuran STAR Utuh, STAR Parsial, dan 3 jenis STAR Palsu) lengkap dengan:
- Label klasifikasi yang benar
- Alasan psikologisnya
- Contoh pertanyaan *probing* berbasis **5K** untuk menguji apakah AI benar-benar paham bedanya bukti perilaku nyata vs opini kosong.

---

## 3. Catatan Proses & Refleksi Hari Ini

- **Hal yang dipelajari:** Ternyata materi kuliah psikologi yang awalnya cuma berupa slide PPT bisa langsung diubah jadi rubrik evaluasi AI yang konkret.
- **Tantangan hari ini:** Memilah mana jawaban yang masuk "STAR Parsial" vs "STAR Palsu" — batasnya kadang tipis kalau kandidat pakai kata *"kami"* di cerita yang sebenarnya nyata, tapi kontribusi personalnya tidak kelihatan.
- **Target besok:** Tetap *show up* walaupun cuma 15 menit.

---

## 4. Draft Build-in-Public (X / Instagram)

**Versi X (Twitter):**
> Day 01 belajar Psychology × AI di publik.
>
> Hari ini bedah materi kuliah soal *Behavioral Event Interview (BEI)* — ternyata ada istilah **"STAR Palsu"**: jawaban yang terdengar keren (*"seharusnya kita diskusi kepala dingin"*), padahal kosong bukti perilaku nyata.
>
> Lucunya, ini persis penyakit klasik jawaban AI/LLM yang normatif tapi nggak ada isinya.
>
> Jadi aku ubah materinya jadi mini-rubrik evaluasi LLM (8 kasus Bahasa Indonesia) buat ngetes apakah AI bisa bedain cerita nyata vs opini kosong. Belum sempurna, tapi Day 01 jalan dulu.

**Versi IG Story (3 Slide Singkat):**
- **Slide 1 (Foto layar/catatan):** *"Day 01 — Mulai dokumentasiin proses belajar Psikologi + AI. Nggak harus sempurna, yang penting hari ini lebih baik dari kemarin."*
- **Slide 2 (Insight):** *"Hari ini belajar soal 'STAR Palsu' di wawancara BEI. Kalimat kayak 'menurut saya, saya pekerja keras' atau 'seharusnya kita cari win-win solution' itu kedengeran keren, tapi sebenarnya kosong bukti perilaku."*
- **Slide 3 (Output + Jujur):** *"Coba ubah materi PPT dosen jadi mini-rubrik evaluasi AI di GitHub. Masih bingung di batas tipis antara STAR Parsial vs Palsu, tapi lanjut pelan-pelan besok."*
