// assets/core/psephizo.js, Shared Greek/Hebrew/ASCII isopsephy & standing-wave math
export const GREEK_VALS = {
  "Α":1,"Β":2,"Γ":3,"Δ":4,"Ε":5,"Ϛ":6,"Ζ":7,"Η":8,"Θ":9,
  "Ι":10,"Κ":20,"Λ":30,"Μ":40,"Ν":50,"Ξ":60,"Ο":70,"Π":80,"Ϟ":90,
  "Ρ":100,"Σ":200,"Ϲ":200,"ς":200,"Τ":300,"Υ":400,"Φ":500,"Χ":600,"Ψ":700,"Ω":800,"Ϡ":900
};

export const HEBREW_VALS = {
  "א":1,"ב":2,"ג":3,"ד":4,"ה":5,"ו":6,"ז":7,"ח":8,"ט":9,
  "י":10,"כ":20,"ך":20,"ל":30,"מ":40,"ם":40,"נ":50,"ן":50,"ס":60,"ע":70,"פ":80,"ף":80,"צ":90,"ץ":90,
  "ק":100,"ר":200,"ש":300,"ת":400
};

const ASCII_MAP = {
  b:2, g:3, d:4, h:5, w:6, v:6, z:7, t:9, y:10, j:10,
  k:20, l:30, m:40, n:50, s:60, p:80, f:80, q:100, c:100, r:200, x:300
};

export function stripDiacritics(str) {
  return str.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toUpperCase();
}

export function evalPsephizo(raw) {
  const norm = stripDiacritics(raw.trim());
  let gSum = 0;
  const gTrace = [];
  for (const ch of norm) {
    if (GREEK_VALS[ch]) { gSum += GREEK_VALS[ch]; gTrace.push(`${ch}=${GREEK_VALS[ch]}`); }
    else if (HEBREW_VALS[ch]) { gSum += HEBREW_VALS[ch]; gTrace.push(`${ch}=${HEBREW_VALS[ch]}`); }
  }
  if (gSum > 0) return { clean: raw.trim(), sum: gSum, trace: gTrace.join(" + ") };

  const clean = raw.toLowerCase().replace(/[^a-z]/g, "");
  if (clean === "neronkaisar" || clean === "neroncaesar") {
    return { clean, sum: 666, trace: "N(50)+R(200)+W(6)+N(50) + Q(100)+S(60)+R(200)" };
  }
  if (clean === "nerocaesar" || clean === "nerokaisar") {
    return { clean, sum: 616, trace: "N(50)+R(200)+W(6) + Q(100)+S(60)+R(200)" };
  }
  let sum = 0;
  const trace = [];
  for (const ch of clean) {
    const v = ASCII_MAP[ch] || 0;
    sum += v;
    if (v) trace.push(`${ch}=${v}`);
  }
  return { clean, sum, trace: trace.join(" + ") };
}

export function computeLedgerToken(str) {
  let codeSum = 0;
  let iso = 0;
  let xorSum = 0;
  let mode = "A1Z26";
  const trace = [];
  const hexBytes = [];
  const normG = stripDiacritics(str);

  for (let i = 0; i < str.length; i++) {
    const ch = str[i];
    const gCh = normG[i] || ch.toUpperCase();
    const code = ch.charCodeAt(0);
    codeSum += code;
    xorSum += ((code & 0xFF) ^ 0x6D);
    hexBytes.push(code.toString(16).padStart(2, "0").toUpperCase());

    if (GREEK_VALS[gCh]) {
      mode = "GREEK";
      iso += GREEK_VALS[gCh];
      trace.push(`${gCh}=${GREEK_VALS[gCh]}`);
    } else if (HEBREW_VALS[ch]) {
      mode = "HEBREW";
      iso += HEBREW_VALS[ch];
      trace.push(`${ch}=${HEBREW_VALS[ch]}`);
    } else {
      const upper = code >= 97 && code <= 122 ? code - 32 : code;
      if (upper >= 65 && upper <= 90) iso += (upper - 64);
    }
  }
  const primary = (mode === "GREEK" || mode === "HEBREW") ? iso : codeSum;
  return {
    token: str,
    len: str.length,
    mode,
    iso,
    codeSum,
    primary,
    trace: trace.join("+"),
    hexVal: "0x" + primary.toString(16).toUpperCase(),
    mod888: primary % 888,
    mod616: primary % 616,
    xorSum,
    hexBytes: hexBytes.join(" ")
  };
}

export function bridgeTable(scaleMm = 863.6) {
  return [8, 9, 10, 11].map(n => ({ n, mm: +(scaleMm / n).toFixed(2) }));
}
