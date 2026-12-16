# Yêu cầu chức năng (Functional Requirement, FR)

> **M4 · Chương 1 · Khái niệm 4/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md)
> [⬅️ Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md) · [➡️ Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md)

## 1. Mục tiêu học tập
- Định nghĩa yêu cầu chức năng.
- Viết FR theo mẫu chuẩn, có điều kiện, hành động, kết quả.
- Liên hệ FR với các mô hình (FDD, DFD, use case).

## 2. Bối cảnh
FR là phần mà đội phát triển "xây" trực tiếp và kiểm thử viên kiểm tra trực tiếp. Viết FR chính xác là kỹ năng cơ bản nhất của nhà phân tích.

## 3. Khái niệm cốt lõi
**Yêu cầu chức năng** mô tả **hành vi hoặc chức năng** mà hệ thống phải cung cấp: hệ thống **phải làm gì** khi nhận đầu vào nhất định, trong điều kiện nhất định – các phép tính, xử lý dữ liệu, tương tác với người dùng và hệ thống khác.

**Mẫu viết phổ biến:**
- *"Hệ thống phải [hành động] [đối tượng] [điều kiện/ràng buộc]."*
- **EARS (Easy Approach to Requirements Syntax)** [Mở rộng] (Mavin và cộng sự, 2009): *"Khi [sự kiện], hệ thống phải [phản ứng]"*; *"Nếu [điều kiện không mong muốn], thì hệ thống phải…"*; *"Trong khi [trạng thái]…"*.

Quy ước động từ: **"phải" (shall)** = bắt buộc; **"nên" (should)** = mong muốn; **"có thể" (may)** = tùy chọn.

## 4. Nguyên lý hoạt động
- Mỗi FR là **một hành vi kiểm thử được**.
- FR được tổ chức theo **chức năng** (khớp [FDD](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md)) hoặc theo **use case**.
- FR mô tả **hành vi nhìn từ ngoài**, không mô tả cấu trúc bên trong.
- Mỗi FR **truy vết lên** yêu cầu bên liên quan/BR và **xuống** thiết kế, ca kiểm thử.

## 5. Phân loại
| Loại hành vi | Ví dụ BankAssist |
|---|---|
| Nhập/tương tác | FR-01 tiếp nhận tin nhắn, duy trì ngữ cảnh phiên |
| Xử lý, tính toán | FR-02 nhận diện ý định, trích xuất tham số; FR-09 kiểm tra rủi ro trước chuyển tiền |
| Truy vấn | FR-04 tra cứu số dư; FR-05 tra cứu lịch sử giao dịch |
| Cập nhật dữ liệu | FR-16 quản lý danh bạ người nhận |
| Tích hợp | FR-08 xác thực OTP qua cổng OTP; FR-06, FR-07 gửi lệnh chuyển tiền tới Core Banking |
| Ghi nhận, giám sát | FR-13 ghi nhật ký kiểm toán; FR-14 thu thập đánh giá |
| Quản trị | FR-15 biên tập viên quản lý tài liệu tri thức |

## 6. Minh họa: viết lại FR
| Bản kém | Vấn đề | Bản tốt |
|---|---|---|
| "Hệ thống hỗ trợ chuyển tiền." | Mơ hồ, gộp nội bộ và liên ngân hàng | Tách thành **FR-06** (nội bộ) và **FR-07** (liên ngân hàng), và viết chi tiết, ví dụ FR-06: *Khi khách yêu cầu chuyển tiền tới tài khoản cùng ngân hàng, hệ thống phải thu thập người nhận, số tiền, nội dung, và chỉ gửi lệnh tới Core Banking sau khi đã qua kiểm tra rủi ro (FR-09) và xác thực OTP (FR-08).* |
| "Chatbot trả lời câu hỏi và chuyển nhân viên nếu không biết." | Hai yêu cầu trong một câu; "không biết" mơ hồ | Tách: **FR-03** trả lời từ kho tri thức kèm trích nguồn; **FR-12** chuyển hội thoại sang nhân viên kèm tóm tắt; và ghi rõ điều kiện kích hoạt: *"Nếu không tìm được tài liệu liên quan, hệ thống phải từ chối trả lời và đề nghị chuyển nhân viên."* |
| "Hệ thống dùng Kafka để ghi log." | Giải pháp | **FR-13:** Hệ thống phải ghi nhật ký kiểm toán cho mọi hành động có tác động tài chính hoặc dữ liệu (công nghệ quyết định ở thiết kế, ADR-02) |

## 7. Ứng dụng
- Nguồn của **ca kiểm thử chức năng**.
- Cơ sở **ước lượng** công việc.
- Đầu vào của **DFD** (mỗi tiến trình thực hiện một hay nhiều FR) và **use case**.

## 8. So sánh
| | FR | NFR |
|---|---|---|
| Hỏi | Hệ thống **làm gì**? | Hệ thống làm **tốt đến đâu**, trong giới hạn nào? |
| Ví dụ | Tra cứu số dư | Tra cứu trả kết quả ≤ 3 giây |
| Thiếu thì | Hệ thống không làm được việc | Hệ thống làm được nhưng không dùng được (chậm, không an toàn) |

## 9. Lỗi tư duy phổ biến
- **FR mơ hồ, gộp nhiều ý.**
- **Mô tả giao diện chi tiết** ("nút xanh bên phải") thay vì hành vi.
- **Quên luồng ngoại lệ** (OTP sai, hệ thống ngoài lỗi).
- **FR không truy vết** lên nhu cầu nào.

## 10. Tóm tắt
- FR mô tả **hệ thống phải làm gì**: hành vi, xử lý, tương tác.
- Viết một ý, kiểm thử được, dùng "phải"; có thể dùng mẫu EARS.
- FR khớp với FDD, DFD, use case và truy vết hai chiều.

**Kỹ năng thực hành cần đạt:** viết lại một FR kém thành FR đơn nhất, có điều kiện, hành động và kết quả kiểm thử được.

## 11. Kiến thức liên quan
- Tiếp theo: [Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md).
- [Use case](../C3-dac-ta-yeu-cau/01-use-case.md), [FDD](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md).
- Nguồn: ISO/IEC/IEEE 29148:2018; Wiegers & Beatty (2013) ch. 11; Mavin, A. et al. (2009). Easy Approach to Requirements Syntax (EARS). *IEEE RE'09*.

---
[⬅️ Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md) · [➡️ Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md)
