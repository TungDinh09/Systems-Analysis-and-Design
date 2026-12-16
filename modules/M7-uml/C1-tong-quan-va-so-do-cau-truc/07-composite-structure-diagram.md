# Sơ đồ cấu trúc hỗn hợp (Composite Structure Diagram)

> **M7 · Chương 1 · Khái niệm 7/8** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Component Diagram](04-component-diagram.md)
> [⬅️ Deployment Diagram](06-deployment-diagram.md) · [➡️ Profile Diagram](08-profile-diagram.md)

## 1. Mục tiêu học tập
- Định nghĩa phần (part), cổng (port), connector trong cấu trúc bên trong.
- Phân biệt Composite Structure với Class và Component Diagram.
- Đọc sơ đồ cấu trúc bên trong của một thành phần.

## 2. Bối cảnh
Class Diagram cho biết lớp A **có thể** liên kết với lớp B; nhưng **bên trong một thể hiện** cụ thể của A, các phần được nối với nhau ra sao, thông qua cổng nào? Composite Structure Diagram (thêm vào UML 2.0) trả lời câu hỏi "**cấu trúc bên trong** của một classifier lúc chạy".

## 3. Khái niệm cốt lõi
**Biểu diễn:** cấu trúc **bên trong** của một lớp/thành phần: các **phần (part)** – vai trò do thể hiện của lớp khác đảm nhận – cùng **cổng (port)** và **connector** nối chúng.
**Mục đích:** thiết kế chi tiết thành phần phức tạp, hệ thống nhúng, mẫu cộng tác.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Classifier chứa | Hộp lớn, tên ở trên |
| Part | Hộp bên trong: `tênVaiTrò : Kiểu [bội số]` |
| Port | Ô vuông nhỏ trên biên |
| Connector | Đường nối part/port |
| Collaboration [Mở rộng] | Hình elip nét đứt – mẫu cộng tác giữa các vai trò |

## 4. Nguyên lý hoạt động
- Part là **vai trò trong ngữ cảnh** của classifier chứa, không phải mọi thể hiện của lớp đó.
- Bên ngoài chỉ giao tiếp qua **port**; port ủy quyền (delegate) vào part bên trong.

## 5. Phân loại cách dùng
| Cách dùng | Ví dụ |
|---|---|
| Cấu trúc bên trong thành phần | Transaction Service |
| Cộng tác (collaboration) | Mẫu thiết kế Adapter giữa vai trò Client – Adapter – Adaptee |
| Hệ thống nhúng | Bộ điều khiển với cảm biến, cơ cấu chấp hành |

## 6. Minh họa: cấu trúc bên trong Transaction Service (CT-03)
```mermaid
flowchart LR
    IN["▣ port: TransactionAPI"]
    subgraph TS["Transaction Service"]
        H["handler : RequestHandler"]
        R["risk : RiskEvaluator"]
        O["otp : OtpVerifier"]
        X["transfer : TransferExecutor"]
        C["card : CardOperator"]
    end
    P1["▣ port: CoreBanking"]
    P2["▣ port: FraudDetection"]
    P3["▣ port: OtpGateway"]
    P4["▣ port: CardSystem"]
    IN --- H
    H --- R
    H --- O
    H --- C
    O --- X
    O --- C
    R --- P2
    O --- P3
    X --- P1
    C --- P4
```
**Cách đọc:** khung lớn là classifier Transaction Service; các hộp bên trong là **part** dạng `vaiTrò : Kiểu`; ô ▣ là **port** trên biên (Mermaid đặt ngoài khung – UML chuẩn vẽ ô vuông nằm trên đường biên); đường nối là **connector**. Các part tương ứng tiến trình DFD mức 1 của P5: 5.1 ↔ `handler`, 5.2 ↔ `risk`, 5.3 ↔ `otp`, 5.4 ↔ `transfer`, 5.5 ↔ `card`. Mỗi hệ thống ngoài có **port riêng** → dễ thay thế khi đổi nhà cung cấp OTP (chỉ đổi phần sau port).

## 7. Ứng dụng
- Thiết kế chi tiết thành phần nhiều phần cộng tác.
- Tài liệu hóa mẫu thiết kế.
- Kỹ thuật hệ thống (SysML dùng biến thể là Internal Block Diagram).

## 8. So sánh
| | Composite Structure | Class Diagram | Component Diagram |
|---|---|---|---|
| Phạm vi | Bên trong một classifier | Toàn bộ kiểu | Giữa các thành phần |
| Phần tử | Part, port, connector | Lớp, association | Thành phần, giao diện |
| Ngữ cảnh | Thể hiện trong ngữ cảnh | Kiểu chung | Khối thay thế được |

## 9. Lỗi tư duy phổ biến
- **Dùng thay Class Diagram** cho mô hình miền.
- **Vẽ part không có connector** – mất ý nghĩa cộng tác.
- **Dùng khi không cần** – đa số dự án nghiệp vụ không cần sơ đồ này.

## 10. Tóm tắt
- Composite Structure: cấu trúc bên trong – part, port, connector.
- Part là vai trò trong ngữ cảnh; giao tiếp ngoài qua port.
- Ít dùng trong hệ thống nghiệp vụ; hữu ích cho thành phần phức tạp và hệ thống nhúng.

**Kỹ năng thực hành cần đạt:** đọc một Composite Structure Diagram và ánh xạ part với tiến trình hoặc lớp tương ứng.

## 11. Kiến thức liên quan
- Tiếp theo: [Profile Diagram](08-profile-diagram.md).
- [Phân mức DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md).
- Nguồn: OMG (2017). *UML 2.5.1* §11.2–11.5; Rumbaugh, J., Jacobson, I. & Booch, G. (2004). *The UML Reference Manual* (2nd ed.).

---
[⬅️ Deployment Diagram](06-deployment-diagram.md) · [➡️ Profile Diagram](08-profile-diagram.md)
