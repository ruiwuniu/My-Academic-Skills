# Workflow Patterns

Use these as templates, not scripts. Combine only the patterns that materially reduce risk for the current task.

## Classify And Act

Use when inputs vary by type or severity.

1. Create a classifier with a small, explicit taxonomy.
2. Route each item to the right action path.
3. Re-check a sample of classifications, especially boundary cases.
4. Synthesize by category and escalate ambiguous items.

Good for: support queues, bug triage, document sets, issue lists, mixed user requests.

## Fan Out And Synthesize

Use when many independent units can be processed separately.

1. Split by file, source, claim, candidate, module, ticket, or hypothesis.
2. Assign each unit a structured output format.
3. Run units in parallel when safe.
4. Synthesize after all units finish; do not merge early based on partial results.
5. Check the synthesis against representative raw outputs.

Good for: migrations, broad code searches, source review, resume ranking, backlog analysis, multi-file audits.

## Adversarial Verification

Use when false confidence is costly.

1. Produce an answer or patch.
2. Create a verifier brief with the original goal, constraints, and rubric.
3. Ask the verifier to find concrete failure modes, missing evidence, regressions, and unsupported claims.
4. Fix issues that survive evidence-based review.
5. Repeat only until the done condition is met.

Good for: security analysis, code review, factual reports, legal or financial-adjacent summaries, high-risk edits.

## Generate And Filter

Use when quality comes from exploring many candidates.

1. Generate diverse candidates with different assumptions or styles.
2. Deduplicate near-equivalent options.
3. Score against an explicit rubric.
4. Keep only the strongest candidates and explain the tradeoffs.

Good for: naming, design directions, architecture options, prompts, product ideas.

## Tournament

Use when comparative judgment is more reliable than absolute scoring.

1. Generate or collect candidates.
2. Compare candidates pairwise against a rubric.
3. Advance winners through a bracket or ranked merge.
4. Run a final sanity check on the top choices.

Good for: ranking qualitative items, selecting designs, choosing strategies, prioritizing issues.

## Loop Until Done

Use when the amount of work is unknown.

1. Define a stop condition before starting.
2. Run one pass that produces findings, fixes, or hypotheses.
3. Verify whether new work remains.
4. Continue until the stop condition is reached or the budget is exhausted.
5. Report any budget stop as incomplete, with next work clearly listed.

Good for: flaky test reproduction, incident investigation, recurring error cleanup, log analysis, rule mining.

## Hypothesis Panel

Use for root-cause analysis.

1. Generate independent hypotheses from different evidence sets.
2. For each hypothesis, list predictions that should be observable if true.
3. Test predictions against logs, data, code, or sources.
4. Retire hypotheses contradicted by evidence.
5. Keep only hypotheses that survive and name the decisive evidence.

Good for: debugging, postmortems, business metric changes, pipeline failures, unexplained regressions.

## Rule Extraction

Use when the user repeatedly corrects agent behavior.

1. Mine examples of corrections or failures.
2. Cluster recurring patterns.
3. Draft candidate rules that would have prevented real mistakes.
4. Use a skeptic pass to reject vague, overbroad, or conflicting rules.
5. Produce concise rules suitable for AGENTS.md, CLAUDE.md, or a skill.

Good for: improving repository instructions, creating team conventions, converting review feedback into durable guidance.

