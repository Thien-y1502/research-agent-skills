#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build and verify deterministic per-skill ZIP archives in dist/."""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
import zipfile
from pathlib import Path

DEFAULT_REPO_ROOT = Path(__file__).resolve().parent.parent
FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)
FORBIDDEN_DIR_NAMES = frozenset({"__pycache__"})
FORBIDDEN_EXTENSIONS = frozenset({".pyc", ".pdf", ".docx"})


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _collect_skill_files(skill_dir: Path) -> tuple[dict[str, Path], list[str]]:
    files: dict[str, Path] = {}
    errors: list[str] = []
    for dirpath, dirnames, filenames in os.walk(skill_dir):
        dirnames[:] = sorted(dirnames)
        for d in dirnames:
            if d in FORBIDDEN_DIR_NAMES:
                rel_d = (Path(dirpath) / d).relative_to(skill_dir).as_posix()
                errors.append(f"{skill_dir.name}/{rel_d}: forbidden directory '{d}'")
        for fname in sorted(filenames):
            if fname == ".DS_Store":
                continue
            fpath = Path(dirpath) / fname
            rel = fpath.relative_to(skill_dir).as_posix()
            if fpath.suffix.lower() in FORBIDDEN_EXTENSIONS:
                errors.append(f"{skill_dir.name}/{rel}: forbidden file '{fpath.suffix}'")
                continue
            files[rel] = fpath
    return files, errors


def build_all(repo_root: Path) -> int:
    skills_dir = repo_root / "skills"
    dist_dir = repo_root / "dist"
    if not skills_dir.is_dir():
        print(f"[FAIL] Missing skills/ directory under {repo_root}", file=sys.stderr)
        return 1

    skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir())
    if not skill_dirs:
        print("[FAIL] No skill directories found under skills/", file=sys.stderr)
        return 1

    errors: list[str] = []
    skill_maps: dict[str, dict[str, Path]] = {}
    for sdir in skill_dirs:
        files, dir_errors = _collect_skill_files(sdir)
        errors.extend(dir_errors)
        if "SKILL.md" not in files:
            errors.append(f"{sdir.name}: missing SKILL.md at root")
        skill_maps[sdir.name] = files

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        print(f"build_zips: FAILED ({len(errors)} issue(s)).", file=sys.stderr)
        return 1

    dist_dir.mkdir(parents=True, exist_ok=True)
    for skill_name, files in skill_maps.items():
        zip_path = dist_dir / f"{skill_name}.zip"
        tmp_path = dist_dir / f".{skill_name}.zip.tmp"
        with zipfile.ZipFile(tmp_path, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
            for rel in sorted(files.keys()):
                src = files[rel]
                data = src.read_bytes()
                info = zipfile.ZipInfo(filename=rel, date_time=FIXED_ZIP_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                mode = 0o755 if rel.endswith((".py", ".sh")) else 0o644
                info.external_attr = (0o100000 | mode) << 16
                zf.writestr(info, data)
        tmp_path.replace(zip_path)
        print(f"[BUILT] dist/{skill_name}.zip ({len(files)} files)")

    return 0


def check_all(repo_root: Path) -> int:
    skills_dir = repo_root / "skills"
    dist_dir = repo_root / "dist"
    if not skills_dir.is_dir():
        print(f"[FAIL] Missing skills/ directory under {repo_root}", file=sys.stderr)
        return 1

    skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir())
    if not skill_dirs:
        print("[FAIL] No skill directories found under skills/", file=sys.stderr)
        return 1

    errors: list[str] = []
    for sdir in skill_dirs:
        skill_name = sdir.name
        files, dir_errors = _collect_skill_files(sdir)
        errors.extend(dir_errors)
        zip_path = dist_dir / f"{skill_name}.zip"
        if not zip_path.is_file():
            errors.append(f"Missing ZIP archive: dist/{skill_name}.zip")
            continue

        try:
            with zipfile.ZipFile(zip_path, mode="r") as zf:
                bad_entry = zf.testzip()
                if bad_entry is not None:
                    errors.append(f"dist/{skill_name}.zip: corrupt entry '{bad_entry}'")
                    continue
                zip_hashes: dict[str, str] = {}
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    name = info.filename.replace("\\", "/")
                    parts = name.split("/")
                    if any(p in FORBIDDEN_DIR_NAMES for p in parts):
                        errors.append(f"dist/{skill_name}.zip: forbidden entry '{name}'")
                    if Path(name).suffix.lower() in FORBIDDEN_EXTENSIONS:
                        errors.append(f"dist/{skill_name}.zip: forbidden extension '{name}'")
                    zip_hashes[name] = _sha256_bytes(zf.read(info.filename))
        except zipfile.BadZipFile as exc:
            errors.append(f"dist/{skill_name}.zip: invalid ZIP ({exc})")
            continue

        if "SKILL.md" not in zip_hashes:
            errors.append(f"dist/{skill_name}.zip: SKILL.md missing at ZIP root")

        tree_hashes = {rel: _sha256_bytes(path.read_bytes()) for rel, path in files.items()}
        missing_in_zip = sorted(set(tree_hashes) - set(zip_hashes))
        extra_in_zip = sorted(set(zip_hashes) - set(tree_hashes))
        for rel in missing_in_zip:
            errors.append(f"dist/{skill_name}.zip: missing file '{rel}'")
        for rel in extra_in_zip:
            errors.append(f"dist/{skill_name}.zip: unexpected extra file '{rel}'")
        for rel in sorted(set(tree_hashes) & set(zip_hashes)):
            if tree_hashes[rel] != zip_hashes[rel]:
                errors.append(f"dist/{skill_name}.zip: hash mismatch for '{rel}'")

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        print(f"build_zips --check: FAILED ({len(errors)} issue(s)).", file=sys.stderr)
        return 1

    print(f"build_zips --check: PASS ({len(skill_dirs)} ZIP archive(s) verified).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build deterministic dist/<skill>.zip archives or verify them with --check."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing dist/*.zip archives match skills/ without rebuilding.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=DEFAULT_REPO_ROOT,
        help="Repository root directory (defaults to parent of tools/).",
    )
    args = parser.parse_args(argv)
    root = args.repo_root.resolve()
    if args.check:
        return check_all(root)
    return build_all(root)


if __name__ == "__main__":
    sys.exit(main())
