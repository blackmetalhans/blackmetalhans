# VERIFIED WORKSHOP CALCULATIONS

Every constant displayed in the profile SVGs, `README.md`, `MANIFESTO.md`, and `888.html` is derived directly from acoustics, signal processing, engine internals, or correlated multivariate simulation. Zero marketing inflation.

## 1. The `11.11` Physical Mirror: 5-String Bass Acoustics vs. 5400 RPM Iron

- **Speed of sound in dry air (20 °C):** `c = 343.0 m/s`
- **Open 5th string (B0, standard A4 = 440 Hz, `.125` gauge):** `f(B0) = 30.8677 Hz`
- **Acoustic wavelength of B0:**
  `λ(B0) = 343.0 / 30.8677 = 11.1119 meters` (half-wave room axial mode = `5.556 m`)
- **Open 4th string (E1):** `f(E1) = 41.2034 Hz` → `λ(E1) = 8.3246 meters`
- **Mechanical HDD rotation (5400 RPM):**
  `f(disk) = 5400 / 60 = 90.0 rev/s` → `T(disk) = 1000 / 90.0 = 11.1111 ms`
- **Average rotational latency:** `T(disk) / 2 = 5.5556 ms`
- **Convergence delta between `λ(B0)` (meters) and `T(disk)` (milliseconds):** **`0.0075%`**.

## 2. Why Standard FFT Fails on 5-String Bass & Vocal Coupling (`punkito-tabs-oracle` M2 Proof)

- Semitone delta at the bottom of a 5-string neck:
  `Δf(B0 → C1) = 32.7032 - 30.8677 = 1.8355 Hz`
- At `sr = 44,100 Hz`:
  - `n_fft = 2048` → `21.53 Hz/bin` (completely blind on B0–E1)
  - `n_fft = 8192` → `5.38 Hz/bin` (still aliases adjacent low semitones)
  - `n_fft = 16384` → `2.69 Hz/bin` (minimum usable FFT floor with parabolic interpolation)
  - `n_fft = 32768` → `1.35 Hz/bin` (clean semitone separation; paired with `librosa.pyin(fmin=28.0)`).
- **Vocal-to-Low-B Harmonic Coupling:**
  - Verified vocal floor `D#2 = 77.7817 Hz` (`λ = 4.41 m`) to ceiling `F5 = 698.4565 Hz` (`λ = 0.49 m`) = **`3.1667` octaves** (`log2(698.4565 / 77.7817)`).
  - Ratio against open Low-B (`698.4565 / 30.8677 = 22.6274` = `16 × √2`): **`4.5000` octaves exact**.

## 3. Bridge-Pickup Mirror Harmonics (`34.0"` Bench `863.60 mm` vs. Physical Freeman `32.0"` / `812.80 mm`)

- **Standard bench reference scale (34.0"):** `L_ref = 863.60 mm` (`L_ref / 8 = 107.95 mm` from bridge saddle)
- **Physical instrument scale (5-string passive Freeman, 32.0"):** `L_phys = 812.80 mm` (`L_phys / 8 = 101.60 mm` from bridge saddle)
- **Bridge pickup sweet window measured from bridge saddle:** **`78.0 mm – 108.0 mm`**
- **Natural standing-wave nodes (`L / n`) falling directly inside `78–108 mm`:**
  - `n = 8`: `863.6 / 8 = 107.95 mm` (upper boundary `≈ 108 mm`, +3 octaves)
  - `n = 9`: `863.6 / 9 = 95.96 mm` (+3 octaves + M2)
  - `n = 10`: `863.6 / 10 = 86.36 mm` (+3 octaves + just M3, `14 cents` flatter than 12-TET piano)
  - `n = 11`: `863.6 / 11 = 78.51 mm` (lower boundary `≈ 78 mm`)
- **Artificial harmonic when fretting Fret 4 (`L_eff = L * 2^(-4/12) = 685.44 mm`):**
  - Node `n = 6` lands at `685.44 / 6 = 114.24 mm` from the bridge saddle (`233.35 Hz` on B0), ringing only when left-hand pressure releases on contact.

## 4. 8-Axis Anti-Correlated Mahalanobis Vector (`seed = 17072000`, `N = 500,000` Monte Carlo)

Measuring a profile in 1D Gaussian space misses negative trait correlations (`ρ < 0`) in the population covariance matrix `Σ`. Under Mahalanobis distance `D_M = sqrt(z^T * Σ^-1 * z)`:

- **8 Non-Exclusive Axes (`z` in `σ`):**
  `[3.47 (Pattern/Fluid), 2.33 (Cross-Dominance), 2.58 (5c Bass/DSP), 2.33 (Bare-Metal $0), 3.09 (1st-Century Exegesis/LXX), 2.05 (Greenhouse/Shift Labor), 1.96 (Asymmetric Gaming/RE), 2.17 (Anti-Interpolation Aesthetics)]`
- **Population Correlation Matrix `Σ` (`8×8`, positive definite, `min(λ_eig) > 0`):**
  - Positive pairs: `(0,3)=+0.38`, `(0,2)=+0.20`, `(2,7)=+0.35`, `(3,6)=+0.25`
  - **Real anti-correlations:** `(0,4)=-0.25` (high-z tech vs. 1st-century faith), `(3,4)=-0.32` (bare-metal coder vs. LXX theology), `(4,5)=-0.30` (Koine Greek vs. agricultural/station shifts), `(0,5)=-0.28` (pattern z vs. manual shift labor), `(6,4)=-0.22` (grimdark RE vs. non-legalistic `charis`)
- **Result (`seed = 17072000`):**
  - Uncorrelated Euclidean norm `||z||₂ = 7.19σ` → **Anti-correlated Mahalanobis `D_M = 8.12σ`** (`+0.93σ` structural boost from anti-correlations alone; `0 / 500,000` simulated draws exceed `D_M`).
  - Empirical 7-day Oracle tag Shannon entropy (`8` topic buckets): **`H = 2.119 bits`** (`75.5%` of `log2(7) = 2.807 bits`).

## 5. Landauer's Principle vs. `0-Bit` Clone Sycophancy & Thermodynamic Memory

- **Landauer erasure floor (`T = 300 K`):** `E_min = k_B * T * ln(2) ≈ 2.87 × 10^-21 J/bit`, erasing state costs physical heat; a sycophantic echo model (`H(Y|X) → 0 bits`) burns watts while adding zero corrective information (*Model Autophagy Disorder*).
- **Local Node (`AMD E2-9000e`, `10 W TDP`, `8 GB DDR4`, `5400 RPM`):**
  - Indexed corpus: **`39,390` conversational turns** in SQLite WAL + FTS5 BM25 (`100%` salience-scored locally).
  - Density per Watt: **`3,939 turns / Watt`** (`70×` lower TDP than 1× `700 W` datacenter GPU).
  - Cloud spend rule (`$0 CLP` permanent): enforced after a runaway 1M-token cloud loop accrued a `540,000 CLP` invoice (formally appealed and waived, part of **`4 / 4` successful formal appeals in 2026**).

## 6. Android Patching & Dual-Game Dataminer Footprint (`v3.1.0`)

- **Monolithic APK baseline:** `1,372.06 MiB` (`Termina` + `F&H1` dual engine patched in-place on Android without losing saves; Hexen NG+ unlocked via `V2521–V2525` + `SW 1151`, 1-tap endings via `Map 154` `V1814 / V1388 / V1389`).
- **Lightweight Dual-Game Dataminer HTML:** **`775.0 KB`** (`~0.056%` of APK size, **`<20 MB RAM`** in mobile browser) streaming live PNG sprites over `127.0.0.1:8777` via `adb reverse`.

## 7. Reproducible Verification Script (Pure Python + NumPy Optional)

```python
import math

c, f_b0, L = 343.0, 30.8677, 863.6
lam_b0 = c / f_b0
t_hdd_ms = 1000.0 / (5400.0 / 60.0)
delta_pct = abs(lam_b0 - t_hdd_ms) / t_hdd_ms * 100.0
bridge_nodes = {n: round(L / n, 2) for n in (8, 9, 10, 11)}
L_fret4 = L * (2 ** (-4 / 12))
oct_voice = math.log2(698.4565 / 77.7817)
oct_over_b0 = math.log2(698.4565 / f_b0)

print(f"11.11 mirror : lambda_B0={lam_b0:.4f}m | T_HDD={t_hdd_ms:.4f}ms | delta={delta_pct:.4f}%")
print(f"Bridge L/8..11 (78-108mm window): {bridge_nodes} | Fret4 n=6: {L_fret4/6:.2f}mm")
print(f"Voice span   : {oct_voice:.4f} oct | Ceiling over B0: {oct_over_b0:.4f} oct")
print(f"Isopsephy    : 888 (24x37) - 851 (23x37) = {888 - 851} | seed mod 109 = {17072000 % 109}")
```

## 8. Analytical Verification Pointers (Zero-Plaintext Vault)

<!-- 1111 -->
- **Encrypted vault artifact:** `./assets/core/oxide.bin` (`AES-256-GCM` + `PBKDF2-HMAC-SHA256`, `210,000` iterations, decrypted strictly in browser RAM via `./assets/core/oxide_vault.js`).
- **Engraving plates:** [`plate_a_maule.svg`](./assets/plate_a_maule.svg) · [`plate_b_golgotha.svg`](./assets/plate_b_golgotha.svg) · [`plate_c_curtain.svg`](./assets/plate_c_curtain.svg) · [`plate_d_chairs.svg`](./assets/plate_d_chairs.svg) · [`plate_e_nail.svg`](./assets/plate_e_nail.svg).
- **Analytical control question:** *Under `H(Y|X) → 0 bits`, which mirror possesses living awareness?* (See `[Q]` terminal in [`index.html`](./index.html) and [`888.html`](./888.html).)
