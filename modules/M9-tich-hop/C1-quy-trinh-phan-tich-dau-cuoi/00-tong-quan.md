# Chương 1 – Quy trình phân tích đầu–cuối

> **Module 9 · Chương 1** · Mức độ: Nâng cao · Thời lượng gợi ý: 45 phút · Cần đọc trước: phần [Cốt lõi] của M1–M8
> [⬅️ Module 8 – Kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) · [➡️ Chuỗi phân tích](01-chuoi-phan-tich.md)

## Mục tiêu chương
- Ghép các kỹ thuật của M1–M8 thành một chuỗi phân tích – thiết kế có đầu vào/đầu ra rõ.
- Truy vết và kiểm tra nhất quán giữa mọi mô hình.
- Chọn bộ sơ đồ tối thiểu theo câu hỏi và người đọc.

> Chuỗi trong chương này là **trình tự gợi ý** để học và để kiểm tra độ đầy đủ, **không phải quy trình bắt buộc**.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Chuỗi phân tích](01-chuoi-phan-tich.md) | Cốt lõi | Làm gì trước, gì sau? |
| 2 | [Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md) | Cốt lõi | Đổi X thì những gì đổi theo? |
| 3 | [Kiểm tra nhất quán](03-kiem-tra-nhat-quan.md) | Cốt lõi | Các mô hình có khớp nhau? |
| 4 | [Chọn sơ đồ theo góc nhìn](04-chon-so-do-goc-nhin.md) | Cốt lõi | Vẽ sơ đồ nào cho ai? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    CH["Chuỗi phân tích<br/>(trình tự)"] --> TV["Truy vết<br/>(khóa nối)"]
    TV --> NQ["Kiểm tra nhất quán<br/>(quy tắc R1–R13)"]
    NQ -.->|"phát hiện lỗi → quay lui"| CH
    CH --> CS["Chọn sơ đồ<br/>(theo người đọc)"]
```
**Cách đọc:** chuỗi tạo ra các mô hình; truy vết nối chúng lại; kiểm tra nhất quán dùng các mối nối để tìm lỗi và đưa về bước cần sửa; chọn sơ đồ quyết định mô hình nào thật sự cần vẽ.

## Tóm tắt chương
- Tám bước từ bài toán tới kiến trúc; lặp và quay lui được.
- Mã định danh chung (sổ đăng ký) là nền của truy vết và kiểm tra nhất quán.
- Vẽ ít nhưng đúng: chọn sơ đồ theo câu hỏi và người đọc.

## Kiến thức liên quan
- [Chương 2 – BankAssist đầu–cuối](../C2-bankassist-dau-cuoi/00-tong-quan.md).

## Tài liệu tham khảo chính
- Dennis, A., Wixom, B. H., & Roth, R. M. (2018). *Systems Analysis and Design* (7th ed.).
- ISO/IEC/IEEE 29148:2018; ISO/IEC/IEEE 42010:2022.
- Rozanski, N., & Woods, E. (2011). *Software Systems Architecture* (2nd ed.).

---
[⬅️ Module 8 – Kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) · [➡️ Chuỗi phân tích](01-chuoi-phan-tich.md)
