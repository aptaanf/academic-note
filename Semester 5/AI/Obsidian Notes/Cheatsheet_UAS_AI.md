---
title: "Cheatsheet Master UAS Kecerdasan Buatan (K8–K13)"
course: "AI"
tags:
  - course/ai
  - cheatsheet
  - rangkuman
  - uas
  - semester-5
date_created: 2026-12-13
---

# Cheatsheet Master UAS: Kecerdasan Buatan (K8–K13)

> [!abstract] Navigasi Cepat Antar-Bab
> - [[#Peta Cepat Soal Ujian → Teknik & Rumus|Peta Cepat Soal Ujian]]
> - [[#K8: Inference (PL, FOL, Resolusi, FC & BC)|K8: Inference]] (`[[K8_Inference|Catatan]]` · [`Soal HTML`](../Soal/K8_Inference_Soal.html))
> - [[#K9: Naïve Bayes & Laplace Smoothing|K9: Naïve Bayes]] (`[[K9_Naive_Bayes|Catatan]]` · [`Soal HTML`](../Soal/K9_Naive_Bayes_Soal.html))
> - [[#K10: Bayesian Network & d-Separation|K10: Bayesian Network]] (`[[K10_Bayesian_Network|Catatan]]` · [`Soal HTML`](../Soal/K10_Bayesian_Network_Soal.html))
> - [[#K11: Learning from Observation & Decision Tree (ID3)|K11: Decision Tree ID3]] (`[[K11_Learning_from_Observation|Catatan]]` · [`Soal HTML`](../Soal/K11_Learning_from_Observation_Soal.html))
> - [[#K12: Artificial Neural Network (Perceptron, MLP, & Backpropagation)|K12: Neural Network]] (`[[K12_Neural_Network|Catatan]]` · [`Soal HTML`](../Soal/K12_Neural_Network_Soal.html))
> - [[#K13: Deep Learning, Bias–Variance, & Taksonomi Model|K13: Deep Learning]] (`[[K13_Deep_Learning|Catatan]]` · [`Soal HTML`](../Soal/K13_Deep_Learning_Soal.html))

---

## Peta Cepat Soal Ujian → Teknik & Rumus

| Tipe Soal UAS | Bab | Langkah Inti Pengerjaan | Jebakan Umum |
| :--- | :---: | :--- | :--- |
| Terjemah kalimat ke FOPL + bukti **Resolusi** / Wumpus World | **K8** | Tambah $\neg\alpha$ $\to$ ubah $KB \land \neg\alpha$ ke CNF $\to$ resolusi hingga $\square$ | Jangan balik arah panah (`Semua A adalah B` $\implies \forall x\,(A(x) \Rightarrow B(x))$); substitusi variabel berlaku untuk **seluruh** klausa! |
| **Definite Clause**, **Forward Chaining**, & **Backward Chaining** | **K8** | Pecah fakta konjungtif, tulis `Premis ⇒ Kesimpulan`; FC dari fakta, BC dari goal | Di FC fakta pengalih ikut diturunkan; di BC cek *goal stack* (anti-loop) |
| Tabel kontingensi / data fitur $\to$ hitung $P(\text{Kelas} \mid \mathbf{X})$ | **K9** | Hitung prior $P(c)$ & *likelihood* $P(x_i \mid c)$; pakai **Laplace** jika ada cacah `0` | Bedakan $P(Y \mid X)$ vs $P(X \mid Y)$; normalisasi $\frac{\text{Skor}_c}{\sum_k \text{Skor}_k}$ bila ditanya nilai peluang eksak |
| Hitung peluang pada graf **Bayesian Network** | **K10** | Gunakan *Chain Rule*, komplemen $1-p$, & marginalisasi variabel tak diamati | Jangan lupa faktor $\sum_{x}$ untuk induk/perantara yang tidak diamati |
| Cek *Conditional Independence* ($X \perp Y \mid Z$) pada graf DAG | **K10** | Cek **semua jalur** tak berarah memakai aturan *Linear*, *Diverging*, & *Collider* | **1 jalur terbuka** saja sudah cukup membuat **SALAH** (dependen); keturunan *collider* yang diamati ikut **membuka** *collider*! |
| Tentukan **Root** atau bangun pohon **Decision Tree ID3** | **K11** | Hitung $\text{Entropy}(p)$ lalu $\text{GAIN}_{\text{split}}$ tiap atribut $\to$ pilih tertinggi | Cabang murni ($n_+=0$ atau $n_-=0$) punya $\text{Entropy} = 0$ langsung jadi daun |
| Tabel Boolean + **Perceptron**, nilai $\mathbf{w}$, *overfitting*, ML vs DL | **K12 / K13** | Plot 2D cek *linear separability*; selesaikan pertidaksamaan $w_0 + w_1 x_1 + w_2 x_2$ | Uji ke **seluruh 4 baris** tabel setelah memilih $\mathbf{w}$; bedakan *high bias* vs *high variance* |

---

## K8: Inference (PL, FOL, Resolusi, FC & BC)

### 1. Ekuivalensi Logis Kunci (Wajib untuk Konversi CNF)
- **Eliminasi Bikondisional:** $(\alpha \Leftrightarrow \beta) \equiv (\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)$
- **Eliminasi Implikasi:** $(\alpha \Rightarrow \beta) \equiv (\neg \alpha \lor \beta)$
- **De Morgan:** $\neg(\alpha \land \beta) \equiv \neg\alpha \lor \neg\beta$ dan $\neg(\alpha \lor \beta) \equiv \neg\alpha \land \neg\beta$
- **Negasi Ganda:** $\neg(\neg\alpha) \equiv \alpha$
- **Distributif ($\lor$ atas $\land$):** $(\alpha \land \beta) \lor \gamma \equiv (\alpha \lor \gamma) \land (\beta \lor \gamma)$

### 2. Konsep Dasar & Properti Inferensi
- **Soundness:** Jika $KB \vdash_i \alpha$, maka $KB \models \alpha$ (setiap kesimpulan pasti benar).
- **Completeness:** Jika $KB \models \alpha$, maka $KB \vdash_i \alpha$ (semua kebenaran bisa diturunkan).
- **Valid:** Benar di **semua** model ($A \lor \neg A$). **Satisfiable:** Benar di **minimal 1** model. **Unsatisfiable:** Kontradiksi di **semua** model ($A \land \neg A$).
- **Prinsip *Proof by Contradiction* (Refutation):**
  $$KB \models \alpha \iff (KB \land \neg \alpha) \text{ bersifat unsatisfiable}$$

### 3. Translasi FOPL & Jebakan Umum
- **"Semua/seluruh $A$ adalah/memiliki $B$":** $\forall x\,(A(x) \Rightarrow B(x))$ — **jangan dibalik** dan **jangan pakai $\land$**.
- **"Ada $A$ yang $B$":** $\exists x\,(A(x) \land B(x))$ — di sini pakai **$\land$** (bukan $\Rightarrow$).
- **Instansiasi Kuantor (FOL $\to$ PL):**
  - **Universal Instantiation (UI):** $\forall v\,\Phi$ boleh diganti dengan sembarang objek/konstanta di domain.
  - **Existential Instantiation (EI):** $\exists v\,\Phi$ diganti dengan **satu konstanta baru (Skolem)** yang belum pernah dipakai (misal $M_1$), lalu kalimat $\exists$ aslinya dibuang.

### 4. Prosedur Resolusi (4 Langkah CNF + Tips Cepat)
1. **Susun $KB \land \neg \alpha$** (negasikan target $\alpha$!).
2. **Konversi ke CNF** ($\land$ di luar, $\lor$ di dalam) menggunakan 4 aturan ekuivalensi di atas.
3. **Standardisasi variabel** pada FOL agar nama variabel antar-klausa tidak bentrok (misal $x_1$ di $K_1$, $x_2$ di $K_4$).
4. **Resolusi berpasangan** ($\frac{A \lor B,\;\; \neg B \lor C}{A \lor C}$) menggunakan unifier MGU hingga muncul **klausa kosong ($\square$)** = terbukti! *(Jika jenuh $\text{new} \subseteq \text{clauses}$ tanpa $\square$ $\implies$ tidak terbukti).*

> [!tip] 3 Tips Cepat Memilih Pasangan Resolusi
> 1. **Mulai dari negasi goal ($\neg\alpha$)** (*Set of Support*) supaya tidak tersesat ke klausa pengalih.
> 2. **Prioritaskan klausa unit (1 literal)** karena selalu memperpendek jumlah literal klausa hasil.
> 3. **Terapkan substitusi $\{x/\text{konstanta}\}$ ke seluruh literal** dalam klausa secara serentak sebelum mencoret pasangan komplementer.

### 5. Horn Clause, Forward Chaining, & Backward Chaining
- **Horn Clause / Definite Clause:** Klausa yang memiliki **tepat 1 literal positif** (untuk fakta tunggal $F$ atau aturan implikasi tanpa negasi $\alpha_1 \land \dots \land \alpha_n \Rightarrow \beta$).
- **Modus Ponens:** Jika $\alpha_1, \dots, \alpha_n$ benar dan $\alpha_1 \land \dots \land \alpha_n \Rightarrow \beta$, maka $\beta$ benar.

| Aspek | Forward Chaining (FC) | Backward Chaining (BC) |
| :--- | :--- | :--- |
| **Arah Kerja** | **Data-driven (*bottom-up*):** Fakta awal $\to$ aturan ditembak (`count[c] == 0`) $\to$ goal. | **Goal-driven (*top-down*):** Goal target $\to$ cari kepala aturan $\to$ pecah jadi subgoal $\to$ fakta. |
| **Kelebihan / Kekurangan** | *Sound & complete*; namun **tetap menurunkan fakta tak relevan** (seperti `Tempe`/`Tahu`). | Hanya mengeksplorasi cabang relevan (**$\ll O(\lvert KB\rvert)$**); wajib pakai *goal stack* (anti-loop) & *memoization*. |

---

## K9: Naïve Bayes & Laplace Smoothing

### 1. Probabilitas Bersyarat & Teorema Bayes
- **Aturan baca $P(A \mid B)$:** Bagian **kanan garis `|`** ($B$) adalah **kondisi yang diketahui / penyebut**; bagian **kiri garis `|`** ($A$) adalah **target yang ditanya**.
- **Definisi:** $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ dan **Aturan Perkalian:** $P(A \cap B) = P(A \mid B)P(B)$.
- **Teorema Bayes:**
  $$P(Y \mid X) = \frac{P(X \mid Y) \cdot P(Y)}{P(X)}$$
  - $P(Y \mid X)$ = **Posterior** (dicari saat uji) | $P(X \mid Y)$ = **Likelihood** (dari data latih) | $P(Y)$ = **Prior** | $P(X)$ = **Evidence**

### 2. Formulasi Naïve Bayes Classifier
Mengasumsikan seluruh fitur $X_1, \dots, X_n$ **saling bebas secara bersyarat** jika kelas $Y = k$ diketahui:
$$P(Y = k \mid X_1, \dots, X_n) = \frac{P(Y = k) \prod_{i=1}^n P(X_i \mid Y = k)}{P(\mathbf{X})}$$
- **Bukti Independensi Bersyarat (*UAS 2021 No. 1*):** $X \perp Y \mid Z \iff P(X \mid Y, Z) = P(X \mid Z)$. Dari $P(XY \mid Z) = P(X \mid Z)P(Y \mid Z)$, substitusi ke $P(X \mid Y, Z) = \frac{P(X,Y,Z)}{P(Y,Z)} = \frac{P(XY\mid Z)P(Z)}{P(Y\mid Z)P(Z)} = \frac{P(XY\mid Z)}{P(Y\mid Z)} = P(X \mid Z)$.
- **Jika hanya memilih kelas prediksi (MAP):** Cukup bandingkan **pembilang / skor tak ternormalisasi** $S(k \mid \mathbf{X}) = P(Y=k)\prod_{i=1}^n P(X_i \mid Y=k)$.
- **Jika diminta nilai peluang eksak $P(Y=k \mid \mathbf{X})$:** Wajib **normalisasi** dengan membagi total skor semua kelas:
  $$P(Y = k \mid \mathbf{X}) = \frac{S(k \mid \mathbf{X})}{\sum_j S(j \mid \mathbf{X})}$$
- *Catatan:* Jika ada fitur yang **tidak diketahui** di kueri (misal $c$ tak disebut pada $P(K=0 \mid a=1 \land b=1)$), fitur tersebut diabaikan (dimarginalisasikan keluar).

### 3. Zero-Frequency Problem & Laplace Smoothing ($\alpha = 1$)
Satu saja fitur bernilai `0` pada kelas $c$ akan menghanguskan seluruh hasil perkalian menjadi `0`. Solusinya adalah **Laplace / Additive Smoothing**:
- **Data Teks (*Bag-of-Words*):**
  $$\hat{P}(w_i \mid c) = \frac{\text{count}(w_i, c) + \alpha}{N_c + \alpha \lvert V \rvert}$$
  ($N_c =$ total kata di kelas $c$, $\lvert V \rvert =$ jumlah kata unik).
- **Data Tabular Kategorikal:**
  $$\hat{P}(x_i \mid c) = \frac{\text{count}(x_i, c) + \alpha}{N_c + \alpha K_i}$$
  ($N_c =$ jumlah baris di kelas $c$, $K_i =$ jumlah kategori unik pada atribut ke-$i$).

### 4. Metrik Confusion Matrix & Paradigma
- **Sensitivity (TPR):** $P(\text{test}+ \mid \text{Pos}) = \frac{TP}{TP + FN}$ | **Specificity (TNR):** $P(\text{test}- \mid \text{Neg}) = \frac{TN}{TN + FP}$
- **False Negative Rate (FNR):** $\frac{FN}{TP + FN}$ | **Joint False Negative:** $\frac{FN}{N}$
- **Base Rate Fallacy:** Jika *prior* positif sangat kecil, $P(\text{Pos} \mid \text{test}+)$ bisa tetap rendah walau sensitivitas tinggi karena jumlah *False Positive* besar.
- **Frequentist vs Bayesian:** *Frequentist* memfokuskan *likelihood* $P(\text{data} \mid \text{model})$; *Bayesian* menghitung *posterior* $P(\text{model} \mid \text{data})$ dengan menggabungkan *prior* + *likelihood*.

---

## K10: Bayesian Network & d-Separation

### 1. Komponen & Chain Rule
Bayesian Network terdiri atas **DAG** (graf berarah asiklik) + **CPT** (*Conditional Probability Table* $P(X_i \mid \text{Parents}(X_i))$).
$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^{n} P\bigl(X_i \mid \text{Parents}(X_i)\bigr)$$

### 2. Tabel Sakti 3 Pola Koneksi (*d-Separation*)
Dua simpul $X$ dan $Y$ **independen bersyarat terhadap $Z$** ($X \perp Y \mid Z$) jika **SEMUA jalur tak berarah** di antara keduanya **tertutup (*blocked*)**:

| Tipe Koneksi | Struktur | Saat $b$ **TIDAK** Diamati | Saat $b$ (atau turunannya*) **DIAMATI** |
| :--- | :---: | :--- | :--- |
| **Linear** (*Chain*) | $a \to b \to c$ | **Terbuka** (Dependen) | **Tertutup** jika $b \in Z$ (Independen) |
| **Diverging** (*Common Cause*) | $a \leftarrow b \to c$ | **Terbuka** (Dependen) | **Tertutup** jika $b \in Z$ (Independen) |
| **Converging** (*Collider / V*) | $a \to b \leftarrow c$ | **Tertutup** (Independen) | **Terbuka** jika $b \in Z$ **atau turunan $b \in Z$** (*Explaining Away*!) |

### 3. Empat Jenis Inferensi & Resep Perhitungan
1. **Diagnostic (*Bottom-Up*):** Akibat $\to$ Sebab, misal $P(\text{fo} \mid \text{do}) = \frac{P(\text{do}\mid \text{fo})P(\text{fo})}{P(\text{do})}$.
2. **Causal / Predictive (*Top-Down*):** Sebab $\to$ Akibat, misal $P(\text{do} \mid \text{fo}) = \sum_{\text{bp}} P(\text{do} \mid \text{fo}, \text{bp}) P(\text{bp})$.
3. **Intercausal (*Explaining Away*):** Dua sebab bersaing menjelaskan satu akibat bersama. Jika akibat diamati lalu satu sebab terkonfirmasi, peluang sebab lain turun.
4. **Mixed / Combined:** Gabungan bukti induk & anak sekaligus.

**Resep Hitung Cepat BN:**
- Jika ada variabel perantara $H$ atau induk lain $E$ yang **tidak diamati**, selalu **marginalisasikan** ($\sum$ semua kombinasi nilai $\{T, F\}$).
- Manfaatkan sifat **diverging** untuk memfaktorkan induk bersama: jika $D$ diamati pada $HD \leftarrow D \to Hb$, maka $P(HD, Hb \mid D) = P(HD \mid D) \cdot P(Hb \mid D)$.

---

## K11: Learning from Observation & Decision Tree (ID3)

### 1. Arsitektur Learning Agent (Russell & Norvig) & Paradigma ML
- **4 Modul Agen Pembelajar:** **Performance Element** (memilih aksi eksternal), **Critic** (menilai aksi terhadap *Performance Standard*), **Learning Element** (memperbaiki *Performance Element* berdasar *feedback*), **Problem Generator** (mendorong eksperimen eksploratif).
- **3 Paradigma:** **Supervised** (data berlabel $(x, f(x))$), **Unsupervised** (tanpa label, klastering/pola), **Reinforcement** (sinyal *reward/penalty*).
- **Ockham's Razor:** Pilih hipotesa **paling sederhana (*simplest*)** yang tetap konsisten dengan data guna menghindari *overfitting*.

### 2. Rumus Entropy & Information Gain (ID3)
$$\text{Entropy}(t) = -\sum_{j=1}^{n_c} p(j \mid t)\log_2 p(j \mid t)$$
$$\text{GAIN}_{\text{split}} = \text{Entropy}(p) - \left(\sum_{i=1}^{k} \frac{n_i}{n}\,\text{Entropy}(i)\right)$$
- **Entropy $= 0$:** Daun murni (seluruh data 1 kelas saja).
- **Entropy $= 1$ (untuk 2 kelas):** Komposisi seimbang $50\% : 50\%$.
- **Aturan ID3:** Di setiap simpul, pilih atribut dengan **$\text{GAIN}_{\text{split}}$ terbesar** (rata-rata *entropy* anak tertimbang terkecil), lalu ulangi secara rekursif hingga cabang murni ($\text{Entropy} = 0$) atau atribut habis (*majority vote* bila ada konflik label).

### 3. Nilai Cepat Binary Entropy (Hafalan Ujian)

| Komposisi Kelas | Total $n$ | Nilai Entropy (bits) |
| :---: | :---: | :---: |
| $(n, 0)$ atau $(0, n)$ | bebas | **`0,0000`** |
| $(1, 1)$ | $2$ (50:50) | **`1,0000`** |
| $(1, 2)$ atau $(2, 1)$ | $3$ | **`0,9183`** |
| $(1, 4)$ atau $(4, 1)$ | $5$ | **`0,7219`** |
| $(2, 3)$ atau $(3, 2)$ | $5$ | **`0,9710`** |
| $(1, 5)$ atau $(5, 1)$ | $6$ | **`0,6500`** |
| $(3, 5)$ atau $(5, 3)$ | $8$ | **`0,9544`** |
| $(9, 5)$ | $14$ | **`0,9403`** |
| $(12, 8)$ | $20$ | **`0,9710`** |

- **Tree to Rules:** Setiap lintasan dari *root* hingga *leaf* langsung diubah menjadi satu aturan konjungtif `IF (atribut₁ = v₁) AND ... THEN Kelas = c`.

---

## K12: Artificial Neural Network (Perceptron, MLP, & Backpropagation)

### 1. Neuron Formal & Rosenblatt's Perceptron
- **Analogi Biologis:** *Dendrit* $\to$ masukan $x_i$; *Sinapsis* $\to$ bobot $w_i$; *Soma/Cell Body* $\to$ $z = b + \sum_{i=1}^n w_i x_i$; *Akson* $\to$ aktivasi $a = f(z)$.
- **Perceptron ($x_0 = 1$, bias $w_0 = b$):** $z = \sum_{i=0}^n w_i x_i$. Keluaran $\hat{y} = 1$ jika $z > 0$ (atau $z \ge 0$), dan $0$ jika sebaliknya.
- **Linear Separability:** Satu Perceptron hanya bisa memisahkan kelas yang dipisahkan **satu garis/bidang lurus** (berhasil untuk `AND`, `OR`, $\neg x_1 \cup x_2$; **gagal untuk `XOR`** $\to$ perlu **MLP / hidden layer** + aktivasi non-linear).
- **Cara Mencari Bobot $\mathbf{w}$:**
  1. *Analitik:* Tulis pertidaksamaan $w_0 + w_1 x_1 + w_2 x_2$ untuk tiap baris tabel, lalu pilih bilangan bulat yang memenuhi semua baris dan uji ulang.
  2. *Perceptron Learning Rule:* $\mathbf{w} \leftarrow \mathbf{w} + \eta(y - \hat{y})\mathbf{x}$ diulang per *epoch* hingga tidak ada kesalahan.

### 2. Fungsi Aktivasi Non-Linear
Tanpa aktivasi non-linear, tumpukan lapisan neural network runtuh menjadi satu transformasi linier tunggal.
1. **Sigmoid:** $\sigma(z) = \frac{1}{1 + e^{-z}} \in (0, 1)$, turunan: $\sigma'(z) = \sigma(z)\bigl(1 - \sigma(z)\bigr)$.
2. **Tanh:** $\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}} \in (-1, 1)$ (*zero-centered*).
3. **ReLU:** $\text{ReLU}(z) = \max(0, z) \in [0, \infty)$ (tahan *vanishing gradient* pada jaringan dalam).

### 3. Forward Pass, Loss, & Backpropagation
1. **Forward Pass:** Hitung $z = \mathbf{w}\cdot\mathbf{x} + b$ dan $a = \sigma(z)$ dari *Input* $\to$ *Hidden* $\to$ *Output* menghasilkan prediksi $y$.
2. **Loss Function (Half-MSE):** $\text{Loss} = \frac{1}{2}(y - t)^2$.
3. **Backward Pass (*Chain Rule*) & Gradient Descent:**
   - Pada output neuron sigmoid: $\frac{\partial \text{Loss}}{\partial w_{h,o}} = (y - t) \cdot y(1 - y) \cdot a_h$.
   - Pembaruan bobot: $w_{\text{baru}} = w_{\text{lama}} - \eta \frac{\partial \text{Loss}}{\partial w}$.

---

## K13: Deep Learning, Bias–Variance, & Taksonomi Model

### 1. Siklus Pembangunan Sistem AI & Bias–Variance Trade-off
- **3 Tahap:** *Learning* (*Training + Validation/Cross-Validation*) $\to$ *Testing* (*Test Set*, sekali di akhir) $\to$ *Deploying* (*New Unseen Data*).
- **Dekomposisi Kesalahan Generalisasi:**
  $$\text{Generalization Error} = \text{Bias}^2 + \text{Variance} + \sigma_{\text{noise}}^2$$
  - **Underfitting (*High Bias*):** Model terlalu sederhana $\to$ *training error* & *test error* sama-sama **tinggi**. (*Solusi:* tambah kapasitas/lapisan/fitur).
  - **Overfitting (*High Variance*):** Model terlalu kompleks hingga menghafal *noise* latih $\to$ *training error* **sangat kecil**, tetapi *test/validation error* **melonjak tinggi**. (*Solusi:* tambah data, regularisasi L1/L2, *dropout*, *early stopping*).
  - **Optimal Capacity:** Titik minimum *generalization error* (*low bias, low variance*).

### 2. Machine Learning / Shallow NN vs Deep Learning
Hierarki: $\text{Deep Learning} \subset \text{Machine Learning} \subset \text{Artificial Intelligence}$.

| Aspek | Traditional ML / Simple NN (1 Hidden Layer) | Deep Learning (Banyak Hidden Layers) |
| :--- | :--- | :--- |
| **Ekstraksi Fitur** | **Manual (*handcrafted features*)** dirancang manusia sebelum klasifikasi. | **Otomatis & hierarkis (*end-to-end*)**: piksel $\to$ tepi $\to$ tekstur $\to$ bagian $\to$ objek. |
| **Inspirasi Biologis** | Neuron sederhana (McCulloch–Pitts / Perceptron). | **Ventral Visual Stream** ($V1 \to V2 \to V4 \to TE$): kompleksitas & *receptive field* membesar bertahap. |
| **Data & Komputasi** | Efektif untuk data tabular kecil–menengah di CPU. | Unggul di data tak terstruktur besar (citra, audio, teks); butuh **GPU/TPU**. |

### 3. Model Diskriminatif vs Generatif & Taksonomi Sarker (2021)
- **Discriminative Models:** Mempelajari langsung batas keputusan atau $P(y \mid \mathbf{x})$ (contoh: *k-NN, Logistic Regression, SVM, Decision Tree, Random Forest, CRF, MLP/CNN/RNN*).
- **Generative Models:** Mempelajari distribusi data $P(\mathbf{x} \mid y)$ dan $P(y)$ (atau $P(\mathbf{x}, y)$) sehingga **mampu membangkitkan sampel sintetis baru** (contoh: *Naïve Bayes / Bayesian Network, GMM+EM, HMM, LDA, RBM, DBN, VAE, GAN*).
- **Tiga Cabang Taksonomi Deep Learning (Sarker, 2021):**
  1. **Discriminative (*Supervised*):** MLP, **CNN** (spasial/citra), **RNN / LSTM / Bi-LSTM / GRU** (sekuensial/teks/waktu).
  2. **Generative (*Unsupervised*):** **GAN** (*Latent noise* $z \sim \mathcal{N}(0,I) \to$ Generator $\hat{p}(x)$ vs data asli $p(x)$), **AE / SAE / DAE / CAE / VAE**, SOM, RBM, DBN.
  3. **Hybrid & Others:** CNN+LSTM, GAN+CNN, AE+SVM, **Deep Transfer Learning (DTL)**, **Deep Reinforcement Learning (DRL)**.
