# Activity Diagram cho mô hình quy trình (UML Activity Diagram for Process Modeling)

> **M5 · Chương 2 · Khái niệm 3/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Flowchart](../C1-flowchart-va-dfd/02-flowchart.md), [Swimlane](02-swimlane.md), [Use case](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md)
> [⬅️ Swimlane](02-swimlane.md) · [➡️ Từ tổng quát đến chi tiết](04-tu-tong-quat-den-chi-tiet.md)

## 1. Mục tiêu học tập
- Dùng Activity Diagram để mô hình hóa luồng của một use case hoặc quy trình.
- Biểu diễn song song (fork/join) và phân vùng trách nhiệm (partition).
- Biết vị trí của Activity Diagram giữa flowchart và BPMN.

## 2. Bối cảnh
Trong phân tích hướng đối tượng, nhà phân tích cần một sơ đồ quy trình **cùng ngôn ngữ UML** với use case, class, sequence. Activity Diagram của UML (ngữ nghĩa dựa trên mạng Petri từ UML 2.0) đáp ứng điều đó: mạnh hơn flowchart (song song, partition, luồng đối tượng), đơn giản hơn BPMN.

Khái niệm này tập trung vào **cách dùng trong mô hình hóa quy trình**. Đặc tả đầy đủ ký pháp nằm ở [M7 – Activity Diagram](../../M7-uml/C2-so-do-hanh-vi/02-activity-diagram.md).

## 3. Khái niệm cốt lõi
**Activity Diagram** biểu diễn **luồng các hành động** (action) và **luồng đối tượng** của một hoạt động: trình tự, điều kiện, song song, và ai chịu trách nhiệm.

Phần tử chính dùng trong mô hình quy trình:
| Phần tử | Ký hiệu | Ý nghĩa |
|---|---|---|
| Nút khởi đầu | Chấm đen | Bắt đầu |
| Hành động (action) | Chữ nhật bo góc | Một bước |
| Nút quyết định / hợp nhất (decision/merge) | Hình thoi | Rẽ nhánh theo điều kiện canh (guard) `[…]` / gộp nhánh |
| Fork / Join | Thanh đậm | Tách thành luồng song song / chờ tất cả luồng hoàn tất |
| Partition | Làn | Trách nhiệm |
| Nút đối tượng | Chữ nhật | Dữ liệu chảy giữa các hành động |
| Nút kết thúc hoạt động | Chấm đen trong vòng tròn | Kết thúc toàn bộ |

## 4. Nguyên lý hoạt động
- Ngữ nghĩa **token** giống BPMN: fork nhân token, join chờ đủ token.
- **Điều kiện canh (guard)** viết trong ngoặc vuông trên mỗi nhánh ra của nút quyết định, phải **loại trừ nhau và bao phủ đủ**.
- Thường vẽ **một Activity Diagram cho một use case** (luồng chính + thay thế + ngoại lệ).

## 5. Phân loại cách dùng
| Cách dùng | Ví dụ |
|---|---|
| Quy trình nghiệp vụ | Quy trình xử lý khiếu nại |
| Luồng use case | UC-04 Chuyển tiền |
| Logic một thao tác | Thuật toán che dữ liệu |

## 6. Minh họa: luồng UC-04 Chuyển tiền
```mermaid
flowchart TB
    S((" ")) --> A["Nhận diện ý định<br/>và tham số"]
    A --> B{" "}
    B -->|"[thiếu tham số]"| A2["Hỏi lại khách"] --> A
    B -->|"[đủ tham số]"| C["Hiển thị thông tin,<br/>hỏi xác nhận"]
    C --> D{" "}
    D -->|"[khách hủy]"| X["Hủy yêu cầu"]
    D -->|"[khách xác nhận]"| F["Kiểm tra rủi ro"]
    F --> G{" "}
    G -->|"[điểm ≥ 80]"| R["Từ chối,<br/>chuyển giao"]
    G -->|"[điểm 50–79 hoặc > 50 triệu<br/>hoặc người nhận mới]"| H["Xác nhận lại người nhận"]
    G -->|"[còn lại]"| I["Xác thực OTP"]
    H --> I
    I --> J{" "}
    J -->|"[OTP sai 3 lần hoặc hết hạn]"| X
    J -->|"[OTP đúng]"| K["Gửi lệnh tới Core Banking"]
    K --> FK["fork"]
    FK --> L["Thông báo kết quả<br/>cho khách"]
    FK --> M["Ghi nhật ký kiểm toán"]
    L --> JN["join"]
    M --> JN
    JN --> E((("●")))
    X --> E
    R --> E
```
**Cách đọc:** chấm tròn đầu là nút khởi đầu; hình thoi trống là nút quyết định, điều kiện canh trong ngoặc vuông; khối "fork" và "join" thay cho **thanh đậm** của UML (Mermaid không có ký hiệu activity riêng – đây là bản xấp xỉ). Sau khi gửi lệnh, thông báo và ghi kiểm toán chạy **song song**; hoạt động kết thúc khi cả hai xong. Ba điều kiện canh sau "Kiểm tra rủi ro" chính là RULE-01, RULE-02, RULE-03 – loại trừ nhau và bao phủ đủ. Để đơn giản, sơ đồ không vẽ nhánh Core Banking báo lỗi (luồng ngoại lệ 8b của UC-04).

## 7. Ứng dụng
- Làm rõ use case phức tạp trước khi vẽ Sequence Diagram.
- Sinh ca kiểm thử theo đường đi.
- Giao tiếp với đội phát triển bằng UML thống nhất.

## 8. So sánh
| | Activity Diagram | BPMN | Flowchart |
|---|---|---|---|
| Song song | Fork/Join | Cổng AND | Không chuẩn |
| Trách nhiệm | Partition | Pool/Lane | Swimlane (tùy chọn) |
| Thông điệp giữa tổ chức | Yếu | Mạnh | Không |
| Thuộc bộ | UML (cùng class, sequence) | Riêng (OMG) | Riêng (ISO) |
| Người đọc chính | Đội phát triển, phân tích | Nghiệp vụ và kỹ thuật | Mọi người |

## 9. Lỗi tư duy phổ biến
- **Điều kiện canh chồng lấn hoặc thiếu** (≥ 80 và ≥ 50 cùng đúng).
- **Fork không có join** hoặc join chờ nhánh không bao giờ tới.
- **Vẽ cả hệ thống trong một sơ đồ** thay vì một sơ đồ cho mỗi use case.
- **Nhầm với State Machine:** activity mô tả **việc làm**; state machine mô tả **trạng thái của một đối tượng**.

## 10. Tóm tắt
- Activity Diagram mô hình hóa luồng hành động, song song, trách nhiệm trong UML.
- Ngữ nghĩa token; điều kiện canh loại trừ và bao phủ; fork/join cho song song.
- Thường một sơ đồ cho một use case; nằm giữa flowchart và BPMN về độ phong phú.

**Kỹ năng thực hành cần đạt:** vẽ Activity Diagram cho một use case có luồng thay thế, ngoại lệ và một đoạn song song.

## 11. Kiến thức liên quan
- Tiếp theo: [Từ tổng quát đến chi tiết](04-tu-tong-quat-den-chi-tiet.md).
- [Activity Diagram (M7 – ký pháp đầy đủ)](../../M7-uml/C2-so-do-hanh-vi/02-activity-diagram.md), [State Machine](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md).
- Nguồn: OMG (2017). *UML 2.5.1 Specification* ch. 15; Fowler, M. (2003). *UML Distilled* (3rd ed.) ch. 11.

---
[⬅️ Swimlane](02-swimlane.md) · [➡️ Từ tổng quát đến chi tiết](04-tu-tong-quat-den-chi-tiet.md)
