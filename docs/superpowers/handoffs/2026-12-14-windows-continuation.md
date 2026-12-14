# Windows continuation — 2026-12-14

## Exact integration snapshot

- Branch: `codex/windows-java-completion-foundation`; PR: [#52](https://github.com/Lasthope1508/mindustry-godot-transpiler/pull/52), now ready for review.
- Tested code head (publication documentation may advance the branch head): `7f9378710f98a6877fc5a2c0f12caaf4349ae167`.
- Integrated main: `d31bf3f208dfb389689ea6f93efa58ea54fc6fc7` (N2755).
- Default origin fetch is narrow. Refresh main explicitly with `git fetch origin refs/heads/main:refs/remotes/origin/main`.
- SSOT union review retained every incoming main key/value and key order. Additions: registry 58, ledger 10, contracts 5, schema 13. Dependency junction repairs stay local; do not stage them, UID/import noise or project.godot.

## Administration acceptance correction

| Slice | Accepted source assignment | Current acceptance |
| --- | --- | --- |
| N3023 | Administration.forceSave() | State adapter; zero completed-method credit |
| N3024 | Administration.banPlayerIP(String) | State adapter; zero completed-method credit |
| N3025 | Administration.banPlayerID(String) | State adapter; zero completed-method credit |
| N3026 | Administration.unbanPlayerIP(String) | State adapter; zero completed-method credit |
| N3027 | Administration.unbanPlayerID(String) | State adapter; zero completed-method credit |

The five assignments remain Windows-owned. Targeted/native GREEN verifies the modeled state changes, not the absent generated/live calls. `persisted` and `event_fired` are markers; they do not execute Settings.putJson, Groups.player lookup or Events.fire. Do not subtract these helpers from 62 and claim 57 completed-method debt remains.

Pinned Java Administration.forceSave invokes six Arc Settings.putJson calls, serializing UBJSON byte arrays into preferences memory; it does not itself flush a settings file. Actual Settings/event/player-group dependencies and generated Administration receiver closure remain open. Supporting that closure must preserve shared ownership and source exception/order semantics; no compatibility marker can replace it.

N3026/N3027 preserve alias identity, guard/mutation order and source duplicate removal: IP removes the first matching banned IP; ID Seq.removeAll removes one occurrence per input IP, including duplicate inputs. ID getCreateInfo runs before its banned guard.

## Validation and merge state

New unban modules: 6 targeted tests PASS. All five Administration modules: 15 PASS. Both new actual Godot MCP scenes: 13 true flags plus matches=true; no runtime ERROR, two inherited warnings retained. Detailed scope/raw evidence: [unban report](../reports/2026-12-14-windows-net-unban.md).

The integrated full gate passed on the frozen code head above: **12,115 tests / 92,370 subtests / 221 chunks, 0 failures/errors/skips**. Independent terminal verification confirmed every log/census count, all 10,638 frozen inputs unchanged, engine/dependency identities, ended owned parent/child, released lock and free TCP 7777. Evidence and retained RED are linked from the unban report. This handoff records the pre-merge candidate; consult PR #52 for its final merge state. Refresh main and exact publication head/checks/mergeability immediately before merging only PR #52. Do not merge migration branches or another agent's PR.

A retained RED interrupted the gate at engine discovery in the BulletHandler
test. The external driver now supplies the existing GODOT_BIN setting; no test
or runtime source changed. Only 23 passing chunks on identical frozen inputs were
retained after auditing 601 test-module dependencies for environment effects.
The failed chunk was not reused; its full rerun and the four-test targeted
module are now PASS; all later chunks also completed successfully. Preserve this
recovery provenance in the final gate report.

## Next Windows work

1. PlayerAction's actual generated receiver: set(Player,ActionType,Tile), set(Player,ActionType,Unit), reset(). FREE-check and allocate N3000+ before implementation; three methods form the next clean cluster. Preserve 17 fields, reference/array null defaults and same-receiver setter returns. Reset clears only its nine source fields and deliberately retains the other eight.
2. StreamBegin.write(Writes)/read(Reads), then StreamChunk serialization. Their allow/getPriority accessors stay outside this Tier C serialization work; check VM ownership rather than absorbing nearby methods.
3. Continue accepted net Tier C and Windows gameplay: Weapon, RepairTower, RepairTurret, PointDefenseTurret. Do not take VM N2449-N2999, net Tier A/B, mod-C, Turret/BurstDrill/Radar/Game/BuildTurret or VM-owned core/data methods.

Wave36 proofs through N2498 apply to integration snapshot `4c96a61cd`, not to main merely because an N number matches. Matching actual Linux OR Windows PASS is sufficient; no second-OS rerun is owed. Reconcile source identity, implementation changes and existing evidence before adding proof debt.

The recurring schedule remains paused; this continuation is directly user-authorized work.
