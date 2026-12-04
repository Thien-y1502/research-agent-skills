# Evidence-backed scientific peer review

Use for top-journal readiness, internal red team, grant direction reviews or an adversarial audit after planning/results. Be demanding about *what is claimed* but fair about study scope and frozen experiment constraints. For Top Conference readiness or borderline/rejected decisions, **also** load `references/top_conference_decision_quality.md` for venue/year-specific and contribution-type-aware criteria, AC-style decision synthesis, and decision-changing evidence tests.

## 1. First reconstruct the strongest supported paper

Before criticism, write: the research question, main contribution, best available evidence, exact claim scope and 2-3 genuine strengths. Compare against closest work rather than assuming weak novelty. Do not downgrade an honest narrow paper merely because it lacks an unfunded follow-up.

## 2. Ten-lens audit

1. Problem importance and target reader.
2. Literature completeness, closest-work positioning and novelty falsification.
3. Mathematical definitions and computational/physical information access.
4. Technical obstruction and relation to proposed mechanism.
5. Theorem assumptions, proof soundness, and algorithm-to-theory match.
6. Experimental independent unit, dataset splits, leakage/selection.
7. Fair baselines, ablations, measurement choice and comparability.
8. Statistics, uncertainty, robustness and negative outcomes.
9. Resource cost, scalability, reproducibility, data/code ethics.
10. Narrative, figures, claims and venue fit.

For each concern report **location -> precise issue -> checked evidence -> impact on which claim -> smallest sufficient remedy**. Do not say "need more experiments" without proving why the *current claim* requires them. Under frozen results prefer narrowing or reorganizing the argument when scientifically sufficient.

## 3. Severity and burden of proof

- `BLOCKING`: central claim invalid, unsupported or internally contradictory; cannot fix by style alone.
- `MAJOR_NONBLOCKING`: important uncertainty or missed comparison; paper may survive with calibrated scope.
- `MINOR`: readability, traceability, presentation or citation cleanup.
- `NOT_TESTED`: unable to check because source/code/raw result absent; do not assert a defect.
- `OPTIONAL`: future improvement, explicitly not required for current conclusion.

Never inflate trivial requests into `BLOCKING`. A manuscript can be reviewable even with `UNVERIFIED` limitations if they are truthfully bounded and do not support the core contribution.

## 4. Decision output

Give two separate judgments: `scientific credibility of current claim` and `readiness for target venue`. A viable contribution does not guarantee acceptance; differences between Nature, NMI, IEEE, ACL, NeurIPS or another venue are evaluated by the actual official scope and policies, not a generic ranking label.

Finish with the top 3 safe edits and a conditional release state: `READY_TO_DRAFT`, `DRAFT_WITH_LIMITATIONS`, `EVIDENCE_BLOCKED`, or `READY_FOR_VENUE_CHECK`, explaining exactly why. Do not predict acceptance probabilities.
