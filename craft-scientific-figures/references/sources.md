# Sources and Provenance

This skill is an original synthesis. It does not copy third-party skill text or bundled code. The following primary resources informed its workflow and design boundaries.

## Agent Skills

- [K-Dense scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) -- MIT license. Informed final-size design, vector export, accessible color, typography, and grayscale QA.
- [Yuan nature-figure](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-figure) -- Apache-2.0 license at repository level. Informed claim-first figure contracts, panel mapping, evidence hierarchy, and source traceability. Nature-specific rules were not carried over as IEEE requirements.
- [engineering-figure-agent](https://github.com/heyu-233/engineering-figure-agent) -- MIT license. Informed the boundary between exact programmatic plots and conceptual imagery.
- [Orchestra academic-plotting](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/main/20-ml-paper-writing/academic-plotting) -- MIT license. Informed context extraction and figure-purpose selection.
- [tvhahn matplotlib skill](https://github.com/tvhahn/matplotlib-skill/tree/main/skills/matplotlib) -- MIT license. Informed a reusable Matplotlib-centered workflow.

## Official Libraries and Research

- [Matplotlib constrained layout guide](https://matplotlib.org/stable/users/explain/axes/constrainedlayout_guide.html) -- official layout behavior and limitations.
- [NetworkX drawing reference](https://networkx.org/documentation/stable/reference/drawing.html) -- official directed-edge and graph-drawing API reference.
- [SciencePlots](https://github.com/garrettj403/SciencePlots) -- MIT license. Useful optional style library; this skill avoids a hard dependency because LaTeX-enabled styles can reduce portability.
- [SciVisAgentSkills](https://arxiv.org/abs/2606.05525) and its [repository](https://github.com/KuangshiAi/SciVisAgentSkills) -- research on encoding procedural visualization knowledge, executable examples, environment assumptions, and failure-aware refinement in agent skills.

When adapting an external template, palette, icon, or code fragment beyond general ideas, record the exact source and license in the project artifact.
