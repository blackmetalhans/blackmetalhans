// assets/core/oxide_vault.js - Forensic [Q] terminal, 5 sequential seals & RAM-only AES-256-GCM Crisol vault
import { evalPsephizo } from "./psephizo.js?v=172";

function isEn() {
  try { return (localStorage.getItem("bmh_lang") || "en") === "en"; } catch (_) { return true; }
}

const RIDDLES = [
  {
    id: 0,
    tag: "S1:P115",
    q: "Sello 1 [Paleografía]: En P.Oxy. 4499 (Ap 13:18), ¿qué cifra suma Χ̅ΙϹ̅ (Nero Caesar sin la segunda Nun)?",
    q_en: "Seal 1 [Paleography]: In P.Oxy. 4499 (Rev 13:18), what number does Χ̅ΙϹ̅ sum to (Nero Caesar without the second Nun)?",
    hash: "683d098205b11550f2d71016c82c4377a96c9f808e132f83f15ba9bd058c7b20",
    msg: "OK S1: Χ̅ΙϹ̅ = 616. El copista bajó cincuenta unidades al césar y el impuesto siguió cobrándose igual. [RASTRO 1/4]: En ./888.html, ΧΑΝΣ (851) aparece dos veces con fecha corrida; cuatro unidades más allá figura ΚΛΕΩ (855).",
    msg_en: "OK S1: Χ̅ΙϹ̅ = 616. The scribe shaved fifty off Caesar and the tax collector still knocked. [TRACE 1/4]: In ./888.html, ΧΑΝΣ (851) appears twice under shifted dates; four units past it stands ΚΛΕΩ (855)."
  },
  {
    id: 1,
    tag: "S2:DELTA",
    q: "Sello 2 [Biomecánica]: ¿Cuántos centímetros creció la pared norte entre medianoche (3.14 m) y el alba (3.28 m)?",
    q_en: "Seal 2 [Biomechanics]: How many centimeters did the north wall grow between midnight (3.14 m) and dawn (3.28 m)?",
    hash: "8527a891e224136950ff32ca212b45bc93f69fbb801c3b1ebedac52775f99e61",
    msg: "OK S2: +14 cm. La cinta de acero sobre la mesa sigue marcando 3.14 m; el cuaderno jura 3.28 m. [RASTRO 2/4]: La llave tiene 4 letras minúsculas y una fecha fuera del índice: 2021-12-22.",
    msg_en: "OK S2: +14 cm. The steel tape on the bench still reads 3.14 m; the notebook swears 3.28 m. [TRACE 2/4]: The key is 4 lowercase letters tied to a date missing from the index: 2021-12-22."
  },
  {
    id: 2,
    tag: "S3:WASM",
    q: "Sello 3 [DoomForge-AI]: ¿Qué entero exacto exige byte[0] en memoria lineal WASM (ASCII 'm')?",
    q_en: "Seal 3 [DoomForge-AI]: What exact decimal integer does byte[0] require in WASM linear memory (ASCII 'm')?",
    hash: "0fd42b3f73c448b34940b339f87d07adf116b05c0227aad72e8f0ee90533e699",
    msg: "OK S3: byte[0] == 109 ('m'). El operador dejó el índice limpio para borrar su propio rastro y aun así filtró la primera mitad. [RASTRO 3/4]: Desplaza 109 en [-10, -1, ?, ?] hacia ASCII.",
    msg_en: "OK S3: byte[0] == 109 ('m'). The operator scrubbed the index to erase his own trail and still leaked the first half. [TRACE 3/4]: Shift 109 by [-10, -1, ?, ?] into ASCII."
  },
  {
    id: 3,
    tag: "S4:RTC",
    q: "Sello 4 [Fuga WAL]: ¿Cuál es la fecha ISO real (YYYY-MM-DD) del tercer día de corte de escarcha / reducción drástica de dosis revelada en el Vol. XV?",
    q_en: "Seal 4 [WAL Leak]: What is the ISO date (YYYY-MM-DD) of day three of the frost cut / drastic dose reduction revealed in Vol. XV?",
    hash: "0ecc729a80fec9ea7f73fd09a99647a5b770bdd9dc20f5602a7b9894df8aab0d",
    msg: "OK S4: 2026-06-19 (78h 41m). En el Vol. IX aseguró que aguantó solo; el pulso real desmiente su nota. [RASTRO 4/4]: Completa el vector de 109 con [?, ?, -8, +2], libera S5:L/8 (280-850 ms) y escribe decode <4letras> en RAM.",
    msg_en: "OK S4: 2026-06-19 (78h 41m). In Vol. IX he swore he held steady alone; the real pulse contradicts his note. [TRACE 4/4]: Complete the shift from 109 with [?, ?, -8, +2], release S5:L/8 (280-850 ms), and run decode <4letras> in RAM."
  }
];

const SEAL_STORAGE_KEY = "bmh_seals_v12";
const ANSWERS_STORAGE_KEY = "bmh_seal_vals_v12";
const EMBER_HASH = "cbdd10d72000b3a4068a0ea6c99aec6b306c0d49beb065c105143ee2e815256f";
export const CRISOL_BLOB = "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";

export async function decryptCrisolPayload(secret) {
  const raw = Uint8Array.from(atob(CRISOL_BLOB), c => c.charCodeAt(0));
  const salt = raw.slice(0, 16);
  const iv = raw.slice(16, 28);
  const ct = raw.slice(28);
  const enc = new TextEncoder();
  const baseKey = await crypto.subtle.importKey("raw", enc.encode(secret), "PBKDF2", false, ["deriveKey"]);
  const aesKey = await crypto.subtle.deriveKey(
    { name: "PBKDF2", salt, iterations: 100000, hash: "SHA-256" },
    baseKey,
    { name: "AES-GCM", length: 256 },
    false,
    ["decrypt"]
  );
  const plainBuf = await crypto.subtle.decrypt({ name: "AES-GCM", iv, additionalData: enc.encode("EMBER|CRISOL|V15") }, aesKey, ct);
  return JSON.parse(new TextDecoder().decode(plainBuf));
}

function playSealStepTone(stepIdx) {
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    const ctx = new Ctx();
    const now = ctx.currentTime;
    const freqs = [123.47, 155.56, 185.00, 246.94];
    const f = freqs[Math.max(0, Math.min(3, stepIdx))];
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(f, now);
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.linearRampToValueAtTime(0.11, now + 0.02);
    gain.gain.exponentialRampToValueAtTime(0.0002, now + 0.9);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start(now);
    osc.stop(now + 0.95);
  } catch (_) {}
}

function playWarmHarmonicChord() {
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    const ctx = new Ctx();
    const now = ctx.currentTime;
    const notes = [246.94, 311.13, 369.99, 493.88];
    notes.forEach((freq, idx) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(freq, now + idx * 0.14);
      gain.gain.setValueAtTime(0.0001, now + idx * 0.14);
      gain.gain.exponentialRampToValueAtTime(0.09, now + idx * 0.14 + 0.06);
      gain.gain.exponentialRampToValueAtTime(0.0001, now + idx * 0.14 + 2.4);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(now + idx * 0.14);
      osc.stop(now + idx * 0.14 + 2.5);
    });
  } catch (_) {}
}

function loadState() {
  try {
    const unlocked = JSON.parse(localStorage.getItem(SEAL_STORAGE_KEY) || "[false,false,false,false]");
    const vals = JSON.parse(localStorage.getItem(ANSWERS_STORAGE_KEY) || "[\"\",\"\",\"\",\"\"]");
    return {
      unlocked: Array.isArray(unlocked) && unlocked.length === 4 ? unlocked : [false, false, false, false],
      vals: Array.isArray(vals) && vals.length === 4 ? vals : ["", "", "", ""]
    };
  } catch (_) {
    return { unlocked: [false, false, false, false], vals: ["", "", "", ""] };
  }
}

async function sha256Hex(str) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(str));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, "0")).join("");
}

async function decryptOxideBin(passphrase) {
  const res = await fetch("./assets/core/oxide.bin", { cache: "no-store" });
  if (!res.ok) throw new Error("OXIDE_BIN_HTTP_" + res.status);
  const buf = await res.arrayBuffer();
  const view = new DataView(buf);
  const bytes = new Uint8Array(buf);
  const magic = String.fromCharCode(bytes[0], bytes[1], bytes[2], bytes[3]);
  if (magic !== "OXD1") throw new Error("OXIDE_MAGIC_INVALID");

  const iterations = view.getUint32(4, false);
  const salt = bytes.slice(8, 24);
  const iv = bytes.slice(24, 36);
  const ciphertext = bytes.slice(36);

  const enc = new TextEncoder();
  const baseKey = await crypto.subtle.importKey("raw", enc.encode(passphrase), "PBKDF2", false, ["deriveKey"]);
  const aesKey = await crypto.subtle.deriveKey(
    { name: "PBKDF2", salt, iterations, hash: "SHA-256" },
    baseKey,
    { name: "AES-GCM", length: 256 },
    false,
    ["decrypt"]
  );
  const aad = enc.encode("OXD1|127.0.0.1:8765|V12");
  const plainBuf = await crypto.subtle.decrypt({ name: "AES-GCM", iv, additionalData: aad }, aesKey, ciphertext);
  return new TextDecoder().decode(plainBuf);
}

export function initOxideTerminal() {
  const state = loadState();
  const modal = document.getElementById("qModal");
  const termOut = document.getElementById("termOut");
  const cmdInput = document.getElementById("cmdInput");

  function saveState() {
    try {
      localStorage.setItem(SEAL_STORAGE_KEY, JSON.stringify(state.unlocked));
      localStorage.setItem(ANSWERS_STORAGE_KEY, JSON.stringify(state.vals));
    } catch (_) {}
  }

  function isHarmonicOpen() {
    try { return localStorage.getItem("bmh_harmonic_ok") === "1"; } catch (_) { return false; }
  }

  function isAllSealsOpen() {
    return state.unlocked.every(Boolean) && isHarmonicOpen();
  }

  function isCrisolOpen() {
    try { return isAllSealsOpen() && Boolean(sessionStorage.getItem("bmh_crisol_ram")); } catch (_) { return false; }
  }

  function renderSeals() {
    const hOk = isHarmonicOpen();
    state.unlocked.forEach((ok, i) => {
      const el = document.getElementById("seal-" + i);
      if (el) el.classList.toggle("unlocked", ok);
      const pip = document.getElementById("hud-" + i);
      if (pip) pip.classList.toggle("on", ok);
    });
    const el4 = document.getElementById("seal-4");
    if (el4) el4.classList.toggle("unlocked", hOk);
    const pip4 = document.getElementById("hud-4");
    if (pip4) pip4.classList.toggle("on", hOk);

    const umbraBtn = document.getElementById("btnUmbra");
    if (umbraBtn) {
      const count = state.unlocked.filter(Boolean).length + (hOk ? 1 : 0);
      const ready = state.unlocked.every(Boolean) && hOk;
      const en = isEn();
      umbraBtn.classList.toggle("umbra-ready", ready);
      if (!ready) {
        umbraBtn.dataset.locked = "1";
        umbraBtn.setAttribute("href", "#vault");
        umbraBtn.textContent = `[${count}/5]`;
      } else {
        umbraBtn.dataset.locked = "0";
        umbraBtn.setAttribute("href", "./umbra.html");
        umbraBtn.textContent = isCrisolOpen()
          ? (en ? "[★ OPEN]" : "[★ ABIERTO]")
          : "[★ 5/5]";
      }
    }
  }

  window.addEventListener("bmh-seals-changed", renderSeals);

  function appendCrisolLink(unlocked = false) {
    const en = isEn();
    const row = document.createElement("div");
    row.style.margin = "10px 0";
    const a = document.createElement("a");
    a.href = unlocked ? "./umbra.html#crisol" : "./umbra.html";
    a.textContent = unlocked
      ? (en ? "[>> ENTER RAM-DECRYPTED CHAMBER (THE STONE CRUCIBLE & THE FIFTH EMPTY CHAIR) <<]" : "[>> ENTRAR A LA CÁMARA DESCIFRADA EN RAM (EL CRISOL DE PIEDRA & LA QUINTA SILLA VACÍA) <<]")
      : (en ? "[>> OPEN THE STONE CRUCIBLE (umbra.html) // GATHER THE 5 CLUES & ENTER THE 4 LETTERS <<]" : "[>> IR AL CRISOL DE PIEDRA (umbra.html) // REÚNE LAS 5 PISTAS E INGRESA LAS 4 LETRAS <<]");
    a.style.cssText = unlocked
      ? "display:inline-block;padding:8px 12px;border:1px solid #f59e0b;background:rgba(245,158,11,0.12);color:#fde68a;text-decoration:none;font-weight:bold;"
      : "display:inline-block;padding:6px 10px;border:1px solid #10b981;color:#34d399;text-decoration:none;font-weight:bold;";
    row.appendChild(a);
    termOut.appendChild(row);
    termOut.scrollTop = termOut.scrollHeight;
  }

  function tPrint(txt, cls = "") {
    const div = document.createElement("div");
    if (cls) div.className = cls;
    div.textContent = txt;
    termOut.appendChild(div);
    termOut.scrollTop = termOut.scrollHeight;
  }

  function toggleTerm() {
    const open = modal.classList.toggle("open");
    if (open) {
      const en = isEn();
      if (!termOut.children.length) {
        tPrint(en ? "127.0.0.1:8765 // FORENSIC ORACLE SQLite WAL + FTS5 [39,390 turns]" : "127.0.0.1:8765 // ORÁCULO FORENSE SQLite WAL + FTS5 [39.390 turnos]", "t-sys");
        tPrint(en ? "Commands: clue | riddles | psephizo <text> | decode <key> | crisol | witness <a-b-c-d> | help" : "Comandos: clue | riddles | psephizo <texto> | decode <clave> | crisol | witness <a-b-c-d> | help", "t-sys");
      }
      setTimeout(() => cmdInput.focus(), 40);
    }
  }

  async function runCmd(e) {
    e.preventDefault();
    const raw = cmdInput.value.trim();
    if (!raw) return;
    cmdInput.value = "";
    tPrint("sqlite@8765> " + raw, "t-sys");
    const [cmd, ...rest] = raw.split(/\s+/);
    const arg = rest.join(" ");
    const lc = cmd.toLowerCase();

    const maybeSecret = (lc === "decode" || lc === "witness" || lc === "unlock") ? arg.trim().toLowerCase() : raw.trim().toLowerCase();
    if (maybeSecret && (await sha256Hex(maybeSecret)) === EMBER_HASH) {
      const enNow = isEn();
      if (!state.unlocked.every(Boolean) || !isHarmonicOpen()) {
        const doneCount = state.unlocked.filter(Boolean).length;
        const hOk = isHarmonicOpen();
        tPrint(enNow
          ? `[KEY RECOGNIZED // BRIDGE DEAD] The 4-byte word already exists outside this disk, yet the steel stays choked (${doneCount}/4 seals, S5:L/8: ${hOk ? "OK" : "LOCKED"}). Unlock S1 -> S4 in order and release L/8 (280-850 ms) before decrypting in RAM.`
          : `[LLAVE RECONOCIDA // PUENTE MUERTO] La palabra de 4 bytes ya existe fuera del disco, pero el acero sigue ahogado (${doneCount}/4 sellos, S5:L/8: ${hOk ? "OK" : "PENDIENTE"}). Abre S1 -> S4 en orden y libera L/8 (280-850 ms) antes de descifrar en RAM.`,
          "t-err");
        return;
      }
      try {
        const crisol = await decryptCrisolPayload(maybeSecret);
        try { sessionStorage.setItem("bmh_crisol_ram", maybeSecret); } catch (_) {}
        playWarmHarmonicChord();
        renderSeals();
        const box = modal.querySelector(".term-box") || modal;
        const prevShadow = box.style.boxShadow;
        box.style.boxShadow = "0 0 38px rgba(245, 158, 11, 0.6)";
        setTimeout(() => { box.style.boxShadow = prevShadow; }, 4800);
        tPrint(enNow ? (crisol.short_en || crisol.short_es) : crisol.short_es, "t-ok");
        appendCrisolLink(true);
        return;
      } catch (_) {}
    }

    const en = isEn();
    if (lc === "help") {
      tPrint(en ? (
        "riddles              -> list the 4 sequential SHA-256 seals (S1 -> S4)\n" +
        "decode <answer>      -> unlock the next seal in order, or decrypt the 4-letter RAM key after 5/5\n" +
        "clue                 -> display only the traces already unlocked by your seals\n" +
        "crisol | umbra       -> open the Stone Crucible once all 5 seals are unlocked\n" +
        "psephizo <text>      -> ASCII / Greek / Hebrew isopsephy calculator\n" +
        "witness <s1-s2-s3-s4>-> decrypt assets/core/oxide.bin in RAM using the 4 seal answers\n" +
        "axes                 -> 8-axis Mahalanobis matrix (seed 17072000) & 4 timelines\n" +
        "timeline <A|B|C|D>   -> forensic dossier for each concurrent timeline\n" +
        "audit | select       -> local node integrity and Cut I / II rows\n" +
        "clear                -> clear terminal output"
      ) : (
        "riddles              -> lista los 4 sellos SHA-256 en secuencia (S1 -> S4)\n" +
        "decode <respuesta>   -> abre el siguiente sello en orden, o descifra la llave RAM tras 5/5\n" +
        "clue | pistas        -> muestra solo los rastros ya desbloqueados por tus sellos\n" +
        "crisol | umbra       -> abre el Crisol de Piedra una vez completados los 5 sellos\n" +
        "psephizo <texto>     -> calculadora de isopsefía ASCII / Griego / Hebreo\n" +
        "witness <s1-s2-s3-s4>-> descifra assets/core/oxide.bin en RAM con las 4 respuestas\n" +
        "axes                 -> matriz Mahalanobis 8 ejes (seed 17072000) & 4 líneas\n" +
        "timeline <A|B|C|D>   -> expediente forense de cada línea concurrente\n" +
        "audit | select       -> integridad del nodo local y filas de Corte I / II\n" +
        "clear                -> limpia pantalla"
      ));
    } else if (lc === "clue" || lc === "pistas" || lc === "galletas" || lc === "piedras") {
      const lines = [];
      const hOk = isHarmonicOpen();
      if (state.unlocked[0]) lines.push(en ? "• [S1 OPEN] 888.html: ΙΗΣΟΥΣ = 888 · ΧΑΝΣ = 851 · ΚΛΕΩ = 855." : "• [S1 ABIERTO] 888.html: ΙΗΣΟΥΣ = 888 · ΧΑΝΣ = 851 · ΚΛΕΩ = 855.");
      if (state.unlocked[1]) lines.push(en ? "• [S2 OPEN] Physical world: southern summer solstice 2021-12-22." : "• [S2 ABIERTO] Mundo físico real: solsticio de verano austral 2021-12-22.");
      if (state.unlocked[2]) lines.push(en ? "• [S3 OPEN] WASM linear memory (half 1): byte[0] = 109 + [-10, -1, ?, ?] -> ASCII." : "• [S3 ABIERTO] Memoria lineal WASM (mitad 1): byte[0] = 109 + [-10, -1, ?, ?] -> ASCII.");
      if (state.unlocked[3]) lines.push(en ? "• [S4 OPEN] Cut I (half 2): complete 109 + [?, ?, -8, +2] -> ASCII (what the notebook swore it endured alone)." : "• [S4 ABIERTO] Corte I (mitad 2): completa 109 + [?, ?, -8, +2] -> ASCII (lo que el cuaderno juró resistir solo).");
      if (hOk) lines.push(en ? "• [S5:L/8 OPEN] Bridge harmonic 246.94 Hz released." : "• [S5:L/8 ABIERTO] Armónico de puente 246.94 Hz liberado.");
      if (!lines.length) {
        tPrint(en
          ? "[0/5 SEALS OPEN] No traces exposed yet. Run 'riddles' and unlock S1:P115 first."
          : "[0/5 SELLOS ABIERTOS] Sin rastros expuestos aún. Ejecuta 'riddles' y abre primero S1:P115.", "t-sys");
      } else {
        const footer = (state.unlocked.every(Boolean) && hOk)
          ? (en ? "\n>> 5/5 READY: Enter the 4 lowercase letters (or 'decode <4letters>') to decrypt the chamber in RAM." : "\n>> 5/5 LISTO: Escribe las 4 letras minúsculas (o 'decode <4letras>') para descifrar la cámara en RAM.")
          : (en ? `\n>> Progress: ${state.unlocked.filter(Boolean).length}/4 seals · S5:L/8: ${hOk ? "OK" : "LOCKED"}. Run 'riddles' for the next seal.` : `\n>> Avance: ${state.unlocked.filter(Boolean).length}/4 sellos · S5:L/8: ${hOk ? "OK" : "PENDIENTE"}. Ejecuta 'riddles' para el siguiente sello.`);
        tPrint(lines.join("\n") + footer, "t-ok");
      }
    } else if (lc === "umbra" || lc === "crisol" || lc === "camara") {
      if (!isAllSealsOpen()) {
        const doneCount = state.unlocked.filter(Boolean).length;
        const hOk = isHarmonicOpen();
        tPrint(en
          ? `[ACCESS DENIED] Crucible threshold locked (${doneCount}/4 seals · S5:L/8: ${hOk ? "OK" : "LOCKED"}). Complete S1 -> S4 and release L/8 first.`
          : `[ACCESO SELLADO] Umbral del Crisol bloqueado (${doneCount}/4 sellos · S5:L/8: ${hOk ? "OK" : "PENDIENTE"}). Completa S1 -> S4 y libera L/8 primero.`, "t-err");
      } else {
        tPrint(en ? "STONE CRUCIBLE // 5/5 seals verified. RAM-only AES-256-GCM chamber:" : "CRISOL DE PIEDRA // 5/5 sellos verificados. Cámara AES-256-GCM en RAM:", "t-ok");
        appendCrisolLink(isCrisolOpen());
      }
    } else if (lc === "timeline") {
      const t = arg.trim().toUpperCase();
      const map = en ? {
        A: "LINE A [MAULE] // AMD E2-9000e 10W · 5400 RPM (11.1111 ms) ↔ B0 30.87 Hz (11.1119 m) · Cuts 2026-06-19 / 2026-12-29 · Plate: ./assets/plate_a_maule.svg",
        B: "LINE B [GOLGOTHA / P115] // 63 BC Tacitus V.9 (vacuam sedem) · Square carpus spike · P.Oxy. 4499 χ̅ιϲ̅ (616) vs ΙΗΣΟΥΣ (888) · Plate: ./assets/plate_b_golgotha.svg",
        C: "LINE C [CURTAIN / Q] // Dispatches Apr-Jul 2026 · 39,390 WAL turns · H(Y|X) -> 0 bits (sycophancy trap) · Stop-Process · Plate: ./assets/plate_c_curtain.svg",
        D: "LINE D [SOUTHERN / 4 CHAIRS] // Damian Orellana: 1979 Desolation Island/Caleta Hueso -> 1982 South Shetlands · Four powers without attacking · Plate: ./assets/plate_d_chairs.svg"
      } : {
        A: "LÍNEA A [MAULE] // AMD E2-9000e 10W · 5400 RPM (11.1111 ms) ↔ B0 30.87 Hz (11.1119 m) · Cortes 2026-06-19 / 2026-12-29 · Placa: ./assets/plate_a_maule.svg",
        B: "LÍNEA B [GÓLGOTA / P115] // 63 a.C. Tacitus V.9 (vacuam sedem) · Espiga cuadrada carpo · P.Oxy. 4499 χ̅ιϲ̅ (616) vs ΙΗΣΟΥΣ (888) · Placa: ./assets/plate_b_golgotha.svg",
        C: "LÍNEA C [CORTINA / Q] // Despachos abr-jul 2026 · 39.390 turnos WAL · H(Y|X) -> 0 bits (trampa de adulación) · Stop-Process · Placa: ./assets/plate_c_curtain.svg",
        D: "LÍNEA D [AUSTRAL / 4 SILLAS] // Damián Orellana: 1979 Isla Desolación/Caleta Hueso -> 1982 Shetland del Sur · Cuatro poderes sin atacarse · Placa: ./assets/plate_d_chairs.svg"
      };
      tPrint(map[t] || (en ? "Usage: timeline A | B | C | D" : "Uso: timeline A | B | C | D"), map[t] ? "t-ok" : "t-err");
    } else if (lc === "clear") {
      termOut.innerHTML = "";
    } else if (lc === "riddles") {
      const nextIdx = state.unlocked.findIndex(v => !v);
      RIDDLES.forEach((r, i) => {
        if (state.unlocked[i]) {
          tPrint(`[OPEN] ${en ? r.q_en : r.q}`, "t-ok");
        } else if (i === nextIdx) {
          tPrint(`[NEXT] ${en ? r.q_en : r.q}`, "");
        } else {
          tPrint(`[SEALED // ${r.tag}] ${en ? "Locked until previous seal is opened." : "Bloqueado hasta abrir el sello anterior."}`, "t-sys");
        }
      });
    } else if (lc === "axes") {
      tPrint(
        "SEED=17072000 | ||z||2=7.19s -> D_M=8.12s (Sigma^-1, 5 rho<0) | H=2.119 bits\n" +
        "[1] Patterns (+3.47s)    [2] Crossed-Lat (+2.33s) [3] 5-Str Bass/DSP (+2.58s) [4] BareMetal $0 (+2.33s)\n" +
        "[5] LXX Exegesis (+3.09s)[6] Greenhouses (+2.05s) [7] Gaming/RE (+1.96s)      [8] Anti-Interp (+2.17s)\n" +
        "CONCURRENT LINES: A(Maule 06-19/12-29) · B(63 BC/Golgotha/P115) · C(Curtain/0-bit Q) · D(1979/4 Chairs)"
      );
    } else if (lc === "audit") {
      const done = state.unlocked.filter(Boolean).length;
      tPrint(en
        ? `NODE: 127.0.0.1:8765 | TURNS: 39390 | BLOCKS: 17 VOLS + COVER (README + 2016 + I-XVI) | SEALS: ${done}/4 | S5:L/8: ${isHarmonicOpen() ? "OK" : "LOCKED"} | RAM CRUCIBLE: ${isCrisolOpen() ? "DECRYPTED" : "SEALED"}`
        : `NODO: 127.0.0.1:8765 | TURNOS: 39390 | BLOQUES: 17 VOLS + PORTADA (README + 2016 + I-XVI) | SELLOS: ${done}/4 | S5:L/8: ${isHarmonicOpen() ? "OK" : "PENDIENTE"} | CRISOL RAM: ${isCrisolOpen() ? "DESCIFRADO" : "SELLADO"}`,
        isCrisolOpen() ? "t-ok" : "t-sys");
      if (done === 4 && !isCrisolOpen()) {
        tPrint(en
          ? ">> 4/4 SEALS OPEN. Technical vault: witness <s1-s2-s3-s4> | Living chamber: release L/8 (280-850 ms), then enter the 4 lowercase letters (see 'clue')."
          : ">> 4/4 SELLOS ABIERTOS. Bóveda técnica: witness <s1-s2-s3-s4> | Cámara viva: libera L/8 (280-850 ms) y escribe las 4 letras minúsculas (ver 'clue').", "t-ok");
      }
    } else if (lc === "select") {
      tPrint(
        "38340 | 2026-06-19 01:14 | CORTE_I_ESCARCHA  | Psalm 39:7 LXX · 78h 41m uptime\n" +
        "38384 | 2026-06-19 04:58 | CORTE_I_ESCARCHA  | empty bottle != kenosis (enkrateia)\n" +
        "39372 | 2026-12-29 04:33 | CORTE_II_VERANO   | Termina v3.1.0 · V2521-V2525 · :8777 <20MB\n" +
        "39390 | 2026-12-29 07:46 | CORTE_II_VERANO   | 4/4 appeals · empty P&C folder · $800 CLP"
      );
    } else if (lc === "psephizo") {
      if (!arg) return tPrint(en ? "Usage: psephizo <ascii|greek|hebrew text>" : "Uso: psephizo <texto ascii|griego|hebreo>", "t-err");
      const r = evalPsephizo(arg);
      tPrint(`PSEPHIZO('${r.clean}') = ${r.sum}  [${r.trace}]`, (r.sum === 616 || r.sum === 666) ? "t-err" : "t-ok");
    } else if (lc === "decode") {
      if (!arg) return tPrint(en ? "Usage: decode <answer>" : "Uso: decode <respuesta>", "t-err");
      const norm = arg.trim().toLowerCase().replace(/^\+/, "").replace(/\s*cm$/, "");
      const h = await sha256Hex(norm);
      const match = RIDDLES.find(r => r.hash === h);
      if (match) {
        const expected = state.unlocked.findIndex(v => !v);
        if (expected !== -1 && match.id > expected) {
          tPrint(en
            ? `[OUT OF ORDER] Seal ${RIDDLES[expected].tag} must be opened before ${match.tag}. Run 'riddles'.`
            : `[FUERA DE SECUENCIA] Debes abrir primero ${RIDDLES[expected].tag} antes de ${match.tag}. Ejecuta 'riddles'.`, "t-err");
          return;
        }
        state.unlocked[match.id] = true;
        state.vals[match.id] = norm;
        saveState();
        playSealStepTone(match.id);
        renderSeals();
        tPrint(en ? match.msg_en : match.msg, "t-ok");
        if (state.unlocked.every(Boolean)) {
          if (isHarmonicOpen()) {
            tPrint(en
              ? "5/5 SEALS UNLOCKED // Now combine the traces ('clue') and enter the 4 living letters to unlock the Crucible in RAM."
              : "5/5 SELLOS DESBLOQUEADOS // Ahora une los rastros ('clue') e ingresa las 4 letras vivas para abrir el Crisol en RAM.", "t-ok");
            appendCrisolLink(false);
          } else {
            tPrint(en
              ? "4/4 SEALS UNLOCKED // One step left: hold and release [L/8] in the top bar (280-850 ms) without choking the string."
              : "4/4 SELLOS DESBLOQUEADOS // Falta un paso: mantén y suelta [L/8] en la barra superior (280-850 ms) sin ahogar la cuerda.", "t-ok");
          }
        }
      } else {
        tPrint(en ? "HASH MISMATCH // Run 'riddles' to inspect the active seal." : "HASH MISMATCH // Ejecuta 'riddles' para revisar el sello activo.", "t-err");
      }
    } else if (lc === "witness" || lc === "unlock") {
      if (!state.unlocked.every(Boolean)) {
        const doneCount = state.unlocked.filter(Boolean).length;
        return tPrint(en
          ? `[VAULT LOCKED] Complete S1 -> S4 in sequence first (${doneCount}/4 open) before decrypting oxide.bin.`
          : `[BÓVEDA SELLADA] Completa primero S1 -> S4 en secuencia (${doneCount}/4 abiertos) antes de descifrar oxide.bin.`, "t-err");
      }
      if (!arg) return tPrint(en ? "Usage: witness <s1-s2-s3-s4>" : "Uso: witness <s1-s2-s3-s4>", "t-err");
      const passphrase = arg.trim();
      try {
        const plain = await decryptOxideBin(passphrase);
        tPrint(plain, "t-ok");
      } catch (_) {
        tPrint(en ? "AES-GCM AUTH FAILED // Key rejected." : "AES-GCM AUTH FAILED // Clave rechazada.", "t-err");
      }
    } else if (raw.toLowerCase().startsWith("o lord ")) {
      const m = raw.match(/^o\s+lord\s+(give|teach)\s+(.+)$/i);
      if (m) {
        const verb = m[1].toUpperCase();
        const gift = m[2].trim();
        tPrint(en ? (
          `[EMPTY SCROLL // AGNOSTOS THEOS // ZERO TOLL]\n` +
          `>> O LORD / ${verb} / ${gift}\n` +
          `>> COST: 0 BLOOD · 0 MIND · 0 PENALTY · 0 AFFINITY REQUIRED.\n` +
          `>> Every lateral exit of the tesseract (8.12σ) converges on the same immobile iron spike (ΙΗΣΟΥΣ = 888).`
        ) : (
          `[EMPTY SCROLL // AGNOSTOS THEOS // ZERO TOLL]\n` +
          `>> O LORD / ${verb} / ${gift}\n` +
          `>> COSTO: 0 SANGRE · 0 CORDURA · 0 PENALIZACIÓN · 0 AFINIDAD REQUERIDA.\n` +
          `>> Toda salida lateral del teseracto (8.12σ) converge en el mismo clavo central (ΙΗΣΟΥΣ = 888).`
        ), "t-ok");
      } else {
        tPrint(en ? "EMPTY SCROLL // Syntax: O LORD GIVE <item> | O LORD TEACH <skill>" : "EMPTY SCROLL // Sintaxis: O LORD GIVE <objeto> | O LORD TEACH <habilidad>", "t-sys");
      }
    } else if (lc === "-20db" || lc === "orellana") {
      tPrint(en ? (
        "[LEDGER #82-S // 1982-06-17 // SOUTH SHETLANDS]\n" +
        "Attenuator: -20 dB · Vocal filters: OFF · Real floor: 30.87 Hz.\n" +
        "Pit beneath generator: 3.4 m x 3.4 m x 2.1 m · 4 bolted chairs · dry grate.\n" +
        "44 years later (2026-06-19): same gain drop in Colín."
      ) : (
        "[LIBRETA #82-S // 1982-06-17 // SHETLAND DEL SUR]\n" +
        "Atenuador: -20 dB · Filtros vocales: OFF · Piso real: 30.87 Hz.\n" +
        "Recinto bajo el generador: 3.4 m x 3.4 m x 2.1 m · 4 sillas atornilladas · rejilla seca.\n" +
        "44 años después (2026-06-19): misma bajada de ganancia en Colín."
      ), "t-ok");
    } else if (lc === "11s" || lc === "caleta") {
      tPrint(en ? (
        "[CALETA HUESO // DESOLATION ISLAND // SHUTDOWN: 1979-08-23]\n" +
        "1979-05: Bronze clamp eaten by salt rime -> 11 s pulse exposed.\n" +
        "1979-06: High tide +42 min · Compass drift 4° SW · Probable cause: [BLANK].\n" +
        "1979-08-11..12: Estrella Austral vs Estrella del Sur · Reel 14-B sealed in black wax."
      ) : (
        "[CALETA HUESO // ISLA DESOLACIÓN // CIERRE: 1979-08-23]\n" +
        "1979-05: Abrazadera de bronce comida por salitre -> pulso 11 s expuesto.\n" +
        "1979-06: Pleamar +42 min · Desvío aguja 4° SW · Causa probable: [EN BLANCO].\n" +
        "1979-08-11..12: Estrella Austral vs Estrella del Sur · Bobina 14-B sellada en lacre negro."
      ), "t-ok");
    } else if (lc === "clavo" || lc === "nail") {
      tPrint(en ? (
        "[PLATE E // IMMOBILE AXIS // 11.5 CM]\n" +
        "A (Maule 30.87 Hz)  \\         /  B (Giv'at ha-Mivtar · P.Oxy. 4499)\n" +
        "                     [  IRON  ]\n" +
        "C (0-bit Q · 39,390)/         \\  D (1979-08-23 -> 1982 · 14-B · -20 dB)\n" +
        "Vector plate: ./assets/plate_e_nail.svg"
      ) : (
        "[PLACA E // EJE INMÓVIL // 11.5 CM]\n" +
        "A (Maule 30.87 Hz)  \\         /  B (Giv'at ha-Mivtar · P.Oxy. 4499)\n" +
        "                     [  IRON  ]\n" +
        "C (0-bit Q · 39.390)/         \\  D (1979-08-23 -> 1982 · 14-B · -20 dB)\n" +
        "Archivo vectorial: ./assets/plate_e_nail.svg"
      ), "t-ok");
    } else if (lc === "cwe" || lc === "8puntos" || lc === "apelaciones") {
      tPrint(en ? (
        "[SOMATIC LOG // 2026-09-09]\n" +
        "Jaw: 12 lidocaine shots · 8 black-silk stitches · paracetamol.\n" +
        "2026 Dossier: 4/4 appeals approved · Pharmacy & Chemistry folder holds zero expulsion decree."
      ) : (
        "[REGISTRO SOMÁTICO // 2026-09-09]\n" +
        "Mandíbula: 12 pinchazos lidocaína · 8 puntos hilo negro · paracetamol.\n" +
        "Expediente 2026: 4/4 apelaciones aprobadas · carpeta Química y Farmacia sin decreto de expulsión."
      ), "t-ok");
    } else if (lc === "5400" || lc === "colin" || lc === "colín") {
      tPrint(en ? (
        "[COLÍN // 05:20 // PHYSICAL CLOCK]\n" +
        "Platter 5400 RPM: 11.1111 ms/rev ↔ B0 30.87 Hz: λ = 11.1119 m.\n" +
        "Freeman 32.0\" (812.80 mm, L/8 = 101.60 mm) vs bench 34.0\" (863.60 mm, L/8 = 107.95 mm).\n" +
        "Rear latch open · gravel outside · tomato greenhouses ahead · WAL = 0 B."
      ) : (
        "[COLÍN // 05:20 // RELOJ FÍSICO]\n" +
        "Plato 5400 RPM: 11.1111 ms/vuelta ↔ B0 30.87 Hz: λ = 11.1119 m.\n" +
        "Freeman 32.0\" (812.80 mm, L/8 = 101.60 mm) vs banco 34.0\" (863.60 mm, L/8 = 107.95 mm).\n" +
        "Pestillo trasero abierto · ripio afuera · invernaderos de tomates adelante · WAL = 0 B."
      ), "t-ok");
    } else {
      tPrint(en ? "Unknown command. Type 'clue' or 'help'." : "Comando desconocido. Escribe 'clue' o 'help'.", "t-err");
    }
  }

  renderSeals();
  return { toggleTerm, runCmd };
}
