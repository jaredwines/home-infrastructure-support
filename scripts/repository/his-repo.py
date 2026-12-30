#!/usr/bin/env python3
"""Read-only helper for the Home Infrastructure Support checkout."""
import os
from pathlib import Path
import subprocess
import sys

ORIGINS = {
    "https://github.com/jaredwines/home-infrastructure-support.git",
    "https://github.com/jaredwines/home-infrastructure-support",
    "git@github.com:jaredwines/home-infrastructure-support.git",
}
REQUIRED = (
    "README.md", "AGENTS.md", "project-system.md", "governance.md",
    "scripts/publisher/test-publisher.py",
)


class HisError(Exception):
    pass


def git(path, *args):
    try:
        return subprocess.run(
            ["git", "-C", str(path), *args], text=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
    except FileNotFoundError as exc:
        raise HisError("git was not found on PATH.") from exc


def output(path, *args):
    result = git(path, *args)
    if result.returncode:
        raise HisError(result.stderr.strip() or "git command failed")
    return result.stdout.strip()


def expected_origin(path):
    result = git(path, "config", "--local", "--get-all", "remote.origin.url")
    values = [x.strip() for x in result.stdout.splitlines() if x.strip()]
    return result.returncode == 0 and len(values) == 1 and values[0] in ORIGINS


def resolve():
    current = git(Path.cwd(), "rev-parse", "--show-toplevel")
    if current.returncode == 0:
        candidate = Path(current.stdout.strip()).resolve()
        if expected_origin(candidate):
            return candidate
    config_home = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    config = config_home / "his" / "repository"
    if config.is_file():
        try:
            value = config.read_text(encoding="utf-8").splitlines()[0].strip()
        except (OSError, IndexError, UnicodeError) as exc:
            raise HisError(f"Cannot read configured HIS path: {config}") from exc
        if value:
            candidate = Path(value).expanduser().resolve()
            if candidate.exists():
                return candidate
    raise HisError(
        "Unable to resolve the HIS checkout. Run inside it or configure "
        "~/.config/his/repository."
    )


def repository():
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        raise HisError("Run the HIS helper as a regular user, without sudo.")
    path = resolve()
    if git(path, "rev-parse", "--is-inside-work-tree").stdout.strip() != "true":
        raise HisError(f"Not a Git working tree: {path}")
    if not expected_origin(path):
        raise HisError("Unexpected HIS origin remote.")
    return path


def branch_info(path):
    branch = output(path, "branch", "--show-current") or "<detached>"
    upstream = git(path, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    return branch, upstream.stdout.strip() if upstream.returncode == 0 else "<none>"


def main_branch(path):
    branch, upstream = branch_info(path)
    if branch != "main":
        raise HisError(f"Expected branch 'main', found '{branch}'.")
    if upstream != "origin/main":
        raise HisError(f"Expected upstream 'origin/main', found '{upstream}'.")


def status(path):
    branch, upstream = branch_info(path)
    changes = output(path, "status", "--short")
    print("Home Infrastructure Support repository")
    print(f"  Path: {path}")
    print(f"  Remote: {output(path, 'config', '--local', '--get', 'remote.origin.url')}")
    print(f"  Branch: {branch}")
    print(f"  Upstream: {upstream}")
    print(f"  Latest: {output(path, 'log', '-1', '--oneline')}")
    print(f"  Working tree: {'DIRTY' if changes else 'clean'}")
    if changes:
        print(changes)
    if upstream == "origin/main":
        counts = git(path, "rev-list", "--left-right", "--count", "origin/main...HEAD")
        if counts.returncode == 0:
            behind, ahead = counts.stdout.split()
            print(f"  Cached origin/main: {behind} behind, {ahead} ahead")
        else:
            print("  Cached origin/main: unavailable")
    print("  Network was not checked.")


def check(path):
    main_branch(path)
    if output(path, "status", "--porcelain"):
        raise HisError("HIS checkout has local changes; resolve them before checking.")
    for name in REQUIRED:
        if git(path, "ls-files", "--error-unmatch", "--", name).returncode:
            raise HisError(f"Required tracked HIS file is missing: {name}")
    tracked = output(path, "ls-files").splitlines()
    if any(name == ".DS_Store" or name.endswith("/.DS_Store") for name in tracked):
        raise HisError("Tracked .DS_Store file found.")
    print(f"Checking Home Infrastructure Support at {path}")
    print("PASS  Expected repository, main branch, origin/main upstream, and clean tree")
    print("PASS  Required HIS files are tracked; no .DS_Store is tracked")
    fetched = git(path, "fetch", "--prune", "origin")
    if fetched.returncode:
        raise HisError("Could not verify current GitHub state: " + fetched.stderr.strip())
    behind, ahead = output(
        path, "rev-list", "--left-right", "--count", "origin/main...HEAD"
    ).split()
    if behind != "0" or ahead != "0":
        raise HisError(
            f"Checkout does not match origin/main (behind {behind}, ahead {ahead}); "
            "do not treat it as current."
        )
    print("PASS  Local main matches freshly fetched origin/main")
    result = subprocess.run(
        [sys.executable, str(path / "scripts/publisher/test-publisher.py")],
        cwd=path, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        check=False,
    )
    if result.returncode:
        raise HisError("HIS publisher validation failed:\n" + result.stdout.strip())
    print("PASS  HIS publisher validation")
    print("HIS CHECK: PASS")


def usage():
    return (
        "Usage: python3 scripts/repository/his-repo.py <command> [args]\n"
        "Commands: path, status, check, diff, log [N], help\n"
        "check verifies clean current main and runs publisher validation.\n"
        "There are no pull, commit, or push commands; use the authorized "
        "branch and pull-request workflow."
    )


def main(argv):
    if not argv or argv == ["help"]:
        print(usage())
        return 0
    try:
        path = repository()
        command, *args = argv
        if command == "path" and not args:
            main_branch(path)
            print(path)
        elif command == "status" and not args:
            status(path)
        elif command == "check" and not args:
            check(path)
        elif command == "diff" and not args:
            unstaged = output(path, "--no-pager", "diff", "--")
            staged = output(path, "--no-pager", "diff", "--cached", "--")
            print(unstaged or staged or "No tracked changes.")
        elif command == "log" and len(args) <= 1:
            count = 10
            if args:
                try:
                    count = int(args[0])
                except ValueError as exc:
                    raise HisError("log count must be an integer from 1 to 50.") from exc
            if not 1 <= count <= 50:
                raise HisError("log count must be from 1 to 50.")
            print(output(path, "--no-pager", "log", f"-{count}", "--oneline"))
        else:
            raise HisError(f"Unsupported command or arguments: {command}")
    except HisError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
