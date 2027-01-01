# HIS Documentation Organization

This guide helps maintainers and readers find information and keep it in an identifiable home. The [project system](project-system.md), [governance](governance.md), applicable workspace instructions, and procedure-specific safeguards govern authority and changes. This guide does not authorize infrastructure operations or override device instructions.

## Choose a source

| Need | Start here | Responsibility |
| --- | --- | --- |
| Project scope, authority, and boundaries | [Project system](project-system.md), [governance](governance.md), [agent instructions](AGENTS.md) | Governing entry points; link to detailed procedures and device instructions. |
| Find a device, subject, or task | [Device inventory and task router](devices/README.md), [shared runbook index](runbooks/README.md) | Route to the appropriate source; summarize rather than duplicate its detailed procedure. |
| A device-specific procedure or reference | [Rotom](devices/rotom/README.md), [Gateway](devices/gateway/README.md), [NAS](devices/nas/README.md), [PVE](devices/pve/README.md), [Steam Deck](devices/steam-deck/README.md) | Device information, procedures, guides, and assets. Steam Deck also has [local instructions](devices/steam-deck/AGENTS.md). |
| A subject spanning devices | [Shared runbooks](runbooks/README.md) | Shared procedures and subject registers. Device indexes link to the applicable owners. |
| System relationships | [Architecture](architecture/README.md) | Explanatory diagrams and dated context; detailed procedures remain with their owners. |
| Provenance and dated records | [RS migration record](history/rs-to-his-migration.md), [SS migration record](history/ss-to-his-migration.md), [RS change history](history/rs-change-history.md) | Dated evidence and transfer history. Read status and provenance notices before relying on any retained source. |
| Tools and integrations | [Scripts](scripts/README.md), [HIS skill](skills/his/SKILL.md), `tests/` | Maintained tooling, tests, and derived integrations; their instructions and permissions remain separate. |

Use the applicable source's evidence date and verification status. Use HIS for applicable recovery and rollback guidance; if it lacks a verified procedure, stop the affected action. RS may be consulted read-only as a last resort for unverified historical context, not current instructions. A copied historical record is not automatically current. If sources disagree, preserve and report the discrepancy and resolve it under applicable instructions before affected work.

## Subject owners

| Subject | Owner or entry point |
| --- | --- |
| Infrastructure overview and task selection | [Inventory and task router](devices/README.md) |
| Docker, Compose, services, and application workflows | [Rotom Docker services](devices/rotom/runbooks/02-Docker-Services.md); [Compose editing guide](devices/rotom/guide/Editing-Docker-Compose.md) is supplementary |
| Addresses, DNS, proxy, TLS, and exposure | [Networking](runbooks/networking.md) |
| NAS exports, mounts, and storage contracts | [NAS storage and mounts](devices/nas/runbooks/storage-and-mounts.md) |
| Backup scope, preservation, and applicable restore guidance | [Backup and restore](runbooks/backup-and-restore.md) |
| Timers, monitoring, automation, and site publication | [Maintenance](runbooks/maintenance.md) |
| Identities, permissions, SSH access, and credentials | [Users and permissions](runbooks/users-and-permissions.md) |
| Rotom filesystem paths | [Directory topology](devices/rotom/directory-tree.txt); check its dated current and historical labels |
| Steam Deck tasks and evidence | [Steam Deck runbook index](devices/steam-deck/runbooks/index.md), with its linked verification and compatibility records |
| Non-Steam games and artwork | [Steam Deck Steam guidance](devices/steam-deck/steam/README.md) and [artwork records](devices/steam-deck/steam/artworks/README.md) |
| PVE recovery design history | [PVE recovery source archive](history/pve-recovery-source/README.md); unverified history, not a current procedure |
| HIS repository and publisher tools | [Repository helper](scripts/repository/README.md), [publisher](scripts/publisher/README.md), [Compose credential helper](scripts/rotom-compose/README.md), [Steam Deck tools](scripts/steam-deck/README.md) |

The [subject table in the inventory](devices/README.md#choose-by-subject) is the task-facing router; this table describes where the detailed owners live. Device-specific indexes and runbook task routers provide more focused routes.

## Placement and names

- Keep one identifiable owner for each fact, procedure, or standard. A short summary can link to it; preserve immediate prerequisites and safeguards alongside actions that need them.
- Place device-specific information under the appropriate device and cross-device subject material in its shared owner. For work spanning areas, link from each relevant entry point rather than copying full procedures.
- Prefer descriptive, lowercase, hyphen-separated names for new ordinary Markdown files and directories. Keep standard interface names such as `README.md`, `AGENTS.md`, and `SKILL.md`; scripts and assets follow their own conventions.
- Use a descriptive document title and headings that match their content. Procedures should make scope, prerequisites, authorization, stop conditions, steps, expected results, and verification easy to find, subject to the owning procedure's requirements.
- Split a document when distinct topics have independent retrieval or maintenance needs and the split preserves necessary context. Combine content when separation obscures a single task or duplicates an owner. Length or naming uniformity alone is not a reason to move a file.
- Existing numbered, mixed-case, and compatibility paths can have inbound links and executable consumers. Before changing a path or heading, identify and preserve required source links, anchors, published and raw routes, tests, and external references. Preserve dated evidence and provenance.

## Maintenance during ordinary changes

1. Identify the owner, audience, applicable instructions, and evidence. Check for existing related material and resolve or report conflicts.
2. Update the owning source, its title and headings, and affected summaries and task routes together. Preserve evidence dates, verification limits, approval boundaries, stop conditions, and recovery context.
3. For moves, splits, merges, or heading changes, map old to new locations and review compatibility, publisher mappings, scripts, tests, and applicable cross-repository effects. Do not change another repository or installed integration without its own authorization.
4. Review the diff for correct placement, duplication, accurate names, and usable navigation. Run relevant link, publisher, device, and other checks. Report limitations; a structural check does not prove a procedure works.

Apply this review as content changes or ownership changes. A separate recurring audit, a new service, or a blanket rename is not required. Use the existing [publisher checks](scripts/publisher/README.md#validation-and-operation) and [Steam Deck validation](devices/steam-deck/README.md#validate-the-transferred-material) when relevant.
