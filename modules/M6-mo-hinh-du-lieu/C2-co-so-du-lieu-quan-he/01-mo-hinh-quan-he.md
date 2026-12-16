# Mô hình quan hệ (Relational Model)

> **M6 · Chương 2 · Khái niệm 1/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Quan hệ và bản số](../C1-nen-tang-va-erd/04-quan-he-ban-so.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md)

## 1. Mục tiêu học tập
- Định nghĩa quan hệ (bảng), bộ (hàng), thuộc tính (cột), miền giá trị.
- Nêu các tính chất của một quan hệ.
- Chuyển ERD khái niệm thành lược đồ quan hệ.

## 2. Bối cảnh
Năm 1970, Edgar F. Codd (IBM) đề xuất biểu diễn dữ liệu bằng **các bảng toán học** (quan hệ) thay vì cấu trúc cây hoặc mạng gắn chặt với cách lưu trữ. Ý tưởng tách **dữ liệu logic** khỏi **lưu trữ vật lý** đã biến mô hình quan hệ và SQL thành nền tảng của hầu hết hệ thống nghiệp vụ, bao gồm ngân hàng.

## 3. Khái niệm cốt lõi
| Thuật ngữ hình thức | Thuật ngữ thông dụng | Ý nghĩa |
|---|---|---|
| Quan hệ (Relation) | Bảng (table) | Tập các bộ cùng cấu trúc |
| Bộ (Tuple) | Hàng, bản ghi (row, record) | Một thể hiện |
| Thuộc tính (Attribute) | Cột (column) | Một đặc điểm có tên |
| Miền (Domain) | Kiểu + ràng buộc | Tập giá trị hợp lệ của cột |
| Lược đồ quan hệ (Relation schema) | Định nghĩa bảng | Tên bảng + danh sách thuộc tính |

**Lưu ý thuật ngữ:** "quan hệ" (relation – bảng) trong mô hình quan hệ **khác** "quan hệ" (relationship – liên kết) trong ERD.

Ký hiệu lược đồ: `Conversation(`<u>`conversationId`</u>`, customerId*, channel, status, startedAt, lastActivityAt)` – gạch chân là khóa chính, dấu * là khóa ngoại.

## 4. Nguyên lý hoạt động
**Tính chất của một quan hệ:**
1. Mỗi ô chứa **một giá trị nguyên tử** (không phải danh sách).
2. Mỗi cột có **tên duy nhất** trong bảng; giá trị cùng **miền**.
3. **Không có hai hàng trùng hoàn toàn** (vì có khóa).
4. **Thứ tự hàng và cột không mang ý nghĩa.**

**Chuyển ERD → lược đồ quan hệ:**
| Phần tử ERD | Thành |
|---|---|
| Thực thể mạnh | Bảng; định danh → khóa chính |
| Thực thể yếu | Bảng; khóa chính gồm khóa chủ + định danh bộ phận |
| Quan hệ 1–nhiều | Khóa ngoại ở bảng phía nhiều |
| Quan hệ 1–1 | Khóa ngoại ở phía tùy chọn + UNIQUE |
| Quan hệ nhiều–nhiều | Bảng liên kết với hai khóa ngoại |
| Thuộc tính đa trị | Bảng riêng |
| Thuộc tính phức hợp | Tách thành các cột thành phần |

## 5. Phân loại ràng buộc toàn vẹn
| Ràng buộc | Ý nghĩa | Ví dụ |
|---|---|---|
| Miền (domain) | Giá trị thuộc miền | `rating` ∈ {1..5} |
| Thực thể (entity integrity) | Khóa chính không rỗng, duy nhất | `requestId` NOT NULL |
| Tham chiếu (referential integrity) | Khóa ngoại phải trỏ tới hàng tồn tại hoặc rỗng | `Message.conversationId` tồn tại trong `Conversation` |
| Nghiệp vụ | Quy tắc riêng | `amount` bắt buộc khi `type` là chuyển tiền |

## 6. Minh họa: lược đồ quan hệ BankAssist (mức logic)
- `Customer(`<u>`customerId`</u>`, coreBankingRef, preferredLanguage, createdAt)`
- `Conversation(`<u>`conversationId`</u>`, customerId*, channel, status, startedAt, lastActivityAt)`
- `Message(`<u>`messageId`</u>`, conversationId*, sender, maskedContent, intent, createdAt)`
- `Beneficiary(`<u>`beneficiaryId`</u>`, customerId*, accountNumber, bankCode, accountName, nickname, createdAt)`
- `TransactionRequest(`<u>`requestId`</u>`, conversationId*, beneficiaryId*?, type, amount?, cardRef?, riskScore, status, coreBankingRef, createdAt)`
- `OtpChallenge(`<u>`challengeId`</u>`, requestId*, issuedAt, expiresAt, failedAttempts, status)`
- `HandoffRequest(`<u>`handoffId`</u>`, conversationId*[UNIQUE], reason, summary, priority, status, createdAt)`
- `Feedback(`<u>`feedbackId`</u>`, conversationId*[UNIQUE], rating, comment, createdAt)`
- `KnowledgeDocument(`<u>`documentId`</u>`, title, version, effectiveDate, status, uploadedBy)`
- `DocumentChunk(`<u>`chunkId`</u>`, documentId*, chunkIndex, text, embeddingRef)` – UNIQUE(`documentId`, `chunkIndex`)
- `AuditLog(`<u>`auditId`</u>`, conversationId*?, actorType, action, entityRef, occurredAt, payloadHash)`

(? = có thể rỗng.) Quan hệ 1–0..1 `Conversation`–`Feedback` được hiện thực bằng FK + UNIQUE ở `Feedback`. `DocumentChunk` dùng khóa thay thế `chunkId` nhưng vẫn giữ định danh tự nhiên bằng ràng buộc UNIQUE.

## 7. Ứng dụng
- Thiết kế CSDL quan hệ (CT-05 PostgreSQL).
- Truy vấn bằng SQL; đặc tả API dữ liệu.
- Kiểm tra mô hình: lược đồ có giữ đúng bản số ERD không.

## 8. So sánh
| | ERD | Mô hình quan hệ |
|---|---|---|
| Mức | Khái niệm (hoặc logic) | Logic |
| Liên kết biểu diễn bằng | Đường quan hệ | Khóa ngoại |
| Nhiều–nhiều | Trực tiếp | Bảng liên kết |

## 9. Lỗi tư duy phổ biến
- **Lẫn relation (bảng) với relationship (liên kết).**
- **Ô chứa danh sách** ("OTP1, OTP2, OTP3").
- **Dựa vào thứ tự hàng** thay vì cột thời gian.
- **Bỏ ràng buộc toàn vẹn tham chiếu** vì "ứng dụng sẽ kiểm tra".

## 10. Tóm tắt
- Mô hình quan hệ: bảng, hàng, cột, miền; ô nguyên tử, không trùng hàng, thứ tự vô nghĩa.
- Chuyển ERD theo quy tắc: thực thể → bảng, 1–nhiều → FK phía nhiều, nhiều–nhiều → bảng liên kết.
- Ràng buộc: miền, thực thể, tham chiếu, nghiệp vụ.

**Kỹ năng thực hành cần đạt:** chuyển một ERD khái niệm thành lược đồ quan hệ đầy đủ khóa và ràng buộc.

## 11. Kiến thức liên quan
- Tiếp theo: [Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md).
- Nguồn: Codd, E. F. (1970). A relational model of data for large shared data banks. *CACM*, 13(6); Date, C. J. (2019). *Database Design and Relational Theory* (2nd ed.). Apress; Hoffer, Ramesh & Topi (2019) ch. 4.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md)
