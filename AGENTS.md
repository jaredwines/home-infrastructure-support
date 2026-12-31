# HIS Repository Instructions

Read [`project-system.md`](project-system.md) before governed work in this repository. It is the canonical source for HIS identity, authority routing, current migration state, permissions and safeguards. Follow [`governance.md`](governance.md) for repository-wide change boundaries.

The documents under `architecture/`, `devices/`, `runbooks/`, `history/` and `scripts/` include material first transferred from RS commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd`; later source refreshes and exact provenance are recorded in the migration history. On 2026-12-30, the owner accepted HIS as the routine support and procedure authority for Rotom, Gateway, NAS and PVE. RS is deprecated as an operating authority and retained only as unverified historical recovery and rollback source material. HIS now owns Steam Deck operating procedures under devices/steam-deck/; the SS source commit and migration record preserve provenance. SS is archived as historical provenance; GitHub metadata confirmed the archive on 2026-12-31. The repository migration did not connect to or verify the Deck. Preserve dated evidence and do not label accepted HIS guidance as pending.

Use HIA for Ansible implementation, HIS for routine operating procedures, and HIC for reviewed Compose source (formerly RC). RS is retained only as unverified historical recovery and rollback source material. HIC is not the RS source. Repository documentation does not authorize host changes, Compose activation, account changes, or access provisioning.

Preserve dated evidence, source provenance, recovery guidance and existing safeguards. Do not place secrets or sensitive diagnostic output in HIS. Use revision-aware repository operations and report checks actually performed.
