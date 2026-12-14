# Windows N3026/N3027 — unban state adapters and acceptance correction

2026-12-14. New registered projections: `Administration.unbanPlayerIP(String)`
(N3026) and `Administration.unbanPlayerID(String)` (N3027). Both preserve
alias identity, source mutation/guard order and modified state. IP removes the
first equal ban; ID uses Arc Seq.removeAll: one match for each input IP,
including duplicate inputs. ID getCreateInfo runs before the banned guard.

**Scope: state adapters, zero source-method completion credit.** Neither helper
performs Groups.player lookup nor executes Events.fire. Generated receivers,
null/reference semantics and live server caller/event lifecycle remain open.
Similarly N3023–N3025 do not complete the settings/event side effects of their
Java methods. Their earlier completion claims were too broad and are corrected
in GOAL, own ledger credit, register documentation and historical reports.
Do not derive a remaining total of 57/62 merely because these five helpers passed.

## Actual validation

- RED retained: 6 tests, 2 missing-registration errors and 2 missing-scene
  failures, before adding implementation/SSOT.
- N3026/N3027 selected GREEN: 6/6 tests. All five Administration helper modules:
  15 tests (see included terminal log).
- Actual Godot MCP launches for both scenes: 4.6.2.stable.official.71f334935,
  13 true flags per scene plus matches=true; captured output retained below.
  No runtime ERROR. Two pre-existing GDScript warnings at Administration lines
  341/506 are retained, not relabelled as empty debug output.
- Port 7777 was checked, runs were sequential, only owned MCP projects stopped.
- All 113 registered JSON modules validate with zero errors after fixing two
  encoding drifts introduced by this branch's previous registration. The repair
  restores the two canonical rule strings to current main; shard data and
  gameplay behavior are unchanged.
- Register scripts append only their own keys and reject conflicting re-entry.
  Existing JSON values/order/bytes are preserved.

[Tested implementation/proof hashes](evidence/2026-12-14-net-unban/tested-files.json)
identify the working tree actually tested; a parent commit is not used as a
substitute for these hashes. Raw MCP output, RED/GREEN logs and six-check
allocation audit are in the same evidence directory.

## Publication state

Semantic acceptance remains state-adapter/projection scope. PR #52 was rebased and pushed at
`7f9378710f98a6877fc5a2c0f12caaf4349ae167` on explicitly fetched main
`d31bf3f208dfb389689ea6f93efa58ea54fc6fc7` (N2755). Reviewed key-wise union
retains every main value and key order: registry 17,983 + 58 Windows entries,
ledger 2,209 + 10, contracts 3,203 + 5, schema 6,011 + 13. The narrow default
fetch refspec explains the earlier stale origin/main; use an explicit main refspec.

The independent canonical emitted-file metadata mirror and integrated full gate
have passed: **12,115/12,115 tests, 92,370 subtests, 221 chunks, zero failures,
errors or skips**. The first 23 passing chunks were retained only under the
reviewed environment-recovery conditions below; the failed chunk was rerun.
Terminal verification checked every chunk/log/census count, all 10,638 frozen
file hashes, both engine binaries/version, dependency heads, ended parent/child
identities, released run lock and free TCP 7777. This is not a C12 complete
physical regeneration or release claim. Current upstream dependency junctions were
restored to pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96` and Arc
`f30acd23ece4b626b755660d56c1b0d4aaf46aed`, locally only. The earlier import/link
RED remains retained and none of its failed chunks is reused as GREEN.

This record describes validation before merge. PR #52 is ready for review;
main/head/checks/mergeability must be reviewed immediately before merge.
Consult the linked PR for its current merge state.

## Gate environment recovery

The dependency-restored attempt stopped after 2,400 tests: one BulletHandler
failure at engine discovery (`GODOT_BIN` unset and no `godot` alias), zero errors.
It did not reach a behavior assertion. RED logs/results remain preserved.

Only the external gate driver environment changed: `GODOT_BIN` now names the
same installed Godot 4.6.2 console executable. Runtime, SSOT, test sources and
assertions are unchanged. Parent/child identities ended, the run lock released,
TCP 7777 was free, and all 10,638 frozen file hashes matched before recovery.
The standalone BulletHandler rerun passed all four tests.

The new attempt retains only the first 23 passing chunks (2,300 tests).
Its audited dependency closure contains 601 test modules and no GODOT_BIN
reader; production Python/GDScript also does not read that variable. The failed
chunk was not copied, and its complete 100-test rerun passed. All remaining
chunks completed successfully. Final evidence retains this provenance and the
original RED rather than describing the failed attempt as GREEN.

## Final evidence

- [Terminal verification](evidence/2026-12-14-net-unban/d31-integration-terminal-verification.json)
- [Archive manifest](evidence/2026-12-14-net-unban/d31-integration-full-gate-manifest.json)
- [Full gate, recovery audit and retained RED](evidence/2026-12-14-net-unban/d31-integration-full-gate.zip):
  471 verified archive members; SHA256 `fe0b7111dae7d7eaf99cb369c1e55e8c7584768ed76a5c855ac10cbd0f123064`.

## Next

Refresh main and the exact publication head; merge PR #52 only if final
required checks and mergeability pass. PlayerAction's three actual receiver methods are the next clean
Windows-owned cluster, preserving all 17 fields and exact reset omissions.
Keep VM N2449–N2999, net Tier A/B and mod-C untouched. Wave36 evidence through
N2498 is integration-snapshot-specific, not transferable by slice number to main.
