# Security, Privacy & Asset Integrity Policy

## 1. Zero-Copyrighted-Assets Rule

No copyrighted game assets, ROMs, encrypted archives, proprietary audio stems, or third-party binaries are stored in or distributed from this account's public repositories.

- Tooling, overlays, debug scripts, and analysis utilities (including `termina-mobile-admin-suite` and `DoomForge-AI`) operate strictly on **bring-your-own-assets** (BYOA) or clean-room runtime hooks.
- If any file is ever believed to infringe copyright or include unintended proprietary material, open a GitHub Issue for immediate review and removal.

## 2. Local-First Sovereignty & Privacy

- Services referenced in this repository (`127.0.0.1:8765`, SQLite `WAL + FTS5`) run **exclusively on localhost** with zero cloud telemetry, zero tracking cookies, and zero external analytics scripts.
- Web pages served via GitHub Pages (`index.html`, `888.html`, `404.html`) execute 100% client-side in your browser tab. No user input entered into interactive terminals (`psephizo`, `calc`, `xor`, `hex`) is transmitted or logged.
- Public repositories deliberately exclude personal identifiers, private correspondence, credentials, tokens, and local filesystem paths.

## 3. Reporting Vulnerabilities or Issues

To report a security issue, broken link, privacy concern, or accidental asset exposure, please open an issue in the relevant repository under [`github.com/blackmetalhans`](https://github.com/blackmetalhans), or use GitHub's private vulnerability reporting when enabled on the repository.
