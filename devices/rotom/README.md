# Rotom

Rotom is the Debian VM used for HIS management and maintenance, and it hosts the Docker services documented by HIS.

## Routine operations

- Start with the [Home Infrastructure Inventory and Task Router](../README.md#start-by-task-or-symptom).
- Use the [Rotom Docker and service runbook](runbooks/02-Docker-Services.md) for container operations, HIC source review, Ansible CLI checks, and the scoped exact-unit workflow.
- Use the shared HIS [networking](../../runbooks/networking.md), [backup and restore](../../runbooks/backup-and-restore.md), [maintenance](../../runbooks/maintenance.md), and [users and permissions](../../runbooks/users-and-permissions.md) runbooks for cross-device procedures.
- Administer Rotom locally from the Rotom VM as `ai`; do not SSH to Rotom from itself.

## Recovery source boundary

The former RS PVE and Rotom recovery guidance is preserved under [history/pve-recovery-source](../../history/pve-recovery-source/README.md) as unverified historical input for future HIA Ansible recovery. It is not current recovery or rollback guidance. HIA's recovery playbooks remain a future, fail-closed capability.

The former RS overview is preserved at [history/rs-archive/Rotom-Support-Overview.md](../../history/rs-archive/Rotom-Support-Overview.md).