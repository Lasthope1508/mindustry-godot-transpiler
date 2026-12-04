# N3004 — EntityGroup queries

Base main `e58f7df33ba75113fd29f813a13487a8ec1b58a2`; pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96`.

Ports `mappingEnabled()`, `isEmpty()` and `size()` from EntityGroup.java177–179,227–229,235–237. Mapping is nullable reference presence (an allocated empty map remains enabled). The Array projection contains logical Seq entries: its count is independent of backing capacity. Queries preserve all input references, order and contents and observe caller changes. No default state or entity fields are invented.

Generated dispatch, live Groups/physics lifecycle, mutation, ID allocation and spatial tree remain deferred. These are three source-method helpers, not complete EntityGroup parity or a newly audited remaining-method total. Linux OR Windows runtime PASS suffices.

Three static tests failed as expected before implementation; concise and original RED logs are retained in the evidence ZIP. Parent targeted own and adjacent modules passed. Native Windows Godot4.6.2/MCP: **17 flags PASS**, empty runtime errors and owned project stopped. Wiring:32 tests with250 subtests passed. Registration byte-idempotent and SSOT/catalog/module validators pass; every prior canonical entry and key order is preserved.

Frozen full gate: **7373 tests**, exactly two independently confirmed existing baseline failures, zero errors/skips/new failures. Baseline traceback strings equal the previous N3003 full gate. C05 separator behavior and Windows sourceFunctions ordering remain pending; no assertion was weakened. This is not an all-green gate.

Evidence: [summary](evidence/2026-12-04-c08-entity-group-accessors/summary.json), [tested blobs](evidence/2026-12-04-c08-entity-group-accessors/tested-source-blobs.json), [raw logs/context/RED](evidence/2026-12-04-c08-entity-group-accessors/engine-evidence.zip), [manifest](evidence/2026-12-04-c08-entity-group-accessors/manifest.sha256).
