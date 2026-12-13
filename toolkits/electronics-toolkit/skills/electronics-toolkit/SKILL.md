---
name: electronics-toolkit
description: "模拟与数字电路、RLC 原理图、PCB 原理图与布局布线审查、制板前检查、示波器与 FPGA 波形、DSP 频谱、仿真和实测差异分析、电子与 DSP 实验报告结果讨论。"
---

# Electronics Toolkit

按问题选取对应资料。先用已有原图、网络表、工程、波形或读数，缺项只在影响结论时说明。普通概念题直接回答。

- 读图和偏置分析用[模拟电路](references/analog-razavi-gate.md)。绘制 RLC 教学原理图用[电路绘制](references/rlc-circuit-drawing-generator.md)。
- PCB 从原理图核查、封装、布局布线到生产文件检查用[PCB 工作流](references/pcb.md)。明确区分截图可见问题和实际运行过的规则检查。
- 示波器、仿真、时序或实测偏差先用[波形分析](references/waveforms.md)。按需补查[电路与 FPGA](references/electronics.md)或[采样与频谱](references/dsp.md)。读数表和图片冲突时回到原记录，保留单位与工况。
- [实验现象归因](references/analysis.md)与报告讨论按“观察到什么、哪个机制能解释、怎样交叉核对”组织。已有分析只做定点修订，遵守用户指定的公式、图注、颜色和范围。
