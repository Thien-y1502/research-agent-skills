# Manuscript Section Blueprints for Journal Articles


## Contents

- Purpose
- 1. Title
- 2. Abstract blueprint
- 3. Introduction blueprint
- 4. Related Work blueprint
- 5. Problem Formulation blueprint
- 6. Method blueprint
- 7. Theory blueprint
- 8. Experimental Design blueprint
- 9. Results blueprint
- 10. Ablation/mechanism subsection
- 11. Robustness/generalization subsection
- 12. Cost/resource subsection
- 13. Discussion blueprint
- 14. Limitations/Threats blueprint
- 15. Conclusion blueprint
- 16. Cross-reference discipline
- 17. Paragraph quality audit
- 18. Sentence quality audit
- 19. Final article identity check

## Purpose

Use this reference after evidence and claim freeze. These are logic blueprints, not canned prose. Adapt section order to the target journal while preserving the scientific dependency chain.

## 1. Title

The title should communicate:

- scientific object/problem;
- technical distinction when necessary;
- scope if a broad title would overclaim.

Avoid promotional terms and unsupported universality.

## 2. Abstract blueprint

Sentence/logic roles:

1. Define the scientific problem and consequence.
2. Identify the precise unresolved limitation.
3. State the central technical idea/object.
4. State the evaluation/theoretical scope.
5. Report the strongest frozen quantitative/theoretical evidence.
6. State the bounded scientific implication.

Checks:

- no unsupported novelty adjective;
- no citation unless venue convention truly requires it;
- no number absent from Results;
- no claim stronger than claim ledger;
- no internal process language;
- no unexplained acronym overload.

## 3. Introduction blueprint

### Paragraph 1: Problem and significance

Answer:

- What is the exact scientific problem?
- What failure/cost/knowledge gap follows if the problem remains unresolved?
- What operating conditions matter?

Avoid broad field-history filler.

### Paragraph 2: Prior capability and limitation

Synthesize leading solution families. Identify the limitation at the level of assumption, representation, access, optimization, guarantee, resource, or evaluation.

### Paragraph 3: Technical obstruction and central insight

State why the limitation is not fixed by simple tuning or module substitution. Introduce the new technical object/mechanism without implementation clutter.

### Paragraph 4: Evidence preview

State what evidence tests the idea: theorem, benchmark, robustness, resource analysis, or independent validation. Preview only frozen results.

### Paragraph 5: Contributions

Use 3-4 evidence-backed contributions at most. Each contribution must map to a concrete object and evidence.

## 4. Related Work blueprint

Organize by technical axes. For each axis:

1. What has been established?
2. Under which assumptions/settings?
3. What does not transfer to the current problem?
4. Which closest work is most relevant?
5. What exact technical distinction remains?

End the section with a positioning paragraph that does not merely say the work is "different." State how formulation/object/mechanism/evaluation differs.

## 5. Problem Formulation blueprint

Order notation by dependency:

- entities/indices;
- observed variables;
- target/state;
- decision variables;
- constraints;
- objective;
- access model;
- randomness/uncertainty;
- resource model.

For each equation, motivate before display and interpret afterward.

## 6. Method blueprint

### 6.1 Design motivation

Tie method design directly to the technical obstruction.

### 6.2 New technical object

Define precisely. State range/domain and operational meaning.

### 6.3 Mechanism

Explain how the object changes information flow, optimization, decision, or guarantee.

### 6.4 Algorithm

Provide steps consistent with equations and implementation, including projection, clipping, fallback, stopping, and invalid-state handling when relevant.

### 6.5 Complexity/resources

State cost with the dominant variables and omitted terms.

## 7. Theory blueprint

If theory is central:

- definitions;
- assumptions with interpretation;
- necessary lemmas;
- main theorem/proposition;
- proof;
- corollary only if scientifically meaningful;
- algorithmic consequence;
- empirical implication/boundary.

If a property is immediate from construction, state it as a property rather than manufacturing a theorem.

## 8. Experimental Design blueprint

### Datasets

State source, version, population/system, target, split, preprocessing, and leakage controls.

### Baselines

Explain each baseline's role and fairness/tuning budget.

### Implementation

State architecture, optimizer, training budget, software/hardware, stopping and selection. Do not mention notebook cells or Drive.

### Evaluation

State primary/secondary metrics, independent statistical unit, repetitions/seeds, uncertainty/test plan.

### Research questions

Map RQ -> experiment -> baseline -> metric -> statistical analysis -> Figure/Table.

## 9. Results blueprint

For each RQ:

1. State the answer in one scoped sentence.
2. Give the principal quantitative/theoretical evidence.
3. Give uncertainty/effect size.
4. Compare with the strongest relevant baseline.
5. Explain the mechanism evidence, if tested.
6. State adverse result/trade-off/boundary.

Do not narrate execution order.

## 10. Ablation/mechanism subsection

For each ablation:

- identify the component/intervention;
- state what rival explanation is being tested;
- report effect with uncertainty;
- avoid causal wording if the ablation changes multiple confounders.

## 11. Robustness/generalization subsection

Define the shift/perturbation. Report trend across severity or environments rather than only one point. Distinguish in-distribution robustness from OOD generalization.

## 12. Cost/resource subsection

Report resources relevant to the claim:

- runtime;
- memory;
- model/circuit calls;
- training budget;
- shots;
- state preparation;
- logical resources;
- communication.

Do not call compute-only latency end-to-end deployment latency.

## 13. Discussion blueprint

Suggested paragraph functions:

1. Explain the main observed pattern.
2. Discuss mechanism evidence and alternatives.
3. Discuss where the method helps.
4. Discuss where it fails or becomes costly.
5. Discuss generalizability and assumptions.

Label speculative explanations as hypotheses rather than established mechanisms.

## 14. Limitations/Threats blueprint

Cover only material limitations. Possible groups:

- construct;
- internal;
- statistical;
- external;
- computational/hardware;
- theoretical assumptions.

State what the study does not establish, followed by the strongest justified scope that remains.

## 15. Conclusion blueprint

Return to:

problem -> technical contribution -> strongest evidence -> bounded implication.

No new claims, no new citations, no long future-work list.

## 16. Cross-reference discipline

Before every major Figure/Table:

- introduce the scientific question;
- refer to the object;
- place the object as allowed by LaTeX;
- interpret it immediately afterward.

For Equation references, use Equation consistently and never begin the sentence with Equation.

## 17. Paragraph quality audit

For every paragraph ask:

- What is the paragraph's one job?
- What sentence introduces that job?
- What evidence/reasoning develops it?
- What sentence closes/transitions it?
- Is any sentence actually part of another paragraph?

## 18. Sentence quality audit

Flag:

- multiple independent claims in one sentence;
- repeated identical openings;
- vague pronouns;
- noun stacks;
- unnecessary passive stacking;
- promotional adjective without evidence;
- internal workflow terminology;
- unsupported causal verbs.

## 19. Final article identity check

The manuscript must read as a self-contained scientific article. A reviewer should not need access to the research workflow to understand the scientific method and evidence.
