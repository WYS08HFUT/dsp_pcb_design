# 800G OSFP DR8 工程状态

更新于 2027-01-02，UTC+08:00。本记录针对 KiCad 10 的模块板工作流。

| 项目 | 状态 |
|---|---|
| 当前阶段 | **BLOCKED: P1**，P2 至 P8 均未执行 |
| 实际工程路径 | 仓库根目录 `.`，尚无正式 `hw/osfp.kicad_pro`、原理图或 PCB。`build/p0/` 仅为本机工具测试目录 |
| KiCad CLI | 10.0.9，`/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli` |
| pcbnew | 10.0.9，`/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/lib/python3.9/site-packages/pcbnew.py`，使用该安装捆绑的 Python 3.9.13 |
| 最后通过闸门 | P0 工具能力，见[实测摘要](../reports/p0/20261231-r3/summary.json)、[原生 DRC](../reports/p0/20261231-r3/drc.json)、[原生 ERC](../reports/p0/20261231-r3/erc.json)与[钻孔测试](../reports/p0/20261231-r3/fixture_drill.txt) |
| 下一步唯一动作 | 取得下列正式条款和项目选型资料，在 P1 逐项复核 [A-1、A-3、A-7](spec.md) |

## BLOCKED: P1

**当前目标**　锁定光电接口、通道合规点和机械边界。

**缺失/冲突**　IEEE 正文未取得。多种成品均标称 800G DR8，却使用不同插座和端口分组。缺项目选定光引擎、内部参考设计、主机要求和结构图。MSA 允许多种壳体、卡缘轮廓与温级。

**影响范围**　光纤次序、器件互连、信道预算、功耗等级、板框、孔位和限高未定，不能进入 P2。未建立正式库件、网表或板文件。

**已执行与证据**　[来源记录](references.md)列有版本、访问结果、页码和提取字段。已核对 MSA 图 3-21 至 3-25、图 15-1、表 15-1 至 15-8 和 OIF §25 等。原文模式核对 60 个触点，7 个异常测试均符合预期，命令和退出码 0 见[检查记录](../reports/p1/interfaces.log)。这些检查只覆盖资料一致性和公式复算。

**2027-01-02 器件核对**　[架构比较](pam4-candidates.md)和[12 份原件的索引](../reports/p1/pam4-sources.csv)记录了驱动集成差异、符号率、封装版本和停产风险。五组优先资料均缺完整引脚及供电设计依据。原始 PDF 保留在本机。尚未取得选定光引擎配套的电气与机械资料。

**已保留状态**　P0 的 `20261231-r3` 测试数据保留在本机。原始终端日志、测试工程和导出物不随本稿发布。已对原始 41 项运行 `shasum -a 256 -c reports/p0/20261231-r3/SHA256SUMS`，退出 0。随稿文件可用[独立清单](../reports/p1/SHA256SUMS)复核。

**为什么不能替代**　MSA 给卡缘触点与外包络，成品手册给主机接口。两者都无法确定裸片焊盘、内部连接或装配尺寸。OIF 参考预算、搜索摘要和会议稿不能为 IEEE 合规签核。

**需要项目方和器件厂商提供的最小输入**

1. 能查阅的 IEEE Std 802.3 基准版及 802.3df-2024、802.3ck-2022 正式相关页，含修订后的 Clause 124、Annex 120G、引用表格和图注。确认本项目适用的合规版本、测试点和主机运行模式。
2. 目标光引擎或模块的完整型号、带版本的器件资料和内部参考设计。明确 MDI、波长、纤序、主机与模块的通道边界和各内部接口预算。后续建库还需 DSP/CDR、驱动、TIA、光器件、MCU 和电源器件的实际集成方案、封装图、引脚表和供电要求。
3. 与该型号匹配的壳体、光口和散热装配图，含定位基准、螺柱和绝缘、两面限高及禁布。确认主机功率上限、壳温等级、散热条件、CMIS 版本和上电要求。受限资料可在授权工作区查阅，无需上传到公开仓库。

**可选路径**　有既定光引擎时直接按其参考设计核对，可减少重复选型。若尚未选型，可先以单 MPO-16/APC 或双 MPO-12/APC 方案比较主机与布线兼容性，再取得对应供应商资料。两条路径均需完成标准核对。

**解除条件**　回到 P1，按实际版本填写三张表的缺项、查明冲突并记录来源。全部锁定后才能进入 P2。后续还需板厂对低损耗材料、12 层、3 阶 HDI 和 1.00 mm 级叠层组合的书面确认，以及最终板的 ERC、DRC、SI/PI、热、实测与评审证据。P8 未通过，无可送厂包。

## P0 实测边界

在 KiCad 自带 Arduino Nano 模板副本上执行下列命令。两条命令均退出 0，未使用 `--exit-code-violations`。输入 PCB 的 SHA-256 为 `7b35086e8d679468151367b7d9f310a78862b7c395309b29039c16a5174d0129`，原理图为 `5f4012cee5f7186c0ee6020d0b7a0ca0509c26d74adf896268449bf81715f4c7`。

```sh
kicad-cli sch erc --format json --severity-all -o reports/p0/20261231-r3/erc.json build/p0/20261231-r3/Arduino_Nano/Arduino_Nano.kicad_sch
kicad-cli pcb drc --format json --severity-all --schematic-parity --refill-zones -o reports/p0/20261231-r3/drc.json build/p0/20261231-r3/Arduino_Nano/Arduino_Nano.kicad_pcb
```

模板 ERC 有 4 个电源引脚错误、23 个孤立引脚标签警告。DRC 有 11 个警告、2 个未连接错误、0 个原理图一致性问题。模板的忽略项保留在原始 JSON 内。另一份独立四层试件的两处背钻分别导出两种同刀径同坐标的文件名，后续出图需核对映射，避免重复加工。以上结果只说明工具可运行。完整环境矩阵和记录在本机 `docs/env.md` 与 `reports/p0/20261231-r3/terminal.log`。
