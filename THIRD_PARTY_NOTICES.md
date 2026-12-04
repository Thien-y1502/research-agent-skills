# Third-Party Notices and Acknowledgements

This repository uses dual licensing for original material:
- Code and scripts (`.py`, `.ps1`, `.sh`): **MIT License** (`LICENSE`)
- Documentation, skill prompts, schemas, and reference markdown: **CC BY 4.0** (`LICENSE-docs`)

Original utility scripts under `tools/` were written freshly from scratch using the Python 3 standard library. No third-party non-commercial code is vendored in this repository.

## Related Upstream Open-Source Projects (MIT — Linked, Not Vendored)

1. **`cathrynlavery/diagram-design`** — MIT License  
   Repository: <https://github.com/cathrynlavery/diagram-design>  
   `skills/scientific-figure-studio/` publishes only newly authored scientific figure planning, provenance, code-fidelity, quantum circuit inspection, and plotting starter modules. Users who also need general non-scientific editorial diagrams and multi-format diagram export tools should install `cathrynlavery/diagram-design` directly from upstream.

2. **K-Dense `scientific-agent-skills`** — MIT License  
   Repository: <https://github.com/K-Dense-AI/claude-scientific-skills>  
   Referenced as a complementary upstream ecosystem for domain-specific scientific libraries and workflows; not bundled in this repository.

3. **Cloudflare `security-audit` (`security-audit-skill`)** — MIT License  
   Repository: <https://github.com/cloudflare/skills>  
   Referenced as an external security auditing skill; not bundled in this repository.

## Non-Commercial External Projects (CC BY-NC 4.0 — Linked Only, Not Vendored)

The following projects use **Creative Commons Attribution-NonCommercial 4.0 (CC BY-NC 4.0)** and are **not** copied or bundled into this repository:

1. **`academic-research-skills`** (CC BY-NC 4.0) — Linked for independent discovery only; zero files vendored.
2. **`figures4papers`** (CC BY-NC 4.0) — Linked for independent discovery only; zero files vendored.

## Conceptual and Academic Design Influences

The research workflow design, evidence-first verification gates, literature synthesis structure, and multi-stage review patterns were conceptually informed by publicly documented research-agent systems (no code or text copied):

- **Stanford STORM** (structured outline and multi-perspective synthesis)
- **PaperQA2** (evidence-grounded citation verification and contradiction checking)
- **OpenScholar** (retrieval-grounded scholarly synthesis)
- **The AI Scientist** (iterative hypothesis, experiment, and review separation)
- **Agent Laboratory** (explicit research phase separation with human oversight)
- **Nature-Paper-Skills** (structured scientific reporting and visual QA principles)
