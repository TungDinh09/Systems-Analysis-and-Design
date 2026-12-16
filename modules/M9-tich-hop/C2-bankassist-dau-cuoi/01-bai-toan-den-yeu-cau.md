# BankAssist (1): từ bài toán đến yêu cầu (Problem to Requirements)

> **M9 · Chương 2 · Khái niệm 1/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Chuỗi phân tích](../C1-quy-trinh-phan-tich-dau-cuoi/01-chuoi-phan-tich.md), [Module 4](../../M4-ky-nghe-yeu-cau/README.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Từ ngữ cảnh đến quy trình](02-ngu-canh-den-quy-trinh.md)

## 1. Mục tiêu học tập
- Đi lại bước 1–3 của chuỗi phân tích trên BankAssist như một mạch liền.
- Thấy cách mỗi yêu cầu chức năng truy ngược về yêu cầu nghiệp vụ.
- Nhận ra các quyết định phạm vi và ưu tiên đã định hình toàn bộ mô hình phía sau.

## 2. Bối cảnh
Đây là khái niệm đầu tiên của chương "đầu–cuối": thay vì học kỹ thuật mới, ta **đọc lại toàn bộ BankAssist theo chuỗi**, nối các sản phẩm đã rải rác qua M1–M8. Mọi mã định danh lấy từ [sổ đăng ký case study](../../../case-study/bankassist.md).

## 3. Khái niệm cốt lõi
Ba bước đầu của chuỗi biến **vấn đề kinh doanh** thành **yêu cầu kiểm chứng được**:
| Bước | Đầu vào | Đầu ra BankAssist |
|---|---|---|
| 1 Hiểu bài toán | 40.000 cuộc gọi/ngày, 70% lặp lại, chờ 9 phút | Tuyên bố mục đích; BR-01…04; SH-01…10 |
| 2 Xác định ranh giới | Mục đích, bên liên quan | Trong/ngoài phạm vi; EX-01…09; giả định ranh giới (Chat Widget nhúng, khách đã đăng nhập) |
| 3 Yêu cầu | BR, SH, ranh giới | FR-01…16; NFR-01…08; CON-01…04; ASM-01…03; UC-01…11; user story và tiêu chí chấp nhận |

## 4. Nguyên lý hoạt động
- **Mỗi FR có "Truy vết về" một BR** – không có FR mồ côi.
- **NFR được viết đo được** (≤ 3 giây cho 95%, 99,9%/tháng) để kiểm thử và để chọn kiến trúc ở bước 8.
- **Ràng buộc** (CON-01 không sửa Core Banking, CON-03 dữ liệu tại Việt Nam) khóa sớm các lựa chọn thiết kế.
- **Ưu tiên** (MoSCoW) và chia đợt phát hành quyết định mô hình nào cần chi tiết trước.

## 5. Phân loại sản phẩm của bước 1–3
| Loại | Sản phẩm | Học ở |
|---|---|---|
| Định hướng | Tuyên bố mục đích, BR | [Yêu cầu nghiệp vụ](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md) |
| Con người | Danh sách và lưới quyền lực/quan tâm SH | [Phân tích bên liên quan](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md) |
| Ranh giới | Phạm vi, tác nhân ngoài | [Ranh giới](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md) |
| Đặc tả | FR, NFR, CON/ASM, UC, story, tiêu chí chấp nhận | [M4 Chương 3](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/00-tong-quan.md) |
| Quản lý | Ưu tiên, RTM | [Ưu tiên hóa](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/08-uu-tien-hoa.md), [RTM](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md) |

## 6. Minh họa: một nhánh truy vết hoàn chỉnh – BR-03 "không tăng gian lận"
```mermaid
flowchart LR
    BR3["BR-03<br/>Không tăng tổn thất gian lận"] --> SH5["SH-05 Khối rủi ro<br/>(nguồn của BR)"]
    BR3 --> F8["FR-08 Xác thực OTP"]
    BR3 --> F9["FR-09 Kiểm tra rủi ro"]
    BR3 --> F10["FR-10 Khóa thẻ"]
    F9 --> R["RULE-01..03<br/>ngưỡng điểm rủi ro"]
    F8 --> R4["RULE-04, RULE-05"]
    F9 --> UC4["UC-04 Chuyển tiền"]
    F8 --> UC10["UC-10 Xác thực OTP"]
    F10 --> UC5["UC-05 Khóa thẻ"]
    UC4 --> AC["Tiêu chí chấp nhận:<br/>Given người nhận mới<br/>When xác nhận chuyển<br/>Then yêu cầu xác nhận lại + OTP"]
```
**Cách đọc:** từ một yêu cầu nghiệp vụ, đi xuống FR, quy tắc nghiệp vụ, use case và tới tiêu chí chấp nhận dạng Given–When–Then (tương ứng ca kiểm thử TC-UC04-03). Chú ý FR-10 (khóa thẻ) phục vụ cả BR-01 và BR-03 – lý do RULE-05 cho khóa thẻ **không cần OTP**: giảm thiệt hại nhanh quan trọng hơn xác thực thêm.

**Quyết định phạm vi định hình phần sau:**
- Ứng dụng di động là **hệ thống ngoài** → Chat Widget là client mỏng ([Client-Server](../../M8-kien-truc/C2-kieu-kien-truc/02-client-server.md)).
- Mạng liên ngân hàng **không** là tác nhân trực tiếp → chỉ Core Banking là đầu mối, giảm số tích hợp.
- Chia ba đợt: đợt 1 FR-01..03, FR-12, FR-14, FR-15 và FR-13 (kiểm toán – xuyên suốt, mở rộng theo từng đợt); đợt 2 thêm FR-04, FR-05, FR-10; đợt 3 thêm FR-06..09, FR-11, FR-16.

## 7. Ứng dụng
- Mẫu cho việc mở đầu một dự án phân tích mới.
- Kiểm tra nhanh: mọi FR có BR? mọi BR có FR? mọi NFR đo được?

## 8. So sánh
| | Bước 1–3 (khái niệm này) | Bước 4–8 (các khái niệm sau) |
|---|---|---|
| Hỏi | Cần gì, vì sao | Tổ chức và hiện thực thế nào |
| Ngôn ngữ | Nghiệp vụ | Mô hình kỹ thuật |
| Người đọc chính | Bên liên quan | Đội phân tích – thiết kế |

## 9. Lỗi tư duy phổ biến
- **Nhảy thẳng vào giải pháp** ("dùng LLM để…") trước khi có BR đo được.
- **Quên bên liên quan không dùng hệ thống** (SH-05, SH-07, SH-09) – họ lại là nguồn của BR-03, BR-04.
- **NFR viết chung chung** – không chọn được kiến trúc ở bước 8.

## 10. Tóm tắt
- Bước 1–3: bài toán → mục đích, BR, SH → ranh giới → FR, NFR, CON, UC, tiêu chí chấp nhận.
- Mọi FR truy ngược về BR; NFR đo được; ràng buộc khóa sớm lựa chọn.
- Quyết định phạm vi và đợt phát hành định hình mọi mô hình phía sau.

**Kỹ năng thực hành cần đạt:** dựng một nhánh truy vết đầy đủ từ một BR tới tiêu chí chấp nhận và nêu quyết định phạm vi ảnh hưởng tới thiết kế.

## 11. Kiến thức liên quan
- Tiếp theo: [Từ ngữ cảnh đến quy trình](02-ngu-canh-den-quy-trinh.md).
- Nguồn: IIBA (2015). *BABOK v3*; ISO/IEC/IEEE 29148:2018; Wiegers, K., & Beatty, J. (2013). *Software Requirements* (3rd ed.).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Từ ngữ cảnh đến quy trình](02-ngu-canh-den-quy-trinh.md)
