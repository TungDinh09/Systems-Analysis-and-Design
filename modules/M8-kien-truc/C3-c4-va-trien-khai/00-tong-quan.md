# Chương 3 – Mô hình C4 và kiến trúc triển khai

> **Module 8 · Chương 3** · Mức độ: Trung bình – Nâng cao · Thời lượng gợi ý: 60 phút · Cần đọc trước: [Chương 2 – Kiểu kiến trúc](../C2-kieu-kien-truc/00-tong-quan.md)
> [⬅️ Chọn kiến trúc và ADR](../C2-kieu-kien-truc/07-chon-kien-truc-adr.md) · [➡️ Tổng quan C4](01-tong-quan-c4.md)

## Mục tiêu chương
- Mô tả kiến trúc BankAssist ở bốn mức C4.
- Kết hợp C4 với UML và ADR thành bộ tài liệu kiến trúc.
- Thiết kế và trình bày kiến trúc triển khai đáp ứng NFR.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Tổng quan C4](01-tong-quan-c4.md) | Cốt lõi | Bốn mức là gì, cho ai? |
| 2 | [C4 Context](02-c4-context.md) | Cốt lõi | Hệ thống nằm đâu trong bức tranh lớn? |
| 3 | [C4 Container](03-c4-container.md) | Cốt lõi | Gồm những đơn vị chạy/lưu trữ nào? |
| 4 | [C4 Component và Code](04-c4-component-code.md) | Cốt lõi / Mở rộng | Bên trong một container có gì? |
| 5 | [C4 và UML](05-c4-va-uml.md) | Cốt lõi | Dùng chung hai cách thế nào? |
| 6 | [Kiến trúc triển khai](06-kien-truc-trien-khai.md) | Cốt lõi | Chạy ở đâu, bao nhiêu bản, vùng mạng nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    T["Tổng quan C4"] --> CX["Context"] -->|"phóng to"| CO["Container"] -->|"phóng to"| CP["Component / Code"]
    CO -->|"đặt lên hạ tầng"| DP["Kiến trúc triển khai"]
    CP -->|"chi tiết bằng"| U["C4 và UML"]
```
**Cách đọc:** C4 phóng to dần từ Context tới Component/Code; Container là điểm rẽ sang kiến trúc triển khai; ở mức chi tiết, C4 nhường chỗ cho UML.

## Tóm tắt chương
- C4: bốn mức phóng to, ký pháp nhẹ có quy ước; Container là sơ đồ hữu ích nhất.
- Kết hợp C4 (cấu trúc) + UML (hành vi, chi tiết) + ADR (lý do).
- Kiến trúc triển khai là nơi nhiều NFR được đáp ứng hoặc thất bại.

## Kiến thức liên quan
- [Module 9 – Tích hợp đầu–cuối](../../M9-tich-hop/README.md).

## Tài liệu tham khảo chính
- Brown, S. *The C4 model for visualising software architecture* (c4model.com).
- Bass, L., Clements, P., & Kazman, R. (2021). *Software Architecture in Practice* (4th ed.).
- Nygard, M. (2018). *Release It!* (2nd ed.).

---
[⬅️ Chọn kiến trúc và ADR](../C2-kieu-kien-truc/07-chon-kien-truc-adr.md) · [➡️ Tổng quan C4](01-tong-quan-c4.md)
