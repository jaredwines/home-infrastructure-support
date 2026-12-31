> **Historical RS repository overview.** Preserved as provenance only. Its procedures, paths, and authority statements are not current HIS instructions. Use the current [Rotom device overview](../../devices/rotom/README.md) and applicable HIS runbooks.

# Rotom Support Overview

> **Historical provenance:** Copied from RS `README.md` at commit `2b8d4d4`, with a source refresh at `a5a286bc5b7bb00ee237472a87b711b194587a6a` on 2026-12-30. Its former HIS use and source revisions are recorded for history; this archived copy is not current guidance.

This repository is the Git working copy for **Rotom Support** (**RS**). RS is all intentionally tracked repository content; local untracked files, ignored files, temporary artifacts, generated output, and Git's internal metadata are not RS merely because they exist inside the checkout.

The RS describes supported state. It distinguishes **Current**, **Historical**, **Retired**, **Proposed**, and **Needs Verification** information so that plans and old evidence are not mistaken for live configuration.

## New to RS? Start here

This path is for people and AI assistants. For an administration or recovery task:

1. If an AI assistant is doing the work, load its active instructions and this repository's [AGENTS.md](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/AGENTS.md) first. They define execution and safety boundaries; they do not replace the runbook.
2. Open [01 - Rotom Server Inventory](../../devices/README.md) and choose the task or symptom.
3. Follow its link to the canonical procedure in documents 02–07, or the path reference in 08. Read its current-state inputs, read-only preflight, stop conditions, and evidence dates before acting.
4. Compare the documented state with read-only live evidence. If they conflict, investigate and report the discrepancy before making a change. Act only within the task's authorization, then verify the result.
5. Treat architecture and guides as explanatory or task-supporting material; the numbered runbook owns current operational facts and procedures. Treat historical and retired material as evidence, not current instructions.

For a first route check, a Docker-backed website failure goes from [01's task router](../../devices/README.md#start-by-task-or-symptom) to [02's website procedure](../../devices/rotom/runbooks/02-Docker-Services.md#diagnose-and-recover-a-docker-backed-website). A NAS mount failure goes through the same router to [04's mount procedure](../../devices/nas/runbooks/storage-and-mounts.md#diagnose-and-recover-a-configured-nas-mount). Open the destination and identify its preflight and stop conditions before using any action command.

For an RS documentation change, follow [00 - RS Governance and Change Control](../../devices/rotom/runbooks/00-Rotom-Change-Log.md#current-documentation-maintenance-rules), the canonical maintenance contract. It covers content ownership, evidence, validation, and delivery. Read the [dated change history](../rs-change-history.md) when the task needs provenance.

## Documentation map

The primary operational authority within RS is the Core Numbered Reference Set in `runbook/`:

| Document | Purpose |
| --- | --- |
| [00 - RS Governance and Change Control](../../devices/rotom/runbooks/00-Rotom-Change-Log.md) | Canonical maintenance contract and history index |
| [01 - Rotom Server Inventory](../../devices/README.md) | Task router, symptom index, architecture overview, and source map |
| [02 - Docker Deployment and Application Operations](../../devices/rotom/runbooks/02-Docker-Services.md) | Compose deployment, application workflows, recovery, and service contracts |
| [03 - Network and Domains](../../runbooks/networking.md) | Listener, routing, DNS, proxy, TLS, and access operations |
| [04 - NAS and Storage](../../devices/nas/runbooks/storage-and-mounts.md) | NAS/NFS diagnosis, mount recovery, and storage reference |
| [05 - Backup and Restore](../../runbooks/backup-and-restore.md) | Backup protection rules, assurance, repositories, and restore operations |
| [06 - Rotom Operations, Monitoring, and Automation](../../runbooks/maintenance.md) | Homepage cards, monitoring, timers, automation, updates, and publication |
| [07 - Users and Permissions](../../runbooks/users-and-permissions.md) | Identity, ownership, permission, privilege, and access operations |
| [08 - Rotom Directory Tree](../../devices/rotom/directory-tree.txt) | Current filesystem reference with historical paths clearly separated |
| [09 - RS Change History](../rs-change-history.md) | Protected dated documentation and system-change history |

Within RS, the numbered runbook remains its documented-state and recovery/rollback reference. Since 2026-12-30, HIS owns routine procedures for Rotom, Gateway, NAS and PVE. This page describes RS repository structure and does not replace HIS routine guidance. The current HIS routing and source map live in [01 - Rotom Server Inventory](../../devices/README.md).

## Repository map

- [`runbook/`](../../devices/rotom/runbooks/README.md) contains the retained RS reference set for recovery, rollback, and dated operational evidence.
- [`architecture/`](../../architecture/README.md) contains explanatory system architecture and orientation.
- [`guide/`](../../devices/rotom/guide/README.md) contains supplementary RS task and recovery references; HIS governs routine server procedures.
- [`internals/`](../../scripts/README.md) contains agent support, repository tooling, validation, and publication implementation.
- Root-level tracked files provide repository governance, navigation, and Git configuration or metadata according to each file's purpose.

All intentionally tracked files in these areas are RS components. Membership does not give supplementary, internal, or navigational material authority over the applicable current runbook.

## Supplementary guides

Every tracked file under `guide/` is an RS component but remains outside the Core Numbered Reference Set and is validated separately. Use [PVE and Rotom Total-Loss Recovery](../pve-recovery-source/PVE-and-Rotom-Total-Loss-Recovery.md) for blank-hardware disaster-recovery orchestration and acceptance. HIS currently publishes a staged copy of this guide without making it a canonical operational fact owner in either repository; RS remains the operating authority until the migrated documentation is separately accepted.

The [Rotom Architecture System](../../architecture/Rotom-Architecture-System.md) is an explanatory RS component. It helps readers understand the system but does not override current runbook facts or procedures.

Use the checkout resolved by `rs path` as the working source for Rotom Support. Commit and push RS changes through `rs`; no separate Available Sources copy is maintained or required.

## Using this repository

- Treat dated evidence and explicit state labels as more authoritative than unstated assumptions.
- Use the current runbook documents for operational reference; do not use older change-log entries as instructions to recreate prior state.
- Read the canonical maintenance contract in [00 - RS Governance and Change Control](../../devices/rotom/runbooks/00-Rotom-Change-Log.md) before preparing an RS change.
- Use the guarded `rs` helper for normal repository operations. `rs path` resolves the active checkout.
- Place new content using [Content Placement and Document Layout](../../devices/rotom/runbooks/00-Rotom-Change-Log.md#content-placement-and-document-layout).
- Follow the single [Required RS Validation](../../devices/rotom/runbooks/00-Rotom-Change-Log.md#required-rs-validation) checklist; the [tooling index](../../scripts/tooling/README.md) explains each check.

## Safety

Never commit passwords, tokens, private keys, VPN credentials, cookies, Home Assistant secrets, Restic passwords, or other authentication material. Do not publish or share repository contents without reviewing them for sensitive operational, personal, or infrastructure information.

## Keeping the RS current

The canonical RS maintenance contract is [00 - RS Governance and Change Control](../../devices/rotom/runbooks/00-Rotom-Change-Log.md). It defines content ownership, required evidence and validation, dated change-history entry rules, and the supported publication workflow. The protected entries are in [09 - RS Change History](../rs-change-history.md). This README is repository navigation and does not replace that contract.
