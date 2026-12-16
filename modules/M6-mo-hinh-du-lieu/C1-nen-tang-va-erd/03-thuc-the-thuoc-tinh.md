# Thực thể và thuộc tính (Entity and Attribute)

> **M6 · Chương 1 · Khái niệm 3/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md)
> [⬅️ Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md) · [➡️ Quan hệ và bản số](04-quan-he-ban-so.md)

## 1. Mục tiêu học tập
- Phân biệt kiểu thực thể và thể hiện thực thể.
- Phân loại thuộc tính: đơn/phức hợp, đơn trị/đa trị, lưu trữ/dẫn xuất, định danh.
- Phân biệt thực thể mạnh và thực thể yếu.

## 2. Bối cảnh
Mô hình thực thể – liên kết (Entity–Relationship model, ER) do Peter Chen đề xuất năm 1976, là nền tảng của mô hình dữ liệu khái niệm. Hai câu hỏi đầu tiên luôn là: **lưu thông tin về những gì?** (thực thể) và **lưu những thông tin nào về nó?** (thuộc tính).

## 3. Khái niệm cốt lõi
- **Kiểu thực thể (Entity type):** một **loại** đối tượng mà tổ chức cần lưu thông tin, có nhiều thể hiện phân biệt được. Ví dụ `Beneficiary`.
- **Thể hiện thực thể (Entity instance):** một đối tượng cụ thể. Ví dụ "Người nhận Lan – STK 0123… – Ngân hàng A".
- **Thuộc tính (Attribute):** một đặc điểm của kiểu thực thể mà ta cần lưu. Ví dụ `accountNumber`.
- **Định danh (Identifier):** thuộc tính (hoặc tổ hợp) có giá trị **duy nhất** cho mỗi thể hiện – trở thành **khóa** ở mức logic.

## 4. Nguyên lý hoạt động
Kiểm tra một ứng viên có là thực thể không:
1. Có **nhiều thể hiện** cần phân biệt?
2. Có **thuộc tính** cần lưu ngoài tên?
3. **Hệ thống này** cần lưu (không phải hệ thống khác)?
4. Không phải chỉ là thuộc tính của thực thể khác?

Đặt tên: **danh từ số ít**, nghĩa nghiệp vụ (`TransactionRequest`, không phải `TblTxn`).

## 5. Phân loại
**Thuộc tính:**
| Loại | Định nghĩa | Ví dụ BankAssist |
|---|---|---|
| Đơn (simple) | Không chia nhỏ có nghĩa | `rating` |
| Phức hợp (composite) | Gồm các phần | Địa chỉ = số nhà, đường, tỉnh (không có trong BankAssist) |
| Đơn trị (single-valued) | Một giá trị mỗi thể hiện | `status` |
| Đa trị (multivalued) | Nhiều giá trị | "Các lần nhập OTP" – nên tách thành thực thể/thuộc tính đếm (`failedAttempts`) |
| Lưu trữ (stored) | Được lưu | `issuedAt` |
| Dẫn xuất (derived) | Tính từ thuộc tính khác | `expiresAt` = `issuedAt` + 5 phút (RULE-04); thời lượng hội thoại |
| Định danh (identifier) | Duy nhất | `requestId` |
| Tùy chọn (optional) | Có thể rỗng | `amount` (rỗng khi khóa thẻ) |

**Thực thể:**
| Loại | Định nghĩa | Ví dụ |
|---|---|---|
| Mạnh (strong) | Tồn tại độc lập, có định danh riêng | `Customer`, `KnowledgeDocument` |
| Yếu (weak) | Phụ thuộc tồn tại vào thực thể chủ, định danh gồm định danh chủ | `DocumentChunk` (định danh tự nhiên = `documentId` + `chunkIndex`) |
| Liên kết (associative) | Biểu diễn quan hệ nhiều–nhiều có thuộc tính | (xem [quan hệ](04-quan-he-ban-so.md)) |

## 6. Minh họa: bộ thực thể khái niệm BankAssist
Mười một thực thể trong [sổ đăng ký](../../../case-study/bankassist.md) (mục 8.1, 8.3):
| Thực thể | Định danh | Một số thuộc tính | Loại |
|---|---|---|---|
| `Customer` | `customerId` | `coreBankingRef` | Mạnh – chỉ lưu tham chiếu, không sao chép hồ sơ |
| `Conversation` | `conversationId` | `status`, `startedAt` | Mạnh |
| `Message` | `messageId` | `sender`, `maskedContent`, `intent` | Phụ thuộc tồn tại vào `Conversation` |
| `Beneficiary` | `beneficiaryId` | `accountNumber`, `bankCode`, `accountName` | Mạnh |
| `TransactionRequest` | `requestId` | `type`, `amount`, `riskScore`, `status` | Mạnh |
| `OtpChallenge` | `challengeId` | `issuedAt`, `expiresAt` (dẫn xuất), `failedAttempts` | Phụ thuộc vào `TransactionRequest` |
| `HandoffRequest` | `handoffId` | `reason`, `summary`, `priority` | Mạnh |
| `KnowledgeDocument` | `documentId` | `title`, `version`, `effectiveDate` | Mạnh |
| `DocumentChunk` | `chunkId` (hoặc `documentId`+`chunkIndex`) | `text`, `embeddingRef` | Yếu |
| `AuditLog` | `auditId` | `actorType`, `action`, `occurredAt`, `payloadHash` | Mạnh |
| `Feedback` | `feedbackId` | `rating`, `comment` | Mạnh |

**Quyết định đáng chú ý:**
- `maskedContent`: tin nhắn được lưu **sau khi che** (NFR-03 mở rộng sang lưu trữ – một quyết định cần SH-07 xác nhận).
- `expiresAt` là dẫn xuất nhưng vẫn **lưu** để truy vấn nhanh và giữ đúng giá trị nếu quy tắc 5 phút thay đổi sau này – phi chuẩn hóa có chủ đích.

## 7. Ứng dụng
- Lập [từ điển dữ liệu](../C3-tu-dien-du-lieu-crud/01-data-dictionary.md).
- Xác định dữ liệu cá nhân cần bảo vệ.
- Cơ sở cho Class Diagram (thực thể ≈ lớp thực thể).

## 8. So sánh
| | Thực thể (ERD) | Lớp (Class Diagram) |
|---|---|---|
| Có | Thuộc tính | Thuộc tính **và phương thức** |
| Mục đích | Cấu trúc dữ liệu lưu trữ | Cấu trúc phần mềm |
| Kế thừa | Có trong EER (mở rộng) | Có sẵn |

## 9. Lỗi tư duy phổ biến
- **Nhầm thể hiện với kiểu** (vẽ thực thể "Lan").
- **Thuộc tính đa trị để nguyên** (cột "các số điện thoại" chứa danh sách).
- **Lưu thuộc tính dẫn xuất không có lý do.**
- **Thực thể không có định danh.**

## 10. Tóm tắt
- Kiểu thực thể = loại đối tượng cần lưu; thể hiện = đối tượng cụ thể.
- Thuộc tính: đơn/phức hợp, đơn/đa trị, lưu trữ/dẫn xuất, định danh, tùy chọn.
- Thực thể mạnh, yếu, liên kết.

**Kỹ năng thực hành cần đạt:** lập bảng thực thể với định danh, thuộc tính đã phân loại, và giải thích các quyết định lưu/không lưu.

## 11. Kiến thức liên quan
- Tiếp theo: [Quan hệ và bản số](04-quan-he-ban-so.md).
- [Data dictionary](../C3-tu-dien-du-lieu-crud/01-data-dictionary.md), [Class Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md).
- Nguồn: Chen, P. (1976). The entity-relationship model – toward a unified view of data. *ACM TODS*, 1(1); Hoffer, Ramesh & Topi (2019) ch. 2.

---
[⬅️ Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md) · [➡️ Quan hệ và bản số](04-quan-he-ban-so.md)
