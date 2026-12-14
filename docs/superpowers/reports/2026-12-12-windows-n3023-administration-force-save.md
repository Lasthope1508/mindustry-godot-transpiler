# Windows N3023 — Administration.forceSave()

N3023 is the first implementation slice from the Windows-owned `mindustry.net`
Tier C handoff. It ports `Administration.forceSave()` from
`mindustry-upstream/core/src/mindustry/net/Administration.java`.

The adapter preserves the source guard: settings are written only when both
`modified` and `loaded` are true, and then `modified` becomes false. The Godot
state adapter reports the guarded write as `persisted`; it does not write the
host `Core.settings` backend. All six source settings payload expressions are
registered in SSOT and checked verbatim against upstream.

## Validation

- Tested source: `0c51d07d42adf15f92e486900c245700cbf08671` before this report commit.
- RED: registration failed with missing `N3023` as expected before registration.
- Static targeted tests: **2/2 PASS** after registration.
- Full targeted module: **3/3 PASS**, **0 failures, 0 errors**.
- Godot: **4.6.2.stable.official.71f334935**, actual Windows console run,
  `C08AdministrationForceSaveProof`, all semantic flags and SSOT registry flags
  true, `matches=true`, no `ERROR:` output.
- TCP port 7777 was free before the run and released afterward.
- Register `--verify`: **15/15 expressions present**.

The proof covers the loaded/modified guard, modified reset after persistence,
unloaded preservation, state identity, registry validity and the SSOT
headquarter invariant. It does not claim a host settings-file write.

The remaining Administration Tier C methods are separate slices:
`banPlayerIP`, `banPlayerID`, `unbanPlayerIP`, and `unbanPlayerID`. The wrapper
`banPlayer(String)` is not a sixth allocation.

## 2026-12-14 acceptance correction

The prior PASS covers the state adapter only. The cited tested_source is its
pre-change parent, not a frozen implementation snapshot. No complete gate or
GUI/MCP acceptance was captured for that historical update. Generated binding,
settings/event execution and live callers remain open; source-method credit is
zero. Do not subtract this adapter from the 62-method completion backlog.
