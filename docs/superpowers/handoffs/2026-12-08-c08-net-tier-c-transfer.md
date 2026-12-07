# C08 — Chuyển cụm `mindustry.net` Tier C sang line Windows (2026-12-08)

User đã chốt 2026-12-08: chuyển NGUYÊN package `mindustry.net` Tier C từ
line VM sang line Windows. Tài liệu này là bàn giao chính thức qua repo,
theo đúng kênh đã dùng cho bàn giao gameplay 2026-12-02
(`2026-12-02-c08-windows-gameplay-ownership.md`). Line Windows xác nhận
nhận việc bằng commit/PR trên repo như lần trước.

## Vì sao chuyển — tràn trần đã đo, không ước lượng

- Line VM chỉ dùng số N2449–N2999 (đã chốt hai phía, không mở range mới,
  không lấy N3000+). Đã dùng tới N2610.
- Research C8-27 (check 518/518 PASS, draft `c08-batch27-draft.md` §0.4–0.5)
  đo TOÀN BỘ pool còn lại của line VM: chiếu trung tâm **406 slice vs
  375 số → tràn 31** (sau batch C8-27: 400 vs 368, tràn 32). Sai số đo
  ±~15 slice — kết luận tràn vẫn đứng ở mọi kịch bản trừ kịch bản lạc quan
  phi thực tế (cần Tier C gộp ≥2 method/slice trong khi C thật ~1,0–1,5).
- Breakeven: Tier C phải gộp trung bình ≥1,69 method/slice mới vừa trần.
  Thực tế C là serialization/stream/live-write, không gộp được như vậy.

## Phạm vi chuyển — nguyên package, không xẻ class

Toàn bộ Tier C của package `mindustry.net`: **62 method, ~41 slice**,
phân theo class:

| Class | Method |
|---|---|
| Administration | 5 |
| ArcConnection | 1 |
| ArcNetProvider | 6 |
| BeControl | 3 |
| ConnectPacket | 2 |
| CrashHandler | 4 |
| IncrementalStream | 1 |
| Net | 8 |
| NetConnection | 3 |
| NetworkIO | 10 |
| PacketSerializer | 4 |
| PlayerAction | 3 |
| SteamAdmin | 3 |
| StreamBegin | 2 |
| StreamBuilder | 3 |
| StreamChunk | 2 |
| WorldReloader | 2 |

Sau chuyển: pool line VM còn **359 slice vs 368 số → vừa, dư 9**.

Lý do chọn net thay vì mod: net là multiplayer/gameplay-adjacent
(packet handling, votes, admin) — gần gameplay của line Windows hơn.
mod-C là data-loading (ContentParser, DataPatcher, DataManager) — gần
công việc content của line VM hơn.

## Ở lại line VM (không chuyển)

- Toàn bộ mod/net **Tier A**: 128 method — 69 method đã nghiên cứu ở
  C8-26 (slot A6–A11) + 59 accessor mod/net còn lại. Rẻ, đã/đang nghiên cứu.
- Toàn bộ **mod Tier C** (62 method).
- Mọi cụm khác của scope VM (core runtime + data/systems) giữ nguyên.

## Điều kiện áp dụng

- Số N3000+ cho line Windows; kiểm ledger/registry/exact_exprs trước khi
  cấp số, đúng chuẩn mọi slice (FREE-check, RED, register, proof Godot
  thật Linux hoặc Windows, gate baseline 0F 0E).
- Nguyên class không xẻ đôi giữa hai line — như thỏa thuận phân cụm C8.
- Line VM loại net Tier C khỏi pool của mình kể từ research C8-28 trở đi
  và không cấp số N2xxx cho bất kỳ method nào trong bảng trên.
- Method net Tier A/B đã port hoặc đã lên slot ở line VM (vd packet family
  N2602, slot C8-26 A6–A11, C8-27 A2/A4) KHÔNG nằm trong bàn giao này —
  chỉ Tier C chưa port mới chuyển. Nếu line Windows thấy method nào trong
  bảng đã có slice ở line VM thì bỏ qua method đó và ghi lại trong commit
  xác nhận.
