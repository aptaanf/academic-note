
# 🚀 Triage Ujian: Bab 09 - Pemrograman Fungsional & Dasar Scala
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** First-Class Object, Pure Function, Sintaks Scala, EOP, dan Singleton Object

---

## 📌 Pengantar FP & First-Class Object — [WAJIB]

💡 **Inti dalam 2 kalimat:** Pemrograman Fungsional (FP) adalah paradigma yang menjadikan fungsi sebagai objek utama. Di sini, fungsi berstatus *First-Class Object* (warga kelas satu), artinya ==fungsi dapat disimpan dalam variabel, dilempar sebagai argumen parameter, atau dikembalikan sebagai hasil (*return*)==.

🧠 **Konteks Tambahan:** Berbeda dengan konsep berorientasi objek (OOP) di mana fungsi itu kaku dan harus terikat pada *class*. Dalam FP, fungsi sangat dinamis, portabel, dan *composable* (bisa dirakit seperti blok Lego untuk membentuk operasi yang besar).

🎯 **Prediksi Soal:** 
> [!question] Soal Ujian
> Apa implikasi nyata dari sebuah fungsi yang diperlakukan sebagai *First-Class Object*?
> **Jawaban:** Fungsi tersebut dapat di-assign (dimasukkan) ke sebuah variabel identifier, digunakan sebagai parameter, dan dijadikan nilai *return*.

---

## 📌 Fungsi Murni (Pure Function) vs Tidak Murni — [WAJIB]

💡 **Inti dalam 2 kalimat:** Fungsi murni (*Pure Function*) WAJIB memiliki dua sifat mutlak: **Deterministik** (input yang sama pasti menghasilkan output yang sama) dan **Tanpa Efek Samping / *No Side-Effects*** (tidak mengubah atau bergantung pada state/variabel luar). Jika fungsi terpengaruh oleh variabel eksternal, maka ia dicap sebagai fungsi kotor (*Impure*).

🔢 **Bedah Rumus Kilat:**
```scala
// PURE FUNCTION (Aman & Pasti)
def murni(a: Int): Int = { 3 * a + 5 }

// IMPURE FUNCTION (Kotor / Berbahaya)
var faktor = 3
def kotor(a: Int): Int = { faktor * a + 5 } // Error logika jika 'faktor' diubah orang lain!
````

🎯 **Prediksi Soal:**

[!question] Soal Ujian Manakah kriteria utama yang wajib dipenuhi agar sebuah fungsi disebut _Pure Function_? **Jawaban:** Fungsi tersebut bersifat deterministik dan tidak memiliki efek samping (_no side-effects_).

---

📌 Deklarasi Variabel & Fungsi di Scala — [WAJIB]

💡 **Inti dalam 2 kalimat:** Scala memiliki dua jenis variabel: **var** (_Mutable_ / nilainya bisa diubah) dan **val** (_Immutable_ / nilainya konstan/paten). Untuk mendeklarasikan fungsi, gunakan kata kunci `def` dan ==wajib menyertakan tanda sama dengan (`=`) sebelum blok kurung kurawal==.

🔢 **Bedah Rumus Kilat:**

```
var umur = 20 // Bisa diubah (Mutable)
val phi = 3.14 // PATEN tidak bisa diubah (Functional Programming sangat wajib pakai ini)

// Deklarasi fungsi di Scala (Perhatikan tanda = )
def kuadrat(x: Int): Int = { x * x }
```

🧠 **Konteks Tambahan:** Scala sangat sakti karena nilai kembalian (_return value_) dari fungsi adalah hasil ekspresi di baris terakhir. Anda ==tidak perlu dan tidak disarankan menulis kata `return`==.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Tipe deklarasi variabel apa yang digunakan jika Anda ingin nilainya tidak dapat diubah (konstan) di Scala? **Jawaban:** `val` (Immutable).

---

📌 Expression-Oriented (IF & MATCH) — [PENTING]

💡 **Inti dalam 2 kalimat:** Scala mendukung _Expression-Oriented Programming_ (EOP), artinya blok kontrol seperti `if-else` atau `match` bisa memuntahkan nilai langsung ke dalam variabel. Struktur `match` adalah versi modern dan canggih dari _switch-case_ di bahasa C/Java.

🔢 **Bedah Rumus Kilat:**

```
// IF yang me-return nilai langsung ke variabel
val nilaiAbsolut = if (a > 0) a else -a

// MATCH (Switch-case ala Scala)
val hasil = x match {
  case 0 => "Nol"
  case 1 => "Satu"
  case _ => "Lainnya" // Default!
}
```

🎯 **Prediksi Soal:**

[!question] Soal Ujian Dalam struktur kendali `match` di Scala, apa fungsi dari sintaks `case _ =>` ? **Jawaban:** Berfungsi sebagai klausa _default_ (hanya akan dijalankan jika semua kasus nilai di atasnya tidak ada yang cocok).

---

📌 Perulangan FOR & Generator — [PENTING]

💡 **Inti dalam 2 kalimat:** Perulangan `while` di Scala sintaksnya sama persis dengan C/Java. Namun, perulangan `for` merombak total gaya lamanya dengan menggunakan ==simbol Generator (`<-`)== untuk mengambil rentang nilai dari sebuah _range_ (himpunan angka) secara _lazy_ (dihasilkan hanya saat diminta mesin).

🔢 **Bedah Rumus Kilat:**

```
for (a <- 1 to 4) {
  println("Angka: " + a)
}
```

---

📌 Object & Entry Point (Fungsi Main) — [WAJIB]

💡 **Inti dalam 2 kalimat:** Scala tidak menggunakan `public class static` untuk membuat pintu masuk program. Sebagai gantinya, Scala menggunakan arsitektur **object** (_Singleton_ / wujud tunggal), di mana fungsi utamanya harus bernama `main` dengan tipe kembalian wajib berupa `Unit`.

🔢 **Bedah Rumus Kilat:**

```
object ProgramUtama {
  def main(args: Array[String]): Unit = {
    println("Hello, World!")
  }
}
```

🧠 **Konteks Tambahan:** Tipe `Unit` di Scala memiliki makna yang sama persis dengan `void` di C++/Java. Ini artinya, fungsi `main` murni hanya mengeksekusi instruksi di layar, dan tidak me-return nilai hitungan matematika apa pun ke memori komputer.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Apa makna kata kunci `Unit` pada deklarasi titik masuk `def main` di Scala? **Jawaban:** Menandakan tipe kembalian yang setara dengan `void` (fungsi hanya menjalankan aksi, tidak mengembalikan nilai/data).

---

[!abstract] 🗺️ PETA KONSEP SINGKAT: PONDASI SCALA **Paradigma Berubah:** Berhenti berfokus pada class, mulailah menjadikan fungsi sebagai pahlawan utama (**First-Class Object**). ⬇️ **Aturan Kesucian:** Fungsi-fungsi utama ini wajib bersifat **murni (pure)**, di mana ia tidak boleh terpengaruh oleh variabel di luar dirinya (bebas efek samping). ⬇️ **Senjata Sintaks (Scala):** Kunci data Anda dengan tipe **val** (immutable). Buat fungsi menggunakan **def** tanpa perlu embel-embel kata `return`. ⬇️ **Logika EOP:** Tangkap hasil keputusan logika secara elegan langsung ke dalam variabel menggunakan ekspresi `val x = if(...)` atau pencocokan pola `match`. ⬇️ **Eksekusi:** Bungkus seluruh algoritma canggih tersebut ke dalam wadah tunggal **object**, lalu jalankan programnya lewat pintu **def main(args: Array[String]): Unit**.

---

[!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan dalam 30 Menit!)

1. **Perbedaan Mutlak Variabel:** `val` = Immutable (paten/tidak bisa diubah). `var` = Mutable (dapat diubah-ubah).
2. **Dua Syarat Pure Function:** Harus **Deterministik** (input sama = output pasti sama) dan **Tanpa Efek Samping** (tidak mengubah atau membaca variabel dari lingkungan luar).
3. **Anatomi Fungsi Scala:** Wajib ada tanda **sama dengan (****=****)** sebelum tubuh fungsi. Contoh: `def tambah(a: Int): Int = { a + 5 }`.
4. **Tanda Garis Bawah di Match:** Idiom sakti `case _ =>` berfungsi sebagai penampung jalan terakhir / _Default_ (seperti `default:` pada switch-case).
5. **Pengganti Class Static & Void:** Program Scala dijalankan di dalam **object**, dan fungsi utamanya (`main`) wajib bertipe kembalian **Unit** (pengganti _void_).

---

[!warning] ⚠️ JEBAKAN UJIAN (Hati-hati!)

- **Refleks Menulis** **return****:** Di soal _tracing_ / melengkapi kode, ingat bahwa Scala otomatis menjadikan baris kode terakhir di fungsi sebagai nilai _return_. Jangan tulis kata `return` karena itu gaya Java kuno!
- **Lupa Tanda Sama Dengan (=):** Jika dosen menjebak dengan kode `def kali(x: Int) { x * 2 }`, jawablah bahwa ini adalah **ERROR**. Wajib ada sama dengan: `def kali(x: Int) = { x * 2 }`.
- **Terkecoh Ciri Impure Function:** Sebuah fungsi matematika bisa saja sekilas terlihat murni, tapi jika ternyata ia memanggil fungsi cetak layar `println()` di dalamnya, atau membaca nilai `var` yang dideklarasikan di luar fungsi, maka fungsi itu langsung gugur dan disebut **Impure Function**!
# 🚀 Triage Ujian: Bab 10 - Higher Order Function (HOF)
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** Pengantar HOF, Map, Filter, Reduce, dan Chaining


---

## 📌 Pengantar & Definisi HOF — [WAJIB]

💡 **Inti dalam 2 kalimat:** HOF adalah fungsi "super" yang memiliki kemampuan unik: ia bisa menerima fungsi lain sebagai parameter *input*, ATAU mengembalikan fungsi sebagai hasil *output*. Hal ini bisa terjadi karena di Scala, fungsi memiliki status istimewa sebagai *First-Class Object*.

🧠 **Konteks Tambahan:** Di bahasa kuno (seperti Java lama), fungsi itu kaku dan menempel pada class. Dalam Pemrograman Fungsional, Anda bisa memegang fungsi itu, menyimpannya di variabel, dan melemparnya ke fungsi lain layaknya Anda melempar angka.

🖼️ **Analisis Visual Cepat:** Slide pembuka menampilkan foto mahasiswa yang sedang fokus *coding*. Makna tersiratnya jelas: materi ini 100% tentang praktik dan logika algoritma, bukan teori hafalan panjang.

🎯 **Prediksi Soal:** 
> [!question] Soal Ujian
> Sebutkan 2 kriteria utama yang membuat sebuah fungsi disebut *Higher Order Function*!
> **Jawaban:** Jika fungsi tersebut memanggil fungsi lain sebagai parameter, atau mengembalikan fungsi sebagai hasil (*return*).

---

## 📌 Fungsi sebagai Parameter & Anonymous Function — [WAJIB]

💡 **Inti dalam 2 kalimat:** Anda bisa melempar variabel fungsi (contoh: rumus `dobelGaji`) langsung ke dalam mesin bawaan Scala seperti `.map()`. Untuk mempercepat waktu *coding*, gunakan Fungsi Anonim (*lambda*) tanpa nama menggunakan panah `=>` atau idiom super ringkas garis bawah `_`.

🔢 **Bedah Rumus Kilat:**
```scala
val gaji = Seq(20000, 70000)
// 1. Sintaks Fungsi Anonim Biasa
gaji.map(x => x * 2) 
// 2. Sintaks Idiomatik (Paling Sering Dipakai)
gaji.map(_ * 2) 
````

- `map` = Mesin HOF penerima fungsi.
- `_` = Simbol sakti pengganti variabel sementara (mewakili _setiap_ elemen secara bergantian).
- `* 2` = Operasi yang akan dilakukan pada elemen tersebut.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Ubah kode `data.map(x => x * 2)` menjadi bentuk _idiomatically Scala_ yang paling ringkas! **Jawaban:** `data.map(_ * 2)`.

---

📌 Mengembalikan Fungsi (Function as Return) — [PENTING]

💡 **Inti dalam 2 kalimat:** HOF bisa bekerja seperti "Pabrik Cetak". Ia menerima pengaturan awal (misal: faktor pengali), lalu memproduksi dan me-_return_ sebuah **fungsi baru** yang sudah terkalibrasi untuk Anda pakai.

🔢 **Bedah Rumus Kilat:**

```
def createMultiplier(factor: Int): Int => Int = {  
	(x: Int) => x * factor 
}
```

- `factor: Int` = Parameter setelan pabrik.
- `Int => Int` = Tipe ==_return_== wajib yang mengisyaratkan bahwa "Saya tidak menghasilkan angka, saya menghasilkan FUNGSI baru".

🧠 **Konteks Tambahan:** Ini membunuh keharusan menulis kode berulang. Anda cukup bikin satu pabrik `createMultiplier`, lalu bisa mencetak fungsi `kaliDua`, `kaliTiga`, hanya dengan memasukkan angka `factor` yang berbeda.

---

📌 HOF :: Map (Pemetaan Data) — [WAJIB]

💡 **Inti dalam 2 kalimat:** `Map` digunakan untuk mengubah wujud _setiap_ elemen dalam koleksi menggunakan rumus yang diberikan. Aturan mutlak `Map`: ==Jumlah elemen _output_ pasti sama persis dengan jumlah elemen _input_==.

🧠 **Konteks Tambahan:** Ini adalah pengganti _for-loop_ paling elegan. Ia mengeksekusi perubahan ke seluruh isi wadah secara serentak, lalu mengemasnya kembali menjadi tipe _List_ / koleksi yang utuh.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Apa _output_ dari eksekusi kode `Seq(2, 3, 4).map(_ * 2)`? **Jawaban:** `List(4, 6, 8)`.

---

📌 HOF :: Filter (Penyaringan) — [WAJIB]

💡 **Inti dalam 2 kalimat:** `Filter` bertugas menyaring elemen koleksi, di mana fungsi di dalamnya wajib menghasilkan nilai _Boolean_ (True/False). Hanya elemen yang lolos syarat (_True_) yang akan dimasukkan ke koleksi baru.

🔢 **Bedah Rumus Kilat:**

```
val data = Seq(2, 3, 4, 5)
var result = data.filter(_ % 2 == 0)
```

- `_` = Elemen yang sedang dicek.
- `% 2 == 0` = Operasi pengecekan Boolean (Apakah ini angka genap?).

🧠 **Konteks Tambahan:** Mirip saringan teh, `filter` membuang "ampas" (data _False_). Akibatnya, jumlah elemen _output_ biasanya lebih sedikit dari _input_-nya.

🎯 **Prediksi Soal:**

[!question] Soal Ujian HOF apa yang paling tepat untuk mencari semua nama yang berawalan "John" dari dalam `Seq`? **Jawaban:** Menggunakan `filter(x => x.startsWith("John"))`.

---

📌 HOF :: Reduce (Agregasi) — [WAJIB]

💡 **Inti dalam 2 kalimat:** `Reduce` digunakan untuk merangkum atau meleburkan seluruh elemen dalam koleksi secara beruntun. Keunikan utamanya: ==_Output_ akhirnya bukan lagi berbentuk koleksi/List, melainkan HANYA 1 nilai tunggal==.

🔢 **Bedah Rumus Kilat:**

```
var sum = data.reduce(_ + _)
```

- `_` (kiri) = Penampung total sementara (bola salju).
- `_` (kanan) = Elemen selanjutnya yang akan ditabrakkan.
- `+` = Aksi leburannya (dijumlahkan semua).

🧠 **Konteks Tambahan:** Membunuh gaya _coding_ lama di mana Anda harus mendeklarasikan variabel `total = 0` lalu melakukan `total += x` di dalam _looping_.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Jika ada kode `Seq(2, 3, 4, 5).reduce((x,y) => x max y)`, apa hasil akhirnya? **Jawaban:** `5` (Karena operasinya adalah mencari nilai maksimum dari seluruh rentetan elemen).

---

📌 Manfaat HOF & Komposisi (Chaining) — [WAJIB]

💡 **Inti dalam 2 kalimat:** HOF memungkinkan kita merangkai fungsi layaknya pipa air (_chaining_ / sekuensial), di mana hasil fungsi pertama otomatis menjadi _input_ fungsi kedua. Ini sangat membasmi _boilerplate code_ (kode panjang yang diketik berulang-ulang).

🔢 **Bedah Rumus Kilat:**

```
// Contoh: Jumlah total kuadrat bilangan genap
val res = dt.filter(_ % 2 == 0).map(x => x*x).reduce(_ + _)
```

- `filter` = Pipa 1: Saring ambil genapnya saja.
- `map` = Pipa 2: Kuadratkan yang genap tersebut.
- `reduce` = Pipa 3: Leburkan/jumlahkan semua kuadratnya jadi 1 angka mutlak.

---

📌 Diskusi Kelas (Tantangan Praktikum) — [SKIP JIKA MEPET]

💡 **Inti dalam 2 kalimat:** Kumpulan 3 soal kasus yang memaksa Anda berpikir menggunakan pipa "Filter → Map → Reduce" tanpa menyentuh _for-loop_ sama sekali.

🧠 **Konteks Tambahan:** Hanya dikerjakan jika Anda ingin melancarkan insting menulis HOF berantai di kertas ujian.

---

[!abstract] 🗺️ PETA KONSEP SINGKAT: ALUR PIPA HOF **Akar Masalah:** Memutar data dengan _for-loop_ itu panjang dan rawan _error_. ⬇️ **Solusi:** Gunakan fungsi yang bisa dimasukkan rumus (_Higher Order Function_). ⬇️ **Tahap 1 (Saring/Filter):** Masukkan data mentah ke `filter()`. Buang elemen yang berstatus _False_. ⬇️ **Tahap 2 (Ubah/Map):** Sisa data yang bersih diteruskan ke `map()`. Tiap elemen diubah rumusnya (contoh: dikali dua). ⬇️ **Tahap 3 (Lebur/Reduce):** Data yang wujudnya sudah berubah seragam dimasukkan ke `reduce()`, diakumulasi menjadi **1 Jawaban Mutlak**.

---

[!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan dalam 30 Menit!)

1. **Definisi Mutlak HOF:** Fungsi adalah HOF JIKA ia **menerima fungsi** sebagai parameter masukan, ATAU ia **menghasilkan fungsi** baru.
2. **Sifat Output** **Map****:** Ukuran data _Output_ akan SAMA PERSIS dengan ukuran data _Input_ (Berfungsi mengubah wujud nilai).
3. **Sifat Output** **Reduce****:** Menelan seluruh _List_ dan hasil akhirnya HANYA berupa **1 Nilai Tunggal**.
4. **Sintaks Anonim (Idiomatik):** Hafalkan mati penggunaan garis bawah (`_`). Jika Anda melihat `x => x + 5`, itu setara dengan `_ + 5`.
5. **Urutan Pipa Terbaik:** Jika diminta membuat fungsi gabungan sekuensial, urutan logika yang paling efisien memori adalah: **Buang sampah dulu (Filter) ➡️ Ubah wujud datanya (Map) ➡️ Lebur jadi total (Reduce)**.

---

[!warning] ⚠️ JEBAKAN UJIAN (Hati-hati!)

- **Terbalik Antara Map dan Filter:** Untuk membuang data yang bukan kelipatan dua, jangan gunakan `map(_ % 2 == 0)`. `Map` tidak bisa membuang data, ia malah akan menghasilkan koleksi berisi `List(True, False, True)`. Wajib gunakan `filter`!
- **Gagal Paham Return Type** **Int => Int****:** Jika dosen bertanya apa makna tipe data ini, JANGAN dijawab "menghasilkan Integer". Jawaban yang mutlak benar adalah: "Fungsi tersebut ==menghasilkan/mereturn sebuah fungsi baru== yang memproses Integer".
# 🚀 Triage Ujian: Pekan 11 - Higher Order Function ++ (Lanjutan)
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** `foreach`, `sorting`, `groupBy`, Manipulasi `HashMap`, dan Manipulasi `String`

---

## 📌 Perbedaan Mutlak `foreach` vs `map` — [WAJIB]

💡 **Inti dalam 2 kalimat:** `foreach` digunakan untuk menerapkan (mengaplikasikan) sebuah aksi ke masing-masing elemen koleksi, ==tetapi tidak menghasilkan atau me-return koleksi data yang baru==. Berbeda 180 derajat dengan `map` yang menghasilkan *List* baru, `foreach` murni digunakan untuk melakukan eksekusi akhir seperti mencetak ke layar (`print`).

🔢 **Bedah Rumus Kilat:**
```scala
val dt = List(2, 5, 3)

// 1. MAP: Menghasilkan wujud data baru List(4, 25, 9)
dt.map(x => x * x) 

// 2. FOREACH: Hanya mencetak ke layar, tidak bisa ditampung di variabel
dt.foreach(x => print(x * x)) 
````

- `map` = Mengubah wujud elemen dan mengembalikannya ke dalam _List_.
- `foreach` = Menerapkan aksi tanpa peduli hasil (_return_ bertipe `Unit`).

🧠 **Konteks Tambahan:** Saat Anda merangkai pipa panjang (Filter → Map), `foreach` selalu menjadi titik ujung pembuangan akhir. Jangan pernah menulis `val hasil = data.foreach(...)` karena variabel `hasil` akan kosong.

🔗 **Koneksi:** Setelah paham cara memuntahkan data ke layar, mari kita pelajari cara agar data tersebut keluar dalam keadaan rapi dan terurut.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Apa perbedaan mendasar antara HOF `map` dan `foreach` dalam mengolah sebuah `List`? **Jawaban:** `map` mengembalikan koleksi data baru hasil modifikasi, sedangkan `foreach` tidak mengembalikan data apa pun (hanya mengeksekusi aksi/efek samping).

---

📌 Tiga Senjata Pengurutan (Sorting) — [WAJIB]

💡 **Inti dalam 2 kalimat:** Scala menggantikan kerumitan algoritma _Bubble Sort_ kuno dengan 3 HOF praktis: `sorted` (urut standar otomatis), `sortBy` (urut berdasar kriteria properti tertentu), dan `sortWith` (urut dengan rumus pembanding kustomisasi bebas).

🔢 **Bedah Rumus Kilat:**

```
val dt = List(5, 3, 1, 4, 2)
val buah = List("pisang", "apel")

// 1. Standar (Kecil ke Besar / A-Z)
dt.sorted 

// 2. Kriteria Spesifik (Misal: urut berdasarkan panjang huruf)
buah.sortBy(_.length) 

// 3. Kustom (Misal: urut dari Besar ke Kecil / Descending)
dt.sortWith(_ > _) 
```

- `_ > _` = Syarat mutlak pengurutan terbalik (_descending_). Jika elemen kiri lebih besar dari kanan, taruh di awal.

🧠 **Konteks Tambahan:** `sortWith(_ > _)` adalah rumus yang paling sering keluar saat ujian jika dosen meminta Anda mengurutkan angka terbesar di depan.

🔗 **Koneksi:** Data sudah terurut. Sekarang, bagaimana jika kita ingin mengelompokkan data yang mirip ke dalam folder-folder terpisah?

🎯 **Prediksi Soal:**

[!question] Soal Ujian Tuliskan satu baris kode untuk mengurutkan `List(10, 2, 8)` dari angka terbesar ke terkecil! **Jawaban:** `List(10, 2, 8).sortWith(_ > _)`.

---

📌 HOF `groupBy` & `HashMap` (Pengelompokan) — [WAJIB]

💡 **Inti dalam 2 kalimat:** `groupBy` mengelompokkan elemen koleksi ke dalam kategori-kategori berdasarkan rumus yang Anda berikan (contoh: genap/ganjil). Keunikan mutlaknya: Hasil akhir dari `groupBy` bukanlah `List` biasa, melainkan sebuah **HashMap** (Struktur data berpasangan: Kunci → Nilai).

🔢 **Bedah Rumus Kilat:**

```
val dt = List(1, 2, 3, 4, 5)

// Mengelompokkan berdasar sisa bagi 2 (Genap atau Ganjil)
dt.groupBy(_ % 2)

// OUTPUT: 
// HashMap( 0 -> List(2, 4), 1 -> List(1, 3, 5) )
```

- `0` dan `1` = Kunci (_Key_).
- `List(...)` = Nilai yang dikandung kunci tersebut (_Value_).

🧠 **Konteks Tambahan:** Ini adalah alat analitik yang sangat tangguh, mirip fitur _Group By_ di SQL atau _Pivot Table_ di Excel. Sangat krusial jika disuruh menghitung frekuensi angka yang kembar.

🔗 **Koneksi:** Karena wujud datanya berubah menjadi `HashMap` (pasangan), kita butuh teknik baru untuk mengurutkannya.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Apa tipe struktur data yang dikembalikan (_return type_) dari fungsi `groupBy`? **Jawaban:** `HashMap` (atau `Map` berpasangan Key -> Value).

---

📌 Manipulasi `HashMap` (Sort by Key & Zip) — [PENTING]

💡 **Inti dalam 2 kalimat:** Sebuah `HashMap` acak tidak bisa langsung diurutkan; Anda wajib menjadikannya _Sequence_ dulu dengan `.toSeq`. Selain itu, jika Anda punya dua `List` terpisah dan ingin menyatukannya menjadi `Map`, gunakan perintah `.zip`.

🔢 **Bedah Rumus Kilat:**

```
// 1. Mengurutkan Map berdasarkan Kunci (Key)
nilaiMutu.toSeq.sortWith(_._1 < _._1)

// 2. Menjahit 2 List menjadi 1 HashMap (Zip)
val kota = List("Bogor", "Jakarta")
val kode = List(1, 4)
val mapGabungan = (kota zip kode).toMap
```

- `_._1` = Simbol pemanggil elemen Kunci (_Key_) pada pasangan Map.
- `_._2` = Simbol pemanggil elemen Nilai (_Value_).
- `zip` = Ritsleting yang menggabungkan elemen berindeks sama dari 2 List berbeda.

🧠 **Konteks Tambahan:** Mengetahui cara memanggil elemen `_._1` dan `_._2` adalah kunci lulus jika soal meminta Anda mencetak Map dengan _custom format_.

🔗 **Koneksi:** Mari kita terapkan seluruh fungsi HOF canggih ini ke dalam tipe data Teks (String).

🎯 **Prediksi Soal:**

[!question] Soal Ujian Diberikan `List` nama barang dan `List` harga. Perintah apa yang dipakai untuk menyatukan keduanya menjadi pasangan `Map`? **Jawaban:** Menggunakan `(listNama zip listHarga).toMap`.

---

📌 HOF untuk String & Trik Anagram — [PENTING]

💡 **Inti dalam 2 kalimat:** Di Scala, String (teks) dianggap layaknya _List_ karakter, sehingga semua HOF bisa diterapkan padanya (`reverse`, `split`, `contains`, `toUpperCase`). Trik paling jenius untuk mencari kata **Anagram** (misal: "satu" dan "tuas") adalah dengan menjadikan urutan alfabet hurufnya sebagai Kunci (_Key_) di dalam `groupBy`.

🔢 **Bedah Rumus Kilat:**

```
val L = List("listen", "silent", "dear", "read")

// Trik Anagram Sakti:
L.groupBy(_.toLowerCase.sorted)
```

- `.toLowerCase.sorted` = Jika "listen" dan "silent" diurutkan hurufnya per karakter, keduanya akan sama-sama berubah wujud menjadi kunci `"eilnst"`. Maka, mereka otomatis masuk ke grup yang sama!

🧠 **Konteks Tambahan:** Memanipulasi teks dengan HOF menghindarkan Anda dari penggunaan indeks _substring_ manual yang menyiksa di C++ atau Java.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Fungsi bawaan String manakah yang digunakan untuk memecah sebuah kalimat panjang menjadi daftar potongan kata berdasarkan spasi? **Jawaban:** `.split(" ")`.

---

📌 Latihan Kasus (Diskusi Kelas) — [SKIP JIKA MEPET]

💡 **Inti dalam 2 kalimat:** Tantangan _coding_ di akhir _slide_ menyuruh Anda menghitung frekuensi kemunculan angka dan mencari jumlah faktor pembagi. Ini dirancang untuk mengetes intuisi Anda merangkai rantai `groupBy` dan `map`.

🧠 **Konteks Tambahan:** Trik cepat hitung frekuensi: Lakukan `dt.groupBy(x => x)` sehingga angka yang kembar kumpul jadi satu kunci, lalu petakan ukurannya dengan `.mapValues(_.length)` atau `.map(x => (x._1, x._2.length))`.

---

[!abstract] 🗺️ PETA KONSEP SINGKAT: ALUR PIPA HOF LANJUTAN **Level Dasar:** Kita sudah punya data yang lolos dari `map` dan `filter`. ⬇️ **Level Menengah (Sorting):** Butuh urutan yang rapi? Gunakan `sorted` (biasa), `sortBy` (berdasar kriteria tertentu), atau `sortWith` (pembandingan kustom dari terbesar ke terkecil). ⬇️ **Level Lanjut (Grouping):** Butuh pengelompokan kembar / frekuensi? Lempar ke `groupBy`. Wujud data otomatis berevolusi dari _List_ biasa menjadi `HashMap` (Kunci -> Nilai). ⬇️ **Level Manipulasi Akhir:** Jika berbentuk _Map_, urutkan kuncinya menggunakan bantuan `.toSeq`. ⬇️ **Level Eksekusi Terminal:** Tutup seluruh rantai pemrosesan data dengan `.foreach(println)` untuk memuntahkan datanya ke layar komputer pengguna.

---

[!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan dalam 30 Menit!)

1. **map** **vs** **foreach****:** `map` = mereturn _List_ modifikasi. `foreach` = HANYA mengeksekusi aksi (mereturn `Unit` kosong).
2. **Sintaks Mutlak Sort Descending:** Hafalkan `sortWith(_ > _)`. Ini pasti keluar jika dosen meminta urutan angka dari besar ke kecil.
3. **Output Mutlak** **groupBy****:** Ingat mati-mati bahwa `groupBy` melahirkan struktur **HashMap**, BUKAN _Sequence_/_List_ biasa.
4. **Trik Membaca Key & Value Map:** Saat _Map_ diubah ke bentuk _Sequence_, Anda memanggil _Key_ dengan ganjil **_._1** dan _Value_ dengan genap **_._2**.
5. **Penggabungan 2 List:** Menggunakan ritsleting **zip**. Rumusnya `(listSatu zip listDua).toMap`.

---

[!warning] ⚠️ JEBAKAN UJIAN (Hati-hati!)

- **Menyimpan hasil** **foreach** **ke Variabel:** Jika soal menjebak dengan kode `val hasil = data.foreach(x => x * 2)`, lalu ditanya apa isi dari `hasil`, JANGAN dijawab dengan daftar angka! Jawaban yang benar adalah `Unit` (kosong), karena `foreach` tidak menampung wujud modifikasi data.
- **Lupa** **.toSeq** **saat Mengurutkan Map:** `HashMap` adalah tipe data acak yang tidak peduli urutan. Ia tidak bisa langsung ditempel perintah `sortWith`. Anda WAJIB mengubahnya dulu menjadi `toSeq` sebelum mengurutkan!


# 🚀 Triage Ujian: Bab 12 - Struktur Data & Container
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** Array, List, Operator `::`, dan Fungsi Rekursif Koleksi

---

## 📌 Konsep Struktur Data vs Container — [PENTING]

💡 **Inti dalam 2 kalimat:** Struktur data adalah pondasi teori tentang cara mengatur dan menyimpan data di memori secara efisien [1]. Sedangkan *Container* adalah struktur data abstrak yang sudah diimplementasikan dan siap pakai di dalam *library* bahasa pemrograman (seperti `List` atau `Set` di Scala) [2].

🧠 **Konteks Tambahan:** Mengapa harus pakai Container bawaan? Karena mereka sudah dirancang sangat efisien dan skalabel [3]. Anda tidak perlu merakit roda dari nol; kode jadi lebih bersih dan mudah dipelihara [3].

🔗 **Koneksi:** Mari kita lihat wujud nyata struktur data paling dasar yang dibungkus di Scala: Array.

🎯 **Prediksi Soal:** 
> [!question] Soal Ujian
> Apa perbedaan mendasar antara struktur data dan *container*?
> **Jawaban:** Struktur data adalah konsep teoritis pengaturannya, sedangkan *container* adalah wujud pustaka bawaan bahasa pemrograman yang siap digunakan [1, 2].

---

## 📌 Array & Sifat Mutlaknya — [WAJIB]

💡 **Inti dalam 2 kalimat:** Array adalah koleksi data berukuran **tetap** (tidak bisa memanjang otomatis) dan bersifat **Mutable** (nilainya bisa diubah kapan saja) [4]. Elemennya wajib memiliki tipe data yang seragam dan diakses menggunakan kurung biasa `( )` [4, 5].

🔢 **Bedah Rumus Kilat:**
```scala
val nums = Array(1, 2, 3)
// Mengubah elemen indeks ke-2 (angka 3) menjadi 10
nums(2) = 10 
// Membuat Array berisi 5 angka nol
val zeros = Array.fill(5)(0) 
````

🧠 **Konteks Tambahan:** Di Scala, Array terintegrasi dengan gaya fungsional. Anda bebas menyiksa Array menggunakan `map`, `filter`, dan `sorted`. Pola efisiensi terbaik: Saring dulu datanya, urutkan, baru diubah wujudnya (Filter ➡️ Sorted ➡️ Map).

🔗 **Koneksi:** Sifat Mutable Array sangat berbahaya bagi integritas Pemrograman Fungsional murni. Oleh karena itu, kita butuh `List`.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Manakah di antara berikut yang BUKAN merupakan karakteristik dari struktur data `Array` di Scala? **Jawaban:** Bersifat _Immutable_ (Itu salah, karena Array murni bersifat _Mutable_ / bisa diubah).

---

📌 Struktur Data `List` — [WAJIB]

💡 **Inti dalam 2 kalimat:** List adalah koleksi linear yang secara bawaan bersifat **Immutable** (nilainya dikunci mati, tidak bisa diubah setelah dibuat). Sebuah List yang kosong mutlak direpresentasikan dengan kata kunci **Nil**.

🔢 **Bedah Rumus Kilat:**

```
val bil1 = List(1, 2, 3)
// bil1(0) = 10 // INI AKAN ERROR (Immutable) [7]
val gabung = bil1 ++ List(4, 5) // Menggabungkan 2 List [8]
val tambahBelakang = bil1 :+ 9 // Membuat list baru dgn tambahan 9 di belakang [8]
```

🧠 **Konteks Tambahan:** Karena Immutable, saat Anda "menambahkan" elemen ke List, Scala sebenarnya tidak menyentuh memori List lama, melainkan langsung mencetak List baru. Ini menjamin _no side-effects_ (tidak ada kerusakan data).

🔗 **Koneksi:** Jika List tidak bisa memakai _looping_ indeks biasa untuk diubah, lalu bagaimana cara memprosesnya? Jawabannya ada pada operator `::`.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Apa _output_ yang dihasilkan jika Anda mencoba mengeksekusi `nums(2) = 10` pada sebuah objek bertipe `List`? **Jawaban:** Terjadi ERROR kompilasi karena `List` di Scala bersifat _Immutable_ dan tidak mendukung _assignment_ nilai baru pada indeksnya.

---

📌 Operator `::` (Head & Tail) — [WAJIB]

💡 **Inti dalam 2 kalimat:** Secara internal, List dibentuk sebagai _Linked List_ yang selalu bisa dipenggal menjadi dua bagian: **head** (satu buah elemen paling depan) dan **tail** (sisa buntut List di belakangnya). Operator `::` digunakan untuk menjahit atau memenggal kedua bagian ini.

🔢 **Bedah Rumus Kilat:**

```
val head :: tail = List(5, 3, 1)
// Hasil head = 5 (Bertipe Int)
// Hasil tail = List(3, 1) (Bertipe List utuh)
```

🧠 **Konteks Tambahan:** Hati-hati! Jika List Anda cuma berisi satu angka misal `List(5)`, maka `head`-nya adalah `5`, dan `tail`-nya adalah `Nil` (List kosong). Ini adalah bahan bakar utama untuk membuat fungsi perulangan (rekursif).

🔗 **Koneksi:** Mari masukkan pemenggalan `head` dan `tail` ini ke dalam blok pola rekursif.

🎯 **Prediksi Soal:**

[!question] Soal Ujian Jika terdapat pernyataan `val h::t = List(10, 20, 30)`, apakah nilai atau isi dari variabel `t`? **Jawaban:** `List(20, 30)`.

---

📌 Fungsi Rekursif pada List — [WAJIB]

💡 **Inti dalam 2 kalimat:** Saat Anda tidak bisa / tidak diizinkan memakai HOF, List dapat diproses menggunakan rekursi (fungsi yang memanggil dirinya sendiri) dengan bantuan _Pattern Matching_. Kasus berhentinya (_Base Case_) selalu ditandai dengan `Nil`, sementara pengulangannya memecah `head::tail`.

🔢 **Bedah Rumus Kilat:**

```
def jumlah(L: List[Int]): Int = L match {
  case Nil => 0 // REM! Berhenti dan return 0 jika List habis [9]
  case head :: tail => head + jumlah(tail) // Hitung kepala, proses sisa buntutnya [9]
}
```

🧠 **Konteks Tambahan:** List terus-menerus memotong kepalanya, mengolah angka tersebut, lalu melemparkan buntutnya kembali ke mesin fungsi sampai buntut tersebut benar-benar habis (`Nil`). Ini adalah satu-satunya cara "looping" yang suci di dalam FP murni.

🔗 **Koneksi:** Logika rekursi ini juga bisa dipasangi `if-else` untuk melakukan operasi filter, misalnya hanya menjumlahkan angka genap.

---

📌 Latihan Rekursi Lanjutan & Diskusi — [SKIP JIKA MEPET]

💡 **Inti dalam 2 kalimat:** Jika ingin mencari nilai pakai rekursif (_Linear Search_), potong kepalanya, cek apakah kepala sama dengan angka yang dicari. Jika beda, lanjutkan pencarian di bagian `tail`. Tantangan akhir seperti _Merge Sort_ digunakan untuk melatih insting rekursi di lab.

---

[!abstract] 🗺️ PETA KONSEP SINGKAT: ALUR KONTAINER **Masalah Tradisional:** Variabel biasa hanya bisa menyimpan satu nilai. ⬇️ **Solusi 1 (Array):** Buat laci-laci berukuran tetap yang isinya bisa kita ubah/tukar kapan saja (**Mutable**). Cepat, tapi berbahaya jika mengubah data yang sedang dipakai sistem lain. ⬇️ **Solusi 2 (List):** Buat antrean panjang yang dikunci mati (**Immutable**). Sangat aman! Jika ingin nambah elemen, sistem langsung buat antrean baru yang utuh. ⬇️ **Pemrosesan (Rekursi):** Karena List tak bisa di-_looping_ pakai _index_ seperti Array, List diproses dengan memenggalnya menjadi Kepala (`head`) dan sisa badan (`tail`) pakai operator `::`. Lalu badannya diputar masuk lagi ke fungsi sampai habis (`Nil`).

---

[!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan dalam 30 Menit!)

1. **Perbedaan Mutlak:** `Array` bersifat **Mutable** dan berukuran tetap. `List` bersifat **Immutable** (suci/paten).
2. **Tanda Kurung Indeks:** Ingat, Scala pakai **kurung biasa** **( )** untuk akses index, bukan kurung siku `[ ]`. Contoh: `nums(0)`.
3. **List Kosong:** Koleksi `List` yang tidak memiliki isi mutlak dinamakan **Nil**.
4. **Anatomi** **head::tail****:** `head` me-return _value_ tunggal. `tail` me-return **wujud** **List** yang berisi sisa elemen. Jangan jawab "angka terakhir"!.
5. **Base Case Rekursif:** Setiap fungsi rekursif Scala yang membedah List di dalam blok `match` WAJIB memiliki titik henti **case Nil => ...**.

---

[!warning] ⚠️ JEBAKAN UJIAN (Hati-hati!)

- **Array vs List Assignment:** Dosen sering memberi jebakan kode `val L = List(1,2); L(0) = 5`. Jangan tertipu melakukan perhitungan manual, karena baris kedua akan menyebabkan **ERROR** program kompilasi.
- **Tail dari List tunggal:** Jika ditanya apa `tail` dari `List(10)`, jawabannya adalah **Nil** atau `List()`. Ia tidak meledak atau bernilai `null`!
- **Operator Tambah (+):** Operator untuk menambah elemen tunggal ke dalam List adalah **:+**. Titik duanya selalu menempel di sisi objek/variabel List-nya.