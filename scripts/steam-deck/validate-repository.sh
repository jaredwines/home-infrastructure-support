#!/usr/bin/env bash

set -euo pipefail

repository_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
cd "$repository_root"

failures=0

fail() {
  printf 'FAIL: %s\n' "$*" >&2
  failures=$((failures + 1))
}

required_files=(
  .github/workflows/validate-steam-deck.yml
  devices/steam-deck/AGENTS.md
  devices/steam-deck/README.md
  skills/steam-deck/README.md
  devices/steam-deck/runbooks/README.md
  devices/steam-deck/runbooks/backup-and-restore.md
  devices/steam-deck/runbooks/common-issues.md
  devices/steam-deck/runbooks/compatibility-status.md
  devices/steam-deck/runbooks/connectivity.md
  devices/steam-deck/runbooks/coverage-matrix.md
  devices/steam-deck/runbooks/diagnostics.md
  devices/steam-deck/runbooks/flatpak.md
  devices/steam-deck/runbooks/full-system-restore.md
  devices/steam-deck/runbooks/github-access.md
  devices/steam-deck/runbooks/hardware-peripherals.md
  devices/steam-deck/runbooks/index.md
  devices/steam-deck/runbooks/non-steam-games.md
  devices/steam-deck/runbooks/power-performance.md
  devices/steam-deck/runbooks/readiness-scorecard.md
  devices/steam-deck/runbooks/remote-access.md
  devices/steam-deck/runbooks/save-data.md
  devices/steam-deck/runbooks/scenario-catalog.md
  devices/steam-deck/runbooks/steam-proton.md
  devices/steam-deck/runbooks/storage-microsd.md
  devices/steam-deck/runbooks/sudo-access.md
  devices/steam-deck/runbooks/support-session-record-template.md
  devices/steam-deck/runbooks/support-session.md
  devices/steam-deck/runbooks/triage.md
  devices/steam-deck/runbooks/updates-boot.md
  devices/steam-deck/runbooks/verification.md
  scripts/steam-deck/check-compatibility-status.py
  scripts/steam-deck/check-runbook-structure.py
  scripts/steam-deck/check-scenario-coverage.py
  scripts/steam-deck/collect-diagnostics.sh
  scripts/steam-deck/list-non-steam-shortcuts.py
  scripts/steam-deck/sanitize-diagnostics.py
  scripts/steam-deck/summarize-diagnostics.py
  scripts/steam-deck/test-support-tools.sh
  scripts/steam-deck/validate-artwork.py
  scripts/steam-deck/validate-markdown-links.py
  scripts/steam-deck/validate-repository.sh
  scripts/steam-deck/README.md
  devices/steam-deck/steam/README.md
  devices/steam-deck/steam/add-non-steam-game-and-artwork-guide.md
  devices/steam-deck/steam/artworks/README.md
  tests/fixtures/steam-deck/diagnostics-sensitive.txt
)

for required_file in "${required_files[@]}"; do
  [[ -f "$required_file" ]] || fail "missing required file: $required_file"
done

retired_root='/home/deck/Documents/'
retired_root+='codex-steamdeck-support'
if grep -RIl --exclude-dir=.git --exclude=AGENTS.md "$retired_root" . | grep -q .; then
  fail 'repository contains the retired project path'
fi

if grep -RIEIl --exclude-dir=.git \
  'BEGIN ([A-Z0-9]+ )?PRIVATE KEY|github_pat_[A-Za-z0-9_]+|gh[opurs]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}' \
  devices/steam-deck scripts/steam-deck skills/steam-deck tests/fixtures/steam-deck | grep -q .; then
  fail 'repository contains text matching a common secret pattern'
fi

python3 -B scripts/steam-deck/check-runbook-structure.py ||
  fail 'runbook structure validation failed'

python3 -B scripts/steam-deck/check-compatibility-status.py ||
  fail 'compatibility status validation failed'

python3 -B scripts/steam-deck/check-scenario-coverage.py ||
  fail 'scenario coverage validation failed'

python3 -B scripts/steam-deck/validate-markdown-links.py ||
  fail 'Markdown link validation failed'

python3 -B scripts/steam-deck/validate-artwork.py ||
  fail 'artwork content validation failed'

python3 -B scripts/steam-deck/list-non-steam-shortcuts.py --self-test ||
  fail 'non-Steam shortcut inspector self-test failed'

bash scripts/steam-deck/test-support-tools.sh ||
  fail 'support-tool tests failed'

git diff --check ||
  fail 'working-tree whitespace validation failed'

git diff --cached --check ||
  fail 'staged whitespace validation failed'

for shell_script in scripts/steam-deck/*.sh; do
  bash -n "$shell_script" || fail "$shell_script has invalid shell syntax"
done

for python_script in scripts/steam-deck/*.py; do
  python3 -B -c 'import ast, pathlib, sys; ast.parse(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"), filename=sys.argv[1])' "$python_script" ||
    fail "$python_script has invalid Python syntax"
done

if ((failures > 0)); then
  printf '%d validation check(s) failed.\n' "$failures" >&2
  exit 1
fi

printf 'HIS Steam Deck validation passed.\n'
