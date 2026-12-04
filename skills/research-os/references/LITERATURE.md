# Literature search, verification, and novelty boundary

Open for search, literature review, closest-work comparison, academic citation audits, and novelty claims. Do not confuse search relevance, source quality, or citation count with whether a paper supports a scientific assertion.

## 1. Turn the question into query families

1. Decompose the claim into *task/problem*, *mathematical object*, *representation*, *objective or update rule*, *claimed property*, *information access*, and *application*.
2. Search exact language and aliases in English and field-native terminology; add foundational and adjacent-domain synonyms. For biomedical subjects, verify controlled vocabulary (e.g., MeSH) before using it as an established descriptor.
3. Search positive and negative formulations, earlier names, formal equivalences and field crossings: `bilinear`, `quadratic`, `second-order`, `tensor interaction`; `parameter-shift`, `gradient estimation`, `variational circuits`, etc. These are examples, not fixed required queries.
4. Search both foundational history and recent frontier; name the search date, sources actually queried, year policy and preprint policy.
5. Use forward/backward citation chasing when sources are accessible; absence of incoming edges in a metadata index is not proof a work is uncited.

## 2. Source and access hierarchy

For primary technical claims, prefer the publisher or official conference proceedings and accessible full text; next author-hosted accepted manuscripts; treat arXiv and other preprints as versioned preprints. Use Crossref/DOI resolver for bibliographic identity; OpenAlex, Semantic Scholar, PubMed/Europe PMC and other public indexes for discovery/relations as accessible. Do not imply these databases have been queried merely because a connector could query them. Paid indexes are never prerequisites to this Skill.

Log per query: `exact_query`, `date`, `source`, `attempted/succeeded/failed/skipped`, `candidate_count if known`, `records_inspected`, `filtering decisions`, `coverage_limits`. In ChatGPT-only work, a concise transparent log is sufficient.

Never merge a registered trial with its eventual publication merely because titles match. Treat updated preprint and published versions as related records, not as two independent studies.

## 3. Two independent verification tests

**Identity:** verify exact title, author(s), date/year, venue/series, DOI or arXiv/PMID identity and publication status via a primary or authoritative metadata record. A syntactically plausible DOI is not verified.

**Claim support:** inspect the exact relevant methodological statement, theorem, experiment or result in the source. Check study design, population/dataset, assumptions, comparator, metric, uncertainty and direction. Note whether support is direct, narrow, contradictory or inaccessible. For central claims, challenge the match with a second skeptical reading. Do not declare the full paper read when only abstract or metadata were accessible.

Support outcomes:
- `CONFIRMED`: accessible evidence supports the *bounded claim*; source metadata independently checked.
- `PARTIAL`: source supports only part, or source set incomplete; not yet eligible for an unqualified claim.
- `REJECTED`: proposed source does not support, has wrong population/metric, or contradicts it.
- `BLOCKED`: source inaccessible or verification unresolved; state exactly what could not be checked.

Record what text/section/figure supports the proposition and its publication state. If quotation is needed, keep it brief and within copyright limits. A source's existence is not proof of support.

## 4. Closest-work matrix (3-5 deep; more only if necessary)

| Work and verified ID | Technical object/assumptions | Mechanism and objective | Direct overlap | Evidence of difference | Remaining risk |
|---|---|---|---|---|---|
| Work A | ... | ... | ... | ... | ... |

For each work, read the method, essential equation, experimental setup and limitations where available. A matrix built from abstracts alone must be marked provisional. Compare *equivalent formulations*, not just names or applications. Note when an alleged novelty is just a new application of a known operator.

## 5. Novelty falsification

Try these attacks:
- exact method published under another name;
- equation equivalent up to variable change, factorization, limiting case, or parameter count;
- same estimator but different interface;
- earlier architecture contains the new block as special case;
- more favorable budget, preprocessing, data access, evaluation split, or classical counterpart explains improvement;
- strongest claim already disproved or limited by a negative result;
- apparent paper absence caused by search source, year, paywall, or language coverage.

Report three distinct conclusions: `what appears established in prior work`, `what appears different but not yet verified`, `what new proposition or falsifiable test remains`. Phrase no search result as `not found within searched coverage`, never `first-ever`.

## 6. Deliverables

Return search log, 3-5 closest-work deep comparison, verified bibliography ledger (DOI/URL + date/version), honest novelty boundary and one next research action. When a specific reference cannot be verified, mark `UNVERIFIED` and do not use it to assert novelty. The search task is not finished by a plausible bibliography list alone.
