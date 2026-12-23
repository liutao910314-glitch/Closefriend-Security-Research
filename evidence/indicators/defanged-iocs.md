# 去活化威胁指标清单（Defanged Indicators of Compromise）

> **安全警示**：以下所有网络指标均经过去活化（Defanged）处理，仅供蓝队防御封堵、威胁情报比对与反诈骗核查使用。**请勿在未获授权的环境下直接访问或探测可疑域名。**

## 一、去活化网络指标

| 类型 | 去活化指标 | 证据位置 | 说明 |
| :--- | :--- | :--- | :--- |
| 可疑主域名 | `yinghai168[.]buzz` | `app-service.js` 模块 `9633` | 硬编码数据接收根域 |
| 去活化基地址 | `hxxps[:]//yinghai168[.]buzz/` | `app-service.js` 模块 `9633` | 所有外传请求基础 URL |
| 路径家族特征 | `/api/Anlei/` 与 `/api/AnLei/` | `app-service.js` 模块 `9633`/`d103`/`9211`/`cdad` | 典型“暗雷（Anlei）”涉诈后端路径命名模式 |
| 独立业务 IP | 无 | 全量 JS 与 DEX 扫描 | 样本未硬编码业务公网 IP |

## 二、应用与签名特征指标

| 类型 | 指标值 | 说明 |
| :--- | :--- | :--- |
| Android 包名 | `uni.UNI528BD0E.com` | `AndroidManifest.xml` |
| Uni-app AppID | `__UNI__528BD0E` | `manifest.json` / `dcloud_control.xml` |
| 应用显示名 | `Closefriend` | `resources.arsc` / `manifest.json` |
| 证书主体（DN） | `CN=yourcomname, OU=IT, O=yourcomname, C=CN` | 占位自签名模板 |
| 证书 SHA-256 | `5B:06:F3:D7:AE:4E:A6:8D:FF:19:9F:47:37:71:75:31:F0:4C:22:91:0A:60:E5:84:59:A1:64:EE:F5:F4:13:D9` | `META-INF/CERT.RSA` |
| 空 SSL 信任类 | `uni.UNI528BD0E.com.CustomTrustMgr` | `classes2.dex`（`checkServerTrusted` = `0e00` `return-void`） |
| 加密运行时文件 | `assets/39285EFA.dex` + `lib/*/lib39285EFA.so` | 71,500 B 加密 DEX（熵值 `6.2782`，静态无法确认内部明文） |
| 社工诱骗特征词 | `Filter dan blokir kerabat, teman, kolega` | 谎称申请通讯录用于“过滤屏蔽亲友同事” |
