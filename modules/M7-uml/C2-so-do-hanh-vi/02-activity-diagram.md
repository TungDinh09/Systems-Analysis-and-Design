# Sơ đồ hoạt động (Activity Diagram)

> **M7 · Chương 2 · Khái niệm 2/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Activity Diagram cho quy trình (M5)](../../M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/03-activity-diagram-quy-trinh.md)
> [⬅️ Use Case Diagram](01-use-case-diagram.md) · [➡️ State Machine Diagram](03-state-machine-diagram.md)

## 1. Mục tiêu học tập
- Nắm đầy đủ ký pháp Activity Diagram UML 2.5.1, kể cả phần nâng cao.
- Phân biệt luồng điều khiển và luồng đối tượng; các loại nút kết thúc.
- Biết khi nào dùng Activity so với Sequence và State Machine.

## 2. Bối cảnh
[M5](../../M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/03-activity-diagram-quy-trinh.md) dùng Activity Diagram để mô hình hóa quy trình và luồng use case. Ở đây ta hoàn thiện **bộ ký pháp** theo chuẩn, để đọc được sơ đồ của người khác và vẽ đúng ở mức thiết kế.

## 3. Khái niệm cốt lõi
**Biểu diễn:** một **hoạt động (activity)** dưới dạng đồ thị các **nút** (hành động, điều khiển, đối tượng) nối bằng **cạnh** (luồng điều khiển, luồng đối tượng); ngữ nghĩa **token**.
**Mục đích:** mô hình hóa quy trình nghiệp vụ, luồng use case, thuật toán, luồng dữ liệu giữa các bước.

**Bộ ký pháp đầy đủ:**
| Nhóm | Phần tử | Ký pháp |
|---|---|---|
| Hành động | Action | Chữ nhật bo góc |
| | Call behavior action | Có biểu tượng cây đinh ba (gọi hoạt động con) |
| | Send signal / Accept event | Hình ngũ giác lồi / lõm |
| | Accept time event | Hình đồng hồ cát |
| Điều khiển | Initial node | Chấm đen |
| | Activity final | Chấm đen trong vòng – kết thúc **toàn bộ** hoạt động |
| | Flow final | Vòng có dấu X – kết thúc **một luồng**, luồng khác vẫn chạy |
| | Decision / Merge | Hình thoi |
| | Fork / Join | Thanh đậm |
| Đối tượng | Object node | Chữ nhật, có thể ghi trạng thái `[AwaitingOtp]` |
| | Pin | Ô vuông nhỏ trên action (đầu vào/ra) |
| Cấu trúc | Partition | Làn |
| | Interruptible region | Khung nét đứt bo góc + cạnh tia chớp |
| | Expansion region [Mở rộng] | Xử lý từng phần tử của tập |

## 4. Nguyên lý hoạt động
- **Token điều khiển** chạy theo cạnh; action bắt đầu khi có token ở mọi cạnh vào.
- **Token đối tượng** mang dữ liệu qua object node/pin → Activity có thể biểu diễn cả **luồng dữ liệu** (gần DFD).
- **Join** chờ mọi nhánh; **merge** chỉ gộp, không chờ.
- **Interruptible region:** khi sự kiện ngắt xảy ra, mọi token trong vùng bị hủy và luồng đi theo cạnh ngắt.

## 5. Phân loại mức dùng
| Mức | Ví dụ |
|---|---|
| Quy trình nghiệp vụ | Quy trình chuyển giao |
| Use case | UC-04 |
| Thao tác | Thuật toán che dữ liệu (2.3) |

## 6. Minh họa: chờ OTP với vùng ngắt và sự kiện thời gian (UC-10)
```mermaid
flowchart TB
    S((" ")) --> A["Gửi yêu cầu OTP"]
    A --> O["OtpChallenge<br/>[Issued]"]
    O --> R
    subgraph IR["Vùng có thể ngắt (interruptible region)"]
        R["⟩ Nhận mã OTP<br/>(accept event)"] --> V["Kiểm tra mã"]
        V --> D{" "}
        D -->|"[sai và < 3 lần]"| R
    end
    T["⌛ 5 phút trôi qua<br/>(time event)"] -.->|"⚡ ngắt"| X["Đánh dấu Expired"]
    D -->|"[đúng]"| OK["Đánh dấu Verified"]
    D -->|"[sai lần thứ 3]"| F["Đánh dấu Failed"]
    OK --> E((("●")))
    F --> E
    X --> E
```
**Cách đọc:** khung là **vùng có thể ngắt**: trong lúc chờ và kiểm tra mã, nếu **sự kiện thời gian** "5 phút" xảy ra thì mọi việc trong vùng bị hủy và luồng đi theo cạnh ngắt ⚡ tới "Expired". Khối "OtpChallenge [Issued]" là **nút đối tượng** kèm trạng thái. Mermaid không có ký hiệu activity chuẩn (ngũ giác, đồng hồ cát, tia chớp) – đây là bản xấp xỉ dùng biểu tượng. So với [flowchart xác thực OTP](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/02-flowchart.md): flowchart phải kiểm tra "quá 5 phút?" mỗi lần nhập; Activity diễn đạt đúng hơn – hết giờ là **sự kiện** có thể xảy ra bất kỳ lúc nào, kể cả khi khách không nhập gì.

## 7. Ứng dụng
- Luồng use case phức tạp, có song song và ngắt.
- Đặc tả thuật toán ở mức thiết kế.
- Kết hợp luồng điều khiển và luồng dữ liệu trong một sơ đồ.

## 8. So sánh
| Câu hỏi | Sơ đồ |
|---|---|
| Các **việc** được làm theo thứ tự nào? | **Activity** |
| Các **đối tượng** gửi thông điệp cho nhau theo thứ tự nào? | Sequence |
| Một **đối tượng** đi qua những trạng thái nào? | State Machine |

## 9. Lỗi tư duy phổ biến
- **Dùng activity final khi chỉ muốn kết thúc một nhánh song song** – sẽ giết các nhánh khác; dùng flow final.
- **Merge thay cho join** sau fork → hành động sau chạy nhiều lần.
- **Mô hình hóa thời gian chờ bằng vòng lặp kiểm tra** thay vì time event.
- **Nhồi quá nhiều chi tiết** – tách bằng call behavior action.

## 10. Tóm tắt
- Activity Diagram: hành động, điều khiển (initial, final, flow final, decision/merge, fork/join), đối tượng (object node, pin), partition, vùng ngắt.
- Ngữ nghĩa token; biểu diễn được cả điều khiển lẫn dữ liệu.
- Dùng khi câu hỏi là "việc gì theo thứ tự nào".

**Kỹ năng thực hành cần đạt:** vẽ Activity Diagram có fork/join, flow final và vùng ngắt với sự kiện thời gian.

## 11. Kiến thức liên quan
- Tiếp theo: [State Machine Diagram](03-state-machine-diagram.md).
- [Interaction Overview Diagram](../C3-so-do-tuong-tac/03-interaction-overview-diagram.md) – biến thể Activity với nút là tương tác.
- Nguồn: OMG (2017). *UML 2.5.1* §15–16; Fowler (2003) ch. 11; Bock, C. (2003–2004). UML 2 Activity and Action Models (loạt bài). *Journal of Object Technology*.

---
[⬅️ Use Case Diagram](01-use-case-diagram.md) · [➡️ State Machine Diagram](03-state-machine-diagram.md)
