# Operating workflow and decision records

Open this file for end-to-end research or to repair a broken handoff. The purpose is an auditable scientific direction, not a long verbal brainstorm.

## 1. Intake and operating modes

Start with a concise state table: `question`, `domain`, `target contribution`, `target venue (if any)`, `data/code available`, `result status`, `budget`, `frozen constraints`, and `user-authorized changes`. Mark unavailable items `UNKNOWN`, not false.

Modes:
- `DISCOVER`: idea -> verified frontier -> one promising route.
- `CHALLENGE`: attack novelty, assumptions, and closest-work differences.
- `FORMALIZE`: mathematics, proofs and counterexample search.
- `EXPERIMENT_CONTRACT`: prespecify feasible decisive comparisons, no results invented.
- `AUDIT_RESULTS`: provenance, leakage, statistics, conclusion bounds.
- `REVIEW`: skeptical scientific and venue review of available record.
- `FULL`: combine needed phases; skip irrelevant phases, but never skip the gap-to-evidence logic.

Do not ask for a result file when only an experiment plan is requested; do not manufacture a dataset when only an idea exists. A paper-writing request after frozen results belongs to `paper-writing-os` (if installed) with the research handoff.

## 2. Seven objects, one chain

| Object | Author-facing question | Minimum evidence/record |
|---|---|---|
| Problem gap | What is not solved, and for whom? | 3-5 closest works and scope limits |
| Technical obstruction | Why do current approaches fail in a mechanism-relevant way? | counterexample, limitation, impossibility, cost, or demonstrated mismatch |
| Technical object | What *new, operationally precise* object will be studied? | formal definition and relation to inherited constructs |
| Method | How is that object implemented or computed? | algorithm, inputs, update rules, costs, implementation mapping |
| Guarantee/testable property | What should hold and when? | theorem+proof, or falsifiable empirical prediction |
| Experiment | Which result could refute that property? | estimand, units, baselines, splits, conditions, uncertainty |
| Bounded conclusion | Exactly what is supported in the observed regime? | audited measured outcomes, limitation, evidence IDs |

If an arrow in the chain has no justification, stop upgrading claims and identify the smallest missing object or test.

## 3. Gate scorecard

G0 scope; G1 closest work; G2 mechanism; G3 proof; G4 experiments; G5 observed evidence; G6 writeability. For each record `PASS/PARTIAL/BLOCKED/NOT_APPLICABLE`, reason, evidence ID, minimal remedy and whether user approval would be required. Gate failure does not force abandonment; it determines what is safe to say.

Novelty and empirical strength must be assessed independently: a new formulation can lack evidence; a strong benchmark result can be non-novel. A theorem can be mathematically correct but irrelevant to the claimed model; a practical application can be useful without a general theorem.

## 4. Decision log

Use the following compact entries, in chronological order:

`DECISION_ID | date | question | selected choice | alternatives rejected | evidence | frozen? | authorized-by`

For a locked study, append interpretation or audit findings without replacing the original protocol. When a change is requested, record it as a new version, never rewrite prior evidence silently.

## 5. Output and handoff

A research direction is actionable when it contains: one RQ, one contribution mechanism, exact assumptions, direct closest works, method sketch, 2-4 decisive research questions/hypotheses, proposed independent units, fair baselines, one critical ablation, feasibility and budget, null outcome interpretation, and a bounded publication story. It need not claim guaranteed novelty or successful performance.

Use `references/HANDOFF.md` for structured evidence transfer to `paper-writing-os` (if installed). Only values derived from inspected evidence may be `VERIFIED`. When only prose analysis is requested, provide the same concepts in readable prose without requiring a JSON file.

## 6. Stop and release conditions

Stop escalating a claim at the first unsupported causal link. Stop searching when strongest closest works, likely equivalents and the core novelty boundary have been examined enough for the **requested** scope; log remaining search coverage gaps. Stop asking for reruns if protocol is frozen. A responsible end state can be `promising but not established`, `viable with narrow claim`, `not distinguishable from prior art`, or `blocked by evidence`, with the chain explaining why.
