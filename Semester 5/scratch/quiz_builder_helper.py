import os
import json
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Load template from update_render_script.py or define it
with open("output/update_render_script.py", "r", encoding="utf-8") as f:
    code = f.read()
# Extract template_html
start_idx = code.find('template_html = """') + len('template_html = """')
end_idx = code.find('"""\n\npilot_files =')
TEMPLATE_HTML = code[start_idx:end_idx]

def save_quiz(pertemuan, subbab, judul, heading_ref, questions, verify_script_code=None):
    fname_base = f"analgor-p{pertemuan:02d}-quiz-subbab-{subbab:02d}"
    data = {
        "meta": {
            "pertemuan": pertemuan,
            "subbab": subbab,
            "judul": judul,
            "heading_ref": heading_ref
        },
        "questions": questions
    }
    
    # 1. Save JSON
    json_path = os.path.join("output/data", f"{fname_base}.json")
    os.makedirs("output/data", exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[SAVED JSON] {json_path}")
    
    # 2. Render HTML (Catppuccin Latte)
    title = f"Kuis Interaktif Subbab {subbab}: {judul}"
    html = TEMPLATE_HTML.replace("__TITLE__", title)
    html = html.replace("__P_NUM__", str(pertemuan))
    html = html.replace("__S_NUM__", str(subbab))
    html = html.replace("__QUIZ_RAW_DATA__", json.dumps(data, ensure_ascii=False))
    
    html_path = os.path.join("output/quiz", f"{fname_base}.html")
    os.makedirs("output/quiz", exist_ok=True)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[RENDERED HTML] {html_path}")
    
    # 3. Sync to attachments
    att_path = os.path.join("attachments", f"{fname_base}.html")
    os.makedirs("attachments", exist_ok=True)
    shutil.copyfile(html_path, att_path)
    print(f"[SYNCED ATTACHMENT] {att_path}")
    
    # 4. Save verify script if provided
    if verify_script_code:
        v_path = os.path.join("output/verify", f"verify_{fname_base}.py")
        os.makedirs("output/verify", exist_ok=True)
        with open(v_path, "w", encoding="utf-8") as f:
            f.write(verify_script_code)
        print(f"[SAVED VERIFY] {v_path}")

print("quiz_builder_helper ready!")
