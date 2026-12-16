# Giai đoạn phân tích yêu cầu (Requirements Analysis Phase)

> **M3 · Chương 1 · Khái niệm 3/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Lập kế hoạch và khả thi](02-lap-ke-hoach-kha-thi.md), [Phân tích và thiết kế](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/02-phan-tich-va-thiet-ke.md)
> [⬅️ Lập kế hoạch](02-lap-ke-hoach-kha-thi.md) · [➡️ Thiết kế](04-thiet-ke.md)

## 1. Mục tiêu học tập
- Mô tả mục tiêu, hoạt động và sản phẩm của giai đoạn phân tích.
- Phân biệt mô hình hiện trạng (as-is) và mô hình mục tiêu (to-be).
- Biết các chiến lược phân tích: cải tiến, cải thiện, chuyển đổi quy trình.

## 2. Bối cảnh
Giai đoạn phân tích là nơi **SA&D phát huy nhiều nhất**. Nghiên cứu của Standish Group (báo cáo CHAOS) qua nhiều năm liên tục chỉ ra các yếu tố liên quan đến yêu cầu – thiếu thông tin từ người dùng, yêu cầu không đầy đủ, yêu cầu thay đổi – là những nguyên nhân hàng đầu khiến dự án gặp khó khăn. Phân tích tốt giảm mạnh rủi ro "xây sai thứ".

## 3. Khái niệm cốt lõi
**Giai đoạn phân tích yêu cầu (Requirements Analysis)** là giai đoạn **tìm hiểu hệ thống hiện tại và nhu cầu nghiệp vụ**, rồi xác định **hệ thống mới phải làm gì** và **tốt đến mức nào**, dưới dạng yêu cầu và mô hình phân tích được các bên liên quan xác nhận.

Hai loại mô hình:
- **Mô hình hiện trạng (As-is model):** hệ thống/quy trình **đang** vận hành thế nào.
- **Mô hình mục tiêu (To-be model):** hệ thống/quy trình **sẽ** vận hành thế nào.

Khoảng cách giữa hai mô hình là **phân tích khoảng cách (gap analysis)** – nó cho biết cần thay đổi những gì.

## 4. Nguyên lý hoạt động
Các hoạt động chính (chi tiết ở [M4](../../M4-ky-nghe-yeu-cau/README.md)):
1. **Xác định bên liên quan.**
2. **Thu thập yêu cầu (elicitation):** phỏng vấn, workshop, quan sát, bảng hỏi, phân tích tài liệu, làm mẫu thử.
3. **Mô hình hóa:** Context Diagram, FDD, DFD, BPMN, ERD khái niệm, use case.
4. **Phân tích và đặc tả:** viết yêu cầu rõ ràng, kiểm thử được; phân loại FR/NFR; ưu tiên.
5. **Xác nhận (validation):** các bên liên quan xác nhận yêu cầu đúng nhu cầu.
6. **Quản lý yêu cầu:** RTM, kiểm soát thay đổi.

Các hoạt động này **lặp nhiều vòng**, không phải tuần tự một lần.

Sản phẩm tổng hợp thường là **Đặc tả yêu cầu phần mềm (Software Requirements Specification, SRS)** hoặc, trong Agile, **product backlog** gồm user story có tiêu chí chấp nhận. Cấu trúc SRS được hướng dẫn trong chuẩn ISO/IEC/IEEE 29148.

## 5. Phân loại: chiến lược phân tích
Theo Dennis, Wixom & Roth, có ba mức tham vọng thay đổi:
| Chiến lược | Ý tưởng | Ví dụ |
|---|---|---|
| **Tự động hóa (Business Process Automation)** | Giữ quy trình, dùng máy làm thay | Cho khách tự tra số dư trên chat thay vì gọi |
| **Cải thiện (Business Process Improvement)** | Điều chỉnh quy trình cho hiệu quả hơn | Chuyển giao kèm tóm tắt để nhân viên khỏi hỏi lại |
| **Tái thiết kế (Business Process Reengineering)** | Thiết kế lại từ đầu | Phục vụ khách hoàn toàn qua hội thoại AI, tổng đài chỉ xử lý ngoại lệ |

## 6. Minh họa: phân tích hiện trạng và mục tiêu cho "khóa thẻ"
| | As-is | To-be |
|---|---|---|
| Kênh | Gọi tổng đài | Chat với BankAssist (tổng đài vẫn là kênh dự phòng) |
| Bước | Chờ máy → xác minh danh tính bằng câu hỏi → nhân viên khóa trên hệ thống thẻ | Khách đã đăng nhập app → nói "khóa thẻ" → chọn thẻ → khóa ngay (RULE-05: không cần OTP) |
| Thời gian | Trung bình 9 phút chờ + 3 phút xử lý | Dưới 1 phút |
| Khoảng cách | — | Cần: FR-10, giao diện với hệ thống thẻ, ghi kiểm toán, xử lý lỗi chuyển ngay nhân viên |

## 7. Ứng dụng
- Sản phẩm của giai đoạn này là **đầu vào bắt buộc** của thiết kế và kiểm thử (mỗi yêu cầu sinh ra ca kiểm thử).
- Mô hình as-is giúp **không bỏ sót** chức năng ẩn khi thay hệ thống cũ.
- Phân tích khoảng cách là cơ sở cho **kế hoạch chuyển đổi** ở giai đoạn triển khai.

## 8. So sánh
| | Giai đoạn phân tích | Hoạt động phân tích (M1) |
|---|---|---|
| Ý nghĩa | Một **khoảng thời gian** trong dự án | Một **loại tư duy/công việc** |
| Quan hệ | Hoạt động phân tích tập trung nhiều nhất trong giai đoạn này, nhưng cũng xuất hiện ở các giai đoạn khác (ví dụ phân tích yêu cầu thay đổi khi bảo trì) | |

## 9. Lỗi tư duy phổ biến
- **Bỏ qua as-is** vì "đằng nào cũng thay", rồi bỏ sót chức năng ẩn.
- **Phân tích quá lâu (analysis paralysis):** cố hoàn hảo trước khi làm. Cần đủ để thiết kế, và chấp nhận làm rõ dần.
- **Yêu cầu do đội kỹ thuật tự viết** mà không xác nhận với bên liên quan.
- **Lẫn thiết kế vào yêu cầu.**

## 10. Tóm tắt
- Giai đoạn phân tích xác định hệ thống **phải làm gì và tốt đến mức nào**.
- Hoạt động: bên liên quan → thu thập → mô hình hóa → đặc tả → xác nhận → quản lý; lặp nhiều vòng.
- Mô hình **as-is / to-be** và **phân tích khoảng cách**.
- Ba chiến lược: tự động hóa, cải thiện, tái thiết kế.

**Kỹ năng thực hành cần đạt:** lập bảng as-is / to-be / khoảng cách cho một quy trình.

## 11. Kiến thức liên quan
- Tiếp theo: [Thiết kế](04-thiet-ke.md).
- [Module 4 – Kỹ nghệ yêu cầu](../../M4-ky-nghe-yeu-cau/README.md) – chi tiết mọi hoạt động.
- [BPMN](../../M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/01-bpmn.md) – vẽ as-is và to-be.
- Nguồn: Dennis, Wixom & Roth (2018) ch. 3; ISO/IEC/IEEE 29148:2018.

---
[⬅️ Lập kế hoạch](02-lap-ke-hoach-kha-thi.md) · [➡️ Thiết kế](04-thiet-ke.md)
