# Scientific-content-preserving format-only mode

## Contents
- Entry conditions
- Protected content
- Allowed operations
- Differential audit

## Entry conditions
Use only when the author requests format, layout, or venue-template conversion without scientific revisions. Official target template rules override generic preferences, but do not authorize scientific rewrites. Freeze a baseline SHA-256 of source text and list protected regions before editing. Working copies must preserve all author-supplied sources.

## Protected content
Title, abstract, authorship facts unless explicitly corrected, methods, definitions, equations, theorem statements, proofs, pseudocode, actual datasets/results, tables, figures, citations/DOI, and reference identities. Do not silently remove Appendix or Supplemental Materials that a venue permits or demands; ask only for genuinely consequential ambiguities.

## Allowed operations
Documentclass and official template structure; margin or font changes only as officially required; author layout blocks only with known verified details; bibliography formatting (e.g., BibTeX to inline bibitem, preserving each entry exactly); float placement and linebreaking that leave symbols and content unchanged; cross-reference and label repairs without altering meaning. If a venue requires a scientific or metadata change outside the conversion scope, record it as pending instead of altering content silently.

## Differential audit
Compute a source diff and compare pre/post protected content after normalizing whitespace or comment-only changes where appropriate; explicitly report unavoidable macro differences. Compile and visually inspect both article prose and captions/math if tools are available. No linter can prove full semantic identity; manual math and figure comparison is mandatory for high-stakes conversion. Retain a change log of all affected files and content hashes. Output only the requested artifacts and a brief exception report rather than an unrequested article rewrite.
