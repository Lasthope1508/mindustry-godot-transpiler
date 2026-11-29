# Quy tắc spawn agent & điều phối pipeline — bài học cho các session sau

> Đọc file này TRƯỚC khi spawn bất kỳ agent nào trên line transpiler này.
> Ghi lại 2026-11-29 theo yêu cầu của user, sau hai lỗi ngược nhau đã xảy ra thật:
> spawn song song slice thì đụng nhau (2026-11-24), không spawn gì song song
> thì pipeline trống người trong lúc gate chạy (2026-11-29).

## Hai lỗi đã xảy ra

1. **Spawn song song slice → đụng SSOT.** Ngày 2026-11-24, hai slice N2458 và
   N2460 chạy song song, cùng sửa các file SSOT JSON dùng chung
   (`source_slice_ledger.json`, `source_symbol_registry.json`,
   `source_api_contracts.json`, `source_state_schema.json`), phải gỡ rối lúc
   commit. Từ đó: slice implementation không bao giờ chạy song song.
2. **Không spawn gì trong lúc gate chạy → pipeline trống.** Ngày 2026-11-29,
   gate N2503 chạy ~2 giờ mà không có agent nghiên cứu nào chạy kèm; batch
   C8-5 là batch cuối cùng đã có draft, gate xong là pipeline đứng chờ nghiên
   cứu từ đầu. User chỉ ra: "mày đang làm tuần tự không có task nào spawn
   agent làm được à?" — nghiên cứu là việc read-only, spawn song song được,
   và phải luôn đi trước một batch.

## Quy tắc 1 — Main thread là orchestrator duy nhất

- Main thread: cấp số N, kiểm chứng độc lập mọi kết quả, launch gate,
  commit, push.
- Agent KHÔNG tự commit, KHÔNG tự push, KHÔNG tự launch gate.
- Báo cáo của agent/cron/worker không bao giờ được tin ngay: main thread
  kiểm chứng lại trên worktree thật (git log/status, log gate, chạy lại
  register/targeted/proof/wiring) trước khi kết luận hay báo user.

## Quy tắc 2 — Slice implementation TUẦN TỰ tuyệt đối

- Một thời điểm chỉ đúng **một** agent làm slice. Slice trước chưa xong
  (hoặc chưa được main thread kiểm chứng) thì không spawn slice sau.
- Lý do: mọi slice đều đụng SSOT JSON dùng chung + file GD của family dùng
  chung + Godot proof dùng chung port 7777. Song song là đụng, chắc chắn.
- User đã chốt ngày 2026-11-26: giữ mô hình tuần tự, thứ tự ưu tiên
  **an toàn → chất lượng → tốc độ**. KHÔNG đề xuất lại worktree hay
  parallel-slice; user đã cân nhắc và từ chối.

## Quy tắc 3 — Nghiên cứu SONG SONG và luôn ĐI TRƯỚC một batch

- Nghiên cứu (draft batch tiếp theo, inventory, kiểm chứng slot sơ bộ) là
  read-only đối với repo nên chạy song song an toàn với gate và với slice
  đang làm. Đây là phần việc duy nhất được song song.
- Khi slot cuối của một batch bắt đầu chạy, draft của batch tiếp theo phải
  **đã có sẵn** hoặc phải spawn agent nghiên cứu **ngay lúc đó** — không chờ
  slice xong, không chờ gate xong mới nghiên cứu.
- Nghiên cứu KHÔNG được:
  - sửa file trong repo (draft ghi ở workdir ngoài repo);
  - tự cấp số N — draft chỉ dùng **nhãn slot**, main thread cấp số sau khi
    kiểm chứng độc lập (quy tắc 5);
  - chạy Godot khi gate đang chạy (tranh port 7777 sinh failure giả —
    flake reference-graph đã biết);
  - chạy full test suite hay targeted của slice đang gate.

## Quy tắc 4 — Chống trùng task

- Một task đúng một agent. Không spawn agent trùng một task đang chạy hoặc
  đã có draft/slice.
- Trước khi spawn, phải chứng minh task chưa ai làm: kiểm draft hiện có +
  `git log` + `git status` + danh sách agent đang chạy.
- Khi trống task thì tự lấy việc tiếp theo đã được cấp số/kiểm chứng, không
  ngồi đợi giao việc.

## Quy tắc 5 — Cấp số N chỉ sau kiểm chứng độc lập của main thread

Một method trông sạch theo tên vẫn có thể đã có owner. Trước khi cấp số cho
một slot, main thread tự kiểm đủ 6 bước:

a. Grep **exact** `java_method` trong ledger = 0 hit.
b. Grep **literal thân hàm** trong `exact_exprs` của MỌI slice = 0 hit.
   Ledger lưu dòng kèm thụt lề Java nên phải match linh hoạt (substring).
   Bẫy đã bắt thật: `TeamData.active()` (thân đã là exact_expr của
   N2074/N2075), `GameState.isCampaign()` (thân thuộc N2124 → N2474),
   `Team.localized()` (thân thuộc N2488 → N2494). Chỉ kiểm (a) là chưa đủ.
c. Kiểm registry các method anh em trùng tên khác class — tên gần giống
   không phải cùng method (`buildSpeed` ≠ `unitBuildSpeed`;
   `BaseTurretBuild.status()` ≠ `TurretBuild.status()`;
   `BuildTurretBuild.warmup()` ≠ `TurretBuild.warmup()`).
d. Đọc đúng thân Java tại file:line trong upstream đã pin.
e. `ls` chứng minh file register/test/proof dự kiến chưa tồn tại.
f. Grep GD symbol dự kiến = 0 hit.

**Twin-register:** nếu thân hàm đã xuất hiện trong `exact_exprs` của một
slice khác nhưng slice đó chỉ trích làm dependency evidence, CHƯA port
thành hàm GD riêng, thì slot chỉ được lấy khi main thread phê duyệt tường
minh; register script (docstring) và `deferred_exprs` của slice mới phải
ghi rõ twin-register + slice owner gốc. Tiền lệ đã phê duyệt: N2474
(isCampaign), N2483 (hasSector), N2494 (localized), N2482/N2500/N2501
(BuildTurret warmup/afterPatch/setStats với N2184). Ngược lại, literal
generic dùng chung bởi nhiều slice (vd `return 1f;`) không phải twin —
phân biệt hai trường hợp này trong draft nghiên cứu.

## Quy tắc 6 — Chu kỳ chuẩn, không để pipeline đứng yên

1. Nghiên cứu draft batch (song song, nhãn slot) — luôn có sẵn trước một batch.
2. Main thread kiểm chứng từng slot (quy tắc 5) → cấp số N.
3. Spawn đúng một agent làm slice.
4. Agent xong → main thread tự chạy lại register `--verify`, targeted,
   proof, wiring (không tin số agent báo).
5. Launch gate qua watchdog (quy tắc 7) → gate đạt baseline (đúng 2 failure
   baseline đã biết, 0 error; failure thứ 3 chỉ chấp nhận nếu là flake
   port 7777 đã chứng minh bằng proof payload + chạy lại module đơn lẻ).
6. Commit + push **ngay** khi gate đạt — không để commit nằm local qua một
   lần VM restart. Push xong là spawn slice tiếp theo ngay trong cùng nhịp.
7. Trong lúc gate chạy: agent nghiên cứu batch sau chạy song song (quy
   tắc 3). Gate không bao giờ là lý do để cả pipeline đứng yên.

## Quy tắc 7 — Gate chỉ main thread launch, qua watchdog

- Gate launch bằng cách ghi nhãn vào `current_gate.txt` rồi chạy
  `ensure_watchdog.sh`; watchdog tự launch/relaunch driver, tự dựng lại
  môi trường sau VM restart. Không launch `fine_gate.py` trực tiếp từ
  agent hay cron (process chết theo session).
- Trước mỗi gate phải regen `shards.json` (`gate_shards.py gen`) và kiểm
  census khớp + module test mới có mặt trong shard của nó — shards.json cũ
  sẽ âm thầm thiếu module mới.
- Agent/cron chỉ được quan sát và báo cáo gate, không can thiệp.
