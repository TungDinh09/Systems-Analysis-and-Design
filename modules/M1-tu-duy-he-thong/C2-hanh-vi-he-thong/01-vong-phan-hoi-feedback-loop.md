# Vòng phản hồi (Feedback Loop)

> **M1 · Chương 2 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [IPO](../C1-he-thong-ranh-gioi-ipo/07-ipo.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Cơ chế điều khiển](02-co-che-dieu-khien-control.md)

## 1. Mục tiêu học tập
- Định nghĩa vòng phản hồi và phân biệt nó với luồng IPO một chiều.
- Phân biệt vòng phản hồi cân bằng (balancing) và tăng cường (reinforcing).
- Nhận ra độ trễ (delay) trong vòng phản hồi và hậu quả của nó.
- Tìm các vòng phản hồi trong BankAssist.

## 2. Bối cảnh
Mô hình IPO coi hệ thống như một đường ống một chiều: vào, xử lý, ra. Nhưng hệ thống thực **học từ kết quả của chính nó**: hệ thống chống gian lận điều chỉnh ngưỡng khi thấy nhiều giao dịch bị khiếu nại; trợ lý AI được cải thiện khi khách chấm điểm thấp. Ngành **điều khiển học (Cybernetics)** của Norbert Wiener (1948) gọi cơ chế này là **phản hồi**, và nó trở thành một trụ cột của tư duy hệ thống.

## 3. Khái niệm cốt lõi
**Vòng phản hồi (Feedback Loop)** là một chuỗi quan hệ nhân quả khép kín, trong đó **đầu ra (hoặc trạng thái) của hệ thống được đưa ngược lại** để ảnh hưởng đến đầu vào hoặc cách xử lý tiếp theo.

```
Đầu vào → Xử lý → Đầu ra
   ↑                 │
   └──── Phản hồi ───┘
```

**Hình ảnh trực giác:** khi bạn tắm, nước quá nóng thì bạn vặn bớt nóng; quá lạnh thì vặn thêm. Nhiệt độ nước (đầu ra) quay lại ảnh hưởng tay bạn (đầu vào). Đó là một vòng phản hồi.

**Mô hình tư duy:** hãy tìm **mũi tên quay ngược**. Bất cứ khi nào kết quả của hôm nay làm thay đổi hành động của ngày mai, ở đó có một vòng phản hồi.

## 4. Nguyên lý hoạt động
Một vòng phản hồi gồm bốn bước lặp lại:
1. Hệ thống tạo ra **đầu ra / trạng thái**.
2. Đầu ra được **đo lường** hoặc **quan sát**.
3. Thông tin đo được được **truyền ngược** về.
4. Hệ thống **điều chỉnh** đầu vào hoặc cách xử lý.

**Độ trễ (Delay):** thời gian giữa hành động và lúc thấy kết quả. Độ trễ làm hệ thống **dao động** hoặc phản ứng quá đà. Ví dụ: nếu số liệu gian lận chỉ được tổng hợp mỗi tháng, ngân hàng có thể siết ngưỡng quá muộn (thiệt hại đã xảy ra) rồi lại siết quá tay (khách hợp lệ bị chặn).

**Ký hiệu trong sơ đồ vòng nhân quả (Causal Loop Diagram)** [Mở rộng]: mũi tên có dấu **+** nghĩa là "cùng chiều" (A tăng thì B tăng); dấu **–** nghĩa là "ngược chiều" (A tăng thì B giảm). Vòng có số dấu "–" lẻ là vòng **cân bằng**; số dấu "–" chẵn (kể cả 0) là vòng **tăng cường**.

## 5. Phân loại
| Loại | Tên khác | Tác dụng | Ví dụ |
|---|---|---|---|
| **Vòng cân bằng (Balancing loop)** | Phản hồi âm (negative feedback) | Kéo hệ thống về một mục tiêu, giữ ổn định | Máy điều hòa giữ 25°C |
| **Vòng tăng cường (Reinforcing loop)** | Phản hồi dương (positive feedback) | Khuếch đại thay đổi: tăng trưởng hoặc sụp đổ | Càng nhiều người dùng, sản phẩm càng tốt, càng nhiều người dùng |

"Âm" và "dương" ở đây **không** có nghĩa xấu và tốt. Phản hồi âm thường tốt (giữ ổn định); phản hồi dương có thể tốt (tăng trưởng) hoặc rất xấu (vòng xoáy đi xuống).

## 6. Minh họa: BankAssist
**Vòng cân bằng – ngưỡng rủi ro:**
```mermaid
flowchart LR
    A["Ngưỡng rủi ro<br/>cho phép"] -->|"+ ngưỡng lỏng, nhiều giao dịch đi qua"| B["Số giao dịch gian lận<br/>lọt qua"]
    B -->|"+"| C["Tổn thất gian lận"]
    C -->|"– tổn thất cao thì siết ngưỡng"| A
```
**Cách đọc:** mỗi mũi tên là một quan hệ nhân quả; nhãn "+" là cùng chiều, "–" là ngược chiều. Vòng có một dấu "–" nên là vòng **cân bằng**: tổn thất tăng thì ngưỡng bị siết, giao dịch gian lận lọt qua giảm, tổn thất giảm. Mục tiêu được giữ là BR-03 "không tăng tổn thất gian lận".

**Vòng tăng cường – chất lượng trả lời:**
```mermaid
flowchart LR
    Q["Chất lượng câu trả lời"] -->|"+"| T["Niềm tin của khách"]
    T -->|"+"| U["Số khách dùng BankAssist"]
    U -->|"+"| F["Số đánh giá thu được"]
    F -->|"+ có dữ liệu để cải thiện"| Q
```
**Cách đọc:** không có dấu "–" nào nên là vòng **tăng cường**. Chiều tốt: trả lời tốt, khách tin dùng, nhiều đánh giá, cải thiện nhanh. **Cùng vòng đó chạy ngược chiều** cũng rất nhanh: trả lời sai vài lần, khách bỏ đi, ít dữ liệu, chất lượng đứng yên. Đây là lý do FR-14 (thu thập đánh giá) và NFR-08 (trích nguồn để kiểm chứng) quan trọng.

## 7. Ứng dụng
- **Khi phân tích yêu cầu:** hỏi "hệ thống học từ kết quả của nó bằng cách nào?". Nếu không có vòng phản hồi, hệ thống không tự cải thiện.
- **Khi thiết kế chỉ số giám sát:** mỗi vòng cân bằng cần một **chỉ số đo** và một **mục tiêu**. Hệ thống con "6 Giám sát" tồn tại chính là để đóng các vòng phản hồi.
- **Khi đánh giá rủi ro:** tìm các vòng tăng cường có thể chạy theo chiều xấu.
- **Khi chọn tần suất báo cáo:** giảm độ trễ của các vòng quan trọng.

## 8. So sánh
| | Luồng IPO | Vòng phản hồi |
|---|---|---|
| Hình dạng | Đường thẳng một chiều | Vòng khép kín |
| Thời gian | Một lần xử lý | Lặp lại qua nhiều lần |
| Câu hỏi | "Vào gì, ra gì?" | "Kết quả ảnh hưởng ngược lại thế nào?" |

| | Vòng cân bằng | Vòng tăng cường |
|---|---|---|
| Xu hướng | Về mục tiêu, ổn định | Tăng trưởng hoặc sụp đổ theo cấp số |
| Cần có | Một mục tiêu để so sánh | Không cần mục tiêu |

## 9. Lỗi tư duy phổ biến
- **Hiểu "phản hồi âm" là tiêu cực.** Nó chỉ có nghĩa là "ngược chiều với thay đổi".
- **Bỏ qua độ trễ**, rồi ngạc nhiên vì hệ thống dao động hoặc phản ứng thái quá.
- **Nghĩ rằng thu thập dữ liệu là đủ.** Dữ liệu phải được **dùng để điều chỉnh** thì vòng mới khép kín. Báo cáo không ai đọc là vòng bị hở.
- **Chỉ thấy vòng tăng cường theo chiều tốt.**

## 10. Tóm tắt
- Vòng phản hồi: đầu ra quay lại ảnh hưởng đầu vào hoặc xử lý.
- **Cân bằng** giữ ổn định quanh mục tiêu; **tăng cường** khuếch đại thay đổi.
- **Độ trễ** gây dao động và phản ứng quá đà.
- Vòng chỉ khép kín khi thông tin đo được **thực sự được dùng để điều chỉnh**.

**Kỹ năng thực hành cần đạt:** vẽ được một vòng nhân quả có dấu +/– và xác định đó là vòng cân bằng hay tăng cường.

## 11. Kiến thức liên quan
- Tiếp theo: [Cơ chế điều khiển](02-co-che-dieu-khien-control.md) – vòng cân bằng được thiết kế có chủ đích.
- [Hệ thống mở và đóng](03-he-thong-mo-dong-open-closed.md).
- [Bảo trì](../../M3-sdlc/C1-cac-giai-doan-sdlc/08-bao-tri.md) – vòng phản hồi ở cấp vòng đời dự án.
- Nguồn: Meadows (2008) ch. 1–2; Wiener (1948). Xem [references.md](../../../references.md).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Cơ chế điều khiển](02-co-che-dieu-khien-control.md)
