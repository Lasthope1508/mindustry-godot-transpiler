# Windows N3024 — Administration.banPlayerIP(String)

N3024 implements the Windows-owned `Administration.banPlayerIP(String)` Tier C
method. The adapter preserves the duplicate guard, marks every `PlayerInfo`
that has used the IP as banned, appends the IP, calls the canonical `save()`
state mutation, and exposes the source `PlayerIpBanEvent` as the derived
`event_fired` proof marker. The host event bus is not invoked by this pure
adapter.

Validation on source `75999dbd29f74d5ae654ae4cb10e25f16f138bd8`:

- RED: missing N3024 registration before the register step.
- Register `--verify`: **17/17 expressions present**.
- Targeted module: **3 tests PASS**, 0 failures/errors.
- Godot Windows 4.6.2.stable.official.71f334935: duplicate guard, matching
  PlayerInfo mutation, save flag, event marker, identity and SSOT invariants;
  `matches=true`, no runtime errors.
- Port 7777 was free before the run and released afterward.

Remaining Administration Tier C methods are `banPlayerID`, `unbanPlayerIP`,
and `unbanPlayerID`. `banPlayer(String)` remains a wrapper, not a sixth slice.

## 2026-12-14 acceptance correction

The prior PASS covers the state adapter only. The cited tested_source is its
pre-change parent, not a frozen implementation snapshot. No complete gate or
GUI/MCP acceptance was captured for that historical update. Generated binding,
settings/event execution and live callers remain open; source-method credit is
zero. Do not subtract this adapter from the 62-method completion backlog.
