# Ký pháp mô hình quy trình nghiệp vụ (Business Process Model and Notation, BPMN)

> **M5 · Chương 2 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Flowchart](../C1-flowchart-va-dfd/02-flowchart.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Swimlane](02-swimlane.md)

## 1. Mục tiêu học tập
- Nhận biết bốn nhóm phần tử BPMN: đối tượng luồng, dữ liệu, đối tượng kết nối, làn bơi.
- Phân biệt các loại sự kiện, hoạt động, cổng (gateway).
- Đọc và vẽ một quy trình BPMN mức mô tả.

## 2. Bối cảnh
Flowchart quá đơn giản cho quy trình nhiều bên, có sự kiện thời gian, thông điệp, xử lý song song. Mỗi công ty lại có ký pháp riêng. **BPMN** do Business Process Management Initiative phát triển (2004), nay do **OMG** duy trì (BPMN 2.0, 2011; chuẩn quốc tế ISO/IEC 19510:2013), trở thành ngôn ngữ chung cho cả người nghiệp vụ lẫn kỹ thuật, và có thể **thực thi** trên các bộ máy quy trình (process engine).

## 3. Khái niệm cốt lõi
**BPMN** là ký pháp chuẩn để mô hình hóa **quy trình nghiệp vụ**: các hoạt động, sự kiện, quyết định, người tham gia và thông điệp giữa họ.

**Bốn nhóm phần tử:**
| Nhóm | Phần tử | Ký hiệu |
|---|---|---|
| **Đối tượng luồng (Flow objects)** | Sự kiện (Event) | Hình tròn: mỏng = bắt đầu, viền kép = trung gian, đậm = kết thúc |
| | Hoạt động (Activity): Task, Sub-process | Chữ nhật bo góc (sub-process có dấu +) |
| | Cổng (Gateway) | Hình thoi: X = loại trừ (XOR), + = song song (AND), O = bao hàm (OR) |
| **Dữ liệu (Data)** | Data object, Data store | Tờ giấy gấp góc; hình trụ |
| **Đối tượng kết nối (Connecting objects)** | Sequence flow (luồng tuần tự) | Mũi tên liền |
| | Message flow (luồng thông điệp, giữa các pool) | Mũi tên nét đứt, đuôi tròn |
| | Association | Đường chấm |
| **Làn bơi (Swimlanes)** | Pool (bể – một bên tham gia), Lane (làn – vai trò trong bên đó) | Khung chữ nhật lớn chia làn |

## 4. Nguyên lý hoạt động
- **Token:** hình dung một "thẻ" chạy theo luồng tuần tự; cổng AND tách thẻ thành nhiều nhánh song song và hợp lại khi **tất cả** tới; cổng XOR chỉ cho thẻ đi **một** nhánh theo điều kiện.
- **Sequence flow chỉ trong một pool; giữa các pool chỉ dùng message flow.**
- **Sự kiện** cho biết **điều gì xảy ra** (nhận thông điệp, hết giờ, lỗi); hoạt động cho biết **việc gì được làm**.

## 5. Phân loại
**Mức mô hình (Silver, 2011):**
| Mức | Mục đích | Phần tử dùng |
|---|---|---|
| Mô tả (descriptive) | Trao đổi với nghiệp vụ | Bộ phần tử cơ bản |
| Phân tích (analytic) | Phân tích chính xác, đủ ngoại lệ | Thêm sự kiện trung gian, lỗi, hẹn giờ |
| Thực thi (executable) | Chạy trên process engine | Đầy đủ thuộc tính kỹ thuật |

**Loại sự kiện thường gặp:** None (không xác định), Message (thông điệp), Timer (hẹn giờ), Error (lỗi), Signal.

**Loại task:** User task (người làm qua phần mềm), Service task (hệ thống tự làm), Manual task, Send/Receive task, Business rule task (gọi bảng quyết định – liên kết với chuẩn DMN).

## 6. Minh họa: quy trình chuyển giao cho nhân viên (UC-07, to-be)
```mermaid
flowchart LR
    subgraph POOL1["Pool: Khách hàng"]
        K1(("Bắt đầu")) --> K2["Yêu cầu gặp<br/>nhân viên"]
        K5["Trò chuyện<br/>với nhân viên"] --> K6((("Kết thúc")))
    end
    subgraph POOL2["Pool: BankAssist"]
        B1(("Nhận<br/>yêu cầu")) --> B2["Service task:<br/>Tóm tắt hội thoại"]
        B2 --> B3["Service task:<br/>Gửi yêu cầu chuyển giao"]
        B3 --> B4{"X<br/>Có nhân viên<br/>trong 2 phút?"}
        B4 -->|"Có"| B5["Đặt phiên<br/>HandedOff"]
        B4 -->|"Không"| B6["Đề nghị khách<br/>để lại yêu cầu gọi lại"]
        B5 --> B7((("Kết thúc")))
        B6 --> B7
    end
    subgraph POOL3["Pool: Nền tảng tổng đài"]
        C1(("Nhận yêu cầu")) --> C2["Xếp hàng,<br/>gán nhân viên"]
        C2 --> C3["User task:<br/>Nhân viên đọc tóm tắt,<br/>tiếp nhận"]
    end
    K2 -.->|"thông điệp"| B1
    B3 -.->|"yêu cầu kèm tóm tắt"| C1
    C2 -.->|"đã gán nhân viên"| B4
    C3 -.->|"lời chào của nhân viên"| K5
```
**Cách đọc:** ba khung là ba **pool** (bên tham gia); mũi tên liền là sequence flow trong một pool; mũi tên **nét đứt** là message flow giữa các pool. Hình tròn đơn là sự kiện bắt đầu, hình tròn kép là sự kiện kết thúc; hình thoi "X" là cổng loại trừ. Mermaid không có ký pháp BPMN riêng – đây là bản **xấp xỉ** giữ đúng ngữ nghĩa; công cụ chuyên dụng (Camunda Modeler, bpmn.io, Bizagi) vẽ đúng hình dạng chuẩn. Ở mức phân tích, cổng "trong 2 phút" nên vẽ bằng **sự kiện hẹn giờ gắn biên (boundary timer event)**.

Liên hệ: Service task "Tóm tắt hội thoại" = chức năng 5.1; "Gửi yêu cầu chuyển giao" = 5.2 (P6); trạng thái `HandedOff` của `Conversation`.

## 7. Ứng dụng
- Mô hình as-is/to-be trong cải tiến quy trình nghiệp vụ.
- Thống nhất quy trình liên phòng ban.
- Tự động hóa quy trình (BPM, workflow engine).
- Tài liệu tuân thủ, kiểm soát nội bộ.

## 8. So sánh
| | BPMN | UML Activity | Flowchart |
|---|---|---|---|
| Đối tượng chính | Quy trình nghiệp vụ nhiều bên | Hành vi hệ thống/phần mềm | Thuật toán, quy trình đơn giản |
| Thông điệp giữa các bên | Có (message flow, pool) | Hạn chế (signal) | Không |
| Sự kiện thời gian, lỗi | Phong phú | Có (ít hơn) | Không |
| Thực thi | Có (BPMN 2.0) | Không phổ biến | Không |

## 9. Lỗi tư duy phổ biến
- **Dùng sequence flow giữa hai pool.**
- **Cổng tách không có cổng hợp tương ứng** → token bị kẹt hoặc nhân đôi.
- **Dùng quá nhiều phần tử** khi chỉ cần mức mô tả.
- **Đặt tên hoạt động là danh từ** – nên là động từ + đối tượng.

## 10. Tóm tắt
- BPMN là chuẩn OMG/ISO cho quy trình nghiệp vụ: sự kiện, hoạt động, cổng, dữ liệu, kết nối, pool/lane.
- Sequence flow trong pool; message flow giữa các pool.
- Ba mức: mô tả, phân tích, thực thi.

**Kỹ năng thực hành cần đạt:** vẽ một quy trình BPMN mức mô tả có ít nhất hai pool, một cổng XOR và message flow.

## 11. Kiến thức liên quan
- Tiếp theo: [Swimlane](02-swimlane.md).
- [Activity Diagram](03-activity-diagram-quy-trinh.md), [Decision table](../C3-logic-quyet-dinh/02-decision-table.md).
- Nguồn: OMG (2014). *BPMN 2.0.2 Specification*; ISO/IEC 19510:2013; Silver, B. (2011). *BPMN Method and Style* (2nd ed.). Cody-Cassidy; Dumas et al. (2018) ch. 3–4.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Swimlane](02-swimlane.md)
