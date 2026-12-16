# Phương pháp giải quyết vấn đề (Problem-solving Methodology)

> **M2 · Chương 1 · Khái niệm 1/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân tích và thiết kế](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/02-phan-tich-va-thiet-ke.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Top-down và bottom-up](02-top-down-bottom-up.md)

## 1. Mục tiêu học tập
- Mô tả các bước của một quy trình giải quyết vấn đề có hệ thống.
- Phân biệt vấn đề, triệu chứng và nguyên nhân gốc rễ.
- Viết một tuyên bố vấn đề (problem statement) rõ ràng.
- Áp dụng kỹ thuật "5 Whys" và sơ đồ xương cá ở mức cơ bản.

## 2. Bối cảnh
Mọi dự án hệ thống thông tin bắt đầu từ một vấn đề hoặc cơ hội. Nhưng cái người ta mang đến cho nhà phân tích thường là **triệu chứng** ("tổng đài quá tải") hoặc **giải pháp đã chọn sẵn** ("làm chatbot đi"). Nếu giải quyết triệu chứng, vấn đề quay lại dưới hình thức khác. Herbert Simon (1960) mô tả quá trình ra quyết định gồm ba pha **Tìm hiểu (Intelligence) – Thiết kế (Design) – Lựa chọn (Choice)**; các giáo trình SA&D hiện đại đều xây dựng trên khung này.

## 3. Khái niệm cốt lõi
**Phương pháp giải quyết vấn đề (Problem-solving methodology)** là một trình tự bước có hệ thống để đi từ một tình huống không mong muốn đến một giải pháp được chọn và kiểm chứng.

Ba khái niệm cần tách bạch:
| Khái niệm | Ý nghĩa | Ví dụ BankAssist |
|---|---|---|
| **Triệu chứng (Symptom)** | Điều quan sát được | Thời gian chờ tổng đài 9 phút |
| **Vấn đề (Problem)** | Khoảng cách giữa hiện trạng và trạng thái mong muốn | Năng lực phục vụ không theo kịp nhu cầu cho các yêu cầu lặp lại |
| **Nguyên nhân gốc rễ (Root cause)** | Lý do sâu nhất, nếu loại bỏ thì vấn đề không còn | 70% cuộc gọi là yêu cầu lặp lại mà khách không có kênh tự phục vụ thuận tiện |

**Mô hình tư duy – khoảng cách (gap):** vấn đề = **trạng thái mong muốn – trạng thái hiện tại**. Nếu không mô tả được cả hai đầu, bạn chưa có vấn đề, mới có một cảm giác.

## 4. Nguyên lý hoạt động
Quy trình sáu bước (tổng hợp từ Simon, Dennis/Wixom/Roth và Kendall & Kendall):
```mermaid
flowchart LR
    S1["1. Nhận diện<br/>vấn đề"] --> S2["2. Tìm hiểu<br/>nguyên nhân"]
    S2 --> S3["3. Xác định<br/>yêu cầu"]
    S3 --> S4["4. Đưa ra các<br/>phương án"]
    S4 --> S5["5. Đánh giá<br/>và chọn"]
    S5 --> S6["6. Hiện thực<br/>và đánh giá"]
    S6 -.->|"kết quả chưa đạt"| S1
```
**Cách đọc:** các bước đi từ trái sang phải; mũi tên nét đứt cho thấy đây là chu trình. Bước 1–3 thuộc **phân tích** (không gian vấn đề), bước 4–5 thuộc **thiết kế** (không gian giải pháp), bước 6 là hiện thực và vòng phản hồi.

**Công cụ tìm nguyên nhân gốc rễ:**
- **5 Whys (5 lần hỏi "Tại sao?")** – kỹ thuật của Toyota: hỏi "tại sao" liên tiếp cho đến khi chạm nguyên nhân có thể hành động được.
- **Sơ đồ xương cá (Ishikawa / Fishbone diagram):** liệt kê nguyên nhân theo nhóm (con người, quy trình, công nghệ, chính sách…).

**Tuyên bố vấn đề (Problem statement)** – mẫu thường dùng:
> "Vấn đề **[mô tả]** ảnh hưởng tới **[ai]**, gây ra **[tác động]**. Một giải pháp thành công sẽ **[kết quả đo được]**."

## 5. Phân loại
| Loại tình huống | Đặc điểm | Ví dụ |
|---|---|---|
| **Vấn đề (Problem)** | Có điều đang sai, cần sửa | Tổng đài quá tải |
| **Cơ hội (Opportunity)** | Không có gì sai, nhưng có thể tốt hơn | Dùng AI để phục vụ 24/7 |
| **Chỉ thị (Directive)** | Yêu cầu bắt buộc từ bên ngoài | Quy định mới về xác thực giao dịch |

Theo độ phức tạp: **vấn đề được cấu trúc tốt (well-structured)** – có đáp án rõ, quy trình biết trước; **vấn đề cấu trúc kém (ill-structured / wicked)** – mục tiêu mơ hồ, các bên mâu thuẫn, không có đáp án đúng duy nhất. Dự án như BankAssist thuộc loại thứ hai, nên cần nhiều phân tích bên liên quan.

## 6. Minh họa: 5 Whys cho BankAssist
1. Vì sao khách phàn nàn? → Phải chờ tổng đài 9 phút.
2. Vì sao phải chờ lâu? → Tổng đài nhận 40.000 cuộc/ngày, vượt năng lực.
3. Vì sao nhiều cuộc gọi như vậy? → 70% là hỏi số dư, giao dịch, khóa thẻ, lãi suất.
4. Vì sao khách gọi thay vì tự làm trên app? → Chức năng trên app khó tìm; câu hỏi chính sách thì app không trả lời được.
5. Vì sao? → App được thiết kế theo menu chức năng, không theo cách khách diễn đạt nhu cầu.

**Tuyên bố vấn đề:** "Các yêu cầu lặp lại (khoảng 28.000 cuộc/ngày) đang được xử lý qua tổng đài vì khách không có kênh tự phục vụ hiểu ngôn ngữ tự nhiên, gây thời gian chờ 9 phút và giảm hài lòng. Một giải pháp thành công sẽ giảm 40% số cuộc gọi nhóm này trong 12 tháng mà không tăng tổn thất gian lận."

Để ý: tuyên bố vấn đề **không** nói "làm chatbot". Chatbot là một phương án ở bước 4; các phương án khác có thể là thiết kế lại app, mở rộng tổng đài, hay kết hợp.

## 7. Ứng dụng
- **Buổi làm việc đầu tiên với nhà tài trợ dự án:** chuyển "yêu cầu giải pháp" thành tuyên bố vấn đề.
- **Khi có tranh luận về giải pháp:** quay lại tuyên bố vấn đề để đánh giá phương án nào giải quyết tốt nhất.
- **Khi lập yêu cầu nghiệp vụ:** phần "kết quả đo được" trở thành [yêu cầu nghiệp vụ](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md).

## 8. So sánh
| | Giải quyết triệu chứng | Giải quyết nguyên nhân gốc rễ |
|---|---|---|
| Ví dụ | Thuê thêm 100 nhân viên tổng đài | Cho khách kênh tự phục vụ |
| Hiệu quả ngắn hạn | Nhanh | Chậm hơn |
| Hiệu quả dài hạn | Vấn đề quay lại khi nhu cầu tăng | Bền vững |

## 9. Lỗi tư duy phổ biến
- **Bắt đầu bằng giải pháp:** "chúng ta cần AI" trước khi biết vấn đề là gì.
- **Nhầm triệu chứng với vấn đề**, dừng ở câu "tại sao" đầu tiên.
- **Tuyên bố vấn đề không đo được**, nên không bao giờ biết đã giải quyết xong chưa.
- **Chỉ đưa ra một phương án**, bỏ qua bước so sánh phương án.

## 10. Tóm tắt
- Vấn đề = **khoảng cách** giữa hiện trạng và mong muốn; tách khỏi triệu chứng và nguyên nhân.
- Sáu bước: nhận diện → tìm nguyên nhân → yêu cầu → phương án → đánh giá/chọn → hiện thực/đánh giá.
- 5 Whys và xương cá giúp tìm nguyên nhân gốc rễ.
- Tuyên bố vấn đề tốt có **ai bị ảnh hưởng, tác động, kết quả đo được**, không chứa giải pháp.

**Kỹ năng thực hành cần đạt:** viết tuyên bố vấn đề theo mẫu cho một tình huống thực tế, không chứa giải pháp.

## 11. Kiến thức liên quan
- Tiếp theo: [Top-down và bottom-up](02-top-down-bottom-up.md).
- [Lập kế hoạch và nghiên cứu khả thi](../../M3-sdlc/C1-cac-giai-doan-sdlc/02-lap-ke-hoach-kha-thi.md) – đánh giá phương án.
- [Yêu cầu nghiệp vụ](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md).
- Nguồn: Simon (1960); Dennis, Wixom & Roth (2018) ch. 1–2; Kendall & Kendall (2019).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Top-down và bottom-up](02-top-down-bottom-up.md)
