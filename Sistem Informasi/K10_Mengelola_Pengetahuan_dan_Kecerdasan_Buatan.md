---
title: "Managing Knowledge and Artificial Intelligence"
course: "Sistem Informasi"
meeting: "K10"
tags:
  - course/sistem-informasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-10
---

# K10: Managing Knowledge and Artificial Intelligence (Mengelola Pengetahuan & Kecerdasan Buatan)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K9_E_Commerce_Pasar_Digital_dan_Barang_Digital|K9: E-Commerce, Pasar Digital, & Barang Digital]] | **Index Matkul:** [[K1-K7|K1-K7: Sistem Informasi]] | **Selanjutnya:** [[K11_Peningkatan_Pengambilan_Keputusan|K11: Peningkatan Pengambilan Keputusan]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-10 membahas bagaimana organisasi modern mengelola aset pengetahuan melalui **Sistem Manajemen Pengetahuan (*Knowledge Management Systems* / KMS)** dan **Teknik Cerdas berbasis Kecerdasan Buatan (*Artificial Intelligence* / AI)**. Pembahasan mencakup peran ekonomi informasi, perbedaan *tacit* vs *explicit knowledge*, empat tahap **Knowledge Management Value Chain** (akuisisi, penyimpanan, diseminasi, aplikasi), tiga klasifikasi utama KMS (*Enterprise-Wide KMS*, *Knowledge Work Systems*, dan *Intelligent Techniques*), arsitektur *Enterprise Content Management* (ECM) dan *Learning Management Systems* (LMS), sistem kerja pakar berbasis CAD/VR, hingga tujuh cabang utama AI—mulai dari *Expert Systems*, *Machine Learning*, *Neural Networks* & *Deep Learning*, *Genetic Algorithms*, *NLP*, *Computer Vision*, *Robotics*, hingga *Intelligent Agents*.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Peran Manajemen Pengetahuan & Rantai Nilai Pengetahuan|1. Peran Manajemen Pengetahuan & Rantai Nilai Pengetahuan]]
>   - [[#1.1 Ekonomi Informasi & Studi Kasus Akershus University Hospital|1.1 Ekonomi Informasi & Studi Kasus Akershus University Hospital]]
>   - [[#1.2 Dimensi Pengetahuan dan Pembelajaran Organisasi|1.2 Dimensi Pengetahuan dan Pembelajaran Organisasi]]
>   - [[#1.3 Knowledge Management Value Chain & Klasifikasi KMS|1.3 Knowledge Management Value Chain & Klasifikasi KMS]]
> - [[#2. Enterprise-Wide Knowledge Management Systems|2. Enterprise-Wide Knowledge Management Systems]]
>   - [[#2.1 Jenis Pengetahuan Perusahaan & Enterprise Content Management (ECM)|2.1 Jenis Pengetahuan Perusahaan & Enterprise Content Management (ECM)]]
>   - [[#2.2 Locating and Sharing Expertise & Learning Management Systems (LMS)|2.2 Locating and Sharing Expertise & Learning Management Systems (LMS)]]
> - [[#3. Knowledge Work Systems (KWS)|3. Knowledge Work Systems (KWS)]]
>   - [[#3.1 Peran Knowledge Workers & Kebutuhan Sistem KWS|3.1 Peran Knowledge Workers & Kebutuhan Sistem KWS]]
>   - [[#3.2 Contoh Aplikasi KWS: CAD, 3D Printing, & Virtual Reality|3.2 Contoh Aplikasi KWS: CAD, 3D Printing, & Virtual Reality]]
> - [[#4. Kecerdasan Buatan (AI) & Teknik Cerdas untuk Manajemen Pengetahuan|4. Kecerdasan Buatan (AI) & Teknik Cerdas untuk Manajemen Pengetahuan]]
>   - [[#4.1 Visi Besar vs Visi Realistis AI dan Taksonomi Teknik Cerdas|4.1 Visi Besar vs Visi Realistis AI dan Taksonomi Teknik Cerdas]]
>   - [[#4.2 Expert Systems (Sistem Pakar Berbasis Aturan)|4.2 Expert Systems (Sistem Pakar Berbasis Aturan)]]
>   - [[#4.3 Machine Learning, Neural Networks, & Deep Learning|4.3 Machine Learning, Neural Networks, & Deep Learning]]
>   - [[#4.4 Genetic Algorithms (Algoritma Genetika)|4.4 Genetic Algorithms (Algoritma Genetika)]]
>   - [[#4.5 NLP, Computer Vision, Robotics, & Intelligent Agents|4.5 NLP, Computer Vision, Robotics, & Intelligent Agents]]
> - [[#5. Bagaimana SIM Membantu Pengembangan Karir|5. Bagaimana SIM Membantu Pengembangan Karir]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Peran Manajemen Pengetahuan & Rantai Nilai Pengetahuan

### 1.1 Ekonomi Informasi & Studi Kasus Akershus University Hospital

**Sistem manajemen pengetahuan (*knowledge management systems* / KMS)** merupakan salah satu area investasi perangkat lunak dengan pertumbuhan tercepat karena ekonomi modern telah bergeser menuju **ekonomi informasi (*information economy*)**. Di Amerika Serikat, **37% angkatan kerja** merupakan pekerja pengetahuan dan informasi (*knowledge and information workers*), sementara **55% PDB** berasal dari sektor pengetahuan dan informasi. Sebagian besar nilai pasar saham perusahaan juga ditopang oleh aset tak berwujud (*intangible assets*) seperti pengetahuan organisasi, merek, reputasi, dan proses bisnis unik—sehingga proyek berbasis pengetahuan yang dieksekusi dengan baik mampu menghasilkan *return on investment* (ROI) luar biasa.

- **Studi Kasus Pembuka (*Machine Learning Helps Akershus University Hospital Make Better Treatment Decisions*):**
  - **Masalah:** Rumah sakit menghadapi volume data medis yang sangat besar dan bersifat tidak terstruktur (*unstructured data*), sekaligus kebutuhan memanfaatkan teknologi baru untuk meningkatkan keputusan klinis.
  - **Solusi:** Mengelola keselamatan, biaya, dan luaran kesehatan pasien dengan mengumpulkan data prosedur serta hasil uji, melatih **IBM Watson Explorer**, dan mengimplementasikan **CT Scan Analysis System** untuk menata rencana perawatan dan meningkatkan keselamatan pasien.
  - **Signifikansi:** Menunjukkan peran kecerdasan buatan dan *machine learning* dalam menganalisis data bervolume masif, menemukan pola tersembunyi, serta membantu organisasi mempertahankan daya saing dan kinerja.

### 1.2 Dimensi Pengetahuan dan Pembelajaran Organisasi

Dalam hierarki kognitif sistem informasi, terdapat pemisahan tegas antara **data**, **informasi**, **pengetahuan (*knowledge*)**, dan **kebijaksanaan (*wisdom*)**—di mana pengetahuan adalah informasi yang telah diperkaya konteks, pengalaman, dan kerangka interpretasi untuk memandu tindakan. Pengetahuan di dalam organisasi terbagi menjadi dua bentuk utama:
- **Pengetahuan Eksplisit (*Explicit Knowledge*):** Pengetahuan yang telah didokumentasikan dan mudah dikodekan ke dalam manual, laporan, atau basis data.
- **Pengetahuan Tacit (*Tacit Knowledge*):** Pengetahuan yang tersimpan di dalam pikiran karyawan berdasarkan pengalaman personal yang sulit dituliskan secara formal.

Empat dimensi penting pengetahuan meliputi:
1. Pengetahuan adalah **aset perusahaan** (*knowledge is a firm asset*).
2. Pengetahuan memiliki **bentuk yang berbeda-beda** (*tacit* maupun *explicit*).
3. Pengetahuan memiliki **lokasi** (*tertanam pada individu, kelompok, maupun rutinitas organisasi*).
4. Pengetahuan bersifat **situasional** (*kontekstual bergantung pada situasi penerapan*).

Penguasaan cara bekerja secara efektif dan efisien yang tidak mudah ditiru pesaing membentuk **kompetensi inti berbasis pengetahuan (*knowledge-based core competencies*)**—seperti kepemilikan sistem produksi *build-to-order* yang unik—sebagai sumber utama laba dan keunggulan kompetitif. Hal ini ditunjang oleh **pembelajaran organisasi (*organizational learning*)**, yaitu proses organisasi memperoleh pengalaman melalui pengumpulan data, pengukuran, uji coba (*trial and error*), dan umpan balik (*feedback*).

### 1.3 Knowledge Management Value Chain & Klasifikasi KMS

**Manajemen pengetahuan (*knowledge management*)** adalah rangkaian proses bisnis yang dikembangkan di dalam organisasi untuk **menciptakan, menyimpan, mentransfer, dan menerapkan pengetahuan**. **Rantai nilai manajemen pengetahuan (*knowledge management value chain*)** menggambarkan bagaimana setiap tahapan memberi nilai tambah pada data mentah hingga menjadi pengetahuan siap pakai:
1. **Akuisisi Pengetahuan (*Knowledge Acquisition*):** Mendokumentasikan pengetahuan *tacit* dan *explicit* (menyimpan laporan, presentasi, *best practices*, dokumen tak terstruktur seperti email, membangun jaringan pakar daring), menciptakan pengetahuan baru, serta melacak data dari sistem pemrosesan transaksi (TPS) dan sumber eksternal.
2. **Penyimpanan Pengetahuan (*Knowledge Storage*):** Mengorganisasi pengetahuan ke dalam basis data, *document management systems*, dengan dukungan tata kelola manajemen.
3. **Diseminasi Pengetahuan (*Knowledge Dissemination*):** Menyebarkan pengetahuan melalui portal, wiki, email, *instant messaging*, mesin pencari, dan alat kolaborasi; guna mencegah kebanjiran informasi (*deluge of information*), perusahaan mengombinasikan pelatihan, jaringan informal, dan pengalaman manajemen bersama agar manajer fokus pada informasi krusial.
4. **Aplikasi Pengetahuan (*Knowledge Application*):** Menerapkan pengetahuan menjadi praktik bisnis baru, produk dan layanan baru, maupun pasar baru.

![[si-k10-km-value-chain-01.png]]

**Analisis Teknis Diagram (`Figure 11.1 The Knowledge Management Value Chain`):**
- **Arsitektur Dua Lapisan Vertikal:** Di bawah rantai nilai bisnis (*Knowledge Business Value Chain*), KMS memadukan **Aktivitas Sistem Informasi** (*Acquire*: *business analytics, data mining, neural networks, machine learning, knowledge workstations, expert knowledge networks*; *Store*: *content management systems, knowledge databases, expert systems*; *Disseminate*: *portals, search engines, collaboration & social business tools*; *Apply*: *decision support systems, enterprise applications, robotics*) dengan **Aktivitas Manajemen & Organisasi** (*knowledge culture, communities of practice, social networks, organizational routines, training, collaboration, new IT-based business processes/products/markets*).
- **Loop Umpan Balik (*Feedback*):** Panah balik dari tahap aplikasi ke tahap *Data and Information Acquisition* memastikan pembelajaran organisasi berjalan berkelanjutan.

Untuk membangun modal organisasi dan manajemen (*organizational and management capital*), perusahaan membentuk jabatan eksekutif **Chief Knowledge Officer (CKO)**, staf pengelola pengetahuan khusus (*knowledge managers*), serta **Communities of Practice (CoPs)**—yakni jejaring sosial informal antarprofesional dan karyawan untuk edukasi, buletin daring, berbagi pengetahuan, dan mempercepat kurva belajar karyawan baru.

![[si-k10-types-of-kms-02.png]]

**Analisis Teknis Diagram (`Figure 11.2 Major Types of Knowledge Management Systems`):**
- **Tiga Kategori Utama KMS:**
  1. **Enterprise-Wide Knowledge Management Systems:** Upaya terpadu berskala perusahaan untuk mengumpulkan, menyimpan, mendiseminasikan, dan memakai konten digital (*Enterprise content management systems, Collaboration and social tools, Learning management systems*).
  2. **Knowledge Work Systems (KWS):** Stasiun kerja dan sistem khusus bagi ilmuwan, insinyur, dan pekerja pengetahuan untuk menciptakan pengetahuan baru (*Computer-aided design / CAD, Virtual reality*).
  3. **Intelligent Techniques:** Perangkat penemuan pola dan penerapan pengetahuan pada keputusan diskret (*Data mining, Neural networks, Expert systems, Machine learning, Natural language processing, Computer vision systems, Robotics, Genetic algorithms, Intelligent agents*).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Enterprise-Wide Knowledge Management Systems|Selanjutnya: 2. Enterprise-Wide KMS]]

---

## 2. Enterprise-Wide Knowledge Management Systems

### 2.1 Jenis Pengetahuan Perusahaan & Enterprise Content Management (ECM)

Pengetahuan dalam suatu perusahaan terbagi atas tiga kategori konten, di mana **80% konten bisnis organisasi bersifat semiterstruktur atau tidak terstruktur**:
1. **Dokumen Terstruktur (*Structured Documents*):** Laporan formal, presentasi, dan aturan baku organisasi.
2. **Dokumen Semiterstruktur (*Semistructured Documents*):** Surat elektronik (*e-mails*) dan rekaman video.
3. **Pengetahuan Tidak Terstruktur / Tacit (*Unstructured, Tacit Knowledge*):** Keahlian informal yang belum terdokumentasi rapi.

**Sistem Manajemen Konten Perusahaan (*Enterprise Content Management* / ECM Systems)** membantu organisasi menangkap, menyimpan, mengambil kembali (*retrieve*), mendistribusikan, dan melestarikan dokumen maupun pengetahuan semiterstruktur, mengintegrasikan sumber eksternal (seperti *news feeds* dan riset), menyediakan alat kolaborasi (*blogs, wikis*), serta mengelola aset multimedia melalui *digital asset management systems*. Tantangan kunci dalam ECM adalah **menyusun taksonomi (*developing taxonomy*)**—skema klasifikasi standar untuk menandai (*tagging*) ribuan dokumen agar mudah ditemukan kembali.

![[si-k10-enterprise-content-management-08.png]]

**Analisis Teknis Diagram (`Figure 11.8 An Enterprise Content Management System`):**
- **Alur Interaksi Dua Arah:** Pengguna (*Users*) berinteraksi dua arah melalui lima fungsi inti ECM (*Create/Capture*, *Tag*, *Store/Retrieve*, *Manage/Review*, *Distribute/Publish*) yang terhubung ke **Unified Repository**.
- **Isi Repositori Terpadu:** Menampung beragam aset pengetahuan perusahaan: *Reports/presentations, Best practices, Memos, Digital slides, Email, Graphics, Video, News feeds, Wikis/blogs,* dan *Employee profiles*.

### 2.2 Locating and Sharing Expertise & Learning Management Systems (LMS)

Selain repositori dokumen, *Enterprise-Wide KMS* mencakup dua sistem penting lainnya:

1. **Penemuan & Berbagi Keahlian (*Locating and Sharing Expertise*):** Menyediakan direktori pakar korporat daring dalam domain pengetahuan terdefinisi, dilengkapi mesin pencari pakar internal serta alat jejaring dan bisnis sosial (*social networking / social business tools*) untuk menemukan pengetahuan di luar perusahaan melalui fitur *saving, tagging,* dan *sharing web pages*.
2. **Sistem Manajemen Pembelajaran (*Learning Management Systems* / LMS):** Menyediakan perangkat manajemen, penyampaian, pelacakan, dan evaluasi pembelajaran serta pelatihan karyawan; mendukung berbagai moda belajar (CD-ROM, kelas berbasis web, forum daring); mengotomasi pemilihan dan administrasi kursus; menyusun konten; serta mengukur efektivitas pembelajaran—termasuk pemanfaatan **Massively Open Online Courses (MOOCs)** yang terbuka bagi peserta dalam jumlah masif.

- **Kasus Diskusi (*Interactive Session: Management – Sargent & Lundy Learns to Manage Employee Knowledge*):** Perusahaan rekayasa ketenagalistrikan menghadapi risiko hilangnya pengetahuan *tacit* para insinyur senior yang mendekati masa pensiun. Solusi berbasis KMS dan manajemen pengetahuan membantu menangkap dokumentasi proyek serta menghubungkan insinyur muda dengan pakar senior untuk menjaga keberlangsungan kualitas desain dan pengambilan keputusan.

> [!navigasi] Navigasi Subbab
> [[#1. Peran Manajemen Pengetahuan & Rantai Nilai Pengetahuan|Sebelumnya: 1. Peran & Rantai Nilai KM]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Knowledge Work Systems (KWS)|Selanjutnya: 3. Knowledge Work Systems (KWS)]]

---

## 3. Knowledge Work Systems (KWS)

### 3.1 Peran Knowledge Workers & Kebutuhan Sistem KWS

**Pekerja pengetahuan (*knowledge workers*)** meliputi peneliti, perancang (*designers*), arsitek, ilmuwan, dan insinyur yang bertugas menciptakan pengetahuan baru bagi organisasi melalui tiga peran utama:
1. Menjaga organisasi tetap mutakhir dalam perkembangan pengetahuan (*keeping organization current*).
2. Bertindak sebagai konsultan internal dalam bidang keahliannya (*serving as internal consultants*).
3. Menjadi agen perubahan (*change agents*) dengan mengevaluasi, menginisiasi, dan mempromosikan proyek perubahan.

**Knowledge Work Systems (KWS)** dirancang khusus guna membantu pekerja pengetahuan menciptakan pengetahuan baru dan mengintegrasikannya ke dalam bisnis dengan enam persyaratan: daya komputasi memadai untuk grafis dan kalkulasi kompleks, perangkat grafis dan analitik kuat, manajemen komunikasi dan dokumen, akses ke basis data eksternal, antarmuka ramah pengguna, serta optimasi khusus sesuai tugas (seperti rekayasa desain atau analisis keuangan).

![[si-k10-knowledge-work-system-requirements-09.png]]

**Analisis Teknis Diagram (`Figure 11.9 Requirements of Knowledge Work Systems`):**
- **Tiga Komponen Arsitektur:** Perangkat lunak KWS (*SOFTWARE*: *Graphics -> Visualization, Modeling -> Simulation, Document management, Communications* yang berinteraksi dua arah dengan *User interface*) berjalan di atas *Hardware platform: knowledge workstation* berdaya komputasi tinggi dan menarik referensi dari *External knowledge base*.

### 3.2 Contoh Aplikasi KWS: CAD, 3D Printing, & Virtual Reality

- **Computer-Aided Design (CAD) & 3D Printing:** Mengotomatiskan pembuatan dan revisi rancangan rekayasa maupun arsitektur secara presisi sebelum masuk tahap manufaktur atau pencetakan prototipe tiga dimensi (*3D printing*).
- **Virtual Reality (VR) & Augmented Reality (AR):** Sistem simulasi lingkungan nyata interaktif secara 3D (mendukung *3D medical modeling* untuk ahli bedah, aplikasi *Augmented Reality*, serta standar web 3D seperti **VRML**).
- **Kasus Diskusi (*Interactive Session: Technology – The Reality of Virtual Reality*):** Organisasi perlu menimbang faktor manajemen, organisasi, dan teknologi (biaya perangkat keras, kurva adopsi pengguna, kesesuaian kasus bisnis seperti simulasi pelatihan/desain vs komunikasi umum, serta strategi investasi ekosistem VR oleh platform seperti Facebook) sebelum mengadopsi VR secara luas.

> [!navigasi] Navigasi Subbab
> [[#2. Enterprise-Wide Knowledge Management Systems|Sebelumnya: 2. Enterprise-Wide KMS]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Kecerdasan Buatan (AI) & Teknik Cerdas untuk Manajemen Pengetahuan|Selanjutnya: 4. Kecerdasan Buatan & Teknik Cerdas]]

---

## 4. Kecerdasan Buatan (AI) & Teknik Cerdas untuk Manajemen Pengetahuan

### 4.1 Visi Besar vs Visi Realistis AI dan Taksonomi Teknik Cerdas

**Teknik cerdas (*intelligent techniques*)** digunakan untuk menangkap pengetahuan individu maupun kolektif serta memperluas basis pengetahuan organisasi:
- Menangkap pengetahuan *tacit*: *Expert systems, case-based reasoning, fuzzy logic*.
- Penemuan pengetahuan (*knowledge discovery*): *Neural networks, data mining*.
- Menghasilkan solusi masalah kompleks: *Genetic algorithms*.
- Otomasi tugas: *Intelligent agents*.

Secara konseptual, **Kecerdasan Buatan (*Artificial Intelligence* / AI)** memiliki dua sudut pandang:
1. **Visi Besar (*Grand Vision*):** Membangun sistem perangkat keras dan perangkat lunak yang sama "pintarnya" dengan manusia—visi yang hingga kini masih sulit dicapai sepenuhnya oleh para ilmuwan komputer.
2. **Visi Realistis (*Realistic Vision*):** Sistem yang menerima masukan data, memprosesnya, dan menghasilkan keluaran untuk mengeksekusi banyak tugas kompleks yang sulit atau mustahil dilakukan manusia (seperti mengenali jutaan wajah dalam hitungan detik, menginterpretasi jutaan pemindaian CT dalam menit, menganalisis jutaan catatan finansial, mendeteksi pola pada *Big Data*, belajar meningkatkan performa seiring waktu, navigasi kendaraan pada kondisi terbatas, hingga menjawab bahasa alami via Siri, Alexa, dan Cortana).

Tujuh jenis utama AI yang dibahas pada materi ini adalah: **Expert Systems, Machine Learning, Neural Networks & Deep Learning, Genetic Algorithms, Natural Language Processing (NLP), Computer Vision,** dan **Robotics**.

### 4.2 Expert Systems (Sistem Pakar Berbasis Aturan)

**Sistem pakar (*expert systems*)** menangkap pengetahuan *tacit* manusia dalam domain keahlian yang sangat spesifik dan terbatas ke dalam bentuk sekumpulan aturan (*set of rules*)—biasanya ratusan hingga ribuan aturan di dalam **basis pengetahuan (*knowledge base*)**. Sistem ini dipakai untuk pengambilan keputusan diskret yang sangat terstruktur (seperti mendiagnosis mesin rusak atau menilai kelayakan kredit pinjaman).

Untuk menelusuri aturan pada basis pengetahuan, sistem menggunakan **mesin inferensi (*inference engine*)** dengan dua strategi pencarian:
- **Forward Chaining:** Penalaran maju dari fakta/data masukan menuju kesimpulan.
- **Backward Chaining:** Penalaran mundur dimulai dari hipotesis/tujuan untuk mengecek fakta pendukung yang sesuai.

![[si-k10-expert-system-rules-03.png]]

**Analisis Teknis Alur Logika (`Figure 11.3 Rules in an Expert System`):**
- **Struktur Pohon Aturan Kredit:** Diagram memodelkan rantai aturan evaluasi kredit (`A` $\rightarrow$ `B` $\rightarrow$ `C` $\rightarrow$ `D` $\rightarrow$ `E` $\rightarrow$ `F/G/H/I`):
  - **Aturan `A --> B`:** Jika pendapatan `INC > 50,000`, lanjut tanyakan cicilan mobil; jika tidak (`Else`), `EXIT`.
  - **Aturan `B --> C`:** Jika `car payment < 10% of income`, tanyakan cicilan hipotek (*mortgage*); jika tidak, `EXIT`.
  - **Aturan `C --> D`:** Jika `mortgage payment < 20% of income`, berikan kredit (`D: Grant credit line`); jika tidak, `EXIT`.
  - **Aturan `D --> E` & `E --> F`:** Jika lolos `D`, tanyakan lama bekerja (`years employed`). Jika `years >= 4`, berikan limit `$10,000` (`F: Limit 10,000`); jika tidak (`Else do G`), masuk aturan `G --> H` untuk memeriksa utang lain (`other debt`).
  - **Aturan `H --> F`:** Jika `other debt < 5% of income`, jalankan `F` (`Limit 10,000`); jika tidak, jalankan `I` (`Limit 3,000`).

```mermaid
flowchart TD
    A["<b>A -&gt; B</b><br/>INC &gt; 50,000?"] -->|Ya| B["<b>B -&gt; C</b><br/>Car payment &lt; 10% income?"]
    A -->|Tidak| X1["EXIT"]
    B -->|Ya| C["<b>C -&gt; D</b><br/>Mortgage &lt; 20% income?"]
    B -->|Tidak| X2["EXIT"]
    C -->|Ya| D["<b>D: Grant credit line</b><br/>Cek masa kerja (years employed)"]
    C -->|Tidak| X3["EXIT"]
    D -->|years &ge; 4| F["<b>F: Limit 10,000</b>"]
    D -->|years &lt; 4| H["<b>G -&gt; H</b><br/>Other debt &lt; 5% income?"]
    H -->|Ya| F
    H -->|Tidak| I["<b>I: Limit 3,000</b>"]
```

### 4.3 Machine Learning, Neural Networks, & Deep Learning

- **Machine Learning (Pembelajaran Mesin):** Mekanisme program komputer meningkatkan kinerjanya secara otomatis tanpa diprogram secara eksplisit untuk setiap aturan, dengan mengenali pola (*recognizing patterns*), belajar dari pengalaman, dan memanfaatkan basis data pembelajaran sebelumnya melalui paradigma **supervised learning** (data berlabel) maupun **unsupervised learning** (tanpa label). Contoh penerapannya meliputi peringkat pencarian Google serta sistem rekomendasi Amazon dan Netflix.
- **Neural Networks (Jaringan Saraf Tiruan):** Menemukan pola dan relasi pada data bervolume sangat besar yang terlalu rumit bagi analisis manusia. Jaringan dilatih (*training*) oleh manusia dengan menyuapkan data masukan beserta keluaran yang sudah diketahui agar jaringan terus mengoreksi kesalahan bobot koneksinya secara iteratif—banyak dipakai untuk klasifikasi pola, prediksi, analisis finansial, kontrol, dan optimasi.

![[si-k10-neural-network-architecture-04.png]]

**Analisis Teknis Arsitektur (`Figure 11.4 How a Neural Network Works`):**
- **Topologi 3 Lapisan:**
  1. **Input Layer (4 simpul):** Menerima fitur data transaksi pembelian (*Age, Income, Purchase history, Frequency of purchases, Average purchase size*).
  2. **Hidden Layer (3 simpul):** Lapisan tersembunyi yang mengombinasikan dan membobotkan fitur masukan secara non-linear.
  3. **Output Layer (2 simpul):** Menghasilkan keputusan klasifikasi biner antara transaksi sah (**Valid purchase**) dan transaksi penipuan (**Fraudulent purchase**).

Secara matematis, satu unit neuron buatan menghitung kombinasi linier berbobot terhadap masukan $x_i$ lalu menerapkannya ke fungsi aktivasi $\phi(\cdot)$, sedangkan pembaruan bobot saat pelatihan meminimalkan galat keluaran:

$$y_j = \phi\!\left(\sum_{i=1}^{n} w_{ij} x_i + b_j\right), \qquad w_{ij}^{\text{baru}} = w_{ij}^{\text{lama}} + \eta \cdot (t_j - y_j) \cdot x_i$$

*Keterangan:*
- $x_i$ : Nilai fitur masukan ke-$i$ dari *Input Layer*.
- $w_{ij}$ : Bobot koneksi dari simpul masukan $i$ menuju simpul $j$.
- $b_j$ : Nilai bias pada simpul $j$, dan $\phi(\cdot)$ adalah fungsi aktivasi non-linear.
- $y_j, t_j$ : Keluaran prediksi jaringan dan nilai target sebenarnya pada data latih.
- $\eta$ : Laju pembelajaran (*learning rate*) yang mengatur besar koreksi bobot di setiap iterasi pelatihan.

- **Deep Learning Networks:** Perluasan jaringan saraf tiruan dengan banyak lapisan hierarkis (*multi-layered*) untuk mengekstrak representasi fitur secara bertingkat dari tingkat rendah hingga konsep tingkat tinggi.

![[si-k10-deep-learning-network-05.png]]

**Analisis Teknis Diagram (`Figure 11.5 A Deep Learning Network`):**
- **Hierarki Ekstraksi Fitur (`Inputs` $\rightarrow$ `Layer 1` $\rightarrow$ `Layer 2` $\rightarrow$ `Layer 3`):** Pada *Layer 1*, simpul *Level 1* mengenali fitur primitif berupa garis (*Feature 1: Lines*), lalu simpul *Level 2* menyusunnya menjadi bentuk lingkaran (*Feature 2: Circles*), hingga lapisan *Outputs* di puncak *Layer 1* membentuk pola fitur tingkat menengah berupa struktur wajah (*Facial shape*) yang diteruskan ke *Layer 2* dan *Layer 3* untuk klasifikasi kompleks.

### 4.4 Genetic Algorithms (Algoritma Genetika)

**Algoritma genetika (*genetic algorithms*)** digunakan untuk mencari solusi optimal di antara ruang kandidat solusi yang sangat besar pada masalah optimasi (minimisasi biaya, penjadwalan efisien, perancangan mesin jet optimal) yang melibatkan ratusan atau ribuan variabel. Secara konseptual, algoritma ini meniru proses evolusi biologis melalui operator **pewarisan (*inheritance / crossover*)**, **mutasi (*mutation*)**, dan **seleksi (*selection*)** untuk mengevaluasi banyak alternatif solusi secara cepat.

![[si-k10-genetic-algorithm-components-06.png]]

**Analisis Teknis Diagram (`Figure 11.6 The Components of a Genetic Algorithm`):**
- **Tiga Tahap Representasi:**
  1. **A Population of Chromosomes (Kiri):** Lima kandidat solusi direpresentasikan sebagai untai biner 6-bit (misalnya kromosom 1: `110110`, kromosom 5: `010101`).
  2. **Decoding of Chromosomes (Tengah):** Setiap kromosom diterjemahkan menjadi atribut fisik desain (*Length, Width, Weight*—misalnya kromosom 5 menghasilkan *Long, Medium, Very light*).
  3. **Evaluation of Chromosomes (Kanan):** Setiap kandidat dinilai fungsi tujuannya (*Fitness*). Pada contoh diagram, **kromosom 5** memperoleh nilai *Fitness* tertinggi sebesar **74** (dibandingkan 55, 49, 36, dan 61), sehingga memiliki peluang terbesar terpilih dalam proses seleksi generasi berikutnya.

### 4.5 NLP, Computer Vision, Robotics, & Intelligent Agents

1. **Natural Language Processing (NLP):** Memampukan komputer memahami, berbicara, membaca, dan menerjemahkan bahasa alami manusia berbasis *machine learning* serta basis data frasa raksasa. Contohnya adalah **Google Translate**, sistem penyaring *spam*, analisis masalah pelanggan di *call center*, serta asisten digital (**Siri, Alexa, Cortana, Google Assistant**). NLP sangat efektif pada domain terbatas (misalnya mengendalikan sistem pemanas mobil), meski belum menyamai percakapan akal sehat manusia secara umum.
2. **Computer Vision Systems:** Sistem pencitraan digital yang memetakan pola piksel unik dari suatu citra (wajah, rambu lalu lintas) dan mengenalinya di dalam basis data citra besar hampir secara *real-time*—misalnya **Facebook DeepFace**, sistem pengenalan rambu/pejalan kaki pada kendaraan otonom, visi mesin robotik industri, kontrol paspor bandara, dan identifikasi kerumunan.
3. **Robotics:** Perancangan, konstruksi, dan pengoperasian mesin fisik yang menggantikan tugas manusia di pabrik, kantor, maupun rumah (penyedot debu rumah tangga). Robot diprogram melakukan tindakan presisi di domain terbatas seperti pengecatan bodi mobil, pengelasan, perakitan berat, penjinakan bom, hingga robot bedah medis.
4. **Intelligent Agents (Agen Cerdas):** Perangkat lunak yang bekerja tanpa campur tangan manusia secara langsung untuk menjalankan tugas berulang dan terprediksi (menghapus email sampah, mencari tiket pesawat termurah) berbasis basis pengetahuan terbatas atau terpelajar (sebagian mampu menyesuaikan diri seperti Siri, serta *chatbots*). Dalam **pemodelan berbasis agen (*agent-based modeling*)**, ribuan agen menyimulasikan perilaku konsumen, pasar saham, rantai pasok, dan penyebaran wabah penyakit.

![[si-k10-intelligent-agents-pg-supply-chain-07.png]]

**Analisis Teknis Jaringan (`Figure 11.7 Intelligent Agents in P&G's Supply Chain Network`):**
- **Tiga Agen Perangkat Lunak Terkoordinasi:**
  1. **Agen 1 (`Supplier` $\leftrightarrow$ `Production facility`):** Menjadwalkan pengiriman dari pemasok; apabila pemasok gagal mengirim tepat waktu, agen langsung bernegosiasi dengan pemasok alternatif untuk menyusun jadwal pengganti.
  2. **Agen 2 (`Retail store` $\rightarrow$ `Production facility`):** Mengumpulkan data penjualan *real-time* tiap produk P&G dari berbagai toko ritel, lalu meneruskannya ke bagian produksi untuk pengisian ulang (*replenishing orders*) dan ke bagian pemasaran untuk analisis tren.
  3. **Agen 3 (`Production facility` $\leftrightarrow$ `Distributor` $\leftrightarrow$ `Retail store`):** Menjadwalkan pengiriman dari distributor ke toko ritel dengan memprioritaskan toko yang stoknya menipis, serta mencari armada truk pengganti otomatis bila pengiriman mengalami keterlambatan.

> [!navigasi] Navigasi Subbab
> [[#3. Knowledge Work Systems (KWS)|Sebelumnya: 3. Knowledge Work Systems]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Bagaimana SIM Membantu Pengembangan Karir|Selanjutnya: 5. Bagaimana SIM Membantu Karir]]

---

## 5. Bagaimana SIM Membantu Pengembangan Karir

Pada skenario rekrutmen **RazzleDazzle Technology** untuk posisi **Entry-Level Sales Assistant**, pemahaman materi K10 membantu kandidat menguasai pemanfaatan sistem manajemen pengetahuan perusahaan (repositori produk, dokumentasi praktik terbaik penjualan, portal pakar internal, LMS pelatihan produk) serta alat bantu analitik/AI pendukung penjualan (*recommender tools* dan otomasi pencarian informasi pelanggan). Kemampuan mengelola aset informasi dan menjawab pertanyaan wawancara terkait pemanfaatan teknologi informasi untuk produktivitas tim menjadi nilai tambah penting bagi pelamar pemula.

> [!navigasi] Navigasi Subbab
> [[#4. Kecerdasan Buatan (AI) & Teknik Cerdas untuk Manajemen Pengetahuan|Sebelumnya: 4. Kecerdasan Buatan & Teknik Cerdas]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K10: Manajemen Pengetahuan & Kecerdasan Buatan</b>"]

    Root --> B1["<b>1. Rantai Nilai & Klasifikasi KMS</b>"]
    Root --> B2["<b>2. Enterprise-Wide KMS</b>"]
    Root --> B3["<b>3. Knowledge Work Systems (KWS)</b>"]
    Root --> B4["<b>4. AI & Teknik Cerdas</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Ekonomi Informasi & Jenis Pengetahuan</b><br/>- 37% tenaga kerja &amp; 55% PDB AS di sektor pengetahuan<br/>- Explicit (terdokumentasi) vs Tacit (pengalaman individu)<br/>- Kompetensi inti unik &amp; pembelajaran organisasi"]
    B1 --> B1_2["<b>Knowledge Management Value Chain</b><br/>- 4 tahap: Acquire -&gt; Store -&gt; Disseminate -&gt; Apply<br/>- Ditunjang CKO, knowledge managers, &amp; CoPs<br/>- Loop feedback ke pengumpulan data berkelanjutan"]
    B1 --> B1_3["<b>Tiga Pilar Sistem KM</b><br/>- Enterprise-Wide KMS (skala seluruh organisasi)<br/>- Knowledge Work Systems (penciptaan pengetahuan baru)<br/>- Intelligent Techniques (penemuan pola &amp; otomasi)"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Enterprise Content Management (ECM)</b><br/>- 80% konten bisnis semiterstruktur / tak terstruktur<br/>- Capture, Tag (taksonomi), Store, Review, &amp; Publish<br/>- Repositori tunggal laporan, email, wiki, &amp; video"]
    B2 --> B2_2["<b>Expertise Locator &amp; LMS</b><br/>- Direktori pakar internal &amp; social bookmarking eksternal<br/>- LMS kelola pelatihan, evaluasi efektivitas, &amp; MOOCs<br/>- Kasus Sargent &amp; Lundy cegah hilangnya tacit pakar"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Peran &amp; Arsitektur KWS</b><br/>- Knowledge workers: peneliti, arsitek, insinyur<br/>- Butuh workstation grafis kuat &amp; akses basis eksternal<br/>- Berperan sebagai konsultan internal &amp; agen perubahan"]
    B3 --> B3_2["<b>Aplikasi Utama KWS</b><br/>- CAD &amp; 3D Printing untuk desain teknik presisi<br/>- Virtual Reality (VR), Augmented Reality (AR), &amp; VRML<br/>- Pemodelan medis 3D untuk simulasi ahli bedah"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Expert Systems &amp; Machine Learning</b><br/>- Expert systems: Basis aturan IF-THEN + Forward/Backward<br/>- ML: Supervised vs unsupervised (Amazon, Netflix, Akershus)<br/>- Neural Networks (Input-Hidden-Output) &amp; Deep Learning"]
    B4 --> B4_2["<b>Genetic Algorithms &amp; Agen Cerdas</b><br/>- GA: Kromosom biner + crossover, mutasi, seleksi fitness<br/>- P&amp;G Intelligent Agents jadwalkan pasokan &amp; truk otomatis<br/>- Agent-based modeling untuk pasar &amp; penyebaran epidemi"]
    B4 --> B4_3["<b>NLP, Computer Vision, &amp; Robotics</b><br/>- NLP: Google Translate, spam filter, Siri/Alexa/Cortana<br/>- Computer Vision: DeepFace, mobil otonom, paspor<br/>- Robotics: Perakitan otomotif, penjinak bom, &amp; bedah"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[K1-K7|K1-K7: Sistem Informasi]]
