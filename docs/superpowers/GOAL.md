# Mục tiêu sau cùng — Mindustry Java → Godot GDScript

Tài liệu này là la bàn cho mọi agent làm việc trên repo này. Đọc nó trước khi
làm bất cứ slice nào. Nếu một quyết định đi ngược tài liệu này, dừng lại và
hỏi user.

## 1. Mục tiêu sau cùng

Port **toàn bộ hành vi Java của Mindustry sang GDScript/Godot một cách chính
xác (faithful)**, chơi được, kiểm chứng được, và phát hành được. Nghĩa là đi
hết **C01–C12** trong
`docs/superpowers/handoffs/2026-11-02-mindustry-completion-backlog.md`, kết
thúc ở **C12: clean-checkout regeneration + release candidate**.

Đích đến không phải "nhiều slice xong" mà là: game chạy đúng như Java gốc,
gate đầy đủ xanh, checkout sạch regenerate được, và có bản release.

## 2. Không phải mục tiêu (đã chốt với user, 2026-11-13)

**Không** biến repo này thành thư viện component generic để tách ra làm nhiều
game khác. Đó là một hướng khác, cần thiết kế lại từ đầu (interface ổn định
có version, cắt coupling với game object/frame system, trừu tượng hóa
semantics riêng của Mindustry thành mô hình chung). Chỉ xem xét hướng đó
**sau khi** port xong và nghiệm thu xong. Trong lúc port, không hy sinh
fidelity để lấy reusability.

## 3. Kế hoạch — C01–C12 (backlog)

| Chương | Nội dung | Trạng thái (2026-11-13) |
| --- | --- | --- |
| C01 | Ore selection / proximity (Drill) | Đường chính chạy được; complete lifecycle còn mở |
| C02 | Output / dump / transport theo Building | Primary có đường composition cũ; secondary còn local fallback |
| C03 | Power consumer và Drill dùng điện | Có state power riêng; đang nối consumer thật vào live path (C07 tiếp nối) |
| C04 | Liquid supply / flow / capacity / persistence | Kho và remove thật đã có; flow null |
| C05 | Consumer initialization, rules và reload | Direct single-liquid subset đã nối; mixed/inherited/dynamic chưa đóng |
| C06 | Vòng factory → core → defense chạy hoàn chỉnh | **ĐÓNG** (N2139) |
| C07 | Units, waves, world và campaign | **ĐANG LÀM** — power.status live read, family by family |
| C08 | Generated semantics / unsupported ledger | ĐANG LÀM — inventory đã phân loại; VM nhận core/data, Windows đã nhận gameplay; xem kế hoạch C08 2026-11-29 |
| C09 | Facade / bridge và SSOT quality | Chưa bắt đầu |
| C10 | Save / load / network | Chưa bắt đầu |
| C11 | Presentation, ổn định và hiệu năng | Chưa bắt đầu (có playable shell) |
| C12 | Clean reproducibility và release | Chưa bắt đầu |

Thứ tự làm việc: theo backlog và mục "Next" trong handoff mới nhất
(`docs/superpowers/handoffs/`). Khi trống task, tự làm slice tiếp theo, không
đợi user giao.

**Chia family giữa hai line (Isabella 2026-11-17):** VM này chỉ làm
Turret/BurstDrill/Radar/Game + **BuildTurret** (quyết main thread 2026-11-22 ~16:10 +07: BuildTurret extends BaseTurret, BlockGroup.turrets, họ Turret; slice đầu N2423); line Windows chỉ làm RepairTower/RepairTurret
+ PointDefenseTurret (Isabella 2026-11-18 ~16:08 +07, sau 9 slice liên tiếp
N2239–N2247 của line Windows) + **Weapon** (Isabella 2026-11-23 ~12:56 +07,
remote đã làm 11 slice Weapon liên tiếp N2534–N2544)
(chi tiết + lý do xem AGENTS.md). Không làm slice thuộc family của line kia.

**C08 gameplay — Windows đã nhận (user 2026-12-02):** nhận cụm gameplay
baseline 3.481 method theo kế hoạch C08 §7, giữ nguyên ownership class/family
cũ của VM. Chi tiết tại `handoffs/2026-12-02-c08-windows-gameplay-ownership.md`.
Đây là phân công implementation, không phải yêu cầu test lặp hai hệ điều hành.

**Chia số N theo line (Isabella 2026-11-23 ~12:56 +07):** VM line chỉ lấy
N2449–N2999; line Windows chỉ lấy N3000 trở lên (khoảng 2545–2999 trống
ở snapshot merge cũ, không phải reservation cấm VM dùng về sau). Không lấy số ngoài range của line
mình; sắp vượt range thì DỪNG và báo. Draft scope không ghi số N tạm, chỉ
nhãn slot — số thật cấp lúc spawn từ allocations.json.

## 4. Tiến độ hiện tại (2026-11-13 ~11:52 +07)

- Main trên fork ở `a3c01eb` (N2149 BurstDrill power.status DONE + PUSHED).
- **N2150 SolidPump power.status (water-extractor): GREEN xong** (targeted
  4/4, Godot proof 9 key xanh, SSOT 11310/1601/1522/2835 trên disk) — đang
  chờ neighbours xanh rồi launch gate, sau đó mới commit + push.
- Sau N2150: PointDefenseTurret (segment) / TractorBeamTurret (parallax)
  power.status, rồi các mục deferred (spawn_occupied, allow_update,
  moveOutPayload, net drone sync, turret ammo/nitrogen rows, shouldConsume
  gates, updateTile advances).
- Repo làm việc là fork `Lasthope1508/mindustry-godot-transpiler`
  (`origin` = fork, `upstream` = `duynguyen16689/mindustry-godot-transpiler`).
  Local worktree: `~/workspace/mindustry-godot-transpiler`.

## 5. Bằng chứng Godot — Linux hoặc Windows là đủ

- **Quyết định user, xác nhận lại 2026-12-02:** mỗi proof chỉ cần PASS trên
  **một trong hai hệ điều hành Linux hoặc Windows**, cho đúng implementation
  đang xét. Không bắt buộc chạy cả hai; không tạo nợ Windows khi Linux đã đạt,
  và không tạo nợ Linux khi Windows đã đạt. Quy tắc này thay thế yêu cầu
  Windows-track riêng trước đây trong mục này và các kế hoạch bàn giao cũ.
- Phải có bằng chứng Godot thật: định danh scene/test và implementation/SHA,
  phiên bản engine, assertions/matches đạt và kết quả lỗi runtime. Gate thiếu
  engine, test tĩnh hoặc dòng ghi GREEN không đủ chi tiết không tự thay thế
  bằng chứng đó. Hợp đồng kiểm định: `tasks/hourly-godot-validation.md`.
- Chỉ đưa vào queue khi chưa có proof đạt phù hợp hoặc implementation liên
  quan đã thay đổi khiến bằng chứng cũ không còn áp dụng. Chỉ thiếu kết quả
  ở hệ điều hành thứ hai không phải lý do chạy lại.
- [x] N3000 `C08BuildPlanCopyProof` — Windows Godot 4.6.2: 13 behavioral checks, registry checks and matches=true, runtime errors empty. N3000 helper scope; actual receiver/default/copy binding is N3009. samePos/set/parameterized constructors and live callers remain open. See `reports/2026-12-02-c08-build-plan-copy.md`. No mandatory Linux rerun.
- [x] N3001 `C08ColorMapperProof` — Windows Godot 4.6.2/MCP: 16 behavioral checks plus registry checks and matches=true, errors empty. State helpers only; see `reports/2026-12-03-c08-color-mapper.md`. No mandatory Linux rerun.
- [x] N3002 `C08StatusEntrySetProof` — Windows Godot 4.6.2/MCP: 16 behavioral checks plus registry checks and matches=true, errors empty. N3002 helper scope; actual generated ten-field allocation/set binding is N3010. Pools/StatusComp/live status lifecycle remains open. See `reports/2026-12-03-c08-status-entry-set.md`. No mandatory Linux rerun.
- [x] N3003 `C08BuildPlanSetProof` — Windows Godot4.6.2/MCP:13 behavioral flags plus registry checks and matches=true, errors empty. BuildPlan.set helper reuses N1360; generated/live integration deferred. See `reports/2026-12-03-c08-build-plan-set.md`. No mandatory Linux rerun.
- [x] N3004 `C08EntityGroupAccessorsProof` — Windows Godot4.6.2/MCP:17 flags PASS, errors empty. EntityGroup mappingEnabled/isEmpty/size projection helpers only; generated/live lifecycle deferred. See `reports/2026-12-04-c08-entity-group-accessors.md`. No mandatory Linux rerun.
- [x] N3005 `C08EntityGroupUseTreeProof` — Windows Godot4.6.2/MCP:11 flags PASS, errors empty. EntityGroup.useTree nullable-reference helper only; generated/live lifecycle deferred. See `reports/2026-12-04-c08-entity-group-use-tree.md`. No mandatory Linux rerun.
- [x] N3006 `C08EntityGroupIdCounterProof` — Windows Godot4.6.2/MCP:23 flags PASS, errors empty. N3006 helper scope; actual base-script static lastId/typed entrypoints are N3011. Constructors/instance state/EntityComp/live lifecycle remain open. See `reports/2026-12-04-c08-entity-group-id-counter.md`. No mandatory Linux rerun.
- [x] N3007 `C08AiContentTypesProof` — Windows Godot4.6.2/MCP:11 flags PASS, errors empty. N3007 helper scope; direct generated entrypoints are connected in N3008. Constructors, live callers and lifecycle remain open. See `reports/2026-12-04-c08-ai-content-types.md`. No mandatory Linux rerun.
- [x] N3008 `C08AiContentTypesGeneratedProof` — actual Windows Godot 4.6.2 GUI/MCP: 11 flags PASS, errors empty; generated UnitCommand/UnitStance entrypoints reuse N3007, zero extra source-method credits. Constructors/lifecycle/live callers remain open. See `reports/2026-12-05-c08-ai-content-types-generated.md` and mode-correction report.
- [x] N3009 `C08BuildPlanGeneratedCopyProof` — actual Windows Godot 4.6.2 GUI/MCP: 19 flags PASS, errors empty. Twelve real receiver fields/defaults and base-object copy binding reuse N3000, zero extra source-method credit. samePos/set/parameterized constructors/live callers remain open. See `reports/2026-12-05-c08-build-plan-generated-copy.md`.
- [x] Windows audit ordering / C05 fixture repair (zero N/method credit): full 7511 tests, failures/errors/skips 0; actual Windows Godot 4.6.2 GUI/MCP 5 scenes / 156 flags PASS. Original 48 C05 expressions and tick schedule preserved; no gameplay/SSOT changes. See `reports/2026-12-05-windows-audit-ordering-c05-fixture.md`.
- [x] N3010 `C08StatusEntryGeneratedProof` — actual Windows Godot4.6.2 GUI/MCP23 flags PASS, errors empty. Ten real properties/defaults and return-self setter binding reuse N3002; zero extra method credit. Original frozen full7558 zero failures/errors/skips; additive N2591 integration selected28 +six validators PASS, existing Linux proof accepted. Pools/StatusComp/live lifecycle remains open. See `reports/2026-12-06-c08-status-entry-generated.md`.
- N3022 PASS branch candidate: source credit2 (N734 integrations remain0duplicate); Windows GUI/MCP and Java proof retained. Frozen 2cb23265e (main46d4): mirror805/805, full gate9669/9669, 0F/0E/0skip. Main merge pending; latest main/checks require recheck. See `reports/2026-12-08-windows-n3018-n3022-final-batch.md`.
- [ ] N3026/N3027 unban IP/ID state projections: targeted6 PASS and actual Godot MCP13 flags/scene; zero method-completion credit. Generated/live event closure and final integrated gate pending. See `reports/2026-12-14-windows-net-unban.md`.
- [ ] N3023 (state adapter targeted PASS only; full gate/generated/live closure pending; 0 method credit) `C08AdministrationForceSaveProof` — Windows Godot 4.6.2: guarded `modified && loaded` persistence branch, modified reset, state identity and SSOT registry invariants; 3 targeted tests PASS, 7 proof flags true, `matches=true`, runtime errors empty. The adapter reports the guarded settings write as `persisted` and does not write host `Core.settings`. See `reports/2026-12-12-windows-n3023-administration-force-save.md`.
- [ ] N3024 (state adapter targeted PASS only; full gate/generated/live closure pending; 0 method credit) `C08AdministrationBanPlayerIpProof` — Windows Godot 4.6.2: duplicate guard, matching PlayerInfo ban mutation, banned IP append, save flag, event marker and SSOT invariants; 3 targeted tests PASS, `matches=true`, runtime errors empty. See `reports/2026-12-12-windows-n3024-administration-ban-player-ip.md`.
- [ ] N3025 (state adapter targeted PASS only; full gate/generated/live closure pending; 0 method credit) `C08AdministrationBanPlayerIdProof` — Windows Godot 4.6.2: duplicate guard, getCreateInfo creation, PlayerInfo ban mutation, save flag, event marker and SSOT invariants; 3 targeted tests PASS, `matches=true`, runtime errors empty. See `reports/2026-12-12-windows-n3025-administration-ban-player-id.md`.
- N3021 PASS branch candidate: source credit1 (N734 integrations remain0duplicate); Windows GUI/MCP and Java proof retained. Frozen 2cb23265e (main46d4): mirror805/805, full gate9669/9669, 0F/0E/0skip. Main merge pending; latest main/checks require recheck. See `reports/2026-12-08-windows-n3018-n3022-final-batch.md`.
- N3020 PASS branch candidate: source credit0 (N734 integrations remain0duplicate); Windows GUI/MCP and Java proof retained. Frozen 2cb23265e (main46d4): mirror805/805, full gate9669/9669, 0F/0E/0skip. Main merge pending; latest main/checks require recheck. See `reports/2026-12-08-windows-n3018-n3022-final-batch.md`.
- N3019 PASS branch candidate: source credit1 (N734 integrations remain0duplicate); Windows GUI/MCP and Java proof retained. Frozen 2cb23265e (main46d4): mirror805/805, full gate9669/9669, 0F/0E/0skip. Main merge pending; latest main/checks require recheck. See `reports/2026-12-08-windows-n3018-n3022-final-batch.md`.
- N3018 PASS branch candidate: source credit1 (N734 integrations remain0duplicate); Windows GUI/MCP and Java proof retained. Frozen 2cb23265e (main46d4): mirror805/805, full gate9669/9669, 0F/0E/0skip. Main merge pending; latest main/checks require recheck. See `reports/2026-12-08-windows-n3018-n3022-final-batch.md`.
- [x] N3017 (first commit `2f6d293ae`, before documentation amend): Actual LVar.numf/numfOrNan/numi3 methods; Windows GUI/MCP83/83/85, targeted21, acceptance67/wiring32+250/sixvalidators PASS. Integrated N3014-N3017 source `a2bc5b0e6`: mirror803/full7970/180chunks PASS, 0F/0E/0skip. Original input-fixture RED retained. Five LVar methods/lifecycle remain open; no duplicate-platform debt. See `reports/2026-12-08-windows-n3014-n3017-final-batch.md`.
- [x] N3014 `C08LVarGeneratedReceiverProof` — actual LVar seven-field receiver, three constructor overloads and nine object/number methods. Windows Godot4.6.2 GUI/MCP49/49, errors0; targeted642, wiring32/250, six validators and full7735 PASS. Source-valid required-name inspection allocation; remaining eight methods/live logic lifecycle open. See `reports/2026-12-07-c08-lvar-generated-receiver.md`. Linux OR Windows is sufficient.
- [x] N3015: Damage.Collided set/reset2methods; Windows GUI/MCP73+44 and targeted+wiring653/wiring32+250/six validators PASS. Final integrated mirror803/full7841 PASS, 0F/0E/0skip; no second-platform debt. See `reports/2026-12-07-windows-n3014-n3016-final-batch.md` for tested SHA and evidence. See `reports/2026-12-07-c08-damage-collided-generated-receiver.md`.
- [x] N3016: Required-constructor LogicLink.copy1method, GUI/MCP21, targeted+wiring658, wiring32/250/six validators PASS. Third batch slice; final integrated mirror803/full7841 PASS, 0F/0E/0skip. See `reports/2026-12-07-windows-n3014-n3016-final-batch.md`. See `reports/2026-12-07-c08-logic-link-generated-copy.md`.
- [x] N3013 `C08BuildPlanGeneratedGetxyProof` — actual generated getX/getY, same-receiver virtual dispatch exactly once. Windows Godot4.6.2 GUI/MCP66/66, errors0; targeted42, wiring32/250, six validators and full7699 PASS. Two new source methods; constructors/samePos/set/live callers remain open. See `reports/2026-12-06-c08-build-plan-generated-getxy.md`. Linux OR Windows is sufficient. N2598/N2599 integration56 static/six validators PASS; census7727 only, original full7699 retained.
- [x] N3012 `C08BuildPlanGeneratedPositionProof` — actual Windows4.6.2 GUI/MCP56 PASS, errors0/stopped; actual Block.offset prerequisite0credit +drawx/drawy2methods, int32-before-binary32 arithmetic. Full7629 zero failures/errors/skips; targeted146 (110 legacy Block), wiring32+250/sixvalidators PASS. getX/getY are completed by N3013; constructors/samePos/set/live callers remain open. See `reports/2026-12-06-c08-build-plan-generated-position.md`. Additive main `d9947463e67673f86d45eb6e69ec9e6362d2d53d` integration188 static/six validators PASS; discovery7,693 only, no full7,693 claim; original full7,629 context retained.
- [x] N3011 `C08EntityGroupGeneratedStaticIdProof` — actual Windows Godot4.6.2 GUI/MCP22 flags PASS, errors empty. Actual base-class static lastId plus typed nextId/checkNextId reuse N3006, zero extra method credit. Original frozen full7585 zero failures/errors/skips; cumulative N2592/N2593 integration selected40 +six validators PASS, Linux passed vectors accepted within tested scope; separate N2593 getSectorSize binary32 source-analysis finding pending VM implementation review (not native RED/no OS debt), no blanket N2593 numeric parity claim. Constructors/instance state/live lifecycle remain open. See `reports/2026-12-06-c08-entity-group-generated-static-id.md`.
- **Danh sách lịch sử bên dưới:** checkbox và câu "Chưa chạy trên Windows
  Godot" ghi trạng thái Windows tại thời điểm bàn giao, không phải backlog
  kiểm định bắt buộc hiện tại. Không cộng số checkbox trống thành nợ Godot;
  đối chiếu reports/evidence đúng implementation trước khi kết luận. Không
  đổi checkbox sang PASS Windows nếu chưa thực sự chạy Windows.
  - [x] N2148 `C07TurretPowerStatusProof` — Linux GREEN 09:35 (10 key).
    Scene tới Windows theo commit `9917082`. Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2149 `C07BurstDrillPowerStatusProof` — Linux GREEN 10:50 (9 key).
    Scene tới Windows theo commit `ded31ea`. Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2150 `C07SolidPumpPowerStatusProof` — Linux GREEN 11:5x (9 key).
    Scene tới Windows theo slice commit `765c2f3` (pushed ~12:2x, main
    `e605718`). Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2151 `C07PointDefenseTurretPowerStatusProof` — Linux GREEN 12:45 (9 key).
    Scene tới Windows theo slice commit `b92a4ff` (pushed ~13:3x, main
    `4d23cd7`). Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2152 `C07TractorBeamTurretPowerStatusProof` — Linux GREEN 13:55 (9 key).
    Scene tới Windows theo slice commit `4bba657` (pushed ~14:16, main
    `9e36cc0`). Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2153 `C07FrackerPowerStatusProof` — Linux GREEN 14:40 (9 key).
    Scene tới Windows theo slice commit `07fa495` (pushed ~15:3x, main
    `ecf2641`). Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2154 `C07MechanicalPumpPowerStatusProof` — Linux GREEN 16:23 (9 key).
    Scene tới Windows theo slice commit `f97c030` (pushed ~17:2x, main
    `4ff5936`). Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [x] N2155 `C07BeamDrillPowerStatusProof` — Linux GREEN 17:45 (9 key).
    Scene tới Windows theo slice commit `ad1696f` (pushed ~18:3x, main
    `e4860fd`). Đã chạy trên Windows Godot 2026-11-13 (PR #2, commit `b0a989c`): 48/48 test đạt, 10/10 scene matches=true — xem `docs/superpowers/reports/2026-11-13-windows-godot-n2146-n2155.md`.
  - [ ] N2156 `C07MendProjectorPowerStatusProof` — Linux GREEN 19:09 (9 key).
    Scene tới Windows theo slice commit `fbe08f1` (pushed ~19:3x, main
    `0bf8a84`). Chưa chạy trên Windows Godot.
  - [ ] N2157 `C07OverdriveProjectorPowerStatusProof` — Linux GREEN 20:00 (9 key).
    Scene tới Windows theo slice commit `97f27f7` (pushed ~20:5x, main
    `d9ef566`). Chưa chạy trên Windows Godot.
  - [ ] N2158 `C07ForceProjectorPowerStatusProof` — Linux GREEN 21:15 (9 key).
    Scene tới Windows theo slice commit `5edf125` (pushed ~21:4x, main
    `1466f2c`). Chưa chạy trên Windows Godot.
  - [ ] N2159 `C07BaseShieldPowerStatusProof` — Linux GREEN 22:00 (9 key).
    Scene tới Windows theo slice commit `7fa573d` (pushed ~22:3x, main
    `1bc71df`). Chưa chạy trên Windows Godot.
  - [ ] N2160 `C07RegenProjectorPowerStatusProof` — Linux GREEN 23:05 (9 key).
    Scene tới Windows theo slice commit `4bc4f41` (pushed ~23:3x, main
    `c7dcb34`). Chưa chạy trên Windows Godot.
  - [ ] N2161 `C07ConstructorPowerStatusProof` — Linux GREEN 00:05 (9 key).
    Scene tới Windows theo slice commit `9593f78` (pushed ~00:3x, main
    `e64c7f9`). Chưa chạy trên Windows Godot.
  - [ ] N2162 `C07PayloadLoaderPowerStatusProof` — Linux GREEN 01:10 (9 key).
    Scene tới Windows theo slice commit `01a948f` (pushed ~01:3x, main
    `1a31cbd`). Chưa chạy trên Windows Godot.
  - [ ] N2163 `C07PayloadUnloaderPowerStatusProof` — Linux GREEN 02:13 (9 key).
    Scene tới Windows theo slice commit `373449b` (pushed ~02:3x, main
    `399a135`). Chưa chạy trên Windows Godot.
  - [ ] N2164 `C07PayloadMassDriverPowerStatusProof` — Linux GREEN 03:00 (9 key).
    Scene tới Windows theo slice commit `e656fc9` (pushed ~03:3x, main
    `409abf9`). Chưa chạy trên Windows Godot.
  - [ ] N2165 `C07UnitCargoLoaderPowerStatusProof` — Linux GREEN 04:05 (9 key).
    Scene tới Windows theo slice commit `abc46f4` (pushed ~04:3x, main
    `6ad08da`). Chưa chạy trên Windows Godot.
  - [ ] N2166 `C07PayloadDeconstructorPowerStatusProof` — Linux GREEN 05:0x (9 key).
    Scene tới Windows theo slice commit `a66fd4d` (pushed ~05:3x, main
    `2386113`). Chưa chạy trên Windows Godot.
  - [ ] N2167 `C07UnitFactoryPowerStatusProof` — Linux GREEN 06:15 (9 key).
    Scene tới Windows theo slice commit `604323b` (pushed ~06:4x, main
    `65e3b81`). Chưa chạy trên Windows Godot.
  - [ ] N2168 `C07UnitAssemblerModulePowerStatusProof` — Linux GREEN 07:14 (9 key).
    Scene tới Windows theo slice commit `f4353a1` (pushed ~07:5x, main
    `6eafa41`). Chưa chạy trên Windows Godot.
  - [ ] N2169 `C07SeparatorPowerStatusProof` — Linux GREEN 08:20 (9 key).
    Scene tới Windows theo slice commit `0bcec1e` (pushed ~09:2x, main
    `05d2011`). Chưa chạy trên Windows Godot.
  - [ ] N2170 `C07WallCrafterPowerStatusProof` — Linux GREEN 09:50 (9 key).
    Scene tới Windows theo slice commit `c1a85e9` (pushed ~10:2x, main
    `af82d58`). Chưa chạy trên Windows Godot.
  - [ ] N2171 `C07MassDriverPowerStatusProof` — Linux GREEN 10:52 (9 key).
    Scene tới Windows theo slice commit `2451250` (pushed ~11:3x, main
    `734e636`). Chưa chạy trên Windows Godot.
  - [ ] N2172 `C07LaunchPadPowerStatusProof` — Linux GREEN 12:18 (9 key).
    Scene tới Windows theo slice commit `cf2dbbe` (pushed ~13:2x, main
    `decebb7`). Chưa chạy trên Windows Godot.
  - [ ] N2173 `C07RadarPowerStatusProof` — Linux GREEN 13:5x (9 key).
    Scene tới Windows theo slice commit `7690efd` (pushed ~15:2x, main
    `fa58b0b`). Chưa chạy trên Windows Godot.
  - [ ] N2174 `C07RepairTurretPowerStatusProof` — Linux GREEN 16:0x (9 key).
    Scene tới Windows theo slice commit `bbfb461` (pushed ~16:3x, main
    `385f111`). Chưa chạy trên Windows Godot.
  - [ ] N2175 `C07ShieldWallPowerStatusProof` — Linux GREEN 17:2x (9 key).
    Scene tới Windows theo slice commit `8eb09d5` (pushed ~18:2x, main
    `0b96491`). Chưa chạy trên Windows Godot.
  - [ ] N2176 `C07RepairTowerPowerStatusProof` — Linux GREEN 19:0x (9 key).
    Scene tới Windows theo slice commit `5eadd36` (pushed ~19:5x, main
    `a0cb7fb`). Chưa chạy trên Windows Godot.
  - [ ] N2177 `C07ShockwaveTowerPowerStatusProof` — Linux GREEN 20:40 (9 key).
    Scene tới Windows theo slice commit `444aa04` (pushed ~21:3x, main
    `714544a`). Chưa chạy trên Windows Godot.
  - [ ] N2178 `C07ItemBridgePowerStatusProof` — Linux GREEN 22:40 (9 key).
    Scene tới Windows theo slice commit `6b99e27` (pushed ~23:1x, main
    `f3ebec5`). Chưa chạy trên Windows Godot.
  - [ ] N2179 `C07LiquidBridgePowerStatusProof` — Linux GREEN 23:3x (9 key).
    Scene tới Windows theo slice commit `901f181` (pushed ~00:4x, main
    `a2d644e`). Chưa chạy trên Windows Godot.
  - [ ] N2180 `C07StackConveyorPowerStatusProof` — Linux GREEN 01:0x (9 key).
    Scene tới Windows theo slice commit `7c3b67e` (pushed ~02:1x, main
    `df55fef`). Chưa chạy trên Windows Godot.
  - [ ] N2181 `C07StackRouterPowerStatusProof` — Linux GREEN 02:35 (9 key).
    Scene tới Windows theo slice commit `73f7fc3` (pushed ~03:2x, main
    `ec45a65`). Chưa chạy trên Windows Godot.
  - [ ] N2182 `C07ImpactReactorPowerStatusProof` — Linux GREEN 03:5x (9 key).
    Scene tới Windows theo slice commit `c53013f` (pushed ~04:5x, main
    `c2e182a`). Chưa chạy trên Windows Godot.
  - [ ] N2183 `C07AcceleratorPowerStatusProof` — Linux GREEN 05:2x (9 key).
    Scene tới Windows theo slice commit `fc5b03a` (pushed ~06:1x, main
    `e68facf`). Chưa chạy trên Windows Godot.
  - [ ] N2184 `C07BuildTurretPowerStatusProof` — Linux GREEN 06:4x (9 key).
    Scene tới Windows theo slice commit `5dfba6e` (pushed ~07:3x, main
    `7c6edd5`). Chưa chạy trên Windows Godot.
  - [ ] N2185 `C07LightBlockPowerStatusProof` — Linux GREEN 08:1x (9 key).
    Scene tới Windows theo slice commit `ffe1153` (pushed ~08:5x, main
    `1c161f8`). Chưa chạy trên Windows Godot.
  - [ ] N2186 `C07ImpactReactorPowerProductionProof` — Linux GREEN 09:4x (9 key).
    Scene tới Windows theo slice commit `ec17915` (pushed ~10:2x, main
    `931c49b`). Chưa chạy trên Windows Godot.
  - [ ] N2187 `C07ImpactReactorConsumeProof` — Linux GREEN 10:5x (7 key).
    Scene tới Windows theo slice commit `02e812d` (pushed ~11:4x, main
    `19d3078`). Chưa chạy trên Windows Godot.
  - [ ] N2188 `C07RepairTurretShouldConsumeProof` — Linux GREEN 12:35 (9 key).
    Scene tới Windows theo slice commit `5b716a5` (pushed ~13:2x, main
    `1db19d6`). Chưa chạy trên Windows Godot.
  - [ ] N2189 `C06UnitFactoryShouldConsumeProof` — Linux GREEN ~13:4x (45 key).
    Scene tới Windows theo slice commit `bcde8e4` (pushed ~14:0x, main
    `0607d3e`). Chưa chạy trên Windows Godot.
  - [ ] N2190 `C07RepairTowerTargetRefreshProof` — Linux GREEN 14:45 (7 key).
    Scene tới Windows theo slice commit `f10c459` (pushed ~15:5x, main
    `377984d`). Chưa chạy trên Windows Godot.
  - [ ] N2191 `C07RepairTowerShouldConsumeProof` — Linux GREEN 16:3x (5 key).
    Scene tới Windows theo slice commit `23f5a99` (pushed ~16:5x, main
    `2a5bca1`). Chưa chạy trên Windows Godot.
  - [ ] N2192 `C07ShockwaveTowerChargeProof` — Linux GREEN 17:1x (6 key).
    Scene tới Windows theo slice commit `b028951` (pushed ~17:4x, main
    `8b609ad`). Chưa chạy trên Windows Godot.
  - [ ] N2193 `C07ShockwaveTowerShouldConsumeProof` — Linux GREEN 18:1x (6 key).
    Scene tới Windows theo slice commit `2e75942` (pushed ~18:5x, main
    `927e6fd`). Chưa chạy trên Windows Godot.
  - [ ] N2194 `C07ShockwaveTowerFireProof` — Linux GREEN 19:1x (6 key).
    Scene tới Windows theo slice commit `a0a59cb` (pushed ~19:5x, main
    `188c3f5`). Chưa chạy trên Windows Godot.
  - [ ] N2195 `C07ShockwaveTowerBulletScanProof` — Linux GREEN 20:1x (6 key).
    Scene tới Windows theo slice commit `5a59201` (pushed ~20:5x, main
    `24b6602`). Chưa chạy trên Windows Godot.
  - [ ] N2196 `C07ShockwaveTowerWaveDamageProof` — Linux GREEN 21:15 (6 key).
    Scene tới Windows theo slice commit `3d1d842` (pushed ~21:5x, main
    `58b8b74`). Chưa chạy trên Windows Godot.
  - [ ] N2197 `C07ShockwaveTowerFireEffectsProof` — Linux GREEN 22:15 (5 key).
    Scene tới Windows theo slice commit `827214b` (pushed ~22:5x, main
    `ac73b00`). Chưa chạy trên Windows Godot.
  - [ ] N2198 `C07ShockwaveTowerHitEffectProof` — Linux GREEN 23:15 (5 key).
    Scene tới Windows theo slice commit `e9a93fc` (pushed ~23:5x, main
    `e337f79`). Chưa chạy trên Windows Godot.
  - [ ] N2199 `C07ShockwaveTowerUseEventProof` — Linux GREEN 00:15 (5 key).
    Scene tới Windows theo slice commit `b358550` (pushed ~00:5x, main
    `2ab4ec0`). Chưa chạy trên Windows Godot.
  - [ ] N2200 `C07ShockwaveTowerTimerCadenceProof` — Linux GREEN 01:45 (8 key).
    Scene tới Windows theo slice commit `9e0ee48` (pushed ~03:1x, main
    `1136e56`). Chưa chạy trên Windows Godot.
  - [ ] N2201 `C07BuildTurretShouldConsumeProof` — Linux GREEN 03:42 (6 key).
    Scene tới Windows theo slice commit `d7a3027` (pushed ~04:1x, main
    `05c4877`). Chưa chạy trên Windows Godot.
  - [ ] N2202 `C07ShieldWallBrokenProof` — Linux GREEN 04:39 (6 key).
    Scene tới Windows theo slice commit `4532fb20` (pushed ~05:0x, main
    `8d573fa2`). Chưa chạy trên Windows Godot.
  - [ ] N2203 `C07ShieldWallDamageProof` — Linux GREEN 05:3x (6 key).
    Scene tới Windows theo slice commit `4c7ece6c` (pushed ~06:0x, main
    `bb46612f`). Chưa chạy trên Windows Godot.
  - [ ] N2204 `C07ShieldWallUpdateTileProof` — Linux GREEN 06:4x (8 key).
    Scene tới Windows theo slice commit `ef32a852` (pushed ~07:2x, main
    `17cd0e20`). Chưa chạy trên Windows Godot.
  - [ ] N2205 `C07LaunchPadShouldConsumeProof` — Linux GREEN ~08:03 (6 key).
    Scene tới Windows theo slice commit `68b32928` (pushed ~08:5x, main
    `b56b13b8`). Chưa chạy trên Windows Godot.
  - [ ] N2206 `C07LaunchPadSenseProgressProof` — Linux GREEN ~09:4x (6 key).
    Scene tới Windows theo slice commit `8db29088` (pushed ~10:0x, main
    `13fe94f3`). Chưa chạy trên Windows Godot.
  - [ ] N2207 `C07LaunchPadUpdateTileProof` — Linux GREEN ~10:2x (6 key).
    Scene tới Windows theo slice commit `6d642065` (pushed ~11:0x, main
    `dd7fb715`). Chưa chạy trên Windows Godot.
  - [ ] N2208 `C07MassDriverSenseProgressAcceptItemProof` — Linux GREEN ~11:3x (6 key).
    Scene tới Windows theo slice commit `1cd99dfc` (pushed ~12:1x, main
    `7b1d4523`). Chưa chạy trên Windows Godot.
  - [ ] N2209 `C07RepairTurretCoolantProof` — Linux GREEN ~12:3x (6 key).
    Scene tới Windows theo slice commit `a901d10e` (pushed ~13:0x, main
    `1ea52dfd`). Chưa chạy trên Windows Godot.
  - [ ] N2210 `C07UnitsNearbyProof` — Linux GREEN ~13:5x (6 key).
    Scene tới Windows theo slice commit `a43bb520` (pushed ~14:2x, main
    `7a5c6eaa`). Chưa chạy trên Windows Godot.
  - [ ] N2211 `C07RepairTowerNearbyDriverProof` — Linux GREEN ~14:5x (6 key).
    Scene tới Windows theo slice commit `978de467` (pushed ~15:2x, main
    `43116028`). Chưa chạy trên Windows Godot.
  - [ ] N2212 `C07RepairTurretTargetAcquireProof` — Linux GREEN ~15:3x (8 key).
    Scene tới Windows theo slice commit `67e50698` (pushed ~16:2x, main
    `fd0b5363`). Chưa chạy trên Windows Godot.
  - [ ] N2213 `C07RepairTurretHealAdvanceProof` — Linux GREEN ~17:1x (8 key).
    Scene tới Windows theo slice commit `fd7a3739` (pushed ~17:2x, main
    `288e7c47`). Chưa chạy trên Windows Godot.
  - [ ] N2214 `C07RepairTurretRotationSlerpProof` — Linux GREEN ~17:5x (8 key).
    Scene tới Windows theo slice commit `e1322bb7` (pushed ~18:3x, main
    `1513486b`). Chưa chạy trên Windows Godot.
  - [ ] N2215 `C07RepairTurretStrengthLerpProof` — Linux GREEN ~19:0x (8 key).
    Scene tới Windows theo slice commit `dcfff971` (pushed ~19:4x, main
    `bedcf73b`). Chưa chạy trên Windows Godot.
  - [ ] N2216 `C07ImpactReactorImpactPowerProof` — Linux GREEN ~21:0x (8 key).
    Scene tới Windows theo slice commit `86bce937` (pushed ~21:1x, main
    `7a16b0da`). Chưa chạy trên Windows Godot.
  - [ ] N2217 `C07RepairTurretReadWriteProof` — Linux GREEN ~22:2x (8 key).
    Scene tới Windows theo slice commit `7b7bd0a8` (pushed ~22:2x, main
    `4a6b665e`). Chưa chạy trên Windows Godot.
  - [ ] N2218 `C07AcceleratorBatteryProof` — Linux GREEN ~22:5x (6 key).
    Scene tới Windows theo slice commit `5652bba4` (pushed ~23:3x, main
    `f959f50b`). Chưa chạy trên Windows Godot.
  - [ ] N2219 `C07RepairTurretDrawBeamProof` — Linux GREEN ~00:1x (8 key).
    Scene tới Windows theo slice commit `e33b33dc` (pushed ~01:1x, main
    `e4ec1a40`). Chưa chạy trên Windows Godot.
  - [ ] N2220 `C07RepairTurretDrawSelectPlaceProof` — Linux GREEN ~01:4x (8 key).
    Scene tới Windows theo slice commit `c2f81746` (pushed ~02:1x, main
    `6dd261a4`). Chưa chạy trên Windows Godot.
  - [ ] N2221 `C07RepairTurretShouldAmbientSoundStatusProof` — Linux GREEN ~02:4x (8 key).
    Scene tới Windows theo slice commit `ad384b23` (pushed ~03:0x, main
    `54ad2333`). Chưa chạy trên Windows Godot.
  - [ ] N2222 `C07RepairTurretAmbientSoundLoopProof` — Linux GREEN ~03:5x (6 key).
    Scene tới Windows theo slice commit `21c4e8a9` (pushed ~04:0x, main
    `0aee9f09`). Chưa chạy trên Windows Godot.
  - [ ] N2223 `C07RepairTurretSenseRangeRotationProof` — Linux GREEN ~04:3x (6 key).
    Scene tới Windows theo slice commit `99bafab1` (pushed ~04:5x, main
    `64db845f`). Chưa chạy trên Windows Godot.
  - [ ] N2224 `C07RepairTurretSetStatsProof` — Linux GREEN ~05:5x (8 key).
    Scene tới Windows theo slice commit `794dda4e` (pushed ~06:1x, main
    `78c5e470`). Chưa chạy trên Windows Godot.
  - [ ] N2225 `C07RepairTurretDrawProof` — Linux GREEN ~07:0x (6 key).
    Scene tới Windows theo slice commit `2c4a7f90` (pushed ~07:5x, main
    `3191fa9b`). Chưa chạy trên Windows Godot.
  - [ ] N2226 `C07RepairTurretInitProof` — Linux GREEN ~08:2x (3 key).
    Scene tới Windows theo slice commit `66b086e5` (pushed ~09:1x, main
    `33467ea1`). Chưa chạy trên Windows Godot.
  - [ ] N2227 `C07RepairTurretIconsProof` — Linux GREEN ~09:2x (3 key).
    Scene tới Windows theo slice commit `e1634f5a` (pushed ~09:5x, main
    `67ca79a6`). Chưa chạy trên Windows Godot.
  - [ ] N2228 `C07RepairTowerHealAdvanceProof` — Linux GREEN ~10:3x (8 key).
    Scene tới Windows theo slice commit `e08dc4ce` (pushed ~11:1x, main
    `3ddfa015`). Chưa chạy trên Windows Godot.
  - [ ] N2229 `C07RepairTowerOzoneConsumeProof` — Linux GREEN ~12:0x (7 key).
    Scene tới Windows theo slice commit `53f61ce6` (pushed ~13:0x, main
    `e18b6f61`). Chưa chạy trên Windows Godot.
  - [ ] N2230 `C07RepairTowerSetStatsProof` — Linux GREEN ~14:0x (4 key).
    Scene tới Windows theo slice commit `64b06843` (pushed ~14:3x, main
    `d0da254f`). Chưa chạy trên Windows Godot.
  - [ ] N2231 `C07RepairTowerDrawSelectPlaceProof` — Linux GREEN ~15:3x (9 key).
    Scene tới Windows theo slice commit `7a9fb143` (pushed ~16:0x, main
    `0ad1724d`). Chưa chạy trên Windows Godot.
  - [ ] N2232 `C07RepairTowerDrawProof` — Linux GREEN ~16:4x (12 key).
    Scene tới Windows theo slice commit `b570908e` (pushed ~17:2x, main
    `b3d7a5e1`). Chưa chạy trên Windows Godot.
  - [ ] N2233 `C07RepairTurretRangeBuildRotationProof` — Linux GREEN ~18:0x (6 key).
    Scene tới Windows theo slice commit `e776b073` (pushed ~18:3x, main
    `3a171f86`). Chưa chạy trên Windows Godot.
  - [ ] N2234 `C07RepairTurretSenseObjectProof` — Linux GREEN ~19:0x (7 key).
    Scene tới Windows theo slice commit `20e107f3` (pushed ~19:4x, main
    `d2dd4aeb`). Chưa chạy trên Windows Godot.
  - [ ] N2235 `C07RepairTurretAmbientSoundVolumeProof` — Linux GREEN ~20:0x (7 key).
    Scene tới Windows theo slice commit `0a1b5247` (pushed ~20:3x, main
    `1093c7c7`). Chưa chạy trên Windows Godot.
  - [ ] N2236 `C07RepairTurretBindBlockIdProof` — Linux GREEN ~21:3x (7 key).
    Scene tới Windows theo slice commit `96357c4b` (pushed ~21:5x, main
    `aaeb017c`). Chưa chạy trên Windows Godot.
  - [ ] N2237 `C07RepairTurretPerDefStatsProof` — Linux GREEN ~22:3x (5 key).
    Scene tới Windows theo slice commit `129eae95` (pushed ~22:5x, main
    `a921bf46`). Chưa chạy trên Windows Godot.
  - [ ] N2238 `C07RepairTowerPerDefStatsProof` — Linux GREEN ~23:34 (4 key).
    Scene tới Windows theo slice commit `f5683526` (pushed ~00:0x, main
    `8732b80b`). Chưa chạy trên Windows Godot.
  - [ ] N2239 `C07PointDefenseTurretTargetAcquireProof` — Linux GREEN ~00:38 (8 key).
    Scene tới Windows theo slice commit `7016e8d3` (pushed ~01:0x, main
    `e7ed23ca`). Chưa chạy trên Windows Godot.
  - [ ] N2240 `C07PointDefenseTurretAimShootProof` — Linux GREEN ~02:01 (8 key).
    Scene tới Windows theo slice commit `ca72f6b9` (pushed ~02:3x, main
    `480fd31c`). Chưa chạy trên Windows Godot.
  - [ ] N2241 `C07PointDefenseTurretShouldConsumeCoolantProof` — Linux GREEN ~03:13 (8 key).
    Scene tới Windows theo slice commit `64091326` (pushed ~04:0x, main
    `de65d796`). Chưa chạy trên Windows Godot.
  - [ ] N2242 `C07PointDefenseTurretLiveBulletsWiringProof` — Linux GREEN ~05:33 (8 key).
    Scene tới Windows theo slice commit `af2d4208` (pushed ~06:0x, main
    `f5bbd03c`). Chưa chạy trên Windows Godot.
  - [ ] N2243 `C07PointDefenseTurretSpawnTeamStampProof` — Linux GREEN ~09:19 (6 key).
    Scene tới Windows theo slice commit `e1fed830` (pushed ~10:0x, main
    `24bcef78`). Chưa chạy trên Windows Godot.
  - [ ] N2244 `C07PointDefenseTurretDrawProof` — Linux GREEN ~11:00 (6 key).
    Scene tới Windows theo slice commit `910e7fdf` (pushed ~11:5x, main
    `8f4a9d53`). Chưa chạy trên Windows Godot.
  - [ ] N2245 `C07PointDefenseTurretWriteReadProof` — Linux GREEN ~12:12 (8 key).
    Scene tới Windows theo slice commit `0f0683b7` (pushed ~12:5x, main
    `61a5ad16`). Chưa chạy trên Windows Godot.
  - [ ] N2246 `C07PointDefenseTurretSetStatsIconsProof` — Linux GREEN ~13:09 (8 key).
    Scene tới Windows theo slice commit `7b51999a` (pushed ~14:1x, main
    `6ac8c3ea`). Chưa chạy trên Windows Godot.
  - [ ] N2247 `C07PointDefenseTurretHitSizeRemovalProof` — Linux GREEN ~14:38 (8 key).
    Scene tới Windows theo slice commit `07100c53` (pushed ~15:3x, main
    `92f1468e`). Chưa chạy trên Windows Godot.
  - [ ] N2248 `C07PointDefenseTurretCoolantProof` — Linux GREEN ~16:4x (12 key).
    Scene tới Windows theo slice commit `997082d9` (pushed ~17:2x, main
    `7beadabe`). Chưa chạy trên Windows Godot.
  - [ ] N2249 `C07PointDefenseTurretPersistenceIntegrationProof` — Linux GREEN ~18:4x (8 key).
    Scene tới Windows theo slice commit `d6f7537d` (pushed ~20:0x, main
    `dd114d09`). Chưa chạy trên Windows Godot.
  - [ ] N2250 `C07ItemTurretAimShootProof` — Linux GREEN ~21:2x (10 key).
    Scene tới Windows theo slice commit `a2270c04` (pushed ~22:1x, main
    `9639adbc`). Chưa chạy trên Windows Godot.
  - [ ] N2251 `C07ItemTurretValidateTargetProof` — Linux GREEN ~23:1x (8 key).
    Scene tới Windows theo slice commit `0ecc5608` (pushed ~00:1x, main
    `059a737d`). Chưa chạy trên Windows Godot.
  - [ ] N2252 `C07ItemTurretBulletSpawnProof` — Linux GREEN ~01:1x (8 key).
    Scene tới Windows theo slice commit `3a846b15` (pushed ~01:5x, main
    `aba09129`). Chưa chạy trên Windows Godot.
  - [ ] N2253 `C07TurretWarmupProof` — Linux GREEN ~02:3x (8 key).
    Scene tới Windows theo slice commit `41f09353` (pushed ~03:2x, main
    `50163cc1`). Chưa chạy trên Windows Godot.
  - [ ] N2254 `C07TurretRecoilHeatProof` — Linux GREEN ~03:5x (8 key).
    Scene tới Windows theo slice commit `223fbcf0`. Chưa chạy trên Windows Godot.
  - [ ] N2255 `C07TurretShootStampProof` — Linux GREEN ~05:27 (8 key).
    Scene tới Windows theo slice commit `076e10e8`. Chưa chạy trên Windows Godot.
  - [ ] N2256 `C07TurretMultiRecoilProof` — Linux GREEN ~06:30 (8 key).
    Scene tới Windows theo slice commit `0a6a5494`. Chưa chạy trên Windows Godot.
  - [ ] N2257 `C07TurretMultiRecoilStampProof` — Linux GREEN ~08:1x (9 key).
    Scene tới Windows theo slice commit `2f244b54`. Chưa chạy trên Windows Godot.
  - [ ] N2258 `C07TurretRecoilOffsetProof` — Linux GREEN ~09:2x (8 key).
    Scene tới Windows theo slice commit `0ba552b7`. Chưa chạy trên Windows Godot.
  - [ ] N2259 `C07TurretChargeProof` — Linux GREEN ~11:2x (8 key).
    Scene tới Windows theo slice commit `e90d1466`. Chưa chạy trên Windows Godot.
  - [ ] N2260 `C07TurretUnitSyncProof` — Linux GREEN ~13:0x (8 key).
    Scene tới Windows theo slice commit `6e5acc29`. Chưa chạy trên Windows Godot.
  - [ ] N2261 `C07TurretLogicControlTimeProof` — Linux GREEN ~13:5x (8 key).
    Scene tới Windows theo slice commit `4cebe133`. Chưa chạy trên Windows Godot.
  - [ ] N2262 `C07TurretRotateSyncProof` — Linux GREEN ~14:3x (9 key).
    Scene tới Windows theo slice commit `f97d8dc0`. Chưa chạy trên Windows Godot.
  - [ ] N2263 `C07TurretHeatReqProof` — Linux GREEN ~15:3x (9 key).
    Scene tới Windows theo slice commit `7a5bbc88`. Chưa chạy trên Windows Godot.
  - [ ] N2264 `C07TurretControlProof` — Linux GREEN ~16:1x (10 key).
    Scene tới Windows theo slice commit `64c41a11`. Chưa chạy trên Windows Godot.
  - [ ] N2265 `C07TurretEfficiencyMultiplierProof` — Linux GREEN ~17:35 (9 key).
    Scene tới Windows theo slice commit `92a9a639`. Chưa chạy trên Windows Godot.
  - [ ] N2266 `C07TurretTargetPositionControlProof` — Linux GREEN ~18:2x (9 key).
    Scene tới Windows theo slice commit `a421f48a`. Chưa chạy trên Windows Godot.
  - [ ] N2267 `C07TurretSuperControlProof` — Linux GREEN ~19:3x (9 key).
    Scene tới Windows theo slice commit `5295a7ec`. Chưa chạy trên Windows Godot.
  - [ ] N2268 `C07TurretConfiguredDispatchProof` — Linux GREEN ~20:2x (12 key).
    Scene tới Windows theo slice commit `1d030ba5`. Chưa chạy trên Windows Godot.
  - [ ] N2269 `C07TurretQueuedBulletsProof` — Linux GREEN ~21:15 (12 key).
    Scene tới Windows theo slice commit `188a1ac3`. Chưa chạy trên Windows Godot.
  - [ ] N2270 `C07TurretPowerHeatFoldProof` — Linux GREEN ~23:05 (12 key).
    Scene tới Windows theo slice commit `b8e7f57b`. Chưa chạy trên Windows Godot.
  - [ ] N2271 `C07TurretChargeStateProof` — Linux GREEN ~00:3x (8 key).
    Scene tới Windows theo slice commit `a66bf630`. Chưa chạy trên Windows Godot.
  - [ ] N2272 `C07TurretCanConsumeHeatGateProof` — Linux GREEN ~01:5x (11 key).
    Scene tới Windows theo slice commit `5968f4f5`. Chưa chạy trên Windows Godot.
  - [ ] N2273 `C07TurretChargeEffectProof` — Linux GREEN ~03:20 (8 key).
    Scene tới Windows theo slice commit `62680702`. Chưa chạy trên Windows Godot.
  - [ ] N2274 `C07TurretUnitWorldPositionProof` — Linux GREEN ~04:00 (8 key).
    Scene tới Windows theo slice commit `40e856d7`. Chưa chạy trên Windows Godot.
  - [ ] N2275 `C07TurretUnitMaxHealthProof` — Linux GREEN ~05:10 (4 key).
    Scene tới Windows theo slice commit `67f55503`. Chưa chạy trên Windows Godot.
  - [ ] N2276 `C07TurretUnitHealthProof` — Linux GREEN ~06:3x (4 key).
    Scene tới Windows theo slice commit `a5ccb08e`. Chưa chạy trên Windows Godot.
  - [ ] N2277 `C07TurretIsShootingProof` — Linux GREEN ~08:3x (5 key).
    Scene tới Windows theo slice commit `23b993d8`. Chưa chạy trên Windows Godot.
  - [ ] N2278 `C07TurretLogicControlledProof` — Linux GREEN ~09:53 (5 key).
    Scene tới Windows theo slice commit `7d2d024f`. Chưa chạy trên Windows Godot.
  - [ ] N2279 `C07TurretActivationTimerProof` — Linux GREEN ~11:2x (5 key).
    Scene tới Windows theo slice commit `9bfee770`. Chưa chạy trên Windows Godot.
  - [ ] N2280 `C07TurretIsActiveProof` — Linux GREEN ~12:0x (6 key).
    Scene tới Windows theo slice commit `d523d6f6`. Chưa chạy trên Windows Godot.
  - [ ] N2281 `C07TurretCanHealProof` — Linux GREEN ~14:0x (6 key).
    Scene tới Windows theo slice commit `6865ec40`. Chưa chạy trên Windows Godot.
  - [ ] N2282 `C07TurretProgressProof` — Linux GREEN ~15:4x (5 key).
    Scene tới Windows theo slice commit `ef382162`. Chưa chạy trên Windows Godot.
  - [ ] N2283 `C07TurretSenseProof` — Linux GREEN ~17:0x (10 key).
    Scene tới Windows theo slice commit `8fda2dce`. Chưa chạy trên Windows Godot.
  - [ ] N2284 `C07BuildingCompSenseProof` — Linux GREEN ~18:0x (40 key).
    Scene tới Windows theo slice commit `bc60b186`. Chưa chạy trên Windows Godot.
  - [ ] N2285 `C07TurretStatusProof` — Linux GREEN ~10:0x (12 key).
    Scene tới Windows theo slice commit `fd76c4f`. Chưa chạy trên Windows Godot.
  - [ ] N2286 `C07BurstDrillWriteReadProof` — Linux GREEN ~10:4x (11 key).
    Scene tới Windows theo slice commit `44d5394`. Chưa chạy trên Windows Godot.
  - [ ] N2287 `C07SoundControlLoopProof` — Linux GREEN ~09:5x (10 key).
    Scene tới Windows theo slice commit `81d116f`. Chưa chạy trên Windows Godot.
  - [ ] N2288 `C07RadarIconsProof` — Linux GREEN ~12:5x (5 key).
    Scene tới Windows theo slice commit `3760228`. Chưa chạy trên Windows Godot.
  - [ ] N2289 `C07RepairTurretDrawBeamJitterProof` — Linux GREEN ~12:4x (11 key).
    Scene tới Windows theo slice commit `128c9f9`. Chưa chạy trên Windows Godot.
  - [ ] N2290 `C07RepairTurretDrawBeamPulseProof` — Linux GREEN ~13:3x (11 key).
    Scene tới Windows theo slice commit `ca0a252`. Chưa chạy trên Windows Godot.
  - [ ] N2291 `C07TurretShouldConsumeProof` — Linux GREEN ~12:4x (8 key).
    Scene tới Windows theo slice commit `4edf8ca`. Chưa chạy trên Windows Godot.
  - [ ] N2292 `C07TurretProgressProof` — Linux GREEN ~13:3x (8 key).
    Scene tới Windows theo slice commit `0573346`. Chưa chạy trên Windows Godot.
  - [ ] N2293 `C07TurretSenseProof` — Linux GREEN ~14:4x (12 key).
    Scene tới Windows theo slice commit `23a5ed1`. Chưa chạy trên Windows Godot.
  - [ ] N2294 `C07BurstDrillUpdateTileProof` — Linux GREEN ~14:0x (11 key).
    Scene tới Windows theo slice commit `b68749c`. Chưa chạy trên Windows Godot.
  - [ ] N2295 `C07BurstDrillShouldConsumeProof` — Linux GREEN ~14:5x (9 key).
    Scene tới Windows theo slice commit `fb21582`. Chưa chạy trên Windows Godot.
  - [ ] N2296 `C07BurstDrillLiquidRowsProof` — Linux GREEN ~14:5x (12 key).
    Scene tới Windows theo slice commit `ae71e71`. Chưa chạy trên Windows Godot.
  - [ ] N2297 `C07TurretMicroAccessorsProof` — Linux GREEN ~12:4x (15 key).
    Scene tới Windows theo slice commit `95973c7`. Chưa chạy trên Windows Godot.
  - [ ] N2298 `C07DrillSenseProof` — Linux GREEN ~12:4x (9 key).
    Scene tới Windows theo slice commit `230fee6`. Chưa chạy trên Windows Godot.
  - [ ] N2299 `C07SoundControlShouldPlayProof` — Linux GREEN ~13:1x (7 key).
    Scene tới Windows theo slice commit `dee32c7`. Chưa chạy trên Windows Godot.
  - [ ] N2300 `C07GameHeadlessProof` — Linux GREEN ~15:5x (6 key).
    Scene tới Windows theo slice commit `f84c402`. Chưa chạy trên Windows Godot.
  - [ ] N2301 `C07TurretEstimateDpsProof` — Linux GREEN ~11:0x (7 key).
    Scene tới Windows theo slice commit `b24ced5`. Chưa chạy trên Windows Godot.
  - [ ] N2302 `C07BurstDrillOnProximityUpdateProof` — Linux GREEN ~11:0x (11 key).
    Scene tới Windows theo slice commit `e994170`. Chưa chạy trên Windows Godot.
  - [ ] N2303 `C07RadarProgressProof` — Linux GREEN ~11:0x (4 key).
    Scene tới Windows theo slice commit `abf3dd0`. Chưa chạy trên Windows Godot.
  - [ ] N2305 `C07DrillShouldAmbientSoundProof` — Linux GREEN ~18:3x (6 check key).
    Scene tới Windows theo slice commit `647ad34`. Chưa chạy trên Windows Godot.
  - [ ] N2306 `C07SoundControlAlwaysPlayMusicProof` — Linux GREEN ~18:1x (6 check key).
    Scene tới Windows theo slice commit `2b2b51f`. Chưa chạy trên Windows Godot.
  - [ ] N2307 `C07TurretUnitProof` — Linux GREEN ~18:3x (7 check key).
    Scene tới Windows theo slice commit `c300a4b`. Chưa chạy trên Windows Godot.
  - [ ] N2308 `C07TurretUpdateTileWarmupProof` — Linux GREEN ~12:3x (15 key).
    Scene tới Windows theo slice commit `e50f45e`. Chưa chạy trên Windows Godot.
  - [ ] N2309 `C07BurstDrillSetStatsProof` — Linux GREEN ~12:3x (5 key).
    Scene tới Windows theo slice commit `10d3db6`. Chưa chạy trên Windows Godot.
  - [ ] N2310 `C07RadarWriteReadProof` — Linux GREEN ~12:3x (7 key).
    Scene tới Windows theo slice commit `4368280`. Chưa chạy trên Windows Godot.
  - [ ] N2311 `C07TurretFogRadiusProof` — Linux GREEN ~16:3x (10 key).
    Scene tới Windows theo slice commit `83bf0bc`. Chưa chạy trên Windows Godot.
  - [ ] N2312 `C07BurstDrillIconsProof` — Linux GREEN ~16:3x (6 key).
    Scene tới Windows theo slice commit `2b49c54`. Chưa chạy trên Windows Godot.
  - [ ] N2313 `C07TurretHasAmmoProof` — Linux GREEN ~00:1x (9 domain key).
    Scene tới Windows theo slice commit `3dbe237`. Chưa chạy trên Windows Godot.
  - [ ] N2314 `C07BurstDrillDrawProof` — Linux GREEN ~00:3x (12 domain key).
    Scene tới Windows theo slice commit `d7ed8c2`. Chưa chạy trên Windows Godot.
  - [ ] N2315 `C07SoundControlIsDarkProof` — Linux GREEN ~00:2x (8 domain key).
    Scene tới Windows theo slice commit `c062ccc`. Chưa chạy trên Windows Godot.
  - [ ] N2316 `C07TurretFindTargetProof` — Linux GREEN ~14:0x (14 key).
    Scene tới Windows theo slice commit `8e9ee6a`. Chưa chạy trên Windows Godot.
  - [ ] N2317 `C07BurstDrillAmbientVolumeProof` — Linux GREEN ~16:4x (8 key).
    Scene tới Windows theo slice commit `69751d1`. Chưa chạy trên Windows Godot.
  - [ ] N2318 `C07RadarCanPickupProof` — Linux GREEN ~16:4x (6 key).
    Scene tới Windows theo slice commit `52c7854`. Chưa chạy trên Windows Godot.
  - [ ] N2319 `C07TurretTrackingRangeProof` — Linux GREEN ~16:2x (10 key).
    Scene tới Windows theo slice commit `99a4c9f`. Chưa chạy trên Windows Godot.
  - [ ] N2320 `C07RadarUpdateTileProof` — Linux GREEN ~12:4x (10 key).
    Scene tới Windows theo slice commit `40e54d9`. Chưa chạy trên Windows Godot.
  - [ ] N2321 `C07RadarFogRadiusProof` — Linux GREEN ~12:4x (9 key).
    Scene tới Windows theo slice commit `205c102`. Chưa chạy trên Windows Godot.
  - [ ] N2322 `C07TurretWriteReadProof` — Linux GREEN ~19:1x (11 key).
    Scene tới Windows theo slice commit `aedbfdd`. Chưa chạy trên Windows Godot.
  - [ ] N2323 `C07DrillAmbientVolumeProof` — Linux GREEN ~19:1x (8 key).
    Scene tới Windows theo slice commit `f26a03d`. Chưa chạy trên Windows Godot.
  - [ ] N2327 `C07RadarDrawProof` — Linux GREEN ~19:2x (11 key).
    Scene tới Windows theo slice commit `c21704a`. Chưa chạy trên Windows Godot.
  - [ ] N2328 `C07TurretIsActiveProof` — Linux GREEN ~20:3x (11 key).
    Scene tới Windows theo slice commit `40e8152`. Chưa chạy trên Windows Godot.
  - [ ] N2332 `C07DrillSetStatsProof` — Linux GREEN ~20:3x (12 key).
    Scene tới Windows theo slice commit `38fd39d`. Chưa chạy trên Windows Godot.
  - [ ] N2333 `C07RadarDrawSelectProof` — Linux GREEN ~20:2x (10 key).
    Scene tới Windows theo slice commit `ef121c8`. Chưa chạy trên Windows Godot.
  - [ ] N2340 `C07TurretMinRangeProof` — Linux GREEN ~21:4x (10 key).
    Scene tới Windows theo slice commit `a3ed3fe`. Chưa chạy trên Windows Godot.
  - [ ] N2341 `C07DrillDrawSelectProof` — Linux GREEN ~22:0x (12 key).
    Scene tới Windows theo slice commit `8dcc205`. Chưa chạy trên Windows Godot.
  - [ ] N2342 `C07RadarDrawPlaceProof` — Linux GREEN ~22:1x (13 key).
    Scene tới Windows theo slice commit `c9735cb`. Chưa chạy trên Windows Godot.
  - [ ] N2506 `C07TurretSenseObjectProof` — Linux GREEN ~20:05 (6 key).
    Scene tới Windows theo slice commit `51258c1e`. Chưa chạy trên Windows Godot.
  - [ ] N2507 `C07TurretLogicSenseDispatchProof` — Linux GREEN ~21:47 (6 key).
    Scene tới Windows theo slice commit `39b0231b`. Chưa chạy trên Windows Godot.
  - [ ] N2508 `C07TurretLogicSenseContentProof` — Linux GREEN ~23:30 (6 key).
    Scene tới Windows theo slice commit `c1405c4e`. Chưa chạy trên Windows Godot.
  - [ ] N2509 `C07TurretLogicSenseSizeProof` — Linux GREEN ~01:35 (6 key).
    Scene tới Windows theo slice commit `7bf2630f`. Chưa chạy trên Windows Godot.
  - [ ] N2510 `C07TurretLogicSenseLAccessProof` — Linux GREEN ~03:16 (6 key).
    Scene tới Windows theo slice commit `a86bd7a6`. Chưa chạy trên Windows Godot.
  - [ ] N2511 `C07BuildingCompSenseDeadProof` — Linux GREEN ~05:18 (6 key).
    Scene tới Windows theo slice commit `dcca355e`. Chưa chạy trên Windows Godot.
  - [ ] N2512 `C07BuildingCompSenseHealthProof` — Linux GREEN ~06:1x (6 key).
    Scene tới Windows theo slice commit `d0d4bbd7`. Chưa chạy trên Windows Godot.
  - [ ] N2513 `C07BuildingCompSenseTotalItemsProof` — Linux GREEN ~07:35 (6 key).
    Scene tới Windows theo slice commit `1d726f35`. Chưa chạy trên Windows Godot.
  - [ ] N2514 `C07BuildingCompSensePowerNetInProof` — Linux GREEN ~09:19 (6 key).
    Scene tới Windows theo slice commit `05ee5b98`. Chưa chạy trên Windows Godot.
  - [ ] N2515 `C07BuildingCompSensePowerNetOutProof` — Linux GREEN ~11:02 (6 key).
    Scene tới Windows theo slice commit `7a7bd733`. Chưa chạy trên Windows Godot.
  - [ ] N2516 `C07BuildingCompSensePowerNetStoredProof` — Linux GREEN ~11:53 (6 key).
    Scene tới Windows theo slice commit `8f09495d`. Chưa chạy trên Windows Godot.
  - [ ] N2517 `C07BuildingCompSensePowerNetCapacityProof` — Linux GREEN ~12:40 (6 key).
    Scene tới Windows theo slice commit `d1cab0a5`. Chưa chạy trên Windows Godot.
  - [ ] N2518 `C07BuildingCompSenseCameraProof` — Linux GREEN ~14:15 (8 key).
    Scene tới Windows theo slice commit `16a4c589`. Chưa chạy trên Windows Godot.
  - [ ] N2519 `C07BuildingCompSenseWiringProof` — Linux GREEN ~15:00 (15 key).
    Scene tới Windows theo slice commit `f7db9a06`. Chưa chạy trên Windows Godot.
  - [ ] N2520 `C07TurretSenseFrameStampProof` — Linux GREEN ~16:51 (10 key).
    Scene tới Windows theo slice commit `653a5c2f`. Chưa chạy trên Windows Godot.
  - [ ] N2521 `C07TurretAmmoItemsStampProof` — Linux GREEN ~18:33 (8 key).
    Scene tới Windows theo slice commit `f1c3c133`. Chưa chạy trên Windows Godot.
  - [ ] N2522 `C07TurretPowerGraphLastValuesStampProof` — Linux GREEN ~19:49 (8 key).
    Scene tới Windows theo slice commit `a9cae2a9`. Chưa chạy trên Windows Godot.
  - [ ] N2523 `C07TurretControlledStampProof` — Linux GREEN ~21:46 (5 key).
    Scene tới Windows theo slice commit `80bb3601`. Chưa chạy trên Windows Godot.
  - [ ] N2524 `C07TurretShouldConsumeProof` — Linux GREEN ~23:34 (5 key).
    Scene tới Windows theo slice commit `5b4d3ed4`. Chưa chạy trên Windows Godot.
  - [ ] N2525 `C07TurretCoolingProof` — Linux GREEN ~02:19 (5 key).
    Scene tới Windows theo slice commit `c4fb3409`. Chưa chạy trên Windows Godot.
  - [ ] N2526 `C07TurretRangeProof` — Linux GREEN ~04:31 (8 key).
    Scene tới Windows theo slice commit `cf949d7a`. Chưa chạy trên Windows Godot.
  - [ ] N2527 `C07TurretStatusProof` — Linux GREEN ~06:16 (8 key).
    Scene tới Windows theo slice commit `bd0ea3c8`. Chưa chạy trên Windows Godot.
  - [ ] N2528 `C07TurretEstimateDpsProof` — Linux GREEN ~08:46 (8 key).
    Scene tới Windows theo slice commit `901a3e8a`. Chưa chạy trên Windows Godot.
  - [ ] N2529 `C07BulletTypeEstimateDpsProof` — Linux GREEN ~10:45 (8 key).
    Scene tới Windows theo slice commit `a1edad54`. Chưa chạy trên Windows Godot.
  - [ ] N2530 `C07TurretCanControlProof` — Linux GREEN ~11:10 (8 key).
    Scene tới Windows theo slice commit `611231fe`. Chưa chạy trên Windows Godot.
  - [ ] N2531 `C07TurretFogRadiusProof` — Linux GREEN ~12:51 (8 key).
    Scene tới Windows theo slice commit `34cbcc90`. Chưa chạy trên Windows Godot.
  - [ ] N2532 `C07TurretDrawrotProof` — Linux GREEN ~14:21 (8 key).
    Scene tới Windows theo slice commit `4aedbbf6`. Chưa chạy trên Windows Godot.
  - [ ] N2533 `C07UnitTypeEstimateDpsProof` — Linux GREEN ~16:07 (8 key).
    Scene tới Windows theo slice commit `33a284de`. Chưa chạy trên Windows Godot.
  - [ ] N2534 `C07WeaponDpsProof` — Linux GREEN ~17:54 (8 key).
    Scene tới Windows theo slice commit `fb8a6ab5`. Chưa chạy trên Windows Godot.
  - [ ] N2535 `C07WeaponShotsPerSecProof` — Linux GREEN ~19:30 (8 key).
    Scene tới Windows theo slice commit `7f61f2d8`. Chưa chạy trên Windows Godot.
  - [ ] N2536 `C07UnitTypeWeaponsDpsSumProof` — Linux GREEN ~21:13 (8 key).
    Scene tới Windows theo slice commit `3a6481d9`. Chưa chạy trên Windows Godot.
  - [ ] N2537 `C07WeaponDrawOutlineProof` — Linux GREEN ~22:05 (8 key).
    Scene tới Windows theo slice commit `2e49bd95`. Chưa chạy trên Windows Godot.
  - [ ] N2538 `C07WeaponDrawProof` — Linux GREEN ~01:30 (8 key).
    Scene tới Windows theo slice commit `20e10b76`. Chưa chạy trên Windows Godot.
  - [ ] N2539 `C07WeaponRangeProof` — Linux GREEN ~03:15 (4 key).
    Scene tới Windows theo slice commit `19b5a529`. Chưa chạy trên Windows Godot.
  - [ ] N2540 `C07WeaponUpdateDecayProof` — Linux GREEN ~05:15 (11 key).
    Scene tới Windows theo slice commit `27a829fe`. Chưa chạy trên Windows Godot.
  - [ ] N2541 `C07WeaponUpdateAimProof` — Linux GREEN ~07:15 (9 key).
    Scene tới Windows theo slice commit `fcd53003`. Chưa chạy trên Windows Godot.
  - [ ] N2542 `C07WeaponCooldownTimeDefaultProof` — Linux GREEN (2 key).
    Scene tới Windows theo merge commit `0bb09aef` (merge 1: remote
    N2542 heat-decay function trimmed, chỉ giữ field decl
    `cooldownTime = 20f;`; proof cũ `C07WeaponUpdateHeatProof` đã drop).
    Chưa chạy trên Windows Godot.
  - [ ] N2543 `C07WeaponSideFlipDefaultsProof` — Linux GREEN (5 key).
    Scene tới Windows theo merge commit `891d76d8` (merge 2: remote
    N2543 side-flip function trimmed, chỉ giữ comment + 4 field decl;
    proof cũ `C07WeaponUpdateSideFlipProof` đã drop). Chưa chạy trên
    Windows Godot.
  - [ ] N2544 `C07WeaponInitProof` — Linux GREEN ~11:45 (4 key).
    Scene tới Windows theo slice commit `700cdf91`. Chưa chạy trên Windows Godot.
  - [ ] N2455 `C07WaveSpawnerGetFirstSpawnProof` — Linux GREEN 2026-11-24 ~05:32 (8 key).
    Scene tới Windows theo slice commit `def371c6`. Chưa chạy trên Windows Godot.
  - [ ] N2456 `C07TeamGetProof` — Linux GREEN 2026-11-24 ~13:35 (8 key).
    Scene tới Windows theo slice commit `757172b2`. Chưa chạy trên Windows Godot.
  - [ ] N2457 `C07SpawnGroupEqualsProof` — Linux GREEN 2026-11-24 ~14:08 (10 key).
    Scene tới Windows theo slice commit `c95cff4e`. Chưa chạy trên Windows Godot.
  - [ ] N2460 `C07GameStatsProof` — Linux GREEN 2026-11-24 ~17:40 (8 key).
    Scene tới Windows theo slice commit `663d9520`. Chưa chạy trên Windows Godot.
  - [ ] N2458 `C07RulesModeProof` — Linux GREEN 2026-11-24 ~17:40 (8 key).
    Scene tới Windows theo slice commit `e4ef9814`. Chưa chạy trên Windows Godot.
  - [ ] N2464 `C07RulesUnitBuildSpeedProof` — Linux GREEN 2026-11-25 ~06:40 (8 key).
    Scene tới Windows theo slice commit `07ad40e7`. Chưa chạy trên Windows Godot.
  - [ ] N2465 `C07RulesIsBannedProof` — Linux GREEN 2026-11-25 ~11:01 (8 key).
    Scene tới Windows theo slice commit `14caa79e`. Chưa chạy trên Windows Godot.
  - [ ] N2466 `C07RulesUnitActivationDelayProof` — Linux GREEN 2026-11-25 ~13:35 (8 key).
    Scene tới Windows theo slice commit `62c64a78`. Chưa chạy trên Windows Godot.
  - [ ] N2467 `C07RulesHasEnvProof` — Linux GREEN 2026-11-25 ~17:37 (8 key).
    Scene tới Windows theo slice commit `0e16d85b`. Chưa chạy trên Windows Godot.
  - [ ] N2468 `C07RulesUnitMineSpeedProof` — Linux GREEN 2026-11-25 ~19:52 (8 key), commit 1b7101b8.
  - [ ] N2469 `C07RulesIsBannedUnitProof` — Linux GREEN 2026-11-25 ~22:51 (8 key), commit dbf973de.
    Scene tới Windows theo slice commit (chưa commit — main thread điền hash khi commit). Chưa chạy trên Windows Godot.
  - [ ] N2470 `C07RulesBlockHealthProof` — Linux GREEN 2026-11-26 ~01:16 (8 key).
    Scene tới Windows theo slice commit `d04a6ac3`. Chưa chạy trên Windows Godot.
  - [ ] N2471 `C07RulesBlockDamageProof` — Linux GREEN 2026-11-26 ~03:37 (8 key).
    Scene tới Windows theo slice commit `964d8412`. Chưa chạy trên Windows Godot.
  - [ ] N2472 `C07RulesBuildSpeedProof` — Linux GREEN 2026-11-26 ~05:51 (8 key).
    Scene tới Windows theo slice commit `59312f58`. Chưa chạy trên Windows Godot.
  - [ ] N2473 `C07ReloadTurretCanReloadProof` — Linux GREEN 2026-11-26 ~08:22 (8 key).
    Scene tới Windows theo slice commit `176795d5`. Chưa chạy trên Windows Godot.
  - [ ] N2474 `C07GameStateIsCampaignProof` — Linux GREEN 2026-11-26 ~10:57 (8 key).
    Scene tới Windows theo slice commit `6052805f`. Chưa chạy trên Windows Godot.
  - [ ] N2475 `C07BaseTurretStatusProof` — Linux GREEN 2026-11-26 ~14:16 (8 key).
    Scene tới Windows theo slice commit `20afdee8`. Chưa chạy trên Windows Godot.
  - [ ] N2476 `C07ReloadTurretBaseReloadSpeedProof` — Linux GREEN 2026-11-26 ~16:49 (8 key).
    Scene tới Windows theo slice commit `baa314ef`. Chưa chạy trên Windows Godot.
  - [ ] N2477 `C07BuildTurretBuildRotationProof` — Linux GREEN 2026-11-26 ~19:19 (8 key).
    Scene tới Windows theo slice commit `936afd4d`. Chưa chạy trên Windows Godot.
  - [ ] N2478 `C07BeamDrillGetDrillTimeProof` — Linux GREEN 2026-11-26 ~22:11 (8 key).
    Scene tới Windows theo slice commit `894c975d`. Chưa chạy trên Windows Godot.
  - [ ] N2479 `C07BaseTurretBuildRotationProof` — Linux GREEN 2026-11-27 ~00:37 (8 key).
    Scene tới Windows theo slice commit `2948887a`. Chưa chạy trên Windows Godot.
  - [ ] N2480 `C07BuildTurretCanControlProof` — Linux GREEN 2026-11-27 ~03:06 (8 key), first commit 5e056415.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2481 `C07ReloadTurretAmmoReloadMultiplierProof` — Linux GREEN 2026-11-27 ~05:37 (8 key), first commit b7c57902.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2482 `C07BuildTurretWarmupProof` — Linux GREEN 2026-11-27 ~07:53 (8 key). First commit: 97056c1d.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2483 `C07GameStateHasSectorProof` — Linux GREEN 2026-11-27 ~10:07 (8 key). First commit: be350ab4.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2484 `C07BuildTurretSenseProof` — Linux GREEN 2026-11-27 ~12:41 (8 key). First commit: f730c6a6.
    Scene tới Windows theo slice commit `f730c6a6`. Chưa chạy trên Windows Godot.
  - [ ] N2485 `C07BuildTurretSenseObjectProof` — Linux GREEN 2026-11-27 ~15:24 (8 key). First commit: 19f25787.
    Scene tới Windows theo slice commit `19f25787`. Chưa chạy trên Windows Godot.
  - [ ] N2486 `C07BaseTurretEstimateDpsProof` — Linux GREEN 2026-11-27 ~18:10 (8 key). First commit: e7591db1.
    Scene tới Windows theo slice commit `e7591db1`. Chưa chạy trên Windows Godot.
  - [ ] N2487 `C07PayloadTurretGetAmmoFractionProof` — Linux GREEN 2026-11-27 ~20:35 (8 key). First commit: 65885642.
    Scene tới Windows theo slice commit `65885642`. Chưa chạy trên Windows Godot.
  - [ ] N2488 `C07TeamColoredNameProof` — Linux GREEN 2026-11-27 ~23:33 (8 key). First commit: e0f43da5.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2489 `C07TeamCompClosestCoreProof` — Linux GREEN 2026-11-28 ~01:53 (8 key). First commit: ea7092b3.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2490 `C07TeamCompClosestEnemyCoreProof` — Linux GREEN 2026-11-28 ~04:40 (8 key). First commit: 4522eab5.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2491 `C07TeamCompCoreProof` — Linux GREEN 2026-11-28 ~11:40 (8 key). First commit: 416fa252.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2492 `C07SpawnGroupToStringProof` — Linux GREEN 2026-11-28 ~15:07 (8 key). First commit: 9aada754.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2493 `C07TeamEntryGetContentTypeProof` — Linux GREEN 2026-11-28 ~17:25 (8 key). First commit: d09b7c89.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2494 `C07TeamLocalizedProof` — Linux GREEN 2026-11-28 ~19:56 (8 key). First commit: abaacbff.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2495 `C07TeamCompInFogToProof` — Linux GREEN 2026-11-28 ~22:16 (8 key). First commit: 119e35db.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2496 `C07SpawnGroupHashCodeProof` — Linux GREEN 2026-11-29 ~00:57 (8 key). First commit: f31fbcdb.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2497 `C07TeamSetPaletteProof` — Linux GREEN 2026-11-29 ~03:30 (8 key). First commit: 185622f2.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2498 `C07SpawnGroupCopyProof` — Linux GREEN 2026-11-29 ~06:50 (8 key). First commit: 34d5f217.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2499 `C07WaveSpawnerResetProof` — Linux GREEN 2026-11-29 (8 key). First commit: 00193c25.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2500 `C07BuildTurretAfterPatchProof` — Linux GREEN 2026-11-29 (8 key). First commit: 9c024635.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2501 `C07BuildTurretSetStatsProof` — Linux GREEN 2026-11-29 (8 key). First commit: 86c0b470.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2502 `C07TeamSetPalette1ArgProof` — Linux GREEN 2026-11-29 (8 key). First commit: 56a99bca.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2503 `C07SpawnGroupWriteProof` — Linux GREEN 2026-11-29 (8 key). First commit: 1aa15970.
  - [ ] N2504 `C07SpawnGroupReadProof` — Linux GREEN 2026-11-29 (8 key). First commit: 86a275e2.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2505 `C07RulesCopyProof` — Linux GREEN 2026-11-30 (8 key). First commit: 9ec61226.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2545 `C07TeamRulesWriteProof` — Linux GREEN 2026-11-30 (8 key). First commit: 208c0668.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2546 `C07TeamRulesReadProof` — Linux GREEN 2026-11-30 (8 key). First commit: d4347aca.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2547 `C07TeamRulesGetProof` — Linux GREEN 2026-11-30 (8 key). First commit: c444f455.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2548 `C07VersionIsAtLeastProof` — Linux GREEN 2026-11-30 (8 key). First commit: 124179af.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2549 `C07VersionBuildStringProof` — Linux GREEN 2026-11-30 (8 key). First commit: 75d6afa5.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2550 `C07VersionCombinedProof` — Linux GREEN 2026-11-30 (8 key). First commit: 9cf03b30.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2551 `C08ContentLoaderGetByIdProof` — Linux GREEN 2026-11-30 (8 key). First commit: 02df1e48.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2552 `C08VersionIsAtLeastStringProof` — Linux GREEN 2026-11-30 (8 key). First commit: ff70eb83.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2553 `C08ContentLoaderTransformNameProof` — Linux GREEN 2026-11-30 (8 key). First commit: 9e9511a9.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2554 `C08ContentLoaderGetByNameProof` — Linux GREEN 2026-12-01 (8 key). First commit: fe543d45.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2555 `C08ContentLoaderByNameProof` — Linux GREEN 2026-12-01 (8 key). First commit: 541674e2.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2556 `C08WorldUnconvProof` — Linux GREEN 2026-12-01 (8 key). First commit: 951c956d.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2557 `C08WorldPackArrayProof` — Linux GREEN 2026-12-01 (8 key). First commit: 5743f5cf.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2558 `C08ContentLoaderGetByProof` — Linux GREEN 2026-12-01 (8 key). First commit: 030eaaec.
  - [ ] N2559 `C08ContentLoaderBlockIntProof` — Linux GREEN 2026-12-01 (8 key). First commit: be2b097d.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2560 `C08ContentLoaderGetNamesByProof` — Linux GREEN 2026-12-01 (8 key). First commit: 9824fba2.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2561 `C08SaveFileReaderMapFallbackProof` — Linux GREEN 2026-12-01 (8 key). First commit: 333c68c8.
    Scene tới Windows theo slice commit ``. Chưa chạy trên Windows Godot.
  - [ ] N2562 `C08ContentLoaderLiquidIntProof` — Linux GREEN 2026-12-01 (8 key). First commit: 86ed3d48.
  - [ ] N2563 `C08ContentLoaderUnitIntProof` — Linux GREEN 2026-12-01 (8 key). First commit: 4236893e.
  - [ ] N2564 `C08ContentLoaderItemStringProof` — Linux GREEN 2026-12-02 (8 key). First commit: 543edcd8.
  - [ ] N2565 `C08WorldWidthProof` — Linux GREEN 2026-12-02 (8 key). First commit: 31de3bed.
  - [ ] N2566 `C08ContentLoaderBlocksProof` — Linux GREEN 2026-12-02 (8 key). First commit: ff55aeb3.
  - [ ] N2567 `C08ContentLoaderStatusEffectProof` — Linux GREEN 2026-12-02 (8 key). First commit: fdb56bde.
  - [ ] N2568 `C08ContentLoaderUnitStanceIntProof` — Linux GREEN 2026-12-02 (8 key). First commit: 9053f338.
  - [ ] N2569 `C08ContentLoaderStatusEffectsProof` — Linux GREEN 2026-12-02 (8 key). First commit: 6e344037.
  - [ ] N2570 `C08ContentLoaderSectorProof` — Linux GREEN 2026-12-02 (8 key). First commit: cae7eb80.
  - [ ] N2571 `C08ContentLoaderUnitCommandIntProof` — Linux GREEN 2026-12-02 (8 key). First commit: e0b8a243.
  - [ ] N2572 `C08ContentLoaderSectorsProof` — Linux GREEN 2026-12-02 (8 key). First commit: 93df4e47.
  - [ ] N2573 `C08ContentLoaderPlanetProof` — Linux GREEN 2026-12-03 (8 key). First commit: 085a00ad.
  - [ ] N2574 `C08WorldUnitWidthProof` — Linux GREEN 2026-12-03 (8 key). First commit: 698e1470.
  - [ ] N2575 `C08ContentLoaderUnitsProof` — Linux GREEN 2026-12-03 (8 key). First commit: 2ee84ec3.
  - [ ] N2576 `C08ContentLoaderPlanetsProof` — Linux GREEN 2026-12-03 (8 key). First commit: `17fbd1a9`.
  - [ ] N2577 `C08ContentLoaderWeatherProof` — Linux GREEN 2026-12-03 (8 key). First commit: `17fbd1a9`.
  - [ ] N2578 `C08WorldHeightProof` — Linux GREEN 2026-12-04 (8 key). First commit: `341e5fb4`.
  - [ ] N2579 `C08WorldUnitHeightProof` — Linux GREEN 2026-12-04 (8 key). First commit: `94802500`.
  - [ ] N2580 `C08WorldIsGeneratingProof` — Linux GREEN 2026-12-04 (8 key). First commit: `9ebae88f`.
  - [ ] N2581 `C08ItemGetContentTypeProof` + `C08LiquidGetContentTypeProof` + `C08StatusEffectGetContentTypeProof` + `C08UnitTypeGetContentTypeProof` + `C08WeatherGetContentTypeProof` — Linux GREEN 2026-12-04 (8 key each). First commit: 2e3e154c.
  - [ ] N2582 `C08SectorPresetGetContentTypeProof` + `C08ErrorContentGetContentTypeProof` + `C08PlanetGetContentTypeProof` — Linux GREEN 2026-12-04 (8 key each). First commit: f00f27bf.
  - [ ] N2583 `C08ItemIsHiddenProof` + `C08LiquidIsHiddenProof` + `C08StatusEffectIsHiddenProof` + `C08UnitTypeIsHiddenProof` + `C08WeatherIsHiddenProof` + `C08SectorPresetIsHiddenProof` + `C08PlanetIsHiddenProof` — Linux GREEN 2026-12-04 (8 key each). First commit: 24121785.
  - [ ] N2584 `C08ItemToStringProof` + `C08LiquidToStringProof` + `C08StatusEffectToStringProof` — Linux GREEN 2026-12-05 (8 key each). First commit: f170de34.
  - [ ] N2585 `C08ItemStackCopyProof` + `C08ItemStackEqualsProof` + `C08LiquidStackCopyProof` + `C08LiquidStackEqualsProof` — Linux GREEN 2026-12-05 (8 key each). First commit: bb4bbdc0.
  - [ ] N2586 `C08PlanetHasGridProof` + `C08PlanetIsLandableProof` + `C08PlanetVisibleProof` — Linux GREEN 2026-12-05 (8 key each). First commit: 718de544
  - [ ] N2587 `C08LiquidCanExtinguishProof` + `C08LiquidBarColorProof` — Linux GREEN 2026-12-05 (8 key each). First commit: d61b4ded
 - [ ] N2588 `C08MapsGetShuffleModeProof` — Linux GREEN 2026-12-05 (8 key). First commit: f7f3b3f5.
 - [ ] N2589 `C08MapNameProof` + `C08MapAuthorProof` + `C08MapDescriptionProof` + `C08MapTagProof` + `C08MapHasTagProof` — Linux GREEN 2026-12-05 (8 key each). First commit: 71c2133e.
 - [ ] N2590 `C08MapGetSteamIDProof` + `C08MapSteamTitleProof` + `C08MapSteamDescriptionProof` + `C08MapSteamTagProof` — Linux GREEN 2026-12-05 (8 key each). First commit: ade78bdb.
 - [ ] N2591 `C08GenerateFilterIsBufferedProof` + `C08BlendFilterIsBufferedProof` + `C08DistortFilterIsBufferedProof` + `C08MedianFilterIsBufferedProof` + `C08OreMedianFilterIsBufferedProof` — Linux GREEN 2026-12-05 (8 key each). First commit: 498fbe02.
 - [ ] N2592 `C08GenerateFilterIsPostProof` + `C08CoreSpawnFilterIsPostProof` + `C08EnemySpawnFilterIsPostProof` + `C08LogicFilterIsPostProof` + `C08RandomItemFilterIsPostProof` + `C08SpawnPathFilterIsPostProof` — Linux GREEN 2026-12-06 (8 key each). First commit: 9fc49456.
 - [ ] N2593 `C08PlanetGeneratorAllowAcceleratorLandingProof` + `C08PlanetGeneratorGetSizeSclProof` + `C08PlanetGeneratorGetSectorSizeProof` — Linux GREEN 2026-12-06 (8 key each). First commit: 96efb34d.
 - [ ] N2594 `C08AsteroidGeneratorGetSectorSizeProof` + `C08ErekirPlanetGeneratorGetSizeSclProof` + `C08SerpuloPlanetGeneratorIsEmissiveProof` + `C08TantrosPlanetGeneratorGetHeightProof` + `C08TantrosPlanetGeneratorGetSizeSclProof` — Linux GREEN 2026-12-06 (8 key each). First commit: 8dad15f9.
 - [ ] N2595 `C08MapPreviewFileProof` + `C08MapCacheFileProof` + `C08MapToStringProof` — Linux GREEN 2026-12-06 (8 key each). First commit: 16ced83d.
 - [ ] N2596 `C08ContentLoaderBulletsProof` + `C08ContentLoaderWeathersProof` + `C08ContentLoaderUnitStancesProof` + `C08ContentLoaderUnitCommandsProof` — Linux GREEN 2026-12-06 (8 key each). First commit: 9c362b5f.
 - [ ] N2597 `C08ContentLoaderBlockStringProof` + `C08ContentLoaderUnitStringProof` + `C08ContentLoaderUnitStanceStringProof` + `C08ContentLoaderUnitCommandStringProof` — Linux GREEN 2026-12-06 (8 key each). First commit: 880f7391.
 - [ ] N2598 `C08ContentHasErroredProof` + `C08ContentIsVanillaProof` + `C08ContentIsModdedProof` — Linux GREEN 2026-12-06 (8 key each). First commit: ff55eb21.
 - [ ] N2599 `C08CategoryPrevProof` + `C08CategoryNextProof` + `C08StatusEffectShowUnlockProof` + `C08UnlockableContentShowUnlockProof` — Linux GREEN 2026-12-06 (8 key each). First commit: eea722c1.
- [ ] N2600 `C08PerfCounterRawValueMsProof` + `C08PerfCounterRawValueNsProof` + `C08WorldIsInvalidMapProof` — Linux GREEN 2026-12-07 (8 key each). First commit: b843032b.
- [ ] N2601 `C08ItemStackToStringProof` + `C08LiquidStackToStringProof` + `C08PayloadStackToStringProof` — Linux GREEN 2026-12-07 (8 key each). First commit: 5b86b30e.
- [ ] N2602 `C08PacketAllowProof` + `C08PacketGetPriorityProof` + `C08StreamableGetPriorityProof` + `C08StreamableAllowProof` + `C08StreamableIncrementalProof` — Linux GREEN 2026-12-07 (8 key each). First commit: 7aa77c32.
- [ ] N2603 `C08ContentCompareToProof` + `C08ItemStackCompareToProof` + `C08LiquidStackCompareToProof` + `C08PayloadStackCompareToProof` — Linux GREEN 2026-12-07 (8 key each). First commit: cd07f486.
- [ ] N2604 `C08SectorAllowLaunchSchematicsProof` + `C08SectorAllowLaunchLoadoutProof` + `C08SectorHasSaveProof` — Linux GREEN 2026-12-07 (8 key each). First commit: c9167127.
- [ ] N2605 `C08UnlockableContentIsBannedProof` + `C08UnlockableContentIsOnPlanetProof` + `C08UnlockableContentIsHiddenProof` + `C08UnlockableContentLogicVisibleProof` — Linux GREEN 2026-12-07 (8 key each). First commit: 09fe0c35.
- [ ] N2606 `C08SaveIOGetSaveWriterProof` + `C08SaveIOGetSaveWriterIntProof` + `C08SaveIOFileForProof` + `C08SaveIOBackupFileForProof` + `C08SaveIOGetVersionProof` — Linux GREEN 2026-12-07 (8 key each). First commit: e2b0e46a.
- [ ] N2607 `C08ContentLoaderGetLastAddedProof` + `C08ContentLoaderGetContentMapProof` + `C08ContentLoaderBulletIntProof` + `C08ContentToStringProof` + `C08UnlockableContentDisplayDescriptionProof` — Linux GREEN 2026-12-07 (8 key each). First commit: 5462a5d8.
- [ ] N2608 `C08PlanetGetStartSectorProof` + `C08PlanetGetLightNormalProof` + `C08SectorGetLightProof` + `C08SectorGetSizeProof` + `C08SectorToStringProof` + `C08SectorRectProjectProof` + `C08UnitTypeNeedsBodyOutlineProof` + `C08UnitTypeShieldColorProof` — Linux GREEN 2026-12-07 (8 key each). First commit: 84a8b09d.
- [ ] N2609 `C08PayloadSeqIsEmptyProof` + `C08PayloadSeqAnyProof` + `C08PayloadSeqGetProof` + `C08PayloadSeqContainsProof` + `C08PayloadSeqContainsBlockProof` + `C08PayloadSeqContainsStackProof` + `C08ItemSeqHasProof` + `C08ItemSeqHasAmountProof` + `C08ItemSeqGetProof` — Linux GREEN 2026-12-07 (8 key each). First commit: c7d60377.
- [ ] N2610 `C08GameServiceEnabledProof` + `C08ControlIsHighScoreProof` + `C08ScriptsHasErroredProof` — Linux GREEN 2026-12-07 (8 key each). First commit: add26444.
- [ ] N2611 `C08TypeIOReadVec2Vec2Proof` + `C08TypeIOReadVec2Proof` + `C08TypeIOReadItemsItemStackProof` + `C08TypeIOReadItemsProof` + `C08TypeIOReadTeamProof` + `C08TypeIOReadActionProof` + `C08TypeIOReadUnitTypeProof` + `C08TypeIOReadEffectProof` + `C08TypeIOReadColorProof` + `C08TypeIOReadColorColorProof` + `C08TypeIOReadBulletTypeProof` + `C08TypeIOReadSoundProof` + `C08TypeIOReadTraceInfoProof` — Linux GREEN 2026-12-08 (8 key each). First commit: cdf9a066.
- [ ] N2612 `C08RendererIsCutsceneProof` + `C08RendererLandScaleProof` + `C08RendererGetDisplayScaleProof` + `C08RendererGetScaleProof` + `C08RendererIsLaunchingProof` + `C08RendererGetLandTimeProof` + `C08NetClientIsConnectingProof` + `C08NetClientGetPingProof` + `C08NetClientIsEntityUsedProof` + `C08NetServerVotesRequiredProof` + `C08NetServerAssignTeamProof` + `C08NetServerAssignTeamIterableProof` + `C08NetServerInvalidProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 7b76f33f.
- [ ] N2613 `C08GenerateFilterSimpleNameProof` + `C08GenerateFilterNameProof` + `C08WorldFilterContextProof` + `C08WorldMakeSectorContextProof` + `C08TechTreeContextProof` + `C08UnlockableContentGetLogicIdProof` + `C08PlanetGetSectorProof` + `C08UIGetIconProof` + `C08UIGetIconStringProof` + `C08MirrorFilterLeftProof` + `C08MapGetHightScoreProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 4d969e75.
- [ ] N2614 `C08NetGetPacketClassIdProof` + `C08NetNewPacketProof` + `C08NetActiveProof` + `C08NetIsServerProof` + `C08DataManagerHasAssetPathProof` + `C08DataManagerHasAssetNameProof` + `C08DataManagerHasAssetNameOrPathProof` + `C08AdministrationGetWhitelistedProof` — Linux GREEN 2026-12-08 (8 key each). First commit: c3e6853b.
- [ ] N2615 `C08ModsGetModStringsProof` + `C08LoadedModIsSupportedProof` + `C08LoadedModIsOutdatedProof` + `C08ModMetaShortDescriptionProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 35090535.
- [ ] N2616 `C08AdministrationIsDosBlacklistedProof` + `C08AdministrationGetKickTimeProof` + `C08AdministrationGetSubnetBansProof` + `C08AdministrationIsSubnetBannedProof` + `C08AdministrationGetPlayerLimitProof` + `C08AdministrationIsStrictProof` + `C08AdministrationAllowsCustomClientsProof` + `C08AdministrationGetBannedIPsProof` + `C08AdministrationIsWhitelistEnabledProof` + `C08AdministrationIsWhitelistedProof` + `C08AdministrationIsIPBannedProof` + `C08AdministrationIsIDBannedProof` + `C08AdministrationIsNameBannedProof` + `C08AdministrationIsAdminProof` + `C08AdministrationGetInfoOptionalProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 0d7a7005.
- [ ] N2617 `C08AdministrationConfigIsNumProof` + `C08AdministrationConfigIsBoolProof` + `C08AdministrationConfigIsStringProof` + `C08AdministrationConfigGetProof` + `C08AdministrationConfigBoolProof` + `C08AdministrationConfigNumProof` + `C08AdministrationConfigStringProof` + `C08AdministrationConfigIsDefaultProof` + `C08StreamBuilderProgressProof` + `C08StreamBuilderIsDoneProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 5d70adc9.
- [ ] N2618 `C08ModsMainLoaderProof` + `C08ModsGetModProof` + `C08ModsHasScriptsProof` + `C08ModsRequiresReloadProof` + `C08ModsSkipModLoadingProof` + `C08ModsLocateModProof` + `C08ModsHasContentErrorsProof` + `C08ModsListProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 4cd4b4f9.
- [ ] N2619 `C08DataManagerGetAllAssetsProof` + `C08DataManagerHasExternalAssetsProof` + `C08DataManagerGetAllExternalAssetsProof` + `C08DataManagerIsPatchedProof` + `C08DataManagerGetAssetsProof` + `C08DataManagerGetImagesProof` + `C08DataManagerGetPatchesProof` + `C08DataManagerGetMusicProof` + `C08DataManagerGetSoundsProof` + `C08DataManagerGetBundlesProof` + `C08DataManagerGetContentProof` — Linux GREEN 2026-12-08 (8 key each). First commit: ecb3cca2.
- [ ] N2620 `C08LoadedModIsJavaProof` + `C08LoadedModGetRepoProof` + `C08LoadedModEnabledProof` + `C08LoadedModShouldBeEnabledProof` + `C08LoadedModHasUnmetDependenciesProof` + `C08LoadedModHasContentErrorsProof` + `C08LoadedModIsBlacklistedProof` + `C08LoadedModGetMinMajorProof` + `C08LoadedModGetSteamIDProof` + `C08LoadedModSteamTitleProof` + `C08LoadedModSteamDescriptionProof` + `C08LoadedModSteamTagProof` + `C08LoadedModCreateSteamFolderProof` + `C08LoadedModCreateSteamPreviewProof` + `C08ModMetaIsBlacklistedProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 79030573.
- [ ] N2621 `C08BundleAssetGetTypeProof` + `C08ContentAssetGetTypeProof` + `C08ImageAssetGetTypeProof` + `C08MusicAssetGetTypeProof` + `C08PatchAssetGetTypeProof` + `C08SoundAssetGetTypeProof` + `C08DataAssetGetFullPathProof` + `C08DataAssetIsAlwaysEmbeddedProof` + `C08DataAssetToStringProof` + `C08DataAssetCompareToProof` — Linux GREEN 2026-12-08 (8 key each). First commit: fc20f8cd.
- [ ] N2622 `C08TypeIOReadCommandProof` + `C08TypeIOReadStanceProof` + `C08TypeIOReadBlockProof` + `C08TypeIOValidClientPlanConfigProof` + `C08TypeIOReadKickProof` + `C08TypeIOReadMarkerControlProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 1d3e5523.
- [ ] N2623 `C08ItemSeqCopyProof` + `C08ItemSeqToSeqProof` + `C08ItemSeqToArrayProof` + `C08ItemSeqHasSeqProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 2f50207d.
- [ ] N2624 `C08ItemStackSetProof` + `C08ItemStackMultProof` + `C08ItemStackWithProof` + `C08ItemStackListProof` + `C08ItemStackCopyArrayProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 53069c04.
- [ ] N2625 `C08LiquidStackSetProof` + `C08LiquidStackMultProof` + `C08LiquidStackWithProof` + `C08LiquidStackListProof` + `C08PayloadStackWithProof` + `C08PayloadStackListProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 1392895e.
- [ ] N2626 `C08MapPlainNameProof` + `C08MapPlainAuthorProof` + `C08MapPlainDescriptionProof` + `C08PlayerInfoPlainLastNameProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 426cb2fc.
- [ ] N2627 `C08SectorNameProof` + `C08PlanetGetLastSectorProof` + `C08WorldGetQuadBoundsProof` + `C08PayloadSeqContainsSeqProof` + `C08ModMetaGetMinMajorProof` + `C08ModListingToStringProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 71ed8c50.
- [ ] N2628 `C08SaveFileReaderCustomChunkShouldWriteProof` + `C08SaveFileReaderCustomChunkWriteNetProof` + `C08GameServiceIsAchievedProof` + `C08GameServiceGetStatProof` + `C08GameServiceCampaignProof` + `C08SStatGetProof` + `C08FileTreeGetProof` + `C08FileTreeResolveProof` + `C08UIGetDependenciesProof` + `C08UIHasAnnouncementProof` + `C08TechNodeLocalizedNameProof` + `C08WorldContextGetSectorProof` + `C08WorldContextIsGeneratingProof` — Linux GREEN 2026-12-08 (8 key each). First commit: 2ac5ecb4.
- [ ] N2629 `C08LiquidWillBoilProof` + `C08MapLocalesContainsPropertyProof` + `C08StatusEffectReactsWithProof` + `C08PlanetGeneratorAllowLandingProof` + `C08SerpuloPlanetGeneratorAllowLandingProof` + `C08MapsShuffleModeNextProof` + `C08MapPreviewLoaderGetDependenciesProof` — Linux GREEN 2026-12-08 (8 key each). First commit: b59fee8c.
- [ ] N2630 `C08KickReasonToStringProof` + `C08KickReasonExtraTextProof` + `C08NetConnectionIsConnectedProof` + `C08AdministrationDebugProof` + `C08ArcConnectionIsConnectedProof` + `C08BeControlActiveProof` + `C08BeControlIsUpdateAvailableProof` + `C08ServerGroupHiddenProof` + `C08ServerGroupFavoriteProof` + `C08ServerGroupKeyProof` — Linux GREEN 2026-12-08 (8 key each). First commit: ab45946a.
- [ ] N2631 `C08DataAssetCacheHasProof` + `C08DataPatcherIsPatchedProof` + `C08DataPatcherGetAddedContentProof` + `C08ModGetConfigFolderProof` + `C08ModGetConfigProof` + `C08ModsGetConfigProof` + `C08ScriptsGetClassProof` + `C08ScriptsNewFloatsProof` + `C08ContentAssetGetDataProof` + `C08PatchAssetGetDataProof` + `C08DataAssetTypeCreateProof` + `C08DataAssetTypeLocalizedProof` + `C08ImageAssetIsGeneratedProof` — Linux GREEN 2026-12-09 (8 key each). First commit: a5133d02.
- [ ] N2632 `C08SavesSaveSlotIndexProof` + `C08SavesSaveSlotPreviewFileProof` + `C08SavesSaveSlotLoadPreviewFileProof` + `C08SavesSaveSlotIsHiddenProof` + `C08SavesSaveSlotGetPlayTimeProof` + `C08SavesSaveSlotGetTimestampProof` + `C08SavesSaveSlotGetDateProof` + `C08SavesSaveSlotGetMapProof` + `C08SavesSaveSlotGetNameProof` + `C08SavesSaveSlotGetModsProof` + `C08SavesSaveSlotGetSectorProof` + `C08SavesSaveSlotIsSectorProof` + `C08SavesSaveSlotModeProof` + `C08SavesSaveSlotGetBuildProof` + `C08SavesSaveSlotGetWaveProof` — Linux GREEN 2026-12-09 (8 key each). First commit: c74f5903.
- [ ] N2633 `C08SavesGetLastSectorProof` + `C08SavesGetCurrentProof` + `C08SavesGetTotalPlaytimeProof` + `C08SavesIsSavingProof` + `C08SavesGetSectorFileProof` + `C08SavesGetSaveSlotsProof` + `C08SavesSaveSlotIsAutosaveProof` + `C08SavesSaveSlotIsBeingPlayedProof` + `C08SavesSaveSlotHasExternalAssetsProof` + `C08UniverseTurnProof` + `C08UniverseSecondsModProof` + `C08UniverseSecondsfProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 4bb1d11b.
- [ ] N2634 `C08DifficultyLocalizedProof` + `C08DifficultyPercentStatProof` + `C08DifficultyPercentStatNegProof` + `C08GamemodeValidProof` + `C08GamemodeDescriptionProof` + `C08GamemodeToStringProof` + `C08MapMarkersGetProof` + `C08MapMarkersHasProof` + `C08MapMarkersSizeProof` + `C08MapObjectivesGetProof` + `C08MapObjectivesAnyProof` + `C08AttackIndicatorsListProof` + `C08SectorInfoGetExportProof` + `C08SectorInfoGetImportRateProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 1cbfc682.
- [ ] N2635 `C08ObjectivesResearchCompleteProof` + `C08ObjectivesResearchDisplayProof` + `C08ObjectivesResearchToStringProof` + `C08ObjectivesProduceCompleteProof` + `C08ObjectivesProduceDisplayProof` + `C08ObjectivesProduceToStringProof` + `C08ObjectivesSectorCompleteCompleteProof` + `C08ObjectivesSectorCompleteDisplayProof` + `C08ObjectivesSectorCompleteToStringProof` + `C08ObjectivesOnSectorCompleteProof` + `C08ObjectivesOnSectorDisplayProof` + `C08ObjectivesOnSectorToStringProof` + `C08ObjectivesOnPlanetCompleteProof` + `C08ObjectivesOnPlanetDisplayProof` + `C08ObjectivesOnPlanetToStringProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 60cfbd66.
 - [ ] N2636 `C08MapObjectiveIsCompletedProof` + `C08MapObjectiveQualifiedProof` + `C08MapObjectiveTextProof` + `C08MapObjectiveDetailsProof` + `C08MapObjectiveTypeNameProof` + `C08ResearchObjectiveToStringProof` + `C08ProduceObjectiveToStringProof` + `C08ItemObjectiveToStringProof` + `C08CoreItemObjectiveToStringProof` + `C08BuildCountObjectiveToStringProof` + `C08UnitCountObjectiveToStringProof` + `C08DestroyUnitsObjectiveToStringProof` + `C08TimerObjectiveToStringProof` + `C08DestroyBlockObjectiveToStringProof` + `C08DestroyBlocksObjectiveToStringProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 6753b397.
 - [ ] N2637 `C08ResearchObjectiveUpdateProof` + `C08ProduceObjectiveUpdateProof` + `C08ItemObjectiveUpdateProof` + `C08CoreItemObjectiveUpdateProof` + `C08BuildCountObjectiveUpdateProof` + `C08UnitCountObjectiveUpdateProof` + `C08DestroyUnitsObjectiveUpdateProof` + `C08DestroyBlockObjectiveUpdateProof` + `C08DestroyBlocksObjectiveUpdateProof` + `C08CommandModeObjectiveUpdateProof` + `C08CommandModeObjectiveToStringProof` + `C08FlagObjectiveUpdateProof` + `C08FlagObjectiveToStringProof` + `C08DestroyCoreObjectiveUpdateProof` + `C08DestroyCoreObjectiveToStringProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 0a48ff72.
 - [ ] N2638 `C08ResearchObjectiveTextProof` + `C08ProduceObjectiveTextProof` + `C08ItemObjectiveTextProof` + `C08CoreItemObjectiveTextProof` + `C08BuildCountObjectiveTextProof` + `C08UnitCountObjectiveTextProof` + `C08DestroyUnitsObjectiveTextProof` + `C08DestroyBlockObjectiveTextProof` + `C08DestroyBlocksObjectiveTextProof` + `C08CommandModeObjectiveTextProof` + `C08FlagObjectiveTextProof` + `C08DestroyCoreObjectiveTextProof` — Linux GREEN 2026-12-09 (8 key each). First commit: dc7f04ac.
 - [ ] N2639 `C08SchematicNameProof` + `C08SchematicDescriptionProof` + `C08SchematicSteamTagProof` + `C08SchematicCompareToProof` + `C08SchematicsAllProof` + `C08SchematicsHasPreviewProof` + `C08SchematicsGetLoadoutsProof` + `C08SchematicsGetLoadoutsAllProof` + `C08SchematicsGetDefaultLoadoutProof` + `C08SchematicsIsDefaultLoadoutProof` + `C08SchematicsGetMaxLaunchSizeProof` — Linux GREEN 2026-12-09 (8 key each). First commit: b1b22546.
 - [ ] N2640 `C08SectorInfoSectorDataMatchesProof` + `C08SectorInfoHasExportProof` + `C08SectorInfoGetImportRatesProof` + `C08ContentAssetGetFullPathProof` + `C08SchematicStileCopyProof` + `C08SectorInfoExportStatToStringProof` + `C08PatchAssetToStringProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 147de9d3.
 - [ ] N2641 `C08UIFormatIconsProof` + `C08UIFormatTimeProof` + `C08UIFormatAmountProof` + `C08UIRoundAmountProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 2d7deced.
 - [ ] N2642 `C08BlendFilterOptionsProof` + `C08ClearFilterOptionsProof` + `C08DistortFilterOptionsProof` + `C08EnemySpawnFilterOptionsProof` + `C08MedianFilterOptionsProof` + `C08MirrorFilterOptionsProof` + `C08NoiseFilterOptionsProof` — Linux GREEN 2026-12-09 (8 key each). First commit: bf9e3997.
 - [ ] N2643 `C08OreFilterOptionsProof` + `C08OreMedianFilterOptionsProof` + `C08RandomItemFilterOptionsProof` + `C08RiverNoiseFilterOptionsProof` + `C08ScatterFilterOptionsProof` + `C08SpawnPathFilterOptionsProof` + `C08TerrainFilterOptionsProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 996aa97f.
 - [ ] N2644 `C08BuildingBoxToStringProof` + `C08UnitBoxToStringProof` + `C08FieldDataToStringProof` + `C08LoadedModToStringProof` + `C08ModMetaToStringProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 08cf1533.
 - [ ] N2645 `C08GenerateInputTileProof` + `C08SectorDamageCostProof` + `C08SerpuloPlanetGeneratorAllowNumberedLaunchProof` + `C08ItemGetAllOresProof` + `C08ContentAssetHashDataProof` + `C08LiquidGetAnimationFrameProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 6cd27b98.
 - [ ] N2646 `C08SchematicPowerConsumptionProof` + `C08SchematicHasCoreProof` + `C08DifficultyInfoProof` — Linux GREEN 2026-12-09 (8 key each). First commit: a8168924.
 - [ ] N2647 `C08SectorInfoExportRatesProof` + `C08SectorInfoAnyExportsProof` + `C08SectorInfoImportStatsProof` + `C08DestroyBlocksObjectiveProgressProof` + `C08TimerObjectiveTextProof` — Linux GREEN 2026-12-09 (8 key each). First commit: ac96eb9a.
- [ ] N2648 `C08PlanetsMakeAsteroidProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 45f95f42.
- [ ] N2649 `C08ContentParserParserProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 09a0490b.
- [ ] N2650 `C08TypeIOReadContentProof` + `C08TypeIOReadLiquidProof` + `C08TypeIOReadItemProof` + `C08TypeIOReadWeatherProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 23cca4fb.
- [ ] N2651 `C08ItemIsOnPlanetProof` + `C08MapLocalesCurrentLocaleProof` + `C08MapsShuffleModeValidProof` + `C08MapExtraTagsProof` + `C08MapsByNameProof` + `C08ModsGetPageProof` + `C08ScriptsGetErrorProof` + `C08DataPatcherCheckFieldProof` + `C08DataAssetCacheGetProof` + `C08NetGetPacketIdProof` + `C08DataAssetIsCachedProof` + `C08SteamAdminIsAdminProof` + `C08SteamAdminIsBannedProof` — Linux GREEN 2026-12-09 (8 key each). First commit: b99f4244.
- [ ] N2652 `C08TypeIOReadStringProof` + `C08TypeIOReadStringByteBufferProof` + `C08TypeIOReadBytesProof` + `C08TypeIOReadIntsProof` + `C08TypeIOReadShortsProof` + `C08TypeIOReadStringArrayProof` — Linux GREEN 2026-12-09 (8 key each). First commit: a1297ddd.
- [ ] N2653 `C08TypeIOReadStringsProof` + `C08TypeIOReadIntSeqProof` + `C08TypeIOReadVecNullableProof` + `C08TypeIOReadStatusProof` + `C08TypeIOReadItemStacksProof` + `C08TypeIOReadLiquidStacksProof` — Linux GREEN 2026-12-09 (8 key each). First commit: c74d0c9e.
- [ ] N2654 `C08TypeIOReadMountsArrayProof` + `C08TypeIOReadMountsProof` + `C08TypeIOReadAbilitiesArrayProof` + `C08TypeIOReadAbilitiesProof` + `C08TypeIOReadClientPlansProof` + `C08TypeIOReadClientPlanConfigProof` — Linux GREEN 2026-12-09 (8 key each). First commit: 2570f727.
- [ ] N2655 `C08TypeIOReadStringDataProof` + `C08TypeIOGetMaxPlansProof` + `C08MapIOColorForProof` + `C08NetworkIOReadStringProof` — Linux GREEN 2026-12-09 (8 key each). First commit: e289cbb5.
- [ ] N2656 `C08MapLocalesCopyProof` + `C08MapLocalesGetPropertyProof` + `C08MapLocalesGetPropertyLocaleProof` + `C08MapLocalesGetFormattedProof` + `C08MapCompareToProof` + `C08SectorDisplayThreatProof` — Linux GREEN 2026-12-10 (8 key each). First commit: f3e5d1c0.
- [ ] N2657 `C08SectorIconCharProof` + `C08PlanetAddParentOffsetProof` + `C08PlanetGetWorldPositionProof` + `C08PlanetIntersectProof` + `C08PlanetGeneratorGetLockedTextProof` + `C08SerpuloPlanetGeneratorGetLockedTextProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 08884ce8.
- [ ] N2658 `C08ObjectiveMarkerFetchTextProof` + `C08ObjectiveMarkerTypeNameProof` + `C08MapObjectiveDependencyFinishedProof` + `C08SchematicFindCoreProof` + `C08SchematicRequirementsProof` + `C08SchematicsMapConfigProof` — Linux GREEN 2026-12-10 (8 key each). First commit: d4669430.
- [ ] N2659 `C08SchematicsToPlansProof` + `C08SchematicsToPlansCheckHiddenProof` + `C08ModMetaCleanupProof` + `C08DataPatcherCopyArrayProof` + `C08ModsGetIncompatibilityProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 3b281414.
- [ ] N2660 `C08AdministrationGetAdminsProof` + `C08AdministrationGetBannedProof` + `C08AdministrationFindByNameProof` + `C08AdministrationSearchNamesProof` + `C08AdministrationFindByIPsProof` + `C08AdministrationFindByIPProof` — Linux GREEN 2026-12-10 (8 key each). First commit: b1f83725.
- [ ] N2661 `C08CrashHandlerGetModCauseProof` + `C08CrashHandlerGetMatchesProof` + `C08UnitTypeGetBuildTimeProof` + `C08UnitTypeGetFirstRequirementsProof` + `C08UnitTypeResearchRequirementsProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 63673100
- [ ] N2662 `C08UnitTypeGetTotalRequirementsProof` + `C08UnitTypeGetRequirementsProof` — Linux GREEN 2026-12-10 (8 key each). First commit: da11e666
- [ ] N2663 `C08SectorMakeRectProof` — Linux GREEN 2026-12-10 (8 key). First commit: 8c11bfa6
- [ ] N2664 `C08DataAssetCacheGetArrayProof` + `C08DataAssetCacheEncodeHashProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 7565a7a1
- [ ] N2665 `C08ModsResolveDependenciesProof` + `C08ModsResolveProof` — Linux GREEN 2026-12-10 (8 key each). First commit: af99eb4b
- [ ] N2666 `C08DataPatcherResolveProof` — Linux GREEN 2026-12-10 (8 key). First commit: 4bebc26b
- [ ] N2667 `C08BlendFilterIconProof` + `C08ClearFilterIconProof` + `C08CoreSpawnFilterIconProof` + `C08DistortFilterIconProof` + `C08EnemySpawnFilterIconProof` + `C08GenerateFilterIconProof` + `C08LogicFilterIconProof` + `C08MedianFilterIconProof` + `C08MirrorFilterIconProof` + `C08NoiseFilterIconProof` — Linux GREEN 2026-12-10 (8 key each). First commit: fbb6127c
- [ ] N2668 `C08OreFilterIconProof` + `C08OreMedianFilterIconProof` + `C08RiverNoiseFilterIconProof` + `C08ScatterFilterIconProof` + `C08SpawnPathFilterIconProof` + `C08TerrainFilterIconProof` + `C08UnlockableContentEmojiProof` + `C08UnlockableContentEmojiCharProof` + `C08UnlockableContentHasEmojiProof` + `C08MapsCustomMapsProof` + `C08MapsDefaultMapsProof` + `C08MapsModdedMapsProof` + `C08UnitEngineCopyProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 19bbad59
- [ ] N2669 `C08NetServerCheckColorProof` + `C08NetServerFixNameProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 91ebef68
- [ ] N2670 `C08ClearFilterApplyProof` + `C08BlendFilterApplyProof` + `C08MedianFilterApplyProof` + `C08OreMedianFilterApplyProof` + `C08MirrorFilterApplyProof` — Linux GREEN 2026-12-10 (8 key each). First commit: da253dd2
- [ ] N2671 `C08MapsAllProof` + `C08CoreSpawnFilterOptionsProof` + `C08DataAssetGetCacheFileProof` + `C08DataAssetGetCacheFileNoNullProof` + `C08ModsLoadRunCompareToProof` + `C08NetGetConnectionsProof` + `C08NetGetConnectFilterProof` + `C08RendererMinScaleProof` + `C08RendererMaxScaleProof` — Linux GREEN 2026-12-10 (8 key each). First commit: cda731b7
- [ ] N2672 `C08SectorIsAttackedProof` + `C08SectorHasBaseProof` + `C08SectorIsFrozenProof` + `C08SectorIsBeingPlayedProof` + `C08SectorIsCapturedProof` — Linux GREEN 2026-12-10 (8 key each). First commit: c0a4e6e6
- [ ] N2673 `C08SectorUnlockedProof` + `C08SectorIsShieldedProof` + `C08SectorHasEnemyBaseProof` + `C08SectorLockedProof` + `C08SectorItemsProof` — Linux GREEN 2026-12-10 (8 key each). First commit: dd352119
- [ ] N2674 `C08ItemSenseProof` + `C08LiquidSenseProof` + `C08UnitTypeSenseProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 9a1b7fd8
- [ ] N2675 `C08PlanetUpdateTotalRadiusProof` + `C08PlanetGetOrbitAngleProof` + `C08PlanetGetTransformProof` + `C08PlanetLookAtProof` — Linux GREEN 2026-12-10 (8 key each). First commit: cfee5ef4
- [ ] N2676 `C08ItemSeqAddItemStackArrayProof` + `C08ItemSeqAddItemSeqProof` + `C08ItemSeqAddItemStackProof` + `C08ItemSeqAddItemProof` + `C08ItemSeqAddItemAmountProof` — Linux GREEN 2026-12-10 (8 key each). First commit: dd46a9d8.
- [ ] N2677 `C08ItemSeqCheckNegativeProof` + `C08ItemSeqMinProof` + `C08ItemSeqSetProof` + `C08ItemSeqRemoveItemStackProof` + `C08ItemSeqRemoveItemProof` + `C08ItemSeqRemoveItemAmountProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 845f7bf6.
- [ ] N2678 `C08UnlockableContentUnlockedHostProof` + `C08UnlockableContentUnlockedNowProof` + `C08UnlockableContentUnlockedProof` — Linux GREEN 2026-12-10 (8 key each). First commit: e23bdf65.
- [ ] N2679 `C08MapsGetNextMapProof` + `C08NetServerIsWaitingForPlayersProof` + `C08ModsOrderedModsProof` + `C08DataAssetSetHashProof` + `C08DataAssetSetPathProof` + `C08RendererClampScaleProof` — Linux GREEN 2026-12-10 (8 key each). First commit: ba8fbf46.
- [ ] N2680 `C08MapObjectiveChildProof` + `C08MapObjectiveParentProof` + `C08MapObjectiveDetailsBuilderProof` + `C08MapObjectiveFlagsAddedProof` + `C08MapObjectiveFlagsRemovedProof` + `C08MapObjectiveMarkersProof` — Linux GREEN 2026-12-10 (8 key each). First commit: 02e32bc0.
- [ ] N2681 `C08ResearchObjectiveValidateProof` + `C08ProduceObjectiveValidateProof` + `C08ItemObjectiveValidateProof` + `C08CoreItemObjectiveValidateProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 3ea4c7e0.
- [ ] N2682 `C08BuildCountObjectiveValidateProof` + `C08UnitCountObjectiveValidateProof` + `C08TimerObjectiveResetProof` + `C08DestroyBlockObjectiveValidateProof` + `C08DestroyBlocksObjectiveValidateProof` — Linux GREEN 2026-12-11 (8 key each). First commit: e36857ff.
- [ ] N2683 `C08WavesGetProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 88f3126c.
- [ ] N2684 `C08SaveVersionAddCustomChunkProof` + `C08ModsGetModByClassProof` + `C08ModsAddParseListenerProof` + `C08DataManagerGetMissingAssetsProof` + `C08DataManagerClearGeneratedImagesProof` + `C08DataAssetCacheAddOverrideProof` + `C08ModClassLoaderAddChildProof` + `C08NetSetClientConnectedProof` + `C08NetGetCurrentStreamProof` + `C08NetSetConnectFilterProof` + `C08AdministrationBlacklistDosProof` + `C08AdministrationUnBlacklistDosProof` + `C08AdministrationAddChatFilterProof` + `C08AdministrationAddActionFilterProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 857d3717.
- [ ] N2685 `C08SectorRemoveItemsProof` + `C08SectorRemoveItemProof` + `C08SectorAddItemsProof` + `C08ItemSeqClearProof` + `C08LiquidReactProof` + `C08CellLiquidReactProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 47ef50e5.
- [ ] N2686 `C08ItemSetStatsProof` + `C08LiquidSetStatsProof` + `C08StatusEffectSetStatsProof` + `C08UnlockableContentCheckStatsProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 6fed6eb8.
- [ ] N2687 `C08UnlockableContentPostInitProof` + `C08UnlockableContentAfterPatchProof` + `C08UnitTypePostInitProof` + `C08UnitTypeBeforeParseProof` + `C08UnitTypeAfterPatchProof` + `C08UnitTypeSetEnginesMirrorProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 60d8a69a.
- [ ] N2688 `C08SectorPresetInitializeProof` + `C08SectorPresetInitializeOverrideProof` + `C08SectorPresetRemoveContentProof` + `C08SectorPresetInitProof` + `C08LiquidInitProof` + `C08StatusEffectInitProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 6da87805.
- [ ] N2689 `C08BasicGeneratorNearWallProof` + `C08BasicGeneratorNearAirProof` + `C08BasicGeneratorNearBlockProof` + `C08BasicGeneratorRemoveWallProof` + `C08BasicGeneratorEraseProof` + `C08BasicGeneratorBrushProof` — Linux GREEN 2026-12-11 (8 key each). First commit: e0eefb66.
- [ ] N2690 `C08WorldAddMapLoaderProof` + `C08WorldTilePosProof` + `C08WorldRawTileProof` + `C08WorldBuildXyProof` + `C08WorldBuildPosProof` + `C08WorldBuildWorldXyProof` + `C08WorldBuildWorldPositionProof` + `C08WorldFloorXyProof` + `C08WorldFloorWorldProof` + `C08WorldTileBuildingProof` + `C08WorldSetGeneratingProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 67724cd8.
- [ ] N2691 `C08NetClientAddPacketHandlerProof` + `C08NetClientGetPacketHandlersProof` + `C08NetClientAddBinaryPacketHandlerProof` + `C08NetClientGetBinaryPacketHandlersProof` + `C08NetClientSetRulesProof` + `C08NetClientSetObjectivesProof` + `C08NetClientClearObjectivesProof` + `C08NetServerAddPacketHandlerProof` + `C08NetServerGetPacketHandlersProof` + `C08NetServerAddBinaryPacketHandlerProof` + `C08NetServerGetBinaryPacketHandlersProof` + `C08NetServerAddLogicDataHandlerProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 2b687014.
- [ ] N2692 `C08FogControlGetDiscoveredProof` + `C08FogControlIsDiscoveredProof` + `C08FogControlIsVisibleTileProof` + `C08FogControlShouldWriteProof` + `C08FogControlResetFogProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 1dd042bc.
- [ ] N2693 `C08MapMarkersAddProof` + `C08MapMarkersRemoveProof` + `C08AttackIndicatorsAddProof` + `C08AttackIndicatorsClearProof` + `C08AttackIndicatorsUpdateProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 1b0d8714.
- [ ] N2694 `C08NetConnectionKickProof` + `C08NetConnectionKickReasonProof` + `C08NetConnectionKickReasonDurationProof` + `C08NetConnectionKickMessageProof` + `C08NetConnectionKickMessageDurationProof` + `C08NetConnectionSendStreamAsyncProof` + `C08NetConnectionSendStreamDataProof` + `C08PacketReadLengthProof` + `C08NetHandleClientProof` + `C08NetHandleServerProof` + `C08ArcNetProviderSetConnectFilterProof` + `C08ArcNetProviderGetConnectFilterProof` + `C08ArcNetProviderGetConnectionsProof` — Linux GREEN 2026-12-11 (8 key each). First commit: f3202147.
- [ ] N2695 `C08AdministrationRemoveSubnetBanProof` + `C08AdministrationAddSubnetBanProof` + `C08AdministrationAddNameBanProof` + `C08AdministrationAdminPlayerProof` + `C08AdministrationUnAdminPlayerProof` + `C08AdministrationSaveProof` — Linux GREEN 2026-12-11 (8 key each). First commit: e1c5ec03.
- [ ] N2696 `C08AdministrationWhitelistProof` + `C08AdministrationUnwhitelistProof` + `C08AdministrationGetInfoProof` + `C08AdministrationHandleKickedProof` + `C08AdministrationUpdatePlayerJoinedProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 7cf9e175.
- [ ] N2697 `C08CampaignRulesApplyProof` + `C08GamemodeApplyProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 98e0cb31.
- [ ] N2698 `C08MapIoIsImageProof` + `C08SaveIoReadHeaderProof` + `C08ScriptsLogProof` + `C08ScriptsLogLevelProof` + `C08ContentParserWarnProof` + `C08ContentParserWarnContextProof` + `C08NetRegisterPacketProof` + `C08ArcNetProviderIsLocalProof` + `C08NetConnectionKickDisconnectProof` + `C08AdministrationGetCreateInfoProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 567d471b.
- [ ] N2699 `C08MapsSetShuffleModeProof` + `C08MapsSetMapProviderProof` + `C08MapsSetNextMapOverrideProof` + `C08SavesResetSaveProof` + `C08ContentLoaderSetCurrentModProof` + `C08ContentLoaderSetTemporaryMapperProof` + `C08EventTypeBuildDamageEventSetProof` + `C08EventTypeTilePreChangeEventSetProof` + `C08EventTypeTileChangeEventSetProof` + `C08EventTypeTileFloorChangeEventSetProof` + `C08EventTypeTileOverlayChangeEventSetProof` + `C08EventTypeBuildTeamChangeEventSetProof` + `C08EventTypeUnitDamageEventSetProof` — Linux GREEN 2026-12-11 (8 key each). First commit: ed65be16.
- [ ] N2700 `C08NetClientResetTimeoutProof` + `C08NetClientBeginConnectingProof` + `C08NetClientSetQuietProof` + `C08NetClientClearRemovedEntityProof` + `C08NetClientAddRemovedEntityProof` + `C08NetClientCompleteObjectiveProof` + `C08NetClientPlayerDisconnectProof` + `C08RendererCameraShakeProof` + `C08RendererAddEnvRendererProof` + `C08RendererAddCustomBackgroundProof` + `C08RendererScaleCameraProof` + `C08RendererSetScaleProof` + `C08RendererGetLandTimeInProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 6a4b4770.
- [ ] N2701 `C08PlanetPresetProof` + `C08StatusEffectInitRunnableProof` + `C08ItemSeqIteratorProof` + `C08MapLocalesContainsPropertyLocaleProof` + `C08TechTreeNodeRootProof` + `C08TechTreeNodeChildrenProof` + `C08TechTreeNodeRequirementsProof` + `C08TechTreeNodeObjectivesProof` + `C08TechTreeNodeProof` + `C08TechTreeNodeProduceObjectivesProof` + `C08TechTreeNodeProduceProof` + `C08PlanetApplyRulesProof` + `C08PlanetGetSectorRayProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 42f1ad50.
- [ ] N2702 `C08WorldSolidProof` + `C08WorldPassableProof` + `C08WorldWallSolidProof` + `C08WorldWallSolidFullProof` + `C08WorldIsAccessibleProof` — Linux GREEN 2026-12-11 (8 key each). First commit: c761388e.
- [ ] N2703 `C08ContentLoaderHandleContentProof` + `C08ContentLoaderRemoveLastProof` + `C08ContentLoaderHandleMappableContentProof` + `C08ContentLoaderRemoveProof` + `C08ContentLoaderEachProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 10098ea0.
- [ ] N2704 `C08SectorNearProof` + `C08SectorNearConsProof` + `C08SectorIsNearProof` + `C08PlanetUpdateBaseCoverageProof` + `C08PlanetRemoveContentProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 1c936427.
- [ ] N2705 `C08TechTreeNodeRootRequireUnlockProof` + `C08TechTreeNodeFullProof` + `C08TechNodeEachProof` + `C08TechNodeAddDatabaseTabProof` + `C08TechNodeAddPlanetProof` + `C08TechNodeRemoveProof` — Linux GREEN 2026-12-11 (8 key each). First commit: 60811e8f.
- [ ] N2706 `C08MapObjectivesRegisterObjectiveProof` + `C08MapObjectivesRegisterMarkerProof` + `C08MapObjectivesRegisterLegacyMarkerProof` + `C08MapObjectivesAddProof` + `C08MapObjectivesFlattenProof` + `C08MapObjectivesEachRunningProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 058711ac.
- [ ] N2707 `C08MapObjectivesObjectiveMarkerControlProof` + `C08MapObjectivesPosMarkerControlProof` + `C08MapObjectivesShapeTextMarkerControlProof` + `C08MapObjectivesPointMarkerControlProof` + `C08MapObjectivesShapeMarkerControlProof` + `C08MapObjectivesTextMarkerControlProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 491df892.
- [ ] N2708 `C08ContentParserMarkErrorProof` + `C08ContentParserMarkErrorContentProof` + `C08ModsHandleContentErrorProof` + `C08ContentParserMakeErrorProof` + `C08ContentParserGetStringProof` + `C08ContentParserGetTypeProof` — Linux GREEN 2026-12-12 (8 key each). First commit: e48d21e5.
- [ ] N2709 `C08DataPatcherCreateParserProof` + `C08DataPatcherVisitProof` + `C08DataPatcherResetProof` + `C08DataPatcherWarnProof` + `C08DataPatcherWarnContextProof` + `C08DataPatcherAfterProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 4ab994b0.
- [ ] N2710 `C08PlanetGeneratorFindLaunchCandidateProof` + `C08SerpuloPlanetGeneratorFindLaunchCandidateProof` — Linux GREEN 2026-12-12 (8 key each). First commit: cd42697d.
- [ ] N2711 `C08TypeIOWriteCommandProof` + `C08TypeIOWriteStanceProof` + `C08TypeIOWritePosEntityProof` + `C08TypeIOWriteEntityProof` + `C08TypeIOWriteBuildingProof` + `C08TypeIOWriteTileProof` + `C08TypeIOWriteBlockProof` + `C08TypeIOWriteKickProof` + `C08TypeIOWriteMarkerControlProof` + `C08TypeIOWriteTeamProof` + `C08TypeIOWriteActionProof` + `C08TypeIOWriteUnitTypeProof` + `C08TypeIOWriteEffectProof` + `C08TypeIOWriteColorProof` + `C08TypeIOWriteContentProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 4506d885.
- [ ] N2712 `C08TypeIOWriteLiquidProof` + `C08TypeIOWriteBulletTypeProof` + `C08TypeIOWriteItemProof` + `C08TypeIOWriteSoundProof` + `C08TypeIOWriteWeatherProof` + `C08TypeIOWriteStringProof` + `C08TypeIOWriteStringByteBufferProof` + `C08TypeIOWriteStringDataProof` + `C08TypeIOWriteBytesProof` + `C08TypeIOWriteIntsProof` + `C08TypeIOWriteShortsProof` + `C08TypeIOWriteVecNullableProof` + `C08TypeIOWriteVec2Proof` — Linux GREEN 2026-12-12 (8 key each). First commit: 4c9f6ca3.
- [ ] N2713 `C08TypeIOWriteUnitProof` + `C08TypeIOWriteItemsProof` + `C08TypeIOWriteItemStacksProof` + `C08TypeIOWriteLiquidStacksProof` + `C08TypeIOWriteIntSeqProof` + `C08TypeIOWriteStatusProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 795bc380.
- [ ] N2714 `C08TypeIOWriteClientPlansProof` + `C08TypeIOWriteControllerProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 8f2841bd.
- [ ] N2715 `C08WorldAddDarknessProof` + `C08WorldGetWallDarknessProof` + `C08WorldRaycastEachWorldProof` + `C08WorldRaycastEachProof` + `C08WorldRaycastProof` — Linux GREEN 2026-12-12 (8 key each). First commit: db22fd98.
- [ ] N2716 `C08SectorInfoHandleCoreItemProof` + `C08SectorInfoHandleProductionProof` + `C08SectorInfoHandleItemExportStackProof` + `C08SectorInfoHandleItemExportProof` + `C08SectorInfoHandleItemImportProof` + `C08SectorInfoUpdateStatsProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 2bdf6b5b.
- [ ] N2717 `C08BasicGeneratorCliffsProof` + `C08BasicGeneratorCellsProof` + `C08BasicGeneratorCellsFullProof` + `C08BasicGeneratorBlendProof` + `C08BasicGeneratorTrimDarkProof` + `C08BasicGeneratorInverseFloodFillProof` — Linux GREEN 2026-12-12 (8 key each). First commit: bad486ab.
- [ ] N2718 `C08FogControlIsVisibleProof` + `C08FogControlDataProof` + `C08FogControlCircleProof` + `C08FogControlHlineProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 12c0171b.
- [ ] N2719 `C08FileTreeAddFileProof` + `C08FileTreeGetSafeProof` + `C08FileTreeClearProof` + `C08MapsAddDefaultOresProof` + `C08GenerateInputSetProof` + `C08GenerateInputSetTileProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 7d190464.
- [ ] N2720 `C08SchematicsLoadLoadoutsProof` + `C08SchematicsCheckLoadoutProof` + `C08SchematicsFindFileProof` + `C08SchematicStileSetProof` + `C08UniverseUpdateLoadoutProof` + `C08UniverseGetLastLoadoutProof` — Linux GREEN 2026-12-12 (8 key each). First commit: acf59df4.
- [ ] N2721 `C08MapObjectivesShapeTextMarkerSetTextProof` + `C08MapObjectivesTextMarkerSetTextProof` + `C08MapObjectivesLineMarkerControlProof` + `C08MapObjectivesTextureMarkerControlProof` + `C08MapObjectivesQuadMarkerControlProof` + `C08MapObjectivesQuadMarkerSetPosProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 45b011a3.
- [ ] N2722 `C08SectorSubmissionsGetSectorThreadProof` + `C08SectorSubmissionsRegisterSerpuloSectorProof` + `C08SectorSubmissionsRegisterSerpuloSectorFullProof` + `C08SectorSubmissionsRegisterThreadProof` + `C08UniverseUpdateNetSecondsProof` + `C08UniverseSecondsProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 8654bf3f.
- [ ] N2723 `C08ModsSortModsProof` + `C08ModsUpdateDependenciesProof` + `C08DataManagerRebuildOrderedAssetsProof` + `C08DataAssetUpdateDataProof` + `C08BundleAssetUpdateDataProof` + `C08DataAssetCacheAddProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 5c889957.
- [ ] N2724 `C08ItemSeqEachProof` + `C08ItemSeqAddModuleProof` + `C08PayloadSeqRemoveAllProof` + `C08PlanetApplyRulesCustomProof` + `C08PlanetGetSectorRayRadiusProof` + `C08ErekirTechTreeRebalanceBulletProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 79158cb5.
- [ ] N2725 `C08BasicGeneratorMedianProof` + `C08BasicGeneratorMedianPercentileProof` + `C08BasicGeneratorMedianFullProof` + `C08BasicGeneratorEachProof` + `C08BasicGeneratorPassProof` — Linux GREEN 2026-12-12 (8 key each). First commit: ce0f6f0d.
- [ ] N2726 `C08SectorInfoRefreshImportRatesProof` + `C08SectorInfoWriteProof` + `C08SectorInfoUpdateDeltaProof` + `C08SectorInfoEachImportProof` — Linux GREEN 2026-12-12 (8 key each). First commit: a35121b8.
- [ ] N2727 `C08TechNodeSetupRequirementsProof` + `C08TechNodeResetProof` + `C08MapObjectivesQuadMarkerSetColorProof` + `C08MapObjectivesQuadMarkerSetUvProof` + `C08UniverseClearLoadoutInfoProof` + `C08UniverseGetLaunchResourcesProof` — Linux GREEN 2026-12-12 (8 key each). First commit: f62d796f.
- [ ] N2728 `C08GenerateFilterApplyTilesProof` + `C08GenerateInputBeginProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 92df6e12.
- [ ] N2729 `C08PlanetGeneratorAddWeatherProof` + `C08BlankPlanetGeneratorAddWeatherProof` — Linux GREEN 2026-12-12 (8 key each). First commit: e4e81f29.
- [ ] N2730 `C08ControlPauseProof` + `C08ControlResumeProof` + `C08NetClientDisconnectQuietlyProof` + `C08NetClientDisconnectNoResetProof` + `C08ContentLoaderLogContentProof` + `C08LogicResearchedProof` + `C08WorldClearBuildingsProof` + `C08WorldResizeProof` + `C08SavesGetNextSlotFileProof` + `C08MapAddSteamIdProof` + `C08MapRemoveSteamIdProof` — Linux GREEN 2026-12-12 (8 key each). First commit: 75d117a9.
- [ ] N2731 `C08TypeIOWriteMountsProof` + `C08TypeIOWriteAbilitiesProof` + `C08TypeIOWriteTraceInfoProof` + `C08TypeIOWriteStringsMaxLenProof` + `C08TypeIOWriteStringsProof` + `C08TypeIOWriteStringArrayProof` — Linux GREEN 2026-12-13 (8 key each). First commit: f14b4217.
- [ ] N2732 `C08NetClientClientBinaryPacketReliableProof` + `C08NetClientClientBinaryPacketUnreliableProof` + `C08NetClientClientPacketReliableProof` + `C08NetClientClientPacketUnreliableProof` + `C08NetClientSoundProof` + `C08NetClientSoundAtProof` + `C08NetClientEffectProof` + `C08NetClientEffectDataProof` + `C08NetClientEffectReliableProof` + `C08NetClientPingProof` + `C08NetClientPingResponseProof` — Linux GREEN 2026-12-13 (8 key each). First commit: ea051bd7.
- [ ] N2733 `C08NetServerDebugStatusClientProof` + `C08NetServerDebugStatusClientUnreliableProof` + `C08NetServerLogClientStatusProof` + `C08NetServerServerPacketReliableProof` + `C08NetServerServerPacketUnreliableProof` + `C08NetServerServerBinaryPacketReliableProof` + `C08NetServerServerBinaryPacketUnreliableProof` + `C08NetServerClientLogicDataReliableProof` + `C08NetServerClientLogicDataUnreliableProof` + `C08NetServerClientPlanSnapshotProof` + `C08NetServerClientPlanSnapshotReceivedProof` — Linux GREEN 2026-12-13 (8 key each). First commit: ee5ead8b.
- [ ] N2734 `C08SaveIOSaveProof` + `C08SaveIOSaveOptionsProof` + `C08SaveIOGetStreamProof` + `C08SaveIOGetBackupStreamProof` + `C08SaveIOIsSaveValidProof` + `C08SaveIOIsSaveFileValidProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 0cc759e6.
- [ ] N2735 `C08SaveIOIsSaveValidStreamProof` + `C08SaveIOGetMetaProof` + `C08SaveIOGetMetaStreamProof` + `C08SaveIOWriteOptionsProof` + `C08SaveIOWriteProof` + `C08SaveIOLoadNameProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 86448bd9.
- [ ] N2736 `C08ServerGroupSetHiddenProof` + `C08ServerGroupSetFavoriteProof` + `C08SavesSaveSlotSetNameProof` + `C08SavesSaveSlotSetAutosaveProof` + `C08LoadedModSetRepoProof` + `C08LoadedModAddSteamIdProof` + `C08LoadedModRemoveSteamIdProof` + `C08PlanetSaveRulesProof` + `C08PlanetSetLastSectorProof` + `C08SectorClearInfoProof` + `C08SectorSetNameProof` — Linux GREEN 2026-12-13 (8 key each). First commit: e625bf47.
- [ ] N2737 `C08ControlPlayMapProof` + `C08ControlPlaySectorSingleProof` + `C08ControlPlaySectorProof` + `C08ControlPlayNewSectorProof` + `C08WorldBeginMapLoadProof` + `C08WorldContextBeginProof` + `C08WorldContextEndProof` + `C08WorldContextResizeProof` + `C08WorldContextTileProof` + `C08WorldFilterContextEndProof` + `C08SchematicSaveProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 8b28cbf8.
- [ ] N2738 `C08AchievementCompleteProof` + `C08AchievementUncompleteProof` + `C08AchievementCheckCompletionProof` + `C08AchievementIsAchievedProof` + `C08SStatMaxProof` + `C08SStatSetProof` — Linux GREEN 2026-12-13 (8 key each). First commit: fa88cca5.
- [ ] N2739 `C08SStatAddProof` + `C08SStatAddOneProof` + `C08GameServiceInitProof` + `C08GameServiceCheckAllBlocksProof` + `C08GameServiceSaveProof` + `C08GameServiceTriggerProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 27a8a24e.
- [ ] N2740 `C08FogControlStopProof` + `C08FogControlPushEventProof` + `C08FogControlForceUpdateProof` + `C08MapMarkersWriteProof` + `C08MapMarkersReadProof` + `C08MapMarkersIteratorProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 44f8fdc5.
- [ ] N2741 `C08MapObjectivesTextureHolderWriteProof` + `C08MapObjectivesEachProof` + `C08MapObjectivesIteratorProof` + `C08MapObjectivesEachRunningPredProof` + `C08MapObjectivesMapObjectiveDoneProof` + `C08MapObjectivesObjectiveMarkerWriteProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 767675eb.
- [ ] N2742 `C08UniverseGetLoadoutProof` + `C08UniverseSetSecondsProof` + `C08UniverseSaveProof` + `C08SchematicsSaveChangesProof` + `C08SchematicsAddProof` + `C08SchematicsRemoveProof` — Linux GREEN 2026-12-13 (8 key each). First commit: d40ae10a.
- [ ] N2743 `C08SavesAddSaveProof` + `C08SavesDeleteAllProof` + `C08SavesSaveSlotSaveProof` + `C08SavesSaveSlotCautiousLoadProof` + `C08SavesSaveSlotImportFileProof` + `C08SavesSaveSlotExportFileProof` — Linux GREEN 2026-12-13 (8 key each). First commit: e2729f48.
- [ ] N2744 `C08MapSetHighScoreProof` + `C08MapApplyRulesProof` + `C08MapFiltersProof` + `C08MapsRemoveMapProof` + `C08MapsQueueNewPreviewProof` + `C08MapsFindFileProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 2100a840.
- [ ] N2745 `C08ContentParserFindProof` + `C08ContentParserLocateProof` + `C08ContentParserLocateAnyProof` + `C08ContentParserAttemptProof` + `C08ContentParserFinishParsingProof` + `C08ContentParserCheckInitProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 45dd65bc.
- [ ] N2746 `C08ItemStackEqualsObjectProof` + `C08LiquidStackEqualsObjectProof` + `C08PayloadStackEqualsObjectProof` + `C08PlanetSaveStatsProof` + `C08PlanetClearStatsProof` + `C08PlanetApplyDefaultRulesProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 2b102592.
- [ ] N2747 `C08UnlockableContentUnlockProof` + `C08UnlockableContentQuietUnlockProof` + `C08UnlockableContentClearUnlockProof` + `C08TechNodeSaveProof` + `C08ContentLoaderCopyProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 179b5193.
- [ ] N2748 `C08OreFilterApplyProof` + `C08NoiseFilterApplyProof` + `C08TerrainFilterApplyProof` + `C08SpawnPathFilterApplyProof` + `C08LogicFilterApplyProof` + `C08RandomItemFilterApplyProof` — Linux GREEN 2026-12-13 (8 key each). First commit: f39c9f07.
- [ ] N2749 `C08BaseGeneratorPassProof` + `C08BaseGeneratorSetProof` + `C08BaseGeneratorOverlapsProof` + `C08WorldCheckMapAreaProof` + `C08WorldFilterContextApplyFiltersProof` — Linux GREEN 2026-12-13 (8 key each). First commit: a7ae5951.
- [ ] N2750 `C08ControlForcePlaceAllProof` + `C08ControlConfigurePlacedProof` + `C08ControlPlaceLandBuildProof` + `C08ControlCheckAutoUnlocksProof` + `C08ControlSetInputProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 7927ad3f.
- [ ] N2751 `C08AdministrationAllowActionProof` + `C08AdministrationAllowActionSetterProof` + `C08AdministrationFilterMessageProof` + `C08AdministrationSetPlayerLimitProof` + `C08AdministrationConfigSetProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 3dbb74f7.
- [ ] N2752 `C08WorldEndMapLoadProof` + `C08ControlPlayNewSectorFullProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 90038797.
- [ ] N2753 `C08NetServerVoteSessionVoteProof` + `C08NetServerVoteSessionCheckPassProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 229c864e.
- [ ] N2754 `C08ModsGetConfigFolderProof` + `C08ModsListFilesProof` + `C08ModsResolveRootProof` + `C08ModsWaitForMainProof` + `C08ModsGetScriptsProof` + `C08ModsDownloadDependenciesProof` + `C08ModsReloadProof` + `C08DataBundleLoaderUnloadProof` + `C08ModsSetEnabledProof` + `C08ModsEachClassProof` + `C08ModsEachEnabledProof` + `C08ModsContextRunProof` — Linux GREEN 2026-12-13 (8 key each). First commit: 449d6201.
- [ ] N2755 `C08NetClientPlayMusicProof` + `C08NetClientSendMessageSenderProof` + `C08NetClientSendMessageProof` + `C08NetClientConnectProof` + `C08NetClientTraceInfoProof` + `C08NetClientKickReasonProof` + `C08NetClientSetPositionProof` + `C08NetClientSetCameraPositionProof` + `C08NetClientHiddenSnapshotProof` + `C08NetClientFinishConnectingProof` + `C08NetClientResetProof` — Linux GREEN 2026-12-13 (8 key each). First commit: b0562840.
- [ ] N2756 `C08GameServiceCompleteAchievementProof` + `C08GameServiceClearAchievementProof` + `C08GameServiceSetStatProof` + `C08GameServiceStoreStatsProof` + `C08PerfCounterBeginProof` + `C08PerfCounterEndProof` + `C08PerfCounterValueMsProof` + `C08NetServerRequestDebugStatusProof` + `C08NetServerRequestWorldProof` + `C08NetServerBuildHealthUpdateProof` + `C08NetServerKickAllProof` — Linux GREEN 2026-12-14 (8 key each). First commit: ce0fef5f.
- [ ] N2757 `C08PlanetGeneratorBeforeSaveWriteProof` + `C08SerpuloPlanetGeneratorBeforeSaveWriteProof` + `C08SchematicCreateSteamFolderProof` + `C08SchematicCreateSteamPreviewProof` + `C08MapCreateSteamFolderProof` + `C08MapCreateSteamPreviewProof` + `C08MapPrePublishProof` + `C08LoadedModPrePublishProof` + `C08SectorSaveInfoProof` + `C08SectorLoadInfoProof` + `C08TantrosPlanetGeneratorAddWeatherProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 60b366ee.
- [ ] N2758 `C08DataManagerReloadContentProof` + `C08DataManagerReloadPatchesProof` + `C08DataManagerReloadImagesProof` + `C08DataManagerReloadImagesListProof` + `C08DataManagerReloadAudioProof` + `C08DataManagerUnloadProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 40c1d217.
- [ ] N2759 `C08ContentParserMakeProof` + `C08ContentParserSupplyProof` + `C08ContentParserResolveControllerProof` + `C08ContentParserFieldValueProof` + `C08ContentParserFieldProof` + `C08ContentParserFieldOptProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 7fb1f881.
- [ ] N2760 `C08WeatherCreateProof` + `C08WeatherCreateIntensityProof` + `C08WeatherCreateDurationProof` + `C08WeatherInstanceProof` + `C08WeatherIsActiveProof` + `C08WeatherRemoveProof` + `C08WeatherCreateWeatherProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 4c155bcb.
- [ ] N2761 `C08MapIOCreateMapProof` + `C08MapIOWriteMapProof` + `C08MapIOWriteMapEmbedProof` + `C08MapIOLoadMapProof` + `C08MapIOGeneratePreviewTilesProof` + `C08MapIOWriteImageProof` — Linux GREEN 2026-12-14 (8 key each). First commit: c3be5467.
- [ ] N2762 `C08SchematicsSavePreviewProof` + `C08SchematicsGetPreviewProof` + `C08SchematicsWriteBase64Proof` + `C08SchematicsReadBase64Proof` + `C08MapsTryCatchMapErrorProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 5c8935c7.
- [ ] N2763 `C08MapsReloadProof` + `C08MapsSaveMapProof` + `C08MapsCreateAllPreviewsProof` + `C08MapPreviewLoaderCheckPreviewsProof` + `C08MapIOLoadMapContextProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 0441bb45.
- [ ] N2764 `C08NetClientSetRuleProof` + `C08NetClientWorldDataBeginProof` + `C08ControlDisposeProof` + `C08LogicDisposeProof` + `C08FileTreeLoadSoundProof` + `C08FileTreeLoadMusicProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 1b62669f.
- [ ] N2765 `C08RendererGetFluidFramesProof` + `C08RendererUpdateAllDarknessProof` + `C08RendererDisposeProof` + `C08RendererResumeProof` + `C08RendererToggleBloomProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 60e2831e.
- [ ] N2766 `C08SavesClearOldMegabaseSectorsProof` + `C08SavesSaveSectorProof` + `C08SavesImportSaveProof` + `C08SavesSaveSlotSavePreviewProof` + `C08SavesSaveSlotDeleteProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 12fa8adb.
- [ ] N2767 `C08BaseGeneratorGetDifficultyWallProof` + `C08BaseGeneratorPostGenerateProof` + `C08BaseGeneratorTryPlaceProof` + `C08BasicGeneratorTechProof` + `C08BasicGeneratorPathfindProof` + `C08PlanetGeneratorOnSectorCapturedProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 9389e2d6.
- [ ] N2768 `C08DataPatcherUnapplyProof` + `C08DataPatcherPatchRecordEqualsProof` + `C08DataPatcherPatchRecordHashCodeProof` + `C08ScriptsRunModFileProof` + `C08ScriptsRunScriptProof` + `C08ClassLoaderCloserCloseProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 3ae94f91.
- [ ] N2769 `C08MapObjectivesObjectiveMarkerReadProof` + `C08MapObjectivesTextureMarkerSetTextureProof` + `C08MapObjectivesQuadMarkerSetTextureProof` + `C08MapObjectivesQuadMarkerUnmapProof` + `C08MapObjectivesPrepareTextureProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 3f4bdd23.
- [ ] N2770 `C08NetServerSyncBuildingProof` + `C08NetServerRequestBlockSnapshotProof` + `C08NetServerSendAssetRequirementsProof` + `C08NetServerSendWorldDataProof` + `C08NetServerSendWorldAndAssetsProof` + `C08NetServerOpenServerProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 003517d3.
- [ ] N2771 `C08SaveVersionGetMetaProof` + `C08SaveIOLoadFileProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 0d094a41.
- [ ] N2772 `C08LogicResetProof` + `C08DataManagerLoadProof` — Linux GREEN 2026-12-14 (8 key each). First commit: afc4357b.
- [ ] N2773 `C08MapIOGeneratePreviewMapProof` + `C08MapIOReadImageProof` — Linux GREEN 2026-12-14 (8 key each). First commit: bd45f5bb.
- [ ] N2774 `C08UniverseUpdateGlobalProof` + `C08UniverseUpdatePlanetProof` + `C08UniverseUpdateLaunchResourcesProof` + `C08SavePreviewLoaderLoadAsyncProof` + `C08MapPreviewLoaderLoadAsyncProof` + `C08MapPreviewLoaderLoadSyncProof` + `C08DataAssetCacheLoadProof` + `C08ScriptsDisposeProof` + `C08ModsLoadSyncProof` + `C08LoadedModDisposeProof` + `C08SchematicsLoadSyncProof` + `C08ControlLoadSyncProof` — Linux GREEN 2026-12-14 (8 key each). First commit: 0efce41e.
- [ ] N2775 `C08PlanetLoadRulesProof` + `C08PlanetLoadStatsProof` + `C08PlanetReloadMeshProof` + `C08PlanetLoadProof` + `C08SectorIconProof` + `C08SectorPresetLoadIconProof` + `C08WeatherUpdateStateProof` + `C08MapSafeTextureProof` + `C08DataImagePackerUnloadProof` + `C08ContentParserResolveProof` + `C08ContentParserOnNewInstanceProof` + `C08ContentParserGetJsonProof` — Linux GREEN 2026-12-15 (8 key each). First commit: afc35be0.
- [ ] N2776 `C08ContentLoaderCreateModContentProof` + `C08ContentLoaderInitProof` + `C08ContentLoaderLoadProof` + `C08WorldLoadSectorProof` + `C08WorldLoadMapProof` + `C08NetServerInitProof` + `C08ModsLoadIconsProof` + `C08ModsLoadIconProof` + `C08ModsRemoveModProof` + `C08ModsLoadScriptsProof` + `C08SchematicsPlaceLaunchLoadoutProof` + `C08SchematicsWriteProof` — Linux GREEN 2026-12-15 (8 key each). First commit: e1c81579.
- [ ] N2777 `C08NetClientSendChatMessageProof` + `C08NetClientKickProof` + `C08NetClientGetUsidProof` + `C08NetServerClientPlanSnapshotSendProof` + `C08SavesLoadProof` + `C08SavesSaveSlotLoadProof` + `C08SavesSaveSlotLoadContextProof` + `C08SavesSaveSlotPreviewTextureProof` + `C08FileTreeGetAudioPathProof` + `C08UniverseUpdateLoadoutSchematicProof` + `C08UniverseLoadProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 4b29fac8.
- [ ] N2778 `C08SaveVersionReadProof` + `C08SaveVersionWriteProof` + `C08SaveVersionWriteCustomChunksProof` + `C08SaveVersionReadCustomChunksProof` + `C08SaveVersionWriteMarkersProof` + `C08SaveVersionReadMarkersProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 2be691a4.
- [ ] N2779 `C08SaveVersionWriteTeamBlocksProof` + `C08SaveVersionWriteWorldEntitiesProof` + `C08SaveVersionWriteEntityMappingProof` + `C08SaveVersionWriteEntitiesProof` + `C08SaveVersionReadEntityMappingProof` + `C08SaveVersionReadEntitiesProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 680a1fa8.
- [ ] N2780 `C08SaveFileReaderReadRegionProof` + `C08SaveFileReaderWriteRegionProof` + `C08SaveFileReaderWriteChunkProof` + `C08SaveFileReaderReadChunkProof` + `C08SaveFileReaderSkipChunkProof` + `C08SaveFileReaderWriteStringMapProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 5b578a38.
- [ ] N2781 `C08SaveIoWriteStreamProof` + `C08SaveIoLoadFileContextProof` + `C08SaveIoLoadStreamContextProof` + `C08SaveVersionWriteMetaProof` — Linux GREEN 2026-12-15 (8 key each). First commit: abd63195.
- [ ] N2785 `C08CoreSpawnFilterApplyProof` + `C08EnemySpawnFilterApplyProof` + `C08RiverNoiseFilterApplyProof` + `C08BlankPlanetGeneratorGenerateProof` — Linux GREEN 2026-12-15 (8 key each). First commit: a6350511.
- [ ] N2784 `C08MapsLoadInternalMapProof` + `C08MapsWriteCacheProof` + `C08MapsReadCacheProof` + `C08MapsLoadMapProof` + `C08MapsNextArraysProof` + `C08MapRulesProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 372d1e5c.
- [ ] N2783 `C08UnitTypeCreateProof` + `C08UnitTypeSpawnRotationProof` + `C08UnitTypeSpawnXyProof` + `C08UnitTypeSpawnXyDefaultProof` + `C08UnitTypeSpawnTeamPositionProof` + `C08UnitTypeSpawnPositionProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 6d227afa.
- [ ] N2782 `C08WeatherUpdateEffectProof` + `C08WeatherWeatherStateCompInitProof` + `C08WeatherWeatherStateCompUpdateProof` + `C08StatusEffectAppliedProof` + `C08StatusEffectCreateIconsProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 573e6d1e.
- [ ] N2786 `C08BasicGeneratorOresProof` + `C08BasicGeneratorOreProof` + `C08BasicGeneratorTerrainProof` + `C08BasicGeneratorOverlayProof` + `C08BasicGeneratorScatterProof` + `C08BasicGeneratorDecorationProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 17ca57a6.
- [ ] N2787 `C08ErekirPlanetGeneratorGetHeightProof` + `C08ErekirPlanetGeneratorGetColorProof` + `C08ErekirPlanetGeneratorRawHeightProof` + `C08ErekirPlanetGeneratorRawTempProof` + `C08SerpuloPlanetGeneratorOnSectorLostProof` + `C08SerpuloPlanetGeneratorPostGenerateProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 1f5345df.
- [ ] N2788 `C08ContentParserUnitTypeProof` + `C08ContentParserReadBundleProof` + `C08ContentParserReadProof` + `C08ContentParserInitProof` + `C08ContentParserParseMeshesProof` + `C08ContentParserMakeClassProof` — Linux GREEN 2026-12-15 (8 key each). First commit: a19da9e5.
- [ ] N2789 `C08DataPatcherApplyProof` + `C08DataPatcherCallContentRemoveProof` + `C08DataPatcherFixContentArraysProof` + `C08DataPatcherCreatedProof` + `C08DataPatcherModifiedFieldProof` + `C08DataPatcherConvertKeyTypeProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 92a10986.
- [ ] N2790 `C08BundleAssetTryLoadCacheProof` + `C08ContentAssetReadOverrideProof` + `C08ContentAssetReadProof` + `C08ContentAssetWriteProof` + `C08PatchAssetReadFromZipProof` + `C08PatchAssetReadOverrideProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 76c23ed2.
- [ ] N2792 `C08SaveVersionReadContentHeaderProof` + `C08SaveVersionWriteContentHeaderProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 0634e5ef.
- [ ] N2791 `C08SaveVersionReadDataPatchesProof` + `C08SaveVersionWriteDataPatchesProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 5dae2084.
- [ ] N2793 `C08DataAudioLoaderLoadProof` + `C08DataBundleLoaderLoadProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 44e08816.
- [ ] N2794 `C08UiLoadAndTextProof` + `C08MapObjectiveValidateProof` + `C08UiLoadAndDelegateProof` + `C08SchematicsLoadFileProof` + `C08BasicGeneratorGenerateEmptyProof` + `C08PlanetGeneratorGetLockedIconProof` + `C08BaseGeneratorIsTakenProof` + `C08SerpuloOnSectorCapturedProof` + `C08TimerObjectiveUpdateProof` + `C08PlanetGeneratorNoiseProof` — Linux GREEN 2026-12-15 (8 key each). First commit: a8049ada.
- [ ] N2795 `C08TypeIOWritePlansQueueNetProof` + `C08TypeIOReadPlansQueueNetProof` + `C08TypeIOReadPlansQueueProof` + `C08TypeIOWritePlanProof` + `C08TypeIOReadPlanProof` + `C08TypeIOWritePlansProof` — Linux GREEN 2026-12-15 (8 key each). First commit: 0fe29119.
- [ ] N2796 `C08TypeIOWriteRulesProof` + `C08TypeIOReadRulesProof` + `C08TypeIOWriteObjectivesProof` + `C08TypeIOReadObjectivesProof` + `C08TypeIOWriteObjectiveMarkerProof` + `C08TypeIOReadObjectiveMarkerProof` — Linux GREEN 2026-12-16 (8 key each). First commit: b6b637c0.
- [ ] N2797 `C08SaveVersionReadMetaProof` + `C08SaveVersionWriteMapProof` + `C08SaveFileReaderReadStringMapProof` + `C08SaveFileReaderCustomChunkReadProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 056d59f4.
- [ ] N2798 `C08SaveVersionReadTeamBlocksProof` + `C08SaveVersionReadWorldEntitiesProof` — Linux GREEN 2026-12-16 (8 key each). First commit: a8ad5cf4.
- [ ] N2799 `C08PayloadSeqWriteProof` + `C08PayloadSeqReadProof` + `C08MapLocalesWriteProof` + `C08MapLocalesReadProof` + `C08UnlockableContentSetStatsProof` + `C08UnlockableContentCreateIconsProof` — Linux GREEN 2026-12-16 (8 key each). First commit: d2904945.
- [ ] N2800 `C08PlanetReloadMeshAsyncProof` + `C08PlanetInitProof` + `C08PlanetGetDataProof` + `C08UnitTypeSpawnConsProof` + `C08UnitTypeSpawnPositionTeamProof` + `C08UnitTypeCreateIconsProof` — Linux GREEN 2026-12-16 (8 key each). First commit: eb2472f2.
- [ ] N2801 `C08ItemLoadIconProof` + `C08ItemCreateIconsProof` + `C08UnlockableContentLoadIconProof` + `C08UnlockableContentMakeOutlinePageProof` + `C08UnlockableContentMakeOutlineNamedProof` + `C08UnlockableContentMakeOutlineDelegateProof` — Linux GREEN 2026-12-16 (8 key each). First commit: c6718b28.
- [ ] N2802 `C08StatusEffectUpdateProof` + `C08CellLiquidUpdateProof` + `C08UnitTypeCheckEntityMappingProof` + `C08TechNodeIconProof` + `C08LoadoutsLoadProof` + `C08ErekirTechTreeRebalanceProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 04eb3be8.
- [ ] N2803 `C08MapsLoadAllProof` + `C08MapsSaveMapEmbedProof` + `C08MapsImportMapProof` + `C08MapsLoadPreviewsProof` + `C08MapsCreateNewPreviewProof` + `C08MapRulesWithRulesProof` — Linux GREEN 2026-12-16 (8 key each). First commit: abd811a3.
- [ ] N2804 `C08BasicGeneratorGenerateTilesProof` + `C08BasicGeneratorOreAroundProof` + `C08BasicGeneratorWallOreProof` + `C08BasicGeneratorNoiseBlockProof` + `C08BasicGeneratorTechBlocksProof` + `C08BasicGeneratorDistortProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 9de30e6c.
- [ ] N2805 `C08SerpuloPlanetGeneratorRawHeightProof` + `C08SerpuloPlanetGeneratorGetHeightProof` + `C08ErekirPlanetGeneratorGenTileProof` + `C08SerpuloPlanetGeneratorGenTileProof` + `C08SerpuloPlanetGeneratorGetBlockProof` + `C08SerpuloPlanetGeneratorNoiseProof` — Linux GREEN 2026-12-16 (8 key each). First commit: d241a3ac.
- [ ] N2806 `C08TantrosPlanetGeneratorGetColorProof` + `C08TantrosPlanetGeneratorGenTileProof` + `C08TantrosPlanetGeneratorGenerateProof` + `C08TantrosPlanetGeneratorRawHeightProof` + `C08TantrosPlanetGeneratorGetBlockProof` + `C08ErekirPlanetGeneratorGetBlockProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 6de3a925.
- [ ] N2807 `C08ContentParserParseMeshSingleProof` + `C08ContentParserParseProgressOpProof` + `C08ContentParserCheckNullFieldsProof` + `C08ContentParserResolveDefProof` + `C08ContentParserResolveWarnProof` + `C08ContentParserReadFieldsStripProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 4f2f8993.
- [ ] N2808 `C08DataAssetReadFromZipProof` + `C08DataAssetReadOverrideProof` + `C08DataAssetReadProof` + `C08DataAssetWriteProof` + `C08PatchAssetReadStreamProof` + `C08PatchAssetWriteProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 12f36ae0.
- [ ] N2809 `C08DataPatcherUnapplyReloadProof` + `C08DataPatcherAssignValueProof` + `C08ModsImportModProof` + `C08ModsBuildFilesProof` + `C08ModsFindMetaProof` + `C08ScriptsRunConsoleProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 3c82b65a.
- [ ] N2810 `C08FogControlPushStaticBlocksProof` + `C08FogControlUpdateStaticProof` + `C08FogControlUpdateDynamicProof` + `C08FogControlWriteProof` + `C08FogControlReadProof` + `C08MapObjectivesUpdateProof` — Linux GREEN 2026-12-16 (8 key each). First commit: ae68a924.
- [ ] N2812 `C08WorldLoadGeneratorProof` + `C08WorldLoadSectorParamsProof` + `C08WorldContextCreateProof` + `C08ContentLoaderCreateBaseContentProof` + `C08ContentLoaderInitializeProof` + `C08ContentLoaderLoadColorsProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 6689ac23.
- [ ] N2811 `C08UniverseUpdateProof` + `C08SectorInfoPrepareProof` + `C08SectorInfoUpdateProof` + `C08SavesUpdateProof` + `C08SchematicsLoadProof` + `C08SchematicsOverwriteProof` — Linux GREEN 2026-12-16 (8 key each). First commit: ae185550.
- [ ] N2813 `C08ControlLoadAsyncProof` + `C08ControlCreatePlayerProof` + `C08LogicPlayProof` + `C08LogicUpdateWeatherProof` + `C08LogicSectorCaptureProof` + `C08LogicUpdateEntitiesProof` — Linux GREEN 2026-12-16 (8 key each). First commit: a3b84b9b.
- [ ] N2814 `C08NetClientReadSyncEntityProof` + `C08NetClientEntitySnapshotProof` + `C08NetClientBlockSnapshotProof` + `C08NetClientStateSnapshotProof` + `C08NetClientUpdateProof` + `C08NetClientSyncProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 5186ffe9.
- [ ] N2815 `C08NetServerOnDisconnectProof` + `C08NetServerConnectConfirmProof` + `C08NetServerUpdateProof` + `C08RendererLoadFluidFramesProof` + `C08RendererSetupBloomProof` + `C08UILoadColorsProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 5c9904c2.
- [ ] N2816 `C08ContentLoaderItemsProof` + `C08TeamRulesLookupProof` + `C08DataAssetGetDataProof` + `C08ModInitProof` + `C08ModLoadContentProof` + `C08ModPackSpritesProof` + `C08ModRegisterServerCommandsProof` + `C08ModRegisterClientCommandsProof` + `C08GenerateFilterApplyProof` + `C08StatusEffectOppositeProof` + `C08StatusEffectHandleOppositeProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 5c04af4f.
- [ ] N2817 `C08PublishableExtraTagsProof` + `C08PublishableHasSteamIDProof` + `C08PublishablePrePublishProof` + `C08ContentRemoveContentProof` + `C08ContentInitProof` + `C08ContentLoadProof` + `C08UnlockableContentOnUnlockProof` + `C08StatusEffectOnRemovedProof` + `C08ItemSeqWriteProof` + `C08ItemSeqReadProof` + `C08MapObjectiveResetProof` — Linux GREEN 2026-12-16 (8 key each). First commit: e1b67db6.
- [ ] N2818 `C08TypeIOWriteUnitContainerProof` + `C08TypeIOReadUnitContainerProof` + `C08TypeIOReadUnitProof` + `C08TypeIOReadPosEntityProof` + `C08TypeIOReadEntityProof` + `C08TypeIOReadBuildingProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 735d24c1.
- [ ] N2819 `C08TypeIOReadTileProof` + `C08TypeIOReadPlansProof` + `C08TypeIOBuildingBoxUnboxProof` + `C08TypeIOUnitBoxUnboxProof` + `C08LegacyIOReadServersProof` + `C08LegacyRegionSaveVersionReadProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 1e7abdb5.
- [ ] N2820 `C08Save1ReadEntitiesProof` + `C08Save2ReadEntitiesProof` + `C08Save3ReadEntitiesProof` + `C08Save4ReadEntitiesProof` + `C08Save11ReadProof` — Linux GREEN 2026-12-16 (8 key each). First commit: 1ba3f1dc.
- [ ] N2821 `C08SaveVersionReadMapProof` + `C08LegacySaveVersionReadLegacyEntitiesProof` + `C08LegacySaveVersion2ReadWorldEntitiesProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 28cd44e4.
- [ ] N2822 `C08ContentParserResolveClassProof` + `C08ContentParserNewInstanceProof` + `C08ContentParserReadValueProof` + `C08ContentParserReadBlockConsumersProof` + `C08ContentParserParseProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 3c4376b0.
- [ ] N2823 `C08DataPatcherApplyAssetsProof` + `C08ScriptsLoadSourceModuleProof` + `C08ScriptsLoadSourceModProof` + `C08ModClassLoaderInitialValueProof` + `C08ModClassLoaderFindClassProof` + `C08DataAudioLoaderUnloadProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 7ec30a43.
- [ ] N2824 `C08ModsPackSpritesProof` + `C08ModsCheckWarningsProof` + `C08ModsCheckDependenciesProof` + `C08ModsDisplayDependencyImportStatusProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 4b15f7a6.
- [ ] N2825 `C08SchematicsPlaceLoadoutProof` + `C08SchematicsReadFileProof` — Linux GREEN 2026-12-17 (8 key each). First commit: db165487.
- [ ] N2826 `C08SchematicsCreateProof` + `C08SchematicsReadStreamProof` + `C08SchematicsWriteStreamProof` + `C08SchematicsRotateProof` + `C08SpawnGroupCreateUnitProof` + `C08SpawnGroupCreateUnitWaveProof` — Linux GREEN 2026-12-17 (8 key each). First commit: a665ade9.
- [ ] N2827 `C08PlanetFillProof` + `C08PlanetRenderSectorsProof` + `C08PlanetSetPlaneProof` + `C08UnitTypeApplyOutlineColorProof` + `C08UnitTypeApplyColorProof` — Linux GREEN 2026-12-17 (8 key each). First commit: e7929cb3.
- [ ] N2828 `C08SchematicsGetBufferProof` + `C08MapObjectivesLookupRegionProof` + `C08ObjectiveBuildProof` + `C08FilterOptionSliderDisplayProof` + `C08FilterOptionSliderBuildProof` + `C08FilterOptionToggleBuildProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 79087d84.
- [ ] N2829 `C08GenerateFilterRandomizeProof` + `C08GenerateFilterNoiseOffsetProof` + `C08GenerateFilterNoiseInputProof` + `C08GenerateFilterNoiseInputOctavesProof` + `C08GenerateFilterNoiseXyProof` + `C08GenerateFilterRnoiseProof` — Linux GREEN 2026-12-17 (8 key each). First commit: d02e90e7.
- [ ] N2830 `C08GenerateFilterRnoiseOctavesProof` + `C08GenerateFilterChanceProof` + `C08BasicGeneratorNoiseSclMagProof` + `C08BasicGeneratorNoiseOctavesSclProof` + `C08PlanetGeneratorGenerateSectorProof` + `C08WorldGeneratorPostGenerateProof` — Linux GREEN 2026-12-17 (8 key each). First commit: d514d01e.
- [ ] N2831 `C08MapsReadFiltersProof` + `C08MapPreviewLoaderSetupLoadersProof` + `C08AsteroidGeneratorAsteroidProof` + `C08SectorSubmissionsRegisterSectorsProof` + `C08FileMapGeneratorGenerateProof` + `C08SectorDamageApplyProof` — Linux GREEN 2026-12-17 (8 key each). First commit: d151d9c8.
- [ ] N2832 `C08BaseGeneratorGenerateSectorProof` + `C08BaseGeneratorTryPlaceConsProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 2862e285.
- [ ] N2833 `C08SerpuloGetEmissiveColorProof` + `C08SerpuloRoomJoinProof` + `C08SerpuloRoomConnectProof` + `C08SerpuloRoomJoinLiquidProof` + `C08SerpuloRoomConnectLiquidProof` + `C08AsteroidGeneratorGenerateProof` — Linux GREEN 2026-12-17 (8 key each). First commit: df804b22.
- [ ] N2834 `C08SerpuloGenerateProof` — Linux GREEN 2026-12-17 (8 key). First commit: cdcef0c4.
- [ ] N2835 `C08ErekirGenerateProof` — Linux GREEN 2026-12-17 (8 key). First commit: fae34d72.
- [ ] N2836 `C08NetServerAdminRequestProof` + `C08NetServerRequestAssetsProof` + `C08NetServerWriteBlockSnapshotsProof` + `C08NetServerWriteEntitySnapshotProof` + `C08NetServerSyncProof` — Linux GREEN 2026-12-17 (8 key each). First commit: d4229a05.
- [ ] N2837 `C08NetServerRegisterCommandsProof` + `C08NetServerClientSnapshotProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 09cc076a.
- [ ] N2838 `C08WorldSetSectorRulesProof` + `C08WorldLoadMapRulesProof` + `C08WorldGetDarknessProof` + `C08ControlInitProof` + `C08ControlPlayMapPlaytestProof` + `C08ControlPlaySectorReloaderProof` — Linux GREEN 2026-12-17 (8 key each). First commit: 2dec52fd.
- [ ] N2839 `C08FogControlUpdateProof` + `C08FogControlStaticThreadRunProof` + `C08FogControlDynamicThreadRunProof` + `C08UniverseRunTurnProof` + `C08VersionInitProof` + `C08GameServiceCheckUpdateProof` — Linux GREEN 2026-12-17 (8 key each). First commit: ea510644.
- [ ] N2840 `C08GameServiceRegisterEventsProof` — Linux GREEN 2026-12-17 (8 key). First commit: d3d0108d.
- [ ] N2841 `C08DataImagePackerPackProof` — Linux GREEN 2026-12-18 (8 key). First commit: 8b4cb575.
- [ ] N2842 `C08DataImagePackerPrintStatsProof` + `C08TextureHolderReadProof` + `C08UnitTypeCellColorProof` — Linux GREEN 2026-12-18 (8 key each). First commit: 6d472a0f.
- [ ] N2843 `C08BulletsLoadProof` + `C08ItemsLoadProof` + `C08LiquidsLoadProof` + `C08WeathersLoadProof` + `C08StatusEffectsLoadProof` + `C08PlanetsLoadProof` — Linux GREEN 2026-12-18 (8 key each). First commit: 7dbd5a03.
- [ ] N2844 `C08SectorPresetsLoadProof` — Linux GREEN 2026-12-18 (8 key). First commit: 3c3b43ce.
- [ ] N2845 `C08ErekirTechTreeLoadProof` — Linux GREEN 2026-12-18 (8 key). First commit: 28b924f4.
- [ ] N2846 `C08SerpuloTechTreeLoadProof` — Linux GREEN 2026-12-18 (8 key). First commit: b8ec4417.
- [ ] N2847 `C08UnitTypesLoadProof` — Linux GREEN 2026-12-18 (8 key). First commit: 670b6246.
- [ ] N2848 `C08UnitTypeSetStatsProof`/`C08UnitTypeLoadProof`/`C08UnitTypeGetRegionsToOutlineProof`/`C08ParticleWeatherLoadProof`/`C08ParticleWeatherUpdateProof`/`C08RainWeatherLoadProof` — Linux GREEN 2026-12-18 (8 key each). First commit: ba4f2384.
- [ ] N2849 `C08TypeIOReadControllerProof` — Linux GREEN 2026-12-18 (8 key). First commit: eed80ae3.
- [ ] N2850 `C08ObjectiveMarkerSetTextProof`/`C08ObjectiveMarkerSetTextureProof`/`C08FilterOptionBlockBuildProof`/`C08LogicFilterBuildProof` — Linux GREEN 2026-12-18 (8 key each). First commit: 6c57b16d.
- [ ] N2851 `C08ContentParserInternalReadProof` — Linux GREEN 2026-12-18 (8 key). First commit: e01d17ca.
- [ ] N2852 `C08ContentParserReadFieldsProof` — Linux GREEN 2026-12-18 (8 key). First commit: dd74fcd8.
- [ ] N2855 `C08ModsLoadAllProof` — Linux GREEN 2026-12-18 (8 key). First commit: 704bbcec.
- [ ] N2854 `C08ModsLoadAsyncProof` — Linux GREEN 2026-12-18 (8 key). First commit: 98a047fe.
- [ ] N2853 `C08DataPatcherAssignProof` — Linux GREEN 2026-12-18 (8 key). First commit: 89986803.
- [ ] N2856 `C08ModsLoadContentAllProof` — Linux GREEN 2026-12-18 (8 key). First commit: 73b3efa7.
- [ ] N2857 `C08ModsLoadModProof` — Linux GREEN 2026-12-18 (8 key). First commit: 0d1aec2e.
- [ ] N2858 `C08DataManagerRegenerateContentSpritesProof` — Linux GREEN 2026-12-18 (8 key). First commit: 2b286406.
- [ ] N2859 `C08LegacySaveVersionReadMapProof` — Linux GREEN 2026-12-21 (8 key). First commit: d34db321.
- [ ] N2860 `C08ShortChunkSaveVersionReadMapProof` — Linux GREEN 2026-12-21 (8 key). First commit: 11f395bb.
- [ ] N2862 `C08JsonIOSerializerMusicContainerWriteProof`/`C08JsonIOSerializerMusicContainerReadProof`/`C08JsonIOSerializerColorWriteProof`/`C08JsonIOSerializerSectorWriteProof`/`C08JsonIOSerializerSectorPresetWriteProof`/`C08JsonIOSerializerSectorPresetReadProof`/`C08JsonIOSerializerLiquidWriteProof`/`C08JsonIOSerializerAttributeWriteProof`/`C08JsonIOSerializerAttributeReadProof`/`C08JsonIOSerializerItemWriteProof` — Linux GREEN 2026-12-21 (8 key each). First commit: 264c20fe.
- [ ] N2863 `C08JsonIOSerializerTeamWriteProof`/`C08JsonIOSerializerTeamReadProof`/`C08JsonIOSerializerBlockWriteProof`/`C08JsonIOSerializerPlanetWriteProof`/`C08JsonIOSerializerWeatherWriteProof`/`C08JsonIOSerializerWeatherReadProof`/`C08JsonIOSerializerUnitTypeWriteProof`/`C08JsonIOSerializerItemStackReadProof`/`C08JsonIOSerializerUnlockableContentWriteProof`/`C08TypeIOReadObjectProof`/`C08TypeIOReadObjectBoxedProof`/`C08TypeIOReadObjectMapperProof`/`C08TypeIOReadObjectSafeProof`/`C08TypeIOReadObjectSafeFlagProof` — Linux GREEN 2026-12-21 (8 key each). First commit: 7b605086.
- [ ] N2864 `C08ItemSenseObjectProof`/`C08LiquidSenseObjectProof`/`C08UnitTypeSenseObjectProof`/`C08PayloadSeqAddBlockProof`/`C08PayloadSeqClearProof`/`C08PayloadSeqRemoveSeqProof`/`C08PayloadSeqRemoveBlockProof`/`C08PayloadSeqRemoveAmountProof`/`C08ItemSeqToStringProof`/`C08PlanetStatsProof`/`C08StatusEffectTransProof` — Linux GREEN 2026-12-21 (8 key each). First commit: 8eced5d6.
- [ ] N2865 `C08SchematicPowerProductionProof`/`C08SchematicGetSteamIdProof`/`C08SchematicAddSteamIdProof`/`C08SchematicRemoveSteamIdProof`/`C08SchematicSteamTitleProof`/`C08SchematicSteamDescriptionProof`/`C08TeamToStringProof`/`C08TeamIsAiProof`/`C08TeamSenseProof`/`C08TeamSenseObjectProof` — Linux GREEN 2026-12-21 (8 key each). First commit: e232e508.
- [ ] N2866 `C08ContentLoaderItemIntProof`/`C08WorldTileXyProof`/`C08WorldTileWorldProof`/`C08MapObjectivesClearProof`/`C08MapsReadWavesProof`/`C08WavesGenerateProof`/`C08WavesGenerateRandAttackProof`/`C08WavesGenerateRandAttackAirProof`/`C08MappableContentToStringProof`/`C08UnlockableContentResearchRequirementsProof`/`C08UnlockableContentGetDependenciesProof`/`C08UnlockableContentUnlockedNowHostProof`/`C08UnlockableContentLockedProof` — Linux GREEN 2026-12-21 (8 key each). First commit: 2ff66102.
- [ ] N2871 `C08PayloadSeqAddAmountProof`/`C08UnitTypeGetDependenciesProof`/`C08UnitTypeInitPathTypeProof`/`C08PlanetGetRotationProof`/`C08StatusEffectAffinityProof`/`C08StatusEffectApplyTransitionProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 94609ad6.
- [ ] N2872 `C08DistortFilterApplyProof`/`C08MirrorFilterMirrorProof`/`C08MirrorFilterClipHalfLineProof`/`C08ScatterFilterApplyProof`/`C08SerpuloPlanetGeneratorGetColorProof` — Linux GREEN 2026-12-22 (8 key each). First commit: f40e274a.
- [ ] N2873 `C08GenerateFilterCopyProof`/`C08LogicFilterOptionsProof`/`C08MapsWriteWavesProof`/`C08ContentAssetCompareToProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 5a2cb966.
- [ ] N2882 `C08WavesGenerateFullProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 48fe62e8.
- [ ] N2883 `C08SchematicsRotatedProof` — Linux GREEN 2026-12-22 (8 key each). First commit: da9375ce.
- [ ] N2884 `C08PayloadSeqTotalProof` + `C08WorldConvProof` + `C08WorldToTileProof` + `C08UnitTypeSupportsEnvProof` + `C08UnitTypeIsBannedProof` + `C08TeamDataActiveProof` + `C08RulesUnitCrashDamageProof` — Linux GREEN 2026-12-22 (8 key each). First commit: faf3015b.
- [ ] N2885 `C08GameStateSetProof` + `C08TeamEntriesLoadProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 7ed9bb78.
- [ ] N2887 `C08AdministrationBanPlayerProof` + `C08AdministrationConfigDebugProof` + `C08NetDiscoverServersProof` + `C08NetPingHostProof` + `C08NetIsClientProof` + `C08NetworkIOWriteStringProof` + `C08SteamAdminFetchProof` — Linux GREEN 2026-12-23 (8 key each). First commit: d1e95b26.
- [ ] N2888 `C08AdministrationPlayerActionSetTileProof` + `C08AdministrationPlayerActionSetUnitProof` + `C08AdministrationPlayerActionResetProof` + `C08AdministrationLoadProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 8caf49ba.
- [ ] N2889 `C08PacketsStreamBeginWriteProof` + `C08PacketsStreamBeginReadProof` + `C08PacketsStreamChunkWriteProof` + `C08PacketsStreamChunkReadProof` + `C08PacketsConnectPacketWriteProof` + `C08PacketsConnectPacketReadProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 250a1fc8.
- [ ] N2890 `C08NetworkIOWriteWorldProof` + `C08NetworkIOLoadWorldProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 990d5797.
- [ ] N2891 `C08ArcNetProviderPacketSerializerReadProof` + `C08ArcNetProviderPacketSerializerWriteProof` — Linux GREEN 2026-12-23 (8 key each). First commit: b3b1944e.
- [ ] N2892 `C08NetHandleExceptionProof` + `C08NetSetClientLoadedProof` + `C08NetHostProof` + `C08NetResetProof` + `C08NetDisposeProof` + `C08NetProviderDisposeProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 9c9c3360.
- [ ] N2893 `C08ArcNetProviderDisconnectClientProof` + `C08ArcNetProviderSendClientProof` + `C08ArcNetProviderDisposeProof` + `C08ArcNetProviderHostServerProof` + `C08ArcNetProviderCloseServerProof` + `C08ArcNetProviderArcConnectionCloseProof` — Linux GREEN 2026-12-23 (8 key each). First commit: a64feaa9.
- [ ] N2894 `C08ArcNetProviderPacketSerializerWriteFrameworkProof` + `C08ArcNetProviderPacketSerializerReadFrameworkProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 6a4b40fb.
- [ ] N2895 `C08NetworkIOWriteRequiredAssetsProof` + `C08NetworkIOReadRequiredAssetsProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 2fc890b4.
- [ ] N2896 `C08NetworkIOWriteAssetsProof` + `C08NetworkIOLoadAssetsProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 481c1866.
- [ ] N2899 `C08ArcNetProviderPingHostProof` + `C08ArcNetProviderPingHostImplProof` — Linux GREEN 2026-12-23 (8 key each). First commit: abe38f23.
- [ ] N2900 `C08ArcNetProviderArcConnectionSendStreamProof` + `C08ArcNetProviderArcConnectionSendProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 378014ae.
- [ ] N2901 `C08NetConnectionKickFullProof` + `C08NetConnectionSendStreamProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 81286a61.
- [ ] N2902 `C08StreamableStreamBuilderAddProof` + `C08StreamableStreamBuilderBuildProof` + `C08StreamableStreamBuilderCloseProof` + `C08StreamableIncrementalStreamAddProof` + `C08StreamableIncrementalStreamFinishProof` + `C08StreamableIncrementalStreamCloseProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 4dd6a0e9.
- [ ] N2903 `C08NetworkIoWriteServerDataProof` + `C08NetworkIoReadServerDataProof` + `C08NetworkIoWriteStringMaxlenProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 23eb3fd9.
- [ ] N2905 `C08SteamAdminFetchCacheBustProof` + `C08SteamAdminFetchImplProof` + `C08SteamAdminFetchUrlProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 290e6e21.
- [ ] N2904 `C08ArcNetProviderConnectClientProof` + `C08ArcNetProviderDiscoverServersProof` — Linux GREEN 2026-12-23 (8 key each). First commit: 26462536.
- [ ] N2906 `C08WorldReloaderBeginProof` + `C08WorldReloaderEndProof` — Linux GREEN 2026-12-23 (8 key each). First commit: f2f8fe56.
- [ ] N2907 `C08CrashHandlerCreateReportProof` + `C08CrashHandlerLogProof` + `C08CrashHandlerHandleProof` + `C08CrashHandlerWriteExceptionProof` — Linux GREEN 2026-12-24 (8 key each). First commit: 062feb5b.
- [ ] N2908 `C08StreamableIncrementalStreamReadBytesProof` + `C08StreamableIncrementalStreamReadSingleProof` — Linux GREEN 2026-12-24 (8 key each). First commit: e06f3a5b.
- [ ] N2909 `C08BeControlInitProof` + `C08BeControlCheckUpdateProof` — Linux GREEN 2026-12-24 (8 key each). First commit: b9c3d76e.
- [ ] N2910 `C08BeControlShowUpdateDialogProof` + `C08BeControlDownloadProof` — Linux GREEN 2026-12-24 (8 key each). First commit: eefd8c16.
- [ ] N2911 `C08NetShowErrorProof` — Linux GREEN 2026-12-24 (8 key). First commit: 8242830d.
- [ ] N2912 `C08UIShowTextInputProof` — Linux GREEN 2026-12-24 (8 key). First commit: fe439db4.
- [ ] N2913 `C08UIUpdateMarginsProof` + `C08UIAddDescTooltipProof` + `C08UIAnnounceDurationProof` + `C08UIHideFollowUpMenuProof` — Linux GREEN 2026-12-27 (8 key each). First commit: 6f82572e.
- [ ] N2914 `C08RendererShowLandingProof` — Linux GREEN 2026-12-27 (8 key). First commit: f7d63b24.
- [ ] N2915 `C08RendererShowLaunchProof` — Linux GREEN 2026-12-27 (8 key). First commit: 6aa631b0.
- [ ] N2916 `C08TypeIoWritePayloadProof` + `C08TypeIoReadPayloadProof` + `C08WeaponHasStatsProof` + `C08WeaponFindTargetProof` + `C08WeaponCheckTargetProof` + `C08WeaponBulletRotationProof` — Linux GREEN 2026-12-27 (8 key each). First commit: d5f4aa7c.
- [ ] N2917 `C08WeaponAddStatsProof` + `C08WeaponFlipProof` + `C08WeaponCopyProof` + `C08WeaponLoadProof` + `C08WeaponToStringProof` — Linux GREEN 2026-12-27 (8 key each). First commit: fbd5be8c.
- [ ] N2918 `C08PointDefenseBulletWeaponFindTargetProof` + `C08PointDefenseBulletWeaponCheckTargetProof` + `C08PointDefenseBulletWeaponHandleBulletProof` + `C08PointDefenseWeaponAddStatsProof` + `C08PointDefenseWeaponFindTargetProof` + `C08PointDefenseWeaponCheckTargetProof` — Linux GREEN 2026-12-27 (8 key each). First commit: c9dc4fa8.
- [ ] N2919 `C08RepairBeamWeaponAddStatsProof` + `C08RepairBeamWeaponLoadProof` + `C08RepairBeamWeaponFindTargetProof` + `C08RepairBeamWeaponCheckTargetProof` + `C08RepairBeamWeaponShootProof` + `C08RepairBeamWeaponInitProof` — Linux GREEN 2026-12-27 (8 key each). First commit: f46d04ff.
- [ ] N2920 `C08BuildWeaponUpdateProof` + `C08MineWeaponUpdateProof` + `C08PointDefenseWeaponShootProof` — Linux GREEN 2026-12-27 (8 key each). First commit: 2718d369.
- [ ] N2921 `C08PlanetDrawProof` + `C08PlanetProjectProof` + `C08StatusEffectDrawTimedProof` + `C08UnitTypeDrawSoftShadowProof` + `C08UnitTypeDrawSoftShadowAlphaProof` — Linux GREEN 2026-12-27 (8 key each). First commit: db7045e4.
- [ ] N2922 `C08PlanetGeneratorGenerateTilesProof` — Linux GREEN 2026-12-27 (8 key). First commit: 3016802f.
- [ ] N2923 `C08MirrorFilterDrawProof` — Linux GREEN 2026-12-27 (8 key). First commit: 3cacd25f.
- [ ] N2924 `C08PlanetDrawCloudsProof` + `C08TeamEntryDisplayExtraProof` + `C08RainWeatherDrawOverProof` + `C08RainWeatherDrawUnderProof` — Linux GREEN 2026-12-27 (8 key each). First commit: db34686c.
- [ ] N2925 `C08RepairBeamWeaponUpdateProof` — Linux GREEN 2026-12-27 (8 key). First commit: dd4f1e2b.
- [ ] N2926 `C08UIShowInfoFadeDurationProof` — Linux GREEN 2026-12-28 (8 key). First commit: a95285ce.
- [ ] N2927 `C08UIShowInfoToastProof` — Linux GREEN 2026-12-28 (8 key). First commit: 3742c26d.
- [ ] N2928 `C08UIShowInfoPopupProof` — Linux GREEN 2026-12-28 (8 key). First commit: 4f1cb80a.
- [ ] N2929 `C08UIShowLabelProof` — Linux GREEN 2026-12-28 (8 key). First commit: 60371e34.
- [ ] N2930 `C08UIShowStartupInfoProof` — Linux GREEN 2026-12-28 (8 key). First commit: d05fc76f.
- [ ] N2931 `C08UIShowExceptionTextProof` — Linux GREEN 2026-12-28 (8 key). First commit: cdaef995.
- [ ] N2932 `C08UIShowTextAlignProof` — Linux GREEN 2026-12-28 (8 key). First commit: 15e5cc78.
- [ ] N2933 `C08UIShowInfoTextProof` — Linux GREEN 2026-12-28 (8 key). First commit: 1ebbd102.
- [ ] N2934 `C08UIShowSmallProof` — Linux GREEN 2026-12-28 (8 key). First commit: 784a012b.
- [ ] N2935 `C08UIShowConfirmProof` — Linux GREEN 2026-12-28 (8 key). First commit: 14fd845a.
- [ ] N2936 `C08UIShowCustomConfirmProof` — Linux GREEN 2026-12-28 (8 key). First commit: 0357326a.
- [ ] N2937 `C08UIShowOkTextProof` — Linux GREEN 2026-12-28 (8 key). First commit: adbdc3f9.
- [ ] N2938 `C08UINewMenuDialogProof` — Linux GREEN 2026-12-28 (8 key). First commit: 04a97493.
- [ ] N2939 `C08UIShowMenuProof` — Linux GREEN 2026-12-28 (8 key). First commit: 1b05f04a.
- [ ] N2940 `C08UIShowFollowUpMenuProof` — Linux GREEN 2026-12-28 (8 key). First commit: 7dbb74da.
- [ ] N2941 `C08UIResizeProof` — Linux GREEN 2026-12-28 (8 key). First commit: 646741b5.
- [ ] N2942 `C08UIUpdateProof` — Linux GREEN 2026-12-28 (8 key). First commit: be025708.
- [ ] N2943 `C08UILoadSyncProof` — Linux GREEN 2026-12-28 (8 key). First commit: 26dad4a2.
- [ ] N2944 `C08UIInitProof` — Linux GREEN 2026-12-28 (8 key). First commit: d8ef5044.
- [ ] N2945 `C08RendererInitProof` — Linux GREEN 2026-12-28 (8 key). First commit: 1684ff84.
- [ ] N2946 `C08RendererTakeMapScreenshotProof` — Linux GREEN 2026-12-28 (8 key). First commit: 0ebd0328.
- [ ] N2947 `C08ControlUpdateProof` — Linux GREEN 2026-12-28 (8 key). First commit: c1849ebf.
- [ ] N2948 `C08RendererUpdateProof` — Linux GREEN 2026-12-29 (8 key). First commit: 16e9bcc9.
- [ ] N2949 `C08RendererDrawBackgroundProof` — Linux GREEN 2026-12-29 (8 key). First commit: c319b7dc.
- [ ] N2950 `C08StatusEffectDrawProof` + `C08UnitTypeDrawTrailProof` + `C08UnitTypeDrawCellProof` + `C08UnitTypeDrawLightProof` — Linux GREEN 2026-12-29 (8 key each). First commit: ba435ef4.
- [ ] N2951 `C08PlanetDrawAtmosphereProof` — Linux GREEN 2026-12-29 (8 key). First commit: 016a138e.
- [ ] N2952 `C08LiquidDrawPuddleProof` + `C08CellLiquidDrawPuddleProof` — Linux GREEN 2026-12-29 (8 key each). First commit: 6a8e906b.
- [ ] N2953 `C08RendererDrawProof` — Linux GREEN 2026-12-29 (8 key). First commit: caa2827d.
- [ ] N2954 `C08PlanetDrawBordersProof` + `C08PlanetDrawSelectionProof` — Linux GREEN 2026-12-29 (8 key each). First commit: 1fb878b7.
- [ ] N2955 `C08BuildWeaponDrawProof` + `C08MineWeaponDrawProof` + `C08RepairBeamWeaponDrawProof` — Linux GREEN 2026-12-29 (8 key each). First commit: fb6c4f71.
- [ ] N2956 `C08WeatherDrawNoiseLayersProof` + `C08WeatherDrawNoiseProof` — Linux GREEN 2026-12-29 (8 key each). First commit: 65a0f9ae.
- [ ] N2957 `C08UnitTypeDrawShieldProof` + `C08UnitTypeDrawShadowProof` + `C08UnitTypeDrawSoftShadowXyProof` — Linux GREEN 2026-12-29 (8 key each). First commit: 02cdd1c8.
- [ ] N2958 `C08PlanetDrawArcProof` + `C08PlanetDrawArcLineProof` — Linux GREEN 2026-12-29 (8 key each). First commit: 9f83b1c0e.
- [ ] N2959 `C08WeatherDrawParticlesProof` — Linux GREEN 2026-12-29 (8 key). First commit: 6617b2f7a.
- [ ] N2960 `C08WeatherDrawRainProof` — Linux GREEN 2026-12-29 (8 key). First commit: 5d39178e6.
- [ ] N2961 `C08WeatherDrawSplashesProof` — Linux GREEN 2026-12-29 (8 key). First commit: eb52be90c.
- [ ] N2962 `C08WeatherDrawOverProof` + `C08WeatherDrawUnderProof` + `C08ParticleWeatherDrawOverProof` + `C08WeatherStateCompDrawProof` — Linux GREEN 2026-12-29 (8 key each). First commit: 7e3388391.
- [ ] N2898 `C08NetHandleClientReceivedProof` + `C08NetHandleServerReceivedProof` — Linux GREEN 2026-12-23 (8 key each). First commit: fa72769e.
- [ ] N2897 `C08NetConnectProof` + `C08NetCloseServerProof` + `C08NetDisconnectProof` + `C08NetSendProof` + `C08NetSendExceptProof` — Linux GREEN 2026-12-23 (8 key each). First commit: abc5df94.
- [ ] N2886 `C08BlocksLoadProof` — Linux GREEN 2026-12-22 (8 key). First commit: c382eaad.
- [ ] N2881 `C08UnitTypeInitProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 40ab4fc1.
- [ ] N2880 `C08ShortChunkSaveVersionReadWorldEntitiesProof` — Linux GREEN 2026-12-22 (8 key each). First commit: f83234ae.
- [ ] N2879 `C08Save12ReadDataPatchesProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 9d466de5.
- [ ] N2878 `C08Save11ReadDataPatchesProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 5b05e4c8.
- [ ] N2877 `C08TypeIOReadObjectFullProof` — Linux GREEN 2026-12-22 (8 key each). First commit: `8d81fd5d`.
- [ ] N2876 `C08TypeIOWriteObjectProof` — Linux GREEN 2026-12-22 (8 key each). First commit: `739cc866`.
- [ ] N2875 `C08JsonIOSerializerMapObjectivesWriteProof`/`C08JsonIOSerializerMapObjectivesReadProof` — Linux GREEN 2026-12-22 (8 key each). First commit: `58fe6a70`.
- [ ] N2874 `C08JsonIOApplyProof` — Linux GREEN 2026-12-22 (8 key each). First commit: `583a9183`.
- [ ] N2870 `C08JsonIOSerializerItemStackWriteProof`/`C08SaveFileReaderReadChunkReadsProof`/`C08SaveFileReaderReadLegacyShortChunkProof`/`C08SaveFileReaderSkipLegacyShortChunkProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 4199eae9.
- [ ] N2869 `C08JsonIOSerializerLiquidReadProof`/`C08JsonIOSerializerItemReadProof`/`C08JsonIOSerializerBlockReadProof`/`C08JsonIOSerializerPlanetReadProof`/`C08JsonIOSerializerUnitTypeReadProof`/`C08JsonIOSerializerUnlockableContentReadProof` — Linux GREEN 2026-12-22 (8 key each). First commit: 7b7ba7dd.
- [ ] N2868 `C08JsonIOWriteValueProof`/`C08JsonIOConvertToStringProof`/`C08JsonIOResolveClassProof`/`C08JsonIOCustomJsonNewInstanceProof`/`C08JsonIOSerializerColorReadProof`/`C08JsonIOSerializerSectorReadProof` — Linux GREEN 2026-12-21 (8 key each). First commit: 58199663.
- [ ] N2867 `C08PacketsConnectGetPriorityProof`/`C08PacketsDisconnectGetPriorityProof`/`C08PacketsAssetStreamIncrementalProof`/`C08PacketsStreamBeginAllowProof`/`C08PacketsStreamChunkAllowProof`/`C08PacketsConnectPacketGetPriorityProof` — Linux GREEN 2026-12-21 (8 key each). First commit: 522f58f3.
- [ ] N2861 `C08JsonIOWriteBytesProof`/`C08JsonIOReadBytesProof`/`C08JsonIOWriteProof`/`C08JsonIOCopyToDestProof`/`C08JsonIOCopyProof`/`C08JsonIOReadStringProof`/`C08JsonIOReadBaseStringProof`/`C08JsonIOPrintProof`/`C08JsonIOClassTagProof`/`C08JsonIOCustomJsonFromJsonProof`/`C08JsonIOCustomJsonFromBaseJsonProof` — Linux GREEN 2026-12-21 (8 key each). First commit: ff21d33c.
  - [ ] N2463 `C07TeamCompareToProof` — Linux GREEN 2026-11-25 ~03:51 (8 key).
    Scene tới Windows theo slice commit `d508da77`. Chưa chạy trên Windows Godot.
  - [ ] N2462 `C07RulesUnitDamageProof` — Linux GREEN 2026-11-25 ~01:20 (8 key).
    Scene tới Windows theo slice commit `7713cfa7`. Chưa chạy trên Windows Godot.
  - [ ] N2461 `C07RulesBuildRadiusProof` — Linux GREEN 2026-11-24 ~23:15 (8 key).
    Scene tới Windows theo slice commit `d0dcac23`. Chưa chạy trên Windows Godot.
  - [ ] N2459 `C07RulesUnitHealthProof` — Linux GREEN 2026-11-24 ~20:30 (8 key).
    Scene tới Windows theo slice commit `9edd36f1`. Chưa chạy trên Windows Godot.
  - [ ] Mọi slice sau này: proof scene mới nào cũng ghi nợ Windows theo mẫu
    trên (ghi rõ commit đưa scene tới Windows).
  - [ ] Agent khác đang test các lỗi fail trên Windows Godot (PR #1 đã merge
    08:31: 101 Godot-dependent methods, baseline 96 pass / 5 fail, sau 5
    fixture repair thì 101/101 cumulative — xem
    `docs/superpowers/reports/2026-11-13-windows-godot-validation.md`).
    Kết quả test tiếp theo của họ cũng báo về đây.
- **Báo hoàn công (khi agent khác test xong):** họ báo lại (qua user hoặc
  PR) từng mục: scene nào, commit nào, chạy trên Windows Godot kết quả
  pass/fail + bằng chứng (log/JSON). Ghi lại vào mục nợ này: đánh dấu `[x]`
  kèm ngày + bằng chứng. Nếu phát hiện lỗi thật (không phải fixture cũ),
  không đóng nợ âm thầm — mở slice/fix mới theo quy trình slice.
- **Không phải nợ:** proof Linux headless (xong trước mỗi lần push); full
  gate chạy không có Godot trên PATH theo thiết kế (các failure Godot-absent
  trong gate là kỳ vọng, không phải nợ test).

## 6. Quy trình slice (bắt buộc, theo `AGENTS.md`)

Đọc design spec + 5 file SSOT + manifest/shards + upstream Java chính xác →
RED tests → GREEN → targeted → neighbours → Godot proof → full gate → report
+ spec + handoff → `git diff --check` → stage đúng file của slice → commit
theo mẫu 3 commit (slice / docs / handoff-hash) → push lên origin main.

Một slice chỉ được push khi **tests + Godot proof + gate đều xanh**. Không
commit/push slice chưa đủ điều kiện.

## 7. Những điều không được hiểu sai

- **Ledger không phải tiến độ tổng.** Ledger chỉ đếm slice đã đăng ký
  (`Done 1600 / Not done 0` không liệt kê phương thức upstream chưa di cư).
  **Không tính % parity từ số file parse, số test hoặc số slice** (backlog
  cấm điều này). Muốn ước lượng phần còn lại thì phải chạy inventory C08:
  quét lại 5.390 hàm null-body, phân loại source-empty / deferred / việc
  thật — làm sau N2150 hoặc khi user yêu cầu, không làm giữa slice.
- **Game giữ nguyên như nó vốn có.** Chỉ sửa proof/test harness để proof
  không fail về mặt kỹ thuật/code; không bao giờ đụng gameplay.
- **Báo cáo 15 phút 1 lần** bằng tiếng Việt, ngắn gọn, số liệu đã kiểm chứng.
  Khi không có thay đổi thì báo ngắn gọn là không có thay đổi, đừng bịa tiến
  độ.
- **Port 7777:** không chạy proof scene song song với gate hay với agent
  khác đang dùng Godot; check port trống trước mỗi proof run. Port bận sẽ
  in `ERROR:` vào output scene và làm fail proof test — đó là lỗi môi
  trường, không phải lỗi code.
- **VM restart xóa javalang** (cài system-wide, `/usr/local` là tmpfs):
  sau restart phải cài lại (`pip install --break-system-packages -r
  tools/mindustry_godot_transpiler/requirements.txt` từ repo root) trước mọi
  gate.
- **Gate chỉ launch từ main thread** (backgrounded `&&` chain, `setsid
  nohup`): gate launch từ worker/cron session **chết khi session end** (đã
  xảy ra ở N2146, N2147, N2149). Sau khi launch, ghi PID + attempt vào
  handoff ngay.
- **Không stage:** `*.gd.uid`, `godot-mindustry/project.godot`,
  `arc-upstream/`, `mindustry-upstream/`, proof `.json`, gate logs
  (`full-suite-*.log`, `targeted-env-fix.log`). Không bao giờ `git add .`.
- **Browser login dùng Chrome của user**, không dùng in-app browser.
- **Worker/cron báo cáo có thể sai hoặc cũ** so với trạng thái live: luôn
  kiểm chứng số liệu quyết định (ps, log tail/mtime, git log/status, SSOT,
  proof JSON, FAIL/ERROR counts) trên worktree thật trước khi báo cáo.

## 8. Đọc trước khi làm

- Tài liệu này (`docs/superpowers/GOAL.md`).
- `AGENTS.md` (house rules).
- Design spec:
  `docs/superpowers/specs/2026-06-23-mindustry-godot-gdscript-transpiler-design.md`.
- Backlog: `docs/superpowers/handoffs/2026-11-02-mindustry-completion-backlog.md`.
- Handoff mới nhất trong `docs/superpowers/handoffs/` (mục "Next" + "Deferred").
- 5 file SSOT + manifest `source_ssot_modules.json` + shards
  (`godot-mindustry/src/generated/`).
- Upstream Java chính xác trong `mindustry-upstream/` (không đoán tên,
  default, hay công thức).
