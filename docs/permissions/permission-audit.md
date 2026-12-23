# Closefriend 应用权限安全审计

离线解析 `AndroidManifest.xml` 共发现 **33 条权限声明（去重后 28 项独立权限，其中 5 项高危权限被重复声明 2 次）**。

## 一、核心权限风险矩阵

| 权限名称 | 风险等级 | 声明次数 | 静态审计判定 | 实证说明 |
| :--- | :---: | :---: | :--- | :--- |
| `android.permission.READ_CONTACTS` | **极高危** | 2 | **具备数据外传逻辑** | 首页 `auth()` 读取全量联系人姓名与手机号并外传，失败无限重试 |
| `android.permission.READ_EXTERNAL_STORAGE` | **极高危** | 1 | **具备数据外传逻辑** | 首页 `read()` 反射查询 `MediaStore.Images` 批量上传最多 301 张相册图 |
| `android.permission.READ_MEDIA_IMAGES` | **极高危** | 1 | **具备数据外传逻辑** | 适配 Android 13+ 图片读取，支撑相册批量窃图外传链 |
| `android.permission.ACCESS_FINE_LOCATION` | **极高危** | 2 | **具备数据外传逻辑** | 首页 `initData2()` 采集 WGS84 精确经纬度外传，失败无限重试 |
| `android.permission.ACCESS_COARSE_LOCATION` | **高危** | 2 | **具备数据外传逻辑** | 配合精确定位采集地理位置信息 |
| `android.permission.WRITE_EXTERNAL_STORAGE` | **高危** | 1 | **存在完整调用链** | `checkAndroidAlbumPermission()` 主动请求；清单另开启 `requestLegacyExternalStorage="true"` |
| `android.permission.READ_MEDIA_VIDEO` | **高危** | 1 | **存在相关代码** | 备用页存在视频读取上传代码，但依赖本包缺失的 `KJ-Photos` 插件 |
| `android.permission.READ_MEDIA_VISUAL_USER_SELECTED` | **高危** | 1 | **仅声明权限** | Android 14+ 媒体部分授权兼容声明 |
| `android.permission.WRITE_CONTACTS` | **高危** | 2 | **仅声明权限** | 业务层仅读取通讯录，未发现修改或删除联系人代码 |
| `android.permission.INSTALL_PACKAGES` / `REQUEST_INSTALL_PACKAGES` | **高危** | 1 / 2 | **仅声明权限** | 框架模板带入，业务 JS 未见二阶段下载/安装 APK 调用 |
| `android.permission.READ_PHONE_STATE` | **高危** | 1 | **框架引用 / 外传型号** | DCloud/OAID SDK 引用；业务 JS 通过 `plus.device` 采集厂商与型号外传 |
| `android.permission.CAMERA` | **高危** | 1 | **仅声明权限** | 加载了 `CameraFeatureImpl`，但业务 JS 未主动调用摄像头 |
| `android.permission.GET_ACCOUNTS` | **中危** | 2 | **仅声明权限** | 随 Contacts 模块带入，业务 JS 未调用 |
| `android.permission.READ_LOGS` / `WRITE_SETTINGS` / `MOUNT_UNMOUNT_FILESYSTEMS` / `ACCESS_MOCK_LOCATION` | **中危** | 各 1 | **仅声明权限** | DCloud 历史打包模板残留声明，业务 JS 未调用 |
| `android.permission.INTERNET` | **外传通道** | 1 | **具备数据外传逻辑** | 用于向去活化目标域名传输全部窃取数据 |
| 其余网络/状态/角标/唤醒权限（10 项） | **常规** | 各 1 | **仅声明或框架使用** | `WAKE_LOCK`、`ACCESS_WIFI_STATE`、`ACCESS_NETWORK_STATE`、`VIBRATE`、`FLASHLIGHT` 及厂商角标/OAID 权限 |

## 二、权限合规性核心结论

1. **严重超范围索权**：仅含假注册页面的应用，却在启动第一时间强索**通讯录 + 全部相册媒体 + GPS 精确定位**三类极高危权限。
2. **强制授权反制用户拒绝**：当用户拒绝弹窗提示时落入死循环重新弹窗；当系统权限被拒时，通过 `js_sdk/wa-permission/permission.js` 自动反射启动 `ACTION_APPLICATION_DETAILS_SETTINGS` 强跳系统应用详情页逼迫开启权限。
