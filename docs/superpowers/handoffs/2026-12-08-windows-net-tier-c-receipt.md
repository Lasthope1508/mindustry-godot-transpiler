# Windows xác nhận nhận cụm net Tier C

Đối chiếu bàn giao `2026-12-08-c08-net-tier-c-transfer.md` tại main
`c60060a6696d4b1c977022a6323827a2af1f7e2a`.

Line Windows nhận **các method Tier C chưa port của mindustry.net**, dùng
N3000+, ngoài backlog gameplay đã nhận. Không nhận method Tier A/B đã port
hoặc đã được VM giữ slot; không lấy toàn bộ method còn lại chỉ theo tên class.

Bảng bàn giao cộng đúng 62 method thuộc 17 owner, nhưng chưa có danh sách
signature tương ứng trong tài liệu đó. Số 62 là số lượng inventory phía giao,
chưa phải 62 task đã FREE-check, cấp số hoặc được tính hoàn thành ở Windows.
Từng signature phải được đối chiếu source/ledger/registry và reservation trước
khi cấp N. Không tự suy ra signature còn mơ hồ từ số lượng theo class.

Điều khoản giữ VM Tier A/B là ngoại lệ cụ thể cho câu “nguyên class không
xẻ đôi”: việc nhận này theo method Tier C. Nếu hai tầng cùng nằm trong một
file GD hoặc emitter dùng chung, phải đối chiếu phần đang làm trước khi sửa;
không sửa resource ngoài của VM chỉ để triển khai nested class Windows.

Các owner/reservation được giữ:

- N2602: Packet.allow/getPriority và Streamable.getPriority/allow/incremental.
  GOAL có Linux GREEN; không tạo nợ Windows chỉ vì prose lịch sử còn ghi chờ.
- StreamBuilder.progress/isDone là spare C8-26 của VM, không nhận lại.
- C8-26 A6–A11 và C8-27 A2/A4 tiếp tục thuộc VM theo bàn giao; kiểm signature
  trước mỗi lần triển khai cạnh các slot này.

Cụm `Administration` gồm đúng 5 method sau (đối chiếu
`mindustry-upstream/core/src/mindustry/net/Administration.java` với ledger):

- `Administration.banPlayerIP(String ip)`
- `Administration.banPlayerID(String id)`
- `Administration.unbanPlayerIP(String ip)`
- `Administration.unbanPlayerID(String id)`
- `Administration.forceSave()`

`Administration.banPlayer(String uuid)` là wrapper gọi `banPlayerID` rồi
`banPlayerIP`, nên không tính là method thứ năm của inventory Tier C.

Đây là danh sách tên để chốt ranh giới bàn giao; chưa cấp N, chưa claim
FREE/PASS/credit. Các method này giữ nguyên event/save side effects của Java
khi được triển khai ở line Windows.

Cụm `PlayerAction` riêng gồm hai overload `set(Player,ActionType,Tile/Unit)`
và `reset()`. Chưa cấp N, chưa claim FREE/PASS/credit. Mỗi setter chỉ ghi ba
field của nó và trả cùng receiver; `reset` chỉ xóa các field được Java chỉ
định, không tự xóa rotation/payload/unitIDs và các field khác mà source giữ
lại.

Ưu tiên trước mắt vẫn là đóng batch Windows N3018–N3022 qua mirror/full gate
0F/0E rồi publish. Receipt này xác nhận quyền sở hữu công việc, không xác nhận
đã triển khai networking hoặc đã hoàn tất 62 method.
