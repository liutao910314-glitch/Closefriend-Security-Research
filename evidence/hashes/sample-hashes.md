# 原始样本与数字签名指纹证据（Hashes & Certificate Fingerprints）

> **样本隔离声明**：本公开仓库**不包含**原始恶意 APK 安装包；原始样本仅在本地独立隔离保存以用于反诈骗证据保全。以下哈希与证书指纹均为离线只读计算结果。

## 一、原始样本文件指纹

| 属性 | 值 |
| :--- | :--- |
| 样本名称（调查获取名） | `Closefriend.apk.1` |
| 文件大小 | `35,859,453` 字节（约 `34.20 MB`） |
| 压缩包条目总数 | `820` |
| **SHA-256** | `E75464FD3F272EEEB5742CB2D15AF1E96E6E48B4D08EAB056019E936883D68AA` |
| **SHA-1** | `713D53A4D16014054CA88C54C682939DA6313A02` |
| **MD5** | `D0003B10B835BB22FBDD8DE7193A231A` |

## 二、APK 签名证书指纹（`META-INF/CERT.RSA`）

| 证书属性 | 值 |
| :--- | :--- |
| 签名方案 | APK Signature Scheme v1 + v2/v3（含 `APK Sig Block 42`） |
| Owner / Issuer | `CN=yourcomname, OU=IT, O=yourcomname, C=CN`（自签名默认占位模板） |
| Serial Number | `483cd60a` |
| 有效期 | `2026-03-16 11:09:53 SGT` 至 `2126-02-20 11:09:53 SGT`（100 年） |
| 签名算法 / 公钥 | `SHA256withRSA` / 2048-bit RSA |
| **Cert SHA-256** | `5B:06:F3:D7:AE:4E:A6:8D:FF:19:9F:47:37:71:75:31:F0:4C:22:91:0A:60:E5:84:59:A1:64:EE:F5:F4:13:D9` |
| **Cert SHA-1** | `CA:57:11:FF:3B:5B:8D:BC:82:1B:FC:25:29:80:D9:7F:F0:E9:D4:9D` |
