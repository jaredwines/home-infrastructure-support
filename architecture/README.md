# Rotom Architecture Overview

> **Staged migration copy:** Source `architecture/README.md` at RS commit `2b8d4d4`. Owner acceptance on 2026-12-30 adopted this document for routine HIS guidance; RS remains retained for recovery and rollback. This copy does not establish a newer live-state check.

**Artifact class:** Supplementary RS architecture navigation; not a canonical operational source

This directory is an RS component containing supplementary architecture material that helps readers understand Rotom without replacing the authoritative numbered runbook documents.

Architecture material is optimized for both AI assistants and humans. Preserve its explanatory purpose and make clear when current operational facts or procedures belong to the runbook. Follow the [RS Audience and Quality Standard](../devices/rotom/runbooks/00-Rotom-Change-Log.md#rs-audience-and-quality-standard) when maintaining it.

## Contents

- [Rotom Architecture Diagram](Rotom-Architecture-Diagram.md) owns the shared explanatory diagrams for system, request, and protection relationships.
- [Rotom Architecture System](Rotom-Architecture-System.md) provides explanatory tables and dated inspection context as a newcomer-friendly map of Rotom's services, access paths, storage, and data protection. It is also published in the public repository mirror.

The current high-level authoritative system map remains owned by the [Server Inventory](../devices/README.md).

If architecture material changes a runbook-owned fact or procedure, update its canonical numbered owner under the [RS maintenance contract](../devices/rotom/runbooks/00-Rotom-Change-Log.md#current-documentation-maintenance-rules). Repository navigation changes alone must remain honest about authority, intended use, and the RS checkout resolved by `rs path` as the working source.
