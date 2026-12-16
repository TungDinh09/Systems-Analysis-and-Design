# Giao diện (Interface)

[⬅️ Ranh giới](05-ranh-gioi-boundary.md) | **6/7** | [Tiếp: IPO ➡️](07-ipo.md)

**Nhãn:** [Nền tảng] | **Cần biết trước:** [Ranh giới](05-ranh-gioi-boundary.md), [Thành phần](03-thanh-phan-component.md)

## 1. Định nghĩa
**Giao diện (Interface)** là **điểm trên ranh giới** nơi hệ thống trao đổi (dữ liệu, yêu cầu, tín hiệu) với môi trường, hoặc nơi các hệ thống con/thành phần trao đổi với nhau. Một giao diện xác định **cái gì được trao đổi, theo chiều nào, theo quy ước nào**, và **giấu đi** cách mỗi bên làm việc bên trong.

## 2. Mục đích
- **Cho phép hai bên làm việc độc lập.** Miễn giữ đúng giao diện, mỗi bên tự do thay đổi bên trong.
- **Là nơi tập trung rủi ro tích hợp.** Phần lớn lỗi khi ghép hệ thống xảy ra ở chỗ hai bên hiểu giao diện khác nhau.
- **Là đối tượng của hợp đồng.** Với hệ thống ngoài, giao diện là thứ duy nhất ta có thể **thỏa thuận**, vì ta không kiểm soát được bên trong họ.

## 3. Trực giác
Hãy nghĩ tới **ổ cắm điện**. Bạn không cần biết nhà máy điện hoạt động thế nào, chỉ cần phích cắm đúng chuẩn, đúng điện áp. Nhà máy có thể đổi từ than sang điện mặt trời mà bạn không phải thay ấm siêu tốc. Ổ cắm chính là **giao diện**: một quy ước đứng giữa hai thế giới độc lập.

## 4. Mô hình tư duy
Hình dung mỗi giao diện là **một cánh cửa trên bức tường ranh giới**. Với mỗi cánh cửa, có năm câu hỏi:
1. **Ai** ở hai bên cửa?
2. **Cái gì** đi qua?
3. **Chiều nào:** vào, ra hay cả hai?
4. **Theo quy ước nào:** định dạng, giao thức, kênh?
5. **Khi cửa kẹt thì sao:** lỗi, hết thời gian chờ, bên kia không phản hồi?

Câu 5 là câu người mới hay quên nhất, và cũng là câu gây nhiều sự cố nhất.

## 5. Cấu trúc
Ở mức nền tảng, một giao diện được mô tả bằng:
```
Giao diện
 ├── Hai bên tham gia      (hệ thống ↔ tác nhân ngoài, hoặc hệ thống con ↔ hệ thống con)
 ├── Nội dung trao đổi     (dữ liệu / yêu cầu / sự kiện)
 ├── Chiều                 (vào / ra / hai chiều)
 ├── Quy ước               (giao diện người dùng, API, file, tin nhắn…)
 └── Xử lý khi lỗi         (thử lại, báo lỗi, chuyển hướng)
```
Chi tiết kỹ thuật như giao thức hay định dạng API thuộc giai đoạn **thiết kế** (M8). Ở giai đoạn phân tích, chỉ cần ba dòng đầu và dòng cuối.

## 6. Ví dụ thực tế: các giao diện của BankAssist
| Giao diện | Hai bên | Nội dung | Chiều | Loại | Khi lỗi |
|---|---|---|---|---|---|
| Chat | Khách hàng ↔ BankAssist | Câu hỏi, câu trả lời, mã OTP | Hai chiều | Giao diện người dùng | Hiển thị thông báo, cho thử lại |
| Tài khoản | BankAssist ↔ Core Banking | Truy vấn số dư/lịch sử, lệnh chuyển tiền | Hai chiều | API | Không trả số dư cũ; báo "tạm thời không tra được" |
| Thẻ | BankAssist → Hệ thống quản lý thẻ | Lệnh khóa/mở thẻ | Ra (kèm kết quả trả về) | API | Chuyển ngay cho nhân viên vì khóa thẻ là việc khẩn |
| OTP | BankAssist → Cổng OTP/SMS | Yêu cầu gửi mã | Ra | API | Cho gửi lại sau 60 giây |
| LLM | BankAssist ↔ Nhà cung cấp LLM | Prompt (đã che dữ liệu nhạy cảm), kết quả | Hai chiều | API | Dùng câu trả lời mặc định hoặc chuyển cho nhân viên |
| Chuyển giao | BankAssist → Nền tảng tổng đài | Hội thoại và bản tóm tắt | Ra | API | Xếp hàng chờ, báo khách thời gian chờ |

Ngoài ra còn có **giao diện nội bộ** giữa các hệ thống con, ví dụ "Hiểu ngôn ngữ" trao cho "Giao dịch" một bộ gồm {ý định, số tiền, người nhận}.

## 7. Sơ đồ
```mermaid
flowchart LR
    subgraph RG["Ranh giới BankAssist"]
        GD["Giao dịch"]
    end
    CB["Core Banking"]
    GD -->|"1. truy vấn số dư (tài khoản)"| CB
    CB -->|"2. số dư khả dụng, hạn mức"| GD
    GD -->|"3. lệnh chuyển tiền"| CB
    CB -->|"4. kết quả: thành công hoặc mã lỗi"| GD
```
**Cách đọc:** sơ đồ phóng to **một** giao diện, giao diện Tài khoản. Mỗi mũi tên là một nội dung trao đổi, chiều mũi tên là chiều đi. Các con số chỉ để dễ gọi tên; **sơ đồ này không đảm bảo thứ tự thời gian**. Muốn thể hiện thứ tự chặt chẽ, ta dùng **UML Sequence Diagram** (M7-S2).

## 8. So sánh
| | Giao diện (interface) | Giao diện người dùng (UI) | API |
|---|---|---|---|
| Phạm vi | Khái niệm chung nhất | Một **loại** giao diện, dành cho con người | Một **loại** giao diện, dành cho phần mềm |
| Ở giai đoạn | Phân tích và thiết kế | Thiết kế (màn hình, luồng) | Thiết kế và hiện thực |
| Ví dụ | "BankAssist trao đổi số dư với Core Banking" | Cửa sổ chat trong app | Điểm cuối `GET /accounts/{id}/balance` |

Như vậy, **mọi UI và API đều là interface, nhưng interface không chỉ là UI**. Người mới hay hiểu "giao diện" chỉ là màn hình.

So với **ranh giới**: ranh giới là bức tường, giao diện là cánh cửa trên tường. Có ranh giới mới xác định được giao diện.

## 9. Ứng dụng
- **Sau khi vẽ ranh giới:** liệt kê ngay mọi giao diện. Đây là danh sách việc cần thỏa thuận với các đội và đối tác khác.
- **Khi đánh giá rủi ro dự án:** đếm số giao diện với hệ thống ngoài. Càng nhiều giao diện thì rủi ro tích hợp càng cao.
- **Khi chia việc cho nhiều nhóm:** thống nhất giao diện **trước**, sau đó mỗi nhóm làm song song.

## 10. Lỗi thường gặp
- **Hiểu "giao diện" chỉ là màn hình.** Quên các giao diện máy với máy, vốn chiếm phần lớn trong BankAssist.
- **Vẽ ranh giới mà không liệt kê giao diện.** Như vậy là bỏ lỡ phần giá trị nhất của việc vẽ ranh giới.
- **Chỉ mô tả luồng thành công**, quên "khi cửa kẹt thì sao".
- **Để lộ chi tiết bên trong qua giao diện**, ví dụ bắt bên gọi phải biết cấu trúc bảng dữ liệu của mình. Khi đó hai bên không còn thay đổi độc lập được nữa. Đây là dấu hiệu **phụ thuộc chặt (tight coupling)**, sẽ học ở M2-S1.

---
[⬅️ Ranh giới](05-ranh-gioi-boundary.md) | [Tiếp: IPO ➡️](07-ipo.md)
