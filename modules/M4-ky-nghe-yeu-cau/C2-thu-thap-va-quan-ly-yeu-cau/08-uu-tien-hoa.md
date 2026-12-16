# Ưu tiên hóa yêu cầu (Requirements Prioritization)

> **M4 · Chương 2 · Khái niệm 8/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu nghiệp vụ](../C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md)
> [⬅️ Làm mẫu thử](07-lam-mau-thu.md) · [➡️ Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md)

## 1. Mục tiêu học tập
- Giải thích vì sao phải ưu tiên.
- Áp dụng MoSCoW, ma trận giá trị – chi phí, mô hình Kano.
- Xử lý mâu thuẫn ưu tiên giữa các bên liên quan.

## 2. Bối cảnh
Thời gian, ngân sách, nhân lực luôn có hạn (CON-04: 6 tháng). Không thể làm mọi thứ cùng lúc. Nếu không ưu tiên rõ, đội sẽ làm những gì người nói to nhất yêu cầu, hoặc những gì thú vị về kỹ thuật – không phải những gì mang lại giá trị nhất.

## 3. Khái niệm cốt lõi
**Ưu tiên hóa** là việc **xếp thứ tự** yêu cầu theo tiêu chí đã thống nhất (giá trị, chi phí, rủi ro, phụ thuộc, tuân thủ) để quyết định **làm gì trước, làm gì sau, không làm gì**.

## 4. Nguyên lý hoạt động
- **Tiêu chí phải thống nhất trước** khi xếp hạng.
- **Người có thẩm quyền** (Product Owner, nhà tài trợ) quyết định cuối; nhà phân tích cung cấp thông tin.
- **Ưu tiên thay đổi theo thời gian** – xem lại mỗi vòng.
- **Phụ thuộc** có thể buộc làm yêu cầu ít giá trị trước (ví dụ FR-08 OTP phải có trước FR-06 chuyển tiền).

## 5. Phân loại kỹ thuật
**MoSCoW** (Clegg, DSDM):
| Mức | Ý nghĩa |
|---|---|
| **M**ust have | Bắt buộc; thiếu thì phát hành vô nghĩa hoặc không hợp lệ |
| **S**hould have | Quan trọng nhưng có cách tạm thời |
| **C**ould have | Có thì tốt |
| **W**on't have (this time) | Thống nhất **không** làm lần này |

**Ma trận giá trị – chi phí (hoặc giá trị – công sức):** giá trị cao, chi phí thấp → làm trước ("quick wins"); giá trị thấp, chi phí cao → loại.

**Mô hình Kano** [Mở rộng] (Kano, 1984): yêu cầu **cơ bản** (thiếu thì bất mãn, có thì không ai khen), **hiệu năng** (càng tốt càng hài lòng), **hấp dẫn** (bất ngờ, gây thích thú).

**Khác [Mở rộng]:** bỏ phiếu 100 điểm, WSJF (Weighted Shortest Job First, dùng trong SAFe), so sánh cặp (AHP).

## 6. Minh họa: MoSCoW cho đợt triển khai 1–2 của BankAssist (trước khi bật giao dịch tài chính)
| Mức | Yêu cầu | Lý do |
|---|---|---|
| Must | FR-01, FR-02, FR-03, FR-12, FR-13; NFR-03, NFR-04, NFR-06 | Lõi của trợ lý; chuyển giao là lưới an toàn; tuân thủ (BR-04) không thể thiếu |
| Should | FR-04, FR-05, FR-10, FR-14, FR-15 | Giá trị lớn cho BR-01; có kênh tổng đài làm cách tạm thời |
| Could | FR-16 | Tiện, không thiết yếu |
| Won't (lần này) | FR-06, FR-07, FR-08, FR-09, FR-11 | Rủi ro cao, cần hoàn thiện quy tắc rủi ro; dời sang đợt 3 ([kế hoạch triển khai](../../M3-sdlc/C1-cac-giai-doan-sdlc/07-trien-khai.md)) |

**Kano:** khóa thẻ ngay lúc nửa đêm là yêu cầu **hiệu năng** với khách; trích nguồn là **cơ bản** với pháp chế; "nhắc khách khi phát hiện giao dịch đáng ngờ" có thể là **hấp dẫn** (ngoài phạm vi hiện tại).

## 7. Ứng dụng
- Lập kế hoạch phát hành và Sprint.
- Đàm phán phạm vi khi thiếu thời gian.
- Ghi lại "Won't" để quản lý kỳ vọng.

## 8. So sánh
| | MoSCoW | Giá trị – chi phí | Kano |
|---|---|---|---|
| Đầu ra | 4 nhóm | 4 ô | Loại yêu cầu theo cảm nhận khách |
| Dễ dùng | Rất dễ | Dễ | Cần khảo sát |
| Điểm yếu | Mọi thứ thành "Must" | Ước lượng thô | Tốn công |

## 9. Lỗi tư duy phổ biến
- **Mọi thứ đều là Must.** Quy tắc thực hành của DSDM: Must không quá khoảng 60% công sức.
- **Ưu tiên theo người nói to nhất.**
- **Bỏ qua phụ thuộc và rủi ro.**
- **Ưu tiên một lần** rồi không xem lại.

## 10. Tóm tắt
- Ưu tiên = xếp thứ tự theo tiêu chí thống nhất; người có thẩm quyền quyết định.
- Kỹ thuật: MoSCoW, giá trị – chi phí, Kano…
- Cân nhắc phụ thuộc, rủi ro, tuân thủ; xem lại định kỳ.

**Kỹ năng thực hành cần đạt:** xếp một danh sách yêu cầu theo MoSCoW và giải thích lý do bằng BR, rủi ro, phụ thuộc.

## 11. Kiến thức liên quan
- Tiếp theo: [Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md).
- [Incremental](../../M3-sdlc/C2-mo-hinh-phat-trien/03-incremental.md).
- Nguồn: Clegg, D. & Barker, R. (1994). *Case Method Fast-Track: A RAD Approach*; Kano, N. et al. (1984). Attractive quality and must-be quality. *J. Japanese Society for Quality Control*, 14(2); IIBA (2015). *BABOK v3* §5.3.

---
[⬅️ Làm mẫu thử](07-lam-mau-thu.md) · [➡️ Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md)
