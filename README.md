# Research Toolkits

**六个中文 AI 工具包，陪你从第一道习题做到最后一页答辩。**

中文 · [English](#english) · [快速开始](#快速开始) · [来源与许可](THIRD_PARTY.md)

我把自己在电子信息课程、论文阅读和实验里经常重复的要求，整理成了六个可以单独使用的工具包。每个包有一份简短的 `SKILL.md`，再按任务读取对应方法。可以只用一个，也可以直接翻开里面的 Markdown，挑走适合自己的部分。

## 先试一个问题

> 我发现远处车辆的雷达点越来越少，想查论文，又不知道这个现象叫什么。帮我把它拆成两个能区分的问题，给一条英文检索式。

[Learning Toolkit](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) 会引导助手区分「角分辨率限制下，同一辆车覆盖的角度单元变少」和「回波变弱后，更多测量过不了检测门限」。可以先查下面这组词，再用距离分段的点数和回波强度检验两种解释。

```text
("automotive radar" OR "4D radar") AND ("point density" OR "point cloud sparsity")
AND ("angular resolution" OR "detection threshold")
```

想自己推一遍，可以接着说「当我的导师，每轮只问一个问题」。想直接看解答，随时说「直接讲」。

## 六个工具包

| 工具包 | 适用场景 | 可以直接试的请求 |
| --- | --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | 备考、例题、科研检索、模拟口试 | 用三道题教我频率抽取 FFT，每题少给一步提示。 |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | 模拟电路、RLC 图、仿真前检查 | 先按节点核对连接，再判断这个放大级的增益符号。 |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | 论文图、组会、答辩、Beamer | 把实验结果讲成八分钟组会，标明每张图支持哪个判断。 |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | 技术文档、报告改写 | 压缩这段结果讨论，保留单位、测量条件和因果方向。 |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | 目录整理、代码维护、Notebook | 列出可再生成的缓存，保护原始数据，先给预览。 |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | 分镜、配音、封面、网页审阅 | 把这段原理讲解拆成 30 秒分镜，标出字幕和转场位置。 |

## 快速开始

**直接阅读**　点开上表任一入口，把需要的段落和自己的材料一起交给助手。普通聊天窗口无法自动读取仓库中的相对路径，遇到引用时一并提供对应文件。

**本地使用**　支持 Agent Skills 的客户端可将所需的 `toolkits/<名称>/skills/<名称>/` 整个目录复制到客户端的技能目录，保留 `references/`。同名目录已存在时先比较版本。

**打包使用**　使用 Python 3.9 或更高版本。打包只用标准库，输出在 `dist/`。

```bash
git clone https://github.com/Mantou-Arnold/research-toolkits.git
cd research-toolkits
python pack.py --check
python pack.py learning
```

将 `learning` 换成 `electronics`、`scientific`、`writing`、`project` 或 `creative` 即可单独打包。运行 `python pack.py` 可生成全部六个包。ZIP 根目录包含 `plugin.json` 和 `skills/`，供支持该格式的客户端使用。

## 公开版的范围

- 公开版保留六个工作流入口，附带有许可的组件和简版指南。电子电路、创作等部分提供推理与制作流程。语音引擎、电路绘图程序和前端素材库需另行准备。
- 打包检查覆盖入口名称、入口引用、Python 语法、JSON 和压缩包完整性。运行具体任务所需的 Python 依赖、LaTeX、渲染器或模型服务取决于对应组件和本地环境。
- 建议先用一份小样本验证。欢迎在 [Issues](https://github.com/Mantou-Arnold/research-toolkits/issues) 留下脱敏后的输入、预期结果和实际偏差。

## English

Six Chinese-first AI toolkits for studying, electronics, scientific presentations, writing, project maintenance and creative work. Start with a linked `SKILL.md` above. Copy its whole skill directory to a compatible client, or run `python pack.py learning` to build one plugin archive. Python 3.9+ is sufficient for packaging. Individual workflows may need additional tools.

Original material is available under the [MIT License](LICENSE). Bundled components retain their [own licenses](THIRD_PARTY.md).
