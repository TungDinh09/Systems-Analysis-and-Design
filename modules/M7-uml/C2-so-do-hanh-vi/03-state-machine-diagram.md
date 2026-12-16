# Sơ đồ máy trạng thái (State Machine Diagram)

> **M7 · Chương 2 · Khái niệm 3/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Class Diagram](../C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md), [Dữ liệu và quy trình](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/03-du-lieu-va-quy-trinh.md)
> [⬅️ Activity Diagram](02-activity-diagram.md) · [➡️ Chương 3](../C3-so-do-tuong-tac/00-tong-quan.md)

## 1. Mục tiêu học tập
- Đọc ký pháp trạng thái, chuyển trạng thái `sự kiện [điều kiện] / hành động`.
- Dùng trạng thái hợp thành, hành động entry/exit, sự kiện thời gian.
- Vẽ State Machine cho một thực thể có vòng đời phức tạp.

## 2. Bối cảnh
Nhiều lỗi nghiêm trọng trong hệ thống giao dịch là lỗi **trạng thái**: gửi lệnh hai lần, chấp nhận OTP sau khi đã hủy, khóa thẻ đã bị khóa. Máy trạng thái hữu hạn (finite state machine) là công cụ toán học lâu đời; UML áp dụng ký pháp **statechart** của David Harel (1987), bổ sung trạng thái lồng và song song.

## 3. Khái niệm cốt lõi
**Biểu diễn:** các **trạng thái** mà một đối tượng (hoặc hệ thống) có thể ở, và các **chuyển trạng thái** được kích hoạt bởi **sự kiện**, có thể kèm **điều kiện canh** và **hành động**.
**Mục đích:** đặc tả vòng đời thực thể, hành vi phản ứng theo sự kiện, giao thức sử dụng.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Trạng thái | Chữ nhật bo góc, tên |
| Trạng thái đầu / cuối | Chấm đen / chấm đen trong vòng |
| Chuyển trạng thái | Mũi tên, nhãn `sự kiện [điều kiện] / hành động` |
| Hành động trong trạng thái | `entry /`, `do /`, `exit /` |
| Trạng thái hợp thành | Trạng thái chứa máy trạng thái con |
| Sự kiện thời gian | `after(5 phút)`, `when(điều kiện)` |
| Choice | Hình thoi – rẽ nhánh theo điều kiện |

## 4. Nguyên lý hoạt động
- Tại mỗi thời điểm, đối tượng ở **một** trạng thái (trong mỗi vùng).
- Sự kiện xảy ra → nếu có chuyển khớp và điều kiện đúng → thực hiện exit, hành động chuyển, entry trạng thái mới.
- Sự kiện không có chuyển khớp ở trạng thái hiện tại → **bị bỏ qua** (hoặc lỗi, tùy thiết kế) – đây là cách sơ đồ chặn các thao tác không hợp lệ.

## 5. Phân loại
| Loại | Mục đích |
|---|---|
| Behavioral state machine | Hành vi của đối tượng – phổ biến nhất |
| Protocol state machine [Mở rộng] | Trình tự gọi thao tác hợp lệ của một giao diện |

## 6. Minh họa: vòng đời `TransactionRequest`
```mermaid
stateDiagram-v2
    [*] --> Draft : tạo yêu cầu
    Draft --> Cancelled : khách hủy
    Draft --> RiskChecking : xác nhận [chuyển tiền] / gọi Fraud Detection
    Draft --> Submitted : xác nhận [khóa thẻ] / gửi lệnh khóa
    Draft --> AwaitingOtp : xác nhận [mở khóa thẻ] / phát hành OTP
    RiskChecking --> Rejected : nhận điểm [điểm ≥ 80] / chuyển giao
    RiskChecking --> AwaitingOtp : nhận điểm [điểm < 80] / phát hành OTP
    state AwaitingOtp {
        [*] --> WaitingCode
        WaitingCode --> WaitingCode : mã sai [lần sai < 3]
    }
    AwaitingOtp --> Submitted : mã đúng / gửi lệnh
    AwaitingOtp --> Cancelled : mã sai [lần thứ 3]
    AwaitingOtp --> Cancelled : after(5 phút)
    Submitted --> Completed : kết quả thành công / thông báo, ghi kiểm toán
    Submitted --> Failed : kết quả lỗi / thông báo, đề nghị chuyển giao
    Completed --> [*]
    Failed --> [*]
    Rejected --> [*]
    Cancelled --> [*]
```
**Cách đọc:** mỗi hộp là một trạng thái trong [sổ đăng ký](../../../case-study/bankassist.md) mục 9; nhãn mũi tên theo dạng `sự kiện [điều kiện] / hành động`. `AwaitingOtp` là **trạng thái hợp thành** chứa vòng nhập mã; `after(5 phút)` là **sự kiện thời gian** (RULE-04). Ba nhánh ra từ `Draft` theo loại yêu cầu thể hiện RULE-05 (khóa thẻ không OTP, mở khóa cần OTP) – đây là các chuyển trạng thái được bổ sung sau [kiểm tra nhất quán ở M6](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/03-du-lieu-va-quy-trinh.md). Ngưỡng RULE-02 (xác nhận lại người nhận) là hành động trong luồng hội thoại trước khi phát hành OTP, không phải trạng thái riêng.

**Giá trị phát hiện lỗi:** sự kiện "mã đúng" đến khi đối tượng đang ở `Cancelled` (khách nhập mã sau 5 phút) → không có chuyển khớp → **bị bỏ qua**, lệnh không được gửi. Lập trình theo đúng máy trạng thái này chặn được lỗi "chấp nhận OTP đã hết hạn".

## 7. Ứng dụng
- Đặc tả vòng đời thực thể quan trọng (`TransactionRequest`, `Conversation`, `OtpChallenge`).
- Thiết kế logic phản ứng sự kiện; hiện thực bằng mẫu State hoặc thư viện máy trạng thái.
- Sinh ca kiểm thử: mỗi chuyển trạng thái, và các **sự kiện không hợp lệ** ở mỗi trạng thái.

## 8. So sánh
| | State Machine | Activity |
|---|---|---|
| Nút biểu diễn | **Trạng thái** (đối tượng đang ở đâu) | **Hành động** (việc gì đang làm) |
| Kích hoạt | Sự kiện | Hoàn thành bước trước |
| Phạm vi | Thường một đối tượng | Một quy trình |

## 9. Lỗi tư duy phổ biến
- **Đặt tên trạng thái là động từ** ("Kiểm tra rủi ro") – trạng thái là tình trạng ("Đang kiểm tra rủi ro" – `RiskChecking`).
- **Thiếu chuyển cho ngoại lệ, hết giờ.**
- **Trạng thái không có lối ra** (trừ trạng thái cuối).
- **Vẽ Activity rồi gọi là State Machine.**

## 10. Tóm tắt
- State Machine: trạng thái, chuyển `sự kiện [điều kiện] / hành động`, trạng thái hợp thành, sự kiện thời gian.
- Mỗi lúc một trạng thái; sự kiện không khớp bị bỏ qua → chặn thao tác không hợp lệ.
- Dùng cho vòng đời thực thể và hành vi phản ứng sự kiện.

**Kỹ năng thực hành cần đạt:** vẽ State Machine cho một thực thể, đủ ngoại lệ và hết giờ, và liệt kê sự kiện không hợp lệ ở mỗi trạng thái.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 3 – Sơ đồ tương tác](../C3-so-do-tuong-tac/00-tong-quan.md).
- [Timing Diagram](../C3-so-do-tuong-tac/04-timing-diagram.md) – trạng thái theo trục thời gian.
- Nguồn: OMG (2017). *UML 2.5.1* §14; Harel, D. (1987). Statecharts: A visual formalism for complex systems. *Science of Computer Programming*, 8(3).

---
[⬅️ Activity Diagram](02-activity-diagram.md) · [➡️ Chương 3](../C3-so-do-tuong-tac/00-tong-quan.md)
