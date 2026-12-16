# Sơ đồ làn bơi (Swimlane Diagram)

> **M5 · Chương 2 · Khái niệm 2/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Flowchart](../C1-flowchart-va-dfd/02-flowchart.md), [BPMN](01-bpmn.md)
> [⬅️ BPMN](01-bpmn.md) · [➡️ Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md)

## 1. Mục tiêu học tập
- Định nghĩa sơ đồ làn bơi và mục đích phân trách nhiệm.
- Vẽ swimlane để phát hiện điểm bàn giao và chờ đợi.
- Biết swimlane xuất hiện trong flowchart, BPMN, UML.

## 2. Bối cảnh
Nhiều vấn đề quy trình không nằm trong từng bước mà ở **chỗ chuyển giao** giữa người/bộ phận: thông tin mất, chờ đợi, không ai chịu trách nhiệm. Rummler & Brache (1990) phổ biến cách vẽ quy trình theo **làn** để làm lộ ra những "khoảng trắng" giữa các bộ phận.

## 3. Khái niệm cốt lõi
**Sơ đồ làn bơi** là sơ đồ quy trình được chia thành các **làn (lane)** song song, mỗi làn đại diện một **tác nhân** (người, vai trò, bộ phận, hệ thống); mỗi hoạt động nằm trong làn của tác nhân thực hiện nó.

**Swimlane là một kỹ thuật bố cục**, không phải ký pháp riêng: có thể áp dụng cho flowchart (cross-functional flowchart), BPMN (pool/lane), UML Activity (partition).

## 4. Nguyên lý hoạt động
- Mỗi làn = một tác nhân; tên làn ở đầu.
- **Mũi tên cắt qua ranh giới làn = điểm bàn giao (handoff)** – nơi cần chú ý: dữ liệu gì được chuyển, có chờ không, ai theo dõi.
- Thời gian thường chạy từ trái sang phải (hoặc trên xuống dưới).

## 5. Phân loại
| Hướng | Khi dùng |
|---|---|
| Làn ngang | Quy trình dài, ít tác nhân |
| Làn dọc | Nhiều tác nhân, in trang dọc |
| Làn theo tổ chức | Bộ phận (CSKH, Rủi ro, CNTT) |
| Làn theo hệ thống | BankAssist, Core Banking, Hệ thống thẻ – thường dùng trong phân tích tích hợp |

## 6. Minh họa: khóa thẻ khi hệ thống thẻ lỗi (UC-05 + ngoại lệ)
```mermaid
flowchart TB
    subgraph L1["Làn: Khách hàng"]
        A1["Yêu cầu khóa thẻ"]
        A2["Chọn thẻ, xác nhận"]
        A6["Nhận thông báo<br/>đã khóa"]
    end
    subgraph L2["Làn: BankAssist"]
        B1["Lấy danh sách thẻ"]
        B2["Gửi lệnh khóa"]
        B3{"Thành công?"}
        B4["Thông báo, ghi kiểm toán"]
        B5["Chuyển giao kèm tóm tắt<br/>ưu tiên cao"]
    end
    subgraph L3["Làn: Hệ thống quản lý thẻ"]
        C1["Trả danh sách thẻ"]
        C2["Khóa thẻ / báo lỗi"]
    end
    subgraph L4["Làn: Nhân viên CSKH"]
        D1["Khóa thẻ thủ công,<br/>xác nhận với khách"]
    end
    A1 --> B1 --> C1 --> A2 --> B2 --> C2 --> B3
    B3 -->|"Có"| B4 --> A6
    B3 -->|"Không"| B5 --> D1 --> A6
```
**Cách đọc:** mỗi khung là một làn; mỗi mũi tên đi từ làn này sang làn khác là một **điểm bàn giao**. Sơ đồ có 7 điểm bàn giao; nguy hiểm nhất là B5 → D1: nếu nhân viên không nhận kịp, thẻ bị mất **chưa được khóa**. Phân tích này dẫn tới yêu cầu: chuyển giao khóa thẻ thất bại phải được **ưu tiên cao** trong hàng đợi tổng đài – một yêu cầu không thấy được khi chỉ nhìn danh sách FR. (Nhân viên làm việc qua Nền tảng tổng đài EX-09; làn được vẽ theo vai trò để làm rõ trách nhiệm.)

## 7. Ứng dụng
- Phân tích quy trình liên phòng ban, tìm điểm nghẽn.
- Xác định trách nhiệm (kết hợp ma trận RACI).
- Thiết kế tích hợp: làn theo hệ thống cho thấy các lời gọi giữa hệ thống.

## 8. So sánh
| | Swimlane | Flowchart thường | Sequence Diagram |
|---|---|---|---|
| Cho thấy ai làm | Có | Không | Có (lifeline) |
| Rẽ nhánh | Có | Có | Có (fragment alt) |
| Thời gian chi tiết từng thông điệp | Không | Không | Có |

## 9. Lỗi tư duy phổ biến
- **Quá nhiều làn** (> 6–7) – khó đọc.
- **Hoạt động nằm giữa hai làn** – trách nhiệm không rõ.
- **Bỏ qua dữ liệu chuyển qua điểm bàn giao.**

## 10. Tóm tắt
- Swimlane chia quy trình theo tác nhân; mũi tên qua ranh giới làn là điểm bàn giao.
- Là kỹ thuật bố cục dùng được với flowchart, BPMN, UML Activity.
- Mạnh trong phát hiện chờ đợi, mất thông tin, trách nhiệm mờ.

**Kỹ năng thực hành cần đạt:** vẽ swimlane cho một quy trình có ngoại lệ và chỉ ra điểm bàn giao rủi ro nhất.

## 11. Kiến thức liên quan
- Tiếp theo: [Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md).
- [Phân tích bên liên quan (RACI)](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md).
- Nguồn: Rummler, G. & Brache, A. (1990). *Improving Performance: How to Manage the White Space on the Organization Chart*. Jossey-Bass; Sharp, A. & McDermott, P. (2009). *Workflow Modeling* (2nd ed.). Artech House.

---
[⬅️ BPMN](01-bpmn.md) · [➡️ Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md)
