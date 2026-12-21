---
title: "P, NP, NP-Complete, dan Reduksi Polinomial"
course: "Analisis Algoritme"
meeting: "K13"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K13 P, NP, NP-Complete, dan Reduksi Polinomial

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K12_Algoritme_Graf|K12 Algoritme Graf]] | **Index Matkul:** [[Sesi UTS_Analgor|Analisis Algoritme]] | **Selanjutnya:** [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ini membahas klasifikasi **kesulitan intrinsik persoalan komputasi** berdasarkan ada tidaknya algoritme efisien (waktu polinomial $O(n^c)$). Persoalan yang dapat diselesaikan dalam waktu polinomial masuk ke kelas **P** (*tractable*), sedangkan persoalan yang verifikasi kebenaran solusinya (*certificate*) dapat dilakukan dalam waktu polinomial masuk ke kelas **NP**. Alat utama untuk membandingkan tingkat kesulitan antarpersoalan adalah **reduksi polinomial** ($A \le_P B$), yang menyatakan bahwa $B$ setidaknya sama sulitnya dengan $A$. Puncak kesulitan dalam NP adalah kelas **NP-Complete** (dimulai dari **SAT** melalui Teorema Cook–Levin dan diperluas oleh Dick Karp), yang berbeda dengan **NP-Hard** karena NP-Hard tidak wajib berada di dalam NP. Hingga kini, apakah **$\text{P} = \text{NP}$** atau **$\text{P} \ne \text{NP}$** masih menjadi salah satu dari tujuh *Millennium Prize Problems*.

**Sumber materi.** [[Analgor/Materi/Pertemuan 13 Kompleksitas-ok.pptx|Slide kuliah Pertemuan 13 (P, Reduksi Polinomial, NP, NP-Complete)]] (55 slide), disertai rujukan soal dari [[Analgor/Soal/Latihan Soal K13 - P, NP, NP-Complete, & Reduksi Polinomial.pdf|Latihan Soal K13]] serta [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Efisiensi Algoritme, Tractable vs. Intractable, & Kelas P|1. Efisiensi Algoritme, Tractable vs. Intractable, & Kelas P]]
>   - [[#1.1 Pertumbuhan Polinomial vs. Eksponensial|1.1 Pertumbuhan Polinomial vs. Eksponensial]]
>   - [[#1.2 Easy Problems (Kelas P) vs. Intractable Problems|1.2 Easy Problems (Kelas P) vs. Intractable Problems]]
> - [[#2. Reduksi Polinomial|2. Reduksi Polinomial]]
>   - [[#2.1 Definisi Formal & Contoh Reduksi Dasar|2.1 Definisi Formal & Contoh Reduksi Dasar]]
>   - [[#2.2 Studi Kasus Reduksi: Vertex Cover, Clique, & HCP ke TSP|2.2 Studi Kasus Reduksi: Vertex Cover, Clique, & HCP ke TSP]]
>   - [[#2.3 Reduksi 3-SAT ke Clique|2.3 Reduksi 3-SAT ke Clique]]
> - [[#3. Komputasi Nondeterministik & Kelas NP|3. Komputasi Nondeterministik & Kelas NP]]
>   - [[#3.1 Mesin Turing & Algoritme Nondeterministik|3.1 Mesin Turing & Algoritme Nondeterministik]]
>   - [[#3.2 Verifikasi Polinomial (Certificate), Kelas NP, & Masalah P vs. NP|3.2 Verifikasi Polinomial (Certificate), Kelas NP, & Masalah P vs. NP]]
> - [[#4. NP-Complete, Teorema Cook–Levin, & NP-Hard|4. NP-Complete, Teorema Cook–Levin, & NP-Hard]]
>   - [[#4.1 Definisi NP-Complete & Teknik Pembuktiannya|4.1 Definisi NP-Complete & Teknik Pembuktiannya]]
>   - [[#4.2 Boolean Satisfiability (SAT) & Bagan Reduksi Dick Karp|4.2 Boolean Satisfiability (SAT) & Bagan Reduksi Dick Karp]]
>   - [[#4.3 NP-Hard & Ringkasan Taksonomi Kelas Kompleksitas|4.3 NP-Hard & Ringkasan Taksonomi Kelas Kompleksitas]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Efisiensi Algoritme, Tractable vs. Intractable, & Kelas P

### 1.1 Pertumbuhan Polinomial vs. Eksponensial

Dalam ilmu komputer teoretis, batas antara algoritme yang dipandang **efisien** (*good/tractable*) dan **tidak efisien** (*bad/intractable*) ditarik pada batas **waktu polinomial** (*polynomial time*). Suatu algoritme dikatakan berjalan dalam waktu polinomial apabila waktu eksekusinya dibatasi oleh:

$$
T(n) = O(n^c)
$$

*Keterangan:*
- $n$: Ukuran masukan (*input size*), biasanya diukur dalam jumlah bit atau jumlah elemen masukan.
- $c$: Suatu bilangan konstanta positif yang tetap dan tidak bergantung pada $n$ (misalnya $c = 1, 2, 3, 10$).

| Kategori Fungsi | Contoh Laju Pertumbuhan | Status Efisiensi |
|---|---|---|
| **Konstan & Logaritmik** | $O(1)$, $O(\log n)$, $O(\log^c n)$ | Efisien (Polinomial) |
| **Sublinear, Linear, & Log-Linear** | $O(n^r)$ dengan $0 < r < 1$, $O(n)$, $O(n \log n)$ | Efisien (Polinomial) |
| **Kuadratik, Kubik, & Polinomial Umum** | $O(n^2)$, $O(n^3)$, $O(n^c)$ dengan $c \ge 1$ | Efisien (Polinomial) |
| **Superpolinomial / Eksponensial / Faktorial** | $O(n^{\log n})$, $O(r^n)$ dengan $r > 1$, $O(2^n)$, $O(n^n)$, $O(n!)$ | **Tidak Efisien (Intractable)** |

![[analgor-p13-polynomial-vs-exponential-growth-01.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-polynomial-vs-exponential-growth-01.png`):
- **Sumbu Grafik:** Sumbu horizontal menunjukkan ukuran masukan $n$ dari $2$ hingga $8$, sedangkan sumbu vertikal berskala logaritmik (kelipatan dua: $1, 2, 4, \dots, 4096$) menunjukkan jumlah operasi/langkah komputasi.
- **Pola Kurva:** Seluruh fungsi efisien ($1, \log n, n, n\log n, n^2$) melandai pada skala logaritmik tersebut, sedangkan kurva eksponensial ($2^n$) menanjak secara garis lurus miring tajam dan kurva faktorial ($n!$) melesat hampir vertikal melewati $4096$ bahkan sebelum $n = 7$.
- **Implikasi Praktis:** Mempelajari batas polinomial penting agar perancang sistem mampu mengenali apakah suatu masalah mungkin diselesaikan secara eksak dan cepat, atau justru harus beralih ke metode **aproksimasi/heuristik** karena ketiadaan solusi polinomial.

### 1.2 Easy Problems (Kelas P) vs. Intractable Problems

- **Kelas P (*Polynomial Time*):** Himpunan seluruh *decision problem* (persoalan berjawaban Ya/Tidak) yang dapat diselesaikan secara deterministik oleh algoritme berwaktu polinomial $O(n^c)$. Persoalan di dalam P disebut **tractable** (*easy / mudah*), contohnya pengurutan larik (*sorting*), pencarian nilai minimum, dan pencarian lintasan terpendek (*Shortest Path* pada graf berbobot nonnegatif).
- **Intractable Problems (*Hard*):** Persoalan yang hingga saat ini belum diketahui memiliki algoritme waktu polinomial (umumnya membutuhkan $O(2^n)$ atau $O(n!)$), misalnya **Longest Path** (mencari lintasan sederhana terpanjang antara dua kota $A$ dan $B$) dan **faktorisasi bilangan prima raksasa** (jika perkalian $64679 \times 37783 = 2443766657$ mudah, memecah balik bilangan ratusan digit menjadi dua faktor primanya tergolong sangat sulit).
- **Batas Tertinggi (*Undecidable*):** Selain masalah *intractable*, ada masalah yang bahkan tidak dapat diselesaikan oleh algoritme mana pun untuk semua masukan (*undecidable*), seperti **Halting Problem** (menentukan apakah sembarang program akan berhenti atau berjalan selamanya hanya dengan menjalankannya dapat ikut berjalan tak hingga).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Reduksi Polinomial|Selanjutnya: 2. Reduksi Polinomial]]

---

## 2. Reduksi Polinomial

### 2.1 Definisi Formal & Contoh Reduksi Dasar

Bagaimana cara membandingkan tingkat kesulitan dua persoalan komputasi $A$ dan $B$ ketika kita belum mengetahui algoritme terbaik untuk keduanya? Kita menggunakan **reduksi polinomial** (*polynomial-time reduction*).

Sebuah persoalan $A$ dikatakan dapat direduksi secara polinomial ke persoalan $B$, ditulis:

$$
A \le_P B
$$

*Keterangan:*
- $A, B$: Dua persoalan komputasi (umumnya dalam bentuk *decision problem*).
- Simbol $\le_P$: Menunjukkan bahwa setiap instans masukan persoalan $A$ dapat ditransformasikan menjadi instans persoalan $B$ dalam waktu **polinomial**, lalu solusi $B$ dipakai untuk menjawab $A$ tanpa tambahan kerja superpolinomial.

**Makna Intuitif $A \le_P B$:**
1. *"Jika kita bisa menyelesaikan $B$ secara efisien, maka kita pasti bisa menyelesaikan $A$ secara efisien."*
2. Persoalan **$A$ tidak lebih sulit daripada $B$**, atau dengan kata lain: **persoalan $B$ setidaknya sama sulitnya (*at least as hard*) dengan $A$**.

**Contoh 1 — Mencari Elemen Terkecil $\le_P$ Pengurutan (*Sorting*):**
Misalkan $A$ adalah persoalan mencari nilai terkecil pada sebuah larik $I$, dan $B$ adalah persoalan mengurutkan larik secara menaik. Kita dapat mereduksi $A$ ke $B$ dengan: (1) mengurutkan $I$ menjadi $I'$ menggunakan algoritme $B$ ($O(n \log n)$), lalu (2) mengembalikan elemen pertama $I'[0]$ ($O(1)$). Karena biaya tambahan hanya $O(1)$ (polinomial), maka $A \le_P B$.

**Contoh 2 — Kesetaraan Polinomial `COMPOSITE` $\equiv_P$ `PRIME`:**

![[analgor-p13-composite-prime-reduction-02.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-composite-prime-reduction-02.png`):
- **Dua Kotak Prosedur:** Kotak kiri mengimplementasikan `COMPOSITE(x)` dengan memanggil `PRIME(x)` lalu membalik nilai boolean-nya (`TRUE` $\leftrightarrow$ `FALSE`). Kotak kanan mengimplementasikan `PRIME(x)` dengan memanggil `COMPOSITE(x)` dan membalik hasilnya.
- **Kesimpulan Matematis:** Karena pembalikan nilai boolean hanya memakan waktu konstan $O(1)$, berlaku $\text{COMPOSITE} \le_P \text{PRIME}$ sekaligus $\text{PRIME} \le_P \text{COMPOSITE}$. Kondisi reduksi dua arah ini ditulis sebagai **$\text{COMPOSITE} \equiv_P \text{PRIME}$**, yang membuktikan bahwa $A \le_P B$ **tidak** berarti $A$ harus lebih sederhana daripada $B$ — keduanya bisa berada pada tingkat kesulitan yang persis sama.

### 2.2 Studi Kasus Reduksi: Vertex Cover, Clique, & HCP ke TSP

Tiga persoalan graf klasik yang sering dihubungkan lewat reduksi polinomial:

- **Vertex Cover:** Diberikan graf tak berarah $G = (V, E)$ dan bilangan bulat $k$. Apakah ada subset simpul $S \subseteq V$ berukuran $|S| \le k$ sedemikian sehingga untuk setiap sisi $(v, w) \in E$, paling sedikit satu ujungnya berada di $S$ ($v \in S$ atau $w \in S$)?
- **Clique:** Diberikan graf tak berarah $G = (V, E)$ dan bilangan bulat $k$. Apakah ada subset simpul $S \subseteq V$ berukuran $|S| \ge k$ yang seluruh pasangannya saling terhubung oleh sisi (membentuk subgraf lengkap)?

![[analgor-p13-vertex-cover-example-03.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-vertex-cover-example-03.png`):
- **Graf Bipartit-Like 10 Simpul:** Sisi kiri terdiri atas simpul $1\text{--}5$ dan sisi kanan simpul $6\text{--}10$, dengan empat sisi horizontal tebal merah ($1\text{--}6, 2\text{--}7, 3\text{--}8, 5\text{--}10$) yang saling terpisah (tidak berbagi titik ujung).
- **Mengapa $k=4$ `YES` tetapi $k=3$ `NO`:** Keempat sisi merah saling lepas sehingga menutupi semuanya saja mutlak memerlukan minimal $4$ simpul. Dengan memilih $S = \{3, 4, 6, 7\}$ (berukuran $4$), seluruh sisi pada graf tertutup (`YES`), sedangkan ukuran $3$ mustahil (`NO`).

![[analgor-p13-vertex-cover-clique-reduction-04.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-vertex-cover-clique-reduction-04.png`):
- **Klaim Utama:** $\text{VERTEX COVER} \equiv_P \text{CLIQUE}$.
- **Konstruksi Graf Komplemen $G'$:** Untuk graf asal $G = (V, E)$, bentuk komplemennya $G' = (V, E')$ di mana $(v, w) \in E' \iff (v, w) \notin E$ (pasangan yang tidak bertetangga di $G$ dibuat bertetangga di $G'$, dan sebaliknya).
- **Teorema & Bukti Inti:** **$G$ memiliki *clique* berukuran $k$ jika dan hanya jika $G'$ memiliki *vertex cover* berukuran $|V| - k$.**
  - Pada ilustrasi: $G$ (kiri, 6 simpul) memiliki *clique* biru $\{u, v, x, y\}$ berukuran $k = 4$; tepat pada graf komplemen $G'$ (kanan), himpunan komplemennya $\{w, z\} = V \setminus \{u, v, x, y\}$ berukuran $6 - 4 = 2$ membentuk *vertex cover* hijau yang menyentuh seluruh sisi di $E'$.
  - *Bukti Kontrapositif:* Jika $S'$ adalah *vertex cover* di $G'$, maka setiap sisi $(v,w) \in E'$ memiliki minimal satu ujung di $S'$. Akibatnya, jika dua simpul $v, w \notin S'$ (artinya keduanya anggota $S = V \setminus S'$), tidak mungkin $(v, w) \in E'$, sehingga pasti $(v, w) \in E$. Jadi $S$ adalah *clique* di $G$ berukuran $|V| - |S'| = k$.

#### Reduksi Hamiltonian Circuit Problem (HCP) ke Traveling Salesman Problem (TSP):
Untuk membuktikan bahwa persoalan **HCP** (apakah graf $G$ dengan $n$ simpul memiliki sirkuit yang mengunjungi tiap simpul tepat sekali) sama sulitnya dengan **TSP** ($\text{HCP} \le_P \text{TSP}$), kita mentransformasikan instans $G$ menjadi instans graf lengkap berbobot untuk TSP:
- Beri **bobot $1$** untuk setiap sisi yang **ada di $G$** (dan bobot $> 1$, misalnya $2$, untuk pasangan simpul yang tidak memiliki sisi di $G$).
- Jalankan keputusan TSP dengan target ambang **$\text{total bobot} \le n$** (jumlah simpul).
- Karena tur TSP mengunjungi tepat $n$ simpul melalui $n$ sisi, total bobot $\le n$ tercapai **jika dan hanya jika seluruh $n$ sisi dalam tur berasal dari graf asli $G$ (masing-masing berbobot $1$)** — yang tepat membentuk sebuah *Hamiltonian Circuit* di $G$!

### 2.3 Reduksi 3-SAT ke Clique

Untuk membuktikan bahwa **CLIQUE** adalah **NP-Complete** dengan mereduksi dari **3-SAT** ($\text{3-SAT} \le_P \text{CLIQUE}$), kita mengubah formula 3-CNF dengan $k$ klausa menjadi sebuah graf tak berarah $G = (V, E)$ dan target ukuran klik $k$:

$$
\Phi = C_1 \land C_2 \land \dots \land C_k, \qquad C_r = (l_1^r \lor l_2^r \lor l_3^r)
$$

*Keterangan:*
- $k$: Banyaknya klausa dalam formula 3-CNF (sekaligus target ukuran *Clique*).
- $l_1^r, l_2^r, l_3^r$: Tiga literal (variabel $x_i$ atau negasinya $\neg x_i$) di dalam klausa ke-$r$.

#### Aturan Konstruksi Graf $G = (V, E)$:
1. **Simpul ($V$):** Setiap kemunculan literal pada setiap klausa menjadi **1 simpul** yang dikelompokkan dalam $k$ klaster $V_1, V_2, \dots, V_k$ (masing-masing berisi 3 simpul, sehingga total $|V| = 3k$ simpul).
2. **Sisi ($E$):** Tarik garis antara simpul $u \in V_r$ dan simpul $v \in V_s$ **jika dan hanya jika** memenuhi **dua syarat**:
   - **Beda klausa ($r \ne s$):** **tidak boleh** ada garis antar-simpul di dalam klausa yang sama.
   - **Tidak kontradiksi ($u \ne \neg v$):** **tidak boleh** menarik garis antara suatu variabel dengan negasinya (misalnya $x_1$ dengan $\neg x_1$). Sebaliknya, literal yang **sama** ($x_1$ di $C_1$ dengan $x_1$ di $C_3$) **boleh** disambungkan.
3. **Kompleksitas Konstruksi:** Terdapat $3k$ simpul dan paling banyak $\binom{3k}{2}$ pasangan yang diperiksa, sehingga konstruksi $G$ berjalan dalam waktu polinomial **$O(k^2)$**.

#### Contoh Singkat ($k = 3$ Klausa, 9 Simpul):
Misalkan $\Phi = (x_1 \lor \neg x_2 \lor \neg x_3) \land (\neg x_1 \lor x_2 \lor x_3) \land (x_1 \lor x_2 \lor x_3)$:
- Total pasangan lintas klausa adalah $3 \times 9 = 27$. Dari jumlah itu, pasangan yang saling negasi dan **dilarang** ada $6$: $(C_1{:}x_1, C_2{:}\neg x_1)$, $(C_1{:}\neg x_2, C_2{:}x_2)$, $(C_1{:}\neg x_3, C_2{:}x_3)$, $(C_1{:}\neg x_2, C_3{:}x_2)$, $(C_1{:}\neg x_3, C_3{:}x_3)$, dan $(C_2{:}\neg x_1, C_3{:}x_1)$ → sehingga graf $G$ memiliki $27 - 6 = 21$ sisi.
- Salah satu **Clique berukuran $k = 3$** adalah $\{C_1{:}x_1,\; C_2{:}x_2,\; C_3{:}x_1\}$ (ketiga simpul dari klausa berbeda dan tidak saling kontradiksi).
- **Terjemahan ke solusi 3-SAT:** tetapkan setiap literal dalam Clique bernilai `TRUE` $\implies$ **$x_1 = \text{TRUE}$, $x_2 = \text{TRUE}$, $x_3 = \text{bebas}$**, yang membuat ketiga klausa $\Phi$ bernilai `TRUE`.

#### Inti Bukti Ekuivalensi ($\Phi$ satisfiable $\iff$ $G$ punya Clique ukuran $k$):
- **($\Rightarrow$):** Jika $\Phi$ *satisfiable*, setiap klausa memiliki minimal 1 literal bernilai `TRUE`. Memilih satu literal `TRUE` dari tiap klausa menghasilkan $k$ simpul dari $k$ klausa berbeda tanpa kontradiksi (karena semua `TRUE`), sehingga seluruh pasangannya pasti terhubung → **Clique ukuran $k$**.
- **($\Leftarrow$):** Jika $G$ memiliki Clique ukuran $k$, ketiadaan sisi dalam satu klausa memaksa ke-$k$ simpul berasal dari $k$ klausa berbeda (tepat 1 per klausa), dan ketiadaan sisi antar-negasi menjamin seluruh literal dalam Clique konsisten untuk diberi nilai `TRUE` → seluruh klausa terpenuhi → **$\Phi$ satisfiable**.

> [!navigasi] Navigasi Subbab
> [[#1. Efisiensi Algoritme, Tractable vs. Intractable, & Kelas P|Sebelumnya: 1. Efisiensi Algoritme & Kelas P]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Komputasi Nondeterministik & Kelas NP|Selanjutnya: 3. Komputasi Nondeterministik & Kelas NP]]

---

## 3. Komputasi Nondeterministik & Kelas NP

### 3.1 Mesin Turing & Algoritme Nondeterministik

Secara historis, kelas **NP** (*Nondeterministic Polynomial Time*) didefinisikan menggunakan model **Mesin Turing Nondeterministik** (*Nondeterministic Turing Machine* / NTM) dengan pita berkapasitas tak hingga yang dapat membaca, menulis, dan menggeser kepala pita ke kiri atau kanan.

- **Komputasi Deterministik:** Pada setiap keadaan, langkah berikutnya tunggal dan pasti (lintasan komputasi berbentuk satu garis lurus).
- **Komputasi Nondeterministik:** Pada titik percabangan, mesin dapat menelusuri berbagai kemungkinan pilihan sekaligus, atau secara konseptual **mampu menerka (*guess*) opsi pilihan yang tepat**.

![[analgor-p13-nondeterministic-tree-height-05.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-nondeterministic-tree-height-05.png`):
- **Pengukuran Waktu Nondeterministik:** Kiri menunjukkan lintasan tunggal komputasi deterministik (tinggi $4$); kanan menunjukkan pohon percabangan komputasi nondeterministik (tinggi $4$). Waktu eksekusi nondeterministik diukur dari **tinggi pohon komputasi** (*height*), **bukan** dari jumlah total simpul yang dieksplorasi.

![[analgor-p13-nondeterministic-yes-no-06.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-nondeterministic-yes-no-06.png`):
- **Aturan Keputusan Daun:** Pada pohon kiri (*Yes Result*), terdapat **setidaknya satu simpul daun** (hitam) yang mengembalikan `YES`, sehingga keseluruhan masukan dianggap diterima (`YES input`). Pada pohon kanan (*No Result*), **seluruh daun** (merah) mengembalikan `NO`, barulah masukan ditolak (`NO input`).

Dalam penulisan pseudocode konseptual, **algoritme nondeterministik** terdiri atas dua tahap: **menerka** kandidat jawaban menggunakan fungsi pilihan (seperti `Pilih(1, n)`) dan **memverifikasi** kandidat tersebut secara polinomial diikuti `Sukses()` / `Gagal()`:

```text
Algoritma Search(A, x)
  k = Pilih(1, n)          // fase menerka (nondeterministik): pilih 1..n
  if (A[k] = x) then       // fase verifikasi (deterministik polinomial)
      write(k); Sukses()
  end
  write(-1); Gagal()
```

### 3.2 Verifikasi Polinomial (Certificate), Kelas NP, & Masalah P vs. NP

Definisi modern yang setara dengan NTM adalah definisi **verifikasi polinomial**:

> [!info] Definisi Formal Kelas NP
> **NP** adalah himpunan seluruh *decision problem* (persoalan Ya/Tidak) sedemikian sehingga apabila diberikan suatu kandidat solusi / bukti (**certificate**), terdapat algoritme deterministik yang dapat **memverifikasi kebenaran** bukti tersebut dalam **waktu polinomial** (kelas P).

Contoh konkret *certificate* dan verifikasinya:
- **Sudoku:** Diberikan papan $9 \times 9$ yang sudah terisi penuh (*certificate*), memeriksa apakah seluruh baris, kolom, dan blok $3 \times 3$ tidak mengandung angka kembar hanya memakan waktu polinomial (sangat cepat), walaupun mencari pengisiannya dari papan kosong sulit.
- **Subset Sum:** Untuk daftar $[3, 3, 7]$ dan target $6$, *certificate* berupa himpunan indeks posisi $\{1, 2\}$ dapat diverifikasi dalam waktu linear dengan menjumlahkan $3 + 3 = 6$.
- **TSP (versi keputusan "apakah ada tur berbiaya $\le K$?"):** *Certificate* berupa permutasi $n$ kota dapat diverifikasi dalam $O(n)$ dengan mengecek setiap kota muncul tepat sekali dan menjumlahkan biaya $n$ sisi untuk memastikannya $\le K$.

**Hubungan $\text{P} \subseteq \text{NP}$ & Masalah Terbuka $\text{P vs. NP}$:**
- Setiap persoalan di **P** pasti juga berada di **NP**, karena jika kita sudah bisa *menemukan* solusinya dalam waktu polinomial, maka untuk *memverifikasi* kandidat solusi apa pun kita cukup menjalankan algoritme polinomial tersebut (atau mengecek kecocokannya) dalam waktu polinomial pula.
- **Apakah $\text{P} = \text{NP}$?** Ini adalah pertanyaan terbuka paling terkenal di Ilmu Komputer dan salah satu dari tujuh **Millennium Prize Problems** berhadiah **\$1.000.000** dari *Clay Mathematics Institute*. Jika terbukti $\text{P} = \text{NP}$, maka semua persoalan yang mudah diverifikasi (termasuk kriptografi berbasis faktorisasi dan optimasi kombinatorial) ternyata juga mudah diselesaikan secara polinomial.

> [!navigasi] Navigasi Subbab
> [[#2. Reduksi Polinomial|Sebelumnya: 2. Reduksi Polinomial]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. NP-Complete, Teorema Cook–Levin, & NP-Hard|Selanjutnya: 4. NP-Complete, Teorema Cook–Levin, & NP-Hard]]

---

## 4. NP-Complete, Teorema Cook–Levin, & NP-Hard

### 4.1 Definisi NP-Complete & Teknik Pembuktiannya

Untuk mendekati pertanyaan $\text{P} = \text{NP}$, para ilmuwan mendefinisikan himpunan **persoalan tersulit di dalam kelas NP** yang disebut **NP-Complete** (NPC). Sebuah persoalan $X$ tergolong **NP-Complete** jika memenuhi **tepat dua syarat**:

$$
\text{1. } X \in \text{NP} \qquad \text{dan} \qquad \text{2. } \forall\, Y \in \text{NP},\; Y \le_P X
$$

*Keterangan:*
- Syarat 1 ($X \in \text{NP}$): Kebenaran *certificate* dari $X$ harus dapat diverifikasi dalam waktu polinomial.
- Syarat 2 ($\forall Y \in \text{NP}, Y \le_P X$): Setiap persoalan di dalam kelas NP harus dapat direduksi dalam waktu polinomial menjadi $X$ (sifat ini disebut *NP-Hard*).

**Dua Kemungkinan Besar Dunia Komputasi:**
- Jika $\text{P} = \text{NP}$, maka ketiga kelas runtuh menjadi satu: **$\text{P} = \text{NP} = \text{NP-Complete}$**. Akibatnya, jika ditemukan satu saja algoritme polinomial untuk satu masalah NP-Complete, maka **seluruh masalah NP dapat diselesaikan dalam waktu polinomial**!
- Jika $\text{P} \ne \text{NP}$, maka $\text{P}$ dan $\text{NP-Complete}$ terpisah (saling lepas di dalam $\text{NP}$), yang berarti tidak ada satu pun masalah NP-Complete yang memiliki algoritme polinomial.

**Cara Praktis Membuktikan Suatu Masalah $X$ adalah NP-Complete:**
Daripada membuktikan reduksi dari *semua* persoalan NP ke $X$ secara langsung (sangat sulit), cukup lakukan dua langkah:
1. Buktikan bahwa **$X \in \text{NP}$** (tunjukkan bentuk *certificate* dan verifikator polinomialnya).
2. Pilih satu persoalan $C$ yang **sudah diketahui NP-Complete** (seperti SAT, 3-SAT, Clique, atau Vertex Cover), lalu buktikan reduksi polinomial **$C \le_P X$** (perhatikan arah panah reduksi: **dari masalah yang sudah terbukti NP-Complete menuju ke $X$**!).

```mermaid
flowchart LR
    A["1. Buktikan X anggota NP<br/>(verifikasi certificate dalam P)"] --> C["X terbukti NP-Complete"]
    B["2. Pilih masalah NPC dikenal C<br/>dan buktikan C <=_P X"] --> C
```

### 4.2 Boolean Satisfiability (SAT) & Bagan Reduksi Dick Karp

Persoalan pertama yang berhasil dibuktikan sebagai NP-Complete (secara langsung dari definisi Mesin Turing Nondeterministik) adalah **Boolean Satisfiability (SAT)** oleh **Stephen Cook** dan **Leonid Levin (1971)** — dikenal sebagai **Teorema Cook–Levin**.

- **Definisi SAT:** Diberikan ekspresi logika atas variabel Boolean $x_1, x_2, \dots, x_n$ (lazimnya dalam *Conjunctive Normal Form* / CNF). Apakah ada penugasan nilai (*truth assignment*) yang membuat seluruh klausa bernilai `TRUE`?

![[analgor-p13-sat-decision-tree-07.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-sat-decision-tree-07.png`):
- **Ekspresi Uji:** $(a \lor b) \land (a \lor \neg c) \land (\neg a \lor b) \land (a \lor c)$ dengan $3$ variabel Boolean $a, b, c$.
- **Pohon Pencarian Biner ($2^3 = 8$ Daun):** Menelusuri seluruh kombinasi $(a, b, c)$ dari `000` hingga `111`. Enam daun kiri berwarna merah (gagal; misalnya `010` menggagalkan klausa keempat $(a \lor c)$), sedangkan dua daun kanan berwarna hijau (`110` dan `111`, yaitu $a = 1, b = 1, c \in \{0, 1\}$) memenuhi keempat klausa.
- **Kontras Pengecekan vs. Pencarian:** Memeriksa apakah suatu kombinasi (misal `110`) membuat formula benar berjalan sangat cepat dalam waktu linear terhadap panjang formula (sehingga $\text{SAT} \in \text{NP}$), sedangkan mencari kombinasi di ruang $2^n$ tumbuh eksponensial.

Pada tahun 1972, **Richard (Dick) Karp** menunjukkan bagaimana satu masalah NP-Complete (CNF-SAT) menurunkan rantai reduksi polinomial ke 21 persoalan kombinatorial klasik lainnya:

![[analgor-p13-karp-np-complete-tree-08.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-karp-np-complete-tree-08.png`):
- **Akar Pohon Reduksi:** `CNF-SAT` menurunkan `3-CNF-SAT` dan `CLIQUE`.
- **Cabang Kiri (`3-CNF-SAT`):** Mengurangi ke `3-COLOR` $\to$ `PLANAR-3-COLOR`, serta ke `DIR-HAM-CYCLE` $\to$ `HAM-CYCLE` $\to$ `TSP`.
- **Cabang Kanan (`CLIQUE`):** Mengurangi ke `IND-SET` (*Independent Set*) dan `VERTEX-COVER`, lalu dari `VERTEX-COVER` ke `SET-COVER` dan `SUBSET-SUM`, yang selanjutnya menurunkan `PARTITION`, `INTEGER PROGRAMMING`, `SCHEDULE`, dan `KNAPSACK` (versi keputusan).

### 4.3 NP-Hard & Ringkasan Taksonomi Kelas Kompleksitas

Berbeda dengan NP-Complete, sebuah persoalan dikatakan **NP-Hard** apabila setiap persoalan dalam NP dapat direduksi secara polinomial padanya ($\forall Y \in \text{NP}, Y \le_P X$), **tetapi $X$ tidak harus berada di dalam kelas NP** (bahkan mungkin verifikasi solusinya tidak berada di P, atau merupakan versi optimasi/masalah *undecidable* seperti *Halting Problem*).

![[analgor-p13-p-np-nphard-venn-09.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p13-p-np-nphard-venn-09.png`):
- **Diagram Venn (dengan asumsi $\text{P} \ne \text{NP}$):** Kelas **P** berada seluruhnya di dalam kelas **NP**. Lingkaran **NP-Hard** beririsan dengan **NP**, dan daerah irisan tepat di tengah itulah yang membentuk kelas **NP-Complete** ($\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$).
- **Urutan Tingkat Kesulitan:** Dari paling mudah ke paling sulit secara umum adalah **$\text{P} \subseteq \text{NP} \to \text{NP-Complete} \to \text{NP-Hard}$**.

| Kelas Kompleksitas | Verifiable in P Time? | Solvable in P Time? | Contoh & Implikasi |
|---|---|---|---|
| **P** | **Ya** | **Ya** | *Sorting*, *Shortest Path*, *MST* — dapat diselesaikan dan diverifikasi secara polinomial. |
| **NP** | **Ya** | Tidak diketahui (*Unknown*) | *Sudoku*, *Factoring*, plus seluruh masalah di P. |
| **NP-Complete** | **Ya** | Tidak diketahui (*Unknown*) | *SAT*, *3-SAT*, *Vertex Cover*, *Clique*, *Subset Sum*, *TSP (decision)* — terberat di NP. |
| **NP-Hard** | **Tidak** (tidak wajib di NP) | Tidak diketahui (*Unknown*) | *0/1 Knapsack (optimasi)*, *TSP (optimasi)*, *Halting Problem* — minimal sekeras NP-Complete. |

> [!tip] Implikasi Praktis Jika Menghadapi Masalah NP-Complete
> Apabila suatu masalah terbukti **NP-Complete**, harapan untuk menemukan algoritme eksak berwaktu polinomial untuk **semua** kasus masukan sangat kecil. Oleh karena itu, pendekatan rekayasa yang lazim ditempuh adalah merancang **algoritme aproksimasi** (*approximation algorithm*), memanfaatkan **heuristik / metaheuristik**, atau membatasi ukuran/struktur masukan tertentu (misalnya *Dynamic Programming* pseudopolinomial $O(nW)$ untuk *0/1 Knapsack* saat kapasitas $W$ kecil — yang belum termasuk waktu polinomial terhadap panjang representasi bit $\log_2 W$ dari $W$).

> [!navigasi] Navigasi Subbab
> [[#3. Komputasi Nondeterministik & Kelas NP|Sebelumnya: 3. Komputasi Nondeterministik & Kelas NP]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> **42 soal** mencakup 7 pilihan ganda dari [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] (nomor 29, 30, 31, 32, 33, 34, dan 35), **5 esai simulasi Reduksi Polinomial (2 esai *3-SAT* $\le_P$ *Clique* &amp; 3 esai *Vertex Cover* $\leftrightarrow$ *Clique*, lengkap dengan gambar graf SVG dan pembuktian 2 langkah NP-Complete)**, serta 30 pilihan ganda dari [[Analgor/Soal/Latihan Soal K13 - P, NP, NP-Complete, & Reduksi Polinomial.pdf|Latihan Soal K13 - P, NP, NP-Complete, & Reduksi Polinomial]]. *(Arsip UAS 2022 tidak memuat soal bab Kompleksitas P/NP.)*

![[Analgor/Soal/K13_Kompleksitas_P_NP_dan_Reduksi_Polinomial_Soal.html]]

> [!tip] Buka di Browser
> [Buka bank soal K13](../Soal/K13_Kompleksitas_P_NP_dan_Reduksi_Polinomial_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. NP-Complete, Teorema Cook–Levin, & NP-Hard|Sebelumnya: 4. NP-Complete, Teorema Cook–Levin, & NP-Hard]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K13: P, NP, NP-Complete, &amp; Reduksi Polinomial</b>"]

    Root --> B1["<b>1. Kelas P &amp; Intractability</b>"]
    Root --> B2["<b>2. Reduksi Polinomial</b>"]
    Root --> B3["<b>3. Nondeterminisme &amp; Kelas NP</b>"]
    Root --> B4["<b>4. NP-Complete &amp; NP-Hard</b>"]

    B1 --> B1_1["<b>Batas Waktu Polinomial</b><br/>- Efisien/Tractable: O(n^c) seperti O(n log n)<br/>- Intractable: eksponensial O(2^n) &amp; faktorial O(n!)<br/>- Shortest Path di P, Longest Path tergolong hard"]
    B1 --> B1_2["<b>Pseudopolinomial vs Polinomial</b><br/>- Input numerik W diukur dari panjang bit log W<br/>- DP Knapsack O(nW) bukan polinomial sejati<br/>- Halting Problem bersifat undecidable"]

    B2 --> B2_1["<b>Makna A &lt;=_P B</b><br/>- Transformasi instans A ke B dalam waktu polinomial<br/>- B setidaknya sama sulit dengan A<br/>- Bisa setara dua arah: COMPOSITE ===_P PRIME"]
    B2 --> B2_2["<b>Studi Kasus Reduksi</b><br/>- Clique k di G iff Vertex Cover |V|-k di G'<br/>- HCP &lt;=_P TSP via bobot 1 dan ambang tur &lt;= n<br/>- Find-Min &lt;=_P Sorting dengan biaya O(1)"]

    B3 --> B3_1["<b>Komputasi Nondeterministik</b><br/>- Dua fase: menerka (Pilih) dan memverifikasi<br/>- Waktu diukur dari tinggi pohon komputasi<br/>- Daun YES minimal satu cukup untuk menerima"]
    B3 --> B3_2["<b>Definisi Verifikasi NP</b><br/>- Bukti (certificate) dicek dalam waktu P<br/>- P selalu subset dari NP (P &lt;= NP)<br/>- P vs NP: Millennium Prize Problem $1 juta"]

    B4 --> B4_1["<b>Syarat &amp; Rantai Cook-Levin</b><br/>- X in NP dan semua Y in NP reduksibel ke X<br/>- SAT masalah NPC pertama (Cook-Levin 1971)<br/>- Pohon Karp (1972): 3-SAT, Clique, VC, TSP, Subset Sum"]
    B4 --> B4_2["<b>NP-Hard &amp; Strategi Praktis</b><br/>- NP-Hard tidak wajib berada di dalam NP<br/>- Urutan kesulitan: P, NP, NP-Complete, NP-Hard<br/>- Solusi praktis: aproksimasi &amp; heuristik"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]
