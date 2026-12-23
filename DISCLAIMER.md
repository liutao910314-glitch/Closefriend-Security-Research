# Disclaimer / 免责声明

## 中文声明

1. **公益与防御目的**：本项目（**Closefriend-Security-Research**）所有研究成果均源自合法的反诈骗防御性离线静态分析，仅面向公众反诈骗宣教、非商业安全研究、学术教学与防御检测使用。
2. **不包含恶意样本与可用攻击组件**：本公开仓库严禁并已排除原始涉诈 APK 安装包、完整反编译源码、可直接复用的隐私窃取模块及可调用的后端攻击请求模板。所有可疑域名与网络指标均已做去活化（Defanged）处理，请勿在未获授权的环境下访问或交互。
3. **客观证据与静态分析边界**：本报告全部结论均基于离线静态代码与字节码证据，未将推测表述为既成事实；对于样本中未解密的加密 DEX（`assets/39285EFA.dex`）及未探测的远程服务器实时状态，均已明确标注为“静态分析无法确认”或“未联网核验”。
4. **风险自担与法律责任**：任何组织或个人若违反本项目 `LICENSE` 规定将本项目内容用于商业用途、诈骗、敲诈勒索、非法窃取个人信息、开发恶意软件或其他违法违规行为，均由行为人自行承担全部法律责任，与本项目发起人（Steven）及贡献者无关。
5. **非法律或执法替代意见**：本报告仅供技术参考与风险预警，不构成正式司法鉴定报告或法律意见；如已遭受诈骗或隐私泄露，请第一时间保全原始证据并向公安机关（110 / 96110）报案。

---

## English Disclaimer

1. **Public-Interest & Defensive Purpose**: All research published in **Closefriend-Security-Research** results from read-only, offline, defensive static analysis conducted strictly for anti-fraud awareness, non-commercial security research, education, and defensive detection.
2. **No Malware Distribution**: This public repository intentionally excludes raw malicious APK binaries, complete decompiled malicious source code, reusable data-stealing modules, and directly callable malicious server endpoints. All suspicious domains and URLs are defanged; do not attempt to contact or probe them without lawful authorization.
3. **Evidence Boundaries**: Every finding is grounded in verifiable static evidence. Unverified elements — specifically encrypted bytecode (`assets/39285EFA.dex`) and live server behavior — are explicitly marked as unconfirmed by static analysis rather than speculated as fact.
4. **No Liability for Misuse**: The project initiator (**Steven**) and contributors disclaim all liability for any damages or unlawful use arising from violation of the `LICENSE` terms. Users are solely responsible for complying with all applicable laws and regulations.
5. **Not Legal or Forensic Certification**: This material is provided for informational and defensive guidance only. Victims of suspected fraud or extortion should preserve original evidence and immediately report to local law enforcement authorities.
