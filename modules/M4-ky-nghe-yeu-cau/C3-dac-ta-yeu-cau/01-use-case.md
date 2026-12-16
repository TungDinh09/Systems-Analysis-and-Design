# Ca sử dụng (Use Case)

> **M4 · Chương 3 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu chức năng](../C1-yeu-cau-va-ben-lien-quan/04-yeu-cau-chuc-nang.md), [Phân tích bên liên quan](../C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ User story](02-user-story.md)

## 1. Mục tiêu học tập
- Định nghĩa use case, tác nhân, kịch bản.
- Viết đặc tả use case dạng đầy đủ: luồng chính, luồng thay thế, luồng ngoại lệ.
- Phân biệt đặc tả use case (văn bản) với sơ đồ use case (UML).

## 2. Bối cảnh
Danh sách FR rời rạc khó cho thấy **người dùng đạt mục tiêu ra sao** từ đầu đến cuối. Ivar Jacobson (1987, 1992) đề xuất **use case** để mô tả yêu cầu dưới dạng **câu chuyện tương tác** giữa người dùng và hệ thống. Alistair Cockburn (2001) hoàn thiện cách viết thực hành.

## 3. Khái niệm cốt lõi
- **Use case:** mô tả **chuỗi tương tác** giữa một **tác nhân** và hệ thống nhằm đạt một **mục tiêu có giá trị** cho tác nhân, bao gồm cả các trường hợp thành công và thất bại.
- **Tác nhân (Actor):** vai trò bên ngoài hệ thống tương tác với nó – người hoặc hệ thống khác. **Tác nhân chính** khởi xướng để đạt mục tiêu; **tác nhân phụ** được hệ thống gọi tới (Core Banking, OTP Gateway).
- **Kịch bản (Scenario):** một đường đi cụ thể qua use case. Use case = tập các kịch bản cùng mục tiêu.

## 4. Nguyên lý hoạt động
**Mẫu đặc tả use case đầy đủ (theo Cockburn):**
| Mục | Nội dung |
|---|---|
| Mã, tên | Động từ + danh từ, theo mục tiêu của tác nhân |
| Tác nhân chính, phụ | |
| Bên liên quan và mối quan tâm | |
| Tiền điều kiện (precondition) | Điều phải đúng trước khi bắt đầu |
| Kích hoạt (trigger) | Sự kiện bắt đầu |
| Luồng chính (main success scenario) | Các bước đánh số, mỗi bước một hành động của tác nhân hoặc hệ thống |
| Luồng thay thế (alternative flows) | Rẽ nhánh vẫn đạt mục tiêu |
| Luồng ngoại lệ (exception flows) | Rẽ nhánh không đạt mục tiêu |
| Hậu điều kiện (postcondition) | Đảm bảo khi thành công / tối thiểu khi thất bại |
| Quy tắc nghiệp vụ, NFR liên quan | |

**Quan hệ giữa use case** (chi tiết ký pháp ở [M7 – Use Case Diagram](../../M7-uml/C2-so-do-hanh-vi/01-use-case-diagram.md)):
- **include:** use case A **luôn** gọi B (UC-04 include UC-10 Xác thực OTP).
- **extend:** B **có thể** chen vào A ở một điểm mở rộng khi có điều kiện.

## 5. Phân loại
**Theo mức mục tiêu (Cockburn):** mức tóm tắt (summary – mục tiêu lớn, nhiều phiên), **mức mục tiêu người dùng (user-goal)** – làm xong trong một lần ngồi, mức phổ biến nhất; mức phụ (subfunction – bước con dùng chung, như UC-10).

**Theo độ chi tiết:** ngắn gọn (brief – một đoạn), thông thường (casual), **đầy đủ (fully dressed)**.

## 6. Minh họa: UC-04 Chuyển tiền (đầy đủ)
| Mục | Nội dung |
|---|---|
| Tác nhân chính | Khách hàng (EX-01) |
| Tác nhân phụ | Core Banking (EX-04), Fraud Detection (EX-07), OTP Gateway (EX-06, qua UC-10) |
| Tiền điều kiện | Khách đã đăng nhập ứng dụng (ASM-01); phiên hội thoại `Active` |
| Kích hoạt | Khách nhắn ý định chuyển tiền |
| Hậu điều kiện thành công | `TransactionRequest` ở trạng thái `Completed`; có `AuditLog` |
| Hậu điều kiện tối thiểu | Không có tiền bị chuyển khi chưa xác thực; mọi bước được ghi kiểm toán |

**Luồng chính:**
1. Khách nhắn "chuyển 2 triệu cho Lan".
2. Hệ thống nhận diện ý định, trích xuất số tiền và người nhận (FR-02); tìm "Lan" trong danh bạ (D3).
3. Hệ thống hiển thị thông tin người nhận, số tiền, phí; hỏi xác nhận.
4. Khách xác nhận.
5. Hệ thống tạo `TransactionRequest` (`Draft` → `RiskChecking`), gửi tới Fraud Detection (FR-09); nhận điểm rủi ro 20.
6. Hệ thống áp dụng RULE-03: yêu cầu OTP → **include UC-10 Xác thực OTP**.
7. OTP đúng; hệ thống gửi lệnh tới Core Banking (FR-06 hoặc FR-07) → `Submitted`.
8. Core Banking xác nhận thành công → `Completed`; hệ thống thông báo cho khách; ghi kiểm toán (FR-13).

**Luồng thay thế:**
- 2a. Người nhận chưa có trong danh bạ: hệ thống hỏi số tài khoản và ngân hàng; đánh dấu "người nhận mới" → ở bước 6 áp dụng RULE-02 (OTP + xác nhận lại người nhận).
- 2b. Thiếu số tiền: hệ thống hỏi lại.
- 5a. Điểm rủi ro 50–79 hoặc số tiền > 50 triệu: RULE-02.
- 8a. Sau thành công, với người nhận mới, hệ thống gợi ý lưu vào danh bạ (FR-16, UC-11).

**Luồng ngoại lệ:**
- 4a. Khách hủy → `Cancelled`.
- 5b. Điểm rủi ro ≥ 80 (RULE-01) → `Rejected`; thông báo; chuyển giao nhân viên (UC-07).
- 6a. OTP sai 3 lần hoặc quá 5 phút (RULE-04) → `Cancelled`.
- 8b. Core Banking báo lỗi → `Failed`; thông báo; đề nghị chuyển nhân viên.

## 7. Ứng dụng
- Tổ chức FR theo mục tiêu người dùng; phát hiện FR thiếu (luồng ngoại lệ).
- Cơ sở cho **Activity Diagram**, **Sequence Diagram**, **ca kiểm thử** (mỗi luồng ≥ một ca).
- Ước lượng (Use Case Points [Mở rộng]).

## 8. So sánh
| | Đặc tả use case | Sơ đồ use case (UML) |
|---|---|---|
| Dạng | Văn bản có cấu trúc | Hình vẽ |
| Cho thấy | Chi tiết tương tác, luồng, ngoại lệ | Phạm vi: những use case nào, tác nhân nào |
| Giá trị chính | **Nằm ở văn bản** | Bản đồ tổng quan |

So sánh với user story ở [khái niệm tiếp theo](02-user-story.md).

## 9. Lỗi tư duy phổ biến
- **Use case quá nhỏ** ("Nhấn nút OK") hoặc quá lớn ("Quản lý ngân hàng").
- **Mô tả giao diện** ("nhấn nút xanh") thay vì ý định.
- **Chỉ viết luồng chính.** Giá trị lớn nhất thường nằm ở ngoại lệ.
- **Lạm dụng include/extend** như phân rã chức năng.

## 10. Tóm tắt
- Use case = chuỗi tương tác giữa tác nhân và hệ thống để đạt một mục tiêu có giá trị.
- Đặc tả đầy đủ: tác nhân, tiền/hậu điều kiện, luồng chính, thay thế, ngoại lệ.
- Mức user-goal là phổ biến nhất; include/extend dùng tiết chế.

**Kỹ năng thực hành cần đạt:** viết đặc tả use case đầy đủ với ít nhất hai luồng thay thế và hai luồng ngoại lệ.

## 11. Kiến thức liên quan
- Tiếp theo: [User story](02-user-story.md).
- [Use Case Diagram](../../M7-uml/C2-so-do-hanh-vi/01-use-case-diagram.md), [Activity Diagram](../../M7-uml/C2-so-do-hanh-vi/02-activity-diagram.md), [State Machine](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md).
- Nguồn: Jacobson, I. et al. (1992). *Object-Oriented Software Engineering: A Use Case Driven Approach*; Cockburn, A. (2001). *Writing Effective Use Cases*. Addison-Wesley.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ User story](02-user-story.md)
