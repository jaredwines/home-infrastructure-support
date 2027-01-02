# HIS Publisher Tooling

This directory contains the active tooling for building the public Home Infrastructure Support documentation site from this repository. Rotom's scheduled publisher was switched from RS to HIS `main` on 2026-12-30. The cutover initially deployed HIS revision `95fbbe101addb8d39cf9064da3090a046582d6b3`; the timer follows HIS `main` for later source updates. The site-source cutover itself did not transfer operational authority; the owner separately accepted HIS procedure authority on 2026-12-30. RS is deprecated, and its PVE recovery content is unverified historical design input for future HIA Ansible work. See the [migration record](../../history/rs-to-his-migration.md#verified-live-his-publisher-cutover-2026-12-30) for evidence and retained rollback material.

## Contents

- `build-input.py` stages tracked, regular repository files and generates navigation, Markdown link rewrites, and the pinned MkDocs configuration.
- `sync` synchronizes a clean `main` checkout of HIS, builds in isolated staging with the pinned MkDocs image, preserves the prior site until the new container passes its readiness check, and supports a non-publishing `--validate-only` run.
- `publish-source` remains a compatibility entry point for the installed sync command.
- `diagram-expand.js` and `diagram-expand.css.js` add expand controls for Mermaid diagrams.
- `test-publisher.py` checks source selection, navigation, rollback cleanup ordering, and refusal of symlinks using an isolated fixture.
- `preview-site.py` builds a disposable local preview without publishing it.
- `update-setup.sh` and `update-swap.sh` implement the separately authorized [installed updater procedure](../../runbooks/publisher-updater.md); source changes do not install them.
- `rotom-support-sync.service` and `rotom-support-sync.timer` retain the existing unit names; both were installed during the cutover, and the timer was verified enabled and active.

## Migration compatibility

The publisher maps the 25 transferred RS documents to their HIS destinations, retains three additional RS pages under history, and keeps old published page and `/raw/` routes available. PVE recovery pages and text files now live under `history/pve-recovery-source/`; the former HIS locations are warning pointers. The PVE Bootstrap aliases route to the unverified historical source, which is not current recovery guidance. The published `/AGENTS/` route serves the active HIS instructions, and `/raw/AGENTS.md` serves the raw file; the RS snapshot remains under `history/rs-published-pages/`. Do not remove compatibility mappings until inbound links and client behavior have been reviewed.

When this publisher source is installed, the former RS raw `ONLINE-COMMAND.txt` and `START-HERE.txt` routes serve the HIS warning pointers, not the original bytes. Their archived originals remain available under `/raw/history/pve-recovery-source/`. This intentionally changes the former byte-equality contract; consumers requiring original historical bytes must use the archive paths and must not treat them as current procedures. The corresponding generated page redirects continue to the labeled archive. Source changes take effect on Rotom only after a separately authorized installed-publisher update and publication.

**Verified 2027-01-01:** Rotom's installed updater was updated to the reviewed source at HIS revision `586556fe6d4c6775ee3828f5f12ce80ab744e2d8`; candidate validation, installed validation, publication and the warning/archive route checks passed. See the [maintenance record](../../runbooks/maintenance.md#published-site-and-source-selection). Later source changes still require their own installed-updater review and authorization.

The source tree must contain only material approved for the public HIS repository. The publisher does not inspect document contents for secrets.

## Validation and operation

From this repository, run `python3 scripts/publisher/test-publisher.py` and `python3 scripts/publisher/preview-site.py`. The preview uses the pinned image from `sync` and does not publish. The cutover's host `/usr/local/sbin/rotom-support-sync --validate-only` check passed before publication; the timer's one-shot run and public route checks are recorded in the migration history.

For publisher source changes, follow HIS. RS is deprecated; its publisher-era material is historical context, not an available or verified rollback procedure. The site publisher cutover and this authority change do not authorize host service or infrastructure changes.
