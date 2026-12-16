# Hội thảo yêu cầu (Requirements Workshop / JAD)

> **M4 · Chương 2 · Khái niệm 3/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phỏng vấn](02-phong-van.md)
> [⬅️ Phỏng vấn](02-phong-van.md) · [➡️ Quan sát](04-quan-sat.md)

## 1. Mục tiêu học tập
- Định nghĩa workshop yêu cầu và JAD.
- Nêu các vai trò và cấu trúc một buổi workshop.
- Biết khi nào workshop hiệu quả hơn phỏng vấn.

## 2. Bối cảnh
Khi nhiều bộ phận có quan điểm khác nhau (CSKH muốn nhanh, rủi ro muốn chặt, pháp chế muốn an toàn), phỏng vấn riêng từng người sẽ cho ra các yêu cầu mâu thuẫn, rồi nhà phân tích phải "chạy qua chạy lại". Đưa họ vào cùng một phòng giúp **giải quyết mâu thuẫn trực tiếp** và đạt đồng thuận nhanh. IBM phát triển phương pháp **JAD (Joint Application Design/Development)** cuối thập niên 1970 dựa trên ý tưởng này.

## 3. Khái niệm cốt lõi
**Workshop yêu cầu** là buổi làm việc **có cấu trúc, có điều phối**, tập hợp các bên liên quan chủ chốt để **cùng xác định, làm rõ, ưu tiên** yêu cầu hoặc ra quyết định trong thời gian giới hạn.

**JAD** là dạng workshop chính thức, thường kéo dài một đến vài ngày, với vai trò và quy trình rõ ràng.

## 4. Nguyên lý hoạt động
**Vai trò:**
| Vai trò | Nhiệm vụ |
|---|---|
| Người điều phối (facilitator) | Trung lập, dẫn dắt, giữ đúng mục tiêu và thời gian |
| Thư ký (scribe) | Ghi quyết định, vấn đề mở, yêu cầu |
| Nhà tài trợ / người quyết định | Chốt khi không đồng thuận |
| Người tham gia | Đại diện các nhóm bên liên quan |
| Quan sát viên kỹ thuật | Trả lời khả thi kỹ thuật |

**Cấu trúc:**
1. **Trước:** mục tiêu, chương trình, tài liệu đọc trước, chọn 6–12 người.
2. **Trong:** quy tắc làm việc → trình bày bối cảnh → hoạt động (động não, vẽ quy trình trên bảng, viết kịch bản, bỏ phiếu ưu tiên) → tổng kết quyết định và vấn đề mở.
3. **Sau:** biên bản trong 24–48 giờ, theo dõi vấn đề mở.

## 5. Phân loại
| Loại | Mục đích |
|---|---|
| JAD | Xác định yêu cầu, thiết kế cùng người dùng |
| Workshop ưu tiên | Bỏ phiếu, MoSCoW |
| Story mapping workshop | Xây bản đồ user story (Agile) |
| Event storming [Mở rộng] | Khám phá miền nghiệp vụ qua sự kiện (Brandolini) |
| Workshop trực tuyến | Dùng bảng trắng số; cần điều phối kỹ hơn |

## 6. Minh họa: workshop quy tắc rủi ro chuyển tiền BankAssist
- **Mục tiêu:** chốt quy tắc khi nào cần OTP, khi nào xác nhận lại, khi nào từ chối.
- **Người tham gia:** SH-05 Rủi ro, SH-07 Pháp chế, SH-02 Nhân viên CSKH, SH-03 Trưởng CSKH, đại diện SH-06 CNTT (khả năng của Fraud Detection), SH-04 quyết định cuối.
- **Hoạt động:** liệt kê kịch bản gian lận đã gặp → thảo luận ngưỡng điểm rủi ro → vẽ bảng quyết định trên bảng trắng → bỏ phiếu ngưỡng số tiền.
- **Kết quả:** RULE-01, RULE-02, RULE-03; vấn đề mở: "người nhận mới" định nghĩa thế nào (chưa có trong danh bạ D3 hay chưa từng giao dịch?) → giao SH-05 trả lời trong 1 tuần.

## 7. Ứng dụng
- Yêu cầu **liên phòng ban**, có mâu thuẫn.
- Cần **đồng thuận nhanh**, lịch dự án gấp.
- Ưu tiên hóa, chốt phạm vi.

## 8. So sánh
| | Workshop | Phỏng vấn riêng |
|---|---|---|
| Thời gian lịch | Ngắn (gom một buổi) | Dài (nhiều buổi) |
| Chuẩn bị | Nhiều | Ít hơn |
| Mâu thuẫn | Giải quyết tại chỗ | Phát hiện sau |
| Rủi ro | Người nói nhiều/có quyền lấn át | Thiếu góc nhìn chung |

## 9. Lỗi tư duy phổ biến
- **Không có điều phối viên trung lập** – nhà phân tích vừa điều phối vừa bảo vệ ý kiến riêng.
- **Mời quá nhiều người.**
- **Thiếu người có quyền quyết định** – không chốt được gì.
- **Hiện tượng tư duy bầy đàn (groupthink)** – mọi người đồng ý theo người có quyền lực.

## 10. Tóm tắt
- Workshop = buổi làm việc có điều phối để cùng xác định, ưu tiên, quyết định; JAD là dạng chính thức.
- Vai trò: điều phối, thư ký, người quyết định, người tham gia.
- Mạnh khi yêu cầu liên phòng ban và có mâu thuẫn.

**Kỹ năng thực hành cần đạt:** thiết kế chương trình workshop với mục tiêu, người tham gia, hoạt động và sản phẩm đầu ra.

## 11. Kiến thức liên quan
- Tiếp theo: [Quan sát](04-quan-sat.md).
- [Decision table](../../M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md), [Ưu tiên hóa](08-uu-tien-hoa.md).
- Nguồn: Wood, J. & Silver, D. (1995). *Joint Application Development* (2nd ed.). Wiley; Gottesdiener, E. (2002). *Requirements by Collaboration*. Addison-Wesley.

---
[⬅️ Phỏng vấn](02-phong-van.md) · [➡️ Quan sát](04-quan-sat.md)
