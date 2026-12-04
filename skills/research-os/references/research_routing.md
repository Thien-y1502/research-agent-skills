# Research OS: Integrated Research Workflow

## Contents
- Task routing
- Novelty and kill/pivot gates
- Quantum and proof gate
- Figure-first experiment gate
- Frozen evidence and result gate
- Bounded handoff and scripts

## Task routing
Route by actual intent, not by the presence of the word 'research'.
- `IDEA`: read `references/IDEA_REDTEAM.md`, `references/LITERATURE.md` and core novelty checks; for top-conference goals also read `references/top_conference_decision_quality.md`; output significance, closest-work comparison, failure conditions and prioritized viable research directions.
- `LITERATURE`: verify bibliographic identity **separately** from proposition support; search terminological and mathematical equivalence, primary source, nearby literature, and negative results. Emit a search-boundary ledger.
- `THEORY`: read `references/THEORY_PROOF.md`, `references/DOMAIN_ROUTING.md`; establish assumptions, types, formal proof obligations, counterexamples, mathematical-domain-specific checks and implementation mapping.
- `EXPERIMENT`: read `references/EXPERIMENT.md`, `references/FIGURE_RESEARCH_DESIGN.md`; design the smallest decisive fair tests, statistical unit, sample sizes, splits, budgets, falsifiers and figure manifest before execution.
- `EVIDENCE`: read `references/RESULTS.md`, `references/FIGURE_EVIDENCE_AUDIT.md`; inspect raw results and their derived figures without changing a frozen protocol.
- `FULL RESEARCH`: apply the core state machine and all required evidence gates, then produce a `research-handoff/v1` artifact if handing off to `paper-writing-os` (if installed).
An isolated task does not require irrelevant phases. Never skip a scientific dependency merely to deliver a positive verdict faster.

## Novelty and kill/pivot gates
For important method novelty, identify: closest 3-5 primary works (expand if difficult), source availability, overlap, objective, technical object, representation, assumptions, access model, update equivalence, quantum/classical substitutes, and search limits. Record separately (a) paper existence, (b) source support for an exact novelty proposition, and (c) whether the proposed difference survives reparameterization and cross-domain equivalent-method tests. See `references/IDEA_REDTEAM.md` for structured adversarial questions. Define a `KILL` trigger (e.g. equivalent operator already known), a `PIVOT` trigger (e.g. theorem remains useful though accuracy gains vanish), and the strongest remaining scientifically supported contribution. A paper application count is not a novelty proof.

## Quantum and proof gate
Combine `references/THEORY_PROOF.md`, `references/DOMAIN_ROUTING.md`, the quantum research protocols, and `references/quantum_precision.md`. Distinguish (1) complete deduction under assumptions, (2) counterexample search and numeric microcases, and (3) theorem/algorithm/code equivalence. Never present tests or simulator outcomes as proof. Audit state-preparation overhead, CPTP maps when relevant, measurement, noise, resources and strongest classical/dequantized comparator whenever a quantum advantage/resource claim is made.

## Figure-first experiment gate
Before final test results, map each RQ to a falsifiable metric, independent unit, baseline, uncertainty plan, planned figure/table, and source columns needed. Use `assets/figure-storyboard-template.md` and `assets/figure-manifest-template.json`. A planned panel has status `PLANNED` or `NOT_TESTED`, not `VERIFIED`. A multiple-panel figure must specify raw source and allowed inference at panel level. Do not add panels retrospectively by inventing data.

## Frozen evidence and result gate
Use `references/frozen_evidence_policy.md`. Source raw returns dominate processed statistics, which dominate figures/tables, which dominate manuscript prose. Every evidence change invalidates dependent claims and renders unless the transformation is verified and explicitly allowed. Do not turn a frozen-project reviewer comment into an unapproved experiment plan.

## Bounded handoff and scripts
Use `references/shared_contract.md`, `references/HANDOFF.md`, `references/FIGURE_MANIFEST.md` and `references/handoff_adapter.md`. Keep base ledgers authoritative and export rather than overwrite. Run `scripts/validate_handoff.py`, `scripts/validate_figure_manifest.py`, and `scripts/audit_contract.py` as structural checks. Preserve the validator suite, research states, R0-R4 semantics and human submission decision.
