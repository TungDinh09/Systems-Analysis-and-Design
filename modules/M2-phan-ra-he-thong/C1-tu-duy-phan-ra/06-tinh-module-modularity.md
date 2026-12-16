# Tính module (Modularity)

> **M2 · Chương 1 · Khái niệm 6/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Thành phần](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/03-thanh-phan-component.md), [Tách biệt mối quan tâm](05-tach-biet-moi-quan-tam.md)
> [⬅️ Tách biệt mối quan tâm](05-tach-biet-moi-quan-tam.md) · [➡️ Độ kết dính](07-do-ket-dinh-cohesion.md)

## 1. Mục tiêu học tập
- Định nghĩa module và tính module.
- Nêu các đặc tính của một module tốt: che giấu thông tin, giao diện rõ, thay thế được.
- Hiểu vì sao tính module được đo bằng hai thước: cohesion và coupling.

## 2. Bối cảnh
Năm 1972, David Parnas công bố bài báo kinh điển *On the Criteria To Be Used in Decomposing Systems into Modules*. Ông so sánh hai cách chia cùng một chương trình: một cách theo các bước xử lý (như flowchart), một cách theo **các quyết định thiết kế có khả năng thay đổi**, mỗi quyết định được giấu trong một module. Cách thứ hai dễ sửa đổi hơn hẳn. Từ đó, tính module trở thành tiêu chí trung tâm của thiết kế phần mềm.

## 3. Khái niệm cốt lõi
**Module** là một đơn vị của hệ thống có **trách nhiệm xác định**, **giao diện rõ ràng** và **phần bên trong được che giấu**, có thể được phát triển, kiểm thử và thay thế tương đối độc lập.

**Tính module (Modularity)** là mức độ một hệ thống được tạo thành từ các module như vậy.

**Hình ảnh trực giác:** đồ chơi lắp ghép. Mỗi khối có hình dạng chuẩn ở chỗ nối (giao diện). Bạn thay một khối đỏ bằng khối xanh cùng chỗ nối mà mô hình vẫn đứng vững.

**Mô hình tư duy – "thay thế được không?":** một module tốt là thứ bạn có thể **rút ra và thay bằng cái khác** mà phần còn lại không phải sửa, chỉ cần cái mới giữ đúng giao diện.

## 4. Nguyên lý hoạt động
Ba đặc tính tạo nên module tốt:
1. **Che giấu thông tin (Information hiding):** những quyết định dễ thay đổi (thuật toán, cấu trúc dữ liệu, nhà cung cấp) được giấu bên trong.
2. **Giao diện rõ và ổn định:** bên ngoài chỉ biết module qua giao diện.
3. **Độc lập tương đối:** module ít phụ thuộc vào chi tiết của module khác.

Chất lượng module hóa được đo bằng hai thước đo bổ sung nhau (học ở hai chương tiếp theo):
| Thước đo | Hỏi về | Mong muốn |
|---|---|---|
| [Độ kết dính (Cohesion)](07-do-ket-dinh-cohesion.md) | Bên **trong** một module các phần có cùng mục đích không? | **Cao** |
| [Độ phụ thuộc (Coupling)](08-do-phu-thuoc-coupling.md) | **Giữa** các module phụ thuộc nhau nhiều không? | **Thấp** |

Khẩu quyết của thiết kế: **"High cohesion, low coupling"** – kết dính cao, phụ thuộc thấp.

## 5. Phân loại module theo cấp độ
| Cấp độ | Ví dụ |
|---|---|
| Hàm, thủ tục | `verifyOtp()` |
| Lớp (class) | `OtpVerifier` |
| Gói, thư viện, namespace | `transaction.otp` |
| Module trong một ứng dụng (modular monolith) | Module Knowledge trong Assistant Backend |
| Dịch vụ triển khai độc lập | Transaction Service |
| Hệ thống trong một hệ sinh thái | BankAssist trong hệ thống CNTT ngân hàng |

Nguyên lý module áp dụng ở **mọi cấp**.

## 6. Minh họa: module "Hiểu ngôn ngữ" của BankAssist
- **Trách nhiệm:** biến câu nói thành ý định + tham số có cấu trúc, sau khi che dữ liệu nhạy cảm.
- **Giao diện:** vào: câu nói và ngữ cảnh phiên; ra: `{intent, parameters, confidence}`.
- **Giấu bên trong:** dùng nhà cung cấp LLM nào, prompt nào, có dùng mô hình dự phòng không.

**Kiểm tra "thay thế được không?":** ngân hàng đổi nhà cung cấp LLM vì giá. Nếu chỉ module này phải sửa – module hóa tốt. Nếu module Giao dịch cũng phải sửa vì nó đọc trực tiếp văn bản trả về từ LLM – module hóa kém.

```mermaid
flowchart LR
    H["Hội thoại"] -->|"câu nói + ngữ cảnh"| N
    subgraph N["Module Hiểu ngôn ngữ"]
        direction TB
        M1["Che dữ liệu"] --> M2["Gọi LLM (A hoặc B)"]
        M2 --> M3["Chuẩn hóa kết quả"]
    end
    N -->|"intent, parameters, confidence"| T["Giao dịch"]
```
**Cách đọc:** khung là ranh giới module; bên ngoài chỉ thấy hai mũi tên giao diện. Việc dùng LLM A hay B nằm hoàn toàn bên trong.

## 7. Ứng dụng
- **Phân công song song:** mỗi nhóm một module, thống nhất giao diện trước.
- **Kiểm thử:** module có giao diện rõ dễ kiểm thử độc lập bằng cách giả lập (mock) phần còn lại.
- **Giảm rủi ro nhà cung cấp:** giấu dịch vụ ngoài sau một module "bộ chuyển đổi" (adapter).
- **Chọn kiến trúc:** modular monolith hay microservices đều đòi hỏi module hóa tốt trước tiên ([M8](../../M8-kien-truc/C2-kieu-kien-truc/03-monolith-microservices.md)).

## 8. So sánh
| | Module | Thành phần (component – nghĩa chung) | Dịch vụ (service) |
|---|---|---|---|
| Nhấn mạnh | Che giấu, thay thế được | Điểm dừng phân rã | Triển khai và chạy độc lập |
| Triển khai riêng? | Không nhất thiết | Không nhất thiết | Có |

## 9. Lỗi tư duy phổ biến
- **Chia thành nhiều file/thư mục là có tính module.** Nếu các file vẫn đọc dữ liệu nội bộ của nhau thì không.
- **Giao diện để lộ chi tiết bên trong**, làm mất che giấu thông tin.
- **Module hóa theo bước xử lý** (như Parnas đã phê phán) thay vì theo quyết định dễ thay đổi.
- **Nghĩ microservices tự động mang lại tính module.** Microservices chia tệ thì thành "nguyên khối phân tán" (distributed monolith).

## 10. Tóm tắt
- Module = **trách nhiệm xác định + giao diện rõ + bên trong che giấu + thay thế được**.
- Giấu bên trong module những **quyết định dễ thay đổi**.
- Đo bằng **cohesion (cao)** và **coupling (thấp)**.

**Kỹ năng thực hành cần đạt:** mô tả một module bằng trách nhiệm, giao diện và danh sách quyết định được giấu bên trong; trả lời được câu "thay thế được không?".

## 11. Kiến thức liên quan
- Tiếp theo: [Độ kết dính (Cohesion)](07-do-ket-dinh-cohesion.md), [Độ phụ thuộc (Coupling)](08-do-phu-thuoc-coupling.md).
- [Monolith và Microservices](../../M8-kien-truc/C2-kieu-kien-truc/03-monolith-microservices.md).
- [UML Component Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md).
- Nguồn: Parnas (1972); Sommerville (2015); Martin (2017).

---
[⬅️ Tách biệt mối quan tâm](05-tach-biet-moi-quan-tam.md) · [➡️ Độ kết dính](07-do-ket-dinh-cohesion.md)
