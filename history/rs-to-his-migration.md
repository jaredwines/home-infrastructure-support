# RS-to-HIS Migration Record

## Staged transfer from RS commit `2b8d4d4`

GitHub identity verification on 2026-12-29 confirms RS is `jaredwines/rotom-support` (repository ID `1390601496`) at source commit `2b8d4d454794e8cf024d74c4cab092cefb4177cd`. HIC is `jaredwines/home-infrastructure-compose` (repository ID `1427692148`) and contains the reviewed Compose source formerly called RC; the prior `rotom-compose` URL redirects to this repository. The former empty HIC repository (ID `1514984455`) is deleted. The initial candidate branch `codex/rs-to-his-docs-2b8d4d4` was merged to HIS `main` by PR #4 at `caa6e69b1d2cd136cccd78d192067e39d292bcf4`. PR #5 refreshed the HIS copies of RS documents 02 and 09 from RS `main` at `eb5f3748b00a4027345d54387a4775265d270c6d`; it was merged at HIS commit `7d0a1f88b95abca9386c7a1fb7992946d6ba0d0d` on 2026-12-30. The original 25-document transfer and pinned RS source snapshot remain intact. Each copied Markdown file carries a staged-migration notice; links to source tooling that is not transferred are pinned to the RS source commit.

### Transfer status as of 2026-12-30

- **Verified source:** Before publisher cutover, RS `main` was at `eb5f3748b00a4027345d54387a4775265d270c6d` and `rs check` passed. The publisher cutover is recorded at `a5a286bc5b7bb00ee237472a87b711b194587a6a`; the latest verified RS `main` is `77309e108443357fd63e2ef4fd5a33eac18b0899`, which records the active Caddy CLI source and public Semaphore route. Post-push `rs check` passed with the clean checkout matching `origin/main`.
- **Verified mapping:** All 25 source paths from the baseline and all 25 HIS destinations exist. At RS `main` revision `eb5f3748b00a4027345d54387a4775265d270c6d`, only `runbook/02-Docker-Services.md` and `runbook/09-RS-Change-History.md` had changed since the baseline; their HIS copies were refreshed in PR #5, and the other 23 mapped source documents were unchanged at that checked revision. Later, RS commit `a5a286bc5b7bb00ee237472a87b711b194587a6a` changed six mapped files: `README.md`, `internals/publisher/README.md`, `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/06-Maintenance-and-Automation.md`, and `runbook/09-RS-Change-History.md`. This refresh updates the five mapped HIS counterparts for the RS changes in that commit: `devices/rotom/README.md`, `devices/rotom/runbooks/00-Rotom-Change-Log.md`, `devices/README.md`, `runbooks/maintenance.md`, and `history/rs-change-history.md`. Their staged notices, mapping-specific links, and non-authoritative status remain. `scripts/publisher/README.md` was separately revised to document active publisher state rather than mirror the RS publisher README. RS commit `fde9c8fc8734eb816802ff63753a04e7a52df252` then changed RS runbooks 02, 07, and 09 for the PVE Ansible key restriction; the current staged copies now carry that verified status. RS `main` was refreshed at `77309e108443357fd63e2ef4fd5a33eac18b0899` on 2026-12-30; five mapped HIS copies were refreshed in this migration update.
- **Verified links:** The staged candidate passed a relative-link and anchor scan across 24 mapped Markdown files with no missing targets or unresolved anchors. `git diff --check` passed. The GitHub rendered view of the Docker runbook was inspected; GitHub did not expose rendered content for the 645 KB change-history file, so that preview remains unverified.
- **HIA policy follow-up:** HIA PR #4 updated `AGENTS.md` and `README.md` to record `restrict` on the PVE Ansible target key and the unchanged host-wide SSH policy; it merged at `3b3c29ab256117fd32031008b025b4457fac620c` on 2026-12-30. HIA recovery and Compose deployment remain fail-closed.
- **HIA recovery-source migration:** HIA PR #5 merged at HIA main `278b0cccadbf7b0dccf835fd0a9b52bcb1c48139` after all 12 HIA-adapted synthetic test scripts passed. It stages 15 implementation files and the tests in the planned HIA directories, marked dormant. The launcher, verified source archive and operator handouts still belong to the RS release. No recovery bundle was built, no recovery was run, and the USB was not changed. Source staging does not activate recovery or transfer authority.
- **Authority:** This remains a staged documentation transfer. RS remains the operational authority for Rotom, Gateway, NAS and PVE, and SS remains the authority for Steam Deck. The support-site publisher cutover is recorded below; it changed the published documentation source but did not transfer operational procedure authority.

### File mapping

| Source at the baseline commit | HIS destination |
| --- | --- |
| `README.md` | `devices/rotom/README.md` |
| `architecture/README.md` | `architecture/README.md` |
| `architecture/Rotom-Architecture-Diagram.md` | `architecture/Rotom-Architecture-Diagram.md` |
| `architecture/Rotom-Architecture-System.md` | `architecture/Rotom-Architecture-System.md` |
| `guide/README.md` | `devices/rotom/guide/README.md` |
| `guide/Editing-Docker-Compose.md` | `devices/rotom/guide/Editing-Docker-Compose.md` |
| `guide/PVE-Recovery-Online-and-USB-Methods.md` | `devices/pve/runbooks/PVE-Recovery-Online-and-USB-Methods.md` |
| `guide/PVE-and-Rotom-Total-Loss-Recovery.md` | `runbooks/disaster-recovery.md` |
| `runbook/README.md` | `devices/rotom/runbooks/README.md` |
| `runbook/00-Rotom-Change-Log.md` | `devices/rotom/runbooks/00-Rotom-Change-Log.md` |
| `runbook/01-Rotom-Server-Inventory.md` | `devices/README.md` |
| `runbook/02-Docker-Services.md` | `devices/rotom/runbooks/02-Docker-Services.md` |
| `runbook/03-Network-and-Domains.md` | `runbooks/networking.md` |
| `runbook/04-NAS-and-Storage.md` | `devices/nas/runbooks/storage-and-mounts.md` |
| `runbook/05-Backup-and-Restore.md` | `runbooks/backup-and-restore.md` |
| `runbook/06-Maintenance-and-Automation.md` | `runbooks/maintenance.md` |
| `runbook/07-Users-and-Permissions.md` | `runbooks/users-and-permissions.md` |
| `runbook/08-Rotom-Directory-Tree.txt` | `devices/rotom/directory-tree.txt` |
| `runbook/09-RS-Change-History.md` | `history/rs-change-history.md` |
| `internals/README.md` | `scripts/README.md` |
| `internals/publisher/README.md` | `scripts/publisher/README.md` |
| `internals/tooling/README.md` | `scripts/tooling/README.md` |
| `internals/tooling/pve-recovery/README.md` | `scripts/pve-recovery/README.md` |
| `internals/tooling/repository/README.md` | `scripts/repository/README.md` |
| `internals/tooling/rotom-compose/README.md` | `scripts/rotom-compose/README.md` |

The RS root `AGENTS.md`, `internals/agents/README.md` and `internals/agents/rotom-global-AGENTS.md` were not copied as active HIS instruction files. Their applicable authority and safety boundaries are summarized in the new HIS root `AGENTS.md` and `governance.md`; the complete RS sources remain in the `rotom-support` repository. Documentation READMEs moved, but their associated scripts, service units and tests did not.

### Not included in this stage

- HIC/RC Compose files or the live `/srv/rotom/stacks/` working tree.
- SS documentation, scripts, assets or fixtures.
- Authority cutover, source deletion, repository archival, host changes or service lifecycle actions.

### Remaining tracked RS implementation and support files

The original 25-document transfer left 52 RS implementation, test, asset, or metadata files outside that stage. The inventory below was rechecked against RS `main` at `383206014d30f65c27d73e668dc1061bf2973182` on 2026-12-30. Ported files and remaining gates are identified per area; a source copy alone does not replace or verify an installed tool.

| RS area | Files outside the 25-document transfer | Assigned destination and completion gate |
| --- | ---: | --- |
| `internals/publisher/` | 9 | **Already ported and active in HIS.** Keep the RS publisher snapshot and exact rollback copies through a separate retention and cleanup decision. |
| `internals/tooling/pve-recovery/` | 30 | **Merged to HIA main at `278b0cccadbf7b0dccf835fd0a9b52bcb1c48139`** under `recovery/pve-recovery/` and `tests/pve-recovery/`, based on RS `383206014d30f65c27d73e668dc1061bf2973182`. All 12 HIA-adapted synthetic tests pass. This is a dormant mirror: the current online release and USB builder remain RS-based, the recovery playbook stays fail-closed, and recovery media is unchanged. **HIS keeps the procedures and offline operator guidance.** Before RS retirement, migrate and review the release boundary, verify bundle assembly and offline inputs, rehearse online handoff and isolated recovery, and preserve independently available recovery resources. |
| `internals/tooling/repository/` | 7 | **Adapted for HIS at `scripts/repository/`.** The HIS helper is read-only: `path`, `status`, `check`, `diff`, and bounded `log`. Its isolated fixture covers repository identity, branch/upstream, dirty-state refusal, current-main checks, and unsupported mutating commands. `check` runs the publisher validation. There are no pull, commit, or push commands because HIS changes use the authorized branch and pull-request workflow. The RS `rs`/`rr` commands and RS-specific validators stay with RS; the installed `rs` command is unchanged. |
| `internals/tooling/rotom-compose/` | 2 | **Copied into HIS `scripts/rotom-compose/` at RS `eef117d5e6d2b92dfd113776ac00cc0b521797a1`.** The wrapper and rejection test match their RS source; HIC remains Compose configuration. A read-only review confirmed the active RC checkout uses the installed helper and sudo rule, so keep them unchanged. Keep credentials outside Git. |
| RS root and agent metadata | 4 | **HIS owns active project instructions and governance.** Review `.gitignore` and adopt only relevant HIS-specific patterns. Keep superseded RS agent snapshots as historical evidence where useful; they are not active HIS instructions. |

These assignments do not transfer operating authority or change live systems. The HIS repository helper and RC credential wrapper are source-only adaptations; neither installs or replaces active RS commands or the live RC credential bridge. Until a separate cutover is accepted, current RS remains the operating reference, RS remains the repository workflow for RS changes, and HIA recovery remains fail-closed. Before RS retirement, review and accept HIS procedures, migrate and verify HIA recovery implementation, and preserve recovery and publisher rollback until their retention gates are accepted.

### Live publisher baseline checked 2026-12-30

- Rotom's `rs check` passed. RS `main` is clean and matches GitHub at `eb5f3748b00a4027345d54387a4775265d270c6d`.
- The root-owned deployment clone at `/srv/rotom/appdata/platform/mkdocs-rr/repository` is clean on `main`, tracks `origin/main`, and uses the expected RS GitHub origin. Its HEAD and the site's `.repository-commit` marker both match the verified RS revision.
- The synchronization timer is active; the last one-shot service run exited successfully. The local published site returned HTTP 200.
- The installed `build-input.py` and both systemd unit files match the tracked RS sources. The installed `/usr/local/sbin/rotom-support-sync` differs only by omission of the two PVE Bootstrap redirect entries. RS records this live difference in [document 06](https://github.com/jaredwines/rotom-support/blob/eb5f3748b00a4027345d54387a4775265d270c6d/runbook/06-Maintenance-and-Automation.md); any publisher port must preserve those redirects.
- This read-only pass did not run a candidate `--validate-only` build or exercise rollback; the successful one-shot exit does not prove either. Verify the HIS candidate build, rollback path, public HTTPS route, and representative links before a source switch.
- These read-only checks establish the current RS publisher baseline. They do not establish an HIS publisher, verify the public HTTPS route or client behavior, or authorize a source switch. No publisher, site, unit, timer, or client was changed.

### HIS publisher candidate prepared 2026-12-30

- Ported the nine remaining publisher implementation/support files from RS `eb5f3748b00a4027345d54387a4775265d270c6d` into `scripts/publisher/`. The candidate sync source points to HIS `main`; the installed Rotom publisher and source selection are unchanged.
- The current RS publisher exposes 31 tracked files. The candidate maps the 25 transferred documents, preserves three additional published RS pages as marked history, stages `ONLINE-COMMAND.txt` and `START-HERE.txt` as PVE runbook resources, and serves the new HIS `AGENTS.md` at the matching root route. It preserves the old page and raw paths for moved files and the PVE Bootstrap aliases.
- Archived RS instruction pages carry the pinned source revision and a notice that they are not active HIS policy. The two PVE text resources remain byte-for-byte copies; their generated site pages identify them as staged RS material. The PVE runbook README records the authority and rehearsal limits.
- `python3 scripts/publisher/test-publisher.py` passed, including the embedded raw-path and redirect checks. `python3 scripts/publisher/preview-site.py --sudo-docker` passed without MkDocs warnings. `sh -n` passed for the publisher scripts and `git diff --check` passed.
- The publisher was installed and cut over on 2026-12-30 at HIS `main` revision `95fbbe101addb8d39cf9064da3090a046582d6b3`. The host `--validate-only` run, full publish, rollback-copy checks, public HTTPS route, and representative page/raw checks passed. See the verified cutover section below. The site-source switch did not transfer operational authority from RS.


### Verified live HIS publisher cutover 2026-12-30

- With approval, Rotom's scheduled publisher source was switched from RS to HIS `main` at `95fbbe101addb8d39cf9064da3090a046582d6b3`. The separate root-owned deployment clone is clean on `main` with the expected HIS origin. The active sync script, builder and systemd units match the HIS sources.
- The host `--validate-only` build passed before the full publish. The published site marker matches the HIS revision. The five-minute timer is enabled and active; a systemd one-shot check completed successfully.
- Local `127.0.0.1:8082` and public `https://support.rotom.casa/` returned HTTP 200. The new Docker and PVE pages, prior RS runbook and PVE Bootstrap aliases, archived agent page, `/AGENTS/`, and `/raw/AGENTS.md` returned HTTP 200 with expected content. The old/new Docker runbook raw aliases and PVE `ONLINE-COMMAND.txt` raw aliases were byte-identical.
- The previous RS clone remains at `/srv/rotom/appdata/platform/mkdocs-rr/repository.rs-before-his-20261230`. A root-only rollback directory at `/root/rollback/his-publisher-cutover-20261230` retains byte-verified copies of the previous site, publisher, builder, and systemd units. HIS's isolated publisher test checked rollback ordering; no production failure was injected and no live rollback was required.
- RS commit `a5a286bc5b7bb00ee237472a87b711b194587a6a` records the cutover, updates the portal source description and states that RS remains the operating reference pending separate acceptance of the staged HIS procedures. HIA, HIC, SS and CRIF were not changed.
- **Still outstanding:** Review and accept HIS's operational procedures separately before transferring authority. Keep RS and exact rollback copies available while the assigned HIA recovery implementation and HIS repository tooling are migrated and verified; complete the HIC credential-helper review before replacing its installed source.

### HIS authority references synchronized after publisher port

- On 2026-12-30, corrected the HIS root instructions, project system, governance and README to identify `2b8d4d454794e8cf024d74c4cab092cefb4177cd` as the initial transfer baseline, record the later refresh of RS runbooks 02 and 09 from `eb5f3748b00a4027345d54387a4775265d270c6d`, and route current server operations to RS `main`.
- At the time PR #9 merged, the candidate was not installed; the live source-switch gates remained outstanding. The verified cutover is recorded below.

Until the transition is accepted, the staged copies are review material and current RS/SS sources retain operational authority. HIA remains the implementation repository; its current recovery and Compose deployment entry points remain fail-closed.


### RS documentation refresh at `77309e1` on 2026-12-30

- **Verified source:** RS `main` commit `77309e108443357fd63e2ef4fd5a33eac18b0899` was pushed through the guarded `rs` workflow; post-push `rs check` confirmed a clean checkout matching `origin/main`.
- **Refreshed copies:** HIS's staged copies of RS runbooks 01, 02, 03, 06, and 09 now include the current source changes with mapping-specific links and staged notices. The source records the public Semaphore route and active Caddy CLI route workflow. The RS-only structural test update remains in RS; the HIS repository helper has its own isolated tests.
- **Validation:** `test-rr-runbooks`, `test-rs-docs`, `rs lint`, and `git diff --check` passed for the RS update. HIS validation passed: all five isolated `his-repo.py` tests, publisher source-selection tests, the Docker-based site preview without warnings or publication, and `git diff --check`.
- **Authority:** These refreshed copies remain staged migration material. RS remains authoritative for Rotom, Gateway, NAS, and PVE; the PVE recovery USB is still unavailable for verification, and fresh-hardware recovery remains untested.

### HIS repository tooling adaptation prepared 2026-12-30

- Added `scripts/repository/his-repo.py` as a HIS-specific, read-only helper for `path`, `status`, `check`, `diff`, and `log`. It validates the exact HIS remote and main/upstream identity; `check` also requires a clean checkout, freshly matching `origin/main`, required tracked files, no tracked `.DS_Store`, and a passing publisher test.
- Added an isolated synthetic Git fixture. Five tests passed, including clean-current checks, dirty and wrong-identity rejection, local-versus-origin mismatch, and confirmation that pull/commit/push commands are unsupported. Python compilation and `git diff --check` passed.
- This adapts the HIS workflow rather than copying RS's direct mutation commands. It has not been installed on Rotom and does not replace the active `rs` or `rr` commands. RS remains authoritative for RS changes and operations.

### RS documentation refresh at `eef117d` on 2026-12-30

- **Verified source:** RS `main` is `eef117d5e6d2b92dfd113776ac00cc0b521797a1`; the current Caddy and public Semaphore route remain in place, and Semaphore TOTP and recovery are disabled while password authentication remains required.
- **Refreshed copies:** HIS's staged copies of RS runbooks 01, 02, 03, 07, and 09 now carry the eef source changes. The root README and project-system point to current RS `main`. RS remains the operational authority.
- **Validation:** Five HIS repository-helper tests, six credential-bridge rejection cases, publisher source-selection tests, the Docker-based site preview without warnings or publication, and `git diff --check` passed.
- **Outstanding:** The staged HIS procedures still need separate review and acceptance. HIA recovery remains fail-closed; the PVE recovery USB is not attached for verification, and a fresh-hardware recovery remains untested. The pre-existing local RS checkout has separate uncommitted HIC/HIA draft documentation changes that were preserved.

### HIC credential-helper source and current-use review 2026-12-30

- **Source port:** Copied the non-secret root wrapper and isolated rejection test into `scripts/rotom-compose/` from RS `main` commit `eef117d5e6d2b92dfd113776ac00cc0b521797a1`. The wrapper SHA-256 is `704e6a6f1c936611b184486119aa1c8cd8fd129f05fef1ebc664ea07690151e2`; the test remains a source-only copy. No credential was read or displayed.
- **Read-only host review:** The installed `/usr/local/sbin/ai-rotom-rc-credential` is `root:root` mode `0755` and matches the tracked RS source hash. `/etc/sudoers.d/ai-rotom-rc` is `root:root` mode `0440`, and `visudo -cf` passed; its no-argument rule permits the exact installed wrapper. The active `/srv/rotom/stacks` checkout's local `credential.helper` invokes that wrapper through `sudo -n`. The separate `/home/jared/home-infrastructure-compose` checkout has no local helper configured. The existing bridge is still needed by the active RC Git credential workflow.
- **Validation and boundary:** The installed helper and sudoers rule were not changed, and no token request, RC Git operation, or service action was run. The copied rejection test rejects malformed requests without obtaining a credential. It does not install the wrapper or transfer operational authority from RS.


### RS documentation refresh at `c5de58b` on 2026-12-30

- **Verified source:** RS `main` is `c5de58b15f46858d34c7ed0a369a912f6dd77574`; post-push `rs check` passed with a clean checkout matching GitHub. HIC `main` is `574dd0a29e0e25e9f63135028c1b8e2399c31c72`, HIC PR #1 is open/draft at `1944f6277c355fb44ab61772a5fc92d86cb0d999`, and HIA PR #3 is open/draft at `4611c24cbfa0868e719068c51eea48d03f6ddaaa`. Both drafts are reported mergeable.
- **Refreshed copies:** Updated HIS's staged RS runbook 02 and directory tree from the current RS source, added the current RS change-history entry, and advanced README and project-system source pins. HIA PR #3's map is aligned to the 28-file HIC draft head. The HIC and HIA PR bodies were refreshed to the current source revisions; neither default branch was changed.
- **Validation:** The RS runbook, document, and lint checks passed. The HIA draft's 15 standard-library tests passed, and its 28 mapped source files were verified against the HIC candidate. HIS's five repository-helper tests and publisher source-selection test passed. The isolated MkDocs preview passed with the pinned image and no warnings or publication; rendered text checks confirmed the new source pins on the root, Docker runbook, and history pages. `git diff --check` passed.
- **Authority and gates:** The staged copies remain non-authoritative; current RS remains the operating reference. HIA recovery remains fail-closed. The PVE recovery USB is not attached, fresh-hardware recovery is untested, and the exact HIC source checkout and installed 27-file map remain unchanged. No live Compose, account, service, or publisher change occurred.


### RS documentation refresh at `f8415ed` on 2026-12-30

- **Verified source:** RS `main` is `f8415eda9f36c4a2e04baa4a4229f16671739a68`; `rs check` passed with a clean checkout matching GitHub. The commit changes RS runbooks 02 and 09 only.
- **Refreshed copies:** Updated HIS's staged Semaphore task evidence in runbook 02 and the current history entry in runbook 09. Advanced the RS provenance pins in README, project-system, both staged source notices, and this migration record. The runbook 08 directory tree remains current at RS `c5de58b15f46858d34c7ed0a369a912f6dd77574` because RS document 08 did not change in `f8415ed`.
- **Evidence:** Public Semaphore password login succeeded after TOTP and recovery were disabled. Tasks 5 (PVE), 6 (Gateway), and 7 (NAS) each completed six successful tasks with `changed=0`, `unreachable=0`, and `failed=0`; strict checks found no remaining target-side Ansible temporary entries. All three used HIA `main` at `3b3c29ab256117fd32031008b025b4457fac620c`, the production inventory, the reviewed information playbook, and their fixed one-host limits. No HIA or HIC source or configuration was changed.
- **Authority and gates:** HIS remains staged documentation; RS remains the operating authority. HIA recovery and Compose deployment remain fail-closed. The recovery USB is absent, fresh-hardware recovery is untested, and the live HIC source checkout and installed 27-file map remain unchanged.


### HIS mapped-document source audit and refresh 2026-12-30

- Compared mapped RS sources from the original transfer baseline through RS `main` `383206014d30f65c27d73e668dc1061bf2973182` and checked the staged source notices.
- Found three items to correct: `devices/README.md` already carried the HIC URL change but its source notice stopped at RS `eef117d`; refreshed the notice through RS `02611daacfd349d5b83077caaa1d3f72dff34c3e`. `runbooks/backup-and-restore.md` still named `rotom-compose`; updated that repository name and its source notice from the same RS commit. `devices/rotom/directory-tree.txt` still said the installed HIC manifest had 27 entries; updated it from RS `8d94ea84b1547db1234a3453e45f43ffb25f0a6e` to the verified 28-file map.
- The other mapped documents were checked against the source-change history through RS `3832060`; no additional mapped source delta was found beyond their recorded refreshes.
- Five HIS repository-helper tests and the publisher source-selection tests passed. The pinned MkDocs preview passed without publishing, including rendered checks for the HIC repository name and 28-file map. `git diff --check` passed.
- These are staged documentation corrections only. They do not verify a new live state or transfer authority. RS remains the operating reference until the procedure set is reviewed and accepted.

### RS documentation refresh at `3832060` on 2026-12-30

- **Verified source:** RS `main` is `383206014d30f65c27d73e668dc1061bf2973182`; `rs check` passed with a clean checkout matching GitHub. This commit changes RS runbooks 02 and 09 only.
- **Refreshed copies:** Replaced HIS's staged HIC/HIA section with the current RS section, copied the new RS history entry, and advanced README, project-system, staged provenance, and migration inventory pins. A later source-pin audit found RS runbook 08 had one subsequent map update in `8d94ea84b1547db1234a3453e45f43ffb25f0a6e`; that specific line is refreshed in the audit section below.
- **Current HIC/HIA status:** HIC `main` is `afae761a5c77ecf773f16d75834e612009bc2a31`; the live RC Ansible definition matches the reviewed one-unit `tools` profile, and default and profile Compose validation pass. HIC PR #1 remains open/draft at `1944f6277c355fb44ab61772a5fc92d86cb0d999` and is no longer mergeable after `main` advanced. HIA PR #3 remains open/draft at `4611c24cbfa0868e719068c51eea48d03f6ddaaa`. Its local mounted playbook and manifest remain untracked in the HIA checkout; their Git blob IDs match PR #3, while the pre-existing `AGENTS.md` modification was left untouched.
- **Boundary and remaining gates:** The staging profile prepares one bundle but does not install it or manage service lifecycle. One `platform/ansible` file is already installed in RC as recorded by RS; no further stage or install ran during this refresh. HIA recovery and full Compose deployment remain fail-closed. The recovery USB is absent and fresh-hardware recovery is untested. RS remains the operating authority until a separately reviewed cutover is accepted.


### Reconcile the merged HIA stage-only HIC workflow — 2026-12-30

- **HIA source:** PR [#3](https://github.com/jaredwines/home-infrastructure-automation/pull/3) merged at `7af7a63cdefb6779cc2326ca14728cb9a43ba072`. Its stage-only playbook validates an exact 28-file HIC manifest, source paths, regular-file types and content hashes, then stages one selected unit under `/work/stage`. It performs no installation or service lifecycle action, and it is not connected to Semaphore. HIA's full Compose deployment and recovery entries remain fail-closed.
- **HIC source:** HIC `main` is `b3792456b9218072a1e765e17d9b4b0f2e4b5403`; the mapped deployment-file contents from candidate `1944f6277c355fb44ab61772a5fc92d86cb0d999` remain in its merged history. The separate Rotom source checkout and root-installed map remain pinned to that candidate. The live RC checkout stays at its existing path layout; only `platform/ansible/compose.yaml` has been installed from the map. The other mapped source files currently match their live destinations.
- **Runtime evidence and limits:** The HIA playbook and manifest mounted in Rotom's `tools` profile have Git blobs matching HIA `main`. They remain untracked in the local HIA checkout alongside an existing modified `AGENTS.md`; that worktree was preserved. No stage task or Semaphore run has occurred after the HIA merge. HIA's dormant PVE recovery mirror still does not replace the RS release, launcher, or offline operator inputs. The PVE recovery USB is unavailable for verification, and fresh-hardware recovery remains untested.
- **RS and authority:** RS `main` was verified at `9fd68b04b19b88f6a9ca2c6f690c0157dd349def` on 2026-12-30; its updated runbook records the current exact-unit procedure and safety exclusions. RS remains operational authority until procedures and the recovery release boundary are separately reviewed and accepted. No host, Compose file, or container lifecycle changed in this documentation update.

### RS mapped-document refresh at `9fd68b0` on 2026-12-30

- **Verified source:** RS `main` is `9fd68b04b19b88f6a9ca2c6f690c0157dd349def`; the clean local checkout matched GitHub and `rs check` passed.
- **Refreshed copies:** Updated the staged HIS copies of RS runbooks 01, 02, and 08, the supplementary Compose guide, and the newest protected history entry. Markdown links were rewritten to mapped HIS paths; staged notices preserve the current source provenance.
- **Validation:** `python3 scripts/repository/test-his-repo.py` passed all five tests; `python3 scripts/publisher/test-publisher.py` passed; the isolated MkDocs preview passed without publication, and rendered checks confirmed the inventory, Docker runbook, Compose guide, and both history pages. `git diff --check` passed. RS `rs check` passed at the source revision.
- **Cross-repository status:** CRIF PR [#2](https://github.com/jaredwines/cross-repository-impact-framework/pull/2) later merged at `7d10015d4a972ffdf5849abcc542095f2a91bcaa` to record HIA's stage-only HIC mapping and retain the full-deployment boundary; this documentation refresh does not change that relationship.
- **Authority:** These remain staged review copies. RS remains the operating authority until a separately reviewed procedure transition is accepted. This documentation refresh does not change live hosts, Compose files, service lifecycle, recovery media, or authority.


### Owner accepts HIS for routine server support — 2026-12-30

- **Decision:** Jared accepted HIS as the routine support and procedure authority for Rotom, Gateway, NAS and PVE. Existing HIS device routing and routine runbooks are active for those tasks; discovered gaps are recorded and corrected in HIS from verified evidence. Steam Deck remains under SS.
- **Retained RS role:** RS remains available for recovery and rollback. The dormant HIA recovery source mirror is not a release; the recovery USB contents remain unverified and fresh-hardware recovery remains untested. This acceptance does not retire, archive, or remove RS, its recovery tools, the installed HIC helper, or rollback copies.
- **Automation and Compose boundary:** HIA remains limited to its reviewed one-host information check and stage-only HIC workflow. HIA recovery and full Compose deployment remain fail-closed. Routine exact-unit HIC changes follow HIS review and authorization; no additional staging, installation, container lifecycle, account, or host change is authorized here.
- **Routing reconciliation:** RS `main` advanced to `35cb589924c9d30d79c71082ab086c927d88fd3b`; its active guidance routes routine procedures to HIS and retains RS for recovery/rollback. HIA PR #6 merged at `ad98fb9093d2b45b687c0e60613e65887b72ea7a`, and HIC PR #2 merged at `72264209abc3ae4a743515cfb1144515ef94cd19`; both now state the same boundary. CRIF PR [#3](https://github.com/jaredwines/cross-repository-impact-framework/pull/3) merged at `4f5a777506bade170ab157b6d0b74cf4cc6483a9` with updated relationship evidence.
- **Remaining consumer follow-up:** APR `main` `f5c80f1d16998647c1df1e4a9de5dc4d65638942` still describes RS as covering routine maintenance, and ChatGPT Custom Instructions `main` `ad3626aef7b559989b6f1957b6c4df94355cd59c` still routes routine server support to RS. CRIF records both for separate review. Neither repository nor active ChatGPT settings changed here.
- **Client boundary:** Client skill updates are separate from repository publication and must be verified on each native client before claiming activation. Rotom's installed HIS skill was updated from the accepted HIS source and read back byte-for-byte; Wartortle and Blastoise were not changed.


### Reorganize HIS device routing and archive PVE recovery source — 2026-12-31

- **Supersedes earlier role wording:** Previous migration entries describe RS as the retained recovery/rollback authority. The later owner decision deprecated RS; its PVE recovery content is now unverified historical design input for future HIA Ansible work, not current recovery or rollback guidance.
- **Baseline:** HIS `main` at `d09b508d008186875dc85a2ee4925cf6f0a843cb`. The update aligns active HIS routing with the accepted five-device structure and labels the former RS PVE recovery content as unverified historical design input for future HIA Ansible work.
- **PVE source placement:** The PVE Online/USB guide, total-loss guide, online command text, checklist, and copied tooling description are preserved under `history/pve-recovery-source/`. Their former paths remain short warning pointers. The source content was not validated, corrected, executed, or rehearsed; no device was contacted. PVE recovery verification is not required for RS retirement.
- **Rotom page placement:** The RS-era overview was moved from `devices/rotom/README.md` to `history/rs-archive/Rotom-Support-Overview.md`; the device page now routes to active HIS procedures. The cross-device inventory and routing page retains its path and is updated to describe HIS ownership.
- **Publisher compatibility:** Existing RS routes and raw source paths continue to target the archived source files. The former PVE Bootstrap aliases target the archive. Existing HIS device/runbook paths continue to serve short warning pointers. These source changes take effect on Rotom only after merge and a later publisher sync; the live site was not changed or checked here.
- **CRIF assessment:** This changes HIS content and planned public publisher destinations. HIA/HIC ownership and interfaces remain unchanged; no downstream repository changes were made. Old route names are preserved for compatibility.
- **Scope limits:** No PVE, Rotom, Gateway, NAS, or Steam Deck connection; no recovery validation; no change to HIA, HIC, CRIF, APR, ChatGPT settings, live publisher, services, Compose files, accounts, permissions, or infrastructure. Tests and the rendered publisher preview were not run.

### Post-merge HIS publisher check — 2026-12-31

- **Source and scheduled run:** HIS PR #34 merged at `b5735b6dbbe078f386801e8665c7752e8ecd36d5`. Both GitHub push workflows passed: publisher validation/rendered preview and Steam Deck repository/link validation. Rotom's publisher timer was enabled and active. Its next scheduled one-shot completed at 2026-12-31 13:53:33 PST with exit status 0; the public `/.repository-commit` marker matches the merged HIS revision.
- **Published pages:** The PVE source archive, its warning pointer, the total-loss warning pointer, and the archived Rotom overview returned HTTP 200 with expected warning/title text. The former PVE Bootstrap and PVE/Rotom total-loss aliases returned HTTP 200 and pointed to their HIS warning pages. The preserved PVE and total-loss deep-link anchors were present.
- **Unresolved raw-route mismatch:** The archived raw resources at `/raw/history/pve-recovery-source/ONLINE-COMMAND.txt` and `START-HERE.txt` returned HTTP 200. The former RS compatibility routes at `/raw/internals/tooling/pve-recovery/ONLINE-COMMAND.txt` and `START-HERE.txt` also returned HTTP 200, but they served the short warning pointers (439 and 433 bytes) rather than the archived source files (2,213 and 9,652 bytes). They were not byte-identical, contrary to the current publisher source map and its passing preview test.
- **Boundary and follow-up:** The `ai` account could not read the root-owned deployment clone under `/srv/rotom/appdata/platform/mkdocs-rr/repository`; no installed publisher script, builder, service, timer, or site was manually changed. The scheduled success and commit marker do not prove the installed publisher mapping matches HIS. Legacy raw-route compatibility remains unresolved until an authorized operator inspects the installed publisher and compares it with HIS `main`. No device connection or PVE recovery validation was performed.

### Correct HIS publisher compatibility routes — 2026-12-31

- **Cause:** Read-only comparison found that Rotom's installed `/usr/local/sbin/rotom-support-sync` and `/usr/local/lib/rotom-support/build-input.py` did not match HIS `main` at `37078ea1400010d1779aeb89de4a9496d227468c`. The installed route map still targeted the warning pointers for the PVE archive aliases.
- **Change and rollback:** After backing up both installed files under the root-only `/root/rollback/his-publisher-route-map-20261231/` directory and verifying backup hashes, installed the two current HIS source files. Existing owners and modes were preserved: sync `root:root 0755`, builder `nobody:nogroup 0644`. Installed hashes match their HIS source files. No systemd unit, timer, service configuration, device, Compose file, account, or permission policy was changed.
- **Validation and publication:** The installed `--validate-only` check passed for HIS revision `37078ea1400010d1779aeb89de4a9496d227468c`, followed by the documented publisher run. MkDocs reported two non-fatal warnings: an excluded Steam Deck `runbooks/README.md` conflicting with `runbooks/index.md`, and an unrecognized relative link in `devices/steam-deck/README.md`. The publisher reported readiness and exit status 0. The timer remains enabled and active; its subsequent no-change run also exited 0.
- **Post-publish verification:** Loopback and public `/.repository-commit` both match `37078ea1400010d1779aeb89de4a9496d227468c`. The archive, warning pages, PVE Bootstrap aliases, old PVE and total-loss page routes, and archived Rotom overview returned HTTP 200 with the expected content or redirect targets. Both former RS raw routes are now byte-identical to their archived source files: `ONLINE-COMMAND.txt` is 2,213 bytes and `START-HERE.txt` is 9,662 bytes at both old and new routes.
- **Boundary:** This was a publisher-source repair only. No device connection, PVE recovery verification, or recovery rehearsal was performed.

### Remove HIS publisher build warnings — 2026-12-31

- **Source change:** HIS PR #37 merged at `b470c0fbd50ce1ab4d41d8d832b3580e89ef8eb7`. The publisher now removes a staged duplicate README when an `index.md` already owns the directory route, while preserving the README as a separate generated page. The Steam Deck support scripts now have a documentation page linked from the device map.
- **Validation:** Publisher source-selection tests, Steam Deck repository validation, the pinned isolated MkDocs preview, and both GitHub Actions checks passed. The preview and Rotom `--validate-only` build completed with no MkDocs warnings. The Steam Deck validator ran in the HIS checkout and did not connect to the Deck.
- **Rotom publication:** Backed up the prior installed builder under root-only `/root/rollback/his-publisher-warning-cleanup-20261231/`, then installed the builder from HIS `main` at `b470c0fbd50ce1ab4d41d8d832b3580e89ef8eb7` with existing owner and mode `nobody:nogroup 0644`. The documented publisher run passed readiness and published this revision. The scheduled timer remains enabled and active.
- **Public verification:** The site marker matches `b470c0fbd50ce1ab4d41d8d832b3580e89ef8eb7`. The Steam Deck scripts page, Steam Deck runbook index, and separately preserved runbooks README page return HTTP 200 with expected content. The site build emitted no MkDocs warnings.
- **Boundary:** No Steam Deck connection or recovery operation was performed.
