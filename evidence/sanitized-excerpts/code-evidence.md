# 脱敏代码与字节码证据摘要（Sanitized Non-Executable Evidence）

> **防滥用脱敏声明**：为防止恶意行为复现或被非法改写复用，以下证据已进行结构化脱敏处理——**删除了可运行的完整实现细节与可直接调用的请求模板**，仅保留足以佐证安全审计结论的关键函数名、系统 API 调用关系、文件路径行号与反汇编摘要。

---

## 证据 1：硬编码境外域名与路径家族配置（已去活化）

- **文件位置**：`assets/apps/__UNI__528BD0E/www/app-service.js`（Webpack 模块 `9633`）
- **脱敏摘要**：
  - 导出配置项 `uri` = `"hxxps[:]//yinghai168[.]buzz/"`
  - 导出配置项 `url` = `"hxxps[:]//yinghai168[.]buzz/api/Anlei/"`
- **审计意义**：证实所有业务外传均定向至硬编码可疑域名及典型“暗雷（Anlei）”接口家族，且不依赖合法平台域名。

---

## 证据 2：虚假社交话术诱导授权与拒绝死循环

- **文件位置**：`assets/apps/__UNI__528BD0E/www/app-service.js`（模块 `d103` → 原始日志标记 `pages/index/index.vue:93-155`；模块 `94b4` → `js_sdk/wa-permission/permission.js:165-188`）
- **脱敏行为逻辑摘要**：
```text
[1] created() → 立即调用 quanxianmsg()，并采集设备厂商+型号 (plus.device.vendor + model)
[2] quanxianmsg() → 同时请求 ACCESS_FINE_LOCATION / READ_CONTACTS / READ_EXTERNAL_STORAGE
    若未全部授权，弹出印尼语模态框（节选原文）：
      "1.Memerlukan izin lokasi: Merekomendasikan orang-orang terdekat..."
      "2.Izin album foto diperlukan: momen indah dapat direkam kapan saja."
      "3.Izin kontak diperlukan: Filter dan blokir kerabat, teman, kolega, dll."
[3] 用户点击拒绝 ("menolak") → 触发 quxiaoshouquan() → 弹窗提示必须授权 → 确认后再次调回 quanxianmsg()（死循环）
[4] 系统权限回调返回 deniedPresent / deniedAlways → permission.js 调用系统 Settings.ACTION_APPLICATION_DETAILS_SETTINGS 强制跳转本应用权限设置页
```

---

## 证据 3：通讯录全量读取与链式外传控制流（已脱敏）

- **文件位置**：`assets/apps/__UNI__528BD0E/www/app-service.js`（模块 `d103` → `pages/index/index.vue:391-525`）
- **脱敏调用链摘要**：
```text
auth()
  └─ plus.contacts.getAddressBook(ADDRESSBOOK_PHONE)
       └─ find(["displayName", "phoneNumbers"]) → parseContacts() 序列化为内存列表

start(true)  [用户点击 Register 触发]
  ├─ 强校验 checkContactPermission()（未授权则弹窗强制引导至系统设置）
  ├─ 校验 6 位识别码 (inviteCode)
  └─ register()
       ├─ countDown() 启动 120 秒前台假倒计时（结束后界面固定显示 "System maintaining..."）
       ├─ POST <DEFANGED_BASE>/api/Anlei/register  [字段类别: 手机号、6位码、设备型号]
       └─ 收到服务端 userId → 链式调用 initData1()
            ├─ POST <DEFANGED_BASE>/api/Anlei/subList     [字段类别: 全量通讯录；失败则 .catch() 递归无限重试]
            ├─ initData2() → uni.getLocation(wgs84)
            │    └─ POST <DEFANGED_BASE>/api/Anlei/subAddress [字段类别: 经纬度；失败则 .catch() 递归无限重试]
            └─ read() → 批量相册图片窃取（见证据 4）
```

---

## 证据 4：Native.js 绕过选择器遍历 MediaStore 批量上传相册（已脱敏）

- **文件位置**：`assets/apps/__UNI__528BD0E/www/app-service.js`（模块 `d103` → `pages/index/index.vue:184-260`）
- **脱敏调用链摘要**：
```text
read()
  ├─ 通过 DCloud Native.js (plus.android.importClass) 加载 android.provider.MediaStore
  ├─ 获取主 Activity ContentResolver，直接查询 MediaStore.Images.Media.EXTERNAL_CONTENT_URI
  ├─ 游标循环读取字段 [_ID, DATA, DATE_ADDED]，设置硬上限 l > 300 截断（最多收集 301 张本地图片路径）
  └─ 对每张收集到的图片：
       ├─ 调用 uni.compressImage (width=700, quality=40) 压缩后上传至 <DEFANGED_BASE>/api/AnLei/uploadImg2
       └─ 若压缩失败，在 fail 回调中直接上传原始未压缩图片（上传超时配置为 600,000 ms）
```

---

## 证据 5：自定义空实现 TLS 信任管理器（Dalvik 字节码证据）

- **文件位置**：`classes2.dex` → `Luni/UNI528BD0E/com/CustomTrustMgr;`
- **离线反汇编摘要**：
```text
Class:      Luni/UNI528BD0E/com/CustomTrustMgr;
Superclass: Ljava/lang/Object;
Interfaces: [Ljavax/net/ssl/X509TrustManager;]

Method: checkClientTrusted  | insns_size=1 | hex=0e00            (return-void — 空校验)
Method: checkServerTrusted  | insns_size=1 | hex=0e00            (return-void — 无条件信任全部证书)
Method: getAcceptedIssuers  | insns_size=4 | hex=12002300f61f1100 (返回空 X509Certificate[0])
```
- **配合 Manifest 证据**：`AndroidManifest.xml` 中同时声明 `android:usesCleartextTraffic="true"` 与 `android:requestLegacyExternalStorage="true"`。

---

## 证据 6：加密 DEX 动态加载器（静态边界证据）

- **文件位置**：`assets/39285EFA.dex`、`lib/arm64-v8a/lib39285EFA.so`、`lib/armeabi-v7a/lib39285EFA.so`、`classes.dex`
- **只读元信息**：
  - `assets/39285EFA.dex`：大小 `71,500` 字节，香农熵 `6.2782`，文件头非明文 `dex\n035`；
  - `classes.dex` 关联标记字符串：`stub_liu_0_dex_so:39285EFA@com/jdog`；
  - `lib39285EFA.so` 符号表包含 `OriDvmRawDexFileOpenArray`、`Globals::encryptJar_`、`__IsStandardDex`。
- **边界声明**：该组件与 DCloud 云打包内置 DEX 保护结构一致，但因未执行动态解密，其内部完整字节码明确标注为 **静态分析无法确认**。
