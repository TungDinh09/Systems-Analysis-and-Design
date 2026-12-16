# Sơ đồ đối tượng (Object Diagram)

> **M7 · Chương 1 · Khái niệm 3/8** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Class Diagram](02-class-diagram.md)
> [⬅️ Class Diagram](02-class-diagram.md) · [➡️ Component Diagram](04-component-diagram.md)

## 1. Mục tiêu học tập
- Định nghĩa Object Diagram và quan hệ với Class Diagram.
- Đọc ký pháp đối tượng, giá trị thuộc tính, liên kết.
- Dùng Object Diagram để kiểm tra bội số và minh họa tình huống.

## 2. Bối cảnh
Class Diagram nói về **mọi** khả năng; đôi khi khó hình dung một tình huống cụ thể. Object Diagram là "ảnh chụp" tại một thời điểm, giúp kiểm tra mô hình lớp bằng ví dụ thật – rất hữu ích khi trao đổi với bên nghiệp vụ hoặc khi bội số gây tranh cãi.

## 3. Khái niệm cốt lõi
**Biểu diễn:** các **đối tượng** (thể hiện của lớp), **giá trị thuộc tính** của chúng và **liên kết (link)** giữa chúng **tại một thời điểm**.
**Mục đích:** minh họa, kiểm tra Class Diagram, làm dữ liệu mẫu cho kiểm thử.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Đối tượng | Hộp với tên **gạch chân**: `tênĐốiTượng : TênLớp` (có thể bỏ tên hoặc bỏ lớp) |
| Giá trị thuộc tính | `thuộcTính = giáTrị` |
| Liên kết (link) | Đường liền – thể hiện của association |

## 4. Nguyên lý hoạt động
- Mỗi liên kết phải là thể hiện của một association có trong Class Diagram.
- Số liên kết phải **thỏa bội số** – nếu một ảnh chụp hợp lý vi phạm bội số, Class Diagram sai.

## 5. Phân loại cách dùng
| Cách dùng | Ví dụ |
|---|---|
| Minh họa tình huống | Trạng thái khi khách nhập sai OTP lần 1 |
| Phản ví dụ | Chứng minh bội số quá chặt |
| Dữ liệu kiểm thử | Thiết lập điều kiện đầu cho ca kiểm thử |

## 6. Minh họa: ảnh chụp lúc khách nhập sai OTP lần đầu (UC-04)
```mermaid
flowchart LR
    C["<u>c9 : Customer</u><br/>coreBankingRef = 'CB-0091'"]
    V["<u>conv1 : Conversation</u><br/>status = Active"]
    B["<u>lan : Beneficiary</u><br/>bankCode = 'VBA'<br/>accountName = 'NGUYEN THI LAN'"]
    T["<u>req1 : TransferRequest</u><br/>status = AwaitingOtp<br/>amount = 2.000.000<br/>riskScore = 20"]
    O["<u>otp1 : OtpChallenge</u><br/>failedAttempts = 1<br/>expiresAt = 10:05"]
    C --- V
    C --- B
    V --- T
    T --- B
    T --- O
```
**Cách đọc:** mỗi hộp là một đối tượng – tên gạch chân dạng `tên : Lớp`, bên dưới là giá trị thuộc tính tại thời điểm chụp; mỗi đường là một liên kết. Mermaid không có Object Diagram riêng nên dùng hộp xấp xỉ. Ảnh chụp này thỏa mọi bội số trong [Class Diagram](02-class-diagram.md).

**Thử phản ví dụ:** khách hết hạn OTP, yêu cầu gửi lại mã → `req1` có **hai** `OtpChallenge` (`otp1` Expired, `otp2` Issued). Bội số `1 *-- 0..*` cho phép ✓. Nếu ai đó vẽ bội số `1 -- 0..1` thì phản ví dụ này cho thấy mô hình sai (và gợi câu hỏi "có cho gửi lại OTP không?" đã nêu ở [flowchart](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/02-flowchart.md)).

## 7. Ứng dụng
- Giải thích mô hình lớp phức tạp cho bên nghiệp vụ.
- Kiểm tra bội số bằng ví dụ biên.
- Mô tả dữ liệu đầu vào ca kiểm thử.

## 8. So sánh
| | Class Diagram | Object Diagram |
|---|---|---|
| Biểu diễn | Kiểu (mọi khả năng) | Thể hiện (một thời điểm) |
| Tên | Không gạch chân | Gạch chân |
| Quan hệ | Association | Link |
| Giá trị | Kiểu, mặc định | Giá trị cụ thể |

## 9. Lỗi tư duy phổ biến
- **Quên gạch chân** – không phân biệt được với lớp.
- **Vẽ liên kết không có association tương ứng.**
- **Dùng Object Diagram để mô tả hành vi theo thời gian** – nên dùng Sequence hoặc State Machine.

## 10. Tóm tắt
- Object Diagram: ảnh chụp đối tượng, giá trị, liên kết tại một thời điểm.
- Dùng để minh họa, kiểm tra bội số bằng phản ví dụ, mô tả dữ liệu kiểm thử.
- Ít dùng trong thực tế, nhưng rất hiệu quả khi bội số gây tranh cãi.

**Kỹ năng thực hành cần đạt:** vẽ một ảnh chụp đối tượng cho một tình huống và dùng nó để kiểm tra bội số của Class Diagram.

## 11. Kiến thức liên quan
- Tiếp theo: [Component Diagram](04-component-diagram.md).
- Nguồn: OMG (2017). *UML 2.5.1* §9.8 (Instances); Fowler (2003) ch. 6.

---
[⬅️ Class Diagram](02-class-diagram.md) · [➡️ Component Diagram](04-component-diagram.md)
