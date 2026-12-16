# Đầu vào – Xử lý – Đầu ra (Input–Process–Output, IPO)

> **M1 · Chương 1 · Khái niệm 7/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống](01-he-thong-system.md), [Giao diện](06-giao-dien-interface.md)
> [⬅️ Giao diện](06-giao-dien-interface.md) · [➡️ Tổng quan chương](00-tong-quan.md) · [➡️ Chương 2](../C2-hanh-vi-he-thong/00-tong-quan.md)

## 1. Mục tiêu học tập
- Mô tả một hệ thống hoặc một chức năng bằng mô hình IPO (và IPOS).
- Phân biệt đúng đầu vào, xử lý, đầu ra, lưu trữ – kể cả các luồng không đến từ người dùng.
- Hiểu giới hạn của IPO: không có thứ tự, điều kiện, trạng thái.
- Thấy IPO là "hạt giống" của sơ đồ luồng dữ liệu (DFD).

## 2. Bối cảnh
Mô hình IPO xuất hiện từ những ngày đầu của xử lý dữ liệu và lập trình có cấu trúc (thập niên 1960–1970), khi IBM dùng **sơ đồ HIPO (Hierarchy plus Input-Process-Output)** để tài liệu hóa chương trình. Ý tưởng đơn giản đến mức tồn tại tới nay: muốn hiểu một thứ làm gì, hãy xem **cái gì vào, cái gì ra, và vào biến thành ra theo quy tắc nào**.

## 3. Khái niệm cốt lõi
**Mô hình IPO** mô tả một hệ thống (hoặc hệ thống con, hoặc một chức năng) theo ba phần:
- **Đầu vào (Input):** những gì đi **từ môi trường vào**: dữ liệu, yêu cầu, sự kiện, tài nguyên.
- **Xử lý (Process):** việc **biến đổi** đầu vào thành đầu ra theo các **quy tắc**.
- **Đầu ra (Output):** những gì hệ thống **tạo ra và đưa ra môi trường**: thông tin, quyết định, lệnh tới hệ thống khác.

Mở rộng thường gặp là **IPOS**, thêm **Lưu trữ (Storage)**: những gì hệ thống **ghi nhớ** giữa các lần xử lý. Đầu ra quay ngược lại ảnh hưởng đầu vào gọi là **phản hồi (feedback)**, học ở [chương 2](../C2-hanh-vi-he-thong/01-vong-phan-hoi-feedback-loop.md).

**Hình ảnh trực giác:** máy pha cà phê. Vào: hạt, nước, điện, nút bấm. Xử lý: xay, đun, ép. Ra: tách cà phê, bã. Lưu trữ: bình nước, hộp hạt. Bạn không cần biết cấu tạo bơm áp suất vẫn mô tả được máy làm gì – đó là **góc nhìn hộp đen**.

## 4. Nguyên lý hoạt động
```
[Nguồn] → Đầu vào → [ Xử lý (quy tắc) ] → Đầu ra → [Đích]
                         ↕
                     Lưu trữ
```
Bốn câu hỏi cho mỗi "hộp":
1. **Cái gì chảy vào?** Từ nguồn nào?
2. **Biến đổi theo quy tắc nào?** (kiểm tra gì, tính gì, quyết định gì)
3. **Cái gì chảy ra?** Tới đích nào?
4. **Cần nhớ gì?** (lưu trữ)

**Nguyên lý lồng nhau:** mở một hộp IPO ra sẽ thấy nhiều hộp IPO nhỏ hơn, đầu ra của hộp này là đầu vào của hộp kia. Đây chính là ý tưởng của [DFD nhiều mức](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md).

**Nguyên lý bảo toàn:** mọi đầu ra phải được tạo ra từ đầu vào hoặc lưu trữ; mọi đầu vào phải được dùng cho một đầu ra hoặc lưu trữ nào đó. Đầu ra "từ hư không" hoặc đầu vào "biến mất" là dấu hiệu mô hình thiếu sót. DFD gọi lỗi này là "phép màu" (miracle) và "hố đen" (black hole).

## 5. Phân loại
| Thành phần | Các loại hay gặp | Ví dụ BankAssist |
|---|---|---|
| Đầu vào | Dữ liệu do người nhập; dữ liệu từ hệ thống khác; sự kiện thời gian; dữ liệu đọc từ lưu trữ | Câu lệnh của khách; số dư từ Core Banking; hết 15 phút không hoạt động; danh bạ người nhận |
| Xử lý | Kiểm tra (validate); tính toán; biến đổi định dạng; ra quyết định; điều phối | Kiểm tra hạn mức; áp quy tắc rủi ro; che dữ liệu |
| Đầu ra | Thông tin cho người; lệnh cho hệ thống khác; dữ liệu ghi vào lưu trữ; báo cáo | Tin nhắn xác nhận; lệnh chuyển tiền; bản ghi kiểm toán |

## 6. Minh họa: chức năng "Chuyển tiền" (UC-04)
Khách gõ: *"Chuyển 2 triệu cho mẹ, nội dung tiền chợ."*

| Phần | Nội dung | Nguồn / Đích |
|---|---|---|
| **Đầu vào** | Câu lệnh tự nhiên | Khách hàng (EX-01) |
| | Danh bạ người nhận ("mẹ" → số tài khoản) | Lưu trữ D3 |
| | Số dư khả dụng, hạn mức | Core Banking (EX-04) |
| | Điểm rủi ro giao dịch | Hệ thống chống gian lận (EX-07) |
| | Mã OTP khách nhập | Khách hàng |
| **Xử lý** | Hiểu ý định "chuyển tiền", trích số tiền 2.000.000đ, người nhận "mẹ", nội dung | |
| | Tra người nhận, kiểm tra số dư và hạn mức | |
| | Áp RULE-01…03: rủi ro cao → chuyển nhân viên; còn lại → yêu cầu OTP | |
| | Xác thực OTP, gửi lệnh chuyển | |
| **Đầu ra** | Tin nhắn xác nhận | Khách hàng |
| | Lệnh chuyển tiền | Core Banking |
| | Yêu cầu gửi OTP | Cổng OTP (EX-06) |
| | Bản ghi kiểm toán | Lưu trữ D5 |
| **Lưu trữ** | Phiên hội thoại (D1), danh bạ (D3), yêu cầu giao dịch (D4), nhật ký (D5) | |

Để ý: **một số đầu vào không đến từ người dùng** (số dư, điểm rủi ro), và **một số đầu ra không đi về người dùng** (lệnh chuyển, bản ghi). Đây là những luồng người mới hay bỏ sót.

```mermaid
flowchart LR
    I1["Câu lệnh của khách"] --> P
    I2["Số dư, hạn mức<br/>(từ Core Banking)"] --> P
    I3["Điểm rủi ro<br/>(từ hệ thống chống gian lận)"] --> P
    I4["Mã OTP"] --> P
    P["XỬ LÝ<br/>Chuyển tiền"]
    P --> O1["Tin nhắn xác nhận<br/>(đến khách)"]
    P --> O2["Lệnh chuyển tiền<br/>(đến Core Banking)"]
    P --> O3["Yêu cầu gửi OTP<br/>(đến cổng OTP)"]
    P <--> S[("Lưu trữ: phiên, danh bạ,<br/>yêu cầu giao dịch, nhật ký")]
```
**Cách đọc:** trái là đầu vào, giữa là xử lý, phải là đầu ra; hình trụ là lưu trữ, mũi tên hai chiều nghĩa là vừa đọc vừa ghi. Sơ đồ **không** thể hiện thứ tự: thực tế OTP được gửi trước khi khách nhập mã. Để thể hiện thứ tự, dùng [Flowchart](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/02-flowchart.md), [Activity Diagram](../../M7-uml/C2-so-do-hanh-vi/02-activity-diagram.md) hoặc [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md).

## 7. Ứng dụng
- **Phỏng vấn nghiệp vụ:** hỏi "Anh/chị nhận gì? Làm gì với nó? Giao kết quả cho ai?" – chính là IPO.
- **Kiểm tra độ đầy đủ của yêu cầu:** đầu ra không ai nhận là chức năng thừa; đầu vào không có nguồn là yêu cầu thiếu.
- **Trước khi vẽ DFD:** làm IPO cho từng chức năng chính rồi nối lại.
- **Đặc tả một thành phần:** IPO chính là mô tả hộp đen của [thành phần](03-thanh-phan-component.md).

## 8. So sánh
| | IPO | DFD | Flowchart |
|---|---|---|---|
| Thể hiện | Vào – xử lý – ra của **một** khối | **Mạng** nhiều process nối bằng luồng dữ liệu, có kho dữ liệu | **Thứ tự các bước** và điều kiện rẽ nhánh |
| Có thứ tự thời gian? | Không | Không | Có |
| Có điều kiện rẽ nhánh? | Không | Không | Có |
| Mức chuẩn hóa | Khái niệm tư duy, không có chuẩn ký hiệu | Có ký pháp (Gane-Sarson, Yourdon-DeMarco) | Có ký hiệu phổ biến (ISO 5807) |
| Dùng khi | Hiểu nhanh một khối | Phân tích luồng dữ liệu cả hệ thống | Mô tả thuật toán, trình tự |

## 9. Lỗi tư duy phổ biến
- **Viết hành động vào ô đầu ra**, kiểu "Đầu ra: gửi tin nhắn". Đầu ra là **danh từ** (thứ được tạo ra: "tin nhắn xác nhận"); xử lý mới là **động từ**.
- **Chỉ liệt kê đầu vào và đầu ra từ người dùng**, quên hệ thống ngoài và lưu trữ.
- **Cố nhồi thứ tự và điều kiện vào IPO.** Đó không phải việc của IPO.
- **Xử lý quá chung chung**, kiểu "xử lý dữ liệu". Hãy nêu **quy tắc biến đổi**.

## 10. Tóm tắt
- IPO mô tả hệ thống như hộp đen: **vào gì, biến đổi theo quy tắc nào, ra gì**; IPOS thêm **lưu trữ**.
- Đầu vào/đầu ra có thể đến từ hoặc đi tới **hệ thống khác và lưu trữ**, không chỉ người dùng.
- IPO **không** có thứ tự, điều kiện, trạng thái.
- IPO lồng nhau là ý tưởng gốc của DFD.

**Kỹ năng thực hành cần đạt:** lập bảng IPOS cho một chức năng, ghi rõ nguồn và đích của mọi luồng.

## 11. Kiến thức liên quan
- Chương tiếp theo: [Hành vi hệ thống](../C2-hanh-vi-he-thong/00-tong-quan.md) – thêm phản hồi, điều khiển, thời gian.
- [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md) – IPO nối thành mạng.
- [Tổng quan mô hình hóa quy trình](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/01-tong-quan-mo-hinh-quy-trinh.md).

---
[⬅️ Giao diện](06-giao-dien-interface.md) · [➡️ Chương 2: Hành vi hệ thống](../C2-hanh-vi-he-thong/00-tong-quan.md)
