# Hệ thống con (Subsystem)

> **M1 · Chương 1 · Khái niệm 2/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống](01-he-thong-system.md)
> [⬅️ Hệ thống](01-he-thong-system.md) · [➡️ Thành phần](03-thanh-phan-component.md)

## 1. Mục tiêu học tập
- Định nghĩa hệ thống con và nhận ra nó vẫn là một hệ thống hoàn chỉnh.
- Hiểu tính lồng nhau (hierarchy) của hệ thống.
- Nêu ba điều kiện của một cách chia hệ thống con tốt.
- Chia BankAssist thành các hệ thống con cấp 1.

## 2. Bối cảnh
Con người chỉ giữ được vài nhóm thông tin trong trí nhớ làm việc cùng lúc. Một hệ thống như BankAssist có hàng trăm phần tử, không ai nhìn hết được trong một lần. Từ lâu, kỹ thuật và quản lý đã giải quyết vấn đề này bằng cách **chia hệ thống lớn thành các hệ thống nhỏ hơn**, mỗi phần đủ nhỏ để một người hoặc một nhóm hiểu trọn vẹn.

## 3. Khái niệm cốt lõi
**Hệ thống con (Subsystem)** là một phần của hệ thống lớn, và **bản thân nó cũng là một hệ thống**: có phần tử, liên kết và **mục đích riêng**. Mục đích riêng đó phải **phục vụ mục đích của hệ thống lớn**.

**Hình ảnh trực giác – búp bê Nga (Matryoshka):**
- Ngân hàng là một hệ thống.
- BankAssist là một hệ thống con của ngân hàng.
- "Giao dịch" là một hệ thống con của BankAssist.

Mỗi con búp bê bên trong **vẫn là một con búp bê hoàn chỉnh**, không phải một mảnh vỡ. Đó là điểm phân biệt hệ thống con với một "mảnh" bất kỳ: nó **tự có mục đích**.

**Mô hình tư duy – Google Maps:** ở mức quốc gia, Hà Nội là một chấm. Phóng to, Hà Nội thành một hệ thống gồm các quận, mỗi quận là một hệ thống con. Mỗi lần phóng to, bạn **mở một hệ thống con** và thấy cấu trúc bên trong. Bạn **chỉ phóng to chỗ cần xem**.

## 4. Nguyên lý hoạt động
**Tính phân cấp (Hierarchy):** hệ thống được tổ chức thành nhiều tầng, tầng trên chứa tầng dưới.
```
Hệ thống
 ├── Hệ thống con 1   (mục đích riêng 1, phục vụ mục đích chung)
 │    └── ... (có thể chứa các hệ thống con nhỏ hơn)
 └── Hệ thống con 2   (mục đích riêng 2, phục vụ mục đích chung)
```

**Ba điều kiện của một cách chia tốt:**
1. **Đủ:** ghép tất cả hệ thống con lại phải đạt được mục đích chung. Không có chức năng nào "rơi" vào khoảng trống giữa các hệ thống con.
2. **Không chồng lấn:** mỗi trách nhiệm có **một chủ duy nhất**.
3. **Liên kết rõ:** các hệ thống con trao đổi qua [giao diện](06-giao-dien-interface.md) được xác định, không "thò tay" vào bên trong nhau.

Ba điều kiện này về sau được chính thức hóa thành các nguyên lý **phân rã**, **độ kết dính (cohesion)** và **độ phụ thuộc (coupling)** ở [M2](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/00-tong-quan.md).

## 5. Phân loại
Hệ thống con có thể được chia theo nhiều tiêu chí. Ở giai đoạn phân tích, tiêu chí đầu tiên luôn là **chức năng**:

| Tiêu chí chia | Ví dụ trong BankAssist | Khi nào dùng |
|---|---|---|
| Theo **chức năng / trách nhiệm** | Hội thoại, Hiểu ngôn ngữ, Giao dịch | Giai đoạn phân tích (mặc định) |
| Theo **nhóm người dùng** | Phần cho khách hàng, phần cho biên tập viên | Khi các nhóm người dùng có nhu cầu rất khác nhau |
| Theo **tầng kỹ thuật** | Giao diện, xử lý nghiệp vụ, dữ liệu | Giai đoạn thiết kế kiến trúc ([kiến trúc phân tầng](../../M8-kien-truc/C2-kieu-kien-truc/01-layered.md)) |
| Theo **vị trí triển khai** | Phần ở vùng DMZ, phần ở vùng bảo mật cao | Giai đoạn thiết kế triển khai |

## 6. Minh họa: BankAssist chia một cấp
| Hệ thống con | Mục đích riêng | Phục vụ mục đích chung thế nào |
|---|---|---|
| 1 Quản lý hội thoại | Nhận, lưu và duy trì ngữ cảnh cuộc trò chuyện | Khách không phải nhắc lại thông tin |
| 2 Hiểu ngôn ngữ | Biến câu nói tự nhiên thành ý định và tham số | Hiểu đúng thì mới làm đúng |
| 3 Tri thức | Trả lời câu hỏi chính sách có căn cứ | Giải quyết nhóm câu hỏi lặp lại lớn nhất |
| 4 Giao dịch | Thực hiện an toàn các thao tác tài khoản và thẻ | Giải quyết yêu cầu "làm giúp tôi" |
| 5 Chuyển giao | Chuyển hội thoại sang nhân viên | Xử lý ca vượt khả năng mà khách không phải kể lại |
| 6 Giám sát | Ghi vết, đo lường, thu phản hồi | Chứng minh an toàn và đo được việc giảm tải tổng đài |

```mermaid
flowchart TB
    S["0 BankAssist"]
    S --> S1["1 Quản lý hội thoại"]
    S --> S2["2 Hiểu ngôn ngữ"]
    S --> S3["3 Tri thức"]
    S --> S4["4 Giao dịch"]
    S --> S5["5 Chuyển giao"]
    S --> S6["6 Giám sát"]
```
**Cách đọc:** sơ đồ cây; mũi tên nghĩa là **"gồm có"**, không phải luồng dữ liệu hay thứ tự thực hiện. Đây là tiền thân của [sơ đồ phân rã chức năng (FDD)](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md).

**Kiểm tra ba điều kiện:**
- *Đủ?* Có ai lo cập nhật tài liệu tri thức không? Có: thuộc 3 Tri thức (3.3). Có ai lo che dữ liệu trước khi gửi LLM? Có: 2 Hiểu ngôn ngữ (2.3).
- *Chồng lấn?* "Kiểm tra hạn mức" chỉ nằm trong 4 Giao dịch, không nằm trong 2 Hiểu ngôn ngữ.
- *Liên kết rõ?* 2 Hiểu ngôn ngữ trao cho 4 Giao dịch một bộ {ý định, số tiền, người nhận}, không trao câu nói gốc.

## 7. Ứng dụng
- **Khi hệ thống quá lớn để nói trong một hơi:** chia thành khoảng **5–9 hệ thống con** ở cấp đầu tiên. Ít hơn thì chưa giúp gì, nhiều hơn thì lại khó nhìn.
- **Khi phân công nhóm:** mỗi nhóm sở hữu một hoặc vài hệ thống con.
- **Khi ước lượng và lập kế hoạch:** ước lượng theo từng hệ thống con.
- **Khi đàm phán phạm vi:** dễ nói "giai đoạn 1 làm hệ thống con 1–4, giai đoạn 2 làm 5–6".

## 8. So sánh
| | Hệ thống | Hệ thống con | Một "mảnh" bất kỳ |
|---|---|---|---|
| Có phần tử, liên kết, mục đích riêng? | Có | Có | Không nhất thiết |
| Có hệ thống lớn hơn chứa nó? | Có thể có | **Luôn có** | — |
| Ví dụ | BankAssist | 4 Giao dịch | "Tất cả các file Python" |

Hệ thống và hệ thống con **là cùng một loại thứ**. Gọi tên nào chỉ phụ thuộc vào tầng bạn đang đứng: BankAssist là "hệ thống" với đội dự án, nhưng là "hệ thống con" khi ban giám đốc nhìn toàn ngân hàng.

Khái niệm dễ nhầm nhất là [Thành phần](03-thanh-phan-component.md). So sánh chi tiết nằm ở chương đó.

## 9. Lỗi tư duy phổ biến
- **Chia theo công nghệ thay vì theo mục đích**, ví dụ "phần Python", "phần React". Cách chia đó không cho biết hệ thống làm gì.
- **Chia quá sâu quá sớm**, vẽ ngay đến từng hàm. Kết quả là mất bức tranh tổng thể.
- **Chồng lấn trách nhiệm:** hai hệ thống con cùng kiểm tra hạn mức, dẫn tới hai kết quả khác nhau.
- **Chia xong mà không kiểm tra ngược** xem các phần ghép lại có đủ không.

## 10. Tóm tắt
- Hệ thống con là một phần của hệ thống lớn và **cũng là một hệ thống**, có mục đích riêng phục vụ mục đích chung.
- Hệ thống có tính **phân cấp**, lồng nhau nhiều tầng.
- Cách chia tốt: **đủ, không chồng lấn, liên kết rõ**.
- Ở giai đoạn phân tích, chia theo **chức năng**.

**Kỹ năng thực hành cần đạt:** chia một hệ thống thành 5–9 hệ thống con, mỗi cái có mục đích riêng một câu, và tự kiểm tra ba điều kiện.

## 11. Kiến thức liên quan
- Tiếp theo: [Thành phần](03-thanh-phan-component.md) – điểm dừng của việc chia.
- [Phân rã chức năng và phân rã phân cấp](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/04-phan-ra-chuc-nang-phan-cap.md) – kỹ thuật chia một cách có phương pháp.
- [Độ kết dính](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/07-do-ket-dinh-cohesion.md), [Độ phụ thuộc](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md) – thước đo chất lượng của cách chia.
- [Kiến trúc chức năng](../../M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md) – hệ thống con trở thành khối kiến trúc.

---
[⬅️ Hệ thống](01-he-thong-system.md) · [➡️ Thành phần](03-thanh-phan-component.md)
