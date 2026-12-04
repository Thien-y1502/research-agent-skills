# Scientific Manuscript Logic and Writing Standard


## Contents

- Purpose
- 1. Article-level argument
- 2. Five levels of logic
- 3. Article voice
- 4. No report language
- 5. No superficial AI prose
- 6. Title
- 7. Abstract
- 8. Introduction
- 9. Contributions
- 10. Related Work
- 11. Problem formulation
- 12. Method
- 13. Theory
- 14. Experimental Design
- 15. Results
- 16. Discussion
- 17. Limitations/Threats to Validity
- 18. Conclusion
- 19. Equation/Figure/Table language
- 20. Paragraph anti-stiffness rules
- 21. Acronyms
- 22. Page budget
- 23. Appendix and Supplementary Material policy
- 24. Final prose audit

## Purpose

Use this reference when drafting or revising the scientific article. The output is a journal/conference article, not a project report, lab report, notebook summary, progress log, or AI-generated template.

## 1. Article-level argument

Before drafting, construct this argument graph:

scientific problem -> why the problem matters -> what current methods establish -> precise unresolved obstruction -> proposed insight/object -> formulation/method -> theory -> experimental questions -> evidence -> bounded conclusion.

If a central arrow is unsupported, do not compensate with more prose.

## 2. Five levels of logic

### Sentence

One principal scientific claim or operation per sentence. Secondary clauses are allowed only when they clarify rather than bury the main point.

### Paragraph

Each paragraph should have a clear function:

- topic/purpose;
- reasoning/evidence;
- implication/transition.

Do not mix unrelated literature, method, result, and limitation claims in one paragraph.

### Section

Each section answers a scientific question. Remove sections that only store leftover material.

### Cross-section

Important claims should trace:

Introduction -> Method/Theory -> Experiment -> Result -> Discussion -> Conclusion.

### Whole manuscript

The paper should read as one argument, not independently generated sections pasted together.

## 3. Article voice

Use precise, natural academic English aligned with the target venue's style guide and explicit author instructions:

- keep scientific claims grounded in evidence rather than promotional author narration;
- verify pronoun antecedents (`it`, `its`, `this`, `that`, `these`, `those`) so every referent is unmistakable;
- avoid vague promotional adjectives;
- use concrete scientific subjects when they make the technical claim clearer than awkward passive constructions.

Bad:

"It is demonstrated by the experiment that ..."

Better:

"The experiment demonstrates ..."

## 4. No report language

Do not write manuscript phrases such as:

- in this report;
- the work completed;
- current version;
- latest run;
- notebook-generated;
- uploaded artifact;
- checkpoint;
- PASS/FAIL gate;
- result package;
- internal audit;
- handoff;
- V1/V2/V3;
- code cell;
- Overleaf package contains.

Internal research governance must never leak into article prose.

## 5. No superficial AI prose

Remove patterns such as:

- generic opening claims about rapid growth/importance;
- repetitive "Moreover/Furthermore/Additionally" chains;
- stacked abstract nouns;
- repeated sentence templates;
- excessive framework/module names;
- unsupported superlatives;
- generic closing sentences;
- contribution lists that restate section titles.

Transitions must express scientific relation, not merely connect sentences.

## 6. Title

Treat the title as a claim. Avoid words such as universal, optimal, guaranteed, practical quantum advantage, real-world, robust, or scalable unless evidence supports that scope.

The title should identify the scientific object/problem, not advertise the paper.

## 7. Abstract

The Abstract should normally contain:

1. problem;
2. precise limitation/gap;
3. method or technical idea;
4. evaluation scope;
5. strongest verified quantitative/theoretical result;
6. bounded conclusion.

Every number must trace to frozen Results evidence.

Do not overload the Abstract with module acronyms, implementation trivia, literature review, or unsupported novelty words.

## 8. Introduction

Recommended logical sequence:

Paragraph 1: define the problem and scientific consequence.

Paragraph 2: explain what leading solution families can and cannot address.

Paragraph 3: isolate the technical obstruction and introduce the central insight without implementation clutter.

Paragraph 4: preview the evidence and tested regimes.

Paragraph 5: state 3-4 evidence-backed contributions at most.

Do not jump from a broad field statement directly to the proposed method.

## 9. Contributions

A contribution should map to a verifiable object:

- new formulation;
- new technical object;
- algorithm/estimator/objective;
- theorem/analysis;
- evaluation protocol/benchmark insight;
- strong empirical finding with reusable scientific value.

"Extensive experiments" is not a scientific contribution by itself.

## 10. Related Work

Synthesize by technical axes rather than chronological paper summaries.

Possible axes:

- assumptions;
- representation;
- access model;
- optimization;
- guarantee;
- uncertainty;
- robustness;
- computational/resource cost;
- deployment condition;
- evaluation design.

For each group explain:

- what the literature establishes;
- what remains unresolved under the present setting;
- how the current study differs technically.

Do not use Related Work as a citation dump.

## 11. Problem formulation

Introduce notation in dependency order. Define only symbols that are used.

For each quantity with physical/system meaning, state units/range/interpretation where relevant.

Do not hide assumptions in notation.

## 12. Method

Organize by why -> what -> how.

For each method subsection answer:

- What enters?
- What transformation/operation occurs?
- Why is the operation necessary?
- What leaves the block?
- What property is expected?
- Where is the property tested?

Avoid implementation-first prose such as hidden size or optimizer settings before the scientific mechanism is clear.

## 13. Theory

Use Definition -> Assumption -> Lemma -> Theorem/Proposition -> Consequence only when the dependency is scientifically necessary.

For every central theorem provide:

- statement;
- assumptions;
- interpretation;
- proof;
- algorithmic consequence;
- empirical implication/boundary when relevant.

Do not create decorative theorem chains.

## 14. Experimental Design

Describe science, not notebook operation.

Include:

- datasets;
- preprocessing;
- split;
- baselines;
- implementation details necessary for reproduction;
- tuning budget;
- compute/hardware;
- metrics;
- statistics;
- RQs;
- robustness/ablation design.

Do not mention cells, Drive, checkpoint files, internal version names, or ZIP packages.

## 15. Results

Organize around scientific questions rather than chronological experiment execution.

For each result use:

finding -> quantitative comparison -> uncertainty -> mechanism evidence -> boundary/trade-off.

Do not read the table aloud in prose.

Report adverse metrics, failure regimes, or cost trade-offs when they materially bound the claim.

## 16. Discussion

Separate:

- established observation;
- supported mechanism;
- plausible explanation;
- untested hypothesis.

Discuss why the result may occur, where the method helps, where it fails, resource cost, and what can/cannot generalize.

## 17. Limitations/Threats to Validity

State concrete limitations:

- construct validity;
- internal validity;
- statistical validity;
- external validity;
- data limitations;
- hardware/resource limitations;
- assumption limitations.

Do not use generic future-work filler. Do not self-destruct a valid scoped claim; state exactly what the evidence does and does not establish.

## 18. Conclusion

The Conclusion may synthesize established results only. Do not introduce a new metric, claim, citation-dependent premise, or future-work list.

## 19. Equation/Figure/Table language

Follow the official venue style guide for cross-reference conventions (for example, `Equation`/`Figure`/`Table` or `Eq.`/`Fig.`/`Tab.`), and keep the chosen convention consistent throughout the manuscript without mixing forms.

Follow venue formatting norms for tables and emphasis; avoid decorative emphasis that is not tied to statistical or interpretive clarity. Official class formatting should never be hacked to override template conventions.

## 20. Paragraph anti-stiffness rules

Avoid multiple adjacent sentences with the same subject-verb skeleton.

Avoid overly short disconnected sentences that create a list-like rhythm.

Avoid extremely long sentences with multiple independent scientific claims.

Use semantic transitions based on contrast, cause, condition, or consequence.

## 21. Acronyms

Introduce only abbreviations that materially reduce repetition. Avoid naming every module with an acronym. Define once and use consistently.

## 22. Page budget

Confirm the project-specific page limit from the official venue guidelines or author instructions. Never assume a default page count.

When over limit:

- remove repetition;
- compress exposition;
- combine redundant visuals;
- narrow weak secondary claims;
- retain evidence needed to support core claims.

Do not alter margins or fonts to bypass page limits, and never hide essential core evidence outside the main article when reviewers evaluate the main paper on its own.

When under limit, add scientific value rather than filler: mechanism analysis, failure mode, robustness, cost, or threats to validity.

## 23. Appendix and Supplementary Material policy

Follow the official venue guidelines and explicit author instructions regarding Appendices and Supplementary Material. All evidence essential to support the central claims must remain in the main article; Appendices or Supplements, when permitted by the venue, are suitable for full proofs, extended tables, reproducibility artifacts, and negative results.

## 24. Final prose audit

Check:

- can a technical reviewer state the problem/gap/method after one read?
- does every contribution map to evidence?
- does every paragraph advance the argument?
- are terms defined before use?
- are claims scoped?
- are numerical statements traceable?
- are citations attached to the sentence they support?
- is internal-process language absent?
- is the prose natural rather than template-like?
