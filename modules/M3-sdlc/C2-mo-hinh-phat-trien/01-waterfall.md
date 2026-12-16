# Mô hình thác nước (Waterfall Model)

> **M3 · Chương 2 · Khái niệm 1/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan SDLC](../C1-cac-giai-doan-sdlc/01-tong-quan-sdlc.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Iterative](02-iterative.md)

## 1. Mục tiêu học tập
- Mô tả mô hình thác nước và giả định nền tảng của nó.
- Nêu điểm mạnh, điểm yếu và điều kiện phù hợp.
- Hiểu đúng nguồn gốc lịch sử (Royce, 1970).

## 2. Bối cảnh
Waterfall là mô hình phát triển phần mềm được biết đến sớm nhất, chịu ảnh hưởng từ kỹ thuật xây dựng và sản xuất – nơi thay đổi sau khi đã đổ móng rất đắt. Bài báo thường được dẫn là của **Winston Royce (1970)**. Điều thú vị: Royce trình bày mô hình tuần tự thuần túy như một cách **có rủi ro**, và đề xuất bổ sung phản hồi, làm mẫu thử, làm hai lần. Cách hiểu "Waterfall = tuần tự cứng nhắc" phần nhiều đến từ cách người sau áp dụng, ví dụ chuẩn quân sự DOD-STD-2167 (1985).

## 3. Khái niệm cốt lõi
**Mô hình thác nước** là mô hình thực hiện các giai đoạn SDLC **tuần tự, mỗi giai đoạn một lần**, giai đoạn sau chỉ bắt đầu khi giai đoạn trước hoàn thành và được phê duyệt; sản phẩm mỗi giai đoạn là tài liệu chính thức.

**Giả định nền tảng:** yêu cầu **có thể biết đầy đủ và ổn định** ngay từ đầu.

## 4. Nguyên lý hoạt động
```mermaid
flowchart TB
    A["Yêu cầu"] --> B["Thiết kế"]
    B --> C["Hiện thực"]
    C --> D["Kiểm thử"]
    D --> E["Triển khai"]
    E --> F["Bảo trì"]
```
**Cách đọc:** dòng chảy một chiều như thác nước. Mỗi mũi tên là một **cổng phê duyệt** với tài liệu đầy đủ (đặc tả yêu cầu được "đóng băng" – baseline – trước khi thiết kế).

Đặc điểm:
- **Kế hoạch toàn bộ từ đầu**: phạm vi, lịch, ngân sách cố định.
- **Tài liệu dày** làm phương tiện bàn giao giữa các nhóm.
- **Người dùng tham gia chủ yếu ở đầu (yêu cầu) và cuối (chấp nhận).**
- **Phần mềm chạy được xuất hiện muộn.**

## 5. Phân loại biến thể
| Biến thể | Khác biệt |
|---|---|
| Waterfall thuần | Không quay lại |
| Waterfall có phản hồi | Cho phép quay lại giai đoạn liền trước để sửa |
| **V-model** | Ghép mỗi giai đoạn đặc tả với một mức kiểm thử ([xem Kiểm thử](../C1-cac-giai-doan-sdlc/06-kiem-thu.md)) |
| Sashimi | Các giai đoạn gối đầu nhau một phần |

## 6. Minh họa: nếu BankAssist dùng Waterfall
- Tháng 1–2: viết đầy đủ FR-01…16, NFR, ký duyệt.
- Tháng 3: thiết kế đầy đủ.
- Tháng 4–5: xây toàn bộ.
- Tháng 6: kiểm thử, triển khai.

**Vấn đề:** BR-01 (giảm 40% cuộc gọi) dựa trên hai giả định ngầm – khách sẽ chịu chuyển từ gọi điện sang chat, và LLM trả lời đủ tốt cho tiếng Việt ngân hàng – – không thể biết chắc cho tới khi có người dùng thật. Với Waterfall, tháng 6 mới biết giả định sai, khi ngân sách đã tiêu gần hết. Ngoài ra chất lượng LLM thay đổi nhanh, yêu cầu tháng 1 có thể đã lạc hậu ở tháng 6.

**Tuy nhiên:** một phần của BankAssist – **tích hợp với Core Banking** (giao diện ổn định, đặc tả rõ, rủi ro an toàn cao) – có tính chất phù hợp với cách làm kế hoạch chặt, tài liệu đầy đủ.

## 7. Ứng dụng: khi nào phù hợp
- Yêu cầu **rõ, ổn định**, ít thay đổi (ví dụ: tuân thủ một quy định cố định).
- Công nghệ **quen thuộc**.
- **Hợp đồng giá cố định** hoặc môi trường quản lý đòi hỏi phê duyệt tài liệu chính thức.
- Hệ thống **an toàn sống còn** với yêu cầu chứng nhận (y tế, hàng không) – thường dùng V-model.
- Dự án **nhỏ, ngắn**.

## 8. So sánh
| | Waterfall | Các mô hình lặp |
|---|---|---|
| Thời điểm có phần mềm chạy | Cuối dự án | Sớm, nhiều lần |
| Xử lý thay đổi | Đắt, qua kiểm soát chính thức | Được chờ đón, đưa vào vòng sau |
| Phát hiện rủi ro | Muộn | Sớm |
| Khả năng dự báo ban đầu | Cao (trên giấy) | Thấp hơn về phạm vi, cao hơn về thực tế |

## 9. Lỗi tư duy phổ biến
- **Waterfall luôn tệ.** Nó phù hợp trong điều kiện yêu cầu ổn định và quản lý chặt.
- **Royce đề xuất Waterfall thuần.** Bài báo của ông chỉ ra rủi ro của cách làm đó.
- **Đã ký duyệt yêu cầu thì yêu cầu sẽ không đổi.** Thực tế vẫn đổi; chỉ là đổi tốn kém hơn.
- **Tài liệu nhiều = chất lượng cao.**

## 10. Tóm tắt
- Waterfall: các giai đoạn **tuần tự, một lần**, cổng phê duyệt, tài liệu chính thức.
- Giả định yêu cầu biết trước và ổn định.
- Mạnh: dự báo, kiểm soát, tài liệu. Yếu: phần mềm muộn, rủi ro phát hiện muộn, khó thay đổi.
- Phù hợp: yêu cầu ổn định, công nghệ quen, môi trường quản lý chặt.

**Kỹ năng thực hành cần đạt:** đánh giá một dự án có thỏa các điều kiện để dùng Waterfall hay không.

## 11. Kiến thức liên quan
- Tiếp theo: [Iterative](02-iterative.md).
- [Kiểm thử – mô hình chữ V](../C1-cac-giai-doan-sdlc/06-kiem-thu.md).
- Nguồn: Royce, W. W. (1970). Managing the development of large software systems. *Proc. IEEE WESCON*; Sommerville (2015) ch. 2; Larman & Basili (2003). Iterative and incremental development: A brief history. *IEEE Computer*, 36(6).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Iterative](02-iterative.md)
