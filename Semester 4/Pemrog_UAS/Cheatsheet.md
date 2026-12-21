# 🚀 Triage Ujian: Bab 09 — Pemrograman Fungsional & Dasar Scala

**Mata Kuliah:** KOM120C Pemrograman **Fokus:** First-Class Object, Pure Function, Sintaks Scala, EOP, dan Singleton Object

> [!abstract] Peta Belajar `First-Class Object` → `Pure Function` → `val/var & def` → `EOP (if/match)` → `for` → `object & main`

---

## 1. First-Class Object — Fungsi sebagai Warga Kelas Satu

> [!tip] Inti Di FP, fungsi berstatus **First-Class Object** — bisa disimpan di variabel, dilempar sebagai argumen, atau dikembalikan sebagai hasil _return_

|Kemampuan|Contoh|
|---|---|
|Disimpan di variabel|`val fn = (x: Int) => x * 2`|
|Dilempar sebagai argumen|`data.map(fn)`|
|Dikembalikan sebagai output|`def pabrik(): Int => Int = ...`|

> [!info] FP vs OOP **OOP** → fungsi kaku, harus terikat pada _class_ **FP** → fungsi dinamis, portabel, bisa dirakit seperti blok Lego (_composable_)

> [!example] Prediksi Soal **Soal:** Apa implikasi nyata dari fungsi sebagai _First-Class Object_? **Jawab:** Fungsi dapat di-assign ke variabel, digunakan sebagai parameter, dan dijadikan nilai _return_.

---

## 2. Pure Function vs Impure Function

> [!tip] Inti **Pure Function** wajib: (1) **Deterministik** + (2) **No Side-Effects**

```scala
// ✅ PURE — aman & pasti
def murni(a: Int): Int = { 3 * a + 5 }
// Input sama → output PASTI sama, tidak bergantung apapun di luar

// ❌ IMPURE — kotor & berbahaya
var faktor = 3
def kotor(a: Int): Int = { faktor * a + 5 }
// Jika 'faktor' diubah orang lain → hasil berubah tak terduga!
```

|Kriteria|Pure ✅|Impure ❌|
|---|---|---|
|**Deterministik**|Input sama = output selalu sama|Output bisa berbeda walau input sama|
|**Side-Effects**|Tidak ada|Ada (baca/ubah variabel luar, `println`, I/O)|
|**Keamanan**|Aman dipanggil kapan saja|Rawan bug tersembunyi|

> [!warning] Jebakan Ujian Fungsi yang memanggil `println()` di dalamnya, atau membaca nilai `var` dari luar → **langsung gugur jadi Impure!**

> [!example] Prediksi Soal **Soal:** Kriteria utama agar fungsi disebut _Pure Function_? **Jawab:** Bersifat **deterministik** dan **tidak memiliki efek samping** (_no side-effects_).

---

## 3. Deklarasi Variabel & Fungsi

> [!tip] Inti `val` = Immutable (paten) | `var` = Mutable | `def` = fungsi, **wajib ada tanda `=`**

```scala
var umur = 20       // Mutable — bisa diubah kapan saja
val phi  = 3.14     // Immutable — dikunci mati, FP wajib pakai ini

// Deklarasi fungsi — perhatikan tanda = sebelum { }
def kuadrat(x: Int): Int = { x * x }

// Return value otomatis dari baris terakhir — JANGAN tulis return!
def tambah(a: Int, b: Int): Int = {
  val hasil = a + b
  hasil       // ← ini otomatis jadi return value
}
```

||`val`|`var`|
|---|---|---|
|**Sifat**|Immutable|Mutable|
|**Bisa diubah?**|❌ Tidak|✅ Ya|
|**Dipakai di FP?**|✅ Wajib|⚠️ Hindari|

> [!warning] Jebakan Ujian — 2 Sekaligus! **1.** Jangan tulis `return` — Scala otomatis pakai baris terakhir sebagai return value! **2.** `def kali(x: Int) { x * 2 }` → **ERROR!** Wajib ada `=` → `def kali(x: Int) = { x * 2 }`

> [!example] Prediksi Soal **Soal:** Tipe deklarasi variabel apa untuk nilai yang tidak bisa diubah? **Jawab:** `val` (Immutable)

---

## 4. Expression-Oriented Programming (EOP)

> [!tip] Inti `if-else` dan `match` bisa langsung **memuntahkan nilai ke variabel** — itulah EOP

### IF sebagai Ekspresi

```scala
// Langsung simpan hasil if ke val
val nilaiAbsolut = if (a > 0) a else -a

val kategori = if (nilai >= 80) "A"
               else if (nilai >= 60) "B"
               else "C"
```

### MATCH — Switch-Case Versi Scala

```scala
val hasil = x match {
  case 0 => "Nol"
  case 1 => "Satu"
  case 2 => "Dua"
  case _ => "Lainnya"   // ← DEFAULT (wajib ada di akhir!)
}
```

|Bagian|Artinya|
|---|---|
|`case 0 =>`|Jika x == 0, eksekusi ini|
|`case _ =>`|**Default** — jalan jika semua case di atas tidak cocok|

> [!example] Prediksi Soal **Soal:** Apa fungsi `case _ =>` dalam struktur `match`? **Jawab:** Berfungsi sebagai klausa **default** — dijalankan jika semua kasus di atasnya tidak ada yang cocok.

---

## 5. Perulangan FOR & Generator `<-`

> [!tip] Inti `for` di Scala pakai simbol **Generator `<-`** untuk mengambil rentang nilai dari _range_

```scala
// FOR dengan generator
for (a <- 1 to 4) {
  println("Angka: " + a)   // 1, 2, 3, 4
}

// FOR dengan kondisi (Guard)
for (a <- 1 to 10 if a % 2 == 0) {
  println(a)               // 2, 4, 6, 8, 10
}

// WHILE — sama persis dengan C/Java
var i = 0
while (i < 5) {
  println(i)
  i += 1
}
```

|Simbol|Artinya|
|---|---|
|`<-`|Generator — ambil tiap elemen dari range/koleksi|
|`1 to 4`|Range inklusif: 1, 2, 3, 4|
|`1 until 4`|Range eksklusif: 1, 2, 3 (tidak termasuk 4)|

---

## 6. Object & Entry Point (`main`)

> [!tip] Inti Program Scala dijalankan di dalam **`object`** (Singleton) | Fungsi utama bernama `main` bertipe **`Unit`**

```scala
object ProgramUtama {
  def main(args: Array[String]): Unit = {
    println("Hello, World!")
  }
}
```

|Bagian|Artinya|
|---|---|
|`object`|Singleton — wujud tunggal, pengganti `public static class` Java|
|`def main`|Pintu masuk / entry point program|
|`args: Array[String]`|Argumen dari command line|
|`Unit`|Pengganti `void` — tidak mengembalikan nilai|

> [!info] Analogi `Unit` di Scala = `void` di C++/Java `object` di Scala = `public static class` di Java

> [!example] Prediksi Soal **Soal:** Apa makna `Unit` pada `def main`? **Jawab:** Tipe kembalian setara **`void`** — fungsi hanya menjalankan aksi, tidak mengembalikan nilai.

---

## 🗺️ Alur Pondasi Scala

```
Paradigma FP
      │
      ▼
First-Class Object          ← Fungsi = warga kelas satu
      │
      ▼
Pure Function               ← Deterministik + No Side-Effects
      │
      ▼
val / var / def             ← val (paten), var (ubah), def (fungsi, wajib =)
      │
      ▼
EOP: if & match             ← Ekspresi langsung return nilai ke variabel
      │
      ▼
object { def main: Unit }   ← Pintu masuk program, Unit = void
```

---

## 🔥 TOP 5 SKS — Hafal 30 Menit!

> [!check] Daftar Wajib Hafal

|#|Konsep|Yang Harus Diingat|
|---|---|---|
|1|**val vs var**|`val` = Immutable (paten); `var` = Mutable (bisa diubah)|
|2|**Syarat Pure Function**|**Deterministik** + **No Side-Effects** (dua-duanya wajib!)|
|3|**Anatomi `def`**|Wajib ada tanda **`=`** sebelum `{ }` → `def f(x: Int): Int = { ... }`|
|4|**`case _ =>`**|Default pada `match` — jalan jika semua case tidak cocok|
|5|**`object` & `Unit`**|Entry point = `object`|

---

## ⚠️ Ringkasan Jebakan Ujian

> [!danger] Hati-Hati!

```scala
// ❌ JEBAKAN 1: Nulis return
def tambah(a: Int): Int = {
  return a + 5   // ← gaya Java kuno, jangan tulis ini!
}
// ✅ BENAR:
def tambah(a: Int): Int = {
  a + 5          // baris terakhir = otomatis return
}

// ❌ JEBAKAN 2: Lupa tanda =
def kali(x: Int) { x * 2 }    // ERROR!
// ✅ BENAR:
def kali(x: Int) = { x * 2 }  // wajib ada =

// ❌ JEBAKAN 3: Dikira Pure tapi Impure
def hitungPajak(a: Int): Int = {
  println("Menghitung...")     // ← ada println = IMPURE!
  a * tarif                    // ← baca var luar = IMPURE!
}
```

---

_Tags: #scala #functional-programming #pure-function #EOP #singleton #KOM120C #bab09_
# 🚀 Triage Ujian: Bab 10 — Higher Order Function (HOF)

**Mata Kuliah:** KOM120C Pemrograman **Fokus:** Pengantar HOF, Map, Filter, Reduce, dan Chaining

> [!abstract] Peta Belajar `Definisi HOF` → `Fungsi sebagai Parameter` → `Fungsi sebagai Return` → `map` → `filter` → `reduce` → `Chaining`

---

## 1. Definisi HOF

> [!tip] Inti HOF = fungsi "super" yang bisa **menerima fungsi lain sebagai input** ATAU **mengembalikan fungsi sebagai output**

> [!info] Mengapa Bisa? Di Scala, fungsi berstatus **First-Class Object** — bisa disimpan di variabel, dilempar ke fungsi lain, layaknya angka biasa.

|Kriteria HOF|Contoh|
|---|---|
|Menerima fungsi sebagai parameter|`.map(x => x * 2)`|
|Mengembalikan fungsi sebagai output|`createMultiplier(3)`|

> [!example] Prediksi Soal **Soal:** Sebutkan 2 kriteria utama sebuah fungsi disebut HOF! **Jawab:** (1) Menerima fungsi lain sebagai parameter, ATAU (2) Mengembalikan fungsi sebagai hasil _return_.

---

## 2. Fungsi sebagai Parameter & Anonymous Function

> [!tip] Inti Lempar fungsi langsung ke HOF — bisa pakai nama fungsi, lambda `=>`, atau idiom ringkas `_`

```scala
val gaji = Seq(20000, 70000)

// 1️⃣ Lambda biasa
gaji.map(x => x * 2)     // List(40000, 140000)

// 2️⃣ Idiomatik (paling sering dipakai) ← HAFALKAN INI
gaji.map(_ * 2)           // List(40000, 140000)
```

|Simbol|Artinya|
|---|---|
|`_`|Mewakili **setiap elemen** secara bergantian|
|`* 2`|Operasi yang dilakukan pada elemen tersebut|
|`x => x * 2`|Versi panjang — sama persis hasilnya|

> [!example] Prediksi Soal **Soal:** Ubah `data.map(x => x * 2)` ke bentuk paling ringkas! **Jawab:** `data.map(_ * 2)`

---

## 3. Fungsi sebagai Return (Function Factory)

> [!tip] Inti HOF bisa jadi "pabrik fungsi" — menerima setelan awal, lalu memproduksi fungsi baru yang sudah terkalibrasi

```scala
def createMultiplier(factor: Int): Int => Int = {
  (x: Int) => x * factor
}

// Cetak fungsi baru dari pabrik
val kaliDua  = createMultiplier(2)   // fungsi: x => x * 2
val kaliTiga = createMultiplier(3)   // fungsi: x => x * 3

kaliDua(5)   // 10
kaliTiga(5)  // 15
```

|Bagian|Artinya|
|---|---|
|`factor: Int`|Parameter setelan pabrik|
|`Int => Int`|Return type = **menghasilkan FUNGSI**, bukan angka|
|`(x: Int) => x * factor`|Fungsi baru yang diproduksi|

> [!warning] Jebakan Ujian Jika ditanya makna `Int => Int`, jangan jawab "menghasilkan Integer"! Jawaban benar: **"Menghasilkan/me-return sebuah fungsi baru yang memproses Integer"**

---

## 4. `map` — Ubah Wujud Data

> [!tip] Inti `map` = ubah **setiap elemen** dengan rumus tertentu | Jumlah output **SAMA PERSIS** dengan input

```scala
Seq(2, 3, 4).map(_ * 2)        // List(4, 6, 8)   ← 3 input, 3 output
Seq(1, 2, 3).map(x => x * x)  // List(1, 4, 9)
```

```
Input:   [2,  3,  4]
          ↓   ↓   ↓   (× 2)
Output:  [4,  6,  8]
```

> [!warning] Jebakan Ujian `map` **TIDAK BISA** membuang data! `data.map(_ % 2 == 0)` → menghasilkan `List(true, false, true)` bukan menyaring! Untuk saring data → gunakan **`filter`**

> [!example] Prediksi Soal **Soal:** Output dari `Seq(2, 3, 4).map(_ * 2)`? **Jawab:** `List(4, 6, 8)`

---

## 5. `filter` — Saring Data

> [!tip] Inti `filter` = saring elemen yang lolos syarat Boolean | Output bisa **lebih sedikit** dari input

```scala
val data = Seq(2, 3, 4, 5)

data.filter(_ % 2 == 0)              // List(2, 4)   ← hanya genap
data.filter(_ > 3)                   // List(4, 5)
data.filter(x => x.startsWith("A")) // ← untuk String
```

```
Input:   [2,  3,  4,  5]
          ✅  ❌  ✅  ❌   (% 2 == 0 ?)
Output:  [2,      4     ]
```

||`map`|`filter`|
|---|---|---|
|**Fungsi dalam**|Transformasi nilai|Cek Boolean (true/false)|
|**Jumlah output**|Sama dengan input|≤ jumlah input|
|**Kegunaan**|Ubah wujud|Buang yang tidak lolos|

> [!example] Prediksi Soal **Soal:** HOF apa untuk mencari nama berawalan "John" dari `Seq`? **Jawab:** `filter(x => x.startsWith("John"))`

---

## 6. `reduce` — Lebur Jadi 1 Nilai

> [!tip] Inti `reduce` = leburkan seluruh elemen secara beruntun → output **HANYA 1 nilai tunggal** (bukan List!)

```scala
val data = Seq(2, 3, 4, 5)

data.reduce(_ + _)              // 14  ← jumlah semua
data.reduce(_ * _)              // 120 ← kalikan semua
data.reduce((x, y) => x max y) // 5   ← nilai maksimum
```

```
[2,  3,  4,  5]
 ↓
 2 + 3 = 5
         5 + 4 = 9
                 9 + 5 = 14 ✅
```

|Simbol|Artinya|
|---|---|
|`_` kiri|Penampung total sementara (akumulator)|
|`_` kanan|Elemen selanjutnya yang ditabrakkan|
|`+` / `max` / `*`|Aksi leburannya|

> [!example] Prediksi Soal **Soal:** Output dari `Seq(2, 3, 4, 5).reduce((x,y) => x max y)`? **Jawab:** `5` (mencari nilai maksimum dari seluruh elemen)

---

## 7. Chaining — Pipa HOF

> [!tip] Inti Rangkai HOF seperti pipa air — output fungsi pertama = input fungsi berikutnya

```scala
val dt = Seq(1, 2, 3, 4, 5, 6)

// Jumlah total kuadrat bilangan genap
val res = dt
  .filter(_ % 2 == 0)   // Pipa 1: [2, 4, 6]
  .map(x => x * x)      // Pipa 2: [4, 16, 36]
  .reduce(_ + _)         // Pipa 3: 56
```

```
[1, 2, 3, 4, 5, 6]
        ↓ filter(_ % 2 == 0)
   [2, 4, 6]
        ↓ map(x => x*x)
   [4, 16, 36]
        ↓ reduce(_ + _)
        56 ✅
```

> [!info] Urutan Pipa Terbaik **Filter ➡️ Map ➡️ Reduce** Buang sampah dulu → ubah wujud → lebur jadi total

---

## 🗺️ Ringkasan Visual Semua HOF

```
Input Seq/List
      │
      ▼
  ┌────────┐     Buang yang tidak lolos syarat
  │ filter │  →  Output: List (≤ ukuran input)
  └────────┘
      │
      ▼
  ┌──────┐       Ubah wujud tiap elemen
  │  map │  →  Output: List (= ukuran input)
  └──────┘
      │
      ▼
  ┌────────┐     Leburkan semua jadi satu
  │ reduce │  →  Output: 1 nilai tunggal
  └────────┘
```

---

## 🔥 TOP 5 SKS — Hafal 30 Menit!

> [!check] Daftar Wajib Hafal

|#|Konsep|Yang Harus Diingat|
|---|---|---|
|1|**Definisi HOF**|Terima fungsi sebagai param **ATAU** return fungsi baru|
|2|**Output `map`**|Ukuran output **SAMA PERSIS** dengan input|
|3|**Output `reduce`**|Hasilnya **HANYA 1 nilai tunggal**, bukan List|
|4|**Sintaks `_`**|`x => x + 5` ≡ `_ + 5` — hafal idiom ini!|
|5|**Urutan Pipa**|**Filter ➡️ Map ➡️ Reduce** (buang → ubah → lebur)|

---

## ⚠️ Ringkasan Jebakan Ujian

> [!danger] Hati-Hati!

```scala
// ❌ JEBAKAN 1: Pakai map untuk menyaring
data.map(_ % 2 == 0)
// Hasilnya List(true, false, true, false) — BUKAN menyaring!
// ✅ BENAR: gunakan filter
data.filter(_ % 2 == 0)

// ❌ JEBAKAN 2: Salah baca return type
def createMultiplier(factor: Int): Int => Int
// ❌ SALAH: "menghasilkan Integer"
// ✅ BENAR: "menghasilkan FUNGSI BARU yang memproses Integer"
```

---

_Tags: #scala #HOF #higher-order-function #map #filter #reduce #KOM120C #bab10_
# 🚀 Triage Ujian: Bab11 — Higher Order Function ++ (Lanjutan)

**Mata Kuliah:** KOM120C Pemrograman **Fokus:** `foreach`, `sorting`, `groupBy`, Manipulasi `HashMap`, dan Manipulasi `String`

> [!abstract] Peta Belajar `map/foreach` → `sorted/sortBy/sortWith` → `groupBy` → `HashMap Manipulation` → `String & Anagram`

---

## 1. `map` vs `foreach`

> [!tip] Inti
> 
> - `map` → **menghasilkan List baru** (hasil bisa ditampung variabel)
> - `foreach` → **hanya eksekusi aksi**, return `Unit` (kosong)

```scala
val dt = List(2, 5, 3)

// MAP — menghasilkan List(4, 25, 9)
val hasil = dt.map(x => x * x)

// FOREACH — hanya cetak ke layar, tidak bisa ditampung!
dt.foreach(x => print(x * x))
```

||`map`|`foreach`|
|---|---|---|
|**Return type**|`List[T]`|`Unit`|
|**Kegunaan**|Transformasi data|Eksekusi akhir / print|
|**Bisa disimpan?**|✅ Ya|❌ Tidak|

> [!warning] Jebakan Ujian `val hasil = data.foreach(x => x * 2)`  
> Isi `hasil` adalah **`Unit`** (kosong), **BUKAN** daftar angka!

---

## 2. Tiga Senjata Sorting

> [!tip] Inti `sorted` → standar | `sortBy` → berdasar kriteria | `sortWith` → kustom bebas

```scala
val dt   = List(5, 3, 1, 4, 2)
val buah = List("pisang", "apel", "mangga")

// 1️⃣ SORTED — urut standar (kecil → besar / A-Z)
dt.sorted                    // List(1, 2, 3, 4, 5)

// 2️⃣ SORT BY — urut berdasar kriteria tertentu
buah.sortBy(_.length)        // List("apel", "pisang", "mangga")

// 3️⃣ SORT WITH — urut kustom (besar → kecil / descending)
dt.sortWith(_ > _)           // List(5, 4, 3, 2, 1)
```

> [!example] Prediksi Soal **Soal:** Urutkan `List(10, 2, 8)` dari terbesar ke terkecil!  
> **Jawab:** `List(10, 2, 8).sortWith(_ > _)`

---

## 3. `groupBy` → HashMap

> [!tip] Inti `groupBy` mengelompokkan elemen berdasar rumus → hasilnya **HashMap**, bukan List!

```scala
val dt = List(1, 2, 3, 4, 5)

dt.groupBy(_ % 2)
// HashMap(0 -> List(2, 4), 1 -> List(1, 3, 5))
//         ^Key               ^Value
```

|Komponen|Keterangan|
|---|---|
|`Key`|Hasil dari fungsi groupBy (`0` atau `1`)|
|`Value`|List elemen yang masuk ke grup tersebut|

> [!example] Prediksi Soal **Soal:** Apa return type dari `groupBy`?  
> **Jawab:** **`HashMap`** (Map berpasangan Key → Value)

> [!info] Analogi Mirip **GROUP BY di SQL** atau **Pivot Table di Excel**

---

## 4. Manipulasi HashMap

> [!tip] Inti HashMap tidak bisa langsung diurutkan → wajib `.toSeq` dulu!

### Sort by Key

```scala
// ⚠️ HashMap acak, tidak bisa langsung sortWith
nilaiMutu.toSeq.sortWith(_._1 < _._1)  // urut by Key (ascending)
nilaiMutu.toSeq.sortWith(_._1 > _._1)  // urut by Key (descending)
```

|Simbol|Artinya|
|---|---|
|`_._1`|**Key** dari pasangan Map|
|`_._2`|**Value** dari pasangan Map|

### Zip — Gabungkan 2 List jadi Map

```scala
val kota = List("Bogor", "Jakarta", "Bandung")
val kode = List(1, 4, 2)

val mapGabungan = (kota zip kode).toMap
// Map("Bogor" -> 1, "Jakarta" -> 4, "Bandung" -> 2)
```

> [!example] Prediksi Soal **Soal:** Perintah apa untuk menyatukan List nama barang dan List harga menjadi Map?  
> **Jawab:** `(listNama zip listHarga).toMap`

> [!warning] Jebakan Ujian Selalu gunakan `.toSeq` sebelum `sortWith` pada HashMap!  
> `HashMap` **tidak peduli urutan** dan tidak bisa langsung di-sort.

---

## 5. HOF untuk String & Trik Anagram

> [!tip] Inti String = List karakter → semua HOF bisa dipakai!

### Fungsi String Penting

```scala
val kata = "Hello World"

kata.reverse          // "dlroW olleH"
kata.toUpperCase      // "HELLO WORLD"
kata.toLowerCase      // "hello world"
kata.split(" ")       // Array("Hello", "World")
kata.contains("World") // true
kata.sorted           // " HWdellloor" (urut per karakter)
```

### 🔑 Trik Anagram Sakti

```scala
val L = List("listen", "silent", "dear", "read")

L.groupBy(_.toLowerCase.sorted)
// Map("eilnst" -> List("listen", "silent"),
//     "ader"   -> List("dear", "read"))
```

> [!info] Cara Kerja `"listen".sorted` → `"eilnst"`  
> `"silent".sorted` → `"eilnst"`  
> → Kunci sama = **masuk grup yang sama** = terdeteksi sebagai anagram! ✅

> [!example] Prediksi Soal **Soal:** Fungsi apa untuk memecah kalimat menjadi daftar kata berdasar spasi?  
> **Jawab:** `.split(" ")`

---

## 6. Hitung Frekuensi (Trik Cepat)

```scala
val dt = List(1, 2, 2, 3, 3, 3)

// Trik: groupBy(x => x) lalu hitung panjang tiap grup
val freq = dt.groupBy(x => x).map(x => (x._1, x._2.length))
// Map(1 -> 1, 2 -> 2, 3 -> 3)
```

---

## 🗺️ Alur Pipa HOF Lengkap

```
Input Data (List)
       ↓
  filter / map          ← Transformasi & seleksi data
       ↓
sorted / sortBy         ← Pengurutan
  / sortWith
       ↓
    groupBy             ← Pengelompokan → ⚠️ jadi HashMap!
       ↓
  .toSeq.sortWith       ← Sort HashMap (wajib .toSeq dulu)
       ↓
  .foreach(println)     ← Eksekusi akhir ke layar
```

---

## 🔥 TOP 5 SKS — Hafal 30 Menit!

> [!check] Daftar Wajib Hafal

|#|Konsep|Yang Harus Diingat|
|---|---|---|
|1|**map vs foreach**|`map` → return List baru; `foreach` → return `Unit`|
|2|**Sort descending**|`sortWith(_ > _)`|
|3|**Output groupBy**|Selalu **HashMap**, bukan List!|
|4|**Baca Key & Value Map**|Key = `_._1`, Value = `_._2`|
|5|**Gabung 2 List**|`(listSatu zip listDua).toMap`|

---

## ⚠️ Ringkasan Jebakan Ujian

> [!danger] Hati-Hati!

```scala
// ❌ JEBAKAN 1: Simpan hasil foreach
val hasil = data.foreach(x => x * 2)
// hasil = Unit (BUKAN List angka!)

// ❌ JEBAKAN 2: Sort HashMap langsung
myMap.sortWith(_._1 < _._1)          // ERROR!

// ✅ BENAR: Ubah ke Seq dulu
myMap.toSeq.sortWith(_._1 < _._1)    // OK ✅
```

---

_Tags: #scala #functional-programming #HOF #cheatsheet #KOM120C #pekan11_

# 🚀 Triage Ujian: Bab 12 — Struktur Data & Container

**Mata Kuliah:** KOM120C Pemrograman **Fokus:** Array, List, Operator `::`, dan Fungsi Rekursif Koleksi

> [!abstract] Peta Belajar `Struktur Data vs Container` → `Array (Mutable)` → `List (Immutable)` → `Operator ::` → `Rekursi`

---

## 1. Struktur Data vs Container

> [!tip] Inti
> 
> - **Struktur Data** → konsep teoritis cara mengatur & menyimpan data di memori
> - **Container** → struktur data yang sudah diimplementasi, siap pakai di library (`List`, `Set`, dll)

||Struktur Data|Container|
|---|---|---|
|**Sifat**|Konsep / teori|Implementasi nyata|
|**Contoh**|Linked List, Tree|`List`, `Array`, `Set` di Scala|
|**Dirakit sendiri?**|✅ Perlu|❌ Sudah jadi, tinggal pakai|

> [!example] Prediksi Soal **Soal:** Apa perbedaan mendasar antara struktur data dan _container_? **Jawab:** Struktur data = konsep teoritis pengaturan data. Container = wujud pustaka bawaan bahasa pemrograman yang siap digunakan.

---

## 2. Array — Mutable & Ukuran Tetap

> [!tip] Inti Array = ukuran **tetap** + bersifat **Mutable** (nilai bisa diubah) + elemen **tipe seragam**

```scala
val nums = Array(1, 2, 3)

// ✅ Ubah elemen indeks ke-2
nums(2) = 10                  // Array(1, 2, 10)

// ✅ Buat Array isi 5 angka nol
val zeros = Array.fill(5)(0)  // Array(0, 0, 0, 0, 0)

// ✅ HOF tetap bisa dipakai
nums.map(_ * 2)
nums.filter(_ > 1)
nums.sorted
```

> [!info] Pola Efisiensi Terbaik **Filter ➡️ Sorted ➡️ Map** Saring dulu → urutkan → baru ubah wujud

> [!warning] Jebakan Ujian Akses indeks Array di Scala pakai **kurung biasa `( )`**, bukan kurung siku `[ ]`! `nums(0)` ✅ — `nums[0]` ❌

> [!example] Prediksi Soal **Soal:** Manakah yang BUKAN karakteristik `Array` di Scala? **Jawab:** Bersifat _Immutable_ — itu **salah**, karena Array murni bersifat **Mutable**.

---

## 3. List — Immutable & Aman

> [!tip] Inti List = bersifat **Immutable** (nilai dikunci mati) + List kosong = **`Nil`**

```scala
val bil1 = List(1, 2, 3)

// bil1(0) = 10  ← ❌ ERROR! List Immutable

// ✅ Gabungkan 2 List
val gabung = bil1 ++ List(4, 5)    // List(1, 2, 3, 4, 5)

// ✅ Tambah elemen di belakang (hasilkan List BARU)
val tambah = bil1 :+ 9             // List(1, 2, 3, 9)

// ✅ List kosong
val kosong = Nil                   // List()
```

> [!info] Cara Kerja Immutable Saat "menambah" elemen ke List, Scala **tidak menyentuh memori List lama** — langsung cetak List baru. Ini menjamin **no side-effects**.

||`Array`|`List`|
|---|---|---|
|**Sifat**|Mutable|Immutable|
|**Ukuran**|Tetap|Fleksibel (buat List baru)|
|**Keamanan**|⚠️ Bisa diubah|✅ Aman, tidak bisa diubah|
|**List kosong**|—|`Nil`|

> [!example] Prediksi Soal **Soal:** Apa output dari `nums(2) = 10` pada objek bertipe `List`? **Jawab:** **ERROR kompilasi** — `List` Immutable, tidak mendukung assignment nilai baru.

---

## 4. Operator `::` — Head & Tail

> [!tip] Inti List = **head** (elemen paling depan) + **tail** (sisa List di belakangnya)

```scala
val head :: tail = List(5, 3, 1)
// head = 5          → bertipe Int (nilai tunggal)
// tail = List(3, 1) → bertipe List (sisa elemen)
```

### Visualisasi

```
List(5,  3,  1)
      ↑   ↑___↑
    head    tail = List(3, 1)
```

### Kasus Khusus — List 1 Elemen

```scala
val head :: tail = List(10)
// head = 10
// tail = Nil  ← bukan null, bukan error!
```

|Komponen|Tipe|Isi|
|---|---|---|
|`head`|`Int` / tipe elemen|Satu nilai tunggal paling depan|
|`tail`|`List[T]`|Sisa elemen (bisa `Nil` jika habis)|

> [!example] Prediksi Soal **Soal:** Isi variabel `t` dari `val h::t = List(10, 20, 30)`? **Jawab:** `List(20, 30)`

> [!warning] Jebakan Ujian `tail` dari `List(10)` adalah **`Nil`** — bukan null, bukan error, bukan kosong tak terdefinisi!

---

## 5. Fungsi Rekursif pada List

> [!tip] Inti Rekursi = fungsi panggil dirinya sendiri | **Base Case** selalu `Nil` | pemecah = `head :: tail`

### Template Rekursi

```scala
def namaFungsi(L: List[Int]): Int = L match {
  case Nil            => ???          // ← BASE CASE: List habis, berhenti di sini
  case head :: tail   => ???          // ← REKURSI: proses head, lanjut ke tail
}
```

### Contoh: Jumlahkan Semua Elemen

```scala
def jumlah(L: List[Int]): Int = L match {
  case Nil           => 0                    // List habis → kembalikan 0
  case head :: tail  => head + jumlah(tail)  // ambil head, jumlahkan sisa
}

jumlah(List(5, 3, 1))
// = 5 + jumlah(List(3, 1))
// = 5 + 3 + jumlah(List(1))
// = 5 + 3 + 1 + jumlah(Nil)
// = 5 + 3 + 1 + 0 = 9 ✅
```

### Contoh: Hanya Jumlahkan Angka Genap

```scala
def jumlahGenap(L: List[Int]): Int = L match {
  case Nil           => 0
  case head :: tail  =>
    if (head % 2 == 0) head + jumlahGenap(tail)
    else jumlahGenap(tail)
}
```

### Contoh: Linear Search (Cari Nilai)

```scala
def cari(L: List[Int], target: Int): Boolean = L match {
  case Nil           => false
  case head :: tail  =>
    if (head == target) true
    else cari(tail, target)
}
```

> [!warning] Wajib Diingat Setiap fungsi rekursif yang membedah List **WAJIB** punya `case Nil => ...` sebagai titik berhenti!

---

## 🗺️ Alur Container — Peta Konsep

```
Masalah: Variabel biasa hanya simpan 1 nilai
              ↓
    ┌─────────────────────────┐
    │         ARRAY           │
    │  Mutable + Ukuran Tetap │
    │  nums(2) = 10 ✅        │
    │  Akses cepat by index   │
    └─────────────────────────┘
              ↓
    ┌─────────────────────────┐
    │          LIST           │
    │  Immutable + Aman       │
    │  L(0) = 10 ❌ ERROR     │
    │  Buat List baru jika    │
    │  ingin "mengubah"       │
    └─────────────────────────┘
              ↓
    ┌─────────────────────────┐
    │   REKURSI (head::tail)  │
    │  Cara "looping" List    │
    │  yang suci di FP murni  │
    │  Berhenti di Nil        │
    └─────────────────────────┘
```

---

## 🔥 TOP 5 SKS — Hafal 30 Menit!

> [!check] Daftar Wajib Hafal

|#|Konsep|Yang Harus Diingat|
|---|---|---|
|1|**Array vs List**|Array = **Mutable** + ukuran tetap; List = **Immutable**|
|2|**Tanda Kurung Indeks**|Scala pakai **`( )`**, bukan `[ ]` → `nums(0)`|
|3|**List Kosong**|Nama resminya adalah **`Nil`**|
|4|**Anatomi `head::tail`**|`head` = nilai tunggal; `tail` = **List** sisa elemen|
|5|**Base Case Rekursif**|Setiap `match` pada List WAJIB ada **`case Nil => ...`**|

---

## ⚠️ Ringkasan Jebakan Ujian

> [!danger] Hati-Hati!

```scala
// ❌ JEBAKAN 1: Assignment ke List
val L = List(1, 2)
L(0) = 5   // ERROR! List Immutable

// ❌ JEBAKAN 2: Tail dari List tunggal
val h :: t = List(10)
// t = Nil  ← bukan null, bukan error!

// ❌ JEBAKAN 3: Operator tambah elemen
L + 9     // SALAH
L :+ 9    // ✅ BENAR — titik dua menempel di sisi List
```

|Operator|Fungsi|Contoh|
|---|---|---|
|`++`|Gabung 2 List|`List(1,2) ++ List(3,4)` → `List(1,2,3,4)`|
|`:+`|Tambah elemen di **belakang**|`List(1,2) :+ 3` → `List(1,2,3)`|
|`::`|Bedah / jahit head & tail|`val h::t = List(1,2,3)`|

---

_Tags: #scala #struktur-data #container #array #list #rekursi #KOM120C #bab12_
# 🚀 Triage Ujian: Bab 13 - Container Lanjutan
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** Trik Cepat Memilih Wadah Data & Jebakan Ujian

---

> [!abstract] 🗺️ PETA KONSEP SINGKAT: CARA MEMILIH CONTAINER
> *(Logika fungsional kapan harus memakai wadah yang mana)*
> - **Aturan Baku:** Secara *default*, Scala selalu menggunakan koleksi yang sifatnya **Immutable** (suci/tidak bisa diubah). Jika butuh yang bisa diubah, Anda wajib mendeklarasikan *import mutable*.
> - **Butuh urutan panjang & akses acak (*random access*) instan?** ➡️ Gunakan **`Vector`**.
> - **Butuh data unik (tanpa duplikat) & operasi matematika?** ➡️ Gunakan **`Set`**.
> - **Butuh kamus berpasangan (Kunci ➡️ Nilai)?** ➡️ Gunakan **`Map`**.
> - **Butuh merobohkan sekat *List* di dalam *List*?** ➡️ Gunakan HOF **`flatMap`**.

---

> [!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan Sekarang!)
> 1. **Simbol Operasi `Set` (Himpunan):** Ujian sering menggunakan simbol alih-alih tulisan fungsi. Hafalkan: **`|`** untuk *Union* (Gabungan), **`&`** untuk *Intersect* (Irisan), dan fungsi **`diff`** untuk Selisih.
> 2. **Trik `flatMap`:** Fungsi ini melakukan pemetaan (`map`) sekaligus meratakan (*flatten*) setiap elemen di dalamnya. Ini adalah senjata utama untuk memecah kalimat panjang (`.split`) menjadi daftar satu baris yang rata.
> 3. **Kunci `Map` Bersifat Unik:** Layaknya `Set`, *Key* di dalam `Map` tidak boleh kembar. Jika Anda memasukkan data baru dengan *Key* yang kebetulan sudah ada, maka nilai lamanya akan otomatis hangus tertimpa (*update*).
> 4. **Akses Aman `getOrElse`:** Jangan pernah memanggil elemen `Map` menggunakan format array biasa seperti `nilaiMutu("E")` karena akan memicu *Runtime Error* jika datanya kosong. Gunakan selalu fungsi asuransi **`.getOrElse("Kunci", nilai_cadangan)`**.
> 5. **Trik Instan Buang Duplikat:** Jika Anda punya `List(1, 1, 2)` dan ingin membuang angka kembarnya, cukup panggil fungsi konversi **`.toSet`**. Data otomatis bersih menjadi `Set(1, 2)`.

---

> [!warning] ⚠️ JEBAKAN UJIAN (Paling Sering Bikin Salah!)
> - **Terkecoh Output HOF `get()`:** Jika dosen bertanya apa hasil eksekusi dari `Map("A"->4).get("A")`, ==JANGAN dijawab angka `4`==! Jawaban yang benar adalah dibungkus cangkang pelindung, yaitu **`Some(4)`**.
> - **Nambah Koleksi `Immutable`:** Jika ada kode `val A = Set(1, 2); val B = A + 3; println(A)`, hati-hati! Hasil cetak `A` tetaplah **`Set(1, 2)`**. Penambahan angka 3 lari ke variabel `B`, karena koleksi `Immutable` tidak mengubah dirinya sendiri, melainkan mencetak koleksi baru secara diam-diam.


# 🚀 Triage Ujian: Bab 14 - OOP di Scala
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** Class, Object, Case Class, dan Polymorphism HOF

---

> [!abstract] 🗺️ PETA KONSEP SINGKAT: PANDUAN OOP SCALA
> *(Cara Scala menggabungkan OOP Java dengan gaya Fungsional)*
> - **Blueprint Objek:** Gunakan **`class`**. Dibuat wujudnya dengan kata kunci `new`.
> - **Pengganti Fungsi `Static`:** Scala TIDAK punya `static`. Sebagai gantinya, gunakan **`object`** (Singleton Instance) yang bisa dipanggil langsung tanpa `new`.
> - **Variabel Rahasia:** Jika `object` ingin mengakses data rahasia (`private`) milik `class`, jadikan ia **Companion Object** (Nama wajib sama persis, File wajib sama).
> - **Data Paten & Pattern Matching:** Gunakan **`case class`**. Otomatis Immutable, bisa dipakai di `match-case`, dan *ajaibnya* tidak perlu kata `new` saat dibuat.
> - **Pewarisan:** Turunkan sifat dengan **`extends`**. Timpa fungsi lama dengan **`override`**. Buat rancangan yang tak bisa dibuat objeknya dengan **`abstract class`**.
> - **Duet Maut (Polymorphism + HOF):** Masukkan ragam objek yang menginduk ke *class* yang sama ke dalam `List`, lalu siksa dengan `.map` dan `.reduce`.

---

> [!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan Sekarang!)
> 1. **Dua Jenis Constructor:** *Primary Constructor* ditulis langsung menempel di nama class `class Orang(nama: String)`. *Auxiliary Constructor* (constructor tambahan) WAJIB menggunakan sintaks **`def this(...)`**.
> 2. **Keistimewaan `Case Class`:** Pasti keluar ujian! Hafalkan 3 ciri mutlaknya: (1) Datanya *unchangeable* / Immutable, (2) Dibuat TANPA kata `new`, (3) Dirancang khusus untuk pencocokan pola (*Pattern Matching*).
> 3. **Syarat Mutlak *Companion Object*:** Sebuah `object` hanya diakui sebagai teman akrab (*companion*) jika ia memiliki **nama yang sama persis** dengan `class`-nya dan **berada di file yang sama**.
> 4. **`Object` = Singleton Instance:** Jika soal menanyakan struktur apa yang mendefinisikan *method* yang bersifat *static* di Scala, jawabannya adalah **`object`**. Ia hanya ada satu wujud di memori (*Singleton*).
> 5. **Polymorphism HOF:** Baris kode `daftar.map(x => x.luas).reduce(_+_)` adalah bukti perpaduan OOP dan FP. Artinya: Petakan setiap objek jadi angka luasnya, lalu lebur/jumlahkan semua angka itu jadi total luas keseluruhan.

---

> [!warning] ⚠️ JEBAKAN UJIAN (Paling Sering Bikin Salah!)
> - **Membuat Objek dari Abstract Class:** Jika di soal ada *snippet* kode `val x = new Ruang2D()` padahal `Ruang2D` itu dideklarasikan sebagai `abstract class`, ==JANGAN ditebak hasilnya==! Jawaban yang benar adalah **ERROR Kompilasi**, karena *abstract class* mandul dan tidak bisa di-instansiasi.
> - **Lupa Keyword `override`:** Di bahasa Java, mengubah isi fungsi induk di *class* anak tidak wajib pakai *tag*. Di Scala, jika Anda menimpa fungsi induk TANPA kata kunci **`override`**, program akan *Error*!
> - **Memakai `new` pada `object`:** `object Aritmatika { ... }` sudah hidup secara mandiri. Memanggil `val a = new Aritmatika()` adalah **SALAH**. Cukup panggil langsung namanya: `Aritmatika.tambah(5,3)`.


# 🚀 Triage Ujian: Bab 15 - Scala & Java Interoperability
**Mata Kuliah:** KOM120C Pemrograman | **Fokus:** JVM, Skema Interaksi, CollectionConverters, dan Strategi UAS

---

## 📌 Konsep Dasar Interoperabilitas — [WAJIB]

💡 **Inti dalam 2 kalimat:** Kode program yang ditulis dengan bahasa Java dapat dieksekusi dengan mudah di dalam Scala, dan begitu pula sebaliknya [1]. Hal ini bisa terjadi secara mulus karena baik Java maupun Scala sama-sama dikompilasi dan berjalan di atas mesin yang sama, yaitu JVM (*Java Virtual Machine*) [1].

🧠 **Konteks Tambahan:** Alih-alih membuat ulang pustaka (*library*) dari nol, Scala sengaja dirancang agar bisa "meminjam" ekosistem Java yang sudah sangat mapan [1]. Anda bisa menulis kode yang ringkas bergaya fungsional di Scala (*Write less, Work More*), namun tetap menggunakan struktur data Java di belakang layarnya [1].

🎯 **Prediksi Soal:** 
> [!question] Soal Ujian
> Apa teknologi atau platform utama yang membuat bahasa Scala dan Java dapat saling berkomunikasi dan bertukar data tanpa batasan?
> **Jawaban:** Menggunakan fasilitas mesin JVM (*Java Virtual Machine*) [1].

---

## 📌 Tiga Skema Utama Interaksi — [WAJIB]

💡 **Inti dalam 2 kalimat:** Ada 3 pola cara untuk mencampur Scala dan Java: (1) Menggunakan *library* bawaan Java langsung di Scala, (2) Mengonversi koleksi Java menjadi Scala atau sebaliknya, dan (3) Meng-import *Class* Java buatan sendiri ke dalam ekosistem Scala [2].

🔢 **Bedah Rumus Kilat:**
```scala
// Skema 1: Menggunakan Java Library biasa [2, 3]
import java.util.ArrayList
val list = new ArrayList[String]() // Instansiasi objek Java WAJIB pakai 'new' [3]
list.add("Java") // Memanggil method bergaya Java [3, 4]

// Skema 3: Menggunakan Custom Java Class [2, 5, 6]
import Person // Mengimport class Person dari Java [6]
val orang = new Person("Ali") [6]
orang.getName() // Memanggil getter murni milik Java [5, 6]
````

🔗 **Koneksi:** Bagaimana jika `ArrayList` milik Java tersebut ingin kita siksa menggunakan HOF ala Scala seperti `.foreach` atau `.map`? Kita wajib menggunakan Skema 2 (Konversi).

---

📌 Konversi Koleksi (Collection Converters) — [WAJIB]

💡 **Inti dalam 2 kalimat:** Koleksi asli Java (seperti `java.util.HashMap`) tidak mengerti fungsi HOF fungsional Scala. Agar bisa diproses secara fungsional, Anda WAJIB mengubah wujudnya ke dalam bentuk Scala dengan mengimpor mesin konverter dan menambahkan perintah `.asScala`.

🔢 **Bedah Rumus Kilat:**

```
// 1. Wajib import mesin konverter ini (Sering keluar di soal)! [4]
import scala.jdk.CollectionConverters._

val javaMap = new java.util.HashMap[String, Int]() [5]

// 2. Sulap wujud Java Map menjadi Scala Map dengan '.asScala' [5]
val scalaMap = javaMap.asScala [5]
```

🎯 **Prediksi Soal:**

[!question] Soal Ujian Lengkapi kode berikut agar koleksi dari Java dapat dikonversi dengan mulus ke dalam Scala: `import scala.jdk.________._` **Jawaban:** `CollectionConverters`.

---

📌 Aturan Kritis Ujian Akhir Semester (UAS) — [PENTING]

💡 **Inti dalam 2 kalimat:** UAS menggunakan sistem _Exam IPB_ dengan aturan penalti nilai khusus untuk soal Pilihan Ganda. **Jika Anda menjawab salah pada Pilihan Ganda, nilai Anda akan dipotong -10%**.

🧠 **Konteks Tambahan:**

- **Pilihan Ganda:** Benar 100%, Salah dipotong -10%, Kosong 0%.
- **Isian Singkat:** Benar 100%, Salah/Kosong 0% (Bebas menebak karena tidak ada minus).

---

[!abstract] 🗺️ PETA KONSEP SINGKAT: ALUR INTEROPERABILITAS **Akar Kemampuan:** Scala dan Java hidup rukun karena berjalan di rumah mesin yang sama, yaitu **JVM**. ⬇️ **Level 1 (Pakai Library Java):** Scala bisa mengimpor dan memakai `ArrayList` atau fungsi `Collections.sort` milik Java langsung. Syarat mutlaknya: Pemanggilan instansiasi objek Java harus menggunakan kata kunci `new`. ⬇️ **Level 2 (Konversi Data):** Karena koleksi tipe Java terlalu kaku, ubah wujudnya menjadi koleksi Scala menggunakan alat sulap `.asScala` yang didapat dari perintah sakti `import scala.jdk.CollectionConverters._`. ⬇️ **Level 3 (Integrasi Class):** Anda bisa merancang OOP di file Java murni (misal: `Person.java`), lalu memanggil dan mengisinya di file Scala (`Main.scala`) semudah melakukan `import Person`.

---

[!check] 🔥 DAFTAR SKS — TOP 5 (Hafalkan Sekarang!)

1. **JVM (Java Virtual Machine):** Kunci jawaban mutlak jika ditanya teknologi apa yang mensupport interoperabilitas ini.
2. **Tiga Skema Interaksi:** (1) Library bawaan, (2) Konversi Collection, (3) Custom Java Class.
3. **Library Konverter:** Wajib hafal ejaan importnya: **import scala.jdk.CollectionConverters._**.
4. **Fungsi Konversi** **.asScala****:** Ditempelkan di belakang variabel milik Java untuk menyulapnya jadi wujud Scala (Contoh: `javaList.asScala`).
5. **Strategi UAS (PG Minus 10%):** Jangan pernah menebak membabi-buta di soal Pilihan Ganda! Jika ragu atau _blank_, lebih baik dikosongkan (dapat 0%) daripada merusak nilai yang sudah ada akibat penalti (-10%).

---

[!warning] ⚠️ JEBAKAN UJIAN (Paling Sering Bikin Salah!)

- **Memaksa HOF pada Koleksi Java:** Jika soal menunjukkan kode sebuah `java.util.ArrayList`, lalu langsung dipanggil `javaList.map(...)` tanpa ada `.asScala` sebelumnya, kode tersebut akan **ERROR** kompilasi!
- **Lupa Memakai** **new** **di Objek Java:** Pada materi K14, _Case Class_ Scala dipanggil tanpa kata `new`. TAPI, untuk memanggil kelas milik Java di dalam Scala, Anda **WAJIB** memakai `new` (contoh: `new java.util.ArrayList[String]()` atau `new Person("Ali")`).