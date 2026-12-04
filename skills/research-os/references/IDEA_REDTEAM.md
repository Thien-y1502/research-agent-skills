# Idea design and adversarial red-team

Open when a new research direction, disruptive contribution, project pivot, top-journal potential, or one-shot research proposal is requested. Optimize for testable scientific distinctiveness rather than an impressive name.

## 1. Reframe before proposing a mechanism

Write a one-sentence `Problem Gap` and a separate `Technical Obstruction`. A gap is a documented absence/limitation relative to a task and setting. An obstruction explains *why* present mechanisms fail or require a trade-off. A motivation-only sentence (e.g., "AI is growing rapidly") is neither.

Then define the *technical object*: operator, measurable quantity, decision problem, estimator, representation, model class, theorem statement, or design principle. State which part is inherited and which is changed. Require a falsifiable mechanism: what mathematical or empirical behavior should differ, and from which most relevant comparator?

## 2. Generate and score alternatives

Create at least two materially different candidate mechanisms for a broad idea (not synonyms). Compare them across six axes, using `high/medium/low/unknown` with stated reasons:

`(a) novelty boundary; (b) obstruction addressed; (c) formalizability; (d) decisive test feasibility; (e) compute/data budget; (f) value of a negative outcome`.

Do not use a numerical weighted score unless weights have explicit decision rationale. Prefer one direction for which a decisive *failure* is informative and affordable.

## 3. Strongest attacks before endorsement

- **Closest-work attack:** show the most threatening genuine prior paper and why it may subsume the mechanism.
- **Trivial-equivalence attack:** try a simpler classical or existing-method reformulation that preserves the prediction.
- **Confounder attack:** could data split, compute, model scale, tuning budget, feature access or preprocessing explain gains?
- **Theory attack:** will guarantees require assumptions stronger than intended use or ignore an implemented approximation?
- **Experiment attack:** would a negative, null or mixed result be interpretable with the proposed measurement unit?
- **Practical attack:** does the core experiment fit the researcher's compute constraints, including accessible local or Colab simulation?

Classify attacks as refuted, unresolved, or fatal to the present claim. Do not erase unresolved issues.

## 4. Kill criteria and pivot conditions

Before an experiment, write at least one criterion that would reject the novelty mechanism, and one narrower conclusion still supportable if performance is mixed. Example form (not an observed result):

`If the proposed operator is algebraically identical to comparator C under assumption A, remove the operator-novelty claim and pivot to a new estimator or constrained regime.`

`If fair baselines match the primary metric within uncertainty, investigate efficiency/robustness only if those outcomes were specified and measured; otherwise conclude no demonstrated improvement.`

A pivot must change the actual technical object or guarantee/setting; a renamed method is not a pivot.

## 5. Top-conference acceptance-value gate

When a Top Conference is the target, consult `references/top_conference_decision_quality.md`. Evaluate *independently* the value to a specific community, originality against the closest work, soundness of the proposed decisive evidence, and clarity of the central insight. An original combination, a carefully evidenced negative result, or a theory-only contribution can be valuable; SOTA gains, new model names and a large theorem count are not mandatory nor sufficient. Identify the strongest alternative explanation and the exact observation/theorem that would change the conclusion before recommending expensive runs.

## 6. One-shot direction output

Provide: title as a working label; core RQ; closest work and gap; obstruction; defined proposed object; mechanism; proof/testable properties; minimal baseline and ablation plan; budget; strongest remaining attack; kill/pivot criterion; prioritized next action. Write `HYPOTHESIZED` beside new claims. Avoid asserting suitability for Nature, NeurIPS or a Q1 journal before evidence exists.
