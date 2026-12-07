# Windows N3014-N3017 - final integrated batch acceptance

Status: final integrated mirror/full gate PASS. This report accepts tested source `a2bc5b0e6f12aed898a0c416361dd84c8383508c`, incorporating main `dac3e34a0dcc7d009941c961ef772291f9422819` through additive integration `440c2706c2bacd7966322a5037cca1df18957743`. Publication uses the existing own PR #50. No merge is claimed by this report.

## Result and reproducibility

- Full Python gate: **7,970 tests / 180 sequential chunks, zero failures, errors or skips**, terminal exit 0. Elapsed 15,214.500 seconds. Expected baseline is empty; no failure exception or retry waiver was used.
- Final mirror: 1 test / **803 subtests**, PASS, zero failures/errors/skips.
- Independent terminal audit reconciles every chunk JSON and log with the exact ordered census, verifies all 35 own test IDs, all nine N3017 tests and 120 incoming-main tests, and hashes **5,013 source files** against the frozen source manifest and normalized Git blobs of the tested commit. Earlier 7,841 IDs remain present; the census adds 129 tests. No source mutation occurred during the gate.
- Watchdog and driver identities are no longer live; exclusive locks were released by owned cleanup. No other agent process was stopped. The archive includes raw logs/results, census, freeze, independent audit and seven orchestration scripts with an integrity manifest.
- This packaging commit changes documentation/evidence only. Its source bytes must remain identical to the tested source. The older 7,841-test PASS on `7ff856273` remains historical evidence for that older tree, not a substitute for this integration gate.

## Batch scope

N3014 provides actual generated LVar fields/constructors and nine state-machine methods. N3015 adds actual source-qualified Damage.Collided set/reset (two methods); N3016 adds required-constructor LogicLink.copy (one method); N3017 adds actual LVar.numf/numfOrNan/numi (three methods). Total incremental credit is **15 source methods**, with no extra credit for constructors, receiver fields, inspection or binding prerequisites.

Visible Windows Godot 4.6.2 plus real MCP proofs remain in the per-slice archives: N3014 49 flags, N3015 73/44, N3016 21, N3017 83/83/85, all passing with no unexpected runtime errors. See [LVar receiver](2026-12-07-c08-lvar-generated-receiver.md), [Collided](2026-12-07-c08-damage-collided-generated-receiver.md), [LogicLink](2026-12-07-c08-logic-link-generated-copy.md) and [numeric accessors](2026-12-07-c08-lvar-numeric-accessors.md).

Two previously preserved full-gate fixture failures were corrected minimally: C06Pause startup completion and C06PowerShouldConsume headless completion. Their original RED, unchanged assertion review and passing native reruns are linked in the [prior batch report](2026-12-07-windows-n3014-n3016-final-batch.md). N3017 preserves its separate decimal-input fixture RED and exact-byte input correction; expected values and assertions were not relaxed.

## Main integration and boundaries

Incoming N2606-N2610 and all existing VM owner values were preserved by strict three-way additive SSOT union. The selected integration rerun passed 147 tests including 32 wiring tests / 250 subtests; six validators and byte-idempotency passed. The first CRLF-only idempotency RED and diagnosis are retained in the integration archive. The restricted fetch refspec issue was corrected; latest-main review uses an explicit main-to-origin/main refspec and live remote SHA comparison.

Canonical final counts: registry 13,165; ledger 2,064; contracts 2,166; schemas 4,036. Source counts do not claim complete gameplay or whole-class support. LVar building/team/numfWorld/set/toString and logic lifecycle, LogicLink.trySet/live callers, Collided pooling/live callers, remaining gameplay and owned families remain open. Java abrupt-completion transport and actual array/receiver foundations require separate source-backed slices. Linux OR Windows matching native PASS suffices; no duplicate-platform debt is introduced.

## Evidence

[Full integrated gate archive](evidence/2026-12-08-windows-n3014-n3017-final-batch/full-gate-evidence.zip) (384 entries), [main integration RED/GREEN archive](evidence/2026-12-08-windows-n3014-n3017-final-batch/main-integration-evidence.zip), [SHA256 manifest](evidence/2026-12-08-windows-n3014-n3017-final-batch/manifest.sha256).

Full-gate ZIP SHA256: `0c4a0bc417328f8efece42cbb2bb5962936aef0608e05f1c6dd78259920c11d8`.
