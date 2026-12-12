# Windows validation continuation handoff — 2026-12-12

## Snapshot

- Repository main đã được fetch tới `cbef356e57ca97e27e0de66a8ba0deb31984686c`
  (N2715).
- PR #52 branch `codex/windows-java-completion-foundation` đã rebase trên main.
- HEAD đã push: `0c51d07d42adf15f92e486900c245700cbf08671`.
- Không merge PR trong handoff này; PR vẫn draft và cần kiểm tra required checks /
  mergeability khi GitHub API hoạt động lại.

## Net Tier C — ownership đã xác nhận

Line Windows nhận cụm `mindustry.net` Tier C chưa port, dùng N3000+, theo
`2026-12-08-c08-net-tier-c-transfer.md`. Tổng inventory là **62 method / 17
owner**, chưa phải 62 method đã cấp số hoặc hoàn tất.

Năm method thuộc owner `Administration` đã được chốt tên bằng đối chiếu
`mindustry-upstream/core/src/mindustry/net/Administration.java` với ledger:

1. `Administration.banPlayerIP(String ip)`
2. `Administration.banPlayerID(String id)`
3. `Administration.unbanPlayerIP(String ip)`
4. `Administration.unbanPlayerID(String id)`
5. `Administration.forceSave()`

`Administration.banPlayer(String uuid)` là wrapper gọi hai method ban theo ID/IP,
nên không tính là method thứ năm của inventory Tier C.

Các method trên chưa có N, chưa claim FREE/PASS/credit. Khi triển khai phải giữ
đúng save/event side effects của Java.

`Administration.PlayerAction` là cụm riêng: `set(Player, ActionType, Tile)`,
`set(Player, ActionType, Unit)` và `reset()`; cũng chưa cấp N.

Receipt chính: `2026-12-08-windows-net-tier-c-receipt.md`.

## Proof coverage đã hoàn tất

Evidence Windows Godot wave-36 tới N2498 đã có trong các report/evidence ngày
2026-12-12:

- **47 slice**, **188 test**, **1.763 subtest**
- Godot `4.6.2.stable.official.71f334935`
- 0 runtime error
- TCP `7777` free trước mỗi lượt và được release sau mỗi lượt

Các nhóm N3000+ BuildPlan/EntityGroup/StatusEntry/LVar, Weapon,
RepairTower/RepairTurret và PointDefenseTurret đã có proof Linux hoặc Windows
phù hợp. Theo single-platform policy, không chạy lại Windows chỉ vì đã có Linux
GREEN; cũng không lặp N2324–N2498 khi implementation không đổi.

## Ranh giới bắt buộc

- Không nhận frame F1–F6 hoặc twin-register từ pool VM.
- Net Tier A/B và mod-C vẫn thuộc line VM.
- Không sửa gameplay, PortGame, SSOT/ledger của slice khác để “đóng nợ”.
- Nếu bắt đầu một method net Tier C mới: đọc Java/SSOT, FREE-check và cấp N3000+
  trước; proof Godot thật Linux hoặc Windows là bắt buộc.
- Nếu chỉ có Linux GREEN cho implementation hiện tại thì không tạo Windows rerun
  trùng lặp.

## Pending

- PR #52 chưa merge; cần recheck head/base/checks/mergeability trước mọi merge.
- Net Tier C còn cần signature reconciliation/FREE-check và triển khai tuần tự.
- Không có proof queue bắt buộc mới trong N2324–N2498 hoặc các C8 family đã có
  evidence.

