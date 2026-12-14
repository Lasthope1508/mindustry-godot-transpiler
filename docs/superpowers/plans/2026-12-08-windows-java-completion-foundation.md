# Windows Java completion foundation — implementation in progress

Owner: Windows gameplay line. Zero source-method credits; no N allocated to
the compatibility carrier. Existing VM families and N3014–N3017 ABI remain intact.

## Why this is required

[Native diagnostic](../reports/2026-12-08-windows-native-abrupt-diagnostic.md)
shows leaf failure does not stop its callers on the tested engine. A typed
default return cannot represent Java abrupt completion faithfully. The design
specification allows handwritten compatibility runtime separate from generated
gameplay; JLS 14.1 supplies the normal/abrupt completion distinction.

## Carrier ABI and current evidence

`src/runtime/JavaCompletion.gd` carries NORMAL_VALUE(value), NORMAL_VOID, or
THROW(the same Throwable Object). Normal null differs from void. Every source
caller/callback participating in future lowering must inspect the tag and
return the same THROW completion before its next source statement. There is no
singleton pending flag, rollback, automatic native-error interception, or
typed fallback entrypoint. `throwing` requires a non-null source Throwable;
the carrier does not construct or certify its Java class identity.

`register_java_completion_transport.py` records the generated adapter state,
constructor inputs and API in the canonical symbol registry with zero credit.
It appends one key without changing existing owners. It creates no fake Java
method, source ledger row or Dictionary-return contract for this object ABI.
The source catalog and schema/registry/ledger/contract validators remain strict.
Current validation: registry/ledger/contracts/schemas each zero errors; source
catalog zero errors; all 113 JSON modules loaded. Carrier native test plus the
nine standard wiring modules: 33 tests and 250 subtests passed. No full gate
has run on this changed source yet, so these results permit local progress only.

The original behavioral RED is missing runtime implementation. Registration
RED is missing generated ABI entry. A first native attempt also exposed a
missing global class cache in a fresh project; factory calls now use local
`new(...)` rather than depending on a pre-imported global class name. Original
failure evidence remains outside the repo in the validation task-state folder.

Headless Godot 4.6.2 proof currently passes 16 conditions: distinct value/null/
void outcomes, same Throwable and completion identity through two caller
frames, preserved prethrow mutations, caller noncontinuation, callback order,
handler/incrementer failure ordering and reentrant invocation isolation. The
selected graph is explicitly a fixture, not an emitted Mindustry call graph.
Its Throwable is opaque, without claimed Java ancestry. The reentrant fixture
consumes an inner result at a host test boundary; this is not Java catch/finally.

## Required next steps before gameplay acceptance

Checked-null prerequisite now has a separate local implementation:
`JavaReferenceOperations.require_receiver` returns the same non-null receiver
or a THROW carrying a fresh NullPointerException identity skeleton. Trusted
Script ancestry represents NullPointerException → RuntimeException → Exception
→ Throwable. `JavaExceptionIdentity` checks those resource identities and
rejects a host object's forged JAVA_NAME. It is not a general Java instanceof
implementation. The four skeletons do not implement Throwable constructors,
messages, causes, stack traces, suppression or other JDK method behavior.

An independent Java 17 null-field-read fixture records prethrow mutations and
two-caller noncontinuation. All 13 shared native Java/Godot observations agree;
Godot additionally checks normal completion retains the same receiver, for
14 native flags total. Original missing-operation and missing-registration RED
are retained. The exact JDK source artifact and four ancestry declaration hashes
are registered in `java_null_reference.generated_compatibility`; no JDK method
bodies were copied. Final affected test set (both foundation tests plus nine
wiring modules) passes 34 tests / 250 subtests. Validators remain zero-error,
including catalog and 113 JSON modules. This changes no gameplay, generated
Mindustry class, source ledger or method total, and remains local pending GUI/MCP
and final batch gate. The earlier carrier results above remain scoped to that
earlier snapshot.

Fresh unallocated LVar.set preflight on main `4146d4d55` found no exact method,
unique first field-assignment body, or canonical registry owner; candidate
register/test/proof files are absent. Its existing generated `set_14` is still
the untouched null stub. Binding/lowering must preserve accepted N3014–N3017
typed ABI and assertions; this preflight alone is not an N allocation or PASS.
Actual SetI.run and SelectI.run call sites have been located in upstream
LExecutor.java, but their generated caller lowering and acceptance remain open.

1. Add source-backed Throwable identity and checked operation lowering at the
   exact null/array/remainder source evaluation points. No eager validation,
   native negative indexing, swallowed host error or mutation rollback.
2. Lower the entire selected source caller/callback/overload graph to this ABI;
   preserve existing typed bindings as historical APIs without claiming they
   propagate abrupt completion. Reject unsupported callers explicitly.
3. Prove actual selected Java methods against pinned source, including partial
   mutation and two-caller sentinels. Source THROW expectations and unexpected
   engine errors remain distinct; unexpected engine errors must be empty.
4. Complete native GUI/MCP verification, affected/wiring checks and final batch
   mirror/full gate before any implementation push. No passing GUI/MCP or full
   gate is claimed for this new carrier yet.
5. Only then credit the newly implemented Java methods after FREE checks and
   registration. Compatibility transport itself remains zero credit. Java
   Throwable hierarchy, catch/finally and complete application lowering remain
   open until separately implemented and verified.

## N3018 local progress (2026-12-08)

The preceding unallocated preflight is historical. Root subsequently reserved
N3018 after the six checks and implemented actual generated LVar.set, retaining
all seven fields and preceding accepted bodies. Visible GUI/MCP and an actual
upstream Java differential agree on 280 matrix cases and 21 flags; unexpected
engine errors are empty. Final affected/wiring: 55 tests / 270 subtests pass;
six validators pass, 113 JSON modules, register byte-idempotent. Original REDs
are retained. See `../reports/2026-12-08-windows-n3018-lvar-set-local.md`.

This remains local/in-progress with zero accepted method credit. Real
SetI/SelectI/LExecutor integration and final batch mirror/full gate are pending.
The carrier/null identity skeletons are prerequisites, not complete Throwable
or Java exception behavior. No existing foundation or gameplay acceptance is
expanded beyond the exact proof graph by these results.

## N3019 actual source caller (2026-12-08)

Actual generated LExecutor.SetI now calls the virtual N3018 LVar.set binding
with explicit completion propagation. Its source constructor overloads and
two fields are zero-credit prerequisites. Final native GUI/MCP80 cases/24 flags
agree with an exact selected Java declaration oracle; errors0. Final changed
binding/owner-sensitive/wiring72 tests/317 subtests and six validators/113 JSON
modules pass. Earlier complete emitter/affected run658/294 also passed on the
same emitter source. The selected caller graph is verified locally; outer
LExecutor.runOnce/load and application lifecycle remain open. Both N3018 and
N3019 remain in-progress/credit0 until final batch acceptance; no mirror/full
gate or publication is claimed for this source. See the N3019 local report.

## Latest local checkpoint (2026-12-09; supersedes provisional labels above)

The N3018/N3019 zero-credit/in-progress notes above are historical snapshots.
The current N3018–N3022 local candidate carries five newly implemented source
methods, with no duplicate credit for N734. Its original full gate stopped
at 5,900/8,009 on a proof preload-alias rule; that RED is preserved, never waived.
Only three aliases in two own fixtures were renamed; original assertions and
resource paths remain unchanged. Fresh GUI/MCP reruns and the integrated
687-test/371-subtest suite passed on main `505b78e76`. Final mirror/full gate and
publication remain pending. See the current final-batch report for exact
source commits, evidence hashes, scopes and limits. Throwable lifecycle and
general exception/caller lowering remain open; this does not complete them.
