# Hệ thống con (Subsystem)

[⬅️ Hệ thống](01-he-thong-system.md) | **2/7** | [Tiếp: Thành phần ➡️](03-thanh-phan-component.md)

**Nhãn:** [Nền tảng] | **Cần biết trước:** [Hệ thống](01-he-thong-system.md)

## 1. Định nghĩa
**Hệ thống con (Subsystem)** là một phần của hệ thống lớn, và **bản thân nó cũng là một hệ thống**. Nghĩa là nó có đủ ba yếu tố: phần tử, liên kết, mục đích riêng. Mục đích riêng của hệ thống con phải **phục vụ mục đích của hệ thống lớn**.

## 2. Mục đích
Bộ não con người chỉ theo dõi được vài nhóm thông tin cùng lúc. Chia hệ thống thành các hệ thống con giúp ta:
- **Hiểu từng phần** mà không phải nhìn toàn bộ cùng lúc.
- **Phân công** cho từng nhóm phát triển.
- **Thay đổi một phần** mà ít ảnh hưởng phần khác.

## 3. Trực giác
Hệ thống lồng nhau giống **búp bê Nga (Matryoshka)**:
- Ngân hàng là một hệ thống.
- BankAssist là một hệ thống con của ngân hàng.
- "Giao dịch" lại là hệ thống con của BankAssist.

Mỗi con búp bê bên trong **vẫn là một con búp bê hoàn chỉnh**, chứ không phải một mảnh vỡ. Đó là điểm phân biệt hệ thống con với một "mảnh" bất kỳ: nó **tự có mục đích**.

## 4. Mô hình tư duy
Hãy nghĩ tới **Google Maps**:
- Ở mức quốc gia, "Hà Nội" chỉ là một chấm.
- Phóng to lên, Hà Nội thành một hệ thống gồm các quận. Mỗi quận là một hệ thống con.
- Phóng tiếp, mỗi quận lại gồm các phường, các con đường.

Mỗi lần phóng to, bạn **mở một hệ thống con ra** và thấy cấu trúc bên trong của nó. Bạn **chỉ phóng to chỗ cần xem**, không phóng to cả bản đồ cùng lúc.

## 5. Cấu trúc
```
Hệ thống
 ├── Hệ thống con 1   (mục đích riêng 1, phục vụ mục đích chung)
 │    └── ... (có thể chứa các hệ thống con nhỏ hơn)
 └── Hệ thống con 2   (mục đích riêng 2, phục vụ mục đích chung)
```
Ba điều kiện của một cách chia tốt:
1. **Đủ:** ghép tất cả hệ thống con lại phải đạt được mục đích chung.
2. **Không chồng lấn:** mỗi trách nhiệm có **một chủ duy nhất**.
3. **Có liên kết rõ:** các hệ thống con trao đổi qua [giao diện](06-giao-dien-interface.md).

## 6. Ví dụ thực tế: BankAssist phân rã một cấp
| Hệ thống con | Mục đích riêng | Phục vụ mục đích chung thế nào |
|---|---|---|
| Quản lý hội thoại | Nhận, lưu và duy trì ngữ cảnh cuộc trò chuyện | Khách không phải nhắc lại thông tin |
| Hiểu ngôn ngữ | Biến câu nói tự nhiên thành ý định và tham số | Hiểu đúng thì mới làm đúng |
| Tri thức | Trả lời câu hỏi chính sách có căn cứ | Giải quyết nhóm câu hỏi lặp lại lớn nhất |
| Giao dịch | Thực hiện an toàn các thao tác tài khoản | Giải quyết yêu cầu "làm giúp tôi" |
| Chuyển giao | Chuyển hội thoại sang nhân viên | Xử lý ca vượt khả năng mà khách không phải kể lại |
| Giám sát | Ghi vết, đo lường, thu phản hồi | Chứng minh an toàn và đo được "giảm tải tổng đài" |

## 7. Sơ đồ
```mermaid
flowchart TB
    S["BankAssist"]
    S --> S1["Quản lý hội thoại"]
    S --> S2["Hiểu ngôn ngữ"]
    S --> S3["Tri thức"]
    S --> S4["Giao dịch"]
    S --> S5["Chuyển giao"]
    S --> S6["Giám sát"]
```
**Cách đọc:** đây là sơ đồ phân cấp dạng cây. Mũi tên ở đây nghĩa là **"gồm có"**, **không** phải luồng dữ liệu hay thứ tự thực hiện. Đây là tiền thân của sơ đồ phân rã chức năng (Functional Decomposition Diagram, FDD) mà bạn sẽ học chính thức ở M2-S2.

## 8. So sánh
| | Hệ thống | Hệ thống con | Một "mảnh" bất kỳ |
|---|---|---|---|
| Có phần tử, liên kết, mục đích riêng? | Có | Có | Không nhất thiết |
| Có hệ thống lớn hơn chứa nó? | Có thể có | **Luôn có** | — |
| Ví dụ | BankAssist | "Giao dịch" | "Tất cả các file Python" |

Hệ thống và hệ thống con **là cùng một loại thứ**. Gọi tên nào chỉ phụ thuộc vào việc bạn đang đứng ở tầng nào. BankAssist là "hệ thống" khi ta làm dự án BankAssist, nhưng là "hệ thống con" khi ban giám đốc nhìn toàn ngân hàng.

Khái niệm gần nhất dễ nhầm là [Thành phần](03-thanh-phan-component.md). Bảng so sánh hai khái niệm này nằm ở file tiếp theo.

## 9. Ứng dụng
- Khi hệ thống **quá lớn để nói trong một hơi**: chia thành khoảng **5–9 hệ thống con** ở cấp đầu tiên.
- Khi **phân công nhóm**: mỗi nhóm sở hữu một hoặc vài hệ thống con.
- Khi **ước lượng và lập kế hoạch**: ước lượng theo từng hệ thống con.

## 10. Lỗi thường gặp
- **Chia theo công nghệ thay vì theo mục đích**, ví dụ "phần Python", "phần React". Cách chia đó không cho biết hệ thống làm gì. Ở giai đoạn phân tích, hãy chia theo **chức năng/trách nhiệm**.
- **Chia quá sâu quá sớm**, vẽ ngay đến từng hàm. Kết quả là mất bức tranh tổng thể.
- **Các hệ thống con chồng lấn trách nhiệm**, ví dụ cả "Giao dịch" và "Hiểu ngôn ngữ" đều kiểm tra hạn mức.
- **Chia xong mà không kiểm tra ngược:** các hệ thống con ghép lại có **đủ** để đạt mục đích chung không?

---
[⬅️ Hệ thống](01-he-thong-system.md) | [Tiếp: Thành phần ➡️](03-thanh-phan-component.md)
