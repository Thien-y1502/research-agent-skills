# Literature Search, Evidence Retrieval, and Search-Boundary Protocol


## Contents

- Purpose
- 1. Search objectives
- 2. Query decomposition
- 3. Synonym and historical-term expansion
- 4. Mathematical-equivalence search
- 5. Source priority
- 6. Journal-version resolution
- 7. Search log
- 8. Screening levels
- 9. Closest-work minimum
- 10. Backward and forward snowballing
- 11. Negative-evidence search
- 12. Review/survey usage
- 13. Evidence extraction record
- 14. Citation-chain contradiction audit
- 15. Search refresh points
- 16. Search output

## Purpose

Use this protocol before novelty, positioning, method invention, or manuscript citation. Search is not a one-shot keyword lookup. The goal is to construct a reproducible map of foundations, current frontier, closest technical neighbors, contradictory evidence, and terminology equivalences.

## 1. Search objectives

Run separate searches for:

1. Foundations and canonical definitions.
2. Recent methods, normally emphasizing the latest five years while retaining older foundational work.
3. Closest technical formulations.
4. Competing explanations and negative results.
5. Classical/dequantized alternatives when quantum claims are involved.
6. Target-journal literature when preparing a journal manuscript.
7. Reviews/surveys for taxonomy only, not as substitutes for closest primary work.

## 2. Query decomposition

Represent the research problem using concept families rather than one sentence.

Create a concept matrix with columns such as:

- scientific task;
- target/observable;
- technical object;
- algorithm family;
- optimization objective;
- assumptions/access model;
- failure mode;
- application/domain;
- evaluation protocol;
- synonyms/older names.

Generate query combinations across these columns.

## 3. Synonym and historical-term expansion

For every central concept, search:

- exact modern term;
- common abbreviation;
- mathematical synonym;
- older terminology;
- adjacent-field terminology;
- application-specific rebranding;
- alternate objective-function wording;
- alternate representation name.

A method renamed in another community is still prior art.

## 4. Mathematical-equivalence search

Search not only names but structures:

- identical objective with different notation;
- equivalent regularizer;
- same update under reparameterization;
- same constraint after variable substitution;
- same estimator under a different probabilistic interpretation;
- same kernel/feature map described in different language;
- same control law in another application;
- same graph/objective structure in a different domain.

## 5. Source priority

For manuscript evidence, prefer:

1. Primary peer-reviewed journal article in a highly reputable venue.
2. Relevant Q1/top-journal article.
3. Reputable Q2/specialist journal article when it is the best technical source.
4. Authoritative review for broad synthesis.
5. Flagship/top conference when no suitable journal version exists or the field's definitive source is conference-first.
6. Preprint only when necessary for frontier completeness and clearly labeled as such.

Do not use blog posts, ResearchGate pages, search-engine landing pages, GitHub READMEs, vendor marketing pages, or tertiary summaries as primary scientific support unless the claim is specifically about that software/vendor artifact.

Quartile/rank is time-dependent. Verify current and relevant-year status instead of hard-coding a rank.

## 6. Journal-version resolution

When a preprint and a later journal version exist:

- prefer the journal version for manuscript citation;
- verify whether theorem numbers, experiments, or conclusions changed;
- do not cite the preprint for a result absent from the journal version without explaining the discrepancy;
- preserve the primary source actually supporting the sentence.

## 7. Search log

Record each substantive query with:

- date;
- source/database/search engine;
- exact query;
- filters/date limits;
- result count if available;
- papers retained;
- exclusion reason for near matches;
- follow-up query generated from the result.

The search log is evidence for the documented search boundary, not material for the manuscript.

## 8. Screening levels

### Level 0: title relevance

Exclude clearly unrelated work only.

### Level 1: abstract relevance

Determine whether problem, object, mechanism, or evaluation overlaps.

### Level 2: method-level relevance

Read methods/theory/experiments for papers that could collide with novelty.

### Level 3: closest-work forensic read

For the nearest papers, inspect:

- exact assumptions;
- mathematical formulation;
- theorem scope;
- algorithm updates;
- computational/resource cost;
- experimental protocol;
- negative results;
- limitations;
- implementation details where available.

Do not assess novelty from abstracts alone.

## 9. Closest-work minimum

Dissect at least 3-5 technically closest works for routine projects. Expand toward 20-40 nearest works when:

- the proposed object is generic;
- terminology is fragmented;
- multiple fields use equivalent mathematics;
- the novelty claim is central and high-stakes;
- the target is a peer-reviewed journal or top-conference submission;
- quantum advantage or a new theoretical framework is claimed.

## 10. Backward and forward snowballing

For each closest work:

- inspect key references defining the formulation;
- inspect later papers citing it;
- inspect papers citing the same foundational result;
- inspect related work by the same research groups without assuming authorship implies equivalence.

Stop only when new rounds no longer reveal materially different technical formulations, while documenting unresolved access limitations.

## 11. Negative-evidence search

Explicitly search for:

- failure;
- limitation;
- no improvement;
- negative result;
- instability;
- sensitivity;
- impossibility;
- lower bound;
- dequantization;
- classical simulation;
- replication failure;
- benchmark critique;
- leakage or evaluation flaw.

Positive-result-only search creates biased research design.

## 12. Review/survey usage

Use reviews to:

- identify terminology;
- build taxonomy;
- identify seminal and frontier works;
- find disagreement and open questions.

Do not cite a review instead of a primary paper when making a precise technical claim about that primary method, theorem, dataset, or experiment.

## 13. Evidence extraction record

For each retained paper record:

- bibliographic identity;
- publication status;
- venue type;
- problem/task;
- data/access model;
- formulation;
- assumptions;
- technical object;
- method;
- theorem/guarantee;
- algorithmic mechanism;
- complexity/resource cost;
- datasets;
- baselines;
- metrics;
- statistics;
- result scope;
- failure/negative evidence;
- reproducibility availability;
- exact claims this source can support;
- exact claims this source cannot support.

## 14. Citation-chain contradiction audit

When two papers disagree:

- compare populations/settings;
- compare assumptions;
- compare metrics;
- compare sample size and statistical unit;
- compare algorithm versions;
- compare access model/resource accounting;
- determine whether they are truly contradictory or simply non-comparable.

Do not manufacture false balance when one source has materially stronger evidence.

## 15. Search refresh points

Re-run literature search:

1. before final novelty claim;
2. before expensive main experiments when the project has a long development cycle;
3. before manuscript submission;
4. after major reviewer criticism about novelty or omitted prior work.

## 16. Search output

Produce:

- taxonomy;
- timeline;
- foundations list;
- closest-work matrix;
- contradiction/negative-evidence list;
- terminology-equivalence map;
- documented search boundary;
- unresolved prior-art risks;
- candidate gap statements that are explicitly hypotheses, not conclusions.
