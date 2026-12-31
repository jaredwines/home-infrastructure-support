# Rotom Runbook Overview

> **RS source provenance:** This runbook index was copied from RS at commit `2b8d4d4`. Its procedure boundaries remain adapted: HIS governs routine server work, and RS remains the recovery/rollback reference.

The numbered `00`–`09` files preserve the RS Core Numbered Reference Set as source and recovery history. For routine operations, start with the HIS [server inventory](../../README.md) and applicable HIS runbook. Use [00 — RS Governance and Change Control](00-Rotom-Change-Log.md) only when maintaining RS or following retained recovery/rollback records, and [09 — RS Change History](../../../history/rs-change-history.md) as protected dated evidence.

The runbook is optimized for AI assistants to retrieve and follow current facts and procedures accurately and safely. Human readability supports oversight. The [RS Audience and Quality Standard](00-Rotom-Change-Log.md#rs-audience-and-quality-standard) governs this approach and requires preservation of accuracy, completeness, safety, evidence, context, and authority boundaries.

## Numbered sources

- [`00`](00-Rotom-Change-Log.md): maintenance contract and history index
- [`01`](../../README.md): task router, high-level inventory, and source map
- [`02`](02-Docker-Services.md): Docker deployment, application workflows, and service recovery
- [`03`](../../../runbooks/networking.md): networking, DNS, proxying, TLS, and access
- [`04`](../../nas/runbooks/storage-and-mounts.md): NAS, NFS, storage, and mount recovery
- [`05`](../../../runbooks/backup-and-restore.md): backup and restore
- [`06`](../../../runbooks/maintenance.md): maintenance, monitoring, Homepage cards, timers, automation, and publication
- [`07`](../../../runbooks/users-and-permissions.md): identities, ownership, privileges, and access
- [`08`](../directory-tree.txt): current and historical filesystem topology
- [`09`](../../../history/rs-change-history.md): protected dated change history

Maintain these sources under the [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Use [Content Placement and Document Layout](00-Rotom-Change-Log.md#content-placement-and-document-layout) for new material and [Required RS Validation](00-Rotom-Change-Log.md#required-rs-validation) for checks. Detailed procedures and configuration facts belong in their numbered owners, not in this index.

This tracked README is an RS navigation file. It is **not** a numbered runbook, part of the Core Numbered Reference Set, or a canonical operational fact owner. The checkout resolved by `rs path` is the working source for all RS content; a separate reference copy is not maintained.
