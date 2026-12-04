# Worked Research Patterns

## Contents

- Purpose and use
- Pattern A: narrow ML idea to falsifiable research program
- Pattern B: classical-data QML without quantum-advantage overclaim
- Pattern C: AI-for-QEC with physical-system metrics
- Pattern D: result iteration without test-set tuning
- Pattern E: manuscript argument and object placement
- Pattern F: adversarial peer-review concern construction
- Anti-pattern library

## Purpose and use

Use the examples below as reasoning patterns, never as text to copy into a manuscript. Every project requires a fresh literature search, project-specific formulation, actual evidence, and current venue verification. Numbers are deliberately absent or symbolic to prevent fabricated evidence.

The examples demonstrate how to transform vague research activity into explicit scientific objects, falsifiers, evidence links, and bounded claims.

## Pattern A: narrow ML idea to falsifiable research program

### Weak starting idea

"Add an adaptive weighting module to a deep model and test whether accuracy improves."

The idea is too weak because a module addition does not identify a scientific obstruction. The apparent novelty may collapse to reweighting, curriculum learning, focal loss, adaptive sampling, uncertainty weighting, or another established mechanism.

### Step 1: reconstruct the problem

Ask:

- What failure of existing methods matters?
- Under which distribution, resource, access, or feedback condition does the failure occur?
- What quantity cannot be represented, estimated, or optimized correctly?
- Which existing family is the nearest technical comparator?

A stronger problem statement might become:

"A learner must allocate a finite sequential decision budget when residual uncertainty is heterogeneous across targets, yet existing policies observe progress only through immediate reward and therefore cannot distinguish exhausted from unresolved targets under the same reward signal."

The obstruction is now informational rather than cosmetic.

### Step 2: novelty collision search

Search separately for:

- residual learning budget;
- remaining uncertainty as state;
- adaptive curriculum under finite horizon;
- budget-aware RL;
- value-of-information scheduling;
- knowledge tracing plus planning;
- uncertainty-aware bandits;
- constrained MDP formulations;
- equivalent state augmentation under another name.

A new method is not justified until equivalent objectives, update rules, and state representations are compared.

### Step 3: technical object

Possible object:

`residual-resolution state`: a task-level vector estimating unresolved target mass under the remaining intervention budget.

The object must have:

- a formal domain;
- an estimator;
- assumptions;
- computational cost;
- a role not already provided by the base policy state.

### Step 4: mechanism

The mechanism must explain why the object changes decisions. Example structure:

residual-resolution state -> distinguishes equal-reward but unequal-unresolved states -> changes action ranking near budget exhaustion -> improves target completion under fixed budget.

The mechanism is falsified if matched states with different residual-resolution values do not produce meaningful policy differences or if a classical uncertainty feature provides the same benefit.

### Step 5: experiments

RQ1: Does the method improve the prespecified primary outcome under a fixed decision budget against the closest budget-aware baseline?

RQ2: Does removing the residual-resolution object eliminate the gain while retaining architecture and tuning budget?

RQ3: Does the mechanism remain under graph-size/domain shift?

RQ4: What additional compute and sample cost is required?

Required evidence includes a matched ablation and a strong classical alternative, not merely vanilla PPO or a weak static policy.

### Step 6: claim

Acceptable claim form:

"Under the evaluated finite-budget settings, the residual-resolution state is associated with improved target completion relative to the matched comparators, with the mechanism supported by the registered ablation."

Unacceptable claim form:

"The framework optimally solves adaptive learning."

## Pattern B: classical-data QML without quantum-advantage overclaim

### Weak starting idea

"Encode tabular data into a variational quantum circuit and compare accuracy with logistic regression."

The design is scientifically weak because:

- the classical comparator is likely too weak;
- state-preparation/encoding cost may dominate;
- simulator execution does not establish hardware utility;
- finite-shot behavior may differ from statevector behavior;
- a tensor-network or kernel approximation may reproduce the model;
- trainability may collapse as qubits/depth grow.

### Step 1: define the access model

Record explicitly:

- classical samples are given;
- classical preprocessing is allowed or restricted;
- encoding map and precision;
- state-preparation depth/cost;
- coherent data access is not assumed unless physically justified;
- shots and measurement bases;
- backend/noise model;
- whether gradients use parameter shift, SPSA, adjoint simulation, or another estimator.

### Step 2: define the scientific question

A defensible question might be:

"Under equal information access and a fixed end-to-end evaluation budget, does the chosen quantum representation provide a measurable performance-resource trade-off not reproduced by optimized classical kernels, neural baselines, or tensor-network surrogates?"

The question can yield a negative result.

### Step 3: baseline frontier

Include as applicable:

- linear/logistic model;
- optimized tree ensemble;
- MLP of matched or stronger capacity;
- classical RBF/polynomial kernel;
- closest published QML comparator;
- tensor-network/dequantized surrogate;
- parameter-count-matched and compute-aware controls.

Do not define fairness solely by equal parameter count. Information access and tuning budget matter.

### Step 4: resource ledger

Record:

- encoding time/depth;
- physical/logical qubits where applicable;
- circuit depth;
- two-qubit gate count;
- parameters;
- shots per observable and total shots;
- measurement groups/bases;
- quantum calls per optimization step;
- mitigation overhead;
- transpilation/backend details;
- classical optimization and postprocessing;
- wall-clock only when measured comparably.

Use the end-to-end cost principle:

C_total = C_encode + C_stateprep + C_quantum + C_shots + C_mitigation/QEC + C_classical + C_I/O.

### Step 5: trainability and mechanism checks

For a variational circuit, examine:

- gradient variance versus qubit count/depth;
- initialization sensitivity;
- shot-noise effect;
- noise-induced optimization changes;
- entanglement/resource ablations only when operationally meaningful;
- matched circuits with the claimed resource removed where possible.

### Step 6: evidence language

If only a simulator experiment is run, the evidence level remains simulation. A higher predictive score does not establish practical quantum advantage.

Acceptable:

"The simulated circuit achieves a favorable predictive trade-off in the evaluated regime, while the resource analysis does not establish hardware-level or practical quantum advantage."

Unacceptable:

"Quantum advantage is demonstrated because QNN accuracy is higher."

## Pattern C: AI-for-QEC with physical-system metrics

### Weak starting idea

"Use a Transformer decoder and report F1 score."

A decoder paper is not primarily an NLP/ML benchmark. The scientific target is error-correction performance under a defined code/noise/readout regime.

### Step 1: define the physical setting

Record:

- code family and distance;
- syndrome extraction schedule;
- physical error model or device dataset;
- leakage/correlated errors if modeled;
- measurement error;
- decoder input latency assumptions;
- logical operation/memory task;
- training versus deployment distribution.

### Step 2: choose system metrics

Primary metrics may include:

- logical error rate;
- threshold/crossover behavior;
- decoding latency;
- memory lifetime;
- failure probability per round/cycle;
- resource/compute cost.

ML loss or F1 can be diagnostic but should not replace the physical objective.

### Step 3: baseline frontier

Compare against domain-native methods such as MWPM, union-find, belief propagation, or other appropriate modern decoders, not only neural baselines.

### Step 4: drift and generalization

A credible AI-for-QEC study should test relevant changes:

- error rate;
- correlated noise;
- calibration drift;
- code distance;
- unseen syndrome regimes;
- latency/resource constraints.

### Step 5: claim boundary

If all data are simulated, state that physical-device validity remains unestablished. If device data are used, distinguish retrospective device traces from prospective online deployment.

## Pattern D: result iteration without test-set tuning

### Scenario

Experiment V1 is frozen and executed. The proposed method underperforms the strongest baseline on the primary outcome but reveals unstable optimization.

### Wrong response

- remove the weakest seeds;
- change the primary metric;
- increase tuning budget only for the proposed method;
- repeatedly inspect the same final test while changing architecture;
- omit the failed V1 from the research record.

### Correct response

1. Preserve V1 results and failure diagnostics.
2. Classify the failure: implementation defect, optimization instability, wrong theoretical assumption, insufficient representation, unfair protocol, or genuine method weakness.
3. Identify the smallest scientifically justified change.
4. Record V1 -> V2 in the iteration log.
5. If the final test informed the redesign, demote the inspected test evidence to development evidence.
6. Use a fresh holdout, temporal period, dataset, or independent confirmation when feasible.
7. Report persistent negative findings when they bound the method.

A V2 win is not confirmatory if V2 was designed by repeatedly observing the same final test.

## Pattern E: manuscript argument and object placement

### Scientific chain

Problem -> gap -> technical object -> method -> theory -> RQ -> result -> bounded conclusion.

Every central manuscript artifact should attach to that chain.

### Equation example

Bad order:

Equation appears first, variables are explained later, and the quantity is never used again.

Correct order:

1. explain why the quantity is required;
2. define the quantity;
3. explain symbols, domain, units/range, orientation, estimator, and cost;
4. use the quantity in the algorithm/theorem;
5. refer back to the Equation when the role matters;
6. test the claimed property experimentally when appropriate.

Keep Equation cross-reference naming (`Equation` vs `Eq.`) consistent throughout the manuscript.

### Figure example

Bad:

A colorful architecture diagram includes arrows that have no corresponding operation in the algorithm.

Correct:

Every arrow corresponds to actual data, control, measurement, or feedback flow. The prose introduces the scientific purpose before the float, the caption states setting/scope, and the following prose interprets the Figure without merely repeating labels.

### Table example

Bad:

The best mean is bolded even though confidence intervals overlap and the statistical unit is unclear.

Correct:

The Table reports the prespecified estimate and uncertainty with meaningful precision. The prose states whether the observed contrast is statistically/practically supported, and any table emphasis follows the target venue's conventions.

## Pattern F: adversarial peer-review concern construction

### Weak review comment

"The novelty is weak and more experiments are needed."

The comment is not actionable and provides no evidence.

### Strong novelty concern

"The claimed residual-state contribution in Section 3 appears close to the state augmentation used by [specific source] because both encode unresolved target mass and enter the policy update through the same decision variable. The manuscript should identify a mathematical or operational difference beyond terminology and application domain. If no such difference exists, the novelty claim should be narrowed."

### Strong proof concern

"The transition from Equation X to Equation Y exchanges expectation and minimization without a stated condition. The result therefore remains unverified at that step. A sufficient condition, alternative argument, or counterexample analysis is required before the theorem can support the stated guarantee."

### Strong experiment concern

"The bootstrap resamples rows although multiple rows arise from the same seed/model. The effective independent unit therefore appears to be the seed/model rather than the row. Confidence intervals should be recomputed at the independent unit or the dependence structure should be modeled explicitly."

### Strong QML concern

"The comparison excludes state-preparation and shot cost while the classical baseline includes end-to-end preprocessing and inference. The reported timing therefore does not establish an end-to-end quantum resource advantage. A comparable access/cost ledger and stronger classical/tensor-network challenger are required."

## Anti-pattern library

Reject or repair the following patterns:

- novelty claimed from a new application alone;
- a theorem that restates a definition;
- an assumption described only as "standard";
- an experiment whose baseline has less information or tuning opportunity;
- bootstrapping dependent rows as independent samples;
- selecting the best seed and reporting that seed as representative;
- interpreting simulator latency as deployment latency;
- interpreting hardware proof-of-concept as practical advantage;
- using a review article instead of the closest primary paper for a novelty claim;
- citing a paper because the title sounds relevant without checking the supported scope;
- adding equations that never affect algorithm, proof, or experiment;
- adding figures/tables that are never interpreted;
- writing manuscript process language such as notebook, checkpoint, version, upload, or PASS/FAIL;
- mixing Figure/Fig., Table/Tab., or Equation/Eq. conventions in the same manuscript;
- using Appendix or Supplementary Material to omit essential core evidence required by the main article;
- deviating from the official venue template's source structure or submission packaging rules.
