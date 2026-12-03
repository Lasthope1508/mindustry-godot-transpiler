# N3003 — BuildPlan setter and selected-block rotation

Windows gameplay slice based on main `dcbca62d23a9a3ef6e265732e9d470fde7a7c717`.
Mindustry pin: `2bdedfed25932ebf11330d3584092c50e2e26d96`;
Arc pin: `f30acd23ece4b626b755660d56c1b0d4aaf46aed`.
Exact source: `core/src/mindustry/entities/units/BuildPlan.java:133-140`.

The helper mutates the existing receiver in Java order: assign x/y, compute
rotation through existing N1360 only for a nonnull selected block, assign that
block reference, clear breaking and return the same receiver via `plan`.
A null block retains the old rotation. The selected block's current rotate and
lockRotation fields drive the existing callee; no formula, defaults or clamps
are copied into this helper.

## Scope and registration

Reuses the canonical full twelve-field `source_build_plan_frame` without changing
its N3000 owner, metadata or copy rules. The new input/result wrappers explicitly
describe an existing receiver: N3000 copy initialization does not apply.
All seven untouched source fields (config, progress, initialized, stuck,
cachedValid, worldContext, animScale) and extensions are preserved. Selected
block is a required nullable Dictionary projection with rotate/lockRotation;
its exact reference is retained and its contents are not mutated. Projection
symbols alias the existing N1360 canonical field identities.

N3000 function text and original worktree prefix bytes remain unchanged. Every
existing canonical entry, including N3000 and N1360, is unchanged. Additions:
ledger+1, contracts+1, schemas+3, symbols+8. Original snapshot counts are
2015 ledger, 2002 contracts, 3795 schemas and 12767 symbols.

Generated `java_method_set_8`, parameterized constructors and live-world plan
creation/mutation remain deferred. This implements the source-method state
boundary, not complete BuildPlan lifecycle or gameplay parity. No PortGame,
VM-family implementation, generated wrapper, upstream, project/import/UID
change belongs to this publication.

## Validation

Three static tests first failed for absent slice/evidence/contract, then passed.
The draft's two projection statuses were rejected by the registry enum; changed
`alias` to the valid `source-backed`, preserving source declarations and alias_of
links. No behavior or assertion was weakened. Parent verified16/16 expressions.

Own targeted4/4 and existing N3000 neighbor4/4 PASS, including both actual Godot
scenes. Native Windows Godot4.6.2 MCP passed13 behavioral flags, two registry
flags and matches=true; runtime errors were empty. The owned project was
stopped and TCP7777 freed. Cases cover receiver/block identity, alias visibility,
null retention, all four flag combinations, negative/>3 rotations, selected
versus old block flags, all seven nondefault preserved fields and extensions.
Independent read-only review found no concrete issue.

Wiring32/32 plus250 subtests PASS. Four canonical validators, catalog linkage
and registered JSON validation report zero errors. Register rerun is
byte-idempotent across all113 generated JSON files.
Full gate: **7353 tests**, exactly the two confirmed baseline failures,
zero errors/skips and zero new failures. All four N3003 and 32 wiring tests pass
in the frozen 6111-file runtime/test/config context. This is not an
all-green claim. Full source hashes and resumable chunk logs are in the ZIP.

The two existing baseline REDs remain pending: C05 separator liquid/efficiency
and Windows audit source-function path ordering. They are not hidden or repaired
in this slice. No full-gate all-green claim is made.

## Main integration checks

Preserved main `51deb793371c32cb7a6d7aab5d18f14b961b3a61` and its already-published slices.
Every existing main entry is unchanged. Owned additions remain ledger+1,
symbols+8, contracts+1 and schemas+3. Parsed candidate totals are
2017 ledger, 12773 symbols,
2004 contracts and
3799 schemas. All five owned code,
proof and registration/test blobs match the original full-gate snapshot.

Affected integration checks: **4492 tests across 40
modules**, from a refreshed 7361-test census. Exactly the same two
baseline failures, zero errors/skips and zero new failures. Selection covers
test modules referencing changed main helpers, N3003, all wiring modules and
generic source-symbol/parity/playable checks. Canonical validators, catalog
linkage and registered JSON modules also pass. This is an affected rerun; the
7353-test full gate above retains its original tested context.

See [integration summary](evidence/2026-12-03-c08-build-plan-set/integration-summary.json).
The ZIP retains exact source hashes, module selection and all raw logs.

## Evidence and next work

Evidence: [summary](evidence/2026-12-03-c08-build-plan-set/summary.json),
[owned source blobs](evidence/2026-12-03-c08-build-plan-set/tested-source-blobs.json),
[raw logs and full context](evidence/2026-12-03-c08-build-plan-set/engine-evidence.zip),
[SHA256 manifest](evidence/2026-12-03-c08-build-plan-set/manifest.sha256).
Actual Godot PASS on Linux OR Windows suffices; no duplicate-platform debt.
The recurring schedule remains paused. EntityGroup accessor research is ready,
unallocated and subject to fresh ownership checks in a later turn.
