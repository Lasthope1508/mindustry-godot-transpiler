# N3006 — EntityGroup ID counter

Base main `51454c1febea9baf25eff878a29f5d160d5dea5d`; pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96`.

Ports `nextId()` and `checkNextId(int)` from EntityGroup.java36–44, with the existing class-static `lastId` field at line19. Both helpers operate on the same explicit shared static-state frame; no per-group counter, fallback, clone or reinitialization is added. Only lastId is mutated; frame identity and extension data remain unchanged.

`nextId` resets at Integer.MAX_VALUE-2 (2147483645), returns the post-reset counter BEFORE increment in an id transport envelope, then advances the shared counter. `checkNextId` computes signed-int32 id+1 BEFORE integer max, including MAX_INT wrapping to MIN_INT. It preserves Java void through an actual GDScript ->void contract with no result schema or fabricated return key; existing canonical native-void support is reused.

Proof covers threshold-1/threshold/threshold+1/MAX_INT, MIN_INT/negative values, return ordering, integer types, shared aliases/interleaving and preserved extension identities. Existing N3004/N3005 bodies and Java order are retained. Generated/live static dispatch, EntityComp wiring and whole EntityGroup parity remain deferred. Linux OR Windows runtime PASS suffices.

Three static tests failed as expected before implementation; exact concise RED log is retained in the evidence ZIP. Parent targeted own and adjacent modules: **12/12 PASS**. Native Windows Godot4.6.2/MCP: **23 flags PASS**, empty runtime errors and owned project stopped. Wiring:32 tests with250 subtests passed. Registration byte-idempotent and SSOT/catalog/module validators pass; every prior canonical entry and key order is preserved.

Frozen full gate: **7385 tests**, exactly two independently confirmed existing baseline failures, zero errors/skips/new failures. Baseline traceback strings equal the previous N3005 full gate. C05 separator behavior and Windows sourceFunctions ordering remain pending; no assertion was weakened. This is not an all-green gate.

Evidence: [summary](evidence/2026-12-04-c08-entity-group-id-counter/summary.json), [tested blobs](evidence/2026-12-04-c08-entity-group-id-counter/tested-source-blobs.json), [raw logs/context/RED](evidence/2026-12-04-c08-entity-group-id-counter/engine-evidence.zip), [manifest](evidence/2026-12-04-c08-entity-group-id-counter/manifest.sha256).
