# Kiến trúc hướng sự kiện (Event-driven Architecture)

> **M8 · Chương 2 · Khái niệm 4/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Interface và API](../C1-nen-tang-kien-truc/05-interface-va-api.md), [Monolith và Microservices](03-monolith-microservices.md)
> [⬅️ Monolith và Microservices](03-monolith-microservices.md) · [➡️ SOA](05-soa.md)

## 1. Mục tiêu học tập
- Định nghĩa sự kiện, bên phát (producer), bên nhận (consumer), broker.
- Phân biệt sự kiện với lệnh; publish-subscribe với hàng đợi điểm-điểm.
- Phân tích đánh đổi: tách rời và độ trễ thấp cho luồng chính ↔ nhất quán cuối cùng và khó theo dõi.

## 2. Bối cảnh
Trong BankAssist, sau khi chuyển tiền thành công cần: ghi kiểm toán (FR-13), cập nhật chỉ số, có thể gửi thông báo. Nếu Transaction Service gọi đồng bộ từng hệ thống, mỗi lần thêm bên quan tâm phải sửa Transaction Service, và Audit chậm thì khách chờ lâu. ADR-02 chọn hướng sự kiện để giải quyết.

## 3. Khái niệm cốt lõi
**Sự kiện (event):** một **sự thật đã xảy ra**, đặt tên ở thì quá khứ (`TransactionCompleted`, `HandoffCreated`), bất biến.
**Kiến trúc hướng sự kiện:** các thành phần giao tiếp chủ yếu bằng cách **phát và phản ứng với sự kiện**, qua **broker** trung gian; bên phát **không biết** ai nhận.

| Vai trò | Nghĩa |
|---|---|
| Producer | Phát sự kiện |
| Broker | Nhận, lưu, phân phối sự kiện (Kafka, RabbitMQ…) |
| Consumer | Đăng ký và xử lý sự kiện |
| Topic / channel | Kênh phân loại sự kiện |

**Sự kiện ≠ lệnh (command):** lệnh "hãy làm X" có đúng một bên nhận và chờ kết quả; sự kiện "X đã xảy ra" có 0..n bên nhận và không chờ.

## 4. Nguyên lý hoạt động
- **Tách rời theo thời gian và danh tính:** producer không cần consumer đang chạy, không cần biết consumer.
- **Thêm consumer không sửa producer** → mở rộng chức năng dễ.
- **Nhất quán cuối cùng:** consumer cập nhật trễ một chút.
- **Giao nhận ít nhất một lần (at-least-once):** sự kiện có thể đến lặp → consumer phải **idempotent** (bỏ qua sự kiện đã xử lý theo mã sự kiện).
- **Thứ tự** chỉ được đảm bảo trong một phân vùng/khóa.

## 5. Phân loại
| Dạng | Mô tả |
|---|---|
| Publish-subscribe | Một sự kiện → nhiều consumer |
| Hàng đợi điểm-điểm (point-to-point queue) | Một thông điệp → một consumer (phân việc) |
| Event notification | Sự kiện mỏng, consumer gọi lại để lấy chi tiết |
| Event-carried state transfer | Sự kiện mang đủ dữ liệu |
| Event sourcing [Mở rộng] | Lưu chuỗi sự kiện làm nguồn sự thật thay cho trạng thái hiện tại |
| Mô hình broker vs mediator | Broker: consumer tự phản ứng (choreography); mediator: bộ điều phối trung tâm (orchestration) |

## 6. Minh họa: luồng sự kiện của BankAssist (ADR-02)
```mermaid
flowchart LR
    TS["Transaction Service"] -->|"TransactionCompleted<br/>TransactionRejected"| MB(["CT-07 Message Broker"])
    AB["Assistant Backend"] -->|"MessageLogged<br/>HandoffCreated<br/>FeedbackSubmitted"| MB
    MB --> AU["Audit & Analytics<br/>→ ghi AuditLog (FR-13)"]
    MB --> MT["Bộ tính chỉ số<br/>(trong CT-08)"]
    MB -.->|"có thể thêm sau,<br/>không sửa producer"| NT["Dịch vụ thông báo<br/>(tương lai)"]
```
**Cách đọc:** mũi tên vào broker là phát sự kiện (nhãn là tên sự kiện); mũi tên ra là consumer đăng ký nhận. Mũi tên nét đứt minh họa lợi ích: thêm dịch vụ thông báo mà không sửa Transaction Service.

**Đánh đổi cụ thể:**
- ✓ NFR-01: khách không chờ ghi kiểm toán.
- ⚠ FR-13/NFR-06: nếu broker mất sự kiện thì mất dấu kiểm toán → cần broker bền vững (persistent) và **outbox pattern**: ghi sự kiện vào bảng outbox trong cùng transaction với `TransactionRequest`, rồi một tiến trình đẩy lên broker.

## 7. Ứng dụng
- Kiểm toán, phân tích, thông báo – việc "phụ" không nên chặn luồng chính.
- Tích hợp nhiều hệ thống (Enterprise Integration Patterns).
- Hệ thống thời gian thực: IoT, giao dịch tài chính.

## 8. So sánh
| | Gọi đồng bộ (request-response) | Hướng sự kiện |
|---|---|---|
| Bên gọi chờ | Có | Không |
| Biết bên nhận | Có | Không |
| Nhất quán | Ngay | Cuối cùng |
| Dễ theo dõi luồng | Dễ | Khó (cần tracing) |
| Thêm bên nhận | Sửa bên gọi | Chỉ thêm consumer |

## 9. Lỗi tư duy phổ biến
- **Dùng sự kiện cho việc cần kết quả ngay** (ví dụ chấm điểm rủi ro – phải đồng bộ).
- **Consumer không idempotent** → ghi kiểm toán hai lần.
- **Sự kiện đặt tên như lệnh** (`SendAudit`) – lộ ý đồ điều khiển bên nhận.
- **Quên rằng broker là điểm lỗi** cần dự phòng.

## 10. Tóm tắt
- Sự kiện = sự thật đã xảy ra; producer phát qua broker, consumer phản ứng.
- Tách rời, mở rộng dễ, không chặn luồng chính; đổi lại nhất quán cuối cùng, khó theo dõi.
- Consumer idempotent; outbox để không mất sự kiện.

**Kỹ năng thực hành cần đạt:** chọn tương tác nào trong một hệ thống nên đồng bộ, tương tác nào nên qua sự kiện, kèm lý do.

## 11. Kiến thức liên quan
- Tiếp theo: [SOA](05-soa.md).
- [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md) (thông điệp bất đồng bộ).
- Nguồn: Hohpe, G., & Woolf, B. (2003). *Enterprise Integration Patterns*; Fowler, M. (2017). What do you mean by "Event-Driven"? (martinfowler.com); Richards & Ford (2020) ch. 14; Kleppmann, M. (2017). *Designing Data-Intensive Applications* ch. 11.

---
[⬅️ Monolith và Microservices](03-monolith-microservices.md) · [➡️ SOA](05-soa.md)
