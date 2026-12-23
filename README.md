<div align="center">

![Closefriend-Security-Research Banner](diagrams/banner.svg)

**简体中文** | [English Edition (README_EN.md)](README_EN.md) | [离线可视化审计报告 (dashboard/index.html)](dashboard/index.html)

</div>

---

> ### ⚠️ 合规与非商业用途声明 / MANDATORY NOTICE
>
> **ANTI-FRAUD SECURITY RESEARCH · FOR EDUCATION AND DEFENSE ONLY · NON-COMMERCIAL USE ONLY**
>
> **禁止商业使用 · 禁止诈骗及非法用途 · 仅供非商业性研究、教育与防御**
>
> 本仓库严格排除原始恶意 APK、完整反编译源码、可复用窃密代码及可调用恶意接口；所有网络指标均已去活化处理。

---

## 一、项目背景与研究目的

**Closefriend-Security-Research**（Closefriend 诈骗软件结构与隐私安全研究）是由独立安全研究发起人 **Steven** 发起的公益性、非商业化反诈骗安全研究项目。

在反诈骗调查过程中，我们获取到一款名为 `Closefriend` 的疑似涉诈 Android 安装包（未在任何个人手机上安装或运行）。通过对该样本实施全程**只读、离线、非执行的静态逆向分析**，本项目旨在向全球开发者、安全研究人员及普通公众透明公开此类伪装交友类诈骗木马的内部构造、权限滥用手法、隐私外传路径与防御清除方法，提升公众防骗能力并协助防御侧建立检测规则。

---

## 二、样本基本信息与总体风险等级

| 项目 | 离线静态核验值 |
| :--- | :--- |
| **总体风险等级** | **🔴 极高风险（CRITICAL）** — 已证实具备通讯录、精确 GPS 与批量相册图片完整外传链路 |
| 应用名称 / 包名 | `Closefriend` / `uni.UNI528BD0E.com` |
| 版本信息 | `v1.1.0`（`versionCode: 110`），`minSdk 21` / `targetSdk 35` |
| 开发框架 | DCloud Uni-app（Vue + 5+ Runtime / Weex，AppID `__UNI__528BD0E`） |
| 原始文件大小 | `35,859,453` 字节（约 `34.20 MB`，本仓库不含样本本体） |
| **SHA-256 指纹** | `E75464FD3F272EEEB5742CB2D15AF1E96E6E48B4D08EAB056019E936883D68AA` |
| 签名证书特征 | 自签名占位模板 `CN=yourcomname, OU=IT, O=yourcomname, C=CN`（2026-03-16 至 2126-02-20） |
| 去活化可疑域名 | `hxxps[:]//yinghai168[.]buzz`（接口路径家族 `/api/Anlei/`） |

---

## 三、核心安全发现（均具备代码证据）

1. **零真实社交功能，纯伪装拖延壳**：全应用仅有 3 个页面（主入口 `/pages/index/index` 及未路由进入的备用模板页 `/pages/cs/index`、`/pages/dll/index`），无任何聊天、匹配或用户中心功能。提交表单后前台启动 **120 秒虚假倒计时**并最终停在 **`System maintaining...`**（系统维护中），专门用于稳住受害者，为后台批量外传争取时间。
2. **4 类隐私数据确认具备完整采集与外传逻辑**：
   - **身份与设备信息**：受害者手机号 + 诈骗分子提供的 6 位识别码 + 手机厂商型号；
   - **全量手机通讯录**：通过 `plus.contacts.getAddressBook` 遍历全部联系人姓名与电话号码并 JSON 外传（失败无限递归重试）；
   - **WGS84 精确 GPS 坐标**：通过 `uni.getLocation({type: "wgs84"})` 采集经纬度外传（失败无限递归重试）；
   - **最多 301 张相册图片**：通过 Native.js 直接反射调用 Android `MediaStore.Images.Media.EXTERNAL_CONTENT_URI` 绕过前端相册选择器，压缩（失败则直传原图）后以 **600 秒超时** 批量上传。
3. **教科书级“屏蔽熟人”骗权话术与死循环强制授权**：启动即弹出印尼语提示框，谎称索要通讯录权限是为了“过滤并屏蔽亲戚、朋友、同事”；拒绝即陷入死循环弹窗，系统拒绝权限后自动反射拉起 Android 应用设置页强迫授权。
4. **关闭 TLS 证书校验且无业务层加密**：`classes2.dex` 中自定义的 `uni.UNI528BD0E.com.CustomTrustMgr` 将 `checkServerTrusted` 实现为空函数（Dalvik 字节码 `0e00` `return-void`），同时 Manifest 开启 `android:usesCleartextTraffic="true"`。
5. **客观标注静态分析边界（拒绝推测）**：
   - 未发现短信读取、通话记录读取、无障碍劫持、屏幕录制或开机自启动的业务调用链；
   - 备用页含视频遍历及删除最新截屏残余代码，但依赖的 `KJ-Photos` 原生插件**未打包**在本 Android APK 中；
   - 包内存在 71.5 KB 加密 DEX `assets/39285EFA.dex` 及加载库 `lib39285EFA.so`（符合 DCloud 运行时保护特征），因离线非执行原则未动态解密，其明文字节码明确标注为 **“静态分析无法确认”**。

---

## 四、可视化架构图与隐私泄露流程

### 程序分层架构图
![Closefriend Layered Architecture](diagrams/architecture.svg)

### 隐私采集与外传数据流向图
![Closefriend Privacy Data Flow](diagrams/data-flow.svg)

> 更多模块调用关系图请参阅 [`diagrams/module-graph.svg`](diagrams/module-graph.svg) 及交互式离线审计报告 [`dashboard/index.html`](dashboard/index.html)。

---

## 五、研究目录导航

| 目录 / 文件 | 内容说明 |
| :--- | :--- |
| [`docs/architecture/`](docs/architecture/overview.md) | 混合架构、目录结构、页面路由、SO 库与第三方 SDK 拆解 |
| [`docs/permissions/`](docs/permissions/permission-audit.md) | 28 项（33 条）权限声明风险矩阵与实际调用映射 |
| [`docs/privacy-analysis/`](docs/privacy-analysis/20-item-audit.md) | 20 项隐私与恶意行为逐项审计（严格区分 5 级证据状态） |
| [`docs/data-flow/`](docs/data-flow/network-and-dataflow.md) | 去活化网络指标、外传字段类别、用户关联机制与 TLS 缺陷 |
| [`docs/fraud-analysis/`](docs/fraud-analysis/fraud-assessment.md) | 裸聊敲诈/通讯录勒索特征研判与受害者完整风险路径 |
| [`docs/prevention/`](docs/prevention/user-protection-guide.md) | 普通用户识别红旗、防骗要点、安全卸载与应急止损指南 |
| [`evidence/hashes/`](evidence/hashes/sample-hashes.md) | 原始样本 SHA-256 / SHA-1 / MD5 与自签名证书指纹 |
| [`evidence/sanitized-excerpts/`](evidence/sanitized-excerpts/code-evidence.md) | 经严格脱敏、不可执行的逻辑摘要与字节码证据 |
| [`evidence/indicators/`](evidence/indicators/defanged-iocs.md) | 去活化网络与文件指标清单 |
| [`detection/`](detection/README.md) | 原创防御性只读 APK 静态审计脚本、YARA 检测规则与 IOC JSON |
| [`reports/`](reports/audit-report-and-methodology.md) | 完整静态安全审计报告、研究方法论与证据可信度分级说明 |
| [`dashboard/index.html`](dashboard/index.html) | 纯离线可查看的中文可视化安全审计报告（零外部资源加载） |

---

## 六、普通用户防范指南（核心 5 条）

1. **拒绝侧载陌生 APK**：切勿安装网友通过聊天软件、二维码或短链发送的独立 `.apk` 安装包。
2. **警惕“6 位识别码 / 房间号”**：正规交友软件不会要求输入陌生人给的 6 位数字识别码才能注册。
3. **警惕“屏蔽亲友同事”骗权话术**：任何交友/视频软件以此为由索要**通讯录权限**，极高概率为敲诈勒索木马。
4. **遇强制授权立刻卸载**：一旦发现不给通讯录/相册/定位就死循环弹窗或强跳设置页，应立即退出并卸载。
5. **不妥协转账，第一时间报警**：若不慎授权并遭遇通讯录或相册威胁，切勿转账，立即断网卸载、保全证据并拨打 **110 / 96110**。

---

## 七、授权条款、免责声明与安全贡献

- **授权政策（非商业限制性双许可，详见 [`LICENSE`](LICENSE) 与 [`NOTICE`](NOTICE)）**：
  - 文档、原创图表、研究报告及可视化面板采用 **CC BY-NC-SA 4.0**；
  - 自主编写的防御性分析工具与检测规则（`detection/`）采用 **非商业防御性源码可用许可证（NC-DSAL 1.0）**；
  - **明确禁止**：任何商业使用、打包出售、收费产品/服务集成、商业软件开发、诈骗、敲诈勒索、非法获取个人信息、恶意软件开发/改进及未经授权的监控与隐私侵犯。
  - **客观声明**：许可证仅确立法律授权边界，无法从技术上杜绝滥用；本项目不对第三方框架或事实性指纹指标主张版权。
- **免责声明**：请参阅 [`DISCLAIMER.md`](DISCLAIMER.md)。
- **安全贡献与负责任披露**：欢迎非商业公益安全协作，严禁提交恶意样本或个人隐私，详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)、[`SECURITY.md`](SECURITY.md) 与 [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)。
- **项目发起人**：**Steven**（独立产品创作者与反诈骗安全研究发起人）。
