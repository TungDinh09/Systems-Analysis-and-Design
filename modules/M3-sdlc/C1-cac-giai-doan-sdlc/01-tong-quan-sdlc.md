# Tổng quan vòng đời phát triển hệ thống (Systems Development Life Cycle, SDLC)

> **M3 · Chương 1 · Khái niệm 1/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [SA&D trong kỹ nghệ phần mềm](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/03-sad-trong-ky-nghe-phan-mem.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Lập kế hoạch và khả thi](02-lap-ke-hoach-kha-thi.md)

## 1. Mục tiêu học tập
- Định nghĩa SDLC và nêu bảy giai đoạn.
- Hiểu mỗi giai đoạn có câu hỏi, đầu vào, đầu ra, cổng kiểm soát riêng.
- Phân biệt SDLC (khung giai đoạn) với mô hình phát triển (cách sắp xếp giai đoạn).

## 2. Bối cảnh
Thập niên 1960–1970, khi các tổ chức bắt đầu xây hệ thống thông tin lớn, họ nhận ra mọi dự án – dù khác nhau – đều phải làm cùng một nhóm việc: quyết định có làm không, hiểu cần gì, thiết kế, xây, kiểm tra, đưa vào dùng, duy trì. Gom các việc này thành một vòng đời giúp lập kế hoạch, phân công và kiểm soát. Các chuẩn như **ISO/IEC/IEEE 12207** (quy trình vòng đời phần mềm) và **15288** (quy trình vòng đời hệ thống) chính thức hóa ý tưởng này.

## 3. Khái niệm cốt lõi
**Vòng đời phát triển hệ thống (SDLC)** là **khung các giai đoạn** mà một hệ thống thông tin trải qua, từ khi được đề xuất đến khi được vận hành, bảo trì và cuối cùng thay thế hoặc loại bỏ.

Giáo trình dùng mô hình **bảy giai đoạn**:
| # | Giai đoạn | Câu hỏi chính | Sản phẩm chính |
|---|---|---|---|
| 1 | [Lập kế hoạch và nghiên cứu khả thi](02-lap-ke-hoach-kha-thi.md) | Có nên làm và làm được không? | Đề xuất dự án, báo cáo khả thi |
| 2 | [Phân tích yêu cầu](03-phan-tich-yeu-cau.md) | Hệ thống phải làm gì? | Đặc tả yêu cầu, mô hình phân tích |
| 3 | [Thiết kế](04-thiet-ke.md) | Hệ thống được xây thế nào? | Tài liệu kiến trúc, đặc tả thiết kế |
| 4 | [Hiện thực](05-hien-thuc.md) | Xây ra sao? | Mã nguồn, cấu hình |
| 5 | [Kiểm thử](06-kiem-thu.md) | Có đúng và đủ chưa? | Kết quả kiểm thử |
| 6 | [Triển khai](07-trien-khai.md) | Đưa vào dùng thế nào? | Hệ thống vận hành, người dùng đã đào tạo |
| 7 | [Bảo trì](08-bao-tri.md) | Giữ và cải thiện thế nào? | Bản sửa lỗi, nâng cấp |

Một số giáo trình gộp thành 4–5 giai đoạn (ví dụ Dennis/Wixom/Roth: Planning, Analysis, Design, Implementation), số giai đoạn khác nhau nhưng **nội dung công việc tương đương**.

**Hình ảnh trực giác:** vòng đời của một ngôi nhà: quyết định xây và xin phép, khảo sát nhu cầu, thiết kế, thi công, nghiệm thu, dọn vào ở, sửa chữa định kỳ.

## 4. Nguyên lý hoạt động
- **Đầu ra của giai đoạn trước là đầu vào của giai đoạn sau.**
- **Cổng kiểm soát (Gate / Milestone):** cuối mỗi giai đoạn có điểm duyệt để quyết định tiếp tục, điều chỉnh hay dừng.
- **Chi phí sửa lỗi tăng theo giai đoạn:** lỗi yêu cầu phát hiện ở giai đoạn bảo trì tốn kém hơn nhiều lần so với khi phát hiện ở giai đoạn phân tích (Boehm, 1981). Mức chênh cụ thể thay đổi theo dự án, nhưng xu hướng tăng được nhiều nghiên cứu xác nhận.
- **Vòng lặp:** bảo trì tạo ra yêu cầu mới, quay lại các giai đoạn đầu – vì vậy gọi là "vòng" đời.

```mermaid
flowchart LR
    P["1 Kế hoạch"] --> A["2 Phân tích"]
    A --> D["3 Thiết kế"]
    D --> I["4 Hiện thực"]
    I --> T["5 Kiểm thử"]
    T --> R["6 Triển khai"]
    R --> M["7 Bảo trì"]
    M -.->|"yêu cầu thay đổi"| P
```
**Cách đọc:** mũi tên liền là thứ tự logic của giai đoạn; mũi tên nét đứt cho thấy bảo trì sinh ra yêu cầu mới. Sơ đồ **không** nói các giai đoạn phải làm tuần tự một lần – cách sắp xếp thực tế do [mô hình phát triển](../C2-mo-hinh-phat-trien/00-tong-quan.md) quyết định.

## 5. Phân loại hoạt động
| Nhóm | Giai đoạn | Hoạt động SA&D chủ yếu |
|---|---|---|
| Định hướng | 1 | Tuyên bố vấn đề, phân tích khả thi, phạm vi |
| **Phân tích** | 2 | Thu thập yêu cầu, Context Diagram, FDD, DFD, BPMN, ERD khái niệm, use case |
| **Thiết kế** | 3 | Kiến trúc, C4, Class, Sequence, State, ERD logic/vật lý, đặc tả API |
| Xây dựng | 4, 5 | (SA&D hỗ trợ: làm rõ yêu cầu, truy vết với RTM) |
| Vận hành | 6, 7 | Kế hoạch chuyển đổi, phân tích yêu cầu thay đổi |

Ngoài ra có các **hoạt động xuyên suốt**: quản lý dự án, quản lý cấu hình, đảm bảo chất lượng, quản lý rủi ro.

## 6. Minh họa: SDLC của BankAssist
| Giai đoạn | Việc cụ thể |
|---|---|
| 1 | Viết tuyên bố vấn đề; so sánh phương án (chatbot / thiết kế lại app / thêm nhân viên); phân tích khả thi |
| 2 | Phỏng vấn CSKH, phân tích 500 cuộc gọi, viết FR-01…16, NFR-01…08, vẽ DFD, BPMN, ERD |
| 3 | ADR-01…04, C4 Container, Sequence chuyển tiền, thiết kế CSDL, đặc tả API với Core Banking |
| 4 | Xây Assistant Backend, Transaction Service, cổng quản trị |
| 5 | Kiểm thử chức năng, tích hợp, hiệu năng (NFR-01, NFR-05), an ninh, đánh giá chất lượng câu trả lời AI |
| 6 | Thí điểm với 5% khách, đào tạo CSKH, nạp tài liệu tri thức |
| 7 | Cập nhật tài liệu khi biểu phí đổi, cải thiện ý định khó, vá lỗi bảo mật |

## 7. Ứng dụng
- **Lập kế hoạch dự án** và **WBS** theo giai đoạn.
- **Xác định vai trò:** ai tham gia giai đoạn nào.
- **Đặt cổng kiểm soát:** tiêu chí để qua mỗi giai đoạn.
- **Định vị một sản phẩm tài liệu:** sơ đồ này thuộc giai đoạn nào, phục vụ ai.

## 8. So sánh
| | SDLC | Mô hình phát triển (Waterfall, Agile…) |
|---|---|---|
| Trả lời | **Những** giai đoạn/việc nào? | Làm các giai đoạn **theo thứ tự và nhịp độ nào**? |
| Tính phổ quát | Mọi dự án đều có các việc này | Mỗi dự án chọn một cách |
| Ví dụ | "Phải có kiểm thử" | "Kiểm thử cuối dự án" (Waterfall) hay "kiểm thử mỗi sprint" (Scrum) |

**Lưu ý thuật ngữ:** "SDLC" đôi khi được dùng như đồng nghĩa với "Waterfall". Đó là cách dùng không chính xác; giáo trình này dùng SDLC theo nghĩa **khung giai đoạn chung**.

## 9. Lỗi tư duy phổ biến
- **SDLC = Waterfall.** SDLC là khung; Waterfall chỉ là một cách sắp xếp khung đó.
- **Agile không có SDLC.** Agile vẫn làm đủ các giai đoạn, chỉ là trong các vòng lặp ngắn.
- **Bảo trì là việc nhỏ.** Theo nhiều khảo sát, bảo trì và tiến hóa chiếm phần lớn tổng chi phí vòng đời của phần mềm.
- **Coi kết thúc triển khai là kết thúc dự án**, không lập kế hoạch vận hành.

## 10. Tóm tắt
- SDLC = **khung bảy giai đoạn**: kế hoạch, phân tích, thiết kế, hiện thực, kiểm thử, triển khai, bảo trì.
- Mỗi giai đoạn có câu hỏi, sản phẩm, cổng kiểm soát; chi phí sửa lỗi tăng theo giai đoạn.
- SA&D tập trung ở giai đoạn 1–3 và hỗ trợ các giai đoạn còn lại.
- SDLC khác mô hình phát triển.

**Kỹ năng thực hành cần đạt:** xếp một hoạt động hoặc tài liệu bất kỳ vào đúng giai đoạn SDLC.

## 11. Kiến thức liên quan
- Tiếp theo: [Lập kế hoạch và nghiên cứu khả thi](02-lap-ke-hoach-kha-thi.md).
- [Mô hình phát triển](../C2-mo-hinh-phat-trien/00-tong-quan.md).
- [WBS](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/05-wbs.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 1; Sommerville (2015) ch. 2; ISO/IEC/IEEE 12207:2017; Boehm (1981).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Lập kế hoạch và khả thi](02-lap-ke-hoach-kha-thi.md)
