# Chương 3 – Từ điển dữ liệu, CRUD và liên kết với quy trình

> **Module 6 · Chương 3** · Mức độ: Trung bình → Nâng cao · Thời lượng gợi ý: 60 phút · Cần đọc trước: [Chương 1](../C1-nen-tang-va-erd/00-tong-quan.md), [Chương 2](../C2-co-so-du-lieu-quan-he/00-tong-quan.md), [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md)
> [⬅️ Chuẩn hóa](../C2-co-so-du-lieu-quan-he/03-chuan-hoa.md) · [➡️ Data dictionary](01-data-dictionary.md)

## Mục tiêu chương
- Định nghĩa dữ liệu chính xác bằng từ điển dữ liệu.
- Đối chiếu tiến trình và dữ liệu bằng ma trận CRUD.
- Kiểm tra nhất quán giữa mô hình quy trình và mô hình dữ liệu.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Data dictionary](01-data-dictionary.md) | Cốt lõi | Mỗi phần tử, luồng, kho dữ liệu chính xác là gì? |
| 2 | [Ma trận CRUD](02-crud-matrix.md) | Cốt lõi | Tiến trình nào làm gì với dữ liệu nào? |
| 3 | [Dữ liệu và quy trình](03-du-lieu-va-quy-trinh.md) | Cốt lõi | Hai mô hình có mô tả cùng một hệ thống không? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    DFD["DFD (M5)"] --> CRUD["Ma trận CRUD"]
    ERD["ERD (C1, C2)"] --> CRUD
    DD["Từ điển dữ liệu"] --- DFD
    DD --- ERD
    CRUD --> LINK["Kiểm tra nhất quán<br/>dữ liệu – quy trình"]
    LC["Vòng đời thực thể"] --> LINK
```
**Cách đọc:** từ điển dữ liệu định nghĩa tên dùng chung cho DFD và ERD; ma trận CRUD và vòng đời thực thể là hai công cụ chính để kiểm tra hai mô hình có khớp nhau không.

## Tóm tắt chương
- Từ điển dữ liệu là nguồn sự thật cho định nghĩa dữ liệu.
- CRUD phát hiện thực thể mồ côi, trách nhiệm chồng, gợi ý ranh giới module.
- Năm điểm nối giữa dữ liệu và quy trình; vòng đời thực thể nối trạng thái với tiến trình.

## Kiến thức liên quan
- [Module 7 – UML](../../M7-uml/README.md).
- [Kiểm tra nhất quán (M9)](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md).

## Tài liệu tham khảo chính
- DeMarco, T. (1978). *Structured Analysis and System Specification*, ch. 13–14.
- Dennis, A., Wixom, B. H., & Roth, R. M. (2018). *Systems Analysis and Design* (7th ed.), ch. 6.
- DAMA International (2017). *DAMA-DMBOK: Data Management Body of Knowledge* (2nd ed.).

---
[⬅️ Chuẩn hóa](../C2-co-so-du-lieu-quan-he/03-chuan-hoa.md) · [➡️ Data dictionary](01-data-dictionary.md)
