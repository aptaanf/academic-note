with open('scratch/gen_p01_part3.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_q3_lines = [
    'p01s08_q3 = build_mcq(\n',
    '    "p01s08q3", "C4", "LKP P1 no.3b",\n',
    '    "Pada analisis pohon kombinatorial LKP P1 Soal 3b dengan percabangan b = 3 dan 4 level keputusan, mengapa muncul dua interpretasi berbeda untuk jumlah node pada level ke-2 (9 node vs 3 node)?",\n',
    '    "Karena perbedaan konvensi indeks: sistem berakar nol menempatkan akar pada level 0 sehingga level 2 memuat 3² = 9, sedangkan sistem berakar satu menempatkan akar di level 1 sehingga level 2 memuat 3¹ = 3.",\n',
    '    [\n',
    '        ("Karena pohon keputusan secara otomatis memangkas separuh cabangnya menjadi 3 node jika dijalankan pada lingkungan sistem komputer berbasis cloud dengan arsitektur server paralel terdistribusi.", "Alasan hardware/cloud fiktif yang tidak berhubungan dengan matematika pohon."),\n',
    '        ("Karena faktor percabangan b = 3 selalu berkurang menjadi b = 1 pada level kedua akibat keterbatasan alokasi memori stack rekursif yang ditetapkan oleh sistem operasi pada lingkungan pengujian.", "Mengklaim faktor percabangan berubah sendiri pada runtime."),\n',
    '        ("Karena pada level genap seluruh simpul daun otomatis digabungkan kembali menjadi simpul induk tunggal oleh mekanisme pembersihan memori otomatis (garbage collector) saat program dijalankan.", "Miskonsepsi struktur pohon hierarki.")\n',
    '    ],\n',
    '    p1s8_kp[2],\n',
    '    "Perbedaan timbul dari konvensi indexing: 0-based root (level 2 = 3^2 = 9) vs 1-based root (level 2 = 3^1 = 3) (lihat [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]).",\n',
    '    "[[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]"\n',
    ')\n'
]

# Lines 240 to 252 (0-indexed: 239 to 252)
start_idx = None
end_idx = None
for i, line in enumerate(lines):
    if 'p01s08_q3 = build_mcq(' in line:
        start_idx = i
    if start_idx is not None and 'p1s8_q4 = {' in line:
        end_idx = i - 1
        break

print(f"Replacing lines {start_idx} to {end_idx}")
lines[start_idx:end_idx] = new_q3_lines

with open('scratch/gen_p01_part3.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("Updated gen_p01_part3.py successfully!")
