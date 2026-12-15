# skill-toolkits for college life

[English](README.en.md) · [更新记录](CHANGELOG.md) · [组件来源](THIRD_PARTY.md)

六个面向大学学习、科研和创作的 AI Agent 插件。每个插件包含一个以中文编写的 Skill，可独立安装。

| Toolkit | 主要功能 |
| --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | 讲解概念和习题，梳理解题步骤与错因，按课程资料整理题库、安排复习，提炼文献检索词。 |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | 分析模拟与数字电路，审查 PCB 布局布线，解读示波器波形、FPGA 时序和 DSP 频谱，排查仿真与实测的差异。 |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | 绘制论文和实验图表，核对坐标、单位与误差标注，制作组会和答辩用的 PowerPoint 或 Beamer 幻灯片。 |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | 起草技术文档，修改论文和实验报告，校对中文表达，检查术语、数据与论证是否一致。 |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | 整理项目文件，结合代码、配置和 Git 历史梳理项目进度，修改并测试代码，编写 Jupyter Notebook。 |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | 用 Remotion 制作和渲染动画，审阅网页布局，设计视频封面，按镜头时长撰写旁白。 |

## 安装

[下载源码](https://github.com/Mantou-Arnold/research-toolkits/archive/refs/heads/main.zip)并解压，或克隆仓库。根据客户端支持的格式选择一种安装方式。

- **Agent Skills** — 将 `toolkits/<name>-toolkit/skills/` 下的工具包文件夹完整复制到客户端的技能目录，保留目录结构，只注册顶层 Skill。
- **插件 ZIP** — 使用 Python 3.9 或更高版本，在仓库根目录运行 `python pack.py <name>`。将 `<name>` 换成表中工具包名称的小写形式。省略名称可打包全部六个插件。将 `dist/` 中的 ZIP 导入支持根目录含 `plugin.json` 和 `skills/` 的客户端。

## 反馈

欢迎在 [Issues](https://github.com/Mantou-Arnold/research-toolkits/issues) 中注明工具包名称、预期效果和实际结果。发布前请移除个人信息。

[打包与检查](pack.py) · [波形计算示例](examples/wave_demo.py) · [MIT 许可](LICENSE) · [第三方许可](THIRD_PARTY.md)
