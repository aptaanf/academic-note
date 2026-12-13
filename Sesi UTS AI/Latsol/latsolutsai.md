# 📝 Pembahasan Lengkap Latihan UTS Kecerdasan Buatan (Genap 2025/2026)
**Mata Kuliah:** KEB1222 Kecerdasan Buatan — Program Studi S1 Kecerdasan Buatan  
**Institusi:** IPB University | **Waktu Ujian:** 120 Menit | **Sifat Ujian:** Closed Book  
**Struktur Soal:** Terdiri dari 2 Bagian Dosen (Kode Dosen: **MKD** & Kode Dosen: **KPR**)

---

## 📑 Daftar Isi

- [[#BAGIAN 1: KODE DOSEN MKD]]
  - [[#1. Pendahuluan Artificial Intelligence (Bobot: 15)]]
  - [[#2. Intelligent Agents (Bobot: 20)]]
    - [[#A. Analisis Benar (B) / Salah (S) Karakteristik Task Environment]]
    - [[#B. Formulasi PEAS Intelligent Drone Greenhouse]]
  - [[#3. Uninformed and Informed Search Strategies (Bobot: 20)]]
    - [[#Representasi Graf Pencarian & Nilai Heuristik]]
    - [[#Tabel 1: Hasil Penelusuran 5 Strategi Pencarian]]
    - [[#Trace Lengkap Langkah demi Langkah Setiap Algoritma]]
    - [[#Analisis Strategi dengan Biaya Terendah]]
- [[#BAGIAN 2: KODE DOSEN KPR]]
  - [[#1. Constraint Satisfaction Problem (CSP) — Penjadwalan Presentasi]]
    - [[#a. Formulasi Formal CSP (Variabel, Domain, Constraint)]]
    - [[#b. Eksekusi Solusi: Backtracking Murni vs Backtracking + Forward Checking]]
  - [[#2. Propositional Logic — Dunia Wumpus]]
    - [[#a. Formulasi Basis Pengetahuan (Knowledge Base - KB)]]
    - [[#b. Pembuktian Keamanan Petak Menggunakan Model Checking & Entailment]]
  - [[#3. First Order Logic (FOL) — Translasi Sintaks]]

---

# BAGIAN 1: KODE DOSEN MKD

---

## 1. Pendahuluan Artificial Intelligence (Bobot: 15)

> [!question] Soal 1
> Di dalam Buku *"Artificial Intelligence: A Modern Approach"* karangan Russell dan Norvig, definisi Kecerdasan Buatan (*Artificial Intelligence*) secara umum dapat dikelompokkan ke dalam 4 kategori. Jelaskan definisi *Artificial Intelligence* berdasarkan keempat kategori tersebut!

### Pembahasan Konseptual: Matriks Kuadran Definisi AI

Stuart Russell dan Peter Norvig mengorganisir definisi AI ke dalam matriks $2 \times 2$ yang membedakan sistem berdasarkan dua dimensi utama:
1. **Dimensi Operasional:** Apakah fokus pada **proses berpikir dan penalaran (*thought processes/reasoning*)** atau fokus pada **perilaku nyata (*behavior/action*)**.
2. **Dimensi Tolak Ukur Kinerja:** Apakah mengukur keberhasilan berdasarkan **kemiripan dengan performa manusia (*human performance*)** atau kesesuaian dengan **standar ideal rasionalitas (*rationality / ideal performance*)**.

```mermaid
quadrantChart
    title Matriks 4 Kategori Definisi AI (Russell & Norvig)
    x-axis "Manusiawi (Human-like)" --> "Rasional (Rationality)"
    y-axis "Perilaku (Acting)" --> "Penalaran (Thinking)"
    quadrant-1 "Thinking Rationally"
    quadrant-2 "Thinking Humanly"
    quadrant-3 "Acting Humanly"
    quadrant-4 "Acting Rationally"
    "Thinking Humanly (Cognitive Science)": [0.25, 0.75]
    "Thinking Rationally (Laws of Thought / Logic)": [0.75, 0.75]
    "Acting Humanly (Turing Test)": [0.25, 0.25]
    "Acting Rationally (Rational Agent Approach)": [0.75, 0.25]
```

---

### Dekonstruksi 4 Kategori Definisi:

#### 1. Berpikir Seperti Manusia (*Thinking Humanly: The Cognitive Modeling Approach*)
* **Definisi:** AI dipandang sebagai upaya membangun program komputer yang memiliki mekanisme kerja pikiran dan pemrosesan informasi yang meniru cara kerja otak manusia (*cognitive science*).
* **Fokus Utama:** Mengetahui *bagaimana* manusia berpikir melalui tiga metode ilmiah:
  1. **Introspeksi:** Mengamati jalannya pikiran kita sendiri saat menyelesaikan masalah.
  2. **Eksperimen Psikologis:** Mengamati perilaku manusia saat diberi tugas kognitif tertentu.
  3. **Pencitraan Otak (*Brain Imaging / Neuroscience*):** Memindai aktivitas neurologis otak secara riil (fMRI/EEG).
* **Contoh Representatif:** Sistem *General Problem Solver (GPS)* oleh Allen Newell dan Herbert Simon (1961), yang dirancang bukan hanya untuk memecahkan masalah, melainkan mencocokkan urutan langkah penalarannya dengan subjek manusia.

#### 2. Bertindak Seperti Manusia (*Acting Humanly: The Turing Test Approach*)
* **Definisi:** AI dipandang sebagai penciptaan mesin yang mampu melakukan fungsi-fungsi dan tindakan yang menuntut kecerdasan apabila dilakukan oleh manusia. Tolak ukur keberhasilannya adalah apakah manusia tidak dapat membedakan respons komputer dari respons manusia.
* **Fokus Utama:** Diuji melalui **Turing Test** (Alan Turing, 1950). Untuk lulus uji ini, komputer membutuhkan 6 disiplin ilmu komputer utama:
  1. *Natural Language Processing (NLP):* Untuk berkomunikasi dalam bahasa alami.
  2. *Knowledge Representation:* Untuk menyimpan apa yang diketahuinya.
  3. *Automated Reasoning:* Untuk menarik kesimpulan logis dan menjawab pertanyaan.
  4. *Machine Learning:* Untuk beradaptasi pada situasi baru dan mengenali pola.
  5. *Computer Vision:* Untuk mengenali objek visual di dunia nyata (*Total Turing Test*).
  6. *Robotics:* Untuk memanipulasi objek fisik dan bernavigasi (*Total Turing Test*).

#### 3. Berpikir Rasional (*Thinking Rationally: The "Laws of Thought" Approach*)
* **Definisi:** AI dipandang sebagai studi komputasi tentang penalaran formal yang tidak pernah salah secara inferensi logika deduktif, berakar dari hukum silogisme Aristoteles (*laws of thought*).
* **Fokus Utama:** Mengembangkan sistem formal logika (*formal logic systems*) yang menjamin bahwa jika premis-premis awal bernilai benar, maka konklusi yang ditarik dipastikan selalu benar.
* **Tantangan Utama:** 
  - Pengetahuan informal dunia nyata sangat sulit diformalkan ke dalam notasi logika yang kaku dan bebas dari ketidakpastian (*probabilistic reasoning* diperlukan).
  - Terdapat perbedaan besar antara menyelesaikan masalah secara teoritis (*in principle*) dan menyelesaikannya secara komputasi praktis (*computational intractability* / kompleksitas $NP$-hard).

#### 4. Bertindak Rasional (*Acting Rationally: The Rational Agent Approach*)
* **Definisi:** AI dipandang sebagai rekayasa perancangan **Agen Rasional (*Rational Agent*)**, yaitu entitas komputasi yang bertindak secara otonom untuk mencapai hasil terbaik yang diharapkan (*expected outcome*), atau memaksimalkan ukuran kinerja (*performance measure*) berdasarkan pengetahuan dan persepsi yang dimilikinya.
* **Fokus Utama:** Bertindak rasional mencakup penalaran logis (sebagai salah satu alat), namun lebih luas daripada berpikir rasional karena mencakup pengambilan keputusan refleks di bawah keterbatasan waktu komputasi saat penalaran formal penuh tidak memungkinkan.
* **Signifikansi Standar:** Kategori inilah yang menjadi **paradigma sentral yang diadopsi buku Russell & Norvig**, karena standar rasionalitas dapat didefinisikan secara matematis lebih presisi dan dapat digeneralisasi lebih luas dibandingkan standar peniruan manusia.

---

## 2. Intelligent Agents (Bobot: 20)

### A. Analisis Benar (B) / Salah (S) Karakteristik Task Environment

| No. | Pernyataan Soal | Benar (B) / Salah (S) | Penjelasan Singkat & Argumentasi Ilmiah |
| :---: | :--- | :---: | :--- |
| **(a)** | *Terdapat sebuah task environment di mana agent harus mempertimbangkan riwayat aksi sebelumnya. Lingkungan tersebut termasuk episodic environment.* | **SALAH (S)** | Dalam **episodic environment**, episode aksi agen bersifat independen; aksi saat ini **tidak mempengaruhi** episode berikutnya. Lingkungan di mana aksi saat ini mempengaruhi keputusan masa depan dan harus mengingat riwayat aksi adalah **sequential environment**. |
| **(b)** | *Terdapat sebuah task environment di mana agent memilih aksi hanya untuk mencapai tujuan tanpa mempertimbangkan tingkat kepuasan. Agent tersebut termasuk utility-based agent.* | **SALAH (S)** | Agen yang memilih aksi hanya berdasarkan tercapainya target kondisi biner (*sukses/gagal*) adalah **goal-based agent**. **Utility-based agent** secara spesifik mengukur *tingkat kepuasan/kebahagiaan* (*utility function*) untuk memilih jalur terbaik saat terdapat banyak alternatif tujuan atau adanya trade-off. |
| **(c)** | *Terdapat sebuah task environment di mana agent menyimpan informasi masa lalu untuk mengatasi keterbatasan observasi. Agent tersebut termasuk model-based agent.* | **BENAR (B)** | Pada lingkungan yang *partially observable*, sensor agen tidak dapat menangkap kondisi dunia secara menyeluruh saat ini. **Model-based agent** memelihara keadaan internal (*internal state*) yang merekam riwayat observasi masa lalu dan model evolusi dunia (*how the world evolves*) untuk mengisi celah informasi sensorik yang hilang. |
| **(d)** | *Terdapat task environment di mana simple reflex agent dapat selalu bertindak rasional.* | **BENAR (B)** | *Simple reflex agent* hanya mengambil keputusan berdasarkan persepsi saat ini ($P \to A$). Agen ini dapat bertindak rasional secara penuh **jika dan hanya jika** lingkungannya bersifat **fully observable** (karena seluruh informasi yang relevan untuk tindakan optimal sudah tercakup utuh pada persepsi saat ini tanpa perlu riwayat). |
| **(e)** | *Task environments untuk permainan catur dengan jam (clock) adalah fully observable, multi-agent, episodic, semi static dan discrete.* | **SALAH (S)** | Permainan catur bersifat **sequential** (bukan episodic), karena langkah pembukaan (*opening*) secara langsung menentukan keselamatan posisi bidak di babak akhir (*endgame*). Penyebutan kata *episodic* membuat klasifikasi tersebut salah secara fatal. |

---

### B. Formulasi PEAS Intelligent Drone Greenhouse

**Kasus:** Sebuah drone cerdas (*intelligent drone*) berbasis AI digunakan di dalam greenhouse untuk mengenali bunga yang siap diserbuki. Jika bunga terdeteksi sesuai kriteria, drone akan melakukan penyerbukan secara otomatis.

| Komponen PEAS | No. | Indikator Utama pada Sistem *Intelligent Drone* |
| :--- | :---: | :--- |
| **Performance Measure (P)** | **1.** | **Tingkat Akurasi & Keberhasilan Penyerbukan:** Persentase bunga matang yang berhasil diserbuki secara tepat target dan menghasilkan bakal buah optimal. |
| | **2.** | **Efisiensi Energi & Keamanan Tanaman:** Efisiensi konsumsi daya baterai per siklus terbang serta ketiadaan kerusakan fisik pada mahkota/kelopak tanaman bunga. |
| **Environment (E)** | **1.** | **Tata Ruang Greenhouse:** Lorong antar-rak tanaman, tiang penyangga atap, sistem tali gantung, serta sebaran rumpun bunga pada koordinat 3D. |
| | **2.** | **Kondisi Iklim Mikro Dinamis:** Variasi intensitas cahaya matahari/lampu grow-light, tingkat kelembaban udara, suhu greenhouse, dan hembusan angin ventilasi/fan. |
| **Actuators (A)** | **1.** | **Motor Propeller / Baling-baling Drone:** Motor *brushless* pengatur dorongan (*thrust*) untuk terbang melayang (*hovering*), berputar (*yaw*), dan bermanuver presisi 3D. |
| | **2.** | **Aplikator Penyerbukan Mekanik:** Nozel semprotan serbuk sari presisi (*micro-spray dispenser*) atau sikat getar mikro (*vibrating pollination brush*). |
| **Sensors (S)** | **1.** | **Kamera Visual RGB / Multispektral:** Kamera resolusi tinggi berfitur AI computer vision untuk mendeteksi warna, bentuk, dan tingkat kematangan serbuk sari/putik bunga. |
| | **2.** | **LiDAR / Sensor Jarak Ultrasonik:** Sensor kedalaman (*depth sensor / ToF*) untuk pemetaan jarak aman dari rintangan daun/batang dan stabilisasi posisi *hovering*. |

---

## 3. Uninformed and Informed Search Strategies (Bobot: 20)

### Representasi Graf Pencarian & Nilai Heuristik

Diberikan sebuah graf pencarian terarah (*state search graph*) dengan:
* **Start Node:** $S$ | **Goal Node:** $G$
* **Nilai Heuristik ($h$):**
  $$h(S) = 8, \quad h(A) = 5, \quad h(B) = 3, \quad h(C) = 3, \quad h(D) = 1, \quad h(G) = 0$$
* **Biaya Langkah (*Step Cost* $c$):**
  $$c(S, A) = 4, \quad c(S, C) = 5, \quad c(A, B) = 2, \quad c(C, B) = 3, \quad c(C, D) = 2, \quad c(B, G) = 4, \quad c(D, G) = 2$$
* **Aturan Urutan Suksesor (*Left-to-Right*):**
  * Suksesor dari $S$: $(A, C)$
  * Suksesor dari $A$: $(B)$
  * Suksesor dari $C$: $(B, D)$
  * Suksesor dari $B$: $(G)$
  * Suksesor dari $D$: $(G)$

```mermaid
flowchart TD
    S(("S (h=8)"))
    A(("A (h=5)"))
    B(("B (h=3)"))
    C(("C (h=3)"))
    D(("D (h=1)"))
    G((("G (h=0)")))

    S -->|4| A
    S -->|5| C
    A -->|2| B
    C -->|3| B
    C -->|2| D
    B -->|4| G
    D -->|2| G
```

---

### Tabel 1: Hasil Penelusuran 5 Strategi Pencarian

| Search Strategy | Order of Expansion | Path Found | Cost Path Found |
| :--- | :---: | :---: | :---: |
| **Depth First Search (DFS)** | `S - A - B - G` *(Contoh Soal)* | `S - A - B - G` | **10** |
| **Breadth First Search (BFS)** | `S - A - C - B - G` | `S - A - B - G` | **10** |
| **Uniform Cost Search (UCS)** | `S - A - C - B - D - G` | `S - C - D - G` | **9** |
| **Greedy (Best-First) Search** | `S - C - D - G` | `S - C - D - G` | **9** |
| **A\* Search** | `S - C - D - G` *(atau `S - C - D - A - G`)* | `S - C - D - G` | **9** |

---

### Trace Lengkap Langkah demi Langkah Setiap Algoritma:

#### 1. Breadth First Search (BFS)
* **Mekanisme Antrean:** FIFO (*First-In, First-Out*). Evaluasi dilakukan per level kedalaman graf.
* **Langkah Penelusuran:**
  1. Mulai di $S$. Queue: `[S]`.
  2. Ekspan $S \to$ Masukkan anak $A$ dan $C$ (*left-to-right*). Queue: `[A, C]`.
  3. Ekspan $A \to$ Masukkan anak $B$. Queue: `[C, B]`. Jalur ke $B$: $S \to A \to B$.
  4. Ekspan $C \to$ Anak dari $C$ adalah $B$ dan $D$. Karena $B$ sudah ada di queue, masukkan $D$. Queue: `[B, D]`.
  5. Ekspan $B$ (yang diturunkan dari $A$) $\to$ Menemukan goal $G$. Jalur selesai.
* **Urutan Ekspansi:** `S - A - C - B - G`
* **Path Found:** `S - A - B - G`
* **Cost:** $c(S,A) + c(A,B) + c(B,G) = 4 + 2 + 4 = \mathbf{10}$.

---

#### 2. Uniform Cost Search (UCS)
* **Mekanisme Antrean:** *Priority Queue* terurut menaik berdasarkan akumulasi biaya nyata $g(n)$.
* **Langkah Penelusuran:**
  1. Inisialisasi: `[(S, g=0)]`.
  2. Ekspan $S$ ($g=0$):
     - Cabang ke $A$: $g = 0 + 4 = 4$, path $S \to A$
     - Cabang ke $C$: $g = 0 + 5 = 5$, path $S \to C$
     - Queue: `[(A, g=4), (C, g=5)]`.
  3. Ekspan $A$ ($g=4$):
     - Cabang ke $B$: $g = 4 + 2 = 6$, path $S \to A \to B$
     - Queue: `[(C, g=5), (B, g=6)]`.
  4. Ekspan $C$ ($g=5$):
     - Cabang ke $B$: $g = 5 + 3 = 8$ (diabaikan karena jalur $S \to A \to B$ dengan $g=6$ lebih murah).
     - Cabang ke $D$: $g = 5 + 2 = 7$, path $S \to C \to D$
     - Queue: `[(B, g=6), (D, g=7)]`.
  5. Ekspan $B$ ($g=6$):
     - Cabang ke $G$: $g = 6 + 4 = 10$, path $S \to A \to B \to G$
     - Queue: `[(D, g=7), (G, g=10)]`.
  6. Ekspan $D$ ($g=7$):
     - Cabang ke $G$: $g = 7 + 2 = 9$, path $S \to C \to D \to G$
     - Queue: `[(G via D, g=9), (G via B, g=10)]`.
  7. Ekspan $G$ ($g=9$) $\to$ Node tujuan dikeluarkan dari antrean dengan biaya terminimal!
* **Urutan Ekspansi:** `S - A - C - B - D - G`
* **Path Found:** `S - C - D - G`
* **Cost:** $5 + 2 + 2 = \mathbf{9}$.

---

#### 3. Greedy (Best-First) Search
* **Mekanisme Antrean:** *Priority Queue* terurut menaik murni berdasarkan estimasi heuristik $h(n)$.
* **Langkah Penelusuran:**
  1. Inisialisasi: `[S (h=8)]`.
  2. Ekspan $S \to$ Muncul anak: $A (h=5)$ dan $C (h=3)$.
     - Queue: `[(C, h=3), (A, h=5)]`.
  3. Ambil nilai $h$ terkecil: Ekspan $C$ ($h=3$) $\to$ Muncul anak: $B (h=3)$ dan $D (h=1)$.
     - Queue: `[(D, h=1), (B, h=3), (A, h=5)]`.
  4. Ambil nilai $h$ terkecil: Ekspan $D$ ($h=1$) $\to$ Muncul anak: $G (h=0)$.
     - Queue: `[(G, h=0), (B, h=3), (A, h=5)]`.
  5. Ambil $G$ ($h=0$) $\to$ Goal tercapai!
* **Urutan Ekspansi:** `S - C - D - G`
* **Path Found:** `S - C - D - G`
* **Cost:** $c(S,C) + c(C,D) + c(D,G) = 5 + 2 + 2 = \mathbf{9}$.

---

#### 4. A* Search
* **Mekanisme Antrean:** *Priority Queue* terurut menaik berdasarkan fungsi evaluasi gabungan:
  $$f(n) = g(n) + h(n)$$
* **Langkah Penelusuran:**
  1. Inisialisasi: `[(S, g=0, h=8 => f=8)]`.
  2. Ekspan $S$ ($f=8$):
     - Anak $A$: $g=4, h=5 \implies f = 4 + 5 = 9$, path $S \to A$.
     - Anak $C$: $g=5, h=3 \implies f = 5 + 3 = 8$, path $S \to C$.
     - Queue: `[(C, f=8), (A, f=9)]`.
  3. Ekspan $C$ ($f=8$):
     - Anak $B$: $g=5+3=8, h=3 \implies f = 8 + 3 = 11$, path $S \to C \to B$.
     - Anak $D$: $g=5+2=7, h=1 \implies f = 7 + 1 = 8$, path $S \to C \to D$.
     - Queue: `[(D, f=8), (A, f=9), (B, f=11)]`.
  4. Ekspan $D$ ($f=8$):
     - Anak $G$: $g=7+2=9, h=0 \implies f = 9 + 0 = 9$, path $S \to C \to D \to G$.
     - Queue: `[(G, f=9), (A, f=9), (B, f=11)]`.
  5. Node dengan nilai $f$ terendah adalah $G$ ($f=9$) dan $A$ ($f=9$):
     - *Jika tie-breaking memprioritaskan goal atau generasi terkini:* Langsung mengekspan $G$ $\to$ Urutan: `S - C - D - G`.
     - *Jika tie-breaking bersifat FIFO:* Mengekspan $A$ ($f=9$) terlebih dahulu $\to$ Muncul anak $B$ ($g=6, h=3 \implies f=9$). Baru kemudian mengekspan $G$ $\to$ Urutan: `S - C - D - A - G`.
  6. Pada kedua variasi tie-breaking, jalur yang dipilih tetap konvergen pada rute optimal!
* **Urutan Ekspansi:** `S - C - D - G` *(atau `S - C - D - A - G`)*
* **Path Found:** `S - C - D - G`
* **Cost:** $5 + 2 + 2 = \mathbf{9}$.

---

### Analisis Strategi dengan Biaya Terendah

> [!important] Jawaban Pertanyaan Evaluasi Soal 3
> **Pertanyaan:** *"Dari semua strategi, strategi manakah yang menghasilkan cost path found terendah? (jawaban bisa lebih dari satu)"*
> 
> **Jawaban Resmi:**
> Biaya lintasan terendah adalah **$9$**, yang berhasil dicapai oleh **3 strategi pencarian**:
> 1. **Uniform Cost Search (UCS)** (Cost = 9, Path: `S - C - D - G`)
> 2. **Greedy (Best-First) Search** (Cost = 9, Path: `S - C - D - G`)
> 3. **A\* Search** (Cost = 9, Path: `S - C - D - G`)
> 
> *(Catatan: DFS dan BFS menghasilkan lintasan sub-optimal dengan total cost = 10 melalui rute `S - A - B - G`).*

---

# BAGIAN 2: KODE DOSEN KPR

---

## 1. Constraint Satisfaction Problem (CSP) — Penjadwalan Presentasi

### Deskripsi Masalah
* Terdapat **4 Kelompok Mahasiswa:** $K_1, K_2, K_3, K_4$.
* Waktu presentasi: **2 Hari** (Senin dan Selasa), masing-masing **2 Sesi** (Pagi dan Siang).
* Total terdapat **4 Slot Waktu Unik:**
  $$\text{Slot 1: Senin Pagi (SP)}, \quad \text{Slot 2: Senin Siang (SS)}, \quad \text{Slot 3: Selasa Pagi (TP)}, \quad \text{Slot 4: Selasa Siang (TS)}$$
* Batasan Aturan (*Constraints*):
  1. Kelompok $K_1$ dan $K_2$ **tidak boleh presentasi pada hari yang sama**.
  2. Kelompok $K_3$ **harus dijadwalkan setelah $K_1$** ($K_1 < K_3$ secara urutan waktu).
  3. **Tidak boleh ada dua kelompok dalam slot waktu yang sama** (*alldifferent*).

---

### a. Formulasi Formal CSP (Variabel, Domain, Constraint)

#### (i) Variabel:
Himpunan 4 kelompok mahasiswa yang akan dijadwalkan:
$$X = \{K_1, K_2, K_3, K_4\}$$

#### (ii) Domain:
Himpunan 4 slot waktu yang tersedia untuk setiap variabel $K_i$:
$$D_1 = D_2 = D_3 = D_4 = \{SP, SS, TP, TS\}$$
*(Untuk mempermudah komputasi aljabar, slot waktu dapat dipetakan secara kronologis: $SP = 1, SS = 2, TP = 3, TS = 4$).*
$$D = \{1, 2, 3, 4\}$$

#### (iii) Constraint (Eksplisit):
1. **Aturan Alldifferent (Tidak boleh bentrok slot waktu):**
   $$K_i \neq K_j \quad (\forall i \neq j, \quad i, j \in \{1, 2, 3, 4\})$$
2. **Aturan Perbedaan Hari antara $K_1$ dan $K_2$:**
   Kelompok $K_1$ dan $K_2$ tidak boleh sama-sama di hari Senin ($\{1, 2\}$) dan tidak boleh sama-sama di hari Selasa ($\{3, 4\}$):
   $$\text{Hari}(K_1) \neq \text{Hari}(K_2)$$
   Secara himpunan pasangan yang dilarang:
   $$(K_1, K_2) \notin \{(1, 2), (2, 1), (3, 4), (4, 3)\}$$
3. **Aturan Urutan Kronologis $K_3$ Setelah $K_1$:**
   Slot waktu kelompok $K_3$ harus bernilai lebih besar daripada slot waktu $K_1$:
   $$K_1 < K_3$$

---

### b. Eksekusi Solusi: Backtracking Murni vs Backtracking + Forward Checking

Asumsi urutan penugasan variabel (*variable ordering*): $K_1 \to K_2 \to K_3 \to K_4$.  
Asumsi urutan nilai domain (*value ordering*): $1 (SP) \to 2 (SS) \to 3 (TP) \to 4 (TS)$.

```mermaid
flowchart TD
    Start["Inisialisasi CSP: K1, K2, K3, K4"] --> AssignK1["1. Assign K1 = 1 (Senin Pagi)"]
    
    AssignK1 --> TryK2_1["Coba K2 = 1 ❌ Bentrok K1"]
    TryK2_1 --> TryK2_2["Coba K2 = 2 ❌ Hari sama Senin"]
    TryK2_2 --> AssignK2["2. Assign K2 = 3 (Selasa Pagi) ✅"]
    
    AssignK2 --> TryK3_1["Coba K3 = 1, 2, 3 ❌ Bentrok/Urutan"]
    TryK3_1 --> AssignK3["3. Assign K3 = 4 (Selasa Siang) ✅ (karena 1 < 4)"]
    
    AssignK3 --> AssignK4["4. Assign K4 = 2 (Senin Siang) ✅"]
    AssignK4 --> Goal["SOLUSI DITEMUKAN: K1=1, K2=3, K3=4, K4=2"]
```

#### (i) Pendekatan Standard Backtracking (Penelusuran Murni)
*Prinsip:* Memeriksa batasan hanya pada variabel yang *sudah di-assign* sesaat setelah nilai diberikan.

1. **Tetapkan $K_1 = 1$ (Senin Pagi).** Konsisten.
2. **Tetapkan $K_2$:**
   - Coba $K_2 = 1$: Gagal (*bentrok $K_1 \neq K_2$*).
   - Coba $K_2 = 2$: Gagal (*melanggar constraint hari yang sama dengan $K_1$ di hari Senin*).
   - Coba $K_2 = 3$ (Selasa Pagi): **Konsisten!** Tetapkan $K_2 = 3$.
3. **Tetapkan $K_3$:**
   - Coba $K_3 = 1$: Gagal (*bentrok $K_1 \neq K_3$*).
   - Coba $K_3 = 2$: Cek syarat $K_1 < K_3 \implies 1 < 2$ (Lolos). Tetapkan $K_3 = 2$.
4. **Tetapkan $K_4$:**
   - Coba $K_4 = 1$: Gagal (*bentrok $K_1$*).
   - Coba $K_4 = 2$: Gagal (*bentrok $K_3$*).
   - Coba $K_4 = 3$: Gagal (*bentrok $K_2$*).
   - Coba $K_4 = 4$ (Selasa Siang): **Konsisten!** Tetapkan $K_4 = 4$.
5. **Solusi Pertama Ditemukan:**
   $$\mathbf{K_1 = 1 \text{ (SP)}, \quad K_2 = 3 \text{ (TP)}, \quad K_3 = 2 \text{ (SS)}, \quad K_4 = 4 \text{ (TS)}}$$

---

#### (ii) Pendekatan Backtracking + Forward Checking (FC)
*Prinsip:* Setiap kali sebuah variabel di-assign, algoritma langsung **melihat ke depan (*looks ahead*)** dan memangkas (*pruning*) seluruh nilai domain variabel tetangga yang belum di-assign jika nilai tersebut melanggar batasan. Jika ada domain variabel masa depan yang menjadi himpunan kosong ($\emptyset$), algoritma langsung **segera backtrack** tanpa membuang waktu.

| Langkah Penugasan | Domain $K_1$ | Domain $K_2$ | Domain $K_3$ | Domain $K_4$ | Keterangan Pemangkasan (*Forward Checking*) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Kondisi Awal** | $\{1,2,3,4\}$ | $\{1,2,3,4\}$ | $\{1,2,3,4\}$ | $\{1,2,3,4\}$ | Seluruh domain penuh. |
| **1. Assign $K_1 = 1$** | **$\{1\}$** | $\{3,4\}$ | $\{2,3,4\}$ | $\{2,3,4\}$ | - Hapus $1$ dari $K_2, K_3, K_4$ (*alldifferent*).<br>- Hapus $2$ dari $K_2$ (*hari sama Senin*).<br>- Hapus $1$ dari $K_3$ (*karena syarat $K_1 < K_3$*). |
| **2. Assign $K_2 = 3$** | **$\{1\}$** | **$\{3\}$** | $\{2,4\}$ | $\{2,4\}$ | - Hapus $3$ dari $K_3, K_4$ (*alldifferent*). |
| **3. Assign $K_3 = 2$** | **$\{1\}$** | **$\{3\}$** | **$\{2\}$** | $\{4\}$ | - Hapus $2$ dari $K_4$ (*alldifferent*). |
| **4. Assign $K_4 = 4$** | **$\{1\}$** | **$\{3\}$** | **$\{2\}$** | **$\{4\}$** | Domain $K_4$ tersisa nilai tunggal valid: langsung assign! |

#### Perbedaan Fundamental Kedua Pendekatan:
* **Standard Backtracking** bersifat *reaktif*: ia baru mengetahui adanya jalan buntu (*deadlock*) setelah mencoba menetapkan nilai dan gagal.
* **Forward Checking** bersifat *proaktif*: ia mendeteksi potensi jalan buntu lebih awal dengan memangkas domain variabel masa depan, sehingga secara drastis mengurangi ruang pencarian (*search tree*) dan menghindari cabang pohon yang sia-sia.

---

## 2. Propositional Logic — Dunia Wumpus

```mermaid
flowchart TD
    subgraph Grid["Peta Wumpus Grid 4x4 (Kasus Soal KPR 2)"]
        direction TB
        R4["Baris 4: [ . ] [ . ] [ . ] [ . ]"]
        R3["Baris 3: [ . ] [ . ] [ . ] [ . ]"]
        R2["Baris 2: [ ? ] [ ? ] [ . ] [ . ]"]
        R1["Baris 1: [ A ] -> [ A, B ] [ ? ] [ . ]"]
    end
```

### a. Formulasi Basis Pengetahuan (Knowledge Base - KB)

Berdasarkan narasi dan ilustrasi grid:
* Indeks: $i = \text{baris}$, $j = \text{kolom}$.
* Agen memulai di sel $(1,1)$: dijamin aman, tidak ada pit ($\neg P_{1,1}$), sensor membaca tidak ada hembusan angin ($\neg B_{1,1}$).
* Agen melangkah ke sel $(1,2)$: agen berhasil masuk dengan aman ($\neg P_{1,2}$), tetapi sensor mendeteksi hembusan angin ($B_{1,2}$).

#### Dekomposisi Formula Basis Pengetahuan ($\text{KB}$):

##### 1. Fakta Observasi Sensor & Status Keamanan Sel Agen:
$$\begin{aligned}
\alpha_1 &: \neg P_{1,1} && \text{(Fakta: petak awal [1,1] bebas dari lubang pit)} \\
\alpha_2 &: \neg B_{1,1} && \text{(Observasi: tidak ada hembusan angin di sel [1,1])} \\
\alpha_3 &: \neg P_{1,2} && \text{(Fakta: petak [1,2] berhasil diinjak, aman dari pit)} \\
\alpha_4 &: B_{1,2} && \text{(Observasi: terdeteksi hembusan angin di sel [1,2])}
\end{aligned}$$

##### 2. Aksioma Fisika Kausal Wumpus (Aturan Keterhubungan Tetangga):
* Di sel $(1,1)$, sel tetangga horizontal/vertikal adalah $(1,2)$ dan $(2,1)$:
  $$\alpha_5 : B_{1,1} \iff (P_{1,2} \lor P_{2,1})$$
* Di sel $(1,2)$, sel tetangga horizontal/vertikal adalah $(1,1)$, $(2,2)$, dan $(1,3)$:
  $$\alpha_6 : B_{1,2} \iff (P_{1,1} \lor P_{2,2} \lor P_{1,3})$$

##### Formulasi Tunggal Knowledge Base ($\text{KB}$):
$$\mathbf{\text{KB} = \neg P_{1,1} \land \neg B_{1,1} \land \neg P_{1,2} \land B_{1,2} \land [B_{1,1} \iff (P_{1,2} \lor P_{2,1})] \land [B_{1,2} \iff (P_{1,1} \lor P_{2,2} \lor P_{1,3})]}$$

---

### b. Pembuktian Keamanan Petak Menggunakan Model Checking & Entailment

Petak yang status keberadaan lubang jurangnya masih misterius (bertanda tanya **`?`**) adalah:
$$P_{2,1}, \quad P_{2,2}, \quad P_{1,3}$$

Karena terdapat 3 variabel proposisi biner, total ruang kemungkinan model dunia adalah:
$$2^3 = \mathbf{8 \text{ Model}}$$

#### Evaluasi Kesesuaian Model terhadap $\text{KB}$:
1. Dari $\alpha_5$ [$B_{1,1} \iff (P_{1,2} \lor P_{2,1})$] serta fakta $\neg B_{1,1}$ dan $\neg P_{1,2}$:
   $$\neg B_{1,1} \implies \neg (P_{1,2} \lor P_{2,1}) \implies (\neg P_{1,2} \land \neg P_{2,1})$$
   Maka model yang konsisten **WAJIB memenuhi $P_{2,1} = \text{False}$**.
2. Dari $\alpha_6$ [$B_{1,2} \iff (P_{1,1} \lor P_{2,2} \lor P_{1,3})$] serta fakta $B_{1,2}$ dan $\neg P_{1,1}$:
   $$B_{1,2} \implies (P_{1,1} \lor P_{2,2} \lor P_{1,3}) \implies (\text{False} \lor P_{2,2} \lor P_{1,3}) \implies (P_{2,2} \lor P_{1,3})$$
   Maka model yang konsisten **WAJIB memenuhi $(P_{2,2} \lor P_{1,3}) = \text{True}$** (minimal salah satu bernilai True).

#### Tabel Model Checking (8 Kemungkinan Dunia):

| Model ($m$) | $P_{2,1}$ | $P_{2,2}$ | $P_{1,3}$ | Evaluasi Nilai $\text{KB}$ | Status Dunia Model |
| :---: | :---: | :---: | :---: | :---: | :--- |
| $m_1$ | **False** | **False** | **False** | ❌ **False** | Gugur (melanggar adanya angin di $[1,2]$) |
| $m_2$ | **False** | **False** | **True** | ✅ **TRUE** | **Konsisten dengan KB** |
| $m_3$ | **False** | **True** | **False** | ✅ **TRUE** | **Konsisten dengan KB** |
| $m_4$ | **False** | **True** | **True** | ✅ **TRUE** | **Konsisten dengan KB** |
| $m_5$ | **True** | **False** | **False** | ❌ **False** | Gugur (melanggar ketiadaan angin di $[1,1]$) |
| $m_6$ | **True** | **False** | **True** | ❌ **False** | Gugur (melanggar ketiadaan angin di $[1,1]$) |
| $m_7$ | **True** | **True** | **False** | ❌ **False** | Gugur (melanggar ketiadaan angin di $[1,1]$) |
| $m_8$ | **True** | **True** | **True** | ❌ **False** | Gugur (melanggar ketiadaan angin di $[1,1]$) |

Himpunan model di mana $\text{KB}$ bernilai True adalah:
$$M(\text{KB}) = \{m_2, m_3, m_4\}$$

---

### Penarikan Kesimpulan Berdasarkan Teorema Entailment:

#### (i) Apakah grid $(2,2)$ aman?
* Petak $(2,2)$ dinyatakan aman jika secara logika berlaku entailment: $\text{KB} \vDash \neg P_{2,2}$.
* Evaluasi pada himpunan model konsisten $M(\text{KB})$:
  - Pada model $m_2$: $P_{2,2} = \text{False}$ (aman).
  - Pada model $m_3$: $P_{2,2} = \text{True}$ (terdapat jurang pit / mematikan!).
  - Pada model $m_4$: $P_{2,2} = \text{True}$ (terdapat jurang pit / mematikan!).
* Karena terdapat model ($m_3$ dan $m_4$) di mana $\text{KB}$ bernilai True namun $P_{2,2}$ bernilai True:
  $$M(\text{KB}) \not\subseteq M(\neg P_{2,2}) \implies \mathbf{\text{KB} \not\vDash \neg P_{2,2}}$$
* **Kesimpulan:** **Grid $(2,2)$ TIDAK BISA DIPASTIKAN AMAN** (tidak di-entail aman; memiliki risiko tinggi berisi lubang jurang). Agen **dilarang melangkah** ke sel $(2,2)$!

---

#### (ii) Apakah grid $(2,1)$ aman?
* Petak $(2,1)$ dinyatakan aman jika berlaku: $\text{KB} \vDash \neg P_{2,1}$.
* Evaluasi pada seluruh anggota $M(\text{KB})$:
  - Pada model $m_2$: $P_{2,1} = \text{False}$ (bebas jurang).
  - Pada model $m_3$: $P_{2,1} = \text{False}$ (bebas jurang).
  - Pada model $m_4$: $P_{2,1} = \text{False}$ (bebas jurang).
* Karena pada **SEMUA model** tempat $\text{KB}$ bernilai True, variabel $P_{2,1}$ selalu bernilai False:
  $$M(\text{KB}) \subseteq M(\neg P_{2,1}) \implies \mathbf{\text{KB} \vDash \neg P_{2,1}}$$
* **Kesimpulan:** **Grid $(2,1)$ TERBUKTI 100% AMAN!** Agen **sangat direkomendasikan** untuk mundur dan melangkah ke sel $(2,1)$ demi melanjutkan eksplorasi gua secara aman.

---

## 3. First Order Logic (FOL) — Translasi Sintaks

| Butir | Sintaks First-Order Logic (FOL) | Translasi Bahasa Indonesia Resmi | Analisis Semantik & Implikasi Kritis |
| :---: | :--- | :--- | :--- |
| **a.** | $\forall x (\text{Mahasiswa}(x) \implies \text{Pintar}(x))$ | **Semua mahasiswa pintar.** | Pola kanonikal kuantor universal ($\forall$) dengan implikasi ($\implies$). Tidak membuktikan keberadaan mahasiswa (*bernilai True secara vakum jika mahasiswa tidak ada*). |
| **b.** | $\exists x \, \text{Mahasiswa}(x)$ | **Ada setidaknya satu mahasiswa.** | Penegasan ontologis murni keberadaan objek. Menjamin bahwa himpunan mahasiswa di alam semesta tidak kosong ($\ge 1$). |
| **c.** | $\exists x (\text{Mahasiswa}(x) \land \text{Pintar}(x))$ | **Ada setidaknya satu mahasiswa yang pintar.** | Pola kanonikal kuantor eksistensial ($\exists$) dengan konjungsi ($\land$). Menegaskan secara serentak keberadaan mahasiswa dan kepintarannya. |
| **d.** | $\forall x (\text{Mahasiswa}(x) \implies \exists y (\text{Mahasiswa}(y) \land \neg(x=y) \land \text{Mencintai}(x,y)))$ | **Setiap mahasiswa mencintai setidaknya satu mahasiswa lain yang berbeda dari dirinya sendiri.** | Menggunakan konstrain identitas non-refleksif $\neg(x=y)$ agar mahasiswa tidak mencintai dirinya sendiri. Menuntut populasi minimal 2 mahasiswa. Relasi bersifat asimetris (*tidak menuntut cinta berbalas*). |

---

### Rangkuman Pedoman Ujian Logika & Pencarian:
1. **Pencarian Graf:** $A^*$ dan UCS menjamin optimalitas biaya lintasan, sedangkan Greedy Search hanya mengoptimalkan langkah jangka pendek berdasarkan heuristik lokal.
2. **CSP:** Forward Checking memotong rantai *backtracking* yang sia-sia dengan memvalidasi domain variabel masa depan secara dini.
3. **Model Checking Wumpus:** Suatu sel terbukti aman jika dan hanya jika ketiadaan jurang ($\neg P$) bernilai Benar di **seluruh baris model** yang meloloskan $\text{KB}$.
4. **Translasi FOL:** Jangan pernah memasangkan $\forall$ dengan $\land$ (karena menuntut seluruh isi alam semesta menjadi subjek), dan jangan pernah memasangkan $\exists$ dengan $\implies$ (karena memicu *Vacuous Truth*).
