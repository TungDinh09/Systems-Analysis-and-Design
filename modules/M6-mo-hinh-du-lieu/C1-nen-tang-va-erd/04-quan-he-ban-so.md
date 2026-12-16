# Quan hệ và bản số (Relationship and Cardinality)

> **M6 · Chương 1 · Khái niệm 4/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md)
> [⬅️ Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md) · [➡️ Chương 2](../C2-co-so-du-lieu-quan-he/00-tong-quan.md)

## 1. Mục tiêu học tập
- Định nghĩa quan hệ, bậc, bản số tối thiểu và tối đa.
- Đọc và vẽ ký pháp Crow's Foot.
- Xử lý quan hệ nhiều–nhiều bằng thực thể liên kết.

## 2. Bối cảnh
Thực thể đứng riêng không có nhiều giá trị; giá trị nằm ở **liên kết**: phiên nào của khách nào, yêu cầu giao dịch nào dùng người nhận nào. Bản số quyết định trực tiếp cấu trúc bảng (khóa ngoại đặt ở đâu, có cần bảng trung gian không) và quy tắc nghiệp vụ ("mỗi phiên tối đa một đánh giá").

## 3. Khái niệm cốt lõi
- **Quan hệ (Relationship):** liên kết có ý nghĩa giữa các thực thể; đặt tên bằng **động từ** ("mở", "gồm", "dùng").
- **Bậc (Degree):** số thực thể tham gia – một ngôi (unary, đệ quy), hai ngôi (binary – phổ biến nhất), ba ngôi (ternary).
- **Bản số (Cardinality):** số thể hiện của thực thể này có thể liên kết với **một** thể hiện của thực thể kia.
  - **Bản số tối thiểu** (0 hoặc 1): **tùy chọn** hay **bắt buộc** (còn gọi tính tham gia – participation).
  - **Bản số tối đa** (1 hoặc nhiều).

## 4. Nguyên lý hoạt động
**Ký pháp Crow's Foot** (Everest, 1976), ký hiệu đặt ở **đầu gần thực thể được đếm**:
| Ký hiệu | Đọc | Bản số |
|---|---|---|
| `\|\|` (hai vạch) | đúng một | 1..1 |
| `o\|` (vòng + vạch) | không hoặc một | 0..1 |
| `\|{` (vạch + chân quạ) | một hoặc nhiều | 1..* |
| `o{` (vòng + chân quạ) | không hoặc nhiều | 0..* |

**Cách đọc một quan hệ theo hai chiều:** "Một `Conversation` gồm **một hoặc nhiều** `Message`; một `Message` thuộc **đúng một** `Conversation`."

**Quy tắc chuyển sang mức logic:**
- 1–nhiều: khóa ngoại đặt ở **phía nhiều**.
- 1–1: khóa ngoại đặt ở phía tùy chọn, kèm ràng buộc UNIQUE.
- Nhiều–nhiều: tạo **thực thể liên kết** chứa hai khóa ngoại.

## 5. Phân loại
| Loại theo bản số tối đa | Ví dụ BankAssist |
|---|---|
| 1–1 (thực tế thường 1–0..1) | `Conversation` – `Feedback`; `Conversation` – `HandoffRequest` |
| 1–nhiều | `Customer` – `Conversation`; `TransactionRequest` – `OtpChallenge` |
| Nhiều–nhiều | (giả định) `KnowledgeDocument` – "Chủ đề" nếu một tài liệu thuộc nhiều chủ đề và ngược lại → cần thực thể liên kết `DocumentTopic` |

**Quan hệ đệ quy (unary) [Mở rộng]:** `KnowledgeDocument` "thay thế" `KnowledgeDocument` (phiên bản mới thay phiên bản cũ).

## 6. Minh họa: ERD khái niệm BankAssist
```mermaid
erDiagram
    Customer ||--o{ Conversation : "mở"
    Customer ||--o{ Beneficiary : "lưu"
    Conversation ||--|{ Message : "gồm"
    Conversation ||--o{ TransactionRequest : "phát sinh"
    Beneficiary |o--o{ TransactionRequest : "là người nhận của"
    TransactionRequest ||--o{ OtpChallenge : "được xác thực bằng"
    Conversation ||--o| HandoffRequest : "được chuyển giao bằng"
    Conversation ||--o| Feedback : "được đánh giá bằng"
    Conversation |o--o{ AuditLog : "được ghi bởi"
    KnowledgeDocument ||--|{ DocumentChunk : "được chia thành"
```
**Cách đọc:** mỗi đường là một quan hệ hai ngôi, nhãn là động từ; ký hiệu ở mỗi đầu cho biết bản số của thực thể **ở đầu đó**. Ví dụ `Beneficiary |o--o{ TransactionRequest`: một yêu cầu giao dịch có **không hoặc một** người nhận đã lưu (rỗng khi khóa thẻ, hoặc người nhận mới chưa lưu); một người nhận có **không hoặc nhiều** yêu cầu. Toàn bộ bản số khớp bảng 8.2 trong [sổ đăng ký](../../../case-study/bankassist.md). `KnowledgeDocument` không nối với khách – kho tri thức độc lập với dữ liệu khách hàng (thuận lợi cho bảo mật).

**Câu hỏi bản số làm lộ quy tắc nghiệp vụ:**
- `Conversation ||--o| HandoffRequest`: một phiên **tối đa một** lần chuyển giao. Nếu nhân viên trả khách về trợ lý rồi khách lại xin gặp nhân viên thì sao? → câu hỏi cho SH-03; nếu cho phép, bản số phải thành 0..*.
- `AuditLog` có `Conversation` **tùy chọn** vì có bản ghi kiểm toán không gắn hội thoại (biên tập viên sửa tài liệu – UC-09).

## 7. Ứng dụng
- Xác định khóa ngoại và bảng trung gian.
- Ràng buộc toàn vẹn (NOT NULL, UNIQUE).
- Phát hiện quy tắc nghiệp vụ ẩn khi hỏi "tối thiểu bao nhiêu, tối đa bao nhiêu?".

## 8. So sánh ký pháp
| Ký pháp | Biểu diễn bản số | Dùng phổ biến |
|---|---|---|
| Chen (1976) | Số 1, N, M trên đường; quan hệ là hình thoi | Giáo trình lý thuyết |
| **Crow's Foot** | Ký hiệu ở đầu đường | Công cụ CSDL, thực tế |
| UML Class Diagram | `0..1`, `1..*` ở đầu đường | Phân tích hướng đối tượng |
| IDEF1X | Chấm, chữ P, Z | Hệ thống chính phủ, quốc phòng |

## 9. Lỗi tư duy phổ biến
- **Đặt ký hiệu sai đầu** – đọc ngược bản số.
- **Bỏ qua bản số tối thiểu** – không biết bắt buộc hay tùy chọn.
- **Để quan hệ nhiều–nhiều ở mức logic** mà không tạo thực thể liên kết.
- **Tên quan hệ mơ hồ** ("có", "liên quan").

## 10. Tóm tắt
- Quan hệ = liên kết có nghĩa; bậc; bản số tối thiểu (tùy chọn/bắt buộc) và tối đa (1/nhiều).
- Crow's Foot: ký hiệu ở đầu gần thực thể được đếm; đọc hai chiều.
- 1–nhiều: FK ở phía nhiều; nhiều–nhiều: thực thể liên kết.

**Kỹ năng thực hành cần đạt:** vẽ ERD khái niệm Crow's Foot, đọc mọi quan hệ theo hai chiều và đặt câu hỏi nghiệp vụ cho từng bản số.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – Cơ sở dữ liệu quan hệ](../C2-co-so-du-lieu-quan-he/00-tong-quan.md).
- [Khóa chính, khóa ngoại](../C2-co-so-du-lieu-quan-he/02-khoa-chinh-khoa-ngoai.md), [Class Diagram – association](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md).
- Nguồn: Chen (1976); Everest, G. (1976). Basic data structure models explained with a common example; Hoffer, Ramesh & Topi (2019) ch. 2.

---
[⬅️ Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md) · [➡️ Chương 2](../C2-co-so-du-lieu-quan-he/00-tong-quan.md)
