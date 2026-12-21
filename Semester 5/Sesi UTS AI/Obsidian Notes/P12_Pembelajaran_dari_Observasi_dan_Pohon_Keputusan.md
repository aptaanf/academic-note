---
title: "Pembelajaran dari Observasi dan Pohon Keputusan (Decision Tree): Inductive Learning, Entropi Informasi Shannon, Algoritma ID3, dan Pembentukan Aturan Produksi"
course: "Kecerdasan Buatan"
meeting: "P12"
aliases:
  - "P12_Pembelajaran_dari_Observasi"
  - "P12_Decision_Tree"
  - "P12_Learning_from_Observations"
  - "Pohon Keputusan"
  - "Decision Tree"
  - "ID3 Algorithm"
tags:
  - course/kecerdasan-buatan
  - type/lecture-notes
  - semester-5
date_created: 2026-11-18
---

# P12: Pembelajaran dari Observasi & Pohon Keputusan (Decision Tree): Paradigma Inductive Learning, Entropi Informasi Shannon, Algoritma ID3, dan Ekstraksi Aturan Produksi

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P11_Jaringan_Bayesian|P11: Jaringan Bayesian (Bayesian Network)]] | 🏠 **Index Matkul:** [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ **Selanjutnya:** [[P13_Kecerdasan_Buatan|P13: Pertemuan Selanjutnya]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 12 (P12) ini menyajikan telaah teoritis dan analitis yang komprehensif mengenai **Pembelajaran dari Observasi (*Learning from Observations*)** dan **Pohon Keputusan (*Decision Tree*)**, sebuah tonggak fundamental dalam rumpun *Machine Learning* simbolik dan inferensi induktif (*inductive inference*). Materi ini merujuk secara mendalam pada teks kanonikal **Stuart Russell & Peter Norvig (*Artificial Intelligence: A Modern Approach, Chapters 18 & 19*)**, karya monumental **Claude Shannon (1949)** mengenai Teori Informasi Matematika, serta algoritma pemelajaran pohon keputusan klasik **ID3 (*Iterative Dichotomiser 3*)** yang diperkenalkan oleh **J. Ross Quinlan (1986)**.
>
> Diskusi dibuka dengan menelaah hakikat *Machine Learning* sebagai kapabilitas adaptif sistem komputer untuk meningkatkan performansi dan efisiensinya berdasarkan data masukan atau akumulasi pengalaman penyelesaian masalah masa lalu. Diberikan rasionalisasi mengapa agen harus belajar: ketidakmampuan manusia (perancang) dalam mengantisipasi seluruh kemungkinan kondisi lingkungan masa depan (*non-stationary environments*) serta keterbatasan perancang dalam mendefinisikan aturan secara manual (*knowledge acquisition bottleneck*). Modul ini membedah arsitektur modular agen pembelajaran (*learning agent architecture*) yang memisahkan empat komponen fungsional: **Critic** (evaluator performansi berbasis standar eksternal), **Learning Element** (modul inovator perumus perbaikan), **Performance Element** (eksekutor pemilihan tindakan operasional), dan **Problem Generator** (inisiator eksplorasi eksperimental yang menyarankan tindakan non-suboptimal demi memperoleh data baru).
>
> Selanjutnya, pembahasan mendalami formalisme **Pembelajaran Induktif (*Inductive Learning*)**, di mana agen bertugas mengekstrak fungsi hipotesis $h$ yang mendekati fungsi target sejati $f$ dari himpunan pasangan data latih $(x, f(x))$. Mengingat banyaknya hipotesis yang konsisten dengan data latih, prinsip filosofis **Ockham's Razor** dikaji secara matematis: agen diwajibkan memilih hipotesis paling sederhana yang mampu memaksimalisasi generalisasi pada data yang belum pernah diobservasi (*unseen data*). Fenomena ini diilustrasikan melalui komparasi *curve-fitting* antara *underfitting* (garis linier berbias tinggi), kecocokan optimal (polinomial derajat rendah), dan *overfitting* ekstrem (osilasi liar polinomial derajat tinggi yang merusak kapabilitas prediksi).
>
> Sebagai instansiasi utama pembelajaran induktif, dikaji struktur **Pohon Keputusan (*Decision Tree*)** berbasis representasi atribut (*attribute-based representation*). Pemilihan atribut pemecah (*splitting attribute*) di setiap simpul diturunkan secara eksak menggunakan konsep **Entropi Informasi (*Information Entropy*)** Shannon:
> $$\text{Entropy}(S) = -\sum_{i=1}^c p_i \log_2 p_i$$
> dan kriteria **Perolehan Informasi (*Information Gain*)**:
> $$\text{Gain}(S, A) = \text{Entropy}(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} \text{Entropy}(S_v)$$
> Algoritma **ID3** ditelusuri (*traced*) langkah demi langkah pada dataset klasik cuaca dan keputusan bermain tenis (*Play Tennis Problem*, 14 baris), mulai dari kalkulasi entropi awal ($0.940\text{ bit}$), komparasi gain empat atribut kandidat, hingga terbentuknya pohon keputusan akhir yang murni. Modul ini juga menjabarkan prosedur transformasi jalur pohon menjadi himpunan aturan produksi IF-THEN (*Rule Induction*) yang bersifat *mutually exclusive* dan *exhaustive*, analisis bias induktif (*preference bias* vs *restriction bias*), serta evaluasi dua studi kasus tugas: masalah menunggu meja restoran (*Restaurant Waiting Problem*, 12 baris) dan diagnosis hipertensi (8 baris) yang mengungkap fenomena penting inkonsistensi data empiris (*conflicting instances*). Catatan ditutup dengan 13 kartu *Flashcard Spaced Repetition*, 10 latihan soal evaluasi ujian berbobot tinggi beserta kunci tersembunyi, dan peta konsep visual holistik berbasis Mermaid.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma Pembelajaran Mesin & Arsitektur Agen Pembelajar (Learning Agent)|1. Paradigma Pembelajaran Mesin & Arsitektur Agen Pembelajar]]
>   - [[#1.1 Hakikat dan Filosofi Pembelajaran Mesin: Mengapa Agen Harus Belajar?|1.1 Hakikat dan Filosofi Pembelajaran Mesin]]
>   - [[#1.2 Dualitas Rekayasa Agen: Handcrafted Knowledge vs Pembelajaran Empiris|1.2 Dualitas Rekayasa Agen: Handcrafted vs Pembelajaran Empiris]]
>   - [[#1.3 Arsitektur Dua Mesin: Problem Solving Engine, Learning Engine, dan Basis Pengetahuan|1.3 Arsitektur Dua Mesin & Basis Pengetahuan]]
>   - [[#1.4 Arsitektur Kanonikal Learning Agent (Russell & Norvig): Empat Komponen Fungsional|1.4 Arsitektur Kanonikal Learning Agent (Empat Komponen)]]
>   - [[#1.5 Taksonomi Metode Pembelajaran: Supervised, Unsupervised, dan Reinforcement Learning|1.5 Taksonomi Metode Pembelajaran]]
> - [[#2. Pembelajaran Induktif (Inductive Learning) & Ruang Hipotesis|2. Pembelajaran Induktif (Inductive Learning) & Ruang Hipotesis]]
>   - [[#2.1 Landasan Matematis Induksi: Aproksimasi Fungsi Target f Melalui Sampel|2.1 Landasan Matematis Induksi]]
>   - [[#2.2 Inferensi Induktif Murni (Pure Inductive Inference) & Generalisasi Unseen Data|2.2 Inferensi Induktif Murni & Generalisasi]]
>   - [[#2.3 Konsistensi vs Kesederhanaan: Doktrin Ockham's Razor|2.3 Konsistensi vs Kesederhanaan: Ockham's Razor]]
>   - [[#2.4 Analisis Kasus Curve-Fitting: Spektrum Underfitting, Kompromi Optimal, hingga Overfitting Ekstrem|2.4 Analisis Kasus Curve-Fitting]]
>   - [[#2.5 Isomorfisme Metode Ilmiah dan Pembelajaran Induktif|2.5 Isomorfisme Metode Ilmiah dan Pembelajaran Induktif]]
>   - [[#2.6 Induksi sebagai Penelusuran Ruang Keadaan (Induction as Search)|2.6 Induksi sebagai Penelusuran Ruang Keadaan]]
> - [[#3. Representasi Berbasis Atribut & Konsep Dasar Pohon Keputusan|3. Representasi Berbasis Atribut & Konsep Dasar Pohon Keputusan]]
>   - [[#3.1 Struktur Representasi Berbasis Atribut (Attribute-Based Representations)|3.1 Struktur Representasi Berbasis Atribut]]
>   - [[#3.2 Topologi Formal Pohon Keputusan (Decision Tree)|3.2 Topologi Formal Pohon Keputusan]]
>   - [[#3.3 Ekivalensi Logika: Pohon Keputusan sebagai Bentuk Normal Disjungtif (DNF)|3.3 Ekivalensi Logika (Bentuk Normal Disjungtif)]]
>   - [[#3.4 Contoh Klasik: Dataset dan Pohon Keputusan Cuaca (Play Tennis)|3.4 Contoh Klasik: Dataset Cuaca (Play Tennis)]]
>   - [[#3.5 Dataset Masalah Menunggu Meja Restoran (Restaurant Waiting Problem)|3.5 Dataset Masalah Menunggu Meja Restoran]]
> - [[#4. Landasan Teori Informasi Shannon & Formulasi Entropi|4. Landasan Teori Informasi Shannon & Formulasi Entropi]]
>   - [[#4.1 Kebutuhan Ukuran Matematis bagi Pemilihan Atribut (Heuristik Shannon)|4.1 Kebutuhan Ukuran Matematis bagi Pemilihan Atribut]]
>   - [[#4.2 Definisi Informasi Shannon, Kejutan (Surprise), dan Satuan Bit|4.2 Definisi Informasi Shannon & Satuan Bit]]
>   - [[#4.3 Formulasi Matematis Entropi Simpul t dan Karakteristik Ekstrem|4.3 Formulasi Matematis Entropi Simpul t]]
>   - [[#4.4 Analisis Perilaku Kurva Entropi Biner|4.4 Analisis Perilaku Kurva Entropi Biner]]
>   - [[#4.5 Contoh Komputasi Numerik Entropi Berbagai Komposisi Kelas|4.5 Contoh Komputasi Numerik Entropi]]
> - [[#5. Algoritma ID3 (Iterative Dichotomiser 3) & Information Gain|5. Algoritma ID3 & Information Gain]]
>   - [[#5.1 Paradigma Algoritma ID3: Greedy Top-Down Search|5.1 Paradigma Algoritma ID3]]
>   - [[#5.2 Formulasi Perolehan Informasi (Information Gain) & Entropi Ekspektasi|5.2 Formulasi Information Gain]]
>   - [[#5.3 Tracing Komputasi Manual: Penentuan Simpul Akar (Root Node) Dataset Cuaca|5.3 Tracing Penentuan Simpul Akar Dataset Cuaca]]
>   - [[#5.4 Rekursi Percabangan Subpohon Sunny (Outlook = Sunny)|5.4 Rekursi Percabangan Subpohon Sunny]]
>   - [[#5.5 Rekursi Percabangan Subpohon Rainy (Outlook = Rainy)|5.5 Rekursi Percabangan Subpohon Rainy]]
>   - [[#5.6 Pohon Keputusan Final ID3 & Pseudocode Formal|5.6 Pohon Keputusan Final ID3 & Pseudocode]]
> - [[#6. Ekstraksi Aturan Produksi, Bias Induktif, & Studi Kasus Tugas|6. Ekstraksi Aturan Produksi, Bias Induktif, & Studi Kasus Tugas]]
>   - [[#6.1 Konversi Pohon Menjadi Aturan Produksi (Rule Induction)|6.1 Konversi Pohon Menjadi Aturan Produksi]]
>   - [[#6.2 Sifat Himpunan Aturan: Saling Lepas (Mutually Exclusive) & Lengkap (Exhaustive)|6.2 Sifat Himpunan Aturan]]
>   - [[#6.3 Bias Induktif pada ID3: Preference Bias vs Restriction Bias|6.3 Bias Induktif pada ID3]]
>   - [[#6.4 Analisis Tugas 1: Dataset Menunggu Meja Restoran (Restaurant Waiting Problem)|6.4 Analisis Tugas 1: Dataset Restoran]]
>   - [[#6.5 Analisis Tugas 2: Dataset Penentuan Hipertensi & Inkonsistensi Data Empiris|6.5 Analisis Tugas 2: Dataset Hipertensi & Inkonsistensi Data]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Paradigma Pembelajaran Mesin & Arsitektur Agen Pembelajar (Learning Agent)

### 1.1 Hakikat dan Filosofi Pembelajaran Mesin: Mengapa Agen Harus Belajar?
Dalam buku kanonikal *Artificial Intelligence: A Modern Approach*, Stuart Russell dan Peter Norvig membuka pembahasan pembelajaran mesin dengan kutipan filosofis yang mendalam:

> [!quote] Russell & Norvig (AIMA)
> *"In which we describe agents that can improve their behavior through diligent study of their own experiences."*

Secara formal, **Pembelajaran Mesin (*Machine Learning*)** didefinisikan sebagai subbidang kecerdasan buatan yang berfokus pada perancangan dan pengembangan sistem komputer adaptif yang mampu meningkatkan kompetensi, akurasi, dan/atau efisiensinya dalam memecahkan masalah melalui pemrosesan data masukan atau melalui akumulasi pengalaman pemecahan masalahnya sendiri (*problem-solving experience*).

Terdapat dua alasan rasional mendasar mengapa sebuah agen cerdas **wajib** memiliki kemampuan belajar, bukan sekadar diprogram secara statis:
1. **Dinamika dan Ketidakpastian Lingkungan (*Non-Stationary Environments*):** Lingkungan dunia nyata tidak pernah bersifat statis. Aturan, parameter, dan distribusi probabilitas lingkungan terus berubah seiring berjalannya waktu. Agen yang dirancang kaku tanpa kapabilitas belajar akan segera usang dan gagal beradaptasi begitu karakteristik lingkungan bergeser dari spesifikasi awal.
2. **Keterbatasan Epistemologis Perancang Manusia (*Knowledge Acquisition Bottleneck*):** Manusia (pemrogram) bersifat terbatas, tidak maha tahu (*omniscient*), dan sering kali tidak mampu mengantisipasi seluruh kontinjensi atau skenario rumit yang akan dihadapi agen di masa depan. Menuliskan seluruh kode logika dan aturan perkecualian (*exception rules*) secara manual untuk domain yang luas adalah tugas yang mustahil (*computationally and cognitively intractable*).

---

### 1.2 Dualitas Rekayasa Agen: Handcrafted Knowledge vs Pembelajaran Empiris
Dalam sejarah rekayasa sistem cerdas, terdapat dua paradigma utama dalam membangun agen:

| Parameter Komparasi | Pendekatan Rekayasa Manual (*Handcrafted / Expert Systems*) | Pendekatan Pembelajaran Empiris (*Learning Agent*) |
| :--- | :--- | :--- |
| **Sumber Pengetahuan** | Diprogram dan diinjeksikan secara eksplisit oleh pakar manusia (*domain expert*). | Diekstrak secara otomatis oleh algoritma dari data observasi dan pengalaman empiris. |
| **Ketergantungan Manusia** | Sangat tinggi; membutuhkan *knowledge engineer* untuk menyusun ontologi dan basis aturan. | Rendah pasca-perancangan; agen menyusun representasi internalnya sendiri secara mandiri. |
| **Respon terhadap Perubahan** | Rentan (*brittle*); jika aturan dunia berubah, sistem gagal total hingga ada intervensi manusia. | Adaptif (*resilient*); agen memperbarui fungsi perilakunya secara dinamis mengikuti data baru. |
| **Kompleksitas Domain** | Terbatas pada domain sempit dengan aturan deterministik formal (misalnya catur klasik). | Mampu menangani domain berdimensi tinggi, ambigu, dan bising (*noisy*), seperti persepsi visual dan suara. |

Seluruh arsitektur agen klasik yang telah dibahas pada bab-bab sebelumnya—mulai dari *Simple Reflex Agent*, *Model-Based Reflex Agent*, *Goal-Based / Search Agent*, hingga *Utility-Based Agent*—dapat dan seharusnya dibangun menggunakan metodologi pembelajaran (*learning methods*) agar mampu beroperasi secara otonom di dunia nyata.

---

### 1.3 Arsitektur Dua Mesin: Problem Solving Engine, Learning Engine, dan Basis Pengetahuan
Pada tingkatan arsitektural makro, agen pembelajar memisahkan proses eksekusi operasional (*problem solving*) dari proses peningkatan kapabilitas (*learning*).

![[ai-p12-learning-agent-components-01.png]]

> [!info] Analisis Teknis Diagram Komponen Agen Pembelajar
> 1. **Antarmuka Sensor & Efektor:** Agen menerima sinyal data persepsi dari *User / Environment* melalui sensor masukan (*Input / Sensors*) dan mengirimkan aksi keputusan kembali ke lingkungan melalui efektor (*Output / Effectors*).
> 2. **Problem Solving Engine (Mesin Pemecah Masalah):** Mengimplementasikan metode penalaran umum (*general problem solving method*) yang mengeksekusi inferensi operasional harian. Mesin ini membaca data persepsi masukan, mengonsultasikan basis pengetahuan (*Knowledge Base*), dan menghasilkan tindakan keluaran yang relevan.
> 3. **Learning Engine (Mesin Pembelajar):** Mengimplementasikan algoritma pembelajaran yang bertugas memperluas (*extending*) dan memperbaiki (*refining*) struktur basis pengetahuan secara terus-menerus guna meningkatkan kompetensi dan efisiensi agen.
> 4. **Knowledge Base (Basis Pengetahuan):** Repositori data terstruktur yang memuat model domain aplikasi:
>    - **Ontology:** Representasi konsep, taksonomi entitas, dan hubungan antar-objek domain.
>    - **Rules / Cases / Methods:** Kumpulan hukum umum, basis kasus lampau (*case-based reasoning*), dan prosedur aksi operasional.
> 5. **Implikasi Rekayasa:** Pemisahan ini menjamin modularitas sistem, di mana kegagalan atau waktu komputasi pembaruan model pada *Learning Engine* tidak secara langsung mematikan fungsi tanggap-cepat *Problem Solving Engine*.

---

### 1.4 Arsitektur Kanonikal Learning Agent (Russell & Norvig): Empat Komponen Fungsional
Dalam perumusan kanonikal Russell & Norvig, agen pembelajar didekomposisi secara elegan menjadi empat modul fungsional yang saling berinteraksi:

![[ai-p12-learning-agent-architecture-02.png]]

> [!info] Analisis Teknis Arsitektur Kanonikal Learning Agent
> 1. **Critic (Kritikus):** Modul penilai objektif. Critic menerima persepsi sensor dari lingkungan dan mengevaluasinya terhadap tolok ukur eksternal tetap yang disebut **Performance Standard**. Critic tidak menentukan aksi, melainkan membandingkan kondisi riil dengan ekspektasi standar untuk menghasilkan sinyal umpan balik (*feedback*).
> 2. **Learning Element (Elemen Pembelajar):** Modul perancang perubahan. Menerima *feedback* evaluatif dari Critic dan tujuan belajar (*learning goals*) dari Problem Generator. Elemen ini mengidentifikasi kelemahan model saat ini dan merumuskan modifikasi adaptif (*changes*) yang kemudian disuntikkan ke dalam *Performance Element*.
> 3. **Performance Element (Elemen Kinerja):** Agen operasional aktif. Komponen inilah yang sesungguhnya bertindak sebagai agen konvensional (menerima sensor dan memilih aksi efektor). Komponen ini dieksekusi terus-menerus dan perilakunya diperbaiki secara berkala oleh *Learning Element*.
> 4. **Problem Generator (Pembangkit Masalah):** Modul eksplorasi aktif. Jika agen hanya mengejar aksi optimal jangka pendek (*greedy exploitation*), agen tidak akan pernah menemukan wilayah keadaan baru. Problem Generator bertugas menyarankan eksperimen tindakan (*experiments*) yang mungkin bersifat suboptimal dalam jangka pendek, namun menghasilkan nilai edukatif dan informasi baru yang krusial bagi proses belajar jangka panjang.

Alur transmisi sinyal dan umpan balik antar-komponen diilustrasikan dalam diagram alir berikut:

```mermaid
flowchart TD
    Env["Lingkungan (Environment)"] -->|"Persepsi Sensor"| Sensors["Sensor Agen"]
    Sensors --> Critic["Critic (Kritikus Evaluator)"]
    Sensors --> Perf["Performance Element (Elemen Kinerja)"]
    
    PerfStd["Performance Standard (Standar Baku Eksternal)"] --> Critic
    Critic -->|"Sinyal Umpan Balik (Feedback)"| Learn["Learning Element (Elemen Pembelajar)"]
    
    ProbGen["Problem Generator (Pembangkit Eksperimen)"] -->|"Tujuan Belajar (Learning Goals)"| Learn
    ProbGen -->|"Saran Eksperimen Tindakan"| Perf
    
    Learn -->|"Pembaruan Pengetahuan & Aturan (Changes)"| Perf
    Perf -->|"Sinyal Kendali Aksi"| Effectors["Efektor Agen"]
    Effectors -->|"Aksi Nyata"| Env
```

---

### 1.5 Taksonomi Metode Pembelajaran: Supervised, Unsupervised, dan Reinforcement Learning
Berdasarkan ketersediaan dan sifat sinyal umpan balik dari lingkungan, metode pembelajaran mesin terbagi menjadi tiga paradigma utama:

#### A. Pembelajaran Terarah (Supervised Learning)
Agen mempelajari fungsi pemetaan matematis dari ruang masukan (*input space*) ke ruang keluaran (*output space*):
$$h: \mathcal{X} \to \mathcal{Y}$$
- **Karakteristik Data:** Pada fase pelatihan (*training phase*), algoritma disuplai sekumpulan pasangan data masukan beserta label target keluaran yang diharapkan:
  $$\mathcal{D}_{\text{train}} = \{(x_1, y_1), (x_2, y_2), \dots, (x_N, y_N)\}$$
- **Mekanisme:** Algoritma menyesuaikan parameter internal hipotesis $h$ agar meminimalkan fungsi kerugian (*loss function*) antara prediksi $h(x_i)$ dan label sejati $y_i$.
- **Tipe Tugas:** **Klasifikasi** jika $\mathcal{Y}$ berupa kategori diskrit (misalnya deteksi penyakit: Ya/Tidak), atau **Regresi** jika $\mathcal{Y}$ berupa nilai kontinu riil (misalnya memprediksi harga properti).

#### B. Pembelajaran Tak Terarah (Unsupervised Learning)
Agen menerima sekumpulan data masukan tanpa label target atau supervisi eksternal:
$$\mathcal{D}_{\text{train}} = \{x_1, x_2, \dots, x_N\}$$
- **Mekanisme:** Algoritma harus mengeksplorasi struktur intrinsik dan menemukan pola-pola keteraturan tersembunyi (*latent patterns*), korelasi, atau pengelompokan alami dalam data.
- **Studi Kasus Taksi Otonom:** Agen taksi menerima log laju aliran volume lalu lintas sepanjang hari selama berbulan-bulan. Tanpa diberi tahu label awal, agen mampu mengkluster data menjadi dua pola utama: periode kemacetan jam sibuk pagi (*morning rush hour*) dan jam sibuk sore (*evening rush hour*).

#### C. Pembelajaran Penguatan (Reinforcement Learning)
Agen beroperasi dalam lingkungan dinamis melalui siklus aksi dan pengamatan berulang (*trial-and-error*):
- **Mekanisme:** Agen menerima status persepsi lingkungan, memilih suatu aksi operasional, dan lingkungan memberikan konsekuensi berupa status baru serta sinyal penghargaan/hukuman (**reinforcement signal / reward** $r \in \mathbb{R}$).
- **Tujuan Optimasi:** Algoritma pembelajaran memodifikasi fungsi kebijakan agen ($\pi: \mathcal{S} \to \mathcal{A}$) guna memaksimalkan ekspektasi akumulasi imbalan numerik jangka panjang (*cumulative discounted reward*):
  $$R_t = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}, \quad 0 \le \gamma < 1$$
- **Studi Kasus Taksi Otonom:** Jika supir taksi mengerem mendadak dan membuat penumpang tidak nyaman, ia menerima penalti ($r < 0$); jika tiba di tujuan dengan aman, cepat, dan rute efisien, ia menerima hadiah berupa tarif dan tip ($r > 0$).

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Pembelajaran Induktif (Inductive Learning) & Ruang Hipotesis|Selanjutnya: 2. Pembelajaran Induktif & Ruang Hipotesis]]

---

## 2. Pembelajaran Induktif (Inductive Learning) & Ruang Hipotesis

### 2.1 Landasan Matematis Induksi: Aproksimasi Fungsi Target f Melalui Sampel
Prinsip fundamental dari *Supervised Learning* adalah penalaran induktif, yaitu proses menarik kesimpulan hukum atau fungsi umum berdasarkan observasi terhadap kasus-kasus spesifik.

Secara formal:
1. Diasumsikan terdapat sebuah **fungsi target sejati (*true target function*)** $f$ yang memetakan masukan $x$ ke keluaran $y$:
   $$y = f(x)$$
2. Sebuah pasangan nilai $(x, f(x))$ disebut sebagai **sampel data (*example / instance*)** dari fungsi $f$.
3. Agen diberikan himpunan contoh pelatihan (*training set*) $\mathcal{D}$ yang terdiri dari $N$ sampel:
   $$\mathcal{D} = \{(x_1, f(x_1)), (x_2, f(x_2)), \dots, (x_N, f(x_N))\}$$
4. **Tujuan Pembelajaran Induktif:** Menghasilkan sebuah **fungsi hipotesis (*hypothesis function*)** $h \in \mathcal{H}$ yang mengaproksimasi fungsi sejati $f$:
   $$h(x) \approx f(x), \quad \forall x \in \mathcal{X}$$

*Keterangan Variabel:*
- $\mathcal{X}$ : Ruang masukan (*input space / feature space*).
- $\mathcal{Y}$ : Ruang keluaran (*output / label space*).
- $f$ : Fungsi target sejati yang sifat persamaannya tersembunyi (*unknown oracle*).
- $h$ : Fungsi hipotesis yang dibentuk oleh model pembelajar.
- $\mathcal{H}$ : Ruang hipotesis (*hypothesis space*), yakni himpunan seluruh fungsi kandidat yang dapat direpresentasikan oleh algoritma pembelajar.

---

### 2.2 Inferensi Induktif Murni (Pure Inductive Inference) & Generalisasi Unseen Data
Dalam skenario **Inferensi Induktif Murni (*Pure Inductive Inference*)**, algoritma tidak dibekali pengetahuan awal (*prior knowledge*) apa pun mengenai struktur matematis dari fungsi target $f$. Agen sepenuhnya mengandalkan induksi berbasis data sampel pelatihan semata.

Tolok ukur keberhasilan sejati dari model pembelajar bukanlah seberapa sempurna model menghafal data latih, melainkan **kapabilitas generalisasinya (*generalization capability*)**:
> *"Sebuah fungsi hipotesis $h$ dikatakan berkualitas unggul jika mampu memprediksi nilai keluaran secara akurat pada data baru yang belum pernah dilihat sama sekali (*unseen / test examples*) pada saat fase pelatihan."*

Jika fungsi $h$ hanya bekerja sempurna pada $\mathcal{D}_{\text{train}}$ namun gagal total saat disajikan data baru, sistem mengalami fenomena patologis yang disebut **overfitting**.

---

### 2.3 Konsistensi vs Kesederhanaan: Doktrin Ockham's Razor
Dalam mengevaluasi kandidat hipotesis $h \in \mathcal{H}$:
- Sebuah hipotesis $h$ disebut **konsisten (*consistent hypothesis*)** jika $h(x_i) = f(x_i)$ untuk setiap contoh pelatihan $(x_i, f(x_i)) \in \mathcal{D}_{\text{train}}$.
- Pada kenyataannya, untuk suatu dataset terhingga $\mathcal{D}_{\text{train}}$, terdapat tak terhingga banyaknya hipotesis konsisten yang berbeda. Pertanyaannya: hipotesis mana yang harus dipilih oleh agen?

Jawaban filosofis dan komputasional terhadap dilema ini dipandu oleh prinsip epistemologis abad ke-14:

> [!important] Prinsip Ockham's Razor (Occam's Razor)
> *"Entia non sunt multiplicanda praeter necessitatem"* (Entitas tidak boleh diperbanyak melebihi kebutuhan).
> **Dalam konteks Machine Learning:** Di antara seluruh hipotesis yang konsisten dengan data pelatihan, **pilihlah hipotesis yang paling sederhana (*simplest hypothesis*)!**

Secara intuitif dan matematis, hipotesis yang terlalu rumit cenderung menghafal derau acak (*random noise*) pada sampel pelatihan, sementara hipotesis yang sederhana menangkap pola mendasar (*underlying regularity*) sehingga memiliki probabilitas generalisasi empiris yang jauh lebih tinggi.

Namun, dalam praktiknya selalu timbul **trade-off fundamental antara konsistensi dan kesederhanaan**:
- Memaksakan konsistensi 100% pada data yang memiliki *noise* akan melahirkan model yang sangat kompleks dan rapuh (*overfitting*).
- Memaksakan model yang terlalu sederhana akan mengorbankan akurasi dasar (*underfitting*).

---

### 2.4 Analisis Kasus Curve-Fitting: Spektrum Underfitting, Kompromi Optimal, hingga Overfitting Ekstrem
Dilema Ockham's Razor dan ruang hipotesis dapat divisualisasikan secara gamblang melalui permasalahan pencocokan kurva (*curve-fitting*).

![[ai-p12-inductive-curve-fitting-comparison-03.png]]
![[ai-p12-inductive-curve-fitting-overfitting-04.png]]

> [!info] Analisis Teknis Komparatif Grafik Curve-Fitting
> 1. **Variabel Sumbu:** Sumbu horizontal ($x$) merepresentasikan variabel prediktor tunggal kontinu, sedangkan sumbu vertikal ($f(x)$) merepresentasikan nilai target kontinu. Tanda silang $(\times)$ menandai titik-titik data sampel pelatihan yang diobservasi.
> 2. **Model Linier (Garis Merah):** $h_1(x) = w_1 x + w_0$ (Polinomial Derajat 1). Model ini sangat sederhana, namun tidak konsisten karena meleset dari beberapa titik data. Model ini mengidap **Bias Tinggi / Underfitting** karena asumsi linieritasnya terlalu membatasi (*rigid*).
> 3. **Model Kuadratik / Kubik (Kurva Hijau):** $h_2(x) = w_2 x^2 + w_1 x + w_0$ (Polinomial Derajat Rendah). Kurva memiliki kelengkungan mulus yang menangkap tren kenaikan data secara realistis. Ini merepresentasikan kompromi optimal Ockham's Razor antara akurasi dan kesederhanaan.
> 4. **Model Polinomial Derajat Tinggi (Kurva Biru):** Kurva meliuk tajam melewati tepat pada setiap titik data. Model ini konsisten 100% pada data latih, namun mulai menunjukkan osilasi lokal yang tidak wajar akibat overfitting.
> 5. **Model Bergerigi Ekstrem (Kurva Oranye pada Gambar Kedua):** Polinomial berderajat sangat tinggi atau fungsi trigonometri komposit. Kurva berosilasi liar dengan lembah dan puncak curam demi menyentuh seluruh titik observasi. Meskipun galat pada data latih bernilai nol mutlak ($\text{Loss}_{\text{train}} = 0$), kesalahan prediksi pada titik interpolasi baru di antara sampel akan bernilai sangat masif (**Varians Sangat Tinggi / Overfitting Parah**).

---

### 2.5 Isomorfisme Metode Ilmiah dan Pembelajaran Induktif
Proses pembelajaran induktif pada hakikatnya merupakan replika komputasional dari siklus **Metode Ilmiah Empiris (*Empirical Scientific Method*)**:

```mermaid
flowchart TD
    S1["1. Lakukan Eksperimen & Kumpulkan Data"] --> S2["2. Rumuskan Hipotesis yang Konsisten dengan Data"]
    S2 --> S3["3. Gunakan Hipotesis untuk Memprediksi Fenomena Baru"]
    S3 --> S4["4. Lakukan Uji Coba Lapangan / Verifikasi Prediksi"]
    S4 --> S5["5. Tambahkan Hasil Observasi ke Basis Pengetahuan"]
    S5 --> Ck{"Apakah Hipotesis Masih Konsisten?"}
    Ck -->|"Ya (Tervalidasi)"| S3
    Ck -->|"Tidak (Falsifikasi Terjadi)"| S6["6. Rumuskan Ulang / Perbaiki Hipotesis (Hypothesis Revision)"]
    S6 --> S3
```

Siklus ini menunjukkan bahwa ilmu pengetahuan berkembang melalui akumulasi data dan perbaikan hipotesis secara berkelanjutan, identik dengan cara kerja agen pembelajar yang memperbarui model mentalnya saat menerima data baru.

---

### 2.6 Induksi sebagai Penelusuran Ruang Keadaan (Induction as Search)
Secara formal, setiap prosedur pembelajaran induktif mendefinisikan sebuah **ruang hipotesis (*hypothesis space* $\mathcal{H}$)** yang berperan sebagai ruang pencarian (*search space*).
Sebagai contoh, dalam kasus *curve-fitting*, ruang hipotesis dapat didefinisikan sebagai himpunan seluruh fungsi polinomial berderajat hingga $n$:
$$f(x) = \sum_{i=0}^n k_i x^i = k_0 + k_1 x + k_2 x^2 + \dots + k_n x^n$$

Perancang algoritma dihadapkan pada dilema penentuan ukuran ruang hipotesis:
1. **Search Space Terlalu Kecil / Restriktif:** Jika kita membatasi ruang hipotesis hanya pada fungsi linier ($n=1$), namun fungsi alamiah sejati berbentuk sinus atau eksponensial, maka fungsi target tidak akan pernah dapat dipelajari (**Unrealisable Hypothesis Space**).
2. **Search Space Terlalu Besar / Ekspresif:** Jika ruang hipotesis mencakup sembarang fungsi polinomial berderajat tak hingga ($n \to \infty$):
   - **Kompleksitas Komputasi Meledak:** Menelusuri ruang pencarian menjadi sangat berat (*combinatorial explosion*).
   - **Proliferasi Hipotesis Konsisten Semu:** Algoritma akan menemukan jutaan fungsi berbeda yang sama-sama cocok pada data latih, sehingga sistem menjadi buta dalam memilih mana hipotesis yang mencerminkan realitas dan mana yang sekadar menghafal derau acak (*spurious correlations*).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Paradigma Pembelajaran Mesin & Arsitektur Agen Pembelajar (Learning Agent)|Sebelumnya: 1. Paradigma Pembelajaran Mesin]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Representasi Berbasis Atribut & Konsep Dasar Pohon Keputusan|Selanjutnya: 3. Representasi Berbasis Atribut & Pohon Keputusan]]

---

## 3. Representasi Berbasis Atribut & Konsep Dasar Pohon Keputusan

### 3.1 Struktur Representasi Berbasis Atribut (Attribute-Based Representations)
Agar dapat diproses secara komputasi oleh algoritma pembelajaran induktif, dunia observasi dimodelkan ke dalam **representasi berbasis atribut (*attribute-based representation*)**. Dalam paradigma ini:
- Setiap entitas atau peristiwa direpresentasikan sebagai satu baris data yang disebut **vektor contoh (*example / instance / record*)** $\mathbf{x}$.
- Entitas dideskripsikan melalui sekumpulan **atribut fitur (*attributes / features*)** $A_1, A_2, \dots, A_d$.
- Domain nilai atribut dapat berjenis:
  - **Boolean:** Memiliki dua nilai logika saja, misalnya $\text{Windy} \in \{\text{TRUE}, \text{FALSE}\}$.
  - **Diskrit / Kategorikal:** Himpunan nilai terbatas tanpa urutan kontinu, misalnya $\text{Outlook} \in \{\text{Sunny}, \text{Overcast}, \text{Rainy}\}$.
  - **Kontinu / Numerik:** Nilai riil dalam interval, misalnya $\text{Temperature} \in [-\infty, +\infty]$.
- Setiap contoh dilengkapi dengan satu **variabel target / kelas (*target class / label*)** $y$. Dalam klasifikasi biner, label bernilai positif ($y = \text{Positive} / \text{True} / \text{Yes}$) atau negatif ($y = \text{Negative} / \text{False} / \text{No}$).

---

### 3.2 Topologi Formal Pohon Keputusan (Decision Tree)
**Pohon Keputusan (*Decision Tree*)** adalah salah satu metode pembelajaran induktif non-parametrik yang merepresentasikan fungsi pemetaan masukan-ke-keluaran ke dalam bentuk struktur hierarki pohon berakar (*rooted tree*).

Topologi pohon keputusan tersusun atas tiga elemen struktural:
1. **Simpul Akar (*Root Node*):** Simpul paling atas yang tidak memiliki busur masuk (*in-degree* = 0). Simpul ini mewakili atribut pengujian pertama yang membagi keseluruhan dataset populasi awal.
2. **Simpul Internal / Keputusan (*Internal / Decision Nodes*):** Simpul pengujian atribut. Setiap simpul internal mengevaluasi nilai dari satu atribut tertentu $A_i$.
3. **Cabang (*Branches / Edges*):** Busur keluar dari suatu simpul pengujian yang merepresentasikan salah satu nilai atau rentang nilai yang mungkin dari atribut tersebut.
4. **Simpul Daun (*Leaf / Terminal Nodes*):** Simpul ujung tanpa busur keluar (*out-degree* = 0) yang memuat keputusan akhir label kelas ($y \in \mathcal{Y}$) atau distribusi probabilitas kelas.

Prosedur inferensi untuk mengklasifikasikan sampel data baru dilakukan dengan menelusuri jalur dari simpul akar ke simpul daun: evaluasi atribut pada simpul akar $\to$ pilih cabang yang sesuai dengan nilai atribut sampel $\to$ ulangi proses evaluasi pada simpul internal berikutnya hingga mencapai simpul daun penentu kelas.

---

### 3.3 Ekivalensi Logika: Pohon Keputusan sebagai Bentuk Normal Disjungtif (DNF)
Pohon keputusan memiliki daya ekspresi logika yang sangat kuat. Setiap pohon keputusan hakikatnya ekivalen secara semantik dengan kalimat logika dalam **Bentuk Normal Disjungtif (*Disjunctive Normal Form - DNF*)**.

Secara matematis:
- Setiap jalur dari simpul akar menuju daun berlabel positif membentuk sebuah **konjungsi kualitatif (AND)** antarnilai atribut:
  $$\text{Jalur}_k = (A_1 = v_{1k}) \land (A_2 = v_{2k}) \land \dots \land (A_m = v_{mk})$$
- Keseluruhan pohon keputusan yang memprediksi kelas positif merupakan **disjungsi (OR)** dari seluruh jalur berlabel positif tersebut:
  $$\text{Class}_{\text{Positive}} \iff \bigvee_{k=1}^P \left( \bigwedge_{j=1}^{m_k} (A_j = v_{jk}) \right)$$
Hal ini membuktikan bahwa ruang hipotesis pohon keputusan mencakup seluruh fungsi logika proposisi pada atribut berdomain diskrit.

---

### 3.4 Contoh Klasik: Dataset dan Pohon Keputusan Cuaca (Play Tennis)
Berikut adalah dataset historis cuaca klasik (*Play Tennis Problem*) yang terdiri atas 14 hari observasi untuk memprediksi apakah kondisi cuaca memungkinkan seseorang bermain tenis di lapangan terbuka:

| No | Outlook (Cuaca) | Temp (Suhu) | Humidity (Kelembaban) | Windy (Berangin) | Play? (Bermain?) |
| :-: | :--- | :--- | :--- | :---: | :---: |
| D1 | Sunny | Hot | High | FALSE | **No** |
| D2 | Sunny | Hot | High | TRUE | **No** |
| D3 | Overcast | Hot | High | FALSE | **Yes** |
| D4 | Rainy | Mild | High | FALSE | **Yes** |
| D5 | Rainy | Cool | Normal | FALSE | **Yes** |
| D6 | Rainy | Cool | Normal | TRUE | **No** |
| D7 | Overcast | Cool | Normal | TRUE | **Yes** |
| D8 | Sunny | Mild | High | FALSE | **No** |
| D9 | Sunny | Cool | Normal | FALSE | **Yes** |
| D10 | Rainy | Mild | Normal | FALSE | **Yes** |
| D11 | Sunny | Mild | Normal | TRUE | **Yes** |
| D12 | Overcast | Mild | High | TRUE | **Yes** |
| D13 | Overcast | Hot | Normal | FALSE | **Yes** |
| D14 | Rainy | Mild | High | TRUE | **No** |

![[ai-p12-decision-tree-weather-example-05.png]]

> [!info] Analisis Teknis Pohon Keputusan Play Tennis
> 1. **Struktur Hierarki:** Atribut `Outlook` bertindak sebagai simpul akar. Atribut ini membagi dataset menjadi tiga cabang: `Sunny`, `Overcast`, dan `Rain`.
> 2. **Sifat Cabang Overcast:** Pada cabang `Overcast`, seluruh 4 sampel bernilai `Yes` secara murni, sehingga tidak diperlukan pengujian lanjutan dan langsung bermuara pada daun kelas `YES`.
> 3. **Pengujian Subpohon Sunny:** Jika cuaca cerah (`Sunny`), penentu keputusan beralih ke atribut `Humidity`. Jika `High` maka `NO`, jika `Normal` maka `YES`.
> 4. **Pengujian Subpohon Rain:** Jika cuaca hujan (`Rain`), penentu keputusan beralih ke atribut `Wind`. Jika angin kencang (`Strong / TRUE`) maka `NO`, jika angin sepoi-sepoi (`Weak / FALSE`) maka `YES`.
> 5. **Kompak dan Sederhana:** Perhatikan bahwa atribut `Temp` sama sekali tidak dimunculkan di dalam pohon, membuktikan bahwa algoritma mampu mengeliminasi atribut redundan yang tidak berkontribusi signifikan terhadap perolehan informasi.

---

### 3.5 Dataset Masalah Menunggu Meja Restoran (Restaurant Waiting Problem)
Contoh kanonikal dari teks Russell & Norvig menyajikan skenario seseorang yang memutuskan apakah bersedia menunggu (*Wait*) meja kosong di sebuah restoran berdasarkan 10 atribut kondisi:

![[ai-p12-restaurant-dataset-representation-12.png]]

> [!info] Analisis Teknis Dataset Restoran
> 1. **Daftar Atribut:**
>    - `Alternate` (Alt): Ada restoran alternatif di sekitar lokasi? (T/F)
>    - `Bar` (Bar): Memiliki area bar yang nyaman untuk menunggu? (T/F)
>    - `Fri/Sat` (Fri): Apakah hari ini Jumat atau Sabtu? (T/F)
>    - `Hungry` (Hun): Apakah pelanggan sedang sangat lapar? (T/F)
>    - `Patrons` (Pat): Jumlah pengunjung di dalam restoran (None, Some, Full).
>    - `Price` (Price): Kategori harga makanan (\$, \$\$, \$\$\$).
>    - `Raining` (Rain): Apakah di luar sedang hujan deras? (T/F)
>    - `Reservation` (Res): Apakah sudah melakukan reservasi tempat? (T/F)
>    - `Type` (Type): Jenis kuliner (French, Italian, Thai, Burger).
>    - `WaitEstimate` (Est): Perkiraan durasi menunggu (0-10, 10-30, 30-60, >60 menit).
> 2. **Distribusi Target:** Terdiri atas 12 contoh ($X_1$ hingga $X_{12}$), dengan 6 sampel positif ($X_1, X_3, X_4, X_6, X_8, X_{12}$) dan 6 sampel negatif ($X_2, X_5, X_7, X_9, X_{10}, X_{11}$).
> 3. **Kompleksitas Kombinatorial:** Dengan 10 atribut beragam domain, ruang konfigurasi kemungkinan kombinasi masukan mencapai $2 \times 2 \times 2 \times 2 \times 3 \times 3 \times 2 \times 2 \times 4 \times 4 = 18.432$ kombinasi. Algoritma pohon keputusan bertugas mengekstraksi pohon paling ringkas dari 12 sampel observasi tersebut.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Pembelajaran Induktif (Inductive Learning) & Ruang Hipotesis|Sebelumnya: 2. Pembelajaran Induktif]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Landasan Teori Informasi Shannon & Formulasi Entropi|Selanjutnya: 4. Landasan Teori Informasi Shannon]]

---

## 4. Landasan Teori Informasi Shannon & Formulasi Entropi

### 4.1 Kebutuhan Ukuran Matematis bagi Pemilihan Atribut (Heuristik Shannon)
Saat membangun pohon keputusan secara *top-down*, pertanyaan paling krusial pada setiap langkah adalah:
> *"Di antara seluruh atribut yang tersedia, atribut manakah yang harus dipilih sebagai penguji pada simpul saat ini agar pohon yang dihasilkan sesingkat mungkin dan paling efisien?"*

Jika kita menguji atribut secara acak, pohon yang dihasilkan akan memiliki kedalaman yang tidak terkendali, daun yang redundan, dan performa generalisasi yang buruk. Kita membutuhkan ukuran matematis formal yang mampu mengukur **kandungan informasi (*information content*)** dari setiap atribut terhadap target kelas.

Untuk menjawab kebutuhan ini, ilmuwan matematika **Claude Shannon dan Warren Weaver (1949)** meletakkan dasar **Teori Informasi (*Information Theory*)**.

---

### 4.2 Definisi Informasi Shannon, Kejutan (Surprise), dan Satuan Bit
Dalam teori informasi:
- Informasi diartikan sebagai **penurunan derajat ketidakpastian (*reduction in uncertainty*)**.
- Semakin tidak pasti suatu peristiwa, semakin besar "kejutan" (*surprise*) yang kita peroleh ketika peristiwa tersebut terjadi, dan semakin banyak informasi yang terkandung di dalamnya.
- **Satuan Informasi (Bit):** Didefinisikan bahwa $1\text{ bit}$ informasi adalah jumlah informasi yang diperoleh dari jawaban atas sebuah pertanyaan dengan dua kemungkinan jawaban biner (Ya/Tidak) yang memiliki peluang kemunculan yang sama besar ($P = 0.5$ dan $P = 0.5$).
- Jika suatu variabel acak memiliki distribusi probabilitas prior $\langle P_1, P_2, \dots, P_n \rangle$, kandungan informasi rata-rata dari distribusi tersebut dinamakan **Entropi (*Entropy*)**.

---

### 4.3 Formulasi Matematis Entropi Simpul t dan Karakteristik Ekstrem
**Entropi** pada sebuah simpul data $t$ mengukur derajat keanekaragaman, ketidakhomogenan, atau ketidakmurnian (*impurity / heterogeneity*) dari distribusi kelas sampel di simpul tersebut.

Formulasi formal Entropi Shannon pada simpul $t$:
$$\text{Entropy}(t) = -\sum_{j=1}^{c} p(j \mid t) \log_2 p(j \mid t)$$

*Keterangan Variabel:*
- $\text{Entropy}(t)$ : Derajat ketidakmurnian simpul $t$, diukur dalam satuan bit.
- $c$ : Jumlah total kelas target yang berbeda dalam permasalahan klasifikasi.
- $p(j \mid t)$ : Frekuensi relatif (proporsi) dari contoh data yang berlabel kelas $j$ yang berada pada simpul $t$, di mana $\sum_{j=1}^c p(j \mid t) = 1$.
- $\log_2$ : Logaritma basis 2 (yang mencerminkan kuantifikasi informasi biner).

#### Sifat-Sifat Ekstrem Entropi:
1. **Nilai Maksimum ($\text{Entropy}_{\max} = \log_2 c$):** Tercapai ketika seluruh kelas terdistribusi secara seimbang sempurna ($p(j \mid t) = \frac{1}{c}$ untuk semua $j$). Kondisi ini mencerminkan derajat ketidakpastian tertinggi di mana simpul paling heterogen. Untuk klasifikasi biner ($c = 2$):
   $$\text{Entropy}_{\max} = \log_2 2 = 1.0\text{ bit}$$
2. **Nilai Minimum ($\text{Entropy}_{\min} = 0.0\text{ bit}$):** Tercapai ketika seluruh sampel data pada simpul $t$ berasal dari satu kelas yang sama secara mutlak ($p(1 \mid t) = 1.0$ dan $p(j \mid t) = 0$ untuk $j \neq 1$). Kondisi ini mencerminkan simpul yang homogen sempurna (*pure node*), di mana tidak ada lagi ketidakpastian.
3. **Konvensi Matematis Nol:** Secara kalkulus analitis, $\lim_{p \to 0^+} p \log_2 p = 0$. Oleh karena itu, jika terdapat kelas dengan proporsi $p = 0$, suku $0 \log_2 0$ didefinisikan bernilai tepat **0**.

---

### 4.4 Analisis Perilaku Kurva Entropi Biner
Pada permasalahan klasifikasi dua kelas (biner) dengan proporsi kelas positif $p$ dan proporsi kelas negatif $q = 1 - p$, rumus entropi menyederhanakan diri menjadi fungsi probabilitas tunggal $p$:
$$\text{Entropy}(S) = -p \log_2 p - (1 - p) \log_2 (1 - p)$$

![[ai-p12-id3-entropy-curve-06.png]]

> [!info] Analisis Teknis Kurva Entropi Biner
> 1. **Variabel Sumbu:** Sumbu horizontal ($p$) memetakan proporsi kelas positif dalam interval tertutup $[0.0, 1.0]$. Sumbu vertikal ($\text{Entropy}(S)$) memetakan nilai entropi dalam rentang $[0.0, 1.0]\text{ bit}$.
> 2. **Simetri Parabolik:** Kurva berbentuk lonceng cekung ke bawah (*strictly concave*) yang simetris sempurna terhadap sumbu $p = 0.5$.
> 3. **Puncak Tertinggi ($p = 0.5$):** Ketika kelas positif dan negatif berimbang 50%:50%, nilai entropi mencapai puncaknya di $1.0\text{ bit}$. Pada titik ini, kita sama sekali tidak dapat menebak kelas sampel berikutnya (ketidakpastian maksimum).
> 4. **Titik Nol Penuh ($p = 0.0$ dan $p = 1.0$):** Ketika seluruh sampel adalah negatif ($p = 0$) atau seluruh sampel adalah positif ($p = 1$), entropi bernilai tepat $0.0\text{ bit}$ karena kepastian status kelas bersifat absolut.

---

### 4.5 Contoh Komputasi Numerik Entropi Berbagai Komposisi Kelas
Untuk mengilustrasikan perhitungan entropi secara konkret, tinjau empat skenario himpunan sampel dengan total $N = 6$ data:

#### Kasus 1: Himpunan Murni Mutlak ($C_1 = 0, C_2 = 6$)
$$P(C_1) = \frac{0}{6} = 0, \quad P(C_2) = \frac{6}{6} = 1$$
$$\text{Entropy} = -0 \log_2 0 - 1 \log_2 1 = -0 - 0 = \mathbf{0.000\text{ bit}}$$

#### Kasus 2: Dominasi Tinggi ($C_1 = 1, C_2 = 5$)
$$P(C_1) = \frac{1}{6} \approx 0.1667, \quad P(C_2) = \frac{5}{6} \approx 0.8333$$
$$\text{Entropy} = -\left(\frac{1}{6} \log_2 \frac{1}{6}\right) - \left(\frac{5}{6} \log_2 \frac{5}{6}\right)$$
$$\text{Entropy} = -(0.1667 \times -2.5850) - (0.8333 \times -0.2630) = 0.4309 + 0.2191 = \mathbf{0.650\text{ bit}}$$

#### Kasus 3: Heterogenitas Menengah ($C_1 = 2, C_2 = 4$)
$$P(C_1) = \frac{2}{6} = \frac{1}{3} \approx 0.3333, \quad P(C_2) = \frac{4}{6} = \frac{2}{3} \approx 0.6667$$
$$\text{Entropy} = -\left(\frac{1}{3} \log_2 \frac{1}{3}\right) - \left(\frac{2}{3} \log_2 \frac{2}{3}\right)$$
$$\text{Entropy} = -(0.3333 \times -1.5850) - (0.6667 \times -0.5850) = 0.5283 + 0.3900 = \mathbf{0.918\text{ bit}}$$

#### Kasus 4: Seimbang Sempurna ($C_1 = 3, C_2 = 3$)
$$P(C_1) = \frac{3}{6} = 0.5, \quad P(C_2) = \frac{3}{6} = 0.5$$
$$\text{Entropy} = -(0.5 \log_2 0.5) - (0.5 \log_2 0.5) = -(0.5 \times -1) - (0.5 \times -1) = \mathbf{1.000\text{ bit}}$$

Tabel ringkasan komparasi komposisi kelas:

| Komposisi Kelas $(C_1, C_2)$ | $P(C_1)$ | $P(C_2)$ | Nilai Entropi (bit) | Tingkat Homogenitas |
| :---: | :---: | :---: | :---: | :--- |
| $(0, 6)$ atau $(6, 0)$ | $0.00$ | $1.00$ | **$0.000$** | Murni Mutlak (*Pure Node*) |
| $(1, 5)$ atau $(5, 1)$ | $0.17$ | $0.83$ | **$0.650$** | Sangat Homogen |
| $(2, 4)$ atau $(4, 2)$ | $0.33$ | $0.67$ | **$0.918$** | Cukup Heterogen |
| $(3, 3)$ | $0.50$ | $0.50$ | **$1.000$** | Tidak Murni Maksimal (*Impure*) |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Representasi Berbasis Atribut & Konsep Dasar Pohon Keputusan|Sebelumnya: 3. Representasi Berbasis Atribut]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Algoritma ID3 (Iterative Dichotomiser 3) & Information Gain|Selanjutnya: 5. Algoritma ID3 & Information Gain]]

---

## 5. Algoritma ID3 (Iterative Dichotomiser 3) & Information Gain

### 5.1 Paradigma Algoritma ID3: Greedy Top-Down Search
Algoritma **ID3 (*Iterative Dichotomiser 3*)** yang dirumuskan oleh J. Ross Quinlan pada tahun 1986 merupakan paradigma kanonikal dalam induksi pohon keputusan. 

Karakteristik operasional utama ID3:
1. **Pencarian Rakus (*Greedy / Myopic Search*):** Pada setiap simpul, ID3 memilih atribut terbaik yang memberikan reduksi entropi terbesar saat itu juga, tanpa melakukan penelusuran balik (*no backtracking*) jika pilihan lokal tersebut ternyata menghasilkan pohon keseluruhan yang suboptimal.
2. **Top-Down Induction of Decision Trees (TDIDT):** Pohon dibangun dari simpul akar ke bawah (*divide-and-conquer*). Dataset dipecah menjadi beberapa subset data berdasarkan nilai-nilai atribut terpilih, dan algoritma dipanggil secara rekursif pada setiap subset cabang.
3. **Kriteria Penghentian Rekursi (*Stopping Criteria*):**
   - Seluruh sampel pada simpul saat ini memiliki label kelas yang sama (simpul menjadi daun dengan kelas tersebut).
   - Himpunan atribut yang tersisa telah kosong (simpul menjadi daun dengan label kelas mayoritas dari sampel di simpul tersebut).
   - Himpunan sampel data pada partisi kosong (daun dibuat dengan label kelas mayoritas dari simpul induk).

---

### 5.2 Formulasi Perolehan Informasi (Information Gain) & Entropi Ekspektasi
Kriteria seleksi atribut yang digunakan oleh ID3 adalah **Perolehan Informasi (*Information Gain*)**, yang merepresentasikan besarnya reduksi nilai entropi yang diperoleh setelah dataset pada simpul induk dipecah berdasarkan atribut $A$.

Formulasi matematis Information Gain:
$$\text{Gain}(S, A) = \text{Entropy}(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} \text{Entropy}(S_v)$$

*Keterangan Variabel:*
- $\text{Gain}(S, A)$ : Perolehan informasi jika dataset $S$ dipecah menggunakan atribut $A$.
- $\text{Entropy}(S)$ : Entropi awal dari himpunan sampel pada simpul induk $S$.
- $\text{Values}(A)$ : Himpunan seluruh kemungkinan nilai diskrit yang dimiliki oleh atribut $A$.
- $S_v$ : Subset data dari $S$ di mana atribut $A$ bernilai $v$, yakni $S_v = \{x \in S \mid A(x) = v\}$.
- $|S|$ : Jumlah total sampel data pada simpul induk $S$.
- $|S_v|$ : Jumlah sampel data pada subset partisi $S_v$.
- $\frac{|S_v|}{|S|}$ : Bobot proporsi ukuran partisi ke-$v$ terhadap ukuran simpul induk.
- $\sum_{v} \frac{|S_v|}{|S|} \text{Entropy}(S_v)$ : **Entropi Ekspektasi (*Expected Entropy / Remains*)**, yaitu rata-rata tertimbang entropi dari seluruh partisi anak.

**Aturan Keputusan ID3:** Atribut terpilih $A^*$ adalah atribut yang memaksimalisasi Information Gain:
$$A^* = \arg\max_{A} \text{Gain}(S, A)$$

---

### 5.3 Tracing Komputasi Manual: Penentuan Simpul Akar (Root Node) Dataset Cuaca
Mari kita lakukan *tracing* komputasi matematis secara eksak untuk menentukan simpul akar pohon keputusan pada dataset Play Tennis (14 data):

#### Langkah 1: Kalkulasi Entropi Simpul Induk $S$
Dari total 14 sampel data:
- Jumlah kelas `Yes` ($p_{\text{yes}}$) = 9
- Jumlah kelas `No` ($p_{\text{no}}$) = 5
$$\text{Entropy}(S) = -\frac{9}{14} \log_2\left(\frac{9}{14}\right) - \frac{5}{14} \log_2\left(\frac{5}{14}\right)$$
$$\text{Entropy}(S) = -(0.6429 \times -0.6374) - (0.3571 \times -1.4854) = 0.4098 + 0.5305 = \mathbf{0.9403\text{ bit}} \approx 0.94\text{ bit}$$

#### Langkah 2: Evaluasi Keempat Calon Atribut

![[ai-p12-id3-attribute-selection-root-07.png]]

> [!info] Analisis Teknis Komparasi Information Gain Simpul Akar
> 1. **Atribut Outlook (Cuaca):**
>    - Cabang `Sunny` (5 sampel: 2 Yes, 3 No):
>      $$\text{Entropy}(S_{\text{Sunny}}) = -\frac{2}{5}\log_2\left(\frac{2}{5}\right) - \frac{3}{5}\log_2\left(\frac{3}{5}\right) = \mathbf{0.9710\text{ bit}}$$
>    - Cabang `Overcast` (4 sampel: 4 Yes, 0 No):
>      $$\text{Entropy}(S_{\text{Overcast}}) = \mathbf{0.0000\text{ bit}} \quad (\text{Murni!})$$
>    - Cabang `Rainy` (5 sampel: 3 Yes, 2 No):
>      $$\text{Entropy}(S_{\text{Rainy}}) = -\frac{3}{5}\log_2\left(\frac{3}{5}\right) - \frac{2}{5}\log_2\left(\frac{2}{5}\right) = \mathbf{0.9710\text{ bit}}$$
>    - Entropi Ekspektasi:
>      $$\text{Expected Entropy}(\text{Outlook}) = \frac{5}{14}(0.9710) + \frac{4}{14}(0.0) + \frac{5}{14}(0.9710) = 0.3468 + 0 + 0.3468 = \mathbf{0.6936\text{ bit}}$$
>    - Perolehan Informasi:
>      $$\text{Gain}(S, \text{Outlook}) = 0.9403 - 0.6936 = \mathbf{0.2467\text{ bit}} \approx 0.25\text{ bit}$$
>
> 2. **Atribut Humidity (Kelembaban):**
>    - Cabang `High` (7 sampel: 3 Yes, 4 No): $\text{Entropy} = -\frac{3}{7}\log_2(3/7) - \frac{4}{7}\log_2(4/7) = 0.9852\text{ bit}$
>    - Cabang `Normal` (7 sampel: 6 Yes, 1 No): $\text{Entropy} = -\frac{6}{7}\log_2(6/7) - \frac{1}{7}\log_2(1/7) = 0.5917\text{ bit}$
>    - Entropi Ekspektasi: $\frac{7}{14}(0.9852) + \frac{7}{14}(0.5917) = 0.4926 + 0.2958 = \mathbf{0.7884\text{ bit}}$
>    - $\text{Gain}(S, \text{Humidity}) = 0.9403 - 0.7884 = \mathbf{0.1519\text{ bit}} \approx 0.15\text{ bit}$
>
> 3. **Atribut Temperature (Suhu):**
>    - Cabang `Hot` (4 sampel: 2 Yes, 2 No): $\text{Entropy} = 1.0000\text{ bit}$
>    - Cabang `Mild` (6 sampel: 4 Yes, 2 No): $\text{Entropy} = 0.9183\text{ bit}$
>    - Cabang `Cool` (4 sampel: 3 Yes, 1 No): $\text{Entropy} = 0.8113\text{ bit}$
>    - Entropi Ekspektasi: $\frac{4}{14}(1.0) + \frac{6}{14}(0.9183) + \frac{4}{14}(0.8113) = 0.2857 + 0.3936 + 0.2318 = \mathbf{0.9111\text{ bit}}$
>    - $\text{Gain}(S, \text{Temperature}) = 0.9403 - 0.9111 = \mathbf{0.0292\text{ bit}} \approx 0.03\text{ bit}$
>
> 4. **Atribut Windy (Kondisi Angin):**
>    - Cabang `FALSE` (8 sampel: 6 Yes, 2 No): $\text{Entropy} = 0.8113\text{ bit}$
>    - Cabang `TRUE` (6 sampel: 3 Yes, 3 No): $\text{Entropy} = 1.0000\text{ bit}$
>    - Entropi Ekspektasi: $\frac{8}{14}(0.8113) + \frac{6}{14}(1.0000) = 0.4636 + 0.4286 = \mathbf{0.8922\text{ bit}}$
>    - $\text{Gain}(S, \text{Windy}) = 0.9403 - 0.8922 = \mathbf{0.0481\text{ bit}} \approx 0.05\text{ bit}$
>
> **Keputusan Simpul Akar:** Karena $\text{Gain}(S, \text{Outlook}) = 0.2467\text{ bit}$ adalah yang tertinggi di antara seluruh kandidat, maka **`Outlook`** secara mutlak terpilih sebagai **Simpul Akar (*Root Node*)**!

---

### 5.4 Rekursi Percabangan Subpohon Sunny (Outlook = Sunny)
Setelah `Outlook` menjadi simpul akar:
- Cabang `Overcast` memiliki 4 sampel berlabel `Yes` semua $\to$ langsung dibentuk simpul daun `YES`.
- Cabang `Sunny` memiliki 5 sampel data (D1, D2, D8, D9, D11): 2 Yes, 3 No.
- Entropi lokal simpul ini adalah $\text{Entropy}(S_{\text{Sunny}}) = 0.9710\text{ bit}$.
- Atribut yang tersisa untuk dievaluasi pada cabang ini adalah: `Humidity`, `Temperature`, dan `Windy`.

![[ai-p12-id3-split-sunny-branch-08.png]]

> [!info] Analisis Teknis Pemecahan Cabang Sunny
> 1. **Uji Atribut Humidity:**
>    - `High` (3 sampel: D1, D2, D8 $\to$ semuanya `No`): $\text{Entropy} = 0.0\text{ bit}$
>    - `Normal` (2 sampel: D9, D11 $\to$ semuanya `Yes`): $\text{Entropy} = 0.0\text{ bit}$
>    - Entropi Ekspektasi: $\frac{3}{5}(0.0) + \frac{2}{5}(0.0) = \mathbf{0.0\text{ bit}}$
>    - Perolehan Informasi:
>      $$\text{Gain}(S_{\text{Sunny}}, \text{Humidity}) = 0.9710 - 0.0 = \mathbf{0.9710\text{ bit}} \quad (\text{Maksimal!})$$
> 2. **Uji Atribut Temperature:**
>    - `Hot` (2 sampel: 0 Yes, 2 No) $\to \text{Entropy} = 0.0$
>    - `Mild` (2 sampel: 1 Yes, 1 No) $\to \text{Entropy} = 1.0$
>    - `Cool` (1 sampel: 1 Yes, 0 No) $\to \text{Entropy} = 0.0$
>    - Entropi Ekspektasi: $\frac{2}{5}(0) + \frac{2}{5}(1.0) + \frac{1}{5}(0) = 0.40\text{ bit}$
>    - $\text{Gain} = 0.9710 - 0.40 = \mathbf{0.5710\text{ bit}}$
> 3. **Uji Atribut Windy:**
>    - `FALSE` (3 sampel: 1 Yes, 2 No) $\to \text{Entropy} = 0.9183$
>    - `TRUE` (2 sampel: 1 Yes, 1 No) $\to \text{Entropy} = 1.0000$
>    - Entropi Ekspektasi: $\frac{3}{5}(0.9183) + \frac{2}{5}(1.0) = 0.9510\text{ bit}$
>    - $\text{Gain} = 0.9710 - 0.9510 = \mathbf{0.0200\text{ bit}}$
>
> **Keputusan Subpohon:** Pilih **`Humidity`**! Karena nilai entropi ekspektasinya nol, pembagian ini menghasilkan dua daun murni: `Humidity = High` $\to$ **No**, dan `Humidity = Normal` $\to$ **Yes**.

---

### 5.5 Rekursi Percabangan Subpohon Rainy (Outlook = Rainy)
Cabang `Rainy` memuat 5 sampel data (D4, D5, D6, D10, D14): 3 Yes, 2 No.
Entropi lokal simpul ini adalah $\text{Entropy}(S_{\text{Rainy}}) = 0.9710\text{ bit}$.
Atribut yang tersisa: `Humidity`, `Temperature`, dan `Windy`.

![[ai-p12-id3-split-rainy-branch-09.png]]

> [!info] Analisis Teknis Pemecahan Cabang Rainy
> 1. **Uji Atribut Humidity:**
>    - `High` (2 sampel: D4-Yes, D14-No) $\to \text{Entropy} = 1.0\text{ bit}$
>    - `Normal` (3 sampel: D5-Yes, D6-No, D10-Yes) $\to \text{Entropy} = 0.9183\text{ bit}$
>    - Entropi Ekspektasi: $\frac{2}{5}(1.0) + \frac{3}{5}(0.9183) = 0.9510\text{ bit}$
>    - $\text{Gain} = 0.9710 - 0.9510 = \mathbf{0.0200\text{ bit}}$
> 2. **Uji Atribut Temperature:**
>    - `Hot` (0 sampel)
>    - `Mild` (3 sampel: D4-Yes, D10-Yes, D14-No) $\to \text{Entropy} = 0.9183\text{ bit}$
>    - `Cool` (2 sampel: D5-Yes, D6-No) $\to \text{Entropy} = 1.0000\text{ bit}$
>    - Entropi Ekspektasi: $\frac{3}{5}(0.9183) + \frac{2}{5}(1.0) = 0.9510\text{ bit}$
>    - $\text{Gain} = 0.9710 - 0.9510 = \mathbf{0.0200\text{ bit}}$
> 3. **Uji Atribut Windy:**
>    - `FALSE` / Weak (3 sampel: D4, D5, D10 $\to$ semuanya `Yes`): $\text{Entropy} = \mathbf{0.0\text{ bit}}$
>    - `TRUE` / Strong (2 sampel: D6, D14 $\to$ semuanya `No`): $\text{Entropy} = \mathbf{0.0\text{ bit}}$
>    - Entropi Ekspektasi: $\frac{3}{5}(0.0) + \frac{2}{5}(0.0) = \mathbf{0.0\text{ bit}}$
>    - $\text{Gain} = 0.9710 - 0.0 = \mathbf{0.9710\text{ bit}} \quad (\text{Maksimal!})$
>
> **Keputusan Subpohon:** Pilih **`Windy`**! Pembagian ini langsung menghasilkan daun murni: `Windy = FALSE` $\to$ **Yes**, dan `Windy = TRUE` $\to$ **No**.

---

### 5.6 Pohon Keputusan Final ID3 & Pseudocode Formal
Dengan selesainya seluruh cabang rekursif, diperoleh struktur akhir pohon keputusan Play Tennis:

![[ai-p12-id3-final-tree-10.png]]

> [!info] Analisis Teknis Pohon Keputusan Final
> - Pohon memiliki kedalaman maksimum 2 tingkat di bawah akar.
> - Jumlah simpul internal: 3 simpul (`Outlook`, `Humidity`, `Windy`).
> - Jumlah daun terminal: 5 daun (3 daun `Yes`, 2 daun `No`).
> - Pohon ini memiliki akurasi klasifikasi 100% pada dataset pelatihan, tanpa menyertakan atribut `Temperature` yang redundan.

Berikut adalah algoritma rekursif formal ID3:

```text
Algorithm ID3(Examples, Target_Attribute, Attributes):
1. Buat simpul Root.
2. If seluruh Examples bernilai positif:
       Return Root sebagai simpul daun dengan label = Yes.
3. If seluruh Examples bernilai negatif:
       Return Root sebagai simpul daun dengan label = No.
4. If Attributes kosong:
       Return Root sebagai simpul daun dengan label = Mayoritas(Examples).
5. A* <- Atribut dalam Attributes yang memaksimalisasi Gain(Examples, A).
6. Tetapkan A* sebagai atribut pengujian pada Root.
7. For each nilai v dari A*:
       Tambahkan cabang baru di bawah Root yang berkorespondensi dengan uji (A* = v).
       Examples_v <- subset Examples di mana A* = v.
       If Examples_v kosong:
           Tambahkan simpul daun dengan label = Mayoritas(Examples).
       Else:
           Tambahkan subpohon hasil ID3(Examples_v, Target_Attribute, Attributes \ {A*}).
8. Return Root.
```

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Landasan Teori Informasi Shannon & Formulasi Entropi|Sebelumnya: 4. Landasan Teori Informasi Shannon]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Ekstraksi Aturan Produksi, Bias Induktif, & Studi Kasus Tugas|Selanjutnya: 6. Ekstraksi Aturan Produksi & Bias Induktif]]

---

## 6. Ekstraksi Aturan Produksi, Bias Induktif, & Studi Kasus Tugas

### 6.1 Konversi Pohon Menjadi Aturan Produksi (Rule Induction)
Salah satu keunggulan terbesar pohon keputusan dibandingkan model kotak-hitam (*black-box*) seperti jaringan saraf tiruan adalah sifatnya yang sangat mudah diinterpretasikan oleh manusia (*white-box model*). Struktur pohon dapat ditransformasikan secara langsung menjadi sekumpulan **aturan produksi IF-THEN (*Production Rules*)**.

Prosedur transformasi aturan:
- Setiap jalur tunggal yang membentang dari simpul akar menuju salah satu simpul daun diekstraksi menjadi satu aturan mandiri.
- Seluruh kondisi pengujian atribut pada simpul-simpul internal di sepanjang jalur digabungkan menggunakan operator konjungsi logika **`AND`** ($\land$) untuk membentuk premis (*antecedent*).
- Label kelas pada simpul daun terminal ditetapkan sebagai kesimpulan (*consequent*).

![[ai-p12-tree-to-rules-conversion-11.png]]

> [!info] Analisis Teknis Pemetaan Pohon Menjadi Aturan
> Dari pohon keputusan Play Tennis yang telah dibangun, diekstraksi tepat 5 aturan produksi:
> - $R_1$: $\mathbf{IF} \ (\text{Outlook} = \text{Sunny}) \land (\text{Humidity} = \text{High}) \ \mathbf{THEN} \ \text{Play} = \text{No}$
> - $R_2$: $\mathbf{IF} \ (\text{Outlook} = \text{Sunny}) \land (\text{Humidity} = \text{Normal}) \ \mathbf{THEN} \ \text{Play} = \text{Yes}$
> - $R_3$: $\mathbf{IF} \ (\text{Outlook} = \text{Overcast}) \ \mathbf{THEN} \ \text{Play} = \text{Yes}$
> - $R_4$: $\mathbf{IF} \ (\text{Outlook} = \text{Rain}) \land (\text{Wind} = \text{Strong}) \ \mathbf{THEN} \ \text{Play} = \text{No}$
> - $R_5$: $\mathbf{IF} \ (\text{Outlook} = \text{Rain}) \land (\text{Wind} = \text{Weak}) \ \mathbf{THEN} \ \text{Play} = \text{Yes}$

---

### 6.2 Sifat Himpunan Aturan: Saling Lepas (Mutually Exclusive) & Lengkap (Exhaustive)
Himpunan aturan produksi yang ditransformasikan langsung dari pohon keputusan memiliki dua karakteristik logis yang sangat istimewa:
1. **Saling Lepas (*Mutually Exclusive*):**  
   Aturan-aturan tersebut tidak akan pernah mengalami konflik. Setiap instance data sampel uji pasti mengaktifkan (*firing*) **tepat satu aturan saja**. Hal ini disebabkan karena pada setiap simpul internal, cabang-cabang nilai atribut bersifat partisi terpisah (*disjoint*).
2. **Lengkap Menyeluruh (*Exhaustive*):**  
   Kombinasi aturan mencakup seluruh kemungkinan kasus dalam domain diskrit yang didefinisikan oleh struktur pohon. Tidak ada satu pun sampel data valid yang tidak memiliki aturan penentu kelas.

---

### 6.3 Bias Induktif pada ID3: Preference Bias vs Restriction Bias
Setiap algoritma pembelajaran induktif wajib memiliki **bias induktif (*inductive bias*)**, yaitu sekumpulan asumsi implisit yang digunakan algoritma untuk memprediksi keluaran dari masukan yang belum pernah diobservasi. Tanpa bias induktif, sebuah model tidak akan mampu melakukan generalisasi sama sekali.

Dalam literatur pembelajaran mesin, bias induktif dibedakan menjadi dua jenis:
1. **Restriction Bias (Bias Bahasa / Representasi):** Keterbatasan yang bersumber dari ekspresivitas bahasa representasi ruang hipotesis ($\mathcal{H}$).
   - *Contoh:* Model regresi linier memiliki *restriction bias* ketat karena mengasumsikan fungsi target wajib berupa garis lurus ($y = ax + b$).
   - *Pada ID3:* ID3 memiliki *restriction bias* yang sangat longgar (hampir nol), karena pohon keputusan berdomain diskrit mampu merepresentasikan fungsi logika apa pun (himpunan hipotesisnya mencakup seluruh kalimat DNF).
2. **Preference Bias (Bias Preferensi / Pencarian):** Preferensi algoritma dalam memilih satu hipotesis di atas hipotesis konsisten lainnya di dalam ruang hipotesis yang luas.
   - *Pada ID3:* ID3 memiliki *preference bias* yang kuat:
     - **Pohon yang Lebih Pendek Lebih Disukai:** ID3 memprioritaskan pohon berkedalaman minimum (*Ockham's Razor*).
     - **Atribut Ber-Information Gain Tinggi Diletakkan di Dekat Akar:** ID3 lebih memilih hipotesis yang menguji atribut dengan perolehan informasi Shannon terbesar terlebih dahulu.

#### Keterbatasan Inheren Algoritma ID3:
- **Bias Terhadap Atribut Multivalue:** ID3 sangat menyukai atribut yang memiliki banyak nilai unik (misalnya atribut `ID_Pelanggan` atau `Tanggal`). Atribut semacam ini akan memecah data menjadi subset-subset kecil beranggotakan satu sampel dengan entropi nol, menghasilkan *gain* semu yang tinggi namun tidak berfaedah untuk generalisasi. Solusi untuk masalah ini diperkenalkan pada algoritma penerusnya, **C4.5**, menggunakan metrik **Gain Ratio** yang dinormalisasi dengan *Split Information*.
- **Ketidakmampuan Menangani Nilai Kontinu & Missing Values:** ID3 murni hanya dirancang untuk atribut kategorikal diskrit. C4.5 memperluasnya dengan melakukan partisi dinamis berbasis ambang batas (*threshold splitting*).
- **Overfitting pada Data Bising:** ID3 akan terus membelah simpul hingga seluruh daun bernilai murni atau atribut habis. Solusinya adalah melakukan **Pemangkasan Pohon (*Tree Pruning*)**, baik *pre-pruning* (menghentikan pertumbuhan lebih awal) maupun *post-pruning* (memotong cabang yang tidak signifikan setelah pohon selesai dibangun).

---

### 6.4 Analisis Tugas 1: Dataset Menunggu Meja Restoran (Restaurant Waiting Problem)
Pada slide perkuliahan 31-32, diberikan tugas untuk menganalisis pembentukan pohon keputusan pada masalah menunggu meja restoran dengan 10 atribut dan 12 data contoh ($X_1$ hingga $X_{12}$).

Mari kita hitung secara analitis penentuan simpul akar untuk dataset ini:
- Total sampel $N = 12$, dengan 6 sampel positif (`Wait = T`) dan 6 sampel negatif (`Wait = F`).
- Entropi awal simpul induk:
  $$\text{Entropy}(S) = -0.5 \log_2(0.5) - 0.5 \log_2(0.5) = \mathbf{1.0000\text{ bit}}$$

Mari kita komparasikan Information Gain untuk beberapa atribut kunci:
1. **Atribut Patrons (Jumlah Pengunjung):**
   - `None` (2 sampel: $X_7, X_{11} \to$ keduanya `F`): $\text{Entropy} = 0.0\text{ bit}$
   - `Some` (4 sampel: $X_1, X_3, X_6, X_8 \to$ semuanya `T`): $\text{Entropy} = 0.0\text{ bit}$
   - `Full` (6 sampel: $X_2, X_4, X_5, X_9, X_{10}, X_{12} \to$ 2 `T`, 4 `F`):
     $$\text{Entropy}(S_{\text{Full}}) = -\frac{2}{6}\log_2\left(\frac{2}{6}\right) - \frac{4}{6}\log_2\left(\frac{4}{6}\right) = \mathbf{0.9183\text{ bit}}$$
   - Entropi Ekspektasi:
     $$\text{Expected Entropy}(\text{Patrons}) = \frac{2}{12}(0) + \frac{4}{12}(0) + \frac{6}{12}(0.9183) = 0 + 0 + 0.4591 = \mathbf{0.4591\text{ bit}}$$
   - Perolehan Informasi:
     $$\text{Gain}(S, \text{Patrons}) = 1.0000 - 0.4591 = \mathbf{0.5409\text{ bit}}$$

2. **Atribut Hungry (Kelaparan):**
   - `T` (7 sampel: 5 `T`, 2 `F`) $\to \text{Entropy} = -\frac{5}{7}\log_2(5/7) - \frac{2}{7}\log_2(2/7) = 0.8631\text{ bit}$
   - `F` (5 sampel: 1 `T`, 4 `F`) $\to \text{Entropy} = -\frac{1}{5}\log_2(1/5) - \frac{4}{5}\log_2(4/5) = 0.7219\text{ bit}$
   - Entropi Ekspektasi: $\frac{7}{12}(0.8631) + \frac{5}{12}(0.7219) = 0.5035 + 0.3008 = \mathbf{0.8043\text{ bit}}$
   - $\text{Gain}(S, \text{Hungry}) = 1.0000 - 0.8043 = \mathbf{0.1957\text{ bit}}$

3. **Atribut Type (Jenis Kuliner):**
   - `French` (2 sampel: 1 `T`, 1 `F`) $\to \text{Entropy} = 1.0000\text{ bit}$
   - `Italian` (2 sampel: 1 `T`, 1 `F`) $\to \text{Entropy} = 1.0000\text{ bit}$
   - `Thai` (4 sampel: 2 `T`, 2 `F`) $\to \text{Entropy} = 1.0000\text{ bit}$
   - `Burger` (4 sampel: 2 `T`, 2 `F`) $\to \text{Entropy} = 1.0000\text{ bit}$
   - Entropi Ekspektasi: $\frac{2}{12}(1) + \frac{2}{12}(1) + \frac{4}{12}(1) + \frac{4}{12}(1) = \mathbf{1.0000\text{ bit}}$
   - $\text{Gain}(S, \text{Type}) = 1.0000 - 1.0000 = \mathbf{0.0000\text{ bit}}$

> [!important] Implikasi Pembelajaran pada Kasus Restoran
> - Atribut **`Patrons`** menghasilkan Information Gain tertinggi ($0.5409\text{ bit}$), sehingga terpilih sebagai simpul akar! Cabang `None` langsung menjadi daun `Wait = No`, dan cabang `Some` langsung menjadi daun `Wait = Yes`. Hanya cabang `Full` yang perlu dipecah lebih lanjut.
> - Atribut **`Type`** memiliki $\text{Gain} = 0.0000\text{ bit}$. Hal ini membuktikan secara matematis bahwa jenis kuliner tidak memiliki pengaruh statistik apa pun terhadap keputusan menunggu meja.

---

### 6.5 Analisis Tugas 2: Dataset Penentuan Hipertensi & Inkonsistensi Data Empiris
Pada slide perkuliahan 33, disajikan dataset medis untuk memprediksi penyakit hipertensi berdasarkan 8 orang pasien:

![[ai-p12-tugas-hipertensi-dataset-13.png]]

| No | Nama Pasien | Usia | Berat Badan | Jenis Kelamin | Hipertensi? (Target) |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | Ali | muda | overweight | pria | **ya** |
| 2 | Edi | muda | underweight | pria | **tidak** |
| 3 | Annie | muda | average | wanita | **tidak** |
| 4 | Budiman | tua | overweight | pria | **tidak** |
| 5 | Herman | tua | overweight | pria | **ya** |
| 6 | Didi | muda | underweight | pria | **tidak** |
| 7 | Rina | tua | overweight | wanita | **ya** |
| 8 | Gatot | tua | average | pria | **tidak** |

#### Langkah 1: Kalkulasi Entropi Awal Populasi Pasien
Dari 8 orang pasien, terdapat 3 pasien dengan Hipertensi (`ya`) dan 5 pasien tanpa Hipertensi (`tidak`):
$$P(\text{ya}) = \frac{3}{8} = 0.375, \quad P(\text{tidak}) = \frac{5}{8} = 0.625$$
$$\text{Entropy}(S) = -0.375 \log_2(0.375) - 0.625 \log_2(0.625)$$
$$\text{Entropy}(S) = -(0.375 \times -1.4150) - (0.625 \times -0.6781) = 0.5306 + 0.4238 = \mathbf{0.9544\text{ bit}}$$

#### Langkah 2: Evaluasi Information Gain Tiap Atribut

1. **Atribut Usia (muda vs tua):**
   - `muda` (4 pasien: Ali-ya, Edi-tidak, Annie-tidak, Didi-tidak $\to$ 1 ya, 3 tidak):
     $$\text{Entropy}(S_{\text{muda}}) = -\frac{1}{4}\log_2(1/4) - \frac{3}{4}\log_2(3/4) = 0.5000 + 0.3113 = \mathbf{0.8113\text{ bit}}$$
   - `tua` (4 pasien: Budiman-tidak, Herman-ya, Rina-ya, Gatot-tidak $\to$ 2 ya, 2 tidak):
     $$\text{Entropy}(S_{\text{tua}}) = \mathbf{1.0000\text{ bit}}$$
   - Entropi Ekspektasi: $\frac{4}{8}(0.8113) + \frac{4}{8}(1.0000) = 0.4056 + 0.5000 = \mathbf{0.9056\text{ bit}}$
   - $\text{Gain}(S, \text{Usia}) = 0.9544 - 0.9056 = \mathbf{0.0488\text{ bit}}$

2. **Atribut Berat Badan (overweight vs underweight vs average):**
   - `overweight` (4 pasien: Ali-ya, Budiman-tidak, Herman-ya, Rina-ya $\to$ 3 ya, 1 tidak):
     $$\text{Entropy}(S_{\text{overweight}}) = -\frac{3}{4}\log_2(3/4) - \frac{1}{4}\log_2(1/4) = 0.3113 + 0.5000 = \mathbf{0.8113\text{ bit}}$$
   - `underweight` (2 pasien: Edi-tidak, Didi-tidak $\to$ 0 ya, 2 tidak): $\text{Entropy} = \mathbf{0.0000\text{ bit}}$
   - `average` (2 pasien: Annie-tidak, Gatot-tidak $\to$ 0 ya, 2 tidak): $\text{Entropy} = \mathbf{0.0000\text{ bit}}$
   - Entropi Ekspektasi:
     $$\text{Expected Entropy}(\text{Berat}) = \frac{4}{8}(0.8113) + \frac{2}{8}(0.0) + \frac{2}{8}(0.0) = \mathbf{0.4056\text{ bit}}$$
   - Perolehan Informasi:
     $$\text{Gain}(S, \text{Berat}) = 0.9544 - 0.4056 = \mathbf{0.5488\text{ bit}} \quad (\text{TERTINGGI!})$$

3. **Atribut Kelamin (pria vs wanita):**
   - `pria` (6 pasien: Ali-ya, Edi-tidak, Budiman-tidak, Herman-ya, Didi-tidak, Gatot-tidak $\to$ 2 ya, 4 tidak):
     $$\text{Entropy}(S_{\text{pria}}) = -\frac{2}{6}\log_2(2/6) - \frac{4}{6}\log_2(4/6) = \mathbf{0.9183\text{ bit}}$$
   - `wanita` (2 pasien: Annie-tidak, Rina-ya $\to$ 1 ya, 1 tidak): $\text{Entropy} = \mathbf{1.0000\text{ bit}}$
   - Entropi Ekspektasi: $\frac{6}{8}(0.9183) + \frac{2}{8}(1.0000) = 0.6887 + 0.2500 = \mathbf{0.9387\text{ bit}}$
   - $\text{Gain}(S, \text{Kelamin}) = 0.9544 - 0.9387 = \mathbf{0.0157\text{ bit}}$

Tabel Komparasi Gain Root:

| Atribut Kandidat | Entropi Ekspektasi (bit) | Information Gain (bit) | Status Seleksi |
| :--- | :---: | :---: | :--- |
| **Berat Badan** | **$0.4056$** | **$0.5488$** | **Terpilih sebagai Root!** |
| Usia | $0.9056$ | $0.0488$ | Ditolak |
| Kelamin | $0.9387$ | $0.0157$ | Ditolak |

#### Langkah 3: Evaluasi Percabangan dan Penyingkapan Fenomena Anomali Inkonsistensi Data
Setelah atribut `Berat Badan` dipilih sebagai akar:
- Cabang `underweight` (2 pasien) $\to$ Daun `Hipertensi = tidak`.
- Cabang `average` (2 pasien) $\to$ Daun `Hipertensi = tidak`.
- Cabang `overweight` (4 pasien: Ali, Budiman, Herman, Rina) $\to$ memiliki 3 `ya` dan 1 `tidak`.

Jika kita mencoba memecah cabang `overweight` menggunakan atribut yang tersisa (`Usia` atau `Kelamin`):
Perhatikan pasien ke-4 (**Budiman**) dan pasien ke-5 (**Herman**):
- **Budiman:** $\text{Usia} = \text{tua}, \ \text{Berat} = \text{overweight}, \ \text{Kelamin} = \text{pria} \implies \text{Hipertensi} = \mathbf{tidak}$
- **Herman:** $\text{Usia} = \text{tua}, \ \text{Berat} = \text{overweight}, \ \text{Kelamin} = \text{pria} \implies \text{Hipertensi} = \mathbf{ya}$

> [!warning] Pelajaran Kritis Rekayasa AI: Data Inkonsisten (Conflicting / Noisy Instances)
> Pasien Budiman dan Herman memiliki **kombinasi seluruh nilai atribut prediktor yang identik 100%**, namun memiliki **label kelas target yang saling bertolak belakang** (Budiman tidak hipertensi, sedangkan Herman hipertensi)!
>
> Ini adalah fenomena nyata dalam *data science* yang menunjukkan bahwa:
> 1. **Ruang Fitur Tidak Cukup (*Incomplete Feature Space*):** Atribut yang tersedia (Usia, Berat, Kelamin) tidak mencukupi untuk memisahkan data secara deterministik. Diperlukan fitur klinis tambahan (misalnya kadar kolesterol, riwayat genetik keluarga, atau kebiasaan merokok).
> 2. **Resolusi Algoritmik pada Daun:** Karena kedua atribut pemecah telah habis dan data tetap tidak murni, algoritma ID3 tidak dapat membuat simpul murni. Solusi standarnya adalah menghentikan pemecahan dan menetapkan simpul daun berbasis **suara mayoritas (*majority voting*)** yakni `Hipertensi = ya` (karena terdapat 3 ya vs 1 tidak), atau mengembalikan **distribusi probabilitas kelas** ($P(\text{ya} \mid \text{overweight}) = 0.75$, $P(\text{tidak} \mid \text{overweight}) = 0.25$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Algoritma ID3 (Iterative Dichotomiser 3) & Information Gain|Sebelumnya: 5. Algoritma ID3 & Information Gain]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: Bank Flashcard]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kecerdasan-buatan/p12

Apa definisi formal Machine Learning menurut paradigma Artificial Intelligence?::Domain AI yang berfokus membangun sistem komputer adaptif yang mampu meningkatkan kompetensi dan/atau efisiensinya melalui pembelajaran dari data masukan atau dari akumulasi pengalaman pemecahan masalahnya sendiri.

Mengapa perancang tidak boleh hanya mengandalkan pemrograman aturan statis (*handcrafted*) untuk agen cerdas?
?
1. Lingkungan dunia nyata bersifat dinamis dan berubah seiring waktu (*non-stationary environments*).
2. Perancang manusia tidak maha tahu dan mustahil mampu mengantisipasi seluruh kontinjensi serta aturan perkecualian (*knowledge acquisition bottleneck*).

Sebutkan 4 komponen fungsional dalam arsitektur kanonikal Learning Agent menurut Russell & Norvig!
?
1. **Critic:** Mengevaluasi perilaku agen terhadap standar performansi eksternal (*performance standard*) untuk menghasilkan sinyal umpan balik (*feedback*).
2. **Learning Element:** Merumuskan modifikasi dan perbaikan model pengetahuan (*changes*) berdasarkan feedback dan tujuan belajar.
3. **Performance Element:** Komponen operasional yang memilih tindakan ke efektor berdasarkan persepsi sensor.
4. **Problem Generator:** Menyarankan eksperimen aksi eksploratif demi menemukan pengalaman dan informasi baru.

Jelaskan perbedaan mendasar antara tugas Supervised Learning, Unsupervised Learning, dan Reinforcement Learning!
?
1. **Supervised Learning:** Belajar dari pasangan input dan label target yang diharapkan ($x, y$) untuk mengestimasi fungsi pemetaan $y = f(x)$.
2. **Unsupervised Learning:** Belajar dari sekumpulan data input tanpa label ($x$) untuk menemukan pola keteraturan atau klaster alami (*clustering*).
3. **Reinforcement Learning:** Belajar melalui interaksi aktif dengan lingkungan (*trial-and-error*) untuk memaksimalkan akumulasi sinyal penghargaan numerik (*reward*).

Apa yang dimaksud dengan Pure Inductive Inference dalam pembelajaran induktif?::Proses pembelajaran di mana agen mengekstrak fungsi hipotesis $h$ yang mengaproksimasi fungsi sejati $f$ dari data sampel pelatihan tanpa dibekali pengetahuan awal (*prior knowledge*) apa pun mengenai fungsi target tersebut.

Dalam pembelajaran mesin, prinsip ==Ockham's Razor== menyatakan bahwa di antara banyak hipotesis yang konsisten dengan data pelatihan, agen wajib memilih hipotesis yang paling ==sederhana (simple)== demi memaksimalkan generalisasi terhadap data baru.

Jelaskan fenomena overfitting pada permasalahan curve-fitting!
?
1. Terjadi ketika model menggunakan fungsi polinomial berderajat terlalu tinggi yang memaksakan diri melewati seluruh titik data pelatihan (termasuk derau acak).
2. Model memiliki akurasi 100% pada data latih ($\text{Loss}_{\text{train}} = 0$), namun berosilasi liar dan gagal total memprediksi data baru (*unseen test data*), yang menandakan tingginya varians model.

Mengapa pencarian induktif tidak boleh menggunakan ruang hipotesis yang terlalu kecil atau terlalu besar?
?
1. Jika ruang hipotesis terlalu kecil: Fungsi target sejati mungkin tidak dapat direpresentasikan sama sekali (*unrealisable hypothesis space*).
2. Jika ruang hipotesis terlalu besar: Menimbulkan ledakan kombinatorial penelusuran komputasi dan melahirkan terlalu banyak hipotesis konsisten semu yang mengaburkan generalisasi.

Tuliskan rumus Entropi Shannon untuk simpul $t$ dengan $c$ kelas target beserta satuan ukurannya!::$$\text{Entropy}(t) = -\sum_{j=1}^c p(j \mid t) \log_2 p(j \mid t)$$, dengan satuan informasi **bit**.

Kapan nilai entropi simpul mencapai nilai minimum ($0\text{ bit}$) dan maksimum ($\log_2 c\text{ bit}$)?
?
1. **Minimum ($0\text{ bit}$):** Tercapai ketika seluruh sampel data pada simpul tersebut homogen sempurna (berasal dari satu kelas yang sama).
2. **Maksimum ($\log_2 c\text{ bit}$):** Tercapai ketika sampel data terdistribusi secara seimbang merata sempurna ke semua kelas target (ketidakpastian tertinggi).

Tuliskan rumus Information Gain $\text{Gain}(S, A)$ yang digunakan algoritma ID3 untuk mengevaluasi atribut pemecah $A$!::$$\text{Gain}(S, A) = \text{Entropy}(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} \text{Entropy}(S_v)$$, di mana suku pengurang adalah entropi ekspektasi partisi anak.

Bagaimana sifat dua karakteristik himpunan aturan produksi yang diekstraksi dari pohon keputusan?
?
1. **Mutually Exclusive (Saling Lepas):** Setiap instance data pengujian hanya akan mengaktifkan tepat satu aturan saja (tidak ada konflik antar-aturan).
2. **Exhaustive (Lengkap Menyeluruh):** Kombinasi seluruh aturan mencakup seluruh kemungkinan kombinasi nilai atribut valid pada domain diskrit.

Jelaskan perbedaan antara Preference Bias dan Restriction Bias pada algoritma ID3!
?
1. **Restriction Bias:** Batasan pada ruang hipotesis yang dapat diekspresikan; pada ID3 bias ini longgar karena pohon keputusan mampu mengekspresikan kalimat logika DNF apa pun.
2. **Preference Bias:** Preferensi heuristik pencarian; ID3 secara aktif memprioritaskan pohon yang lebih pendek dan atribut dengan Information Gain tertinggi di dekat simpul akar.

Apa kelemahan utama kriteria Information Gain pada ID3 saat menghadapi atribut yang memiliki banyak nilai unik (seperti Nomor KTP)?::ID3 akan memprioritaskan atribut tersebut karena subset anak menjadi sangat kecil dan murni (entropi nol), menghasilkan perolehan informasi maksimal semu yang tidak berguna untuk generalisasi data baru.

---

## 📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Arsitektur Learning Agent)
Dalam arsitektur agen pembelajar standar Russell & Norvig, komponen manakah yang bertanggung jawab menyarankan tindakan eksperimen baru yang mungkin suboptimal dalam jangka pendek namun krusial untuk menemukan informasi baru jangka panjang?
A. Performance Element  
B. Problem Generator  
C. Learning Element  
D. Critic  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** B. Problem Generator
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Arsitektur agen pembelajar memisahkan empat modul fungsional:
> 1. **Critic:** Mengevaluasi tindakan agen terhadap tolok ukur eksternal (*performance standard*) untuk memberikan umpan balik evaluatif (*feedback*).
> 2. **Learning Element:** Merumuskan inovasi perbaikan model berdasarkan *feedback*.
> 3. **Performance Element:** Mengeksekusi pemilihan aksi operasional harian (*exploitation*).
> 4. **Problem Generator:** Bertugas mendorong **eksplorasi (*exploration*)**. Tanpa modul ini, agen akan terjebak pada perilaku *greedy* jangka pendek yang mengulang-ulang aksi yang sama dan tidak pernah menemukan strategi baru yang berpotensi jauh lebih unggul di wilayah lingkungan yang belum terpetakan.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena Performance Element bertugas memilih aksi operasional berdasarkan model saat ini, bukan memikirkan eksperimen eksploratif.
> - Opsi C salah karena Learning Element merancang perubahan aturan model, bukan mengeksekusi pembangkitan skenario masalah eksplorasi ke efektor.
> - Opsi D salah karena Critic hanya bertindak sebagai juri penilai performansi masa lalu.

---

### Soal 2 (Konseptual: Ruang Hipotesis & Induksi)
Pernyataan manakah di bawah ini yang paling tepat menggambarkan relasi logis representasi pohon keputusan terhadap kalimat logika proposisi?
A. Pohon keputusan hanya mampu merepresentasikan klausa Horn murni.  
B. Setiap pohon keputusan ekivalen secara semantik dengan kalimat logika dalam Bentuk Normal Disjungtif (Disjunctive Normal Form - DNF).  
C. Pohon keputusan tidak mampu merepresentasikan relasi disjungsi antar-fitur.  
D. Jalur dari akar ke daun merepresentasikan disjungsi kualitatif antarnilai atribut.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** B. Setiap pohon keputusan ekivalen secara semantik dengan kalimat logika dalam Bentuk Normal Disjungtif (Disjunctive Normal Form - DNF).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Secara formal logika matematika:
> 1. Setiap simpul pengujian di sepanjang jalur dari simpul akar menuju suatu daun berlabel positif membentuk sebuah **konjungsi kualitatif (AND)**:
>    $$\text{Path}_k = (A_1 = v_1) \land (A_2 = v_2) \land \dots \land (A_m = v_m)$$
> 2. Label positif akan bernilai benar jika salah satu dari jalur-jalur berlabel positif tersebut aktif. Dengan demikian, pohon keputusan secara keseluruhan dapat dituliskan sebagai **disjungsi (OR) dari kumpulan konjungsi (AND)**:
>    $$\text{Target} \iff \bigvee_{k} \text{Path}_k$$
>    Bentuk "OR dari beberapa term AND" merupakan definisi baku dari **Disjunctive Normal Form (DNF)**.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena pohon keputusan mampu merepresentasikan disjungsi penuh, bukan sekadar klausa Horn (yang membatasi maksimal satu literal positif).
> - Opsi C salah karena antar-jalur pada pohon keputusan dihubungkan oleh relasi disjungsi (OR).
> - Opsi D salah karena jalur dari akar ke daun merupakan relasi konjungsi (AND), bukan disjungsi.

---

### Soal 3 (Konseptual: Teori Informasi Shannon)
Jika suatu variabel acak memiliki 4 kemungkinan nilai status diskrit ($c = 4$) dan data terdistribusi secara seimbang merata pada keempat status tersebut, berapakah nilai entropi Shannon dari sistem tersebut?
A. $0.00\text{ bit}$  
B. $1.00\text{ bit}$  
C. $2.00\text{ bit}$  
D. $4.00\text{ bit}$  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** C. $2.00\text{ bit}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Rumus entropi Shannon:
> $$\text{Entropy}(S) = -\sum_{i=1}^c p_i \log_2 p_i$$
> Karena terdapat $c = 4$ status yang terdistribusi seimbang merata, maka probabilitas masing-masing status adalah:
> $$p_1 = p_2 = p_3 = p_4 = \frac{1}{4} = 0.25$$
> Substitusi nilai ke dalam rumus:
> $$\text{Entropy}(S) = -\sum_{i=1}^4 \frac{1}{4} \log_2\left(\frac{1}{4}\right) = -4 \left(\frac{1}{4} \times (-2)\right) = -(-2) = \mathbf{2.00\text{ bit}}$$
> Secara teori, $\text{Entropy}_{\max} = \log_2 c = \log_2 4 = 2\text{ bit}$. Artinya, dibutuhkan rata-rata 2 pertanyaan biner Ya/Tidak untuk mengidentifikasi status variabel secara pasti.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A adalah nilai minimum saat data homogen sempurna (1 kelas saja).
> - Opsi B adalah nilai entropi maksimum untuk 2 kelas seimbang ($\log_2 2 = 1$). Mahasiswa sering terkecoh menganggap entropi maksimum selalu bernilai 1 tanpa memperhatikan jumlah kelas $c$.
> - Opsi D keliru mengalikan langsung tanpa operasi logaritma.

---

### Soal 4 (Konseptual: Bias Induktif ID3)
Mengapa algoritma ID3 dikatakan memiliki *Preference Bias* yang kuat namun memiliki *Restriction Bias* yang lemah?
A. Karena ID3 membatasi ruang hipotesis hanya pada pohon berkedalaman 2, namun tidak memiliki preferensi pemilihan atribut.  
B. Karena ID3 mampu mengekspresikan fungsi logika apa pun pada atribut diskrit (ruang hipotesis lengkap), tetapi heuristik pencariannya secara aktif memprioritaskan pohon pendek dan atribut ber-gain tinggi di dekat akar.  
C. Karena ID3 menolak data yang mengandung nilai kontinu, namun menyukai pohon yang sangat rumit.  
D. Karena ID3 menggunakan teknik *backtracking* untuk memilih hipotesis terbaik dari ruang terbatas.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** B. Karena ID3 mampu mengekspresikan fungsi logika apa pun pada atribut diskrit (ruang hipotesis lengkap), tetapi heuristik pencariannya secara aktif memprioritaskan pohon pendek dan atribut ber-gain tinggi di dekat akar.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - **Restriction Bias:** Terkait batasan bahasa representasi $\mathcal{H}$. Karena pohon keputusan diskrit secara teoritis dapat merepresentasikan sembarang tabel kebenaran / fungsi proposisi DNF, ruang hipotesisnya lengkap mencakup seluruh fungsi Boolean. Jadi, tidak ada pembatasan bentuk fungsi (*low/no restriction bias*).
> - **Preference Bias:** Terkait urutan eksplorasi ruang $\mathcal{H}$. ID3 menggunakan pencarian rakus (*greedy hill-climbing*) yang dipandu oleh fungsi heuristik Information Gain. Hal ini menciptakan preferensi kuat terhadap pohon-pohon yang memiliki kedalaman dangkal (*shorter trees*) dan menguji atribut paling informatif terlebih dahulu (*Ockham's Razor preference*).
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena kedalaman pohon ID3 tidak dibatasi 2 tingkat, melainkan dapat tumbuh hingga seluruh atribut habis.
> - Opsi C salah mengartikan ketidakmampuan menangani data kontinu sebagai preference bias.
> - Opsi D salah besar karena ID3 bersifat *greedy* murni dan **tidak pernah melakukan backtracking**.

---

### Soal 5 (Hitungan: Entropi Simpul Biner)
Sebuah simpul pada pohon keputusan memuat 10 sampel data pasien, yang terdiri atas 8 pasien positif terinfeksi virus dan 2 pasien negatif terinfeksi virus. Hitunglah nilai Entropi Shannon dari simpul tersebut secara presisi! (Gunakan nilai $\log_2 0.8 \approx -0.3219$ dan $\log_2 0.2 \approx -2.3219$).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:** $\text{Entropy} \approx \mathbf{0.7219\text{ bit}}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Diketahui:
> - Total sampel $N = 10$
> - Sampel positif $n_+ = 8 \implies p_+ = \frac{8}{10} = 0.8$
> - Sampel negatif $n_- = 2 \implies p_- = \frac{2}{10} = 0.2$
> 
> Formulasi Entropi Biner:
> $$\text{Entropy}(S) = -p_+ \log_2(p_+) - p_- \log_2(p_-)$$
> 
> Substitusi nilai:
> $$\text{Entropy}(S) = -(0.8 \times \log_2 0.8) - (0.2 \times \log_2 0.2)$$
> $$\text{Entropy}(S) = -(0.8 \times (-0.3219)) - (0.2 \times (-2.3219))$$
> $$\text{Entropy}(S) = 0.25752 + 0.46438 = \mathbf{0.7219\text{ bit}}$$
> 
> Nilai $0.7219\text{ bit}$ mencerminkan simpul yang cukup homogen karena didominasi oleh kelas positif (80%), sehingga ketidakpastiannya lebih rendah daripada simpul seimbang ($1.0\text{ bit}$).

---

### Soal 6 (Hitungan: Information Gain Atribut Biner)
Sebuah simpul induk memiliki 16 sampel data dengan komposisi 8 kelas Positif dan 8 kelas Negatif ($\text{Entropy}(S) = 1.000\text{ bit}$). Dilakukan pengujian terhadap sebuah atribut biner $A$ yang membagi data menjadi dua cabang:
- Cabang $A = \text{True}$: memuat 10 sampel (8 Positif, 2 Negatif, dengan $\text{Entropy} = 0.722\text{ bit}$).
- Cabang $A = \text{False}$: memuat 6 sampel (0 Positif, 6 Negatif, dengan $\text{Entropy} = 0.000\text{ bit}$).
Hitunglah nilai Perolehan Informasi ($\text{Gain}(S, A)$) dari atribut $A$ tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** $\text{Gain}(S, A) = \mathbf{0.5488\text{ bit}} \approx 0.549\text{ bit}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Rumus Information Gain:
> $$\text{Gain}(S, A) = \text{Entropy}(S) - \left[ \frac{|S_{\text{True}}|}{|S|} \text{Entropy}(S_{\text{True}}) + \frac{|S_{\text{False}}|}{|S|} \text{Entropy}(S_{\text{False}}) \right]$$
> 
> Diketahui:
> - $|S| = 16$, $\text{Entropy}(S) = 1.000\text{ bit}$
> - $|S_{\text{True}}| = 10$, $\text{Entropy}(S_{\text{True}}) = 0.7219\text{ bit}$
> - $|S_{\text{False}}| = 6$, $\text{Entropy}(S_{\text{False}}) = 0.000\text{ bit}$
> 
> Hitung Entropi Ekspektasi (*Expected Entropy*):
> $$\text{Expected Entropy} = \left(\frac{10}{16} \times 0.7219\right) + \left(\frac{6}{16} \times 0.000\right)$$
> $$\text{Expected Entropy} = (0.625 \times 0.7219) + 0 = \mathbf{0.4512\text{ bit}}$$
> 
> Hitung Information Gain:
> $$\text{Gain}(S, A) = 1.0000 - 0.4512 = \mathbf{0.5488\text{ bit}}$$
> 
> **Analisis:** Atribut $A$ berhasil mereduksi ketidakpastian awal dari $1.0\text{ bit}$ menjadi rata-rata $0.4512\text{ bit}$, memberikan perolehan informasi sebesar $0.5488\text{ bit}$.

---

### Soal 7 (Hitungan & Tracing: Komparasi Dua Atribut Kandidat)
Dalam proses pembuatan pohon keputusan klasifikasi kredit perbankan, suatu simpul memuat 12 nasabah (6 Layak, 6 Tidak Layak $\implies \text{Entropy}(S) = 1.000\text{ bit}$). Terdapat dua calon atribut prediktor:
1. **Atribut $X$ (Status Pekerjaan: PNS vs Swasta):**
   - Cabang PNS: 6 nasabah (5 Layak, 1 Tidak Layak $\implies \text{Entropy} \approx 0.650\text{ bit}$).
   - Cabang Swasta: 6 nasabah (1 Layak, 5 Tidak Layak $\implies \text{Entropy} \approx 0.650\text{ bit}$).
2. **Atribut $Y$ (Kepemilikan Rumah: Punya vs Sewa):**
   - Cabang Punya: 8 nasabah (6 Layak, 2 Tidak Layak $\implies \text{Entropy} \approx 0.811\text{ bit}$).
   - Cabang Sewa: 4 nasabah (0 Layak, 4 Tidak Layak $\implies \text{Entropy} = 0.000\text{ bit}$).
Tentukan atribut mana yang memiliki Information Gain paling besar dan wajib dipilih oleh algoritma ID3!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:** Atribut $Y$ dipilih karena $\text{Gain}(S, Y) \approx \mathbf{0.459\text{ bit}}$, lebih tinggi daripada $\text{Gain}(S, X) = \mathbf{0.350\text{ bit}}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Kalkulasi untuk Atribut $X$:**
>    $$\text{Expected Entropy}(X) = \frac{6}{12}(0.650) + \frac{6}{12}(0.650) = 0.5(0.650) + 0.5(0.650) = 0.650\text{ bit}$$
>    $$\text{Gain}(S, X) = 1.000 - 0.650 = \mathbf{0.350\text{ bit}}$$
> 
> 2. **Kalkulasi untuk Atribut $Y$:**
>    $$\text{Expected Entropy}(Y) = \frac{8}{12}(0.811) + \frac{4}{12}(0.000) = \frac{2}{3}(0.811) + 0 = 0.6667 \times 0.811 \approx \mathbf{0.5407\text{ bit}}$$
>    $$\text{Gain}(S, Y) = 1.000 - 0.5407 = \mathbf{0.4593\text{ bit}}$$
> 
> **Kesimpulan:** Walaupun atribut $X$ membagi data secara simetris, atribut $Y$ menghasilkan satu partisi murni absolut (Sewa $\to$ 100% Tidak Layak) sehingga perolehan informasinya ($0.4593\text{ bit}$) lebih unggul daripada atribut $X$ ($0.350\text{ bit}$). ID3 secara otomatis memilih atribut $Y$.

---

### Soal 8 (Hitungan & Tracing: Ekstraksi Aturan Produksi dari Pohon)
Perhatikan pohon keputusan klasifikasi kelulusan beasiswa di bawah ini:
- Simpul Akar: `IPK` (Tinggi vs Rendah)
  - Cabang `IPK = Rendah` $\to$ Simpul Daun: `Ditolak`
  - Cabang `IPK = Tinggi` $\to$ Simpul Internal: `Prestasi` (Ada vs Tidak)
    - Cabang `Prestasi = Ada` $\to$ Simpul Daun: `Diterima`
    - Cabang `Prestasi = Tidak` $\to$ Simpul Internal: `Penghasilan_Ortu` (Rendah vs Tinggi)
      - Cabang `Rendah` $\to$ Simpul Daun: `Diterima`
      - Cabang `Tinggi` $\to$ Simpul Daun: `Ditolak`
Tuliskan seluruh aturan produksi IF-THEN yang menghasilkan keputusan `Diterima` beserta bentuk logika DNF-nya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** Terdapat 2 aturan yang menghasilkan keputusan `Diterima`.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Aturan 1 (Jalur IPK Tinggi $\to$ Prestasi Ada):**
>    $$\mathbf{R_1}: \mathbf{IF} \ (\text{IPK} = \text{Tinggi}) \land (\text{Prestasi} = \text{Ada}) \ \mathbf{THEN} \ \text{Beasiswa} = \text{Diterima}$$
> 2. **Aturan 2 (Jalur IPK Tinggi $\to$ Prestasi Tidak $\to$ Penghasilan Rendah):**
>    $$\mathbf{R_2}: \mathbf{IF} \ (\text{IPK} = \text{Tinggi}) \land (\text{Prestasi} = \text{Tidak}) \land (\text{Penghasilan\_Ortu} = \text{Rendah}) \ \mathbf{THEN} \ \text{Beasiswa} = \text{Diterima}$$
> 
> **Bentuk Normal Disjungtif (DNF) Formal:**
> Suatu pemohon beasiswa memperoleh status `Diterima` jika dan hanya jika:
> $$\text{Beasiswa} = \text{Diterima} \iff \Big[ (\text{IPK} = \text{Tinggi} \land \text{Prestasi} = \text{Ada}) \lor (\text{IPK} = \text{Tinggi} \land \text{Prestasi} = \text{Tidak} \land \text{Penghasilan\_Ortu} = \text{Rendah}) \Big]$$

---

### Soal 9 (Studi Kasus Desain: Penanganan Overfitting dan Noise Data Medis)
Sebuah rumah sakit melatih model pohon keputusan ID3 menggunakan ribuan rekam medis pasien untuk mendiagnosis penyakit langka. Model yang dihasilkan memiliki kedalaman 28 tingkat dengan akurasi 100% pada data latih (*training set*). Namun, saat diuji pada pasien baru di ruang gawat darurat (*test set*), akurasi model anjlok drastis menjadi hanya 61%.
1. Identifikasi secara ilmiah apa yang terjadi pada model tersebut!
2. Jelaskan dua mekanisme perbaikan arsitektural (*pruning*) yang dapat diterapkan untuk mengatasi kelemahan tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:**
> 1. Model mengalami **Overfitting Parah (Varians Sangat Tinggi)**.
> 2. Dua teknik perbaikan: **Pre-pruning (Early Stopping)** dan **Post-pruning (Reduced Error Pruning / Cost-Complexity Pruning)**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Fenomena:**
>    Pohon keputusan ID3 bersifat serakah dan terus membelah simpul hingga seluruh data latih murni. Akibatnya, pada kedalaman 28 tingkat, model tidak lagi mempelajari pola patologi klinis sejati, melainkan "menghafal" derau (*noise*), galat pencatatan laboratorium, atau keanehan acak yang hanya dimiliki oleh segelintir pasien tertentu. Model gagal melakukan generalisasi pada populasi umum.
> 2. **Dua Strategi Pemangkasan (Pruning):**
>    - **Pre-Pruning (Pencegahan Dini):** Menghentikan pembelahan simpul sebelum pohon menjadi sempurna. Kriteria penghentian meliputi: menetapkan batas kedalaman maksimum (*max depth*), menetapkan jumlah minimum sampel per simpul daun (*min samples leaf*), atau menghentikan partisi jika Information Gain yang dihasilkan berada di bawah ambang batas statistik ($\text{Gain} < \theta$ via uji $\chi^2$).
>    - **Post-Pruning (Pemangkasan Pasca-Tumbuh):** Membiarkan pohon tumbuh penuh 100%, lalu menelusuri simpul dari bawah ke atas (*bottom-up*). Subpohon dipotong dan digantikan menjadi simpul daun jika pemotongan tersebut tidak menurunkan performa akurasi pada himpunan data validasi terpisah (*validation set*).

---

### Soal 10 (Studi Kasus Desain: Dilema Data Inkonsisten pada Sistem Cerdas)
Dalam dataset tugas penentuan hipertensi (Slide 33), ditemukan dua pasien yakni Budiman dan Herman yang memiliki profil atribut yang identik 100% ($\text{Usia} = \text{tua}, \ \text{Berat} = \text{overweight}, \ \text{Kelamin} = \text{pria}$), namun Budiman dinyatakan tidak hipertensi sedangkan Herman dinyatakan hipertensi.
1. Mengapa algoritma ID3 standar gagal membentuk simpul daun murni pada kasus seperti ini?
2. Bagaimana arsitektur sistem cerdas harus dirancang untuk menyelesaikan konflik data empiris tersebut?

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:**
> 1. ID3 gagal karena seluruh atribut prediktor telah habis diuji namun entropi simpul tetap bernilai non-nol ($H > 0$), sehingga kondisi murni ($H = 0$) tidak dapat dicapai.
> 2. Solusi arsitektural: **Majority Voting / Resolusi Probabilistik** dan **Ekspansi Ruang Fitur (Feature Engineering)**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Akar Kegagalan Algoritma:**
>    Algoritma ID3 bekerja dengan asumsi bahwa data bersifat deterministik dan dapat dipisahkan secara sempurna oleh himpunan fitur yang ada (*noise-free and fully-observable*). Ketika dua instance memiliki vektor fitur $\mathbf{x}_{\text{Budiman}} = \mathbf{x}_{\text{Herman}}$ namun $y_{\text{Budiman}} \neq y_{\text{Herman}}$, tidak ada satu pun atribut pengujian yang mampu memisahkan keduanya. Jika seluruh atribut telah habis digunakan di sepanjang cabang, algoritma ID3 murni akan mengalami *deadlock* pembelahan tanpa pernah mencapai entropi 0.
> 2. **Solusi Desain Rekayasa AI Modern:**
>    - **Resolusi Daun Non-Deterministik (Probabilistic Leaf):** Hentikan pertumbuhan cabang saat atribut habis, dan tetapkan simpul tersebut sebagai daun probabilitas:
>      $$P(\text{Hipertensi} = \text{ya} \mid \text{tua, overweight, pria}) = \frac{1}{2} = 50\%$$
>      Jika keputusan biner mutlak diwajibkan, gunakan suara mayoritas (*majority voting*) dari seluruh sampel di simpul tersebut, atau tetapkan kelas mayoritas dari populasi global sebagai *tie-breaker*.
>    - **Ekspansi Representasi Fitur (*Feature Engineering*):** Keberadaan sampel inkonsisten membuktikan secara epistemologis bahwa representasi ruang fitur saat ini tidak memadai (*incomplete observation*). Tim pengembang AI harus mengumpulkan fitur-fitur pembeda baru yang memiliki relevansi kausal langsung, seperti riwayat tekanan darah sistolik/diastolik, konsumsi natrium harian, kadar hormon stres, atau faktor genetik.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: Bank Flashcard]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P12: Pembelajaran dari Observasi & Pohon Keputusan (Decision Tree)</b>"]

    Root --> B1["<b>1. Paradigma Machine Learning & Learning Agent</b>"]
    Root --> B2["<b>2. Pembelajaran Induktif & Ruang Hipotesis</b>"]
    Root --> B3["<b>3. Representasi Atribut & Decision Tree</b>"]
    Root --> B4["<b>4. Teori Informasi Shannon & Entropi</b>"]
    Root --> B5["<b>5. Algoritma ID3 & Information Gain</b>"]
    Root --> B6["<b>6. Rule Induction & Studi Kasus Tugas</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Hakikat Pembelajaran Mesin</b><br/>- Meningkatkan kompetensi/efisiensi lewat data & pengalaman<br/>- Mengatasi lingkungan dinamis & knowledge bottleneck manusia"]
    B1 --> B1_2["<b>Arsitektur Kanonikal Learning Agent</b><br/>- Critic: Evaluasi perilaku vs Performance Standard<br/>- Learning Element: Rumuskan perbaikan aturan (changes)<br/>- Performance Element: Eksekusi tindakan harian<br/>- Problem Generator: Picu eksplorasi eksperimental baru"]
    B1 --> B1_3["<b>Taksonomi Metode Belajar</b><br/>- Supervised: Pasangan input-target terarah (x, y)<br/>- Unsupervised: Deteksi klaster & pola tersembunyi (x)<br/>- Reinforcement: Maksimalkan reward kumulatif trial-and-error"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Landasan Formal Induksi</b><br/>- Aproksimasi fungsi tersembunyi f melalui hipotesis h<br/>- Pure Inductive Inference: Belajar tanpa prior knowledge<br/>- Tolok ukur utama: Generalisasi pada data baru (unseen data)"]
    B2 --> B2_2["<b>Doktrin Ockham's Razor</b><br/>- Pilih hipotesis konsisten yang paling sederhana<br/>- Curve-fitting: Underfitting (garis lurus) vs Overfitting (osilasi liar)<br/>- Menyeimbangkan kompromi konsistensi dan kesederhanaan"]
    B2 --> B2_3["<b>Induksi sebagai Penelusuran</b><br/>- Ruang terlalu kecil: Fungsi target tidak tercakup (unrealisable)<br/>- Ruang terlalu besar: Ledakan kombinatorial & spurious pattern"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Representasi Berbasis Atribut</b><br/>- Vektor fitur: Boolean, diskrit kategorikal, dan kontinu<br/>- Target kelas biner (positif/negatif) atau multikelas"]
    B3 --> B3_2["<b>Topologi Pohon Keputusan</b><br/>- Simpul Akar (Root): Atribut penguji awal populasi<br/>- Simpul Internal: Uji atribut partisi lokal<br/>- Daun Terminal: Keputusan kelas akhir"]
    B3 --> B3_3["<b>Ekivalensi Logika DNF</b><br/>- Setiap jalur akar-ke-daun membentuk konjungsi (AND)<br/>- Keseluruhan pohon adalah disjungsi (OR) antar-jalur positif"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Teori Informasi Claude Shannon</b><br/>- Informasi = reduksi derajat ketidakpastian<br/>- 1 bit = informasi jawaban biner seimbang (0.5, 0.5)"]
    B4 --> B4_2["<b>Formulasi Matematis Entropi</b><br/>- Entropy(t) = - Σ p(j|t) log2 p(j|t)<br/>- Minimum 0.0 bit: Homogen sempurna (murni)<br/>- Maksimum log2(c) bit: Seimbang merata (paling heterogen)"]
    B4 --> B4_3["<b>Karakteristik Kurva Biner</b><br/>- Simetris parabola terbalik terhadap p = 0.5<br/>- Konvensi batas: 0 log2 0 = 0"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Paradigma Heuristik ID3</b><br/>- Greedy top-down search tanpa backtracking<br/>- Hunt's method: Divide-and-conquer rekursif"]
    B5 --> B5_2["<b>Formula Information Gain</b><br/>- Gain(S, A) = Entropy(S) - Expected Entropy(A)<br/>- Pilih atribut dengan perolehan informasi maksimum"]
    B5 --> B5_3["<b>Studi Kasus Cuaca Play Tennis</b><br/>- Entropi awal = 0.940 bit, Gain tertinggi Outlook (0.247 bit)<br/>- Subpohon Sunny dipecah Humidity, Subpohon Rainy dipecah Windy<br/>- Menghasilkan pohon murni tanpa atribut redundan Temp"]

    %% Kartu Penjelas Subbab 6
    B6 --> B6_1["<b>Ekstraksi Aturan Produksi</b><br/>- Konversi jalur pohon menjadi aturan implikasi IF-THEN<br/>- Sifat aturan: Mutually exclusive & Exhaustive"]
    B6 --> B6_2["<b>Bias Induktif & Keterbatasan ID3</b><br/>- Preference bias: Suka pohon pendek & gain tinggi<br/>- Rentan bias multivalue (diperbaiki Gain Ratio C4.5)<br/>- Membutuhkan pruning untuk cegah overfitting"]
    B6 --> B6_3["<b>Studi Kasus Restoran & Hipertensi</b><br/>- Restoran: Patrons terpilih sebagai akar (Gain = 0.541 bit)<br/>- Hipertensi: Berat badan sebagai akar (Gain = 0.549 bit)<br/>- Menyingkap inkonsistensi data identik (Budiman vs Herman)"]
```

> [!navigasi] Navigasi Materi
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[AI|Halaman Utama Kecerdasan Buatan]]
