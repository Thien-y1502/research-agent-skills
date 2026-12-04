#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Standard-library validator for skill packages and Claude plugin manifests."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

DEFAULT_REPO_ROOT = Path(__file__).resolve().parent.parent
EXPECTED_SKILLS = (
    "research-os-core",
    "research-os",
    "paper-writing-os",
    "scientific-figure-studio",
)
HELD_SKILL_NAME = "scientific-paper-humanizer"
MAX_SKILL_MD_LINES = 500
MAX_DESCRIPTION_CHARS = 1024
MAX_FILE_BYTES = 500 * 1024  # 512000 bytes
FORBIDDEN_DIR_NAMES = frozenset({"__pycache__"})
FORBIDDEN_EXTENSIONS = frozenset({".pyc", ".pdf", ".docx"})

_VI_RANGES = (
    (0x00C0, 0x00C3),
    (0x00C8, 0x00CA),
    (0x00CC, 0x00CD),
    (0x00D2, 0x00D5),
    (0x00D9, 0x00DA),
    (0x00DD, 0x00DD),
    (0x00E0, 0x00E3),
    (0x00E8, 0x00EA),
    (0x00EC, 0x00ED),
    (0x00F2, 0x00F5),
    (0x00F9, 0x00FA),
    (0x00FD, 0x00FD),
    (0x0102, 0x0103),
    (0x0110, 0x0111),
    (0x0128, 0x0129),
    (0x0168, 0x0169),
    (0x01A0, 0x01A1),
    (0x01AF, 0x01B0),
    (0x1EA0, 0x1EF9),
)
VI_CHARS = frozenset(chr(cp) for lo, hi in _VI_RANGES for cp in range(lo, hi + 1))

_MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
_LOCAL_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])((?:references|assets|scripts|tests)/[A-Za-z0-9_.\-/*<>{}]*)"
)


def _has_vietnamese(text: str) -> str | None:
    for ch in unicodedata.normalize("NFC", text):
        if ch in VI_CHARS:
            return ch
    return None


def _strip_yaml_comment(line: str) -> str:
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if val == "" or val in {"~", "null", "Null", "NULL"}:
        return None
    if val in {"true", "True", "TRUE"}:
        return True
    if val in {"false", "False", "FALSE"}:
        return False
    if (val.startswith('"') and val.endswith('"')) or (
        val.startswith("'") and val.endswith("'")
    ):
        inner = val[1:-1]
        if val.startswith('"'):
            inner = (
                inner.replace('\\"', '"')
                .replace("\\n", "\n")
                .replace("\\t", "\t")
                .replace("\\\\", "\\")
            )
        else:
            inner = inner.replace("''", "'")
        return inner
    if val.startswith("[") and val.endswith("]"):
        inside = val[1:-1].strip()
        if not inside:
            return []
        return [_parse_scalar(item) for item in inside.split(",")]
    if re.fullmatch(r"-?[0-9]+", val):
        return int(val)
    if re.fullmatch(r"-?[0-9]+\.[0-9]+", val):
        return float(val)
    return val


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Minimal stdlib YAML subset parser for SKILL.md frontmatter and openai.yaml."""
    raw_lines = text.splitlines()
    lines: list[tuple[int, str]] = []
    for raw in raw_lines:
        cleaned = _strip_yaml_comment(raw)
        if not cleaned.strip():
            lines.append((len(raw) - len(raw.lstrip(" ")), ""))
            continue
        if "\t" in raw[: len(raw) - len(raw.lstrip(" \t"))]:
            raise ValueError(f"Tab indentation is not allowed in YAML: {raw!r}")
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        lines.append((indent, cleaned.lstrip(" ")))

    def parse_block_scalar(start_idx: int, parent_indent: int, style: str) -> tuple[str, int]:
        collected: list[tuple[int, str]] = []
        block_indent: int | None = None
        i = start_idx
        while i < len(lines):
            ind, content = lines[i]
            if content == "":
                collected.append((0, ""))
                i += 1
                continue
            if ind <= parent_indent:
                break
            if block_indent is None:
                block_indent = ind
            raw_line = raw_lines[i]
            trimmed = raw_line[block_indent:] if len(raw_line) >= block_indent else content
            collected.append((ind, trimmed.rstrip()))
            i += 1
        # Trim trailing empty lines
        while collected and collected[-1][1] == "":
            collected.pop()
        if style.startswith("|"):
            return "\n".join(item[1] for item in collected), i
        # Folded '>'
        paragraphs: list[str] = []
        buf: list[str] = []
        for _, part in collected:
            if part == "":
                if buf:
                    paragraphs.append(" ".join(buf))
                    buf = []
                else:
                    paragraphs.append("")
            else:
                buf.append(part.strip())
        if buf:
            paragraphs.append(" ".join(buf))
        return "\n".join(paragraphs), i

    def parse_mapping(start_idx: int, min_indent: int) -> tuple[dict[str, Any], int]:
        result: dict[str, Any] = {}
        i = start_idx
        expected_indent: int | None = None
        while i < len(lines):
            ind, content = lines[i]
            if content == "":
                i += 1
                continue
            if ind < min_indent:
                break
            if expected_indent is None:
                expected_indent = ind
            if ind < expected_indent:
                break
            if content.startswith("- "):
                break
            m = re.match(r"^([A-Za-z0-9_.-]+)\s*:(.*)$", content)
            if not m:
                raise ValueError(f"Invalid YAML mapping line: {content!r}")
            key = m.group(1)
            rest = m.group(2).strip()
            i += 1
            if rest in {">", ">-", "|", "|-"}:
                scalar, i = parse_block_scalar(i, ind, rest)
                result[key] = scalar
                continue
            if rest == "":
                # Peek next non-empty line
                j = i
                while j < len(lines) and lines[j][1] == "":
                    j += 1
                if j >= len(lines):
                    result[key] = None
                    i = j
                    continue
                next_ind, next_content = lines[j]
                if next_content.startswith("- ") and next_ind >= ind:
                    lst, i = parse_list(j, next_ind)
                    result[key] = lst
                elif next_ind > ind:
                    sub, i = parse_mapping(j, next_ind)
                    result[key] = sub
                else:
                    result[key] = None
                continue

            # Single-line scalar or plain multiline continuation
            parts = [rest]
            while i < len(lines):
                c_ind, c_content = lines[i]
                if c_content == "":
                    break
                if c_ind <= ind:
                    break
                if c_content.startswith("- ") or re.match(r"^[A-Za-z0-9_.-]+\s*:", c_content):
                    break
                parts.append(c_content.strip())
                i += 1
            joined = " ".join(parts)
            result[key] = _parse_scalar(joined)
        return result, i

    def parse_list(start_idx: int, list_indent: int) -> tuple[list[Any], int]:
        items: list[Any] = []
        i = start_idx
        while i < len(lines):
            ind, content = lines[i]
            if content == "":
                i += 1
                continue
            if ind != list_indent or not content.startswith("- "):
                break
            item_rest = content[2:].strip()
            i += 1
            if item_rest == "":
                j = i
                while j < len(lines) and lines[j][1] == "":
                    j += 1
                if j < len(lines) and lines[j][0] > ind:
                    sub, i = parse_mapping(j, lines[j][0])
                    items.append(sub)
                else:
                    items.append(None)
            else:
                items.append(_parse_scalar(item_rest))
        return items, i

    idx = 0
    while idx < len(lines) and lines[idx][1] == "":
        idx += 1
    if idx >= len(lines):
        return {}
    mapping, _ = parse_mapping(idx, lines[idx][0])
    return mapping


def _extract_frontmatter(skill_md_text: str) -> tuple[dict[str, Any], str]:
    text = skill_md_text.lstrip("\ufeff")
    raw_lines = text.splitlines()
    if not raw_lines or raw_lines[0].strip() != "---":
        raise ValueError("SKILL.md must begin with '---' YAML frontmatter")
    end_idx = None
    for idx in range(1, len(raw_lines)):
        if raw_lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError("SKILL.md frontmatter is missing closing '---'")
    fm_text = "\n".join(raw_lines[1:end_idx])
    body = "\n".join(raw_lines[end_idx + 1 :])
    return parse_simple_yaml(fm_text), body


def _strip_fenced_code_blocks(text: str) -> list[tuple[int, str]]:
    """Return (1-based lineno, line) outside fenced ``` or ~~~ code blocks."""
    kept: list[tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            ch = stripped[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            continue
        if not in_fence:
            kept.append((lineno, line))
    return kept


def _is_placeholder_path(path_str: str) -> bool:
    if any(tok in path_str for tok in ("*", "<", ">", "{", "}", "...")):
        return True
    parts = [p for p in path_str.split("/") if p]
    return any(p.startswith("YOUR_") or p in {"foo", "bar", "example"} for p in parts)


def _check_markdown_links(
    md_path: Path, skill_dir: Path, errors: list[str]
) -> None:
    rel_md = md_path.relative_to(skill_dir).as_posix()
    text = md_path.read_text(encoding="utf-8")
    skill_root_resolved = skill_dir.resolve()

    for lineno, line in _strip_fenced_code_blocks(text):
        for m in _MD_LINK_RE.finditer(line):
            target = m.group(1).strip()
            if not target or target.startswith("#"):
                continue
            if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0].strip()
            if not clean or _is_placeholder_path(clean):
                continue
            cand1 = (md_path.parent / clean).resolve()
            cand2 = (skill_dir / clean).resolve()
            inside1 = cand1 == skill_root_resolved or skill_root_resolved in cand1.parents
            inside2 = cand2 == skill_root_resolved or skill_root_resolved in cand2.parents
            if not ((inside1 and cand1.exists()) or (inside2 and cand2.exists())):
                errors.append(
                    f"{skill_dir.name}/{rel_md}:{lineno}: broken markdown link '{target}'"
                )

        # Strip markdown link targets before scanning bare local paths so links aren't double-reported.
        line_wo_md_links = _MD_LINK_RE.sub(" ", line)
        for m in _LOCAL_PATH_RE.finditer(line_wo_md_links):
            raw_path = m.group(1).rstrip(".,;:)]`'\"")
            if not raw_path or _is_placeholder_path(raw_path):
                continue
            in_backticks = (
                m.start() > 0
                and line_wo_md_links[m.start() - 1] == "`"
            )
            has_ext = bool(re.search(r"\.[A-Za-z0-9]{1,8}$", raw_path))
            if not (in_backticks or has_ext):
                continue
            target_path = (skill_dir / raw_path).resolve()
            inside = target_path == skill_root_resolved or skill_root_resolved in target_path.parents
            if not (inside and target_path.exists()):
                errors.append(
                    f"{skill_dir.name}/{rel_md}:{lineno}: unresolved local path '{raw_path}'"
                )


def _validate_single_skill(skill_dir: Path, errors: list[str]) -> None:
    skill_name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"{skill_name}: missing SKILL.md")
        return

    skill_text = skill_md.read_text(encoding="utf-8")
    line_count = len(skill_text.splitlines())
    if line_count > MAX_SKILL_MD_LINES:
        errors.append(
            f"{skill_name}/SKILL.md: {line_count} lines exceeds limit of {MAX_SKILL_MD_LINES}"
        )

    try:
        fm, _ = _extract_frontmatter(skill_text)
    except ValueError as exc:
        errors.append(f"{skill_name}/SKILL.md: {exc}")
        fm = {}

    if fm:
        fm_name = fm.get("name")
        if not isinstance(fm_name, str) or fm_name != skill_name:
            errors.append(
                f"{skill_name}/SKILL.md: frontmatter name {fm_name!r} != directory {skill_name!r}"
            )
        desc = fm.get("description")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{skill_name}/SKILL.md: frontmatter description must be non-empty")
        else:
            if len(desc) > MAX_DESCRIPTION_CHARS:
                errors.append(
                    f"{skill_name}/SKILL.md: description length {len(desc)} > {MAX_DESCRIPTION_CHARS}"
                )
            vi_ch = _has_vietnamese(desc)
            if vi_ch is not None:
                errors.append(
                    f"{skill_name}/SKILL.md: description contains Vietnamese diacritic U+{ord(vi_ch):04X}"
                )
            if "default for every conversation" in desc.lower():
                errors.append(
                    f"{skill_name}/SKILL.md: description contains forbidden trigger phrase"
                )

    # Walk skill files: size and forbidden file/dir checks
    for dirpath, dirnames, filenames in os.walk(skill_dir):
        dirnames[:] = sorted(dirnames)
        for d in dirnames:
            if d in FORBIDDEN_DIR_NAMES:
                rel_d = (Path(dirpath) / d).relative_to(skill_dir).as_posix()
                errors.append(f"{skill_name}/{rel_d}: forbidden directory '{d}'")
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            rel_f = fpath.relative_to(skill_dir).as_posix()
            if fpath.suffix.lower() in FORBIDDEN_EXTENSIONS:
                errors.append(f"{skill_name}/{rel_f}: forbidden file extension '{fpath.suffix}'")
            size = fpath.stat().st_size
            if size > MAX_FILE_BYTES:
                errors.append(
                    f"{skill_name}/{rel_f}: size {size} bytes exceeds {MAX_FILE_BYTES} bytes"
                )

    # agents/openai.yaml
    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if not openai_yaml.is_file():
        errors.append(f"{skill_name}: missing agents/openai.yaml")
    else:
        try:
            cfg = parse_simple_yaml(openai_yaml.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"{skill_name}/agents/openai.yaml: YAML parse error ({exc})")
            cfg = {}
        if cfg:
            iface = cfg.get("interface")
            policy = cfg.get("policy")
            if not isinstance(iface, dict):
                errors.append(f"{skill_name}/agents/openai.yaml: missing 'interface' mapping")
            else:
                for req_key in ("display_name", "short_description"):
                    val = iface.get(req_key)
                    if not isinstance(val, str) or not val.strip():
                        errors.append(
                            f"{skill_name}/agents/openai.yaml: missing interface.{req_key}"
                        )
                if skill_name == "research-os-core":
                    for forbidden_icon in ("icon_small", "icon_large"):
                        if forbidden_icon in iface and iface[forbidden_icon] is not None:
                            errors.append(
                                f"{skill_name}/agents/openai.yaml: research-os-core must omit {forbidden_icon}"
                            )
                for icon_key in ("icon_small", "icon_large"):
                    icon_val = iface.get(icon_key)
                    if isinstance(icon_val, str) and icon_val.strip():
                        icon_path = (skill_dir / icon_val).resolve()
                        if not (
                            (skill_dir.resolve() in icon_path.parents) and icon_path.is_file()
                        ):
                            errors.append(
                                f"{skill_name}/agents/openai.yaml: {icon_key} path '{icon_val}' does not exist"
                            )
            if not isinstance(policy, dict):
                errors.append(f"{skill_name}/agents/openai.yaml: missing 'policy' mapping")
            else:
                implicit = policy.get("allow_implicit_invocation")
                expected_implicit = skill_name != "research-os-core"
                if implicit is not expected_implicit:
                    errors.append(
                        f"{skill_name}/agents/openai.yaml: allow_implicit_invocation must be {str(expected_implicit).lower()}, got {implicit!r}"
                    )

    # Check internal markdown links & local paths in SKILL.md and references/*.md
    _check_markdown_links(skill_md, skill_dir, errors)
    refs_dir = skill_dir / "references"
    if refs_dir.is_dir():
        for ref_md in sorted(refs_dir.glob("*.md")):
            _check_markdown_links(ref_md, skill_dir, errors)


def _validate_claude_manifests(repo_root: Path, errors: list[str]) -> None:
    expected_paths = [f"./skills/{name}" for name in EXPECTED_SKILLS]

    marketplace_path = repo_root / ".claude-plugin" / "marketplace.json"
    if not marketplace_path.is_file():
        errors.append("Missing .claude-plugin/marketplace.json")
    else:
        raw_mp = marketplace_path.read_text(encoding="utf-8")
        if HELD_SKILL_NAME in raw_mp:
            errors.append(f".claude-plugin/marketplace.json references held skill '{HELD_SKILL_NAME}'")
        try:
            mp = json.loads(raw_mp)
        except json.JSONDecodeError as exc:
            errors.append(f".claude-plugin/marketplace.json invalid JSON: {exc}")
            mp = None
        if isinstance(mp, dict):
            plugins = mp.get("plugins")
            if not isinstance(plugins, list) or not plugins:
                errors.append(".claude-plugin/marketplace.json must declare non-empty 'plugins' array")
            else:
                root_plugins = [p for p in plugins if isinstance(p, dict) and p.get("source") == "./"]
                if not root_plugins:
                    errors.append(".claude-plugin/marketplace.json must include a plugin with source './'")
                for plugin in plugins:
                    if not isinstance(plugin, dict):
                        continue
                    skills_field = plugin.get("skills")
                    if skills_field is not None:
                        if not isinstance(skills_field, list):
                            errors.append(".claude-plugin/marketplace.json plugin 'skills' must be a list")
                        elif sorted(skills_field) != sorted(expected_paths):
                            errors.append(
                                f".claude-plugin/marketplace.json skills {skills_field!r} != {expected_paths!r}"
                            )
                        for sp in skills_field if isinstance(skills_field, list) else []:
                            if not (repo_root / sp).is_dir():
                                errors.append(
                                    f".claude-plugin/marketplace.json references missing skill dir '{sp}'"
                                )

    plugin_path = repo_root / ".claude-plugin" / "plugin.json"
    if not plugin_path.is_file():
        errors.append("Missing .claude-plugin/plugin.json")
    else:
        raw_pl = plugin_path.read_text(encoding="utf-8")
        if HELD_SKILL_NAME in raw_pl:
            errors.append(f".claude-plugin/plugin.json references held skill '{HELD_SKILL_NAME}'")
        try:
            pl = json.loads(raw_pl)
        except json.JSONDecodeError as exc:
            errors.append(f".claude-plugin/plugin.json invalid JSON: {exc}")
            pl = None
        if isinstance(pl, dict):
            for key in ("name", "version", "description", "author"):
                if not pl.get(key):
                    errors.append(f".claude-plugin/plugin.json missing required field '{key}'")
            skills_list = pl.get("skills")
            if not isinstance(skills_list, list) or sorted(skills_list) != sorted(expected_paths):
                errors.append(
                    f".claude-plugin/plugin.json 'skills' must equal {expected_paths!r}, got {skills_list!r}"
                )
            elif any(not (repo_root / sp).is_dir() for sp in skills_list):
                for sp in skills_list:
                    if not (repo_root / sp).is_dir():
                        errors.append(
                            f".claude-plugin/plugin.json references missing skill dir '{sp}'"
                        )


def validate_repo(repo_root: Path) -> int:
    errors: list[str] = []
    skills_dir = repo_root / "skills"
    if not skills_dir.is_dir():
        print(f"[FAIL] Missing skills/ directory under {repo_root}", file=sys.stderr)
        return 1

    actual_dirs = sorted(d.name for d in skills_dir.iterdir() if d.is_dir())
    if sorted(EXPECTED_SKILLS) != actual_dirs:
        errors.append(
            f"skills/ directory mismatch: expected {list(EXPECTED_SKILLS)}, found {actual_dirs}"
        )

    for skill_name in EXPECTED_SKILLS:
        sdir = skills_dir / skill_name
        if sdir.is_dir():
            _validate_single_skill(sdir, errors)

    _validate_claude_manifests(repo_root, errors)

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        print(f"validate_skills: FAILED ({len(errors)} issue(s)).", file=sys.stderr)
        return 1

    print(
        f"validate_skills: PASS ({len(EXPECTED_SKILLS)} skill(s) and Claude plugin manifests verified)."
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate all published skill packages and Claude plugin manifests."
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=DEFAULT_REPO_ROOT,
        help="Repository root directory (defaults to parent of tools/).",
    )
    args = parser.parse_args(argv)
    return validate_repo(args.repo_root.resolve())


if __name__ == "__main__":
    sys.exit(main())
