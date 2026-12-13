# 1.1.0 · 2026-12-14

[中文首页](README.md) · [English](README.en.md) · [1.0 baseline](https://github.com/Mantou-Arnold/research-toolkits/tree/73430597ae3936abe6ae818fbb1a025d658d2c39)

## GitHub 公开版 / Public edition

六个入口保持独立。按 Git 保存的文件内容计，工具包目录合计减小 **5.9%**。Writing 移除两套重复指令，Learning 与 Electronics 把节省的部分空间用于题目训练和实测分析。

Six entry points remain. The public toolkit payload shrank by **5.9%**. Most of the reduction came from Writing and Project. Learning and Electronics gained executable features.

| Toolkit | 文件 / Files | 字节 / Bytes |
| --- | ---: | ---: |
| creative | 6 → 4 | 2,239 → 3,013 |
| electronics | 4 → 10 | 2,006 → 15,565 |
| learning | 31 → 29 | 202,000 → 242,860 |
| project | 18 → 14 | 47,058 → 30,391 |
| scientific | 21 → 20 | 102,881 → 100,803 |
| writing | 10 → 2 | 62,883 → 1,758 |
| **Total** | **90 → 79** | **419,067 → 394,390** |

仅统计 `toolkits/` 的未压缩文件。可在两个版本分别执行下列命令复核。统计不含首页、测试、示例或构建产物。文件大小无法直接换算为对话开销。

Run this at each revision to reproduce the public totals. Counts exclude root documentation, tests, examples and build artifacts. They measure stored files, not tokens or runtime.

```bash
python -c "import subprocess as s; a=s.check_output(['git','ls-tree','-rl','HEAD','toolkits/']).splitlines(); print(len(a),sum(int(x.split()[3]) for x in a))"
```

## 主要变化 / Highlights

- **Learning** · 单题直接讲。按需启用 [Exam Cram Coach 6.0.0](https://github.com/ZeKaiNie/universal-examprep-skill/tree/5a9e16c03e220d5d1a1e8117509a75950f86dccb/skills/universal-exam-cram-coach)。Problem-first lessons link exercises to lecture material, consolidate duplicates, suggest variants and track mistake causes.
- **Electronics** · 整合 PCB、实验归因、FPGA 时序和频谱分析。The new [CSV demo](examples/wave_demo.py) verifies six measurements using a known sinusoid. Board checks rely on your CAD project and vendor limits.
- **Writing** · 去掉整套 Humanizer 和 Docs Style 副本。One short guide now handles scoped edits, attribution, units and causal wording.
- **Project** · 目标和编码原则归入入口，保留 Notebook 模板。Use source, configuration and relevant Git history to resume work.
- **Scientific** · PPTX 与 Beamer 共用演示流程，绘图单独加载。Presentation planning is shared across formats. Plotting stays separate.
- **Creative** · 移除独立配音和封面指南。The public package keeps compact animation and visual checks, with links to upstream resources.

## 上游核对 / Upstream review

本次按实际用到的组件比对，仓库整体版本变化不一定需要替换内部文件。Revisions below identify the sources reviewed, including components available only in the personal edition.

| Sources | Review |
| --- | --- |
| [Exam coach](https://github.com/ZeKaiNie/universal-examprep-skill/tree/5a9e16c03e220d5d1a1e8117509a75950f86dccb) | V6 integrated into both editions. |
| [Remotion](https://github.com/remotion-dev/skills/tree/95b307d6c8b2de01548b5c8f8a1e396c18c83bbd) · [Taste](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0) | Selected Remotion 4.0.549 references in the personal package. Adapted visual review ideas from Taste 2.5.1. No automatic stop hook. |
| [Good Learning](https://github.com/yoli-mi/good-learning/tree/1255c4d7f0b602901100d29d85235ad2537eec31) · [Notebook](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook) | Retained matching components and existing package-specific path adjustments. |
| [Scientific skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368) · [Academic](https://github.com/Faust-Donf/beamer-academic/tree/788e125b0eb2e84b01a97819b443f0bd3ceaa836) · [Beamer](https://github.com/Noi1r/beamer-skill/tree/f3d62c07f775530eddb13d435b91a9a86e7c9049) · [PPT Master](https://github.com/hugohe3/ppt-master/tree/0bb7e2ca8849a483126c0900da855df4a62e9517) | Selected templates, styles and figure resources already matched. |
| [Analog](https://github.com/LouiShark/analog-razavi-gate/tree/c4e75da8f42c83ceb7c01dbbde9382ceeb78ae55) · [Circuits](https://github.com/dmccreary/circuits/tree/24006d53767e79318cbb78cf84087d24eb8e7e6c) | Core references matched. The public distribution uses compact guides. |

## 个人完整版 / Personal edition

独立统计六个已安装包的更新前后清单，含插件兼容清单和私有参考资源，不计独立插件。此表不能用于推算公开仓库的降幅。

These separate figures cover six personal plugin inventories, including compatibility metadata and additional resources. The standalone lab plugin is excluded from both sides.

| Toolkit | 文件 / Files | 字节 / Bytes |
| --- | ---: | ---: |
| creative | 201 → 57 | 3,729,451 → 835,365 |
| electronics | 18 → 24 | 76,201 → 89,612 |
| writing | 12 → 3 | 80,720 → 2,925 |
| project | 22 → 18 | 80,053 → 60,927 |
| learning | 33 → 30 | 255,556 → 243,913 |
| scientific | 67 → 40 | 830,403 → 332,422 |
| **Total** | **353 → 172** | **5,052,384 → 1,565,164** |

## 验证 / Verification

六包通过结构检查和压缩包校验。波形示例与四项边界测试通过。临考教练上游套件 83 项通过，4 项因缺少 PDF 依赖跳过。

All six package checks and archive checks passed. The waveform demo and four unit tests passed. The upstream coach suite had 83 passes and four skips due to unavailable pypdf and pypdfium2. External rendering and physical hardware were outside this test run.
