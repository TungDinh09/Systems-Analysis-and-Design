# Mô hình hóa quy trình từ tổng quát đến chi tiết (Process Modeling from High-level to Detailed)

> **M5 · Chương 2 · Khái niệm 4/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân mức và cân bằng DFD](../C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md), [BPMN](01-bpmn.md), [Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md)
> [⬅️ Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md) · [➡️ Chương 3](../C3-logic-quyet-dinh/00-tong-quan.md)

## 1. Mục tiêu học tập
- Mô tả các mức chi tiết của mô hình quy trình.
- Chọn sơ đồ phù hợp cho từng mức và từng người đọc.
- Giữ liên kết nhất quán giữa các mức.

## 2. Bối cảnh
Người mới thường mở công cụ và vẽ ngay một sơ đồ chi tiết với hàng chục bước – rồi lạc. Cách làm hiệu quả là **đi từ ngoài vào trong, từ trên xuống dưới** ([top-down](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/02-top-down-bottom-up.md)): trước tiên thấy toàn cảnh, rồi mới chi tiết hóa nơi cần thiết.

## 3. Khái niệm cốt lõi
**Mô hình hóa từ tổng quát đến chi tiết** là cách tổ chức các mô hình quy trình thành **các mức trừu tượng**, mỗi mức trả lời câu hỏi ở độ phân giải khác nhau và **liên kết được** với mức trên và dưới.

## 4. Nguyên lý hoạt động
**Thang mức gợi ý (APQC Process Classification Framework và thực hành BPM):**
| Mức | Câu hỏi | Sơ đồ phù hợp | BankAssist |
|---|---|---|---|
| 0 – Ngữ cảnh | Hệ thống trao đổi gì với bên ngoài? | Context Diagram | 1 tiến trình, 8 thực thể ngoài |
| 1 – Bản đồ quy trình / chức năng | Có những nhóm quy trình/chức năng nào? | FDD, DFD mức 0, chuỗi giá trị | P1…P7 |
| 2 – Quy trình đầu-cuối | Một quy trình chạy qua các bên ra sao? | BPMN (mức mô tả), swimlane | Chuyển giao; khóa thẻ |
| 3 – Luồng chi tiết | Các bước, nhánh, ngoại lệ của một use case? | Activity Diagram, BPMN (mức phân tích), DFD mức 1 | UC-04 Chuyển tiền; P5 mức 1 |
| 4 – Logic | Với điều kiện X thì làm gì? | Decision table/tree, flowchart thuật toán | RULE-01…05; xác thực OTP |

**Nguyên tắc liên kết:**
- Mỗi phần tử mức dưới **thuộc về** một phần tử mức trên (5.2 thuộc P5; UC-04 thuộc chức năng 4).
- Thực thể ngoài, kho dữ liệu, tên hoạt động **giữ nguyên** qua các mức.
- Chỉ chi tiết hóa **nơi có rủi ro hoặc mơ hồ** – không cần vẽ mức 3 cho mọi thứ.

## 5. Phân loại người đọc
| Người đọc | Mức thường cần |
|---|---|
| Lãnh đạo, nhà tài trợ | 0–1 |
| Chủ quy trình nghiệp vụ | 1–2 |
| Nhà phân tích, kiểm thử viên | 2–4 |
| Lập trình viên | 3–4 |

## 6. Minh họa: lần theo "chuyển tiền" qua các mức
```mermaid
flowchart TB
    M0["Mức 0 · Context Diagram<br/>BankAssist ↔ Core Banking: lệnh chuyển tiền"]
    M1["Mức 1 · DFD mức 0<br/>P5 Xử lý giao dịch"]
    M2["Mức 2 · BPMN<br/>Khách – BankAssist – Core Banking"]
    M3a["Mức 3 · Activity Diagram UC-04"]
    M3b["Mức 3 · DFD mức 1 của P5<br/>5.1 … 5.5"]
    M4a["Mức 4 · Decision table<br/>RULE-01…03"]
    M4b["Mức 4 · Flowchart<br/>Xác thực OTP, RULE-04"]
    M0 --> M1 --> M2
    M2 --> M3a
    M1 --> M3b
    M3a --> M4a
    M3b --> M4a
    M3a --> M4b
```
**Cách đọc:** mỗi khối là một sơ đồ ở một mức; mũi tên là quan hệ "chi tiết hóa". Cùng một quy tắc (RULE-02) xuất hiện ở mức 3 (điều kiện canh trong Activity Diagram) và được đặc tả đầy đủ ở mức 4 (bảng quyết định). Hai nhánh mức 3 là hai góc nhìn bổ sung: Activity (điều khiển) và DFD mức 1 (dữ liệu).

## 7. Ứng dụng
- Lập kế hoạch tài liệu phân tích: mức nào cần cho ai.
- Định hướng người mới: đọc từ mức 0 xuống.
- Kiểm tra nhất quán giữa các mức ([M9](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md)).

## 8. So sánh
| | Đi từ tổng quát (top-down) | Đi từ chi tiết (bottom-up) |
|---|---|---|
| Bắt đầu | Context, bản đồ quy trình | Quan sát từng bước công việc |
| Mạnh | Phạm vi rõ, nhất quán | Bám thực tế, không bỏ sót chi tiết |
| Thực tế | Kết hợp: khung từ trên xuống, kiểm chứng từ dưới lên |  |

## 9. Lỗi tư duy phổ biến
- **Bắt đầu ở mức 3–4** khi chưa có mức 0–1.
- **Trộn mức trong một sơ đồ** (bước "Quản lý giao dịch" cạnh bước "Kiểm tra mã OTP 6 chữ số").
- **Đổi tên giữa các mức** – mất liên kết.
- **Vẽ chi tiết mọi thứ** dù không có rủi ro.

## 10. Tóm tắt
- Tổ chức mô hình quy trình thành các mức: ngữ cảnh → bản đồ → đầu-cuối → luồng chi tiết → logic.
- Mỗi mức có sơ đồ và người đọc phù hợp; các mức phải liên kết và giữ tên.
- Chỉ chi tiết hóa nơi cần thiết.

**Kỹ năng thực hành cần đạt:** lập bảng các sơ đồ cần cho một chức năng theo từng mức và người đọc.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 3 – Logic quyết định](../C3-logic-quyet-dinh/00-tong-quan.md).
- [Top-down và bottom-up](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/02-top-down-bottom-up.md), [Chọn sơ đồ theo góc nhìn](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md).
- Nguồn: APQC Process Classification Framework (PCF); Dumas et al. (2018) ch. 2; Silver (2011).

---
[⬅️ Activity Diagram cho quy trình](03-activity-diagram-quy-trinh.md) · [➡️ Chương 3](../C3-logic-quyet-dinh/00-tong-quan.md)
