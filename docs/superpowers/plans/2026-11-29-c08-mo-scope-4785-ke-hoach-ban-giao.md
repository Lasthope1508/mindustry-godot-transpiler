# C08 — Mở scope 4.785 method ngoài hai line: kế hoạch + bàn giao

Ngày: 2026-11-29. Người quyết: **user (Lasthope)** — "mở luôn" scope 4.785
method nằm ngoài cả hai line, và yêu cầu ghi rõ kế hoạch vào repo để bàn giao.
Tài liệu này ghi: số liệu gốc đã kiểm chứng, trạng thái hiện tại, kế hoạch
làm theo giai đoạn, những điểm phải quyết khi bàn giao, và phần còn sót của
toàn dự án ngoài C08.

## Quy tắc proof hiện hành (user xác nhận 2026-12-02)

Một proof PASS Godot thật trên **Linux hoặc Windows** cho đúng implementation
là đủ; không yêu cầu cả hai hệ điều hành. Các số "260 proof Windows" và
checkbox Windows trong bản bàn giao cũ là số liệu lịch sử, không phải nợ phải
chạy lại khi Linux đã PASS. Chỉ lập queue sau khi đối chiếu bằng chứng thực
và thay đổi implementation; xem GOAL §5 và `../tasks/hourly-godot-validation.md`.
Phân công port method tại §7.2 là việc implementation, tách khỏi kiểm định
proof; user đã giao và line Windows nhận gameplay ngày 2026-12-02 (handoff
2026-12-02). Đây là mở scope implementation tường minh, không có nghĩa chỉ
Windows mới port được gameplay.

## 1. Số liệu gốc (inventory C08, kiểm chứng 2026-11-27)

Quét cây GD generated (`src/generated/classes`, 845 file) + index Java
upstream bằng tree-sitter-java (8.826 method): **5.390 hàm null-body**.
Phân loại 5.390 (tổng khớp đúng):

| Hạng mục | Số |
| --- | --- |
| real-work | 3.615 |
| accessor-real-work | 1.200 |
| deferred (real-work 13 + accessor 6) | 19 |
| **Việc thật** | **4.834** |
| ported-stale-generated (đã slice, cây chưa regen) | 245 |
| test-code | 113 |
| source-empty | 95 |
| trivial-default | 77 |
| abstract-decl / covered-dep / source-throws / source-null | 26 |

Chia việc thật 4.834 theo line:

| Line | Việc thật |
| --- | --- |
| VM line (Turret / BurstDrill / Radar / Game / BuildTurret) | 37 |
| Windows line (Weapon / RepairTower / RepairTurret / PointDefenseTurret) | 12 |
| **Ngoài cả hai line ("other")** | **4.785** |

"Other" = **4.785 method trên 636 class** (real-work 3.596,
accessor-real-work 1.182, deferred 7). Phân theo package (đếm lại trực tiếp
từ `c08_classified.json` ngày 2026-11-29, tổng khớp 4.785):

| Package | Method | Package | Method |
| --- | --- | --- | --- |
| mindustry.core | 316 | mindustry.ai | 138 |
| mindustry.type | 277 | mindustry.ui.fragments | 124 |
| mindustry.entities.comp | 263 | mindustry.logic | 119 |
| mindustry.graphics | 234 | mindustry.world.blocks.environment | 97 |
| mindustry.ui.dialogs | 229 | mindustry.world.draw | 95 |
| mindustry.input | 205 | mindustry.world.meta | 93 |
| mindustry.io | 193 | mindustry.ai.types | 77 |
| mindustry.editor | 189 | mindustry.ui | 75 |
| mindustry.entities | 181 | mindustry.maps | 71 |
| mindustry.game | 163 | mindustry.entities.bullet | 70 |
| mindustry.mod | 161 | mindustry.world.blocks.distribution | 67 |
| mindustry.net | 141 | còn lại (maps.filters, annotations.util, world.modules, maps.generators, entities.units, world.blocks.production, graphics.g3d, …) | phần còn lại tới 4.785 |

Class nặng nhất trong "other": InputHandler 137, TypeIO 115, Drawf 77,
StatValues 66, UnitType 59, NetClient 52, Administration 49,
ControlPathfinder 48, ContentLoader 48, UI 48, World 48, Mods 47, Planet 47,
NetServer 45, Units 45.

**Giới hạn của inventory vòng 1 (quan trọng):** 5.390 chỉ đếm method của
class top-level. Inner class (`TurretBuild`, `BuildTurretBuild`,
`PayloadTurretBuild`, …) không có file `.gd` trong cây generated nên nằm
NGOÀI con số này — tổng việc thật của C08 chỉ biết sau inventory vòng 2
(giai đoạn 1 bên dưới). Theo §7 của GOAL.md: không tính % hoàn thành từ số
slice/test; mọi con số trong tài liệu này là số method đã phân loại, không
phải % parity.

## 2. Trạng thái tại thời điểm mở scope (2026-11-29 ~10:45 +07)

- **VM line, pool 37 method top-level:** đã push 11 slice C08
  (N2488–N2498; HEAD `230a08e0` = origin/main). N2499 `WaveSpawner.reset()`
  đang chạy gate. N2500 `BuildTurret.afterPatch()` đã cấp số (twin-register
  với N2184 đã phê duyệt 2026-11-28). Backup đã kiểm chứng sẵn:
  `BuildTurret.setStats()` (twin đã phê duyệt), `Team.setPalette(Color)`
  1-arg. Còn ~22 method chưa bắt đầu — toàn việc nặng: real-work
  (WaveSpawner.spawnEnemies/spawnUnit/doShockwave/eachFlyerSpawn/
  eachGroundSpawn), clone/serialization (Rules.copy, SpawnGroup.read/write),
  twin-pending chưa phê duyệt (Team.activateUnitFactories / isAI / rules /
  toString / sense / senseObject, BuildTurret.icons), 1 mục source-empty
  (TeamEntries.load — loại).
- **Windows line:** 12 method top-level là của line Windows — line VM không
  đụng, không kết luận thay.
- **Lịch sử coverage Windows tại thời điểm mở scope:** §5 của GOAL.md ghi
  **260 entry chưa check**, đã ghi Linux GREEN. Theo quy tắc 2026-12-02,
  đây không phải 260 proof phải chạy lại trên Windows; bằng chứng Linux
  thật còn phù hợp implementation đã đáp ứng yêu cầu Godot.
- Hạ tầng gate đã ổn định: gate chia chunk mịn ≤100 test qua
  `fine_gate.py` + **gate watchdog** tự hồi phục sau VM restart
  (`gate_watchdog.sh` + cron `mindustry-gate-watchdog` 5 phút/lần, xem
  WORKFLOW.md §1.5 bản amendment 2026-11-29 ở workdir vận hành).

## 3. Kế hoạch làm

Cách làm KHÔNG đổi ở mọi giai đoạn: research batch 3 slot (draft chỉ ghi
nhãn slot, không ghi số N) → main thread kiểm chứng độc lập từng slot
(java_method exact 0-hit + body literal trong ledger `exact_exprs` +
registry + đọc thân Java tại file:line + file đích chưa tồn tại) → cấp số N
→ agent làm slice tuần tự (các slice đụng SSOT JSON chung KHÔNG chạy song
song) → targeted + Godot proof thật → wiring 32/250 → full gate đạt
baseline (đúng 2 failure tiền lệ, errors = 0; failure thứ ba chỉ chấp nhận
khi là flake port-7777 đã chứng minh bằng proof payload + chạy lại module
đơn lẻ) → commit + push ngay.

- **Giai đoạn 0 — đóng pool VM hiện tại (đang chạy).** Làm nốt ~24 method
  còn lại của pool 37 (kể cả 2 backup đã kiểm chứng và các mục twin-pending
  sau khi main thread phê duyệt twin-register từng mục). Pool này cạn thì
  line VM hết việc top-level đã biết.
- **Giai đoạn 1 — inventory vòng 2 (inner class).** Quét trực tiếp upstream
  Java (tree-sitter-java như vòng 1) cho mọi inner class của các class
  thuộc scope hai line + "other", đối chiếu ledger/registry như vòng 1 để
  ra danh sách method inner-class chưa port, phân loại cùng bộ hạng mục.
  Đầu ra: draft inventory vòng 2 trong workdir vận hành + cập nhật tổng
  việc thật của C08 vào tài liệu này. Chưa có số này thì không hứa tổng
  thời lượng C08.
- **Giai đoạn 2 — xử lý 4.785 "other" theo cụm package, thứ tự phụ thuộc:**
  1. **Lõi runtime:** `mindustry.core` (316) + `mindustry.type` (277) +
     `mindustry.entities` + `entities.comp` (444) — nền cho mọi thứ khác.
  2. **Dữ liệu / hệ thống:** `mindustry.io` (193) + `mindustry.net` (141) +
     `mindustry.mod` (161) + `mindustry.logic` (119) + `mindustry.game`
     còn lại (163). Lưu ý chồng lấn nội dung với C10 (save/load/network) —
     làm ở đây theo dạng state slice, C10 lo tích hợp đường thật sau.
  3. **Gameplay:** `mindustry.ai` + `ai.types` (215) + `mindustry.maps`
     (71 + filters/generators) + `world.*` còn lại (environment / draw /
     meta / distribution / production / modules, ~465).
  4. **Trình diễn / nhập liệu:** `mindustry.graphics` (234 + g3d 51) +
     `mindustry.ui` (75 + dialogs 229 + fragments 124) + `mindustry.editor`
     (189) + `mindustry.input` (205). Cụm này nhiều method thuần UI/draw
     builder — port dạng state slice như hiện tại; phần thuần trình diễn
     không có runtime state thì đánh dấu và cân nhắc gác sang C11 (xem
     điểm quyết §4.3).
  Trong mỗi cụm: research batch liệt kê class theo số method giảm dần,
  ưu tiên class ít phụ thuộc chưa port trước; method nào callee chưa port
  thì model kết quả callee làm input tiền tính (tiền lệ FogControl.isVisible
  ở N2495) hoặc defer sang batch sau — không bịa hành vi.
- **Giai đoạn 3 — rà soát đóng C08:** quét lại toàn bộ (vòng 3) để xác nhận
  null-body còn lại chỉ thuộc các hạng mục không-phải-việc (test-code,
  source-empty, trivial-default, abstract-decl) hoặc đã có quyết định loại
  bằng văn bản; cập nhật dòng C08 trong bảng §3 của GOAL.md.

## 4. Điểm phải quyết khi bàn giao (chưa tự quyết)

1. **Phân family mới giữa hai line.** Mỗi family = 1 file GD; hai line cùng
   sửa một file từng gây divergence (tiền lệ 2026-11-17, xem AGENTS.md).
   636 class "other" chưa thuộc line nào. Cần thỏa thuận bằng văn bản cụm
   nào thuộc line nào TRƯỚC khi bắt đầu giai đoạn 2 — đề xuất mặc định của
   line VM: line VM nhận cụm lõi runtime + dữ liệu/hệ thống (giai đoạn 2.1
   và 2.2) trước, cụm gameplay/trình diễn phân tiếp sau khi hai line chốt.
   → **Đã có phương án tại §7 (2026-12-01); user giao và line Windows
   nhận cụm gameplay ngày 2026-12-02, xem handoff 2026-12-02.**
2. **Số N.** Range của line VM là N2449–N2999 (AGENTS.md), đã dùng tới
   N2500 → còn ~499 số. 4.785 method không thể 1 method = 1 slice trong
   range này. Cần quyết một trong hai: (a) bundle nhiều method cùng class
   vào một slice (có tiền lệ bundle) và/hoặc (b) mở range số mới cho scope
   này. Line VM KHÔNG tự lấy số N3000+ của line Windows.
   → **Đã chốt tại §7 (2026-12-01): chỉ dùng (a) bundle, KHÔNG mở range
   mới, KHÔNG lấy N3000+.**
3. **Chính sách method thuần trình diễn.** ui/dialogs + ui/fragments +
   editor + graphics chiếm ~967 method; một phần không có runtime state
   (chỉ dựng UI/vẽ). Cần quyết: port hết dạng state slice, hay đánh dấu
   "presentation — C11" và loại khỏi C08. Đề xuất: loại khỏi C08 những
   method không sinh state kiểm chứng được bằng proof, ghi rõ danh sách.
4. **Thứ tự với line Windows:** 12 method top-level là phân công
   implementation lịch sử của line Windows. Danh sách 260 entry §5 không
   phải queue Windows bắt buộc: proof đã PASS thật trên Linux hoặc Windows
   cho đúng implementation thì không chạy lại chỉ để đủ hai hệ điều hành.

## 5. Còn sót ngoài C08 (toàn dự án, theo GOAL.md §3)

- C01–C05: đường chính chạy được nhưng phần lifecycle/secondary còn mở
  (chỉ C06 đã đóng hẳn; C07: phần của line VM đã xong, phần của line
  Windows còn làm).
- C09: facade/bridge + SSOT quality — chưa bắt đầu.
- C10: save/load/network (đường tích hợp thật) — chưa bắt đầu.
- C11: presentation, ổn định, hiệu năng — chưa bắt đầu (có playable shell).
- C12: clean reproducibility + release candidate — chưa bắt đầu.

## 6. Quy tắc vận hành giữ nguyên

- Báo cáo tiến độ tiếng Việt mỗi 15 phút, số liệu kiểm chứng trực tiếp.
- Chỉ push slice đã chắc chắn (gate đạt baseline); chắc chắn là push ngay,
  không để commit nằm local qua VM restart.
- Không stage: `*.gd.uid`, `godot-mindustry/project.godot`, `arc-upstream/`,
  `mindustry-upstream/`, proof `.json`, gate log. Push qua HTTPS credential
  store (`git -c credential.helper=store push`); SSH bị egress proxy reset.
- Main thread là orchestrator duy nhất: cấp số, kiểm chứng, chạy gate
  (qua watchdog), commit, push. Agent làm slice không tự commit/push/launch
  gate.

## 7. Phương án phân cụm + số N (user chốt 2026-12-01)

Hai điểm §4.1 và §4.2 có phương án dưới đây. Nguyên tắc xuyên suốt:
**không ảnh hưởng toàn cục** — không đổi scheme số chung, không lấy số của
line Windows, không xẻ một class cho hai line.

### 7.1 Số liệu theo cụm (kiểm chứng 2026-12-01)

Đếm trực tiếp từ `c08_classified.json` (vòng 1, top-level) +
`c08_inner_classified.json` (vòng 2, inner class), chỉ gồm các hạng mục
việc thật (real-work + accessor-real-work + deferred). Tổng 6.451 khớp
tổng việc thật C08 đã biết (4.834 + 1.617):

| Cụm (package) | real-work | accessor | Tổng |
| --- | ---: | ---: | ---: |
| Core runtime (`core`, `ctype`, `content`, `gen`) | 280 | 111 | 391 |
| Data/systems (`io`, `type`, `mod`, `net`, `service`, `maps`) | 831 | 377 | 1.208 |
| Gameplay (`world`, `entities`, `ai`, `logic`, `game`, `input`) | 2.433 | 1.048 | 3.481 |
| Presentation (`graphics`, `ui`, `editor`, `audio`) | 930 | 165 | 1.095 |
| Platform/tools (`android`, `desktop`, `ios`, `server`, `tools`, `annotations`, `async`) | 197 | 79 | 276 |

Định nghĩa cụm ở bảng này là căn cứ phân công tại §7.2; thứ tự ưu tiên
trong cụm vẫn theo §3 giai đoạn 2 (phụ thuộc trước, trình diễn sau).

### 7.2 Phân công đề xuất

- **Line VM: core runtime (trọn 391) + data/systems (1.208)**, lấy theo
  thứ tự `io` → `type` → `maps`/`service` → `mod`/`net`, tới đâu vừa trần
  số thì thôi. Đây là hai cụm line VM đã bắt đầu làm trên thực tế
  (Version, ContentLoader, World thuộc `core`; SaveFileReader thuộc `io`).
- **Line Windows: gameplay (3.481)** — cụm lớn nhất; range N3000+ của line
  Windows không có trần trên nên chứa được. **Đã được user giao và line
  Windows nhận ngày 2026-12-02**; ranh giới class cũ và quy trình tránh
  xung đột theo handoff `../handoffs/2026-12-02-c08-windows-gameplay-ownership.md`.
- **Presentation (1.095): gác C11** theo quyết định user 2026-11-30
  (§4.3): method thuần trình diễn không có runtime state kiểm chứng được
  thì loại khỏi C08, ghi danh sách rõ ràng.
- **Platform/tools (276): gác kèm danh sách** như presentation — đây là
  code nền tảng (android/desktop/ios/server) và tooling, không phải
  runtime Godot.
- **Nguyên class không xẻ đôi:** một class thuộc trọn một line (giữ đúng
  quy tắc ownership 1 family = 1 file GD tại AGENTS.md).

### 7.3 Số N: chỉ gộp (bundle), không mở range mới

- Range line VM còn **444 số** tại thời điểm chốt (N2556–N2999; N2556
  đang chạy gate). KHÔNG lấy N3000+, KHÔNG thêm dải số phụ, KHÔNG đổi
  format key `N####` của ledger — ledger là SSOT chung của hai line, đổi
  format là ảnh hưởng toàn cục thật sự. Số cấp tuần tự từ max ledger/reservation **trong range của chính line**,
  không từ max toàn ledger: khi Windows có N3000+, VM vẫn tiếp tục trong
  N2449–N2999, không lấy N3001.
- **Gộp là điều kiện bắt buộc:** delegate/accessor gộp cả họ của một
  class vào một slice (tiền lệ N1999 gộp `liquids()` + `liquid(String)`;
  riêng ContentLoader còn ~20 delegate ≈ 2–3 slice thay vì ~20 số);
  real-work nhỏ cùng class, cùng state file/frame thì gộp 2–3 method;
  method nặng hoặc live-path vẫn 1 method = 1 slice.
- Ước tính theo hệ số gộp đó: core + data ≈ **430–500 slice** — vừa sát
  trần 444. Nếu mức gộp thực tế kém hơn ước tính, phần tràn là `mod`/`net`
  ở cuối cụm data: chuyển nốt cho line Windows hoặc gác lại, KHÔNG phá
  trần, KHÔNG tự mở range.
