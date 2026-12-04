# Reproducibility, Provenance, and Release Standard

## Purpose

Use this reference throughout the project, not only at the end. Reproducibility is part of scientific evidence.

## 1. Minimum reproducibility record

Maintain:

- README/run order;
- environment/dependencies;
- code version;
- configs;
- seed list;
- dataset identifiers/checksums where permitted;
- split identifiers/checksums;
- preprocessing configuration;
- hardware/backend metadata;
- raw result summary;
- processed results;
- figure/table generation path;
- expected outputs;
- license/usage constraints;
- known deviations and failed runs.

Never include passwords, tokens, credentials, personal identifiers, or hard-coded personal paths.

## 2. Deterministic vs stochastic reproduction

Record which components are intended to be deterministic and which are stochastic. For stochastic results, reproducibility means the protocol and distribution of results are reproducible, not necessarily bit-identical outputs.

## 3. Environment capture

Record at least:

- Python/runtime version;
- major library versions;
- CUDA/driver when relevant;
- accelerator;
- OS/runtime image when available;
- quantum SDK/backend version when applicable.

## 4. Dataset provenance

Do not redistribute restricted data illegally. Store stable retrieval instructions, version IDs, checksums, and preprocessing scripts when raw redistribution is not permitted.

## 5. Result provenance

Every final table/figure should be regenerable from archived processed/raw outputs through a documented script/notebook path.

## 6. Failure preservation

Keep failure logs and invalid experiment markers. Do not overwrite failed runs as if they never occurred.

## 7. Research artifact vs manuscript package

The research artifact may contain subdirectories, logs, configs, checkpoints, and validators.

The final manuscript submission package contains only files required by the target venue to compile the article, such as `main.tex` (and any venue-template section files), bibliography, external figure files, and official class/style files.

Internal ledgers and experiment logs do not belong in the submission ZIP unless the venue explicitly requests them as a separate artifact.

## 8. Final release checks

Before calling a research artifact reproducible, verify:

- documented execution order;
- dependencies install;
- paths are portable;
- dataset retrieval is clear;
- seeds/configs are present;
- final result generation does not depend on hidden manual edits;
- figures/tables regenerate;
- no secrets/personal paths;
- license/third-party restrictions are respected.
