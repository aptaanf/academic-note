import json
import sys
import os
sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')
from scratch.quiz_builder_helper import save_quiz

# Fix 1: analgor-p01-quiz-subbab-05.json
p1_s5_path = "output/data/analgor-p01-quiz-subbab-05.json"
with open(p1_s5_path, "r", encoding="utf-8") as f:
    d = json.load(f)
for q in d["questions"]:
    if q["id"] == "p01s05q1":
        # Make opt 0 longer than correct (150 chars)
        q["options"][0]["text"] = "Kompilasi (bebas dari galat sintaks kode program), Eksekusi (berjalan lancar pada inti CPU), dan Terminasi (selesai tanpa kebocoran memori utama komputer)."
meta = d["meta"]
save_quiz(meta["pertemuan"], meta["subbab"], meta["judul"], meta["heading_ref"], d["questions"])

# Fix 2: analgor-p03-quiz-subbab-01.json
p3_s1_path = "output/data/analgor-p03-quiz-subbab-01.json"
with open(p3_s1_path, "r", encoding="utf-8") as f:
    d = json.load(f)
for q in d["questions"]:
    if q["id"] == "p03s01q2":
        q["options"][0]["text"] = "Algoritme membutuhkan durasi tepat 32 detik"
        q["options"][1]["text"] = "Algoritme membutuhkan durasi waktu tepat 128 detik"
        q["options"][2]["text"] = "Algoritme membutuhkan durasi tepat 256 detik"
        q["options"][3]["text"] = "Algoritme membutuhkan durasi tepat 64 detik"
meta = d["meta"]
save_quiz(meta["pertemuan"], meta["subbab"], meta["judul"], meta["heading_ref"], d["questions"])

print("Fixes applied successfully!")
