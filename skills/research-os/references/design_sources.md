# Design Sources and External Pattern Audit

Audit refreshed: 2026-09-20. Public systems were used for architecture comparison only; no external skill is treated as a scientific authority.


## Contents

- 1. Scientific Agent Skills / K-Dense
- 2. STORM / Stanford OVAL
- 3. PaperQA2
- 4. OpenScholar
- 5. The AI Scientist / AI Scientist-v2
- 6. Agent Laboratory
- 7. Design decision

This file records public systems/skill libraries examined while designing Research OS. These sources are architectural references, not authorities for scientific claims in a manuscript.

## 1. Scientific Agent Skills / K-Dense

Public repository: https://github.com/K-Dense-AI/scientific-agent-skills

The public catalog reported 166 scientific skills at the audit date, including separate Experimental Design, Literature Review, Peer Review, Scientific Brainstorming, Scientific Critical Thinking, Scientific Visualization, and Scientific Writing components.

Useful patterns adopted conceptually:

- modular task-specific scientific skills rather than one undifferentiated prompt;
- separate literature review, research lookup, experimental design, critical thinking, peer review, scientific writing, and visualization responsibilities;
- deterministic local scripts for bounded structural validation;
- explicit human accountability and evidence traceability;
- source ledgers and reproducible workflows;
- explicit separation of experimental design from downstream statistical analysis;
- peer-review ordering that starts from question/design/unit of inference before statistics;
- local deterministic scripts bounded to structural checks rather than scientific judgment.

Research OS intentionally goes beyond generic modular catalogs in critical scientific-integrity directions: novelty collision search against mathematical equivalence; theory-algorithm-code-experiment consistency; final-test iteration integrity; resumable experiment execution workflows; Quantum/QML/QEC resource accounting; semantic citation-to-claim ledgers; venue-aligned manuscript and LaTeX hygiene checks; and one end-to-end research state machine.

Research OS extends these ideas by enforcing one end-to-end state machine, novelty falsification, theory-algorithm-code-experiment contracts, resumable execution templates, a quantum resource/advantage ledger, and venue-aligned manuscript and package checks.

## 2. STORM / Stanford OVAL

Public repository: https://github.com/stanford-oval/storm

Useful patterns:

- separate pre-writing research from writing;
- build an outline from researched perspectives before drafting long-form text;
- perspective-guided question generation and iterative follow-up questions;
- modular research and writing stages.

Important limitation for this skill:

STORM explicitly targets knowledge curation/Wikipedia-like writing and does not claim publication-ready scientific manuscripts. Research OS therefore uses the separation principle but adds scientific novelty, formal theory, experiments, statistics, source verification, and reviewer gates.

## 3. PaperQA2

Public repository: https://github.com/Future-House/paper-qa or compatible PaperQA2 mirrors.

Useful patterns:

- retrieval over scientific documents;
- citation-grounded synthesis;
- contradiction detection;
- reusable indexes/caches and source manifests.

Adopted principle:

No scientific claim should be treated as supported merely because the model recalls a paper. Retrieval provenance and exact semantic support must be checked.

## 4. OpenScholar

Paper: OpenScholar: Synthesizing Scientific Literature with Retrieval-augmented LMs (2024).

Useful patterns:

- specialized scientific retrieval over a very large corpus;
- citation-backed answers;
- self-feedback loop;
- benchmarked citation correctness.

Adopted principle:

Scientific literature synthesis needs retrieval and citation verification separate from prose generation.

## 5. The AI Scientist / AI Scientist-v2

Repositories/papers by Sakana AI:

- https://github.com/SakanaAI/AI-Scientist
- AI Scientist-v2 paper/repository when available.

Useful patterns:

- iterative idea -> implementation -> experiment -> visualization -> manuscript -> review loop;
- explicit experiment management;
- automated review as a development aid.

Critical limitation explicitly addressed in Research OS:

Independent evaluations of autonomous research systems have reported novelty mistakes, failed experiments, weak citation coverage, structural manuscript problems, and even hallucinated results. Research OS therefore does not allow code generation to count as execution, does not allow automated review to certify correctness, and requires returned human-executed evidence, fail-closed validators, novelty collision search, and claim freezes.

## 6. Agent Laboratory

Paper: Agent Laboratory: Using LLM Agents as Research Assistants (2025).

Useful pattern:

- literature -> experimentation -> report/writing stages with human feedback.

Adopted principle:

Human feedback at stage boundaries is retained. Expensive experiment execution remains explicitly human-controlled in the researcher's authorized compute environment.

## 7. Design decision

Research OS is intentionally not a fully autonomous "paper factory." The control objective is scientific integrity and traceability:

- literature before novelty;
- falsification before method claims;
- theory mapped to code;
- experiment specification before final evidence;
- human-executed compute when required;
- result forensics before manuscript drafting;
- claim freeze before prose;
- deterministic validators only for deterministic properties;
- manual/reasoning review for semantic novelty, proof validity, causal inference, and citation support.
