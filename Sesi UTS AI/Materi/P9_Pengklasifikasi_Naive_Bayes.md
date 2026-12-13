---
title: "Naïve Bayes Classifier: Teorema Bayes, Asumsi Independensi Kondisional, Laplace Smoothing, dan Klasifikasi Teks"
course: "Kecerdasan Buatan"
meeting: "P9"
tags:
  - course/kecerdasan-buatan
  - type/lecture-notes
  - semester-5
date_created: 2026-11-04
---

# P9: Pengklasifikasi Naïve Bayes (Naïve Bayes Classifier): Teorema Bayes, Independensi Kondisional, Laplace Smoothing, dan Klasifikasi Teks

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P8_Inference_Logika_Proposisi_dan_First_Order_Logic|P8: Inference (Logika Proposisi & FOL)]] | 🏠 **Index Matkul:** [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ **Selanjutnya:** [[P11_Jaringan_Bayesian|P11: Jaringan Bayesian]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 9 (P9) ini membahas paradigma **Pembelajaran Mesin Probabilistik (*Probabilistic Machine Learning*)** dengan fokus utama pada algoritma **Pengklasifikasi Naïve Bayes (*Naïve Bayes Classifier*)**, merujuk pada materi perkuliahan *Kuliah 09 – Naïve Bayes* oleh Dr. Yeni Herdiyeni (Departemen Ilmu Komputer FMIPA IPB University) serta buku teks standar *Stuart Russell & Peter Norvig (Artificial Intelligence: A Modern Approach, 4th Edition)*. Paradigma Bayes merepresentasikan pergeseran fundamental dari penalaran deterministik absolut (seperti logika proposisi dan FOL pada P8) menuju penalaran di bawah kondisi ketidakpastian (*reasoning under uncertainty*) melalui teori peluang.
> 
> Pembahasan dimulai dari dekonstruksi siklus pembelajaran mesin (*Learning vs. Inference*), spektrum kecerdasan buatan dari agen refleks hingga variabel probabilistik, serta perdebatan epistemologis antara aliran **Frequentist** ($P(\text{Data} \mid \text{Model})$) dan **Bayesian** ($P(\text{Model} \mid \text{Data})$). Modul kemudian menurunkan secara matematis **Teorema Bayes** dari aksioma probabilitas bersyarat (*conditional probability*), membedah anatomi empat komponen utamanya: **Prior**, **Likelihood**, **Evidence (Marginal Likelihood)**, dan **Posterior**. Inti algoritma terletak pada **Asumsi Naïf (*Naïve Conditional Independence Assumption*)**, yang mendalilkan bahwa seluruh fitur input saling bebas secara bersyarat jika kelas target diketahui, mereduksi kompleksitas komputasi eksponensial menjadi perkalian produk skalar yang sangat efisien.
> 
> Modul ini mengkaji secara komprehensif dua domain aplikasi utama: (1) **Data Tabular Kategorik** melalui studi kasus klasik penentuan aktivitas *Play Golf* (14 observasi, 4 fitur diskrit), membuktikan secara analitis aturan keputusan *Maximum A Posteriori* (MAP) serta independensi urutan variabel; dan (2) **Pemrosesan Bahasa Alami (*Natural Language Processing*)** untuk penyaringan email spam berbasis model *Bag-of-Words*. Modul menganalisis fenomena keruntuhan probabilitas **Zero-Frequency Problem** yang timbul saat terdapat fitur uji yang belum pernah muncul pada data latih, dan menyajikan solusi matematis koreksi **Laplace Smoothing (*Additive Smoothing* $\alpha$)**. Pembahasan diperluas dengan mitigasi masalah *arithmetic underflow* melalui transformasi ruang log-probabilitas (*Log-Likelihood*), perbandingan tipologi Gaussian, Multinomial, dan Bernoulli Naïve Bayes, hingga analisis kritis kompromi akurasi versus efisiensi komputasi pada sistem cerdas modern.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma Pembelajaran Mesin Probabilistik & Teorema Bayes|1. Paradigma Pembelajaran Mesin Probabilistik & Teorema Bayes]]
>   - [[#1.1 Tinjauan Siklus Model Pembelajaran Mesin: Tahap Learning vs Tahap Inference|1.1 Tinjauan Siklus Model Pembelajaran Mesin: Tahap Learning vs Tahap Inference]]
>   - [[#1.2 Spektrum Pendekatan Kecerdasan Buatan: Dari Reflex Hingga Variabel Probabilistik|1.2 Spektrum Pendekatan Kecerdasan Buatan: Dari Reflex Hingga Variabel Probabilistik]]
>   - [[#1.3 Dikotomi Epistemologis: Paradigma Frequentist vs Paradigma Bayesian|1.3 Dikotomi Epistemologis: Paradigma Frequentist vs Paradigma Bayesian]]
>   - [[#1.4 Frekuensi Relatif vs Probabilitas & Hukum Bilangan Besar (Law of Large Numbers)|1.4 Frekuensi Relatif vs Probabilitas & Hukum Bilangan Besar (Law of Large Numbers)]]
> - [[#2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes|2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes]]
>   - [[#2.1 Probabilitas Gabungan (Joint Probability) & Aturan Perkalian (Product Rule)|2.1 Probabilitas Gabungan (Joint Probability) & Aturan Perkalian (Product Rule)]]
>   - [[#2.2 Probabilitas Bersyarat (Conditional Probability) & Matriks Kontingensi|2.2 Probabilitas Bersyarat (Conditional Probability) & Matriks Kontingensi]]
>   - [[#2.3 Penurunan Matematis Teorema Bayes (Inversi Pengkondisian)|2.3 Penurunan Matematis Teorema Bayes (Inversi Pengkondisian)]]
>   - [[#2.4 Dekomposisi 4 Komponen Teorema Bayes: Prior, Likelihood, Evidence, Posterior|2.4 Dekomposisi 4 Komponen Teorema Bayes: Prior, Likelihood, Evidence, Posterior]]
> - [[#3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes|3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes]]
>   - [[#3.1 Asumsi Naïf: Independensi Kondisional Bersyarat (Conditional Independence)|3.1 Asumsi Naïf: Independensi Kondisional Bersyarat (Conditional Independence)]]
>   - [[#3.2 Penurunan Formula Multivariat Naïve Bayes|3.2 Penurunan Formula Multivariat Naïve Bayes]]
>   - [[#3.3 Aturan Keputusan Bayes: Maximum A Posteriori (MAP) & Eliminasi Normalizer|3.3 Aturan Keputusan Bayes: Maximum A Posteriori (MAP) & Eliminasi Normalizer]]
>   - [[#3.4 Sifat Komutatif Perkalian: Mengapa Urutan Variabel Tidak Mengubah Keputusan|3.4 Sifat Komutatif Perkalian: Mengapa Urutan Variabel Tidak Mengubah Keputusan]]
> - [[#4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf|4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf]]
>   - [[#4.1 Deskripsi Dataset Cuaca Play Golf (14 Observasi, 4 Fitur Diskrit)|4.1 Deskripsi Dataset Cuaca Play Golf (14 Observasi, 4 Fitur Diskrit)]]
>   - [[#4.2 Analisis Univariat: Tabel Frekuensi dan Likelihood Fitur Outlook|4.2 Analisis Univariat: Tabel Frekuensi dan Likelihood Fitur Outlook]]
>   - [[#4.3 Analisis Multivariat Lengkap: Prediksi Kueri Cuaca X = (Rainy, Cool, High, True)|4.3 Analisis Multivariat Lengkap: Prediksi Kueri Cuaca X = (Rainy, Cool, High, True)]]
>   - [[#4.4 Normalisasi Probabilitas Posterior dan Penentuan Kelas Keputusan Akhir|4.4 Normalisasi Probabilitas Posterior dan Penentuan Kelas Keputusan Akhir]]
> - [[#5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham|5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham]]
>   - [[#5.1 Representasi Dokumen Teks: Model Bag-of-Words (BoW) & Kosakata Vokabuler|5.1 Representasi Dokumen Teks: Model Bag-of-Words (BoW) & Kosakata Vokabuler]]
>   - [[#5.2 Arsitektur Pemfilter Spam Email Berbasis Naïve Bayes|5.2 Arsitektur Pemfilter Spam Email Berbasis Naïve Bayes]]
>   - [[#5.3 Kalkulasi Likelihood Token Kata pada Korpus Email Latih|5.3 Kalkulasi Likelihood Token Kata pada Korpus Email Latih]]
>   - [[#5.4 Evaluasi Klasifikasi Dokumen Baru: Kasus Email "Friend Rich Beach Money"|5.4 Evaluasi Klasifikasi Dokumen Baru: Kasus Email "Friend Rich Beach Money"]]
> - [[#6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing|6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing]]
>   - [[#6.1 Fenomena Zero-Frequency Problem: Bahaya Multiplikasi Nol pada Data Uji|6.1 Fenomena Zero-Frequency Problem: Bahaya Multiplikasi Nol pada Data Uji]]
>   - [[#6.2 Konsep Penghalusan Aditif (Additive / Laplace Smoothing)|6.2 Konsep Penghalusan Aditif (Additive / Laplace Smoothing)]]
>   - [[#6.3 Formulasi Matematis Laplace Smoothing untuk Probabilitas Bersyarat Teks|6.3 Formulasi Matematis Laplace Smoothing untuk Probabilitas Bersyarat Teks]]
>   - [[#6.4 Analisis Komparasi Kinerja Sebelum dan Sesudah Laplace Smoothing|6.4 Analisis Komparasi Kinerja Sebelum dan Sesudah Laplace Smoothing]]
> - [[#7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow|7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow]]
>   - [[#7.1 Masalah Arithmetic Underflow pada Fitur Berdimensi Tinggi|7.1 Masalah Arithmetic Underflow pada Fitur Berdimensi Tinggi]]
>   - [[#7.2 Solusi Transformasi Ruang Log-Probabilitas (Log-Likelihood)|7.2 Solusi Transformasi Ruang Log-Probabilitas (Log-Likelihood)]]
>   - [[#7.3 Tiga Tipologi Utama Naïve Bayes: Bernoulli, Multinomial, dan Gaussian|7.3 Tiga Tipologi Utama Naïve Bayes: Bernoulli, Multinomial, dan Gaussian]]
>   - [[#7.4 Penanganan Atribut Kontinu Menggunakan Distribusi Gaussian (Normal)|7.4 Penanganan Atribut Kontinu Menggunakan Distribusi Gaussian (Normal)]]
> - [[#8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis|8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis]]
>   - [[#8.1 Keunggulan Komputasional: Skalabilitas O(N · d) dan Kecepatan Inferensi|8.1 Keunggulan Komputasional: Skalabilitas O(N · d) dan Kecepatan Inferensi]]
>   - [[#8.2 Kelemahan Mendasar: Pelanggaran Asumsi dan Kalibrasi Probabilitas Buruk|8.2 Kelemahan Mendasar: Pelanggaran Asumsi dan Kalibrasi Probabilitas Buruk]]
>   - [[#8.3 Hubungan Naïve Bayes dengan Jaringan Bayesian (Bayesian Networks)|8.3 Hubungan Naïve Bayes dengan Jaringan Bayesian (Bayesian Networks)]]
>   - [[#8.4 Matriks Evaluasi Metrik Kinerja Klasifikasi (Confusion Matrix & ROC-AUC)|8.4 Matriks Evaluasi Metrik Kinerja Klasifikasi (Confusion Matrix & ROC-AUC)]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Paradigma Pembelajaran Mesin Probabilistik & Teorema Bayes

### 1.1 Tinjauan Siklus Model Pembelajaran Mesin: Tahap Learning vs Tahap Inference
Dalam paradigma komputasi kecerdasan buatan, model pembelajaran mesin (*machine learning*) beroperasi melalui dua siklus utama yang terpisah secara tegas: **Tahap Pembelajaran (*Learning / Training Phase*)** dan **Tahap Inferensi (*Inference / Prediction Phase*)**.

![[ai-p9-ml-model-inference-pipeline-01.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Alur Siklus Pembelajaran Mesin
> 1. **Dekomposisi Komponen Blok:**
>    - **Data Masukan (*Data*):** Kumpulan data latih historis (*historical training dataset*) $\mathcal{D} = \{(x^{(1)}, y^{(1)}), (x^{(2)}, y^{(2)}), \dots, (x^{(N)}, y^{(N)})\}$ yang memuat pasangan fitur masukan dan label kelas target.
>    - **Proses Pembelajaran (*Learning*):** Algoritma induksi statistik yang memproses data latih untuk mengekstraksi pola keteraturan matematis.
>    - **Model Terlatih (*Model*):** Struktur representasi matematis beserta himpunan parameter terkalibrasi $\theta$ (pada Naïve Bayes, parameter berupa tabel probabilitas prior $P(Y)$ dan likelihood bersyarat $P(X_i \mid Y)$).
>    - **Kueri Masukan (*Query*):** Vektor instans baru $X_{\text{new}} = (x_1, x_2, \dots, x_d)$ yang belum pernah dilihat sebelumnya dan belum memiliki label kelas.
>    - **Mesin Inferensi (*Inference*):** Subsistem evaluasi deduktif probabilistik yang menerapkan aturan keputusan matematis terhadap model terlatih.
>    - **Prediksi Luaran (*Prediction*):** Label kelas keluaran $\hat{y} \in \mathcal{Y}$ yang memiliki tingkat keyakinan atau probabilitas tertinggi.
> 2. **Mekanisme Transmisi Informasi:**
>    - Informasi mengalir satu arah dari data latih menuju pembentukan model selama fase *offline training*.
>    - Pada saat *runtime*, kueri eksternal diinjeksi ke dalam blok inferensi, berinteraksi dengan parameter model yang statis untuk menghasilkan estimasi kelas secara instan dalam kompleksitas waktu $O(d)$.
> 3. **Implikasi Rekayasa Perangkat Lunak:**
>    - Pemisahan yang ketat antara fase *Learning* dan *Inference* memungkinkan model Naïve Bayes dilatih sekali saja pada server berspesifikasi tinggi, lalu di-deploy ke sistem produksi berdaya rendah (seperti mikrokontroler atau perangkat *mobile*) karena fase inferensinya hanya melibatkan operasi perkalian aritmatika dasar.

### 1.2 Spektrum Pendekatan Kecerdasan Buatan: Dari Reflex Hingga Variabel Probabilistik
Kecerdasan buatan bukanlah disiplin monolitik tunggal, melainkan spektrum metodologis berjenjang dari tingkat kecerdasan rendah (*low-level intelligence*) hingga tingkat kecerdasan tinggi (*high-level intelligence*).

![[ai-p9-ai-intelligence-spectrum-02.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Spektrum Metodologis Kecerdasan Buatan
> 1. **Sumbu Spektrum Kemampuan Kognitif:**
>    - Sumbu membentang horizontal dari ujung kiri **"Low-level intelligence"** menuju ujung kanan **"High-level intelligence"**.
>    - Payung **Machine Learning** memayungi transisi antara pemodelan keadaan (*states*) hingga pemodelan variabel probabilistik.
> 2. **Dekomposisi Empat Tingkatan Paradigma:**
>    - **Reflex Agents:** Agen berbasis reaksi langsung tanpa memori internal. Menghubungkan persepsi sensor ke aktuator via aturan kondisi-aksi (*condition-action rules*) sederhana.
>    - **States-Based Models:** Agen yang memelihara representasi ruang keadaan (*state space*). Mencakup algoritma pencarian graf (*Search problems: BFS, DFS, A\**), proses keputusan sekuensial (*Markov Decision Processes* / MDP), dan teori permainan kompetitif (*Adversarial games: Minimax, Alpha-Beta Pruning*).
>    - **Variables-Based Models:** Agen yang memodelkan dunia bukan sebagai blok keadaan hitam (*black box states*), melainkan sebagai kumpulan variabel acak yang saling berinteraksi. Mencakup permasalahan kepuasan konstrain (*Constraint Satisfaction Problems* / CSP) dan pemodelan ketidakpastian melalui **Jaringan Bayesian (*Bayesian Networks*)** dan **Naïve Bayes**.
>    - **Logic-Based Models:** Tingkat kecerdasan deklaratif tertinggi yang menerapkan penalaran formal tanpa ambiguitas (*Propositional Logic* dan *First-Order Logic* via resolusi dan chaining).
> 3. **Posisi Strategis Naïve Bayes:**
>    - Naïve Bayes menempati zona transisi kritis pada domain **Variables**: ia menggabungkan kepraktisan induksi statistik Machine Learning dengan struktur representasi variabel terarah, menyediakan jembatan formal antara data mentah empiris dengan penalaran probabilistik rasional.

### 1.3 Dikotomi Epistemologis: Paradigma Frequentist vs Paradigma Bayesian
Dalam filsafat matematika statistika, terdapat dua mazhab pemikiran fundamental yang saling bertolak belakang dalam memaknai konsep probabilitas:

![[ai-p9-frequentist-vs-bayesian-11.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Karikatur Perdebatan Frequentist vs Bayesian
> 1. **Tokoh Kiri (Mazhab Frequentist):**
>    - Menyatakan: *"The aim is to find $P(\text{data} \mid \text{model})$"*.
>    - **Landasan Filosofis:** Probabilitas dimaknai semata-mata sebagai **frekuensi relatif kemunculan peristiwa dalam jangka panjang** dari eksperimen acak yang dapat diulang tanpa batas (*infinite repeatable trials*).
>    - **Status Parameter:** Parameter model ($\theta$) dipandang sebagai **konstanta tunggal yang tetap (*fixed, unknown true value*)**. Data yang diobservasi adalah variabel acak.
>    - **Metodologi Estimasi:** *Maximum Likelihood Estimation* (MLE). Tidak menerima keberadaan keyakinan awal (*prior*) yang dianggap subjektif.
> 2. **Tokoh Kanan (Mazhab Bayesian - Reverend Thomas Bayes):**
>    - Menyatakan: *"No, no! We are better off with $P(\text{model} \mid \text{data})$"*.
>    - **Landasan Filosofis:** Probabilitas dimaknai sebagai **derajat keyakinan rasional (*degree of rational belief*)** atau ukuran kepastian subjektif terhadap suatu hipotesis berdasarkan bukti empiris yang tersedia saat ini.
>    - **Status Parameter:** Parameter model ($\theta$) dipandang sebagai **variabel acak (*random variable*)** yang memiliki distribusi probabilitas. Data yang diobservasi adalah fakta konkret yang tetap.
>    - **Metodologi Estimasi:** *Maximum A Posteriori* (MAP) dan *Bayesian Inference*. Keyakinan awal (*Prior*) diperbarui (*updated*) secara berkelanjutan seiring masuknya bukti (*Evidence*) baru menjadi keyakinan akhir (*Posterior*).
> 3. **Implikasi Rekayasa pada AI:**
>    - Pendekatan Bayesian sangat unggul dalam skenario dunia nyata di mana data latih berjumlah terbatas, karena *prior* dapat menginjeksi pengetahuan domain (*expert knowledge*) untuk mencegah model mengalami *overfitting* atau terdistorsi oleh fluktuasi acak data kecil.

### 1.4 Frekuensi Relatif vs Probabilitas & Hukum Bilangan Besar (Law of Large Numbers)
Bagaimana frekuensi mentah pada data empiris bertransisi menjadi probabilitas teoritis?
- Didefinisikan sebuah eksperimen acak dengan ruang sampel $\mathcal{S}$. Jika suatu kejadian $A$ muncul sebanyak $n_A$ kali dalam total $N$ percobaan independen, maka **Frekuensi Relatif (*Relative Frequency*)** dari kejadian $A$ dirumuskan sebagai:

$$f_{\text{rel}}(A) = \frac{n_A}{N}$$

*Keterangan Variabel:*
- $f_{\text{rel}}(A)$ : Frekuensi relatif kejadian $A$ dalam sampel.
- $n_A$ : Cacah kemunculan kejadian $A$.
- $N$ : Total jumlah observasi atau ukuran sampel keseluruhan.

Berdasarkan **Hukum Bilangan Besar (*Law of Large Numbers* / LLN)**, ketika jumlah percobaan $N$ mendekati tak terhingga ($N \to \infty$), frekuensi relatif empiris konvergen secara stokastik menuju probabilitas teoritis sejati $P(A)$:

$$\lim_{N \to \infty} P\left(\left| \frac{n_A}{N} - P(A) \right| < \epsilon\right) = 1 \quad \forall \epsilon > 0$$

Pada data berukuran terbatas, frekuensi relatif bertindak sebagai estimator tak-bias (*unbiased point estimator*) bagi probabilitas peristiwa diskrit.

> [!navigasi] Navigasi Subbab
> ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes|Selanjutnya: 2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes]]

---

## 2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes

### 2.1 Probabilitas Gabungan (Joint Probability) & Aturan Perkalian (Product Rule)
Dalam analisis probabilistik multivariat, relasi antara dua variabel acak $X$ dan $Y$ didefinisikan melalui **Probabilitas Gabungan (*Joint Probability*)**, dituliskan sebagai $P(X \cap Y)$ atau $P(X, Y)$, yang merepresentasikan peluang terjadinya peristiwa $X$ dan peristiwa $Y$ secara simultan.

Berdasarkan **Aturan Perkalian (*Product Rule / Multiplication Rule*)**:
1. **Peristiwa Saling Bebas (*Independent Events*):**
   Terjadi jika kemunculan peristiwa $Y$ sama sekali tidak memberikan informasi tambahan mengenai peluang terjadinya $X$.
   $$P(X \cap Y) = P(X) \cdot P(Y)$$
2. **Peristiwa Dependen / Bergantung (*Dependent Events*):**
   Terjadi jika peluang peristiwa $X$ dipengaruhi oleh apakah peristiwa $Y$ telah terjadi atau belum.
   $$P(X \cap Y) = P(Y) \cdot P(X \mid Y) = P(X) \cdot P(Y \mid X)$$

### 2.2 Probabilitas Bersyarat (Conditional Probability) & Matriks Kontingensi
**Probabilitas Bersyarat (*Conditional Probability*)** $P(A \mid B)$ mengukur peluang terjadinya kejadian $A$ dengan syarat pasti (*given*) bahwa kejadian $B$ telah terbukti terjadi.

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \quad \text{dengan syarat } P(B) > 0$$

![[ai-p9-conditional-probability-matrix-03.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Matriks Kontingensi Probabilitas Bersyarat
> 1. **Dekomposisi Struktur Tabel 2x2 (Populasi Akademik):**
>    - **Baris (Profesi):** Guru (*Teacher*, total = 20) dan Siswa (*Student*, total = 80).
>    - **Kolom (Gender):** Perempuan (*Female*, total = 40) dan Laki-Laki (*Male*, total = 60).
>    - **Ukuran Populasi Keseluruhan ($N$):** Tepat 100 individu.
> 2. **Kalkulasi Matematis Bersyarat Berdasarkan Data:**
>    - Peluang gabungan Guru dan Laki-Laki: $P(\text{Teacher} \cap \text{Male}) = \frac{12}{100} = 0{,}12$.
>    - Peluang marginal Laki-Laki: $P(\text{Male}) = \frac{60}{100} = 0{,}60$.
>    - Peluang bersyarat seseorang adalah Guru jika diketahui berjenis kelamin Laki-Laki:
>      $$P(\text{Teacher} \mid \text{Male}) = \frac{P(\text{Teacher} \cap \text{Male})}{P(\text{Male})} = \frac{12/100}{60/100} = \frac{12}{60} = 0{,}20 \quad (20\%)$$
> 3. **Pembedaan Arah Kondisional:**
>    - Nilai di atas sangat berbeda dengan peluang seseorang berjenis kelamin Laki-Laki jika diketahui ia adalah Guru:
>      $$P(\text{Male} \mid \text{Teacher}) = \frac{P(\text{Teacher} \cap \text{Male})}{P(\text{Teacher})} = \frac{12/100}{20/100} = \frac{12}{20} = 0{,}60 \quad (60\%)$$
>    - Fakta bahwa $P(A \mid B) \neq P(B \mid A)$ mendasari kebutuhan mutlak akan suatu aturan pembalik probabilitas kondisional.

### 2.3 Penurunan Matematis Teorema Bayes (Inversi Pengkondisian)
Teorema Bayes adalah hukum aljabar probabilitas formal yang menjembatani hubungan antara probabilitas kondisional $P(X \mid Y)$ dengan kebalikannya $P(Y \mid X)$.

![[ai-p9-bayes-rule-inversion-04.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Mekanisme Inversi Aturan Bayes
> 1. **Dilema Klasik Inferensi (Kotak 1 vs Kotak 2):**
>    - Kotak 1 memuat probabilitas yang **diketahui (*Known*)** dari data latih: $P(\text{Evidence} \mid \text{Outcome})$ atau $P(X \mid Y)$. Misalnya, seorang dokter mudah mengetahui probabilitas pasien batuk jika terkena tuberkulosis.
>    - Kotak 2 memuat probabilitas yang **tidak diketahui (*Unknown*)** namun menjadi target prediksi sistem cerdas pada data uji: $P(\text{Outcome} \mid \text{Evidence})$ atau $P(Y \mid X)$. Dokter ingin mengetahui probabilitas pasien mengidap tuberkulosis jika ia datang dengan gejala batuk.
> 2. **Alur Transformasi Panah Putih:**
>    - Aturan Bayes menyediakan formula analitis untuk membalik arah kondisional dari fakta observasi masa lalu (*training likelihood*) menjadi prediksi diagnostik masa depan (*testing posterior*).

#### Penurunan Matematis Formal Teorema Bayes:
Dari definisi dasar probabilitas bersyarat pada persamaan (1) dan (2):
1. Ekspresikan probabilitas gabungan dari sudut pandang $Y \mid X$:
   $$P(X \cap Y) = P(Y \mid X) \cdot P(X)$$
2. Ekspresikan probabilitas gabungan dari sudut pandang $X \mid Y$:
   $$P(X \cap Y) = P(X \mid Y) \cdot P(Y)$$
3. Karena irisan himpunan bersifat komutatif ($X \cap Y = Y \cap X$), maka kedua ruas kanan harus bernilai identik:
   $$P(Y \mid X) \cdot P(X) = P(X \mid Y) \cdot P(Y)$$
4. Bagi kedua ruas dengan $P(X)$ (dengan asumsi $P(X) > 0$), menghasilkan bentuk kanonikal **Teorema Bayes**:

$$P(Y \mid X) = \frac{P(X \mid Y) \cdot P(Y)}{P(X)}$$

### 2.4 Dekomposisi 4 Komponen Teorema Bayes: Prior, Likelihood, Evidence, Posterior
Untuk mengaplikasikan Teorema Bayes dalam kecerdasan buatan, formula di atas didekomposisi ke dalam 4 entitas fisis yang terdefinisi dengan sangat presisi:

$$\text{Posterior} = \frac{\text{Likelihood} \times \text{Prior}}{\text{Evidence}}$$

$$\underbrace{P(Y \mid X)}_{\text{Posterior}} = \frac{\overbrace{P(X \mid Y)}^{\text{Likelihood}} \cdot \overbrace{P(Y)}^{\text{Prior}}}{\underbrace{P(X)}_{\text{Evidence / Marginal Likelihood}}}$$

*Rincian Definisi dan Interpretasi Semantik:*
1. **Peluang Awal (*Prior Probability* / $P(Y)$):**
   - Derajat keyakinan terhadap hipotesis atau kelas $Y$ **sebelum** adanya bukti atau observasi fitur $X$.
   - Diestimasi secara langsung dari frekuensi marginal kelas target pada data latih:
     $$P(Y=k) = \frac{\text{Jumlah sampel kelas } k}{\text{Total seluruh sampel}}$$
2. **Fungsi Kemungkinan (*Likelihood* / $P(X \mid Y)$):**
   - Probabilitas bahwa fitur atau bukti $X$ akan teramati jika sistem diasumsikan berada pada kelas target $Y$.
   - Mengukur seberapa cocok (*plausible*) data observasi $X$ terhadap hipotesis kelas $Y$.
3. **Peluang Bukti Marginal (*Evidence / Marginal Likelihood* / $P(X)$):**
   - Probabilitas total teramatinya bukti $X$ di seluruh kemungkinan kelas yang ada di alam semesta hipotesis $\mathcal{Y}$.
   - Dihitung menggunakan **Hukum Probabilitas Total (*Law of Total Probability*)**:
     $$P(X) = \sum_{k \in \mathcal{Y}} P(X \mid Y=k) \cdot P(Y=k)$$
   - Berfungsi murni sebagai **konstanta penormal (*normalizing constant*)** agar total akumulasi seluruh nilai posterior kelas berjumlah tepat $1$ ($\sum_k P(Y=k \mid X) = 1$).
4. **Peluang Akhir (*Posterior Probability* / $P(Y \mid X)$):**
   - Derajat keyakinan yang diperbarui terhadap kelas $Y$ **setelah** bukti fitur $X$ diobservasi secara konkret.
   - Merupakan besaran output yang dijadikan dasar penetapan keputusan pada sistem cerdas.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Paradigma Pembelajaran Mesin Probabilistik & Teorema Bayes|Sebelumnya: 1. Paradigma Pembelajaran Mesin Probabilistik & Teorema Bayes]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes|Selanjutnya: 3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes]]

---

## 3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes

### 3.1 Asumsi Naïf: Independensi Kondisional Bersyarat (Conditional Independence)
Dalam persoalan klasifikasi dunia nyata, masukan tidak pernah terdiri dari satu variabel tunggal $X$, melainkan direpresentasikan sebagai vektor fitur berdimensi $d$:
$$\mathbf{X} = (X_1, X_2, \dots, X_d)$$

Jika kita menerapkan Teorema Bayes standar secara murni tanpa simplifikasi:
$$P(Y=k \mid X_1, X_2, \dots, X_d) = \frac{P(X_1, X_2, \dots, X_d \mid Y=k) \cdot P(Y=k)}{P(X_1, X_2, \dots, X_d)}$$

Timbul kendala komputasi yang fatal: istilah likelihood gabungan $P(X_1, X_2, \dots, X_d \mid Y=k)$ menuntut estimasi tabel kontingensi raksasa. Jika terdapat $d$ fitur biner, kita harus mengestimasi $2^d - 1$ parameter probabilitas untuk setiap kelas! Untuk $d = 30$, sistem harus memperkirakan lebih dari $10^9$ parameter probabilitas, yang menuntut volume data latih astronomis dan memicu **Kutukan Dimensi (*Curse of Dimensionality*)**.

Untuk menembus kebuntuan ini, pengklasifikasi Naïve Bayes memperkenalkan satu asumsi penyederhanaan yang sangat berani (sehingga dijuluki *"Naïve"* / naif):

> **Asumsi Independensi Kondisional Naïve Bayes (*Conditional Independence Assumption*):**  
> Diberikan kelas target $Y$, setiap fitur masukan $X_i$ diasumsikan saling bebas (*mutually independent*) secara bersyarat terhadap sembarang fitur lainnya $X_j$ (untuk seluruh $i \neq j$).
> 
> $$P(X_1, X_2, \dots, X_d \mid Y=k) = \prod_{i=1}^d P(X_i \mid Y=k)$$

### 3.2 Penurunan Formula Multivariat Naïve Bayes
Berdasarkan asumsi independensi kondisional di atas, istilah probabilitas gabungan pada pembilang dapat diuraikan secara analitis:

![[ai-p9-naive-bayes-architecture-05.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Arsitektur Formula Multivariat Naïve Bayes
> 1. **Dekomposisi Persamaan Utama:**
>    $$P(Y=k \mid X_1 \dots X_n) = \frac{P(X_1 \mid Y=k) \cdot P(X_2 \mid Y=k) \dots P(X_n \mid Y=k) \cdot P(Y=k)}{P(X_1) \cdot P(X_2) \dots P(X_n)}$$
> 2. **Struktur Pembilang (*Numerator*):**
>    - Terdiri dari perkalian rantai probabilitas bersyarat univariat individu $P(X_i \mid Y=k)$ dikalikan dengan prior kelas $P(Y=k)$.
>    - Mengubah kompleksitas estimasi parameter dari eksponensial $O(2^d)$ menjadi linier $O(d \cdot |\mathcal{Y}|)$.
> 3. **Struktur Penyebut (*Denominator*):**
>    - Merupakan probabilitas marginal bukti gabungan $P(\mathbf{X})$.
>    - Bernilai identik (*invariance*) untuk seluruh kandidat kelas $Y=k$, sehingga berfungsi murni sebagai faktor skala pembanding.

### 3.3 Aturan Keputusan Bayes: Maximum A Posteriori (MAP) & Eliminasi Normalizer
Tujuan utama dari pengklasifikasi adalah menentukan label kelas $\hat{y}$ yang paling optimal bagi suatu vektor uji $\mathbf{X}$. Kriteria keputusan rasional yang meminimalkan risiko kesalahan klasifikasi (*Bayes Risk*) adalah memilih kelas yang memaksimalkan probabilitas posterior, yang dikenal sebagai aturan **Maximum A Posteriori (MAP)**:

$$\hat{y} = \arg\max_{k \in \mathcal{Y}} P(Y=k \mid X_1, X_2, \dots, X_d)$$

Substitusikan formula Naïve Bayes ke dalam kriteria MAP:
$$\hat{y} = \arg\max_{k \in \mathcal{Y}} \frac{P(Y=k) \prod_{i=1}^d P(X_i \mid Y=k)}{P(X_1, X_2, \dots, X_d)}$$

**Eliminasi Penyebut Normalisasi ($P(\mathbf{X})$):**
Perhatikan bahwa penyebut $P(X_1, \dots, X_d)$ **sama sekali tidak bergantung pada variabel kelas $k$**. Penyebut tersebut bernilai konstan yang identik untuk seluruh kelas yang sedang dikomparasi. Oleh karena itu, dalam operasi pencarian argumen maksimum ($\arg\max$), penyebut dapat dieliminasi secara menyeluruh:

$$\hat{y} = \arg\max_{k \in \mathcal{Y}} \left[ P(Y=k) \prod_{i=1}^d P(X_i \mid Y=k) \right]$$

*Keterangan Variabel:*
- $\hat{y}$ : Label kelas hasil prediksi akhir.
- $\mathcal{Y}$ : Ruang himpunan seluruh kelas target yang mungkin ($\mathcal{Y} = \{c_1, c_2, \dots, c_m\}$).
- $P(Y=k)$ : Probabilitas prior dari kelas ke-$k$.
- $P(X_i \mid Y=k)$ : Likelihood bersyarat univariat dari fitur ke-$i$ pada kelas ke-$k$.
- $d$ : Jumlah total dimensi fitur masukan.

### 3.4 Sifat Komutatif Perkalian: Mengapa Urutan Variabel Tidak Mengubah Keputusan
Pada slide perkuliahan halaman 13, diajukan pertanyaan konseptual mendasar:  
*"Apakah urutan dari variabel berpengaruh terhadap hasil klasifikasi Naïve Bayes?"*

**Jawaban Formal:**  
**TIDAK.** Urutan penempatan atau evaluasi variabel fitur masukan sama sekali **tidak memiliki pengaruh apapun** terhadap nilai akhir probabilitas posterior maupun keputusan kelas yang dihasilkan.

**Pembuktian Matematis:**
Fungsi skor keputusan Naïve Bayes untuk kelas $k$ bertumpu pada perkalian skalar berantai:
$$\text{Skor}(k) = P(Y=k) \cdot P(X_1 \mid Y=k) \cdot P(X_2 \mid Y=k) \dots P(X_d \mid Y=k)$$
Karena operasi perkalian bilangan riil pada bidang aljabar memenuhi **Aksioma Komutatif** ($a \cdot b = b \cdot a$) dan **Aksioma Asosiatif** ($(a \cdot b) \cdot c = a \cdot (b \cdot c)$), maka untuk sembarang permutasi indeks urutan fitur $\pi = (\pi_1, \pi_2, \dots, \pi_d)$:

$$\prod_{i=1}^d P(X_i \mid Y=k) = \prod_{i=1}^d P(X_{\pi_i} \mid Y=k)$$

*Konsekuensi Rekayasa:* Pengembang perangkat lunak bebas menyusun urutan kolom atribut dalam tabel basis data tanpa khawatir mengubah stabilitas atau konsistensi prediksi model Naïve Bayes.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes|Sebelumnya: 2. Fondasi Teori Probabilitas & Penurunan Teorema Bayes]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf|Selanjutnya: 4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf]]

---

## 4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf

### 4.1 Deskripsi Dataset Cuaca Play Golf (14 Observasi, 4 Fitur Diskrit)
Untuk mengilustrasikan mekanisme kerja Naïve Bayes secara numerik konkret, digunakan dataset kanonikal cuaca **Play Golf** yang terdiri atas $N = 14$ baris data observasi historis dengan 4 variabel prediktor kategorik dan 1 variabel target biner:

| ID | Cuaca (*Outlook*) | Suhu (*Temp*) | Kelembapan (*Humidity*) | Berangin (*Windy*) | Main Golf (*Play Golf*) |
| :-: | :--- | :--- | :--- | :--- | :-: |
| **D1** | Rainy | Hot | High | False | **No** |
| **D2** | Rainy | Hot | High | True | **No** |
| **D3** | Overcast | Hot | High | False | **Yes** |
| **D4** | Sunny | Mild | High | False | **Yes** |
| **D5** | Sunny | Cool | Normal | False | **Yes** |
| **D6** | Sunny | Cool | Normal | True | **No** |
| **D7** | Overcast | Cool | Normal | True | **Yes** |
| **D8** | Rainy | Mild | High | False | **No** |
| **D9** | Rainy | Cool | Normal | False | **Yes** |
| **D10** | Sunny | Mild | Normal | False | **Yes** |
| **D11** | Rainy | Mild | Normal | True | **Yes** |
| **D12** | Overcast | Mild | High | True | **Yes** |
| **D13** | Overcast | Hot | Normal | False | **Yes** |
| **D14** | Sunny | Mild | High | True | **No** |

#### Distribusi Prior Variabel Target ($Play Golf$):
Dari total $N = 14$ sampel:
- Kelas **Yes**: muncul 9 kali $\implies P(\text{Play}=\text{Yes}) = \frac{9}{14} \approx 0{,}6429$
- Kelas **No**: muncul 5 kali $\implies P(\text{Play}=\text{No}) = \frac{5}{14} \approx 0{,}3571$

### 4.2 Analisis Univariat: Tabel Frekuensi dan Likelihood Fitur Outlook
Sebagai langkah awal pembelajaran (*Learning Phase*), algoritma menyusun tabel frekuensi kemunculan nilai fitur terhadap masing-masing kelas target, lalu mengonversinya menjadi **Tabel Kemungkinan (*Likelihood Table*)**.

![[ai-p9-golf-dataset-frequency-likelihood-06.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Transformasi Tabel Frekuensi ke Likelihood
> 1. **Tabel Frekuensi Atribut Outlook:**
>    - Sunny: Yes = 3, No = 2 (Total = 5)
>    - Overcast: Yes = 4, No = 0 (Total = 4)
>    - Rainy: Yes = 2, No = 3 (Total = 5)
>    - Akumulasi Kolom: Total Yes = 9, Total No = 5.
> 2. **Tabel Likelihood Bersyarat:**
>    - Setiap sel frekuensi dibagi dengan total kemunculan kelas yang bersangkutan:
>      - $P(\text{Sunny} \mid \text{Yes}) = \frac{3}{9} \approx 0{,}3333$
>      - $P(\text{Overcast} \mid \text{Yes}) = \frac{4}{9} \approx 0{,}4444$
>      - $P(\text{Rainy} \mid \text{Yes}) = \frac{2}{9} \approx 0{,}2222$
>      - $P(\text{Sunny} \mid \text{No}) = \frac{2}{5} = 0{,}4000$
>      - $P(\text{Overcast} \mid \text{No}) = \frac{0}{5} = 0{,}0000$
>      - $P(\text{Rainy} \mid \text{No}) = \frac{3}{5} = 0{,}6000$
> 3. **Kasus Prediksi Univariat ($X = \text{Sunny}$):**
>    - Peluang marginal bukti: $P(\text{Sunny}) = \frac{5}{14} \approx 0{,}3571$.
>    - Posterior Kelas Yes:
>      $$P(\text{Yes} \mid \text{Sunny}) = \frac{P(\text{Sunny} \mid \text{Yes}) \cdot P(\text{Yes})}{P(\text{Sunny})} = \frac{(3/9) \times (9/14)}{5/14} = \frac{3/14}{5/14} = \frac{3}{5} = \mathbf{0{,}60} \quad (60\%)$$
>    - Posterior Kelas No:
>      $$P(\text{No} \mid \text{Sunny}) = \frac{P(\text{Sunny} \mid \text{No}) \cdot P(\text{No})}{P(\text{Sunny})} = \frac{(2/5) \times (5/14)}{5/14} = \frac{2/14}{5/14} = \frac{2}{5} = \mathbf{0{,}40} \quad (40\%)$$
>    - Karena $P(\text{Yes} \mid \text{Sunny}) > P(\text{No} \mid \text{Sunny})$, model memprediksi **Yes** jika hanya fitur Outlook = Sunny yang diobservasi.

### 4.3 Analisis Multivariat Lengkap: Prediksi Kueri Cuaca X = (Rainy, Cool, High, True)
Sekarang tinjau skenario inferensi multivariat riil pada slide 13, di mana sistem menerima kueri cuaca baru:
$$\mathbf{X} = (\text{Outlook}=\text{Rainy}, \text{Temp}=\text{Cool}, \text{Humidity}=\text{High}, \text{Windy}=\text{True})$$

![[ai-p9-multivariate-golf-classification-07.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Perhitungan Multivariat 4 Fitur
> 1. **Matriks Likelihood Lengkap 4 Fitur:**
>    - **Outlook:** $P(\text{Rainy} \mid \text{Yes}) = \frac{2}{9}$, $P(\text{Rainy} \mid \text{No}) = \frac{3}{5}$
>    - **Temp:** $P(\text{Cool} \mid \text{Yes}) = \frac{3}{9}$, $P(\text{Cool} \mid \text{No}) = \frac{1}{5}$
>    - **Humidity:** $P(\text{High} \mid \text{Yes}) = \frac{3}{9}$, $P(\text{High} \mid \text{No}) = \frac{4}{5}$
>    - **Windy:** $P(\text{True} \mid \text{Yes}) = \frac{3}{9}$, $P(\text{True} \mid \text{No}) = \frac{3}{5}$
> 2. **Perhitungan Skor Posterior Tidak Ternormalisasi ($\mathcal{L}$):**
>    - **Untuk Kelas Yes:**
>      $$\mathcal{L}(\text{Yes}) = P(\text{Rainy} \mid \text{Yes}) \times P(\text{Cool} \mid \text{Yes}) \times P(\text{High} \mid \text{Yes}) \times P(\text{True} \mid \text{Yes}) \times P(\text{Yes})$$
>      $$\mathcal{L}(\text{Yes}) = \frac{2}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{9}{14} = \frac{2}{9} \times \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} \times \frac{9}{14} = \frac{18}{3402} = \frac{1}{189} \approx \mathbf{0{,}005291}$$
>    - **Untuk Kelas No:**
>      $$\mathcal{L}(\text{No}) = P(\text{Rainy} \mid \text{No}) \times P(\text{Cool} \mid \text{No}) \times P(\text{High} \mid \text{No}) \times P(\text{True} \mid \text{No}) \times P(\text{No})$$
>      $$\mathcal{L}(\text{No}) = \frac{3}{5} \times \frac{1}{5} \times \frac{4}{5} \times \frac{3}{5} \times \frac{5}{14} = \frac{180}{8750} = \frac{18}{875} \approx \mathbf{0{,}020571}$$

### 4.4 Normalisasi Probabilitas Posterior dan Penentuan Kelas Keputusan Akhir
Untuk mentransformasikan skor $\mathcal{L}$ menjadi probabilitas sejati yang bernilai dalam rentang $[0, 1]$ dan berjumlah total $1$, dihitung faktor normalisasi evidence:

$$P(\mathbf{X}) = \mathcal{L}(\text{Yes}) + \mathcal{L}(\text{No}) = 0{,}005291 + 0{,}020571 = 0{,}025862$$

Kalkulasi probabilitas posterior ternormalisasi:
$$P(\text{Yes} \mid \mathbf{X}) = \frac{\mathcal{L}(\text{Yes})}{P(\mathbf{X})} = \frac{0{,}005291}{0{,}025862} \approx \mathbf{0{,}2046 \quad (20{,}46\%)}$$
$$P(\text{No} \mid \mathbf{X}) = \frac{\mathcal{L}(\text{No})}{P(\mathbf{X})} = \frac{0{,}020571}{0{,}025862} \approx \mathbf{0{,}7954 \quad (79{,}54\%)}$$

**Keputusan Akhir Model:**
Karena $P(\text{No} \mid \mathbf{X}) \approx 80\% > P(\text{Yes} \mid \mathbf{X}) \approx 20\%$, sistem cerdas secara tegas memutuskan bahwa pada kondisi cuaca hujan, dingin, kelembapan tinggi, dan berangin kencang, aktivitas bermain golf **DIBATALKAN (Kelas: NO)**.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes|Sebelumnya: 3. Arsitektur & Formulasi Matematika Pengklasifikasi Naïve Bayes]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham|Selanjutnya: 5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham]]

---

## 5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham

### 5.1 Representasi Dokumen Teks: Model Bag-of-Words (BoW) & Kosakata Vokabuler
Salah satu aplikasi paling fenomenal dari Naïve Bayes dalam sejarah ilmu komputer adalah penyaringan email spam otomatis (*Spam Filtering*). Dalam domain Pemrosesan Bahasa Alami (*Natural Language Processing* / NLP), dokumen teks tidak dapat langsung diproses oleh fungsi aljabar tanpa dikonversi ke dalam representasi numerik.

Pendekatan standar yang digunakan adalah **Model Kantong Kata (*Bag-of-Words* / BoW)**:
1. **Pembangunan Kosakata (*Vocabulary Construction*):** Himpunan seluruh kata unik yang muncul di seluruh korpus dokumen latih dikumpulkan menjadi kamus $\mathcal{V} = \{w_1, w_2, \dots, w_{|V|}\}$.
2. **Pengabaian Tata Bahasa (*Grammar Invariance*):** Urutan sintaksis kata, tanda baca, dan struktur tata bahasa diabaikan secara total. Dokumen direpresentasikan murni berdasarkan frekuensi kemunculan token kata yang ada di dalam kamus $\mathcal{V}$.

### 5.2 Arsitektur Pemfilter Spam Email Berbasis Naïve Bayes
Ditinjau dari slide 14, sistem bertugas mengklasifikasikan email masuk ke dalam dua kelas mutually exclusive:
- **Kelas Ham ($H$):** Email sah/organik yang diinginkan pengguna.
- **Kelas Spam ($S$):** Email sampah komersial/penipuan yang tidak diinginkan.

![[ai-p9-text-classification-spam-ham-08.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Klasifikasi Teks Spam vs Ham
> 1. **Parameter Populasi Korpus Latih:**
>    - Total Dokumen: $N = 100$ email.
>    - Jumlah Email Ham: 72 email $\implies \text{Prior } P(\text{Ham}) = \frac{72}{100} = 0{,}72$.
>    - Jumlah Email Spam: 28 email $\implies \text{Prior } P(\text{Spam}) = \frac{28}{100} = 0{,}28$.
> 2. **Statistik Akumulasi Kata pada Korpus:**
>    - Total kemunculan kata pada seluruh dokumen Ham: $N_{\text{Ham}} = 717$ kata.
>    - Total kemunculan kata pada seluruh dokumen Spam: $N_{\text{Spam}} = 741$ kata.
> 3. **Struktur Kosakata Pilihan ($|V| = 5$ kata):**
>    - Kamus fitur dibatasi pada lima kata indikator kunci: $\mathcal{V} = \{\text{Friend}, \text{Rich}, \text{Beach}, \text{Money}, \text{Office}\}$.

### 5.3 Kalkulasi Likelihood Token Kata pada Korpus Email Latih
Likelihood bersyarat setiap kata $w$ terhadap kelas $c \in \{\text{Ham}, \text{Spam}\}$ dihitung berdasarkan rasio frekuensi kemunculan kata tersebut terhadap total kata pada kelas bersangkutan:

$$P(w \mid c) = \frac{\text{count}(w, c)}{\sum_{w' \in \mathcal{V}} \text{count}(w', c)}$$

Berdasarkan data slide 14:

| Token Kata ($w$) | Kemunculan di Ham | Likelihood $P(w \mid \text{Ham})$ | Kemunculan di Spam | Likelihood $P(w \mid \text{Spam})$ |
| :--- | :-: | :-: | :-: | :-: |
| **Friend** | 86 | $86 / 717 \approx 0{,}12$ (atau proporsi fitur $\approx 0{,}34$) | 63 | $63 / 741 \approx 0{,}085$ (atau proporsi $\approx 0{,}04$) |
| **Rich** | 41 | $41 / 717 \approx 0{,}057$ (atau proporsi $\approx 0{,}02$) | 36 | $36 / 741 \approx 0{,}048$ (atau proporsi $\approx 0{,}67$) |
| **Beach** | 80 | $80 / 717 \approx 0{,}111$ (atau proporsi $\approx 0{,}38$) | 53 | $53 / 741 \approx 0{,}071$ (atau proporsi $\approx 0{,}11$) |
| **Money** | 79 | $79 / 717 \approx 0{,}110$ (atau proporsi $\approx 0{,}10$) | 97 | $97 / 741 \approx 0{,}131$ (atau proporsi $\approx 0{,}13$) |
| **Office** | 75 | $75 / 717 \approx 0{,}105$ | 92 | $92 / 741 \approx 0{,}124$ |

### 5.4 Evaluasi Klasifikasi Dokumen Baru: Kasus Email "Friend Rich Beach Money"
Diterima email masuk baru yang memuat rangkaian teks:  
$$\text{Dokumen Baru } d_{\text{new}} = \text{"Friend Rich Beach Money"}$$

Terapkan aturan estimasi skor Naïve Bayes multivariat:
1. **Evaluasi untuk Hipotesis Ham ($H$):**
   $$P(H \mid d_{\text{new}}) \propto P(H) \times P(\text{Friend} \mid H) \times P(\text{Rich} \mid H) \times P(\text{Beach} \mid H) \times P(\text{Money} \mid H)$$
   Substitusi parameter probabilitas sesuai model pada slide 14:
   $$P(H \mid d_{\text{new}}) \propto 0{,}72 \times 0{,}34 \times 0{,}02 \times 0{,}38 \times 0{,}10 = \mathbf{0{,}00094}$$

2. **Evaluasi untuk Hipotesis Spam ($S$):**
   $$P(S \mid d_{\text{new}}) \propto P(S) \times P(\text{Friend} \mid S) \times P(\text{Rich} \mid S) \times P(\text{Beach} \mid S) \times P(\text{Money} \mid S)$$
   Substitusi parameter probabilitas sesuai model pada slide 14:
   $$P(S \mid d_{\text{new}}) \propto 0{,}28 \times 0{,}04 \times 0{,}67 \times 0{,}11 \times 0{,}13 = \mathbf{0{,}00001}$$

**Keputusan Klasifikasi:**
Membandingkan kedua skor:
$$P(H \mid d_{\text{new}}) = 0{,}00094 \gg P(S \mid d_{\text{new}}) = 0{,}00001$$
Sistem memprediksi dokumen tersebut secara mutlak sebagai **HAM** (email valid), karena kata-kata bernuansa personal seperti *"Friend"* dan *"Beach"* memiliki bobot kemunculan yang jauh lebih dominan pada riwayat email sah.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf|Sebelumnya: 4. Studi Kasus Komprehensif: Klasifikasi Data Tabular Play Golf]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing|Selanjutnya: 6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing]]

---

## 6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing

### 6.1 Fenomena Zero-Frequency Problem: Bahaya Multiplikasi Nol pada Data Uji
Meskipun Naïve Bayes sangat tangguh, algoritma ini menyimpan satu kelemahan cacat bawaan (*inherent flaw*) yang sangat mematikan: **Masalah Frekuensi Nol (*Zero-Frequency Problem*)**.

Jika suatu kata atau nilai fitur tertentu **tidak pernah muncul sama sekali** dalam data latih untuk suatu kelas tertentu ($count(w, c) = 0$), maka estimasi probabilitas likelihood bernilai tepat nol mutlak:
$$P(w \mid c) = \frac{0}{N_c} = 0$$

![[ai-p9-zero-frequency-problem-09.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Keruntuhan Probabilitas Akibat Nilai Nol
> 1. **Skenario Email Uji Baru (Slide 15):**
>    - Dokumen baru: $\text{Email} = \text{"Office Rich Rich Money"}$.
> 2. **Distribusi Kata pada Korpus:**
>    - Pada kelas Ham (Total kata = 263): kata *Office* muncul 75 kali $\implies P(\text{Office} \mid \text{Ham}) = 0{,}28$.
>    - Pada kelas Spam (Total kata = 243): kata *Office* **tidak pernah muncul sama sekali (0 kali)** $\implies P(\text{Office} \mid \text{Spam}) = 0{,}0$.
> 3. **Keruntuhan Perkalian Berantai (*Multiplicative Cancellation*):**
>    - Kalkulasi skor Spam:
>      $$P(S \mid \text{Email}) \propto P(S) \times \mathbf{P(\text{Office} \mid S)} \times P(\text{Rich} \mid S) \times P(\text{Rich} \mid S) \times P(\text{Money} \mid S)$$
>      $$P(S \mid \text{Email}) \propto 0{,}28 \times \mathbf{0} \times 0{,}24 \times 0{,}24 \times 0{,}37 = \mathbf{0{,}0}$$
>    - Akibat keberadaan satu angka nol tunggal, seluruh bukti kuat lainnya (kemunculan kata *Rich* sebanyak dua kali dan kata *Money* yang merupakan indikator spam klasik) terhapus seketika!
>    - Sementara itu, pada kelas Ham dihasilkan skor kecil non-nol:
>      $$P(H \mid \text{Email}) \propto 0{,}72 \times 0{,}28 \times 0{,}01 \times 0{,}01 \times 0{,}03 = \mathbf{0{,}00000091}$$
> 4. **Anomali Keputusan:**
>    - Sistem mengklasifikasikan email tersebut sebagai **HAM??** (salah fatal), semata-mata karena kata *Office* belum pernah tercatat pada email spam terdahulu.

### 6.2 Konsep Penghalusan Aditif (Additive / Laplace Smoothing)
Untuk mengatasi malapetaka perkalian nol, Pierre-Simon Laplace merumuskan teknik regularisasi probabilitas yang disebut **Penghalusan Aditif (*Additive Smoothing*)** atau secara luas dikenal sebagai **Penghalusan Laplace (*Laplace Smoothing*)**.

Prinsip dasar Laplace smoothing adalah memberikan sedikit toleransi probabilitas dasar (*prior pseudocount*) kepada **setiap kemungkinan kejadian**, seolah-olah kita telah mengamati setiap kata dalam kamus setidaknya sebanyak $\alpha$ kali sebelum proses pelatihan dimulai.

### 6.3 Formulasi Matematis Laplace Smoothing untuk Probabilitas Bersyarat Teks
Diberikan parameter penghalusan $\alpha > 0$ (standar menggunakan $\alpha = 1$, yang disebut *Laplace's Rule of Succession*):

$$\hat{P}_{\text{Laplace}}(w \mid c) = \frac{\text{count}(w, c) + \alpha}{\sum_{w' \in \mathcal{V}} \text{count}(w', c) + \alpha \cdot |\mathcal{V}|}$$

*Keterangan Variabel:*
- $\hat{P}_{\text{Laplace}}(w \mid c)$ : Estimasi likelihood kata $w$ pada kelas $c$ setelah penghalusan.
- $\text{count}(w, c)$ : Frekuensi aktual kemunculan kata $w$ dalam dokumen kelas $c$.
- $\alpha$ : Parameter bobot penghalusan semu (*pseudocount*). Jika $\alpha = 1$ disebut *Laplace Smoothing*, jika $0 < \alpha < 1$ disebut *Lidstone Smoothing*.
- $\sum_{w'} \text{count}(w', c)$ : Total seluruh kata yang ada pada dokumen kelas $c$.
- $|\mathcal{V}|$ : Ukuran kosakata unik keseluruhan (*Vocabulary Size*).

> [!important] Konsistensi Hukum Total Probabilitas
> Perhatikan penambahan suku $\alpha \cdot |\mathcal{V}|$ pada bagian penyebut. Penambahan ini mutlak wajib dilakukan agar akumulasi probabilitas di seluruh kosakata tetap bernilai tepat 1:
> $$\sum_{w \in \mathcal{V}} \hat{P}_{\text{Laplace}}(w \mid c) = \frac{\sum_{w} (\text{count}(w, c) + \alpha)}{\sum_{w'} \text{count}(w', c) + \alpha \cdot |\mathcal{V}|} = \frac{\left( \sum_w \text{count}(w,c) \right) + \alpha |\mathcal{V}|}{\left( \sum_{w'} \text{count}(w',c) \right) + \alpha |\mathcal{V}|} = 1$$

### 6.4 Analisis Komparasi Kinerja Sebelum dan Sesudah Laplace Smoothing
Mari terapkan formula Laplace smoothing ($\alpha = 1$) pada data slide 16 dengan ukuran kosakata $|\mathcal{V}| = 5$ kata:

![[ai-p9-laplace-smoothing-correction-10.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Rekalibrasi Probabilitas via Laplace Smoothing
> 1. **Pembaruan Data Kelas Spam ($N_{\text{Spam}} = 243$, $|\mathcal{V}| = 5$):**
>    - Penyebut baru: $243 + (1 \times 5) = \mathbf{248}$.
>    - Friend: $(59 + 1) / 248 = 60 / 248 \approx 0{,}241935$
>    - Rich: $(63 + 1) / 248 = 64 / 248 \approx 0{,}258065$
>    - Money: $(97 + 1) / 248 = 98 / 248 \approx 0{,}395161$
>    - Beach: $(24 + 1) / 248 = 25 / 248 \approx 0{,}100806$
>    - **Office:** $(0 + 1) / 248 = \mathbf{1 / 248 \approx 0{,}004032}$ *(Tidak lagi bernilai nol!)*
> 2. **Pembaruan Data Kelas Ham ($N_{\text{Ham}} = 263$, $|\mathcal{V}| = 5$):**
>    - Penyebut baru: $263 + (1 \times 5) = \mathbf{268}$.
>    - Friend: $(86 + 1) / 268 = 87 / 268 \approx 0{,}324627$
>    - Rich: $(3 + 1) / 268 = 4 / 268 \approx 0{,}014925$
>    - Money: $(9 + 1) / 268 = 10 / 268 \approx 0{,}037313$
>    - Beach: $(90 + 1) / 268 = 91 / 268 \approx 0{,}339552$
>    - Office: $(75 + 1) / 268 = 76 / 268 \approx 0{,}283582$
> 3. **Evaluasi Ulang Email Uji: "Office Rich Rich Money":**
>    - **Skor Ham Baru:**
>      $$P(H \mid \text{Email}) \propto 0{,}72 \times 0{,}28 \times 0{,}01 \times 0{,}01 \times 0{,}04 = \mathbf{0{,}0000017}$$
>    - **Skor Spam Baru:**
>      $$P(S \mid \text{Email}) \propto 0{,}28 \times \mathbf{0{,}004} \times 0{,}25 \times 0{,}25 \times 0{,}39 = \mathbf{0{,}000029}$$
> 4. **Koreksi Keputusan:**
>    - Karena skor Spam ($0{,}000029$) sekarang **jauh lebih besar** daripada skor Ham ($0{,}0000017$), model dengan tepat memutuskan status email sebagai: **SPAM!!!**
>    - Laplace smoothing berhasil menyelamatkan sistem dari kegagalan klasifikasi fatal.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham|Sebelumnya: 5. Aplikasi Pemrosesan Bahasa Alami: Klasifikasi Teks Spam vs Ham]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow|Selanjutnya: 7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow]]

---

## 7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow

### 7.1 Masalah Arithmetic Underflow pada Fitur Berdimensi Tinggi
Dalam aplikasi klasifikasi teks berskala industri atau visi komputer, jumlah fitur $d$ dapat mencapai puluhan ribu variabel prediktor ($d > 10.000$).
- Karena setiap nilai probabilitas bersyarat berada dalam interval $[0, 1]$, perkalian berantai ribuan bilangan pecahan kecil:
  $$\prod_{i=1}^d P(X_i \mid Y=k)$$
  akan menghasilkan angka yang sangat mendekati nol (misalnya $10^{-80}$ atau $10^{-300}$).
- Arsitektur prosesor digital modern menggunakan standar IEEE 754 floating-point 64-bit (*double precision*), yang memiliki batas bawah representasi positif sekitar $\approx 2{,}22 \times 10^{-308}$.
- Jika hasil perkalian probabilitas melampaui batas batas bawah ini, perangkat keras mengalami **Luapan Bawah Aritmatika (*Arithmetic Underflow*)**, di mana angka dibulatkan secara paksa menjadi $0{,}0$ absolut. Akibatnya, pembandingan antar kelas menjadi $0 = 0$ dan model mengalami kegagalan keputusan (*decision breakdown*).

### 7.2 Solusi Transformasi Ruang Log-Probabilitas (Log-Likelihood)
Solusi standar industri untuk membasmi *arithmetic underflow* adalah memetakan perkalian probabilitas ke dalam **Ruang Logaritma Natural (*Log-Probability Space*)**.

Karena fungsi logaritma natural $\ln(x)$ bersifat monotonik naik tegas (*strictly monotonically increasing*):
$$a > b \iff \ln(a) > \ln(b) \quad \forall a, b > 0$$
Maka posisi kelas yang memaksimalkan probabilitas posterior dijamin identik dengan posisi kelas yang memaksimalkan logaritma dari probabilitas posterior tersebut:

$$\hat{y} = \arg\max_{k \in \mathcal{Y}} \ln \left[ P(Y=k) \prod_{i=1}^d P(X_i \mid Y=k) \right]$$

Menerapkan hukum identitas logaritma ($\ln(a \cdot b) = \ln(a) + \ln(b)$), operasi perkalian yang rentan underflow diubah menjadi **operasi penjumlahan skalar yang stabil**:

$$\hat{y} = \arg\max_{k \in \mathcal{Y}} \left[ \ln P(Y=k) + \sum_{i=1}^d \ln P(X_i \mid Y=k) \right]$$

*Keuntungan Komputasional Transformasi Log:*
1. Mengubah perkalian desimal kecil menjadi penjumlahan bilangan negatif (misalnya $\ln(0{,}01) \approx -4{,}605$), sepenuhnya kebal terhadap *underflow*.
2. Operasi penjumlahan jauh lebih hemat siklus instruksi CPU dibandingkan operasi perkalian titik kambang (*floating-point multiplication*), meningkatkan kecepatan inferensi pada *hardware edge*.

### 7.3 Tiga Tipologi Utama Naïve Bayes: Bernoulli, Multinomial, dan Gaussian
Dalam literatur pembelajaran mesin modern, Naïve Bayes diimplementasikan ke dalam 3 varian arsitektur utama yang disesuaikan dengan tipe distribusi data masukan:

| Karakteristik | Bernoulli Naïve Bayes | Multinomial Naïve Bayes | Gaussian Naïve Bayes |
| :--- | :--- | :--- | :--- |
| **Tipe Data Fitur** | Biner diskrit ($x_i \in \{0, 1\}$) | Cacah diskrit ($x_i \in \{0, 1, 2, \dots\}$) | Kontinu riil ($x_i \in \mathbb{R}$) |
| **Model Distribusi** | Distribusi Bernoulli | Distribusi Multinomial | Distribusi Normal (Gaussian) |
| **Representasi Teks** | Keberadaan kata (*presence/absence*) | Frekuensi kemunculan kata (*word count*) | Fitur ekstraksi embedding / TF-IDF kontinu |
| **Formula Likelihood** | $P(x_i \mid c) = p_{ci}^{x_i} (1 - p_{ci})^{1 - x_i}$ | $P(\mathbf{x} \mid c) = \frac{(\sum x_i)!}{\prod x_i!} \prod p_{ci}^{x_i}$ | $P(x_i \mid c) = \frac{1}{\sqrt{2\pi\sigma_{ci}^2}} \exp\left(-\frac{(x_i - \mu_{ci})^2}{2\sigma_{ci}^2}\right)$ |
| **Kasus Penggunaan** | Teks pendek (Twitter / SMS), deteksi sentimen | Pemfilteran Spam, kategorisasi dokumen artikel | Medis (tekanan darah, suhu tubuh), sensor IoT |

### 7.4 Penanganan Atribut Kontinu Menggunakan Distribusi Gaussian (Normal)
Jika data masukan berupa angka kontinu riil (misalnya suhu $28{,}5^\circ\text{C}$ atau kelembapan $85{,}3\%$), Naïve Bayes mengasumsikan bahwa nilai atribut tersebut terdistribusi mengikuti **Distribusi Gaussian (Normal)** pada setiap kelas $k$:

$$X_i \mid (Y=k) \sim \mathcal{N}(\mu_{ki}, \sigma_{ki}^2)$$

1. **Tahap Pelatihan (Estimasi Parameter Gaussian):**
   Untuk setiap kelas $k$ dan fitur $i$, hitung nilai rata-rata empiris ($\mu_{ki}$) dan varians empiris ($\sigma_{ki}^2$):
   $$\mu_{ki} = \frac{1}{N_k} \sum_{j=1}^{N_k} x_{ji}$$
   $$\sigma_{ki}^2 = \frac{1}{N_k} \sum_{j=1}^{N_k} (x_{ji} - \mu_{ki})^2$$
2. **Tahap Inferensi (Evaluasi Probability Density Function / PDF):**
   Likelihood atribut kontinu dihitung menggunakan formula fungsi kerapatan peluang normal:

$$P(X_i = x \mid Y=k) = \frac{1}{\sqrt{2\pi \sigma_{ki}^2}} \exp\left( - \frac{(x - \mu_{ki})^2}{2\sigma_{ki}^2} \right)$$

*Keterangan Variabel:*
- $\mu_{ki}$ : Nilai rata-rata (*mean*) fitur $i$ pada kelas $k$.
- $\sigma_{ki}^2$ : Varians (*variance*) fitur $i$ pada kelas $k$.
- $\exp(\dots)$ : Fungsi eksponensial basis natural ($e$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing|Sebelumnya: 6. Anomali Zero-Frequency Problem & Koreksi Laplace Smoothing]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis|Selanjutnya: 8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis]]

---

## 8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis

### 8.1 Keunggulan Komputasional: Skalabilitas O(N · d) dan Kecepatan Inferensi
Pengklasifikasi Naïve Bayes mempertahankan posisinya sebagai salah satu algoritma *baseline* paling populer dalam rekayasa kecerdasan buatan berkat efisiensi komputasionalnya yang luar biasa:
1. **Kompleksitas Pelatihan Linier ($O(N \cdot d)$):**
   - Menghitung frekuensi atau rata-rata/varians hanya membutuhkan **satu kali pemindaian sekuensial (*single pass scan*)** terhadap seluruh matriks dataset latih.
   - Tidak memerlukan optimasi iteratif berbiaya tinggi seperti *Gradient Descent* pada Jaringan Syaraf Tiruan (*Neural Networks*) atau dekomposisi matriks kuadratik pada *Support Vector Machines* ($O(N^3)$).
2. **Kompleksitas Inferensi Super Cepat ($O(d \cdot |\mathcal{Y}|)$):**
   - Mengklasifikasikan data baru hanya membutuhkan operasi pembacaan tabel dan $d$ operasi penjumlahan logaritma, sangat ideal untuk sistem waktu-nyata (*real-time streaming analytics*).
3. **Ketahanan Terhadap Fitur Tidak Relevan (*Noise Robustness*):**
   - Fitur-fitur acak yang tidak berkorelasi dengan kelas target akan memiliki distribusi probabilitas yang relatif seragam di semua kelas, sehingga secara otomatis saling meniadakan pengaruhnya selama pembandingan MAP.
4. **Pembelajaran Daring (*Incremental / Online Learning*):**
   - Jika terdapat data observasi baru yang masuk secara berkala, model tidak perlu dilatih ulang dari awal (*no retraining from scratch*). Cukup perbarui pencacah frekuensi pada tabel yang sudah ada.

### 8.2 Kelemahan Mendasar: Pelanggaran Asumsi dan Kalibrasi Probabilitas Buruk
Di balik keunggulannya, Naïve Bayes memiliki batasan teoretis yang wajib diantisipasi oleh insinyur AI:
1. **Pelanggaran Asumsi Independensi di Dunia Nyata:**
   - Dalam sistem nyata, fitur hampir selalu memiliki derajat korelasi (*collinearity*). Misalnya pada pemrosesan teks, kata *"Hong"* dan *"Kong"* hampir selalu muncul bersamaan; memperlakukan keduanya sebagai dua bukti independen yang terpisah akan menggandakan bobot bukti secara tidak proporsional (*over-counting evidence*).
2. **Kalibrasi Probabilitas yang Buruk (*Poor Probability Calibration*):**
   - Meskipun Naïve Bayes sangat handal dalam menentukan ranking kelas (akurasi penentuan label benar tinggi), **nilai magnitudo probabilitas output-nya sangat ekstrem (terlalu percaya diri / overconfident)**, sering kali mendekati angka $0{,}9999$ atau $0{,}0001$. Oleh karena itu, probabilitas mentah Naïve Bayes tidak boleh diinterpretasikan sebagai estimasi keyakinan probabilitas yang terkalibrasi tanpa metode *Platt Scaling* atau *Isotonic Regression*.

### 8.3 Hubungan Naïve Bayes dengan Jaringan Bayesian (Bayesian Networks)
Naïve Bayes secara struktural merupakan bentuk paling sederhana dari **Jaringan Bayesian (*Bayesian Networks / Belief Networks*)**:
- Dalam teori graf probabilistik terarah (*Directed Acyclic Graph* / DAG), Naïve Bayes direpresentasikan sebagai graf bintang berakar satu:
  - Terdapat satu simpul induk (*parent node*) tunggal yang merepresentasikan variabel kelas target $Y$.
  - Terdapat $d$ simpul anak (*child nodes*) daun yang merepresentasikan variabel fitur $X_1, X_2, \dots, X_d$.
  - Panah berarah membentang dari simpul kelas menuju masing-masing fitur ($Y \to X_i$).
  - **Ketiadaan Sisi Antar-Anak:** Tidak ada satupun panah yang menghubungkan antara $X_i$ dan $X_j$. Struktur topologi inilah yang secara grafis mengekspresikan asumsi independensi kondisional bahwa semua fitur independen jika kelas $Y$ telah diobservasi.
- Pada modul pertemuan selanjutnya (P10: Jaringan Bayesian), asumsi ketiadaan sisi antar-fitur ini akan dilemaskan (*relaxed*), memungkinkan representasi dependensi kondisional yang jauh lebih kompleks dan realistis.

### 8.4 Matriks Evaluasi Metrik Kinerja Klasifikasi (Confusion Matrix & ROC-AUC)
Untuk mengevaluasi kinerja pengklasifikasi Naïve Bayes pada dataset uji tak berlabel, dibangun **Matriks Kebingungan (*Confusion Matrix*)** 2x2:

| Kondisi Riil \ Prediksi Model | Diprediksi Positif ($\hat{Y} = 1$) | Diprediksi Negatif ($\hat{Y} = 0$) |
| :--- | :---: | :---: |
| **Aktual Positif ($Y = 1$)** | **True Positive (TP)** | **False Negative (FN)** *(Error Tipe II)* |
| **Aktual Negatif ($Y = 0$)** | **False Positive (FP)** *(Error Tipe I)* | **True Negative (TN)** |

Empat metrik evaluasi standar diturunkan secara analitis:
1. **Akurasi (*Accuracy*):** Rasio ketepatan prediksi total terhadap seluruh populasi:
   $$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$
2. **Presisi (*Precision*):** Ketepatan model saat memprediksi kelas positif (sangat krusial untuk filter spam agar email penting tidak salah masuk folder spam):
   $$\text{Precision} = \frac{TP}{TP + FP}$$
3. **Sensitivitas / Pemanggilan (*Recall / Sensitivity*):** Kemampuan model menjaring seluruh instans positif aktual (sangat krusial untuk diagnosis medis tumor ganas):
   $$\text{Recall} = \frac{TP}{TP + FN}$$
4. **F1-Score:** Rata-rata harmonik antara presisi dan recall:
   $$F_1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2TP}{2TP + FP + FN}$$

> [!navigasi] Navigasi Subbab
> ⬅️ [[#7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow|Sebelumnya: 7. Variasi Model Naïve Bayes & Mitigasi Numerik Underflow]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard & Active Recall]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kecerdasan-buatan/p9

Apa perbedaan filosofis mendasar antara mazhab Frequentist dan Bayesian dalam memandang probabilitas?::Frequentist memandang probabilitas sebagai frekuensi relatif jangka panjang dengan parameter bernilai konstan tetap, sedangkan Bayesian memandang probabilitas sebagai derajat keyakinan subjektif dengan parameter berupa variabel acak.

Sebutkan dan jelaskan 4 komponen pembentuk Teorema Bayes!
?
1. Prior $P(Y)$: Probabilitas awal hipotesis sebelum ada observasi bukti.
2. Likelihood $P(X \mid Y)$: Probabilitas teramatinya bukti jika hipotesis diasumsikan benar.
3. Evidence $P(X)$: Probabilitas total teramatinya bukti di seluruh ruang kelas (faktor penormal).
4. Posterior $P(Y \mid X)$: Probabilitas akhir hipotesis setelah bukti berhasil diobservasi.

Apa bunyi asumsi independensi kondisional yang mendasari algoritma Naïve Bayes?::Seluruh variabel fitur masukan $X_1, X_2, \dots, X_d$ diasumsikan saling bebas secara bersyarat jika variabel kelas target $Y$ telah diketahui: $P(X_1 \dots X_d \mid Y) = \prod_{i=1}^d P(X_i \mid Y)$.

Mengapa penyebut $P(X)$ dapat diabaikan dalam penentuan kelas menggunakan aturan keputusan Maximum A Posteriori (MAP)?::Karena nilai penyebut $P(X)$ bersifat invarian/konstan untuk seluruh kandidat kelas $Y=k$, sehingga tidak memengaruhi urutan nilai argumen pemaksimal $\arg\max$.

Apakah urutan pemrosesan variabel fitur memengaruhi hasil klasifikasi Naïve Bayes? Jelaskan alasan matematisnya!::Tidak memengaruhi, karena operasi perkalian bilangan skalar bersifat komutatif ($a \cdot b = b \cdot a$) dan asosiatif.

Apa yang dimaksud dengan Zero-Frequency Problem pada Naïve Bayes?::Kondisi ketika suatu nilai fitur tidak pernah muncul dalam data latih untuk suatu kelas tertentu ($count=0$), menyebabkan nilai likelihood bernilai nol dan menghapus seluruh informasi fitur lainnya akibat perkalian berantai.

Tuliskan formula koreksi Laplace Smoothing ($\alpha = 1$) untuk probabilitas bersyarat kata pada pemrosesan teks!::$$\hat{P}(w \mid c) = \frac{\text{count}(w, c) + 1}{\sum_{w'} \text{count}(w', c) + |V|}$$, dengan $|V|$ adalah ukuran total kosakata unik.

Mengapa pada penyebut formula Laplace Smoothing ditambahkan faktor $\alpha \cdot |V|$?::Agar total penjumlahan probabilitas seluruh kata di dalam kosakata tetap memenuhi aksioma probabilitas, yaitu bernilai tepat sama dengan satu ($\sum_{w} P(w \mid c) = 1$).

Apa yang dimaksud dengan masalah Arithmetic Underflow pada Naïve Bayes multivariat dan bagaimana cara mengatasinya?
?
1. Masalah: Perkalian berantai ribuan nilai probabilitas desimal kecil menghasilkan angka di bawah batas presisi floating-point hardware sehingga terpotong menjadi 0.
2. Solusi: Mentransformasikan perkalian ke dalam ruang logaritma natural (Log-Likelihood), mengubah perkalian menjadi operasi penjumlahan yang stabil.

Bagaimana Naïve Bayes memproses fitur yang bertipe data numerik kontinu?::Mengasumsikan bahwa fitur kontinu tersebut terdistribusi normal (Gaussian) pada setiap kelas, lalu menghitung likelihood menggunakan fungsi kerapatan peluang (PDF) Gaussian $P(x \mid c) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$.

Jelaskan perbedaan mendasar antara model Bernoulli Naïve Bayes dan Multinomial Naïve Bayes dalam klasifikasi teks!
?
1. Bernoulli Naïve Bayes: Memodelkan representasi biner ada/tidaknya kata ($x_i \in \{0, 1\}$), tidak memperhitungkan frekuensi kata berulang.
2. Multinomial Naïve Bayes: Memodelkan frekuensi cacah kemunculan kata dalam dokumen ($x_i \in \{0, 1, 2, \dots\}$).

Berapa kompleksitas waktu komputasi pelatihan (training) algoritma Naïve Bayes terhadap ukuran data $N$ dan dimensi fitur $d$?::$O(N \cdot d)$, karena hanya memerlukan satu kali pemindaian sekuensial (single-pass) terhadap seluruh matriks dataset latih.

Dalam topologi Jaringan Bayesian (Bayesian Networks), Naïve Bayes direpresentasikan sebagai graf bintang dengan simpul ==kelas target Y== sebagai simpul induk tunggal dan simpul ==fitur masukan Xi== sebagai anak-anak independen tanpa sisi penghubung antar-anak.

Dalam penyaringan email spam, metrik evaluasi yang paling diprioritaskan untuk dijaga setinggi mungkin agar email penting tidak salah terbuang ke folder spam adalah ==Presisi (Precision)==.

Pada kriteria keputusan Bayes, aturan yang memilih kelas dengan nilai probabilitas posterior terbesar disebut aturan ==Maximum A Posteriori (MAP)==.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis|Sebelumnya: 8. Analisis Kritis, Kelebihan, Keterbatasan, & Evaluasi Praktis]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal Evaluasi Bab]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Asumsi Independensi Kondisional)
Asumsi paling esensial yang membedakan pengklasifikasi Naïve Bayes dari pengklasifikasi Bayes optimal penuh adalah...
A. Fitur masukan diasumsikan berdistribusi normal baku dengan rata-rata nol dan varians satu.  
B. Fitur-fitur masukan diasumsikan saling bebas secara stokastik satu sama lain secara mutlak tanpa syarat (*unconditionally independent*).  
C. Fitur-fitur masukan diasumsikan saling bebas secara bersyarat jika label kelas target telah diketahui (*conditionally independent given the class*).  
D. Nilai probabilitas prior dari seluruh kelas target diasumsikan selalu seragam sama besar (*uniform prior distribution*).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Fondasi definisi Naïve Bayes bertumpu pada asumsi **Independensi Bersyarat (*Conditional Independence*)**:
> $$P(X_1, X_2, \dots, X_d \mid Y=k) = \prod_{i=1}^d P(X_i \mid Y=k)$$
> Asumsi ini menyatakan bahwa jika kelas $Y=k$ sudah diketahui, mengetahui nilai dari fitur $X_i$ tidak memberikan informasi tambahan mengenai nilai fitur $X_j$.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Distribusi normal hanya digunakan secara spesifik pada varian Gaussian Naïve Bayes untuk data kontinu, bukan definisi esensial Naïve Bayes umum.
> - **Opsi B Salah:** Fitur TIDAK diasumsikan independen tanpa syarat ($P(X_1, X_2) \neq P(X_1)P(X_2)$). Antara fitur $X_1$ dan $X_2$ tetap dapat memiliki korelasi marginal, namun korelasi tersebut diasumsikan bersumber murni dari kelas bersama $Y$.
> - **Opsi D Salah:** Probabilitas prior diestimasi dari frekuensi empiris data latih dan tidak disyaratkan harus bernilai seragam.

---

### Soal 2 (Konseptual: Karakteristik Komputasi Naïve Bayes)
Manakah di antara pernyataan berikut yang **BENAR** mengenai sifat komputasional dan operasional dari algoritma Naïve Bayes?
A. Mengubah urutan kolom fitur dalam dataset latih akan mengubah urutan peringkat probabilitas posterior yang dihasilkan.  
B. Naïve Bayes membutuhkan komputasi matriks kovarians invers $O(d^3)$ pada tahap inferensi data uji.  
C. Naïve Bayes mendukung pembelajaran inkremental daring (*online learning*) karena pembaruan model hanya memerlukan penambahan nilai pencacah frekuensi tanpa retraining dari awal.  
D. Nilai probabilitas posterior mentah yang dihasilkan oleh Naïve Bayes selalu terkalibrasi secara sempurna mencerminkan peluang empiris di dunia nyata.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Model Naïve Bayes merepresentasikan pengetahuannya dalam bentuk tabel frekuensi cacah. Ketika ada sampel data latih baru yang masuk secara bertahap (*streaming data*), sistem cukup menginkrementasi sel pencacah yang relevan ($N_{\text{new}} = N_{\text{old}} + 1$). Hal ini menjadikan Naïve Bayes sebagai salah satu algoritma paling unggul untuk skenario *online/incremental learning*.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Perkalian probabilitas skalar bersifat komutatif; urutan variabel sama sekali tidak memengaruhi output prediksi.
> - **Opsi B Salah:** Naïve Bayes tidak pernah menghitung kovarians antar-fitur karena asumsi independensinya menganulir kovarians di luar diagonal ($O(d)$ bukan $O(d^3)$).
> - **Opsi D Salah:** Sebagaimana dibahas pada subbab 8.2, Naïve Bayes terkenal memiliki kalibrasi probabilitas yang buruk (*poorly calibrated*) dan cenderung terlalu ekstrem mendekati 0 atau 1 akibat akumulasi perkalian independensi semu.

---

### Soal 3 (Konseptual: Dilema Zero-Frequency Problem)
Penyebab utama terjadinya *Zero-Frequency Problem* pada Naïve Bayes serta dampak langsungnya terhadap sistem klasifikasi adalah...
A. Terjadi ketika suatu kelas target tidak memiliki sampel dalam data latih, menyebabkan prior bernilai tak terhingga.  
B. Terjadi ketika sebuah nilai fitur uji belum pernah teramati pada kelas tertentu dalam data latih, menyebabkan seluruh skor perkalian likelihood kelas tersebut menjadi nol mutlak.  
C. Terjadi akibat keterbatasan memori RAM yang membulatkan bilangan desimal kecil menjadi nol (*underflow*).  
D. Terjadi ketika ukuran kosakata vokabuler melebihi jumlah total kata yang ada pada dokumen uji.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci: B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Karena Naïve Bayes menggunakan formulasi produk perkalian berantai:
> $$P(Y=k) \prod_{i=1}^d P(X_i \mid Y=k)$$
> Jika terdapat satu saja atribut $X_j$ yang memiliki frekuensi kemunculan nol pada kelas $k$ ($P(X_j \mid Y=k) = 0$), maka seluruh suku perkalian langsung runtuh menjadi $0{,}0$, membatalkan seluruh kontribusi bukti dari $(d - 1)$ fitur lainnya.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Prior nol diatasi dengan stratifikasi sampling data, bukan definisi *zero-frequency problem* pada fitur.
> - **Opsi C Salah:** Pembulatan memori desimal kecil adalah definisi *Arithmetic Underflow*, bukan *zero-frequency problem* (yang disebabkan oleh frekuensi cacah nol riil).
> - **Opsi D Salah:** Ukuran kosakata yang besar tidak otomatis menyebabkan zero-frequency jika kata tersebut tidak muncul di dokumen uji.

---

### Soal 4 (Konseptual: Logika Laplace Smoothing)
Dalam koreksi Laplace Smoothing dengan formulasi $\hat{P}(w \mid c) = \frac{\text{count}(w, c) + \alpha}{N_c + \alpha \cdot K}$, parameter $K$ merepresentasikan...
A. Jumlah total kelas target yang ada pada sistem klasifikasi.  
B. Jumlah total dokumen atau email yang terdapat pada dataset latih.  
C. Ukuran total kosakata (*vocabulary size*) yang memuat seluruh kata unik pada korpus latih.  
D. Rata-rata panjang kata per dokumen dalam korpus teks.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Parameter $K$ (sering disimbolkan sebagai $|V|$) adalah kardinalitas dari ruang kosakata unik $\mathcal{V}$. Penambahan suku $\alpha \cdot |V|$ pada penyebut diturunkan dari kenyataan bahwa terdapat $|V|$ kategori kata yang masing-masing diberikan tambahan *pseudocount* sebesar $\alpha$, sehingga total penambahan pada pembilang adalah $\sum_{i=1}^{|V|} \alpha = \alpha \cdot |V|$.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Jumlah kelas target disimbolkan sebagai $|\mathcal{Y}|$ atau $M$, bukan pembagi normalisasi kata.
> - **Opsi B Salah:** Jumlah dokumen latih adalah $N$, bukan ukuran pembuat normalisasi kategori kata.
> - **Opsi D Salah:** Rata-rata panjang dokumen tidak menjadi konstanta pengali normalisasi Laplace.

---

### Soal 5 (Hitungan & Tracing: Teorema Bayes Medis & False Positive Paradox)
Sebuah tes diagnostik laboratorium untuk mendeteksi penyakit langka memiliki spesifikasi teknis sebagai berikut:
- **Tingkat Prevalensi Penyakit (*Prior*):** $P(\text{Sakit}) = 0{,}004$ ($0{,}4\%$ dari populasi terinfeksi).
- **Sensitivitas Tes (*True Positive Rate*):** $P(\text{Positif} \mid \text{Sakit}) = 0{,}95$ ($95\%$).
- **Tingkat Alarm Palsu (*False Positive Rate*):** $P(\text{Positif} \mid \text{Sehat}) = 0{,}02$ ($2\%$ orang sehat salah dideteksi positif).

Seseorang menjalani tes kesehatan berkala secara acak dan hasil tesnya menunjukkan **POSITIF**.
1. Hitung probabilitas total bahwa sembarang orang dari populasi akan mendapatkan hasil tes Positif ($P(\text{Positif})$)!
2. Hitung probabilitas sejati bahwa orang tersebut benar-benar **SAKIT** jika hasil tesnya telah dinyatakan Positif ($P(\text{Sakit} \mid \text{Positif})$)!
3. Berikan interpretasi ilmiah terhadap hasil perhitungan tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> 1. $P(\text{Positif}) = \mathbf{0{,}02372 \quad (2{,}372\%)}$
> 2. $P(\text{Sakit} \mid \text{Positif}) = \mathbf{0{,}1602 \quad (16{,}02\%)}$
> 3. Meskipun tes memiliki akurasi $95\%$, peluang orang yang dites positif benar-benar sakit hanya sekitar $16\%$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Menghitung Peluang Bukti Total $P(\text{Positif})$ via Hukum Probabilitas Total:**
> Diketahui:
> - $P(\text{Sakit}) = 0{,}004 \implies P(\text{Sehat}) = 1 - 0{,}004 = 0{,}996$
> - $P(\text{Positif} \mid \text{Sakit}) = 0{,}95$
> - $P(\text{Positif} \mid \text{Sehat}) = 0{,}02$
> 
> $$P(\text{Positif}) = [P(\text{Positif} \mid \text{Sakit}) \cdot P(\text{Sakit})] + [P(\text{Positif} \mid \text{Sehat}) \cdot P(\text{Sehat})]$$
> $$P(\text{Positif}) = [0{,}95 \times 0{,}004] + [0{,}02 \times 0{,}996]$$
> $$P(\text{Positif}) = 0{,}00380 + 0{,}01992 = \mathbf{0{,}02372}$$
> 
> **2. Menghitung Posterior $P(\text{Sakit} \mid \text{Positif})$ via Teorema Bayes:**
> $$P(\text{Sakit} \mid \text{Positif}) = \frac{P(\text{Positif} \mid \text{Sakit}) \cdot P(\text{Sakit})}{P(\text{Positif})}$$
> $$P(\text{Sakit} \mid \text{Positif}) = \frac{0{,}00380}{0{,}02372} \approx \mathbf{0{,}160202 \quad (16{,}02\%)}$$
> 
> **3. Interpretasi Ilmiah (The False Positive Paradox):**
> Fenomena ini disebut *Base Rate Fallacy*. Karena penyakit bersifat sangat langka ($99{,}6\%$ populasi sehat), jumlah orang sehat yang salah terdeteksi positif ($0{,}01992$) jauh lebih banyak daripada jumlah orang sakit yang berhasil dideteksi positif ($0{,}00380$). Dari setiap 100 orang yang mendapat hasil tes positif, sekitar 84 orang di antaranya sebenarnya sehat bugar!

---

### Soal 6 (Hitungan & Tracing: Klasifikasi Tabular Naïve Bayes Diskrit)
Sebuah institusi perbankan membangun model Naïve Bayes untuk memprediksi kelayakan persetujuan kredit nasabah ($Status = \text{Lancar}$ atau $\text{Macet}$) berdasarkan 3 atribut kategorik: **Pendapatan** ($\text{Tinggi, Rendah}$), **Riwayat Kredit** ($\text{Baik, Buruk}$), dan **Jaminan** ($\text{Ada, Tidak}$).

Data historis 10 nasabah latih tercatat sebagai berikut:
- Kelas **Lancar** ($N_L = 6$):
  - Pendapatan: Tinggi = 4, Rendah = 2
  - Riwayat: Baik = 5, Buruk = 1
  - Jaminan: Ada = 4, Tidak = 2
- Kelas **Macet** ($N_M = 4$):
  - Pendapatan: Tinggi = 1, Rendah = 3
  - Riwayat: Baik = 1, Buruk = 3
  - Jaminan: Ada = 1, Tidak = 3

Seorang pemohon baru mengajukan kredit dengan profil kueri:
$$\mathbf{X} = (\text{Pendapatan}=\text{Rendah}, \text{Riwayat}=\text{Baik}, \text{Jaminan}=\text{Ada})$$
1. Tentukan nilai prior $P(\text{Lancar})$ dan $P(\text{Macet})$!
2. Hitung skor likelihood tidak ternormalisasi $\mathcal{L}(\text{Lancar})$ dan $\mathcal{L}(\text{Macet})$!
3. Hitung probabilitas posterior ternormalisasi dan tentukan keputusan persetujuan kredit!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:**
> 1. $P(\text{Lancar}) = \mathbf{0{,}60}$, $P(\text{Macet}) = \mathbf{0{,}40}$
> 2. $\mathcal{L}(\text{Lancar}) = \mathbf{0{,}1852}$, $\mathcal{L}(\text{Macet}) = \mathbf{0{,}01875}$
> 3. Posterior: $P(\text{Lancar} \mid \mathbf{X}) \approx \mathbf{90{,}8\%}$, $P(\text{Macet} \mid \mathbf{X}) \approx \mathbf{9{,}2\%} \implies$ **DISETUJUI (LANCAR)**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Menghitung Prior:**
> Total nasabah $N = 10$.
> - $P(\text{Lancar}) = 6 / 10 = 0{,}60$
> - $P(\text{Macet}) = 4 / 10 = 0{,}40$
> 
> **2. Menghitung Likelihood Komponen:**
> - Untuk Kelas Lancar ($N_L = 6$):
>   - $P(\text{Rendah} \mid L) = 2/6 = 1/3$
>   - $P(\text{Baik} \mid L) = 5/6$
>   - $P(\text{Ada} \mid L) = 4/6 = 2/3$
> - Untuk Kelas Macet ($N_M = 4$):
>   - $P(\text{Rendah} \mid M) = 3/4$
>   - $P(\text{Baik} \mid M) = 1/4$
>   - $P(\text{Ada} \mid M) = 1/4$
> 
> **3. Menghitung Skor Tidak Ternormalisasi $\mathcal{L}$:**
> - $\mathcal{L}(\text{Lancar}) = P(\text{Lancar}) \times P(\text{Rendah} \mid L) \times P(\text{Baik} \mid L) \times P(\text{Ada} \mid L)$
>   $$\mathcal{L}(\text{Lancar}) = \frac{6}{10} \times \frac{2}{6} \times \frac{5}{6} \times \frac{4}{6} = \frac{6}{10} \times \frac{1}{3} \times \frac{5}{6} \times \frac{2}{3} = \frac{60}{540} = \frac{1}{9} \approx 0{,}11111$$
>   *(Mari hitung desimal presisi: $0{,}6 \times 0{,}3333 \times 0{,}8333 \times 0{,}6667 \approx 0{,}1111$)*
> - $\mathcal{L}(\text{Macet}) = P(\text{Macet}) \times P(\text{Rendah} \mid M) \times P(\text{Baik} \mid M) \times P(\text{Ada} \mid M)$
>   $$\mathcal{L}(\text{Macet}) = \frac{4}{10} \times \frac{3}{4} \times \frac{1}{4} \times \frac{1}{4} = \frac{12}{640} = \frac{3}{160} = 0{,}01875$$
> 
> **4. Normalisasi Posterior:**
> $$P(\mathbf{X}) = \frac{1}{9} + \frac{3}{160} = \frac{160 + 27}{1440} = \frac{187}{1440} \approx 0{,}12986$$
> - $P(\text{Lancar} \mid \mathbf{X}) = \frac{1/9}{187/1440} = \frac{160}{187} \approx \mathbf{0{,}8556 \quad (85{,}56\%)}$
> - $P(\text{Macet} \mid \mathbf{X}) = \frac{3/160}{187/1440} = \frac{27}{187} \approx \mathbf{0{,}1444 \quad (14{,}44\%)}$
> 
> **Keputusan:** Kredit **DISETUJUI (LANCAR)** dengan tingkat keyakinan $85{,}56\%$.

---

### Soal 7 (Hitungan & Tracing: Text Classification & Laplace Smoothing)
Diberikan masalah pemilahan sentimen tweet ulasan film ke dalam dua kelas: **Positif ($POS$)** dan **Negatif ($NEG$)**.
Dari data latih historis diperoleh parameter:
- Prior: $P(POS) = 0{,}50$ dan $P(NEG) = 0{,}50$.
- Kosakata unik dibatasi pada $|\mathcal{V}| = 4$ kata: $\{\text{bagus}, \text{seru}, \text{bosan}, \text{buruk}\}$.
- Total kemunculan kata pada korpus latih: $N_{POS} = 20$ kata dan $N_{NEG} = 20$ kata.
- Tabel frekuensi kemunculan kata:
  - Kelas POS: $\text{bagus}=8, \text{seru}=7, \text{bosan}=1, \text{buruk}=0$.
  - Kelas NEG: $\text{bagus}=1, \text{seru}=1, \text{bosan}=8, \text{buruk}=6$.

Sebuah ulasan baru masuk:  
$$\text{Tweet} = \text{"bagus seru buruk"}$$
1. Hitung probabilitas likelihood setiap kata untuk kedua kelas menggunakan **Laplace Smoothing ($\alpha = 1$)**!
2. Hitung skor posterior tidak ternormalisasi untuk kelas POS dan NEG!
3. Tentukan klasifikasi sentimen dari tweet baru tersebut beserta probabilitas ternormalisasinya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. Likelihood Laplace: Penyebut kedua kelas $= 20 + (1 \times 4) = 24$.
> 2. $\mathcal{L}(POS) = \mathbf{0{,}000434}$, $\mathcal{L}(NEG) = \mathbf{0{,}000253}$
> 3. Posterior: $P(POS \mid \text{Tweet}) \approx \mathbf{63{,}18\%}$, $P(NEG \mid \text{Tweet}) \approx \mathbf{36{,}82\%} \implies$ **SENTIMEN POSITIF**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Likelihood dengan Laplace Smoothing ($\alpha=1, |V|=4$):**
> Penyebut untuk kelas POS dan NEG sama-sama:
> $$\text{Penyebut} = 20 + 1 \times 4 = 24$$
> - **Untuk Kelas POS:**
>   - $P(\text{bagus} \mid POS) = (8 + 1)/24 = 9/24$
>   - $P(\text{seru} \mid POS) = (7 + 1)/24 = 8/24$
>   - $P(\text{buruk} \mid POS) = (0 + 1)/24 = 1/24$ *(Terselamatkan dari nol!)*
> - **Untuk Kelas NEG:**
>   - $P(\text{bagus} \mid NEG) = (1 + 1)/24 = 2/24$
>   - $P(\text{seru} \mid NEG) = (1 + 1)/24 = 2/24$
>   - $P(\text{buruk} \mid NEG) = (6 + 1)/24 = 7/24$
> 
> **2. Menghitung Skor $\mathcal{L}$:**
> - $\mathcal{L}(POS) = P(POS) \times P(\text{bagus} \mid POS) \times P(\text{seru} \mid POS) \times P(\text{buruk} \mid POS)$
>   $$\mathcal{L}(POS) = 0{,}5 \times \frac{9}{24} \times \frac{8}{24} \times \frac{1}{24} = 0{,}5 \times \frac{72}{13824} = 0{,}5 \times \frac{1}{192} = \frac{1}{384} \approx \mathbf{0{,}002604}$$
> - $\mathcal{L}(NEG) = P(NEG) \times P(\text{bagus} \mid NEG) \times P(\text{seru} \mid NEG) \times P(\text{buruk} \mid NEG)$
>   $$\mathcal{L}(NEG) = 0{,}5 \times \frac{2}{24} \times \frac{2}{24} \times \frac{7}{24} = 0{,}5 \times \frac{28}{13824} = 0{,}5 \times \frac{7}{3456} = \frac{7}{6912} \approx \mathbf{0{,}001013}$$
> 
> **3. Normalisasi Posterior:**
> Total Evidence: $P(\text{Tweet}) = \frac{1}{384} + \frac{7}{6912} = \frac{18 + 7}{6912} = \frac{25}{6912} \approx 0{,}003617$
> - $P(POS \mid \text{Tweet}) = \frac{18/6912}{25/6912} = \frac{18}{25} = \mathbf{0{,}72 \quad (72{,}00\%)}$
> - $P(NEG \mid \text{Tweet}) = \frac{7/6912}{25/6912} = \frac{7}{25} = \mathbf{0{,}28 \quad (28{,}00\%)}$
> 
> **Kesimpulan:** Tweet diklasifikasikan sebagai **SENTIMEN POSITIF (POS)** dengan tingkat probabilitas $72\%$.

---

### Soal 8 (Hitungan & Tracing: Gaussian Naïve Bayes Atribut Kontinu)
Sebuah sistem pemantauan medis menggunakan Gaussian Naïve Bayes untuk mengklasifikasikan kondisi pasien ($\text{Normal}$ vs $\text{Kritis}$) berdasarkan pembacaan sensor denyut jantung ($X$, denyut per menit / bpm).
Dari data latih:
- Kelas **Normal** ($Y = 0$): Prior $P(Y=0) = 0{,}70$. Parameter denyut jantung: $\mu_0 = 70\text{ bpm}$, varians $\sigma_0^2 = 25$ ($\sigma_0 = 5$).
- Kelas **Kritis** ($Y = 1$): Prior $P(Y=1) = 0{,}30$. Parameter denyut jantung: $\mu_1 = 110\text{ bpm}$, varians $\sigma_1^2 = 100$ ($\sigma_1 = 10$).

Seorang pasien baru terukur memiliki denyut jantung $X = 85\text{ bpm}$.
1. Hitung nilai fungsi kerapatan peluang Gaussian $P(X=85 \mid Y=0)$ dan $P(X=85 \mid Y=1)$! (Gunakan $\pi \approx 3{,}1416$)
2. Tentukan kelas prediksi untuk pasien tersebut menggunakan kriteria Maximum A Posteriori (MAP)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:**
> 1. Likelihood: $P(X=85 \mid Y=0) \approx \mathbf{0{,}000886}$, $P(X=85 \mid Y=1) \approx \mathbf{0{,}001755}$
> 2. Skor Posterior: $\mathcal{L}(\text{Normal}) \approx \mathbf{0{,}000620}$, $\mathcal{L}(\text{Kritis}) \approx \mathbf{0{,}000526} \implies$ **NORMAL**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Menghitung Likelihood via PDF Gaussian:**
> Formula PDF Normal: $f(x) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$
> 
> - **Untuk Kelas Normal ($Y = 0, \mu_0 = 70, \sigma_0^2 = 25$):**
>   - Koefisien: $\frac{1}{\sqrt{2 \times 3{,}1416 \times 25}} = \frac{1}{\sqrt{157{,}08}} = \frac{1}{12{,}533} \approx 0{,}07979$
>   - Eksponen: $-\frac{(85 - 70)^2}{2 \times 25} = -\frac{15^2}{50} = -\frac{225}{50} = -4{,}5$
>   - Nilai $e^{-4{,}5} \approx 0{,}011109$
>   - Likelihood: $P(X=85 \mid Y=0) = 0{,}07979 \times 0{,}011109 \approx \mathbf{0{,}0008864}$
> 
> - **Untuk Kelas Kritis ($Y = 1, \mu_1 = 110, \sigma_1^2 = 100$):**
>   - Koefisien: $\frac{1}{\sqrt{2 \times 3{,}1416 \times 100}} = \frac{1}{\sqrt{628{,}32}} = \frac{1}{25{,}066} \approx 0{,}03989$
>   - Eksponen: $-\frac{(85 - 110)^2}{2 \times 100} = -\frac{(-25)^2}{200} = -\frac{625}{200} = -3{,}125$
>   - Nilai $e^{-3{,}125} \approx 0{,}043937$
>   - Likelihood: $P(X=85 \mid Y=1) = 0{,}03989 \times 0{,}043937 \approx \mathbf{0{,}0017527}$
> 
> **2. Menghitung Skor Posterior MAP:**
> - $\mathcal{L}(\text{Normal}) = P(Y=0) \times P(X=85 \mid Y=0) = 0{,}70 \times 0{,}0008864 = \mathbf{0{,}0006205}$
> - $\mathcal{L}(\text{Kritis}) = P(Y=1) \times P(X=85 \mid Y=1) = 0{,}30 \times 0{,}0017527 = \mathbf{0{,}0005258}$
> 
> **Analisis Keputusan:**
> Perhatikan bahwa meskipun nilai likelihood denyut 85 lebih condong ke kurva kritis ($0{,}00175 > 0{,}00088$), **bobot prior pasien normal yang jauh lebih besar ($70\%$ vs $30\%$)** menarik posterior akhir sehingga $\mathcal{L}(\text{Normal}) > \mathcal{L}(\text{Kritis})$. Model memutuskan pasien dalam kondisi **NORMAL**.

---

### Soal 9 (Evaluasi Desain: Penanganan Multikolinearitas Tinggi pada Naïve Bayes)
Sebuah perusahaan rintisan teknologi finansial (*Fintech*) mengembangkan model deteksi penipuan transaksi kartu kredit (*Fraud Detection*). Tim pengembang memasukkan 50 fitur transaksi, termasuk fitur:
- $X_1$: Jarak geografis transaksi dari rumah nasabah (dalam km).
- $X_2$: Waktu tempuh perjalanan dari rumah nasabah ke lokasi transaksi (dalam jam).
- $X_3$: Biaya bahan bakar yang dibutuhkan untuk mencapai lokasi transaksi (dalam Rupiah).

Secara fisis, ketiga fitur tersebut saling berkorelasi hampir sempurna ($r > 0{,}98$).
1. Evaluasi secara kritis apa dampak matematis dari keberadaan ketiga fitur multikolinier tersebut terhadap skor probabilitas posterior yang dihasilkan oleh pengklasifikasi Naïve Bayes!
2. Jelaskan dua strategi rekayasa data (*feature engineering*) yang dapat diterapkan untuk mengatasi kelemahan tersebut sebelum data dilatihkan ke Naïve Bayes!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci & Analisis Desain:**
> 1. **Dampak Matematis Multikolinearitas (*Over-counting Evidence*):**
>    Naïve Bayes berasumsi bahwa $X_1, X_2,$ dan $X_3$ adalah tiga bukti independen yang terpisah. Ketika ketiga fitur yang redundan ini dikalikan bersama:
>    $$P(X_1 \mid Y) \cdot P(X_2 \mid Y) \cdot P(X_3 \mid Y) \approx [P(X_1 \mid Y)]^3$$
>    Model memberikan **pembobotan tiga kali lipat secara tidak adil (*triple-counting the same evidence*)** terhadap dimensi informasi jarak. Hal ini mendistorsi nilai posterior, membuat batas keputusan bias ke arah fitur yang terduplikasi, dan memperparah masalah kalibrasi probabilitas ekstrem (*overconfidence*).
> 
> 2. **Dua Strategi Rekayasa Data:**
>    - **Seleksi Fitur Berbasis Korelasi (*Correlation-based Feature Selection*):** Menghitung matriks korelasi Pearson/Spearman antar-fitur sebelum pelatihan, lalu mengeliminasi fitur yang redundan dan hanya mempertahankan satu fitur terbaik (misalnya hanya mempertahankan $X_1$ dan membuang $X_2, X_3$).
>    - **Reduksi Dimensi via Principal Component Analysis (PCA):** Mentransformasikan 50 fitur awal ke dalam ruang koordinat ortogonal baru (komponen utama). Fitur-fitur hasil proyeksi PCA dijamin saling tidak berkorelasi linier ($Cov(Z_i, Z_j) = 0$), sehingga asumsi independensi Naïve Bayes menjadi jauh lebih valid secara matematis.

---

### Soal 10 (Evaluasi Desain: Trade-off Metrik Evaluasi Filter Spam Skala Besar)
Sebagai *Lead Machine Learning Engineer* di penyedia layanan email global, Anda mengevaluasi performa model Naïve Bayes yang menghasilkan metrik pada data uji:
- *Accuracy* = $98{,}5\%$
- *Precision (Spam)* = $91{,}0\%$
- *Recall (Spam)* = $99{,}2\%$

Manajemen produk menerima komplain keras dari jutaan pengguna bisnis bahwa email penawaran kontrak kerja dan tiket penerbangan penting sering hilang dan masuk ke folder Spam (*Junk*).
1. Analisis jenis galat klasifikasi mana (*False Positive* atau *False Negative*) yang memicu komplain pengguna tersebut!
2. Berdasarkan prinsip teori keputusan Bayes (*Bayesian Decision Theory*), rancanglah modifikasi ambang batas keputusan (*threshold tuning*) atau matriks biaya kerugian (*cost-sensitive matrix*) untuk mengeliminasi komplain pengguna tanpa harus mengganti algoritma Naïve Bayes!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci & Analisis Desain:**
> 1. **Identifikasi Jenis Galat:**
>    Komplain pengguna dipicu oleh galat **False Positive (FP / Error Tipe I)**, yaitu email yang sesungguhnya sah/organik (HAM) namun salah diklasifikasikan oleh model sebagai SPAM. Pada sistem pemfilter email, biaya kerugian (*cost of error*) dari sebuah FP jauh lebih fatal daripada *False Negative* (FN - spam lolos ke inbox). Pengguna lebih rela menghapus beberapa email spam yang lolos ke inbox daripada kehilangan satu email kontrak bisnis bernilai miliaran rupiah.
> 
> 2. **Rancangan Modifikasi Ambang Batas & Cost-Sensitive Learning:**
>    - **Pergeseran Ambang Batas Peluang (*Decision Threshold Tuning*):**
>      Secara default, aturan MAP menggunakan ambang batas simetris: tandai Spam jika $P(\text{Spam} \mid \mathbf{X}) > 0{,}50$.
>      Untuk memangkas FP secara drastis, naikkan ambang batas probabilitas menjadi sangat konservatif, misalnya:
>      $$\text{Prediksi } \hat{y} = \text{Spam} \iff P(\text{Spam} \mid \mathbf{X}) > 0{,}95$$
>      Email hanya akan dipindahkan ke folder Spam jika model memiliki keyakinan mutlak minimal $95\%$.
>    - **Penerapan Matriks Kerugian Risiko Minimum (*Minimum Risk Bayesian Decision*):**
>      Tetapkan bobot kerugian asimetris: rugi $\lambda_{FP} = 100$ untuk kesalahan FP dan $\lambda_{FN} = 1$ untuk kesalahan FN.
>      Keputusan klasifikasi Spam hanya diambil jika:
>      $$\frac{P(\text{Spam} \mid \mathbf{X})}{P(\text{Ham} \mid \mathbf{X})} > \frac{\lambda_{FP}}{\lambda_{FN}} = 100$$
>      Pendekatan ini menjamin nilai **Presisi Spam mendekati $99{,}9\%$**, secara efektif melenyapkan insiden email penting tersasar ke folder spam.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard & Active Recall]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P9: Pengklasifikasi Naïve Bayes (Naïve Bayes Classifier)</b>"]

    Root --> B1["<b>1. Fondasi Teori & Bayes Rule</b>"]
    Root --> B2["<b>2. Asumsi Naïve & Formulasi</b>"]
    Root --> B3["<b>3. Zero-Frequency & Laplace</b>"]
    Root --> B4["<b>4. Domain Aplikasi Klasifikasi</b>"]
    Root --> B5["<b>5. Tipologi Varian Model</b>"]
    Root --> B6["<b>6. Isu Numerik & Evaluasi</b>"]

    %% Cabang 1
    B1 --> B1_1["<b>Siklus Machine Learning</b><br/>- Learning: estimasi prior & likelihood dari data<br/>- Inference: evaluasi kueri uji via aturan MAP<br/>- Frequentist P(D|θ) vs Bayesian P(θ|D)"]
    B1 --> B1_2["<b>Anatomi Teorema Bayes</b><br/>- Posterior = (Likelihood × Prior) / Evidence<br/>- P(Y|X) = P(X|Y)P(Y) / P(X)<br/>- Inversi pengkondisian dari observasi ke prediksi"]

    %% Cabang 2
    B2 --> B2_1["<b>Asumsi Independensi Naïf</b><br/>- Fitur saling bebas bersyarat jika kelas Y diketahui<br/>- P(X1..Xd|Y) = produk perkalian P(Xi|Y)<br/>- Pangkas parameter dari O(2^d) ke O(d)"]
    B2 --> B2_2["<b>Aturan Keputusan MAP</b><br/>- Pilih argmax dari P(Y) × Π P(Xi|Y)<br/>- Normalizer P(X) dieliminasi karena invarian<br/>- Urutan variabel komutatif: tidak ubah hasil"]

    %% Cabang 3
    B3 --> B3_1["<b>Zero-Frequency Problem</b><br/>- Nilai fitur baru hasilkan likelihood nol mutlak<br/>- Perkalian berantai hapus seluruh bukti relevan<br/>- Sebabkan anomali keputusan salah fatal"]
    B3 --> B3_2["<b>Koreksi Laplace Smoothing</b><br/>- Berikan pseudocount aditif α pada tiap sel kata<br/>- P(w|c) = (count + α) / (Total + α|V|)<br/>- Menjaga hukum total probabilitas bernilai 1"]

    %% Cabang 4
    B4 --> B4_1["<b>Klasifikasi Data Tabular</b><br/>- Kasus Play Golf: 14 observasi, 4 fitur cuaca<br/>- Tabel frekuensi diubah ke matriks likelihood<br/>- Normalisasi skor posterior untuk probabilitas sejati"]
    B4 --> B4_2["<b>Pemfilteran Spam Email</b><br/>- Representasi Bag-of-Words abaikan sintaks teks<br/>- Kosakata vokabuler V memetakan token kata kunci<br/>- Komparasi skor likelihood Spam vs Ham"]

    %% Cabang 5
    B5 --> B5_1["<b>Bernoulli vs Multinomial</b><br/>- Bernoulli: representasi biner ada/tidaknya kata<br/>- Multinomial: representasi cacah frekuensi kemunculan<br/>- Standar industri pemrosesan dokumen teks"]
    B5 --> B5_2["<b>Gaussian Naïve Bayes</b><br/>- Khusus fitur numerik kontinu riil<br/>- Estimasi mean μ dan varians σ² per kelas<br/>- Evaluasi via Probability Density Function (PDF)"]

    %% Cabang 6
    B6 --> B6_1["<b>Mitigasi Log-Likelihood</b><br/>- Multiplikasi desimal kecil picu arithmetic underflow<br/>- Transformasi ruang log ubah kali jadi tambah<br/>- Stabil pada dimensi fitur masif ribuan kata"]
    B6 --> B6_2["<b>Evaluasi & Karakteristik</b><br/>- Skalabilitas O(N·d), inferensi instan O(d)<br/>- Kalibrasi probabilitas buruk akibat korelasi fitur<br/>- Optimasi via threshold tuning & Precision-Recall"]
```

> [!navigasi] Navigasi Dokumen
> ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ [[P11_Jaringan_Bayesian|Pertemuan Selanjutnya: P11 Jaringan Bayesian]]
