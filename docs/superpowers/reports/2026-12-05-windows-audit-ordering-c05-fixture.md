# Windows audit ordering and C05 fixture preconditions

Candidate base: `7c822f8bd9dd772bc6afa500edea511cd9c52fbf`, branch `codex/windows-baseline-ordering-c05`. Scope is one tooling correction, one regression test and a C05 setup repair. There is no new slice number or source-method credit, and no gameplay, SSOT, ledger or PortGame change.

Windows native Path ordering case-folded the source-function discovery paths, changing the canonical sourceFunctions audit order. Discovery now sorts the original-case relative path components. Sorting a whole POSIX path string is insufficient because a directory/file prefix pair has different ordering. The regression covers mixed case, that prefix pair, BuildPayload/Builder ordering and exclusion of runtime-proof scripts. Strict audit equality and indexed-shard checks retain their original assertions and canonical data.

C05's liquid-storage independence checks assumed sufficient power but their fixture had no producer. The corrected actual native RED reproduced five false behavioral flags. Adding only a reactor fixed four flags but left cumulative separator-B slag drain RED: an empty bootstrap battery absorbs surplus, and an inactive consumer's estimated power is then used on its first tick after refill. The selected setup initializes the existing bootstrap battery's storage to full through its registered setter and places the existing catalog reactor at the verified clear footprint `(25,12)`. Consumer power remains calculated by the real graph. All 48 original proof expressions and measured tick calls/order are unchanged. No settle tick, consumer power stamp, cheating flag, disabled consumer or graph bypass was added.

The producer-only candidate and REDs are retained. Initial direct invocation of the async `_ready` method failed in the installed MCP bridge's synchronous `callv`; this adapter failure is retained and is not behavior evidence. Corrected MCP invocation uses builtin `call_deferred("_ready")` and checks a fresh proof result, debug output and owned-process shutdown. No addon change was made.

Completed verification: ordering regression RED then GREEN; refreshed-base targeted **8 PASS**; wiring **32 PASS plus 250 subtests**. Actual visible Windows Godot **4.6.2 GUI/MCP**, five scenes, **156 flags PASS**, zero runtime errors, all owned processes stopped: C05GateProof 48, AdjacentFactoryLiveLoopProof 50, AdjacentFactoryConsumerBindingProof 41, C07AdjacentFactoryPowerStatusProof 9, C07PowerStatusLiveProof 8. Native runs were captured on `2e0c7eeba0e11bbb30f28e8b6d140129b0485c9a`; the relevant implementation is unchanged by the integrated N2587 Liquid additions on the candidate base. Targeted checks and the full gate use the refreshed candidate context. Historical N3008/N3009 gate results remain records of their original snapshots.

Full frozen gate: **7,511 tests / 76 chunks PASS**, zero failures/errors/skips. All 6,267 frozen source hashes match and all 113 canonical JSON blobs are unchanged. Both former baseline exemptions are removed; neither former failure was accepted.

Limits: this proves the selected storage checks with the existing producer model, not full reactor-fuel fidelity, whole-class migration or completion of the Windows gameplay backlog. Linux OR Windows passing runtime evidence suffices; no duplicate second-OS proof is required.

Evidence: [summary](evidence/2026-12-05-windows-audit-ordering-c05-fixture/summary.json), [tested source](evidence/2026-12-05-windows-audit-ordering-c05-fixture/tested-source-blobs.json), [raw RED/gate/native transcripts and drivers](evidence/2026-12-05-windows-audit-ordering-c05-fixture/engine-evidence.zip), [manifest](evidence/2026-12-05-windows-audit-ordering-c05-fixture/manifest.sha256).

## Main integration checks

Preserves main `b37c506005b20cbbb1e4d29ce099e3164467cafd`. All 113 canonical JSON blobs equal that main exactly; three owned source/test/fixture blobs match the original passed candidate. The main delta is additive N2588 Maps registration and its new helper. Its actual Linux PASS is accepted without a dedicated Windows repeat.

Affected integration: **3,377 tests across 17 modules / 34 chunks**, from census7,515; zero failures/errors/skips. Selection covers Maps static registration, C05/ordering, standard wiring and generic playable/parity/catalog/SSOT/indexed audit contracts. Catalog and registered JSON validators pass. This is an affected rerun, not a full7,515 claim. Original full7,511 and native GUI claims retain their original snapshot identities. Selection, frozen context, checks and raw logs are in the evidence archive; the summary records both contexts.

## N2589 delta integration

Latest tested main `89628c04be9c70bc7956a4fa7e2465e8776eab6b` adds only the Map tag-chain and registrations. All five detailed actual Linux PASS records in GOAL are accepted without duplicate Windows proofs. Prior sources and three owned repair blobs are unchanged.

**23 affected tests PASS**, failures/errors/skips0: fifteen new Map static/source/registration checks, path-component ordering, and seven global audit/ledger/API/schema/catalog checks. Full catalog and registered JSON-module validators pass; all 113 canonical JSON blobs equal current main. Census is7,535; this delta is not a full7,535 gate claim. Original full7,511, N2588 affected3,377, and native156 evidence retain their original snapshots. Frozen context, selection, results and drivers are appended to the archive without modifying previous members. No new slice/method credit.

## N2590 delta integration

Latest tested main `c8a0c01dfb1d10f64938ec5ff976c3c9fbe79364` adds only the Map steam family and registrations. All nine detailed actual Linux Map PASS records in GOAL are accepted without duplicate Windows proofs. Prior sources and three owned repair blobs are unchanged.

**35 affected tests PASS**, failures/errors/skips0: twenty-seven Map static/source/registration checks, including the unchanged tag-chain dependencies, path-component ordering, and seven global audit/ledger/API/schema/catalog checks. Full catalog and registered JSON-module validators pass; all 113 canonical JSON blobs equal current main. Census is7,551; this delta is not a full7,551 gate claim. Original full7,511, N2588 affected3,377, and native156 evidence retain their original snapshots. Frozen context, selection, results and drivers are appended to the archive without modifying previous members. No new slice/method credit.
