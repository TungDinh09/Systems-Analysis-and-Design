# Chương 3 – Đặc tả yêu cầu

> **Module 4 · Chương 3** · Mức độ: Trung bình · Thời lượng gợi ý: 60 phút · Cần đọc trước: [Chương 2 – Thu thập và quản lý yêu cầu](../C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md)
> [⬅️ Từ mơ hồ đến kiểm thử được](../C2-thu-thap-va-quan-ly-yeu-cau/10-tu-mo-ho-den-kiem-thu-duoc.md) · [➡️ Use case](01-use-case.md)

## Mục tiêu chương
- Biết các dạng đặc tả yêu cầu phổ biến: use case, user story, tiêu chí chấp nhận.
- Liên kết yêu cầu với mọi sản phẩm khác bằng RTM.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Use case](01-use-case.md) | Cốt lõi | Người dùng đạt mục tiêu qua tương tác nào, kể cả ngoại lệ? |
| 2 | [User story](02-user-story.md) | Cốt lõi | Đơn vị yêu cầu nhỏ, có giá trị cho Agile là gì? |
| 3 | [Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md) | Cốt lõi | Thế nào là "xong"? |
| 4 | [RTM](04-rtm.md) | Cốt lõi | Yêu cầu liên kết với gì, thay đổi ảnh hưởng gì? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    UC["Use case<br/>UC-04"] -->|"tách thành"| US["User story<br/>ST-01…06"]
    US -->|"xác nhận bằng"| AC["Tiêu chí chấp nhận<br/>Given–When–Then"]
    UC -->|"luồng sinh ra"| AC
    AC -->|"thành"| TC["Ca kiểm thử"]
    FR["FR, BR"] --- RTM["RTM"]
    UC --- RTM
    TC --- RTM
```
**Cách đọc:** use case cho toàn cảnh, có thể tách thành user story; cả hai được xác nhận bằng tiêu chí chấp nhận, rồi thành ca kiểm thử; RTM nối mọi thứ với FR và BR.

## Tóm tắt chương
- Use case mạnh ở luồng thay thế và ngoại lệ; user story mạnh ở lập kế hoạch và giá trị.
- Tiêu chí chấp nhận biến yêu cầu thành điều kiện kiểm thử được.
- RTM giúp kiểm tra độ phủ và phân tích tác động.

## Kiến thức liên quan
- [Module 5 – Mô hình hóa quy trình](../../M5-mo-hinh-quy-trinh/README.md).
- [Use Case Diagram (M7)](../../M7-uml/C2-so-do-hanh-vi/01-use-case-diagram.md).

## Tài liệu tham khảo chính
- Cockburn, A. (2001). *Writing Effective Use Cases*. Addison-Wesley.
- Cohn, M. (2004). *User Stories Applied*. Addison-Wesley.
- Adzic, G. (2011). *Specification by Example*. Manning.
- Gotel, O., & Finkelstein, A. (1994). An analysis of the requirements traceability problem. *IEEE ICRE*.

---
[⬅️ Từ mơ hồ đến kiểm thử được](../C2-thu-thap-va-quan-ly-yeu-cau/10-tu-mo-ho-den-kiem-thu-duoc.md) · [➡️ Use case](01-use-case.md)
