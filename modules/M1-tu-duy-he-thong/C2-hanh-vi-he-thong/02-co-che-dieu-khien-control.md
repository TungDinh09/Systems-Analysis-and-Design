# Cơ chế điều khiển (Control)

> **M1 · Chương 2 · Khái niệm 2/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Vòng phản hồi](01-vong-phan-hoi-feedback-loop.md)
> [⬅️ Vòng phản hồi](01-vong-phan-hoi-feedback-loop.md) · [➡️ Hệ thống mở và đóng](03-he-thong-mo-dong-open-closed.md)

## 1. Mục tiêu học tập
- Định nghĩa cơ chế điều khiển và bốn phần tử của một vòng điều khiển.
- Phân biệt điều khiển phản hồi (feedback) và điều khiển tiến (feedforward).
- Phân loại kiểm soát phòng ngừa, phát hiện, khắc phục trong hệ thống thông tin.
- Xác định các cơ chế điều khiển trong BankAssist.

## 2. Bối cảnh
Vòng phản hồi có thể tự phát (như vòng xoáy niềm tin của khách). Nhưng trong hệ thống được thiết kế, ta muốn **chủ động** giữ hệ thống trong giới hạn mong muốn: giao dịch không vượt hạn mức, thời gian phản hồi không quá 3 giây, dữ liệu không bị rò rỉ. Đó là việc của **cơ chế điều khiển**. Trong ngân hàng, đây còn là yêu cầu bắt buộc của **kiểm soát nội bộ (internal control)** và kiểm toán.

## 3. Khái niệm cốt lõi
**Cơ chế điều khiển (Control mechanism)** là một phần của hệ thống có nhiệm vụ **so sánh trạng thái thực tế với mục tiêu (chuẩn)** và **tác động để đưa hệ thống về đúng mục tiêu**.

Mọi cơ chế điều khiển đều có bốn phần tử:

| Phần tử | Vai trò | Ví dụ máy điều hòa |
|---|---|---|
| **Chuẩn / Mục tiêu (Standard)** | Trạng thái mong muốn | 25°C |
| **Cảm biến (Sensor)** | Đo trạng thái thực tế | Nhiệt kế |
| **Bộ so sánh (Comparator)** | So thực tế với chuẩn | Mạch so sánh |
| **Bộ tác động (Effector / Actuator)** | Thay đổi hệ thống | Máy nén |

**Mô hình tư duy:** mỗi khi thấy một yêu cầu kiểu "không được vượt quá…", "phải đảm bảo…", hãy hỏi bốn câu: **chuẩn là gì? đo bằng gì? ai so sánh? tác động thế nào?** Thiếu một trong bốn thì đó chỉ là mong muốn, chưa phải kiểm soát.

## 4. Nguyên lý hoạt động
```mermaid
flowchart LR
    STD["Chuẩn<br/>(mục tiêu)"] --> CMP{"Bộ so sánh"}
    SEN["Cảm biến<br/>(đo thực tế)"] --> CMP
    CMP -->|"lệch chuẩn"| EFF["Bộ tác động"]
    EFF --> PRO["Quá trình được điều khiển"]
    PRO --> SEN
```
**Cách đọc:** cảm biến đo quá trình, bộ so sánh đối chiếu với chuẩn; nếu lệch, bộ tác động thay đổi quá trình. Vòng khép kín qua cảm biến chính là một **vòng phản hồi cân bằng** được thiết kế có chủ đích.

**Hai chiến lược điều khiển:**
- **Điều khiển phản hồi (Feedback control):** đo **kết quả** rồi sửa. Phản ứng sau khi sai lệch đã xảy ra.
- **Điều khiển tiến (Feedforward control):** đo **đầu vào / nhiễu** và điều chỉnh **trước** khi kết quả bị ảnh hưởng. Ví dụ: chấm điểm rủi ro **trước** khi gửi lệnh chuyển tiền (FR-09), thay vì đợi khách khiếu nại.

Hệ thống tốt thường **kết hợp cả hai**: feedforward chặn phần lớn sai lệch dự đoán được, feedback bắt phần còn lại.

## 5. Phân loại
Trong hệ thống thông tin và kiểm toán, kiểm soát thường được phân theo **thời điểm tác động**:

| Loại | Mục đích | Ví dụ BankAssist |
|---|---|---|
| **Phòng ngừa (Preventive)** | Ngăn sai sót xảy ra | Kiểm tra hạn mức; yêu cầu OTP; che dữ liệu trước khi gửi LLM (NFR-03) |
| **Phát hiện (Detective)** | Phát hiện sai sót đã xảy ra | Nhật ký kiểm toán; cảnh báo khi tỷ lệ chuyển giao tăng đột biến |
| **Khắc phục (Corrective)** | Sửa hậu quả | Hủy giao dịch khi OTP sai 3 lần (RULE-04); khôi phục bản tài liệu cũ khi bản mới lỗi |

Theo **cách thực hiện**: tự động (phần mềm) và thủ công (con người phê duyệt, rà soát).

## 6. Minh họa: kiểm soát thời gian phản hồi (NFR-01)
| Phần tử | Trong BankAssist |
|---|---|
| Chuẩn | 95% câu trả lời không giao dịch ≤ 3 giây |
| Cảm biến | Đo thời gian mỗi phản hồi (hệ thống con 6 Giám sát) |
| Bộ so sánh | Bảng theo dõi tính phân vị 95 mỗi 5 phút, so với 3 giây |
| Bộ tác động | Tự động mở rộng thêm máy chủ; nếu LLM chậm, chuyển sang câu trả lời ngắn hơn hoặc mô hình dự phòng |

Kiểm soát giao dịch chuyển tiền kết hợp cả ba loại: **phòng ngừa** (hạn mức, OTP, điểm rủi ro – feedforward), **phát hiện** (nhật ký kiểm toán), **khắc phục** (hủy giao dịch, chuyển nhân viên).

## 7. Ứng dụng
- **Biến NFR thành thiết kế:** mỗi yêu cầu phi chức năng cần một cơ chế điều khiển đủ bốn phần tử thì mới đảm bảo được.
- **Thiết kế cho tuân thủ:** kiểm toán viên sẽ hỏi "kiểm soát nào ngăn chặn, phát hiện, khắc phục rủi ro X?".
- **Xác định yêu cầu giám sát:** cảm biến và bộ so sánh trở thành yêu cầu cho hệ thống giám sát.

## 8. So sánh
| | Vòng phản hồi | Cơ chế điều khiển |
|---|---|---|
| Bản chất | Hiện tượng: kết quả ảnh hưởng ngược lại | Thiết kế có chủ đích để giữ mục tiêu |
| Có mục tiêu rõ ràng? | Không nhất thiết | **Luôn có** chuẩn |
| Quan hệ | Khái niệm rộng | Một vòng phản hồi cân bằng được thiết kế |

| | Feedback control | Feedforward control |
|---|---|---|
| Đo gì | Kết quả | Đầu vào, nhiễu |
| Thời điểm | Sau khi lệch | Trước khi lệch |
| Ưu | Bắt được cả sai lệch không lường trước | Ngăn được thiệt hại |
| Nhược | Thiệt hại có thể đã xảy ra | Chỉ xử lý được nhiễu đã biết |

## 9. Lỗi tư duy phổ biến
- **Có chuẩn mà không có cảm biến:** viết "hệ thống phải phản hồi trong 3 giây" nhưng không đo thời gian phản hồi.
- **Có đo mà không có tác động:** bảng theo dõi đỏ rực nhưng không ai và không cơ chế nào phản ứng.
- **Chỉ dùng kiểm soát phát hiện** cho rủi ro tài chính, trong khi lẽ ra cần kiểm soát phòng ngừa.
- **Kiểm soát quá chặt**, làm hỏng trải nghiệm (bắt OTP cả khi tra số dư) – cần cân bằng giữa an toàn và tiện lợi.

## 10. Tóm tắt
- Điều khiển = **chuẩn + cảm biến + bộ so sánh + bộ tác động**.
- **Feedback** sửa sau, **feedforward** chặn trước; nên kết hợp.
- Kiểm soát **phòng ngừa, phát hiện, khắc phục**.
- Mỗi NFR quan trọng cần một cơ chế điều khiển đủ bốn phần tử.

**Kỹ năng thực hành cần đạt:** với một yêu cầu "phải đảm bảo X", chỉ ra đủ bốn phần tử điều khiển và phân loại kiểm soát.

## 11. Kiến thức liên quan
- Tiếp theo: [Hệ thống mở và đóng](03-he-thong-mo-dong-open-closed.md).
- [Yêu cầu phi chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md).
- [Bảng quyết định](../../M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md) – quy tắc của bộ so sánh.
- Nguồn: Kendall & Kendall (2019) ch. 2; Wiener (1948). Xem [references.md](../../../references.md).

---
[⬅️ Vòng phản hồi](01-vong-phan-hoi-feedback-loop.md) · [➡️ Hệ thống mở và đóng](03-he-thong-mo-dong-open-closed.md)
