# HIS Publisher Tooling

This directory contains the active tooling for building the public Home Infrastructure Support documentation site from this repository. Rotom's scheduled publisher was switched from RS to HIS `main` on 2026-12-30. The cutover initially deployed HIS revision `95fbbe101addb8d39cf9064da3090a046582d6b3`; the timer follows HIS `main` for later source updates. The cutover changes the site source only. RS remains the operating reference for Rotom, Gateway, NAS and PVE procedures until those procedures are separately reviewed and accepted. See the [migration record](../../history/rs-to-his-migration.md#verified-live-his-publisher-cutover-2026-12-30) for evidence and retained rollback material.

## Contents

- `build-input.py` stages tracked, regular repository files and generates navigation, Markdown link rewrites, and the pinned MkDocs configuration.
- `sync` synchronizes a clean `main` checkout of HIS, builds in isolated staging with the pinned MkDocs image, preserves the prior site until the new container passes its readiness check, and supports a non-publishing `--validate-only` run.
- `publish-source` remains a compatibility entry point for the installed sync command.
- `diagram-expand.js` and `diagram-expand.css.js` add expand controls for Mermaid diagrams.
- `test-publisher.py` checks source selection, navigation, rollback cleanup ordering, and refusal of symlinks using an isolated fixture.
- `preview-site.py` builds a disposable local preview without publishing it.
- `rotom-support-sync.service` and `rotom-support-sync.timer` retain the existing unit names; both were installed during the cutover, and the timer was verified enabled and active.

## Migration compatibility

The publisher maps the 25 transferred RS documents to their HIS locations, retains three additional RS pages under clearly marked history paths, and stages the two published PVE recovery text resources under `devices/pve/runbooks/`. It keeps their old published page paths and `/raw/` paths available, and preserves the existing PVE Bootstrap redirect aliases. The published `/AGENTS/` route serves the active HIS instructions, and `/raw/AGENTS.md` serves the raw file; the RS snapshot is archived under `history/rs-published-pages/`. Do not remove these mappings until inbound links and client behavior have been reviewed.

The source tree must contain only material approved for the public HIS repository. The publisher does not inspect document contents for secrets.

## Validation and operation

From this repository, run `python3 scripts/publisher/test-publisher.py` and `python3 scripts/publisher/preview-site.py`. The preview uses the pinned image from `sync` and does not publish. The cutover's host `/usr/local/sbin/rotom-support-sync --validate-only` check passed before publication; the timer's one-shot run and public route checks are recorded in the migration history.

For Rotom host-level publisher operations, follow current RS maintenance and recovery safeguards while RS remains the operating reference. The site publisher cutover does not transfer authority for other infrastructure procedures.
