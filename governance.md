# Home Infrastructure Governance

`project-system.md` is the canonical source for HIS behavior, routing, project identity and authorization boundaries. This document summarizes the shared governance model; it does not replace the owning repository's procedures.

## Authority and retained recovery boundary

- On 2026-12-30, the owner accepted HIS as the routine support and procedure authority for Rotom, Gateway, NAS and PVE. Use the accepted HIS procedures for routine work; document and correct gaps in HIS as they are found. RS (`jaredwines/rotom-support`, repository ID `1390601496`) remains retained for recovery and rollback while the recovery release and media gates remain incomplete. Its initial HIS transfer baseline is `2b8d4d454794e8cf024d74c4cab092cefb4177cd`; later source refreshes are recorded in the migration history.
- Steam Deck Support remains the operating reference for Steam Deck. Its migration into HIS has not started in this stage.
- HIA owns Ansible implementation and PVE recovery tooling and tests; HIS owns operating procedures and retains the operator guidance. The current script-backed PVE recovery migration and USB bundle are the planned interim successor to the RS procedure. RS remains the recovery and rollback reference until that candidate's release, media, and fresh-hardware gates pass. The owner's long-term direction is to replace USB-led recovery with HIA Ansible recovery playbooks. Those playbooks are not implemented: `recover-infrastructure.yml` remains fail-closed and the recovery inventory is empty. The future design needs an independent control node that remains available when Rotom and PVE are unavailable, plus a decision about physical PVE installation and boot media. After the HIA interim path is accepted, keep it until the Ansible workflow passes equivalent isolated fresh-hardware validation and is accepted. HIA's full Compose deployment entry point also remains fail-closed. HIC remains the reviewed Compose source; HIS governs routine exact-unit staging and installation.
- HIC at `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) contains the reviewed Compose source formerly called RC. Its previous `rotom-compose` URL redirects to the same repository.

## Change and verification rules

- Keep one current owner for each fact and procedure. During transfer, label copied material as staged and preserve its exact source revision.
- Compare migrated guidance with current evidence before changing its authority label. Preserve dated evidence and mark unresolved differences for verification.
- Keep credentials, private keys, secrets, raw sensitive diagnostics and application data out of public repositories.
- Repository changes do not authorize changes to Rotom, PVE, Gateway, NAS, Steam Deck, running containers, accounts, permissions or external services.
- Retain source repositories and recovery materials until replacements are verified and the transition is accepted.

See the [staged migration record](history/rs-to-his-migration.md) for the current transfer boundary and source inventory.
