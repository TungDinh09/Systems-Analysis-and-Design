# Tổng quan mô hình hóa quy trình (Process Modeling Overview)

> **M5 · Chương 1 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Cấu trúc tĩnh và hành vi động](../../M1-tu-duy-he-thong/C2-hanh-vi-he-thong/04-cau-truc-tinh-hanh-vi-dong.md), [Context Diagram](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Flowchart](02-flowchart.md)

## 1. Mục tiêu học tập
- Định nghĩa mô hình quy trình và lý do mô hình hóa.
- Phân biệt các góc nhìn: luồng điều khiển, luồng dữ liệu, trách nhiệm, quyết định.
- Biết chọn loại sơ đồ quy trình phù hợp với câu hỏi.

## 2. Bối cảnh
Yêu cầu viết bằng chữ khó cho thấy **trình tự**, **ai làm**, **dữ liệu đi đâu**, **rẽ nhánh khi nào**. Sơ đồ quy trình biểu diễn trực quan những điều này, giúp bên liên quan và đội phát triển nhìn cùng một bức tranh và phát hiện khoảng trống (bước thiếu, dữ liệu không có nguồn, nhánh không có kết thúc).

## 3. Khái niệm cốt lõi
- **Quy trình (Process):** tập **hoạt động có thứ tự** biến đầu vào thành đầu ra để đạt một mục tiêu – chính là [IPO](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/07-ipo.md) ở mức hoạt động.
- **Mô hình quy trình (Process model):** biểu diễn **hành vi động** của hệ thống hoặc tổ chức: các hoạt động, thứ tự, điều kiện, người thực hiện, dữ liệu.

## 4. Nguyên lý hoạt động
Mỗi loại sơ đồ trả lời một câu hỏi chính:
| Câu hỏi | Góc nhìn | Sơ đồ |
|---|---|---|
| Các bước theo thứ tự nào, rẽ nhánh ra sao? | Luồng điều khiển (control flow) | [Flowchart](02-flowchart.md), [Activity Diagram](../C2-bpmn-swimlane-activity/03-activity-diagram-quy-trinh.md) |
| Dữ liệu đi từ đâu, biến đổi ở đâu, lưu ở đâu? | Luồng dữ liệu (data flow) | [DFD](03-dfd.md) |
| Ai làm bước nào, bàn giao ở đâu? | Trách nhiệm | [Swimlane](../C2-bpmn-swimlane-activity/02-swimlane.md), [BPMN](../C2-bpmn-swimlane-activity/01-bpmn.md) |
| Với điều kiện này thì làm gì? | Logic quyết định | [Decision tree](../C3-logic-quyet-dinh/01-decision-tree.md), [Decision table](../C3-logic-quyet-dinh/02-decision-table.md) |

**Mức trừu tượng:** mô hình quy trình đi từ tổng quát (Context Diagram, DFD mức 0, BPMN mức cao) tới chi tiết (DFD mức 1, Activity Diagram một use case, bảng quyết định một quy tắc) – xem [Từ tổng quát đến chi tiết](../C2-bpmn-swimlane-activity/04-tu-tong-quat-den-chi-tiet.md).

## 5. Phân loại
| Theo | Loại |
|---|---|
| Đối tượng | Quy trình nghiệp vụ (tổ chức làm gì) / Quy trình hệ thống (phần mềm làm gì) |
| Thời điểm | As-is (hiện trạng) / To-be (mục tiêu) |
| Trường phái | Cấu trúc (Flowchart, DFD) / Hướng đối tượng (UML Activity) / Quản trị quy trình nghiệp vụ (BPMN) |
| Mức độ | Tổng quan / Chi tiết |

## 6. Minh họa: một quy trình BankAssist, bốn góc nhìn
Quy trình "khách khóa thẻ" (UC-05):
- **Flowchart:** nhận yêu cầu → lấy danh sách thẻ → khách chọn → xác nhận? → gửi lệnh → thành công? → thông báo / chuyển nhân viên.
- **DFD:** Khách gửi "yêu cầu khóa thẻ" → P5 Xử lý giao dịch → "lệnh khóa thẻ" tới Hệ thống quản lý thẻ; P5 ghi `TransactionRequest` vào D4; sự kiện tới P7 ghi D5.
- **Swimlane:** làn Khách – làn BankAssist – làn Hệ thống thẻ – làn Nhân viên (khi lỗi).
- **Decision table:** RULE-05 – khóa: không OTP; mở khóa: có OTP.

Mỗi góc nhìn làm lộ một loại khoảng trống khác: flowchart lộ nhánh thiếu; DFD lộ dữ liệu không có nguồn; swimlane lộ bàn giao không rõ; bảng quyết định lộ tổ hợp điều kiện chưa xét.

## 7. Ứng dụng
- Phân tích as-is, thiết kế to-be, phân tích khoảng cách.
- Giao tiếp với bên liên quan và đội phát triển.
- Sinh ca kiểm thử từ các nhánh.

## 8. So sánh
| | Mô hình quy trình | Mô hình dữ liệu (M6) | Mô hình cấu trúc (M7, M8) |
|---|---|---|---|
| Biểu diễn | Hành vi động | Thông tin được lưu | Thành phần và quan hệ |
| Câu hỏi | Làm gì, thứ tự, ai | Lưu gì, quan hệ gì | Gồm những phần nào |

## 9. Lỗi tư duy phổ biến
- **Một sơ đồ cho mọi câu hỏi** – nhồi luồng dữ liệu, trách nhiệm, quyết định vào một hình.
- **Vẽ quá chi tiết quá sớm.**
- **Không nói rõ as-is hay to-be.**
- **Lẫn ký pháp** (vẽ kho dữ liệu trong flowchart, vẽ quyết định trong DFD).

## 10. Tóm tắt
- Mô hình quy trình biểu diễn hành vi động: hoạt động, thứ tự, điều kiện, người, dữ liệu.
- Mỗi loại sơ đồ trả lời một câu hỏi: điều khiển, dữ liệu, trách nhiệm, quyết định.
- Đi từ tổng quát tới chi tiết; phân biệt as-is và to-be.

**Kỹ năng thực hành cần đạt:** chọn đúng loại sơ đồ cho một câu hỏi phân tích cụ thể.

## 11. Kiến thức liên quan
- Tiếp theo: [Flowchart](02-flowchart.md).
- [Chọn sơ đồ theo góc nhìn (M9)](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 4–5; Dumas, M. et al. (2018). *Fundamentals of Business Process Management* (2nd ed.). Springer.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Flowchart](02-flowchart.md)
