# Ràng buộc và giả định (Constraints and Assumptions)

> **M4 · Chương 1 · Khái niệm 6/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md)
> [⬅️ Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md) · [➡️ Phân tích bên liên quan](07-phan-tich-ben-lien-quan.md)

## 1. Mục tiêu học tập
- Phân biệt ràng buộc, giả định, phụ thuộc, rủi ro.
- Biết cách ghi và theo dõi giả định.
- Hiểu tác động của ràng buộc lên không gian giải pháp.

## 2. Bối cảnh
Nhiều dự án sụp đổ vì một điều "ai cũng nghĩ là đúng" nhưng không ai kiểm tra: API chịu được tải, nhà cung cấp giao đúng hạn, người dùng có thiết bị phù hợp. Ghi rõ giả định giúp biến những điều ngầm định thành **rủi ro có thể quản lý**. Tương tự, ràng buộc không ghi rõ dễ khiến đội thiết kế ra giải pháp không được phép dùng.

## 3. Khái niệm cốt lõi
- **Ràng buộc (Constraint):** giới hạn **bắt buộc** đối với giải pháp hoặc dự án, **không thương lượng được** trong phạm vi dự án. Ràng buộc thu hẹp các lựa chọn thiết kế.
- **Giả định (Assumption):** điều được **coi là đúng** để lập kế hoạch và thiết kế, nhưng **chưa được kiểm chứng**. Nếu sai, kế hoạch hoặc thiết kế có thể phải thay đổi.

Hai khái niệm liên quan:
- **Phụ thuộc (Dependency):** dự án cần một thứ từ bên ngoài (đội khác, nhà cung cấp) để tiến triển.
- **Rủi ro (Risk):** sự kiện không chắc chắn có thể gây hại. **Mỗi giả định là một rủi ro tiềm ẩn**: "nếu giả định sai thì…".

## 4. Nguyên lý hoạt động
- Ràng buộc được **tuân thủ**; giả định được **kiểm chứng** càng sớm càng tốt.
- Mỗi giả định nên có: **người chịu trách nhiệm kiểm chứng**, **hạn kiểm chứng**, **tác động nếu sai**.
- Khi giả định được kiểm chứng: đúng → đóng; sai → trở thành vấn đề, có thể sinh yêu cầu hoặc ràng buộc mới.

## 5. Phân loại ràng buộc
| Loại | Ví dụ BankAssist |
|---|---|
| Kỹ thuật | CON-01 phải dùng API hiện có của Core Banking, không được sửa Core Banking; CON-02 phải gửi OTP qua cổng OTP hiện có |
| Pháp lý / quy định | CON-03 dữ liệu khách lưu trên hạ tầng của ngân hàng tại Việt Nam |
| Lịch trình | CON-04 phát hành phiên bản đầu trong 6 tháng |
| Ngân sách | (ví dụ) tổng chi phí phát triển ≤ 12 tỷ |
| Tổ chức | (ví dụ) chỉ dùng nhà cung cấp đám mây đã được phê duyệt |

## 6. Minh họa: sổ theo dõi giả định
| ID | Giả định | Nếu sai thì | Kiểm chứng bằng | Người phụ trách |
|---|---|---|---|---|
| ASM-01 | Khách đã đăng nhập ứng dụng trước khi chat | Phải thêm chức năng xác thực trong chat → phạm vi tăng lớn | Xác nhận với đội ứng dụng: Chat Widget chỉ hiện sau đăng nhập | Trưởng nhóm phân tích |
| ASM-02 | API Core Banking đáp ứng 200 giao dịch/giây | Không đạt NFR-05 khi cao điểm; cần hàng đợi hoặc giới hạn | Kiểm thử tải trên môi trường thử của Core Banking, tháng 2 | SH-06 |
| ASM-03 | Nhà cung cấp LLM cam kết khả dụng 99,5% | Mâu thuẫn với NFR-02 (99,9%) – xem [NFR](05-yeu-cau-phi-chuc-nang.md) | Đọc SLA hợp đồng; thiết kế luồng dự phòng | Kiến trúc sư |

**Ràng buộc định hình kiến trúc:** CON-01 + CON-02 → BankAssist chỉ là **người gọi** của các hệ thống ngoài; CON-03 → dữ liệu lưu tại hạ tầng ngân hàng, chỉ gửi ra LLM dữ liệu đã che (ADR-04); CON-04 → chọn modular monolith thay vì microservices (ADR-01).

## 7. Ứng dụng
- **Tài liệu yêu cầu** luôn có mục ràng buộc và giả định.
- **Quản lý rủi ro:** giả định quan trọng đưa vào sổ rủi ro.
- **Đàm phán phạm vi:** "Nếu ASM-01 sai, ta cần thêm 2 tháng".

## 8. So sánh
| | Ràng buộc | Giả định | NFR |
|---|---|---|---|
| Bản chất | Giới hạn bắt buộc | Điều tin là đúng | Chất lượng cần đạt |
| Ai quyết định | Bên ngoài dự án (luật, tổ chức) | Đội dự án (tạm thời) | Bên liên quan |
| Xử lý | Tuân thủ | Kiểm chứng | Thiết kế để đạt, kiểm thử |
| Ví dụ | CON-03 | ASM-02 | NFR-01 |

Ranh giới ràng buộc – NFR đôi khi mờ: "phải dùng TLS 1.2" có thể xem là NFR bảo mật (NFR-04) hoặc ràng buộc kỹ thuật. Quan trọng là **ghi lại**, không phải xếp loại tuyệt đối.

## 9. Lỗi tư duy phổ biến
- **Giả định ngầm không ghi lại.**
- **Ghi giả định nhưng không kiểm chứng.**
- **Coi ràng buộc là thương lượng được** hoặc ngược lại, coi sở thích của một người là ràng buộc.
- **Lẫn ràng buộc với yêu cầu** – ràng buộc không mô tả nhu cầu, mà giới hạn cách đáp ứng nhu cầu.

## 10. Tóm tắt
- **Ràng buộc** = giới hạn bắt buộc; **giả định** = điều tin là đúng nhưng chưa kiểm chứng.
- Mỗi giả định là rủi ro tiềm ẩn: cần người phụ trách, hạn kiểm chứng, tác động nếu sai.
- Ràng buộc định hình mạnh kiến trúc.

**Kỹ năng thực hành cần đạt:** lập sổ giả định với cột "nếu sai thì" và phân biệt ràng buộc, giả định, NFR.

## 11. Kiến thức liên quan
- Tiếp theo: [Phân tích bên liên quan](07-phan-tich-ben-lien-quan.md).
- [Spiral – rủi ro](../../M3-sdlc/C2-mo-hinh-phat-trien/04-spiral.md), [ADR](../../M8-kien-truc/C2-kieu-kien-truc/07-chon-kien-truc-adr.md).
- Nguồn: IIBA (2015). *BABOK v3* §10; PMI (2021). *PMBOK Guide* (7th ed.); Wiegers & Beatty (2013).

---
[⬅️ Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md) · [➡️ Phân tích bên liên quan](07-phan-tich-ben-lien-quan.md)
