with open('scratch/gen_p02_part1.py', 'r', encoding='utf-8') as f:
    text = f.read()

old_s = '("Karena jumlah simpul |V| selalu bernilai tepat sama dengan jumlah sisi |E| pada setiap graf terhubung.", "Miskonsepsi struktur graf: |E| dan |V| umumnya berbeda jauh.")'
new_s = '("Karena jumlah simpul |V| selalu diasumsikan bernilai persis sama dengan jumlah sisi |E| pada setiap representasi struktur graf terhubung secara universal.", "Miskonsepsi struktur graf: |E| dan |V| umumnya berbeda jauh.")'
assert old_s in text, "old_s not found"
text = text.replace(old_s, new_s)

with open('scratch/gen_p02_part1.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated p02s05q3 successfully!")
