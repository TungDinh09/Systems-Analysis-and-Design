# M1 · Chương 1 – Hệ thống, ranh giới và mô hình IPO

> **Cấp độ:** 1 – Nền tảng · **Thời gian đọc:** khoảng 60 phút · **Cần đọc trước:** không
> [⬆️ Module 1](../README.md) · [➡️ Chương 2](../C2-hanh-vi-he-thong/00-tong-quan.md)

## Mục tiêu chương
Sau chương này, bạn có thể:
1. Định nghĩa **hệ thống** và chỉ ra ba yếu tố cốt lõi của nó.
2. Phân biệt **hệ thống con** với **thành phần**, và hiểu vì sao hai khái niệm này **tương đối**.
3. Xác định **môi trường**, **ranh giới** và **giao diện** của một hệ thống cụ thể.
4. Mô tả một hệ thống bằng mô hình **IPO**.

## Nội dung chương
| # | File | Khái niệm | Nhãn |
|---|---|---|---|
| 1 | [01-he-thong-system.md](01-he-thong-system.md) | Hệ thống (System) | [Cốt lõi] |
| 2 | [02-he-thong-con-subsystem.md](02-he-thong-con-subsystem.md) | Hệ thống con (Subsystem) | [Cốt lõi] |
| 3 | [03-thanh-phan-component.md](03-thanh-phan-component.md) | Thành phần (Component) | [Cốt lõi] |
| 4 | [04-moi-truong-environment.md](04-moi-truong-environment.md) | Môi trường (Environment) | [Cốt lõi] |
| 5 | [05-ranh-gioi-boundary.md](05-ranh-gioi-boundary.md) | Ranh giới (Boundary) | [Cốt lõi] |
| 6 | [06-giao-dien-interface.md](06-giao-dien-interface.md) | Giao diện (Interface) | [Cốt lõi] |
| 7 | [07-ipo.md](07-ipo.md) | Đầu vào – Xử lý – Đầu ra (IPO) | [Cốt lõi] |

## Các khái niệm liên quan với nhau thế nào
```mermaid
flowchart TB
    SYS["Hệ thống (System)"]
    SUB["Hệ thống con (Subsystem)"]
    COM["Thành phần (Component)"]
    BOU["Ranh giới (Boundary)"]
    ENV["Môi trường (Environment)"]
    INT["Giao diện (Interface)"]
    IPO["IPO"]

    SYS -->|"được chia thành"| SUB
    SUB -->|"được chia đến mức dừng thành"| COM
    SYS -->|"được bao quanh bởi"| BOU
    BOU -->|"ngăn cách hệ thống với"| ENV
    INT -->|"là điểm trao đổi nằm trên"| BOU
    IPO -->|"mô tả những gì đi qua giao diện và được biến đổi bên trong"| SYS
```
**Cách đọc:** sơ đồ khái niệm (concept map). Đọc liền "khối nguồn – nhãn – khối đích" thành một câu, ví dụ "Giao diện là điểm trao đổi nằm trên Ranh giới".

Ba nhóm cần nhớ:
- **Nhìn vào trong:** hệ thống → hệ thống con → thành phần.
- **Nhìn ra ngoài:** ranh giới, môi trường, giao diện.
- **Nhìn luồng:** IPO – cái gì vào, cái gì ra.

## Tóm tắt chương
1. **Hệ thống** = phần tử + liên kết + mục đích. Mục đích quyết định hành vi.
2. **Hệ thống con** là một phần của hệ thống lớn và cũng là một hệ thống.
3. **Thành phần** là chỗ ta quyết định dừng phân rã, coi như hộp đen. Hệ thống con hay thành phần là **tương đối**.
4. **Môi trường** có vòng trong (tác nhân ngoài) và vòng ngoài (ảnh hưởng gián tiếp, ràng buộc).
5. **Ranh giới** là **quyết định về trách nhiệm**. Ba câu hỏi kiểm tra: xây/đổi? kiểm soát? hay chỉ trao đổi?
6. **Giao diện** là cánh cửa trên ranh giới: ai, cái gì, chiều nào, quy ước nào, khi lỗi thì sao.
7. **IPO** mô tả hộp đen: vào, biến đổi, ra (+ lưu trữ); không có thứ tự và điều kiện.

## Kiến thức liên quan
- Ranh giới, giao diện → [Sơ đồ ngữ cảnh](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md) → [C4 System Context](../../M8-kien-truc/C3-c4-va-trien-khai/02-c4-context.md).
- Hệ thống con → [FDD](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md) → [Kiến trúc chức năng](../../M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md).
- IPO → [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md).
- Giao diện → [Coupling](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md) → [Interface và API](../../M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md).

## Tài liệu tham khảo chính
- Meadows, D. H. (2008). *Thinking in Systems: A Primer*, ch. 1.
- Kendall, K. E., & Kendall, J. E. (2019). *Systems Analysis and Design* (10th ed.), ch. 2.
- von Bertalanffy, L. (1968). *General System Theory*.
- Đầy đủ: [references.md](../../../references.md).
