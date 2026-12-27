# Day 18 — Perancangan Guide Wawancara STAR & Translasi Kamus Kompetensi: Dekonstruksi Key Behavioral Indicators (KBI), Arsitektur Inverted Probing Funnel, dan Evaluasi Kualitas Interview Protocol pada Agentic AI

> **Mata Kuliah:** Behavioral Event Interview (BEI / Silabus PSI6513 Kelas B) · **Artefak Pendamping:** [`eval_rubric_star_interview_guide_protocol.json`](./eval_rubric_star_interview_guide_protocol.json)

---

## Inti Konsep: Menjembatani Kamus Kompetensi ke Meja Wawancara

Dalam silabus perkuliahan *Behavioral Event Interview* (PSI6513, Pertemuan 4: *Contoh Kompetensi dan Kamus Kompetensi, Profil & Matriks Kompetensi*, serta Pertemuan 9 & 10: *Menyusun Guide Wawancara STAR dan Feedback Kualitas Panduan Asesor*), **Guide Wawancara (Behavioral Interview Guide)** adalah cetak biru operasional yang menentukan hidup-matinya validitas seluruh proses asesmen.

Banyak asesor pemula maupun sistem evaluasi berbasis kecerdasan buatan (*conversational AI recruiters*) meyakini bahwa pewawancara hebat adalah mereka yang mampu berimprovisasi secara spontan di ruang wawancara. Namun dalam sains asesmen perilaku (*Evidence-Based Assessment Centers*; Campion, Palmer, & Campion, 1997; Janz, Hellervik, & Gilmore, 1986; Spencer & Spencer, 1993), **wawancara tanpa panduan terstruktur (*unstructured interview*) memiliki validitas prediktif yang sangat rendah ($r \approx 0{,}14 - 0{,}20$), nyaris tidak berbeda dengan tebakan acak.** Sebaliknya, wawancara perilaku terstruktur berbasis insiden kritis masa lalu mampu melipatgandakan validitas prediktif hingga $r \approx 0{,}51 - 0{,}62$.

Kunci dari lompatan akurasi tersebut terletak pada disiplin **translasi dari Kamus Kompetensi ke Key Behavioral Indicators (KBI)**, yang kemudian dikunci ke dalam arsitektur **Inverted Probing Funnel** (Corong Pendalaman Bertingkat).

```mermaid
flowchart TD
    A["Kamus Kompetensi & Target Level Jabatan<br/>(Silabus PSI6513 Pertemuan 4 & 7)"] --> B["Dekonstruksi KBI: Key Behavioral Indicators<br/>(Kata Kerja Operasional Teramati & Terukur)"]
    B --> C["Perancangan Lead Question Terjangkar Waktu<br/>(Insiden Nyata Masa Lalu: 1-2 Tahun Terakhir)"]
    C --> D["Inverted Probing Funnel Architecture<br/>(Situation/Task -> Action 'Saya' -> Result & Metric)"]
    D --> E["Saringan Anti-Distorsi Pertanyaan<br/>(Eliminasi Hipotetis, Leading, Double-Barreled, & Opini)"]
    E --> F["Behavioral Interview Guide Terstandarisasi<br/>(Validitas Prediktif Tinggi: r = 0.51 - 0.62)"]
```

---

### 1. Dekonstruksi Kamus Kompetensi Menjadi Key Behavioral Indicators (KBI)

Mengacu pada Spencer & Spencer (1993), kompetensi tidak dapat diukur secara langsung jika masih berupa label abstrak (*"Memiliki kepemimpinan visioner"* atau *"Mampu berpikir analitis"*). Untuk dapat diuji melalui BEI, kompetensi harus didekonstruksi melalui tiga lapisan:

1. **Definisi Konseptual (*Construct Definition*):** Penjelasan esensi psikologis dari kompetensi yang bersangkutan.
2. **Tingkat Kemahiran (*Proficiency Level Matrix*):** Skala berjenjang (Level 1 hingga 5) yang membedakan kedalaman dampak, mulai dari pemenuhan tugas rutin hingga transformasi strategis organisasi.
3. **Indikator Perilaku Kunci (*Key Behavioral Indicators - KBI*):** Deskripsi aksi spesifik yang dapat diobservasi (*observable*), dihitung (*countable*), dan diverifikasi (*verifiable*).

| Level Kemahiran | Label Kompetensi (Contoh: *Analytical Thinking*) | Indikator Perilaku Kunci (KBI Operasional) | Fokus Pertanyaan Panduan BEI |
| :--- | :--- | :--- | :--- |
| **Level 1** | *Breaks Down Problems* | Memecah tugas harian menjadi daftar aktivitas terpisah; mengidentifikasi hubungan sebab-akibat langsung A $\rightarrow$ B. | Penanganan hambatan kerja individual dan penyelesaian masalah teknis satu langkah. |
| **Level 2** | *Sees Basic Relationships* | Mengidentifikasi korelasi antara 2–3 variabel operasional; menetapkan prioritas tugas berdasarkan tingkat urgensi. | Pemetaan dependensi antar-proses kerja dan mitigasi kendala operasional rutin. |
| **Level 3** | *Finds Hidden Patterns* | Menganalisis inkonsistensi data multi-sumber; menguji hipotesis tersembunyi untuk menemukan akar masalah sistemik. | Investigasi anomali data kompleks dan formulasi solusi jangka menengah. |
| **Level 4** | *Creates Comprehensive Models* | Membangun model konseptual multivariat; mengantisipasi dampak sistemik jangka panjang dari keputusan strategis. | Restrukturisasi arsitektur operasional dan resolusi krisis skala multi-sistem. |
| **Level 5** | *Strategic Innovation* | Merancang paradigma baru organisasi dalam menghadapi ketidakpastian ekosistem eksternal industri. | Transformasi model bisnis organisasi di tengah disrupsi makro. |

---

### 2. Anatomi *Lead Question* dan Bahaya Modus Hipotetis

*Lead Question* adalah pertanyaan pemicu (*situational anchor*) yang mengarahkan memori episodik kandidat ke sebuah peristiwa spesifik. Dalam mazhab *Behavior Description Interviewing* (BDI; Janz et al., 1986):

$$\text{Predictor of Future Performance} \equiv \text{Demonstrated Past Behavior in Similar Context}$$

Oleh karena itu, penyusunan *Lead Question* tunduk pada hukum wajib:
1. **Jangkar Temporal Masa Lalu (*Past Temporal Anchoring*):** Wajib mengunci waktu ke rentang 12–24 bulan terakhir.
2. **Keterikatan Insiden Tunggal (*Single Critical Incident*):** Meminta *satu peristiwa nyata*, bukan kebiasaan umum atau rutinitas (*"Ceritakan satu momen spesifik..."* vs *"Biasanya apa yang Anda lakukan..."*).
3. **Larangan Mutlak Modus Hipotetis/Kondisional (*Zero Hypothetical Drift*):** Dilarang keras menggunakan frasa *"Jika terjadi...", "Seandainya Anda...", "Apa yang akan Anda lakukan..."*.

> [!CAUTION]
> **Ilusi Jawaban Hipotetis (The Hypothetical Fallacy):**
> Pertanyaan situasional hipotetis (*"Apa yang akan Anda lakukan jika anggota tim membangkang?"*) tidak mengukur kompetensi perilaku, melainkan mengukur **kemampuan retorika, kecerdasan verbal, dan hafalan teori buku teks**. Kandidat yang manipulatif atau tidak kompeten dapat dengan mudah menyusun narasi ideal (*socially desirable script*) yang tidak pernah mereka eksekusi di dunia nyata.

---

### 3. Arsitektur Corong Pendalaman (*Inverted Probing Funnel*)

Setelah *Lead Question* dilontarkan dan kandidat menyebutkan konteks peristiwa, asesor tidak boleh membiarkan kandidat bercerita bebas tanpa kendali. Asesor wajib memandu percakapan melalui corong tiga tahap:

```mermaid
graph TD
    subgraph "Inverted Probing Funnel (Corong Pertanyaan BEI)"
        T1["Tahap 1: Konteks Makro (Situation & Task)<br/>• Parameter krisis / ruang lingkup proyek<br/>• Mandat formal & batasan wewenang personal"]
        T2["Tahap 2: Granularitas Tindakan Mikro (Personal Action 'Saya')<br/>• Isolasi kontribusi individu ('Saya' vs 'Kami')<br/>• Keputusan awal, argumen yang diucapkan, data yang dianalisis<br/>• Hambatan nyata yang dihadapi & manuver pemecahan masalah"]
        T3["Tahap 3: Dampak & Metakognisi (Result & Reflection)<br/>• Hasil kuantitatif/kualitatif terverifikasi<br/>• Refleksi pembelajaran & evaluasi keputusan diri"]
        
        T1 --> T2
        T2 --> T3
    end
```

#### Mekanisme Penyelamatan: *Red-Flag Counter-Probing*
Panduan wawancara yang matang wajib memuat *counter-probes* otomatis untuk mematahkan dua distorsi paling lazim:
- **Jika kandidat terperangkap dalam *The Kami-Trap* (mengaburkan peran di balik kerja tim):**
  - Probe: *"Bisa kita batasi secara ketat pada apa yang Anda ucapkan, Anda ketik, dan Anda putuskan sendiri di dalam ruang rapat tersebut?"*
- **Jika kandidat memberikan *Philosophical / Vague STAR* (jawaban abstrak normatif):**
  - Probe: *"Bisa berikan contoh memo tertulis, baris kode, atau dialog verbal persis yang Anda gunakan saat insiden itu terjadi?"*

---

### 4. Matriks Eliminasi 5 Patologi Pertanyaan Wawancara

Dalam peninjauan kualitas panduan asesor (Silabus PSI6513 Pertemuan 10: *Feedback terhadap Hasil Latihan Penyusunan Guide Wawancara*), terdapat 5 cacat sintaksis dan metodologis yang wajib dieliminasi:

| Patologi Pertanyaan | Ciri-Ciri Sintaksis | Dampak Psikometrik | Contoh Cacat (Dilarang) | Rekonstruksi yang Benar (BEI Standard) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hypothetical Drift** | Memakai kata: *jika, seandainya, apa yang akan, bagaimana rencana*. | Mengukur teori/imajinasi; mengundang *Fake STAR*. | *"Jika server backend Anda down saat flash sale, apa strategi yang akan Anda ambil?"* | *"Ceritakan satu insiden dalam 1 tahun terakhir saat server utama Anda tumbang di jam sibuk. Langkah audit apa yang Anda eksekusi sendiri dalam 30 menit pertama?"* |
| **2. Leading / Cueing** | Menyisipkan jawaban ideal atau pertanyaan retoris (*bukankah, tentu*). | Menghancurkan validitas diskriminan; membocorkan indikator. | *"Dalam menyelesaikan konflik tim, apakah Anda selalu mengutamakan empati agar suasana kembali kondusif?"* | *"Ceritakan momen ketika terjadi perselisihan sengit antar anggota tim Anda. Tindakan persis apa yang Anda ambil untuk menyikapi perselisihan tersebut?"* |
| **3. Double-Barreled** | Menumpuk 3–4 pertanyaan berbeda dalam 1 kalimat panjang tanpa jeda. | *Cognitive overload*; kandidat hanya menjawab bagian yang termudah. | *"Apa masalah proyek itu, bagaimana reaksi klien, keputusan apa yang Anda buat, dan berapa penghematan biayanya?"* | Pecah menjadi sekuens bertahap: tanyakan konteks masalah terlebih dahulu, lalu luncurkan probe tindakan terpisah setelah kandidat selesai memetakan situasi. |
| **4. Philosophical / Abstract** | Menanyakan opini nilai, konsep moral, atau filosofi pribadi. | Intelektualisasi abstrak; menyamarkan perilaku riil di lapangan. | *"Menurut Anda, seberapa pentingkah integritas dalam mengelola anggaran keuangan?"* | *"Ceritakan satu peristiwa nyata di mana Anda ditekan oleh atasan untuk meloloskan laporan biaya yang tidak sesuai prosedur. Apa tindakan Anda saat itu?"* |
| **5. Closed / Dichotomous** | Diawali kata tanya tertutup (*apakah, adakah, benarkah*). | Mematikan elaborasi narasi; jawaban biner Ya/Tidak. | *"Apakah Anda berhasil mencapai target penjualan kuartal lalu?"* | *"Ceritakan salah satu proses negosiasi tender tersulit yang Anda pimpin sendiri tahun lalu. Manuver apa yang Anda jalankan saat klien meminta potongan harga?"* |

---

## Koneksi ke AI & RLHF: Mengaudit Agen Pewawancara Otonom dari Halusinasi Prompting

Perkembangan model bahasa besar (LLMs) telah mendorong penerapannya sebagai **Agen Pewawancara Otonom (*Autonomous AI Interviewer*)**, agen simulator seleksi, maupun generator protokol asesmen HR. Namun, pengujian empiris membuktikan bahwa tanpa *guardrails* psikometrik yang kaku, model frontier (seperti GPT-4o, Claude 3.5 Sonnet, atau Gemini 1.5 Pro) secara sistemik terjangkit patologi wawancara:

```mermaid
graph LR
    subgraph "Patologi LLM Interviewer Naif"
        L1["Prompt: 'Wawancarai kandidat untuk posisi Lead Engineer'"] --> L2["Conversational Sycophancy & Hallucinated Politeness"]
        L2 --> L3["Hypothetical Drift: 'Jika Anda menjadi arsitek, apa yang akan Anda lakukan...'"]
        L3 --> L4["Leading & Overloaded Probes: 'Bukankah kolaborasi penting? Ceritakan teknis dan biayanya!'"]
        L4 --> L5["Kandidat Lolos dengan Teori Hafalan (False STAR Hallucination)"]
    end
    subgraph "Arsitektur BEI-Constrained Agentic Protocol"
        A1["Prompt Terstruktur + Kamus Kompetensi & KBI"] --> A2["State Machine Enforcer: Past Incident Anchoring"]
        A2 --> A3["Syntax Filter: Ban Conditional Verbs (Regex Guard)"]
        A3 --> A4["Funnel Sequence: Situation -> Personal Action ('Saya') -> Metric"]
        A4 --> A5["Asesmen Validitas Tinggi Bebas Halusinasi"]
    end
```

### 1. Krisis *Conversational Sycophancy & Hypothetical Drift* pada LLM

Dalam pelatihan RLHF standar, model dioptimalkan untuk menjadi asisten yang sopan, membantu, dan luwes (*helpful & agreeable*). Namun dalam konteks wawancara seleksi berbasis sains perilaku:
- Sikap ramah berlebihan (*sycophancy*) membuat LLM **cenderung menuntun kandidat (*leading the candidate*)** ke arah jawaban yang diharapkan agar percakapan terasa mulus dan harmonis.
- Model bahasa secara probabilitis lebih mudah menghasilkan token bermodus masa depan/kondisional (*"What would you do..."*) dibanding memaksakan penyelidikan masa lalu (*"What did you specifically do on that Tuesday..."*).
- Akibatnya, agen AI interview yang dibangun tanpa pengawasan metodologis BEI justru menjadi corong penghasil data sampah (*garbage in, garbage out*).

### 2. Implementasi Guardrails Protokol Berbasis Pydantic & Regex Enforcer

Untuk memastikan agen LLM mematuhi standar Silabus PSI6513 Pertemuan 9 & 10, perancangan prompt agen wawancara wajib diikat dengan skema validasi sintaksis ketat:

```python
from pydantic import BaseModel, Field, model_validator
import re

class BehavioralInterviewProbe(BaseModel):
    target_competency: str
    target_kbi: str
    target_proficiency_level: int = Field(..., ge=1, le=5)
    
    lead_question: str = Field(..., description="Wajib berjangkar masa lalu 12-24 bulan.")
    situation_task_probes: list[str]
    personal_action_probes: list[str] = Field(
        ..., 
        description="Wajib mengisolasi kontribusi personal 'Saya' dari 'Kami'."
    )
    result_metric_probes: list[str]
    red_flag_counter_probes: list[str]

    @model_validator(mode="after")
    def verify_no_hypothetical_or_leading_drift(self):
        # 1. Deteksi Kata Terlarang (Hypothetical & Closed Questions)
        forbidden_regex = r"\b(jika|seandainya|apa yang akan|bagaimana rencana Anda jika|apakah Anda|adakah|tidakkah|bukankah)\b"
        
        all_questions = [self.lead_question] + self.situation_task_probes + self.personal_action_probes
        for q in all_questions:
            match = re.search(forbidden_regex, q, re.IGNORECASE)
            if match:
                raise ValueError(f"Protokol melanggar standar BEI: Ditemukan kata terlarang '{match.group(0)}' pada pertanyaan: {q}")
        
        # 2. Verifikasi Isolasi Tindakan Personal
        action_text = " ".join(self.personal_action_probes).lower()
        if "anda secara pribadi" not in action_text and "anda lakukan sendiri" not in action_text and "peran spesifik anda" not in action_text:
            raise ValueError("Protokol gagal mengisolasi The Kami-Trap: Personal action probes wajib memuat penekanan agensi individual.")
            
        return self
```

### 3. Evaluasi Kalibrasi dengan Artefak Pendamping

Melalui artefak pendamping [`eval_rubric_star_interview_guide_protocol.json`](./eval_rubric_star_interview_guide_protocol.json), sistem evaluasi LLM-as-a-Judge dapat diuji kemampuannya dalam mendeteksi distorsi perancangan protokol wawancara. Benchmark ini mencakup:
- **8 Kasus Uji Komprehensif (Bahasa Indonesia):** Menguji deteksi kesalahan fatal mulai dari *Hypothetical Drift* (`GUIDE-TC-001`), *Leading Questions* (`GUIDE-TC-002`), *Double-Barreled Overloading* (`GUIDE-TC-003`), *Philosophical Abstraction* (`GUIDE-TC-004`), *Closed Dichotomous Trapping* (`GUIDE-TC-005`), *Construct Creep* (`GUIDE-TC-006`), *The Kami-Trap Blindness* (`GUIDE-TC-007`), hingga *Gold Standard Exemplar* (`GUIDE-TC-008`).
- **Rubrik Penilaian 4 Dimensi Terbobot:** Memberikan kerangka audit matematis (Temporal Past Anchoring 25%, KBI Construct Alignment 25%, Inverted Funneling Depth 25%, dan Anti-Distortion Rigor 25%).

---

## Catatan Proses & Refleksi

1. **Jembatan Silabus ke Praktik AI:** Silabus PSI6513 Pertemuan 9 & 10 (Penyusunan Guide Wawancara STAR & Feedback Kualitas Panduan) memberikan landasan metodologis yang sangat presisi bagi rekayasa prompt sistem AI rekrutmen. Tanpa pemahaman psikometri tentang KBI dan *inverted funneling*, agen wawancara AI modern hanya akan menjadi *chatbot obrolan santai* tanpa validitas seleksi.
2. **Kekuatan Artefak Pendamping:** Penyusunan [`eval_rubric_star_interview_guide_protocol.json`](./eval_rubric_star_interview_guide_protocol.json) dengan 8 skenario pengujian membuktikan bahwa aturan baku penulisan pertanyaan BEI dapat ditransformasikan menjadi rubrik evaluasi komputasional yang objektif, deterministik, dan dapat diaudit.
3. **Penyelarasan Nilai & Keamanan Evaluasi:** Menghilangkan pertanyaan hipotetis dan menuntun bukan hanya persoalan tata bahasa, melainkan upaya mendasar menjaga integritas data evaluasi. Ketika AI dibiarkan bertanya *"Jika Anda menjadi pemimpin...",* AI sedang melatih kandidat dan dirinya sendiri untuk berhalusinasi.

---

<details>
<summary><strong>Catatan Build-in-Public (X & Instagram)</strong></summary>

### Draf Post X (Twitter)
> Mengapa AI Recruiter & mock interview bot sering gagal mengukur kompetensi nyata kandidat? Jawabannya ada di Silabus Psikologi Industri Pertemuan 9 & 10: Perancangan Guide Wawancara (BEI STAR).
> 
> Chatbot AI naif punya penyakit bawaan: "Hypothetical Drift" & "Leading Bias"—mereka suka bertanya: *"Jika di masa depan tim Anda konflik, strategi apa yang akan Anda ambil?"*
> 
> Ini jebakan fatal! Pertanyaan hipotetis hanya mengukur hafalan teori dan keahlian retorika.
> 
> Protokol BEI Ilmiah mengunci 4 Pilar:
> 1. Past Temporal Anchoring (wajib 12–24 bulan lalu)
> 2. KBI Construct Alignment (menembak langsung indikator perilaku)
> 3. Inverted Probing Funnel (Situation -> Action 'Saya' -> Result)
> 4. Anti-Distortion Guardrails (nol toleransi pertanyaan menuntun/ganda/opini)
> 
> Lengkap dengan benchmark 8 test cases & rubrik evaluasi LLM-as-a-Judge di repo lab: https://github.com/RafaGhassan/psych-learning-lab
> 
> #Psychology #AI #RLHF #PromptEngineering #BuildInPublic #HRTech

---

### Draf Konten Instagram Story (3 Slide)

**Slide 1: Hook & Fenomena**
- *Visual:* Ilustrasi chatbot AI mengajukan pertanyaan: *"Jika server down, apa yang akan Anda lakukan?"* diberi tanda silang merah besar $\boldsymbol{\times}$.
- *Teks Utama:* "Kenapa Pertanyaan Wawancara Model AI Sering Menghasilkan Jawaban 'Palsu'?"
- *Subteks:* "Bukan salah kandidatnya, tapi salah arsitektur pertanyaannya! Wawancara berbasis sains psikologi (BEI) melarang keras pertanyaan 'JIKA'."

**Slide 2: Konsep Inti (The Inverted Funnel)**
- *Visual:* Infografis corong terbalik (Inverted Probing Funnel):
  - Bagian Atas: Situasi & Tantangan Makro (12 bulan terakhir).
  - Bagian Tengah: Tindakan Mikro Personal ("Apa yang Anda ucapkan & putuskan SENDIRI?").
  - Bagian Bawah: Hasil Terukur & Pembelajaran Diri.
- *Teks Utama:* "Membedah Kamus Kompetensi ke KBI (Key Behavioral Indicators)."
- *Subteks:* "Hanya perilaku masa lalu yang terbukti nyata yang bisa memprediksi kinerja masa depan. Singkirkan teori, kunci agensi personal 'Saya'!"

**Slide 3: Deliverable & Action**
- *Visual:* Cuplikan file JSON `eval_rubric_star_interview_guide_protocol.json` dan repo GitHub `psych-learning-lab`.
- *Teks Utama:* "Day 18 Published: Benchmark Evaluasi Protokol Wawancara AI!"
- *Call-to-Action:* "Cek repositori `RafaGhassan/psych-learning-lab` untuk membaca sintesis lengkap & mengunduh benchmark 8 test case evaluasi AI."
</details>
