# research-agent-skills

Neutral, English-only, evidence-first research, manuscript writing, peer-review, and reproducible scientific figure skills for **Codex CLI**, **Claude Code**, **Claude.ai (web)**, and **ChatGPT (web)**.

All skills follow the **current official target venue template, style guide, and explicit author instructions** rather than imposing private house formatting rules.

## Published Skills (`v1.0.0`)

| Skill | Purpose | Runtime Dependencies | Implicit Invocation |
|---|---|---|---|
| `research-os-core` | Core research integrity rules, conflict-resolution guide, pre-write/pre-submit checklists, twelve manuscript integrity gates, and modular task router (`M1`–`M12`) | None (Markdown only) | `false` (explicit invocation) |
| `research-os` | End-to-end scientific research workflow: problem reconstruction, novelty falsification, theory-code consistency, R0–R4 reproducibility, statistical/baseline audits, optional Colab backend support, and top-conference decision records | Python 3 stdlib (`numpy`, `matplotlib` optional for plotting helpers) | `true` |
| `paper-writing-os` | Evidence-first manuscript drafting, claim-evidence mapping, venue-aligned conventions, twelve-lens red-team peer review, PRISMA/rebuttal workflows, and manuscript text/citation audits | Python 3 stdlib (`numpy`, `matplotlib`, `Pillow` optional for figure utilities) | `true` |
| `scientific-figure-studio` | Reproducible scientific figure storyboarding, CSV-to-SVG/PDF/PNG starter plotting, figure provenance manifests, code-fidelity checks, quantum circuit inspection, and editable `.drawio` master auditing | Python 3 stdlib (`numpy`, `matplotlib`, `Pillow`) | `true` |

> **Release Scope Note:** Only the four skills listed above are published in `v1.0.0`. A fifth prose-editing module (`scientific-paper-humanizer`) is held out of `v1.0.0` pending upstream source-overlap verification and is not included in `skills/`, `dist/`, or plugin manifests.

## Tool-Powered Managed Edition (Agensi.io)

This GitHub repository remains **100% free, offline-first, and open-source** (`MIT` / `CC BY 4.0`). If you prefer a ready-to-run edition wired directly into live web/academic search, DOI verification, and visual QA without configuring external API keys yourself, the managed Agensi edition is live:

| Agensi Listing | Tier | Link |
|---|---|---|
| **Research OS Core** | Free | <https://www.agensi.io/skills/research-os-core> |
| **Live Literature & Novelty Falsification OS** | Pro (`$19`) | <https://www.agensi.io/skills/live-literature-novelty-falsification-os> |
| **Scientific Figure Studio Pro** | Pro (`$15`) | <https://www.agensi.io/skills/scientific-figure-studio-pro> |
| **Evidence-First Manuscript & 12-Lens Red-Team OS** | Pro (`$24`) | <https://www.agensi.io/skills/evidence-first-manuscript-12-lens-red-team-os> |
| **Complete Research OS Pro Bundle** | Bundle (`$39`, save `$19`) | <https://www.agensi.io/skills/complete-research-os-pro-bundle> |

## Repository Layout

```text
research-agent-skills/
├── .claude-plugin/          # Claude Code marketplace & plugin manifests
├── .github/workflows/ci.yml # Automated privacy, validation, sync, unit test & ZIP checks
├── shared/                  # Single source of truth for shared assets, refs, scripts & tests
│   └── sync_manifest.json   # Maps shared files -> skills/
├── skills/
│   ├── research-os-core/
│   ├── research-os/
│   ├── paper-writing-os/
│   └── scientific-figure-studio/
├── tools/
│   ├── sync_shared.py       # Sync shared/ -> skills/ (and --check)
│   ├── validate_skills.py   # Frontmatter, link, size, YAML & manifest validator
│   ├── privacy_gate.py      # Secrets, non-English, path & binary artifact gate
│   ├── build_zips.py        # Deterministic per-skill dist/<skill>.zip builder & --check
│   ├── install.ps1          # Windows PowerShell installer
│   └── install.sh           # POSIX bash installer
├── LICENSE                  # MIT License (code & scripts)
├── LICENSE-docs             # CC BY 4.0 (documentation & Markdown)
└── THIRD_PARTY_NOTICES.md   # Upstream attributions & linked non-commercial projects
```

## Installation Across Platforms

### 1. Codex CLI

Using the bundled installers (copies each skill into `~/.codex/skills/<name>`):

- **Windows (PowerShell):**
  ```powershell
  .\tools\install.ps1 -Target codex
  ```
- **macOS / Linux (bash):**
  ```bash
  ./tools/install.sh --target codex
  ```

Alternatively, copy any directory under `skills/<name>/` into a project's `.agents/skills/<name>/`, or use the universal CLI:

```bash
npx skills add Thien-y1502/research-agent-skills
```

### 2. Claude Code

Install directly from the plugin marketplace inside Claude Code:

```text
/plugin marketplace add Thien-y1502/research-agent-skills
/plugin install research-agent-skills@research-agent-skills
```

Or copy skills locally into `~/.claude/skills/<name>`:

- **Windows (PowerShell):** `.\tools\install.ps1 -Target claude`
- **macOS / Linux (bash):** `./tools/install.sh --target claude`

### 3. Claude.ai (Web) — `NOT_TESTED`

> **Verification Status:** Live upload in the Claude.ai web interface has **not been tested (`NOT_TESTED`)** in this release environment. Steps below follow official Claude Help Center documentation.

1. Download the desired per-skill archive (`<skill>.zip`) from **GitHub Releases (`v1.0.0`)** (or generate locally with `python3 tools/build_zips.py`).
2. In Claude.ai, open **Settings > Capabilities** and enable **Code execution** (required for skill scripts and file creation).
3. Open **Customize > Skills > `+` > `+ Create skill` > `Upload a skill`**.
4. **ZIP Folder-Wrap Nuance:** Release archives place `SKILL.md` directly at the ZIP root for cross-platform consistency. Official Claude Help Center documentation specifies that Claude.ai expects a top-level `<skill-name>/` directory inside the uploaded ZIP (for example, `research-os/SKILL.md`). If Claude.ai rejects root-level `SKILL.md`, wrap the extracted files inside a single `<skill-name>/` directory and re-zip before uploading.

### 4. ChatGPT (Web) — `NOT_TESTED`

> **Verification Status:** Live upload in the ChatGPT web interface has **not been tested (`NOT_TESTED`)** in this release environment. Steps below follow OpenAI Skills documentation.

1. Download the desired per-skill archive (`<skill>.zip`) from **GitHub Releases (`v1.0.0`)** (release ZIPs already place `SKILL.md` at the ZIP root, as expected by ChatGPT).
2. On an eligible ChatGPT plan (Business, Enterprise, Edu, or Healthcare with Skills enabled), open **Plugins > Skills > Add > Upload from your computer** and select `<skill>.zip`.

## Python Runtime Note (Windows vs POSIX)

- All skill documentation and examples use `python3` for POSIX compatibility.
- On Windows with the Python Launcher, substitute `py` for `python3` (for example, `py tools/validate_skills.py`).
- Optional plotting dependencies (`numpy`, `matplotlib`, `Pillow`) are listed in each skill's `requirements.txt`:
  ```bash
  python3 -m pip install -r skills/scientific-figure-studio/requirements.txt
  ```

## Local Verification & Packaging

All tooling scripts under `tools/` use only the Python 3 standard library:

```bash
python3 tools/sync_shared.py --check
python3 tools/privacy_gate.py --root skills --root shared --root tools
python3 tools/validate_skills.py
python3 tools/build_zips.py
python3 tools/build_zips.py --check
```

To run unit tests and self-tests (using `-B` to avoid generating `__pycache__`):

```bash
for s in skills/research-os skills/paper-writing-os skills/scientific-figure-studio; do
  python3 -B -m unittest discover -s "$s/tests" -v
done
python3 -B skills/research-os/scripts/self_test.py
```

## Upstream Links & Acknowledgments

- **`cathrynlavery/diagram-design` (MIT):** <https://github.com/cathrynlavery/diagram-design> — `skills/scientific-figure-studio/` publishes only newly authored scientific figure workflows, schemas, scripts, and templates. Install `cathrynlavery/diagram-design` directly from upstream for general non-scientific editorial diagrams and multi-format diagram export utilities.
- **K-Dense `scientific-agent-skills` (MIT):** <https://github.com/K-Dense-AI/claude-scientific-skills> — complementary upstream scientific skill collection (linked, not bundled).
- **Cloudflare `security-audit` (`security-audit-skill`, MIT):** <https://github.com/cloudflare/skills> — complementary upstream security audit skill (linked, not bundled).
- **`academic-research-skills` (CC BY-NC 4.0):** linked as an external non-commercial reference only; not vendored.
- **`figures4papers` (CC BY-NC 4.0):** linked as an external non-commercial reference only; not vendored.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for full notices and conceptual design influences.

## Licensing & Attribution

- **Code & scripts (`.py`, `.ps1`, `.sh`):** [MIT License](LICENSE) (`Copyright (c) 2026 BuiPhiHung_AlbusPotter`)
- **Documentation & Markdown:** [CC BY 4.0](LICENSE-docs)
- **Maintainer / Attribution:** `BuiPhiHung_AlbusPotter <phihungktsx@gmail.com>` (see [CITATION.cff](CITATION.cff))
