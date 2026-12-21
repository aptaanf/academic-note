with open('scratch/gen_p02_part2.py', 'r', encoding='utf-8') as f:
    text = f.read()

old_q2 = '''p02s10_q2 = build_mcq(
    "p02s10q2", "C3", "LKP P2 no.2a",
    "Variasi LKP P2 Soal 2a: Diberikan Paket A dengan TA(n) = 0,1 n log₂ n mikrodetik dan Paket B dengan TB(n) = 5n mikrodetik. Untuk ukuran masukan n = 1024 record (di mana log₂ 1024 = 10), berapakah selisih waktu penghematan TB(n) - TA(n)?",
    "Paket A menghemat waktu sebesar 5017,6 mikrodetik dibanding Paket B",
    [
        ("Paket A menghemat waktu sebesar 4100,0 mikrodetik dibanding Paket B", "Salah menghitung TA: 0,1 * 1024 * 10 = 1024 alih-alih 102,4."),
        ("Paket A menghemat waktu sebesar 2560,0 mikrodetik dibanding Paket B", "Hanya menghitung separuh dari total waktu eksekusi Paket B."),
        ("Paket A menghemat waktu sebesar 1024,5 mikrodetik dibanding Paket B", "Mencampuradukkan nilai ukuran masukan n dengan selisih waktu eksekusi.")
    ],
    p2s10_kp[1],
    "TA(1024) = 0,1 * 1024 * 10 = 102,4 mikrodetik. TB(1024) = 5 * 1024 = 5120 mikrodetik. Selisih = 5120 - 102,4 = 5017,6 mikrodetik (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]"
)'''

new_q2 = '''p02s10_q2 = build_mcq(
    "p02s10q2", "C3", "LKP P2 no.2a",
    "Variasi LKP P2 Soal 2a: Diberikan Paket A dengan TA(n) = 0,1 n log₂ n mikrodetik dan Paket B dengan TB(n) = 5n mikrodetik. Untuk ukuran masukan n = 1024 record (di mana log₂ 1024 = 10), berapakah selisih waktu penghematan TB(n) - TA(n)?",
    "Paket A menghemat waktu sebesar 4096,0 mikrodetik dibanding Paket B",
    [
        ("Paket A menghemat waktu sebesar 5017,6 mikrodetik dibanding Paket B", "Salah mengalikan 0,1 * 10 = 0,1 alih-alih 1 sehingga mengira TA = 102,4 mikrodetik."),
        ("Paket A menghemat waktu sebesar 2560,0 mikrodetik dibanding Paket B", "Hanya menghitung separuh dari total waktu eksekusi Paket B."),
        ("Paket A menghemat waktu sebesar 1024,0 mikrodetik dibanding Paket B", "Tertukar antara nilai selisih penghematan dengan total waktu pemrosesan Paket A.")
    ],
    p2s10_kp[1],
    "TA(1024) = 0,1 * 1024 * 10 = 1024 mikrodetik. TB(1024) = 5 * 1024 = 5120 mikrodetik. Selisih penghematan = 5120 - 1024 = 4096 mikrodetik (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]"
)'''

old_verify = '''ta = 0.1 * 1024 * 10
    tb = 5 * 1024
    assert round(tb - ta, 1) == 5017.6'''

new_verify = '''ta = 0.1 * 1024 * 10
    tb = 5 * 1024
    assert round(tb - ta, 1) == 4096.0'''

text = text.replace(old_q2, new_q2)
text = text.replace(old_verify, new_verify)

with open('scratch/gen_p02_part2.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed p02s10_q2 successfully!")
