# HIS Publisher and Historical Tooling References

> This overview was transferred from RS `internals/README.md` at commit `2b8d4d4`. Its RS tooling descriptions are historical documentation, not current HIS tools or recovery procedures. RS is deprecated; the PVE recovery material is preserved separately as unverified future HIA design input.

This directory contains the active HIS publisher and Steam Deck support tooling, plus selected historical tooling references. The publisher implementation is documented in [`publisher/`](publisher/README.md). Historical links describe former RS tooling; that code is not part of the current HIS automation workflow.

## Contents

- [`agents/`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/agents/README.md) stores agent-support reference material.
- [`tooling/`](tooling/README.md) documents RS's guarded repository helper and validation scripts; the implementation remains in RS.
- [`publisher/`](publisher/README.md) documents the active HIS support-site publisher and its checks.
- [`steam-deck/`](steam-deck/README.md) describes the Steam Deck support and validation scripts.

For HIS repository maintenance, follow [project-system.md](../project-system.md) and [governance.md](../governance.md). Use [publisher](publisher/README.md) for the current site implementation; tooling pages are historical references.

## Validation and maintenance

Follow HIS's current repository instructions for edits to these staged documents. For routine Rotom operations, use HIS procedures. Do not use RS-derived material as current recovery or rollback guidance. Do not assume an RS helper or script is present in HIS because its documentation appears here.
