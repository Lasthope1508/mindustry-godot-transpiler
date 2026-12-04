# N3005 — EntityGroup.useTree

Base main `3e6d809801776194267f694150e528ca94221e15`; pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96`.

Ports `useTree()` from EntityGroup.java173–175, using the existing `private QuadTree tree` field at line27. The exact result is `tree != null`: null is false; an allocated reference, including an empty projection token, is true. No tree size, bounds or occupancy is inspected. References and contents remain unchanged.

The input is an explicit opaque nullable QuadTree reference projection; the result Dictionary is a one-key transport envelope for the Java boolean return. Existing N3004 helper bodies are unchanged and Java method order is preserved. Tree allocation, spatial queries, generated dispatch and live Groups/physics lifecycle remain deferred. This completes one helper, not full EntityGroup parity or an audited remaining-method count. Linux OR Windows runtime PASS suffices.

Three static tests failed as expected before implementation; exact concise RED log is retained in the evidence ZIP. Parent targeted own and adjacent modules: **12/12 PASS**. Native Windows Godot4.6.2/MCP: **11 flags PASS**, empty runtime errors and owned project stopped. Wiring:32 tests with250 subtests passed. Registration byte-idempotent and SSOT/catalog/module validators pass; every prior canonical entry and key order is preserved.

Frozen full gate: **7381 tests**, exactly two independently confirmed existing baseline failures, zero errors/skips/new failures. Baseline traceback strings equal the previous N3004 full gate. C05 separator behavior and Windows sourceFunctions ordering remain pending; no assertion was weakened. This is not an all-green gate.

Evidence: [summary](evidence/2026-12-04-c08-entity-group-use-tree/summary.json), [tested blobs](evidence/2026-12-04-c08-entity-group-use-tree/tested-source-blobs.json), [raw logs/context/RED](evidence/2026-12-04-c08-entity-group-use-tree/engine-evidence.zip), [manifest](evidence/2026-12-04-c08-entity-group-use-tree/manifest.sha256).
