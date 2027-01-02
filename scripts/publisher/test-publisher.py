#!/usr/bin/env python3
import json
import pathlib
import subprocess
import tempfile

publisher = pathlib.Path(__file__).resolve().parent
builder = publisher / 'build-input.py'
sync = (publisher / 'sync').read_text(encoding='utf-8')
assert 'remote=https://github.com/jaredwines/home-infrastructure-support.git' in sync
assert 'legacy_paths = {' in sync
assert "'runbook/00-Rotom-Change-Log.md': 'devices/rotom/runbooks/00-Rotom-Change-Log.md'" in sync
assert "'runbook/09-RS-Change-History.md': 'history/rs-change-history.md'" in sync
assert 'archived_paths = {' in sync
assert "'internals/agents/README.md': 'history/rs-published-pages/internals/agents/README.md'" in sync
assert 'staged_resources = {' in sync
assert "'internals/tooling/pve-recovery/ONLINE-COMMAND.txt': 'history/pve-recovery-source/ONLINE-COMMAND.txt'" in sync
assert 'staged_raw_pointers = {' in sync
assert "'guide/PVE-Bootstrap': 'history/pve-recovery-source/PVE-Recovery-Online-and-USB-Methods.md'" in sync
assert "'guide/pve-bootstrap': 'history/pve-recovery-source/PVE-Recovery-Online-and-USB-Methods.md'" in sync
for name in ('ONLINE-COMMAND.txt', 'START-HERE.txt'):
    pointer = publisher.parent.parent / 'devices' / 'pve' / 'runbooks' / name
    text = pointer.read_text(encoding='utf-8').lower()
    assert 'unverified historical material' in text and 'not a current' in text
failure_start = sync.index('if [ "$ready" -ne 1 ]; then')
failure_end = sync.index('\nfi\n', failure_start) + len('\nfi\n')
failure_branch = sync[failure_start:failure_end]
assert 'mv "$backup" "$base/site"' in failure_branch
cleanup = sync.index('rm -rf -- "$backup"', failure_end)
success = sync.index('temporary previous-site copy removed after readiness check', cleanup)
assert sync.count('rm -rf -- "$backup"') == 1
assert failure_end == cleanup < success

with tempfile.TemporaryDirectory() as directory:
    root = pathlib.Path(directory)
    repo, stage = root / 'repo', root / 'stage'
    repo.mkdir()
    subprocess.run(['git', 'init', '-q', str(repo)], check=True)
    files = {
        'README.md': '# Home\n[Architecture](architecture/)\n',
        'governance.md': '# Governance\n',
        'architecture/README.md': '# Architecture\n',
        'architecture/Rotom-Architecture-Diagram.md': '# Diagram\n',
        'architecture/Rotom-Architecture-System.md': '# System\n',
        'architecture/topic.md': '# Architecture Topic\n',
        'AGENTS.md': '# HIS Instructions\n',
        'devices/rotom/README.md': '# Rotom\n',
        'history/rs-archive/Rotom-Support-Overview.md': '# Archived Rotom Overview\n',
        'devices/rotom/runbooks/README.md': '# Device Docs\n',
        'devices/rotom/runbooks/index.md': '# Index\n',
        'devices/rotom/runbooks/topic.md': '# Topic Title\n[Script](../../../tools/script)\n',
        'devices/rotom/guide/README.md': '# Rotom Guide\n',
        'devices/rotom/guide/Editing-Docker-Compose.md': '# Compose Guide\n',
        'devices/pve/runbooks/PVE-Recovery-Online-and-USB-Methods.md': '# PVE recovery pointer\n',
        'history/pve-recovery-source/PVE-Recovery-Online-and-USB-Methods.md': '# PVE Recovery\n',
        'history/pve-recovery-source/PVE-and-Rotom-Total-Loss-Recovery.md': '# PVE and Rotom recovery\n',
        'history/pve-recovery-source/README.md': '# PVE Source Archive\n',
        'history/pve-recovery-source/tooling-README.md': '# Tooling history\n',
        'history/pve-recovery-source/ONLINE-COMMAND.txt': 'online recovery source\n',
        'history/pve-recovery-source/START-HERE.txt': 'start here source\n',
        'devices/pve/runbooks/README.md': '# PVE Recovery Materials\n',
        'devices/pve/runbooks/ONLINE-COMMAND.txt': 'UNVERIFIED HISTORICAL SOURCE: do not execute as current guidance.\n',
        'devices/pve/runbooks/START-HERE.txt': 'UNVERIFIED HISTORICAL SOURCE: not a current checklist.\n',
        'devices/README.md': '# Devices\n',
        'devices/rotom/runbooks/00-Rotom-Change-Log.md': '# Change Log\n',
        'devices/rotom/runbooks/02-Docker-Services.md': '# Docker\n',
        'devices/nas/runbooks/storage-and-mounts.md': '# Storage\n',
        'runbooks/maintenance.md': 'No heading\n',
        'runbooks/disaster-recovery.md': '# Recovery\n',
        'runbooks/networking.md': '# Networking\n',
        'runbooks/backup-and-restore.md': '# Backup\n',
        'runbooks/users-and-permissions.md': '# Users\n',
        'history/rs-change-history.md': '# History\n',
        'history/change-log.md': '# Change History\n',
        'history/rs-archive/README.md': '# RS Archive\n',
        'history/rs-published-pages/README.md': '# Archived Pages\n',
        'history/rs-published-pages/AGENTS.md': '# Archived Root Instructions\n',
        'history/rs-published-pages/internals/agents/README.md': '# Archived Agent Notes\n',
        'history/rs-published-pages/internals/agents/rotom-global-AGENTS.md': '# Archived Global Instructions\n',
        'history/rs-published-pages/internals/tooling/pve-recovery/tests/README.md': '# Archived Recovery Tests\n',
        'devices/rotom/directory-tree.txt': 'rotom tree\n',
        'skills/his/SKILL.md': '# HIS Skill\n',
        'scripts/README.md': '# Scripts\n',
        'scripts/publisher/README.md': '# Publisher\n',
        'scripts/tooling/README.md': '# Tooling\n',
        'scripts/pve-recovery/README.md': '# Recovery tooling\n',
        'scripts/repository/README.md': '# Repository tooling\n',
        'scripts/rotom-compose/README.md': '# Compose tooling\n',
        '.hidden': 'hidden text\n',
        'tools/script': '#!/bin/sh\nscript\n',
        'tools/check.py': 'print(1)\n',
        'tools/run.sh': 'echo ok\n',
        'tools/executable': 'data\n',
        'tools/update.service': '[Service]\n',
        'tools/update.timer': '[Timer]\n',
        'tools/update.socket': '[Socket]\n',
        'binary.bin': b'\x00\xff',
        '.gitignore': 'ignored rule\n',
        '.github/workflows/check.yml': 'workflow\n',
    }
    for name, contents in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(contents if isinstance(contents, bytes) else contents.encode())
    (repo / 'tools/executable').chmod(0o755)
    subprocess.run(['git', '-C', str(repo), 'add', '.'], check=True)
    # Simulate ACL masks changing traditional group execute bits after the index
    # was written. Publication must use the Git-tracked executable contract.
    for name in files:
        path = repo / name
        path.chmod(path.stat().st_mode | 0o010)
    (repo / 'tools/executable').chmod(0o644)
    for asset in ('diagram-expand.js', 'diagram-expand.css.js'):
        target = repo / 'scripts/publisher' / asset
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((publisher / asset).read_bytes())
    subprocess.run(['python3', str(builder), str(repo), str(stage)], check=True)
    nav = json.loads((stage / 'mkdocs.yml').read_text())['nav']
    views = json.loads((stage / 'manifest.json').read_text())
    excluded = {'.gitignore', '.github/workflows/check.yml', 'tools/script',
                'tools/check.py', 'tools/run.sh', 'tools/executable',
                'tools/update.service', 'tools/update.timer', 'tools/update.socket'}
    assert set(views) == set(files) - excluded
    assert all(not (stage / 'docs' / name).exists() for name in excluded)
    conflict_readme = 'devices/rotom/runbooks/README.md'
    conflict_readme_view = stage / 'docs' / views[conflict_readme]
    assert not (stage / 'docs' / conflict_readme).exists()
    assert conflict_readme_view.is_file()
    assert 'Device Docs' in conflict_readme_view.read_text(encoding='utf-8')

    def leaves(items):
        for entry in items:
            for value in entry.values():
                yield from leaves(value) if isinstance(value, list) else [value]

    assert sorted(leaves(nav)) == sorted(views.values())
    config = json.loads((stage / 'mkdocs.yml').read_text())
    assert config['site_name'] == 'Home Infrastructure Support'
    assert {'name': 'mermaid', 'class': 'mermaid'} in config['markdown_extensions'][0]['pymdownx.superfences']['custom_fences']
    assert config['extra_javascript'] == ['assets/rotom-diagrams/diagram-expand.js']
    assert config['extra_css'] == ['assets/rotom-diagrams/diagram-expand.css']
    assert (stage / 'docs/assets/rotom-diagrams/diagram-expand.js').is_file()
    assert [next(iter(entry)) for entry in nav] == [
        'Home', 'Governance', 'Architecture', 'Devices', 'Runbooks',
        'History', 'Skills', 'Scripts', 'Repository',
    ]
    home = (stage / 'docs/index.md').read_text()
    assert '[Architecture](architecture/README.md)' in home
    assert not (stage / 'docs/README.md').exists()
    assert (stage / 'docs' / views['architecture/README.md']).read_text() == files['architecture/README.md']
    topic = (stage / 'docs' / views['devices/rotom/runbooks/topic.md']).read_text()
    assert '[Script](' not in topic and 'Script' in topic
    assert '/raw/binary.bin' in (stage / 'docs' / views['binary.bin']).read_text()
    staged_page = (stage / 'docs' / views['history/pve-recovery-source/ONLINE-COMMAND.txt']).read_text()
    assert 'UNVERIFIED HISTORICAL PVE RECOVERY SOURCE' in staged_page
    features = config['theme']['features']
    assert 'navigation.tabs' in features and 'toc.follow' in features

    subprocess.run(['git', '-C', str(repo), '-c', 'user.name=Publisher Test',
                    '-c', 'user.email=publisher-test@example.invalid',
                    'commit', '-qm', 'fixture'], check=True)
    site = root / 'site'
    site.mkdir()
    for page in views.values():
        path = pathlib.PurePosixPath(page)
        output = site / path.parent / 'index.html' if path.name in ('index.md', 'README.md') else site / path.with_suffix('') / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text('<html>fixture</html>', encoding='utf-8')
    marker = 'python3 - "$repo" "$stage/mkdocs.yml" "$site" <<\'PY\'\n'
    start = sync.index(marker) + len(marker)
    end = sync.index('\nPY\nprintf', start)
    subprocess.run(['python3', '-', str(repo), str(stage / 'mkdocs.yml'), str(site)],
                   input=sync[start:end], text=True, check=True)
    old_raw = site / 'raw/runbook/02-Docker-Services.md'
    new_raw = site / 'raw/devices/rotom/runbooks/02-Docker-Services.md'
    assert old_raw.read_bytes() == new_raw.read_bytes()
    archived_raw = site / 'raw/internals/agents/README.md'
    archived_target = site / 'raw/history/rs-published-pages/internals/agents/README.md'
    assert archived_raw.read_bytes() == archived_target.read_bytes()
    for name in ('ONLINE-COMMAND.txt', 'START-HERE.txt'):
        legacy_raw = site / 'raw/internals/tooling/pve-recovery' / name
        pointer_raw = site / 'raw/devices/pve/runbooks' / name
        archive_raw = site / 'raw/history/pve-recovery-source' / name
        assert legacy_raw.read_bytes() == pointer_raw.read_bytes()
        assert b'UNVERIFIED HISTORICAL SOURCE' in legacy_raw.read_bytes()
        assert archive_raw.read_bytes() == files['history/pve-recovery-source/' + name].encode()
        assert legacy_raw.read_bytes() != archive_raw.read_bytes()
    redirect = site / 'guide/PVE-Bootstrap/index.html'
    assert '/history/pve-recovery-source/PVE-Recovery-Online-and-USB-Methods/' in redirect.read_text()
    for name in ('ONLINE-COMMAND.txt', 'START-HERE.txt'):
        old_page = ('internals/tooling/pve-recovery/' + name).encode().hex()
        redirect_page = site / '__repository_files__' / old_page / 'index.html'
        archive_page = views['history/pve-recovery-source/' + name]
        archive_route = '/' + pathlib.PurePosixPath(archive_page).with_suffix('').as_posix().strip('/') + '/'
        assert 'url=' + archive_route in redirect_page.read_text()
    archived_page = site / 'internals/agents/index.html'
    assert '/history/rs-published-pages/internals/agents/' in archived_page.read_text()
    assert (site / 'runbook/00-Rotom-Change-Log/index.html').is_file()

    (repo / 'link').symlink_to('README.md')
    subprocess.run(['git', '-C', str(repo), 'add', 'link'], check=True)
    bad = subprocess.run(['python3', str(builder), str(repo), str(root / 'bad')], capture_output=True)
    assert bad.returncode != 0, 'symlinks must stop publication'

print('HIS publisher source-selection tests passed')
