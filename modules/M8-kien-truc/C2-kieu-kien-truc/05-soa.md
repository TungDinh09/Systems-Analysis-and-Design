# Kiến trúc hướng dịch vụ (Service-Oriented Architecture – SOA)

> **M8 · Chương 2 · Khái niệm 5/7** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Monolith và Microservices](03-monolith-microservices.md), [Event-driven](04-event-driven.md)
> [⬅️ Event-driven](04-event-driven.md) · [➡️ MVC](06-mvc.md)

## 1. Mục tiêu học tập
- Mô tả SOA: dịch vụ doanh nghiệp, hợp đồng dịch vụ, ESB.
- Phân biệt SOA với microservices.
- Nhận ra dấu vết SOA trong hệ thống ngân hàng hiện có.

## 2. Bối cảnh
Những năm 2000, các tổ chức lớn có hàng trăm ứng dụng riêng lẻ (ngân hàng lõi, thẻ, CRM…) không nói chuyện được với nhau. SOA ra đời để **tái sử dụng năng lực nghiệp vụ** ở cấp doanh nghiệp qua các dịch vụ có hợp đồng chuẩn. Nhiều ngân hàng Việt Nam vẫn vận hành lớp tích hợp kiểu SOA – BankAssist sẽ phải làm việc với nó.

## 3. Khái niệm cốt lõi
**SOA:** kiểu kiến trúc tổ chức năng lực doanh nghiệp thành **dịch vụ** có **hợp đồng chuẩn hóa**, **tái sử dụng** bởi nhiều ứng dụng, thường tích hợp qua **Enterprise Service Bus (ESB)** – một tầng trung gian định tuyến, chuyển đổi định dạng, điều phối.

| Đặc điểm | Nội dung |
|---|---|
| Hợp đồng chuẩn | Thường WSDL/SOAP (XML), nay cả REST |
| Tái sử dụng | Mục tiêu chính – một dịch vụ "Khách hàng" cho mọi ứng dụng |
| ESB | Logic định tuyến, chuyển đổi, điều phối nằm ở bus |
| Quản trị (governance) | Danh mục dịch vụ, chuẩn chung toàn doanh nghiệp |

## 4. Nguyên lý hoạt động
Nguyên tắc dịch vụ (Erl): hợp đồng chuẩn hóa, gắn kết lỏng, trừu tượng, tái sử dụng, tự trị, phi trạng thái, khám phá được, kết hợp được (composability).

## 5. Phân loại dịch vụ trong SOA
| Loại | Ví dụ ngân hàng |
|---|---|
| Dịch vụ thực thể (entity service) | Dịch vụ Tài khoản, Khách hàng |
| Dịch vụ tác vụ (task service) | Mở tài khoản (kết hợp nhiều entity service) |
| Dịch vụ tiện ích (utility service) | Gửi SMS, ghi log |

## 6. Minh họa: BankAssist trong bối cảnh SOA của ngân hàng (giả định học tập)
```mermaid
flowchart LR
    TS["BankAssist<br/>Transaction Service"] --> ESB{{"ESB của ngân hàng<br/>định tuyến, chuyển đổi XML↔JSON"}}
    MB["Mobile Banking"] --> ESB
    IB["Internet Banking"] --> ESB
    ESB --> CB["Dịch vụ Core Banking"]
    ESB --> CARD["Dịch vụ Thẻ"]
    ESB --> OTP["Dịch vụ OTP"]
```
**Cách đọc:** nhiều ứng dụng kênh (Mobile, Internet Banking, BankAssist) dùng chung các dịch vụ doanh nghiệp qua ESB. **Giả định:** sổ đăng ký case study không quy định ESB; sơ đồ minh họa tình huống phổ biến. Nếu có ESB, ràng buộc CON-01 "dùng API Core Banking hiện có" thực tế nghĩa là gọi qua ESB, và độ trễ của ESB phải tính vào ngân sách thời gian.

## 7. Ứng dụng
- Tích hợp doanh nghiệp lớn với nhiều hệ thống kế thừa (legacy).
- Ngân hàng, bảo hiểm, viễn thông, chính phủ.

## 8. So sánh
| | SOA | Microservices |
|---|---|---|
| Phạm vi | Doanh nghiệp | Một ứng dụng/sản phẩm |
| Mục tiêu chính | Tái sử dụng | Triển khai độc lập, tốc độ thay đổi |
| Logic tích hợp | Ở ESB ("smart pipes") | Ở dịch vụ ("smart endpoints, dumb pipes") |
| Dữ liệu | Thường dùng chung | Riêng mỗi dịch vụ |
| Quản trị | Tập trung | Phân tán theo đội |

## 9. Lỗi tư duy phổ biến
- **ESB phình thành "monolith ở giữa"** chứa logic nghiệp vụ, mọi thay đổi phải qua đội ESB.
- **Coi microservices chỉ là "SOA làm đúng"** – mục tiêu khác nhau.
- **Tái sử dụng bằng mọi giá** – dịch vụ chung quá nhiều bên phụ thuộc, khó thay đổi.

## 10. Tóm tắt
- SOA: dịch vụ doanh nghiệp tái sử dụng, hợp đồng chuẩn, thường qua ESB.
- Khác microservices ở phạm vi, mục tiêu, vị trí logic tích hợp và dữ liệu.
- Vẫn phổ biến trong ngân hàng; hệ thống mới thường phải tích hợp với nó.

**Kỹ năng thực hành cần đạt:** so sánh SOA và microservices theo năm tiêu chí và nhận diện ESB trong một sơ đồ tích hợp.

## 11. Kiến thức liên quan
- Tiếp theo: [MVC](06-mvc.md).
- Nguồn: Erl, T. (2005). *Service-Oriented Architecture: Concepts, Technology, and Design*; Richards & Ford (2020) ch. 16; The Open Group (2011). *SOA Reference Architecture*.

---
[⬅️ Event-driven](04-event-driven.md) · [➡️ MVC](06-mvc.md)
