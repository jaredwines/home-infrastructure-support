# HIS Repository Instructions

Read [`project-system.md`](project-system.md) before governed work in this repository. It is the canonical source for HIS identity, authority routing, current migration state, permissions and safeguards. Follow [`governance.md`](governance.md) for repository-wide change boundaries.

The documents under `architecture/`, `devices/`, `runbooks/`, `history/` and `scripts/` include staged copies first transferred from RS commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd`; some files were refreshed from later RS revisions. See the migration record for exact provenance. Preserve staged-migration notices. Until a separately reviewed transition is accepted, current RS `main` remains authoritative for Rotom, Gateway, NAS and PVE; Steam Deck Support remains authoritative for Steam Deck.

Use HIA for Ansible implementation and HIC for the current reviewed Compose source (the former RC repository). The RS source remains in `rotom-support`; do not treat HIC as the RS source or alter Compose deployment state as part of this staged documentation transfer. Repository documentation does not authorize host changes, Compose activation, account changes, or access provisioning.

Preserve dated evidence, source provenance, recovery guidance and existing safeguards. Do not place secrets or sensitive diagnostic output in HIS. Use revision-aware repository operations and report checks actually performed.
