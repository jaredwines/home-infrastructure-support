#!/bin/sh
# Requires the reviewed HIS publisher update procedure and explicit authorization.
set -eu
PATH=/usr/sbin:/usr/bin:/sbin:/bin
export PATH
export GIT_TERMINAL_PROMPT=0
umask 077
[ "$(id -u)" -eq 0 ]
[ "$#" -eq 6 ]
repo=$1; target=$2; rollback=$3; revision=$4; old=$5; new=$6
printf '%s\n' "$revision" | grep -Eq '^[0-9a-f]{40}$'
printf '%s\n' "$old" | grep -Eq '^[0-9a-f]{64}$'
printf '%s\n' "$new" | grep -Eq '^[0-9a-f]{64}$'
[ "$old" != "$new" ]
[ "$repo" = /srv/rotom/appdata/platform/mkdocs-rr/repository ]
[ "$target" = /usr/local/sbin/rotom-support-sync ]
[ "$rollback" = /home/ai/rollback ]
[ "$(realpath -e "$repo")" = "$repo" ]
[ "$(git -C "$repo" remote get-url origin)" = https://github.com/jaredwines/home-infrastructure-support.git ]
[ "$(git -C "$repo" branch --show-current)" = main ]
[ "$(git -C "$repo" rev-parse HEAD)" = "$revision" ]
[ "$(git -C "$repo" rev-parse origin/main)" = "$revision" ]
status=$(git -C "$repo" status --porcelain)
[ -z "$status" ]
[ ! -L "$target" ]
[ "$(realpath -e "$target")" = "$target" ]
[ "$(stat -c '%u:%g:%a:%h' "$target")" = 0:0:755:1 ]
[ ! -L "$rollback" ]
[ "$(realpath -e "$rollback")" = "$rollback" ]
[ "$(stat -c '%u:%g:%a' "$rollback")" = "$(id -u ai):$(id -g ai):700" ]
[ "$(sha256sum "$target" | cut -d' ' -f1)" = "$old" ]
python3 -I -c 'import os,sys; sys.exit(bool(os.listxattr(sys.argv[1],follow_symlinks=False)))' "$target"
flags_raw=$(lsattr -d "$target")
flags=$(printf '%s\n' "$flags_raw" | awk '{print $1}')
[ -n "$flags" ]
[ -z "$(printf '%s' "$flags" | tr -d -- '-e')" ]
mtime=$(python3 -I -c 'import os,sys; print(os.stat(sys.argv[1],follow_symlinks=False).st_mtime_ns)' "$target")
candidate_dir=$(mktemp -d /tmp/his-publisher-candidate.XXXXXXXX)
candidate=$candidate_dir/sync
printf 'Staged candidate directory: %s\n' "$candidate_dir" >&2
git -C "$repo" show "$revision:scripts/publisher/sync" > "$candidate"
chmod 0600 "$candidate"
[ "$(sha256sum "$candidate" | cut -d' ' -f1)" = "$new" ]
validation=$(/bin/sh "$candidate" --validate-only)
printf '%s\n' "$validation" | grep -Fxq "Validated repository $revision without publication"
[ "$(git -C "$repo" rev-parse HEAD)" = "$revision" ]
printf 'revision=%s\nsha256=%s\nvalidation=passed\n' "$revision" "$new" > "$candidate_dir/validated"
chmod 0600 "$candidate_dir/validated"
bundle=$(runuser -u ai -- mktemp -d "$rollback/$(date +%F)-publisher.XXXXXXXX")
printf 'Rollback bundle directory: %s\n' "$bundle" >&2
runuser -u ai -- /bin/sh -eu -c '
    umask 077
    bundle=$1; target=$2; old=$3; mtime=$4
    d=$bundle
    for part in before usr local sbin; do
        d=$d/$part
        mkdir -m 0700 "$d"
        chmod 0700 "$d"
    done
    install -m 0600 -- "$target" "$bundle/before/usr/local/sbin/rotom-support-sync"
    [ "$(sha256sum "$bundle/before/usr/local/sbin/rotom-support-sync" | cut -d" " -f1)" = "$old" ]
    install -m 0600 -- /dev/null "$bundle/manifest.txt"
    printf "path=%s\nsha256=%s\nowner=0:0\nmode=0755\nmtime_ns=%s\nacl=ordinary\nxattrs=none\nfile_flags=none-or-extent\n" "$target" "$old" "$mtime" > "$bundle/manifest.txt"
    printf "%s\n" "restore=separate authorization; verify backup and manifest; restore exact bytes, ownership, mode, mtime and ordinary ACL under publisher lock; validate before publication" >> "$bundle/manifest.txt"
    install -m 0600 -- /dev/null "$bundle/SHA256SUMS"
    (cd "$bundle" && sha256sum -- manifest.txt before/usr/local/sbin/rotom-support-sync > SHA256SUMS)
' _ "$bundle" "$target" "$old" "$mtime"
printf 'candidate=%s\nbundle=%s\n' "$candidate" "$bundle"
