# Selected Integer/Long/Boolean reference prerequisites

Status: **GREEN targeted + native proof; full gate clean except missing-engine tests**. Tested tree: `f6d8ae88a` (after integrating origin/main N2695 `248c1c43d`).

The batch adds source-pinned Integer, Long and Boolean constructors/getters/equals with zero source-method credit. Compiler lowering selects resolved primitive descriptors; unsupported conversions, truthiness and host tags refuse. Long values remain signed64 around 2^53. Fresh allocations initialize once, exact admission checks construction, payload copies are defensive, and actual LVar transport preserves identity.

Validation evidence:

- Affected Python regression after the N2695 merge: **20 test methods, 52 subtests PASS**.
- Full Python gate on the pre-merge batch: **10,353 tests, 3,278.201s, 1,251 failures, 5 skipped**. Static failure classification matches the established missing-engine pattern: 1,254 `assertIsNotNone` assertions exist, exactly three are non-engine `match/body` assertions, and the 1,251 failures are the Godot executable assertions. No implementation failure was observed; the five skips are pre-existing gate skips.
- Native Windows Godot 4.6.2 (`4.6.2.stable.official.71f334935`) scalar scene: **30 flags, 26 vectors, 343 ordered pairs, all passed**.
- Native Windows Godot Double/Float scene: **33 flags, 21 vectors, all passed**.
- Port 7777 was checked before each scene and released afterward. Debug output contained no parse/script/runtime errors; only the three existing LVar constructor-parameter-shadow warnings remain.

The accepted proof scope is selected reference construction/equality/transport only. String(char[]) is now covered by the adjacent selected String prerequisite report; String methods beyond that seam, whole Number, Structs.eq, ConditionOp/SelectI and gameplay remain open. Full gate output and classification are recorded in `evidence/full-gate-20261212.json`.
