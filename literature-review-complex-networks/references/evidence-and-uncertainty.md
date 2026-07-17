# Evidence And Uncertainty

## Evidence Levels

Use these labels in notes and tables:

- `VERIFIED`: metadata and claim checked against reliable source(s).
- `PARTIAL`: some metadata or claim support is verified, but at least one important field is missing.
- `UNCERTAIN`: relevant but not enough evidence to state confidently.
- `CONFLICTING`: reliable sources disagree; describe the disagreement.
- `UNVERIFIED`: found in a weak source or memory only; do not use as a factual claim.

## Claim Types

Separate:

- `Paper claim`: what a paper itself reports or argues.
- `Review claim`: what a review or survey says about the field.
- `Synthesis claim`: the agent's inference across multiple papers.
- `Metric claim`: citation count, impact factor, quartile, or ranking.
- `Historical priority claim`: earliest, first, seminal, or original contribution.

Historical priority claims need extra care. Do not call a paper "first" unless the search specifically checked earlier work. Prefer "earliest verified in this search" when certainty is limited.

## Required Uncertainty Markers

Use explicit markers in prose:

- "I verified..."
- "I found evidence that..."
- "The earliest verified source in this search is..."
- "This appears to be..."
- "I could not verify..."
- "Citation count differs across sources..."
- "Impact factor unavailable; using [metric] as substitute..."

Avoid unqualified phrases such as "the first", "the most important", "the consensus is", or "recent literature shows" unless the evidence base supports them.

## Anti-Hallucination Rules

Do not:

- invent DOI strings or citation counts
- infer impact factor from journal reputation
- cite a paper from title memory without checking metadata
- treat arXiv preprints as peer-reviewed journal papers
- claim a full-text conclusion was checked if only the abstract was read
- merge similar papers with similar titles
- assume author order, volume, issue, or pages
- use a citation threshold without stating the citation source and access date

If a requested answer cannot be completed with available sources, provide a partial answer plus an audit list of missing verification items.

## Confidence Summary

End substantive reviews with a short confidence note:

- High confidence: core metadata and claims cross-validated; full text or conclusion checked for central papers.
- Medium confidence: metadata verified but some full texts, metrics, or citation counts unavailable.
- Low confidence: preliminary search only, conflicting sources, or important sources inaccessible.
