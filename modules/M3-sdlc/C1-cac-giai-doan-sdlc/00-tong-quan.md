# Chương 1 – Các giai đoạn của SDLC

> **Module 3 · Chương 1** · Mức độ: Cơ bản → Trung bình · Thời lượng gợi ý: 60–75 phút · Cần đọc trước: [Module 1](../../M1-tu-duy-he-thong/README.md), [Module 2](../../M2-phan-ra-he-thong/README.md)
> [⬅️ Module 3](../README.md) · [➡️ Tổng quan SDLC](01-tong-quan-sdlc.md)

## Mục tiêu chương
- Hiểu SDLC là khung các giai đoạn mà mọi dự án hệ thống thông tin đều trải qua.
- Với mỗi giai đoạn: nắm câu hỏi, hoạt động, sản phẩm, vai trò của nhà phân tích.
- Biết các giai đoạn nối với nhau thế nào và vì sao lỗi phát hiện muộn đắt hơn.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Tổng quan SDLC](01-tong-quan-sdlc.md) | Cốt lõi | SDLC là gì, gồm những giai đoạn nào? |
| 2 | [Lập kế hoạch và khả thi](02-lap-ke-hoach-kha-thi.md) | Cốt lõi | Có nên làm không? |
| 3 | [Phân tích yêu cầu](03-phan-tich-yeu-cau.md) | Cốt lõi | Hệ thống phải làm gì? |
| 4 | [Thiết kế](04-thiet-ke.md) | Cốt lõi | Xây thế nào? |
| 5 | [Hiện thực](05-hien-thuc.md) | Cốt lõi | Xây ra sao, ai giữ đúng yêu cầu? |
| 6 | [Kiểm thử](06-kiem-thu.md) | Cốt lõi | Đã đúng và đủ chưa? |
| 7 | [Triển khai](07-trien-khai.md) | Cốt lõi | Đưa vào dùng thế nào? |
| 8 | [Bảo trì](08-bao-tri.md) | Cốt lõi | Giữ và tiến hóa thế nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart TB
    S["SDLC<br/>khung giai đoạn"] --> P["Kế hoạch<br/>TELOS, ROI"]
    S --> A["Phân tích<br/>as-is, to-be"]
    S --> D["Thiết kế<br/>kiến trúc, chi tiết"]
    S --> I["Hiện thực"]
    S --> T["Kiểm thử<br/>mô hình chữ V"]
    S --> R["Triển khai<br/>chiến lược chuyển đổi"]
    S --> M["Bảo trì<br/>4 loại"]
    A -.->|"yêu cầu là cơ sở"| T
    M -.->|"yêu cầu thay đổi"| P
```
**Cách đọc:** SDLC gồm bảy giai đoạn; hai liên kết nét đứt là hai ý quan trọng nhất của chương: yêu cầu là cơ sở của kiểm thử, và bảo trì quay vòng lại lập kế hoạch.

## Tóm tắt chương
- SDLC là **khung**; mô hình phát triển ([chương 2](../C2-mo-hinh-phat-trien/00-tong-quan.md)) quyết định cách sắp xếp khung.
- SA&D tập trung ở giai đoạn 1–3, nhưng nhà phân tích tham gia suốt vòng đời: làm rõ yêu cầu, quản lý thay đổi, giữ truy vết.
- Mỗi giai đoạn có cổng kiểm soát; lỗi phát hiện càng muộn càng đắt.

## Kiến thức liên quan
- [Chương 2 – Mô hình phát triển](../C2-mo-hinh-phat-trien/00-tong-quan.md).
- [Module 4 – Kỹ nghệ yêu cầu](../../M4-ky-nghe-yeu-cau/README.md).

## Tài liệu tham khảo chính
- Dennis, A., Wixom, B. H., & Roth, R. M. (2018). *Systems Analysis and Design* (7th ed.). Wiley.
- Sommerville, I. (2015). *Software Engineering* (10th ed.). Pearson.
- ISO/IEC/IEEE 12207:2017 – Software life cycle processes; ISO/IEC/IEEE 14764:2022 – Maintenance.
- Lehman, M. M. (1980). Programs, life cycles, and laws of software evolution. *Proceedings of the IEEE*, 68(9).

---
[⬅️ Module 3](../README.md) · [➡️ Tổng quan SDLC](01-tong-quan-sdlc.md)
