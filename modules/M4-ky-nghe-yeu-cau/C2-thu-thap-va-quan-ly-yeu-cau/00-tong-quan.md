# Chương 2 – Thu thập và quản lý yêu cầu

> **Module 4 · Chương 2** · Mức độ: Trung bình · Thời lượng gợi ý: 90 phút · Cần đọc trước: [Chương 1 – Yêu cầu và bên liên quan](../C1-yeu-cau-va-ben-lien-quan/00-tong-quan.md)
> [⬅️ Phân tích bên liên quan](../C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md) · [➡️ Tổng quan thu thập](01-tong-quan-thu-thap.md)

## Mục tiêu chương
- Nắm các kỹ thuật thu thập yêu cầu và biết phối hợp chúng.
- Biết ưu tiên, kiểm chứng và xác nhận yêu cầu.
- Biến phát biểu mơ hồ thành yêu cầu kiểm thử được.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Tổng quan thu thập](01-tong-quan-thu-thap.md) | Cốt lõi | Vì sao khó, chọn kỹ thuật thế nào? |
| 2 | [Phỏng vấn](02-phong-van.md) | Cốt lõi | Hỏi sâu một người thế nào? |
| 3 | [Workshop](03-hoi-thao-workshop.md) | Cốt lõi | Đạt đồng thuận nhiều bên thế nào? |
| 4 | [Quan sát](04-quan-sat.md) | Cốt lõi | Người ta thực sự làm gì? |
| 5 | [Bảng hỏi](05-bang-hoi.md) | Cốt lõi | Hỏi nhiều người thế nào? |
| 6 | [Phân tích tài liệu](06-phan-tich-tai-lieu.md) | Cốt lõi | Tài liệu sẵn có nói gì? |
| 7 | [Làm mẫu thử](07-lam-mau-thu.md) | Cốt lõi | Cho người dùng thấy để lấy phản hồi thế nào? |
| 8 | [Ưu tiên hóa](08-uu-tien-hoa.md) | Cốt lõi | Làm gì trước? |
| 9 | [Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md) | Cốt lõi | Yêu cầu viết đúng và đúng nhu cầu chưa? |
| 10 | [Từ mơ hồ đến kiểm thử được](10-tu-mo-ho-den-kiem-thu-duoc.md) | Cốt lõi | Làm sao viết yêu cầu đo được? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    E["Thu thập<br/>phỏng vấn, workshop,<br/>quan sát, bảng hỏi,<br/>tài liệu, mẫu thử"] --> A["Phân tích<br/>tách, định lượng"]
    A --> P["Ưu tiên hóa"]
    P --> V["Kiểm chứng<br/>và xác nhận"]
    V -->|"khoảng trống,<br/>mâu thuẫn"| E
    V --> S["Đặc tả (Chương 3)"]
```
**Cách đọc:** thu thập → phân tích → ưu tiên → kiểm chứng/xác nhận là một vòng lặp; khoảng trống hoặc mâu thuẫn phát hiện được dẫn về vòng thu thập mới; kết quả ổn định đi vào đặc tả.

## Tóm tắt chương
- Không có kỹ thuật thu thập nào đủ một mình; phối hợp để tam giác hóa.
- Ưu tiên theo tiêu chí thống nhất, người có thẩm quyền quyết định.
- Kiểm chứng (viết đúng) khác xác nhận (đúng nhu cầu).
- Yêu cầu tốt là yêu cầu kiểm thử được.

## Kiến thức liên quan
- [Chương 3 – Đặc tả yêu cầu](../C3-dac-ta-yeu-cau/00-tong-quan.md).

## Tài liệu tham khảo chính
- IIBA (2015). *BABOK Guide v3*, ch. 4 và 10.
- Kendall, K. E., & Kendall, J. E. (2019). *Systems Analysis and Design* (10th ed.). Pearson, ch. 4–6.
- Zowghi, D., & Coulin, C. (2005). Requirements elicitation: A survey of techniques, approaches, and tools.
- Gilb, T. (2005). *Competitive Engineering*.

---
[⬅️ Phân tích bên liên quan](../C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md) · [➡️ Tổng quan thu thập](01-tong-quan-thu-thap.md)
