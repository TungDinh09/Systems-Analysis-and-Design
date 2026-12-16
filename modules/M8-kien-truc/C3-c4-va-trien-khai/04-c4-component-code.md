# Sơ đồ thành phần và mã C4 (C4 Component & Code Diagram)

> **M8 · Chương 3 · Khái niệm 4/6** · Nhãn: **[Cốt lõi]** (Component) · **[Mở rộng]** (Code) · Cần đọc trước: [C4 Container](03-c4-container.md), [Layered](../C2-kieu-kien-truc/01-layered.md)
> [⬅️ C4 Container](03-c4-container.md) · [➡️ C4 và UML](05-c4-va-uml.md)

## 1. Mục tiêu học tập
- Vẽ C4 Component Diagram cho một container.
- Biết khi nào cần mức 3 và mức 4, khi nào bỏ qua.
- Liên hệ mức Code với UML Class Diagram.

## 2. Bối cảnh
Mức 2 cho thấy Assistant Backend là một khối. Lập trình viên mới vào đội cần biết **bên trong** nó chia thế nào, module nào gọi module nào, và ranh giới module (ADR-01: modular monolith) nằm đâu. Đó là mức 3.

## 3. Khái niệm cốt lõi
**C4 Component Diagram:** phóng to **một container** thành các **component** – nhóm chức năng sau một giao diện rõ, chạy trong cùng tiến trình – kèm trách nhiệm và quan hệ với nhau, với container khác và hệ thống ngoài.
**C4 Code Diagram:** phóng to **một component** thành lớp/interface/bảng – thường là UML Class Diagram hoặc ERD, nên sinh tự động từ mã.

## 4. Nguyên lý hoạt động
- Chỉ vẽ mức 3 cho container **phức tạp hoặc quan trọng**; container đơn giản (Chat Widget) có thể bỏ.
- Mức 4 hầu như không cần vẽ tay: mã thay đổi nhanh, sơ đồ lỗi thời ngay; dùng IDE/công cụ sinh tự động khi cần.
- Component trên sơ đồ nên **khớp cấu trúc mã thật** (gói/module) – nếu không, sơ đồ sai hoặc mã lệch kiến trúc.

## 5. Phân loại – mức nào cho ai
| Mức | Khi nào cần | BankAssist |
|---|---|---|
| Component | Container nhiều module, nhiều đội, hoặc ràng buộc kiến trúc cần giữ | CT-02, CT-03 |
| Code | Phần phức tạp cần giải thích thiết kế | Lớp `TransactionRequest` (đã có ở [Class Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md)) |

## 6. Minh họa: Component của Assistant Backend (CT-02)
```mermaid
C4Component
    title Assistant Backend – Component
    Container(cw, "Chat Widget", "Web/SDK")
    Container(ts, "Transaction Service", "Dịch vụ")
    ContainerDb(db, "Operational Database", "PostgreSQL")
    ContainerDb(vs, "Vector Store", "CSDL vector")
    ContainerQueue(mb, "Message Broker", "Bus sự kiện")
    System_Ext(llm, "Nhà cung cấp LLM")
    System_Ext(cc, "Nền tảng tổng đài")
    Container_Boundary(ab, "Assistant Backend") {
        Component(conv, "Conversation", "Module", "Nhận tin nhắn, quản lý phiên, điều phối")
        Component(lang, "Language Understanding", "Module", "Che dữ liệu, nhận diện ý định, gọi LLM")
        Component(know, "Knowledge", "Module", "Tìm tài liệu, soạn câu trả lời có trích nguồn")
        Component(hand, "Handoff", "Module", "Tóm tắt, chuyển giao")
    }
    Rel(cw, conv, "Tin nhắn", "WebSocket")
    Rel(conv, lang, "Hiểu ý định")
    Rel(conv, know, "Hỏi đáp tri thức")
    Rel(know, lang, "Sinh câu trả lời")
    Rel(conv, hand, "Chuyển giao")
    Rel(conv, ts, "TransactionAPI", "HTTPS/gRPC")
    Rel(conv, db, "Phiên, tin nhắn", "SQL")
    Rel(know, vs, "Truy vấn đoạn tài liệu")
    Rel(lang, llm, "Văn bản đã che", "HTTPS")
    Rel(hand, cc, "Yêu cầu chuyển giao", "HTTPS")
    Rel(conv, mb, "Phát sự kiện")
```
**Cách đọc:** khung là ranh giới container Assistant Backend; bốn component bên trong là bốn module của modular monolith; các phần tử ngoài khung là container khác và hệ thống ngoài. Sơ đồ khớp [UML Component Diagram ở M7](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md): chỉ Language Understanding gọi LLM, Knowledge cần Language Understanding để sinh câu trả lời (P3 → P2 trong DFD).

**Mức Code:** nếu phóng to Knowledge, ta có các lớp như `Retriever`, `AnswerComposer`, `CitationBuilder` – vẽ bằng UML Class Diagram, không cần ký pháp C4 riêng.

## 7. Ứng dụng
- Hướng dẫn lập trình viên mới; xác định ranh giới module cần giữ.
- Đối chiếu với công cụ kiểm tra phụ thuộc trong CI.

## 8. So sánh
| | C4 Component | UML Component | UML Package |
|---|---|---|---|
| Phạm vi | Trong một container | Bất kỳ mức | Nhóm phần tử mô hình |
| Giao diện | Nhãn trên mũi tên | Ball-and-socket | Không |
| Công nghệ | Có ghi | Không bắt buộc | Không |

## 9. Lỗi tư duy phổ biến
- **Vẽ mức 3 cho mọi container** – tốn công, nhanh lỗi thời.
- **Component không khớp cấu trúc mã.**
- **Vẽ tay mức 4** rồi không cập nhật.

## 10. Tóm tắt
- C4 Component: phóng to một container thành các component cùng tiến trình.
- C4 Code: lớp/bảng, thường là UML Class/ERD, ưu tiên sinh tự động.
- Chỉ vẽ khi có giá trị; phải khớp mã thật.

**Kỹ năng thực hành cần đạt:** vẽ C4 Component cho một container quan trọng và kiểm tra sự khớp với UML Component Diagram và DFD.

## 11. Kiến thức liên quan
- Tiếp theo: [C4 và UML](05-c4-va-uml.md).
- Nguồn: Brown, S. *C4 model – Component diagram, Code diagram* (c4model.com).

---
[⬅️ C4 Container](03-c4-container.md) · [➡️ C4 và UML](05-c4-va-uml.md)
