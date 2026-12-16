# Chương 3 – Sơ đồ tương tác

> **Module 7 · Chương 3** · Mức độ: Trung bình – Nâng cao · Thời lượng gợi ý: 50 phút · Cần đọc trước: [Chương 2 – Sơ đồ hành vi](../C2-so-do-hanh-vi/00-tong-quan.md)
> [⬅️ State Machine Diagram](../C2-so-do-hanh-vi/03-state-machine-diagram.md) · [➡️ Sequence Diagram](01-sequence-diagram.md)

## Mục tiêu chương
- Đọc và vẽ Sequence Diagram cho một kịch bản qua nhiều thành phần.
- Nhận biết ba sơ đồ tương tác còn lại và biết khi nào chúng có ích.

## Nội dung chương
| # | Khái niệm | Nhãn | Nhấn mạnh |
|---|---|---|---|
| 1 | [Sequence Diagram](01-sequence-diagram.md) | Cốt lõi | Thứ tự thông điệp theo thời gian |
| 2 | [Communication Diagram](02-communication-diagram.md) | Mở rộng | Cấu trúc liên kết, thông điệp đánh số |
| 3 | [Interaction Overview Diagram](03-interaction-overview-diagram.md) | Mở rộng | Nối nhiều tương tác bằng luồng Activity |
| 4 | [Timing Diagram](04-timing-diagram.md) | Mở rộng | Trạng thái theo thời gian thực |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    SQ["Sequence<br/>thứ tự"] <-->|"cùng thông tin,<br/>bố cục khác"| CM["Communication<br/>liên kết"]
    SQ -->|"được tham chiếu (ref) trong"| IO["Interaction Overview<br/>nối kịch bản"]
    SQ -->|"thêm trục thời gian thực"| TM["Timing<br/>thời lượng"]
```
**Cách đọc:** Sequence là trung tâm. Communication trình bày cùng thông tin theo cấu trúc; Interaction Overview nối nhiều Sequence; Timing thêm thời lượng và ràng buộc thời gian.

## Tóm tắt chương
- Sequence Diagram là sơ đồ tương tác dùng nhiều nhất; một sơ đồ cho một kịch bản.
- Ba sơ đồ còn lại là [Mở rộng]: dùng khi cần nhấn cấu trúc, tổng quan nhiều kịch bản, hoặc thời gian.
- Kết thúc Module 7: bạn đã gặp đủ 14 sơ đồ UML 2.5.1.

## Kiến thức liên quan
- [Module 8 – Kiến trúc hệ thống](../../M8-kien-truc/README.md).

## Tài liệu tham khảo chính
- OMG (2017). *UML 2.5.1*, ch. 17 (Interactions).
- Fowler, M. (2003). *UML Distilled* (3rd ed.), ch. 4, 12, 16, 17.
- Larman, C. (2004). *Applying UML and Patterns* (3rd ed.), ch. 10, 15.

---
[⬅️ State Machine Diagram](../C2-so-do-hanh-vi/03-state-machine-diagram.md) · [➡️ Sequence Diagram](01-sequence-diagram.md)
