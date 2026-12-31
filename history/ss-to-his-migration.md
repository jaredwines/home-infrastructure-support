# SS-to-HIS File Inventory and Destination Map

**Status:** Implemented and owner-accepted in HIS PR #31. HIS owns current Steam Deck procedures. The SS source repository remains public as historical provenance pending its GitHub archive action.

**Source:** [Steam Deck Support](https://github.com/jaredwines/steamdeck-support), repository ID `1435062198`, `main` at `cd54509c749413fa09d0ab5348e40ea3a6d90f23`.

**Destination baseline:** HIS `main` at `ae88643f83103b85e585c71dd55df445563304b0`.

**Merged destination:** HIS `main` at `bc40cc03bd308cb70b1380f16326d29240415b12` (PR #31).

The owner accepted the transfer on 2026-12-31. The 61 tracked source paths below have final recorded dispositions. HIS was updated without connecting to or verifying the Steam Deck. Existing verified, partial, and pending evidence labels were preserved.

## Implemented structure

```text
devices/steam-deck/
├── README.md
├── runbooks/
└── steam/
skills/
└── steam-deck/
history/
└── ss-to-his-migration.md
scripts/
└── steam-deck/
tests/
└── fixtures/steam-deck/
```

Repository-wide HIS navigation and validation remain at the HIS root. Steam Deck support helpers are grouped under `scripts/steam-deck/`; HIA keeps Ansible definitions and HIC keeps Compose source. The Steam Deck Codex entry point is separate from its operating procedures.

## Complete tracked-file inventory

The following 61 paths were enumerated from the source commit above.

| SS source path | HIS destination or disposition | Result | Notes |
| --- | --- | --- | --- |
| `.github/workflows/validate.yml` | `.github/workflows/validate-steam-deck.yml` | Adapted | Preserve the SS validation checks as a separately named HIS workflow. |
| `AGENTS.md` | `devices/steam-deck/AGENTS.md` | Adapted | Keep device routing and safety boundaries with HIS Steam Deck procedures. |
| `README.md` | `devices/steam-deck/README.md` | Integrate | Use as Steam Deck scope, identity, and navigation source. |
| `codex/AGENTS.md` | `devices/steam-deck/AGENTS.md` | Deduplicated | The SS source matched root `AGENTS.md`; one authoritative destination is retained. |
| `codex/README.md` | `skills/steam-deck/README.md` | Adapted | Preserve the concise client-specific entry point without duplicating procedures. |
| `runbooks/README.md` | `devices/steam-deck/runbooks/README.md` | Integrate | Device runbook index. |
| `runbooks/backup-and-restore.md` | `devices/steam-deck/runbooks/backup-and-restore.md` | Move | Preserve backup and restore safeguards and evidence status. |
| `runbooks/common-issues.md` | `devices/steam-deck/runbooks/common-issues.md` | Move | Device-specific troubleshooting. |
| `runbooks/compatibility-status.md` | `devices/steam-deck/runbooks/compatibility-status.md` | Move | Preserve compatibility evidence and dates. |
| `runbooks/connectivity.md` | `devices/steam-deck/runbooks/connectivity.md` | Move | Device connectivity procedure. |
| `runbooks/coverage-matrix.md` | `devices/steam-deck/runbooks/coverage-matrix.md` | Move | Preserve coverage status and links. |
| `runbooks/diagnostics.md` | `devices/steam-deck/runbooks/diagnostics.md` | Move | Read-only diagnostic boundaries and sanitization. |
| `runbooks/flatpak.md` | `devices/steam-deck/runbooks/flatpak.md` | Move | Device-specific Flatpak guidance. |
| `runbooks/full-system-restore.md` | `devices/steam-deck/runbooks/full-system-restore.md` | Move | Preserve restore gates and current evidence status. |
| `runbooks/github-access.md` | `devices/steam-deck/runbooks/github-access.md` | Move | Review and preserve current key/access boundaries. |
| `runbooks/hardware-peripherals.md` | `devices/steam-deck/runbooks/hardware-peripherals.md` | Move | Device-specific peripherals. |
| `runbooks/index.md` | `devices/steam-deck/runbooks/index.md` | Moved | Preserve the task router at its own runbook path. |
| `runbooks/non-steam-games.md` | `devices/steam-deck/runbooks/non-steam-games.md` | Move | Keep operational steps separate from artwork assets. |
| `runbooks/power-performance.md` | `devices/steam-deck/runbooks/power-performance.md` | Move | Device-specific power/performance. |
| `runbooks/readiness-scorecard.md` | `devices/steam-deck/runbooks/readiness-scorecard.md` | Move | Retain pending/partial gates; do not upgrade evidence by transfer. |
| `runbooks/remote-access.md` | `devices/steam-deck/runbooks/remote-access.md` | Move | Preserve host trust and deferred alias status. |
| `runbooks/save-data.md` | `devices/steam-deck/runbooks/save-data.md` | Move | Device-specific save-data guidance. |
| `runbooks/scenario-catalog.md` | `devices/steam-deck/runbooks/scenario-catalog.md` | Move | Preserve scenario coverage and status. |
| `runbooks/steam-proton.md` | `devices/steam-deck/runbooks/steam-proton.md` | Move | Device-specific Steam/Proton guidance. |
| `runbooks/storage-microsd.md` | `devices/steam-deck/runbooks/storage-microsd.md` | Move | Device-specific storage guidance. |
| `runbooks/sudo-access.md` | `devices/steam-deck/runbooks/sudo-access.md` | Move | Preserve explicit approval and cleanup requirements. |
| `runbooks/support-session-record-template.md` | `devices/steam-deck/runbooks/support-session-record-template.md` | Move | Keep template sanitized and in the Steam Deck procedure area. |
| `runbooks/support-session.md` | `devices/steam-deck/runbooks/support-session.md` | Move | Preserve verified-work and handoff rules. |
| `runbooks/triage.md` | `devices/steam-deck/runbooks/triage.md` | Move | Device-specific symptom routing. |
| `runbooks/updates-boot.md` | `devices/steam-deck/runbooks/updates-boot.md` | Move | Preserve SteamOS update/boot safeguards. |
| `runbooks/verification.md` | `devices/steam-deck/runbooks/verification.md` | Move | Keep evidence standard; distinguish review from device verification. |
| `scripts/check-compatibility-status.py` | `scripts/steam-deck/check-compatibility-status.py` | Integrate | Retain as a device-specific checker called by HIS validation. |
| `scripts/check-runbook-structure.py` | `scripts/steam-deck/check-runbook-structure.py` | Integrate | Preserve structure rules for migrated runbooks. |
| `scripts/check-scenario-coverage.py` | `scripts/steam-deck/check-scenario-coverage.py` | Integrate | Preserve scenario-coverage validation. |
| `scripts/collect-diagnostics.sh` | `scripts/steam-deck/collect-diagnostics.sh` | Integrate | Keep read-only and sanitize output before sharing. |
| `scripts/list-non-steam-shortcuts.py` | `scripts/steam-deck/list-non-steam-shortcuts.py` | Integrate | Preserve read-only behavior and self-tests. |
| `scripts/sanitize-diagnostics.py` | `scripts/steam-deck/sanitize-diagnostics.py` | Integrate | Retain sanitization behavior and tests. |
| `scripts/summarize-diagnostics.py` | `scripts/steam-deck/summarize-diagnostics.py` | Integrate | Keep output limited to reviewed summary fields. |
| `scripts/test-support-tools.sh` | `scripts/steam-deck/test-support-tools.sh` | Integrate | Include in HIS validation path. |
| `scripts/validate-artwork.py` | `scripts/steam-deck/validate-artwork.py` | Adapted | Retain the check; it reports a clear skip because no image assets were transferred. |
| `scripts/validate-markdown-links.py` | `scripts/steam-deck/validate-markdown-links.py` | Adapted | Keep as a device-specific check scoped to the Steam Deck tree and its skill entry point. |
| `scripts/validate-repository.sh` | `scripts/steam-deck/validate-repository.sh` | Integrate | Decompose/reuse checks in HIS CI; avoid a second independent repository-wide validator. |
| `steam/README.md` | `devices/steam-deck/steam/README.md` | Integrate | Device-specific Steam content index. |
| `steam/add-non-steam-game-and-artwork-guide.md` | `devices/steam-deck/steam/add-non-steam-game-and-artwork-guide.md` | Move | Preserve workflow and verification boundaries. |
| `steam/artworks/README.md` | `devices/steam-deck/steam/artworks/README.md` | Moved | Keep provenance, redistribution status, validation date, and on-device evidence fields. |
| `steam/artworks/battle.net/README.md` | `devices/steam-deck/steam/artworks/battle.net/README.md` | Moved | Preserve source/creation and rights status. |
| `steam/artworks/battle.net/hero-background.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/battle.net/portrait-cover.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/battle.net/title-logo.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/battle.net/wide-cover.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/wow-forever/README.md` | `devices/steam-deck/steam/artworks/wow-forever/README.md` | Moved | Preserve source/creation and rights status. |
| `steam/artworks/wow-forever/hero-background.png` | Not transferred | Withheld | Source and redistribution rights remain unverified; retained in the SS source history. |
| `steam/artworks/wow-forever/portrait-cover.png` | Not transferred | Withheld | Source and redistribution rights remain unverified; retained in the SS source history. |
| `steam/artworks/wow-forever/title-logo.png` | Not transferred | Withheld | Source and redistribution rights remain unverified; retained in the SS source history. |
| `steam/artworks/wow-forever/wide-cover.png` | Not transferred | Withheld | Source and redistribution rights remain unverified; retained in the SS source history. |
| `steam/artworks/wowup-curseforge/README.md` | `devices/steam-deck/steam/artworks/wowup-curseforge/README.md` | Moved | Preserve source/creation and rights status. |
| `steam/artworks/wowup-curseforge/hero-background.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/wowup-curseforge/portrait-cover.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/wowup-curseforge/title-logo.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `steam/artworks/wowup-curseforge/wide-cover.png` | Not transferred | Withheld | Redistribution rights are not established; retained in the SS source history. |
| `tests/fixtures/diagnostics-sensitive.txt` | `tests/fixtures/steam-deck/diagnostics-sensitive.txt` | Integrate | Synthetic fixture; preserve its test-only use and secret-scanning coverage. |

## Acceptance and verification record

- HIS main accepted the transfer. The table above records the final disposition of all 61 tracked SS paths.
- 48 source files were moved or adapted into HIS. Twelve PNG artwork files were withheld because redistribution rights are not established or remain unverified. One identical SS agent file was deduplicated into the single HIS device instruction file.
- The transferred Steam Deck validation suite passes in the HIS checkout. Its artwork checker reports a clear skip because no PNG assets were transferred.
- At the initial non-file inventory check, SS had no open issues or pull requests, no releases, and only the `main` branch. Its tag listing endpoint was unavailable, so no tags were confirmed. The later deprecation PR #1 was merged; its branch `codex/deprecate-steamdeck-support-20261231` remains as a merged branch. SS currently has no open issues or pull requests and remains unarchived pending its GitHub archive action.
- The owner accepted HIS as Steam Deck procedure authority on 2026-12-31. No Steam Deck connection, access provisioning, or device verification was performed. Existing status and evidence limits remain unchanged.
- HIA guidance now names HIS as procedure authority. HIA automation remains limited to its current Gateway, NAS, and PVE tasks; Steam Deck directories remain placeholders.
- APR and CRIF routing records reflect HIS ownership and SS's historical migration role. No saved account-level ChatGPT settings were inspected or changed.

## Current result

The repository migration is complete and the authority transfer is accepted. The only remaining SS retirement action is to archive the source repository in GitHub. The connected GitHub tools do not expose repository archival. After archiving, APR's status can be changed from “archive pending” to “archived.” The retained SS Git history preserves the original files, including the twelve artwork assets not copied into HIS.
