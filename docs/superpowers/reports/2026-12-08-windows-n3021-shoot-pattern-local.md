# N3021 — actual ShootPattern virtual overloads

Local parent: `31b25e450a1e9603d9dd42d8d27c852c9507bd95` (N3020).
Implementation base main: `4146d4d554288fa39f4d583e530156d696f2d8b8`;
latest fetched main: `c60060a6696d4b1c977022a6323827a2af1f7e2a`.
Status: locally verified, **in-progress / accepted method credit zero**.
Planned new credit one for the three-argument entry, pending batch acceptance.
The two-argument body integrates N734 with zero duplicate credit.

## Actual behavior and source ownership

Pinned `core/src/mindustry/entities/pattern/ShootPattern.java` SHA256:
`8537cd72a52df5008c52d840d21feb0145030e6ed96b2ebda4c18e92a5cc578f`.
The six FREE checks found no owner for the three-argument source entry or its
forwarding body; N734 owns the two-argument loop/body. Root explicitly approved
that dependency/twin integration. All registered shards were read; allocation
and original source RED are retained. Existing N734 records remain unchanged.

The actual generated ShootPattern now stores source fields `shots=1`,
`firstShotDelay=+0f`, `shotDelay=+0f` on the receiver. Its signature-stable
three-argument entry virtually calls the same receiver's two-argument entry;
it ignores barrelIncrementer and does not eagerly dereference the handler.
The base loop re-reads live shots and delays after callbacks, converts i to
float32, rounds multiplication to float32, then rounds addition separately.
It invokes the actual virtual four-argument BulletHandler method, including
overrides of that default method. Null handler throws only on an executed
invocation; empty loops are normal void. Identical THROW completion and
Throwable propagate without rollback, preserving earlier callback effects.

Canonical actual bindings use qualified Java signatures, independent of AST
indices. A closed class contract adds only ShootPattern to the previously
selected interface mode. Top-level identity, exact generated resource,
public source modifiers, source fields, signatures and implicit constructor
are checked. Nested/interface and old indexed/constructor checks stay strict.
The validator establishes metadata/syntax, not automatic Java exception flow.

Every historical `java_method_*` projection body is byte-preserved, including
flip/copy; the entire old function tail SHA256 remains
`0d5afca244a461f40fb15e6b4eb768a197892d612cd92a3ad68927521dec2ced`.
Those Dictionary projections are not actual source completion bindings.
There is no PortGame, VM Turret or other agent gameplay edit.

## RED, review and final checks

- Initial RED: three expected failures for missing actual fields/overloads,
  N3021 registration and native proof. Separate binding RED rejected actual
  top-level identity under the old nested-only validator.
- Initial emitter/affected run: **622 tests / 67 subtests**, all pass.
- Independent review found two proof gaps: row-count-only arithmetic coverage,
  and no handler overriding the four-argument callback. Both were repaired.
  The final proof pins the independent Java matrix hash, adds the i=3 rounding
  discriminator and exercises normal/throwing four-argument overrides with
  a five-argument call counter fixed at zero.
- Mutation checks deliberately change only temporary project copies: omit
  intermediate float32 rounding, or bypass four-argument virtual dispatch.
  Each mutant produces its expected false proof flag, exit1 and no native
  runtime error; the unmodified resource passes. Original assertions remain.
- Final emitter/binding/native/standard nine-module wiring:
  **654 tests / 319 subtests**, all pass, 276.77 seconds.
- Existing shoot_pattern projection and facade tests: **12 tests / 10
  subtests**, all pass, 41.90 seconds; 2318 unrelated tests deselected.
- Six validators and generated-binding validation: zero errors, **113 JSON
  modules**, seven positively linked generated method bindings. Register
  verify/register/verify is byte-identical. Every preceding canonical
  registry/ledger/schema record remains unchanged.
- The read-only reviewer found no remaining concrete source/proof issue after
  examining both repairs. Runtime evidence is separately recorded below.

## Native GUI/MCP and Java differential

Visible Godot **4.6.2.stable.official.71f334935** through actual runtime MCP,
TCP7777: **128 matrix cases / 25 true flags**. Fresh `_ready` invoked through
MCP; two stdout payloads equal the MCP result. Unexpected errors are empty;
only the owned engine was stopped and the port released.

Matrix: two overloads × eight first-delay patterns × eight shot-delay patterns,
three callbacks each. **384 rows** match independent Java
`Float.floatToIntBits` observations. Finite, infinity and signed-zero bits
are compared exactly; NaNs alone use canonical NaN bits. The initial raw
comparison retained **four differences in NaN sign**, not value. Java does
not specify a NaN sign/payload for these arithmetic results. Both the initial
raw differences and final explicit comparison policy are in the archive.

Two additional four-shot vectors use first=-3f, delay=1+2^-23. At i=3 the
required rounded product/addition gives **0x35000000**, whereas omission of
the intermediate rounding gives 0x34c00000. All eight delay observations from
these vectors also match Java. Additional assertions cover virtual base3→
derived2, null-accepting overrides, same handler, default4→virtual5/null Mover,
virtual4 overrides, same THROW/Throwable, stopping at the first throw,
retained effects, ignored totalShots/incrementer, null zero/nonzero loops,
live bound growth/shrinkage and live delay mutation.

OpenJDK 17.0.19 compiles the **complete unchanged upstream ShootPattern** with
compile-only Nullable/Mover stubs. Only the selected overloads and nested
default callback are exercised; copy/clone, Mover and Runnable behavior are
not accepted by this compile or proof. Concrete override/handler witnesses
are fixtures, not completed Weapon/Turret gameplay callers.

## Publication boundary

No final batch mirror/full gate or publication is claimed. Next is actual
ShootSpread, including inheritance and metadata compatibility checks, then
freeze the batch and run mirror/full gate on the exact publication tree.
Full Throwable/catch/finally, copy/clone, Weapon/VM Turret loops and the newly
handed-off net Tier C queue remain open. Linux OR Windows evidence is enough;
no duplicate-platform debt is introduced.

[Evidence archive](evidence/2026-12-08-windows-n3021-shoot-pattern-local/local-evidence.zip)
contains 47 artifacts plus an internal integrity manifest.
ZIP SHA256: `5b5d2b8f3feb074f978524b445a6cd01de41d7292fbc4f4af8dfdfcbd6671996`.
