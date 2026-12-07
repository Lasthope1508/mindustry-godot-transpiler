# N3016 — required LogicLink constructor and lexical-base copy

Local slice acceptance passed above `84838074151fb6ccce300da2d02e97377f146b0c`. **Final integrated mirror/full gate PASS; see [integrated batch acceptance](2026-12-07-windows-n3014-n3016-final-batch.md) for the exact tested SHA and evidence.** No previous full gate is claimed for this changed tree.

Source: LogicBlock.java:219–254 at upstream `2bdedfed25932ebf11330d3584092c50e2e26d96`. Only `LogicBlock.LogicLink.copy()` earns one method credit. Six fields, its required four-argument constructor and the narrow inspection adapter earn zero additional credit.

The independent source-qualified static nested resource has required `(x:int32, y:int32, name:nullable String, valid:boolean)` construction, source assignment order x/y/name/valid and fresh null caches. Each copy allocates a fresh lexical BASE LogicLink using current fields, even when called on a derived receiver. It omits lastBuild/logicVar caches and preserves the source and all retained earlier copies. No noarg overload or Java defaults were invented. Registry inspection alone uses explicit source-valid `(0,0,null,false)` probe arguments for this exact resource.

## Verification

- RED: missing N3016 ledger registration and actual Godot missing-resource result with exact21 false flag identities, expected exit1 and zero unexpected errors, before implementation.
- Final targeted plus neighboring generated receiver/emitter/wiring coverage: **658 tests, 0 failures/errors/skips**. The result counts wiring **32 tests / 250 subtests** directly by module.
- Actual visible Windows Godot4.6.2 GUI plus fresh MCP `_ready` dispatch: **21/21 flags true**, initial and MCP stdout payloads agree, no runtime errors, owned process stopped and port7777 free. Required constructor ABI, nullable/unicode names, int32 extremes, new identity/cache omission, source preservation, retained-copy snapshots and derived→base allocation all passed.
- Six validators pass; the positive catalog now verifies three declared generated methods across this batch. Required constructor validation checks source parameter identity, names/types/order and absent defaults. Registration is byte-idempotent.
- All previous canonical values/order preserved; additions are nine symbols, one slice and one schema, zero legacy Dictionary API contracts. Physical resources802→803; top-level Java inventory remains801. Outer LogicBlock and existing LVar/Collided resource bytes remain unchanged.

Independent source review found no selected-method semantic blocker and prompted stronger retained-copy snapshots. All original19 proof assertions remain, plus positive inspection/registry checks; existing flag meanings were not weakened. The known Godot empty-Array default reflection representation is handled by pinning the actual emitted default declaration together with reflected ABI and real invocation.

## Limits and continuation

trySet, outer LogicBlock/LogicBuild and live logic-link lifecycle remain open. Reference markers are opaque transport, not Building/LVar construction; String contents/nullness are tested without a Java String reference-identity claim. Only source-valid primitive/reference domains are claimed, without arbitrary external GDScript write enforcement or general Java class initialization. Complete LogicBlock source token drift fails closed. Actual Linux OR Windows proof suffices.

This is the third slice in the N3014–N3016 Windows batch. Its final integrated mirror and complete matching full gate passed; see [integrated batch acceptance](2026-12-07-windows-n3014-n3016-final-batch.md). Evidence under `evidence/2026-12-07-c08-logic-link-generated-copy/` includes raw RED/GREEN, fresh GUI/MCP transcript, selected source hashes and canonical additions. Large unchanged context/canonical files use pinned Git-base/delta/hash references; the selected manifest is not a full batch source freeze. Raw Windows and normalized Git source digests are distinguished.
