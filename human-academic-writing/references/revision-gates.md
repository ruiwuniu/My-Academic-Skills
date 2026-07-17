# Revision Gates

Use these gates before returning a revised passage or proposing a file patch.

## Gate 1: Context

Check:

- target section and venue,
- nearby paragraphs,
- source evidence, figures, tables, or citations,
- required terminology,
- file safety rules and approval requirements.

If evidence is missing, keep the revision local and flag what cannot be verified.

## Gate 2: Claim-Evidence Map

For every major claim, create a quick map:

| Claim | Evidence | Status |
|---|---|---|
| Main assertion | Citation, theorem, figure, result, or user-provided note | supported / needs support / too strong |

Actions:

- Supported: keep or sharpen.
- Needs support: flag or add a citation placeholder only if the user asked for placeholders.
- Too strong: weaken, scope, or remove.

## Gate 3: Reverse Outline

For a paragraph group or section:

1. Write the section thesis in one sentence.
2. List each paragraph's topic sentence.
3. Check whether each topic sentence supports the thesis.
4. Check whether evidence inside each paragraph supports its topic sentence.
5. Revise, move, split, or remove paragraphs that do not map cleanly.

## Gate 4: Human Style Audit

Scan the revised text for:

- generic praise,
- vague nouns,
- overused AI-style vocabulary,
- repeated sentence rhythm,
- stacked transitions,
- unexplained passive voice,
- unsupported certainty,
- unnecessary "we propose" when "we show" or a direct claim is more accurate,
- excessive polish that erases the author's technical voice.

Fix only concrete violations. Do not add flourish.

## Gate 5: Technical And Markup Safety

For LaTeX or manuscript source:

- preserve `\cite`, `\ref`, `\label`, equations, environments, variables, acronyms, and capitalization of named methods,
- do not change numeric values or units unless the user supplies corrected values,
- do not introduce new bibliography entries unless asked,
- keep comments, spacing, and local style stable unless formatting is part of the task.

## Gate 6: Output Discipline

For a short passage, return concise notes plus clean text.

For a larger section, return:

1. diagnosis,
2. revised text,
3. claim-evidence or section-role notes,
4. unresolved evidence or citation gaps.

For file edits, provide the affected files and proposed diff first when project rules require approval.

## Five-Dimension Quality Check

Use this for full sections or final drafts:

1. Argument: one main claim, clear logic, no hidden premise.
2. Evidence: claims tied to data, proof, citation, or source material.
3. Clarity: terms defined, sentences readable, paragraph roles clear.
4. Structure: section order matches the argument, not the drafting history.
5. Voice: human, precise, venue-appropriate, not inflated or generic.

If a section fails one dimension, revise that dimension directly rather than doing a general polish pass.
