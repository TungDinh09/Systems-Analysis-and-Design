# Hệ thống mở và hệ thống đóng (Open and Closed Systems)

> **M1 · Chương 2 · Khái niệm 3/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Môi trường](../C1-he-thong-ranh-gioi-ipo/04-moi-truong-environment.md), [Vòng phản hồi](01-vong-phan-hoi-feedback-loop.md)
> [⬅️ Cơ chế điều khiển](02-co-che-dieu-khien-control.md) · [➡️ Cấu trúc tĩnh và hành vi động](04-cau-truc-tinh-hanh-vi-dong.md)

## 1. Mục tiêu học tập
- Định nghĩa hệ thống mở và hệ thống đóng, và hiểu vì sao "đóng" thường chỉ là tương đối.
- Giải thích các đặc tính của hệ thống mở: trao đổi, thích nghi, entropy.
- Đánh giá mức độ mở của từng phần trong BankAssist.

## 2. Bối cảnh
Vật lý cổ điển nghiên cứu các hệ thống đóng, cô lập khỏi môi trường. Von Bertalanffy chỉ ra rằng sinh vật, tổ chức và xã hội **không thể** hiểu theo cách đó: chúng tồn tại nhờ liên tục trao đổi với môi trường. Hệ thống thông tin của doanh nghiệp cũng vậy. Hiểu một hệ thống "mở" đến mức nào giúp ta biết nó dễ bị tác động đến đâu và cần thích nghi thế nào.

## 3. Khái niệm cốt lõi
- **Hệ thống mở (Open System):** hệ thống **thường xuyên trao đổi** (thông tin, vật chất, năng lượng) với môi trường, và **thích nghi** với thay đổi của môi trường.
- **Hệ thống đóng (Closed System):** hệ thống **không trao đổi** với môi trường. Trong thực tế, hầu như không có hệ thống thông tin nào đóng hoàn toàn; ta chỉ nói **"tương đối đóng" (relatively closed)**: trao đổi rất ít, theo cách được kiểm soát chặt.

**Hình ảnh trực giác:** một cái hồ có sông chảy vào và chảy ra là hệ thống mở. Một chai nước kín là hệ thống (gần như) đóng.

**Mô hình tư duy:** "mở" hay "đóng" là một **thang trượt**, không phải công tắc bật/tắt. Câu hỏi đúng không phải "mở hay đóng?" mà là "**mở đến mức nào, và qua những giao diện nào?**".

## 4. Nguyên lý hoạt động
Đặc tính của hệ thống mở (theo Kendall & Kendall và lý thuyết hệ thống tổng quát):

| Đặc tính | Ý nghĩa | Ví dụ BankAssist |
|---|---|---|
| **Trao đổi liên tục** | Nhận đầu vào và tạo đầu ra với môi trường | Tin nhắn khách, dữ liệu Core Banking |
| **Thích nghi** | Thay đổi để tồn tại khi môi trường đổi | Cập nhật tài liệu khi biểu phí thay đổi |
| **Chống entropy** | Không có đầu vào mới, hệ thống dần **suy thoái** (entropy = mức hỗn loạn tăng dần) | Kho tri thức không được cập nhật sẽ ngày càng sai lệch |
| **Đồng quy (Equifinality)** [Mở rộng] | Có thể đạt cùng một mục tiêu bằng nhiều con đường | Khách khóa thẻ qua chat, qua app hoặc gọi tổng đài |

**Entropy trong hệ thống thông tin:** phần mềm không bảo trì sẽ "mục" dần: tài liệu lỗi thời, thư viện có lỗ hổng, quy tắc không còn khớp thực tế. Đây là lý do [bảo trì](../../M3-sdlc/C1-cac-giai-doan-sdlc/08-bao-tri.md) là một giai đoạn chính thức của vòng đời.

## 5. Phân loại
| Mức | Đặc điểm | Ví dụ |
|---|---|---|
| Mở cao | Nhiều giao diện, tiếp nhận đầu vào tự do | BankAssist nhận câu hỏi tự do từ hàng triệu khách |
| Mở có kiểm soát | Trao đổi qua giao diện được định nghĩa chặt | Transaction Service chỉ nhận lệnh có cấu trúc từ Assistant Backend |
| Tương đối đóng | Rất ít trao đổi, cô lập có chủ đích | Kho lưu nhật ký kiểm toán chỉ cho ghi thêm, không cho sửa (NFR-06) |

## 6. Minh họa
```mermaid
flowchart LR
    ENV1["Khách hàng<br/>(đầu vào tự do)"] <--> A
    subgraph BA["BankAssist"]
        A["Assistant Backend<br/>(mở cao)"] -->|"lệnh có cấu trúc"| T["Transaction Service<br/>(mở có kiểm soát)"]
        A -->|"sự kiện"| L[("Audit Store<br/>(tương đối đóng)")]
    end
    T <--> CB["Core Banking"]
```
**Cách đọc:** cùng một hệ thống, các phần có **mức độ mở khác nhau**. Phần tiếp xúc khách hàng mở cao nên phải chịu được đầu vào bất ngờ (câu hỏi lạ, cố tình lừa mô hình AI). Phần giao dịch chỉ nhận lệnh có cấu trúc. Kho kiểm toán gần như đóng: chỉ nhận ghi thêm. Đây là sơ đồ minh họa tư duy.

## 7. Ứng dụng
- **Thiết kế bảo mật:** phần càng mở càng cần kiểm tra đầu vào kỹ. Với trợ lý AI, đầu vào tự do mở ra rủi ro **chèn lệnh (prompt injection)** – khách cố tình viết câu khiến mô hình làm sai. Đây là lý do giao dịch không được thực hiện trực tiếp từ đầu ra của LLM mà phải qua Transaction Service với quy tắc cứng.
- **Kế hoạch bảo trì:** hệ thống mở cần quy trình cập nhật thường xuyên để chống entropy.
- **Quyết định kiến trúc:** cô lập phần cần ổn định (giao dịch, kiểm toán) khỏi phần hay thay đổi (hội thoại, AI) – xem [ADR-01](../../../case-study/bankassist.md).

## 8. So sánh
| | Hệ thống mở | Hệ thống (tương đối) đóng |
|---|---|---|
| Trao đổi với môi trường | Thường xuyên | Rất ít, được kiểm soát |
| Thích nghi | Có | Hạn chế |
| Rủi ro chính | Bị tác động từ bên ngoài | Lỗi thời, không đáp ứng thay đổi |
| Ví dụ | Trợ lý AI hội thoại | Kho lưu trữ kiểm toán chỉ-ghi-thêm |

**Mở/đóng khác với ranh giới:** ranh giới cho biết **cái gì ở trong**; mức mở cho biết **trong và ngoài trao đổi nhiều đến đâu**.

## 9. Lỗi tư duy phổ biến
- **Coi một hệ thống thông tin là đóng hoàn toàn.** Ngay cả hệ thống nội bộ cũng nhận thay đổi từ quy định, con người, nâng cấp hạ tầng.
- **Nghĩ "đóng" là tốt hơn.** Đóng an toàn hơn nhưng khó thích nghi; mức mở phải theo mục đích.
- **Quên entropy**, coi hệ thống đã triển khai là "xong".

## 10. Tóm tắt
- Hệ thống mở trao đổi và thích nghi với môi trường; hệ thống đóng trong thực tế chỉ là **tương đối đóng**.
- Mở/đóng là **thang trượt**; các phần của cùng một hệ thống có mức mở khác nhau.
- Hệ thống mở cần đầu vào mới để **chống entropy** – lý do của bảo trì.

**Kỹ năng thực hành cần đạt:** đánh giá mức độ mở của từng hệ thống con và rút ra yêu cầu bảo mật, bảo trì tương ứng.

## 11. Kiến thức liên quan
- Tiếp theo: [Cấu trúc tĩnh và hành vi động](04-cau-truc-tinh-hanh-vi-dong.md).
- [Môi trường](../C1-he-thong-ranh-gioi-ipo/04-moi-truong-environment.md), [Giao diện](../C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md).
- [Bảo trì](../../M3-sdlc/C1-cac-giai-doan-sdlc/08-bao-tri.md).
- Nguồn: von Bertalanffy (1968); Kendall & Kendall (2019) ch. 2.

---
[⬅️ Cơ chế điều khiển](02-co-che-dieu-khien-control.md) · [➡️ Cấu trúc tĩnh và hành vi động](04-cau-truc-tinh-hanh-vi-dong.md)
