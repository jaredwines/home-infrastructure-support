# Home Infrastructure Support (HIS)

Home Infrastructure Support is a private, centralized AI-assisted administration, management and support project for home infrastructure and Steam Deck across ChatGPT and native Codex on Blastoise (Windows) and Wartortle (macOS). HIS coordinates planning, diagnostics, maintenance, upgrades, security, monitoring and recovery while Rotom Support (RS) and Steam Deck Support (SS) retain their independent operational authority. The separate remote Rotom Codex project is not part of HIS installation.

**AI onboarding and maintenance:** Use the raw README and its applicable AI ONBOARDING and AI MAINTENANCE comments for navigation during explicit onboarding or maintenance. Follow the governing instructions; reading this document does not authorize execution. HTML comments are not private storage.

## Repository Structure

| Source | Responsibility |
| --- | --- |
| [README.md](README.md) | Human-readable overview, installation, SSH guidance, onboarding and validation |
| [AGENTS.md](AGENTS.md) | Shared native Codex entry point |
| [project-system.md](project-system.md) | HIS behavior, environment detection, authority routing, connection selection and safeguards |
| [project-custom-instructions.txt](project-custom-instructions.txt) | ChatGPT project bootstrap |
| [project-source-workflow.md](project-source-workflow.md) | Installed Project Source Framework candidate for ChatGPT source operations |

No operational runbooks, credentials, SSH configuration, synchronization service or custom connection script are maintained here.

## Architecture

```mermaid
flowchart TD
    accTitle: HIS project architecture
    accDescr: Jared oversees HIS across ChatGPT and two native Codex environments. RS governs four server infrastructure targets and SS governs Steam Deck. Remote Rotom Codex remains independent.
    J[Jared: oversight] --> H[Private HIS repository]
    H --> C[ChatGPT: source framework]
    H --> B[Blastoise: native Codex]
    H --> W[Wartortle: native Codex]
    C --> R[RS: server authority]
    B --> R
    W --> R
    C --> S[SS: Steam Deck authority]
    B --> S
    W --> S
    R --> T[Rotom / Gateway / NAS / PVE]
    S --> D[Steam Deck]
    X[Independent remote Rotom Codex] -. existing restricted role .-> R
```

HIS governs AI behavior, not operational procedures or privileges. [RS](https://support.rotom.casa) owns server infrastructure guidance; [SS](https://github.com/jaredwines/steamdeck-support) owns SteamOS guidance. [RC](https://github.com/jaredwines/rotom-compose) owns reviewed deployment configuration. Optimon governs substantive planning; Linear coordinates tasks. The public AI Project Registry is discovery only: HIS remains private and must not be added to it. Neither RS nor SS receives a framework or template installation.

## Installation

### ChatGPT

Use the designated private Home Infrastructure Support project and authorized GitHub access. The repository includes the Project Source Framework 1.0.0 candidate, pinned to the revision recorded in its [workflow](project-source-workflow.md). Independent release validation is outstanding.

Before changing active project settings, inspect and preserve the original instructions, sources (inventory and complete content), settings and authorization scope or confirm their absence. The initial repository baseline is recorded in Git; external client state was not inspected during repository preparation. If additional restoration evidence is needed, complete it and reconcile the installation metadata through the framework before activation. Keep original sources until replacement operation is verified and removal explicitly authorized.

Apply the complete [project-custom-instructions.txt](project-custom-instructions.txt) to the intended project's Project Custom Instructions using authorized non-browser capabilities or manually. Verify in a fresh conversation; repository publication alone does not activate settings. Do not use browser control or automation for setup or recovery.

### Native Codex (Blastoise and Wartortle)

On each intended computer, inspect existing HIS project locations, configuration and effective user-level instructions. Preserve existing local work and use an existing authorized checkout if present; otherwise clone the private repository into a user-selected project folder using existing authorized GitHub access:

```shell
git clone https://github.com/jaredwines/home-infrastructure-support.git
```

Open that checkout as the HIS project in Codex. Verify the repository identity, branch, local state and revision; load identical [AGENTS.md](AGENTS.md) and the shared [project-system.md](project-system.md). Do not overwrite unrelated instructions, change GitHub/SSH credentials or install a second framework in Codex. Use the onboarding prompt below on each machine in a fresh session. Any existing checkout should be updated only after verifying its state; do not force/reset or discard local work.

## Usage

### SSH Connections

These aliases are a convenience reference, not operational authority. Jared runs personal aliases for manual administration. Codex uses only its future dedicated alias after separate authorized provisioning and verification.

| Target | Jared — personal | Codex — planned | When to use | Authority |
| --- | --- | --- | --- | --- |
| Rotom | `ssh rotom` | `ssh rotom-codex` | Docker, services, application logs, server diagnostics and maintenance | RS |
| Gateway | `ssh gateway` | `ssh gateway-codex` | Network connectivity, routing, DNS and targeted gateway troubleshooting | RS |
| NAS | `ssh nas` | `ssh nas-codex` | Storage, SMB, NFS, filesystem and mount diagnostics | RS |
| PVE | `ssh pve` | `ssh pve-codex` | Virtualization, VM diagnostics and host maintenance; Jared-executed restrictions apply | RS |
| Steam Deck | `ssh steamdeck` | `ssh steamdeck-codex` | SteamOS, games, applications, storage and recovery | SS |

Personal aliases are documented existing or intended owner connections, subject to actual availability. All five Codex aliases are future references, not configured or verified by this setup. No new credentials or permissions are granted.

### How to select a connection

Identify the actual execution environment and target. For server infrastructure, load the RS agent instructions and [runbook index](https://github.com/jaredwines/rotom-support/blob/main/runbook/01-Rotom-Server-Inventory.md); for Steam Deck, load SS agent instructions and [runbook index](https://github.com/jaredwines/steamdeck-support/blob/main/runbooks/index.md). Follow the applicable procedure and approval requirements. Verify target identity, host-key trust, effective dedicated identity and authorized capability before connecting. If access or prerequisites are unavailable, stop affected work and give Jared manual guidance; never fall back to personal credentials.

ChatGPT provides planning and guidance without assumed live SSH. Native Codex on Blastoise or Wartortle uses verified dedicated aliases when available. Remote Rotom remains independent: local administration and restricted external monitoring, no new Steam Deck access or administrative proxy. See [project-system.md](project-system.md) for governing selection and safety rules.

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

| Target | Jared | Blastoise Codex (future) | Wartortle Codex (future) | Remote Rotom Codex (intended) |
| --- | --- | --- | --- | --- |
| Rotom | Personal admin | Admin capable | Admin capable | Local admin |
| Gateway | Personal admin | Admin capable | Admin capable | Read-only |
| NAS | Personal admin | Admin capable | Admin capable | Read-only |
| PVE | Personal admin | Admin capable | Admin capable | Read-only |
| Steam Deck | Personal access | Controlled support | Controlled support | No new access |

This is a proposed access model, not verified permissions. Existing RS and SS rules prevail, including Jared-executed PVE administration, appliance-console restrictions, explicit approval for Steam Deck sudo, preservation of SteamOS read-only protection and normal Gaming Mode. Use separate credentials per management environment, preserve independent recovery and backups, require human-executed backup deletion, and prevent indirect external administrative access from Rotom. No personal credential fallback or privilege expansion. [JAR-106](https://linear.app/jared-chatgpt/issue/JAR-106/secure-codex-management-of-home-infrastructure) covers the four server targets; future Steam Deck Codex access requires separate implementation authorization.

### Read-only onboarding

> Initialize and verify the Home Infrastructure Support (HIS) project using its authoritative private GitHub repository.
>
> Identify the actual execution environment and retrieve the applicable governing instructions. Use RS for Rotom, Gateway, NAS and PVE, and SS for Steam Deck.
>
> Verify project identity, applicable source revisions, environment-specific capabilities, SSH connection-selection rules, credential isolation, authorization boundaries, project isolation and operational readiness. Distinguish documented personal connections from proposed, unavailable or verified Codex connections. Never fall back to personal credentials or bypass existing permissions.
>
> Preserve existing instructions, integrations, configuration, credentials and permissions. Perform read-only onboarding and verification; do not modify repositories, infrastructure, accounts, SSH configuration, permissions or settings. Use synthetic routing tests if access is not available. Report verified capabilities, limitations and readiness for authorized work.

### Maintenance

For HIS maintenance, follow the project system and applicable source workflow; preserve existing project state and use verified revision-aware operations. For framework maintenance, use the installed [workflow](project-source-workflow.md) and applicable current upstream policy; for authorized README work, use the [Universal README Template](https://github.com/jaredwines/universal-readme-template) at the applicable pinned revision and enforce its current blacklist. No template copy or upstream runtime dependency is required.

For RS and SS work follow their native governance, verification and publication procedures; do not commit directly to RS from ChatGPT in place of its prescribed handoff. Use Optimon for substantive planning and respect ticket activation/authorization requirements. Do not modify independent projects merely to maintain HIS.

## Validation Status

Repository configuration is prepared for verification; publication and source-content checks are distinct from live client activation. No ChatGPT setting, Blastoise or Wartortle checkout or native Codex session, infrastructure account, SSH configuration, credential, permission or device change has been verified by this repository content. The framework is a candidate; independent behavioral validation is outstanding. Future Codex SSH provisioning is deferred. JAR-106 remains a separate implementation ticket.

Verify both blacklist policies at applicable installation operations, the repository identity/privacy, complete published content and restoration evidence, active ChatGPT instructions, identical native Codex instructions, fresh-session source routing/refresh, environment detection, isolation and missing-source/missing-access stop behavior. Test all five target selections using synthetic or authorized read-only evidence; never use personal credentials to pass a test. Report actual outcomes and outstanding checks separately. Preserve existing Optimon and registry integrations.

<!--
AI ONBOARDING — AI ASSISTANTS ONLY
For explicit onboarding/verification, identify the private HIS repository, branch and revision. Follow the active platform entry point and project-system.md; in ChatGPT use the installed source workflow, in native Codex use AGENTS.md and local Git. Retrieve the appropriate RS or SS governing sources and verify the actual environment, authority, access status and safeguards. Use the visible read-only onboarding prompt; report actual evidence, unverified capabilities and blockers. No reading, discovery or onboarding request grants write access or authorizes SSH provisioning.
-->

<!--
AI MAINTENANCE — AI ASSISTANTS ONLY
For authorized HIS maintenance, retrieve the applicable project-system.md, raw README, current affected files and source workflow as appropriate. Preserve unique project content, verified revisions, restoration evidence, original settings and sources, existing safeguards and private visibility. Follow Optimon when applicable, the framework's current policy for installation-related operations and the template's current blacklist and applicable pinned content for README work. Use authorized non-browser methods; do not modify unrelated projects, expand permissions or claim activation from a repository commit. Verify complete saved content, references, affected behavior and presentation where possible; distinguish unrun checks. Keep RS/SS procedures in their owning projects and do not add HIS to the public registry.
-->
