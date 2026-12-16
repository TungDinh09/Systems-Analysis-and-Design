# Sơ đồ giao tiếp (Communication Diagram)

> **M7 · Chương 3 · Khái niệm 2/4** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Sequence Diagram](01-sequence-diagram.md)
> [⬅️ Sequence Diagram](01-sequence-diagram.md) · [➡️ Interaction Overview Diagram](03-interaction-overview-diagram.md)

## 1. Mục tiêu học tập
- Đọc ký pháp Communication Diagram: lifeline, liên kết, thông điệp đánh số.
- Chuyển đổi qua lại giữa Sequence và Communication Diagram.
- Biết khi nào Communication Diagram có lợi hơn.

## 2. Bối cảnh
Trong UML 1.x, sơ đồ này gọi là **Collaboration Diagram**; UML 2 đổi tên thành Communication Diagram. Nó chứa cùng thông tin với Sequence Diagram đơn giản, nhưng bố cục theo **cấu trúc liên kết** thay vì theo thời gian – giúp thấy **ai nối với ai**.

## 3. Khái niệm cốt lõi
**Biểu diễn:** các **lifeline**, các **liên kết** giữa chúng, và **thông điệp đánh số thứ tự** chạy dọc liên kết.
**Mục đích:** cho thấy cộng tác giữa đối tượng với nhấn mạnh vào cấu trúc kết nối.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Lifeline | Hộp `tên : Kiểu` |
| Liên kết | Đường liền giữa hai lifeline |
| Thông điệp | Mũi tên nhỏ cạnh liên kết, nhãn `số: tênThôngĐiệp(tham số)` |
| Số thứ tự lồng | `1`, `1.1`, `1.2`, `2` – 1.1 xảy ra trong khi xử lý 1 |

## 4. Nguyên lý hoạt động
- Thứ tự thời gian chỉ được biểu diễn bằng **số**; đánh số lồng (Dewey) cho thấy lời gọi lồng.
- Mọi thông điệp phải đi dọc một **liên kết** có thật → sơ đồ làm lộ các kết nối không mong muốn.

## 5. Phân loại
| Dạng | Ghi chú |
|---|---|
| Đánh số phẳng | 1, 2, 3 – đơn giản |
| Đánh số lồng | 1, 1.1, 1.2 – thể hiện lời gọi lồng |
| Có điều kiện/lặp | `1 [điều kiện]: …`, `1 *[với mỗi thẻ]: …` |

## 6. Minh họa: UC-05 khóa thẻ
```mermaid
flowchart LR
    KH["khách : Khách hàng"]
    AB[":Assistant Backend"]
    TS[":Transaction Service"]
    TH[":Hệ thống thẻ"]
    MB[":Message Broker"]
    KH ---|"1: khóaThẻ() →<br/>3: chọnThẻ(cardRef) →"| AB
    AB ---|"1.1: lấyDanhSáchThẻ() →<br/>3.1: khóa(cardRef) →"| TS
    TS ---|"1.1.1: getCards() →<br/>3.1.1: lock(cardRef) →"| TH
    TS ---|"3.1.2: CardLocked →"| MB
    AB ---|"← 2: hiểnThịDanhSách()<br/>← 4: thôngBáoĐãKhóa()"| KH
```
**Cách đọc:** mỗi hộp là một lifeline; mỗi đường là một **liên kết**; nhãn ghi các thông điệp đi dọc liên kết đó, mũi tên → / ← chỉ hướng (UML chuẩn vẽ mũi tên nhỏ cạnh đường – Mermaid xấp xỉ bằng ký tự trong nhãn). Đọc theo số: 1 → 1.1 → 1.1.1 → 2 → 3 → 3.1 → 3.1.1 → 3.1.2 → 4. Số lồng 3.1.1 nghĩa là lời gọi khóa thẻ xảy ra **trong khi** xử lý 3.1. Không có OTP (RULE-05).

**Nhìn vào cấu trúc:** chỉ Transaction Service có liên kết tới Hệ thống thẻ – điều này nhìn thấy ngay trên Communication Diagram, khó thấy hơn trên Sequence Diagram dài.

## 7. Ứng dụng
- Phác thảo cộng tác trên bảng trắng (dễ vẽ, dễ thêm đối tượng).
- Kiểm tra cấu trúc liên kết của thiết kế.
- Giáo trình mẫu thiết kế (GRASP của Larman dùng nhiều).

## 8. So sánh
| | Communication | Sequence |
|---|---|---|
| Trục chính | Không gian (cấu trúc) | Thời gian |
| Thứ tự | Số thứ tự | Vị trí dọc |
| Fragment alt/loop | Hạn chế | Đầy đủ |
| Dễ vẽ tay | Có | Kém hơn khi nhiều lifeline |

## 9. Lỗi tư duy phổ biến
- **Thông điệp không có liên kết tương ứng.**
- **Đánh số sai lồng** – mất nghĩa lời gọi lồng.
- **Dùng cho kịch bản nhiều nhánh** – nên dùng Sequence.

## 10. Tóm tắt
- Communication Diagram: lifeline, liên kết, thông điệp đánh số (có lồng).
- Tương đương ngữ nghĩa với Sequence đơn giản, nhưng nhấn mạnh cấu trúc kết nối.
- Ít dùng; hữu ích cho phác thảo và kiểm tra liên kết.

**Kỹ năng thực hành cần đạt:** chuyển một Sequence Diagram đơn giản thành Communication Diagram với đánh số lồng đúng.

## 11. Kiến thức liên quan
- Tiếp theo: [Interaction Overview Diagram](03-interaction-overview-diagram.md).
- Nguồn: OMG (2017). *UML 2.5.1* §17.9; Larman (2004) ch. 15.

---
[⬅️ Sequence Diagram](01-sequence-diagram.md) · [➡️ Interaction Overview Diagram](03-interaction-overview-diagram.md)
