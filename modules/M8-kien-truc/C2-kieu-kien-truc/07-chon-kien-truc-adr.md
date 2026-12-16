# Chọn kiến trúc và hồ sơ quyết định kiến trúc (Architecture Decision Record – ADR)

> **M8 · Chương 2 · Khái niệm 7/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Kiến trúc là gì](../C1-nen-tang-kien-truc/01-kien-truc-la-gi.md), các kiểu kiến trúc 1–6 của chương này
> [⬅️ MVC](06-mvc.md) · [➡️ Chương 3](../C3-c4-va-trien-khai/00-tong-quan.md)

## 1. Mục tiêu học tập
- Áp dụng quy trình chọn kiến trúc từ thuộc tính chất lượng, qua phương án, tới quyết định.
- Viết ADR theo mẫu Nygard.
- Dùng kịch bản thuộc tính chất lượng (quality attribute scenario) để làm rõ NFR mơ hồ.

## 2. Bối cảnh
Các khái niệm trước giới thiệu từng kiểu kiến trúc và đánh đổi. Câu hỏi còn lại: **làm sao chọn**, và **làm sao để sáu tháng sau người khác hiểu vì sao đã chọn**. Không ghi lại lý do, đội mới sẽ hoặc sợ không dám đổi, hoặc đổi mà không biết phá vỡ điều gì.

## 3. Khái niệm cốt lõi
**Kịch bản thuộc tính chất lượng (Bass et al.):** sáu phần – nguồn kích thích, kích thích, môi trường, phần chịu tác động, phản hồi, **thước đo phản hồi**. Ví dụ: *"Khi 2.000 phiên đồng thời (môi trường: cao điểm), khách gửi câu hỏi chính sách (kích thích), hệ thống trả lời có trích nguồn (phản hồi) trong ≤ 3 giây cho 95% yêu cầu (thước đo)"* – chính là NFR-01 viết chặt.

**ADR (Nygard, 2011):** tài liệu ngắn ghi **một** quyết định kiến trúc. Mẫu:
| Mục | Nội dung |
|---|---|
| Tiêu đề | ADR-nn: tên quyết định |
| Trạng thái | Đề xuất / Chấp nhận / Thay thế bởi ADR-mm / Hủy |
| Bối cảnh | Lực tác động: yêu cầu, ràng buộc, NFR |
| Quyết định | "Chúng tôi sẽ…" |
| Hệ quả | Tốt, xấu, rủi ro, việc cần làm tiếp |
| (Phương án đã xét) | Phương án khác và lý do loại |

## 4. Nguyên lý hoạt động – quy trình chọn
1. Xác định **thuộc tính chất lượng ưu tiên** (từ NFR, ràng buộc, BR) và viết thành kịch bản đo được.
2. Liệt kê **phương án** (kiểu kiến trúc, công nghệ).
3. Đánh giá phương án theo từng thuộc tính (ma trận có trọng số, hoặc phương pháp ATAM – Architecture Tradeoff Analysis Method [Mở rộng]).
4. Quyết định, ghi **ADR**, gồm cả đánh đổi chấp nhận.
5. Kiểm chứng sớm bằng thử nghiệm nhỏ (spike, prototype) với rủi ro lớn nhất.
6. ADR **không sửa** sau khi chấp nhận; đổi ý thì viết ADR mới "thay thế" ADR cũ.

## 5. Phân loại quyết định thường cần ADR
| Nhóm | Ví dụ BankAssist |
|---|---|
| Kiểu/cấu trúc | ADR-01 modular monolith + Transaction Service |
| Giao tiếp | ADR-02 sự kiện qua broker |
| Công nghệ/phương pháp | ADR-03 RAG thay fine-tune |
| Bảo mật/tuân thủ | ADR-04 che dữ liệu trước LLM |

## 6. Minh họa: ma trận đánh giá và ADR-01 đầy đủ
**Ma trận có trọng số** (điểm 1–5, trọng số theo ưu tiên của bên liên quan):
| Thuộc tính (trọng số) | Monolith | Modular monolith + tách giao dịch | Microservices toàn phần |
|---|---|---|---|
| Bảo mật/cô lập giao dịch (5) | 2 | 5 | 5 |
| Ra mắt trong 6 tháng – CON-04 (4) | 5 | 4 | 2 |
| Đơn giản vận hành (3) | 5 | 4 | 2 |
| Mở rộng NFR-05 (3) | 3 | 4 | 5 |
| Khả năng tách sau (2) | 2 | 4 | 5 |
| **Tổng có trọng số** (tối đa 85) | **58** | **73** | **64** |

```mermaid
quadrantChart
    title Phương án kiến trúc: tốc độ ra mắt và cô lập bảo mật
    x-axis "Ra mắt chậm" --> "Ra mắt nhanh"
    y-axis "Cô lập thấp" --> "Cô lập cao"
    quadrant-1 "Phù hợp nhất"
    quadrant-2 "An toàn nhưng chậm"
    quadrant-3 "Tránh"
    quadrant-4 "Nhanh nhưng rủi ro"
    "Monolith": [0.85, 0.25]
    "Modular monolith + tách giao dịch": [0.7, 0.85]
    "Microservices toàn phần": [0.25, 0.9]
```
**Cách đọc:** trục ngang là tốc độ ra mắt, trục dọc là mức cô lập bảo mật của phần giao dịch – hai thuộc tính có trọng số cao nhất. Phương án lai nằm ở góc phải trên. Biểu đồ chỉ minh họa hai chiều; ma trận phía trên mới là căn cứ đầy đủ.

> **ADR-01: Assistant Backend là modular monolith; tách riêng Transaction Service**
> **Trạng thái:** Chấp nhận.
> **Bối cảnh:** đội 8 người, phải ra mắt trong 6 tháng (CON-04). Giao dịch tài chính phải cô lập về mạng và quyền truy cập (BR-03, BR-04, yêu cầu của SH-08). Chỉ một thành phần được gọi Core Banking (CON-01).
> **Quyết định:** chúng tôi xây Assistant Backend dạng modular monolith gồm module Conversation, Language Understanding, Knowledge, Handoff; xây Transaction Service là dịch vụ riêng trong vùng bảo mật cao.
> **Phương án đã xét:** monolith (loại: không cô lập giao dịch); microservices toàn phần (loại: chi phí vận hành vượt năng lực đội, rủi ro trễ hạn).
> **Hệ quả:** (+) cô lập giao dịch; ra mắt kịp. (−) một lời gọi mạng thêm cho mỗi giao dịch; cần idempotency và timeout. (Việc tiếp) áp dụng kiểm tra phụ thuộc module tự động để giữ ranh giới; xem lại khi số đội > 3.

*Đội 8 người là giả định minh họa, sổ đăng ký chỉ ghi "đội nhỏ".*

## 7. Ứng dụng
- Mọi quyết định đạt tiêu chí "kiến trúc" ở [khái niệm 2 chương 1](../C1-nen-tang-kien-truc/02-kien-truc-va-thiet-ke.md).
- Lưu ADR cùng mã nguồn (thư mục `docs/adr/`) để đi kèm lịch sử thay đổi.
- Giới thiệu hệ thống cho thành viên mới.

## 8. So sánh
| | ADR | Tài liệu thiết kế lớn | Biên bản họp |
|---|---|---|---|
| Kích thước | 1–2 trang | Hàng chục trang | Tùy |
| Một quyết định | Có | Nhiều | Lẫn lộn |
| Lý do và phương án loại | Bắt buộc | Thường thiếu | Thường thiếu |
| Dễ cập nhật | Viết mới, không sửa | Khó | — |

## 9. Lỗi tư duy phổ biến
- **Ghi quyết định mà không ghi bối cảnh và phương án loại** – mất phần giá trị nhất.
- **Sửa ADR cũ** thay vì viết ADR thay thế → mất lịch sử.
- **Ma trận điểm giả khách quan** – trọng số phải thỏa thuận với bên liên quan và ghi rõ.
- **NFR không đo được** ("nhanh") → không đánh giá được phương án.

## 10. Tóm tắt
- Chọn kiến trúc: thuộc tính chất lượng → kịch bản đo được → phương án → đánh giá → quyết định → kiểm chứng.
- ADR ghi bối cảnh, quyết định, phương án đã xét, hệ quả; không sửa, chỉ thay thế.

**Kỹ năng thực hành cần đạt:** viết một ADR đầy đủ năm mục cho một quyết định kiến trúc, kèm ma trận đánh giá có trọng số.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 3 – C4 và kiến trúc triển khai](../C3-c4-va-trien-khai/00-tong-quan.md).
- [Ưu tiên hóa yêu cầu](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/08-uu-tien-hoa.md).
- Nguồn: Nygard, M. (2011). *Documenting Architecture Decisions* (cognitect.com); Bass, Clements & Kazman (2021) ch. 3, 21 (ATAM); Richards & Ford (2020) ch. 19.

---
[⬅️ MVC](06-mvc.md) · [➡️ Chương 3](../C3-c4-va-trien-khai/00-tong-quan.md)
