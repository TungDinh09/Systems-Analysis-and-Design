# Mô hình xoắn ốc (Spiral Model)

> **M3 · Chương 2 · Khái niệm 4/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Iterative](02-iterative.md), [Lập kế hoạch và khả thi](../C1-cac-giai-doan-sdlc/02-lap-ke-hoach-kha-thi.md)
> [⬅️ Incremental](03-incremental.md) · [➡️ Agile](05-agile.md)

## 1. Mục tiêu học tập
- Mô tả bốn góc phần tư của mô hình xoắn ốc.
- Hiểu "lấy rủi ro làm động lực" nghĩa là gì.
- Biết khi nào nên dùng Spiral.

## 2. Bối cảnh
Barry Boehm (1986, 1988) đề xuất mô hình xoắn ốc cho các dự án lớn, đắt, rủi ro cao (ban đầu trong môi trường quốc phòng). Ông nhận thấy Waterfall bỏ qua rủi ro tới quá muộn, còn các cách làm thuần lặp thiếu cơ chế quyết định có nên đi tiếp hay không. Spiral đặt **phân tích rủi ro** làm trung tâm của mỗi vòng.

## 3. Khái niệm cốt lõi
**Mô hình xoắn ốc** là mô hình phát triển **lặp, hướng rủi ro (risk-driven)**: mỗi vòng xoắn đi qua bốn góc phần tư, và **rủi ro lớn nhất hiện tại quyết định** vòng đó làm gì và làm đến mức nào.

**Rủi ro (risk)** là sự kiện có thể xảy ra gây hại cho dự án; đánh giá bằng **xác suất × tác động**.

## 4. Nguyên lý hoạt động
Mỗi vòng xoắn gồm bốn góc phần tư:
```mermaid
flowchart LR
    Q1["1 Xác định mục tiêu,<br/>phương án, ràng buộc"] --> Q2["2 Đánh giá phương án,<br/>xác định và giải quyết rủi ro<br/>(mẫu thử, mô phỏng)"]
    Q2 --> Q3["3 Phát triển và kiểm chứng<br/>sản phẩm của vòng"]
    Q3 --> Q4["4 Lập kế hoạch vòng sau<br/>và rà soát với bên liên quan"]
    Q4 -->|"vòng tiếp theo,<br/>chi phí tích lũy tăng"| Q1
```
**Cách đọc:** trong hình gốc của Boehm, đây là đường xoắn ốc từ tâm ra ngoài: bán kính là **chi phí tích lũy**, mỗi vòng là một lượt qua bốn góc phần tư. Sơ đồ trên là dạng duỗi thẳng của một vòng. Cuối mỗi vòng có **điểm cam kết**: bên liên quan quyết định tiếp tục, điều chỉnh, hay dừng.

Nguyên tắc: *"Làm đủ để giảm rủi ro"* – nếu rủi ro lớn nhất là giao diện thì vòng đó làm mẫu thử giao diện; nếu rủi ro là hiệu năng thì làm mô phỏng hiệu năng.

## 5. Phân loại sản phẩm theo vòng (ví dụ điển hình của Boehm)
| Vòng | Sản phẩm |
|---|---|
| 1 | Khái niệm vận hành, mẫu thử 1 |
| 2 | Yêu cầu phần mềm, mẫu thử 2 |
| 3 | Thiết kế, mẫu thử 3 |
| 4 | Thiết kế chi tiết, mã, kiểm thử, triển khai |

Thứ tự này **không cố định** – nó thay đổi theo rủi ro của dự án.

## 6. Minh họa: BankAssist theo Spiral
| Vòng | Rủi ro lớn nhất | Hành động giảm rủi ro | Quyết định |
|---|---|---|---|
| 1 | LLM không đủ tốt cho tiếng Việt ngân hàng | Thử nghiệm 3 mô hình trên 300 câu hỏi thật | Tiếp tục với mô hình tốt nhất |
| 2 | Pháp lý: gửi dữ liệu ra ngoài | Làm việc với pháp chế, mẫu thử che dữ liệu (NFR-03) | Tiếp tục với ràng buộc ADR-04 |
| 3 | Khách không chịu chuyển từ gọi điện sang chat | Thí điểm hỏi đáp với 5% khách | Tiếp tục, mở rộng phạm vi |
| 4 | An toàn giao dịch | Thiết kế kỹ RULE-01…05, kiểm thử bảo mật | Triển khai giao dịch |

Nếu vòng 1 cho thấy LLM chỉ đúng 50%, quyết định đúng có thể là **dừng** – tiết kiệm phần lớn ngân sách.

## 7. Ứng dụng
- Dự án **lớn, đắt, rủi ro cao**, nhiều điều chưa biết.
- Cần **điểm quyết định rõ** cho nhà tài trợ.
- Công nghệ mới, yêu cầu pháp lý phức tạp.

## 8. So sánh
| | Waterfall | Iterative | Spiral |
|---|---|---|---|
| Động lực | Kế hoạch giai đoạn | Phản hồi | **Rủi ro** |
| Quyết định dừng | Hiếm | Không rõ | Mỗi vòng |
| Chi phí quản lý | Trung bình | Thấp–trung bình | Cao (cần chuyên môn phân tích rủi ro) |

Spiral được xem là **mô hình tổng quát (meta-model)**: tùy rủi ro, một vòng có thể giống Waterfall hoặc giống làm mẫu thử.

## 9. Lỗi tư duy phổ biến
- **Spiral = vẽ nhiều vòng tròn.** Bản chất là **rủi ro quyết định việc làm**.
- **Phân tích rủi ro hình thức**, liệt kê cho có rồi không hành động.
- **Dùng Spiral cho dự án nhỏ** – chi phí quản lý vượt lợi ích.

## 10. Tóm tắt
- Spiral: lặp, **hướng rủi ro**; mỗi vòng có 4 góc phần tư: mục tiêu → rủi ro → phát triển → kế hoạch và cam kết.
- Rủi ro lớn nhất quyết định vòng đó làm gì; mỗi vòng có điểm quyết định dừng/tiếp tục.
- Phù hợp dự án lớn, rủi ro cao; tốn chi phí quản lý.

**Kỹ năng thực hành cần đạt:** liệt kê rủi ro hàng đầu của một dự án, xếp theo xác suất × tác động, và chọn hành động giảm rủi ro cho vòng đầu.

## 11. Kiến thức liên quan
- Tiếp theo: [Agile](05-agile.md).
- [Prototyping](06-prototyping.md) – công cụ giảm rủi ro chính trong Spiral.
- Nguồn: Boehm, B. W. (1988). A spiral model of software development and enhancement. *IEEE Computer*, 21(5), 61–72.

---
[⬅️ Incremental](03-incremental.md) · [➡️ Agile](05-agile.md)
