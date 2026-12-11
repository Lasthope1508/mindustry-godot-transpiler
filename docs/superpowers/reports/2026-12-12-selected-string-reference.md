# Selected String(char[]) reference prerequisite

Status: **GREEN targeted + native proof; full gate clean except missing-engine tests**. Tested tree before this batch commit: `c4bf87329` plus the files listed in this report; main remains `248c1c43d` (N2695).

The adapter is source-pinned to OpenJDK 17 `String.java` (`06b3373be9643b9711acb19845164b30b00f3558f8f2775b685b634d755f25bd`). It accepts only `String(char[])`, copies exact uint16 code units, pins the compact-string profile (`coder=0` for units <= 0xff and `coder=1` otherwise), stores owned Latin1/little-endian UTF-16 bytes, returns fresh `toCharArray()` arrays, and compares coder plus complete payload. It preserves NUL, unpaired surrogates, ordering and no-normalization behavior; it never uses native Godot String as semantic storage. Source-method credit is zero.

Validation evidence:

- Initial RED retained: missing closed cohort enrollment and native proof. A Godot parse RED from the proof fixture was repaired by adding explicit local types only; assertions were unchanged.
- Affected regression after repairs: **32 tests, 138 subtests PASS**; String and equals registrars `--verify` PASS.
- Native Windows Godot 4.6.2 (`4.6.2.stable.official.71f334935`) `JavaStringReferenceNativeProof`: **19 flags and 23 vectors, all passed**. Port 7777 was checked free before launch and released afterward; no parse/script/runtime errors remained.
- Full Python gate rerun after repairs: **10,520 tests, 3,155.806s, 1,293 failures, 5 skipped, 0 errors**. The 1,293 failures are the expected missing-engine proof assertions (1,290 Godot executable assertions plus three pre-existing non-engine RED Godot fixture assertions); no implementation errors occurred.

The acceptance scope is String(char[]) construction, exact UTF-16/coder storage, defensive copies, toCharArray and equals only. String methods beyond this seam, whole Number, Structs.eq, ConditionOp/SelectI and gameplay remain open. Full gate classification is recorded in `evidence/full-gate-20261212.json`.
