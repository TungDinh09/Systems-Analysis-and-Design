# Chương 2 – Kiểu kiến trúc

> **Module 8 · Chương 2** · Mức độ: Trung bình – Nâng cao · Thời lượng gợi ý: 70 phút · Cần đọc trước: [Chương 1 – Nền tảng kiến trúc](../C1-nen-tang-kien-truc/00-tong-quan.md)
> [⬅️ Interface và API](../C1-nen-tang-kien-truc/05-interface-va-api.md) · [➡️ Layered](01-layered.md)

## Mục tiêu chương
- Nhận diện sáu kiểu kiến trúc phổ biến, phạm vi áp dụng và đánh đổi của từng kiểu.
- Chọn và kết hợp kiểu kiến trúc dựa trên thuộc tính chất lượng; ghi quyết định bằng ADR.

## Nội dung chương
| # | Khái niệm | Nhãn | Phạm vi áp dụng |
|---|---|---|---|
| 1 | [Layered](01-layered.md) | Cốt lõi | Bên trong một ứng dụng/container |
| 2 | [Client-Server](02-client-server.md) | Cốt lõi | Quan hệ giữa client và hệ thống |
| 3 | [Monolith và Microservices](03-monolith-microservices.md) | Cốt lõi | Cách chia đơn vị triển khai |
| 4 | [Event-driven](04-event-driven.md) | Cốt lõi | Cách các phần giao tiếp |
| 5 | [SOA](05-soa.md) | Mở rộng | Tích hợp cấp doanh nghiệp |
| 6 | [MVC](06-mvc.md) | Mở rộng | Tầng giao diện người dùng |
| 7 | [Chọn kiến trúc và ADR](07-chon-kien-truc-adr.md) | Cốt lõi | Ra và ghi quyết định |

## Quan hệ giữa các khái niệm
```mermaid
flowchart TB
    subgraph HT["Mức hệ thống / doanh nghiệp"]
        SOA["SOA"]
        MM["Monolith ↔ Microservices"]
        ED["Event-driven"]
        CS["Client-Server"]
    end
    subgraph UD["Mức bên trong ứng dụng"]
        LY["Layered"]
        MVC["MVC"]
    end
    MM --> LY
    LY --> MVC
    HT --> ADR["Chọn kiến trúc + ADR"]
    UD --> ADR
```
**Cách đọc:** các kiểu không loại trừ nhau mà hoạt động ở **các mức khác nhau**. BankAssist dùng đồng thời: client-server (Chat Widget – backend), modular monolith + một dịch vụ tách riêng, event-driven cho kiểm toán, layered bên trong mỗi container, MVC trong portal. Mọi lựa chọn đều đi qua bước chọn và ghi ADR.

## Tóm tắt chương
- Kiểu kiến trúc là mẫu có tên với đánh đổi đã biết; hệ thống thực thường kết hợp nhiều kiểu.
- Chọn theo thuộc tính chất lượng, không theo mốt; ghi lại bằng ADR.

## Kiến thức liên quan
- [Chương 3 – C4 và kiến trúc triển khai](../C3-c4-va-trien-khai/00-tong-quan.md).

## Tài liệu tham khảo chính
- Richards, M., & Ford, N. (2020). *Fundamentals of Software Architecture*, Part II.
- Buschmann, F. et al. (1996). *Pattern-Oriented Software Architecture, Vol. 1*.
- Newman, S. (2021). *Building Microservices* (2nd ed.).
- Hohpe, G., & Woolf, B. (2003). *Enterprise Integration Patterns*.
- Nygard, M. (2011). *Documenting Architecture Decisions*.

---
[⬅️ Interface và API](../C1-nen-tang-kien-truc/05-interface-va-api.md) · [➡️ Layered](01-layered.md)
