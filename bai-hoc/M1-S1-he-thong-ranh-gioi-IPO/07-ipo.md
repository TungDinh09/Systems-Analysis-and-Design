# Đầu vào – Xử lý – Đầu ra (Input–Process–Output, IPO)

[⬅️ Giao diện](06-giao-dien-interface.md) | **7/7** | [Tiếp: Tổng kết và bài tập ➡️](08-tong-ket-bai-tap.md)

**Nhãn:** [Nền tảng] | **Cần biết trước:** [Hệ thống](01-he-thong-system.md), [Giao diện](06-giao-dien-interface.md)

## 1. Định nghĩa
**Mô hình IPO** mô tả một hệ thống (hoặc hệ thống con, hoặc một chức năng) theo ba phần:
- **Đầu vào (Input):** những gì đi **từ môi trường vào** hệ thống: dữ liệu, yêu cầu, sự kiện, tài nguyên.
- **Xử lý (Process):** việc **biến đổi** đầu vào thành đầu ra, theo các quy tắc.
- **Đầu ra (Output):** những gì hệ thống **tạo ra và đưa ra môi trường**: thông tin, quyết định, thay đổi trạng thái ở hệ thống khác.

Nhiều giáo trình mở rộng thành **IPOS**, thêm **Lưu trữ (Storage)**: thứ hệ thống **ghi nhớ** giữa các lần xử lý. Còn đầu ra quay ngược lại ảnh hưởng đầu vào thì gọi là **phản hồi (Feedback)**, sẽ học ở M1-S2.

## 2. Mục đích
IPO là cách **nhanh nhất để hiểu hệ thống làm gì** mà không cần biết bên trong nó ra sao. Nó buộc bạn trả lời ba câu hỏi cụ thể. IPO cũng là **hạt giống của sơ đồ luồng dữ liệu (Data Flow Diagram, DFD)** ở M5: mỗi process trong DFD chính là một khối IPO nhỏ.

Quan hệ với giao diện: đầu vào và đầu ra chính là **những gì đi qua các giao diện**.

## 3. Trực giác
**Một máy pha cà phê.** Đầu vào là hạt cà phê, nước, điện và nút bấm của bạn. Xử lý là xay, đun, ép. Đầu ra là tách cà phê và bã. Lưu trữ là bình chứa nước và hộp chứa hạt.

Bạn **không cần biết** cấu tạo bơm áp suất vẫn mô tả được máy làm gì. Đó chính là sức mạnh của **góc nhìn hộp đen (black-box view)**.

## 4. Mô hình tư duy
Hình dung một **chiếc hộp có ống vào và ống ra**. Với bất kỳ hộp nào, hỏi:
1. **Cái gì chảy vào?** Lấy từ đâu?
2. **Bên trong biến đổi nó theo quy tắc nào?**
3. **Cái gì chảy ra?** Đi về đâu?
4. **Hộp có cần nhớ gì không?** (Lưu trữ)

Mô hình IPO **lồng được**: mở hộp lớn ra sẽ thấy nhiều hộp IPO nhỏ hơn, và đầu ra của hộp này là đầu vào của hộp kia. Đây chính là ý tưởng của DFD nhiều mức.

## 5. Cấu trúc
```
[Nguồn] → Đầu vào → [ Xử lý (quy tắc) ] → Đầu ra → [Đích]
                         ↕
                     Lưu trữ
```

## 6. Ví dụ thực tế: chức năng "Chuyển tiền" của BankAssist
Khách hàng gõ: *"Chuyển 2 triệu cho mẹ, nội dung tiền chợ."*

| Phần | Nội dung | Nguồn / Đích |
|---|---|---|
| **Đầu vào** | Câu lệnh tự nhiên của khách | Khách hàng |
| | Danh bạ người nhận đã lưu ("mẹ" → số tài khoản) | Lưu trữ nội bộ |
| | Số dư khả dụng, hạn mức | Core Banking |
| | Điểm rủi ro giao dịch | Hệ thống chống gian lận |
| | Mã OTP khách nhập | Khách hàng |
| **Xử lý** | 1. Hiểu ý định "chuyển tiền", trích xuất số tiền 2.000.000đ, người nhận "mẹ", nội dung | |
| | 2. Tra người nhận, kiểm tra số dư và hạn mức | |
| | 3. Áp quy tắc: điểm rủi ro cao → chuyển cho nhân viên; bình thường → yêu cầu OTP | |
| | 4. Xác thực OTP, gửi lệnh chuyển | |
| **Đầu ra** | Tin nhắn xác nhận | Khách hàng |
| | Lệnh chuyển tiền | Core Banking |
| | Yêu cầu gửi OTP | Cổng OTP/SMS |
| | Bản ghi kiểm toán | Lưu trữ nội bộ |
| **Lưu trữ** | Phiên hội thoại, danh bạ người nhận, nhật ký kiểm toán | |

Để ý: **một số đầu vào không đến từ người dùng** (số dư, điểm rủi ro), và **một số đầu ra không đi về người dùng** (lệnh chuyển, bản ghi). Người mới hay bỏ sót những luồng này.

## 7. Sơ đồ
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
    P <--> S[("Lưu trữ: phiên hội thoại,<br/>danh bạ, nhật ký")]
```
**Cách đọc:** bên trái là đầu vào, giữa là xử lý, bên phải là đầu ra. Hình trụ là **lưu trữ**. Mũi tên hai chiều với lưu trữ nghĩa là xử lý vừa đọc vừa ghi.

Sơ đồ này **không** thể hiện thứ tự các bước. Ví dụ, OTP thực ra được gửi trước khi khách nhập mã. IPO chỉ cho biết **cái gì vào, cái gì ra**. Để thể hiện thứ tự, ta cần **flowchart, activity diagram hoặc sequence diagram** (M5, M7).

## 8. So sánh
| | IPO | DFD (M5) | Flowchart (M5) |
|---|---|---|---|
| Thể hiện | Vào – xử lý – ra của **một** khối | **Mạng** nhiều process nối bằng luồng dữ liệu, có kho dữ liệu | **Thứ tự các bước** và điều kiện rẽ nhánh |
| Có thứ tự thời gian? | Không | Không | Có |
| Có điều kiện rẽ nhánh? | Không | Không | Có |
| Mức chuẩn hóa | Khái niệm tư duy, không có chuẩn ký hiệu | Có ký pháp (Gane-Sarson, Yourdon-DeMarco) | Có ký hiệu phổ biến (ISO 5807) |
| Dùng khi | Hiểu nhanh một khối | Phân tích luồng dữ liệu của cả hệ thống | Mô tả thuật toán, trình tự |

## 9. Ứng dụng
- **Phỏng vấn nghiệp vụ:** hỏi người dùng "Anh/chị nhận gì? Làm gì với nó? Giao kết quả cho ai?". Đó chính là IPO.
- **Kiểm tra độ đầy đủ của yêu cầu:** mỗi chức năng phải có đầu vào lấy từ đâu và đầu ra đi về đâu. Đầu ra không ai nhận là chức năng thừa. Đầu vào không có nguồn là yêu cầu thiếu.
- **Trước khi vẽ DFD:** làm IPO cho từng chức năng chính, rồi nối chúng lại.

## 10. Lỗi thường gặp
- **Viết hành động vào ô đầu ra**, kiểu "Đầu ra: gửi tin nhắn". Đầu ra phải là **danh từ**, tức là thứ được tạo ra ("tin nhắn xác nhận"). Còn **xử lý** mới là **động từ**.
- **Chỉ liệt kê đầu vào và đầu ra từ người dùng**, quên các hệ thống ngoài và lưu trữ.
- **Cố nhồi thứ tự và điều kiện vào IPO.** Đó không phải việc của IPO.
- **Xử lý quá chung chung**, kiểu "xử lý dữ liệu". Hãy nêu **quy tắc biến đổi**: kiểm tra gì, tính gì, quyết định gì.

---
[⬅️ Giao diện](06-giao-dien-interface.md) | [Tiếp: Tổng kết và bài tập ➡️](08-tong-ket-bai-tap.md)
