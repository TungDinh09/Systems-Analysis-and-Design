# Giai đoạn hiện thực (Implementation / Construction Phase)

> **M3 · Chương 1 · Khái niệm 5/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Thiết kế](04-thiet-ke.md)
> [⬅️ Thiết kế](04-thiet-ke.md) · [➡️ Kiểm thử](06-kiem-thu.md)

## 1. Mục tiêu học tập
- Mô tả các hoạt động của giai đoạn hiện thực.
- Hiểu vai trò của nhà phân tích hệ thống trong giai đoạn này.
- Biết các thực hành giữ mã nguồn bám sát thiết kế và yêu cầu.

## 2. Bối cảnh
Đây là giai đoạn "xây" – nơi phần lớn nhân lực kỹ thuật tham gia. Với người học SA&D, câu hỏi quan trọng không phải "viết mã thế nào" mà là: **làm sao để thứ được xây đúng là thứ đã phân tích và thiết kế**, và xử lý thế nào khi lập trình viên phát hiện yêu cầu mơ hồ hoặc thiết kế không khả thi.

**Lưu ý thuật ngữ:** trong một số giáo trình (Dennis/Wixom/Roth), "Implementation" bao gồm cả xây dựng, kiểm thử và triển khai. Giáo trình này tách riêng ba giai đoạn để dễ học; "hiện thực" ở đây chỉ phần **xây dựng (construction)**.

## 3. Khái niệm cốt lõi
**Giai đoạn hiện thực** là giai đoạn **biến đặc tả thiết kế thành hệ thống chạy được**: viết mã, cấu hình phần mềm mua sẵn, tích hợp với hệ thống bên ngoài, xây dựng cơ sở dữ liệu, và viết tài liệu kỹ thuật.

## 4. Nguyên lý hoạt động
Các hoạt động chính:
1. **Chuẩn bị môi trường:** kho mã, môi trường phát triển, quy trình tích hợp liên tục.
2. **Xây dựng:** viết mã theo thiết kế, tạo lược đồ cơ sở dữ liệu, cấu hình.
3. **Kiểm thử đơn vị (unit test)** do lập trình viên viết song song với mã.
4. **Tích hợp:** ghép các phần và kết nối hệ thống ngoài (Core Banking, OTP Gateway…).
5. **Rà soát mã (code review).**
6. **Viết tài liệu:** tài liệu kỹ thuật, tài liệu API, hướng dẫn vận hành.

**Vai trò nhà phân tích trong giai đoạn này:**
- **Làm rõ yêu cầu** khi lập trình viên hỏi.
- **Đánh giá yêu cầu thay đổi** và cập nhật tài liệu, RTM.
- **Chuẩn bị kiểm thử chấp nhận** từ tiêu chí chấp nhận.
- **Kiểm tra truy vết:** mỗi chức năng được xây có gắn với yêu cầu.

## 5. Phân loại cách hiện thực
| Cách | Mô tả | BankAssist |
|---|---|---|
| Lập trình mới | Viết mã từ đầu | Logic điều phối hội thoại, Transaction Service |
| Cấu hình | Thiết lập phần mềm sẵn có | Cấu hình Contact Center Platform để nhận chuyển giao |
| Tích hợp | Kết nối qua API | Gọi Core Banking, Fraud Detection, LLM Provider |
| Nạp dữ liệu | Đưa dữ liệu ban đầu vào | Nạp tài liệu biểu phí, quy định vào Kho tri thức |

## 6. Minh họa: một câu hỏi làm rõ trong lúc hiện thực
Lập trình viên làm FR-09 hỏi: *"Khi Fraud Detection không phản hồi trong 2 giây thì làm gì?"* – yêu cầu chưa nói.
- Nhà phân tích **không tự quyết** thay bên nghiệp vụ; mang câu hỏi tới SH-05 (Khối Quản trị rủi ro) và SH-03 (Trưởng bộ phận CSKH).
- Quyết định: coi như rủi ro cao → không thực hiện, mời khách thử lại hoặc chuyển nhân viên (an toàn hơn tiện lợi).
- Cập nhật: thêm vào RULE-01 phần ngoại lệ, thêm tiêu chí chấp nhận, cập nhật RTM, thông báo đội kiểm thử.

Bài học: **một khoảng trống yêu cầu được phát hiện khi hiện thực** – chi phí sửa vẫn thấp vì bắt được trước kiểm thử và triển khai.

## 7. Ứng dụng
- **Tích hợp liên tục (Continuous Integration, CI):** mã được ghép và kiểm thử tự động nhiều lần mỗi ngày, phát hiện lỗi sớm.
- **Định nghĩa hoàn thành (Definition of Done):** tiêu chí chung để một hạng mục được coi là xong (có kiểm thử, đã rà soát, đã cập nhật tài liệu).
- **Truy vết commit tới yêu cầu:** ghi mã yêu cầu trong thông điệp commit.

## 8. So sánh
| | Thiết kế | Hiện thực |
|---|---|---|
| Sản phẩm | Bản vẽ, đặc tả | Mã chạy được |
| Thay đổi | Rẻ (sửa tài liệu) | Đắt hơn (sửa mã, kiểm thử lại) |
| Người chính | Kiến trúc sư, nhà thiết kế | Lập trình viên |

## 9. Lỗi tư duy phổ biến
- **Lập trình viên tự đoán yêu cầu** khi mơ hồ thay vì hỏi.
- **Mã trôi khỏi thiết kế** mà không cập nhật tài liệu – tài liệu trở nên sai.
- **Nhà phân tích rời dự án sau khi giao đặc tả.**
- **Để tích hợp với hệ thống ngoài tới cuối** – đây thường là nơi phát sinh vấn đề lớn nhất.

## 10. Tóm tắt
- Hiện thực biến thiết kế thành hệ thống chạy được: xây, cấu hình, tích hợp, nạp dữ liệu, tài liệu.
- Nhà phân tích vẫn tham gia: làm rõ yêu cầu, quản lý thay đổi, giữ truy vết.
- Khoảng trống yêu cầu phát hiện ở đây phải được đưa về bên nghiệp vụ quyết định.

**Kỹ năng thực hành cần đạt:** xử lý một câu hỏi làm rõ theo trình tự: xác định bên quyết định → ra quyết định → cập nhật yêu cầu, tiêu chí, RTM.

## 11. Kiến thức liên quan
- Tiếp theo: [Kiểm thử](06-kiem-thu.md).
- [RTM](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md), [Tiêu chí chấp nhận](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md).
- Nguồn: Sommerville (2015) ch. 7; Dennis, Wixom & Roth (2018) ch. 12.

---
[⬅️ Thiết kế](04-thiet-ke.md) · [➡️ Kiểm thử](06-kiem-thu.md)
