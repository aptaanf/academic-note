---
title: "Artificial Neural Network (Perceptron, MLP, & Backpropagation)"
course: "AI"
meeting: "K12"
tags:
  - course/ai
  - type/lecture-notes
  - semester-5
date_created: 2026-12-12
---

# K12: Artificial Neural Network (Perceptron, MLP, & Backpropagation)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K11_Learning_from_Observation|K11: Learning from Observation & Decision Tree (ID3)]] | **Index Matkul:** [[AI|Halaman Utama AI]] | **Selanjutnya:** [[K13_Deep_Learning|K13: Deep Learning]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-12 membedah **Artificial Neural Network (ANN / Jaringan Saraf Tiruan)** mulai dari inspirasi neurobiologis (*dendrite, synapse, cell body, axon*) hingga formulasi matematis modernnya. Pembahasan merunut evolusi historis dari neuron formal **McCulloch & Pitts (1943)** dan **Rosenblatt's Perceptron (1958)**, kebuntuan masalah **XOR (AI Winter)** akibat keterbatasan pemisah linier, hingga kebangkitan **Multilayer Perceptron (MLP)** melalui algoritme **Backpropagation (1986)**. Selanjutnya dianalisis peran fungsi aktivasi non-linear (**Sigmoid, Tanh, ReLU**) dalam "membengkokkan" ruang fitur, mekanisme **Forward Propagation**, fungsi *loss* **MSE** dan optimasi **Gradient Descent** pada **Backward Propagation** (disertai perhitungan numerik langkah demi langkah), perspektif geometris **Decision Boundary**, serta studi kasus klasifikasi **Heart Disease (UCI)**.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Evolusi Sejarah & Fondasi Biologis-Matematis Neuron|1. Evolusi Sejarah & Fondasi Biologis-Matematis Neuron]]
>   - [[#1.1 Sejarah Perkembangan Neural Network (1943–2006+)|1.1 Sejarah Perkembangan Neural Network (1943–2006+)]]
>   - [[#1.2 Analogi Neuron Biologis vs Neuron Formal (McCulloch & Pitts 1943)|1.2 Analogi Neuron Biologis vs Neuron Formal (McCulloch & Pitts 1943)]]
>   - [[#1.3 Rosenblatt's Perceptron (1958) & Representasi Matematis Neuron|1.3 Rosenblatt's Perceptron (1958) & Representasi Matematis Neuron]]
> - [[#2. Fungsi Aktivasi Non-Linear & Arsitektur Multilayer Perceptron (MLP)|2. Fungsi Aktivasi Non-Linear & Arsitektur Multilayer Perceptron (MLP)]]
>   - [[#2.1 Mengapa Fungsi Aktivasi Diperlukan & Tiga Fungsi Utama (Sigmoid, Tanh, ReLU)|2.1 Mengapa Fungsi Aktivasi Diperlukan & Tiga Fungsi Utama (Sigmoid, Tanh, ReLU)]]
>   - [[#2.2 Arsitektur Multilayer Perceptron (MLP) & Alur Forward Propagation|2.2 Arsitektur Multilayer Perceptron (MLP) & Alur Forward Propagation]]
>   - [[#2.3 Tracing Numerik Forward Pass pada Jaringan 2-2-2-2|2.3 Tracing Numerik Forward Pass pada Jaringan 2-2-2-2]]
> - [[#3. Backpropagation & Optimasi Gradient Descent|3. Backpropagation & Optimasi Gradient Descent]]
>   - [[#3.1 Siklus Pelatihan Backpropagation & Prinsip Gradient Descent|3.1 Siklus Pelatihan Backpropagation & Prinsip Gradient Descent]]
>   - [[#3.2 Perhitungan Numerik Lengkap Forward & Backward Pass (Jaringan 2-2-1)|3.2 Perhitungan Numerik Lengkap Forward & Backward Pass (Jaringan 2-2-1)]]
> - [[#4. Perspektif Decision Boundary & Studi Kasus Klasifikasi|4. Perspektif Decision Boundary & Studi Kasus Klasifikasi]]
>   - [[#4.1 Evolusi Decision Boundary Non-Linear|4.1 Evolusi Decision Boundary Non-Linear]]
>   - [[#4.2 Studi Kasus: Klasifikasi Penyakit Jantung (UCI Heart Disease)|4.2 Studi Kasus: Klasifikasi Penyakit Jantung (UCI Heart Disease)]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Evolusi Sejarah & Fondasi Biologis-Matematis Neuron

### 1.1 Sejarah Perkembangan Neural Network (1943–2006+)

Perkembangan jaringan saraf tiruan berlangsung melalui beberapa gelombang pasang surut konseptual:

![[ai-k12-nn-history-timeline-01.png]]

**Analisis Teknis Garis Waktu (Evolusi *Neural Network*):**
- **1943 — *Electronic Brain* (W. McCulloch & W. Pitts):** Memodelkan gerbang logika (`AND`, `OR`, `NOT`) menggunakan unit ambang biner; bobot koneksi masih disetel manual (*weights are not learned*).
- **1957–1958 — *Perceptron* (F. Rosenblatt) & 1960 — *ADALINE* (B. Widrow & M. Hoff):** Memperkenalkan *learnable weights and threshold*, memicu era *Golden Age* pertama riset jaringan saraf.
- **1969 — *XOR Problem* (M. Minsky & S. Papert):** Membuktikan secara matematis bahwa *Perceptron* lapis tunggal tidak mampu menyelesaikan masalah yang tidak terpisahkan secara linier (*non-linearly separable*) seperti fungsi `XOR`. Temuan ini memicu masa *Dark Age* (*"AI Winter"*).
- **1986 — *Multi-layered Perceptron & Backpropagation* (D. Rumelhart, G. Hinton, R. Williams):** Menunjukkan bahwa jaringan berlapis banyak dapat dilatih secara efisien menggunakan perambatan balik galat (*backward error*), memecahkan masalah non-linier meskipun menghadapi tantangan komputasi besar, *local optima*, dan *overfitting*.
- **1995 — *Support Vector Machine / SVM* (V. Vapnik & C. Cortes):** Mendominasi sementara berkat fondasi teori optimasi konveks dengan *kernel function* (namun fungsi kernel perlu dirancang oleh manusia).
- **2006+ — *Deep Neural Network / Pretraining* (G. Hinton & R. Salakhutdinov):** Membuka era *Deep Learning* melalui pembelajaran fitur hierarkis otomatis pada arsitektur berlapis dalam.

### 1.2 Analogi Neuron Biologis vs Neuron Formal (McCulloch & Pitts 1943)

Sebuah sel saraf biologis menerima impuls listrik melalui cabang **dendrit (*dendrites*)** yang terhubung lewat celah **sinapsis (*synapse*)** ke **badan sel (*cell body / soma*)**. Apabila akumulasi potensial melebihi ambang tertentu, sinyal diteruskan sepanjang **akson (*axon*)** melewati nodus Ranvier menuju **terminal akson** ke neuron berikutnya.

Model formal **McCulloch & Pitts (1943)** memetakan mekanisme biologis tersebut ke dalam unit komputasi matematis:

![[ai-k12-bio-vs-artificial-neuron-02.png]]

**Analisis Teknis Diagram (Pemetaan Biologis ke Komputasi Formal):**
- **Axon dari neuron lain ($x_i$):** Sinyal masukan numerik yang datang menuju neuron.
- **Synapse ($w_i$):** Bobot (*weight*) pengali yang mengatur seberapa kuat atau lemah pengaruh sinyal masukan $x_i$ (eksitatori jika $w_i > 0$, inhibitori jika $w_i < 0$).
- **Dendrite ($w_i x_i$):** Sinyal masukan yang sudah diskalakan oleh bobot sinaptiknya.
- **Cell Body ($\sum_i w_i x_i + b$):** Menjumlahkan seluruh sinyal terbobot ditambah nilai **bias ($b$)** sebagai pergeseran ambang.
- **Activation Function ($f$):** Mentransformasikan hasil penjumlahan menjadi keluaran akhir pada **output axon**: $f\bigl(\sum_i w_i x_i + b\bigr)$.

### 1.3 Rosenblatt's Perceptron (1958) & Representasi Matematis Neuron

**Perceptron** karya Frank Rosenblatt (1958) menyempurnakan model neuron dengan menyertakan masukan konstan $x_0 = 1$ berbobot $w_0$ (setara bias $b$) dan menerapkan **fungsi aktivasi tangga (*step / threshold function*)**:

![[ai-k12-rosenblatt-perceptron-03.png]]

$$o = \begin{cases} 1, & \text{jika } \displaystyle\sum_{i=0}^{n} w_i x_i > 0 \\ 0, & \text{lainnya} \end{cases}$$

Secara umum pada arsitektur modern, satu **Neuron** merupakan fungsi pemetaan $f : \mathbb{R}^K \to \mathbb{R}$ yang memproses vektor masukan $\mathbf{x} = [x_1, \dots, x_n]^T$ (atau aktivasi sebelumnya $a_1, \dots, a_K$) melalui dua tahap:

$$z = b + \mathbf{x} \cdot \mathbf{w} = b + \sum_{i=1}^{n} x_i w_i, \qquad a = \sigma(z) = f(z)$$

*Keterangan:*
- $x_i$ (atau $a_i$) : Nilai fitur masukan (atau keluaran aktivasi neuron pada lapisan sebelumnya) ke-$i$.
- $w_i$ : Bobot (*weight*) koneksi dari masukan ke-$i$ menuju neuron.
- $b$ (atau $w_0$ dengan $x_0=1$) : Bias (*threshold offset*) yang menggeser posisi fungsi aktivasi.
- $z$ : *Net input* / kombinasi linier antara masukan, bobot, dan bias.
- $\sigma(\cdot)$ atau $f(\cdot)$ : Fungsi aktivasi yang menghasilkan keluaran neuron $a$ (atau $y_1$).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Fungsi Aktivasi Non-Linear & Arsitektur Multilayer Perceptron (MLP)|Selanjutnya: 2. Fungsi Aktivasi & MLP]]

---

## 2. Fungsi Aktivasi Non-Linear & Arsitektur Multilayer Perceptron (MLP)

### 2.1 Mengapa Fungsi Aktivasi Diperlukan & Tiga Fungsi Utama (Sigmoid, Tanh, ReLU)

Tanpa fungsi aktivasi non-linear, tumpukan lapisan neural network seberapa pun dalamnya secara matematis akan menyusut menjadi satu transformasi linier tunggal saja. **Fungsi aktivasi** diterapkan pada keluaran setiap neuron di *hidden layer* dan *output layer* untuk dua tujuan utama:
1. **Menambahkan non-linearitas:** Membuat jaringan mampu *"membengkokkan"* ruang fitur (*feature space*) sehingga sanggup mempelajari pola batas keputusan yang kompleks dan tidak linier.
2. **Membatasi rentang nilai keluaran neuron:** Menjaga stabilitas numerik (misal antara $0$ dan $1$ pada *Sigmoid* atau $-1$ dan $1$ pada *Tanh*).

Tiga fungsi aktivasi yang paling umum digunakan adalah:

1. **Sigmoid (Logistic Function):** Memetakan $\mathbb{R} \to (0, 1)$, sering dipakai untuk merepresentasikan probabilitas biner.
   $$\sigma(z) = \frac{1}{1 + e^{-z}}, \qquad \sigma'(z) = \frac{e^{-z}}{(1 + e^{-z})^2} = \sigma(z)\bigl(1 - \sigma(z)\bigr)$$
   *Contoh nilai:* $\sigma(0) = 0{,}5$, $\sigma(2) \approx 0{,}88$, $\sigma(-3) \approx 0{,}05$.
2. **Hyperbolic Tangent ($\tanh$):** Memetakan $\mathbb{R} \to (-1, 1)$ dengan keluaran **simetris terhadap nol** (*zero-centered*).
   $$\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}} = 2\sigma(2z) - 1$$
3. **Rectified Linear Unit ($\text{ReLU}$):** Memetakan $\mathbb{R} \to [0, \infty)$; bernilai $0$ untuk $z < 0$ dan linier untuk $z > 0$, sangat efisien mencegah hilangnya gradien di lapisan dalam.
   $$\text{ReLU}(z) = \max(0, z)$$

*Keterangan:*
- $z$ : Nilai kombinasi linier masukan berbobot ditambah bias pada neuron ($z = \sum w_i x_i + b$).
- $\sigma'(z)$ : Turunan pertama fungsi sigmoid yang sangat ringkas karena cukup dihitung dari keluarannya sendiri, $\sigma(z)(1 - \sigma(z))$.

![[ai-k12-activation-functions-plot-04.png]]

**Analisis Teknis Grafik (Perbandingan Kurva Sigmoid, Tanh, dan ReLU):**
- **Sumbu Horizontal ($z$) & Vertikal ($f(z)$):** Mengamati perilaku ketiga kurva pada rentang $z \in [-5, 5]$ terhadap rentang nilai keluaran $[-1{,}5,\; 1{,}5]$.
- **Sigmoid (garis putus-putus hijau):** Selalu positif, memotong sumbu vertikal tepat di $(0,\; 0{,}5)$, dan mengalami saturasi mendatar mendekati $0$ (untuk $z \ll 0$) serta $1$ (untuk $z \gg 0$).
- **Tanh (garis biru solid):** Berbentuk huruf-S yang melewati titik asal $(0, 0)$ dengan kemiringan lebih curam dibanding sigmoid serta simetris antara $-1$ dan $+1$.
- **ReLU (garis ungu titik-putus):** Datar bernilai $0$ sepanjang $z \le 0$, lalu naik dengan gradien konstan $+1$ tanpa saturasi untuk $z > 0$.

### 2.2 Arsitektur Multilayer Perceptron (MLP) & Alur Forward Propagation

**Multilayer Perceptron (MLP)** menyusun neuron-neuron dalam lapisan-lapisan berurutan yang terhubung penuh (*fully connected*):

![[ai-k12-mlp-architecture-05.png]]

**Analisis Teknis Diagram (Struktur Lapisan MLP):**
- **Input Layer ($x_1, x_2, \dots, x_N$):** Menerima vektor fitur mentah dari dataset tanpa melakukan komputasi aktivasi.
- **Hidden Layers (Layer 1, Layer 2, $\dots$):** Lapisan tersembunyi antara input dan output yang menggabungkan fitur-fitur input menjadi representasi kombinasi linier lalu mengubahnya secara non-linear melalui fungsi aktivasi. Jaringan dengan **banyak *hidden layers*** menjadi dasar konsep **Deep Learning** (*"Deep means many hidden layers"*).
- **Output Layer ($y_1, y_2, \dots, y_M$):** Menghasilkan keluaran prediksi akhir sesuai tugas (misal $1$ neuron sigmoid untuk klasifikasi biner, atau $M$ neuron untuk klasifikasi multikelas).

Secara algoritmik, **Forward Propagation** mengalirkan sinyal dari kiri ke kanan dalam **5 langkah**:
1. Masukkan data input $(x_1, x_2, \dots)$ ke jaringan.
2. Setiap neuron *hidden layer* menghitung kombinasi linier input dan bobot ($\sum w_i x_i + b$).
3. Hasilnya diproses melalui fungsi aktivasi (misal sigmoid atau ReLU).
4. Nilai aktivasi *hidden layer* diteruskan sebagai masukan untuk menghitung *output layer* (beserta bobot dan fungsi aktivasinya).
5. Nilai akhir pada *output layer* menjadi **prediksi** jaringan.

### 2.3 Tracing Numerik Forward Pass pada Jaringan 2-2-2-2

Perhatikan contoh jaringan MLP dengan 2 input, 2 hidden layer (masing-masing 2 neuron sigmoid), dan 2 output neuron sigmoid dengan parameter tetap berikut:

![[ai-k12-mlp-forward-example-06.png]]

**Analisis Teknis & Verifikasi Perhitungan untuk Input $\mathbf{x} = [1,\; -1]^T$:**
1. **Hidden Layer 1:**
   - Neuron atas ($b = 1$): $z_{1,1} = 1(1) + (-2)(-1) + 1 = 4 \implies a_{1,1} = \sigma(4) \approx \mathbf{0{,}98}$
   - Neuron bawah ($b = 0$): $z_{1,2} = (-1)(1) + 1(-1) + 0 = -2 \implies a_{1,2} = \sigma(-2) \approx \mathbf{0{,}12}$
2. **Hidden Layer 2:**
   - Neuron atas ($b = 0$): $z_{2,1} = 2(0{,}98) + (-1)(0{,}12) + 0 = 1{,}84 \implies a_{2,1} = \sigma(1{,}84) \approx \mathbf{0{,}86}$
   - Neuron bawah ($b = 0$): $z_{2,2} = (-2)(0{,}98) + (-1)(0{,}12) + 0 = -2{,}08 \implies a_{2,2} = \sigma(-2{,}08) \approx \mathbf{0{,}11}$
3. **Output Layer:**
   - Output atas ($b = -2$): $z_{3,1} = 3(0{,}86) + (-1)(0{,}11) - 2 = 0{,}47 \implies y_1 = \sigma(0{,}47) \approx \mathbf{0{,}62}$
   - Output bawah ($b = 2$): $z_{3,2} = (-1)(0{,}86) + 4(0{,}11) + 2 = 1{,}58 \implies y_2 = \sigma(1{,}58) \approx \mathbf{0{,}83}$

Dengan arsitektur dan bobot yang sama persis, apabila masukan diganti menjadi $\mathbf{x} = [0,\; 0]^T$, maka berturut-turut diperoleh Layer 1 $= [0{,}73,\; 0{,}50]^T$, Layer 2 $= [0{,}72,\; 0{,}12]^T$, dan Output $= [0{,}51,\; 0{,}85]^T$. Hal ini memperlihatkan bahwa jaringan saraf bekerja sebagai pemetaan fungsi matematis $f : \mathbb{R}^2 \to \mathbb{R}^2$ di mana **set parameter bobot & bias yang berbeda mendefinisikan fungsi pemetaan yang berbeda pula**.

> [!navigasi] Navigasi Subbab
> [[#1. Evolusi Sejarah & Fondasi Biologis-Matematis Neuron|Sebelumnya: 1. Evolusi & Fondasi Neuron]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Backpropagation & Optimasi Gradient Descent|Selanjutnya: 3. Backpropagation & Gradient Descent]]

---

## 3. Backpropagation & Optimasi Gradient Descent

### 3.1 Siklus Pelatihan Backpropagation & Prinsip Gradient Descent

Agar jaringan menghasilkan prediksi akurat, bobot dan bias yang semula diinisialisasi secara acak harus dikoreksi secara iteratif menggunakan algoritme **Backpropagation** (*Backward Propagation of Errors*):

```mermaid
flowchart LR
    I["1. Inisialisasi bobot acak"] --> F["2. Forward Pass:<br/>Alirkan pola latih ke output"]
    F --> L["3. Hitung Loss:<br/>Bandingkan prediksi vs target"]
    L --> G["4. Backward Pass:<br/>Hitung gradien ∂Loss/∂w via Chain Rule"]
    G --> U["5. Gradient Descent:<br/>w ← w − η (∂Loss/∂w)"]
    U -->|"Ulangi ribuan/jutaan iterasi"| F
```

1. **Fungsi Kerugian (*Loss Function* — *Mean Squared Error* / Half-MSE):** Mengukur seberapa jauh prediksi jaringan $y$ menyimpang dari label target sebenarnya $t$:
   $$\text{Loss} = \frac{1}{2}(y - t)^2$$
2. **Prinsip *Gradient Descent*:** Untuk mencari nilai bobot $w$ yang meminimalkan *Loss*, kita menghitung kemiringan (*gradien*) permukaan *Loss* terhadap bobot tersebut ($\frac{\partial \text{Loss}}{\partial w}$) menggunakan aturan rantai (*chain rule*), lalu menggeser bobot sedikit demi sedikit ke arah **negatif gradien**:
   $$w_{\text{baru}} = w_{\text{lama}} - \eta \frac{\partial \text{Loss}}{\partial w}$$

*Keterangan:*
- $y, t$ : Nilai prediksi keluaran jaringan ($y$) dan nilai target/label sebenarnya ($t$).
- $\eta$ : *Learning rate* — hiperparameter skalar positif yang mengatur seberapa besar ukuran langkah pembaruan bobot pada setiap iterasi.
- $\frac{\partial \text{Loss}}{\partial w}$ : Turunan parsial fungsi kerugian terhadap bobot $w$.

![[ai-k12-gradient-descent-curve-07.png]]

**Analisis Teknis Kurva (*Gradient Descent* Menuju Minimum Loss):**
- **Sumbu Horizontal ($w$) & Vertikal ($\text{Loss}$):** Menggambarkan permukaan kurva *Loss* berbentuk parabola konveks terhadap suatu parameter bobot $w$.
- **Lintasan Iterasi:** Dimulai dari titik merah (*bobot awal* di sisi kanan dengan *loss* tinggi, di mana gradien bernilai positif), aturan pembaruan $w - \eta \frac{\partial \text{Loss}}{\partial w}$ menggerakkan $w$ ke kiri menuruni lereng (panah merah $\to$ oranye $\to$ hijau) hingga konvergen mendekati titik hitam (*Minimum loss* di dasar parabola).

### 3.2 Perhitungan Numerik Lengkap Forward & Backward Pass (Jaringan 2-2-1)

Pertimbangkan jaringan 2-2-1 (*Input*: $x_1, x_2$; *Hidden*: $h_1, h_2$ dengan sigmoid; *Output*: 1 neuron sigmoid) pada kasus berikut:
- **Input:** $x_1 = 30$, $x_2 = 70$, dengan **Target ($t$) $= 0{,}90$**, dan ***Learning Rate* ($\eta$) $= 0{,}1$**.
- **Parameter ke Hidden Layer:** $w_{1,1} = 0{,}5$, $w_{2,1} = 0{,}1$, $b_{h1} = 1{,}0$; serta $w_{1,2} = -0{,}3$, $w_{2,2} = 0{,}8$, $b_{h2} = 0{,}0$.
- **Parameter ke Output Layer:** $w_{h1,o} = 2{,}0$, $w_{h2,o} = -1{,}5$, $b_o = 0{,}5$.

#### Tahap 1: Forward Propagation
$$
\begin{aligned}
z_{h1} &= 0{,}5(30) + 0{,}1(70) + 1{,}0 = 23{,}0 \implies a_{h1} = \sigma(23{,}0) \approx 1{,}0 \\
z_{h2} &= -0{,}3(30) + 0{,}8(70) + 0{,}0 = 47{,}0 \implies a_{h2} = \sigma(47{,}0) \approx 1{,}0 \\
z_{\text{out}} &= 2{,}0(1{,}0) + (-1{,}5)(1{,}0) + 0{,}5 = 1{,}0 \\
y &= \sigma(1{,}0) = \frac{1}{1 + e^{-1}} \approx \mathbf{0{,}731}
\end{aligned}
$$

#### Tahap 2: Hitung Loss
$$\text{Loss} = \frac{1}{2}(y - t)^2 = \frac{1}{2}(0{,}731 - 0{,}90)^2 = \frac{1}{2}(-0{,}169)^2 \approx \mathbf{0{,}0143}$$

#### Tahap 3: Backward Propagation & Update Bobot Output Layer
Dengan menggunakan *chain rule* pada neuron output sigmoid ($\frac{\partial y}{\partial z_{\text{out}}} = y(1 - y)$):
1. Turunan fungsi aktivasi sigmoid di output:
   $$y(1 - y) = 0{,}731 \times (1 - 0{,}731) = 0{,}731 \times 0{,}269 \approx \mathbf{0{,}1966}$$
2. Gradien *Loss* terhadap bobot $w_{h1,o}$ dan $w_{h2,o}$ (karena $a_{h1} = a_{h2} = 1{,}0$):
   $$\frac{\partial \text{Loss}}{\partial w_{h1,o}} = (y - t) \cdot y(1 - y) \cdot a_{h1} = (-0{,}169) \times 0{,}1966 \times 1{,}0 \approx \mathbf{-0{,}0332}$$
   $$\frac{\partial \text{Loss}}{\partial w_{h2,o}} = (y - t) \cdot y(1 - y) \cdot a_{h2} = (-0{,}169) \times 0{,}1966 \times 1{,}0 \approx \mathbf{-0{,}0332}$$
3. Pembaruan bobot dengan $\eta = 0{,}1$:
   $$w_{h1,o}^{\text{new}} = 2{,}0 - 0{,}1 \times (-0{,}0332) = \mathbf{2{,}00332}$$
   $$w_{h2,o}^{\text{new}} = -1{,}5 - 0{,}1 \times (-0{,}0332) = \mathbf{-1{,}49668}$$

Perhatikan bahwa karena prediksi awal ($0{,}731$) lebih kecil dari target ($0{,}90$), gradien bernilai negatif sehingga kedua bobot dinaikkan nilainya agar pada iterasi berikutnya hasil prediksi semakin mendekati $0{,}90$.

> [!navigasi] Navigasi Subbab
> [[#2. Fungsi Aktivasi Non-Linear & Arsitektur Multilayer Perceptron (MLP)|Sebelumnya: 2. Fungsi Aktivasi & MLP]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Perspektif Decision Boundary & Studi Kasus Klasifikasi|Selanjutnya: 4. Decision Boundary & Studi Kasus]]

---

## 4. Perspektif Decision Boundary & Studi Kasus Klasifikasi

### 4.1 Evolusi Decision Boundary Non-Linear

Secara geometris, pelatihan jaringan saraf tiruan dapat dipandang sebagai proses membentuk dan menggeser **batas keputusan (*decision boundary*)** di dalam ruang fitur:
- **Pada awal pelatihan (bobot acak):** Batas keputusan memotong ruang fitur secara sembarang sehingga banyak titik kelas biru dan kuning terklasifikasi keliru.
- **Selama pelatihan (*present instance & adjust weights*):** Setiap kali satu pola latih disajikan dan galatnya dihitung, bobot jaringan disesuaikan sedikit demi sedikit untuk mendorong kurva pemisah menjauhi titik yang salah diklasifikasikan.
- **Setelah konvergensi:**

![[ai-k12-decision-boundary-evolution-08.png]]

**Analisis Teknis Diagram (Batas Keputusan Non-Linear Terkonvergensi):**
- **Ruang Fitur 2D:** Titik berwarna biru tua dan kuning oranye merepresentasikan dua kelas berbeda yang posisinya **tidak terpisahkan secara linier** (sekelompok titik biru terjepit di bagian tengah-atas di antara sebaran titik kuning).
- **Kurva Pemisah Kontinu:** Berkat kombinasi bobot *hidden layer* dan fungsi aktivasi non-linear, jaringan berhasil melengkungkan batas keputusan membentuk kontur tertutup dan bergelombang yang memisahkan gugus biru atas, biru bawah, dan seluruh gugus kuning secara akurat.

### 4.2 Studi Kasus: Klasifikasi Penyakit Jantung (UCI Heart Disease)

Salah satu aplikasi klasik MLP adalah prediksi risiko penyakit jantung menggunakan **UCI Heart Disease Dataset** (Cleveland):
- **Input Layer ($13$ fitur klinis):** `age` (usia), `sex` (jenis kelamin), `cp` (tipe nyeri dada), `trestbps` (tekanan darah istirahat), `chol` (kolesterol serum), `fbs` (gula darah puasa), `restecg` (hasil EKG istirahat), `thalach` (detak jantung maksimum), `exang` (angina akibat olahraga), `oldpeak` (depresi ST), `slope` (kemiringan segmen ST), `ca` (jumlah pembuluh utama terwarnai fluoroskopi), dan `thal` (status talasemia).
- **Hidden Layers & Output Layer:** Fitur-fitur numerik/kategorikal tersebut dilewatkan ke satu atau lebih *hidden layer* dengan aktivasi non-linear (misal ReLU/Sigmoid) untuk menangkap interaksi klinis yang kompleks—misalnya kombinasi usia, kolesterol, dan tekanan darah—lalu dipetakan ke neuron `target` untuk memprediksi ada atau tidaknya indikasi penyakit jantung.

> [!navigasi] Navigasi Subbab
> [[#3. Backpropagation & Optimasi Gradient Descent|Sebelumnya: 3. Backpropagation & Gradient Descent]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Esai Interaktif (Arsip UAS AI 2021 &amp; UAS AI 2023)
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **2 soal esai** salinan langsung (*copy-paste* persis) dari arsip soal UAS:
> 1. **Soal 1 (UAS 2021):** Ide dasar algoritme &amp; penggambaran arsitektur Neural Network ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **Neural Network dan Deep Learning** Soal No. 1).
> 2. **Soal 2 (UAS 2023):** Klasifikasi tabel boolean $y = \neg x_1 \cup x_2$ dengan **Perceptron** &amp; penentuan bobot $\mathbf{w}$, *underfitting/overfitting*, serta perbedaan ML vs DL ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal KPR** Soal No. 4).

![[K12_Neural_Network_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K12_Neural_Network_Soal.html`](../Soal/K12_Neural_Network_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Perspektif Decision Boundary & Studi Kasus Klasifikasi|Sebelumnya: 4. Decision Boundary & Studi Kasus]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K12: Artificial Neural Network (ANN)</b>"]

    Root --> B1["<b>1. Fondasi Neuron & Sejarah</b>"]
    Root --> B2["<b>2. Aktivasi & Arsitektur MLP</b>"]
    Root --> B3["<b>3. Backpropagation & Gradient Descent</b>"]
    Root --> B4["<b>4. Decision Boundary & Aplikasi</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Evolusi & Keterbatasan Linier</b><br/>- 1943 McCulloch-Pitts; 1958 Perceptron Rosenblatt<br/>- 1969 Masalah XOR memicu AI Winter<br/>- 1986 Backpropagation bangkitkan MLP"]
    B1 --> B1_2["<b>Model Matematis Neuron</b><br/>- Net input z = ∑(wi · xi) + b (sinapsis + soma)<br/>- Bias geser ambang aktivasi neuron<br/>- Step function pada Perceptron: 1 jika z &gt; 0"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Fungsi Aktivasi Non-Linear</b><br/>- Membengkokkan ruang fitur non-linier<br/>- Sigmoid (0..1), Tanh (-1..1), ReLU max(0,z)<br/>- Turunan Sigmoid ringkas: σ(z)(1 − σ(z))"]
    B2 --> B2_2["<b>Multilayer Perceptron (MLP)</b><br/>- Susunan Input, Hidden Layers, & Output Layer<br/>- Forward Pass hitung aktivasi lapis per lapis<br/>- Banyak hidden layer jadi dasar Deep Learning"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Loss & Optimasi Gradient Descent</b><br/>- Loss MSE mengukur simpangan prediksi vs target<br/>- Update bobot: w ← w − η · ∂Loss/∂w<br/>- Learning rate η kendalikan ukuran langkah"]
    B3 --> B3_2["<b>Perambatan Balik (Backprop)</b><br/>- Hitung gradien mundur memakai Chain Rule<br/>- Koreksi bobot Output lalu Hidden Layer<br/>- Ulangi iterasi hingga Loss minimum"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Perspektif Decision Boundary</b><br/>- Bobot acak hasilkan batas pemisah buruk<br/>- Penyesuaian iteratif bentuk kontur non-linier<br/>- Sanggup pisahkan gugus kelas terisolasi"]
    B4 --> B4_2["<b>Studi Kasus Heart Disease</b><br/>- 13 fitur klinis UCI sebagai Input Layer<br/>- Hidden layer tangkap korelasi antar-gejala<br/>- Output layer prediksi status target"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[AI|Halaman Utama AI]]
