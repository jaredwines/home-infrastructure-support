# Home Infrastructure Governance

`project-system.md` is the canonical source for HIS behavior, routing, project identity and authorization boundaries. This document summarizes the shared governance model; it does not replace the owning repository's procedures.

## Authority and retained recovery boundary

- On 2026-12-30, the owner accepted HIS as the routine support and procedure authority for Rotom, Gateway, NAS and PVE. Use the accepted HIS procedures for routine work; document and correct gaps in HIS as they are found. RS (`jaredwines/rotom-support`, repository ID `1390601496`) is deprecated as an operating authority. Its PVE recovery content is unverified historical input for future HIA Ansible work; PVE recovery verification is not an RS-retirement gate. Its initial HIS transfer baseline is `2b8d4d454794e8cf024d74c4cab092cefb4177cd`; later source refreshes are recorded in the migration history.
- On 2026-12-31, the owner accepted the SS-to-HIS procedure transfer. HIS owns current Steam Deck procedures under devices/steam-deck/; the SS source repository is archived and retained as historical provenance; GitHub metadata confirmed its archived state on 2026-12-31. The transfer did not connect to or verify the Steam Deck. Preserve existing evidence and pending gates.
- HIA owns Ansible implementation and the assigned future PVE recovery tooling and tests. HIS owns routine procedures and retains the operator guidance. HIA's recovery and full Compose deployment entry points remain fail-closed until separately reviewed, implemented, and verified. HIC remains the reviewed Compose source; HIS governs routine exact-unit staging and installation. RS is deprecated; future recovery automation belongs in HIA.
- HIC at `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) contains the reviewed Compose source formerly called RC. Its previous `rotom-compose` URL redirects to the same repository.

## Recovery and rollback routing

Use applicable HIS recovery and rollback guidance. If a procedure is missing, unclear, or conflicts with evidence, stop the affected action and record the gap. As a last resort, consult the RS repository read-only for unverified historical context; do not execute its content as current guidance or assume a recovery capability is available. Preserve the existing sources and recovery material.

## Change and verification rules

- Keep one current owner for each fact and procedure. During transfer, label copied material as staged and preserve its exact source revision.
- Compare migrated guidance with current evidence before changing its authority label. Preserve dated evidence and mark unresolved differences for verification.
- Keep credentials, private keys, secrets, raw sensitive diagnostics and application data out of public repositories.
- Repository changes do not authorize changes to Rotom, PVE, Gateway, NAS, Steam Deck, running containers, accounts, permissions or external services.
- Retain source repositories and recovery materials through the transition decision. When the owner accepts a migration with explicit verification limits, preserve unverified source material under `history/` as provenance or future-design input and mark it as non-operational. Do not require recovery rehearsal when the accepted scope does not claim a working recovery replacement.

See the [staged migration record](history/rs-to-his-migration.md) for the current transfer boundary and source inventory.
