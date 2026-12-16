# Chương 1 – Nền tảng kiến trúc

> **Module 8 · Chương 1** · Mức độ: Trung bình · Thời lượng gợi ý: 50 phút · Cần đọc trước: [Module 7](../../M7-uml/README.md), [Cohesion](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/07-do-ket-dinh-cohesion.md), [Coupling](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md)
> [⬅️ Module 7 – Timing Diagram](../../M7-uml/C3-so-do-tuong-tac/04-timing-diagram.md) · [➡️ Kiến trúc là gì](01-kien-truc-la-gi.md)

## Mục tiêu chương
- Hiểu kiến trúc là tập quyết định nền tảng do thuộc tính chất lượng thúc đẩy.
- Biết ranh giới giữa kiến trúc và thiết kế chi tiết.
- Ánh xạ chức năng sang thành phần; kiểm soát trách nhiệm, phụ thuộc và giao diện.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Kiến trúc là gì](01-kien-truc-la-gi.md) | Cốt lõi | Kiến trúc gồm gì, do đâu thúc đẩy? |
| 2 | [Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md) | Cốt lõi | Quyết định nào là kiến trúc? |
| 3 | [Kiến trúc chức năng](03-kien-truc-chuc-nang.md) | Cốt lõi | Khối nào làm chức năng nào? |
| 4 | [Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md) | Cốt lõi | Ai sở hữu gì, ai được phụ thuộc ai? |
| 5 | [Interface và API](05-interface-va-api.md) | Cốt lõi | Các khối nói chuyện qua hợp đồng nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    K["Kiến trúc<br/>(quyết định nền tảng)"] --> KT["Kiến trúc vs thiết kế<br/>(phạm vi quyết định)"]
    K --> CN["Kiến trúc chức năng<br/>(khối + trách nhiệm)"]
    CN --> TP["Trách nhiệm và phụ thuộc<br/>(ai biết ai)"]
    TP --> API["Interface và API<br/>(hợp đồng)"]
```
**Cách đọc:** từ định nghĩa kiến trúc, ta xác định phạm vi quyết định, rồi chia khối chức năng; mỗi khối có trách nhiệm và phụ thuộc; phụ thuộc được hiện thực qua API.

## Tóm tắt chương
- Kiến trúc do thuộc tính chất lượng thúc đẩy; mọi quyết định là đánh đổi.
- Quyết định kiến trúc = phạm vi rộng, khó đảo ngược.
- Khối chức năng gom theo cohesion; phụ thuộc không vòng, hướng về phần ổn định; giao tiếp qua API có hợp đồng.

## Kiến thức liên quan
- [Chương 2 – Kiểu kiến trúc](../C2-kieu-kien-truc/00-tong-quan.md).

## Tài liệu tham khảo chính
- ISO/IEC/IEEE 42010:2022. *Software, systems and enterprise – Architecture description*.
- Bass, L., Clements, P., & Kazman, R. (2021). *Software Architecture in Practice* (4th ed.).
- Martin, R. C. (2017). *Clean Architecture*.
- Richards, M., & Ford, N. (2020). *Fundamentals of Software Architecture*.

---
[⬅️ Module 7 – Timing Diagram](../../M7-uml/C3-so-do-tuong-tac/04-timing-diagram.md) · [➡️ Kiến trúc là gì](01-kien-truc-la-gi.md)
