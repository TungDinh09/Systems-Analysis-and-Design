# Thành phần (Component)

[⬅️ Hệ thống con](02-he-thong-con-subsystem.md) | **3/7** | [Tiếp: Môi trường ➡️](04-moi-truong-environment.md)

**Nhãn:** [Nền tảng] | **Cần biết trước:** [Hệ thống con](02-he-thong-con-subsystem.md)

## 1. Định nghĩa
**Thành phần (Component)** là một phần tử mà ta **quyết định không chia nhỏ thêm ở mức chi tiết đang xét**. Ta coi nó như một **hộp đen (black box)**: biết nó **làm gì** (trách nhiệm), chưa quan tâm nó **làm thế nào** (bên trong).

> **Cảnh báo trùng tên:** từ "Component" còn có **nghĩa hẹp và chuyên biệt** trong **UML Component Diagram** (M7) và **mô hình C4** (M8). Ở đó nó chỉ một khối phần mềm có giao diện rõ ràng, hoặc một nhóm chức năng nằm trong một container. Trong file này, "thành phần" mang nghĩa **chung của lý thuyết hệ thống**.

## 2. Mục đích
Phân rã phải **dừng ở đâu đó**, nếu không bạn sẽ chia mãi đến từng dòng code. Khái niệm thành phần cho bạn một **điểm dừng có chủ đích**: "đến đây là đủ để trả lời câu hỏi hiện tại". Nhờ đó mỗi sơ đồ chỉ giữ **đúng lượng chi tiết cần thiết**.

## 3. Trực giác
Khi lái xe, bạn coi **động cơ** là một thành phần: đạp ga thì xe chạy, vậy là đủ. Thợ sửa xe thì mở động cơ ra, và với họ động cơ là một **hệ thống con** gồm piston, bugi, van…

**Động cơ không đổi, chỉ người nhìn và câu hỏi đổi.**

## 4. Mô hình tư duy
Quay lại búp bê Nga: thành phần là **con búp bê mà bạn quyết định không mở nữa**. Câu hỏi để quyết định:

> "Nếu mở cái này ra, tôi có trả lời câu hỏi hiện tại tốt hơn không?"
> - **Có** → nó là hệ thống con, mở ra.
> - **Không** → nó là thành phần, giữ nguyên là hộp đen.

Vậy "thành phần" hay "hệ thống con" **không phải bản chất của sự vật**. Nó phụ thuộc **mức trừu tượng (level of abstraction)** bạn chọn. Mức trừu tượng sẽ học kỹ ở M2-S1.

## 5. Cấu trúc
Một thành phần được mô tả bằng ba thứ, **không cần** mô tả bên trong:
```
Thành phần
 ├── Tên
 ├── Trách nhiệm (nó làm gì, một câu)
 └── Giao diện (nhận gì vào, trả gì ra)
```

## 6. Ví dụ thực tế: các thành phần trong hệ thống con "Giao dịch"
| Thành phần | Trách nhiệm | Nhận vào | Trả ra |
|---|---|---|---|
| Kiểm tra hạn mức | Xác định giao dịch có vượt hạn mức không | Số tiền, tài khoản | Đạt / không đạt |
| Xác thực OTP | Xác nhận khách thật sự đồng ý giao dịch | Mã OTP khách nhập | Hợp lệ / không hợp lệ |
| Gọi Core Banking | Gửi lệnh tài khoản tới hệ thống lõi | Lệnh chuyển/tra cứu | Kết quả từ Core Banking |

**Tính tương đối trong thực tế:** "Xác thực OTP" là **thành phần** khi ta xem BankAssist ở mức tổng thể. Khi đội bảo mật thiết kế riêng nó (sinh mã, giới hạn số lần thử, thời hạn hiệu lực), nó trở thành một **hệ thống con** cần phân rã tiếp.

## 7. Sơ đồ
```mermaid
flowchart TB
    S["BankAssist"]
    S --> S1["Quản lý hội thoại"]
    S --> S2["Hiểu ngôn ngữ"]
    S --> S3["Tri thức"]
    S --> S4["Giao dịch"]
    S --> S5["Chuyển giao"]
    S --> S6["Giám sát"]
    S4 --> C1["Kiểm tra hạn mức"]
    S4 --> C2["Xác thực OTP"]
    S4 --> C3["Gọi Core Banking"]
```
**Cách đọc:** mũi tên nghĩa là **"gồm có"**. Chỉ hệ thống con "Giao dịch" được mở ra một cấp, để minh họa rằng ta **chỉ mở chỗ cần xem**. Ba khối lá (Kiểm tra hạn mức, Xác thực OTP, Gọi Core Banking) là **thành phần** ở mức chi tiết này. Năm hệ thống con còn lại cũng đang tạm được coi như hộp đen.

## 8. So sánh
| | Hệ thống con | Thành phần | Phần tử (element) |
|---|---|---|---|
| Có đang xem cấu trúc bên trong? | Có | Không (hộp đen) | Không quan trọng |
| Mô tả bằng | Các phần bên trong và liên kết giữa chúng | Tên, trách nhiệm, giao diện | Bất kỳ |
| Tính tương đối | Phụ thuộc mức trừu tượng | Phụ thuộc mức trừu tượng | Là từ chung nhất, bao cả hai |
| Ví dụ | "Giao dịch" khi đang thiết kế giao dịch | "Xác thực OTP" khi nhìn tổng thể | Bất kỳ thứ gì trong hệ thống: người, dữ liệu, quy tắc |

## 9. Ứng dụng
- Khi vẽ sơ đồ cho **lãnh đạo**: dừng sớm, tức là nhiều thành phần lớn.
- Khi vẽ sơ đồ cho **lập trình viên**: mở sâu hơn ở phần họ phụ trách.
- Khi **mua hoặc thuê ngoài**: phần mua sẵn (ví dụ một dịch vụ OCR) nên được coi là thành phần. Ta chỉ cần biết trách nhiệm và giao diện của nó.

## 10. Lỗi thường gặp
- **Nghĩ rằng "thành phần" là cố định.** Cùng một thứ có thể là thành phần ở sơ đồ này và hệ thống con ở sơ đồ khác. Điều đó là bình thường, miễn **mỗi sơ đồ nhất quán một mức**.
- **Trộn mức trong cùng một sơ đồ:** một nhánh dừng ở "Tri thức", nhánh khác đi tận "hàm validate_otp()". Người đọc sẽ không biết đang xem ở độ phóng nào.
- **Mô tả thành phần bằng cách làm thay vì trách nhiệm**, ví dụ "dùng Redis lưu mã". Ở giai đoạn phân tích, hãy viết "**ghi nhớ** mã OTP còn hiệu lực trong 5 phút".
- **Mang nghĩa UML/C4 vào quá sớm.** Ở giai đoạn này, "component" chưa có nghĩa là một khối triển khai phần mềm.

---
[⬅️ Hệ thống con](02-he-thong-con-subsystem.md) | [Tiếp: Môi trường ➡️](04-moi-truong-environment.md)
