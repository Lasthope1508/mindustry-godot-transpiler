# N2328 C07 BaseShield scans — Windows Godot validation

Validated the newest integration wave-36 tree at `4c96a61cd` (`origin/integration/wave-advances-36-n2499-n2505`). GOAL marked this proof as never run; the branch includes the post-N2337 `sqrtf() -> sqrt()` repair.

Evidence:

- Targeted `test_c07_base_shield_scans.py`: **4 tests, 34 subtests PASS**.
- Native Godot Windows `4.6.2.stable.official.71f334935`, scene `C07BaseShieldScansProof.tscn`: **9 keys all true**, including six scan/tick semantics, `registry_valid`, `one_headquarter_per_ssot`, and `matches=true`.
- Port 7777 was free before launch and released afterward; no runtime errors were emitted.
- The first detached checkout lacked ignored `mindustry-upstream` and generated dependency files; no source was changed. The validation was rerun in the existing dependency-complete integration worktree at the exact SHA above.

Scope is proof validation only; no gameplay, SSOT, ledger or integration files were modified.
