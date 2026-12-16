# Khóa chính và khóa ngoại (Primary Key and Foreign Key)

> **M6 · Chương 2 · Khái niệm 2/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Mô hình quan hệ](01-mo-hinh-quan-he.md)
> [⬅️ Mô hình quan hệ](01-mo-hinh-quan-he.md) · [➡️ Chuẩn hóa](03-chuan-hoa.md)

## 1. Mục tiêu học tập
- Phân biệt siêu khóa, khóa ứng viên, khóa chính, khóa thay thế, khóa ngoại.
- Chọn khóa chính: khóa tự nhiên hay khóa thay thế.
- Hiểu hành vi khi xóa/sửa hàng được tham chiếu.

## 2. Bối cảnh
Khóa là cơ chế giúp mô hình quan hệ **định danh** từng hàng và **liên kết** các bảng mà không cần con trỏ vật lý. Chọn khóa sai (ví dụ dùng số tài khoản làm khóa chính cho người nhận) dễ gây lỗi khi dữ liệu thực tế thay đổi hoặc trùng.

## 3. Khái niệm cốt lõi
| Khóa | Định nghĩa | Ví dụ |
|---|---|---|
| **Siêu khóa (Superkey)** | Tập thuộc tính xác định duy nhất mỗi hàng | {`beneficiaryId`, `nickname`} |
| **Khóa ứng viên (Candidate key)** | Siêu khóa **tối thiểu** (bỏ bất kỳ thuộc tính nào thì không còn duy nhất) | `beneficiaryId`; {`customerId`, `accountNumber`, `bankCode`} |
| **Khóa chính (Primary key, PK)** | Khóa ứng viên được **chọn** làm định danh chính | `beneficiaryId` |
| **Khóa thay thế (Alternate key)** | Khóa ứng viên còn lại, thường đặt UNIQUE | {`customerId`, `accountNumber`, `bankCode`} |
| **Khóa ngoại (Foreign key, FK)** | Thuộc tính tham chiếu khóa chính (hoặc khóa ứng viên) của bảng khác | `TransactionRequest.beneficiaryId` |
| **Khóa ghép (Composite key)** | Khóa gồm nhiều thuộc tính | {`documentId`, `chunkIndex`} |

**Khóa tự nhiên (natural key)** có nghĩa nghiệp vụ (số tài khoản); **khóa thay thế/khóa nhân tạo (surrogate key)** do hệ thống sinh, không mang nghĩa (UUID).

## 4. Nguyên lý hoạt động
**Tiêu chí chọn khóa chính:** duy nhất, không rỗng, **ổn định** (không đổi), ngắn, không chứa thông tin nhạy cảm.

**Hành vi tham chiếu (referential actions)** khi hàng cha bị xóa/sửa:
| Hành vi | Ý nghĩa | Dùng cho |
|---|---|---|
| RESTRICT / NO ACTION | Cấm xóa cha khi còn con | `Beneficiary` khi còn `TransactionRequest` tham chiếu |
| CASCADE | Xóa cha thì xóa con | `KnowledgeDocument` → `DocumentChunk` |
| SET NULL | Xóa cha thì đặt FK con = rỗng | `Beneficiary` bị khách xóa khỏi danh bạ → giữ lịch sử giao dịch, `beneficiaryId` = NULL (nếu chọn cách này) |

## 5. Phân loại quyết định khóa trong BankAssist
| Bảng | Khóa chính | Lý do |
|---|---|---|
| `Customer` | `customerId` (thay thế) | **Không** dùng số CIF/CMND làm khóa – nhạy cảm, có thể đổi; `coreBankingRef` là khóa thay thế UNIQUE |
| `Beneficiary` | `beneficiaryId` (thay thế) | Số tài khoản không duy nhất toàn cục (nhiều khách lưu cùng người nhận) |
| `DocumentChunk` | `chunkId` (thay thế) + UNIQUE(`documentId`, `chunkIndex`) | Khóa ngắn cho Vector Store tham chiếu |
| `Feedback` | `feedbackId`; FK `conversationId` UNIQUE | Hiện thực 1–0..1 |

## 6. Minh họa: giữ toàn vẹn khi khách xóa người nhận
Khách xóa "Lan" khỏi danh bạ (UC-11). Ba lựa chọn:
1. **RESTRICT:** không cho xóa vì còn giao dịch cũ → khách khó chịu.
2. **CASCADE:** xóa luôn giao dịch cũ → **vi phạm** yêu cầu kiểm toán (FR-13, NFR-06).
3. **Xóa mềm (soft delete):** thêm cột `deletedAt`; ẩn khỏi danh bạ nhưng giữ hàng → giữ lịch sử, khách vẫn thấy đã xóa.

Quyết định: **xóa mềm** – một ví dụ cho thấy chọn hành vi khóa ngoại là **quyết định nghiệp vụ**, không chỉ kỹ thuật. Ghi vào từ điển dữ liệu và cập nhật ERD (thuộc tính mới).

## 7. Ứng dụng
- Thiết kế lược đồ, ràng buộc trong CSDL.
- Đảm bảo không có "bản ghi mồ côi".
- Thiết kế API: định danh tài nguyên (URL `/conversations/{conversationId}`).

## 8. So sánh
| | Khóa tự nhiên | Khóa thay thế |
|---|---|---|
| Ý nghĩa | Có | Không |
| Ổn định | Có thể đổi | Ổn định |
| Lộ thông tin | Có thể | Không |
| Phát hiện trùng nghiệp vụ | Tự nhiên | Cần thêm UNIQUE |

## 9. Lỗi tư duy phổ biến
- **Dùng dữ liệu nhạy cảm làm khóa** (số CMND, số thẻ).
- **Chỉ có khóa thay thế, quên UNIQUE** cho khóa tự nhiên → dữ liệu trùng.
- **CASCADE bừa bãi** → mất dữ liệu kiểm toán.
- **FK không có chỉ mục** → truy vấn chậm (mức vật lý).

## 10. Tóm tắt
- Siêu khóa ⊇ khóa ứng viên → chọn khóa chính, còn lại là khóa thay thế; khóa ngoại liên kết bảng.
- Khóa chính: duy nhất, không rỗng, ổn định, không nhạy cảm; thường dùng khóa thay thế + UNIQUE cho khóa tự nhiên.
- Hành vi tham chiếu là quyết định nghiệp vụ.

**Kỹ năng thực hành cần đạt:** liệt kê khóa ứng viên, chọn khóa chính có lý do, và chọn hành vi tham chiếu phù hợp yêu cầu kiểm toán.

## 11. Kiến thức liên quan
- Tiếp theo: [Chuẩn hóa](03-chuan-hoa.md).
- [Data dictionary](../C3-tu-dien-du-lieu-crud/01-data-dictionary.md).
- Nguồn: Date (2019); Hoffer, Ramesh & Topi (2019) ch. 4; Elmasri, R. & Navathe, S. (2016). *Fundamentals of Database Systems* (7th ed.) ch. 5.

---
[⬅️ Mô hình quan hệ](01-mo-hinh-quan-he.md) · [➡️ Chuẩn hóa](03-chuan-hoa.md)
