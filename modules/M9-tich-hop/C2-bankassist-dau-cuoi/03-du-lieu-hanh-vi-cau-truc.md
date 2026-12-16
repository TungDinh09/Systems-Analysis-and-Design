# BankAssist (3): dữ liệu, hành vi và cấu trúc (Data, Behavior & Structure)

> **M9 · Chương 2 · Khái niệm 3/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [BankAssist (2)](02-ngu-canh-den-quy-trinh.md), [Module 6](../../M6-mo-hinh-du-lieu/README.md), [Module 7](../../M7-uml/README.md)
> [⬅️ Từ ngữ cảnh đến quy trình](02-ngu-canh-den-quy-trinh.md) · [➡️ Kiến trúc và triển khai](04-kien-truc-trien-khai.md)

## 1. Mục tiêu học tập
- Đi lại bước 6–7 của chuỗi: kho dữ liệu → ERD → lược đồ quan hệ → CRUD → Class → State Machine → Sequence.
- Theo dõi **một khái niệm** (`TransactionRequest`) qua mọi mô hình.
- Thấy cách mô hình hành vi phát hiện lỗi trong mô hình dữ liệu và ngược lại.

## 2. Bối cảnh
DFD cho biết **có** kho D4 "Yêu cầu giao dịch". Nhưng D4 chứa gì, liên kết thế nào, đi qua những trạng thái nào, và các thành phần trao đổi nó theo thứ tự nào? Đó là việc của mô hình dữ liệu (M6) và UML (M7).

## 3. Khái niệm cốt lõi
| Bước | Mô hình | Nội dung chính với BankAssist | Học ở |
|---|---|---|---|
| 6a | ERD khái niệm | 11 thực thể, quan hệ Crow's Foot | [M6 C1](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/00-tong-quan.md) |
| 6b | Lược đồ quan hệ, chuẩn hóa | Khóa chính/ngoại, 3NF, xóa mềm `Beneficiary` | [M6 C2](../../M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/00-tong-quan.md) |
| 6c | Từ điển dữ liệu, CRUD | Định nghĩa trường; P × thực thể | [M6 C3](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/00-tong-quan.md) |
| 7a | Class Diagram | `TransactionRequest` trừu tượng → `TransferRequest`, `CardRequest` | [Class Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md) |
| 7b | State Machine | Vòng đời `TransactionRequest`, `OtpChallenge` | [State Machine](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md) |
| 7c | Sequence | UC-04 qua các container | [Sequence](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md) |

## 4. Nguyên lý hoạt động
- **Kho → thực thể (R4):** mỗi kho D chứa thực thể theo bảng 7.2 sổ đăng ký.
- **Thực thể ↔ lớp (R7):** cùng tên, cùng quan hệ; lớp thêm **hành vi** (phương thức) và **kế thừa**.
- **Thuộc tính `status` ↔ State Machine (R8):** tập giá trị của `status` chính là tập trạng thái.
- **Sequence ↔ Container (R10):** mỗi thông điệp đi trên một phụ thuộc có thật.

## 5. Phân loại góc nhìn về cùng một khái niệm
| Góc nhìn | `TransactionRequest` là… |
|---|---|
| DFD | Nội dung của kho D4, luồng "Yêu cầu giao dịch" |
| ERD | Thực thể; liên kết `Conversation` 1–n, `Beneficiary` 0..1, `OtpChallenge` 1–0..n |
| Lược đồ | Bảng `transaction_request` với `requestId` PK, `conversationId` FK, `beneficiaryId` FK có thể rỗng |
| CRUD | P5: C, R, U; P7: R; không ai D (kiểm toán) |
| Class | Lớp trừu tượng có `cancel()`; lớp con `TransferRequest` thêm `applyRisk()`; lớp con `CardRequest` |
| State Machine | Draft → RiskChecking → AwaitingOtp → Submitted → Completed/Failed; Rejected; Cancelled |
| Sequence | Được tạo ở bước "tạo yêu cầu chuyển tiền", đổi trạng thái theo từng thông điệp |

## 6. Minh họa: một khái niệm xuyên qua sáu mô hình
```mermaid
flowchart LR
    D4[["DFD: D4 Yêu cầu giao dịch"]] -->|"R4"| E["ERD: thực thể<br/>TransactionRequest"]
    E -->|"chuẩn hóa"| T["Bảng transaction_request<br/>requestId PK"]
    E -->|"R7"| C["Class: «abstract»<br/>TransactionRequest<br/>→ TransferRequest, CardRequest"]
    T -->|"cột status"| S["State Machine:<br/>Draft … Completed"]
    C --> S
    S -->|"chuyển trạng thái theo"| Q["Sequence UC-04"]
    E -->|"R5"| CR["CRUD: P5 = C,R,U<br/>P7 = R"]
```
**Cách đọc:** mỗi hộp là cùng một khái niệm trong một mô hình khác; nhãn mũi tên là quy tắc nhất quán (R4, R5, R7 trong [bảng quy tắc](../C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md)) hoặc phép biến đổi.

**Hai lần mô hình sau sửa mô hình trước (đã xảy ra trong giáo trình):**
1. Ma trận CRUD (M6) → P1 tạo `Customer` nhưng D1 không chứa nó → **bổ sung `Customer` vào D1**.
2. State Machine (M7) → khóa thẻ không qua chấm điểm, không OTP → **thêm chuyển trạng thái riêng cho thao tác thẻ** vào sổ đăng ký; đồng thời Class Diagram tách `CardRequest` để không phải mang `beneficiaryId`, `amount` vô nghĩa.

## 7. Ứng dụng
- Mẫu để dẫn từ kho dữ liệu tới thiết kế lớp và hành vi.
- Kiểm tra một khái niệm quan trọng "đi xuyên" mô hình trước khi giao cho đội phát triển.

## 8. So sánh
| | ERD | Class Diagram |
|---|---|---|
| Mục đích | Cấu trúc dữ liệu lưu trữ | Cấu trúc phần mềm + hành vi |
| Kế thừa | Hạn chế (subtype) | Có, phổ biến |
| Phương thức | Không | Có |
| Ở BankAssist | Một thực thể `TransactionRequest` có `type` | Lớp trừu tượng + hai lớp con |

## 9. Lỗi tư duy phổ biến
- **Class Diagram chép nguyên ERD** – bỏ mất hành vi và kế thừa.
- **Trạng thái tồn tại trên State Machine nhưng không có trong cột `status`** (hoặc ngược lại).
- **Sequence dùng đối tượng không có trong Class Diagram.**

## 10. Tóm tắt
- Bước 6–7: kho → ERD → lược đồ → CRUD → Class → State → Sequence.
- Một khái niệm có nhiều góc nhìn; các quy tắc R4, R5, R7, R8, R10 giữ chúng khớp nhau.
- Mô hình sau thường phát hiện thiếu sót ở mô hình trước – cập nhật ngược là bình thường.

**Kỹ năng thực hành cần đạt:** theo dõi một khái niệm quan trọng qua mọi mô hình dữ liệu và UML, kiểm tra từng cặp bằng quy tắc nhất quán.

## 11. Kiến thức liên quan
- Tiếp theo: [Kiến trúc và triển khai](04-kien-truc-trien-khai.md).
- Nguồn: Elmasri & Navathe (2016) ch. 3–4, 14; OMG (2017). *UML 2.5.1*; Larman (2004) ch. 9, 16.

---
[⬅️ Từ ngữ cảnh đến quy trình](02-ngu-canh-den-quy-trinh.md) · [➡️ Kiến trúc và triển khai](04-kien-truc-trien-khai.md)
