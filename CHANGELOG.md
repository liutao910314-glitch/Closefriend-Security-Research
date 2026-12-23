# Changelog / 版本更新记录

All notable releases of **Closefriend-Security-Research** are documented in this file.

## [v1.0.0] - 2026-12-23

### Added
- **Bilingual Project Portal**: Published `README.md` (Chinese + English highlights) and `README_EN.md` (Full English edition).
- **Non-Commercial Dual Licensing & Governance**: Added `LICENSE` (CC BY-NC-SA 4.0 + NC-DSAL 1.0), `NOTICE`, `DISCLAIMER.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and strict `.gitignore`.
- **Static Audit Documentation (`docs/`)**: Complete offline static analysis covering architecture, permissions (28 unique / 33 total declarations), 20-item privacy & malicious behavior audit, network data-flow analysis, fraud pattern evaluation, and user prevention/removal guide.
- **Sanitized Evidence & Defanged Indicators (`evidence/`)**: Verified SHA-256/SHA-1/MD5 file hashes, X.509 certificate fingerprints, heavily sanitized non-runnable code evidence excerpts, and defanged IOC list.
- **Visual SVG Diagrams (`diagrams/`)**: Standalone architecture diagram, module call graph, and privacy exfiltration flow diagram.
- **Defensive Detection & Tooling (`detection/`)**: Original read-only offline APK static auditor (`static_apk_auditor.py`), YARA detection rule (`closefriend_anlei_fraud.yar`), and structured IOC JSON (`iocs.json`).
- **Comprehensive Research Report & Offline Dashboard (`reports/`, `dashboard/`)**: Formal static audit methodology/report and zero-external-dependency interactive HTML security dashboard (`dashboard/index.html`).
