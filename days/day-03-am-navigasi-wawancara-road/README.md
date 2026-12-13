# Day 03 (06:00) — Navigasi Wawancara BEI: Kerangka R-O-A-D & Troubleshooting Dinamika Percakapan

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Artefak:** [`road-navigation-eval-rubric.json`](./road-navigation-eval-rubric.json)

---

## Inti Konsep

Punya daftar pertanyaan STAR yang bagus belum otomatis membuat sesi **Behavioral Event Interview (BEI)** berhasil. Di lapangan—apalagi saat dilakukan secara daring—kualitas data perilaku sangat ditentukan oleh **cara asesor menavigasi alur percakapan** dari menit pertama sampai penutupan.

### 1. Peta Perjalanan Wawancara: Kerangka R-O-A-D

```mermaid
flowchart LR
    R["[R] Rapport<br/>Bangun rasa aman & percaya"] --> O["[O] Opening<br/>Tujuan, consent & kerahasiaan"]
    O --> A["[A] Aims of Interview<br/>Corong ekstraksi data STAR"]
    A --> D["[D] Done<br/>Audit final, Q&A & transparansi"]
```

- **[R] Rapport:** Membuka gerbang informasi lewat sapaan hangat dan pertanyaan ringan. Tanpa rasa nyaman, kandidat cenderung defensif dan hanya memberi jawaban pendek atau normatif.
- **[O] Opening:** Menetapkan aturan main yang jelas—perkenalan dua arah, penyelarasan tujuan sesi, **persetujuan eksplisit (*informed consent*)** jika sesi direkam, dan jaminan **kerahasiaan data (*confidentiality*)**.
- **[A] Aims of Interview:** Tahap inti yang bekerja seperti *corong ekstraksi*: mengajak kandidat bercerita bebas → menerapkan *active listening* & observasi → menyaring poin kunci yang memetakan indikator di kamus kompetensi.
- **[D] Done:** Menutup sesi secara elegan sebagai representasi instansi—melakukan audit cepat apakah ada bukti kompetensi yang terlewat, membuka ruang tanya bagi kandidat, menjelaskan tahapan selanjutnya secara transparan, serta memberi apresiasi.

### 2. Empat *Toolkit* Asesor di Fase Aims

| Teknik | Fungsi Utama | Contoh Penggunaan |
| :--- | :--- | :--- |
| **Encouraging** | Pemancing verbal/non-verbal agar cerita tetap mengalir tanpa memotong alur. | Anggukan ringan, *"Hmm, menarik, lalu lanjutannya bagaimana?"* |
| **Probing** | Menggali detail spesifik dari jawaban awal yang masih dangkal. | *"Langkah persis apa yang Anda ambil setelah sistem error?"* |
| **Paraphrasing** | Menyimpulkan ulang pernyataan kandidat untuk memverifikasi akurasi persepsi. | *"Jadi, Anda memilih fokus ke klien lama karena kenaikan target 40% terasa terlalu mendadak—betul begitu?"* |
| **Questioning** | Mengoperasionalkan klaim atau label abstrak menjadi perilaku konkret. | *"Anda menyebut 'cepat beradaptasi'—bisa diceritakan contoh konkretnya di minggu pertama?"* |

### 3. Kewaspadaan Medan Daring & *Digital (Zoom) Fatigue*

Wawancara daring membawa tantangan kognitif dan observasi yang sering diremehkan:
- **Sumber *Zoom Fatigue*:** intensitas kontak mata jarak dekat yang tidak natural, efek *cermin digital* (beban kognitif melihat wajah sendiri terus-menerus), serta restriksi fisik karena harus bertahan di dalam *frame* kamera.
- **Kewaspadaan Teknis:** antisipasi *noise*/jaringan, posisi *mute/unmute*, profesionalisme visual asesor, serta risiko perekaman sepihak tanpa izin.
- **Observasi Non-Verbal Daring:** pastikan kandidat *in-frame* dengan pencahayaan memadai; perhatikan kontak mata berkala (*red flag*: pandangan konstan ke arah tertentu bisa menandakan membaca contekan), ekspresi wajah, dan postur.

### 4. *Troubleshooting Matrix*: Menangani Hambatan *Real-Time*

| Gejala Percakapan | Intervensi Taktis |
| :--- | :--- |
| Kandidat pasif / menjawab super singkat | Kembali ke *building rapport*, gunakan pertanyaan terbuka (*open questions*) dengan tempo santai. |
| Jawaban normatif / terlalu diplomatis | Akui singkat, lalu tarik kembali ke satu kejadian riil dan tindakan spesifik saat itu. |
| Bicara tergesa-gesa / panik | Rem tempo percakapan (*pacing control*) dan bedah satu momen krusial secara perlahan. |
| Jawaban melebar jauh (*off-topic*) | Interupsi secara halus, validasi konteksnya, lalu arahkan kembali ke fokus pertanyaan awal. |
| Hambatan persepsi / miskomunikasi | Segera lakukan *paraphrasing* untuk verifikasi dan klarifikasi ulang tanpa menghakimi. |

---

## Koneksi ke AI & RLHF

Kalau kita membangun **Conversational AI Agent**—entah itu *AI interviewer*, asisten asesmen, atau agen diagnostik multi-turn—kegagalan paling umum bukan terletak pada kurangnya pengetahuan, melainkan **gagal menavigasi dinamika percakapan**:

1. **Pelanggaran *Opening Guardrails*:** Agen langsung masuk ke tugas inti tanpa menyatakan tujuan, batasan, atau meminta *consent* pencatatan data.
2. **Sycophancy vs *Questioning*:** Saat pengguna melontarkan klaim abstrak (*"saya gesit dan cepat beradaptasi"*), LLM yang terlalu menyenangkan pengguna (*sycophantic*) cenderung langsung memuji alih-alih meminta bukti operasional.
3. **Intervensi Kaku (*Brittle Policy*):** Saat respons pengguna melebar atau panik, model sering jatuh ke dua ekstrem—membiarkan percakapan melantur tanpa arah, atau memotong secara kaku/tidak empatik sehingga merusak *rapport*.

Untuk menguji kemampuan navigasi multi-turn ini, aku menyusun mini-benchmark di [`road-navigation-eval-rubric.json`](./road-navigation-eval-rubric.json) berisi **8 skenario Bahasa Indonesia** yang mencakup fase *Opening*, 4 *toolkit* di fase *Aims*, *troubleshooting* 4 gejala hambatan utama, hingga penutupan profesional (*Done*)—lengkap dengan kriteria lulus/gagal, contoh respons AI yang buruk, dan respons asesor ideal.

---

## Catatan Proses & Refleksi

- **Insight utama:** Struktur R-O-A-D dan *Troubleshooting Matrix* sebenarnya adalah bentuk *state machine* percakapan manusia. Sangat cocok diterjemahkan menjadi rubrik evaluasi kebijakan (*policy evaluation*) untuk agen AI percakapan.
- **Bagian yang masih menantang:** Menyeimbangkan *interupsi halus* saat kandidat *off-topic* agar tetap terasa hangat dan tidak seperti bot yang kaku. Di level teks (chat AI), hilangnya sinyal non-verbal membuat pilihan diksi jadi krusial.
- **Langkah selanjutnya:** Materi daring dan *troubleshooting* ini menarik banget kalau nanti dibuatkan simulasi interaktif atau *system prompt* agen pewawancara di slot sore.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 03 belajar Psychology × AI di publik.
>
> Di wawancara BEI, punya daftar pertanyaan bagus saja nggak cukup — asesor harus bisa menavigasi alur **R-O-A-D** (*Rapport, Opening, Aims, Done*) dan melakukan *troubleshooting* real-time saat kandidat pasif, panik, atau melebar.
>
> Pola ini ternyata persis tantangan *multi-turn conversational AI* (consent guardrail, sycophancy, & pacing). Jadi aku ubah jadi mini-rubrik evaluasi LLM berisi 8 skenario Bahasa Indonesia di GitHub!

**IG Story (3 Slide):**
- **Slide 1:** *"Day 03 — Lanjut bedah Behavioral Event Interview (BEI). Hari ini fokus ke cara menavigasi percakapan pakai kerangka R-O-A-D: Rapport, Opening, Aims, Done."*
- **Slide 2:** *"Paling relate: bagian Troubleshooting Matrix. Kalau kandidat terlalu diplomatis, tarik ke kejadian riil. Kalau panik & ngebut, rem temponya. Kalau melebar, interupsi halus tanpa merusak rapport."*
- **Slide 3:** *"Semua pola navigasi ini aku terjemahkan jadi 8 kasus evaluasi AI percakapan (Bahasa Indonesia) di GitHub — buat ngetes apakah LLM bisa jadi pewawancara yang empatik tapi tetap presisi."*

</details>
