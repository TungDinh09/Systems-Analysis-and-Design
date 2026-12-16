# Cấu trúc tĩnh và hành vi động (Static Structure and Dynamic Behavior)

> **M1 · Chương 2 · Khái niệm 4/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống](../C1-he-thong-ranh-gioi-ipo/01-he-thong-system.md), [IPO](../C1-he-thong-ranh-gioi-ipo/07-ipo.md)
> [⬅️ Hệ thống mở và đóng](03-he-thong-mo-dong-open-closed.md) · [➡️ Chương 3](../C3-vi-tri-cua-sad/00-tong-quan.md)

## 1. Mục tiêu học tập
- Phân biệt hai góc nhìn cơ bản về hệ thống: cấu trúc tĩnh và hành vi động.
- Nhận ra ba dạng hành vi động: luồng, tương tác, trạng thái.
- Xếp mọi loại sơ đồ trong giáo trình vào đúng góc nhìn.
- Hiểu vì sao một hệ thống cần cả hai góc nhìn và chúng phải nhất quán.

## 2. Bối cảnh
Khi mô tả một ngôi nhà, kiến trúc sư vẽ **bản vẽ mặt bằng** (phòng nào ở đâu, nối với nhau thế nào) và mô tả **cách sử dụng** (người đi từ cửa vào phòng khách, ra bếp…). Hai thứ trả lời hai câu hỏi khác nhau. Hệ thống thông tin cũng vậy, và **mọi ngôn ngữ mô hình hóa** – từ DFD, ERD đến UML – đều chia sơ đồ theo hai góc nhìn này. Đây là chìa khóa để chọn sơ đồ đúng.

## 3. Khái niệm cốt lõi
- **Cấu trúc tĩnh (Static Structure):** hệ thống **gồm những gì** và chúng **liên kết** với nhau ra sao, **không xét thời gian**. Như một bức ảnh chụp.
- **Hành vi động (Dynamic Behavior):** hệ thống **thay đổi, phản ứng và vận hành theo thời gian** ra sao: cái gì xảy ra trước, sau, trong điều kiện nào. Như một đoạn phim.

**Hình ảnh trực giác:** bản đồ đường phố là cấu trúc tĩnh; lộ trình xe buýt và lịch chạy là hành vi động. Cùng một thành phố, hai góc nhìn.

**Mô hình tư duy – hai câu hỏi:**
- "**Có những gì, nối với nhau thế nào?**" → cấu trúc tĩnh.
- "**Điều gì xảy ra, khi nào, theo thứ tự nào?**" → hành vi động.

## 4. Nguyên lý hoạt động
**Nguyên lý bổ sung:** cấu trúc là **sân khấu và diễn viên**; hành vi là **vở kịch**. Không có cấu trúc thì hành vi không có chỗ diễn ra; không có hành vi thì cấu trúc chỉ là đồ vật nằm im.

**Nguyên lý nhất quán:** mọi thứ xuất hiện trong hành vi phải tồn tại trong cấu trúc. Nếu Sequence Diagram cho thấy `Transaction Service` gửi thông điệp tới `Fraud Detection`, thì sơ đồ cấu trúc phải có hai khối đó và một liên kết giữa chúng. Đây là cơ sở của việc [kiểm tra nhất quán](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md).

**Ba dạng hành vi động** (đây là cách phân chia giúp chọn sơ đồ):

| Dạng | Câu hỏi | Ví dụ BankAssist |
|---|---|---|
| **Luồng (flow)** | Các bước/hoạt động nối tiếp thế nào? | Các bước của quy trình chuyển tiền |
| **Tương tác (interaction)** | Các phần trao đổi thông điệp với nhau theo thứ tự nào? | Backend gọi Transaction Service, rồi Fraud Detection, rồi Core Banking |
| **Trạng thái (state)** | Một đối tượng thay đổi tình trạng ra sao theo sự kiện? | `TransactionRequest` từ `Draft` → `AwaitingOtp` → `Completed` |

## 5. Phân loại sơ đồ theo góc nhìn
Bảng này là "bản đồ chọn sơ đồ" của toàn giáo trình:

| Góc nhìn | Sơ đồ | Module |
|---|---|---|
| **Cấu trúc tĩnh** | Sơ đồ phân rã chức năng (FDD), Hierarchy Chart | M2 |
| | ERD | M6 |
| | UML Class, Object, Component, Package, Deployment, Composite Structure, Profile | M7 |
| | C4 Context, Container, Component | M8 |
| **Động – luồng** | Flowchart, BPMN, UML Activity, Swimlane | M5, M7 |
| **Động – tương tác** | UML Sequence, Communication, Interaction Overview, Timing | M7 |
| **Động – trạng thái** | UML State Machine | M7 |
| **Luồng dữ liệu** (đặc biệt) | DFD: cho thấy dữ liệu di chuyển nhưng **không** có thứ tự thời gian | M5 |
| **Logic quyết định** | Decision Tree, Decision Table: quy tắc, không có thời gian | M5 |

DFD là trường hợp đặc biệt: nó mô tả **luồng dữ liệu** (có tính động) nhưng không có thứ tự hay điều kiện (giống tĩnh). Nhiều giáo trình xếp DFD vào nhóm "mô hình quy trình" riêng.

## 6. Minh họa: BankAssist từ hai góc nhìn
**Cấu trúc tĩnh** – các thực thể và quan hệ (chi tiết ở [M6](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/00-tong-quan.md)):
```mermaid
erDiagram
    Conversation ||--o{ TransactionRequest : "phát sinh"
    TransactionRequest ||--o{ OtpChallenge : "có"
```
**Hành vi động – trạng thái** của `TransactionRequest` (chi tiết ở [State Machine](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md)):
```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> RiskChecking : khách xác nhận
    RiskChecking --> AwaitingOtp : rủi ro chấp nhận được
    RiskChecking --> Rejected : rủi ro cao
    AwaitingOtp --> Submitted : OTP đúng
    AwaitingOtp --> Cancelled : sai 3 lần hoặc hết hạn
    Submitted --> Completed : Core Banking xác nhận
    Submitted --> Failed : Core Banking báo lỗi
```
**Cách đọc:** sơ đồ đầu (ERD) cho biết **có gì**: một hội thoại có nhiều yêu cầu giao dịch, mỗi yêu cầu có nhiều lần OTP – không nói gì về thời gian. Sơ đồ sau (State Machine) cho biết **điều gì xảy ra** với một yêu cầu giao dịch theo thời gian. Cả hai nói về cùng `TransactionRequest`, và phải khớp nhau: `OtpChallenge` trong ERD tồn tại để phục vụ trạng thái `AwaitingOtp`.

## 7. Ứng dụng
- **Chọn sơ đồ:** trước khi vẽ, xác định câu hỏi thuộc góc nhìn nào; tránh dùng sơ đồ cấu trúc để trả lời câu hỏi hành vi và ngược lại.
- **Kiểm tra độ đầy đủ của bộ mô hình:** một bộ thiết kế tốt cần **ít nhất** một sơ đồ cấu trúc và một sơ đồ hành vi cho mỗi phần quan trọng.
- **Phân công đọc tài liệu:** người làm dữ liệu quan tâm cấu trúc; người kiểm thử quan tâm hành vi.

## 8. So sánh
| | Cấu trúc tĩnh | Hành vi động |
|---|---|---|
| Ẩn dụ | Ảnh chụp, bản đồ | Đoạn phim, lịch trình |
| Câu hỏi | Có gì? Nối thế nào? | Xảy ra gì? Khi nào? Thứ tự nào? |
| Có thời gian? | Không | Có |
| Thay đổi | Ít thay đổi | Thay đổi theo từng lần chạy |
| Ví dụ sơ đồ | ERD, Class, Component | Activity, Sequence, State Machine |

## 9. Lỗi tư duy phổ biến
- **Vẽ thứ tự vào sơ đồ cấu trúc**, ví dụ đánh số bước lên Class Diagram.
- **Dùng một loại sơ đồ cho mọi câu hỏi**, ví dụ chỉ vẽ flowchart rồi cố nhét cả dữ liệu, trạng thái, thành phần vào đó.
- **Hai góc nhìn không khớp nhau:** Sequence Diagram nhắc đến một đối tượng không có trong Class Diagram.
- **Nghĩ cấu trúc tĩnh không bao giờ đổi.** "Tĩnh" là không xét thời gian **trong sơ đồ**, không phải hệ thống không tiến hóa.

## 10. Tóm tắt
- **Cấu trúc tĩnh:** có gì, nối thế nào (không thời gian). **Hành vi động:** xảy ra gì, khi nào.
- Hành vi động có ba dạng: **luồng, tương tác, trạng thái**.
- Mọi sơ đồ thuộc một góc nhìn; hai góc nhìn phải **nhất quán**.

**Kỹ năng thực hành cần đạt:** cho một câu hỏi về hệ thống, xác định nó thuộc góc nhìn nào và chọn đúng nhóm sơ đồ.

## 11. Kiến thức liên quan
- Chương tiếp theo: [Vị trí của SA&D](../C3-vi-tri-cua-sad/00-tong-quan.md).
- [Tổng quan UML](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/01-tong-quan-uml.md) – UML chia sơ đồ đúng theo hai góc nhìn này.
- [Chọn sơ đồ theo góc nhìn](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md).

---
[⬅️ Hệ thống mở và đóng](03-he-thong-mo-dong-open-closed.md) · [➡️ Chương 3: Vị trí của SA&D](../C3-vi-tri-cua-sad/00-tong-quan.md)
