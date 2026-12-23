# Closefriend 程序架构与模块拆解

![Closefriend Layered Architecture](../../diagrams/architecture.svg)

## 一、混合架构总览

离线静态拆解证实，`Closefriend`（包名 `uni.UNI528BD0E.com`，版本 `1.1.0`）并非传统纯原生 Java 恶意程序，而是采用 **DCloud Uni-app（HBuilderX 5.03 / 5+ Runtime）原生壳 + 轻量化恶意 JS 业务层 + Native.js 系统反射** 的混合结构：

1. **原生壳层（`classes.dex` + `classes2.dex`）**：合计 14,685 个类，绝大部分为标准 DCloud 5+ / Weex / AndroidX / OkHttp / Fresco / Glide / UTS 框架代码。应用自身包名 `uni.UNI528BD0E.com` 下仅存在 `BuildConfig`、`R` 与自定义空实现 TLS 信任管理器 **`CustomTrustMgr`**。
2. **核心业务层（`assets/apps/__UNI__528BD0E/www/`）**：全部伪装界面与隐私采集外传逻辑集中在 Webpack 打包产物 `app-service.js`（124 KB）与 `app-view.js`（24 KB）中，且保留了原始 `.vue` / `.js` 文件路径及日志行号。
3. **底层桥接层（`dcloud_properties.xml`）**：启用了 `Contacts`、`Geolocation`、`Gallery`、`Camera`、`Uploader`、`Device` 及 **`Invocation`（Native.js）**，使 JS 层得以直接反射调用 Android 系统类（如 `android.provider.MediaStore` 与 `android.provider.Settings`）。

---

## 二、APK 目录结构概要（只读结构清单）

| 内部路径 | 体积/数量 | 角色说明 |
| :--- | :--- | :--- |
| `AndroidManifest.xml` | 17,880 B | 33 条（去重 28 项）权限声明；开启 `usesCleartextTraffic` 与 `requestLegacyExternalStorage` |
| `classes.dex` / `classes2.dex` | 8.94 MB / 8.61 MB | DCloud 5+ / Weex / Kotlin / UTS 运行时与 `CustomTrustMgr` |
| `assets/39285EFA.dex` | 71,500 B | 加密 DEX（熵值 `6.2782`，非明文魔数），配合 `lib39285EFA.so` 运行时加载（**静态无法确认明文逻辑**） |
| `assets/apps/__UNI__528BD0E/www/` | 业务资源包 | `manifest.json`、`app-config-service.js`、`app-service.js`、`app-view.js` 及伪装图片资源 |
| `lib/arm64-v8a/` & `lib/armeabi-v7a/` | 各 15 个 `.so` | Weex JS 引擎、UTS、Fresco 图片编解码、Breakpad、LameMP3 及 `lib39285EFA.so` |
| `META-INF/` | 53 项 | 占位自签名证书（`CN=yourcomname`）及库版本信息 |

---

## 三、页面路由与模块关系

![Closefriend Module Relationship Graph](../../diagrams/module-graph.svg)

`app-config-service.js` 仅注册了 **3 个页面**，无任何真实聊天、社交、匹配或个人主页功能：

| 页面路由 | 页面标题 | 实际行为说明 |
| :--- | :--- | :--- |
| `/pages/index/index`（**主入口**） | `Closefriend` | 英文假注册表单 + 12 宫格诱饵背景 + 印尼语权限诱骗弹窗；实现 Android 通讯录、WGS84 定位及 Native.js 遍历 `MediaStore` 批量上传最多 301 张相册图的完整链路，并以 120 秒假倒计时和 `System maintaining...` 掩护 |
| `/pages/cs/index`（**未路由进入**） | `目标页面` | 模板残留测试页：加载即随机生成手机号与 6 位码触发注册，尝试调用未打包的 `KJ-Photos` 插件，5 秒后跳至 `/pages/dll/index` |
| `/pages/dll/index`（**未路由进入**） | `注册页面` | 中文版假注册页（仿 Soul 星空背景、60 秒倒计时 → `系统维护中...`）；相册与删截屏代码依赖本 APK 中缺失的 `KJ-Photos` 插件 |

---

## 四、本地存储与第三方组件核查

- **本地数据存储**：自定义业务 JS 中未检出 `uni.setStorage`、`localStorage` 或本地 SQLite 持久化逻辑；受害者通讯录、手机号、识别码与机型驻留页面内存并直接实时外传，图片经压缩缓存后即刻上传。
- **第三方框架与 SDK**：包含 DCloud 5+ / Weex、Vue、Axios 1.4.0（引入但实际请求走 `Http.js` 封装的 `uni.request`）、OkHttp3、Fresco、Glide、Fastjson、ZXing2、Zip4j、HjqPermissions、MSA OAID 与 Google Breakpad。上述均为常见开源或商用基础组件，被恶意打包者用于快速构建伪装外壳。
