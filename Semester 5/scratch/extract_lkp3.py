import pypdf
import sys

sys.stdout.reconfigure(encoding='utf-8')

reader = pypdf.PdfReader('extracted_lkp/Kumpulan LKP/LEMBAR KERJA RESPONSI PERTEMUAN 3 ANALGOR.pdf')
for i, page in enumerate(reader.pages):
    print(f"=== PAGE {i+1} ===")
    print(page.extract_text())
