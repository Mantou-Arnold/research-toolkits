# Research Toolkits

**从示波器上的一条曲线，到答辩里的一张图。** 六个可独立使用的中文 AI 工具包，覆盖电子工程学习、实验、研究与表达。

简体中文 · [English](README.en.md) · [1.1 更新与精简记录](CHANGELOG.md) · [来源与许可](THIRD_PARTY.md)

## 一分钟试用

先跑一段可核对结果的波形分析。需要 Git 和 Python 3.9+，示例只用标准库，无需模型密钥或 GPU。

```bash
git clone https://github.com/Mantou-Arnold/research-toolkits.git
cd research-toolkits
python examples/wave_demo.py
```

[示例](examples/wave_demo.py) 临时生成 1,000 个样本，采样率 10 kHz，信号为 $x(t)=2+3\sin(2\pi\cdot100t)$ V。脚本调用工具包里的计算程序，逐项与理论值核对，结束后自动清理示例 CSV。

| 量 | 预期结果 | 读数含义 |
| --- | ---: | --- |
| 均值 | 2 V | 直流偏置 |
| 峰峰值 | 6 V | 最大值减最小值 |
| 有效值 | 2.9155 V | 含直流分量 |
| 交流有效值 | 2.1213 V | 去掉均值后计算 |
| 上穿频率 | 100 Hz | 根据多个完整周期估计 |

同一条波形出现两个有效值时，先检查仪表是否去除了直流。把这个问题交给 [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/references/waveforms.md)，再结合仪器耦合方式和实际测点解释差异。

**换成自己的数据**　准备首行是列名的 CSV，时间以秒计，样本等间隔。将命令里的文件名、时间列和电压列替换成自己的值。

```bash
python toolkits/electronics-toolkit/skills/electronics-toolkit/references/wave_stats.py trace.csv time CH1
```

采样间隔与中位数相差超过 1% 时程序会拒绝计算。上穿法适合稳定单周期波形，周期不足或不稳定时频率可能返回 `null`。多音与噪声信号请结合频谱分析。PCB 审阅另见[设计到投板检查](toolkits/electronics-toolkit/skills/electronics-toolkit/references/pcb.md)，实际 ERC、DRC 和制造规则由项目工具与板厂决定。

## 按任务选一个入口

| 工具包 | 适用任务 | 可以直接试的请求 |
| --- | --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | 备考、科研检索与口试 | 远处雷达点越来越少。给我两个可能的机制、检索词和一个能区分它们的观测。 |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | 电路、PCB、实测与仿真 | 沿着时钟线追踪回流路径，把截图能看出的问题和需要叠层确认的问题分开。 |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | 科研图、组会与答辩 | 把结果整理成 8 分钟组会，指出每张图支持的判断，保留单位和样本量。 |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | 中文改稿与技术说明 | 只改结果讨论，保留异常点、测量条件和因果方向，直接给终稿。 |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | Git、目录整理与 Notebook | 用相关提交解释输入形状的变化。先检查工作区，保留本地修改。 |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | 动画、网页与封面 | 给 FFT 蝶形运算写一段 20 秒分镜，标出转场帧和每个数的来源。 |

## 三种使用方式

1. **直接阅读。** 点击上表查看对应的 `SKILL.md`。在普通聊天中，粘贴需要的段落和材料。助手读不到本地文件时，一并提供所引用的指南。
2. **作为技能使用。** 把 `toolkits/<名称>/skills/<名称>/` 整个目录复制到支持 Agent Skills 的客户端技能目录。以学习为例，复制 [learning-toolkit](toolkits/learning-toolkit/skills/learning-toolkit)，保留内部目录结构。只注册顶层入口，组件留给入口按需读取。
3. **生成插件包。** 在项目根目录运行下列命令。前两行分别检查包结构、运行波形单测。后两行分别打包 Electronics、打包全部六个。输出位于 `dist/`，ZIP 根目录包含 `plugin.json` 和 `skills/`。导入前确认客户端支持此格式。

```bash
python pack.py --check
python -m unittest discover -s tests
python pack.py electronics
python pack.py
```

可选名称为 `learning`、`electronics`、`scientific`、`writing`、`project`、`creative`。只想下载源码也可以[下载 ZIP](https://github.com/Mantou-Arnold/research-toolkits/archive/refs/heads/main.zip)。

## 怎样少做重复工作

- 只问一道题时直接讲。提供整门课资料并要求临考训练时，才进入按题串讲、错因标签和变式练习。模拟导师每次只追问一个问题。
- 先让 Electronics 核对数据，再让 Scientific 组织图表。最后交给 Writing 的是带单位与实验条件的原始结论，避免在多轮改稿中丢失事实。
- Project 从当前源码、配置和相关提交恢复线索。一次实验提交说明动机与验证结果，避免逐个脚本维护流水账。

## 范围与贡献

公开版保留六个工作流和可再分发的组件。部分电路、创作及绘图流程提供方法指南。具体 PDF 解析、TeX 编译、音视频渲染、EDA 检查依赖对应的本地软件或服务。工具包数据按文件体积统计，实际对话开销取决于客户端读取了哪些内容。

欢迎在 [Issues](https://github.com/Mantou-Arnold/research-toolkits/issues) 提供脱敏输入、预期与实际结果。提交修改前请运行上面的检查，涉及教学或写作规则时附上一组输入与期望行为。原创部分使用 [MIT](LICENSE)，第三方组件保留[各自许可](THIRD_PARTY.md)。
