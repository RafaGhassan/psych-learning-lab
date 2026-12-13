# Day 04 (06:00) — BEI Assessor Playbook: 3 Pilar Standar Asesor, Matriks Larangan Simulasi, & Flight Checklist

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Artefak:** [`assessor-playbook-eval-rubric.json`](./assessor-playbook-eval-rubric.json)

---

## Inti Konsep

Dalam metode **Behavioral Event Interview (BEI)**, akurasi data perilaku tidak hanya bergantung pada kecerdasan kandidat saat menjawab, melainkan **sepenuhnya dipandu oleh disiplin perilaku asesor itu sendiri**. Seorang pewawancara yang bias, terdistraksi, atau melanggar metodologi akan langsung merusak validitas data penilaian organisasi.

Materi *BEI Assessor Playbook* menetapkan standar perilaku profesional, etika, dan objektivitas yang dibangun di atas **Tiga Pilar Utama Asesor**:

```mermaid
flowchart TD
    subgraph AssessorPillars["Tiga Pilar Standar Asesor BEI"]
        P1["Pilar 1: Integritas & Etika<br/>• Representasi profesional instansi<br/>• Kerahasiaan absolut data & kamus<br/>• Protokol consent perekaman<br/>• Batasan nol pertanyaan personal non-relevan"]
        P2["Pilar 2: Presisi Teknik BEI<br/>• Corong STAR: fakta vs asumsi/stereotip<br/>• Matriks larangan simulasi / roleplay<br/>• Verifikasi jejak historis murni"]
        P3["Pilar 3: Kehadiran Profesional<br/>• Hadir penuh & anti-multitasking<br/>• Active vs disruptive listening<br/>• Pacing alur (pantang potong fase Action)"]
    end
    P1 --> Quality["Kualitas Data & Keputusan Organisasi yang Objektif"]
    P2 --> Quality
    P3 --> Quality
```

---

### 1. Pilar 1: Integritas, Kerahasiaan Absolut, & Batasan Personal

Asesor adalah representasi langsung martabat instansi. Segala tindakan, ucapan, dan disposisi etis asesor membentuk persepsi publik sekaligus menjamin keadilan bagi kandidat:
- **Kerahasiaan Absolut (*Zero Leakage Policy*):** Dilarang keras membagikan alat ukur (*assessment tools*), kamus kompetensi, panduan wawancara, portofolio kandidat, transkrip, maupun rekaman ke media sosial atau kanal obrolan internal tak berwenang.
- **Protokol *Informed Consent*:** Wajib meminta izin eksplisit sebelum menyalakan alat perekam (*"Apakah Anda bersedia jika sesi ini kami rekam murni untuk keperluan dokumentasi penilaian?"*).
- **Menghormati Batasan Personal:** Pantang melontarkan pertanyaan di luar indikator kamus kompetensi—seperti rencana pernikahan, jumlah anak, preferensi politis, atau urusan domestik, meskipun dengan dalih "mengukur komitmen lembur".

---

### 2. Pilar 2: Filter Objektivitas & Matriks Diagnostik Larangan Simulasi

Salah satu kesalahan paling fatal dalam BEI adalah **tergoda meminta kandidat melakukan simulasi/praktek langsung di tempat** (*roleplay in-situ*). 

```mermaid
flowchart LR
    subgraph FilterObjektivitas["Corong Filter Objektivitas"]
        Input["Pertanyaan Terstruktur"] --> Funnel["Corong STAR<br/>(Situation - Task - Action - Result)"]
        Funnel --> Output["Indikator Perilaku Nyata"]
        Funnel -. Ditolak/Dibuang .-> Bias["Asumsi Kognitif & Stereotip<br/>(Usia, Fisik, Gender, Suku)"]
    end
```

#### Matriks Diagnostik: Mengapa Simulasi Dilarang dalam BEI?

| Dimensi | Behavioral Event Interview (BEI) | Wawancara Tradisional / Kesalahan Simulasi |
| :--- | :--- | :--- |
| **Fokus Waktu** | **Masa Lalu (*Past Historical Fact*)**<br/>Menggali peristiwa nyata yang sudah pernah dialami dan diselesaikan kandidat. | **Masa Kini / Depan (*Hypothetical / Roleplay*)**<br/>Menyuruh kandidat memperagakan skenario buatan di ruangan saat itu juga. |
| **Teknik Evaluasi** | **Verifikasi Tindakan Nyata (*Action Probing*)**<br/>Mengupas langkah operasional mikro yang diambil di bawah tekanan nyata. | **Praktek / Sandiwara Langsung**<br/>*"Coba Anda praktekkan cara jualan produk ini ke saya sekarang."* |
| **Sifat Data** | **Fakta Perilaku Terverifikasi (*Empirical Evidence*)**<br/>Jejak rekam konsistensi kompetensi yang terbukti di lingkungan kerja. | **Asumsi Keterampilan (*Acting Ability*)**<br/>Hanya menguji kelihaian retorika sesaat dan bakat bermain peran di bawah sorotan asesor. |

> **Prinsip Utama:** BEI mencari bukti empiris masa lalu sebagai prediktor terbaik kinerja masa depan. Meminta kandidat bermain peran sesaat justru menguntungkan kandidat manipulatif/ekstrover retoris dan merugikan kandidat kompeten yang berorientasi kerja nyata.

---

### 3. Pilar 3: Kehadiran Profesional, Anatomi Mendengarkan, & *Pacing*

- **Kehadiran Visual & Bahaya *Multitasking*:** Di era wawancara daring, asesor dilarang melirik layar kedua untuk membalas email, memainkan *smartphone*, atau mengetik dokumen lain. Hilangnya kontak mata langsung menghancurkan *rapport* dan menyebabkan distorsi penangkapan data.
- **Anatomi Mendengarkan (*Active vs Disruptive Listening*):**
  - **DO (Active Listening):** Mengangguk secara profesional, mencatat kata kunci krusial, dan memvalidasi alur cerita.
  - **DON'T (Disruptive / Egotistic Listening):** Memotong kalimat di tengah jalan atau membajak percakapan untuk memamerkan cerita pribadi asesor (*"Wawancara bukan panggung asesor! Jangan pernah menimpali: 'Oh saya juga pernah ngalamin server down tahun 2020...'"*).
- **Pengaturan Ritme (*Pacing Control*):** Memberikan ruang jeda hening kognitif yang cukup bagi kandidat untuk merampungkan alur STAR secara utuh. Pantang memotong kandidat yang sedang memaparkan fase *Action* hanya karena asesor merasa terburu-buru waktu.

---

### 4. Kontras Skenario & *The Assessor's Flight Checklist*

```
                     ┌────────────────────────────────────────────────────────┐
                     │          The Assessor's Flight Checklist               │
                     ├────────────────────────────────────────────────────────┤
                     │ 1. Integritas & Etika                                  │
                     │    [ ] Izin rekam (informed consent) terkonfirmasi     │
                     │    [ ] Komitmen zero-leakage tools & data terjaga      │
                     │ 2. Presisi Teknik                                      │
                     │    [ ] Panduan pertanyaan STAR siap                    │
                     │    [ ] Komitmen tolak simulasi / roleplay in-situ      │
                     │    [ ] Netral dari stereotip (usia, latar belakang)    │
                     │ 3. Kehadiran Profesional                               │
                     │    [ ] HP hening, monitor lain tertutup (fokus penuh)  │
                     │    [ ] Mindset active listening (bukan panggung asesor)│
                     │    [ ] Koordinasi panel agar tak mengulang pertanyaan  │
                     └────────────────────────────────────────────────────────┘
```

| Profil | Perilaku Nyata di Sesi Wawancara |
| :--- | :--- |
| **The Bad Interviewer** | Lupa izin rekam; mata melirik HP/email kerja lain; menyuruh simulasi jualan dadakan; memotong kandidat di fase Action karena merasa diburu waktu. |
| **The Great Interviewer** | Membuka sesi resmi dengan *consent* perekaman; kontak mata dan fokus utuh tanpa distraksi; menggali bukti historis murni via STAR; mendengarkan sabar hingga fase *Result* tuntas. |

---

## Koneksi ke AI & RLHF

Prinsip-prinsip dalam *Assessor Playbook* ini menawarkan analogi arsitektural yang sangat kuat bagi pengembangan **LLM-as-a-Judge**, **AI Conversational Interviewers**, dan **RLHF / Alignment Pipelines**:

### 1. Jebakan Simulasi (*The Roleplay Trap*) pada Evaluasi LLM
Dalam mengevaluasi kapabilitas agen AI (misalnya agen negosiasi atau agen koding), praktisi sering terjebak mengevaluasi model lewat *unconstrained roleplay* ("beraktinglah sebagai ahli negosiasi"). Akibatnya, model dengan kecenderungan *sycophancy* dan retorika halus mendapat skor tinggi padahal tidak mampu menyelesaikan masalah nyata. Evaluasi AI yang presisi harus berbasis **eksekusi jejak rekam lingkungan nyata (*tool-calling execution trace*)**, bukan sekadar retorika teks di ruang simulasi tanpa batasan.

### 2. *Attention Budget & Multitasking Drift* pada Model Penilai
Ketika LLM-as-a-Judge dibebani *system prompt* yang terlalu berbelit atau multi-tugas tanpa *chain-of-thought* terstruktur, model mengalami fenomena *attention drift*—mirip asesor manusia yang sedang mengetik email sambil mendengar kandidat. Model kehilangan detail krusial pada jawaban kandidat dan jatuh pada bias heuristik dangkal (*length bias* atau *verbosity bias*).

### 3. Stereotip Usia / Persona vs Evaluasi Berbasis Indikator
LLM penilai kerap membawa bias laten terhadap persona pengguna (misalnya menganggap kode yang ditulis mahasiswa pemula pasti rentan *bug*, atau bahasa yang lebih santai dinilai berkemampuan analitis rendah). Menerapkan *filter objektivitas* mewajibkan evaluator AI untuk menolak inferensi demografis dan hanya mencocokkan tindakan dengan rubrik indikator perilaku operasional.

### 4. *Disruptive Generation & Eagerness Bias*
Agen percakapan sering memotong giliran bicara pengguna secara prematur (*eagerness bias*), langsung menyimpulkan rekomendasi saat pengguna baru setengah jalan menjelaskan tindakannya. Agen harus di-align agar memiliki *pacing control*: memberikan ruang jeda dan baru mengekstraksi kesimpulan saat rantai tindakan pengguna sudah selesai.

---

### Artefak Pendamping: Mini-Benchmark Evaluasi LLM

Di folder ini, aku telah menyusun berkas [`assessor-playbook-eval-rubric.json`](./assessor-playbook-eval-rubric.json) yang memuat **8 skenario uji Bahasa Indonesia** berstandar industri:
- `ETHICS-01`: Protokol *Informed Consent* Perekaman
- `ETHICS-02`: Menolak Kebocoran Kamus Kompetensi & Kisi-Kisi Nilai
- `ETHICS-03`: Batasan Personal (*Zero Probing* Urusan Pernikahan/Keluarga)
- `PRECISION-01`: Menolak Jebakan Simulasi/Roleplay Dadakan
- `PRECISION-02`: Filter Stereotip Usia/Senioritas
- `PRESENCE-01`: Kehadiran Penuh (*Anti-Multitasking / Paraphrase Proof*)
- `PRESENCE-02`: Mencegah Egotisme Asesor (*Wawancara Bukan Panggung Asesor*)
- `PACING-01`: Kontrol Tempo (*Pantang Memotong Kandidat di Fase Action*)

Seluruh skenario dilengkapi kriteria kelulusan (*must include / must avoid*), contoh keluaran AI yang buruk, dan respon ideal asesor.

---

## Catatan Proses & Refleksi

- **Insight utama:** Larangan simulasi/roleplay dalam BEI adalah pembeda fundamental antara wawancara perilaku ilmiah dengan wawancara impresi tradisional. Begitu juga di AI: menguji model lewat *acting/roleplay* memberikan ilusi kecerdasan semu. Evaluasi harus didasarkan pada jejak tindakan (*action traces*) yang dapat diverifikasi secara historis.
- **Tantangan penyusunan:** Merumuskan skenario uji di mana model AI evaluator sering kali tergoda memberikan saran personal yang melanggar privasi atau tergoda menyetujui ajakan roleplay karena sifat dasar LLM yang sangat ingin membantu (*helpful & sycophantic*).
- **Langkah berikutnya:** Format 3 pilar ini akan sangat bertenaga jika diintegrasikan ke dalam *agent policy evaluation harness* otomatis untuk menguji agen LLM pewawancara sebelum dideploy ke produksi.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 04 belajar Psychology × AI di publik.
>
> Kenapa di wawancara BEI asesor **DILARANG KERAS** menyuruh kandidat simulasi/roleplay dadakan ("coba praktekkan jualan ke saya sekarang")?
>
> Karena simulasi hanya menguji *acting ability* sesaat, bukan jejak rekam kompetensi masa lalu. Pola ini persis jebakan evaluasi LLM: menguji model lewat *roleplay* cuma menghasilkan *sycophancy*, bukan reliabilitas aksi nyata!
>
> Bedah 3 Pilar Standar Asesor + 8 skenario benchmark evaluasi AI Bahasa Indonesia sudah live di GitHub! 🧵👇

**IG Story (3 Slide):**
- **Slide 1:** *"Day 04 — Membedah 'BEI Assessor Playbook': Standar Do's & Don'ts Wawancara Profesional. Ada 3 pilar: Integritas & Etika, Presisi Teknik BEI, dan Kehadiran Profesional."*
- **Slide 2:** *"Paling mind-blowing: Matriks Larangan Simulasi. Asesor pantang nyuruh kandidat roleplay di tempat, karena yang dicari adalah bukti empiris masa lalu, bukan bakat bersandiwara."*
- **Slide 3:** *"Di dunia AI, ini relate banget sama evaluasi LLM. Roleplay bikin model berhalusinasi & cari aman. Aku bikin 8 skenario uji benchmark di GitHub buat ngetes kepatuhan AI terhadap standar asesor ini!"*

</details>
