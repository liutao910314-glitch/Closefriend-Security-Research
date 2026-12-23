# 20 项隐私与恶意行为逐项静态审计

> **证据分级标准**：严格以离线代码、清单与字节码为唯一依据，区分 **具备数据外传逻辑 / 存在完整调用链 / 存在相关代码 / 仅声明权限 / 静态分析无法确认 / 未发现**，绝不将推测表述为已证实事实。

| 编号 | 审计项 | 证据分级结论 | 核心代码与文件证据 |
| :---: | :--- | :--- | :--- |
| 01 | 通讯录读取 | **具备数据外传逻辑** | `app-service.js` (`pages/index/index.vue`) `auth()` 调用 `plus.contacts.getAddressBook` 遍历全部 `displayName` 与 `phoneNumbers` |
| 02 | 通讯录上传 | **具备数据外传逻辑** | `initData1()` 将全量通讯录 JSON POST 至去活化端点 `/api/Anlei/subList`，`.catch()` 中无限递归重试 |
| 03 | 相册读取 | **具备数据外传逻辑** | `read()` 通过 Native.js 反射调用 `android.provider.MediaStore`，查询 `MediaStore.Images.Media.EXTERNAL_CONTENT_URI` 获取最多 301 张图片路径 |
| 04 | 图片批量上传 | **具备数据外传逻辑** | `read()` 循环压缩图片（宽 700 / 质量 40，失败则直传原图）并以 600 秒超时经 `uni.uploadFile` 批量上传至 `/api/AnLei/uploadImg2` |
| 05 | 视频读取与上传 | **存在相关代码** | 声明 `READ_MEDIA_VIDEO`；备用页 `cs`/`dll` 含 `getAllVideos` 等方法但依赖本包缺失的 `KJ-Photos` 插件；Android 主入口仅查 `MediaStore.Images` |
| 06 | GPS 精确定位 | **具备数据外传逻辑** | `initData2()` 调用 `uni.getLocation({type:"wgs84"})` 获取经纬度并 POST 至 `/api/Anlei/subAddress`，失败无限重试 |
| 07 | 摄像头调用 | **仅声明权限** | 清单声明 `CAMERA` 并加载 `CameraFeatureImpl`，业务 JS 无拍照/录像主动调用 |
| 08 | 麦克风调用 | **存在相关代码（仅框架层）** | 清单**未声明** `RECORD_AUDIO`；DEX 仅含 DCloud 默认 `AudioRecorderMgr` 与 `liblamemp3.so`，业务 JS 未调用 |
| 09 | 短信读取 | **未发现** | 无短信权限声明；DEX 仅含 ZXing 二维码解析辅助类；业务 JS 零调用 |
| 10 | 通话记录读取 | **未发现** | 无 `READ_CALL_LOG` 权限声明；DEX 与业务 JS 均零命中 |
| 11 | 剪贴板读取 | **存在相关代码（仅框架层）** | 仅框架层存在 `ClipboardManager` 引用；业务 JS 零调用 |
| 12 | 设备信息采集 | **具备数据外传逻辑** | `created()` 采集 `plus.device.vendor + " " + plus.device.model` 并在 `register()` 中连同手机号、6 位码一并外传 |
| 13 | 无障碍权限使用 | **未发现** | 清单无 `AccessibilityService` 声明；业务 JS 零调用 |
| 14 | 屏幕录制 | **未发现** | 无录屏服务声明，无 `MediaProjection` 业务调用。（附注：备用页含未生效的 iOS `KJ-Photos` 删除最新截屏残余代码） |
| 15 | 后台持续运行 | **仅声明权限 / 前台拖延** | 仅声明 `WAKE_LOCK` 与框架默认 `DownloadService`，无自定义常驻 Service；通过 120 秒假倒计时 + 600 秒上传超时变相维持前台运行 |
| 16 | 开机自启动 | **未发现** | 无 `RECEIVE_BOOT_COMPLETED` 权限，无开机广播接收器 |
| 17 | 远程配置 | **存在相关代码** | 3 页均定义 `complete()` 请求 `/config?type=ios` 拉取全屏图片 `go_url`，但当前主流程未调用 |
| 18 | 动态代码加载 | **存在相关代码 / 静态分析无法确认** | 包内含 71.5 KB 加密 DEX `assets/39285EFA.dex` 及 `lib39285EFA.so`（符合 DCloud 云打包运行时保护特征），因离线非执行未解密，明文逻辑**静态分析无法确认**；另开启了 Native.js 反射 |
| 19 | 远程控制能力 | **未发现（受加密 DEX 边界限制）** | 明文业务层无 WebSocket 或远控指令轮询；`assets/39285EFA.dex` 受静态边界限制 |
| 20 | 诱导授权及虚假界面 | **存在完整调用链** | 伪装私密相册图标 + 12 宫格美女诱饵背景 + 印尼语“屏蔽熟人”骗权话术 + 拒绝死循环 + 强跳设置页 + 120 秒假倒计时与“System maintaining...” |
