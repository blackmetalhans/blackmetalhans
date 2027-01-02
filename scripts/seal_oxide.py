#!/usr/bin/env python3
"""
seal_oxide.py — Generates assets/core/oxide.bin using AES-256-GCM + PBKDF2-HMAC-SHA256.
Reads the plaintext epilogue from an external temporary file (deleted after sealing)
and the 4-part analytical passphrase from stdin or environment variable OXIDE_KEY,
so neither the passphrase nor the plaintext epilogue ever exists in this repository.

Binary layout of assets/core/oxide.bin:
  [0..4)   magic b"OXD1"
  [4..8)   uint32 big-endian PBKDF2 iterations (210000)
  [8..24)  16-byte salt
  [24..36) 12-byte AES-GCM IV/nonce
  [36..)   ciphertext || 16-byte GCM auth tag
"""
from __future__ import annotations

import argparse
import hashlib
import os
import struct
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

REPO = Path(__file__).resolve().parent.parent
OUT_BIN = REPO / "assets" / "core" / "oxide.bin"

ITERATIONS = 210_000
SALT = hashlib.sha256(b"blackmetalhans:oxide:v13:L8:P115:17072000").digest()[:16]
NONCE = hashlib.sha256(b"blackmetalhans:oxide:v13:nonce:888-851").digest()[:12]
AAD = b"OXD1|127.0.0.1:8765|V12"


def main() -> int:
    ap = argparse.ArgumentParser(description="Seal plaintext epilogue into assets/core/oxide.bin.")
    ap.add_argument("--infile", required=True, help="Path to temporary plaintext epilogue file")
    ap.add_argument("--verify-only", action="store_true", help="Only decrypt and verify existing oxide.bin")
    ap.add_argument("--delete-infile", action="store_true", help="Delete infile after successful seal")
    args = ap.parse_args()

    passphrase = os.environ.get("OXIDE_KEY", "").strip()
    if not passphrase:
        print("[ERR] Set OXIDE_KEY environment variable before sealing.", file=sys.stderr)
        return 2

    if args.verify_only:
        blob = OUT_BIN.read_bytes()
        assert blob[:4] == b"OXD1"
        iters = struct.unpack(">I", blob[4:8])[0]
        salt, nonce, ct = blob[8:24], blob[24:36], blob[36:]
        key = hashlib.pbkdf2_hmac("sha256", passphrase.encode("utf-8"), salt, iters, dklen=32)
        pt = AESGCM(key).decrypt(nonce, ct, AAD).decode("utf-8")
        print(f"[OK] Verified {OUT_BIN} ({len(blob)} bytes, {len(pt.split())} words, em_dashes={pt.count('—')})")
        return 0

    src = Path(args.infile)
    plaintext = src.read_text(encoding="utf-8").strip()
    if "—" in plaintext:
        print("[ERR] Plaintext contains forbidden em-dash (—).", file=sys.stderr)
        return 3

    key = hashlib.pbkdf2_hmac("sha256", passphrase.encode("utf-8"), SALT, ITERATIONS, dklen=32)
    ct = AESGCM(key).encrypt(NONCE, plaintext.encode("utf-8"), AAD)

    OUT_BIN.parent.mkdir(parents=True, exist_ok=True)
    blob = b"OXD1" + struct.pack(">I", ITERATIONS) + SALT + NONCE + ct
    OUT_BIN.write_bytes(blob)

    # Round-trip decrypt verification
    pt_check = AESGCM(key).decrypt(NONCE, ct, AAD).decode("utf-8")
    assert pt_check == plaintext
    print(f"[OK] Sealed {OUT_BIN} ({len(blob)} bytes, PBKDF2={ITERATIONS}, words={len(pt_check.split())}, em_dashes=0)")

    if args.delete_infile and src.exists():
        src.unlink()
        print(f"[OK] Deleted temporary plaintext file {src}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
