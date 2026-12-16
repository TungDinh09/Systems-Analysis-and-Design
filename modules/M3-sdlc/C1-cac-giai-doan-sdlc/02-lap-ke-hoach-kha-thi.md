# Lập kế hoạch và nghiên cứu khả thi (Planning and Feasibility Study)

> **M3 · Chương 1 · Khái niệm 2/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan SDLC](01-tong-quan-sdlc.md), [Giải quyết vấn đề](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/01-giai-quyet-van-de.md)
> [⬅️ Tổng quan SDLC](01-tong-quan-sdlc.md) · [➡️ Phân tích yêu cầu](03-phan-tich-yeu-cau.md)

## 1. Mục tiêu học tập
- Mô tả mục tiêu và sản phẩm của giai đoạn lập kế hoạch.
- Đánh giá khả thi theo các khía cạnh: kỹ thuật, kinh tế, vận hành, pháp lý, lịch trình.
- Tính các chỉ số kinh tế cơ bản: ROI, thời gian hoàn vốn.

## 2. Bối cảnh
Không phải ý tưởng nào cũng nên làm. Nhiều dự án thất bại không phải vì làm kém mà vì **không nên bắt đầu**: lợi ích không bù chi phí, công nghệ chưa chín, tổ chức chưa sẵn sàng, hoặc vướng pháp lý. Giai đoạn lập kế hoạch là **cổng đầu tiên** để trả lời "có nên làm không" trước khi tiêu tốn nguồn lực lớn.

## 3. Khái niệm cốt lõi
- **Lập kế hoạch (Planning):** giai đoạn xác định **vì sao** cần hệ thống, **phạm vi** sơ bộ, và **có nên đầu tư** không; nếu có thì lập kế hoạch dự án.
- **Nghiên cứu khả thi (Feasibility study):** đánh giá có hệ thống **khả năng thành công** của dự án theo nhiều khía cạnh.

Sản phẩm điển hình:
- **Yêu cầu dự án (System request / Project request):** nhà tài trợ, nhu cầu nghiệp vụ, giá trị kỳ vọng, ràng buộc.
- **Báo cáo khả thi (Feasibility report)**.
- **Điều lệ dự án (Project charter)** và kế hoạch dự án sơ bộ (phạm vi, WBS mức cao, lịch, ngân sách, rủi ro).

## 4. Nguyên lý hoạt động
Trình tự thường gặp:
1. Nhà tài trợ nêu nhu cầu → **tuyên bố vấn đề**.
2. Đề xuất **các phương án** (luôn có phương án "không làm gì").
3. **Phân tích khả thi** từng phương án.
4. **Chọn phương án**, viết điều lệ dự án.
5. **Cổng duyệt:** ban lãnh đạo phê duyệt ngân sách cho giai đoạn phân tích.

## 5. Phân loại: các khía cạnh khả thi
Viết tắt dễ nhớ **TELOS**:
| Khía cạnh | Câu hỏi | Ví dụ BankAssist |
|---|---|---|
| **Kỹ thuật (Technical)** | Công nghệ có sẵn và đội có làm được không? | LLM tiếng Việt đã đủ tốt? Đội có kinh nghiệm tích hợp Core Banking? |
| **Kinh tế (Economic)** | Lợi ích có lớn hơn chi phí không? | Chi phí xây + vận hành + phí LLM so với tiết kiệm chi phí tổng đài |
| **Pháp lý (Legal)** | Có vi phạm luật, quy định không? | Gửi dữ liệu khách ra nhà cung cấp LLM có hợp pháp? → dẫn tới NFR-03, CON-03 |
| **Vận hành / Tổ chức (Operational)** | Người dùng và tổ chức có chấp nhận và vận hành được không? | Khách có tin trợ lý AI? Nhân viên CSKH có ủng hộ hay lo mất việc? |
| **Lịch trình (Schedule)** | Có hoàn thành kịp thời hạn không? | 6 tháng (CON-04) có đủ không? |

**Chỉ số kinh tế cơ bản:**
- **Chi phí** = chi phí phát triển (một lần) + chi phí vận hành (định kỳ).
- **Lợi ích** = hữu hình (giảm chi phí, tăng doanh thu) + vô hình (hài lòng, hình ảnh).
- **ROI (Return on Investment)** = (Tổng lợi ích – Tổng chi phí) / Tổng chi phí.
- **Thời gian hoàn vốn (Payback period):** thời điểm lợi ích tích lũy bằng chi phí tích lũy.
- **NPV (Net Present Value – giá trị hiện tại ròng)** [Mở rộng]: quy dòng tiền tương lai về giá trị hiện tại.

## 6. Minh họa: phân tích kinh tế sơ bộ BankAssist (số liệu hư cấu)
| Hạng mục | Năm 0 | Năm 1 | Năm 2 | Năm 3 |
|---|---|---|---|---|
| Chi phí phát triển | 12 tỷ | | | |
| Chi phí vận hành (hạ tầng, phí LLM, đội nội dung) | | 4 tỷ | 4 tỷ | 4 tỷ |
| Lợi ích: giảm chi phí tổng đài (giả định giảm 40% nhóm lặp lại) | | 6 tỷ | 10 tỷ | 10 tỷ |
| Dòng tiền ròng | –12 tỷ | +2 tỷ | +6 tỷ | +6 tỷ |
| Lũy kế | –12 tỷ | –10 tỷ | –4 tỷ | +2 tỷ |

- ROI sau 3 năm = (26 – 24) / 24 ≈ 8% – thấp; hoàn vốn cuối năm thứ 3.
- **Kết luận phân tích:** dự án chỉ khả thi về kinh tế nếu đạt BR-01 (giảm 40%). Đây là **giả định rủi ro cao** cần kiểm chứng sớm – lý do chọn **ra mắt thí điểm** và mô hình phát triển lặp ở [chương 2](../C2-mo-hinh-phat-trien/00-tong-quan.md).

## 7. Ứng dụng
- **Trước khi khởi động dự án:** báo cáo khả thi là cơ sở để ban lãnh đạo quyết định.
- **Tại các cổng sau:** khả thi được **đánh giá lại** khi có thêm thông tin (ví dụ sau phân tích, chi phí thực tế khác ước tính).
- **Xác định rủi ro sớm:** mỗi khía cạnh "khả thi có điều kiện" là một rủi ro cần quản lý.

## 8. So sánh
| | Lập kế hoạch | Phân tích yêu cầu |
|---|---|---|
| Câu hỏi | Có nên làm? Làm phương án nào? | Phương án đã chọn phải làm gì chính xác? |
| Mức chi tiết | Thô, đủ để quyết định | Chi tiết, đủ để thiết kế |
| Người quyết định | Nhà tài trợ, ban lãnh đạo | Bên liên quan nghiệp vụ |

## 9. Lỗi tư duy phổ biến
- **Bỏ qua phương án "không làm gì"** hoặc chỉ đánh giá đúng một phương án đã chọn sẵn.
- **Chỉ đánh giá khả thi kỹ thuật**, bỏ qua pháp lý và vận hành – đặc biệt nguy hiểm với dự án AI.
- **Lợi ích lạc quan, chi phí bi quan quá ít:** quên chi phí vận hành định kỳ (phí LLM, đội nội dung).
- **Coi khả thi là quyết định một lần**, không đánh giá lại.

## 10. Tóm tắt
- Lập kế hoạch trả lời **"có nên làm và làm phương án nào"**.
- Khả thi theo **TELOS**: kỹ thuật, kinh tế, pháp lý, vận hành, lịch trình.
- Chỉ số kinh tế: chi phí một lần + định kỳ, lợi ích hữu hình + vô hình, ROI, hoàn vốn.
- Khả thi phải được đánh giá lại tại các cổng sau.

**Kỹ năng thực hành cần đạt:** lập bảng khả thi TELOS cho hai phương án và tính ROI, thời gian hoàn vốn từ bảng dòng tiền đơn giản.

## 11. Kiến thức liên quan
- Tiếp theo: [Phân tích yêu cầu](03-phan-tich-yeu-cau.md).
- [Giải quyết vấn đề](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/01-giai-quyet-van-de.md), [Yêu cầu nghiệp vụ](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md).
- [Spiral](../C2-mo-hinh-phat-trien/04-spiral.md) – mô hình lấy rủi ro làm trung tâm.
- Nguồn: Dennis, Wixom & Roth (2018) ch. 2; Kendall & Kendall (2019) ch. 3.

---
[⬅️ Tổng quan SDLC](01-tong-quan-sdlc.md) · [➡️ Phân tích yêu cầu](03-phan-tich-yeu-cau.md)
