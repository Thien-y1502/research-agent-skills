# Reviewer Red-Team Failure Library


## Contents

- Purpose
- 1. Novelty failures
- 2. Theory failures
- 3. Method failures
- 4. Data failures
- 5. Baseline failures
- 6. Experiment failures
- 7. Statistics failures
- 8. Quantum failures
- 9. Figure/table failures
- 10. Writing failures
- 11. LaTeX/release failures

## Purpose

Use this as an adversarial checklist before manuscript freeze. The items are derived from recurring scientific and editorial rejection modes.

## 1. Novelty failures

- closest work missing;
- novelty described as a combination of known modules;
- application-only difference presented as method novelty;
- equivalent formulation under different terminology not searched;
- new dataset presented as sufficient novelty;
- novelty claim depends on weak baseline;
- target journal literature ignored;
- preprint/journal version confusion.

## 2. Theory failures

- theorem restates construction;
- hidden assumption;
- theorem covers one algorithm branch only;
- lemma and theorem analyze different sequences;
- bound applies to a variable not used in the update;
- proof omits degenerate/boundary cases;
- empirical observation described as guarantee;
- metric does not test theorem quantity;
- double counting terms/resources;
- notation changes between theory and code.

## 3. Method failures

- technical obstruction not stated;
- method assembled before gap is established;
- key component has no scientific role;
- fallback/clipping/projection omitted;
- algorithm lacks stopping/failure handling;
- complexity ignores dominant calls/preprocessing;
- implementation differs materially from equations.

## 4. Data failures

- train/test leakage;
- temporal/future leakage;
- preprocessing fitted on all data;
- duplicate or entity leakage;
- statistical unit confused with rows;
- class/event counts absent;
- label construction unclear;
- dataset chosen for favorable result rather than claim relevance.

## 5. Baseline failures

- weak or outdated comparator;
- closest method omitted;
- proposed method receives larger tuning budget;
- extra data/features/privileged information;
- stronger backbone explains gain;
- compute/resource budget hidden;
- quantum method compared only to weak classical baseline.

## 6. Experiment failures

- one metric used to support multiple unrelated claims;
- no mechanism-isolating ablation;
- no negative control;
- insufficient seeds/repetitions;
- cherry-picked seed/dataset/severity;
- robustness tested at one convenient point;
- failed runs omitted;
- test set repeatedly used for development;
- simulator timing called deployment latency.

## 7. Statistics failures

- bootstrap rows instead of independent units;
- folds treated as independent samples without justification;
- no effect size;
- significance claimed without test;
- multiple comparisons ignored;
- threshold tuned on test;
- uncertainty band undefined;
- practically trivial effect presented as important.

## 8. Quantum failures

- classical CSV called quantum-native data;
- data loading/state preparation ignored;
- shots ignored;
- statevector results presented as hardware evidence;
- noise model unspecified;
- barren-plateau/trainability not considered at scale;
- dequantization/tensor-network comparator omitted;
- physical/logical qubits confused;
- mitigation/QEC overhead ignored;
- accuracy gain called quantum advantage;
- small toy instance presented as scalable.

## 9. Figure/table failures

- object not referenced;
- caption cannot stand alone;
- uncertainty undefined;
- misleading axis range;
- unreadable font at final size;
- heatmap too dark;
- 3D used decoratively;
- result table highlights non-significant differences as decisive wins without statistical backing;
- decimal precision suggests false certainty;
- prose repeats every number instead of interpreting.

## 10. Writing failures

- generic AI-like opening;
- report/notebook language;
- internal version labels;
- excessive jargon/acronyms;
- long stiff sentences;
- short disconnected sentences;
- vague pronouns;
- promotional or unsupported evaluative adjectives;
- inconsistent cross-reference conventions (mixing `Figure`/`Fig.`, `Table`/`Tab.`, or `Equation`/`Eq.`);
- Conclusion introduces new claims.

## 11. LaTeX/release failures

- undefined references;
- duplicate labels;
- orphan equations;
- missing figure or bibliography files;
- non-standard source layout contradicting the official venue template;
- essential core evidence hidden in an appendix/supplement instead of the main article;
- placeholder text;
- PDF compiles but has visual overflow.
