# Yêu cầu bên liên quan / người dùng (Stakeholder / User Requirement)

> **M4 · Chương 1 · Khái niệm 3/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md)
> [⬅️ Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md) · [➡️ Yêu cầu chức năng](04-yeu-cau-chuc-nang.md)

## 1. Mục tiêu học tập
- Định nghĩa yêu cầu bên liên quan và yêu cầu người dùng.
- Viết yêu cầu theo ngôn ngữ và góc nhìn của bên liên quan.
- Hiểu bước chuyển từ yêu cầu bên liên quan sang yêu cầu hệ thống.

## 2. Bối cảnh
Giữa "mục tiêu tổ chức" (BR) và "hệ thống phải làm gì" (FR) có một tầng thường bị bỏ qua: **từng nhóm người cần gì để làm việc của họ**. Bỏ tầng này, đội phát triển dễ viết FR theo suy nghĩ kỹ thuật thay vì nhu cầu thật.

## 3. Khái niệm cốt lõi
**Yêu cầu bên liên quan (Stakeholder requirement)** là phát biểu về **nhu cầu của một bên liên quan hoặc nhóm bên liên quan**, mô tả điều họ cần làm được hoặc điều kiện họ cần, **bằng ngôn ngữ của họ**, chưa nói hệ thống thực hiện thế nào.

**Yêu cầu người dùng (User requirement)** là trường hợp con: nhu cầu của **người trực tiếp dùng** hệ thống. Nhiều tài liệu (Wiegers & Beatty) dùng "user requirement" cho cả tầng này.

## 4. Nguyên lý hoạt động
- Thu thập qua [kỹ thuật thu thập](../C2-thu-thap-va-quan-ly-yeu-cau/01-tong-quan-thu-thap.md) với từng nhóm bên liên quan ([phân tích bên liên quan](07-phan-tich-ben-lien-quan.md)).
- Diễn đạt dạng: *"[Bên liên quan] cần [làm được gì] để [mục đích]"* – gần với user story.
- **Chuyển hóa:** mỗi yêu cầu bên liên quan được phân tích thành một hoặc nhiều FR, NFR. Các yêu cầu bên liên quan có thể **mâu thuẫn** – cần đàm phán.

## 5. Phân loại theo nhóm bên liên quan BankAssist
| Nhóm | Yêu cầu bên liên quan (ví dụ) |
|---|---|
| Khách hàng (SH-01) | Cần khóa thẻ ngay khi mất, kể cả lúc nửa đêm |
| Nhân viên CSKH (SH-02) | Khi nhận chuyển giao, cần biết khách đã hỏi gì để không phải hỏi lại |
| Đội nội dung tri thức (SH-10) | Cần cập nhật biểu phí mới trong ngày mà không cần đội kỹ thuật |
| Quản trị rủi ro (SH-05) | Cần mọi giao dịch qua trợ lý được kiểm tra gian lận như kênh app |
| Pháp chế và Tuân thủ (SH-07) | Cần đảm bảo dữ liệu khách không rời khỏi ngân hàng khi không cần thiết; cần truy được ai đã làm gì, lúc nào |
| An toàn thông tin (SH-08) | Cần dữ liệu được mã hóa và truy cập được kiểm soát |

## 6. Minh họa: từ yêu cầu bên liên quan đến FR/NFR
| Yêu cầu bên liên quan | → Yêu cầu hệ thống |
|---|---|
| CSKH: "không phải hỏi lại khách" | FR-12 chuyển hội thoại sang nhân viên **kèm bản tóm tắt**; FR-01 duy trì ngữ cảnh phiên để có lịch sử |
| Pháp chế: "dữ liệu khách không rời ngân hàng" | NFR-03 che dữ liệu trước khi gửi LLM; CON-03 lưu trên hạ tầng tại Việt Nam |
| Pháp chế: "truy được ai làm gì" | FR-13 ghi nhật ký kiểm toán; NFR-06 không sửa được |
| Khách: "khóa thẻ ngay, kể cả nửa đêm" | FR-10; NFR-02 khả dụng ≥ 99,9%; RULE-05 khóa không cần OTP |

**Mâu thuẫn và đàm phán:** Khách muốn chuyển tiền nhanh, ít bước; Rủi ro muốn thêm bước xác nhận. Kết quả đàm phán là RULE-02: chỉ thêm bước khi rủi ro trung bình, số tiền lớn, hoặc người nhận mới.

## 7. Ứng dụng
- Giúp **bên liên quan nhận ra yêu cầu của chính họ** khi xác nhận.
- Là cơ sở viết **user story** và **use case**.
- Phát hiện **mâu thuẫn** sớm.

## 8. So sánh
| | Yêu cầu bên liên quan | Yêu cầu chức năng |
|---|---|---|
| Ngôn ngữ | Của người dùng, nghiệp vụ | Chính xác, kỹ thuật vừa đủ |
| Chủ ngữ | "Nhân viên CSKH cần…" | "Hệ thống phải…" |
| Người đọc chính | Bên liên quan | Đội phát triển, kiểm thử |

## 9. Lỗi tư duy phổ biến
- **Bỏ qua tầng này**, nhảy thẳng từ BR sang FR.
- **Chỉ hỏi người dùng trực tiếp**, quên pháp chế, kiểm toán, rủi ro – những nhóm có quyền phủ quyết.
- **Coi lời bên liên quan là yêu cầu cuối cùng** mà không phân tích.

## 10. Tóm tắt
- Yêu cầu bên liên quan = nhu cầu của từng nhóm, bằng ngôn ngữ của họ.
- Là cầu nối giữa BR và FR/NFR; một yêu cầu bên liên quan có thể sinh nhiều FR, NFR.
- Mâu thuẫn giữa các nhóm cần được đàm phán thành quy tắc rõ.

**Kỹ năng thực hành cần đạt:** viết yêu cầu cho từng nhóm bên liên quan và chuyển hóa mỗi yêu cầu thành FR/NFR.

## 11. Kiến thức liên quan
- Tiếp theo: [Yêu cầu chức năng](04-yeu-cau-chuc-nang.md).
- [Phân tích bên liên quan](07-phan-tich-ben-lien-quan.md), [User story](../C3-dac-ta-yeu-cau/02-user-story.md).
- Nguồn: IIBA (2015). *BABOK v3*; ISO/IEC/IEEE 29148:2018 §6.3.

---
[⬅️ Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md) · [➡️ Yêu cầu chức năng](04-yeu-cau-chuc-nang.md)
