# RS-to-HIS Migration Record

## Staged transfer from RS commit `2b8d4d4`

GitHub identity verification on 2026-12-29 confirms RS is `jaredwines/rotom-support` (repository ID `1390601496`) at source commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd`. HIC is `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) and contains the reviewed Compose source formerly called RC; the prior `rotom-compose` URL redirects to this repository. The former empty HIC repository (ID `1514984455`) is deleted. The initial candidate branch `codex/rs-to-his-docs-2b8d4d4` was merged to HIS `main` by PR #4 at `caa6e69b1d2cd136cccd78d192067e39d292bcf4`. PR #5 refreshed the HIS copies of RS documents 02 and 09 from RS `main` at `eb5f3748b00a4027345d54387a4775265d270c6d`; it was merged at HIS commit `7d0a1f88b95abca9386c7a1fb7992946d6ba0d0d` on 2026-12-30. The original 25-document transfer and pinned RS source snapshot remain intact. Each copied Markdown file carries a staged-migration notice; links to source tooling that is not transferred are pinned to the RS source commit.

### Transfer status as of 2026-12-30

- **Verified source:** RS `main` is at `eb5f3748b00a4027345d54387a4775265d270c6d`; `rs check` passed with a clean checkout matching `origin/main`.
- **Verified mapping:** All 25 source paths from the baseline and all 25 HIS destinations exist. Only RS `runbook/02-Docker-Services.md` and `runbook/09-RS-Change-History.md` changed since the baseline; their HIS copies were refreshed in PR #5. The remaining 23 mapped source documents are unchanged since the baseline at this RS revision.
- **Verified links:** The staged candidate passed a relative-link and anchor scan across 24 mapped Markdown files with no missing targets or unresolved anchors. `git diff --check` passed. The GitHub rendered view of the Docker runbook was inspected; GitHub did not expose rendered content for the 645 KB change-history file, so that preview remains unverified.
- **Authority:** This is still a staged documentation transfer. RS remains the operational authority for Rotom, Gateway, NAS and PVE, and SS remains the authority for Steam Deck. No publisher, client, host or service cutover is recorded by the two HIS merges.

### File mapping

| Source at the baseline commit | HIS destination |
| --- | --- |
| `README.md` | `devices/rotom/README.md` |
| `architecture/README.md` | `architecture/README.md` |
| `architecture/Rotom-Architecture-Diagram.md` | `architecture/Rotom-Architecture-Diagram.md` |
| `architecture/Rotom-Architecture-System.md` | `architecture/Rotom-Architecture-System.md` |
| `guide/README.md` | `devices/rotom/guide/README.md` |
| `guide/Editing-Docker-Compose.md` | `devices/rotom/guide/Editing-Docker-Compose.md` |
| `guide/PVE-Recovery-Online-and-USB-Methods.md` | `devices/pve/runbooks/PVE-Recovery-Online-and-USB-Methods.md` |
| `guide/PVE-and-Rotom-Total-Loss-Recovery.md` | `runbooks/disaster-recovery.md` |
| `runbook/README.md` | `devices/rotom/runbooks/README.md` |
| `runbook/00-Rotom-Change-Log.md` | `devices/rotom/runbooks/00-Rotom-Change-Log.md` |
| `runbook/01-Rotom-Server-Inventory.md` | `devices/README.md` |
| `runbook/02-Docker-Services.md` | `devices/rotom/runbooks/02-Docker-Services.md` |
| `runbook/03-Network-and-Domains.md` | `runbooks/networking.md` |
| `runbook/04-NAS-and-Storage.md` | `devices/nas/runbooks/storage-and-mounts.md` |
| `runbook/05-Backup-and-Restore.md` | `runbooks/backup-and-restore.md` |
| `runbook/06-Maintenance-and-Automation.md` | `runbooks/maintenance.md` |
| `runbook/07-Users-and-Permissions.md` | `runbooks/users-and-permissions.md` |
| `runbook/08-Rotom-Directory-Tree.txt` | `devices/rotom/directory-tree.txt` |
| `runbook/09-RS-Change-History.md` | `history/rs-change-history.md` |
| `internals/README.md` | `scripts/README.md` |
| `internals/publisher/README.md` | `scripts/publisher/README.md` |
| `internals/tooling/README.md` | `scripts/tooling/README.md` |
| `internals/tooling/pve-recovery/README.md` | `scripts/pve-recovery/README.md` |
| `internals/tooling/repository/README.md` | `scripts/repository/README.md` |
| `internals/tooling/rotom-compose/README.md` | `scripts/rotom-compose/README.md` |

The RS root `AGENTS.md`, `internals/agents/README.md` and `internals/agents/rotom-global-AGENTS.md` were not copied as active HIS instruction files. Their applicable authority and safety boundaries are summarized in the new HIS root `AGENTS.md` and `governance.md`; the complete RS sources remain in the `rotom-support` repository. Documentation READMEs moved, but their associated scripts, service units and tests did not.

### Not included in this stage

- HIC/RC Compose files or the live `/srv/rotom/stacks/` working tree.
- SS documentation, scripts, assets or fixtures.
- Authority cutover, source deletion, repository archival, host changes or service lifecycle actions.

### Remaining tracked RS implementation and support files

The 25-file transfer copied documentation READMEs for these areas but not their 52 implementation, test, asset, or metadata files. Counts are from RS `main` at `eb5f3748b00a4027345d54387a4775265d270c6d`.

| RS area | Files not transferred | Candidate owner and gate |
| --- | ---: | --- |
| `internals/publisher/` | 9 | **Candidate HIS publisher port is included in this change.** Its isolated source checks and site preview pass; it is not installed. Preserve the live RS source until candidate validation, rollback, public route and client checks are complete. |
| `internals/tooling/pve-recovery/` | 30 | **Proposed HIA recovery implementation; HIS retains the recovery procedures.** Two published text resources are staged under `devices/pve/runbooks/`, and the tests README is archived. Preserve independently available offline resources and verify bundle assembly, restore and recovery tests before any RS retirement. |
| `internals/tooling/repository/` | 7 | **Proposed HIS repository maintenance tooling.** Review the `rs` helper and validation contracts, then decide which remain, are renamed, or are replaced; do not assume the current installed helper follows HIS. |
| `internals/tooling/rotom-compose/` | 2 | **Owner unresolved; HIC is a candidate** if the credential helper remains necessary for HIC access. Review its access boundary and installed copy; keep credentials outside Git. |
| RS root and agent metadata | 4 | HIS owns the active `AGENTS.md` and governance. Historical RS instruction snapshots are retained under `history/rs-published-pages/`; `.gitignore` remains to be reviewed separately. Do not use the archived RS instructions as active HIS policy. |

The remaining owner assignments are proposals. The publisher port and resource copies in this HIS change are candidates only; RS source files, installed units, the live site and operational authority remain with RS until replacements are reviewed and accepted. The support-site transition and client/tooling updates need their owning procedures and separate live verification.

### Live publisher baseline checked 2026-12-30

- Rotom's `rs check` passed. RS `main` is clean and matches GitHub at `eb5f3748b00a4027345d54387a4775265d270c6d`.
- The root-owned deployment clone at `/srv/rotom/appdata/platform/mkdocs-rr/repository` is clean on `main`, tracks `origin/main`, and uses the expected RS GitHub origin. Its HEAD and the site's `.repository-commit` marker both match the verified RS revision.
- The synchronization timer is active; the last one-shot service run exited successfully. The local published site returned HTTP 200.
- The installed `build-input.py` and both systemd unit files match the tracked RS sources. The installed `/usr/local/sbin/rotom-support-sync` differs only by omission of the two PVE Bootstrap redirect entries. RS records this live difference in [document 06](https://github.com/jaredwines/rotom-support/blob/eb5f3748b00a4027345d54387a4775265d270c6d/runbook/06-Maintenance-and-Automation.md); any publisher port must preserve those redirects.
- This read-only pass did not run a candidate `--validate-only` build or exercise rollback; the successful one-shot exit does not prove either. Verify the HIS candidate build, rollback path, public HTTPS route, and representative links before a source switch.
- These read-only checks establish the current RS publisher baseline. They do not establish an HIS publisher, verify the public HTTPS route or client behavior, or authorize a source switch. No publisher, site, unit, timer, or client was changed.

### HIS publisher candidate prepared 2026-12-30

- Ported the nine remaining publisher implementation/support files from RS `eb5f3748b00a4027345d54387a4775265d270c6d` into `scripts/publisher/`. The candidate sync source points to HIS `main`; the installed Rotom publisher and source selection are unchanged.
- The current RS publisher exposes 31 tracked files. The candidate maps the 25 transferred documents, preserves three additional published RS pages as marked history, stages `ONLINE-COMMAND.txt` and `START-HERE.txt` as PVE runbook resources, and serves the new HIS `AGENTS.md` at the matching root route. It preserves the old page and raw paths for moved files and the PVE Bootstrap aliases.
- Archived RS instruction pages carry the pinned source revision and a notice that they are not active HIS policy. The two PVE text resources remain byte-for-byte copies; their generated site pages identify them as staged RS material. The PVE runbook README records the authority and rehearsal limits.
- `python3 scripts/publisher/test-publisher.py` passed, including the embedded raw-path and redirect checks. `python3 scripts/publisher/preview-site.py --sudo-docker` passed without MkDocs warnings. `sh -n` passed for the publisher scripts and `git diff --check` passed.
- The candidate has not been installed on Rotom. A host `--validate-only` run, rollback exercise, public HTTPS route and representative live page/raw checks remain outstanding before a separately reviewed source switch. No service, timer, site, client or authority changed.

### HIS authority references synchronized after publisher port

- On 2026-12-30, corrected the HIS root instructions, project system, governance and README to identify `2b8d4d454794e8cf024d74c4cab092cefb4177cd` as the initial transfer baseline, record the later refresh of RS runbooks 02 and 09 from `eb5f3748b00a4027345d54387a4775265d270c6d`, and route current server operations to RS `main`.
- Merging publisher candidate PR #9 did not install it or change the live site, clients, or operational authority. The live source-switch gates remain outstanding.

Until the transition is accepted, the staged copies are review material and current RS/SS sources retain operational authority. HIA remains the implementation repository; its current recovery and Compose deployment entry points remain fail-closed.
