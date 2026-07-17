# Search And Validation

## Inclusion Rules

Apply the user's constraints unless they explicitly override them:

- Default journal threshold: journal impact factor greater than 2.
- Default paper threshold: citation count greater than 50.
- Exception A: if journal impact factor is greater than 7, accept papers with fewer than 50 citations.
- Exception B: if citation count is greater than 300, accept papers from journals with impact factor below 2.

Treat citation counts and impact factors as time-sensitive. Always state the metric source and access date. If impact factor is unavailable, use an explicit substitute only when necessary, such as JCR quartile, CiteScore, SJR, or journal reputation, and mark it as a substitute rather than an impact factor.

## Source Priority

### Venue And Publisher Priority

Start venue-targeted searches with these sources when they fit the topic:

- Nature portfolio: Nature, Nature Physics, Nature Communications, Nature Human Behaviour, Nature Machine Intelligence, Nature Computational Science, Nature Reviews Physics, Nature Reviews Methods Primers, Scientific Reports, and other relevant Nature sub-journals.
- Science family: Science, Science Advances, Science Translational Medicine, Science Robotics, and other relevant Science/AAAS journals.
- APS: Physical Review Letters, Physical Review X, Physical Review E, Physical Review Research, PRX Life, PRX Quantum, Reviews of Modern Physics, and other APS journals relevant to interdisciplinary physics, nonlinear dynamics, networks, statistical physics, and complex systems.
- IEEE: IEEE Transactions and journals relevant to networks, control, systems, data science, computation, communications, signal processing, robotics, artificial intelligence, and multi-agent systems.
- PNAS: Proceedings of the National Academy of Sciences.
- SAIM/SIAM: preserve the user's spelling "SAIM"; if the intended venue family is SIAM, include SIAM Review, SIAM Journal on Applied Dynamical Systems, SIAM Journal on Applied Mathematics, SIAM Journal on Mathematics of Data Science, SIAM Journal on Control and Optimization, and related SIAM journals.

Treat this as a search ordering preference, not an exclusion rule. Still include qualifying papers from other journals when they are foundational, highly cited, methodologically necessary, or central to the user's narrowed question.

Prefer:

1. Publisher page or official journal page for bibliographic metadata and abstracts.
2. DOI.org/Crossref for DOI-title-author-year checks.
3. PubMed/Europe PMC for biomedical and epidemiology metadata.
4. arXiv only for preprints, version history, and accessible full text; do not treat preprint status as journal publication.
5. Semantic Scholar/OpenAlex/Dimensions/Scopus/Web of Science/Google Scholar for citations, using the most transparent accessible source.
6. Official journal metric pages or Journal Citation Reports when accessible for impact factor.

Use at least two independent sources for core metadata when possible. Use at least two citation/metric sources for borderline inclusion decisions.

## Query Strategy

For each review, generate query families:

- Core terms: exact phrase and synonyms.
- Mechanism terms: synchronization, percolation, spreading, tipping, control, resilience, consensus, adaptation, inference, reconstruction, stochasticity.
- Methods terms: mean-field, pair approximation, message passing, spectral methods, master stability, agent-based model, graph neural network, causal inference, Bayesian inference, optimal control.
- Domain terms: epidemic, contagion, metapopulation, mobility, ecological networks, power grids, social networks, multiplex, temporal, higher-order, adaptive networks.
- Contribution terms: foundational, seminal, review, survey, breakthrough, recent progress, open problem.

Run searches in waves:

1. Reviews and surveys to map terminology and canonical references.
2. Venue-targeted searches in Nature/Science families, APS, IEEE, PNAS, and SAIM/SIAM.
3. Primary papers cited repeatedly by reviews.
4. Recent papers from the last 2-5 years for current progress and hot topics.
5. arXiv searches for the latest preprints, version history, and emerging directions.
6. Citation chasing backward and forward from canonical papers.

## Latest Progress And arXiv

For "latest progress", search arXiv in addition to peer-reviewed venues. Record arXiv identifier, version, submission date, latest revision date, subject classes, and whether a journal version exists.

Use arXiv papers as evidence for emerging directions, not as confirmed peer-reviewed findings unless a published version is verified. When a preprint is important but below citation thresholds, mark it as `RECENT PREPRINT` and explain why it is included.

## Metadata Cross-Validation Checklist

For each included source, verify and record:

- DOI: exact DOI string, DOI URL, whether it resolves.
- Authors: first author, senior/last author if relevant, and author order.
- Title: exact title from publisher or DOI registry.
- Venue: journal/conference/preprint server, publisher, and whether peer-reviewed.
- Publication details: year, volume, issue, pages or article number.
- URL: publisher URL preferred; DOI URL acceptable; arXiv URL for preprints.
- Abstract: read and summarize in one sentence.
- Full text: if accessible, inspect conclusion/discussion and record "checked conclusion/discussion"; otherwise record "full text not accessible".
- Citations: count, source, access date.
- Journal metric: impact factor or substitute metric, source, metric year, access date.
- Inclusion rule: default, high-IF exception, high-citation exception, or explicitly excluded.

## Borderline And Excluded Sources

Keep a short excluded-source note when a paper is relevant but fails the constraints. Include why it was excluded and whether it is still contextually useful, such as an important preprint, niche methods paper, or very recent paper not yet cited.

For very recent literature, do not penalize low citations automatically if it appears in a high-impact venue or is directly relevant to "latest progress"; use Exception A when applicable and mark recency as a reason for low citations.
