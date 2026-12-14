# Research Toolkits

[English](README.en.md) · [更新记录](CHANGELOG.md) · [组件来源](THIRD_PARTY.md)

Research Toolkits 是一组面向 AI Agent 的中文插件，包含六个可以独立安装的 Skill，覆盖课程学习、电子实验、科研展示、写作、项目维护和创意制作。

我把平时反复告诉 Agent 的工作方法整理进了这六个入口。读论文时，我希望它帮我找到自己还叫不出名字的研究问题。改实验报告时，我希望它保留异常数据，分清实测现象和推测原因。几周后重新打开项目，我希望它能从代码和提交记录里找回线索，省去给每个脚本写说明的工夫。

## 六个 Skill 分别改变了什么？

| Skill | 交给 Agent 的任务 | 它会怎么做 |
| --- | --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | 学一个概念、准备考试、探索选题 | 单题直接讲。整门课复习时按题关联讲义；研究思路模糊时提炼检索词和可验证的假设。 |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | 读电路图、审查 PCB、解释波形 | 从节点和测点出发，沿信号路径找出最早的偏差，提出能区分不同原因的复测方法。 |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | 准备论文图、组会或答辩 | 先把每个判断对应到图表和数据，再按听众与时长安排内容，按需制作 PPTX 或 Beamer。 |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | 修改论文、实验报告或技术文档 | 按指定范围直接改稿，保留数字、单位、比较条件和因果方向。 |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | 接手已有项目、整理文件、编写 Notebook | 从实际入口、配置和相关 Git 记录恢复上下文，保护本地修改，用最小测试验证变更。 |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | 制作教学动画、设计页面和封面 | 把过程拆成时间点和画面，用计算结果驱动动画，按真实观看尺寸检查可读性。 |

## 从一个科研问题开始

> 我发现远处车辆的雷达点越来越少。这个现象该搜什么？先别推荐网络结构。

Learning 会先拆开两个可能同时存在的原因。

| 可能的原因 | 英文检索词 | 可以比较什么 |
| --- | --- | --- |
| 距离增大，同一辆车覆盖的角度单元变少 | angular resolution, range-dependent point density | 在车身尺寸和朝向接近时，比较目标占据的角度单元数。 |
| 回波减弱，更多测量落在检测门限以下 | radar detection threshold, low-SNR target detection | 有门限前数据时，比较相同目标区域内的信号强度和过门限比例。 |

这时可以继续说「当我的导师，每轮只追问一个问题」，也可以直接问「只有点云，没有原始张量，哪些判断还能验证？」。前者进入模拟口试，后者直接分析现有数据能提供哪些证据。

## 为什么只保留六个入口？

**让日常任务足够轻。** 一道题可以在当前对话里讲完。只有明确要求按课程资料持续训练时，才需要题库和学习记录。

**让专业方法按需出现。** 每个工具包用一份 `SKILL.md` 说明任务范围。Agent 可以根据当前问题继续读取 `references/` 中的指南、模板或脚本。只改一段结果讨论时，用不到整套科研演示流程。

**让项目本身保存进度。** 源码记录实现，配置记录实验条件，Git 记录变化。把关键动机写进提交说明，下一次就能从具体问题出发查证。

## 安装

从上表选择需要的工具包。[下载源码](https://github.com/Mantou-Arnold/research-toolkits/archive/refs/heads/main.zip)并解压，或克隆仓库。

- **支持 Agent Skills 的客户端**：以 Learning 为例，复制 [skills/learning-toolkit](toolkits/learning-toolkit/skills/learning-toolkit) 整个目录到客户端的技能目录。保留内部结构，只注册顶层入口。
- **支持插件 ZIP 的客户端**：在仓库根目录运行 `python pack.py learning`，导入 `dist/learning-toolkit.zip`。使用 Python 3.9+，省略名称可打包全部六个。客户端需支持根目录含 `plugin.json` 与 `skills/` 的插件格式。

安装后可以直接点名工具包，例如「用 Learning Toolkit 帮我把这个想法变成论文检索式」。自动匹配取决于客户端。仿真、编译、渲染等操作需要相应的软件和文件访问权限。

## 参与改进

欢迎在 [Issues](https://github.com/Mantou-Arnold/research-toolkits/issues) 贴一条脱敏后的真实请求，说明 Agent 在哪一步做错了、漏掉了什么，或者多做了什么。能用一句话解决的问题，优先把那句话写清楚。

[打包与检查](pack.py) · [波形计算示例](examples/wave_demo.py) · [MIT 许可](LICENSE) · [第三方许可](THIRD_PARTY.md)
