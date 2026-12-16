# Chương 2 – Cơ sở dữ liệu quan hệ

> **Module 6 · Chương 2** · Mức độ: Trung bình · Thời lượng gợi ý: 60 phút · Cần đọc trước: [Chương 1 – Nền tảng và ERD](../C1-nen-tang-va-erd/00-tong-quan.md)
> [⬅️ Quan hệ và bản số](../C1-nen-tang-va-erd/04-quan-he-ban-so.md) · [➡️ Mô hình quan hệ](01-mo-hinh-quan-he.md)

## Mục tiêu chương
- Chuyển ERD thành lược đồ quan hệ.
- Chọn khóa chính, khóa ngoại và hành vi tham chiếu.
- Chuẩn hóa lên 3NF và biết khi nào phi chuẩn hóa.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Mô hình quan hệ](01-mo-hinh-quan-he.md) | Cốt lõi | Bảng, hàng, cột và cách chuyển từ ERD? |
| 2 | [Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md) | Cốt lõi | Định danh và liên kết hàng thế nào? |
| 3 | [Chuẩn hóa](03-chuan-hoa.md) | Cốt lõi | Tránh dư thừa và dị thường thế nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    ERD["ERD khái niệm"] -->|"quy tắc chuyển đổi"| RM["Lược đồ quan hệ"]
    RM --> K["Khóa chính, khóa ngoại"]
    K --> N["Chuẩn hóa 1NF → 3NF"]
    N --> PH["Mô hình vật lý"]
```
**Cách đọc:** ERD được chuyển thành lược đồ quan hệ, khóa được chọn, rồi chuẩn hóa trước khi sang mức vật lý.

## Tóm tắt chương
- Quan hệ = bảng; ô nguyên tử; ràng buộc miền, thực thể, tham chiếu.
- Khóa chính ổn định, không nhạy cảm; hành vi tham chiếu là quyết định nghiệp vụ.
- 1NF, 2NF, 3NF loại dị thường; phi chuẩn hóa phải có lý do.

## Kiến thức liên quan
- [Chương 3 – Từ điển dữ liệu và CRUD](../C3-tu-dien-du-lieu-crud/00-tong-quan.md).

## Tài liệu tham khảo chính
- Codd, E. F. (1970). A relational model of data for large shared data banks. *CACM*, 13(6).
- Kent, W. (1983). A simple guide to five normal forms in relational database theory. *CACM*, 26(2).
- Elmasri, R., & Navathe, S. B. (2016). *Fundamentals of Database Systems* (7th ed.). Pearson.

---
[⬅️ Quan hệ và bản số](../C1-nen-tang-va-erd/04-quan-he-ban-so.md) · [➡️ Mô hình quan hệ](01-mo-hinh-quan-he.md)
