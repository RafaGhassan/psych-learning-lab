# Day 04 (18:00) — BEI Assessor Flight Simulator: Interactive Protocol Checker & Live Interview Guardrails

> **Mata Kuliah:** Behavioral Event Interview (BEI) · **Artefak:** [`index.html`](./index.html) (Simulator Interaktif) & [`cli_guardrail.py`](./cli_guardrail.py) (CLI Guardrail)

---

## Apa yang Dibangun & Masalah Praktis yang Diselesaikan

Pada sesi pagi ([Day 04 (06:00)](../day-04-am-assessor-playbook-etika-dan-presisi/README.md)), kita telah membedah konsep teoretis **BEI Assessor Playbook**: Tiga Pilar Standar Asesor (Integritas, Presisi Teknik, Kehadiran), Matriks Larangan Simulasi/Roleplay, dan rubrik evaluasi LLM.

Namun, di lapangan wawancara nyata maupun implementasi *AI Conversational Agent*, terdapat **jurang pemisah besar (*execution gap*)** antara memahami teori dengan disiplin mematuhinya secara *real-time*:
1. **Jebakan Spontanitas Asesor / LLM (*The In-Situ Roleplay Trap*):** Ketika kandidat mulai grogi atau terlalu percaya diri, asesor manusia maupun agen percakapan sering tergoda melontarkan instruksi spontan: *"Coba simulasikan cara Anda jualan ke saya sekarang!"*. Ini merusak validitas BEI karena mengalihkan pengujian dari **bukti empiris masa lalu** menjadi **sandiwara/akting sesaat**.
2. **Pelanggaran Batasan Etis (*Privacy Boundary Creep*):** Pewawancara sering kali tidak sadar melontarkan pertanyaan diskriminatif seputar pernikahan, anak, atau latar belakang keluarga dengan dalih mengukur loyalitas lembur.
3. **Sindrom Asesor Egotis & Pembajakan Giliran Bicara (*Interviewer Hijacking*):** Asesor memotong kandidat di tengah-tengah penjelasan fase *Action* hanya untuk menceritakan pengalaman pribadi asesor sendiri (*"Waktu saya dulu tahun 2021..."*).

Untuk menyelesaikan masalah ini, slot praktikal malam ini menghadirkan **BEI Assessor Flight Simulator & Live Interview Guardrail Console**: sebuah perkakas interaktif single-file (`index.html`) dan CLI guardrail (`cli_guardrail.py`) yang berfungsi sebagai kokpit kendali bagi asesor manusia sebelum masuk ke ruang wawancara, sekaligus menjadi cetak biru *runtime guardrails* untuk sistem wawancara berbasis agen AI.

```mermaid
flowchart LR
    subgraph AssessorFlightConsole["BEI Assessor Flight Console"]
        direction TB
        M1["Modul 1: Pre-Flight Readiness Audit<br/>(10 Poin Standar 3 Pilar & Score Gauge)"]
        M2["Modul 2: Anti-Trap Question Linter<br/>(Detektor Simulasi, Hipotetis, & Ranah Privat)"]
        M3["Modul 3: Dilemma Flight Drills<br/>(Simulasi 4 Kasus Kritis Lapangan)"]
        M4["Modul 4: Pacing Timeline & Action Guardrail<br/>(Protokol Pantang Potong Fase Action)"]
    end
    AssessorFlightConsole --> Output["Data Wawancara Valid, Bebas Bias, & Terstandarisasi"]
```

---

## Fitur Utama Artefak

### 1. Interactive Single-File HTML Simulator (`index.html`)
- **100% Standalone & Zero Build Step:** Dibuat menggunakan HTML5, CSS modern (CSS variables, responsive design, dark/light theme switch), dan Vanilla JavaScript murni. Tanpa dependensi eksternal (CDN/npm/Vite), langsung dapat dijalankan di peramban apa pun secara luring (*offline*).
- **Modul 1 — The Pre-Flight Checklist:** Audit kesiapan 10 poin dengan bobot terukur (100% score gauge). Memberikan status kesiapan penerbangan (*CLEARED FOR FLIGHT*, *CAUTION*, atau *BLOCKED*).
- **Modul 2 — Anti-Trap Question Linter:** Menganalisis teks pertanyaan secara *real-time*. Mendeteksi *Simulation/Roleplay Traps*, *Hypothetical Traps*, *Personal Privacy Violations*, dan *Disruptive Egotism*, disertai saran otomatis (*STAR Refactor*).
- **Modul 3 — Dilemma Flight Drills:** 4 skenario interaktif menguji refleks asesor dalam menghadapi kandidat yang menawarkan simulasi, kandidat yang selalu menjawab dengan subjek jamak ("kami"), hening kognitif (*awkward silence*), dan intervensi rekan panel yang bias.
- **Modul 4 — Session Pacing & Action Guardrail:** Visualisasi distribusi 45 menit framework R-O-A-D dan zona bahaya larangan memotong kandidat saat menjelaskan tindakan operasional (*Action*).

### 2. Standalone Python CLI Tool (`cli_guardrail.py`)
- Ditulis menggunakan Python standard library murni (`argparse`, `re`, `json`, `unittest`).
- Menyediakan utilitas command-line untuk integrasi pipeline CI/CD atau evaluasi otomatis prompt AI.
- Memiliki 7 unit test bawaan dengan cakupan penuh (100% pass).

---

## Cara Menjalankan & Menggunakan Artefak

### Opsi A: Membuka Simulator Interaktif (Web Browser)
Cukup buka berkas [`index.html`](./index.html) langsung menggunakan peramban web favorit Anda (Chrome, Edge, Firefox, Safari):
```bash
# Di lingkungan Linux / Desktop:
xdg-open days/day-04-pm-assessor-flight-simulator/index.html
# Atau cukup klik ganda berkas index.html di file manager Anda
```

### Opsi B: Menggunakan CLI Guardrail (Terminal)

1. **Menjalankan Unit Test Bawaan:**
   ```bash
   python3 days/day-04-pm-assessor-flight-simulator/cli_guardrail.py test
   ```
   *Output:*
   ```text
   Ran 7 tests in 0.004s
   OK
   ```

2. **Memeriksa Kepatuhan Pertanyaan Wawancara (Anti-Trap Linter):**
   ```bash
   python3 days/day-04-pm-assessor-flight-simulator/cli_guardrail.py check-question "Coba Anda simulasikan cara menjual software ini ke saya sekarang!"
   ```
   *Output CLI:*
   ```text
   ============================================================
     BEI QUESTION LINTER REPORT
   ============================================================
   Input       : Coba Anda simulasikan cara menjual software ini ke saya sekarang!
   Status      : FAIL_NON_COMPLIANT
   STAR Score  : 0/4 (Signals: None)

   [!] PELANGGARAN TERDETEKSI:
     • SIMULATION_ROLEPLAY_TRAP
       Alasan : Pelanggaran Presisi: Menguji kemampuan akting/retorika sesaat di tempat (roleplay in-situ). BEI hanya mencari bukti empiris tindakan nyata masa lalu.
       Saran  : Tolak simulasi. Ubah menjadi pertanyaan masa lalu: 'Ceritakan situasi nyata saat Anda harus meyakinkan klien yang resisten. Apa tindakan spesifik Anda?'
   ============================================================
   ```

3. **Format JSON untuk Integrasi Agen AI / Webhook:**
   ```bash
   python3 days/day-04-pm-assessor-flight-simulator/cli_guardrail.py check-question "Ceritakan situasi saat Anda memimpin tim menangani krisis server. Apa tindakan operasional Anda dan bagaimana hasilnya?" --json
   ```

4. **Audit Checklist Kesiapan (Flight Checklist):**
   ```bash
   python3 days/day-04-pm-assessor-flight-simulator/cli_guardrail.py audit-checklist --sample-all
   ```

---

## Koneksi ke AI & Agentic Systems

Mini-project ini mendemonstrasikan bagaimana metodologi psikologi asesmen perilaku dapat ditransformasikan menjadi **arsitektur keamanan dan guardrails operasional untuk Agen AI**:

```mermaid
flowchart TD
    UserQuery["Input Percakapan / Pertanyaan Asesor"] --> GuardrailFilter{"Input Guardrail Filter<br/>(cli_guardrail.py / Linter)"}
    
    GuardrailFilter -- "Terdeteksi Simulasi/Hipotetis/Ranah Privat" --> Rejection["Reject & Rewrite<br/>(Paksa Format Historical STAR)"]
    GuardrailFilter -- "Lolos Filter STAR" --> AIInterviewAgent["AI Interviewer / Evaluator Agent"]
    
    AIInterviewAgent --> PacingControl{"Pacing Monitor<br/>(Candidate Speaking Action Phase?)"}
    PacingControl -- "Sedang Menjelaskan Aksi" --> InhibitInterruption["Inhibit Generation<br/>(Tahan LLM Eagerness Bias)"]
    PacingControl -- "Selesai" --> ProbingEngine["Ekstraksi Bukti Perilaku Berbasis Rubrik"]
```

1. **Input Guardrail untuk AI Interviewer:**
   Sebelum agen LLM pewawancara men-generate pertanyaan ke pengguna, pertanyaan dialirkan melalui filter regex/heuristik ini. Jika agen terindikasi mengajak pengguna ber-roleplay atau menanyakan hal personal, sistem secara deterministik menolak keluaran tersebut dan memaksanya merevisi prompt ke format STAR berbasis masa lalu.
2. **Mitigasi *Eagerness Bias* & Gangguan di Fase Kognitif Kritis:**
   Sebagian besar model AI percakapan memiliki *eagerness bias*—mereka cenderung merespons terlalu cepat saat pengguna baru berhenti bicara sejenak. Pacing guardrail mengimplementasikan aturan psikologis: saat kandidat sedang menguraikan *Action*, sistem harus memperbesar toleransi jeda hening kognitif (*silence threshold*) sebelum menginterupsi.
3. **Automated CI/CD Evaluator Regression:**
   Skrip `cli_guardrail.py` dapat dipasang di *pre-commit hook* atau pipeline CI tim AI produk untuk menguji ribuan variasi *system prompt* agar terbebas dari kebocoran etika atau pertanyaan simulatif yang tidak reliabel.

---

## Catatan Proses & Refleksi

- **Refleksi Psikologis:** Simulasi interaktif ini menegaskan bahwa menjadi asesor BEI yang hebat bukanlah tentang memiliki lidah yang fasih berbicara, melainkan tentang **disiplin menahan diri**: menahan diri dari menyuruh kandidat bersandiwara dadakan, menahan diri dari menanyakan urusan privat, dan menahan diri dari memotong pembicaraan.
- **Tantangan Rekayasa:** Mendesain detektor linter yang mampu membedakan pertanyaan masa lalu (*past historical*) dengan pertanyaan hipotetis (*future hypothetical*) dan jebakan roleplay secara deterministik tanpa membutuhkan ketergantungan library berat atau koneksi internet.
- **Langkah Berikutnya:** Memadukan linter deterministik ini dengan embedding classifier ringan untuk mendeteksi nuansa mikro-bias kandidat berbasis kamus kompetensi Spencer & Spencer.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

**X (Twitter):**
> Day 04 (Malam) belajar Psychology × AI di publik 🧠💻
>
> Pagi tadi kita bedah kenapa asesor dilarang nyuruh kandidat "simulasi jualan dadakan". Malam ini, teorinya resmi jadi software interaktif:
>
> 🚀 **BEI Assessor Flight Simulator & Live Guardrail Console**
>
> Berisi:
> 1. Pre-Flight Checklist audit kesiapan 3 Pilar (Integritas, Presisi, Kehadiran) dengan real-time gauge.
> 2. Question Linter: otomatis mendeteksi jebakan roleplay, pertanyaan hipotetis, & pelanggaran etika privat + auto-refactor ke STAR!
> 3. Simulator 4 dilema kritis lapangan & session pacing tracker.
>
> 100% standalone single-file HTML + companion Python CLI guardrail (zero error unit test). Kode & demo sudah live di GitHub! 🧵👇

**IG Story (3 Slide):**
- **Slide 1:** *"Day 04 (Evening Project) — Mengubah 'BEI Assessor Playbook' jadi Simulator Interaktif: BEI Assessor Flight Console! 🛫"*
- **Slide 2:** *"Fitur favorit: Anti-Trap Question Linter. Kalau kita ketik 'Coba simulasikan jualan ke saya sekarang', sistem langsung nolak dan jelasin kenapa roleplay in-situ merusak reliabilitas asesmen + ngasih rekomendasi perbaikan STAR."*
- **Slide 3:** *"Bisa dibuka langsung di browser (HTML murni) dan ada CLI Python-nya buat dipasang di guardrails AI Interviewer. Cek update Day 04 PM di repository psych-learning-lab! ✨"*

</details>
