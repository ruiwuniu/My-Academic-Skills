# Section Craft

## Shared Pattern

Before drafting full prose, write the paragraph roles or topic sentences. Read them in order. A reader should be able to reconstruct the argument from those sentences alone.

Each paragraph should do one primary job:

- make a claim,
- explain a mechanism,
- present evidence,
- compare alternatives,
- state a limitation,
- synthesize a takeaway.

If a paragraph does several jobs, split it. If it does none, delete or replace it.

## Abstract

Use a compact chain:

1. Problem or puzzle.
2. Limitation of current approaches, stated with scope.
3. Proposed approach or core idea.
4. Main evidence or result.
5. Contribution and boundary.

Avoid citations unless the venue requires them. Do not claim broad generality unless the paper tests broad generality.

## Introduction

Use problem-first framing. Open with the domain problem or scientific question, not the tool or model unless the tool itself is the subject.

Build the logic in this order:

1. Stakes: who needs the result and why the problem matters.
2. Gap: what existing approaches assume, miss, or cannot explain.
3. Technical reason: why the gap persists.
4. Core idea: the named mechanism or conceptual move that addresses the gap.
5. Evidence preview: what the experiments, proof, or analysis actually supports.
6. Contributions: claim-first items, not process descriptions.

For early drafts, a disposable "Draft 0" introduction is useful for clarifying the intended story. For final drafts, rewrite the introduction after the evidence is stable so it promises no more than the paper delivers.

## Related Work

Group papers by conceptual role, not chronology.

For each group:

1. State the shared assumption, method family, or objective.
2. Explain what that group achieves.
3. Identify the specific limitation that matters for this paper.
4. End with a positioning sentence: how the present paper differs in problem, assumption, method, evidence, or scope.

Avoid one-paper-per-sentence summaries unless the literature is genuinely sparse.

## Method Or Design

Lead with the design claim, then explain the mechanism.

Include:

- variables and assumptions,
- model or algorithm steps,
- design choices and why they are needed,
- implementation details required for reproduction,
- failure modes or applicability boundaries.

Every important design choice should answer "why this, not the simpler alternative?"

## Experiments, Results, And Discussion

Map each experiment to a claim before writing prose:

| Claim | Evidence | Baseline or comparison | Scope |
|---|---|---|---|
| What the paper wants to show | Figure/table/result | What it is compared against | Where the claim applies |

Write result paragraphs as:

1. Claim or pattern.
2. Evidence, with named metric and comparison.
3. Interpretation or mechanism.
4. Boundary, exception, or next question.

After a group of related results, include a short takeaway that explains what the numbers mean for the paper's main claim. If the data do not show a clear advantage, state that plainly.

## Conclusion

Do not merely repeat the abstract. Answer the research question in the past tense or present perfect when appropriate, summarize the strongest evidence, name the boundary, and state one concrete next step or implication.

## Headings And Captions

When the venue allows it, make headings claim-bearing rather than topic-only.

- Topic-only: "Experimental Results"
- Claim-bearing: "Adaptive weighting improves burst-noise reconstruction"

Captions should be self-contained: what is compared, under what setting, by which metric, and what the reader should notice. Do not use a caption to add unsupported interpretation.
