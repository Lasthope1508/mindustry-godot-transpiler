# Windows N3025 — Administration.banPlayerID(String)

N3025 implements the ID ban path for the Windows-owned Administration Tier C
cluster. It preserves the already-banned guard, `getCreateInfo` creation,
PlayerInfo ban mutation, save flag and source `PlayerBanEvent` proof marker.

Validation on source `93e68cc6282c65151c956cc88e5f33252fe95e29`:

- RED: missing N3025 registration before the register step.
- Register `--verify`: **14/14 expressions present**.
- Targeted module: **3 tests PASS**, 0 failures/errors.
- Godot Windows 4.6.2.stable.official.71f334935: duplicate guard, new-ID
  creation/ban, save flag, event marker, identity and SSOT invariants;
  `matches=true`, no runtime errors.
- Port 7777 was free before the run and released afterward.

Remaining Administration Tier C methods are `unbanPlayerIP` and
`unbanPlayerID`.

## 2026-12-14 acceptance correction

The prior PASS covers the state adapter only. The cited tested_source is its
pre-change parent, not a frozen implementation snapshot. No complete gate or
GUI/MCP acceptance was captured for that historical update. Generated binding,
settings/event execution and live callers remain open; source-method credit is
zero. Do not subtract this adapter from the 62-method completion backlog.
