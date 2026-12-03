# N3001 — ColorMapper lookup and ordered map reload

Windows gameplay slice based on main `8933b140be9721c9043687c2b09d60bb5d62f28f`.
Mindustry pin: `2bdedfed25932ebf11330d3584092c50e2e26d96`;
Arc pin: `f30acd23ece4b626b755660d56c1b0d4aaf46aed`.
Source: `core/src/mindustry/world/ColorMapper.java:9-23`, with Arc
`IntMap.java:330-350` and `Color.java:211-213` as dependency evidence.

`get` preserves present values, including null and zero/signed keys, and uses
the supplied Blocks.air reference only for an absent key. `load` clears and
refills the same map identity in content order, retains block references,
uses last-write-wins for duplicate packed colors, then forces opaque black
255 to the exact air reference. The constant is derived from the pinned Arc
rgba8888 formula at inputs (0,0,0,1), not a chosen gameplay default.

## Scope and registration

Two source-method state helpers in a new independent SourceColorMapperState
file. Input rows explicitly project `{block: Variant, rgba: int}`; rgba is the
precomputed result of block.mapColor.rgba(). This slice does not implement
Color conversion, IntMap buckets, actual content enumeration, generated method
dispatch or live bootstrap. Java load() is void; its Dictionary envelope only
exposes the same mutated map state. No full ColorMapper integration claim.

Additive SSOT delta: ledger +1, API +2, schemas +6, symbols +11. All existing
entries are unchanged. Source-backed nested row schema and Arc constant
metadata are registered; no PortGame, VM family, generated wrapper, project
settings, import/UID or upstream changes belong to this publication.

## Validation

Three static tests were RED before implementation, then GREEN after the
source-backed runtime/registration. Parent independently verified all 25/25
source expressions and targeted 4/4, including an actual Windows Godot run.
Runtime proof covers 16 behavioral checks plus registry checks and matches.
Godot MCP capture on 4.6.2.stable.official.71f334935 has every flag true and
empty errors. The owned MCP project was stopped before the wiring run.
Independent read-only review found no concrete correction needed.

Wiring: 32/32 tests and 250 subtests PASS. Parent catalog/JSON validation
reports zero errors; registration is byte-idempotent across all 113 JSON files.
Full gate: **7333 tests; exactly two independently confirmed baseline failures,
zero errors/skips, zero new failures**. All four N3001 and 32 wiring tests pass
in this frozen context. The complete 6,090-file source/config/test hash snapshot
and resumable chunk logs are retained in the ZIP. This is not an all-green claim.

A clean exact-main checkout independently reran the three historical baseline
cases: C05 FAIL (separator liquid/efficiency), Windows audit-ordering FAIL,
UnitFactoryConsumerBinding PASS; zero errors. Those two baseline REDs remain
pending. No assertion or shared tooling change is used to hide them, and no
all-green full-gate claim is made. Gate logs/context will be retained with
explicit census, hashes and sequential port-7777 checks.

## Evidence and ownership

Evidence: [summary](evidence/2026-12-03-c08-color-mapper/summary.json),
[owned source blobs](evidence/2026-12-03-c08-color-mapper/tested-source-blobs.json),
[raw logs, full context and review](evidence/2026-12-03-c08-color-mapper/engine-evidence.zip),
[SHA256 manifest](evidence/2026-12-03-c08-color-mapper/manifest.sha256).
Windows owns the new ColorMapper file under the accepted C08 gameplay cluster,
with existing VM class/family ownership preserved. Actual Godot PASS on Linux
OR Windows is sufficient; no duplicate-platform debt is created. The automation
schedule remains paused. Next research is StatusEntry.set, unallocated here.
