# C8 — Phương án pipeline tối ưu: nhanh hơn, vẫn chắc chắn

Ngày chốt: 2026-12-07 (user: "cần phương án tối ưu, nhanh hơn thông minh hơn nhưng vẫn chắc chắn").
Phạm vi: line VM (core runtime + data/systems, số N2449–N2999). Bổ sung cho plan
`2026-11-29-c08-mo-scope-4785-ke-hoach-ban-giao.md` §7 — phân cụm và phân số N giữ nguyên.

## 1. Số liệu nền (đo trực tiếp 2026-12-07)

- Source Mindustry core: 801 file Java, 167.205 dòng; Arc đi kèm 85.181 dòng (chỉ model một phần).
- Scope line VM: ~1.600 method (core ~390 + data/systems ~1.210). Đã vào ledger sau inventory: ~100.
- **Còn lại ~1.500 method** (đếm chéo inventory `c08_classified.json` + `c08_inner_classified.json`
  trừ ledger, khớp tên Class.method — sai số vài chục do heuristic): accessor 395, real-work 1.102,
  deferred 5.
- Theo package: core 285, type 263, io 200, mod 194, net 187, maps (gồm filters/generators/planet) ~225,
  content 34, ctype 26, service 17, còn lại nhỏ.
- Số N còn: 399 (N2601–N2999).
- Chi phí hiện tại: mỗi slice gánh 1 full gate ~7.733 test / ~2 giờ. 20 slice gần nhất gộp ~3,9 method/slice
  → chiếu theo nhịp cũ: ~380 slice, ~380 gate, ~760 giờ chờ gate, ~2 tháng.

## 2. Ba tầng slice (research phân tầng, main thread FREE-check từng method như cũ)

- **Tầng A — accessor/delegate/hằng số thuần** (body Java 1–3 dòng, không gọi live-path, không side-effect):
  gộp **10–15 method/slice**, theo họ class. Pool: 395 accessor còn lại (TypeIO 26, Administration 18,
  LoadedMod 16, DataManager 15, UnlockableContent 13, World 12, Sector 12, Mods 11, UnitType 10…).
  Ước ~30–35 slice cho toàn tầng A.
- **Tầng B — real-work nhỏ** (body ngắn, không state machine, không live-path): gộp **4–6 method/slice**.
- **Tầng C — real-work nặng** (serialization sâu, net, live-path, side-effect): **1–2 method/slice**,
  quy trình đầy đủ như hiện tại.

Mỗi method ở mọi tầng vẫn có register script riêng, test riêng, Godot proof thật riêng —
gộp chỉ thay đổi kích thước slice, không thay đổi bằng chứng cho từng method.

## 3. Gate theo batch (thay đổi chính)

- Trước đây: 1 slice → 1 full gate → push.
- Nay: **3–5 slice = 1 batch**. Mỗi slice trong batch vẫn phải qua đủ, theo thứ tự:
  FREE-check 6 bước → RED test → register `--verify` → targeted (gồm proof Godot thật) →
  `validate_source_catalog` 0 lỗi → owner-sensitive tests → wiring 32/250. Slice đạt mới commit local,
  slice sau làm tiếp trên commit đó.
- Cuối batch: chạy **mirror test 1 lần** + **full gate 1 lần** trên cây cuối batch.
  Gate đạt baseline (0F 0E, hoặc F chứng minh được là flake port-7777) → **push toàn bộ batch một lượt**.
- Gate đỏ: bisect trong batch (tối đa 4 slice → ≤2 gate phụ) để khoanh slice lỗi; slice lỗi bị gỡ khỏi
  batch, sửa riêng; phần còn lại gate lại rồi push.
- **Bất biến không đổi: không có gì lên GitHub mà chưa qua full gate đạt baseline trên đúng cây được push.**
  Commit local chờ gate batch là theo thiết kế; worktree/commit nằm trong home dir, sống qua VM restart
  (đã kiểm chứng nhiều lần) — quy tắc "xong là push ngay" áp dụng ở mức batch: batch chắc chắn là push ngay,
  không để qua lượt làm việc sau.
- Rebase khi line Windows land giữa batch: rebase cả chồng commit lúc cuối batch, conflict SSOT JSON
  xử bằng union-merge như 11 lần trước, re-validate rồi push — không cần xin phép (chốt 2026-12-04).

## 4. Research đổi format

- Draft batch từ C8-26 trở đi phải trả slot **theo tầng**: mỗi slot ghi rõ tầng A/B/C, số method,
  và ưu tiên họ class nhiều accessor trước (tầng A đi trước để rút nhanh pool dễ).
- Thứ tự cụm giữ nguyên §7: io → type → maps/service → mod/net; trong mỗi cụm, tầng A trước, B sau, C cuối.
- Trần số N: nếu chiếu theo tầng mà tổng slice vượt 399, phần tràn là **mod/net chuyển line Windows**
  (đúng quy tắc tràn đã chốt ở §7) — research phải cảnh báo sớm khi chiếu số vượt trần.

## 5. Không đổi

- Mô hình tuần tự: 1 agent slice tại một thời điểm; research song song đi trước 1 batch;
  main thread là orchestrator duy nhất (cấp số, kiểm chứng, launch gate, commit, push).
- FREE-check 6 bước/method (gồm grep body literal trong ledger `exact_exprs`, jm normalize khoảng trắng).
- Twin-pending vẫn cần phê duyệt twin-register riêng; các method đã loại (live-path nặng, event-bus,
  presentation → C11) giữ nguyên.
- Gate vẫn chạy fine-gate qua watchdog; không song song hoá gate (VM 1,5 vCPU — không lợi, thêm flake
  port-7777).

## 6. Ước tính theo phương án mới (ước tính, không phải cam kết)

- Tổng slice còn lại: ~330–390 (tầng A ~33 + tầng B ~130 + tầng C ~170–225, tùy tỉ lệ research xác nhận).
- Số gate: ~80–100 thay vì ~380 → tiết kiệm ~550–600 giờ chờ gate.
- Thời gian line VM: ~4–5 tuần thay vì ~2 tháng, nếu nhịp làm slice giữ nguyên và VM restart không tệ hơn.

## 7. Áp dụng ngay

- Batch đầu tiên theo phương án mới: **C8-25 (N2601–N2605, 19 method, 5 slice) chạy như 1 batch** —
  5 slice làm tuần tự, 1 mirror + 1 full gate cuối batch, push một lượt.
- Research C8-26 spawn theo format tầng mới, song song với batch C8-25.
