# N3006 — EntityGroup ID counter

Base main `51454c1febea9baf25eff878a29f5d160d5dea5d`; pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96`.

Ports `nextId()` and `checkNextId(int)` from EntityGroup.java36–44, with the existing class-static `lastId` field at line19. Both helpers operate on the same explicit shared static-state frame; no per-group counter, fallback, clone or reinitialization is added. Only lastId is mutated; frame identity and extension data remain unchanged.

`nextId` resets at Integer.MAX_VALUE-2 (2147483645), returns the post-reset counter BEFORE increment in an id transport envelope, then advances the shared counter. `checkNextId` computes signed-int32 id+1 BEFORE integer max, including MAX_INT wrapping to MIN_INT. It preserves Java void through an actual GDScript ->void contract with no result schema or fabricated return key; existing canonical native-void support is reused.

Proof covers threshold-1/threshold/threshold+1/MAX_INT, MIN_INT/negative values, return ordering, integer types, shared aliases/interleaving and preserved extension identities. Existing N3004/N3005 bodies and Java order are retained. Generated/live static dispatch, EntityComp wiring and whole EntityGroup parity remain deferred. Linux OR Windows runtime PASS suffices.

Three static tests failed as expected before implementation; exact concise RED log is retained in the evidence ZIP. Parent targeted own and adjacent modules: **12/12 PASS**. Native Windows Godot4.6.2/MCP: **23 flags PASS**, empty runtime errors and owned project stopped. Wiring:32 tests with250 subtests passed. Registration byte-idempotent and SSOT/catalog/module validators pass; every prior canonical entry and key order is preserved.

Frozen full gate: **7385 tests**, exactly two independently confirmed existing baseline failures, zero errors/skips/new failures. Baseline traceback strings equal the previous N3005 full gate. C05 separator behavior and Windows sourceFunctions ordering remain pending; no assertion was weakened. This is not an all-green gate.

Evidence: [summary](evidence/2026-12-04-c08-entity-group-id-counter/summary.json), [tested blobs](evidence/2026-12-04-c08-entity-group-id-counter/tested-source-blobs.json), [raw logs/context/RED](evidence/2026-12-04-c08-entity-group-id-counter/engine-evidence.zip), [manifest](evidence/2026-12-04-c08-entity-group-id-counter/manifest.sha256).

## Main integration checks

Implementation commit `ac4543a11e2c58bb35db1b5ad5f35ac88c9d5159`. Preserved main `04815ef0a2709f12449ecda80bebaec59e9e2064` and its already-published slices.
Every existing main entry is unchanged. Owned additions remain ledger+1,
symbols+5, contracts+2 and schemas+4. Parsed candidate totals are
2024 ledger, 12798 symbols,
2019 contracts and
3822 schemas. All five owned code,
proof and registration/test blobs match the original full-gate snapshot.

Affected integration checks: **4520 tests across 47
modules**, from a refreshed 7405-test census. Exactly the same two
baseline failures, zero errors/skips and zero new failures. Selection covers
test modules referencing changed main helpers, N3006, all wiring modules and
generic source-symbol/parity/playable checks. Canonical validators, catalog
linkage and registered JSON modules also pass. This is an affected rerun; the
7385-test full gate above retains its original tested context.

See [integration summary](evidence/2026-12-04-c08-entity-group-id-counter/integration-summary.json).
The ZIP retains exact source hashes, module selection and all raw logs.

## Second main integration checks

Implementation commit `4c278ced945a106efd990b079a693118c674ec92`. Preserved main `c5981934d5e6c9a801d091b178e420a0ef4de259` and its already-published slices.
Every existing main entry is unchanged. Owned additions remain ledger+1,
symbols+5, contracts+2 and schemas+4. Parsed candidate totals are
2025 ledger, 12801 symbols,
2023 contracts and
3825 schemas. All five owned code,
proof and registration/test blobs match the original full-gate snapshot.

Affected integration checks: **3472 tests across 50
modules**, from a refreshed 7417-test census. Exactly the same two
baseline failures, zero errors/skips and zero new failures. Selection covers
test modules referencing changed main helpers, N3006, all wiring modules and
relevant source-symbol/global-contract checks and generic parity/playable checks. Unchanged family-specific symbol tests already passed in the previous integration. Canonical validators, catalog
linkage and registered JSON modules also pass. This is an affected rerun; the
7385-test full gate above retains its original tested context.

See [integration summary](evidence/2026-12-04-c08-entity-group-id-counter/integration-summary.json).
The ZIP retains exact source hashes, module selection and all raw logs.

## Generated static follow-up — N3011

[N3011](2026-12-06-c08-entity-group-generated-static-id.md) binds the actual base-script static lastId and typed nextId/checkNextId to unchanged N3006; zero duplicate method credit. This supersedes only their historical generated-static deferral. This report retains its original helper-only snapshot and historical gate results. Constructors, instance state, EntityComp/N1899/live callbacks and lifecycle remain open.
