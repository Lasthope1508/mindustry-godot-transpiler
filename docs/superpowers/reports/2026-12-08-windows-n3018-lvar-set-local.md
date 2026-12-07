# N3018 — actual LVar.set, local verification

Base main: `4146d4d554288fa39f4d583e530156d696f2d8b8`.
Local prerequisite HEAD: `1a7d91e0c9ff3097d9d27da854d7f763464e6f5e`.
Status: leaf implementation verified locally; **in-progress, zero accepted
method credit**, planned credit one. Batch mirror/full gate and actual
LExecutor caller integration remain pending. This report is not publication
acceptance or a claim that the Windows gameplay backlog is complete.

## Source and implementation

Pinned `core/src/mindustry/logic/LVar.java` SHA256:
`db28e2304d1b92f3dc8eb5ce75abd8c392eb6463fec0970683b86a3d1df2e5c3`.
Six FREE checks found no existing method or unique body owner. N3018 replaces
only the previously unimplemented `java_method_set_14` body, preserving the
seven existing fields and all accepted typed method bodies.

The generated binding copies `isobj`, then either the same object reference
while preserving numeric bits, or the numeric value through lexical base
`invalid` while preserving the stale object reference. There is no constant
guard and no virtual setter/getter dispatch. Checked null dereference returns
an explicit THROW before any destination write; normal completion is
NORMAL_VOID. Host argument/type assertions are binding preconditions, not
implementations of source Java exceptions. Derived LVar receiver ancestry is
checked using actual Script resources and their base scripts.

## Evidence

- Behavioral/source-registration RED: three failures and one pass before
  implementation. An earlier import/cwd failure is retained separately and
  does not count as behavioral RED.
- First native fixture attempt exposed Variant inference parse errors;
  explicit String annotations repaired setup without changing assertions.
- Initial ancestry check rejected legal derived receivers. Its RED is
  retained; walking actual base scripts fixed the rejection. Derived-target
  state and NORMAL_VOID assertions prevent a no-op from passing vacuously.
- Final affected tests, both runtime foundations, historical receiver and
  numeric tests, and all nine wiring modules: **55 tests / 270 subtests
  passed**, 267.21 seconds, terminal exit 0.
- Registry, ledger, contracts, schema, source catalog and all **113 JSON
  modules** validate with zero errors. Register verify/register/verify is
  byte-idempotent; every preceding canonical registry/ledger value is unchanged.
  The first byte-idempotency check failed because registering existing entries
  still rewrote files. The register now skips mutation when both records already
  match; the same byte check passes. No behavior assertion was changed.
- Visible native Godot **4.6.2.stable.official.71f334935**, connected through
  MCP runtime port 7777: **280 matrix cases, 21 flags true**. MCP invokes a
  fresh proof run; two stdout payloads agree with the MCP state. Unexpected
  engine errors are empty. Owned engine ended and port was released.
- Independent Microsoft OpenJDK 17.0.19 oracle compiles the **unmodified
  actual upstream LVar.java** and executes the same matrix plus alias,
  derived-dispatch, null and caller checks. All 21 observations agree with
  native Godot. Compile-only dependency stubs are not dependency proofs.

The matrix covers both destination constant flags and prior modes, ten exact
binary64 inputs, six object payloads and the numeric branch. Additional checks
cover self-alias, shared mutable payloads, interleaved calls, preserved unrelated
fields, lexical static dispatch, null and same-Throwable propagation through
two fixture callers.

Historical whole-class hashes retain their original constants. Only newly
selected `set_14` is restored to its old stub for older snapshot comparisons.
The N3018 test independently restores that one stub and verifies the entire
preceding class hash, including accepted N3014–N3017 implementations:
`3e7b124763cbf541ac85a71f58be354a4d871bb5b04132c045eaba0fcc6ae3a3`.

## Limits and next action

The two callers in this proof are explicit fixtures. Actual `SetI.run`,
`SelectI.run` and LExecutor live execution are not accepted by this result.
Throwable resources implement identity/ancestry skeletons only; constructors,
messages, causes, stack traces, suppression and catch/finally remain open.
No whole-class lifecycle or general exception lowering is claimed.

Catalog/idempotency review is complete. Preserve evidence and commit locally.
Continue the selected real caller graph after fresh FREE checks. Run final
batch mirror and full gate on the exact publication tree before pushing.

[Local evidence archive](evidence/2026-12-08-windows-n3018-lvar-set-local/local-evidence.zip)

ZIP SHA256: `5f6eba4603f531f41995296dda0940b6146af3f91a75543656d833716b165584`. Contains original REDs, terminal tests, validators,
Java source/oracle and native GUI/MCP transcripts; 25 source artifacts.
