#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Privacy, secret, language, and artifact gate for research-agent-skills."""

from __future__ import annotations

import argparse
import io
import os
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path


def _j(*parts: str) -> str:
    return "".join(parts)


DEFAULT_REPO_ROOT = Path(__file__).resolve().parent.parent
LOCAL_BLOCKLIST_NAME = ".privacy_blocklist.local"
FORBIDDEN_EXTENSIONS = frozenset({".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pyc"})
FORBIDDEN_DIR_NAMES = frozenset({"__pycache__"})

# Precomposed Vietnamese vowel / d-bar Unicode codepoint ranges (constructed via codepoints)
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

_LEGACY_ALLOWED_BASENAMES = frozenset(
    {
        "validate_handoff.py",
        "validate_figure_manifest.py",
        "test_validate_handoff.py",
        "test_validate_figure_manifest.py",
    }
)
_LEGACY_ALLOWED_PREFIXES = (
    _j("nc", "kh-han", "doff/v1"),
    _j("nc", "kh-fig", "ure-manifest/v1"),
)
_LEGACY_RE = re.compile(_j(r"(?<![A-Za-z0-9])nc", r"kh(?![A-Za-z0-9])"), re.IGNORECASE)
_INSTALL_CLI_FILES = frozenset({"install.ps1", "install.sh", "README.md"})
_INSTALL_CLI_RE = re.compile(
    _j(r"(?:~|\$HOME|\$env:USERPROFILE|\$TargetRoot)[/\\]\.cod", r"ex[/\\]skills\b")
)


@dataclass(frozen=True)
class Rule:
    name: str
    pattern: re.Pattern[str]
    redact: bool = False


def _compile_builtin_rules() -> list[Rule]:
    ci = re.IGNORECASE
    return [
        # Generic secret token patterns
        Rule("secret-01", re.compile(_j("sk", "-[A-Za-z0-9]{20,}")), redact=True),
        Rule("secret-02", re.compile(_j("ghp", "_[A-Za-z0-9]{20,}")), redact=True),
        Rule("secret-03", re.compile(_j("github", "_pat_[A-Za-z0-9_]{20,}")), redact=True),
        Rule("secret-04", re.compile(_j("gho", "_[A-Za-z0-9]{20,}")), redact=True),
        Rule("secret-05", re.compile(_j("AK", "IA[0-9A-Z]{16}")), redact=True),
        Rule(
            "secret-06",
            re.compile(_j("-----BE", "GIN (?:RSA |EC |OPENSSH |PGP )?PRI", "VATE KEY-----")),
            redact=True,
        ),
        # Generic account and library identifiers
        Rule("acct-01", re.compile(_j("acc", "ount_id"), ci)),
        Rule("acct-02", re.compile(_j("lib", "file_"), ci)),
        Rule("acct-03", re.compile(_j("chat", r"gpt\.com/lib", "rary"), ci)),
        # Generic local machine paths
        Rule("path-01-users", re.compile(_j(r"(?<![A-Za-z0-9_])C:", r"(?:\\+|/+)Us", "ers"), ci)),
        Rule("path-02-drive-d", re.compile(_j(r"(?<![A-Za-z0-9_])D:", r"(?:\\+|/+)"), ci)),
        Rule("path-03-cli", re.compile(_j(r"\.", "cod", "ex"), ci)),
        Rule("path-04-gemini", re.compile(_j(r"\.", "gem", "ini"), ci)),
        Rule("path-05-handoff", re.compile(_j("_AI_", "HAND", "OFF"), ci)),
        # Generic persona / prompt-leak phrasing
        Rule("persona-01", re.compile(_j("this", r"\s+us", "er"), ci)),
        Rule("persona-02", re.compile(_j("the", r"\s+us", "er's"), ci)),
        Rule("persona-03", re.compile(_j("us", r"er's\s+cano", "nical"), ci)),
    ]


BUILTIN_RULES = _compile_builtin_rules()


def _load_blocklist_file(path: Path) -> list[Rule]:
    if not path.is_file():
        raise FileNotFoundError(f"Blocklist file not found: {path}")
    rules: list[Rule] = []
    for idx, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        try:
            pattern = re.compile(stripped, re.IGNORECASE)
        except re.error as exc:
            raise ValueError(f"{path}:{idx}: invalid regex {stripped!r} ({exc})") from exc
        rules.append(Rule(f"blocklist-{path.name}-{idx}", pattern))
    return rules


def _resolve_rules(blocklist_paths: list[Path]) -> list[Rule]:
    rules = list(BUILTIN_RULES)
    seen: set[Path] = set()
    candidates: list[Path] = []

    for candidate in (Path.cwd() / LOCAL_BLOCKLIST_NAME, DEFAULT_REPO_ROOT / LOCAL_BLOCKLIST_NAME):
        if candidate.is_file():
            resolved = candidate.resolve()
            if resolved not in seen:
                seen.add(resolved)
                candidates.append(resolved)

    for explicit in blocklist_paths:
        resolved = explicit.resolve()
        if not explicit.is_file():
            raise FileNotFoundError(f"Blocklist file not found: {explicit}")
        if resolved not in seen:
            seen.add(resolved)
            candidates.append(resolved)

    for bpath in candidates:
        rules.extend(_load_blocklist_file(bpath))
    return rules


def _check_path(rel_or_path: str, violations: list[str]) -> None:
    norm = rel_or_path.replace("\\", "/")
    parts = [p for p in norm.split("/") if p]
    for part in parts[:-1]:
        if part in FORBIDDEN_DIR_NAMES:
            violations.append(f"{rel_or_path}: forbidden directory '{part}'")
            break
    if parts and parts[-1] in FORBIDDEN_DIR_NAMES:
        violations.append(f"{rel_or_path}: forbidden directory '{parts[-1]}'")
    ext = Path(norm).suffix.lower()
    if ext in FORBIDDEN_EXTENSIONS:
        violations.append(f"{rel_or_path}: forbidden binary/office extension '{ext}'")


def _has_vietnamese_diacritics(text: str) -> str | None:
    normalized = unicodedata.normalize("NFC", text)
    for ch in normalized:
        if ch in VI_CHARS:
            return ch
    return None


def _check_line(
    source: str,
    lineno: int,
    line: str,
    violations: list[str],
    rules: list[Rule] | None = None,
) -> None:
    active_rules = BUILTIN_RULES if rules is None else rules
    vi_ch = _has_vietnamese_diacritics(line)
    if vi_ch is not None:
        violations.append(
            f"{source}:{lineno}: vietnamese-diacritics (U+{ord(vi_ch):04X})"
        )

    basename = Path(source.replace("\\", "/")).name
    for rule in active_rules:
        if rule.name == "path-03-cli":
            for m in rule.pattern.finditer(line):
                if basename in _INSTALL_CLI_FILES:
                    # Allow only generic user-home skills install paths in installers and README.
                    allowed_spans = [am.span() for am in _INSTALL_CLI_RE.finditer(line)]
                    if any(s <= m.start() and m.end() <= e for s, e in allowed_spans):
                        continue
                violations.append(f"{source}:{lineno}: {rule.name} ({m.group(0)})")
            continue
        m = rule.pattern.search(line)
        if m:
            snippet = "[REDACTED]" if rule.redact else m.group(0)
            violations.append(f"{source}:{lineno}: {rule.name} ({snippet})")

    for m in _LEGACY_RE.finditer(line):
        tail = line[m.start() :].lower()
        if basename in _LEGACY_ALLOWED_BASENAMES and any(
            tail.startswith(prefix) for prefix in _LEGACY_ALLOWED_PREFIXES
        ):
            continue
        violations.append(f"{source}:{lineno}: legacy-prefix ({m.group(0)})")


def scan_root(
    root: Path,
    violations: list[str],
    rules: list[Rule],
    verbose: bool = False,
) -> int:
    if not root.exists():
        violations.append(f"{root}: root path does not exist")
        return 0
    file_count = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d != ".git")
        current_dir = Path(dirpath)
        for d in list(dirnames):
            if d in FORBIDDEN_DIR_NAMES:
                violations.append(f"{(current_dir / d).as_posix()}: forbidden directory '{d}'")
        for fname in sorted(filenames):
            if fname == LOCAL_BLOCKLIST_NAME:
                continue
            fpath = current_dir / fname
            rel = fpath.as_posix()
            file_count += 1
            if verbose:
                print(f"[SCAN] {rel}")
            _check_path(rel, violations)
            if fpath.suffix.lower() in FORBIDDEN_EXTENSIONS:
                continue
            try:
                raw = fpath.read_bytes()
            except OSError as exc:
                violations.append(f"{rel}: unable to read file ({exc})")
                continue
            if b"\x00" in raw:
                continue
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                text = raw.decode("utf-8", errors="replace")
            for idx, line in enumerate(text.splitlines(), start=1):
                _check_line(rel, idx, line, violations, rules=rules)
    return file_count


def scan_stdin(
    violations: list[str],
    rules: list[Rule],
    verbose: bool = False,
) -> int:
    current_path = "<stdin>"
    in_file_diff = False
    line_count = 0
    stream = (
        io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="replace")
        if hasattr(sys.stdin, "buffer")
        else sys.stdin
    )
    for idx, raw_line in enumerate(stream, start=1):
        line_count += 1
        line = raw_line.rstrip("\r\n")
        if line.startswith("diff --git "):
            in_file_diff = True
            parts = line.split(" b/", 1)
            if len(parts) == 2:
                current_path = parts[1]
                _check_path(current_path, violations)
                if verbose:
                    print(f"[DIFF] {current_path}")
            continue
        if line.startswith("+++ "):
            in_file_diff = True
            target = line[4:].strip()
            if target.startswith("b/"):
                target = target[2:]
            if target != "/dev/null":
                current_path = target
                _check_path(current_path, violations)
            continue
        if line.startswith(
            ("--- ", "index ", "new file mode ", "deleted file mode ", "old mode ", "new mode ")
        ):
            continue
        if line.startswith("rename to "):
            target = line[len("rename to ") :].strip()
            current_path = target
            _check_path(current_path, violations)
            continue
        if line.startswith("rename from "):
            continue
        if re.match(r"^commit [0-9a-f]{7,40}\b", line):
            in_file_diff = False
            current_path = "<commit>"
            continue

        if in_file_diff:
            if line.startswith("@@ "):
                continue
            if line.startswith("+"):
                _check_line(current_path, idx, line[1:], violations, rules=rules)
            elif line.startswith("-"):
                continue
            else:
                _check_line(current_path, idx, line, violations, rules=rules)
        else:
            _check_line(current_path, idx, line, violations, rules=rules)
    return line_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check repository directories or git diff stdin against privacy and sanitization rules."
    )
    parser.add_argument(
        "--root",
        action="append",
        dest="roots",
        default=[],
        help="Directory to scan recursively (repeatable). If omitted, reads diff/text from stdin.",
    )
    parser.add_argument(
        "--blocklist",
        action="append",
        dest="blocklists",
        type=Path,
        default=[],
        help="Optional local regex blocklist file (repeatable). Auto-loads .privacy_blocklist.local if present.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print scanned files/diff headers.",
    )
    args = parser.parse_args(argv)

    try:
        rules = _resolve_rules(args.blocklists)
    except (OSError, ValueError) as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    violations: list[str] = []
    if args.roots:
        total_files = 0
        for root_str in args.roots:
            total_files += scan_root(Path(root_str), violations, rules=rules, verbose=args.verbose)
        if violations:
            for item in violations:
                print(f"[FAIL] {item}", file=sys.stderr)
            print(
                f"privacy_gate: FAILED ({len(violations)} violation(s) across {total_files} file(s)).",
                file=sys.stderr,
            )
            return 1
        print(f"privacy_gate: PASS ({total_files} file(s) scanned, 0 violations).")
        return 0

    total_lines = scan_stdin(violations, rules=rules, verbose=args.verbose)
    if violations:
        for item in violations:
            print(f"[FAIL] {item}", file=sys.stderr)
        print(
            f"privacy_gate: FAILED ({len(violations)} violation(s) in {total_lines} stdin line(s)).",
            file=sys.stderr,
        )
        return 1
    print(f"privacy_gate: PASS ({total_lines} stdin line(s) scanned, 0 violations).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
