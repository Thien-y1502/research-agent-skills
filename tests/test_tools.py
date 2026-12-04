#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Black-box acceptance tests for CLI tools under tools/."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"
EXPECTED_SKILLS = (
    "research-os-core",
    "research-os",
    "paper-writing-os",
    "scientific-figure-studio",
)


def _run_py(script: Path, *args: str, stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, "-B", str(script), *args],
        cwd=str(REPO_ROOT),
        input=stdin_text,
        text=True,
        encoding="utf-8",
        capture_output=True,
        env=env,
        check=False,
    )


def _copy_repo_subset(dst_root: Path, include_shared: bool = True, include_claude: bool = True) -> None:
    shutil.copytree(REPO_ROOT / "skills", dst_root / "skills")
    if include_shared:
        shutil.copytree(REPO_ROOT / "shared", dst_root / "shared")
    if include_claude and (REPO_ROOT / ".claude-plugin").is_dir():
        shutil.copytree(REPO_ROOT / ".claude-plugin", dst_root / ".claude-plugin")


class TestPrivacyGate(unittest.TestCase):
    script = TOOLS_DIR / "privacy_gate.py"

    def test_passes_on_published_repo_directories(self) -> None:
        proc = _run_py(self.script, "--root", "skills", "--root", "shared", "--root", "tools")
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("PASS", proc.stdout)

    def test_fails_on_vietnamese_diacritic(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "note.md"
            sample.write_text("bad vowel: " + chr(0x1EA5) + "\n", encoding="utf-8")
            proc = _run_py(self.script, "--root", tmp)
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
            self.assertIn("vietnamese-diacritics", proc.stderr)

    def test_fails_on_secret_tokens(self) -> None:
        tokens = [
            "sk" + "-" + ("A" * 24),
            "ghp" + "_" + ("B" * 24),
        ]
        for token in tokens:
            with self.subTest(token_prefix=token[:4]):
                with tempfile.TemporaryDirectory() as tmp:
                    sample = Path(tmp) / "leak.txt"
                    sample.write_text(f"token={token}\n", encoding="utf-8")
                    proc = _run_py(self.script, "--root", tmp)
                    self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
                    self.assertIn("[REDACTED]", proc.stderr)

    def test_fails_on_blocklist_in_root_and_stdin_and_ignores_comments(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            blocklist = tmp_dir / "blocklist.txt"
            blocklist.write_text(
                "\n# CommentedIgnoredToken\n\nSyntheticPrivateToken\n",
                encoding="utf-8",
            )

            clean_dir = tmp_dir / "clean"
            clean_dir.mkdir()
            (clean_dir / "ok.md").write_text("Contains CommentedIgnoredToken only.\n", encoding="utf-8")

            clean_root = _run_py(self.script, "--root", str(clean_dir), "--blocklist", str(blocklist))
            self.assertEqual(clean_root.returncode, 0, msg=clean_root.stdout + clean_root.stderr)

            clean_stdin = _run_py(
                self.script,
                "--blocklist",
                str(blocklist),
                stdin_text="+Contains CommentedIgnoredToken only.\n",
            )
            self.assertEqual(clean_stdin.returncode, 0, msg=clean_stdin.stdout + clean_stdin.stderr)

            dirty_dir = tmp_dir / "dirty"
            dirty_dir.mkdir()
            (dirty_dir / "doc.md").write_text("Leaked SyntheticPrivateToken value\n", encoding="utf-8")

            fail_root = _run_py(self.script, "--root", str(dirty_dir), "--blocklist", str(blocklist))
            self.assertEqual(fail_root.returncode, 1, msg=fail_root.stdout + fail_root.stderr)
            self.assertIn("SyntheticPrivateToken", fail_root.stderr)

            diff_text = (
                "diff --git a/skills/research-os/SKILL.md b/skills/research-os/SKILL.md\n"
                "+++ b/skills/research-os/SKILL.md\n"
                "@@ -1 +1 @@\n"
                "+Leaked SyntheticPrivateToken value\n"
            )
            fail_stdin = _run_py(
                self.script,
                "--blocklist",
                str(blocklist),
                stdin_text=diff_text,
            )
            self.assertEqual(fail_stdin.returncode, 1, msg=fail_stdin.stdout + fail_stdin.stderr)
            self.assertIn("SyntheticPrivateToken", fail_stdin.stderr)

    def test_fails_on_builtin_generic_rules(self) -> None:
        cases = (
            ("path-02-drive-d", "D:" + "\\" + "workspace" + "\\" + "notes"),
            ("acct-01", "acc" + "ount_id" + "=12345"),
            ("persona-01", "Configured for " + "this" + " " + "us" + "er" + " only."),
        )
        for rule_id, line_text in cases:
            with self.subTest(rule=rule_id):
                with tempfile.TemporaryDirectory() as tmp:
                    sample = Path(tmp) / "sample.md"
                    sample.write_text(line_text + "\n", encoding="utf-8")
                    proc = _run_py(self.script, "--root", tmp)
                    self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
                    self.assertIn(rule_id, proc.stderr)

    def test_fails_on_local_users_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "paths.md"
            local_path = "C:" + "\\" + "Us" + "ers" + "\\" + "alice" + "\\" + "work"
            sample.write_text(local_path + "\n", encoding="utf-8")
            proc = _run_py(self.script, "--root", tmp)
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)

    def test_fails_on_forbidden_artifacts(self) -> None:
        for suffix in (".pdf", ".docx", ".pyc"):
            with self.subTest(suffix=suffix):
                with tempfile.TemporaryDirectory() as tmp:
                    artifact = Path(tmp) / f"artifact{suffix}"
                    artifact.write_bytes(b"dummy")
                    proc = _run_py(self.script, "--root", tmp)
                    self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)

    def test_fails_on_unwhitelisted_legacy_prefix(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "legacy.md"
            sample.write_text("schema: " + "nc" + "kh_foo" + "\n", encoding="utf-8")
            proc = _run_py(self.script, "--root", tmp)
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
            self.assertIn("legacy-prefix", proc.stderr)

    def test_stdin_diff_allows_whitelisted_legacy_alias_in_validate_handoff(self) -> None:
        legacy_schema = "nc" + "kh-handoff/v1"
        diff_text = (
            "diff --git a/skills/research-os/scripts/validate_handoff.py "
            "b/skills/research-os/scripts/validate_handoff.py\n"
            "index 1111111..2222222 100644\n"
            "--- a/skills/research-os/scripts/validate_handoff.py\n"
            "+++ b/skills/research-os/scripts/validate_handoff.py\n"
            "@@ -1,2 +1,2 @@\n"
            f'+ACCEPTED_SCHEMAS = {{"research-handoff/v1", "{legacy_schema}"}}\n'
        )
        proc = _run_py(self.script, stdin_text=diff_text)
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("PASS", proc.stdout)

    def test_stdin_diff_fails_on_unwhitelisted_legacy_prefix_in_skill_or_other_files(self) -> None:
        bad_token = "nc" + "kh_foo"
        for rel_path in ("skills/research-os/SKILL.md", "docs/notes.md"):
            with self.subTest(path=rel_path):
                diff_text = (
                    f"diff --git a/{rel_path} b/{rel_path}\n"
                    "new file mode 100644\n"
                    "--- /dev/null\n"
                    f"+++ b/{rel_path}\n"
                    "@@ -0,0 +1 @@\n"
                    f"+reference: {bad_token}\n"
                )
                proc = _run_py(self.script, stdin_text=diff_text)
                self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
                self.assertIn("legacy-prefix", proc.stderr)


class TestSyncShared(unittest.TestCase):
    script = TOOLS_DIR / "sync_shared.py"

    def test_check_passes_on_current_repo(self) -> None:
        proc = _run_py(self.script, "--check")
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("PASS", proc.stdout)

    def test_check_fails_on_drifted_target_in_temp_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            _copy_repo_subset(tmp_root, include_shared=True, include_claude=False)

            pass_proc = _run_py(self.script, "--check", "--repo-root", tmp)
            self.assertEqual(pass_proc.returncode, 0, msg=pass_proc.stdout + pass_proc.stderr)

            drifted = tmp_root / "skills" / "research-os" / "references" / "HANDOFF.md"
            drifted.write_text(drifted.read_text(encoding="utf-8") + "\n<!-- drift -->\n", encoding="utf-8")

            fail_proc = _run_py(self.script, "--check", "--repo-root", tmp)
            self.assertEqual(fail_proc.returncode, 1, msg=fail_proc.stdout + fail_proc.stderr)
            self.assertIn("Drifted target", fail_proc.stderr)


class TestValidateSkills(unittest.TestCase):
    script = TOOLS_DIR / "validate_skills.py"

    def test_passes_on_current_repo(self) -> None:
        proc = _run_py(self.script)
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("PASS", proc.stdout)

    def test_fails_when_skill_md_exceeds_500_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            _copy_repo_subset(tmp_root, include_shared=False, include_claude=True)
            skill_md = tmp_root / "skills" / "research-os-core" / "SKILL.md"
            original = skill_md.read_text(encoding="utf-8")
            extra_lines = "\n".join(f"Line {idx}" for idx in range(520))
            skill_md.write_text(original + "\n" + extra_lines + "\n", encoding="utf-8")

            proc = _run_py(self.script, "--repo-root", tmp)
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
            self.assertIn("exceeds limit of 500", proc.stderr)

    def test_fails_when_description_exceeds_1024_chars(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            _copy_repo_subset(tmp_root, include_shared=False, include_claude=True)
            skill_md = tmp_root / "skills" / "research-os-core" / "SKILL.md"
            long_desc = "A" * 1050
            skill_md.write_text(
                f"---\nname: research-os-core\ndescription: \"{long_desc}\"\n---\n\n# Research OS Core\n",
                encoding="utf-8",
            )

            proc = _run_py(self.script, "--repo-root", tmp)
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
            self.assertIn("> 1024", proc.stderr)

    def test_fails_when_internal_link_is_broken(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            _copy_repo_subset(tmp_root, include_shared=False, include_claude=True)
            skill_md = tmp_root / "skills" / "research-os-core" / "SKILL.md"
            original = skill_md.read_text(encoding="utf-8")
            skill_md.write_text(
                original + "\nSee [missing guide](references/does_not_exist.md).\n",
                encoding="utf-8",
            )

            proc = _run_py(self.script, "--repo-root", tmp)
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)
            self.assertIn("broken markdown link", proc.stderr)


class TestBuildZips(unittest.TestCase):
    script = TOOLS_DIR / "build_zips.py"

    def test_check_passes_on_current_repo_and_zip_contents_are_clean(self) -> None:
        proc = _run_py(self.script, "--check")
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("PASS", proc.stdout)

        dist_dir = REPO_ROOT / "dist"
        for skill_name in EXPECTED_SKILLS:
            zip_path = dist_dir / f"{skill_name}.zip"
            self.assertTrue(zip_path.is_file(), msg=f"Missing {zip_path}")
            with zipfile.ZipFile(zip_path, mode="r") as zf:
                names = [info.filename for info in zf.infolist() if not info.is_dir()]
                self.assertIn("SKILL.md", names, msg=f"{zip_path.name} missing SKILL.md at root")
                for entry in names:
                    parts = entry.replace("\\", "/").split("/")
                    self.assertNotIn("__pycache__", parts, msg=f"Found __pycache__ in {zip_path.name}: {entry}")
                    self.assertFalse(
                        entry.lower().endswith((".pyc", ".pdf", ".docx")),
                        msg=f"Found forbidden extension in {zip_path.name}: {entry}",
                    )

    def test_build_and_check_in_temp_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            _copy_repo_subset(tmp_root, include_shared=False, include_claude=False)
            build_proc = _run_py(self.script, "--repo-root", tmp)
            self.assertEqual(build_proc.returncode, 0, msg=build_proc.stdout + build_proc.stderr)
            check_proc = _run_py(self.script, "--check", "--repo-root", tmp)
            self.assertEqual(check_proc.returncode, 0, msg=check_proc.stdout + check_proc.stderr)


class TestInstallers(unittest.TestCase):
    ps1_path = TOOLS_DIR / "install.ps1"
    sh_path = TOOLS_DIR / "install.sh"

    def test_install_scripts_exist_with_spdx_and_target_flags(self) -> None:
        codex_token = "cod" + "ex"
        for path in (self.ps1_path, self.sh_path):
            self.assertTrue(path.is_file(), msg=f"Missing installer: {path}")
            content = path.read_text(encoding="utf-8")
            self.assertIn("# SPDX-License-Identifier: MIT", content)
            self.assertIn(codex_token, content)
            self.assertIn("claude", content)

    def test_install_ps1_dry_run_supports_codex_and_claude_targets(self) -> None:
        ps_exe = shutil.which("powershell") or shutil.which("pwsh")
        if ps_exe is None:
            self.skipTest("PowerShell executable not available on PATH")

        codex_target = "cod" + "ex"
        codex_dir_frag = "." + "cod" + "ex"
        claude_dir_frag = "." + "claude"

        with tempfile.TemporaryDirectory() as tmp_home:
            env = os.environ.copy()
            env["USERPROFILE"] = tmp_home
            env["HOME"] = tmp_home

            for target_name, expected_frag in (
                (codex_target, codex_dir_frag),
                ("claude", claude_dir_frag),
            ):
                with self.subTest(target=target_name):
                    cmd = (
                        f"$HOME = '{tmp_home}'; "
                        f"& '{self.ps1_path}' -Target {target_name} -DryRun"
                    )
                    proc = subprocess.run(
                        [ps_exe, "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", cmd],
                        cwd=str(REPO_ROOT),
                        text=True,
                        encoding="utf-8",
                        capture_output=True,
                        env=env,
                        check=False,
                    )
                    self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
                    self.assertIn("[DRY-RUN]", proc.stdout)
                    self.assertIn(expected_frag, proc.stdout)
                    self.assertFalse((Path(tmp_home) / expected_frag).exists())

    def test_install_sh_dry_run_when_usable_bash_available(self) -> None:
        bash_exe = shutil.which("bash")
        if bash_exe is None:
            self.skipTest("bash executable not available on PATH")
        probe = subprocess.run(
            [bash_exe, "-c", "command -v find >/dev/null && command -v sort >/dev/null"],
            text=True,
            capture_output=True,
            check=False,
        )
        if probe.returncode != 0:
            self.skipTest("Usable POSIX bash environment not available on this host")

        codex_target = "cod" + "ex"
        codex_dir_frag = "." + "cod" + "ex"
        claude_dir_frag = "." + "claude"

        with tempfile.TemporaryDirectory() as tmp_home:
            env = os.environ.copy()
            env["HOME"] = tmp_home
            for target_name, expected_frag in (
                (codex_target, codex_dir_frag),
                ("claude", claude_dir_frag),
            ):
                with self.subTest(target=target_name):
                    proc = subprocess.run(
                        [bash_exe, str(self.sh_path), "--target", target_name, "--dry-run"],
                        cwd=str(REPO_ROOT),
                        text=True,
                        encoding="utf-8",
                        capture_output=True,
                        env=env,
                        check=False,
                    )
                    self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
                    self.assertIn("[DRY-RUN]", proc.stdout)
                    self.assertIn(expected_frag, proc.stdout)
                    self.assertFalse((Path(tmp_home) / expected_frag).exists())


if __name__ == "__main__":
    unittest.main()
