# N3022 — actual ShootSpread inheritance and source shooting

Parent: `ef9d39788a47d5565561ff7f5f434804d55fc44b`.
Latest fetched main: `c60060a6696d4b1c977022a6323827a2af1f7e2a`.
Status: local verified implementation, in-progress, accepted method credit zero;
planned two methods (`circle` and the three-argument `shoot`) pending final batch acceptance.

## Source and behavior

Unchanged upstream `core/src/mindustry/entities/pattern/ShootSpread.java`
SHA256: `de534621595c47ce4afbc79cd625632f954937e6633ef5746bcb41ac6b71de07`.
Six FREE checks, all registered SSOT modules and exact source were reviewed
before allocation. Source RED retained. No prior method/body owner found.

The generated receiver extends actual ShootPattern. Source constructors retain
inherited initialization and own spread=5f. Static circle allocates the lexical
ShootSpread class with float32 conversion of points before division; zero
produces positive infinity. The source override reads live shots, spread and
delays, rounds each Java float operation, and invokes the virtual four-argument
handler. Identical THROW/Throwable propagates, stopping subsequent callbacks
without rolling back prior effects. Constructors and fields earn no method credit.

Only the prior unimplemented local `java_method_shoot_1` stub is suppressed,
as explicitly approved by root. Source metadata keeps local index 1. The base
historical Dictionary projection remains compatibility-only, with no Spread
source binding or credit. Other source methods and prior canonical records
are unchanged.

## Inheritance metadata and validator repairs

Native RED demonstrated that redeclaring inherited JAVA_NAME constants fails
Godot parsing. Child metadata therefore uses its own complete qualified
container, with no inherited metadata fallback. Its exact base binding must
also validate, including source fields and virtual entry declaration.

Read-only review found acceptance bypasses in dispatch, package/enclosing
identity, constructor declarations/mode and reintroduced legacy shadowing.
Eight self-consistent metadata/binding/declaration mutations reproduced RED,
including missing completion transport. Closed source contracts now reject
all eight. The reviewer re-read the repairs and reported no concrete remaining
bypass in those paths. This validator establishes metadata/syntax linkage;
native runtime proof remains a separate requirement.

## Verification

- Godot 4.6.2.stable.official.71f334935, visible native GUI and real runtime MCP:
  108 matrix cases, 29 true flags, zero unexpected errors. Fresh MCP invocation
  agrees with both stdout payloads; owned engine stopped. Current runtime and
  proof hashes match that run exactly after the validator-only repair.
- Independent OpenJDK 17 compilation of complete unchanged ShootPattern and
  ShootSpread (compile-only Nullable/Mover stubs): 306 callback rows and 10
  circle rows match Java Float.floatToIntBits observations exactly. NaNs alone
  use that Java canonicalization; finite, infinity and signed-zero bits are exact.
- Proof discriminates three deliberate temporary mutants: omitted product
  rounding, omitted circle int-to-float conversion, and bypassing virtual
  handler4. Each produces the expected false flag/exit 1 without engine errors.
- Final emitter/affected/binding/runtime/wiring: 673 tests, 355 subtests PASS,
  332.15 seconds. Legacy projection subset: 12 tests, 10 subtests PASS.
- Six validators PASS, 113 JSON modules, nine positive generated bindings.
  Register and --verify PASS; all generated JSON byte-idempotent. Every prior
  canonical record and its order are preserved. Added only N3022, four symbols
  and one receiver schema; no API contract changes. `git diff --check` clean.

## Publication boundary

No final batch mirror/full gate, push or accepted method credit is claimed.
N3018–N3022 still require final-tree batch adjudication, mirror and full gate
0F/0E before publication. Weapon/VM Turret callers, other pattern subclasses,
full Throwable/catch/finally and the separate net Tier C handoff remain open.
Linux OR Windows PASS suffices; no duplicate-platform debt is introduced.

[Evidence archive](evidence/2026-12-08-windows-n3022-shoot-spread-local/local-evidence.zip)
contains the original RED results, native/Java observations, mutation checks,
final verification and an integrity manifest.
ZIP SHA256: `4c16462fec42d124c203a8e36ed3e7b1ba168812f6cab349569b152e7b04e881`.
