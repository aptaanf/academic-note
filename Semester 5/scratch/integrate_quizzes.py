# -*- coding: utf-8 -*-
"""
Integrate all 60 interactive quizzes into Analgor_dengan_kuis.md
Without modifying the original Analgor.md.
Preserving CRLF line endings (\r\n).
"""
import sys
import os
import re
import json

sys.stdout.reconfigure(encoding='utf-8')

def main():
    with open("Analgor.md", "r", encoding="utf-8") as f:
        original_text = f.read()
    
    with open("output/manifest.json", "r", encoding="utf-8") as f:
        manifest = json.load(f)
        
    text = original_text
    
    # Track which embeds are already present
    existing_embeds = set(re.findall(r'!\[\[(analgor-p\d+-quiz-subbab-\d+\.html)\]\]', text))
    print(f"Existing embeds in original: {len(existing_embeds)}")
    
    # We will process each pertemuan and insert missing quizzes
    # To do this safely and preserve order, we can process from bottom to top (reverse order),
    # or find exact heading anchor positions.
    
    # Let's map each missing quiz to its target next heading
    # To avoid ambiguous headings across different Pertemuan, we find the Pertemuan section first.
    
    p_matches = list(re.finditer(r'^# \*\*📚 Pertemuan (\d+):.*?\*\*.*$', text, re.MULTILINE))
    p_sections = []
    for i, m in enumerate(p_matches):
        p_num = int(m.group(1))
        start_pos = m.start()
        end_pos = p_matches[i + 1].start() if i + 1 < len(p_matches) else len(text)
        p_sections.append({
            "pertemuan": p_num,
            "start": start_pos,
            "end": end_pos,
            "text": text[start_pos:end_pos]
        })
        
    inserted_count = 0
    new_sections_text = []
    
    for sec in p_sections:
        p_num = sec["pertemuan"]
        sec_text = sec["text"]
        m_p = [p for p in manifest if p["pertemuan"] == p_num][0]
        subbabs = m_p["subbabs"]
        n_sub = len(subbabs)
        
        # We need to insert missing quizzes into sec_text
        # Let's find insertion points from bottom to top within sec_text
        insertions_in_sec = []
        for s_idx, s in enumerate(subbabs):
            s_num = s["subbab_num"]
            s_title = s["title"]
            embed = f"analgor-p{p_num:02d}-quiz-subbab-{s_num:02d}.html"
            
            if embed in sec_text:
                continue
                
            # Find target heading
            if s_idx < n_sub - 1:
                next_s = subbabs[s_idx + 1]
                target_heading = next_s["heading"].strip()
            else:
                # Last material subbab: find the first ## ** after s's heading
                s_heading = s["heading"].strip()
                s_pos = sec_text.find(s_heading)
                assert s_pos != -1, f"Heading {s_heading} not found in P{p_num}"
                next_m = re.search(r'\n## \*\*.*?\*\*', sec_text[s_pos + len(s_heading):])
                assert next_m is not None, f"No heading found after last subbab {s_num} in P{p_num}"
                target_heading = next_m.group(0).strip()
                
            # Find where target_heading appears in sec_text
            pos = sec_text.find(target_heading)
            assert pos != -1, f"Target heading '{target_heading}' not found in P{p_num} section"
            
            # Format block
            # If sec_text right before pos does NOT end with '--- \n\n' or '---\n\n', ensure a clean break
            block = (
                f"### Kuis Interaktif Subbab {s_num}: {s_title}\n\n"
                f"> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)\n"
                f"> Uji penguasaan materi **Subbab {s_num}** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.\n\n"
                f"![[{embed}]]\n\n"
                f"---\n\n"
            )
            
            insertions_in_sec.append({
                "pos": pos,
                "subbab": s_num,
                "embed": embed,
                "block": block,
                "target_heading": target_heading
            })
            
        # Sort insertions in reverse order (highest pos first) so indices don't shift
        insertions_in_sec.sort(key=lambda x: x["pos"], reverse=True)
        
        for ins in insertions_in_sec:
            pos = ins["pos"]
            block = ins["block"]
            # Check prefix before pos
            before_slice = sec_text[:pos]
            # If before_slice does not end with '---\n\n', add '---\n\n' if appropriate
            if not before_slice.rstrip().endswith('---'):
                # Check if it ends with \n\n
                if before_slice.endswith('\n\n'):
                    block = "---\n\n" + block
                else:
                    block = "\n\n---\n\n" + block
                    
            sec_text = sec_text[:pos] + block + sec_text[pos:]
            inserted_count += 1
            print(f"Inserted quiz for P{p_num}S{ins['subbab']:02d} ({ins['embed']})")
            
        new_sections_text.append(sec_text)
        
    full_new_text = "".join(new_sections_text)
    
    # Convert all line endings to CRLF (\r\n) as requested
    full_new_text_crlf = full_new_text.replace("\r\n", "\n").replace("\n", "\r\n")
    
    out_file = "Analgor_dengan_kuis.md"
    with open(out_file, "wb") as f:
        f.write(full_new_text_crlf.encode("utf-8"))
        
    print(f"\nSuccessfully generated {out_file}!")
    print(f"Total new insertions: {inserted_count}")
    
    # Verification
    final_embeds = re.findall(r'!\[\[(analgor-p\d+-quiz-subbab-\d+\.html)\]\]', full_new_text)
    print(f"Total quiz embeds in {out_file}: {len(final_embeds)}")
    assert len(final_embeds) == 60, f"Expected 60 embeds, got {len(final_embeds)}"
    assert len(set(final_embeds)) == 60, "Duplicate embeds found!"
    
    # Check that original Analgor.md is untouched
    with open("Analgor.md", "r", encoding="utf-8") as f:
        re_read_orig = f.read()
    assert re_read_orig == original_text, "ERROR: Original Analgor.md was modified!"
    print("Verification: Original Analgor.md remains 100% UNTOUCHED!")

if __name__ == "__main__":
    main()
