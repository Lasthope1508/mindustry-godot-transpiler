# Windows N3018–N3022 — validated batch, main merge pending

Status: **PASS on frozen source `2cb23265e18ca2770161a33287263756c452bcc2`; main merge pending**.
This source integrates main `46d47f999468d73b6ef6b5a804dbbcf1fb3603fa` and completed
**9,669/9,669 tests in 197 chunks, 0 failures, 0 errors, 0 skips**.
The physical emitted-class mirror passed **805/805 resources**. Terminal
acceptance verifies all **6,739 frozen source files unchanged**, matching
actual native evidence, ended owned processes/descendants, released locks
and free port 7777. Remote main at terminal audit was `04c2f471b7e272577c5244cf946df8552aa1ae8d`. That newer main is outside this gate claim; integration and matching validation remain required before merge.

The gameplay and accepted net Tier C backlog remain open. Earlier sections
preserve RED history and intermediate pending states; the latest terminal
acceptance below supersedes their status for this exact frozen source only.

## 2026-12-09: count RED resolved and main aa560 integrated

The exact canonical-catalog assertion still expected803 after the two nested
receivers raised the generated manifest to805. Frozen `26d7aedb1` stopped RED
at 8,637/9,001 tests (121/190 chunks): one failure, zero errors/skips.
[Count RED archive](evidence/2026-12-09-windows-n3018-n3022-alias-repair/source-symbol-count-red-preserved.zip)
SHA256: `1b8c18e2c7cc8624ed249d3cc4f6ec6fd00a577ba7edee2b85056dcfda12d356`.
The repair retains exact count equality and adds membership checks for both
new source-backed nested resources. The canonical-catalog test passes on the
integrated tree; it does not waive the failed full-gate attempt.

Local merge `e72faf51f` integrates main `aa5607e19`. The three-way SSOT audit
preserves every main entry and its map order, plus exactly five own ledger
rows, three receiver schemas and eighteen own symbols; there are no conflicting
leaves or discarded entries. N2636–N2640 remain unchanged.

On this integrated tree, targeted/emitter/binding/alias/legacy/wiring passed
**687 tests / 371 subtests**, 295.15 seconds, zero failures/errors/skips.
Six validators passed across113 JSON modules; all five register scripts remain
byte-idempotent. Re-audited native result files and implementation/proof hashes
still match:628 cases /115 flags; no duplicate native execution was needed.

[Integration evidence](evidence/2026-12-09-windows-n3018-n3022-alias-repair/mainaa560-count-integration-evidence.zip)
SHA256: `362c3d04003971b5106b62ebbf0e039ab9d921a7ffc19f12012be528641eaf0d`.
Fresh final mirror/full gate is required before publication. The prior8,637
tests are RED evidence and are not reused as a passing gate for this tree.

## Method acceptance scope

| Slice | Actual source implementation | New method credit |
| --- | --- | ---: |
| N3018 | LVar.set(LVar) on the actual generated receiver | 1 |
| N3019 | LExecutor.SetI.run(LExecutor), actual nested caller and virtual set | 1 |
| N3020 | Actual BulletHandler default4→virtual5; integrates N734 | 0 |
| N3021 | ShootPattern shoot3→virtual2; two-argument loop integrates N734 | 1 |
| N3022 | ShootSpread.circle(int) and virtual three-argument shoot | 2 |
| Total | Five previously unclaimed methods; no constructor/field credit | 5 |

Ledger `done` and the five source credits describe the accepted branch candidate.
The terminal gate below proves this exact frozen source; it does not prove
newer main or a future integration. Original RED evidence remains preserved.

Only this batch's own records changed during adjudication: status/credit and
deferred descriptions. Binding identity, runtime, assertions of behavior,
source expressions, unrelated owners and existing N734 credit are preserved.
Registration credit assertions now require the exact final method counts.
The four selected ledger/registration checks first failed against provisional
zero credits, then passed after the bounded transition. Prior local reports
and their archives retain their original in-progress/zero-credit snapshots;
this report records their subsequent batch adjudication.

## Evidence carried into the final candidate

Per-slice reports include exact source hashes, original RED, Java differential
observations and actual native GUI/MCP results:

- [N3018](2026-12-08-windows-n3018-lvar-set-local.md): 280 cases / 21 flags.
- [N3019](2026-12-08-windows-n3019-seti-run-local.md): 80 cases / 24 flags.
- [N3020](2026-12-08-windows-n3020-bullet-handler-local.md): 32 cases / 16 flags.
- [N3021](2026-12-08-windows-n3021-shoot-pattern-local.md): 128 cases / 25 flags.
- [N3022](2026-12-08-windows-n3022-shoot-spread-local.md): 108 cases / 29 flags.

Godot build is 4.6.2.stable.official.71f334935. All five scenes had empty
unexpected errors and owned engines were stopped. Native source/proof hashes
are preserved; final bookkeeping does not change their runtime implementation.
Linux OR Windows PASS is sufficient; no second-platform rerun is owed.

Before adjudication, affected/emitter/binding/wiring passed 673 tests and 355
subtests; legacy subset passed 12 tests and 10 subtests. These are targeted
results, not a full-gate claim. Final candidate checks and full-gate evidence
will be recorded separately on their exact source snapshot.

## Limits and next work

This batch does not close enclosing LExecutor load/runOnce/application
lifecycle, SelectI, full Java Throwable/catch/finally, copy/clone, Weapon/VM
Turret callers, other shooting subclasses or the gameplay backlog. Its
completion transport requires participating generated callers/overrides;
native host faults are not reclassified as Java exceptions.

The [net Tier C receipt](../handoffs/2026-12-08-windows-net-tier-c-receipt.md)
accepts only unported Tier C methods and preserves VM reservations. The
reported inventory of 62 requires signature reconciliation; it is not 62
allocated or completed methods. No work on that queue may edit source while
this batch's gate is running.

## Final candidate checks before freezing

Final candidate emitter/affected/binding/native/wiring: **673 tests / 355
subtests PASS**, 301.68 seconds, no failures/errors/skips. Six validators PASS,
113 JSON modules, nine positive bindings; all five register scripts and
--verify are byte-idempotent. Native hash audit covers all five original
GUI/MCP scenes: 628 cases / 115 true flags, empty unexpected errors.
The initial final-catalog RED exposed two stale status mirrors; only own
N3020/N3021 status entries in shoot_pattern_slices were synchronized, then
all six validators passed. Original RED is retained.

[Candidate evidence](evidence/2026-12-08-windows-n3018-n3022-final-batch/candidate-evidence.zip)
SHA256: `22cec70c619f5c57db7c49f0661f458a485f8ec71098edf1edb09f4f7352393a`. Final frozen mirror/full gate remains pending.

## Emitted-file completeness correction before full gate

The first preflight mirror test passed 803 metadata entries, then its wrapper
rejected the count because the actual generated registry has 805 resources.
No full-gate chunk had started. A new regression reproduced RED: emitted file
metadata omitted the two new nested receivers SetI and BulletHandler.

Fresh complete generation into a temporary directory produced 805 classes;
all 805 class texts and the generated registry exactly equal the existing
implementation. Only emitted_classes.json and its emitted_class_files shard
were incomplete. They now add exactly those two paths and update count805,
without changing runtime, source ownership or method credit. The new test
requires ordered registry/manifest equality, preventing this drift recurring.

Focused metadata/catalog/mirror checks: **6 tests / 821 subtests PASS**,
including the full805 mirror. Six validators and all five idempotent register
scripts also PASS after correction. The prior673 behavioral/wiring tests are
unchanged; together with the new regression they cover674 unique selected
tests. A fresh complete gate will still run every test on the new final tree;
no previous gate chunks or the incomplete803 mirror are accepted for it.

[Correction evidence](evidence/2026-12-08-windows-n3018-n3022-final-batch/mirror-correction-evidence.zip)
SHA256: `ef251726d7566d7f901e5c684c7d63cc8178c357542b5e80a0fd02296f1db520`. Original preflight and regression RED are preserved.

## 2026-12-09: full-gate RED and minimal proof alias repair

The frozen `137ca74cb` attempt stopped at 5,900/8,009 tests with one failure,
zero errors and zero skips. test_preload_aliases found three local aliases
matching resource stems: SetI/LVar in C08LExecutorSetIRunProof and LVar in
C08LVarSetProof. This is a real batch failure; the other completed chunks
do not establish full-gate acceptance. Original RED/logs are preserved.

Only the three alias declarations and their identifier uses were renamed
to SetIScript/LVarScript. Reversing those exact substitutions restores both
original files byte-for-byte. Resource paths, assertions, proof flags, source
implementation, SSOT and method credits are unchanged.

The failing test was first reproduced independently, then the unchanged
preload test and both affected method modules passed 9 tests, 0 failures,
0 errors, 0 skips. Fresh sequential GUI/MCP reruns passed N3018=280 cases/21
flags and N3019=80 cases/24 flags, with empty unexpected errors and owned
engines stopped. Old gate processes and descendants were verified terminal
before repairing; no other agent process was stopped.

[Alias repair evidence](evidence/2026-12-09-windows-n3018-n3022-alias-repair/alias-repair-evidence.zip)
SHA256: `e4c89c4fcf854614f5b0c0f004f74cd323e31e4754e7ba1ecb500b03a848c909`. Main has advanced to `505b78e76` with VM N2611-N2635;
reviewed integration and a fresh complete gate on the final tree remain
pending. No old gate chunks are accepted for that changed publication tree.

## 2026-12-09: refreshed main integration before a fresh final gate

Own fixture repair commit: `79527e49d`. Main `505b78e76` was integrated in
`c24ff24d6`; `937fed4a5` preserves main SSOT ordering without semantic change.
The three-way JSON audit verifies every entry from both sides survives with
identical values: main adds 25 slices/483 schemas/667 symbols; Windows adds
only 5 slices/3 schemas/18 symbols. No shared leaf was overwritten. Final
source diff is limited to this Windows batch; existing workspace noise is
excluded. The extra EOF blank line in SourceObjectivesState is inherited
unchanged from main and was not edited by Windows. Own diff --check is clean.

On integrated source `937fed4a5`, actual targeted/emitter/binding/alias and
all 9 wiring modules passed **687 tests / 371 subtests**, 0 failures/errors/skips
in 298.64 seconds. These are one actual invocation, not old counts transferred
to this source. Six validators/113 JSON modules and all 5 idempotent registers
PASS; method credits remain [1,1,0,1,2]. Both repaired proof scenes have fresh
GUI/MCP results; the other 3 original proof hashes still match and need no
repeat engine run. The five scopes total 628 cases/115 true flags.

[Integrated targeted/union evidence](evidence/2026-12-09-windows-n3018-n3022-alias-repair/main505-integration-evidence.zip)
SHA256: `6a81ef0ce2ed364bb1ff0c3a67b90d407e24105a48d056a08a26f8096e4c9c10`. A new census, source freeze, mirror and complete full gate
are still required before push; no chunk from the stopped 5,900-test attempt
is reused. This report remains a local candidate, not a remote completion claim.

## 2026-12-09: ShootPattern mirror RED and generated receiver accounting

The frozen `a1319348c` full gate stopped at **8,929/9,241 tests**, with
**1 failure, 0 errors, 0 skips**. The failing test was
`test_source_ssot_shoot_pattern_json_shards_declare_canonical_mirror_contracts`.
All 6,310 frozen source files were unchanged. The driver/watchdog and their
descendants were verified terminal, port 7777 free, and only matching dead
own locks released. Complete RED evidence remains preserved locally with
archive SHA256 `76b3d4ad094037e4b7f96295b7fde33b8c15b402dd564672f3c30da85f247a2e`.

The fixture assumed every ledger owner was a dictionary API contract.
N3020/N3021 instead register three positive actual generated method bindings;
N3021 lists its two owners separated by `; `. The minimal fixture correction
accounts for every owner: either an exact canonical API contract with matching
source/slice, or exactly one positive generated binding from that slice with
matching source, owner and method. All selected positive bindings must be
accounted for and pass the real generated-binding validator. Existing exact
slice, contract, schema and symbol mirror assertions remain in place.
No gameplay, SSOT, ledger, credit or runtime proof changed for this repair.

The original focused failure was reproduced, then the corrected focused test
passed, including actual JSON-module validation. Four in-memory negative
checks also reject a removed legacy contract, removed generated binding,
wrong slice identity and nonexistent generated method (no unexpected errors).
The negative runner caches the separately passing unrelated module audit;
it does not claim another complete module-validation run for each mutation.

[Focused RED/GREEN and negative evidence](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/shoot-mirror-repair-evidence.zip).
Latest fetched main `8be32cfbd` still needs integration before a new source
freeze, mirror and full gate. None of the stopped gate's chunks establish
acceptance for this changed fixture. This batch remains **local and pending**.

## 2026-12-09: main 8be32 integration and pre-gate checks

Fixture repair `593b74c21` and merge `e6965ec90` now include main
`8be32cfbda858765e9a797ade3a8a0f9f20e6435`. Three-way union audits preserve
every main SSOT value/order and the five own slices, three own schemas and
18 own symbols. The staged-tree audit verifies all 128 main-only paths and
90 own-only paths unchanged from their respective sides; GOAL is main plus
exactly the five own pending rows. The four shared paths are GOAL and the
three audited JSONs. Existing project/audit-report workspace noise is excluded.

On `e6965ec90`, the actual 26-module targeted invocation passed **687 tests /
371 subtests** in 294.78 seconds, with no failures/errors/skips. All six
validators and 113 JSON modules pass; all five registers are byte-idempotent.
The corrected ShootPattern mirror independently passes on the integrated
tree. Native evidence re-audit finds unchanged result digests and matching
source hashes for all five actual GUI/MCP proofs: **628 cases / 115 flags**.
This is evidence reuse for unchanged runtime code, not another engine run.

[Main 8be32 integration evidence](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/main8be32-integration-evidence.zip).
Fresh final-tree mirror and full gate remain mandatory. No publication or
full-gate acceptance is claimed by these targeted results.

## 2026-12-09: terminal full PASS on 08befe6b2; newer main integration pending

Frozen candidate `08befe6b2a1fd8905446229aa7eec2fa02339b5e` completed
**9,357/9,357 tests in 194 chunks, 0 failures, 0 errors, 0 skips**.
All 6,426 frozen source files remained unchanged, and the separate physical
emitted-class mirror passed all 805 resources. The repaired ShootPattern
mirror passed in chunk 176. Terminal acceptance also verified the original
actual GUI/MCP evidence, matching native source/result hashes, terminated
owned engine/driver/watchdog descendants, released owned locks and free
port 7777. This PASS applies only to the stated frozen candidate.

[Complete passing gate and terminal audits](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/main8be32-passing-full-gate.zip)
SHA256: `95a9239604301517fe4876cfe894ab80ea33fc0812e0deb4220c2d7bcb60ecf8`.

Main then advanced to `e4e9ecb9b3e8afef0413483d0f1b2376c43ede9d`.
Merge `81fe3d6e23f806052243ccec2c77c1e06750d6aa` preserves all 64
main-only files and 91 own-only files byte-for-byte, with no overlapping
changed JSON leaves. Shared SSOT values/order survive on both sides; GOAL
is main plus exactly five own pending rows. The prior complete gate is
retained as historical evidence; **fresh final-tree acceptance is pending**.
Nothing from this batch has been pushed or published as an accepted PR.

## 2026-12-09: verified main e4e9 integration before final gate

On integrated source `81fe3d6e23f806052243ccec2c77c1e06750d6aa`, a fresh
26-module targeted invocation passed **687 tests / 371 subtests** in
292.55 seconds, with **0 failures, 0 errors, 0 skips**, including all nine
wiring modules. All six validators pass, covering 113 JSON modules. The five
register scripts are byte-idempotent; credits remain [1,1,0,1,2].

A fresh read-only re-audit verifies every relevant native source hash and
the unchanged digests of all five actual GUI/MCP results: **628 cases /
115 true flags**, pinned Godot 4.6.2, empty unexpected errors and owned
engines stopped. This reuses matching actual evidence rather than repeating
engine runs for unchanged code.

[Main e4e9 integration checks and union audits](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/maine4e9-integration-evidence.zip)
SHA256: `17068c256f4916186113374304ed862b08c10669ead263fe903f94ccde25cbc2`.

The final mirror and a complete fresh full gate on this integrated source
remain **PENDING**. Prior gate chunks are excluded; targeted acceptance
alone does not authorize publication of the batch.

## 2026-12-10: final terminal acceptance on main e4e9 candidate

Frozen source `ab2130b9b063a29d924c694fbee98455da577982` completed **9,413/9,413 tests in 194 chunks**,
**0 failures, 0 errors, 0 skips**, exit 0, in 14,633.16 seconds.
Independent audit reconciles every chunk result and its `Ran N` / `OK` log
with the exact census, and verifies all **6,483 frozen files unchanged**.
The physical emitted-class mirror passed **805/805 resources**. The repaired
ShootPattern mirror passed in the full gate; no stopped RED chunks were reused.

Matching integrated checks remain **687 targeted tests / 371 subtests**, all
nine wiring modules, six validators / 113 JSON modules and five byte-idempotent
registers. Native Windows GUI/MCP evidence is **628 cases / 115 true flags**,
Godot **4.6.2.stable.official.71f334935**, empty unexpected errors, matching
implementation/proof/result hashes. Source credits remain **[1,1,0,1,2]**.
The watchdog, driver and owned descendants ended; port 7777 is free and owned
locks are released. No other agent process was stopped.

[Complete gate, source manifest, logs and terminal audits](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/maine4e9-passing-full-gate.zip)
SHA256: `459dd1ac28403e1c5690483738cdf75e85358850c6cede3ca33241cbd41da5c5`.
[Archive member checksums](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/maine4e9-passing-full-gate-manifest.json).

The publication adds only this report, the archive/checksums and five own GOAL
status rows after the tested SHA; runtime/test/proof/SSOT source is unchanged.
The actual publication head is recorded by the PR and local publication audit.
Remote main `86aa152d4` adds N2651–N2655 across 156 paths. Read-only comparison
finds no conflicting changed leaves in the three shared SSOT files; this is
preparation evidence, not integration acceptance. Publish only this proven
branch, with main integration/merge pending. Any source-changing integration
requires fresh matching final-source validation before merge.

## 2026-12-10: terminal acceptance of main 86aa integration

Frozen source `a33b3b49edb3c91752747b5b27c986d82fd6c818`, integrating main
`86aa152d4ba2e2120ed96dedeb21246729eceef3`, completed **9,553/9,553 tests in
196 chunks**, **0 failures, 0 errors, 0 skips**, exit 0, in 14,964.69 seconds.
The independent terminal audit reconciles every chunk with its exact census
and `Ran N` / `OK` log, and verifies all **6,623 frozen files unchanged**.
The separate physical emitted-class mirror passed **805/805 resources**.
Owned watchdog, driver and descendants ended, owned locks are released and
port 7777 is free. No other agent process was stopped.

Matching integrated checks passed **687 targeted tests / 371 subtests**,
including all nine wiring modules, six validators / 113 JSON modules and five
byte-idempotent registers. Original actual Windows GUI/MCP results retain
matching source/proof/result hashes: **628 cases / 115 true flags**, Godot
**4.6.2.stable.official.71f334935**, empty unexpected errors and owned engines
stopped. These unchanged native results are reused without a duplicate engine
run. Source method credits remain **[1,1,0,1,2]**; historical RED is retained.

[Complete gate, source manifest, logs, native evidence and terminal audits](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/main86aa-passing-full-gate.zip)
SHA256: `1283bae70046e21989867b22b988eba6399576beb6416b4c48bd181ebb274043`.
[Checksums for all 430 archive members](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/main86aa-passing-full-gate-manifest.json).

This publication update changes only the report, own handoff/status rows and
archived evidence after the tested SHA. Runtime/test/proof/SSOT source remains
the tested candidate; the actual publication head is recorded by own PR #52
and the publication audit. Historical accepted source `ab2130b9b` was already
published at `c3bb30b91`; its earlier gate retains its original scope.

At terminal audit, remote main is `46d47f999468d73b6ef6b5a804dbbcf1fb3603fa`.
Its five VM commits N2656–N2660 add 131 changed paths; the reviewed three shared
SSOT files have no overlapping changed leaves against main 86aa. The main
GOAL attests 29 Linux GREEN scenes for those changes; absent Windows evidence
does not create duplicate OS debt. These reviews do not establish integration
acceptance. **Newer-main integration and merge remain pending**; any integration
changing source requires matching final-source checks before publication or
merge. This batch does not close the gameplay or accepted net Tier C backlog.

## 2026-12-10: terminal acceptance of main 46d4 integration

Frozen source `2cb23265e18ca2770161a33287263756c452bcc2` integrates main `46d47f999468d73b6ef6b5a804dbbcf1fb3603fa`.
The full gate passed **9,669/9,669 tests in 197 chunks**, **0 failures,
0 errors, 0 skips**, exit 0. Independent terminal acceptance reconciles
every chunk census with its result and `Ran N` / `OK` log and verifies
all **6,739 frozen files unchanged**. The separate physical emitted-class
mirror passed **805/805 resources**. Old gate chunks were not reused.

The original attempt stopped RED at **2,100 tests / 21 chunks** with
three BuildCountObjective compile failures: the local Godot global class
cache did not register SourceUIState after main integration. That RED and
terminal cleanup audit remain in the archive. A controlled editor import
registered the class; five unchanged modules then passed **20 tests / 192
subtests**, with five actual engine proofs and no source/assertion edits.
The accepted full gate below is a separate fresh attempt: **no original
RED-attempt chunks were reused**. The 805-resource mirror is reused only
for the identical frozen source. The selected diagnostic pass alone was
never treated as full-gate acceptance.

Matching integrated checks passed **687 targeted tests / 371 subtests**,
including all nine wiring modules, six validators / 113 JSON modules and
five byte-idempotent registers. Actual Windows GUI/MCP results retain exact
source/proof/result hashes: **628 cases / 115 true flags**, Godot
**4.6.2.stable.official.71f334935**, empty unexpected errors and owned engines
stopped. Matching unchanged native evidence was reused without duplicate
engine runs. Source method credits remain **[1,1,0,1,2]**.

Owned watchdog, driver and descendants ended; owned locks are released and
port 7777 is free. No other agent process was stopped. The main GOAL's 29
Linux scene attestations for N2656–N2660 were retained at their stated scope;
they do not create an obligation to repeat proof on Windows.

[Complete gate, source manifest, logs, native evidence and terminal audits](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/main46d4-cachefixed-passing-full-gate.zip)
SHA256: `62f081e5736a1502de89f1c4ebb85c6506a994a10903de450a7749dd8adbc221`.
[Checksums for all 467 archive members](evidence/2026-12-09-windows-n3018-n3022-shoot-mirror/main46d4-cachefixed-passing-full-gate-manifest.json).

Only own report/handoff/status rows and archived evidence change after the
tested source. Runtime/test/proof/SSOT source remains unchanged. The actual
publication head will be recorded by own PR #52 and the publication audit.
Historical a33b3b49e/9,553-test acceptance published at b2bbe539b retains its
original scope. Remote main at terminal audit was `04c2f471b7e272577c5244cf946df8552aa1ae8d`. That newer main is outside this gate claim; integration and matching validation remain required before merge. This does not close the 3,481-method gameplay
scope or accepted net Tier C work.
