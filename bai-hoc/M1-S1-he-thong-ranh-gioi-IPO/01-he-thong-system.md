# Hệ thống (System)

[⬅️ Tổng quan](00-tong-quan.md) | **1/7** | [Tiếp: Hệ thống con ➡️](02-he-thong-con-subsystem.md)

**Nhãn:** [Nền tảng]

## 1. Định nghĩa
**Hệ thống (System)** là một tập hợp các **phần tử (element)** có **liên kết (interconnection)** với nhau, được tổ chức để cùng đạt một **mục đích (purpose)** hoặc thực hiện một **chức năng (function)**.

Donella Meadows (*Thinking in Systems*, 2008) tóm lại một hệ thống có ba yếu tố:
1. **Phần tử:** những thứ cấu thành hệ thống. Đây là phần dễ thấy nhất.
2. **Liên kết:** các mối quan hệ, các luồng thông tin, vật chất, tiền… giữa các phần tử.
3. **Mục đích/chức năng:** cái hệ thống tạo ra. Đây là phần khó thấy nhất, nhưng lại quyết định hành vi của hệ thống.

## 2. Mục đích (vì sao cần khái niệm này)
Thế giới thực rất rối. Khái niệm "hệ thống" cho ta một **khung để đặt câu hỏi có trật tự**: gồm những gì, nối với nhau ra sao, để làm gì. Mọi kỹ thuật SA&D sau này (sơ đồ ngữ cảnh, DFD, ERD, UML…) đều chỉ là cách **trả lời ba câu hỏi đó** cho từng góc nhìn khác nhau.

## 3. Trực giác
Một **đống** gạch không phải hệ thống. Một **ngôi nhà** là hệ thống: gạch được sắp theo một cấu trúc để che mưa nắng.
Cùng các phần tử, chỉ khác **liên kết** và **mục đích**, là đã thành hai thứ hoàn toàn khác nhau.

Hệ quả quan trọng: **tổng thể có những tính chất mà không phần tử nào có riêng**. Không viên gạch nào "che mưa" được. Tính chất mới xuất hiện khi các phần liên kết với nhau được gọi là **tính trồi (emergence)** [Nâng cao, nhắc lại ở M1-S3].

## 4. Mô hình tư duy
Khi nhìn bất kỳ thứ gì, hãy hình dung **ba lớp phủ lên nhau** trong đầu:
- Lớp 1 là **các chấm**: phần tử.
- Lớp 2 là **các đường nối giữa các chấm**: liên kết.
- Lớp 3 là **một mũi tên lớn chỉ ra ngoài**: "tất cả những chấm và đường này tồn tại để làm gì?"

Người mới thường chỉ thấy lớp 1. Nhà phân tích giỏi nhìn lớp 2 và lớp 3 trước.

## 5. Cấu trúc
```
Hệ thống = { Phần tử } + { Liên kết giữa các phần tử } + Mục đích
           (được bao quanh bởi Ranh giới, đặt trong Môi trường)
```
Ranh giới và môi trường có file riêng: [04](04-moi-truong-environment.md), [05](05-ranh-gioi-boundary.md).

## 6. Ví dụ thực tế: BankAssist
| Yếu tố | Trong BankAssist |
|---|---|
| Phần tử | Giao diện chat, bộ hiểu ý định (intent), kho tài liệu chính sách, bộ xử lý giao dịch, nhật ký kiểm toán, các quy tắc nghiệp vụ |
| Liên kết | Tin nhắn đi từ giao diện chat sang bộ hiểu ý định; ý định "chuyển tiền" kích hoạt bộ xử lý giao dịch; mọi hành động đều được ghi vào nhật ký |
| Mục đích | **Giải quyết nhanh và an toàn các yêu cầu lặp lại của khách hàng, giảm tải cho tổng đài** |

Hãy để ý: nếu đổi mục đích thành "tăng doanh số bán thẻ tín dụng", **cùng các phần tử đó** sẽ hành xử khác hẳn. Trợ lý sẽ chủ động mời chào thay vì chỉ trả lời. Đó là lý do **mục đích quyết định hành vi**.

## 7. Sơ đồ
```mermaid
flowchart LR
    subgraph HT["Hệ thống BankAssist (mục đích: giải quyết yêu cầu lặp lại, nhanh và an toàn)"]
        A["Giao diện chat"] --> B["Bộ hiểu ý định"]
        B --> C["Bộ trả lời chính sách"]
        B --> D["Bộ xử lý giao dịch"]
        C --> E["Nhật ký kiểm toán"]
        D --> E
    end
```
**Cách đọc:** mỗi hình chữ nhật là một **phần tử**, mũi tên là **liên kết**, khung bao ngoài kèm nhãn chứa **mục đích**. Đây là sơ đồ minh họa tư duy, **không** phải một loại sơ đồ chuẩn.

## 8. So sánh
| | Tập hợp (collection) | Hệ thống (system) |
|---|---|---|
| Có phần tử | Có | Có |
| Có liên kết có tổ chức | Không | Có |
| Có mục đích chung | Không | Có |
| Bỏ một phần tử đi thì sao? | Chỉ bớt một phần tử | Hành vi tổng thể có thể thay đổi hoặc hỏng |
| Ví dụ | Danh sách 1.000 file PDF chính sách | Kho tri thức có chỉ mục, được trợ lý AI truy xuất để trả lời |

## 9. Ứng dụng: dùng khi nào?
Dùng **ngay lúc bắt đầu bất kỳ dự án nào**, trước khi vẽ sơ đồ. Hãy viết một câu theo mẫu:

> "Hệ thống **[tên]** gồm **[các phần tử chính]**, phối hợp với nhau để **[mục đích]**."

Nếu không viết được câu này, bạn chưa hiểu hệ thống, và mọi sơ đồ vẽ sau đó dễ bị lạc hướng.

## 10. Lỗi thường gặp
- **Đồng nhất "hệ thống" với "phần mềm".** Một hệ thống thông tin gồm cả **con người, quy trình, dữ liệu, phần cứng, phần mềm**. Ví dụ, quy trình duyệt hoàn tiền thủ công của nhân viên cũng là một phần của "hệ thống chăm sóc khách hàng".
- **Liệt kê phần tử mà quên mục đích.** Kết quả là một danh sách tính năng rời rạc, không biết cái nào quan trọng.
- **Mục đích mơ hồ**, kiểu "hỗ trợ khách hàng tốt hơn". Hãy viết mục đích **đo được**, ví dụ: "giải quyết tự động 60% yêu cầu loại tra cứu".

---
[⬅️ Tổng quan](00-tong-quan.md) | [Tiếp: Hệ thống con ➡️](02-he-thong-con-subsystem.md)
