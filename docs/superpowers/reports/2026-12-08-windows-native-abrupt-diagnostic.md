# Windows native abrupt-completion diagnostic — not a migration PASS

Base: `7ce006e1b6d73a0d8857ac98bce3d1e8c0393f71`. Engine: `4.6.2.stable.official.71f334935`.
Status: ten diagnostic observations complete; **zero source-method credit**, no slice number allocated, no gameplay acceptance. Expected native script errors are retained, not waived as passing gameplay errors.

## Observed result

All ten cases stop the failing leaf before its trailing mutation, but both middle and outer caller statements execute afterwards. The leaf's earlier mutation survives. Variant calls return null; typed float/int calls return 0.0/0. The six void/typed cases reproduce caller continuation rather than establishing Java stack unwinding.

| Fixture | Cases | Leaf after error | Middle / outer after error |
| --- | --- | --- | --- |
| Variant | null_direct, null_callable, index, assert | absent in 4/4 | present in 4/4 |
| Typed | null_void, callable_void, index_void, assert_void, null_float, null_int | absent in 6/6 | present in 6/6 |

Each noninteractive case exited 0, produced one sentinel payload and one expected SCRIPT ERROR, without timeout. Exit 0 alone is therefore insufficient evidence of normal Java completion. The archive retains exact ordered event payloads, stderr/stdout, fixture scenes/scripts, engine ownership records, runners and integrity hashes.

The initial `--debug` null_direct attempt entered the local interactive debugger. With DEVNULL stdin it repeatedly prompted and timed out after 30 seconds; its own runner terminated only its owned process. It produced no usable sentinel observation. That original failure is preserved under `initial-debugger-timeout/`; it is not included in the ten observations. The successful runs retain the same fixture scripts, omit `--debug`, and use `--ignore-error-breaks`. No global error filter or migration assertion was changed.

## Scope and next implementation requirement

This is an isolated **headless editor-binary diagnostic**, not a GUI/MCP gameplay proof, export/release certification, or proof of Java Throwable class identity, catch or finally behavior. All owned diagnostic engines ended and port 7777 was free at cleanup. No repository gameplay, SSOT, method totals, existing assertions or other agent process was changed.

These observations rule out assuming that these raw native faults automatically stop the selected source caller chain. Before accepting abrupt-capable LVar.set or ShootPattern/ShootBarrel behavior, implement and verify explicit completion transport across the whole selected call graph. Normal value/void completion and THROW must be distinct; THROW preserves the same Throwable object, source evaluation order and partial mutations. Every caller and callback must propagate THROW before subsequent source statements. A hidden global error flag or typed default-return facade does not satisfy this requirement.

Keep existing N3014–N3017 typed ABI and proof assertions intact. Compatibility transport earns no duplicate method credit. Source-backed registration, RED tests, checked operation lowering and native GUI/MCP positive/negative proofs remain pending. Expected source THROW records must be separate from unexpected engine errors, which remain required to be empty. Java catch/finally requires separate explicit lowering when introduced.

For ShootBarrel.flip, clone assignment precedes element mutations: length 1/2 or 4/5 failure must preserve the new partially modified array and original alias. For shoot, shots <= 0 must not access null arguments; zero complete triples throws at integer remainder, and argument evaluation may fail before null-handler invocation. Handler/incrementer throws must preserve prior effects and suppress later iterations plus caller sentinels. Source anchors: pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96`, `core/src/mindustry/entities/pattern/ShootBarrel.java`, `ShootPattern.java`; these requirements are pending, not established by this diagnostic.

## Verification and evidence

Documentation/evidence-only publication; source is unchanged from merged PR #50. The existing 7,970-test / 180-chunk 0F/0E/0skip full gate and 803-subtest mirror cover that unchanged source, as recorded in [batch acceptance](2026-12-08-windows-n3014-n3017-final-batch.md). No new full gate or gameplay proof is claimed for this report. Archive digest, ZIP CRCs, ten case outcomes, exact stage allowlist and unchanged source are checked before publication.

[Diagnostic evidence (49 entries)](evidence/2026-12-08-windows-native-abrupt-diagnostic/native-diagnostic-evidence.zip) · [SHA256](evidence/2026-12-08-windows-native-abrupt-diagnostic/manifest.sha256)

ZIP SHA256: `0686e5a5748c0afe8dbb2be6546259aba74b5959e628c0f786a96a1817572308`.
