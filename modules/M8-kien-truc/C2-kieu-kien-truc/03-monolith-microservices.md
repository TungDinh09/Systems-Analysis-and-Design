# Nguyên khối và vi dịch vụ (Monolith vs. Microservices)

> **M8 · Chương 2 · Khái niệm 3/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Trách nhiệm và phụ thuộc](../C1-nen-tang-kien-truc/04-trach-nhiem-va-phu-thuoc.md), [Kiến trúc chức năng](../C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md)
> [⬅️ Client-Server](02-client-server.md) · [➡️ Event-driven](04-event-driven.md)

## 1. Mục tiêu học tập
- Định nghĩa monolith, modular monolith, microservices.
- Phân tích đánh đổi giữa chúng theo thuộc tính chất lượng và tổ chức đội.
- Giải thích quyết định ADR-01 của BankAssist.

## 2. Bối cảnh
"Nên dùng microservices không?" là một trong những câu hỏi kiến trúc gây tranh cãi nhất. Câu trả lời đúng hầu như luôn là "tùy": vào quy mô đội, mức trưởng thành vận hành, và thuộc tính chất lượng nào cần nhất.

## 3. Khái niệm cốt lõi
| Kiểu | Định nghĩa |
|---|---|
| Nguyên khối (monolith) | Toàn bộ chức năng **triển khai như một đơn vị** (một tiến trình/gói) |
| Nguyên khối dạng module (modular monolith) | Một đơn vị triển khai, nhưng **chia module có ranh giới và giao diện rõ**, cấm truy cập chéo vào bên trong |
| Vi dịch vụ (microservices) | Hệ thống gồm nhiều **dịch vụ nhỏ triển khai độc lập**, mỗi dịch vụ quanh một năng lực nghiệp vụ, **sở hữu dữ liệu riêng**, giao tiếp qua mạng (Lewis & Fowler, 2014) |

## 4. Nguyên lý hoạt động
- **Đơn vị triển khai = đơn vị thay đổi độc lập.** Microservices cho phép phát hành dịch vụ A mà không động tới B – lợi lớn khi **nhiều đội**.
- **Lời gọi trong tiến trình → lời gọi mạng:** chậm hơn, có thể lỗi, cần timeout, retry, idempotency, theo dõi phân tán.
- **Dữ liệu riêng mỗi dịch vụ:** không còn transaction ACID xuyên dịch vụ; phải dùng nhất quán cuối cùng hoặc mẫu Saga.
- **"Thuế microservices":** hạ tầng CI/CD, giám sát, service discovery – chi phí cố định cao.

## 5. Phân loại – đánh đổi
| Thuộc tính | Monolith | Modular monolith | Microservices |
|---|---|---|---|
| Đơn giản vận hành | Cao | Cao | Thấp |
| Triển khai độc lập | Không | Không | Có |
| Mở rộng từng phần | Không | Không | Có |
| Cô lập lỗi/bảo mật | Thấp | Thấp | Cao |
| Hiệu năng gọi nội bộ | Cao | Cao | Thấp hơn |
| Hợp đội | 1 đội | 1–3 đội | Nhiều đội |
| Dễ tách sau này | Khó | **Dễ** | — |

## 6. Minh họa: lựa chọn lai của BankAssist (ADR-01)
```mermaid
flowchart LR
    subgraph MM["CT-02 Assistant Backend – modular monolith"]
        direction TB
        M1["module Conversation"]
        M2["module Language Understanding"]
        M3["module Knowledge"]
        M4["module Handoff"]
    end
    TS["CT-03 Transaction Service<br/>dịch vụ riêng, vùng bảo mật cao"]
    AU["CT-08 Audit & Analytics<br/>dịch vụ riêng"]
    MM -->|"TransactionAPI"| TS
    MM -.->|"sự kiện"| AU
    TS -.->|"sự kiện"| AU
```
**Cách đọc:** khung lớn là **một** đơn vị triển khai chứa bốn module có ranh giới (modular monolith). Transaction Service và Audit & Analytics là dịch vụ riêng. Đây là **kiến trúc lai**: không thuần monolith, không thuần microservices.

**Lý do (ADR-01):**
- Đội nhỏ, ra mắt trong 6 tháng (CON-04) → không gánh nổi "thuế microservices" cho mọi phần.
- Giao dịch cần **cô lập bảo mật** (BR-03, vùng mạng riêng, chỉ nó gọi Core Banking) → tách riêng xứng đáng.
- Modular monolith giữ đường tách sau này: nếu Knowledge cần mở rộng riêng, tách module đó thành dịch vụ.

## 7. Ứng dụng
- Startup/đội nhỏ: bắt đầu monolith (tốt nhất là modular).
- Tổ chức lớn, nhiều đội, cần phát hành độc lập: microservices.
- Tách dần (strangler fig pattern) khi monolith cũ quá lớn.

## 8. So sánh
| | Microservices | SOA |
|---|---|---|
| Kích thước dịch vụ | Nhỏ, một năng lực | Thường lớn hơn, cấp doanh nghiệp |
| Giao tiếp | Đầu mút đơn giản, "smart endpoints, dumb pipes" | Thường qua ESB thông minh |
| Dữ liệu | Riêng mỗi dịch vụ | Thường dùng chung |

Xem chi tiết ở [SOA](05-soa.md).

## 9. Lỗi tư duy phổ biến
- **"Monolith phân tán" (distributed monolith):** tách dịch vụ nhưng vẫn dùng chung CSDL hoặc phải triển khai cùng lúc → chịu nhược điểm cả hai.
- **Tách quá nhỏ** – mỗi thao tác cần hàng chục lời gọi mạng.
- **Chọn microservices vì mốt** khi chỉ có một đội.
- **Coi monolith là "xấu"** – modular monolith là lựa chọn hợp lý cho nhiều hệ thống.

## 10. Tóm tắt
- Monolith: một đơn vị triển khai; modular monolith: thêm ranh giới module rõ; microservices: nhiều dịch vụ độc lập, dữ liệu riêng.
- Đánh đổi chính: độc lập và cô lập ↔ độ phức tạp vận hành và mạng.
- BankAssist chọn lai: modular monolith + tách Transaction Service vì bảo mật.

**Kỹ năng thực hành cần đạt:** với một hệ thống và bối cảnh đội cụ thể, đề xuất monolith/modular monolith/microservices và lập luận bằng bảng đánh đổi.

## 11. Kiến thức liên quan
- Tiếp theo: [Event-driven](04-event-driven.md).
- [Chọn kiến trúc và ADR](07-chon-kien-truc-adr.md).
- Nguồn: Lewis, J., & Fowler, M. (2014). *Microservices* (martinfowler.com); Newman, S. (2021). *Building Microservices* (2nd ed.); Newman, S. (2019). *Monolith to Microservices*; Richards & Ford (2020) ch. 13, 17.

---
[⬅️ Client-Server](02-client-server.md) · [➡️ Event-driven](04-event-driven.md)
