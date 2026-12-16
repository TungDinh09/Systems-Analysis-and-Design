# Sơ đồ ca sử dụng (Use Case Diagram)

> **M7 · Chương 2 · Khái niệm 1/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Use case (đặc tả)](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Activity Diagram](02-activity-diagram.md)

## 1. Mục tiêu học tập
- Đọc và vẽ ký pháp Use Case Diagram: tác nhân, use case, ranh giới hệ thống.
- Dùng đúng association, include, extend, generalization.
- Hiểu sơ đồ là **bản đồ phạm vi**, còn chi tiết nằm ở đặc tả văn bản.

## 2. Bối cảnh
[M4](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md) đã dạy cách **viết** use case. Use Case Diagram là hình ảnh tổng quan: một trang cho thấy **ai** dùng hệ thống để **đạt những mục tiêu gì** – rất hiệu quả trong các buổi thống nhất phạm vi.

## 3. Khái niệm cốt lõi
**Biểu diễn:** các **tác nhân**, các **use case** của hệ thống, và **quan hệ** giữa chúng, trong **ranh giới hệ thống**.
**Mục đích:** thống nhất phạm vi chức năng, xác định tác nhân, tổ chức yêu cầu.

**Phần tử và ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Tác nhân (Actor) | Hình người que (hoặc hộp «actor» cho hệ thống) |
| Use case | Hình elip, tên động từ + danh từ |
| Ranh giới hệ thống (subject) | Hình chữ nhật bao các use case, tên hệ thống |

## 4. Nguyên lý hoạt động: các quan hệ
| Quan hệ | Ký pháp | Ý nghĩa |
|---|---|---|
| Association | Đường liền tác nhân – use case | Tác nhân tham gia use case |
| **«include»** | Mũi tên nét đứt từ use case gốc **tới** use case được bao gồm | Gốc **luôn** thực hiện phần được bao gồm (tái sử dụng hành vi chung) |
| **«extend»** | Mũi tên nét đứt từ use case mở rộng **tới** use case gốc | Hành vi mở rộng **có điều kiện** chen vào gốc tại điểm mở rộng |
| Generalization | Tam giác rỗng | Tác nhân/use case con là loại đặc biệt của cha |

Mẹo nhớ hướng mũi tên: mũi tên chỉ về phía **use case "biết" về cái kia** – gốc biết mình include ai; phần mở rộng biết mình extend ai (gốc không cần biết).

## 5. Phân loại tác nhân
| Loại | BankAssist |
|---|---|
| Tác nhân chính (khởi xướng) | Khách hàng (EX-01), Biên tập viên tri thức (EX-03) |
| Tác nhân phụ (hệ thống gọi tới) | Core Banking (EX-04), Hệ thống thẻ (EX-05), Cổng OTP (EX-06), Chống gian lận (EX-07), Nền tảng tổng đài (EX-09) |
| Tác nhân thời gian [Mở rộng] | "Đồng hồ" kích hoạt use case định kỳ (ví dụ đóng phiên hết hạn sau 15 phút) |

## 6. Minh họa: Use Case Diagram BankAssist
```mermaid
flowchart LR
    KH(["👤 Khách hàng"])
    BT(["👤 Biên tập viên<br/>tri thức"])
    subgraph SYS["BankAssist"]
        U1(["UC-01 Hỏi đáp chính sách"])
        U2(["UC-02 Tra cứu số dư"])
        U3(["UC-03 Tra cứu lịch sử GD"])
        U4(["UC-04 Chuyển tiền"])
        U5(["UC-05 Khóa thẻ"])
        U6(["UC-06 Mở khóa thẻ"])
        U7(["UC-07 Chuyển giao nhân viên"])
        U8(["UC-08 Đánh giá hội thoại"])
        U9(["UC-09 Cập nhật kho tri thức"])
        U10(["UC-10 Xác thực OTP"])
        U11(["UC-11 Quản lý danh bạ"])
    end
    CB["«actor»<br/>Core Banking"]
    TH["«actor»<br/>Hệ thống thẻ"]
    OTP["«actor»<br/>Cổng OTP"]
    FD["«actor»<br/>Chống gian lận"]
    CC["«actor»<br/>Nền tảng tổng đài"]
    KH --- U1 & U2 & U3 & U4 & U5 & U6 & U7 & U8 & U11
    BT --- U9
    U4 -.->|"«include»"| U10
    U6 -.->|"«include»"| U10
    U11 -.->|"«extend»<br/>sau chuyển tiền<br/>tới người nhận mới"| U4
    U2 --- CB
    U3 --- CB
    U4 --- CB
    U4 --- FD
    U10 --- OTP
    U5 --- TH
    U6 --- TH
    U7 --- CC
```
**Cách đọc:** hình người là tác nhân chính bên trái; hộp «actor» bên phải là tác nhân phụ (hệ thống ngoài); các elip trong khung "BankAssist" là use case; đường liền là association; mũi tên nét đứt «include» đi **từ** UC-04, UC-06 **tới** UC-10 (luôn xác thực OTP); «extend» đi **từ** UC-11 **tới** UC-04 (luồng thay thế 8a: gợi ý lưu người nhận). Mermaid xấp xỉ: elip bằng khối bo tròn, hình người bằng biểu tượng. Tác nhân và use case khớp [sổ đăng ký](../../../case-study/bankassist.md) mục 3 và 5; Nhân viên CSKH (EX-02) không xuất hiện vì tương tác qua Nền tảng tổng đài; LLM Provider không được vẽ vì là chi tiết hiện thực bên trong, không phải bên muốn đạt mục tiêu – một lựa chọn phổ biến (một số tác giả vẫn vẽ hệ thống ngoài được gọi).

## 7. Ứng dụng
- Thống nhất phạm vi với bên liên quan (cùng Context Diagram).
- Tổ chức backlog, RTM theo use case.
- Lập kế hoạch phát hành theo nhóm use case.

## 8. So sánh
| | Use Case Diagram | Context Diagram | Đặc tả use case |
|---|---|---|---|
| Cho thấy | Mục tiêu người dùng trong hệ thống | Luồng dữ liệu với bên ngoài | Chi tiết tương tác |
| Bên trong hệ thống | Các use case | Một tiến trình | Các bước |
| Giá trị | Bản đồ phạm vi | Ranh giới, giao diện | Yêu cầu chi tiết |

## 9. Lỗi tư duy phổ biến
- **Dùng include/extend để phân rã chức năng** thành cây – biến sơ đồ thành FDD.
- **Ngược chiều mũi tên extend.**
- **Use case là bước giao diện** ("Nhấn nút Gửi").
- **Vẽ sơ đồ mà không viết đặc tả** – sơ đồ một mình gần như không mang yêu cầu.
- **Nối hai tác nhân trực tiếp.**

## 10. Tóm tắt
- Use Case Diagram: tác nhân, use case, ranh giới; association, include, extend, generalization.
- Include: luôn thực hiện; extend: có điều kiện, mũi tên từ phần mở rộng tới gốc.
- Là bản đồ phạm vi; giá trị chính nằm ở đặc tả văn bản.

**Kỹ năng thực hành cần đạt:** vẽ Use Case Diagram đúng chiều include/extend và giải thích lựa chọn tác nhân.

## 11. Kiến thức liên quan
- Tiếp theo: [Activity Diagram](02-activity-diagram.md).
- [Use case (đặc tả)](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md), [Context Diagram](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md).
- Nguồn: OMG (2017). *UML 2.5.1* §18; Cockburn (2001); Bittner, K. & Spence, I. (2003). *Use Case Modeling*. Addison-Wesley.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Activity Diagram](02-activity-diagram.md)
