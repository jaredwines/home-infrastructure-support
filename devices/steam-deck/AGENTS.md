# Steam Deck Instructions

## Scope

These instructions apply to files under devices/steam-deck/. HIS now owns the
Steam Deck operating procedures. Read runbooks/index.md before support work,
then read the runbook that matches the task. The original SS source and exact
migration revision are recorded in the root history/ss-to-his-migration.md.

The expected device identity and network address in transferred procedures are
historical inputs, not proof of current availability. The codex-steamdeck
alias is deferred and unprovisioned. Do not probe it or use another host as a
proxy.

## Work boundaries

- Documentation-only work authorizes repository edits, not changes to the Deck.
- For device work, inspect first, explain findings, and use only the smallest
  authorized action. Verify the result using the owning runbook.
- Obtain explicit approval before using sudo or making destructive,
  security-sensitive, system-wide, or difficult-to-reverse changes.
- Prefer reversible user-level changes. Preserve SteamOS read-only protection
  unless explicitly authorized with a supported recovery plan.
- Preserve normal Steam and Gaming Mode operation. After significant device
  work, verify Gaming Mode before handoff.
- Clear any approved temporary sudo authorization as the runbook requires.
- Never request, display, store, or log passwords, private keys, tokens, or
  host-key material. Sanitize diagnostic output before sharing it.
- Keep detailed procedures in runbooks/; do not duplicate tutorials here.
- Keep readiness, compatibility, and verification status at the level supported
  by existing evidence. A repository migration does not verify the device.
