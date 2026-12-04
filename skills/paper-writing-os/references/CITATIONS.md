# Citation identity, evidence support and bibliography hygiene

Open for literature-backed Introduction/Related Work, verified DOI lists, bibliography repairs, reference cross-checks or submission preflight.

## 1. Two different checks

**Metadata/identity**: verify title, author(s), year, correct venue/status, volume/pages if present, DOI/PMID/arXiv identifier against the official publisher/proceedings record or reliable scholarly metadata. A DOI-looking string is not proof it resolves. One bibliography key cannot secretly conflate two publications.

**Claim/source support**: inspect the actual relevant equation, result, limitation, population, metric and scope of the paper. A real, correctly cited paper can be irrelevant to the sentence. Assign `CONFIRMED/PARTIAL/REJECTED/BLOCKED` to each important claim-source pair. Distinguish abstract-only from full-text verification; inaccessible source -> `UNVERIFIED`, not confirmed.

For major novelty claims, independently try to refute support. Check strongest 3-5 closest works, substitutions, special cases and version changes rather than only matching keywords.

## 2. Record structure

Use a ledger:

`bibkey | exact bibliographic identity | DOI/URL | publication type/status | inspected section | manuscript claim | support level | remaining check`.

Preprints are labeled as preprints unless a peer-reviewed version has been verified. A dataset DOI and trial registration have separate entity types; neither automatically proves a paper claim. Record when a metadata database or source failed; do not assert broad search coverage not actually performed.

## 3. Local hygiene checks

Look for duplicate BibTeX keys, missing cited keys, unused definitions (informational, not automatically error), inconsistent author names, year/status drift, malformed DOI syntax, unescaped LaTeX symbols, inconsistent journal/proceedings metadata, placeholders and source-to-bibkey mismatch. Verify replacements with the same caution as original entries.

`python3 scripts/audit_manuscript.py path/to/main.tex --bib path/to/refs.bib` performs a limited static scan, not live DOI verification or proof of citation support. Check edited TeX compilation separately if tools exist.

## 4. Wording discipline

Replace unearned comparative claims ("all existing methods fail") with source-specific, setting-specific statements. Do not imply a controlled result from an observational paper or a proof from an empirical evaluation. Prefer short accurate paraphrases; avoid unlicensed long quotations.

## 5. If no live web or database exists

Do not make up citations or claim they have been cross-checked. Use sources supplied by the author, mark unverified metadata and precise sections for author verification. Continue drafting science that does not depend on invented references and deliver a transparent citation action list.
