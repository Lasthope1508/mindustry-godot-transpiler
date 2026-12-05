# N3000 — BuildPlan samePos and selective shallow copy

Windows gameplay implementation starts from main
`1e5650efbc7a5b3435b2ad7600014f9b5ac6dab4` after ownership acceptance PR #34.
Pinned Mindustry source: `2bdedfed25932ebf11330d3584092c50e2e26d96`,
`core/src/mindustry/entities/units/BuildPlan.java:83–85,111–123`; field defaults
at lines 17–33. Arc pin remains `f30acd23ece4b626b755660d56c1b0d4aaf46aed`.

`samePos` compares x/y only. `copy` creates a distinct top-level frame, copies
exactly nine fields, shares block/config references, and leaves stuck and
cachedValid false and worldContext true as on a fresh Java instance. The
runtime has no added coordinate defaults, null guards, clamps or deep clone.
Two methods share one source-backed slice N3000 in a new independent
SourceBuildPlanState file. No existing VM family/runtime entry is replaced.

## Scope and contracts

This ports pure method semantics into registered Dictionary helpers. Generated
BuildPlan dispatch remains null and live construction/world lifecycle is not
wired by this slice; no full BuildPlan or gameplay parity claim is made.
Coordinates use a two-key input projection; copy input uses the nine assigned
fields; copied-result shape has twelve keys. All fields/nested references are
registered in canonical SSOT. Delta: ledger +1, API +2, schemas +7, symbols +28.
No existing SSOT entries, extension manifest/shards, PortGame, gameplay family
files, project settings, imported assets, UID or upstream checkouts are staged.
The original gate snapshot has 2005 done records; after preserving main N2569/N2570/N2571,
the checklist totals reflect the integrated canonical ledger (2008 done records), not from the highest N number or a parity percentage.

## Validation and failures retained

Initial three registration/contract/evidence tests were RED before implementation.
An independent review then found input projection metadata pointing at the full
result-frame schema. A new nested-reference assertion was RED before repair;
the register now creates explicit 2-key and 9-key projections. Runtime and
behavior assertions were unchanged. Registration verification is 42/42 source
expressions and rerunning the registration is byte-idempotent.

Final targeted module: 4/4 PASS, including actual Windows Godot proof.
Final Godot MCP debug capture: 13 behavioral checks plus registry_valid and
one_headquarter_per_ssot true, matches true, errors empty. Owned project stopped.
Engine: `4.6.2.stable.official.71f334935`.

A graphical Windows run (no --headless, OpenGL/NVIDIA RTX3050) also produced all
passing behavioral flags and empty stderr using an external SceneTree wrapper
that instantiates the unchanged proof. It ran before the metadata-only projection
repair; runtime/proof blobs are unchanged, and final metadata is checked by the
final MCP/targeted/gate runs. This is method behavior proof, not visual game parity.
The first graphical capture missed the runtime TCP connection although its engine
proof passed; a later capture encountered port contention and another stalled
before a proof payload. Those diagnostic attempts are preserved and are not
counted as passing runs. Only verified owned processes were stopped.

Wiring set: 32/32 PASS before projection repair; the final full gate includes
these modules again. All 113 canonical/shard JSON files parse. Three additional
plain-function Math source-text tests pass under pytest (outside unittest census).

Final full gate: **7313 tests, 2 independently confirmed pre-existing failures (C05 and Windows audit ordering), 0 errors, 0 skips; 0 new failures**. All four N3000 tests and all 32 wiring tests pass in this final context. This meets the current independently reproduced base, and is not an all-green gate claim.

The initial gate was intentionally stopped after independent review (300 completed
tests plus a partial chunk); its results are archived separately and not reused
for the repaired metadata. The final gate is sequential, with an explicit census
including the N3000 module and source hashes for recovery.

A clean detached checkout of exact base main independently ran both historical
baseline cases: C05 FAIL, UnitFactoryConsumerBinding PASS, errors zero. C05 fails
separator liquid/efficiency assertions before N3000; the older two-failure baseline
has improved. This slice does not alter those assertions or repair unrelated
consumer/liquid implementation. Any remaining baseline RED is reported as RED,
never as a new all-green gate claim.

The completed Windows full gate also exposed a sourceFunctions ordering mismatch
in test_audit_report_file_matches_current_godot_source. The exact test fails on
the clean base too, whose audit JSON equals its committed content. Normalizing
only sourceFunctions order makes the owned audit equal its recomputation; all
other values are identical. WindowsPath sorts case-insensitively while the
committed Linux report uses Linux path order. This pre-existing tooling issue
is retained as RED; N3000 changes neither shared tooling nor that assertion.
Thus the independently reproduced Windows baseline is C05 plus audit ordering,
while the historical UnitFactory failure now passes. Both REDs remain pending.

## Main integration checks

Preserved N2569/N2570 from main `d0b35fff3d8ce9e71dbee33bc285780d7bc14d96`.
The affected 33-module rerun completed 4,464 tests out of a 7,321-case census,
with exactly the same two baseline failures, zero errors and zero new failures.
Then main advanced to N2571 (`ef48b9dbb7d37fba502c606965c7b7ce746dc878`). Its entries and runtime
were preserved too. A final 40-test rerun (N3000, the new ContentLoader method,
and all 32 wiring tests) passed with zero failures/errors/skips. The four
canonical validators, full source-catalog linkage and JSON module validation
also pass. These are affected checks after integration; the 7,313-test full
gate above remains evidence for its original frozen snapshot.

Every existing entry on final main is unchanged; owned additions remain ledger
+1, API +2, schema +7, symbols +28. Runtime/proof/register/test Git blobs are
identical to the original full-gate context. No migration branch from another
agent is adopted; only already-published main ancestry is integrated.
See [integration summary](evidence/2026-12-02-c08-build-plan-copy/integration-summary.json)
for exact context, counts and remaining baseline REDs. Full source hashes and
raw logs for both integration rounds are in the evidence ZIP.

## Evidence and publication

Evidence: [summary](evidence/2026-12-02-c08-build-plan-copy/summary.json), [tested source blobs](evidence/2026-12-02-c08-build-plan-copy/tested-source-blobs.json), [raw engine/gate logs and diagnostic attempts](evidence/2026-12-02-c08-build-plan-copy/engine-evidence.zip), [SHA256 manifest](evidence/2026-12-02-c08-build-plan-copy/manifest.sha256).
The standing proof policy accepts actual Godot PASS on Linux OR Windows;
no second-platform debt is created. The schedule remains paused. Next research
is a separate ColorMapper bundle draft, unallocated and unimplemented here.

## Generated receiver follow-up — N3009

[N3009](2026-12-05-c08-build-plan-generated-copy.md) supplies actual generated twelve-field/default allocation and the zeroarg copy binding using this N3000 helper; no duplicate source-method credit. The original report remains a record of its helper-only snapshot. samePos/set/parameterized constructors and live callers remain open; historical gate counts retain their original tested snapshots.
