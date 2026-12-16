# Từ yêu cầu mơ hồ đến yêu cầu kiểm thử được (From Vague to Testable Requirements)

> **M4 · Chương 2 · Khái niệm 10/10** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md)
> [⬅️ Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md) · [➡️ Chương 3](../C3-dac-ta-yeu-cau/00-tong-quan.md)

## 1. Mục tiêu học tập
- Nhận diện các dạng mơ hồ trong yêu cầu.
- Áp dụng quy trình từng bước để biến phát biểu mơ hồ thành yêu cầu kiểm thử được.
- Dùng kỹ thuật định lượng (Planguage) cho NFR.

## 2. Bối cảnh
Bên liên quan nói bằng ngôn ngữ tự nhiên: "trợ lý phải thông minh", "chuyển tiền phải an toàn", "trả lời nhanh". Đó là điểm xuất phát bình thường, không phải lỗi. Việc của nhà phân tích là **dẫn** những phát biểu đó tới dạng mà đội phát triển xây được và kiểm thử viên kiểm tra được – mà **vẫn giữ đúng ý** bên liên quan.

## 3. Khái niệm cốt lõi
**Yêu cầu kiểm thử được (testable requirement)** là yêu cầu mà từ đó có thể viết **ít nhất một ca kiểm thử** với **điều kiện xác định** và **kết quả đạt/không đạt khách quan**.

**Các dạng mơ hồ:**
| Dạng | Ví dụ |
|---|---|
| Từ chủ quan | nhanh, dễ dùng, thân thiện, hiện đại |
| Lượng từ không rõ | một số, đa số, thường xuyên |
| Kết thúc mở | v.v., bao gồm nhưng không giới hạn |
| Đại từ không rõ | "nó phải được cập nhật" |
| Mơ hồ cú pháp | "khách hàng và nhân viên có quyền xem lịch sử của họ" |
| Thiếu điều kiện | không nói khi nào, trong trường hợp nào |

## 4. Nguyên lý hoạt động
Quy trình 5 bước:
1. **Hỏi "vì sao"** – tìm nhu cầu thật đằng sau từ mơ hồ.
2. **Tách** thành các ý đơn nhất.
3. **Định lượng** – chọn đại lượng đo, đơn vị, ngưỡng, điều kiện đo.
4. **Bổ sung điều kiện và ngoại lệ** – khi nào, với ai, nếu thất bại thì sao.
5. **Viết tiêu chí chấp nhận / ca kiểm thử** – nếu viết được thì yêu cầu đã kiểm thử được.

**Planguage [Mở rộng]** (Gilb, 2005) cho NFR: các trường **Tag** (tên), **Scale** (đại lượng), **Meter** (cách đo), **Must** (ngưỡng tối thiểu), **Plan** (mục tiêu), **Past** (hiện tại).

## 5. Phân loại cách định lượng
| Loại chất lượng | Đại lượng ví dụ |
|---|---|
| Hiệu năng | Phân vị thời gian phản hồi (p95), thông lượng |
| Khả dụng | % thời gian hoạt động/tháng |
| Khả dụng sử dụng | Tỷ lệ hoàn thành nhiệm vụ, thời gian học, số lỗi người dùng |
| Chất lượng AI | Tỷ lệ trả lời đúng trên bộ câu hỏi chuẩn, tỷ lệ trích nguồn đúng |
| Bảo mật | Số lần lộ dữ liệu phát hiện qua kiểm thử/quét = 0 |

## 6. Minh họa: ba phát biểu BankAssist
**a) "Trợ lý phải trả lời thông minh."**
1. Vì sao? → SH-03: khách hỏi một lần là được, không phải gọi tổng đài.
2. Tách → trả lời đúng; có căn cứ; biết từ chối.
3. Định lượng → trên bộ 500 câu hỏi chuẩn do SH-10 duyệt: ≥ 85% câu trả lời được chấm "đúng và đủ"; 100% câu trả lời kèm nguồn (FR-03, NFR-08).
4. Ngoại lệ → câu hỏi ngoài kho tri thức: hệ thống phải từ chối và đề nghị chuyển nhân viên trong ≥ 95% trường hợp thuộc bộ "câu hỏi ngoài phạm vi".
5. Tiêu chí chấp nhận → viết được → kiểm thử được.

**b) "Chuyển tiền phải an toàn."** → tách thành FR-08 (OTP), FR-09 (kiểm tra rủi ro), RULE-01…04, NFR-04 (mã hóa), FR-13 (kiểm toán); mỗi cái có tiêu chí riêng.

**c) "Trả lời nhanh."** – Planguage:
| Trường | Giá trị |
|---|---|
| Tag | NFR-01 Thời gian phản hồi |
| Scale | Giây, từ lúc API Gateway nhận tin nhắn tới lúc gửi xong câu trả lời, với câu hỏi không liên quan giao dịch |
| Meter | Đo p95 trong kiểm thử tải 2.000 phiên đồng thời (NFR-05) và trên giám sát vận hành |
| Must | ≤ 3 giây |
| Plan | ≤ 2 giây |
| Past | Tổng đài: chờ trung bình 9 phút |

## 7. Ứng dụng
- Mỗi lần nhận phát biểu từ bên liên quan.
- Khi viết tiêu chí chấp nhận cho user story.
- Khi rà soát yêu cầu.

## 8. So sánh
| | Mơ hồ | Kiểm thử được |
|---|---|---|
| Ai hiểu | Mỗi người hiểu một kiểu | Mọi người hiểu giống nhau |
| Nghiệm thu | Tranh cãi | Đạt / không đạt |
| Ví dụ | "an toàn" | "100% giao dịch chuyển tiền qua kiểm tra rủi ro trước khi gửi Core Banking" |

## 9. Lỗi tư duy phổ biến
- **Tự bịa con số** mà không hỏi bên liên quan – yêu cầu đo được nhưng sai nhu cầu.
- **Định lượng thứ dễ đo thay vì thứ quan trọng.**
- **Bỏ qua điều kiện đo** – "3 giây" khi nào, đo ở đâu, với tải bao nhiêu?
- **Coi yêu cầu AI không thể định lượng.** Có thể, bằng bộ đánh giá chuẩn.

## 10. Tóm tắt
- Yêu cầu kiểm thử được: có điều kiện xác định và kết quả đạt/không đạt khách quan.
- Quy trình: hỏi vì sao → tách → định lượng → bổ sung điều kiện, ngoại lệ → viết tiêu chí chấp nhận.
- Planguage giúp định lượng NFR; yêu cầu AI định lượng bằng bộ đánh giá.

**Kỹ năng thực hành cần đạt:** biến một phát biểu mơ hồ thành các yêu cầu đơn nhất, có định lượng và tiêu chí chấp nhận.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 3 – Đặc tả yêu cầu](../C3-dac-ta-yeu-cau/00-tong-quan.md).
- [Yêu cầu phi chức năng](../C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md), [Tiêu chí chấp nhận](../C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md).
- Nguồn: Gilb, T. (2005). *Competitive Engineering*. Butterworth-Heinemann; ISO/IEC/IEEE 29148:2018 §5.2.7; Berry, D. M., Kamsties, E. & Krieger, M. M. (2003). *From Contract Drafting to Software Specification: Linguistic Sources of Ambiguity*.

---
[⬅️ Xác nhận và kiểm chứng](09-xac-nhan-kiem-chung.md) · [➡️ Chương 3](../C3-dac-ta-yeu-cau/00-tong-quan.md)
