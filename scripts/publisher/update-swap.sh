#!/bin/sh
# Requires the reviewed HIS publisher update procedure and explicit authorization.
set -eu
PATH=/usr/sbin:/usr/bin:/sbin:/bin
export PATH
export GIT_TERMINAL_PROMPT=0
umask 077
[ "$(id -u)" -eq 0 ]
[ "$#" -eq 7 ]
lock=/run/lock/rotom-support-sync.lock
[ ! -L "$lock" ]
[ "$(realpath -e "$lock")" = "$lock" ]
[ "$(stat -c '%u:%g:%a:%h' "$lock")" = 0:0:644:1 ]
python3 -I -c 'import os,stat,sys; s=os.stat(sys.argv[1]); m=stat.S_IMODE(s.st_mode); sys.exit(s.st_uid != 0 or bool((m & 0o002) and not (m & 0o1000)))' "$(dirname "$lock")"
exec 9>"$lock"
flock -n -E 75 9
repo=$1; target=$2; candidate=$3; backup=$4; revision=$5; old=$6; new=$7
printf '%s\n' "$revision" | grep -Eq '^[0-9a-f]{40}$'
printf '%s\n' "$old" | grep -Eq '^[0-9a-f]{64}$'
printf '%s\n' "$new" | grep -Eq '^[0-9a-f]{64}$'
[ "$old" != "$new" ]
[ "$repo" = /srv/rotom/appdata/platform/mkdocs-rr/repository ]
[ "$target" = /usr/local/sbin/rotom-support-sync ]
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
[ ! -L "$candidate" ]
[ "$(stat -c '%u:%g:%a:%h' "$candidate")" = 0:0:600:1 ]
[ ! -L "$backup" ]
[ "$(stat -c '%u:%g:%a:%h' "$backup")" = "$(id -u ai):$(id -g ai):600:1" ]
[ "$(realpath -e "$candidate")" = "$candidate" ]
[ "$(realpath -e "$backup")" = "$backup" ]
case "$backup" in /home/ai/rollback/*/before/usr/local/sbin/rotom-support-sync) ;; *) exit 1 ;; esac
bundle=${backup%/before/usr/local/sbin/rotom-support-sync}
d=$(dirname "$backup")
while [ "$d" != /home/ai/rollback ]; do
    [ ! -L "$d" ]
    [ "$(stat -c '%u:%g:%a' "$d")" = "$(id -u ai):$(id -g ai):700" ]
    parent=$(dirname "$d")
    [ "$parent" != "$d" ]
    d=$parent
done
[ ! -L "$d" ]
[ "$(stat -c '%u:%g:%a' "$d")" = "$(id -u ai):$(id -g ai):700" ]
for f in "$bundle/manifest.txt" "$bundle/SHA256SUMS"; do
    [ ! -L "$f" ]
    [ -s "$f" ]
    [ "$(realpath -e "$f")" = "$f" ]
    [ "$(stat -c '%u:%g:%a:%h' "$f")" = "$(id -u ai):$(id -g ai):600:1" ]
done
computed=$(cd "$bundle" && sha256sum -- manifest.txt before/usr/local/sbin/rotom-support-sync)
recorded=$(cat "$bundle/SHA256SUMS")
[ "$computed" = "$recorded" ]
[ "$(stat -c '%u:%g:%a' "$(dirname "$candidate")")" = 0:0:700 ]
stamp=$(dirname "$candidate")/validated
[ ! -L "$stamp" ]
[ "$(realpath -e "$stamp")" = "$stamp" ]
[ "$(stat -c '%u:%g:%a:%h' "$stamp")" = 0:0:600:1 ]
stamp_expected=$(printf 'revision=%s\nsha256=%s\nvalidation=passed' "$revision" "$new")
[ "$(cat "$stamp")" = "$stamp_expected" ]
python3 -I -c 'import os,sys; sys.exit(bool(os.listxattr(sys.argv[1],follow_symlinks=False)))' "$stamp"
[ ! -L "$(dirname "$target")" ]
python3 -I -c 'import os,stat,sys; s=os.stat(sys.argv[1]); sys.exit(s.st_uid != 0 or bool(stat.S_IMODE(s.st_mode) & 0o022))' "$(dirname "$target")"
flags_raw=$(lsattr -d "$target")
flags=$(printf '%s\n' "$flags_raw" | awk '{print $1}')
[ -n "$flags" ]
[ -z "$(printf '%s' "$flags" | tr -d -- '-e')" ]
[ "$(sha256sum "$target" | cut -d' ' -f1)" = "$old" ]
[ "$(sha256sum "$backup" | cut -d' ' -f1)" = "$old" ]
[ "$(sha256sum "$candidate" | cut -d' ' -f1)" = "$new" ]
[ -s "$candidate" ]
git -C "$repo" cat-file -e "$revision:scripts/publisher/sync"
source_hash=$(git -C "$repo" show "$revision:scripts/publisher/sync" | sha256sum | cut -d' ' -f1)
[ "$source_hash" = "$new" ]
grep -Fxq "path=$target" "$bundle/manifest.txt"
grep -Fxq "sha256=$old" "$bundle/manifest.txt"
grep -Fxq 'owner=0:0' "$bundle/manifest.txt"
grep -Fxq 'mode=0755' "$bundle/manifest.txt"
grep -Fxq 'acl=ordinary' "$bundle/manifest.txt"
grep -Fxq 'xattrs=none' "$bundle/manifest.txt"
grep -Fxq 'file_flags=none-or-extent' "$bundle/manifest.txt"
grep -Fxq 'restore=separate authorization; verify backup and manifest; restore exact bytes, ownership, mode, mtime and ordinary ACL under publisher lock; validate before publication' "$bundle/manifest.txt"
mtime=$(python3 -I -c 'import os,sys; print(os.stat(sys.argv[1],follow_symlinks=False).st_mtime_ns)' "$target")
grep -Fxq "mtime_ns=$mtime" "$bundle/manifest.txt"
python3 -I -c 'import os,sys; sys.exit(any(os.listxattr(p,follow_symlinks=False) for p in sys.argv[1:]))' "$target" "$candidate"
t=$(mktemp /usr/local/sbin/.rotom-support-sync.XXXXXXXX)
stop_publisher_timer() {
    systemctl stop rotom-support-sync.timer || printf '%s\n' 'Could not stop publisher timer' >&2
}
swap_started=0
on_signal() {
    if [ "$swap_started" -eq 1 ]; then stop_publisher_timer; fi
    exit 1
}
trap 'rm -f -- "$t"' EXIT
trap on_signal HUP INT TERM
install -o root -g root -m 0755 -- "$candidate" "$t"
[ "$(sha256sum "$t" | cut -d' ' -f1)" = "$new" ]
python3 -I -c 'import os,sys; sys.exit(bool(os.listxattr(sys.argv[1],follow_symlinks=False)))' "$t"
swap_started=1
if ! mv -fT -- "$t" "$target"; then
    stop_publisher_timer
    exit 1
fi
if [ "$(sha256sum "$target" | cut -d' ' -f1)" != "$new" ] ||
   [ "$(stat -c '%u:%g:%a:%h' "$target")" != 0:0:755:1 ]; then
    stop_publisher_timer
    exit 1
fi
swap_started=0
