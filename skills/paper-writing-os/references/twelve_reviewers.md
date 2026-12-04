# Twelve adversarial review lenses and closure ledger

## Contents
- Protocol
- Review lenses
- Severity
- Evidence-backed rebuttal

## Protocol
Use these as twelve *specialized angles* in an AI-assisted review, not twelve independent external experts. First identify strengths and contributions worth preserving. Reviewers should challenge claims proportionally rather than maximizing issue counts. For each potential finding record the affected paper location, exact claim, evidence, scientific consequence, reviewer question, and minimum corrective action. A meta-reviewer consolidates duplicates and explicitly separates `BLOCKING`, `MAJOR-NONBLOCKING`, and `MINOR/OPTIONAL`.

## Review lenses
1. Significance and central research question.
2. Primary prior art and novelty-equivalence search.
3. Formal object, estimand, and information boundary.
4. Theorem, proof, quantifiers, and hidden assumptions.
5. Algorithm, pseudocode, and code equivalence including edge branches.
6. Dataset, splits, leakage, and population independence.
7. Strong, simple, and closest baselines; budget fairness; ablations.
8. Statistics, uncertainty, confidence interpretation, and statistical unit.
9. Domain specialist (quantum, ML, optimization, systems, or security as applicable).
10. Resources, scalability, reproducibility manifest, and execution claims.
11. Figures, captions, tables, units, exact math, and source provenance.
12. Argument clarity, ethics, and official venue/track/formatting compliance.

## Severity
`BLOCKING`: credible causal path to invalidate a central theory, method, novelty claim, estimate, experiment conclusion, or mandatory submission requirement. `MAJOR-NONBLOCKING`: substantial limitation while the principal conclusion remains defensible. `MINOR/OPTIONAL`: styling, clarification, or incremental additions with no substantive consequence. No numerical reviewer score implies acceptance. A `NOT_READY` release state requires at least one documented blocker, not an arbitrary quota of minor concerns.

## Evidence-backed rebuttal
For each comment use `reviewer_id | issue_id | severity | location_before | exact_problem | evidence_locator | proposed_response | change_location | verification_action | verification_status | residual_risk`. Do not mark closure based only on an author assertion. If new experiments are out of scope, use correction or claim narrowing when sufficient; if a central missing baseline cannot be resolved without a new run, disclose the remaining scientific limitation rather than pretending the issue vanished. Separate actual editor decisions, reviewer text, author statements, and AI-generated critique.
