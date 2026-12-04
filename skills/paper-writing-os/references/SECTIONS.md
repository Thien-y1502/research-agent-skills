# Section-level contracts for scientific manuscripts

Open when drafting or rewriting one or more sections. Use natural academic English in manuscript text. All examples below are **structural patterns**, not phrases to copy mechanically or results to invent.

## 1. Title

Accurately identify the object/task and distinctive contribution. Prefer specific nouns over "novel", "advanced", "powerful", "revolutionary". Use "first", "universal", "state-of-the-art", "foundation", "causal", or "quantum advantage" only with direct supporting evidence and venue-appropriate scope. For a method name, ensure its expansion and spelling match code and figures.

## 2. Abstract

Reader-facing logical roles:
1. Define stakes and target problem (field-general only as needed).
2. Explain exact unsolved obstruction; do not strawman prior work.
3. Introduce the technical object and mechanism.
4. Give the **most important actually measured** outcome with appropriate named comparator/context.
5. Give a second orthogonal validated finding only if essential.
6. End with one proportionate inference and boundary.

No fixed sentence count across journals. Preserve actual numbers, uncertainty and metric definition when supplied. Without results, write an explicitly prospective abstract only if requested; otherwise provide a no-fabrication outline with missing evidence markers, not sample scores.

## 3. Introduction

Move from an accessible reader problem to the specific technical obstruction. Situate 3-5 closest works by substantive difference, making the mechanism gap precise. Explain why the proposed technical object is a plausible response to that gap. Conclude with contributions and a brief preview of what evidence establishes. Don't open with a generic history of AI, "in recent years", a list of fashionable methods, or a novelty adjective unsupported by comparisons.

## 4. Related Work

Synthesize 2-4 technical axes instead of a chronological parade. For each axis identify state of the art, common assumptions, limitations within relevant scope and exact relation to this paper. Primary sources and paper identities must be verified; a source that is real but not supporting the comparative sentence must be replaced or the claim narrowed. Do not pad citations for perceived prestige.

## 5. Problem Formulation and Theory

Define symbol table (including dimensions, units and randomness), observations and information access, formal objective, constraints, estimand if appropriate, and assumptions. Separate inherited results (with checked citation), adapted derivation and proposed theorem. A theorem gets its complete proof, counterexample or explicit proof gap; do not call preliminary experiments mathematical validation. Keep notation synchronized with Methods and Appendix.

## 6. Methods / Proposed Approach

Expose a reproducible computational path: input -> representations/parameters -> operator -> outputs -> losses/objectives -> update/inference. Specify which claims rely on training vs frozen models. Include actual backbone/version, tuning method (e.g. LoRA if truly used), head definitions, loss terms/weights, optimizer, important hyperparameters, data procedure and resources to the extent known and relevant. Use pseudocode only if consistent with implementation. If code is unavailable, mark module-level details to check and avoid architectural inventions.

For quantum studies: encoding, circuit gates/depth, qubits, observables, shots, noise regime, gradient estimator, optimizer and classical compute must be explicit. Theoretical access assumptions must match simulation/hardware claims.

## 7. Results

Use an argument-first unit:

`Question/rationale -> relevant design and comparator -> measured result (metric/unit/uncertainty) -> minimal interpretation -> next scientific question`.

Results headings should name findings or precise tests rather than generic "Experiment 1" when appropriate. Figure calls state what was learned and refer to correct panels. Never phrase aggregate best score as a universal gain; do not infer causal mechanism without isolating evidence. Preserve null and adverse outcomes. Compare performance only under compatible evaluation definitions.

If evidence is frozen and no raw statistics are available, write from reported numbers with explicit validation boundary in notes to the author. Do not silently manufacture confidence intervals, significant differences, or unreported ablations.

## 8. Discussion and Conclusion

State which claim the evidence earns and why it matters within the evaluated regime. Compare directly with closest work; discuss plausible alternatives; identify concrete limitations (setting, data, sample unit, noise, scalability, dependence on pretrained components) without apologetic filler. Distinguish demonstrated usefulness from possible application. Avoid repeating every number or ending with a universal promise.

## 9. Abstract-to-figure consistency

Every quantitative Abstract claim must map to a Result, figure or table. Every headline figure must be referenced and interpreted in Results; legends must explain panels, symbols, metrics and uncertainty. Every theorem-level claim must match actual assumptions and proof status.

## 10. Prose editing hierarchy

Revise in this order: claim truth -> paragraph job -> reader logic -> precise nouns/verbs -> sentence clarity -> punctuation. Remove empty transitions, repeated self-evaluations and unsupported intensifiers; never erase a material condition or null result for brevity. Avoid forcing a uniform rhythm, a Nature-derived stylistic formula, or mechanical bans on individual words.

## 11. Special article types

For research notes, short communications, systems/datasets benchmarks, clinical studies, conference papers and Reviews, rederive section order and required exhibits from the specific official venue and article-type instructions. A review article needs its own search/synthesis scope; it does not require invented experiments.
