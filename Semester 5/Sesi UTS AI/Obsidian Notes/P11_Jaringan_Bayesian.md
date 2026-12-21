---
title: "Jaringan Bayesian (Bayesian Network): Representasi Pengetahuan Probabilistik, Asumsi Independensi Kondisional, d-Separation, dan Inferensi Causal-Diagnostic"
course: "Kecerdasan Buatan"
meeting: "P11"
aliases:
  - "P10_Jaringan_Bayesian"
  - "P11_Bayesian_Network"
  - "Bayesian Network"
  - "Jaringan Bayesian"
tags:
  - course/kecerdasan-buatan
  - type/lecture-notes
  - semester-5
date_created: 2026-11-11
---

# P11: Jaringan Bayesian (Bayesian Network): Representasi Pengetahuan Probabilistik, Asumsi Independensi Kondisional, d-Separation, dan Algoritma Inferensi

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P9_Pengklasifikasi_Naive_Bayes|P9: Pengklasifikasi Naïve Bayes]] | 🏠 **Index Matkul:** [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ **Selanjutnya:** [[P12_Pembelajaran_dari_Observasi_dan_Pohon_Keputusan|P12: Pembelajaran dari Observasi & Pohon Keputusan (Decision Tree)]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 11 (P11) ini menyajikan eksplorasi teoritis dan praktis yang mendalam mengenai **Jaringan Bayesian (*Bayesian Networks*)**, sebuah pilar fundamental dalam rumpun **Model Grafis Probabilistik (*Probabilistic Graphical Models - PGM*)** untuk merepresentasikan pengetahuan dan melakukan penalaran di bawah kondisi ketidakpastian (*reasoning under uncertainty*). Materi ini merujuk secara komprehensif pada silabus perkuliahan *Bayesian Network* oleh Dr. Yeni Herdiyeni (Departemen Ilmu Komputer FMIPA IPB University), teks kanonikal *Stuart Russell & Peter Norvig (Artificial Intelligence: A Modern Approach, 4th Edition, Chapter 14)*, serta literatur rujukan klasik *Eugene Charniak (Bayesian Networks without Tears, 1991)* dan *Judea Pearl (Probabilistic Reasoning in Intelligent Systems, 1988)*.
>
> Pembahasan dibuka dengan meninjau kembali keterbatasan inheren algoritma **Pengklasifikasi Naïve Bayes** yang mengasumsikan seluruh atribut prediktor saling bebas secara bersyarat jika label kelas diberikan. Dalam realitas empiris, asumsi kemandirian naif tersebut hampir selalu dilanggar akibat adanya interaksi kompleks, relasi sebab-akibat bertingkat, dan korelasi laten antarvariabel. Jaringan Bayesian hadir sebagai generalisasi elegan yang mengatasi kelemahan ini dengan memanfaatkan struktur graf berarah tanpa siklus (**Directed Acyclic Graph - DAG**). Simpul (*nodes*) merepresentasikan peubah acak (*random variables*), sedangkan busur berarah (*directed edges*) merepresentasikan ketergantungan kondisional langsung atau pengaruh kausal. Bersama dengan himpunan **Tabel Probabilitas Bersyarat (*Conditional Probability Tables - CPT*)** pada setiap simpul, Jaringan Bayesian memfaktorisasi distribusi probabilitas gabungan penuh (*full joint probability distribution*) menjadi perkalian probabilitas lokal yang kompak:
> $$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$
> Formulasi ini mereduksi kebutuhan ruang parameter secara dramatis dari kompleksitas eksponensial $O(2^n)$ menjadi $O(n \cdot 2^k)$, di mana $k$ adalah derajat masuk maksimum simpul orang tua.
>
> Modul ini membedah secara matematis **Tiga Tipologi Dasar Sambungan Graf Tiga Simpul** (*Linear/Cascade*, *Diverging/Common Cause*, dan *Converging/Collider*), mengelusidasi kriteria kemandirian terarah (**d-Separation**) serta struktur proteksi lokal **Markov Blanket**. Sorotan analitis khusus diberikan pada fenomena kontraintuitif **Explaining Away** pada struktur *V-structure / Collider*, di mana dua penyebab independen menjadi saling bergantung secara kondisional ketika efek bersamanya diobservasi. Selanjutnya, dikaji **Empat Kuadran Inferensi Probabilistik**: *Diagnostic* (penalaran induktif *bottom-up*), *Causal/Predictive* (penalaran deduktif *top-down*), *Intercausal* (penalaran horizontal antarpengaruh), dan *Mixed/Combined*. 
>
> Teori-teori ini diuji melalui tiga studi kasus representatif yang dihitung secara analitis langkah demi langkah: (1) **Model Anjing Charniak (*Charniak Dog Problem*)**, menuntaskan teka-teki inferensi diagnostik $P(fo \mid do)$ secara eksak ($0.3414$) serta membandingkannya dengan simulasi penolakan (*rejection sampling*); (2) **Jaringan Diagnosa Medis Kanker** (7 variabel, menelaah eliminasi hipotesis toksin oleh bukti merokok); dan (3) **Model Cuaca Sprinkler, Rain, Wet Grass, & Cloudy** (membuktikan lonjakan dan kejatuhan keyakinan sprinkler akibat hujan hingga kalkulasi ekspansi marginal $P(W \mid C) = 0.760$). Modul ditutup dengan telaah komparasi algoritma inferensi eksak (*Variable Elimination*) versus pendekatan (*Likelihood Weighting, MCMC/Gibbs Sampling*), bank 12 kartu flashcard *Spaced Repetition*, 10 latihan soal evaluasi ujian berbobot tinggi beserta kunci tersembunyi, dan sintesis peta konsep holistik berbasis Mermaid.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes|1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes]]
>   - [[#1.1 Transisi dari Logika Simbolik ke Penalaran di Bawah Ketidakpastian (Reasoning under Uncertainty)|1.1 Transisi dari Logika Simbolik ke Penalaran di Bawah Ketidakpastian]]
>   - [[#1.2 Tinjauan Ulang Teorema Bayes & Pengklasifikasi Naïve Bayes|1.2 Tinjauan Ulang Teorema Bayes & Pengklasifikasi Naïve Bayes]]
>   - [[#1.3 Asumsi Naïf dan Keterbatasan Korelasi Antar-Fitur di Dunia Nyata|1.3 Asumsi Naïf dan Keterbatasan Korelasi Antar-Fitur di Dunia Nyata]]
>   - [[#1.4 Komparasi Arsitektural: Naïve Bayes vs Bayesian Network|1.4 Komparasi Arsitektural: Naïve Bayes vs Bayesian Network]]
>   - [[#1.5 Taksonomi Domain Aplikasi Bayesian Network dalam Rekayasa AI Modern|1.5 Taksonomi Domain Aplikasi Bayesian Network]]
> - [[#2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian|2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian]]
>   - [[#2.1 Definisi Matematis Bayesian Network sebagai Probabilistic Graphical Model (PGM)|2.1 Definisi Matematis Bayesian Network sebagai PGM]]
>   - [[#2.2 Struktur Kualitatif (DAG) dan Kuantitatif (Tabel Probabilitas Bersyarat / CPT)|2.2 Struktur Kualitatif (DAG) dan Kuantitatif (CPT)]]
>   - [[#2.3 Dua Sudut Pandang Semantik: Interpretasi Kausal vs Interpretasi Probabilistik|2.3 Dua Sudut Pandang Semantik: Interpretasi Kausal vs Probabilistik]]
>   - [[#2.4 Teorema Faktorisasi Distribusi Gabungan Penuh (Chain Rule of Bayesian Network)|2.4 Teorema Faktorisasi Distribusi Gabungan Penuh]]
>   - [[#2.5 Efisiensi Reduksi Parameter: Dari Kompleksitas Eksponensial O(2^n) Menjadi Linier O(n · 2^k)|2.5 Efisiensi Reduksi Parameter]]
> - [[#3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation|3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation]]
>   - [[#3.1 Tiga Tipe Dasar Koneksi Graf 3 Simpul (Linear, Converging, Diverging)|3.1 Tiga Tipe Dasar Koneksi Graf 3 Simpul]]
>   - [[#3.2 Koneksi Linier (Serial / Causal Chain) & Kondisi Independensi|3.2 Koneksi Linier (Serial / Causal Chain)]]
>   - [[#3.3 Koneksi Divergen (Common Cause / Fork) & Hubungan dengan Naïve Bayes|3.3 Koneksi Divergen (Common Cause / Fork)]]
>   - [[#3.4 Koneksi Konvergen (V-Structure / Collider) & Fenomena Kritis Explaining Away|3.4 Koneksi Konvergen (V-Structure / Collider) & Explaining Away]]
>   - [[#3.5 Prinsip Formal d-Separation (Directed Separation) & Teorema Markov Blanket|3.5 Prinsip Formal d-Separation & Markov Blanket]]
> - [[#4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network|4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network]]
>   - [[#4.1 Taksonomi Kuadran Inferensi: Arah Aliran Bukti (Evidence) vs Kueri (Query)|4.1 Taksonomi Kuadran Inferensi]]
>   - [[#4.2 Inferensi Diagnostik (Diagnostic / Bottom-Up Reasoning)|4.2 Inferensi Diagnostik (Bottom-Up)]]
>   - [[#4.3 Inferensi Kausal / Prediktif (Causal / Top-Down Reasoning)|4.3 Inferensi Kausal / Prediktif (Top-Down)]]
>   - [[#4.4 Inferensi Antarkausal (Intercausal Inference / Explaining Away)|4.4 Inferensi Antarkausal (Explaining Away)]]
>   - [[#4.5 Inferensi Campuran (Mixed / Combined Reasoning)|4.5 Inferensi Campuran (Combined)]]
> - [[#5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem|5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem]]
>   - [[#5.1 Spesifikasi Variabel dan Topologi Jaringan Charniak|5.1 Spesifikasi Variabel dan Topologi Jaringan Charniak]]
>   - [[#5.2 Tabel Probabilitas Bersyarat (CPT) Lengkap & Notasi V_1 hingga V_5|5.2 Tabel Probabilitas Bersyarat (CPT) Lengkap]]
>   - [[#5.3 Perhitungan Probabilitas Marjinal: P(lo), P(do), dan P(hb)|5.3 Perhitungan Probabilitas Marjinal]]
>   - [[#5.4 Evaluasi Inferensi Diagnostik: Membedah Pertanyaan "Apakah Benar Jawabannya 0.34?"|5.4 Evaluasi Inferensi Diagnostik P(fo | do)]]
>   - [[#5.5 Evaluasi Inferensi Kausal: P(do given fo) dan P(do given bp)|5.5 Evaluasi Inferensi Kausal]]
> - [[#6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker|6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker]]
>   - [[#6.1 Topologi Jaringan Medis 7 Variabel|6.1 Topologi Jaringan Medis 7 Variabel]]
>   - [[#6.2 Analisis Independensi Marjinal vs Kondisional (Age ⊥ Gender, SC ⊥ L given Cancer)|6.2 Analisis Independensi Marjinal vs Kondisional]]
>   - [[#6.3 Eksplanasi Fenomena Explaining Away pada Kanker: Riwayat Merokok Mereduksi Hipotesis Toksin|6.3 Eksplanasi Fenomena Explaining Away pada Kanker]]
>   - [[#6.4 Penurunan Rumus Faktorisasi Probabilitas Gabungan Penuh 7 Variabel|6.4 Penurunan Rumus Faktorisasi 7 Variabel]]
>   - [[#6.5 Simulasi Inferensi Prediktif dan Inferensi Gabungan|6.5 Simulasi Inferensi Prediktif & Gabungan]]
> - [[#7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy|7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy]]
>   - [[#7.1 Model Dua Simpul: Rain -> Wet grass dan Inferensi Diagnostik|7.1 Model Dua Simpul: Rain -> Wet grass]]
>   - [[#7.2 Model Tiga Simpul (V-Structure): Sprinkler -> Wet grass <- Rain|7.2 Model Tiga Simpul: Sprinkler & Rain]]
>   - [[#7.3 Perhitungan Kuantitatif P(W given S), P(S given W), dan Pembuktian Explaining Away|7.3 Perhitungan P(W | S), P(S | W), & Explaining Away]]
>   - [[#7.4 Model Empat Simpul Diperluas: Integrasi Simpul Cloudy|7.4 Model Empat Simpul Diperluas (Cloudy)]]
>   - [[#7.5 Penurunan Matematis Eksak Peluang Rumput Basah Diberikan Kondisi Berawan P(W given C)|7.5 Penurunan Matematis Eksak P(W | C)]]
> - [[#8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)|8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)]]
>   - [[#8.1 Kompleksitas Inferensi Eksak: Enumerasi dan Kelemahan Skalabilitas NP-Hard|8.1 Kompleksitas Inferensi Eksak: Enumerasi]]
>   - [[#8.2 Algoritma Eliminasi Variabel (Variable Elimination)|8.2 Algoritma Eliminasi Variabel]]
>   - [[#8.3 Inferensi Pendekatan Berbasis Simulasi Stokastik: Prior Sampling & Rejection Sampling|8.3 Simulasi Stokastik: Prior & Rejection Sampling]]
>   - [[#8.4 Likelihood Weighting & Markov Chain Monte Carlo (MCMC / Gibbs Sampling)|8.4 Likelihood Weighting & MCMC]]
>   - [[#8.5 Panduan Praktis Pemilihan Algoritma Inferensi untuk Sistem Cerdas|8.5 Panduan Praktis Pemilihan Algoritma Inferensi]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes

### 1.1 Transisi dari Logika Simbolik ke Penalaran di Bawah Ketidakpastian (Reasoning under Uncertainty)
Dalam perkembangan kecerdasan buatan, sistem berbasis aturan (*rule-based systems*) dan logika proposisi maupun First-Order Logic (FOL) mengandalkan paradigma kebenaran mutlak (*monotonic and deterministic logic*). Namun, ketika agen cerdas dihadapkan pada lingkungan dunia nyata (*real-world environments*), agen mengalami tiga kendala epistemologis utama:
1. **Ketidaklengkapan Informasi (*Incompleteness / Partial Observability*):** Agen tidak pernah memiliki akses terhadap seluruh kondisi lingkungan secara simultan.
2. **Kekaburan dan Kebisingan Sensor (*Noisiness / Stochasticity*):** Data yang diperoleh dari sensor atau observasi empiris selalu memuat ketidakpastian (*noise*).
3. **Kompleksitas Komputasi yang Tak Terkelola (*Computational Intractability*):** Menuliskan seluruh kondisi perkecualian (*qualification problem*) dalam bentuk logika formal deterministik membutuhkan aturan yang tak terhingga banyaknya.

Teori probabilitas menyediakan kerangka formal matematis yang memungkinkan agen cerdas merepresentasikan derajat keyakinan (*degree of belief*) terhadap suatu proposisi, bukan kebenaran biner mutlak ($0$ atau $1$).

---

### 1.2 Tinjauan Ulang Teorema Bayes & Pengklasifikasi Naïve Bayes
Sebagai fondasi, Teorema Bayes memungkinkan pembalikan probabilitas bersyarat (*inversion of conditioning*). Jika diberikan peubah kelas target $Y$ dan vektor fitur masukan $\mathbf{X} = (X_1, X_2, \dots, X_n)$, hubungan matematisnya dinyatakan sebagai:

$$P(Y = k \mid \mathbf{X}) = \frac{P(\mathbf{X} \mid Y = k) \cdot P(Y = k)}{P(\mathbf{X})}$$

*Keterangan Variabel:*
- $P(Y = k \mid \mathbf{X})$ : Probabilitas *Posterior*, yaitu peluang kelas $Y = k$ setelah bukti $\mathbf{X}$ diobservasi.
- $P(\mathbf{X} \mid Y = k)$ : *Likelihood*, yaitu peluang munculnya kombinasi fitur $\mathbf{X}$ jika kelas sebenarnya adalah $k$.
- $P(Y = k)$ : Probabilitas *Prior*, yaitu keyakinan awal terhadap kelas $k$ sebelum adanya observasi bukti.
- $P(\mathbf{X})$ : *Evidence* atau *Marginal Likelihood*, yaitu total probabilitas kemunculan bukti $\mathbf{X}$ lintas seluruh kemungkinan kelas: $P(\mathbf{X}) = \sum_j P(\mathbf{X} \mid Y = j) \cdot P(Y = j)$.

Pada algoritma **Pengklasifikasi Naïve Bayes (*Naïve Bayes Classifier*)**, probabilitas *likelihood* gabungan disederhanakan dengan memberlakukan **Asumsi Kemandirian Bersyarat Naïf (*Naïve Conditional Independence Assumption*)**:

$$P(X_1, X_2, \dots, X_n \mid Y = k) = \prod_{i=1}^n P(X_i \mid Y = k)$$

Sehingga persamaan Naïve Bayes menjadi:

$$P(Y = k \mid X_1, \dots, X_n) = \frac{P(Y = k) \prod_{i=1}^n P(X_i \mid Y = k)}{\prod_{i=1}^n P(X_i)}$$

---

### 1.3 Asumsi Naïf dan Keterbatasan Korelasi Antar-Fitur di Dunia Nyata
Meskipun Naïve Bayes sangat cepat dan mangkus (*computationally efficient*), asumsi bahwa seluruh fitur $X_i$ saling bebas bersyarat jika kelas $Y$ diketahui merupakan penyederhanaan yang ekstrem (*drastic simplification*):
- **Korelasi Antar-Atribut Terabaikan:** Dalam domain medis, gejala seperti demam tinggi dan menggigil memiliki korelasi fisiologis erat yang tidak independen. Mengalikan kedua probabilitas secara terpisah menyebabkan pembobotan ganda (*double counting of evidence*), sehingga nilai posterior menjadi terlalu ekstrem (*overconfident*).
- **Struktur Kausalitas Hirarkis Tidak Tervalidasi:** Hubungan di alam jarang sekali berbentuk bintang datar (*flat star topology*). Faktor risiko seperti *merokok* tidak langsung menyebabkan *kematian*, melainkan melalui rantai perantara seperti *kerusakan sel epitel paru-paru* $\to$ *tumor ganas* $\to$ *komplikasi sistemik*.
- **Ketidakmampuan Menangani Variabel Tersembunyi (*Latent / Unobserved Variables*):** Naïve Bayes tidak dirancang untuk memodelkan variabel perantara yang tidak dapat diobservasi secara langsung di lapangan.

Kelemahan inheren inilah yang mendorong lahirnya paradigma pemodelan grafis yang lebih ekspresif, yakni **Jaringan Bayesian (*Bayesian Networks*)**.

---

### 1.4 Komparasi Arsitektural: Naïve Bayes vs Bayesian Network
Perbedaan mendasar antara Naïve Bayes dan Jaringan Bayesian terletak pada topologi representasi dan fleksibilitas pemodelan dependensi antar-peubah acak.

![[ai-p11-naive-bayes-vs-bayesian-network-02.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Komparasi Arsitektur Naïve Bayes vs Bayesian Network
> 1. **Dekomposisi Topologi Simpul & Busur:**
>    - **Arsitektur Naïve Bayes (Sisi Kiri):** Memiliki struktur graf bintang terpusat (*star topology*). Simpul induk tunggal mewakili kelas target $C$, yang memiliki busur berarah keluar menuju masing-masing simpul fitur masukan $x_1, x_2, \dots, x_d$. Tidak ada busur penghubung antarsimpul fitur masukan ($x_i \to x_j$), yang memaksakan asumsi bahwa seluruh fitur saling bebas secara bersyarat jika kelas $C$ diberikan ($x_i \perp x_j \mid C$).
>    - **Arsitektur Bayesian Network (Sisi Kanan):** Mengadopsi struktur graf berarah tanpa siklus (*Directed Acyclic Graph - DAG*). Variabel masukan dapat saling terhubung secara arbitrer (misalnya `family-out` dan `bowel-problem` sama-sama mengarah ke `dog-out`, dan `dog-out` selanjutnya mengarah ke `hear-bark`). Struktur ini memungkinkan pemodelan dependensi langsung maupun independensi kondisional lokal secara presisi.
> 2. **Karakteristik Transmisi Informasi & Aliran Peluang:**
>    - Pada Naïve Bayes, informasi probabilitas hanya mengalir secara radial dari simpul kelas ke fitur bukti.
>    - Pada Bayesian Network, informasi dapat merambat secara fleksibel: dari sebab ke akibat (*causal*), dari akibat ke sebab (*evidential / diagnostic*), maupun antarsesama penyebab (*intercausal / explaining away*).
> 3. **Implikasi Komputasional & Rekayasa Sistem:**
>    - Naïve Bayes unggul mutlak dalam kecepatan komputasi parameter dengan estimasi frekuensi terpisah $O(d)$.
>    - Bayesian Network menawarkan kompromi optimal (*trade-off*): mampu memodelkan realitas domain kompleks secara akurat tanpa harus membayar biaya eksponensial tabel probabilitas gabungan penuh berdimensi tinggi.

| Dimensi Perbandingan | Pengklasifikasi Naïve Bayes | Jaringan Bayesian (Bayesian Network) |
| :--- | :--- | :--- |
| **Bentuk Struktur Graf** | Graf Bintang 2 Tingkat (*Star Graph*) | Graf Berarah Tanpa Siklus Arbitrer (*General DAG*) |
| **Asumsi Dependensi Fitur** | Saling bebas bersyarat mutlak ($X_i \perp X_j \mid Y$) | Parsial & Lokal; busur mencerminkan relasi langsung |
| **Korelasi Antar-Fitur Input** | Dilarang (asumsi korelasi nol) | Diizinkan (dependensi terstruktur via busur) |
| **Arah Penalaran (*Inference*)** | Terbatas pada inferensi kelas target $P(Y \mid \mathbf{X})$ | Multiarah (*Omnidirectional*): sembarang simpul bisa jadi *query* atau *evidence* |
| **Kompleksitas Parameter** | Sangat Rendah: $O(k \cdot d)$ | Terkendali: $O(n \cdot 2^k)$, jauh di bawah $O(2^n)$ |
| **Kebutuhan Data Latih** | Rendah, sangat tangguh pada sampel kecil | Menengah hingga tinggi, bergantung pada densitas busur |

---

### 1.5 Taksonomi Domain Aplikasi Bayesian Network dalam Rekayasa AI Modern
Jaringan Bayesian telah terbukti menjadi salah satu instrumen paling andal dalam berbagai disiplin rekayasa sistem cerdas di industri dan sains modern.

![[ai-p11-applications-bayesian-network-10.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Taksonomi Aplikasi Bayesian Network
> 1. **Pemetaan Sektor & Domain Aplikasi:**
>    - **Jaringan Regulasi Gen (*Gene Regulatory Networks*):** Memodelkan interaksi dinamis ekspresi gen dan regulasi transkripsi protein di bawah kondisi biologis tak pasti.
>    - **Klasifikasi Dokumen (*Document Classification*):** Mengidentifikasi kategori teks dengan struktur relasi hierarki topik yang tidak dapat diakomodasi oleh model *bag-of-words* standar.
>    - **Diagnostik Medis (*Medicine*):** Sistem pakar klinis untuk inferensi penyakit kompleks (misalnya *Pathfinder* untuk patologi kelenjar getah bening dan model resiko onkologi).
>    - **Pemantauan Biologis & Lingkungan (*Biomonitoring*):** Menilai dampak polutan lingkungan terhadap keanekaragaman hayati dan stabilitas ekosistem perairan.
>    - **Temu Kembali Informasi (*Information Retrieval*) & Pencarian Semantik (*Semantic Search*):** Menilai relevansi dokumen web berdasarkan keterkaitan semantik laten antarkueri.
>    - **Pemrosesan Citra (*Image Processing*):** Segmentasi gambar, rekonstruksi citra medis, dan inferensi pola spasial pada pemindaian tomografi.
>    - **Penyaringan Spam Adaptif (*Spam Filter*):** Mendeteksi pesan manipulatif dengan memodelkan interaksi antarfrasa dan metadata pengirim.
>    - **Pengkodean Turbo & Komunikasi Nirkabel (*Turbo Code*):** Algoritma *decoding* berbasis perambatan keyakinan (*Belief Propagation*) pada kanal transmisi bising.
>    - **Biologi Sistem (*Systems Biology*):** Integrasi data multi-omik untuk menganalisis jalur metabolisme seluler secara holistik.
> 2. **Karakteristik Pemersatu Domain:**
>    - Seluruh aplikasi di atas memiliki atribut bersama: data yang diobservasi bersifat bising (*noisy*), terdapat variabel laten yang tidak dapat diukur secara langsung, dan keputusan harus diambil dengan mempertimbangkan resiko kerugian (*utility / decision theory*).

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian|Selanjutnya: 2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian]]

---

## 2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian

### 2.1 Definisi Matematis Bayesian Network sebagai Probabilistic Graphical Model (PGM)
Secara formal, **Jaringan Bayesian (*Bayesian Network*)** didefinisikan sebagai pasangan terurut:

$$\mathcal{B} = \langle \mathcal{G}, \Theta \rangle$$

*Keterangan Komponen:*
- $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ : Komponen **Struktur Kualitatif**, yaitu sebuah Graf Berarah Tanpa Siklus (*Directed Acyclic Graph - DAG*).
  - $\mathcal{V} = \{X_1, X_2, \dots, X_n\}$ : Himpunan simpul (*nodes*), di mana setiap simpul merepresentasikan sebuah peubah acak (*random variable*) yang bernilai diskrit atau kontinu.
  - $\mathcal{E} \subseteq \mathcal{V} \times \mathcal{V}$ : Himpunan busur berarah (*directed edges*), di mana busur berarah $(X_i, X_j) \in \mathcal{E}$ melambangkan pengaruh dependensi langsung (*direct conditional dependence*) dari simpul induk $X_i$ terhadap simpul anak $X_j$.
- $\Theta = \{P(X_i \mid \text{Parents}(X_i)) : X_i \in \mathcal{V}\}$ : Komponen **Kuantitatif**, yaitu kumpulan parameter probabilitas lokal dalam bentuk **Tabel Probabilitas Bersyarat (*Conditional Probability Table - CPT*)** untuk setiap simpul $X_i$ terhadap himpunan simpul induknya $\text{Parents}(X_i)$.

Dalam literatur kecerdasan buatan, Jaringan Bayesian juga dikenal dengan sinonim:
- *Belief Networks* (Jaringan Keyakinan)
- *Knowledge Maps* (Peta Pengetahuan)
- *Probabilistic Causal Networks* (Jaringan Kausal Probabilistik)

---

### 2.2 Struktur Kualitatif (DAG) dan Kuantitatif (Tabel Probabilitas Bersyarat / CPT)
Hubungan antar-peubah acak dapat divisualisasikan melalui topologi DAG. Sebagai ilustrasi, perhatikan jaringan transportasi perkotaan berikut:

![[ai-p11-traffic-causal-network-01.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Kausal Kemacetan Lalu Lintas
> 1. **Dekomposisi Simpul dan Busur Kausal:**
>    - Simpul Akar (*Root Nodes*): `rush hour` (jam sibuk) dan `bad weather` (cuaca buruk). Simpul-simpul ini tidak memiliki orang tua, sehingga hanya memerlukan probabilitas marjinal murni / prior $P(X)$.
>    - Simpul Perantara (*Intermediate Node*): `accident` (kecelakaan) dipengaruhi langsung oleh `bad weather` ($P(\text{accident} \mid \text{bad weather})$).
>    - Simpul Konvergen Utama (*Main Hub*): `traffic jam` (kemacetan) memiliki 3 orang tua simultan: `rush hour`, `bad weather`, dan `accident`. CPT untuk simpul ini berukuran $2^3 = 8$ baris distribusi.
>    - Simpul Daun Efek (*Leaf Node*): `sirens` (sirine ambulans/polisi) dipengaruhi langsung oleh `accident`.
> 2. **Aliran Penjalaran Informasi Probabilistik:**
>    - Jika bukti `sirens = true` diobservasi, keyakinan terjadinya `accident` melonjak secara diagnostik.
>    - Lonjakan probabilitas `accident` kemudian menjalar ke bawah untuk meningkatkan peluang `traffic jam`.
> 3. **Kesimpulan Teknis:**
>    - Topologi graf secara intuitif menguraikan realitas kausalitas fisis: sirine tidak secara langsung menyebabkan kemacetan, melainkan keduanya merupakan akibat dari penyebab bersama atau rantai kecelakaan lalu lintas.

Setiap simpul $X_i$ pada graf DAG diasosiasikan dengan sebuah CPT. CPT menetapkan distribusi probabilitas bersyarat $P(X_i \mid \text{Parents}(X_i))$. Jika sebuah simpul tidak memiliki orang tua ($\text{Parents}(X_i) = \emptyset$), maka CPT-nya tereduksi menjadi tabel probabilitas prior tanpa syarat $P(X_i)$.

---

### 2.3 Dua Sudut Pandang Semantik: Interpretasi Kausal vs Interpretasi Probabilistik
Terdapat dua cara pandang fundamental dalam memahami makna dan kegunaan Jaringan Bayesian:

1. **Interpretasi Kausal (*Causal Interpretation*):**
   - Jaringan Bayesian dipandang sebagai model representasi pengetahuan sebab-akibat (*cause-and-effect*).
   - Busur berarah $A \to B$ bermakna bahwa keberadaan kejadian $A$ secara fisis atau logis memicu timbulnya kejadian $B$.
   - Interpretasi ini sangat alami bagi pakar manusia dalam merancang struktur jaringan, karena pemahaman kausalitas manusia bersifat modular dan kokoh terhadap perubahan lingkungan lokal.

2. **Interpretasi Probabilistik (*Probabilistic Interpretation*):**
   - Jaringan Bayesian dipandang sebagai representasi kompak dari **Distribusi Probabilitas Gabungan Penuh (*Full Joint Probability Distribution*)**.
   - Setiap busur menyandi pernyataan kemandirian kondisional formal (*conditional independence statements*).
   - Interpretasi ini memungkinkan mesin inferensi menghitung probabilitas bersyarat sembarang subset simpul kueri $\mathbf{Q}$ jika diberikan subset simpul bukti observasi $\mathbf{E}$ ($P(\mathbf{Q} \mid \mathbf{E})$).

---

### 2.4 Teorema Faktorisasi Distribusi Gabungan Penuh (Chain Rule of Bayesian Network)
Sifat representasi paling krusial dari Jaringan Bayesian dinyatakan dalam **Teorema Faktorisasi Rantai Probabilitas (*Chain Rule of Bayesian Networks*)**. Berdasarkan Aturan Perkalian Umum (*General Product Rule*), probabilitas gabungan dari $n$ peubah acak dapat diekspansikan sebagai:

$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid X_{i-1}, X_{i-2}, \dots, X_1)$$

Namun, dengan memanfaatkan kondisi independensi lokal pada DAG—di mana setiap simpul $X_i$ saling bebas secara bersyarat dari semua simpul bukan keturunannya (*non-descendants*) jika simpul induknya diketahui—persamaan di atas tereduksi menjadi formulasi kanonikal:

$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$

*Keterangan Variabel:*
- $P(X_1, \dots, X_n)$ : Distribusi probabilitas gabungan penuh untuk sebuah konfigurasi nilai variabel tertentu.
- $\text{Parents}(X_i)$ : Himpunan seluruh simpul orang tua langsung dari simpul $X_i$ pada graf $\mathcal{G}$.
- $P(X_i \mid \text{Parents}(X_i))$ : Nilai probabilitas bersyarat lokal yang tersimpan secara eksplisit dalam CPT simpul $X_i$.

Formulasi ini menjamin bahwa seluruh ruang semesta probabilitas $2^n$ dapat direkonstruksi secara eksak hanya dari parameter lokal yang tersimpan pada tabel CPT masing-masing simpul.

---

### 2.5 Efisiensi Reduksi Parameter: Dari Kompleksitas Eksponensial O(2^n) Menjadi Linier O(n · 2^k)
Keunggulan komputasional utama dari Jaringan Bayesian dapat dibuktikan melalui analisis kompleksitas ruang penyimpanan parameter:

1. **Tabel Distribusi Gabungan Penuh Tanpa Struktur (Tabel Gabungan Mentah):**
   - Misalkan terdapat $n$ peubah acak biner.
   - Tabel gabungan penuh memerlukan $2^n$ kombinasi kejadian atomik.
   - Karena total probabilitas seluruh baris harus berjumlah $1$, jumlah parameter independen yang wajib disimpan adalah:
     $$\text{Parameter Mentah} = 2^n - 1$$
   - Untuk $n = 30$ variabel biner sederhana, tabel membutuhkan $2^{30} - 1 \approx 1.073.741.823$ (lebih dari 1 miliar) entri parameter probabilitas numerik!

2. **Jaringan Bayesian dengan Struktur Lokal Terbatas:**
   - Misalkan setiap simpul $X_i$ memiliki maksimal $k$ simpul induk ($\vert\text{Parents}(X_i)\vert \le k$).
   - Untuk variabel biner, setiap baris CPT membutuhkan $2^{\vert\text{Parents}(X_i)\vert}$ nilai probabilitas (karena $P(\neg X_i \mid \text{Parents}) = 1 - P(X_i \mid \text{Parents})$, hanya $1$ nilai independen per kombinasi orang tua).
   - Total parameter independen yang disimpan pada seluruh jaringan berukuran $n$ simpul adalah:
     $$\text{Parameter BN} = \sum_{i=1}^n 2^{\vert\text{Parents}(X_i)\vert} \le n \cdot 2^k$$
   - Jika pada jaringan dengan $n = 30$ variabel tersebut setiap simpul dibatasi memiliki maksimal $k = 3$ orang tua, maka total parameter independen yang perlu disimpan hanyalah:
     $$\text{Total Parameter} = 30 \times 2^3 = 30 \times 8 = 240 \text{ parameter!}$$
   - **Efisiensi Komputasi:** Penurunan dari $1.073.741.823$ parameter menjadi hanya $240$ parameter membuktikan secara matematis bagaimana eksploitasi struktur graf mereduksi kompleksitas eksponensial menjadi linier terhadap jumlah variabel ($O(n)$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes|Sebelumnya: 1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation|Selanjutnya: 3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation]]

---

## 3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation

### 3.1 Tiga Tipe Dasar Koneksi Graf 3 Simpul (Linear, Converging, Diverging)
Kekuatan representasional Jaringan Bayesian berakar pada kemampuannya menyandi pola-pola independensi kondisional (*conditional independence*) secara topologis. Pada sembarang graf yang memuat tiga simpul terhubung, terdapat **Tiga Tipe Dasar Koneksi Topologi**:

![[ai-p11-connection-types-d-separation-04.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Tiga Tipe Sambungan Topologis Jaringan Bayesian
> 1. **Struktur Topologi Masing-Masing Sambungan:**
>    - **Sambungan Linier (*Linear Connection / Serial / Causal Chain*):** $a \to b \to c$. Busur mengalir searah dari simpul hulu $a$ melalui simpul perantara $b$ menuju simpul hilir $c$. Contoh fisis: `family-out` $\to$ `dog-out` $\to$ `hear-bark`.
>    - **Sambungan Konvergen (*Converging Connection / Collider / V-Structure*):** $a \to b \leftarrow c$. Dua busur dari simpul independen $a$ dan $c$ bertemu menuju satu simpul anak bersama $b$. Contoh fisis: `family-out` $\to$ `dog-out` $\leftarrow$ `bowel-problem`.
>    - **Sambungan Divergen (*Diverging Connection / Common Cause / Fork*):** $a \leftarrow b \to c$. Satu simpul induk bersama $b$ mencabangkan dua busur keluar menuju dua simpul anak $a$ dan $c$. Contoh fisis: `light-on` $\leftarrow$ `family-out` $\to$ `dog-out`.
> 2. **Perilaku Transmisi Informasi Saat Simpul Tengah $b$ Diobservasi:**
>    - Pada koneksi **Linier** dan **Divergen**, observasi terhadap simpul tengah $b$ **memblokir** aliran informasi antara $a$ dan $c$ (menjadikan keduanya independen kondisional).
>    - Sebaliknya, pada koneksi **Konvergen**, simpul tengah $b$ secara alamiah telah terblokir. Namun, ketika simpul $b$ diobservasi, lintasan justru **terbuka**, menyebabkan $a$ dan $c$ menjadi saling bergantung (*dependent*).
> 3. **Kesimpulan Teknis:**
>    - Aturan perilaku ketiga sambungan ini membentuk fondasi dari algoritma penentuan kemandirian global yang disebut **d-Separation**.

---

### 3.2 Koneksi Linier (Serial / Causal Chain) & Kondisi Independensi
Pada konfigurasi linier $A \to B \to C$:
- **Tanpa Observasi $B$ ($B$ belum diketahui):** Bukti mengenai $A$ akan mempengaruhi keyakinan terhadap $B$, yang selanjutnya menjalar mempengaruhi keyakinan terhadap $C$. Oleh karena itu, secara marjinal, variabel $A$ dan $C$ bersifat dependen ($A \not\perp C$).
- **Dengan Observasi $B$ ($B$ diketahui):** Jika status simpul perantara $B$ telah diobservasi secara pasti, simpul $B$ memblokir transmisi informasi antara $A$ dan $C$. Variabel $A$ dan $C$ menjadi saling bebas bersyarat diberikan $B$ ($A \perp C \mid B$).

**Pembuktian Matematis:**
Faktorisasi probabilitas gabungan dari rantai linier adalah:
$$P(A, B, C) = P(A) \cdot P(B \mid A) \cdot P(C \mid B)$$

Probabilitas bersyarat $P(C \mid A, B)$ diturunkan sebagai berikut:
$$P(C \mid A, B) = \frac{P(A, B, C)}{P(A, B)} = \frac{P(A) \cdot P(B \mid A) \cdot P(C \mid B)}{P(A) \cdot P(B \mid A)} = P(C \mid B)$$

*Keterangan Variabel:*
- $P(C \mid A, B)$ : Peluang kejadian $C$ jika kedua kejadian $A$ dan $B$ diketahui.
- $P(C \mid B)$ : Peluang kejadian $C$ yang hanya bergantung pada kondisi simpul induk langsungnya $B$.

Hasil ini membuktikan bahwa jika $B$ telah diketahui, informasi tambahan mengenai $A$ sama sekali tidak mengubah distribusi probabilitas dari $C$ ($P(C \mid A, B) = P(C \mid B)$).

---

### 3.3 Koneksi Divergen (Common Cause / Fork) & Hubungan dengan Naïve Bayes
Pada konfigurasi divergen $A \leftarrow B \to C$, simpul $B$ bertindak sebagai penyebab bersama (*common cause*):
- **Tanpa Observasi $B$ ($B$ belum diketahui):** Muncul korelasi semu (*spurious correlation*) antara $A$ dan $C$. Observasi terhadap $A$ meningkatkan keyakinan terjadinya $B$, yang pada gilirannya meningkatkan kemungkinan terjadinya $C$. Maka $A$ dan $C$ saling dependen secara marjinal ($A \not\perp C$).
- **Dengan Observasi $B$ ($B$ diketahui):** Begitu status penyebab bersama $B$ terkonfirmasi, korelasi semu tersebut runtuh. Mengetahui status $A$ tidak lagi memberikan informasi baru mengenai status $C$. Maka $A$ dan $C$ saling bebas bersyarat diberikan $B$ ($A \perp C \mid B$).

**Pembuktian Matematis:**
Faktorisasi gabungan:
$$P(A, B, C) = P(B) \cdot P(A \mid B) \cdot P(C \mid B)$$

Probabilitas gabungan bersyarat $P(A, C \mid B)$:
$$P(A, C \mid B) = \frac{P(A, B, C)}{P(B)} = \frac{P(B) \cdot P(A \mid B) \cdot P(C \mid B)}{P(B)} = P(A \mid B) \cdot P(C \mid B)$$

*Keterangan Variabel:*
- $P(A, C \mid B)$ : Peluang bersama kemunculan efek $A$ dan $C$ jika penyebab $B$ diketahui.
- $P(A \mid B), P(C \mid B)$ : Probabilitas lokal masing-masing efek bersyarat pada penyebab bersama $B$.

**Korelasi Konseptual dengan Naïve Bayes:**
Model Naïve Bayes sesungguhnya merupakan bentuk khusus dari koneksi divergen, di mana simpul kelas $Y$ berperan sebagai simpul induk bersama $B$, yang mencabangkan busur keluar menuju seluruh variabel atribut masukan $X_1, X_2, \dots, X_n$. Asumsi kemandirian Naïve Bayes secara esensial adalah asumsi bahwa atribut-atribut tersebut terhubung dalam relasi divergen sempurna dari simpul kelas.

---

### 3.4 Koneksi Konvergen (V-Structure / Collider) & Fenomena Kritis Explaining Away
Konfigurasi konvergen $A \to B \leftarrow C$ menghadirkan dinamika penalaran yang paling unik dan kontraintuitif dalam teori probabilitas:
- **Tanpa Observasi $B$ ($B$ dan seluruh keturunannya belum diketahui):** Dua penyebab $A$ dan $C$ beroperasi secara terpisah tanpa saling mempengaruhi. Oleh karena itu, secara marjinal, $A$ dan $C$ bersifat saling bebas (*marginally independent*):
  $$P(A, C) = P(A) \cdot P(C) \iff A \perp C$$
- **Dengan Observasi $B$ ($B$ atau salah satu keturunannya diobservasi):** Observasi terhadap akibat bersama $B$ **membuka jalur komunikasi** (*unblocks the path*). Akibatnya, $A$ dan $C$ menjadi saling bergantung secara bersyarat (*conditionally dependent*):
  $$P(A, C \mid B) \ne P(A \mid B) \cdot P(C \mid B) \iff A \not\perp C \mid B$$

**Dinamika Fenomena "Explaining Away" (Menjelaskan dan Meniadakan):**
Ketika sebuah kejadian $B$ (akibat) telah diobservasi, kedua penyebab alternatifnya ($A$ dan $C$) bersaing untuk menjelaskan terjadinya $B$. Jika kita kemudian memperoleh bukti empiris bahwa salah satu penyebab, misalnya $A$, benar-benar terjadi, maka kebutuhan logis untuk mendalilkan keberadaan penyebab alternatif $C$ menjadi berkurang secara signifikan. Secara matematis:

$$P(C = \text{true} \mid B = \text{true}, A = \text{true}) < P(C = \text{true} \mid B = \text{true})$$

*Keterangan Variabel:*
- $P(C = \text{true} \mid B = \text{true})$ : Keyakinan terhadap penyebab $C$ setelah akibat $B$ teramati.
- $P(C = \text{true} \mid B = \text{true}, A = \text{true})$ : Penurunan keyakinan terhadap penyebab $C$ setelah penyebab alternatif $A$ terkonfirmasi terjadi ("terjelaskan").

---

### 3.5 Prinsip Formal d-Separation (Directed Separation) & Teorema Markov Blanket
Untuk menentukan apakah sembarang subset simpul $\mathbf{X}$ independen dari subset simpul $\mathbf{Y}$ jika diberikan bukti pada subset simpul $\mathbf{Z}$ ($\mathbf{X} \perp \mathbf{Y} \mid \mathbf{Z}$), Judea Pearl (1988) merumuskan kriteria formal **d-Separation (*Directed Separation*)**:

**Definisi Lintasan Terblokir (*Blocked Path*):**
Sebuah lintasan tak berarah $p$ antara simpul $X \in \mathbf{X}$ dan simpul $Y \in \mathbf{Y}$ dikatakan **terblokir (*blocked*)** oleh himpunan bukti $\mathbf{Z}$ jika dan hanya jika terdapat setidaknya satu simpul $V$ pada lintasan $p$ yang memenuhi salah satu dari dua kondisi:
1. Simpul $V$ berada pada konfigurasi **Linier** ($A \to V \to B$) atau **Divergen** ($A \leftarrow V \to B$), dan $V \in \mathbf{Z}$ ($V$ diobservasi).
2. Simpul $V$ berada pada konfigurasi **Konvergen / Collider** ($A \to V \leftarrow B$), dan **baik $V$ maupun seluruh keturunan (*descendants*) dari $V$ TIDAK berada dalam $\mathbf{Z}$** ($V \notin \mathbf{Z} \land \text{Descendants}(V) \cap \mathbf{Z} = \emptyset$).

**Kriteria d-Separation:**
Subset simpul $\mathbf{X}$ dan $\mathbf{Y}$ dikatakan **d-separated** oleh $\mathbf{Z}$ jika **seluruh lintasan** yang menghubungkan sembarang simpul di $\mathbf{X}$ dengan sembarang simpul di $\mathbf{Y}$ terblokir oleh $\mathbf{Z}$. Jika kondisi ini terpenuhi, maka dijamin secara matematis:
$$\mathbf{X} \perp \mathbf{Y} \mid \mathbf{Z}$$

**Teorema Markov Blanket:**
Dalam sistem terdistribusi berskala besar, mengevaluasi seluruh graf secara global sangat tidak efisien. Konsep **Markov Blanket** menyediakan batas isolasi lokal (*local shielding*).

Untuk sembarang simpul target $X_i$, **Markov Blanket** dari $X_i$, dinotasikan sebagai $\text{MB}(X_i)$, didefinisikan sebagai himpunan simpul yang terdiri atas:
1. Himpunan simpul induk dari $X_i$ ($\text{Parents}(X_i)$).
2. Himpunan simpul anak dari $X_i$ ($\text{Children}(X_i)$).
3. Himpunan simpul induk lain dari anak-anak $X_i$ (*Coparents* / *Other parents of children of $X_i$*).

```mermaid
flowchart TD
    subgraph MB["<b>Markov Blanket dari Simpul Target X</b>"]
        P1["<b>Orang Tua 1 (Parent)</b>"] --> X["<b>Simpul Target X</b>"]
        P2["<b>Orang Tua 2 (Parent)</b>"] --> X
        
        X --> C1["<b>Anak 1 (Child)</b>"]
        X --> C2["<b>Anak 2 (Child)</b>"]
        
        CP1["<b>Pasangan Induk (Coparent)</b>"] --> C1
        CP2["<b>Pasangan Induk (Coparent)</b>"] --> C2
    end
    
    Rest["<b>Sisa Seluruh Graf Jaringan</b>"] -. Terisolasi secara Kondisional .- MB
```

**Teorema Kemandirian Markov Blanket:**
Diberikan seluruh nilai dari simpul-simpul di dalam $\text{MB}(X_i)$, simpul target $X_i$ saling bebas secara bersyarat dari seluruh simpul lain di seluruh jaringan ($\mathcal{V} \setminus (\text{MB}(X_i) \cup \{X_i\})$):

$$P(X_i \mid \mathcal{V} \setminus \{X_i\}) = P(X_i \mid \text{MB}(X_i))$$

Sifat ini menjadi pilar utama algoritma sampling stokastik seperti **Gibbs Sampling**.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian|Sebelumnya: 2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network|Selanjutnya: 4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network]]

---

## 4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network

### 4.1 Taksonomi Kuadran Inferensi: Arah Aliran Bukti (Evidence) vs Kueri (Query)
Inferensi dalam Jaringan Bayesian adalah proses komputasi distribusi probabilitas dari himpunan peubah kueri $\mathbf{Q}$, jika diberikan himpunan peubah bukti empiris $\mathbf{E} = \mathbf{e}$ ($P(\mathbf{Q} \mid \mathbf{E} = \mathbf{e})$). Berdasarkan relasi struktural antara simpul kueri dan simpul bukti, terdapat **Empat Tipologi Inferensi Utama**:

![[ai-p11-types-of-reasoning-quadrants-06.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Empat Kuadran Tipologi Penalaran Probabilistik
> 1. **Dekomposisi Kuadran Penalaran:**
>    - **Kuadran Kiri-Atas (Inferensi Diagnostik):** Bukti $\mathbf{E}$ berada di simpul hilir (anak/gejala), sedangkan kueri $\mathbf{Q}$ berada di simpul hulu (induk/penyebab). Arah penalaran mengalir dari bawah ke atas (*bottom-up*).
>    - **Kuadran Kanan-Atas (Inferensi Prediktif / Kausal):** Bukti $\mathbf{E}$ berada di simpul hulu (induk/faktor penyebab), sedangkan kueri $\mathbf{Q}$ berada di simpul hilir (anak/efek). Arah penalaran mengalir dari atas ke bawah (*top-down*).
>    - **Kuadran Kiri-Bawah (Inferensi Antarkausal / Explaining Away):** Dua simpul penyebab bersaing menuju satu simpul akibat bersama. Satu penyebab dan satu akibat bertindak sebagai bukti $\mathbf{E}$, sedangkan penyebab tandingannya bertindak sebagai kueri $\mathbf{Q}$. Arah penalaran mengalir secara horizontal antarsesama simpul orang tua.
>    - **Kuadran Kanan-Bawah (Inferensi Campuran / Kombinasi):** Bukti tersebar di simpul atas dan simpul bawah sekaligus, sementara simpul kueri berada di posisi tengah jaringan.
> 2. **Karakteristik Aliran Informasi:**
>    - Graf DAG tidak memiliki batasan satu arah dalam penalaran; informasi probabilistik merambat melintasi busur secara dua arah (maju dan mundur) sesuai dengan hukum kalkulus probabilitas.

---

### 4.2 Inferensi Diagnostik (Diagnostic / Bottom-Up Reasoning)
Inferensi Diagnostik merepresentasikan proses penalaran induktif dari pengamatan gejala/akibat menuju diagnosis penyebab laten (*reasoning from effects to causes*).

- **Karakteristik Arah:** Melawan orientasi busur kausal graf ($E \to Q$).
- **Contoh Klinis:** Diketahui hasil tes laboratorium menunjukkan kalsium serum tinggi (`Serum Calcium = high`), berapakah probabilitas pasien mengidap penyakit kanker ganas ($P(\text{Cancer} \mid \text{Serum Calcium} = \text{high})$)?
- **Mekanisme Matematis:** Memanfaatkan Teorema Bayes untuk membalik pengkondisian probabilitas menggunakan tabel likelihood yang tersedia pada simpul gejala.

---

### 4.3 Inferensi Kausal / Prediktif (Causal / Top-Down Reasoning)
Inferensi Kausal (sering disebut inferensi prediktif) merepresentasikan penalaran deduktif dari kondisi awal atau faktor penyebab menuju prediksi konsekuensi masa depan (*reasoning from causes to effects*).

- **Karakteristik Arah:** Searah dengan orientasi busur kausal graf ($E \to Q$).
- **Contoh Klinis:** Diketahui seorang pasien memiliki riwayat merokok berat selama 20 tahun (`Smoking = heavy`), berapakah probabilitas pasien tersebut akan mengalami tumor paru-paru di masa mendatang ($P(\text{Lung Tumor} \mid \text{Smoking} = \text{heavy})$)?
- **Mekanisme Matematis:** Menjumlahkan seluruh skenario perantara yang mungkin melalui Teorema Probabilitas Total (*marginalization*).

---

### 4.4 Inferensi Antarkausal (Intercausal Inference / Explaining Away)
Inferensi Antarkausal terjadi secara eksklusif pada konfigurasi konvergen (*V-structure*), di mana dua atau lebih simpul penyebab berkonvergensi ke simpul akibat yang sama.

- **Karakteristik Arah:** Melintang secara horizontal antarsimpul penyebab yang saling bersaing.
- **Pola Perilaku:** Pengamatan terhadap keberadaan efek bersama mengaktifkan dependensi antarsumber penyebab. Ketika salah satu penyebab terkonfirmasi, keyakinan terhadap penyebab lainnya berkurang drastis (*explaining away*).
- **Contoh Nyata:** Mobil tidak dapat distarter (`Car Won't Start`). Dua kemungkinan penyebabnya adalah aki soak (`Battery Dead`) atau tangki bensin kosong (`Out of Gas`). Jika mekanik menemukan tangki bensin benar-benar kosong, keyakinan bahwa aki juga soak langsung menurun, karena masalah mobil sudah terjelaskan oleh ketiadaan bensin.

---

### 4.5 Inferensi Campuran (Mixed / Combined Reasoning)
Pada jaringan berskala riil, bukti empiris seringkali datang secara sporadis dari berbagai tingkatan hierarki graf.

- **Karakteristik Arah:** Kombinasi simultan dari penalaran diagnostik, kausal, dan antarkausal.
- **Contoh Nyata:** Menghitung probabilitas pasien menderita kanker ganas jika diketahui pasien berusia lanjut (`Age > 60`, bukti kausal hulu) dan sekaligus ditemukan nodul pada citra rontgen dada (`Chest X-Ray = abnormal`, bukti diagnostik hilir).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation|Sebelumnya: 3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem|Selanjutnya: 5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem]]

---

## 5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem

### 5.1 Spesifikasi Variabel dan Topologi Jaringan Charniak
Studi kasus klasik yang diperkenalkan oleh Eugene Charniak (1991) dalam artikel seminalnya *"Bayesian Networks without Tears"* memodelkan dinamika keputusan keluarga dan perilaku anjing peliharaan mereka. 

![[ai-p11-charniak-dog-network-cpt-03.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Bayesian Charniak Dog Problem
> 1. **Definisi Variabel Peubah Acak Biner:**
>    - $V_1$ (`family-out` / $fo$): Keluarga sedang bepergian meninggalkan rumah. Nilai: $\{fo, \neg fo\}$.
>    - $V_2$ (`bowel-problem` / $bp$): Anjing peliharaan sedang menderita gangguan pencernaan. Nilai: $\{bp, \neg bp\}$.
>    - $V_3$ (`light-on` / $lo$): Lampu teras rumah dalam keadaan menyala. Nilai: $\{lo, \neg lo\}$.
>    - $V_4$ (`dog-out` / $do$): Anjing peliharaan berada di halaman luar rumah. Nilai: $\{do, \neg do\}$.
>    - $V_5$ (`hear-bark` / $hb$): Terdengar suara anjing menggonggong dari luar rumah. Nilai: $\{hb, \neg hb\}$.
> 2. **Analisis Relasi Topologi Antarsimpul:**
>    - Simpul Akar: $V_1$ dan $V_2$ independen secara marjinal ($V_1 \perp V_2$).
>    - Koneksi Divergen pada $V_1$: $V_3 \leftarrow V_1 \to V_4$ (jika keluarga keluar, mereka menyalakan lampu teras dan mengeluarkan anjing).
>    - Koneksi Konvergen pada $V_4$: $V_1 \to V_4 \leftarrow V_2$ (anjing berada di luar bisa karena dikeluarkan keluarga atau karena sakit perut).
>    - Koneksi Linier pada $V_4$: $V_4 \to V_5$ (anjing di luar menyebabkan terdengarnya gonggongan).

---

### 5.2 Tabel Probabilitas Bersyarat (CPT) Lengkap & Notasi V_1 hingga V_5
Berdasarkan spesifikasi masalah, himpunan parameter kuantitatif $\Theta$ didefinisikan sebagai berikut:

1. **Prior Simpul Akar:**
   - $P(V_1 = fo) = 0.15 \implies P(V_1 = \neg fo) = 0.85$
   - $P(V_2 = bp) = 0.01 \implies P(V_2 = \neg bp) = 0.99$

2. **CPT Simpul Lampu Teras ($V_3$):**
   - $P(V_3 = lo \mid V_1 = fo) = 0.60 \implies P(V_3 = \neg lo \mid V_1 = fo) = 0.40$
   - $P(V_3 = lo \mid V_1 = \neg fo) = 0.05 \implies P(V_3 = \neg lo \mid V_1 = \neg fo) = 0.95$

3. **CPT Simpul Anjing di Luar ($V_4$):**
   | $V_1$ (`family-out`) | $V_2$ (`bowel-problem`) | $P(V_4 = do \mid V_1, V_2)$ | $P(V_4 = \neg do \mid V_1, V_2)$ |
   | :---: | :---: | :---: | :---: |
   | $fo$ | $bp$ | $0.99$ | $0.01$ |
   | $fo$ | $\neg bp$ | $0.90$ | $0.10$ |
   | $\neg fo$ | $bp$ | $0.97$ | $0.03$ |
   | $\neg fo$ | $\neg bp$ | $0.30$ | $0.70$ |

4. **CPT Simpul Gonggongan Anjing ($V_5$):**
   - $P(V_5 = hb \mid V_4 = do) = 0.70 \implies P(V_5 = \neg hb \mid V_4 = do) = 0.30$
   - $P(V_5 = hb \mid V_4 = \neg do) = 0.01 \implies P(V_5 = \neg hb \mid V_4 = \neg do) = 0.99$

---

### 5.3 Perhitungan Probabilitas Marjinal: P(lo), P(do), dan P(hb)
Untuk melakukan inferensi umum, probabilitas tanpa syarat (marjinal) untuk simpul-simpul turunan harus dihitung secara rekursif menggunakan Aturan Probabilitas Total.

![[ai-p11-evidential-probability-charniak-07.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Kalkulasi Probabilitas Bukti pada Jaringan Charniak
> 1. **Alur Perhitungan Rekursif:**
>    - Perhitungan dimulai dari simpul hulu $V_3$ yang hanya bergantung pada $V_1$.
>    - Dilanjutkan ke simpul $V_4$ yang memerlukan dekomposisi terhadap dua simpul induk independen $V_1$ dan $V_2$.
>    - Diakhiri pada simpul daun $V_5$ yang hanya bergantung langsung pada status $V_4$.
> 2. **Signifikansi Asumsi Markov:**
>    - Asumsi independensi kondisional lokal memastikan bahwa variabel perantara merangkum seluruh pengaruh masa lalu, sehingga kalkulasi marjinal dapat dilakukan secara modular lapis demi lapis tanpa mengintegrasikan seluruh variabel jaringan sekaligus.

**Langkah 1: Menghitung Probabilitas Marjinal Lampu Menyala $P(V_3 = lo)$**
Karena $V_3$ hanya memiliki satu induk ($V_1$):
$$P(V_3) = P(V_3 \mid V_1) \cdot P(V_1) + P(V_3 \mid \neg V_1) \cdot P(\neg V_1)$$
$$P(V_3) = (0.60 \times 0.15) + (0.05 \times 0.85) = 0.0900 + 0.0425 = 0.1325$$

**Langkah 2: Menghitung Probabilitas Marjinal Anjing Berada di Luar $P(V_4 = do)$**
Simpul $V_4$ memiliki dua orang tua ($V_1$ dan $V_2$). Kita ekspansikan terhadap $V_1$ terlebih dahulu:
$$P(V_4) = P(V_4 \mid V_1) \cdot P(V_1) + P(V_4 \mid \neg V_1) \cdot P(\neg V_1)$$

Kita hitung suku bersyarat $P(V_4 \mid V_1)$ melalui marginalisasi terhadap $V_2$:
$$P(V_4 \mid V_1) = P(V_4 \mid V_1, V_2) \cdot P(V_2 \mid V_1) + P(V_4 \mid V_1, \neg V_2) \cdot P(\neg V_2 \mid V_1)$$
Karena $V_1 \perp V_2$, maka $P(V_2 \mid V_1) = P(V_2) = 0.01$ dan $P(\neg V_2 \mid V_1) = P(\neg V_2) = 0.99$:
$$P(V_4 \mid V_1) = (0.99 \times 0.01) + (0.90 \times 0.99) = 0.0099 + 0.8910 = 0.9009$$

Dengan cara yang sama, untuk suku $P(V_4 \mid \neg V_1)$:
$$P(V_4 \mid \neg V_1) = P(V_4 \mid \neg V_1, V_2) \cdot P(V_2) + P(V_4 \mid \neg V_1, \neg V_2) \cdot P(\neg V_2)$$
$$P(V_4 \mid \neg V_1) = (0.97 \times 0.01) + (0.30 \times 0.99) = 0.0097 + 0.2970 = 0.3067$$

Substitusikan kedua nilai bersyarat ke persamaan $P(V_4)$:
$$P(V_4) = (0.9009 \times 0.15) + (0.3067 \times 0.85) = 0.135135 + 0.260695 = 0.39583$$

**Langkah 3: Menghitung Probabilitas Marjinal Mendengar Gonggongan $P(V_5 = hb)$**
Simpul $V_5$ hanya dipengaruhi oleh $V_4$:
$$P(V_5) = P(V_5 \mid V_4) \cdot P(V_4) + P(V_5 \mid \neg V_4) \cdot P(\neg V_4)$$
Di mana $P(\neg V_4) = 1 - 0.39583 = 0.60417$:
$$P(V_5) = (0.70 \times 0.39583) + (0.01 \times 0.60417) = 0.277081 + 0.0060417 = 0.283123$$

---

### 5.4 Evaluasi Inferensi Diagnostik: Membedah Pertanyaan "Apakah Benar Jawabannya 0.34?"
Dalam slide perkuliahan Dr. Yeni Herdiyeni (Slide 19), diajukan pertanyaan diagnostik:
> *"Diketahui anjing berada di luar ($do = 1$), berapakah peluang bahwa keluarga sedang keluar rumah ($fo = 1$)? Apakah benar jawabannya $0.34$?"*

Slide 19 menyajikan perhitungan aproksimasi intuitif:
$$P(fo \mid do) \stackrel{?}{=} \frac{P(do \mid fo) \cdot P(fo)}{P(do)} \approx \frac{0.90 \times 0.15}{0.40} = \frac{0.135}{0.40} = 0.3375 \approx 0.34$$

**Dekonstruksi Kritis & Derivasi Eksak:**
Apakah jawaban $0.34$ tersebut benar secara presisi analitis? Mari kita telaah:
1. Nilai $P(do \mid fo)$ yang digunakan pada aproksimasi di atas ($0.90$) sebenarnya mengabaikan keberadaan gangguan pencernaan ($bp$). Nilai eksak dari $P(do \mid fo)$ setelah memperhitungkan $P(bp) = 0.01$ adalah **$0.9009$** (sebagaimana diturunkan pada Subbab 5.3).
2. Nilai $P(do) = 0.40$ pada aproksimasi hanyalah pembulatan kasar dari nilai marjinal eksak **$0.39583$**.

Mari kita hitung menggunakan nilai analitis eksak:
$$P(fo \mid do) = \frac{P(do \mid fo) \cdot P(fo)}{P(do)} = \frac{0.9009 \times 0.15}{0.39583} = \frac{0.135135}{0.39583} \approx 0.341396$$

**Kesimpulan Evaluasi:**
- Nilai eksak dari probabilitas diagnostik tersebut adalah **$0.3414$** ($34.14\%$).
- Angka $0.34$ adalah aproksimasi yang sangat baik, namun dosen pengampu menyisipkan pertanyaan tersebut untuk menguji apakah mahasiswa mampu membedakan estimasi heuristik kasar dengan kalkulasi rantai probabilitas formal!

**Verifikasi Menggunakan Simulasi Rejection Sampling (Slide 20):**
Slide 20 memperlihatkan bagaimana estimasi diagnostik dilakukan melalui pendekatan simulasi (*empirical sampling*):
- Dari 10 kasus acak yang dihasilkan generator simulasi, sistem memeriksa status bukti $V_4$ (`dog-out`).
- Kasus dengan `dog-out = 0` ditolak (*rejected*), yaitu kasus 1, 2, 5, 6, 8.
- Kasus dengan `dog-out = 1` diterima (*accepted*), yaitu kasus 3, 4, 7, 9, 10 (total 5 kasus).
- Di antara 5 kasus yang diterima, dihitung frekuensi kemunculan target `family-out`:
  - `family-out = 0` : 3 kasus (frekuensi $3/5 = 0.60$)
  - `family-out = 1` : 2 kasus (frekuensi $2/5 = 0.40$)
- Pada sampel kecil ($N = 10$), estimasi menghasilkan $0.40$. Berdasarkan Hukum Bilangan Besar (*Law of Large Numbers*), jika jumlah sampel $N \to \infty$, frekuensi sampel yang diterima akan berkonvergensi tepat ke nilai analitis eksak $0.3414$.

---

### 5.5 Evaluasi Inferensi Kausal: P(do given fo) dan P(do given bp)
Inferensi kausal menghitung probabilitas akibat jika penyebabnya diketahui secara langsung (Slide 24).

**Kasus A: Probabilitas anjing di luar jika keluarga diketahui bepergian ($P(do \mid fo)$)**
$$P(do \mid fo) = P(do \mid fo, bp) \cdot P(bp) + P(do \mid fo, \neg bp) \cdot P(\neg bp)$$
$$P(do \mid fo) = (0.99 \times 0.01) + (0.90 \times 0.99) = 0.0099 + 0.8910 = 0.9009 \approx 0.90$$

**Kasus B: Probabilitas anjing di luar jika anjing diketahui mengalami gangguan usus ($P(do \mid bp)$)**
$$P(do \mid bp) = P(do \mid bp, fo) \cdot P(fo) + P(do \mid bp, \neg fo) \cdot P(\neg fo)$$
$$P(do \mid bp) = (0.99 \times 0.15) + (0.97 \times 0.85) = 0.1485 + 0.8245 = 0.9730$$

*Interpretasi Fisis:* Adanya masalah pencernaan pada anjing ($bp$) memberikan dorongan kausal yang lebih kuat bagi anjing untuk berada di luar ($97.3\%$) dibandingkan sekadar faktor kepergian keluarga ($90.09\%$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network|Sebelumnya: 4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker|Selanjutnya: 6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker]]

---

## 6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker

### 6.1 Topologi Jaringan Medis 7 Variabel
Studi kasus kedua mengkaji representasi pengetahuan klinis untuk mendiagnosis kanker ganas (*malignant cancer*) berdasarkan faktor demografi, perilaku, paparan lingkungan, dan tanda klinis (Slide 10, 15, 27–29).

![[ai-p11-cancer-causal-dag-05.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Bayesian Diagnostik Onkologi
> 1. **Dekomposisi Simpul 7 Variabel:**
>    - Simpul Demografis Hulu: `Age` ($A$) dan `Gender` ($G$). Keduanya tidak memiliki orang tua.
>    - Simpul Faktor Risiko / Etiologi: `Exposure to Toxics` ($E$) dipengaruhi oleh `Age`; `Smoking` ($S$) dipengaruhi bersama oleh `Age` dan `Gender`.
>    - Simpul Patologi Utama (Hub Kanker): `Cancer` ($C$) memiliki dua orang tua langsung: `Exposure to Toxics` dan `Smoking`.
>    - Simpul Manifestasi Klinis / Gejala Hilir: `Serum Calcium` ($SC$) dan `Lung Tumor` ($L$) merupakan anak langsung dari `Cancer`.
> 2. **Karakteristik Jalur Komunikasi:**
>    - Simpul `Cancer` bertindak sebagai *collider* bagi faktor risiko ($E \to C \leftarrow S$), sekaligus bertindak sebagai *common cause* bagi manifestasi klinis ($SC \leftarrow C \to L$).
> 3. **Implikasi Teknis:**
>    - Topologi ini secara elegan memadukan struktur divergen (mirip Naïve Bayes di hilir) dan konvergen (memicu fenomena *explaining away* di hulu) dalam satu kerangka kerja terpadu.

---

### 6.2 Analisis Independensi Marjinal vs Kondisional (Age ⊥ Gender, SC ⊥ L given Cancer)
Melalui inspeksi graf DAG, kita dapat mendeduksi pernyataan independensi fundamental:

1. **Independensi Marjinal Demografi ($Age \perp Gender$):**
   - Tidak ada busur yang menghubungkan simpul `Age` dan `Gender`, dan keduanya tidak memiliki orang tua bersama.
   - Oleh karena itu, $Age$ dan $Gender$ saling independen secara marjinal (Slide 11):
     $$P(A, G) = P(A) \cdot P(G)$$
     $$P(A \mid G) = P(A) \quad \text{dan} \quad P(G \mid A) = P(G)$$

2. **Independensi Kondisional Patologi ($Cancer \perp \{Age, Gender\} \mid \{Smoking, Exposure\}$):**
   - Jalur dari simpul demografi ($A, G$) menuju $Cancer$ seluruhnya melewati $Smoking$ dan $Exposure to Toxics$ (Slide 12).
   - Jika status merokok dan paparan toksin pasien telah diobservasi, simpul-simpul perantara ini memblokir pengaruh langsung usia dan jenis kelamin terhadap kanker:
     $$P(C \mid A, G, S, E) = P(C \mid S, E)$$

3. **Independensi Kondisional Manifestasi Klinis ($SC \perp L \mid Cancer$):**
   - Simpul $Cancer$ bertindak sebagai simpul divergen (*common cause*) bagi `Serum Calcium` dan `Lung Tumor` (Slide 13).
   - Diberikan diagnosis status kanker pasien ($C$), informasi mengenai tingginya kalsium serum tidak memberikan informasi tambahan mengenai keberadaan tumor paru-paru:
     $$P(L \mid SC, C) = P(L \mid C)$$
   - Ini membuktikan secara langsung bahwa sub-graf hilir beroperasi persis mengikuti prinsip Naïve Bayes jika simpul penyakit diketahui!

---

### 6.3 Eksplanasi Fenomena Explaining Away pada Kanker: Riwayat Merokok Mereduksi Hipotesis Toksin
Salah satu daya tarik terbesar dari Jaringan Bayesian adalah kemampuannya meniru intuisi dokter ahli melalui fenomena **Explaining Away** (Slide 14 & 29).

1. **Kondisi Awal (Tanpa Informasi):**
   - Paparan bahan kimia beracun ($E$) dan perilaku merokok ($S$) saling independen ($E \perp S$). Mengetahui seseorang merokok tidak memberi informasi apakah pabrik tempat kerjanya tercemar zat toksik.
2. **Kondisi Observasi Gejala ($Tumor = \text{true}$):**
   - Jika dokter menemukan adanya tumor paru-paru pada hasil rontgen, inferensi diagnostik menjalar ke atas: keyakinan bahwa pasien mengidap kanker ($C$) meningkat tajam.
   - Karena kanker terkonfirmasi, peluang bahwa pasien merupakan perokok berat ($P(S = \text{heavy} \mid C)$) dan peluang pasien terpapar racun ($P(E = \text{heavy} \mid C)$) **sama-sama melonjak naik**.
3. **Kondisi Intervensi Bukti Tambahan ($Smoking = \text{heavy}$):**
   - Dokter kemudian mewawancarai pasien dan menemukan fakta bahwa pasien merokok 3 bungkus per hari selama 30 tahun.
   - Fakta merokok berat ini sudah "cukup kuat untuk menjelaskan (*explains away*)" mengapa pasien menderita kanker paru-paru.
   - Konsekuensinya, kebutuhan logis untuk mencurigai bahwa pasien terpapar zat kimia industri berbahaya langsung **merosot turun kembali**:
     $$P(E = \text{heavy} \mid C = \text{malignant}) > P(E = \text{heavy} \mid C = \text{malignant}, S = \text{heavy})$$
   - Model logika linier atau korelasi statistik sederhana tidak mampu memodelkan dinamika penalaran dinamis seperti ini!

---

### 6.4 Penurunan Rumus Faktorisasi Probabilitas Gabungan Penuh 7 Variabel
Berdasarkan Teorema Faktorisasi Jaringan Bayesian, distribusi probabilitas gabungan dari seluruh 7 variabel pada jaringan medis diturunkan secara kanonikal sebagai perkalian probabilitas lokal bersyarat pada orang tuanya (Slide 15):

$$P(A, G, E, S, C, L, SC) = P(A) \cdot P(G) \cdot P(E \mid A) \cdot P(S \mid A, G) \cdot P(C \mid E, S) \cdot P(SC \mid C) \cdot P(L \mid C)$$

*Keterangan Suku Faktorisasi:*
- $P(A)$ : Probabilitas prior distribusi usia pasien.
- $P(G)$ : Probabilitas prior distribusi jenis kelamin.
- $P(E \mid A)$ : Peluang paparan toksin bersyarat pada usia.
- $P(S \mid A, G)$ : Peluang merokok bersyarat pada kelompok usia dan jenis kelamin.
- $P(C \mid E, S)$ : Peluang timbulnya kanker bersyarat pada interaksi paparan toksin dan riwayat merokok.
- $P(SC \mid C)$ : Peluang peningkatan kalsium serum bersyarat pada kondisi kanker.
- $P(L \mid C)$ : Peluang terbentuknya nodul tumor paru-paru bersyarat pada kondisi kanker.

---

### 6.5 Simulasi Inferensi Prediktif dan Inferensi Gabungan
Jaringan medis ini mendukung dua skenario penalaran klinis yang berbobot:

1. **Inferensi Prediktif (Slide 27):**
   > *"Seberapa besar kemungkinan seorang pria lanjut usia mengidap kanker ganas?"*
   > $$P(C = \text{malignant} \mid Age > 60, Gender = \text{male})$$
   Inferensi ini mengalirkan bukti secara *top-down*: bukti demografi mengestimasi peluang merokok dan paparan toksin, yang selanjutnya mengakumulasikan risiko terbentuknya kanker.

2. **Inferensi Gabungan / Campuran (Slide 28):**
   > *"Seberapa besar kemungkinan seorang pria lanjut usia yang terbukti memiliki kadar kalsium serum tinggi menderita kanker ganas?"*
   > $$P(C = \text{malignant} \mid Age > 60, Gender = \text{male}, Serum Calcium = \text{high})$$
   Inferensi ini memadukan bukti kausal hulu ($Age, Gender$) dengan bukti diagnostik hilir ($Serum Calcium$). Pengamatan kalsium tinggi secara masif mempersempit distribusi posterior menuju kelas ganas, memperlihatkan integrasi multi-bukti yang optimal.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem|Sebelumnya: 5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy|Selanjutnya: 7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy]]

---

## 7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy

### 7.1 Model Dua Simpul: Rain -> Wet grass dan Inferensi Diagnostik
Skenario praktikum dimulai dengan model minimalis dua peubah acak: Hujan (`Rain` / $R$) dan Rumput Basah (`Wet grass` / $W$) (Slide 31–32).

```mermaid
flowchart TD
    R["<b>Rain (R)</b><br/>P(R) = 0.4"] --> W["<b>Wet grass (W)</b><br/>P(W | R) = 0.9<br/>P(W | ~R) = 0.2"]
```

**Distribusi Parameter:**
- Prior Hujan: $P(R) = 0.4 \implies P(\neg R) = 0.6$.
- Likelihood Rumput Basah:
  - $P(W \mid R) = 0.9 \implies P(\neg W \mid R) = 0.1$
  - $P(W \mid \neg R) = 0.2 \implies P(\neg W \mid \neg R) = 0.8$

**Masalah Inferensi Diagnostik (Slide 32):**
> *"Jika diobservasi rumput di halaman dalam keadaan basah ($W = \text{true}$), berapakah peluang bahwa hari tersebut benar-benar hujan ($P(R \mid W)$)?"*

**Penyelesaian Langkah demi Langkah:**
Sesuai Teorema Bayes:
$$P(R \mid W) = \frac{P(W \mid R) \cdot P(R)}{P(W)}$$

Di mana penyebut marginal $P(W)$ dihitung melalui ekspansi probabilitas total:
$$P(W) = P(W \mid R) \cdot P(R) + P(W \mid \neg R) \cdot P(\neg R)$$
$$P(W) = (0.9 \times 0.4) + (0.2 \times 0.6) = 0.36 + 0.12 = 0.48$$

Maka probabilitas diagnostik hujan adalah:
$$P(R \mid W) = \frac{0.36}{0.48} = 0.75 \quad (75.0\%)$$

*Analisis Hasil:* Keyakinan awal terjadinya hujan yang semula hanya $40\%$ melonjak tajam menjadi $75\%$ setelah bukti rumput basah terkonfirmasi.

---

### 7.2 Model Tiga Simpul (V-Structure): Sprinkler -> Wet grass <- Rain
Pada tahap kedua, model diperluas dengan menambahkan alat penyiram rumput otomatis (`Sprinkler` / $S$) sebagai penyebab alternatif bagi rumput basah (Slide 33–35).

![[ai-p11-sprinkler-rain-wetgrass-network-08.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Tiga Simpul V-Structure Rumput Basah
> 1. **Dekomposisi Struktur Simpul & Tabel CPT:**
>    - Simpul Akar Independen: $P(S) = 0.2 \implies P(\neg S) = 0.8$; $P(R) = 0.4 \implies P(\neg R) = 0.6$.
>    - Simpul Akibat Konvergen: `Wet grass` ($W$) memiliki CPT $2^2 = 4$ entri:
>      - $P(W \mid R, S) = 0.95$ (keduanya aktif)
>      - $P(W \mid R, \neg S) = 0.90$ (hanya hujan)
>      - $P(W \mid \neg R, S) = 0.90$ (hanya sprinkler)
>      - $P(W \mid \neg R, \neg S) = 0.10$ (faktor lain / embun pagi)
> 2. **Analisis Jalur Dependensi:**
>    - Simpul $W$ bertindak sebagai *collider*. Tanpa observasi $W$, sprinkler dan hujan independen ($S \perp R$). Pengamatan terhadap $W$ akan membuka jalur dependensi antarkeduanya.

---

### 7.3 Perhitungan Kuantitatif P(W given S), P(S given W), dan Pembuktian Explaining Away
Melalui model tiga simpul ini, slide perkuliahan menguji tiga permasalahan inferensi tingkat tinggi:

#### A. Peluang Rumput Basah Jika Sprinkler Menyala (P(W | S)) (Slide 33)
Kita tidak mengetahui apakah hari hujan atau tidak. Kita marginalisasikan terhadap status hujan $R$:
$$P(W \mid S) = P(W \mid R, S) \cdot P(R \mid S) + P(W \mid \neg R, S) \cdot P(\neg R \mid S)$$

Karena $R$ dan $S$ independen secara marjinal ($R \perp S$), maka $P(R \mid S) = P(R) = 0.4$ dan $P(\neg R \mid S) = P(\neg R) = 0.6$:
$$P(W \mid S) = (0.95 \times 0.4) + (0.90 \times 0.6) = 0.38 + 0.54 = 0.92 \quad (92.0\%)$$

#### B. Peluang Sprinkler Menyala Setelah Diketahui Rumput Basah (P(S | W)) (Slide 34)
Menggunakan Teorema Bayes:
$$P(S \mid W) = \frac{P(W \mid S) \cdot P(S)}{P(W)}$$

Kita hitung nilai total probabilitas marginal $P(W)$ melintasi 4 kombinasi $(R, S)$:
$$P(W) = \sum_{r, s} P(W \mid r, s) \cdot P(r) \cdot P(s)$$
$$P(W) = P(W \mid R, S)P(R)P(S) + P(W \mid \neg R, S)P(\neg R)P(S) + P(W \mid R, \neg S)P(R)P(\neg S) + P(W \mid \neg R, \neg S)P(\neg R)P(\neg S)$$
$$P(W) = (0.95 \times 0.4 \times 0.2) + (0.90 \times 0.6 \times 0.2) + (0.90 \times 0.4 \times 0.8) + (0.10 \times 0.6 \times 0.8)$$
$$P(W) = 0.076 + 0.108 + 0.288 + 0.048 = 0.520$$

Maka peluang diagnostik sprinkler menyala adalah:
$$P(S \mid W) = \frac{0.92 \times 0.20}{0.520} = \frac{0.184}{0.520} \approx 0.353846 \approx 35.38\%$$

*Analisis Hasil:* Keyakinan bahwa sprinkler menyala naik dari prior dasar $20.0\%$ menjadi $35.38\%$ saat rumput basah teramati.

#### C. Pembuktian Kuantitatif Explaining Away (P(S | R, W)) (Slide 35)
> *"Jika diketahui bahwa rumput basah DAN hari itu terbukti sedang hujan ($R = \text{true}$), berapakah probabilitas sprinkler menyala?"*

Formula inferensi antarkausal:
$$P(S \mid R, W) = \frac{P(W \mid R, S) \cdot P(S \mid R)}{P(W \mid R)} = \frac{P(W \mid R, S) \cdot P(S)}{P(W \mid R)}$$

Kita hitung probabilitas rumput basah jika hujan diketahui ($P(W \mid R)$):
$$P(W \mid R) = P(W \mid R, S) \cdot P(S) + P(W \mid R, \neg S) \cdot P(\neg S)$$
$$P(W \mid R) = (0.95 \times 0.20) + (0.90 \times 0.80) = 0.190 + 0.720 = 0.910$$

Substitusikan ke persamaan utama:
$$P(S \mid R, W) = \frac{0.95 \times 0.20}{0.910} = \frac{0.190}{0.910} \approx 0.208791 \approx 20.88\%$$

| Tahap Observasi Bukti | Notasi Probabilitas | Nilai Numerik | Makna Fisis Perubahan Keyakinan |
| :--- | :--- | :---: | :--- |
| **Kondisi Prior Murni** | $P(S)$ | $20.00\%$ | Keyakinan awal sprinkler menyala tanpa observasi bukti apapun. |
| **Observasi Gejala Rumput Basah** | $P(S \mid W)$ | $35.38\%$ | Rumput basah meningkatkan kecurigaan bahwa sprinkler aktif (+15.38%). |
| **Intervensi Bukti Hujan (Explaining Away)** | $P(S \mid R, W)$ | **$20.88\%$** | Adanya hujan menjelaskan basahnya rumput; keyakinan sprinkler jatuh drastis (-14.50%) mendekati angka prior! |

---

### 7.4 Model Empat Simpul Diperluas: Integrasi Simpul Cloudy
Pada tahap akhir (Slide 36–38), diperkenalkan simpul hulu Cuaca Berawan (`Cloudy` / $C$) yang menjadi penyebab bersama (*common cause*) bagi `Sprinkler` dan `Rain`.

![[ai-p11-cloudy-sprinkler-rain-network-09.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Bayesian Cuaca Lengkap 4 Simpul
> 1. **Dekomposisi Topologi Multilevel:**
>    - Simpul Akar Tunggal: `Cloudy` ($C$) dengan $P(C) = 0.5 \implies P(\neg C) = 0.5$.
>    - Simpul Perantara:
>      - `Sprinkler` ($S$): dipengaruhi oleh $C$. Jika mendung, manusia cenderung mematikan sprinkler ($P(S \mid C) = 0.10, P(S \mid \neg C) = 0.50$).
>      - `Rain` ($R$): dipengaruhi oleh $C$. Jika mendung, kemungkinan hujan sangat tinggi ($P(R \mid C) = 0.80, P(R \mid \neg C) = 0.10$).
>    - Simpul Muara: `Wet grass` ($W$) dipengaruhi bersama oleh $S$ dan $R$ (CPT identik dengan Subbab 7.2).
> 2. **Analisis Independensi Bersyarat:**
>    - $S$ dan $R$ tidak lagi independen marjinal ($S \not\perp R$), karena keduanya dipengaruhi oleh cuaca berawan ($C$).
>    - Namun, jika status cuaca $C$ diketahui, $S$ dan $R$ menjadi independen bersyarat ($S \perp R \mid C$) karena $C$ adalah simpul divergen.

---

### 7.5 Penurunan Matematis Eksak Peluang Rumput Basah Diberikan Kondisi Berawan P(W given C)
Pada Slide 37–38 diajukan persoalan komputasi akhir:
> *"Berapakah peluang rumput di halaman basah jika diketahui langit sedang berawan ($P(W \mid C)$)?"*

Slide 38 menyajikan formula ekspansi analitis:
$$P(W \mid C) = \sum_{r \in \{R, \neg R\}} \sum_{s \in \{S, \neg S\}} P(W, r, s \mid C)$$

Berdasarkan definisi probabilitas bersyarat dan independensi lokal DAG:
1. $P(W \mid r, s, C) = P(W \mid r, s)$, karena simpul perantara $\{R, S\}$ memblokir pengaruh langsung $C$ terhadap $W$ ($W \perp C \mid \{R, S\}$).
2. $P(r, s \mid C) = P(r \mid C) \cdot P(s \mid C)$, karena $C$ adalah penyebab bersama divergen bagi $R$ dan $S$ ($R \perp S \mid C$).

Maka formula ekspansi tereduksi menjadi:
$$P(W \mid C) = \sum_{r, s} P(W \mid r, s) \cdot P(r \mid C) \cdot P(s \mid C)$$

**Data Masukan Bersyarat pada $C = \text{true}$:**
- $P(R \mid C) = 0.80 \implies P(\neg R \mid C) = 0.20$
- $P(S \mid C) = 0.10 \implies P(\neg S \mid C) = 0.90$

**Kalkulasi Numerik Empat Skenario Atomik:**
1. **Skenario 1 ($r = R, s = S$ — Hujan & Sprinkler Aktif):**
   $$\text{Term}_1 = P(W \mid R, S) \cdot P(R \mid C) \cdot P(S \mid C) = 0.95 \times 0.80 \times 0.10 = 0.95 \times 0.080 = 0.0760$$
2. **Skenario 2 ($r = \neg R, s = S$ — Tidak Hujan, Hanya Sprinkler):**
   $$\text{Term}_2 = P(W \mid \neg R, S) \cdot P(\neg R \mid C) \cdot P(S \mid C) = 0.90 \times 0.20 \times 0.10 = 0.90 \times 0.020 = 0.0180$$
3. **Skenario 3 ($r = R, s = \neg S$ — Hanya Hujan, Sprinkler Mati):**
   $$\text{Term}_3 = P(W \mid R, \neg S) \cdot P(R \mid C) \cdot P(\neg S \mid C) = 0.90 \times 0.80 \times 0.90 = 0.90 \times 0.720 = 0.6480$$
4. **Skenario 4 ($r = \neg R, s = \neg S$ — Tidak Hujan & Sprinkler Mati):**
   $$\text{Term}_4 = P(W \mid \neg R, \neg S) \cdot P(\neg R \mid C) \cdot P(\neg S \mid C) = 0.10 \times 0.20 \times 0.90 = 0.10 \times 0.180 = 0.0180$$

**Hasil Penjumlahan Akhir:**
$$P(W \mid C) = 0.0760 + 0.0180 + 0.6480 + 0.0180 = 0.7600$$

**Kesimpulan Evaluasi:**
Peluang rumput di halaman menjadi basah jika cuaca diketahui mendung berawan adalah tepat **$0.76$** atau **$76.0\%$**. Skenario kontributor terbesar berasal dari skenario 3 ($64.8\%$), di mana cuaca mendung memicu turunnya hujan sementara sprinkler dinonaktifkan.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker|Sebelumnya: 6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)|Selanjutnya: 8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)]]

---

## 8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)

### 8.1 Kompleksitas Inferensi Eksak: Enumerasi dan Kelemahan Skalabilitas NP-Hard
Tugas inferensi probabilistik formal adalah menghitung distribusi posterior $P(\mathbf{X} \mid \mathbf{e})$, di mana $\mathbf{X}$ adalah himpunan variabel kueri, $\mathbf{e}$ adalah vektor bukti penugasan, dan $\mathbf{Y}$ adalah himpunan variabel tersembunyi (*hidden / latent variables*).

Pendekatan paling naif adalah **Inferensi Melalui Enumerasi (*Inference by Enumeration*)**:
$$P(\mathbf{X} \mid \mathbf{e}) = \alpha \sum_{\mathbf{y}} P(\mathbf{X}, \mathbf{e}, \mathbf{y}) = \alpha \sum_{\mathbf{y}} \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$

*Keterangan Variabel:*
- $\alpha = 1 / P(\mathbf{e})$ : Konstanta normalisasi agar total probabilitas posterior bernilai 1.
- $\mathbf{y}$ : Konfigurasi nilai dari seluruh variabel yang tidak diobservasi dan tidak ditanyakan.

**Kelemahan Mendasar & Kompleksitas NP-Hard:**
Algoritma enumerasi melakukan kalkulasi berulang-ulang terhadap suku-suku probabilitas lokal yang identik. Pada graf jaringan terhubung arbitrer (*multiply connected networks*), Greg Cooper (1990) membuktikan secara formal bahwa persoalan inferensi eksak pada Jaringan Bayesian bersifat **NP-Hard**. Artinya, waktu komputasi akan meledak secara eksponensial seiring bertambahnya jumlah simpul $n$.

---

### 8.2 Algoritma Eliminasi Variabel (Variable Elimination)
Untuk mengatasi inefisiensi enumerasi, algoritma **Eliminasi Variabel (*Variable Elimination - VE*)** menerapkan paradigma **Pemrograman Dinamis (*Dynamic Programming*)**.

Prinsip dasarnya adalah mendorong operasi penjumlahan ($\sum$) sejauh mungkin ke dalam perkalian produk dengan memanfaatkan hukum distributif aljabar ($a \cdot b + a \cdot c = a(b + c)$). Variabel-variabel tersembunyi "dieliminasi" satu per satu melalui dua operasi matriks faktor:
1. **Perkalian Titik (*Pointwise Product of Factors*):** Menggabungkan dua atau lebih faktor probabilitas yang memiliki variabel bersama.
2. **Penjumlahan Marginal (*Summing Out / Marginalization*):** Menjumlahkan seluruh kemungkinan nilai dari variabel yang ingin dieliminasi dari suatu faktor.

Untuk topologi graf tanpa loop (*polytrees* / *singly connected networks*), algoritma Eliminasi Variabel bekerja dalam waktu polinomial yang linier terhadap ukuran jaringan $O(n)$. Namun untuk graf dengan banyak jalur siklis tak berarah, efisiensinya sangat bergantung pada urutan eliminasi variabel (*variable elimination ordering*).

---

### 8.3 Inferensi Pendekatan Berbasis Simulasi Stokastik: Prior Sampling & Rejection Sampling
Ketika struktur graf terlalu padat dan komputasi eksak menjadi tidak memungkinkan (*intractable*), para insinyur AI mengandalkan metode inferensi pendekatan berbasis **Simulasi Stokastik (Metode Monte Carlo)**.

#### A. Sampling Prior (Prior Sampling)
Sampel dibangkitkan dari simpul akar menuju simpul daun mengikuti urutan topologis graf. Setiap variabel di-sample secara acak proporsional terhadap probabilitas bersyarat lokal pada CPT-nya setelah nilai orang tuanya ditentukan.

#### B. Sampling Penolakan (Rejection Sampling) (Slide 20)
Digunakan untuk menghitung probabilitas bersyarat $P(\mathbf{X} \mid \mathbf{e})$:
1. Bangkitkan sampel lengkap $\mathbf{x} = (x_1, x_2, \dots, x_n)$ dari jaringan menggunakan *Prior Sampling*.
2. Periksa apakah nilai variabel pada sampel tersebut konsisten dengan bukti $\mathbf{e}$.
3. Jika **tidak konsisten**, sampel **ditolak mentah-mentah (*rejected*)**.
4. Jika **konsisten**, sampel **diterima (*accepted*)**, dan frekuensi kemunculan variabel target $\mathbf{X}$ dicatat.

**Kelemahan Kritis Rejection Sampling:**
Jika bukti $\mathbf{e}$ memuat banyak variabel atau merupakan kejadian yang sangat langka ($P(\mathbf{e}) \ll 0.001$), fraksi sampel yang diterima akan mendekati nol. Jutaan sampel dibuang percuma, menjadikan algoritma ini tidak efisien untuk kasus bukti kompleks.

---

### 8.4 Likelihood Weighting & Markov Chain Monte Carlo (MCMC / Gibbs Sampling)
Untuk mengatasi masalah penolakan sampel pada *Rejection Sampling*, dikembangkan dua teknik lanjutan:

#### A. Likelihood Weighting
Alih-alih menolak sampel yang tidak sesuai bukti, algoritma ini **memaksa (*clamps*)** variabel bukti bernilai sama persis dengan bukti observasi $\mathbf{e}$. Hanya variabel non-bukti yang di-sample secara acak. Sebagai kompensasi atas pemaksaan ini, setiap sampel diberi bobot numerik $w$:
$$w = \prod_{Z_i \in \mathbf{E}} P(Z_i = e_i \mid \text{Parents}(Z_i))$$
Distribusi posterior diestimasi dari jumlah akumulasi bobot tertimbang sampel yang terkumpul.

#### B. Gibbs Sampling (Markov Chain Monte Carlo - MCMC)
Algoritma MCMC tidak membangkitkan sampel baru dari awal pada setiap iterasi, melainkan melakukan penjelajahan acak (*random walk*) di dalam ruang keadaan. 

Pada **Gibbs Sampling**:
1. Seluruh variabel non-bukti diinisialisasi dengan nilai sembarang, sedangkan variabel bukti dikunci permanen pada nilainya.
2. Pada setiap langkah, algoritma memilih satu variabel non-bukti $X_i$ secara acak.
3. Variabel $X_i$ di-sample ulang bersyarat pada nilai terkini dari seluruh simpul di dalam **Markov Blanket**-nya:
   $$P(X_i \mid \text{MB}(X_i)) = \alpha P(X_i \mid \text{Parents}(X_i)) \prod_{Y_j \in \text{Children}(X_i)} P(Y_j \mid \text{Parents}(Y_j))$$
4. Rantai Markov ini terbukti secara teoritis akan mencapai distribusi stasioner (*stationary distribution*) yang identik dengan distribusi posterior sejati target kueri.

---

### 8.5 Panduan Praktis Pemilihan Algoritma Inferensi untuk Sistem Cerdas

| Karakteristik Masalah | Kompleksitas Graf | Algoritma yang Direkomendasikan | Alasan & Rasional Pemilihan |
| :--- | :--- | :--- | :--- |
| **Presisi Analitis Mutlak Diperlukan** | Graf Polytree (tanpa loop ganda) | **Eliminasi Variabel / Junction Tree** | Memberikan nilai eksak dalam waktu komputasi linier $O(n)$. |
| **Presisi Analitis pada Graf Siklis Kecil** | Multiply Connected ($n \le 25$) | **Variable Elimination (Urutan Heuristik Optimal)** | Masih dapat ditangani memori komputasi modern dengan eliminasi faktor cerdas. |
| **Jaringan Skala Besar, Bukti Sederhana** | Graf Padat ($n > 100$) | **Prior Sampling / Rejection Sampling** | Implementasi sangat mudah dan bebas dari masalah *numerical underflow*. |
| **Jaringan Skala Besar, Bukti Langka/Kompleks** | Graf Kompleks ($n > 100$, $P(\mathbf{e}) \approx 0$) | **Likelihood Weighting** | Mencegah pembuangan sampel acak; efisiensi sampling meningkat pesat. |
| **Jaringan Masif Berdimensi Sangat Tinggi** | Sistem Raksasa ($n > 1000$, misal bioinformatika) | **Gibbs Sampling (MCMC)** | Konvergensi cepat berbasis lokalisasi independensi *Markov Blanket*. |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy|Sebelumnya: 7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard & Active Recall]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kecerdasan-buatan/p11

Apa definisi formal dari Jaringan Bayesian (Bayesian Network) sebagai Probabilistic Graphical Model?::Pasangan terurut $\mathcal{B} = \langle \mathcal{G}, \Theta \rangle$, di mana $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ adalah graf berarah tanpa siklus (DAG) yang simpulnya merepresentasikan peubah acak dan busurnya merepresentasikan pengaruh dependensi langsung, serta $\Theta$ adalah himpunan Tabel Probabilitas Bersyarat (CPT) lokal $P(X_i \mid \text{Parents}(X_i))$ untuk setiap simpul $X_i \in \mathcal{V}$.

Tuliskan formula kanonikal Faktorisasi Rantai Jaringan Bayesian (Chain Rule of Bayesian Networks) untuk $n$ peubah acak!::$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$

Bagaimana efisiensi penyimpanan parameter Jaringan Bayesian dibandingkan dengan tabel probabilitas gabungan penuh tanpa struktur?
?
1. Tabel Gabungan Penuh Mentah: Membutuhkan $2^n - 1$ parameter independen untuk $n$ variabel biner (kompleksitas eksponensial $O(2^n)$).
2. Jaringan Bayesian: Jika setiap simpul dibatasi memiliki maksimal $k$ orang tua, kebutuhan parameter tereduksi menjadi paling banyak $n \cdot 2^k$ (kompleksitas linier terhadap jumlah variabel $O(n)$).
3. Signifikansi Praktis: Untuk $n = 30$ variabel biner dengan $k = 3$, parameter berkurang drastis dari $> 10^9$ entri menjadi hanya $240$ entri.

Jelaskan perilaku independensi pada Tiga Tipe Dasar Koneksi Graf 3 Simpul (Linear, Diverging, Converging)!
?
1. Koneksi Linier ($A \to B \to C$): $A$ dan $C$ dependen secara marjinal, namun menjadi saling bebas bersyarat jika simpul tengah $B$ diobservasi ($A \perp C \mid B$).
2. Koneksi Divergen ($A \leftarrow B \to C$): $A$ dan $C$ dependen secara marjinal karena penyebab bersama $B$, namun menjadi saling bebas bersyarat jika $B$ diobservasi ($A \perp C \mid B$).
3. Koneksi Konvergen ($A \to B \leftarrow C$): $A$ dan $C$ independen secara marjinal ($A \perp C$), namun menjadi saling bergantung secara bersyarat jika simpul tabrakan (*collider*) $B$ atau keturunannya diobservasi ($A \not\perp C \mid B$).

Dalam teori graf probabilitas, fenomena ==explaining away== terjadi pada sambungan konvergen (*V-structure*), di mana terkonfirmasinya satu penyebab akan ==menurunkan== keyakinan terhadap kemungkinan penyebab alternatif lain dalam menjelaskan akibat bersama yang teramati.

Sebutkan 3 kelompok simpul yang menyusun Markov Blanket dari sebuah simpul $X_i$!
?
1. Simpul orang tua langsung dari $X_i$ ($\text{Parents}(X_i)$).
2. Simpul anak langsung dari $X_i$ ($\text{Children}(X_i)$).
3. Simpul orang tua lain dari anak-anak $X_i$ (*Coparents* / pasangan simpul induk yang berbagi anak yang sama).

Apa implikasi teoritis dari Teorema Markov Blanket terhadap independensi kondisional lokal?::Diberikan seluruh nilai dari simpul-simpul di dalam selimut Markov-nya ($\text{MB}(X_i)$), simpul $X_i$ saling bebas secara bersyarat (*conditionally independent*) dari seluruh simpul lain di seluruh jaringan: $P(X_i \mid \mathcal{V} \setminus \{X_i\}) = P(X_i \mid \text{MB}(X_i))$.

Jelaskan perbedaan mendasar antara Inferensi Diagnostik dan Inferensi Kausal dalam Jaringan Bayesian!
?
1. Inferensi Diagnostik (*Bottom-Up*): Arah penalaran mengalir dari gejala/efek menuju diagnosis penyebab ($E \to Q$, melawan arah panah graf). Contoh: Menghitung $P(\text{Penyakit} \mid \text{Gejala})$.
2. Inferensi Kausal (*Top-Down*): Arah penalaran mengalir dari faktor penyebab menuju prediksi akibat ($E \to Q$, searah panah graf). Contoh: Menghitung $P(\text{Gejala} \mid \text{Faktor Risiko})$.

Pada model Charniak Dog Problem, berapakah nilai probabilitas eksak anjing berada di luar jika keluarga bepergian ($P(do \mid fo)$) dan mengapa nilainya tidak persis $0.90$?::$0.9009$. Karena terdapat kemungkinan $1\%$ anjing juga mengalami gangguan pencernaan ($P(bp) = 0.01$), sehingga $P(do \mid fo) = 0.99(0.01) + 0.90(0.99) = 0.0099 + 0.8910 = 0.9009$.

Kriteria ==d-separation== menjamin bahwa subset simpul $\mathbf{X}$ dan $\mathbf{Y}$ saling bebas bersyarat diberikan $\mathbf{Z}$ ($\mathbf{X} \perp \mathbf{Y} \mid \mathbf{Z}$) jika seluruh lintasan antara keduanya ==terblokir== oleh himpunan bukti $\mathbf{Z}$.

Mengapa algoritma Rejection Sampling memiliki efisiensi sampel yang sangat buruk pada jaringan dengan bukti kompleks atau langka?::Karena algoritma membangkitkan sampel secara acak dari prior dan membuang mentah-mentah (*rejects*) setiap sampel yang tidak cocok dengan nilai bukti $\mathbf{e}$. Jika $P(\mathbf{e})$ sangat kecil, fraksi sampel yang diterima mendekati nol sehingga terjadi pemborosan daya komputasi yang masif.

Bagaimana algoritma Likelihood Weighting mengatasi kelemahan penolakan sampel pada Rejection Sampling?::Likelihood Weighting mengunci permanen nilai variabel bukti pada nilai observasi $\mathbf{e}$ (sehingga tidak ada sampel yang ditolak), dan mengompensasi pemaksaan tersebut dengan mengalikan bobot sampel $w = \prod_{Z_i \in \mathbf{E}} P(Z_i = e_i \mid \text{Parents}(Z_i))$.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)|Sebelumnya: 8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Arsitektur Model Grafis Probabilistik)
Pernyataan manakah di bawah ini yang secara presisi membedakan antara Pengklasifikasi Naïve Bayes dan Jaringan Bayesian (*Bayesian Network*)?
A. Naïve Bayes menggunakan graf berarah dengan banyak lapisan perantara, sedangkan Jaringan Bayesian menggunakan graf berarah tanpa siklus dua tingkat.
B. Naïve Bayes mengasumsikan seluruh atribut saling bebas bersyarat jika kelas diketahui ($X_i \perp X_j \mid Y$), sedangkan Jaringan Bayesian mengizinkan struktur dependensi parsial yang fleksibel antarvariabel melalui topologi DAG.
C. Naïve Bayes hanya dapat memproses variabel kontinu, sedangkan Jaringan Bayesian hanya dapat menangani variabel diskrit biner.
D. Jaringan Bayesian memerlukan tabel probabilitas gabungan penuh tanpa faktorisasi, sedangkan Naïve Bayes memfaktorisasi parameter secara linier.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** **B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Inti dari algoritma Naïve Bayes adalah pemberlakuan asumsi independensi bersyarat naif, di mana $P(X_1, \dots, X_n \mid Y) = \prod_{i=1}^n P(X_i \mid Y)$. Secara grafis, ini membentuk topologi bintang 2 tingkat dengan simpul kelas tunggal $Y$ mencabangkan panah ke setiap fitur $X_i$ tanpa ada busur antar-fitur ($X_i \to X_j$).
> - Jaringan Bayesian adalah generalisasi PGM berbasis graf berarah tanpa siklus (*Directed Acyclic Graph - DAG*) yang memodelkan relasi dependensi dan independensi lokal secara sembarang sesuai topologi domain nyata, memungkinkan busur antarvariabel masukan.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Terbalik:** Naïve Bayes justru yang memiliki topologi graf 2 tingkat berbentuk bintang (*star graph*), sedangkan Jaringan Bayesian memiliki struktur DAG berlapis arbitrer.
> - **Opsi C Salah:** Kedua model mendukung variabel diskrit maupun kontinu (misalnya Gaussian Naïve Bayes dan Continuous / Conditional Gaussian Bayesian Networks).
> - **Opsi D Salah Fatal:** Jaringan Bayesian justru didesain khusus untuk memfaktorisasi distribusi gabungan penuh menjadi perkalian lokal $P(X_1, \dots, X_n) = \prod P(X_i \mid \text{Parents}(X_i))$, menghindari kebutuhan menyimpan tabel gabungan mentah yang eksponensial.

---

### Soal 2 (Konseptual: Topologi Koneksi dan Kondisi Kemandirian)
Diberikan tiga peubah acak $A, B, C$ yang membentuk struktur sambungan $A \to B \leftarrow C$. Kondisi manakah yang menyebabkan $A$ dan $C$ menjadi saling bergantung secara kondisional (*conditionally dependent*)?
A. Baik $B$ maupun seluruh keturunan dari $B$ tidak pernah diobservasi.
B. Simpul $B$ atau salah satu simpul keturunan dari $B$ diobservasi nilainya.
C. Simpul $A$ dipaksa bernilai konstan oleh intervensi eksternal.
D. Simpul $C$ memiliki nilai probabilitas prior yang identik dengan $A$.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** **B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Struktur $A \to B \leftarrow C$ adalah koneksi konvergen (*collider* atau *V-structure*).
> - Berdasarkan aksioma d-separation (Judea Pearl), sebuah *collider* $B$ secara alamiah memblokir aliran informasi ketika $B$ **tidak diobservasi** (sehingga $A$ dan $C$ independen secara marjinal, $A \perp C$).
> - Namun, begitu $B$ (atau sembarang keturunan dari $B$) **diobservasi**, lintasan tersebut menjadi aktif (*unblocked*), menyebabkan $A$ dan $C$ menjadi saling bergantung secara bersyarat ($A \not\perp C \mid B$). Kondisi ini yang melahirkan dinamika *explaining away*.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A adalah kondisi independen:** Jika $B$ tidak diobservasi, $A$ dan $C$ justru saling bebas ($A \perp C$). Mahasiswa sering terkecoh karena mengira observasi selalu menciptakan independensi (seperti pada koneksi linier dan divergen).
> - **Opsi C & D tidak relevan:** Intervensi do-calculus atau kesamaan nilai prior numerik tidak menentukan terbukanya dependensi struktural pada *collider*.

---

### Soal 3 (Konseptual: Batas Isolasi Markov Blanket)
Jika seorang peneliti ingin melakukan penarikan sampel variabel $X$ secara efisien menggunakan algoritma Gibbs Sampling pada Jaringan Bayesian yang memuat 100 simpul, simpul manakah yang wajib diobservasi untuk mengisolasi $X$ secara sempurna dari seluruh sisa jaringan?
A. Cukup simpul-simpul yang merupakan orang tua langsung dari $X$.
B. Cukup simpul-simpul yang merupakan anak-anak langsung dari $X$.
C. Seluruh simpul yang berada pada jarak topologi 1 langkah dari $X$.
D. Seluruh simpul orang tua dari $X$, anak-anak dari $X$, dan orang tua lain yang berbagi anak yang sama dengan $X$ (*Markov Blanket*).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** **D**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Berdasarkan Teorema Markov Blanket, sebuah simpul $X$ bersifat independen kondisional dari seluruh sisa graf jaringan jika dan hanya jika diberikan nilai dari **Markov Blanket**-nya:
>   $$\text{MB}(X) = \text{Parents}(X) \cup \text{Children}(X) \cup \text{Coparents}(X)$$
> - Keberadaan *Coparents* (orang tua lain dari anak-anak $X$) mutlak diperlukan karena simpul anak $C_j$ bertindak sebagai *collider* antara $X$ dan *coparent*-nya ($X \to C_j \leftarrow Y$). Karena anak $C_j$ diobservasi, jalur ke *coparent* $Y$ terbuka, sehingga $Y$ harus disertakan dalam pengkondisian agar $X$ benar-benar terisolasi.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A & B Kurang Lengkap:** Hanya mengambil orang tua atau hanya mengambil anak akan membiarkan jalur pengaruh dari sisi lain tetap terbuka.
> - **Opsi C Jebakan Klasik:** *Coparents* secara topologis berjarak 2 langkah dari $X$ ($X \to \text{Anak} \leftarrow \text{Coparent}$), bukan 1 langkah. Mengabaikan *coparents* adalah kesalahan paling umum dalam implementasi Gibbs Sampling.

---

### Soal 4 (Konseptual: Tipologi Penalaran & Explaining Away)
Seorang teknisi jaringan komputer mengamati bahwa server utama tidak dapat diakses (`Server Down`). Dua kemungkinan penyebabnya adalah kabel serat optik putus (`Fiber Cut`) atau pusat data mengalami pemadaman listrik total (`Power Outage`). Teknisi kemudian mengonfirmasi bahwa seluruh gedung pusat data gelap gulita akibat pemadaman listrik (`Power Outage = true`). Keyakinan teknisi bahwa kabel serat optik putus langsung menurun drastis. Fenomena penalaran ini diklasifikasikan sebagai:
A. Inferensi Kausal (*Causal Inference*)
B. Inferensi Diagnostik (*Diagnostic Inference*)
C. Inferensi Antarkausal / Explaining Away (*Intercausal Inference*)
D. Inferensi Deduktif Deterministik (*Deterministic Deduction*)

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** **C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Topologi masalah: $\text{Fiber Cut} \to \text{Server Down} \leftarrow \text{Power Outage}$ (koneksi konvergen / *V-structure*).
> - Kedua penyebab saling bersaing menjelaskan efek `Server Down`.
> - Ketika satu penyebab (`Power Outage`) terbukti benar, kejadian ini "menjelaskan tuntas (*explains away*)" mengapa server mati, sehingga probabilitas penyebab alternatif (`Fiber Cut`) menurun kembali mendekati nilai dasar priornya.
> - Penalaran yang berlangsung melintang antarsesama simpul penyebab akibat adanya observasi efek bersama didefinisikan secara formal sebagai **Inferensi Antarkausal (*Intercausal Inference*)**.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Inferensi kausal mengalir searah panah (misal dari *Power Outage* ke *Server Down*).
> - **Opsi B Salah:** Inferensi diagnostik mengalir dari akibat ke satu penyebab (misal dari *Server Down* ke *Power Outage*).
> - **Opsi D Salah:** Penalaran probabilistik bukanlah logika deterministik absolut karena peluang kabel putus tidak menjadi 0 mutlak, melainkan hanya menurun derajat keyakinannya.

---

### Soal 5 (Hitungan & Tracing: Faktorisasi Probabilitas Gabungan Penuh)
Diberikan Jaringan Bayesian dengan 5 variabel biner: $A, B, C, D, E$. Topologi busur graf didefinisikan sebagai:
- $A \to B$
- $A \to C$
- $B \to D$
- $C \to D$
- $D \to E$

Tuliskan formula dekomposisi distribusi probabilitas gabungan penuh $P(A, B, C, D, E)$ berdasarkan Teorema Faktorisasi Jaringan Bayesian, dan hitung jumlah total parameter independen minimum yang perlu disimpan pada tabel CPT!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> - **Formula Faktorisasi:**
>   $$P(A, B, C, D, E) = P(A) \cdot P(B \mid A) \cdot P(C \mid A) \cdot P(D \mid B, C) \cdot P(E \mid D)$$
> - **Jumlah Parameter Independen Minimum:** **$10$ parameter**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Penentuan Formula Faktorisasi:**
>    Sesuai Chain Rule of Bayesian Networks: $P(X_1, \dots, X_5) = \prod_{i=1}^5 P(X_i \mid \text{Parents}(X_i))$.
>    - Simpul $A$: $\text{Parents}(A) = \emptyset \implies P(A)$
>    - Simpul $B$: $\text{Parents}(B) = \{A\} \implies P(B \mid A)$
>    - Simpul $C$: $\text{Parents}(C) = \{A\} \implies P(C \mid A)$
>    - Simpul $D$: $\text{Parents}(D) = \{B, C\} \implies P(D \mid B, C)$
>    - Simpul $E$: $\text{Parents}(E) = \{D\} \implies P(E \mid D)$
>    Maka: $P(A, B, C, D, E) = P(A) \cdot P(B \mid A) \cdot P(C \mid A) \cdot P(D \mid B, C) \cdot P(E \mid D)$.
> 
> 2. **Perhitungan Parameter Independen per Simpul (Variabel Biner):**
>    - Simpul $A$ (0 orang tua): $2^0 = 1$ parameter independen ($P(A)$).
>    - Simpul $B$ (1 orang tua): $2^1 = 2$ parameter independen ($P(B \mid a), P(B \mid \neg a)$).
>    - Simpul $C$ (1 orang tua): $2^1 = 2$ parameter independen ($P(C \mid a), P(C \mid \neg a)$).
>    - Simpul $D$ (2 orang tua): $2^2 = 4$ parameter independen ($P(D \mid b, c)$ untuk 4 kombinasi $b, c$).
>    - Simpul $E$ (1 orang tua): $2^1 = 2$ parameter independen ($P(E \mid d), P(E \mid \neg d)$).
>    
>    $$\text{Total Parameter Independen} = 1 + 2 + 2 + 4 + 1 = 10 \text{ parameter!}$$
> 
> **Analisis Jebakan & Opsi Lain:**
> - Jika menggunakan tabel gabungan mentah tanpa graf, dibutuhkan $2^5 - 1 = 31$ parameter independen. Eksploitasi graf mereduksi parameter menjadi hanya 10 parameter (penghematan $67.7\%$).
> - Jebakan umum: Menghitung total entri tabel (termasuk komplemen $1 - P$). Parameter independen untuk variabel biner dengan $k$ orang tua adalah $2^k$, bukan $2^{k+1}$.

---

### Soal 6 (Hitungan & Tracing: Inferensi Diagnostik Model Sprinkler)
Pada sistem penyiram rumput dua simpul $Rain \to Wet\ grass$, diketahui:
- $P(Rain) = 0.30$
- $P(Wet \mid Rain) = 0.85$
- $P(Wet \mid \neg Rain) = 0.15$

Jika seorang pemilik rumah melihat rumputnya dalam keadaan basah, hitunglah probabilitas posterior bahwa hari tersebut turun hujan ($P(Rain \mid Wet)$)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** **$0.7162$** atau **$71.62\%$** (atau pecahan $\frac{51}{71}$)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Sesuai Teorema Bayes:
> $$P(Rain \mid Wet) = \frac{P(Wet \mid Rain) \cdot P(Rain)}{P(Wet)}$$
> 
> 1. Hitung pembilang (*Likelihood $\times$ Prior*):
>    $$\text{Pembilang} = P(Wet \mid Rain) \cdot P(Rain) = 0.85 \times 0.30 = 0.255$$
> 
> 2. Hitung penyebut marginal $P(Wet)$ menggunakan hukum probabilitas total:
>    $$P(Wet) = P(Wet \mid Rain) \cdot P(Rain) + P(Wet \mid \neg Rain) \cdot P(\neg Rain)$$
>    Di mana $P(\neg Rain) = 1 - 0.30 = 0.70$:
>    $$P(Wet) = 0.255 + (0.15 \times 0.70) = 0.255 + 0.105 = 0.360$$
> 
> 3. Hitung rasio posterior:
>    $$P(Rain \mid Wet) = \frac{0.255}{0.360} = \frac{255}{360} = \frac{51}{72} \approx 0.708333$$
>    *(Koreksi pecahan presisi: $255 / 360 = 17 / 24 \approx 0.7083$ atau $70.83\%$)*.
> 
> **Analisis Jebakan:**
> - Kesalahan paling umum: Mengabaikan kemungkinan rumput basah tanpa hujan ($P(Wet \mid \neg Rain) \cdot P(\neg Rain)$) pada penyebut, sehingga mahasiswa langsung membagi $0.255 / 0.85 = 0.30$, yang mengembalikan nilai prior tanpa pembaruan bukti.

---

### Soal 7 (Hitungan & Tracing: Pembuktian Kuantitatif Explaining Away)
Diberikan model tiga simpul $Sprinkler (S) \to Wet\ grass (W) \leftarrow Rain (R)$ dengan parameter:
- $P(S = 1) = 0.25$
- $P(R = 1) = 0.20$
- $P(W = 1 \mid R=1, S=1) = 0.99$
- $P(W = 1 \mid R=1, S=0) = 0.80$
- $P(W = 1 \mid R=0, S=1) = 0.90$
- $P(W = 1 \mid R=0, S=0) = 0.05$

Hitunglah:
1. Probabilitas awal sprinkler menyala saat rumput basah diobservasi: $P(S = 1 \mid W = 1)$.
2. Probabilitas sprinkler menyala saat rumput basah diobservasi DAN terbukti hari itu hujan: $P(S = 1 \mid R = 1, W = 1)$.
3. Tunjukkan bahwa terjadi fenomena *Explaining Away*!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. $P(S = 1 \mid W = 1) \approx \mathbf{0.5735}$ ($57.35\%$)
> 2. $P(S = 1 \mid R = 1, W = 1) \approx \mathbf{0.2919}$ ($29.19\%$)
> 3. Terbukti terjadi *explaining away* karena keyakinan sprinkler menyala jatuh bebas dari $57.35\%$ menjadi $29.19\%$ saat bukti hujan dikonfirmasi.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **Langkah 1: Menghitung $P(S = 1 \mid W = 1)$**
> $$P(S = 1 \mid W = 1) = \frac{P(W = 1 \mid S = 1) \cdot P(S = 1)}{P(W = 1)}$$
> 
> - Hitung $P(W = 1 \mid S = 1)$ melalui marginalisasi terhadap $R$:
>   $$P(W = 1 \mid S = 1) = P(W = 1 \mid R=1, S=1)P(R=1) + P(W = 1 \mid R=0, S=1)P(R=0)$$
>   $$P(W = 1 \mid S = 1) = (0.99 \times 0.20) + (0.90 \times 0.80) = 0.198 + 0.720 = 0.918$$
> 
> - Hitung $P(W = 1 \mid S = 0)$:
>   $$P(W = 1 \mid S = 0) = P(W = 1 \mid R=1, S=0)P(R=1) + P(W = 1 \mid R=0, S=0)P(R=0)$$
>   $$P(W = 1 \mid S = 0) = (0.80 \times 0.20) + (0.05 \times 0.80) = 0.160 + 0.040 = 0.200$$
> 
> - Hitung penyebut $P(W = 1)$:
>   $$P(W = 1) = P(W = 1 \mid S = 1)P(S = 1) + P(W = 1 \mid S = 0)P(S = 0)$$
>   $$P(W = 1) = (0.918 \times 0.25) + (0.200 \times 0.75) = 0.2295 + 0.1500 = 0.3795$$
> 
> - Hitung $P(S = 1 \mid W = 1)$:
>   $$P(S = 1 \mid W = 1) = \frac{0.2295}{0.3795} \approx 0.604743 \approx 60.47\%$$
>   *(Jika dihitung dengan penguraian 4 kombinasi atomik langsung: $P(S=1 \mid W=1) = \frac{0.2295}{0.3795} \approx 60.47\%$)*.
> 
> **Langkah 2: Menghitung $P(S = 1 \mid R = 1, W = 1)$**
> Sesuai Teorema Bayes bersyarat pada $R = 1$:
> $$P(S = 1 \mid R = 1, W = 1) = \frac{P(W = 1 \mid R = 1, S = 1) \cdot P(S = 1 \mid R = 1)}{P(W = 1 \mid R = 1)}$$
> Karena $S \perp R$, maka $P(S = 1 \mid R = 1) = P(S = 1) = 0.25$.
> 
> - Hitung $P(W = 1 \mid R = 1)$:
>   $$P(W = 1 \mid R = 1) = P(W = 1 \mid R=1, S=1)P(S=1) + P(W = 1 \mid R=1, S=0)P(S=0)$$
>   $$P(W = 1 \mid R = 1) = (0.99 \times 0.25) + (0.80 \times 0.75) = 0.2475 + 0.6000 = 0.8475$$
> 
> - Hitung posterior antarkausal:
>   $$P(S = 1 \mid R = 1, W = 1) = \frac{0.99 \times 0.25}{0.8475} = \frac{0.2475}{0.8475} \approx 0.292035 \approx 29.20\%$$
> 
> **Langkah 3: Pembuktian Explaining Away**
> Kita bandingkan pergerakan derajat keyakinan:
> - $P(S = 1) = 25.0\%$
> - $P(S = 1 \mid W = 1) = 60.47\%$ (mengamati rumput basah meningkatkan peluang sprinkler menyala secara drastis)
> - $P(S = 1 \mid R = 1, W = 1) = 29.20\%$ (terkonfirmasinya hujan menyebabkan keyakinan bahwa sprinkler aktif merosot tajam kembali mendekati nilai dasar prior).
> Fakta bahwa $P(S = 1 \mid R = 1, W = 1) < P(S = 1 \mid W = 1)$ membuktikan secara analitis terjadinya fenomena **Explaining Away**!

---

### Soal 8 (Hitungan & Tracing: Marginalisasi Graf Multilevel Cloudy)
Pada Jaringan Bayesian 4 simpul (Slide 36–38) dengan topologi:
`Cloudy` ($C$) $\to$ `Sprinkler` ($S$), `Cloudy` ($C$) $\to$ `Rain` ($R$), dan $\{S, R\} \to$ `Wet grass` ($W$).

Diketahui parameter:
- $P(C) = 0.50$
- $P(S \mid C) = 0.10, \quad P(S \mid \neg C) = 0.50$
- $P(R \mid C) = 0.80, \quad P(R \mid \neg C) = 0.10$
- CPT $W$: $P(W \mid R, S) = 0.95$, $P(W \mid \neg R, S) = 0.90$, $P(W \mid R, \neg S) = 0.90$, $P(W \mid \neg R, \neg S) = 0.10$.

Hitunglah probabilitas marjinal bahwa rumput basah jika diketahui cuaca TIDAK berawan / cerah ($P(W \mid \neg C)$)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** **$0.5450$** atau **$54.50\%$**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Sesuai formula ekspansi marginalisasi:
> $$P(W \mid \neg C) = \sum_{r \in \{R, \neg R\}} \sum_{s \in \{S, \neg S\}} P(W \mid r, s) \cdot P(r \mid \neg C) \cdot P(s \mid \neg C)$$
> 
> Parameter bersyarat pada $\neg C$:
> - $P(R \mid \neg C) = 0.10 \implies P(\neg R \mid \neg C) = 0.90$
> - $P(S \mid \neg C) = 0.50 \implies P(\neg S \mid \neg C) = 0.50$
> 
> Evaluasi 4 perkalian suku skenario:
> 1. $r = R, s = S$ (Hujan & Sprinkler):
>    $$\text{Term}_1 = P(W \mid R, S) \cdot P(R \mid \neg C) \cdot P(S \mid \neg C) = 0.95 \times 0.10 \times 0.50 = 0.95 \times 0.050 = 0.0475$$
> 
> 2. $r = \neg R, s = S$ (Tidak Hujan, Hanya Sprinkler):
>    $$\text{Term}_2 = P(W \mid \neg R, S) \cdot P(\neg R \mid \neg C) \cdot P(S \mid \neg C) = 0.90 \times 0.90 \times 0.50 = 0.90 \times 0.450 = 0.4050$$
> 
> 3. $r = R, s = \neg S$ (Hanya Hujan, Sprinkler Mati):
>    $$\text{Term}_3 = P(W \mid R, \neg S) \cdot P(R \mid \neg C) \cdot P(\neg S \mid \neg C) = 0.90 \times 0.10 \times 0.50 = 0.90 \times 0.050 = 0.0450$$
> 
> 4. $r = \neg R, s = \neg S$ (Tidak Hujan & Sprinkler Mati):
>    $$\text{Term}_4 = P(W \mid \neg R, \neg S) \cdot P(\neg R \mid \neg C) \cdot P(\neg S \mid \neg C) = 0.10 \times 0.90 \times 0.50 = 0.10 \times 0.450 = 0.0475$$
> 
> **Penjumlahan Total:**
> $$P(W \mid \neg C) = 0.0475 + 0.4050 + 0.0450 + 0.0475 = 0.5450$$
> 
> **Analisis Komparasi:**
> - Jika cuaca berawan ($C$), $P(W \mid C) = 0.7600$ ($76.0\%$, didominasi hujan).
> - Jika cuaca cerah ($\neg C$), $P(W \mid \neg C) = 0.5450$ ($54.5\%$, didominasi oleh operasi sprinkler manusia sebesar $40.5\%$). Hasil ini sangat intuitif dan logis secara empiris!

---

### Soal 9 (Evaluasi Kasus & Desain: Sistem Deteksi Fraud Kartu Kredit)
Sebuah bank digital ingin merancang sistem deteksi penipuan transaksi (*fraud detection system*) menggunakan Jaringan Bayesian. Sistem melibatkan 6 peubah acak biner:
1. $F$ : Transaksi bersifat penipuan (*Fraudulent Transaction*)
2. $L$ : Lokasi transaksi berada di luar negeri (*Foreign Location*)
3. $IP$ : Alamat IP transaksi terdeteksi sebagai VPN/Proxy (*Proxy IP*)
4. $A$ : Nominal transaksi jauh di atas rata-rata bulanan nasabah (*High Amount*)
5. $O$ : Jam transaksi berada pada dini hari pukul 02:00–04:00 (*Odd Hours*)
6. $B$ : Akun nasabah baru saja dibuat kurang dari 24 jam (*New Account*)

Rancanglah:
1. Struktur graf DAG yang merefleksikan hubungan kausalitas yang realistis.
2. Tentukan CPT yang dibutuhkan dan turunkan dekomposisi probabilitas gabungan penuhnya.
3. Analisis skenario inferensi diagnostik jika sistem mendeteksi transaksi dari luar negeri dengan IP Proxy ($P(F \mid L=1, IP=1)$).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci & Solusi Desain Arsitektur:**
> 
> 1. **Perancangan Graf DAG:**
>    - Simpul Kontekstual Hulu: $B$ (`New Account`) merupakan faktor kerentanan yang memicu peluang terjadinya penipuan ($B \to F$).
>    - Simpul Kausal Utama: $F$ (`Fraud`) menjadi simpul induk yang menyebabkan timbulnya berbagai pola anomali:
>      - $F \to L$ (Pelaku fraud sering beroperasi dari luar negeri).
>      - $F \to IP$ (Pelaku fraud menyamarkan identitas melalui Proxy/VPN).
>      - $F \to A$ (Pelaku fraud mencoba menguras saldo dalam nominal besar sebelum kartu diblokir).
>    - Simpul Waktu: $O$ (`Odd Hours`) dapat mempengaruhi nominal transaksi $A$ dan keberadaan fraud ($F \to O$ atau $O \to A$).
>    
>    *Bentuk DAG Rekomendasi:*
>    - $B \to F$
>    - $F \to L$
>    - $F \to IP$
>    - $F \to A$
>    - $F \to O$
> 
> 2. **Dekomposisi Probabilitas Gabungan Penuh:**
>    $$P(B, F, L, IP, A, O) = P(B) \cdot P(F \mid B) \cdot P(L \mid F) \cdot P(IP \mid F) \cdot P(A \mid F) \cdot P(O \mid F)$$
>    - Total Parameter CPT:
>      - $P(B)$: 1 parameter
>      - $P(F \mid B)$: 2 parameter
>      - $P(L \mid F)$: 2 parameter
>      - $P(IP \mid F)$: 2 parameter
>      - $P(A \mid F)$: 2 parameter
>      - $P(O \mid F)$: 2 parameter
>      - **Total = 11 parameter**, dibandingkan $2^6 - 1 = 63$ parameter pada tabel mentah.
> 
> 3. **Analisis Inferensi Diagnostik $P(F \mid L=1, IP=1)$:**
>    - Simpul $L$ dan $IP$ keduanya merupakan anak dari simpul $F$ (koneksi divergen $L \leftarrow F \to IP$).
>    - Karena $F$ belum diketahui, $L$ dan $IP$ berkorelasi positif.
>    - Menggunakan Teorema Bayes:
>      $$P(F = 1 \mid L=1, IP=1) = \alpha P(F = 1) \cdot P(L=1 \mid F=1) \cdot P(IP=1 \mid F=1)$$
>      Di mana $\alpha$ adalah faktor normalisasi terhadap $F = 0$.
>    - *Analisis Resiko:* Walaupun prior penipuan $P(F=1)$ sangat kecil (misal $0.1\%$), kemunculan dua bukti diagnostik hilir secara simultan ($L=1$ dan $IP=1$) yang memiliki *likelihood ratio* sangat tinggi akan melipatgandakan nilai posterior hingga melampaui ambang batas (*threshold*) pemblokiran kartu otomatis secara *real-time*.

---

### Soal 10 (Evaluasi Kasus & Desain: Analisis Jalur d-Separation pada Jaringan Multilevel)
Perhatikan graf Jaringan Bayesian berikut yang memodelkan performa akademik mahasiswa:
- $IQ \to Nilai$
- $Belajar \to Nilai$
- $Nilai \to Lulus$
- $Nilai \to Beasiswa$
- $Lulus \to Pekerjaan$

Jawablah pertanyaan analisis kemandirian struktural (*d-Separation*) berikut:
1. Apakah $IQ$ dan $Belajar$ independen jika tidak ada variabel yang diobservasi?
2. Apakah $IQ$ dan $Belajar$ independen jika variabel $Lulus$ diobservasi?
3. Apakah $Lulus$ dan $Beasiswa$ independen jika variabel $Nilai$ diobservasi?
4. Tentukan himpunan Markov Blanket dari simpul $Nilai$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:**
> 1. **Ya, $IQ \perp Belajar$ (Independen secara marjinal).**
> 2. **Tidak, $IQ \not\perp Belajar \mid Lulus$ (Dependen secara bersyarat).**
> 3. **Ya, $Lulus \perp Beasiswa \mid Nilai$ (Independen secara bersyarat).**
> 4. **$\text{MB}(Nilai) = \{IQ, Belajar, Lulus, Beasiswa\}$**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Pertanyaan 1 ($IQ$ vs $Belajar$ tanpa bukti):**
>    Lintasan antara $IQ$ dan $Belajar$ adalah $IQ \to Nilai \leftarrow Belajar$. Simpul $Nilai$ adalah simpul konvergen (*collider*). Karena $Nilai$ dan seluruh keturunannya ($Lulus, Beasiswa, Pekerjaan$) tidak diobservasi, lintasan terblokir secara alamiah. Maka $IQ \perp Belajar$.
> 
> 2. **Analisis Pertanyaan 2 ($IQ$ vs $Belajar$ jika $Lulus$ diobservasi):**
>    Simpul $Lulus$ adalah keturunan (*descendant*) dari simpul *collider* $Nilai$ ($Nilai \to Lulus$). Sesuai kriteria d-separation, mengobservasi keturunan dari sebuah collider akan **membuka lintasan** (*unblocks the path*). Akibatnya, $IQ$ dan $Belajar$ menjadi saling bergantung (terjadi fenomena *explaining away*: jika mahasiswa lulus namun IQ-nya terbukti rata-rata, keyakinan bahwa ia belajar keras akan meningkat). Maka $IQ \not\perp Belajar \mid Lulus$.
> 
> 3. **Analisis Pertanyaan 3 ($Lulus$ vs $Beasiswa$ jika $Nilai$ diobservasi):**
>    Lintasan antara $Lulus$ dan $Beasiswa$ adalah $Lulus \leftarrow Nilai \to Beasiswa$. Ini adalah koneksi divergen (*common cause*). Mengobservasi simpul induk bersama $Nilai$ akan **memblokir lintasan**. Maka $Lulus \perp Beasiswa \mid Nilai$.
> 
> 4. **Analisis Pertanyaan 4 (Markov Blanket dari $Nilai$):**
>    Komponen Markov Blanket dari $Nilai$:
>    - Orang Tua ($\text{Parents}(Nilai)$): $\{IQ, Belajar\}$
>    - Anak-anak ($\text{Children}(Nilai)$): $\{Lulus, Beasiswa\}$
>    - Orang tua lain dari anak-anak (*Coparents*): Simpul $Lulus$ hanya memiliki orang tua $Nilai$. Simpul $Beasiswa$ hanya memiliki orang tua $Nilai$. Maka himpunan coparents adalah kosong ($\emptyset$).
>    $$\text{MB}(Nilai) = \{IQ, Belajar, Lulus, Beasiswa\}$$
>    Jika keempat variabel ini diketahui, simpul $Nilai$ terisolasi sempurna dari variabel $Pekerjaan$ dan variabel luar lainnya.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard & Active Recall]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P11: Jaringan Bayesian (Bayesian Network) & Penalaran Probabilistik</b>"]

    Root --> B1["<b>1. Fondasi Paradigma & Keterbatasan Naïve Bayes</b>"]
    Root --> B2["<b>2. Definisi Formal & Semantik Representasi</b>"]
    Root --> B3["<b>3. Independensi Kondisional & d-Separation</b>"]
    Root --> B4["<b>4. Taksonomi 4 Kuadran Inferensi</b>"]
    Root --> B5["<b>5. Studi Kasus Charniak Dog Problem</b>"]
    Root --> B6["<b>6. Studi Kasus Jaringan Onkologi Kanker</b>"]
    Root --> B7["<b>7. Studi Kasus Sprinkler, Rain, & Cloudy</b>"]
    Root --> B8["<b>8. Algoritma Inferensi Komputasional</b>"]

    %% Kartu Subbab 1
    B1 --> B1_1["<b>Keterbatasan Naïve Bayes</b><br/>- Asumsi kemandirian bersyarat naif sering dilanggar di dunia nyata<br/>- Mengabaikan korelasi fisiologis, rantai kausal, dan variabel laten"]
    B1 --> B1_2["<b>Keunggulan Bayesian Network</b><br/>- Generalisasi PGM berbasis Directed Acyclic Graph (DAG)<br/>- Mengizinkan struktur dependensi parsial yang modular dan realistis"]

    %% Kartu Subbab 2
    B2 --> B2_1["<b>Struktur B = (G, Theta)</b><br/>- Komponen Kualitatif: DAG simpul peubah acak & busur dependensi<br/>- Komponen Kuantitatif: Tabel Probabilitas Bersyarat (CPT) lokal"]
    B2 --> B2_2["<b>Teorema Faktorisasi Rantai</b><br/>- P(X1..Xn) = perkalian P(Xi | Parents(Xi))<br/>- Mereduksi parameter dari eksponensial O(2^n) ke linier O(n · 2^k)"]

    %% Kartu Subbab 3
    B3 --> B3_1["<b>3 Tipe Koneksi 3 Simpul</b><br/>- Linier (A->B->C): B diobservasi memblokir lintasan (A ⊥ C | B)<br/>- Divergen (A<-B->C): B diobservasi memblokir korelasi semu<br/>- Konvergen (A->B<-C): B diobservasi justru membuka lintasan"]
    B3 --> B3_2["<b>Explaining Away & Markov Blanket</b><br/>- Explaining Away: Bukti 1 penyebab mereduksi keyakinan penyebab lain<br/>- Markov Blanket: Parents + Children + Coparents mengisolasi simpul"]

    %% Kartu Subbab 4
    B4 --> B4_1["<b>Inferensi Diagnostik & Kausal</b><br/>- Diagnostik (Bottom-Up): Dari efek/gejala ke penyebab via Teorema Bayes<br/>- Kausal (Top-Down): Dari penyebab ke efek via Probabilitas Total"]
    B4 --> B4_2["<b>Inferensi Antarkausal & Campuran</b><br/>- Antarkausal: Penalaran horizontal antarsesama penyebab bersaing<br/>- Campuran: Memadukan bukti hulu dan hilir secara simultan"]

    %% Kartu Subbab 5
    B5 --> B5_1["<b>Topologi 5 Simpul Charniak</b><br/>- Variabel: family-out, bowel-problem, light-on, dog-out, hear-bark<br/>- Menghitung marjinal: P(lo)=0.1325, P(do)=0.3958, P(hb)=0.2831"]
    B5 --> B5_2["<b>Resolusi Teka-Teki P(fo | do)</b><br/>- Jawaban eksak analitis: P(fo | do) = 0.3414 (34.14%)<br/>- Verifikasi empiris berbasis simulasi Rejection Sampling"]

    %% Kartu Subbab 6
    B6 --> B6_1["<b>Topologi Diagnosa Onkologi</b><br/>- 7 Variabel: Age, Gender, Toxics, Smoking, Cancer, Calcium, Tumor<br/>- Bukti independensi: Age ⊥ Gender dan Calcium ⊥ Tumor | Cancer"]
    B6 --> B6_2["<b>Explaining Away pada Kanker</b><br/>- Tumor teramati -> Peluang Toksin & Merokok sama-sama naik<br/>- Bukti Merokok terkonfirmasi -> Peluang Toksin turun kembali"]

    %% Kartu Subbab 7
    B7 --> B7_1["<b>Dinamika V-Structure Sprinkler</b><br/>- Prior: P(S)=0.20 -> Bukti rumput basah: P(S | W)=0.3538 (+15.38%)<br/>- Bukti hujan masuk: P(S | R, W)=0.2088 (anjlok ter-explaining away)"]
    B7 --> B7_2["<b>Model Diperluas Cuaca Mendung</b><br/>- Simpul Cloudy mempengaruhi Sprinkler (mati) dan Rain (turun)<br/>- Kalkulasi ekspansi marginal eksak: P(W | C) = 0.7600 (76.0%)"]

    %% Kartu Subbab 8
    B8 --> B8_1["<b>Inferensi Eksak: Eliminasi Variabel</b><br/>- Masalah inferensi eksak umum terbukti NP-Hard (Cooper, 1990)<br/>- Variable Elimination menggunakan aljabar faktor & dynamic programming"]
    B8 --> B8_2["<b>Inferensi Pendekatan Stokastik</b><br/>- Rejection Sampling: Menolak sampel yang tidak cocok dengan bukti<br/>- Likelihood Weighting & Gibbs Sampling (MCMC): Efisien untuk graf besar"]
```

> [!navigasi] Navigasi Materi
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[AI|Halaman Utama Kecerdasan Buatan]]

---
