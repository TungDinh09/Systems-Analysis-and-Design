# M1-S1 – Tổng quan: Hệ thống, ranh giới và mô hình IPO

**Cấp độ:** 1 – Nền tảng | **Thời lượng:** khoảng 30 phút (08:10–08:40) | **Buổi trước:** S0 Định hướng (`00-lo-trinh.md`) | **Buổi sau:** M1-S2 Hành vi hệ thống

## Mục tiêu buổi học
Sau buổi này, bạn có thể:
1. Định nghĩa **hệ thống** và chỉ ra ba yếu tố cốt lõi của nó.
2. Phân biệt **hệ thống con** với **thành phần**, và hiểu vì sao hai khái niệm này **tương đối**.
3. Xác định **môi trường**, **ranh giới** và **giao diện** của một hệ thống cụ thể.
4. Mô tả một hệ thống bằng mô hình **IPO**.
5. Áp dụng tất cả lên case study **BankAssist**.

## Các file trong buổi này (đọc theo thứ tự)
| # | File | Khái niệm | Nhãn | Thời gian |
|---|---|---|---|---|
| 1 | [01-he-thong-system.md](01-he-thong-system.md) | Hệ thống (System) | [Nền tảng] | 4 phút |
| 2 | [02-he-thong-con-subsystem.md](02-he-thong-con-subsystem.md) | Hệ thống con (Subsystem) | [Nền tảng] | 3 phút |
| 3 | [03-thanh-phan-component.md](03-thanh-phan-component.md) | Thành phần (Component) | [Nền tảng] | 3 phút |
| 4 | [04-moi-truong-environment.md](04-moi-truong-environment.md) | Môi trường (Environment) | [Nền tảng] | 3 phút |
| 5 | [05-ranh-gioi-boundary.md](05-ranh-gioi-boundary.md) | Ranh giới (Boundary) | [Nền tảng] | 4 phút |
| 6 | [06-giao-dien-interface.md](06-giao-dien-interface.md) | Giao diện (Interface) | [Nền tảng] | 3 phút |
| 7 | [07-ipo.md](07-ipo.md) | Đầu vào – Xử lý – Đầu ra (Input–Process–Output, IPO) | [Nền tảng] | 5 phút |
| 8 | [08-tong-ket-bai-tap.md](08-tong-ket-bai-tap.md) | Tóm tắt, bài tập, câu hỏi kiểm tra, đáp án | — | 10 phút |

Mỗi file khái niệm đi qua đủ 10 bước: **Định nghĩa → Mục đích → Trực giác → Mô hình tư duy → Cấu trúc → Ví dụ thực tế → Sơ đồ → So sánh → Ứng dụng → Lỗi thường gặp**.

Phần vòng phản hồi (Feedback Loop), hệ thống mở/đóng, cấu trúc tĩnh/hành vi động để sang **M1-S2**. Bạn cần nắm chắc bảy khái niệm của buổi này trước.

## Bảy khái niệm liên quan với nhau thế nào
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
**Cách đọc:** đây là sơ đồ khái niệm (concept map), không phải loại sơ đồ chuẩn nào. Mỗi mũi tên kèm một cụm động từ; đọc liền "khối nguồn – nhãn – khối đích" sẽ thành một câu, ví dụ "Giao diện là điểm trao đổi nằm trên Ranh giới".

Ba nhóm cần nhớ:
- **Bên trong:** hệ thống → hệ thống con → thành phần (câu chuyện "zoom vào").
- **Bên ngoài:** ranh giới, môi trường, giao diện (câu chuyện "nhìn ra").
- **Hoạt động:** IPO (câu chuyện "cái gì đi vào, cái gì đi ra").

## Case study dùng trong buổi
BankAssist, trợ lý AI của "Ngân hàng số Sao Mai" (hư cấu). Phạm vi xem `00-lo-trinh.md` mục 5.2.

## Tài liệu tham khảo cho buổi này
- Meadows, D. H. (2008). *Thinking in Systems: A Primer*, chương 1: "The Basics". Nguồn của định nghĩa phần tử – liên kết – mục đích.
- Kendall, K. E., & Kendall, J. E. (2019). *Systems Analysis and Design* (10th ed.), chương 2: "Understanding and Modeling Organizational Systems". Nói về hệ thống, hệ thống con, ranh giới, môi trường và giao diện trong tổ chức.
- Dennis, A., Wixom, B. H., & Roth, R. M. (2018). *Systems Analysis and Design* (7th ed.), chương 1. Nói về vai trò nhà phân tích và khái niệm hệ thống thông tin.
- von Bertalanffy, L. (1968). *General System Theory*. Nguồn gốc lý thuyết hệ thống mở; đọc thêm nếu muốn đi sâu.

---
➡️ Bắt đầu: [01-he-thong-system.md](01-he-thong-system.md)
