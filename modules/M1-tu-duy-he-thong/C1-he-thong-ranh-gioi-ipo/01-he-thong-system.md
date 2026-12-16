# Hệ thống (System)

> **M1 · Chương 1 · Khái niệm 1/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: không
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Hệ thống con](02-he-thong-con-subsystem.md)

## 1. Mục tiêu học tập
Sau khi đọc xong, bạn có thể:
- Định nghĩa hệ thống và nêu ba yếu tố cấu thành: phần tử, liên kết, mục đích.
- Phân biệt một hệ thống với một tập hợp rời rạc.
- Giải thích vì sao mục đích quyết định hành vi của hệ thống.
- Viết câu mô tả hệ thống một dòng cho một dự án thực tế.

## 2. Bối cảnh
Mọi dự án phần mềm đều bắt đầu từ một thực tế rối rắm: nhiều người, nhiều quy trình, nhiều phần mềm cũ, nhiều mong muốn mâu thuẫn. Nếu không có một khung tư duy, người phân tích sẽ chỉ liệt kê tính năng và bỏ sót mối quan hệ giữa chúng.

Khái niệm "hệ thống" đến từ **lý thuyết hệ thống tổng quát (General System Theory)** của Ludwig von Bertalanffy (thập niên 1950–1960). Ông nhận thấy sinh học, kinh tế, kỹ thuật đều có chung một cấu trúc: các phần liên kết với nhau tạo ra hành vi mà từng phần riêng lẻ không có. SA&D thừa hưởng ý tưởng này: **trước khi xây, phải nhìn ra hệ thống**.

## 3. Khái niệm cốt lõi
**Hệ thống (System)** là một tập hợp các **phần tử (element)** có **liên kết (interconnection)** với nhau, được tổ chức để cùng đạt một **mục đích (purpose)** hoặc thực hiện một **chức năng (function)**.

Donella Meadows (*Thinking in Systems*, 2008) tóm lại một hệ thống có ba yếu tố:

| Yếu tố | Ý nghĩa | Mức dễ thấy |
|---|---|---|
| **Phần tử** | Những thứ cấu thành hệ thống: người, phần mềm, dữ liệu, thiết bị, quy tắc | Dễ thấy nhất |
| **Liên kết** | Các mối quan hệ và luồng giữa phần tử: thông tin, vật chất, tiền, quyền hạn | Khó thấy hơn |
| **Mục đích/chức năng** | Cái mà toàn bộ hệ thống tạo ra hoặc duy trì | Khó thấy nhất, nhưng quyết định hành vi |

**Hình ảnh trực giác:** một **đống** gạch không phải hệ thống. Một **ngôi nhà** là hệ thống: gạch được sắp theo một cấu trúc để che mưa nắng. Cùng các phần tử, chỉ khác liên kết và mục đích, là đã thành hai thứ khác hẳn.

**Mô hình tư duy "ba lớp phủ":** khi nhìn bất kỳ thứ gì, hãy hình dung ba lớp chồng lên nhau:
- Lớp 1 là **các chấm**: phần tử.
- Lớp 2 là **các đường nối**: liên kết.
- Lớp 3 là **một mũi tên lớn chỉ ra ngoài**: "tất cả những thứ này tồn tại để làm gì?"

Người mới thường chỉ thấy lớp 1. Nhà phân tích giỏi nhìn lớp 2 và lớp 3 trước.

## 4. Nguyên lý hoạt động
Ba nguyên lý giải thích cách một hệ thống vận hành:

1. **Tính trồi (Emergence)** [Mở rộng]: tổng thể có những tính chất mà không phần tử nào có riêng. Không viên gạch nào "che mưa" được; không dòng code nào "giảm tải tổng đài" được. Tính chất của hệ thống **xuất hiện từ liên kết**, nên nếu chỉ phân tích từng phần riêng lẻ sẽ không thấy nó.

2. **Mục đích chi phối hành vi:** cùng một tập phần tử, đổi mục đích thì hệ thống hành xử khác. Đây là lý do SA&D luôn bắt đầu bằng câu hỏi "hệ thống này để làm gì?" trước câu hỏi "hệ thống này gồm gì?".

3. **Thay đổi một phần có thể ảnh hưởng tổng thể:** vì phần tử liên kết với nhau, sửa một chỗ có thể gây hiệu ứng ở chỗ khác. Đây là cơ sở cho các khái niệm về độ phụ thuộc (coupling) ở M2.

Ta có thể viết gọn:
```
Hệ thống = { Phần tử } + { Liên kết giữa các phần tử } + Mục đích
           (được bao quanh bởi Ranh giới, đặt trong Môi trường)
```
Ranh giới và môi trường có chương riêng: [Môi trường](04-moi-truong-environment.md), [Ranh giới](05-ranh-gioi-boundary.md).

## 5. Phân loại
Có nhiều cách phân loại hệ thống. Các cách dưới đây hay gặp trong SA&D:

| Tiêu chí | Loại | Ví dụ |
|---|---|---|
| Nguồn gốc | Tự nhiên / Nhân tạo | Hệ sinh thái / Hệ thống ngân hàng |
| Bản chất | Vật lý / Trừu tượng | Mạng máy chủ / Bộ quy tắc tính lãi |
| Trao đổi với bên ngoài | Mở / Đóng (tương đối) | Xem [Hệ thống mở và đóng](../C2-hanh-vi-he-thong/03-he-thong-mo-dong-open-closed.md) |
| Thành phần chính | Kỹ thuật thuần / Xã hội – kỹ thuật (sociotechnical) | Bộ điều khiển động cơ / Hệ thống CSKH gồm người + phần mềm + quy trình |

**Hệ thống thông tin (Information System)** – đối tượng chính của SA&D – là hệ thống xã hội – kỹ thuật gồm năm loại phần tử: **con người, quy trình, dữ liệu, phần mềm, phần cứng**, phối hợp để thu thập, xử lý, lưu trữ và cung cấp thông tin.

## 6. Minh họa: BankAssist
Xem toàn bộ case study tại [case-study/bankassist.md](../../../case-study/bankassist.md).

| Yếu tố | Trong BankAssist |
|---|---|
| Phần tử | Khung chat, bộ hiểu ý định, kho tài liệu chính sách, bộ xử lý giao dịch, nhật ký kiểm toán, các quy tắc nghiệp vụ, biên tập viên tri thức |
| Liên kết | Tin nhắn đi từ khung chat sang bộ hiểu ý định; ý định "chuyển tiền" kích hoạt bộ xử lý giao dịch; mọi hành động đều ghi vào nhật ký |
| Mục đích | **Giúp khách tự giải quyết nhanh, an toàn các yêu cầu lặp lại 24/7, giảm tải tổng đài mà không tăng rủi ro gian lận** |

**Thí nghiệm tư duy:** nếu đổi mục đích thành "tăng doanh số bán thẻ tín dụng", **cùng các phần tử đó** sẽ hành xử khác: trợ lý chủ động mời chào, đo thành công bằng số thẻ bán ra thay vì số cuộc gọi giảm.

```mermaid
flowchart LR
    subgraph HT["Hệ thống BankAssist (mục đích: giải quyết yêu cầu lặp lại, nhanh và an toàn)"]
        A["Khung chat"] --> B["Bộ hiểu ý định"]
        B --> C["Bộ trả lời chính sách"]
        B --> D["Bộ xử lý giao dịch"]
        C --> E["Nhật ký kiểm toán"]
        D --> E
    end
```
**Cách đọc:** mỗi hình chữ nhật là một **phần tử**, mũi tên là **liên kết**, khung bao ngoài kèm nhãn ghi **mục đích**. Đây là sơ đồ minh họa tư duy, không phải một loại sơ đồ chuẩn.

## 7. Ứng dụng
Dùng **ngay lúc bắt đầu mọi dự án**, trước khi vẽ bất kỳ sơ đồ nào. Viết một câu theo mẫu:

> "Hệ thống **[tên]** gồm **[các phần tử chính]**, phối hợp với nhau để **[mục đích đo được]**."

Câu này sẽ là tiêu chí để quyết định mọi thứ sau đó: yêu cầu nào quan trọng, tính năng nào bỏ, chỉ số nào cần đo. Nếu không viết được câu này, bạn chưa hiểu hệ thống.

## 8. So sánh
| | Tập hợp (collection) | Hệ thống (system) |
|---|---|---|
| Có phần tử | Có | Có |
| Có liên kết có tổ chức | Không | Có |
| Có mục đích chung | Không | Có |
| Bỏ một phần tử đi thì sao? | Chỉ bớt một phần tử | Hành vi tổng thể có thể thay đổi hoặc hỏng |
| Ví dụ | 1.000 file PDF chính sách để trong một thư mục | Kho tri thức có chỉ mục, được trợ lý AI truy xuất để trả lời |

**Hệ thống và phần mềm:** phần mềm chỉ là **một loại phần tử** trong hệ thống thông tin. Hệ thống CSKH của ngân hàng gồm cả nhân viên, kịch bản trả lời, quy trình duyệt hoàn tiền thủ công.

## 9. Lỗi tư duy phổ biến
- **Đồng nhất "hệ thống" với "phần mềm".** Kết quả là bỏ sót quy trình thủ công và con người, những phần mà phần mềm phải phối hợp cùng.
- **Liệt kê phần tử mà quên mục đích.** Kết quả là một danh sách tính năng rời rạc, không biết cái nào quan trọng.
- **Mục đích mơ hồ**, kiểu "hỗ trợ khách hàng tốt hơn". Hãy viết mục đích **đo được**, ví dụ: "giảm 40% cuộc gọi lặp lại trong 12 tháng".
- **Nghĩ rằng hiểu từng phần là hiểu tổng thể.** Tính trồi chỉ thấy được khi nhìn liên kết.

## 10. Tóm tắt
- Hệ thống = **phần tử + liên kết + mục đích**.
- Mục đích khó thấy nhất nhưng **quyết định hành vi**.
- Tổng thể có **tính trồi**: tính chất không phần tử nào có riêng.
- Hệ thống thông tin gồm con người, quy trình, dữ liệu, phần mềm, phần cứng.

**Kỹ năng thực hành cần đạt:** viết được câu mô tả hệ thống một dòng, có mục đích đo được, cho một hệ thống bất kỳ.

## 11. Kiến thức liên quan
- Tiếp theo: [Hệ thống con](02-he-thong-con-subsystem.md) – chia hệ thống thành các phần.
- [Tư duy hệ thống và tư duy phân tích](../C3-vi-tri-cua-sad/01-tu-duy-he-thong-va-phan-tich.md) – quay lại tính trồi ở mức sâu hơn.
- [Yêu cầu nghiệp vụ](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md) – mục đích đo được trở thành yêu cầu nghiệp vụ BR-01.
- Nguồn: Meadows (2008), ch. 1; Kendall & Kendall (2019), ch. 2. Xem [references.md](../../../references.md).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Hệ thống con](02-he-thong-con-subsystem.md)
