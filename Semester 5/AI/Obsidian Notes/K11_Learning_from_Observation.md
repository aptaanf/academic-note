---
title: "Learning from Observation & Decision Tree (ID3)"
course: "AI"
meeting: "K11"
tags:
  - course/ai
  - type/lecture-notes
  - semester-5
date_created: 2026-12-12
---

# K11: Learning from Observation & Decision Tree (ID3)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K10_Bayesian_Network|K10: Bayesian Network (Graf Peluang & Inferensi Kausal)]] | **Index Matkul:** [[AI|Halaman Utama AI]] | **Selanjutnya:** [[K12_Neural_Network|K12: Artificial Neural Network]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-11 mengupas paradigma **Learning from Observations (*Machine Learning*)** yang memungkinkan agen cerdas meningkatkan kompetensi dan efisiensinya melalui pengalaman serta data observasi. Pembahasan diawali dengan **arsitektur Learning Agent** (komponen *Critic*, *Learning Element*, *Performance Element*, dan *Problem Generator*) beserta taksonomi tiga metode pembelajaran: **Supervised**, **Unsupervised**, dan **Reinforcement Learning**. Selanjutnya dibahas **Inductive Learning**, prinsip **Ockham's Razor** dalam menyeimbangkan *consistency* dan *simplicity* untuk mencegah *overfitting* pada *curve-fitting*, serta perumusan induksi sebagai pencarian pada ruang hipotesa (*hypothesis space*). Pada bagian inti, dibedah algoritme **Decision Tree ID3** berbasis **Information Theory** (*Entropy* dan *Information Gain*), ditelusuri langkah demi langkah pada dataset *Play Tennis*, dikonversi menjadi aturan *IF-THEN* ($R_1\text{–}R_5$), dan diterapkan pada studi kasus *Restaurant Wait* serta *Hipertensi*.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Pengantar Machine Learning & Arsitektur Learning Agent|1. Pengantar Machine Learning & Arsitektur Learning Agent]]
>   - [[#1.1 Definisi Machine Learning & Urgensi Agen Pembelajar|1.1 Definisi Machine Learning & Urgensi Agen Pembelajar]]
>   - [[#1.2 Arsitektur Learning Agent (Komponen & Siklus Umpan Balik)|1.2 Arsitektur Learning Agent (Komponen & Siklus Umpan Balik)]]
>   - [[#1.3 Tiga Paradigma Metode Pembelajaran (Supervised, Unsupervised, Reinforcement)|1.3 Tiga Paradigma Metode Pembelajaran (Supervised, Unsupervised, Reinforcement)]]
> - [[#2. Inductive Learning, Generalisasi, & Trade-off Overfitting|2. Inductive Learning, Generalisasi, & Trade-off Overfitting]]
>   - [[#2.1 Prinsip Inductive Learning & Korelasi dengan Metode Ilmiah|2.1 Prinsip Inductive Learning & Korelasi dengan Metode Ilmiah]]
>   - [[#2.2 Consistency vs Simplicity, Ockham's Razor, & Curve-Fitting|2.2 Consistency vs Simplicity, Ockham's Razor, & Curve-Fitting]]
>   - [[#2.3 Induction sebagai Pencarian Ruang Hipotesa (Hypothesis Space)|2.3 Induction sebagai Pencarian Ruang Hipotesa (Hypothesis Space)]]
> - [[#3. Teori Informasi: Entropy & Information Gain|3. Teori Informasi: Entropy & Information Gain]]
>   - [[#3.1 Konsep Information Theory & Formulasi Entropy|3.1 Konsep Information Theory & Formulasi Entropy]]
>   - [[#3.2 Kurva Impurity Biner & Information Gain|3.2 Kurva Impurity Biner & Information Gain]]
> - [[#4. Algoritme ID3, Ekstraksi Aturan, & Studi Kasus Latihan|4. Algoritme ID3, Ekstraksi Aturan, & Studi Kasus Latihan]]
>   - [[#4.1 Tracing Lengkap Algoritme ID3 (Dataset Play Tennis)|4.1 Tracing Lengkap Algoritme ID3 (Dataset Play Tennis)]]
>   - [[#4.2 Konversi Pohon Keputusan Menjadi Aturan (Tree to Rules)|4.2 Konversi Pohon Keputusan Menjadi Aturan (Tree to Rules)]]
>   - [[#4.3 Studi Kasus Latihan: Restaurant Wait & Prediksi Hipertensi|4.3 Studi Kasus Latihan: Restaurant Wait & Prediksi Hipertensi]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Pengantar Machine Learning & Arsitektur Learning Agent

### 1.1 Definisi Machine Learning & Urgensi Agen Pembelajar

**Machine Learning (ML)** adalah cabang kecerdasan buatan yang berfokus membangun sistem komputer adaptif yang mampu meningkatkan kompetensi dan/atau efisiensi kinerjanya dengan cara **belajar dari data masukan (*input data*)** maupun dari **pengalaman pemecahan masalahnya sendiri**.

Secara historis terdapat **dua pendekatan membangun agen**:
1. **Pendekatan Pemrograman Eksplisit:** Agen dirancang, diprogram, dan dibekali seluruh pengetahuan secara manual oleh manusia.
2. **Pendekatan Pembelajaran (*Learning Agent*):** Agen dirancang agar mampu mengekstrak dan memperbarui pengetahuannya dari *percept* (persepsi sensorik), data latih, dan pengalaman berinteraksi.

Terdapat dua alasan utama mengapa kemampuan belajar sangat penting:
- **Lingkungan bersifat dinamis:** Aturan dunia nyata berubah seiring waktu sehingga sistem statis cepat usang.
- **Keterbatasan manusia/pemrogram:** Manusia cenderung lelah, ceroboh, dan tidak maha tahu untuk merumuskan seluruh kasus ekstrem secara manual.

Seluruh arsitektur agen yang telah dipelajari—mulai dari *Simple Reflex Agent* (*condition-action rules*), *Search Agent* (*goal* & *successor state function*), *Knowledge-Based Agent* (representasi simbolik dari *percept*), hingga *Utility-Based Agent* (fungsi utilitas tiap *state*)—dapat dibangun menggunakan mekanisme pembelajaran yang tepat (misalnya agen pengemudi taksi otonom yang belajar memetakan kondisi lalu lintas ke tindakan berkendara).

### 1.2 Arsitektur Learning Agent (Komponen & Siklus Umpan Balik)

Secara konseptual tingkat tinggi, sebuah *Learning Agent* berinteraksi dengan *User/Environment* melalui *Sensors* dan *Effectors*, dengan memisahkan mekanisme pemecahan masalah dari mesin pembaruan pengetahuan:

![[ai-k11-learning-agent-components-01.png]]

**Analisis Teknis Diagram (Tiga Pilar Internal *Learning Agent*):**
- **Problem Solving Engine:** Menerapkan metode pemecahan masalah umum menggunakan isi *Knowledge Base* untuk menafsirkan masukan sensorik dan menghasilkan tindakan/keluaran yang sesuai.
- **Learning Engine:** Menjalankan algoritme pembelajaran untuk memperluas dan menyempurnakan isi *Knowledge Base* agar kompetensi dan efisiensi agen terus meningkat.
- **Knowledge Base:** Menyimpan struktur data domain aplikasi berupa *Ontology* (konsep dan relasi objek) serta *Rules/Cases/Methods* (aturan, kasus, dan prosedur tindakan).

Dalam arsitektur klasik **Russell & Norvig (*AIMA*)**, siklus umpan balik pembelajaran dirinci menjadi empat modul fungsional yang saling terhubung:

![[ai-k11-russel-norvig-learning-agent-02.png]]

**Analisis Teknis Diagram (Empat Modul *Learning Agent* Russell & Norvig):**
1. **Performance Element:** Bertanggung jawab memilih tindakan eksternal berdasarkan *percept* dari *Sensors* dan mengirimkannya ke *Environment* lewat *Effectors* (setara dengan keseluruhan agen non-pembelajar).
2. **Critic:** Mengevaluasi seberapa baik kinerja agen dengan membandingkan *percept* yang diterima terhadap **Performance Standard** eksternal yang tetap, lalu mengirimkan sinyal **feedback** (misal *reward* atau *penalty*) ke *Learning Element*.
3. **Learning Element:** Menerima *feedback* dari *Critic* dan kondisi pengetahuan saat ini (*knowledge*), lalu merumuskan modifikasi/perbaikan (**changes**) untuk meningkatkan kinerja *Performance Element* di masa depan.
4. **Problem Generator:** Menerima sasaran pembelajaran (*learning goals*) dari *Learning Element* dan menyarankan aksi eksploratif (**experiments**) kepada *Performance Element* agar agen tidak terjebak pada aksi lama saja, melainkan menemukan pengalaman baru yang informatif.

### 1.3 Tiga Paradigma Metode Pembelajaran (Supervised, Unsupervised, Reinforcement)

Berdasarkan jenis umpan balik (*feedback*) yang tersedia selama proses pelatihan, metode pembelajaran dibagi menjadi tiga kategori utama:

| Paradigma Learning | Sifat Data & Umpan Balik | Tujuan Pembelajaran | Contoh Konkret (Agen Taksi) |
| :--- | :--- | :--- | :--- |
| **Supervised Learning** (*Pembelajaran Terawasi*) | Menerima pasangan masukan dan keluaran target yang diharapkan: $(x, f(x))$. | Mempelajari fungsi pemetaan/hipotesa $h(x) \approx f(x)$ untuk memprediksi data baru. | Belajar mengenali rambu berhenti atau mengestimasi jarak pengereman dari contoh instruktur. |
| **Unsupervised Learning** (*Pembelajaran Tak Terawasi*) | Hanya menerima sekumpulan data masukan tanpa label keluaran eksplisit. | Menemukan pola tersembunyi, klaster, atau struktur distribusi di dalam data. | Mengelompokkan data laju lalu lintas harian menjadi pola *"morning rush hour"* dan *"evening rush hour"*. |
| **Reinforcement Learning** (*Pembelajaran Penguatan*) | Agen mengambil tindakan lalu menerima sinyal penguatan (*reinforcement signal*, mis. *Good/Bad* atau *reward* numerik). | Memodifikasi fungsi agen (*policy*) untuk memaksimalkan akumulasi sinyal *"good"* jangka panjang. | Pengemudi taksi menerima tip besar saat perjalanan mulus atau teguran saat melaju berbahaya. |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Inductive Learning, Generalisasi, & Trade-off Overfitting|Selanjutnya: 2. Inductive Learning & Overfitting]]

---

## 2. Inductive Learning, Generalisasi, & Trade-off Overfitting

### 2.1 Prinsip Inductive Learning & Korelasi dengan Metode Ilmiah

Prinsip dasar dari *supervised learning* adalah **belajar dari pengalaman (*Inductive Learning*)**. Misalkan terdapat fungsi sejati yang tidak diketahui $f$, di mana setiap observasi berupa pasangan $(x, f(x))$ disebut sebagai *example* atau *sample*. Diberikan himpunan *training examples*, tugas pembelajaran induktif adalah menemukan fungsi **hipotesa $h$** yang mengaproksimasi $f$ sedekat mungkin:

$$h(x) \approx f(x)$$

- **Pure Inductive Inference:** Proses induksi murni tanpa mengandalkan *prior knowledge* sebelumnya mengenai bentuk fungsi $f$.
- **Syarat Hipotesa Berkualitas (Generalisasi):** Hipotesa $h$ yang baik tidak hanya akurat pada data latih, tetapi mampu memprediksi secara tepat *examples* baru yang belum pernah dilihat (**unseen data**) selama fase pelatihan.

Secara epistemologis, siklus empiris **Metode Ilmiah** identik dengan prosedur *Inductive Learning*:

```mermaid
flowchart LR
    S1["1. Lakukan uji coba & kumpulkan data"] --> S2["2. Rumuskan hipotesis konsisten dengan data"]
    S2 --> S3["3. Prediksi nilai data baru"]
    S3 --> S4["4. Uji kebenaran prediksi via eksperimen"]
    S4 --> S5["5. Tambahkan ke basis data"]
    S5 --> S6{"Hipotesis masih konsisten?"}
    S6 -- "Ya" --> S3
    S6 -- "Tidak" --> S2
```

### 2.2 Consistency vs Simplicity, Ockham's Razor, & Curve-Fitting

Sebuah hipotesa dikatakan **konsisten (*consistent*)** apabila ia dapat menjelaskan (cocok dengan) seluruh *training examples*. Namun, untuk satu himpunan data latih tertentu selalu terdapat **banyak sekali hipotesa yang sama-sama konsisten**. Untuk memilih yang terbaik, diterapkan prinsip **Ockham's Razor** (*Pisau Cukur Occam*):

> [!important] Prinsip Ockham's Razor & Trade-off Generalisasi
> **Pilihlah hipotesa yang paling sederhana (*simplest*) yang tetap konsisten dengan data.** Model yang terlalu kaku gagal menangkap pola (*underfitting*), sedangkan model yang terlalu kompleks mengejar kecocokan sempurna pada *noise* data latih akan mengalami ***overfitting*** dan gagal melakukan generalisasi pada data uji baru.

![[ai-k11-curve-fitting-tradeoff-03.png]]

**Analisis Teknis Grafik (*Curve-Fitting* & *Trade-off Consistency vs Simplicity*):**
- **Sumbu Grafik:** Sumbu horizontal adalah peubah masukan $x$, sumbu vertikal adalah keluaran $f(x)$, dan enam tanda silang hitam ($\times$) merupakan titik data pelatihan (dengan titik ke-5 berada jauh di bawah tren umum sebagai anomali/*noise*).
- **Kurva Merah (Linear):** Garis lurus $h(x) = k_0 + k_1 x$ sangat sederhana (*high simplicity*), namun sedikit menyimpang dari beberapa titik data.
- **Kurva Hijau (Kuadratik):** Mengikuti kelengkungan umum lima titik utama dengan mulus sambil mengabaikan *outlier* ke-5—keseimbangan ideal antara kesederhanaan dan akurasi.
- **Kurva Biru (Polinomial Berderajat Tinggi):** Dipaksa melewati tepat seluruh enam titik latih termasuk titik ke-5 (*100% consistent*), sehingga mulai membentuk lembah tajam yang tidak alami.
- **Kurva Oranye (Osilasi Ekstrem / *Overfitting*):** Meskipun melewati setiap titik latih tanpa galat latih, fluktuasi ekstrem di antara titik data membuatnya tidak berguna untuk memprediksi nilai $x$ baru (*unseen examples*).

### 2.3 Induction sebagai Pencarian Ruang Hipotesa (Hypothesis Space)

Setiap prosedur induktif secara implisit mendefinisikan ruang pencarian (**hypothesis space**) berisi kandidat fungsi yang mungkin, misalnya keluarga fungsi polinomial berderajat $n$:

$$f(x) = k_0 + k_1 x + k_2 x^2 + \dots + k_n x^n$$

*Keterangan:*
- $n$ : Derajat polinomial (*degree*) yang menentukan kapasitas/kompleksitas model.
- $k_0, k_1, \dots, k_n$ : Parameter koefisien yang dicari agar cocok dengan data pelatihan.

Terdapat dua ekstrem risiko dalam memilih ukuran *hypothesis space*:
- **Search space terlalu kecil:** Fungsi target $f(x)$ yang sebenarnya tidak berada di dalam ruang hipotesa (**unrealisable**).
- **Search space terlalu besar:** Ruang pencarian jauh lebih sulit ditelusuri secara komputasional dan memunculkan terlalu banyak hipotesa konsisten yang rentan terhadap *overfitting*.

> [!navigasi] Navigasi Subbab
> [[#1. Pengantar Machine Learning & Arsitektur Learning Agent|Sebelumnya: 1. Pengantar ML & Learning Agent]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Teori Informasi: Entropy & Information Gain|Selanjutnya: 3. Teori Informasi (Entropy & Gain)]]

---

## 3. Teori Informasi: Entropy & Information Gain

### 3.1 Konsep Information Theory & Formulasi Entropy

Untuk membangun pohon keputusan (**Decision Tree**) yang ringkas sesuai *Ockham's Razor*, kita harus memilih atribut pemecah (*splitting attribute*) yang mengandung **informasi paling banyak** mengenai variabel target pada setiap simpul. Landasan matematisnya diambil dari **Information Theory (Shannon & Weaver, 1949)** dengan satuan **bit** ($1\text{ bit} =$ jumlah informasi yang terkandung dalam jawaban atas satu pertanyaan biner *ya/tidak* dengan peluang seimbang $\langle 0{,}5;\; 0{,}5 \rangle$).

Secara umum, kandungan informasi (*Entropy*) dari suatu distribusi peluang prior $\langle P_1, P_2, \dots, P_n \rangle$ pada simpul $t$ didefinisikan sebagai:

$$\text{Entropy}(t) = I\bigl(\langle P_1, \dots, P_n \rangle\bigr) = -\sum_{j=1}^{n_c} p(j \mid t) \log_2 p(j \mid t)$$

*Keterangan:*
- $p(j \mid t)$ : Frekuensi relatif (proporsi) kelas ke-$j$ pada simpul $t$ (dengan konvensi $0 \log_2 0 = 0$).
- $n_c$ : Jumlah total kelas target yang berbeda.
- **Interpretasi Nilai Entropy (Pengukur Heterogenitas / *Impurity*):**
  - **Minimum ($0{,}0\text{ bit}$):** Tercapai bila seluruh data pada simpul $t$ berasal dari **satu kelas tunggal** (homogen sempurna, informasi klasifikasi sudah tuntas).
  - **Maksimum ($\log_2 n_c$ bit):** Tercapai bila rekaman terdistribusi **merata sempurna** di seluruh kelas (ketidakpastian tertinggi, *impurity* maksimal; untuk 2 kelas nilainya $\log_2 2 = 1{,}0\text{ bit}$).

**Contoh Perhitungan Entropy pada 6 Data dengan 2 Kelas ($C_1, C_2$):**
1. **Homogen ($C_1 = 0, C_2 = 6$):**
   $$\text{Entropy} = -0 \log_2 0 - 1 \log_2 1 = 0$$
2. **Sedikit Campur ($C_1 = 1, C_2 = 5$):**
   $$\text{Entropy} = -\frac{1}{6}\log_2\left(\frac{1}{6}\right) - \frac{5}{6}\log_2\left(\frac{5}{6}\right) \approx 0{,}65\text{ bit}$$
3. **Lebih Heterogen ($C_1 = 2, C_2 = 4$):**
   $$\text{Entropy} = -\frac{2}{6}\log_2\left(\frac{2}{6}\right) - \frac{4}{6}\log_2\left(\frac{4}{6}\right) \approx 0{,}92\text{ bit}$$

### 3.2 Kurva Impurity Biner & Information Gain

Untuk kasus klasifikasi biner (kelas positif proporsi $p$ dan kelas negatif proporsi $q = 1 - p$), persamaan Entropy menyederhana menjadi:

$$\text{Entropy}(S) = -p \log_2 p - q \log_2 q$$

![[ai-k11-entropy-binary-curve-04.png]]

**Analisis Teknis Kurva (*Binary Entropy* pada ID3):**
- **Sumbu Horizontal ($p$) & Sumbu Vertikal ($\text{Entropy}(S)$):** Sumbu $x$ merepresentasikan proporsi kelas positif $p \in [0, 1]$ dan sumbu $y$ menyatakan tingkat ketidakhomogenan (*impurity*) dalam satuan bit pada rentang $[0, 1]$.
- **Bentuk Kurva Simetris:** Kurva berbentuk kubah cekung ke bawah, menyentuh nilai $0$ di kedua ujung ekstrem ($p = 0$ dan $p = 1$, kelas murni) dan mencapai puncak maksimum $\text{Entropy}(S) = 1{,}0$ tepat di $p = 0{,}5$ (komposisi seimbang $50\%\text{–}50\%$).

Untuk mengevaluasi seberapa baik sebuah atribut memecah simpul induk $p$ menjadi $k$ partisi anak, algoritme ID3 menggunakan kriteria **Information Gain ($\text{GAIN}_{\text{split}}$)**, yaitu **penurunan *Entropy*** setelah pemisahan:

$$\text{GAIN}_{\text{split}} = \text{Entropy}(p) - \left(\sum_{i=1}^{k} \frac{n_i}{n}\,\text{Entropy}(i)\right)$$

*Keterangan:*
- $\text{Entropy}(p)$ : Nilai entropi pada simpul induk $p$ sebelum dipecah.
- $k$ : Jumlah cabang/partisi hasil pemecahan berdasarkan nilai unik atribut.
- $n$ : Total jumlah data di simpul induk $p$.
- $n_i$ : Jumlah data yang masuk ke partisi anak ke-$i$.
- $\text{Entropy}(i)$ : Nilai entropi pada partisi anak ke-$i$.
- **Aturan Pemilihan ID3:** Pada setiap simpul keputusan, pilih atribut dengan **$\text{GAIN}_{\text{split}}$ terbesar** (yang ekuivalen dengan menghasilkan rata-rata entropi anak tertimbang terkecil).

> [!navigasi] Navigasi Subbab
> [[#2. Inductive Learning, Generalisasi, & Trade-off Overfitting|Sebelumnya: 2. Inductive Learning & Overfitting]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Algoritme ID3, Ekstraksi Aturan, & Studi Kasus Latihan|Selanjutnya: 4. Algoritme ID3 & Studi Kasus]]

---

## 4. Algoritme ID3, Ekstraksi Aturan, & Studi Kasus Latihan

### 4.1 Tracing Lengkap Algoritme ID3 (Dataset Play Tennis)

Pertimbangkan dataset pelatihan $14$ observasi cuaca (**Outlook**, **Temperature**, **Humidity**, **Windy**) untuk memprediksi keputusan bermain (**Play?**): $9$ kelas `yes` dan $5$ kelas `no`.

#### Langkah 1: Hitung Entropy Simpul Akar (Root)
$$\text{Entropy}(\text{Root}) = -\frac{9}{14}\log_2\left(\frac{9}{14}\right) - \frac{5}{14}\log_2\left(\frac{5}{14}\right) \approx \mathbf{0{,}94\text{ bits}}$$

#### Langkah 2: Hitung Information Gain Keempat Atribut Kandidat di Root

![[ai-k11-id3-root-selection-05.png]]

**Analisis Teknis Diagram (Pemilihan Akar Pohon ID3):**

| Atribut Kandidat | Partisi & Entropy Anak | Rata-rata Entropi Tertimbang | Information Gain |
| :--- | :--- | :--- | :---: |
| **outlook** | `sunny` ($2\text{Y}, 3\text{N} \to 0{,}97$), `overcast` ($4\text{Y}, 0\text{N} \to 0{,}0$), `rainy` ($3\text{Y}, 2\text{N} \to 0{,}97$) | $\frac{5}{14}(0{,}97) + \frac{4}{14}(0{,}0) + \frac{5}{14}(0{,}97) = 0{,}69\text{ bits}$ | **$0{,}25\text{ bits}$ (Terbesar)** |
| **humidity** | `high` ($3\text{Y}, 4\text{N} \to 0{,}98$), `normal` ($6\text{Y}, 1\text{N} \to 0{,}59$) | $\frac{7}{14}(0{,}98) + \frac{7}{14}(0{,}59) = 0{,}79\text{ bits}$ | $0{,}15\text{ bits}$ |
| **windy** | `FALSE` ($6\text{Y}, 2\text{N} \to 0{,}81$), `TRUE` ($3\text{Y}, 3\text{N} \to 1{,}0$) | $\frac{8}{14}(0{,}81) + \frac{6}{14}(1{,}0) = 0{,}89\text{ bits}$ | $0{,}05\text{ bits}$ |
| **temperature** | `hot` ($2\text{Y}, 2\text{N} \to 1{,}0$), `mild` ($4\text{Y}, 2\text{N} \to 0{,}92$), `cool` ($3\text{Y}, 1\text{N} \to 0{,}81$) | $\frac{4}{14}(1{,}0) + \frac{6}{14}(0{,}92) + \frac{4}{14}(0{,}81) = 0{,}91\text{ bits}$ | $0{,}03\text{ bits}$ |

Karena `outlook` memiliki *Information Gain* tertinggi ($0{,}25\text{ bits}$), **`outlook` dipilih sebagai Root Node**. Cabang `outlook = overcast` langsung homogen ($4/4\text{ yes}$, entropi $0{,}0$), sehingga langsung menjadi **simpul daun `Yes`**.

#### Langkah 3: Rekursi pada Cabang `outlook = sunny` ($5$ data: $2\text{ yes}, 3\text{ no}$; Entropy $= 0{,}97\text{ bits}$)

![[ai-k11-id3-sunny-branch-06.png]]

**Analisis Teknis Diagram (Cabang `outlook = sunny`):**
- **humidity:** Memisahkan sempurna menjadi `high` ($3\text{ no}, 0\text{ yes} \to 0{,}0\text{ bits}$) dan `normal` ($2\text{ yes}, 0\text{ no} \to 0{,}0\text{ bits}$), menghasilkan sisa entropi $0{,}0$ dan **Gain $= 0{,}97\text{ bits}$ (Maksimal)**.
- **temperature:** Menghasilkan sisa entropi $0{,}40\text{ bits}$ (**Gain $= 0{,}57\text{ bits}$**).
- **windy:** Menghasilkan sisa entropi $0{,}95\text{ bits}$ (**Gain $= 0{,}02\text{ bits}$**).
- **Keputusan:** Pilih **`humidity`**; kedua cabangnya (`high -> No`, `normal -> Yes`) langsung menjadi daun murni.

#### Langkah 4: Rekursi pada Cabang `outlook = rainy` ($5$ data: $3\text{ yes}, 2\text{ no}$; Entropy $= 0{,}97\text{ bits}$)

![[ai-k11-id3-rainy-branch-07.png]]

**Analisis Teknis Diagram (Cabang `outlook = rainy`):**
- **windy:** Memisahkan sempurna menjadi `false` ($3\text{ yes}, 0\text{ no} \to 0{,}0\text{ bits}$) dan `true` ($2\text{ no}, 0\text{ yes} \to 0{,}0\text{ bits}$), menghasilkan sisa entropi $0{,}0$ dan **Gain $= 0{,}97\text{ bits}$ (Maksimal)**.
- **humidity** & **temperature:** Keduanya menghasilkan sisa entropi $0{,}95\text{ bits}$ (**Gain $= 0{,}02\text{ bits}$**; perhatikan tidak ada nilai `hot` pada sub-data `rainy` sehingga cabangnya $\emptyset$).
- **Keputusan:** Pilih **`windy`**; kedua cabangnya (`false -> Yes`, `true -> No`) langsung menjadi daun murni.

#### Langkah 5: Pohon Keputusan Final ID3

![[ai-k11-id3-final-tree-08.png]]

**Analisis Teknis Diagram (Pohon Keputusan Final):**
- Seluruh daun memiliki entropi $0{,}0$ dan kedalaman maksimum pohon hanya 2 tingkat (`outlook` $\to$ `humidity`/`windy`).
- Perhatikan bahwa atribut `temperature` tidak pernah dipakai di dalam pohon karena *Information Gain*-nya kalah di setiap percabangan—ini sejalan dengan prinsip *Ockham's Razor* untuk menghasilkan pohon paling ringkas.

### 4.2 Konversi Pohon Keputusan Menjadi Aturan (Tree to Rules)

Setiap jalur dari simpul akar menuju simpul daun dapat ditransformasikan menjadi satu aturan produksi konjungtif (`IF ... AND ... THEN ...`):

```mermaid
flowchart TD
    O["Outlook"] -->|Sunny| H["Humidity"]
    O -->|Overcast| L3["Play = Yes (R3)"]
    O -->|Rain| W["Wind"]
    H -->|High| L1["Play = No (R1)"]
    H -->|Normal| L2["Play = Yes (R2)"]
    W -->|Strong| L4["Play = No (R4)"]
    W -->|Weak| L5["Play = Yes (R5)"]
```

- **$R_1$:** `IF (Outlook = Sunny) AND (Humidity = High) THEN Play = No`
- **$R_2$:** `IF (Outlook = Sunny) AND (Humidity = Normal) THEN Play = Yes`
- **$R_3$:** `IF (Outlook = Overcast) THEN Play = Yes`
- **$R_4$:** `IF (Outlook = Rain) AND (Wind = Strong) THEN Play = No`
- **$R_5$:** `IF (Outlook = Rain) AND (Wind = Weak) THEN Play = Yes`

### 4.3 Studi Kasus Latihan: Restaurant Wait & Prediksi Hipertensi

#### A. Masalah Menunggu Meja Restoran (*Attribute-Based Representation*)

Pada contoh klasik *Russell & Norvig*, agen belajar memprediksi apakah pelanggan bersedia menunggu meja (`Target Wait`: `T` atau `F`) berdasarkan 10 atribut (*Alternate, Bar, Fri/Sat, Hungry, Patrons, Price, Raining, Reservation, Type, WaitEstimate*) pada 12 contoh latih:

| Example | Alt | Bar | Fri | Hun | Pat | Price | Rain | Res | Type | Est | Target Wait |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| $X_1$ | T | F | F | T | Some | `\$\$\$` | F | T | French | 0–10 | **T** |
| $X_2$ | T | F | F | T | Full | `\$` | F | F | Thai | 30–60 | **F** |
| $X_3$ | F | T | F | F | Some | `\$` | F | F | Burger | 0–10 | **T** |
| $X_4$ | T | F | T | T | Full | `\$` | F | F | Thai | 10–30 | **T** |
| $X_5$ | T | F | T | F | Full | `\$\$\$` | F | T | French | >60 | **F** |
| $X_6$ | F | T | F | T | Some | `\$\$` | T | T | Italian | 0–10 | **T** |
| $X_7$ | F | T | F | F | None | `\$` | T | F | Burger | 0–10 | **F** |
| $X_8$ | F | F | F | T | Some | `\$\$` | T | T | Thai | 0–10 | **T** |
| $X_9$ | F | T | T | F | Full | `\$` | T | F | Burger | >60 | **F** |
| $X_{10}$ | T | T | T | T | Full | `\$\$\$` | F | T | Italian | 10–30 | **F** |
| $X_{11}$ | F | F | F | F | None | `\$` | F | F | Thai | 0–10 | **F** |
| $X_{12}$ | T | T | T | T | Full | `\$` | F | F | Burger | 30–60 | **T** |

#### B. Latihan Sampel Prediksi Hipertensi

| Nama | Usia | Berat | Kelamin | Hipertensi |
| :--- | :--- | :--- | :--- | :---: |
| Ali | muda | overweight | pria | **ya** |
| Edi | muda | underweight | pria | **tidak** |
| Annie | muda | average | wanita | **tidak** |
| Budiman | tua | overweight | pria | **tidak** |
| Herman | tua | overweight | pria | **ya** |
| Didi | muda | underweight | pria | **tidak** |
| Rina | tua | overweight | wanita | **ya** |
| Gatot | tua | average | pria | **tidak** |

**Ringkasan Penentuan Node Terpilih (ID3):**
- **Entropy Root ($3$ `ya`, $5$ `tidak`):** $-\frac{3}{8}\log_2\frac{3}{8} - \frac{5}{8}\log_2\frac{5}{8} \approx 0{,}954\text{ bits}$.
- **Pemilihan Root:** `Berat` menghasilkan **Gain $= 0{,}549\text{ bits}$** (tertinggi dibanding `Usia` $= 0{,}049$ dan `Kelamin` $= 0{,}016$). Cabang `underweight` ($2/2$ `tidak`) dan `average` ($2/2$ `tidak`) langsung menjadi daun murni `tidak`.
- **Catatan Data Konflik (*Noisy Examples*):** Pada cabang `Berat = overweight`, kasus Budiman (`tua, overweight, pria -> tidak`) dan Herman (`tua, overweight, pria -> ya`) memiliki nilai atribut identik dengan label berbeda. Pada situasi ini pohon keputusan menghentikan pemecahan saat tidak ada atribut tersisa dan mengambil keputusan berdasarkan suara mayoritas (*majority vote*) atau distribusi peluang kelas.

> [!navigasi] Navigasi Subbab
> [[#3. Teori Informasi: Entropy & Information Gain|Sebelumnya: 3. Teori Informasi (Entropy & Gain)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Esai Interaktif (Arsip UAS AI 2021 &amp; UAS AI 2023)
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **2 soal esai** salinan langsung (*copy-paste* persis) dari arsip soal UAS:
> 1. **Soal 1 (UAS 2021):** Pembangunan pohon keputusan **ID3** lengkap pada dataset *Inflated?* ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **Decision Tree** Soal No. 2).
> 2. **Soal 2 (UAS 2023):** Penentuan atribut **root** (*Entropy* &amp; *Information Gain*) pada dataset risiko pengemudi mobil ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal SHW** Soal No. 5).

![[K11_Learning_from_Observation_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K11_Learning_from_Observation_Soal.html`](../Soal/K11_Learning_from_Observation_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Algoritme ID3, Ekstraksi Aturan, & Studi Kasus Latihan|Sebelumnya: 4. Algoritme ID3 & Studi Kasus]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K11: Learning from Observation & Decision Tree</b>"]

    Root --> B1["<b>1. Arsitektur Learning Agent</b>"]
    Root --> B2["<b>2. Inductive Learning & Generalisasi</b>"]
    Root --> B3["<b>3. Teori Informasi (Entropy & Gain)</b>"]
    Root --> B4["<b>4. Algoritme ID3 & Ekstraksi Aturan</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Empat Komponen Russell-Norvig</b><br/>- Critic nilai kinerja terhadap performance standard<br/>- Learning Element ubah Performance Element<br/>- Problem Generator dorong eksperimen eksploratif"]
    B1 --> B1_2["<b>Tiga Paradigma Pembelajaran</b><br/>- Supervised: pasangan input-output berlabel (x, f(x))<br/>- Unsupervised: temukan pola/klaster tanpa label<br/>- Reinforcement: maksimalkan sinyal reward good/bad"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Ockham's Razor & Overfitting</b><br/>- Pilih hipotesa paling sederhana yang konsisten<br/>- Trade-off antara consistency vs simplicity<br/>- Overfitting cocok di latih, gagal di data unseen"]
    B2 --> B2_2["<b>Pencarian Ruang Hipotesa</b><br/>- Hypothesis space terlalu kecil → unrealisable<br/>- Terlalu besar → lambat & rawan overfit<br/>- Siklus identik dengan metode ilmiah empiris"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Entropy sebagai Pengukur Impurity</b><br/>- Entropy(t) = -∑ p(j|t) log2 p(j|t)<br/>- Nilai 0.0 (homogen) hingga log2 nc (merata)<br/>- Kurva biner memuncak 1.0 bit di p = 0.5"]
    B3 --> B3_2["<b>Information Gain (GAINsplit)</b><br/>- Selisih entropi induk dikurangi rata-rata anak<br/>- Mengukur penurunan ketidakpastian tiap atribut<br/>- Atribut dengan Gain terbesar dipilih jadi pemecah"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Rekursi Pohon ID3 (Play Tennis)</b><br/>- Root outlook (Gain 0.25) pecah jadi 3 cabang<br/>- Overcast murni Yes; sunny→humidity; rainy→windy<br/>- Setiap jalur akar-daun jadi aturan IF-THEN"]
    B4 --> B4_2["<b>Kasus Praktis & Data Derau</b><br/>- Restaurant Wait: 10 atribut, 12 contoh latih<br/>- Hipertensi: Berat jadi root (Gain 0.549 bit)<br/>- Konflik label identik ditangani via majority vote"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[AI|Halaman Utama AI]]
