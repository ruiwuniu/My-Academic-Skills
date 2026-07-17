# Manuscript Structure

Use this reference when planning, drafting, or reorganizing sections.

## IMRaD Baseline

- Title: name the object of study and the main contribution without hype.
- Abstract: give problem, gap, method, main result, and implication in field-specific terms.
- Introduction: establish importance, define the gap, state contribution, preview evidence.
- Related work: organize by conceptual relationship to the contribution.
- Methods or model: make the work reproducible; define inputs, assumptions, parameters, and procedures.
- Theory or analysis: state propositions with assumptions, proof intuition, limitations, and relation to known results.
- Experiments or results: report setup, baselines, metrics, uncertainty, sensitivity, and failure cases.
- Discussion: interpret results without treating demonstrations as universal validation.
- Conclusion: summarize what is supported and name concrete next steps.

## Section Quality Checks

- Each section should answer one reviewer question: why this matters, what is new, how it works, how well it works, or what it means.
- Every paragraph should start from a claim or function, not a citation dump.
- Figure and table references should tell the reader what to notice.
- Methods should distinguish design choices from empirical findings.
- Results should include comparison points whenever possible: baselines, ablations, sensitivity, runtime, robustness, or error metrics.

## Common Reorganization Moves

- Move broad motivation out of methods and into the introduction.
- Move implementation details out of theory unless they affect assumptions or proof.
- Move unsupported applications from results to discussion as potential applications.
- Split dense model sections into definitions, assumptions, results, and algorithmic procedure.
- Convert long related-work lists into themes: prior model class, control or optimization approach, spectral method, domain application, or validation practice.
