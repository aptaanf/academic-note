
# 📝 BAB 8: Struktur Data Graph

## 🗺️ FASE 0 — PETA PRIORITAS MATERI
Bab ini secara keseluruhan membahas tentang bagaimana komputer meniru, menyimpan, dan menelusuri bentuk jaring-jaring atau peta dunia nyata (seperti navigasi rute atau jaringan sosial). Ini krusial karena struktur data linier (seperti Array/Stack) tidak mampu memodelkan relasi objek yang bercabang kompleks.

| Topik / Sub-Bab | Tingkat Kepentingan | Alasan Singkat |
| :--- | :---: | :--- |
| **Definisi & Terminologi** | 🟡 PENTING | Fondasi bahasa wajib (Vertex, Edge, Cycle) untuk memahami soal. |
| **Path Khusus (Euler/Hamilton)**| 🟡 PENTING | Sering muncul di ujian teori graf dan sering tertukar. |
| **Keterhubungan & Tree** | 🟡 PENTING | Syarat graf lengkap dan dasar dari Spanning Tree. |
| **Representasi Graph** | 🔴 WAJIB PAHAM | Inti komputasi: List vs Matrix (Trade-off memori dan kecepatan). |
| **Graph Traversal (DFS/BFS)** | 🔴 WAJIB PAHAM | Jantung dari materi: Algoritma pencarian dan deteksi pada graf. |

---

## 🏗️ FASE 1 — PENJELASAN MATERI DETAIL

### 📌 1. Pengenalan & Definisi Matematika — 🔴 WAJIB

> [!info] Latar Belakang
> Di dunia nyata, banyak relasi yang rumit, seperti jalan raya antar kota atau relasi pertemanan. Kita butuh cara memodelkan ini agar komputer bisa menghitungnya.

**Penjelasan Utama:**
Graph dinyatakan dengan rumus matematika baku: $G = (V, E)$
* **V (Vertex/Simpul):** Objek / Titik lokasi (Contoh: Kota A, Kota B).
* **E (Edge/Sisi):** Garis penghubung antar titik. Formatnya adalah pasangan vertex $(u, v)$.

**🌍 Contoh Nyata:**
Pada Google Maps, setiap persimpangan adalah Vertex, dan ruas jalan aspal yang menghubungkannya adalah Edge.

*🔗 KONEKSI: Untuk bisa menganalisis V dan E ini, kita butuh kosa kata standar (terminologi).*

---

### 📌 2. Terminologi Dasar & Keterhubungan — 🟡 PENTING

**Kamus Wajib Graf:**
* **Adjacent (Bertetangga):** Dua simpul yang dihubungkan langsung oleh satu edge.
* **Degree (Derajat):** Jumlah edge yang menempel pada sebuah vertex.
* **Path (Jalur):** Rute perjalanan (urutan simpul yang saling adjacent).
* **Simple Path:** Rute yang tidak memiliki simpul berulang.
* **Cycle (Siklus):** Simple path yang titik awal dan akhirnya SAMA (membentuk putaran).

> [!note] Bedah Rumus: Complete Graph
> Sebuah graf disebut Complete Graph jika setiap pasangan vertex saling adjacent (semua terhubung langsung ke semua).
> Rumus maksimal Edge untuk $v$ vertex (Undirected):
> $$e = \frac{v(v - 1)}{2}$$
> *Analogi Visual:* Bintang segi lima dengan semua garis diagonalnya ditarik, untuk 5 titik butuh tepat 10 garis.

---

### 📌 3. Path & Cycle Khusus: Eulerian vs Hamiltonian — 🟡 PENTING

Ini adalah dua konsep rute yang sering kali menjebak di ujian. Cara paling mudah menghafalnya adalah dengan mengingat "Fokus Utama" dari masing-masing rute.

#### A. Eulerian Path & Cycle (Fokus pada GARIS / EDGE)
* **Syarat Utama:** Harus melewati **SEMUA GARIS/EDGE tepat satu kali**. Boleh menginjak vertex yang sama lebih dari sekali.
* **Eulerian Path:** Rute melewati semua garis, tapi titik *start* dan *finish*-nya **berbeda**.
* **Eulerian Cycle:** Rute melewati semua garis, dan kembali ke titik asal (titik *start* = *finish*).
* **Analogi:** Permainan menggambar pola tanpa mengangkat pena dan tanpa menebalkan garis yang sudah digambar.

#### B. Hamiltonian Path & Cycle (Fokus pada TITIK / VERTEX)
* **Syarat Utama:** Harus mengunjungi **SEMUA TITIK/VERTEX tepat satu kali**. Boleh ada garis/edge yang tidak dilewati.
* **Hamiltonian Path:** Rute mengunjungi semua titik, tapi titik *start* dan *finish*-nya **berbeda**.
* **Hamiltonian Cycle:** Rute mengunjungi semua titik, dan kembali ke titik asal.
* **Analogi:** Kurir paket yang harus mendatangi setiap rumah (vertex) di sebuah perumahan tepat satu kali, tidak peduli apakah semua jalan aspal (edge) dilewati atau tidak.

*🔗 KONEKSI: Jika graf dengan siklus terbanyak adalah Complete Graph, maka graf tanpa siklus sama sekali disebut Tree.*

---

### 📌 4. Tree & Spanning Tree — 🟡 PENTING

* **Tree:** Graf yang terhubung (semua simpul bisa dicapai) TETAPI **tidak memiliki Cycle sama sekali**.
* **Spanning Tree:** Sebuah *sub-graph* (bagian dari graf asli) yang mencakup seluruh vertex, dan membuang beberapa edge sedemikian rupa sehingga berubah bentuk menjadi Tree (tidak ada siklus).

**🌍 Contoh Nyata:** Membangun rute kabel tiang listrik PLN ke setiap rumah di perumahan dengan kabel seminimal mungkin tanpa ada kabel yang berputar sia-sia (membentuk *loop*).

*🔗 KONEKSI: Setelah teorinya matang, bagaimana cara komputer menyimpan gambar titik dan garis ini di dalam RAM?*

---

### 📌 5. Representasi Graph di Memori — 🔴 WAJIB

> [!warning] Perhatian Ujian!
> Ini adalah bagian paling sering diuji terkait Kompleksitas Waktu & Ruang (*Time & Space Complexity*)!

![[Pasted image 20260618232047.png]]
**1. Edge List (Daftar Garis)**
* **Cara kerja:** Menyimpan daftar murni secara acak. (Contoh: `[A, B, 5]`, `[A, C, 7]`).
* **Space:** $O(|V| + |E|)$ (Sangat hemat).
* **Time:** $O(|E|)$ untuk mencari tetangga. (Sangat lambat karena harus mengecek satu per satu).

![[Pasted image 20260618232058.png]]
**2. Adjacency List (Daftar Tetangga) 🌟 (Terpopuler)**
* **Cara kerja:** Array of Linked List. Setiap vertex punya daftar khusus berisi tetangganya sendiri.
* **Space:** $O(|V| + |E|)$ (Hemat, cocok untuk graf sepi / *Sparse Graph*).
* **Time:** Cepat, hanya $O(\text{degree})$ untuk mencari tetangga.

![[Pasted image 20260618232112.png]]
**3. Adjacency Matrix (Matriks Tetangga)**
* **Cara kerja:** Matriks 2 Dimensi berukuran $V \times V$. Isi 1 jika terhubung, 0 jika buntu.
* **Space:** $O(V^2)$ (SANGAT BOROS, bahaya untuk graf besar, cocok untuk graf padat / *Dense Graph*).
* **Time:** $O(1)$ untuk mengecek koneksi 2 simpul (Instan/Paling cepat!).

*🔗 KONEKSI: Setelah peta graf tertanam di memori, kita butuh algoritma "kurir" untuk berkeliling (Traversal).*

---

### 📌 6. Graph Traversal: DFS & BFS — 🔴 WAJIB

> [!important] Aturan Emas Traversal
> Setiap kali menjelajah, vertex WAJIB ditandai (*Visited* = true/false). Jika tidak, komputer akan terjebak *infinite loop* pada graf bersiklus!

#### A. Depth-First Search (DFS) - Penjelajah Sumur
* **Sifat:** Ke dalam dulu, kalau mentok baru melebar (*go down before going across*).
* **Alat Bantu:** Stack (LIFO) atau Pemanggilan Rekursif.
* **Waktu Kompleksitas:** $O(V + E)$
* **Modifikasi DFS (Stopwatch & Warna):**
    * ⚪ **WHITE:** Belum dikunjungi sama sekali.
    * 🔘 **GRAY:** Sedang dikunjungi (masih di dalam Stack, belum mentok).
    * ⚫ **BLACK:** Selesai dieksplorasi secara total (semua cabangnya mentok).
* **Klasifikasi Edge (SANGAT PENTING untuk Graf Berarah):**
    1.  **Tree Edge:** Panah mengarah ke vertex **WHITE** (Membentuk jalur normal).
    2.  **Back Edge:** Panah menunjuk balik ke vertex **GRAY** (Leluhur). 👉 *Bukti mutlak adanya CYCLE!*
    3.  **Forward Edge:** Panah menunjuk ke vertex **BLACK** keturunan (Jalan pintas kakek ke cucu).
    4.  **Cross Edge:** Panah menunjuk ke vertex **BLACK** yang bukan keturunan/leluhur (Menyeberang ke cabang lain).

#### B. Breadth-First Search (BFS) - Riak Air Gelombang
* **Sifat:** Melebar dulu, baru mendalam. Mengecek per level/radius kedekatan.
* **Alat Bantu:** Queue (FIFO - Antrean).
* **Waktu Kompleksitas:** $O(V + E)$
* **Fungsi Utama:** Karena bergeraknya lapis demi lapis dengan adil, BFS adalah algoritma mutlak untuk mencari **Shortest Path (Jalur Terpendek)** pada graf tanpa bobot (*non-weighted graph*).

---

## 🎯 FASE 2 — PENUTUP BAB

### 🗺️ Benang Merah Materi
Masalah di dunia nyata direpresentasikan menjadi $G = (V,E)$ ➡️ Dimasukkan ke memori komputer menggunakan *Adjacency List / Matrix* ➡️ Dianalisis menggunakan Traversal ➡️ Gunakan **DFS (Stack)** untuk mendeteksi *Cycle* (lewat warna Gray / Back Edge), dan gunakan **BFS (Queue)** untuk mencari rute terpendek tak berbobot.

### 🧠 Konsep yang Wajib Diingat (UAS)
* Rumus Edge maksimum di Graf Complete: $$e = \frac{v(v-1)}{2}$$
* Adjacency Matrix memiliki kompleksitas memori $O(V^2)$ dan pencarian $O(1)$.
* DFS menggunakan Stack, mendeteksi siklus jika menabrak warna GRAY (Back Edge).
* BFS menggunakan Queue, pasti menghasilkan Shortest Path (non-weighted).
* **Eulerian = Lewati semua garis. Hamiltonian = Kunjungi semua titik.**

> [!tip] Insight Mendalam
> Memilih antara *Adjacency List* dan *Adjacency Matrix* adalah tentang *Trade-off* (kompromi). Dalam ujian *coding* atau dunia nyata, jika petamu adalah peta Indonesia (ribuan pulau tapi jalan tolnya jarang), pakailah List. Jika pakai Matrix, kamu membuang RAM miliaran byte hanya untuk menyimpan angka 0 (jalan buntu).

### ⚠️ Kesalahan Umum Mahasiswa
1.  **Menganggap Path sederhana (Simple Path) sama dengan Path biasa.** Ingat, Simple artinya tidak boleh ada satu pun kota yang diinjak dua kali.
2.  **Mencari rute tercepat di Google Maps (berbobot/macet) menggunakan BFS murni.** BFS hanya bekerja jika jarak semua edge dianggap 1! Jika berbobot, butuh algoritma Dijkstra (materi selanjutnya).
3.  **Tertukar antara Eulerian dan Hamiltonian.** Sering kali mahasiswa terkecoh di soal cerita. Selalu cari kata kunci: apakah yang harus dilewati semua itu "jalan/sisi" (Euler), atau "kota/simpul" (Hamilton).
4.  **Lupa alat bantu traversal.** Ingat jembatan keledai ini: **DFS = D for Deep (Stack tumpukan ke bawah). BFS = B for Barisan (Queue antrean menyamping).**

# 📝 BAB 9: Struktur Data Graph – Lanjutan

> [!abstract] FASE 0 — PETA PRIORITAS MATERI
> Bab ini mengubah graf dari sekadar "gambar titik dan garis" menjadi mesin pengambil keputusan untuk memecahkan masalah dunia nyata (penjadwalan, rute tercepat, dan efisiensi biaya).
> 
> | Topik / Sub-Bab | Tingkat Kepentingan | Alasan Singkat |
> |---|---|---|
> | **Pencarian Rute Tanpa Bobot & Deteksi Siklus** | 🟡 PENTING | Dasar aplikasi BFS & DFS untuk mencari jarak langkah dan mencegah *infinite loop*. |
> | **Topological Sort** | 🟡 PENTING | Ilmu penjadwalan. Menentukan urutan kerja berdasarkan prasyarat (Dependensi). |
> | **Minimum Spanning Tree (MST)** | 🔴 WAJIB PAHAM | Inti optimasi jaringan. Kruskal vs Prim. |
> | **Algoritme Dijkstra** | 🔴 WAJIB PAHAM | Otak aplikasi navigasi (Google Maps) untuk mencari rute berbobot tercepat. |

---

## FASE 1 — PENJELASAN MATERI DETAIL

### 📌 1. Non-weighted Shortest Path (Rute Tanpa Bobot) 
> [!info] KONSEP DASAR
> Mencari jalur terpendek dalam graf yang semua *edge*-nya dianggap memiliki jarak/biaya yang **sama**. Jarak murni dihitung dari "berapa kali melompat" antar simpul.

- **Algoritme Mutlak:** **BFS (Breadth-First Search)**
- **Cara Kerja:** BFS mengecek simpul lapis demi lapis (Ring 1, lalu Ring 2, dst). 
- **Rumus Update Jarak:** `v.d = u.d + 1` (Jarak tetangga = jarak titik asal ditambah 1 langkah).
- **Fakta Penting:** Setelah diinisialisasi, jarak suatu simpul hanya akan di-update maksimal **sekali** oleh BFS, dan titik yang pertama kali disentuh pasti merupakan rute terpendeknya.

---

### 📌 2. Cycle Detection (Deteksi Siklus)
> [!warning] BAHAYA SIKLUS
> Siklus adalah jalur yang kembali ke titik asal. Jika tidak dideteksi, program bisa berputar tanpa henti.

- **Syarat Terdeteksi:** Jika saat menelusuri simpul $v$, kita menemukan tetangga $w$ yang warnanya **BUKAN WHITE** (artinya sudah pernah dikunjungi/berwarna GRAY atau BLACK dalam konteks tertentu), maka siklus terdeteksi!
- **Sifat:** Bisa diterapkan pada *Directed Graph* (Graf Berarah) maupun *Undirected Graph* (Graf Tak Berarah).

---

### 📌 3. Topological Sort (Pengurutan Topologi)
> [!example] ILMU PENJADWALAN
> Mengurutkan pekerjaan di mana pekerjaan A harus selesai sebelum pekerjaan B (contoh: Prasyarat mata kuliah, atau urutan memakai baju).

- **Syarat Mutlak:** Hanya bisa dilakukan pada **DAG (Directed Acyclic Graph)** — Graf berarah yang **TIDAK** memiliki siklus.
- **Bukan Siapa Duluan:** Topological sort tidak mencari siapa yang mulai duluan, tapi **siapa yang HARUS muncul dulu berdasarkan dependensi**.
- **Cara Kerja (Menggunakan DFS):**
  1. Lakukan DFS ke seluruh graf.
  2. Catat *Discovery Time* (mulai) dan **Finish Time** (selesai mentok).
  3. **Kunci:** Urutkan simpul dari yang memiliki **Finish Time PALING BESAR ke yang paling kecil**.

---

### 📌 4. Minimum Spanning Tree (MST) — 🔴 WAJIB
> [!info] KONSEP DASAR
> Mencari *spanning tree* (jaringan yang menghubungkan SEMUA simpul tanpa putaran/siklus) yang memiliki **Total Bobot/Biaya Paling Minimum**. 
> *Kasus Dunia Nyata:* Memasang kabel telepon antar rumah dengan biaya kabel termurah.

Keduanya adalah algoritme **Greedy** (Serakah/Rakus) dan menghasilkan total biaya yang sama:

#### A. Algoritma Kruskal (Fokus pada Jalan/Edge)
1. **Urutkan** semua jalan (*edge*) dari bobot terkecil ke terbesar.
2. Ambil jalan termurah satu per satu.
3. **Syarat:** Pastikan jalan yang diambil **TIDAK MEMBENTUK SIKLUS**. Jika membentuk siklus, tolak jalan tersebut dan lanjut ke yang termurah berikutnya.
4. Berhenti saat semua vertex terhubung (jumlah edge yang diambil = $|V| - 1$).

#### B. Algoritma Prim (Fokus pada Kota/Vertex)
1. Mulai dari **satu vertex sembarang** sebagai benih (pusat).
2. Lihat semua jalan dari benih tersebut, pilih jalan ke tetangga yang **paling murah**.
3. Gabungkan tetangga tersebut ke dalam pohon.
4. Dari "pohon" yang membesar itu, cari lagi tetangga terluar yang paling murah. Ulangi sampai semua vertex tergabung.

---

### 📌 5. Algoritme Dijkstra — 🔴 WAJIB
> [!important] DEWA RUTE TERCEPAT
> Menyelesaikan masalah *shortest path* untuk graf yang **semua bobotnya NON-NEGATIF** (tidak ada jarak minus). Ini adalah algoritme di balik Google Maps.

- **Prinsip Optimalitas Bellman:** Jika $R$ ada di tengah-tengah jalur terpendek antara $P$ dan $Q$, maka jalur dari $P$ ke $R$ itu sendiri juga pasti merupakan jalur terpendek.
- **Prosedur Utama (RELAX / Relaksasi):**
  Jika rute baru via titik transit lebih murah daripada rute lama, maka *update* jaraknya!
  text
  if v.d > u.d + w(u, v):
      v.d = u.d + w(u, v)    // Update jarak jadi lebih singkat
      v.π = u                // Catat predecessor (rute transitnya)


- **Cara Kerja:** Menggunakan _Priority Queue_, selalu memproses simpul dengan estimasi jarak terpendek lebih dulu, lalu melakukan `RELAX` pada semua tetangganya.

---

## FASE 2 — PENUTUP & CHEAT SHEET UAS

> [!quote] 🗺️ BENANG MERAH MATERI
> **[BFS ➡️ Rute Tanpa Bobot]** ➡️ **[DFS Finish Time ➡️ Penjadwalan/Topologi]** ➡️ **[Kruskal/Prim ➡️ Optimasi Kabel Jaringan (MST)]** ➡️ **[Dijkstra ➡️ Rute Terpendek Berbobot]**. 
> Semakin ke belakang, masalahnya semakin meniru kompleksitas dunia nyata.

### 🧠 KONSEP YANG WAJIB DIINGAT (UAS)

1. **Topological Sort:** Ingat, diurutkan dari **Finish Time Terbesar**, bukan dari Discovery Time!
2. **Kruskal vs Prim:** Kruskal menyeleksi urutan *edge* (jalan) dan sangat anti-siklus. Prim menumbuhkan *vertex* dari satu pusat. Hasil akhir total bobot MST keduanya **PASTI SAMA**.
3. **Dijkstra Syarat Mutlak:** Hanya berlaku jika **tidak ada bobot negatif**!

> [!warning] ⚠️ KESALAHAN UMUM & JEBAKAN KUIS
> * **Jebakan BFS (Kuis 4):** BFS *dapat* diterapkan pada *undirected graph* untuk menghitung jarak. Dan ingat, setelah diinisialisasi, jarak sebuah simpul hanya akan di-update **MAKSIMAL SEKALI** (berbeda dengan Dijkstra yang bisa berkali-kali di-update lewat Relaksasi).
> * **Jebakan Cycle (Kuis 5):** Ingat bahwa Cycle dapat dideteksi dari titik mana pun, dan satu simpul bisa tergabung dalam banyak cycle yang berbeda.
> * **Jebakan Topological Sort:** Syarat wajibnya graf harus **DAG (Directed Acyclic Graph)**. Kalau graf punya siklus (A mensyaratkan B, B mensyaratkan A), maka Topological Sort **mustahil** dilakukan.
---



# 📝 BAB 10: Struktur Data Berhirarki (Tree)

> [!abstract] FASE 0 — PETA PRIORITAS MATERI
> Bab ini membahas cara mengorganisasikan data secara bertingkat (hierarki). Struktur ini menyelesaikan masalah pencarian data yang sangat lambat pada struktur linier (seperti Array/Linked List).
> 
> | Topik / Sub-Bab | Tingkat Kepentingan | Alasan Singkat |
> |---|---|---|
> | **Terminologi Dasar** | 🟡 PENTING | Kamus bahasa wajib (Root, Leaf, Parent, dll) untuk memahami silsilah pohon. |
> | **Representasi (Array vs Pointer)** | 🔴 WAJIB PAHAM | Cara komputer menyimpan pohon ke dalam memori. Ingat rumus indeks $2i+1$! |
> | **Tree Traversal** | 🔴 WAJIB PAHAM | Tiga cara komputer membaca isi pohon (Preorder, Inorder, Postorder). |
> | **Heap Tree & BST** | 🔴 WAJIB PAHAM | Implementasi utama tree untuk *Priority Queue* (Heap) dan pencarian kilat (BST). |

---

## FASE 1 — PENJELASAN MATERI DETAIL

### 📌 1. Pendahuluan & Terminologi Dasar 
> [!info] MENGAPA TREE?
> Ada problem yang secara alamiah berhierarki (silsilah keluarga, struktur organisasi). Pengorganisasian data secara hierarki sangat memudahkan proses pencarian dan pengambilan informasi (*retrieve data*).

**Kamus Istilah Pohon (Tree):**
- **Root (Akar):** Node dengan hierarki paling tinggi (puncak).
- **Leaf (Daun):** Node yang *tidak* memiliki cabang/anak.
- **Inner Node:** Node yang berada di tengah (bukan leaf).
- **Edge:** Garis penghubung antar dua node.
- **Parent / Child:** Induk (satu level di atas) dan Anak (satu level di bawah).
- **Sibling:** Node-node yang memiliki *Parent* yang sama.
- **Ancestor / Descendant:** Leluhur (semua node di atasnya) / Keturunan (semua node di bawahnya).
- **Level & Height:** Tingkatan node (Root = Level 0). *Height* (Tinggi) dihitung dari langkah maksimal ke bawah.

---

### 📌 2. Binary Tree & 4 Jenisnya
> [!note] DEFINISI
> **Binary Tree** adalah pohon di mana setiap node **paling banyak memiliki 2 child** (cabang Kiri dan Kanan).

**Empat Variasi Wujud Pohon Biner:**
1. **Full Binary Tree:** Setiap node memiliki **tepat 0 atau 2 child**.
2. **Complete Binary Tree:** Daun di level paling bawah merapat berurutan dari **KIRI ke KANAN** (tidak ada penomoran yang melompat/bolong).
3. **Perfect Binary Tree:** Bentuk segitiga sempurna. Semua inner node punya 2 anak, semua leaf ada di kedalaman yang sama.
4. **Skewed Binary Tree:** Semua node cuma punya 1 anak (tumbuh menjadi garis lurus miring).

---

### 📌 3. Representasi Tree di Memori — 🔴 WAJIB
> [!example] ARRAY vs POINTER
> Tree bisa disimpan menggunakan **Pointer (Linked List)** 2-way yang sangat fleksibel, ATAU menggunakan **Array** lurus yang super hemat memori (tapi hanya efektif untuk *Complete Binary Tree*).

**Rumus Ajaib Array Heaptree/Complete Tree:**
Jika kamu berada di loker / indeks ke-$i$:
- 👈 **Anak Kiri:** $$2i + 1$$
- 👉 **Anak Kanan:** $$2i + 2$$
- 👑 **Ayah (Parent):** $$\lfloor \frac{i - 1}{2} \rfloor$$ *(Dibulatkan ke bawah)*
- 👫 **Sibling (Saudara):** Jika $i$ genap $\rightarrow i-1$. Jika $i$ ganjil $\rightarrow i+1$.

---

### 📌 4. Traversal (Kunjungan) — 🔴 WAJIB
> [!important] GAYA KUNJUNGAN TREE
> Urutan ini ditentukan berdasarkan **KAPAN kita mencetak Parent/Induknya**.

1. **Preorder:** `Parent ➔ Kiri ➔ Kanan`
2. **Inorder:** `Kiri ➔ Parent ➔ Kanan` *(Tips: Pada BST, Inorder pasti menghasilkan angka terurut dari kecil ke besar!)*
3. **Postorder:** `Kiri ➔ Kanan ➔ Parent`

---

### 📌 5. HEAPTREE (Priority Queue) — 🔴 WAJIB
> [!warning] SYARAT MUTLAK HEAPTREE
> 1. **Binary:** Maksimal 2 anak.
> 2. **Complete:** Merapat ke kiri tanpa bolong (cocok untuk Array).
> 3. **Heap-ordered:** Nilai *Parent* harus $\ge$ atau $\le$ dibandingkan nilai anak-anaknya.

**Operasi pada Heaptree:**
- **Penambahan (Insertion):** Masukkan data di indeks paling akhir, lalu lakukan **Reheapify dari Bawah** (gelembung naik bertukar dengan ayahnya jika lebih prioritas).
- **Penghapusan (Deletion):** 
  1. Hapus sang Root (karena dia yang paling prioritas).
  2. Pindahkan daun indeks terakhir untuk menduduki posisi Root.
  3. Lakukan **Reheapify dari Atas** (bertarung dengan anaknya, lalu turun melorot mencari posisi yang tepat).

---

### 📌 6. Binary Search Tree (BST) — 🔴 WAJIB
> [!info] ATURAN EMAS BST
> `Subtree KIRI < ROOT < Subtree KANAN`

**Penghapusan Node di BST (3 Kasus):**
1. **Child = 0 (Leaf):** Langsung hapus (Aman).
2. **Child = 1:** Hapus node-nya, lalu tarik anak satu-satunya naik ke posisi ayahnya.
3. **Child = 2 (PALING RUMIT):** Gantikan posisinya dengan salah satu dari:
   - **Predecessor Inorder:** Nilai terbesar di cabang kiri.
   - **Successor Inorder:** Nilai terkecil di cabang kanan.

**⚠️ Kelemahan Fatal BST:**
Jika kita memasukkan data yang sudah berurutan (misal: 10, 15, 17, 25), pohon akan tumbuh miring menjadi **Skewed Binary Tree**. Waktu pencariannya akan melambat drastis mendekati pencarian linier. Bentuk ideal tree adalah minimal *Complete Binary Tree*.

---

## FASE 2 — PENUTUP & CHEAT SHEET UAS

> [!quote] 🗺️ BENANG MERAH MATERI
> [Struktur Linier Lambat] ➡️ Dibuat **[Tree]** berhirarki ➡️ Dibatasi cabangnya jadi **[Binary Tree]** ➡️ Diterjemahkan ke mesin pakai **[Array $2i+1$ / Pointer]** ➡️ Disusuri dengan **[Traversal In/Pre/Post]** ➡️ Diubah jadi sistem VIP pakai **[Heaptree]**, atau sistem cari cepat pakai **[Binary Search Tree]**.

### 🧠 KONSEP YANG WAJIB DIINGAT (UAS)
1. **Rumus Indeks:** $2i+1$ untuk anak kiri, $2i+2$ untuk anak kanan. Jangan sampai lupa!
2. **Aturan Heaptree:** Harus *Complete Binary Tree* dan mematuhi *Heap-Order* (atasan selalu menang dari bawahan).
3. **Delete 2 Anak di BST:** Ingat, penggantinya WAJIB diambil dari *Predecessor* atau *Successor*. Tidak boleh asal angka!

### ⚠️ KESALAHAN UMUM & JEBAKAN KUIS
- **Jebakan Arah Reheapify:** Lupa kalau Insert itu *Reheapify Bawah ke Atas*, dan Delete itu *Reheapify Atas ke Bawah*.
- **Tertukar Aturan BST dan Heaptree:** Di BST, angka terbesar ada di sisi paling Kanan. Di Heaptree (Max-Heap), angka terbesar PASTI ada di Root (pucuk). Aturan mereka sangat berbeda.
- **Asumsi Root Array:** Jangan pernah menghitung indeks array Heaptree mulai dari 1. Loker *Array* dalam rumus ini wajib dimulai dari indeks **0**.

---


# 📝 BAB 11: Struktur Data Berhirarki Bagian II (BST & AVL Tree)

> [!abstract] FASE 0 — PETA PRIORITAS MATERI
> Bab ini berfokus pada dua hal utama: bagaimana menghapus data dari *Binary Search Tree* (BST) dengan aman, dan bagaimana menjaga agar pohon tidak tumbuh miring (Skewed) menggunakan algoritma otomatis bernama **AVL Tree**.
> 
> | Topik / Sub-Bab | Tingkat Kepentingan | Alasan Singkat |
> |---|---|---|
> | **Penghapusan (Delete) BST** | 🔴 WAJIB PAHAM | Operasi kritis yang melibatkan Predecessor/Successor. |
> | **Kelemahan & Implementasi BST** | 🟡 PENTING | Alasan mengapa kita memakai pointer dan mengapa pohon miring itu lambat. |
> | **Konsep AVL Tree & Balance Factor** | 🔴 WAJIB PAHAM | Detektor keseimbangan mutlak untuk mencegah kelambatan. |
> | **Rotasi AVL (LL, RR, LR, RL)** | 🔴 WAJIB PAHAM | Jurus wajib yang selalu keluar di soal ujian tracing! |

---

## FASE 1 — PENJELASAN MATERI DETAIL

### 📌 1. Penghapusan (Delete) pada BST — 🔴 WAJIB
> [!info] ATURAN EMAS
> Apapun operasinya, sifat mutlak BST (Kiri < Akar < Kanan) **HARUS** tetap terjaga. 

Terdapat 3 kasus saat menghapus node pada BST:
1. **Kasus 0 Anak (Leaf):** Langsung dihapus saja.
2. **Kasus 1 Anak:** Node dihapus, anak satu-satunya langsung ditarik naik sebagai pengganti.
3. **Kasus 2 Anak (Paling Kritis!):** Node yang dihapus harus digantikan oleh salah satu dari dua kandidat ini:
   - **Predecessor Inorder:** Node yang dikunjungi *tepat sebelum* node tersebut dalam penelusuran inorder (Nilai **TERBESAR** di cabang kiri).
   - **Successor Inorder:** Node yang dikunjungi *tepat setelah* node tersebut (Nilai **TERKECIL** di cabang kanan).

---

### 📌 2. Kompleksitas & Implementasi BST
> [!warning] PENYAKIT POHON MIRING
> Bentuk pohon sangat memengaruhi kecepatan komputasi.
> - **Tree Paling Seimbang (Ideal):** Ketinggian = $\log_2 n$. Kompleksitas = **$O(\log n)$**. Sangat cepat!
> - **Tree Sangat Miring (Skewed):** Ketinggian = $n$. Kompleksitas = **$O(n)$**. Sangat lambat (setara array biasa).

**Implementasi C++:**
Karena bentuk BST dinamis dan tidak selalu *Complete Binary Tree* (CBT), ia **tidak cocok** direpresentasikan menggunakan *Array*. Solusinya adalah menggunakan **Node dengan Pointer** (memiliki pointer `left`, `right`, dan menyimpan `data`).

---

### 📌 3. AVL-Tree & Balance Factor — 🔴 WAJIB
> [!example] SOLUSI ANTI-MIRING
> **AVL (Adelson-Velskii-Landis) Tree** adalah BST yang dilengkapi properti keseimbangan mutlak agar pencarian selalu berkecepatan **$O(\log n)$**.

**Aturan Keseimbangan (Balance Factor):**
- **Rumus:** `Balance Factor = Tinggi Subpohon Kiri - Tinggi Subpohon Kanan`
- **Syarat Sah:** Untuk setiap node, nilai *Balance Factor* HANYA BOLEH berada di angka **-1, 0, atau +1**.
- Jika nilainya +2 atau -2, pohon berada dalam kondisi Kritis/Imbalance dan **wajib dirotasi**.

---

### 📌 4. Rotasi AVL Tree (4 Kasus Utama) — 🔴 WAJIB
Saat terjadi ketidakseimbangan (alarm berbunyi), komputer akan melakukan putaran sendi (Rotasi) sesuai 4 pola jalur (*path*) masalahnya:

1. **Kasus LL (Left-Left):** Miring lurus ke Kiri.
   - *Solusi:* **Single Right Rotation** (Putar pivot ke Kanan).
2. **Kasus RR (Right-Right):** Miring lurus ke Kanan.
   - *Solusi:* **Single Left Rotation** (Putar pivot ke Kiri).
3. **Kasus LR (Left-Right) - Zig-Zag!** Belok Kiri, lalu Kanan.
   - *Solusi:* **Double Rotation**. Putar Kiri dulu anak kirinya (agar lurus jadi LL), baru Putar Kanan pivot induknya.
4. **Kasus RL (Right-Left) - Zig-Zag!** Belok Kanan, lalu Kiri.
   - *Solusi:* **Double Rotation**. Putar Kanan dulu anak kanannya (agar lurus jadi RR), baru Putar Kiri pivot induknya.

---

### 📌 5. Delete & Update pada AVL Tree
- **Penghapusan (Delete):**
  Lakukan delete ala BST biasa (cari Predecessor/Successor), TETAPI setelah dihapus, kamu **wajib** menelusuri mundur ke atas (*ancestor*) untuk mengecek ulang *Balance Factor*. Jika tidak seimbang, lakukan rotasi! *(Catatan: Jika ada dilema antara kasus LL atau LR saat delete, utamakan kasus 1/LL karena lebih sederhana).*
- **Operasi Update:**
  **TIDAK BOLEH** langsung mengganti angka (menimpa) di node-nya! Lakukan secara terurut:
  1. **Hapus** node X.
  2. **Insert-kan** node Y.

---

## FASE 2 — PENUTUP & CHEAT SHEET UAS

> [!quote] 🗺️ BENANG MERAH MATERI
> [Masalah: Delete BST itu rawan] ➡️ [Masalah: Input BST sembarangan bikin pohon miring lambat] ➡️ [Solusi: AVL Tree] ➡️ [Mekanisme: Balance Factor & Rotasi 4 Gaya] ➡️ [Kesimpulan: Setiap Insert/Delete di AVL wajib diakhiri pengecekan keseimbangan].

### 🧠 KONSEP YANG WAJIB DIINGAT (UAS)
1. **Pilih Predecessor (Terbesar di Kiri) atau Successor (Terkecil di Kanan)** jika menghapus node beranak dua.
2. **Rumus Balance Factor:** KIRI kurangi KANAN. Toleransi hanya -1, 0, 1.
3. **Double Rotation (LR & RL):** Ingat aturan mutlaknya: Luruskan dulu sikunya (putar anaknya ke arah berlawanan), baru putar induk puncaknya. Jangan memutar induk saat pohon masih zig-zag!
4. **Update = Delete + Insert.**

### ⚠️ KESALAHAN UMUM & JEBAKAN KUIS
- **Lupa Update Nilai Saat Delete:** Di AVL Tree, banyak mahasiswa memecat node, menaikkan Predecessor, tapi lupa mengecek apakah dahan tempat Predecessor itu berasal kini menjadi "kurang berat". Ini sering memicu rotasi berantai sampai ke atas.
- **Asumsi Predecessor selalu anak langsung:** Predecessor belum tentu anak kiri persis. Ia adalah daun yang *paling mentok ke kanan* di dalam wilayah cabang sebelah kiri.
- **Menghitung Jumlah Node alih-alih Tinggi:** *Balance Factor* itu menghitung "Panjang Tali/Ketinggian" (Height), BUKAN menghitung jumlah anggota node di kiri dan kanan!

---

# 📝 BAB 12: Struktur Data Berhirarki III (B-Tree & R-Tree)

> [!abstract] FASE 0 — PETA PRIORITAS MATERI
> Bab ini membahas evolusi struktur pohon untuk menangani **Big Data** yang tidak muat di RAM dan harus disimpan di Hard Disk.
> 
> | Topik / Sub-Bab | Tingkat Kepentingan | Alasan Singkat |
> |---|---|---|
> | **Kelemahan AVL Tree & Disk Access** | 🟡 PENTING | Alasan utama mengapa kita butuh B-Tree (Masalah akses memori). |
> | **2,3 Tree (Insert & Delete)** | 🔴 WAJIB PAHAM | Konsep dasar sebelum masuk ke B-Tree. Aturan "Split" dan "Merge" bermula dari sini. |
> | **Terminologi B-Tree (Ordo $m$)** | 🔴 WAJIB PAHAM | Hafalan wajib mutlak! Rumus batas maksimal dan minimal isi node. |
> | **Operasi B-Tree (Insert & Delete)** | 🔴 WAJIB PAHAM | Latihan *tracing* ujian. Kapan sebuah node meledak dan angka median naik ke atas. |
> | **R-Tree & MBB** | 🟡 PENTING | Modifikasi B-Tree untuk menyimpan data koordinat peta/spasial (Google Maps). |

---

## FASE 1 — PENJELASAN MATERI DETAIL

### 📌 1. Mengapa Butuh B-Tree? (Kelemahan AVL Tree)
> [!info] LATAR BELAKANG
> Jika kita punya 20 juta data dan disimpan pakai **AVL Tree**, tinggi pohonnya akan mencapai $\approx \log_2(20.000.000) \approx 24$ level. Artinya komputer harus mengetuk pintu *Hard Disk* sebanyak 24 kali.
> - Akses Hard Disk (mekanik berputar 3600 rpm) itu **SANGAT LAMBAT** ($\approx 1,67$ ms per putaran). 
> - Total 24 level $\approx 0,2$ detik $\rightarrow$ Di waktu yang sama, CPU sebenarnya bisa mengeksekusi ratusan ribu instruksi! 

**Solusi:** Buat pohon yang pendek tapi SANGAT LEBAR ke samping (Satu node/ruangan menampung banyak data sekaligus).

---

### 📌 2. Dasar Logika: 2,3 Tree
Pohon di mana satu node bisa menampung 1 atau 2 data.
- **Degree 2 (1 Key):** Seperti BST biasa ($A < Root < C$).
- **Degree 3 (2 Key):** Node punya 3 anak.
  - Subtree Kiri $<$ Key 1
  - **Subtree Tengah** berada di antara Key 1 dan Key 2
  - Subtree Kanan $>$ Key 2

**Aturan Operasi 2,3 Tree:**
- **Insert:** Jika node kepenuhan (ada 3 key), node **Pecah (Split)**. Angka **Median (Tengah)** ditarik naik menjadi *Parent*, dua sisanya membelah diri di bawah.
- **Delete:** Jika daun menjadi kosong (*Underflow*):
  1. *Pinjam (Redistribusi)* dari saudara terdekat via Parent.
  2. *Gabung (Merge)* dengan saudara dan Parent jika saudaranya sama-sama miskin.

---

### 📌 3. B-Tree & Terminologi Ordo ($m$) — 🔴 WAJIB HAFAL!
> [!example] TERMINOLOGI B-TREE ORDO $m$
> B-Tree adalah generalisasi 2,3 Tree berkapasitas raksasa dengan ordo $m$. Seluruh Daun (Leaf) **MUTLAK harus berada pada level/lantai yang sama!**

Untuk B-Tree dengan Ordo **$m$** (Contoh: $m = 4$):
- **Batas Cabang / Pointer:**
  - Maksimal Cabang = $m$ (Contoh: 4).
  - Minimal Cabang (kecuali root) = $\lceil m/2 \rceil$ (Contoh: $\lceil 4/2 \rceil = 2$).
- **Batas Kunci / Key (Isi Data):**
  - Ingat: *Key selalu (Cabang - 1)*.
  - Maksimal Key = $m - 1$ (Contoh: 3).
  - Minimal Key = $\lceil m/2 \rceil - 1$ (Contoh: $2 - 1 = 1$).
- **Istilah:** 
  - *Tree Kurus:* Cabang mendekati batas minimum.
  - *Tree Gemuk:* Cabang mendekati batas maksimum.

---

### 📌 4. Proses Insert & Delete pada B-Tree
> [!warning] ALGORITMA KESEIMBANGAN B-TREE
> Keseimbangan dijaga secara otomatis tanpa perlu *Rotasi* gaya AVL.

**A. Insertion (Menambah Data):**
1. Selalu masukkan di level *Leaf* (Daun).
2. Jika key $\ge m$ (Kepenuhan), lakukan **SPLIT**.
3. **Pilih MEDIAN (Nilai Tengah)** untuk didorong naik (disisipkan ke *Parent*).
4. Jika *Parent* kepenuhan juga, proses Split merambat terus ke atas sampai Root.

**B. Deletion (Menghapus Data):**
1. Jika yang dihapus bukan *Leaf*, gantikan posisinya dengan *Predecessor* atau *Successor* dari daun di bawahnya.
2. Jika *Leaf* jadi kekurangan key (kurang dari $\lceil m/2 \rceil - 1$), maka:
   - **Redistribusi:** Pinjam dari Sibling yang kaya (key $> \lceil m/2 \rceil - 1$).
   - **Merge:** Jika Sibling juga pas-pasan, gabungkan keduanya dan tarik satu key dari *Parent* untuk turun.

---

### 📌 5. R-Tree (Rectangle Tree) untuk Data Spasial
> [!note] B-TREE UNTUK PETA (GOOGLE MAPS)
> B-Tree dirancang untuk angka/huruf terurut (1 Dimensi). Untuk data letak geografis/koordinat peta (2 atau 3 Dimensi), kita menggunakan **R-Tree**.

- **Konsep Utama:** R-Tree menggunakan **Minimum Bounding Box (MBB)**.
- **MBB:** Sebuah kotak persegi panjang 4 sisi paling kecil yang mampu menutupi/membungkus sebuah grup objek/nilai (misal: rumah, sekolah, jalan).
- **Cara Kerja (Searching):** Saat mencari lokasi, komputer membuang kotak yang jauh dan hanya mengecek node/kotak yang saling beririsan (*intersect*) dengan kotak lokasi pencarian kita. Sangat menghemat waktu!

---

## FASE 2 — PENUTUP & CHEAT SHEET UAS

> [!quote] 🗺️ BENANG MERAH MATERI
> [Masalah AVL lambat di Disk] ➡️ [Solusi: 2,3 Tree yang melebar] ➡️ [Diperbesar untuk industri menjadi: B-Tree dengan Ordo $m$] ➡️ [Dimodifikasi untuk koordinat GPS/Peta menjadi: R-Tree dengan MBB].

### 🧠 KONSEP YANG WAJIB DIINGAT (UAS)
1. **Semua Leaf di B-Tree PASTI selevel/selantai.** Ini ciri khas mutlaknya agar akses pembacaan *Hard Disk* tetap stabil!
2. **Median Naik!** Saat node *split*, jangan asal memecah. Angka yang posisinya persis di tengah (setelah diurutkan) wajib naik menjadi *Parent*.
3. **Rumus Ordo $m$:** Sering keluar di soal hitungan! Minimal pointer adalah $\lceil m/2 \rceil$ (dibagi 2, lalu dibulatkan ke ATAS). Minimal key adalah angka tersebut dikurangi 1.
4. **R-Tree = Spasial/MBB.** Kalau ada soal bertanya *"Struktur data apa yang cocok untuk aplikasi pemetaan digital/SIG?"* Jawabannya pasti R-Tree.

### ⚠️ KESALAHAN UMUM & JEBAKAN UJIAN
- **Keliru Jumlah Key dan Pointer:** Jangan terbalik! Pointer/Cabang selalu lebih banyak +1 daripada Key (Data). Jika kotaknya berisi 3 angka, berarti ia punya 4 lubang panah percabangan ke bawah.
- **Menghapus Root B-Tree:** Jika Root meminjamkan data satu-satunya ke bawah saat proses *Merge*, Root tersebut akan hilang dan pohon menyusut (tingginya berkurang 1 level dari atas). Ini adalah satu-satunya cara tinggi B-Tree berkurang!

---
