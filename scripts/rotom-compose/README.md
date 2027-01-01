# Rotom Compose Credential Tooling

> **RS source provenance:** Source `internals/tooling/rotom-compose/` at RS commit `eef117d5e6d2b92dfd113776ac00cc0b521797a1` on 2026-12-30. HIS owns routine Compose procedure guidance; this source copy is not installed and does not change live authentication. RS is retained as historical context, not current recovery or rollback guidance.

This folder contains the source and isolated rejection test for the Rotom Compose Git credential bridge. The two scripts were copied without content changes from RS at the pinned commit above. [Document 02](../../devices/rotom/runbooks/02-Docker-Services.md) owns the installed helper, access contract, and Compose workflow.

## Contents

- `ai-rotom-rc-credential` restricts requests to the reviewed Git protocol, host, and repository before invoking the authorized helper.
- `test-ai-rotom-rc-credential` checks rejection of invalid requests without obtaining a credential.

## How to use

The active `/srv/rotom/stacks` checkout uses a local Git credential helper that invokes the installed bridge through its exact no-argument sudo rule. The separate manual checkout at `/home/jared/home-infrastructure-compose` has no local credential helper configured. Keep the installed helper and sudo rule unchanged while that active RC workflow uses them. Follow [Update Rotom Compose Configuration](../../devices/rotom/runbooks/02-Docker-Services.md#update-rotom-compose-configuration), and inspect failures without displaying credentials.

## Validation and maintenance

From this HIS checkout, run:

```bash
bash internals/tooling/rotom-compose/test-ai-rotom-rc-credential
```

The rejection test exercises invalid requests only; it does not request, display, or verify a credential. Preserve the installed ownership, sudo and credential boundaries. A HIS repository edit does not install or change the live helper. HIS owns the routine Compose procedure; RS is retained as historical context, not current recovery or rollback guidance.
