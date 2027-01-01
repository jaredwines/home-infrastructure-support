# PVE and Rotom Recovery: Operator Procedure Draft

> **Draft for design review only — not an operating procedure.** This document has not been verified against a replacement PVE host, Rotom, recovery media, or real backups. Do not use it to recover or change a system. The HIA recovery entry point remains fail-closed. PVE recovery verification is deferred by the owner and is not required to retire RS.

## Purpose and scope

Outline a future owner-directed response to loss of PVE and its Rotom guest while preserving surviving NAS data, backups, credentials, independent access, and personal recovery paths. This draft does not establish current recovery readiness, authorize an operation, or specify commands. For routine backup scope and existing preservation rules, use [Backup and restore](../../runbooks/backup-and-restore.md). The [PVE recovery source archive](../../history/pve-recovery-source/README.md) remains unverified historical design input, not current recovery guidance.

The companion [HIA recovery automation design](https://github.com/jaredwines/home-infrastructure-automation/blob/329a55f634eb7162dcf43766c617863051a59f96/recovery/pve-ansible-recovery-design.md) is also a non-operational candidate. It does not implement recovery or activate the HIA scaffold.

## Non-negotiable boundaries

- Jared performs PVE administration where HIS requires it. Each destructive, disruptive, security-sensitive, permission-changing, backup, or service-activation action requires the applicable explicit authorization and a reviewed procedure.
- The failed Rotom guest cannot be assumed to provide the control node, documentation, credentials, DNS, or storage access needed to recover itself. Preserve independent personal recovery; do not use personal credentials as an AI administration fallback.
- Treat all backups, snapshots, VM archives, NAS data, configuration, and credentials as critical. Do not delete, overwrite, prune, retarget, or alter backup repositories or schedules to make recovery proceed. Select and protect exact sources and destinations before any future action.
- Do not assume a replacement host's identity, trusted key, accounts, permissions, network addresses, PVE version, hardware, or storage mapping. A planned connection does not authorize provisioning or a policy change.
- Keep restored workloads isolated from surviving systems until the target, identity, state, dependencies, and activation scope have been reviewed and separately authorized. Stop on ambiguity or conflict.

## Draft operator sequence

The following are design checkpoints. Each needs actual task-specific procedures, authorized inputs, expected results, and safe-stop instructions before it can be used.

1. **Declare scope and preserve sources.** Identify the lost and surviving systems, responsible human operator, independent control device, available HIS instructions, protected inputs, and exact backup sources. Preserve existing recovery media and copies. Stop if any required source, authority, or independent access is uncertain.
2. **Prepare a replacement PVE environment.** The authorized human identifies compatible installation media and target hardware and establishes a separately authorized management path. Record non-secret target identity and trust evidence; do not infer that a prior alias or key is ready on the replacement host.
3. **Select recovery points and targets.** Identify the intended PVE configuration, Rotom VM archive, guest-local backup, and NAS data by exact source, timestamp, consistency, and owner-approved destination. Confirm that no surviving system or original recovery source will be overwritten. Stop if consistency, capacity, or ownership is unclear.
4. **Recover into isolation.** Under a future reviewed HIS procedure, the human operator and any separately authorized HIA automation would recover selected host and guest components to the designated isolated targets. Do not assume the dormant historical tools or HIA's fail-closed scaffold can perform this work.
5. **Review before activation.** Assess identity, permissions, storage, application dependencies, network isolation, and potential conflicts with surviving systems. Document unresolved differences. No workload reconnection, backup-job change, or schedule activation follows merely from restoring files or a VM.
6. **Handoff and later verification.** Record sanitized evidence, unverified gaps, and next ownership. Any later recovery rehearsal, activation, or claim of readiness needs an appropriately reviewed scope and authorization. Verification is deferred; this draft does not make RS retirement depend on a rehearsal.

## Decisions and inputs still required

| Decision | Current status |
| --- | --- |
| Independent controller, boot media, connection, and trust path | Not established by this draft. |
| Replacement hardware, PVE version, storage map, and isolated network | Not established by this draft. |
| Exact recovery points, destination selection, and consistency evidence | Must be selected and verified for the actual incident. |
| Human versus automation responsibilities and any recovery privileges | Must be separately designed and authorized; existing HIA target accounts do not imply recovery privileges. |
| Offline HIS instructions, HIA source, dependencies, and protected inputs | Availability and integrity are not established by this draft. |
| Later test and activation scope | Deferred by the owner; no recovery verification has been performed here. |

## Maintenance

Keep this draft separate from current task routers and do not promote it to a procedure until its unresolved inputs, implementation, approvals, and applicable later verification are addressed. Update the owning HIS procedures and HIA implementation together when an approved design changes. Preserve source provenance and existing independent recovery material throughout.
