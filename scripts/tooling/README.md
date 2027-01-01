# Historical RS Tooling Overview

> **Historical source reference — not active HIS tooling.** This overview was copied from RS at commit `2b8d4d4`. RS is deprecated. Its tooling instructions do not govern HIS maintenance or current recovery; PVE recovery content is unverified design input for future HIA Ansible work.

This directory contains RS tooling: the guarded repository helper, compatibility entry points, and offline validation scripts. These files support repository maintenance and do not become operational runbooks.

## Contents

- [PVE recovery](../pve-recovery/README.md): recovery scripts, USB builder, and synthetic tests.
- [Repository maintenance](../repository/README.md): `rs`, the `rr` compatibility wrapper, and documentation checks.
- [Rotom Compose credentials](../rotom-compose/README.md): the restricted credential bridge and its rejection test.

## Validation and maintenance

The [Required RS Validation](../../devices/rotom/runbooks/00-Rotom-Change-Log.md#required-rs-validation) checklist determines which checks are required for a change. These checks do not prove factual accuracy or preservation of operational meaning; compare affected guidance and walk through its tasks as the contract requires.

These instructions describe former RS tooling maintenance only. For HIS changes, follow the current [`project-system.md`](../../project-system.md) and [`governance.md`](../../governance.md). Do not use this historical RS contract for HIS work. No RS helper or installation is required to maintain this repository.
