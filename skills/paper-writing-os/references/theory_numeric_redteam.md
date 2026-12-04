# Mathematics, algorithms, numerical evidence and security red team

Applies to theoretical ML/RL, quantum, dynamical systems, optimization, security and formal methods. A polished theorem environment is not proof.

## Verify derivations independently

Trace every symbol/domain/unit/assumption; derive gradients, Jacobians, Hessians, invariants, characteristic polynomials and limit cases independently of manuscript numerics. Distinguish local versus global, almost sure versus in expectation, asymptotic versus finite sample, pointwise versus uniform, exact arithmetic versus floating point and ideal simulator versus sampled/hardware behavior. Check whether special parameter choices admit a first integral or degeneracy defeating a generic statement. For a family of equilibria, never infer all-member stability from one selected equilibrium. If numerical equality supports a proof, identify the mathematical proposition requiring proof separately.

## Try to kill a theorem

Probe limiting values, zero/nonfinite denominators, boundaries, nonunique argmins, cycles, infeasible constraints, empty sets, ties, stochastic dependencies and missing measurability/integrability. Enumerate branches absent from idealized pseudocode (repair, abstention, early stop, tie handling, clipping) and determine whether a theorem covers them. Exhaustively enumerate microcases where feasible and compare executable reference oracles with optimized code. A matching finite set of tests does not turn an empirical property into a theorem.

## Check security/robustness validity

Write adversary capabilities and budget, attacks seen at development versus truly held out, threat/drift model, query/logging boundaries, complete controller versus submodule defense. Distinguish feature-space numerical perturbations from feasible problem-space attacks, certificate from empirical stress, and diffusion/correlation/image randomness diagnostics from cryptographic security. A 'robust' label requires explicit threat scope and credible stress evidence. Don't quietly promote target-known/few-probe to zero-shot.

## Quantum resource and advantage checks

Separate exact statevector, finite-shot simulator, noisy simulator and QPU. Enumerate data loading, qubit count, ansatz depth, entangling gates, queries, shots, mitigations, measurement, gradient estimator, transpilation, total classical and quantum compute and dequantized classical challengers. Confirm noise models and simulator seeds, hardware/backend/time when QPU results are quoted. Compare at *matched information and resource scope*. Formal oracle/query advantage is not end-to-end practical advantage.

## Decisions

Record direct observed counterexamples as `INVALIDATED` and explain what they invalidate, not everything nearby. If proof is incomplete, label `UNRESOLVED`; redesign without inventing missing claims. Preserve useful negative results and explicitly bound any remaining claims.
