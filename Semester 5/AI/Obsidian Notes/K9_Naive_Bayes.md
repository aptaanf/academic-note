---
title: "Naïve Bayes (Probabilistic Classification & Laplace Smoothing)"
course: "AI"
meeting: "K9"
tags:
  - course/ai
  - type/lecture-notes
  - semester-5
date_created: 2026-12-12
---

# K9: Naïve Bayes (Klasifikasi Probabilistik & Laplace Smoothing)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K8_Inference|K8: Inference (Logika Proposisi & First-Order Logic)]] | **Index Matkul:** [[AI|Halaman Utama AI]] | **Selanjutnya:** [[K10_Bayesian_Network|K10: Bayesian Network]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-9 membahas **Naïve Bayes Classifier** sebagai fondasi metode pembelajaran mesin probabilistik (*probabilistic machine learning*) yang menggabungkan **Teorema Bayes** dengan asumsi **independensi bersyarat antar-fitur (*conditional independence*)**. Pembahasan berawal dari kerangka kerja *Machine Learning* (*Learning* $\to$ *Model* $\to$ *Inference*), perbedaan frekuensi relatif dan distribusi peluang, **probabilitas bersyarat (*conditional probability*)**, serta penurunan **Bayes' Rule** untuk menghitung probabilitas posterior $P(\text{Outcome} \mid \text{Evidence})$. Selanjutnya, konsep diterapkan pada dua studi kasus nyata: **(1) Klasifikasi data tabular (*Play Golf*)** untuk skenario atribut tunggal dan multi-atribut dengan normalisasi posterior, serta **(2) Klasifikasi teks (*Spam Filtering*)** untuk mendeteksi **masalah frekuensi nol (*zero-frequency problem*)** dan mengatasinya melalui **Laplace / Additive Smoothing ($\alpha$)**. Modul ditutup dengan kontras filosofis antara pendekatan **Frequentist** ($P(\text{data} \mid \text{model})$) dan **Bayesian** ($P(\text{model} \mid \text{data})$).

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma Machine Learning & Fondasi Probabilitas|1. Paradigma Machine Learning & Fondasi Probabilitas]]
>   - [[#1.1 Konteks Sejarah, Model ML, & Spektrum Kecerdasan AI|1.1 Konteks Sejarah, Model ML, & Spektrum Kecerdasan AI]]
>   - [[#1.2 Frekuensi Relatif vs Distribusi Probabilitas|1.2 Frekuensi Relatif vs Distribusi Probabilitas]]
>   - [[#1.3 Probabilitas Bersyarat (Conditional Probability) & Aturan Perkalian|1.3 Probabilitas Bersyarat (Conditional Probability) & Aturan Perkalian]]
> - [[#2. Teorema Bayes & Formulasi Naïve Bayes Classifier|2. Teorema Bayes & Formulasi Naïve Bayes Classifier]]
>   - [[#2.1 Teorema Bayes (Bayes' Rule): Membalik Arah Inferensi|2.1 Teorema Bayes (Bayes' Rule): Membalik Arah Inferensi]]
>   - [[#2.2 Asumsi Independensi Bersyarat & Formulasi Naïve Bayes|2.2 Asumsi Independensi Bersyarat & Formulasi Naïve Bayes]]
>   - [[#2.3 Perbandingan Paradigma: Frequentist vs Bayesian|2.3 Perbandingan Paradigma: Frequentist vs Bayesian]]
> - [[#3. Studi Kasus 1: Klasifikasi Data Tabular (Play Golf)|3. Studi Kasus 1: Klasifikasi Data Tabular (Play Golf)]]
>   - [[#3.1 Dataset Pelatihan & Pembentukan Tabel Frekuensi/Likelihood|3.1 Dataset Pelatihan & Pembentukan Tabel Frekuensi/Likelihood]]
>   - [[#3.2 Inferensi Atribut Tunggal (Single-Feature Bayes)|3.2 Inferensi Atribut Tunggal (Single-Feature Bayes)]]
>   - [[#3.3 Inferensi Multi-Atribut (Multi-Feature Naïve Bayes) & Normalisasi|3.3 Inferensi Multi-Atribut (Multi-Feature Naïve Bayes) & Normalisasi]]
> - [[#4. Studi Kasus 2: Klasifikasi Teks (Spam Filtering) & Laplace Smoothing|4. Studi Kasus 2: Klasifikasi Teks (Spam Filtering) & Laplace Smoothing]]
>   - [[#4.1 Klasifikasi Email HAM vs SPAM (Model Bag-of-Words)|4.1 Klasifikasi Email HAM vs SPAM (Model Bag-of-Words)]]
>   - [[#4.2 Masalah Frekuensi Nol (Zero-Frequency Problem)|4.2 Masalah Frekuensi Nol (Zero-Frequency Problem)]]
>   - [[#4.3 Solusi Additive / Laplace Smoothing|4.3 Solusi Additive / Laplace Smoothing]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Paradigma Machine Learning & Fondasi Probabilitas

### 1.1 Konteks Sejarah, Model ML, & Spektrum Kecerdasan AI

Landasan teoretis inferensi probabilistik berakar dari karya **Reverend Thomas Bayes** (lahir di London sekitar 1701/1702, wafat di Kent tahun 1761), seorang pendeta Presbiterian dan matematikawan amatir. Makalah fundamentalnya mengenai probabilitas inversi berjudul *"An Essay towards solving a Problem in the Doctrine of Chances"* (*Bayes Theorem*) baru dipublikasikan secara anumerta pada tahun **1763** oleh sahabatnya, **Richard Price**.

Dalam kerangka kerja modern **Machine Learning (ML)**, sistem cerdas memisahkan fase pelatihan dari fase pengambilan keputusan dalam dua tahap utama:

```mermaid
flowchart LR
    D["Data Pelatihan"] --> L["Learning (Pelatihan)"]
    L --> M["Model Probabilistik"]
    M --> I["Inference (Inferensi)"]
    Q["Query / Data Uji"] --> I
    I --> P["Prediction (Prediksi Kelas)"]
```

1. **Fase *Learning*:** Mengolah **data historis** untuk membangun **model** statistik (pada Naïve Bayes berupa tabel probabilitas *prior* dan *likelihood*).
2. **Fase *Inference*:** Menerima masukan **query** baru ke dalam **model** untuk menghasilkan **prediction** (estimasi kelas paling mungkin).

Posisi pendekatan berbasis variabel probabilistik dalam spektrum kecerdasan buatan (*Artificial Intelligence*) diilustrasikan oleh peta arsitektur berikut:

![[ai-k9-ml-approach-spectrum-01.png]]

**Analisis Teknis Diagram (Spektrum Pendekatan AI & Machine Learning):**
- **Sumbu Horizontal (*Low-level* $\to$ *High-level Intelligence*):** Mengurutkan representasi agen dari yang paling reaktif hingga simbolik abstrak:
  1. **Reflex:** Agen bereaksi langsung terhadap persepsi saat ini tanpa memodelkan dunia internal (*low-level intelligence*).
  2. **States:** Pemodelan berbasis keadaan (*state-space*) seperti *Search Problems*, *Markov Decision Processes (MDP)*, dan *Adversarial Games*.
  3. **Variables:** Pemodelan berbasis relasi antar-variabel terstruktur seperti *Constraint Satisfaction Problems (CSP)* dan **Bayesian Networks** (serta *Naïve Bayes* sebagai kasus khususnya).
  4. **Logic:** Penalaran deduktif simbolik penuh (*high-level intelligence*, seperti *Propositional Logic* dan *First-Order Logic*).
- **Peran *Machine Learning*:** Menjembatani area *States* dan *Variables* dengan mempelajari parameter model langsung dari data observasi, alih-alih menulis aturan logika eksplisit secara manual.

### 1.2 Frekuensi Relatif vs Distribusi Probabilitas

Probabilitas dalam pemelajaran mesin diestimasi dari pengamatan empiris melalui **frekuensi relatif (*relative frequency*)**. Jika suatu kejadian muncul sebanyak $n_i$ kali dari total $N$ pengamatan, estimasi frekuensi relatifnya adalah:

$$f_i = \frac{n_i}{N}$$

*Keterangan:*
- $f_i$ : Frekuensi relatif (estimasi peluang empiris) untuk kategori/nilai ke-$i$.
- $n_i$ : Cacah kemunculan (*frequency*) nilai ke-$i$ pada sampel data.
- $N$ : Total seluruh pengamatan ($\sum_i n_i = N$).

![[ai-k9-frequency-distribution-02.png]]

**Analisis Teknis Gambar (Tabel Frekuensi Relatif & Histogram Distribusi Frekuensi):**
- **Panel Kiri (Tabel Data Diskrit *Chili*):** Dari total $N = 50$ pilihan responden terhadap tingkat kepedasan/nomor cabai $1$ sampai $7$, setiap frekuensi absolut ($13, 7, 5, 10, 7, 5, 3$) dikonversi menjadi frekuensi relatif ($0{,}26; 0{,}14; 0{,}10; 0{,}20; 0{,}14; 0{,}10; 0{,}06$) yang jumlah seluruhnya tepat sama dengan $1{,}00$.
- **Panel Kanan (Histogram *Frequency Distribution*):** Sumbu horizontal merepresentasikan interval nilai peubah acak, sedangkan sumbu vertikal menyatakan frekuensi pengamatan ($0$ hingga $60$). Batang histogram diskrit didekati oleh kurva mulus berbentuk lonceng (*bell-shaped density curve*), yang menunjukkan transisi konseptual dari **frekuensi sampel empiris** menuju **model distribusi probabilitas kontinu**.

### 1.3 Probabilitas Bersyarat (Conditional Probability) & Aturan Perkalian

**Probabilitas bersyarat (*conditional probability*)** mengukur peluang terjadinya suatu peristiwa $A$ dengan syarat peristiwa lain $B$ telah diketahui terjadi. Pertimbangkan tabel kontingensi populasi 100 individu berikut:

| Status / Gender | Female | Male | Total |
| :--- | :---: | :---: | :---: |
| **Teacher** | $8$ | $12$ | $20$ |
| **Student** | $32$ | $48$ | $80$ |
| **Total** | $40$ | $60$ | $100$ |

Secara formal, probabilitas bersyarat didefinisikan melalui dua persamaan simetris:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \qquad \text{dan} \qquad P(B \mid A) = \frac{P(A \cap B)}{P(A)}$$

*Keterangan:*
- $P(A \mid B)$ : Probabilitas bersyarat terjadinya kejadian $A$ apabila kejadian $B$ diketahui benar ($P(B) > 0$).
- $P(A \cap B)$ : Probabilitas gabungan (*joint probability*) terjadinya $A$ dan $B$ secara bersamaan.
- $P(A), P(B)$ : Probabilitas marjinal masing-masing kejadian $A$ dan $B$.

Pada tabel kontingensi di atas, peluang seseorang adalah *Teacher* jika diketahui ia *Male* adalah:

$$P(\text{Teacher} \mid \text{Male}) = \frac{P(\text{Teacher} \cap \text{Male})}{P(\text{Male})} = \frac{12 / 100}{60 / 100} = \frac{12}{60} = 0{,}2$$

Dari definisi di atas diturunkan **Aturan Perkalian (*Multiplication Rule*)** untuk menghitung probabilitas gabungan $P(X \cap Y)$ dalam dua kondisi:

1. **Kejadian Saling Bebas (*Independent Events*):** Terjadinya $Y$ tidak memengaruhi peluang $X$ ($P(X \mid Y) = P(X)$):
   $$P(X \cap Y) = P(X) \cdot P(Y)$$
2. **Kejadian Saling Bergantung (*Dependent Events*):** Peluang $X$ bergantung pada kejadian $Y$:
   $$P(X \cap Y) = P(Y) \cdot P(X \mid Y) = P(X) \cdot P(Y \mid X)$$

*Keterangan:*
- $X, Y$ : Dua kejadian atau peubah acak dalam ruang sampel yang sama.
- $P(X \cap Y)$ : Probabilitas irisan (*joint probability*) bahwa $X$ dan $Y$ terjadi bersamaan.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Teorema Bayes & Formulasi Naïve Bayes Classifier|Selanjutnya: 2. Teorema Bayes & Naïve Bayes]]

---

## 2. Teorema Bayes & Formulasi Naïve Bayes Classifier

### 2.1 Teorema Bayes (Bayes' Rule): Membalik Arah Inferensi

Dalam praktiknya, data pelatihan memudahkan kita mengukur $P(\text{Evidence} \mid \text{Outcome})$, namun saat pengujian kita justru ingin memprediksi kebalikannya: $P(\text{Outcome} \mid \text{Evidence})$. **Teorema Bayes (*Bayes' Rule*)** menjembatani transformasi arah inferensi bersyarat tersebut.

Karena $P(X \cap Y) = P(X \mid Y) \cdot P(Y) = P(Y \mid X) \cdot P(X)$, maka menyamakan kedua bentuk menghasilkan:

$$P(Y \mid X) = \frac{P(X \mid Y) \cdot P(Y)}{P(X)}$$

*Keterangan:*
- $P(Y \mid X)$ : **Posterior Probability** — peluang kelas/hipotesis $Y$ setelah bukti (*evidence*) $X$ teramati (*dicari pada data uji*).
- $P(X \mid Y)$ : **Likelihood** — peluang munculnya bukti $X$ jika kelas $Y$ benar (*diketahui dari data latih*).
- $P(Y)$ : **Prior Probability** — peluang awal kelas $Y$ sebelum melihat bukti apa pun.
- $P(X)$ : **Evidence / Marginal Likelihood** — peluang total kemunculan bukti $X$ di seluruh kelas.

```mermaid
flowchart LR
    K["Diketahui dari Data Latih<br/>P(X | Y) = P(X ∩ Y) / P(Y)<br/>(Evidence | Outcome)"] -->|"Transformasi via<br/>P(X ∩ Y) = P(X | Y)·P(Y)"| U["Diprediksi untuk Data Uji<br/>P(Y | X) = P(X | Y)·P(Y) / P(X)<br/>(Outcome | Evidence)"]
```

### 2.2 Asumsi Independensi Bersyarat & Formulasi Naïve Bayes

Ketika objek uji dideskripsikan oleh banyak fitur $\mathbf{X} = (X_1, X_2, \dots, X_n)$, menghitung probabilitas gabungan $P(X_1, X_2, \dots, X_n \mid Y=k)$ secara langsung membutuhkan data latih yang sangat besar (tumbuh eksponensial terhadap $n$).

**Naïve Bayes** menyederhanakan perhitungan ini dengan membuat **asumsi naif (*conditional independence assumption*)**: setiap fitur $X_1, X_2, \dots, X_n$ diasumsikan **saling bebas secara bersyarat (*conditionally independent*)** satu sama lain apabila nilai kelas $Y = k$ telah diketahui:

$$P(X_1, X_2, \dots, X_n \mid Y = k) = \prod_{i=1}^{n} P(X_i \mid Y = k) = P(X_1 \mid Y = k) \cdot P(X_2 \mid Y = k) \cdots P(X_n \mid Y = k)$$

> [!note] Definisi & Pembuktian Formal Independensi Bersyarat (*Conditional Independence*)
> Peubah acak $X$ dikatakan **bebas bersyarat** terhadap $Y$ diberikan $Z$ ($X \perp Y \mid Z$) jika dan hanya jika:
> $$P(X \mid Y, Z) = P(X \mid Z)$$
> (Artinya, jika $Z$ sudah diketahui, informasi tambahan mengenai $Y$ tidak lagi mengubah peluang $X$.)
>
> **Pembuktian ekuivalensi bentuk perkalian ($P(XY \mid Z) = P(X \mid Z)\,P(Y \mid Z) \implies P(X \mid Y, Z) = P(X \mid Z)$):**
> Dengan syarat $P(Y, Z) > 0$ (sehingga $P(Z) > 0$ dan $P(Y \mid Z) > 0$):
> $$
> \begin{aligned}
> P(X \mid Y, Z) &= \frac{P(X, Y, Z)}{P(Y, Z)} && \text{(definisi probabilitas bersyarat)} \\
> &= \frac{P(XY \mid Z)\,P(Z)}{P(Y \mid Z)\,P(Z)} && \text{(aturan perkalian: } P(A,B) = P(A\mid B)P(B)\text{)} \\
> &= \frac{P(XY \mid Z)}{P(Y \mid Z)} && \text{(sederhanakan } P(Z)\text{)} \\
> &= \frac{P(X \mid Z)\,P(Y \mid Z)}{P(Y \mid Z)} && \text{(substitusi } P(XY \mid Z) = P(X \mid Z)P(Y \mid Z)\text{)} \\
> &= P(X \mid Z) && \text{(terbukti)}
> \end{aligned}
> $$
> *(Sebaliknya, jika $P(X \mid Y, Z) = P(X \mid Z)$, maka $P(XY \mid Z) = P(X \mid Y, Z)\,P(Y \mid Z) = P(X \mid Z)\,P(Y \mid Z)$.)*

Dengan memasukkan asumsi tersebut ke Teorema Bayes, diperoleh formulasi **Naïve Bayes**:

$$P(Y = k \mid X_1, \dots, X_n) = \frac{P(X_1 \mid Y = k) \cdot P(X_2 \mid Y = k) \cdots P(X_n \mid Y = k) \cdot P(Y = k)}{P(X_1) \cdot P(X_2) \cdots P(X_n)}$$

*Keterangan:*
- $k$ : Indeks kelas target dari himpunan kelas yang mungkin pada variabel $Y$.
- $X_1, \dots, X_n$ : Fitur-fitur (atribut) masukan pada observasi yang ingin diklasifikasikan.
- $P(X_i \mid Y = k)$ : Probabilitas *likelihood* atribut ke-$i$ bernilai $X_i$ pada kelas $k$.
- $P(Y = k)$ : Probabilitas *prior* kelas $k$.
- Penyebut $P(X_1)\cdot P(X_2)\cdots P(X_n)$ : Faktor normalisasi (*probability of evidence*) yang bernilai **identik untuk seluruh kelas $k$** pada suatu observasi uji yang sama.

> [!tip] Implikasi Komputasional: Aturan Keputusan MAP
> Karena nilai penyebut (*Probability of Evidence*) selalu sama bagi setiap kandidat kelas $k$ saat membandingkan kelas untuk satu data uji yang sama, proses klasifikasi cukup memilih kelas dengan nilai pembilang (**Likelihood $\times$ Prior**) terbesar (*Maximum A Posteriori* / MAP):
> $$\hat{y} = \arg\max_{k} \; P(Y = k) \prod_{i=1}^{n} P(X_i \mid Y = k)$$
> Penyebut hanya dibutuhkan apabila kita ingin memperoleh nilai probabilitas posterior yang **ternormalisasi** (berjumlah $1$ di seluruh kelas), yakni dengan membagi skor tiap kelas terhadap jumlah skor seluruh kelas: $\sum_k P(Y=k) \prod_i P(X_i \mid Y=k)$.

### 2.3 Perbandingan Paradigma: Frequentist vs Bayesian

![[ai-k9-frequentist-vs-bayesian-08.png]]

**Analisis Teknis Ilustrasi (*Frequentist* vs *Bayesian Model*):**
- **Pendekatan *Frequentist* (Kiri):** Memfokuskan inferensi pada **likelihood data** terhadap parameter model yang dianggap tetap dan tidak diketahui, dirumuskan sebagai $P(\text{data} \mid \text{model})$. Parameter tidak memiliki distribusi peluang; kesimpulan ditarik murni dari frekuensi pengulangan eksperimen.
- **Pendekatan *Bayesian* (Kanan):** Memandang parameter/hipotesis model sebagai peubah yang memiliki ketidakpastian dan dapat diperbarui oleh bukti. Tujuan utamanya adalah mencari probabilitas posterior model diberikan data yang teramati, yakni $P(\text{model} \mid \text{data})$, melalui kombinasi **prior** dan **likelihood** menggunakan Teorema Bayes.

> [!navigasi] Navigasi Subbab
> [[#1. Paradigma Machine Learning & Fondasi Probabilitas|Sebelumnya: 1. Paradigma ML & Fondasi Probabilitas]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Studi Kasus 1: Klasifikasi Data Tabular (Play Golf)|Selanjutnya: 3. Studi Kasus 1 (Play Golf)]]

---

## 3. Studi Kasus 1: Klasifikasi Data Tabular (Play Golf)

### 3.1 Dataset Pelatihan & Pembentukan Tabel Frekuensi/Likelihood

Pertimbangkan dataset historis keputusan bermain golf (*Play Golf*) yang terdiri atas $N = 14$ catatan cuaca dengan 4 fitur kategorikal (**Outlook**, **Temp**, **Humidity**, **Windy**) dan 1 label biner (**Yes** / **No**):

| No | Outlook | Temp | Humidity | Windy | Play Golf |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | Rainy | Hot | High | False | No |
| 2 | Rainy | Hot | High | True | No |
| 3 | Overcast | Hot | High | False | Yes |
| 4 | Sunny | Mild | High | False | Yes |
| 5 | Sunny | Cool | Normal | False | Yes |
| 6 | Sunny | Cool | Normal | True | No |
| 7 | Overcast | Cool | Normal | True | Yes |
| 8 | Rainy | Mild | High | False | No |
| 9 | Rainy | Cool | Normal | False | Yes |
| 10 | Sunny | Mild | Normal | False | Yes |
| 11 | Rainy | Mild | Normal | True | Yes |
| 12 | Overcast | Mild | High | True | Yes |
| 13 | Overcast | Hot | Normal | False | Yes |
| 14 | Sunny | Mild | High | True | No |

Dari 14 baris data di atas diperoleh distribusi kelas **Prior**:
- $P(\text{Yes}) = \frac{9}{14} \approx 0{,}64$
- $P(\text{No}) = \frac{5}{14} \approx 0{,}36$

### 3.2 Inferensi Atribut Tunggal (Single-Feature Bayes)

Misalkan kita hanya mengamati satu fitur: **Outlook = Sunny**, dan ingin menghitung $P(\text{Yes} \mid \text{Sunny})$ serta $P(\text{No} \mid \text{Sunny})$.

![[ai-k9-golf-single-feature-03.png]]

**Analisis Teknis Diagram (Atribut Tunggal `Outlook = Sunny`):**
- **Frequency Table $\to$ Likelihood Table:** Untuk atribut `Outlook`, cacah kemunculan pada kelas `Yes` (total $9$) adalah `Sunny=3, Overcast=4, Rainy=2`; sedangkan pada kelas `No` (total $5$) adalah `Sunny=2, Overcast=0, Rainy=3`. Membagi tiap sel dengan total kolomnya menghasilkan tabel *likelihood* $P(x \mid c)$, sedangkan membagi total baris dengan $14$ menghasilkan probabilitas marjinal $P(x)$.
- **Perhitungan Posterior untuk Kelas `Yes`:**
  - *Likelihood:* $P(\text{Sunny} \mid \text{Yes}) = \frac{3}{9} \approx 0{,}33$
  - *Prior:* $P(\text{Yes}) = \frac{9}{14} \approx 0{,}64$
  - *Evidence:* $P(\text{Sunny}) = \frac{5}{14} \approx 0{,}36$
  $$P(\text{Yes} \mid \text{Sunny}) = \frac{P(\text{Sunny} \mid \text{Yes}) \cdot P(\text{Yes})}{P(\text{Sunny})} = \frac{\frac{3}{9} \times \frac{9}{14}}{\frac{5}{14}} = \frac{3}{5} = 0{,}60$$
- **Perhitungan Posterior untuk Kelas `No`:**
  - *Likelihood:* $P(\text{Sunny} \mid \text{No}) = \frac{2}{5} = 0{,}40$
  - *Prior:* $P(\text{No}) = \frac{5}{14} \approx 0{,}36$
  - *Evidence:* $P(\text{Sunny}) = \frac{5}{14} \approx 0{,}36$
  $$P(\text{No} \mid \text{Sunny}) = \frac{P(\text{Sunny} \mid \text{No}) \cdot P(\text{No})}{P(\text{Sunny})} = \frac{\frac{2}{5} \times \frac{5}{14}}{\frac{5}{14}} = \frac{2}{5} = 0{,}40$$
- **Catatan Ketelitian Numerik:** Pada slide tertulis `0.33 × 0.64 ÷ 0.36 = 0.60` karena menggunakan hasil pecahan eksak ($\frac{3}{5} = 0{,}60$); apabila dihitung langsung dengan angka desimal terbulat hasilnya $\approx 0{,}5867$. Karena $P(\text{Yes} \mid \text{Sunny}) = 0{,}60 > P(\text{No} \mid \text{Sunny}) = 0{,}40$, prediksi untuk hari cerah (*Sunny*) adalah **Yes**.

### 3.3 Inferensi Multi-Atribut (Multi-Feature Naïve Bayes) & Normalisasi

Sekarang pertimbangkan kueri multi-fitur lengkap:
$$\mathbf{X} = (\text{Outlook}=\text{Rainy}, \; \text{Temp}=\text{Cool}, \; \text{Humidity}=\text{High}, \; \text{Windy}=\text{True})$$

![[ai-k9-golf-multifeature-04.png]]

**Analisis Teknis Diagram (Tabel Frekuensi, Tabel Likelihood, & Klasifikasi Multi-Atribut):**

Berdasarkan seluruh 14 baris dataset latih, tabel frekuensi dan *likelihood* untuk keempat atribut dirangkum sebagai berikut:

| Atribut | Nilai | Freq (`Yes`) | Freq (`No`) | Likelihood $P(x \mid \text{Yes})$ | Likelihood $P(x \mid \text{No})$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Outlook** | Sunny | $3$ | $2$ | $3/9$ | $2/5$ |
| | Overcast | $4$ | $0$ | $4/9$ | $0/5$ |
| | Rainy | $2$ | $3$ | **$2/9$** | **$3/5$** |
| **Humidity** | High | $3$ | $4$ | **$3/9$** | **$4/5$** |
| | Normal | $6$ | $1$ | $6/9$ | $1/5$ |
| **Temp.** | Hot | $2$ | $2$ | $2/9$ | $2/5$ |
| | Mild | $4$ | $2$ | $4/9$ | $2/5$ |
| | Cool | $3$ | $1$ | **$3/9$** | **$1/5$** |
| **Windy** | False | $6$ | $2$ | $6/9$ | $2/5$ |
| | True | $3$ | $3$ | **$3/9$** | **$3/5$** |

**Langkah 1: Hitung Skor Tak Ternormalisasi (*Unnormalized Posterior*, Pembilang Bayes):**

$$
\begin{aligned}
\text{Skor}(\text{Yes} \mid \mathbf{X}) &\propto P(\text{Rainy} \mid \text{Yes}) \times P(\text{Cool} \mid \text{Yes}) \times P(\text{High} \mid \text{Yes}) \times P(\text{True} \mid \text{Yes}) \times P(\text{Yes}) \\
&= \frac{2}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{9}{14} \\
&= \frac{162}{30618} = \frac{1}{189} \approx 0{,}00529
\end{aligned}
$$

$$
\begin{aligned}
\text{Skor}(\text{No} \mid \mathbf{X}) &\propto P(\text{Rainy} \mid \text{No}) \times P(\text{Cool} \mid \text{No}) \times P(\text{High} \mid \text{No}) \times P(\text{True} \mid \text{No}) \times P(\text{No}) \\
&= \frac{3}{5} \times \frac{1}{5} \times \frac{4}{5} \times \frac{3}{5} \times \frac{5}{14} \\
&= \frac{180}{8750} = \frac{9}{437{,}5} \approx 0{,}02057
\end{aligned}
$$

**Langkah 2: Normalisasi Probabilitas Posterior:**

Agar kedua probabilitas berjumlah $1$, bagi masing-masing skor dengan jumlah total keduanya ($0{,}02057 + 0{,}00529 = 0{,}02586$):

$$P(\text{Yes} \mid \mathbf{X}) = \frac{0{,}00529}{0{,}02057 + 0{,}00529} \approx 0{,}2046 \approx 0{,}2$$

$$P(\text{No} \mid \mathbf{X}) = \frac{0{,}02057}{0{,}02057 + 0{,}00529} \approx 0{,}7954 \approx 0{,}8$$

*Keterangan:*
- $\mathbf{X}$ : Vektor bukti dengan empat nilai fitur $(\text{Rainy}, \text{Cool}, \text{High}, \text{True})$.
- $\propto$ : Sebanding (*proportional to*), menandakan penyebut $P(\mathbf{X})$ dihilangkan sementara sebelum tahap normalisasi.
- **Keputusan Prediksi:** Karena $P(\text{No} \mid \mathbf{X}) \approx 0{,}8 > P(\text{Yes} \mid \mathbf{X}) \approx 0{,}2$, model memprediksi **Play Golf = No**.

> [!question] Apakah urutan dari variabel memengaruhi hasil Naïve Bayes?
> **Tidak berpengaruh.** Karena Naïve Bayes mengasumsikan seluruh fitur $X_1, \dots, X_n$ saling bebas bersyarat terhadap kelas $Y$ dan operator perkalian bilangan real bersifat **komutatif** ($a \times b = b \times a$), menukar urutan perkalian atribut (`Outlook, Temp, Humidity, Windy` vs urutan acak lainnya) akan selalu menghasilkan nilai probabilitas posterior yang **identik**.

> [!navigasi] Navigasi Subbab
> [[#2. Teorema Bayes & Formulasi Naïve Bayes Classifier|Sebelumnya: 2. Teorema Bayes & Naïve Bayes]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Studi Kasus 2: Klasifikasi Teks (Spam Filtering) & Laplace Smoothing|Selanjutnya: 4. Spam Filtering & Laplace Smoothing]]

---

## 4. Studi Kasus 2: Klasifikasi Teks (Spam Filtering) & Laplace Smoothing

### 4.1 Klasifikasi Email HAM vs SPAM (Model Bag-of-Words)

Pada klasifikasi teks berbasis model *Multinomial / Bag-of-Words* Naïve Bayes, sebuah dokumen/email dimodelkan sebagai himpunan kemunculan kata (*word tokens*).

![[ai-k9-spam-filtering-case-05.png]]

**Analisis Teknis Diagram (Klasifikasi Email *HAM* vs *SPAM*):**
- **Probabilitas *Prior* Dokumen:** Dari korpus latih berisi $100$ email ($72$ *HAM*, $28$ *SPAM*), diperoleh:
  $$P(\text{Ham}) = \frac{72}{100} = 0{,}72 \qquad \text{dan} \qquad P(\text{Spam}) = \frac{28}{100} = 0{,}28$$
- **Tabel Distribusi Kata (*Word Likelihood*):**
  - Pada kelompok *HAM*, frekuensi 5 kata utama (*Friend=86, Rich=41, Money=79, Beach=80, Office=75*) berjumlah $361$ kemunculan (slide mencantumkan tajuk total kata $717$ termasuk kata lain; rasio probabilitas tabel `86/361 = 0.238227`, dst.).
  - Pada kelompok *SPAM*, frekuensi 5 kata tersebut (*Friend=63, Rich=36, Money=97, Beach=53, Office=92*) berjumlah $341$ kemunculan (tajuk total kata $741$; rasio tabel `63/341 = 0.184751`, dst.).
- **Klasifikasi Email Uji (`Friend, Rich, Beach, Money`):**
  Menggunakan nilai ilustrasi yang dicantumkan pada sisi kanan slide:
  - $\text{Skor}(\text{Ham}) = 0{,}72 \times 0{,}34 \times 0{,}02 \times 0{,}38 \times 0{,}10 = 0{,}000186 \text{ (ilustrasi slide: } 0{,}00094\text{)}$
  - $\text{Skor}(\text{Spam}) = 0{,}28 \times 0{,}04 \times 0{,}67 \times 0{,}11 \times 0{,}13 = 0{,}000107 \text{ (ilustrasi slide: } 0{,}00001\text{)}$
  - Karena nilai posterior untuk kelas *HAM* jauh melampaui *SPAM*, email baru tersebut diklasifikasikan sebagai **HAM**.

### 4.2 Masalah Frekuensi Nol (Zero-Frequency Problem)

Kelemahan fatal muncul ketika sebuah kata di dalam email uji **tidak pernah muncul sama sekali** pada salah satu kelas di data pelatihan.

![[ai-k9-zero-frequency-problem-06.png]]

**Analisis Teknis Diagram (*Zero-Frequency Problem*):**
- **Skenario Data Baru:** Korpus *HAM* memiliki total $263$ kata (semua 5 kata muncul $\ge 3$ kali), sedangkan korpus *SPAM* memiliki total $243$ kata dengan frekuensi kata **`Office` $= 0$**.
- **Email Uji Baru:** Memuat kata `Office, Rich, Rich, Money`. Perhatikan kata `Rich` yang muncul 2 kali dikalikan 2 kali dalam produk *likelihood*.
- **Dampak Perkalian Nol:**
  - Pada kelas **HAM**:
    $$P(H) \cdot P(\text{Office}\mid H) \cdot P(\text{Rich}\mid H)^2 \cdot P(\text{Money}\mid H) = 0{,}72 \times 0{,}28 \times 0{,}01 \times 0{,}01 \times 0{,}03 \approx 0{,}00000091$$
  - Pada kelas **SPAM** (walaupun kata `Rich` dan `Money` sangat dominan di *SPAM*, dengan $P(\text{Rich}\mid S) \approx 0{,}24$ dan $P(\text{Money}\mid S) \approx 0{,}37$):
    $$P(S) \cdot P(\text{Office}\mid S) \cdot P(\text{Rich}\mid S)^2 \cdot P(\text{Money}\mid S) = 0{,}28 \times \mathbf{0} \times 0{,}24 \times 0{,}24 \times 0{,}37 = \mathbf{0{,}0}$$
- **Implikasi Teknis:** Karena satu suku $P(\text{Office} \mid \text{Spam}) = 0$, seluruh informasi probabilistik dari fitur lain (`Rich`, `Rich`, `Money`) langsung **hangus menjadi nol ($0{,}0$)**. Akibatnya sistem secara keliru memprediksi email *spam* yang mencolok tersebut sebagai **HAM**. Fenomena ini dikenal sebagai **Zero-Frequency Problem**.

### 4.3 Solusi Additive / Laplace Smoothing

Untuk mencegah probabilitas nol menghapus seluruh informasi dari fitur lainnya, diterapkan teknik **Additive Smoothing** atau **Laplace Smoothing** dengan menambahkan konstanta semu (*pseudocount*) $\alpha$ (lazimnya $\alpha = 1$, dikenal sebagai *add-one smoothing*) pada setiap frekuensi kata di seluruh kelas:

$$\hat{P}(w_i \mid c) = \frac{\text{count}(w_i, c) + \alpha}{N_c + \alpha \lvert V \rvert}$$

*Keterangan:*
- $\hat{P}(w_i \mid c)$ : Estimasi probabilitas *likelihood* kata $w_i$ pada kelas $c$ setelah penghalusan (*smoothing*).
- $\text{count}(w_i, c)$ : Frekuensi kemunculan kata $w_i$ pada seluruh dokumen berlabel kelas $c$.
- $N_c$ : Total jumlah kemunculan kata pada kelas $c$ sebelum *smoothing* ($N_{\text{Ham}} = 263$, $N_{\text{Spam}} = 243$).
- $\lvert V \rvert$ : Ukuran kosakata (*vocabulary size*), yakni banyaknya kata unik yang diamati ($\lvert V \rvert = 5$: *Friend, Rich, Money, Beach, Office*).
- $\alpha$ : Parameter penghalusan (*smoothing parameter*, $\alpha > 0$; pada *Laplace smoothing* standar $\alpha = 1$).

![[ai-k9-laplace-smoothing-07.png]]

**Analisis Teknis Diagram (Penerapan *Laplace Smoothing* $\alpha = 1$):**
- **Pembaruan Tabel Frekuensi:** Setiap sel `Count` ditambah $+1$, sehingga total kata tiap kelas bertambah sebesar $\alpha \lvert V \rvert = 1 \times 5 = 5$:
  - **HAM:** Total kata meningkat dari $263 \to 268$. Contoh: `Rich` menjadi $3+1=4$ ($4/268 = 0{,}014925$).
  - **SPAM:** Total kata meningkat dari $243 \to 248$. Kata `Office` yang semula $0$ kini menjadi $0+1=1$, menghasilkan probabilitas non-nol:
    $$\hat{P}(\text{Office} \mid \text{Spam}) = \frac{0 + 1}{243 + 5} = \frac{1}{248} \approx 0{,}004032$$
- **Rekalkulasi Email Uji (`Office, Rich, Rich, Money`):**
  - **HAM:** $0{,}72 \times 0{,}28 \times 0{,}01 \times 0{,}01 \times 0{,}04 \approx \mathbf{0{,}0000017}$
  - **SPAM:** $0{,}28 \times 0{,}004 \times 0{,}25 \times 0{,}25 \times 0{,}39 \approx \mathbf{0{,}000029}$
- **Kesimpulan:** Setelah probabilitas nol dieliminasi oleh *Laplace Smoothing*, bobot kata `Rich` dan `Money` yang kuat pada kelas *SPAM* kembali berperan sehingga skor *SPAM* ($0{,}000029$) jauh lebih tinggi dibanding *HAM* ($0{,}0000017$). Klasifikasi email berhasil dikoreksi secara akurat menjadi **SPAM**.

> [!tip] Generalisasi ke Fitur Tabular Kategorikal
> Pada data tabular dengan banyak atribut kategorikal (misal pada Soal UAS 2025), ukuran kosakata $\lvert V \rvert$ digantikan oleh jumlah kategori unik $K_i$ milik atribut ke-$i$:
> $$\hat{P}(x_i \mid c) = \frac{\text{count}(x_i, c) + \alpha}{N_c + \alpha K_i}$$
> dengan $N_c$ adalah total baris pelatihan pada kelas $c$.

> [!navigasi] Navigasi Subbab
> [[#3. Studi Kasus 1: Klasifikasi Data Tabular (Play Golf)|Sebelumnya: 3. Studi Kasus 1 (Play Golf)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Esai Interaktif (Arsip UAS AI 2021, 2023, &amp; 2025)
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **4 soal esai** salinan langsung dari naskah UAS:
> 1. **Soal 1 (UAS 2021):** Probabilitas bersyarat &amp; Teorema Bayes pada tabel pengujian ELISA HIV ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **NAÏVE BAYES** Soal No. 2).
> 2. **Soal 2 (UAS 2025):** Klasifikasi pertumbuhan tanaman jagung dengan **Naive Bayes &amp; Laplace Smoothing ($\alpha = 1$)** (*SOAL UAS YHY*, Soal No. 1), lengkap dengan tabel *likelihood* terverifikasi dan kalkulator posterior interaktif.
> 3. **Soal 3 (UAS 2023):** Klasifikasi tabel biner ($a, b, c \to K$) dengan **Naive Bayes Classifier** untuk $P(K=1 \mid a=1 \land b=1 \land c=0)$ dan $P(K=0 \mid a=1 \land b=1)$ ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal YHY** Soal No. 2).
> 4. **Soal 4 (UAS 2021):** Pembuktian formal **independensi bersyarat (*conditional independence*)** dari $P(XY \mid Z) = P(X \mid Z)P(Y \mid Z)$ menjadi $P(X \mid Y, Z) = P(X \mid Z)$ ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **NAÏVE BAYES** Soal No. 1).

![[K9_Naive_Bayes_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K9_Naive_Bayes_Soal.html`](../Soal/K9_Naive_Bayes_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Studi Kasus 2: Klasifikasi Teks (Spam Filtering) & Laplace Smoothing|Sebelumnya: 4. Spam Filtering & Laplace Smoothing]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K9: Naïve Bayes (Klasifikasi Probabilistik)</b>"]

    Root --> B1["<b>1. Fondasi Probabilitas & ML</b>"]
    Root --> B2["<b>2. Teorema & Formulasi Naïve Bayes</b>"]
    Root --> B3["<b>3. Kasus Tabular (Play Golf)</b>"]
    Root --> B4["<b>4. Kasus Teks & Laplace Smoothing</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Alur Model Machine Learning</b><br/>- Learning: data latih membentuk model<br/>- Inference: query uji menghasilkan prediksi<br/>- Posisi pada spektrum Variables di AI"]
    B1 --> B1_2["<b>Probabilitas Bersyarat & Perkalian</b><br/>- P(A|B) = P(A ∩ B) / P(B)<br/>- Independent: P(X ∩ Y) = P(X) · P(Y)<br/>- Dependent: P(X ∩ Y) = P(Y) · P(X|Y)"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Teorema Bayes & Asumsi Naif</b><br/>- Membalik P(X|Y) menjadi P(Y|X)<br/>- Posterior = (Likelihood × Prior) / Evidence<br/>- Fitur diasumsikan saling bebas bersyarat"]
    B2 --> B2_2["<b>Frequentist vs Bayesian</b><br/>- Frequentist memodelkan P(data | model)<br/>- Bayesian memodelkan P(model | data)<br/>- Penyebut Evidence konstan saat MAP"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Tabel Frekuensi & Likelihood</b><br/>- Hitung Prior P(Yes)=9/14, P(No)=5/14<br/>- Ubah cacah fitur jadi rasio P(xi | c)<br/>- Kalikan seluruh likelihood fitur dengan prior"]
    B3 --> B3_2["<b>Normalisasi & Invariansi Urutan</b><br/>- Bagi skor tiap kelas dengan total skor<br/>- Contoh Play Golf: P(No|X)=0.8 vs P(Yes|X)=0.2<br/>- Urutan fitur tidak ubah hasil (komutatif)"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Zero-Frequency Problem</b><br/>- Kata baru bernilai count(w, c) = 0<br/>- Perkalian dengan 0 melenyapkan skor kelas<br/>- Memicu kesalahan prediksi pada Spam Filter"]
    B4 --> B4_2["<b>Laplace / Additive Smoothing</b><br/>- Tambah α=1 ke tiap cacah kata dan α|V| ke total<br/>- Menjamin semua likelihood bernilai > 0<br/>- Memulihkan prediksi akurat ke kelas SPAM"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[AI|Halaman Utama AI]]
