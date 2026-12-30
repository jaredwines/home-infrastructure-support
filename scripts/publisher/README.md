# HIS Publisher Tooling

This directory contains the candidate tooling for building the public Home Infrastructure Support documentation site from this repository. Rotom's active publisher still reads Rotom Support (RS); these files do not install or activate a publisher, change the site, or change operational authority.

## Contents

- `build-input.py` stages tracked, regular repository files and generates navigation, Markdown link rewrites, and the pinned MkDocs configuration.
- `sync` synchronizes a clean `main` checkout of HIS, builds in isolated staging with the pinned MkDocs image, preserves the prior site until the new container passes its readiness check, and supports a non-publishing `--validate-only` run.
- `publish-source` remains a compatibility entry point for the installed sync command.
- `diagram-expand.js` and `diagram-expand.css.js` add expand controls for Mermaid diagrams.
- `test-publisher.py` checks source selection, navigation, rollback cleanup ordering, and refusal of symlinks using an isolated fixture.
- `preview-site.py` builds a disposable local preview without publishing it.
- `rotom-support-sync.service` and `rotom-support-sync.timer` retain the existing unit names for a future reviewed service update.

## Migration compatibility

The publisher maps the 25 transferred RS documents to their HIS locations, retains three additional RS pages under clearly marked history paths, and stages the two published PVE recovery text resources under `devices/pve/runbooks/`. It keeps their old published page paths and `/raw/` paths available, and preserves the existing PVE Bootstrap redirect aliases. The former RS root `AGENTS.md` URL now serves the active HIS file; its RS snapshot is archived under `history/rs-published-pages/`. Do not remove these mappings until inbound links and client behavior have been reviewed.

The source tree must contain only material approved for the public HIS repository. The publisher does not inspect document contents for secrets.

## Candidate validation

From this repository, run `python3 scripts/publisher/test-publisher.py` and `python3 scripts/publisher/preview-site.py`. The preview uses the pinned image from `sync` and does not publish. On Rotom, a future separately authorized installation must run `/usr/local/sbin/rotom-support-sync --validate-only` before any source switch. Follow current RS publication and recovery procedures until a cutover is reviewed and accepted.
