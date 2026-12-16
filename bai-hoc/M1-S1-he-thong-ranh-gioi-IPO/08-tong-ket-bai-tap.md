# M1-S1 – Tổng kết, bài tập và kiểm tra

[⬅️ IPO](07-ipo.md) | [Tổng quan buổi](00-tong-quan.md)

## Tóm tắt buổi 1

1. **[Hệ thống](01-he-thong-system.md)** = phần tử + liên kết + mục đích. Mục đích quyết định hành vi.
2. **[Hệ thống con](02-he-thong-con-subsystem.md)** là một phần của hệ thống lớn và bản thân nó cũng là hệ thống, có mục đích riêng phục vụ mục đích chung.
3. **[Thành phần](03-thanh-phan-component.md)** là chỗ ta quyết định dừng phân rã, coi như hộp đen. Hệ thống con hay thành phần là **tương đối**, phụ thuộc mức trừu tượng (nhớ hình ảnh Google Maps).
4. **[Môi trường](04-moi-truong-environment.md)** gồm vòng trong (tác nhân ngoài, trao đổi trực tiếp) và vòng ngoài (ảnh hưởng gián tiếp, nguồn ràng buộc).
5. **[Ranh giới](05-ranh-gioi-boundary.md)** là **quyết định về trách nhiệm**, không phải sự thật vật lý. Ba câu hỏi kiểm tra: ta có **xây/đổi** nó không? Có **kiểm soát** nó không? Hay ta **chỉ trao đổi** với nó?
6. **[Giao diện](06-giao-dien-interface.md)** là cánh cửa trên ranh giới: ai, cái gì, chiều nào, quy ước nào, **khi lỗi thì sao**.
7. **[IPO](07-ipo.md)** (+ Lưu trữ) mô tả hệ thống như hộp đen: vào gì, biến đổi theo quy tắc nào, ra gì. IPO **không** có thứ tự và điều kiện. IPO là hạt giống của DFD.

**Mối nối với các buổi sau:**
- Ranh giới và giao diện → **Context Diagram** (M2-S2) → **C4 Context** (M8-S2).
- Hệ thống con → **FDD** (M2-S2) → **kiến trúc chức năng** (M8-S1).
- IPO → **DFD** (M5-S1).
- Giao diện → **coupling** (M2-S1) → **API** (M8-S2).

---

## Bài tập thực hành (khoảng 10 phút)

**Bài 1 – Phân loại ranh giới.** Với BankAssist (phạm vi ở `00-lo-trinh.md`, mục 5.2), xếp từng thứ dưới đây vào **Trong**, **Ngoài – tác nhân/hệ thống ngoài**, hoặc **Ngoài – chỉ là bên liên quan, không tương tác trực tiếp**. Giải thích bằng ba câu hỏi kiểm tra.
1. Bộ tóm tắt hội thoại trước khi chuyển cho nhân viên
2. Hệ thống quản lý thẻ (Card Management System)
3. Ngân hàng Nhà nước (cơ quan quản lý)
4. Bảng lưu phiên hội thoại
5. Mạng thanh toán liên ngân hàng
6. Đội pháp chế của ngân hàng (soạn chính sách bảo mật)
7. Bộ đếm "số câu hỏi được giải quyết tự động"
8. Ứng dụng di động của ngân hàng (nơi nhúng cửa sổ chat)

> Gợi ý cho mục 8: đây là câu có chủ đích gây tranh luận. Hãy nêu **giả định** của bạn.

**Bài 2 – IPO.** Lập bảng IPO (+ Lưu trữ) cho chức năng **"Khóa thẻ khẩn cấp"**: khách nhắn *"Tôi mất thẻ, khóa thẻ giúp tôi"*. Ghi rõ nguồn của mỗi đầu vào và đích của mỗi đầu ra.

**Bài 3 – Tư duy tương đối (tùy chọn).** Nêu một tình huống mà **Core Banking** phải nằm **trong** ranh giới. Khi đó BankAssist nằm ở đâu?

---

## Câu hỏi kiểm tra nhanh
1. Ba yếu tố cốt lõi của một hệ thống là gì? Yếu tố nào khó thấy nhất nhưng quyết định hành vi?
2. "Xác thực OTP là một thành phần." Câu này đúng hay sai? Vì sao?
3. Khác biệt giữa **tác nhân ngoài** và **bên liên quan**? Cho một ví dụ là bên liên quan nhưng không phải tác nhân ngoài.
4. Vì sao không thể dùng IPO để mô tả quy trình "nhập sai OTP 3 lần thì khóa giao dịch"?
5. "Gửi email xác nhận" có nên đặt vào cột **Đầu ra** không? Nếu không thì sửa thế nào?
6. Nêu năm câu hỏi cần trả lời cho mỗi giao diện. Câu nào hay bị quên nhất?

---

## Đáp án gợi ý
<details>
<summary>Bấm để mở – chỉ xem sau khi đã tự làm</summary>

**Bài 1**
1. Bộ tóm tắt hội thoại → **Trong.** Ta xây và kiểm soát nó (thuộc hệ thống con Chuyển giao).
2. Hệ thống quản lý thẻ → **Ngoài, là hệ thống ngoài.** Ta chỉ gọi API khóa/mở thẻ.
3. Ngân hàng Nhà nước → **Bên liên quan, không tương tác trực tiếp.** Quy định của họ trở thành **ràng buộc** (constraint) cho hệ thống.
4. Bảng lưu phiên hội thoại → **Trong.** Đây là lưu trữ nội bộ do ta thiết kế.
5. Mạng thanh toán liên ngân hàng → **Phụ thuộc giả định.** Trong phạm vi đã chốt, BankAssist gửi lệnh tới **Core Banking**, và Core Banking mới làm việc với mạng liên ngân hàng. Khi đó mạng liên ngân hàng là **bên liên quan gián tiếp**, không phải tác nhân ngoài trực tiếp của BankAssist. Nếu thiết kế cho BankAssist gọi thẳng mạng này thì nó thành **hệ thống ngoài**. Bài học: **ai gọi ai** quyết định giao diện.
6. Đội pháp chế → **Bên liên quan.** Họ cung cấp nội dung chính sách, nhưng thường gián tiếp qua quy trình cập nhật kho tài liệu. Nếu có màn hình quản trị cho họ tải tài liệu lên thì họ trở thành **tác nhân ngoài**.
7. Bộ đếm → **Trong** (thuộc hệ thống con Giám sát).
8. Ứng dụng di động → **Có hai cách nhìn hợp lệ.** (a) Nếu dự án BankAssist **chỉ** cung cấp khung chat nhúng vào app có sẵn của đội khác, thì app là **hệ thống ngoài** và giao diện là bộ thư viện nhúng (SDK) hoặc API chat. (b) Nếu dự án sửa cả app thì phần chat trong app nằm **trong** ranh giới. Điều quan trọng là **viết rõ giả định** và thống nhất với các bên liên quan.

**Bài 2 – IPO "Khóa thẻ khẩn cấp"**
| Phần | Nội dung | Nguồn / Đích |
|---|---|---|
| Đầu vào | Câu nhắn "mất thẻ, khóa thẻ" | Khách hàng |
| | Danh sách thẻ của khách | Hệ thống quản lý thẻ (hoặc Core Banking) |
| | Lựa chọn thẻ cần khóa (nếu khách có nhiều thẻ) | Khách hàng |
| | Danh tính đã xác thực của phiên | Lưu trữ phiên (khách đã đăng nhập app) |
| Xử lý | Nhận diện ý định "khóa thẻ khẩn cấp" (ưu tiên cao). Xác định thẻ. Gửi lệnh khóa. Nếu lỗi thì chuyển ngay cho nhân viên | |
| Đầu ra | Lệnh khóa thẻ | Hệ thống quản lý thẻ |
| | Tin nhắn xác nhận đã khóa, kèm hướng dẫn cấp lại thẻ | Khách hàng |
| | Bản ghi kiểm toán | Lưu trữ nội bộ |
| | (Ngoại lệ) Yêu cầu chuyển giao kèm bản tóm tắt | Nền tảng tổng đài |
| Lưu trữ | Phiên hội thoại, nhật ký kiểm toán | |

Câu hỏi hay để tự đặt ra: **khóa thẻ có cần OTP không?** Đây là một **quyết định nghiệp vụ**, cần hỏi bên liên quan, không tự giả định. Thông thường, khóa thẻ được làm dễ để giảm thiệt hại, còn mở khóa thì làm khó hơn. Ở M4 bạn sẽ ghi những câu hỏi kiểu này vào danh sách **câu hỏi mở / giả định**.

**Bài 3**
Ví dụ: dự án **hiện đại hóa Core Banking**. Khi đó Core Banking ở trong ranh giới, còn BankAssist trở thành một **hệ thống ngoài** (một client) gọi vào API của Core Banking. Cùng một thứ, đổi dự án thì đổi ranh giới.

**Câu hỏi kiểm tra nhanh**
1. Phần tử, liên kết, mục đích. **Mục đích** khó thấy nhất nhưng quyết định hành vi.
2. **Tùy mức trừu tượng.** Ở mức tổng thể BankAssist thì đúng: OTP là một thành phần, coi như hộp đen. Ở mức thiết kế bảo mật thì sai: OTP là một hệ thống con có cấu trúc bên trong.
3. Tác nhân ngoài **tương tác trực tiếp**; bên liên quan chỉ cần **bị hoặc gây ảnh hưởng**. Ví dụ: Ngân hàng Nhà nước, ban giám đốc, đội pháp chế.
4. Vì IPO **không có thứ tự, điều kiện hay trạng thái**. Câu này cần đếm số lần sai (trạng thái) và rẽ nhánh (điều kiện), nên phải dùng flowchart, activity diagram hoặc **state machine** (M7-S2).
5. Không. "Gửi email" là **hành động**, nên thuộc cột **Xử lý**. Đầu ra phải là danh từ: **"Email xác nhận"**, kèm đích đến là khách hàng.
6. Ai ở hai bên; cái gì đi qua; chiều nào; theo quy ước nào; khi lỗi thì sao. Câu **"khi lỗi thì sao"** hay bị quên nhất.
</details>

---

**Kết thúc buổi 1.** Hãy làm bài tập, sau đó gửi bài làm hoặc thắc mắc. Buổi tiếp theo (**M1-S2: vòng phản hồi, điều khiển, hệ thống mở/đóng, cấu trúc tĩnh và hành vi động**) chỉ bắt đầu khi bạn xác nhận.
