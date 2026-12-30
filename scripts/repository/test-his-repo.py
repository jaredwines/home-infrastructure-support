#!/usr/bin/env python3
"""Isolated tests for the read-only HIS repository helper."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HELPER = Path(__file__).with_name("his-repo.py").resolve()
ORIGIN = "https://github.com/jaredwines/home-infrastructure-support.git"


def git(path, *args):
    return subprocess.run(
        ["git", "-C", str(path), *args], text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
    ).stdout.strip()


class HelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="his-repo-test-")
        self.root = Path(self.tmp.name)
        self.remote = self.root / "origin.git"
        self.repo = self.root / "checkout"
        subprocess.run(
            ["git", "init", "--bare", "--initial-branch=main", str(self.remote)],
            check=True, stdout=subprocess.DEVNULL,
        )
        subprocess.run(
            ["git", "init", "--initial-branch=main", str(self.repo)],
            check=True, stdout=subprocess.DEVNULL,
        )
        git(self.repo, "config", "user.name", "HIS test")
        git(self.repo, "config", "user.email", "his-test@example.invalid")
        names = ("README.md", "AGENTS.md", "project-system.md", "governance.md",
                 "scripts/publisher/test-publisher.py")
        for name in names:
            target = self.repo / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                "print('publisher fixture passed')\n" if name.endswith(".py")
                else f"fixture: {name}\n", encoding="utf-8",
            )
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-m", "Seed isolated HIS fixture")
        git(self.repo, "remote", "add", "origin", str(self.remote))
        git(self.repo, "push", "-u", "origin", "main")
        git(self.repo, "remote", "set-url", "origin", ORIGIN)
        self.env = os.environ.copy()
        self.env.update({
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "url." + self.remote.as_uri() + ".insteadOf",
            "GIT_CONFIG_VALUE_0": ORIGIN,
            "XDG_CONFIG_HOME": str(self.root / "config"),
        })

    def tearDown(self):
        self.tmp.cleanup()

    def run_helper(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(HELPER), *args], cwd=cwd or self.repo,
            env=self.env, text=True, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, check=False,
        )

    def test_path_status_and_check(self):
        result = self.run_helper("path")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual(result.stdout.strip(), str(self.repo.resolve()))
        status = self.run_helper("status")
        self.assertEqual(status.returncode, 0, status.stdout)
        self.assertIn("Network was not checked.", status.stdout)
        checked = self.run_helper("check")
        self.assertEqual(checked.returncode, 0, checked.stdout)
        self.assertIn("Local main matches freshly fetched origin/main", checked.stdout)
        self.assertIn("HIS CHECK: PASS", checked.stdout)

    def test_check_rejects_dirty_checkout(self):
        (self.repo / "README.md").write_text("local change\n", encoding="utf-8")
        result = self.run_helper("check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("local changes", result.stdout)

    def test_check_rejects_local_commit_not_published_to_origin(self):
        (self.repo / "README.md").write_text("local committed change\n", encoding="utf-8")
        git(self.repo, "add", "README.md")
        git(self.repo, "commit", "-m", "Unpublished local commit")
        result = self.run_helper("check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ahead 1", result.stdout)

    def test_path_rejects_wrong_origin_and_branch(self):
        git(self.repo, "remote", "set-url", "origin", "https://example.invalid/not-his.git")
        result = self.run_helper("path")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unable to resolve", result.stdout)
        git(self.repo, "remote", "set-url", "origin", ORIGIN)
        git(self.repo, "checkout", "-b", "proposal")
        result = self.run_helper("path")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Expected branch 'main'", result.stdout)

    def test_diff_log_and_no_mutating_commands(self):
        (self.repo / "README.md").write_text("local change\n", encoding="utf-8")
        result = self.run_helper("diff")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("local change", result.stdout)
        log = self.run_helper("log", "1")
        self.assertEqual(log.returncode, 0, log.stdout)
        self.assertIn("Seed isolated HIS fixture", log.stdout)
        self.assertNotEqual(self.run_helper("log", "51").returncode, 0)
        for command in ("pull", "commit", "push"):
            with self.subTest(command=command):
                self.assertNotEqual(self.run_helper(command).returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
