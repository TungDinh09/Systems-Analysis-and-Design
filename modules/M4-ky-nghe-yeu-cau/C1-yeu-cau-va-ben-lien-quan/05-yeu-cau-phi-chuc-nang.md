# Yêu cầu phi chức năng (Non-functional Requirement, NFR)

> **M4 · Chương 1 · Khái niệm 5/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu chức năng](04-yeu-cau-chuc-nang.md)
> [⬅️ Yêu cầu chức năng](04-yeu-cau-chuc-nang.md) · [➡️ Ràng buộc và giả định](06-rang-buoc-gia-dinh.md)

## 1. Mục tiêu học tập
- Định nghĩa NFR và giải thích vì sao NFR quyết định kiến trúc.
- Nêu các nhóm thuộc tính chất lượng theo ISO/IEC 25010.
- Viết NFR đo được (có chỉ số, ngưỡng, điều kiện).

## 2. Bối cảnh
Hai hệ thống có cùng danh sách chức năng có thể khác nhau hoàn toàn về giá trị: một cái phản hồi trong 1 giây, an toàn, chạy 24/7; cái kia chậm, hay sập, rò rỉ dữ liệu. Khác biệt nằm ở NFR. Với ngân hàng, NFR về bảo mật và khả dụng thường **quan trọng hơn** nhiều chức năng.

## 3. Khái niệm cốt lõi
**Yêu cầu phi chức năng** mô tả **thuộc tính chất lượng** của hệ thống – hệ thống phải thực hiện chức năng **tốt đến mức nào** (nhanh, an toàn, sẵn sàng, dễ dùng, dễ bảo trì…) – thay vì **làm gì**.

Còn gọi là **thuộc tính chất lượng (quality attribute)** hay "-ilities" (usability, reliability, scalability…).

## 4. Nguyên lý hoạt động
- **NFR là động lực chính của kiến trúc:** nhiều kiến trúc khác nhau đều đáp ứng được FR; chính NFR loại bỏ phần lớn lựa chọn (Bass, Clements & Kazman).
- **NFR thường xuyên cắt ngang (cross-cutting):** áp dụng cho nhiều chức năng.
- **NFR có đánh đổi (trade-off):** bảo mật cao hơn có thể chậm hơn; khả dụng cao hơn tốn kém hơn.
- **NFR phải đo được:** dùng **kịch bản thuộc tính chất lượng (quality attribute scenario)** [Mở rộng]: *nguồn kích thích – kích thích – môi trường – thành phần – phản ứng – số đo phản ứng*.

## 5. Phân loại: mô hình chất lượng ISO/IEC 25010
| Đặc tính | Ý nghĩa | BankAssist |
|---|---|---|
| Phù hợp chức năng (Functional suitability) | Đúng, đủ chức năng | (thể hiện qua FR) |
| **Hiệu năng (Performance efficiency)** | Thời gian phản hồi, thông lượng, tài nguyên | NFR-01 ≤ 3 giây cho 95% câu trả lời không liên quan giao dịch; NFR-05 2.000 phiên đồng thời |
| Tương thích (Compatibility) | Cùng tồn tại, tương tác với hệ thống khác | Dùng API có sẵn của Core Banking (CON-01) |
| **Khả dụng sử dụng (Usability / Interaction capability)** | Dễ học, dễ dùng | NFR-07 hiểu tiếng Việt có dấu, không dấu, viết tắt |
| **Tin cậy (Reliability)** | Sẵn sàng, chịu lỗi, phục hồi | NFR-02 khả dụng ≥ 99,9%/tháng |
| **Bảo mật (Security)** | Bí mật, toàn vẹn, truy vết, xác thực | NFR-03 che dữ liệu trước LLM; NFR-04 mã hóa; NFR-06 nhật ký không sửa được; NFR-08 truy vết nguồn câu trả lời |
| Bảo trì (Maintainability) | Module, sửa đổi, kiểm thử được | Quy tắc rủi ro cấu hình được |
| Di chuyển (Portability / Flexibility) | Cài đặt, thích ứng môi trường | Mở rộng gấp 3 lần (NFR-05) |
| An toàn (Safety) [bổ sung trong bản 2023] | Tránh gây hại | Từ chối giao dịch rủi ro cao (RULE-01) |

**Lưu ý:** NFR-07 trong case study được đặt tên "Khả dụng ngôn ngữ" nhưng về bản chất thuộc nhóm **khả dụng sử dụng (usability)**, không phải "khả dụng" theo nghĩa sẵn sàng (availability – NFR-02). Đây là ví dụ cho thấy cần định nghĩa rõ thuật ngữ.

Một cách phân loại khác (Sommerville): yêu cầu **sản phẩm**, **tổ chức** (quy trình, chuẩn), **bên ngoài** (pháp lý, đạo đức).

## 6. Minh họa: từ mơ hồ đến đo được
| Mơ hồ | Đo được |
|---|---|
| "Hệ thống phải nhanh" | NFR-01: 95% câu trả lời không liên quan giao dịch được trả trong ≤ 3 giây, đo tại API Gateway, khi tải 2.000 phiên đồng thời |
| "Hệ thống phải luôn chạy" | NFR-02: khả dụng ≥ 99,9% mỗi tháng (≈ 43 phút ngừng tối đa), không tính bảo trì có kế hoạch |
| "Phải bảo mật" | NFR-03: số tài khoản, số thẻ, số dư phải được che trước khi gửi tới LLM; kiểm chứng bằng quét nhật ký đầu ra proxy: 0 trường hợp lộ |

**NFR dẫn tới kiến trúc:** NFR-03 → ADR-04 (lớp che dữ liệu bắt buộc); NFR-01 → ADR-02 (ghi kiểm toán bất đồng bộ); NFR-08 → ADR-03 (RAG để trích nguồn).

## 7. Ứng dụng
- **Thiết kế kiến trúc** và chọn công nghệ.
- **Kiểm thử phi chức năng:** tải, bảo mật, khả dụng.
- **Thỏa thuận mức dịch vụ (Service Level Agreement, SLA)** với người dùng và nhà cung cấp (ví dụ ASM-03 – LLM cam kết 99,5%).

## 8. So sánh
| | FR | NFR |
|---|---|---|
| Hỏi | Làm gì | Tốt đến đâu |
| Phạm vi | Thường một chức năng | Thường cắt ngang nhiều chức năng |
| Ảnh hưởng chính | Thiết kế chi tiết | Kiến trúc |
| Lỗi thường gặp | Thiếu ngoại lệ | Không đo được hoặc bị bỏ quên |

**Mâu thuẫn tiềm ẩn trong case study:** NFR-02 yêu cầu 99,9% nhưng ASM-03 chỉ có LLM 99,5% → khi LLM lỗi, hệ thống vẫn phải đáp ứng (ví dụ: chức năng khóa thẻ đi theo luồng không cần LLM, hoặc chuyển giao). Phát hiện mâu thuẫn kiểu này là việc của nhà phân tích.

## 9. Lỗi tư duy phổ biến
- **NFR mơ hồ** ("nhanh", "an toàn", "thân thiện").
- **Để NFR tới cuối** – khi kiến trúc đã khóa, sửa rất đắt.
- **Yêu cầu mọi thứ ở mức cao nhất** – bỏ qua đánh đổi chi phí.
- **Coi NFR là việc của đội hạ tầng.**

## 10. Tóm tắt
- NFR mô tả **chất lượng**: hiệu năng, tin cậy, bảo mật, khả dụng sử dụng, bảo trì…
- NFR là động lực chính của kiến trúc, có đánh đổi, phải đo được.
- ISO/IEC 25010 cung cấp bộ đặc tính chuẩn để rà soát không sót.

**Kỹ năng thực hành cần đạt:** viết lại NFR mơ hồ thành NFR có chỉ số, ngưỡng và điều kiện đo; phát hiện mâu thuẫn giữa NFR và giả định.

## 11. Kiến thức liên quan
- Tiếp theo: [Ràng buộc và giả định](06-rang-buoc-gia-dinh.md).
- [Kiến trúc là gì](../../M8-kien-truc/C1-nen-tang-kien-truc/01-kien-truc-la-gi.md), [Chọn kiến trúc và ADR](../../M8-kien-truc/C2-kieu-kien-truc/07-chon-kien-truc-adr.md).
- Nguồn: ISO/IEC 25010:2023; Bass, L., Clements, P. & Kazman, R. (2021). *Software Architecture in Practice* (4th ed.); Sommerville (2015) ch. 4.

---
[⬅️ Yêu cầu chức năng](04-yeu-cau-chuc-nang.md) · [➡️ Ràng buộc và giả định](06-rang-buoc-gia-dinh.md)
