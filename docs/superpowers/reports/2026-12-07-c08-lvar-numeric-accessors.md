# N3017 — actual LVar numeric accessors

Final acceptance update (2026-12-08): integrated source `a2bc5b0e6` passes mirror803 and full7,970/180, zero failures/errors/skips. See [final batch report](2026-12-08-windows-n3014-n3017-final-batch.md) and published evidence. Earlier local/pending wording below records the per-slice stage before this final gate.

Status: per-slice and final integrated batch acceptance PASS. Final mirror803/full7,970/180 is recorded in the linked batch report. The tested tree includes main N2606–N2610 via integration440c2706c. Earlier full7,841 evidence on7ff856273 remains scoped to its older source tree.

Source: LVar.java65–81 at upstream2bdedfed25932ebf11330d3584092c50e2e26d96. numf(), numfOrNan() and numi() earn three credits together. Existing seven fields, constructors, num() and invalid() retain their N3014 owners and nine credits. No persistent state/schema is added.

numf/numfOrNan read current fields directly, test invalid on the original binary64 through lexical-base invalid, then narrow valid numeric state to binary32. A finite value may narrow to signed infinity. Object mode tests reference nullness and ignores stale numeric state; null differs between0 andNaN. Neither getter calls virtual num/numOrNan.

numi calls same-receiver virtual num exactly once, then applies Java double-to-int semantics: NaN0, signed32 saturation, finite truncation toward zero. The registered _java_num_result temporary represents the source cast operand, not new receiver state or a new source parameter. Override effects are retained exactly once. Binding Array arguments remain transport for zero source arguments.

## Evidence

- Fresh FREE-check: no ledger declaration/body/registry owner for these three methods, only unimplemented generated null stubs;16 prospective files absent. The published prior own batch and live remote main were checked before allocating N3017.
- Original registration RED: three expected KeyError N3017 results before registration. Native RED: complete83/83/85 flag identities with matchesfalse, no parser/runtime errors, before implementation.
- Actual visible Windows Godot4.6.2 GUI plus fresh MCP deferred _ready dispatch:83/83/85 flags alltrue, initial/reinvoked stdout agree, no runtime errors, only owned PIDs stopped. Native source hashes and pre-export bytes are retained; an exact byte audit maps them to final files by removal of EOF blank lines only. Executable source and assertions are unchanged. The final GUI run follows a comment-only cleanup proven not to change executable statements/assertions.
- Final targeted21 PASS; selected acceptance67 PASS, including32 wiring tests/250 subtests. Six validators PASS. Registration is byte-idempotent; shared and three per-method --verify entrypoints pass.
- Independent AST review confirms the emitter changes only the three method bodies and return ABI entries. Every pre-existing registry/ledger value and relative order is preserved. Registry+3, ledger+1, contracts/schema unchanged; totals13,165/2,064/2,166/4,036. Positive catalog coverage remains three declared nested bindings; it is not claimed to cover these top-level metadata records.
- All original N3014 assertions remain. Its historical baseline hash is unchanged; only the three later wrappers are normalized before that historical check. The new preservation test separately pins the full N3014 resource after removing these new wrappers. Neither old methods nor prerequisites receive duplicate credit.

## Preserved input-fixture RED

The first targeted run passed20/21; numi boundary assertions failed. A native bit diagnostic found eight decimal literals had different binary64 bits from the independent oracle: e.g.0.9999999999999999 became1.0, and literal negative zero lost its sign. With the exact oracle byte inputs, all24 integer cases produce the original expected results. Only fixture input construction changed to explicit binary64 bytes; all expected values and85 flag identities remain. The original failing log, original fixture and diagnostic are archived; implementation was not altered by this correction. Float proofs already use exact byte inputs and widened binary32 expectations.

## Limits and continuation

numfWorld, building, team, set and toString remain open, as do LAssembler/LExecutor lifecycle and broader gameplay. No World.unconv formula/helper is copied and no VM ownership is transferred. Opaque object transport does not claim Java boxing/entity construction or general class initialization. Source drift of the complete pinned LVar token stream fails closed. The tests cover source-valid receiver/argument domains; arbitrary external GDScript field writes are not enforcement claims.

Linux OR Windows matching native PASS suffices; no second-platform debt is created. This is three more methods within the Windows gameplay scope, not completion of the3,481-method baseline.

Evidence: [summary](evidence/2026-12-07-c08-lvar-numeric-accessors/summary.md), [raw logs/source/MCP archive](evidence/2026-12-07-c08-lvar-numeric-accessors/engine-evidence.zip), [SHA256](evidence/2026-12-07-c08-lvar-numeric-accessors/manifest.sha256). The ZIP includes selected raw Windows sources and original failures; the final whole-batch freeze/full gate is published in the linked 2026-12-08 batch report.
