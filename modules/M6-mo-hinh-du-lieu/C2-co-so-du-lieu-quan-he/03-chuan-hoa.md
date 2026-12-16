# Chuẩn hóa: 1NF, 2NF, 3NF (Normalization)

> **M6 · Chương 2 · Khái niệm 3/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md)
> [⬅️ Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md) · [➡️ Chương 3](../C3-tu-dien-du-lieu-crud/00-tong-quan.md)

## 1. Mục tiêu học tập
- Giải thích dị thường cập nhật và mục đích chuẩn hóa.
- Định nghĩa phụ thuộc hàm, phụ thuộc bộ phận, phụ thuộc bắc cầu.
- Đưa một bảng từ dạng chưa chuẩn hóa về 3NF.

## 2. Bối cảnh
Bảng tính "một dòng chứa mọi thứ" rất tiện khi nhập liệu nhưng gây lỗi khi cập nhật: đổi tên ngân hàng phải sửa hàng nghìn dòng, sót một dòng là dữ liệu mâu thuẫn. Codd (1971–1972) định nghĩa các **dạng chuẩn** để loại bỏ dư thừa có hệ thống.

## 3. Khái niệm cốt lõi
- **Dị thường (Anomaly):**
  - **Chèn:** không thể thêm dữ liệu A khi chưa có B.
  - **Cập nhật:** một sự thật lưu nhiều chỗ, sửa không đồng bộ.
  - **Xóa:** xóa một hàng làm mất sự thật không liên quan.
- **Phụ thuộc hàm (Functional dependency, FD):** X → Y nghĩa là giá trị X **xác định duy nhất** giá trị Y. Ví dụ `bankCode → bankName`.
- **Chuẩn hóa (Normalization):** quá trình tách bảng dựa trên phụ thuộc hàm để giảm dư thừa và dị thường.

**Các dạng chuẩn:**
| Dạng | Điều kiện |
|---|---|
| **1NF** | Mọi ô nguyên tử; không có nhóm lặp; có khóa chính |
| **2NF** | 1NF + mọi thuộc tính không khóa phụ thuộc **toàn bộ** khóa chính (không phụ thuộc bộ phận – chỉ xảy ra khi khóa ghép) |
| **3NF** | 2NF + không thuộc tính không khóa nào phụ thuộc **bắc cầu** vào khóa (qua thuộc tính không khóa khác) |
| BCNF [Mở rộng] | Mọi định thức của FD là khóa ứng viên |

Câu nhớ (Kent, 1983): mọi thuộc tính không khóa phụ thuộc vào **khóa** (1NF), **toàn bộ khóa** (2NF), và **chỉ khóa mà thôi** (3NF).

## 4. Nguyên lý hoạt động
1. Liệt kê thuộc tính và **phụ thuộc hàm** (hỏi nghiệp vụ!).
2. **1NF:** tách nhóm lặp thành hàng/bảng riêng; xác định khóa.
3. **2NF:** với khóa ghép, tách thuộc tính phụ thuộc một phần khóa ra bảng mới.
4. **3NF:** tách thuộc tính phụ thuộc vào thuộc tính không khóa ra bảng mới.
5. Kiểm tra: ghép lại (join) không mất thông tin.

## 5. Phân loại phụ thuộc
| Phụ thuộc | Ví dụ | Vi phạm |
|---|---|---|
| Toàn bộ | {`requestId`, `attemptNo`} → `enteredAt` | — |
| Bộ phận | {`requestId`, `attemptNo`} → `amount` (chỉ cần `requestId`) | 2NF |
| Bắc cầu | `requestId` → `bankCode` → `bankName` | 3NF |

## 6. Minh họa: chuẩn hóa bảng tính "Nhật ký chuyển tiền" của nhóm thí điểm
**Chưa chuẩn hóa** – một dòng cho một yêu cầu, cột "Các lần OTP" chứa danh sách:
| requestId | customerRef | beneficiaryAccount | bankCode | bankName | amount | Các lần OTP |
|---|---|---|---|---|---|---|
| R1 | C9 | 0123 | VBA | Ngân hàng A | 2.000.000 | 10:01 sai; 10:02 đúng |
| R2 | C9 | 0456 | VBB | Ngân hàng B | 60.000.000 | 11:00 đúng |

**1NF** – tách nhóm lặp, mỗi lần OTP một hàng; khóa {`requestId`, `attemptNo`}:
| requestId | attemptNo | customerRef | beneficiaryAccount | bankCode | bankName | amount | enteredAt | result |
|---|---|---|---|---|---|---|---|---|
| R1 | 1 | C9 | 0123 | VBA | Ngân hàng A | 2.000.000 | 10:01 | sai |
| R1 | 2 | C9 | 0123 | VBA | Ngân hàng A | 2.000.000 | 10:02 | đúng |
| R2 | 1 | C9 | 0456 | VBB | Ngân hàng B | 60.000.000 | 11:00 | đúng |

Dị thường còn lại: `amount` của R1 lặp hai lần (cập nhật); không thể ghi yêu cầu chưa có lần OTP nào (chèn).

**2NF** – `customerRef`, `beneficiaryAccount`, `bankCode`, `bankName`, `amount` chỉ phụ thuộc `requestId` → tách:
- `Request(`<u>`requestId`</u>`, customerRef, beneficiaryAccount, bankCode, bankName, amount)`
- `OtpAttempt(`<u>`requestId, attemptNo`</u>`, enteredAt, result)`

**3NF** – `requestId → bankCode → bankName` là bắc cầu → tách:
- `Request(`<u>`requestId`</u>`, customerRef, beneficiaryAccount, bankCode*, amount)`
- `Bank(`<u>`bankCode`</u>`, bankName)`
- `OtpAttempt(`<u>`requestId, attemptNo`</u>`, enteredAt, result)`

**Đối chiếu với mô hình BankAssist:** `Request` ≈ `TransactionRequest` (người nhận được tách thêm thành `Beneficiary`); `OtpAttempt` cho thấy một lựa chọn khác với `OtpChallenge` của case study – case study **chỉ lưu số lần sai** (`failedAttempts`) vì nghiệp vụ không cần chi tiết từng lần nhập; chi tiết từng lần nằm trong `AuditLog`. Chuẩn hóa không quyết định **lưu gì** – nghiệp vụ quyết định.

## 7. Ứng dụng
- Thiết kế CSDL giao dịch (OLTP) – nhất quán, ít dư thừa.
- Rà soát lược đồ do người khác thiết kế.
- **Phi chuẩn hóa có chủ đích (denormalization):** cho báo cáo, kho dữ liệu, hoặc hiệu năng – phải ghi lý do (ví dụ lưu `expiresAt` dẫn xuất; lưu `accountName` trong `Beneficiary` dù có thể tra Core Banking).

## 8. So sánh
| | Chuẩn hóa cao | Phi chuẩn hóa |
|---|---|---|
| Dư thừa | Thấp | Cao |
| Toàn vẹn | Dễ giữ | Khó |
| Đọc phức tạp | Nhiều phép nối | Ít phép nối |
| Hợp với | Giao dịch (OLTP) | Phân tích (OLAP), bộ nhớ đệm |

## 9. Lỗi tư duy phổ biến
- **Chuẩn hóa mà không hỏi phụ thuộc hàm thật** – đoán sai quy tắc nghiệp vụ.
- **Nghĩ 2NF luôn cần xét** – bảng có khóa đơn ở 1NF tự động thỏa 2NF.
- **Chuẩn hóa tuyệt đối mọi thứ** kể cả nhật ký kiểm toán (vốn cần lưu nguyên trạng tại thời điểm xảy ra).
- **Phi chuẩn hóa không ghi lý do.**

## 10. Tóm tắt
- Chuẩn hóa loại dị thường chèn, cập nhật, xóa dựa trên phụ thuộc hàm.
- 1NF: nguyên tử, không nhóm lặp; 2NF: không phụ thuộc bộ phận; 3NF: không phụ thuộc bắc cầu.
- Phi chuẩn hóa chỉ khi có lý do và được ghi lại.

**Kỹ năng thực hành cần đạt:** chuẩn hóa một bảng phẳng lên 3NF, ghi rõ phụ thuộc hàm ở từng bước.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 3 – Từ điển dữ liệu và CRUD](../C3-tu-dien-du-lieu-crud/00-tong-quan.md).
- Nguồn: Codd, E. F. (1972). Further normalization of the data base relational model. In *Data Base Systems*, Prentice-Hall; Kent, W. (1983). A simple guide to five normal forms in relational database theory. *CACM*, 26(2); Hoffer, Ramesh & Topi (2019) ch. 4.

---
[⬅️ Khóa chính, khóa ngoại](02-khoa-chinh-khoa-ngoai.md) · [➡️ Chương 3](../C3-tu-dien-du-lieu-crud/00-tong-quan.md)
