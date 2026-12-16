# Làm mẫu thử để thu thập yêu cầu (Prototyping as Elicitation)

> **M4 · Chương 2 · Khái niệm 7/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Mô hình làm mẫu thử](../../M3-sdlc/C2-mo-hinh-phat-trien/06-prototyping.md)
> [⬅️ Phân tích tài liệu](06-phan-tich-tai-lieu.md) · [➡️ Ưu tiên hóa](08-uu-tien-hoa.md)

## 1. Mục tiêu học tập
- Dùng mẫu thử như một kỹ thuật thu thập và xác nhận yêu cầu.
- Tổ chức một buổi đánh giá mẫu thử có kịch bản.
- Rút yêu cầu từ phản hồi trên mẫu thử.

## 2. Bối cảnh
[M3](../../M3-sdlc/C2-mo-hinh-phat-trien/06-prototyping.md) đã giới thiệu làm mẫu thử như một **mô hình phát triển** và các loại mẫu thử. Ở đây ta tập trung vào **cách dùng mẫu thử để lấy yêu cầu**: chuẩn bị, cho người dùng thử, ghi nhận, chuyển thành yêu cầu.

## 3. Khái niệm cốt lõi
**Làm mẫu thử để thu thập yêu cầu** là việc đưa cho bên liên quan một biểu diễn cụ thể của giải pháp (phác thảo, wireframe, kịch bản hội thoại, phần mềm thử) để **khơi gợi phản ứng** – từ đó phát hiện yêu cầu mới, làm rõ yêu cầu mơ hồ, và xác nhận yêu cầu đã có.

Nguyên tắc: **IKIWISI** – *"I'll Know It When I See It"* (tôi sẽ biết khi tôi thấy nó) (Boehm, 2000).

## 4. Nguyên lý hoạt động
1. **Xác định câu hỏi cần trả lời** (ví dụ: "Khách có hiểu bước xác nhận người nhận không?").
2. **Chọn loại và độ trung thực** vừa đủ để trả lời câu hỏi.
3. **Viết kịch bản nhiệm vụ** cho người dùng ("Hãy chuyển 2 triệu cho mẹ bạn").
4. **Cho người dùng thử**, yêu cầu **nói thành lời suy nghĩ (think-aloud)**; nhà phân tích quan sát, không hướng dẫn.
5. **Ghi nhận:** chỗ dừng lại, nhầm lẫn, bình luận.
6. **Chuyển thành yêu cầu** và cập nhật mẫu thử nếu cần vòng tiếp.

## 5. Phân loại theo mục đích
| Mục đích | Mẫu thử phù hợp |
|---|---|
| Khám phá yêu cầu chưa biết | Độ trung thực thấp, kịch bản rộng |
| Làm rõ yêu cầu mơ hồ | Mẫu thử tập trung vào một luồng |
| Xác nhận yêu cầu đã viết | Độ trung thực cao hơn, kịch bản sát tiêu chí chấp nhận |
| Kiểm tra khả thi kỹ thuật | Proof of concept / spike |

## 6. Minh họa: kịch bản hội thoại chuyển tiền BankAssist
Mẫu thử giấy với 8 khách; nhiệm vụ: "Chuyển 60 triệu cho một người bạn mới".
| Quan sát | Yêu cầu rút ra |
|---|---|
| 5/8 khách hỏi "tiền đã đi chưa?" sau khi nhập OTP | Phải xác nhận trạng thái rõ ràng sau mỗi bước (`Submitted`, `Completed`) |
| 3/8 khách gõ "60tr", "60 củ" | FR-02 phải trích xuất số tiền từ cách viết thông dụng; NFR-07 |
| Khách muốn thấy **tên chủ tài khoản** người nhận trước khi nhập OTP | Củng cố RULE-02 (xác nhận lại người nhận); thêm tiêu chí chấp nhận |
| 2/8 khách muốn lưu người nhận ngay | Gợi ý lưu vào danh bạ sau giao dịch thành công (FR-16) |

## 7. Ứng dụng
- Yêu cầu giao diện, luồng hội thoại, báo cáo.
- Người dùng khó hình dung hệ thống chưa có.
- Xác nhận yêu cầu trước khi đầu tư xây dựng.

## 8. So sánh
| | Mẫu thử | Phỏng vấn |
|---|---|---|
| Kích thích | Vật cụ thể | Câu hỏi |
| Phát hiện | Phản ứng, nhầm lẫn thật | Ý kiến, mô tả |
| Rủi ro | Người dùng tập trung vào bề ngoài (màu, chữ) | Trừu tượng, khó hình dung |

## 9. Lỗi tư duy phổ biến
- **Hướng dẫn người dùng khi họ bối rối** – mất dữ liệu quý nhất.
- **Mẫu thử quá đẹp quá sớm** – người dùng góp ý bề ngoài, không góp ý luồng.
- **Không ghi lại phản hồi thành yêu cầu có mã.**

## 10. Tóm tắt
- Mẫu thử khơi gợi phản ứng cụ thể: phát hiện, làm rõ, xác nhận yêu cầu.
- Bắt đầu từ câu hỏi cần trả lời; kịch bản nhiệm vụ; think-aloud; không hướng dẫn.
- Kết quả phải được chuyển thành yêu cầu và tiêu chí chấp nhận.

**Kỹ năng thực hành cần đạt:** viết kịch bản nhiệm vụ cho buổi thử mẫu và chuyển các quan sát thành yêu cầu.

## 11. Kiến thức liên quan
- Tiếp theo: [Ưu tiên hóa](08-uu-tien-hoa.md).
- [Mô hình làm mẫu thử](../../M3-sdlc/C2-mo-hinh-phat-trien/06-prototyping.md), [Tiêu chí chấp nhận](../C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md).
- Nguồn: IIBA (2015). *BABOK v3* §10.36; Boehm, B. (2000). Requirements that handle IKIWISI, COTS, and rapid change. *IEEE Computer*, 33(7); Nielsen, J. (1993). *Usability Engineering*.

---
[⬅️ Phân tích tài liệu](06-phan-tich-tai-lieu.md) · [➡️ Ưu tiên hóa](08-uu-tien-hoa.md)
