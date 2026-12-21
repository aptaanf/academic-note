---
title: "K14: Manajemen Proyek & Sistem Global"
course: "Sistem Informasi"
meeting: "K14"
topics:
  - "Project Management"
  - "Project Selection & Scoring Models"
  - "Business Value & Capital Budgeting"
  - "Project Risk, Gantt & PERT"
  - "International Information Systems Architecture"
  - "Global Business Strategies & Systems Configurations"
  - "Managing Global Systems & Localization"
source: "K14 - Manajemen Proyek & Sistem Global.pdf"
created: "2026-12-11"
tags:
  - sistem-informasi
  - k14
  - manajemen-proyek
  - sistem-global
---

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K12_Membangun_Sistem_Informasi|K12: Membangun Sistem Informasi]] | **Index Matkul:** [[K1-K7|K1-K7: Sistem Informasi]] | **Status:** Akhir Seri Catatan (K14)

# K14: Manajemen Proyek & Sistem Global

Pertemuan K14 merangkum dua bab strategis terakhir dalam Manajemen Sistem Informasi (*Management Information Systems*): **Bab 14 (*Managing Projects*)** yang membahas bagaimana organisasi merencanakan, memilih, menilai kelayakan finansial, dan mengendalikan risiko proyek sistem informasi agar tidak gagal; serta **Bab 15 (*Managing Global Systems*)** yang membahas perancangan arsitektur, pemilihan konfigurasi sistem lintas negara, pengelolaan tantangan budaya/regulasi, serta integrasi teknis perusahaan multinasional dan transnasional.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> Gunakan tautan berikut untuk melompat cepat antarbagian materi K14:
> - [[#Pendahuluan & Tujuan Pembelajaran|1. Pendahuluan & Tujuan Pembelajaran]]
>   - [[#Bab 14: Manajemen Proyek (Managing Projects)|1.1 Bab 14: Manajemen Proyek (Managing Projects)]]
>   - [[#Bab 15: Mengelola Sistem Global (Managing Global Systems)|1.2 Bab 15: Mengelola Sistem Global (Managing Global Systems)]]
> - [[#Pentingnya Manajemen Proyek & Kegagalan Sistem|2. Pentingnya Manajemen Proyek & Kegagalan Sistem]]
> - [[#Seleksi Proyek, Tata Kelola, dan Penilaian Nilai Bisnis|3. Seleksi Proyek, Tata Kelola, dan Penilaian Nilai Bisnis]]
> - [[#Manajemen Risiko Proyek, Perencanaan Jadwal, & Implementasi|4. Manajemen Risiko Proyek, Perencanaan Jadwal, & Implementasi]]
> - [[#Arsitektur Sistem Informasi Internasional & Tantangan Global|5. Arsitektur Sistem Informasi Internasional & Tantangan Global]]
> - [[#Strategi Bisnis Global & Konfigurasi Sistem|6. Strategi Bisnis Global & Konfigurasi Sistem]]
> - [[#Implementasi Sistem Global & Isu Teknis Platform|7. Implementasi Sistem Global & Isu Teknis Platform]]
> - [[#Latihan Soal Evaluasi Bab|8. Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|9. Peta Konsep Holistik]]

---

## Pendahuluan & Tujuan Pembelajaran

### Bab 14: Manajemen Proyek (Managing Projects)

Fokus utama Bab 14 adalah memastikan proyek sistem informasi selesai tepat waktu, sesuai anggaran, dan benar-benar memberikan manfaat bisnis nyata:
1. Menjelaskan tujuan manajemen proyek serta alasan mengapa pengelolaan proyek sangat krusial dalam pengembangan sistem informasi.
2. Menganalisis metode seleksi dan evaluasi proyek sistem informasi serta cara menyelaraskannya dengan tujuan bisnis perusahaan.
3. Menilai nilai bisnis (*business value*) dari sistem informasi menggunakan pendekatan kuantitatif dan finansial.
4. Mengidentifikasi faktor risiko utama dalam proyek sistem informasi dan merancang strategi pengendaliannya.

> [!example] Studi Kasus Pembuka Bab 14: Nu Skin's New HR System Project Puts People First
> - **Masalah:** Proses pengelolaan sumber daya manusia (*Human Resources* / HR) dilakukan secara manual sehingga lambat dan tidak efisien.
> - **Solusi:** Mengimplementasikan solusi *enterprise* terpusat berbasis perangkat lunak **SAP ERP Human Capital Management** dengan menggandeng konsultan implementasi berpengalaman untuk memindahkan data secara bertahap dan melakukan pelacakan kemajuan proyek secara aktif.
> - **Pelajaran:** Menunjukkan peran krusial manajemen proyek, komunikasi aktif, pengendalian tenggat waktu, serta kesiapan perubahan organisasi demi mengintegrasikan seluruh operasi bisnis.

### Bab 15: Mengelola Sistem Global (Managing Global Systems)

Fokus utama Bab 15 adalah merancang dan mengelola sistem informasi yang beroperasi melampaui batas negara:
1. Mengidentifikasi faktor-faktor utama yang mendorong internasionalisasi bisnis (*business drivers*).
2. Mengevaluasi strategi alternatif untuk mengembangkan bisnis global beserta konfigurasi sistem informasi yang sesuai.
3. Menganalisis tantangan manajemen yang muncul saat mengimplementasikan sistem global dan solusi praktisnya.
4. Menguraikan isu teknis serta alternatif arsitektur yang dihadapi saat membangun sistem informasi internasional.

> [!example] Studi Kasus Pembuka Bab 15: L'Oréal's Global Makeover
> - **Masalah:** Ekspansi global meningkatkan kompleksitas produksi dan rantai pasok di berbagai negara dengan standar pabrik yang berbeda-beda.
> - **Solusi:** Mengadopsi perangkat lunak **SAP ERP** yang terstandarisasi secara global dan **Apriso's FlexNet** untuk pengelolaan operasi manufaktur (*Manufacturing Operations Management*).
> - **Pelajaran:** Menunjukkan bagaimana sistem informasi berstandar global menekan biaya operasional melalui integrasi produksi dan rantai pasok lintas benua.

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Pentingnya Manajemen Proyek & Kegagalan Sistem

Tanpa manajemen proyek yang disiplin, investasi TI berskala besar sangat rentan mengalami kegagalan. Terdapat fenomena ***runaway projects***, yaitu proyek pengembangan sistem yang melampaui jadwal dan anggaran secara signifikan serta gagal berfungsi sesuai spesifikasi awal—diperkirakan **30%–40% proyek TI** termasuk kategori ini.

Secara spesifik, kegagalan sistem informasi dapat berwujud dalam empat gejala utama:
1. Sistem gagal menangkap kebutuhan bisnis esensial perusahaan (*fail to capture essential business requirements*).
2. Sistem gagal memberikan manfaat organisasional yang diharapkan (*fail to provide organizational benefits*).
3. Antarmuka pengguna rumit dan tidak terorganisasi dengan baik (*complicated, poorly organized user interface*).
4. Data yang dihasilkan atau disimpan tidak akurat maupun tidak konsisten (*inaccurate or inconsistent data*).

![[si-k14-poor-pm-consequences-01.png]]

> [!note]- Analisis Teknis Diagram: Gambar 14-1 Consequences of Poor Project Management
> 1. **Makna & Tujuan Diagram:** Mengilustrasikan dampak kausal langsung dari lemahnya tata kelola dan pengendalian proyek terhadap hasil akhir pengembangan sistem informasi.
> 2. **Komponen & Alur:** Kotak input di sisi kiri (*Poor Project Management*) memicu panah menuju empat konsekuensi di sisi kanan: *Cost overruns* (pembengkakan biaya), *Time slippage* (molornya jadwal pengerjaan), *Technical shortfalls impairing performance* (kekurangan teknis yang menurunkan performa sistem), serta *Failure to obtain anticipated benefits* (kegagalan memperoleh manfaat bisnis yang dijanjikan).
> 3. **Interpretasi Praktis:** Kegagalan tidak hanya soal anggaran habis, tetapi juga hilangnya daya saing akibat sistem lambat atau ditolak pengguna sehingga ROI bisnis tidak pernah tercapai.
> 4. **Keterkaitan Konsep:** Menjadi landasan urgensi penggunaan lima variabel kontrol proyek serta metode perencanaan formal (Gantt/PERT) yang dibahas pada bagian berikutnya.

> [!warning] Contoh Kasus Nyata Kegagalan Proyek TI
> - **Westinghouse Electric ("Big Bang" Cornerstone Project):** Mengadopsi peluncuran serentak berskala besar (*Big Bang*) dengan ekspektasi pembiayaan serta komitmen SDM internal yang besar, namun menghadapi masalah kompleksitas integrasi dan risiko tinggi.
> - **Britain's National Health Service (NHS — Choose and Book):** Proyek sistem pemesanan layanan kesehatan nasional Inggris yang akhirnya dibatalkan setelah mengalami kendala implementasi masif, membengkaknya biaya, dan tidak tercapainya manfaat yang ditargetkan.

Dalam praktiknya, sebuah **proyek (*project*)** didefinisikan sebagai serangkaian aktivitas terencana yang saling berkaitan untuk mencapai tujuan bisnis spesifik. **Manajemen proyek (*project management*)** menerapkan pengetahuan, keterampilan, alat, dan teknik untuk mencapai target tersebut dalam batas anggaran dan jadwal yang ditetapkan. Kegiatannya meliputi perencanaan kerja, penilaian risiko, estimasi sumber daya, pengorganisasian pekerjaan, pengadaan SDM dan material, pengarahan eksekusi, pengendalian progres, serta pelaporan hasil.

Manajemen proyek TI wajib menyeimbangkan **lima variabel utama**:
- **Lingkup (*Scope*):** Pekerjaan apa saja yang masuk dan tidak masuk dalam proyek; perlu dikunci agar tidak terjadi *scope creep* (pelebaran kebutuhan tanpa kendali).
- **Waktu (*Time*):** Durasi yang dibutuhkan untuk menyelesaikan setiap komponen hingga keseluruhan proyek.
- **Biaya (*Cost*):** Total kebutuhan dana berdasarkan jam kerja SDM, perangkat keras, perangkat lunak, dan biaya lainnya.
- **Kualitas (*Quality*):** Seberapa baik hasil akhir memenuhi tujuan manajemen dan akurasi informasi yang disyaratkan.
- **Risiko (*Risk*):** Potensi masalah yang dapat mengancam keberhasilan pencapaian target proyek.

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Seleksi Proyek, Tata Kelola, dan Penilaian Nilai Bisnis

Karena sumber daya perusahaan terbatas, proyek TI harus diseleksi berdasarkan keselarasan dengan strategi korporat dan nilai ekonominya.

### Struktur Tata Kelola Proyek & Rencana SI

Pengawasan proyek diorganisasi melalui struktur manajemen bertingkat agar proyek yang dipilih memiliki prioritas bisnis yang tepat:

![[si-k14-management-control-pyramid-02.png]]

> [!note]- Analisis Teknis Diagram: Gambar 14-2 Management Control of Systems Projects
> 1. **Makna & Tujuan Diagram:** Menjelaskan pembagian tanggung jawab pengambilan keputusan proyek sistem informasi di seluruh jenjang hierarki organisasi.
> 2. **Komponen & Alur:** Piramida terdiri dari tiga lapis organisasi yang terhubung dengan empat unit peran di sisi kanan:
>    - Puncak (*Senior Management*) diwakili oleh **Corporate strategic planning group** yang bertanggung jawab menyusun rencana strategis perusahaan.
>    - Lapis tengah (*Middle Management*) diwakili oleh **IS steering committee** (komite pengarah SI) dan **Project management** yang meninjau serta menyetujui rencana semua divisi, mengoordinasikan proyek, serta mengawasi jalannya berbagai tim proyek.
>    - Dasar (*Operational Management*) diwakili oleh **Project team** yang bertanggung jawab langsung mengeksekusi pembangunan dan operasionalisasi sistem di lapangan.
> 3. **Interpretasi Praktis:** Tanpa pengawasan terstruktur dari komite pengarah dan manajer proyek, unit operasional sering membangun proyek terisolasi yang saling tumpang tindih.
> 4. **Keterkaitan Konsep:** Rencana strategis dari *Corporate strategic planning group* diturunkan menjadi *Information Systems Plan* sebagai peta jalan portofolio proyek.

Untuk menautkan proyek dengan rencana bisnis, organisasi menyusun ***Information Systems Plan*** (peta jalan rancangan sistem yang memetakan arsitektur aplikasi dan infrastruktur terhadap tujuan bisnis) yang mencakup:
- **Inventaris (*Inventory*)** seluruh infrastruktur TI serta aplikasi eksisting.
- **Analisis portofolio proyek** beserta jadwal dan kebutuhan investasinya.
- Penentuan **Indikator Kinerja Utama (*Key Performance Indicators* / KPI)**, yakni ukuran objektif keberhasilan proses bisnis seperti pangsa pasar, efektivitas rantai pasok, maupun tingkat retensi pelanggan.

### Analisis Portofolio (*Portfolio Analysis*) & Model Penilaian (*Scoring Models*)

**Analisis portofolio (*portfolio analysis*)** digunakan untuk mengevaluasi seluruh kandidat proyek dan aset sistem berdasarkan profil **risiko proyek (*project risk*)** dan **potensi manfaat bagi perusahaan (*potential benefits to firm*)**.

![[si-k14-system-portfolio-03.png]]

> [!note]- Analisis Teknis Diagram: Gambar 14-3 A System Portfolio
> 1. **Makna & Tujuan Diagram:** Matriks $2 \times 2$ untuk mengklasifikasikan kandidat proyek TI agar perusahaan memiliki portofolio investasi yang seimbang antara inovasi berisiko dan proyek bernilai stabil.
> 2. **Komponen & Alur:** Sumbu horizontal membagi **Project Risk** (*High* di kiri, *Low* di kanan), sedangkan sumbu vertikal membagi **Potential Benefits to Firm** (*High* di atas, *Low* di bawah), membentuk 4 kuadran:
>    - *High Benefit, Low Risk* → **Identify and develop** (prioritas utama untuk segera dibangun).
>    - *High Benefit, High Risk* → **Cautiously examine** (perlu dikaji hati-hati dengan manajemen risiko ketat).
>    - *Low Benefit, Low Risk* → **Routine projects** (proyek pemeliharaan rutin berisiko rendah).
>    - *Low Benefit, High Risk* → **Avoid** (harus dihindari karena risiko tinggi dengan imbal hasil rendah).
> 3. **Interpretasi Praktis:** Perusahaan di industri berbeda memiliki profil portofolio berbeda, namun tidak boleh menumpuk terlalu banyak proyek berisiko tinggi tanpa diimbangi proyek berisiko rendah (*routine projects*).
> 4. **Keterkaitan Konsep:** Melengkapi *scoring models* dan valuasi keuangan dengan menyaring proyek secara strategis sebelum analisis biaya dilakukan.

Sementara itu, ***Scoring Models*** digunakan ketika keputusan pemilihan alternatif proyek melibatkan banyak kriteria kualitatif maupun fungsional dengan bobot kepentingan berbeda.

$$S_j = \sum_{i=1}^{n} w_i \cdot s_{ij}$$

*Keterangan:*
- $S_j$ = total skor tertimbang (*weighted total score*) untuk alternatif sistem $j$
- $w_i$ = bobot kepentingan (*weight*) untuk kriteria ke-$i$
- $s_{ij}$ = nilai persentase pemenuhan fitur kriteria ke-$i$ pada sistem $j$
- $n$ = jumlah seluruh kriteria evaluasi

Contoh tabel evaluasi *scoring model* untuk memilih antara **System A** dan **System B** berdasarkan data slide:

| Criteria | Weight ($w_i$) | System A % ($s_{iA}$) | System A Score | System B % ($s_{iB}$) | System B Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Online order entry | 4 | 67 | 268 | 73 | 292 |
| Customer credit check | 3 | 66 | 198 | 59 | 177 |
| Inventory check | 4 | 72 | 288 | 81 | 324 |
| Warehouse receiving | 2 | 71 | 142 | 75 | 150 |
| *ETC* (kriteria lanjutan) | ... | ... | ... | ... | ... |
| **GRAND TOTALS** | — | — | **3128** | — | **3300** |

Karena **System B** memperoleh total skor tertimbang lebih tinggi ($3300 > 3128$), maka System B dipilih secara objektif.

### Penilaian Nilai Bisnis (*Business Value*) & Penganggaran Modal (*Capital Budgeting*)

Manfaat sistem informasi dibedakan menjadi dua kelompok:
1. **Manfaat Berwujud (*Tangible benefits*):** Dapat dikuantifikasi langsung dalam nilai moneter, misalnya pengurangan biaya tenaga kerja atau penghematan ruang gudang (dominan pada sistem transaksional dan klerikal).
2. **Manfaat Tidak Berwujud (*Intangible benefits*):** Tidak dapat langsung diterjemahkan ke angka rupiah/dolar secara instan, namun memberi dampak strategis, seperti pengambilan keputusan yang lebih cepat dan akurat atau meningkatnya kualitas kolaborasi (dominan pada *Executive Support Systems* / ESS, *Decision Support Systems* / DSS, serta sistem kerja kolaboratif).

Untuk mengukur kelayakan investasi modal (*capital budgeting*), perusahaan membandingkan arus kas keluar (*cash outflows* — akuisisi perangkat keras, lunak, dan tenaga kerja) terhadap arus kas masuk (*cash inflows* — kenaikan penjualan dan penghematan biaya) menggunakan metode berikut:
- **Payback Method:** Menghitung jumlah tahun yang dibutuhkan untuk menutup investasi awal dari arus kas masuk bersih tahunan.
- **Accounting Rate of Return on Investment (ROI):** Mengukur rata-rata laba bersih tahunan terhadap nilai investasi awal.
- **Net Present Value (NPV):** Menghitung nilai sekarang bersih dari seluruh arus kas masa depan setelah didiskontokan dengan tingkat diskonto ($r$) dan dikurangi investasi awal ($I_0$).
- **Internal Rate of Return (IRR):** Tingkat diskonto ($r$) yang membuat nilai $NPV = 0$.

$$\text{Payback Period} = \frac{I_0}{CF_{\text{tahunan}}}$$

$$NPV = \sum_{t=1}^{n} \frac{CF_t}{(1 + r)^t} - I_0$$

*Keterangan:*
- $I_0$ = nilai investasi awal pada tahun ke-$0$ (*initial cash outflow*)
- $CF_t$ = arus kas masuk bersih (*net cash inflow*) pada periode ke-$t$
- $r$ = tingkat diskonto atau biaya modal (*discount rate*)
- $n$ = umur ekonomis investasi dalam tahun

Selain model *capital budgeting* klasik, perusahaan juga dapat menggunakan ***Real Options Pricing Models (ROPM)*** yang mengadaptasi konsep valuasi opsi finansial untuk menilai proyek TI berbiaya awal tinggi dengan arus pendapatan masa depan yang sangat tidak pasti (memberi hak, bukan kewajiban, untuk memperluas atau menghentikan proyek seiring hilangnya ketidakpastian). Meski demikian, seluruh model finansial memiliki keterbatasan: model ini **tidak memperhitungkan dimensi sosial dan organisasional** seperti kesiapan budaya kerja dan resistensi pengguna.

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Manajemen Risiko Proyek, Perencanaan Jadwal, & Implementasi

Tingkat risiko suatu proyek sistem informasi ditentukan oleh **tiga dimensi utama**:
1. **Ukuran Proyek (*Project Size*):** Semakin besar biaya investasi, jumlah staf, waktu pengerjaan, dan jumlah unit organisasi yang terdampak, semakin tinggi risiko kegagalan proyek.
2. **Struktur Proyek (*Project Structure*):** Proyek terstruktur memiliki kebutuhan yang jelas, lugas, dan mudah didefinisikan; proyek tidak terstruktur memiliki kebutuhan yang kabur dan terus berubah.
3. **Pengalaman dengan Teknologi (*Experience with Technology*):** Risiko meningkat tajam apabila tim proyek maupun staf teknis belum familier dengan perangkat keras, sistem operasi, basis data, atau bahasa pemrograman yang digunakan.

### Manajemen Perubahan (*Change Management*) & Faktor Kegagalan Organisasional

Dalam konteks proyek TI, **implementasi (*implementation*)** mencakup seluruh aktivitas organisasional menuju adopsi, pengelolaan, dan pembiasaan (*routinization*) suatu inovasi. Figur kunci dalam proses ini adalah **agen perubahan (*change agent*)**, yaitu analis sistem atau pemimpin proyek yang bertindak sebagai katalisator perubahan agar transisi teknis diterima oleh organisasi.

Hambatan paling sering muncul bersumber dari:
- **Peran Pengguna Akhir (*Role of End Users*):** Jika pengguna tidak dilibatkan sejak awal, sistem berisiko dibangun di luar alur kerja nyata.
- **Kesenjangan Komunikasi Pengguna–Perancang (*User–Designer Communication Gap*):** Pengguna dan spesialis TI memiliki latar belakang, kosakata, kepentingan, serta prioritas yang bertolak belakang—pengguna fokus pada masalah bisnis dan kemudahan operasional, sementara desainer fokus pada masalah teknis dan estetika rekayasa.
- **Dukungan & Komitmen Manajemen Puncak (*Management Support and Commitment*):** Proyek tanpa sponsor eksekutif yang kuat akan kesulitan memperoleh alokasi anggaran, waktu staf, dan kepatuhan lintas departemen.
- **Kompleksitas Rekayasa Ulang & Merger:** Proyek aplikasi *enterprise*, *Business Process Reengineering (BPR)*, serta integrasi TI pasca-merger memiliki risiko kegagalan sangat tinggi—tingkat kegagalan proyek **BPR mencapai hingga 70%** karena sulitnya mengelola perubahan proses dan budaya secara bersamaan.

### Alat Integrasi Internal & Perencanaan Formal (*Gantt* dan *PERT*)

Untuk mengendalikan risiko yang kompleks, manajer proyek menerapkan ***internal integration tools*** (alat untuk memperkuat kolaborasi tim seperti melibatkan pengguna aktif dalam tim perancang, menyusun matriks koordinasi antarspesialis teknis, serta meninjau desain secara berkala) bersama **alat perencanaan dan pengendalian formal (*formal planning and control tools*)**.

Dua instrumen penjadwalan formal paling mendasar adalah **Gantt Chart** dan **PERT Chart**:

![[si-k14-gantt-chart-hris-04.png]]

> [!note]- Analisis Teknis Diagram: Gambar 14-4 Gantt Chart (HRIS Combined Plan-HR)
> 1. **Makna & Tujuan Diagram:** Menyajikan daftar aktivitas proyek beserta alokasi waktu kalender, durasi hari-orang (*person-days*), dan penanggung jawabnya agar progres dan beban sumber daya mudah dipantau.
> 2. **Komponen & Alur:** Terbagi menjadi empat blok vertikal: *Data Administration Security*, *Data Dictionary*, *Procedures Revision Design Prep*, dan *Resource Summary* di bagian bawah. Setiap baris menampilkan nama tugas, kolom `Da` (durasi hari kerja), kolom `Who` (inisial staf seperti `EF`, `TP`, `GL`, `PK`, `JL`), dan batang horizontal (*timeline bar*) melintasi rentang bulan Oktober 2014 hingga Maret 2016. Bagian *Resource Summary* menjumlahkan beban hari per bulan untuk tiap individu hingga baris `TOTAL DAYS` (misal 49 pada Okt 2014 hingga puncak 358 pada Okt 2015).
> 3. **Interpretasi Praktis:** Memudahkan identifikasi tugas yang berjalan paralel serta memverifikasi apakah ada bulan tertentu yang mengalami *over-allocation* (terlihat dari kolom `UNASSIGNED` yang melonjak pada Okt–Des 2015).
> 4. **Keterkaitan Konsep:** Berbeda dengan PERT yang berfokus pada ketergantungan antartugas, Gantt Chart unggul dalam memvisualisasikan jadwal kalender absolut dan distribusi beban tenaga kerja.

![[si-k14-pert-chart-website-05.png]]

> [!note]- Analisis Teknis Diagram: Gambar 14-5 PERT Chart (Small Web Site)
> 1. **Makna & Tujuan Diagram:** *Program Evaluation and Review Technique (PERT)* memodelkan jaringan keterkaitan tugas untuk menunjukkan urutan presedensi (*preceding & succeeding tasks*) serta mengidentifikasi jalur kritis proyek.
> 2. **Komponen & Alur:** Setiap kotak memuat nama aktivitas, ID tugas, durasi (*days*), tanggal mulai, dan tanggal selesai:
>    - Task 1 `Design Web site` (10 hari, `1/8/15–1/18/15`) menjadi prasyarat bagi tiga cabang paralel: Task 2 `Select Hosting Service` (1 hari, `1/19/15–1/20/15`), Task 3 `Write HTML` (20 hari, `1/19/15–2/7/15`), dan Task 4 `Create Art Work` (10 hari, `1/19/15–1/29/15`).
>    - Task 3 dan Task 4 harus selesai sebelum Task 5 `Finalize Code` (6 hari, `2/8/15–2/14/15`) dimulai.
>    - Task 2 dan Task 5 menjadi prasyarat bagi Task 6 `Test` (10 hari, `2/15/15–2/25/15`).
> 3. **Interpretasi Praktis:** Jalur terpanjang (jalur kritis) adalah `1 → 3 → 5 → 6` dengan total durasi $10 + 20 + 6 + 10 = 46\text{ hari}$; keterlambatan sekecil apa pun pada tugas di jalur ini langsung memundurkan tanggal selesai (`2/25/15`), sedangkan Task 2 (1 hari) dan Task 4 (10 hari) memiliki *slack time*.
> 4. **Keterkaitan Konsep:** Melengkapi *Gantt Chart* untuk menentukan ketergantungan teknis antartugas sebelum mengunci batas waktu jadwal keseluruhan.

```mermaid
flowchart LR
    T1["1: Design Web site<br/>(10 hari)"] --> T2["2: Select Hosting Service<br/>(1 hari | Slack)"]
    T1 --> T3["3: Write HTML<br/>(20 hari | Kritis)"]
    T1 --> T4["4: Create Art Work<br/>(10 hari | Slack)"]
    T2 --> T6["6: Test<br/>(10 hari | Kritis)"]
    T3 --> T5["5: Finalize Code<br/>(6 hari | Kritis)"]
    T4 --> T5
    T5 --> T6

    style T1 fill:#f59e0b,stroke:#92400e,color:#111827
    style T3 fill:#f59e0b,stroke:#92400e,color:#111827
    style T5 fill:#f59e0b,stroke:#92400e,color:#111827
    style T6 fill:#f59e0b,stroke:#92400e,color:#111827
```

Secara matematis, durasi minimum penyelesaian proyek pada diagram jaringan PERT ditentukan oleh jalur dengan jumlah durasi terpanjang (*critical path*):

$$T_{\text{proyek}} = \max_{P \in \mathcal{P}} \sum_{k \in P} d_k$$

*Keterangan:*
- $T_{\text{proyek}}$ = total durasi penyelesaian proyek minimum pada kondisi tanpa penundaan jalur kritis
- $\mathcal{P}$ = himpunan seluruh lintasan berarah dari tugas awal hingga tugas akhir
- $d_k$ = estimasi durasi pengerjaan tugas ke-$k$ pada lintasan $P$

### Mengatasi Resistensi Pengguna & Desain Sosioteknis

Penolakan pengguna dapat berkembang menjadi ***counterimplementation***, yaitu strategi sengaja dari pengguna atau manajer untuk menggagalkan implementasi sistem informasi—ditandai oleh meningkatnya tingkat kesalahan input secara drastis, gangguan operasional, tingginya perputaran pegawai (*turnover*), hingga sabotase.

Strategi mengatasinya meliputi:
1. Melibatkan partisipasi aktif pengguna dalam perancangan.
2. Menyediakan pendidikan dan pelatihan yang memadai.
3. Memberikan insentif dan kebijakan manajemen yang selaras.
4. Meningkatkan antarmuka pengguna agar intuitif.
5. Mengatasi isu organisasional sebelum sistem diluncurkan (*deployment*).

Selain itu, perancang wajib memperhatikan **ergonomi (*ergonomics*)** (interaksi manusia–mesin dan desain ruang kerja fisik), melakukan ***organizational impact analysis*** (menganalisis bagaimana sistem baru memengaruhi struktur organisasi, sikap kerja, pengambilan keputusan, serta operasional), dan menerapkan **desain sosioteknis (*sociotechnical design*)** yang mengoptimalkan sistem teknis sekaligus aspek sosial-kemanusiaan organisasi secara bersama-sama. Pengelolaan harian proyek dibantu oleh **perangkat lunak manajemen proyek** (*Microsoft Project 2010*, platform berbasis *SaaS*, perangkat lunak *open-source*, maupun perangkat lunak manajemen portofolio proyek untuk perusahaan yang mengelola banyak proyek paralel).

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Arsitektur Sistem Informasi Internasional & Tantangan Global

Globalisasi ekonomi mendorong perusahaan membangun rantai pasok dan operasional lintas negara, seperti dicontohkan oleh proses manufaktur dan pemasokan komponen global perangkat konsumen modern.

![[si-k14-apple-global-supply-chain-06.png]]

> [!note]- Analisis Teknis Diagram: Gambar 15-1 Apple iPhone's Global Supply Chain
> 1. **Makna & Tujuan Diagram:** Menunjukkan bahwa pengembangan dan produksi satu produk modern bergantung pada koordinasi jaringan pemasok lintas benua.
> 2. **Komponen & Alur:** Desain produk berpusat di **U.S.**, komponen dipasok dari **U.S.**, **Germany**, **Italy/France**, **South Korea**, serta **Japan**, dan seluruh komponen dialirkan menuju perakitan akhir (**final assembly**) di **China**.
> 3. **Interpretasi Praktis:** Tanpa sistem informasi global yang terintegrasi secara *real-time*, sinkronisasi persediaan komponen dari lima wilayah menuju pabrik perakitan di Tiongkok mustahil dikendalikan secara efisien.
> 4. **Keterkaitan Konsep:** Menunjukkan pendorong bisnis spesifik (*business drivers*) yang menuntut pembangunan *international information systems architecture*.

### Arsitektur Sistem Informasi Internasional (*International Information Systems Architecture*)

Untuk merancang sistem yang mampu beroperasi lintas negara secara efektif, perusahaan perlu membangun ***international information systems architecture*** yang tersusun atas lima dimensi bertingkat:

![[si-k14-international-is-architecture-07.png]]

> [!note]- Analisis Teknis Diagram: Gambar 15-2 International Information Systems Architecture
> 1. **Makna & Tujuan Diagram:** Kerangka kerja berurutan (*top-down*) yang memetakan bagaimana faktor lingkungan makro mengerucut hingga menjadi spesifikasi platform teknologi global perusahaan.
> 2. **Komponen & Alur:** Terdiri atas lima lapisan bertingkat dari atas ke bawah dalam bentuk corong:
>    1. **Global Environment: Business Drivers and Challenges** (kekuatan pasar global serta hambatan budaya dan hukum internasional).
>    2. **Corporate Global Strategies** (strategi perusahaan merespons pasar dunia).
>    3. **Organization Structure** (pembagian wewenang pusat vs cabang luar negeri).
>    4. **Management and Business Processes** (alur kerja dan koordinasi operasional lintas unit).
>    5. **Technology Platform** (infrastruktur jaringan, perangkat lunak, dan standar data).
> 3. **Interpretasi Praktis:** Pemilihan platform teknologi (lapisan 5) tidak boleh dilakukan sebelum strategi korporat dan struktur organisasi (lapisan 2–3) ditetapkan dengan jelas.
> 4. **Keterkaitan Konsep:** Lapisan-lapisan ini menjadi panduan sistematis dalam memilih satu dari empat strategi global dan konfigurasi sistemnya.

### Pendorong Bisnis Global (*Global Business Drivers*)

Faktor pendorong munculnya sistem global terbagi ke dalam dua kategori:

| Faktor Budaya Umum (*General Cultural Factors*) | Faktor Bisnis Spesifik (*Specific Business Factors*) |
| :--- | :--- |
| Komunikasi global dan teknologi transportasi | Pasar global (*Global markets*) |
| Perkembangan budaya global (*global culture*) | Produksi dan operasi global (*Global production and operations*) |
| Munculnya norma sosial global | Koordinasi global (*Global coordination*) |
| Stabilitas politik | Tenaga kerja global (*Global workforces*) |
| Basis pengetahuan global (*global knowledge base*) | Skala ekonomi global (*Global economies of scale*) |

### Tantangan & Hambatan Pengembangan Sistem Global

Pembangunan sistem lintas negara dihadapkan pada dua lapisan hambatan besar:
1. **Tantangan Global (*Global Challenges*):**
   - **Partikularisme budaya (*Cultural particularism*):** Regionalisme, nasionalisme, dan perbedaan bahasa yang memengaruhi cara pengguna berinteraksi dengan sistem.
   - **Ekspektasi sosial (*Social expectations*):** Perbedaan standar jam kerja, hak karyawan, dan harapan merek secara lokal.
   - **Hukum politik (*Political laws*):** Regulasi ***transborder data flow*** (pembatasan pemindahan data keluar batas wilayah suatu negara, misalnya regulasi privasi ketat di Eropa), hukum privasi data, serta aturan perdagangan komersial lokal.
2. **Tantangan Spesifik (*Specific Challenges*):**
   - **Standar:** Perbedaan standar EDI, protokol surat elektronik, maupun regulasi telekomunikasi antarnegara.
   - **Keandalan (*Reliability*):** Kualitas jaringan telekomunikasi di negara berkembang belum seandal negara maju.
   - **Kecepatan (*Speed*):** Kecepatan transfer data dan *bandwidth* bervariasi drastis antarwilayah.
   - **Personel:** Kelangkaan konsultan dan tenaga ahli TI terlatih di negara cabang tertentu.

Selain itu, banyak perusahaan global terjebak pada kondisi ***state of the art*** yang masih berbentuk sistem tambal sulam (*patchwork*) antara sistem warisan (*legacy systems*) lokal yang sulit dikomunikasikan dengan sistem kantor pusat.

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Strategi Bisnis Global & Konfigurasi Sistem

Perusahaan multinasional memilih struktur tata kelola organisasi — **terpusat (*centralized*)**, **tersebar/terdesentralisasi (*dispersed/decentralized*)**, atau **terkoordinasi (*coordinated*)** — sesuai dengan salah satu dari **empat strategi bisnis global** utama:

| Business Function | Domestic Exporter | Multinational | Franchiser | Transnational |
| :--- | :--- | :--- | :--- | :--- |
| **Production** | Centralized | Dispersed | Coordinated | Coordinated |
| **Finance/Accounting** | Centralized | Centralized | Centralized | Coordinated |
| **Sales/Marketing** | Mixed | Dispersed | Coordinated | Coordinated |
| **Human Resources** | Centralized | Centralized | Coordinated | Coordinated |
| **Strategic Management** | Centralized | Centralized | Centralized | Coordinated |

Karakteristik keempat strategi tersebut:
1. **Eksportir Domestik (*Domestic Exporter*):** Produksi, keuangan/akuntansi, SDM, dan manajemen strategis sangat tersentralisasi di negara asal; operasional luar negeri berfokus pada distribusi/penjualan (*mixed*).
2. **Multinasional (*Multinational*):** Manajemen keuangan dan strategis tetap di negara asal, tetapi produksi, penjualan, dan pemasaran didesentralisasikan secara penuh kepada anak perusahaan lokal agar responsif terhadap pasar masing-masing negara.
3. **Pewaralaba (*Franchiser*):** Produk diciptakan, dirancang, dibiayai, dan diproduksi awal di negara asal, lalu diduplikasi operasionalnya oleh jaringan mitra atau cabang luar negeri secara terkoordinasi (umum di industri makanan cepat saji).
4. **Transnasional (*Transnational*):** Perusahaan tanpa "markas tunggal" mutlak di mana hampir seluruh aktivitas bernilai tambah dikoordinasikan secara global demi mengoptimalkan keunggulan komparatif tiap lokasi (*stateless corporation*).

Setiap strategi tersebut dipasangkan dengan empat pola **konfigurasi sistem informasi** (*Centralized, Duplicated, Decentralized, Networked*):
- **Centralized Systems:** Pengembangan dan operasional sistem dilakukan seluruhnya di negara asal.
- **Duplicated Systems:** Pengembangan dilakukan di kantor pusat, lalu perangkat lunak yang identik diduplikasi dan dioperasikan secara mandiri di unit luar negeri.
- **Decentralized Systems:** Setiap unit luar negeri merancang dan menjalankan solusi sistemnya sendiri sesuai kebutuhan lokal.
- **Networked Systems:** Pengembangan dan operasi sistem berlangsung secara terpadu dan kolaboratif lintas seluruh unit secara global.

![[si-k14-global-strategy-configs-08.png]]

> [!note]- Analisis Teknis Diagram: Gambar 15-3 Global Strategy and Systems Configurations
> 1. **Makna & Tujuan Diagram:** Memetakan kesesuaian (*fit*) antara strategi bisnis global perusahaan dengan arsitektur konfigurasi sistem informasi yang paling tepat mendukungnya.
> 2. **Komponen & Alur:** Matriks menyilangkan empat strategi (kolom) dan empat konfigurasi sistem (baris). Huruf **`X` besar** menandakan pola dominan (*dominant pattern*), sementara **`x` kecil** menandakan pola sekunder yang mulai berkembang (*emerging pattern*):
>    - *Domestic Exporter* → Dominan **Centralized (`X`)**, dengan kecenderungan **Decentralized (`x`)** di wilayah pemasaran lokal.
>    - *Multinational* → Dominan **Decentralized (`X`)**, dengan pergeseran menuju **Networked (`x`)**.
>    - *Franchiser* → Dominan **Duplicated (`X`)**, disertai komponen **Decentralized (`x`)**.
>    - *Transnational* → Dominan murni **Networked (`X`)**.
> 3. **Interpretasi Praktis:** Ketidaksesuaian strategi dan konfigurasi—misalnya perusahaan *Transnational* yang memaksakan sistem *Decentralized*—akan menyebabkan putusnya visibilitas rantai pasok dan pemborosan biaya koordinasi.
> 4. **Keterkaitan Konsep:** Menentukan pembagian peran antara pusat dan cabang dalam struktur tata kelola *Global CIO* serta pemisahan sistem inti vs lokal.

Dalam mengorganisasikan bisnis agar mampu bersaing di panggung global, perusahaan harus menata tiga prinsip dukungan organisasi:
1. Menempatkan aktivitas bernilai tambah di lokasi dengan **keunggulan komparatif (*comparative advantage*)** terbaik.
2. Mengelola tiga level struktur pendukung korporat (strategis, operasional regional, dan tim proyek lokal).
3. Membentuk posisi **Global CIO (*Chief Information Officer*)** guna mengoordinasikan arsitektur data, standar aplikasi, dan kebijakan TI di seluruh wilayah geografis.

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Implementasi Sistem Global & Isu Teknis Platform

### Mengelola Transisi & Memilih Sistem Inti vs Periferal

Perusahaan yang melakukan ekspansi internasional tanpa tata kelola SI terpadu sering jatuh pada kondisi **disorganisasi berskala global (*disorganization on a global scale*)**: divisi lokal membangun sistem yang tidak kompatibel, kantor pusat kesulitan menyusun laporan keuangan konsolidasi secara akurat, dan biaya operasional membengkak.

Solusi manajemennya adalah **tidak memaksakan standardisasi total atas seluruh sistem**, melainkan memilah proses bisnis mana yang harus dikonsolidasikan di tingkat global, regional, atau tetap dibiarkan lokal:

![[si-k14-local-regional-global-systems-09.png]]

> [!note]- Analisis Teknis Diagram: Gambar 15-4 Local, Regional, and Global Systems
> 1. **Makna & Tujuan Diagram:** Lingkaran konsentris yang membagi ruang lingkup bisnis (*Geographic Business Scope* di kiri) dan arsitektur sistem (*Business Systems Scope* di kanan) ke dalam tiga tingkatan prioritas berbagi (*sharing*).
> 2. **Komponen & Alur:**
>    - Lapisan terdalam (*Core*): **Global Core Business Processes** dipasangkan dengan **Global Core Systems** (hanya sistem inti paling krusial yang wajib dibagi dan distandarisasi penuh secara global).
>    - Lapisan tengah (*Middle*): **Regional Business Processes** dipasangkan dengan **Regional Coordinated Systems** (sistem yang dikoordinasikan secara parsial dalam wilayah regional tertentu).
>    - Lapisan terluar (*Outer*): **Local Business Processes** dipasangkan dengan **Local Option Systems** (sistem periferal yang tetap otonom di tiap negara sesuai kebutuhan/hukum lokal).
> 3. **Interpretasi Praktis:** Semakin bergerak dari sistem lokal menuju sistem global, **biaya keagenan dan biaya koordinasi (*agency & coordination costs*) meningkat**, sementara **biaya transaksi (*transaction costs*) menurun**. Oleh karena itu, strategi terbaik adalah menekan *agency costs* dengan cara **hanya membagikan segelintir sistem inti global** dan membiarkan sistem periferal berjalan di level regional/lokal.
> 4. **Keterkaitan Konsep:** Menjadi prinsip arsitektural dasar sebelum menyepakati persyaratan pengguna umum di lintas negara.

Empat langkah taktis membangun strategi sistem global adalah:
1. Menentukan **proses bisnis inti (*core business processes*)**.
2. Mengidentifikasi **sistem inti (*core systems*)** yang perlu dikoordinasikan secara terpusat.
3. Memilih pendekatan implementasi **inkremental evolusioner (*incremental, evolutionary approach*)** — menghindari pendekatan tambal sulam tidak terarah (*piecemeal*) maupun proyek raksasa serentak (*grand design*).
4. Menjelaskan manfaat nyata sistem secara transparan kepada seluruh unit luar negeri.

Untuk mengatasi penolakan cabang lokal dalam implementasi sistem global, manajemen menerapkan teknik **kooptasi (*cooptation*)** (membawa kelompok penolak ke dalam proses perancangan dan pengambilan keputusan tanpa menyerahkan kendali atas arah sistem inti) serta membentuk ***transnational centers of excellence*** (pusat keunggulan lintaskebangsaan yang menghimpun spesialis terbaik dari berbagai negara untuk mendefinisikan standar persyaratan, proses bisnis, pembaruan rilis perangkat lunak, dan koordinasi perubahan secara bertahap).

### Isu Teknis Platform, Konektivitas, & Lokalisasi Perangkat Lunak

Dari sisi rekayasa teknis, pembangunan sistem global menghadapi empat isu krusial:
1. **Platform Komputasi & Integrasi Sistem:** Mengintegrasikan beragam infrastruktur perangkat keras, sistem operasi, dan standar antarmuka antarnegara ke dalam arsitektur data yang seragam.
2. **Konektivitas (*Connectivity*):** Jaringan publik lintas negara sering kali tidak merata keandalannya; perusahaan menggunakan ***Virtual Private Networks (VPNs)*** berbasis Internet untuk menjaga keamanan komunikasi privat berbiaya lebih rendah dibanding jalur sewa khusus internasional, meskipun penetrasi PC dan *broadband* di negara berkembang masih menantang.
3. **Kesenjangan Infrastruktur Internet Global & Regulasi Konten:** Tingkat adopsi Internet antarnegara masih sangat timpang (lihat studi kasus *E-commerce Russian-Style* dengan dominasi pembayaran tunai akibat minimnya kepercayaan perbankan serta *South Korea's Restricted Internet* terkait kebijakan regulasi).

![[si-k14-internet-population-countries-10.png]]

> [!note]- Analisis Teknis Diagram: Gambar 15-5 Internet Population in Selected Countries
> 1. **Makna & Tujuan Diagram:** Grafik batang perbandingan persentase populasi pengguna Internet di berbagai negara untuk menggambarkan kesenjangan infrastruktur digital global.
> 2. **Komponen & Alur:** Sumbu horizontal mencantumkan 7 negara (*Norway, U.S.A., China, Brazil, Syria, Bolivia, Bangladesh*) dan sumbu vertikal menampilkan *Global Internet Penetration Rates* (0%–100%). Terlihat penetrasi sangat tinggi di negara maju (**Norway ~95%**, **U.S.A. ~89%**), menengah di negara berkembang besar (**China ~48%**, **Brazil ~43%**), dan rendah di beberapa wilayah lain (**Syria ~27%**, **Bolivia ~19%**, **Bangladesh ~7%**).
> 3. **Interpretasi Praktis:** Perusahaan global tidak dapat mengasumsikan semua cabang atau pelanggan memiliki akses konektivitas berkecepatan tinggi; rancangan arsitektur harus menyediakan mode cadangan atau sistem lokal yang tangguh terhadap *bandwidth* terbatas.
> 4. **Keterkaitan Konsep:** Memperkuat urgensi strategi konfigurasi hibrida (*Local Option Systems* vs *Global Core Systems*) dan penyesuaian perangkat lunak di tingkat lokal.

4. **Lokalisasi Perangkat Lunak (*Software Localization*):** Bukan sekadar menerjemahkan teks antarmuka ke bahasa setempat, melainkan mencakup penyesuaian konvensi budaya, mata uang, format tanggal/angka, aturan perpajakan lokal, tata letak membaca (*kanan-ke-kiri vs kiri-ke-kanan*), serta proses bisnis agar perangkat lunak berterima secara fungsional dan legal di negara tujuan.

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Latihan Soal Evaluasi Bab

> [!question]+ Bank Soal Interaktif & Evaluasi K14 (Manajemen Proyek & Sistem Global)
> **Sumber Soal:** Standar Evaluasi Bab (Arsip Folder Soal Belum Tersedia — mencakup 4 soal konsep & terminologi, 4 soal hitungan/tracing *Scoring Model*, *NPV/Payback*, *PERT Critical Path*, dan *Global Strategy Configuration*, serta 2 soal studi kasus desain esai lengkap dengan rubrik).
>
> 👉 **[Buka Bank Soal Interaktif K14 (HTML)](../Soal/K14_Manajemen_Proyek_dan_Sistem_Global_Soal.html)**

![[K14_Manajemen_Proyek_dan_Sistem_Global_Soal.html]]

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K14: Manajemen Proyek & Sistem Global</b>"]

    Root --> B1["<b>1. Manajemen & Seleksi Proyek</b>"]
    Root --> B2["<b>2. Risiko, Penjadwalan & Implementasi</b>"]
    Root --> B3["<b>3. Arsitektur & Strategi Sistem Global</b>"]
    Root --> B4["<b>4. Tata Kelola & Isu Teknis Global</b>"]

    B1 --> B1_1["<b>Kontrol & Tata Kelola Proyek</b><br/>- 5 variabel: Scope, Time, Cost, Quality, Risk<br/>- Runaway projects & 4 gejala kegagalan<br/>- Hierarki 4 lapis & IS Steering Committee"]
    B1 --> B1_2["<b>Seleksi & Nilai Bisnis Proyek</b><br/>- Analisis Portofolio: Risiko vs Manfaat<br/>- Scoring Model tertimbang & KPI<br/>- Capital Budgeting: Payback, ROI, NPV, IRR, ROPM"]

    B2 --> B2_1["<b>Dimensi Risiko & Perubahan</b><br/>- Ukuran, Struktur, Pengalaman Teknologi<br/>- Change Agent & User-Designer Gap<br/>- Kompleksitas BPR (gagal hingga 70%)"]
    B2 --> B2_2["<b>Alat Kontrol & Resistensi</b><br/>- Gantt Chart (kalender & beban staf)<br/>- PERT Chart (presedensi & jalur kritis)<br/>- Counterimplementation, Ergonomi & Sosioteknis"]

    B3 --> B3_1["<b>Arsitektur & Tantangan Global</b><br/>- 5 Lapisan Arsitektur SI Internasional<br/>- Business Drivers: Budaya vs Bisnis<br/>- Tantangan: Partikularisme & Transborder Data"]
    B3 --> B3_2["<b>Strategi & Konfigurasi Sistem</b><br/>- Domestic Exporter -> Centralized<br/>- Multinational -> Decentralized; Franchiser -> Duplicated<br/>- Transnational -> Networked & Global CIO"]

    B4 --> B4_1["<b>Strategi Inti vs Periferal</b><br/>- Core Global vs Regional vs Local Option<br/>- Trade-off: Agency Cost vs Transaction Cost<br/>- Evolusioner Inkremental & Kooptasi"]
    B4 --> B4_2["<b>Isu Teknis & Lokalisasi</b><br/>- Integrasi platform & konektivitas VPN<br/>- Kesenjangan penetrasi Internet global<br/>- Software Localization (bahasa, pajak, budaya)"]
```

[[#Daftar Isi & Navigasi Cepat Bab|↑ Kembali ke Daftar Isi]]

---

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K12_Membangun_Sistem_Informasi|K12: Membangun Sistem Informasi]] | **Index Matkul:** [[K1-K7|K1-K7: Sistem Informasi]] | **Status:** Akhir Seri Catatan (K14)
