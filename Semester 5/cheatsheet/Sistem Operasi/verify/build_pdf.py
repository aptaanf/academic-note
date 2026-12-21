import os
import subprocess
import pypdf

brave_path = r'C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe'
html_path = os.path.abspath('cheatsheet/Sistem Operasi/cheatsheet_SO.html')
pdf_path = os.path.abspath('cheatsheet/Sistem Operasi/cheatsheet_SO.pdf')

cmd = [
    brave_path,
    '--headless',
    '--disable-gpu',
    f'--print-to-pdf={pdf_path}',
    '--no-pdf-header-footer',
    f'file:///{html_path}'
]

print("Rendering PDF with Brave...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Exit code:", res.returncode)

if os.path.exists(pdf_path):
    print("PDF generated successfully:", pdf_path, "Size:", os.path.getsize(pdf_path))
    reader = pypdf.PdfReader(pdf_path)
    page_count = len(reader.pages)
    print(f"Total Pages in PDF: {page_count} (Target: EXACTLY 2)")
    for i, p in enumerate(reader.pages):
        print(f"Page {i+1} dimensions: {p.mediabox.width} x {p.mediabox.height} pt")
else:
    print("Error: PDF was not generated!")
