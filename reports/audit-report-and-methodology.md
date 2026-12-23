# Closefriend 涉诈 APK 离线静态安全审计综合报告与研究方法论

- **项目名称**：Closefriend-Security-Research（Closefriend 诈骗软件结构与隐私安全研究）
- **项目发起人**：Steven
- **发布版本**：v1.0.0（2026-12-23）
- **授权许可**：CC BY-NC-SA 4.0（禁止商业使用与非法用途，详见 [`LICENSE`](../LICENSE)）
- **总体风险评级**：**极高风险（CRITICAL）**

---

## 一、研究方法论与取证原则

为保证研究结论的客观性、可复现性与法律合规性，本次审计严格遵循以下 6 项防御性静态取证规范：

1. **原始样本零篡改**：以只读方式计算 `SHA-256` / `SHA-1` / `MD5` 文件指纹，审计前后复核哈希一致，禁止修改、重打包或重新签名。
2. **全程非执行隔离**：未在个人手机或任何运行环境中安装、启动、调试或触发样本代码。
3. **零网络交互（Air-Gapped Static Audit）**：未解析、访问、连接、扫描或登录样本内任何可疑域名或接口；所有网络指标均做去活化处理。
4. **全量业务代码完整审查**：对核心业务逻辑载体（`app-service.js`、`app-view.js`、`app-config-service.js`、`manifest.json`）及二进制 `AndroidManifest.xml`、关键 DEX 类（如 `CustomTrustMgr`）实施完整静态读取与字节码核验，拒绝仅凭猜测下结论。
5. **证据可信度六级分类**：对 20 项隐私与恶意能力严格区分：
   - **具备数据外传逻辑**（已核实采集代码 + 外传请求代码）
   - **存在完整调用链**（已核实入口至触发执行的完整路径）
   - **存在相关代码**（存在函数/类但未触发或缺少原生依赖）
   - **仅声明权限**（仅见于清单/框架配置，业务层无调用）
   - **静态分析无法确认**（因加密/外部黑盒受静态边界限制）
   - **未发现**（清单、DEX、业务 JS 均未见恶意实现）
6. **公开发布严格脱敏防武器化**：公开仓库彻底排除原始样本、完整反编译源码、可复用窃密模块、可直接调用的请求模板及任何个人隐私或本机路径信息。

---

## 二、核心审计结论汇总

| 审计维度 | 实证结果 | 证据可信度 |
| :--- | :--- | :---: |
| 应用身份与签名 | 包名 `uni.UNI528BD0E.com`，v1.1.0，DCloud Uni-app 框架，占位自签名 `CN=yourcomname`（100 年期） | **已证实** |
| 真实业务功能 | 全应用仅 3 页，均无真实交友/社交功能；提交假注册后倒计时 120 秒并固定显示 `System maintaining...` | **已证实** |
| 通讯录窃取外传 | `plus.contacts.getAddressBook` 遍历全量联系人并 POST 至 `hxxps[:]//yinghai168[.]buzz/api/Anlei/subList`（失败无限重试） | **已证实** |
| 相册批量窃取外传 | Native.js 反射 `MediaStore.Images.Media.EXTERNAL_CONTENT_URI` 获取最多 301 张图，压缩（失败传原图）后以 600s 超时上传 | **已证实** |
| GPS 精确定位外传 | `uni.getLocation({type:"wgs84"})` 获取经纬度 POST 至 `/api/Anlei/subAddress`（失败无限重试） | **已证实** |
| 诱导与强迫授权 | 12 宫格美女诱饵 + 印尼语“屏蔽亲友同事”谎言 + 拒绝死循环 + 强跳 Android 应用设置页 | **已证实** |
| 传输层安全缺陷 | `CustomTrustMgr.checkServerTrusted` 为空函数（`0e00`），关闭 TLS 校验；`usesCleartextTraffic="true"` | **已证实** |
| 短信 / 通话记录 / 无障碍 / 录屏 / 开机自启 | 未声明核心权限且业务 JS 无对应恶意调用链 | **未发现** |
| 视频遍历与删除截屏 | 备用页存在相关代码，但依赖的 `KJ-Photos` 原生插件未打包进本 Android APK | **存在相关代码（Android 未生效）** |
| `assets/39285EFA.dex` 加密 DEX | 71.5 KB 加密载体（熵值 6.2782），配 `lib39285EFA.so`，符合 DCloud 运行时保护特征，离线未解密 | **静态分析无法确认** |

---

## 三、关联分项报告索引

- 程序架构与模块拆解：[`docs/architecture/overview.md`](../docs/architecture/overview.md)
- 权限安全审计矩阵：[`docs/permissions/permission-audit.md`](../docs/permissions/permission-audit.md)
- 20 项隐私与恶意行为审计：[`docs/privacy-analysis/20-item-audit.md`](../docs/privacy-analysis/20-item-audit.md)
- 网络通信与数据流向分析：[`docs/data-flow/network-and-dataflow.md`](../docs/data-flow/network-and-dataflow.md)
- 诈骗风险与勒索模式评估：[`docs/fraud-analysis/fraud-assessment.md`](../docs/fraud-analysis/fraud-assessment.md)
- 普通用户防范与应急清除指南：[`docs/prevention/user-protection-guide.md`](../docs/prevention/user-protection-guide.md)
- 脱敏证据、指纹与去活化 IOC：[`evidence/`](../evidence/hashes/sample-hashes.md)
- 原创防御性检测规则与审计工具：[`detection/`](../detection/README.md)
- 离线交互式可视化安全仪表盘：[`dashboard/index.html`](../dashboard/index.html)
