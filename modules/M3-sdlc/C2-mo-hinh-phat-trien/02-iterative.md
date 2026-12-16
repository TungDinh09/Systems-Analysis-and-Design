# Mô hình lặp (Iterative Model)

> **M3 · Chương 2 · Khái niệm 2/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Waterfall](01-waterfall.md)
> [⬅️ Waterfall](01-waterfall.md) · [➡️ Incremental](03-incremental.md)

## 1. Mục tiêu học tập
- Định nghĩa phát triển lặp.
- Hiểu cơ chế học qua phản hồi sau mỗi vòng lặp.
- Phân biệt "lặp" với "tăng dần" (chi tiết ở [khái niệm kế](03-incremental.md)).

## 2. Bối cảnh
Ý tưởng lặp không mới: Larman và Basili (2003) chỉ ra các dự án NASA và IBM đã phát triển lặp từ thập niên 1950–1970. Lý do cốt lõi: với hệ thống phức tạp, **con người không thể hiểu đúng toàn bộ yêu cầu và giải pháp ngay từ đầu**; ta hiểu rõ hơn khi thấy một phiên bản chạy được. Đây chính là [vòng phản hồi](../../M1-tu-duy-he-thong/C2-hanh-vi-he-thong/01-vong-phan-hoi-feedback-loop.md) áp dụng vào quy trình phát triển.

## 3. Khái niệm cốt lõi
**Phát triển lặp (Iterative development)** là cách phát triển trong đó hệ thống được xây qua **nhiều vòng lặp (iteration)**; mỗi vòng lặp đi qua phân tích–thiết kế–hiện thực–kiểm thử và cho ra một phiên bản được **xem xét lại và cải tiến** ở vòng sau.

**Ý tưởng chủ đạo:** *làm lại để làm tốt hơn* (rework để tinh chỉnh).

## 4. Nguyên lý hoạt động
```mermaid
flowchart LR
    P["Lập kế hoạch<br/>ban đầu"] --> A["Phân tích"]
    A --> D["Thiết kế"]
    D --> I["Hiện thực"]
    I --> T["Kiểm thử"]
    T --> E{"Đánh giá<br/>đã đạt?"}
    E -->|"Chưa: phản hồi"| A
    E -->|"Đạt"| R["Triển khai"]
```
**Cách đọc:** vòng lặp Phân tích → Thiết kế → Hiện thực → Kiểm thử → Đánh giá lặp lại; kết quả đánh giá (phản hồi người dùng, số đo) là đầu vào điều chỉnh cho vòng sau.

Đặc điểm:
- Mỗi vòng có **độ dài cố định** (thường vài tuần).
- Cuối vòng có **phiên bản chạy được** để đánh giá.
- Yêu cầu và thiết kế **được tinh chỉnh** dần.
- Rủi ro lớn nhất thường được xử lý **ở các vòng đầu**.

## 5. Phân loại [Mở rộng]
- **Lặp thuần:** mỗi vòng tinh chỉnh toàn bộ hệ thống (ví dụ: bản phác → bản thô → bản hoàn chỉnh).
- **Lặp và tăng dần (Iterative and Incremental Development, IID):** mỗi vòng vừa tinh chỉnh phần cũ vừa thêm phần mới – dạng phổ biến nhất trong thực tế.
- **Rational Unified Process (RUP):** khung lặp có bốn pha (Inception, Elaboration, Construction, Transition), mỗi pha gồm nhiều vòng lặp – đóng vai trò cầu nối giữa phương pháp nặng và Agile.

## 6. Minh họa: hỏi đáp tri thức của BankAssist qua các vòng lặp
| Vòng | Phiên bản | Phản hồi |
|---|---|---|
| 1 | Trả lời từ 20 tài liệu phí, không trích nguồn | Đúng 60%; khách không tin vì không biết nguồn |
| 2 | Thêm trích nguồn (phần "kèm trích nguồn" của FR-03, NFR-08), cải thiện chia đoạn tài liệu | Đúng 78%; trả lời bịa khi không có tài liệu |
| 3 | Thêm hành vi từ chối và đề nghị chuyển nhân viên (FR-12) khi không đủ căn cứ | Đúng 88%; từ chối hơi nhiều |
| 4 | Điều chỉnh ngưỡng từ chối, thêm tài liệu còn thiếu | Đạt tiêu chí thí điểm |

Lưu ý: yêu cầu trích nguồn và hành vi từ chối **được phát hiện cần thiết** qua phản hồi, rồi mới được ghi chính thức vào FR-03, NFR-08 – không phải từ đầu đã biết chính xác.

## 7. Ứng dụng
- Yêu cầu **chưa rõ** hoặc **cần thử nghiệm** để biết.
- Công nghệ **mới** (như LLM) cần học dần.
- Giao diện người dùng cần tinh chỉnh theo hành vi thật.

## 8. So sánh
| | Waterfall | Iterative |
|---|---|---|
| Số lần qua các giai đoạn | Một | Nhiều |
| Thay đổi | Ngoại lệ | Bình thường |
| Phản hồi người dùng | Cuối | Sau mỗi vòng |

## 9. Lỗi tư duy phổ biến
- **Lặp = không cần kế hoạch.** Vẫn cần tầm nhìn, kiến trúc nền và kế hoạch vòng.
- **Lặp vô hạn** không có tiêu chí dừng.
- **Bỏ qua phân tích** vì "vòng sau sửa".
- **Lẫn lặp với tăng dần.**

## 10. Tóm tắt
- Phát triển lặp = nhiều vòng phân tích–thiết kế–hiện thực–kiểm thử, mỗi vòng **tinh chỉnh** dựa trên phản hồi.
- Mạnh khi yêu cầu chưa rõ, công nghệ mới; xử lý rủi ro lớn sớm.
- Thực tế thường kết hợp lặp và tăng dần (IID).

**Kỹ năng thực hành cần đạt:** lập kế hoạch các vòng lặp cho một chức năng chưa rõ yêu cầu, mỗi vòng có giả thuyết và cách đo.

## 11. Kiến thức liên quan
- Tiếp theo: [Incremental](03-incremental.md).
- [Vòng phản hồi](../../M1-tu-duy-he-thong/C2-hanh-vi-he-thong/01-vong-phan-hoi-feedback-loop.md), [Prototyping](06-prototyping.md).
- Nguồn: Larman & Basili (2003); Kruchten, P. (2003). *The Rational Unified Process: An Introduction* (3rd ed.). Addison-Wesley.

---
[⬅️ Waterfall](01-waterfall.md) · [➡️ Incremental](03-incremental.md)
