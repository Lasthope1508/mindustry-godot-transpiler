# N3007 — AI command and stance content types

Base main `4b02da16bcde09b9c7dc7b99bee476ab0e89e1b0`; pinned Mindustry `2bdedfed25932ebf11330d3584092c50e2e26d96`.

Ports the complete return bodies of `UnitCommand.getContentType()` (UnitCommand.java65–67) and `UnitStance.getContentType()` (UnitStance.java74–76). The Windows-owned `SourceUnitCommandState` and `SourceUnitStanceState` helpers take no inputs and each return exactly one transport key `content_type`, containing the qualified enum-name String `ContentType.unitCommand` or `ContentType.unitStance`. This uses the established N1319/N2493 enum representation. No enum ordinal, receiver state, defaults, constructors, callback behavior or VM ContentRegistry implementation is added. Semicolon cluster metadata reuses canonical N2581/N2582 support without validator changes.

Proof checks the exact keyset, String type, exact sibling-distinguishing value and repeated stateless results. Generated/live content dispatch, constructors and command/stance lifecycle remain open; this does not close either class or the Windows gameplay backlog. Linux OR Windows actual PASS suffices.

Three static tests failed as expected before implementation; exact RED is retained in the ZIP. Parent independently verifies source expressions, additive canonical entries, catalog/module linkage and byte-idempotent registration. Targeted own and neighboring content-loader modules pass; native Windows Godot4.6.2/MCP has **11 passing flags**, empty runtime/final errors and owned project stopped. Wiring passes32 tests with250 subtests.

Frozen full gate: **7421 tests**, exactly two existing baseline failures, zero errors/skips/new failures. Raw baseline tracebacks equal N3006. C05 separator behavior and Windows sourceFunctions audit ordering remain pending; assertions are unchanged. This is not an all-green gate.

Evidence: [summary](evidence/2026-12-04-c08-ai-content-types/summary.json), [tested blobs](evidence/2026-12-04-c08-ai-content-types/tested-source-blobs.json), [raw logs/context/RED](evidence/2026-12-04-c08-ai-content-types/engine-evidence.zip), [manifest](evidence/2026-12-04-c08-ai-content-types/manifest.sha256).

## Main integration checks

Implementation commit `360885676f308fce9c6ba74b74945e012fb0e808`. Preserved main `582e0b07de07752ca6871871eec33a838e187f82` and its already-published slices.
Every existing main entry is unchanged. Owned additions remain ledger+1,
symbols+2, contracts+2 and schemas+2. Parsed candidate totals are
2027 ledger, 12816 symbols,
2033 contracts and
3839 schemas. All six owned code,
proof and registration/test blobs match the original full-gate snapshot.

Affected integration checks: **3504 tests across 58
modules**, from a refreshed 7449-test census. Exactly the same two
baseline failures, zero errors/skips and zero new failures. Selection covers
test modules referencing changed main helpers, N3007, all wiring modules and
generic source-symbol/parity/playable checks. Canonical validators, catalog
linkage and registered JSON modules also pass. This is an affected rerun; the
7421-test full gate above retains its original tested context.

See [integration summary](evidence/2026-12-04-c08-ai-content-types/integration-summary.json).
The ZIP retains exact source hashes, module selection and all raw logs.

## Launch-mode clarification — 2026-12-05

The original editor_run evidence was Windows headless, despite its GUI metadata label. Actual engine PASS remains valid; original archives are unchanged. Fresh visible native GUI/MCP supplementation on the N3008 candidate passes all 11 N3007 flags, errors empty. See [mode correction](2026-12-05-windows-native-mode-correction.md) for exact scope and preserved transcripts.

## Generated-entrypoint follow-up — N3008

The two direct generated getContentType entrypoints are now connected by [N3008](2026-12-05-c08-ai-content-types-generated.md), with raw String return values proved. The original N3007 report records its helper-only scope; constructors, lifecycle and live callers remain open. Historical full gates retain their original tested snapshots.
