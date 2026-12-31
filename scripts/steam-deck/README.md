# Steam Deck Support Scripts

This directory contains helper scripts for validating the HIS Steam Deck documentation and support tooling, and for collecting read-only diagnostic output.

Use the [Steam Deck runbook index](../../devices/steam-deck/runbooks/index.md) and the task-specific runbook before using a helper. Read the script before running it and record the command and result in the applicable support-session record.

The [repository validator](validate-repository.sh) checks the HIS checkout and does not connect to a Steam Deck. Diagnostic scripts may read device state when run on the Deck. Use them only under the applicable runbook and sanitize output before sharing it.
