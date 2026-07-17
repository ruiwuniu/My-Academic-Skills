# Search And Validation

## Inclusion Rules

Apply the user's explicit constraints first. Examples include citation thresholds, journal impact factor thresholds, ranking constraints, date ranges, language limits, methods, populations, datasets, or publication types.

If no constraints are given, do not invent universal thresholds. Use field-appropriate inclusion reasons:

- relevance to the research question
- peer-review or source authority
- citation influence, field reputation, or repeated use in reviews
- methodological quality
- recency for fast-moving topics
- foundational or historical priority
- direct support for a debate, gap, or counterargument

Treat citation counts, impact factors, rankings, and policy relevance as time-sensitive. Always state the metric source and access date. If a metric is unavailable or inappropriate for the field, use an explicit substitute and mark it as a substitute.

## Field-Specific Source Selection

Choose databases and venues based on the field:

- Biomedical and public health: PubMed, Europe PMC, Cochrane Library, Embase if accessible, clinical guideline bodies, WHO/CDC/NIH sources where appropriate.
- Physics, mathematics, and engineering: arXiv, MathSciNet/ZbMATH if accessible, APS, AIP, IOP, IEEE, SIAM, ACM, Springer, Elsevier, Wiley, Nature/Science families, PNAS.
- Computer science: ACM Digital Library, IEEE Xplore, USENIX, NeurIPS, ICML, ICLR, ACL Anthology, CVF/OpenReview where relevant, arXiv, DBLP, Semantic Scholar.
- Social sciences: Google Scholar, Web of Science/Scopus if accessible, SSRN, SocArXiv, NBER, ICPSR, discipline-specific databases, policy institutes when appropriate.
- Humanities: JSTOR, Project MUSE, Google Scholar, library catalogs, academic press pages, archives, critical editions, and field bibliographies.
- Law, policy, and governance: HeinOnline/Westlaw/Lexis if accessible, official statutes/regulations/cases, SSRN, government and intergovernmental reports.
- Business and management: major field journals, SSRN, NBER, Harvard/Wharton/Stanford working papers when appropriate, market or standards bodies only when clearly labeled non-scholarly.

Prefer primary publisher pages, official repositories, and DOI/persistent identifier records for metadata. Use databases and search engines for discovery, citation counts, and forward/backward citation chasing.

## Venue And Publisher Priority

Build a field-specific priority list before broad searching. Include:

- top journals, conferences, academic presses, or archives in the user's domain
- review venues and annual review series
- professional society venues
- high-impact multidisciplinary venues such as Nature, Science, PNAS, The Lancet, JAMA, NEJM, IEEE, ACM, APS, SIAM, Springer, Elsevier, Wiley, Oxford, Cambridge, and major university presses when relevant
- preprint or working-paper servers when they are part of the field's publication culture

Treat priority venues as search ordering, not exclusion. Still include qualifying sources from outside the list when they are foundational, highly cited, methodologically necessary, or central to the user's narrowed question.

## Query Strategy

For each review, generate query families:

- Core terms: exact phrase, synonyms, spelling variants, translations if relevant.
- Theory/concept terms: named theories, constructs, mechanisms, schools, frameworks.
- Methods terms: experimental design, statistical models, simulations, qualitative methods, instruments, datasets, benchmarks, protocols.
- Domain terms: population, system, period, geography, application, sector, organism, material, technology, text corpus, legal regime, or policy context.
- Contribution terms: foundational, seminal, review, survey, systematic review, meta-analysis, benchmark, recent progress, open problem, controversy.

Run searches in waves:

1. Authoritative reviews, handbooks, surveys, systematic reviews, or field bibliographies to map terminology and canonical sources.
2. Venue-targeted searches in the field-specific priority list.
3. Primary sources cited repeatedly by reviews.
4. Recent sources from the last 2-5 years, adjusted for field speed, for current progress and hot topics.
5. Preprint, working paper, or archive searches when relevant to latest developments.
6. Citation chasing backward and forward from canonical sources.

## Latest Progress And Preprints

For "latest progress", search current peer-reviewed venues and field-appropriate preprint or working-paper servers. Record identifier, version, submission date, latest revision date, subject/category, and whether a peer-reviewed or final published version exists.

Use preprints and working papers as evidence for emerging directions, not as confirmed peer-reviewed findings unless a published version is verified. When a recent source is important but not yet highly cited, mark it as `RECENT SOURCE` and explain why it is included.

## Metadata Cross-Validation Checklist

For each included source, verify and record:

- DOI or persistent ID: DOI, PMID, arXiv ID, ISBN, SSRN ID, report number, case citation, archival identifier, or other durable identifier.
- Authors/editors/institutions: author order, editor status, institutional author, and contributors when relevant.
- Title: exact title from publisher, repository, or official record.
- Source type: journal article, conference paper, book, chapter, preprint, working paper, report, dataset, standard, legal document, archive item.
- Venue/source: journal, conference, book publisher, archive, institution, court, agency, or repository.
- Publication details: year, volume, issue, pages, article number, proceedings, edition, version, or report number.
- URL: publisher or official source preferred; DOI or repository URL acceptable.
- Abstract/summary: read and summarize in one sentence when available.
- Full text: if accessible, inspect conclusion/discussion or equivalent closing section and record status.
- Citations/metrics: count, source, access date, or note why the metric is inappropriate.
- Quality signal: peer review, venue ranking, impact factor, journal quartile, conference rank, academic press, systematic-review status, guideline authority, dataset use, legal authority, or other field-specific signal.
- Inclusion reason: relevance, foundational, high influence, latest progress, counterargument, methods, data, policy/legal authority, or excluded.

Use at least two independent sources for core metadata when possible. Use at least two citation/metric sources for borderline inclusion decisions.

## Borderline And Excluded Sources

Keep a short excluded-source note when a source is relevant but fails constraints or quality checks. Include why it was excluded and whether it is still contextually useful.

For very recent literature, do not penalize low citations automatically when the field has not had time to cite it. Mark recency as an inclusion reason and avoid overstating its importance.
