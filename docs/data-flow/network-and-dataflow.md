# 网络通信与隐私数据流向分析

![Closefriend Privacy Data Flow](../../diagrams/data-flow.svg)

> **安全边界**：所有网络指标均为离线静态提取，**未对目标域名进行任何解析、访问、探测或登录尝试**；以下全部地址均已去活化处理。

## 一、去活化网络指标

| 指标类型 | 去活化值 | 提取来源 |
| :--- | :--- | :--- |
| 可疑主域名 | `hxxps[:]//yinghai168[.]buzz/` | `app-service.js` 模块 `9633` |
| 恶意 API 基础路径 | `hxxps[:]//yinghai168[.]buzz/api/Anlei/` | `app-service.js` 模块 `9633` |
| 独立业务公网 IP | 未发现硬编码业务公网 IP | 全量 JS 与 DEX 离线扫描 |

---

## 二、网络请求类型、采集范围与字段类别（脱敏说明）

> 为防范二次滥用，以下仅说明接口行为语义与数据字段类别，不提供可直接复用的恶意请求模板。

| 阶段 | 请求类型 | 端点类别（相对路径摘要） | 外传敏感数据类别 | 异常行为机制 |
| :---: | :--- | :--- | :--- | :--- |
| 1 | HTTP POST (JSON) | `/api/Anlei/register` | 用户输入手机号、6 位识别码、手机品牌与型号 | 服务端下发 `userId` 作为全局关联主键 |
| 2 | HTTP POST (JSON) | `/api/Anlei/subList` | 全量手机通讯录（联系人姓名与电话号码） | 失败后在 `.catch()` 递归无限重试 |
| 3 | HTTP POST (JSON) | `/api/Anlei/subAddress` | WGS84 精确 GPS 经纬度 | 失败后在 `.catch()` 递归无限重试 |
| 4 | HTTP POST (Multipart) | `/api/AnLei/uploadImg2` | 最多 301 张相册图片（压缩或原图）+ 身份关联字段 | 上传超时刻意延长至 **600,000 ms（10 分钟）** |
| 5 | HTTP GET（未触发） | `/config` | 远程展示图链接配置 | 定义于 `complete()`，当前主流程未调用 |

---

## 三、用户身份关联机制

样本通过三元组实现后台受害者精准建档：
1. **6 位识别码（`inviteCode`）**：诈骗引流话术中发放给受害者的专属编码，用于在后台归属具体涉案小组/聊手；
2. **受害者手机号（`phone`）**：贯穿全部 4 个外传请求；
3. **服务端返回主键（`userId`）**：由注册接口返回后绑定后续通讯录、GPS 位置与全部相册照片。

---

## 四、敏感数据保护缺陷审计

1. **完全关闭 HTTPS 证书校验**：`classes2.dex` 中的 `uni.UNI528BD0E.com.CustomTrustMgr` 实现 `X509TrustManager`，其 `checkServerTrusted` 与 `checkClientTrusted` 字节码均为单指令 `0e00`（`return-void`），无条件信任任意证书。
2. **允许明文 HTTP 流量**：`AndroidManifest.xml` 设置 `android:usesCleartextTraffic="true"`。
3. **无应用层加密与鉴权**：所有敏感隐私载荷均以明文 JSON 或普通表单直接外传，未采用任何业务层加密或鉴权签名。
4. **本地缓存**：未发现持久化本地数据库；敏感信息驻留内存实时上报，压缩图经临时缓存即刻上传。
