# skill-toolkits for college life

[简体中文](README.md) · [Changelog](CHANGELOG.md) · [Credits](THIRD_PARTY.md)

Six independently installable AI agent plugins for university coursework, research and creative projects. Each plugin contains one skill with instructions primarily in Chinese.

| Toolkit | Features |
| --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | Explains concepts and worked solutions, identifies mistakes, builds practice sets and revision plans from course materials, and suggests search terms for literature reviews. |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | Analyzes analog and digital circuits, reviews PCB layouts and routing, interprets oscilloscope traces, FPGA timing diagrams and DSP spectra, and investigates discrepancies between simulations and measurements. |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | Creates publication figures, checks axes, units and error bars, and prepares PowerPoint or Beamer slides for lab meetings and thesis defenses. |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | Drafts technical documentation, revises papers and lab reports, proofreads Chinese prose, and checks terminology and claims against the data. |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | Organizes files, traces project history through code, configuration and Git commits, tests code changes, and builds Jupyter notebooks. |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | Builds and renders animations with Remotion, reviews web layouts, designs video thumbnails, and writes narration timed to each shot. |

## Installation

[Download the source](https://github.com/Mantou-Arnold/research-toolkits/archive/refs/heads/main.zip) or clone this repository.

- **Agent Skills** — Copy the toolkit folder inside `toolkits/<name>-toolkit/skills/` into your client’s skills directory. Keep its contents intact and register only the top-level skill.
- **Plugin ZIP** — With Python 3.9 or later, run `python pack.py <name>` from the repository root. Use the lowercase name from the table. Omit the name to build all six plugins. Import the ZIP from `dist/` into a client that supports archives with `plugin.json` and `skills/` at the root.

## Feedback

[Report an issue](https://github.com/Mantou-Arnold/research-toolkits/issues) with the toolkit name, what you expected and what happened. Remove any private information before posting.

[Packaging and checks](pack.py) · [Waveform example](examples/wave_demo.py) · [MIT license](LICENSE) · [Third-party licenses](THIRD_PARTY.md)
