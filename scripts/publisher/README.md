# Rotom Publisher Overview

> **Staged migration copy:** Source `internals/publisher/README.md` at RS commit `2b8d4d4`. Current RS instructions remain authoritative until the migration is accepted. This copy does not establish a newer live-state check.

This directory contains the implementation and checks for the public Rotom Support repository mirror. It is an RS component supporting publication; the runbook remains the primary authority for Rotom operations and current state.

## Contents

- [`build-input.py`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/build-input.py) prepares the site input, Mermaid rendering configuration, and navigation from tracked repository files, excluding Git-related paths, source code, scripts, systemd unit files, and files whose Git index mode is executable. The same paths are excluded from raw downloads. Git's tracked mode is authoritative so POSIX ACL masks cannot accidentally reclassify ordinary documents.
- [`diagram-expand.js`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/diagram-expand.js) and [`diagram-expand.css.js`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/diagram-expand.css.js) provide the site-only expand controls for Mermaid diagrams; the builder includes them as assets while excluding source files from repository navigation and raw downloads.
- [`sync`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/sync) synchronizes the deployment checkout, builds and validates the site, and publishes it. It keeps the previous site available for rollback until the new site passes its readiness check, then removes that run's temporary copy.
- [`publish-source`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/publish-source) is the compatibility entry point for the updater.
- [`rotom-support-sync.service`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/rotom-support-sync.service) and [`rotom-support-sync.timer`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/rotom-support-sync.timer) define the scheduled update.
- [`test-publisher.py`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/test-publisher.py) checks successful rollback-copy cleanup ordering, source selection, navigation, and rejection of symlinks in an isolated fixture.
- [`preview-site.py`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/publisher/preview-site.py) builds the current checkout in disposable staging with the pinned image from `sync`. It checks core rendered pages and can assert text on affected pages with `--contains SITE_PAGE TEXT`; it does not publish. Use `--sudo-docker` only when authorized Docker access requires it.

## Validation and maintenance

For the documented publication workflow, verification, and recovery guidance, see [Documentation and Synchronization Workflow](../../runbooks/maintenance.md#6-documentation-and-synchronization-workflow). Follow the [RS maintenance contract](../../devices/rotom/runbooks/00-Rotom-Change-Log.md#current-documentation-maintenance-rules) when changing this implementation; installed copies and live publication are separate from repository edits.
