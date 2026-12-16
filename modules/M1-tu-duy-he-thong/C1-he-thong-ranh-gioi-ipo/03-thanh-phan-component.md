# Thành phần (Component)

> **M1 · Chương 1 · Khái niệm 3/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống con](02-he-thong-con-subsystem.md)
> [⬅️ Hệ thống con](02-he-thong-con-subsystem.md) · [➡️ Môi trường](04-moi-truong-environment.md)

## 1. Mục tiêu học tập
- Định nghĩa thành phần như một điểm dừng phân rã có chủ đích.
- Hiểu vì sao "hệ thống con" hay "thành phần" là khái niệm **tương đối**.
- Mô tả một thành phần bằng tên, trách nhiệm và giao diện, không cần mô tả bên trong.
- Phân biệt nghĩa chung của "component" với nghĩa riêng trong UML và C4.

## 2. Bối cảnh
Phân rã phải dừng ở đâu đó; nếu không, bạn sẽ chia mãi đến từng dòng code và chẳng sơ đồ nào đọc được. Mỗi sơ đồ cần **một mức chi tiết nhất quán**. Khái niệm thành phần cho bạn điểm dừng: "đến đây là đủ để trả lời câu hỏi hiện tại".

## 3. Khái niệm cốt lõi
**Thành phần (Component)** là một phần tử mà ta **quyết định không chia nhỏ thêm ở mức chi tiết đang xét**. Ta coi nó như một **hộp đen (black box)**: biết nó **làm gì** (trách nhiệm) và **trao đổi gì** (giao diện), chưa quan tâm nó **làm thế nào**.

**Hình ảnh trực giác:** khi lái xe, bạn coi **động cơ** là một thành phần: đạp ga thì xe chạy, vậy là đủ. Thợ sửa xe mở động cơ ra, và với họ động cơ là một **hệ thống con** gồm piston, bugi, van. **Động cơ không đổi; chỉ người nhìn và câu hỏi đổi.**

**Mô hình tư duy:** quay lại búp bê Nga, thành phần là **con búp bê bạn quyết định không mở nữa**. Câu hỏi quyết định:

> "Nếu mở cái này ra, tôi có trả lời câu hỏi hiện tại tốt hơn không?"
> - **Có** → coi nó là hệ thống con, mở ra.
> - **Không** → coi nó là thành phần, giữ là hộp đen.

> **Cảnh báo trùng tên:** "Component" còn có **nghĩa hẹp, chuyên biệt** trong [UML Component Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md) (một khối phần mềm thay thế được, có giao diện cung cấp và giao diện yêu cầu) và trong [mô hình C4](../../M8-kien-truc/C3-c4-va-trien-khai/04-c4-component-code.md) (một nhóm chức năng bên trong một container). Ở chương này, "thành phần" mang nghĩa **chung của lý thuyết hệ thống**.

## 4. Nguyên lý hoạt động
**Nguyên lý hộp đen:** một thành phần được mô tả hoàn toàn bằng thứ nó cho thấy ra ngoài:
```
Thành phần
 ├── Tên
 ├── Trách nhiệm   (nó làm gì – một câu)
 └── Giao diện     (nhận gì vào, trả gì ra)
```
Miễn trách nhiệm và giao diện giữ nguyên, bên trong có thể thay đổi tùy ý. Đây là nền móng của **che giấu thông tin (information hiding)** – nguyên lý được David Parnas nêu năm 1972 – và của [tính module](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/06-tinh-module-modularity.md).

**Nguyên lý tương đối:** "thành phần" hay "hệ thống con" không phải bản chất của sự vật, mà phụ thuộc **mức trừu tượng (level of abstraction)** của sơ đồ. Mức trừu tượng được học kỹ ở [M2 – Trừu tượng hóa](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/03-truu-tuong-hoa-abstraction.md).

## 5. Phân loại
Theo nguồn gốc, thành phần trong một hệ thống thông tin thường thuộc một trong ba loại:

| Loại | Ý nghĩa | Ví dụ BankAssist |
|---|---|---|
| Tự xây (build) | Đội dự án viết | Bộ kiểm tra hạn mức |
| Mua/dùng sẵn (buy / off-the-shelf) | Phần mềm hoặc dịch vụ có sẵn, chỉ cấu hình | Thư viện tìm kiếm vector |
| Con người / quy trình thủ công | Một vai trò thực hiện một bước | Biên tập viên duyệt tài liệu trước khi đăng |

Với thành phần mua sẵn, ta **buộc phải** coi nó là hộp đen vì không kiểm soát được bên trong.

## 6. Minh họa: các thành phần trong hệ thống con "4 Giao dịch"
| Thành phần | Trách nhiệm | Nhận vào | Trả ra |
|---|---|---|---|
| Kiểm tra hạn mức | Xác định giao dịch có vượt hạn mức không | Số tiền, tài khoản | Đạt / không đạt |
| Xác thực OTP (4.4) | Xác nhận khách thật sự đồng ý giao dịch | Mã OTP khách nhập | Hợp lệ / không hợp lệ |
| Kết nối Core Banking | Gửi lệnh tài khoản tới hệ thống lõi | Lệnh chuyển/tra cứu | Kết quả từ Core Banking |

```mermaid
flowchart TB
    S["0 BankAssist"]
    S --> S1["1 Quản lý hội thoại"]
    S --> S2["2 Hiểu ngôn ngữ"]
    S --> S3["3 Tri thức"]
    S --> S4["4 Giao dịch"]
    S --> S5["5 Chuyển giao"]
    S --> S6["6 Giám sát"]
    S4 --> C1["Kiểm tra hạn mức"]
    S4 --> C2["Xác thực OTP"]
    S4 --> C3["Kết nối Core Banking"]
```
**Cách đọc:** mũi tên nghĩa là "gồm có". Chỉ "4 Giao dịch" được mở ra một cấp, minh họa nguyên tắc **chỉ mở chỗ cần xem**. Ba khối lá là **thành phần** ở mức chi tiết này; năm hệ thống con còn lại tạm được coi là hộp đen.

**Tính tương đối trong thực tế:** "Xác thực OTP" là thành phần khi nhìn BankAssist tổng thể. Khi đội bảo mật thiết kế nó (sinh mã, thời hạn 5 phút, giới hạn 3 lần sai – xem RULE-04 trong [case study](../../../case-study/bankassist.md)), nó trở thành **hệ thống con** cần phân rã tiếp.

## 7. Ứng dụng
- **Sơ đồ cho lãnh đạo:** dừng sớm, dùng ít thành phần lớn.
- **Sơ đồ cho lập trình viên:** mở sâu hơn ở phần họ phụ trách.
- **Quyết định mua hay xây:** phần mua sẵn được mô tả như thành phần – chỉ cần trách nhiệm và giao diện để đánh giá nhà cung cấp.
- **Viết đặc tả giao diện:** khi mô tả thành phần bằng trách nhiệm + giao diện, bạn đã có đầu vào cho đặc tả API sau này.

## 8. So sánh
| | Hệ thống con | Thành phần | Phần tử (element) |
|---|---|---|---|
| Có đang xem cấu trúc bên trong? | Có | Không (hộp đen) | Không quan trọng |
| Mô tả bằng | Các phần bên trong và liên kết giữa chúng | Tên, trách nhiệm, giao diện | Bất kỳ |
| Tính tương đối | Phụ thuộc mức trừu tượng | Phụ thuộc mức trừu tượng | Là từ chung nhất |
| Ví dụ | "4 Giao dịch" khi đang thiết kế giao dịch | "Xác thực OTP" khi nhìn tổng thể | Bất kỳ thứ gì: người, dữ liệu, quy tắc |

| Nghĩa của "component" | Lý thuyết hệ thống (chương này) | UML Component | C4 Component |
|---|---|---|---|
| Là gì | Phần tử không chia tiếp ở mức đang xét | Khối phần mềm module hóa, thay thế được, có giao diện | Nhóm chức năng bên trong một container, sau một giao diện |
| Giai đoạn | Phân tích | Thiết kế | Thiết kế kiến trúc |

## 9. Lỗi tư duy phổ biến
- **Nghĩ rằng "thành phần" là cố định.** Cùng một thứ có thể là thành phần ở sơ đồ này và hệ thống con ở sơ đồ khác, miễn **mỗi sơ đồ nhất quán một mức**.
- **Trộn mức trong cùng một sơ đồ:** một nhánh dừng ở "3 Tri thức", nhánh khác đi tận "hàm validate_otp()".
- **Mô tả thành phần bằng cách làm thay vì trách nhiệm**, ví dụ "dùng Redis lưu mã". Ở giai đoạn phân tích, hãy viết "**ghi nhớ** mã OTP còn hiệu lực trong 5 phút".
- **Mang nghĩa UML/C4 vào quá sớm**, hiểu thành phần là một khối triển khai phần mềm ngay từ khi phân tích.

## 10. Tóm tắt
- Thành phần = **điểm dừng phân rã có chủ đích**, coi như hộp đen.
- Mô tả bằng **tên, trách nhiệm, giao diện**.
- Thành phần và hệ thống con là **tương đối**, phụ thuộc mức trừu tượng.
- "Component" có nghĩa hẹp hơn trong UML và C4.

**Kỹ năng thực hành cần đạt:** mô tả một khối bất kỳ chỉ bằng trách nhiệm và giao diện, không nhắc đến công nghệ bên trong.

## 11. Kiến thức liên quan
- Tiếp theo: [Môi trường](04-moi-truong-environment.md) – nhìn ra bên ngoài hệ thống.
- [Trừu tượng hóa và mức chi tiết](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/03-truu-tuong-hoa-abstraction.md).
- [Tính module](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/06-tinh-module-modularity.md) – hộp đen là nền của module.
- [UML Component Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md), [C4 Component](../../M8-kien-truc/C3-c4-va-trien-khai/04-c4-component-code.md).
- Nguồn: Parnas (1972), Kendall & Kendall (2019) ch. 2. Xem [references.md](../../../references.md).

---
[⬅️ Hệ thống con](02-he-thong-con-subsystem.md) · [➡️ Môi trường](04-moi-truong-environment.md)
