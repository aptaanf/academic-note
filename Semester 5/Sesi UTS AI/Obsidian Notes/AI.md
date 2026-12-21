---
title: "Kecerdasan Buatan (Artificial Intelligence) - KOM321"
date: 2026-10-09
tags:
  - course/kecerdasan-buatan
  - type/academic-note
aliases:
  - "Kecerdasan Buatan"
  - "Artificial Intelligence"
  - "KOM321"
  - "AI"
source: "Stuart Russell & Peter Norvig, Artificial Intelligence: A Modern Approach (AIMA, 3rd/4th Edition); Slide Kuliah KOM321 IPB University"
---

# **📘 Kecerdasan Buatan (Artificial Intelligence) — KOM321**

> [!abstract] Ikhtisar Mata Kuliah
> Dokumen basis pengetahuan komprehensif mata kuliah **Kecerdasan Buatan (KOM321)** Departemen Ilmu Komputer IPB University. Catatan ini mengintegrasikan seluruh materi perkuliahan secara berkesinambungan—merentang dari ontologi dasar dan matriks empat kuadran AI, arsitektur agen dan lingkungan, teknik penelusuran (*uninformed* & *informed search*), pencarian adversarial & CSP, representasi pengetahuan dan inferensi logika proposisi hingga predikat orde pertama, metode pembelajaran mesin statistik, hingga jaringan saraf tiruan mendalam (*deep learning*) dan etika kecerdasan buatan.

---

## **📑 Navigasi Modul Perkuliahan**

- [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to AI)]]
- [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents (Agen Cerdas)]]
- [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran (Uninformed / Blind Search)]]
- [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing (Informed Search)]]
- [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]]
- [[# Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)]]
- [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- [[P8_Inference_Logika_Proposisi_dan_First_Order_Logic|P8: Inference (Logika Proposisi & First-Order Logic)]]
- [[P9_Pengklasifikasi_Naive_Bayes|P9: Pengklasifikasi Naïve Bayes]]
- [[P11_Jaringan_Bayesian|P11: Jaringan Bayesian (Bayesian Network)]]
- [[P12_Pembelajaran_dari_Observasi_dan_Pohon_Keputusan|P12: Pembelajaran dari Observasi & Pohon Keputusan (Decision Tree)]]

---

# **📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 01** membedah fondasi ontologis, sejarah evolusi, dan paradigma multidimensi **Kecerdasan Buatan (*Artificial Intelligence - AI*)** merujuk pada standar kanonikal **Stuart Russell & Peter Norvig (*AIMA*)**. Pembahasan memetakan spektrum definisi AI ke dalam **Matriks Empat Kuadran** berdasarkan sumbu proses penalaran internal (*thinking*) vs perilaku tampak eksternal (*acting*), serta tolok ukur manusiawi (*human performance*) vs rasionalitas ideal (*rationality*). Modul ini menelusuri metodologi pemodelan kognitif, uji Turing (*Turing Test*), silogisme logika Aristoteles (*Laws of Thought*), hingga paradigma **Agen Rasional (*Rational Agents*)** sebagai pilar utama rekayasa AI modern. Selanjutnya, dikaji pergeseran historis dari representasi logika simbolik (pra-1995) menuju model statistik probabilistik (pasca-2000), tonggak kemenangan komputasi atas manusia (*Deep Blue* 1997 dan *AlphaGo* 2017), revolusi *Generative AI* dan LLM kontemporer, serta lanskap mendesak tata kelola **Etika AI** (bias, privasi, dampak lingkungan) lintas pemangku kepentingan global.

---

## 📑 Daftar Isi

- [[#1. Hakikat, Definisi, dan Ruang Lingkup Kecerdasan Buatan|1. Hakikat, Definisi, dan Ruang Lingkup Kecerdasan Buatan]]
  - [[#1.1 Ontologi dan Spektrum Definisi Klasik AI|1.1 Ontologi dan Spektrum Definisi Klasik AI]]
  - [[#1.2 Matriks Empat Kuadran Pendekatan AI (Russell & Norvig)|1.2 Matriks Empat Kuadran Pendekatan AI (Russell & Norvig)]]
  - [[#Kuis Interaktif Subbab 1: Hakikat, Definisi, dan Ruang Lingkup AI|Kuis Interaktif Subbab 1]]
- [[#2. Eksplorasi Empat Paradigma Pendekatan AI|2. Eksplorasi Empat Paradigma Pendekatan AI]]
  - [[#2.1 Berpikir Seperti Manusia (Thinking Humanly: Cognitive Modeling)|2.1 Berpikir Seperti Manusia (Thinking Humanly: Cognitive Modeling)]]
  - [[#2.2 Bertindak Seperti Manusia (Acting Humanly: The Turing Test)|2.2 Bertindak Seperti Manusia (Acting Humanly: The Turing Test)]]
  - [[#2.3 Berpikir Rasional (Thinking Rationally: Laws of Thought)|2.3 Berpikir Rasional (Thinking Rationally: Laws of Thought)]]
  - [[#2.4 Bertindak Rasional (Acting Rationally: Rational Agents)|2.4 Bertindak Rasional (Acting Rationally: Rational Agents)]]
  - [[#Kuis Interaktif Subbab 2: Empat Paradigma Pendekatan AI|Kuis Interaktif Subbab 2]]
- [[#3. Evolusi Pendekatan dan Tonggak Pencapaian Historis AI|3. Evolusi Pendekatan dan Tonggak Pencapaian Historis AI]]
  - [[#3.1 Transisi Paradigma: Representasi Logika vs Model Statistik|3.1 Transisi Paradigma: Representasi Logika vs Model Statistik]]
  - [[#3.2 Tonggak Prestasi AI: Deep Blue, AlphaGo, dan Budaya Populer|3.2 Tonggak Prestasi AI: Deep Blue, AlphaGo, dan Budaya Populer]]
  - [[#Kuis Interaktif Subbab 3: Evolusi Pendekatan dan Tonggak Pencapaian Historis AI|Kuis Interaktif Subbab 3]]
- [[#4. Tren Kontemporer: Generative AI dan Model Fondasi|4. Tren Kontemporer: Generative AI dan Model Fondasi]]
  - [[#4.1 Disrupsi Generative AI: Large Language Models (LLM) dan Multimodal|4.1 Disrupsi Generative AI: Large Language Models (LLM) dan Multimodal]]
  - [[#4.2 Pemetaan Dua Belas Tren Utama AI dan Machine Learning (2023)|4.2 Pemetaan Dua Belas Tren Utama AI dan Machine Learning (2023)]]
  - [[#Kuis Interaktif Subbab 4: Tren Kontemporer: Generative AI dan Model Fondasi|Kuis Interaktif Subbab 4]]
- [[#5. Etika Kecerdasan Buatan dan Tata Kelola Global (AI Ethics)|5. Etika Kecerdasan Buatan dan Tata Kelola Global (AI Ethics)]]
  - [[#5.1 Tiga Tantangan Etika Kritis: Bias Algoritma, Privasi, dan Jejak Lingkungan|5.1 Tiga Tantangan Etika Kritis: Bias Algoritma, Privasi, dan Jejak Lingkungan]]
  - [[#5.2 Kerangka Tata Kelola dan Lima Pemangku Kepentingan (Stakeholders)|5.2 Kerangka Tata Kelola dan Lima Pemangku Kepentingan (Stakeholders)]]
  - [[#Kuis Interaktif Subbab 5: Etika Kecerdasan Buatan dan Tata Kelola Global (AI Ethics)|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab|Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup|Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab|Ringkasan per Subbab]]
  - [[#Poin Kunci|Poin Kunci]]
  - [[#Matriks Perbandingan Empat Paradigma Kuadran AI|Matriks Perbandingan Empat Paradigma Kuadran AI]]
  - [[#Matriks Perbandingan Pendekatan Simbolik vs Statistik|Matriks Perbandingan Pendekatan Simbolik vs Statistik]]
  - [[#Kesimpulan Bab|Kesimpulan Bab]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|Evaluasi Akhir Bab: Soal Analisis Essay]]
- [[#Peta Konsep|Peta Konsep]]
- [[#🏷️ Tag & Link Terkait|🏷️ Tag & Link Terkait]]

---

## 1. Hakikat, Definisi, dan Ruang Lingkup Kecerdasan Buatan

### 1.1 Ontologi dan Spektrum Definisi Klasik AI

Kecerdasan Buatan (*Artificial Intelligence*) merupakan disiplin ilmu komputer yang berakar dari hasrat intelektual manusia selama ribuan tahun untuk memahami bagaimana pikiran manusia bekerja dan merekonstruksinya ke dalam entitas artifisial. 

> [!quote] Stuart Russell & Peter Norvig (AIMA, 2009)
> *"For thousands of years, we have tried to understand how we think and act... Survey regularly rank AI as one of the most interesting and fastest-growing fields, and it is generating over a trillion dollars a year in revenue. AI still has many openings for full-time masterminds."*

Para pelopor ilmu komputer mendefinisikan AI dari beragam sudut pandang epistemologis:

| Tokoh & Tahun | Rumusan Definisi Formal | Fokus Penekanan Konseptual |
| :--- | :--- | :--- |
| **Bellman (1978)** | *"Otomatisasi kegiatan yang dikaitkan dengan pemikiran manusia, seperti pengambilan keputusan (decision-making), pemecahan masalah (problem-solving), dan proses belajar (learning)..."* | Otomatisasi proses kognitif operasional manusia. |
| **Haugeland (1985)** | *"Sebuah upaya baru yang menarik untuk membuat komputer berpikir... mesin yang dilengkapi dengan akal pikiran (memiliki kemampuan berpikir), dalam arti sepenuhnya dan makna sesungguhnya."* | Pembuatan mesin yang memiliki akal pikiran sejati (*genuine mind*). |
| **Charniak & McDermott (1985)** | *"Sebuah studi tentang kemampuan mental melalui penggunaan model komputasi."* | Simulasi matematis atas kemampuan mental manusia. |
| **Kurzweil (1990)** | *"Seni menciptakan mesin yang dapat mengerjakan fungsi/tugas yang membutuhkan kecerdasan jika dilakukan oleh manusia."* | Fungsionalitas pragmatis dan eksekusi tugas-tugas cerdas. |
| **Schalkoff (1990)** | *"Sebuah bidang studi yang bertujuan untuk menjelaskan dan meniru perilaku cerdas dalam hal proses komputasi."* | Eksplanasi dan emulasi komputasional perilaku cerdas. |
| **Rich & Knight (1991)** | *"Sebuah studi tentang bagaimana membuat komputer melakukan sesuatu di mana, pada saat ini, manusia melakukannya dengan lebih baik."* | Komparasi batas kinerja komputasi mesin versus keunggulan manusia. |
| **Winston (1992)** | *"Studi komputasi yang memungkinkan terbentuknya persepsi, penalaran, dan tindakan."* | Triad fungsional: Persepsi $\to$ Penalaran $\to$ Aksi. |
| **Luger & Stubblefield (1993)** | *"Cabang dari Ilmu Komputer yang berkaitan dengan otomatisasi perilaku cerdas (intelligent behavior)."* | Rekayasa perangkat lunak untuk otomasi perilaku cerdas. |

---

### 1.2 Matriks Empat Kuadran Pendekatan AI (Russell & Norvig)

Untuk mengurai keragaman definisi di atas, Stuart Russell dan Peter Norvig memformulasikan **Matriks Empat Kuadran** yang mengklasifikasikan pendekatan AI ke dalam dua sumbu fundamental:
1. **Sumbu Vertikal (Proses Penalaran vs Perilaku Tampak):** Membedakan apakah sistem dinilai berdasarkan proses pemikiran internalnya (*Thinking*) atau tindakan fisik luarnya yang teramati (*Acting*).
2. **Sumbu Horisontal (Tolok Ukur Manusiawi vs Rasionalitas Ideal):** Membedakan apakah sistem diukur berdasarkan kemiripannya dengan perilaku manusia empiris (*Human-centered*) atau kesesuaiannya dengan konsep matematis ideal tentang kebenaran/tindakan optimal (*Rationalist-centered*).

![[ai-intro-four-quadrants-matrix-01.png]]
*Gambar 1.1: Matriks Empat Kuadran Definisi Kecerdasan Buatan (Russell & Norvig, AIMA).*

> [!tip] **Dekonstruksi Analitis Gambar 1.1: Empat Kuadran Paradigma AI**
> - **Kuadran Barat Laut (Thinking Humanly):** Bertumpu pada **Cognitive Modeling**. Sistem berupaya meniru alur neurokognitif otak manusia dalam memproses informasi.
> - **Kuadran Timur Laut (Thinking Rationally):** Bertumpu pada **Logic-based Systems** dan *Laws of Thought*. Menyelidiki aturan penalaran deduktif formal Aristoteles yang tidak terbantahkan.
> - **Kuadran Barat Daya (Acting Humanly):** Bertumpu pada **Turing Test Approach**. Menilai kemampuan mesin untuk bertindak dan berkomunikasi sehingga tidak dapat dibedakan dari manusia oleh pengamat luar.
> - **Kuadran Tenggara (Acting Rationally):** Bertumpu pada **Rational Agents Approach**. Merancang agen komputasi yang memilih tindakan optimal demi memaksimalkan capaian tujuan berdasarkan informasi sensorik lingkungan. **Ini adalah paradigma utama yang dipelajari dalam mata kuliah ini.**

---

### Kuis Interaktif Subbab 1: Hakikat, Definisi, dan Ruang Lingkup AI

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini. Tersedia 3 soal verifikasi fakta (Benar/Salah) dan 2 soal terminologi kunci (Isian Singkat) dengan umpan balik dan penskoran instan secara *real-time*.

![[ai-quiz-subbab-01.html]]

---

## 2. Eksplorasi Empat Paradigma Pendekatan AI

### 2.1 Berpikir Seperti Manusia (Thinking Humanly: Cognitive Modeling)

Pendekatan ini lahir dari **Revolusi Kognitif (*Cognitive Revolution*)** tahun 1960-an yang memadukan psikologi pemrosesan informasi dengan ilmu komputer guna merekonstruksi teori ilmiah aktivitas internal otak manusia.

Untuk membuktikan bahwa sebuah program berpikir seperti manusia, ilmuwan harus memiliki cara untuk menentukan bagaimana sebenarnya manusia berpikir:
1. **Melalui Introspeksi (*Introspection*):** Berusaha menangkap alur pemikiran diri sendiri saat sedang berpikir (*catching our own thoughts as they go by*).
2. **Melalui Eksperimen Psikologis (*Psychological Experiments*):** Mengamati perilaku dan respon subjek manusia saat menjalankan tugas kognitif tertentu (*observing a person in action*).
3. **Melalui Pencitraan Otak (*Brain Imaging*):** Memindai aktivitas neurologis otak secara langsung menggunakan teknologi fMRI, EEG, atau PET saat manusia sedang menyelesaikan masalah (*observing the brain in action*).

> [!info] Komunitas Arsitektur Kognitif Komputasional
> Bidang **Ilmu Kognitif (*Cognitive Science*)** kini berdiri berdampingan dengan AI. Proyek arsitektur kognitif terkemuka seperti **ACT-R** (John R. Anderson) dan **SOAR** (Allen Newell, John Laird) berupaya memodelkan fungsi mental tingkat tinggi manusia secara matematis ke dalam perangkat lunak komputer.

---

### 2.2 Bertindak Seperti Manusia (Acting Humanly: The Turing Test)

Diusulkan oleh matematikawan Inggris **Alan Turing (1950)** dalam makalah seminalnya *"Computing Machinery and Intelligence"*. Turing mengusulkan untuk mengganti pertanyaan filosofis spekulatif *"Can machines think?"* menjadi pertanyaan operasional terukur: *"Can machines behave intelligently?"*

![[ai-intro-turing-test-architecture-02.png]]
*Gambar 1.2: Arsitektur Eksperimen Uji Turing (The Imitation Game).*

> [!info] **Mekanisme Uji Turing (*The Imitation Game*)**
> Seorang penguji manusia (*Human Interrogator*) berinteraksi melalui terminal teks dengan dua entitas di ruangan terpisah: satu manusia dan satu sistem AI. Jika setelah 5 menit interogator tidak dapat membedakan secara konsisten mana manusia dan mana komputer, maka mesin tersebut dinyatakan lolos uji kecerdasan.

Untuk dapat meloloskan mesin dari Uji Turing standar, komputer memerlukan empat pilar disiplin ilmu AI:
1. **Pemrosesan Bahasa Alami (*Natural Language Processing - NLP*):** Memungkinkan mesin berkomunikasi secara fasih dalam bahasa manusia (seperti bahasa Indonesia atau Inggris).
2. **Representasi Pengetahuan (*Knowledge Representation*):** Struktur data internal untuk menyimpan informasi yang dipelajari atau didengar mesin.
3. **Penalaran Otomatis (*Automated Reasoning*):** Algoritma logika untuk menjawab pertanyaan dan menarik kesimpulan baru dari basis pengetahuan.
4. **Pembelajaran Mesin (*Machine Learning*):** Algoritma untuk beradaptasi dengan lingkungan baru, mengekstrapolasi pola, dan memperbaiki performa dari pengalaman.

> [!important] Uji Turing Total (*Total Turing Test*)
> Jika pengujian menyertakan interaksi dunia fisik secara langsung, Turing Test diperluas menjadi **Total Turing Test** yang mensyaratkan dua disiplin tambahan:
> 5. **Penglihatan Komputer (*Computer Vision*):** Untuk mempersepsi objek fisik visual di sekitarnya.
> 6. **Robotika (*Robotics*):** Untuk memanipulasi objek fisik dan bernavigasi di lingkungan nyata.

---

### 2.3 Berpikir Rasional (Thinking Rationally: Laws of Thought)

Pendekatan ini berakar dari filsuf Yunani **Aristoteles**, yang memformulasikan **Silogisme (*Syllogisms*)**—struktur argumen deduktif formal yang menghasilkan kesimpulan tak terbantahkan jika premis-premisnya bernilai benar:

$$\begin{aligned}
\text{Premis 1} &: \text{Socrates adalah seorang manusia.} \\
\text{Premis 2} &: \text{Semua manusia fana (dapat mati).} \\
\hline
\text{Konklusi} &: \text{Oleh karena itu, Socrates fana.}
\end{aligned}$$

![[ai-intro-thinking-rationally-aristotle-03.png]]
*Gambar 1.3: Paradigma Thinking Rationally dan Formulasi Laws of Thought.*

Tradisi ini melahirkan disiplin **Logika Formal** dalam matematika dan kecerdasan buatan berbasis logika (*Logic-based AI*). Namun, pendekatan logika simbolik murni menghadapi hambatan praktis yang berat:
1. **Kendala Formalisasi Pengetahuan (*Knowledge Acquisition Bottleneck*):** Sangat sulit mengodekan seluruh pengetahuan informal dunia nyata ke dalam simbol logika pasti, terutama ketika informasi mengandung ketidakpastian (*uncertainty*).
2. **Kendala Komputasi (*Computational Intractability*):** Masalah inferensi logika berskala besar bersifat *NP-hard* atau tidak terputuskan (*undecidable*), di mana pencarian bukti logika dapat menghabiskan sumber daya komputasi tak terhingga sebelum menghasilkan kesimpulan.
3. **Masalah Persepsi Keras (*Hard Problem of Perception*):** Tidak semua perilaku cerdas dimediasi oleh penalaran logis sadar; manusia bereaksi terhadap data visual dan suara tanpa terlebih dahulu membangun deduksi logika simbolik.

---

### 2.4 Bertindak Rasional (Acting Rationally: Rational Agents)

Pendekatan **Agen Rasional (*Rational Agents*)** memandang agen sebagai entitas komputasi yang mempersepsi lingkungannya melalui **sensor** dan memengaruhi lingkungannya melalui **aktuator**.

```mermaid
flowchart LR
    ENV[("<b>Lingkungan Fisik / Digital (Environment)</b>")]
    
    subgraph Agent["<b>Arsitektur Agen Rasional</b>"]
        SENS["Sensor<br/>(Kamera, Input Teks, Sonar)"]
        PERC["Urutan Persepsi<br/>Percept Sequence (P*)"]
        DEC["Fungsi Agen f: P* &rarr; A<br/>Maksimalkan Expected Utility"]
        ACT["Aktuator<br/>(Motor, Roda, Output Teks)"]
        
        SENS --> PERC --> DEC --> ACT
    end
    
    ENV -->|Sinyal Persepsi / Data Input| SENS
    ACT -->|Tindakan / Aksi Fisik| ENV

    style Agent fill:#1e1e2e,stroke:#89b4fa,stroke-width:2px,color:#cdd6f4
    style ENV fill:#313244,stroke:#f38ba8,stroke-width:2px,color:#cdd6f4
```

> [!important] Definisi Rasionalitas Matematis
> **Perilaku Rasional (*Rational Behavior*)** didefinisikan sebagai tindakan yang diharapkan **memaksimalkan pencapaian tujuan (*maximize goal achievement*)**, dengan memperhitungkan urutan persepsi yang telah diterima dan pengetahuan bawaan yang dimiliki agen.

Formulasi fungsi agen matematis:
$$f: P^* \to A$$
di mana:
- $P^*$ : Himpunan seluruh riwayat persepsi (*percept sequence*) yang pernah diterima agen dari lingkungan melalui sensor sejak awal waktu operasi.
- $A$ : Himpunan tindakan (*actions*) yang dapat dieksekusi oleh aktuator agen.
- $f$ : Fungsi pemetaan matematis internal agen yang menentukan tindakan $a \in A$ berdasarkan riwayat persepsi $p \in P^*$.

Ukuran kinerja dievaluasi melalui fungsi utilitas ekspektasi:
$$\text{Expected Utility} = \mathbb{E}\left[ U(s') \mid p, a \right]$$
di mana $U(s')$ merepresentasikan nilai utilitas status lingkungan masa depan $s'$ setelah aksi $a$ diambil berdasarkan informasi $p$.

![[ai-intro-acting-rationally-agent-04.png]]
*Gambar 1.4: Definisi dan Karakteristik Tindakan Rasional (Acting Rationally).*

> [!tip] **Mengapa Buku AIMA dan Kurikulum AI Berfokus pada Agen Rasional?**
> 1. **Lebih Ilmiah dan Universal dibanding Uji Turing:** Rasionalitas diukur berdasarkan tolok ukur matematis obyektif untuk memaksimalkan ukuran kinerja lingkungan, bukan sekadar meniru kebiasaan, kelemahan, atau keterbatasan biologis manusia.
> 2. **Memayungi Berbagai Paradigma AI:** Pendekatan agen rasional mencakup penalaran logika murni (sebagai salah satu mekanisme pengambilan keputusan rasional), sekaligus mengakomodasi tindakan refleks cepat, pemrosesan sensorik probabilistik, pembelajaran mesin, dan optimasi utilitas dalam satu kerangka kerja terpadu.

---

### Kuis Interaktif Subbab 2: Empat Paradigma Pendekatan AI

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini. Tersedia 3 soal verifikasi fakta (Benar/Salah) dan 2 soal terminologi kunci (Isian Singkat) dengan umpan balik dan penskoran instan secara *real-time*.

![[ai-quiz-subbab-02.html]]

---

## 3. Evolusi Pendekatan dan Tonggak Pencapaian Historis AI

### 3.1 Transisi Paradigma: Representasi Logika vs Model Statistik

Dalam lintasan sejarah perkembangannya, metodologi perancangan AI mengalami pergeseran paradigma yang fundamental:

![[ai-intro-logical-vs-statistical-approaches-05.png]]
*Gambar 1.5: Perbandingan Pendekatan Logika Representasional (Pra-1995) vs Model Statistik (Pasca-2000).*

#### 1. Era Representasi Logika Simbolik (Sebelum 1995)
- **Karakteristik:** Berfokus pada hubungan formal antar-entitas dunia nyata menggunakan logika predikat eksplisit dan basis aturan terstruktur (*rule-based systems*).
- **Contoh Representasi:** 
  $$\text{Color}(B_{3241}, \text{Red}) \land \text{Owns}(P_{119}, B_{3241}) \land \text{Name}(P_{119}, \text{"Mitch"})$$
- **Domain Keberhasilan:** Pemecahan teka-teki Sudoku, pencarian rute graf (*Graph Search*), sistem pakar diagnosis medis (*Expert Systems*), dan catur deterministik.
- **Kelemahan:** Sangat rentan gagal ketika berhadapan dengan data visual berderau (*noisy visual data*), variasi aksen suara manusia, dan ketidakpastian dunia nyata.

#### 2. Era Model Statistik dan Pembelajaran Mesin (Sejak 2000)
- **Karakteristik:** Prediksi probabilitas yang dipelajari langsung dari data mentah (*Machine Learning*) menggunakan fungsi kombinasi berbobot parameter (*weighted combinations*):
  $$P(y = c \mid \mathbf{x}) = \sigma\left( w_0 + \sum_{i=1}^d w_i x_i \right)$$
  di mana $\mathbf{x} = [x_1, x_2, \dots, x_d]^T$ adalah vektor fitur masukan, $\mathbf{w}$ adalah bobot parameter model yang dioptimasi, dan $\sigma(\cdot)$ adalah fungsi aktivasi sigmoid/softmax untuk memetakan skor menjadi distribusi probabilitas $[0, 1]$.
- **Domain Keberhasilan:** Penglihatan Komputer (*Computer Vision*), Pengenalan Suara (*Speech Recognition*), Pemrosesan Bahasa Alami (*NLP*), dan Model Bahasa Besar (*LLM*).

---

### 3.2 Tonggak Prestasi AI: Deep Blue, AlphaGo, dan Budaya Populer

Keberhasilan kecerdasan buatan dalam melampaui kemampuan kognitif terbaik manusia ditandai oleh beberapa peristiwa penting:

#### 1. IBM Deep Blue vs. Garry Kasparov (Mei 1997)
- Juara dunia catur manusia legendaris, Garry Kasparov, ditundukkan oleh superkomputer **IBM Deep Blue** dalam pertandingan 6 babak (skor 3.5 - 2.5).
- Deep Blue mengevaluasi rata-rata **200 juta posisi catur per detik** menggunakan algoritma *Alpha-Beta Pruning* yang diimplementasikan pada sirkuit perangkat keras paralel khusus (*custom VLSI chips*).

![[ai-intro-deep-blue-chess-1997-06.png]]
*Gambar 1.6: Garry Kasparov Bertanding Melawan Superkomputer IBM Deep Blue (1997).*

#### 2. Google DeepMind AlphaGo vs. Ke Jie & Lee Sedol (2016–2017)
- Permainan papan kuno **Go** memiliki kompleksitas ruang keadaan sebesar $\approx 10^{170}$ (jauh melampaui jumlah atom di alam semesta yang hanya $\approx 10^{80}$), sehingga mustahil dipecahkan hanya dengan pencarian *brute-force*.
- **AlphaGo** menggabungkan penelusuran pohon Monte Carlo (*Monte Carlo Tree Search - MCTS*) dengan dua jaringan saraf tiruan mendalam: *Policy Network* (memilih langkah menjanjikan) dan *Value Network* (mengevaluasi posisi papan).
- AlphaGo menundukkan juara dunia 18 kali Lee Sedol (4-1) pada Maret 2016, dan mengalahkan pemain Go nomor satu dunia Ke Jie (3-0) pada Mei 2017 di Wuzhen, Tiongkok.

![[ai-intro-alphago-ke-jie-2017-07.png]]
*Gambar 1.7: Pertandingan Bersejarah Google AlphaGo Menghadapi Juara Dunia Go Ke Jie (Mei 2017).*

#### 3. Refleksi AI dalam Budaya Populer dan Sinema
Perkembangan AI juga memicu eksplorasi filosofis di media populer mengenai masa depan relasi manusia dan mesin cerdas:
- **Big Hero 6 (Baymax):** Menggambarkan robot pendamping kesehatan cerdas (*Healthcare Companion*) yang dirancang dengan etika kepedulian manusiawi.
- **The Imitation Game:** Mengisahkan biografi Alan Turing dalam memecahkan mesin sandi Enigma dan merumuskan fondasi sains komputer.
- **Wall-E:** Memvisualisasikan agen robotik otonom pembersih bumi dan dampak ketergantungan teknologi otomatisasi pada manusia.
- **The Terminator:** Peringatan distopia mengenai sistem pertahanan otonom militer (*Skynet*) yang kehilangan kendali manusia (*loss of human alignment*).

---

### Kuis Interaktif Subbab 3: Evolusi Pendekatan dan Tonggak Pencapaian Historis AI

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini. Tersedia 3 soal verifikasi fakta (Benar/Salah) dan 2 soal terminologi kunci (Isian Singkat) dengan umpan balik dan penskoran instan secara *real-time*.

![[ai-quiz-subbab-03.html]]

---

## 4. Tren Kontemporer: Generative AI dan Model Fondasi

### 4.1 Disrupsi Generative AI: Large Language Models (LLM) dan Multimodal

Era modern kecerdasan buatan ditandai oleh pergeseran dari AI diskriminatif (*Discriminative AI* yang hanya mengklasifikasikan data) menuju **Kecerdasan Buatan Generatif (*Generative AI*)** yang mampu menciptakan konten orisinal baru.

#### 1. Model Bahasa Skala Besar (Large Language Models - LLM)
- **GPT-3 dan GPT-4 (OpenAI):** Dilatih menggunakan ratusan miliar token teks internet berbasis arsitektur *Transformer* dengan mekanisme atensi mandiri (*Self-Attention Mechanism*).
- **Lonjakan Kemampuan Penalaran GPT-4:** Mampu menyelesaikan ujian profesional tingkat tinggi, mencapai **persentil ke-90 pada Uniform Bar Exam** (ujian advokat hukum) dan **persentil ke-99 pada Olimpiade Biologi**.

#### 2. Sintesis Citra Lintas Modal (Text-to-Image Generation)
- **DALL-E 2:** Model difusi probabilistik yang mampu memetakan deskripsi bahasa alami multi-konsep menjadi citra fotorealistik resolusi tinggi.

![[ai-intro-dalle2-text-to-image-09.png]]
*Gambar 1.8: Demonstrasi DALL-E 2 Menghasilkan Gambar Fotorealistik Berdasarkan Prompt Teks.*

#### 3. Rekayasa Media Sintetis dan Deepfake
- Pemanfaatan *Generative Adversarial Networks (GANs)* dan *Diffusion Models* memungkinkan sintesis suara manusia yang identik dan penggantian wajah video dinamis secara instan, membawa peluang baru di industri perfilman sekaligus ancaman disinformasi.

---

### 4.2 Pemetaan Dua Belas Tren Utama AI dan Machine Learning (2023)

Berdasarkan laporan analitik industri *Data Science Dojo*, lanskap AI kontemporer terpetakan ke dalam 12 tren strategis:

![[ai-intro-emerging-trends-infographic-08.png]]
*Gambar 1.9: Infografis Dua Belas Tren Utama AI dan Machine Learning Kontemporer.*

| No | Tren Emerging AI | Deskripsi Singkat & Implikasi Industri |
| :---: | :--- | :--- |
| **01** | **Generative AI** | Model fondasi pembuat teks, gambar, musik, dan kode perangkat lunak otomatis. |
| **02** | **Overlap of AI and IoT** | *Artificial Intelligence of Things (AIoT)* yang menanamkan inferensi cerdas pada perangkat sensor tepi (*edge devices*). |
| **03** | **Augmented Intelligence** | AI dirancang bukan untuk menggantikan manusia, melainkan memperkuat kapabilitas kognitif tenaga kerja manusia (*human-in-the-loop*). |
| **04** | **Transparency (Explainable AI - XAI)** | Model yang dapat diaudit dan dijelaskan logika pengambilan keputusannya, mengatasi masalah kotak hitam (*black-box problem*). |
| **05** | **Composite AI** | Penggabungan berbagai metode AI (misal: pembelajaran mendalam digabung dengan penalaran logika simbolik/graf pengetahuan). |
| **06** | **Algorithmic Decision-Making** | Otomasi keputusan operasional dalam perbankan, penilaian kredit, dan sistem peradilan. |
| **07** | **No-Code AI Tools** | Platform visual yang memungkinkan pengguna non-teknis membangun model AI tanpa menulis kode sintaks. |
| **08** | **Cognitive Analytics** | Analisis data berbasis pemrosesan kognitif untuk mendeteksi pola tersembunyi pada big data. |
| **09** | **Virtual Assistants** | Asisten cerdas percakapan yang semakin kontekstual, adaptif, dan personal. |
| **10** | **Wearable Devices** | Perangkat komputasi tubuh cerdas yang memantau metrik kesehatan hayati secara seketika. |
| **11** | **Data Security and Regulations** | Regulasi perlindungan data dan penegakan privasi dalam pelatihan model AI. |
| **12** | **Natural Language Processing (NLP)** | Kemajuan pemahaman bahasa alami bernuansa, terjemahan lintas bahasa, dan analisis sentimen. |

---

### Kuis Interaktif Subbab 4: Tren Kontemporer: Generative AI dan Model Fondasi

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini. Tersedia 3 soal verifikasi fakta (Benar/Salah) dan 2 soal terminologi kunci (Isian Singkat) dengan umpan balik dan penskoran instan secara *real-time*.

![[ai-quiz-subbab-04.html]]

---

## 5. Etika Kecerdasan Buatan dan Tata Kelola Global (AI Ethics)

### 5.1 Tiga Tantangan Etika Kritis: Bias Algoritma, Privasi, dan Jejak Lingkungan

Penyebaran teknologi AI yang kian masif memunculkan tantangan etika mendesak yang memerlukan regulasi ketat:

![[ai-intro-ethical-challenges-taxonomy-11.png]]
*Gambar 1.10: Taksonomi Tiga Tantangan Etika Utama Kecerdasan Buatan.*

#### 1. AI dan Bias Algoritmik (*AI and Bias*)
Algoritma pembelajaran mesin belajar dari data historis dunia nyata. Jika data tersebut mencerminkan prasangka atau ketidaksetaraan sosial, AI akan memperkuat dan mengabadikan bias tersebut secara otomatis.
- **Studi Kasus Nyata (Amazon AI Recruiting Tool, 2018):** Amazon terpaksa membatalkan sistem AI perekrutan otomatisnya setelah sistem terbukti mendiskriminasi resume pelamar perempuan (misalnya merendahkan skor resume yang memuat kata *"women's"* seperti *"Women's Chess Club"*). Hal ini terjadi karena model dilatih menggunakan data rekrutmen 10 tahun sebelumnya yang didominasi pelamar pria.

#### 2. AI dan Privasi Data (*AI and Privacy*)
Pelatihan model AI skala besar mengeksploitasi data pencarian internet, media sosial, foto pribadi, dan riwayat transaksi tanpa persetujuan eksplisit (*data consent*).
- **Studi Kasus Nyata (Lensa AI, Desember 2022):** Aplikasi pembuat avatar profil digital viral, Lensa AI, menuai kecaman luas dari komunitas seniman digital karena melatih model berbasis miliaran foto dan karya seni yang dikikis (*scraped*) dari internet tanpa royalti, atribusi hak cipta, atau izin seniman asli. Hal serupa terjadi pada polemik pemanfaatan ChatGPT untuk menghasilkan esai dan kode tanpa atribusi sumber primer.

![[ai-intro-lensa-ai-ethics-case-10.png]]
*Gambar 1.11: Kontroversi Etika Hak Cipta dan Persetujuan Data pada Kasus Lensa AI.*

#### 3. AI dan Dampak Lingkungan (*AI and the Environment*)
Pelatihan satu model bahasa besar membutuhkan ribuan GPU yang beroperasi selama berminggu-minggu, menghabiskan megawatt-jam listrik dan jutaan liter air pendingin pusat data (*data center cooling*), menghasilkan jejak karbon (*carbon footprint*) yang sangat signifikan bagi pemanasan global.

---

### 5.2 Kerangka Tata Kelola dan Lima Pemangku Kepentingan (Stakeholders)

Menciptakan kecerdasan buatan yang aman, manusiawi, dan adil menuntut sinergi dari lima kelompok pemangku kepentingan (*stakeholders*):

![[ai-intro-ai-ethics-stakeholders-12.png]]
*Gambar 1.12: Peta Lima Kelompok Pemangku Kepentingan dalam Tata Kelola Etika AI Global.*

| Kelompok Stakeholder | Peran Kunci & Tanggung Jawab Strategis | Contoh Nyata Inisiatif |
| :--- | :--- | :--- |
| **1. Akademisi (*Academics*)** | Mengembangkan landasan teori statistik, audit keadilan algoritma (*fairness metrics*), dan teknik komputasi hemat energi (*Green AI*). | Riset *Explainable AI* dan deteksi bias representasional di universitas. |
| **2. Pemerintah (*Government*)** | Menyusun kebijakan nasional, kerangka pengawasan hukum, dan mitigasi risiko ekonomi dan keamanan data. | Laporan *Preparing for the Future of AI* oleh NSTC AS (2016); Regulasi *EU AI Act*. |
| **3. Entitas Antar-Pemerintah (*Intergovernmental*)** | Membangun konsensus etika global dan perjanjian internasional yang mengikat secara moral lintas negara. | Kesepakatan Global pertama tentang Etika AI oleh **193 negara anggota UNESCO (November 2021)**. |
| **4. Organisasi Nirlaba (*Non-profit*)** | Memperjuangkan representasi kelompok minoritas, advokasi inklusivitas, dan prinsip panduan keselamatan eksistensial. | Aliansi *Black in AI*, *Queer in AI*, serta **23 Prinsip AI Asilomar (*Asilomar AI Principles*)** oleh Future of Life Institute. |
| **5. Perusahaan Swasta (*Private Companies*)** | Membentuk komite etika internal (*AI Ethics Board*), menyusun kode etik perusahaan, dan memastikan kepatuhan audit produk. | Tim etika Google DeepMind, OpenAI, Microsoft Responsible AI Framework. |

---

### Kuis Interaktif Subbab 5: Etika Kecerdasan Buatan dan Tata Kelola Global (AI Ethics)

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini. Tersedia 3 soal verifikasi fakta (Benar/Salah) dan 2 soal terminologi kunci (Isian Singkat) dengan umpan balik dan penskoran instan secara *real-time*.

![[ai-quiz-subbab-05.html]]

---

## Rangkuman Bab

### Tujuan & Ruang Lingkup
Kuliah 01 memperkenalkan fondasi ontologis, sejarah pemikiran, dan spektrum metodologi Kecerdasan Buatan (AI) sebagai pengantar esensial mata kuliah KOM321. Modul ini membekali mahasiswa dengan kerangka analitis untuk membedakan antara pendekatan berbasis kognitif manusiawi, logika formal, dan agen rasional, serta memberikan wawasan mengenai transisi historis menuju model pembelajaran mesin, gelombang Generative AI, dan urgensi tata kelola etika AI di tingkat global.

### Ringkasan per Subbab

#### 1. Hakikat, Definisi, dan Ruang Lingkup Kecerdasan Buatan
Subbab ini mengkaji keragaman definisi AI dari para tokoh perintis komputer yang diklasifikasikan ke dalam Matriks Empat Kuadran Russell & Norvig. Dimensi penalaran internal (*thinking*) dibedakan dari tindakan eksternal (*acting*), serta tolok ukur keserupaan manusiawi (*human performance*) dibedakan dari optimasi matematis ideal (*rationality*).

#### 2. Eksplorasi Empat Paradigma Pendekatan AI
Subbab ini membedah empat kuadran utama: Cognitive Modeling yang meneliti proses berpikir manusia via introspeksi, eksperimen psikologis, dan pencitraan otak; Turing Test yang mengukur perilaku cerdas tampak melalui *The Imitation Game* dan 6 disiplin Total Turing Test; Laws of Thought yang bertumpu pada silogisme logika Aristoteles namun terkendala *intractability*; serta Rational Agents yang merancang fungsi pemetaan persepsi-ke-tindakan $f: P^* \to A$ untuk memaksimalkan ukuran kinerja lingkungan, yang menjadi fokus utama buku AIMA.

#### 3. Evolusi Pendekatan dan Tonggak Pencapaian Historis AI
Subbab ini menganalisis transisi dari AI simbolik berbasis logika eksplisit dan aturan deterministik (pra-1995) menuju model statistik probabilistik berbasis data masif (pasca-2000). Dibahas pula tonggak kemenangan simbolik Deep Blue atas Garry Kasparov (1997) dan AlphaGo atas Ke Jie (2017) yang memanfaatkan jaringan saraf tiruan mendalam dan MCTS.

#### 4. Tren Kontemporer: Generative AI dan Model Fondasi
Subbab ini mengkaji revolusi Generative AI berbasis Large Language Models (GPT-3, GPT-4) dan model difusi lintas modal (DALL-E 2) yang mampu menciptakan artefak teks, citra, dan kode baru dari instruksi bahasa alami. Dipetakan pula 12 tren strategis AI dan Machine Learning modern menurut analisis industri 2023.

#### 5. Etika Kecerdasan Buatan dan Tata Kelola Global (AI Ethics)
Subbab ini membedah tiga tantangan etika kritis: bias algoritma diskriminatif (kasus Amazon 2018), eksploitasi privasi dan hak cipta data tanpa izin (kasus Lensa AI 2022), serta konsumsi energi masif model fondasi. Solusinya menuntut koordinasi lima kelompok pemangku kepentingan (akademisi, pemerintah, badan antar-pemerintah UNESCO, LSM/Asilomar, dan korporasi swasta).

---

### Poin Kunci

> [!important] Poin Kunci Kuliah 01: Pengenalan AI
> 1. **Matriks Empat Kuadran AIMA**: Klasifikasi AI berdasar sumbu *Thinking vs Acting* dan *Human vs Rational* menghasilkan 4 paradigma: *Cognitive Modeling*, *Turing Test*, *Laws of Thought*, dan *Rational Agents*.
> 2. **Fokus Buku AIMA adalah Agen Rasional**: Rasionalitas didefinisikan secara matematis obyektif sebagai tindakan yang memaksimalkan ukuran kinerja ekspektasi ($\mathbb{E}[U(s')]$), bukan sekadar meniru kelemahan manusiawi.
> 3. **Turing Test (1950)**: Mengubah pertanyaan filosofis spekulatif *"Can machines think?"* menjadi uji operasional terukur *"Can machines behave intelligently?"* melalui *The Imitation Game*.
> 4. **Enam Disiplin Uji Turing Total**: Membutuhkan *Natural Language Processing (NLP)*, *Knowledge Representation*, *Automated Reasoning*, *Machine Learning*, serta tambahan fisik *Computer Vision* dan *Robotics*.
> 5. **Keterbatasan Pendekatan Logika Murni**: Mengalami kendala komputasi meledak (*computational intractability*), kesulitan merumuskan ketidakpastian dunia nyata, dan *hard problem of perception*.
> 6. **Fungsi Matematis Agen**: Pemetaan riwayat persepsi ke tindakan dirumuskan sebagai $f: P^* \to A$.
> 7. **Transisi Historis Paradigma**: Pergeseran dari aturan logika simbolik eksplisit pra-1995 ke model statistik berbobot pasca-2000:
>    $$P(y = c \mid \mathbf{x}) = \sigma\left( w_0 + \sum_{i=1}^d w_i x_i \right)$$
> 8. **Triad Tantangan Etika AI**: Wajib memitigasi **Bias Algoritma** (data tidak representatif), **Privasi & Persetujuan Data** (pengikisan data tanpa hak), dan **Dampak Lingkungan** (konsumsi energi pelatihan model raksasa).

---

### Matriks Perbandingan Empat Paradigma Kuadran AI

| Kuadran Paradigma | Fokus Dimensi | Tolok Ukur Keberhasilan | Disiplin Ilmu Utama | Kelebihan Utama | Keterbatasan Utama |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Thinking Humanly** | Proses Penalaran Internal | Kesesuaian dengan aktivitas neurokognitif otak manusia | Ilmu Kognitif (*Cognitive Science*), Neurosains Komputasional | Menjelaskan bagaimana pikiran biologis bekerja | Sulit divalidasi karena aktivitas otak sangat kompleks |
| **Acting Humanly** | Perilaku Tampak Eksternal | Kemampuan mengelabui interogator manusia dalam Uji Turing | NLP, Representasi Pengetahuan, Penalaran Otomatis, ML | Menguji kecerdasan secara operasional dan pragmatis | Hanya mengukur kemampuan imitasi manusia, bukan kebenaran obyektif |
| **Thinking Rationally** | Proses Penalaran Internal | Kebenaran deduktif formal berdasarkan hukum logika Aristoteles | Logika Matematika, Sistem Inferensi Formal | Menghasilkan kesimpulan deduktif yang pasti dan sahih (*sound*) | Menghadapi ledakan komputasi (*intractability*) dan sulit memodelkan ketidakpastian |
| **Acting Rationally** *(Fokus AIMA)* | Perilaku Tampak Eksternal | Memaksimalkan capaian tujuan / utilitas ekspektasi ($\mathbb{E}[U]$) | Teori Keputusan, Riset Operasi, Teori Kontrol, Perancangan Agen | Berlandaskan prinsip matematis umum, fleksibel, dan adaptif | Menuntut pendefinisian fungsi utilitas yang tepat (*alignment problem*) |

---

### Matriks Perbandingan Pendekatan Simbolik vs Statistik

| Dimensi Evaluasi | Pendekatan Logika Simbolik (Pra-1995) | Pendekatan Model Statistik & ML (Pasca-2000) |
| :--- | :--- | :--- |
| **Sumber Pengetahuan** | Dirumuskan secara manual oleh pakar manusia (*handcrafted rules*) | Dipelajari secara otomatis dari dataset empiris berskala masif |
| **Representasi Data** | Simbol eksplisit, predikat logika, graf semantik | Vektor fitur numerik berdimensi tinggi, tensor bobot parameter |
| **Penanganan Ketidakpastian** | Sangat kaku, kesulitan menangani data bising (*brittle*) | Tangguh menangani *noise* berbasis inferensi teori probabilitas |
| **Transparansi Model** | Sangat tinggi (*White-Box*, alur deduksi dapat dilacak) | Rendah hingga sedang (*Black-Box*, terutama deep neural networks) |
| **Aplikasi Unggulan** | Catur klasik, penalaran ontologi, sistem pakar diagnosis | Visi komputer, translasi bahasa alami, LLM, mobil otonom |

---

### Kesimpulan Bab
Setelah mempelajari Kuliah 01, mahasiswa menguasai distingsi ontologis empat kuadran AI serta memahami landasan mengapa perancangan **Agen Rasional** dijadikan paradigma utama dalam sains AI modern. Mahasiswa memiliki pemahaman mendasar mengenai transisi historis dari logika simbolik ke model pembelajaran mesin, mengenali kapabilitas revolusioner sistem Generative AI kontemporer, dan memiliki kesadaran kritis terhadap tanggung jawab etika dalam merekayasa sistem cerdas di tengah masyarakat global.

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik **Kuliah 01** (Hakikat AI, Matriks Empat Kuadran, Evolusi Simbolik vs Statistik, Model Fondasi Generatif, serta Tata Kelola Etika AI). Tuliskan argumentasi Anda pada lembar interaktif di bawah ini, lalu klik tombol rubrik untuk membandingkannya dengan poin kunci penilaian dan sintesis resmi:

![[ai-quiz-essay-akhir-bab.html]]

---

## Peta Konsep

### Diagram Hubungan Konseptual

Berikut adalah visualisasi hierarki konseptual menyeluruh Kuliah 01 yang dirancang berfokus pada penjelasan substantif setiap konsep inti, dan diturunkan secara langsung dari lima subbab pada Rangkuman Bab:

```mermaid
flowchart TD
    Root["<b>Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to AI)</b>"]

    %% Branch 1: Hakikat, Definisi, dan Ruang Lingkup AI
    Root --> B1["<b>1. Hakikat, Definisi, & Ruang Lingkup AI</b>"]
    B1 --> B1_1["<b>Ontologi & Spektrum Definisi Klasik</b><br/>- Mesin cerdas berkemampuan persepsi, inferensi, & adaptasi<br/>- John McCarthy (1956): Sains & rekayasa komputasi mesin cerdas<br/>- Melampaui otomasi kaku: Mengelola ketidakpastian & heuristik"]
    B1 --> B1_2["<b>Matriks Empat Kuadran (Russell & Norvig)</b><br/>- Sumbu Vertikal: Proses Penalaran (Thinking) vs Perilaku (Acting)<br/>- Sumbu Horizontal: Kinerja Manusiawi vs Rasionalitas Ideal<br/>- Standar rekayasa ilmiah modern berpusat pada Acting Rationally"]
    B1 --> B1_3["<b>Rasionalitas vs Kemahatahuan (Omniscience)</b><br/>- Rasionalitas: Memaksimalkan expected performance berbasis persepsi<br/>- Omniscience: Mengetahui masa depan absolut (mustahil di dunia nyata)<br/>- Bounded Rationality: Keputusan optimal dalam keterbatasan sumber daya"]

    %% Branch 2: Eksplorasi Empat Paradigma Pendekatan AI
    Root --> B2["<b>2. Eksplorasi Empat Paradigma Pendekatan AI</b>"]
    B2 --> B2_1["<b>Thinking Humanly (Cognitive Modeling)</b><br/>- Meniru alur pemrosesan neurokognitif otak biologis manusia<br/>- Validasi empiris via sains kognitif, psikologi, & pencitraan otak (fMRI)<br/>- GPS (Newell & Simon 1961): Pemodelan jejak berpikir means-ends"]
    B2 --> B2_2["<b>Acting Humanly (The Turing Test)</b><br/>- Alan Turing (1950): Imitation Game percakapan berbasis teks/teletype<br/>- Menilai perilaku cerdas luaran tanpa melihat fisik mesin<br/>- Total Turing Test: Menambah persepsi visual (Vision) & aksi fisik (Robotika)"]
    B2 --> B2_3["<b>Thinking Rationally (Laws of Thought)</b><br/>- Tradisi logika deduktif formal Aristoteles (silogisme)<br/>- Menghasilkan konklusi yang tak terbantahkan jika premis benar<br/>- Kendala: Kerapuhan representasi informal & kompleksitas komputasi NP-hard"]
    B2 --> B2_4["<b>Acting Rationally (Rational Agents)</b><br/>- Agen menerima persepsi (sensor) & bertindak optimal (aktuator)<br/>- Prinsip Maximum Expected Utility (MEU): a* = argmax E[U(s')]<br/>- Fleksibel: Mengakomodasi respons refleks cepat & penalaran adaptif"]

    %% Branch 3: Evolusi Pendekatan dan Tonggak Historis AI
    Root --> B3["<b>3. Evolusi Pendekatan & Tonggak Historis AI</b>"]
    B3 --> B3_1["<b>Transisi Simbolik ke Statistik</b><br/>- Pra-1995 (Logika Simbolik): Sistem pakar, hand-crafted rules, rapuh (brittle)<br/>- Pasca-2000 (Model Statistik): Data-driven, probabilistik, jaringan saraf<br/>- 3 Pilar Penggerak: Mahadata internet, akselerasi GPU, & algoritma ML"]
    B3 --> B3_2["<b>Tonggak Prestasi Mesin Kalahkan Manusia</b><br/>- IBM Deep Blue (1997): Kalahkan Kasparov via Minimax & chip VLSI catur<br/>- DeepMind AlphaGo (2016): Kalahkan Lee Sedol (4-1) di permainan Go<br/>- Sinergi AlphaGo: MCTS + Policy Network (lebar) + Value Network (dalam)"]
    B3 --> B3_3["<b>Siklus AI Winter & Refleksi Budaya Populer</b><br/>- AI Winter: Pemotongan dana riset akibat over-hyping & janji berlebih<br/>- Budaya Populer: 2001 Space Odyssey (HAL 9000) & The Matrix<br/>- Memicu riset keselamatan nilai & penyelarasan AI (Value Alignment)"]

    %% Branch 4: Tren Kontemporer Generative AI & Model Fondasi
    Root --> B4["<b>4. Tren Kontemporer: Generative AI & Model Fondasi</b>"]
    B4 --> B4_1["<b>Revolusi Large Language Models (LLM)</b><br/>- Arsitektur Transformer (Vaswani 2017): Self-Attention paralel<br/>- Rumus Perhatian: softmax((QK^T)/sqrt(d_k))V mereduksi kelemahan RNN<br/>- Pelatihan Self-Supervised Learning pada korpus teks skala triliun token"]
    B4 --> B4_2["<b>Konvergensi Multimodal & Sintesis Media</b><br/>- Model Difusi (DDPM): Denoising bertahap dari derau Gaussian acak<br/>- Text-to-Image (DALL-E, Midjourney, Imagen): Kualitas visual fotorealistis<br/>- Deepfake: Rekayasa media sintetis persuasif yang meniru tokoh nyata"]
    B4 --> B4_3["<b>Tantangan Teknis & 12 Tren Industri 2023</b><br/>- Halusinasi: Keterbatasan prediksi probabilitas token, dimitigasi via RAG & RLHF<br/>- Foundation Models: Model serbaguna diadaptasi via fine-tuning & in-context learning<br/>- Tren Strategis: Edge AI (inferensi lokal), Green AI, & Embodied AI"]

    %% Branch 5: Etika Kecerdasan Buatan & Tata Kelola Global
    Root --> B5["<b>5. Etika Kecerdasan Buatan & Tata Kelola Global</b>"]
    B5 --> B5_1["<b>Tiga Tantangan Etika Kritis</b><br/>- Bias Algoritmik: Penyerapan diskriminasi data historis via proxy variables<br/>- Privasi Data: Memorization PII di LLM dimitigasi via Differential Privacy<br/>- Jejak Lingkungan: Emisi karbon masif Red AI vs keberlanjutan Green AI"]
    B5 --> B5_2["<b>Kerangka Regulasi Berbasis Risiko</b><br/>- EU AI Act: Pendekatan berbasis risiko (Unacceptable, High, Limited, Minimal)<br/>- Larangan Mutlak: Social scoring gaya otoriter & manipulasi subliminal<br/>- Right to Explanation (GDPR): Transparansi logika pengambilan keputusan"]
    B5 --> B5_3["<b>Tata Kelola Lima Pemangku Kepentingan</b><br/>- Tech Developers: Safety guardrails, red-teaming, & transparansi data<br/>- Governments/Regulators: Penegakan hukum & standar kepatuhan risiko<br/>- Academia: Riset audit independen & pemodelan keselamatan AI<br/>- Civil Society: Pengawasan hak asasi & pembelaan kelompok marginal<br/>- End-Users: Literasi etis & pemanfaatan kritis bertanggung jawab"]
```

---

## 🏷️ Tag & Link Terkait

- `#kecerdasan-buatan` `#kuliah-ai` `#aima` `#russell-norvig` `#turing-test` `#rational-agents` `#cognitive-modeling` `#laws-of-thought` `#deep-blue` `#alphago` `#generative-ai` `#llm` `#gpt-4` `#dalle-2` `#ai-ethics` `#bias-algoritma` `#unesco-ai` `#asilomar`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents (Agen Cerdas)]], [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran (Uninformed Search)]], [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]], [[#📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)|Kuliah 06: Logical Agents dan Propositional Logic]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]

---
# **📚 Kuliah 02: Intelligent Agents (Agen Cerdas)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 02** mengkaji pilar rekayasa inti **Kecerdasan Buatan (*Artificial Intelligence*)** melalui paradigma **Agen Cerdas (*Intelligent Agents*)** dan **Lingkungan Tugas (*Task Environments*)** merujuk pada standar kanonikal **Stuart Russell & Peter Norvig (*AIMA*)**. Modul ini membedah arsitektur operasional loop interaksi agen-lingkungan, perbedaan mendasar antara **fungsi agen matematis abstrak** ($f: \mathcal{P}^* \to \mathcal{A}$) dan **program agen konkret**, serta studi kasus tolak ukur klasik **Dunia Pembersih Vakum (*Vacuum-Cleaner World*)**. Selanjutnya, dianalisis konsep **Rasionalitas Objektif** berbasis ukuran kinerja (*performance measure*), pemisahan tegas antara rasionalitas vs kemahatahuan (*omniscience*), serta tuntutan otonomi dan pembelajaran. Pembahasan diperdalam melalui metodologi spesifikasi formal **PEAS (*Performance, Environment, Actuators, Sensors*)** lintas domain industri, taksonomi **tujuh dimensi sifat lingkungan tugas**, hingga dekonstruksi **lima arsitektur fundamental agen**: *Simple Reflex*, *Model-Based Reflex*, *Goal-Based*, *Utility-Based*, dan *Learning Agents*.

---

## 📑 Daftar Isi

- [[#1. Hakikat Agen dan Interaksi dengan Lingkungan (Agents and Environments)|1. Hakikat Agen dan Interaksi dengan Lingkungan (Agents and Environments)]]
  - [[#1.1 Konsep Fundamental: Agen, Sensor, Aktuator, Persepsi, dan Aksi|1.1 Konsep Fundamental: Agen, Sensor, Aktuator, Persepsi, dan Aksi]]
  - [[#1.2 Formalisasi Matematis: Fungsi Agen vs Program Agen|1.2 Formalisasi Matematis: Fungsi Agen vs Program Agen]]
  - [[#1.3 Analisis Tolak Ukur Dunia Pembersih Vakum (Vacuum-Cleaner World)|1.3 Analisis Tolak Ukur Dunia Pembersih Vakum (Vacuum-Cleaner World)]]
  - [[#Kuis Interaktif Subbab 1: Hakikat Agen dan Interaksi dengan Lingkungan|Kuis Interaktif Subbab 1]]
- [[#2. Konsep Rasionalitas dan Pengukuran Keberhasilan (The Concept of Rationality)|2. Konsep Rasionalitas dan Pengukuran Keberhasilan (The Concept of Rationality)]]
  - [[#2.1 Empat Faktor Fondasi Penentu Rasionalitas Tindakan|2.1 Empat Faktor Fondasi Penentu Rasionalitas Tindakan]]
  - [[#2.2 Distingsi Esensial: Rasionalitas vs Kemahatahuan (Omniscience)|2.2 Distingsi Esensial: Rasionalitas vs Kemahatahuan (Omniscience)]]
  - [[#2.3 Desain Ukuran Kinerja: Evaluasi State Lingkungan vs Perilaku Agen|2.3 Desain Ukuran Kinerja: Evaluasi State Lingkungan vs Perilaku Agen]]
  - [[#2.4 Eksplorasi Informasi, Pembelajaran, dan Derajat Otonomi Agen|2.4 Eksplorasi Informasi, Pembelajaran, dan Derajat Otonomi Agen]]
  - [[#Kuis Interaktif Subbab 2: Konsep Rasionalitas dan Pengukuran Keberhasilan|Kuis Interaktif Subbab 2]]
- [[#3. Spesifikasi Formal Lingkungan Tugas: Kerangka Kerja PEAS|3. Spesifikasi Formal Lingkungan Tugas: Kerangka Kerja PEAS]]
  - [[#3.1 Dekonstruksi Empat Dimensi Kerangka Kerja PEAS|3.1 Dekonstruksi Empat Dimensi Kerangka Kerja PEAS]]
  - [[#3.2 Studi Kasus Komprehensif: Pengemudi Taksi Otomatis (Automated Taxi Driver)|3.2 Studi Kasus Komprehensif: Pengemudi Taksi Otomatis (Automated Taxi Driver)]]
  - [[#3.3 Komparasi Matriks PEAS Berbagai Domain Sistem Cerdas Terapan|3.3 Komparasi Matriks PEAS Berbagai Domain Sistem Cerdas Terapan]]
  - [[#Kuis Interaktif Subbab 3: Spesifikasi Formal Lingkungan Tugas: Kerangka Kerja PEAS|Kuis Interaktif Subbab 3]]
- [[#4. Taksonomi Dimensi dan Sifat Lingkungan Tugas (Environment Types)|4. Taksonomi Dimensi dan Sifat Lingkungan Tugas (Environment Types)]]
  - [[#4.1 Tujuh Dimensi Ortogonal Sifat Lingkungan Tugas|4.1 Tujuh Dimensi Ortogonal Sifat Lingkungan Tugas]]
  - [[#4.2 Analisis Mendalam Matriks Lingkungan Benchmark AIMA|4.2 Analisis Mendalam Matriks Lingkungan Benchmark AIMA]]
  - [[#Kuis Interaktif Subbab 4: Taksonomi Dimensi dan Sifat Lingkungan Tugas|Kuis Interaktif Subbab 4]]
- [[#5. Arsitektur dan Taksonomi Lima Tipe Agen Cerdas (Agent Types)|5. Arsitektur dan Taksonomi Lima Tipe Agen Cerdas (Agent Types)]]
  - [[#5.1 Arsitektur Agen Refleks Sederhana (Simple Reflex Agents)|5.1 Arsitektur Agen Refleks Sederhana (Simple Reflex Agents)]]
  - [[#5.2 Arsitektur Agen Berbasis Model (Model-Based Reflex Agents)|5.2 Arsitektur Agen Berbasis Model (Model-Based Reflex Agents)]]
  - [[#5.3 Arsitektur Agen Berbasis Tujuan (Goal-Based Agents)|5.3 Arsitektur Agen Berbasis Tujuan (Goal-Based Agents)]]
  - [[#5.4 Arsitektur Agen Berbasis Utilitas (Utility-Based Agents)|5.4 Arsitektur Agen Berbasis Utilitas (Utility-Based Agents)]]
  - [[#5.5 Arsitektur Agen Pembelajar (Learning Agents)|5.5 Arsitektur Agen Pembelajar (Learning Agents)]]
  - [[#Kuis Interaktif Subbab 5: Arsitektur dan Taksonomi Lima Tipe Agen Cerdas|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab: Intelligent Agents|Rangkuman Bab: Intelligent Agents]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif]]
  - [[#📝 Bedah Soal Ujian (Nomor 1 - UTS 2021): Formulasi Masalah Pencarian Robot Labirin dengan Pintu Terkunci dan Tombol|Bedah Soal: Formulasi Robot Labirin (Nomor 1 - UTS 2021)]]
  - [[#📝 Bedah Soal Ujian (Nomor 7 - Variasi Graf): Komparasi Kritis BFS vs UCS pada Graf Berbobot Heterogen (Langkah vs Biaya)|Bedah Soal: Komparasi BFS vs UCS Graf Berbobot (Nomor 7)]]
- [[#Peta Konsep: Intelligent Agents|Peta Konsep: Intelligent Agents]]
- [[#🏷️ Tag & Link Terkait Kuliah 02|🏷️ Tag & Link Terkait Kuliah 02]]

---

## 1. Hakikat Agen dan Interaksi dengan Lingkungan (Agents and Environments)

### 1.1 Konsep Fundamental: Agen, Sensor, Aktuator, Persepsi, dan Aksi

Dalam paradigma rekayasa kecerdasan buatan, **agen (*agent*)** didefinisikan secara formal sebagai segala sesuatu yang dapat mengamati dan memahami lingkungannya melalui **sensor (*sensors*)** serta mengambil tindakan yang mempengaruhi lingkungan tersebut melalui **aktuator (*actuators*)**.

Konsep agen tidak terbatas pada entitas robotik fisik, melainkan mencakup spektrum luas:
1. **Agen Manusia (*Human Agent*):** Memiliki sensor biologis berupa organ reseptor sensori (mata, telinga, hidung, kulit, lidah) dan aktuator berupa organ motorik (tangan, kaki, pita suara, jari).
2. **Agen Robotik (*Robotic Agent*):** Memiliki sensor elektromekanik (kamera inframerah, sensor ultrasonik, LiDAR, sensor bumper) dan aktuator fisik (motor servo, aktuator hidrolik, roda pneumatik, lengan robot).
3. **Agen Perangkat Lunak (*Software Agent / Softbot*):** Menerima persepsi berupa aliran bit digital, string teks masukan terminal, paket jaringan (*network packets*), atau pembacaan berkas (*file input*), serta melakukan aksi dengan menuliskan berkas ke diska, mengirimkan paket protokol HTTP/TCP, atau menampilkan grafik pada layar monitor antarmuka pengguna.

![[ai-agent-interaction-loop-01.png]]

> [!info] Analisis Teknis Arsitektur: Siklus Loop Interaksi Agen-Lingkungan
> Gambar di atas merepresentasikan siklus tertutup (*closed-loop interaction*) antara agen dan lingkungan:
> 1. **Alur Masukan Sensoris:** Lingkungan (*environment*) memancarkan stimulus fisik/digital yang ditangkap oleh **sensor** agen. Data seketika ini diterjemahkan menjadi **persepsi (*percept*)**.
> 2. **Proses Komputasi Internal:** Blok agen menerima persepsi, mengevaluasi riwayat sekuens persepsi yang telah terakumulasi, serta mengeksekusi algoritma penalaran internal untuk menentukan respons terbaik.
> 3. **Alur Keluaran Aktuasi:** Keputusan diteruskan ke **aktuator** dalam bentuk perintah **aksi (*action*)**. Aksi dieksekusi secara nyata ke lingkungan, menghasilkan transisi keadaan (*state transition*) baru pada lingkungan.
> 4. **Karakteristik Loop:** Interaksi berlangsung secara berkesinambungan; keadaan baru lingkungan akan kembali dipersepsikan oleh sensor pada langkah waktu (*time-step*) berikutnya ($t+1$).

Terminologi presisi yang digunakan dalam rekayasa agen:
- **Persepsi (*Percept*):** Masukan sensori agen pada suatu waktu diskret tertentu.
- **Sekuens Persepsi (*Percept Sequence*):** Riwayat lengkap dari seluruh persepsi yang pernah diterima oleh agen sejak waktu inisialisasi ($t=0$) hingga saat ini ($t=T$).
- **Aksi (*Action*):** Perilaku keluaran konkret yang dieksekusi oleh aktuator agen terhadap lingkungan.

---

### 1.2 Formalisasi Matematis: Fungsi Agen vs Program Agen

Secara teoretis, perilaku eksternal agen diabstraksikan melalui sebuah konstruksi matematis yang disebut **Fungsi Agen (*Agent Function*)**.

#### Perumusan Matematis Fungsi Agen

$$
f: \mathcal{P}^* \to \mathcal{A}
$$

Definisi variabel dan interpretasi formal:
- $\mathcal{P}$: Himpunan dari seluruh kemungkinan persepsi tunggal yang dapat dideteksi oleh sensor agen pada satu langkah waktu ($p \in \mathcal{P}$).
- $\mathcal{P}^*$: Himpunan seluruh sekuens riwayat persepsi berhingga (*Kleene star closure* atas himpunan $\mathcal{P}$). Notasi $\mathcal{P}^*$ menandakan riwayat persepsi dengan panjang sebarang $k \ge 0$, yaitu:
  $$
  \mathcal{P}^* = \bigcup_{k=0}^{\infty} \mathcal{P}^k = \{ \epsilon \} \cup \mathcal{P} \cup (\mathcal{P} \times \mathcal{P}) \cup (\mathcal{P} \times \mathcal{P} \times \mathcal{P}) \cup \dots
  $$
  di mana $\epsilon$ adalah sekuens kosong pada saat agen baru diaktifkan ($t=0$).
- $\mathcal{A}$: Himpunan seluruh kemungkinan tindakan (*actions*) yang dapat dieksekusi oleh aktuator agen ($a \in \mathcal{A}$).
- $f$: Fungsi matematis deterministik abstrak yang memetakan setiap riwayat persepsi tertentu $\mathbf{p} \in \mathcal{P}^*$ ke sebuah aksi spesifik $a \in \mathcal{A}$.

> [!important] Distingsi Kritis: Fungsi Agen vs Program Agen
> - **Fungsi Agen ($f$):** Abstraksi matematis murni. Dalam kasus umum, tabel pemetaan fungsi agen berukuran tak hingga (*infinite table*) karena sekuens persepsi terus bertambah seiring berjalannya waktu.
> - **Program Agen (*Agent Program*):** Implementasi komputasi nyata (*concrete computational implementation*) dari fungsi agen $f$ yang ditulis dalam bahasa pemrograman dan dijalankan di atas sistem komputasi fisik.
> - **Hubungan Struktural:**
>   $$
>   \text{Agent} = \text{Architecture} + \text{Program}
>   $$
>   di mana **Arsitektur** adalah perangkat keras komputasi (CPU, memori, papan sirkuit, daya baterai) bersama perangkat fisik sensor dan aktuator, sedangkan **Program** adalah algoritma perangkat lunak yang mengeksekusi logika pemetaan.

---

### 1.3 Analisis Tolak Ukur Dunia Pembersih Vakum (Vacuum-Cleaner World)

Untuk memahami mekanisme kerja fungsi agen secara intuitif dan terukur, Russell & Norvig memperkenalkan lingkungan tolak ukur mikro: **Dunia Pembersih Vakum (*Vacuum-Cleaner World*)**.

![[ai-agent-vacuum-world-environment-02.png]]

> [!info] Analisis Teknis: Model Fisik Lingkungan Dua Petak
> Gambar di atas memperlihatkan lingkungan diskret yang sangat sederhana:
> - **Geografi Lingkungan:** Terdiri dari tepat dua lokasi/petak: Lokasi **A** (kiri) dan Lokasi **B** (kanan).
> - **Status Kebersihan:** Setiap petak dapat berada dalam salah satu dari dua kondisi: `Clean` (bersih) atau `Dirty` (kotor).
> - **Persepsi Sensor:** Sensor agen hanya mampu mendeteksi dua variabel tuple:
>   $$
>   \text{Percept} = [\text{Lokasi Agen}, \text{Status Petak}]
>   $$
>   Contoh: `[A, Dirty]` berarti agen sedang berada di petak A dan petak A kotor.
> - **Kapasitas Aktuator:** Agen memiliki 4 kemungkinan aksi primitif:
>   $$
>   \mathcal{A} = \{\text{Right}, \text{Left}, \text{Suck}, \text{NoOp}\}
>   $$
>   di mana `Right` memindahkan agen ke petak kanan, `Left` memindahkan ke kiri, `Suck` menyedot kotoran pada petak saat ini, dan `NoOp` (*No Operation*) berarti agen diam tanpa aksi.

Jika fungsi agen direpresentasikan dalam bentuk tabulasi lookup (*lookup table*), maka tabel tersebut harus memetakan setiap sekuens persepsi ke sebuah aksi:

![[ai-agent-vacuum-function-table-03.png]]

> [!info] Analisis Teknis: Tabulasi Pemetaan Fungsi Agen Vakum
> Gambar di atas mendokumentasikan sebagian kecil (*partial tabulation*) dari fungsi agen pembersih vakum:
> - Sekuens panjang 1: `[A, Clean]` $\to$ `Right`; `[A, Dirty]` $\to$ `Suck`; `[B, Clean]` $\to$ `Left`; `[B, Dirty]` $\to$ `Suck`.
> - Sekuens panjang 2: `[A, Clean], [A, Clean]` $\to$ `Right`; `[A, Clean], [A, Dirty]` $\to$ `Suck`; `[A, Clean], [B, Dirty]` $\to$ `Suck`.
> - **Eksplosi Kombinatorial:** Jika terdapat $|\mathcal{P}|$ kemungkinan persepsi berbeda dan rentang waktu operasi adalah $T$ langkah, maka jumlah baris yang harus disimpan dalam tabel pencarian lookup adalah:
>   $$
>   \text{Jumlah Baris Tabel} = \sum_{t=1}^{T} |\mathcal{P}|^t
>   $$
>   Untuk $|\mathcal{P}| = 4$ dan $T = 100$, jumlah baris tabel melebihi $4^{100} \approx 1.6 \times 10^{60}$, yang secara fisik mustahil disimpan di dalam memori komputer manapun di alam semesta. Oleh karena itu, pendekatan penyimpanan tabel lookup mentah harus digantikan oleh **algoritma program agen terkompresi berbasis aturan (*rule-based program*)**.

Implementasi program agen refleks sederhana untuk dunia pembersih vakum dapat dituliskan secara elegan:

```python
def REFLEX_VACUUM_AGENT(percept):
    # Program agen refleks sederhana untuk dunia vakum 2-petak.
    # Parameter percept: pasangan (location, status), misal ('A', 'Dirty')
    # Return: salah satu dari 'Suck', 'Right', 'Left'
    location, status = percept
    
    if status == 'Dirty':
        return 'Suck'
    elif location == 'A':
        return 'Right'
    elif location == 'B':
        return 'Left'
```

Karakteristik penting dari program di atas:
1. **Efisiensi Memori $\mathcal{O}(1)$:** Program tidak menyimpan riwayat sekuens persepsi masa lalu, melainkan hanya bereaksi terhadap persepsi langkah saat ini.
2. **Keterbatasan Epistemik:** Keputusan didasarkan semata-mata pada kondisi lokal saat ini. Jika petak B kotor namun agen berada di petak A yang bersih, agen belum mengetahui kondisi petak B sampai ia bergerak ke petak B.

---

### Kuis Interaktif Subbab 1: Hakikat Agen dan Interaksi dengan Lingkungan

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-agent-quiz-subbab-01.html]]

---

## 2. Konsep Rasionalitas dan Pengukuran Keberhasilan (The Concept of Rationality)

### 2.1 Empat Faktor Fondasi Penentu Rasionalitas Tindakan

Dalam AI modern, tujuan rekayasa bukanlah membangun agen yang meniru ketidaksempurnaan psikologis manusia, melainkan membangun **Agen Rasional (*Rational Agent*)**.

> [!note] Definisi Kanonikal Agen Rasional (Russell & Norvig)
> Untuk setiap kemungkinan sekuens persepsi, agen rasional harus memilih sebuah tindakan yang diharapkan dapat **memaksimalkan ukuran kinerjanya (*performance measure*)**, dengan memperhitungkan bukti yang diberikan oleh sekuens persepsi hingga saat ini serta pengetahuan bawaan (*built-in prior knowledge*) yang dimiliki oleh agen tersebut.

Secara formal, derajat rasionalitas tindakan agen pada langkah waktu $t$ ditentukan secara simultan oleh **empat faktor fondasi**:
1. **Ukuran Kinerja (*Performance Measure*):** Kriteria evaluasi objektif eksternal yang mendefinisikan derajat keberhasilan pencapaian kondisi lingkungan yang diinginkan.
2. **Pengetahuan Awal Lingkungan (*Prior Knowledge*):** Pengetahuan apriori yang telah ditanamkan oleh perancang ke dalam memori agen mengenai hukum fisika, struktur peta, atau dinamika lingkungan.
3. **Kapasitas Aksi Agen (*Available Actions*):** Himpunan tindakan legal $\mathcal{A}$ yang secara fisik dapat dieksekusi oleh aktuator agen.
4. **Sekuens Riwayat Persepsi (*Percept Sequence to Date*):** Seluruh data observasi yang telah ditangkap oleh sensor agen sejak inisialisasi hingga waktu sekarang.

---

### 2.2 Distingsi Esensial: Rasionalitas vs Kemahatahuan (Omniscience)

Salah satu kesalahpahaman paling umum dalam studi AI adalah menyamakan rasionalitas dengan kesempurnaan atau kemahatahuan.

| Dimensi Perbandingan | Agen Rasional (*Rational Agent*) | Agen Mahatahu (*Omniscient Agent*) |
| :--- | :--- | :--- |
| **Kapasitas Epistemik** | Mengetahui hanya apa yang dipersepsikan oleh sensor dan basis pengetahuan awalnya. | Mengetahui status aktual seluruh semesta dan hasil masa depan secara pasti (*actual outcome*). |
| **Optimasi Keputusan** | Memaksimalkan **kinerja yang diharapkan (*expected performance*)** berdasarkan probabilitas. | Memaksimalkan **kinerja aktual (*actual performance*)** tanpa ketidakpastian. |
| **Keterbatasan Fisik** | Dibatasi oleh jangkauan sensor, latensi komputasi, dan horizon waktu. | Bebas dari batasan fisis sensor dan ketidakpastian stokastik lingkungan. |
| **Kelayakan Realisasi** | **Layak direkayasa secara ilmiah dan komputasional** dalam sistem nyata. | **Mustahil secara fisik** di alam semesta nyata. |

#### Studi Kasus Klasik: Penyeberang Jalan di Champs Élysées
Bayangkan seseorang menyeberangi jalan raya Champs Élysées di Paris. Agen tersebut menengok ke kiri dan ke kanan, mengamati jalanan kosong sejauh 200 meter, mendengar tidak ada deru mesin kendaraan, lalu mulai melangkah menyeberang. Tindakan menyeberang ini terbukti **100% rasional** karena memaksimalkan keselamatan berdasarkan seluruh persepsi yang dapat diperoleh.

Namun, ketika berada di tengah jalan, sebuah pintu kargo dari pesawat terbang komersial yang melintas di ketinggian 33.000 kaki tiba-tiba terlepas dan jatuh menimpa penyeberang tersebut hingga tewas. 
- Apakah tindakan agen tersebut rasional? **Ya, sangat rasional.**
- Apakah tindakan agen tersebut menghasilkan kesuksesan aktual? **Tidak.**
- Mengapa agen tidak dapat disalahkan? Karena sensor agen tidak dirancang untuk memindai pintu kargo jatuh dari stratosfer, dan agen rasional tidak dituntut menjadi entitas yang mahatahu (*omniscient*) atau memiliki kemampuan meramal masa depan (*clairvoyant*). Rasionalitas menilai **kualitas proses pengambilan keputusan berdasarkan informasi yang tersedia**, bukan kemujuran hasil akhir yang dipengaruhi anomali tak terduga.

---

### 2.3 Desain Ukuran Kinerja: Evaluasi State Lingkungan vs Perilaku Agen

Prinsip perancangan ukuran kinerja (*performance measure design*) merupakan salah satu aspek paling kritis dalam rekayasa sistem otonom:

> [!important] Aturan Emas Perancangan Ukuran Kinerja
> Sebagai aturan umum, ukuran kinerja harus dirancang berdasarkan **apa yang sebenarnya kita inginkan terjadi pada kondisi lingkungan (*states of the environment*)**, **BUKAN** berdasarkan bagaimana kita berpikir agen harus bertindak atau berperilaku.

#### Jebakan Insentif Sesat pada Agen Vakum
Perhatikan perbandingan dua skenario perancangan ukuran kinerja untuk agen pembersih vakum:
- **Desain Keliru (Mengukur Perilaku/Aksi):** Perancang menetapkan ukuran kinerja: *"Berikan reward +1 poin setiap kali agen berhasil mengeksekusi aksi `Suck` untuk menyedot kotoran."*
  - **Dampak Perilaku Rasional Agen:** Agen yang rasional akan menyedot kotoran di petak A (+1), lalu memuntahkan kotoran tersebut kembali ke lantai, menyedotnya lagi (+1), memuntahkannya lagi, dan mengulangi siklus tersebut tanpa henti (*infinite farming points*). Lantai tetap kotor, namun agen memperoleh skor maksimal.
- **Desain Benar (Mengukur Status Bersih Lingkungan):** Perancang menetapkan ukuran kinerja: *"Berikan reward +1 poin untuk setiap langkah waktu di mana seluruh petak di lingkungan berada dalam keadaan bersih (`Clean`), dan kurangi 1 poin untuk setiap pergerakan energi baterai."*
  - **Dampak Perilaku Rasional Agen:** Agen terinsentif untuk membersihkan seluruh petak secepat mungkin, lalu diam di tempat (`NoOp`) guna menghemat konsumsi energi baterai sambil terus mendulang poin karena lingkungan tetap bersih.

---

### 2.4 Eksplorasi Informasi, Pembelajaran, dan Derajat Otonomi Agen

Rasionalitas sejati menuntut tiga kapabilitas dinamis di luar refleks statis:
1. **Pengumpulan Informasi (*Information Gathering*) & Eksplorasi (*Exploration*):** Tindakan rasional sering kali bukan tindakan yang langsung memetik hasil jangka pendek, melainkan tindakan untuk memodifikasi persepsi masa depan. Contoh: menengok ke kanan sebelum menyeberang, menyalakan lampu sorot dalam kegelapan, atau mengeksplorasi rute jalan baru yang belum terpetakan.
2. **Pembelajaran (*Learning*):** Agen rasional tidak hanya mengandalkan basis pengetahuan bawaan perancangnya, melainkan memutakhirkan model pengetahuannya berdasarkan pengalaman persepsi dari waktu ke waktu.
3. **Derajat Otonomi (*Autonomy*):**
   - Suatu agen dikatakan **tidak otonom (*lacks autonomy*)** jika perilakunya sepenuhnya bergantung pada pengetahuan bawaan perancangnya tanpa kemampuan beradaptasi terhadap perubahan lingkungan.
   - Suatu agen dikatakan **otonom penuh (*fully autonomous*)** jika perilakunya ditentukan oleh pengalamannya sendiri dalam memelajari dan beradaptasi dengan lingkungan tempat ia beroperasi.
   - **Praktik Rekayasa Ideal:** Memberikan agen basis pengetahuan awal yang memadai (*initial built-in capability*), lalu melengkapinya dengan algoritma pembelajaran agar mampu memperluas otonominya secara bertahap.

---

### Kuis Interaktif Subbab 2: Konsep Rasionalitas dan Pengukuran Keberhasilan

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-agent-quiz-subbab-02.html]]

---

## 3. Spesifikasi Formal Lingkungan Tugas: Kerangka Kerja PEAS

### 3.1 Dekonstruksi Empat Dimensi Kerangka Kerja PEAS

Sebelum seorang insinyur AI dapat merancang program agen cerdas, langkah pertama yang mutlak wajib dilakukan adalah mendefinisikan **Lingkungan Tugas (*Task Environment*)** secara komprehensif.

Russell & Norvig merumuskan kerangka kerja **PEAS**, yang merupakan akronim dari empat komponen fundamental:
1. **P — Performance Measure (Ukuran Kinerja):** Metrik kuantitatif dan kualitatif untuk mengukur derajat keberhasilan misi agen di lingkungan.
2. **E — Environment (Lingkungan Tugas):** Dunia eksternal tempat agen beroperasi, mencakup medium fisik, rintangan, hukum dinamika, dan entitas lain.
3. **A — Actuators (Aktuator):** Seluruh perangkat keluaran mekanik, elektronik, atau digital yang digunakan agen untuk memanipulasi lingkungan.
4. **S — Sensors (Sensor):** Seluruh perangkat masukan transduser atau antarmuka data yang digunakan agen untuk menerima informasi persepsi dari lingkungan.

---

### 3.2 Studi Kasus Komprehensif: Pengemudi Taksi Otomatis (Automated Taxi Driver)

Penerapan kerangka kerja PEAS pada sistem kemudi otonom (*autonomous driving*) mendemonstrasikan kompleksitas multi-objektif dalam lingkungan dunia nyata:

> [!example] 🚖 Spesifikasi Formal PEAS: Pengemudi Taksi Otomatis (*Autonomous Taxi*)
> 
> | Komponen PEAS | Elemen Spesifikasi Formal | Deskripsi Detail & Karakteristik Operasional Sistem |
> | :--- | :--- | :--- |
> | **P** (*Performance Measure*) | Ukuran Kinerja & Keberhasilan | Keselamatan maksimal (minim insiden/tabrakan), kecepatan waktu tempuh yang efisien, kepatuhan penuh terhadap regulasi lalu lintas, kenyamanan perjalanan penumpang (akselerasi & pengereman halus), serta maksimalisasi keuntungan finansial operasional. |
> | **E** (*Environment*) | Lingkungan Operasi Fisik | Jaringan jalan raya perkotaan & tol, kondisi lalu lintas padat, kendaraan lain di sekitar, pejalan kaki, pesepeda, hewan liar, variasi cuaca (hujan/kabut/malam), kondisi aspal jalan (berlubang/licin), rambu & marka lalu lintas, serta penumpang di dalam kabin. |
> | **A** (*Actuators*) | Aktuator & Perangkat Aksi | Kemudi setir (*steering angle*), pedal akselerator gas, pedal rem hidrolik, tuas transmisi gigi, sinyal lampu sein & lampu bahaya, klakson peringatan, tampilan layar *dashboard* kabin, serta antarmuka modul suara / *speaker*. |
> | **S** (*Sensors*) | Perangkat Sensor Persepsi | Kamera video stereoskopis (cakupan 360 derajat), sensor LiDAR (*Light Detection and Ranging*), Radar jarak jauh/dekat, sensor ultrasonik bumper (jarak parkir), sensor GPS diferensial, *speedometer*, sensor inersia (IMU / giroskop / akselerometer), *odometer*, sensor diagnostik status mesin, mikrofon kabin, serta panel sentuh masukan rute penumpang. |

Tantangan rekayasa pada taksi otomatis:
- **Konflik Antar-Metrik Kinerja (*Multi-Objective Trade-Off*):** Kecepatan tinggi dapat meningkatkan keuntungan finansial, namun berbanding terbalik dengan keselamatan dan kenyamanan penumpang. Agen rasional harus mengoptimalkan fungsi utilitas gabungan yang menyeimbangkan keselamatan, legalitas, kenyamanan, dan efisiensi waktu.

---

### 3.3 Komparasi Matriks PEAS Berbagai Domain Sistem Cerdas Terapan

Tabel berikut merangkum spesifikasi formal PEAS untuk beragam domain kecerdasan buatan terapan di industri:

| Tipe Agen Cerdas | Performance Measure (P) | Environment (E) | Actuators (A) | Sensors (S) |
| :--- | :--- | :--- | :--- | :--- |
| **Sistem Diagnosis Medis (*Medical Diagnosis*)** | Pasien sehat/sembuh, meminimalkan biaya perawatan, meminimalkan efek samping toksik | Pasien, staf medis rumah sakit, laboratorium uji | Tampilan rekomendasi terapi, resep obat elektronik, rujukan uji lab | Keyboard input gejala pasien, pembaca data lab, rekam medis digital |
| **Sistem Analisis Citra Satelit (*Satellite Analysis*)** | Akurasi klasifikasi objek piksel lahan, luas cakupan area terpetakan | Orbit bumi, aliran citra optik & inframerah multispektral | Tampilan peta klasifikasi tematik, peringatan bencana | Kamera teleskop multispektral satelit, sensor radiometer |
| **Robot Pemilah Komponen (*Part-Picking Robot*)** | Persentase suku cadang terpilah benar per menit, minim kerusakan fisik part | Ban berjalan (*conveyor belt*), kotak suku cadang bervariasi | Lengan robot artikulasi, pencengkeram pneumatik (*gripper*) | Kamera video industri 3D, sensor jarak laser, sensor sentuhan fisis |
| **Pengontrol Kilang Minyak (*Refinery Controller*)** | Hasil produksi minyak murni maksimal, konsumsi energi minimal, keamanan ledakan | Unit distilasi kilang, pipa aliran fluida, pemanas suhu | Katup aliran pipa fluida, pompa tekanan, sakelar kontrol pemanas | Sensor suhu (*thermocouple*), sensor tekanan pipa, sensor aliran fluida |
| **Tutor Bahasa Inggris Interaktif (*English Tutor*)** | Peningkatan skor tes siswa, tingkat retensi memori materi, motivasi belajar | Siswa pengguna, basis data kurikulum dan tata bahasa | Tampilan latihan soal adaptif, umpan balik koreksi, sintesis suara | Keyboard ketikan siswa, mikrofon pengenal suara (*speech-to-text*) |

---

### Kuis Interaktif Subbab 3: Spesifikasi Formal Lingkungan Tugas: Kerangka Kerja PEAS

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-agent-quiz-subbab-03.html]]

---

## 4. Taksonomi Dimensi dan Sifat Lingkungan Tugas (Environment Types)

### 4.1 Tujuh Dimensi Ortogonal Sifat Lingkungan Tugas

Kompleksitas arsitektur program agen sangat ditentukan oleh sifat-sifat lingkungan tempat ia hidup. Russell & Norvig mengklasifikasikan lingkungan tugas ke dalam **tujuh dimensi dikotomis ortogonal**:

#### 1. Fully Observable vs Partially Observable (vs Unobservable)
- **Fully Observable (Teramati Penuh):** Sensor agen dapat mengakses seluruh keadaan (*complete state*) lingkungan secara akurat pada setiap titik waktu yang relevan dengan pemilihan tindakan. Contoh: Catur, Teka-teki Silang (*Crossword*).
- **Partially Observable (Teramati Sebagian):** Sensor agen terhalang oleh noise sensoris, jangkauan terbatas, atau informasi tersembunyi. Agen harus mempertahankan representasi internal (*belief state*) untuk memperkirakan keadaan dunia. Contoh: Mengemudi taksi di jalan raya, permainan Poker (kartu tertutup lawan).

![[ai-agent-rts-partially-observable-fog-04.png]]

> [!info] Analisis Teknis Kasus: Kabut Perang (Fog of War) dalam Game RTS
> Gambar di atas memperlihatkan antarmuka game strategi waktu nyata (*Real-Time Strategy - RTS*):
> - **Mekanisme Fog of War:** Area peta yang tidak berada dalam radius pandang unit kawan ditutupi oleh kabut hitam pekat (*fog of war*). Agen pemain tidak dapat melihat pergerakan pasukan musuh, pangkalan militer lawan, atau penumpukan sumber daya lawan secara langsung.
> - **Implikasi Arsitektural AI:** Lingkungan bersifat **Partially Observable**. Agen cerdas tidak dapat mengandalkan refleks sederhana; agen wajib memelihara memori internal berupa peta kemungkinan (*probabilistic belief state*), mengirimkan unit pengintai (*scouting units*) untuk mengumpulkan informasi, serta melakukan inferensi prediktif atas posisi dan taktik lawan.

- **Unobservable (Tidak Teramati):** Agen sama sekali tidak memiliki sensor ($S = \emptyset$). Agen harus bertindak secara membabi buta (*sensorless*) berdasarkan rencana tindakan yang menjamin keberhasilan di seluruh kemungkinan keadaan awal.

---

#### 2. Deterministic vs Stochastic (vs Strategic)
- **Deterministic (Deterministik):** Keadaan lingkungan berikutnya ($s_{t+1}$) sepenuhnya ditentukan oleh keadaan saat ini ($s_t$) dan tindakan yang dieksekusi oleh agen ($a_t$). Tidak ada ketidakpastian fisik. Contoh: Catur (tanpa jam).
- **Stochastic (Stokastik):** Terdapat ketidakpastian acak di mana aksi $a_t$ dapat menghasilkan beberapa kemungkinan keadaan masa depan yang diatur oleh distribusi probabilitas $P(s_{t+1} \mid s_t, a_t)$. Contoh: Mengemudi taksi (ban dapat selip tiba-tiba, kondisi mesin tak terduga).
- **Strategic (Strategis):** Jika lingkungan bersifat deterministik kecuali untuk tindakan yang diambil oleh agen cerdas lain. Contoh: Catur berhadapan dengan grandmaster.

---

#### 3. Episodic vs Sequential
- **Episodic (Episodik):** Pengalaman agen terbagi ke dalam fragmen-fragmen episode atomik yang saling independen. Persepsi diterima, satu aksi dipilih, dan kualitas aksi pada episode saat ini tidak mempengaruhi apakah aksi pada episode berikutnya akan sukses atau gagal. Contoh: Klasifikasi cacat suku cadang pada ban berjalan.
- **Sequential (Sekuensial):** Keputusan saat ini mempengaruhi seluruh kemungkinan keputusan dan keadaan di masa depan. Agen membutuhkan penalaran perencanaan jangka panjang (*planning & look-ahead*). Contoh: Catur, Mengemudi taksi.

---

#### 4. Static vs Dynamic vs Semidynamic
- **Static (Statis):** Lingkungan tidak mengalami perubahan sedikit pun saat agen sedang menghabiskan waktu untuk berpikir atau menghitung komputasi internal. Agen tidak perlu mengkhawatirkan berlalunya waktu. Contoh: Teka-teki silang, Sudoku.
- **Dynamic (Dinamis):** Lingkungan terus berubah secara independen sementara agen sedang memproses persepsi. Jika agen terlambat mengambil keputusan, keadaan lingkungan sudah berubah drastis. Contoh: Mengemudi taksi di jalan raya, mengendalikan pesawat terbang tempur.
- **Semidynamic (Semidinamis):** Keadaan fisik lingkungan tidak berubah seiring waktu berpikir agen, namun skor ukuran kinerja agen menurun seiring berjalannya waktu. Contoh: Catur dengan batasan waktu jam (*clock-timed chess*).

---

#### 5. Discrete vs Continuous
- **Discrete (Diskrit):** Keadaan lingkungan, representasi waktu, persepsi sensor, dan pilihan aksi memiliki batasan nilai yang terhingga dan terhitung (*finite and distinct*). Contoh: Catur (64 petak diskret, giliran langkah diskret).
- **Continuous (Kontinu):** Keadaan fisik lingkungan, aliran waktu, pembacaan sensor, dan kendali aktuator berupa bilangan riil kontinu. Contoh: Mengemudi taksi (kecepatan sudut setir kontinu, akselerasi pedal kontinu, koordinat GPS kontinu).

---

#### 6. Single-Agent vs Multiagent (Cooperative vs Competitive)
- **Single-Agent (Agen Tunggal):** Agen beroperasi sendirian di lingkungan tanpa adanya entitas lain yang memiliki tujuan komputasional mandiri. Objek fisik (seperti daun yang jatuh ditiup angin) diperlakukan sebagai hukum fisika acak, bukan agen cerdas. Contoh: Menyelesaikan labirin teka-teki, Crossword.
- **Multiagent (Multi-Agen):** Lingkungan dihuni oleh lebih dari satu agen cerdas yang saling berinteraksi:
  - **Competitive Multiagent (Kompetitif):** Agen saling bertolak belakang dalam ukuran kinerja; peningkatan utilitas agen A mengakibatkan penurunan utilitas agen B (*zero-sum game*). Contoh: Catur, Poker.
  - **Cooperative Multiagent (Kooperatif):** Agen saling bekerja sama untuk memaksimalkan ukuran kinerja bersama. Contoh: Armada taksi otonom yang berbagi rute untuk menghindari kemacetan kota.

---

#### 7. Known vs Unknown
- **Known (Diketahui):** Agen memahami secara pasti seluruh hukum fisika atau aturan permainan yang berlaku di lingkungan (*transition rules are fully given*). Contoh: Pemain catur yang memahami seluruh aturan legal bidak catur.
- **Unknown (Tidak Diketahui):** Agen dilemparkan ke lingkungan baru di mana hukum-hukum lingkungan tidak diketahui secara apriori; agen wajib bereksplorasi dan belajar dari coba-coba (*trial-and-error*) untuk memahami dinamika dunia. Contoh: Bermain video game baru tanpa membaca petunjuk aturan.

---

### 4.2 Analisis Mendalam Matriks Lingkungan Benchmark AIMA

![[ai-agent-task-environments-table-05.png]]

> [!info] Analisis Teknis Komparatif: Matriks Lingkungan Tugas Kanonikal AIMA (Figure 2.6)
> Gambar di atas mendokumentasikan tabulasi kanonikal Russell & Norvig yang memetakan beragam lingkungan benchmark AI ke dalam dimensi sifat lingkungan tugas. Matriks komparasi lengkap disajikan dalam tabel di bawah ini:

| Lingkungan Tugas | Observability | Determinism | Episodic/Sequential | Static/Dynamic | Discrete/Continuous | Agents |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Catur dengan Jam (*Chess with clock*)** | Fully observable | Deterministic | Sequential | Semi | Discrete | Multiagent |
| **Catur tanpa Jam (*Chess without clock*)** | Fully observable | Deterministic | Sequential | Static | Discrete | Multiagent |
| **Poker** | Partially observable | Stochastic | Sequential | Static | Discrete | Multiagent |
| **Backgammon** | Fully observable | Stochastic (dadu) | Sequential | Static | Discrete | Multiagent |
| **Mengemudi Taksi (*Taxi driving*)** | Partially observable | Stochastic | Sequential | Dynamic | Continuous | Multiagent |
| **Diagnosis Medis (*Medical diagnosis*)** | Partially observable | Stochastic | Sequential | Dynamic | Continuous | Single-agent |
| **Robot Pemilah (*Part-picking robot*)** | Partially observable | Stochastic | Episodic | Dynamic | Continuous | Single-agent |
| **Analisis Citra Satelit (*Satellite image*)** | Fully observable | Deterministic | Episodic | Semi | Continuous | Single-agent |
| **Pengontrol Kilang (*Refinery controller*)** | Partially observable | Stochastic | Sequential | Dynamic | Continuous | Single-agent |
| **Tutor Interaktif (*Interactive English tutor*)** | Partially observable | Stochastic | Sequential | Dynamic | Discrete | Multiagent |

> [!tip] Prinsip Rekayasa AI
> Kasus yang **paling mudah** diselesaikan adalah lingkungan yang bersifat: *Fully observable, Deterministic, Episodic, Static, Discrete, Single-agent*. Sebaliknya, tantangan paling kompleks dalam rekayasa AI dunia nyata (seperti taksi otonom) berada pada kutub: *Partially observable, Stochastic, Sequential, Dynamic, Continuous, Multiagent*.

---

### Kuis Interaktif Subbab 4: Taksonomi Dimensi dan Sifat Lingkungan Tugas

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-agent-quiz-subbab-04.html]]

---

## 5. Arsitektur dan Taksonomi Lima Tipe Agen Cerdas (Agent Types)

Russell & Norvig mengklasifikasikan arsitektur program agen ke dalam **lima konfigurasi struktural fundamental** dengan hierarki kecanggihan yang meningkat:

```mermaid
flowchart TD
    LA["<b>5. Learning Agents</b><br/>(Adaptasi, Eksplorasi, & Kritik Umpan Balik)"]
    UA["<b>4. Utility-Based Agents</b><br/>(Fungsi Utilitas Kontinu U(s) & MEU)"]
    GA["<b>3. Goal-Based Agents</b><br/>(Kondisi Tujuan, Perencanaan, & Search)"]
    MA["<b>2. Model-Based Reflex Agents</b><br/>(State Internal & Model Transisi Dunia)"]
    SA["<b>1. Simple Reflex Agents</b><br/>(Aturan Kondisi-Aksi If-Then Langsung)"]

    LA -->|Hierarki Evolusi & Ekstensi Fitur| UA
    UA -->|Hierarki Evolusi & Ekstensi Fitur| GA
    GA -->|Hierarki Evolusi & Ekstensi Fitur| MA
    MA -->|Hierarki Evolusi & Ekstensi Fitur| SA

    style LA fill:#2d1b4e,stroke:#a370f7,stroke-width:2px,color:#fff
    style UA fill:#1a365d,stroke:#63b3ed,stroke-width:2px,color:#fff
    style GA fill:#1c4532,stroke:#68d391,stroke-width:2px,color:#fff
    style MA fill:#44337a,stroke:#b794f4,stroke-width:2px,color:#fff
    style SA fill:#2d3748,stroke:#cbd5e0,stroke-width:2px,color:#fff
```

---

### 5.1 Arsitektur Agen Refleks Sederhana (Simple Reflex Agents)

Agen refleks sederhana merupakan bentuk agen paling primitif. Keputusan tindakan didasarkan semata-mata pada **persepsi saat ini (*current percept*)**, mengabaikan seluruh riwayat masa lalu.

![[ai-agent-simple-reflex-architecture-06.png]]

> [!info] Analisis Teknis Arsitektur: Simple Reflex Agent
> Diagram di atas mendemonstrasikan aliran pemrosesan data:
> 1. Sensor menerima stimulus dari lingkungan dan mengonversinya menjadi representasi internal *"What the world is like now"*.
> 2. Blok ini langsung terhubung dengan basis aturan **Condition-Action Rules** (aturan kondisi-aksi `if condition then action`).
> 3. Aturan yang cocok langsung memicu pemilihan aksi *"What action I should do now"*, yang dieksekusi oleh aktuator ke lingkungan.

#### Keterbatasan Fatal dan Solusi Randomisasi
- **Kegagalan Total pada Partially Observable:** Agen refleks sederhana hanya dapat bekerja dengan baik jika lingkungan bersifat **Fully Observable**. Jika lingkungan teramati sebagian, agen dapat terjebak dalam **loop tak berhingga (*infinite loop*)**.
- **Contoh Kasus Vakum Tanpa Sensor Lokasi:** Jika agen vakum tidak memiliki sensor penunjuk lokasi (ia hanya tahu petak saat ini `Dirty` atau `Clean`), dan aturan menyatakan: `if Clean then Move-Right`. Jika petak kanan juga bersih, agen akan terus bergerak ke kanan dan membentur dinding tanpa henti.
- **Mitigasi Randomisasi (*Randomized Behavior*):** Jika agen refleks sederhana menghadapi ketidakpastian lingkungan teramati sebagian, menyuntikkan keacakan probabilistik (*randomized action choice*) dapat membantu agen meloloskan diri dari jebakan infinite loop.

---

### 5.2 Arsitektur Agen Berbasis Model (Model-Based Reflex Agents)

Untuk mengatasi keterbatasan observasi parsial, agen harus memelihara **Keadaan Internal (*Internal State*)** di dalam memorinya guna melacak aspek-aspek dunia yang tidak teramati saat ini.

![[ai-agent-model-based-reflex-architecture-07.png]]

> [!info] Analisis Teknis Arsitektur: Model-Based Reflex Agent
> Diagram di atas mengilustrasikan penambahan dua blok pengetahuan kunci:
> 1. **How the world evolves (Model Transisi Dunia):** Pengetahuan tentang bagaimana dinamika lingkungan berubah secara independen dari agen (misal: kendaraan lain di depan mobil akan terus melaju ke depan).
> 2. **What my actions do (Model Efek Aksi):** Pengetahuan tentang bagaimana tindakan agen mempengaruhi lingkungan (misal: memutar setir ke kanan 30 derajat akan mengubah orientasi kendaraan ke jalur kanan).
> 3. **Pembaruan State Internal:** Sensor menerima persepsi baru $\to$ digabungkan dengan state internal sebelumnya dan kedua model pengetahuan $\to$ menghasilkan pembaruan keadaan dunia saat ini (*What the world is like now*). Barulah aturan *Condition-Action* dievaluasi untuk memilih tindakan.

Agen ini mampu mengingat bahwa petak A sebelumnya telah dibersihkan, sehingga ketika ia berada di petak B, ia tidak perlu kembali memeriksa petak A kecuali ada model yang menyatakan kotoran dapat muncul kembali secara acak.

---

### 5.3 Arsitektur Agen Berbasis Tujuan (Goal-Based Agents)

Mengetahui keadaan lingkungan saat ini belum tentu cukup untuk memutuskan apa yang harus dilakukan. Agen memerlukan informasi tentang **Tujuan (*Goal*)** yang ingin dicapai (misalnya: mencapai alamat tujuan penumpang taksi).

![[ai-agent-goal-based-architecture-08.png]]

> [!info] Analisis Teknis Arsitektur: Goal-Based Agent
> Diagram di atas memperlihatkan integrasi komponen tujuan:
> 1. Agen menggabungkan representasi keadaan saat ini dengan deskripsi eksplisit **Goals**.
> 2. Untuk memilih tindakan, agen mengevaluasi pertanyaan antisipatif: *"What it will be like if I do action A?"*
> 3. Mekanisme ini melibatkan teknik komputasi **Pencarian (*Search*)** dan **Perencanaan (*Planning*)** untuk menemukan sekuens tindakan masa depan yang mengantarkan agen dari keadaan awal menuju keadaan tujuan (*goal state*).
> 4. **Fleksibilitas Desain:** Keunggulan utama arsitektur ini dibanding agen refleks adalah fleksibilitasnya. Jika tujuan diubah (misal penumpang taksi mengganti rute tujuan di tengah jalan), program tidak perlu menulis ulang ribuan aturan kondisi-aksi; algoritma perencanaan cukup menghitung rute baru menuju tujuan yang baru.

---

### 5.4 Arsitektur Agen Berbasis Utilitas (Utility-Based Agents)

Tujuan (*goals*) hanya menyediakan dikotomi biner kasar antara *"sukses"* (tujuan tercapai) atau *"gagal"* (tujuan belum tercapai). Dalam banyak situasi nyata, terdapat banyak jalur alternatif menuju tujuan dengan kualitas kenyamanan, risiko, dan biaya yang berbeda-beda.

Di sinilah **Fungsi Utilitas (*Utility Function*)** diterapkan untuk mengukur derajat kebahagiaan (*degree of happiness*) atau preferensi relatif agen terhadap suatu keadaan tertentu.

![[ai-agent-utility-based-architecture-09.png]]

> [!info] Analisis Teknis Arsitektur: Utility-Based Agent
> Diagram di atas mendemonstrasikan evaluasi berbasis kepuasan utilitas:
> 1. Agen memetakan proyeksi keadaan masa depan (*What it will be like if I do action A*) ke dalam blok **Utility**.
> 2. Blok utilitas menjawab pertanyaan: *"How happy will I be in such a state?"*.
> 3. Agen dapat melakukan trade-off multikriteria (misalnya: rute taksi yang sedikit lebih lambat namun jauh lebih aman dan mulus akan dipilih dibanding rute cepat yang berbatu dan rawan tabrakan).

#### Formulasi Matematis Prinsip Maximum Expected Utility (MEU)
Ketika lingkungan bersifat stokastik dan tidak pasti, agen menghitung **Utilitas Harapan (*Expected Utility*)** untuk setiap kandidat tindakan $a \in \mathcal{A}$:

$$
\mathbb{E}[U(a)] = \sum_{s'} P(s' \mid s, a) \cdot U(s')
$$

Definisi variabel dan interpretasi formal:
- $\mathbb{E}[U(a)]$: Nilai skalar utilitas harapan dari pemilihan tindakan $a$ ketika agen berada pada keadaan $s$.
- $s'$: Kemungkinan keadaan hasil di masa depan ($s' \in \mathcal{S}$).
- $P(s' \mid s, a)$: Probabilitas transisi bersyarat bahwa lingkungan akan berpindah ke keadaan $s'$ jika agen mengeksekusi aksi $a$ pada keadaan $s$ (model transisi stokastik).
- $U(s')$: Nilai utilitas riil ($U: \mathcal{S} \to \mathbb{R}$) yang merefleksikan tingkat kepuasan intrinsik agen berada pada keadaan $s'$.

Sesuai kaidah rasionalitas keputusan, agen rasional memilih tindakan optimal $a^*$ yang memaksimalkan utilitas harapan:

$$
a^* = \arg\max_{a \in \mathcal{A}} \mathbb{E}[U(a)]
$$

---

### 5.5 Arsitektur Agen Pembelajar (Learning Agents)

Turing (1950) mengusulkan bahwa daripada merancang mesin cerdas secara manual dari nol, jauh lebih efektif merancang mesin yang mampu belajar sendiri dari pengalaman.

Arsitektur agen pembelajar memisahkan secara tegas antara aktivitas komputasi operasional dan aktivitas pembelajaran melalui **empat modul fungsional terdesentralisasi**:

![[ai-agent-learning-agent-architecture-10.png]]

> [!info] Analisis Teknis Arsitektur: Learning Agent
> Diagram di atas mendekomposisi agen pembelajar ke dalam empat komponen utama:
> 1. **Critic (Kritikus):** Menerima persepsi lingkungan dan mengevaluasi kinerja agen berdasarkan **standar kinerja eksternal (*performance standard*)** yang tetap. Kritik menghasilkan umpan balik evaluatif berupa sinyal reward/penalty (*feedback*) yang objektif kepada elemen pembelajar.
> 2. **Learning Element (Elemen Pembelajar):** Bertanggung jawab merancang perbaikan dan pembaruan terhadap basis pengetahuan. Elemen ini menerima umpan balik dari kritik dan merumuskan modifikasi terhadap elemen kinerja.
> 3. **Performance Element (Elemen Kinerja):** Komponen operasional yang bertanggung jawab memilih tindakan eksternal berdasarkan persepsi saat ini (ini adalah program agen lengkap pada empat tipe arsitektur sebelumnya).
> 4. **Problem Generator (Pembangkit Masalah):** Bertanggung jawab menyarankan tindakan-tindakan eksperimen baru (*exploratory actions*). Tindakan ini mungkin tampak suboptimal dalam jangka pendek, namun esensial untuk menemukan strategi baru yang jauh lebih unggul dalam jangka panjang (*trade-off eksplorasi vs eksploitasi*).

---

### Kuis Interaktif Subbab 5: Arsitektur dan Taksonomi Lima Tipe Agen Cerdas

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-agent-quiz-subbab-05.html]]

---

## Rangkuman Bab: Intelligent Agents

### Tujuan & Ruang Lingkup
Modul **Kuliah 02: Intelligent Agents** meletakkan fondasi metodologis AI modern dengan memformalkan agen sebagai entitas komputasi yang berinteraksi dalam loop tertutup bersama lingkungan tugasnya. Pembahasan merentang dari abstraksi matematis fungsi agen, ukuran kinerja objektif, kerangka rekayasa PEAS, taksonomi lingkungan tugas, hingga spektrum lima arsitektur agen.

### Ringkasan Komprehensif per Subbab
1. **Hakikat Agen dan Lingkungan:** Agen berinteraksi melalui sensor (persepsi) dan aktuator (aksi). Fungsi agen $f: \mathcal{P}^* \to \mathcal{A}$ adalah pemetaan matematis abstrak dari riwayat persepsi ke aksi, sedangkan program agen adalah implementasi konkret yang dieksekusi di atas arsitektur fisik.
2. **Konsep Rasionalitas:** Rasionalitas menuntut agen memaksimalkan ukuran kinerja yang diharapkan (*expected performance*), bukan kinerja aktual masa depan. Rasionalitas berbeda tegas dengan kemahatahuan (*omniscience*), serta menuntut otonomi dan pembelajaran.
3. **Spesifikasi Formal PEAS:** Sebelum merancang algoritma, perancang wajib mendefinisikan empat serangkai *Performance, Environment, Actuators, Sensors* (PEAS) yang menentukan ruang operasional agen.
4. **Taksonomi Lingkungan Tugas:** Kompleksitas rekayasa ditentukan oleh 7 dimensi sifat lingkungan: *observability*, *determinism*, *episodic/sequential*, *static/dynamic*, *discrete/continuous*, *single/multiagent*, dan *known/unknown*.
5. **Lima Tipe Arsitektur Agen:** Arsitektur berevolusi dari *Simple Reflex* (aturan `if-then` lokal), *Model-Based* (state internal & model dunia), *Goal-Based* (pencarian menuju tujuan), *Utility-Based* (optimasi trade-off preferensi kontinu & MEU), hingga *Learning Agents* (decoupling Kritik, Elemen Pembelajar, Elemen Kinerja, dan Pembangkit Masalah).

### Matriks Komparasi Lima Arsitektur Agen Cerdas

| Tipe Arsitektur Agen | Kebutuhan State Internal | Basis Pengetahuan Utama | Penanganan Observasi Parsial | Mekanisme Pemilihan Aksi |
| :--- | :--- | :--- | :--- | :--- |
| **Simple Reflex** | Tidak ada ($\mathcal{O}(1)$ memori) | Aturan Kondisi-Aksi (*if-then*) | Gagal / Rentan *Infinite Loop* | Pencocokan aturan persepsi saat ini |
| **Model-Based Reflex** | Memelihara *Internal State* | Model evolusi dunia & efek aksi | Mampu melacak bagian tak teramati | Evaluasi aturan atas *internal state* terkini |
| **Goal-Based** | Memelihara *Internal State* | Representasi kondisi tujuan (*goals*) | Mampu melacak & merencanakan | Algoritma *Search & Planning* menuju tujuan |
| **Utility-Based** | Memelihara *Internal State* | Fungsi utilitas skalar $U(s): \mathcal{S} \to \mathbb{R}$ | Mengelola probabilitas risiko | *Maximum Expected Utility (MEU)* |
| **Learning Agent** | Terdesentralisasi 4 modul | Modul kritik, pembelajar, & generator | Adaptif melalui coba-coba | Dipandu *Problem Generator* & *Critic Feedback* |

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik bab ini. Tuliskan analisis Anda di lembar interaktif berikut lalu bandingkan dengan rubrik penilaian resmi:

![[ai-agent-quiz-essay-akhir-bab.html]]

---

## Peta Konsep: Intelligent Agents

```mermaid
flowchart TD
    Root["<b>Kuliah 02: Intelligent Agents (Agen Cerdas)</b>"]

    Root --> B1["<b>1. Hakikat Agen & Interaksi Lingkungan</b>"]
    B1 --> B1_1["<b>Loop Agen-Lingkungan</b><br/>- Interaksi tertutup sensor-persepsi & aktuator-aksi<br/>- Hubungan formal: Agent = Architecture + Program<br/>- Arsitektur fisik mengeksekusi program agen konkret"]
    B1 --> B1_2["<b>Fungsi Agen Matematis</b><br/>- Pemetaan formal: f: P* -> A dari sekuens persepsi ke aksi<br/>- Tabulasi lookup rentan ledakan kombinatorial eksponensial<br/>- Diimplementasikan via program agen terkompresi efisien"]
    B1 --> B1_3["<b>Benchmark Vacuum-Cleaner</b><br/>- Model lingkungan diskret 2 petak (A dan B)<br/>- Persepsi: status lokasi & kebersihan [location, status]<br/>- Aksi primitif: Right, Left, Suck, NoOp"]

    Root --> B2["<b>2. Konsep Rasionalitas & Keberhasilan</b>"]
    B2 --> B2_1["<b>Empat Faktor Rasionalitas</b><br/>- Ukuran kinerja objektif eksternal yang terdefinisi<br/>- Pengetahuan awal perancang tentang dinamika dunia<br/>- Kapasitas aksi legal yang dapat dieksekusi aktuator<br/>- Riwayat sekuens persepsi yang dialami hingga saat ini"]
    B2 --> B2_2["<b>Rasionalitas vs Kemahatahuan</b><br/>- Rasionalitas memaksimalkan expected performance<br/>- Kemahatahuan menuntut kepastian actual outcome<br/>- Studi kasus Champs Elysees: rasional meski tertimpa kargo"]
    B2 --> B2_3["<b>Desain Ukuran Kinerja & Otonomi</b><br/>- Evaluasi hasil akhir state lingkungan, bukan gerak agen<br/>- Menghindari jebakan insentif sesat farming skor<br/>- Otonomi dibangun via pembelajaran berbasis pengalaman"]

    Root --> B3["<b>3. Spesifikasi Formal PEAS</b>"]
    B3 --> B3_1["<b>Dekonstruksi Kerangka PEAS</b><br/>- P (Performance): Tolok ukur keberhasilan kuantitatif<br/>- E (Environment): Medium operasional & entitas luar<br/>- A (Actuators): Perangkat fisik kendali keluaran aksi<br/>- S (Sensors): Transduser masukan penangkap stimulus"]
    B3 --> B3_2["<b>Studi Kasus Taksi Otonom</b><br/>- Performance: Keselamatan, kecepatan, legalitas, laba<br/>- Environment: Jalanan, lalu lintas, cuaca, pejalan kaki<br/>- Actuators: Kemudi, gas, rem, transmisi, sinyal, layar<br/>- Sensors: Kamera 360, LiDAR, Radar, GPS, IMU, sonar"]
    B3 --> B3_3["<b>Aplikasi Lintas Industri</b><br/>- Sistem Diagnosis Medis: Inferensi terapi & tes lab<br/>- Robot Pemilah: Konveyor industri & lengan pneumatik<br/>- Pengontrol Kilang: Pengendalian katup & sensor tekanan"]

    Root --> B4["<b>4. Taksonomi Lingkungan Tugas</b>"]
    B4 --> B4_1["<b>Tujuh Dimensi Ortogonal</b><br/>- Fully vs Partially Observable (isu kabut perang RTS)<br/>- Deterministic vs Stochastic (ketidakpastian probabilistik)<br/>- Episodic vs Sequential (rantai implikasi jangka panjang)<br/>- Static vs Dynamic vs Semidynamic (tekanan waktu komputasi)<br/>- Discrete vs Continuous (kondisi nilai terhingga vs riil)<br/>- Single-Agent vs Multiagent (kompetitif vs kooperatif)<br/>- Known vs Unknown (pemahaman hukum fisika dunia)"]
    B4 --> B4_2["<b>Analisis Spektrum Kompleksitas</b><br/>- Lingkungan termudah: Fully observable, static, discrete<br/>- Lingkungan tersulit: Partially observable, dynamic, continuous<br/>- Matriks AIMA: Pemetaan catur, poker, taksi, kilang minyak"]

    Root --> B5["<b>5. Lima Arsitektur Agen Cerdas</b>"]
    B5 --> B5_1["<b>Agen Refleks Sederhana & Berbasis Model</b><br/>- Simple Reflex: Aturan condition-action if-then lokal<br/>- Model-Based Reflex: State internal & model evolusi dunia<br/>- Mengatasi keterbatasan observasi parsial via memory state"]
    B5 --> B5_2["<b>Agen Berbasis Tujuan & Utilitas</b><br/>- Goal-Based: Search & planning menuju target state<br/>- Utility-Based: Fungsi utilitas kontinu U(s) -> R<br/>- Optimasi trade-off via Maximum Expected Utility (MEU)"]
    B5 --> B5_3["<b>Agen Pembelajar (Learning Agent)</b><br/>- Critic: Evaluasi kinerja terhadap standar eksternal<br/>- Learning Element: Memperbarui basis pengetahuan agen<br/>- Performance Element: Memilih aksi operasional harian<br/>- Problem Generator: Eksplorasi tindakan eksperimen baru"]
```

---

## 🏷️ Tag & Link Terkait Kuliah 02

- `#kecerdasan-buatan` `#kuliah-ai` `#intelligent-agents` `#rational-agents` `#peas` `#task-environments` `#simple-reflex` `#model-based` `#goal-based` `#utility-based` `#learning-agents` `#aima` `#russell-norvig`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan AI]], [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran (Uninformed Search)]], [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]], [[#📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)|Kuliah 06: Logical Agents dan Propositional Logic]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]

---
# **📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 03** mengkaji paradigma fundamental **Agen Pemecah Masalah (*Problem-Solving Agents*)** dan algoritma **Penelusuran Buta (*Uninformed / Blind Search*)** merujuk pada kurikulum kanonikal **UC Berkeley CS188** dan standar buku teks **Stuart Russell & Peter Norvig (*AIMA*)**. Modul ini membedah transisi penting dari agen refleks menuju **agen perencana (*planning agents*)** yang mengevaluasi konsekuensi masa depan (*"what if"*), metodologi **formalisasi lima elemen masalah pencarian**, serta pemisahan kritis antara **ruang keadaan fisik (*world state*)** dan **abstraksi ruang pencarian (*search state*)**. Selanjutnya, dianalisis perbedaan struktural antara **graf ruang keadaan** (*state space graph*) dan **pohon pencarian** (*search tree*), kerangka kerja umum **pencarian pohon (*Tree Search*)**, serta dekonstruksi mendalam terhadap algoritma penelusuran buta utama: **Depth-First Search (DFS)**, **Breadth-First Search (BFS)**, **Iterative Deepening Search (IDS)**, hingga **Uniform-Cost Search (UCS)**. Pembahasan ditutup dengan sintesis kerangka kerja penyatuan **"The One Queue"** dan evaluasi matriks kompleksitas 4 dimensi (*completeness, optimality, time, space*).

---

## 📑 Daftar Isi

- [[#1. Paradigma Problem-Solving Agents dan Formalisasi Pencarian|1. Paradigma Problem-Solving Agents dan Formalisasi Pencarian]]
  - [[#1.1 Transisi Paradigma: Dari Agen Refleks Menuju Agen Berbasis Perencanaan|1.1 Transisi Paradigma: Dari Agen Refleks Menuju Agen Berbasis Perencanaan]]
  - [[#1.2 Formalisasi Lima Elemen Masalah Pencarian (Search Problem Formulation)|1.2 Formalisasi Lima Elemen Masalah Pencarian (Search Problem Formulation)]]
  - [[#1.3 Abstraksi Ruang Keadaan: World State vs Search State|1.3 Abstraksi Ruang Keadaan: World State vs Search State]]
  - [[#Kuis Interaktif Subbab 1: Paradigma Problem-Solving Agents dan Formalisasi Pencarian|Kuis Interaktif Subbab 1]]
- [[#2. Ruang Keadaan vs Pohon Pencarian dan Kerangka Kerja Tree Search|2. Ruang Keadaan vs Pohon Pencarian dan Kerangka Kerja Tree Search]]
  - [[#2.1 Graf Ruang Keadaan vs Pohon Pencarian (State Space Graphs vs Search Trees)|2.1 Graf Ruang Keadaan vs Pohon Pencarian (State Space Graphs vs Search Trees)]]
  - [[#2.2 Anatomi Struktur Data Simpul Pencarian (Search Node Data Structure)|2.2 Anatomi Struktur Data Simpul Pencarian (Search Node Data Structure)]]
  - [[#2.3 Algoritma Umum Pencarian Pohon (General Tree Search) dan Fringe|2.3 Algoritma Umum Pencarian Pohon (General Tree Search) dan Fringe]]
  - [[#Kuis Interaktif Subbab 2: Ruang Keadaan vs Pohon Pencarian dan Kerangka Kerja Tree Search|Kuis Interaktif Subbab 2]]
- [[#3. Penelusuran Buta Pertama: Depth-First Search (DFS) dan Karakteristiknya|3. Penelusuran Buta Pertama: Depth-First Search (DFS) dan Karakteristiknya]]
  - [[#3.1 Mekanisme Operasional dan Struktur Data LIFO Stack|3.1 Mekanisme Operasional dan Struktur Data LIFO Stack]]
  - [[#3.2 Analisis Formal Empat Properti Evaluasi Algoritma DFS|3.2 Analisis Formal Empat Properti Evaluasi Algoritma DFS]]
  - [[#3.3 Penelusuran dengan Batas Kedalaman (Depth-Limited Search - DLS)|3.3 Penelusuran dengan Batas Kedalaman (Depth-Limited Search - DLS)]]
  - [[#Kuis Interaktif Subbab 3: Depth-First Search (DFS) dan Karakteristiknya|Kuis Interaktif Subbab 3]]
- [[#4. Penelusuran Buta Kedua & Ketiga: Breadth-First Search (BFS) dan Iterative Deepening Search (IDS)|4. Penelusuran Buta Kedua & Ketiga: Breadth-First Search (BFS) dan Iterative Deepening Search (IDS)]]
  - [[#4.1 Mekanisme Operasional BFS dan Struktur Data FIFO Queue|4.1 Mekanisme Operasional BFS dan Struktur Data FIFO Queue]]
  - [[#4.2 Analisis Properti BFS dan Krisis Ledakan Memori Eksponensial|4.2 Analisis Properti BFS dan Krisis Ledakan Memori Eksponensial]]
  - [[#4.3 Studi Komparasi: Kapan BFS Mengungguli DFS vs Kapan DFS Mengungguli BFS|4.3 Studi Komparasi: Kapan BFS Mengungguli DFS vs Kapan DFS Mengungguli BFS]]
  - [[#4.4 Iterative Deepening Search (IDS): Solusi Hibrida Memori Linier dan Waktu Optimal|4.4 Iterative Deepening Search (IDS): Solusi Hibrida Memori Linier dan Waktu Optimal]]
  - [[#Kuis Interaktif Subbab 4: Breadth-First Search (BFS) dan Iterative Deepening Search (IDS)|Kuis Interaktif Subbab 4]]
- [[#5. Penelusuran Sensitif Biaya: Uniform-Cost Search (UCS) dan Kerangka 'The One Queue'|5. Penelusuran Sensitif Biaya: Uniform-Cost Search (UCS) dan Kerangka 'The One Queue']]
  - [[#5.1 Keterbatasan BFS pada Graf Berbobot Heterogen (Cost-Sensitive Search)|5.1 Keterbatasan BFS pada Graf Berbobot Heterogen (Cost-Sensitive Search)]]
  - [[#5.2 Mekanisme Operasional UCS, Priority Queue, dan Kontur Biaya|5.2 Mekanisme Operasional UCS, Priority Queue, dan Kontur Biaya]]
  - [[#5.3 Analisis Properti UCS dan Kelemahan Kritis Kebutaan Radial|5.3 Analisis Properti UCS dan Kelemahan Kritis Kebutaan Radial]]
  - [[#5.4 Kerangka Kerja Penyatuan: Konsep Abstraksi 'The One Queue'|5.4 Kerangka Kerja Penyatuan: Konsep Abstraksi 'The One Queue']]
  - [[#5.5 Pemodelan Pencarian di Dunia Nyata (Search and Models)|5.5 Pemodelan Pencarian di Dunia Nyata (Search and Models)]]
  - [[#Kuis Interaktif Subbab 5: Uniform-Cost Search (UCS) dan Kerangka 'The One Queue'|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab: Uninformed Search Algorithms|Rangkuman Bab: Uninformed Search Algorithms]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif]]
- [[#Peta Konsep: Uninformed Search Algorithms|Peta Konsep: Uninformed Search Algorithms]]
- [[#🏷️ Tag & Link Terkait Kuliah 03|🏷️ Tag & Link Terkait Kuliah 03]]

---

## 1. Paradigma Problem-Solving Agents dan Formalisasi Pencarian

### 1.1 Transisi Paradigma: Dari Agen Refleks Menuju Agen Berbasis Perencanaan

Pada materi sebelumnya, kita membedah agen refleks (*reflex agents*) yang memetakan persepsi saat ini langsung ke tindakan melalui aturan *condition-action* (`if-then`). Agen refleks beroperasi dengan prinsip mengevaluasi **bagaimana kondisi dunia saat ini (*considers how the world IS*)**.

Namun, dalam lingkungan tugas yang kompleks di mana pemetaan keadaan-ke-tindakan terlalu besar untuk disimpan atau dipelajari, agen refleks menemui kegagalan fundamental. Agen membutuhkan paradigma penalaran tingkat lanjut: **Agen Berbasis Tujuan (*Goal-Based Agents*)**, yang secara khusus diimplementasikan sebagai **Agen Pemecah Masalah (*Problem-Solving Agents / Planning Agents*)**.

![[ai-search-reflex-vs-planning-01.png]]

> [!info] Analisis Teknis Arsitektur: Agen Perencana vs Agen Refleks
> Gambar di atas mendemonstrasikan perbedaan epistemik fundamental antara agen refleks dan agen perencana:
> 1. **Agen Refleks (Kiri):** Memilih tindakan secara reaktif. Jika sebuah aksi tampak legal saat ini, agen langsung melompat tanpa mempertimbangkan jurang maut di depannya. Agen refleks tidak memodelkan konsekuensi jangka panjang.
> 2. **Agen Perencana / Planning Agent (Kanan):** Mengajukan pertanyaan hipotetis *"What If?"*. Agen tidak langsung mengeksekusi tindakan ke dunia fisik, melainkan melakukan **simulasi komputasi internal** berbasis model transisi dunia. Agen mengevaluasi proyeksi keadaan masa depan (*"considers how the world WOULD BE"*) untuk memastikan apakah rangkaian tindakannya benar-benar mengantarkan pada tercapainya tujuan (*goal state*).
> 3. **Perencanaan Sebelum Bertindak (*Look-Ahead*):** Rangkaian keputusan diuji coba secara mental (*in simulation*) sebelum aktuator fisik menggerakkan langkah pertama di lingkungan nyata.

---

### 1.2 Formalisasi Lima Elemen Masalah Pencarian (Search Problem Formulation)

Sebuah masalah pencarian (*search problem*) didefinisikan secara formal melalui **lima komponen matematis terstruktur**:

1. **Keadaan Awal (*Initial State*) $s_0$:**
   Keadaan titik tolak tempat agen memulai operasinya di lingkungan tugas ($s_0 \in \mathcal{S}$).

2. **Himpunan Tindakan Legal (*Actions*) $\mathcal{A}(s)$:**
   Himpunan aksi legal yang dapat dieksekusi oleh agen ketika berada pada keadaan tertentu $s$:
   $$
   \mathcal{A}(s) = \{ a \mid a \text{ adalah aksi yang legal pada state } s \}
   $$

3. **Model Transisi / Fungsi Suksesor (*Transition Model / Successor Function*) $\text{Result}(s, a)$:**
   Deskripsi deterministik formal mengenai keadaan lingkungan hasil yang dicapai ketika aksi $a$ dieksekusi pada keadaan $s$:
   $$
   s' = \text{Result}(s, a)
   $$
   Pasangan aksi $a$ dan keadaan suksesor $s'$, beserta biaya transisinya, sering kali diabstraksikan sebagai pasangan $(\text{action}, \text{cost})$.

4. **Uji Tujuan (*Goal Test*) $G(s)$:**
   Fungsi uji predikat boolean yang menentukan apakah suatu keadaan $s$ memenuhi kriteria keadaan tujuan akhir yang diinginkan:
   $$
   G: \mathcal{S} \to \{\text{True}, \text{False}\}
   $$
   Uji tujuan dapat bersifat eksplisit (misalnya: $\text{state} = \text{Bucharest}$) atau bersifat implisit melalui kepuasan properti logis (misalnya: dalam catur, $\text{Checkmate}(s) = \text{True}$).

5. **Biaya Jalur (*Path Cost*) $g(n)$:**
   Fungsi objektif yang menetapkan biaya numerik terhadap lintasan tertentu. Dihitung sebagai jumlahan dari biaya langkah individual (*step costs*) $c(s, a, s')$:
   $$
   g(n) = \sum_{i=1}^{k} c(s_{i-1}, a_i, s_i)
   $$
   Definisi variabel dan interpretasi formal:
   - $s_0, s_1, \dots, s_k$: Urutan rantai keadaan sepanjang lintasan dari keadaan awal $s_0$ menuju simpul $n = s_k$.
   - $a_i$: Tindakan yang dieksekusi pada keadaan $s_{i-1}$ untuk bertransisi ke $s_i$.
   - $c(s_{i-1}, a_i, s_i)$: Biaya non-negatif yang dikeluarkan untuk mengeksekusi transisi tersebut (misal: jarak geografis dalam kilometer, waktu tempuh dalam detik, atau konsumsi energi bahan bakar).

> [!important] Definisi Solusi Pencarian
> **Solusi (*Solution*)** dari sebuah masalah pencarian adalah **sebuah sekuens tindakan legal** $\langle a_1, a_2, \dots, a_k \rangle$ yang mentransformasikan keadaan awal $s_0$ menjadi salah satu keadaan tujuan $s_k$ di mana $G(s_k) = \text{True}$.
> Sebuah **Solusi Optimal (*Optimal Solution*)** adalah solusi yang memiliki nilai biaya jalur total $g(n)$ terendah di antara seluruh kemungkinan solusi yang ada.

#### Studi Kasus Formal: Penelusuran Rute Kota di Romania

![[ai-search-romania-graph-02.png]]

> [!info] Analisis Teknis Kasus: Formulasi Peta Romania
> Gambar di atas menyajikan peta jaringan jalan antar-kota di Romania yang menjadi tolak ukur klasik AIMA:
> - **Initial State ($s_0$):** Kota `Arad`.
> - **Actions $\mathcal{A}(s)$:** Perjalanan ke kota-kota tetangga yang terhubung langsung melalui jalan raya. Contoh: $\mathcal{A}(\text{Arad}) = \{\text{Go(Zerind)}, \text{Go(Sibiu)}, \text{Go(Timisoara)}\}$.
> - **Transition Model:** $\text{Result}(\text{Arad}, \text{Go(Zerind)}) = \text{Zerind}$.
> - **Goal Test $G(s)$:** Apakah $s == \text{Bucharest}$?
> - **Path Cost $g(n)$:** Jumlahan jarak fisik jalan raya (panjang ruas jalan dalam kilometer). Contoh: $c(\text{Arad}, \text{Go(Sibiu)}, \text{Sibiu}) = 140\text{ km}$.
> - **Tantangan Pencarian:** Menemukan sekuens rute jalan raya yang menghubungkan `Arad` ke `Bucharest` dengan total jarak tempuh minimum.

---

### 1.3 Abstraksi Ruang Keadaan: World State vs Search State

Salah satu prinsip rekayasa kecerdasan buatan paling fundamental adalah **Abstraksi (*Abstraction*)**. Ruang keadaan pencarian (*Search State*) bukanlah replika lengkap dari kondisi fisik dunia (*World State*).

| Dimensi | Keadaan Dunia (*World State*) | Keadaan Pencarian (*Search State*) |
| :--- | :--- | :--- |
| **Cakupan Detail** | Mencakup seluruh variabel mikroskopis lingkungan nyata tanpa kecuali. | Hanya menyimpan variabel-variabel esensial yang diperlukan untuk perencanaan menuju tujuan. |
| **Kompleksitas** | Berukuran sangat masif atau bahkan kontinu tak berhingga ($\infty$). | Berukuran terkompresi dan terbatas agar komputasi algoritma feasible. |
| **Relevansi Aksi** | Menyimpan variabel statis atau independen (suhu udara, warna mobil lain, dll). | Mengeliminasi seluruh detail yang tidak terpengaruh oleh aksi agen. |

![[ai-search-state-space-abstraction-03.png]]

> [!info] Analisis Teknis Abstraksi: Kasus Dunia Game Pacman
> Gambar di atas mendemonstrasikan bagaimana perumusan masalah menentukan struktur ruang keadaan pencarian:
> 1. **World State Lengkap:** Mengharuskan penyimpanan posisi Pacman, arah hadap Pacman, status boolean setiap butir makanan (*food pellets*), posisi setiap hantu, dan mode ketakutan hantu.
> 2. **Masalah 1 — Pathing (Mencari Rute Navigasi):**
>    - Tujuan: Bergerak dari titik awal ke titik koordinat tujuan $(x, y) = \text{END}$.
>    - **Search State Abstraksi:** Cukup merepresentasikan pasangan koordinat integer posisi Pacman:
>      $$
>      \text{State}_{\text{pathing}} = (x, y)
>      $$
>    - Variabel lain (apakah makanan dimakan, ke mana hantu bergerak) diabaikan sepenuhnya dalam model pencarian rute murni.
> 3. **Masalah 2 — Eat-All-Dots (Memakan Seluruh Makanan):**
>    - Tujuan: Menghabiskan seluruh makanan di labirin.
>    - **Search State Abstraksi:** Wajib melacak koordinat Pacman sekaligus status boolean dari setiap makanan:
>      $$
>      \text{State}_{\text{eat-all-dots}} = \big((x, y), (\text{dot}_1, \text{dot}_2, \dots, \text{dot}_N)\big)
>      $$

#### Analisis Kuantitatif Eksplosi Ukuran Ruang Keadaan
Perhatikan perhitungan eksponensial ruang keadaan pada labirin Pacman dengan $120$ posisi petak legal, $30$ butir makanan, $2$ hantu (masing-masing memiliki 12 kemungkinan posisi), dan 4 orientasi arah Pacman ($\text{NSEW}$):
1. **Total World States:**
   $$
   |\mathcal{S}_{\text{world}}| = 120 \times 2^{30} \times (12)^2 \times 4 \approx 7.42 \times 10^{13} \text{ keadaan}
   $$
2. **Search States untuk Masalah Pathing:**
   $$
   |\mathcal{S}_{\text{pathing}}| = 120 \text{ keadaan}
   $$
3. **Search States untuk Masalah Eat-All-Dots:**
   $$
   |\mathcal{S}_{\text{eat-all-dots}}| = 120 \times 2^{30} \approx 1.28 \times 10^{11} \text{ keadaan}
   $$

Perhitungan ini membuktikan bahwa tanpa abstraksi yang tepat, masalah pencarian sederhana dapat meledak menjadi ruang keadaan raksasa yang mustahil diselesaikan oleh memori komputasi manapun.

---

### Kuis Interaktif Subbab 1: Paradigma Problem-Solving Agents dan Formalisasi Pencarian

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-search-quiz-subbab-01.html]]

---

## 2. Ruang Keadaan vs Pohon Pencarian dan Kerangka Kerja Tree Search

### 2.1 Graf Ruang Keadaan vs Pohon Pencarian (State Space Graphs vs Search Trees)

Perbedaan mendasar antara representasi graf ruang keadaan (*State Space Graph*) dan pohon pencarian (*Search Tree*) merupakan fondasi analitis terpenting dalam pemahaman algoritma penelusuran:

![[ai-search-graph-vs-tree-04.png]]

> [!info] Analisis Teknis Komparatif: Graf Ruang Keadaan vs Pohon Pencarian
> Gambar di atas mengilustrasikan distingsi ontologis antara kedua struktur data:
> 1. **Graf Ruang Keadaan (Kiri):**
>    - Merepresentasikan topologi matematis lingkungan masalah pencarian secara utuh.
>    - **Sifat Tunggal:** Di dalam graf ruang keadaan, **setiap keadaan (*state*) hanya muncul tepat satu kali (*each state occurs only once*)**.
>    - Busur berarah (*directed edges*) merepresentasikan transisi aksi legal yang menghubungkan satu keadaan ke keadaan suksesornya.
>    - Ukuran graf ruang keadaan dibatasi oleh total kardinalitas $|\mathcal{S}|$.
> 2. **Pohon Pencarian / Search Tree (Kanan):**
>    - Merepresentasikan proses eksplorasi rencana hipotetis oleh agen.
>    - **Sifat Rencana/Lintasan:** **Setiap simpul (*node*) di dalam pohon pencarian merepresentasikan sebuah JALUR LENGKAP (*entire path*) dari simpul awal ke keadaan tersebut**.
>    - Oleh karena itu, suatu keadaan fisik yang sama dapat muncul berkali-kali pada cabang-cabang pohon yang berbeda.
>    - Pohon pencarian dibangun secara bertahap (*on-demand*) selama proses komputasi berlangsung.

#### Bahaya Siklus dan Pohon Pencarian Tak Hingga

![[ai-search-infinite-cycles-05.png]]

> [!info] Analisis Teknis: Graf 4 Simpul Menghasilkan Pohon Berukuran Tak Hingga
> Perhatikan graf mini pada gambar di atas yang hanya terdiri dari 4 simpul: $\{S, a, b, G\}$.
> - Terdapat jalur bolak-balik berbobot siklus antara simpul $a$ dan $b$ ($a \to b$ dan $b \to a$).
> - Jika algoritma pencarian pohon murni (*Tree Search*) dieksekusi dari simpul awal $S$, maka cabang pohon akan terus bercabang tanpa henti:
>   $$
>   S \to a \to b \to a \to b \to a \dots
>   $$
> - **Konsekuensi Kritis:** Meskipun graf ruang keadaan berukuran sangat kecil (hanya 4 simpul), ukuran pohon pencarian yang dibangkitkan bernilai **tak hingga ($\infty$)**! Inilah yang melatarbelakangi mengapa algoritma pencarian wajib memiliki mekanisme deteksi siklus (*graph search with explored set*).

---

### 2.2 Anatomi Struktur Data Simpul Pencarian (Search Node Data Structure)

Dalam implementasi perangkat lunak, sebuah **simpul pencarian (*search node*)** adalah struktur data komposit yang menampung 5 atribut utama:

$$
\text{Node}(n) = \langle \text{State}, \text{Parent}, \text{Action}, \text{PathCost}, \text{Depth} \rangle
$$

Definisi variabel dan interpretasi:
- $n.\text{State}$: Keadaan fisik ruang pencarian yang diasosiasikan dengan simpul ini ($s \in \mathcal{S}$).
- $n.\text{Parent}$: Penunjuk (*pointer*) ke simpul induk yang membangkitkan simpul $n$. Digunakan untuk merekonstruksi sekuens aksi solusi (*backtracking*) ketika tujuan ditemukan.
- $n.\text{Action}$: Tindakan yang dieksekusi oleh simpul induk untuk menghasilkan simpul $n$.
- $n.\text{PathCost}$ ($g(n)$): Akumulasi total biaya langkah dari simpul akar hingga mencapai simpul $n$.
- $n.\text{Depth}$ ($d(n)$): Jumlah langkah/hop dari akar ke simpul $n$ (akar memiliki kedalaman $d=0$).

---

### 2.3 Algoritma Umum Pencarian Pohon (General Tree Search) dan Fringe

Kerangka kerja umum algoritma pencarian pohon diabstraksikan melalui fungsi kanonikal **TREE-SEARCH**:

![[ai-search-general-tree-search-06.png]]

> [!info] Analisis Teknis Algoritma: Kerangka Kerja Tree Search Kanonikal
> Gambar di atas menyajikan pseudocode standar penelusuran pohon:
> 1. **Inisialisasi:** Pohon pencarian diinisialisasi menggunakan keadaan awal masalah ($s_0$). Simpul akar dimasukkan ke dalam antrean kandidat yang disebut **Fringe** (atau **Frontier**).
> 2. **Loop Iteratif:**
>    - Jika Fringe kosong, kembalikan sinyal kegagalan (*failure*).
>    - Pilih dan keluarkan sebuah simpul daun dari Fringe berdasarkan **Strategi Eksplorasi (*Exploration Strategy*)**.
>    - **Goal Test:** Uji apakah simpul tersebut merupakan keadaan tujuan. Jika ya, rekonstruksi dan kembalikan solusi rencana.
>    - **Ekspansi (*Expansion*):** Jika bukan tujuan, terapkan fungsi suksesor untuk membangkitkan seluruh simpul anak (*children nodes*), lalu masukkan simpul-simpul anak tersebut ke dalam Fringe.

#### Tiga Konsep Inti dalam Pencarian
- **Fringe (Frontier):** Struktur data antrean yang menampung seluruh simpul daun yang saat ini telah dibangkitkan namun belum diekspansi.
- **Ekspansi Simpul (*Node Expansion*):** Proses menerapkan model transisi pada suatu simpul untuk menghasilkan seluruh simpul suksesor legalnya.
- **Strategi Eksplorasi (*Exploration Strategy*):** Aturan penentuan simpul mana di dalam Fringe yang harus dipilih terlebih dahulu untuk diekspansi. **Perbedaan strategi inilah yang membedakan satu algoritma pencarian dari algoritma lainnya.**

---

### Kuis Interaktif Subbab 2: Ruang Keadaan vs Pohon Pencarian dan Kerangka Kerja Tree Search

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-search-quiz-subbab-02.html]]

---

## 3. Penelusuran Buta Pertama: Depth-First Search (DFS) dan Karakteristiknya

### 3.1 Mekanisme Operasional dan Struktur Data LIFO Stack

**Depth-First Search (DFS)** adalah algoritma penelusuran buta yang mengadopsi strategi eksplorasi agresif: **selalu mengekspansi simpul terdalam yang ada di dalam fringe terlebih dahulu (*expand a deepest node first*)**.

Secara operasional, DFS mengimplementasikan struktur data Fringe menggunakan **Stack LIFO (*Last-In, First-Out*)**.

![[ai-search-dfs-trace-07.png]]

> [!info] Analisis Teknis Eksekusi: Penelusuran Cabang Terdalam DFS
> Diagram di atas mendokumentasikan pohon eksekusi DFS:
> 1. Dari akar $S$, DFS membangkitkan anak-anaknya. Simpul $d$ dipilih dan langsung ditelusuri ke bawah (*deepest node*).
> 2. Dari $d$, DFS memilih anak paling kiri $b$, lalu menukik lebih dalam ke $a$.
> 3. Ketika cabang mencapai jalan buntu (*dead end*), algoritma melakukan penelusuran balik (*backtracking*) ke simpul cabang terdekat yang masih memiliki anak yang belum diekspansi.
> 4. **Karakteristik Penelusuran:** DFS selalu menelusuri cabang paling kiri (*left prefix of the tree*) hingga batas dasar sebelum mempertimbangkan cabang kanan.

---

### 3.2 Analisis Formal Empat Properti Evaluasi Algoritma DFS

Dalam AI, performa algoritma pencarian diukur secara kuantitatif melalui **empat metrik evaluasi baku**:

1. **Kelengkapan (*Completeness*): Apakah algoritma dijamin menemukan solusi jika solusi memang ada?**
   - **Pada Tree Search:** **TIDAK LENGKAP**. Jika ruang keadaan memuat siklus (graf bersiklus), DFS dapat terjebak dalam jalur loop tak terhingga tanpa pernah mencapai simpul tujuan di cabang lain. DFS juga gagal jika pohon memiliki kedalaman tak terhingga ($m = \infty$).
   - **Pada Graph Search (dengan Deteksi Siklus):** Lengkap jika ruang keadaan bersifat berhingga.

2. **Optimalitas (*Optimality*): Apakah algoritma dijamin menemukan solusi dengan biaya terendah?**
   - **TIDAK OPTIMAL**. DFS akan mengembalikan solusi pertama yang ditemukannya pada cabang paling kiri (*leftmost solution*), tanpa memedulikan apakah solusi tersebut membutuhkan 1.000 langkah atau berbiaya sangat mahal, meskipun terdapat solusi optimal yang hanya berjarak 2 langkah di cabang kanan.

3. **Kompleksitas Waktu (*Time Complexity*):**
   - Dalam kasus terburuk di mana solusi berada pada daun pohon paling kanan di kedalaman maksimum $m$, DFS harus membangkitkan seluruh simpul pohon.
   - Jika faktor percabangan maksimum adalah $b$ dan kedalaman maksimum adalah $m$:
     $$
     T(\text{DFS}) = 1 + b + b^2 + \dots + b^m = \mathcal{O}(b^m)
     $$
     Definisi variabel:
     - $b$: Faktor percabangan (*branching factor*), yaitu jumlah maksimum anak legal per simpul.
     - $m$: Kedalaman maksimum pohon pencarian (*maximum depth of the state space*).

4. **Kompleksitas Ruang (*Space Complexity*):**
   - **KEUNGGULAN TERBESAR DFS.** DFS hanya perlu menyimpan simpul-simpul sepanjang jalur tunggal dari akar ke simpul saat ini, ditambah simpul-simpul saudara (*siblings*) yang belum diekspansi pada setiap level.
   - Kompleksitas memori DFS bersifat **linier**:
     $$
     S(\text{DFS}) = \mathcal{O}(b \cdot m)
     $$
     Efisiensi memori linier ini memungkinkan DFS dijalankan pada masalah-masalah di mana BFS mengalami kehabisan memori (*out of memory*).

---

### 3.3 Penelusuran dengan Batas Kedalaman (Depth-Limited Search - DLS)

Untuk mengatasi kelemahan fatal DFS yang dapat tersesat pada cabang tak terhingga ($m = \infty$), dirancang varian **Depth-Limited Search (DLS)**.

- **Prinsip:** Menetapkan batas kedalaman parameter cutoff tetap $\ell$ (*depth limit*). Simpul pada kedalaman $d = \ell$ diperlakukan seolah-olah tidak memiliki anak (*dead end*).
- **Kompleksitas:** Waktu $\mathcal{O}(b^\ell)$ dan memori $\mathcal{O}(b \cdot \ell)$.
- **Dilema Penentuan $\ell$:** Jika kita memilih $\ell < d$ (di mana $d$ adalah kedalaman solusi terdangkal), algoritma menjadi tidak lengkap (*fails to find solution*). Jika kita memilih $\ell > d$, algoritma tetap tidak optimal.

---

### Kuis Interaktif Subbab 3: Depth-First Search (DFS) dan Karakteristiknya

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-search-quiz-subbab-03.html]]

---

## 4. Penelusuran Buta Kedua & Ketiga: Breadth-First Search (BFS) dan Iterative Deepening Search (IDS)

### 4.1 Mekanisme Operasional BFS dan Struktur Data FIFO Queue

Berbeda secara diametral dengan DFS, **Breadth-First Search (BFS)** mengadopsi strategi eksplorasi lapis demi lapis: **selalu mengekspansi simpul paling dangkal yang ada di dalam fringe terlebih dahulu (*expand a shallowest node first*)**.

Secara operasional, BFS mengimplementasikan struktur data Fringe menggunakan **Antrean FIFO (*First-In, First-Out Queue*)**.

![[ai-search-bfs-tiers-08.png]]

> [!info] Analisis Teknis Eksekusi: Eksplorasi Berjenjang Tiers BFS
> Diagram di atas memperlihatkan gelombang pencarian BFS:
> 1. Dari akar $S$ (Tier 0), simpul anak $d, e, p$ dibangkitkan dan masuk ke antrean FIFO (Tier 1).
> 2. Seluruh simpul pada Tier 1 ($d, e, p$) harus selesai diekspansi sebelum algoritma diizinkan memproses simpul mana pun pada Tier 2 ($b, c, e, h, r, q$).
> 3. Gelombang pencarian menyebar secara horizontal membentuk lapisan konsentris (*search tiers*) yang turun satu kedalaman demi satu kedalaman.

---

### 4.2 Analisis Properti BFS dan Krisis Ledakan Memori Eksponensial

Evaluasi formal algoritma BFS:
1. **Kelengkapan (*Completeness*):** **LENGKAP**. Jika solusi berada pada kedalaman berhingga $s$, BFS dijamin pasti menemukan solusi tersebut.
2. **Optimalitas (*Optimality*):** **OPTIMAL JIKA BIAYA LANGKAH SERAGAM**. Jika seluruh aksi memiliki biaya langkah identik (misal $c = 1$), kedalaman terkecil $s$ otomatis merupakan lintasan berbiaya minimum.
3. **Kompleksitas Waktu:**
   $$
   T(\text{BFS}) = 1 + b + b^2 + \dots + b^s = \mathcal{O}(b^s)
   $$
   di mana $s$ adalah kedalaman solusi terdangkal (*depth of the shallowest solution*).
4. **Kompleksitas Ruang:**
   $$
   S(\text{BFS}) = \mathcal{O}(b^s)
   $$
   Fringe BFS harus menampung seluruh simpul pada tier terbawah yang dieksplorasi.

#### Krisis Memori Eksponensial: Bedah Tabel Figure 3.13 AIMA

![[ai-search-bfs-complexity-table-09.png]]

> [!info] Analisis Teknis Komparatif: Ledakan Memori BFS (Figure 3.13 AIMA)
> Tabel di atas mendokumentasikan estimasi kebutuhan waktu dan memori BFS dengan asumsi faktor percabangan $b = 10$, kecepatan pemrosesan $100.000$ simpul/detik, dan alokasi memori $1.000$ byte/simpul:
> - **Kedalaman $s = 2$:** $110$ simpul $\to 1.1$ milidetik $\to 107$ Kilobytes.
> - **Kedalaman $s = 6$:** $10^6$ simpul $\to 11$ detik $\to 1$ Gigabyte.
> - **Kedalaman $s = 10$:** $10^{10}$ simpul $\to 31$ jam $\to$ **10 Terabytes**.
> - **Kedalaman $s = 14$:** $10^{14}$ simpul $\to 35$ tahun $\to$ **99 Petabytes**.
> - **Kedalaman $s = 16$:** $10^{16}$ simpul $\to 3.500$ tahun $\to$ **10 Exabytes**.
>
> **Kesimpulan Kritis Rekayasa:** Kelemahan paling mematikan dari BFS **BUKANLAH WAKTU KOMPUTASI, MELAINKAN MEMORI**. Komputer modern akan mengalami *Out-Of-Memory Crash* (kolaps RAM) pada kedalaman $s \ge 10$ jauh sebelum CPU kehabisan waktu.

---

### 4.3 Studi Komparasi: Kapan BFS Mengungguli DFS vs Kapan DFS Mengungguli BFS

| Kondisi Masalah | Pemenang Komparasi | Rasionalisasi Ilmiah |
| :--- | :--- | :--- |
| **Solusi Berada di Kedalaman Dangkal ($s \ll m$)** | **BFS Unggul Mutlak** | BFS langsung menemukan solusi pada tier atas, sementara DFS dapat tersesat ribuan level ke cabang kiri yang salah. |
| **Pohon Sangat Dalam atau Tak Hingga ($m \to \infty$)** | **BFS Unggul Mutlak** | DFS akan terjebak dalam cabang tak berhingga (*infinite descent*), sedangkan BFS dijamin selesai pada kedalaman berhingga $s$. |
| **Keterbatasan Memori RAM Kritis** | **DFS Unggul Mutlak** | DFS hanya memakan memori linier $\mathcal{O}(b \cdot m)$ (megabytes), sedangkan BFS meledak secara eksponensial $\mathcal{O}(b^s)$ (terabytes/petabytes). |
| **Seluruh Jalur Menuju Solusi di Daun yang Sama** | **DFS Unggul** | DFS langsung mencapai solusi di kedalaman daun tanpa membuang waktu membangkitkan ribuan simpul saudara di level atas. |

---

### 4.4 Iterative Deepening Search (IDS): Solusi Hibrida Memori Linier dan Waktu Optimal

Untuk mengatasi dilema klasik antara memori linier DFS dan optimalitas BFS, dirancang algoritma hibrida: **Iterative Deepening Search (IDS / IDDFS)**.

![[ai-search-iterative-deepening-10.png]]

> [!info] Analisis Teknis: Prinsip Kerja Iterative Deepening Search
> Gambar di atas mendemonstrasikan strategi bertingkat IDS:
> 1. **Mekanisme Iterasi:** IDS mengeksekusi algoritma Depth-Limited Search (DLS) secara berulang dengan batas kedalaman limit $\ell$ yang dinaikkan secara bertahap:
>    - Iterasi 1: Jalankan DLS dengan limit $\ell = 0$.
>    - Iterasi 2: Jalankan DLS dengan limit $\ell = 1$.
>    - Iterasi 3: Jalankan DLS dengan limit $\ell = 2$, dan seterusnya hingga solusi pada kedalaman $d$ ditemukan.
> 2. **Karakteristik Hibrida:**
>    - Menggunakan mesin DFS di setiap iterasinya $\to$ **Kebutuhan Memori Linier $\mathcal{O}(b \cdot d)$**.
>    - Mengeksplorasi pohon lapis demi lapis $\to$ **Lengkap dan Optimal seperti BFS**.

#### Analisis Matematis Redundansi Re-ekspansi Simpul
Kritik intuitif yang sering diajukan terhadap IDS adalah: *"Bukankah mengekspansi ulang simpul-simpul level atas berkali-kali merupakan pemborosan komputasi yang masif?"*

Mari kita bedah secara matematis jumlah simpul yang diekspansi:
- **Jumlah Total Simpul yang Dibangkitkan oleh IDS:**
  Simpul pada kedalaman 1 dibangkitkan $d$ kali, simpul pada kedalaman 2 dibangkitkan $d-1$ kali, hingga simpul pada kedalaman $d$ dibangkitkan 1 kali:
  $$
  N(\text{IDS}) = (d)b^1 + (d-1)b^2 + (d-2)b^3 + \dots + 1 \cdot b^d
  $$
- **Jumlah Total Simpul yang Dibangkitkan oleh BFS:**
  $$
  N(\text{BFS}) = b^1 + b^2 + b^3 + \dots + b^d
  $$

Mari kita hitung untuk kasus $b = 10$ dan $d = 5$:
$$
N(\text{BFS}) = 10 + 100 + 1.000 + 10.000 + 100.000 = 111.110 \text{ simpul}
$$
$$
N(\text{IDS}) = 5(10) + 4(100) + 3(1.000) + 2(10.000) + 1(100.000) = 123.450 \text{ simpul}
$$

Rasio overhead perbandingan:
$$
\frac{N(\text{IDS})}{N(\text{BFS})} = \frac{123.450}{111.110} \approx 1.11
$$

> [!tip] Temuan Paradoks Redundansi IDS
> Overhead komputasi redundansi IDS **hanya sekitar 11%**! Mengapa? Karena dalam pohon eksponensial dengan basis $b \ge 2$, **sebagian besar simpul terkonsentrasi di level paling bawah ($b^d$)**. Kerja di level-level atas praktis dapat diabaikan.
> Dengan membayar biaya tambahan waktu yang sangat kecil (~11%), IDS memangkas kebutuhan memori dari puluhan Gigabytes menjadi beberapa Kilobytes. Oleh karena itu, **IDS adalah algoritma penelusuran buta pilihan utama (*method of choice*) ketika ruang pencarian berukuran besar dan kedalaman solusi tidak diketahui secara apriori.**

---

### Kuis Interaktif Subbab 4: Breadth-First Search (BFS) dan Iterative Deepening Search (IDS)

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-search-quiz-subbab-04.html]]

---

## 5. Penelusuran Sensitif Biaya: Uniform-Cost Search (UCS) dan Kerangka 'The One Queue'

### 5.1 Keterbatasan BFS pada Graf Berbobot Heterogen (Cost-Sensitive Search)

BFS menjamin solusi optimal **HANYA JIKA** setiap langkah aksi memiliki bobot biaya yang seragam identik ($c = 1$). Dalam dunia nyata, jalan tol memiliki tarif dan jarak berbeda, jalur kereta memiliki durasi berbeda, dan setiap manuver robot menghabiskan daya baterai bervariasi.

Pada graf dengan biaya langkah heterogen, jalur dengan **jumlah langkah paling sedikit (*fewest actions*)** belum tentu merupakan jalur dengan **biaya total terendah (*least total cost*)**. BFS akan memilih jalan pintas 1 langkah berbiaya 100 daripada jalur 3 langkah berbiaya $1 + 1 + 1 = 3$.

---

### 5.2 Mekanisme Operasional UCS, Priority Queue, dan Kontur Biaya

**Uniform-Cost Search (UCS)** (dikenal dalam ilmu komputer teoretis sebagai varian dari Algoritma Dijkstra) memecahkan masalah ini dengan mengubah strategi ekspansi: **selalu mengekspansi simpul dengan akumulasi biaya jalur $g(n)$ terendah (*expand a cheapest node first*)**.

Secara operasional, UCS mengimplementasikan Fringe menggunakan **Antrean Prioritas (*Priority Queue / Min-Heap*)**, di mana kunci prioritas setiap simpul adalah nilai biaya jalur kumulatifnya:
$$
\text{Priority}(n) = g(n) = \sum_{i=1}^k c(s_{i-1}, a_i, s_i)
$$

![[ai-search-ucs-cost-contours-11.png]]

> [!info] Analisis Teknis Eksekusi: Kontur Biaya Konsentris UCS
> Diagram di atas membedah mekanisme penyebaran gelombang biaya UCS:
> 1. Dari simpul awal $S$ ($g=0$), suksesor dibangkitkan beserta akumulasi biaya jalur masing-masing ($d: 3, e: 9, p: 1$).
> 2. Priority queue memprioritaskan simpul dengan biaya terkecil, yaitu $p$ ($g=1$), diikuti oleh $d$ ($g=3$), lalu $b$ ($g=4$), dan seterusnya.
> 3. **Konsep Kontur Biaya (*Cost Contours*):** Gelombang pencarian UCS menyebar sepanjang kurva-kurva kontur biaya non-decreasing:
>    $$
>    c \le 1 \to c \le 2 \to c \le 3 \to \dots \to c \le C^*
>    $$
> 4. **Aturan Uji Tujuan Kritis:** Uji tujuan (*Goal Test*) pada UCS **TIDAK BOLEH** dilakukan saat simpul dibangkitkan (*generation time*), melainkan **WAJIB DILAKUKAN SAAT SIMPUL DIKELUARKAN DARI FRINGE (*POP TIME*)**. Hal ini untuk memastikan bahwa tidak ada jalur alternatif lain yang lebih murah yang belum selesai diekspansi.

---

### 5.3 Analisis Properti UCS dan Kelemahan Kritis Kebutaan Radial

Evaluasi formal algoritma UCS:
1. **Kelengkapan dan Optimalitas:**
   - **LENGKAP DAN OPTIMAL** jika memenuhi dua syarat mutlak:
     1. Biaya solusi optimal bernilai berhingga ($C^* < \infty$).
     2. Setiap biaya langkah aksi memiliki batas minimum positif konstan:
        $$
        c(s, a, s') \ge \epsilon > 0
        $$
   - *Mengapa $\epsilon > 0$ wajib?* Jika terdapat aksi dengan biaya 0 atau negatif, UCS dapat terjebak mengekspansi loop tak berhingga tanpa kemajuan biaya akumulasi (*zero-cost infinite loop*).

2. **Kompleksitas Waktu dan Ruang:**
   - Kompleksitas UCS tidak diukur dari kedalaman graf $d$, melainkan dari rasio biaya solusi optimal $C^*$ terhadap batas biaya minimum $\epsilon$:
     $$
     T(\text{UCS}) = S(\text{UCS}) = \mathcal{O}\left(b^{\lceil C^* / \epsilon \rceil}\right)
     $$
     di mana $\lceil C^* / \epsilon \rceil$ merepresentasikan kedalaman efektif (*effective depth*).

#### Kelemahan Inheren UCS: Kebutaan Eksplorasi Radial (Radial Blindness)
Meskipun UCS menjamin solusi berbiaya termurah, UCS memiliki kelemahan komputasi yang sangat serius:
- **Pencarian Menyebar ke Segala Arah:** Karena UCS tidak memiliki informasi apa pun mengenai letak atau arah posisi simpul tujuan $G$, kontur biayanya mengembang secara simetris membentuk lingkaran/elips konsentris ke segala arah mata angin.
- **Pemborosan Komputasi:** UCS menghabiskan ribuan ekspansi simpul mengeksplorasi cabang-cabang yang mengarah ke barat, utara, dan selatan dengan biaya murah, padahal simpul tujuan berada persis di sebelah timur.
- Inilah keterbatasan utama **Penelusuran Buta (*Uninformed Search*)**, yang memicu lahirnya paradigma **Penelusuran Terbimbing (*Informed / Heuristic Search*)** seperti Algoritma Greedy Best-First dan $A^*$ Search pada materi perkuliahan selanjutnya.

---

### 5.4 Kerangka Kerja Penyatuan: Konsep Abstraksi 'The One Queue'

Seluruh algoritma penelusuran pohon klasik (DFS, BFS, UCS, hingga A*) sebenarnya memiliki arsitektur algoritmik yang 100% identik. Perbedaan satu-satunya hanyalah terletak pada **bagaimana struktur data Fringe mengurutkan simpul-simpulnya**.

![[ai-search-the-one-queue-12.png]]

> [!info] Analisis Teknis Unifikasi: Abstraksi 'The One Queue'
> Gambar di atas mendemonstrasikan kerangka unifikasi rekayasa perangkat lunak:
> - Secara konseptual, **seluruh Fringe adalah Antrean Prioritas (*Priority Queue*)**.
> - Algoritma pencarian dapat diimplementasikan dalam satu fungsi kode tunggal (*single generic implementation*) yang menerima objek antrean variabel dengan fungsi prioritas:
>   1. **Depth-First Search (DFS):** $\text{Priority}(n) = -d(n)$ (atau LIFO Stack).
>   2. **Breadth-First Search (BFS):** $\text{Priority}(n) = d(n)$ (atau FIFO Queue).
>   3. **Uniform-Cost Search (UCS):** $\text{Priority}(n) = g(n)$ (Akumulasi biaya lintasan).
>   4. **Greedy Best-First Search:** $\text{Priority}(n) = h(n)$ (Estimasi heuristik ke tujuan).
>   5. **$A^*$ Search:** $\text{Priority}(n) = f(n) = g(n) + h(n)$ (Estimasi biaya total).

---

### 5.5 Pemodelan Pencarian di Dunia Nyata (Search and Models)

Dalam rekayasa AI praktis, pencarian beroperasi di atas **Model Dunia (*Models of the World*)**, bukan langsung di dunia nyata:
1. **Perencanaan dalam Simulasi (*Planning in Simulation*):** Robot tidak mencoba menabrakkan diri ke dinding ribuan kali di dunia fisik; seluruh eksplorasi cabang dilakukan di memori komputer.
2. **Kualitas Solusi Dibatasi oleh Kualitas Model:** *"Your search is only as good as your models."* Jika model mengabaikan variabel cuaca atau ketidakpastian dinamika lingkungan, solusi rencana yang dihasilkan dapat gagal total ketika dieksekusi di lapangan (*Search Gone Wrong*).

---

### Kuis Interaktif Subbab 5: Uniform-Cost Search (UCS) dan Kerangka 'The One Queue'

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-search-quiz-subbab-05.html]]

---

## Rangkuman Bab: Uninformed Search Algorithms

### Tujuan & Ruang Lingkup
Modul **Kuliah 03: Penelusuran (Uninformed / Blind Search)** membangun landasan algoritma pemecahan masalah deterministik di mana agen tidak memiliki informasi heuristik mengenai jarak relatif ke simpul tujuan selain definisi masalah itu sendiri. Pembahasan mencakup formalisasi 5 elemen masalah pencarian, abstraksi ruang keadaan, perbedaan graf vs pohon pencarian, serta dekonstruksi 4 algoritma utama (DFS, BFS, IDS, UCS).

### Ringkasan Komprehensif per Subbab
1. **Problem-Solving Agents & Formalisasi:** Agen perencana mengevaluasi konsekuensi masa depan dalam simulasi (*"what if"*). Masalah pencarian diformalkan oleh 5 elemen: $s_0$, $\mathcal{A}(s)$, $\text{Result}(s, a)$, Goal Test $G(s)$, dan Path Cost $g(n)$. Ruang pencarian diabstraksikan dari ruang fisik dunia untuk efisiensi komputasi.
2. **Ruang Keadaan vs Pohon Pencarian:** Graf memuat setiap keadaan tepat satu kali, sedangkan pohon merepresentasikan jalur lengkap dengan redundansi struktural masif. Siklus pada graf dapat memicu pohon tak berhingga. Kerangka `TREE-SEARCH` mengelola antrean kandidat simpul daun (*fringe*).
3. **Depth-First Search (DFS):** Menggunakan LIFO Stack, mengeksplorasi cabang terdalam. Memiliki keunggulan memori linier $\mathcal{O}(b \cdot m)$, namun tidak lengkap pada graf bersiklus dan tidak menjamin optimalitas.
4. **Breadth-First Search & Iterative Deepening:** BFS menggunakan FIFO Queue, mengeksplorasi lapis demi lapis (*tiers*). Lengkap dan optimal untuk biaya seragam ($c=1$), namun terhambat krisis memori eksponensial $\mathcal{O}(b^s)$. IDS memadukan keunggulan memori linier DFS $\mathcal{O}(b \cdot d)$ dengan kelengkapan dan optimalitas langkah BFS $\mathcal{O}(b^d)$ dengan biaya redundansi re-ekspansi yang sangat kecil (~11%).
5. **Uniform-Cost Search & The One Queue:** Menggunakan Priority Queue berbasis akumulasi biaya $g(n)$, menjamin solusi optimal pada graf berbobot heterogen dengan syarat $c \ge \epsilon > 0$. Seluruh algoritma dipersatukan di bawah kerangka *The One Queue* dengan memvariasikan fungsi prioritas.

### Matriks Komparasi Evaluasi Algoritma Penelusuran Buta

| Algoritma | Lengkap? (*Complete*) | Optimal? (*Optimal*) | Kompleksitas Waktu (*Time*) | Kompleksitas Ruang (*Space*) | Struktur Data Fringe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Depth-First Search (DFS)** | Tidak (Ya jika Graph Search berhingga) | Tidak (Solusi paling kiri) | $\mathcal{O}(b^m)$ | $\mathcal{O}(b \cdot m)$ (Linier) | LIFO Stack |
| **Breadth-First Search (BFS)** | Ya (Jika $s$ berhingga) | Ya (Jika biaya langkah $c=1$) | $\mathcal{O}(b^s)$ | $\mathcal{O}(b^s)$ (Eksponensial) | FIFO Queue |
| **Depth-Limited Search (DLS)** | Tidak (Gagal jika $\ell < d$) | Tidak | $\mathcal{O}(b^\ell)$ | $\mathcal{O}(b \cdot \ell)$ (Linier) | LIFO Stack (Batas $\ell$) |
| **Iterative Deepening (IDS)** | Ya (Jika $d$ berhingga) | Ya (Jika biaya langkah $c=1$) | $\mathcal{O}(b^d)$ | $\mathcal{O}(b \cdot d)$ (Linier) | LIFO Stack Bertingkat |
| **Uniform-Cost Search (UCS)** | Ya (Jika $c \ge \epsilon > 0$) | Ya (Biaya jalur terendah $C^*$) | $\mathcal{O}\left(b^{\lceil C^* / \epsilon \rceil}\right)$ | $\mathcal{O}\left(b^{\lceil C^* / \epsilon \rceil}\right)$ | Priority Queue ($g(n)$) |

*Catatan Parameter: $b$ = branching factor; $d$ = kedalaman solusi optimal; $s$ = kedalaman solusi terdangkal; $m$ = kedalaman maksimum pohon; $\ell$ = batas kedalaman DLS; $C^*$ = biaya solusi optimal; $\epsilon$ = biaya langkah minimum positif.*

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik bab ini. Tuliskan analisis Anda di lembar interaktif berikut lalu bandingkan dengan rubrik penilaian resmi:

![[ai-search-quiz-essay-akhir-bab.html]]

---

### 📝 Bedah Soal Ujian (Nomor 1 - UTS 2021): Formulasi Masalah Pencarian Robot Labirin dengan Pintu Terkunci dan Tombol

![[ai-search-maze-locked-door-button-uts2021.png]]
*Gambar 3.16: Denah Labirin Grid $M \times N$ dengan Robot (Tengah), Tombol Pembuka (Kanan Atas), dan Pintu Keluar Terkunci (Kiri Bawah).*

#### 1. Deskripsi Persoalan dan Aturan Lingkungan
> [!quote] Teks Soal Asli (UTS 2021 — Kategori: Formulasi Masalah Search)
> **Soal:** Berikan representasi *states* yang tepat untuk permasalahan pencarian di atas (cukup tuliskan secara singkat *states*, *actions*, *successor*, *goal test* untuk permasalahan di atas. Jawaban tidak perlu mencakup solusi dari permasalahan).
> 
> *Perhatikan ilustrasi di atas:*
> Sebuah robot ($\text{🤖}$) terjebak di dalam sebuah gedung labirin grid berukuran $M \times N$ dan perlu mencari pintu keluar ($\text{🚪}$) dari gedung. Sayangnya pintu keluar tersebut terkunci. Agar dapat membuka pintu, robot perlu menekan tombol pembuka ($\text{🔘}$).
> 
> *Aturan gerak & lingkungan:*
> - Robot dapat bergerak satu langkah ke sel bersebelahan (arah mata angin dasar: Up, Down, Left, Right) pada setiap satuan waktu (*time step*), selama tidak menabrak dinding tebal pembatas.
> - Posisi tombol dan pintu bersifat **statis** (koordinatnya tetap di dalam gedung dan tidak berpindah tempat).
> - **Tujuan:** Membuat rencana sekuens aksi untuk keluar dari labirin menggunakan **sesedikit mungkin langkah**.

---

#### 2. Analisis Konseptual: Jebakan Klasik Mahasiswa (*The Trap*)
Banyak mahasiswa melakukan kesalahan fatal dengan mendefinisikan keadaan pencarian semata-mata sebagai koordinat posisi robot:
$$s_{\text{salah}} = (x, y)$$

Mengapa representasi $(x, y)$ **keliru dan gagal total**?
1. **Ketidaklengkapan Evaluasi Tujuan (*Incomplete Goal Evaluation*):** Ketika robot berada tepat pada sel pintu keluar $(x_{\text{pintu}}, y_{\text{pintu}})$, algoritma pencarian **tidak dapat menentukan** apakah uji tujuan (*goal test*) terpenuhi atau tidak. Pintu keluar hanya sah dilewati jika tombol telah ditekan sebelumnya. Tanpa informasi status tombol, fungsi uji tujuan $G(s)$ tidak terdefinisi secara deterministik.
2. **Pemangkasan Prematur pada Graph Search (*Premature Pruning Bug*):** Dalam algoritma *Graph Search*, simpul yang sudah dikunjungi dicatat ke dalam *Explored Set / Closed List* agar tidak diekspansi ulang. Jika robot menempuh koridor sel $(x, y)$ saat bergerak menuju tombol, sel-sel tersebut masuk ke *Explored Set*. Setelah tombol ditekan, robot harus menavigasi balik melintasi koridor $(x, y)$ yang sama untuk menuju pintu keluar. Jika *state* hanya $(x, y)$, algoritma akan mengira robot mengalami perulangan/siklus tak berujung dan memangkas (*pruning*) jalur tersebut. Akibatnya, agen mengira masalah tidak memiliki solusi!
3. **Prinsip Abstraksi Ruang Keadaan (*World State vs Search State*):**
   - *World State:* Memuat seluruh detail fisis (warna dinding, koordinat pintu, koordinat tombol, sudut orientasi roda, dll).
   - *Search State:* **Hanya memuat variabel dinamis yang esensial** untuk perencanaan. Karena koordinat tombol $(x_{\text{tombol}}, y_{\text{tombol}})$ dan pintu $(x_{\text{pintu}}, y_{\text{pintu}})$ bersifat statis, keduanya merupakan **konstanta konfigurasi lingkungan** dan **tidak boleh** dimasukkan ke dalam *state tuple* agar ukuran ruang keadaan tetap kompak.
   - Variabel dinamis yang wajib ada adalah koordinat robot $(x, y)$ dan status boolean tombol $\text{pressed} \in \{\text{False}, \text{True}\}$.

---

#### 3. Formulasi Formal Lima Komponen Masalah Pencarian (Standar AIMA)

1. **Ruang Keadaan (*States Space* $\mathcal{S}$):**
   $$s = (x, y, \text{pressed})$$
   di mana:
   - $x \in \{1, 2, \dots, M\}$: Posisi koordinat horizontal robot pada sel grid yang bukan dinding.
   - $y \in \{1, 2, \dots, N\}$: Posisi koordinat vertikal robot pada sel grid yang bukan dinding.
   - $\text{pressed} \in \{\text{False}, \text{True}\}$: Flag boolean penanda apakah tombol pembuka pintu telah ditekan/diinjak oleh robot ($\text{True}$) atau belum ($\text{False}$).
   - **Kardinalitas Ruang Keadaan:**
     $$|\mathcal{S}| \le M \times N \times 2$$
     (Jumlah keadaan paling banyak $2MN$, jauh lebih sedikit setelah dikurangi sel-sel dinding tebal).

2. **Keadaan Awal (*Initial State* $s_0$):**
   $$s_0 = (x_{\text{start}}, y_{\text{start}}, \text{False})$$
   Robot berada pada posisi awal di tengah ruangan labirin, dan tombol belum pernah ditekan.

3. **Himpunan Tindakan Legal (*Actions* $\mathcal{A}(s)$):**
   $$\mathcal{A}(s) \subseteq \{\text{Up}, \text{Down}, \text{Left}, \text{Right}\}$$
   *(Dapat ditambah 4 arah diagonal jika aturan 'semua arah' mengizinkan gerak diagonal).*
   Sebuah aksi $a \in \mathcal{A}(s)$ adalah legal jika dan hanya jika sel tetangga yang dituju bukan merupakan dinding pembatas: $\text{Grid}[x', y'] \neq \text{Wall}$.

4. **Model Transisi / Fungsi Suksesor (*Transition Model / Successor Function*):**
   $$T(s, a) = s' = (x', y', \text{pressed}')$$
   di mana:
   - $(x', y')$ adalah koordinat posisi baru setelah melangkah 1 satuan sesuai vektor aksi $a$.
   - Status boolean tombol diperbarui secara monotonik (sekali $\text{True}$, akan tetap $\text{True}$):
     $$\text{pressed}' = \begin{cases} \text{True}, & \text{jika } (x', y') = (x_{\text{tombol}}, y_{\text{tombol}}) \\ \text{pressed}, & \text{lainnya} \end{cases}$$

5. **Uji Kondisi Tujuan (*Goal Test* $G(s)$):**
   $$G(s) \equiv \Big( (x, y) = (x_{\text{pintu}}, y_{\text{pintu}}) \land \text{pressed} = \text{True} \Big)$$
   Tercapai jika dan hanya jika robot berada tepat di koordinat pintu keluar **DAN** tombol pembuka sudah berstatus $\text{True}$.

6. **Biaya Jalur (*Path Cost* $g(n)$):**
   $$c(s, a, s') = 1 \quad \text{untuk setiap langkah}$$
   Karena tujuan operasional agen adalah meminimalkan jumlah langkah perjalanan:
   $$\min g(n) = \min \sum_{i=1}^k 1 = \min k$$

> [!tip] Algoritma Perencana Paling Efisien
> Karena biaya setiap langkah seragam ($c = 1$), algoritma **Breadth-First Search (BFS)** atau **Uniform-Cost Search (UCS)** menjamin penemuan jalur terpendek (*optimal*). Jika menggunakan **A\***, heuristik konsisten yang dapat dipakai adalah penjumlahan jarak Manhattan bertahap:
> $$h(s) = \begin{cases} D_{\text{Manhattan}}\big((x, y), (x_{\text{tombol}}, y_{\text{tombol}})\big) + D_{\text{Manhattan}}\big((x_{\text{tombol}}, y_{\text{tombol}}), (x_{\text{pintu}}, y_{\text{pintu}})\big), & \text{jika } \text{pressed} = \text{False} \\ D_{\text{Manhattan}}\big((x, y), (x_{\text{pintu}}, y_{\text{pintu}})\big), & \text{jika } \text{pressed} = \text{True} \end{cases}$$

---

### 📝 Bedah Soal Ujian (Nomor 7 - Variasi Graf): Komparasi Kritis BFS vs UCS pada Graf Berbobot Heterogen (Langkah vs Biaya)

Berikut adalah studi kasus formal perbandingan fundamental antara penelusuran lapis demi lapis (*Breadth-First Search*) dan penelusuran sensitif biaya (*Uniform-Cost Search*) pada graf berarah berbobot heterogen:

```mermaid
flowchart LR
    S((S)) -->|1| A((A))
    S -->|4| B((B))
    A -->|2| C((C))
    A -->|9| G(((G)))
    B -->|2| G
    C -->|2| G

    style S fill:#2d1b4e,stroke:#a370f7,stroke-width:2px,color:#fff
    style G fill:#1c4532,stroke:#68d391,stroke-width:3px,color:#fff
    style A fill:#1a365d,stroke:#63b3ed,stroke-width:2px,color:#fff
    style B fill:#1a365d,stroke:#63b3ed,stroke-width:2px,color:#fff
    style C fill:#1a365d,stroke:#63b3ed,stroke-width:2px,color:#fff
```
*Gambar 3.17: Topologi Graf Berarah dengan 5 Simpul dan Bobot Busur Heterogen.*

#### 1. Deskripsi Persoalan dan Aturan Operasional
> [!quote] Teks Soal Asli (Bank Soal Pencarian — Kategori: Variasi Graf: Langkah vs Biaya)
> Diberikan graf berarah dengan bobot busur sebagai berikut:
> $$S \xrightarrow{1} A, \quad S \xrightarrow{4} B, \quad A \xrightarrow{2} C, \quad A \xrightarrow{9} G, \quad B \xrightarrow{2} G, \quad C \xrightarrow{2} G$$
> Simpul awal adalah $S$ dan simpul tujuan adalah $G$.
> 
> **Aturan Operasional Eksekusi:**
> 1. Gunakan algoritma **Graph Search** (simpul yang sudah diekspansi dimasukkan ke *Explored Set* agar tidak diekspansi ulang).
> 2. Ekspansi anak diurutkan secara **alfabetis** (anak $A$ didahulukan sebelum $B$).
> 3. **Goal test dilakukan saat simpul diambil / diekspansi dari antrean** (*goal test upon expansion/pop*).
> 4. Jika terdapat nilai evaluasi yang sama (*tie*), gunakan aturan **FIFO (First-In, First-Out)**.
> 5. Untuk UCS, gunakan mekanisme **pembaruan biaya (*cost update / decrease-key*)** jika simpul yang sudah ada di antrean ditemukan kembali melalui jalur dengan akumulasi biaya $g$ yang lebih murah.
> 
> **Pertanyaan Analisis:**
> Bandingkan hasil eksekusi **BFS** dan **UCS** meliputi:
> 1. Urutan simpul yang diambil (*order of expansion*),
> 2. Jalur solusi yang ditemukan (*solution path*),
> 3. Jumlah busur yang dilalui (*number of arcs*),
> 4. Total biaya jalur (*total path cost*).
> 5. **Jelaskan secara mendalam mengapa jalur yang lebih pendek belum tentu merupakan jalur termurah!**

---

#### 2. Penelusuran Langkah-demi-Langkah BFS (Breadth-First Search)

BFS menggunakan antrean **FIFO Queue**, memprioritaskan simpul dengan kedalaman terendah tanpa memedulikan bobot busur.

| Iterasi | Simpul Diambil (*Pop*) | Uji Tujuan (*Goal Test*) | Simpul Suksesor Dibangkitkan | Isi Antrean FIFO (*Frontier Queue*) | Kumpulan Tereksplorasi (*Explored Set*) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **0** | *(Inisialisasi)* | — | — | `[S]` | `{}` |
| **1** | **$S$** | Bukan Goal | $A$ (kedalaman 1), $B$ (kedalaman 1) | `[A, B]` | `{"S"}` |
| **2** | **$A$** | Bukan Goal | $C$ (kedalaman 2), $G$ (kedalaman 2) | `[B, C, G (via A)]` | `{"S", "A"}` |
| **3** | **$B$** | Bukan Goal | $G$ *(sudah ada di Frontier, abaikan)* | `[C, G (via A)]` | `{"S", "A", "B"}` |
| **4** | **$C$** | Bukan Goal | $G$ *(sudah ada di Frontier, abaikan)* | `[G (via A)]` | `{"S", "A", "B", "C"}` |
| **5** | **$G$** | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[]` | `{"S", "A", "B", "C", "G"}` |

* **Urutan Simpul Diambil / Diekspansi:** $S, A, B, C, G$
* **Jalur Solusi Ditemukan:** $S \to A \to G$ *(karena simpul $G$ pertama kali dimasukkan ke antrean dari simpul $A$)*
* **Jumlah Busur (*Arc Count*):** **2 busur**
* **Total Biaya Jalur (*Path Cost*):**
  $$g(G) = c(S, A) + c(A, G) = 1 + 9 = 10$$

---

#### 3. Penelusuran Langkah-demi-Langkah UCS (Uniform-Cost Search)

UCS menggunakan antrean berprioritas **Min-Priority Queue** berdasarkan akumulasi biaya jalur terendah $g(n)$.

| Iterasi | Simpul Diambil (*Pop*) | Biaya $g$ | Uji Tujuan | Suksesor Dibangkitkan & Biaya Jalur $g$ | Pembaruan Antrean Berprioritas (*Frontier*) | Kumpulan Tereksplorasi (*Explored Set*) |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **0** | *(Inisialisasi)* | $g=0$ | — | — | `[(S, g=0)]` | `{}` |
| **1** | **$S$** | $g=0$ | Bukan Goal | - $A: 0+1 = 1$, path: $S \to A$<br>- $B: 0+4 = 4$, path: $S \to B$ | `[(A, g=1), (B, g=4)]` | `{"S"}` |
| **2** | **$A$** | $g=1$ | Bukan Goal | - $C: 1+2 = 3$, path: $S \to A \to C$<br>- $G: 1+9 = 10$, path: $S \to A \to G$ | `[(C, g=3), (B, g=4), (G, g=10)]` | `{"S", "A"}` |
| **3** | **$C$** | $g=3$ | Bukan Goal | - $G: 3+2 = 5$, path: $S \to A \to C \to G$<br>*(Pembaruan Biaya: $5 < 10$, perbarui $G$!)* | `[(B, g=4), (G, g=5)]` | `{"S", "A", "C"}` |
| **4** | **$B$** | $g=4$ | Bukan Goal | - $G: 4+2 = 6$, path: $S \to B \to G$<br>*(Biaya $6 > 5$, abaikan jalur via $B$)* | `[(G, g=5)]` | `{"S", "A", "C", "B"}` |
| **5** | **$G$** | $g=5$ | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[]` | `{"S", "A", "C", "B", "G"}` |

* **Urutan Simpul Diambil / Diekspansi:** $S, A, C, B, G$ *(Perhatikan bahwa simpul $C$ diekspansi sebelum $B$ karena $g(C)=3 < g(B)=4$)*
* **Jalur Solusi Ditemukan:** $S \to A \to C \to G$
* **Jumlah Busur (*Arc Count*):** **3 busur**
* **Total Biaya Jalur (*Path Cost*):**
  $$g(G) = c(S, A) + c(A, C) + c(C, G) = 1 + 2 + 2 = 5$$

---

#### 4. Matriks Komparasi Hasil Akhir: BFS vs UCS

| Parameter Evaluasi | Breadth-First Search (BFS) | Uniform-Cost Search (UCS) | Selisih & Analisis Keunggulan |
| :--- | :--- | :--- | :--- |
| **Struktur Data Fringe** | FIFO Queue | Min-Priority Queue | UCS menuntut overhead manajemen heap $\mathcal{O}(\log |V|)$ |
| **Kriteria Prioritas Ekspansi** | Kedalaman simpul terkecil ($\min d$) | Biaya jalur kumulatif terkecil ($\min g$) | BFS buta terhadap bobot; UCS sensitif terhadap biaya |
| **Urutan Simpul Diambil** | $S, A, B, C, G$ | $S, A, C, B, G$ | Pada UCS, $C$ mendahului $B$ karena biaya $g(C)=3 < g(B)=4$ |
| **Jalur Solusi Terpilih** | $S \to A \to G$ | $S \to A \to C \to G$ | Jalur BFS langsung; jalur UCS memutar melalui $C$ |
| **Jumlah Busur (*Arc Count*)** | **2 busur** *(Lebih sedikit)* | **3 busur** *(Lebih banyak)* | BFS unggul dalam jumlah langkah minimum |
| **Total Biaya Jalur (*Path Cost*)** | **10** *(Sangat mahal)* | **5** *(Optimal / Termurah)* | **UCS menghemat biaya hingga 50% dibanding BFS** |

---

#### 5. Analisis Teoretis Mendalam: Mengapa Jalur yang Lebih Pendek Belum Tentu Termurah?

Fenomena di atas mendemonstrasikan paradoks klasik dalam rekayasa sistem penelusuran: **jalur dengan jumlah langkah paling sedikit (2 arc) justru berbiaya dua kali lipat lebih mahal daripada jalur yang memiliki lebih banyak langkah (3 arc).**

Faktor penyebab mendasarnya adalah:
1. **Perbedaan Asumsi Fondasional Fungsi Objektif:**
   - **BFS meminimalkan kedalaman (*shallowest goal*):** BFS mengekspansi ruang keadaan lapis demi lapis dengan asumsi implisit bahwa setiap transisi aksi memiliki bobot seragam ($c(s, a, s') = 1$ atau konstan). Bagi BFS, jalur dengan 2 langkah selalu dianggap lebih optimal daripada jalur 3 langkah, tanpa memedulikan nilai bobot numerik pada busur.
   - **UCS meminimalkan akumulasi bobot (*cheapest path*):** UCS tidak memedulikan berapa banyak langkah atau kedalaman simpul. UCS mengekspansi kontur biaya radial yang membesar secara non-decreasing ($g \le 1, g \le 2, g \le 3, \dots$).
2. **Fenomena Penalti Busur Tunggal (*Single-Arc Cost Penalty*):**
   - Pada graf dunia nyata, satu langkah langsung sering kali memiliki biaya penalti yang sangat masif (misalnya: jalan tol saat kemacetan parah, tiket penerbangan langsung *first-class*, atau rute ekstrem berisiko tinggi). Pada kasus ini, busur langsung $A \to G$ bernilai penalti $9$.
   - Sebaliknya, jalur memutar melalui simpul perantara $C$ terdiri dari dua langkah kecil yang murah ($A \to C = 2$ dan $C \to G = 2$, total $4$).
   - Akibatnya:
     $$\text{Cost}(A \to G) = 9 \quad > \quad \text{Cost}(A \to C \to G) = 2 + 2 = 4$$
3. **Syarat Batas Kapan BFS Menjamin Optimalitas:**
   - BFS **hanya dijamin menemukan solusi optimal biaya** jika dan hanya jika biaya seluruh langkah di lingkungan tugas bersifat seragam ($c(s, a, s') \equiv \text{konstan}$).
   - Ketika graf memiliki bobot heterogen ($c \ge \epsilon > 0$), jaminan optimalitas BFS runtuh. Untuk graf berbobot heterogen, **hanya Uniform-Cost Search (UCS) yang dijamin secara matematis menemukan solusi optimal dengan biaya terendah ($C^*$)**.



---

## Peta Konsep: Uninformed Search Algorithms

```mermaid
flowchart TD
    Root["<b>Kuliah 03: Penelusuran (Uninformed / Blind Search)</b>"]

    Root --> B1["<b>1. Problem-Solving Agents & Formalisasi</b>"]
    B1 --> B1_1["<b>Transisi Refleks ke Perencana</b><br/>- Refleks: Reaktif atas kondisi saat ini (How world IS)<br/>- Perencana: Simulasi konsekuensi masa depan (What IF)<br/>- Formulasi: s0, Actions A(s), Transition Result(s,a), Goal Test G(s), Cost g(n)"]
    B1 --> B1_2["<b>Abstraksi Ruang Keadaan</b><br/>- World State: Detail fisik lengkap lingkungan (berukuran masif)<br/>- Search State: Abstraksi variabel relevan perencanaan (kompak)<br/>- Studi kasus Pacman: 120 koordinat vs 120*(2^30) titik makanan"]

    Root --> B2["<b>2. Ruang Keadaan vs Pohon Pencarian</b>"]
    B2 --> B2_1["<b>Graf Keadaan vs Pohon Pencarian</b><br/>- Graf: Setiap konfigurasi keadaan muncul tepat satu kali<br/>- Pohon: Setiap simpul merepresentasikan seluruh lintasan (path)<br/>- Redundansi masif: Siklus pada graf memicu pohon tak hingga"]
    B2 --> B2_2["<b>Kerangka Kerja Tree Search</b><br/>- Search Node: Tuple (state, parent, action, cost g, depth d)<br/>- Fringe / Frontier: Antrean simpul daun menunggu ekspansi<br/>- Siklus eksekusi: Pop fringe -> Goal test -> Expand successors"]

    Root --> B3["<b>3. Depth-First Search (DFS)</b>"]
    B3 --> B3_1["<b>Mekanisme LIFO Stack</b><br/>- Strategi: Selalu ekspansi simpul terdalam (deepest node first)<br/>- Menelusuri cabang paling kiri (leftmost branch) hingga dasar<br/>- Struktur data Fringe: Stack LIFO (Last-In, First-Out)"]
    B3 --> B3_2["<b>Properti Evaluasi DFS</b><br/>- Lengkap: Tidak pada graf bersiklus atau pohon tak hingga<br/>- Optimal: Tidak optimal (menemukan solusi pertama paling kiri)<br/>- Waktu: O(b^m) eksponensial terhadap kedalaman maksimum m<br/>- Ruang: O(b*m) linier hemat memori (keunggulan terbesar DFS)"]

    Root --> B4["<b>4. Breadth-First & Iterative Deepening</b>"]
    B4 --> B4_1["<b>Breadth-First Search (BFS)</b><br/>- Strategi: Ekspansi lapis demi lapis (shallowest node first)<br/>- Struktur data Fringe: Antrean FIFO (First-In, First-Out)<br/>- Lengkap & optimal untuk biaya seragam (c=1)<br/>- Krisis Memori: O(b^s) meledak (Figure 3.13: 10 TB pada s=10)"]
    B4 --> B4_2["<b>Iterative Deepening Search (IDS)</b><br/>- Menggabungkan memori linier DFS dengan optimalitas BFS<br/>- DLS berulang dengan kedalaman bertingkat l = 0, 1, 2, ..., d<br/>- Paradoks Redundansi: Overhead re-ekspansi hanya ~11% di level atas<br/>- Algoritma penelusuran buta pilihan utama (method of choice)"]

    Root --> B5["<b>5. Uniform-Cost Search & The One Queue</b>"]
    B5 --> B5_1["<b>Uniform-Cost Search (UCS)</b><br/>- Sensitif biaya heterogen: Memprioritaskan akumulasi cost g(n)<br/>- Struktur data Fringe: Min-Priority Queue<br/>- Kontur biaya konsentris non-decreasing c <= 1, 2, 3...<br/>- Lengkap & optimal jika step cost c >= epsilon > 0"]
    B5 --> B5_2["<b>Unifikasi 'The One Queue' & Batasan</b><br/>- Seluruh fringe adalah Priority Queue dengan fungsi prioritas beda<br/>- DFS: -d(n) | BFS: d(n) | UCS: g(n) | A*: g(n) + h(n)<br/>- Batasan UCS: Eksplorasi radial buta ke segala arah tanpa arah tujuan"]
```

---

## 🏷️ Tag & Link Terkait Kuliah 03

- `#kecerdasan-buatan` `#kuliah-ai` `#uninformed-search` `#blind-search` `#problem-solving-agents` `#dfs` `#bfs` `#iterative-deepening` `#uniform-cost-search` `#state-space` `#search-trees` `#the-one-queue` `#aima` `#cs188`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan AI]], [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents]], [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]], [[#📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)|Kuliah 06: Logical Agents dan Propositional Logic]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]

---
# **📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 04** mendalami paradigma **Penelusuran Terbimbing (*Informed / Heuristic Search*)** merujuk pada standar kurikulum kanonikal **UC Berkeley CS188** dan buku teks standar **Stuart Russell & Peter Norvig (*AIMA*)**. Modul ini membedah bagaimana informasi spesifik domain (*domain knowledge*) diintegrasikan ke dalam algoritma pencarian melalui **Fungsi Heuristik** ($h(n)$) untuk memandu eksplorasi langsung menuju simpul tujuan (*goal-directed exploration*). Pembahasan menelusuri studi kasus tolak ukur **Masalah Pembalikan Pancake (*Pancake Problem*)** dari Gates & Papadimitriou (1978), keterbatasan kebutaan radial dari Uniform-Cost Search (UCS), dekonstruksi kelemahan miopik pada **Greedy Best-First Search**, hingga formulasi unifikasi elegan algoritma **$A^*$ Search** ($f(n) = g(n) + h(n)$). Selanjutnya, dianalisis secara matematis syarat optimalitas $A^*$ melalui konsep **Admisibilitas** ($0 \le h(n) \le h^*(n)$) dan **Konsistensi** (ketaksamaan segitiga), perbedaan geometri kontur pencarian, metodologi rekayasa perancangan heuristik melalui **Masalah yang Diperlonggar (*Relaxed Problems*)**, serta spektrum luas penerapan $A^*$ dalam industri permainan (*game pathfinding*), robotika, dan sistem navigasi global.

---

## 📑 Daftar Isi

- [[#1. Landasan Heuristik dan Masalah Pembalikan Pancake|1. Landasan Heuristik dan Masalah Pembalikan Pancake]]
  - [[#1.1 Rekapitulasi Penelusuran Buta dan Masalah Pembalikan Pancake (The Pancake Problem)|1.1 Rekapitulasi Penelusuran Buta dan Masalah Pembalikan Pancake (The Pancake Problem)]]
  - [[#1.2 Hakikat dan Definisi Formal Fungsi Heuristik h(n)|1.2 Hakikat dan Definisi Formal Fungsi Heuristik h(n)]]
  - [[#1.3 Contoh Konstruksi Fungsi Heuristik Lintas Domain|1.3 Contoh Konstruksi Fungsi Heuristik Lintas Domain]]
  - [[#Kuis Interaktif Subbab 1: Landasan Heuristik dan Masalah Pembalikan Pancake|Kuis Interaktif Subbab 1]]
- [[#2. Algoritma Pencarian Serakah (Greedy Best-First Search)|2. Algoritma Pencarian Serakah (Greedy Best-First Search)]]
  - [[#2.1 Filosofi dan Mekanisme Kerja Greedy Best-First Search|2.1 Filosofi dan Mekanisme Kerja Greedy Best-First Search]]
  - [[#2.2 Studi Kasus Eksekusi pada Peta Romania: Jebakan Solusi Suboptimal|2.2 Studi Kasus Eksekusi pada Peta Romania: Jebakan Solusi Suboptimal]]
  - [[#2.3 Analisis Formal Properti Evaluasi Greedy Best-First Search|2.3 Analisis Formal Properti Evaluasi Greedy Best-First Search]]
  - [[#Kuis Interaktif Subbab 2: Algoritma Pencarian Serakah (Greedy Best-First Search)|Kuis Interaktif Subbab 2]]
- [[#3. Algoritma Pencarian A* (A* Search) dan Prinsip Unifikasi Evaluasi|3. Algoritma Pencarian A* (A* Search) dan Prinsip Unifikasi Evaluasi]]
  - [[#3.1 Unifikasi Biaya Mundur dan Biaya Maju: Formulasi f(n) = g(n) + h(n)|3.1 Unifikasi Biaya Mundur dan Biaya Maju: Formulasi f(n) = g(n) + h(n)]]
  - [[#3.2 Dekonstruksi Pohon Eksekusi Algoritma A* (Contoh Teg Grenager)|3.2 Dekonstruksi Pohon Eksekusi Algoritma A* (Contoh Teg Grenager)]]
  - [[#3.3 Syarat Penghentian Kritis Algoritma A* (When Should A* Terminate?)|3.3 Syarat Penghentian Kritis Algoritma A* (When Should A* Terminate?)]]
  - [[#Kuis Interaktif Subbab 3: Algoritma Pencarian A* (A* Search) dan Prinsip Unifikasi Evaluasi|Kuis Interaktif Subbab 3]]
- [[#4. Kondisi Optimalitas A*: Admissibility, Consistency, dan Kontur Pencarian|4. Kondisi Optimalitas A*: Admissibility, Consistency, dan Kontur Pencarian]]
  - [[#4.1 Mengapa A* Bisa Menjadi Suboptimal? Analisis Contoh Penyangkal|4.1 Mengapa A* Bisa Menjadi Suboptimal? Analisis Contoh Penyangkal]]
  - [[#4.2 Syarat Admisibilitas (Admissible Heuristics)|4.2 Syarat Admisibilitas (Admissible Heuristics)]]
  - [[#4.3 Syarat Konsistensi / Monotonisitas (Consistency / Monotonicity) untuk Graph Search|4.3 Syarat Konsistensi / Monotonisitas (Consistency / Monotonicity) untuk Graph Search]]
  - [[#4.4 Geometri Kontur Pencarian: UCS vs Greedy vs A*|4.4 Geometri Kontur Pencarian: UCS vs Greedy vs A*]]
  - [[#Kuis Interaktif Subbab 4: Kondisi Optimalitas A*: Admissibility, Consistency, dan Kontur Pencarian|Kuis Interaktif Subbab 4]]
- [[#5. Rekayasa Desain Heuristik, Komparasi Kinerja, dan Aplikasi Dunia Nyata|5. Rekayasa Desain Heuristik, Komparasi Kinerja, dan Aplikasi Dunia Nyata]]
  - [[#5.1 Metodologi Perancangan Heuristik Admisibel via Relaxed Problems|5.1 Metodologi Perancangan Heuristik Admisibel via Relaxed Problems]]
  - [[#5.2 Evaluasi Komparatif Kinerja: Greedy vs UCS vs A* pada Labirin Pacman|5.2 Evaluasi Komparatif Kinerja: Greedy vs UCS vs A* pada Labirin Pacman]]
  - [[#5.3 Spektrum Aplikasi Luas Algoritma A* di Industri|5.3 Spektrum Aplikasi Luas Algoritma A* di Industri]]
  - [[#Kuis Interaktif Subbab 5: Rekayasa Desain Heuristik, Komparasi Kinerja, dan Aplikasi Dunia Nyata|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab: Informed / Heuristic Search Algorithms|Rangkuman Bab: Informed / Heuristic Search Algorithms]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif]]
  - [[#📝 Bedah Soal Ujian 1 (UTS 2020): Solusi Komprehensif 5 Algoritma (DFS, BFS, UCS, Greedy, dan A*) pada Graf dengan Self-Loop|Bedah Soal Ujian 1 (UTS 2020): 5 Algoritma pada Graf dengan Self-Loop]]
  - [[#📝 Bedah Soal Ujian 2 (UTS 2021 No. 9): Navigasi Robot Menuju Tanaman (5 Algoritma Pencarian & Tabel 1)|Bedah Soal Ujian 2 (UTS 2021 No. 9): Navigasi Robot Menuju Tanaman (Tabel 1)]]
- [[#Peta Konsep: Informed / Heuristic Search Algorithms|Peta Konsep: Informed / Heuristic Search Algorithms]]
- [[#🏷️ Tag & Link Terkait Kuliah 04|🏷️ Tag & Link Terkait Kuliah 04]]

---

## 1. Landasan Heuristik dan Masalah Pembalikan Pancake

### 1.1 Rekapitulasi Penelusuran Buta dan Masalah Pembalikan Pancake (The Pancake Problem)

Pada materi sebelumnya (Kuliah 03), kita membedah algoritma penelusuran buta (*uninformed search*): DFS, BFS, IDS, dan Uniform-Cost Search (UCS). Seluruh algoritma tersebut beroperasi semata-mata berdasarkan definisi formal masalah tanpa memiliki pengetahuan apriori mengenai seberapa dekat suatu simpul dengan keadaan tujuan.

Sebagai tolak ukur eksplorasi graf berbobot, pertimbangkan **Masalah Pembalikan Pancake (*The Pancake Problem*)**:
- Diberikan tumpukan $n$ buah pancake dengan diameter berbeda yang tersusun secara acak.
- Satu-satunya aksi legal yang diizinkan adalah menyelipkan spatula di bawah pancake ke-$k$ (dari atas) lalu **membalik (*flip*)** seluruh $k$ pancake teratas tersebut (*prefix reversal*).
- **Tujuan (*Goal State*):** Mengurutkan tumpukan pancake dari ukuran terkecil di paling atas hingga ukuran terbesar di paling bawah.
- **Biaya Langkah (*Cost*):** Jumlah pancake yang dibalik pada setiap langkah aksi (misal membalik 2 pancake teratas berbiaya 2, membalik seluruh 4 pancake berbiaya 4).

![[ai-informed-pancake-problem-graph-01.png]]

> [!info] Analisis Teknis Kasus: Graf Ruang Keadaan Masalah Pancake
> Gambar di atas mendokumentasikan graf ruang keadaan masalah pancake dengan bobot transisi:
> - **Topologi Graf:** Setiap simpul merepresentasikan salah satu permutasi tumpukan pancake. Busur berarah menghubungkan konfigurasi sebelum dan sesudah aksi pembalikan (*prefix reversal*).
> - **Studi Teoretis Klasik:** Masalah ini dipelopori secara formal dalam literatur matematika komputasi oleh William H. Gates & Christos H. Papadimitriou (1978) dalam makalah *"Bounds for Sorting by Prefix Reversal"*, yang membuktikan batas atas jumlah pembalikan prefix minimum $f(n) \le (5n+5)/3$ dan batas bawah $17n/16 \le f(n)$.
> - **Tantangan Pencarian Berbobot:** Menemukan sekuens pembalikan yang menghasilkan tumpukan terurut dengan total biaya jumlahan pancake terbalik paling minimum.

#### Keterbatasan Fatal Uniform-Cost Search (UCS)

![[ai-informed-ucs-radial-contours-02.png]]

> [!info] Analisis Teknis: Kebutaan Radial pada Uniform-Cost Search
> Diagram di atas mengingatkan kembali kelemahan inheren UCS:
> 1. **Eksplorasi Melingkar Simetris:** UCS mengekspansi simpul berdasarkan kontur biaya terendah $c \le 1, c \le 2, c \le 3$. Karena UCS hanya mengetahui biaya masa lalu ($g(n)$), kontur pencariannya mengembang membentuk lingkaran konsentris simetris ke segala arah (*expands equally in all directions*).
> 2. **Ketiadaan Panduan Arah:** UCS tidak memiliki informasi spasial mengenai di mana letak simpul tujuan (*no information about goal location*). Akibatnya, ribuan simpul ke arah barat dan utara dieksplorasi secara percuma meskipun simpul tujuan berada di timur.

---

### 1.2 Hakikat dan Definisi Formal Fungsi Heuristik h(n)

Untuk mengatasi kebutaan radial UCS, kita menyuntikkan informasi spesifik domain (*domain-specific knowledge*) ke dalam proses pencarian. Informasi ini diabstraksikan melalui **Fungsi Heuristik (*Heuristic Function*)**.

#### Perumusan Matematis Fungsi Heuristik

$$
h: \mathcal{S} \to \mathbb{R}_{\ge 0}
$$

Definisi variabel dan interpretasi formal:
- $\mathcal{S}$: Himpunan seluruh kemungkinan keadaan dalam ruang pencarian ($s \in \mathcal{S}$).
- $n$: Sebuah simpul pencarian (*search node*) yang merepresentasikan keadaan $s = n.\text{State}$.
- $h(n)$: Nilai skalar non-negatif yang **mengestimasi biaya terendah (*estimated cost*)** dari keadaan simpul $n$ menuju keadaan tujuan terdekat (*cheapest path from state at node $n$ to a goal state*).
- $h^*(n)$: Nilai biaya sejati optimal yang sebenarnya dari simpul $n$ ke tujuan terdekat (*true optimal cost to goal*).
- **Syarat Mutlak Simpul Tujuan:** Untuk setiap simpul tujuan $G$, nilai heuristik harus bernilai nol tepat:
  $$
  h(G) = 0
  $$

> [!important] Distingsi Kritis: Backward Cost vs Forward Cost
> - **Biaya Mundur (*Backward Cost*) $g(n)$:** Biaya riil yang telah dihabiskan untuk melakukan perjalanan dari simpul awal ($s_0$) menuju simpul saat ini ($n$). Nilai $g(n)$ dihitung secara eksak.
> - **Biaya Maju (*Forward Cost*) $h(n)$:** Perkiraan atau tebakan cerdas (*educated guess*) mengenai berapa banyak biaya lagi yang harus dikeluarkan dari simpul saat ini ($n$) untuk mencapai tujuan akhir ($G$). Nilai $h(n)$ bersifat estimatif.

---

### 1.3 Contoh Konstruksi Fungsi Heuristik Lintas Domain

Fungsi heuristik dirancang secara khusus bergantung pada karakteristik fisik masalah yang dihadapi:

#### 1. Masalah Navigasi Kisi Labirin (Pacman Pathfinding)

![[ai-informed-heuristics-pacman-03.png]]

> [!info] Analisis Teknis Heuristik: Jarak Manhattan vs Jarak Euclidean pada Pacman
> Gambar di atas mendemonstrasikan dua metrik heuristik standar untuk navigasi koordinat 2D:
> 1. **Jarak Manhattan ($L_1$ Norm):**
>    $$
>    h_{\text{MD}}(n) = |x_n - x_{\text{goal}}| + |y_n - y_{\text{goal}}|
>    $$
>    Mengukur jarak jika pergerakan hanya diizinkan secara ortogonal (4 arah: Utara, Selatan, Timur, Barat) menyusuri kisi jalan tanpa diagonal. Pada diagram: $10 + 5 = 15$.
> 2. **Jarak Euclidean ($L_2$ Norm):**
>    $$
>    h_{\text{ED}}(n) = \sqrt{(x_n - x_{\text{goal}})^2 + (y_n - y_{\text{goal}})^2}
>    $$
>    Mengukur jarak garis lurus terpendek secara geometris (seperti burung terbang). Pada diagram: $\sqrt{10^2 + 5^2} \approx 11.2$.

---

#### 2. Peta Navigasi Romania: Jarak Garis Lurus (Straight-Line Distance)

![[ai-informed-romania-sld-table-04.png]]

> [!info] Analisis Teknis Tabel: Straight-Line Distance ($h_{\text{SLD}}$) ke Bucharest
> Gambar di atas memuat tabulasi kanonikal Russell & Norvig mengenai jarak garis lurus udara dari setiap kota di Romania menuju ibu kota `Bucharest`:
> - Nilai $h_{\text{SLD}}(\text{Arad}) = 366\text{ km}$, $h_{\text{SLD}}(\text{Sibiu}) = 253\text{ km}$, $h_{\text{SLD}}(\text{Fagaras}) = 178\text{ km}$, $h_{\text{SLD}}(\text{Rimnicu Vilcea}) = 193\text{ km}$.
> - Pada kota tujuan: $h_{\text{SLD}}(\text{Bucharest}) = 0\text{ km}$.
> - **Karakteristik Fisik:** Karena garis lurus menghubungkan dua titik di permukaan bumi tanpa kelokan jalan raya, maka jarak garis lurus dijamin selalu lebih pendek atau sama dengan panjang jalan raya beraspal yang sebenarnya ($h_{\text{SLD}}(n) \le h^*(n)$).

---

#### 3. Masalah Pembalikan Pancake: Nomor Pancake Terbesar yang Salah Tempat
- Untuk tumpukan pancake, heuristik yang dirancang adalah: **nomor pancake terbesar yang saat ini belum berada di posisi akhir yang benar (*largest pancake out of place*)**.
- *Rasionalisasi:* Jika pancake nomor 4 (terbesar) belum berada di dasar tumpukan, maka kita mutlak membutuhkan minimal satu kali pembalikan pancake 4 untuk memindahkannya ke bawah, sehingga estimasi ini memberikan batas bawah yang valid.

---

### Kuis Interaktif Subbab 1: Landasan Heuristik dan Masalah Pembalikan Pancake

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-informed-quiz-subbab-01.html]]

---

## 2. Algoritma Pencarian Serakah (Greedy Best-First Search)

### 2.1 Filosofi dan Mekanisme Kerja Greedy Best-First Search

**Greedy Best-First Search** (Pencarian Serakah Pertama-Terbaik) adalah algoritma penelusuran terbimbing paling intuitif. Algoritma ini beroperasi dengan filosofi sederhana: **selalu mengekspansi simpul yang diestimasi paling dekat dengan tujuan (*expand the node that seems closest to a goal state*)**.

#### Formulasi Fungsi Evaluasi

$$
f(n) = h(n)
$$

Secara operasional, Greedy Best-First Search mengimplementasikan Fringe menggunakan **Priority Queue**, di mana urutan prioritas simpul murni ditentukan secara menaik oleh nilai fungsi heuristik $h(n)$. Algoritma mengabaikan sepenuhnya akumulasi biaya masa lalu $g(n)$.

---

### 2.2 Studi Kasus Eksekusi pada Peta Romania: Jebakan Solusi Suboptimal

Mari kita telusuri langkah demi langkah bagaimana Greedy Search bekerja untuk menemukan rute dari kota `Arad` menuju `Bucharest`:

![[ai-informed-greedy-search-romania-05.png]]

> [!info] Analisis Teknis Eksekusi: Penelusuran Greedy pada Peta Romania
> 1. **Langkah 1 (Akar):** Mulai di `Arad` ($h = 366$). Simpul anak yang dibangkitkan:
>    - `Sibiu`: $h = 253$
>    - `Timisoara`: $h = 329$
>    - `Zerind`: $h = 374$
>    - *Keputusan Greedy:* Pilih `Sibiu` karena memiliki nilai $h$ terkecil ($253$).
> 2. **Langkah 2 (Ekspansi Sibiu):** Suksesor dari `Sibiu`:
>    - `Arad`: $h = 366$
>    - `Fagaras`: $h = 178$
>    - `Oradea`: $h = 380$
>    - `Rimnicu Vilcea`: $h = 193$
>    - *Keputusan Greedy:* Bandingkan $h(\text{Fagaras}) = 178$ vs $h(\text{Rimnicu Vilcea}) = 193$. Karena $178 < 193$, Greedy secara agresif memilih mengekspansi `Fagaras`.
> 3. **Langkah 3 (Ekspansi Fagaras):** Suksesor dari `Fagaras`:
>    - `Sibiu`: $h = 253$
>    - `Bucharest`: $h = 0$
>    - *Keputusan Greedy:* `Bucharest` diekspansi dan tujuan tercapai!
>
> **Hasil Jalur yang Ditemukan oleh Greedy:**
> $$
> \text{Arad} \to \text{Sibiu} \to \text{Fagaras} \to \text{Bucharest}
> $$
> Total jarak fisik jalur ini adalah:
> $$
> 140\text{ km} + 99\text{ km} + 211\text{ km} = 450\text{ km}
> $$
>
> **Bandingkan dengan Jalur Alternatif via Rimnicu Vilcea:**
> $$
> \text{Arad} \to \text{Sibiu} \to \text{Rimnicu Vilcea} \to \text{Pitesti} \to \text{Bucharest}
> $$
> Total jarak fisik jalur alternatif ini adalah:
> $$
> 140\text{ km} + 80\text{ km} + 97\text{ km} + 101\text{ km} = 418\text{ km}
> $$
>
> **Kesimpulan Kritis:** Jalur melalui Rimnicu Vilcea **32 km lebih pendek** daripada jalur yang dipilih oleh Greedy! Greedy Search tertipu karena jalan raya dari Fagaras ke Bucharest meliuk sejauh $211\text{ km}$, sementara estimasi jarak lurusnya tampak menggoda ($178\text{ km}$).

---

### 2.3 Analisis Formal Properti Evaluasi Greedy Best-First Search

![[ai-informed-greedy-properties-06.png]]

> [!info] Analisis Teknis Properti: Kerapuhan Kinerja Greedy Search
> Gambar di atas mengilustrasikan patologi algoritma Greedy Search:
> 1. **Kasus Umum (*Common Case*):** Pencarian langsung meluncur lurus menukik ke arah tujuan yang salah (*best-first takes you straight to the wrong goal*).
> 2. **Kasus Terburuk (*Worst-Case*):** Berperilaku persis seperti **Depth-First Search yang salah arah (*badly-guided DFS*)**, menelusuri cabang jalan buntu hingga kedalaman maksimum $m$.

Evaluasi formal 4 dimensi:
1. **Kelengkapan (*Completeness*):**
   - **TIDAK LENGKAP PADA TREE SEARCH.** Seperti halnya DFS, Greedy dapat terjebak dalam siklus loop tak berhingga (misal: bolak-balik antara dua kota yang nilai $h$-nya lebih rendah dari kota sekitar).
   - Lengkap pada Graph Search dengan ruang keadaan berhingga jika deteksi simpul yang dikunjungi diaktifkan.
2. **Optimalitas (*Optimality*):**
   - **TIDAK OPTIMAL.** Sebagaimana terbukti pada studi kasus Romania, Greedy dapat mengembalikan jalur berbiaya mahal karena murni mengejar keuntungan lokal jangka pendek tanpa memperhitungkan biaya riil $g(n)$.
3. **Kompleksitas Waktu (*Time Complexity*):**
   - Kasus terburuk: $\mathcal{O}(b^m)$, di mana $b$ adalah branching factor dan $m$ adalah kedalaman maksimum pohon. Namun, dengan fungsi heuristik yang sangat bagus, waktu pencarian dapat dipangkas secara substansial.
4. **Kompleksitas Ruang (*Space Complexity*):**
   - $\mathcal{O}(b^m)$, karena seluruh simpul yang dibangkitkan tetap harus disimpan di dalam antrean fringe.

---

### Kuis Interaktif Subbab 2: Algoritma Pencarian Serakah (Greedy Best-First Search)

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-informed-quiz-subbab-02.html]]

---

## 3. Algoritma Pencarian A* (A* Search) dan Prinsip Unifikasi Evaluasi

### 3.1 Unifikasi Biaya Mundur dan Biaya Maju: Formulasi f(n) = g(n) + h(n)

Kita telah melihat dua kutub ekstrem:
- **Uniform-Cost Search (UCS):** Mengurutkan simpul berdasarkan biaya jalur riil dari awal $g(n)$ (*backward cost*). **Optimal dan lengkap, namun sangat lambat karena menyebar ke segala arah tanpa panduan tujuan.**
- **Greedy Best-First Search:** Mengurutkan simpul berdasarkan estimasi kedekatan ke tujuan $h(n)$ (*forward cost*). **Cepat menuju arah tujuan, namun tidak optimal dan dapat tersesat ke rute buruk.**

Algoritma **$A^*$ Search** (Hart, Nilsson, & Raphael, 1968) memadukan keunggulan kedua paradigma tersebut secara elegan ke dalam fungsi evaluasi gabungan:

#### Formulasi Evaluasi Total $A^*$

$$
f(n) = g(n) + h(n)
$$

Definisi variabel dan interpretasi formal:
- $g(n)$: Biaya aktual (*exact cost*) yang telah dikeluarkan untuk mencapai simpul $n$ dari simpul awal $s_0$ (*backward path cost*).
- $h(n)$: Estimasi biaya terendah (*estimated forward cost*) dari simpul $n$ menuju keadaan tujuan terdekat.
- $f(n)$: **Estimasi total biaya lintasan optimal termurah yang melalui simpul $n$ dari awal hingga tujuan**.

Secara operasional, $A^*$ mengimplementasikan Fringe menggunakan **Priority Queue**, di mana simpul yang diekspansi terlebih dahulu adalah **simpul dengan nilai evaluasi total $f(n)$ terendah**.

---

### 3.2 Dekonstruksi Pohon Eksekusi Algoritma A* (Contoh Teg Grenager)

![[ai-informed-astar-combining-ucs-greedy-07.png]]

> [!info] Analisis Teknis Eksekusi: Dekonstruksi Perhitungan $f(n) = g(n) + h(n)$
> Diagram di atas (diadaptasi dari Teg Grenager) memperlihatkan penelusuran pohon $A^*$:
> - **Akar $S$:** $g = 0, h = 6 \implies f(S) = 6$.
> - **Simpul $a$:** $g = 1, h = 5 \implies f(a) = 1 + 5 = 6$.
> - **Dari simpul $a$, dibangkitkan tiga cabang:**
>   - Simpul $b$: $g = 1 + 1 = 2, h = 6 \implies f(b) = 2 + 6 = 8$.
>   - Simpul $d$: $g = 1 + 3 = 4, h = 2 \implies f(d) = 4 + 2 = 6$.
>   - Simpul $e$: $g = 1 + 8 = 9, h = 1 \implies f(e) = 9 + 1 = 10$.
> - **Pemilihan Fringe:** Di antara $b$ ($f=8$), $d$ ($f=6$), dan $e$ ($f=10$), antrean prioritas memilih simpul dengan $f$ terkecil, yaitu **simpul $d$ ($f=6$)**.
> - **Dari simpul $d$:** Cabang menuju simpul tujuan $G$ memiliki $g = 4 + 2 = 6, h = 0 \implies f(G) = 6$.
> - Jalur optimal $S \to a \to d \to G$ dengan total biaya 6 berhasil ditemukan secara efisien tanpa mengekspansi cabang-cabang mahal seperti $e$ ($f=10$) atau $c$ ($f=10$).

---

### 3.3 Syarat Penghentian Kritis Algoritma A* (When Should A* Terminate?)

Salah satu kesalahan paling fatal dalam mengimplementasikan algoritma $A^*$ adalah menghentikan pencarian terlalu dini.

![[ai-informed-astar-termination-condition-08.png]]

> [!info] Analisis Teknis Kasus: Bahaya Berhenti Saat Enqueue
> Perhatikan graf pada gambar di atas:
> - Terdapat simpul awal $S$, dua perantara $A$ dan $B$, serta simpul tujuan $G$.
> - Jalur atas: $S \to A$ (biaya 2), $A \to G$ (biaya 2). Total biaya aktual = $2 + 2 = 4$.
> - Jalur bawah: $S \to B$ (biaya 2), $B \to G$ (biaya 3). Total biaya aktual = $2 + 3 = 5$.
> - Heuristik: $h(S)=3, h(A)=2, h(B)=1, h(G)=0$.
>
> **Skenario Eksekusi:**
> 1. Dari $S$, kita membangkitkan $A$ ($g=2, h=2, f=4$) dan $B$ ($g=2, h=1, f=3$).
> 2. Simpul $B$ ($f=3$) di-pop terlebih dahulu dari fringe karena memiliki $f$ lebih kecil.
> 3. Saat mengekspansi $B$, suksesor $G$ dibangkitkan via jalur bawah:
>    $$
>    g(G) = 2 + 3 = 5, \quad h(G) = 0 \implies f(G) = 5
>    $$
> 4. **Jebakan Enqueue:** Pada saat ini, simpul $G$ **baru saja dimasukkan (enqueued)** ke dalam fringe via jalur $S \to B \to G$ dengan biaya 5.
>    - *Jika algoritma berhenti saat ini:* Algoritma akan mengembalikan jalur $S \to B \to G$ dengan total biaya 5. **Ini adalah solusi suboptimal!**
>    - *Padahal di dalam fringe masih ada simpul $A$* dengan $f(A) = 4 < f(G) = 5$.
> 5. **Mekanisme yang Benar (Berhenti Saat Dequeue):**
>    - Algoritma tidak berhenti. Karena simpul $A$ memiliki $f(A) = 4$, maka pada langkah berikutnya antrean prioritas akan memilih dan menge-pop simpul $A$!
>    - Dari $A$, suksesor $G$ dibangkitkan via jalur atas dengan $g(G) = 2 + 2 = 4 \implies f(G) = 4$.
>    - Sekarang simpul $G$ via jalur atas ($f=4$) memiliki prioritas lebih tinggi daripada $G$ via jalur bawah ($f=5$).
>    - Ketika simpul $G$ ($f=4$) **di-dequeue / di-pop** dari fringe, barulah algoritma berhenti dan mengembalikan jalur optimal berbiaya 4.

> [!important] Aturan Emas Terminasi $A^*$
> **JANGAN PERNAH** menghentikan pencarian ketika simpul tujuan dimasukkan (*enqueue / push*) ke dalam antrean fringe!
> **HANYA HENTIKAN PENCARIAN KETIKA SIMPUL TUJUAN DIKELUARKAN (*DEQUEUE / POP*) DARI ANTREAN FRINGE!**

---

### Kuis Interaktif Subbab 3: Algoritma Pencarian A* (A* Search) dan Prinsip Unifikasi Evaluasi

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-informed-quiz-subbab-03.html]]

---

## 4. Kondisi Optimalitas A*: Admissibility, Consistency, dan Kontur Pencarian

### 4.1 Mengapa A* Bisa Menjadi Suboptimal? Analisis Contoh Penyangkal

Apakah formulasi $f(n) = g(n) + h(n)$ secara otomatis menjamin solusi optimal? **TIDAK SELALU.** Performa $A^*$ bergantung secara mutlak pada kualitas dan sifat matematis dari fungsi heuristik $h(n)$ yang digunakan.

![[ai-informed-astar-optimality-counterexample-09.png]]

> [!info] Analisis Teknis Kasus: Contoh Penyangkal Optimalitas Akibat Heuristik Pesimistis
> Perhatikan contoh penyangkal pada gambar di atas:
> - Simpul awal $S$, simpul perantara $A$, dan simpul tujuan $G$.
> - Jalur atas: $S \to A$ (biaya 1), $A \to G$ (biaya 3). Total biaya optimal sejati = $1 + 3 = 4$.
> - Jalur bawah langsung: $S \to G$ (biaya 5).
> - Fungsi heuristik yang diberikan: $h(S) = 7, h(A) = 6, h(G) = 0$.
>
> **Apa yang Terjadi Saat Pencarian?**
> 1. Dari $S$, kita membangkitkan $A$ dan $G$:
>    - Simpul $A$: $g(A) = 1, h(A) = 6 \implies f(A) = 1 + 6 = 7$.
>    - Simpul $G$: $g(G) = 5, h(G) = 0 \implies f(G) = 5 + 0 = 5$.
> 2. Priority queue membandingkan $f(A) = 7$ vs $f(G) = 5$.
> 3. Karena $5 < 7$, antrean prioritas langsung menge-pop simpul $G$!
> 4. Algoritma berhenti dan mengembalikan jalur langsung $S \to G$ dengan biaya 5.
> 5. **Jalur optimal $S \to A \to G$ (biaya 4) terlewatkan dan tidak pernah dieksplorasi!**
>
> **Akar Masalah:** Nilai heuristik $h(A) = 6$ melebih-lebihkan biaya riil sebenarnya ($h^*(A) = 3$). Nilai estimasi yang terlalu tinggi (pesimistis) membuat nilai $f(A)$ membengkak secara semu menjadi 7, sehingga memerangkap simpul $A$ di dasar antrean fringe.

---

### 4.2 Syarat Admisibilitas (Admissible Heuristics)

Untuk mencegah kegagalan di atas, kita menuntut fungsi heuristik memenuhi kriteria **Admisibilitas (*Admissibility*)**:

#### Definisi Matematis Admisibilitas

$$
0 \le h(n) \le h^*(n)
$$

Definisi variabel dan interpretasi formal:
- $h(n)$: Nilai fungsi heuristik yang dihitung untuk simpul $n$.
- $h^*(n)$: Biaya riil sebenarnya (*true optimal cost*) dari simpul $n$ menuju keadaan tujuan terdekat.
- **Sifat Dasar:** Suatu heuristik dikatakan **admissible** jika ia bersifat **optimistis**, yaitu **tidak pernah melebih-lebihkan (*never overestimates*) biaya riil ke tujuan**.

![[ai-informed-admissibility-concept-10.png]]

> [!info] Analisis Teknis Konsep: Dinamika Heuristik Optimistis vs Pesimistis
> Gambar di atas mengilustrasikan metafora instrumen pengukur heuristik:
> 1. **Inadmissible / Pessimistic Heuristic (Kiri):** Memprediksi biaya yang lebih mahal dari kenyataan. Heuristik pesimistis merusak optimalitas karena **memerangkap rencana-rencana bagus di dalam fringe** (*trapping good plans on the fringe*).
> 2. **Admissible / Optimistic Heuristic (Kanan):** Memprediksi biaya yang lebih murah atau sama dengan kenyataan. Heuristik optimistis memperlambat ekspansi rencana-rencana buruk, namun **tidak pernah melebihi biaya sebenarnya**, sehingga menjamin bahwa jalur optimal tidak akan pernah terlewati.

> [!important] Teorema Optimalitas $A^*$ pada Tree Search
> Jika algoritma $A^*$ dieksekusi menggunakan kerangka **Tree Search**, dan fungsi heuristik $h(n)$ bersifat **Admissible** ($0 \le h(n) \le h^*(n)$), maka $A^*$ **DIJAMIN LENGKAP DAN OPTIMAL**.

---

### 4.3 Syarat Konsistensi / Monotonisitas (Consistency / Monotonicity) untuk Graph Search

Jika algoritma $A^*$ diterapkan pada **Graph Search** (di mana simpul yang sudah dikunjungi disimpan di dalam himpunan *Explored Set / Closed List* agar tidak diekspansi ulang), syarat admisibilitas saja belum cukup untuk menjamin optimalitas tanpa komputasi mahal membuka kembali (*re-opening*) simpul.

Graph Search membutuhkan syarat yang lebih ketat, yaitu **Konsistensi (*Consistency*)** atau **Monotonisitas (*Monotonicity*)**:

#### Definisi Matematis Konsistensi (Ketaksamaan Segitiga)

$$
h(n) \le c(n, a, n') + h(n')
$$

Definisi variabel:
- $n$: Simpul induk saat ini.
- $a$: Aksi legal yang mengekspansi $n$ menjadi suksesor $n'$.
- $c(n, a, n')$: Biaya langkah transisi dari $n$ ke $n'$.
- $h(n')$: Nilai estimasi heuristik dari suksesor $n'$ ke tujuan.

#### Konsekuensi Krusial Konsistensi
Jika heuristik $h$ konsisten, maka nilai fungsi evaluasi total $f(n)$ di sepanjang cabang pencarian **tidak pernah menurun (*non-decreasing*)**:

$$
f(n') = g(n') + h(n') = g(n) + c(n, a, n') + h(n') \ge g(n) + h(n) = f(n)
$$

Implikasi rekayasa dari konsistensi:
1. Ketika $A^*$ memilih simpul untuk di-pop dari fringe, **jalur optimal menuju keadaan simpul tersebut sudah pasti ditemukan**.
2. Simpul yang sudah masuk ke *Explored Set* tidak akan pernah perlu diperbarui atau dibuka kembali (*no node needs to be re-opened*).
3. **Teorema:** Setiap heuristik yang konsisten otomatis bersifat admisibel ($h \text{ consistent} \implies h \text{ admissible}$).

---

### 4.4 Geometri Kontur Pencarian: UCS vs Greedy vs A*

![[ai-informed-ucs-vs-astar-contours-11.png]]

> [!info] Analisis Teknis Komparatif: Geometri Kontur Pencarian
> Gambar di atas menyajikan perbandingan visual bentuk gelombang kontur pencarian:
> 1. **Uniform-Cost Search (Atas):**
>    - Kontur berbentuk **lingkaran konsentris simetris** yang berpusat di simpul awal $S$.
>    - Eksplorasi mengembang merata ke seluruh 360 derajat arah mata angin tanpa panduan posisi tujuan $G$.
> 2. **Greedy Best-First Search:**
>    - Kontur menyempit tajam menukik lurus ke arah tujuan $G$.
>    - Sangat rentan tersesat di jurang atau jalan buntu yang memaksanya melakukan backtracking ekstensif.
> 3. **$A^*$ Search (Bawah):**
>    - Kontur berbentuk **elips yang terfokus membentang langsung dari simpul awal ke simpul tujuan**.
>    - $A^*$ memfokuskan sebagian besar komputasinya ke arah tujuan, namun tetap melebar secukupnya ke samping (*hedges its bets*) guna menjamin bahwa jalur alternatif berbiaya murah tidak terabaikan.

---

### Kuis Interaktif Subbab 4: Kondisi Optimalitas A*: Admissibility, Consistency, dan Kontur Pencarian

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-informed-quiz-subbab-04.html]]

---

## 5. Rekayasa Desain Heuristik, Komparasi Kinerja, dan Aplikasi Dunia Nyata

### 5.1 Metodologi Perancangan Heuristik Admisibel via Relaxed Problems

Bagaimana seorang insinyur AI merancang fungsi heuristik yang dijamin admisibel tanpa harus menebak-nebak? Teknik formal paling baku adalah menggunakan **Masalah yang Diperlonggar (*Relaxed Problems*)**.

> [!note] Prinsip Masalah yang Diperlonggar (Relaxed Problem)
> Sebuah masalah dengan aturan atau batasan yang dikurangi (*fewer restrictions on actions*) disebut masalah yang diperlonggar.
> **Biaya solusi eksak untuk masalah yang diperlonggar SELALU merupakan heuristik yang admisibel untuk masalah aslinya.**

#### Studi Kasus Klasik: Permainan 8-Puzzle
Pada permainan 8-puzzle (papan $3 \times 3$ dengan 8 ubin bernomor dan 1 petak kosong), aturan aslinya adalah: *"Ubin dapat berpindah dari petak A ke petak B jika petak B bertetangga langsung dengan A DAN petak B dalam keadaan kosong."*

Kita dapat memperlonggar aturan ini untuk menurunkan heuristik:
1. **Relaksasi 1 (Ubin dapat berpindah ke petak mana pun secara bebas):**
   - Menghasilkan heuristik **$h_1$: Jumlah Ubin yang Salah Tempat (*Misplaced Tiles*)**.
   - Setiap ubin yang belum berada di posisi tujuannya dihitung 1 langkah pemindahan.
2. **Relaksasi 2 (Ubin dapat berpindah ke petak tetangga meskipun petak tetangga sudah terisi):**
   - Menghasilkan heuristik **$h_2$: Total Jarak Manhattan (*Manhattan Distance*)**.
   - Jumlahan jarak vertikal dan horizontal setiap ubin dari posisinya saat ini ke posisi tujuannya.

#### Konsep Dominasi Heuristik (Heuristic Dominance)
Jika kita memiliki dua heuristik admisibel $h_1$ dan $h_2$, dan untuk setiap simpul $n$ berlaku:
$$
h_2(n) \ge h_1(n)
$$
Maka kita menyatakan bahwa **$h_2$ mendominasi $h_1$ ($h_2$ dominates $h_1$)**.

- **Implikasi Efisiensi:** $h_2$ memberikan estimasi yang lebih ketat dan lebih mendekati biaya riil $h^*$.
- **Teorema:** Algoritma $A^*$ yang menggunakan $h_2$ **dijamin mengekspansi simpul lebih sedikit atau sama dengan** $A^*$ yang menggunakan $h_1$. Oleh karena itu, $h_2$ adalah heuristik yang superior.

---

### 5.2 Evaluasi Komparatif Kinerja: Greedy vs UCS vs A* pada Labirin Pacman

![[ai-informed-comparison-maze-12.png]]

> [!info] Analisis Teknis Komparatif: Uji Kinerja pada Labirin Pacman
> Gambar di atas menyajikan perbandingan eksperimental ketiga algoritma pada lingkungan labirin yang identik:
> 1. **Greedy Best-First Search (Kiri):**
>    - Mengekspansi simpul paling sedikit di awal, namun langsung terperangkap menabrak dinding buntu karena murni tertarik oleh koordinat tujuan.
>    - Mengembalikan solusi jalur yang berliku dan suboptimal.
> 2. **Uniform-Cost Search (Tengah):**
>    - Mengekspansi hampir seluruh area labirin secara merata (area berwarna abu-abu sangat luas).
>    - Menemukan solusi optimal, namun memboroskan memori dan waktu komputasi secara ekstrem.
> 3. **$A^*$ Search (Kanan):**
>    - Area simpul yang diekspansi sangat terarah menyusuri koridor yang relevan menuju tujuan.
>    - **Menemukan solusi optimal yang sama persis dengan UCS**, namun dengan jumlah ekspansi simpul yang jauh lebih hemat.

---

### 5.3 Spektrum Aplikasi Luas Algoritma A* di Industri

Algoritma $A^*$ merupakan salah satu algoritma paling berpengaruh dalam sejarah ilmu komputer modern dengan spektrum aplikasi lintas disiplin:
1. **Industri Video Game (*Game Pathfinding*):**
   - Standar mutlak navigasi pergerakan karakter, NPC, dan unit militer dalam game RTS (*StarCraft, Age of Empires*) dan RPG (*Warcraft, Dota 2*).
2. **Sistem Perutean Navigasi Global (GPS & Maps):**
   - Inti dari mesin penentu rute jalan raya pada Google Maps, Apple Maps, Waze, dan OpenStreetMap untuk menghitung rute tercepat dan termurah.
3. **Perencanaan Gerak Robotika (*Robot Motion Planning*):**
   - Kendali navigasi mobil otonom (*self-driving cars*), robot pembersih vakum, dan perencanaan artikulasi lengan robot industri di pabrik otomotif.
4. **Pemrosesan Bahasa Alami (*NLP & Translation*):**
   - Algoritma pencarian parsing struktur kalimat (*syntactic parsing*) dan penerjemahan mesin (*machine translation*) berbasis model graf keadaan kata.
5. **Pengenalan Ucapan (*Speech Recognition*):**
   - Menemukan sekuens kata paling mungkin dari sinyal akustik (*Viterbi / $A^*$ decoding*).

---

### Kuis Interaktif Subbab 5: Rekayasa Desain Heuristik, Komparasi Kinerja, dan Aplikasi Dunia Nyata

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-informed-quiz-subbab-05.html]]

---

## Rangkuman Bab: Informed / Heuristic Search Algorithms

### Tujuan & Ruang Lingkup
Modul **Kuliah 04: Penelusuran Terbimbing (Informed Search)** membangun lompatan konseptual penting dari penelusuran buta menuju penelusuran cerdas berbasis pengetahuan domain. Pembahasan merentang dari definisi formal heuristik $h(n)$, masalah pembalikan pancake, dekonstruksi Greedy Best-First Search, formulasi unifikasi $A^*$ ($f = g + h$), analisis syarat matematis admisibilitas dan konsistensi, hingga rekayasa desain heuristik via *relaxed problems*.

### Ringkasan Komprehensif per Subbab
1. **Landasan Heuristik & Pancake Problem:** Penelusuran buta boros komputasi karena ketiadaan panduan arah. Fungsi heuristik $h(n)$ mengestimasi biaya maju ke tujuan ($h(\text{Goal}) = 0$). Studi kasus pancake Gates & Papadimitriou (1978) menunjukkan pentingnya abstraksi biaya langkah.
2. **Greedy Best-First Search:** Memprioritaskan simpul dengan $f(n) = h(n)$ terkecil. Bersifat miopik/rabun dekat; pada peta Romania tertipu rute Fagaras ($450\text{ km}$) daripada rute optimal Rimnicu Vilcea ($418\text{ km}$). Tidak lengkap pada tree search dan tidak optimal.
3. **Algoritma $A^*$ Search:** Menyatukan biaya masa lalu $g(n)$ dan estimasi masa depan $h(n)$ via $f(n) = g(n) + h(n)$. Aturan terminasi mutlak: $A^*$ hanya boleh berhenti ketika simpul tujuan di-dequeue / di-pop dari fringe, bukan saat di-enqueue.
4. **Admisibilitas & Konsistensi:** Heuristik admisibel bersifat optimistis ($0 \le h(n) \le h^*(n)$), menjamin optimalitas pada Tree Search. Untuk Graph Search, dibutuhkan syarat konsistensi (ketaksamaan segitiga $h(n) \le c + h(n')$) agar simpul yang sudah dieksplorasi tidak perlu dibuka kembali.
5. **Perancangan Heuristik & Aplikasi:** Heuristik admisibel diturunkan secara sistematis dari solusi eksak *relaxed problems*. Heuristik yang mendominasi ($h_2 \ge h_1$) memangkas ruang pencarian lebih efisien. $A^*$ menjadi pilar utama industri game, navigasi GPS, robotika, dan NLP.

### Matriks Komparasi Algoritma Pencarian Terbimbing vs Tak Terbimbing

| Algoritma | Fungsi Evaluasi $f(n)$ | Basis Pengurutan Fringe | Jaminan Lengkap? (*Complete*) | Jaminan Optimal? (*Optimal*) | Bentuk Geometri Kontur |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Uniform-Cost Search (UCS)** | $f(n) = g(n)$ | Biaya mundur terendah | Ya (jika $c \ge \epsilon > 0$) | Ya (Biaya terendah $C^*$) | Lingkaran konsentris simetris |
| **Greedy Best-First Search** | $f(n) = h(n)$ | Estimasi maju terendah | Tidak (Tree) / Ya (Graph berhingga) | Tidak (Rentan rute buruk) | Menukik sempit ke arah tujuan |
| **$A^*$ Search (Tree Search)** | $f(n) = g(n) + h(n)$ | Total estimasi termurah | Ya (jika $h$ admisibel & $c > 0$) | Ya (jika $h$ admisibel) | Elips terfokus ke arah tujuan |
| **$A^*$ Search (Graph Search)** | $f(n) = g(n) + h(n)$ | Total estimasi termurah | Ya (jika $h$ konsisten & $c > 0$) | Ya (jika $h$ konsisten) | Elips terfokus ke arah tujuan |

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik bab ini. Tuliskan analisis Anda di lembar interaktif berikut lalu bandingkan dengan rubrik penilaian resmi:

![[ai-informed-quiz-essay-akhir-bab.html]]

---

### 📝 Bedah Soal Ujian 1 (UTS 2020): Solusi Komprehensif 5 Algoritma (DFS, BFS, UCS, Greedy, dan A*) pada Graf dengan Self-Loop

![[ai-search-graph-uts2020-selfloop-heuristics.png]]
*Gambar 4.15: Topologi Graf Berarah dengan Self-Loop pada Simpul B ($B \xrightarrow{11} B$) dan Nilai Heuristik Lengkap (UTS 2020).*

#### 1. Deskripsi Persoalan Formal dan Parameter Masalah
Diberikan graf berarah dengan bobot busur (*step costs*) dan nilai heuristik simpul (*heuristic values*) sebagai berikut:
* **Himpunan Simpul & Nilai Heuristik:**
  $$h(S) = 5, \quad h(A) = 16, \quad h(B) = 8, \quad h(C) = 9, \quad h(G) = 0$$
* **Himpunan Busur Berarah Berbobot:**
  $$S \xrightarrow{9} A, \quad S \xrightarrow{2} B, \quad A \xrightarrow{9} C, \quad B \xrightarrow{5} C, \quad B \xrightarrow{11} B \text{ (self-loop)}, \quad C \xrightarrow{10} G$$
* **Simpul Awal:** $S$
* **Simpul Tujuan (*Goal*):** $G$

**Aturan Standar Ujian:**
1. *Urutan Suksesor (*Tie-Breaking*):* Anak diurutkan secara **alfabetis / abjad** ($A$ didahulukan sebelum $B$).
2. *Waktu Uji Tujuan (*Goal Test*):* Dilakukan saat simpul **diambil/dikeluarkan dari antrean** (*upon expansion/pop*).
3. *Struktur Pencarian:* Dianalisis di bawah paradigma **Tree Search** (sebagaimana kunci kuis standar UTS) dan dilengkapi catatan perilaku pada **Graph Search**.

---

#### 2. Penelusuran Algoritma 1: Depth-First Search (DFS)
* **Struktur Data Fringe:** **LIFO Stack** (Last-In, First-Out).
* **Mekanisme:** Mengekspansi cabang terdalam lebih dulu. Anak dimasukkan ke stack dengan urutan terbalik ($B$ lalu $A$) agar anak berabjad awal ($A$) berada di puncak stack dan di-pop pertama kali.

| Langkah | Simpul Diambil (*Pop*) | Uji Tujuan | Suksesor Dibangkitkan | Kondisi LIFO Stack (*Top di Kanan*) |
| :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | — | — | `[S]` |
| **1** | **$S$** | Bukan Goal | $A$ (urut 1), $B$ (urut 2) $\implies$ push $B$, lalu push $A$ | `[B, A]` |
| **2** | **$A$** | Bukan Goal | $C$ $\implies$ push $C$ | `[B, C]` |
| **3** | **$C$** | Bukan Goal | $G$ $\implies$ push $G$ | `[B, G]` |
| **4** | **$G$** | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[B]` |

* **Urutan Simpul Diambil (*Order of Expansion*):** $\mathbf{S, A, C, G}$
* **Jalur Solusi Ditemukan (*Path Found*):** $S \to A \to C \to G$
* **Jumlah Busur (*Arc Count*):** 3 busur
* **Total Biaya Jalur (*Path Cost*):** $c(S, A) + c(A, C) + c(C, G) = 9 + 9 + 10 = \mathbf{28}$
* **Analisis Kritis:** DFS langsung menelusuri cabang kiri ($A$). Karena urutan abjad mengutamakan $A$ dibanding $B$, DFS beruntung **tidak pernah menyentuh simpul $B$**, sehingga terhindar dari jebakan *infinite loop* pada *self-loop* $B \xrightarrow{11} B$.

---

#### 3. Penelusuran Algoritma 2: Breadth-First Search (BFS)
* **Struktur Data Fringe:** **FIFO Queue** (First-In, First-Out).
* **Mekanisme:** Mengekspansi simpul lapis demi lapis (*level-by-level* / kedalaman terendah) tanpa memedulikan bobot busur.

| Langkah | Simpul Diambil (*Pop*) | Kedalaman ($d$) | Uji Tujuan | Suksesor Dibangkitkan | Kondisi FIFO Queue |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | $0$ | — | — | `[S]` |
| **1** | **$S$** | $0$ | Bukan Goal | $A$ ($d=1$), $B$ ($d=1$) | `[A, B]` |
| **2** | **$A$** | $1$ | Bukan Goal | $C$ ($d=2$, via $A$) | `[B, C (via A)]` |
| **3** | **$B$** | $1$ | Bukan Goal | $C$ ($d=2$, via $B$), $B$ ($d=2$, via loop) | `[C (via A), C (via B), B]` |
| **4** | **$C$ (via $A$)** | $2$ | Bukan Goal | $G$ ($d=3$) | `[C (via B), B, G]` |
| **5** | **$C$ (via $B$)** | $2$ | Bukan Goal | $G$ ($d=3$) | `[B, G, G]` |
| **6** | *(atau pada Graph Search)* | — | — | *(Simpul duplikat dilewati)* | — |
| **Akhir** | **$G$** | $3$ | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[]` |

* **Urutan Simpul Diambil (*Order of Expansion* pada Graph Search):** $\mathbf{S, A, B, C, G}$
* **Jalur Solusi Ditemukan (*Path Found*):** $S \to A \to C \to G$ *(karena simpul $C$ pertama kali dibangkitkan dari $A$)*
* **Jumlah Busur (*Arc Count*):** 3 busur
* **Total Biaya Jalur (*Path Cost*):** $9 + 9 + 10 = \mathbf{28}$
* **Analisis Kritis:** BFS menghasilkan jalur berbiaya $28$ (bukan jalur optimal $17$) karena kedua jalur memiliki jumlah hop kedalaman yang sama ($d=3$). Karena $A$ masuk antrean sebelum $B$, jalur via $A$ yang dipertahankan.

---

#### 4. Penelusuran Algoritma 3: Uniform-Cost Search (UCS)
* **Struktur Data Fringe:** **Min-Priority Queue** berdasarkan akumulasi biaya panah dari titik awal:
  $$f_{\text{UCS}}(n) = g(n) = \sum \text{bobot panah dari } S$$
* **Mekanisme:** Heuristik $h(n)$ diabaikan total. Selalu mengekspansi simpul dengan total biaya kumulatif termurah.

| Langkah | Simpul Diambil (*Pop*) | Biaya $g$ | Uji Tujuan | Suksesor Dibangkitkan & Akumulasi Biaya | Kondisi Min-Priority Queue (*Frontier*) |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | $0$ | — | — | `[(S, g=0)]` |
| **1** | **$S$** | $0$ | Bukan Goal | - $A: 0+9 = 9$, path $S \to A$<br>- $B: 0+2 = 2$, path $S \to B$ | `[(B, g=2), (A, g=9)]` |
| **2** | **$B$** | **$2$** | Bukan Goal | - $C: 2+5 = 7$, path $S \to B \to C$<br>- $B: 2+11 = 13$, path $S \to B \to B$ | `[(C, g=7), (A, g=9), (B, g=13)]` |
| **3** | **$C$** | **$7$** | Bukan Goal | - $G: 7+10 = 17$, path $S \to B \to C \to G$ | `[(A, g=9), (B, g=13), (G, g=17)]` |
| **4** | **$A$** | **$9$** | Bukan Goal | - $C: 9+9 = 18$ *(diabaikan karena $C$ sudah berbiaya $7$)* | `[(B, g=13), (G, g=17)]` |
| **5** | **$B$** | **$13$** | Bukan Goal | *(Diabaikan / diekspansi menghasilkan biaya $\ge 18$)* | `[(G, g=17)]` |
| **6** | **$G$** | **$17$** | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[]` |

* **Urutan Simpul Diambil (*Order of Expansion*):** $\mathbf{S, B, C, A, G}$ *(atau $S, B, C, A, B, G$ pada Tree Search)*
* **Jalur Solusi Ditemukan (*Path Found*):** $S \to B \to C \to G$
* **Jumlah Busur (*Arc Count*):** 3 busur
* **Total Biaya Jalur (*Path Cost*):** $2 + 5 + 10 = \mathbf{17}$ (Optimal / Termurah!)
* **Analisis Kritis:** UCS **kebal terhadap jebakan self-loop** karena setiap kali memutar di loop $B \xrightarrow{11} B$, biayanya bertambah besar ($2 \to 13 \to 24$), sehingga antrean prioritas otomatis meninggalkannya dan memilih memproses $C$ ($g=7$) lalu $A$ ($g=9$).

---

#### 5. Penelusuran Algoritma 4: Greedy Best-First Search
* **Struktur Data Fringe:** **Min-Priority Queue** berdasarkan estimasi sisa jarak ke tujuan murni:
  $$f_{\text{Greedy}}(n) = h(n)$$
* **Mekanisme:** Bobot panah $g(n)$ diabaikan total. Selalu memilih simpul dengan nilai $h$ terkecil (bersifat serakah / *myopic*).

| Langkah | Simpul Diambil (*Pop*) | Nilai $f = h$ | Uji Tujuan | Suksesor Dibangkitkan & Nilai $h$ | Kondisi Frontier |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | $5$ | — | — | `[(S, h=5)]` |
| **1** | **$S$** | $5$ | Bukan Goal | - $A$ dengan $h=16$<br>- $B$ dengan $h=8$ | `[(B, h=8), (A, h=16)]` |
| **2** | **$B$** | **$8$** | Bukan Goal | - $C$ dengan $h=9$<br>- $B$ *(via self-loop)* dengan $h=8$ | `[(B_baru, h=8), (C, h=9), (A, h=16)]` |
| **3** | **$B_{\text{baru}}$** | **$8$** | Bukan Goal | - $C$ dengan $h=9$<br>- $B$ *(via self-loop)* dengan $h=8$ | `[(B_baru, h=8), (C, h=9), (A, h=16)]` |
| **4** | **$B$ lagi** | **$8$** | Bukan Goal | *(Siklus Berulang Tanpa Henti)* | `[(B, h=8), ...]` |

* **Urutan Simpul Diambil (*Order of Expansion*):** $\mathbf{S, B, B, B, \dots}$ *(Infinite Loop!)*
* **Jalur Solusi Ditemukan (*Path Found*):** **TIDAK ADA SOLUSI (Gagal / Incomplete)**
* **Total Biaya Jalur (*Path Cost*):** $\infty$
* **Analisis Kritis:** Karena $h(B) = 8$ bernilai **lebih kecil** dibanding $h(C) = 9$, antrean prioritas Greedy akan **selalu memprioritaskan $B$ daripada $C$**. Akibatnya, Greedy berputar-putar selamanya di simpul $B$ dan membuktikan kelemahan fatal sifat *incompleteness* Greedy pada *Tree Search*.

---

#### 6. Penelusuran Algoritma 5: $A^*$ Search
* **Struktur Data Fringe:** **Min-Priority Queue** berdasarkan fungsi unifikasi:
  $$f(n) = g(n) + h(n)$$
* **Mekanisme:** Memadukan kehati-hatian akumulasi biaya riil $g(n)$ dengan bimbingan terarah heuristik $h(n)$.

| Langkah | Simpul Diambil (*Pop*) | Biaya $g$ | Heuristik $h$ | Nilai $f = g + h$ | Suksesor Dibangkitkan & Nilai Evaluasi $f$ | Kondisi Min-Priority Queue (*Frontier*) |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | $0$ | $5$ | $f=5$ | — | `[(S, g=0, h=5, f=5)]` |
| **1** | **$S$** | $0$ | $5$ | $f=5$ | - $A: g=9, h=16 \implies f = 9+16 = \mathbf{25}$<br>- $B: g=2, h=8 \implies f = 2+8 = \mathbf{10}$ | `[(B, f=10), (A, f=25)]` |
| **2** | **$B$** | $2$ | $8$ | **$f=10$** | - $C: g=2+5=7, h=9 \implies f = 7+9 = \mathbf{16}$<br>- $B: g=2+11=13, h=8 \implies f = 13+8 = \mathbf{21}$ | `[(C, f=16), (B, f=21), (A, f=25)]` |
| **3** | **$C$** | $7$ | $9$ | **$f=16$** | - $G: g=7+10=17, h=0 \implies f = 17+0 = \mathbf{17}$ | `[(G, f=17), (B, f=21), (A, f=25)]` |
| **4** | **$G$** | $17$ | $0$ | **$f=17$** | **GOAL TERCAPAI!** *(Berhenti)* | `[(B, f=21), (A, f=25)]` |

* **Urutan Simpul Diambil (*Order of Expansion*):** $\mathbf{S, B, C, G}$
* **Jalur Solusi Ditemukan (*Path Found*):** $S \to B \to C \to G$
* **Jumlah Busur (*Arc Count*):** 3 busur
* **Total Biaya Jalur (*Path Cost*):** $2 + 5 + 10 = \mathbf{17}$ (Optimal / Termurah!)
* **Analisis Kritis:** $A^*$ bekerja dengan **efisiensi superior**:
  1. $A^*$ **tidak terjebak loop** pada $B$ karena nilai $f(B_{\text{loop}}) = 13 + 8 = 21$, yang kalah bersaing dengan $C$ ($f=16$).
  2. $A^*$ **tidak perlu mengekspansi simpul $A$**, karena nilai $f(A) = 25$ jauh lebih buruk daripada solusi tujuan $G$ ($f=17$). Simpul $A$ dibiarkan mengendap di antrean tanpa pernah disentuh!

---

#### 7. Matriks Perbandingan Komprehensif Kelima Algoritma

| Algoritma | Fungsi Prioritas $f(n)$ | Urutan Simpul Diambil (*Expansion*) | Jalur Solusi | Jumlah Busur | Total Biaya ($g$) | Status Optimalitas & Catatan |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **DFS** | LIFO Stack (Cabang Terdalam) | $S, A, C, G$ | $S \to A \to C \to G$ | 3 | **28** | Sub-optimal; beruntung tidak masuk loop karena urutan abjad $A$ dulu. |
| **BFS** | FIFO Queue (Lapis per Lapis) | $S, A, B, C, G$ | $S \to A \to C \to G$ | 3 | **28** | Sub-optimal; memilih jalur $A$ karena dimasukkan ke antrean lebih awal. |
| **UCS** | $f(n) = g(n)$ (Akumulasi Bobot) | $S, B, C, A, G$ | $S \to B \to C \to G$ | 3 | **17** | **Optimal!** Menemukan jalur termurah tapi harus mengekspansi $A$ ($g=9$). |
| **Greedy** | $f(n) = h(n)$ (Estimasi Heuristik) | $S, B, B, B, \dots$ | **Gagal (Loop)** | — | $\infty$ | **Gagal total** terjebak siklus pada $B$ karena $h(B)=8 < h(C)=9$. |
| **$A^*$** | $f(n) = g(n) + h(n)$ | $\mathbf{S, B, C, G}$ | $S \to B \to C \to G$ | 3 | **17** | **Optimal dan Tercepat!** Langsung mencapai $G$ tanpa mengekspansi $A$. |

---

### 📝 Bedah Soal Ujian 2 (UTS 2021 No. 9): Navigasi Robot Menuju Tanaman (5 Algoritma Pencarian & Tabel 1)

![[ai-search-graph-uts2021-robot-plant.png]]
*Gambar 4.16: State Search Graph Navigasi Robot Menuju Tanaman dengan Bobot Busur dan Nilai Heuristik Simpul (UTS 2021 No. 9).*

#### 1. Deskripsi Persoalan Formal dan Parameter Masalah
Sebuah robot di lokasi $S$ akan bergerak menuju tanaman yang berada di lokasi $G$ untuk mengambil citra tanaman tersebut. Jalur yang dapat dilewati robot disajikan dalam *State Search Graph* berarah di atas dengan parameter matematis:
* **Himpunan Simpul & Nilai Heuristik:**
  $$h(S) = 6, \quad h(M) = 8, \quad h(O) = 5, \quad h(P) = 9, \quad h(G) = 0$$
* **Himpunan Busur Berarah Berbobot (*Step Costs*):**
  $$S \xrightarrow{7} M, \quad S \xrightarrow{2} O, \quad O \xrightarrow{11} O \text{ (self-loop)}, \quad O \xrightarrow{5} P, \quad M \xrightarrow{6} P, \quad P \xrightarrow{11} G$$
* **Simpul Awal (*Start State*):** $S$ (lokasi robot)
* **Simpul Tujuan (*Goal State*):** $G$ (lokasi tanaman)

**Aturan Standar Ujian (Sesuai Petunjuk Kuis Resmi):**
1. **Model Pencarian:** Menggunakan **Graph Search** (menyimpan himpunan *explored / closed set* agar simpul yang sudah dieksplorasi tidak dikunjungi kembali).
2. **Urutan Suksesor (*Tie-Breaking*):** Anak diturunkan dalam urutan **alfabetis / abjad** (contoh: anak dari $S$ adalah $(M, O)$ karena $M$ mendahului $O$).
3. **Waktu Uji Tujuan (*Goal Test*):** Dilakukan saat simpul **diambil/dikeluarkan dari frontier** (*upon expansion/pop*).
4. **Tie-Break Nilai Evaluasi Sama:** Menggunakan aturan **FIFO** (yang masuk ke antrean lebih awal di-pop lebih dulu).
5. **Pembaruan Frontier (UCS / $A^*$):** Frontier diperbarui (*decrease-key*) jika ditemukan jalur menuju simpul yang sama dengan biaya $g$ lebih kecil.
6. **Mekanisme DFS:** Memasukkan anak secara terbalik ke dalam stack agar anak dengan urutan alfabet pertama berada di puncak stack dan diambil lebih dulu. Mengabaikan suksesor yang sudah *explored*, mengizinkan duplikat di stack, dan melewati (*skip*) duplikat yang sudah *explored* saat di-pop.

---

#### 2. Tabel 1: Rekapitulasi Lengkap Isian Jawaban Ujian

Berikut adalah isian resmi **Tabel 1** yang diminta pada lembar soal:

| Search Strategy | Order of Expansion | Path Found | Cost Path Found |
| :--- | :---: | :---: | :---: |
| **Depth First Search** | `S, M, P, G` | `S-M-P-G` | **24** |
| **Breath First Search** | `S, M, O, P, G` | `S-M-P-G` | **24** |
| **Uniform Cost Search** | `S, O, M, P, G` | `S-O-P-G` | **18** |
| **Greedy (Best-First) Search** *(Graph Search)*<br>*(jika Tree Search)* | `S, O, M, P, G`<br>*(`S, O, O, O, ...`)* | `S-O-P-G`<br>*(none)* | **18**<br>*(- / none)* |
| **A* Search** | `S, O, M, P, G` | `S-O-P-G` | **18** |

---

#### 3. Jawaban Analisis Evaluasi: Strategi dengan Biaya Terendah

> **Pertanyaan Soal:** *"Setelah Tabel 1 Anda isi, strategi manakah yang menghasilkan cost path found terendah? (jawaban bisa lebih dari satu)."*

**Analisis:**
Terdapat dua alternatif jalur utama dari robot di $S$ menuju tanaman di $G$:
1. **Jalur Bawah (via $M$):** $S \to M \to P \to G$ dengan biaya $7 + 6 + 11 = \mathbf{24}$.
2. **Jalur Atas (via $O$):** $S \to O \to P \to G$ dengan biaya $2 + 5 + 11 = \mathbf{18}$.

**Jawaban Resmi:**
Strategi yang menghasilkan *cost path found* terendah (sebesar **18**) adalah:
1. **Uniform Cost Search (UCS)** $\implies \mathbf{18}$
2. **$A^*$ Search** $\implies \mathbf{18}$
*(Serta **Greedy Best-First Search** dengan biaya **18** apabila diimplementasikan menggunakan Graph Search).*

---

#### 4. Penelusuran Detail Langkah demi Langkah (*Step-by-Step Traces*)

##### A. Depth-First Search (DFS)
* **Struktur Data Fringe:** **LIFO Stack**.
* **Mekanisme:** Anak dimasukkan secara terbalik. Dari $S$, anak $(M, O)$ dimasukkan dengan urutan push $O$ lalu push $M$, sehingga $M$ berada di puncak stack.

| Langkah | Simpul Di-Pop | Uji Tujuan | Suksesor Dibangkitkan | Kondisi LIFO Stack (*Top di Kanan*) | Himpunan Explored |
| :---: | :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | — | — | `[S]` | `{}` |
| **1** | **$S$** | Bukan Goal | $M$ (urut 1), $O$ (urut 2) $\implies$ push $O$, lalu $M$ | `[O, M]` | `{S}` |
| **2** | **$M$** | Bukan Goal | $P$ $\implies$ push $P$ | `[O, P]` | `{S, M}` |
| **3** | **$P$** | Bukan Goal | $G$ $\implies$ push $G$ | `[O, G]` | `{S, M, P}` |
| **4** | **$G$** | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[O]` | `{S, M, P, G}` |

* **Order of Expansion:** $\mathbf{S, M, P, G}$
* **Path Found:** $S \to M \to P \to G$
* **Cost Path Found:** $7 + 6 + 11 = \mathbf{24}$

---

##### B. Breadth-First Search (BFS)
* **Struktur Data Fringe:** **FIFO Queue**.
* **Mekanisme:** Mengekspansi simpul lapis demi lapis (*shallowest node first*). Suksesor dimasukkan menurut abjad: $M$ lalu $O$.

| Langkah | Simpul Di-Pop | Kedalaman ($d$) | Uji Tujuan | Suksesor Dibangkitkan | Kondisi FIFO Queue | Himpunan Explored |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **0** | *(Inisialisasi)* | $0$ | — | — | `[S]` | `{}` |
| **1** | **$S$** | $0$ | Bukan Goal | $M$ ($d=1$), $O$ ($d=1$) | `[M, O]` | `{S}` |
| **2** | **$M$** | $1$ | Bukan Goal | $P$ ($d=2$, via $M$) | `[O, P (via M)]` | `{S, M}` |
| **3** | **$O$** | $1$ | Bukan Goal | $O$ *(loop, sudah explored)*, $P$ *(sudah di queue)* | `[P (via M)]` | `{S, M, O}` |
| **4** | **$P$** | $2$ | Bukan Goal | $G$ ($d=3$) | `[G]` | `{S, M, O, P}` |
| **5** | **$G$** | $3$ | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[]` | `{S, M, O, P, G}` |

* **Order of Expansion:** $\mathbf{S, M, O, P, G}$
* **Path Found:** $S \to M \to P \to G$ *(karena $P$ dimasukkan ke antrean lebih dulu melalui $M$)*
* **Cost Path Found:** $7 + 6 + 11 = \mathbf{24}$

---

##### C. Uniform-Cost Search (UCS)
* **Struktur Data Fringe:** **Min-Priority Queue** berdasarkan akumulasi bobot panah riil $g(n)$.
* **Mekanisme:** Heuristik $h$ diabaikan. Selalu mengekspansi simpul dengan total biaya kumulatif termurah.

| Langkah | Simpul Di-Pop | Biaya $g$ | Uji Tujuan | Suksesor Dibangkitkan & Akumulasi $g$ | Kondisi Priority Queue (*Frontier*) | Himpunan Explored |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **0** | *(Inisialisasi)* | $0$ | — | — | `[(S, g=0)]` | `{}` |
| **1** | **$S$** | $0$ | Bukan Goal | - $O: 0+2 = 2$, path $S \to O$<br>- $M: 0+7 = 7$, path $S \to M$ | `[(O, g=2), (M, g=7)]` | `{S}` |
| **2** | **$O$** | **$2$** | Bukan Goal | - $P: 2+5 = 7$, path $S \to O \to P$<br>- $O: 2+11 = 13$ *(loop, diabaikan)* | `[(M, g=7), (P, g=7), (O, g=13)]` | `{S, O}` |
| **3** | **$M$** | **$7$** | Bukan Goal | - $P: 7+6 = 13$ *(diabaikan karena $P$ sudah ada dengan $g=7$)* | `[(P, g=7), (O, g=13)]` | `{S, O, M}` |
| **4** | **$P$** | **$7$** | Bukan Goal | - $G: 7+11 = 18$, path $S \to O \to P \to G$ | `[(O, g=13), (G, g=18)]` | `{S, O, M, P}` |
| **5** | **$G$** | **$18$** | **GOAL TERCAPAI!** | *(Proses Berhenti)* | `[(O, g=13)]` | `{S, O, M, P, G}` |

* **Order of Expansion:** $\mathbf{S, O, M, P, G}$
* **Path Found:** $S \to O \to P \to G$
* **Cost Path Found:** $2 + 5 + 11 = \mathbf{18}$ ✨ *(Optimal / Termurah!)*
* **Catatan Kritis:** Pada Langkah 2, simpul $M$ ($g=7$) dan $P$ ($g=7$) seri (*tie*). Sesuai aturan **FIFO tie-break**, $M$ yang dimasukkan pada Langkah 1 di-pop lebih dulu mendahului $P$ yang baru masuk pada Langkah 2.

---

##### D. Greedy Best-First Search
* **Struktur Data Fringe:** **Min-Priority Queue** berdasarkan estimasi sisa jarak ke tujuan murni $f(n) = h(n)$. Bobot panah $g(n)$ diabaikan.
* **Analisis Dua Paradigma:**
  1. **Pada Graph Search (dengan Explored Set):**
     * Pop $S$ ($h=6$) $\to$ Masukkan $O$ ($h=5$) dan $M$ ($h=8$).
     * Pop $O$ ($h=5$) $\to$ Suksesor $P$ ($h=9$) dimasukkan. *Self-loop* $O$ diabaikan karena $O$ sudah masuk *explored*.
     * Pop $M$ ($h=8$) $\to$ Suksesor $P$ ($h=9$, sudah di frontier).
     * Pop $P$ ($h=9$) $\to$ Suksesor $G$ ($h=0$).
     * Pop $G$ ($h=0$) $\to$ **Goal tercapai!**
     * Order of Expansion: $\mathbf{S, O, M, P, G}$ | Path Found: $S \to O \to P \to G$ | Cost: **18**.
  2. **Pada Tree Search (tanpa Explored Set):**
     * Pop $S$ ($h=6$) $\to$ Masukkan $O$ ($h=5$) dan $M$ ($h=8$).
     * Pop $O$ ($h=5$) $\to$ Menghasilkan loop $O$ ($h=5$) dan $P$ ($h=9$).
     * Pop $O$ lagi ($h=5$) $\to$ Siklus berulang tanpa henti $\implies$ **Infinite Loop (`S, O, O, O, ...`)**, Path: `none`, Cost: `-`.

---

##### E. $A^*$ Search
* **Struktur Data Fringe:** **Min-Priority Queue** berdasarkan fungsi unifikasi $f(n) = g(n) + h(n)$.

| Langkah | Simpul Di-Pop | Biaya $g$ | Heuristik $h$ | Nilai $f = g + h$ | Suksesor Dibangkitkan & Nilai Evaluasi $f$ | Kondisi Priority Queue (*Frontier*) |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **0** | *(Inisialisasi)* | $0$ | $6$ | $f=6$ | — | `[(S, g=0, h=6, f=6)]` |
| **1** | **$S$** | $0$ | $6$ | $f=6$ | - $O: g=2, h=5 \implies f = 2+5 = \mathbf{7}$<br>- $M: g=7, h=8 \implies f = 7+8 = \mathbf{15}$ | `[(O, f=7), (M, f=15)]` |
| **2** | **$O$** | $2$ | $5$ | **$f=7$** | - $P: g=2+5=7, h=9 \implies f = 7+9 = \mathbf{16}$<br>- $O: g=2+11=13, h=5 \implies f = 13+5 = \mathbf{18}$ | `[(M, f=15), (P, f=16), (O, f=18)]` |
| **3** | **$M$** | $7$ | $8$ | **$f=15$** | - $P: g=7+6=13, h=9 \implies f = 13+9 = 22$ *(diabaikan, kalah dari $f=16$)* | `[(P, f=16), (O, f=18)]` |
| **4** | **$P$** | $7$ | $9$ | **$f=16$** | - $G: g=7+11=18, h=0 \implies f = 18+0 = \mathbf{18}$ | `[(G, f=18), (O, f=18)]` |
| **5** | **$G$** | $17$ | $0$ | **$f=18$** | **GOAL TERCAPAI!** *(Proses Berhenti)* | `[(O, f=18)]` |

* **Order of Expansion:** $\mathbf{S, O, M, P, G}$
* **Path Found:** $S \to O \to P \to G$
* **Cost Path Found:** $2 + 5 + 11 = \mathbf{18}$ ✨ *(Optimal / Termurah!)*

---

#### 5. Matriks Perbandingan Komprehensif Kelima Algoritma (UTS 2021)

| Algoritma | Basis Antrean (*Fringe*) | Order of Expansion | Path Found | Jumlah Busur | Total Biaya ($g$) | Karakteristik Utama |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **DFS** | LIFO Stack | $S, M, P, G$ | $S \to M \to P \to G$ | 3 | **24** | Sub-optimal; langsung menelusuri cabang $M$ karena urutan abjad. |
| **BFS** | FIFO Queue | $S, M, O, P, G$ | $S \to M \to P \to G$ | 3 | **24** | Sub-optimal; memilih jalur $M$ karena $M$ diantrekan lebih awal dari $O$. |
| **UCS** | Min-PQ ($g(n)$) | $S, O, M, P, G$ | $S \to O \to P \to G$ | 3 | **18** | **Optimal!** Menemukan rute termurah $S \to O \to P \to G$. |
| **Greedy** | Min-PQ ($h(n)$) | $S, O, M, P, G$ | $S \to O \to P \to G$ | 3 | **18** | Berhasil pada Graph Search; gagal loop pada Tree Search. |
| **$A^*$** | Min-PQ ($g(n)+h(n)$) | $S, O, M, P, G$ | $S \to O \to P \to G$ | 3 | **18** | **Optimal & Heuristik Terarah!** Menghasilkan jalur termurah. |



---

## Peta Konsep: Informed / Heuristic Search Algorithms

```mermaid
flowchart TD
    Root["<b>Kuliah 04: Penelusuran Terbimbing (Informed Search)</b>"]

    Root --> B1["<b>1. Landasan Heuristik & Pancake</b>"]
    B1 --> B1_1["<b>Hakikat Fungsi Heuristik</b><br/>- Estimasi forward cost h(n) dari simpul ke tujuan<br/>- Syarat batas: h(Goal) = 0 pada simpul tujuan<br/>- Kontras: backward cost g(n) vs forward estimate h(n)"]
    B1 --> B1_2["<b>Studi Kasus & Konstruksi</b><br/>- Pancake Problem: Sorting by prefix reversal (Gates 1978)<br/>- Jarak Manhattan L1 vs Jarak Euclidean L2 pada kisi<br/>- Straight-Line Distance h_SLD pada peta Romania"]

    Root --> B2["<b>2. Greedy Best-First Search</b>"]
    B2 --> B2_1["<b>Mekanisme & Fungsi Evaluasi</b><br/>- Fungsi evaluasi murni: f(n) = h(n)<br/>- Mengabaikan akumulasi biaya jalur masa lalu g(n)<br/>- Priority Queue terurut menaik berdasarkan nilai h(n)"]
    B2 --> B2_2["<b>Kegagalan Miopik & Properti</b><br/>- Kasus Romania: Memilih Fagaras (450km) daripada Rimnicu (418km)<br/>- Tidak lengkap pada tree search (rentan loop siklus)<br/>- Tidak optimal; kasus terburuk O(b^m) seperti badly-guided DFS"]

    Root --> B3["<b>3. Algoritma A* Search</b>"]
    B3 --> B3_1["<b>Unifikasi Biaya Total</b><br/>- Formulasi gabungan: f(n) = g(n) + h(n)<br/>- Menyeimbangkan backward cost g(n) & forward estimate h(n)<br/>- Menemukan jalur optimal dengan memangkas cabang mahal"]
    B3 --> B3_2["<b>Syarat Penghentian Kritis</b><br/>- Dilarang berhenti saat simpul tujuan di-enqueue (push)<br/>- Hanya sah berhenti saat tujuan di-dequeue (pop) dari fringe<br/>- Menjamin tidak ada jalur alternatif lebih murah terabaikan"]

    Root --> B4["<b>4. Admissibility & Consistency</b>"]
    B4 --> B4_1["<b>Admisibilitas (Tree Search)</b><br/>- Sifat optimistis: 0 <= h(n) <= h*(n) tidak pernah overestimate<br/>- Heuristik pesimistis merusak optimalitas (memerangkap jalur baik)<br/>- Menjamin kelengkapan & optimalitas A* pada Tree Search"]
    B4 --> B4_2["<b>Konsistensi & Kontur Pencarian</b><br/>- Syarat Graph Search: Ketaksamaan segitiga h(n) <= c + h(n')<br/>- Memastikan f(n) non-decreasing (simpul tak perlu di-reopen)<br/>- Kontur elips terarah ke tujuan vs lingkaran simetris UCS"]

    Root --> B5["<b>5. Desain Heuristik & Aplikasi</b>"]
    B5 --> B5_1["<b>Metodologi Relaxed Problems</b><br/>- Menghapus batasan aturan aksi dari masalah asli<br/>- Solusi eksak masalah terelaksasi = heuristik admisibel<br/>- Dominasi heuristik: h2 >= h1 menjamin ekspansi lebih sedikit"]
    B5 --> B5_2["<b>Aplikasi Lintas Industri</b><br/>- Video Games: Pathfinding navigasi unit RTS/RPG<br/>- Perutean GPS: Mesin routing peta digital (Google Maps)<br/>- Robotika & NLP: Motion planning lengan robot & parsing bahasa"]
```

---

## 🏷️ Tag & Link Terkait Kuliah 04

- `#kecerdasan-buatan` `#kuliah-ai` `#informed-search` `#heuristic-search` `#greedy-search` `#astar` `#admissibility` `#consistency` `#relaxed-problems` `#pancake-problem` `#aima` `#cs188`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan AI]], [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents]], [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran Buta]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]], [[#📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)|Kuliah 06: Logical Agents dan Propositional Logic]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]

---
# **📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 05** mengkaji paradigma formal **Masalah Kepuasan Kendala (*Constraint Satisfaction Problems - CSP*)** merujuk pada standar kurikulum kanonikal **UC Berkeley CS188** dan standar buku teks **Stuart Russell & Peter Norvig (*AIMA*)**. Modul ini membedah transisi penting dari masalah pencarian perencanaan (*planning*) menuju **masalah identifikasi (*identification*)** di mana fokus komputasi bergeser dari pencarian lintasan aksi menjadi penemuan penugasan variabel yang memenuhi seluruh kendala deklaratif. Pembahasan menelusuri perumusan formal tiga serangkai $\langle X, D, C \rangle$, pemodelan **graf kendala biner (*binary constraint graphs*)**, studi kasus tolak ukur klasik (**Pewarnaan Peta Australia, N-Queens, Kriptaritmatika, dan Sudoku**), dekonstruksi **algoritma penelusuran mundur (*Backtracking Search*)**, serta akselerasi eksponensial melalui teknik penyaringan (*filtering*) via **Forward Checking** dan propagasi kendala penuh **Arc Consistency (AC-3)**. Modul ini ditutup dengan integrasi heuristik penataan **MRV (Minimum Remaining Values / "Fail-Fast")**, **Degree Heuristic**, dan **LCV (Least Constraining Value / "Fail-Last")**, serta pemanfaatan topologi struktur masalah pohon (*Tree-Structured CSPs*).

---

## 📑 Daftar Isi

- [[#1. Paradigma Identifikasi dan Formalisasi Constraint Satisfaction Problems (CSP)|1. Paradigma Identifikasi dan Formalisasi Constraint Satisfaction Problems (CSP)]]
  - [[#1.1 Transisi Paradigma: Masalah Perencanaan (Planning) vs Masalah Identifikasi (Identification)|1.1 Transisi Paradigma: Masalah Perencanaan (Planning) vs Masalah Identifikasi (Identification)]]
  - [[#1.2 Tiga Serangkai Komponen Formal CSP: X, D, C|1.2 Tiga Serangkai Komponen Formal CSP: X, D, C]]
  - [[#1.3 Studi Kasus Standar Tolak Ukur CSP|1.3 Studi Kasus Standar Tolak Ukur CSP]]
  - [[#Kuis Interaktif Subbab 1: Paradigma Identifikasi dan Formalisasi CSP|Kuis Interaktif Subbab 1]]
- [[#2. Taksonomi Kendala dan Graf Kendala (Constraint Graphs)|2. Taksonomi Kendala dan Graf Kendala (Constraint Graphs)]]
  - [[#2.1 Taksonomi Ragam Variabel dan Ragam Kendala|2.1 Taksonomi Ragam Variabel dan Ragam Kendala]]
  - [[#2.2 Representasi Graf Kendala Biner (Binary Constraint Graphs)|2.2 Representasi Graf Kendala Biner (Binary Constraint Graphs)]]
  - [[#Kuis Interaktif Subbab 2: Taksonomi Kendala dan Graf Kendala (Constraint Graphs)|Kuis Interaktif Subbab 2]]
- [[#3. Penelusuran Mundur (Backtracking Search) untuk CSP|3. Penelusuran Mundur (Backtracking Search) untuk CSP]]
  - [[#3.1 Keterbatasan Pencarian Baku dan Sifat Komutatif Penugasan|3.1 Keterbatasan Pencarian Baku dan Sifat Komutatif Penugasan]]
  - [[#3.2 Dua Pilar Fondasi Backtracking Search|3.2 Dua Pilar Fondasi Backtracking Search]]
  - [[#3.3 Pseudocode Algoritma Kanonikal Backtracking Search|3.3 Pseudocode Algoritma Kanonikal Backtracking Search]]
  - [[#Kuis Interaktif Subbab 3: Penelusuran Mundur (Backtracking Search) untuk CSP|Kuis Interaktif Subbab 3]]
- [[#4. Teknik Penyaringan dan Propagasi Kendala: Forward Checking dan Arc Consistency (AC-3)|4. Teknik Penyaringan dan Propagasi Kendala: Forward Checking dan Arc Consistency (AC-3)]]
  - [[#4.1 Penyaringan Melalui Pemeriksaan Maju (Forward Checking)|4.1 Penyaringan Melalui Pemeriksaan Maju (Forward Checking)]]
  - [[#4.2 Propagasi Kendala dan Konsistensi Busur Tunggal (Arc Consistency)|4.2 Propagasi Kendala dan Konsistensi Busur Tunggal (Arc Consistency)]]
  - [[#4.3 Algoritma AC-3 (Arc Consistency Algorithm #3)|4.3 Algoritma AC-3 (Arc Consistency Algorithm #3)]]
  - [[#Kuis Interaktif Subbab 4: Teknik Penyaringan dan Propagasi Kendala: Forward Checking dan Arc Consistency (AC-3)|Kuis Interaktif Subbab 4]]
- [[#5. Heuristik Penataan (Ordering) dan Struktur Masalah CSP|5. Heuristik Penataan (Ordering) dan Struktur Masalah CSP]]
  - [[#5.1 Heuristik Pemilihan Variabel: Minimum Remaining Values (MRV) dan Degree Heuristic|5.1 Heuristik Pemilihan Variabel: Minimum Remaining Values (MRV) dan Degree Heuristic]]
  - [[#5.2 Heuristik Pemilihan Nilai: Least Constraining Value (LCV)|5.2 Heuristik Pemilihan Nilai: Least Constraining Value (LCV)]]
  - [[#5.3 Pemanfaatan Struktur Masalah: CSP Terstruktur Pohon dan Cutset Conditioning|5.3 Pemanfaatan Struktur Masalah: CSP Terstruktur Pohon dan Cutset Conditioning]]
  - [[#Kuis Interaktif Subbab 5: Heuristik Penataan (Ordering) dan Struktur Masalah CSP|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab: Constraint Satisfaction Problems|Rangkuman Bab: Constraint Satisfaction Problems]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif]]
  - [[#📝 Bedah Soal Ujian 1: Penjadwalan Ujian dengan Algoritma Backtracking Search (CSP)|Bedah Soal Ujian 1: Penjadwalan Ujian dengan Backtracking Search (CSP)]]
  - [[#📝 Bedah Soal Ujian 2 (UTS 2021): Analisis Arc Consistency dan Pembaruan Graf Kendala|Bedah Soal Ujian 2 (UTS 2021): Arc Consistency dan Pembaruan Graf Kendala]]
  - [[#📝 Bedah Soal Ujian 3 (Latihan UTS): Pewarnaan Peta Graf Segitiga (Map Coloring CSP) dengan Backtracking Search|Bedah Soal Ujian 3 (Latihan UTS): Pewarnaan Peta Graf Segitiga (Map Coloring CSP)]]
  - [[#📝 Bedah Soal Ujian 4 (Latihan UTS): Penjadwalan Slot Presentasi (Model, Backtracking, Forward Checking, dan Variasi)|Bedah Soal Ujian 4 (Latihan UTS): Penjadwalan Slot Presentasi (CSP)]]
- [[#Peta Konsep: Constraint Satisfaction Problems|Peta Konsep: Constraint Satisfaction Problems]]
- [[#🏷️ Tag & Link Terkait Kuliah 05|🏷️ Tag & Link Terkait Kuliah 05]]

---

## 1. Paradigma Identifikasi dan Formalisasi Constraint Satisfaction Problems (CSP)

### 1.1 Transisi Paradigma: Masalah Perencanaan (Planning) vs Masalah Identifikasi (Identification)

Pada dua modul sebelumnya (Kuliah 03 dan Kuliah 04), kita membedah algoritma pencarian ruang keadaan standar (*standard state-space search*) seperti DFS, BFS, UCS, dan $A^*$. Dalam kerangka kerja standar tersebut, keadaan lingkungan diperlakukan sebagai **kotak hitam atomik (*atomic black box*)**: algoritma tidak memahami struktur internal keadaan, dan tujuan pencarian adalah menemukan **sekuens aksi optimal (*sequence of actions*)** dari simpul awal ke simpul tujuan.

Namun, terdapat kelas masalah komputasi besar di mana **lintasan aksi menuju tujuan sama sekali tidak relevan**. Yang menjadi fokus utama adalah **menemukan konfigurasi keadaan tujuan itu sendiri**.

![[ai-csp-planning-vs-identification-01.png]]

> [!info] Analisis Teknis Komparatif: Perencanaan (Planning) vs Identifikasi (Identification)
> Gambar di atas membedah dikotomi mendasar dua paradigma pencarian:
> 1. **Masalah Perencanaan (*Planning* - Kanan Atas):**
>    - Tujuan: Menemukan sekuens tindakan menuju tujuan (*path to the goal is the important thing*).
>    - Lintasan memiliki kedalaman dan biaya bervariasi ($g(n)$).
>    - Membutuhkan fungsi heuristik untuk memandu navigasi rute fisik/abstrak.
> 2. **Masalah Identifikasi (*Identification / CSP* - Kanan Bawah):**
>    - Tujuan: Menemukan penugasan nilai yang sah ke sekumpulan variabel (*assignments to variables*).
>    - **Keadaan tujuan itu sendiri yang penting, bukan bagaimana kita mencapainya (*the goal itself is important, not the path*)**.
>    - Seluruh solusi berada pada kedalaman pohon pencarian yang sama (yaitu kedalaman $n$, di mana $n$ adalah jumlah variabel).
>    - Menggunakan bahasa representasi formal deklaratif yang memungkinkan algoritma umum (*general-purpose algorithms*) memecahkan masalah tanpa heuristik buatan tangan khusus domain.

---

### 1.2 Tiga Serangkai Komponen Formal CSP: X, D, C

Secara matematis, sebuah **Masalah Kepuasan Kendala (*Constraint Satisfaction Problem - CSP*)** didefinisikan secara presisi melalui tiga serangkai tuple:

$$
\text{CSP} = \langle X, D, C \rangle
$$

Definisi variabel dan interpretasi formal:
1. **Himpunan Variabel $X$:**
   $$
   X = \{ X_1, X_2, \dots, X_n \}
   $$
   Koleksi $n$ buah variabel yang harus diberi nilai (*assigned*).

2. **Himpunan Domain $D$:**
   $$
   D = \{ D_1, D_2, \dots, D_n \}
   $$
   Himpunan nilai-nilai legal yang dapat diambil oleh masing-masing variabel. Untuk setiap variabel $X_i$, domainnya adalah $D_i = \{v_1, v_2, \dots, v_d\}$.

3. **Himpunan Kendala $C$:**
   $$
   C = \{ C_1, C_2, \dots, C_m \}
   $$
   Himpunan batasan deklaratif yang menetapkan kombinasi nilai legal yang diizinkan untuk subset variabel tertentu. Setiap kendala $C_j$ didefinisikan sebagai pasangan tuple:
   $$
   C_j = \langle \text{scope}, \text{relation} \rangle
   $$
   di mana $\text{scope}$ adalah tupel variabel yang terlibat dalam kendala, dan $\text{relation}$ mendefinisikan relasi nilai yang diperbolehkan (dapat direpresentasikan secara eksplisit sebagai himpunan pasangan nilai sah, atau secara implisit sebagai formula predikat).

#### Taksonomi Status Penugasan (Assignment Status)
- **Penugasan Parsial (*Partial Assignment*):** Penugasan nilai ke sebagian variabel, di mana masih terdapat variabel yang belum bertugas (*unassigned*).
- **Penugasan Lengkap (*Complete Assignment*):** Penugasan di mana seluruh $n$ variabel dalam himpunan $X$ telah diberi nilai.
- **Penugasan Konsisten / Legal (*Consistent / Legal Assignment*):** Penugasan yang tidak melanggar satu pun kendala dalam himpunan $C$.
- **Solusi CSP (*CSP Solution*):** **Sebuah penugasan lengkap yang konsisten** (*a complete and consistent assignment*).

---

### 1.3 Studi Kasus Standar Tolak Ukur CSP

#### 1. Masalah Pewarnaan Peta Australia (Map Coloring)

![[ai-csp-map-coloring-australia-02.png]]

> [!info] Analisis Teknis Kasus: Formulasi Formal Pewarnaan Peta Australia
> - **Variabel $X$ (7 wilayah teritorial):**
>   $$
>   X = \{WA, NT, Q, NSW, V, SA, T\}
>   $$
>   (Western Australia, Northern Territory, Queensland, New South Wales, Victoria, South Australia, Tasmania).
> - **Domain $D$ (3 pilihan warna):**
>   $$
>   D_i = \{\text{Red}, \text{Green}, \text{Blue}\} \quad \forall i
>   $$
> - **Kendala $C$ (Wilayah yang bertetangga tidak boleh memiliki warna yang sama):**
>   - *Representasi Implisit:* $WA \neq NT$, $WA \neq SA$, $NT \neq SA$, $NT \neq Q$, $SA \neq Q$, $SA \neq NSW$, $SA \neq V$, $Q \neq NSW$, $NSW \neq V$.
>   - *Representasi Eksplisit:* $(WA, NT) \in \{(\text{Red}, \text{Green}), (\text{Red}, \text{Blue}), (\text{Green}, \text{Red}), \dots\}$.
> - **Contoh Solusi Lengkap yang Konsisten:**
>   $$
>   \{WA=\text{Red}, NT=\text{Green}, Q=\text{Red}, NSW=\text{Green}, V=\text{Red}, SA=\text{Blue}, T=\text{Green}\}
>   $$

---

#### 2. Masalah Penempatan Ratu Catur (N-Queens Problem)

![[ai-csp-n-queens-formulation-03.png]]

> [!info] Analisis Teknis Komparatif: Dua Formulasi Formal Masalah N-Queens
> Terdapat dua cara memodelkan masalah menempatkan $N$ ratu pada papan catur $N \times N$ tanpa saling menyerang:
> 1. **Formulasi 1 (Matriks Biner Kisi):**
>    - Variabel: $X_{ij}$ untuk setiap baris $i$ dan kolom $j$ ($N^2$ variabel).
>    - Domain: $D_{ij} = \{0, 1\}$ (0 = kosong, 1 = ada ratu).
>    - Kendala: $\sum_{i,j} X_{ij} = N$ dan tidak ada dua ratu pada baris, kolom, atau diagonal yang sama.
> 2. **Formulasi 2 (Variabel Kolom - Jauh Lebih Efisien):**
>    - Variabel: $Q_k$ untuk setiap kolom $k \in \{1, 2, \dots, N\}$ (tepat $N$ variabel).
>    - Domain: $D_k = \{1, 2, \dots, N\}$ yang merepresentasikan posisi baris ratu pada kolom $k$.
>    - Formulasi ini secara otomatis menjamin tidak akan pernah ada dua ratu pada kolom yang sama!
>    - Kendala: Untuk setiap pasangan kolom $i \neq j$:
>      $$
>      Q_i \neq Q_j \quad \land \quad |Q_i - Q_j| \neq |i - j|
>      $$
>      (tidak boleh satu baris dan tidak boleh satu diagonal).

---

#### 3. Masalah Kriptaritmatika (Cryptarithmetic Puzzle)

![[ai-csp-cryptarithmetic-hypergraph-05.png]]

> [!info] Analisis Teknis Kasus: Formulasi Kriptaritmatika $TWO + TWO = FOUR$
> Masalah teka-teki penjumlahan huruf:
> $$
> \begin{array}{r@{\quad}c@{\quad}c@{\quad}c}
> & T & W & O \\
> + & T & W & O \\
> \hline
> F & O & U & R
> \end{array}
> $$
> - **Variabel:** Huruf primer $\{F, T, U, W, R, O\}$ ditambah variabel pembawa (*carry bits*) $\{X_1, X_2, X_3\}$.
> - **Domain:** Huruf primer memiliki domain $\{0, 1, 2, \dots, 9\}$, variabel carry memiliki domain $\{0, 1\}$.
> - **Kendala:**
>   1. Kendala Global: $\text{alldiff}(F, T, U, W, R, O)$.
>   2. Angka Terdepan Bukan Nol: $F \neq 0$ dan $T \neq 0$.
>   3. Kendala Aritmatika Kolom:
>      $$
>      O + O = R + 10 \cdot X_1
>      $$
>      $$
>      W + W + X_1 = U + 10 \cdot X_2
>      $$
>      $$
>      T + T + X_2 = O + 10 \cdot X_3
>      $$
>      $$
>      X_3 = F
>      $$
>   Relasi aritmatika kolom melibatkan 3 atau 4 variabel sekaligus, membentuk **kendala orde tinggi (*higher-order constraint*)** yang direpresentasikan sebagai hipergraf (*hypergraph*).

---

### Kuis Interaktif Subbab 1: Paradigma Identifikasi dan Formalisasi CSP

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-csp-quiz-subbab-01.html]]

---

## 2. Taksonomi Kendala dan Graf Kendala (Constraint Graphs)

### 2.1 Taksonomi Ragam Variabel dan Ragam Kendala

Dalam rekayasa AI, CSP diklasifikasikan berdasarkan domain variabel dan aritas kendalanya:

#### 1. Klasifikasi Berdasarkan Tipe Variabel
- **Variabel Diskrit dengan Domain Berhingga (*Discrete, Finite Domains*):**
  - Setiap variabel memiliki domain berukuran paling banyak $d$.
  - Ruang penugasan lengkap berukuran $\mathcal{O}(d^n)$.
  - Contoh: Pewarnaan peta, Sudoku, Boolean CSP (termasuk 3-SAT yang merupakan masalah NP-Lengkap klasik).
- **Variabel Diskrit dengan Domain Tak Berhingga (*Discrete, Infinite Domains*):**
  - Variabel bernilai bilangan bulat ($\mathbb{Z}$) atau untaian teks (*strings*).
  - Contoh: Penjadwalan pekerjaan pabrik di mana variabel menyatakan waktu mulai dan selesai ($T_{\text{start}}, T_{\text{end}} \in \mathbb{Z}^+$).
  - Kendala linier bilangan bulat (*Integer Linear Programming*) dapat diselesaikan, namun kendala non-linier bersifat tak terputuskan (*undecidable*).
- **Variabel Kontinu (*Continuous Variables*):**
  - Variabel bernilai bilangan riil ($\mathbb{R}$).
  - Contoh: Penjadwalan durasi jendela observasi sudut Teleskop Luar Angkasa Hubble.
  - Jika kendala bersifat linier, masalah dapat diselesaikan dalam waktu polinomial menggunakan metode Pemrograman Linier (*Linear Programming - LP*).

#### 2. Klasifikasi Berdasarkan Aritas Kendala (Arity of Constraints)
- **Kendala Unari (*Unary Constraints*):** Melibatkan tepat **1 variabel tunggal**.
  - Contoh: $SA \neq \text{Green}$.
  - *Catatan Reduksi:* Setiap kendala unari dapat dieliminasi secara sepele pada tahap prapemrosesan dengan langsung menghapus nilai terlarang dari domain variabel yang bersangkutan ($D_{SA} \leftarrow D_{SA} \setminus \{\text{Green}\}$).
- **Kendala Biner (*Binary Constraints*):** Melibatkan tepat **2 variabel**.
  - Contoh: $SA \neq WA$.
  - Menghubungkan pasangan variabel dan dapat digambarkan langsung sebagai busur graf.
- **Kendala Orde Tinggi (*Higher-Order / Global Constraints*):** Melibatkan **3 variabel atau lebih**.
  - Contoh: $\text{alldiff}(A, B, C, D)$ atau kolom penambahan kriptaritmatika.
  - Setiap kendala orde tinggi dapat ditransformasikan secara ekuivalen menjadi kumpulan kendala biner melalui penambahan variabel pembantu (*dual problem formulation*).
- **Kendala Lunak / Preferensi (*Preferences / Soft Constraints*):**
  - Menetapkan biaya penalti atau bobot kepuasan (*utility*) untuk setiap penugasan nilai (misal: penugasan warna merah lebih disukai dibanding warna hijau).
  - Menghasilkan masalah optimasi berkendala (*Constrained Optimization Problems*).

---

### 2.2 Representasi Graf Kendala Biner (Binary Constraint Graphs)

Untuk CSP yang hanya memuat kendala biner, struktur masalah dapat direpresentasikan secara visual dan topologis melalui **Graf Kendala Biner (*Binary Constraint Graph*)**:
- **Simpul (*Nodes*):** Merepresentasikan variabel-variabel CSP ($X_i$).
- **Busur (*Arcs / Edges*):** Merepresentasikan kendala biner yang menghubungkan pasangan variabel.

![[ai-csp-constraint-graph-04.png]]

> [!info] Analisis Teknis Graf: Graf Kendala Biner Peta Australia
> Gambar di atas memperlihatkan topologi graf kendala peta Australia:
> - Simpul $\{WA, NT, SA, Q, NSW, V\}$ membentuk subgraf terhubung padat karena saling berbagi perbatasan fisik.
> - **Dekomposisi Sub-Masalah Independen (Kasus Tasmania):**
>   Perhatikan simpul **$T$ (Tasmania)** yang berada di bagian bawah. Simpul $T$ **sama sekali tidak memiliki busur kendala yang terhubung ke simpul lainnya** (*isolated component*).
>   - Implikasi Teoretis: Masalah pewarnaan daratan Australia dan pewarnaan Tasmania adalah **dua sub-masalah yang sepenuhnya independen**.
>   - Kita dapat mewarnai daratan Australia terlebih dahulu, lalu secara bebas menetapkan warna apa pun untuk Tasmania tanpa risiko menimbulkan konflik kendala. Algoritma CSP cerdas memanfaatkan struktur topologi graf untuk memecah masalah besar menjadi komponen-komponen independen.

---

### Kuis Interaktif Subbab 2: Taksonomi Kendala dan Graf Kendala (Constraint Graphs)

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-csp-quiz-subbab-02.html]]

---

## 3. Penelusuran Mundur (Backtracking Search) untuk CSP

### 3.1 Keterbatasan Pencarian Baku dan Sifat Komutatif Penugasan

Jika kita memperlakukan CSP sebagai masalah pencarian ruang keadaan standar (menggunakan BFS atau DFS baku):
- **Keadaan Awal:** Penugasan kosong $\{\}$.
- **Fungsi Suksesor:** Pilih variabel apa pun yang belum bertugas, lalu tetapkan salah satu nilai dari domainnya.
- **Goal Test:** Apakah seluruh variabel telah bertugas dan seluruh kendala terpenuhi?

#### Mengapa Pencarian Baku Gagal Fatal?
Pada langkah pertama (kedalaman 0), terdapat $n$ pilihan variabel dan masing-masing memiliki $d$ pilihan nilai $\to$ faktor percabangan $n \cdot d$. Pada langkah kedua, terdapat $(n-1) \cdot d$ cabang. Pada kedalaman ke-$\ell$, faktor percabangannya adalah $(n - \ell) \cdot d$.
Total jumlah daun penugasan lengkap pada pohon pencarian baku adalah:

$$
\text{Jumlah Daun Pohon Baku} = n! \cdot d^n
$$

Untuk masalah sederhana dengan $n = 20$ variabel dan domain $d = 10$, nilai $n! \cdot d^n = 20! \cdot 10^{20} \approx 2.4 \times 10^{38}$ daun!
Padahal, **hanya ada $d^n = 10^{20}$ kombinasi penugasan lengkap yang berbeda**. Mengapa terjadi pembengkakan sebesar faktor $n!$?

> [!important] Prinsip Komutatif Penugasan (Commutativity)
> Penugasan variabel dalam CSP bersifat **Komutatif (*Commutative*)**: urutan penugasan tidak mempengaruhi hasil himpunan penugasan akhir.
> $$
> [WA = \text{Red} \text{ lalu } NT = \text{Green}] \equiv [NT = \text{Green} \text{ lalu } WA = \text{Red}]
> $$
> Oleh karena itu, membangkitkan cabang untuk urutan penugasan yang berbeda adalah **pemborosan redundan yang sia-sia**.

---

### 3.2 Dua Pilar Fondasi Backtracking Search

Algoritma **Backtracking Search** memangkas ledakan kombinatorial tersebut melalui dua prinsip fondasi:

1. **Pilar 1: Satu Variabel per Langkah (*One Variable at a Time*):**
   Karena penugasan bersifat komutatif, kita dapat **mengunci urutan variabel**. Pada kedalaman 1, kita hanya mempertimbangkan nilai untuk variabel $X_1$. Pada kedalaman 2, hanya untuk $X_2$, dan seterusnya.
   - Dampak: Faktor percabangan pada setiap simpul tereduksi menjadi tepat $d$, dan total jumlah daun terpangkas drastis dari $n! \cdot d^n$ menjadi tepat **$d^n$**.

2. **Pilar 2: Pemeriksaan Kendala Bertahap (*Check Constraints as You Go / Incremental Goal Test*):**
   Alih-alih menunggu hingga kedalaman $n$ untuk menguji apakah kendala terpenuhi, algoritma memeriksa konsistensi nilai baru terhadap penugasan yang sudah ada **pada setiap langkah penetapan**.
   - Prinsip *"Fail-on-Violation"*: Jika suatu penugasan parsial melanggar kendala, cabang tersebut **langsung dipotong seketika**, dan algoritma melakukan penelusuran mundur (*backtrack*) ke simpul induk.

$$
\text{Backtracking Search} = \text{DFS} + \text{Variable-Ordering} + \text{Fail-on-Violation}
$$

Dengan dua perbaikan sederhana ini, masalah $N$-Queens yang semula macet pada $N=8$ dapat diselesaikan hingga $N \approx 25$.

---

### 3.3 Pseudocode Algoritma Kanonikal Backtracking Search

![[ai-csp-backtracking-tree-06.png]]

> [!info] Analisis Teknis Eksekusi: Pohon Pencarian Backtracking Pewarnaan Peta
> Diagram di atas memperlihatkan eksekusi bertingkat Backtracking:
> 1. Level 1: Tetapkan $WA = \text{Red}$.
> 2. Level 2: Tetapkan variabel berikutnya $NT$. Karena $WA=\text{Red}$, pilihan $NT=\text{Red}$ langsung ditolak (*violation*). Pilihan sah adalah $NT=\text{Green}$ atau $NT=\text{Blue}$.
> 3. Level 3: Tetapkan $SA$. Cabang yang mencoba memberi warna sama dengan tetangga langsung dipangkas tanpa dieksplorasi.

Implementasi kanonikal algoritma rekursif Backtracking Search disajikan pada pseudocode berikut:

![[ai-csp-backtracking-algorithm-07.png]]

> [!info] Analisis Teknis Algoritma: Pseudocode Kanonikal `BACKTRACKING-SEARCH`
> Alur eksekusi algoritma:
> 1. Fungsi pembungkus `BACKTRACKING-SEARCH(csp)` memanggil fungsi rekursif `RECURSIVE-BACKTRACKING({}, csp)` dengan penugasan awal berupa kamus kosong `{}`.
> 2. **Kondisi Basis:** Jika `assignment` sudah lengkap (seluruh variabel terisi), kembalikan `assignment` sebagai solusi sukses.
> 3. **Pemilihan Variabel:** Pilih satu variabel tak bertugas $var$ menggunakan prosedur `SELECT-UNASSIGNED-VARIABLE`.
> 4. **Iterasi Nilai Domain:** Untuk setiap nilai $value$ dalam `ORDER-DOMAIN-VALUES`:
>    - Uji apakah $value$ konsisten dengan `assignment` saat ini berdasarkan kendala $C$.
>    - Jika konsisten, tambahkan $\{var = value\}$ ke `assignment`.
>    - Panggil secara rekursif `RECURSIVE-BACKTRACKING(assignment, csp)`.
>    - Jika pemanggilan rekursif menghasilkan solusi sukses, kembalikan solusi tersebut.
>    - **Langkah Backtrack:** Jika gagal, hapus penugasan $\{var = value\}$ dari `assignment` (*restore state*), lalu coba nilai berikutnya.
> 5. Jika seluruh nilai domain gagal menghasilkan solusi, kembalikan sinyal kegagalan (*failure*).

---

### Kuis Interaktif Subbab 3: Penelusuran Mundur (Backtracking Search) untuk CSP

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-csp-quiz-subbab-03.html]]

---

## 4. Teknik Penyaringan dan Propagasi Kendala: Forward Checking dan Arc Consistency (AC-3)

Meskipun Backtracking Search memangkas banyak cabang yang melanggar kendala, algoritma ini masih dapat menghabiskan waktu komputasi besar menjelajahi cabang yang sebenarnya **sudah ditakdirkan gagal (*inevitable failure*)** sejak langkah awal.

Untuk mendeteksi kegagalan masa depan sedini mungkin, kita menerapkan teknik **Penyaringan (*Filtering*)** dan **Propagasi Kendala (*Constraint Propagation*)**.

---

### 4.1 Penyaringan Melalui Pemeriksaan Maju (Forward Checking)

**Forward Checking** adalah bentuk penyaringan paling sederhana:
- Algoritma melacak himpunan sisa nilai legal (*remaining legal domain*) untuk setiap variabel yang belum bertugas.
- Setiap kali suatu variabel $X$ diberi nilai $v$, algoritma langsung memeriksa seluruh variabel tetangga $Y$ yang belum bertugas dan **mencoret nilai $w \in \text{Domain}[Y]$ yang melanggar kendala biner antara $X$ dan $Y$**.
- **Kondisi Kegagalan Dini (*Early Failure Detection*):** Jika akibat pemangkasan tersebut ada variabel yang domainnya menjadi **kosong ($\emptyset$)**, maka cabang saat ini **pasti gagal**, dan algoritma langsung mundur (*backtrack*) seketika.

![[ai-csp-forward-checking-08.png]]

> [!info] Analisis Teknis: Pelacakan Domain pada Forward Checking
> Gambar di atas mendemonstrasikan visualisasi batang domain:
> 1. Inisialisasi: Seluruh wilayah $\{WA, NT, Q, NSW, V, SA\}$ memiliki domain lengkap $\{\text{Red}, \text{Green}, \text{Blue}\}$.
> 2. Ketika $WA \leftarrow \text{Red}$: Nilai $\text{Red}$ langsung dicoret dari domain tetangga langsungnya, yaitu $NT$ dan $SA$. Sisa domain $NT$ dan $SA$ kini tinggal $\{\text{Green}, \text{Blue}\}$.
> 3. Ketika $Q \leftarrow \text{Green}$: Nilai $\text{Green}$ dicoret dari domain tetangganya ($NT, SA, NSW$).
> 4. Ketika $V \leftarrow \text{Blue}$: Nilai $\text{Blue}$ dicoret dari domain tetangganya ($SA, NSW$).

#### Keterbatasan Kritis Forward Checking

![[ai-csp-constraint-propagation-limit-09.png]]

> [!info] Analisis Teknis Kasus: Kegagalan Tersembunyi yang Luput dari Forward Checking
> Perhatikan status domain pada gambar di atas setelah penugasan $WA=\text{Red}$, $Q=\text{Green}$, dan $V=\text{Blue}$:
> - Sisa domain variabel $NT$ adalah $\{\text{Blue}\}$.
> - Sisa domain variabel $SA$ juga hanya $\{\text{Blue}\}$.
> - **Mengapa Forward Checking Gagal Mendeteksi Konflik Ini?**
>   Forward Checking hanya memeriksa relasi antara variabel yang baru ditugaskan terhadap variabel belum bertugas. Karena domain $NT$ berisi 1 nilai (belum kosong) dan domain $SA$ berisi 1 nilai (belum kosong), Forward Checking menganggap keadaan masih aman dan melanjutkan penugasan!
> - **Padahal Kegagalan Sudah Mutlak:** Wilayah $NT$ dan $SA$ saling bertetangga fisik ($NT \neq SA$). Keduanya tidak mungkin sama-sama diwarnai biru! Kegagalan sudah pasti terjadi, namun Forward Checking membuang waktu komputasi terus melangkah maju.

---

### 4.2 Propagasi Kendala dan Konsistensi Busur Tunggal (Arc Consistency)

Untuk mengatasi kelemahan Forward Checking, kita membutuhkan **Propagasi Kendala (*Constraint Propagation*)**: melakukan penalaran berantai dari kendala ke kendala (*reasoning from constraint to constraint*).

Metode propagasi kendala paling mendasar adalah **Konsistensi Busur (*Arc Consistency*)**.

#### Definisi Konsistensi Busur Tunggal (Directed Arc Consistency)
Sebuah busur berarah $X \to Y$ dikatakan **arc consistent** jika dan hanya jika untuk **SETIAP** nilai $x \in \text{Domain}[X]$, terdapat **MINIMAL SATU** nilai $y \in \text{Domain}[Y]$ yang memenuhi kendala biner antara $X$ dan $Y$.

![[ai-csp-arc-consistency-single-arc-10.png]]

> [!info] Analisis Teknis Aturan: Hapus Nilai dari Ekor Busur (Delete from the Tail!)
> Gambar di atas memperlihatkan metafora robot penegak kendala:
> 1. Busur berarah diuji dari **Ekor (*Tail* $X$)** menuju **Kepala (*Head* $Y$)**: $X \to Y$.
> 2. Kita menguji setiap kandidat nilai $x$ pada ekor $X$. Jika ada nilai $x$ yang tidak memiliki pasangan sah $y$ di kepala $Y$, maka nilai $x$ tersebut **DIHAPUS DARI DOMAIN EKOR $X$ (*Delete from the tail!*)**.
> 3. *Contoh pada Kasus $SA \to NT$:*
>    - Domain $SA = \{\text{Blue}\}$, Domain $NT = \{\text{Blue}\}$.
>    - Nilai $\text{Blue} \in \text{Domain}[SA]$ membutuhkan nilai yang berbeda di $NT$. Namun satu-satunya nilai di $NT$ adalah $\text{Blue}$. Tidak ada pasangan yang sah!
>    - Maka nilai $\text{Blue}$ **dihapus dari domain $SA$**.
>    - Akibatnya, domain $SA$ menjadi kosong ($\emptyset$)!
>    - **Kegagalan terdeteksi seketika** sebelum algoritma membuang waktu melangkah lebih jauh.

---

### 4.3 Algoritma AC-3 (Arc Consistency Algorithm #3)

Untuk menegakkan konsistensi busur pada seluruh graf CSP, Mackworth (1977) merumuskan algoritma **AC-3**:

![[ai-csp-ac3-algorithm-11.png]]

> [!info] Analisis Teknis Algoritma: Prosedur Eksekusi AC-3
> 1. Inisialisasi antrean `queue` yang memuat **seluruh busur berarah** dalam CSP (untuk setiap kendala biner antara $X_i$ dan $X_j$, masukkan $X_i \to X_j$ dan $X_j \to X_i$).
> 2. Selama `queue` tidak kosong:
>    - Ambil busur $(X_i, X_j)$ dari antrean.
>    - Panggil fungsi pembantu `REMOVE-INCONSISTENT-VALUES(Xi, Xj)`: uji apakah ada nilai di $\text{Domain}[X_i]$ yang tidak memiliki pasangan sah di $\text{Domain}[X_j]$. Jika ada, hapus nilai tersebut dari $\text{Domain}[X_i]$.
>    - **Efek Domino / Propagasi Berantai:** Jika domain $X_i$ mengalami penyusutan (ada nilai yang dihapus):
>      - Seluruh tetangga $X_k$ yang bertetangga dengan $X_i$ (kecuali $X_j$) berpotensi kehilangan pasangan sahnya!
>      - Oleh karena itu, masukkan kembali seluruh busur $(X_k, X_i)$ ke dalam antrean `queue`.
> 3. Jika suatu saat domain suatu variabel menjadi kosong, kembalikan sinyal kegagalan. Jika antrean habis, CSP berada dalam keadaan *arc consistent*.

#### Analisis Kompleksitas Waktu Algoritma AC-3
Misalkan CSP memiliki $n$ variabel, masing-masing dengan domain maksimum berukuran $d$, dan terdapat $c$ buah kendala biner (di mana $c \le n^2$):
- Setiap kendala biner memiliki 2 busur berarah, sehingga terdapat paling banyak $2c$ busur.
- Setiap busur $(X_k, X_i)$ hanya dapat dimasukkan kembali ke antrean paling banyak $d$ kali (karena ukuran domain $X_i$ paling banyak $d$ dan hanya berkurang).
- Jadi terdapat paling banyak $\mathcal{O}(c \cdot d)$ pemeriksaan busur.
- Setiap pengujian satu busur memeriksa pasangan nilai berukuran paling banyak $d \times d = d^2$.
- **Total Kompleksitas Waktu Terburuk AC-3:**
  $$
  T(\text{AC-3}) = \mathcal{O}(c \cdot d^3) \le \mathcal{O}(n^2 \cdot d^3)
  $$

#### Batasan Arc Consistency
Arc consistency sangat kuat, namun memiliki keterbatasan:
- AC-3 **tidak menjamin ditemukannya solusi tanpa pencarian**.
- Graf lengkap 3 simpul ($K_3$) yang diwarnai dengan 2 warna $\{\text{Red}, \text{Blue}\}$ dapat berstatus *arc consistent* penuh, padahal secara matematis **sama sekali tidak memiliki solusi sah**!
- Oleh karena itu, AC-3 biasanya diintegrasikan di dalam algoritma Backtracking (dikenal sebagai algoritma **MAC - Maintaining Arc Consistency**): AC-3 dijalankan setiap kali sebuah variabel diberi nilai baru.

---

### Kuis Interaktif Subbab 4: Teknik Penyaringan dan Propagasi Kendala: Forward Checking dan Arc Consistency (AC-3)

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-csp-quiz-subbab-04.html]]

---

## 5. Heuristik Penataan (Ordering) dan Struktur Masalah CSP

Selain teknik penyaringan domain, kecepatan algoritma Backtracking ditentukan secara dramatis oleh **urutan keputusan**: variabel mana yang harus dipilih terlebih dahulu (*Variable Ordering*), dan nilai mana yang harus dicoba terlebih dahulu (*Value Ordering*).

---

### 5.1 Heuristik Pemilihan Variabel: Minimum Remaining Values (MRV) dan Degree Heuristic

![[ai-csp-mrv-ordering-heuristic-12.png]]

> [!info] Analisis Teknis Heuristik: Filosofi Fail-Fast pada MRV
> Diagram di atas mengilustrasikan filosofi pemilihan cabang penelusuran:
> 1. **Minimum Remaining Values (MRV):**
>    - Aturan: **Pilih variabel yang memiliki sisa nilai legal paling sedikit di domainnya (*choose the variable with the fewest legal values left in its domain*)**.
>    - Juga dikenal sebagai heuristik **Variabel Paling Berkendala (*Most Constrained Variable*)**.
>    - **Filosofi "Fail-Fast":** Mengapa memilih variabel dengan pilihan paling sedikit daripada yang terbanyak? Jika suatu cabang pencarian ditakdirkan gagal, kita ingin mendeteksi kegagalan tersebut **secepat mungkin** di level paling atas pohon pencarian, sehingga meminimalkan jumlah simpul yang dieksplorasi secara percuma.
> 2. **Degree Heuristic (Penentu Seri untuk MRV):**
>    - Jika terdapat beberapa variabel yang memiliki sisa domain sama sedikitnya pada MRV:
>    - Aturan: **Pilih variabel yang memiliki jumlah kendala terbanyak terhadap variabel lain yang belum bertugas (*choose the variable with the most constraints on remaining unassigned variables*)**.
>    - Tujuannya adalah memangkas domain variabel-variabel tetangga sebanyak mungkin di langkah berikutnya.

---

### 5.2 Heuristik Pemilihan Nilai: Least Constraining Value (LCV)

Setelah sebuah variabel dipilih untuk diberi nilai, dalam urutan apa nilai-nilai di dalam domainnya harus dicoba?

> [!note] Aturan Least Constraining Value (LCV)
> Diberikan variabel yang telah dipilih, **pilih nilai yang mencoret paling sedikit pilihan nilai pada domain variabel-variabel tetangganya yang belum bertugas (*the value that rules out the fewest values in the remaining variables*)**.

#### Mengapa "Min" untuk Variabel tapi "Least/Max" untuk Nilai?
Perbedaan filosofis ini sering menjadi pertanyaan ujian klasik dalam kecerdasan buatan:
- **Untuk Variabel $\to$ Bersifat Konjungtif ($\land$):**
  Seluruh variabel wajib diberi nilai agar solusi lengkap tercapai. Tidak ada satu pun variabel yang boleh dilewati. Oleh karena itu, kita memilih variabel yang paling kritis/sempit terlebih dahulu agar jika terjadi jalan buntu, kegagalan terdeteksi langsung (*Fail-Fast*).
- **Untuk Nilai $\to$ Bersifat Disjungtif ($\lor$):**
  Kita hanya membutuhkan **SATU nilai yang sah** untuk setiap variabel guna menemukan solusi. Oleh karena itu, kita ingin memaksimalkan peluang berhasil pada tebakan pertama (*Fail-Last*), yaitu dengan memilih nilai yang menyisakan keleluasaan (*flexibility*) sebesar mungkin bagi variabel-variabel lain.

> [!tip] Terobosan Kinerja Gabungan
> Menggabungkan algoritma Backtracking dengan **MRV + LCV** mampu memecahkan masalah $N$-Queens hingga **$N = 1.000$** dalam hitungan detik, padahal tanpa heuristik ini komputer sudah kolaps pada $N \approx 30$.

---

### 5.3 Pemanfaatan Struktur Masalah: CSP Terstruktur Pohon dan Cutset Conditioning

Struktur topologi dari graf kendala dapat dimanfaatkan untuk menurunkan kompleksitas komputasi secara drastis dari eksponensial menjadi linier:

#### 1. CSP Terstruktur Pohon (Tree-Structured CSPs)
Jika graf kendala **tidak memiliki siklus (*acyclic / tree-structured*)**, masalah CSP dapat diselesaikan **dalam waktu linier tanpa memerlukan backtracking sama sekali**:

$$
T(\text{Tree-CSP}) = \mathcal{O}(n \cdot d^2)
$$

Algoritma penyelesaian dalam 3 langkah:
1. **Pengurutan Topologis:** Pilih satu simpul sembarang sebagai akar, lalu urutkan variabel dari akar ke daun: $X_1, X_2, \dots, X_n$ sedemikian rupa sehingga setiap simpul muncul setelah simpul induknya.
2. **Directional Arc Consistency (Bawah ke Atas):** Untuk $i$ dari $n$ mundur ke 2, terapkan konsistensi busur pada $(\text{Parent}(X_i), X_i)$, menghapus nilai dari domain $\text{Parent}(X_i)$ jika tidak cocok.
3. **Penugasan Nilai Bebas Mundur (Atas ke Bawah):** Untuk $i$ dari 1 maju ke $n$, tetapkan nilai apa pun yang tersisa di domain $X_i$ yang konsisten dengan penugasan induknya. Dijamin tidak akan pernah terjadi konflik (*backtrack-free*)!

#### 2. Kondisioning Himpunan Pemotong (Cutset Conditioning)
Untuk graf umum yang memuat siklus:
1. Pilih subset kecil variabel $S$ yang disebut **Cycle Cutset** sedemikian rupa sehingga jika variabel dalam $S$ dihapus, sisa graf kendala berubah menjadi pohon (*tree*).
2. Untuk setiap penugasan yang mungkin pada $S$ (berjumlah paling banyak $d^c$, di mana $c = |S|$):
   - Pangkas domain variabel yang tersisa.
   - Selesaikan sisa graf yang berbentuk pohon menggunakan algoritma linier $\mathcal{O}((n - c) d^2)$.
3. Total waktu komputasi adalah $\mathcal{O}(d^c \cdot (n - c) d^2)$. Jika ukuran cutset $c$ kecil, metode ini jauh lebih cepat daripada penelusuran umum.

---

### Kuis Interaktif Subbab 5: Heuristik Penataan (Ordering) dan Struktur Masalah CSP

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-csp-quiz-subbab-05.html]]

---

## Rangkuman Bab: Constraint Satisfaction Problems

### Tujuan & Ruang Lingkup
Modul **Kuliah 05: Masalah Kepuasan Kendala (CSP)** memformalkan masalah kecerdasan buatan sebagai masalah identifikasi di mana keadaan didefinisikan secara deklaratif oleh variabel, domain, dan kendala. Pembahasan mencakup perumusan formal $\langle X, D, C \rangle$, topologi graf kendala, dekonstruksi Backtracking Search, teknik penyaringan (Forward Checking & AC-3), heuristik penataan (MRV & LCV), hingga pemanfaatan struktur pohon.

### Ringkasan Komprehensif per Subbab
1. **Paradigma Identifikasi & Formalisasi:** CSP membedakan diri dari pencarian perencanaan karena lintasan aksi tidak penting; fokus utama adalah penugasan variabel yang konsisten. Didefinisikan oleh tuple $\langle X, D, C \rangle$. Studi kasus standar meliputi pewarnaan peta Australia, N-Queens, kriptaritmatika, dan Sudoku.
2. **Taksonomi Kendala & Graf Kendala:** Variabel dapat berupa diskrit (berhingga/tak berhingga) atau kontinu. Kendala diklasifikasikan menjadi unari, biner, orde tinggi/global ($\text{alldiff}$), dan preferensi (soft constraints). Graf kendala biner memodelkan relasi dan mengekspos sub-masalah independen (Tasmania).
3. **Penelusuran Mundur (Backtracking Search):** Memanfaatkan sifat komutatif penugasan untuk mengunci urutan satu variabel per langkah, memangkas ruang daun dari $n! \cdot d^n$ menjadi $d^n$. Pemeriksaan kendala bertahap (*incremental goal test*) memotong cabang gagal secara dini (*fail-on-violation*).
4. **Penyaringan & Propagasi Kendala:** Forward Checking memangkas domain tetangga langsung saat penugasan baru dibuat. Arc Consistency (AC-3) menegakkan konsistensi busur berarah penuh dengan aturan *"delete from the tail"* dalam waktu $\mathcal{O}(c \cdot d^3)$, mendeteksi kegagalan masa depan yang luput dari Forward Checking.
5. **Heuristik Penataan & Struktur Masalah:** MRV menerapkan filosofi *"Fail-Fast"* pada pemilihan variabel; LCV menerapkan filosofi *"Fail-Last"* pada pemilihan nilai guna memaksimalkan fleksibilitas tetangga. Graf kendala berbentuk pohon dapat diselesaikan dalam waktu linier $\mathcal{O}(n \cdot d^2)$ tanpa backtracking melalui pengurutan topologis dan directional arc consistency.

### Matriks Komparasi Metode Penyelesaian CSP

| Metode Algoritma | Faktor Percabangan | Mekanisme Pemangkasan (*Pruning*) | Kompleksitas Waktu Terburuk | Skalabilitas Kasus N-Queens |
| :--- | :--- | :--- | :--- | :--- |
| **Pencarian Baku (Standard Search)** | $(n - \ell) d$ | Goal test di daun pohon | $\mathcal{O}(n! \cdot d^n)$ | Kolaps pada $N \approx 8$ |
| **Backtracking Murni (Simple BT)** | $d$ | Pengujian inkremental (*fail-on-violation*) | $\mathcal{O}(d^n)$ | Feasible hingga $N \approx 25$ |
| **BT + Forward Checking (BT-FC)** | $\le d$ | Pemangkasan domain tetangga langsung | $\mathcal{O}(d^n)$ | Feasible hingga $N \approx 50$ |
| **BT + Arc Consistency (MAC / AC-3)** | $\le d$ | Propagasi kendala berantai penuh | $\mathcal{O}(d^n)$ (Prapemrosesan $\mathcal{O}(c d^3)$) | Feasible hingga $N \approx 100$ |
| **BT + AC-3 + MRV + LCV** | $\le d$ (Sangat ramping) | Deteksi dini + prioritas nilai optimal | $\mathcal{O}(d^n)$ (Empiris mendekati polinomial) | Feasible hingga $N = 1.000+$ |
| **Tree-Structured CSP** | $d$ | Directional Arc Consistency (Tanpa backtrack) | $\mathcal{O}(n \cdot d^2)$ (Linier) | Berlaku untuk graf pohon |

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik bab ini. Tuliskan analisis Anda di lembar interaktif berikut lalu bandingkan dengan rubrik penilaian resmi:

![[ai-csp-quiz-essay-akhir-bab.html]]

---

### 📝 Bedah Soal Ujian 1: Penjadwalan Ujian dengan Algoritma Backtracking Search (CSP)

![[ai-csp-exam-scheduling-steven-backtracking.png]]
*Gambar 5.10: Soal Latihan Esai CSP - Penjadwalan Ujian A, B, C pada Slot 1 dan 2 (Latihan AI-Quest).*

#### 1. Deskripsi Persoalan Formal dan Parameter Masalah
Diberikan masalah penjadwalan ujian untuk 3 mata kuliah/peserta ($A, B, C$) pada 2 kemungkinan slot waktu ($1$ atau $2$) dengan aturan-aturan deklaratif:
1. $A$ berbeda slot dari $B$
2. $B$ berbeda dari $C$
3. $C$ wajib dijadwalkan pada slot 2

---

#### 2. Formulasi Tiga Serangkai CSP: Variables, Domains, dan Constraints
Secara formal matematis, formulasi CSP didefinisikan sebagai tuple $\langle X, D, C \rangle$:
* **Himpunan Variabel ($X$):**
  $$X = \{A, B, C\}$$
  di mana masing-masing variabel merepresentasikan slot waktu pelaksanaan ujian untuk mata kuliah/peserta $A$, $B$, dan $C$.
* **Himpunan Domain ($D$):**
  Setiap variabel memiliki domain diskret berhingga bernilai slot 1 atau 2:
  $$D_A = \{1, 2\}, \quad D_B = \{1, 2\}, \quad D_C = \{1, 2\}$$
  Atau ditulis seragam: $D = \{1, 2\} \quad \forall V \in \{A, B, C\}$.
* **Himpunan Kendala ($C$):**
  * **Kendala Biner 1 ($C_{AB}$):** $A \neq B$
    $$\text{Relasi eksplisit: } \langle (A, B), \{(1, 2), (2, 1)\} \rangle$$
  * **Kendala Biner 2 ($C_{BC}$):** $B \neq C$
    $$\text{Relasi eksplisit: } \langle (B, C), \{(1, 2), (2, 1)\} \rangle$$
  * **Kendala Uner ($C_C$):** $C = 2$
    $$\text{Relasi eksplisit: } \langle (C), \{(2)\} \rangle$$

---

#### 3. Aturan Pelacakan (*Tracing Backtracking Parameters*)
* **Urutan Pemilihan Variabel:** $A \to B \to C$
* **Urutan Penugasan Nilai:** $1 \to 2$
* **Mekanisme Pengecekan:** Pemeriksaan konsistensi kendala dilakukan **segera setelah variabel terkait diberi nilai** (*immediate constraint check on partial assignment*).
* **Teknik Inferensi:** **Tanpa Forward Checking** (murni Backtracking standar; domain variabel masa depan tidak disaring sebelum waktunya).

---

#### 4. Penelusuran Lengkap Langkah demi Langkah (*Step-by-Step Backtracking Trace*)
Berikut adalah rekonstruksi komprehensif pohon eksekusi backtracking dari akar hingga solusi pertama ditemukan:

| Langkah | Variabel Dipilih | Nilai Dicoba | Penugasan Parsial | Pemeriksaan Kendala Terkait | Evaluasi & Status | Aksi Algoritma |
| :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| **1** | **$A$** | $1$ | $\{A = 1\}$ | Tidak ada kendala uner pada $A$ | ✅ Konsisten | Lanjut ke variabel berikutnya ($B$) |
| **2** | **$B$** | $1$ | $\{A = 1, B = 1\}$ | $A \neq B \implies 1 \neq 1$ | ❌ **GAGAL** | Nilai $1$ melanggar kendala! Coba nilai berikutnya untuk $B$ |
| **3** | **$B$** | $2$ | $\{A = 1, B = 2\}$ | $A \neq B \implies 1 \neq 2$ | ✅ Konsisten | Lanjut ke variabel berikutnya ($C$) |
| **4** | **$C$** | $1$ | $\{A = 1, B = 2, C = 1\}$ | $C = 2 \implies 1 = 2$ | ❌ **GAGAL** | Nilai $1$ melanggar kendala uner $C = 2$! Coba nilai berikutnya untuk $C$ |
| **5** | **$C$** | $2$ | $\{A = 1, B = 2, C = 2\}$ | - $C = 2 \implies 2 = 2$ (Lolos)<br>- $B \neq C \implies 2 \neq 2$ | ❌ **GAGAL** | Nilai $2$ melanggar kendala biner $B \neq C$! Domain $C$ habis $\{1, 2\}$ $\implies$ **BACKTRACK ke $B$** |
| — | — | — | — | — | — | Pada $B$, seluruh nilai $\{1, 2\}$ telah gagal $\implies$ **BACKTRACK ke $A$** |
| **6** | **$A$** | $2$ | $\{A = 2\}$ | Tidak ada kendala uner pada $A$ | ✅ Konsisten | Lanjut ke variabel berikutnya ($B$) |
| **7** | **$B$** | $1$ | $\{A = 2, B = 1\}$ | $A \neq B \implies 2 \neq 1$ | ✅ Konsisten | Lanjut ke variabel berikutnya ($C$) |
| **8** | **$C$** | $1$ | $\{A = 2, B = 1, C = 1\}$ | - $C = 2 \implies 1 = 2$<br>- $B \neq C \implies 1 \neq 1$ | ❌ **GAGAL** | Melanggar $C = 2$ dan $B \neq C$! Coba nilai berikutnya untuk $C$ |
| **9** | **$C$** | $2$ | $\{A = 2, B = 1, C = 2\}$ | - $C = 2 \implies 2 = 2$ (Lolos)<br>- $B \neq C \implies 1 \neq 2$ (Lolos)<br>- $A \neq B \implies 2 \neq 1$ (Lolos) | 🎉 **LENGKAP & KONSISTEN** | **SOLUSI PERTAMA DITEMUKAN! Algoritma Berhenti.** |

---

#### 5. Rekapitulasi Percobaan Gagal dan Solusi Pertama
* **Daftar Percobaan Gagal (*Failed Attempts / Pruned Branches*):**
  1. Percobaan $\{A = 1, B = 1\}$ $\implies$ Gagal karena konflik $A = B$.
  2. Percobaan $\{A = 1, B = 2, C = 1\}$ $\implies$ Gagal karena konflik $C \neq 2$.
  3. Percobaan $\{A = 1, B = 2, C = 2\}$ $\implies$ Gagal karena konflik $B = C$.
  4. Percobaan $\{A = 2, B = 1, C = 1\}$ $\implies$ Gagal karena konflik $C \neq 2$ dan $B = C$.
* **Solusi Pertama yang Ditemukan (*First Solution Found*):**
  $$\mathbf{\{A = 2, \ B = 1, \ C = 2\}}$$
  *Interpretasi Jadwal Pelaksanaan Ujian:*
  - **Ujian $A$:** Slot 2
  - **Ujian $B$:** Slot 1
  - **Ujian $C$:** Slot 2
  *(Verifikasi Kendala: $A(2) \neq B(1)$ valid; $B(1) \neq C(2)$ valid; $C=2$ valid).*

---

#### 6. Pohon Pencarian Backtracking (*Backtracking Search Tree*)
Visualisasi pohon penelusuran di bawah ini menggambarkan cabang-cabang yang dipangkas (*pruned*) dan lintasan penemuan solusi:

```mermaid
flowchart TD
    Root["<b>Akar: Penugasan Kosong { }</b>"]
    
    Root --> A1["<b>A = 1</b>"]
    Root --> A2["<b>A = 2</b>"]
    
    A1 --> B1_1["<b>B = 1</b><br/>❌ Melanggar A ≠ B<br/><i>(Pruned)</i>"]
    A1 --> B1_2["<b>B = 2</b><br/>✅ Konsisten"]
    
    B1_2 --> C1_1["<b>C = 1</b><br/>❌ Melanggar C = 2<br/><i>(Pruned)</i>"]
    B1_2 --> C1_2["<b>C = 2</b><br/>❌ Melanggar B ≠ C<br/><i>(Pruned, Backtrack ke A)</i>"]
    
    A2 --> B2_1["<b>B = 1</b><br/>✅ Konsisten"]
    A2 --> B2_2["<b>B = 2</b><br/><i>(Belum dieksplorasi)</i>"]
    
    B2_1 --> C2_1["<b>C = 1</b><br/>❌ Melanggar C = 2<br/><i>(Pruned)</i>"]
    B2_1 --> C2_2["<b>C = 2</b><br/>🎉 <b>SOLUSI PERTAMA</b><br/><b>{A=2, B=1, C=2}</b>"]

    classDef fail fill:#ffe6e6,stroke:#cc0000,stroke-width:2px;
    classDef success fill:#e6ffe6,stroke:#009900,stroke-width:2px;
    classDef branch fill:#f0f4f8,stroke:#0066cc,stroke-width:1px;
    classDef unvisited fill:#f9f9f9,stroke:#cccccc,stroke-dasharray: 5 5;
    
    class B1_1,C1_1,C1_2,C2_1 fail;
    class C2_2 success;
    class Root,A1,A2,B1_2,B2_1 branch;
    class B2_2 unvisited;
```

---

#### 7. Analisis Perbandingan: Mengapa Forward Checking Menghemat Langkah?
Meskipun soal menetapkan **tanpa forward checking**, penting untuk menganalisis secara teoretis bagaimana teknik inferensi (*filtering*) menyederhanakan pohon di atas:
* **Jika Menggunakan Forward Checking:**
  - **Inisialisasi:** $D_A = \{1, 2\}, D_B = \{1, 2\}, D_C = \{1, 2\}$.
  - Kendala uner $C=2$ segera mereduksi domain $D_C = \{2\}$.
  - Ketika memilih $A = 1$:
    - Forward checking menghapus nilai $1$ dari domain $B \implies D_B = \{2\}$.
    - Penugasan $B = 2$ menghapus nilai $2$ dari domain $C \implies D_C = \{\} \implies$ **Domain Wipe-Out!**
    - Kegagalan langsung terdeteksi saat itu juga pada tingkat $B$ tanpa pernah membuka cabang simpul $C=1$ dan $C=2$!
  - Hal ini membuktikan keunggulan *forward checking* dalam mendeteksi kegagalan lebih dini (*fail-fast*) dibanding *backtracking* murni.



---

### 📝 Bedah Soal Ujian 2 (UTS 2021): Analisis Arc Consistency dan Pembaruan Graf Kendala

![[ai-csp-arc-consistency-uts2021-ab.png]]
*Gambar 5.11: Soal Ujian Analisis Arc Consistency pada Graf Kendala Biner $a > b$ (UTS 2021).*

#### 1. Deskripsi Persoalan Formal dan Parameter Masalah
Diberikan sebuah masalah CSP sederhana yang memodelkan hubungan biner antara dua variabel $a$ dan $b$:
* **Himpunan Variabel:** $X = \{a, b\}$
* **Domain Awal Variabel:**
  $$D_a = \{11, 12, 13, 14, 15\}$$
  $$D_b = \{12, 13, 14, 15, 16\}$$
* **Kendala Biner:**
  $$a > b$$
  *(Nilai variabel $a$ harus lebih besar secara tegas dibanding nilai variabel $b$)*

**Pertanyaan Soal:**
1. Jelaskan definisi *arc consistency* dalam konteks CSP.
2. Apakah $\text{arc}(b, a)$ dan $\text{arc}(a, b)$ pada graf di atas bersifat *arc consistent*? Jelaskan!
3. Buatlah graf tersebut menjadi *arc consistent* serta gambarkan graf yang telah diperbarui.

---

#### 2. Definisi Formal Arc Consistency dalam Konteks CSP
Secara formal (merujuk pada buku teks Stuart Russell & Peter Norvig *AIMA* serta kurikulum UC Berkeley CS188):
* Sebuah busur berarah (*directed arc*) $X \to Y$ dikatakan **Arc Consistent** jika dan hanya jika:
  $$\forall x \in D_X, \quad \exists y \in D_Y \quad \text{sedemikian hingga} \quad (x, y) \text{ memenuhi kendala biner antara } X \text{ dan } Y$$
* **Makna Intuitif:** Untuk **setiap nilai** $x$ yang berada di domain variabel ekor (*tail* $X$), **wajib ada setidaknya satu nilai** $y$ di domain variabel kepala (*head* $Y$) yang berpasangan secara sah memenuhi aturan kendala.
* **Prinsip Pemangkasan (*Pruning Rule*):** Jika terdapat nilai $x \in D_X$ yang **tidak memiliki pasangan sah satu pun** di $D_Y$, maka nilai $x$ tersebut **dihapus dari domain $X$** (*Delete from the tail!*).
* **Sifat Asimetris Berarah (*Directional Property*):** Konsistensi busur bersifat **satu arah**. Konsistensi dari $X \to Y$ sama sekali **tidak menjamin** konsistensi dari $Y \to X$. Sebuah graf kendala dikatakan konsisten secara penuh (*fully arc consistent*) jika dan hanya jika seluruh busur di **kedua arah** bernilai *arc consistent*.

---

#### 3. Pengujian Konsistensi Busur Awal: arc(a, b) dan arc(b, a)

##### A. Pengujian Busur 1: $\text{arc}(a, b)$ (Arah $a \to b$, dengan kendala $a > b$)
Kita menguji apakah setiap nilai $x \in D_a = \{11, 12, 13, 14, 15\}$ memiliki pasangan $y \in D_b = \{12, 13, 14, 15, 16\}$ sehingga $x > y$:

| Nilai $x \in D_a$ | Kebutuhan Pasangan $y \in D_b$ ($x > y$) | Nilai $y \in D_b$ yang Memenuhi | Status Konsistensi Nilai |
| :---: | :--- | :--- | :---: |
| **$11$** | Butuh $y \in D_b$ sedemikian hingga $11 > y$ | **Tidak Ada** (Nilai terkecil di $D_b$ adalah $12$, dan $11 < 12$) | ❌ **TIDAK KONSISTEN** |
| **$12$** | Butuh $y \in D_b$ sedemikian hingga $12 > y$ | **Tidak Ada** (Nilai terkecil di $D_b$ adalah $12$, dan $12 > 12$ Salah) | ❌ **TIDAK KONSISTEN** |
| **$13$** | Butuh $y \in D_b$ sedemikian hingga $13 > y$ | Ada, yaitu $y = 12$ ($13 > 12$) | ✅ Konsisten |
| **$14$** | Butuh $y \in D_b$ sedemikian hingga $14 > y$ | Ada, yaitu $y \in \{12, 13\}$ ($14 > 12, 14 > 13$) | ✅ Konsisten |
| **$15$** | Butuh $y \in D_b$ sedemikian hingga $15 > y$ | Ada, yaitu $y \in \{12, 13, 14\}$ | ✅ Konsisten |

* **Kesimpulan $\text{arc}(a, b)$:**
  **TIDAK ARC CONSISTENT!**  
  Karena nilai $11$ dan $12$ pada domain variabel $a$ tidak memiliki pasangan nilai sah di $D_b$ yang memenuhi $a > b$.

---

##### B. Pengujian Busur 2: $\text{arc}(b, a)$ (Arah $b \to a$, dengan kendala $b < a$)
Kita menguji apakah setiap nilai $y \in D_b = \{12, 13, 14, 15, 16\}$ memiliki pasangan $x \in D_a = \{11, 12, 13, 14, 15\}$ sehingga $y < x$ (atau $x > y$):

| Nilai $y \in D_b$ | Kebutuhan Pasangan $x \in D_a$ ($x > y$) | Nilai $x \in D_a$ yang Memenuhi | Status Konsistensi Nilai |
| :---: | :--- | :--- | :---: |
| **$12$** | Butuh $x \in D_a$ sedemikian hingga $x > 12$ | Ada, yaitu $x \in \{13, 14, 15\}$ | ✅ Konsisten |
| **$13$** | Butuh $x \in D_a$ sedemikian hingga $x > 13$ | Ada, yaitu $x \in \{14, 15\}$ | ✅ Konsisten |
| **$14$** | Butuh $x \in D_a$ sedemikian hingga $x > 14$ | Ada, yaitu $x = 15$ ($15 > 14$) | ✅ Konsisten |
| **$15$** | Butuh $x \in D_a$ sedemikian hingga $x > 15$ | **Tidak Ada** (Nilai terbesar di $D_a$ adalah $15$, dan $15 > 15$ Salah) | ❌ **TIDAK KONSISTEN** |
| **$16$** | Butuh $x \in D_a$ sedemikian hingga $x > 16$ | **Tidak Ada** (Seluruh nilai di $D_a \le 15 < 16$) | ❌ **TIDAK KONSISTEN** |

* **Kesimpulan $\text{arc}(b, a)$:**
  **TIDAK ARC CONSISTENT!**  
  Karena nilai $15$ dan $16$ pada domain variabel $b$ tidak memiliki pasangan nilai sah di $D_a$ yang memenuhi $a > b$.

---

#### 4. Prosedur Penegakan Arc Consistency (Algoritma AC-3 / Pemangkasan Domain)

Untuk membuat graf ini menjadi *arc consistent* secara menyeluruh di kedua arah, kita jalankan proses pemangkasan domain (*domain filtering*):

* **Langkah 1: Menegakkan Konsistensi pada $\text{arc}(a, b)$**
  * Hapus seluruh nilai $x \in D_a$ yang tidak memiliki pasangan di $D_b$.
  * Nilai $11$ dan $12$ dihapus dari $D_a$.
  * **Domain $a$ yang diperbarui:**
    $$D_a' = \{13, 14, 15\}$$

* **Langkah 2: Menegakkan Konsistensi pada $\text{arc}(b, a)$**
  * Hapus seluruh nilai $y \in D_b$ yang tidak memiliki pasangan terhadap domain baru $D_a' = \{13, 14, 15\}$.
  * Nilai $15$ dan $16$ dihapus dari $D_b$.
  * **Domain $b$ yang diperbarui:**
    $$D_b' = \{12, 13, 14\}$$

* **Langkah 3: Verifikasi Ulang (Re-check Loop)**
  * Evaluasi kembali $\text{arc}(a, b)$ dengan domain baru $D_a'$ dan $D_b'$:
    * Untuk $x = 13 \in D_a'$: masih ada $y = 12 \in D_b'$ ($13 > 12$ Valid).
    * Untuk $x = 14 \in D_a'$: masih ada $y \in \{12, 13\} \in D_b'$ (Valid).
    * Untuk $x = 15 \in D_a'$: masih ada $y \in \{12, 13, 14\} \in D_b'$ (Valid).
  * Tidak ada lagi nilai yang perlu dihapus. Antrean busur kosong $\implies$ **Algoritma AC-3 Konvergen!**

---

#### 5. Hasil Akhir Domain dan Representasi Graf yang Telah Diperbarui

* **Domain Akhir yang Telah Arc Consistent:**
  $$\mathbf{a = \{13, 14, 15\}}$$
  $$\mathbf{b = \{12, 13, 14\}}$$

* **Visualisasi Graf Kendala yang Telah Diperbarui:**

```mermaid
flowchart LR
    A["<b>a = {13, 14, 15}</b>"]
    B["<b>b = {12, 13, 14}</b>"]
    A -- "a > b" --> B

    classDef nodeStyle fill:#e6f3ff,stroke:#0066cc,stroke-width:2px;
    class A,B nodeStyle;
```

*Format Tekstual Alternatif (Sesuai Kotak Soal):*
```text
+-----------------------+              a > b              +-----------------------+
|   a = {13, 14, 15}    | ------------------------------> |   b = {12, 13, 14}    |
+-----------------------+                                 +-----------------------+
```

---

#### 6. Analisis Dampak Komputasi (Reduksi Ruang Pencarian)
* **Sebelum Arc Consistency:**
  * Ruang penugasan total adalah $|D_a| \times |D_b| = 5 \times 5 = \mathbf{25}$ pasangan kombinasi.
* **Setelah Arc Consistency:**
  * Ruang penugasan terpangkas menjadi $|D_a'| \times |D_b'| = 3 \times 3 = \mathbf{9}$ pasangan kombinasi.
  * Dari 9 pasangan ini, sebanyak 6 pasangan valid ($13>12$, $14>12$, $14>13$, $15>12$, $15>13$, $15>14$) dan tidak ada satu pun cabang yang benar-benar mustahil dieksekusi sejak awal.
* Pemangkasan awal ini secara masif mengeliminasi cabang-cabang penugasan mustahil sebelum algoritma *Backtracking* melakukan pencarian rekursif.


---

### 📝 Bedah Soal Ujian 3 (Latihan UTS): Pewarnaan Peta Graf Segitiga (Map Coloring CSP) dengan Backtracking Search

![[ai-csp-map-coloring-triangle-backtracking.png]]
*Gambar 5.12: Soal Latihan Esai UTS CSP - Pewarnaan Peta 3 Wilayah Saling Bertetangga (Segitiga) dengan Algoritma Backtracking Search.*

#### 1. Deskripsi Persoalan Formal dan Parameter Masalah
Diberikan masalah pewarnaan peta (*map coloring problem*) dengan topologi segitiga yang saling bertetangga:
* **Deskripsi Wilayah:** Terdapat 3 wilayah geografis $A, B, C$ di mana masing-masing wilayah saling bertetangga satu sama lain membentuk topologi segitiga (graf lengkap 3 simpul, $K_3$).
* **Pilihan Warna Tersedia:** Merah (*red*), Hijau (*green*), Biru (*blue*).
* **Aturan Operasional Pencarian:**
  * Urutan penugasan variabel (*variable ordering*): $A \to B \to C$
  * Urutan pemilihan nilai warna (*value ordering*): $\text{merah} \to \text{hijau} \to \text{biru}$

**Pertanyaan Soal:**
1. Formulasikan permasalahan tersebut ke dalam komponen formal CSP!
2. Gunakan algoritma *Backtracking Search* (dengan urutan variabel $A \to B \to C$ dan urutan nilai warna $\text{merah} \to \text{hijau} \to \text{biru}$). Tuliskan solusi pertama yang ditemukan beserta seluruh nilai yang ditolak selama proses pencarian!
3. Apa yang terjadi jika warna yang tersedia hanya ada **merah** dan **hijau**? Jelaskan secara analitis dan teoritis!

---

#### 2. Formulasi Formal Masalah CSP: Tiga Serangkai $\langle X, D, C \rangle$

Sebuah permasalahan CSP diformulasikan secara matematis melalui tiga serangkai komponen:

* **1. Himpunan Variabel ($X$):**
  $$X = \{A, B, C\}$$
  *(Masing-masing variabel merepresentasikan satu wilayah yang harus diwarnai)*

* **2. Himpunan Domain Nilai ($D$):**
  $$D_A = \{\text{merah}, \text{hijau}, \text{biru}\}$$
  $$D_B = \{\text{merah}, \text{hijau}, \text{biru}\}$$
  $$D_C = \{\text{merah}, \text{hijau}, \text{biru}\}$$
  *(Atau dapat dituliskan secara ringkas: $D_i = \{\text{merah}, \text{hijau}, \text{biru}\}$ untuk setiap $i \in X$)*

* **3. Himpunan Kendala ($C$):**
  Karena ketiga wilayah saling bertetangga satu sama lain membentuk segitiga lengkap, maka setiap dua wilayah yang terhubung oleh batas wilayah tidak boleh memiliki warna yang sama (*binary inequality constraints*):
  $$C = \{A \neq B, \quad B \neq C, \quad A \neq C\}$$
  * *Bentuk Ekstensional (Pasangan Nilai Legal):*
    Untuk setiap pasang variabel bertetangga $(X_i, X_j) \in \{(A, B), (B, C), (A, C)\}$, kombinasi nilai yang diizinkan adalah:
    $$(X_i, X_j) \in \{(\text{merah}, \text{hijau}), (\text{merah}, \text{biru}), (\text{hijau}, \text{merah}), (\text{hijau}, \text{biru}), (\text{biru}, \text{merah}), (\text{biru}, \text{hijau})\}$$
  * *Bentuk Kendala Global (*Global Constraint*):*
    $$\text{alldiff}(A, B, C)$$

---

#### 3. Pelacakan Algoritma Backtracking Menuju Solusi Pertama

Pencarian dilakukan secara *Depth-First Search* dengan pengujian konsistensi kendala pada setiap simpul pohon:

##### Langkah demi Langkah Pelacakan:

1. **Inisialisasi (Root):**
   * Penugasan parsial kosong: $\{\}$

2. **Tingkat 1: Penugasan Variabel $A$**
   * Pilihan warna pertama: **$A = \text{merah}$**
   * *Uji Kendala:* Belum ada variabel tetangga yang memiliki nilai $\implies$ **KONSISTEN / VALID ✅**
   * Status penugasan parsial saat ini: $\{A = \text{merah}\}$

3. **Tingkat 2: Penugasan Variabel $B$**
   * Pilihan warna pertama: **$B = \text{merah}$**
     * *Uji Kendala:* Periksa $A \neq B \implies \text{merah} \neq \text{merah}$ (Bernilai **Salah** / Melanggar kendala!).
     * ❌ **DITOLAK:** Nilai $\text{merah}$ pada variabel $B$ ditolak karena konflik pewarnaan dengan wilayah $A$.
   * Pilihan warna kedua: **$B = \text{hijau}$**
     * *Uji Kendala:* Periksa $A \neq B \implies \text{merah} \neq \text{hijau}$ (Bernilai **Benar**).
     * ✅ **DITERIMA:** Penugasan valid.
   * Status penugasan parsial saat ini: $\{A = \text{merah}, B = \text{hijau}\}$

4. **Tingkat 3: Penugasan Variabel $C$**
   * Pilihan warna pertama: **$C = \text{merah}$**
     * *Uji Kendala:* Periksa $A \neq C \implies \text{merah} \neq \text{merah}$ (Melanggar kendala!).
     * ❌ **DITOLAK:** Nilai $\text{merah}$ pada variabel $C$ ditolak karena konflik pewarnaan dengan wilayah $A$.
   * Pilihan warna kedua: **$C = \text{hijau}$**
     * *Uji Kendala:* Periksa $B \neq C \implies \text{hijau} \neq \text{hijau}$ (Melanggar kendala!).
     * ❌ **DITOLAK:** Nilai $\text{hijau}$ pada variabel $C$ ditolak karena konflik pewarnaan dengan wilayah $B$.
   * Pilihan warna ketiga: **$C = \text{biru}$**
     * *Uji Kendala:*
       * Periksa $A \neq C \implies \text{merah} \neq \text{biru}$ (**Benar**).
       * Periksa $B \neq C \implies \text{hijau} \neq \text{biru}$ (**Benar**).
     * ✅ **DITERIMA:** Seluruh kendala terpenuhi.
   * Status penugasan lengkap: $\{A = \text{merah}, B = \text{hijau}, C = \text{biru}\}$

---

#### 4. Solusi Pertama dan Rekapitulasi Nilai yang Ditolak

* **Solusi Pertama yang Ditemukan:**
  $$\mathbf{\{A = \text{merah}, \quad B = \text{hijau}, \quad C = \text{biru}\}}$$

* **Daftar Nilai yang Ditolak (*Rejected Assignments*):**
  1. Pada penugasan variabel $B$: Nilai **$B = \text{merah}$ ditolak** karena berkonflik langsung dengan penugasan $A = \text{merah}$ (melanggar kendala $A \neq B$).
  2. Pada penugasan variabel $C$: Nilai **$C = \text{merah}$ ditolak** karena berkonflik langsung dengan penugasan $A = \text{merah}$ (melanggar kendala $A \neq C$).
  3. Pada penugasan variabel $C$: Nilai **$C = \text{hijau}$ ditolak** karena berkonflik langsung dengan penugasan $B = \text{hijau}$ (melanggar kendala $B \neq C$).

---

#### 5. Visualisasi Pohon Penelusuran Backtracking (*Search Tree*)

```mermaid
flowchart TD
    Root["<b>Root: {}</b>"]
    
    Root --> A1["<b>A = merah ✅</b>"]
    Root -.-> A2["A = hijau"]
    Root -.-> A3["A = biru"]
    
    A1 --> B1["<b>B = merah ❌</b><br/><i>Konflik A=merah</i>"]
    A1 --> B2["<b>B = hijau ✅</b>"]
    A1 -.-> B3["B = biru"]
    
    B2 --> C1["<b>C = merah ❌</b><br/><i>Konflik A=merah</i>"]
    B2 --> C2["<b>C = hijau ❌</b><br/><i>Konflik B=hijau</i>"]
    B2 --> C3["<b>C = biru ✅</b><br/><b>SOLUSI PERTAMA!</b>"]

    classDef solution fill:#d4edda,stroke:#28a745,stroke-width:2px;
    classDef rejected fill:#f8d7da,stroke:#dc3545,stroke-width:2px;
    classDef unvisited fill:#f0f0f0,stroke:#aaa,stroke-dasharray: 5 5;
    
    class C3,B2,A1 solution;
    class B1,C1,C2 rejected;
    class A2,A3,B3 unvisited;
```

---

#### 6. Analisis Kasus 2 Warna: Apa yang Terjadi Jika Hanya Tersedia Merah dan Hijau?

Pertanyaan soal: *"Apa yang terjadi jika hanya ada merah dan hijau?"*

Jika domain warna untuk setiap variabel dipangkas menjadi hanya 2 warna, yaitu $D_i = \{\text{merah}, \text{hijau}\}$ untuk semua $i \in \{A, B, C\}$, maka:

##### A. Kesimpulan Akhir:
> **TIDAK ADA SOLUSI YANG MEMENUHI KENDALA (*UNSATISFIABLE / NO SOLUTION*). Algoritma Backtracking akan menjelajahi seluruh kemungkinan penugasan dan akhirnya berhenti dengan status GAGAL (*FAILURE*).**

---

##### B. Pembuktian Berdasarkan Teori Graf (*Chromatic Number & Bipartite Graphs*)
1. **Topologi Graf:** Tiga wilayah yang saling bertetangga membentuk graf lengkap 3 simpul ($K_3$) atau graf siklus sederhana berukuran 3 ($C_3$).
2. **Teorema Pewarnaan 2-Warna (*Two-Colorability Theorem*):**
   * Suatu graf dapat diwarnai secara legal menggunakan 2 warna jika dan hanya jika graf tersebut **bersifat bipartit** (*bipartite graph*).
   * Suatu graf bersifat bipartit jika dan hanya jika graf tersebut **tidak memuat siklus ganjil** (*no odd cycles*).
3. **Analisis Bilangan Kromatik:**
   * Graf segitiga $K_3$ adalah siklus ganjil dengan panjang 3 simpul.
   * Oleh karena itu, graf segitiga bukan graf bipartit dan memiliki bilangan kromatik (*chromatic number*):
     $$\chi(K_3) = 3$$
   * Bilangan kromatik minimum untuk mewarnai graf $K_3$ tanpa konflik adalah $3$. Karena warna yang tersedia hanya ada $2$, secara matematis **pasti terjadi kontradiksi (prinsip sarang burung / *pigeonhole principle*)**.

---

##### C. Pelacakan Runut Eksekusi Backtracking pada Kasus 2 Warna (Kegagalan Total)
Mari kita amati eksekusi penelusuran jika algoritma *Backtracking* dijalankan secara deterministik:

1. **Cabang Pertama ($A = \text{merah}$):**
   * Tetapkan $A = \text{merah}$.
   * Pada variabel $B$:
     * Coba $B = \text{merah} \implies$ ❌ Konflik dengan $A$.
     * Coba $B = \text{hijau} \implies$ ✅ Valid. State: $\{A = \text{merah}, B = \text{hijau}\}$.
   * Pada variabel $C$:
     * Coba $C = \text{merah} \implies$ ❌ Konflik dengan $A = \text{merah}$.
     * Coba $C = \text{hijau} \implies$ ❌ Konflik dengan $B = \text{hijau}$.
     * Domain nilai $C$ telah habis $\implies$ **DEAD END! Lakukan Backtrack ke $B$.**
   * Kembali ke variabel $B$:
     * Domain $B = \{\text{merah}, \text{hijau}\}$ telah dievaluasi seluruhnya $\implies$ **DEAD END! Lakukan Backtrack ke $A$.**

2. **Cabang Kedua ($A = \text{hijau}$):**
   * Tetapkan $A = \text{hijau}$.
   * Pada variabel $B$:
     * Coba $B = \text{merah} \implies$ ✅ Valid ($A \neq B$). State: $\{A = \text{hijau}, B = \text{merah}\}$.
   * Pada variabel $C$:
     * Coba $C = \text{merah} \implies$ ❌ Konflik dengan $B = \text{merah}$.
     * Coba $C = \text{hijau} \implies$ ❌ Konflik dengan $A = \text{hijau}$.
     * Domain $C$ habis $\implies$ **DEAD END! Lakukan Backtrack ke $B$.**
   * Kembali ke variabel $B$:
     * Coba $B = \text{hijau} \implies$ ❌ Konflik dengan $A = \text{hijau}$.
     * Domain $B$ habis $\implies$ **DEAD END! Lakukan Backtrack ke $A$.**

3. **Terminasi Pencarian:**
   * Kembali ke variabel $A$: Domain $A = \{\text{merah}, \text{hijau}\}$ telah habis dieksplorasi.
   * Seluruh ruang keadaan pohon pencarian ($2^3 = 8$ kemungkinan kombinasi) terbukti melanggar kendala.
   * Algoritma mengembalikan nilai:
     $$\mathbf{\text{return } FAILURE}$$

---

##### D. Perspektif Inferensi Lanjutan (*Forward Checking & Arc Consistency*)
Jika algoritma *Backtracking* dilengkapi dengan teknik inferensi yang dipelajari pada Kuliah 05:

1. **Dengan Forward Checking (FC):**
   * Saat $A = \text{merah}$ dipilih:
     * Domain $B$ diperbarui: $D_B \gets \{\text{hijau}\}$
     * Domain $C$ diperbarui: $D_C \gets \{\text{hijau}\}$
   * Saat $B = \text{hijau}$ dipilih:
     * Domain $C$ diperbarui: nilai $\text{hijau}$ dihapus dari $D_C$ karena $B \neq C$.
     * Hasilnya: $D_C \gets \emptyset$ (**Domain Empty / Domain Wipeout!**).
   * *Forward Checking* mendeteksi kegagalan seketika pada kedalaman 2 (*early failure detection*), sehingga cabang penugasan $C$ tidak pernah dieksplorasi sama sekali.

2. **Dengan Arc Consistency (AC-3):**
   * Busur $\text{arc}(C, B)$ dan $\text{arc}(C, A)$: ketika $D_B = \{\text{hijau}\}$ dan $D_A = \{\text{merah}\}$, tidak ada nilai di domain $D_C = \{\text{merah}, \text{hijau}\}$ yang konsisten terhadap kedua tetangganya sekaligus. AC-3 segera mengosongkan $D_C$ dan menyimpulkan inkonsistensi sebelum proses penugasan nilai lebih lanjut dilakukan.

---

##### E. Tabel Komparasi: Kasus 3 Warna vs Kasus 2 Warna

| Parameter Analisis | Kasus 3 Warna (Merah, Hijau, Biru) | Kasus 2 Warna (Merah, Hijau) |
| :--- | :--- | :--- |
| **Ukuran Ruang Penugasan ($d^n$)** | $3^3 = 27$ kombinasi | $2^3 = 8$ kombinasi |
| **Keterpenuhan Solusi** | **Solvable** (Memiliki 6 solusi unik) | **Unsatisfiable** (0 solusi / Tidak ada solusi) |
| **Solusi Pertama Backtracking** | $\{A = \text{merah}, B = \text{hijau}, C = \text{biru}\}$ | **FAILURE** (Gagal menemukan solusi) |
| **Jumlah Nilai Ditolak Menuju Solusi 1** | 3 penolakan ($B = \text{merah}, C = \text{merah}, C = \text{hijau}$) | 8 penolakan (Seluruh kombinasi cabang gagal) |
| **Status Bilangan Kromatik** | $\chi(K_3) = 3 \le 3$ (Cukup warna) | $\chi(K_3) = 3 > 2$ (Warna tidak mencukupi) |
| **Deteksi Forward Checking (FC)** | Menemukan solusi tanpa *wipeout* | Terjadi *domain wipeout* ($D_C = \emptyset$) pada langkah ke-2 |


---

### 📝 Bedah Soal Ujian 4 (Latihan UTS): Penjadwalan Slot Presentasi (Model, Backtracking, Forward Checking, dan Variasi)

![[ai-csp-presentasi-slot-unary-binary-backtracking.png]]
*Gambar 5.13: Soal Latihan Esai UTS CSP - Penjadwalan Presentasi A, B, C dengan Kendala Unari, Biner, Forward Checking, dan Analisis Variasi.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan masalah penjadwalan slot presentasi sederhana untuk tiga pembicara/sesi:
* **Entitas Presentasi:** $A, B, C$
* **Slot Waktu Tersedia:** Slot 1 atau Slot 2 (himpunan nilai $\{1, 2\}$)
* **Aturan Pembatasan:**
  1. $A$ dan $B$ tidak boleh bersamaan ($A \neq B$)
  2. $B$ dan $C$ tidak boleh bersamaan ($B \neq C$)
  3. $A$ wajib slot 1 ($A = 1$)

**Pertanyaan Soal:**
* **A. Model:** Tulis variabel, domain awal, serta seluruh *constraint* unary/binary!
* **B. Backtracking:** Terapkan *constraint* unary terlebih dahulu. Urutan variabel $A, B, C$; coba nilai terkecil dahulu. Tuliskan setiap *assignment* yang diterima/ditolak hingga solusi pertama!
* **C. Propagasi:** Setelah $A=1$, bagaimana *forward checking* memperbarui domain $B$? Setelah $B$ ditentukan, bagaimana domain $C$ berubah?
* **D. Variasi:** Tambahkan *constraint* $A \neq C$. Apakah masih ada solusi? Buktikan dari domain/constraint, bukan hanya menebak!

---

#### 2. Pembahasan Bagian A: Pemodelan Formal CSP $\langle X, D, C \rangle$

Suatu model CSP diformulasikan secara formal ke dalam tiga komponen:

* **1. Himpunan Variabel ($X$):**
  $$X = \{A, B, C\}$$
  *(Setiap variabel merepresentasikan slot waktu yang dialokasikan untuk presentasi $A$, $B$, dan $C$)*

* **2. Himpunan Domain Awal ($D$):**
  $$D_A = \{1, 2\}$$
  $$D_B = \{1, 2\}$$
  $$D_C = \{1, 2\}$$
  *(Atau secara umum: $D_i = \{1, 2\}$ untuk setiap $i \in \{A, B, C\}$)*

* **3. Himpunan Kendala ($C$):**
  * **Kendala Unari (*Unary Constraint*):** Kendala yang hanya melibatkan satu variabel tunggal:
    $$C_{\text{unary}} = \{A = 1\}$$
    *(Dapat juga dinyatakan sebagai relasi keanggotaan: $A \in \{1\}$)*
  * **Kendala Biner (*Binary Constraints*):** Kendala yang menghubungkan relasi antara pasangan dua variabel:
    $$C_{\text{binary}} = \{A \neq B, \quad B \neq C\}$$
    *(Secara relasional: pasangan terurut yang diizinkan untuk $(A, B)$ dan $(B, C)$ adalah $\{(1, 2), (2, 1)\}$)*
  * **Total Seluruh Kendala:**
    $$C = \{A = 1, \quad A \neq B, \quad B \neq C\}$$

* **Topologi Graf Kendala Biner:**
```mermaid
flowchart LR
    A["<b>A</b><br/>{1, 2}"] ---|"A ≠ B"| B["<b>B</b><br/>{1, 2}"]
    B ---|"B ≠ C"| C["<b>C</b><br/>{1, 2}"]

    classDef varNode fill:#e8f4fd,stroke:#1976d2,stroke-width:2px;
    class A,B,C varNode;
```
*(Perhatikan bahwa pada model awal, simpul $A$ dan $C$ **tidak terhubung langsung**, yang berarti presentasi $A$ dan $C$ diizinkan berada pada slot waktu yang sama)*

---

#### 3. Pembahasan Bagian B: Penelusuran Mundur (Backtracking Search)

**Aturan Penelusuran yang Ditentukan Soal:**
1. Terapkan kendala unari terlebih dahulu (*unary constraint preprocessing / node consistency*).
2. Urutan penugasan variabel (*variable ordering*): $A \to B \to C$.
3. Urutan pemilihan nilai (*value ordering*): Coba nilai terkecil terlebih dahulu ($1 \to 2$).

##### Langkah demi Langkah Pelacakan Penugasan (*Trace Step-by-Step*):

* **Tahap 0: Pra-pemrosesan Kendala Unari (*Node Consistency*):**
  * Kendala $A = 1$ diterapkan langsung pada domain awal:
    $$D_A \gets \{1\} \quad \text{(nilai 2 dihapus dari } D_A\text{)}$$
    $$D_B = \{1, 2\}$$
    $$D_C = \{1, 2\}$$

* **Tahap 1: Penugasan Variabel $A$**
  * Coba nilai terkecil dari $D_A$: **$A = 1$**
  * *Uji Konsistensi:* Memenuhi kendala unari $A = 1$, dan belum ada variabel lain yang ditugaskan $\implies$ **DITERIMA ✅**
  * Status penugasan parsial: $\{A = 1\}$

* **Tahap 2: Penugasan Variabel $B$**
  * Coba nilai terkecil dari $D_B$: **$B = 1$**
    * *Uji Kendala:* Evaluasi $A \neq B \implies 1 \neq 1$ (Salah / Terjadi pelanggaran kendala!).
    * ❌ **DITOLAK:** Assignment $B = 1$ ditolak karena berkonflik dengan $A = 1$.
  * Coba nilai berikutnya dari $D_B$: **$B = 2$**
    * *Uji Kendala:* Evaluasi $A \neq B \implies 1 \neq 2$ (Benar / Valid!).
    * ✅ **DITERIMA:** Assignment $B = 2$ diterima.
  * Status penugasan parsial: $\{A = 1, B = 2\}$

* **Tahap 3: Penugasan Variabel $C$**
  * Coba nilai terkecil dari $D_C$: **$C = 1$**
    * *Uji Kendala:*
      * Evaluasi $B \neq C \implies 2 \neq 1$ (Benar / Valid!).
      * Evaluasi kendala dengan $A$: Pada model awal, **tidak ada kendala antara $A$ dan $C$**, sehingga penugasan $A = 1$ dan $C = 1$ secara bersamaan sepenuhnya sah!
    * ✅ **DITERIMA:** Assignment $C = 1$ diterima dan konsisten terhadap seluruh kendala.
  * Status penugasan lengkap: $\{A = 1, B = 2, C = 1\}$

##### Rekapitulasi Hasil Backtracking:
* **Solusi Pertama yang Ditemukan:**
  $$\mathbf{\{A = 1, \quad B = 2, \quad C = 1\}}$$

* **Daftar Lengkap Assignment yang Diterima dan Ditolak:**
  1. $A = 1$ : **DITERIMA ✅** (Memenuhi kendala unari $A = 1$)
  2. $B = 1$ : **DITOLAK ❌** (Konflik dengan $A = 1$ pada kendala $A \neq B$)
  3. $B = 2$ : **DITERIMA ✅** (Memenuhi kendala $A \neq B$)
  4. $C = 1$ : **DITERIMA ✅** (Memenuhi kendala $B \neq C$, menemukan solusi)

##### Visualisasi Pohon Penelusuran Backtracking:
```mermaid
flowchart TD
    Root["<b>Root: {}</b><br/><i>Domain A={1}, B={1,2}, C={1,2}</i>"]
    
    Root --> A1["<b>A = 1 ✅</b>"]
    
    A1 --> B1["<b>B = 1 ❌</b><br/><i>Konflik A=1 (A ≠ B)</i>"]
    A1 --> B2["<b>B = 2 ✅</b>"]
    
    B2 --> C1["<b>C = 1 ✅</b><br/><b>SOLUSI PERTAMA!</b><br/>(A=1, B=2, C=1)"]
    B2 -.-> C2["C = 2 (unvisited)"]

    classDef accepted fill:#d4edda,stroke:#28a745,stroke-width:2px;
    classDef rejected fill:#f8d7da,stroke:#dc3545,stroke-width:2px;
    classDef unvisited fill:#f0f0f0,stroke:#aaa,stroke-dasharray: 5 5;
    
    class A1,B2,C1 accepted;
    class B1 rejected;
    class C2 unvisited;
```

---

#### 4. Pembahasan Bagian C: Propagasi Kendala (Forward Checking)

*Forward Checking* (FC) adalah teknik inferensi dini yang memperbarui domain variabel-variabel masa depan (*unassigned variables*) yang bertetangga langsung dengan variabel yang baru saja ditugaskan:

##### 1. Pembaruan Domain $B$ Setelah $A = 1$ Ditugaskan:
* Variabel yang bertetangga langsung dengan $A$ melalui kendala biner adalah $B$ ($A \neq B$).
* Begitu $A = 1$ ditetapkan, *Forward Checking* memindai domain variabel $B$ ($D_B = \{1, 2\}$) dan menghapus setiap nilai yang melanggar $A \neq B$, yaitu nilai $1$.
* **Hasil Pembaruan Domain $B$:**
  $$D_B \gets D_B \setminus \{1\} = \mathbf{\{2\}}$$
* *Dampak pada $C$:* Karena $A$ dan $C$ tidak memiliki kendala langsung ($C$ bukan tetangga $A$ di graf kendala), **domain $C$ tetap tidak berubah**:
  $$D_C = \{1, 2\}$$

##### 2. Pembaruan Domain $C$ Setelah $B$ Ditentukan ($B = 2$):
* Dari hasil pembaruan sebelumnya, domain $B$ hanya tersisa satu nilai tunggal, yaitu $2$. Maka penugasan yang wajib dipilih adalah $B = 2$.
* Variabel yang bertetangga langsung dengan $B$ adalah $C$ melalui kendala biner $B \neq C$.
* Begitu $B = 2$ ditetapkan, *Forward Checking* memindai domain variabel $C$ ($D_C = \{1, 2\}$) dan menghapus nilai yang melanggar $B \neq C$, yaitu nilai $2$.
* **Hasil Pembaruan Domain $C$:**
  $$D_C \gets D_C \setminus \{2\} = \mathbf{\{1\}}$$

##### Rangkuman Alur Propagasi Domain:
$$\begin{aligned}
\text{Kondisi Awal (Pasca Unary):} & \quad D_A = \{1\}, \quad D_B = \{1, 2\}, \quad D_C = \{1, 2\} \\[4pt]
\text{Setelah } A = 1: & \quad D_A = \{1\}, \quad \mathbf{D_B = \{2\}}, \quad D_C = \{1, 2\} \\[4pt]
\text{Setelah } B = 2: & \quad D_A = \{1\}, \quad D_B = \{2\}, \quad \mathbf{D_C = \{1\}}
\end{aligned}$$

> **Insight Penting:** Dengan bantuan *Forward Checking*, domain variabel $C$ langsung menyisakan nilai tunggal $\{1\}$ tanpa pernah mencoba nilai $C = 2$. Ini memungkinkan penemuan solusi secara deterministik tanpa ada cabang penugasan yang salah (*backtrack-free*).

---

#### 5. Pembahasan Bagian D: Analisis Variasi Penambahan Kendala $A \neq C$

Pertanyaan: *"Tambahkan constraint $A \neq C$. Apakah masih ada solusi? Buktikan dari domain/constraint, bukan hanya menebak."*

##### Jawaban Tegas:
> **TIDAK ADA SOLUSI YANG MEMENUHI KENDALA (*UNSATISFIABLE / NO SOLUTION*).**

---

##### Pembuktian Formal 1: Reduksi Domain Aljabar / Forward Checking (*Proof by Constraint Propagation*)

Mari kita buktikan secara deduktif langkah demi langkah:
1. **Langkah 1 (Kendala Unari $A = 1$):**
   $$A = 1 \implies D_A = \{1\}$$
2. **Langkah 2 (Kendala Biner $A \neq B$):**
   Karena $A = 1$, maka nilai $B$ tidak boleh sama dengan $1$.
   $$B \in D_B \setminus \{1\} = \{1, 2\} \setminus \{1\} \implies \mathbf{B = 2}$$
3. **Langkah 3 (Kendala Biner Baru $A \neq C$):**
   Karena $A = 1$, maka nilai $C$ tidak boleh sama dengan $1$.
   $$C \in D_C \setminus \{1\} = \{1, 2\} \setminus \{1\} \implies \mathbf{C = 2}$$
4. **Langkah 4 (Evaluasi Kendala Biner $B \neq C$):**
   Dari Langkah 2, nilai satu-satunya yang tersisa untuk $B$ adalah $2$.  
   Dari Langkah 3, nilai satu-satunya yang tersisa untuk $C$ adalah $2$.  
   Kita substitusikan ke dalam kendala $B \neq C$:
   $$2 \neq 2 \quad \implies \quad \textbf{SALAH / KONTRADIKSI!}$$
5. **Ditinjau dari Domain Wipeout pada Variabel $C$:**
   Domain awal $C$ adalah $\{1, 2\}$.
   * Kendala $A \neq C$ (dengan $A = 1$) menghapus nilai $1$ dari $D_C \implies D_C = \{2\}$.
   * Kendala $B \neq C$ (dengan $B = 2$) menghapus nilai $2$ dari $D_C \implies D_C = \{2\} \setminus \{2\} = \mathbf{\emptyset}$ (**Domain Kosong!**).
   
Karena domain variabel $C$ tereduksi menjadi himpunan kosong ($D_C = \emptyset$), maka tidak ada satupun nilai legal yang dapat ditugaskan untuk $C$.  
$$\mathbf{\therefore \text{ Terbukti bahwa TIDAK ADA SOLUSI yang mungkin (UNSATISFIABLE).}}$$

---

##### Pembuktian Formal 2: Prinsip Sarang Burung (*Pigeonhole Principle*) dan Bilangan Kromatik

1. **Ekuivalensi ke Kendala Global:**
   Sistem kendala biner:
   $$A \neq B, \quad B \neq C, \quad A \neq C \iff \text{alldiff}(A, B, C)$$
   Artinya, ketiga variabel $A, B, C$ **wajib memiliki nilai yang berbeda satu sama lain**.
2. **Kapasitas Domain vs Jumlah Variabel:**
   * Jumlah variabel yang harus diisi (*pigeons* / merpati): $n = 3$ yaitu $\{A, B, C\}$.
   * Jumlah slot nilai unik yang tersedia (*pigeonholes* / sarang): $d = 2$ yaitu $\{1, 2\}$.
3. Berdasarkan **Pigeonhole Principle**, jika $n$ objek dimasukkan ke dalam $k$ wadah dengan $n > k$ ($3 > 2$), maka **pasti ada minimal satu wadah yang memuat lebih dari satu objek**.
4. Akibatnya, minimal dua dari tiga presentasi tersebut terpaksa menempati slot waktu yang sama, yang secara mutlak **melanggar kendala ketidaksamaan biner**.
5. Dari sudut pandang teori graf, ketiga simpul membentuk graf lengkap $K_3$ (segitiga) yang memiliki bilangan kromatik $\chi(K_3) = 3$. Karena slot yang tersedia hanya $k = 2 < 3$, graf tersebut tidak dapat diwarnai secara legal. **Q.E.D.**

---

#### 6. Tabel Rangkuman Jawaban Evaluasi (A, B, C, D)

| Butir Soal | Inti Pertanyaan | Jawaban Ringkas dan Eksak |
| :--- | :--- | :--- |
| **A. Model** | Variabel, Domain, Constraint Unary/Binary | $X = \{A, B, C\}$, $D_i = \{1, 2\}$<br/>$C_{\text{unary}} = \{A = 1\}$, $C_{\text{binary}} = \{A \neq B, B \neq C\}$ |
| **B. Backtracking** | Assignment diterima/ditolak hingga solusi 1 | $A=1$ (Diterima ✅)<br/>$B=1$ (Ditolak ❌, konflik $A=1$)<br/>$B=2$ (Diterima ✅)<br/>$C=1$ (Diterima ✅)<br/>**Solusi:** $\{A=1, B=2, C=1\}$ |
| **C. Propagasi** | Forward checking pada domain $B$ dan $C$ | Setelah $A=1$: $D_B \gets \{2\}$, $D_C = \{1, 2\}$ (tetap)<br/>Setelah $B=2$: $D_C \gets \{1\}$ (deterministik tanpa backtrack) |
| **D. Variasi** | Apakah ada solusi jika $A \neq C$ ditambah? | **TIDAK ADA SOLUSI (UNSATISFIABLE)**.<br/>*Bukti:* $A=1 \implies B=2$ dan $C=2 \implies B=C=2$ (kontradiksi $B \neq C$ / terjadi *domain wipeout* $D_C = \emptyset$). Serta melanggar *Pigeonhole Principle* ($3$ variabel butuh slot berbeda, namun hanya ada $2$ slot). |


---

## Peta Konsep: Constraint Satisfaction Problems

```mermaid
flowchart TD
    Root["<b>Kuliah 05: Constraint Satisfaction Problems (CSP)</b>"]

    Root --> B1["<b>1. Paradigma & Formalisasi CSP</b>"]
    B1 --> B1_1["<b>Planning vs Identification</b><br/>- Planning: Lintasan aksi penting (path to goal)<br/>- Identification: Keadaan tujuan yang penting (goal itself)<br/>- Seluruh solusi identifikasi berada di kedalaman n"]
    B1 --> B1_2["<b>Tiga Serangkai Komponen</b><br/>- Variabel X: Koleksi n variabel yang diberi nilai<br/>- Domain D: Nilai legal Di = {v1, v2, ..., vd}<br/>- Kendala C: Relasi batasan kombinasi nilai sah"]
    B1 --> B1_3["<b>Tolak Ukur Benchmark</b><br/>- Map Coloring: Pewarnaan graf wilayah Australia<br/>- N-Queens: Formulasi kolom Qk bebas konflik<br/>- Kriptaritmatika: TWO+TWO=FOUR & carry variables"]

    Root --> B2["<b>2. Taksonomi & Graf Kendala</b>"]
    B2 --> B2_1["<b>Taksonomi Variabel & Kendala</b><br/>- Diskrit: Berhingga O(d^n) vs tak hingga (penjadwalan)<br/>- Kontinu: Pemrograman linier Hubble Telescope<br/>- Aritas: Unari (satu variabel), Biner (dua), Global (alldiff)"]
    B2 --> B2_2["<b>Graf Kendala Biner</b><br/>- Simpul merepresentasikan variabel, busur merepresentasikan kendala<br/>- Dekomposisi topologis: Deteksi sub-masalah independen<br/>- Contoh: Tasmania terisolasi dari daratan Australia"]

    Root --> B3["<b>3. Penelusuran Mundur (Backtracking)</b>"]
    B3 --> B3_1["<b>Prinsip Reduksi Komutatif</b><br/>- Penugasan komutatif: Urutan penetapan bebas<br/>- Kunci 1 variabel per level: Daun terpangkas dari n!*d^n ke d^n<br/>- Incremental Goal Test: Pemotongan langsung fail-on-violation"]
    B3 --> B3_2["<b>Algoritma Kanonikal BT</b><br/>- Rekursi DFS dengan penugasan inkremental<br/>- Restore state / unassign saat cabang buntu<br/>- Mampu menyelesaikan N-Queens hingga N=25"]

    Root --> B4["<b>4. Penyaringan & Propagasi Kendala</b>"]
    B4 --> B4_1["<b>Forward Checking</b><br/>- Melacak sisa domain variabel belum bertugas<br/>- Pangkas nilai tetangga yang berkonflik saat penugasan<br/>- Gagal deteksi konflik antar-sesama variabel belum bertugas"]
    B4 --> B4_2["<b>Arc Consistency & AC-3</b><br/>- Busur X->Y konsisten jika setiap x punya pasangan y<br/>- Aturan pemangkasan: Delete from the tail!<br/>- Algoritma AC-3: Antrean busur dengan kompleksitas O(c*d^3)"]

    Root --> B5["<b>5. Heuristik Penataan & Struktur</b>"]
    B5 --> B5_1["<b>Heuristik Ordering (MRV & LCV)</b><br/>- MRV: Pilih variabel sisa domain terkecil (Fail-Fast)<br/>- Degree Heuristic: Pemecah seri kendala terbanyak<br/>- LCV: Pilih nilai penyisisa keleluasaan terbanyak (Fail-Last)<br/>- Kolaborasi MRV+LCV menembus N-Queens N=1000"]
    B5 --> B5_2["<b>Struktur Masalah Khusus</b><br/>- Tree-Structured CSP: Linier O(n*d^2) tanpa backtrack<br/>- Directional AC + pengurutan topologis daun-ke-akar<br/>- Cutset Conditioning: Mengubah graf bersiklus jadi pohon"]
```

---

## 🏷️ Tag & Link Terkait Kuliah 05

- `#kecerdasan-buatan` `#kuliah-ai` `#csp` `#constraint-satisfaction` `#backtracking` `#forward-checking` `#arc-consistency` `#ac3` `#mrv` `#lcv` `#map-coloring` `#n-queens` `#sudoku` `#aima` `#cs188`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan AI]], [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents]], [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran Buta]], [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]], [[#📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)|Kuliah 06: Logical Agents dan Propositional Logic]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]

---

# **📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 06** membedah arsitektur fundamental **agen berbasis pengetahuan (*knowledge-based agents*)** yang memisahkan secara modular antara representasi deklaratif (*Knowledge Base*) dan algoritma penalaran domain-independen (*Inference Engine*). Menggunakan lingkungan tolak ukur klasik **Dunia Wumpus (*The Wumpus World*)**, modul ini membedah bagaimana agen cerdas mampu menarik kesimpulan formal mengenai aspek lingkungan yang tidak teramati secara langsung (*partially observable*) melalui mekanisme **penalaran formal (*entailment* dan *model checking*)**. Pembahasan mencakup sintaksis dan semantik **Logika Proposisi (*Propositional Logic*)**, aturan evaluasi nilai kebenaran rekursif, tabel kebenaran lengkap, 10 hukum ekuivalensi logika, 7 aturan inferensi deduktif kanonikal, Teorema Deduksi serta Teorema Kontradiksi (*Proof by Refutation*), taksonomi metode pembuktian (*Theorem Proving vs Model Checking* DPLL), hingga analisis kritis keterbatasan ekspresivitas kalkulus proposisi yang mendorong lahirnya First-Order Logic (FOL).

---

## **📑 Daftar Isi**

- [[#1. Agen Berbasis Pengetahuan (Knowledge-Based Agents) dan Arsitektur Logika|1. Agen Berbasis Pengetahuan dan Arsitektur Logika]]
  - [[#1.1 Paradigma Deklaratif vs Prosedural|1.1 Paradigma Deklaratif vs Prosedural]]
  - [[#1.2 Level Abstraksi: Knowledge Level vs Implementation Level|1.2 Level Abstraksi: Knowledge Level vs Implementation Level]]
  - [[#1.3 Arsitektur Modular: Mesin Inferensi vs Basis Pengetahuan|1.3 Arsitektur Modular: Mesin Inferensi vs Basis Pengetahuan]]
  - [[#1.4 Algoritma dan Siklus Eksekusi Kognitif KB-Agent|1.4 Algoritma dan Siklus Eksekusi Kognitif KB-Agent]]
  - [[#Kuis Interaktif Subbab 1: Agen Berbasis Pengetahuan & Arsitektur Logika|Kuis Interaktif Subbab 1]]
- [[#2. Lingkungan Uji Dunia Wumpus (The Wumpus World) dan Penalaran Deduktif|2. Lingkungan Uji Dunia Wumpus dan Penalaran Deduktif]]
  - [[#2.1 Karakterisasi PEAS Dunia Wumpus|2.1 Karakterisasi PEAS Dunia Wumpus]]
  - [[#2.2 Taksonomi Enam Dimensi Sifat Lingkungan Wumpus|2.2 Taksonomi Enam Dimensi Sifat Lingkungan Wumpus]]
  - [[#2.3 Dekonstruksi Visual dan Aturan Fisika Wumpus World|2.3 Dekonstruksi Visual dan Aturan Fisika Wumpus World]]
  - [[#2.4 Studi Kasus Eksplorasi Langkah-demi-Langkah dan Deduksi Petak Aman|2.4 Studi Kasus Eksplorasi dan Deduksi Petak Aman]]
  - [[#Kuis Interaktif Subbab 2: Lingkungan Uji Dunia Wumpus & Penalaran Deduktif|Kuis Interaktif Subbab 2]]
- [[#3. Fondasi Logika Formal: Sintaksis, Semantik, Teori Model, dan Entailment|3. Fondasi Logika Formal: Sintaksis, Semantik, Teori Model, dan Entailment]]
  - [[#3.1 Perbedaan Fundamental Sintaksis dan Semantik|3.1 Perbedaan Fundamental Sintaksis dan Semantik]]
  - [[#3.2 Teori Model Formal: Definisi Model dan Ruang Model|3.2 Teori Model Formal: Definisi Model dan Ruang Model]]
  - [[#3.3 Relasi Konsekuensi Logis (Entailment) dan Teori Himpunan|3.3 Relasi Konsekuensi Logis (Entailment) dan Teori Himpunan]]
  - [[#3.4 Entailment dalam Dunia Wumpus Melalui Model Checking|3.4 Entailment dalam Dunia Wumpus Melalui Model Checking]]
  - [[#3.5 Teori Kualitas Inferensi: Soundness dan Completeness|3.5 Teori Kualitas Inferensi: Soundness dan Completeness]]
  - [[#Kuis Interaktif Subbab 3: Fondasi Logika Formal: Model, Entailment & Teori Inferensi|Kuis Interaktif Subbab 3]]
- [[#4. Logika Proposisi: Sintaksis, Semantik, Tabel Kebenaran, dan Aksiomatisasi Wumpus|4. Logika Proposisi: Sintaksis, Semantik, dan Aksiomatisasi Wumpus]]
  - [[#4.1 Sintaksis Kalkulus Proposisi dan Lima Perangkai Logika|4.1 Sintaksis Kalkulus Proposisi dan Lima Perangkai Logika]]
  - [[#4.2 Semantik Formal dan Aturan Evaluasi Rekursif|4.2 Semantik Formal dan Aturan Evaluasi Rekursif]]
  - [[#4.3 Tabel Kebenaran Lengkap Perangkai Logika|4.3 Tabel Kebenaran Lengkap Perangkai Logika]]
  - [[#4.4 Aksiomatisasi Formal Dunia Wumpus: Observasi dan Hukum Fisika Kausal|4.4 Aksiomatisasi Formal Dunia Wumpus]]
  - [[#4.5 Teorema Hukum-Hukum Ekuivalensi Logika Proposisi|4.5 Teorema Hukum-Hukum Ekuivalensi Logika Proposisi]]
  - [[#Kuis Interaktif Subbab 4: Logika Proposisi: Sintaks, Semantik & Aksiomatisasi Wumpus|Kuis Interaktif Subbab 4]]
- [[#5. Metode Inferensi Deduktif, Validitas, Teorema Deduksi, dan Batasan Proposisi|5. Metode Inferensi Deduktif, Validitas, Teorema Deduksi, dan Batasan Proposisi]]
  - [[#5.1 Tujuh Aturan Inferensi Deduktif Logika Proposisi|5.1 Tujuh Aturan Inferensi Deduktif Logika Proposisi]]
  - [[#5.2 Validitas, Satisfiability, Teorema Deduksi, dan Teorema Kontradiksi|5.2 Validitas, Satisfiability, Teorema Deduksi, dan Kontradiksi]]
  - [[#5.3 Taksonomi Metode Pembuktian: Theorem Proving vs Model Checking|5.3 Taksonomi Metode Pembuktian: Theorem Proving vs Model Checking]]
  - [[#5.4 Keterbatasan Ekspresivitas Proposisi dan Fenomena Proliferasi Klausa|5.4 Keterbatasan Ekspresivitas Proposisi dan Proliferasi Klausa]]
  - [[#Kuis Interaktif Subbab 5: Aturan Inferensi Deduktif, Validitas & Metode Pembuktian|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab: Logical Agents dan Propositional Logic|Rangkuman Bab: Logical Agents dan Propositional Logic]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif]]
  - [[#📝 Bedah Soal Esai 1 (Latihan Asisten / Kata bg steven): Inferensi Petak [2,2] dari Hembusan Angin di [2,1] dan Analisis Ketidakpastian|Bedah Soal Esai 1: Inferensi Petak [2,2] & Ketidakpastian]]
  - [[#📝 Bedah Soal Esai 2 (Tugas Pertemuan 6): Pembuktian Deduktif Lengkap Petak [2,2] Aman Menggunakan Ekuivalensi Logika dan Aturan Inferensi|Bedah Soal Esai 2: Pembuktian Deduktif Petak [2,2] Aman]]
  - [[#📝 Bedah Soal Esai 3 (Latihan UTS): Penalaran Logika Proposisi Terintegrasi (Terjemahan, Fallacy, Wumpus [1,1], dan Variasi Ambiguitas)|Bedah Soal Esai 3: Penalaran Logika Proposisi Terintegrasi]]
  - [[#📝 Bedah Soal Esai 4 (Tugas Pertemuan 6): Formulasi Basis Pengetahuan (Knowledge Base) Lengkap Dunia Wumpus|Bedah Soal Esai 4: Formulasi Knowledge Base Dunia Wumpus]]
- [[#Peta Konsep: Logical Agents dan Propositional Logic|Peta Konsep: Logical Agents dan Propositional Logic]]
- [[#🏷️ Tag & Link Terkait Kuliah 06|🏷️ Tag & Link Terkait Kuliah 06]]

---

## 1. Agen Berbasis Pengetahuan (Knowledge-Based Agents) dan Arsitektur Logika

### 1.1 Paradigma Deklaratif vs Prosedural

Dalam paradigma rekayasa kecerdasan buatan, terdapat dua filosofi utama dalam merancang agen cerdas:
1. **Pendekatan Prosedural (*Procedural Approach*):** Perilaku agen dikodekan secara kaku ke dalam struktur kontrol program (seperti rantai `if-else` atau *finite-state machine*). Pengetahuan agen menyatu erat dengan instruksi eksekusi, sehingga setiap penambahan aturan baru menuntut restrukturisasi kode program secara menyeluruh.
2. **Pendekatan Deklaratif (*Declarative Approach*):** Pengetahuan agen dipisahkan secara eksplisit dari mekanisme eksekusi. Agen dibangun dengan menginisialisasi sebuah **Basis Pengetahuan (*Knowledge Base - KB*)** kosong, kemudian agen "diberitahu" (*tell*) fakta-fakta dan aturan logika tentang lingkungan. Agen kemudian dapat "bertanya" (*ask*) kepada dirinya sendiri mengenai tindakan apa yang harus dilakukan:

$$
\text{Persepsi Baru} \xrightarrow{\text{TELL}} \text{Knowledge Base (KB)} \xrightarrow{\text{ASK}} \text{Keputusan Aksi}
$$

Pendekatan deklaratif memungkinkan fleksibilitas otonom yang luar biasa: agen dapat menggabungkan pengetahuan umum dengan persepsi sensorik terkini untuk beradaptasi pada situasi yang belum pernah diprogram secara eksplisit sebelumnya.

---

### 1.2 Level Abstraksi: Knowledge Level vs Implementation Level

Stuart Russell dan Peter Norvig membedakan analisis agen berbasis pengetahuan ke dalam dua level abstraksi:

| Level Abstraksi | Fokus Analisis | Pertanyaan Kunci |
| :--- | :--- | :--- |
| **Level Pengetahuan (*Knowledge Level*)** | Menganalisis agen berdasarkan **apa yang ia ketahui (*what it knows*)** dan apa tujuannya, terlepas dari detail teknis implementasinya. | *"Apakah agen mengetahui bahwa petak [1,2] aman?"* |
| **Level Implementasi (*Implementation Level*)** | Menganalisis **struktur data konkret** di dalam KB dan algoritma manipulasi simbolik yang mengeksekusi inferensi. | *"Apakah kalimat direpresentasikan sebagai pohon sintaksis atau CNF di memori?"* |

Pemisahan ini menjamin bahwa agen dapat dirancang dan divalidasi kebenaran logisnya pada level pengetahuan tanpa terikat pada bahasa pemrograman atau struktur data tertentu.

---

### 1.3 Arsitektur Modular: Mesin Inferensi vs Basis Pengetahuan

![[ai-prop-kb-agent-architecture-01.png]]

> [!info] 🔍 Analisis Teknis Slide 04: Arsitektur Modular Sistem Berbasis Pengetahuan
> Gambar di atas memperlihatkan dekomposisi kanonikal arsitektur KB-Agent:
> 1. **Inference Engine (Mesin Inferensi):** Memuat **algoritma independen-domain (*domain-independent algorithms*)**. Komponen ini bertindak sebagai pemroses logika murni (seperti resolusi, *forward chaining*, *backward chaining*, atau DPLL) yang dapat diterapkan pada domain permasalahan apa pun tanpa modifikasi.
> 2. **Knowledge Base (Basis Pengetahuan):** Memuat **konten spesifik-domain (*domain-specific content*)**. Berisi kumpulan kalimat deklaratif formal mengenai fakta, aturan fisika lingkungan, dan batasan operasional domain tugas bersangkutan.
> 
> *Signifikansi Arsitektural:* Pemisahan ini mewujudkan prinsip modularitas tinggi: pengembang dapat mengganti isi KB dari diagnosis medis ke navigasi robot tanpa perlu mengubah satu baris pun kode pada mesin inferensi.

---

### 1.4 Algoritma dan Siklus Eksekusi Kognitif KB-Agent

![[ai-prop-kb-agent-algorithm-02.png]]

> [!info] 🔍 Analisis Teknis Slide 05: Pseudocode Algoritma Formal KB-AGENT
> Gambar di atas menampilkan fungsi kanonikal agen berbasis logika:
> - **Variabel Statis Internal:**
>   - $KB$: Basis pengetahuan deklaratif yang terus diperbarui seiring berjalannya waktu.
>   - $t$: Penghitung waktu diskrit (*time counter*), diinisialisasi dari 0.
> - **Siklus 3 Tahap Eksekusi:**
>   1. `TELL(KB, MAKE-PERCEPT-SENTENCE(percept, t))`: Mengasimilasi data persepsi terkini menjadi kalimat formal pada langkah waktu $t$ ke dalam basis pengetahuan.
>   2. `action <- ASK(KB, MAKE-ACTION-QUERY(t))`: Mengajukan kueri inferensi ke $KB$ untuk mendeduksi aksi terbaik yang harus diambil pada waktu $t$.
>   3. `TELL(KB, MAKE-ACTION-SENTENCE(action, t))`: Mencatat komitmen aksi yang telah dipilih ke dalam $KB$ sebagai rekaman sejarah perilaku agen.
>   4. $t \leftarrow t + 1$: Menginkrementasi pencatat waktu dan mengembalikan aksi terpilih.

Untuk dapat menjalankan siklus di atas secara rasional, sebuah agen cerdas wajib memiliki 5 kapabilitas kognitif inti:
1. Mampu merepresentasikan status dunia (*states*) dan tindakan (*actions*).
2. Mampu menginkorporasikan persepsi sensorik baru.
3. Mampu memperbarui representasi internal tentang dunia.
4. Mampu mendeduksi properti tersembunyi yang tidak teramati (*hidden properties*).
5. Mampu mendeduksi aksi yang paling tepat berdasarkan tujuan (*deduce appropriate actions*).

---

### Kuis Interaktif Subbab 1: Agen Berbasis Pengetahuan & Arsitektur Logika

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-prop-quiz-subbab-01.html]]

---

## 2. Lingkungan Uji Dunia Wumpus (The Wumpus World) dan Penalaran Deduktif

Dunia Wumpus (*The Wumpus World*) adalah lingkungan tolak ukur klasik dalam kecerdasan buatan (diperkenalkan oleh Gregory Yob pada 1975 dan diformalkan oleh Russell & Norvig) yang dirancang khusus untuk menguji kemampuan agen dalam bernalar di bawah ketidakpastian informasi parsial (*partial observability*).

---

### 2.1 Karakterisasi PEAS Dunia Wumpus

![[ai-prop-wumpus-world-environment-03.png]]

> [!info] 🔍 Analisis Teknis Slide 06: Formulasi PEAS Lingkungan Dunia Wumpus
> Diagram di atas mendefinisikan empat serangkai PEAS untuk Dunia Wumpus:
> - **Performance Measure (Ukuran Kinerja):**
>   - $+1000$: Berhasil mengambil batangan emas (*gold*) dan keluar dari gua.
>   - $-1000$: Mati terjatuh ke dalam lubang jurang (*pit*) atau dimakan monster Wumpus.
>   - $-1$: Biaya penalti untuk setiap langkah gerak (*per-step cost*).
>   - $-10$: Biaya penalti jika menembakkan satu-satunya anak panah (*using the arrow*).
> - **Environment (Spesifikasi Grid $4 \times 4$):**
>   - Petak $[1,1]$ adalah petak awal agen (dijamin aman).
>   - Petak-petak di sekitar Wumpus berbau busuk (*smelly / Stench*).
>   - Petak-petak di sekitar jurang berhembus angin (*breezy / Breeze*).
>   - Kilauan (*Glitter*) muncul jika dan hanya jika emas berada di petak yang sama.
> - **Actuators (Aktuator Gerak & Interaksi):**
>   - `Left turn` ($90^\circ$), `Right turn` ($90^\circ$), `Forward`, `Grab` (mengambil emas), `Release` (melepaskan emas), `Shoot` (menembak panah).
> - **Sensors (Sensor Persepsi Lokal 5-Tupel):**
>   - `[Stench, Breeze, Glitter, Bump, Scream]`

---

### 2.2 Taksonomi Enam Dimensi Sifat Lingkungan Wumpus

![[ai-prop-wumpus-characteristics-table-04.png]]

> [!info] 🔍 Analisis Teknis Slide 07: Taksonomi 6 Dimensi Sifat Lingkungan Wumpus
> Tabel di atas membedah karakteristik lingkungan operasional Dunia Wumpus:
> 1. **Partially Observable (No):** Agen hanya memiliki persepsi lokal pada petak yang sedang dipijak. Status petak lain tersembunyi.
> 2. **Deterministic (Yes):** Efek dari setiap tindakan diketahui secara pasti dan presisi tanpa adanya noise probabilitas transisi.
> 3. **Sequential (No / Not Episodic):** Keputusan saat ini menentukan keselamatan langkah-langkah berikutnya secara berkesinambungan.
> 4. **Static (Yes):** Monster Wumpus dan jurang tidak berpindah posisi selama agen sedang berpikir.
> 5. **Discrete (Yes):** Grid petak, orientasi arah, dan langkah waktu bersifat diskrit.
> 6. **Single-Agent (Yes):** Wumpus tidak memiliki strategi tandingan adaptif; ia bertindak murni sebagai fitur bahaya alamiah pasif.

---

### 2.3 Dekonstruksi Visual dan Aturan Fisika Wumpus World

Aturan interaksi fisik lingkungan beroperasi secara ketat:
- **Kausalitas Bau Busuk (*Stench*):**
  $$
  S_{x,y} \iff (W_{x-1,y} \lor W_{x+1,y} \lor W_{x,y-1} \lor W_{x,y+1})
  $$
- **Kausalitas Angin (*Breeze*):**
  $$
  B_{x,y} \iff (P_{x-1,y} \lor P_{x+1,y} \lor P_{x,y-1} \lor P_{x,y+1})
  $$
- **Sensor Tabrakan (*Bump*):** Aktif jika agen mencoba berjalan menabrak dinding batas luar gua.
- **Sensor Teriakan (*Scream*):** Terdengar di seluruh penjuru gua jika anak panah agen berhasil mengenai dan menewaskan monster Wumpus.

---

### 2.4 Studi Kasus Eksplorasi Langkah-demi-Langkah dan Deduksi Petak Aman

Mari kita bedah rangkaian deduksi logis agen berdasarkan diagram tahapan eksplorasi dari slide kuliah:

#### Langkah 1: Inisialisasi di Petak [1,1]
- **Persepsi:** $[\text{None}, \text{None}, \text{None}, \text{None}, \text{None}]$.
- **Deduksi:** Karena tidak ada Stench dan tidak ada Breeze di $[1,1]$, maka tidak ada Wumpus atau Pit di petak tetangga $[1,2]$ dan $[2,1]$.
- **Status:** Petak $[1,2]$ dan $[2,1]$ ditandai sebagai **OK (Aman)**.

#### Langkah 2: Bergerak Maju ke Petak [2,1]

![[ai-prop-wumpus-step1-breeze-05.png]]

> [!info] 🔍 Analisis Teknis Slide 09: Persepsi Breeze di Petak [2,1]
> - Agen bergerak ke petak $[2,1]$.
> - **Persepsi Sensorik:** $[\text{None}, \text{Breeze}, \text{None}, \text{None}, \text{None}]$.
> - **Deduksi Logis:** Terdapat jurang di salah satu petak tetangga yang belum dikunjungi, yaitu $[2,2]$ atau $[3,1]$.
> - **Penandaan:** Agen menandai kedua petak tersebut dengan tanda tanya: $P?_{[2,2]}$ dan $P?_{[3,1]}$.
> - **Aksi Strategis:** Agen tidak boleh berspekulasi masuk ke petak yang berisiko! Agen memutar balik (*backtracking*) ke $[1,1]$ lalu melangkah ke petak aman lainnya yang sudah terbukti, yaitu $[1,2]$.

#### Langkah 3: Menjelajah Petak [1,2]

![[ai-prop-wumpus-step2-stench-06.png]]

> [!info] 🔍 Analisis Teknis Slide 11: Persepsi Stench di Petak [1,2]
> - Agen tiba di petak $[1,2]$.
> - **Persepsi Sensorik:** $[\text{Stench}, \text{None}, \text{None}, \text{None}, \text{None}]$.
> - **Deduksi Ganda:**
>   1. **Absennya Breeze:** Di $[1,2]$ tidak ada hembusan angin. Ini berarti tidak ada jurang di tetangga $[1,2]$, yaitu $[1,3]$ dan $[2,2]$.
>      $$
>      \neg B_{1,2} \implies \neg P_{2,2} \land \neg P_{1,3}
>      $$
>   2. **Resolusi Lokasi Jurang:** Pada Langkah 2, agen mengetahui bahwa jurang ada di $[2,2]$ atau $[3,1]$ ($(P_{2,2} \lor P_{3,1})$). Karena sekarang terbukti $\neg P_{2,2}$, maka melalui aturan *Disjunctive Syllogism*, **jurang pasti berada di $[3,1]$** ($P_{3,1} = \text{True}$).
>   3. **Resolusi Lokasi Wumpus:** Sensor Stench di $[1,2]$ menunjukkan Wumpus ada di $[1,3]$ atau $[2,2]$. Namun jika Wumpus ada di $[2,2]$, agen semestinya mencium bau busuk saat berada di $[2,1]$ pada Langkah 2. Karena di $[2,1]$ tidak ada Stench, maka Wumpus bukan di $[2,2]$. Kesimpulan mutlak: **Wumpus berada di petak $[1,3]$** ($W_{1,3} = \text{True}$).

#### Langkah 4: Penetapan Petak Aman [2,2]

![[ai-prop-wumpus-step3-deduction-07.png]]

> [!info] 🔍 Analisis Teknis Slide 12: Deduksi Kepastian Lokasi Bahaya
> Diagram di atas menunjukkan hasil penalaran deduktif murni agen:
> - Monster Wumpus telah dilokalisasi secara definitif di petak $[1,3]$ ($W$).
> - Jurang pertama telah dilokalisasi secara definitif di petak $[3,1]$ ($P$).
> - Petak $[2,2]$ telah terbukti bebas dari jurang ($\neg P_{2,2}$) dan bebas dari Wumpus ($\neg W_{2,2}$).
> - **Hasil:** Petak $[2,2]$ ditandai dengan keyakinan 100% sebagai **OK (Aman)** untuk dijelajahi.

#### Langkah 5: Penemuan Emas di Petak [2,3]

![[ai-prop-wumpus-step4-gold-08.png]]

> [!info] 🔍 Analisis Teknis Slide 15: Penemuan Emas (*Glitter*) di Petak [2,3]
> - Agen bergerak aman dari $[1,2] \to [2,2] \to [2,3]$.
> - **Persepsi Sensorik di $[2,3]$:** $[\text{Stench}, \text{Breeze}, \text{Glitter}, \text{None}, \text{None}]$.
> - Sensor `Glitter` langsung aktif menandakan emas berada di petak ini.
> - **Rencana Aksi:** Agen mengeksekusi `Grab` untuk mengambil emas (+1000 poin), lalu berbalik arah menyusuri rute aman yang telah dipetakan kembali ke $[1,1]$ untuk keluar dari gua.

---

### Kuis Interaktif Subbab 2: Lingkungan Uji Dunia Wumpus & Penalaran Deduktif

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-prop-quiz-subbab-02.html]]

---

## 3. Fondasi Logika Formal: Sintaksis, Semantik, Teori Model, dan Entailment

### 3.1 Perbedaan Fundamental Sintaksis dan Semantik

Logika adalah bahasa formal untuk merepresentasikan informasi sedemikian rupa sehingga kesimpulan baru dapat ditarik secara sah:

1. **Sintaksis (*Syntax*):** Mendefinisikan aturan gramatika formal mengenai susunan simbol yang sah untuk membentuk kalimat (*sentences*) dalam bahasa tersebut.
   - *Analogi Aritmatika:* $x + 2 \ge y$ adalah kalimat yang sah secara sintaksis, sedangkan $x2 + y > \{\}$ tidak sah.
2. **Semantik (*Semantics*):** Mendefinisikan **makna (*meaning*)** dari kalimat; yaitu menentukan apakah suatu kalimat bernilai benar (*True*) atau salah (*False*) pada suatu kemungkinan dunia tertentu (*world*).
   - *Analogi Aritmatika:* Kalimat $x + 2 \ge y$ bernilai True pada dunia di mana $x = 7, y = 1$, tetapi bernilai False pada dunia di mana $x = 0, y = 6$.

---

### 3.2 Teori Model Formal: Definisi Model dan Ruang Model

Ahli logika berpikir menggunakan konsep **Model**:

> [!note] Definisi Formal Model
> Sebuah **Model** $m$ adalah suatu representasi dunia berstruktur formal yang secara lengkap menetapkan nilai kebenaran konkrit (True atau False) untuk setiap simbol proposisi yang ada.

Jika sebuah kalimat $\alpha$ bernilai True pada model $m$, kita katakan bahwa **$m$ memuaskan $\alpha$** (*$m$ satisfies $\alpha$*), atau **$m$ adalah model dari $\alpha$**.

Notasi himpunan seluruh model yang memuaskan kalimat $\alpha$ dilambangkan sebagai:

$$
M(\alpha) = \{m \mid m \models \alpha\}
$$

---

### 3.3 Relasi Konsekuensi Logis (Entailment) dan Teori Himpunan

**Entailment** adalah gagasan bahwa suatu kalimat secara niscaya mengikuti kalimat lainnya:

$$
KB \models \alpha
$$

Dibaca: *"Basis Pengetahuan $KB$ meng-entail kalimat $\alpha$"*.

> [!important] Definisi Kanonikal Entailment
> $KB \models \alpha$ jika dan hanya jika dalam **setiap model** di mana $KB$ bernilai True, kalimat $\alpha$ juga dijamin bernilai True.

Secara teori himpunan model, relasi ini diekspresikan secara presisi sebagai relasi superset-subset:

$$
KB \models \alpha \iff M(KB) \subseteq M(\alpha)
$$

![[ai-prop-entailment-models-venn-09.png]]

> [!info] 🔍 Analisis Teknis Slide 18: Diagram Venn Relasi Teori Model dan Entailment
> Diagram Venn di atas mengilustrasikan definisi semantik entailment:
> - Area abu-abu gelap merepresentasikan $M(KB)$ (himpunan seluruh model dunia di mana semua aksioma dan observasi $KB$ bernilai benar).
> - Area luar yang melingkupinya merepresentasikan $M(\alpha)$ (himpunan model di mana klaim $\alpha$ bernilai benar).
> - **Prinsip Kunci:** Karena $M(KB) \subseteq M(\alpha)$, maka tidak ada satupun kemungkinan dunia di mana $KB$ benar tetapi $\alpha$ salah. Dengan demikian, kebenaran $\alpha$ dijamin sepenuhnya oleh $KB$.

---

### 3.4 Entailment dalam Dunia Wumpus Melalui Model Checking

Mari kita bedah pembuktian formal model checking pada situasi Wumpus World di mana agen berada di $[2,1]$ dan merasakan Breeze:

![[ai-prop-wumpus-8-models-formulation-10.png]]

> [!info] 🔍 Analisis Teknis Slide 19: Formulasi Ruang 8 Model Kombinatorial
> - Agen telah mengonfirmasi bahwa $[1,1]$ dan $[2,1]$ bebas dari lubang.
> - Terdapat 3 petak tetangga yang belum terpetakan kepastiannya: $[1,2]$, $[2,2]$, dan $[3,1]$.
> - Masing-masing petak dapat memuat jurang (*Pit*) atau tidak memuat jurang ($2^3 = 8$ kemungkinan model dunia diskrit).

#### Pembuktian Keselamatan Petak [1,2] ($\alpha_1 = \text{"[1,2] is safe"}$)

![[ai-prop-model-checking-valid-11.png]]

> [!info] 🔍 Analisis Teknis Slide 22: Model Checking Pembuktian Validitas $\alpha_1$
> - Berdasarkan aturan $KB$ (ketiadaan breeze di $[1,1]$ dan keberadaan breeze di $[2,1]$), dari 8 kemungkinan konfigurasi model, hanya ada **3 model** yang konsisten dengan observasi $KB$ (dilingkupi garis merah solid $KB$).
> - Kalimat $\alpha_1 = \text{"[1,2] is safe"}$ bernilai benar pada model-model yang dilingkupi garis putus-putus oranye.
> - **Evaluasi Inklusi Himpunan:** Terlihat jelas bahwa ketiga model $KB$ berada sepenuhnya di dalam batas garis $\alpha_1$:
>   $$
>   M(KB) \subseteq M(\alpha_1) \implies KB \models \alpha_1
>   $$
> - **Kesimpulan:** Agen terbukti secara deduktif 100% aman untuk melangkah ke petak $[1,2]$.

#### Analisis Ketidakabsahan Petak [2,2] ($\alpha_2 = \text{"[2,2] is safe"}$)

![[ai-prop-model-checking-invalid-12.png]]

> [!info] 🔍 Analisis Teknis Slide 24: Model Checking Pembuktian Invaliditas $\alpha_2$
> - Kalimat $\alpha_2 = \text{"[2,2] is safe"}$ bernilai benar hanya pada model di mana petak $[2,2]$ tidak memuat jurang (garis putus-putus merah).
> - **Evaluasi Inklusi Himpunan:** Terdapat model $KB$ (yaitu model di mana jurang berada tepat di $[2,2]$) yang **berada di luar** area $M(\alpha_2)$:
>   $$
>   M(KB) \not\subseteq M(\alpha_2) \implies KB \not\models \alpha_2
>   $$
> - **Kesimpulan:** Petak $[2,2]$ **tidak ter-entail aman**. Masih ada kemungkinan nyata bahwa petak $[2,2]$ mematikan, sehingga agen yang rasional dilarang melangkah ke $[2,2]$.

---

### 3.5 Teori Kualitas Inferensi: Soundness dan Completeness

Notasi prosedur inferensi deduktif formal:

$$
KB \vdash_i \alpha
$$

Dibaca: *"Kalimat $\alpha$ dapat diturunkan (*derived*) dari $KB$ menggunakan prosedur inferensi algoritma $i$"*.

![[ai-prop-soundness-completeness-13.png]]

> [!info] 🔍 Analisis Teknis Slide 25: Definisi Soundness dan Completeness
> Dua tolok ukur utama evaluasi algoritma penalaran:
> 1. **Soundness (Kesahihan / Kebenaran Prosedur):**
>    Prosedur $i$ dikatakan *Sound* jika setiap kalimat yang diturunkan oleh algoritma dijamin merupakan konsekuensi logis yang benar:
>    $$
>    \text{Jika } KB \vdash_i \alpha, \quad \text{maka } KB \models \alpha
>    $$
>    *Analogi:* Algoritma pengurutan data (*sorting*) tidak pernah menghasilkan deret yang salah urut (*no false conclusions*).
> 2. **Completeness (Kelengkapan Prosedur):**
>    Prosedur $i$ dikatakan *Complete* jika algoritma mampu membuktikan seluruh kalimat yang secara konsekuensi logis benar:
>    $$
>    \text{Jika } KB \models \alpha, \quad \text{maka } KB \vdash_i \alpha
>    $$
>    *Analogi:* Algoritma pencarian mampu memproses semua jenis input tanpa ada yang dilewati (*no missed truths*).

---

### Kuis Interaktif Subbab 3: Fondasi Logika Formal: Model, Entailment & Teori Inferensi

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-prop-quiz-subbab-03.html]]

---

## 4. Logika Proposisi: Sintaksis, Semantik, Tabel Kebenaran, dan Aksiomatisasi Wumpus

### 4.1 Sintaksis Kalkulus Proposisi dan Lima Perangkai Logika

Logika Proposisi (*Propositional / Boolean Logic*) adalah kalkulus logika paling dasar dengan gramatika formal:
- **Simbol Proposisi:** Huruf kapital seperti $P, Q, R, P_{1,1}, B_{2,1}$ yang merepresentasikan kalimat atomik.
- **Konstanta Logika:** $\text{True}$ dan $\text{False}$.
- **Literal:** Simbol proposisi positif atau ternegasi ($P$ atau $\neg P$).
- **Perangkai Logika (*Connectives*):**
  1. Negasi (NOT): $\neg P$
  2. Konjungsi (AND): $P \land Q$
  3. Disjungsi (OR): $P \lor Q$
  4. Implikasi Material (IF-THEN): $P \implies Q$ ($P$ adalah anteseden/premis, $Q$ adalah konsekuen)
  5. Bikondisional (IFF): $P \iff Q$

---

### 4.2 Semantik Formal dan Aturan Evaluasi Rekursif

Semantik logika proposisi mendefinisikan aturan fungsional untuk menghitung nilai kebenaran dari sembarang kalimat kompleks di bawah model $m$:
- $\neg S$ bernilai True jika dan hanya jika $S$ bernilai False.
- $S_1 \land S_2$ bernilai True jika dan hanya jika $S_1 = \text{True}$ **dan** $S_2 = \text{True}$.
- $S_1 \lor S_2$ bernilai True jika dan hanya jika $S_1 = \text{True}$ **atau** $S_2 = \text{True}$.
- $S_1 \implies S_2$ bernilai True jika dan hanya jika $S_1 = \text{False}$ **atau** $S_2 = \text{True}$ (hanya bernilai False jika $S_1 = \text{True}$ dan $S_2 = \text{False}$).
- $S_1 \iff S_2$ bernilai True jika dan hanya jika kedua kalimat memiliki nilai kebenaran yang sama.

*Contoh Evaluasi Rekursif:*
Diberikan model $m = \{P_{1,2} = \text{False}, P_{2,2} = \text{True}, P_{3,1} = \text{False}\}$.
Evaluasi kalimat:
$$
\neg P_{1,2} \land (P_{2,2} \lor P_{3,1})
$$
1. $\neg P_{1,2} = \neg(\text{False}) = \text{True}$
2. $(P_{2,2} \lor P_{3,1}) = (\text{True} \lor \text{False}) = \text{True}$
3. $\text{True} \land \text{True} = \mathbf{\text{True}}$

---

### 4.3 Tabel Kebenaran Lengkap Perangkai Logika

![[ai-prop-truth-tables-connectives-14.png]]

> [!info] 🔍 Analisis Teknis Slide 29: Tabel Kebenaran Komprehensif
> Tabel kebenaran baku untuk 5 operator logika formal:
> 
> | $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \implies Q$ | $P \iff Q$ |
> | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
> | False | False | True | False | False | **True** | **True** |
> | False | True | True | False | True | **True** | False |
> | True | False | False | False | True | **False** | False |
> | True | True | False | True | True | **True** | **True** |
> 
> *Catatan Kritis Implikasi:* Perhatikan baris 1 dan 2, di mana $P = \text{False}$. Implikasi $P \implies Q$ selalu bernilai True kapan pun premis $P$ salah, terlepas dari apakah konsekuen $Q$ bernilai True atau False.

---

### 4.4 Aksiomatisasi Formal Dunia Wumpus: Observasi dan Hukum Fisika Kausal

![[ai-prop-wumpus-physics-axioms-15.png]]

> [!info] 🔍 Analisis Teknis Slide 30: Aksiomatisasi Proposisi Dunia Wumpus
> Formulasi matematis aturan dunia ke dalam basis pengetahuan agen:
> - **Simbol Variabel Proposisi:**
>   - $P_{i,j}$: Bernilai True jika terdapat lubang (*Pit*) di koordinat $[i, j]$.
>   - $B_{i,j}$: Bernilai True jika terdapat hembusan angin (*Breeze*) di koordinat $[i, j]$.
> - **Aksioma Observasi Fakta:**
>   $$
>   \neg P_{1,1}, \quad \neg B_{1,1}, \quad B_{2,1}
>   $$
> - **Aksioma Hukum Kausalitas Fisika Lingkungan:**
>   $$
>   B_{1,1} \iff (P_{1,2} \lor P_{2,1})
>   $$
>   $$
>   B_{2,1} \iff (P_{1,1} \lor P_{2,2} \lor P_{3,1})
>   $$
>   *Penting:* Penggunaan bikondisional ($\iff$) wajib digunakan alih-alih implikasi satu arah. Jika hanya menggunakan implikasi ($(P_{1,2} \lor P_{2,1}) \implies B_{1,1}$), ketiadaan angin tidak akan mampu membuktikan ketiadaan jurang!

---

### 4.5 Teorema Hukum-Hukum Ekuivalensi Logika Proposisi

![[ai-prop-logical-equivalence-laws-16.png]]

> [!info] 🔍 Analisis Teknis Slide 31: Katalog Hukum-Hukum Ekuivalensi Logika
> Dua kalimat $\alpha$ dan $\beta$ ekuivalen logis ($\alpha \equiv \beta$) jika keduanya memiliki nilai kebenaran identik pada seluruh model ($M(\alpha) = M(\beta)$):
> 1. **Komutatifitas:** $(\alpha \land \beta) \equiv (\beta \land \alpha)$, $(\alpha \lor \beta) \equiv (\beta \lor \alpha)$
> 2. **Asosiatifitas:** $((\alpha \land \beta) \land \gamma) \equiv (\alpha \land (\beta \land \gamma))$
> 3. **Eliminasi Negasi Ganda:** $\neg(\neg \alpha) \equiv \alpha$
> 4. **Kontraposisi:** $(\alpha \implies \beta) \equiv (\neg \beta \implies \neg \alpha)$
> 5. **Eliminasi Implikasi:** $(\alpha \implies \beta) \equiv (\neg \alpha \lor \beta)$
> 6. **Eliminasi Bikondisional:** $(\alpha \iff \beta) \equiv ((\alpha \implies \beta) \land (\beta \implies \alpha))$
> 7. **Hukum De Morgan:** $\neg(\alpha \land \beta) \equiv (\neg \alpha \lor \neg \beta)$, $\neg(\alpha \lor \beta) \equiv (\neg \alpha \land \neg \beta)$
> 8. **Distributifitas:** $\alpha \land (\beta \lor \gamma) \equiv (\alpha \land \beta) \lor (\alpha \land \gamma)$, $\alpha \lor (\beta \land \gamma) \equiv (\alpha \lor \beta) \land (\alpha \lor \gamma)$

---

### Kuis Interaktif Subbab 4: Logika Proposisi: Sintaks, Semantik & Aksiomatisasi Wumpus

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-prop-quiz-subbab-04.html]]

---

## 5. Metode Inferensi Deduktif, Validitas, Teorema Deduksi, dan Batasan Proposisi

### 5.1 Tujuh Aturan Inferensi Deduktif Logika Proposisi

![[ai-prop-seven-inference-rules-17.png]]

> [!info] 🔍 Analisis Teknis Slide 32: Tujuh Aturan Inferensi Deduktif Kanonikal
> Aturan inferensi bertindak sebagai operator transformasi sintaksis yang *sound* (selalu mempertahankan kebenaran):
> 
> 1. **Modus Ponens:**
>    $$
>    \frac{\alpha \implies \beta, \quad \alpha}{\beta}
>    $$
> 2. **And-Elimination:**
>    $$
>    \frac{\alpha_1 \land \alpha_2 \land \dots \land \alpha_n}{\alpha_i}
>    $$
> 3. **And-Introduction:**
>    $$
>    \frac{\alpha_1, \alpha_2, \dots, \alpha_n}{\alpha_1 \land \alpha_2 \land \dots \land \alpha_n}
>    $$
> 4. **Or-Introduction:**
>    $$
>    \frac{\alpha_i}{\alpha_1 \lor \alpha_2 \lor \dots \lor \alpha_n}
>    $$
> 5. **Double-Negation Elimination:**
>    $$
>    \frac{\neg(\neg \alpha)}{\alpha}
>    $$
> 6. **Unit Resolution:**
>    $$
>    \frac{\alpha \lor \beta, \quad \neg \beta}{\alpha}
>    $$
> 7. **Resolution Penuh:**
>    $$
>    \frac{\alpha \lor \beta, \quad \neg \beta \lor \gamma}{\alpha \lor \gamma} \quad \text{atau} \quad \frac{\neg \alpha \implies \beta, \quad \beta \implies \gamma}{\neg \alpha \implies \gamma}
>    $$

---

### 5.2 Validitas, Satisfiability, Teorema Deduksi, dan Teorema Kontradiksi

![[ai-prop-validity-satisfiability-refutation-18.png]]

> [!info] 🔍 Analisis Teknis Slide 34: Teorema Validitas, Keterpuasan, dan Refutasi
> - **Validitas (Tautologi):** Kalimat bernilai True di **seluruh model yang mungkin** (contoh: $\text{True}, A \lor \neg A, A \implies A$).
> - **Teorema Deduksi (*Deduction Theorem*):** Menghubungkan entailment dengan validitas:
>   $$
>   KB \models \alpha \iff (KB \implies \alpha) \text{ adalah valid}
>   $$
> - **Keterpuasan (*Satisfiable*):** Kalimat bernilai True di **setidaknya satu model** (contoh: $A \lor B$).
> - **Ketakterpuasan (*Unsatisfiable / Kontradiksi*):** Kalimat tidak bernilai True di model mana pun (contoh: $A \land \neg A$).
> - **Teorema Pembuktian Kontradiksi (*Proof by Refutation*):** Menghubungkan entailment dengan unsatisfiability:
>   $$
>   KB \models \alpha \iff (KB \land \neg \alpha) \text{ adalah unsatisfiable}
>   $$

---

### 5.3 Taksonomi Metode Pembuktian: Theorem Proving vs Model Checking

![[ai-prop-proof-methods-taxonomy-19.png]]

> [!info] 🔍 Analisis Teknis Slide 35: Taksonomi Dua Pendekatan Pembuktian
> Sistem inferensi deduktif terbagi menjadi dua paradigma utama:
> 
> 1. **Aturan Inferensi (*Theorem Proving*):**
>    - Menghasilkan kalimat baru dari kalimat lama menggunakan aturan derivasi logis yang *sound*.
>    - Pembuktian dipandang sebagai **penelusuran (*search*)** di mana aturan inferensi bertindak sebagai operator transisi.
>    - Membutuhkan konversi kalimat ke dalam bentuk normal (*Conjunctive Normal Form - CNF*).
> 2. **Pemeriksaan Model (*Model Checking*):**
>    - **Enumerasi Tabel Kebenaran (*Truth Table Enumeration*):** Menguji seluruh $2^n$ baris tabel (selalu eksponensial).
>    - **Algoritma DPLL (*Davis-Putnam-Logemann-Loveland*):** Penelusuran *backtracking* cerdas pada CNF dengan heuristik *Unit Propagation* dan *Pure Symbol Elimination*.
>    - **Pencarian Heuristik Stokastik (WalkSAT / Min-Conflicts):** Pencarian lokal di ruang model (cepat dan *sound*, namun *incomplete*).

---

### 5.4 Keterbatasan Ekspresivitas Proposisi dan Fenomena Proliferasi Klausa

![[ai-prop-expressiveness-limitation-proliferation-20.png]]

> [!info] 🔍 Analisis Teknis Slide 36: Analisis Batas Ekspresivitas Logika Proposisi
> Slide di atas menguraikan mengapa logika proposisi tidak memadai untuk sistem cerdas skala besar:
> - **Proliferasi Klausa Ekstrem (*Rapid Proliferation of Clauses*):**
>   Untuk menyatakan hukum fisika pergerakan sederhana: *"Jika agen berada di petak $[x,y]$ pada waktu $t$, menghadap ke kanan, dan bergerak maju, maka agen akan berada di petak $[x+1, y]$ pada waktu $t+1$"*:
>   $$
>   L_{x,y}^t \land \text{FacingRight}^t \land \text{Forward}^t \implies L_{x+1,y}^{t+1}
>   $$
> - Karena logika proposisi tidak memiliki konsep **variabel objek** dan **kuantor** ($\forall, \exists$), aksioma di atas harus ditulis ulang secara eksplisit untuk setiap pasangan koordinat $[x, y]$, setiap arah orientasi, dan setiap satuan waktu $t$.
> - Untuk grid $N \times N$, basis pengetahuan meledak secara kombinatorial ($\mathcal{O}(N^2 \cdot T)$), menjadikannya tidak layak dikelola.
> - **Solusi Paradigma:** Keterbatasan ini menjadi pemicu transisi menuju **First-Order Logic (FOL)** yang mengintegrasikan Objek, Relasi, dan Kuantor.

---

### Kuis Interaktif Subbab 5: Aturan Inferensi Deduktif, Validitas & Metode Pembuktian

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-prop-quiz-subbab-05.html]]

---

## Rangkuman Bab: Logical Agents dan Propositional Logic

### Ringkasan Eksekutif & Karakteristik Kunci
Modul **Kuliah 06** meletakkan fondasi kecerdasan buatan berbasis simbolik formal:
1. **Arsitektur Modular:** KB-Agent memisahkan basis pengetahuan deklaratif (*domain-specific*) dari mesin inferensi logis (*domain-independent*).
2. **Lingkungan Uji Wumpus:** Lingkungan *partially observable* dan *sequential* yang menuntut penalaran hipotesis untuk mendeduksi petak aman dan lokasi bahaya tersembunyi.
3. **Entailment Semantik:** $KB \models \alpha$ menjamin bahwa kebenaran $\alpha$ terimplikasi di setiap kemungkinan dunia yang konsisten dengan $KB$ ($M(KB) \subseteq M(\alpha)$).
4. **Metode Inferensi:** Terbagi menjadi *Theorem Proving* (manipulasi simbolik 7 aturan inferensi) dan *Model Checking* (verifikasi satisfiability via DPLL).
5. **Teorema Refutasi:** Membuktikan $KB \models \alpha$ setara dengan membuktikan bahwa $(KB \land \neg \alpha)$ bernilai kontradiksi (*unsatisfiable*).

### Matriks Komparasi Metode Pembuktian Logika Proposisi

| Dimensi Evaluasi | Truth Table Enumeration | Algoritma DPLL (SAT Solver) | Resolution Theorem Prover |
| :--- | :--- | :--- | :--- |
| **Pendekatan Dasar** | Model Checking Eksplisit | Model Checking Backtracking | Theorem Proving Simbolik |
| **Format Input** | Kalimat proposisi bebas | Conjunctive Normal Form (CNF) | Conjunctive Normal Form (CNF) |
| **Kompleksitas Waktu** | $\mathcal{O}(2^n)$ deterministik | Eksponensial terburuk, rata-rata cepat | Eksponensial terburuk |
| **Kompleksitas Memori** | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ via depth-first search | $\mathcal{O}(2^n)$ (pembengkakan klausa) |
| **Sifat Inferensi** | Sound & Complete | Sound & Complete | Sound & Complete (Refutation-complete) |
| **Heuristik Kunci** | Tidak ada (uji buta seluruh baris) | *Unit Propagation* & *Pure Symbol* | Pemilihan pasangan klausa resolvent |

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik bab ini. Tuliskan analisis Anda di lembar interaktif berikut lalu bandingkan dengan rubrik penilaian resmi:

![[ai-prop-quiz-essay-akhir-bab.html]]

---

### 📝 Bedah Soal Esai 1 (Latihan Asisten / Kata bg steven): Inferensi Petak [2,2] dari Hembusan Angin di [2,1] dan Analisis Ketidakpastian

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan Basis Pengetahuan ($\text{KB}$) lokal agen pada Dunia Wumpus saat berada di sel $[2,1]$:
$$\begin{aligned}
\alpha_1 &: B_{2,1} \iff (P_{1,1} \lor P_{2,2} \lor P_{3,1}) && \text{(Aksioma hembusan angin di [2,1])} \\
\alpha_2 &: B_{2,1} && \text{(Observasi: ada hembusan angin di [2,1])} \\
\alpha_3 &: \neg P_{1,1} && \text{(Fakta: petak awal [1,1] tidak memiliki pit)} \\
\alpha_4 &: \neg P_{3,1} && \text{(Fakta observasi: petak [3,1] tidak memiliki pit)} \\
\alpha_5 &: S_{2,1} \iff (W_{1,1} \lor W_{2,2} \lor W_{3,1}) && \text{(Aksioma bau busuk di [2,1])} \\
\alpha_6 &: \neg S_{2,1} && \text{(Observasi: tidak ada bau busuk di [2,1])}
\end{aligned}$$

**Pertanyaan Soal:**
1. Buktikan apa yang dapat disimpulkan tentang sel $[2,2]$!
2. Apakah sel $[2,2]$ aman untuk dikunjungi oleh agen?
3. Jika fakta $\neg P_{3,1}$ dihapus dari $\text{KB}$, apakah keberadaan pit di $[2,2]$ ($P_{2,2}$) masih pasti benar? Jelaskan secara analitis menggunakan teori model!

---

#### 2. Pembuktian Formal Langkah demi Langkah

##### A. Pembuktian Keberadaan Pit di Petak [2,2] ($P_{2,2}$):
1. Dari aksioma $\alpha_1$: $B_{2,1} \iff (P_{1,1} \lor P_{2,2} \lor P_{3,1})$.
2. Terapkan aturan **Eliminasi Bi-kondisional (*Biconditional Elimination*)**:
   $$(B_{2,1} \implies (P_{1,1} \lor P_{2,2} \lor P_{3,1})) \land ((P_{1,1} \lor P_{2,2} \lor P_{3,1}) \implies B_{2,1})$$
3. Terapkan **Eliminasi Konjungsi (*And-Elimination*)** untuk mengambil implikasi maju:
   $$B_{2,1} \implies (P_{1,1} \lor P_{2,2} \lor P_{3,1})$$
4. Diketahui premis observasi $\alpha_2$: $B_{2,1}$.
5. Terapkan aturan **Modus Ponens** pada langkah (3) dan langkah (4):
   $$P_{1,1} \lor P_{2,2} \lor P_{3,1}$$
   *(Artinya: Terdapat pit di [1,1], [2,2], atau [3,1]).*
6. Diketahui premis $\alpha_3$: $\neg P_{1,1}$.
7. Terapkan aturan **Silogisme Disjungtif (*Disjunctive Syllogism*)** pada langkah (5) dan (6):
   $$P_{2,2} \lor P_{3,1}$$
8. Diketahui premis $\alpha_4$: $\neg P_{3,1}$.
9. Terapkan aturan **Silogisme Disjungtif (*Disjunctive Syllogism*)** pada langkah (7) dan (8):
   $$\mathbf{P_{2,2} \quad \text{(Terbukti secara deduktif bahwa terdapat PIT di petak [2,2]!)}}$$

##### B. Pembuktian Ketiadaan Wumpus di Petak [2,2] ($\neg W_{2,2}$):
10. Dari aksioma $\alpha_5$: $S_{2,1} \iff (W_{1,1} \lor W_{2,2} \lor W_{3,1})$.
11. Terapkan aturan **Eliminasi Bi-kondisional** dan **Eliminasi Konjungsi**:
    $$(W_{1,1} \lor W_{2,2} \lor W_{3,1}) \implies S_{2,1}$$
12. Diketahui premis observasi $\alpha_6$: $\neg S_{2,1}$.
13. Terapkan aturan **Modus Tollens** pada langkah (11) dan (12):
    $$\neg (W_{1,1} \lor W_{2,2} \lor W_{3,1})$$
14. Terapkan **Hukum De Morgan**:
    $$\neg W_{1,1} \land \neg W_{2,2} \land \neg W_{3,1}$$
15. Terapkan **Eliminasi Konjungsi**:
    $$\mathbf{\neg W_{2,2} \quad \text{(Terbukti bahwa TIDAK ADA Wumpus di petak [2,2])}}$$

##### C. Evaluasi Keamanan Petak [2,2]:
Berdasarkan aturan formal Dunia Wumpus, sebuah petak $[x, y]$ dikatakan aman ($OK_{x,y}$) jika dan hanya jika bebas dari pit dan bebas dari Wumpus:
$$OK_{2,2} \iff \neg P_{2,2} \land \neg W_{2,2}$$
* Dari hasil pembuktian: $P_{2,2} = \text{True} \implies \neg P_{2,2} = \text{False}$.
* Maka $OK_{2,2} \equiv \text{False} \land \text{True} \equiv \mathbf{False}$.
* **Kesimpulan:** Sel $[2,2]$ **TIDAK AMAN (SANGAT BERBAHAYA / DEADLY)**. Agen akan langsung mati jika melangkah ke petak $[2,2]$ karena jatuh ke dalam jurang (*pit*).

---

#### 3. Analisis Variasi: Jika Fakta $\neg P_{3,1}$ Dihapus dari Basis Pengetahuan

Pertanyaan: *\"Jika fakta $\neg P_{3,1}$ dihapus, apakah $P_{2,2}$ masih pasti benar?\"*

> **JAWABAN: TIDAK LAGI PASTI BENAR! ($\text{KB}' \not\models P_{2,2}$)**

##### Penjelasan Formal Berdasarkan Teori Model (*Model Checking*):
1. **Basis Pengetahuan Baru ($\text{KB}'$):**
   Tanpa fakta $\neg P_{3,1}$, proses deduksi hanya mampu berjalan hingga langkah (7):
   $$\mathbf{P_{2,2} \lor P_{3,1}}$$
   *(Hanya terbukti bahwa lubang berada di [2,2] ATAU di [3,1]).*
2. **Definisi Entailment:**
   $\text{KB}' \models P_{2,2}$ jika dan hanya jika $P_{2,2}$ bernilai True di **seluruh model** yang memuaskan $\text{KB}'$ ($M(\text{KB}') \subseteq M(P_{2,2})$).
3. **Penyusunan Ruang Model (Model Enumeration):**

| Model | $P_{2,2}$ | $P_{3,1}$ | Evaluasi $\text{KB}' = (P_{2,2} \lor P_{3,1})$ | Status Memuaskan $\text{KB}'$? | Nilai $P_{2,2}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $m_1$ | **True** | True | $\text{True} \lor \text{True} = \text{True}$ | ✅ Memuaskan $\text{KB}'$ | True |
| $m_2$ | **True** | False | $\text{True} \lor \text{False} = \text{True}$ | ✅ Memuaskan $\text{KB}'$ | True |
| **$m_3$** | ❌ **False** | **True** | $\text{False} \lor \text{True} = \text{True}$ | ✅ **Memuaskan $\text{KB}'$** | ❌ **FALSE (Counterexample!)** |
| $m_4$ | False | False | $\text{False} \lor \text{False} = \text{False}$ | ❌ Tidak memuaskan $\text{KB}'$ | - |

4. **Identifikasi Model Penyangkal (*Counterexample Model* $m_3$):**
   * Pada model $m_3$, pit berada di $[3,1]$ ($P_{3,1} = \text{True}$) dan **petak $[2,2]$ sama sekali tidak memiliki pit** ($P_{2,2} = \text{False}$).
   * Model ini sepenuhnya memvalidasi hembusan angin di $[2,1]$, karena hembusan angin tersebut bisa jadi bersumber dari jurang di petak $[3,1]$.
   * Karena terdapat model sah $m_3 \in M(\text{KB}')$ di mana $P_{2,2}$ bernilai False, maka:
     $$\mathbf{\text{KB}' \not\models P_{2,2}}$$
   * Kesimpulan: Agen berada dalam kondisi **ambiguitas (ketidakpastian)** dan tidak dapat memastikan apakah pit berada di $[2,2]$ atau di $[3,1]$.

---

### 📝 Bedah Soal Esai 2 (Tugas Pertemuan 6): Pembuktian Deduktif Lengkap Petak [2,2] Aman Menggunakan Ekuivalensi Logika dan Aturan Inferensi

![[ai-wumpus-grid-inference-safe22.png]]
*Gambar 6.14: Transformasi Pengetahuan Dunia Wumpus - Dari Kondisi Awal Ambigu Menjadi Pembuktian Deduktif Petak [2,2] Aman, Lokalisasi Wumpus di [3,1], dan Pit di [1,3].*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan skenario eksplorasi agen pada Dunia Wumpus (merujuk pada *AIMA Stuart Russell Figure 7.3 & 7.4*):
* **Skenario Eksplorasi:**
  1. Agen mulai di sel $[1,1]$: petak awal aman, tidak ada persepsi sensor ($\neg B_{1,1}, \neg S_{1,1}$).
  2. Agen melangkah ke sel $[2,1]$: sensor mendeteksi hembusan angin ($B_{2,1}$), namun tidak ada bau busuk ($\neg S_{2,1}$). Agen kembali ke $[1,1]$.
  3. Agen melangkah ke sel $[1,2]$: sensor mendeteksi bau busuk ($S_{1,2}$), namun tidak ada hembusan angin ($\neg B_{1,2}$).
* **Kondisi Awal (Gambar Kiri):**
  * Petak $[2,2]$ dan $[1,3]$ dicurigai memuat pit ($P?$).
  * Petak $[2,2]$ dan $[3,1]$ dicurigai memuat wumpus ($W?$).

**Pertanyaan Soal:**
Gunakan hukum ekuivalensi logika dan aturan inferensi formal untuk memperoleh $\text{KB}$ baru yang membuktikan bahwa petak $[2,2]$ **AMAN** ($OK_{2,2}$). Bandingkan kondisi awal dan hasil inferensi pada gambar!

---

#### 2. Pembuktian Formal Lengkap Langkah demi Langkah

##### Langkah A — Buktikan $\neg P_{2,2}$ (Tidak Ada Pit di Petak [2,2]):
1. **Premis Observasi di $[1,2]$:** $\neg B_{1,2}$ (Tidak ada hembusan angin di sel $[1,2]$).
2. **Aksioma Fisika Angin di $[1,2]$:**
   $$B_{1,2} \iff (P_{1,1} \lor P_{2,2} \lor P_{1,3})$$
3. **Eliminasi Bi-kondisional (*Biconditional Elimination*):**
   $$(B_{1,2} \implies (P_{1,1} \lor P_{2,2} \lor P_{1,3})) \land ((P_{1,1} \lor P_{2,2} \lor P_{1,3}) \implies B_{1,2})$$
4. **Eliminasi Konjungsi (*And-Elimination*):**
   $$(P_{1,1} \lor P_{2,2} \lor P_{1,3}) \implies B_{1,2}$$
5. **Penerapan Modus Tollens antara (4) dan (1) ($\neg B_{1,2}$):**
   $$\neg (P_{1,1} \lor P_{2,2} \lor P_{1,3})$$
6. **Penerapan Hukum De Morgan:**
   $$\neg P_{1,1} \land \neg P_{2,2} \land \neg P_{1,3}$$
7. **Eliminasi Konjungsi (*And-Elimination*):**
   $$\mathbf{\neg P_{2,2} \quad \text{(Terbukti secara deduktif bahwa TIDAK ADA pit di [2,2]!)}}$$

---

##### Langkah B — Buktikan $\neg W_{2,2}$ (Tidak Ada Wumpus di Petak [2,2]):
8. **Premis Observasi di $[2,1]$:** $\neg S_{2,1}$ (Tidak ada bau busuk di sel $[2,1]$).
9. **Aksioma Fisika Bau di $[2,1]$:**
   $$S_{2,1} \iff (W_{1,1} \lor W_{2,2} \lor W_{3,1})$$
10. **Eliminasi Bi-kondisional dan Eliminasi Konjungsi:**
    $$(W_{1,1} \lor W_{2,2} \lor W_{3,1}) \implies S_{2,1}$$
11. **Penerapan Modus Tollens antara (10) dan (8) ($\neg S_{2,1}$):**
    $$\neg (W_{1,1} \lor W_{2,2} \lor W_{3,1})$$
12. **Penerapan Hukum De Morgan:**
    $$\neg W_{1,1} \land \neg W_{2,2} \land \neg W_{3,1}$$
13. **Eliminasi Konjungsi (*And-Elimination*):**
    $$\mathbf{\neg W_{2,2} \quad \text{(Terbukti secara deduktif bahwa TIDAK ADA wumpus di [2,2]!)}}$$

---

##### Langkah C — Penarikan Kesimpulan Keamanan Petak $[2,2]$ ($OK_{2,2}$):
14. Terapkan aturan **Pengenalan Konjungsi (*And-Introduction*)** pada langkah (7) dan (13):
    $$\neg P_{2,2} \land \neg W_{2,2}$$
15. Definisi formal petak aman adalah:
    $$OK_{2,2} \iff (\neg P_{2,2} \land \neg W_{2,2})$$
16. Melalui *Biconditional Elimination* dan *Modus Ponens*, diperoleh:
    $$\mathbf{OK_{2,2} \quad \text{(Petak [2,2] TERBUKTI AMAN dan ditambahkan ke KB!)}}$$

---

#### 3. Bonus Deduksi: Menemukan Lokasi Pasti Monster Wumpus dan Jurang Pit

Selain membuktikan bahwa $[2,2]$ aman, kombinasi pengetahuan ini memungkinkan agen melokalisasi musuh secara eksak melalui aturan **Unit Resolution**:

##### A. Lokalisasi Pasti Monster Wumpus di Petak [3,1]:
1. Di sel $[2,1]$ terdeteksi bau busuk: $S_{2,1}$.
2. Aksioma fisika: $S_{2,1} \implies (W_{1,1} \lor W_{2,2} \lor W_{3,1})$.
3. Melalui *Modus Ponens*: $W_{1,1} \lor W_{2,2} \lor W_{3,1}$.
4. Diketahui fakta bahwa sel awal aman: $\neg W_{1,1}$.
5. Dari Langkah B terbukti bahwa $[2,2]$ bebas wumpus: $\neg W_{2,2}$.
6. Terapkan aturan **Unit Resolution / Disjunctive Syllogism**:
   $$(W_{1,1} \lor W_{2,2} \lor W_{3,1}) \land \neg W_{1,1} \land \neg W_{2,2} \implies \mathbf{W_{3,1}}$$
   $$\mathbf{\text{WUMPUS PASTI BERADA DI PETAK [3,1]!}}$$

##### B. Lokalisasi Pasti Jurang Pit di Petak [1,3]:
7. Di sel $[1,2]$ terdeteksi hembusan angin: $B_{1,2}$.
8. Aksioma fisika: $B_{1,2} \implies (P_{1,1} \lor P_{2,2} \lor P_{1,3})$.
9. Melalui *Modus Ponens*: $P_{1,1} \lor P_{2,2} \lor P_{1,3}$.
10. Diketahui sel awal aman: $\neg P_{1,1}$.
11. Dari Langkah A terbukti bahwa $[2,2]$ bebas pit: $\neg P_{2,2}$.
12. Terapkan aturan **Unit Resolution / Disjunctive Syllogism**:
    $$(P_{1,1} \lor P_{2,2} \lor P_{1,3}) \land \neg P_{1,1} \land \neg P_{2,2} \implies \mathbf{P_{1,3}}$$
    $$\mathbf{\text{PIT PASTI BERADA DI PETAK [1,3]!}}$$

---

#### 4. Perbandingan Kondisi Awal vs Hasil Akhir Inferensi

| Parameter Kondisi | Kondisi Awal (Gambar Kiri) | Hasil Akhir Inferensi (Gambar Kanan) |
| :--- | :--- | :--- |
| **Status Petak [2,2]** | Ambigu ($P?$ dan $W?$) | **Terbukti Aman ($OK_{2,2}$)** |
| **Status Petak [3,1]** | Belum diketahui pasti | **Terbukti terdapat Wumpus ($W_{3,1}$)** |
| **Status Petak [1,3]** | Ambigu ($P?$) | **Terbukti terdapat Pit ($P_{1,3}$)** |
| **Rencana Aksi Agen** | Terjebak, tidak berani melangkah | Agen dapat dengan aman melangkah ke $[2,2]$ |

---

#### 5. Tabel Referensi Hukum Ekuivalensi Logika Proposisi yang Digunakan

| Nama Hukum Logika | Notasi Formal Ekuivalensi | Fungsi dalam Pembuktian Wumpus |
| :--- | :--- | :--- |
| **Biconditional Elimination** | $(\alpha \iff \beta) \equiv (\alpha \implies \beta) \land (\beta \implies \alpha)$ | Memecah definisi fisik dua arah menjadi implikasi satu arah |
| **Implication Elimination** | $(\alpha \implies \beta) \equiv (\neg \alpha \lor \beta)$ | Mengonversi bentuk implikasi menjadi klausa disjungtif |
| **Contraposition** | $(\alpha \implies \beta) \equiv (\neg \beta \implies \neg \alpha)$ | Menghubungkan ketiadaan sensor dengan ketiadaan bahaya |
| **De Morgan's Laws** | $\neg(\alpha \lor \beta) \equiv (\neg \alpha \land \neg \beta)$ | Mendistribusikan negasi ke dalam disjungsi bahaya |
| **Double-Negation Elimination** | $\neg(\neg \alpha) \equiv \alpha$ | Menyederhanakan tanda negasi ganda |
| **Distributivity** | $\alpha \land (\beta \lor \gamma) \equiv (\alpha \land \beta) \lor (\alpha \land \gamma)$ | Menguraikan relasi kompleks antar petak |

---

### 📝 Bedah Soal Esai 3 (Latihan UTS): Penalaran Logika Proposisi Terintegrasi (Terjemahan, Fallacy, Wumpus [1,1], dan Variasi Ambiguitas)

![[ai-logika-proposisi-wumpus-inferensi.png]]
*Gambar 6.13: Soal Latihan Esai UTS - Penerjemahan Logika Proposisi, Aturan Inferensi, Deduksi Dunia Wumpus, dan Analisis Model Entailment.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan empat bagian soal analisis logika formal dan penalaran agen pada Dunia Wumpus:
* **A. Terjemahan:**  
  Didefinisikan $R = \text{hujan}$ dan $J = \text{jalan basah}$. Tuliskan *"Jika hujan maka jalan basah"* dan *"Jalan basah hanya jika hujan"*. Apakah kedua kalimat sama?
* **B. Inferensi:**  
  Dari $R \implies J$ dan $J$, apakah $R$ dapat disimpulkan? Berikan *counterexample*. Dari $R \implies J$ dan $\neg J$, apa yang dapat disimpulkan?
* **C. Wumpus:**  
  Di sel $[1,1]$, tetangga hanya $[1,2]$ dan $[2,1]$. Basis Pengetahuan ($\text{KB}$):
  $$\begin{aligned}
  B_{1,1} &\iff (P_{1,2} \lor P_{2,1}) \\
  S_{1,1} &\iff (W_{1,2} \lor W_{2,1}) \\
  \neg B_{1,1} & \\
  \neg S_{1,1} &
  \end{aligned}$$
  *(dengan $B=\text{breeze}, S=\text{stench}, P=\text{pit}, W=\text{wumpus}$)*. Buktikan sel $[1,2]$ dan $[2,1]$ aman dari *pit* dan *wumpus* dengan langkah inferensi formal!
* **D. Variasi:**  
  Jika hanya diketahui $B_{1,1}$ (tanpa $\neg B_{1,1}$), bolehkah menyimpulkan $P_{1,2}$? Jelaskan!

---

#### 2. Pembahasan Bagian A: Penerjemahan Bahasa Alami ke Logika Proposisi

##### 1. Penerjemahan Masing-Masing Kalimat:
* **Kalimat 1:** *"Jika hujan maka jalan basah"*
  * Kalimat ini memiliki struktur standar implikasi: *"Jika P maka Q"* ($P \implies Q$).
  * Notasi Logika Proposisi:
    $$\mathbf{R \implies J}$$
  * *Makna Semantik:* Hujan ($R$) merupakan **syarat cukup (*sufficient condition*)** bagi jalan menjadi basah ($J$). Jika hujan terjadi, dipastikan jalan basah.

* **Kalimat 2:** *"Jalan basah hanya jika hujan"*
  * Dalam logika proposisi dan semantik bahasa formal, frasa *"P hanya jika Q"* (*P only if Q*) bermakna bahwa $Q$ adalah **syarat perlu (*necessary condition*)** bagi $P$. Artinya, $P$ tidak mungkin terjadi tanpa kehadiran $Q$ ($\neg Q \implies \neg P$).
  * Berdasarkan hukum kontraposisi, $(\neg Q \implies \neg P) \equiv (P \implies Q)$.
  * Di sini, $P = \text{jalan basah } (J)$ dan $Q = \text{hujan } (R)$, sehingga diterjemahkan menjadi:
    $$\mathbf{J \implies R}$$
  * *Makna Semantik:* Jalanan hanya bisa basah apabila hujan turun; tidak ada penyebab lain yang diizinkan membasahi jalan selain hujan.

---

##### 2. Apakah Kedua Kalimat Bernilai Sama?
> **JAWABAN: TIDAK SAMA!**  
> Kalimat $R \implies J$ **tidak ekuivalen secara logis** dengan kalimat $J \implies R$. Kalimat kedua adalah **konvers (*converse*)** dari kalimat pertama.

##### Pembuktian Tabel Kebenaran Lengkap:

| $R$ (Hujan) | $J$ (Jalan Basah) | Kalimat 1: $R \implies J$<br/>*(Jika hujan maka jalan basah)* | Kalimat 2: $J \implies R$<br/>*(Jalan basah hanya jika hujan)* | Status Kesamaan |
| :---: | :---: | :---: | :---: | :---: |
| **True** | **True** | **True** | **True** | ✅ Sama |
| **True** | **False** | ❌ **False** | **True** | ⚠️ **BERBEDA** |
| **False** | **True** | **True** | ❌ **False** | ⚠️ **BERBEDA** |
| **False** | **False** | **True** | **True** | ✅ Sama |

##### Analisis Baris Perbedaan:
1. **Kasus $R = \text{False}$ dan $J = \text{True}$ (Tidak hujan, tetapi jalan basah):**
   * *Contoh Dunia Nyata:* Petugas pemadam kebakaran menyemprot aspal, atau ada warga mencuci mobil di depan rumah.
   * Kalimat 1 ($R \implies J$) bernilai **True** (karena anteseden salah, implikasi bernilai benar secara vakum).
   * Kalimat 2 ($J \implies R$) bernilai **False** (melanggar klausul *"hanya jika hujan"* karena jalan basah tanpa ada hujan).
2. **Kasus $R = \text{True}$ dan $J = \text{False}$ (Hujan turun, tetapi jalan tidak basah):**
   * *Contoh Dunia Nyata:* Jalan terlindungi atap kanopi/terpal raksasa sehingga air hujan tidak menyentuh aspal.
   * Kalimat 1 ($R \implies J$) bernilai **False**.
   * Kalimat 2 ($J \implies R$) bernilai **True**.

> **Kesimpulan Konseptual:** Kedua kalimat baru akan bernilai sama jika digabungkan menjadi kalimat bi-kondisional (ekuivalensi logis):
> $$(R \implies J) \land (J \implies R) \iff (R \iff J)$$
> Yang berbunyi: *"Hujan jika dan hanya jika jalan basah"*.

---

#### 3. Pembahasan Bagian B: Analisis Aturan Inferensi dan Kesesatan Logika

##### Kasus 1: Dari $R \implies J$ dan $J$, Apakah $R$ Dapat Disimpulkan?
> **JAWABAN: TIDAK DAPAT DISIMPULKAN!**

* **Analisis Teoretis:**
  * Penarikan kesimpulan tersebut merupakan bentuk kesesatan logika formal (*logical fallacy*) yang dinamakan **Affirming the Consequent** (Menegaskan Konsekuens).
  * Aturan inferensi yang valid adalah *Modus Ponens*, yaitu dari $P \implies Q$ dan $P$, dapat disimpulkan $Q$. Menarik kesimpulan sebaliknya dari $Q$ ke $P$ adalah penarikan kesimpulan yang tidak absah (*invalid/unsound*).
* **Counterexample (Contoh Penyangkal Konkret):**
  * Misalkan situasi dunia nyata: Hari itu cuaca panas terik tanpa awan sama sekali, sehingga **$R = \text{False}$** (Tidak hujan).
  * Namun, truk tangki air penyiram taman kota baru saja membasahi seluruh aspal jalan, sehingga **$J = \text{True}$** (Jalan basah).
  * Mari kita uji nilai kebenaran premis-premisnya:
    1. Premis 1 ($R \implies J$): $\text{False} \implies \text{True}$ bernilai **True** (Premis 1 terpenuhi).
    2. Premis 2 ($J$): $\text{True}$ (Premis 2 terpenuhi).
  * Kedua premis bernilai **BENAR**, namun fakta $R$ (Hujan) bernilai **SALAH**.
  * Karena terdapat suatu model dunia di mana seluruh premis bernilai Benar tetapi kesimpulan bernilai Salah, maka $R$ **tidak dapat disimpulkan secara sah (*not entailed*)**.

---

##### Kasus 2: Dari $R \implies J$ dan $\neg J$, Apa yang Dapat Disimpulkan?
> **JAWABAN: DAPAT DISIMPULKAN $\mathbf{\neg R}$ (TIDAK HUJAN).**

* **Nama Aturan Inferensi Formal:**
  **Modus Tollens** (*Denying the Consequent* / Penolakan Konsekuens).
  $$\frac{\alpha \implies \beta, \quad \neg \beta}{\neg \alpha}$$
* **Langkah Pembuktian Formal (Deductive Proof):**
  1. **Premis 1:** $R \implies J$
  2. **Premis 2:** $\neg J$
  3. **Hukum Kontraposisi (*Contrapositive Law*):**
     $$(R \implies J) \equiv (\neg J \implies \neg R)$$
  4. **Penerapan Modus Ponens antara (3) dan (2):**
     Dari $(\neg J \implies \neg R)$ dan fakta $\neg J$, kita secara deduktif memperoleh:
     $$\mathbf{\neg R \quad \text{(Terbukti bahwa hari tidak hujan)}}$$

---

#### 4. Pembahasan Bagian C: Pembuktian Deduktif Keamanan Petak Dunia Wumpus

##### Formulasi Formal Basis Pengetahuan ($\text{KB}$):
Agen berada di sel $[1,1]$ dengan dua sel tetangga langsung: $[1,2]$ dan $[2,1]$.
Basis Pengetahuan awal memuat:
1. $\alpha_1: \quad B_{1,1} \iff (P_{1,2} \lor P_{2,1})$ *(Hukum fisika hembusan angin di [1,1])*
2. $\alpha_2: \quad S_{1,1} \iff (W_{1,2} \lor W_{2,1})$ *(Hukum fisika bau busuk di [1,1])*
3. $\alpha_3: \quad \neg B_{1,1}$ *(Persepsi sensor agen: Tidak ada hembusan angin di [1,1])*
4. $\alpha_4: \quad \neg S_{1,1}$ *(Persepsi sensor agen: Tidak ada bau busuk di [1,1])*

##### Tujuan Pembuktian:
Buktikan bahwa sel $[1,2]$ dan $[2,1]$ aman (*Safe* / $OK$) dari pit maupun wumpus:
$$\text{KB} \vdash \neg P_{1,2} \land \neg P_{2,1} \quad \text{dan} \quad \text{KB} \vdash \neg W_{1,2} \land \neg W_{2,1}$$

---

##### Langkah-demi-Langkah Pembuktian Deduksi Aljabar (Theorem Proving):

###### Pembuktian Bebas dari Pit (Bebas Jurang):
1. Dari $\alpha_1$: $B_{1,1} \iff (P_{1,2} \lor P_{2,1})$
2. Terapkan aturan **Eliminasi Bi-kondisional (*Biconditional Elimination*)**:
   $$(B_{1,1} \implies (P_{1,2} \lor P_{2,1})) \land ((P_{1,2} \lor P_{2,1}) \implies B_{1,1})$$
3. Terapkan aturan **Eliminasi Konjungsi (*And-Elimination*)** untuk mengambil implikasi balik:
   $$(P_{1,2} \lor P_{2,1}) \implies B_{1,1}$$
4. Diketahui premis observasi $\alpha_3$: $\neg B_{1,1}$.
5. Terapkan aturan **Modus Tollens** pada langkah (3) dan langkah (4):
   $$\neg (P_{1,2} \lor P_{2,1})$$
6. Terapkan **Hukum De Morgan**:
   $$\neg (P_{1,2} \lor P_{2,1}) \equiv (\neg P_{1,2} \land \neg P_{2,1})$$
7. Terapkan **Eliminasi Konjungsi** pada langkah (6):
   * $\mathbf{\neg P_{1,2}}$ *(Sel [1,2] terbukti TIDAK memiliki pit!)*
   * $\mathbf{\neg P_{2,1}}$ *(Sel [2,1] terbukti TIDAK memiliki pit!)*

###### Pembuktian Bebas dari Wumpus (Bebas Monster):
8. Dari $\alpha_2$: $S_{1,1} \iff (W_{1,2} \lor W_{2,1})$
9. Terapkan aturan **Eliminasi Bi-kondisional**:
   $$(S_{1,1} \implies (W_{1,2} \lor W_{2,1})) \land ((W_{1,2} \lor W_{2,1}) \implies S_{1,1})$$
10. Terapkan aturan **Eliminasi Konjungsi**:
    $$(W_{1,2} \lor W_{2,1}) \implies S_{1,1}$$
11. Diketahui premis observasi $\alpha_4$: $\neg S_{1,1}$.
12. Terapkan aturan **Modus Tollens** pada langkah (10) dan langkah (11):
    $$\neg (W_{1,2} \lor W_{2,1})$$
13. Terapkan **Hukum De Morgan**:
    $$\neg (W_{1,2} \lor W_{2,1}) \equiv (\neg W_{1,2} \land \neg W_{2,1})$$
14. Terapkan **Eliminasi Konjungsi** pada langkah (13):
    * $\mathbf{\neg W_{1,2}}$ *(Sel [1,2] terbukti TIDAK ada wumpus!)*
    * $\mathbf{\neg W_{2,1}}$ *(Sel [2,1] terbukti TIDAK ada wumpus!)*

---

##### Kesimpulan Keamanan Petak (*Petak Aman / OK*):
Berdasarkan aksioma keamanan Dunia Wumpus, suatu sel $[x, y]$ dikatakan aman ($OK_{x,y}$) jika sel tersebut tidak memuat pit dan tidak memuat wumpus:
$$OK_{x,y} \iff \neg P_{x,y} \land \neg W_{x,y}$$
* Untuk sel $[1,2]$:
  $$\neg P_{1,2} \land \neg W_{1,2} \implies \mathbf{OK_{1,2} \quad \text{(Petak [1,2] AMAN!)}}$$
* Untuk sel $[2,1]$:
  $$\neg P_{2,1} \land \neg W_{2,1} \implies \mathbf{OK_{2,1} \quad \text{(Petak [2,1] AMAN!)}}$$
Agen dapat dengan aman melangkah ke petak $[1,2]$ maupun $[2,1]$ tanpa risiko bahaya apa pun. **Q.E.D.**

```mermaid
flowchart TD
    subgraph S11["Observasi Sensor di [1,1]"]
        B["¬B11 (Tidak ada angin)"]
        S["¬S11 (Tidak ada bau)"]
    end

    subgraph DedP["Deduksi Lubang (Pit)"]
        B --> P1["Modus Tollens + De Morgan"]
        P1 --> P2["¬P12 ∧ ¬P21"]
    end

    subgraph DedW["Deduksi Wumpus"]
        S --> W1["Modus Tollens + De Morgan"]
        W1 --> W2["¬W12 ∧ ¬W21"]
    end

    P2 & W2 --> Safe12["<b>Petak [1,2] AMAN (OK)</b>"]
    P2 & W2 --> Safe21["<b>Petak [2,1] AMAN (OK)</b>"]

    classDef ok fill:#d4edda,stroke:#28a745,stroke-width:2px;
    classDef obs fill:#e2e3e5,stroke:#383d41,stroke-width:2px;
    class Safe12,Safe21 ok;
    class B,S obs;
```

---

#### 5. Pembahasan Bagian D: Analisis Variasi $B_{1,1}$ Positif

Pertanyaan: *\"Jika hanya diketahui $B_{1,1}$ (tanpa $\neg B_{1,1}$), bolehkah menyimpulkan $P_{1,2}$? Jelaskan!\"*

##### Jawaban Tegas:
> **TIDAK BOLEH! ($\text{KB} \not\models P_{1,2}$)**

---

##### Penjelasan Matematis dan Analisis Teori Model (*Model Checking*):

1. **Kalimat yang Dimiliki Basis Pengetahuan ($\text{KB}$):**
   * Aksioma: $B_{1,1} \iff (P_{1,2} \lor P_{2,1})$
   * Persepsi: $B_{1,1}$ (Ada hembusan angin di petak [1,1])

2. **Hasil Inferensi Deduktif yang Sah (Modus Ponens):**
   Melalui eliminasi bi-kondisional dan *Modus Ponens*, satu-satunya fakta yang dapat ditarik dari $\text{KB}$ adalah kalimat disjungsi:
   $$\mathbf{P_{1,2} \lor P_{2,1}}$$
   *(Artinya: Terdapat pit di petak [1,2], ATAU di petak [2,1], ATAU di kedua petak tersebut).*

3. **Pengujian Definisi Formal Entailment ($\text{KB} \models \alpha$):**
   Berdasarkan teori model formal:
   $$\text{KB} \models P_{1,2} \iff M(\text{KB}) \subseteq M(P_{1,2})$$
   Artinya, kesimpulan $P_{1,2}$ hanya sah jika $P_{1,2}$ bernilai **True pada SELURUH model yang memuaskan KB**.

4. **Tabel Enumerasi Ruang Model (Model Checking):**

| Model | $P_{1,2}$ (Pit di [1,2]) | $P_{2,1}$ (Pit di [2,1]) | Evaluasi $\text{KB} = (P_{1,2} \lor P_{2,1})$ | Apakah Model Memuaskan KB? ($m \in M(\text{KB})$) | Nilai $P_{1,2}$ pada Model |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$m_1$** | **True** | **True** | $\text{True} \lor \text{True} = \text{True}$ | ✅ Memuaskan KB | **True** |
| **$m_2$** | **True** | **False** | $\text{True} \lor \text{False} = \text{True}$ | ✅ Memuaskan KB | **True** |
| **$m_3$** | ❌ **False** | **True** | $\text{False} \lor \text{True} = \text{True}$ | ✅ **Memuaskan KB** | ❌ **FALSE (Counterexample!)** |
| **$m_4$** | **False** | **False** | $\text{False} \lor \text{False} = \text{False}$ | ❌ Tidak memuaskan KB | - |

5. **Identifikasi Model Penyangkal (*Counterexample Model* $m_3$):**
   * Perhatikan model **$m_3$**: Pada model ini, pit berada di petak $[2,1]$ ($P_{2,1} = \text{True}$) dan **TIDAK ADA pit di petak $[1,2]$** ($P_{1,2} = \text{False}$).
   * Model $m_3$ ini sepenuhnya konsisten dengan persepsi hembusan angin $B_{1,1}$, karena keberadaan pit di $[2,1]$ sudah cukup memicu hembusan angin di $[1,1]$.
   * Namun, pada model $m_3$, kalimat $P_{1,2}$ bernilai **False**.
   * Karena terdapat sebuah model sah di mana $\text{KB}$ bernilai Benar tetapi $P_{1,2}$ bernilai Salah, maka secara formal:
     $$\mathbf{\text{KB} \not\models P_{1,2} \quad \text{dan} \quad \text{KB} \not\models P_{2,1}}$$

> **Dampak Aksi Kognitif Agen:**  
> Menyimpulkan $P_{1,2}$ semata-mata dari $B_{1,1}$ adalah asumsi yang salah dan membahayakan (*unwarranted assumption*). Agen menghadapi situasi ketidakpastian (*ambiguity*). Agen tidak tahu pasti apakah lubang berada di $[1,2]$, $[2,1]$, atau keduanya, sehingga kedua petak tersebut berstatus **berbahaya (*unsafe / unknown*)** dan agen tidak boleh melangkah ke sana tanpa informasi sensor tambahan dari jalur lain.

---

#### 6. Tabel Rangkuman Hasil Analisis Evaluasi (A, B, C, D)

| Butir Soal | Fokus Masalah | Jawaban Ringkas dan Eksak |
| :--- | :--- | :--- |
| **A. Terjemahan** | Notasi formal dan komparasi makna | Kalimat 1: $R \implies J$<br/>Kalimat 2: $J \implies R$<br/>**Tidak sama** ($(R \implies J) \not\equiv (J \implies R)$). Konvers tidak ekuivalen dengan implikasi asli. |
| **B. Inferensi** | Kesahan aturan inferensi deduktif | Dari $R \implies J$ dan $J \implies$ **Tidak dapat disimpulkan $R$** (*Fallacy of Affirming the Consequent*; misal jalan basah disiram selang pemadam saat cuaca cerah).<br/>Dari $R \implies J$ dan $\neg J \implies$ **Dapat disimpulkan $\neg R$** (Aturan *Modus Tollens*). |
| **C. Wumpus** | Bukti petak [1,2] dan [2,1] aman | $\neg B_{1,1} \implies \neg(P_{1,2} \lor P_{2,1}) \implies \neg P_{1,2} \land \neg P_{2,1}$ (Bebas Pit)<br/>$\neg S_{1,1} \implies \neg(W_{1,2} \lor W_{2,1}) \implies \neg W_{1,2} \land \neg W_{2,1}$ (Bebas Wumpus)<br/>**Terbukti kedua petak aman ($OK_{1,2}$ dan $OK_{2,1}$).** |
| **D. Variasi** | Deduksi dari hembusan angin tunggal | **Tidak boleh menyimpulkan $P_{1,2}$**.<br/>*Bukti:* Hanya terbukti disjungsi $P_{1,2} \lor P_{2,1}$. Terdapat model penyangkal $m_3 = \{P_{1,2}=\text{False}, P_{2,1}=\text{True}\}$ yang memuaskan KB sehingga $\text{KB} \not\models P_{1,2}$. |

---

### 📝 Bedah Soal Esai 4 (Tugas Pertemuan 6): Formulasi Basis Pengetahuan (Knowledge Base) Lengkap Dunia Wumpus

![[ai-wumpus-grid-kb-initial.png]]
*Gambar 6.15: Grid Wumpus World - Posisi Eksplorasi Agen, Percept S12, B21, dan Batas Petak Ambigu.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan konfigurasi grid Dunia Wumpus ukuran $4 \times 4$:
* Agen telah mengunjungi sel $[1,1]$, $[2,1]$, dan $[1,2]$.
* **Persepsi Sensor yang Diterima Agen:**
  * Di petak $[1,1]$: Aman, tidak ada hembusan angin, tidak ada bau busuk.
  * Di petak $[2,1]$: Terdeteksi bau busuk (*stench*), namun tidak ada angin.
  * Di petak $[1,2]$: Terdeteksi hembusan angin (*breeze*), namun tidak ada bau.
* **Koordinat Kartesius:** Sistem koordinat $[x, y]$ merepresentasikan $[\text{kolom}, \text{baris}]$, dengan sel $[1,1]$ terletak di sudut kiri-bawah.

**Pertanyaan Soal:**
Buatlah representasi formal **Basis Pengetahuan (*Knowledge Base - KB*)** untuk agen cerdas berdasarkan kondisi awal pada gambar tersebut!

---

#### 2. Dekomposisi Komponen Basis Pengetahuan ($\text{KB}$)

Basis Pengetahuan agen cerdas berbasis logika terdiri dari dua kelompok kalimat proposisional:
1. **Fakta Persepsi & Observasi (*Percept & Observation Sentences*):** Pengetahuan spesifik mengenai apa yang dirasakan agen di sel-sel yang telah dikunjungi.
2. **Aksioma Fisika Kausal Lingkungan (*Environment Physics Rules*):** Aturan semantik umum yang mengatur hubungan antara sensor dan objek bahaya di sel-sel bertetangga.

---

#### 3. Formulasi Lengkap Kalimat-Kalimat dalam Basis Pengetahuan ($\text{KB}$)

##### A. Kelompok 1: Fakta Observasi Sensor & Keamanan Sel Awal (*Percept Facts*)
* **Fakta Petak Awal [1,1] (Aman dan Tanpa Percept):**
  $$\begin{aligned}
  R_1 &: \neg P_{1,1} && \text{(Tidak ada pit di [1,1])} \\
  R_2 &: \neg W_{1,1} && \text{(Tidak ada wumpus di [1,1])} \\
  R_3 &: \neg B_{1,1} && \text{(Tidak ada hembusan angin di [1,1])} \\
  R_4 &: \neg S_{1,1} && \text{(Tidak ada bau busuk di [1,1])}
  \end{aligned}$$

* **Fakta Petak [2,1] (Dikunjungi Agen):**
  $$\begin{aligned}
  R_5 &: \neg P_{2,1} && \text{(Agen berada di [2,1], maka tidak ada pit)} \\
  R_6 &: \neg W_{2,1} && \text{(Agen masih hidup di [2,1], maka tidak ada wumpus)} \\
  R_7 &: S_{2,1} && \text{(Sensor mendeteksi bau busuk di [2,1])} \\
  R_8 &: \neg B_{2,1} && \text{(Sensor TIDAK mendeteksi angin di [2,1])}
  \end{aligned}$$

* **Fakta Petak [1,2] (Dikunjungi Agen):**
  $$\begin{aligned}
  R_9 &: \neg P_{1,2} && \text{(Agen berada di [1,2], maka tidak ada pit)} \\
  R_{10} &: \neg W_{1,2} && \text{(Agen masih hidup di [1,2], maka tidak ada wumpus)} \\
  R_{11} &: B_{1,2} && \text{(Sensor mendeteksi hembusan angin di [1,2])} \\
  R_{12} &: \neg S_{1,2} && \text{(Sensor TIDAK mendeteksi bau busuk di [1,2])}
  \end{aligned}$$

---

##### B. Kelompok 2: Aksioma Fisika Kausal Lingkungan (*Causal Physics Axioms*)
Dalam aturan Dunia Wumpus:
* *"Sebuah petak memiliki hembusan angin jika dan hanya jika terdapat pit di salah satu petak tetangganya."*
* *"Sebuah petak memiliki bau busuk jika dan hanya jika terdapat Wumpus di salah satu petak tetangganya."*

Karena hubungan ini bersifat dua arah (*necessary and sufficient*), aturan wajib dimodelkan dengan **operator bi-kondisional ($\iff$)**:

* **Aksioma Hembusan Angin (*Breeze Axioms*):**
  $$\begin{aligned}
  R_{13} &: B_{1,1} \iff (P_{1,2} \lor P_{2,1}) \\
  R_{14} &: B_{2,1} \iff (P_{1,1} \lor P_{2,2} \lor P_{3,1}) \\
  R_{15} &: B_{1,2} \iff (P_{1,1} \lor P_{2,2} \lor P_{1,3})
  \end{aligned}$$

* **Aksioma Bau Busuk (*Stench Axioms*):**
  $$\begin{aligned}
  R_{16} &: S_{1,1} \iff (W_{1,2} \lor W_{2,1}) \\
  R_{17} &: S_{2,1} \iff (W_{1,1} \lor W_{2,2} \lor W_{3,1}) \\
  R_{18} &: S_{1,2} \iff (W_{1,1} \lor W_{2,2} \lor W_{1,3})
  \end{aligned}$$

---

##### C. Representasi Format String / Mesin Inferensi (Sesuai Kunci Tugas P6):
```text
-- Fakta Observasi (Percepts) --
R1 : ~P1,1      R2 : ~W1,1      R3 : ~B1,1      R4 : ~S1,1
R5 : ~P2,1      R6 : ~W2,1      R7 :  S2,1      R8 : ~B2,1
R9 : ~P1,2      R10: ~W1,2      R11:  B1,2      R12: ~S1,2

-- Aturan Fisika Wumpus World (Bi-kondisional) --
R13 : B1,1 <=> (P1,2 v P2,1)
R14 : B2,1 <=> (P1,1 v P2,2 v P3,1)
R15 : B1,2 <=> (P1,1 v P2,2 v P1,3)
R16 : S1,1 <=> (W1,2 v W2,1)
R17 : S2,1 <=> (W1,1 v W2,2 v W3,1)
R18 : S1,2 <=> (W1,1 v W2,2 v W1,3)
```

> **Catatan Konseptual:** Setiap petak yang dikunjungi agen menghasilkan tepat satu aturan bi-kondisional untuk *breeze* dan satu aturan bi-kondisional untuk *stench*, serta persepsi sensornya dimasukkan sebagai literal unit ($B$ atau $\neg B$, $S$ atau $\neg S$). Inilah basis deklaratif yang dieksekusi oleh mesin inferensi (*Inference Engine*) untuk menurunkan pengetahuan baru secara otomatis.

---

## Peta Konsep: Logical Agents dan Propositional Logic

```mermaid
flowchart TD
    Root["<b>Logical Agents & Propositional Logic</b>"]

    %% Branch 1: Knowledge-Based Architecture
    Root --> B1["<b>1. Arsitektur KB-Agent</b>"]
    B1 --> B1_1["<b>Pendekatan Deklaratif</b><br/>- Pemisahan data pengetahuan dari kode kontrol<br/>- Operasi antarmuka: TELL (asimilasi) & ASK (kueri)<br/>- Level abstraksi: Knowledge Level vs Implementation Level"]
    B1 --> B1_2["<b>Struktur Modular Sistem</b><br/>- Inference Engine: algoritma penalaran domain-independent<br/>- Knowledge Base: kalimat deklaratif domain-specific<br/>- Siklus operasional: percept -> augmentasi KB -> aksi"]

    %% Branch 2: Wumpus World Environment
    Root --> B2["<b>2. Lingkungan Uji Dunia Wumpus</b>"]
    B2 --> B2_1["<b>Formulasi PEAS Lingkungan</b><br/>- Performance: +1000 emas, -1000 kematian, -1 langkah<br/>- Sensors: Stench, Breeze, Glitter, Bump, Scream<br/>- Sifat: Partially Observable, Deterministic, Static, Discrete"]
    B2 --> B2_2["<b>Penalaran Deduktif di Bawah Parsialitas</b><br/>- Eliminasi bahaya via ketiadaan sensor (OK/Safe)<br/>- Disjunctive Syllogism: melokalisasi Wumpus & Pit<br/>- Penentuan petak aman tanpa observasi langsung"]

    %% Branch 3: Model Theory & Entailment
    Root --> B3["<b>3. Teori Model & Entailment</b>"]
    B3 --> B3_1["<b>Definisi Model & Entailment</b><br/>- Model M: penetapan nilai True/False ke seluruh simbol<br/>- Ruang model M(α): himpunan model yang memuaskan α<br/>- Relasi Entailment: KB ⊨ α jika dan hanya jika M(KB) ⊆ M(α)"]
    B3 --> B3_2["<b>Tolok Ukur Prosedur Inferensi</b><br/>- Soundness: KB ⊢ α ⇒ KB ⊨ α (no false conclusions)<br/>- Completeness: KB ⊨ α ⇒ KB ⊢ α (no missed truths)<br/>- Model Checking: enumerasi ruang 8 model kombinatorial"]

    %% Branch 4: Propositional Calculus
    Root --> B4["<b>4. Kalkulus Logika Proposisi</b>"]
    B4 --> B4_1["<b>Sintaksis & Semantik Boolean</b><br/>- Simbol proposisi, literal, & 5 konektif Boolean<br/>- Aturan evaluasi rekursif nilai kebenaran kalimat kompleks<br/>- Tabel kebenaran baku: konjungsi, disjungsi, implikasi, bi-kondisional"]
    B4 --> B4_2["<b>Aksiomatisasi & Ekuivalensi</b><br/>- Aksioma Wumpus: B_1,1 ⇔ (P_1,2 ∨ P_2,1)<br/>- 10 Hukum Ekuivalensi: De Morgan, Kontraposisi, Eliminasi Implikasi"]

    %% Branch 5: Inference Methods & Limits
    Root --> B5["<b>5. Inferensi, Validitas & Batasan</b>"]
    B5 --> B5_1["<b>7 Aturan Inferensi Deduktif</b><br/>- Modus Ponens, And-Elimination, Double-Negation<br/>- Unit Resolution & Resolution Penuh (CNF)"]
    B5 --> B5_2["<b>Teorema Validitas & Kontradiksi</b><br/>- Teorema Deduksi: KB ⊨ α ⇔ (KB ⇒ α) valid<br/>- Proof by Refutation: KB ⊨ α ⇔ (KB ∧ ¬α) unsatisfiable<br/>- SAT Solvers: DPLL dengan unit propagation"]
    B5 --> B5_3["<b>Keterbatasan Ekspresivitas Proposisi</b><br/>- Proliferasi klausa kombinatorial O(N²)<br/>- Ketidakmampuan generalisasi variabel objek & waktu<br/>- Pemicu transisi paradigma menuju First-Order Logic (FOL)"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px,color:#1e293b
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#1e293b
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#1e293b
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px,color:#1e293b
    style B5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px,color:#1e293b
```

---

## 🏷️ Tag & Link Terkait Kuliah 06

- `#kecerdasan-buatan` `#kuliah-ai` `#logical-agents` `#propositional-logic` `#knowledge-based-agents` `#wumpus-world` `#entailment` `#model-checking` `#soundness` `#completeness` `#truth-tables` `#inference-rules` `#resolution` `#dpll` `#satisfiability` `#aima` `#cs188`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan AI]], [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents]], [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran Buta]], [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)|Kuliah 07: Logika Predikat Orde Pertama (FOL)]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]

---

# **📚 Kuliah 07: Logika Predikat Orde Pertama (First-Order Logic - FOL)**

> [!abstract] Ringkasan Eksekutif
> **Kuliah 07** mengkaji lompatan representasional paling fundamental dalam sejarah penalaran kecerdasan buatan: transisi dari **Logika Proposisi (*Propositional Logic*)** menuju **Logika Predikat Orde Pertama (*First-Order Logic - FOL*)**. Modul ini membedah bagaimana batasan ekspresivitas logika proposisi—yang terbelenggu oleh ketidakmampuannya menyatakan generalisasi objek tanpa memicu ledakan kombinatorial klausa—diatasi secara elegan oleh komitmen ontologis FOL yang memandang dunia tersusun atas **Objek (*Objects*)**, **Relasi (*Relations*)**, dan **Fungsi (*Functions*)**. Pembahasan mencakup gramatika sintaksis formal (*terms*, predikat, kalimat atomik, dan kalimat kompleks), semantik kuantifikasi universal ($\forall$) dan eksistensial ($\exists$), dekonstruksi matematis atas jebakan fatal pasangan perangkai (*Universal-Conjunction vs Existential-Implication* serta fenomena *Vacuous Truth*), metodologi rekayasa pengetahuan domain kekerabatan (*kinship domain*), hingga teori model formal dan hukum-hukum ekuivalensi logika yang menjadi landasan mesin inferensi deduktif otomatis (*automated theorem prover*).

---

## **📑 Daftar Isi**

- [[#1. Batasan Logika Proposisi dan Landasan Ontologis First-Order Logic (FOL)|1. Batasan Logika Proposisi dan Landasan Ontologis FOL]]
  - [[#1.1 Evaluasi Kritis Keterbatasan Logika Proposisi: Proliferasi Klausa|1.1 Evaluasi Kritis Keterbatasan Logika Proposisi]]
  - [[#1.2 Komitmen Ontologis dan Epistemologis Sistem Logika|1.2 Komitmen Ontologis dan Epistemologis Sistem Logika]]
  - [[#Kuis Interaktif Subbab 1: Batasan Logika Proposisi dan Landasan Ontologis FOL|Kuis Interaktif Subbab 1]]
- [[#2. Sintaksis Formal First-Order Logic: Unsur Pembangun Kalimat|2. Sintaksis Formal First-Order Logic: Unsur Pembangun Kalimat]]
  - [[#2.1 Unsur-Unsur Sintaksis Dasar: Konstanta, Variabel, dan Fungsi|2.1 Unsur-Unsur Sintaksis Dasar]]
  - [[#2.2 Konstruksi dan Evaluasi Suku (Terms)|2.2 Konstruksi dan Evaluasi Suku (Terms)]]
  - [[#2.3 Simbol Predikat dan Kalimat Atomik (Atomic Sentences)|2.3 Simbol Predikat dan Kalimat Atomik]]
  - [[#2.4 Kalimat Kompleks (Complex Sentences) dan Perangkai Logika|2.4 Kalimat Kompleks dan Perangkai Logika]]
  - [[#Kuis Interaktif Subbab 2: Sintaksis Formal First-Order Logic|Kuis Interaktif Subbab 2]]
- [[#3. Semantik Kuantifikasi: Kuantor Universal (∀) dan Eksistensial (∃)|3. Semantik Kuantifikasi: Kuantor Universal dan Eksistensial]]
  - [[#3.1 Kuantor Universal (∀) dan Pasangan Alami Implikasi|3.1 Kuantor Universal (∀) dan Pasangan Alami Implikasi]]
  - [[#3.2 Kuantor Eksistensial (∃) dan Jebakan Vacuous Truth|3.2 Kuantor Eksistensial (∃) dan Jebakan Vacuous Truth]]
  - [[#3.3 Kuantifikasi Jamak (Nested Quantifiers) dan Non-Komutativitas Kuantor Campuran|3.3 Kuantifikasi Jamak dan Non-Komutativitas]]
  - [[#3.4 Dualitas Kuantor dan Hukum De Morgan untuk Logika Predikat|3.4 Dualitas Kuantor dan Hukum De Morgan]]
  - [[#Kuis Interaktif Subbab 3: Semantik Kuantifikasi: Universal & Eksistensial|Kuis Interaktif Subbab 3]]
- [[#4. Rekayasa Pengetahuan: Metodologi Penerjemahan Bahasa Alami ke Logika Predikat|4. Rekayasa Pengetahuan: Translasi Bahasa Alami ke FOL]]
  - [[#4.1 Aksiomatisasi Domain Kekerabatan (Kinship Domain)|4.1 Aksiomatisasi Domain Kekerabatan (Kinship Domain)]]
  - [[#4.2 Dekonstruksi Semantik Latihan Penjodohan: Studi Kasus Cat & Big|4.2 Dekonstruksi Semantik Latihan Cat & Big]]
  - [[#Kuis Interaktif Subbab 4: Rekayasa Pengetahuan Domain Kinship & Translasi|Kuis Interaktif Subbab 4]]
- [[#5. Teori Model, Ekuivalensi Logika, dan Fondasi Inferensi FOL|5. Teori Model, Ekuivalensi Logika, dan Fondasi Inferensi FOL]]
  - [[#5.1 Semantik Teori Model Formal (Model-Theoretic Semantics)|5.1 Semantik Teori Model Formal]]
  - [[#5.2 Hukum-Hukum Ekuivalensi Logika (Logical Equivalence Laws)|5.2 Hukum-Hukum Ekuivalensi Logika]]
  - [[#5.3 Fondasi Mekanisme Inferensi: Penurunan Universal, Skolemization, dan GMP|5.3 Fondasi Mekanisme Inferensi FOL]]
  - [[#Kuis Interaktif Subbab 5: Teori Model, Ekuivalensi Logika & Inferensi|Kuis Interaktif Subbab 5]]
- [[#Rangkuman Bab: First-Order Logic (FOL)|Rangkuman Bab: First-Order Logic (FOL)]]
- [[#📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif|📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif]]
  - [[#📝 Bedah Soal Esai 1 (Kuis FOL Klasik & Latihan Slide): Menjodohkan Formula Kuantor Predikat Big & Cat, Analisis Vacuous Truth, Disjungsi Universal, dan Pembuktian Counterexample|Bedah Soal Esai 1: Menjodohkan Formula Big & Cat, Vacuous Truth & Counterexample]]
  - [[#📝 Bedah Soal Esai 2 (Prediksi Ujian / Cakupan Ujian Bab 7 - Bagian 1): Translasi Relasi Bertingkat, Ruang Lingkup (Scope) Kuantor, Fungsi Objek, dan Dekonstruksi Kesalahan Fatal Konjungsi Universal|Bedah Soal Esai 2: Translasi Relasi Bertingkat, Fungsi Objek & Kesalahan Fatal Konjungsi]]
  - [[#📝 Bedah Soal Esai 3 (Prediksi Ujian / Cakupan Ujian Bab 7 - Bagian 2): Menjodohkan Kuantor Tunggal & Jamak, Dualitas De Morgan, Urgensi Dependensi Kuantor (∀x∃y vs ∃y∀x), dan Kebenaran Vakum|Bedah Soal Esai 3: Menjodohkan Kuantor, De Morgan & Urgensi Dependensi Kuantor]]
  - [[#📝 Bedah Soal Esai 4 (Latihan Soal Kating / Kata Bg Steven - Bagian 1): Penerjemahan Domain Civitas Akademika ke FOL, Konseptual Skolemization, dan Non-Komutativitas Urutan Kuantor|Bedah Soal Esai 4: Translasi Civitas Akademika & Non-Komutativitas Urutan Kuantor]]
  - [[#📝 Bedah Soal Esai 5 (Latihan Soal Kating / Kata Bg Steven - Bagian 2): Komparasi Kuantor Negasi Universal vs Eksistensial Negasi, Relasi Mengenal Refleksif, dan Semantik Scope Dependen|Bedah Soal Esai 5: Komparasi Negasi Kuantor & Relasi Refleksif]]
  - [[#📝 Bedah Soal Esai 6 (Bank Soal Resmi UTS 2025/2026 — KPR): Translasi Sintaks First-Order Logic ke Bahasa Manusia, Relasi Identitas Non-Refleksif (x ≠ y), dan Analisis Bebas Vakum|Bedah Soal Esai 6: Translasi Sintaks UTS KPR & Relasi Identitas Non-Refleksif]]
- [[#Peta Konsep: First-Order Logic (FOL)|Peta Konsep: First-Order Logic (FOL)]]
- [[#🏷️ Tag & Link Terkait Kuliah 07|🏷️ Tag & Link Terkait Kuliah 07]]

---

## 1. Batasan Logika Proposisi dan Landasan Ontologis First-Order Logic (FOL)

### 1.1 Evaluasi Kritis Keterbatasan Logika Proposisi: Proliferasi Klausa

Pada modul sebelumnya (Kuliah 06), agen cerdas berbasis pengetahuan (*knowledge-based agents*) beroperasi menggunakan **Logika Proposisi (*Propositional Logic*)**. Meskipun logika proposisi bersifat deklaratif, komposisional, dan mendukung penalaran formal yang *sound* dan *complete*, sistem ini memiliki kelemahan mendasar: **kekurangan kekuatan ekspresif (*lack of expressive power*)**.

Dalam logika proposisi, dunia hanya diabstraksikan sebagai sekumpulan fakta atomik tanpa struktur internal. Sebuah simbol proposisi seperti $P$ atau $Q$ merepresentasikan sebuah proposisi utuh yang hanya dapat dievaluasi bernilai benar (*True*) atau salah (*False*).

$$
\text{Logika Proposisi: } \text{Simbol Atomik} \longrightarrow \{\text{True}, \text{False}\}
$$

Ketiadaan konsep **objek** dan **variabel** memicu kegagalan komputasi ketika agen harus menyatakan hukum umum yang berlaku untuk banyak entitas atau melintasi waktu:
1. **Proliferasi Simbol dan Klausa (Kombinatorik):** Jika agen berada di Dunia Wumpus berukuran $4 \times 4$ dan ingin menyatakan aturan fisika bahwa *"petak yang bersebelahan dengan lubang (Pit) berangin (Breeze)"*, logika proposisi terpaksa menduplikasi aturan tersebut secara eksplisit untuk setiap koordinat $[x, y]$:
   $$
   B_{1,1} \iff (P_{1,2} \lor P_{2,1})
   $$
   $$
   B_{1,2} \iff (P_{1,1} \lor P_{1,3} \lor P_{2,2})
   $$
   Untuk kisi berukuran $N \times N$, agen membutuhkan $\mathcal{O}(N^2)$ simbol proposisi dan ratusan aturan terpisah yang identik secara pola.
2. **Ketidakmampuan Menggeneralisasi Perubahan Waktu (*Temporal Dynamics*):** Untuk menyatakan transisi orientasi dan gerak agen, hukum gerak harus ditulis ulang untuk setiap langkah waktu $t$:
   $$
   L_{x,y}^t \land FacingRight^t \land Forward^t \implies L_{x+1,y}^{t+1}
   $$
3. **Ketiadaan Kuantifikasi:** Logika proposisi tidak mampu mengungkapkan pernyataan alami sederhana seperti *"Semua manusia fana"* atau *"Ada setidaknya satu kucing yang berwarna hitam"* tanpa menyebutkan secara tuntas setiap individu di alam semesta secara membosankan:
   $$
   (Manusia_1 \implies Fana_1) \land (Manusia_2 \implies Fana_2) \land \dots \land (Manusia_k \implies Fana_k)
   $$

![[ai-fol-propositional-review-connectives-01.png]]

> [!info] 🔍 Analisis Teknis Slide 04: Perangkai Logika Proposisi dan Struktur Literal
> Gambar di atas merangkum fondasi sintaksis logika proposisi:
> - **Konstanta Logika:** Nilai kebenaran baku $\text{True}$ dan $\text{False}$.
> - **Simbol Proposisi:** Simbol huruf kapital ($P, Q, S$) yang merepresentasikan kalimat atomik (*atomic sentences*).
> - **Konektif Logika (Connectives):** Konjungsi ($\land$), Disjungsi ($\lor$), Implikasi ($\implies$), Bikondisional ($\iff$), dan Negasi ($\neg$).
> - **Literal:** Kalimat atomik atau negasi dari kalimat atomik (misal: $P$ atau $\neg P$).
> 
> *Kesimpulan Komparatif:* Walaupun konektif ini menyediakan aljabar penalaran yang ketat, ketidakmampuannya mengakses bagian internal dari fakta membuktikan perlunya logika yang mampu memodelkan komponen mikroskopis dari realitas.

---

### 1.2 Komitmen Ontologis dan Epistemologis Sistem Logika

Untuk memahami keunggulan First-Order Logic secara komprehensif, Stuart Russell dan Peter Norvig membedakan formalisme representasi pengetahuan berdasarkan dua dimensi epistemik filosofis:

1. **Komitmen Ontologis (*Ontological Commitment*):** Apa yang diasumsikan ada dan nyata di alam semesta oleh bahasa logika tersebut.
2. **Komitmen Epistemologis (*Epistemological Commitment*):** Derajat atau status keyakinan yang dapat dipegang oleh agen mengenai fakta-fakta tersebut.

| Bahasa Formal | Komitmen Ontologis (Apa yang Ada di Dunia) | Komitmen Epistemologis (Status Keyakinan Agen) |
| :--- | :--- | :--- |
| **Logika Proposisi (*Propositional Logic*)** | Fakta-fakta (*Facts*) yang bernilai biner | Benar / Salah / Tidak Diketahui (*True / False / Unknown*) |
| **Logika Orde Pertama (*First-Order Logic - FOL*)** | **Fakta**, **Objek** (*Objects*), dan **Relasi** (*Relations* serta *Functions*) | Benar / Salah / Tidak Diketahui (*True / False / Unknown*) |
| **Logika Temporal (*Temporal Logic*)** | Fakta, Objek, Relasi, dan **Interval Waktu** (*Time intervals*) | Benar / Salah / Tidak Diketahui (*True / False / Unknown*) |
| **Teori Probabilitas (*Probability Theory*)** | Fakta-fakta (*Facts*) | **Derajat Keyakinan Numerik** (*Degree of belief*) $[0, 1]$ |
| **Logika Fuzzy (*Fuzzy Logic*)** | Fakta dengan **Derajat Kebenaran** (*Degree of truth*) $[0, 1]$ | Derajat Keyakinan $[0, 1]$ |

![[ai-fol-paradigm-facts-vs-objects-02.png]]

> [!info] 🔍 Analisis Teknis Slide 05: Transisi Paradigma dari Fakta ke Objek dan Variabel
> Slide di atas menegaskan pergeseran paradigma dari Logika Proposisi menuju First-Order Logic (FOL):
> - **Proposisi:** Terbatas pada fakta global seperti *"Hari sedang hujan"* tanpa bisa merujuk entitas individual (seperti meja, buku, mahasiswa, dosen).
> - **FOL:** Memperkenalkan **Variabel** ($x, y, z$) yang merujuk pada objek-objek konkret di dunia nyata dan memungkinkan **Kuantifikasi** ($\forall, \exists$).
> - **Keunggulan Operasional:** Agen dapat berbicara mengenai *"seluruh objek"* ($\forall$) atau *"sebagian objek"* ($\exists$) tanpa harus mengetahui atau menyebutkan nama objek tersebut secara eksplisit satu per satu.

---

### Kuis Interaktif Subbab 1: Batasan Logika Proposisi dan Landasan Ontologis FOL

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-fol-quiz-subbab-01.html]]

---

## 2. Sintaksis Formal First-Order Logic: Unsur Pembangun Kalimat

Sintaksis FOL dibangun secara hierarkis dan rekursif. Perbedaan paling mendasar dengan logika proposisi adalah pemisahan tegas antara ekspresi yang merepresentasikan **objek** (Terms) dan ekspresi yang merepresentasikan **nilai kebenaran** (*Sentences*).

![[ai-fol-syntax-grammar-overview-03.png]]

> [!info] 🔍 Analisis Teknis Slide 06: Gramatika Sintaksis Formal FOL
> Diagram di atas membedah dua blok pembangun utama kalimat logika predikat:
> 1. **Term:** Konstruksi simbol yang merepresentasikan entitas objek, terdiri atas konstanta, variabel, atau aplikasi simbol fungsi.
> 2. **Sentence:** Konstruksi yang menghasilkan proposisi bernilai kebenaran, mencakup kalimat atomik (aplikasi predikat atau relasi kesamaan $t_1 = t_2$) dan kalimat terkuantifikasi ($\forall v.\Phi$ dan $\exists v.\Phi$).

---

### 2.1 Unsur-Unsur Sintaksis Dasar: Konstanta, Variabel, dan Fungsi

Sebuah sistem FOL didefinisikan melalui kumpulan simbol-simbol legal:

1. **Simbol Konstanta (*Constant Symbols*):**
   - Merujuk pada objek tertentu yang unik dan spesifik di domain wacana (*domain of discourse*).
   - Konvensi penulisan: Huruf kapital di awal atau nama diri.
   - Contoh: $\text{Fred}$, $\text{Japan}$, $\text{Bacterium39}$, $\text{KingJohn}$, $\text{IPB}$.
2. **Simbol Variabel (*Variable Symbols*):**
   - Merujuk pada objek sembarang di dalam domain yang dapat diinstansiasi oleh nilai konstanta.
   - Konvensi penulisan: Huruf kecil tunggal ($x, y, z, a, b$).
3. **Simbol Fungsi (*Function Symbols*):**
   - Memetakan sebuah tupel objek ke tepat satu objek tunggal lainnya di alam semesta.
   - Fungsi tidak menghasilkan nilai True/False, melainkan menghasilkan **objek**.
   - Notasi: $F(x)$, $\text{Mother-of}(John)$, $\text{LeftLeg}(Fred)$, $\text{Plus}(2, 3)$.
   - Secara formal:
     $$
     f: D^n \longrightarrow D
     $$
     di mana $D$ adalah domain objek wacana, dan $n$ adalah aritas (*arity*) fungsi.

---

### 2.2 Konstruksi dan Evaluasi Suku (Terms)

> [!note] Definisi Formal Suku (*Term*)
> **Suku (*Term*)** adalah ekspresi logis yang merujuk pada suatu objek di dunia wacana.
> 1. Setiap simbol konstanta adalah sebuah *term*.
> 2. Setiap simbol variabel adalah sebuah *term*.
> 3. Jika $f$ adalah simbol fungsi berderajat $n$, dan $t_1, t_2, \dots, t_n$ adalah *terms*, maka $f(t_1, t_2, \dots, t_n)$ adalah sebuah *term*.
> 4. Tidak ada ekspresi lain yang merupakan *term*.

Sebagai contoh, jika $\text{John}$ adalah konstanta dan $\text{Mother-of}$ adalah fungsi, maka:
- $\text{John}$ adalah *term*.
- $\text{Mother-of}(\text{John})$ adalah *term* (merujuk pada ibu dari John).
- $\text{Mother-of}(\text{Mother-of}(\text{John}))$ adalah *term* bersarang (merujuk pada nenek dari pihak ibu John).

---

### 2.3 Simbol Predikat dan Kalimat Atomik (Atomic Sentences)

![[ai-fol-atomic-sentences-terms-04.png]]

> [!info] 🔍 Analisis Teknis Slide 07: Definisi Kalimat Atomik FOL
> Gambar di atas menguraikan struktur kalimat atomik (*atomic sentence*):
> - **Bentuk 1:** Simbol predikat yang diaplikasikan pada tupel term: $\text{Predicate}(term_1, \dots, term_n)$.
> - **Bentuk 2:** Relasi kesamaan identitas antara dua term: $term_1 = term_2$.
> - **Contoh Kanonikal:** $\text{Brother}(\text{KingJohn}, \text{RichardTheLionheart})$.
> - *Signifikansi Teknis:* Predikat bertindak sebagai relasi yang mengembalikan nilai Boolean (True/False) bergantung pada apakah tupel objek yang direferensikan oleh term memenuhi relasi tersebut pada model dunia yang dievaluasi.

Secara formal, **simbol predikat** merepresentasikan relasi antar objek atau properti dari suatu objek:
- Predikat berderajat 1 (*Unary Predicate*): Merepresentasikan **properti** objek.
  Contoh: $\text{Genius}(x)$, $\text{Perempuan}(x)$.
- Predikat berderajat $n$ (*N-ary Predicate*): Merepresentasikan **relasi** antar $n$ objek.
  Contoh: $\text{On}(a, b)$, $\text{Sister}(\text{Jane}, \text{Joan})$, $\text{Sister}(\text{Mother-of}(\text{John}), \text{Jane})$.
- Predikat bernilai nol (*Nullary Predicate*): Identik dengan simbol proposisi biasa, seperti $\text{Its-Raining}()$.
- **Predikat Kesamaan (*Equality*):** Asersi bahwa dua buah term merujuk pada objek fisik yang persis sama:
  $$
  t_1 = t_2 \quad (\text{contoh: } \text{Mother-of}(\text{John}) = \text{Jane})
  $$

---

### 2.4 Kalimat Kompleks (Complex Sentences) dan Perangkai Logika

![[ai-fol-complex-sentences-connectives-05.png]]

> [!info] 🔍 Analisis Teknis Slide 08: Kalimat Kompleks dan Evaluasi Semantik
> Gambar di atas menyajikan sintaksis kalimat kompleks:
> - Menggabungkan kalimat-kalimat atomik menggunakan perangkai logika standar: $\neg S, S_1 \land S_2, S_1 \lor S_2, S_1 \implies S_2, S_1 \iff S_2$.
> - Contoh aplikasi matematis dan relasional:
>   - $\text{Sibling}(\text{KingJohn}, \text{Richard}) \implies \text{Sibling}(\text{Richard}, \text{KingJohn})$
>   - $>(1, 2) \lor \le(1, 2)$
>   - $>(1, 2) \land \neg >(1, 2)$ (kontradiksi sintaktis yang sah)
>   - $\text{Belajar}(x, \text{SC}) \implies \text{Mengerti}(x, \text{AI})$
> - **Semantik:** Setiap kalimat kompleks memiliki nilai kebenaran biner (Benar/Salah) yang dihitung secara fungsional berdasarkan tabel kebenaran konektifnya.

---

### Kuis Interaktif Subbab 2: Sintaksis Formal First-Order Logic

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-fol-quiz-subbab-02.html]]

---

## 3. Semantik Kuantifikasi: Kuantor Universal (∀) dan Eksistensial (∃)

Inovasi paling berdaya guna dalam First-Order Logic adalah **Kuantifikasi (*Quantification*)**, yang memungkinkan agen membuat pernyataan tentang seluruh koleksi objek atau keberadaan objek tanpa harus menyebut nama mereka secara eksplisit.

---

### 3.1 Kuantor Universal (∀) dan Pasangan Alami Implikasi

Kuantor Universal dilambangkan dengan simbol $\forall$ (*for all* / untuk semua).

$$
\forall x. \, \Phi(x)
$$

Secara semantik, kalimat $\forall x. \Phi(x)$ bernilai **True** pada model $M$ jika dan hanya jika kalimat $\Phi$ bernilai True untuk **setiap elemen** $d$ di dalam domain wacana $D$ ketika $x$ diikat ke $d$:

$$
\forall x. \Phi(x) \equiv \bigwedge_{d \in D} \Phi(d)
$$

![[ai-fol-universal-quantification-ipb-06.png]]

> [!info] 🔍 Analisis Teknis Slide 09: Sintaksis Universal Quantification
> Slide di atas mengilustrasikan formulasi kanonikal kuantor universal:
> - Tata bahasa: Jika $S$ adalah kalimat, maka $\forall \text{variables}. S$ adalah kalimat legal.
> - Contoh alami: *"Semua mahasiswa IPB adalah Genius"*.
> - Formulasi FOL: $\forall x. \, \text{Mahasiswa}(x, \text{IPB}) \implies \text{Genius}(x)$.

#### Dekonstruksi Kesalahan Fatal: Mengapa ∀ Berpasangan dengan ⇒ dan Bukan ∧?

![[ai-fol-universal-conjunction-fallacy-07.png]]

> [!info] 🔍 Analisis Teknis Slide 10: Jebakan Sintaksis Konjungsi pada Kuantor Universal
> Slide di atas membedah kesalahan paling sering yang dilakukan dalam rekayasa logika:
> - **Kesalahan:** Menggunakan perangkai konjungsi ($\land$) bersama kuantor universal ($\forall$):
>   $$
>   \forall x. \, \text{Mahasiswa}(x, \text{IPB}) \land \text{Genius}(x)
>   $$
> - **Dampak Semantik:** Kalimat ini secara harfiah berarti: *"Semua objek di alam semesta adalah mahasiswa IPB DAN semua objek di alam semesta adalah genius"*.
> - **Kegagalan:** Jika ada satu saja entitas di dunia yang bukan mahasiswa IPB (misalnya kucing, mobil, atau mahasiswa universitas lain), maka $\text{Mahasiswa}(objek, \text{IPB})$ bernilai False, yang menyebabkan konjungsi bernilai False, sehingga seluruh kalimat universal tersebut langsung **gugur menjadi False**.
> - **Aturan Baku:** Operator/konektif alami yang wajib digunakan bersama kuantor universal $\forall$ adalah **Implikasi ($\implies$)**. Implikasi membatasi cakupan: kalimat hanya menuntut kejeniusan terhadap objek yang terbukti merupakan mahasiswa IPB. Untuk objek lain, anteseden bernilai False sehingga implikasi bernilai True secara otomatis ($False \implies Anything \equiv True$).

---

### 3.2 Kuantor Eksistensial (∃) dan Jebakan Vacuous Truth

Kuantor Eksistensial dilambangkan dengan simbol $\exists$ (*there exists* / terdapat / ada setidaknya satu).

$$
\exists x. \, \Phi(x)
$$

Secara semantik, kalimat $\exists x. \Phi(x)$ bernilai **True** pada model $M$ jika dan hanya jika terdapat **setidaknya satu elemen** $d$ di dalam domain wacana $D$ sedemikian rupa sehingga $\Phi$ bernilai True ketika $x$ diikat ke $d$:

$$
\exists x. \Phi(x) \equiv \bigvee_{d \in D} \Phi(d)
$$

![[ai-fol-existential-quantification-ipb-08.png]]

> [!info] 🔍 Analisis Teknis Slide 12: Sintaksis Existential Quantification
> Slide di atas mengilustrasikan formulasi kanonikal kuantor eksistensial:
> - Tata bahasa: Jika $S$ adalah kalimat, maka $\exists \text{variables}. S$ adalah kalimat legal.
> - Contoh alami: *"Ada mahasiswa IPB yang pintar"*.
> - Formulasi FOL: $\exists x. \, \text{Mahasiswa}(x, \text{IPB}) \land \text{Pintar}(x)$.

#### Dekonstruksi Kesalahan Fatal: Mengapa ∃ Berpasangan dengan ∧ dan Bahaya Vacuous Truth pada ⇒?

![[ai-fol-existential-implication-fallacy-09.png]]

> [!info] 🔍 Analisis Teknis Slide 13: Jebakan Implikasi pada Kuantor Eksistensial (Vacuous Truth)
> Slide di atas membedah jebakan komplementer pada kuantor eksistensial:
> - **Kesalahan:** Menggunakan perangkai implikasi ($\implies$) bersama kuantor eksistensial ($\exists$):
>   $$
>   \exists x. \, \text{Mahasiswa}(x, \text{IPB}) \implies \text{Pintar}(x)
>   $$
> - **Dampak Semantik:** Berdasarkan tabel kebenaran implikasi, $(\alpha \implies \beta)$ bernilai True kapan pun anteseden $\alpha$ bernilai False.
> - **Fenomena Kebenaran Hampa (*Vacuous Truth*):** Jika di alam semesta terdapat setidaknya satu objek $c$ yang **bukan mahasiswa IPB** (misal: seekor kucing, sebutir pasir, atau Menara Eiffel), maka $\text{Mahasiswa}(c, \text{IPB})$ bernilai False.
> - Evaluasi implikasi untuk objek $c$:
>   $$
>   False \implies \text{Pintar}(c) \equiv True
>   $$
> - Akibatnya, klausul eksistensial langsung terpuaskan dan bernilai **True secara sepele** tanpa membuktikan bahwa ada mahasiswa IPB yang pintar!
> - **Aturan Baku:** Operator/konektif alami yang wajib digunakan bersama kuantor eksistensial $\exists$ adalah **Konjungsi ($\land$)**.

---

### 3.3 Kuantifikasi Jamak (Nested Quantifiers) dan Non-Komutativitas Kuantor Campuran

Ketika dua atau lebih kuantor digunakan secara bersamaan dalam sebuah formula logis, urutan penulisan kuantor menjadi faktor penentu makna semantik:

1. **Komutativitas Kuantor Sejenis:**
   Kuantor dengan tipe yang sama dapat dipertukarkan urutannya tanpa mengubah makna logika:
   $$
   \forall x \, \forall y \, S(x, y) \equiv \forall y \, \forall x \, S(x, y) \quad \Longleftrightarrow \quad \forall x, y \, S(x, y)
   $$
   $$
   \exists x \, \exists y \, S(x, y) \equiv \exists y \, \exists x \, S(x, y) \quad \Longleftrightarrow \quad \exists x, y \, S(x, y)
   $$

2. **Non-Komutativitas Kuantor Campuran ($\exists \forall \not\equiv \forall \exists$):**
   Kuantor universal dan eksistensial yang saling bersarang **TIDAK DAPAT** dipertukarkan posisinya:
   $$
   \exists x \, \forall y \, S(x, y) \not\equiv \forall y \, \exists x \, S(x, y)
   $$

![[ai-fol-nested-quantifiers-order-10.png]]

> [!info] 🔍 Analisis Teknis Slide 14: Dekonstruksi Urutan Kuantor Campuran
> Slide di atas memberikan ilustrasi perbedaan makna eksistensial-universal:
> - **Kasus 1 ($\exists x \, \forall y \, \text{Mencintai}(x, y)$):**
>   - Pembacaan: *"Ada (sekurang-kurangnya) seseorang yang mencintai semua orang di dunia."*
>   - Makna: Terdapat satu individu istimewa tunggal $x$ (orang super) yang mencurahkan cinta kepada setiap entitas $y$.
> - **Kasus 2 ($\forall y \, \exists x \, \text{Mencintai}(y, x)$):**
>   - Pembacaan: *"Semua orang di dunia mencintai sekurang-kurangnya satu orang."*
>   - Makna: Setiap orang $y$ memiliki setidaknya satu target cinta $x$. Orang yang dicintai tersebut tidak harus sama untuk setiap $y$.
> - **Teorema Implikasi:** Pernyataan pertama jauh lebih kuat dan mengimplikasikan pernyataan kedua, tetapi tidak sebaliknya:
>   $$
>   \exists x \, \forall y \, P(x, y) \models \forall y \, \exists x \, P(x, y)
>   $$

---

### 3.4 Dualitas Kuantor dan Hukum De Morgan untuk Logika Predikat

Kuantor universal dan eksistensial terhubung secara mendalam melalui negasi. Keduanya merupakan dual logis satu sama lain:

1. **Negasi Kuantor Universal:**
   $$
   \neg \forall x \, P(x) \equiv \exists x \, \neg P(x)
   $$
   *Interpretasi:* Menyatakan bahwa *"Tidak benar semua $x$ memenuhi $P$"* identik dengan menyatakan bahwa *"Ada setidaknya satu $x$ yang tidak memenuhi $P$"*.

2. **Negasi Kuantor Eksistensial:**
   $$
   \neg \exists x \, P(x) \equiv \forall x \, \neg P(x)
   $$
   *Interpretasi:* Menyatakan bahwa *"Tidak ada satupun $x$ yang memenuhi $P$"* identik dengan menyatakan bahwa *"Untuk semua $x$, $P$ tidak terpenuhi"*.

3. **Generalisasi Bentuk De Morgan:**
   $$
   \forall x \, P(x) \equiv \neg \exists x \, \neg P(x)
   $$
   $$
   \exists x \, P(x) \equiv \neg \forall x \, \neg P(x)
   $$

---

### Kuis Interaktif Subbab 3: Semantik Kuantifikasi: Universal & Eksistensial

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-fol-quiz-subbab-03.html]]

---

## 4. Rekayasa Pengetahuan: Metodologi Penerjemahan Bahasa Alami ke Logika Predikat

Rekayasa pengetahuan (*knowledge engineering*) adalah proses merepresentasikan domain realitas ke dalam aksioma-aksioma logika formal yang dapat diproses oleh mesin inferensi.

---

### 4.1 Aksiomatisasi Domain Kekerabatan (Kinship Domain)

![[ai-fol-kinship-domain-practice-11.png]]

> [!info] 🔍 Analisis Teknis Slide 15: Latihan Translasi Domain Kekerabatan (Kinship)
> Slide di atas mendemonstrasikan perumusan aksioma formal untuk hubungan kekerabatan keluarga:
> 1. *"Ayah adalah orangtua":*
>    $$
>    \forall x, y. \, \text{Ayah}(x, y) \implies \text{Orangtua}(x, y)
>    $$
> 2. *"Hubungan saudara berlaku simetris":*
>    $$
>    \forall x, y. \, \text{Saudara}(x, y) \iff \text{Saudara}(y, x)
>    $$
> 3. *"Ibu adalah orangtua berjenis kelamin perempuan":*
>    $$
>    \forall x, y. \, \text{Ibu}(x, y) \iff \text{Orangtua}(x, y) \land \text{Perempuan}(x)
>    $$
> 4. *"Sepupu adalah anak dari saudara orangtua":*
>    $$
>    \forall x, y. \, \text{Sepupu}(x, y) \iff \exists ox, oy. \, \text{Orangtua}(ox, x) \land \text{Saudara}(ox, oy) \land \text{Orangtua}(oy, y)
>    $$

#### Analisis Rinci Aksioma Kekerabatan dan Batasan Non-Refleksif:
- **Aksioma Ayah:** Menggunakan implikasi ($\implies$) karena menjadi ayah sudah cukup untuk menjadi orangtua, tetapi menjadi orangtua belum tentu ayah (bisa jadi ibu).
- **Aksioma Ibu:** Menggunakan bikondisional ($\iff$) karena relasi ini merupakan definisi lengkap (*definitional equivalence*): seseorang adalah ibu jika dan hanya jika dia adalah orangtua dan berjenis kelamin perempuan.
- **Aksioma Saudara & Batasan Non-Refleksif:** Dalam implementasi nyata, relasi saudara harus menyertakan syarat non-identitas ($x \neq y$), karena seseorang tidak dapat menjadi saudara kandung dari dirinya sendiri:
  $$
  \forall x, y. \, \text{SaudaraKandung}(x, y) \iff (x \neq y \land \exists p. \, \text{Orangtua}(p, x) \land \text{Orangtua}(p, y))
  $$
- **Aksioma Sepupu:** Memperkenalkan dua variabel perantara yang terikat secara eksistensial, yaitu $ox$ (orangtua dari $x$) dan $oy$ (orangtua dari $y$), dengan syarat $ox$ dan $oy$ adalah dua individu yang saling bersaudara.

---

### 4.2 Dekonstruksi Semantik Latihan Penjodohan: Studi Kasus Cat & Big

![[ai-fol-cat-big-matching-puzzle-12.png]]

> [!info] 🔍 Analisis Teknis Slide 17: Studi Kasus Penjodohan Relasi Ukuran dan Kucing
> Slide di atas merupakan studi kasus diskursus analitis untuk menguji pemahaman mendalam tentang interaksi kuantor ($\forall, \exists$) dan konektif ($\land, \lor, \implies$).

Mari kita bedah secara matematis ke-6 formula logika beserta pasangan kalimat bahasa alami yang tepat:

#### 1. $\exists x. \, \text{Big}(x) \land \text{Cat}(x)$
- **Bentuk:** Eksistensial + Konjungsi.
- **Semantik:** Ada setidaknya satu objek di domain yang sekaligus besar dan kucing.
- **Bahasa Alami:** **F. "There is a big cat"** (Ada seekor kucing besar).

#### 2. $\exists x. \, \text{Big}(x) \implies \text{Cat}(x)$
- **Bentuk:** Eksistensial + Implikasi.
- **Transformasi Ekuivalensi:** Karena $\alpha \implies \beta \equiv \neg \alpha \lor \beta$, formula ini setara dengan:
  $$
  \exists x. \, \neg \text{Big}(x) \lor \text{Cat}(x)
  $$
- **Semantik:** Ada setidaknya satu objek yang tidak besar (kecil/bukan besar) ATAU objek tersebut adalah kucing.
- **Bahasa Alami:** **B. "There is a small thing or a cat"** (Ada benda kecil atau kucing).

#### 3. $\exists x. \, \text{Big}(x) \lor \text{Cat}(x)$
- **Bentuk:** Eksistensial + Disjungsi.
- **Semantik:** Ada setidaknya satu objek di domain yang besar atau kucing (atau keduanya).
- **Bahasa Alami:** **H. "There is a big thing or a cat"** (Ada benda besar atau seekor kucing).

#### 4. $\forall x. \, \text{Big}(x) \land \text{Cat}(x)$
- **Bentuk:** Universal + Konjungsi.
- **Semantik:** Setiap objek di seluruh alam semesta tanpa kecuali adalah besar dan merupakan kucing.
- **Bahasa Alami:** **D. "Everything is a big cat"** (Segala sesuatu adalah kucing besar).

#### 5. $\forall x. \, \text{Big}(x) \implies \text{Cat}(x)$
- **Bentuk:** Universal + Implikasi.
- **Semantik:** Untuk setiap objek, jika objek tersebut besar, maka ia pasti kucing. Objek yang tidak besar tidak dibatasi.
- **Bahasa Alami:** **C. "All big things are cats"** (Semua benda besar adalah kucing).
- *Catatan Kritis:* Ini berbeda dengan *"All cats are big"* yang diformulasikan sebagai $\forall x. \, \text{Cat}(x) \implies \text{Big}(x)$.

#### 6. $\forall x. \, \text{Big}(x) \lor \text{Cat}(x)$
- **Bentuk:** Universal + Disjungsi.
- **Semantik:** Setiap objek di alam semesta harus memenuhi setidaknya satu kriteria: berukuran besar atau merupakan kucing.
- **Bahasa Alami:** *"Everything is either big or a cat"* (Segala sesuatu di dunia adalah benda besar atau kucing).

---

### Kuis Interaktif Subbab 4: Rekayasa Pengetahuan Domain Kinship & Translasi

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-fol-quiz-subbab-04.html]]

---

## 5. Teori Model, Ekuivalensi Logika, dan Fondasi Inferensi FOL

---

### 5.1 Semantik Teori Model Formal (Model-Theoretic Semantics)

Dalam logika formal, semantik mendefinisikan hubungan antara kalimat sintaksis dan realitas model dunia nyata.

Sebuah **Model** $M$ dalam First-Order Logic secara formal didefinisikan sebagai pasangan:

$$
M = \langle D, I \rangle
$$

di mana:
- $D$ adalah **Domain Objek (*Domain of Discourse*)**: himpunan tak kosong dari entitas fisik atau abstrak yang ada di dunia wacana ($D = \{d_1, d_2, \dots, d_k\}$).
- $I$ adalah **Fungsi Interpretasi (*Interpretation Function*)**:
  1. Memetakan setiap simbol konstanta $c$ ke objek tertentu di domain: $I(c) \in D$.
  2. Memetakan setiap simbol fungsi $f$ berderajat $n$ ke fungsi konkret: $I(f): D^n \longrightarrow D$.
  3. Memetakan setiap simbol predikat $P$ berderajat $n$ ke relasi himpunan tupel: $I(P) \subseteq D^n$.

Kalimat $S$ dikatakan memuaskan model $M$ ($M \models S$) jika evaluasi kalimat bernilai True di bawah interpretasi $I$. Relasi konsekuensi logis (*Entailment*) didefinisikan secara ketat:

$$
KB \models \alpha \iff \forall M, \, (M \models KB \implies M \models \alpha)
$$

Artinya, dalam setiap dunia yang mungkin di mana basis pengetahuan $KB$ bernilai benar, kalimat $\alpha$ dijamin bernilai benar.

---

### 5.2 Hukum-Hukum Ekuivalensi Logika (Logical Equivalence Laws)

Dua kalimat $\alpha$ dan $\beta$ dikatakan ekuivalen secara logis ($\alpha \equiv \beta$) jika dan hanya jika keduanya memiliki nilai kebenaran yang sama pada setiap model interpretasi yang mungkin:

$$
\alpha \equiv \beta \iff (\alpha \models \beta \quad \text{dan} \quad \beta \models \alpha)
$$

![[ai-fol-logical-equivalence-laws-13.png]]

> [!info] 🔍 Analisis Teknis Slide 18: Katalog Hukum-Hukum Ekuivalensi Logika
> Tabel di atas merangkum 10 hukum ekuivalensi fundamental yang berlaku pada kalkulus logika proposisi dan diperluas ke FOL:
> 1. **Komutativitas (Commutativity):**
>    $$(\alpha \land \beta) \equiv (\beta \land \alpha)$$
>    $$(\alpha \lor \beta) \equiv (\beta \lor \alpha)$$
> 2. **Asosiatifitas (Associativity):**
>    $$((\alpha \land \beta) \land \gamma) \equiv (\alpha \land (\beta \land \gamma))$$
>    $$((\alpha \lor \beta) \lor \gamma) \equiv (\alpha \lor (\beta \lor \gamma))$$
> 3. **Eliminasi Negasi Ganda (Double-Negation Elimination):**
>    $$\neg(\neg \alpha) \equiv \alpha$$
> 4. **Kontraposisi (Contraposition):**
>    $$(\alpha \implies \beta) \equiv (\neg \beta \implies \neg \alpha)$$
> 5. **Eliminasi Implikasi (Implication Elimination):**
>    $$(\alpha \implies \beta) \equiv (\neg \alpha \lor \beta)$$
> 6. **Eliminasi Bikondisional (Biconditional Elimination):**
>    $$(\alpha \iff \beta) \equiv ((\alpha \implies \beta) \land (\beta \implies \alpha))$$
> 7. **Hukum De Morgan (De Morgan's Laws):**
>    $$\neg(\alpha \land \beta) \equiv (\neg \alpha \lor \neg \beta)$$
>    $$\neg(\alpha \lor \beta) \equiv (\neg \alpha \land \neg \beta)$$
> 8. **Distributifitas (Distributivity):**
>    $$(\alpha \land (\beta \lor \gamma)) \equiv ((\alpha \land \beta) \lor (\alpha \land \gamma))$$
>    $$(\alpha \lor (\beta \land \gamma)) \equiv ((\alpha \lor \beta) \land (\alpha \lor \gamma))$$

---

### 5.3 Fondasi Mekanisme Inferensi: Penurunan Universal, Skolemization, dan GMP

Untuk menarik kesimpulan dari basis pengetahuan FOL tanpa harus menguji tabel kebenaran domain yang berukuran tak hingga, sistem inferensi modern memanfaatkan aturan manipulasi simbolik:

#### 1. Penurunan Universal (*Universal Instantiation - UI*)
Jika sebuah sifat berlaku untuk semua objek ($\forall v. \, \alpha$), maka sifat tersebut sah disimpulkan untuk sembarang objek dasar (*ground term*) $g$:
$$
\frac{\forall v. \, \alpha}{\text{SUBST}(\{v / g\}, \alpha)}
$$
*Contoh:* Dari $\forall x. \, \text{Mahasiswa}(x, \text{IPB}) \implies \text{Genius}(x)$, dengan substitusi $\{x / \text{Budi}\}$, kita menurunkan:
$$
\text{Mahasiswa}(\text{Budi}, \text{IPB}) \implies \text{Genius}(\text{Budi})
$$

#### 2. Penurunan Eksistensial (*Existential Instantiation*) & Skolemization
Jika diketahui ada objek yang memenuhi kondisi ($\exists v. \, \alpha$), kita dapat mengeliminasi kuantor eksistensial dengan mengganti variabel tersebut menggunakan sebuah simbol konstanta unik baru $k$ yang belum pernah muncul di basis pengetahuan (**Konstanta Skolem / *Skolem Constant* **):
$$
\frac{\exists v. \, \alpha}{\text{SUBST}(\{v / k\}, \alpha)}
$$
*Contoh:* Dari $\exists x. \, \text{Mahasiswa}(x, \text{IPB}) \land \text{Pintar}(x)$, kita menghasilkan:
$$
\text{Mahasiswa}(K_1, \text{IPB}) \land \text{Pintar}(K_1)
$$
di mana $K_1$ adalah individu baru yang merepresentasikan keberadaan objek tersebut.
Jika variabel eksistensial berada di bawah cakupan kuantor universal (misal: $\forall x \, \exists y. \, \text{Orangtua}(y, x)$), eliminasi kuantor harus menggunakan **Fungsi Skolem (*Skolem Function*)** yang bergantung pada $x$:
$$
\forall x. \, \text{Orangtua}(f_{orangtua}(x), x)
$$

#### 3. Generalized Modus Ponens (GMP) dan Unifikasi
Aturan inferensi utama yang menggerakkan sistem *Forward Chaining* dan *Backward Chaining* adalah Generalized Modus Ponens:
$$
\frac{p_1', p_2', \dots, p_n', \quad (p_1 \land p_2 \land \dots \land p_n \implies q)}{\text{SUBST}(\theta, q)}
$$
di mana $\theta$ adalah penata unifikasi (*Most General Unifier - MGU*) sedemikian rupa sehingga $\text{SUBST}(\theta, p_i') = \text{SUBST}(\theta, p_i)$ untuk seluruh $i$.

---

### Kuis Interaktif Subbab 5: Teori Model, Ekuivalensi Logika & Inferensi

> [!tip] 💡 Simulator Kuis Interaktif (3 Benar/Salah + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[ai-fol-quiz-subbab-05.html]]

---

## Rangkuman Bab: First-Order Logic (FOL)

### Tujuan & Ruang Lingkup
Bab ini telah menyajikan fondasi formal dan metodologi penalaran **First-Order Logic (FOL)** sebagai sistem representasi pengetahuan berbasis deklaratif yang ekspresif. FOL mengatasi keterbatasan keterikatan proposisional melalui pengenalan objek, fungsi, predikat, dan kuantifikasi.

### Matriks Komparasi: Logika Proposisi vs First-Order Logic

| Dimensi Evaluasi | Logika Proposisi (*Propositional Logic*) | Logika Predikat Orde Pertama (*First-Order Logic*) |
| :--- | :--- | :--- |
| **Komitmen Ontologis** | Fakta bernilai biner ($P, Q$) | Fakta, Objek individual, Relasi $n$-ary, dan Fungsi |
| **Komitmen Epistemologis** | Derajat keyakinan biner (True, False, Unknown) | Derajat keyakinan biner (True, False, Unknown) |
| **Ekspresivitas Formal** | Terbatas; tidak mendukung variabel & generalisasi | Sangat tinggi; mendukung kuantor universal ($\forall$) dan eksistensial ($\exists$) |
| **Ukuran Basis Pengetahuan** | $\mathcal{O}(N^2)$ klausa untuk domain $N$ objek | Ringkas; hukum umum ditulis dalam 1 formula berkuantor |
| **Komputabilitas Inferensi** | *Decidable* (NP-Complete via SAT / Model Checking) | *Semidecidable* (Turing-lengkap; pembuktian berhenti jika kalimat terimplikasi) |
| **Unsur Pembangun Kalimat** | Simbol proposisi atomik & perangkai Boolean | Konstanta, Variabel, Fungsi, Term, Predikat, dan Kuantor |

### Matriks Pedoman Pasangan Kuantor dan Konektif Logika

| Kuantor Logika | Konektif Alami yang Wajib Digunakan | Kesalahan Fatal / Jebakan Sintaksis | Konsekuensi Logis Kesalahan |
| :---: | :---: | :---: | :--- |
| **Universal ($\forall$)** | **Implikasi ($\implies$)** | Menggunakan Konjungsi ($\land$) | Menuntut *seluruh objek di alam semesta* memenuhi kondisi; 1 objek di luar subjek membuat kalimat False. |
| **Eksistensial ($\exists$)** | **Konjungsi ($\land$)** | Menggunakan Implikasi ($\implies$) | Memicu *Vacuous Truth*; keberadaan 1 objek di luar subjek ($False \implies Anything$) membuat kalimat True secara sepele. |

---

## 📝 Evaluasi Akhir Bab: Soal Analisis Essay Komprehensif

> [!abstract] Uji Sintesis & Penalaran Mendalam (2 Soal Essay Integratif)
> Evaluasi integratif seluruh topik bab ini. Tuliskan analisis Anda di lembar interaktif berikut lalu bandingkan dengan rubrik penilaian resmi:

![[ai-fol-quiz-essay-akhir-bab.html]]

---

### 📝 Bedah Soal Esai 1 (Kuis FOL Klasik & Latihan Slide): Menjodohkan Formula Kuantor Predikat Big & Cat, Analisis Vacuous Truth, Disjungsi Universal, dan Pembuktian Counterexample

![[ai-fol-latihan-uts-bank-soal-esai-03.png]]
*Gambar 7.14: Tinjauan Soal Latihan Esai Penjodohan Formula Kuantor Predikat Big & Cat pada Antarmuka Latihan AI Quest.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan domain interpretasi semesta berupa objek atau benda non-kosong ($\mathcal{D} = \text{benda}$, $\mathcal{D} \neq \emptyset$) dengan dua predikat logika dasar:
- $\text{Big}(x)$: Objek $x$ berukuran besar.
- $\text{Cat}(x)$: Objek $x$ adalah seekor kucing.

**Konvensi dan Asumsi Operasional:**
1. Sifat *small* (kecil) didefinisikan secara tegas sebagai komplemen atau negasi dari benda besar: $\text{small}(x) \equiv \neg\text{Big}(x)$.
2. Kata hubung *"or"* bersifat inklusif (disjungsi logis $\lor$).
3. Tanda kurung memperjelas ruang lingkup (*scope*) kuantor ke seluruh predikat di dalamnya.

Diberikan **6 Formula First-Order Logic (FOL)**:
1. $\exists x (\text{Big}(x) \land \text{Cat}(x))$
2. $\exists x (\text{Big}(x) \implies \text{Cat}(x))$
3. $\exists x (\text{Big}(x) \lor \text{Cat}(x))$
4. $\forall x (\text{Big}(x) \land \text{Cat}(x))$
5. $\forall x (\text{Big}(x) \implies \text{Cat}(x))$
6. $\forall x (\text{Big}(x) \lor \text{Cat}(x))$

Serta **9 Kalimat Bahasa Alami (A–I)**:
- **A.** *All cats are big.*
- **B.** *There is a small thing or a cat.*
- **C.** *All big things are cats.*
- **D.** *Everything is a big cat.*
- **E.** *All cats are small.*
- **F.** *There is a big cat.*
- **G.** *All small things are cats.*
- **H.** *There is a big thing or a cat.*
- **I.** *Everything is big or a cat.*

**Instruksi Pengerjaan:**
- **A. Menjodohkan:** Pasangkan formula 1–6 dengan kalimat A–I yang ekuivalen (satu formula dapat berpasangan dengan lebih dari satu kalimat; dua kalimat tidak digunakan). Sertakan alasan logis.
- **B. Terjemahkan Balik:** Tuliskan formula FOL untuk 2 kalimat yang tidak digunakan.
- **C. Uji Pemahaman & Analisis Kritis:** Apakah formula 2 menjamin keberadaan kucing? Berikan *counterexample* domain satu objek. Jelaskan perbedaan semantik formula 5 dengan *"All cats are big"*.

---

#### 2. Pembahasan Bagian A: Dekonstruksi Menjodohkan Formula (1–6) dengan Kalimat (A–I)

| No. | Formula FOL | Pasangan Kalimat | Alasan Logis & Penurunan Formal |
| :---: | :--- | :---: | :--- |
| **1** | $\exists x (\text{Big}(x) \land \text{Cat}(x))$ | **F** | Kuantor eksistensial ($\exists$) dipasangkan dengan konjungsi ($\land$) menyatakan ada setidaknya satu objek di semesta yang secara simultan berukuran besar dan merupakan kucing (*"There is a big cat"*). |
| **2** | $\exists x (\text{Big}(x) \implies \text{Cat}(x))$ | **B** | Berdasarkan ekuivalensi implikasi material: $(P \implies Q) \equiv (\neg P \lor Q)$, formula ini menjadi $\exists x (\neg\text{Big}(x) \lor \text{Cat}(x))$. Karena $\neg\text{Big}(x)$ adalah *small thing*, maknanya: *"There is a small thing or a cat"*. |
| **3** | $\exists x (\text{Big}(x) \lor \text{Cat}(x))$ | **H** | Kuantor eksistensial dengan disjungsi menyatakan ada setidaknya satu objek yang berukuran besar ATAU berupa kucing (*"There is a big thing or a cat"*). |
| **4** | $\forall x (\text{Big}(x) \land \text{Cat}(x))$ | **D** | Kuantor universal ($orall$) dengan konjungsi ($\land$) menuntut seluruh objek di alam semesta harus berukuran besar sekaligus merupakan kucing (*"Everything is a big cat"*). |
| **5** | $\forall x (\text{Big}(x) \implies \text{Cat}(x))$ | **C** | Implikasi membatasi subjek pada benda-benda besar. Jika suatu benda besar, maka ia pasti kucing. Objek yang kecil membuat anteseden salah sehingga bernilai benar secara vakum. Maknanya: *"All big things are cats"*. |
| **6** | $\forall x (\text{Big}(x) \lor \text{Cat}(x))$ | **G & I** | Memiliki **dua pasangan valid**: <br/>1. **Kalimat I:** Terjemahan harfiah disjungsi universal (*"Everything is big or a cat"*). <br/>2. **Kalimat G:** Berdasarkan aljabar logika $(P \lor Q) \equiv (\neg P \implies Q)$, formula menjadi $\forall x (\neg\text{Big}(x) \implies \text{Cat}(x))$. Karena $\neg\text{Big}(x)$ adalah *small thing*, maknanya ekuivalen 100% dengan *"All small things are cats"*. |

---

#### 3. Pembahasan Bagian B: Formulasi FOL untuk Dua Kalimat yang Tidak Digunakan
Dua kalimat yang tidak digunakan dalam penjodohan di atas adalah kalimat **A** dan kalimat **E**:

1. **Kalimat A: *"All cats are big"***
   - Subjek yang dibatasi adalah *"cats"* (kucing), sehingga predikat $\text{Cat}(x)$ bertindak sebagai **anteseden**:
     $$\mathbf{\forall x (\text{Cat}(x) \implies \text{Big}(x))}$$
   - *Makna:* Jika suatu objek adalah kucing, maka objek tersebut pasti berukuran besar.

2. **Kalimat E: *"All cats are small"***
   - Subjeknya adalah *"cats"*, dan konsekuennya adalah *"small"* (yaitu $\neg\text{Big}(x)$):
     $$\mathbf{\forall x (\text{Cat}(x) \implies \neg\text{Big}(x))}$$
   - *Makna:* Seluruh kucing berukuran tidak besar (kecil).

---

#### 4. Pembahasan Bagian C: Uji Pemahaman Semantik, Vacuous Truth, & Counterexample

##### 1. Apakah Formula 2 Menjamin Keberadaan Kucing?
> [!caution] Jawaban Tegas: TIDAK MENJAMIN SAMA SEKALI!
> Formula $\exists x (\text{Big}(x) \implies \text{Cat}(x))$ **TIDAK menjamin** bahwa kucing ada di alam semesta. Ini merupakan contoh klasik kelemahan fatal pemasangan kuantor eksistensial ($\exists$) dengan perangkai implikasi ($\implies$).

**Pembuktian Menggunakan Model Counterexample (Satu Objek):**
- Misalkan dunia hanya terdiri dari satu objek tunggal: $\mathcal{D} = \{\text{batu}\}$.
- Pada dunia ini:
  - $\text{Big}(\text{batu}) = \text{False}$ (batu tersebut kecil).
  - $\text{Cat}(\text{batu}) = \text{False}$ (batu jelas bukan kucing).
- Evaluasi nilai kebenaran implikasi untuk objek batu:
  $$\text{Big}(\text{batu}) \implies \text{Cat}(\text{batu}) \quad \equiv \quad \text{False} \implies \text{False} \quad \equiv \quad \mathbf{\text{True}}$$
- Karena terdapat sebuah objek (yaitu batu) yang menghasilkan nilai **True**, maka kalimat eksistensial $\exists x (\text{Big}(x) \implies \text{Cat}(x))$ **terpenuhi dan bernilai BENAR (True)**!
- **Konklusi Kritis:** Formula tersebut bernilai benar pada alam semesta yang sama sekali tidak memiliki kucing. Inilah fenomena ***Vacuous Truth*** pada kuantifikasi eksistensial.

##### 2. Mengapa Formula 5 Berbeda dari Kalimat *"All cats are big"*?
Secara formal, perbedaan keduanya terletak pada **arah relasi inklusi himpunan (anteseden vs konsekuen)**:

```mermaid
flowchart LR
    subgraph S1["Formula 5: ∀x (Big(x) ⇒ Cat(x))"]
        direction TB
        B1["Benda Besar (Big)"] -->|Termuat di dalam| C1["Himpunan Kucing (Cat)"]
        K1["Kucing Kecil Diizinkan Ada!"]
    end
    subgraph S2["Kalimat A: ∀x (Cat(x) ⇒ Big(x))"]
        direction TB
        C2["Himpunan Kucing (Cat)"] -->|Termuat di dalam| B2["Benda Besar (Big)"]
        K2["Kucing Kecil Dilarang Ada!"]
    end
```

- **Formula 5 ($\forall x (\text{Big}(x) \implies \text{Cat}(x))$):**
  - Bermakna: $\text{Big} \subseteq \text{Cat}$ (Himpunan benda besar adalah himpunan bagian dari kucing).
  - Semua benda besar wajib berupa kucing, tetapi **kucing berukuran kecil diizinkan ada** (karena untuk kucing kecil, $\text{Big}(x)=\text{False}$, sehingga implikasinya tetap $\text{True}$).
- **Kalimat A ($\forall x (\text{Cat}(x) \implies \text{Big}(x))$):**
  - Bermakna: $\text{Cat} \subseteq \text{Big}$ (Himpunan kucing adalah himpunan bagian dari benda besar).
  - Setiap kucing wajib berukuran besar. Keberadaan satu ekor saja kucing kecil langsung menggagalkan kebenaran kalimat ini.
- Keduanya merupakan hubungan **konvers (*converse*)** yang tidak ekuivalen secara logika.

---

### 📝 Bedah Soal Esai 2 (Prediksi Ujian / Cakupan Ujian Bab 7 - Bagian 1): Translasi Relasi Bertingkat, Ruang Lingkup (Scope) Kuantor, Fungsi Objek, dan Dekonstruksi Kesalahan Fatal Konjungsi Universal

![[ai-fol-latihan-uts-bank-soal-esai-01.png]]
*Gambar 7.15: Tinjauan Soal Latihan Esai Relasi Bimbingan Dosen-Mahasiswa dan Evaluasi Fungsi Ibu pada Platform AI Quest.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan domain interpretasi $\mathcal{D} = \text{orang}$ (himpunan non-kosong seluruh manusia), dengan predikat dan fungsi:
- $D(x)$: $x$ adalah dosen.
- $M(x)$: $x$ adalah mahasiswa.
- $B(x,y)$: $x$ membimbing $y$ (relasi biner di mana pihak pertama $x$ adalah pembimbing, dan pihak kedua $y$ adalah mahasiswa yang dibimbing).
- $I(x)$: Ibu kandung dari $x$ (sebuah fungsi matematika yang memetakan seseorang $x$ ke objek ibunya).

---

#### 2. Pembahasan Bagian A: Penerjemahan Bahasa Alami ke First-Order Logic

##### Kalimat 1: *"Setiap mahasiswa dibimbing setidaknya satu dosen"*
1. **Analisis Struktur Subjek:** Subjek bersifat universal mencakup seluruh mahasiswa $\to \forall x (M(x) \implies \dots)$.
2. **Analisis Relasi Predikat:** Ada setidaknya satu dosen yang membimbing $x$. Karena $B(\text{pembimbing}, \text{dibimbing})$, maka dosen $y$ membimbing mahasiswa $x$ ditulis sebagai $B(y,x)$.
3. **Formulasi Akhir:**
   $$\mathbf{\forall x (M(x) \implies \exists y (D(y) \land B(y,x)))}$$
   *(Catatan: Lingkup kuantor $\exists y$ berada di dalam $\forall x$, sehingga setiap mahasiswa $x$ boleh memiliki dosen pembimbing $y$ yang berbeda-beda).*

##### Kalimat 2: *"Ada dosen yang membimbing semua mahasiswa"*
1. **Analisis Struktur Subjek:** Keberadaan satu dosen tertentu di tingkat global $\to \exists y (D(y) \land \dots)$.
2. **Analisis Relasi Predikat:** Dosen $y$ tersebut membimbing setiap individu mahasiswa $\to \forall x (M(x) \implies B(y,x))$.
3. **Formulasi Akhir:**
   $$\mathbf{\exists y (D(y) \land \forall x (M(x) \implies B(y,x)))}$$
   *(Catatan: Dosen $y$ ditentukan terlebih dahulu di awal, kemudian dosen yang sama ini membimbing seluruh mahasiswa $x$).*

---

#### 3. Pembahasan Bagian B: Penerjemahan FOL ke Bahasa Manusia dengan Fungsi Objek $I(x)$
Diberikan formula:
$$\forall x (M(x) \implies B(I(x),x))$$

##### 1. Translasi Presisi Bahasa Indonesia:
> **"Ibu dari setiap mahasiswa membimbing mahasiswa tersebut."**  
> *(Atau: "Setiap mahasiswa dibimbing oleh ibunya sendiri").*

##### 2. Evaluasi Kritis: Apakah Formula Tersebut Menyatakan Ibu Setiap Mahasiswa adalah Dosen?
> [!important] JAWABAN: TIDAK MENYATAKAN IBU ADALAH DOSEN!
> Formula di atas **sama sekali TIDAK menyatakan** bahwa ibu dari setiap mahasiswa berprofesi sebagai dosen.

**Argumen Logika Formal:**
- Di dalam formula tersebut, hanya terdapat predikat bimbingan $B(I(x), x)$.
- Tidak terdapat predikat $D(I(x))$ yang menyematkan sifat dosen pada objek $I(x)$.
- Dalam First-Order Logic, siapa pun objek yang menempati posisi argumen pertama pada predikat $B$ sah bertindak sebagai pembimbing dalam relasi tersebut, terlepas dari apakah ia dosen atau bukan. Jika ingin mensyaratkan ibunya adalah dosen, formula wajib ditulis:
  $$\forall x (M(x) \implies (D(I(x)) \land B(I(x),x)))$$

---

#### 4. Pembahasan Bagian C: Taksonomi dan Klasifikasi Jenis Ekspresi Formal FOL

| Simbol / Ekspresi | Kategori Sintaksis | Karakteristik Teknis & Alasan Teoretis |
| :--- | :--- | :--- |
| $\mathbf{I(x)}$ | **Term (Suku)** | Merupakan suku fungsi (*functional term*). Suku ini **tidak memiliki nilai kebenaran (*True/False*)**, melainkan merujuk ke suatu **objek** konkret di dalam domain (yaitu seorang individu wanita yang merupakan ibu dari $x$). |
| $\mathbf{D(I(x))}$ | **Formula Atomik (Atomic Formula)** | Terbentuk dari simbol predikat $D$ yang diterapkan pada sebuah suku $I(x)$. Formula ini menyatakan suatu relasi/fakta ("Ibu dari $x$ adalah dosen"). Memiliki variabel bebas (*free variable*) $x$, sehingga nilainya bergantung pada substitusi nilai $x$. |
| $\mathbf{\forall x D(x)}$ | **Kalimat Tertutup (Closed Sentence / Sentence)** | Merupakan formula lengkap di mana seluruh variabel ($x$) terikat (*bound*) secara penuh oleh kuantor universal $orall$. Ekspresi ini memiliki nilai kebenaran pasti (**True** atau **False**) dalam setiap interpretasi model. |

---

#### 5. Pembahasan Bagian D: Analisis Kesalahan Fatal — Mengapa Konjungsi dalam Lingkup $orall$ Terlalu Kuat?
Seorang mahasiswa mengusulkan formula berikut untuk menerjemahkan *"Setiap mahasiswa dibimbing setidaknya satu dosen"*:
$$\forall x \Big( M(x) \land \exists y (D(y) \land B(y,x)) \Big)$$

**Analisis Dekonstruksi Kesalahan Fatal:**
1. Formula ini menempatkan perangkai **konjungsi ($\land$)** tepat di bawah naungan kuantor **universal ($orall x$)**.
2. Berdasarkan semantik formal $orall$, sebuah kalimat universal konjungtif bernilai Benar jika dan hanya jika **seluruh individu di alam semesta secara simultan** memenuhi kedua sisi konjungsi.
3. Karena domain semesta pembicaraan adalah **seluruh orang** (mencakup mahasiswa, dosen, staf kebersihan, rektor, hingga warga umum), formula di atas menuntut bahwa:
   - *"Setiap orang di dunia adalah mahasiswa"* ($M(x) = \text{True}$ untuk seluruh orang).
   - *"Setiap orang di dunia dibimbing oleh dosen."*
4. **Akibat Keruntuhan Logis:** Jika di dunia nyata terdapat **satu orang saja** yang bukan mahasiswa (misalnya seorang dosen bernama Pak Budi, di mana $M(\text{Budi}) = \text{False}$), maka seluruh kalimat universal tersebut **langsung runtuh menjadi SALAH (False)**!
5. Inilah alasan mengapa kuantor universal $orall$ **wajib** menggunakan perangkai **implikasi ($\implies$)**: agar predikat hanya dievaluasi pada objek-objek yang memenuhi kualifikasi sebagai mahasiswa, sementara objek non-mahasiswa diabaikan secara aman melalui prinsip *Vacuous Truth*.

---

### 📝 Bedah Soal Esai 3 (Prediksi Ujian / Cakupan Ujian Bab 7 - Bagian 2): Menjodohkan Kuantor Tunggal & Jamak, Dualitas De Morgan, Urgensi Dependensi Kuantor (∀x∃y vs ∃y∀x), dan Kebenaran Vakum

![[ai-fol-latihan-uts-bank-soal-esai-02.png]]
*Gambar 7.16: Tinjauan Soal Latihan Esai Menjodohkan Kuantor Kelulusan Mahasiswa dan Relasi Kenal pada Platform AI Quest.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan domain interpretasi $\mathcal{D} = \text{orang}$ (non-kosong) dengan predikat:
- $M(x)$: $x$ adalah mahasiswa.
- $L(x)$: $x$ lulus.
- $K(x,y)$: $x$ mengenal $y$ (relasi mengenal diri sendiri diperbolehkan, artinya kondisi $x = y$ valid).

Diberikan **5 Formula**:
1. $\forall x (M(x) \implies L(x))$
2. $\exists x (M(x) \land \neg L(x))$
3. $\forall x \exists y K(x,y)$
4. $\exists y \forall x K(x,y)$
5. $\forall x (M(x) \implies \neg L(x))$

Serta **5 Kalimat Pilihan (A–E)**:
- **A.** Ada orang yang dikenal oleh semua orang.
- **B.** Tidak ada mahasiswa yang lulus.
- **C.** Semua mahasiswa lulus.
- **D.** Setiap orang mengenal setidaknya satu orang.
- **E.** Ada mahasiswa yang tidak lulus.

---

#### 2. Pembahasan Bagian A: Pasangan Menjodohkan yang Tepat

| No. | Formula FOL | Pasangan Kalimat | Justifikasi Semantik Formal |
| :---: | :--- | :---: | :--- |
| **1** | $\forall x (M(x) \implies L(x))$ | **C** | *"Semua mahasiswa lulus."* Bentuk kanonikal kuantifikasi universal untuk semua objek yang memenuhi sifat mahasiswa. |
| **2** | $\exists x (M(x) \land \neg L(x))$ | **E** | *"Ada mahasiswa yang tidak lulus."* Bentuk kanonikal kuantifikasi eksistensial yang membuktikan adanya pengecualian. |
| **3** | $\forall x \exists y K(x,y)$ | **D** | *"Setiap orang mengenal setidaknya satu orang."* Variabel yang dikenal ($y$) bergantung pada siapa yang mengenal ($x$). |
| **4** | $\exists y \forall x K(x,y)$ | **A** | *"Ada orang yang dikenal oleh semua orang."* Menuntut satu objek $y$ yang sama diakui oleh seluruh populasi. |
| **5** | $\forall x (M(x) \implies \neg L(x))$ | **B** | *"Tidak ada mahasiswa yang lulus."* Secara harfiah: jika seseorang mahasiswa, ia pasti tidak lulus (tingkat kelulusan $0\%$). |

---

#### 3. Pembahasan Bagian B: Analisis Komparasi Teoretis Mendalam

##### 1. Perbedaan Mendasar Formula 2 vs Formula 5:
- **Formula 2 ($\exists x (M(x) \land \neg L(x))$):**
  - Menggunakan kuantor **eksistensial ($\exists$)**.
  - Menyatakan adanya **setidaknya satu** mahasiswa yang tidak lulus.
  - Formula ini **tetap mengizinkan mahasiswa lain untuk lulus** (misalnya dari 100 mahasiswa, 99 orang lulus dan 1 orang tidak lulus).
  - Formula ini memberikan **jaminan ontologis** bahwa mahasiswa ada di dunia nyata ($\{x \mid M(x)\} \neq \emptyset$).
- **Formula 5 ($\forall x (M(x) \implies \neg L(x))$):**
  - Menggunakan kuantor **universal ($orall$)**.
  - Menyatakan klaim mutlak bahwa **seluruh mahasiswa tanpa kecuali gagal lulus** (tidak ada satupun mahasiswa yang lulus).
  - Formula ini bernilai **BENAR secara vakum (*vacuously true*)** apabila di dalam universitas tersebut tidak ada mahasiswa sama sekali!

##### 2. Perbedaan Mendasar Formula 3 vs Formula 4 (Dependensi Kuantor Skolem):
Perbedaan kedua formula ini mendemonstrasikan prinsip **non-komutativitas kuantor campuran** ($orall \exists 
ot\equiv \exists orall$):

```mermaid
flowchart TD
    subgraph F3["Formula 3: ∀x ∃y K(x,y) — Dependensi Lokal"]
        direction LR
        x1["Orang x1 (Ali)"] -->|Kenal| y1["y1 (Budi)"]
        x2["Orang x2 (Siti)"] -->|Kenal| y2["y2 (Citra)"]
        x3["Orang x3 (Dodi)"] -->|Kenal| y3["y3 (Dodi sendiri)"]
    end
    subgraph F4["Formula 4: ∃y ∀x K(x,y) — Titik Konvergensi Global"]
        direction LR
        xa["Ali"] -->|Kenal| Ystar["Y* (Rektor / Selebritas)"]
        xb["Siti"] -->|Kenal| Ystar
        xc["Dodi"] -->|Kenal| Ystar
    end
```

- **Pada Formula 3 ($\forall x \exists y K(x,y)$):**
  - Kuantor $\exists y$ berada di dalam jangkauan $\forall x$.
  - Nilai $y$ merupakan fungsi dari $x$ ($y = f(x)$, *fungsi Skolem*).
  - Setiap orang $x$ diperbolehkan mengenal orang yang berbeda-beda.
- **Pada Formula 4 ($\exists y \forall x K(x,y)$):**
  - Kuantor $\exists y$ mendahului $\forall x$.
  - Objek $y$ harus ditentukan di awal sebagai satu entitas tunggal yang konstan ($y = c_0$, *konstanta Skolem*).
  - Menuntut adanya **satu figur universal yang sama** (seperti tokoh publik atau rektor) yang dikenal oleh seluruh anggota semesta.

---

#### 4. Pembahasan Bagian C: Sintaks Negasi Formal & Teori Model Vakum

##### 1. Penurunan Formal Negasi Formula 1 Tanpa Tanda Negasi di Depan Kuantor:
Kita akan menurunkan negasi dari formula $\forall x (M(x) \implies L(x))$ menggunakan hukum-hukum ekuivalensi logika:
$$\begin{aligned}
\neg \left[ \forall x (M(x) \implies L(x)) \right] &\equiv \exists x \neg (M(x) \implies L(x)) && \text{(Hukum De Morgan Kuantor)} \\
&\equiv \exists x \neg (\neg M(x) \lor L(x)) && \text{(Definisi Implikasi Material)} \\
&\equiv \exists x (\neg\neg M(x) \land \neg L(x)) && \text{(Hukum De Morgan Proposisi)} \\
&\equiv \mathbf{\exists x (M(x) \land \neg L(x))} && \text{(Hukum Negasi Ganda)}
\end{aligned}$$
*Hasil penurunan formal ini membuktikan secara matematis bahwa negasi dari Formula 1 identik secara tepat dengan **Formula 2**!*

##### 2. Apakah Formula 1 Membuktikan Bahwa Mahasiswa Ada?
> [!caution] JAWABAN TEGAS: TIDAK MEMBUKTIKAN!
> Formula $\forall x (M(x) \implies L(x))$ **TIDAK membuktikan** bahwa mahasiswa ada di dunia nyata.

**Alasan Matematis Berdasarkan Teori Model:**
- Dalam semantik First-Order Logic, kalimat implikasi universal bernilai **BENAR (True)** pada interpretasi model di mana himpunan ekstensi mahasiswa kosong ($\mathcal{I}(M) = \emptyset$).
- Jika di dunia tidak ada satu pun mahasiswa, maka untuk setiap individu $d \in \mathcal{D}$, premis $M(d)$ bernilai **False**.
- Sesuai tabel kebenaran implikasi: $\text{False} \implies \text{Anything} \equiv \mathbf{\text{True}}$.
- Oleh karena itu, kalimat *"Semua mahasiswa lulus"* bernilai **True secara vakum (*Vacuous Truth*)** di universitas yang tidak memiliki mahasiswa sama sekali. Formula ini tidak membawa komitmen ontologis atas keberadaan objek subjeknya.

---

### 📝 Bedah Soal Esai 4 (Latihan Soal Kating / Kata Bg Steven - Bagian 1): Penerjemahan Domain Civitas Akademika ke FOL, Konseptual Skolemization, dan Non-Komutativitas Urutan Kuantor

![[ai-fol-latihan-uts-bank-soal-esai-04.png]]
*Gambar 7.17: Tinjauan Soal Latihan Esai Kating Civitas Akademika dan Relasi Bimbingan Dosen-Mahasiswa pada Platform AI Quest.*

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan domain semesta pembicaraan $\mathcal{D} = \text{orang}$ dengan spesifikasi predikat:
- $M(x)$: $x$ adalah mahasiswa.
- $C(x)$: $x$ cerdas.
- $D(y)$: $y$ adalah dosen.
- $B(x,y)$: $x$ dibimbing oleh $y$ (pihak pertama $x$ adalah mahasiswa yang dibimbing, dan pihak kedua $y$ adalah dosen pembimbing).

**Tugas Evaluasi:**
1. Terjemahkan: *"Semua mahasiswa cerdas."*
2. Terjemahkan: *"Ada mahasiswa yang tidak cerdas."*
3. Terjemahkan: *"Setiap mahasiswa dibimbing setidaknya satu dosen."*
4. Terjemahkan: *"Ada satu dosen yang membimbing semua mahasiswa."*
5. Jelaskan perbedaan mendasar urutan kuantor pada nomor 3 dan nomor 4!

---

#### 2. Pembahasan Translasi Bahasa Alami ke Logika Predikat (Nomor 1–4)

1. **Kalimat 1: *"Semua mahasiswa cerdas"***
   - Subjek dibatasi pada mahasiswa, predikatnya cerdas:
     $$\mathbf{\forall x (M(x) \implies C(x))}$$
   - *Prinsip:* Kuantor $orall$ berpasangan secara alami dengan implikasi $\implies$.

2. **Kalimat 2: *"Ada mahasiswa yang tidak cerdas"***
   - Kuantor eksistensial yang membuktikan adanya pengecualian:
     $$\mathbf{\exists x (M(x) \land \neg C(x))}$$
   - *Prinsip:* Kuantor $\exists$ berpasangan secara alami dengan konjungsi $\land$.

3. **Kalimat 3: *"Setiap mahasiswa dibimbing setidaknya satu dosen"***
   - Setiap mahasiswa $x$ memiliki setidaknya satu dosen $y$ yang membimbingnya:
     $$\mathbf{\forall x (M(x) \implies \exists y (D(y) \land B(x,y)))}$$

4. **Kalimat 4: *"Ada satu dosen yang membimbing semua mahasiswa"***
   - Ada seorang dosen $y$ tertentu yang membimbing seluruh mahasiswa $x$:
     $$\mathbf{\exists y (D(y) \land \forall x (M(x) \implies B(x,y)))}$$

---

#### 3. Analisis Mendalam Perbedaan Urutan Kuantor (Nomor 3 vs Nomor 4)

##### Dekonstruksi Skolemization dan Ruang Lingkup (*Scope*):
- **Pada Nomor 3 ($\forall x \dots \exists y$):**
  - Kuantor $\exists y$ berada di dalam *scope* $\forall x$.
  - Variabel $y$ bergantung secara fungsional pada $x$: $y = f(x)$.
  - **Interpretasi Semantik:** Setiap mahasiswa berhak memiliki dosen pembimbing yang berbeda-beda. Mahasiswa A dibimbing oleh Dosen X, sedangkan Mahasiswa B dibimbing oleh Dosen Y. Kondisi ini merefleksikan alur bimbingan normal di perguruan tinggi.
- **Pada Nomor 4 ($\exists y \dots \forall x$):**
  - Kuantor $\exists y$ mendahului $\forall x$.
  - Variabel $y$ independen terhadap $x$, dan bertindak sebagai konstanta global: $y = c_0$.
  - **Interpretasi Semantik:** Menuntut adanya **satu orang dosen tunggal super-sibuk** yang memegang bimbingan dari seluruh mahasiswa yang ada di perguruan tinggi tersebut tanpa terkecuali.
- **Catatan Semantik Frasa *"Ada satu"*:*
  Dalam First-Order Logic standar, kuantor $\exists y$ merepresentasikan *"ada setidaknya satu"* ($\ge 1$), bukan *"tepat satu"* ($= 1$). Jika ada dua dosen yang masing-masing membimbing semua mahasiswa, formula nomor 4 tetap bernilai **True**.

---

### 📝 Bedah Soal Esai 5 (Latihan Soal Kating / Kata Bg Steven - Bagian 2): Komparasi Kuantor Negasi Universal vs Eksistensial Negasi, Relasi Mengenal Refleksif, dan Semantik Scope Dependen

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan domain semesta $\mathcal{D} = \text{orang}$ dengan predikat:
- $M(x)$: $x$ adalah mahasiswa.
- $L(x)$: $x$ lulus.
- $K(x,y)$: $x$ mengenal $y$.

Diberikan empat formula evaluasi:
1. $\forall x (M(x) \implies L(x))$
2. $\neg \forall x (M(x) \implies L(x))$
3. $\forall x \exists y K(x,y)$
4. $\exists y \forall x K(x,y)$

---

#### 2. Pembahasan Translasi Bahasa Alami dan Komparasi Semantik

| No. | Formula FOL | Terjemahan Bahasa Indonesia | Analisis Semantik & Dampak Penafsiran |
| :---: | :--- | :--- | :--- |
| **1** | $\forall x (M(x) \implies L(x))$ | **Semua mahasiswa lulus.** | Klaim universal afirmatif: kelulusan $100\%$ bagi setiap objek berstatus mahasiswa. |
| **2** | $\neg \forall x (M(x) \implies L(x))$ | **Tidak semua mahasiswa lulus.** | Penyangkalan terhadap klaim kelulusan penuh. Menegaskan ada setidaknya satu mahasiswa yang gagal lulus. |
| **3** | $\forall x \exists y K(x,y)$ | **Setiap orang mengenal setidaknya satu orang.** | Setiap orang memiliki relasi kenal ke seseorang; orang yang dikenal boleh berbeda untuk setiap subjek. |
| **4** | $\exists y \forall x K(x,y)$ | **Ada orang yang dikenal oleh semua orang.** | Terdapat satu figur sentral yang dikenal oleh seluruh populasi di alam semesta. |

---

#### 3. Penurunan Bentuk Ekuivalen Nomor 2 Menggunakan Kuantor $\exists$
Melalui transformasi aljabar logika De Morgan:
$$\begin{aligned}
\neg \forall x (M(x) \implies L(x)) &\equiv \exists x \neg (M(x) \implies L(x)) \\
&\equiv \exists x \neg (\neg M(x) \lor L(x)) \\
&\equiv \mathbf{\exists x (M(x) \land \neg L(x))}
\end{aligned}$$

> [!warning] Distingsi Logis yang Sering Menjebak Mahasiswa
> Kalimat *"Tidak semua mahasiswa lulus"* ($
egorall x (M(x) \implies L(x)) \equiv \exists x (M(x) \land 
eg L(x))$) **SANGAT BERBEDA** dengan *"Semua mahasiswa tidak lulus"* ($orall x (M(x) \implies 
eg L(x))$).
> - Kalimat pertama hanya menuntut **adanya setidaknya 1 orang** yang gagal (99 orang lainnya boleh lulus).
> - Kalimat kedua menuntut **seluruh populasi** gagal lulus ($0\%$ tingkat kelulusan).

---

#### 4. Evaluasi Syarat Identitas Objek & Relasi Mengenal Diri Sendiri (Refleksif)

##### 1. Apakah Nomor 3 Mengharuskan Orang $y$ yang Sama?
**Tidak.** Karena kuantor eksistensial $\exists y$ berada di dalam pengaruh kuantor universal $\forall x$, nilai $y$ terikat secara lokal pada nilai $x$ yang sedang dievaluasi ($y = f(x)$). Setiap subjek $x$ bebas memiliki pasangan kenalan $y$ yang berbeda.

##### 2. Apakah Seseorang Diperbolehkan Mengenal Dirinya Sendiri ($x = y$)?
**Ya, sepenuhnya diperbolehkan.**
- Dalam semantik standar First-Order Logic, variabel $x$ dan $y$ yang berbeda nama tidak menyiratkan bahwa kedua variabel tersebut harus merujuk pada objek fisik yang berbeda. Keduanya dapat dipetakan pada entitas yang sama ($x = y$).
- Karena formula tidak memuat klausul konstrain non-refleksif $\neg(x = y)$, seseorang yang hanya mengenal dirinya sendiri ($K(\text{Ali}, \text{Ali}) = \text{True}$) tetap membuat kondisi formula $\forall x \exists y K(x,y)$ **terpenuhi secara sah**.

---

### 📝 Bedah Soal Esai 6 (Bank Soal Resmi UTS 2025/2026 — KPR): Translasi Sintaks First-Order Logic ke Bahasa Manusia, Relasi Identitas Non-Refleksif (x ≠ y), dan Analisis Bebas Vakum

#### 1. Deskripsi Persoalan dan Parameter Masalah
Diberikan 4 ekspresi sintaks First-Order Logic (FOL) resmi dari berkas ujian UTS Departemen Ilmu Komputer IPB:
- **a.** $\forall x (\text{Mahasiswa}(x) \implies \text{Pintar}(x))$
- **b.** $\exists x \text{Mahasiswa}(x)$
- **c.** $\exists x (\text{Mahasiswa}(x) \land \text{Pintar}(x))$
- **d.** $\forall x (\text{Mahasiswa}(x) \implies \exists y (\text{Mahasiswa}(y) \land \neg(x=y) \land \text{Mencintai}(x,y)))$

---

#### 2. Tabel Translasi Lengkap dan Analisis Semantik Presisi

| Bagian | Formula Sintaks FOL | Translasi Bahasa Indonesia Resmi | Analisis Semantik & Implikasi Kritis |
| :---: | :--- | :--- | :--- |
| **a** | $\forall x (\text{Mahasiswa}(x) \implies \text{Pintar}(x))$ | **Semua mahasiswa pintar.** | Bentuk implikasi universal. **Tidak menjamin** keberadaan mahasiswa di dunia nyata (bernilai True secara vakum jika mahasiswa nihil). |
| **b** | $\exists x \text{Mahasiswa}(x)$ | **Ada setidaknya satu mahasiswa.** | Penegasan ontologis eksistensial murni. Menjamin bahwa populasi himpunan mahasiswa tidak kosong ($\ge 1$). |
| **c** | $\exists x (\text{Mahasiswa}(x) \land \text{Pintar}(x))$ | **Ada setidaknya satu mahasiswa yang pintar.** | Kuantor eksistensial dengan konjungsi. Membuktikan secara simultan keberadaan mahasiswa dan kepintarannya. |
| **d** | $\forall x (\text{Mahasiswa}(x) \implies \exists y (\text{Mahasiswa}(y) \land \neg(x=y) \land \text{Mencintai}(x,y)))$ | **Setiap mahasiswa mencintai setidaknya satu mahasiswa lain yang berbeda dari dirinya sendiri.** | Relasi biner antarmahasiswa dengan syarat ketat non-refleksif $
eg(x=y)$. |

---

#### 3. Bedah Kritis Klausa Identitas $
eg(x = y)$ dan Karakteristik Relasi pada Bagian (d)

##### 1. Urgensi Klausa Identitas $
eg(x = y)$ (Syarat Non-Refleksif):
- Tanpa klausul $\neg(x = y)$, seorang mahasiswa narsis yang mencintai dirinya sendiri ($\text{Mencintai}(\text{Ali}, \text{Ali})$) akan memenuhi kondisi $\exists y$.
- Kehadiran klausul $\neg(x = y)$ secara eksplisit memaksa bahwa objek yang dicintai ($y$) **bukanlah individu yang sama dengan subjek ($x$)**.

##### 2. Analisis Kebutuhan Kardinalitas Minimum Mahasiswa:
- Formula (d) menuntut bahwa jika terdapat mahasiswa di dalam domain semesta, maka **populasi mahasiswa minimal berjumlah 2 orang** ($|\text{Mahasiswa}| \ge 2$).
- Jika di suatu dunia hanya terdapat tepat 1 orang mahasiswa tunggal, maka formula (d) **dipastikan bernilai SALAH (False)**, karena mahasiswa tunggal tersebut tidak mungkin menemukan mahasiswa lain yang memenuhi syarat $\neg(x=y)$.

##### 3. Karakteristik Asimetri Relasi:
- Formula (d) hanya mensyaratkan bahwa mahasiswa $x$ mencintai mahasiswa $y$ ($\text{Mencintai}(x,y)$).
- Formula ini **sama sekali TIDAK menuntut adanya cinta timbal balik** (tidak mensyaratkan $\text{Mencintai}(y,x)$). Relasi cinta yang bertepuk sebelah tangan sepenuhnya sah memenuhi formula ini.

---

## Peta Konsep: First-Order Logic (FOL)

```mermaid
flowchart TD
    Root["<b>First-Order Logic (FOL)</b>"]

    %% Branch 1: Ontological Foundations & Limits of Propositional Logic
    Root --> B1["<b>1. Fondasi Ontologis & Batasan Proposisi</b>"]
    B1 --> B1_1["<b>Batasan Logika Proposisi</b><br/>- Kurang daya ekspresif (lack of expressive power)<br/>- Proliferasi klausa kombinatorial O(N^2)<br/>- Tidak mampu menyatakan generalisasi objek & waktu"]
    B1 --> B1_2["<b>Komitmen Ontologis FOL</b><br/>- Objek: entitas konkret/abstrak di alam semesta<br/>- Relasi: relasi n-ary dan properti unary antar objek<br/>- Fungsi: pemetaan objek ke tepat satu objek lain"]
    B1 --> B1_3["<b>Komitmen Epistemologis</b><br/>- Status keyakinan diskrit (True, False, Unknown)<br/>- Berbeda dengan Teori Probabilitas [0, 1]"]

    %% Branch 2: Syntax of FOL
    Root --> B2["<b>2. Sintaksis Formal FOL</b>"]
    B2 --> B2_1["<b>Suku (Terms)</b><br/>- Konstanta: Fred, Japan, IPB, KingJohn<br/>- Variabel: x, y, z (objek sembarang)<br/>- Fungsi: Mother-of(x), LeftLeg(y) (pemetaan objek)"]
    B2 --> B2_2["<b>Kalimat Atomik (Atomic Sentences)</b><br/>- Predicate(term1, ..., termn)<br/>- Relasi kesamaan identitas: term1 = term2<br/>- Menghasilkan nilai kebenaran Boolean"]
    B2 --> B2_3["<b>Kalimat Kompleks</b><br/>- Penggabungan kalimat via konektif Boolean<br/>- Negasi, Konjungsi, Disjungsi, Implikasi, Bikondisional"]

    %% Branch 3: Semantics of Quantification
    Root --> B3["<b>3. Semantik Kuantifikasi</b>"]
    B3 --> B3_1["<b>Kuantor Universal (∀)</b><br/>- Menyatakan berlaku untuk semua elemen domain<br/>- Pasangan alami: Implikasi (⇒)<br/>- Jebakan ∧: membuat kalimat terlalu restriktif/salah"]
    B3 --> B3_2["<b>Kuantor Eksistensial (∃)</b><br/>- Menyatakan ada setidaknya satu objek yang memenuhi<br/>- Pasangan alami: Konjungsi (∧)<br/>- Jebakan ⇒: memicu kebenaran hampa (Vacuous Truth)"]
    B3 --> B3_3["<b>Kuantifikasi Jamak & De Morgan</b><br/>- Komutatif untuk kuantor sejenis (∀x,y dan ∃x,y)<br/>- Non-komutatif untuk kuantor campuran (∃x∀y ≠ ∀y∃x)<br/>- Dualitas De Morgan: ¬∀x P(x) ≡ ∃x ¬P(x)"]

    %% Branch 4: Knowledge Engineering & Translation
    Root --> B4["<b>4. Rekayasa Pengetahuan & Translasi</b>"]
    B4 --> B4_1["<b>Aksiomatisasi Domain Kinship</b><br/>- Ayah: Ayah(x,y) ⇒ Orangtua(x,y)<br/>- Simetri Saudara: Saudara(x,y) ⇔ Saudara(y,x)<br/>- Definisi Ibu: Orangtua(x,y) ∧ Perempuan(x)<br/>- Definisi Sepupu via variabel terikat ∃ox, oy"]
    B4 --> B4_2["<b>Studi Kasus Penjodohan Cat & Big</b><br/>- ∃x (Big ∧ Cat): There is a big cat<br/>- ∃x (Big ⇒ Cat): There is a small thing or a cat<br/>- ∀x (Big ⇒ Cat): All big things are cats<br/>- ∀x (Big ∧ Cat): Everything is a big cat"]

    %% Branch 5: Model Theory & Inference Foundations
    Root --> B5["<b>5. Teori Model & Fondasi Inferensi</b>"]
    B5 --> B5_1["<b>Semantik Teori Model</b><br/>- Model M = ⟨D, I⟩ (Domain Objek & Interpretasi)<br/>- Entailment formal: KB ⊨ α pada seluruh model M"]
    B5 --> B5_2["<b>Hukum Ekuivalensi Logika</b><br/>- Komutatif, Asosiatif, Distributif, De Morgan<br/>- Eliminasi Implikasi: (α ⇒ β) ≡ (¬α ∨ β)<br/>- Kontraposisi: (α ⇒ β) ≡ (¬β ⇒ ¬α)"]
    B5 --> B5_3["<b>Mekanisme Inferensi Deduktif</b><br/>- Universal Instantiation (UI) via substitusi ground term<br/>- Existential Instantiation & Skolemization (Konstanta/Fungsi Skolem)<br/>- Generalized Modus Ponens (GMP) & Unifikasi (MGU)"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px,color:#1e293b
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#1e293b
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#1e293b
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px,color:#1e293b
    style B5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px,color:#1e293b
```

---

## 🏷️ Tag & Link Terkait Kuliah 07

- `#kecerdasan-buatan` `#kuliah-ai` `#first-order-logic` `#fol` `#predicate-logic` `#quantification` `#universal-quantifier` `#existential-quantifier` `#model-theory` `#knowledge-engineering` `#kinship-domain` `#skolemization` `#logical-equivalence` `#aima` `#cs188`
- Catatan modul perkuliahan: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul AI]], [[#📚 Kuliah 01: Pengenalan Kecerdasan Buatan (Introduction to Artificial Intelligence)|Kuliah 01: Pengenalan AI]], [[#📚 Kuliah 02: Intelligent Agents (Agen Cerdas)|Kuliah 02: Intelligent Agents]], [[#📚 Kuliah 03: Penelusuran (Uninformed / Blind Search)|Kuliah 03: Penelusuran Buta]], [[#📚 Kuliah 04: Penelusuran Terbimbing (Informed / Heuristic Search)|Kuliah 04: Penelusuran Terbimbing]], [[#📚 Kuliah 05: Masalah Kepuasan Kendala (Constraint Satisfaction Problems - CSP)|Kuliah 05: Masalah Kepuasan Kendala (CSP)]], [[#📚 Kuliah 06: Agen Berbasis Logika dan Logika Proposisi (Logical Agents & Propositional Logic)|Kuliah 06: Logical Agents dan Propositional Logic]]
- Catatan lintas mata kuliah: [[K1-K7|Catatan Sistem Informasi]], [[Sistem Operasi|Catatan Sistem Operasi]], [[Sesi UTS_Analgor|Catatan Analisis Algoritma]], [[Sesi UTS_KDJK|Catatan Jaringan Komputer]]
