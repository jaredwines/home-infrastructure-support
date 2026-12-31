# SS-to-HIS File Inventory and Destination Map

**Status:** Proposed inventory only. This record does not move files or transfer Steam Deck authority.

**Source:** [Steam Deck Support](https://github.com/jaredwines/steamdeck-support), repository ID `1435062198`, `main` at `cd54509c749413fa09d0ab5348e40ea3a6d90f23`.

**Destination baseline:** HIS `main` at `ae88643f83103b85e585c71dd55df445563304b0`.

SS remains the Steam Deck authority until migration review and acceptance. Each tracked source path below has a proposed disposition. Destination paths are proposed; directories need not exist yet. Preserve source provenance and the current verified, partial, or pending status of every procedure.

## Proposed structure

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

| SS source path | Proposed HIS destination | Disposition | Notes |
| --- | --- | --- | --- |
| `.github/workflows/validate.yml` | `.github/workflows/validate.yml` | Integrate | Merge SS validation checks into HIS CI; preserve SS-specific coverage. |
| `AGENTS.md` | `devices/steam-deck/README.md; skills/steam-deck/SKILL.md` | Split and integrate | Keep device routing and safety boundaries concise; keep the standalone assistant entry point minimal. |
| `README.md` | `devices/steam-deck/README.md` | Integrate | Use as Steam Deck scope, identity, and navigation source. |
| `codex/AGENTS.md` | `skills/steam-deck/SKILL.md` | Deduplicate | SS validation requires this to match AGENTS.md exactly; verify equality, then preserve one derived entry point. |
| `codex/README.md` | `skills/steam-deck/README.md` | Integrate | Preserve client-specific guidance without duplicating procedures. |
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
| `runbooks/index.md` | `devices/steam-deck/README.md` | Integrate | Merge task router with the device README; preserve links. |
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
| `scripts/validate-artwork.py` | `scripts/steam-deck/validate-artwork.py` | Conditional integrate | Run against migrated artwork only after the rights/provenance decision. |
| `scripts/validate-markdown-links.py` | `scripts/steam-deck/validate-markdown-links.py` | Review and integrate | Generalize only if useful to HIS; otherwise retain as Steam Deck-specific. |
| `scripts/validate-repository.sh` | `scripts/steam-deck/validate-repository.sh` | Integrate | Decompose/reuse checks in HIS CI; avoid a second independent repository-wide validator. |
| `steam/README.md` | `devices/steam-deck/steam/README.md` | Integrate | Device-specific Steam content index. |
| `steam/add-non-steam-game-and-artwork-guide.md` | `devices/steam-deck/steam/add-non-steam-game-and-artwork-guide.md` | Move | Preserve workflow and verification boundaries. |
| `steam/artworks/README.md` | `devices/steam-deck/steam/artworks/README.md` | Conditional move | Keep provenance, redistribution status, validation date, and on-device evidence fields. |
| `steam/artworks/battle.net/README.md` | `devices/steam-deck/steam/artworks/battle.net/README.md` | Conditional move | Preserve source/creation and rights status. |
| `steam/artworks/battle.net/hero-background.png` | `devices/steam-deck/steam/artworks/battle.net/hero-background.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/battle.net/portrait-cover.png` | `devices/steam-deck/steam/artworks/battle.net/portrait-cover.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/battle.net/title-logo.png` | `devices/steam-deck/steam/artworks/battle.net/title-logo.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/battle.net/wide-cover.png` | `devices/steam-deck/steam/artworks/battle.net/wide-cover.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wow-forever/README.md` | `devices/steam-deck/steam/artworks/wow-forever/README.md` | Conditional move | Preserve source/creation and rights status. |
| `steam/artworks/wow-forever/hero-background.png` | `devices/steam-deck/steam/artworks/wow-forever/hero-background.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wow-forever/portrait-cover.png` | `devices/steam-deck/steam/artworks/wow-forever/portrait-cover.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wow-forever/title-logo.png` | `devices/steam-deck/steam/artworks/wow-forever/title-logo.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wow-forever/wide-cover.png` | `devices/steam-deck/steam/artworks/wow-forever/wide-cover.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wowup-curseforge/README.md` | `devices/steam-deck/steam/artworks/wowup-curseforge/README.md` | Conditional move | Preserve source/creation and rights status. |
| `steam/artworks/wowup-curseforge/hero-background.png` | `devices/steam-deck/steam/artworks/wowup-curseforge/hero-background.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wowup-curseforge/portrait-cover.png` | `devices/steam-deck/steam/artworks/wowup-curseforge/portrait-cover.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wowup-curseforge/title-logo.png` | `devices/steam-deck/steam/artworks/wowup-curseforge/title-logo.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `steam/artworks/wowup-curseforge/wide-cover.png` | `devices/steam-deck/steam/artworks/wowup-curseforge/wide-cover.png` | Conditional move | Transfer only after source and redistribution rights are reviewed; otherwise retain only in archived SS. |
| `tests/fixtures/diagnostics-sensitive.txt` | `tests/fixtures/steam-deck/diagnostics-sensitive.txt` | Integrate | Synthetic fixture; preserve its test-only use and secret-scanning coverage. |

## Acceptance notes and unresolved decisions

- Verify the exact relationship between SS `AGENTS.md` and `codex/AGENTS.md`; SS currently tests that they match. Preserve one canonical source and one concise derived entry point without duplicating tutorials.
- Review all artwork source and redistribution status before copying public assets. If rights or provenance remain unknown, record the outcome and leave those files only in archived SS.
- Inspect SS GitHub issues, pull requests, releases, tags, and branches separately; they are not tracked files and are not counted in the 61-file inventory.
- Update HIS `project-system.md`, `AGENTS.md`, README, device routing, and HIA’s Steam Deck boundary only when the relevant migration groups are reviewed. Keep SS as authority during transfer.
- Preserve compatibility links and published page paths; test them with the HIS publisher preview.
- Keep the SS readiness scorecard’s pending/partial items as such. Documentation transfer does not establish on-device verification, backup acceptance, or recovery-media rehearsal.
- Archive SS only after every tracked item and non-file repository record has an accepted disposition and HIS takes Steam Deck authority. No Steam Deck administration, privilege change, skill installation, or PVE recovery verification is part of this inventory.

## Current result

All 61 tracked SS paths are listed. The plan has not copied, edited, or deleted any SS content. CRIF’s current SS-to-HIS edge remains the relationship baseline; refresh that relationship only when an accepted transfer materially changes authority or interface.
