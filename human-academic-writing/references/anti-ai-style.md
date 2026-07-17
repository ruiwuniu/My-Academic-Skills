# Anti-AI Style Guide

## Purpose

Use this reference when academic prose feels generic, over-polished, inflated, translation-like, or mechanically connected. The goal is human scholarly clarity, not evasion of AI detectors.

## Diagnose The Symptom

Name the problem before editing:

- Inflated rhetoric: the sentence praises importance without evidence.
- Generic abstraction: the noun phrase could fit any paper in the field.
- Empty transition: the connector adds flow but no relationship.
- Mechanical symmetry: each sentence has the same rhythm, length, or three-part structure.
- Translationese: stacked "of" phrases, overloaded modifiers, or passive constructions hide the agent.
- Evidence laundering: a smooth sentence makes an unsupported claim sound established.
- Churn risk: the original is already natural and only needs minor grammar or no change.

## Rewrite Moves

1. Replace praise with mechanism, measurement, scope, or remove it.
   - Weak: "This method provides a significant improvement."
   - Better: "This method reduces reconstruction error on the burst-noise subset."
2. Replace "topic-only" openers with claim-bearing sentences.
   - Weak: "In this section, we present the experimental results."
   - Better: "The experiments show that the gain comes mainly from the adaptive weighting step."
3. Prefer concrete nouns over flexible academic filler.
   - Weak: "the proposed framework leverages contextual information"
   - Better: "the model conditions each update on the previous two observations"
4. Split sentences that carry more than one logical relation. Keep one main claim per sentence unless a contrast is essential.
5. Use active voice when agency matters.
   - Weak: "The dataset was evaluated using three baselines."
   - Better: "We evaluate the dataset against three baselines."
6. Keep passive voice when it is the field norm or when the object, not the actor, is the subject of the claim.
7. Delete throat-clearing: "it is worth noting", "in order to", "this paper aims to", "plays a crucial role", "with the rapid development of".
8. Replace stacked connectors with real logic: cause, contrast, condition, consequence, or example.
9. Use hedging for uncertainty, not as a reflex. Prefer "under this setting", "in our experiments", "is consistent with", or "suggests" when the evidence is bounded.
10. Leave strong plain sentences alone. Human prose often has a few short sentences.

## Watchlist

Scan for terms and patterns that often make academic prose sound AI-polished:

- Verbs: leverage, utilize, delve, underscore, showcase, harness, facilitate.
- Nouns: realm, landscape, tapestry, paradigm, testament, ecosystem, synergy.
- Adjectives: pivotal, intricate, robust, comprehensive, transformative, seamless, holistic, nuanced, significant.
- Phrases: "not only ... but also", "plays a crucial role", "it is important to note", "in today's rapidly evolving", "a wide range of applications".
- Structure: repeated three-item lists, paragraph-opening "However" used as filler, em dash overuse, long noun strings, vague attributions such as "studies show".

Do not replace every occurrence mechanically. Replace only when the word is vague, inflated, or less precise than an available alternative.

## Chinese-To-English Polish

For translated or bilingual drafts:

1. Preserve the author's technical intent before improving idiom.
2. Convert Chinese topic-comment logic into English claim-support logic.
3. Break long modifier chains into one noun plus one explanatory clause.
4. Replace hollow intensifiers with measured conditions or delete them.
5. Keep accepted field terms even if they sound repetitive.
6. If the Chinese source implies a consequence that English readers need, add a short bridge only when the evidence supports it.

## Minimality Rule

Do not rewrite for novelty. Rewrite for one of these reasons:

- meaning is unclear,
- claim strength is wrong,
- the sentence sounds inflated or generic,
- flow hides the logical relation,
- the passage violates venue or LaTeX constraints,
- the paragraph lacks a role.

If none applies, report that the passage is already acceptable.
