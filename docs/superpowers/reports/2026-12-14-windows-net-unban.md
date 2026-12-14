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
Do not report net debt as 57/62 completed on the strength of these helpers.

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

Targeted/projection acceptance only. Complete integrated mirror/full gate and
PR #52 required-check review remain pending before merge. Main was fetched by
explicit refspec to d31bf3f20 (N2755); rebase must preserve every incoming
SSOT key/value and Windows entries. The remote's narrow default fetch refspec
was the reason prior plain fetches retained an old origin/main.

## Next

Rebase PR #52; run final source validation; only then make ready and merge if
checks pass. PlayerAction's three actual receiver methods are the next clean
Windows-owned cluster, preserving all 17 fields and exact reset omissions.
Keep VM N2449–N2999, net Tier A/B and mod-C untouched. Wave36 evidence through
N2498 is integration-snapshot-specific, not transferable by slice number to main.
