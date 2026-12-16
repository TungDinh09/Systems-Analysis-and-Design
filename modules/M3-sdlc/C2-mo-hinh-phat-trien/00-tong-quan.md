# Chương 2 – Các mô hình phát triển

> **Module 3 · Chương 2** · Mức độ: Trung bình · Thời lượng gợi ý: 60–75 phút · Cần đọc trước: [Chương 1 – Các giai đoạn SDLC](../C1-cac-giai-doan-sdlc/00-tong-quan.md)
> [⬅️ Bảo trì](../C1-cac-giai-doan-sdlc/08-bao-tri.md) · [➡️ Waterfall](01-waterfall.md)

## Mục tiêu chương
- Hiểu các cách khác nhau để sắp xếp các giai đoạn SDLC.
- Với mỗi mô hình: ý tưởng, cách vận hành, điểm mạnh, điểm yếu, điều kiện phù hợp.
- Phân biệt SDLC, mô hình phát triển, kỹ thuật, ký pháp; biết chọn mô hình cho từng phần của dự án.

## Nội dung chương
| # | Khái niệm | Nhãn | Ý tưởng chủ đạo |
|---|---|---|---|
| 1 | [Waterfall](01-waterfall.md) | Cốt lõi | Tuần tự, một lần |
| 2 | [Iterative](02-iterative.md) | Cốt lõi | Làm lại để tốt hơn |
| 3 | [Incremental](03-incremental.md) | Cốt lõi | Thêm từng phần dùng được |
| 4 | [Spiral](04-spiral.md) | Cốt lõi | Rủi ro quyết định việc làm |
| 5 | [Agile](05-agile.md) | Cốt lõi | Giá trị: hợp tác, thích ứng, phần mềm chạy được |
| 6 | [Prototyping](06-prototyping.md) | Cốt lõi | Cho người dùng thấy để làm rõ yêu cầu |
| 7 | [SDLC – phương pháp luận – kỹ thuật](07-sdlc-phuong-phap-luan-ky-thuat.md) | Cốt lõi | Bốn tầng và cách chọn |

## Quan hệ giữa các khái niệm
```mermaid
flowchart TB
    SDLC["SDLC<br/>khung giai đoạn"] --> SEQ["Tuần tự"]
    SDLC --> LOOP["Lặp lại"]
    SEQ --> W["Waterfall<br/>V-model"]
    LOOP --> IT["Iterative<br/>tinh chỉnh"]
    LOOP --> INC["Incremental<br/>thêm phần"]
    IT --> SP["Spiral<br/>+ rủi ro"]
    IT --> PR["Prototyping<br/>+ mẫu thử"]
    IT --> AG["Agile<br/>lặp + tăng dần + giá trị"]
    INC --> AG
```
**Cách đọc:** các mô hình chia thành hai nhánh lớn: tuần tự và lặp. Trong nhánh lặp, Spiral thêm phân tích rủi ro, Prototyping dùng mẫu thử, Agile kết hợp lặp với tăng dần trên nền một tập giá trị.

## Tóm tắt chương
- Waterfall phù hợp khi yêu cầu ổn định; các mô hình lặp phù hợp khi yêu cầu chưa rõ hoặc rủi ro cao.
- **Lặp ≠ tăng dần**: lặp tinh chỉnh, tăng dần thêm phần; thực tế kết hợp.
- Agile không bỏ phân tích mà phân bổ nó liên tục.
- Kỹ thuật SA&D dùng được trong mọi mô hình; chọn mô hình theo đặc điểm dự án, thường lai.

## Kiến thức liên quan
- [Module 4 – Kỹ nghệ yêu cầu](../../M4-ky-nghe-yeu-cau/README.md).

## Tài liệu tham khảo chính
- Royce, W. W. (1970). Managing the development of large software systems. *Proc. IEEE WESCON*.
- Boehm, B. W. (1988). A spiral model of software development and enhancement. *IEEE Computer*, 21(5).
- Larman, C., & Basili, V. R. (2003). Iterative and incremental development: A brief history. *IEEE Computer*, 36(6).
- Beck, K. et al. (2001). *Manifesto for Agile Software Development*.
- Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*.

---
[⬅️ Bảo trì](../C1-cac-giai-doan-sdlc/08-bao-tri.md) · [➡️ Waterfall](01-waterfall.md)
