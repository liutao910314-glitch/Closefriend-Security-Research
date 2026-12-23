#!/usr/bin/env python3
"""
Closefriend-Security-Research — Read-Only Offline APK Static Risk Auditor

Author:  Steven (Closefriend-Security-Research)
License: Non-Commercial Defensive Source-Available License (NC-DSAL 1.0)
         See LICENSE in repository root. Strictly for non-commercial security
         research, education, and defensive triage. Commercial or malicious use
         is strictly prohibited.

Safety Guarantees:
- 100% read-only & offline (never executes APK code, never modifies the APK,
  never performs DNS lookups or network requests).
- Uses Python standard library only.
- Automatically defangs any URLs/domains emitted in output.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import struct
import sys
import zipfile
from typing import Any


HIGH_RISK_PERMISSIONS = {
    "android.permission.READ_CONTACTS",
    "android.permission.WRITE_CONTACTS",
    "android.permission.READ_EXTERNAL_STORAGE",
    "android.permission.WRITE_EXTERNAL_STORAGE",
    "android.permission.READ_MEDIA_IMAGES",
    "android.permission.READ_MEDIA_VIDEO",
    "android.permission.ACCESS_FINE_LOCATION",
    "android.permission.ACCESS_COARSE_LOCATION",
    "android.permission.READ_SMS",
    "android.permission.RECEIVE_SMS",
    "android.permission.READ_CALL_LOG",
    "android.permission.CAMERA",
    "android.permission.RECORD_AUDIO",
    "android.permission.REQUEST_INSTALL_PACKAGES",
    "android.permission.INSTALL_PACKAGES",
    "android.permission.RECEIVE_BOOT_COMPLETED",
    "android.permission.BIND_ACCESSIBILITY_SERVICE",
}

SUSPICIOUS_JS_PATTERNS = {
    "contacts_read": r"plus\.contacts\.getAddressBook",
    "mediastore_reflection": r"android\.provider\.MediaStore",
    "external_content_uri": r"EXTERNAL_CONTENT_URI",
    "gps_location": r"uni\.getLocation|plus\.geolocation\.getCurrentPosition",
    "batch_upload": r"uni\.uploadFile",
    "force_settings_redirect": r"ACTION_APPLICATION_DETAILS_SETTINGS",
    "anlei_api_pattern": r"/api/An[lL]ei/",
    "decoy_maintaining_screen": r"System maintaining\.\.\.|系统维护中",
    "contacts_lure_pretext": r"Filter dan blokir kerabat|屏蔽.{0,6}(亲友|熟人|同事)",
}


def defang_url(url: str) -> str:
    """Defang URLs/domains so reports never contain clickable live links."""
    s = re.sub(r"^https://", "hxxps[:]//", url, flags=re.IGNORECASE)
    s = re.sub(r"^http://", "hxxp[:]//", s, flags=re.IGNORECASE)
    return s.replace(".", "[.]")


def shannon_entropy(data: bytes) -> float:
    if not data:
        return 0.0
    freq = [0] * 256
    for b in data:
        freq[b] += 1
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in freq if c)


def compute_hashes(path: str) -> dict[str, Any]:
    sha256 = hashlib.sha256()
    sha1 = hashlib.sha1()
    md5 = hashlib.md5()
    total = 0
    with open(path, "rb") as f:
        while chunk := f.read(1024 * 1024):
            total += len(chunk)
            sha256.update(chunk)
            sha1.update(chunk)
            md5.update(chunk)
    return {
        "file_size_bytes": total,
        "sha256": sha256.hexdigest().upper(),
        "sha1": sha1.hexdigest().upper(),
        "md5": md5.hexdigest().upper(),
    }


def extract_axml_strings(data: bytes) -> list[str]:
    """Extract the UTF-8/UTF-16LE string pool from binary AndroidManifest.xml."""
    if len(data) < 16:
        return []
    _, hsize, total_size = struct.unpack_from("<HHI", data, 0)
    pos = hsize
    while pos + 8 <= min(total_size, len(data)):
        ct, _, cs = struct.unpack_from("<HHI", data, pos)
        if cs == 0:
            break
        if ct == 0x0001:  # RES_STRING_POOL_TYPE
            str_cnt, _, flags, str_start, _ = struct.unpack_from("<IIIII", data, pos + 8)
            is_utf8 = bool(flags & (1 << 8))
            offsets = struct.unpack_from(f"<{str_cnt}I", data, pos + 28)
            base_s = pos + str_start
            out = []
            for o in offsets:
                p = base_s + o
                if p >= len(data):
                    continue
                if is_utf8:
                    b = data[p]
                    p += 1
                    if b & 0x80:
                        p += 1
                    b = data[p]
                    p += 1
                    if b & 0x80:
                        b2 = data[p]
                        p += 1
                        slen = ((b & 0x7F) << 8) | b2
                    else:
                        slen = b
                    out.append(data[p : p + slen].decode("utf-8", errors="replace"))
                else:
                    v = struct.unpack_from("<H", data, p)[0]
                    p += 2
                    if v & 0x8000:
                        v2 = struct.unpack_from("<H", data, p)[0]
                        p += 2
                        slen = ((v & 0x7FFF) << 16) | v2
                    else:
                        slen = v
                    out.append(data[p : p + slen * 2].decode("utf-16le", errors="replace"))
            return out
        pos += cs
    return []


def audit_apk(apk_path: str) -> dict[str, Any]:
    if not os.path.isfile(apk_path):
        raise FileNotFoundError(f"APK file not found: {apk_path}")

    report: dict[str, Any] = {
        "tool": "Closefriend-Security-Research Static APK Auditor (Read-Only Offline)",
        "hashes": compute_hashes(apk_path),
        "framework_detected": "Unknown",
        "permissions_found": [],
        "high_risk_permissions": [],
        "uniapp_js_indicators": {},
        "defanged_urls_in_js": [],
        "encrypted_dex_assets": [],
        "suspicious_dex_markers": [],
        "risk_score_hint": "LOW",
    }

    with zipfile.ZipFile(apk_path, "r") as zf:
        names = zf.namelist()
        report["entry_count"] = len(names)

        # Framework detection
        if any("assets/apps/__UNI__" in n for n in names):
            report["framework_detected"] = "DCloud Uni-app (5+ Runtime / Weex)"
        elif any(n.startswith("assets/flutter_assets/") for n in names):
            report["framework_detected"] = "Flutter"
        elif any(n.endswith("index.android.bundle") for n in names):
            report["framework_detected"] = "React Native"
        else:
            report["framework_detected"] = "Native Android / Other"

        # AndroidManifest.xml string pool permissions
        if "AndroidManifest.xml" in names:
            manifest_strs = extract_axml_strings(zf.read("AndroidManifest.xml"))
            perms = sorted(set(s for s in manifest_strs if ".permission." in s))
            report["permissions_found"] = perms
            report["high_risk_permissions"] = [p for p in perms if p in HIGH_RISK_PERMISSIONS]

        # Inspect Uni-app business JS bundles
        js_hits: dict[str, int] = {}
        found_urls: set[str] = set()
        for n in names:
            if n.startswith("assets/apps/") and n.endswith(("app-service.js", "app-view.js", "app-config-service.js")):
                content = zf.read(n).decode("utf-8", errors="replace")
                for label, pat in SUSPICIOUS_JS_PATTERNS.items():
                    cnt = len(re.findall(pat, content))
                    if cnt:
                        js_hits[label] = js_hits.get(label, 0) + cnt
                for u in re.findall(r"https?://[^\s\"'<>]{4,200}", content):
                    if not any(ok in u for ok in ("feross.org", "github.com/facebook/regenerator")):
                        found_urls.add(defang_url(u))
        report["uniapp_js_indicators"] = js_hits
        report["defanged_urls_in_js"] = sorted(found_urls)

        # Check encrypted DEX files in assets/
        for n in names:
            if n.startswith("assets/") and n.endswith(".dex"):
                raw = zf.read(n)
                is_plain = raw[:4] == b"dex\n"
                if not is_plain:
                    report["encrypted_dex_assets"].append({
                        "path": n,
                        "size_bytes": len(raw),
                        "entropy": round(shannon_entropy(raw), 4),
                        "note": "Non-standard DEX header (encrypted/packed; static analysis cannot confirm internals)",
                    })

        # Quick DEX check for CustomTrustMgr / jdog packer strings
        markers: set[str] = set()
        for n in names:
            if n.startswith("classes") and n.endswith(".dex"):
                raw = zf.read(n)
                for m in (b"CustomTrustMgr", b"stub_liu_0_dex_so:39285EFA"):
                    if m in raw:
                        markers.add(f"{n}: {m.decode('ascii')}")
        report["suspicious_dex_markers"] = sorted(markers)

    # Heuristic risk summary (strictly informational)
    crit_combo = (
        "contacts_read" in report["uniapp_js_indicators"]
        and ("mediastore_reflection" in report["uniapp_js_indicators"] or "gps_location" in report["uniapp_js_indicators"])
        and "batch_upload" in report["uniapp_js_indicators"]
    )
    if crit_combo or "anlei_api_pattern" in report["uniapp_js_indicators"]:
        report["risk_score_hint"] = "CRITICAL (High-confidence privacy harvesting / fraud pattern)"
    elif len(report["high_risk_permissions"]) >= 5:
        report["risk_score_hint"] = "HIGH (Excessive sensitive permission surface)"
    elif len(report["high_risk_permissions"]) >= 2:
        report["risk_score_hint"] = "MEDIUM"

    return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only offline APK static risk auditor (NC-DSAL 1.0, non-commercial defensive use only)."
    )
    parser.add_argument("apk_path", help="Path to local APK file (opened strictly read-only)")
    parser.add_argument("--json-out", help="Optional path to save JSON audit summary")
    args = parser.parse_args()

    result = audit_apk(args.apk_path)
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            f.write(rendered + "\n")
        print(f"Audit summary written to {args.json_out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
