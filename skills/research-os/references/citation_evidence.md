# Citation and Evidence Standard

## Contents

1. Source hierarchy
2. Peer-reviewed and archival source policy
3. Bibliographic verification
4. Semantic verification
5. Literature-role mapping
6. Citation placement
7. Novelty and missing-work checks
8. Confidential peer-review search

## 1. Source hierarchy

Prefer the strongest source that directly supports the statement:

1. primary peer-reviewed journal article;
2. authoritative standards/official documentation for standards or technical specifications;
3. high-quality peer-reviewed review when synthesis is the claim;
4. top conference paper when the result is conference-native, seminal, or lacks a journal version;
5. preprint only when necessary for a very recent frontier and publication status is explicit.

Do not use GitHub, blog posts, vendor marketing, or secondary summaries as the primary scientific evidence for a claim that has a primary scholarly source.

## 2. Peer-reviewed and archival source policy

Build a bibliography grounded in verified primary peer-reviewed journal articles and flagship archival conference proceedings appropriate to the target field's publication norms.

Prefer the peer-reviewed archival version (journal or published conference proceedings) over an unrefereed preprint whenever both exist and match in content.

Quartiles and venue standings change over time. Verify current venue status at project time rather than hard-coding a permanent ranking.

## 3. Bibliographic verification

For every important citation verify, where applicable:

- exact title;
- author list;
- journal/conference;
- year;
- volume/issue;
- page range/article number;
- DOI;
- publication status;
- journal vs conference version relationship.

Flag:

- malformed DOI;
- duplicate references;
- preprint cited when a published version exists;
- metadata mismatches;
- retracted/corrected/updated status when material.

## 4. Semantic verification

Read the source passage/method/result needed to support the manuscript statement.

Classify support as:

- `VERIFIED`;
- `PARTIALLY_SUPPORTS`;
- `MISMATCH`;
- `SECONDARY_ONLY`;
- `OUTDATED`;
- `UNVERIFIED`.

Examples of failures:

- a paper reports empirical stability but is cited for a convergence guarantee;
- a result applies to one dataset but is cited for broad generalization;
- a simulator study is cited for hardware deployment;
- a review is cited as the original source of an equation when the primary derivation is known.

A citation that exists but does not support the sentence is a citation error.

## 5. Literature-role mapping

Each reference should have a reason to be present, for example:

- foundation/definition;
- original method;
- closest competitor;
- theorem/source of inherited formula;
- dataset/protocol;
- empirical precedent;
- known limitation;
- contradicting evidence;
- review/taxonomy;
- standard/specification.

Avoid citation padding and large citation clusters with unclear sentence-level support.

## 6. Citation placement

Place citations close to the exact supported clause or sentence. Avoid dropping a large block of citations at the end of a long paragraph when the reader cannot infer which source supports which assertion.

Do not cite a source simply because it is prestigious or because it belongs to the target journal.

## 7. Novelty and missing-work checks

Novelty claims require searches beyond the manuscript/reference list. Refresh closest work immediately before submission.

Use backward/forward citation chaining and semantic-equivalence queries. For a claimed first or absence-of-prior-work statement, prefer rewriting to a documented-search-boundary statement unless exhaustive evidence justifies stronger wording.

## 8. Confidential peer-review search

When reviewing unpublished work, do not paste confidential manuscript passages, unpublished titles, or unique new formulations into public search queries unless explicitly authorized.

Search using public cited-paper metadata, generic technical concepts, equations/object names that are already public, and nearby literature terms.
