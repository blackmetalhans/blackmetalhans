// assets/core/reader.js - CRT reader, audio E1 pulse, archivist cut notes & modular terminal wiring
import { VOLS, ARCHIVIST_NOTES, ARCHIVIST_NOTES_EN, EMBER_LORE, EMBER_LORE_EN } from "./archive_cuts.js?v=172";
import { initOxideTerminal } from "./oxide_vault.js?v=172";

const LANG_KEY = "bmh_lang";
let currentLang = "en";
let currentIdx = 1;
let tapeDawn = false;
let showNotes = false;
let audioCtx = null;
let bassTimer = null;
let bassOn = false;

const term = initOxideTerminal();

const UI_TEXT = {
  es: {
    asideTitle: "ÍNDICE DEL ARCHIVO (2016 → XV)",
    group0: "I // UMBRAL & PUENTE MHE (2016)",
    group3: "II // ARCHIVO CENTRAL (I–XV)",
    btnLang: "IDIOMA: ES ⇄ EN",
    tapeNight: "CINTA: 3.14 m (00:00)",
    tapeDawn: "CINTA: 3.28 m (ALBA)",
    notesOn: "[N] CORTE: ON",
    notesOff: "[N] CORTE: OFF",
    btnPlates: "[P] PLACAS",
    btnV15: "[2016 // 88 DÍAS]",
    btnTerm: "[Q] TERMINAL",
    btnUmbra: "[UMBRAL]",
    harmIdle: "L/8",
    harmHold: "L/8 ...",
    prevBtn: "← ANTERIOR",
    nextBtn: "SIGUIENTE →",
    platesHeader: "PLACAS GRABADAS // 4 LÍNEAS CONCURRENTES Y CÁMARA DEL CLAVO",
    reading: "LEYENDO // ",
    clockNight: "3.14 m [NOCHE]",
    clockDawn: "3.28 m [ALBA]",
    brandTitle: "LA SEGUNDA CÁMARA VACÍA",
    brandTurns: "// blackmetalhans · 39.390 TURNOS",
    notePrefix: "[NOTA DE CORTE // ARCHIVISTA]: ",
    emberTitle: "Recuerda el Fuego (41.2 Hz)",
    printSeal: "SELLO DE IMPRESIÓN // NODO 127.0.0.1:8765 // COPIA FÍSICA AUDITADA (39.390 TURNOS // P115: 616)",
    harmTitle: "Nodo de puente L/8",
    harmChoked: "L/8: MUDO",
    harmShort: "L/8",
    deadWoodMsg: "MADERA MUERTA // El dedo ahogó el armónico.",
    sealVMsg: "SELLO RECONOCIDO",
    audit109Msg: "REGISTRO 109 ACTIVO",
    fetchErrHtml: "<p>Para leer los archivos Markdown directamente en el navegador, abre este repositorio en GitHub Pages o ejecuta <code>python -m http.server</code> en la carpeta del repo. También puedes descargar <a href='./blackmetalhans.epub'>blackmetalhans.epub</a>.</p>",
    keysHint: "[← / →] Cambiar volumen<br/>[L] ES ⇄ EN &nbsp; [T] 3.14m ⇄ 3.28m<br/>[N] Notas de corte<br/>[P] Placas grabadas<br/>[C] CRT &nbsp; [Q] Terminal<br/>[M] 41.2 Hz"
  },
  en: {
    asideTitle: "ARCHIVE INDEX (2016 → XV)",
    group0: "I // THRESHOLD & MHE BRIDGE (2016)",
    group3: "II // CENTRAL ARCHIVE (I–XV)",
    btnLang: "LANG: EN ⇄ ES",
    tapeNight: "TAPE: 3.14 m (00:00)",
    tapeDawn: "TAPE: 3.28 m (DAWN)",
    notesOn: "[N] CUT NOTES: ON",
    notesOff: "[N] CUT NOTES: OFF",
    btnPlates: "[P] PLATES",
    btnV15: "[2016 // 88 DAYS]",
    btnTerm: "[Q] TERMINAL",
    btnUmbra: "[THRESHOLD]",
    harmIdle: "L/8",
    harmHold: "L/8 ...",
    prevBtn: "← PREVIOUS",
    nextBtn: "NEXT →",
    platesHeader: "ENGRAVED PLATES // 4 CONCURRENT TIMELINES & NAIL CHAMBER",
    reading: "READING // ",
    clockNight: "3.14 m [NIGHT]",
    clockDawn: "3.28 m [DAWN]",
    brandTitle: "THE SECOND EMPTY CHAMBER",
    brandTurns: "// blackmetalhans · 39,390 TURNS",
    notePrefix: "[ARCHIVIST CUT NOTE]: ",
    emberTitle: "Remember the Fire (41.2 Hz)",
    printSeal: "PRINT SEAL // NODE 127.0.0.1:8765 // AUDITED PHYSICAL COPY (39,390 TURNS // P115: 616)",
    harmTitle: "Bridge node L/8",
    harmChoked: "L/8: MUTED",
    harmShort: "L/8",
    deadWoodMsg: "DEAD WOOD // Finger pressure choked the harmonic.",
    sealVMsg: "SEAL RECOGNIZED",
    audit109Msg: "RECORD 109 ACTIVE",
    fetchErrHtml: "<p>To read the Markdown volumes directly in your browser, open this repository on GitHub Pages or run <code>python -m http.server</code> inside the repo folder. You can also download <a href='./blackmetalhans.epub'>blackmetalhans.epub</a>.</p>",
    keysHint: "[← / →] Switch volume<br/>[L] EN ⇄ ES &nbsp; [T] 3.14m ⇄ 3.28m<br/>[N] Cut notes<br/>[P] Engraved plates<br/>[C] CRT &nbsp; [Q] Terminal<br/>[M] 41.2 Hz"
  }
};

function applyUiLang() {
  const t = UI_TEXT[currentLang] || UI_TEXT.en;
  document.documentElement.lang = currentLang;
  const setText = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val; };
  setText("asideTitle", t.asideTitle);
  setText("btnLang", t.btnLang);
  setText("btnTape", tapeDawn ? t.tapeDawn : t.tapeNight);
  setText("btnNotes", showNotes ? t.notesOn : t.notesOff);
  setText("btnPlates", t.btnPlates);
  setText("btnV15", t.btnV15);
  setText("btnTerm", t.btnTerm);
  setText("prevBtn", t.prevBtn);
  setText("nextBtn", t.nextBtn);
  setText("platesHeader", t.platesHeader);
  setText("brandTitle", t.brandTitle);
  const brandSpan = document.querySelector(".brand span");
  if (brandSpan) brandSpan.textContent = t.brandTurns;
  const hBtn = document.getElementById("btnHarmonic");
  if (hBtn) {
    hBtn.title = t.harmTitle;
    if (!hBtn.classList.contains("active")) {
      let ok = false;
      try { ok = localStorage.getItem("bmh_harmonic_ok") === "1"; } catch (_) {}
      hBtn.textContent = ok ? "L/8: 246.9 Hz ✓" : t.harmIdle;
    }
  }
  const kh = document.getElementById("keysHint");
  if (kh) kh.innerHTML = t.keysHint;
  const g0 = document.getElementById("aside-group-0");
  if (g0) g0.textContent = t.group0;
  const g3 = document.getElementById("aside-group-3");
  if (g3) g3.textContent = t.group3;
  VOLS.forEach((v, idx) => {
    const b = document.getElementById("vbtn-" + idx);
    if (b) b.textContent = currentLang === "en" && v[4] ? v[4] : v[1];
  });
  window.dispatchEvent(new Event("bmh-seals-changed"));
  updateClock();
}

function buildSidebar() {
  const ul = document.getElementById("volList");
  const groups = {
    0: "aside-group-0",
    3: "aside-group-3"
  };
  VOLS.forEach((v, idx) => {
    if (groups[idx]) {
      const hdr = document.createElement("li");
      hdr.className = "aside-group";
      hdr.id = groups[idx];
      hdr.textContent = idx === 0 ? UI_TEXT[currentLang].group0 : UI_TEXT[currentLang].group3;
      ul.appendChild(hdr);
    }
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.textContent = currentLang === "en" && v[4] ? v[4] : v[1];
    b.addEventListener("click", () => loadVol(idx));
    b.id = "vbtn-" + idx;
    li.appendChild(b);
    ul.appendChild(li);
  });
}

function setLang(newLang, persist = true) {
  currentLang = newLang === "es" ? "es" : "en";
  if (persist) {
    try { localStorage.setItem(LANG_KEY, currentLang); } catch (_) {}
  }
  applyUiLang();
  loadVol(currentIdx);
}

function toggleLang() {
  setLang(currentLang === "es" ? "en" : "es", true);
}

function toggleTape() {
  tapeDawn = !tapeDawn;
  document.body.classList.toggle("dawn", tapeDawn);
  const t = UI_TEXT[currentLang] || UI_TEXT.en;
  document.getElementById("btnTape").textContent = tapeDawn ? t.tapeDawn : t.tapeNight;
  updateClock();
}

function toggleCrt() {
  const on = document.body.classList.toggle("crt");
  const btn = document.getElementById("btnCrt");
  btn.textContent = on ? "CRT: ON" : "CRT: OFF";
  btn.classList.toggle("active", on);
}

function toggleNotes() {
  showNotes = !showNotes;
  const btn = document.getElementById("btnNotes");
  const t = UI_TEXT[currentLang] || UI_TEXT.en;
  btn.textContent = showNotes ? t.notesOn : t.notesOff;
  btn.classList.toggle("grn-active", showNotes);
  const box = document.getElementById("archivistNote");
  if (box) box.style.display = showNotes ? "block" : "none";
}

function updateClock() {
  const now = new Date().toTimeString().slice(0, 8);
  const t = UI_TEXT[currentLang] || UI_TEXT.en;
  document.getElementById("clockBar").textContent = now + " // " + (tapeDawn ? t.clockDawn : t.clockNight);
}

function strikeE1() {
  if (!audioCtx) return;
  const t = audioCtx.currentTime;
  const osc = audioCtx.createOscillator();
  const sub = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  const filt = audioCtx.createBiquadFilter();
  osc.type = "sawtooth"; osc.frequency.setValueAtTime(41.203, t);
  sub.type = "sine"; sub.frequency.setValueAtTime(41.203, t);
  filt.type = "lowpass"; filt.frequency.setValueAtTime(240, t);
  filt.frequency.exponentialRampToValueAtTime(75, t + 0.31);
  gain.gain.setValueAtTime(0.001, t);
  gain.gain.linearRampToValueAtTime(0.28, t + 0.012);
  gain.gain.exponentialRampToValueAtTime(0.0008, t + 0.31);
  osc.connect(filt); sub.connect(filt); filt.connect(gain); gain.connect(audioCtx.destination);
  osc.start(t); sub.start(t);
  osc.stop(t + 0.33); sub.stop(t + 0.33);
}

function toggleBass() {
  const btn = document.getElementById("btnAudio");
  if (!bassOn) {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === "suspended") audioCtx.resume();
    strikeE1();
    bassTimer = setInterval(strikeE1, 1450);
    bassOn = true;
    btn.textContent = "41.2 Hz: ON";
    btn.classList.add("grn-active");
  } else {
    clearInterval(bassTimer);
    bassOn = false;
    btn.textContent = "41.2 Hz: OFF";
    btn.classList.remove("grn-active");
  }
}

function triggerEmber(idx) {
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === "suspended") audioCtx.resume();
    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(41.2, t);
    gain.gain.setValueAtTime(0.08, t);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + 1.2);
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(t); osc.stop(t + 1.2);
  } catch (_) {}
  const el = document.getElementById("emberMsg");
  const pool = currentLang === "en" ? EMBER_LORE_EN : EMBER_LORE;
  if (el) el.textContent = "» " + pool[idx % pool.length];
}

function stepVol(delta) {
  const next = Math.max(0, Math.min(VOLS.length - 1, currentIdx + delta));
  if (next !== currentIdx) {
    loadVol(next);
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
}

function mdToHtmlInner(md) {
  return md
    .replace(/<div[^>]*>[\s\S]*?<\/div>/g, "")
    .replace(/<details>[\s\S]*?<\/details>/g, "")
    .replace(/!\[[^\]]*\]\(([^)]+)\)/g, "")
    .replace(/^---$/gm, "<hr/>")
    .replace(/^# (.+)$/gm, "<h1>$1</h1>")
    .replace(/^## (.+)$/gm, "<h2>$1</h2>")
    .replace(/^### (.+)$/gm, "<h3>$1</h3>")
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>')
    .replace(/\[\^(\d+)\]/g, "<sup>[$1]</sup>")
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/\*([^*]+)\*/g, "<em>$1</em>")
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\n\n+/g, "</p><p>")
    .replace(/^/, "<p>") + "</p>";
}

function renderLatexExpr(tex) {
  let s = tex.trim()
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/\\text\{([^}]+)\}/g, '<span style="font-family:Georgia,serif;font-style:normal;">$1</span>')
    .replace(/\\mathbf\{([^}]+)\}/g, "<strong>$1</strong>")
    .replace(/\\boldsymbol\{\\mu\}/g, "<strong>&mu;</strong>")
    .replace(/\\boldsymbol\{([^}]+)\}/g, "<strong>$1</strong>")
    .replace(/\\Sigma/g, "&Sigma;")
    .replace(/\\Delta/g, "&Delta;")
    .replace(/\\rho/g, "&rho;")
    .replace(/\\mu/g, "&mu;")
    .replace(/\\sigma/g, "&sigma;")
    .replace(/\^\{\\top\}|\^\\top/g, "<sup>&#8868;</sup>")
    .replace(/\\top/g, "&#8868;")
    .replace(/\\times/g, "&times;")
    .replace(/\\cdot/g, "&middot;")
    .replace(/\\approx/g, "&approx;")
    .replace(/\\to/g, "&rarr;")
    .replace(/\\mid/g, " &#8739; ")
    .replace(/\\ln/g, "ln")
    .replace(/\\min/g, "min")
    .replace(/\\sum/g, "&sum;")
    .replace(/\\alpha/g, "&alpha;")
    .replace(/\\beta/g, "&beta;")
    .replace(/\\delta/g, "&delta;")
    .replace(/\\log/g, "log")
    .replace(/\\\|/g, "&#8214;")
    .replace(/\\\s/g, "&nbsp;");
  s = s.replace(/\^\{([^}]+)\}/g, "<sup>$1</sup>").replace(/\^([A-Za-z0-9+\-]+)/g, "<sup>$1</sup>");
  s = s.replace(/_\{([^}]+)\}/g, "<sub>$1</sub>").replace(/_([A-Za-z0-9+\-]+)/g, "<sub>$1</sub>");
  return s;
}

function mdToHtml(md) {
  const blocks = [];
  const inlines = [];
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  md = md.replace(/```[^\n]*\r?\n([\s\S]*?)```/g, (m, code) => {
    blocks.push("<pre><code>" + esc(code) + "</code></pre>");
    return "\n\n@@BLOCK" + (blocks.length - 1) + "@@\n\n";
  });
  md = md.replace(/`([^`\n]+)`/g, (m, code) => {
    inlines.push("<code>" + esc(code) + "</code>");
    return "@@INLINE" + (inlines.length - 1) + "@@";
  });
  md = md.replace(/\$\$([\s\S]+?)\$\$/g, (m, tex) => {
    blocks.push('<div class="math-block">' + renderLatexExpr(tex) + "</div>");
    return "\n\n@@BLOCK" + (blocks.length - 1) + "@@\n\n";
  });
  md = md.replace(/\$([^\$\n]+?)\$/g, (m, tex) => {
    if (/^\d/.test(tex.trim()) && !/[\\^_=]/.test(tex)) return m;
    inlines.push('<span class="math-inline">' + renderLatexExpr(tex) + "</span>");
    return "@@INLINE" + (inlines.length - 1) + "@@";
  });
  const fns = [];
  md = md.replace(/^\[\^(\d+)\]:\s*(.+)$/gm, (m, id, txt) => {
    fns.push(`<li><strong>[${id}]</strong> ${txt}</li>`);
    return "";
  });
  md = md.replace(/(?:^\|.+\|\r?\n)+/gm, tbl => {
    const rows = tbl.trim().split(/\r?\n/).filter(r => !/^\|[\s:|\-]+\|$/.test(r));
    const htmlRows = rows.map((r, ri) => {
      const tag = ri === 0 ? "th" : "td";
      const cells = r.replace(/^\||\|$/g, "").split("|").map(c => `<${tag}>${c.trim()}</${tag}>`).join("");
      return `<tr>${cells}</tr>`;
    }).join("");
    blocks.push(`<table>${htmlRows}</table>`);
    return "\n\n@@BLOCK" + (blocks.length - 1) + "@@\n\n";
  });
  md = md.replace(/^> ?(.*)$/gm, "<blockquote>$1</blockquote>");
  let html = mdToHtmlInner(md)
    .replace(/<p>@@BLOCK(\d+)@@<\/p>/g, (m, i) => blocks[+i])
    .replace(/@@BLOCK(\d+)@@/g, (m, i) => blocks[+i])
    .replace(/@@INLINE(\d+)@@/g, (m, i) => inlines[+i]);
  if (fns.length) html += `<div class="footnotes"><ol>${fns.join("")}</ol></div>`;
  return html;
}

async function loadVol(idx) {
  currentIdx = idx;
  document.querySelectorAll("aside button").forEach(b => b.classList.remove("active"));
  const btn = document.getElementById("vbtn-" + idx);
  if (btn) btn.classList.add("active");
  document.getElementById("prevBtn").disabled = idx === 0;
  document.getElementById("nextBtn").disabled = idx === VOLS.length - 1;

  const [file, label, img, svg] = VOLS[idx];
  const t = UI_TEXT[currentLang] || UI_TEXT.en;
  document.getElementById("statusBar").textContent = t.reading + file + " [" + currentLang.toUpperCase() + "]";
  try {
    const res = await fetch("./" + file);
    if (!res.ok) throw new Error("HTTP " + res.status);
    let txt = await res.text();
    if (txt.includes('<a id="en"></a>')) {
      const parts = txt.split('<a id="en"></a>');
      txt = currentLang === "es" ? parts[0] : parts[1];
    }
    const dispLabel = currentLang === "en" && VOLS[idx][4] ? VOLS[idx][4] : label;
    const notesPool = currentLang === "en" ? ARCHIVIST_NOTES_EN : ARCHIVIST_NOTES;
    const hero = img ? `<img class="hero" src="${img}" alt="${dispLabel}" loading="lazy"/>` : "";
    const banner = svg ? `<img class="svg-banner" src="${svg}" alt="${dispLabel} SVG" loading="lazy"/>` : "";
    const archNote = `<div id="archivistNote" style="display:${showNotes ? "block" : "none"};margin-top:18px;padding:10px 14px;background:#09090b;border:1px solid #27272a;border-left:2px solid #10b981;font-family:'Courier New',monospace;font-size:11.5px;color:#a1a1aa;">${t.notePrefix}${notesPool[idx] || ""}</div>`;
    const ghostNote = `<div class="ghost-line">[CUT ${idx}]: L/n ∈ [78, 108] mm · 11.11</div>`;
    const ember = `<div class="ember-wrap"><button class="ember-btn" id="emberBtn" title="${t.emberTitle}">🔥</button><span id="emberMsg"></span></div>`;
    const printSeal = `<div class="print-seal">${t.printSeal}</div>`;
    document.getElementById("content").innerHTML = hero + banner + mdToHtml(txt) + archNote + ghostNote + ember + printSeal;
    const eb = document.getElementById("emberBtn");
    if (eb) eb.addEventListener("click", () => triggerEmber(idx));
  } catch (_) {
    document.getElementById("content").innerHTML = (UI_TEXT[currentLang] || UI_TEXT.en).fetchErrHtml;
  }
}

function wireEvents() {
  document.getElementById("btnLang").addEventListener("click", toggleLang);
  document.getElementById("btnTape").addEventListener("click", toggleTape);
  document.getElementById("btnNotes").addEventListener("click", toggleNotes);
  document.getElementById("btnCrt").addEventListener("click", toggleCrt);
  document.getElementById("btnAudio").addEventListener("click", toggleBass);
  document.getElementById("btnPlates").addEventListener("click", togglePlates);
  const v15Btn = document.getElementById("btnV15");
  if (v15Btn) {
    v15Btn.addEventListener("click", () => {
      const idx = VOLS.findIndex(v => v[0] === "V15_88_DIAS_2016.md");
      if (idx >= 0) loadVol(idx);
    });
  }
  const hBtn = document.getElementById("btnHarmonic");
  if (hBtn) {
    let pressAt = 0;
    const syncHBtn = () => {
      let ok = false;
      try { ok = localStorage.getItem("bmh_harmonic_ok") === "1"; } catch (_) {}
      hBtn.classList.toggle("grn-active", ok);
      hBtn.textContent = ok ? "L/8: 246.9 Hz ✓" : (UI_TEXT[currentLang] || UI_TEXT.en).harmIdle;
    };
    syncHBtn();
    window.addEventListener("bmh-seals-changed", syncHBtn);
    hBtn.addEventListener("pointerdown", () => {
      pressAt = performance.now();
      hBtn.textContent = (UI_TEXT[currentLang] || UI_TEXT.en).harmHold;
      hBtn.classList.add("active");
    });
    const releaseHarmonic = () => {
      if (!hBtn.classList.contains("active")) return;
      const dt = performance.now() - pressAt;
      hBtn.classList.remove("active");
      if (dt >= 280 && dt <= 850) {
        let all4 = false;
        try {
          const arr = JSON.parse(localStorage.getItem("bmh_seals_v12") || "[]");
          all4 = Array.isArray(arr) && arr.length === 4 && arr.every(Boolean);
        } catch (_) {}
        if (all4) {
          hBtn.textContent = `L/8: 246.9 Hz ✓ (${Math.round(dt)}ms)`;
          hBtn.classList.add("grn-active");
          try { localStorage.setItem("bmh_harmonic_ok", "1"); } catch (_) {}
          window.dispatchEvent(new Event("bmh-seals-changed"));
        } else {
          hBtn.textContent = `L/8: 246.9 Hz (${Math.round(dt)}ms · S1→S4)`;
          setTimeout(syncHBtn, 1800);
        }
        playBridgeHarmonicRelease();
      } else if (dt > 850) {
        const t = UI_TEXT[currentLang] || UI_TEXT.en;
        hBtn.textContent = `${t.harmChoked} (${Math.round(dt)}ms)`;
        document.getElementById("statusBar").textContent = t.deadWoodMsg;
        setTimeout(syncHBtn, 2200);
      } else {
        const t = UI_TEXT[currentLang] || UI_TEXT.en;
        hBtn.textContent = `${t.harmShort} (${Math.round(dt)}ms)`;
        setTimeout(syncHBtn, 1600);
      }
    };
    hBtn.addEventListener("pointerup", releaseHarmonic);
    hBtn.addEventListener("pointerleave", releaseHarmonic);
  }
  document.getElementById("btnTerm").addEventListener("click", term.toggleTerm);
  const umbraLink = document.getElementById("btnUmbra");
  if (umbraLink) {
    umbraLink.addEventListener("click", (e) => {
      if (umbraLink.dataset.locked === "1") {
        e.preventDefault();
        term.toggleTerm();
      }
    });
  }
  document.getElementById("btnTermClose").addEventListener("click", term.toggleTerm);
  document.getElementById("termForm").addEventListener("submit", term.runCmd);
  document.getElementById("prevBtn").addEventListener("click", () => stepVol(-1));
  document.getElementById("nextBtn").addEventListener("click", () => stepVol(1));

  window.addEventListener("scroll", () => {
    const h = document.documentElement;
    const pct = h.scrollHeight > h.clientHeight ? (h.scrollTop / (h.scrollHeight - h.clientHeight)) * 100 : 0;
    document.getElementById("readProgress").style.width = pct.toFixed(1) + "%";
  });

  let keyBuf = "";
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && document.getElementById("qModal").classList.contains("open")) {
      term.toggleTerm();
      return;
    }
    if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") return;
    if (e.key === "ArrowRight") stepVol(1);
    else if (e.key === "ArrowLeft") stepVol(-1);
    else if (e.key.toLowerCase() === "l") toggleLang();
    else if (e.key.toLowerCase() === "t") toggleTape();
    else if (e.key.toLowerCase() === "c") toggleCrt();
    else if (e.key.toLowerCase() === "n") toggleNotes();
    else if (e.key.toLowerCase() === "p") togglePlates();
    else if (e.key.toLowerCase() === "q") term.toggleTerm();
    else if (e.key.toLowerCase() === "m") toggleBass();

    if (e.key.length === 1) {
      keyBuf = (keyBuf + e.key.toLowerCase()).slice(-10);
      if (keyBuf.endsWith("kenosis") || keyBuf.endsWith("616")) {
        document.body.classList.add("q-glitch");
        triggerEmber(3);
        document.getElementById("statusBar").textContent = (UI_TEXT[currentLang] || UI_TEXT.en).sealVMsg;
        setTimeout(() => document.body.classList.remove("q-glitch"), 3500);
        keyBuf = "";
      } else if (keyBuf.endsWith("olord") || keyBuf.endsWith("1979")) {
        document.getElementById("statusBar").textContent = "1979-08-23 // 14-B // [0 TOLL]";
        playBridgeHarmonicRelease();
        keyBuf = "";
      }
    }
  });

  const qParams = new URLSearchParams(location.search);
  if (qParams.get("vault") === "1") {
    setTimeout(() => term.toggleTerm(), 120);
  } else if (qParams.get("byte") === "109" || location.hash === "#p115") {
    setTimeout(() => {
      document.getElementById("statusBar").textContent = (UI_TEXT[currentLang] || UI_TEXT.en).audit109Msg;
      triggerEmber(2);
    }, 600);
  }
}

function togglePlates() {
  const drawer = document.getElementById("platesDrawer");
  const btn = document.getElementById("btnPlates");
  if (!drawer) return;
  const open = drawer.style.display === "none";
  drawer.style.display = open ? "block" : "none";
  if (btn) btn.classList.toggle("grn-active", open);
  if (open) drawer.scrollIntoView({ behavior: "smooth", block: "start" });
}

function playBridgeHarmonicRelease() {
  try {
    const ctx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    audioCtx = ctx;
    if (ctx.state === "suspended") ctx.resume();
    const t = ctx.currentTime;
    // B0 (30.8677 Hz) x 8 = B3 (246.94 Hz) // L/8 bridge pickup harmonic rings only on finger release
    const osc = ctx.createOscillator();
    const over = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = "sine"; osc.frequency.setValueAtTime(246.94, t);
    over.type = "triangle"; over.frequency.setValueAtTime(493.88, t);
    gain.gain.setValueAtTime(0.001, t);
    gain.gain.linearRampToValueAtTime(0.14, t + 0.015);
    gain.gain.exponentialRampToValueAtTime(0.0005, t + 1.65);
    osc.connect(gain); over.connect(gain); gain.connect(ctx.destination);
    osc.start(t); over.start(t);
    osc.stop(t + 1.7); over.stop(t + 1.7);
  } catch (_) {}
}

// 127.0.0.1:8765
const initParams = new URLSearchParams(location.search);
let startVol = 1;
if (initParams.get("v15") === "1") {
  const i = VOLS.findIndex(v => v[0] === "V15_88_DIAS_2016.md");
  if (i >= 0) startVol = i;
} else if (initParams.get("v16") === "1") {
  const i = VOLS.findIndex(v => v[0] === "MANIFIESTO_XVI_RESIDUOS_MHE.md");
  if (i >= 0) startVol = i;
}

const urlLang = (initParams.get("lang") || "").toLowerCase();
let savedLang = null;
try { savedLang = localStorage.getItem(LANG_KEY); } catch (_) {}
let needsGate = false;
if (urlLang === "en" || urlLang === "es") {
  currentLang = urlLang;
  try { localStorage.setItem(LANG_KEY, currentLang); } catch (_) {}
} else if (savedLang === "en" || savedLang === "es") {
  currentLang = savedLang;
} else {
  currentLang = (navigator.language || "").toLowerCase().startsWith("es") ? "es" : "en";
  needsGate = true;
}

buildSidebar();
wireEvents();
applyUiLang();
setInterval(updateClock, 1000);
updateClock();
loadVol(startVol);

const langGate = document.getElementById("langGate");
if (needsGate && langGate) {
  langGate.classList.add("open");
  const pick = (chosen) => {
    langGate.classList.remove("open");
    setLang(chosen, true);
  };
  const bEn = document.getElementById("chooseEn");
  const bEs = document.getElementById("chooseEs");
  if (bEn) bEn.addEventListener("click", () => pick("en"));
  if (bEs) bEs.addEventListener("click", () => pick("es"));
}
