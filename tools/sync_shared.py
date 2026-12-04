#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Synchronize shared assets, references, scripts, and tests into each skill."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

DEFAULT_REPO_ROOT = Path(__file__).resolve().parent.parent


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_manifest(manifest_path: Path) -> tuple[list[str], dict[str, list[str]]]:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("sync_manifest.json must be a JSON object")
    files = data.get("files")
    if not isinstance(files, dict):
        raise ValueError("sync_manifest.json must contain a 'files' object")
    allowed_skills = data.get("skills", [])
    if not isinstance(allowed_skills, list) or not all(isinstance(s, str) for s in allowed_skills):
        raise ValueError("sync_manifest.json 'skills' must be a list of strings")
    mapping: dict[str, list[str]] = {}
    for rel, targets in files.items():
        if not isinstance(rel, str) or not isinstance(targets, list) or not all(
            isinstance(t, str) for t in targets
        ):
            raise ValueError(f"Invalid manifest entry for {rel!r}")
        if allowed_skills:
            unknown = [t for t in targets if t not in allowed_skills]
            if unknown:
                raise ValueError(f"Unknown skill target(s) {unknown} for {rel!r}")
        mapping[rel.replace("\\", "/")] = targets
    return allowed_skills, mapping


def _discover_shared_files(shared_dir: Path) -> list[str]:
    found: list[str] = []
    for dirpath, dirnames, filenames in os.walk(shared_dir):
        dirnames[:] = sorted(dirnames)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            rel = fpath.relative_to(shared_dir).as_posix()
            if rel == "sync_manifest.json":
                continue
            found.append(rel)
    return found


def sync_or_check(repo_root: Path, check_only: bool, verbose: bool = False) -> int:
    shared_dir = repo_root / "shared"
    skills_dir = repo_root / "skills"
    manifest_path = shared_dir / "sync_manifest.json"

    if not manifest_path.is_file():
        print(f"[FAIL] Missing manifest: {manifest_path}", file=sys.stderr)
        return 1

    try:
        _, mapping = _load_manifest(manifest_path)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"[FAIL] Invalid manifest {manifest_path}: {exc}", file=sys.stderr)
        return 1

    actual_files = set(_discover_shared_files(shared_dir))
    manifest_files = set(mapping.keys())
    unmapped = sorted(actual_files - manifest_files)
    missing_sources = sorted(manifest_files - actual_files)

    errors: list[str] = []
    for rel in unmapped:
        errors.append(f"Unmapped file in shared/: {rel}")
    for rel in missing_sources:
        errors.append(f"Manifest entry missing in shared/: {rel}")

    if check_only:
        checked_targets = 0
        for rel in sorted(mapping.keys()):
            src = shared_dir / rel
            if not src.is_file():
                continue
            src_hash = _sha256(src)
            for skill in mapping[rel]:
                dst = skills_dir / skill / rel
                checked_targets += 1
                if not dst.is_file():
                    errors.append(f"Missing synced target: skills/{skill}/{rel}")
                    continue
                if _sha256(dst) != src_hash:
                    errors.append(f"Drifted target: skills/{skill}/{rel} != shared/{rel}")
                elif verbose:
                    print(f"[OK] skills/{skill}/{rel}")
        if errors:
            for err in errors:
                print(f"[FAIL] {err}", file=sys.stderr)
            print(
                f"sync_shared --check: FAILED ({len(errors)} issue(s)).",
                file=sys.stderr,
            )
            return 1
        print(
            f"sync_shared --check: PASS ({len(mapping)} shared file(s), {checked_targets} target(s) verified)."
        )
        return 0

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        print(f"sync_shared: FAILED ({len(errors)} manifest error(s)).", file=sys.stderr)
        return 1

    copied = 0
    for rel in sorted(mapping.keys()):
        src = shared_dir / rel
        payload = src.read_bytes()
        for skill in mapping[rel]:
            dst = skills_dir / skill / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.is_file() or dst.read_bytes() != payload:
                dst.write_bytes(payload)
                copied += 1
                if verbose:
                    print(f"[SYNC] shared/{rel} -> skills/{skill}/{rel}")
            elif verbose:
                print(f"[SAME] skills/{skill}/{rel}")

    print(
        f"sync_shared: DONE ({len(mapping)} manifest file(s), {copied} target file(s) updated)."
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Sync shared/ files to skills/ or verify synchronization with --check."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify all target files match shared/ without writing.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=DEFAULT_REPO_ROOT,
        help="Repository root directory (defaults to parent of tools/).",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print per-file sync/check details.",
    )
    args = parser.parse_args(argv)
    return sync_or_check(args.repo_root.resolve(), check_only=args.check, verbose=args.verbose)


if __name__ == "__main__":
    sys.exit(main())
