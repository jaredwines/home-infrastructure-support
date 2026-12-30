# RS-to-HIS Migration Record

## Staged transfer from RS commit `2b8d4d4`

GitHub identity verification on 2026-12-29 confirms RS is `jaredwines/rotom-support` (repository ID `1390601496`) at source commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd`. HIC is `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) and contains the reviewed Compose source formerly called RC; the prior `rotom-compose` URL redirects to this repository. The former empty HIC repository (ID `1514984455`) is deleted. This HIS candidate is on branch `codex/rs-to-his-docs-2b8d4d4`, based on HIS `main` at `9ece5b6274dadb4581d7b9a38222eed71549fa4f`. It copies 25 documentation files into HIS and preserves the RS source snapshot in `rotom-support`. Each copied Markdown file carries a staged-migration notice; links to source tooling that is not transferred are pinned to the RS source commit.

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

- RS scripts, service units, tests or recovery bundle outputs.
- HIC/RC Compose files or the live `/srv/rotom/stacks/` working tree.
- SS documentation, scripts, assets or fixtures.
- Authority cutover, source deletion, repository archival, host changes or service lifecycle actions.

Until the transition is accepted, the staged copies are review material and current RS/SS sources retain operational authority. HIA remains the implementation repository; its current recovery and Compose deployment entry points remain fail-closed.
