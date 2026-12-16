# Chương 1 – Nền tảng mô hình dữ liệu và ERD

> **Module 6 · Chương 1** · Mức độ: Trung bình · Thời lượng gợi ý: 60–75 phút · Cần đọc trước: [Module 5](../../M5-mo-hinh-quy-trinh/README.md)
> [⬅️ Module 6](../README.md) · [➡️ Nền tảng mô hình dữ liệu](01-nen-tang-mo-hinh-du-lieu.md)

## Mục tiêu chương
- Hiểu mô hình dữ liệu là gì và vì sao nó là nền móng bền của hệ thống.
- Phân biệt ba mức mô hình dữ liệu.
- Xác định thực thể, thuộc tính, quan hệ, bản số và vẽ ERD Crow's Foot.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Nền tảng mô hình dữ liệu](01-nen-tang-mo-hinh-du-lieu.md) | Cốt lõi | Mô hình dữ liệu là gì, tìm thực thể ở đâu? |
| 2 | [Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md) | Cốt lõi | Khái niệm, logic, vật lý khác nhau thế nào? |
| 3 | [Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md) | Cốt lõi | Lưu gì, đặc điểm nào? |
| 4 | [Quan hệ và bản số](04-quan-he-ban-so.md) | Cốt lõi | Liên kết thế nào, bao nhiêu? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    F["Nền tảng<br/>dữ liệu vs thông tin"] --> L["Ba mức<br/>khái niệm → logic → vật lý"]
    L --> E["Thực thể, thuộc tính"]
    E --> R["Quan hệ, bản số"]
    R --> ERD["ERD Crow's Foot"]
    DFD["Kho dữ liệu DFD (M5)"] -.->|"nguồn phát hiện"| E
```
**Cách đọc:** sau khi hiểu nền tảng và ba mức, ta xây ERD từ thực thể, thuộc tính, quan hệ; kho dữ liệu trong DFD là một nguồn phát hiện thực thể.

## Tóm tắt chương
- Mô hình dữ liệu ổn định hơn mô hình quy trình; phải khớp với DFD.
- Ba mức phục vụ ba nhóm người đọc.
- Không phải danh từ nào cũng là thực thể; bản số làm lộ quy tắc nghiệp vụ.

## Kiến thức liên quan
- [Chương 2 – Cơ sở dữ liệu quan hệ](../C2-co-so-du-lieu-quan-he/00-tong-quan.md).
- [Sổ đăng ký case study – mục 8](../../../case-study/bankassist.md).

## Tài liệu tham khảo chính
- Chen, P. P. (1976). The entity-relationship model – toward a unified view of data. *ACM TODS*, 1(1).
- Hoffer, J. A., Ramesh, V., & Topi, H. (2019). *Modern Database Management* (13th ed.). Pearson.
- Simsion, G., & Witt, G. (2005). *Data Modeling Essentials* (3rd ed.). Morgan Kaufmann.

---
[⬅️ Module 6](../README.md) · [➡️ Nền tảng mô hình dữ liệu](01-nen-tang-mo-hinh-du-lieu.md)
