# Tổng quan thu thập yêu cầu (Requirements Elicitation)

> **M4 · Chương 2 · Khái niệm 1/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân tích bên liên quan](../C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Phỏng vấn](02-phong-van.md)

## 1. Mục tiêu học tập
- Định nghĩa thu thập yêu cầu và giải thích vì sao gọi là "khơi gợi" chứ không phải "thu gom".
- Nêu các khó khăn cố hữu khi thu thập yêu cầu.
- Chọn và phối hợp kỹ thuật thu thập theo tình huống.

## 2. Bối cảnh
Yêu cầu hiếm khi "nằm sẵn" để nhặt. Người dùng biết công việc của họ nhưng thường không biết hệ thống có thể làm gì; họ quên những điều hiển nhiên với họ; họ mô tả giải pháp thay vì vấn đề. Christel & Kang (1992) tổng kết ba nhóm khó khăn: **phạm vi** (ranh giới chưa rõ), **hiểu biết** (người dùng không chắc mình cần gì, khó diễn đạt), **biến động** (yêu cầu thay đổi theo thời gian).

## 3. Khái niệm cốt lõi
**Thu thập yêu cầu (Requirements elicitation)** là hoạt động **khơi gợi, khám phá và thu nhận** thông tin về nhu cầu từ bên liên quan và các nguồn khác (tài liệu, hệ thống hiện có), bằng các kỹ thuật có chủ đích.

Từ "elicit" nghĩa là **khơi ra** – nhà phân tích chủ động giúp bên liên quan nói ra điều họ biết nhưng chưa diễn đạt được.

**Tri thức ngầm (Tacit knowledge):** những gì người ta biết làm nhưng khó nói thành lời (ví dụ cách nhân viên CSKH "đoán" khách đang gặp lừa đảo). Đây là lý do cần phối hợp nhiều kỹ thuật.

## 4. Nguyên lý hoạt động
Quy trình thu thập (BABOK):
1. **Chuẩn bị:** mục tiêu, bên liên quan, kỹ thuật, tài liệu nền.
2. **Tiến hành:** phỏng vấn, workshop, quan sát…
3. **Ghi nhận kết quả:** biên bản, ghi chú, mô hình nháp.
4. **Xác nhận kết quả:** gửi lại cho bên liên quan kiểm tra hiểu đúng.
5. **Phân tích và lặp lại:** phát hiện khoảng trống → vòng thu thập mới.

**Nguyên tắc tam giác hóa (triangulation):** dùng nhiều nguồn và kỹ thuật cho cùng một chủ đề để kiểm tra chéo – điều người ta **nói** (phỏng vấn), điều người ta **làm** (quan sát), điều **được ghi** (tài liệu) thường khác nhau.

## 5. Phân loại kỹ thuật
| Nhóm | Kỹ thuật | Mạnh ở |
|---|---|---|
| Hỏi trực tiếp | [Phỏng vấn](02-phong-van.md), [Bảng hỏi](05-bang-hoi.md) | Hiểu sâu / thu thập diện rộng |
| Nhóm | [Workshop](03-hoi-thao-workshop.md), focus group | Đồng thuận, giải quyết mâu thuẫn |
| Quan sát | [Quan sát](04-quan-sat.md), nghiên cứu dân tộc học | Tri thức ngầm, quy trình thật |
| Tài liệu, dữ liệu | [Phân tích tài liệu](06-phan-tich-tai-lieu.md), phân tích nhật ký, phân tích giao diện hệ thống | Quy tắc, dữ liệu, hiện trạng |
| Trực quan, thử nghiệm | [Làm mẫu thử](07-lam-mau-thu.md), kịch bản (scenario), storyboard | Yêu cầu giao diện, xác nhận |

## 6. Minh họa: kế hoạch thu thập BankAssist
| Chủ đề | Kỹ thuật phối hợp | Với ai |
|---|---|---|
| Nhóm yêu cầu lặp lại | Phân tích 500 bản ghi cuộc gọi + phỏng vấn trưởng CSKH | SH-03, dữ liệu tổng đài |
| Cách nhân viên xử lý khóa thẻ, chuyển giao | Quan sát 2 ca trực + phỏng vấn | SH-02 |
| Quy tắc rủi ro chuyển tiền | Workshop | SH-05, SH-07, SH-02 |
| Biểu phí, chính sách | Phân tích tài liệu | SH-10 |
| Thói quen dùng kênh số của khách | Bảng hỏi 2.000 khách | SH-01 |
| Luồng hội thoại | Mẫu thử Wizard of Oz | SH-01 |

## 7. Ứng dụng
- Chọn kỹ thuật theo: **loại thông tin cần**, **số người**, **mức hiểu biết hiện có**, **thời gian và ngân sách**, **mức độ địa lý phân tán**.
- Lặp lại thu thập ở mỗi vòng phát triển (Agile: backlog refinement).

## 8. So sánh
| | Thu thập (elicitation) | Phân tích (analysis) |
|---|---|---|
| Mục đích | Lấy thông tin thô | Tổ chức, mô hình hóa, phát hiện mâu thuẫn và khoảng trống |
| Sản phẩm | Ghi chú, biên bản | Yêu cầu có cấu trúc, mô hình |
| Quan hệ | Đan xen, lặp vòng | |

## 9. Lỗi tư duy phổ biến
- **"Hỏi người dùng họ muốn gì" là đủ.**
- **Chỉ dùng một kỹ thuật.**
- **Chỉ nói chuyện với quản lý**, không với người làm thật.
- **Không xác nhận lại** điều mình hiểu.

## 10. Tóm tắt
- Thu thập là **khơi gợi** chủ động, đối mặt với khó khăn về phạm vi, hiểu biết, biến động.
- Quy trình: chuẩn bị → tiến hành → ghi nhận → xác nhận → lặp.
- Phối hợp nhiều kỹ thuật để tam giác hóa; mỗi kỹ thuật mạnh ở loại thông tin khác nhau.

**Kỹ năng thực hành cần đạt:** lập kế hoạch thu thập ghép chủ đề – kỹ thuật – bên liên quan.

## 11. Kiến thức liên quan
- Tiếp theo: [Phỏng vấn](02-phong-van.md).
- [Phân tích bên liên quan](../C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md).
- Nguồn: IIBA (2015). *BABOK v3* ch. 4, 10; Christel, M. & Kang, K. (1992). *Issues in Requirements Elicitation*. CMU/SEI-92-TR-012; Zowghi, D. & Coulin, C. (2005). Requirements elicitation: A survey of techniques, approaches, and tools. In *Engineering and Managing Software Requirements*. Springer.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Phỏng vấn](02-phong-van.md)
