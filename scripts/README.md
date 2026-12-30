# Staged RS Internals Documentation

> **Staged migration copy:** This overview was transferred from RS `internals/README.md` at commit `2b8d4d4`. It describes RS repository documentation and does not make RS tooling part of HIS. RS remains the operational authority for Rotom, Gateway, NAS and PVE until the procedure migration is separately reviewed and accepted.

This directory contains RS internals documentation staged in HIS. The publisher implementation is now active and documented in [`publisher/`](publisher/README.md). The other linked tooling sections are documentation references; their supporting RS implementations have not been transferred by this publisher cutover.

## Contents

- [`agents/`](https://github.com/jaredwines/rotom-support/blob/2b8d4d454794e8cf024d74c4cab092cefb4177cd/internals/agents/README.md) stores agent-support reference material.
- [`tooling/`](tooling/README.md) documents RS's guarded repository helper and validation scripts; the implementation remains in RS.
- [`publisher/`](publisher/README.md) documents the active HIS support-site publisher and its checks.

For repository commands and checks, start with [tooling](tooling/README.md). For the support-site implementation, start with [publisher](publisher/README.md).

## Validation and maintenance

Follow HIS's current repository instructions for edits to these staged documents. For Rotom operations, use the current RS instructions and procedures until operational authority is separately accepted. Do not assume an RS helper or script is present in HIS because its documentation appears here.
