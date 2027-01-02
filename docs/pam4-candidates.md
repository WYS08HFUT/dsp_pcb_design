# 800G OSFP DR8 的 DSP 与光前端选型

2027-01-02 · **BLOCKED: P1** · [项目规格](spec.md) · [原件版本、页码与 SHA-256](../reports/p1/pam4-sources.csv)

**建议先向光引擎厂核对 MxL93682 直驱方案。** 若选用分立 PIN 阵列，先评估一颗八通道 MxL9168 或两颗四通道 MxL9164。若已有封装好的接收组件，先查内部是否已含 TIA。只有当目标 EML 需要独立驱动时，再评估无集成驱动的 MxL93683。以上为询证顺序，尚无厂商确认这些器件可互连。

## 通道与功能边界

每个方向 8 路。项目单路线路速率为 106.25 Gb/s，PAM4 每符号 2 bit，得到 53.125 GBd 和 26.5625 GHz 奈奎斯特频率。筛选时分别看线路速率、符号率、模拟带宽。**112 GBd** 对应 224 Gb/s 原始比特率，不能由该标称值推断 53.125 GBd 下的噪声或灵敏度。[接口复算](../reports/p1/interfaces.log) · [MaxLinear 产品表，第 1 页](https://www.maxlinear.com/Document/index?id=23304&languageid=1033&partnumber=MxL9168&type=Product+Flyers)

下图表示模块视角的候选功能。发射两支互斥，接收按分立 PIN 方案示意。图中不分配球号、通道顺序或光纤位置。

```mermaid
flowchart LR
    H["OSFP 主机侧 TX ×8"] --> A["方案 A · MxL93682 内置驱动"]
    H --> B["方案 B · MxL93683"]
    B --> D["外置线性驱动 ×8 路"]
    A --> E["EML ×8 路"]
    D --> E
    E --> F["发射光纤 ×8"]
    R["接收光纤 ×8"] --> P["PIN ×8 路"]
    P --> T["TIA · 1×8 或 2×4"]
    T --> S["所选同一颗 DSP 的接收端"]
    S --> O["OSFP 主机侧 RX ×8"]
```

| 架构候选 | 资料能确认的范围 | 尚需验证 |
|---|---|---|
| A · MXL93682-PV-T | 电侧和光侧各 8 路，支持 DR8，集成 TOSA 驱动。优先评估 EML 或硅光直驱。[023PBR00，第 1–3 页，图 1、表 1](https://www.maxlinear.com/pb/mxl93682_mxl93683_%20product%20brief_023pbr00.pdf) | 选定发射组件、调制摆幅、负载、端接及偏置。直驱没有解决激光器供电、光功率监控和故障关断 |
| B · MXL93683-PV-T | 同一简报第 2 页明说省去光侧输出驱动，第 3 页给出单独订货号。[产品参数](https://www.maxlinear.com/product/infrastructure/wired-infrastructure/data-center-connectivity/pam4-dsps/mxl93683) | 按实际接口定外置驱动。核实源端摆幅与共模、驱动器输入范围、耦合位置和两段互连损耗 |
| 直驱备选 · BCM87802 | 8 对 8，支持 EML、硅光直驱，示例接收端有外部 TIA，列出 156.25 MHz 参考时钟、I²C、JTAG。[87802-PB100，第 1–2 页，图 1–2](https://docs.broadcom.com/doc/87802-PB) | 简报将 800GbE 模式速率写成 106 Gb/s、53 GBd，需确认精确工作点及现有固件支持。不能把该时钟值移给 MaxLinear |
| 硅光集成备选 · Perseus MV-CD422 | 系列有四路和八路配置，集成 TIA 和面向 VCSEL、硅光 PIC 的线性驱动。[2023 年 11 月简报，第 1 页](https://cn.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-perseus-pam4-dsp-product-brief.pdf) | 确认八路订货号、单模 DR8 适配及 PD 互连。简报未确认 EML 直驱，不预置额外 TIA |

### 封装与接收器

[2021 年预览版，第 1、3 页](https://www.maxlinear.com/pb/mxl93682_mxl93683_pb.pdf)给出 12 × 12 mm 和 AP-T 后缀。[2026 年简报，第 1、3 页](https://www.maxlinear.com/pb/mxl93682_mxl93683_%20product%20brief_023pbr00.pdf)改为 12 × 13 mm、PV-T、FC-FBGA。[MxL93682 产品页](https://www.maxlinear.com/product/infrastructure/wired-infrastructure/data-center-connectivity/pam4-dsps/mxl93682)的规格表也为 12 × 13 mm，描述仍沿用旧尺寸和 DFE 表述。新版简报列 CTLE、多抽头 FFE 和反射消除，未明确 DFE。OSFP、QSFP-DD800 指模块外形。建库前须核对该订货号的封装图、球位表、A1 方向和推荐焊盘。

| 接收候选 | 选型依据 | 具体风险 |
|---|---|---|
| 1 × [MXL9168-A7-W](https://www.maxlinear.com/product/infrastructure/wired-infrastructure/data-center-connectivity/tias/mxl9168) 或 2 × [MXL9164-A7-W](https://www.maxlinear.com/product/infrastructure/wired-infrastructure/data-center-connectivity/tias/mxl9164) | 产品页标 Active，56 GBd 类，裸片，输入间距 250 μm，3.3 V，支持 I²C、PD 偏置及 RSSI。典型功耗分别为 1.6 W 或 2 × 0.8 W | 先按单阵列或分组封装核对 PD 几何、键合寄生、控制地址。9168 网页表格与特性列表分别写 38 和 39 GHz，须以对应版本完整手册复核。典型功耗不用于热签核 |
| [MxL9174](https://www.maxlinear.com/product/infrastructure/wired-infrastructure/data-center-connectivity/tias/mxl9174) | 四通道，厂商标 112 GBd | 留作高速一代架构参考。需证明目标速率下的增益、带宽及噪声适配 |
| 4 × [MACOM MATA-39224 系列](https://www.macom.com/products/product-detail/MATA-39224) | 双通道 56 GBd 裸片，有 AGC，3.135 V 时典型 248 mW/路 | 网页标题和参数写 MATA-39224，正文写 MATA-39224A，需核对订货后缀与手册 |

### Renesas 的五款历史参考

以下产品页均显示 **Obsolete**。短版手册提供框图，用于识别功能和设计问题。没有将这些料号列入新板 BOM。

| 型号与产品状态 | 公开资料与可复用信息 |
|---|---|
| [HXT45411-3](https://www.renesas.com/en/products/hxt45411-3)、[HXT45411-4](https://www.renesas.com/en/products/hxt45411-4) | 四通道，差分输入和单端输出，最高 56 GBd，2.0 Vpp，带宽大于 45 GHz，含 Bias-T、扼流圈及 RF 输入输出隔直。每路分别为 250 和 200 mW。八路按两种标称值复算为 2.0 和 1.6 W，仅含驱动部分。[X0116015 第 1 页](https://www.renesas.com/en/document/sds/hxt45411-3-short-form-datasheet) · [X0116016 第 1 页](https://www.renesas.com/en/document/sds/hxt45411-4-short-form-datasheet) |
| [HXT45111-3](https://www.renesas.com/en/products/hxt45111-3)、[HXT45111-4](https://www.renesas.com/en/products/hxt45111-4) | 单通道，功耗分别为 250 和 200 mW，可对照单路与阵列的偏置和耦合方式。[X0116013 第 1 页](https://www.renesas.com/en/document/sds/hxt45111-3-short-form-datasheet) · [X0116014 第 1 页](https://www.renesas.com/en/document/sds/hxt45111-4-short-form-datasheet) |
| [HXR45400](https://www.renesas.com/en/products/hxr45400) | 四路 PIN 输入、差分输出，3.3 V 或低功耗 2.9 V，带 RSSI、LOS、Rx Disable 和 I²C。DNJ 为 1.365 × 3.365 mm 裸片，EVB 为评估板。短版最低 158 mW/路，产品页最低 175 mW/路，工作条件待核。完整数据表入口要求登录。[Rev 1.01 第 1 页，图 1](https://www.renesas.com/en/document/sds/hxr45400-short-form-datasheet) |

[Renesas CQ-20-07，第 2 页](https://www.renesas.com/en/document/eln/pdn-cq-20-07-end-life-eol-process-select-part-numbers?r=1400856)列出 DNU，曾指向 DNJ 作为替代。现产品页两个后缀均已停产。通知中的末次交货日仅适用于表内料号。外置 EML 驱动可另询 [MACOM MAOM-005421](https://www.macom.com/products/product-detail/MAOM-005421)，但参数表最高值写 53 GBd，在确认覆盖 53.125 GBd 和容差之前不能采用。

## 其他资料能验证什么

| 资料 | 用途与限制 |
|---|---|
| [Amphenol OP13LD8-005D-3 Rev 2.0，第 1–3 页](https://cdn.amphenol-cs.com/media/wysiwyg/files/documentation/datasheet/transceivers/op13ld8-005d-3-800g-lpo.pdf) | 500 m 单模、MPO-16/APC、标称 1310 nm。该 LPO 实例要求主机 FEC，引用 CEI-112G-LINEAR-PAM4。其功耗与线性链路要求不移入重定时方案 |
| [Marvell Alaska A MV-CHA180C0C，第 1 页](https://cn.marvell.com/content/dam/marvell/en/public-collateral/phys-transceivers/marvell-alaska-a-800g-pam4-dsp-product-brief.pdf) | 8 路主机侧和 8 路线路侧 AEC 重定时器，用于了解电气诊断。无法据此连接 EML 或 PD |
| [傲科 AD1528TD](https://aluksen.com/pho/92.html) | 厂商明确给出 DR8 八路硅光调制器，可研究 MZM 发射方案。另一个线索 AL112-DR4-R 未找到可核对的原厂资料。即使为四路 200G，也欠缺到八路 100G 的通道映射 |
| [VLSI 2024 会议日程，第 45 页 C14.5](https://archive.vlsisymposium.org/24web/wp-content/uploads/2022/05/AdvanceProgram-6-14-combined.pdf#page=45) | 摘要说明八路 100G 收发器可有不同驱动版本。不能将论文中某一版的输出指标套用到 Perseus 订货号 |
| [800G-EPCD，c97c664](https://github.com/v-er/800G-EPCD/tree/c97c664c890a4c725ecf8dd02c08138489607168) | 当前阶段聚焦 IHP SG13G2 的 TIA 与共射共基驱动器芯片设计，可参考模拟前端验证思路 |
| [eLPO 参数，bbfdfc0](https://github.com/ZenHatesCoding/eLPO_codex/blob/bbfdfc0deaac891d4a1ecfca02b729ab70b9157f/docs/parameters.md) 与 [模型限制](https://github.com/ZenHatesCoding/eLPO_codex/blob/bbfdfc0deaac891d4a1ecfca02b729ab70b9157f/docs/status.md) | 默认 106.25 Gb/s、53.125 GBd，与速率目标相符。MZM 行为模型、拟合损耗和占位均衡参数只适于探索。未运行该项目，未采用其 28 dB 假设作 C2M 预算 |

## 向厂商索取的最小资料

1. **优先锁定光引擎和主机。** 取得具体订货号、驱动与 TIA 集成边界、兼容 DSP 清单、端口分组和 MDI 图。确认单 800G 或双 400G、连接器方向与纤序、波长范围、外壳和散热装配图。对照 [P1 条件](state.md)核对正式 IEEE 条款。
2. **再核对电气互连。** 按方向取得主机到 DSP、DSP 到发射组件、接收组件到 DSP 的参考原理图、测试点、摆幅、共模、端接、耦合、容许损耗、串扰和偏斜，以及封装和互连模型。外置 TIA 需 PD 电容、偏压、焊盘坐标和键合限制。不要将主机损耗能力当作内部预算。
3. **建库前取得完整接口资料。** 逐项核对 BGA 球号或裸片焊盘、供电与地、NC 和保留脚、封装图、各轨上下限与峰值电流、时序、复位、去耦和热参数。MxL9368x 第 1–2 页给出 MCU 到 DSP 的 SPI/I²C、DSP 到 Flash 的 SPI、DSP 到 TIA 的 I²C 和晶体或参考时钟接口。仍需确认具体模式、控制权、逻辑电平、地址、上拉、启动及固件要求。主机 CMIS 管理接口单独核对。

**证据范围**　本轮逐份检查五组优先资料。均未提供可直接建库的完整编号引脚表和配套供电、封装资料。原件索引仅含本次成功下载的 12 份 PDF，网页状态按核对日记录，Active 不保证库存或交期。在线查阅的 Amphenol 文件、会议摘要和开源项目另附原始链接。原件保留在本地，未公开分发。
