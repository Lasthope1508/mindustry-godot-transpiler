# N3002 — StatusEntry setter and receiver identity

Windows gameplay slice based on main `f2c74b0e7a79e59bce92b27cca2c561fb552ba13`.
Mindustry pin: `2bdedfed25932ebf11330d3584092c50e2e26d96`;
Arc pin: `f30acd23ece4b626b755660d56c1b0d4aaf46aed`.
Exact source: `core/src/mindustry/entities/units/StatusEntry.java:14-18`;
receiver declarations at lines6-12.

The setter assigns the supplied nullable effect reference and time to the
existing receiver, then returns that exact receiver through an `entry` state
envelope. It does not clone or mutate the effect, clamp/decrement time, reset
multipliers or allocate a replacement StatusEntry. All eight other source
fields and transport extensions remain unchanged.

## Scope and registration

The input and output both reference a full ten-field StatusEntry frame schema.
Eight untouched source fields are damageTime, damageMultiplier, healthMultiplier,
speedMultiplier, reloadMultiplier, buildSpeedMultiplier, dragMultiplier and
armorOverride. Their declarations/initializers provide source evidence, not
setter reset behavior. Effect remains an opaque nullable reference; proof time
values are exactly representable as Java float and the setter adds no arithmetic.

Helper-only scope: generated java_method_set_0, live status apply/tick/expiry,
pooling, allocation and StatusEffect behavior remain deferred. No PortGame,
VM family, generated wrapper, project/import/UID or upstream changes belong to
this publication. SSOT additions: ledger+1, contracts+1, schemas+3, symbols+14;
all existing entries are unchanged. Original snapshot counts: 2012/1999/3788/12754
respectively. Generic return-this syntax elsewhere is not ownership of this
previously unclaimed StatusEntry setter.

## Validation

Three static tests were RED before implementation and GREEN afterwards. Parent
independently verified 18/18 source expressions and targeted 4/4, including actual
Windows Godot. Native MCP on 4.6.2.stable.official.71f334935 passed all 16 behavioral
flags plus registry checks and matches; errors were empty. Proof checks receiver,
alias and effect identity; later mutation visibility; all eight nondefault fields;
extension identity/key count; old effect preservation; null/repeated calls; and
negative/zero/fractional time. The owned project was stopped and TCP7777 freed.
Independent read-only review found no concrete issue.

Wiring: 32/32 tests and 250 subtests PASS. Four canonical validators, catalog
linkage and registered JSON validation report zero errors. Parent registration
is byte-idempotent across all 113 JSON files.
Full gate: **7341 tests**, exactly the two confirmed baseline failures,
zero errors/skips and zero new failures. All four N3002 and 32 wiring tests pass
in the frozen 6099-file runtime/test/config context. This is not an
all-green claim. Full source hashes and resumable chunk logs are in the ZIP.

The existing C05 separator liquid/efficiency failure and Windows audit source-path
ordering failure remain pending. Both were independently reproduced before this
work and retained through N3001 main integration. No baseline implementation,
assertion or shared tooling is changed to hide them.

## Main integration checks

Preserved main `ee4032845d9f072d27343bdb82cd6ea0bcd06a89` and its already-published slices.
Every existing main entry is unchanged. Owned additions remain ledger+1,
symbols+14, contracts+1 and schemas+3. Parsed candidate totals are
2014 ledger, 12759 symbols,
2001 contracts and
3792 schemas. All five owned code,
proof and registration/test blobs match the original full-gate snapshot.

Affected integration checks: **4496 tests across 41
modules**, from a refreshed 7349-test census. Exactly the same two
baseline failures, zero errors/skips and zero new failures. Selection covers
test modules referencing changed main helpers, N3002, all wiring modules and
generic source-symbol/parity/playable checks. Canonical validators, catalog
linkage and registered JSON modules also pass. This is an affected rerun; the
7341-test full gate above retains its original tested context.

See [integration summary](evidence/2026-12-03-c08-status-entry-set/integration-summary.json).
The ZIP retains exact source hashes, module selection and all raw logs.

## Evidence and next work

Evidence: [summary](evidence/2026-12-03-c08-status-entry-set/summary.json),
[owned source blobs](evidence/2026-12-03-c08-status-entry-set/tested-source-blobs.json),
[raw logs and full context](evidence/2026-12-03-c08-status-entry-set/engine-evidence.zip),
[SHA256 manifest](evidence/2026-12-03-c08-status-entry-set/manifest.sha256).
Actual Godot PASS on Linux OR Windows suffices; no duplicate-platform debt.
The recurring schedule remains paused. BuildPlan.set and EntityGroup accessor
research is prepared, subject to fresh ownership checks and allocation.

## Generated receiver follow-up — N3010

[N3010](2026-12-06-c08-status-entry-generated.md) supplies actual generated ten-field/default allocation and return-self setter binding using this N3002 helper; zero duplicate source-method credit. This supersedes only the generated-null/allocation deferral. This report remains a record of its original helper-only snapshot; Pools/StatusComp/effect/live status lifecycle remains open.
