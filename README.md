# Home Infrastructure Support (HIS)

Home Infrastructure Support (HIS) is the public AI-assisted support project for Rotom, Gateway, NAS, PVE and Steam Deck. The owner accepted HIS for routine support and procedures on Rotom, Gateway, NAS and PVE on 2026-12-30, and accepted the Steam Deck procedure transfer on 2026-12-31. Rotom is the primary environment for HIS management and maintenance; Wartortle and Blastoise are independent secondary environments. Use applicable HIS recovery and rollback guidance; stop when a required procedure is missing or unverified. RS is not an operating authority and may be consulted read-only only as a last resort for historical context. Its PVE recovery material is unverified input for future HIA Ansible work, not current recovery or rollback guidance. Steam Deck Support (SS) is no longer an operating authority; its procedure and support content is integrated under devices/steam-deck, with provenance recorded in the migration history. HIS grants no access or privileges.

**AI onboarding and maintenance:** Provide the public repository URL through authorized access and request an applicable operation, such as “Install, update and verify HIS” or “Initialize HIS”. Retrieve the complete raw Markdown of this README, including its AI ONBOARDING and AI MAINTENANCE comments, at the applicable verified revision. Retrieve the relevant canonical sources, respect governing instructions and permissions, and disclose unavailable access. Reading this document does not authorize execution. HTML comments are not private storage. If raw retrieval is unavailable, use existing authorized access or request the complete applicable source from the owner.

## Repository Structure

| Source | Responsibility |
| --- | --- |
| [README.md](README.md) | Human-readable overview, installation, SSH guidance, onboarding and validation |
| [AGENTS.md](AGENTS.md) | Repository-level assistant instructions that route through the project system |
| [project-system.md](project-system.md) | HIS behavior, environment detection, authority routing, connection selection and safeguards |
| [governance.md](governance.md) | Cross-project governance and change boundaries |
| [documentation-organization.md](documentation-organization.md) | Source map, placement, naming and maintenance guidance |
| [architecture/](architecture/) | Infrastructure architecture and dated evidence |
| [runbooks/](runbooks/README.md) | Accepted routine support procedures |
| [devices/](devices/README.md) | Device routing and documentation |
| [skills/his/SKILL.md](skills/his/SKILL.md) | Minimal standalone user-level Codex skill |
| [history/](history/rs-to-his-migration.md) | RS and SS migration records plus unverified historical PVE recovery source |
| [scripts/](scripts/README.md) | Repository, publisher, Compose credential, Steam Deck, and historical tooling |

The architecture, device, runbook, history and scripts documentation added in this migration branch began as a staged copy from RS commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd` in `jaredwines/rotom-support` (repository ID `1390601496`). RS runbooks 02 and 09 were refreshed at `eb5f3748b00a4027345d54387a4775265d270c6d`; five mapped documents were refreshed after RS commit `a5a286bc5b7bb00ee237472a87b711b194587a6a`. The PVE Ansible key policy and history copies were refreshed from RS commit `fde9c8fc8734eb816802ff63753a04e7a52df252`.

The HIC source transition at RS commit `02611daacfd349d5b83077caaa1d3f72dff34c3e` is now reflected in the server inventory and backup-and-restore copies. The Rotom directory-tree copy is current through RS commit `8d94ea84b1547db1234a3453e45f43ffb25f0a6e`; it records the installed 28-file HIC map. RS `main` was verified at `9fd68b04b19b88f6a9ca2c6f690c0157dd349def` after the HIC/Ansible staging update, then advanced to `35cb589924c9d30d79c71082ab086c927d88fd3b` after an earlier authority decision. That recovery/rollback routing has since been superseded: RS is deprecated, and its recovery material is unverified historical input, not current guidance.

The default Compose project and `tools` profile both validate; the stage-only service does not start with the default project. The latest staged refresh updates the HIC/HIA staging and deployment evidence in RS runbook 02 and the current history entry in runbook 09. Other source revisions remain listed in their staged notices. Mapping-specific links and source provenance remain in place.

HIA PR #4 updated the PVE key-policy wording and merged at `3b3c29ab256117fd32031008b025b4457fac620c`; HIA PR #5 merged a dormant PVE recovery source mirror at `278b0cccadbf7b0dccf835fd0a9b52bcb1c48139`, and all 12 synthetic tests passed. HIA PR #3 merged at `7af7a63cdefb6779cc2326ca14728cb9a43ba072` with a stage-only HIC workflow: its exact 28-file map stages one selected unit under `/work/stage`, without installation, target-host changes, service lifecycle, or a Semaphore task.

The former RS PVE recovery guide, launcher notes, and checklist are preserved as unverified historical source under `history/pve-recovery-source/` for future HIA Ansible design. They are not current recovery instructions. HIA recovery and full Compose deployment remain fail-closed. No recovery-media or fresh-hardware validation is part of this organization change. The owner accepted HIS for routine server operations on 2026-12-30; RS is deprecated and its PVE recovery content is unverified historical design input for future HIA Ansible work, not current recovery or rollback guidance.

HIC at `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) contains the reviewed Compose source formerly called RC; its previous `rotom-compose` URL redirects to this repository. The former checkout instructions and ChatGPT framework candidate remain retired from active HIS use and recoverable in Git history. See Validation Status for the migration record.

## Architecture

### Native Codex Architecture

```mermaid
flowchart LR
    accTitle: Native Codex direct HIS management connections
    accDescr: Rotom is the primary HIS environment and administers itself locally. Wartortle and Blastoise are secondary environments with independent direct SSH paths to Rotom, Gateway, NAS, PVE and Steam Deck. Rotom has direct SSH paths to Gateway, NAS, PVE and Steam Deck. Steam Deck paths are deferred and unprovisioned. No connection uses a proxy or jump host.
    B[Blastoise: secondary]
    W[Wartortle: secondary]
    R[Rotom: primary and local target]
    G[Gateway]
    N[NAS]
    P[PVE]
    D[Steam Deck: deferred]
    B -->|direct SSH| R
    W -->|direct SSH| R
    B -->|direct SSH| G
    B -->|direct SSH| N
    B -->|direct SSH| P
    B -. deferred direct SSH .-> D
    W -->|direct SSH| G
    W -->|direct SSH| N
    W -->|direct SSH| P
    W -. deferred direct SSH .-> D
    R -->|direct SSH| G
    R -->|direct SSH| N
    R -->|direct SSH| P
    R -. deferred direct SSH .-> D
```

Each physical machine appears once. Rotom administers itself locally without SSH. Wartortle and Blastoise connect independently to every target, including Rotom. No SSH proxies or jump hosts are used. The diagram shows the target topology; see [Access Permissions](#access-permissions) for dated verification and deferred paths.

### ChatGPT Diagnostic Architecture — Retired

The Rotom Remote Desktop Commander integration was retired on 2026-12-17. RS records that its service, device registration, and dedicated restricted SSH access were removed. This repository does not document an active ChatGPT diagnostic route to Rotom, Gateway, NAS or PVE. Do not use or reconstruct the retired interface without separate authorization. Any future ChatGPT connection needs its own current project authorization and independently verified access path; this README does not establish one. See the [RS retirement record](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/runbook/07-Users-and-Permissions.md#remote-desktop-commander-restricted-ssh-diagnostics).

[HIS](https://github.com/jaredwines/home-infrastructure-support) owns routine procedures for Rotom, Gateway, NAS, PVE, and Steam Deck. [RS](https://github.com/jaredwines/rotom-support) is deprecated; its PVE recovery material is unverified historical design input for future HIA work, not current recovery or rollback guidance. [HIA](https://github.com/jaredwines/home-infrastructure-automation) owns Ansible automation definitions. [HIC](https://github.com/jaredwines/home-infrastructure-compose) contains the reviewed Compose configuration formerly called RC; HIA supports a one-host information check for Gateway, NAS, and PVE, plus a merged stage-only HIC workflow that stages one exact mapped unit without installing files. Its full Compose deployment and recovery entries remain fail-closed. [Optimon](https://github.com/jaredwines/optimon) governs substantive planning; Linear coordinates tickets. The [AI Project Registry (APR)](https://github.com/jaredwines/ai-project-registry) may list public HIS for discovery only; discovery grants no authority or access.

## Installation

Install the [HIS skill](skills/his/SKILL.md) at user scope on each designated native Codex environment, using existing authorized GitHub access or an existing verified canonical checkout under the [source retrieval contract](project-system.md#source-authority-and-retrieval). Verify that the installed client supports the location before writing.

| Environment | User-level skill directory |
| --- | --- |
| Blastoise (native Windows) | `%USERPROFILE%\.agents\skills\his\` |
| Wartortle (macOS) | `~/.agents/skills/his/` |
| Rotom (native Linux, account `ai`) | `/home/ai/.agents/skills/his/` (verify actual supported location) |

On Rotom, install only as the existing `ai` account with its supported user-level skill location and authorized read access to public HIS sources. The existing RS deploy key is repository-scoped; do not reuse it for HIS or copy personal credentials. If required source access or the intended account is unavailable, stop and request a scoped handoff or separate authorization for least-privilege, repository-specific read access. Do not change privileges or existing Codex configuration to make installation succeed.

No local HIS Git checkout, global AGENTS.md change, ChatGPT Project or Project Source Framework is required. Native environments may use an existing verified canonical checkout at the applicable committed revision, with required GitHub freshness checks and the same authorization and stop boundaries. Ordinary skill installation does not create a checkout. ChatGPT continues to read the explicitly identified public repository through authorized access; APR is optional navigation and does not authorize work.

### Install, Update, and Verify

Use this combined operation on each intended computer in a local Codex session as the intended user:

> Install, update, and verify the Home Infrastructure Support (HIS) skill from https://github.com/jaredwines/home-infrastructure-support.
>
> Follow the authoritative repository README installation and verification guidance. Verify the actual execution environment, supported user-level skill location and authorized access to the public repository. Resolve the applicable authorized revision once. Compare the current installation with skills/his/SKILL.md at that revision. Install if absent, update if outdated, or leave unchanged if already correct.
>
> Verify exact raw installed content using Git blob hashes, source revision, installed path, ownership, skill discovery, canonical governing source accessibility and preservation of existing safeguards. Use the applicable checks in Installation Verification. Verify environment awareness, historical-source handling, HIA future-recovery routing, and HIS procedure routing for all five device targets, all five target selections and missing-source or missing-access handling using safe synthetic or authorized read-only scenarios. Verify local administration on Rotom (no SSH to itself), direct dedicated SSH selection for external targets on all three clients only after separately authorized provisioning and verification, and denial of unauthorized proxy or credential paths. Never attempt unprovisioned SSH connections to pass verification.
>
> Do not clone the HIS repository, create a ChatGPT Project or install the Project Source Framework. Use existing authorized GitHub access or an existing verified canonical checkout under the source retrieval contract, and local filesystem operations only. Do not use browser control, Computer Use or browser automation.
>
> Preserve unrelated skills, AGENTS.md, credentials, permissions, sandbox settings, existing local repositories and configuration. Inspect only applicable HIS discovery locations and active integrations; stop and report ambiguous duplicates, unexpected local modifications or conflicts instead of overwriting or deleting them. Do not provision SSH connections, modify infrastructure or initiate another planning cycle.
>
> I authorize this targeted HIS skill installation, update and verification only. Do not modify repositories, unrelated files or settings. Report actual changes (installed, updated or unchanged), installed path, source revision, authoritative and installed Git blob hashes, individual verification results, untested behavior and limitations.

Alternatively, manually install the exact authorized `skills/his/SKILL.md` into the supported directory with the same preflight and verification. Do not overwrite unknown existing content or create duplicate active installations. A successful combined operation does not require a redundant routine verification request.

### Installation Verification

Verify each environment independently. Check exact raw bytes (e.g., `git hash-object --no-filters` on the installed file, or equivalent Git blob hash calculation without a checkout), source revision, ownership, discovery and authorized retrieval of the complete project system, applicable HIS sources, and the PVE historical source archive with its non-operational warning. If the skill catalog predates installation, verify discovery in a fresh catalog; file presence does not establish activation. Test explicit invocation, relevant natural-language routing, unrelated requests, actual runtime detection, all five target selections, unavailable required sources, missing credentials, host verification and authorization stops. Use synthetic cases for unprovisioned access; no live connection is necessary to verify routing. Report actual observable results, not only self-reported compliance.

For independent verification without write authorization:

> Perform read-only verification of the installed Home Infrastructure Support (HIS) skill against https://github.com/jaredwines/home-infrastructure-support. Follow the current README verification guidance. Verify supported location, ownership, exact Git blob hash, applicable source revision, discovery, authorized canonical source access, historical PVE archive handling plus HIS device routing, environment awareness, connection-selection safeguards and absence of conflicting active HIS installations. Preserve existing configuration; distinguish verified checks from untested behavior. Do not modify repositories, files, accounts, SSH configuration, credentials, permissions, settings or infrastructure, use browser control, or initiate another planning cycle. Report individual verification results and limitations.

## Usage

### SSH Connections

These are the standard SSH commands for AI-assisted administration, not operational authority. Use only an independently provisioned, verified and authorized dedicated alias. Retain independent owner recovery under the owning project's procedures; never use it as an AI credential fallback.

| Target | Dedicated SSH alias | When to use | Authority |
| --- | --- | --- | --- |
| Rotom | `ssh ai-rotom` from Wartortle or Blastoise; local as `ai` on Rotom | Docker, services, application logs, server diagnostics and maintenance | HIS routine; archived history only |
| Gateway | `ssh ai-gateway` (remote login as `ai`) | Network connectivity, routing, DNS and targeted gateway troubleshooting | HIS routine; archived history only |
| NAS | `ssh ai-nas` (remote login as `ai`) | Storage, SMB, NFS, filesystem and mount diagnostics | HIS routine; archived history only |
| PVE | `ssh ai-pve` (remote login as `ai`) | Virtualization, VM diagnostics and host maintenance; Jared-executed restrictions apply | HIS routine; archived history only |
| Steam Deck | deferred codex-steamdeck alias | SteamOS, games, applications, storage and recovery | HIS device runbooks |

RS records that the four server accounts are now `ai`. Its 2026-12-24 account-rename evidence documents all eleven direct server paths through the `ai-*` aliases passing key-only login from Wartortle, Blastoise and Rotom, with remote sudo checks returning UID 0. Rotom administers itself locally. These checks are dated and do not guarantee present availability or persistence across appliance updates. All three `codex-steamdeck` paths remain deferred and unprovisioned; do not attempt them before separate authorization, provisioning and verification. HIS installation grants no credentials or permissions.

### How to select a connection

Identify the actual execution environment and target. For routine server work, load the current HIS project system and [server inventory](https://github.com/jaredwines/home-infrastructure-support/blob/main/devices/README.md). Treat the PVE recovery archive as unverified history and future HIA design input only; it is not current recovery or rollback guidance. For Steam Deck, load the HIS [device instructions](devices/steam-deck/AGENTS.md) and [runbook index](devices/steam-deck/runbooks/index.md). Follow the applicable procedure and approval requirements. Verify target identity, host-key trust, effective dedicated identity and authorized capability before connecting. If access or prerequisites are unavailable, stop affected work and give Jared manual guidance; never fall back to personal credentials.

Invoke `$his` or use a clear request such as “Use HIS to investigate my NAS”. Rotom is the preferred native environment for HIS maintenance and administers itself locally as `ai`. Wartortle and Blastoise remain independently usable for direct work; neither routes through Rotom. ChatGPT may consult authorized sources for guidance without assumed live SSH or diagnostic tools. Use [project-system.md](project-system.md) for governing selection and safety rules.

| Example request | Intended routing |
| --- | --- |
| Check Jellyfin logs | HIS; Rotom |
| Investigate network connectivity | HIS; Gateway or affected host |
| Diagnose NFS mount | HIS; Rotom and NAS as necessary |
| Check NAS storage usage | HIS; NAS |
| Investigate a VM | HIS; PVE, subject to Jared-executed restrictions |
| Troubleshoot a Steam Deck game | HIS; Steam Deck |
| Restart a Docker service | HIS; Rotom with applicable authorization |
| Plan an infrastructure upgrade | Optimon; inspect only necessary authorized sources |
| Update HIS device guidance / Update HIS history notes | HIS project system and authorized repository maintenance workflow |

### Access Permissions

| Target | Rotom Codex | Wartortle Codex | Blastoise Codex |
| --- | --- | --- | --- |
| Rotom | Local administration under HIS routine procedures | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified |
| Gateway | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified |
| NAS | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified |
| PVE | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified | Direct SSH and password-prompted sudo verified |
| Steam Deck | Deferred | Deferred | Deferred |

The eleven server SSH paths were verified under RS on 2026-12-14; this dated evidence does not guarantee present availability. The complete target design has fourteen direct SSH paths plus Rotom's local path. All three Steam Deck paths are deferred. Use the existing `ai` accounts on Rotom, Gateway, NAS and PVE, and the `deck` account on Steam Deck, with distinct keys per client and target, key-only SSH and strict host trust. Preserve password-prompted server sudo, the 120-minute global timestamp policy, HIS cleanup procedures, independent owner recovery and human-executed backup deletion. The archived PVE source does not provide current recovery guidance. Shared destination accounts can share sudo timestamps. Steam Deck sudo follows the device runbooks' explicit approval and temporary cleanup rules. Jared executes PVE administration where HIS requires it; preserve appliance restrictions and SteamOS safeguards. Never use personal credentials, agent forwarding or a proxy to bypass restrictions. A verified alias or this table does not grant authorization. [JAR-106](https://linear.app/jared-chatgpt/issue/JAR-106/secure-codex-management-of-home-infrastructure) covers the four server targets, not Steam Deck.

### Read-only onboarding

> Initialize and verify the Home Infrastructure Support (HIS) project using its authoritative public GitHub repository.
>
> Identify the actual execution environment and retrieve the applicable governing instructions. Use HIS procedures for Rotom, Gateway, NAS, PVE and Steam Deck. Treat RS recovery and rollback material as unverified history, not current guidance.
>
> Verify project identity, applicable source revisions, environment-specific capabilities, SSH connection-selection rules, credential isolation, authorization boundaries, project isolation and operational readiness. Distinguish deferred, proposed, unavailable and verified dedicated Codex connections. For Rotom verify the existing local account and native project, authorized source access, local administration routing and independently provisioned external access status. For all three clients stop on unverified or unauthorized access and use guidance or existing permitted monitoring only; onboarding never provisions access. Never fall back to personal credentials or bypass existing permissions.
>
> Preserve existing instructions, integrations, configuration, credentials and permissions. Perform read-only onboarding and verification; do not modify repositories, infrastructure, accounts, SSH configuration, permissions or settings. Use synthetic routing tests if access is not available. Report verified capabilities, limitations and readiness for authorized work.

### Maintenance

For HIS maintenance, follow the canonical project system and use authorized revision-aware repository operations. For authorized README work, use the current applicable [Universal README Template](https://github.com/jaredwines/universal-readme-template) and enforce its current blacklist; this is not a runtime dependency. The standalone architecture was adapted from the template at `f908dd256cb0404c5500bc2c9f6bf512b57a4f4e`. Refresh installed skill content only when an authorized update is needed. Preserve unrelated integrations and recoverable history.

For applicable authorized repository maintenance, consult the [Cross-Repository Impact Framework (CRIF)](https://github.com/jaredwines/cross-repository-impact-framework/blob/main/cross-repository-impact-workflow.md) for scoped, read-only change-impact assessment. Use the existing README and canonical project system as the public owning-source relationship evidence: Optimon → HIS (planning); HIS → HIS (routine server procedures); RS → HIS (unverified historical source; PVE recovery content is future HIA design input only); SS → HIS (accepted procedure transfer; SS repository archived as historical provenance); HIA → HIS (automation reference); RC → HIS (reviewed configuration reference); the AI Project Registry → HIS (optional discovery); Universal README Template and UCIT → HIS (eligible maintenance only); and CRIF → HIS (maintenance-time impact review). The owner accepted the HIS source boundary; the archived PVE recovery content remains unverified and non-operational. Assess effects on native skills and private client instructions only where the actual consumer, revision and relevant contract are verified. Only verified public HIS relationships may be listed in APR and CRIF. Keep private identities, relationships, findings and evidence within authorized private sources and audiences; never add private material to the public registry or CRIF inventory. These references are not runtime dependencies or execution authority. Follow the owning project's procedures, current independent eligibility policies and separate downstream authorization; no automatic propagation or additional planning cycle.

Keep unverified RS source material and its provenance under HIS `history/`; do not treat it as current recovery guidance or modify the deprecated RS repository. Use Optimon for substantive planning and respect ticket activation/authorization requirements. Do not modify independent projects merely to maintain HIS.

**Codex Integration Management**

Before applying or adopting the Universal Codex Integration Template, retrieve its complete current authoritative blacklist and verify the actual target repository's stable identity. Stop affected template work if excluded or unverified.

Use https://github.com/jaredwines/universal-codex-integration-template for applicable Codex integration creation, improvement and maintenance. Retrieve codex-integration-template.md at its applicable authorized revision and follow its adaptation, preservation and verification requirements. Respect project-specific authority, permissions and safeguards.

Retain existing integrations when no meaningful improvement is justified. Adoption does not independently authorize modifications or introduce a runtime dependency. Retrieve the template only for applicable integration work, not ordinary skill execution.

### Troubleshooting and Rollback

If discovery fails, check the supported user-level skill path, client version and fresh skill catalog. If the required source is unavailable, stop the affected work; recover authorized access or request the complete raw source at an identified revision. Never change credentials, permissions, sandbox settings or network controls to make a test pass. Preserve working instructions on failure. If separately authorized, restore the exact previous skill revision from reachable Git history, or remove only a newly installed HIS skill from discovery. Preserve unrelated content. Do not reset or delete local repositories. Reintroducing the framework would be a separate authorized operation subject to current policy.

## Validation Status

**Historical server paths, verified 2026-12-14; superseded by the account rename below:** Owner-supplied native reports and RS evidence recorded key-only login and applicable sudo checks for four direct server connections each from Wartortle and Blastoise and three from Rotom, using the then-current `codex-*` aliases. Rotom administered itself locally. The three HIS installations reported matching skill blob `caace9d8ab7288e730ebb67bebe201d309d4cdda`, discovery and read-only routing. The client reports and recovery checks were not independently rerun in that repository maintenance session. Rotom's authorized GitHub integration retrieved then-private HIS sources; its RS deploy key remains separate. Current account and SSH details belong to the [RS identity and access guidance](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/runbook/07-Users-and-Permissions.md).

**Four-host account rename, recorded by RS on 2026-12-24:** Rotom, Gateway, NAS and PVE now use account `ai`; their existing IDs, homes, shells, groups, authorized-key bytes and sudo access were preserved. RS records key-only login through `ai-*` aliases from Wartortle, Blastoise and Rotom and successful remote sudo checks. Wartortle and Blastoise use four direct server aliases each; Rotom uses three outbound aliases and administers itself locally as `ai`. RS retains dated host-specific rollback copies and records the current client-key and recovery-copy state. This repository update does not install the new HIS skill or update active ChatGPT settings.

**Recovery and history:** The prior client SSH configurations were reported byte-matched to their recovery entries after alias migration; Blastoise's final 1,796-byte configuration had SHA-256 `78025A14AE0F6215C4F391C2D17173EBA84182C8760FE935A957102303A523CE`. Blastoise's initial blocked recovery write was rolled back before its later successful client-local update. The retired `AGENTS.md`, `project-custom-instructions.txt` and `project-source-workflow.md` remain recoverable in [pre-migration history](https://github.com/jaredwines/home-infrastructure-support/commit/90a9f1fb709138df36ec6333d4a070c7a2905926), [original baseline](https://github.com/jaredwines/home-infrastructure-support/commit/a52b90b35b78bd15ca484ce3b4f4dc9dbdc86972) and [pre-cleanup revision](https://github.com/jaredwines/home-infrastructure-support/commit/38d05e810ce0f4a55b0c9351dff4b311f5b08407). Jared confirmed there was no active HIS ChatGPT framework configuration or local HIS checkout dependency on the two original clients; external settings were not independently inspected during repository cleanup. [SS's instruction change](https://github.com/jaredwines/steamdeck-support/commit/906b9e5af9d7722543cdd24a0d5a58293fbb0f6a) and HIS history retain the phase-specific record.

**Open verification limits:** All `codex-steamdeck` connections remain unprovisioned and unverified. Gateway/NAS reboot or firmware-update SSH persistence remains unverified. Jared reported formatting the 128 GB PVE recovery USB on 2026-12-27. Rotom has no recovery USB attached as checked on 2026-12-30, so its current contents are unverified and the 2026-12-24 bundle verification is historical. That media status is dated evidence only; no current recovery readiness is claimed. A recovery on fresh replacement hardware remains untested. The former PVE USB recovery text is preserved as unverified historical input under [history/pve-recovery-source](history/pve-recovery-source/README.md); it is not current operating guidance. A noninteractive Blastoise PowerShell completion check did not offer SSH host aliases; no completion customization was installed. These are dated limits, not permission to change infrastructure. HIS owns current Steam Deck procedures; SS remains archived historical provenance. The transfer did not connect to or verify the Deck. Repository publication does not establish skill installation or activation on any client.

<!--
AI ONBOARDING — AI ASSISTANTS ONLY
For explicit onboarding/verification, identify the public HIS repository, branch and revision. Retrieve the complete project-system.md via authorized access and, for native Codex, verify skills/his/SKILL.md and the user-level installed integration. ChatGPT has reference access only, not a dedicated integration. Retrieve applicable HIS procedures and clearly labeled history sources, verify actual environment, authority, access status and safeguards, including Rotom's local administration and all three environments' direct SSH selection only for separately authorized, independently verified connections; stop affected work when access or effective instructions are unresolved. Follow the visible read-only onboarding prompt; report actual evidence, unverified capabilities and blockers. No reading, discovery or onboarding request grants write access or authorizes SSH provisioning.
-->

<!--
AI MAINTENANCE — AI ASSISTANTS ONLY
For authorized HIS maintenance, retrieve only the applicable project-system.md, raw README, affected files and relevant history. Preserve unique content, verified revisions, restoration evidence, existing settings and sources, safeguards and approved public visibility; protect unrelated private material. Follow Optimon when applicable and the template's current blacklist and applicable content for README work. Retain the existing README unchanged when no meaningful improvement is justified; do not introduce mandatory audit or planning cycles. Reconcile affected links and heading anchors. For presentation-affecting changes verify narrow and desktop rendering and light/dark themes via authorized non-browser means where supported; disclose unverified rendering. Do not modify unrelated projects, expand permissions or claim activation from a repository commit. Verify complete saved content, references, affected behavior and presentation where possible; distinguish unrun checks. Keep HIS procedures, unverified historical source, and HIA automation in their respective repositories. List HIS in the public registry only under its verified public inclusion and authorized maintenance criteria.
-->
