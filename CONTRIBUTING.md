# Contributing to `research-agent-skills`

Contributions that improve verification accuracy, venue neutrality, test coverage, and documentation clarity are welcome.

## Ground Rules

1. **English-Only Content**: Keep all skill instructions, comments, schemas, commit messages, and documentation in clear, neutral academic English.
2. **Venue-Neutral Guidance**: Skills must defer to the official target venue template, style guide, and explicit author instructions rather than imposing idiosyncratic formatting preferences.
3. **Single Source of Truth (`shared/`)**: Never edit duplicated shared files directly under `skills/<name>/`. Edit the canonical file under `shared/` and run:
   ```bash
   python3 tools/sync_shared.py
   ```
   (On Windows with the Python Launcher, use `py` instead of `python3`.)
4. **Licensing & Clean Provenance**:
   - Code contributions (`.py`, `.ps1`, `.sh`) are licensed under MIT (`LICENSE`) and must include `# SPDX-License-Identifier: MIT`.
   - Documentation and markdown contributions are licensed under CC BY 4.0 (`LICENSE-docs`).
   - Do not vendor third-party code or copy content from non-commercial (`CC BY-NC`) or proprietary sources.
   - Utility scripts under `tools/` must rely only on the Python 3 standard library.
5. **No Binary Office Artifacts or Secrets**: Never commit `.pdf`, `.docx`, `.doc`, `.xlsx`, `.xls`, `.pyc`, `__pycache__/`, API keys, or personal paths.

## Pre-Commit Verification Checklist

Before opening a pull request, verify that all automated gates pass:

```bash
python3 tools/sync_shared.py --check
python3 tools/privacy_gate.py --root skills --root shared --root tools
python3 tools/validate_skills.py
python3 tools/build_zips.py
python3 tools/build_zips.py --check
```

Run all `unittest` suites across each skill directory and `skills/research-os/scripts/self_test.py`.
