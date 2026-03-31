CSS = """
:root {
  --py-color: #38bdf8;
  --cpp-color: #fbbf24;
  --accent: #a855f7;
  --bg: #0b0f17;
  --glass: rgba(255, 255, 255, 0.06);
  --border: rgba(255, 255, 255, 0.15);
  --text: #e6edf3;
}

/* Background */
body {
  background: radial-gradient(circle at top, #0f172a, #020617);
  color: var(--text);
}

/* Full-width layout */
.gradio-container {
  max-width: 100% !important;
  padding: 20px 40px !important;
}

/* Glass Card */
.card {
  background: var(--glass);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 14px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.35);
  transition: all 0.3s ease;
}

.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 40px rgba(0,0,0,0.5);
}

/* Code blocks */
textarea, pre {
  background: rgba(0,0,0,0.35) !important;
  border-radius: 12px !important;
  border: 1px solid rgba(255,255,255,0.08) !important;
  color: var(--text) !important;
}

/* Buttons */
button {
  border-radius: 12px !important;
  transition: all 0.25s ease !important;
  backdrop-filter: blur(6px);
}

/* Convert button (glow effect) */
.convert-btn button {
  background: linear-gradient(135deg, #9333ea, #c084fc) !important;
  color: white !important;
  font-weight: 700;
  border: none !important;
  box-shadow: 0 0 20px rgba(168,85,247,0.5);
}

.convert-btn button:hover {
  transform: scale(1.05);
  box-shadow: 0 0 30px rgba(168,85,247,0.9);
}

/* Run buttons */
.run-btn button {
  background: rgba(255,255,255,0.05) !important;
  color: var(--text) !important;
  border: 1px solid var(--border) !important;
}

.run-btn.py button:hover {
  box-shadow: 0 0 12px var(--py-color);
  border-color: var(--py-color);
}

.run-btn.cpp button:hover {
  box-shadow: 0 0 12px var(--cpp-color);
  border-color: var(--cpp-color);
}

/* Outputs with glowing tint */
.py-out textarea {
  background: linear-gradient(135deg, rgba(56,189,248,0.15), rgba(56,189,248,0.05));
  border: 1px solid rgba(56,189,248,0.5) !important;
  color: #7dd3fc !important;
  font-weight: 600;
  box-shadow: inset 0 0 10px rgba(56,189,248,0.2);
}

.cpp-out textarea {
  background: linear-gradient(135deg, rgba(251,191,36,0.18), rgba(251,191,36,0.05));
  border: 1px solid rgba(251,191,36,0.5) !important;
  color: #fde68a !important;
  font-weight: 600;
  box-shadow: inset 0 0 10px rgba(251,191,36,0.2);
}

/* Dropdown styling */
select {
  background: rgba(255,255,255,0.05) !important;
  border-radius: 10px !important;
  border: 1px solid var(--border) !important;
  color: var(--text) !important;
}

/* Controls alignment */
.controls .wrap {
  gap: 12px;
  justify-content: center;
  align-items: center;
}

/* Scrollbar (modern look) */
::-webkit-scrollbar {
  height: 8px;
  width: 8px;
}
::-webkit-scrollbar-thumb {
  background: rgba(255,255,255,0.2);
  border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover {
  background: rgba(255,255,255,0.4);
}
"""