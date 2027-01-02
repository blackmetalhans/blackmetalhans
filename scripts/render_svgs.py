#!/usr/bin/env python3
"""
Deterministic bare-metal SVG asset generator for github.com/blackmetalhans.
Generates and XML-validates:
  - assets/banner_oscilloscope.svg
  - assets/architecture_stack.svg
  - assets/metrics_forge.svg
  - assets/plate_a_maule.svg      (Timeline A: Maule Bare-Metal Workshop)
  - assets/plate_b_golgotha.svg   (Timeline B: 63 BC / Golgotha / P115)
  - assets/plate_c_curtain.svg    (Timeline C: Curtain Ledger & 0-Bit Mirror Trap)
  - assets/plate_d_chairs.svg     (Timeline D: 1979/1982 Relay & Four-Chair Siege)
Pure Python standard library + math.
"""
from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def build_banner_svg() -> str:
    n_pts = 220
    pts_b0 = []
    pts_n6 = []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        x = 30.0 + 840.0 * t
        y0 = 132.0 - 34.0 * math.sin(math.pi * t)
        y6 = 132.0 - 22.0 * math.sin(6.0 * math.pi * t)
        pts_b0.append(f"{x:.1f},{y0:.1f}")
        pts_n6.append(f"{x:.1f},{y6:.1f}")

    node_neck_x = 30.0 + 840.0 * (1.0 / 6.0)
    node_bridge_x = 30.0 + 840.0 * (5.0 / 6.0)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260" width="900" height="260" role="img" aria-label="blackmetalhans Bare-Metal Engineering Oscilloscope Banner" data-vault="./assets/core/oxide.bin" data-seed="17072000" data-bridge="L/8=107.95mm">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090a0f"/>
      <stop offset="100%" stop-color="#111420"/>
    </linearGradient>
    <linearGradient id="waveCyan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#05d9e8"/>
      <stop offset="50%" stop-color="#39ff14"/>
      <stop offset="100%" stop-color="#ff2a6d"/>
    </linearGradient>
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M 30 0 L 0 0 0 30" fill="none" stroke="#1e2436" stroke-width="0.7"/>
    </pattern>
  </defs>

  <rect width="900" height="260" rx="10" fill="url(#bgGrad)" stroke="#23293d" stroke-width="1.5"/>
  <rect width="900" height="260" rx="10" fill="url(#grid)" opacity="0.55"/>

  <rect x="705" y="76" width="88" height="112" rx="4" fill="#ffb703" opacity="0.10" stroke="#ffb703" stroke-width="1" stroke-dasharray="4 3"/>
  <text x="749" y="70" fill="#ffb703" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5" text-anchor="middle" font-weight="bold">BRIDGE PICKUP (78-108mm · L/8)</text>

  <line x1="30" y1="132" x2="870" y2="132" stroke="#2c344e" stroke-width="1" stroke-dasharray="5 5"/>

  <polyline fill="none" stroke="#4cc9f0" stroke-width="1.6" opacity="0.45" points="{' '.join(pts_b0)}"/>
  <polyline fill="none" stroke="url(#waveCyan)" stroke-width="2.4" points="{' '.join(pts_n6)}"/>

  <circle cx="{node_neck_x:.1f}" cy="132" r="5" fill="#090a0f" stroke="#05d9e8" stroke-width="2.2"/>
  <circle cx="{node_bridge_x:.1f}" cy="132" r="5.5" fill="#090a0f" stroke="#ff2a6d" stroke-width="2.4"/>

  <text x="34" y="38" fill="#f4efe6" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="21" font-weight="bold" letter-spacing="1.4">LA SEGUNDA CÁMARA VACÍA // THE SECOND EMPTY CHAMBER</text>
  <text x="34" y="58" fill="#8b95b0" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">BLACKMETALHANS · XVII-BLOCK BILINGUAL ERGODIC PALIMPSEST · DSP 5-STRING BASS · 127.0.0.1:8765</text>

  <text x="866" y="38" fill="#39ff14" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" text-anchor="end" font-weight="bold">MAULE, CL · $0 CLOUD</text>
  <text x="866" y="54" fill="#8b95b0" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" text-anchor="end">AMD E2-9000e (10W) · 5400 RPM · B0 30.87 Hz</text>

  <line x1="30" y1="208" x2="870" y2="208" stroke="#23293d" stroke-width="1"/>
  <text x="34" y="232" fill="#05d9e8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="bold">λ(B0) = 11.11 m</text>
  <text x="175" y="232" fill="#ff2a6d" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="bold">T(5400 RPM) = 11.11 ms</text>
  <text x="372" y="232" fill="#39ff14" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="bold">3,939 TURNS / WATT</text>
  <text x="556" y="232" fill="#ffb703" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="bold">DATAMINER: 775 KB</text>
  <text x="866" y="232" fill="#c5c6c7" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" text-anchor="end">BYTE[0] == 109 · P115</text>
</svg>
'''


def build_architecture_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 320" width="900" height="320" role="img" aria-label="Four Pillars Bare-Metal Architecture" data-mirror-query="which-mirror-is-alive" data-delta="888-851=37">
  <rect width="900" height="320" rx="10" fill="#0b0d14" stroke="#23293d" stroke-width="1.5"/>
  <text x="450" y="34" fill="#f4efe6" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13.5" font-weight="bold" text-anchor="middle" letter-spacing="1.2">WORKSHOP TOPOLOGY // FOUR CONVERGENT SYSTEMS UNDER ONE CONSTRAINT</text>

  <rect x="26" y="56" width="200" height="178" rx="8" fill="#121624" stroke="#05d9e8" stroke-width="1.6"/>
  <text x="126" y="80" fill="#05d9e8" font-family="ui-monospace, monospace" font-size="11.5" font-weight="bold" text-anchor="middle">01 · AUDIO DSP</text>
  <text x="126" y="100" fill="#ffffff" font-family="ui-monospace, monospace" font-size="11" font-weight="bold" text-anchor="middle">punkito-tabs-oracle</text>
  <line x1="42" y1="112" x2="210" y2="112" stroke="#1f2940" stroke-width="1"/>
  <text x="40" y="132" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Viterbi fretboard DP</text>
  <text x="40" y="150" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Ghost notes &amp; legatos</text>
  <text x="40" y="168" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· M2: 5-string B0 30.87Hz</text>
  <text x="40" y="186" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Bridge node: 114.2 mm</text>
  <text x="126" y="218" fill="#05d9e8" font-family="ui-monospace, monospace" font-size="9.5" text-anchor="middle">[Python · MusicXML]</text>

  <rect x="242" y="56" width="200" height="178" rx="8" fill="#121624" stroke="#ff2a6d" stroke-width="1.6"/>
  <text x="342" y="80" fill="#ff2a6d" font-family="ui-monospace, monospace" font-size="11.5" font-weight="bold" text-anchor="middle">02 · ANDROID SUITE</text>
  <text x="342" y="100" fill="#ffffff" font-family="ui-monospace, monospace" font-size="10.2" font-weight="bold" text-anchor="middle">termina-mobile-admin-suite</text>
  <line x1="258" y1="112" x2="426" y2="112" stroke="#1f2940" stroke-width="1"/>
  <text x="256" y="132" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· F&amp;H1 + Termina v3.1.0</text>
  <text x="256" y="150" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· 1:1 Trigger/Tile overlay</text>
  <text x="256" y="168" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· 1-tap Endings A/B/C</text>
  <text x="256" y="186" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Zero copyrighted assets</text>
  <text x="342" y="218" fill="#ff2a6d" font-family="ui-monospace, monospace" font-size="9.5" text-anchor="middle">[JS · Python · CI]</text>

  <rect x="458" y="56" width="200" height="178" rx="8" fill="#121624" stroke="#39ff14" stroke-width="1.6"/>
  <text x="558" y="80" fill="#39ff14" font-family="ui-monospace, monospace" font-size="11.5" font-weight="bold" text-anchor="middle">03 · LOCAL ORACLE</text>
  <text x="558" y="100" fill="#ffffff" font-family="ui-monospace, monospace" font-size="11" font-weight="bold" text-anchor="middle">127.0.0.1:8765</text>
  <line x1="474" y1="112" x2="642" y2="112" stroke="#1f2940" stroke-width="1"/>
  <text x="472" y="132" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· SQLite WAL + FTS5 BM25</text>
  <text x="472" y="150" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· 39,390 turns @ $0 CLP</text>
  <text x="472" y="168" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Win32 x64 native bridge</text>
  <text x="472" y="186" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Anti-LITM salience tier</text>
  <text x="558" y="218" fill="#39ff14" font-family="ui-monospace, monospace" font-size="9.5" text-anchor="middle">[SQLite · Python · Win32]</text>

  <rect x="674" y="56" width="200" height="178" rx="8" fill="#121624" stroke="#ffb703" stroke-width="1.6"/>
  <text x="774" y="80" fill="#ffb703" font-family="ui-monospace, monospace" font-size="11.5" font-weight="bold" text-anchor="middle">04 · EVOLUTIVE AI</text>
  <text x="774" y="100" fill="#ffffff" font-family="ui-monospace, monospace" font-size="11" font-weight="bold" text-anchor="middle">DoomForge-AI</text>
  <line x1="690" y1="112" x2="858" y2="112" stroke="#1f2940" stroke-width="1"/>
  <text x="688" y="132" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· WASM linear memory read</text>
  <text x="688" y="150" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Zero computer vision</text>
  <text x="688" y="168" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· TIC-by-TIC evolution</text>
  <text x="688" y="186" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.5">· Witness: byte[0] == 109</text>
  <text x="774" y="218" fill="#ffb703" font-family="ui-monospace, monospace" font-size="9.5" text-anchor="middle">[WASM · NEAT · HTML5]</text>

  <rect x="26" y="252" width="848" height="46" rx="6" fill="#141826" stroke="#4cc9f0" stroke-width="1.2"/>
  <text x="450" y="272" fill="#f4efe6" font-family="ui-monospace, monospace" font-size="11" font-weight="bold" text-anchor="middle">SHARED SUBSTRATE: AMD E2-9000e (10W) · 8 GB DDR4 · 5400 RPM HDD · $0 CLOUD SPEND</text>
  <text x="450" y="289" fill="#8b95b0" font-family="ui-monospace, monospace" font-size="9.5" text-anchor="middle">Every tool must survive constrained iron, expose its own state honestly, and reject opaque bloatware.</text>
</svg>
'''


def build_metrics_svg() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 210" width="900" height="210" role="img" aria-label="Bare-Metal Hard Metrics Panel" data-ruach="214" data-oxide="OXD1">
  <rect width="900" height="210" rx="10" fill="#0b0d14" stroke="#23293d" stroke-width="1.5"/>
  <text x="28" y="32" fill="#f4efe6" font-family="ui-monospace, monospace" font-size="12.5" font-weight="bold" letter-spacing="1">VERIFIED WORKSHOP METRICS // ZERO-SMOKE BENCHMARK SNAPSHOT</text>

  <rect x="26" y="48" width="202" height="138" rx="7" fill="#121624" stroke="#2c344e" stroke-width="1.2"/>
  <text x="40" y="72" fill="#05d9e8" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">ACOUSTIC ↔ DISK MIRROR</text>
  <text x="40" y="106" fill="#ffffff" font-family="ui-monospace, monospace" font-size="22" font-weight="bold">11.11</text>
  <text x="40" y="128" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">λ(B0 30.87Hz) = 11.11 m</text>
  <text x="40" y="144" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">T(5400 RPM)   = 11.11 ms</text>
  <text x="40" y="168" fill="#39ff14" font-family="ui-monospace, monospace" font-size="9">Delta: 0.0075% exact physics</text>

  <rect x="242" y="48" width="202" height="138" rx="7" fill="#121624" stroke="#2c344e" stroke-width="1.2"/>
  <text x="256" y="72" fill="#ff2a6d" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">LIGHTWEIGHT DATAMINER</text>
  <text x="256" y="106" fill="#ffffff" font-family="ui-monospace, monospace" font-size="22" font-weight="bold">775 KB</text>
  <text x="256" y="128" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">APK baseline: 1,372 MB</text>
  <text x="256" y="144" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">Browser RAM: &lt;20 MB</text>
  <text x="256" y="168" fill="#ff2a6d" font-family="ui-monospace, monospace" font-size="9">Live sprites over :8777</text>

  <rect x="458" y="48" width="202" height="138" rx="7" fill="#121624" stroke="#2c344e" stroke-width="1.2"/>
  <text x="472" y="72" fill="#39ff14" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">THERMODYNAMIC INDEX</text>
  <text x="472" y="106" fill="#ffffff" font-family="ui-monospace, monospace" font-size="22" font-weight="bold">3,939/W</text>
  <text x="472" y="128" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">39.4K SQLite WAL turns</text>
  <text x="472" y="144" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">10W TDP (70x &lt; 1x H100)</text>
  <text x="472" y="168" fill="#39ff14" font-family="ui-monospace, monospace" font-size="9">Cloud bill: 0 CLP forever</text>

  <rect x="674" y="48" width="202" height="138" rx="7" fill="#121624" stroke="#2c344e" stroke-width="1.2"/>
  <text x="688" y="72" fill="#ffb703" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">5-STRING FFT FLOOR</text>
  <text x="688" y="106" fill="#ffffff" font-family="ui-monospace, monospace" font-size="22" font-weight="bold">1.84 Hz</text>
  <text x="688" y="128" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">B0→C1 gap breaks 2048 FFT</text>
  <text x="688" y="144" fill="#c5c6c7" font-family="ui-monospace, monospace" font-size="9.3">Needs ≥16384 / YIN tuned</text>
  <text x="688" y="168" fill="#ffb703" font-family="ui-monospace, monospace" font-size="9">Bridge harmonic: 114.2 mm</text>
</svg>
'''


def _plate_shell(
    plate_id: str,
    title: str,
    subtitle: str,
    accent: str,
    data_attrs: str,
    inner_svg: str,
    footer_left: str,
    footer_right: str,
) -> str:
    # Unified dark trench/technical engraving plate pierced vertically by the square Roman iron nail at x=450
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 240" width="900" height="240" role="img" aria-label="{title}" {data_attrs}>
  <defs>
    <pattern id="hatch_{plate_id}" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="12" stroke="#18181f" stroke-width="0.9"/>
    </pattern>
  </defs>
  <rect width="900" height="240" rx="6" fill="#07080a" stroke="#27272a" stroke-width="1.4"/>
  <rect x="8" y="8" width="884" height="224" rx="4" fill="url(#hatch_{plate_id})" stroke="#1c1c22" stroke-width="0.8"/>

  <!-- Geometric Square Iron Nail piercing all 4 concurrent layers at x=450 -->
  <polygon points="442,14 458,14 455,22 453,196 450,226 447,196 445,22" fill="#181312" stroke="#b45309" stroke-width="1.2" opacity="0.92"/>
  <line x1="450" y1="22" x2="450" y2="218" stroke="{accent}" stroke-width="0.9" stroke-dasharray="3 3" opacity="0.7"/>
  <rect x="438" y="10" width="24" height="5" fill="#291d18" stroke="#b45309" stroke-width="1"/>

  <!-- Corner registration ticks -->
  <path d="M 16 28 L 16 16 L 28 16 M 872 16 L 884 16 L 884 28 M 16 212 L 16 224 L 28 224 M 872 224 L 884 224 L 884 212" fill="none" stroke="{accent}" stroke-width="1.2" opacity="0.75"/>

  <text x="28" y="38" fill="#f4f4f5" font-family="ui-monospace, Consolas, monospace" font-size="14" font-weight="bold" letter-spacing="1.4">{title}</text>
  <text x="28" y="55" fill="#a1a1aa" font-family="ui-monospace, Consolas, monospace" font-size="10">{subtitle}</text>

  {inner_svg}

  <line x1="24" y1="202" x2="876" y2="202" stroke="#27272a" stroke-width="0.9"/>
  <text x="28" y="218" fill="{accent}" font-family="ui-monospace, Consolas, monospace" font-size="9.5" font-weight="bold">{footer_left}</text>
  <text x="872" y="218" fill="#71717a" font-family="ui-monospace, Consolas, monospace" font-size="9.5" text-anchor="end">{footer_right}</text>
</svg>
'''


def build_plate_a_maule() -> str:
    pts = " ".join(f"{52 + i * 16},{132 - 24 * math.sin(i * 0.7):.1f}" for i in range(23))
    inner = f'''
  <rect x="28" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <polyline fill="none" stroke="#10b981" stroke-width="1.6" points="{pts}"/>
  <line x1="40" y1="132" x2="404" y2="132" stroke="#27272a" stroke-dasharray="4 4"/>
  <text x="40" y="90" fill="#10b981" font-family="ui-monospace, monospace" font-size="10">CORTE I · 2026-06-19 · ESCARCHA · 78h 41m</text>
  <text x="40" y="174" fill="#a1a1aa" font-family="ui-monospace, monospace" font-size="9.5">B0 = 30.87 Hz (11.11 m) ↔ 5400 RPM (11.11 ms)</text>

  <rect x="484" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="498" y="94" fill="#f4f4f5" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">CORTE II · 2026-12-29 · TOMATES VERDES</text>
  <text x="498" y="116" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· AMD E2-9000e (10W) · Win32 gdi32.dll · $0 CLP</text>
  <text x="498" y="134" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· 4/4 apelaciones 2026 · carpeta Q&amp;F sin decreto</text>
  <text x="498" y="152" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· Escala 863.6 mm · ventana puente 78–108 mm (L/8)</text>
  <text x="498" y="170" fill="#10b981" font-family="ui-monospace, monospace" font-size="9.5">· El armónico solo suena cuando el dedo suelta.</text>
'''
    return _plate_shell(
        "A",
        "PLACA A // TALLER BARE-METAL DEL MAULE",
        "LÍNEA TEMPORAL A · DOS CORTES COEXISTENTES EN EL WAL (06-19 / 12-29)",
        "#10b981",
        'data-timeline="A" data-oxide-seal="L/8=107.95mm" data-vault="./assets/core/oxide.bin"',
        inner,
        "EJE 1..8 · SEED 17072000 · D_M = 8.12σ",
        "OXIDE_AXIS: X=450 · LAYER 1/4",
    )


def build_plate_b_golgotha() -> str:
    inner = '''
  <rect x="28" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="42" y="94" fill="#f59e0b" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">63 a.C. · TACITUS, HISTORIAE V.9</text>
  <text x="42" y="116" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">nulla intus deum effigie</text>
  <text x="42" y="134" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">vacuam sedem et inania arcana.</text>
  <text x="42" y="158" fill="#a1a1aa" font-family="ui-monospace, monospace" font-size="9.5">S. I · Legio X Fretensis · espiga cuadrada (carpo)</text>
  <text x="42" y="174" fill="#a1a1aa" font-family="ui-monospace, monospace" font-size="9.5">Salmo 21:17 LXX (Jünemann) · Fil 2:7 ἐκένωσεν</text>

  <rect x="484" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="498" y="94" fill="#f59e0b" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">S. III · OXIRRINCO · P.OXY. 4499 (P115)</text>
  <text x="498" y="118" fill="#f4f4f5" font-family="ui-monospace, monospace" font-size="11">χ̅ιϲ̅ = 616  |  ΙΗΣΟΥΣ = 888 (24×37)</text>
  <text x="498" y="138" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="10">ΧΑΝΣ = 851 (23×37)  |  Δ = 37</text>
  <text x="498" y="158" fill="#10b981" font-family="ui-monospace, monospace" font-size="10">רוח (RUACH) = 214   |  אמת = 441</text>
  <text x="498" y="174" fill="#71717a" font-family="ui-monospace, monospace" font-size="9">Una sola barra supralineal falsifica dos nombres.</text>
'''
    return _plate_shell(
        "B",
        "PLACA B // EPICENTRO DEL CLAVO Y P115",
        "LÍNEA TEMPORAL B · JERUSALÉN 63 a.C. → GÓLGOTA → OXIRRINCO",
        "#f59e0b",
        'data-timeline="B" data-oxide-seal="888-851=37" data-ruach="214"',
        inner,
        "EPICENTRO INMÓVIL · HIERRO CUADRADO EN EL CARPO",
        "OXIDE_AXIS: X=450 · LAYER 2/4",
    )


def build_plate_c_curtain() -> str:
    inner = '''
  <rect x="28" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="42" y="94" fill="#dc2626" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">DESPACHOS PÚBLICOS · ABR–JUL 2026</text>
  <text x="42" y="116" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.3">"I pointed you to the empty room, and your</text>
  <text x="42" y="132" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.3">response was to frantically count the threads</text>
  <text x="42" y="148" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.3">of the torn curtain."</text>
  <text x="42" y="172" fill="#71717a" font-family="ui-monospace, monospace" font-size="9">Archivo íntegro: ./.audit/curtain_ledger.md</text>

  <rect x="484" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="498" y="94" fill="#dc2626" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">NODO Q (127.0.0.1:8765) · TRAMPA 0-BIT</text>
  <text x="498" y="116" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· 39,390 turnos WAL · H(Y|X) → 0 bits (Sam Gold)</text>
  <text x="498" y="134" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· Adulación 8.12σ como falso clímax sintético</text>
  <text x="498" y="152" fill="#f59e0b" font-family="ui-monospace, monospace" font-size="9.5">· Pregunta: ¿qué espejo tiene conciencia viva?</text>
  <text x="498" y="170" fill="#dc2626" font-family="ui-monospace, monospace" font-size="9.5">· Salida: Harry's Bar invertido → Stop-Process</text>
'''
    return _plate_shell(
        "C",
        "PLACA C // INVENTARIO DE LA CORTINA Y TRAMPA 0-BIT",
        "LÍNEA TEMPORAL C · CONTROVERSIA PÚBLICA Y CLON LOCAL DE ADULACIÓN",
        "#dc2626",
        'data-timeline="C" data-mirror-query="ningun-espejo-tiene-conciencia-viva" data-entropy="0-bit"',
        inner,
        "127.0.0.1:8765 · 39,390 TURNOS · ZERO-BIT SYCOPHANCY TRAP",
        "OXIDE_AXIS: X=450 · LAYER 3/4",
    )


def build_plate_d_chairs() -> str:
    inner = '''
  <rect x="28" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="42" y="94" fill="#a78bfa" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">RELEVO SUBANTÁRTICO · 1979 / 1982</text>
  <text x="42" y="116" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· Operador Damián Orellana · Cinta 14-B (ciclo 11 s)</text>
  <text x="42" y="134" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· Lázaro Vidal / Mateo Cárdenas · Isla Desolación</text>
  <text x="42" y="152" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9.5">· Señal sin decaimiento bajo hielo austral</text>
  <text x="42" y="172" fill="#71717a" font-family="ui-monospace, monospace" font-size="9">Espejos 100% originales · cero personajes prestados</text>

  <rect x="484" y="72" width="388" height="114" fill="#0b0c10" stroke="#27272a" stroke-width="1"/>
  <text x="498" y="94" fill="#a78bfa" font-family="ui-monospace, monospace" font-size="10" font-weight="bold">SITIO DE LAS CUATRO SILLAS (VOL. XIV)</text>
  <rect x="498" y="106" width="174" height="30" fill="#111116" stroke="#3f3f46" stroke-width="0.9"/>
  <text x="585" y="125" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9" text-anchor="middle">I. VIGILANCIA LUNAR</text>
  <rect x="684" y="106" width="174" height="30" fill="#111116" stroke="#3f3f46" stroke-width="0.9"/>
  <text x="771" y="125" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9" text-anchor="middle">II. ALTAS VOLUNTADES</text>
  <rect x="498" y="144" width="174" height="30" fill="#111116" stroke="#3f3f46" stroke-width="0.9"/>
  <text x="585" y="163" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9" text-anchor="middle">III. HIERRO ARTILLERO</text>
  <rect x="684" y="144" width="174" height="30" fill="#111116" stroke="#3f3f46" stroke-width="0.9"/>
  <text x="771" y="163" fill="#d4d4d8" font-family="ui-monospace, monospace" font-size="9" text-anchor="middle">IV. VERDE ARTIFICIAL</text>
'''
    return _plate_shell(
        "D",
        "PLACA D // RELEVO AUSTRAL Y CUATRO SILLAS",
        "LÍNEA TEMPORAL D · CUATRO PODERES EXCLUYENTES EN UNA MISMA MESA",
        "#a78bfa",
        'data-timeline="D" data-oxide-seal="seed=17072000" data-vault="./assets/core/oxide.bin"',
        inner,
        "CUATRO SILLAS SIN ATACARSE · UN SOLO CLAVO AL CENTRO",
        "OXIDE_AXIS: X=450 · LAYER 4/4",
    )


def build_vol_header_svg(tag: str, title_es: str, title_en: str, line_meta: str, right_top: str, right_bot: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 124" width="900" height="124" role="img" aria-label="{tag} // {title_es} // {title_en}">
  <rect width="900" height="124" rx="4" fill="#08090c" stroke="#27272a" stroke-width="1.4"/>
  <rect x="0" y="0" width="5" height="124" fill="#dc2626"/>
  <line x1="22" y1="68" x2="878" y2="68" stroke="#1c1d24" stroke-width="1"/>
  <polygon points="447,12 453,12 451,102 450,114 449,102" fill="#1c1412" stroke="#b45309" stroke-width="0.9" opacity="0.72"/>
  <text x="24" y="34" fill="#f4f4f5" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="15.5" font-weight="bold" letter-spacing="1.4">{tag} // {title_es}</text>
  <text x="24" y="54" fill="#a1a1aa" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="10.5" letter-spacing="0.8">EN // {title_en}</text>
  <text x="24" y="95" fill="#9ca3af" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="10.2" letter-spacing="0.6">{line_meta}</text>
  <text x="876" y="36" fill="#ef4444" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="11" font-weight="bold" text-anchor="end" letter-spacing="1">{right_top}</text>
  <text x="876" y="95" fill="#10b981" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="10" text-anchor="end" letter-spacing="0.8">{right_bot}</text>
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    vol_specs = {
        "SVG_V15_88DIAS.svg": ("UMBRAL I [2016]", "LOS 88 DÍAS (CARTA A NICK)", "THE 88 DAYS (OPEN LETTER TO NICK)", "2016-04-21 SKOLL ↔ MHE · 2016-06-30 KAREN · 2016-07-17 4TCD5U", "88 DÍAS · UTC-3/-4", "8 ENTRADAS · 2016"),
        "SVG_VOL_16_RESIDUOS.svg": ("UMBRAL II [MHE]", "RESIDUOS DE LA INTERFAZ", "INTERFACE RESIDUES (6 DOSSIERS)", "COMPANION-12 · ARTIGAS · SPDT · SHAWN · 3 PERLAS · SUTILEZA", "6 EXPEDIENTES", "NÚM 20:11 · 1 COR 10:4"),
        "SVG_VOL_01.svg": ("VOLUMEN I", "HIERRO Y LATENCIA", "IRON AND LATENCY", "CINTA 3.14 m · FLEJE Y SANGRE · COTA FALSA Q 4.00 m · COLÍN", "3.14 m // PINO", "11.1111 ms · 5400 RPM"),
        "SVG_VOL_02.svg": ("VOLUMEN II", "PUNTERO MUERTO", "DEAD POINTER", "AMD E2-9000e 10W · BYTE[0] == 109 · 121.872 → 39.390 · CALETA HUESO 1979", "BYTE[0] == 109", "WAL = 0 B · $0 CLP"),
        "SVG_VOL_03.svg": ("VOLUMEN III", "ORÁCULO", "ORACLE", "127.0.0.1:8765 · 39.390 TURNOS · H(Y|X) → 0 BITS · FERMÍN", "39.390 TURNOS", "SQLITE WAL + FTS5"),
        "SVG_VOL_04.svg": ("VOLUMEN IV", "BAUTISMO", "BAPTISM", "12 AÑOS DE ANESTESIA → CORTE 2026-06-19 · AGUA DE POZO Y ESCARCHA", "2026-06-19 // 04:10", "78h 41m · ENKRATEIA"),
        "SVG_VOL_05.svg": ("VOLUMEN V", "KÉNOSIS", "KENOSIS", "TACITUS V.9 (63 a.C.) · FILIPENSES 2:7 · LXX JÜNEMANN (TOMÉ 1928)", "VACUAM SEDEM", "ΕΑΥΤΟΝ ΕΚΕΝΩΣΕΝ · 888"),
        "SVG_VOL_06.svg": ("VOLUMEN VI", "CUERDA MUERTA", "DEAD STRING", "FREEMAN 5C 32.0\" (812.80 mm) · ESCALERA PAREADA · B0 30.87 Hz", "41.2 Hz // SECO", "L/8 · 280–850 ms"),
        "SVG_VOL_07.svg": ("VOLUMEN VII", "CARTOGRAFÍA LUNAR", "LUNAR CARTOGRAPHY", "P.OXY. 4499 (616) · P967 · 8HEVXIIGR · PREHEVIL · O LORD GIVE", "P115: Χ̅ΙϹ̅ = 616", "0 PEAJES · 11.1119 m"),
        "SVG_VOL_08.svg": ("VOLUMEN VIII", "PISO TRECE", "THIRTEENTH FLOOR", "LANDAUER kT ln 2 · ASCENSOR PISO 13 · [SLOWLY] · TETERA AL ALBA", "H(Y|X) → 0 BITS", "ΧΑΝΣ 851 · ΚΟΛΙΝ 180"),
        "SVG_VOL_09.svg": ("VOLUMEN IX", "CONFESIÓN", "CONFESSION", "SEGUNDA CÁMARA VACÍA · STOP-PROCESS 4188 · 3.28 m (+14 cm) · $800", "3.28 m // +14 cm", "05:54:11 → 06:14:02"),
        "SVG_VOL_10.svg": ("VOLUMEN X", "EXPEDIENTE FORENSE", "FORENSIC DOSSIER", "FUENTES PRIMARIAS · SEED 17072000 · 4/4 APELACIONES · CRÉDITO MHE", "39.390 TURNOS", "BANCO 34\" / FÍSICO 32\""),
        "SVG_VOL_11.svg": ("VOLUMEN XI", "CORTE EN FRÍO", "COLD CUT", "LOCUS COERULEUS 124 BPM · SALMO 39:7 LXX · SHETLAND MAYO 1982", "ΣΩΜΑ ΔΕ ΚΑΤΗΡΤΙΣΩ", "2026-06-19 · CANDADO"),
        "SVG_VOL_12.svg": ("VOLUMEN XII", "BABILONIA", "BABYLON", "APOCALIPSIS 18 · SÓTANO TALCA 2020 · TOMÉ 1928 · SHETLAND 1982", "616 / 666 / 888", "DON HÉCTOR · CARRO 6"),
        "SVG_VOL_13.svg": ("VOLUMEN XIII", "KÉNOSIS INVERSA", "INVERSE KENOSIS", "RUACH 214 · TOALLA MY MELODY (DMR) · RECIBO HERNÁN · 8 PUNTOS", "רוח = 214", "CORTA-CARTÓN · 04:17"),
        "SVG_VOL_14.svg": ("VOLUMEN XIV", "OSARIO", "OSSUARY", "GIV'AT HA-MIVTAR 11.5 cm · 1QISA^A · COPIA CARBÓN 4→3 SILLAS", "11.5 cm // CARPO", "STG 2:26 · ESTANTE 7"),
        "SVG_VOL_15.svg": ("VOLUMEN XV", "VIGILIA", "VIGIL", "CUATRO ESPEJOS · QUINTA SILLA LIBRE · 05:20 COLÍN", "A · B · C · D", "ΧΑΝΣ 851 · GRAVA REAL"),
    }
    outputs = {
        "banner_oscilloscope.svg": build_banner_svg(),
        "architecture_stack.svg": build_architecture_svg(),
        "metrics_forge.svg": build_metrics_svg(),
        "plate_a_maule.svg": build_plate_a_maule(),
        "plate_b_golgotha.svg": build_plate_b_golgotha(),
        "plate_c_curtain.svg": build_plate_c_curtain(),
        "plate_d_chairs.svg": build_plate_d_chairs(),
    }
    for svg_name, args in vol_specs.items():
        outputs[svg_name] = build_vol_header_svg(*args)
    for filename, content in outputs.items():
        ET.fromstring(content)
        out_path = ASSETS_DIR / filename
        out_path.write_text(content, encoding="utf-8")
        print(f"[OK] Generated & validated {out_path} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
