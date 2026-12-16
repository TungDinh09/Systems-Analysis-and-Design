# Chương 1 – Tổng quan UML và sơ đồ cấu trúc

> **Module 7 · Chương 1** · Mức độ: Trung bình → Nâng cao · Thời lượng gợi ý: 90 phút · Cần đọc trước: [Module 6](../../M6-mo-hinh-du-lieu/README.md)
> [⬅️ Module 7](../README.md) · [➡️ Tổng quan UML](01-tong-quan-uml.md)

## Mục tiêu chương
- Nắm UML là gì và bản đồ 14 loại sơ đồ.
- Đọc và vẽ các sơ đồ cấu trúc: Class, Object, Component, Package, Deployment, Composite Structure, Profile.
- Liên kết sơ đồ cấu trúc với mô hình dữ liệu (M6) và kiến trúc (M8).

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Tổng quan UML](01-tong-quan-uml.md) | Cốt lõi | UML là gì, gồm những sơ đồ nào? |
| 2 | [Class Diagram](02-class-diagram.md) | Cốt lõi | Có những lớp nào, quan hệ ra sao? |
| 3 | [Object Diagram](03-object-diagram.md) | Mở rộng | Một tình huống cụ thể trông thế nào? |
| 4 | [Component Diagram](04-component-diagram.md) | Cốt lõi | Khối nào, giao diện nào? |
| 5 | [Package Diagram](05-package-diagram.md) | Mở rộng | Tổ chức và phụ thuộc giữa nhóm phần tử? |
| 6 | [Deployment Diagram](06-deployment-diagram.md) | Cốt lõi | Phần mềm chạy ở đâu, kết nối thế nào? |
| 7 | [Composite Structure Diagram](07-composite-structure-diagram.md) | Mở rộng | Bên trong một thành phần gồm những phần nào? |
| 8 | [Profile Diagram](08-profile-diagram.md) | Mở rộng | Mở rộng UML cho miền riêng thế nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart TB
    U["UML"] --> CL["Class"]
    CL -->|"thể hiện"| OB["Object"]
    CL -->|"nhóm vào"| PK["Package"]
    CL -->|"hiện thực trong"| CO["Component"]
    CO -->|"cấu trúc bên trong"| CS["Composite Structure"]
    CO -->|"được triển khai trên"| DE["Deployment"]
    PR["Profile"] -.->|"mở rộng mọi sơ đồ"| U
```
**Cách đọc:** Class là trung tâm; Object là thể hiện của nó; Package tổ chức lớp; Component gom lớp thành khối thay thế được; Composite Structure nhìn vào bên trong khối; Deployment đặt khối lên hạ tầng; Profile mở rộng ngôn ngữ.

## Tóm tắt chương
- UML 2.5.1: 7 sơ đồ cấu trúc, 7 sơ đồ hành vi (4 tương tác).
- Class và Component là cốt lõi cho thiết kế; Deployment cho hạ tầng và bảo mật.
- Object, Package, Composite Structure, Profile dùng cho tình huống đặc thù.

## Kiến thức liên quan
- [Chương 2 – Sơ đồ hành vi](../C2-so-do-hanh-vi/00-tong-quan.md).
- [Module 8 – Kiến trúc](../../M8-kien-truc/README.md).

## Tài liệu tham khảo chính
- OMG (2017). *Unified Modeling Language (UML) Specification, Version 2.5.1*. ISO/IEC 19505.
- Fowler, M. (2003). *UML Distilled* (3rd ed.). Addison-Wesley.
- Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The Unified Modeling Language User Guide* (2nd ed.).

---
[⬅️ Module 7](../README.md) · [➡️ Tổng quan UML](01-tong-quan-uml.md)
