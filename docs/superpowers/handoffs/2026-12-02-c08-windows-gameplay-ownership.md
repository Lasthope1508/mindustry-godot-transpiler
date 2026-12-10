# C08 gameplay — Windows nhận việc (2026-12-02)

User trực tiếp giao line Windows nhận cụm gameplay và yêu cầu hoàn tất tới đâu
publish tới đó, tránh dẫm chân agent khác. Line Windows xác nhận nhận việc.
Đây là mở scope implementation của chat kiểm định Windows; hợp đồng kiểm định
vẫn áp dụng cho các lượt audit, không cấm phần implementation mới user đã giao.

## Ranh giới

- Nhận backlog gameplay trong §7 của kế hoạch C08: `world`, `entities`, `ai`,
  `logic`, `game`, `input`; inventory baseline 3.481 method = 2.433 real-work
  + 1.048 accessor. Đây không phải số slice hay số còn lại đã kiểm lại hôm nay.
- Giữ nguyên ownership class/family đã có: Turret, BurstDrill, Radar, Game,
  BuildTurret và các file lớp đang thuộc VM không tự chuyển sang Windows.
  Ưu tiên class gameplay độc lập, chưa có owner/slice hiện hành; việc trùng
  class cũ phải có bàn giao cụ thể trước khi làm. Core/data thuộc VM.
- N3000+ cho Windows; kiểm ledger, registry, exact_exprs, deferred, log,
  branch remote, draft và process local trước khi cấp số. Draft không có số N.
- Một slice implementation tại một thời điểm trên line Windows. Chỉ research
  read-only được song song; không cho agent research chạy Godot/gate.
- Shared SSOT được sửa trong checkout riêng, không đụng checkout/tiến trình
  agent khác. Chỉ publish trên codex branch. Refresh main trước tích hợp;
  nếu main đã đổi SSOT thì áp dụng lại đăng ký của mình lên main mới và rerun
  checks ảnh hưởng; không ghi đè snapshot SSOT cũ lên thay đổi của line khác.
  Xung đột không phân giải chắc chắn được thì giữ pending, không overwrite.

## Tiêu chuẩn từng slice

Đọc Java pin + design/GOAL + SSOT và shards; RED trước; minimal GREEN;
verify đăng ký, targeted, proof Godot thật trên Linux HOẶC Windows, wiring,
full JSON/Python gate theo shard; ghi rõ baseline và lỗi mới. Không hạ assertion.
Sửa đúng class và stage allowlist, giữ noise/import/UID/upstream. Chỉ commit,
push và merge slice đạt; không báo GREEN khi gate/proof còn lỗi chưa giải thích.
Mỗi slice hoàn tất có report/evidence và cập nhật checkpoint để tiếp nối.

Chưa nhận phần presentation/platform đang gác C11, không tự nhập migration
branch hay PR của agent khác. Lịch tự động vẫn PAUSED cho tới khi user đổi lịch.

## Trạng thái khởi động

Base main `bac3bdd6d7b81211d997ad1e1fc4ca36bc7250fd`. Đang rà class độc lập
và kiểm số N trước slice đầu. Ownership này không tuyên bố 3.481 method đã
được port hoặc mọi class của gameplay đã trống owner.

## Increment N3000

BuildPlan.samePos + copy pure state semantics implemented and validated on Windows.
Final targeted 4/4 and wiring 32/32 pass; full gate 7313 tests, two confirmed
pre-existing failures (C05 and Windows audit ordering), zero errors and zero new failures. Generated/live
dispatch is deferred; this is not complete BuildPlan or gameplay parity.
See `../reports/2026-12-02-c08-build-plan-copy.md`. Next independent research
is ColorMapper.get/load, not yet allocated or implemented.

Integration refresh preserves main N2569-N2571. Affected rerun 4464 tests
retains only the two base REDs; final delta targeted+wiring 40/40 and complete
SSOT linkage pass. See the report for tested main SHAs; no full-gate claim
is transferred from the original snapshot to the final integration tree.

## Increment N3001

ColorMapper.get/load state helpers implemented with source-backed ordered block/color
rows, retained map/block identity, present-null lookup and final opaque-black override.
Targeted 4/4, MCP all 19 flags/errors empty and wiring 32/32+250 subtests pass.
Full gate 7333 tests retains the two confirmed baseline REDs, with zero errors
and zero new failures. Generated dispatch/live bootstrap remain deferred.
See `../reports/2026-12-03-c08-color-mapper.md`. StatusEntry.set draft is ready
for independent ownership checks and allocation; no N assigned by that draft.

N3001 integration preserves main N2573. Affected 4476-test rerun retains only
the two confirmed baseline REDs, zero errors/skips/new failures; complete
SSOT validation passes. Exact tested contexts are in the N3001 report.

## Increment N3002

StatusEntry.set state helper implemented: exact receiver/effect identity, nullable
effect, unchanged time and eight untouched fields/extensions. Targeted4/4,
Windows Godot MCP19/19/errors empty and wiring32/32+250 subtests pass.
Full gate 7341 tests retains only two confirmed baseline REDs, with
zero errors/skips/new failures. Generated/live status lifecycle is deferred.
See `../reports/2026-12-03-c08-status-entry-set.md`. BuildPlan.set and
EntityGroup accessor research is ready, unallocated here.

N3002 integration preserves refreshed main `ee4032845d9f072d27343bdb82cd6ea0bcd06a89`.
Affected rerun: 4496 tests; only the two existing baseline REDs, zero
errors/skips/new failures. Exact contexts and totals are in the N3002 report.

## Increment N3003

BuildPlan.set state helper implemented: same receiver/selected-block identity,
nullable rotation retention, reuse of N1360 and seven untouched fields/extensions.
Targeted own4/4 and N3000 neighbor4/4, Windows MCP16/16/errors empty,
wiring32/32+250 subtests pass. Full gate 7353 tests retains only
two confirmed baseline REDs, zero errors/skips/new failures. Generated/live
plan lifecycle deferred; see `../reports/2026-12-03-c08-build-plan-set.md`.
EntityGroup accessor research is ready, unallocated here.

N3003 integration preserves refreshed main `51deb793371c32cb7a6d7aab5d18f14b961b3a61`.
Affected rerun: 4492 tests; only the two existing baseline REDs, zero
errors/skips/new failures. Exact contexts and totals are in the N3003 report.

## Increment N3004

EntityGroup.mappingEnabled/isEmpty/size projection helpers implemented. Parent targeted and wiring32/32+250 subtests pass; native Windows MCP17/17, errors empty. Full gate7373 retains only the same two baseline failures, no errors/skips/new failures. Generated/live lifecycle deferred. See `../reports/2026-12-04-c08-entity-group-accessors.md`. Following useTree draft ready for independent allocation. Schedule remains paused.

N3004 integration preserves refreshed main `8507099bec8695d3ac8a7130e2b9f9c6b3017900`.
Affected rerun: 4422 tests; only the two existing baseline REDs, zero
errors/skips/new failures. Exact contexts and totals are in the N3004 report.

## Increment N3005

EntityGroup.useTree nullable-reference helper implemented. Parent targeted and wiring32/32+250 subtests pass; native Windows MCP11/11, errors empty. Full gate7381 retains only the same two baseline failures, no errors/skips/new failures. Generated/live lifecycle deferred. See `../reports/2026-12-04-c08-entity-group-use-tree.md`. Following shared static ID-counter and UnitCommand.getContentType drafts ready for independent checks/allocation. Schedule remains paused.

## Increment N3006

EntityGroup.nextId/checkNextId shared static-state helpers implemented with exact int32 arithmetic and native void mutation. Parent targeted and wiring32/32+250 subtests pass; native Windows MCP23/23, errors empty. Full gate7385 retains only the same two baseline failures, no errors/skips/new failures. Generated/live lifecycle deferred. See `../reports/2026-12-04-c08-entity-group-id-counter.md`. Following UnitCommand.getContentType draft ready for independent checks/allocation; further entities/ai research is prepared separately. Schedule remains paused.

N3006 integration preserves refreshed main `04815ef0a2709f12449ecda80bebaec59e9e2064`.
Affected rerun: 4520 tests; only the two existing baseline REDs, zero
errors/skips/new failures. Exact contexts and totals are in the N3006 report.

N3006 integration preserves refreshed main `c5981934d5e6c9a801d091b178e420a0ef4de259`.
Affected rerun: 3472 tests; only the two existing baseline REDs, zero
errors/skips/new failures. Exact contexts and totals are in the N3006 report.

## Increment N3007

UnitCommand/UnitStance.getContentType exact qualified enum-return helpers implemented. Parent targeted and wiring32/32+250 subtests pass; native Windows MCP11/11, errors empty. Full gate7421 retains only the same two baseline REDs, no errors/skips/new failures. Generated/live dispatch, constructors and lifecycle remain open; this is not whole-class or backlog completion. See `../reports/2026-12-04-c08-ai-content-types.md`. Next priority is generated UnitCommand/UnitStance wrapper closure using the N3007 canonical helpers, with explicit return-shape verification and fresh ownership checks; then BuildPlan real fields/defaults/copy research. Schedule remains paused.

N3007 integration preserves refreshed main `582e0b07de07752ca6871871eec33a838e187f82`.
Affected rerun: 3504 tests; only the two existing baseline REDs, zero
errors/skips/new failures. Exact contexts and totals are in the N3007 report.

## Increment N3008

Two real generated AI entrypoints wired through existing N3007 canonical helpers; zero additional method credit. Targeted 20/20, wiring 32/32 + 250, actual GUI/MCP: 11 flags and full gate 7456 complete with only two unchanged baseline REDs, no errors/skips/new failures. Nine current-candidate GUI scenes pass 143 flags. Original GUI metadata correction is documented without rewriting archives. See `../reports/2026-12-05-c08-ai-content-types-generated.md`. The archived six-class census identifies 14 existing helper methods, 2 generated bindings and 12 null generated stubs on this snapshot; these counts do not describe the entire 3,481-method baseline. Next priority: actual generated BuildPlan receiver fields/defaults and copy integration; samePos null failure boundary remains unresolved. StatusEntry allocation/set and EntityGroup class-static ID bindings follow after fresh source/ownership checks. Schedule paused.

N3008 integration preserves main `6e2903ca0c64e5692da4e825e20ef193febf2f32`; affected3539 tests retain exactly the two baseline REDs, zero errors/skips/new failures. See report for exact scope and contexts.

## Increment N3009

Actual generated BuildPlan receiver/default allocation and copy binding reuse N3000, zero extra source-method credit. Twelve actual properties, exact nine assignments, base allocation for subclass receivers and shared references are proved. Targeted 22/22, wiring 32/32 + 250 subtests, actual GUI/MCP 19 flags; frozen full gate 7490 retains exactly two unchanged baseline REDs, zero errors/skips/new failures. samePos/set/parameterized constructors and live callers remain open. See `../reports/2026-12-05-c08-build-plan-generated-copy.md`. Next source-backed receiver work: StatusEntry allocation/set reuse N3002 after fresh ownership/source checks, no N allocated here. Schedule paused.

N3009 integration preserves main `0e570fc80560fc1023855055305ecb8f42b244f5`; affected3561 tests retain exactly the two baseline REDs, zero errors/skips/new failures. See report for exact scope and contexts.

## Windows baseline repair follow-up

Canonical audit ordering and C05 fixture setup are repaired without new source-method or slice credit. Full frozen gate 7511 PASS, zero failures/errors/skips; actual Windows GUI/MCP five scenes / 156 flags PASS, runtime errors empty. Original and producer-only RED plus the bridge adapter failure are preserved. Historical N3008/N3009 counts retain their original tested snapshots. See `../reports/2026-12-05-windows-audit-ordering-c05-fixture.md`. StatusEntry / EntityGroup generated receiver work remains next; no number allocated here. Broad gameplay scope remains open; schedule paused.

Windows baseline repair integration preserves main `b37c506005b20cbbb1e4d29ce099e3164467cafd`; affected3377/17modules PASS with failures/errors/skips0. Original full7511 and native156 retain their original snapshots. No new method/slice credit; N2588 actual Linux PASS accepted without duplicate Windows proof. See repair report.

Baseline repair now preserves N2589 main `89628c04be9c70bc7956a4fa7e2465e8776eab6b`: delta23 PASS plus catalog/JSON checks; five Linux Map proofs accepted without duplication. Prior full7511/integration3377/native156 keep their original snapshots. See baseline repair report.

Baseline repair now preserves N2590 main `c8a0c01dfb1d10f64938ec5ff976c3c9fbe79364`: delta35 PASS plus catalog/JSON checks; nine Linux Map proofs accepted without duplication. Prior full7511/integration3377/native156 keep their original snapshots. See baseline repair report.

## Increment N3010

Actual generated StatusEntry ten-field/default allocation and return-self setter binding reuse N3002, zero new method credit. Targeted24, wiring32+250, actual Windows GUI/MCP23 and full7558 PASS, failures/errors/skips0. Existing helper/API/schema remain unchanged. Pools/StatusComp/live status lifecycle is open. See `../reports/2026-12-06-c08-status-entry-generated.md`. Next: generated EntityGroup static-ID binding of N3006 after fresh ownership/source/allocation checks; no N allocated there. Schedule PAUSED; manual gameplay goal remains active.

N3010 integration on main `ba65e3357d9d2fff08d4a26995bbb2c87086de00`: selected28 static +six canonical validators PASS, errors/failures/skips0. Original full7558/native23 evidence remains bound to original base832d4b1e9; accepted N2591 Linux five scenes is unchanged. No full7578/integrated-native claim. Canonical ledger entries2038, zero extra N3010 method credit.

## Increment N3011

Actual generated EntityGroup base-script static lastId and typed nextId/checkNextId entrypoints reuse unchanged N3006, zero extra method credit. GUI/MCP22, targeted24 composed, wiring32+250 and original full7585 PASS, failures/errors/skips0. Constructors/instance state/EntityComp/live lifecycle remain open. See `../reports/2026-12-06-c08-entity-group-generated-static-id.md`. Next: direct generated gameplay behavior with source-backed receiver prerequisites after fresh ownership/source checks; no next N allocated. Broad gameplay goal active; schedule PAUSED.

N3011 integration on main `6fa907dcae5e52f4b4519b00745bb75868f07c65`: selected40 static +six canonical validators PASS, failures/errors/skips0. Original full7585/base65092899e/nativeGUI22 evidence retains its original context; existing N2592 Linux six-scene/eight-key and N2593 three-scene/eight-key attestations accepted. No full7621/integrated-native claim. Canonical ledger2041; zero extra source-method credit. Separate N2593 getSectorSize binary32 source-analysis finding remains pending VM implementation review (Java2 versus GD0 at exactradius5368709/2^34,scale3200); NOT native RED, no OS debt. Existing Linux passed vectors remain scoped evidence; selected40+six validators do not imply blanket N2593 numeric GREEN. Finding and exacthash are archived inside integration ZIP; this PR covers own N3011 only.


## Increment N3012

Actual generated Block.offset storage prerequisite0credit and BuildPlan.drawx/drawy2methods. Full7629/176chunks zero failures/errors/skips, GUI/MCP56 errors0/stopped, targeted146 (110 legacy Block), wiring32+250/sixvalidators PASS. Initial full2400/10errors, exact failed sources, route-regression RED/GREEN, fixture/infrastructure failures and true rounding-sensitivity RED retained. Fresh full starts zero old cache; native proof reused only by exact generated/proof byte identity. Canonical12924/2042/2078/3898; old entries/order preserved. See `../reports/2026-12-06-c08-build-plan-generated-position.md`. Next: getX/getY same-receiver virtual dispatch after fresh source/ownership/main checks; no next N allocated. Constructors/live callers/wider gameplay remain open; schedule PAUSED.

N3012 additive integration on main `d9947463e67673f86d45eb6e69ec9e6362d2d53d`: selected188 static (110 legacy +30 own/neighbor +48 incoming) and six canonical validators PASS, errors/failures/skips0; source context4,729 files unchanged. Measured census7,693 is not a full7,693 claim. Original full7,629/basec505/nativeGUI56 and initial fullRED2400/10errors remain separate. Incoming N2594/N2595/N2596/N2597 Linux attestations accepted; no duplicate OS run. Canonical12967/2046/2098/3925; only two N3012 source methods credited. Constructors/getX/getY/live callers/wider gameplay and inherited VM numeric review remain open.

## Published batch and integration candidate N3018–N3022 (2026-12-10)

Five previously unclaimed actual source methods; N734 dependency integrations
retain zero duplicate credit. Accepted main86aa source a33b3b49e was published
at b2bbe539b in own draft PR #52. The new frozen candidate `2cb23265e18ca2770161a33287263756c452bcc2`
integrates main `46d47f999468d73b6ef6b5a804dbbcf1fb3603fa` and passes **9,669/9,669 tests in
197 chunks, 0 failures/errors/skips**, with all **6,739 frozen files unchanged**
and the separate **805-resource mirror** passing. Matching native GUI/MCP
evidence remains **628 cases / 115 true flags**; source credits [1,1,0,1,2].
This documentation/evidence update prepares publication; actual publication
head is recorded by PR #52. Remote main at terminal audit was `04c2f471b7e272577c5244cf946df8552aa1ae8d`. That newer main is outside this gate claim; integration and matching validation remain required before merge. This does not close the 3,481-method
gameplay scope or accepted net Tier C work. Schedule remains PAUSED; manual
work continues. See `../reports/2026-12-08-windows-n3018-n3022-final-batch.md`.
