# N3019 — actual SetI.run and virtual completion caller

Base main: `4146d4d554288fa39f4d583e530156d696f2d8b8`.
Local parent: `5d1aaefc512ae554aeab941ddc89563b5a6cbf34` (N3018).
Status: locally verified, **in-progress / zero accepted method credit**, planned
credit one. Final batch mirror/full gate and publication remain pending.

## Source behavior and allocation

Pinned `core/src/mindustry/logic/LExecutor.java` SHA256:
`b88608160ec9ba7dc12057325c27cc9a995d7b8bcec08354ac0265f9e1761f38`.
Six FREE checks preceded allocation. No exact method/body owner, qualified
generated nested resource or planned register/test/proof path existed. Broad
`set_i` substring matches were unrelated SectorPreset.isHidden owners.

The emitter now emits the actual static-nested `LExecutor.SetI` resource with
source-qualified identity, the two nullable `LVar` fields `from/to`, and the
source zeroarg and two-reference constructor overloads. Package-private noarg
visibility is retained in metadata; host allocation is an explicit argument
array of length zero or two. Constructors/fields earn zero extra credits.
The complete enclosing source is token-guarded before selected resource output;
the entire existing generated outer LExecutor is byte-preserved.

`run` checks current `to` at the first source dereference, then reads
`to.constant`. Constant targets skip the call even with null `from`. Otherwise
the actual virtual `to.java_method_set_14([from])` executes exactly once; its
same THROW and Throwable identity propagate without rollback. Normal source
void becomes NORMAL_VOID. `exec` is unused, so valid null is accepted without
an invented dereference. Base LVar.set still throws on null `from`, whereas a
source override may accept it. No eager null validation of `from` is added.

## Verification and retained failures

- Initial RED: missing source registration, missing generated nested output,
  missing proof and source guard behavior (7 failures / 1 pass, including
  mutation subtests). No implementation preceded this RED.
- First targeted run exposed line-ending mismatch in a manually saved selected
  resource. Re-emitting only that resource through the canonical writer fixed
  it; byte-comparison assertions remain intact. Targeted: 4 tests / 4 subtests.
- First source catalog check rejected incomplete binding metadata. A separate
  expected-failure test then showed the old typed-return validator cannot
  represent explicit void completion. The validator now has opt-in modes for
  exact NORMAL_VOID/THROW transport, actual Object reference storage and exact
  constructor overload signatures/order/visibility. Existing typed, implicit
  and required-constructor checks remain in force; no source ownership or
  missing binding exemption was introduced. It validates syntax/metadata,
  not constructor body correctness or automatic Java unwinding.
- Initial affected/wiring plus the complete emitter test module: **658 tests /
  294 subtests**, zero failures, 297.88 seconds. Later changes affect proof,
  binding metadata and validator only; emitter source is unchanged from that run.
- Independent read-only review identified a missing nonconstant virtual target
  accepting null `from`. Added that case to native proof and Java oracle;
  retained all original assertions. The review found no implementation mismatch
  and no bypass of existing validator checks within the declared scope.
- Final binding/owner-sensitive/affected tests, both runtime foundations and
  all nine standard wiring modules: **72 tests / 317 subtests**, zero failures,
  293.15 seconds. Includes old binding mutation/negative tests and source catalog,
  LogicLink, Collided and LVar.set regressions.
- Six validators: zero errors; **113 JSON modules**. Register
  verify/register/verify is byte-idempotent. All preceding canonical registry,
  ledger and schema records are unchanged.

## Actual native and Java evidence

Final visible Godot **4.6.2.stable.official.71f334935**, connected through real
MCP runtime port 7777: **80 matrix cases, 24 true flags**. The matrix combines
both constant flags, prior object/numeric modes, ten exact binary64 patterns
and object/numeric source branches. Additional assertions cover constructors,
self-alias, null receivers, current reference replacement, mutable payload
alias, virtual normal/throw paths, null-accepting override, source ordering,
partial side effects and two outer fixture callers. Fresh MCP `_ready` rerun
matches both stdout payloads. Unexpected engine errors are empty; the owned
engine ended and port was released. The earlier 23-flag run remains historical.

An independent Microsoft OpenJDK 17.0.19 oracle compiles the exact unchanged
upstream LInstruction and SetI declarations inside a minimal enclosing shell,
plus complete unchanged upstream LVar. All **24 observations / 80 cases** agree
with final Godot. This does not compile or validate all of LExecutor. Dependency
stubs are compile support, not dependency implementations. The initial JSON
reader mixed stdout with a JDK processor-group warning on stderr; separate
captured channels corrected observation, with original logs retained.

## Limits and continuation

This is a real selected caller of N3018, not only a leaf fixture. The two callers
outside SetI in the proof remain fixtures. Enclosing LExecutor.runOnce/load,
LAssembler and application lifecycle are open. Only participating
completion-aware overrides are accepted; native host errors are not translated
into source exceptions. Throwable resources still supply identity skeletons,
not full constructors/messages/causes/stack traces/suppression or catch/finally.

No full gate or mirror is claimed on this changed source. Commit locally,
continue the next source-backed batch slice, then freeze and run the final
mirror/full gate on the exact tree to be published. Linux OR Windows proof
is sufficient; no duplicate-platform run is owed.

[Local evidence archive](evidence/2026-12-08-windows-n3019-seti-run-local/local-evidence.zip)

ZIP SHA256: `7b8f78dc8daeb74d89f5e44c3edb8c4261a2e01990d36579d566d21a00bb36b0`; 46 source artifacts plus internal integrity manifest.
