# Giao diện và API (Interface & API)

> **M8 · Chương 1 · Khái niệm 5/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Giao diện (M1)](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md), [Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md)
> [⬅️ Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md) · [➡️ Chương 2](../C2-kieu-kien-truc/00-tong-quan.md)

## 1. Mục tiêu học tập
- Định nghĩa API (Application Programming Interface – giao diện lập trình ứng dụng) như một hợp đồng.
- Phân biệt các kiểu API: REST, RPC/gRPC, sự kiện (asynchronous).
- Nêu các yếu tố của một hợp đồng API tốt: thao tác, dữ liệu, lỗi, phiên bản, bảo mật, idempotency.

## 2. Bối cảnh
Ở M1, giao diện là "điểm gặp giữa hai hệ thống". Ở mức kiến trúc, giao diện giữa các container là **API**, và là thứ **khó thay đổi nhất**: khi Chat Widget trên hàng triệu điện thoại đã gọi một API, đổi nó nghĩa là phải hỗ trợ song song phiên bản cũ.

## 3. Khái niệm cốt lõi
**API:** hợp đồng mô tả **những thao tác** một thành phần cung cấp, **dữ liệu vào/ra**, **lỗi có thể xảy ra**, và **cam kết phi chức năng** (thời gian phản hồi, giới hạn tần suất), cho phép bên gọi dùng mà **không cần biết bên trong**.

**Các yếu tố của hợp đồng:**
| Yếu tố | Ví dụ BankAssist |
|---|---|
| Thao tác | `POST /transfers`, `POST /transfers/{id}/otp` |
| Dữ liệu | `amount`, `beneficiaryId`, `requestId` |
| Lỗi | `409 DUPLICATE_REQUEST`, `422 RISK_REJECTED`, `410 OTP_EXPIRED` |
| Phiên bản | `/v1/…` |
| Bảo mật | mTLS giữa container; token người dùng |
| Idempotency (gọi lặp không gây tác dụng lặp) | Gửi lại cùng `requestId` → không chuyển tiền hai lần |
| Cam kết phi chức năng | P95 ≤ 500 ms (giá trị minh họa) |

## 4. Nguyên lý hoạt động
- **Che giấu thông tin (information hiding, Parnas):** API công bố điều ổn định, giấu điều hay thay đổi.
- **Hợp đồng trước, mã sau (contract-first):** viết đặc tả (ví dụ OpenAPI) trước, hai đội làm song song theo đặc tả.
- **Tương thích ngược:** thêm trường tùy chọn thì được; đổi nghĩa/xóa trường thì phải tăng phiên bản.
- **Thiết kế cho lỗi:** gọi qua mạng luôn có thể timeout; API giao dịch phải idempotent (xem phát hiện ở [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md)).

## 5. Phân loại
| Kiểu | Cách giao tiếp | Hợp với | BankAssist |
|---|---|---|---|
| REST/HTTP | Đồng bộ, tài nguyên + động từ HTTP | API công khai, đơn giản | Chat Widget → API Gateway → Assistant Backend |
| RPC (gRPC) | Đồng bộ, gọi thủ tục, nhị phân | Nội bộ, hiệu năng cao | Assistant Backend → Transaction Service (lựa chọn khả dĩ) |
| Sự kiện (event) | Bất đồng bộ, qua broker | Thông báo, tách rời | `TransactionCompleted` → Message Broker |
| Streaming (WebSocket/SSE) | Hai chiều/đẩy liên tục | Chat thời gian thực | Gửi từng phần câu trả lời tới Chat Widget |

## 6. Minh họa: các API giữa container
```mermaid
flowchart LR
    CW["CT-01 Chat Widget"] -->|"REST + WebSocket<br/>/v1/conversations"| GW["API Gateway"]
    GW --> AB["CT-02 Assistant Backend"]
    AB -->|"TransactionAPI<br/>(đồng bộ, idempotent)"| TS["CT-03 Transaction Service"]
    TS -->|"API có sẵn (CON-01)"| CB["Core Banking"]
    TS -.->|"sự kiện<br/>TransactionCompleted"| MB["CT-07 Message Broker"]
    AB -.->|"sự kiện<br/>MessageLogged, HandoffCreated"| MB
    MB -.-> AU["CT-08 Audit & Analytics"]
```
**Cách đọc:** mũi tên liền là API đồng bộ (bên gọi chờ trả lời), nhãn ghi kiểu/tên API; mũi tên nét đứt là sự kiện bất đồng bộ. API Gateway là điểm vào duy nhất từ Internet (vùng DMZ). Với Core Banking, BankAssist **không thiết kế** API mà phải dùng API sẵn có (CON-01) – đây là ràng buộc giao diện.

## 7. Ứng dụng
- Chia việc giữa các đội theo hợp đồng.
- Kiểm thử hợp đồng (contract testing) để phát hiện phá vỡ tương thích.
- Đặc tả cho tích hợp với bên ngoài (tổng đài EX-09).

## 8. So sánh
| | Interface (lập trình) | API | Giao diện người dùng (UI) |
|---|---|---|---|
| Bên dùng | Mã cùng tiến trình | Hệ thống/thành phần khác | Con người |
| Qua mạng | Không | Thường có | — |
| Thay đổi | Biên dịch lại | Cần phiên bản | Thiết kế UX |

## 9. Lỗi tư duy phổ biến
- **API lộ cấu trúc CSDL** (trả nguyên bảng) – mọi thay đổi bảng phá bên gọi.
- **Không định nghĩa lỗi** – bên gọi đoán.
- **Bỏ qua idempotency cho giao dịch tài chính.**
- **API "nói chuyện" quá nhiều (chatty)** – một thao tác nghiệp vụ cần 10 lời gọi, tăng độ trễ.

## 10. Tóm tắt
- API là hợp đồng: thao tác, dữ liệu, lỗi, phiên bản, bảo mật, cam kết phi chức năng.
- Kiểu: REST, RPC, sự kiện, streaming – chọn theo nhu cầu đồng bộ và hiệu năng.
- Contract-first, tương thích ngược, idempotency cho thao tác quan trọng.

**Kỹ năng thực hành cần đạt:** viết hợp đồng cho một API giao dịch gồm thao tác, dữ liệu, mã lỗi và cơ chế idempotency.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – Kiểu kiến trúc](../C2-kieu-kien-truc/00-tong-quan.md).
- [Event-driven](../C2-kieu-kien-truc/04-event-driven.md), [Client-Server](../C2-kieu-kien-truc/02-client-server.md).
- Nguồn: Fielding, R. T. (2000). *Architectural Styles and the Design of Network-based Software Architectures* (luận án, ch. 5 – REST); OpenAPI Initiative (2021). *OpenAPI Specification 3.1*; Hohpe & Woolf (2003).

---
[⬅️ Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md) · [➡️ Chương 2](../C2-kieu-kien-truc/00-tong-quan.md)
