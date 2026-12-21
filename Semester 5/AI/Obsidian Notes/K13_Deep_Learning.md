---
title: "Deep Learning (Representasi Hierarkis, Generatif vs Diskriminatif, & Taksonomi)"
course: "AI"
meeting: "K13"
tags:
  - course/ai
  - type/lecture-notes
  - semester-5
date_created: 2026-12-13
---

# K13: Deep Learning & Review Pembangunan Sistem AI

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K12_Neural_Network|K12: Artificial Neural Network (Perceptron, MLP, & Backpropagation)]] | **Index Matkul:** [[AI|Halaman Utama AI]] | **Selanjutnya:** [[AI|Ringkasan Akhir Modul AI]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-13 diawali dengan **review menyeluruh siklus pembangunan sistem AI** (*Learning* $\to$ *Testing* $\to$ *Deploying*), pemisahan dataset menjadi *Training*, *Validation*, dan *Testing*, serta kurva **Bias–Variance Trade-off** dalam mencapai generalisasi optimal. Pembahasan kemudian masuk ke paradigma **Deep Learning (DL)** sebagai sub-bidang *Machine Learning* yang melakukan **pembelajaran representasi hierarkis (*end-to-end learning*)** secara otomatis—terinspirasi oleh arsitektur berlapis **Ventral Visual Stream** pada korteks visual otak ($V1 \to V2 \to V4 \to \text{TEO/TE}$). Selanjutnya dibedah dikotomi **Model Diskriminatif** ($P(y \mid \mathbf{x})$) vs **Model Generatif** ($P(\mathbf{x} \mid y)$ dan sintesis sampel baru pada **GAN/VAE/GMM**), serta **Taksonomi Teknik Deep Learning** menurut Sarker (2021) beserta ekosistem aplikasi dan *framework* industrinya.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Review Siklus Pembangunan Sistem AI & Generalisasi Model|1. Review Siklus Pembangunan Sistem AI & Generalisasi Model]]
>   - [[#1.1 Tiga Tahap Pembangunan Sistem AI & Pembagian Dataset|1.1 Tiga Tahap Pembangunan Sistem AI & Pembagian Dataset]]
>   - [[#1.2 Trade-off Bias–Variance & Kurva Generalisasi|1.2 Trade-off Bias–Variance & Kurva Generalisasi]]
> - [[#2. Paradigma Deep Learning & Pembelajaran Representasi Hierarkis|2. Paradigma Deep Learning & Pembelajaran Representasi Hierarkis]]
>   - [[#2.1 Hubungan AI, Machine Learning, & Deep Learning (Simple vs Deep NN)|2.1 Hubungan AI, Machine Learning, & Deep Learning (Simple vs Deep NN)]]
>   - [[#2.2 Traditional ML vs End-to-End Hierarchical Feature Learning|2.2 Traditional ML vs End-to-End Hierarchical Feature Learning]]
>   - [[#2.3 Inspirasi Neurosains: Korteks Visual Primer & Ventral Visual Stream|2.3 Inspirasi Neurosains: Korteks Visual Primer & Ventral Visual Stream]]
> - [[#3. Model Diskriminatif vs Model Generatif|3. Model Diskriminatif vs Model Generatif]]
>   - [[#3.1 Formulasi Matematis & Perbedaan Konseptual|3.1 Formulasi Matematis & Perbedaan Konseptual]]
>   - [[#3.2 Contoh Model Generatif Modern: GMM/EM & Generative Adversarial Network (GAN)|3.2 Contoh Model Generatif Modern: GMM/EM & Generative Adversarial Network (GAN)]]
> - [[#4. Taksonomi Teknik, Aplikasi, & Ekosistem Deep Learning|4. Taksonomi Teknik, Aplikasi, & Ekosistem Deep Learning]]
>   - [[#4.1 Taksonomi Tiga Cabang Teknik Deep Learning (Sarker, 2021)|4.1 Taksonomi Tiga Cabang Teknik Deep Learning (Sarker, 2021)]]
>   - [[#4.2 Domain Aplikasi, Tren AI, & Framework Deep Learning|4.2 Domain Aplikasi, Tren AI, & Framework Deep Learning]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Review Siklus Pembangunan Sistem AI & Generalisasi Model

### 1.1 Tiga Tahap Pembangunan Sistem AI & Pembagian Dataset

Membangun sistem kecerdasan buatan yang siap digunakan di dunia nyata (*production-ready*) menempuh tiga tahap terpisah yang menjaga agar evaluasi kinerja selalu objektif:

![[ai-k13-building-ai-system-process-01.png]]

```mermaid
flowchart LR
    A["1. LEARNING (Development)<br/>Training & Dev Sets → Model + Cross Validation"] --> B["2. TESTING (Test)<br/>Test Set → Learned Model → Evaluation"]
    B --> C["3. DEPLOYING (Production)<br/>New Unseen Data → Deployed Model → Prediction"]
```

**Analisis Teknis Diagram (Alur Sistem AI & Pemisahan Dataset):**
1. **Tahap *Learning* (*Development*):** Memanfaatkan data historis (*Training & Dev Sets*) untuk melatih parameter **Model** dan menyetel hiperparameter berulang kali menggunakan *Validation / Cross-Validation*.
2. **Tahap *Testing* (*Test*):** Menguji **Learned Model** yang sudah dikunci terhadap *Test Set* yang belum pernah dilihat saat pelatihan guna mengukur metrik evaluasi secara jujur.
3. **Tahap *Deploying* (*Production*):** Menjalankan **Deployed Model** pada data baru (*New Data*) di lapangan untuk menghasilkan prediksi bagi pengguna akhir.

Pembagian data berlabel (*Labeled Data*) ke dalam tiga partisi terisolasi ditunjukkan lebih rinci berikut ini:

![[ai-k13-train-val-test-split-02.png]]

**Analisis Teknis Alur Data (Train – Validation – Test):**
- **Training Data (`1. train`):** Dipakai langsung oleh algoritme *Machine Learning* untuk mengoptimalkan bobot internal model.
- **Validation Data (`2. parameter tuning and validation metrics`):** Digunakan secara iteratif untuk memilih model terbaik, menentukan arsitektur/hiperparameter (*learning rate*, jumlah layer, regularisasi), serta mendeteksi dini tanda-tanda *overfitting*.
- **Testing Data (`3. performance evaluation`):** Hanya dipakai satu kali di akhir untuk mengevaluasi daya generalisasi model final terhadap data luar (*unseen data*) tanpa kebocoran informasi.

### 1.2 Trade-off Bias–Variance & Kurva Generalisasi

Tujuan utama pembelajaran mesin bukanlah meminimalkan kesalahan di data latih (*training error*), melainkan meminimalkan **kesalahan generalisasi (*generalization error*)** pada data baru. Kesalahan prediksi rata-rata pada suatu titik uji dapat didekomposisi secara matematis menjadi tiga komponen:

$$\text{Generalization Error} = \text{Bias}^2 + \text{Variance} + \sigma_{\text{noise}}^2$$

*Keterangan:*
- $\text{Bias}^2$ : Kesalahan akibat asumsi model terlalu sederhana (*high bias* gagal menangkap pola kurva sejati).
- $\text{Variance}$ : Sensitivitas model terhadap fluktuasi acak (*noise*) di dataset latih (*high variance* berubah drastis jika sampel latih berubah).
- $\sigma_{\text{noise}}^2$ : Derau intrinsik tak terhindarkan (*irreducible error*) pada fenomena dunia nyata.

![[ai-k13-bias-variance-generalization-03.png]]

**Analisis Teknis Grafik (*Capacity vs Bias–Variance–Generalization Error*):**
- **Sumbu Horizontal (*Capacity*) & Sumbu Vertikal (*Error*):** Sumbu mendatar menyatakan kompleksitas/kapasitas model (misalnya derajat polinomial atau jumlah parameter jaringan), sedangkan sumbu tegak menyatakan tingkat galat.
- **Zona *Underfitting* (Kiri):** Kapasitas terlalu rendah $\implies$ **Bias tinggi**, *variance* rendah (plot kiri-tengah: garis lurus gagal mengikuti lengkungan data), menyebabkan *generalization error* tinggi.
- **Zona *Overfitting* (Kanan):** Kapasitas berlebihan $\implies$ Bias rendah, tetapi **Variance tinggi** (plot kiri-atas: kurva bergerigi mengikuti setiap titik *noise*), sehingga *generalization error* kembali melonjak tajam.
- **Titik *Optimal Capacity* (Garis Putus-Putus Tengah):** Titik keseimbangan (*low bias, low variance*) di mana kurva *generalization error* mencapai minimum global (plot kanan-atas: kurva kuadratik halus mengikuti tren sejati data).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Paradigma Deep Learning & Pembelajaran Representasi Hierarkis|Selanjutnya: 2. Paradigma Deep Learning]]

---

## 2. Paradigma Deep Learning & Pembelajaran Representasi Hierarkis

### 2.1 Hubungan AI, Machine Learning, & Deep Learning (Simple vs Deep NN)

Secara konseptual dan historis, **Deep Learning (DL)** merupakan sub-bidang spesifik dari **Machine Learning (ML)**, yang selanjutnya merupakan sub-bidang dari **Artificial Intelligence (AI)**:

$$\text{Deep Learning} \subset \text{Machine Learning} \subset \text{Artificial Intelligence}$$

![[ai-k13-ai-ml-dl-hierarchy-04.png]]

**Analisis Teknis Evolusi Tiga Lingkaran Konsentris:**
- **Artificial Intelligence (1950-an+):** Payung besar sistem yang meniru kecerdasan manusia, mulai dari pencarian simbolik dan gim papan hingga sistem pakar berbasis aturan.
- **Machine Learning (1980-an+):** Sub-himpunan AI yang berfokus pada algoritme yang belajar dari data tanpa diprogram aturan eksplisit (misal *spam filter* berbasis fitur manual).
- **Deep Learning (2010-an+):** Sub-himpunan ML yang menggunakan **jaringan saraf tiruan berlapis banyak (*deep multi-layer architectures*)** untuk mempelajari representasi data kompleks secara langsung (misal pengenalan citra dan visi komputer modern).

Secara arsitektural, perbedaan antara **Simple Neural Network** dan **Deep Learning Neural Network** terletak terutama pada **kedalaman *hidden layers*** serta kapasitas representasinya:

![[ai-k13-simple-nn-vs-deep-nn-11.png]]

| Aspek Perbandingan | Simple / Shallow Neural Network | Deep Learning Neural Network |
| :--- | :--- | :--- |
| **Jumlah *Hidden Layer*** | Umumnya hanya **1 *hidden layer*** (atau sangat dangkal). | Memiliki **banyak *hidden layers*** (*deep architecture*: puluhan hingga ratusan lapis). |
| **Ekstraksi Fitur** | Sering bergantung pada fitur rancangan manusia (*handcrafted features*) sebelum masuk ke jaringan. | **End-to-end feature learning**: lapisan awal hingga akhir mengekstrak fitur secara otomatis dan bertingkat. |
| **Kompleksitas Pola** | Terbatas pada pemetaan terstruktur berdimensi relatif kecil–menengah. | Unggul memodelkan data tak terstruktur berdimensi tinggi (citra, audio, teks, video). |
| **Kebutuhan Data & Komputasi** | Dapat dilatih dengan dataset lebih kecil dan CPU standar. | Membutuhkan data berskala besar serta akselerasi komputasi tinggi (GPU/TPU). |

### 2.2 Traditional ML vs End-to-End Hierarchical Feature Learning

Keunggulan fundamental *Deep Learning* dibanding *Machine Learning* tradisional terletak pada hilangnya ketergantungan pada rekayasa fitur manual (*handcrafted feature engineering*):

![[ai-k13-ml-vs-dl-pipeline-05.png]]

- **Traditional Machine Learning:** Manusia/pakar domain harus merancang ekstraktor fitur secara manual (`handcrafted features`, misal tepi SIFT, HOG, atau statistik warna), baru kemudian algoritme ML melatih *classifier* di atas fitur tersebut.
- **Deep ("End-to-End") Learning:** Data mentah (misal piksel gambar mobil atau kucing) langsung masuk ke jaringan berlapis yang secara serentak mempelajari **ekstraksi fitur hierarkis + klasifikasi** dalam satu alur optimasi *end-to-end*.

![[ai-k13-hierarchical-feature-learning-06.png]]

**Analisis Teknis Hierarki Fitur Visual (*Input Pixels $\to$ Objects*):**
1. **Low-Level Features (Lapisan Awal):** Detektor dasar yang belajar mengenali orientasi garis, tepi (*edges*), kontras gelap-terang, dan sudut sederhana.
2. **Mid-Level Features (Lapisan Tengah):** Mengombinasikan tepi menjadi pola tekstur (*textures*), motif berulang, dan bagian geometri lokal.
3. **High-Level Features (Lapisan Dalam):** Merakit tekstur menjadi komponen/bagian objek utuh (*parts*, seperti jendela, kipas angin, meja, atau kabinet).
4. **Trainable Classifier & Output:** Mengagregasi representasi tingkat tinggi tersebut menjadi keputusan kelas objek secara keseluruhan (*objects*, misal ruang tamu atau dapur).

### 2.3 Inspirasi Neurosains: Korteks Visual Primer & Ventral Visual Stream

Arsitektur hierarkis *Deep Learning* (khususnya *Convolutional Neural Network* / CNN) terinspirasi langsung dari sistem penglihatan biologis mamalia di otak:
- **Dua Jalur Pemrosesan Korteks Visual:**
  1. **Dorsal Pathway ($V1 \to V2 \to MT \to \text{Parietal lobe}$):** Memproses lokasi spasial dan aksi (*"where / how"*).
  2. **Ventral Pathway ($V1 \to V2 \to V4 \to \text{Temporal lobe / IT}$):** Mengenali karakteristik dan identitas objek (*"what"*).

![[ai-k13-ventral-visual-stream-07.png]]

**Analisis Teknis Diagram (*Ventral Visual Stream* $\text{V1} \to \text{TE}$):**
- **Sumbu Vertikal (Hirarki Area Korteks):** Pemrosesan visual bergerak bertahap dari `Retina` $\to$ `LGN` $\to$ `V1` $\to$ `V2` $\to$ `V4` $\to$ `TEO` $\to$ `TE` (korteks inferotemporal).
- **Tiga Besaran yang Meningkat Secara Monoton:**
  - **Complexity:** Meningkat dari garis berorientasi sederhana ($V1$), kontur lengkung ($V2$), tekstur/pola ($V4$), hingga pengenalan objek utuh seperti wajah monyet, bunga, teko, atau balon ($TE$).
  - **Latency:** Waktu respons meningkat bertahap dari $40\text{–}60\text{ ms}$ ($V1$) hingga $80\text{–}100\text{ ms}$ ($TE$).
  - **Receptive Field (RF) Size:** Luas bidang tangkap visual tiap neuron membesar dari sangat sempit $0{,}5^\circ\text{–}1{,}5^\circ$ di $V1$ hingga mencakup hampir seluruh pandangan $2{,}5^\circ\text{–}70^\circ$ di $TE$—analog dengan membesarnya *effective receptive field* pada lapisan konvolusi + *pooling* yang semakin dalam di CNN.

> [!navigasi] Navigasi Subbab
> [[#1. Review Siklus Pembangunan Sistem AI & Generalisasi Model|Sebelumnya: 1. Review Siklus Sistem AI & Generalisasi]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Model Diskriminatif vs Model Generatif|Selanjutnya: 3. Model Diskriminatif vs Generatif]]

---

## 3. Model Diskriminatif vs Model Generatif

### 3.1 Formulasi Matematis & Perbedaan Konseptual

Dalam pemelajaran mesin dan *Deep Learning*, algoritme klasifikasi dan pemodelan probabilistik terbagi ke dalam dua pendekatan besar:

![[ai-k13-discriminative-vs-generative-08.png]]

**Analisis Teknis Diagram (*Generative* vs *Discriminative Model*):**
- **Discriminative Model (Sisi Kanan):** Langsung mempelajari **batas keputusan (*decision boundary*)** atau probabilitas bersyarat posterior **$P(y \mid \mathbf{x})$** yang memisahkan kelas-kelas data. Untuk data baru, model langsung mengevaluasi batas ambang $T$:
  $$y = \begin{cases} 0, & \text{jika } P(y \mid \mathbf{x}) \le T \\ 1, & \text{lainnya} \end{cases}$$
- **Generative Model (Sisi Kiri):** Mempelajari **distribusi pembangkit data masing-masing kelas $P(\mathbf{x} \mid y)$** (atau distribusi gabungan $P(\mathbf{x}, y) = P(\mathbf{x} \mid y) P(y)$). Saat mengklasifikasikan objek baru, model mengevaluasi kelas mana yang paling mungkin menghasilkan fitur tersebut ($\arg\max_y P(\mathbf{x} \mid y)$ atau posterior via Bayes), dan **karena memodelkan distribusi datanya, model ini juga mampu menghasilkan (*generate*) sampel sintetis baru**.

| Dimensi Perbandingan | Discriminative Models | Generative Models |
| :--- | :--- | :--- |
| **Objek Pemodelan** | Probabilitas bersyarat $P(y \mid \mathbf{x})$ atau fungsi pemisah langsung antar-kelas. | Distribusi gabungan $P(\mathbf{x}, y)$ atau *likelihood* kelas $P(\mathbf{x} \mid y)$ beserta *prior* $P(y)$. |
| **Kemampuan Utama** | Klasifikasi/regresi langsung dengan akurasi batas keputusan tinggi. | Klasifikasi sekaligus **pembangkitan data baru** (*sampling*), estimasi densitas, dan penanganan data tak berlabel. |
| **Daftar Algoritme Baku** | *k-Nearest Neighbors (k-NN)*, *Logistic Regression*, *Support Vector Machines (SVM)*, *Decision Trees*, *Random Forest*, *Maximum-Entropy Markov Models*, *Conditional Random Fields (CRF)*, dan *Neural Networks* standar (MLP/CNN/RNN). | *Linear Discriminant Analysis*, *Gaussian Mixture Model (GMM)*, *Hidden Markov Model (HMM)*, *Probabilistic Context-Free Grammar*, *Bayesian Network* (**Naïve Bayes**, *Autoregressive model*), *Latent Dirichlet Allocation (LDA)*, *Boltzmann Machine* (RBM, DBN), *Variational Autoencoder (VAE)*, dan *Generative Adversarial Network (GAN)*. |

> [!note] Catatan Kritis Konsistensi Taksonomi Slide
> Pada salah satu slide ilustrasi terpisah sempat muncul label *"Naïve Bayes Discriminative Model"*, namun pada slide taksonomi komparatif resmi ditegaskan bahwa **Bayesian Network (termasuk Naïve Bayes)** tergolong **Generative Model** karena memodelkan *likelihood* pembangkit fitur $P(x_i \mid y)$ dan *prior* $P(y)$ sebelum menerapkan Teorema Bayes.

### 3.2 Contoh Model Generatif Modern: GMM/EM & Generative Adversarial Network (GAN)

Selain pendekatan klasik berbasis campuran distribusi Gaussian yang dilatih dengan **EM (*Expectation-Maximization*) Algorithm** (mengestimasi parameter *mean* dan *variance* tiap klaster/kelas), *Deep Learning* memperkenalkan arsitektur generatif mendalam seperti **Variational Autoencoder (VAE)** dan **Generative Adversarial Network (GAN)**:

![[ai-k13-gan-architecture-09.png]]

**Analisis Teknis Skema GAN (*Generative Adversarial Network*):**
- **Latent Noise Input ($z$):** Sampel vektor acak diambil dari distribusi sederhana yang diketahui, yakni **Unit Gaussian** $z \sim \mathcal{N}(0, I)$.
- **Jaringan Generator ($G$):** Mentransformasikan vektor laten $z$ menjadi sampel data tiruan yang membentuk distribusi keluaran **$\hat{p}(x)$**.
- **Optimasi Loss Adversarial:** Distribusi hasil generasi $\hat{p}(x)$ dibandingkan terhadap distribusi data nyata **$p(x)$** (dilatih bersama jaringan *Discriminator* yang membedakan data asli vs sintetis), menghasilkan sinyal **Loss** untuk terus memperbaiki kualitas *Generator* hingga sampel tiruan tampak realistis dan tak terbedakan dari data asli.

> [!navigasi] Navigasi Subbab
> [[#2. Paradigma Deep Learning & Pembelajaran Representasi Hierarkis|Sebelumnya: 2. Paradigma Deep Learning]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Taksonomi Teknik, Aplikasi, & Ekosistem Deep Learning|Selanjutnya: 4. Taksonomi, Aplikasi, & Framework]]

---

## 4. Taksonomi Teknik, Aplikasi, & Ekosistem Deep Learning

### 4.1 Taksonomi Tiga Cabang Teknik Deep Learning (Sarker, 2021)

Mengacu pada survei komprehensif *Iqbal H. Sarker (2021)*, teknik *Deep Learning* diklasifikasikan ke dalam **tiga kategori utama**:

![[ai-k13-dl-taxonomy-sarker-10.png]]

**Analisis Teknis Taksonomi Tiga Cabang DL:**
1. **Discriminative (*Supervised*):** Berfokus pada tugas klasifikasi dan prediksi terawasi:
   - **MLP (*Multilayer Perceptron*):** Jaringan *fully connected* untuk data tabular.
   - **CNN (*Convolutional Neural Network*):** Spesialis data grid spasial (citra/video) dengan operasi konvolusi dan *pooling*.
   - **RNN (*Recurrent Neural Network*):** Spesialis data sekuensial/deret waktu, dengan varian utama ber-memori gerbang: **LSTM** (*Long Short-Term Memory*), **Bi-LSTM** (*Bidirectional LSTM*), dan **GRU** (*Gated Recurrent Unit*).
2. **Generative (*Unsupervised*):** Berfokus pada pembelajaran representasi tanpa label, reduksi dimensi, dan generasi data:
   - **GAN** (*Generative Adversarial Network*).
   - **AE (*Autoencoder*):** Beserta varian **SAE** (*Sparse AE*), **DAE** (*Denoising AE*), **CAE** (*Contractive/Convolutional AE*), dan **VAE** (*Variational AE*).
   - **SOM** (*Self-Organizing Map* / *Kohonen Network*), **RBM** (*Restricted Boltzmann Machine*), serta **DBN** (*Deep Belief Network* dengan varian **AE-DBN** dan **RBM-DBN**).
3. **Hybrid Learning and Others:** Memadukan beberapa arsitektur atau paradigma:
   - Arsitektur gabungan seperti **CNN+LSTM** (ekstraksi spasial + pemodelan sekuensial), **GAN+CNN**, dan **AE+SVM**.
   - **DTL (*Deep Transfer Learning*):** Memanfaatkan kembali bobot model pra-latih (*pretrained*) ke domain target baru.
   - **DRL (*Deep Reinforcement Learning*):** Menggabungkan *Deep Learning* dengan *Reinforcement Learning* dalam varian **Model-based** maupun **Model-free**.

Selain ketiga cabang tersebut, katalog arsitektur *Neural Network* modern (*Asimov Institute*) juga mencakup arsitektur khusus lanjutan seperti **Deep Residual Network (DRN / ResNet)** dengan *skip connections*, **Attention Network (AN)** (cikal bakal arsitektur *Transformer*), **Capsule Network (CN)**, **Neural Turing Machine (NTM)**, dan **Differentiable Neural Computer (DNC)**.

### 4.2 Domain Aplikasi, Tren AI, & Framework Deep Learning

1. **Aplikasi Nyata *Deep Learning*:** Mencakup lebih dari 14 sektor strategis, antara lain *Natural Language Processing (NLP)*, *Opinion Mining & Sentiment Analysis*, *Visual Recognition & Object Detection*, *Speech Recognition*, *Healthcare and Medical System*, *Robotics*, *IoT Applications & Smart Cities*, *Cybersecurity & Anomaly Detection*, *Recommendation Systems*, *Virtual Assistants*, *Business Intelligence*, *Stock Market Analysis*, *Smart Agriculture*, hingga *Entertainment & Games*.
2. **Posisi dalam *Gartner Hype Cycle for AI (2023)*:** Menunjukkan kematangan berbagai teknologi pendukung dari *Innovation Trigger* (*Neuro-Symbolic AI*, *Causal AI*, *Prompt Engineering*), *Peak of Inflated Expectations* (*Generative AI*, *Foundation Models*), *Trough of Disillusionment* (*Edge AI*, *Knowledge Graphs*), hingga *Slope of Enlightenment* menuju *Plateau of Productivity* (*Computer Vision*, *Autonomous Vehicles*, *Cloud AI Services*).
3. **Ekosistem *Framework* & Pustaka *Deep Learning*:** Pengembangan model modern ditopang oleh pustaka komputasi graf dan diferensiasi otomatis seperti **PyTorch**, **TensorFlow**, **Keras**, **Caffe / Caffe2**, **Torch**, **Chainer**, **Deeplearning4j**, **Microsoft Cognitive Toolkit (CNTK)**, **Apache MXNet**, dan **Theano**.

> [!navigasi] Navigasi Subbab
> [[#3. Model Diskriminatif vs Model Generatif|Sebelumnya: 3. Model Diskriminatif vs Generatif]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Esai Interaktif (Arsip UAS AI 2021 &amp; UAS AI 2023)
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **2 soal esai** salinan langsung (*copy-paste* persis) dari arsip soal UAS:
> 1. **Soal 1 (UAS 2021):** Perbedaan Neural Network dan Deep Learning ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **Neural Network dan Deep Learning** Soal No. 2).
> 2. **Soal 2 (UAS 2023):** Soal gabungan *Neural Network &amp; Deep Learning* — khususnya poin **c** (*underfitting &amp; overfitting*) dan poin **d** (*perbedaan Machine Learning &amp; Deep Learning* beserta ilustrasi), serta poin **a&ndash;b** Perceptron ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal KPR** Soal No. 4).

![[K13_Deep_Learning_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K13_Deep_Learning_Soal.html`](../Soal/K13_Deep_Learning_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Taksonomi Teknik, Aplikasi, & Ekosistem Deep Learning|Sebelumnya: 4. Taksonomi, Aplikasi, & Framework]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K13: Deep Learning & Review Sistem AI</b>"]

    Root --> B1["<b>1. Siklus AI & Generalisasi</b>"]
    Root --> B2["<b>2. Paradigma & Inspirasi DL</b>"]
    Root --> B3["<b>3. Diskriminatif vs Generatif</b>"]
    Root --> B4["<b>4. Taksonomi & Ekosistem DL</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Pipeline Sistem AI</b><br/>- Train (latih), Validation (tuning), Test (evaluasi)<br/>- Tiga fase: Learning → Testing → Deploying<br/>- Cegah kebocoran data uji ke pelatihan"]
    B1 --> B1_2["<b>Trade-off Bias–Variance</b><br/>- Underfitting: kapasitas rendah, bias tinggi<br/>- Overfitting: kapasitas berlebih, variance tinggi<br/>- Optimal capacity minimalkan generalization error"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Hierarki AI ⊃ ML ⊃ DL</b><br/>- Simple NN: 1 hidden layer, butuh fitur manual<br/>- Deep NN: banyak hidden layer, end-to-end learning<br/>- Ekstraksi fitur bertingkat: Edges → Textures → Objects"]
    B2 --> B2_2["<b>Korteks Visual (Ventral Stream)</b><br/>- Jalur V1 → V2 → V4 → TEO/TE kenali objek<br/>- Kompleksitas, latensi, & RF size makin membesar<br/>- Menjadi inspirasi desain arsitektur CNN"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Discriminative Models</b><br/>- Pelajari batas keputusan / P(y | x) langsung<br/>- Contoh: SVM, Logistic Regression, RF, MLP, CNN<br/>- Optimal untuk klasifikasi terawasi langsung"]
    B3 --> B3_2["<b>Generative Models</b><br/>- Pelajari P(x | y) atau distribusi gabungan P(x,y)<br/>- Contoh: Naïve Bayes, GMM/EM, HMM, VAE, GAN<br/>- Mampu membangkitkan sampel baru dari noise z"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Taksonomi Sarker (2021)</b><br/>- Discriminative: MLP, CNN, RNN (LSTM, Bi-LSTM, GRU)<br/>- Generative: GAN, AE (SAE/DAE/CAE/VAE), RBM, DBN<br/>- Hybrid: CNN+LSTM, DTL (Transfer), DRL (RL)"]
    B4 --> B4_2["<b>Aplikasi & Framework</b><br/>- NLP, Computer Vision, Medis, Robotik, Keamanan<br/>- Framework utama: PyTorch, TensorFlow, Keras<br/>- Arsitektur lanjut: ResNet, Attention, Capsule"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[AI|Halaman Utama AI]]
