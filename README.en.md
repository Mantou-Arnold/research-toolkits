# Research Toolkits

[简体中文](README.md) · [Changelog](CHANGELOG.md) · [Credits](THIRD_PARTY.md)

Research Toolkits is a collection of six independently installable plugins for AI agents. Each plugin exposes one Chinese-first skill for studying, electronics, scientific presentations, writing, project maintenance or creative work.

I built these skills around instructions I kept repeating. When reading papers, I want help finding the name of a problem I can describe but can’t yet search for. When revising a lab report, I want the agent to keep the outliers and distinguish observations from possible causes. When I return to a project after a few weeks, I want it to pick up the trail from the code and commits.

## What does each skill change?

| Skill | Give the agent a task | How it approaches the work |
| --- | --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | Learn a concept, prepare for an exam or explore a research idea | Answers a single question directly, links practice problems to course notes, or turns a rough observation into search terms and testable hypotheses. |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | Read a schematic, review a PCB or explain a waveform | Traces the signal from one measurement point to the next, finds the first discrepancy and suggests a measurement that can distinguish competing explanations. |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | Prepare figures, a lab talk or a thesis defense | Pairs each claim with evidence, fits the narrative to the audience and time limit, and prepares PPTX or Beamer output as needed. |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | Revise a paper, lab report or technical guide | Edits the requested passage while preserving numbers, units, comparison conditions and the direction of causality. |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | Resume a project, organize files or build a notebook | Checks entry points, active configuration and relevant Git history, preserves local edits and tests the change. |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | Make a teaching animation, page or cover | Maps events to frames, drives technical animations from computed values and checks legibility at the intended viewing size. |

## Start with a research question

> I get fewer radar points on cars farther away. What should I search for? Hold off on suggesting network architectures.

Learning separates two mechanisms that could both contribute to the observation.

| Possible mechanism | Search terms | What to compare |
| --- | --- | --- |
| A distant car spans fewer angular bins. | angular resolution, range-dependent point density | Compare the angular bins occupied by vehicles of similar size and orientation. |
| Weaker returns fall below the detection threshold. | radar detection threshold, low-SNR target detection | With pre-threshold data, compare signal strength and the fraction of measurements that pass the threshold in each target region. |

You can follow up with “Act as my advisor and ask one question at a time” to practice defending a hypothesis. Or ask “I only have the point clouds. Which explanations can I still test?” for a direct assessment of your data.

## Why six entry points?

**Keep small tasks small.** A single question can stay in the chat. A course-wide question bank and progress records are useful when you ask for ongoing practice.

**Load specialist guidance on demand.** Each toolkit starts with a short `SKILL.md`. The agent can consult guides, templates and scripts in `references/` as the task requires. Revising a paragraph should take just the writing guidance.

**Let the project carry its history.** Code captures the implementation, configuration records experiment conditions and Git records changes. A sentence about the motivation in a commit message gives the next session a starting point.

## Installation

Choose a toolkit above and [download the source](https://github.com/Mantou-Arnold/research-toolkits/archive/refs/heads/main.zip) or clone this repository.

- **Agent Skills clients.** For Learning, copy the entire [skills/learning-toolkit](toolkits/learning-toolkit/skills/learning-toolkit) directory into your client’s skills folder. Keep its subdirectories intact and register only the top-level skill.
- **Plugin ZIP clients.** Run `python pack.py learning` from the repository root with Python 3.9+ and import `dist/learning-toolkit.zip`. Omit the toolkit name to build all six. Your client must accept archives with `plugin.json` and `skills/` at the root.

Try “Use Learning Toolkit to turn this idea into a literature search query.” Automatic selection depends on the client. Most instructions are in Chinese. You can request an English response. Simulation, compilation and rendering require the corresponding software and file access.

## Contributing

[Share a sanitized request](https://github.com/Mantou-Arnold/research-toolkits/issues) and describe where the agent went wrong, skipped a step or did unnecessary work. A useful fix can be as small as one clearer instruction.

[Packaging and checks](pack.py) · [Waveform example](examples/wave_demo.py) · [MIT license](LICENSE) · [Third-party licenses](THIRD_PARTY.md)
