# Defensive Detection Rules & Static Audit Tool / 防御性检测规则与分析工具

> **License Notice / 许可声明**：本目录内全部原创脚本与规则均采用 [`LICENSE`](../LICENSE) Part B 规定的 **Non-Commercial Defensive Source-Available License (NC-DSAL 1.0)** —— **禁止任何商业使用、禁止集成至收费产品/服务、禁止恶意用途，仅供非商业安全研究、教育与防御检测。**

## 目录内容

| 文件 | 用途 | 依赖 |
| :--- | :--- | :--- |
| [`static_apk_auditor.py`](static_apk_auditor.py) | 原创只读离线 Android APK 静态风险分诊工具（计算 SHA-256、解析二进制 `AndroidManifest.xml` 权限与安全标志、扫描 Uni-app 隐私窃取模式及空 TLS 信任类特征、输出结构化 JSON/Markdown 摘要） | Python 3.9+ 标准库（零第三方依赖，零联网） |
| [`closefriend_anlei_fraud.yar`](closefriend_anlei_fraud.yar) | YARA 静态检测规则（针对 Closefriend 样本特征及同源 Uni-app “Anlei” 系通讯录/相册敲诈木马家族） | YARA 4.x |
| [`iocs.json`](iocs.json) | 标准化去活化 IOC 清单（供非商业防御研究与离线比对使用） | JSON |

## 使用方法（严格只读离线）

```bash
# 仅以只读方式对本地待测 APK 进行离线静态风险检查（不会安装、运行或联网）
python detection/static_apk_auditor.py /path/to/suspect.apk --json-out audit_summary.json
```

使用 YARA 规则进行离线扫描示例：

```bash
yara -s detection/closefriend_anlei_fraud.yar /path/to/unpacked_readonly_dir/
```
