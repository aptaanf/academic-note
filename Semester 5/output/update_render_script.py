import os
import json
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')

template_html = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<style>
/* Catppuccin Latte (Default Official Palette) */
:root {
  --ctp-rosewater: #dc8a78;
  --ctp-flamingo: #dd7878;
  --ctp-pink: #ea76cb;
  --ctp-mauve: #8839ef;
  --ctp-red: #d20f39;
  --ctp-maroon: #e64553;
  --ctp-peach: #fe640b;
  --ctp-yellow: #df8e1d;
  --ctp-green: #40a02b;
  --ctp-teal: #179299;
  --ctp-sky: #04a5e5;
  --ctp-sapphire: #209fb5;
  --ctp-blue: #1e66f5;
  --ctp-lavender: #7287fd;
  --ctp-text: #4c4f69;
  --ctp-subtext1: #5c5f77;
  --ctp-subtext0: #6c6f85;
  --ctp-overlay2: #7c7f93;
  --ctp-overlay1: #8c8fa1;
  --ctp-overlay0: #9ca0b0;
  --ctp-surface2: #acb0be;
  --ctp-surface1: #bcc0cc;
  --ctp-surface0: #ccd0da;
  --ctp-base: #eff1f5;
  --ctp-mantle: #e6e9ef;
  --ctp-crust: #dce0e8;

  --bg-primary: var(--ctp-base);
  --bg-secondary: var(--ctp-mantle);
  --bg-card: #ffffff;
  --bg-hover: var(--ctp-crust);
  --text-primary: var(--ctp-text);
  --text-muted: var(--ctp-subtext0);
  --accent: var(--ctp-blue);
  --accent-hover: var(--ctp-lavender);
  --success: var(--ctp-green);
  --success-bg: rgba(64, 160, 43, 0.12);
  --danger: var(--ctp-red);
  --danger-bg: rgba(210, 15, 57, 0.12);
  --warning: var(--ctp-yellow);
  --warning-bg: rgba(223, 142, 29, 0.12);
  --border: var(--ctp-surface0);
  --tag-bg: var(--ctp-surface1);
  --btn-text: #ffffff;
  --card-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
}

/* Catppuccin Macchiato (Optional Dark Mode) */
[data-theme="dark"] {
  --ctp-rosewater: #f4dbd6;
  --ctp-flamingo: #f0c6c6;
  --ctp-pink: #f5bde6;
  --ctp-mauve: #c6a0f6;
  --ctp-red: #ed8796;
  --ctp-maroon: #ee99a0;
  --ctp-peach: #f5a97f;
  --ctp-yellow: #eed49f;
  --ctp-green: #a6da95;
  --ctp-teal: #8bd5ca;
  --ctp-sky: #91d7e3;
  --ctp-sapphire: #7dc4e4;
  --ctp-blue: #8aadf4;
  --ctp-lavender: #b7bdf8;
  --ctp-text: #cad3f5;
  --ctp-subtext1: #b8c0e0;
  --ctp-subtext0: #a5adcb;
  --ctp-overlay2: #939ab7;
  --ctp-overlay1: #8087a2;
  --ctp-overlay0: #6e738d;
  --ctp-surface2: #5b6078;
  --ctp-surface1: #494d64;
  --ctp-surface0: #363a4f;
  --ctp-base: #24273a;
  --ctp-mantle: #1e2030;
  --ctp-crust: #181926;

  --bg-primary: var(--ctp-base);
  --bg-secondary: var(--ctp-mantle);
  --bg-card: #2a2d42;
  --bg-hover: var(--ctp-surface0);
  --text-primary: var(--ctp-text);
  --text-muted: var(--ctp-subtext0);
  --accent: var(--ctp-blue);
  --accent-hover: var(--ctp-lavender);
  --success: var(--ctp-green);
  --success-bg: rgba(166, 218, 149, 0.15);
  --danger: var(--ctp-red);
  --danger-bg: rgba(237, 135, 150, 0.15);
  --warning: var(--ctp-yellow);
  --warning-bg: rgba(238, 212, 159, 0.15);
  --border: var(--ctp-surface0);
  --tag-bg: var(--ctp-surface1);
  --btn-text: #1e2030;
  --card-shadow: none;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background-color: var(--bg-primary);
  color: var(--text-primary);
  padding: 16px;
  line-height: 1.5;
  transition: background-color 0.2s ease, color 0.2s ease;
}
.container { max-width: 820px; margin: 0 auto; }
header { border-bottom: 1px solid var(--border); padding-bottom: 12px; margin-bottom: 16px; }
.badge {
  display: inline-block;
  background: var(--bg-secondary);
  color: var(--accent);
  border: 1px solid var(--accent);
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 600;
  margin-bottom: 6px;
}
h1 { font-size: 1.35rem; color: var(--text-primary); margin-bottom: 4px; font-weight: 700; }
p.subtitle { color: var(--text-muted); font-size: 0.88rem; }

.theme-btn {
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  color: var(--text-primary);
  padding: 6px 12px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.82rem;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  white-space: nowrap;
  transition: all 0.2s ease;
}
.theme-btn:hover {
  background: var(--bg-hover);
  border-color: var(--accent);
}

.score-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  padding: 12px 18px;
  border-radius: 8px;
  margin-bottom: 16px;
}
.score-badge {
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--accent);
  background: var(--bg-card);
  padding: 6px 14px;
  border-radius: 6px;
  border: 1px solid var(--border);
}

.mode-tabs { display: flex; gap: 8px; margin-bottom: 16px; border-bottom: 1px solid var(--border); padding-bottom: 10px; }
.tab-btn {
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  color: var(--text-muted);
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.88rem;
  font-weight: 600;
  transition: all 0.2s ease;
}
.tab-btn:hover { background: var(--bg-hover); color: var(--text-primary); }
.tab-btn.active { background: var(--accent); color: var(--btn-text); border-color: var(--accent); }

.tab-pane { display: none; }
.tab-pane.active { display: block; }

.q-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 16px;
  box-shadow: var(--card-shadow);
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
.q-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}
.q-meta-tags { display: flex; gap: 6px; }
.q-tag {
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: 4px;
  background: var(--bg-secondary);
  color: var(--text-muted);
  border: 1px solid var(--border);
  font-weight: 500;
}
.q-tag.lkp {
  color: var(--ctp-mauve);
  border-color: var(--ctp-mauve);
}
.q-title { font-size: 0.98rem; font-weight: 600; color: var(--text-primary); margin-bottom: 12px; white-space: pre-line; }

.options-grid {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 12px;
}
.opt-btn {
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  color: var(--text-primary);
  padding: 10px 14px;
  border-radius: 6px;
  text-align: left;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.15s ease;
  line-height: 1.4;
}
.opt-btn:hover:not(:disabled) {
  background: var(--bg-hover);
  border-color: var(--accent);
}
.opt-btn.correct {
  background: var(--success-bg) !important;
  border-color: var(--success) !important;
  color: var(--success) !important;
  font-weight: 600;
}
.opt-btn.wrong {
  background: var(--danger-bg) !important;
  border-color: var(--danger) !important;
  color: var(--danger) !important;
}

.sa-input-group {
  display: flex;
  gap: 8px;
  margin-bottom: 12px;
}
.sa-input {
  flex: 1;
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  color: var(--text-primary);
  padding: 10px 14px;
  border-radius: 6px;
  font-size: 0.92rem;
  outline: none;
}
.sa-input:focus { border-color: var(--accent); }
.sa-input.correct { border-color: var(--success); background: var(--success-bg); }
.sa-input.wrong { border-color: var(--danger); background: var(--danger-bg); }
.check-btn {
  background: var(--accent);
  color: var(--btn-text);
  border: none;
  font-weight: 600;
  padding: 0 18px;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.15s ease;
}
.check-btn:hover { background: var(--accent-hover); }

.feedback-box {
  display: none;
  border-radius: 6px;
  padding: 12px 16px;
  font-size: 0.88rem;
  line-height: 1.45;
  margin-top: 8px;
}
.feedback-box.correct {
  background: var(--success-bg);
  border: 1px solid var(--success);
  color: var(--success);
}
.feedback-box.wrong {
  background: var(--danger-bg);
  border: 1px solid var(--danger);
  color: var(--danger);
}
.fb-status { font-weight: 700; margin-bottom: 4px; font-size: 0.95rem; }
.fb-exp { color: var(--text-primary); margin-top: 4px; }
.fb-ref { font-size: 0.8rem; color: var(--text-muted); margin-top: 6px; }

.reset-btn {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text-muted);
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.82rem;
  cursor: pointer;
  transition: all 0.2s ease;
}
.reset-btn:hover { background: var(--bg-hover); color: var(--text-primary); }
</style>
</head>
<body>
<div class="container">
  <header>
    <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 12px;">
      <div>
        <div class="badge">Pertemuan __P_NUM__ • Subbab __S_NUM__</div>
        <h1>__TITLE__</h1>
        <p class="subtitle">Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat) • Catppuccin Latte Theme.</p>
      </div>
      <button id="theme-btn" class="theme-btn" onclick="toggleTheme()" title="Beralih Tema">🌙 Mode Gelap</button>
    </div>
  </header>

  <div class="score-banner">
    <div>
      <span style="color: var(--text-muted); font-size: 0.88rem;">Akumulasi Skor Uji Kompetensi:</span>
      <div id="score-display" class="score-badge">Skor: 0 / 5</div>
    </div>
    <button class="reset-btn" onclick="resetQuiz()">🔄 Acak Ulang & Reset</button>
  </div>

  <div class="mode-tabs">
    <button class="tab-btn active" onclick="switchTab('mc')">🔘 Pilihan Ganda (3 Soal)</button>
    <button class="tab-btn" onclick="switchTab('sa')">✏️ Isian Singkat (2 Soal)</button>
  </div>

  <div id="pane-mc" class="tab-pane active">
    <!-- Diisi otomatis oleh JavaScript dengan pengacakan Fisher-Yates -->
  </div>

  <div id="pane-sa" class="tab-pane">
    <!-- Diisi otomatis oleh JavaScript -->
  </div>
</div>

<script>
const quizRawData = __QUIZ_RAW_DATA__;
let quizState = {
  mc: [],
  sa: [],
  userAnswers: {},
  score: 0
};

// Theme Management - Defaults to Catppuccin Latte (Light)
function initTheme() {
  const saved = localStorage.getItem('quiz_theme');
  if (saved) {
    applyTheme(saved);
  } else {
    applyTheme('light');
  }
}

function applyTheme(theme) {
  if (theme === 'dark') {
    document.documentElement.setAttribute('data-theme', 'dark');
  } else {
    document.documentElement.removeAttribute('data-theme');
  }
  localStorage.setItem('quiz_theme', theme);
  const btn = document.getElementById('theme-btn');
  if (btn) {
    btn.innerHTML = theme === 'dark' ? '☀️ Mode Latte (Terang)' : '🌙 Mode Gelap (Macchiato)';
  }
}

function toggleTheme() {
  const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
  applyTheme(isDark ? 'light' : 'dark');
}

// Fisher-Yates Shuffle
function shuffleArray(array) {
  const arr = [...array];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function initQuiz() {
  quizState.userAnswers = {};
  quizState.score = 0;
  document.getElementById('score-display').innerText = 'Skor: 0 / 5';

  quizState.mc = quizRawData.questions.filter(q => q.type === 'mcq').map(q => {
    return {
      id: q.id,
      stem: q.stem,
      level: q.level,
      lkp_source: q.lkp_source,
      explanation: q.explanation,
      ref: q.ref,
      options: shuffleArray(q.options)
    };
  });

  quizState.sa = quizRawData.questions.filter(q => q.type === 'short');

  renderMC();
  renderSA();
}

function renderMC() {
  const container = document.getElementById('pane-mc');
  container.innerHTML = '';
  quizState.mc.forEach((q, idx) => {
    const card = document.createElement('div');
    card.className = 'q-card';
    const lkpTag = q.lkp_source ? `<span class="q-tag lkp">Variasi ${q.lkp_source}</span>` : '';
    card.innerHTML = `
      <div class="q-header">
        <span class="q-tag">Tingkat: ${q.level}</span>
        <div class="q-meta-tags">${lkpTag}</div>
      </div>
      <div class="q-title">Soal ${idx + 1}. ${escapeHTML(q.stem)}</div>
      <div id="opts-${q.id}" class="options-grid"></div>
      <div id="fb-${q.id}" class="feedback-box"></div>
    `;
    const optsContainer = card.querySelector(`#opts-${q.id}`);
    q.options.forEach((opt, optIdx) => {
      const btn = document.createElement('button');
      btn.className = 'opt-btn';
      btn.innerText = opt.text;
      btn.onclick = () => handleMCSelect(q.id, optIdx);
      optsContainer.appendChild(btn);
    });
    container.appendChild(card);
  });
}

function renderSA() {
  const container = document.getElementById('pane-sa');
  container.innerHTML = '';
  quizState.sa.forEach((q, idx) => {
    const card = document.createElement('div');
    card.className = 'q-card';
    const lkpTag = q.lkp_source ? `<span class="q-tag lkp">Variasi ${q.lkp_source}</span>` : '';
    card.innerHTML = `
      <div class="q-header">
        <span class="q-tag">Tingkat: ${q.level}</span>
        <div class="q-meta-tags">${lkpTag}</div>
      </div>
      <div class="q-title">Soal ${quizState.mc.length + idx + 1}. ${escapeHTML(q.stem)}</div>
      <div class="sa-input-group">
        <input type="text" id="input-${q.id}" class="sa-input" placeholder="Ketik jawaban singkat..." onkeydown="if(event.key==='Enter') handleSASubmit('${q.id}')">
        <button class="check-btn" onclick="handleSASubmit('${q.id}')">Periksa</button>
      </div>
      <div id="fb-${q.id}" class="feedback-box"></div>
    `;
    container.appendChild(card);
  });
}

function handleMCSelect(qId, selectedIdx) {
  if (quizState.userAnswers[qId] !== undefined) return;
  quizState.userAnswers[qId] = selectedIdx;

  const q = quizState.mc.find(item => item.id === qId);
  const selectedOpt = q.options[selectedIdx];
  const fb = document.getElementById(`fb-${qId}`);
  const optsContainer = document.getElementById(`opts-${qId}`);
  const buttons = optsContainer.querySelectorAll('.opt-btn');

  buttons.forEach((btn, idx) => {
    btn.disabled = true;
    if (q.options[idx].correct) {
      btn.classList.add('correct');
    } else if (idx === selectedIdx && !selectedOpt.correct) {
      btn.classList.add('wrong');
    }
  });

  fb.style.display = 'block';
  if (selectedOpt.correct) {
    fb.className = 'feedback-box correct';
    fb.innerHTML = `
      <div class="fb-status">✅ Jawaban Benar!</div>
      <div class="fb-exp">${escapeHTML(q.explanation)}</div>
      <div class="fb-ref">Rujukan Catatan: ${escapeHTML(q.ref)}</div>
    `;
    quizState.score += 1;
  } else {
    fb.className = 'feedback-box wrong';
    const mis = selectedOpt.misconception ? `<br><strong>⚠️ Miskonsepsi:</strong> ${escapeHTML(selectedOpt.misconception)}` : '';
    fb.innerHTML = `
      <div class="fb-status">❌ Jawaban Kurang Tepat</div>
      <div class="fb-exp">${mis}<br><br><strong>Kunci Pembahasan:</strong> ${escapeHTML(q.explanation)}</div>
      <div class="fb-ref">Rujukan Catatan: ${escapeHTML(q.ref)}</div>
    `;
  }
  updateScore();
}

function normalizeStr(str) {
  return str.toLowerCase().replace(/\\s+/g, '').replace(/,/g, '.');
}

function handleSASubmit(qId) {
  if (quizState.userAnswers[qId] !== undefined) return;
  const input = document.getElementById(`input-${qId}`);
  const userVal = input.value.trim();
  if (!userVal) return;

  quizState.userAnswers[qId] = userVal;
  input.disabled = true;

  const q = quizState.sa.find(item => item.id === qId);
  const fb = document.getElementById(`fb-${qId}`);
  const normUser = normalizeStr(userVal);
  const acceptedNorm = (q.accepted || [q.answer]).map(normalizeStr);

  const isCorrect = acceptedNorm.includes(normUser);

  fb.style.display = 'block';
  if (isCorrect) {
    input.classList.add('correct');
    fb.className = 'feedback-box correct';
    fb.innerHTML = `
      <div class="fb-status">✅ Jawaban Benar! (${escapeHTML(q.answer)})</div>
      <div class="fb-exp">${escapeHTML(q.explanation)}</div>
      <div class="fb-ref">Rujukan Catatan: ${escapeHTML(q.ref)}</div>
    `;
    quizState.score += 1;
  } else {
    input.classList.add('wrong');
    fb.className = 'feedback-box wrong';
    fb.innerHTML = `
      <div class="fb-status">❌ Jawaban Kurang Tepat</div>
      <div class="fb-exp">Kunci Jawaban: <strong>${escapeHTML(q.answer)}</strong><br>${escapeHTML(q.explanation)}</div>
      <div class="fb-ref">Rujukan Catatan: ${escapeHTML(q.ref)}</div>
    `;
  }
  updateScore();
}

function updateScore() {
  document.getElementById('score-display').innerText = `Skor: ${quizState.score} / 5`;
}

function switchTab(tab) {
  document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
  document.querySelectorAll('.tab-pane').forEach(pane => pane.classList.remove('active'));
  if (tab === 'mc') {
    document.querySelectorAll('.tab-btn')[0].classList.add('active');
    document.getElementById('pane-mc').classList.add('active');
  } else {
    document.querySelectorAll('.tab-btn')[1].classList.add('active');
    document.getElementById('pane-sa').classList.add('active');
  }
}

function resetQuiz() {
  initQuiz();
}

function escapeHTML(str) {
  return str.replace(/[&<>'"]/g, tag => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    "'": '&#39;',
    '"': '&quot;'
  }[tag] || tag));
}

window.onload = () => {
  initTheme();
  initQuiz();
};
</script>
</body>
</html>
"""

pilot_files = [
    "analgor-p02-quiz-subbab-06.json",
    "analgor-p04-quiz-subbab-04.json",
    "analgor-p07-quiz-subbab-03.json"
]

for pfile in pilot_files:
    json_path = os.path.join("output/data", pfile)
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    meta = data["meta"]
    title = f"Kuis Interaktif Subbab {meta['subbab']}: {meta['judul']}"
    html = template_html.replace("__TITLE__", title)
    html = html.replace("__P_NUM__", str(meta["pertemuan"]))
    html = html.replace("__S_NUM__", str(meta["subbab"]))
    html = html.replace("__QUIZ_RAW_DATA__", json.dumps(data, ensure_ascii=False))

    html_name = pfile.replace(".json", ".html")
    html_path = os.path.join("output/quiz", html_name)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Rendered HTML (Catppuccin Latte): {html_path} ({os.path.getsize(html_path)} bytes)")

    # Sync to attachments folder
    att_path = os.path.join("attachments", html_name)
    shutil.copyfile(html_path, att_path)
    print(f"Synced to attachments: {att_path}")

# Overwrite scratch/render_pilot_html.py with this clean version
with open("C:/Users/adiap/.gemini/antigravity/brain/fba30049-206e-4b5b-a169-53d1cbfa0bb5/scratch/render_pilot_html.py", "w", encoding="utf-8") as f:
    f.write(template_html)

print("Done updating to Catppuccin Latte!")
