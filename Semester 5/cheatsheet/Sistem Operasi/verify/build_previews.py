import os
import subprocess

brave_path = r'C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe'
html_path = 'cheatsheet/Sistem Operasi/cheatsheet_SO.html'

with open(html_path, 'r', encoding='utf-8') as f:
    full_html = f.read()

# Split into Sisi A and Sisi B
parts = full_html.split('<div class="page" id="sisi-b">')
head_and_sisi_a = parts[0]
sisi_b_and_tail = parts[1]

# In head_and_sisi_a, find start of sisi-a
sisi_a_content = head_and_sisi_a.split('<div class="page" id="sisi-a">')[1]
# remove trailing body tags from sisi_b
sisi_b_content = sisi_b_and_tail.split('</body>')[0]

pages = [
    ('preview_sisiA.png', sisi_a_content),
    ('preview_sisiB.png', sisi_b_content)
]

for out_name, content in pages:
    page_html_path = os.path.abspath(f'cheatsheet/Sistem Operasi/verify/temp_{out_name}.html')
    png_path = os.path.abspath(f'cheatsheet/Sistem Operasi/{out_name}')
    
    # 150 DPI A4 page is exactly 1240 x 1754 px
    doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: white; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif; }}
  .page {{ width: 1240px; height: 1754px; padding: 59px; box-sizing: border-box; overflow: hidden; }}
  .header-band {{ background: #222; color: #fff; padding: 7px 10px; border-bottom: 2px solid #000; }}
  .header-title {{ font-size: 17pt; font-weight: 800; display: flex; justify-content: space-between; align-items: baseline; }}
  .header-subtitle {{ font-size: 10.5pt; color: #ddd; margin-top: 2px; font-style: italic; }}
  .peta-materi {{ background: #f0f0f0; border: 1px solid #ccc; border-left: 4px solid #333; padding: 5px 8px; margin: 5px 0 6px 0; font-size: 10.2pt; line-height: 1.15; }}
  .columns {{ display: flex; gap: 24px; width: 100%; }}
  .col {{ flex: 1; width: 549px; max-width: 549px; display: flex; flex-direction: column; gap: 6px; }}
  .section {{ border: 1px solid #999; background: #fff; margin-bottom: 3px; }}
  .sec-title {{ background: #333; color: #fff; font-size: 12.2pt; font-weight: bold; padding: 4px 6px; }}
  .sec-content {{ padding: 5px 6px; font-size: 11pt; line-height: 1.18; }}
  ul {{ list-style: none; padding-left: 0; }}
  li {{ position: relative; padding-left: 12px; margin-bottom: 2.5px; }}
  li::before {{ content: "▸"; position: absolute; left: 0; color: #444; font-size: 10pt; }}
  b, strong {{ font-weight: 700; color: #000; }}
  code {{ font-family: Consolas, monospace; font-size: 10.5pt; background: #eee; padding: 1px 3px; border: 1px solid #ddd; }}
  table.ctable {{ width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 10.2pt; line-height: 1.12; }}
  table.ctable th, table.ctable td {{ border: 1px solid #888; padding: 2.5px 4px; vertical-align: top; }}
  table.ctable th {{ background: #e6e6e6; font-weight: bold; }}
  .cbox {{ background: #f7f7f7; border-left: 3.5px solid #444; padding: 3px 6px; margin: 3px 0; font-size: 10.5pt; }}
  .diagram-box {{ border: 1px dashed #666; background: #fafafa; padding: 3px 6px; margin: 3px 0; text-align: center; font-family: Consolas, monospace; font-size: 10.2pt; line-height: 1.15; }}
</style>
</head>
<body>
<div class="page">
{content}
</body>
</html>"""
    
    with open(page_html_path, 'w', encoding='utf-8') as f:
        f.write(doc)
    
    cmd = [
        brave_path,
        '--headless',
        '--disable-gpu',
        f'--screenshot={png_path}',
        '--window-size=1240,1754',
        f'file:///{page_html_path}'
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(f"Generated {png_path}: exit={res.returncode}, exists={os.path.exists(png_path)}, size={os.path.getsize(png_path) if os.path.exists(png_path) else 0}")
    
    if os.path.exists(page_html_path):
        os.remove(page_html_path)

print("All previews generated.")
