# P1 来源与复核方法

下列标准与成品资料核对于 2026-12-31（UTC+08:00）。2027-01-02 补充的[器件选型分析](pam4-candidates.md)另附[原件索引](../reports/p1/pam4-sources.csv)，含 12 份 PDF 的厂商链接、修订号、核对页和 SHA-256。页码按 PDF 文件的物理页，从 1 起算。厂商网页和产品简报均按公开候选资料处理。原始 PDF 未纳入版本库。

## 正式规范

| 版本与入口 | 核对范围 | 对应字段 |
|---|---|---|
| [OSFP MSA Rev 5.22](https://osfpmsa.org/assets/pdf/OSFP_Module_Specification_Rev5_22.pdf)，2025-08-09 | PDF 共 182 页，提取全文文字并核对相关图页。pp.18–23、27、30–33、36、102、136、152–153、159–171 | [规格稿](spec.md) A-1 与 A-7。图 3-21 的 1.00 ±0.10 mm、两种倒角、图 3-25 禁放和避让边界、图 15-1 和表 15-2 的 60 个触点、表 15-3 端口分组、管理和供电限制 |
| [OIF-CEI-06.0](https://www.oiforum.com/wp-content/uploads/OIF-CEI-06.0.pdf)，2026-11-13，[发布索引](https://www.oiforum.com/technical-work/implementation-agreements-ias/) | PDF 共 734 页，核对 §25，重点 pp.548–556、575–583，含表 25-1/2/4/5、式 25-1/2/15、图 25-21、表 25-14 | A-3。ERL 8.5/9 dB、模式转换分段式、配对合规板串扰、16 dB 推荐通道和 COM 输入范围 |
| [OIF-CEI-05.2](https://www.oiforum.com/wp-content/uploads/OIF-CEI-05.2.pdf)，封面 2024-01-06 | MSA 文献 [19]。旧本地文件不完整，重新下载超时。通过 OIF 在线 PDF 核对封面、pp.547–549、575、577 | 模块输入/输出 ERL 9 dB、主机输入 8.5 dB、配对板 ICN/MDNEXT/MDFEXT 与 12+2+2 dB 参考分配和 06.0 对应项相同。未做全文等价性判定 |
| [IEEE 802.3df-2024](https://standards.ieee.org/ieee/802.3df/11107/)，[任务组](https://www.ieee802.org/3/df/index.html)，[Xplore](https://ieeexplore.ieee.org/document/10472445/) | 仅核对发布信息和范围。Xplore 请求未取得正文，页面提示需浏览器验证 | A-1、A-3 待核。需正式修订及其所引用的基准条款，特别是 Clause 124 光学及 MDI、800GAUI-8 C2M 相关变更 |
| [IEEE 802.3ck-2022](https://standards.ieee.org/ieee/802.3ck/7322/)，[IEEE GET](https://ieeexplore.ieee.org/browse/standards/get-program/page/series?id=68) | IEEE SA 摘要确认该修订增加 Annex 120G 等内容。未取得规范表格，GET 访问返回 HTTP 418 | A-3 待核。需结合 df 对照 C2M 的测试点、阈值、附录和测试方法。未采用会议提案或搜索片段作为限值 |

## 厂商资料

| 公开来源 | 实际查阅范围 | 说明 |
|---|---|---|
| [Cisco OSFP 800G](https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/osfp-800g-transceiver-modules-ds.html)，2026-01-05 更新 | HTML 表 2–6、图 4 对应说明 | OSFP-800G-DR8P 与 DR8 均列出 800GAUI-8、1310 nm、500 m，分别采用单 MPO-16/APC 与双 MPO-12/APC。表 6 给整机外形，缺内腔图 |
| [NVIDIA MMS4X00-NM16](https://docs.nvidia.com/networking/display/mms4x00-nm16-nvidia-ethernet-800gbps-osfp-twin-port-finned-transceiver-osfp-1xmpo16-1310nm-smf-up-to-500m.pdf)，Rev 1.1，2025-05 | PDF pp.3–4、11–14、17、19–20 | 单 MPO-16/APC，500 m，17 W，典型发射波长 1311 nm。产品结构示意未给 PCB 安装尺寸 |
| [Jabil DR8 / DR8+](https://www.jabil.com/dam/jcr%3A9134ce1b-c889-4d8e-9d7e-fdaa513e5c5e/Jabil_800G%20OSFP%20DR8_DR8%2B%20OpticalTransceiver_10.pdf)，v1.1，2024-07-08 | PDF pp.1、4、7、13–14、24、26 | 仅取 500 m 系列，双 MPO-12/APC、2×400GAUI-4、Class 8，最大 16 W。未将 2 km 选项并入目标 |
| [FS OSFP800-DR8-B2](https://resource.fs.com/mall/file/datasheet/800g-osfp-dr8-datasheet.pdf)，版权年 2022，未确认修订号 | PDF pp.1–4、13–14 | 500 m、双 MPO-12、16 W、CMIS 5.0。首页列出的电气参考为草案 |
| [Broadcom BCM85812](https://docs.broadcom.com/doc/85812-PB)，85812-PB100，2023-02-24 | PDF 两页，p.1 功能、p.2 订货表 | BCM85812A0-DIE 支持 DR8，集成 TIA 与激光驱动。仅见裸片条目，缺焊盘图、互连要求、电源时序和内部通道参数 |
| [Marvell Spica Gen2](https://www.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-spica-gen2-product-brief.pdf)，MV-CD822_PB，2022-12 | 官网在线 PDF p.1。本地 curl 返回 HTTP 403，未保存完整副本 | 支持 1×800G 和 DR8 应用，含调制器驱动。未取得封装、管脚或板级参考设计 |

## 完整下载文件的 SHA-256

| 文件 | SHA-256 |
|---|---|
| OSFP_Module_Specification_Rev5_22.pdf | `c8e80dda50e85b1d4ec96c88642d8a9ed0ed254124f9442f20c51559533850eb` |
| OIF-CEI-06.0.pdf | `4a5b04454048ab490d5affaaafef221991c2856cb6b75d9e9f078eee28eb3f21` |
| NVIDIA MMS4X00-NM16 | `96277849a547c9fa144a45f63a209f711bbdb7508a27dab34ea0d0ed431b22de` |
| Jabil DR8 / DR8+ | `5d0b525750cc8528600db5d312e1b27fd25ac227cd2685cb46f37f07c22c9f82` |
| FS OSFP800-DR8-B2 | `dd20880ce93d1a2a5ab5e438fb8bfbe937f7188142ce1db9bcb890ad4ab3e495` |
| Broadcom 85812-PB100 | `b85e1d561e6fe025d79aa58777f09db77033555cfdb680f062a86f3480eade3e` |

## 复核

在仓库根目录运行。离线模式只需 Python 3.9 或以上版本，依据独立转录的图 15-1 检查 CSV，并明确报告跳过的 PDF 检查。

```sh
shasum -a 256 -c reports/p1/SHA256SUMS
python3 -B -m unittest discover -s scripts/checks -p test_p1_interfaces.py -v
python3 scripts/checks/p1_interfaces.py
```

原文模式另需 Poppler 的 `pdftotext` 和上述两份完整标准 PDF。将 `SOURCE_DIR` 指向存放文件的目录。

```sh
python3 scripts/checks/p1_interfaces.py \
  --msa "$SOURCE_DIR/OSFP_Module_Specification_Rev5_22.pdf" \
  --oif "$SOURCE_DIR/OIF-CEI-06.0.pdf"
```

程序核验两份原件哈希，仅自动解析 MSA 表 15-2。OIF 公式由人工核对后写入脚本，脚本用十进制定点输入复算标称频点，列出的有限小数无取整误差。未计入时钟偏差、制造公差或测量不确定度。报告见[本次输出和退出码](../reports/p1/interfaces.log)。文件哈希或表格抽取变化时应回到原图核对。
