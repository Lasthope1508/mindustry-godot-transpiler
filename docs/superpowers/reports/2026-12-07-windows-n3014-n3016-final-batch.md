# Windows N3014–N3016 — final integrated batch acceptance

Full gate **7,841 tests / 179 chunks PASS**, 0 failures, 0 errors, 0 skips.
Tested source commit: `7ff856273be0dff92d6e748dd92d816197e3ca3b`. Elapsed driver time: 17900.670s.
Mirror: one test / 803 subtests PASS. Independent source/hash/census/log audit PASS.

## Implementation and accounting

This batch supplies actual generated receivers for LVar object/number state
(N3014, nine methods), Damage.Collided set/reset (N3015, two methods), and
LogicBlock.LogicLink.copy (N3016, one method). Constructors, field prerequisites,
inspection adapters and generated-binding catalog records earn no additional
method credit. These twelve methods do not establish full gameplay parity.

The integration includes main c772d08ee7f2f409efde9138c6eb4bf237321f9e.
Selected upstream source is pinned at 2bdedfed25932ebf11330d3584092c50e2e26d96.
The final gate source snapshot is 7ff856273be0dff92d6e748dd92d816197e3ca3b.
Any subsequent documentation/evidence-only commit must be identified separately
and checked to preserve that tested source snapshot.

## Evidence already observed

- Visible Windows Godot 4.6.2 GUI/MCP: LVar49, Collided set73/reset44,
  LogicLink21 flags all true; no unexpected runtime errors. Individual slice
  reports retain the exact proof scope, RED evidence and source manifests.
- Final integrated emitted mirror: one test / 803 subtests PASS. Physical
  emitted resources803 and top-level Java source files801 are distinct counts.
- The gate census contains 7,841 unique tests in179 sequential chunks,
  including all26 own selected test IDs. The four own native proofs and four
  generated-binding catalog checks completed PASS within this gate.
- The full gate is complete: all179 chunk JSON/log summaries agree,
  failures/errors/skips are empty, and all4,874 frozen source files match.

N3014's earlier full7,735 result belongs to its original snapshot. It cannot
substitute for the integrated7,841 gate. Inherited114 selected/wiring results
retain their original run SHA and explicit source-equivalence scope; they are
not relabeled as fresh runs on the final head.

## Preserved failures and fixture repairs

The first batch attempt stopped at300 tests with the C06 pause proof timeout;
the next main-integrated attempt stopped at400 tests with the C06 power-stamp
timeout. Both original RED attempts remain preserved, without exemptions or
reusing their partial chunks in the final attempt.

Minimal repairs detect the actual headless display backend and extend the
measured subprocess timeout180→300 seconds. Pause900ticks, power720ticks,
setup and behavior assertions remain intact. Targeted8 plus GUI/MCP51 pause
and targeted8 plus GUI/MCP29 power reruns passed. The power timeout involved
variable workload timing as well as the false command-line quit guard; the
guard alone does not explain the whole timeout.

## Limits and remaining Windows work

LVar's remaining numeric/type/conversion methods and live assembler/executor
lifecycle, outer Damage/pooling/live callers, and LogicLink.trySet/outer logic
block lifecycle remain open. Opaque references do not claim their underlying
Java entity/type implementations. The catalog's positive generated-binding
check covers only its three declared nested bindings, not every wrapper.

Linux OR Windows matching engine PASS is sufficient. There is no requirement
to rerun these methods on the other operating system. Windows gameplay scope
remains active; this batch does not complete the baseline3,481-method scope.


## Final evidence

[Full gate archive](evidence/2026-12-07-windows-n3014-n3016-final-batch/full-gate-evidence.zip) contains the exact census, source freeze, terminal progress, all179 chunk JSON/log pairs, mirror result and independent audit.

Archive SHA256: `80fbfcd6b9cfa408eede42b51df1c6106f558dcd7913927bf5d565e59e9a86ff`.

The archive also retains inherited targeted/wiring context with its original SHA; those entries are not relabeled as fresh final-head runs. Subsequent documentation/evidence-only packaging commits do not change the tested implementation. Git publication, required checks and merge state are established separately by the own batch PR.

## Subsequent main integration

Main N2606–N2610 was integrated locally after this snapshot acceptance. Its selected checks pass but its fresh final batch full gate remains pending; see [integration status](2026-12-07-windows-batch-main-dac3-integration.md). The7,841 result above is not relabeled as acceptance of that later source tree.
