# -*- coding: utf-8 -*-
import os

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

content = """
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
"""

with open(target_path, "a", encoding="utf-8") as f:
    f.write(content)

print("Subbab 1 and 2 appended successfully.")
