import os
import subprocess

brave_path = r'C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe'
html_test = os.path.abspath('cheatsheet/Sistem Operasi/verify/test_ss.html')
png_test = os.path.abspath('cheatsheet/Sistem Operasi/verify/test_ss.png')

with open(html_test, 'w', encoding='utf-8') as f:
    f.write('<html><body style="margin:0; background:white;"><div style="width:1240px; height:1754px; background:#e0e0e0; border:2px solid black;"><h1>Page 1</h1></div></body></html>')

cmd = [brave_path, '--headless', '--disable-gpu', f'--screenshot={png_test}', '--window-size=1240,1754', f'file:///{html_test}']
res = subprocess.run(cmd, capture_output=True, text=True)
print('Screenshot exists:', os.path.exists(png_test), 'size:', os.path.getsize(png_test) if os.path.exists(png_test) else 0)

if os.path.exists(html_test): os.remove(html_test)
if os.path.exists(png_test): os.remove(png_test)
