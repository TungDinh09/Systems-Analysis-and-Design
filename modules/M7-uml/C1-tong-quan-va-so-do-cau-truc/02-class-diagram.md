# Sơ đồ lớp (Class Diagram)

> **M7 · Chương 1 · Khái niệm 2/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan UML](01-tong-quan-uml.md), [Quan hệ và bản số](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/04-quan-he-ban-so.md)
> [⬅️ Tổng quan UML](01-tong-quan-uml.md) · [➡️ Object Diagram](03-object-diagram.md)

## 1. Mục tiêu học tập
- Biểu diễn lớp với thuộc tính, thao tác, phạm vi truy cập.
- Phân biệt các quan hệ: association, aggregation, composition, generalization, dependency, realization.
- Vẽ class diagram mức phân tích (mô hình miền) cho BankAssist.

## 2. Bối cảnh
Class Diagram là sơ đồ UML được dùng nhiều nhất. Nó là "xương sống" của phân tích và thiết kế hướng đối tượng: định nghĩa **những khái niệm** hệ thống làm việc với, **dữ liệu và hành vi** của chúng, và **quan hệ** giữa chúng.

## 3. Khái niệm cốt lõi
**Biểu diễn:** cấu trúc **tĩnh** của hệ thống – lớp, thuộc tính, thao tác, quan hệ.
**Mục đích:** mô hình miền (phân tích), thiết kế cấu trúc phần mềm (thiết kế), làm tài liệu mã.

**Phần tử và ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Lớp (Class) | Hộp ba ngăn: tên / thuộc tính / thao tác |
| Thuộc tính | `phạmVi tên : Kiểu [bội số] = mặcĐịnh` |
| Thao tác | `phạmVi tên(tham số : Kiểu) : KiểuTrảVề` |
| Phạm vi (visibility) | `+` public, `-` private, `#` protected, `~` package |
| Lớp trừu tượng | Tên in nghiêng hoặc «abstract» |
| Giao diện (Interface) | «interface» |
| Kiểu liệt kê | «enumeration» |

## 4. Nguyên lý hoạt động: các quan hệ
| Quan hệ | Ký pháp | Ý nghĩa | Ví dụ |
|---|---|---|---|
| **Association** | Đường liền, bội số ở hai đầu | Đối tượng lớp này biết/liên kết đối tượng lớp kia | `Customer` 1 — 0..* `Conversation` |
| **Aggregation** | Hình thoi rỗng ở phía tổng thể | "Có" – phần có thể tồn tại độc lập | (ít dùng; ngữ nghĩa UML không chặt) |
| **Composition** | Hình thoi đặc ở phía tổng thể | "Gồm" – phần **không** tồn tại khi tổng thể bị hủy; mỗi phần thuộc đúng một tổng thể | `Conversation` ◆— `Message` |
| **Generalization** | Mũi tên tam giác rỗng tới lớp cha | "Là một loại" – kế thừa | `TransferRequest` ▷ `TransactionRequest` |
| **Dependency** | Mũi tên nét đứt | Dùng tạm thời (tham số, biến cục bộ) | `RiskPolicy` ⇢ `TransactionRequest` |
| **Realization** | Nét đứt, tam giác rỗng | Lớp hiện thực giao diện | `FraudGatewayAdapter` ⇢▷ «interface» `RiskScorer` |

**Ba góc nhìn (Fowler):** khái niệm (mô hình miền), đặc tả (giao diện), hiện thực (lớp mã).

## 5. Phân loại theo mục đích
| Mức | Chứa | Dùng ở |
|---|---|---|
| Mô hình miền (domain model) | Lớp khái niệm, thuộc tính chính, association | Phân tích |
| Class diagram thiết kế | Thêm thao tác, kiểu, phạm vi, giao diện, lớp dịch vụ | Thiết kế |
| Class diagram hiện thực | Khớp mã | Tài liệu, sinh mã |

## 6. Minh họa: mô hình miền phần giao dịch BankAssist
```mermaid
classDiagram
    class Customer {
        +customerId : UUID
        +coreBankingRef : String
    }
    class Conversation {
        +conversationId : UUID
        +status : ConversationStatus
        +startedAt : DateTime
        +close()
        +handOff(reason : String) HandoffRequest
    }
    class Message {
        +sender : SenderType
        +maskedContent : String
        +intent : String
    }
    class Beneficiary {
        +accountNumber : String
        +bankCode : String
        +accountName : String
        +isNew(now : DateTime) Boolean
    }
    class TransactionRequest {
        <<abstract>>
        +requestId : UUID
        +status : TransactionStatus
        +createdAt : DateTime
        +cancel()
    }
    class TransferRequest {
        +amount : Money
        +riskScore : Integer
        +applyRisk(score : Integer)
    }
    class CardRequest {
        +cardRef : String
        +action : CardAction
    }
    class OtpChallenge {
        +issuedAt : DateTime
        +expiresAt : DateTime
        +failedAttempts : Integer
        +verify(code : String) Boolean
    }
    class TransactionStatus {
        <<enumeration>>
        Draft
        RiskChecking
        AwaitingOtp
        Submitted
        Completed
        Failed
        Rejected
        Cancelled
    }
    Customer "1" -- "0..*" Conversation
    Customer "1" -- "0..*" Beneficiary
    Conversation "1" *-- "1..*" Message
    Conversation "1" -- "0..*" TransactionRequest
    TransactionRequest <|-- TransferRequest
    TransactionRequest <|-- CardRequest
    TransferRequest "0..*" --> "0..1" Beneficiary : người nhận
    TransactionRequest "1" *-- "0..*" OtpChallenge
    TransactionRequest ..> TransactionStatus
```
**Cách đọc:** mỗi hộp là một lớp (tên / thuộc tính / thao tác, `+` là public); `*--` là **composition** (hình thoi đặc phía tổng thể: tin nhắn không tồn tại ngoài phiên; thử thách OTP không tồn tại ngoài yêu cầu); `<|--` là **generalization** (chuyển tiền và thao tác thẻ là hai loại yêu cầu giao dịch); `-->` là association có hướng điều hướng; số ở hai đầu là **bội số**. So với ERD ở [M6](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/04-quan-he-ban-so.md): class diagram thêm **thao tác** (`verify`, `applyRisk`) và **kế thừa**; trường `type` của bảng được thay bằng hai lớp con – một quyết định thiết kế phổ biến khi hai loại có hành vi khác nhau (RULE-05 vs RULE-01…03).

## 7. Ứng dụng
- Mô hình miền khi phân tích; cơ sở thống nhất thuật ngữ (Domain-Driven Design gọi là "ngôn ngữ chung" – ubiquitous language).
- Thiết kế cấu trúc mã, giao diện, phân lớp.
- Đầu vào ERD/lược đồ CSDL (ánh xạ đối tượng – quan hệ).

## 8. So sánh
| | Class Diagram | ERD |
|---|---|---|
| Có hành vi (thao tác) | Có | Không |
| Kế thừa | Có sẵn | Chỉ ở EER |
| Khóa ngoại | Không (dùng association) | Có (mức logic) |
| Bội số | `0..1`, `1..*` | Crow's Foot |

## 9. Lỗi tư duy phổ biến
- **Vẽ mọi getter/setter** – làm rối sơ đồ phân tích.
- **Dùng composition khi phần tồn tại độc lập** (`Customer` ◆— `Beneficiary`? Người nhận thuộc khách nhưng việc xóa khách có xóa người nhận là quyết định nghiệp vụ – mặc định dùng association).
- **Kế thừa để dùng lại mã** khi không có quan hệ "là một loại".
- **Đặt khóa ngoại làm thuộc tính** (`conversationId` trong `Message`) thay vì association – trộn mô hình dữ liệu vào mô hình đối tượng.

## 10. Tóm tắt
- Class Diagram: lớp (tên/thuộc tính/thao tác), phạm vi, bội số.
- Quan hệ: association, aggregation, composition, generalization, dependency, realization.
- Ba mức: mô hình miền, thiết kế, hiện thực; khác ERD ở hành vi và kế thừa.

**Kỹ năng thực hành cần đạt:** vẽ mô hình miền với bội số đúng, chọn đúng association/composition/generalization và giải thích lựa chọn.

## 11. Kiến thức liên quan
- Tiếp theo: [Object Diagram](03-object-diagram.md).
- [Thực thể và thuộc tính](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md), [State Machine](../C2-so-do-hanh-vi/03-state-machine-diagram.md).
- Nguồn: OMG (2017). *UML 2.5.1* ch. 9, 11; Fowler (2003) ch. 3, 5; Larman, C. (2004). *Applying UML and Patterns* (3rd ed.) ch. 9; Evans, E. (2003). *Domain-Driven Design*.

---
[⬅️ Tổng quan UML](01-tong-quan-uml.md) · [➡️ Object Diagram](03-object-diagram.md)
