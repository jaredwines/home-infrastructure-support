# Home Infrastructure Governance

`project-system.md` is the canonical source for HIS behavior, routing, project identity and authorization boundaries. This document summarizes the shared governance model; it does not replace the owning repository's procedures.

## Authority during migration

- The current `main` branch of `jaredwines/rotom-support` (repository ID `1390601496`) remains the operating reference for Rotom, Gateway, NAS and PVE until the staged HIS replacement is reviewed and accepted. The latest verified RS revision is recorded in the migration history; commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd` is the initial HIS transfer baseline.
- Steam Deck Support remains the operating reference for Steam Deck. Its migration into HIS has not started in this stage.
- HIA owns Ansible implementation and the assigned future PVE recovery tooling and tests. HIS retains the recovery procedures and offline operator guidance. HIA's recovery and Compose deployment entry points remain fail-closed until separately reviewed, implemented, and verified. HIC remains the reviewed Compose source; current RS authority governs supported deployment operations.
- HIC at `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) contains the reviewed Compose source formerly called RC. Its previous `rotom-compose` URL redirects to the same repository.

## Change and verification rules

- Keep one current owner for each fact and procedure. During transfer, label copied material as staged and preserve its exact source revision.
- Compare migrated guidance with current evidence before changing its authority label. Preserve dated evidence and mark unresolved differences for verification.
- Keep credentials, private keys, secrets, raw sensitive diagnostics and application data out of public repositories.
- Repository changes do not authorize changes to Rotom, PVE, Gateway, NAS, Steam Deck, running containers, accounts, permissions or external services.
- Retain source repositories and recovery materials until replacements are verified and the transition is accepted.

See the [staged migration record](history/rs-to-his-migration.md) for the current transfer boundary and source inventory.
