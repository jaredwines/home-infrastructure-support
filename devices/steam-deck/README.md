# Steam Deck

This device area contains the Steam Deck procedures, evidence records, and
support tools now maintained within Home Infrastructure Support (HIS). Start
with the [runbook index](runbooks/index.md), then read the device-local
[instructions](AGENTS.md).

On 2026-12-31, the owner accepted the transfer of Steam Deck Support (SS)
documentation into HIS. The source was SS main commit
cd54509c749413fa09d0ab5348e40ea3a6d90f23. The migration retained the source's
recorded evidence and pending status; it did not connect to a Steam Deck or
independently verify device behavior. See the
[SS-to-HIS migration record](../../history/ss-to-his-migration.md).

## Repository map

- [runbooks/](runbooks/README.md) — device procedures, safeguards, and evidence.
- [steam/](steam/README.md) — Steam, non-Steam game, and artwork guidance.
- [AGENTS.md](AGENTS.md) — instructions for work in this device area.
- [Steam Deck support scripts](../../scripts/steam-deck/README.md) — supporting
  checks and read-only diagnostic tools.
- [Steam Deck assistant notes](../../skills/steam-deck/README.md) — Codex-facing
  routing notes; the root HIS skill remains the active entry point.
- [readiness scorecard](runbooks/readiness-scorecard.md) — release gates and
  their existing evidence status.

## Scope and current limits

The transferred guidance covers remote access, temporary sudo authorization,
GitHub SSH access, restore planning, safe diagnostics, SteamOS issue triage,
support-session handoff, and non-Steam game setup. Documentation review does
not establish on-device compatibility.

The codex-steamdeck SSH alias remains deferred and unprovisioned. This
migration required no Steam Deck connection and did not provision one. The
SteamOS read-only safeguards, temporary sudo approval and cleanup rules, and
Gaming Mode requirements remain in force.

Artwork documentation and provenance records were transferred. PNG images were
left in the SS source repository because their redistribution status is not
established. Do not copy those images into HIS unless the rights review is
resolved.

## Validate the transferred material

From the HIS repository root, run:

    bash scripts/steam-deck/validate-repository.sh

The validation checks documentation and helper scripts. It does not connect to
a Deck or prove that a procedure works on the device.
