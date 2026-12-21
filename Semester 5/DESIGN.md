---
name: Bank Soal Interaktif Semester 5
description: Offline-first interactive exam practice workbooks synced to Obsidian's Atom theme with WCAG AA contrast and pre-rendered native MathML.
colors:
  atom-sky: "#61afef"
  atom-sky-bright: "#70bdfc"
  cobalt-ink: "#0859ac"
  cobalt-deep: "#074d94"
  obsidian-slate: "#272b34"
  charcoal-card: "#20242b"
  deep-well: "#1a1e24"
  slate-hover: "#353b47"
  slate-hairline: "#424958"
  chalk-ink: "#dcddde"
  ash-muted: "#abb2bf"
  paper-canvas: "#fafafa"
  pure-sheet: "#ffffff"
  cool-vellum: "#eaeaeb"
  vellum-hover: "#dbdbdc"
  vellum-hairline: "#d0d2d6"
  graphite-ink: "#383a42"
  pewter-muted: "#555864"
  sage-correct: "#98c379"
  forest-correct: "#236927"
  coral-wrong: "#e06c75"
  crimson-wrong: "#b52b22"
  amber-partial: "#e5c07b"
  ochre-partial: "#7a5200"
  cyan-accent: "#56b6c2"
  cerulean-accent: "#006694"
  orchid-source: "#c678dd"
  plum-source: "#891e87"
typography:
  display:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "2.5rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1.5rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.01em"
  title:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1.15rem"
    fontWeight: 700
    lineHeight: 1.25
  body:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "0.84rem"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0.01em"
  mono:
    fontFamily: "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "0.88rem"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  xs: "5px"
  sm: "7px"
  md: "10px"
  lg: "12px"
  pill: "999px"
spacing:
  xs: "6px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "24px"
components:
  button-primary:
    backgroundColor: "{colors.atom-sky}"
    textColor: "{colors.deep-well}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "10px 16px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.atom-sky-bright}"
    textColor: "{colors.deep-well}"
  button-secondary:
    backgroundColor: "{colors.deep-well}"
    textColor: "{colors.chalk-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "10px 16px"
    height: "44px"
  tab-active:
    backgroundColor: "{colors.atom-sky}"
    textColor: "{colors.deep-well}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "10px 14px"
    height: "44px"
  card-question:
    backgroundColor: "{colors.charcoal-card}"
    textColor: "{colors.chalk-ink}"
    rounded: "{rounded.lg}"
    padding: "20px"
  input-field:
    backgroundColor: "{colors.deep-well}"
    textColor: "{colors.chalk-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "10px 14px"
    height: "44px"
  badge-course:
    backgroundColor: "{colors.deep-well}"
    textColor: "{colors.amber-partial}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: "4px 10px"
---

# Design System: Bank Soal Interaktif Semester 5

## Overview

**Creative North Star: "The Quiet Exam Desk"**

Bank Soal Interaktif Semester 5 dirancang sebagai meja belajar digital yang tenang, terstruktur, dan presisi—memadukan disiplin tipografi lembar kerja ujian akademik dengan palet gelap dan terang khas tema Obsidian `Atom`. Setiap berkas adalah dokumen HTML mandiri (*offline-first*) yang bekerja identik di dalam `<iframe>` *sandbox* `blob:` milik plugin Obsidian `html-docs` maupun di peramban mandiri tanpa ketergantungan jaringan atau berkas eksternal.

Seluruh permukaan dan kontrol mengutamakan keterbacaan rumus, kejelasan soal, dan keheningan visual (*refined and restrained*). Warna aksen dihemat hanya untuk penanda fokus keyboard, tab aktif, tautan navigasi, dan tombol aksi utama, sementara umpan balik jawaban (benar, parsial, kurang tepat) berbicara melalui bingkai penuh halus dan status teks eksplisit. Sistem ini menolak dekorasi mengilap, kartu bersarang berbingkai ganda, serta garis sisi (*side-tab*) pada kotak bersudut membulat.

**Key Characteristics:**
- **Dual-theme Atom harmony:** menyatu otomatis dengan variabel tema Obsidian (`--obsidian-bg`, `--obsidian-text`, `--obsidian-border`) sekaligus menyediakan tombol alih tema dengan persistensi `localStorage`.
- **WCAG AA contrast floor:** seluruh pasangan teks, placeholder, tautan, tombol, dan status `:hover` di Mode Gelap maupun Mode Terang memenuhi kontras ≥ 4.5:1 (≥ 5.0:1 untuk aksen utama).
- **Zero-dependency math & diagrams:** seluruh notasi matematika dikompilasi menjadi native HTML5 MathML (`<math>`) dan seluruh diagram SVG memakai peran warna semantik adaptif untuk gelap dan terang.
- **Tactile keyboard & touch discipline:** target sentuh minimum 44px, cincin `:focus-visible` konsisten, navigasi panah WAI-ARIA pada `role="tablist"`, dan dukungan `@media (prefers-reduced-motion: reduce)`.

## Colors

Palet ini berakar pada tema Obsidian **Atom One Dark** dan **Atom One Light** yang telah dikeraskan agar seluruh peran semantik dan kontrol interaktif melampaui ambang kontras WCAG AA di kedua mode.

### Primary
- **Atom Sky** (`#61afef` di Mode Gelap; hover **Atom Sky Bright** `#70bdfc`): Aksen utama untuk tombol primer (*Tampilkan Kunci & Pembahasan*), tab aktif, tautan navigasi, cincin `:focus-visible`, dan kursor teks (`caret-color`). Dipasangkan dengan teks **Deep Well** (`#1a1e24`, kontras 7.08:1).
- **Cobalt Ink** (`#0859ac` di Mode Terang; hover **Cobalt Deep** `#074d94`): Varian Mode Terang yang digelapkan dari biru Atom agar lolos kontras ≥ 5.0:1 di atas **Pure Sheet**, **Paper Canvas**, **Cool Vellum**, dan **Vellum Hover**, serta ≥ 6.6:1 dengan teks putih **Pure Sheet**.

### Secondary (Semantic Feedback & Diagram Roles)
- **Sage Correct / Forest Correct** (`#98c379` gelap / `#236927` terang): Status jawaban benar, kunci terbuka, dan simpul positif/optimal pada diagram SVG.
- **Coral Wrong / Crimson Wrong** (`#e06c75` gelap / `#b52b22` terang): Status jawaban kurang tepat, aksi reset saat hover, dan simpul negatif/overfitting pada diagram SVG.
- **Amber Partial / Ochre Partial** (`#e5c07b` gelap / `#7a5200` terang): Status draf tersimpan, nilai parsial (*ordering*/*matching*), lencana mata kuliah, dan kotak catatan peringatan.
- **Cyan Accent / Cerulean Accent** (`#56b6c2` gelap / `#006694` terang) & **Orchid Source / Plum Source** (`#c678dd` gelap / `#891e87` terang): Lencana sumber arsip ujian dan kategori lapisan arsitektur pada diagram AI (konvolusi/pooling).

### Neutral
- **Mode Gelap:** kanvas halaman **Obsidian Slate** (`#272b34`, fallback `--obsidian-bg`), permukaan kartu **Charcoal Card** (`#20242b`), sumur input/kode/diagram **Deep Well** (`#1a1e24`), latar hover **Slate Hover** (`#353b47`), batas halus **Slate Hairline** (`#424958`), teks utama **Chalk Ink** (`#dcddde`), teks sekunder & placeholder **Ash Muted** (`#abb2bf`).
- **Mode Terang:** kanvas halaman **Paper Canvas** (`#fafafa`), permukaan kartu **Pure Sheet** (`#ffffff`), sumur input/kode/lencana **Cool Vellum** (`#eaeaeb`), latar hover **Vellum Hover** (`#dbdbdc`), batas halus **Vellum Hairline** (`#d0d2d6`), teks utama **Graphite Ink** (`#383a42`), teks sekunder & placeholder **Pewter Muted** (`#555864`).

### Canonical CSS Variable Contract
Setiap berkas bank soal baru wajib memakai satu kosakata variabel kanonik (tanpa menduplikasi nama berbeda antar mata kuliah): `--bg` (`var(--obsidian-bg, ...)`), `--surface`, `--surface-alt`, `--interactive-hover`, `--text` (`var(--obsidian-text, ...)`), `--muted`, `--border` (`var(--obsidian-border, ...)`), `--accent`, `--accent-hover`, `--on-accent`, `--success`, `--error`, `--warning`, serta peran SVG `--svg-bg`, `--svg-ink`, `--svg-{neutral,blue,teal,green,amber,red}-{bg,bd,tx}`.

### Named Rules
**The Obsidian Fallback Rule.** Jangan menimpa `--obsidian-bg`, `--obsidian-text`, atau `--obsidian-border` langsung di `:root`. Baca ketiganya sebagai prioritas pertama via `var(--obsidian-bg, var(--theme-bg))`, dan hanya timpa `--bg`/`--text`/`--border` saat pengguna secara eksplisit memilih `[data-theme="light"]` atau `[data-theme="dark"]`.

**The Composed Dark Diagram Rule.** Diagram SVG di Mode Gelap tidak boleh memakai kotak putih `#ffffff` maupun `filter: invert()`. Setiap simpul berwarna wajib memakai permukaan gelap bertint semantik (mis. `#1f3045`, `#19363a`, `#1e3324`, `#382e1c`, `#3b2226`) di atas kanvas **Deep Well** (`#1a1e24`) dengan `fill="var(--svg-ink)"` di elemen akar `<svg>`.

## Typography

**Display & Body Font:** `system-ui, -apple-system, "Segoe UI", sans-serif` (offline-first, tanpa ketergantungan font CDN maupun font unbundled seperti `Inter`).
**Code & Tabular Font:** `"JetBrains Mono", "Fira Code", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`.
**Math Voice:** Native HTML5 MathML (`<math>`, mewarisi `color: inherit` pada `1.08em` inline dan `1.12em` display).

**Character:** Fungsional, netral, dan tenang untuk pembacaan teknis panjang. Penekanan dibentuk oleh lompatan ukuran tegas antar level judul (`≥ 1.25×`), `text-wrap: balance` pada semua heading, dan `font-variant-numeric: tabular-nums` pada skor, progres, dan tabel angka.

### Hierarchy
- **Display (`h1`)** (`700`, `clamp(1.75rem, 5.5vw, 2.65rem)`, line-height `1.25`, tracking `-0.03em`): Judul bab di header halaman.
- **Headline (`h2`)** (`700`, `1.5rem`, line-height `1.25`): Judul kelompok soal (*Pilihan Ganda*, *Esai*) dengan garis pemisah bawah tipis.
- **Title (`h3`)** (`700`, `1.15rem`, line-height `1.25`): Nomor dan topik tiap soal di dalam kartu.
- **Body (`p`, `li`)** (`400`, `1rem`, line-height `1.65`, lebar maksimum `70ch`): Naskah soal, instruksi, dan pembahasan.
- **Label (`.course`, `.badge`, `button`, `.source`)** (`600`, `0.84rem–0.92rem`, line-height `1.4`): Identitas mata kuliah, sumber arsip, status pengerjaan, dan label tombol.
- **Monospace (`code`, `pre`)** (`400`, `0.88rem`, line-height `1.5`): Pseudocode, perintah, *reference string*, dan potongan kode.

### Named Rules
**The 70ch Reading Measure Rule.** Paragraf soal, subjudul, dan pembahasan dibatasi pada `max-width: 70ch` agar pelacakan mata tetap nyaman di layar lebar, sementara tabel, blok kode, dan diagram tetap memanfaatkan lebar penuh kartu.

**The Inherited Math Color Rule.** Elemen `<math>` tidak pernah diberi warna teks tetap; selalu gunakan `color: inherit` agar rumus di dalam tombol aktif, tautan, atau panel umpan balik otomatis menjaga kontras penuh.

## Layout

Struktur halaman selalu satu kolom terpusat di dalam landmark `<main>` dengan lebar maksimum `50rem–52rem` (`800px–832px`) dan margin horizontal responsif `min(100% - 2rem, 52rem)`. Header menampilkan identitas mata kuliah + tombol alih tema dalam satu baris fleksibel, diikuti judul bab, ringkasan komposisi/progres, dan navigasi cepat berbentuk baris *pill* yang membungkus rapi (`flex-wrap: wrap`).

Ritme vertikal mengikuti skala rapat-dalam-kelompok (`6px–12px` antar pilihan jawaban dan tag) dan longgar-antar-bagian (`18px–24px` antar kartu soal, `36px` antar kelompok soal). Pada breakpoint mobile (`@media (max-width: 36rem)` hingga `40rem`), padding halaman dan kartu diringkas (`12px–14px`), grid menjodohkan/mengurutkan runtuh ke 1 kolom, dan tombol aksi primer/reset melebar `width: 100%` agar mudah dijangkau ibu jari. Semua `<table>` wajib berada di dalam `.table-wrap { overflow-x: auto; }` agar tidak pernah memicu scroll horizontal halaman.

## Elevation & Depth

Sistem ini memakai **tonal layering halus yang dipadukan bayangan lembut tipis**. Kedalaman dibangun terutama lewat tangga kecerahan permukaan—dari kanvas halaman (`#272b34` / `#fafafa`), ke kartu soal (`#20242b` / `#ffffff`), hingga sumur input/kode/pembahasan (`#1a1e24` / `#eaeaeb`)—ditegaskan oleh *hairline border* `1px`. Bayangan hanya hadir sebagai jangkar halus di kartu tingkat atas, bukan efek melayang dramatis.

### Shadow Vocabulary
- **Card Ambient Dark** (`box-shadow: 0 2px 8px rgba(0, 0, 0, 0.28)`): Memisahkan kartu soal dan banner ringkasan secara halus dari latar **Obsidian Slate**.
- **Card Ambient Light** (`box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06)`): Memberi tepian lembut pada kartu **Pure Sheet** di atas **Paper Canvas**.
- **Focus Ring** (`outline: 2px solid var(--accent); outline-offset: 2px;`): Indikator fokus keyboard berprioritas tinggi di semua elemen interaktif, ditambah `box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 22%, transparent)` pada `<textarea>` saat aktif.

### Named Rules
**The No Nested Cards Rule.** Kotak catatan (`.note-box`, `.notice`), daftar subsoal (`.subq-list`), dan bingkai diagram (`.diagram-frame`) di dalam kartu soal tidak boleh memakai bingkai `border: 1px solid` menyerupai kartu di dalam kartu. Bedakan wilayah tersebut lewat tint latar halus (`--surface-alt` atau `color-mix`) dan spasi dalam yang lapang.

## Shapes

Bahasa bentuk bersifat lembut namun terukur (*quiet geometric*): tidak terlalu tajam (0px) dan tidak terlalu membulat seperti aplikasi mainan.

- **Kartu soal & banner status:** sudut membulat lembut (`10px–12px` / `0.65rem–0.75rem`) dengan batas `1px solid var(--border)`.
- **Tombol, tab, input, kotak pembahasan, & blok kode:** sudut membulat ringkas (`7px–8px` / `0.45rem–0.5rem`).
- **Lencana mata kuliah & tag sumber:** sudut kecil (`5px–6px` / `0.35rem`) atau *pill* penuh (`999px`) khusus untuk chip header ringkas.
- **Panel umpan balik & pembahasan:** selalu memakai *full border* `1px` bernuansa warna status (`border-color: var(--success|error|warning)` atau `color-mix(in srgb, var(--accent) 32%, var(--border))`).

### Named Rules
**The Full-Border Feedback Rule.** Dilarang memasang garis sisi tebal atau mengubah warna satu sisi saja (`border-left: 3px/4px` atau `border-left-color`) pada kotak bersudut membulat. Gunakan batas penuh bernuansa halus dan tint latar 10–16%.

## Components

Semua komponen interaktif mengikuti lantai tinggi sentuh minimum **`44px`**, transisi spesifik berdurasi singkat (`150ms ease` pada `background-color`, `border-color`, `color`—tidak pernah `transition: all`), dan mematikan durasi transisi di bawah `@media (prefers-reduced-motion: reduce)` tanpa menghilangkan perubahan warna state.

### Buttons
- **Character:** Presisi, mudah dipindai, dan tidak bersaing untuk perhatian.
- **Shape:** Sudut membulat ringkas (`7px–8px`), `min-height: 44px`, padding `8px 16px`, `font-weight: 600`.
- **Primary:** Latar `--accent`, teks `--on-accent`, border `--accent`. Digunakan eksklusif untuk aksi membuka kunci/pembahasan atau memeriksa jawaban.
- **Secondary / Utility:** Latar `--surface-alt`, teks `--text`, border `--border` (tombol alih tema, reset jawaban).
- **Hover / Focus:** Primer bergeser ke `--accent-hover`; sekunder menyorot `border-color: var(--accent)` (atau `--error` untuk tombol reset). Fokus keyboard selalu memunculkan cincin `:focus-visible`.

### Tabs & Quick Navigation
- **Character:** Baris navigasi fleksibel untuk berpindah soal atau menyaring sumber kuis tanpa memuat ulang DOM.
- **Style:** Tab tidak aktif memakai `--surface-alt` + `--muted`; tab aktif memakai `--accent` + `--on-accent`. Tautan `.quiz-nav a` memakai `--surface` + `--border` + `--accent`.
- **Keyboard & ARIA:** Wadah memakai `role="tablist"`, tiap tombol memakai `role="tab"`, `aria-selected`, dan *roving* `tabindex` (`0` pada aktif, `-1` pada lainnya) dengan dukungan `ArrowLeft`, `ArrowRight`, `Home`, dan `End`.

### Question Cards & Solution Panels
- **Character:** Unit mandiri per soal dengan hierarki jelas: header/sumber → naskah soal & media → kontrol jawaban → baris status & aksi → panel pembahasan tersembunyi.
- **Corner Style & Background:** Radius `10px–12px`, latar `--surface`, batas `1px solid var(--border)`, padding adaptif `clamp(1rem, 3vw, 1.5rem)`.
- **Result States:** Kartu berubah border ke `color-mix(in srgb, var(--success|error|warning) 55%, var(--border))` sesuai hasil evaluasi, dilengkapi `role="status" aria-live="polite"`.
- **Solution Panel:** Tersembunyi secara default (`hidden` / toggle `aria-expanded`), memakai latar `color-mix(in srgb, var(--accent) 5%, var(--surface-alt))` dan full border `color-mix(in srgb, var(--accent) 32%, var(--border))`.

### Inputs, Radio Choices & Essay Workspaces
- **Character:** Jelas batasnya, nyaman diketik, dan aman dari bocoran jawaban.
- **Text / Numeric / Select:** Latar `--bg` atau `--surface-alt`, batas `1px solid var(--border)`, `min-height: 44px`, placeholder bertint `--muted` (`opacity: 1`).
- **Essay Textarea:** Lebar penuh, `min-height: 10.5rem`, `resize: vertical`, `caret-color: var(--accent)`, tersimpan otomatis ke `localStorage`.
- **Multiple Choice:** Baris klik penuh (`min-height: 44px`) baik sebagai `<fieldset><label>` (radio/checkbox ber-`accent-color: var(--accent)`) maupun tombol opsi `.opt-btn` dengan update DOM inkremental (tanpa menghancurkan fokus).

### Badges & Course Identifiers
- **Character:** Penanda konteks cepat yang hemat ruang di bagian atas halaman atau kartu.
- **Style:** Latar `--surface-alt` (atau tint lembut 12–16%), batas `1px`, font `0.78rem–0.84rem` bobot `600–700`, memakai `--warning` untuk identitas mata kuliah dan `--accent` / `--mauve` untuk sumber arsip.

### Pre-Rendered MathML & Adaptive SVG Diagrams
- **Character:** Komponen khas bank soal akademik yang tahan *sandbox* Obsidian `html-docs`.
- **Math:** Elemen `<math>` murni hasil kompilasi KaTeX lokal (`output: "mathml"`), dibungkus `<span class="math-display">` untuk persamaan display yang bisa digulir horizontal (`overflow-x: auto`) tanpa memotong layar mobile.
- **SVG Diagrams:** Dibungkus kontainer tanpa border kartu bersarang (`background: var(--svg-bg)`), memiliki `role="img"` + `aria-label` deskriptif, dan memetakan seluruh warna node/garis/teks ke variabel `--svg-*`.

## Do's and Don'ts

### Do:
- **Do** kompilasikan seluruh notasi LaTeX ke native HTML5 `<math>` sebelum berkas disimpan agar 100% berfungsi di dalam `blob:` iframe Obsidian `html-docs` maupun browser offline.
- **Do** pertahankan kontras ≥ 4.5:1 di Mode Gelap dan Mode Terang untuk teks isi, tautan, tombol primer, lencana, placeholder (`::placeholder { color: var(--muted); opacity: 1; }`), dan state `:hover`.
- **Do** jaga ukuran target sentuh minimum `44px` pada semua tombol, tab, tautan navigasi soal, input, dan label pilihan ganda.
- **Do** sinkronkan label tombol alih tema dengan tema yang sedang aktif saat halaman dimuat (`"Mode Terang"` saat gelap aktif, `"Mode Gelap"` saat terang aktif) dan simpan pilihan ke `localStorage`.
- **Do** perbarui state jawaban dan filter tab secara inkremental di DOM agar fokus keyboard dan posisi scroll tidak hilang.

### Don't:
- **Don't** memuat skrip/CSS/font eksternal lewat jalur relatif (`../../assets/katex/*`) atau CDN karena gagal termuat di *sandbox* `blob:` Obsidian `html-docs`.
- **Don't** membocorkan jawaban benar di atribut `placeholder` input isian angka/singkat (selalu gunakan petunjuk format netral).
- **Don't** memakai `border-left: 3px/4px` atau `border-left-color` sepihak pada panel pembahasan/umpan balik bersudut membulat.
- **Don't** menggunakan `MutationObserver` global pada `document.body`, `transition: all`, atau `outline: none` tanpa indikator fokus pengganti.
- **Don't** memaksa kotak diagram latar `#ffffff` pada Mode Gelap atau menulis warna hex statis di dalam atribut `fill`/`stroke` SVG.
