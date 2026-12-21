import re
import html
import sys

sys.stdout.reconfigure(encoding='utf-8')

def analyze_cheatsheet(html_file):
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split Sisi A and Sisi B
    parts = content.split('<div class="page" id="sisi-b">')
    sisi_a_html = parts[0].split('<div class="page" id="sisi-a">')[1]
    sisi_b_html = parts[1].split('</body>')[0]

    def get_clean_text(h):
        s = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', h, flags=re.DOTALL)
        s = re.sub(r'<(br|p|li|tr|th|td)[^>]*>', ' ', s)
        s = re.sub(r'<[^>]+>', '', s)
        s = html.unescape(s)
        s = re.sub(r'\s+', ' ', s)
        return s.strip()

    text_a = get_clean_text(sisi_a_html)
    text_b = get_clean_text(sisi_b_html)

    diagrams_a = len(re.findall(r'class="diagram-box"', sisi_a_html))
    diagrams_b = len(re.findall(r'class="diagram-box"', sisi_b_html))

    chars_a = len(text_a) + (diagrams_a * 300)
    chars_b = len(text_b) + (diagrams_b * 300)
    total_chars = chars_a + chars_b
    diff_pct = abs(chars_a - chars_b) / max(chars_a, chars_b) * 100

    print("=== HASIL ANALISIS KARAKTER CHEATSHEET ===")
    print(f"Sisi A: {chars_a} karakter (Teks: {len(text_a)}, Diagram: {diagrams_a} x 300)")
    print(f"Sisi B: {chars_b} karakter (Teks: {len(text_b)}, Diagram: {diagrams_b} x 300)")
    print(f"Total : {total_chars} karakter (Target anggaran: 7.000 - 8.000)")
    print(f"Selisih Antar-Sisi: {diff_pct:.2f}% (Batas: <= 15%)")
    
    # Section breakdown
    print("\n--- Rincian Sisi A ---")
    sections_a = re.findall(r'<div class="sec-title">(.*?)</div>\s*<div class="sec-content">(.*?)</div>\s*</div>', sisi_a_html, re.DOTALL)
    for title, body in sections_a:
        s = get_clean_text(body)
        print(f"  • {title}: {len(s)} karakter")

    print("\n--- Rincian Sisi B ---")
    sections_b = re.findall(r'<div class="sec-title">(.*?)</div>\s*<div class="sec-content">(.*?)</div>\s*</div>', sisi_b_html, re.DOTALL)
    for title, body in sections_b:
        s = get_clean_text(body)
        print(f"  • {title}: {len(s)} karakter")

    # Prohibited words
    prohibited = ['menit', 'jam', '⏱']
    found_p = []
    for w in prohibited:
        if re.search(rf'\b{w}\b', text_a + ' ' + text_b, re.I):
            found_p.append(w)
    has_chk = bool(re.search(r'-\s*\[[\sxX]\]', content))
    
    print("\n--- Cek Kepatuhan Parameter ---")
    print(f"Kata Terlarang (menit, jam, durasi): {'NOL (PATUH)' if not found_p else f'VIOLATION: {found_p}'}")
    print(f"Pola Checklist (- [ ]): {'NOL (PATUH)' if not has_chk else 'VIOLATION'}")

if __name__ == '__main__':
    analyze_cheatsheet('cheatsheet/Sistem Operasi/cheatsheet_SO.html')
