# N3015 — actual Damage.Collided set/reset receiver

Local slice acceptance passed on top of `1491f831c32e9539ff28c680c7c1eed679fc828e`. **Final integrated mirror/full gate PASS; see [integrated batch acceptance](2026-12-07-windows-n3014-n3016-final-batch.md) for the exact tested SHA and evidence.** This report does not apply N3014's earlier full gate to this changed tree.

Two source methods: `Damage.Collided.set(float x, float y, Teamc target)` and `reset()` at Damage.java:663–678, upstream `2bdedfed25932ebf11330d3584092c50e2e26d96`. Implicit noarg construction and x/y/target fields are prerequisites with zero extra method credit.

The independent generated resource preserves static-nested identity and does not load the lexical outer Damage resource. set narrows x/y at the binding boundary to binary32, assigns x/y/target in source order and returns the same receiver. reset clears only target, retaining x/y including signed zero, NaN and infinity. Direct field inputs are source-valid binary32 values; nullable Teamc transport is opaque reference identity, without a Teamc implementation claim.

## Evidence

- Initial registration RED: both per-method tests fail because N3015 is absent. Native missing-resource RED has exact complete 73/44 flag sets, expected exit1 and no runtime errors.
- Godot Windows GUI 4.6.2 with visible windows and fresh MCP-dispatched `_ready`: **set73/73, reset44/44**, both initial and MCP stdout payloads agree; empty runtime errors; only owned processes stopped; port7777 checked sequentially.
- Final targeted plus wiring run: **653 tests, 0 failures, 0 errors, 0 skips**, including all32 wiring tests. A counted23-static-test rerun records all250 wiring subtests; the other9 native wiring tests have no subtests and their PASS lines are verified in the653 log. They were not repeated solely for counting.
- Six validators pass, positive generated-binding catalog verifies two declared methods, registration is byte-idempotent. All prior canonical values and their relative order are preserved; additions are five symbols, one slice and one schema, zero legacy API contracts.
- Physical emitted resources increase801→802; top-level Java source inventory remains801. Existing outer Damage source bytes are preserved after Git line-ending normalization. No PortGame or VM family behavior changes.

An initial broader selected run was intentionally stopped to apply independent review fixes; its partial log is retained and is not a complete-pass claim. An Array-default reflection mismatch was also retained as RED: Godot exposes the empty Array default as null in reflection. The fixture now pins the exact emitted `Array = []` declaration together with reflected ABI and real calls; behavior assertions and exact flag identities remain intact.

Independent review led to positive canonical-owner linkage, complete enclosing identity checks (with a separate RED→GREEN regression), exact Pool.Poolable source metadata, and a complete Damage token guard for package/import/modifier/source drift. Positive catalog checks are lexical linkage; runtime reflection/proofs separately establish loadability and behavior. Historical generated_owner metadata gains no retroactive validation claim.

A final diff check caught one extra generated blank line at EOF. The emitter now canonicalizes that whitespace; the receiver semantic text is unchanged. All13 per-method/source/native/binding tests were rerun and passed after this formatting correction.

## Limits and next step

Outer Damage behavior, pooling/Pool.Poolable runtime integration, live collision callers, general Java class initialization, arbitrary external GDScript writes and NaN payload preservation remain open. The token guard deliberately fails closed if the pinned Damage implementation changes. Linux OR Windows actual PASS suffices; no duplicate-platform debt.

The final Windows batch mirror and complete full gate passed; see [integrated batch acceptance](2026-12-07-windows-n3014-n3016-final-batch.md). Evidence is in `evidence/2026-12-07-c08-damage-collided-generated-receiver/`; the ZIP retains original RED, review, runner, fresh GUI/MCP transcript, selected source and test logs. Source manifests cover selected inputs only; raw CRLF and Git-normalized LF digests are distinguished.
