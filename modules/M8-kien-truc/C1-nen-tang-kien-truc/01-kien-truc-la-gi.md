# Kiến trúc hệ thống là gì (Software / System Architecture)

> **M8 · Chương 1 · Khái niệm 1/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Thành phần](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/03-thanh-phan-component.md), [Tính module](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/06-tinh-module-modularity.md), [Yêu cầu phi chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md)

## 1. Mục tiêu học tập
- Phát biểu định nghĩa kiến trúc theo chuẩn ISO/IEC/IEEE 42010 và theo Bass, Clements, Kazman.
- Giải thích vì sao thuộc tính chất lượng (quality attribute) là động lực chính của kiến trúc.
- Phân biệt kiến trúc với sơ đồ kiến trúc, và khái niệm góc nhìn (view, viewpoint).

## 2. Bối cảnh
Ở M2 bạn đã phân rã BankAssist thành hệ thống con; ở M7 bạn đã vẽ Component và Deployment Diagram. Nhưng **vì sao** Transaction Service tách riêng còn Knowledge lại nằm chung trong Assistant Backend? Những quyết định như vậy rất **tốn kém để thay đổi** về sau và quyết định hệ thống có đạt NFR-01 (≤ 3 giây), NFR-02 (99,9%) hay không. Tập hợp các quyết định đó là kiến trúc.

## 3. Khái niệm cốt lõi
**Định nghĩa (ISO/IEC/IEEE 42010:2022, diễn ý):** kiến trúc là **các khái niệm hoặc thuộc tính nền tảng** của một hệ thống trong môi trường của nó, thể hiện qua **các phần tử, các quan hệ** giữa chúng, và **các nguyên tắc** chi phối thiết kế và tiến hóa của hệ thống.

**Định nghĩa (Bass, Clements & Kazman, 2021):** kiến trúc phần mềm là **tập các cấu trúc** cần thiết để lập luận về hệ thống, gồm **phần tử phần mềm, quan hệ** giữa chúng, và **thuộc tính** của cả hai.

**Các khái niệm đi kèm:**
| Thuật ngữ | Nghĩa |
|---|---|
| Thuộc tính chất lượng (quality attribute) | Đặc tính đo được như hiệu năng, khả dụng, bảo mật, khả năng sửa đổi – chính là NFR |
| Quyết định kiến trúc (architectural decision) | Lựa chọn khó đảo ngược, ảnh hưởng nhiều phần hệ thống |
| Góc nhìn (viewpoint) | Quy ước cách nhìn hệ thống cho một nhóm mối quan tâm (ví dụ: góc nhìn triển khai) |
| Khung nhìn (view) | Sản phẩm cụ thể áp dụng một viewpoint lên hệ thống (ví dụ: sơ đồ triển khai BankAssist) |
| Mô tả kiến trúc (architecture description) | Tập các view, quyết định, lý do – kiến trúc **được ghi lại** |

## 4. Nguyên lý hoạt động
- **Chức năng hiếm khi quyết định kiến trúc**: hầu như kiến trúc nào cũng làm được "chuyển tiền". Điều phân biệt các kiến trúc là **thuộc tính chất lượng** – chuyển tiền an toàn, nhanh, khả dụng ra sao.
- **Mọi kiến trúc là đánh đổi (trade-off):** tách dịch vụ tăng cô lập bảo mật nhưng thêm độ trễ mạng và độ phức tạp vận hành.
- **Mọi hệ thống đều có kiến trúc**, dù có ghi lại hay không; khác biệt là kiến trúc **có chủ đích** hay **ngẫu nhiên**.
- **Không một sơ đồ nào là "kiến trúc"**: cần nhiều view cho nhiều bên liên quan (mô hình 4+1 của Kruchten: logic, tiến trình, phát triển, vật lý + kịch bản).

## 5. Phân loại
| Phạm vi | Quan tâm | Ví dụ BankAssist |
|---|---|---|
| Kiến trúc doanh nghiệp (enterprise) | Nhiều hệ thống, năng lực tổ chức | BankAssist nằm cạnh Core Banking, tổng đài… |
| Kiến trúc giải pháp (solution) | Một giải pháp cho một bài toán nghiệp vụ | BankAssist và các tích hợp |
| Kiến trúc phần mềm (software) | Cấu trúc bên trong một hệ thống phần mềm | Module trong Assistant Backend |
| Kiến trúc hạ tầng (infrastructure) | Máy chủ, mạng, vùng bảo mật | DMZ, vùng ứng dụng, vùng bảo mật cao |

## 6. Minh họa: từ thuộc tính chất lượng đến quyết định
```mermaid
flowchart LR
    Q1["NFR-03 che dữ liệu<br/>BR-03 không tăng gian lận"] --> D1["ADR-01: tách<br/>Transaction Service"]
    Q2["CON-04 ra mắt 6 tháng<br/>đội nhỏ"] --> D2["ADR-01: Assistant Backend<br/>là modular monolith"]
    Q3["NFR-01 ≤ 3 giây"] --> D3["ADR-02: kiểm toán<br/>bất đồng bộ qua sự kiện"]
    Q4["NFR-08 truy vết nguồn<br/>tài liệu đổi thường xuyên"] --> D4["ADR-03: RAG +<br/>Vector Store"]
    D1 --> T1["Đánh đổi: thêm lời gọi mạng,<br/>vận hành 2 hệ thống"]
    D3 --> T2["Đánh đổi: nhất quán cuối cùng<br/>(eventual consistency)"]
```
**Cách đọc:** cột trái là thuộc tính chất lượng/ràng buộc (động lực); cột giữa là quyết định kiến trúc; cột phải là cái giá phải trả. "Nhất quán cuối cùng" (eventual consistency) nghĩa là nhật ký kiểm toán có thể ghi trễ vài trăm mili-giây so với giao dịch.

## 7. Ứng dụng
- Định hướng thiết kế cho đội phát triển; chia việc theo ranh giới kiến trúc.
- Đánh giá sớm khả năng đạt NFR trước khi viết mã.
- Giao tiếp với bên liên quan: ATTT (SH-08) đọc view triển khai, đội CNTT (SH-06) đọc view tích hợp.

## 8. So sánh
| | Kiến trúc | Thiết kế chi tiết | Sơ đồ kiến trúc |
|---|---|---|---|
| Là gì | Quyết định nền tảng | Quyết định cục bộ | Một view của kiến trúc |
| Chi phí thay đổi | Cao | Thấp – trung bình | — |
| Xem thêm | Khái niệm này | [Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md) | [C4](../C3-c4-va-trien-khai/01-tong-quan-c4.md) |

## 9. Lỗi tư duy phổ biến
- **"Kiến trúc là sơ đồ hộp và mũi tên"** – sơ đồ không có lý do là trang trí.
- **Chọn kiến trúc theo mốt** (microservices vì "ai cũng dùng") thay vì theo thuộc tính chất lượng.
- **Bỏ qua NFR khi thiết kế** – rồi phát hiện ở kiểm thử hiệu năng, quá muộn.
- **Một kiến trúc "tốt nhất"** – chỉ có kiến trúc phù hợp với bộ đánh đổi cụ thể.

## 10. Tóm tắt
- Kiến trúc = phần tử, quan hệ, thuộc tính và nguyên tắc nền tảng; khó thay đổi.
- Thuộc tính chất lượng (NFR) là động lực chính; mọi quyết định là đánh đổi.
- Kiến trúc được mô tả bằng nhiều view theo nhiều viewpoint.

**Kỹ năng thực hành cần đạt:** với một hệ thống, nêu được 3 thuộc tính chất lượng chi phối kiến trúc, quyết định tương ứng và đánh đổi của mỗi quyết định.

## 11. Kiến thức liên quan
- Tiếp theo: [Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md).
- [Chọn kiến trúc và ADR](../C2-kieu-kien-truc/07-chon-kien-truc-adr.md).
- Nguồn: ISO/IEC/IEEE 42010:2022; Bass, Clements & Kazman (2021) ch. 1–3; Kruchten, P. (1995). The 4+1 View Model of Architecture. *IEEE Software*, 12(6).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md)
