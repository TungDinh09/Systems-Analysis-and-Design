# Xác nhận và kiểm chứng yêu cầu (Requirements Validation and Verification)

> **M4 · Chương 2 · Khái niệm 9/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Kiểm thử](../../M3-sdlc/C1-cac-giai-doan-sdlc/06-kiem-thu.md), [Yêu cầu](../C1-yeu-cau-va-ben-lien-quan/01-yeu-cau-requirement.md)
> [⬅️ Ưu tiên hóa](08-uu-tien-hoa.md) · [➡️ Từ mơ hồ đến kiểm thử được](10-tu-mo-ho-den-kiem-thu-duoc.md)

## 1. Mục tiêu học tập
- Phân biệt xác nhận và kiểm chứng ở mức yêu cầu.
- Áp dụng các kỹ thuật: rà soát, walkthrough, mẫu thử, viết ca kiểm thử sớm.
- Dùng danh sách kiểm tra chất lượng yêu cầu.

## 2. Bối cảnh
Lỗi yêu cầu là lỗi đắt nhất vì nó lan qua thiết kế, mã, kiểm thử. Kiểm tra yêu cầu **trước khi** xây là cách rẻ nhất để bắt chúng. Ở [M3](../../M3-sdlc/C1-cac-giai-doan-sdlc/06-kiem-thu.md), ta đã gặp verification và validation với **phần mềm**; ở đây áp dụng cho **chính tài liệu yêu cầu**.

## 3. Khái niệm cốt lõi
- **Kiểm chứng yêu cầu (Requirements verification):** kiểm tra yêu cầu **được viết đúng** – rõ, đầy đủ, nhất quán, kiểm thử được, đúng mẫu. Câu hỏi: *"Ta có viết yêu cầu đúng cách không?"*
- **Xác nhận yêu cầu (Requirements validation):** kiểm tra yêu cầu **phản ánh đúng nhu cầu** của bên liên quan và giúp đạt BR. Câu hỏi: *"Ta có viết đúng yêu cầu không?"*

## 4. Nguyên lý hoạt động
**Danh sách kiểm tra chất lượng (kiểm chứng)** – dựa trên ISO 29148:
| Tiêu chí | Câu hỏi kiểm tra |
|---|---|
| Rõ ràng | Có từ mơ hồ ("nhanh", "thân thiện", "v.v.", "phù hợp")? |
| Đơn nhất | Có nhiều "và" gộp nhiều yêu cầu? |
| Kiểm thử được | Có thể viết ca kiểm thử với kết quả đạt/không đạt? |
| Nhất quán | Có mâu thuẫn với yêu cầu khác (ví dụ NFR-02 vs ASM-03)? |
| Đầy đủ | Có luồng ngoại lệ, giá trị biên? |
| Khả thi | Đội có làm được trong ràng buộc? |
| Truy vết được | Có mã, có nguồn, có BR cha? |

**Xác nhận:** đưa yêu cầu (hoặc mô hình, mẫu thử) lại cho bên liên quan và hỏi "Đây có đúng là điều anh/chị cần?"; kiểm tra truy vết lên BR.

## 5. Phân loại kỹ thuật
| Kỹ thuật | Kiểm chứng / Xác nhận | Mô tả |
|---|---|---|
| Rà soát ngang hàng (peer review) | Kiểm chứng | Đồng nghiệp đọc theo danh sách kiểm tra |
| Thanh tra (inspection) | Kiểm chứng | Rà soát chính thức, có vai trò, ghi lỗi (Fagan, 1976) |
| Duyệt qua (walkthrough) | Xác nhận | Nhà phân tích trình bày, bên liên quan góp ý |
| Mẫu thử | Xác nhận | Bên liên quan thử dùng |
| Viết ca kiểm thử sớm | Cả hai | Không viết được ca kiểm thử → yêu cầu có vấn đề |
| Mô hình hóa | Cả hai | Vẽ DFD/ERD làm lộ dữ liệu thiếu, luồng thiếu |
| Ký duyệt (sign-off) | Xác nhận | Bên liên quan xác nhận chính thức |

## 6. Minh họa: rà soát FR-10 Khóa thẻ
Bản nháp: *"Hệ thống cho phép khóa thẻ nhanh chóng."*
| Kiểm tra | Phát hiện |
|---|---|
| Rõ ràng | "nhanh chóng" mơ hồ |
| Đầy đủ | Khách có nhiều thẻ thì sao? Hệ thống thẻ lỗi thì sao? |
| Nhất quán | Có cần OTP không? → RULE-05: không |
| Kiểm thử được | Chưa |

Bản sau rà soát: *"FR-10: Khi khách yêu cầu khóa thẻ, hệ thống phải hiển thị danh sách thẻ đang hoạt động của khách lấy từ Card Management System; sau khi khách chọn thẻ và xác nhận một lần, hệ thống phải gửi lệnh khóa (không yêu cầu OTP – RULE-05), thông báo kết quả, và ghi nhật ký kiểm toán (FR-13). Nếu Card Management System không phản hồi, hệ thống phải chuyển hội thoại cho nhân viên (FR-12)."*

**Xác nhận:** walkthrough với SH-02, SH-05 → SH-05 bổ sung: khóa thẻ cũng phải được thông báo qua SMS cho khách (phòng trường hợp kẻ gian chiếm phiên) → yêu cầu mới, ghi vào backlog, xác định có cần mở rộng FR-10.

## 7. Ứng dụng
- Cổng trước khi chuyển sang thiết kế (Waterfall) hoặc trước khi đưa story vào Sprint (**Definition of Ready** trong Agile).
- Phát hiện mâu thuẫn và khoảng trống sớm.

## 8. So sánh
| | Kiểm chứng yêu cầu | Xác nhận yêu cầu |
|---|---|---|
| Hỏi | Viết đúng cách? | Viết đúng thứ? |
| Ai thực hiện chủ yếu | Nhà phân tích, kiểm thử viên | Bên liên quan |
| Ví dụ lỗi | "nhanh chóng" mơ hồ | Thiếu thông báo SMS khi khóa thẻ |

## 9. Lỗi tư duy phổ biến
- **Ký duyệt = xác nhận.** Bên liên quan ký mà không đọc kỹ là phổ biến – walkthrough và mẫu thử hiệu quả hơn.
- **Chỉ kiểm tra hình thức**, không kiểm tra nhu cầu.
- **Để kiểm thử viên đọc yêu cầu lần đầu khi đã có mã.**

## 10. Tóm tắt
- **Kiểm chứng**: yêu cầu viết đúng (rõ, đơn nhất, kiểm thử được, nhất quán, đầy đủ).
- **Xác nhận**: yêu cầu đúng nhu cầu.
- Kỹ thuật: rà soát, thanh tra, walkthrough, mẫu thử, viết ca kiểm thử sớm, mô hình hóa.

**Kỹ năng thực hành cần đạt:** rà soát một yêu cầu theo danh sách kiểm tra và viết lại; tổ chức walkthrough để xác nhận.

## 11. Kiến thức liên quan
- Tiếp theo: [Từ mơ hồ đến kiểm thử được](10-tu-mo-ho-den-kiem-thu-duoc.md).
- [Kiểm thử](../../M3-sdlc/C1-cac-giai-doan-sdlc/06-kiem-thu.md), [Kiểm tra nhất quán](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md).
- Nguồn: ISO/IEC/IEEE 29148:2018 §5.2; Fagan, M. (1976). Design and code inspections to reduce errors in program development. *IBM Systems Journal*, 15(3); Wiegers & Beatty (2013) ch. 17.

---
[⬅️ Ưu tiên hóa](08-uu-tien-hoa.md) · [➡️ Từ mơ hồ đến kiểm thử được](10-tu-mo-ho-den-kiem-thu-duoc.md)
