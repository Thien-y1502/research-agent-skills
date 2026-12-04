# Revision, Rebuttal, and Reviewer-Concern Resolution

## Purpose

Use this reference after external review or internal red-team review. The objective is to resolve scientific concerns with evidence, not to win an argument rhetorically.

## 1. Concern ledger

For each reviewer concern record:

- reviewer ID;
- concern ID;
- exact issue;
- manuscript location;
- claim affected;
- severity;
- evidence requested;
- proposed action;
- completed action;
- new evidence;
- manuscript change;
- final resolution state.

Resolution states:

- RESOLVED;
- PARTIALLY_RESOLVED;
- UNRESOLVED;
- CLAIM_DOWNGRADED;
- CLAIM_REMOVED;
- OUT_OF_SCOPE_WITH_JUSTIFICATION.

## 1A. Top-conference borderline decision triage

When the review involves a top conference, read `references/top_conference_decision_quality.md`. Map actual reviewer and AC comments to the four axes (originality, significance, soundness, clarity) using the *venue's actual scale and year*. Preserve confidence, evidence inspected, and the objection's causal path to the main conclusion. Rank up to three changes most likely to resolve evidence-backed, decision-changing concerns. Avoid arithmetic averaging of reviewer scores, simulated-panel voting, speculative acceptance probabilities or expensive experiments requested only for cosmetic completeness. Rebuttal must identify the actual evidence that would change a concern; if none is available, narrow the claim and report residual risk.

## 2. Classify the concern

Distinguish:

- misunderstanding caused by writing;
- missing citation/prior art;
- novelty collision;
- theorem/proof error;
- method ambiguity;
- experiment weakness;
- baseline fairness issue;
- statistical flaw;
- missing robustness;
- resource/cost concern;
- figure/table issue;
- reproducibility issue;
- venue/scope mismatch.

The required response differs by class.

## 3. Evidence-first response

If the reviewer asks for evidence, do not answer only with explanation. Provide the required experiment, proof, analysis, citation, or scoped claim change when feasible.

## 4. Rebuttal grammar

A response should normally contain:

1. acknowledge the technical concern;
2. state the scientific resolution;
3. identify new evidence/change;
4. state where the manuscript was revised;
5. avoid claiming resolution beyond the added evidence.

Do not use defensive or dismissive language.

## 5. When the reviewer is wrong

Correct the misunderstanding with precise evidence and manuscript clarification. If the reviewer could reasonably misunderstand the original text, improve the paper even when the underlying science was already correct.

## 6. When the reviewer is right

Fix the issue. If the required evidence cannot be produced, narrow or remove the claim.

## 7. New experiments after review

Preserve the prior result and document why the new experiment was added. Avoid tuning the original final test until a favorable answer appears. Use independent confirmation where a material redesign occurred.

## 8. Novelty objections

Re-run literature search and semantic-equivalence audit. Compare the cited prior work at formulation/mechanism level. If collision is real, redesign or reposition rather than arguing from terminology.

## 9. Proof objections

Identify the exact proof dependency. Provide a corrected proof or downgrade/remove the theorem. Do not patch a gap with intuitive prose.

## 10. Statistical objections

Recompute with the correct independent unit, uncertainty, paired structure, multiplicity, and effect size. If the result loses support, update all related claims.

## 11. Response consistency

After revision, re-run claim, citation, figure/table, cross-reference, and LaTeX audits. A response letter claiming a change that is absent from the manuscript is a failure.
