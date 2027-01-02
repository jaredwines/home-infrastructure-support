# Update the installed HIS publisher

This procedure replaces only Rotom's installed HIS publisher updater with the reviewed updater from an exact committed HIS revision. It does not change the builder, timer configuration, recovery material, other devices, or backup jobs. A separate explicit authorization is required for the updater replacement and publication; repository changes alone do not authorize them. Rollback requires separate authorization.

**Verification status:** The setup and locked-swap scripts were exercised with the real publisher source and pinned build image in root-owned temporary fixtures. The fixtures used a private clone and synthetic site; Compose and readiness were mocked. Temporary user-level timer fixtures covered lock contention and timer behavior. The procedure was first exercised on Rotom on 2027-01-01 for HIS revision `586556fe6d4c6775ee3828f5f12ce80ab744e2d8`; live validation, publication and route checks passed. A verified local rollback bundle was retained, but no live rollback was performed. See the [maintenance record](maintenance.md#published-site-and-source-selection).

## Preflight and stop conditions

Work locally on Rotom as `ai`. Read [repository publication](maintenance.md#verify-or-recover-repository-publication), [local change rollback bundles](backup-and-restore.md#local-change-rollback-bundles), the project system and the exact reviewed script changes. Verify the canonical HIS repository ID and current `main` revision. Compare that revision and the intended updater hash with the reviewed change and passing checks; stop if they are not the exact authorized candidate.

Inspect the root-owned deployment checkout's remote, branch, status and upstream; it must be clean on `main`, match the expected revision, and use the documented HIS origin. Check the site commit marker both locally and publicly. Check the docs container, timer, service result, unit configuration and existing publisher lock; do not display credentials. The timer must be enabled and active, the service must not be running, and the site must be responding. If the checkout or site is behind, wait for the ordinary scheduled sync and recheck. Stop on a dirty or divergent checkout, a failed container, an active conflicting operation, missing access, unexpected paths, or any other mismatch.

The installed `/usr/local/sbin/rotom-support-sync` must be a non-symlink regular file, `root:root 0755`, with one link and no extended attributes or nontrivial access ACL. Inspect its hash, mtime, ACL, `lsattr` flags and parent-directory ownership and compare them with independently verified current evidence. The helper accepts only no flags or the filesystem extent flag. If the installed and candidate hashes match, leave the updater unchanged. `/home/ai/rollback` must be a real `ai:ai 0700` directory; inspect inherited ACLs and verify the effective access of every newly created bundle item. Stop if metadata or a safe, exact rollback path cannot be captured. A local rollback bundle is not an independent backup.

Use an authorized local Bash session; the following variables are nonsecret. `REV` must be the reviewed full commit and `OLD` the independently verified installed-updater hash, not merely values copied from an unreviewed live state. Set `NEW` to the verified SHA-256 of `scripts/publisher/sync` at that commit. Compare the committed source independently with the reviewed PR and confirm `main` has not advanced.

```bash
set -euo pipefail
REPO=/srv/rotom/appdata/platform/mkdocs-rr/repository
TARGET=/usr/local/sbin/rotom-support-sync
ROLLBACK=/home/ai/rollback
# Assign REV, OLD and NEW only after the checks above.
[[ "$REV" =~ ^[0-9a-f]{40}$ && "$OLD" =~ ^[0-9a-f]{64}$ && "$NEW" =~ ^[0-9a-f]{64}$ ]]
```

## Stage the reviewed helpers and candidate

After the preflight, create a root-owned private staging directory. Extract the two helper scripts from the exact reviewed commit in the root-owned deployment checkout; do not use an AI-writable script as root. The Git checkout must still be clean and at `REV` before and after staging. This creates temporary nonsecret files; retain their paths for review and do not delete any rollback bundle.

```bash
TOOLS=$(sudo -n mktemp -d /tmp/his-publisher-tools.XXXXXXXX)
sudo -n /bin/sh -eu -c '
    repo=$1; revision=$2; tools=$3
    [ "$(stat -c "%u:%g:%a" "$tools")" = 0:0:700 ]
    [ "$(git -C "$repo" rev-parse HEAD)" = "$revision" ]
    for name in update-setup.sh update-swap.sh; do
        git -C "$repo" show "$revision:scripts/publisher/$name" > "$tools/$name"
        chmod 0600 "$tools/$name"
        [ -s "$tools/$name" ]
        git -C "$repo" show "$revision:scripts/publisher/$name" | cmp -s - "$tools/$name"
    done
    [ "$(git -C "$repo" rev-parse HEAD)" = "$revision" ]
' _ "$REPO" "$REV" "$TOOLS"
```

Run the setup helper. It stages the exact candidate, requires an explicit successful `--validate-only` result for `REV`, records that result in a root-owned validation stamp, and creates a unique AI-owned private rollback bundle with manifest and checksums. The swap helper checks the stamp against the revision and candidate hash; repeat setup for a new attempt rather than treating an old stamp as current evidence. A busy publisher lock can make the updater exit zero without validating; absence of the explicit success message is a stop, not success. If setup fails, preserve the paths it reports on standard error and investigate; do not continue.

```bash
SETUP=$(sudo -n /bin/sh "$TOOLS/update-setup.sh" "$REPO" "$TARGET" "$ROLLBACK" "$REV" "$OLD" "$NEW")
printf '%s\n' "$SETUP"
[ "$(printf '%s\n' "$SETUP" | grep -c '^candidate=')" -eq 1 ]
[ "$(printf '%s\n' "$SETUP" | grep -c '^bundle=')" -eq 1 ]
CANDIDATE=$(printf '%s\n' "$SETUP" | sed -n 's/^candidate=//p')
BUNDLE=$(printf '%s\n' "$SETUP" | sed -n 's/^bundle=//p')
case "$CANDIDATE" in /tmp/his-publisher-candidate.*/sync) ;; *) exit 1 ;; esac
case "$BUNDLE" in /home/ai/rollback/*) ;; *) exit 1 ;; esac
BACKUP=$BUNDLE/before/usr/local/sbin/rotom-support-sync
(cd "$BUNDLE" && sha256sum -c SHA256SUMS)
[ "$(sha256sum "$BACKUP" | cut -d' ' -f1)" = "$OLD" ]
[ "$(sudo -n sha256sum "$CANDIDATE" | cut -d' ' -f1)" = "$NEW" ]
```

Before proceeding, inspect the bundle's ownership, mode and effective ACLs, compare its saved file and manifest with the original metadata, and confirm the candidate and source revision are still the approved values. The swap helper checks these constraints again under the publisher lock. Preserve the bundle; a rollback requires separate authorization.

## Swap, validate and publish

Leave the publisher timer enabled and active. Immediately before the swap, recheck the public `main` revision, deployment checkout, target metadata and hashes, container and site. Stop if anything changed. The swap helper obtains the existing lock nonblocking and returns 75 if it is busy; no swap occurs in that case. Do not delete or replace the lock. It checks the exact paths, revision, file types, metadata, bundle manifest and hashes before staging and atomically moving only the updater.

```bash
sudo -n /bin/sh "$TOOLS/update-swap.sh" "$REPO" "$TARGET" "$CANDIDATE" "$BACKUP" "$REV" "$OLD" "$NEW"
```

Any unexpected error is a stop: inspect the exact target, timer, bundle and site rather than assuming no file changed. If the move or immediate post-move checks fail, the helper attempts to stop the publisher timer; that attempt can itself fail or be prevented by interruption. Do not automatically restore a file. Preserve evidence and use the separate rollback authorization boundary.

After a successful swap, verify the installed bytes and metadata against `NEW`. Run the installed updater's validation and require its explicit message for `REV`. Only then run publication and require its explicit completed-publication message. Neither a zero exit nor a missing message establishes validation or publication: lock contention can return zero without doing the work. Stop on any mismatch; do not blindly retry a failed operation.

```bash
[ "$(sha256sum "$TARGET" | cut -d' ' -f1)" = "$NEW" ]
VALIDATION=$(sudo -n "$TARGET" --validate-only)
printf '%s\n' "$VALIDATION" | grep -Fx "Validated repository $REV without publication"
PUBLICATION=$(sudo -n "$TARGET")
printf '%s\n' "$PUBLICATION" | grep -Fx "Published repository $REV; temporary previous-site copy removed after readiness check"
```

Verify the timer remains enabled and active, the service result is healthy, and public and loopback site markers match `REV`. Compare each old raw PVE command/checklist URL with its `devices/pve/runbooks/` warning pointer; confirm the warnings are present. Compare each `/raw/history/pve-recovery-source/` original byte for byte with its committed HIS source. Check representative page redirects and an unrelated compatibility alias. Record the revision, old and new hashes, backup path, checks and limitations in the owning HIS record. Retain the rollback bundle; review exact temporary-file cleanup separately. Clear temporary sudo authorization as HIS requires.
