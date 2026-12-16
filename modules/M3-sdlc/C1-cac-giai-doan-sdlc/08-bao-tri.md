# Giai đoạn bảo trì (Maintenance Phase)

> **M3 · Chương 1 · Khái niệm 8/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Triển khai](07-trien-khai.md)
> [⬅️ Triển khai](07-trien-khai.md) · [➡️ Tổng quan chương 2](../C2-mo-hinh-phat-trien/00-tong-quan.md)

## 1. Mục tiêu học tập
- Nêu bốn loại bảo trì.
- Hiểu vì sao bảo trì chiếm phần lớn chi phí vòng đời.
- Mô tả quy trình xử lý yêu cầu thay đổi và vai trò của tài liệu SA&D.

## 2. Bối cảnh
Hệ thống thông tin sống trong môi trường thay đổi: luật mới, sản phẩm mới, công nghệ mới, người dùng có nhu cầu mới. **Luật Lehman về tiến hóa phần mềm** (Lehman, 1980) phát biểu rằng một hệ thống được dùng trong thế giới thực **phải liên tục thay đổi**, nếu không sẽ ngày càng kém hữu ích; và khi thay đổi, độ phức tạp tăng lên trừ khi có nỗ lực giảm nó.

## 3. Khái niệm cốt lõi
**Bảo trì (Maintenance)** là giai đoạn **sửa đổi hệ thống sau khi đã đưa vào vận hành** để sửa lỗi, thích ứng với môi trường, cải thiện, hoặc phòng ngừa vấn đề – kéo dài cho tới khi hệ thống bị thay thế hoặc loại bỏ (retirement).

## 4. Nguyên lý hoạt động
Quy trình xử lý một **yêu cầu thay đổi (Change Request)**:
```mermaid
flowchart LR
    A["Tiếp nhận<br/>yêu cầu thay đổi"] --> B["Phân tích<br/>tác động"]
    B --> C{"Hội đồng<br/>phê duyệt"}
    C -->|"Từ chối / hoãn"| Z["Ghi nhận<br/>và phản hồi"]
    C -->|"Duyệt"| D["Cập nhật<br/>yêu cầu và thiết kế"]
    D --> E["Hiện thực<br/>và kiểm thử"]
    E --> F["Kiểm thử hồi quy"]
    F --> G["Triển khai<br/>bản cập nhật"]
```
**Cách đọc:** mỗi thay đổi đi qua một **vòng SDLC thu nhỏ**. Bước "phân tích tác động" dùng [RTM](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md) và [ma trận CRUD](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md) để biết thay đổi ảnh hưởng tới những phần nào. **Hội đồng kiểm soát thay đổi (Change Control Board, CCB)** là nhóm có thẩm quyền quyết định thay đổi nào được làm.

## 5. Phân loại: bốn loại bảo trì (ISO/IEC 14764)
| Loại | Mục đích | Ví dụ BankAssist |
|---|---|---|
| **Sửa lỗi (Corrective)** | Sửa lỗi đã xảy ra | Trợ lý hiểu nhầm "khóa thẻ phụ" thành "khóa thẻ chính" |
| **Thích ứng (Adaptive)** | Theo kịp thay đổi môi trường | Core Banking đổi phiên bản API; quy định mới về xác thực giao dịch |
| **Hoàn thiện (Perfective)** | Cải thiện, thêm tính năng | Thêm tra cứu khoản vay; cải thiện tốc độ |
| **Phòng ngừa (Preventive)** | Ngăn vấn đề tương lai | Tái cấu trúc module Hiểu ngôn ngữ; nâng cấp thư viện có lỗ hổng |

Nhiều khảo sát cho thấy **hoàn thiện và thích ứng** chiếm phần lớn công sức bảo trì, còn sửa lỗi chỉ là phần nhỏ hơn – nghĩa là bảo trì chủ yếu là **tiến hóa**, không chỉ "sửa hỏng".

**Bảo trì nội dung (đặc thù BankAssist):** Kho tri thức (D2) phải được cập nhật mỗi khi biểu phí, quy định thay đổi – đây là việc của EX-03, không phải đội kỹ thuật. Đây là lý do có Knowledge Admin Portal (CT-04).

## 6. Minh họa: phân tích tác động một thay đổi
**Yêu cầu:** *"Nâng ngưỡng xác nhận lại từ 50 triệu lên 100 triệu."*
| Bị ảnh hưởng | Cụ thể |
|---|---|
| Yêu cầu | RULE-02, FR-09 |
| Mô hình | Decision table RULE-02; Activity Diagram chuyển tiền |
| Mã | Transaction Service – thành phần đánh giá rủi ro |
| Kiểm thử | TC-FR09-03 và các ca biên (50, 100 triệu) |
| Bên liên quan | SH-05 (Khối Quản trị rủi ro) phải duyệt; cập nhật tài liệu tri thức cho khách |

Nhờ tài liệu SA&D và truy vết, phân tích tác động mất vài giờ thay vì nhiều ngày dò mã.

## 7. Ứng dụng
- **Ngân sách vòng đời** phải tính chi phí bảo trì nhiều năm.
- **Thiết kế cho khả năng bảo trì (maintainability)**: module hóa, coupling thấp, quy tắc tách ra cấu hình.
- **Quyết định loại bỏ/thay thế** khi chi phí bảo trì vượt lợi ích – quay lại giai đoạn 1.

## 8. So sánh
| | Phát triển mới | Bảo trì |
|---|---|---|
| Xuất phát | Không có hệ thống | Hệ thống đang chạy, có người dùng |
| Rủi ro chính | Xây sai | Làm hỏng cái đang chạy (hồi quy) |
| Tài liệu quan trọng nhất | Yêu cầu | Truy vết, tài liệu kiến trúc, ADR |

## 9. Lỗi tư duy phổ biến
- **Bảo trì = sửa lỗi.** Phần lớn là thích ứng và hoàn thiện.
- **Sửa mã mà không cập nhật tài liệu.** Lần thay đổi sau sẽ phân tích sai.
- **Không kiểm thử hồi quy.**
- **Coi hệ thống AI "học tự động" nên không cần bảo trì.** Kho tri thức, bộ đánh giá, câu lệnh đều phải được cập nhật có kiểm soát.

## 10. Tóm tắt
- Bảo trì là sửa đổi sau vận hành, tới khi hệ thống bị loại bỏ; theo luật Lehman, hệ thống thực **phải** thay đổi.
- Bốn loại: sửa lỗi, thích ứng, hoàn thiện, phòng ngừa.
- Mỗi thay đổi là vòng SDLC thu nhỏ; tài liệu SA&D và truy vết giúp phân tích tác động nhanh và đúng.

**Kỹ năng thực hành cần đạt:** phân loại một yêu cầu thay đổi và liệt kê các yêu cầu, mô hình, mã, kiểm thử, bên liên quan bị ảnh hưởng.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – Mô hình phát triển](../C2-mo-hinh-phat-trien/00-tong-quan.md).
- [Truy vết xuyên mô hình](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md), [Coupling](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md).
- Nguồn: ISO/IEC/IEEE 14764:2022; Lehman (1980); Sommerville (2015) ch. 9.

---
[⬅️ Triển khai](07-trien-khai.md) · [➡️ Tổng quan chương 2](../C2-mo-hinh-phat-trien/00-tong-quan.md)
