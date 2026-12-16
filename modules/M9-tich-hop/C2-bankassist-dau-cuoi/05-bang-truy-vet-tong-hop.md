# BankAssist (5): bảng truy vết tổng hợp (Consolidated Traceability Matrix)

> **M9 · Chương 2 · Khái niệm 5/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [RTM](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md), [Truy vết xuyên mô hình](../C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md)
> [⬅️ Kiến trúc và triển khai](04-kien-truc-trien-khai.md) · [➡️ Về README giáo trình](../../../README.md)

## 1. Mục tiêu học tập
- Đọc bảng truy vết đầy đủ của BankAssist: 16 FR qua mọi mô hình.
- Dùng bảng để trả lời câu hỏi độ phủ, tác động, kế hoạch phát hành.
- Nhận diện ô trống và hiểu chúng nói gì.

## 2. Bối cảnh
RTM ở M4 chỉ có 8 dòng mẫu vì lúc đó chưa có đủ mô hình. Sau M5–M8, mọi cột đã có dữ liệu. Bảng này là **sản phẩm tổng kết** của toàn bộ giáo trình: mỗi dòng là một yêu cầu đi xuyên qua mọi mô hình.

## 3. Khái niệm cốt lõi
**Bảng truy vết tổng hợp:** RTM mở rộng có một cột cho **mỗi loại mô hình** trong chuỗi phân tích, cộng cột đợt phát hành và ca kiểm thử.
Cột: FR · BR · Use case · Chức năng FDD · Process DFD · Thực thể · Container · Đợt · Ca kiểm thử.

## 4. Nguyên lý hoạt động
- **Đọc theo dòng:** một yêu cầu được hiện thực và kiểm thử ở đâu.
- **Đọc theo cột:** một mô hình/thành phần phục vụ những yêu cầu nào (ví dụ CT-03 phục vụ FR-04…11, FR-16).
- **Ô trống** là tín hiệu: thiếu sót, hoặc yêu cầu không cần phần tử đó (ghi "—" có chủ đích).

## 5. Phân loại ô trong bảng
| Ký hiệu | Nghĩa |
|---|---|
| Mã cụ thể | Liên kết đã xác lập |
| — | Không áp dụng, có chủ đích |
| *(chưa có)* | Lỗ hổng cần xử lý |
| `xx-*` | Nhóm ca kiểm thử theo use case, chi tiết trong bộ kiểm thử |

## 6. Minh họa: bảng truy vết đầy đủ
| FR | BR | UC | FDD | DFD | Thực thể | Container | Đợt | Ca kiểm thử |
|---|---|---|---|---|---|---|---|---|
| FR-01 Tin nhắn, phiên | BR-01, BR-02 | UC-01…08 (điểm vào) | 1.1, 1.2 | P1 | `Customer`, `Conversation`, `Message` | CT-01, CT-02, CT-05 | 1 | TC-UC01-* |
| FR-02 Ý định, tham số | BR-01 | (dùng chung) | 2.1, 2.2, 2.3 | P2 | — | CT-02 | 1 | TC-UC01-*, TC-UC04-* |
| FR-03 Tri thức có trích nguồn | BR-01 | UC-01 | 3.1, 3.2 | P3 (+P2) | `KnowledgeDocument`, `DocumentChunk` | CT-02, CT-06 | 1 | TC-UC01-01…05 |
| FR-04 Số dư | BR-01 | UC-02 | 4.1 | P4 | — (đọc từ Core Banking) | CT-03 | 2 | TC-UC02-* |
| FR-05 Lịch sử 90 ngày | BR-01 | UC-03 | 4.1 | P4 | — (đọc từ Core Banking) | CT-03 | 2 | TC-UC03-* |
| FR-06 Chuyển nội bộ | BR-01 | UC-04 | 4.2 | P5 (5.1, 5.4) | `TransactionRequest` | CT-03 | 3 | TC-UC04-01…08 |
| FR-07 Chuyển liên ngân hàng | BR-01 | UC-04 | 4.2 | P5 (5.1, 5.4) | `TransactionRequest` | CT-03 | 3 | TC-UC04-* |
| FR-08 OTP | BR-03, BR-04 | UC-10 | 4.4 | P5 (5.3) | `OtpChallenge` | CT-03 | 3 | TC-UC10-01…04 |
| FR-09 Kiểm tra rủi ro | BR-03 | UC-04 | 4.5 | P5 (5.2) | `TransactionRequest` (`riskScore`) | CT-03 | 3 | TC-UC04-03, 05, 06 |
| FR-10 Khóa thẻ | BR-01, BR-03 | UC-05 | 4.3 | P5 (5.5) | `TransactionRequest` (`cardLock`) | CT-03 | 2 | TC-UC05-01…03 |
| FR-11 Mở khóa thẻ | BR-01 | UC-06 | 4.3 (+4.4) | P5 (5.5, 5.3) | `TransactionRequest`, `OtpChallenge` | CT-03 | 3 | TC-UC06-* |
| FR-12 Chuyển giao | BR-01 | UC-07 | 5.1, 5.2 | P6 | `HandoffRequest` | CT-02 | 1 | TC-UC07-01…03 |
| FR-13 Kiểm toán | BR-04 | (nhiều) | 6.1 | P7 | `AuditLog` | CT-07, CT-08, CT-09 | 1 (mở rộng mỗi đợt) | TC-AUD-01…04 |
| FR-14 Đánh giá | BR-01 | UC-08 | 6.2 | P7 | `Feedback` | CT-02, CT-05, CT-08 | 1 | TC-UC08-* |
| FR-15 Biên tập tri thức | BR-01 | UC-09 | 3.3 | P3 | `KnowledgeDocument`, `DocumentChunk` | CT-04, CT-02, CT-06 | 1 | TC-UC09-* |
| FR-16 Danh bạ | BR-01 | UC-11 | 4.6 | P5 | `Beneficiary` | CT-03 | 3 | *(chưa có)* |

**Đọc bảng – các phát hiện:**
- **Độ phủ kiểm thử:** FR-16 vẫn chưa có ca kiểm thử (lỗ hổng đã nêu ở M4) → cần bổ sung trước đợt 3.
- **Phụ thuộc đợt phát hành:** FR-11 (đợt 3) cần FR-08 OTP (đợt 3) ✓; FR-10 (đợt 2) không cần OTP nhờ RULE-05 ✓ – lý do khóa thẻ ra mắt sớm được.
- **Tập trung rủi ro:** CT-03 phục vụ 9/16 FR và toàn bộ FR tài chính → là nơi cần kiểm thử, giám sát và rà soát bảo mật kỹ nhất.
- **BR-02 (24/7)** chỉ truy vết qua FR-01 nhưng thực chất được đáp ứng chủ yếu bởi **NFR-02** → bảng FR chưa đủ, cần một bảng NFR ↔ cơ chế ([BankAssist (4)](04-kien-truc-trien-khai.md)).
- **FR-04, FR-05 không có thực thể** – có chủ đích: dữ liệu tài khoản thuộc Core Banking, BankAssist không lưu (giảm rủi ro dữ liệu, CON-03).

```mermaid
flowchart LR
    FR["16 FR"] --> UC["11 UC"]
    UC --> P["7 Process<br/>(+5 tiến trình con của P5)"]
    P --> E["11 thực thể<br/>trong 7 kho"]
    P --> CT["9 container"]
    CT --> DP["3 vùng triển khai"]
    UC --> TC["Ca kiểm thử<br/>TC-UCxx-nn"]
```
**Cách đọc:** con số trên mỗi hộp là quy mô của từng mô hình BankAssist; mũi tên là chiều truy vết xuôi. Bảng ở trên là "phiên bản chi tiết" của sơ đồ này.

## 7. Ứng dụng
- Cổng chất lượng trước mỗi đợt phát hành.
- Phân tích tác động khi thay đổi yêu cầu.
- Bằng chứng tuân thủ cho pháp chế và cơ quan quản lý (SH-07, SH-09).

## 8. So sánh
| | RTM rút gọn (M4) | Bảng tổng hợp (khái niệm này) |
|---|---|---|
| Số dòng | 8 | 16 (đủ FR) |
| Cột | 7 | 9, thêm FDD và đợt |
| Thời điểm | Sau đặc tả yêu cầu | Sau kiến trúc |

## 9. Lỗi tư duy phổ biến
- **Điền "—" để che lỗ hổng** – phân biệt rõ "không áp dụng" với "chưa có".
- **Chỉ truy vết FR**, bỏ NFR – nhiều rủi ro lớn nằm ở NFR.
- **Bảng không cập nhật sau khi sửa mô hình** – truy vết sai còn tệ hơn không có.

## 10. Tóm tắt
- Bảng truy vết tổng hợp nối 16 FR qua BR, UC, FDD, DFD, thực thể, container, đợt, kiểm thử.
- Đọc theo dòng (độ phủ), theo cột (tập trung rủi ro), và ô trống (lỗ hổng).
- Cần bảng bổ sung cho NFR ↔ cơ chế.

**Kỹ năng thực hành cần đạt:** lập bảng truy vết tổng hợp cho một hệ thống, phân biệt ô "không áp dụng" với lỗ hổng, và rút ra ít nhất ba phát hiện về độ phủ, phụ thuộc và rủi ro.

## 11. Kiến thức liên quan
- Quay về: [README giáo trình](../../../README.md), [Lộ trình](../../../roadmap.md), [Sổ đăng ký case study](../../../case-study/bankassist.md).
- Nguồn: Gotel & Finkelstein (1994); ISO/IEC/IEEE 29148:2018; IIBA (2015). *BABOK v3* §5.1.

---
[⬅️ Kiến trúc và triển khai](04-kien-truc-trien-khai.md) · [➡️ Về README giáo trình](../../../README.md)
