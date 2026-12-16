# Chương 2 – BPMN, Swimlane và Activity Diagram

> **Module 5 · Chương 2** · Mức độ: Trung bình · Thời lượng gợi ý: 75 phút · Cần đọc trước: [Chương 1 – Flowchart và DFD](../C1-flowchart-va-dfd/00-tong-quan.md)
> [⬅️ Phân mức và cân bằng DFD](../C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md) · [➡️ BPMN](01-bpmn.md)

## Mục tiêu chương
- Mô hình hóa quy trình nhiều bên với BPMN.
- Dùng làn bơi để làm rõ trách nhiệm và điểm bàn giao.
- Dùng Activity Diagram cho luồng use case, có song song.
- Tổ chức mô hình quy trình thành các mức từ tổng quát đến chi tiết.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [BPMN](01-bpmn.md) | Cốt lõi | Quy trình nghiệp vụ nhiều bên chạy thế nào? |
| 2 | [Swimlane](02-swimlane.md) | Cốt lõi | Ai làm bước nào, bàn giao ở đâu? |
| 3 | [Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md) | Cốt lõi | Luồng một use case, kể cả song song? |
| 4 | [Từ tổng quát đến chi tiết](04-tu-tong-quat-den-chi-tiet.md) | Cốt lõi | Vẽ sơ đồ nào ở mức nào, cho ai? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    SW["Swimlane<br/>kỹ thuật bố cục"] -->|"có trong"| BP["BPMN<br/>pool, lane"]
    SW -->|"có trong"| AD["Activity Diagram<br/>partition"]
    BP -->|"mức 2"| LV["Các mức mô hình"]
    AD -->|"mức 3"| LV
```
**Cách đọc:** swimlane không phải ký pháp riêng mà là cách bố cục xuất hiện trong cả BPMN và Activity Diagram; BPMN thường dùng ở mức quy trình đầu-cuối, Activity Diagram ở mức luồng chi tiết.

## Tóm tắt chương
- BPMN: chuẩn cho quy trình nghiệp vụ, mạnh về nhiều bên, thông điệp, sự kiện.
- Swimlane làm lộ điểm bàn giao – nơi hay phát sinh vấn đề.
- Activity Diagram: luồng use case trong UML, có fork/join.
- Đi từ tổng quát đến chi tiết, chỉ chi tiết hóa nơi cần.

## Kiến thức liên quan
- [Chương 3 – Logic quyết định](../C3-logic-quyet-dinh/00-tong-quan.md).

## Tài liệu tham khảo chính
- OMG (2014). *Business Process Model and Notation (BPMN) 2.0.2*; ISO/IEC 19510:2013.
- Silver, B. (2011). *BPMN Method and Style* (2nd ed.).
- Dumas, M., La Rosa, M., Mendling, J., & Reijers, H. (2018). *Fundamentals of Business Process Management* (2nd ed.). Springer.
- OMG (2017). *Unified Modeling Language 2.5.1*.

---
[⬅️ Phân mức và cân bằng DFD](../C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md) · [➡️ BPMN](01-bpmn.md)
