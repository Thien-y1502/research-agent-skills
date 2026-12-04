# Idea, Literature, and Novelty Forensics

## Contents

1. Idea reconstruction
2. Significance audit
3. Two-pass ideation
4. Literature search architecture
5. Closest-work forensic card
6. Gap taxonomy
7. Novelty falsification
8. Novelty output contract

## 1. Idea reconstruction

Treat the initial research idea as a noisy observation of a research intention, not a validated research problem.

Produce five internal objects before proposing a method:

1. Surface idea - the literal proposal.
2. Intended scientific objective - what the researcher appears to want to understand or improve.
3. Scientific abstraction - the domain-independent problem underneath the application language.
4. Technical obstruction - the concrete reason existing methods may fail.
5. Research opportunity - the broadest defensible direction that remains testable and tractable.

Explicitly test whether the initial idea is too narrow, internally inconsistent, based on a false dichotomy, or already solved by a nearby formulation.

Steelman first, then red-team. Do not reject an awkwardly stated idea before reconstructing the strongest plausible version.

## 2. Significance audit

Before novelty, ask whether solving the problem matters.

Evaluate qualitatively:

- scientific importance;
- technical nontriviality;
- generality beyond one dataset or application;
- reuse potential of the method/theory/benchmark;
- relevance to active research questions;
- likely value if the result is negative;
- relationship to the researcher's broader programme.

Do not assign a fake numerical "Q1 score". State evidence, weaknesses, and unresolved risks.

## 3. Two-pass ideation

Use two rounds to reduce literature anchoring.

### Pass A - independent scientific reasoning

Generate candidate abstractions, mechanisms, mathematical objects, and falsifiers before reading the closest literature in depth. Label all candidates as hypotheses.

### Pass B - literature-conditioned reopening

After the landscape and closest-work analysis, discard collided candidates, refine surviving ones, and generate new candidates specifically targeting verified technical obstructions.

Do not simply rename literature limitations as contributions.

## 4. Literature search architecture

Use multiple query families:

- problem terms;
- method family terms;
- mathematical-object terms;
- objective/loss/update terms;
- assumption/access-model terms;
- dataset/task terms;
- mechanism terms;
- synonyms and older terminology;
- same method in adjacent domains;
- surveys/reviews for taxonomy discovery;
- backward references;
- forward citations;
- papers citing the closest work;
- latest papers since any source literature-freeze date.

Search foundations and approximately the most recent five years, then refresh through the current date before experiment freeze and again before submission.

Record search dates, databases/search engines, queries, inclusion logic, and why a paper is considered close.

Prefer publisher pages, DOI records, and primary papers for final evidence. Use surveys to discover the landscape, not to replace primary sources when a primary source exists.

## 5. Closest-work forensic card

For each closest work, extract:

- bibliographic identity and publication status;
- scientific problem and exact setting;
- input/output and information-access model;
- formal objective and constraints;
- assumptions;
- representation/state/object;
- mechanism and update rule;
- algorithm or system architecture;
- mathematical results and proof dependencies;
- computational/resource complexity;
- datasets/hardware/simulator regime;
- preprocessing and splits;
- baselines and tuning policy;
- metrics/statistics;
- strengths;
- failure modes;
- stated limitations;
- hidden limitations inferred from the design, clearly labeled as inference;
- exact dimensions on which a proposed new work may differ.

Use at least 3-5 deepest cards for any serious novelty claim. Expand to 20-40 nearest works when the field is crowded or the novelty boundary is subtle.

## 6. Gap taxonomy

Treat these as weak novelty by default:

- method X has not been applied to domain Y;
- no paper combines modules A and B;
- no paper uses dataset D;
- a slightly different architecture size or optimizer;
- a renamed framework with the same objective/update/assumptions.

Stronger candidate gaps may involve:

- missing representation or state variable;
- invalid or overly restrictive assumption;
- missing observable or identifiability condition;
- information-access limitation;
- optimization pathology;
- scalability/resource bottleneck;
- robustness/generalization failure;
- transfer limitation;
- missing theoretical characterization;
- impossibility/boundary result;
- unmodeled interaction;
- evaluation blind spot;
- lack of fair comparator under a realistic budget.

A strong gap must explain why the limitation matters and how evidence could show that the proposed mechanism resolves it.

## 7. Novelty falsification

Actively search for reasons the method is not new.

Search:

- exact names;
- synonyms;
- historical terminology;
- same equations under different notation;
- equivalent objective functions;
- equivalent update rules;
- equivalent constraints;
- same representation with different branding;
- same mechanism in another application;
- conference version vs journal version;
- preprint vs published version;
- cited and citing neighborhoods;
- dequantized/classical equivalents for quantum work.

For every method candidate, build a Novelty DNA record:

- scientific obstruction;
- proposed technical object;
- why existing objects are insufficient;
- mathematical formulation;
- mechanism;
- algorithmic consequence;
- expected property;
- required assumptions;
- closest equivalent formulations;
- semantic-equivalence risk: HIGH/MEDIUM/LOW;
- current novelty state.

If a materially equivalent formulation is found, mark `FAIL`, `MERGE`, or `REDESIGN`. Do not rescue the claim by changing terminology.

## 8. Novelty output contract

Allowed wording after a strong audit:

"No materially equivalent formulation was located within the documented search boundary."

Disallowed wording unless independently justified beyond a literature search:

"This is the first..."
"No prior work exists..."
"The method is proven novel..."

Document the search boundary, date, unresolved risks, and closest collisions so the statement can be revisited before submission.
