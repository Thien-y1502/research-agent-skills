# Domain-aware checks without universalizing one field

Use this reference only for applicable scientific domains. Treat a field-specific practice as a question to resolve, not an automatic requirement or an excuse to demand unfunded experiments.

## AI / ML / NLP / multimodal models

Identify model and training regimes (scratch/fine-tune/LoRA/frozen feature), encoder, input context, head, objective, training data access, pretraining contamination risk, inference mode and system dependencies. Common issues:

- Leakage by speaker, dialogue, document, time, identity, near-duplicate, or pretraining overlap; calibration and threshold choice on test labels.
- Claimed architecture differs from code (extra head, omitted loss, gradient reversal placement, tensor dimensions or inconsistent fusion operation).
- Baseline fairness: dataset version, preprocessing, hyperparameter budget, backbone, LoRA rank, model size, epochs, token budget and compute, not just name and accuracy.
- Evaluation statistics: independent samples and runs, macro vs micro average, per-class imbalance, multiple seeds when appropriate, uncertainty and out-of-domain coverage.
- Attribution: if contrastive and adversarial losses co-occur, isolate which is linked to the observed change only with an actual ablation or narrower claim.
- Language: task-specific metric definitions, class ontology, shift labels and annotation uncertainty.

## Optimization / reinforcement learning

Define objective, feasible set, stochastic oracle, online/offline access, horizon or discount, update schedule, comparator class and complexity measure. Distinguish per-iteration convergence, sample complexity, wall-clock performance and robust control. Report random seeds/episodes/trajectories as nested units when dependent. Beware hindsight baseline advantages and tuning on evaluation environments.

## Quantum computing / quantum machine learning

Define input encoding, register width/qubits, Hilbert dimension, circuit depth, gates, entanglement, observable and output map, shot budget, noise/readout model, simulator vs hardware, gradient estimator and end-to-end classical preprocessing. A "quantum neuron" must specify a genuinely quantum operation rather than a renamed classical nonlinear transform.

Check five separate propositions:
1. **Well-definedness:** is the circuit an admissible quantum operation and the measurement rule physically valid?
2. **Expressivity:** what function class/operator family is realized, under which encoding/resources?
3. **Trainability:** are gradients/parameter-shift estimates available, and what are variance and barren-plateau risks?
4. **Performance:** can a reasonable classical surrogate and nonquantum baseline be compared under matched access and tuning?
5. **Complexity:** are state preparation, circuit compilation, shot cost, noise mitigation and classical optimization counted?

Never call a simulator benchmark evidence of hardware utility; never infer quantum speedup or superiority from improved test accuracy on a small simulated dataset. A claim about general quantum advantage needs an appropriate resource model and comparison (not just a qubit count).

## Cybersecurity and networking

Define threat model, attacker/defender information, authorized environments, dataset provenance, deployment constraints, network/traffic distribution and acceptable false-positive costs. Avoid uncontrolled real-world penetration attempts. Evaluate drift, robustness, class imbalance and privacy, with separate train/test attack families if claiming zero-day generalization.

## AI for science / medical or human data

Define scientific measurement uncertainty and biological/physical units. Avoid assuming independently measured samples are independent subjects. Consider external validation and subgroup performance when clinically relevant and feasible. Respect consent, privacy, legal restrictions and study-specific reporting standards; do not give clinical endorsement beyond demonstrated evidence.

## Cross-domain handoff

For each project record the domain-specific checks chosen, reason for inclusion and the material gaps. Never apply every checklist item as an unconditional acceptance threshold.
