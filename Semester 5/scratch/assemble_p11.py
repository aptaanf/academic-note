# -*- coding: utf-8 -*-
"""
Assembles all sections into P11_Jaringan_Bayesian.md cleanly.
"""
import os
import sys

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

# Import parts from dedicated modules or read them
from build_full_p11 import get_part_1

# Read subbab 1_2 text from gen_subbab1_2.py content
with open(r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\scratch\gen_subbab1_2.py", "r", encoding="utf-8") as f:
    text_1_2_raw = f.read()

# Read subbab 3_4 text
with open(r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\scratch\gen_subbab3_4.py", "r", encoding="utf-8") as f:
    text_3_4_raw = f.read()

# Read subbab 5_6 text
with open(r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\scratch\gen_subbab5_6.py", "r", encoding="utf-8") as f:
    text_5_6_raw = f.read()

# Read subbab 7_8 text
with open(r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\scratch\gen_subbab7_8.py", "r", encoding="utf-8") as f:
    text_7_8_raw = f.read()

# Read flashcards, latsol, map
with open(r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\scratch\gen_flashcards_latsol_map.py", "r", encoding="utf-8") as f:
    text_flm_raw = f.read()

def extract_content(py_code):
    # Find content = r"""...""" or content = """..."""
    start_token = 'content = r"""'
    alt_token = 'content = """'
    if start_token in py_code:
        idx = py_code.find(start_token) + len(start_token)
    elif alt_token in py_code:
        idx = py_code.find(alt_token) + len(alt_token)
    else:
        raise ValueError("Could not find start token")
    end_token = '"""'
    end_idx = py_code.rfind(end_token)
    return py_code[idx:end_idx]

part1 = get_part_1()
part1_2 = extract_content(text_1_2_raw)
part3_4 = extract_content(text_3_4_raw)
part5_6 = extract_content(text_5_6_raw)
part7_8 = extract_content(text_7_8_raw)
part_flm = extract_content(text_flm_raw)

full_document = part1 + "\n" + part1_2.strip() + "\n\n" + part3_4.strip() + "\n\n" + part5_6.strip() + "\n\n" + part7_8.strip() + "\n\n" + part_flm.strip() + "\n"

with open(target_path, "w", encoding="utf-8") as f:
    f.write(full_document)

print(f"P11 note assembled successfully. File size: {os.path.getsize(target_path)} bytes.")
