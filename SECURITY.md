# Security Policy / 安全与负责任披露政策

## 1. Research Safety Standards / 本项目安全红线
This repository strictly enforces the following defensive boundaries:
- **Read-Only & Offline**: No sample installation, execution, dynamic exploitation, or live C2 probing/scanning.
- **No Weaponization**: Never commit raw APK binaries, complete decompiled malware source, reusable privacy-harvesting code, or live request templates.
- **Strict Defanging**: All suspicious URLs, domains, and IPs must be defanged (e.g., `hxxps[:]//example[.]tld`).
- **Zero PII Exposure**: Never upload victim phone numbers, personal contacts, photos, coordinates, credentials, API keys, or local machine user paths.

## 2. Reporting Sensitive Issues / 安全问题与敏感信息反馈
If you discover:
- Any inadvertently exposed personal identifiable information (PII), credentials, or active/un-defanged malicious URLs in this repository;
- A vulnerability or bug in our defensive static auditing scripts (`detection/`);
- Related anti-fraud indicators or variant hashes that should be reviewed safely;

Please **do NOT post sensitive PII or raw malware files in public Issues**. Instead:
1. Open a private GitHub Security Advisory (if enabled on the repository), or
2. Open a minimal issue titled `[Security Review Request]` without sensitive data so maintainers can coordinate safe handling.

## 3. Supported Scope / 维护范围
- Defensive analysis documentation and indicator accuracy (`docs/`, `evidence/`, `reports/`, `dashboard/`)
- Defensive static scanner and YARA rules (`detection/`)
