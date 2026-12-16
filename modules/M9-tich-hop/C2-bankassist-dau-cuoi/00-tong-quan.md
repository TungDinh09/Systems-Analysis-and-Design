# Chương 2 – BankAssist đầu–cuối

> **Module 9 · Chương 2** · Mức độ: Nâng cao · Thời lượng gợi ý: 60 phút · Cần đọc trước: [Chương 1 – Quy trình phân tích đầu–cuối](../C1-quy-trinh-phan-tich-dau-cuoi/00-tong-quan.md)
> [⬅️ Chọn sơ đồ theo góc nhìn](../C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md) · [➡️ Từ bài toán đến yêu cầu](01-bai-toan-den-yeu-cau.md)

## Mục tiêu chương
- Đọc lại toàn bộ BankAssist theo chuỗi phân tích như một mạch liền.
- Thấy các mô hình đã sửa lẫn nhau thế nào và kiến trúc bắt nguồn từ phân tích ra sao.
- Đọc và dùng bảng truy vết tổng hợp.

## Nội dung chương
| # | Khái niệm | Nhãn | Bước của chuỗi |
|---|---|---|---|
| 1 | [Từ bài toán đến yêu cầu](01-bai-toan-den-yeu-cau.md) | Cốt lõi | 1–3 |
| 2 | [Từ ngữ cảnh đến quy trình](02-ngu-canh-den-quy-trinh.md) | Cốt lõi | 2, 4, 5 |
| 3 | [Dữ liệu, hành vi và cấu trúc](03-du-lieu-hanh-vi-cau-truc.md) | Cốt lõi | 6–7 |
| 4 | [Kiến trúc và triển khai](04-kien-truc-trien-khai.md) | Cốt lõi | 8 |
| 5 | [Bảng truy vết tổng hợp](05-bang-truy-vet-tong-hop.md) | Cốt lõi | Xuyên suốt |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    A["(1) Bài toán → yêu cầu"] --> B["(2) Ngữ cảnh → quy trình"] --> C["(3) Dữ liệu, hành vi, cấu trúc"] --> D["(4) Kiến trúc, triển khai"]
    A --> T["(5) Bảng truy vết tổng hợp"]
    B --> T
    C --> T
    D --> T
```
**Cách đọc:** bốn khái niệm đầu đi theo chuỗi; mỗi khái niệm đóng góp các cột cho bảng truy vết ở khái niệm 5.

## Tóm tắt chương
- BankAssist được dựng qua tám bước, với các vòng phản hồi thật (D1 thiếu `Customer`, trạng thái thao tác thẻ).
- Mô hình phân tích gợi ý trực tiếp quyết định kiến trúc (P5 → CT-03, P2 → ADR-04).
- Bảng truy vết tổng hợp là sản phẩm cuối, cho thấy độ phủ, phụ thuộc và nơi tập trung rủi ro.

## Kiến thức liên quan
- [README giáo trình](../../../README.md) · [Lộ trình](../../../roadmap.md) · [Thuật ngữ](../../../glossary.md).

## Tài liệu tham khảo chính
- Dennis, A., Wixom, B. H., & Roth, R. M. (2018). *Systems Analysis and Design* (7th ed.).
- IIBA (2015). *BABOK Guide v3*.
- Bass, L., Clements, P., & Kazman, R. (2021). *Software Architecture in Practice* (4th ed.).

---
[⬅️ Chọn sơ đồ theo góc nhìn](../C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md) · [➡️ Từ bài toán đến yêu cầu](01-bai-toan-den-yeu-cau.md)
