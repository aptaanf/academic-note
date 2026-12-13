# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('KDJK.md', 'r', encoding='utf-8') as f:
    text = f.read()

has_crlf = "\r\n" in text
norm_text = text.replace("\r\n", "\n")

# Clean Wrapper 1
w1_marker = '# -*- coding: utf-8 -*-'
p3_marker = '# **📚 Pertemuan 3:'
w1_pos = norm_text.find(w1_marker)
p3_pos = norm_text.find(p3_marker)

if w1_pos != -1 and p3_pos != -1 and w1_pos < p3_pos:
    norm_text = norm_text[:w1_pos] + norm_text[p3_pos:]
    print("Cleaned Wrapper 1!")

# Clean Wrapper 2
p4_marker = '# **📚 Pertemuan 4:'
p4_pos = norm_text.find(p4_marker)
w2_pos = norm_text.rfind('"""\n\nwith open(r', 0, p4_pos)

if w2_pos != -1 and p4_pos != -1 and w2_pos < p4_pos:
    norm_text = norm_text[:w2_pos] + norm_text[p4_pos:]
    print("Cleaned Wrapper 2!")

if has_crlf:
    final_text = norm_text.replace("\n", "\r\n")
else:
    final_text = norm_text

with open('KDJK.md', 'wb') as f:
    f.write(final_text.encode('utf-8'))

print("KDJK.md cleaned successfully!")
