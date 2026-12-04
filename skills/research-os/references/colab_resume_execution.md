# Optional Resumable Google Colab Execution Engine


## Contents

- Purpose
- 1. Execution contract
- 2. Persistent root
- 3. Persistent structure
- 4. Configuration identity
- 5. State machine
- 6. Stage granularity
- 7. Seed-level resume
- 8. Mid-training checkpoints
- 9. Atomic writes
- 10. Logging
- 11. Compute-saving sequence
- 12. Dataset/split persistence
- 13. Result serialization
- 14. Figure generation
- 15. Package-on-completion
- 16. Auto-download
- 17. Recovery behavior
- 18. Integrity over convenience

## Purpose

Use this reference when Google Colab is selected as an optional execution backend for long-running experiment notebooks. The notebook is an execution artifact, not a manuscript. It must minimize reruns after interruption and preserve sufficient provenance for scientific audit.

## 1. Execution contract

The notebook should support:

- Run All from a fresh session;
- Google Drive mount;
- dependency installation with version capture;
- deterministic configuration snapshot;
- dataset/split verification;
- staged execution;
- per-stage and per-seed resume;
- model/optimizer checkpointing where training resumes mid-run;
- logs;
- raw outputs;
- integrity checks;
- final result ZIP creation and download.

Until executed and returned outputs are inspected, mark empirical execution `USER_EXECUTION_REQUIRED`.

## 2. Persistent root

Default:

`/content/drive/MyDrive/ResearchRuns/<project>/<experiment_id>/`

Use project and experiment IDs sanitized for filesystem safety.

## 3. Persistent structure

Recommended persistent tree:

- config/
- state/
- logs/
- checkpoints/
- partial_results/
- final_results/
- figures/
- tables/
- metadata/

The returned result ZIP may use a different evidence-oriented structure.

## 4. Configuration identity

Compute a canonical hash from scientifically material configuration fields, for example:

- method version;
- dataset version;
- split policy/hash;
- preprocessing;
- architecture;
- optimizer;
- training budget;
- tuning policy;
- seed list;
- quantum backend/noise/shots when applicable.

Exclude ephemeral fields such as timestamp from the identity hash.

## 5. State machine

At notebook start classify stored state:

- NEW: no prior compatible state;
- RESUME: compatible incomplete state;
- COMPLETE: compatible completed state;
- INVALIDATED: stored state exists but scientific identity differs.

Do not silently reuse INVALIDATED checkpoints.

## 6. Stage granularity

Use stages fine-grained enough to avoid expensive reruns, for example:

- environment setup;
- data acquisition;
- preprocessing;
- split generation;
- baseline-A seed-1 ... seed-N;
- baseline-B seed-1 ... seed-N;
- proposed seed-1 ... seed-N;
- ablation-X;
- robustness condition-Y;
- statistics;
- figure/table generation;
- package generation.

## 7. Seed-level resume

Persist a record for each independent repetition:

- method ID;
- seed;
- status;
- config hash;
- start/end time;
- checkpoint path;
- raw output path;
- exception if failed;
- validation status.

Skip only runs marked complete and validated under the current hash.

## 8. Mid-training checkpoints

When training is expensive, store at least:

- model parameters;
- optimizer state;
- scheduler state;
- current epoch/step;
- random generator states where feasible;
- best/last checkpoint distinction;
- validation history;
- config hash.

Do not resume a checkpoint under a changed architecture or incompatible optimizer state.

## 9. Atomic writes

For state/manifest/checkpoint metadata:

1. write to a temporary path;
2. flush/close;
3. read back/validate;
4. atomically rename/replace canonical path where filesystem semantics permit.

Keep the previous valid checkpoint until the new one is confirmed.

## 10. Logging

Log:

- stage start/end;
- resolved configuration;
- package versions;
- hardware/GPU;
- random seeds;
- dataset/split identities;
- resume decision;
- exceptions and tracebacks;
- elapsed time;
- checkpoint saves;
- completed-run counts.

Logs belong in the evidence package, never in manuscript prose.

## 11. Compute-saving sequence

Before full runs:

1. import/dependency smoke test;
2. data-download/parse test;
3. tiny preprocessing test;
4. one-batch or minimal-step forward/backward test;
5. one baseline sanity seed;
6. one proposed-method sanity seed;
7. only then full experiment.

## 12. Dataset/split persistence

Persist split indices or stable identifiers. On resume verify:

- dataset identity;
- row/entity count;
- split hash;
- preprocessing version.

Do not regenerate a random split from the same nominal seed without verifying that upstream ordering has not changed.

## 13. Result serialization

Use structured machine-readable formats for scalar/tabular results:

- CSV/Parquet when practical;
- JSON for manifests/configs;
- checkpoint-native binary only for model states.

Do not rely on notebook cell output as the only evidence.

## 14. Figure generation

Figures generated in notebook should:

- preserve source table/data used for each figure;
- use line/scatter/heatmap/Pareto/etc. based on the scientific question;
- distinguish methods by more than color when multiple curves are present;
- use light, readable matrix palettes;
- include uncertainty when scientifically required;
- export publication-capable vector format when supported, plus preview PNG.

The final manuscript may regenerate or refine the figure, but numbers must come from frozen evidence.

## 15. Package-on-completion

Create a ZIP containing at least:

- manifest.json;
- experiment_contract.json;
- environment.json;
- hardware.json;
- config snapshots;
- split manifest;
- raw_results/;
- processed_results/;
- statistics/;
- logs/;
- integrity/;
- figures/;
- figure_data/;
- cost/resource outputs;
- failure records.

For quantum add the complete resource ledger and backend/noise/transpilation metadata.

## 16. Auto-download

At the end, create the ZIP locally and copy it to Drive. Trigger browser download when Colab supports it, but keep the Drive copy as durable fallback.

## 17. Recovery behavior

If a session dies:

- remount Drive;
- recompute current scientific hash;
- verify stored state;
- resume only incomplete valid stages;
- do not recompute completed validated runs;
- regenerate final package after all required stages finish.

## 18. Integrity over convenience

Never skip a run because a file merely exists. Check status, hash, and expected content. A partial/corrupted output must not be treated as complete.
