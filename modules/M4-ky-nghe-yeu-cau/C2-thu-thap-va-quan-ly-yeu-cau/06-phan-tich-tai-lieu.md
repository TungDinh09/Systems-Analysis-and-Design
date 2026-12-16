# Phân tích tài liệu (Document Analysis)

> **M4 · Chương 2 · Khái niệm 6/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan thu thập](01-tong-quan-thu-thap.md)
> [⬅️ Bảng hỏi](05-bang-hoi.md) · [➡️ Làm mẫu thử](07-lam-mau-thu.md)

## 1. Mục tiêu học tập
- Định nghĩa phân tích tài liệu và các nguồn tài liệu thường dùng.
- Rút quy tắc nghiệp vụ, thuật ngữ, dữ liệu từ tài liệu.
- Biết rủi ro tài liệu lỗi thời.

## 2. Bối cảnh
Trước khi hỏi ai, nhà phân tích nên đọc những gì đã có: quy trình, quy định, mẫu biểu, báo cáo, tài liệu hệ thống cũ. Việc này giúp hỏi đúng câu, dùng đúng thuật ngữ của tổ chức, và không làm mất thời gian bên liên quan với điều đã được ghi sẵn.

## 3. Khái niệm cốt lõi
**Phân tích tài liệu** là kỹ thuật thu thập yêu cầu bằng cách **nghiên cứu có hệ thống các tài liệu hiện có** để rút ra quy tắc nghiệp vụ, quy trình, dữ liệu, thuật ngữ và ràng buộc.

## 4. Nguyên lý hoạt động
1. **Xác định tài liệu liên quan** và nguồn.
2. **Đánh giá độ tin cậy:** phiên bản, ngày cập nhật, người phê duyệt.
3. **Đọc và trích xuất:** quy tắc ("nếu… thì…"), thực thể dữ liệu, trường dữ liệu, bước quy trình, thuật ngữ.
4. **Ghi câu hỏi mở** cho phỏng vấn/workshop.
5. **Xác nhận** với chủ sở hữu tài liệu rằng tài liệu còn đúng với thực tế.

## 5. Phân loại nguồn
| Nguồn | Rút ra được |
|---|---|
| Quy định pháp luật, chính sách nội bộ | Ràng buộc, NFR bảo mật, lưu trữ |
| Quy trình nghiệp vụ (SOP) | Bước, vai trò, quy tắc |
| Mẫu biểu, màn hình hệ thống cũ | Trường dữ liệu, kiểm tra hợp lệ |
| Báo cáo | Chỉ số, nhu cầu thông tin |
| Tài liệu API của hệ thống ngoài | Giao diện, giới hạn |
| Nhật ký, bản ghi cuộc gọi | Tần suất, ý định, vấn đề thật |

## 6. Minh họa: tài liệu cho BankAssist
| Tài liệu | Rút ra |
|---|---|
| Biểu phí dịch vụ 2026 | Nội dung cho Kho tri thức (D2); thuật ngữ chuẩn ("phí duy trì tài khoản") |
| Quy định nội bộ về xác thực giao dịch điện tử | Ngưỡng cần xác thực mạnh → đầu vào RULE-02; NFR-04 |
| Tài liệu API Core Banking | Ràng buộc CON-01, khả năng tra cứu 90 ngày → giới hạn trong FR-05 |
| 500 bản ghi cuộc gọi đã ẩn danh | 70% yêu cầu lặp lại → BR-01; danh sách ý định ưu tiên |
| Kịch bản trả lời của tổng đài | Cách diễn đạt mẫu, câu trả lời chuẩn |

**Phát hiện điển hình:** quy trình viết "khóa thẻ cần xác minh 3 câu hỏi bảo mật" nhưng quan sát cho thấy nhân viên đôi khi bỏ qua khi khách gấp. Với BankAssist, khách đã đăng nhập (ASM-01) nên RULE-05 cho phép khóa thẻ không cần OTP – quy định cần được pháp chế xác nhận lại cho kênh mới.

## 7. Ứng dụng
- **Bước đầu tiên** trước mọi kỹ thuật khác.
- Thay thế hệ thống cũ: tài liệu và màn hình cũ là nguồn yêu cầu dữ liệu.
- Tuân thủ: quy định là nguồn ràng buộc bắt buộc.

## 8. So sánh
| | Phân tích tài liệu | Quan sát |
|---|---|---|
| Cho biết | Cách **được quy định** | Cách **thực sự làm** |
| Chi phí | Thấp | Cao |
| Rủi ro | Lỗi thời | Hiệu ứng người quan sát |

## 9. Lỗi tư duy phổ biến
- **Tin tài liệu tuyệt đối** – tài liệu thường lỗi thời.
- **Bỏ qua tài liệu** và hỏi bên liên quan những điều đã ghi sẵn.
- **Sao chép quy trình cũ** sang hệ thống mới mà không hỏi "vì sao có bước này?".

## 10. Tóm tắt
- Phân tích tài liệu rút quy tắc, dữ liệu, thuật ngữ, ràng buộc từ tài liệu có sẵn.
- Nên làm đầu tiên; phải đánh giá độ tin cậy và xác nhận với thực tế.

**Kỹ năng thực hành cần đạt:** đọc một tài liệu quy định và trích ra danh sách quy tắc "nếu… thì…", thực thể dữ liệu và câu hỏi mở.

## 11. Kiến thức liên quan
- Tiếp theo: [Làm mẫu thử](07-lam-mau-thu.md).
- [Data dictionary](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/01-data-dictionary.md), [Decision table](../../M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md).
- Nguồn: IIBA (2015). *BABOK v3* §10.18 (Document Analysis).

---
[⬅️ Bảng hỏi](05-bang-hoi.md) · [➡️ Làm mẫu thử](07-lam-mau-thu.md)
