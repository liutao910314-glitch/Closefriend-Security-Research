<div align="center">

![Closefriend-Security-Research Banner](diagrams/banner.svg)

[简体中文 (README.md)](README.md) | **English Edition** | [Offline Visual Dashboard (dashboard/index.html)](dashboard/index.html)

</div>

---

> ### ⚠️ MANDATORY LEGAL & NON-COMMERCIAL NOTICE
>
> **ANTI-FRAUD SECURITY RESEARCH · FOR EDUCATION AND DEFENSE ONLY · NON-COMMERCIAL USE ONLY**
>
> **禁止商业使用 · 禁止诈骗及非法用途 · 仅供非商业性研究、教育与防御**
>
> This public repository strictly excludes raw malicious APK binaries, complete decompiled source code, reusable data-harvesting modules, and live callable server templates. All network indicators are defanged.

---

## 1. Project Background & Purpose

**Closefriend-Security-Research** is a non-commercial, public-interest anti-fraud research project initiated by **Steven**.

During an anti-fraud investigation, a suspected fraudulent Android package named `Closefriend` was obtained without ever being installed on a personal mobile device. Through strictly **read-only, offline, non-executing static analysis**, this project documents the sample's architecture, permission abuse, privacy exfiltration chains, fraud workflow, and defensive detection rules so that developers, security researchers, and everyday users can recognize and defend against extortion-oriented scam apps.

---

## 2. Sample Summary & Risk Assessment

| Field | Verified Offline Static Value |
| :--- | :--- |
| **Overall Risk Level** | **🔴 CRITICAL (极高风险)** — Verified exfiltration chains for contacts, exact GPS, and batch gallery photos |
| App Name / Package | `Closefriend` / `uni.UNI528BD0E.com` |
| Version / SDK | `v1.1.0` (`versionCode: 110`), `minSdk 21` / `targetSdk 35` |
| Framework | DCloud Uni-app (Vue + 5+ Runtime / Weex, AppID `__UNI__528BD0E`) |
| Original Sample Size | `35,859,453` bytes (~`34.20 MB`; binary NOT included in this repo) |
| **SHA-256 Hash** | `E75464FD3F272EEEB5742CB2D15AF1E96E6E48B4D08EAB056019E936883D68AA` |
| Signing Certificate | Self-signed placeholder template `CN=yourcomname, OU=IT, O=yourcomname, C=CN` (2026-03-16 to 2126-02-20) |
| Defanged Suspicious Domain | `hxxps[:]//yinghai168[.]buzz` (API path family `/api/Anlei/`) |

---

## 3. Key Evidence-Backed Findings

1. **Zero Legitimate Social Functionality**: The entire Uni-app contains only 3 pages — all fake "phone number + 6-digit ID code" registration screens. Clicking `Register` starts a **120-second decoy countdown** ending on **`System maintaining...`** to keep the app open while background exfiltration completes.
2. **Four Confirmed Privacy Exfiltration Chains**:
   - **Phone, 6-Digit Scammer Code & Device Model** (`plus.device.vendor + model`) → `POST .../api/Anlei/register` (returns victim `userId`);
   - **Complete Phone Contacts** (`plus.contacts.getAddressBook`) → `POST .../api/Anlei/subList` with infinite recursive retry on failure;
   - **Precise WGS84 GPS Coordinates** (`uni.getLocation`) → `POST .../api/Anlei/subAddress` with infinite recursive retry on failure;
   - **Batch Gallery Photos (up to 301 images)**: Uses Native.js reflection (`android.provider.MediaStore`) to silently query `MediaStore.Images.Media.EXTERNAL_CONTENT_URI`, compresses images (falling back to original files on compression failure), and uploads via `uni.uploadFile` (`timeout: 600,000 ms`) to `POST .../api/AnLei/uploadImg2`.
3. **Coercive Social-Engineering Permission Loop**: Displays an Indonesian pretext dialog claiming contacts permission is required to *"filter and block relatives, friends, and colleagues"* — a classic sextortion/blackmail trojan lure. Denying triggers an infinite re-prompt loop and redirects to Android Application Details Settings.
4. **Disabled TLS Validation & Plaintext Transport**: `classes2.dex` contains `uni.UNI528BD0E.com.CustomTrustMgr` with empty `checkServerTrusted`/`checkClientTrusted` bytecode (`0e00` `return-void`), alongside `android:usesCleartextTraffic="true"` and zero application-layer encryption.
5. **Explicit Static Analysis Boundaries (No Speculation)**:
   - No SMS reading, call log reading, accessibility hijacking, screen recording, or boot auto-start logic was found in the application business layer.
   - Residual video-harvesting and screenshot-deletion methods in secondary template pages depend on `KJ-Photos`, which is **absent** from this Android APK.
   - An encrypted 71.5 KB DEX (`assets/39285EFA.dex`) loaded by `lib39285EFA.so` matches DCloud cloud-build runtime protection; because offline static analysis does not execute or decrypt it dynamically, its decrypted bytecode is explicitly marked **unconfirmed by static analysis**.

---

## 4. Visual Architecture & Privacy Leakage Flow

### Layered Architecture
![Closefriend Layered Architecture](diagrams/architecture.svg)

### Privacy Exfiltration Data Flow
![Closefriend Privacy Data Flow](diagrams/data-flow.svg)

See also [`diagrams/module-graph.svg`](diagrams/module-graph.svg) and the fully offline interactive HTML dashboard at [`dashboard/index.html`](dashboard/index.html).

---

## 5. User Protection Guidelines

1. **Never sideload APKs** sent via chat apps, QR codes, or short links by strangers.
2. **Treat "6-digit invite codes / room IDs"** on unknown dating APKs as an immediate fraud red flag.
3. **Never grant Contacts permission** to apps claiming to "block acquaintances/colleagues" — this is the signature pretext of extortion trojans.
4. **Uninstall immediately** if an app forces an endless permission loop or shows "System maintaining..." right after registration.
5. **Do not pay extortionists**: If compromised, disconnect from the network immediately, revoke permissions, uninstall the app, preserve evidence, and report to local law enforcement.

---

## 6. Licensing, Disclaimer & Responsible Contributions

- **Dual Non-Commercial License** (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)):
  - Documentation, diagrams, reports, and visual dashboard: **CC BY-NC-SA 4.0**.
  - Original defensive analysis scripts and detection rules (`detection/`): **Non-Commercial Defensive Source-Available License (NC-DSAL 1.0)**.
  - Strictly prohibits commercial use, resale, paid products/services, commercial software development, fraud, extortion, unauthorized PII harvesting, malware development, and unauthorized surveillance.
  - Note: Legal licenses define enforceable rights and restrictions but cannot technically prevent unauthorized misuse.
- **Disclaimer**: See [`DISCLAIMER.md`](DISCLAIMER.md).
- **Responsible Contributions**: See [`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md), and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
- **Project Initiator**: **Steven**.
