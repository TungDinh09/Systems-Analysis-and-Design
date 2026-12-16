# Sơ đồ tuần tự (Sequence Diagram)

> **M7 · Chương 3 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Use case (đặc tả)](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md), [Component Diagram](../C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Communication Diagram](02-communication-diagram.md)

## 1. Mục tiêu học tập
- Đọc ký pháp lifeline, thông điệp đồng bộ/bất đồng bộ, activation, combined fragment.
- Vẽ Sequence Diagram cho một kịch bản use case qua nhiều thành phần.
- Dùng Sequence Diagram để phát hiện vấn đề tích hợp, hiệu năng, an ninh.

## 2. Bối cảnh
Use case nói "hệ thống làm gì"; nhưng bên trong, **thành phần nào gọi thành phần nào, theo thứ tự nào, đồng bộ hay bất đồng bộ**? Đây là câu hỏi cốt lõi khi thiết kế tích hợp. Sequence Diagram là sơ đồ tương tác phổ biến nhất, bắt nguồn từ Message Sequence Chart trong viễn thông.

## 3. Khái niệm cốt lõi
**Biểu diễn:** **trình tự thông điệp theo thời gian** giữa các bên tham gia trong **một kịch bản**.
**Mục đích:** thiết kế tương tác giữa đối tượng/thành phần, đặc tả tích hợp, làm rõ use case.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Lifeline | Hộp tên + đường nét đứt dọc (thời gian chạy xuống) |
| Thông điệp đồng bộ | Mũi tên liền, đầu **đặc** – người gửi chờ |
| Thông điệp bất đồng bộ | Mũi tên liền, đầu **mở** – không chờ |
| Trả về | Mũi tên nét đứt |
| Activation (thanh thực thi) | Hình chữ nhật hẹp trên lifeline |
| Combined fragment | Khung có toán tử: `alt` (chọn một), `opt` (tùy chọn), `loop` (lặp), `par` (song song), `break`, `ref` (tham chiếu tương tác khác) |

## 4. Nguyên lý hoạt động
- Thời gian chạy **từ trên xuống**; thứ tự theo chiều dọc là thứ tự xảy ra.
- Một Sequence Diagram = **một kịch bản** (hoặc một vài nhánh qua `alt`) – không cố vẽ mọi khả năng.
- Lifeline có thể là tác nhân, thành phần, đối tượng – chọn **một mức** nhất quán.

## 5. Phân loại theo mức
| Mức | Lifeline | Dùng ở |
|---|---|---|
| Hệ thống (system sequence) | Tác nhân ↔ Hệ thống (hộp đen) | Phân tích – sự kiện hệ thống của use case |
| Thành phần/dịch vụ | Container, dịch vụ ngoài | Thiết kế tích hợp |
| Đối tượng | Đối tượng lớp | Thiết kế chi tiết |

## 6. Minh họa: UC-04 chuyển tiền – mức thành phần
```mermaid
sequenceDiagram
    autonumber
    actor KH as Khách hàng
    participant CW as Chat Widget
    participant AB as Assistant Backend
    participant TS as Transaction Service
    participant FD as Fraud Detection
    participant OTP as Cổng OTP
    participant CB as Core Banking
    participant MB as Message Broker
    KH->>CW: "chuyển 2 triệu cho Lan"
    CW->>AB: tin nhắn
    AB->>AB: che dữ liệu, nhận diện ý định
    AB-->>CW: thông tin người nhận, số tiền, phí
    KH->>CW: xác nhận
    CW->>AB: xác nhận
    AB->>TS: tạo yêu cầu chuyển tiền
    TS->>FD: chấm điểm rủi ro
    FD-->>TS: điểm = 20
    alt điểm ≥ 80
        TS-->>AB: Rejected
        AB-->>CW: từ chối, đề nghị chuyển giao
    else điểm < 80
        TS->>OTP: gửi OTP
        TS-->>AB: AwaitingOtp
        AB-->>CW: mời nhập OTP
        KH->>CW: mã OTP
        CW->>AB: mã OTP
        AB->>TS: xác thực OTP
        TS->>CB: lệnh chuyển tiền
        CB-->>TS: thành công
        TS-)MB: sự kiện TransactionCompleted
        TS-->>AB: Completed
        AB-->>CW: thông báo thành công
    end
```
**Cách đọc:** mỗi cột là một lifeline; thời gian chạy xuống; số thứ tự tự động giúp tham chiếu. `->>` là thông điệp đồng bộ, `-->>` là trả về, `-)` là thông điệp **bất đồng bộ** (Transaction Service phát sự kiện tới Message Broker mà không chờ – ADR-02). Khung `alt` là combined fragment chọn một trong hai nhánh theo RULE-01. Để gọn, sơ đồ bỏ nhánh RULE-02 (xác nhận lại người nhận) và các ngoại lệ OTP – có thể vẽ ở sơ đồ riêng hoặc thêm fragment `alt`.

**Phát hiện nhờ sơ đồ:**
- **Hiệu năng:** bước 8–9 (Fraud Detection) và 16–17 (Core Banking) là lời gọi đồng bộ ra ngoài trong khi khách chờ → cần đặt timeout và xử lý khi quá hạn (đã gặp ở [Hiện thực](../../M3-sdlc/C1-cac-giai-doan-sdlc/05-hien-thuc.md)).
- **An ninh:** Assistant Backend **không bao giờ** gọi Core Banking trực tiếp ✓ (ADR-01).
- **Idempotency:** nếu bước 16 bị timeout nhưng Core Banking đã chuyển tiền, thử lại sẽ chuyển hai lần → cần mã yêu cầu duy nhất (`requestId`) gửi kèm lệnh.

## 7. Ứng dụng
- Thiết kế tích hợp và đặc tả API.
- Làm rõ trách nhiệm từng thành phần cho mỗi bước use case.
- Phân tích thời gian phản hồi (NFR-01), điểm lỗi, timeout.

## 8. So sánh
| | Sequence | Communication | Activity |
|---|---|---|---|
| Nhấn mạnh | **Thứ tự thời gian** | **Cấu trúc liên kết** | Luồng việc |
| Đọc thứ tự | Trên xuống | Theo số thứ tự | Theo mũi tên |
| Mạnh khi | Nhiều thông điệp, rẽ nhánh | Ít thông điệp, nhiều đối tượng | Quy trình, song song |

## 9. Lỗi tư duy phổ biến
- **Vẽ mọi nhánh trong một sơ đồ** → không đọc được.
- **Trộn mức** (lifeline "Khách hàng" cạnh lifeline "lớp RiskEvaluator").
- **Không phân biệt đồng bộ/bất đồng bộ.**
- **Thông điệp là động từ chung chung** ("xử lý") thay vì tên thao tác/dữ liệu cụ thể.

## 10. Tóm tắt
- Sequence Diagram: lifeline, thông điệp (đồng bộ, bất đồng bộ, trả về), activation, combined fragment.
- Một sơ đồ cho một kịch bản; chọn một mức lifeline.
- Rất hiệu quả để phát hiện vấn đề tích hợp, hiệu năng, an ninh.

**Kỹ năng thực hành cần đạt:** vẽ Sequence Diagram mức thành phần cho một use case, có ít nhất một `alt` và một thông điệp bất đồng bộ, và rút ra các vấn đề tích hợp.

## 11. Kiến thức liên quan
- Tiếp theo: [Communication Diagram](02-communication-diagram.md).
- [Event-driven](../../M8-kien-truc/C2-kieu-kien-truc/04-event-driven.md), [Interface và API](../../M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md).
- Nguồn: OMG (2017). *UML 2.5.1* §17.2–17.8; Fowler (2003) ch. 4; Larman (2004) ch. 10, 15.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Communication Diagram](02-communication-diagram.md)
