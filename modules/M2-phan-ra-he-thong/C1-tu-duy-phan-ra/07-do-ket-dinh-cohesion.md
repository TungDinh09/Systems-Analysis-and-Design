# Độ kết dính (Cohesion)

> **M2 · Chương 1 · Khái niệm 7/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tính module](06-tinh-module-modularity.md)
> [⬅️ Tính module](06-tinh-module-modularity.md) · [➡️ Độ phụ thuộc](08-do-phu-thuoc-coupling.md)

## 1. Mục tiêu học tập
- Định nghĩa độ kết dính và vì sao cần độ kết dính cao.
- Nhận ra bảy mức kết dính kinh điển từ thấp đến cao.
- Đánh giá độ kết dính của một module/hệ thống con cụ thể.

## 2. Bối cảnh
Larry Constantine và Edward Yourdon, trong *Structured Design* (1979), đề xuất hai thước đo định lượng tương đối cho chất lượng thiết kế: **cohesion** và **coupling**. Bốn mươi năm sau, hai khái niệm này vẫn là ngôn ngữ chung để đánh giá mọi cách chia – từ hàm, lớp đến microservices.

## 3. Khái niệm cốt lõi
**Độ kết dính (Cohesion)** là mức độ **các phần bên trong một module cùng phục vụ một mục đích duy nhất, rõ ràng**. Độ kết dính **cao** là tốt.

**Hình ảnh trực giác:** ngăn kéo "dụng cụ sửa ống nước" (cờ lê, băng keo chống thấm, mỏ lết) có độ kết dính cao. Ngăn kéo "linh tinh" (pin, chìa khóa cũ, kẹo, ốc vít) có độ kết dính thấp: bạn không bao giờ biết thứ mình cần có ở đó không.

**Mô hình tư duy – câu một dòng:** thử mô tả module bằng **một câu không có chữ "và"**. "Xác thực mã OTP của giao dịch" – kết dính cao. "Xác thực OTP **và** gửi email marketing **và** tính phí" – kết dính thấp.

## 4. Nguyên lý hoạt động
Vì sao kết dính cao tốt:
- **Dễ hiểu:** một mục đích, một câu mô tả.
- **Dễ thay đổi:** thay đổi liên quan đến mục đích đó tập trung tại một chỗ.
- **Dễ tái sử dụng:** module làm một việc rõ ràng dễ dùng lại.
- **Giảm coupling:** khi mỗi module tự đủ cho mục đích của nó, nó ít phải gọi sang module khác.

Kết dính cao và [phụ thuộc thấp](08-do-phu-thuoc-coupling.md) thường đi cùng nhau: gom đúng những thứ liên quan vào cùng chỗ thì tự nhiên giữa các chỗ ít phải trao đổi.

## 5. Phân loại: bảy mức kết dính (Constantine & Yourdon)
Từ **tệ nhất** đến **tốt nhất**:

| # | Mức | Các phần được gom vì… | Ví dụ |
|---|---|---|---|
| 1 | **Ngẫu nhiên (Coincidental)** | Không có lý do, chỉ tình cờ | Module "Utils" chứa định dạng ngày, gửi SMS, tính lãi |
| 2 | **Logic (Logical)** | Cùng "loại" việc, chọn bằng cờ | `handle(type)` xử lý mọi loại yêu cầu bằng `if type == …` |
| 3 | **Thời gian (Temporal)** | Chạy cùng thời điểm | "Khởi động hệ thống": mở kết nối DB, nạp cấu hình, gửi email chào |
| 4 | **Thủ tục (Procedural)** | Theo thứ tự các bước | "Bước 1–5 của màn hình chuyển tiền" |
| 5 | **Giao tiếp (Communicational)** | Cùng dùng một dữ liệu | Các thao tác trên cùng một `TransactionRequest` |
| 6 | **Tuần tự (Sequential)** | Đầu ra phần này là đầu vào phần kia | Che dữ liệu → gọi LLM → chuẩn hóa kết quả |
| 7 | **Chức năng (Functional)** | Tất cả cùng đóng góp cho **một** chức năng duy nhất | "Xác thực OTP" |

Mức 1–3 được coi là **kém**, 4–5 **trung bình**, 6–7 **tốt**. Trong thực tế không cần phân loại chính xác từng mức; điều quan trọng là nhận ra khi nào một module đang "lẫn".

## 6. Minh họa: đánh giá hai phương án chia BankAssist
**Phương án A – chia theo kênh:**
| Module | Chứa |
|---|---|
| "Xử lý app" | Chat từ app, tra số dư, chuyển tiền, khóa thẻ, hỏi chính sách |
| "Xử lý web" | Chat từ web, tra số dư, chuyển tiền, khóa thẻ, hỏi chính sách |

Kết dính thấp (gom theo "kênh", gần mức logic), và logic chuyển tiền bị **lặp hai lần**.

**Phương án B – chia theo chức năng** (phương án trong [case study](../../../case-study/bankassist.md)): 1 Hội thoại, 2 Hiểu ngôn ngữ, 3 Tri thức, 4 Giao dịch, 5 Chuyển giao, 6 Giám sát. Mỗi module mô tả được bằng một câu không có "và": kết dính chức năng.

**Kiểm tra sâu hơn – module "4 Giao dịch":** gồm tra cứu, chuyển tiền, thẻ, OTP, rủi ro, danh bạ. Câu mô tả: "thực hiện an toàn các thao tác trên tài khoản và thẻ" – vẫn một mục đích (an toàn tài chính), nên chấp nhận được ở mức hệ thống con. Ở mức chi tiết hơn, mỗi phần con lại phải đạt kết dính chức năng.

## 7. Ứng dụng
- **Review thiết kế:** với mỗi module, viết câu mô tả một dòng; câu có "và" là tín hiệu cần xem xét.
- **Đặt tên:** module khó đặt tên thường kết dính thấp ("Manager", "Helper", "Utils" là cảnh báo).
- **Tái cấu trúc (refactoring):** tách module kết dính thấp theo từng mục đích.

## 8. So sánh
| | Cohesion | Coupling |
|---|---|---|
| Đo | Bên **trong** một module | **Giữa** các module |
| Mong muốn | Cao | Thấp |
| Câu hỏi | Các phần bên trong có cùng mục đích? | Module này phụ thuộc module khác nhiều đến đâu? |

## 9. Lỗi tư duy phổ biến
- **Gom theo "cùng loại kỹ thuật"** (mọi validator một chỗ, mọi DAO một chỗ) và nghĩ đó là kết dính cao. Thường đó chỉ là kết dính logic.
- **Chia nhỏ quá mức để đạt "kết dính tuyệt đối"**, sinh ra hàng trăm mảnh làm coupling tăng vọt.
- **Đánh giá ở sai mức:** một hệ thống con không cần đạt "một hàm một việc"; nó cần **một mục đích** ở mức của nó.

## 10. Tóm tắt
- Cohesion = các phần **bên trong** module cùng phục vụ **một mục đích**; càng cao càng tốt.
- Bảy mức: ngẫu nhiên → logic → thời gian → thủ tục → giao tiếp → tuần tự → **chức năng**.
- Kiểm tra nhanh: **câu mô tả một dòng không có "và"**.

**Kỹ năng thực hành cần đạt:** đánh giá độ kết dính của các module trong một phương án chia và đề xuất cách gom lại.

## 11. Kiến thức liên quan
- Tiếp theo: [Độ phụ thuộc (Coupling)](08-do-phu-thuoc-coupling.md).
- [Ranh giới và trách nhiệm](09-ranh-gioi-va-trach-nhiem.md).
- [Trách nhiệm và phụ thuộc thành phần](../../M8-kien-truc/C1-nen-tang-kien-truc/04-trach-nhiem-va-phu-thuoc.md).
- Nguồn: Yourdon & Constantine (1979); Sommerville (2015).

---
[⬅️ Tính module](06-tinh-module-modularity.md) · [➡️ Độ phụ thuộc](08-do-phu-thuoc-coupling.md)
