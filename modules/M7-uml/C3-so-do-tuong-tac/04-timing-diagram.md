# Sơ đồ thời gian (Timing Diagram)

> **M7 · Chương 3 · Khái niệm 4/4** · Nhãn: **[Mở rộng]** · Cần đọc trước: [State Machine Diagram](../C2-so-do-hanh-vi/03-state-machine-diagram.md), [Sequence Diagram](01-sequence-diagram.md)
> [⬅️ Interaction Overview Diagram](03-interaction-overview-diagram.md) · [➡️ Module 8](../../M8-kien-truc/README.md)

## 1. Mục tiêu học tập
- Đọc Timing Diagram: trục thời gian, đường trạng thái theo thời gian của mỗi lifeline, ràng buộc thời gian.
- Biết khi nào ràng buộc thời gian quan trọng đến mức cần sơ đồ riêng.

## 2. Bối cảnh
Sequence Diagram cho biết **thứ tự** nhưng không cho biết **bao lâu**. Trong hệ thống nhúng, viễn thông, và cả nghiệp vụ có hạn giờ (OTP hết hạn sau 5 phút, timeout gọi Core Banking), câu hỏi "trạng thái nào kéo dài bao lâu, và có vi phạm ràng buộc thời gian không" cần một sơ đồ riêng. Timing Diagram mượn ý tưởng từ biểu đồ dạng sóng trong kỹ thuật điện tử.

## 3. Khái niệm cốt lõi
**Biểu diễn:** **trạng thái của một hoặc nhiều lifeline thay đổi theo trục thời gian ngang**, cùng các **ràng buộc thời gian** (time constraint, duration constraint).
**Mục đích:** phân tích hành vi có ràng buộc thời gian chặt.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Trục thời gian | Ngang, từ trái sang phải, có vạch đơn vị |
| Lifeline | Dải ngang; tên ở bên trái |
| Đường trạng thái (state timeline) | Đường bậc thang: mức cao/thấp tương ứng trạng thái |
| Dạng gọn (value lifeline) | Dải hình lục giác, tên trạng thái ghi bên trong |
| Ràng buộc thời lượng | `{d ≤ 5 phút}` giữa hai vạch |
| Thông điệp | Mũi tên giữa các lifeline tại thời điểm xảy ra |

## 4. Nguyên lý hoạt động
- Mỗi lifeline tại mỗi thời điểm ở **đúng một** trạng thái (lấy từ State Machine của nó).
- Thông điệp giữa các lifeline gây chuyển trạng thái tại thời điểm cụ thể.
- Ràng buộc thời gian được kiểm tra bằng mắt: khoảng nào vượt giới hạn?

## 5. Phân loại
| Dạng | Khi dùng |
|---|---|
| Đường trạng thái (state/condition timeline) | Ít trạng thái, muốn thấy rõ chuyển mức |
| Giá trị (value lifeline, dạng gọn) | Nhiều trạng thái/giá trị |

## 6. Minh họa: một giao dịch chuyển tiền theo thời gian
Mermaid không có Timing Diagram. Sơ đồ dưới **xấp xỉ dạng gọn** bằng biểu đồ Gantt: mỗi section là một lifeline, mỗi thanh là một trạng thái và độ dài của nó.
```mermaid
gantt
    title Giao dịch chuyển tiền – trạng thái theo thời gian (phút:giây)
    dateFormat mm:ss
    axisFormat %M:%S
    section TransactionRequest
    Draft            :a1, 00:00, 20s
    RiskChecking     :a2, after a1, 2s
    AwaitingOtp      :a3, after a2, 98s
    Submitted        :a4, after a3, 3s
    Completed        :milestone, a5, after a4, 0s
    section OtpChallenge
    Issued           :b1, after a2, 98s
    Verified         :milestone, b2, after b1, 0s
    section Ràng buộc
    OTP hết hạn ≤ 5 phút      :crit, c1, after a2, 300s
    Core Banking timeout ≤ 10s :crit, c2, after a3, 10s
```
**Cách đọc:** trục ngang là thời gian tính từ lúc khách bắt đầu. TransactionRequest ở `Draft` 20 giây (khách xác nhận), `RiskChecking` 2 giây, `AwaitingOtp` 98 giây rồi `Submitted` 3 giây và tới `Completed` (mốc hình thoi). OtpChallenge sinh ra đúng lúc vào `AwaitingOtp` và chuyển `Verified` khi OTP đúng. Dải "Ràng buộc" (màu đỏ) là **ràng buộc thời lượng**: thanh OTP dài 5 phút – nếu `AwaitingOtp` vượt quá thanh này thì OTP hết hạn (chuyển `Expired`, xem [State Machine](../C2-so-do-hanh-vi/03-state-machine-diagram.md)); thanh Core Banking 10 giây (giá trị minh họa) – `Submitted` 3 giây nằm trong giới hạn. Trong ký pháp UML chuẩn, ràng buộc viết `{d ≤ 5 phút}` trên một mũi tên hai đầu thay vì thanh riêng.

**Phát hiện nhờ sơ đồ:** NFR-01 (≤ 3 giây) **không áp dụng** cho toàn bộ giao dịch vì khách cần thời gian nhập OTP – yêu cầu chỉ áp dụng cho câu trả lời **không giao dịch**; nhưng từng bước hệ thống (RiskChecking 2 giây) vẫn nên có ngân sách thời gian riêng.

## 7. Ứng dụng
- Hệ thống nhúng, giao thức truyền thông.
- Nghiệp vụ có hạn giờ: OTP, phiên đăng nhập, giữ chỗ.
- Phân bổ ngân sách thời gian phản hồi giữa các thành phần.

## 8. So sánh
| | Timing | Sequence | State Machine |
|---|---|---|---|
| Trục chính | Thời gian thực | Thứ tự | Không có thời gian |
| Thấy thời lượng | Có | Không (trừ chú thích) | Chỉ qua `after(…)` |
| Số lifeline | Ít | Nhiều | Một |

## 9. Lỗi tư duy phổ biến
- **Dùng cho hệ thống không có ràng buộc thời gian** – không thêm thông tin.
- **Trạng thái không khớp State Machine.**
- **Nhầm thời lượng minh họa với cam kết** – số liệu cần ghi rõ là đo được hay giả định.

## 10. Tóm tắt
- Timing Diagram: trạng thái của lifeline theo trục thời gian, kèm ràng buộc thời gian.
- Hai dạng: đường trạng thái và dạng gọn.
- Ít dùng trong hệ thống thông tin; hữu ích khi có hạn giờ (OTP, timeout).

**Kỹ năng thực hành cần đạt:** vẽ Timing Diagram dạng gọn cho hai lifeline có ràng buộc thời lượng, và chỉ ra ràng buộc nào có nguy cơ bị vi phạm.

## 11. Kiến thức liên quan
- [Yêu cầu phi chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md) (thời gian phản hồi).
- Tiếp theo: [Module 8 – Kiến trúc](../../M8-kien-truc/README.md).
- Nguồn: OMG (2017). *UML 2.5.1* §17.11.

---
[⬅️ Interaction Overview Diagram](03-interaction-overview-diagram.md) · [➡️ Module 8](../../M8-kien-truc/README.md)
