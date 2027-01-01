# HIS Repository Maintenance Tooling

> **Repository boundary:** HIS owns applicable support, recovery, and rollback guidance for Rotom, Gateway, NAS and PVE; stop when a required procedure is missing or unverified. This read-only helper supports HIS repository inspection and does not replace RS's guarded repository commands.

This folder contains a HIS-specific, read-only repository helper. HIS source changes use the authorized branch and pull-request workflow, so this helper intentionally has no pull, commit, or push command.

## Commands

From the HIS checkout:

```bash
python3 scripts/repository/his-repo.py path
python3 scripts/repository/his-repo.py status
python3 scripts/repository/his-repo.py check
python3 scripts/repository/his-repo.py diff
python3 scripts/repository/his-repo.py log 10
```

The helper verifies the exact HIS repository origin. `path` also requires `main` tracking `origin/main`. `status`, `diff`, and `log` do not contact GitHub. `check` refuses a dirty or non-main checkout, fetches current `origin/main`, requires the local main branch to match it, checks required tracked files, and runs the publisher validation.

If run outside the checkout, configure `~/.config/his/repository` with the absolute checkout path. `XDG_CONFIG_HOME` is respected.

## Validation

Run the isolated synthetic tests with:

```bash
python3 scripts/repository/test-his-repo.py
```

The tests use a temporary Git repository and local bare remote. They do not use GitHub credentials, modify a live checkout, or install the helper.

## Migration boundary

The original RS repository helper, `rr` compatibility wrapper, and RS-specific document validators remain in RS. The HIS helper is an adaptation for HIS's branch and pull-request workflow; it is not a rename or replacement for `rs`. Adding this source does not install a command or transfer operational authority.
