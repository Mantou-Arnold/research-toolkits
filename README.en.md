# Research Toolkits

**From a scope trace to a figure you can defend.** Six independent, Chinese-first AI toolkits for studying electronics, running experiments and communicating research.

[简体中文](README.md) · English · [What changed in 1.1](CHANGELOG.md) · [Credits and licenses](THIRD_PARTY.md)

## A one-minute demo

Start with a measurement you can check by hand. The demo needs Git and Python 3.9+ and uses only the standard library. No model credentials or GPU are required.

```bash
git clone https://github.com/Mantou-Arnold/research-toolkits.git
cd research-toolkits
python examples/wave_demo.py
```

The [demo](examples/wave_demo.py) generates 1,000 samples of $x(t)=2+3\sin(2\pi\cdot100t)$ V at 10 kHz. It invokes the toolkit’s CSV analyzer, checks the output against the analytical values, then removes the temporary trace.

| Quantity | Expected | Interpretation |
| --- | ---: | --- |
| Mean | 2 V | DC offset |
| Peak to peak | 6 V | Maximum minus minimum |
| RMS | 2.9155 V | Includes the DC component |
| AC RMS | 2.1213 V | Computed after subtracting the mean |
| Rising-crossing frequency | 100 Hz | Estimated from complete periods |

If two meters disagree about RMS, check how each handles the DC offset. Use the [waveform guide](toolkits/electronics-toolkit/skills/electronics-toolkit/references/waveforms.md) to connect those numbers to probe location and coupling.

**Bring your own data.** Use a CSV with headers, time in seconds and uniformly sampled values. Replace the filename and both column names below.

```bash
python toolkits/electronics-toolkit/skills/electronics-toolkit/references/wave_stats.py trace.csv time CH1
```

The script rejects sampling intervals that differ by more than 1% from the median. The crossing estimate is for stable, periodic signals. Too few cycles or inconsistent periods can yield `null`. Inspect the spectrum for noisy or multi-tone records. For board work, follow the [PCB guide](toolkits/electronics-toolkit/skills/electronics-toolkit/references/pcb.md) and run ERC and DRC with the actual CAD project and fabrication rules.

## Pick a workflow

The guides are primarily in Chinese. These English requests demonstrate the intended behavior. Ask your assistant to respond in your preferred language.

| Toolkit | Use it for | Try asking |
| --- | --- | --- |
| [Learning](toolkits/learning-toolkit/skills/learning-toolkit/SKILL.md) | Study, literature search and oral exams | Radar returns get sparse at long range. Give me two mechanisms, search terms and an observation that distinguishes them. |
| [Electronics](toolkits/electronics-toolkit/skills/electronics-toolkit/SKILL.md) | Circuits, PCB reviews and lab traces | Trace the clock return path. Separate visible issues from questions that need the stackup. |
| [Scientific](toolkits/scientific-toolkit/skills/scientific-toolkit/SKILL.md) | Figures, talks and thesis defenses | Plan an eight-minute lab talk. Tie each figure to a claim and keep the units and sample sizes. |
| [Writing](toolkits/writing-toolkit/skills/writing-toolkit/SKILL.md) | Chinese editing and technical prose | Edit only the discussion. Keep outliers, conditions and causal direction. Return the revision. |
| [Project](toolkits/project-toolkit/skills/project-toolkit/SKILL.md) | Git, cleanup and notebooks | Use the relevant commits to explain how the input shape changed. Preserve local edits. |
| [Creative](toolkits/creative-toolkit/skills/creative-toolkit/SKILL.md) | Animation, web design and covers | Storyboard a 20-second FFT butterfly. Identify each value and the frames where the scene changes. |

## Three ways to use it

1. **Read a guide.** Open a link above and copy the relevant steps into a chat with your material. If the assistant cannot access local files, include any referenced guides needed for your request.
2. **Install a skill directory.** Copy the entire `toolkits/<name>/skills/<name>/` directory into the skills folder of a compatible client. For example, copy [learning-toolkit](toolkits/learning-toolkit/skills/learning-toolkit) with its subfolders intact. Register just the top-level skill so it can read supporting material on demand.
3. **Build plugin archives.** Run these commands from the repository root. The first two check package structure and run waveform unit tests. The last two build Electronics alone and then all six toolkits. Each ZIP under `dist/` contains `plugin.json` and `skills/` at the root. Check that your client accepts this format before importing.

```bash
python pack.py --check
python -m unittest discover -s tests
python pack.py electronics
python pack.py
```

Choose from `learning`, `electronics`, `scientific`, `writing`, `project` and `creative`. You can also [download the source ZIP](https://github.com/Mantou-Arnold/research-toolkits/archive/refs/heads/main.zip).

## Keep the workflow small

- Ask one question for a direct explanation. Request exam preparation from course files to activate problem-first lessons, mistake tags and variants. A mock oral exam asks one question at a time.
- Have Electronics verify a measurement before Scientific plots it. Pass the findings, units and conditions to Writing for a focused edit.
- Let Project inspect the current configuration, source and relevant commits. Capture the reason for an experimental change and how you checked it in the commit message.

## Scope and contributions

This public edition includes six workflows and redistributable components. Some design, plotting and circuit tasks use written guides. Document extraction, TeX compilation, media rendering and EDA checks may need additional local tools or services. Archive size and context usage are measured differently. Your client controls which instructions are loaded.

[Open an issue](https://github.com/Mantou-Arnold/research-toolkits/issues) with a sanitized example, expected behavior and observed result. Before submitting a change, run the checks above. Include a sample request and expected response behavior for teaching or writing changes. Original work is [MIT licensed](LICENSE). Bundled materials retain their [own licenses](THIRD_PARTY.md).
