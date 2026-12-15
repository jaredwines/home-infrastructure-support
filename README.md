# Home Infrastructure Support (HIS)

Home Infrastructure Support is a private, centralized AI-assisted administration, management and support project for home infrastructure and Steam Deck through a standalone user-level Codex skill on Blastoise (Windows), Wartortle (macOS) and Rotom (Linux, existing `codex` account). HIS coordinates planning, diagnostics, maintenance, upgrades, security, monitoring and recovery while Rotom Support (RS) and Steam Deck Support (SS) retain their independent operational authority. Rotom's existing Codex project is preserved. All three are designated administrative environments in the approved target design; HIS itself grants no access or privileges.

**AI onboarding and maintenance:** Provide the private repository URL through authorized access and request an applicable operation, such as “Install, update and verify HIS” or “Initialize HIS”. Retrieve the complete raw Markdown of this README, including its AI ONBOARDING and AI MAINTENANCE comments, at the applicable verified revision. Retrieve the relevant canonical sources, respect governing instructions and permissions, and disclose unavailable access. Reading this document does not authorize execution. HTML comments are not private storage. If raw retrieval is unavailable, use existing authorized access or request the complete applicable source from the owner.

## Repository Structure

| Source | Responsibility |
| --- | --- |
| [README.md](README.md) | Human-readable overview, installation, SSH guidance, onboarding and validation |
| [project-system.md](project-system.md) | HIS behavior, environment detection, authority routing, connection selection and safeguards |
| [skills/his/SKILL.md](skills/his/SKILL.md) | Minimal standalone user-level Codex skill |

No operational runbooks, credentials, SSH configuration, synchronization service or custom connection script are maintained here. These three files form the standalone HIS architecture. The former checkout instructions and ChatGPT framework candidate have been retired from the active repository; their previous versions remain recoverable in Git history. See Validation Status for the migration record.

## Architecture

```mermaid
flowchart TD
    accTitle: Unified HIS management and infrastructure architecture
    accDescr: Target design, not verified access. Blastoise, Wartortle and Rotom share HIS. Rotom appears once as both a management environment and local infrastructure target. All three independently connect directly to Gateway, NAS, PVE and Steam Deck; the SSH grouping is not a proxy. Blastoise and Wartortle also connect directly to Rotom.
    H[Private HIS repository: shared skill and project system]
    H -. authorized reference only .-> C[ChatGPT]
    H --> B[Blastoise: Windows / HIS]
    H --> W[Wartortle: macOS / HIS]
    H --> R[Rotom: Linux / codex / HIS and local infrastructure]
    B -->|SSH| R
    W -->|SSH| R
    B --> X[Direct SSH from each client: logical grouping only]
    W --> X
    R --> X
    X --> G[Gateway: codex]
    X --> N[NAS: codex]
    X --> P[PVE: codex]
    X --> D[Steam Deck: deck]
```

Each physical machine appears once. Rotom manages itself locally; Blastoise and Wartortle connect to Rotom directly. All three independently connect to the other four targets, not through an administrative proxy. The diagram depicts the approved target design; see Access Permissions for actual provisioning status. RS governs the four server targets and SS governs Steam Deck.

HIS governs AI behavior, not operational procedures or privileges. [RS](https://support.rotom.casa) owns server infrastructure guidance; [SS](https://github.com/jaredwines/steamdeck-support) owns SteamOS guidance. [RC](https://github.com/jaredwines/rotom-compose) owns reviewed deployment configuration. Optimon governs substantive planning; Linear coordinates tasks. The public AI Project Registry is discovery only: HIS remains private and must not be added to it. Neither RS nor SS receives a framework or template installation.

## Installation

Install the [HIS skill](skills/his/SKILL.md) at user scope on each designated native Codex environment, using existing authorized GitHub access. Verify that the installed client supports the location before writing.

| Environment | User-level skill directory |
| --- | --- |
| Blastoise (native Windows) | `%USERPROFILE%\.agents\skills\his\` |
| Wartortle (macOS) | `~/.agents/skills/his/` |
| Rotom (native Linux, `codex`) | `/home/codex/.agents/skills/his/` (verify actual supported location) |

On Rotom, install only as the existing `codex` account with its supported user-level skill location and existing authorized read access to private HIS sources. The existing RS deploy key is repository-scoped; do not reuse it for HIS or copy personal credentials. If private source access or the intended account is unavailable, stop and request a scoped handoff or separate authorization for least-privilege, repository-specific read access. Do not change privileges or existing Codex configuration to make installation succeed.

No local HIS Git checkout, global AGENTS.md change, ChatGPT Project or Project Source Framework is required. ChatGPT may read the explicitly identified private repository through authorized access; the public AI Project Registry is navigation only and must not list HIS.

### Install, Update, and Verify

Use this combined operation on each intended computer in a local Codex session as the intended user:

> Install, update, and verify the Home Infrastructure Support (HIS) skill from https://github.com/jaredwines/home-infrastructure-support.
>
> Follow the authoritative repository README installation and verification guidance. Verify the actual execution environment, supported user-level skill location and existing authorized access to the private repository. Resolve the applicable authorized revision once. Compare the current installation with skills/his/SKILL.md at that revision. Install if absent, update if outdated, or leave unchanged if already correct.
>
> Verify exact raw installed content using Git blob hashes, source revision, installed path, ownership, skill discovery, canonical governing source accessibility and preservation of existing safeguards. Use the applicable checks in Installation Verification. Verify environment awareness, RS and SS authority routing, all five target selections and missing-source or missing-access handling using safe synthetic or authorized read-only scenarios. Verify local administration on Rotom (no SSH to itself), direct dedicated SSH selection for external targets on all three clients only after separately authorized provisioning and verification, and denial of unauthorized proxy or credential paths. Never attempt unprovisioned SSH connections to pass verification.
>
> Do not clone the HIS repository, create a ChatGPT Project or install the Project Source Framework. Use existing authorized GitHub access and local filesystem operations only. Do not use browser control, Computer Use or browser automation.
>
> Preserve unrelated skills, AGENTS.md, credentials, permissions, sandbox settings, existing local repositories and configuration. Inspect only applicable HIS discovery locations and active integrations; stop and report ambiguous duplicates, unexpected local modifications or conflicts instead of overwriting or deleting them. Do not provision SSH connections, modify infrastructure or initiate another planning cycle.
>
> I authorize this targeted HIS skill installation, update and verification only. Do not modify repositories, unrelated files or settings. Report actual changes (installed, updated or unchanged), installed path, source revision, authoritative and installed Git blob hashes, individual verification results, untested behavior and limitations.

Alternatively, manually install the exact authorized `skills/his/SKILL.md` into the supported directory with the same preflight and verification. Do not overwrite unknown existing content or create duplicate active installations. A successful combined operation does not require a redundant routine verification request.

### Installation Verification

Verify each environment independently. Check exact raw bytes (e.g., `git hash-object --no-filters` on the installed file, or equivalent Git blob hash calculation without a checkout), source revision, ownership, discovery and authorized retrieval of the complete project system and applicable RS/SS sources. If the skill catalog predates installation, verify discovery in a fresh catalog; file presence does not establish activation. Test explicit invocation, relevant natural-language routing, unrelated requests, actual runtime detection, all five target selections, unavailable required sources, missing credentials, host verification and authorization stops. Use synthetic cases for unprovisioned access; no live connection is necessary to verify routing. Report actual observable results, not only self-reported compliance.

For independent verification without write authorization:

> Perform read-only verification of the installed Home Infrastructure Support (HIS) skill against https://github.com/jaredwines/home-infrastructure-support. Follow the current README verification guidance. Verify supported location, ownership, exact Git blob hash, applicable source revision, discovery, authorized canonical source access, RS/SS routing, environment awareness, connection-selection safeguards and absence of conflicting active HIS installations. Preserve existing configuration; distinguish verified checks from untested behavior. Do not modify repositories, files, accounts, SSH configuration, credentials, permissions, settings or infrastructure, use browser control, or initiate another planning cycle. Report individual verification results and limitations.

## Usage

### SSH Connections

These are the standard SSH commands for AI-assisted administration, not operational authority. Use only an independently provisioned, verified and authorized dedicated alias. Retain independent owner recovery under the owning project's procedures; never use it as an AI credential fallback.

| Target | Dedicated Codex alias | When to use | Authority |
| --- | --- | --- | --- |
| Rotom | `ssh codex-rotom` | Docker, services, application logs, server diagnostics and maintenance | RS |
| Gateway | `ssh codex-gateway` | Network connectivity, routing, DNS and targeted gateway troubleshooting | RS |
| NAS | `ssh codex-nas` | Storage, SMB, NFS, filesystem and mount diagnostics | RS |
| PVE | `ssh codex-pve` | Virtualization, VM diagnostics and host maintenance; Jared-executed restrictions apply | RS |
| Steam Deck | `ssh codex-steamdeck` (deferred; not provisioned) | SteamOS, games, applications, storage and recovery | SS |

The four server paths from each of Wartortle and Blastoise and the three direct paths from Rotom were provisioned and verified on 2026-12-14 using the former alias names. Wartortle, Blastoise, and Rotom now use the `codex-*` aliases with their existing dedicated keys and destinations. Blastoise completed its client-local rename and personal recovery synchronization after the earlier blocked attempt. All three Steam Deck connections are explicitly deferred, unprovisioned and unverified; do not attempt the alias until separately authorized and provisioned. HIS installation grants no credentials or permissions.

### How to select a connection

Identify the actual execution environment and target. For server infrastructure, load the RS agent instructions and [runbook index](https://github.com/jaredwines/rotom-support/blob/main/runbook/01-Rotom-Server-Inventory.md); for Steam Deck, load SS agent instructions and [runbook index](https://github.com/jaredwines/steamdeck-support/blob/main/runbooks/index.md). Follow the applicable procedure and approval requirements. Verify target identity, host-key trust, effective dedicated identity and authorized capability before connecting. If access or prerequisites are unavailable, stop affected work and give Jared manual guidance; never fall back to personal credentials.

Invoke `$his` in a supported Codex client or use a clear natural-language request such as “Use HIS to investigate my NAS”. ChatGPT may read authorized sources for guidance without a dedicated project or assumed live SSH. All three native Codex clients use independently provisioned and verified dedicated aliases when available. Rotom uses its existing `codex` account for local administration under RS (no SSH to itself). Its separately authorized direct `codex-gateway`, `codex-nas`, and `codex-pve` paths were verified after the alias rename under RS; Steam Deck access remains unprovisioned. For an unprovisioned destination, retain existing permitted monitoring and guidance only. Never use Rotom as an unauthorized administrative proxy. See [project-system.md](project-system.md) for governing selection and safety rules.

| Example request | Intended routing |
| --- | --- |
| Check Jellyfin logs | RS; Rotom |
| Investigate network connectivity | RS; Gateway or affected host |
| Diagnose NFS mount | RS; Rotom and NAS as necessary |
| Check NAS storage usage | RS; NAS |
| Investigate a VM | RS; PVE, subject to Jared-executed restrictions |
| Troubleshoot a Steam Deck game | SS; Steam Deck |
| Restart a Docker service | RS; Rotom with applicable authorization |
| Plan an infrastructure upgrade | Optimon; inspect only necessary authorized sources |
| Update the RS / Update the SS | Owning project's canonical maintenance procedure |

### Access Permissions

| Target | Blastoise Codex | Wartortle Codex | Rotom Codex |
| --- | --- | --- | --- |
| Rotom | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified | Existing local admin under RS |
| Gateway | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified |
| NAS | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified |
| PVE | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified | Dedicated SSH and password-prompted sudo verified |
| Steam Deck | Deferred | Deferred | Deferred |

The eight Blastoise and Wartortle server connections and Rotom's three direct server connections were verified on 2026-12-14 under RS; all three Steam Deck connections are deferred. The target is 14 direct SSH connections plus Rotom's local administration path. This table grants no access or authorization. Reuse existing destination `codex` accounts on server targets and the native `deck` account under SS; use distinct Ed25519 keys per client and destination, existing key-only SSH and strict host trust, and no personal credential fallback. Preserve password-prompted server sudo and the existing 120-minute global timestamp policy; an authenticated sudo timestamp may be shared across sessions on the same destination account. Clear authorization after work under RS. Steam Deck sudo requires explicit approval and SS's own temporary authorization and cleanup; do not copy server sudo policy. Existing Jared-executed PVE administration, appliance-console restrictions, SteamOS read-only protection, normal Gaming Mode, independent recovery and human-executed backup deletion remain mandatory. Rotom's outgoing keys increase lateral-access risk; the owner accepted this design trade-off for the approved target architecture, not blanket operational authorization. Never use indirect access, agent forwarding or personal recovery credentials to bypass restrictions. Do not activate any new connection until separately authorized, provisioned and verified and effective instruction conflicts reconciled. [JAR-106](https://linear.app/jared-chatgpt/issue/JAR-106/secure-codex-management-of-home-infrastructure) covers the four server targets; each planned Steam Deck connection requires separate scoped implementation authorization.

### Read-only onboarding

> Initialize and verify the Home Infrastructure Support (HIS) project using its authoritative private GitHub repository.
>
> Identify the actual execution environment and retrieve the applicable governing instructions. Use RS for Rotom, Gateway, NAS and PVE, and SS for Steam Deck.
>
> Verify project identity, applicable source revisions, environment-specific capabilities, SSH connection-selection rules, credential isolation, authorization boundaries, project isolation and operational readiness. Distinguish deferred, proposed, unavailable and verified dedicated Codex connections. For Rotom verify the existing local account and native project, authorized source access, local administration routing and independently provisioned external access status. For all three clients stop on unverified or unauthorized access and use guidance or existing permitted monitoring only; onboarding never provisions access. Never fall back to personal credentials or bypass existing permissions.
>
> Preserve existing instructions, integrations, configuration, credentials and permissions. Perform read-only onboarding and verification; do not modify repositories, infrastructure, accounts, SSH configuration, permissions or settings. Use synthetic routing tests if access is not available. Report verified capabilities, limitations and readiness for authorized work.

### Maintenance

For HIS maintenance, follow the canonical project system and use authorized revision-aware repository operations. For authorized README work, use the current applicable [Universal README Template](https://github.com/jaredwines/universal-readme-template) and enforce its current blacklist; this is not a runtime dependency. The standalone architecture was adapted from the template at `f908dd256cb0404c5500bc2c9f6bf512b57a4f4e`. Refresh installed skill content only when an authorized update is needed. Preserve unrelated integrations and recoverable history.

For RS and SS work follow their native governance, verification and publication procedures; do not commit directly to RS from ChatGPT in place of its prescribed handoff. Use Optimon for substantive planning and respect ticket activation/authorization requirements. Do not modify independent projects merely to maintain HIS.

**Codex Integration Management**

Before applying or adopting the Universal Codex Integration Template, retrieve its complete current authoritative blacklist and verify the actual target repository's stable identity. Stop affected template work if excluded or unverified.

Use https://github.com/jaredwines/universal-codex-integration-template for applicable Codex integration creation, improvement and maintenance. Retrieve codex-integration-template.md at its applicable authorized revision and follow its adaptation, preservation and verification requirements. Respect project-specific authority, permissions and safeguards.

Retain existing integrations when no meaningful improvement is justified. Adoption does not independently authorize modifications or introduce a runtime dependency. Retrieve the template only for applicable integration work, not ordinary skill execution.

### Troubleshooting and Rollback

If discovery fails, check the supported user-level skill path, client version and fresh skill catalog. If the private source is unavailable, stop the affected work; recover authorized access or request the complete raw source at an identified revision. Never change credentials, permissions, sandbox settings or network controls to make a test pass. Preserve working instructions on failure. If separately authorized, restore the exact previous skill revision from reachable Git history, or remove only a newly installed HIS skill from discovery. Preserve unrelated content. Do not reset or delete local repositories. Reintroducing the framework would be a separate authorized operation subject to current policy.

## Validation Status

On December 14, 2026, the authorized Universal SSH Alias Standardization Plan v2.1 changed the active dedicated server aliases on Wartortle, Blastoise, and Rotom to `codex-*` without changing keys or destinations. All eleven direct paths passed strict key-only login during the migration: four from each external client and three from Rotom. Corresponding `ssh -G` settings matched the saved baselines apart from alias names. Blastoise first rolled back when its personal recovery write was blocked; the later client-local rename and targeted update of the existing `SSH_CONFIG` entry completed. The decoded recovery entry matched Blastoise’s final 1,796-byte config exactly, with SHA-256 `78025A14AE0F6215C4F391C2D17173EBA84182C8760FE935A957102303A523CE`. Wartortle and Rotom recovery configs also matched their final files byte for byte. Fresh Wartortle, Rotom, and Blastoise AI routing checks selected the new aliases from published HIS and RS and preserved Rotom local administration and deferred Steam Deck stop behavior. A noninteractive Blastoise PowerShell completion check did not offer the SSH host aliases; no completion customization was installed. A later read-only Blastoise session encountered transient DNS and port 22 failures; a final strict key-only retry succeeded on all four new aliases as `codex`. Wartortle’s four and Rotom’s three paths also passed again, so all eleven server paths succeeded in the final connection check. Steam Deck remains documentation-only and unprovisioned. The dated implementation evidence below retains former alias names as history.

The owner approved the unified administrative target architecture (Phase 1), superseding the earlier read-only external design at repository-policy level only. At that stage, six new SSH connections remained planned; no SSH keys, accounts, permissions, sudo policies, infrastructure or client skills were changed in Phase 1. Existing effective access restrictions remained in force until separately authorized provisioning and verified reconciliation of applicable instructions. Repository publication alone does not establish native installation, private source access, activation or behavior. At Phase 1, Rotom installation and the two existing clients' refresh remained separate verification work. Earlier installation and connectivity evidence below is retained as dated evidence.

On December 14, 2026, Jared confirmed that the combined HIS installation, update and verification operation succeeded on both Blastoise and Wartortle with no unresolved failures. This is owner-reported client verification; individual installation reports, installed hashes and fresh-session test evidence were not independently inspected in the repository maintenance session. Repository publication and content checks alone do not prove client activation. Wartortle's four dedicated server SSH aliases and regular `codex` accounts were verified under RS on December 14, 2026. Blastoise's distinct SSH keys were added to those accounts; Jared's PowerShell 5.1 transcript confirmed key-only `codex` login and password-prompted, separate-session sudo on all four hosts. The Blastoise Codex handoff reports `ssh -G` validation and exact-byte Infisical recovery matches for eight key files and its updated SSH config. The server key files and continued Wartortle access were checked from the Mac; Blastoise client configuration and Infisical checks were reported by its Codex session, not independently inspected on the Mac. A newer scheduled backup and Gateway/NAS reboot or update persistence remain unverified. All three Steam Deck Codex connections remain planned; this repository update does not provision them. JAR-106 specifies the earlier AGENTS.md pattern for server access; the standalone alternative does not modify or close the ticket. Steam Deck access requires separate authorization.

The pre-migration repository revision `90a9f1fb709138df36ec6333d4a070c7a2905926`, original baseline `a52b90b35b78bd15ca484ce3b4f4dc9dbdc86972` and pre-cleanup revision `38d05e810ce0f4a55b0c9351dff4b311f5b08407` remain recoverable in Git history. Jared confirmed that no active HIS ChatGPT Project uses the Project Source Framework and neither designated computer depends on a local HIS checkout. Based on these confirmations and the authorized standalone alternative, the former `AGENTS.md`, `project-custom-instructions.txt` and `project-source-workflow.md` were retired by corrective commit, leaving the three-file architecture. This is an authorized alternative to one-to-one framework restoration, not a claim of independent inspection of external settings or local files. No ChatGPT settings, local repositories, original external sources, installed skills, Optimon or registry integrations were changed during repository cleanup. Use Installation Verification for applicable future client checks.

On December 14, 2026, a separately authorized Phase 2 provisioned Rotom's direct `gateway-codex`, `nas-codex`, and `pve-codex` connections under RS. Rotom's existing `codex` account uses distinct owner-only Ed25519 keys and strict host verification; Jared compared destination host fingerprints through Wartortle's verified sessions before Rotom trust entries were added. Each destination retained its existing authorized keys, account, password-prompted sudo policy, SSH restrictions and personal recovery path; Jared executed the PVE-side change. Direct key-only login, unrelated-key rejection, separate-session sudo as UID `0`, and `sudo -K` cleanup passed on all three. Gateway and NAS reboot or firmware-update persistence remains untested. This Phase 2 did not install or verify the Rotom HIS skill, provision Steam Deck access, or change RS/SS authority.


### Server implementation closeout — 2026-12-14

The owner closed the active server implementation of the unified administrative access plan v2.4; Steam Deck SSH provisioning and shell configuration remain intentionally deferred. The three native execution reports and subsequent Rotom closeout report record successful HIS installation or refresh, matching skill content, discovery, activation and read-only onboarding on Blastoise, Wartortle and Rotom. All three reported the same installed Git blob hash, `caace9d8ab7288e730ebb67bebe201d309d4cdda`, matching the authoritative skill at `bca4c516` and `6aaf2cc`. The reports record all eleven direct server SSH paths verified and Rotom local administration without self-SSH. These are owner-supplied native verification results, not new live checks by the repository maintenance session.

Rotom successfully retrieved the private governing sources through its existing authorized GitHub integration in a fresh native session. Its RS-scoped SSH Git credential does not authorize HIS; do not reuse it or add credentials merely for consistency. Rotom's initial synthetic Gateway routing error was resolved in subsequent verification, including the fresh-session closeout. The canonical Optimon methodology was accessible; a separate installed Optimon skill is not required for HIS routing. Continued governed work depends on authorized source access, actual runtime identity and applicable permissions.

Phase 4 standardized active AI SSH instructions in HIS (`6aaf2cc`) and [SS](https://github.com/jaredwines/steamdeck-support/commit/906b9e5af9d7722543cdd24a0d5a58293fbb0f6a). The owner reports the remaining applicable repositories were inspected without requiring edits and local instructions were updated on all three management environments. Fresh-session routing and stop behavior passed on all three. Blastoise's fresh-session independent file reread was unavailable because its local command runtime was unavailable; earlier file and hash checks and subsequent behavioral checks passed. Personal accounts, credentials, manual recovery and historical records were preserved.

RS owns the [verified server shell state and safeguards](https://github.com/jaredwines/rotom-support/blob/96909f5b4593a694818507698c4914d345728d8b/runbook/07-Users-and-Permissions.md#codex-interactive-shell-configuration). Rotom and PVE use Zsh with user-scoped Oh My Zsh; the owner accepted retaining Bash on Gateway and NAS rather than pursuing unsupported appliance package or firmware changes. The PVE shell-work exception was task-specific; standing Jared-executed PVE administration remains in force. Post-shell-change independent inbound Rotom SSH, reboot persistence, fresh password-prompted sudo authorization and personal recovery were not all retested; Gateway/NAS firmware-update SSH persistence and the newer scheduled backup verification remain unestablished. These limitations are not new implementation requirements or claims of failed access. Preserve the owning projects' verification and recovery procedures for future work. All three `steamdeck-codex` connections remain unprovisioned and unverified; no Deck shell changes were performed. No additional client installation or infrastructure changes are implied by this documentation closeout.

<!--
AI ONBOARDING — AI ASSISTANTS ONLY
For explicit onboarding/verification, identify the private HIS repository, branch and revision. Retrieve the complete project-system.md via authorized access and, for native Codex, verify skills/his/SKILL.md and the user-level installed integration. ChatGPT has reference access only, not a dedicated integration. Retrieve applicable RS or SS sources, verify actual environment, authority, access status and safeguards, including Rotom's local administration and all three environments' direct SSH selection only for separately authorized, independently verified connections; stop affected work when access or effective instructions are unresolved. Follow the visible read-only onboarding prompt; report actual evidence, unverified capabilities and blockers. No reading, discovery or onboarding request grants write access or authorizes SSH provisioning.
-->

<!--
AI MAINTENANCE — AI ASSISTANTS ONLY
For authorized HIS maintenance, retrieve only the applicable project-system.md, raw README, affected files and relevant history. Preserve unique content, verified revisions, restoration evidence, existing settings and sources, safeguards and private visibility. Follow Optimon when applicable and the template's current blacklist and applicable content for README work. Retain the existing README unchanged when no meaningful improvement is justified; do not introduce mandatory audit or planning cycles. Reconcile affected links and heading anchors. For presentation-affecting changes verify narrow and desktop rendering and light/dark themes via authorized non-browser means where supported; disclose unverified rendering. Do not modify unrelated projects, expand permissions or claim activation from a repository commit. Verify complete saved content, references, affected behavior and presentation where possible; distinguish unrun checks. Keep RS/SS procedures in their owning projects and do not add HIS to the public registry.
-->
