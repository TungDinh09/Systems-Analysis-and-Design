# Tiêu chí chấp nhận (Acceptance Criteria)

> **M4 · Chương 3 · Khái niệm 3/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [User story](02-user-story.md), [Từ mơ hồ đến kiểm thử được](../C2-thu-thap-va-quan-ly-yeu-cau/10-tu-mo-ho-den-kiem-thu-duoc.md)
> [⬅️ User story](02-user-story.md) · [➡️ RTM](04-rtm.md)

## 1. Mục tiêu học tập
- Định nghĩa tiêu chí chấp nhận và phân biệt với Definition of Done.
- Viết tiêu chí dạng danh sách quy tắc và dạng Given–When–Then.
- Bao phủ trường hợp chuẩn, biên, ngoại lệ.

## 2. Bối cảnh
"Xong rồi" với lập trình viên và "xong rồi" với bên nghiệp vụ thường khác nhau. Tiêu chí chấp nhận chốt **trước** khi làm: thế nào thì được coi là đạt. Nó là phần **Confirmation** trong 3C của user story và là cầu nối trực tiếp tới kiểm thử.

## 3. Khái niệm cốt lõi
**Tiêu chí chấp nhận** là tập **điều kiện cụ thể, kiểm thử được** mà một yêu cầu (story, use case, FR) phải thỏa mãn để được bên liên quan **chấp nhận**.

**Dạng Given–When–Then** (Gherkin, từ Behavior-Driven Development – BDD, North 2006):
- **Given** (Cho trước): ngữ cảnh, trạng thái ban đầu.
- **When** (Khi): hành động hoặc sự kiện.
- **Then** (Thì): kết quả quan sát được.

## 4. Nguyên lý hoạt động
- Viết **trước khi** phát triển, cùng bên nghiệp vụ, lập trình viên, kiểm thử viên ("**Three Amigos**").
- Mỗi tiêu chí **một hành vi**, kết quả **quan sát được từ bên ngoài**.
- Bao phủ: **chuẩn – biên – ngoại lệ**.
- Có thể tự động hóa thành kiểm thử (Cucumber, SpecFlow…).

## 5. Phân loại
| Dạng | Khi dùng | Ví dụ |
|---|---|---|
| Danh sách quy tắc (rule-oriented) | Quy tắc đơn giản | "OTP hết hạn sau 5 phút" |
| Kịch bản Given–When–Then | Hành vi có ngữ cảnh, nhiều trường hợp | xem dưới |
| Bảng ví dụ (Scenario Outline) | Nhiều giá trị đầu vào | Bảng ngưỡng rủi ro |

**Phân biệt với Definition of Done (DoD):** DoD là tiêu chí **chung cho mọi story** (đã rà soát mã, có kiểm thử tự động, đã cập nhật tài liệu, đạt NFR-04 mã hóa); tiêu chí chấp nhận là **riêng cho từng story**.

## 6. Minh họa: ST-05 chuyển tiền cho người nhận mới (RULE-02, RULE-04)
```gherkin
Tình huống: Người nhận mới cần xác nhận lại và OTP
  Cho trước khách đã đăng nhập và người nhận "0123456789 - Ngân hàng A" chưa có trong danh bạ
  Và Fraud Detection trả điểm rủi ro 30
  Khi khách yêu cầu chuyển 5.000.000 đ tới người nhận đó
  Thì hệ thống hiển thị tên chủ tài khoản người nhận và hỏi xác nhận lại
  Và sau khi khách xác nhận, hệ thống gửi OTP
  Và yêu cầu giao dịch ở trạng thái "AwaitingOtp"

Tình huống: Số tiền đúng ngưỡng 50 triệu với người nhận cũ
  Cho trước người nhận đã có trong danh bạ và điểm rủi ro 30
  Khi khách chuyển đúng 50.000.000 đ
  Thì hệ thống chỉ yêu cầu OTP, không yêu cầu xác nhận lại

Tình huống: OTP sai 3 lần
  Cho trước yêu cầu giao dịch đang ở trạng thái "AwaitingOtp"
  Khi khách nhập sai OTP 3 lần
  Thì yêu cầu giao dịch chuyển sang "Cancelled"
  Và không có lệnh nào được gửi tới Core Banking
  Và có bản ghi kiểm toán cho cả 3 lần sai
```
Từ khóa Gherkin gốc là tiếng Anh (Given/When/Then); Gherkin hỗ trợ từ khóa tiếng Việt ("Cho trước", "Khi", "Thì", "Và").

Tình huống thứ hai là **ca biên**: RULE-02 nói "> 50.000.000 đ", nên đúng 50 triệu **không** kích hoạt xác nhận lại. Viết ca biên buộc bên nghiệp vụ xác nhận đúng ý họ là ">" chứ không phải "≥".

## 7. Ứng dụng
- **Kiểm thử chấp nhận** và BDD.
- **Definition of Ready:** story chưa có tiêu chí chấp nhận thì chưa đưa vào Sprint.
- **Làm rõ yêu cầu**: viết tiêu chí thường làm lộ câu hỏi chưa có lời đáp.

## 8. So sánh
| | Tiêu chí chấp nhận | Ca kiểm thử | Definition of Done |
|---|---|---|---|
| Ai viết | Nghiệp vụ + đội | Kiểm thử viên | Cả đội, một lần |
| Mức chi tiết | Hành vi cần đạt | Bước, dữ liệu cụ thể | Chung, kỹ thuật – quy trình |
| Phạm vi | Một story | Một trường hợp | Mọi story |

## 9. Lỗi tư duy phổ biến
- **Tiêu chí mơ hồ** ("chuyển tiền hoạt động tốt").
- **Mô tả cách cài đặt** ("gọi API /transfer") thay vì hành vi.
- **Chỉ viết trường hợp chuẩn.**
- **Viết sau khi đã làm xong.**

## 10. Tóm tắt
- Tiêu chí chấp nhận = điều kiện kiểm thử được để bên liên quan chấp nhận một yêu cầu.
- Dạng danh sách quy tắc hoặc Given–When–Then; bao phủ chuẩn, biên, ngoại lệ.
- Khác DoD (chung cho mọi story) và ca kiểm thử (chi tiết hơn).

**Kỹ năng thực hành cần đạt:** viết tiêu chí Given–When–Then cho một story, có ít nhất một ca biên và một ca ngoại lệ.

## 11. Kiến thức liên quan
- Tiếp theo: [RTM](04-rtm.md).
- [Kiểm thử](../../M3-sdlc/C1-cac-giai-doan-sdlc/06-kiem-thu.md), [Decision table](../../M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md).
- Nguồn: North, D. (2006). Introducing BDD. *Better Software*; Adzic, G. (2011). *Specification by Example*. Manning; Cohn (2004).

---
[⬅️ User story](02-user-story.md) · [➡️ RTM](04-rtm.md)
