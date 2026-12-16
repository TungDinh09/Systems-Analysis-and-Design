# Chuỗi phân tích – thiết kế đầu–cuối (End-to-end Analysis Chain)

> **M9 · Chương 1 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: các module M1–M8 (ít nhất phần [Cốt lõi])
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md)

## 1. Mục tiêu học tập
- Sắp xếp các kỹ thuật đã học thành một chuỗi hợp lý từ bài toán nghiệp vụ tới kiến trúc triển khai.
- Nêu đầu vào, đầu ra của mỗi bước và mô hình dùng ở bước đó.
- Hiểu chuỗi là **trình tự gợi ý**, lặp và quay lui được, không phải quy trình bắt buộc.

## 2. Bối cảnh
Tám module trước dạy từng kỹ thuật riêng: phân rã, yêu cầu, DFD, BPMN, ERD, UML, C4… Khi bắt đầu một dự án thật, câu hỏi đầu tiên là: **làm cái gì trước, cái gì sau, và mỗi thứ dùng kết quả nào của thứ trước?** Module này ghép các mảnh thành một bức tranh.

## 3. Khái niệm cốt lõi
**Chuỗi phân tích đầu–cuối:** trình tự các hoạt động phân tích và thiết kế, trong đó **đầu ra của bước trước là đầu vào của bước sau**, nhờ đó mọi quyết định thiết kế đều truy ngược được về nhu cầu nghiệp vụ.

> **Lưu ý quan trọng:** đây là một **trình tự hữu ích để học và để kiểm tra độ đầy đủ**, **không phải quy trình bắt buộc**. Trong dự án Agile, các bước diễn ra lặp, chồng lấn, và ở mức chi tiết khác nhau cho từng đợt phát hành. Có dự án bắt đầu từ quy trình nghiệp vụ, có dự án bắt đầu từ dữ liệu; điều quan trọng là cuối cùng các mô hình **nhất quán** với nhau.

## 4. Nguyên lý hoạt động – tám bước
| # | Bước | Câu hỏi | Mô hình/kỹ thuật chính | Học ở |
|---|---|---|---|---|
| 1 | Hiểu bài toán | Vì sao làm? Đo thành công bằng gì? | Tuyên bố mục đích, BR, bên liên quan | M1, M4 C1 |
| 2 | Xác định ranh giới | Trong/ngoài hệ thống là gì? | Context Diagram, C4 Context | M1, M2 |
| 3 | Thu thập và đặc tả yêu cầu | Hệ thống phải làm gì, tốt đến đâu? | FR, NFR, use case, user story, tiêu chí chấp nhận | M4 |
| 4 | Phân rã chức năng | Gồm những chức năng nào? | FDD, WBS | M2 |
| 5 | Mô hình quy trình | Dữ liệu và công việc chảy thế nào? | DFD, BPMN, Activity, bảng quyết định | M5 |
| 6 | Mô hình dữ liệu | Lưu thông tin gì? | ERD, lược đồ quan hệ, từ điển dữ liệu, CRUD | M6 |
| 7 | Mô hình hành vi và cấu trúc đối tượng | Đối tượng nào, trạng thái nào, tương tác ra sao? | Class, State Machine, Sequence | M7 |
| 8 | Kiến trúc và triển khai | Tổ chức và chạy thế nào để đạt NFR? | Kiểu kiến trúc, ADR, C4, Deployment | M8 |

Xuyên suốt: **truy vết** (RTM) và **kiểm tra nhất quán** sau mỗi bước – xem hai khái niệm tiếp theo.

## 5. Phân loại cách đi qua chuỗi
| Cách | Mô tả | Hợp với |
|---|---|---|
| Tuần tự trọn vẹn | Làm xong bước trước mới sang bước sau | Dự án Waterfall, hợp đồng cố định phạm vi |
| Lặp theo lát cắt | Mỗi đợt đi qua cả 8 bước cho một nhóm FR | Agile, incremental (BankAssist: 3 đợt) |
| Bắt đầu từ dữ liệu | Bước 6 trước bước 5 | Hệ thống nặng báo cáo, kho dữ liệu |
| Bắt đầu từ kiến trúc ràng buộc | Bước 8 bị khóa sớm bởi CON | Tích hợp vào nền tảng có sẵn |

## 6. Minh họa: chuỗi và các vòng phản hồi
```mermaid
flowchart LR
    S1["1 Bài toán<br/>BR, SH"] --> S2["2 Ranh giới<br/>Context"] --> S3["3 Yêu cầu<br/>FR, NFR, UC"] --> S4["4 Phân rã<br/>FDD"] --> S5["5 Quy trình<br/>DFD, BPMN"] --> S6["6 Dữ liệu<br/>ERD, CRUD"] --> S7["7 Hành vi<br/>Class, State, Sequence"] --> S8["8 Kiến trúc<br/>ADR, C4"]
    S6 -.->|"thiếu D1 Customer"| S5
    S7 -.->|"trạng thái thao tác thẻ"| S6
    S8 -.->|"NFR mơ hồ"| S3
    S5 -.->|"phạm vi chưa rõ"| S2
```
**Cách đọc:** mũi tên liền là trình tự gợi ý; mũi tên nét đứt là **vòng phản hồi** khi bước sau phát hiện thiếu sót ở bước trước. Các vòng trên là chuyện **đã thật sự xảy ra** trong giáo trình: kiểm tra CRUD ở M6 phát hiện D1 thiếu `Customer`; State Machine phát hiện thao tác thẻ cần trạng thái riêng – cả hai đều dẫn tới cập nhật sổ đăng ký case study.

## 7. Ứng dụng
- Lập kế hoạch công việc phân tích cho một dự án.
- Danh mục kiểm tra (checklist) "đã đủ mô hình chưa" trước khi chuyển sang xây dựng.
- Học: ôn lại toàn bộ giáo trình theo một mạch.

## 8. So sánh
| | Chuỗi phân tích (khái niệm này) | SDLC (M3) |
|---|---|---|
| Phạm vi | Hoạt động phân tích – thiết kế | Toàn vòng đời: lập kế hoạch → bảo trì |
| Đơn vị | Mô hình và sản phẩm phân tích | Giai đoạn dự án |
| Quan hệ | Nằm trong giai đoạn Phân tích và Thiết kế của SDLC | Bao trùm |

## 9. Lỗi tư duy phổ biến
- **Coi chuỗi là quy trình bắt buộc tuần tự** – dẫn tới "phân tích tê liệt" (analysis paralysis).
- **Vẽ mọi mô hình cho mọi hệ thống** – chọn theo câu hỏi cần trả lời ([khái niệm 4](04-chon-so-do-goc-nhin.md)).
- **Bỏ vòng phản hồi** – không cập nhật mô hình trước khi phát hiện lỗi ở mô hình sau.

## 10. Tóm tắt
- Tám bước: bài toán → ranh giới → yêu cầu → phân rã → quy trình → dữ liệu → hành vi/cấu trúc → kiến trúc.
- Đầu ra bước trước là đầu vào bước sau; truy vết và kiểm tra nhất quán xuyên suốt.
- Trình tự gợi ý, có vòng phản hồi; không bắt buộc.

**Kỹ năng thực hành cần đạt:** với một hệ thống mới, lập kế hoạch đi qua chuỗi tám bước, ghi rõ đầu vào/đầu ra mỗi bước và cách lặp.

## 11. Kiến thức liên quan
- Tiếp theo: [Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md).
- [SDLC](../../M3-sdlc/C1-cac-giai-doan-sdlc/01-tong-quan-sdlc.md), [Từ tổng quát đến chi tiết (M5)](../../M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/04-tu-tong-quat-den-chi-tiet.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 1–2; Kendall & Kendall (2019) ch. 1; IIBA (2015). *BABOK v3* ch. 3.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md)
