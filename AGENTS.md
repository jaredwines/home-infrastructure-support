# HIS Repository Instructions

Read [`project-system.md`](project-system.md) before governed work in this repository. It is the canonical source for HIS identity, authority routing, current migration state, permissions and safeguards. Follow [`governance.md`](governance.md) for repository-wide change boundaries.

The documents under `architecture/`, `devices/`, `runbooks/`, `history/` and `scripts/` include material first transferred from RS commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd`; later source refreshes and exact provenance are recorded in the migration history. On 2026-12-30, the owner accepted HIS as the routine support and procedure authority for Rotom, Gateway, NAS and PVE. RS remains retained for recovery and rollback; it is not the routine procedure source. Steam Deck Support remains authoritative for Steam Deck. Preserve source provenance without labeling accepted routine HIS procedures as pending.

Use HIA for Ansible implementation, HIS for routine operating procedures, and HIC for reviewed Compose source (formerly RC). RS remains available for recovery and rollback. HIC is not the RS source. Repository documentation does not authorize host changes, Compose activation, account changes, or access provisioning.

Preserve dated evidence, source provenance, recovery guidance and existing safeguards. Do not place secrets or sensitive diagnostic output in HIS. Use revision-aware repository operations and report checks actually performed.
