# Sơ đồ tổng quan tương tác (Interaction Overview Diagram)

> **M7 · Chương 3 · Khái niệm 3/4** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Activity Diagram](../C2-so-do-hanh-vi/02-activity-diagram.md), [Sequence Diagram](01-sequence-diagram.md)
> [⬅️ Communication Diagram](02-communication-diagram.md) · [➡️ Timing Diagram](04-timing-diagram.md)

## 1. Mục tiêu học tập
- Định nghĩa Interaction Overview Diagram như sự kết hợp Activity và Sequence.
- Đọc nút tương tác (interaction use – `ref`) và nút tương tác nội tuyến.
- Dùng sơ đồ này để tổ chức nhiều Sequence Diagram của một use case.

## 2. Bối cảnh
Một use case như UC-04 có nhiều kịch bản: rủi ro thấp, người nhận mới, OTP sai, Core Banking lỗi. Vẽ tất cả trong một Sequence Diagram thì rối; vẽ riêng thì mất bức tranh **chúng nối với nhau thế nào**. Interaction Overview Diagram (UML 2.0) giải quyết bằng cách dùng **khung của Activity Diagram**, mỗi nút là **một tương tác**.

## 3. Khái niệm cốt lõi
**Biểu diễn:** **luồng điều khiển giữa các tương tác** – các nút là tương tác (tham chiếu tới Sequence Diagram khác qua `ref`, hoặc vẽ nội tuyến), nối bằng decision, merge, fork, join như Activity.
**Mục đích:** tổng quan cách các kịch bản tương tác kết hợp; tổ chức bộ Sequence Diagram lớn.

**Ký pháp:** nút đầu/cuối, decision/merge, fork/join (như Activity); **khung `ref`** tên tương tác được tham chiếu; **khung `sd`** cho tương tác vẽ nội tuyến.

## 4. Nguyên lý hoạt động
- Luồng điều khiển giữa các khung theo ngữ nghĩa Activity.
- Bên trong mỗi khung là ngữ nghĩa Sequence.
- Mỗi `ref` phải có một Sequence Diagram tương ứng.

## 5. Phân loại cách dùng
| Cách | Ví dụ |
|---|---|
| Tổng quan một use case nhiều kịch bản | UC-04 |
| Tổng quan nhiều use case trong một hành trình | Hành trình "mất thẻ": hỏi đáp → khóa thẻ → chuyển giao |

## 6. Minh họa: UC-04 chuyển tiền
```mermaid
flowchart TB
    S((" ")) --> A["ref<br/>sd Nhận diện yêu cầu chuyển tiền"]
    A --> B{" "}
    B -->|"[người nhận mới hoặc > 50 triệu]"| C["ref<br/>sd Xác nhận lại người nhận"]
    B -->|"[còn lại]"| D["ref<br/>sd Chấm điểm rủi ro"]
    C --> D
    D --> E{" "}
    E -->|"[điểm ≥ 80]"| F["ref<br/>sd Từ chối và chuyển giao (UC-07)"]
    E -->|"[điểm 50–79 và chưa xác nhận lại]"| C2["ref<br/>sd Xác nhận lại người nhận"]
    E -->|"[còn lại]"| G["ref<br/>sd Xác thực OTP (UC-10)"]
    C2 --> G
    G --> H{" "}
    H -->|"[OTP đúng]"| I["ref<br/>sd Thực hiện chuyển tiền"]
    H -->|"[sai 3 lần / hết hạn]"| J["ref<br/>sd Hủy yêu cầu"]
    I --> Z((("●")))
    F --> Z
    J --> Z
```
**Cách đọc:** khung sườn là Activity (nút đầu, hình thoi quyết định, nút cuối); mỗi khối "ref sd …" là một **tham chiếu** tới một Sequence Diagram riêng – ví dụ "Thực hiện chuyển tiền" là phần bước 15–20 của [Sequence Diagram UC-04](01-sequence-diagram.md). Mermaid xấp xỉ khung `ref` bằng khối chữ nhật. Sơ đồ cho thấy RULE-02 có thể kích hoạt xác nhận lại ở **hai** thời điểm (trước khi chấm điểm – biết ngay người nhận mới/số tiền lớn; sau khi chấm điểm – điểm 50–79) → câu hỏi thiết kế: có nên gộp về một thời điểm sau chấm điểm để đơn giản?

## 7. Ứng dụng
- Tổ chức bộ Sequence Diagram của use case phức tạp.
- Trình bày tổng quan cho người mới trước khi đi vào từng kịch bản.

## 8. So sánh
| | Interaction Overview | Activity | Sequence |
|---|---|---|---|
| Nút | Tương tác | Hành động | — |
| Thứ tự thông điệp chi tiết | Trong `ref` | Không | Có |
| Mục đích | Nối các kịch bản | Luồng việc | Một kịch bản |

## 9. Lỗi tư duy phổ biến
- **`ref` trỏ tới sơ đồ không tồn tại.**
- **Vẽ nội tuyến quá nhiều** – mất tính tổng quan.
- **Dùng khi chỉ có một kịch bản** – không cần thiết.

## 10. Tóm tắt
- Interaction Overview = khung Activity + nút là tương tác (`ref`/`sd`).
- Dùng để nối nhiều Sequence Diagram của một use case hoặc hành trình.
- Ít dùng, hữu ích cho use case nhiều kịch bản.

**Kỹ năng thực hành cần đạt:** tổ chức các kịch bản của một use case thành Interaction Overview Diagram với các `ref` rõ ràng.

## 11. Kiến thức liên quan
- Tiếp theo: [Timing Diagram](04-timing-diagram.md).
- Nguồn: OMG (2017). *UML 2.5.1* §17.10; Fowler (2003) ch. 16.

---
[⬅️ Communication Diagram](02-communication-diagram.md) · [➡️ Timing Diagram](04-timing-diagram.md)
