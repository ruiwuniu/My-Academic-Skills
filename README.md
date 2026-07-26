<div align="center">

# My Academic Skills

### Reusable Codex workflows for rigorous research, scientific reasoning, and publication-ready scholarship

[![GitHub stars](https://img.shields.io/github/stars/ruiwuniu/My-Academic-Skills?style=flat-square&logo=github&label=Stars)](https://github.com/ruiwuniu/My-Academic-Skills/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/ruiwuniu/My-Academic-Skills?style=flat-square&label=Last%20commit)](https://github.com/ruiwuniu/My-Academic-Skills/commits/main)
![Codex skills](https://img.shields.io/badge/Codex-Skills-111827?style=flat-square&logo=openai&logoColor=white)
![Research workflow](https://img.shields.io/badge/Focus-Research%20Workflow-2563EB?style=flat-square)

**Discover literature. Test ideas. Verify mathematics. Run simulations. Write clearly. Build better figures.**

</div>

## Why this collection?

Academic work is not a single prompt. It is a chain of decisions: finding credible evidence, separating claims from interpretation, checking assumptions, designing reproducible analyses, and presenting the result with clarity.

This repository packages those decisions as reusable Codex skills. Each skill provides an explicit workflow rather than a generic persona, so the process remains readable, adaptable, and easier to audit.

## Choose a workflow

| If you want to… | Start with |
|---|---|
| Build an evidence-backed research workflow | [`academic-research`](academic-research/) |
| Review literature across any research field | [`literature-review-general`](literature-review-general/) |
| Review complex networks, nonlinear dynamics, epidemiology, or multi-agent systems | [`literature-review-complex-networks`](literature-review-complex-networks/) |
| Develop or verify a proof, theorem, or derivation | [`mathematical-reasoning`](mathematical-reasoning/) |
| Design and validate a reproducible numerical experiment | [`numerical-simulation`](numerical-simulation/) |
| Draft, restructure, or revise a research paper | [`research-paper-writing`](research-paper-writing/) |
| Make academic English sound precise and genuinely human | [`human-academic-writing`](human-academic-writing/) |
| Remove repetitive caveats without weakening rigor | [`calibrated-academic-writing`](calibrated-academic-writing/) |
| Coordinate specialist agents for manuscript work | [`academic-manuscript-agents`](academic-manuscript-agents/) |
| Create or audit publication-ready scientific figures | [`craft-scientific-figures`](craft-scientific-figures/) |
| Mark assignments with rubrics and traceable feedback | [`marking`](marking/) |
| Run a complex Codex task with planning and verification discipline | [`codex-general-workflow`](codex-general-workflow/) |

## A research pipeline, not a prompt dump

```text
Question
   ↓
Literature discovery → Evidence synthesis
   ↓
Mathematical reasoning → Numerical simulation
   ↓
Manuscript drafting → Claim calibration → Human revision
   ↓
Scientific figures → Verification → Submission-ready output
```

The skills can be used independently or combined as layers. For example:

- Use `literature-review-general` to build the evidence base.
- Use `mathematical-reasoning` to inspect the formal argument.
- Use `research-paper-writing` to structure the manuscript.
- Add `calibrated-academic-writing` when the prose becomes overly defensive.
- Finish with `human-academic-writing` and `craft-scientific-figures`.

## Quick start

Clone the repository:

```bash
git clone https://github.com/ruiwuniu/My-Academic-Skills.git
```

Install the skill you need into your personal Codex skills directory. For example:

```bash
mkdir -p ~/.codex/skills
cp -R My-Academic-Skills/calibrated-academic-writing ~/.codex/skills/
```

Choose a skill whose target directory does not already exist, then open a new Codex task and invoke it by name:

```text
Use $calibrated-academic-writing to revise this Discussion section.
Keep the claims evidence-bounded, but remove redundant defensive caveats.
```

You can also invoke skills implicitly by asking for a task that matches the description in its `SKILL.md`.

## What is inside a skill?

A typical skill may contain:

```text
skill-name/
├── SKILL.md             # Trigger conditions, workflow, and quality gates
├── agents/openai.yaml   # Codex-facing metadata and default prompt
├── references/          # Detailed guidance loaded only when needed
├── scripts/             # Reusable validation or production utilities
└── assets/              # Styles or supporting resources
```

Not every skill needs every component. The `SKILL.md` is the source of truth.

## Design principles

- **Evidence before elegance.** Fluent prose never substitutes for sources, assumptions, or validation.
- **Calibrated confidence.** State the strongest defensible claim without promotional inflation or reflexive disclaimers.
- **Reproducible work.** Prefer explicit inputs, deterministic scripts, traceable outputs, and visible checks.
- **Preserve source material.** Treat original data and user-authored files carefully; produce derived artifacts separately.
- **Progressive disclosure.** Load detailed references only when the task needs them.
- **Human judgment stays central.** The skills structure reasoning and review; they do not replace disciplinary expertise.

## Example prompts

```text
Use $literature-review-general to map the main theoretical approaches to this question,
verify bibliographic metadata, and separate established findings from open problems.
```

```text
Use $mathematical-reasoning to audit this theorem statement and proof.
Identify missing assumptions, test edge cases, and propose the smallest valid correction.
```

```text
Use $craft-scientific-figures to redesign this multi-panel figure for journal submission.
Preserve every numerical value and inspect the final-size export for crowding.
```

## Contributing

Issues and pull requests are welcome when they make a workflow more rigorous, reusable, reproducible, or easier to audit. Keep additions focused: one clear task, explicit trigger conditions, and verifiable output expectations.

If this collection supports your research workflow, consider starring the repository so others can find it.
