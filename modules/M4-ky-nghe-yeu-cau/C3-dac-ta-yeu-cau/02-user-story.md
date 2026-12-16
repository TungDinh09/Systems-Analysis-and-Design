# Câu chuyện người dùng (User Story)

> **M4 · Chương 3 · Khái niệm 2/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Use case](01-use-case.md), [Agile](../../M3-sdlc/C2-mo-hinh-phat-trien/05-agile.md)
> [⬅️ Use case](01-use-case.md) · [➡️ Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md)

## 1. Mục tiêu học tập
- Viết user story theo mẫu chuẩn và nguyên tắc 3C, INVEST.
- Tách story lớn (epic) thành story nhỏ.
- Dùng story map để tổ chức backlog.

## 2. Bối cảnh
Trong Agile, yêu cầu cần đủ nhỏ để làm trong một Sprint, đủ rõ để ước lượng, và đủ gần người dùng để không đánh mất giá trị. User story (xuất phát từ Extreme Programming, phổ biến bởi Mike Cohn) là đơn vị yêu cầu đó.

## 3. Khái niệm cốt lõi
**User story** là mô tả **ngắn** một chức năng **từ góc nhìn người dùng**, nêu **ai** cần, **cần gì**, và **để làm gì**.

Mẫu (Connextra):
> **Là** [vai trò], **tôi muốn** [mục tiêu/hành động], **để** [lợi ích].

**3C** (Jeffries, 2001): **Card** (thẻ ghi ngắn) – **Conversation** (trao đổi để làm rõ) – **Confirmation** (tiêu chí chấp nhận). Story là **lời hẹn trò chuyện**, không phải đặc tả đầy đủ.

**INVEST** (Wake, 2003): Độc lập (Independent), Thương lượng được (Negotiable), Có giá trị (Valuable), Ước lượng được (Estimable), Nhỏ (Small), Kiểm thử được (Testable).

## 4. Nguyên lý hoạt động
- **Epic** (story lớn) → tách thành **story** vừa Sprint.
- Mỗi story có **tiêu chí chấp nhận** ([khái niệm tiếp](03-tieu-chi-chap-nhan.md)).
- **Story map** (Patton, 2014): trục ngang là **hành trình người dùng** (các hoạt động theo thứ tự), trục dọc là các story theo **ưu tiên**; cắt ngang tạo **lát phát hành**.

**Cách tách story** (một số mẫu thường dùng):
| Theo | Ví dụ |
|---|---|
| Bước quy trình | Chọn người nhận / nhập số tiền / xác thực |
| Quy tắc nghiệp vụ | Chuyển rủi ro thấp trước; xác nhận lại cho người nhận mới sau |
| Biến thể dữ liệu | Nội bộ (FR-06) trước, liên ngân hàng (FR-07) sau |
| Luồng chính / ngoại lệ | Thành công trước; OTP sai, Core Banking lỗi sau |

## 5. Phân loại
| Loại | Ví dụ |
|---|---|
| Story người dùng | Khách khóa thẻ |
| Story hệ thống/kỹ thuật (enabler) | Thiết lập lớp che dữ liệu (NFR-03) – nên viết theo giá trị: "để dữ liệu khách không lộ ra LLM" |
| Spike | Nghiên cứu 3 mô hình LLM trong 3 ngày |
| Story NFR | Thường biểu diễn thành **ràng buộc** gắn vào nhiều story hoặc vào Definition of Done |

## 6. Minh họa: epic "Chuyển tiền" (UC-04) tách thành story
| ID | Story |
|---|---|
| ST-01 | Là khách hàng, tôi muốn chuyển tiền cho người trong danh bạ bằng một câu nói, để không phải điền biểu mẫu. |
| ST-02 | Là khách hàng, tôi muốn xem lại người nhận, số tiền, phí trước khi xác nhận, để tránh chuyển nhầm. |
| ST-03 | Là khách hàng, tôi muốn nhập OTP ngay trong khung chat, để hoàn tất giao dịch an toàn. (FR-08) |
| ST-04 | Là chuyên viên rủi ro, tôi muốn mọi lệnh chuyển được chấm điểm rủi ro trước khi gửi, để không tăng tổn thất gian lận. (FR-09, BR-03) |
| ST-05 | Là khách hàng, tôi muốn chuyển tiền cho người nhận mới chưa lưu, để không phải vào app riêng. (RULE-02) |
| ST-06 | Là khách hàng, tôi muốn chuyển tiền liên ngân hàng. (FR-07) |

Mỗi story nhỏ, có giá trị, kiểm thử được; ST-01…04 là lát phát hành đầu cho chuyển tiền.

## 7. Ứng dụng
- Đơn vị của **Product Backlog** trong Scrum.
- Lập kế hoạch Sprint, ước lượng (story point).
- Truy vết: story ↔ FR ↔ BR.

## 8. So sánh
| | User story | Use case | FR "Hệ thống phải…" |
|---|---|---|---|
| Kích thước | Nhỏ | Lớn (nhiều luồng) | Nhỏ |
| Góc nhìn | Người dùng, giá trị | Tương tác tác nhân – hệ thống | Hệ thống |
| Chi tiết | Ít + trò chuyện + tiêu chí | Nhiều, viết sẵn | Vừa |
| Hợp với | Agile | Hệ thống phức tạp nhiều ngoại lệ | Tài liệu SRS |

Có thể dùng **cả hai**: use case để hiểu toàn cảnh UC-04, story để lập kế hoạch làm từng phần.

## 9. Lỗi tư duy phổ biến
- **Story là đặc tả đầy đủ** – bỏ qua phần trò chuyện.
- **Bỏ vế "để…"** – mất lý do, khó ưu tiên.
- **Story theo tầng kỹ thuật** ("Tạo bảng CSDL giao dịch") – không có giá trị độc lập.
- **Vai trò "người dùng" chung chung** thay vì vai trò cụ thể.

## 10. Tóm tắt
- User story: "Là… tôi muốn… để…"; 3C (thẻ, trò chuyện, xác nhận); INVEST.
- Tách epic theo bước, quy tắc, biến thể dữ liệu, luồng; tổ chức bằng story map.
- Bổ sung cho use case, không thay thế hoàn toàn.

**Kỹ năng thực hành cần đạt:** tách một use case thành các story INVEST và xếp lát phát hành đầu tiên.

## 11. Kiến thức liên quan
- Tiếp theo: [Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md).
- [Agile](../../M3-sdlc/C2-mo-hinh-phat-trien/05-agile.md), [Ưu tiên hóa](../C2-thu-thap-va-quan-ly-yeu-cau/08-uu-tien-hoa.md).
- Nguồn: Cohn, M. (2004). *User Stories Applied*. Addison-Wesley; Jeffries, R. (2001). Essential XP: Card, Conversation, Confirmation; Wake, B. (2003). INVEST in good stories; Patton, J. (2014). *User Story Mapping*. O'Reilly.

---
[⬅️ Use case](01-use-case.md) · [➡️ Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md)
