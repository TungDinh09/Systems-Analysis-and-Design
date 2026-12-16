# Truy vết xuyên mô hình (Cross-model Traceability)

> **M9 · Chương 1 · Khái niệm 2/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [RTM](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md), [Chuỗi phân tích](01-chuoi-phan-tich.md)
> [⬅️ Chuỗi phân tích](01-chuoi-phan-tich.md) · [➡️ Kiểm tra nhất quán](03-kiem-tra-nhat-quan.md)

## 1. Mục tiêu học tập
- Mở rộng RTM thành mạng truy vết giữa mọi loại mô hình.
- Xác định "khóa nối" giữa từng cặp mô hình.
- Dùng truy vết để phân tích tác động của một thay đổi qua toàn bộ mô hình.

## 2. Bối cảnh
RTM ở M4 nối **yêu cầu** với sản phẩm. Nhưng các mô hình cũng nối **với nhau**: process DFD ↔ chức năng FDD ↔ container; kho dữ liệu ↔ thực thể ↔ lớp. Nếu không nắm các mối nối này, sửa một mô hình sẽ làm mô hình khác lệch mà không ai biết.

## 3. Khái niệm cốt lõi
**Truy vết xuyên mô hình:** khả năng đi từ một phần tử của mô hình này tới **các phần tử tương ứng** ở mô hình khác, nhờ **mã định danh chung** và **quy tắc ánh xạ** đã thỏa thuận.

**Khóa nối (trace key)** giữa các cặp mô hình trong BankAssist:
| Từ | Tới | Khóa nối |
|---|---|---|
| BR | FR | Cột "Truy vết về" của FR |
| FR | Use case | Cột "FR liên quan" của UC |
| Chức năng FDD | Process DFD | Số hiệu: chức năng 1…6 ↔ P1…P7 |
| Kho dữ liệu D | Thực thể ERD | Bảng 7.2 sổ đăng ký |
| Thực thể ERD | Lớp UML | Cùng tên tiếng Anh (`TransactionRequest`) |
| Trạng thái | Thuộc tính | Thuộc tính `status` của thực thể |
| Process / chức năng | Container | Bảng ánh xạ mục 11 sổ đăng ký |
| NFR, CON | ADR | Mục "Bối cảnh" của ADR |
| Use case | Ca kiểm thử | Mã `TC-UCxx-nn` |

## 4. Nguyên lý hoạt động
- **Một nguồn sự thật cho mã định danh:** [sổ đăng ký case study](../../../case-study/bankassist.md) đóng vai trò này; mọi mô hình dùng đúng mã ở đó.
- **Truy vết hai chiều:** xuôi (yêu cầu → hiện thực: đã làm đủ chưa?) và ngược (hiện thực → yêu cầu: có gì thừa, có gì không lý do?).
- **Phân tích tác động:** từ phần tử thay đổi, đi theo mọi khóa nối để liệt kê phần tử bị ảnh hưởng.

## 5. Phân loại liên kết
| Loại | Ví dụ |
|---|---|
| Dẫn xuất (derives) | BR-03 → FR-09 |
| Hiện thực (realizes) | P5 → CT-03 |
| Tinh chỉnh (refines) | P5 → 5.1…5.5 (DFD mức 1) |
| Biểu diễn cùng khái niệm (same-as) | Thực thể `OtpChallenge` ↔ lớp `OtpChallenge` |
| Kiểm chứng (verifies) | TC-UC04-03 → FR-09, RULE-02 |

## 6. Minh họa: phân tích tác động khi đổi RULE-04 (OTP hết hạn 5 phút → 3 phút)
```mermaid
flowchart LR
    R["RULE-04<br/>OTP 5 → 3 phút"] --> FR["FR-08 OTP"]
    FR --> UC["UC-10 Xác thực OTP"]
    UC --> P["P5 → 5.3 Xác thực OTP"]
    P --> E["Thực thể OtpChallenge<br/>(expiresAt)"]
    E --> SM["State Machine<br/>after(5 phút) → after(3 phút)"]
    SM --> TM["Timing Diagram<br/>ràng buộc thời lượng"]
    P --> CT["CT-03 Transaction Service"]
    UC --> TC["TC-UC10-xx<br/>ca hết hạn"]
    R --> DT["Flowchart, BPMN chi tiết (M5)"]
```
**Cách đọc:** bắt đầu từ quy tắc thay đổi, đi theo khóa nối tới mọi mô hình bị ảnh hưởng. Kết quả: 1 FR, 1 use case, 1 tiến trình con, 1 thực thể, 2 sơ đồ hành vi, 1 container, các ca kiểm thử hết hạn, và các sơ đồ quy trình M5 có ghi thời hạn OTP (flowchart, BPMN chi tiết). **Không** ảnh hưởng: ERD (không đổi cấu trúc), C4, triển khai. Danh sách này là phạm vi sửa và kiểm thử lại.

## 7. Ứng dụng
- Quản lý thay đổi yêu cầu và ước lượng chi phí thay đổi.
- Kiểm toán tuân thủ: chứng minh mỗi quy định (BR-04) có kiểm soát và ca kiểm thử.
- Đầu vào cho [kiểm tra nhất quán](03-kiem-tra-nhat-quan.md).

## 8. So sánh
| | RTM (M4) | Truy vết xuyên mô hình |
|---|---|---|
| Trục chính | Yêu cầu | Mọi phần tử mô hình |
| Hình dạng | Bảng | Mạng (đồ thị) |
| Câu hỏi | Yêu cầu đã phủ chưa? | Đổi X thì những gì đổi theo? |

## 9. Lỗi tư duy phổ biến
- **Đặt tên khác nhau cho cùng khái niệm** ở các mô hình (`Giao dịch` trong DFD, `Transfer` trong Class) → mất khóa nối.
- **Truy vết chỉ trong đầu một người.**
- **Duy trì liên kết quá chi tiết** – tập trung vào liên kết dùng cho phân tích tác động thật sự.

## 10. Tóm tắt
- Truy vết xuyên mô hình nối mọi mô hình qua mã định danh chung và quy tắc ánh xạ.
- Các loại liên kết: dẫn xuất, hiện thực, tinh chỉnh, cùng khái niệm, kiểm chứng.
- Dùng chính để phân tích tác động thay đổi.

**Kỹ năng thực hành cần đạt:** từ một thay đổi quy tắc nghiệp vụ, lập danh sách đầy đủ phần tử bị ảnh hưởng qua mọi mô hình và những mô hình không bị ảnh hưởng.

## 11. Kiến thức liên quan
- Tiếp theo: [Kiểm tra nhất quán](03-kiem-tra-nhat-quan.md).
- [Bảng truy vết tổng hợp BankAssist](../C2-bankassist-dau-cuoi/05-bang-truy-vet-tong-hop.md).
- Nguồn: Gotel & Finkelstein (1994); ISO/IEC/IEEE 29148:2018 §6.6; IIBA (2015). *BABOK v3* §5.1.

---
[⬅️ Chuỗi phân tích](01-chuoi-phan-tich.md) · [➡️ Kiểm tra nhất quán](03-kiem-tra-nhat-quan.md)
