# Sơ đồ phân cấp module (Hierarchy Chart / Structure Chart)

> **M2 · Chương 2 · Khái niệm 4/5** · Nhãn: **[Mở rộng]** · Cần đọc trước: [FDD](03-fdd.md), [Coupling](../C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md)
> [⬅️ FDD](03-fdd.md) · [➡️ WBS](05-wbs.md)

## 1. Mục tiêu học tập
- Hiểu hierarchy chart là sơ đồ **thiết kế chương trình**, khác với FDD là sơ đồ **phân tích chức năng**.
- Đọc được structure chart: module, quan hệ gọi, cặp dữ liệu và cờ điều khiển truyền qua.
- Dùng sơ đồ để phát hiện coupling điều khiển.

## 2. Bối cảnh
Trong thiết kế có cấu trúc (Structured Design – Yourdon & Constantine, 1979), sau khi phân tích bằng DFD, người thiết kế cần quyết định **chương trình được chia thành những module nào và module nào gọi module nào**. Hierarchy chart (còn gọi là *HIPO hierarchy chart* của IBM) và **structure chart** ra đời cho việc này. Ngày nay, trong phát triển hướng đối tượng, vai trò này phần lớn được thay bằng UML Package/Component/Class Diagram, nhưng hierarchy chart vẫn xuất hiện trong nhiều giáo trình và trong thiết kế chương trình thủ tục.

## 3. Khái niệm cốt lõi
- **Hierarchy chart (Sơ đồ phân cấp):** cây các **module chương trình**, trong đó quan hệ cha – con nghĩa là "**module cha gọi (điều khiển) module con**".
- **Structure chart (Sơ đồ cấu trúc)** là dạng chi tiết hơn: thêm ký hiệu **dữ liệu** và **cờ điều khiển** được truyền giữa các module khi gọi.

**Hình ảnh trực giác:** sơ đồ chỉ huy của một đội: đội trưởng giao việc cho các tổ trưởng, tổ trưởng giao cho từng người. Mỗi lần giao việc kèm theo "tài liệu" (dữ liệu) và có thể kèm "hiệu lệnh" (cờ điều khiển).

## 4. Nguyên lý hoạt động
**Ký hiệu structure chart:**
| Ký hiệu | Ý nghĩa |
|---|---|
| Hình chữ nhật | Module |
| Đường nối cha → con | Cha gọi con |
| Mũi tên nhỏ có **vòng tròn rỗng** ở đuôi | **Cặp dữ liệu (data couple)** được truyền |
| Mũi tên nhỏ có **vòng tròn đặc** ở đuôi | **Cờ điều khiển (control flag)** được truyền |
| Hình thoi ở chân đường gọi | Gọi có điều kiện |
| Mũi tên cong quanh các đường gọi | Gọi lặp |

Module ở trên **điều phối**, module ở dưới **thực thi**. Một thiết kế tốt có module trên cùng mỏng (chỉ điều phối) và các module lá có kết dính chức năng.

## 5. Phân loại
| Loại | Chi tiết |
|---|---|
| Hierarchy chart | Chỉ cây module và quan hệ gọi |
| Structure chart | Thêm dữ liệu, cờ điều khiển, điều kiện, vòng lặp |
| Sơ đồ HIPO (Hierarchy + Input-Process-Output) | Hierarchy chart kèm bảng IPO cho từng module |

## 6. Minh họa: module xử lý chuyển tiền (thiết kế thủ tục)
```mermaid
flowchart TB
    M["Xử lý chuyển tiền"]
    M -->|"dữ liệu: yêu cầu chuyển"| A["Tra người nhận"]
    M -->|"dữ liệu: số tiền, tài khoản"| B["Kiểm tra hạn mức"]
    M -->|"dữ liệu: giao dịch"| C["Lấy điểm rủi ro"]
    M -->|"dữ liệu: mã OTP"| D["Xác thực OTP"]
    M -->|"dữ liệu: lệnh chuyển"| E["Gửi lệnh Core Banking"]
    D -->|"dữ liệu: mã băm"| D1["So khớp mã"]
    D -->|"dữ liệu: thời điểm phát hành"| D2["Kiểm tra hạn"]
```
**Cách đọc:** mỗi đường là một lời gọi từ cha xuống con; nhãn ghi dữ liệu truyền đi (Mermaid không vẽ được vòng tròn rỗng/đặc của ký pháp gốc, nên dùng nhãn chữ). Module trên cùng chỉ điều phối; các module lá mỗi cái làm một việc.

**Phát hiện coupling điều khiển:** nếu thấy nhãn kiểu "cờ: bỏ qua OTP" truyền vào "Xác thực OTP", đó là [coupling điều khiển](../C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md) – cần thiết kế lại.

## 7. Ứng dụng
- **Thiết kế chương trình thủ tục** hoặc script lớn.
- **Tài liệu hóa mã cũ (legacy)** để hiểu module nào gọi module nào.
- **Đánh giá coupling** bằng cách đếm dữ liệu và cờ trên mỗi đường gọi.

## 8. So sánh
| | FDD | Hierarchy / Structure Chart |
|---|---|---|
| Giai đoạn | Phân tích | Thiết kế |
| Nút | Chức năng nghiệp vụ | Module chương trình |
| Quan hệ | "Gồm có" | "Gọi / điều khiển" |
| Có dữ liệu truyền? | Không | Có (structure chart) |
| Thay thế hiện đại | — | UML Component, Package, Sequence Diagram |

## 9. Lỗi tư duy phổ biến
- **Dùng FDD và hierarchy chart như một.** Cây chức năng nghiệp vụ không nhất thiết trùng cây module chương trình.
- **Nghĩ hierarchy chart thể hiện thứ tự gọi.** Thứ tự từ trái sang phải chỉ là quy ước trình bày, không đảm bảo.

## 10. Tóm tắt
- Hierarchy chart: cây **module** với quan hệ **gọi**; structure chart thêm **dữ liệu** và **cờ điều khiển**.
- Thuộc giai đoạn **thiết kế**, trường phái có cấu trúc.
- Hữu ích để phát hiện coupling điều khiển.

**Kỹ năng thực hành cần đạt:** đọc một structure chart và chỉ ra module nào có coupling điều khiển.

## 11. Kiến thức liên quan
- Tiếp theo: [WBS](05-wbs.md).
- [UML Component Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md), [Package Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/05-package-diagram.md).
- Nguồn: Yourdon & Constantine (1979); Kendall & Kendall (2019).

---
[⬅️ FDD](03-fdd.md) · [➡️ WBS](05-wbs.md)
