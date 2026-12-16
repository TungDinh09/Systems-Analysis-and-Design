# Mối liên hệ giữa dữ liệu và quy trình (Linking Data and Process Models)

> **M6 · Chương 3 · Khái niệm 3/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Ma trận CRUD](02-crud-matrix.md), [Phân mức và cân bằng DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md)
> [⬅️ Ma trận CRUD](02-crud-matrix.md) · [➡️ Module 6](../README.md)

## 1. Mục tiêu học tập
- Liệt kê các điểm nối giữa mô hình quy trình và mô hình dữ liệu.
- Kiểm tra nhất quán theo năm quy tắc.
- Dùng vòng đời thực thể để nối trạng thái dữ liệu với tiến trình.

## 2. Bối cảnh
Một hệ thống là **dữ liệu + hành vi trên dữ liệu**. Hai mô hình riêng rẽ chỉ có giá trị khi chúng **mô tả cùng một hệ thống**. Kiểm tra chéo giữa hai mô hình là một trong những cách hiệu quả nhất để phát hiện yêu cầu thiếu trước khi xây.

## 3. Khái niệm cốt lõi
**Liên kết dữ liệu – quy trình** là tập các **ánh xạ** giữa phần tử của mô hình quy trình (tiến trình, luồng, kho) và phần tử của mô hình dữ liệu (thực thể, thuộc tính, trạng thái), cùng các **quy tắc nhất quán** mà ánh xạ phải thỏa.

**Vòng đời thực thể (Entity life cycle):** chuỗi trạng thái mà một thực thể trải qua từ khi được tạo đến khi bị xóa/lưu trữ, cùng **sự kiện/tiến trình** gây ra mỗi chuyển trạng thái (kỹ thuật Entity Life History trong SSADM; State Machine trong UML).

## 4. Nguyên lý hoạt động
**Năm điểm nối và quy tắc nhất quán:**
| # | Điểm nối | Quy tắc |
|---|---|---|
| 1 | Kho dữ liệu DFD ↔ Thực thể ERD | Mỗi kho ánh xạ tới ≥ 1 thực thể; mỗi thực thể thuộc đúng một kho |
| 2 | Luồng dữ liệu ↔ Thuộc tính | Mọi thuộc tính được ghi phải đến từ một luồng vào (qua từ điển dữ liệu) |
| 3 | Tiến trình ↔ Thao tác CRUD | Mỗi luồng vào/ra kho tương ứng ô C/R/U/D |
| 4 | Tiến trình ↔ Chuyển trạng thái | Mỗi chuyển trạng thái do một tiến trình thực hiện; mỗi trạng thái có lối vào và (trừ trạng thái kết thúc) lối ra |
| 5 | Quy tắc nghiệp vụ ↔ Ràng buộc dữ liệu | Quy tắc trong bảng quyết định phải có dữ liệu để đánh giá (ví dụ RULE-02 cần biết "người nhận mới") |

## 5. Phân loại cách kiểm tra
| Cách | Công cụ |
|---|---|
| Bảng ánh xạ | Kho ↔ thực thể |
| Ma trận | CRUD |
| Vòng đời | State Machine / Entity Life History |
| Truy vết thuộc tính | Từ điển dữ liệu |

## 6. Minh họa: kiểm tra chéo BankAssist
**Quy tắc 1 – kho ↔ thực thể** (theo [sổ đăng ký](../../../case-study/bankassist.md) mục 7.2): D1 ↔ `Conversation`, `Message`; D2 ↔ `KnowledgeDocument`, `DocumentChunk`; D3 ↔ `Beneficiary`; D4 ↔ `TransactionRequest`, `OtpChallenge`; D5 ↔ `AuditLog`; D6 ↔ `Feedback`; D7 ↔ `HandoffRequest`. **`Customer` không thuộc kho nào** → phát hiện: hoặc thêm `Customer` vào D1 (bảng tham chiếu khách tạo khi khách chat lần đầu), hoặc ghi rõ đó là tham chiếu tới Core Banking. Giáo trình chọn cách thứ nhất: `Customer` được lưu cùng D1.

**Quy tắc 4 – vòng đời `TransactionRequest` ↔ tiến trình DFD mức 1 của P5:**
```mermaid
stateDiagram-v2
    [*] --> Draft : 5.1 Lập yêu cầu
    Draft --> RiskChecking : 5.1 khách xác nhận
    Draft --> Cancelled : khách hủy
    RiskChecking --> Rejected : 5.2 điểm ≥ 80
    RiskChecking --> AwaitingOtp : 5.2 cần OTP
    AwaitingOtp --> Submitted : 5.3 OTP đúng, 5.4 gửi lệnh
    AwaitingOtp --> Cancelled : 5.3 sai 3 lần / hết hạn
    Submitted --> Completed : 5.4 Core Banking thành công
    Submitted --> Failed : 5.4 Core Banking lỗi
    Completed --> [*]
    Failed --> [*]
    Rejected --> [*]
    Cancelled --> [*]
```
**Cách đọc:** mỗi hình là một trạng thái trong [sổ đăng ký](../../../case-study/bankassist.md) mục 9; nhãn mũi tên ghi **tiến trình DFD mức 1** gây ra chuyển trạng thái. Mọi chuyển trạng thái đều có tiến trình chịu trách nhiệm ✓. Câu hỏi phát hiện được: **khóa thẻ** (RULE-05, không OTP) đi `RiskChecking → AwaitingOtp`? Không – khóa thẻ không qua kiểm tra rủi ro chuyển tiền và không cần OTP, nên cần thêm chuyển `Draft → Submitted` do 5.5 thực hiện; mở khóa thẻ cần OTP nhưng không qua chấm điểm rủi ro, nên cần thêm `Draft → AwaitingOtp`. Hai chuyển này đã được bổ sung vào [sổ đăng ký](../../../case-study/bankassist.md) mục 9 và được vẽ đầy đủ ở [State Machine Diagram](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md). Ký pháp State Machine đầy đủ ở [M7](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md).

**Quy tắc 5 – RULE-02 cần "người nhận mới":** dữ liệu nào cho biết? `TransactionRequest.beneficiaryId` rỗng với chuyển tiền → người nhận chưa lưu → "mới". Nhưng nếu khách vừa lưu người nhận 1 phút trước rồi chuyển? Theo định nghĩa này thì **không** mới → lỗ hổng rủi ro. Cần SH-05 định nghĩa (ví dụ "lưu dưới 24 giờ cũng tính là mới") và thêm dùng `Beneficiary.createdAt`. Đây đúng là vấn đề mở từ [workshop](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/03-hoi-thao-workshop.md).

## 7. Ứng dụng
- Rà soát mô hình trước khi chuyển sang thiết kế.
- Thiết kế máy trạng thái trong mã (Transaction Service).
- Phát hiện quy tắc nghiệp vụ thiếu dữ liệu đánh giá.

## 8. So sánh
| Kiểm tra | Tìm được lỗi loại |
|---|---|
| Kho ↔ thực thể | Thực thể "mồ côi", kho không có cấu trúc |
| CRUD | Thực thể không ai tạo/đọc, trách nhiệm chồng |
| Vòng đời | Trạng thái không lối ra, chuyển không có tiến trình |
| Quy tắc ↔ dữ liệu | Quy tắc không đánh giá được |

## 9. Lỗi tư duy phổ biến
- **Vẽ hai mô hình bởi hai người, không bao giờ đối chiếu.**
- **Chỉ kiểm tra tên trùng** mà không kiểm tra ngữ nghĩa.
- **Bỏ qua vòng đời** – cho rằng trạng thái chỉ là một cột.

## 10. Tóm tắt
- Năm điểm nối: kho–thực thể, luồng–thuộc tính, tiến trình–CRUD, tiến trình–chuyển trạng thái, quy tắc–dữ liệu.
- Kiểm tra chéo phát hiện thực thể thiếu kho, chuyển trạng thái thiếu tiến trình, quy tắc thiếu dữ liệu.
- Vòng đời thực thể là cầu nối mạnh giữa dữ liệu và hành vi.

**Kỹ năng thực hành cần đạt:** đối chiếu DFD, ERD, vòng đời thực thể theo năm quy tắc và lập danh sách vấn đề cần làm rõ.

## 11. Kiến thức liên quan
- Tiếp theo: [Module 7 – UML](../../M7-uml/README.md).
- [Kiểm tra nhất quán (M9)](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md), [State Machine](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 6; Weaver, P., Lambrou, N. & Walkley, M. (1998). *Practical SSADM Version 4+* (2nd ed.). Pitman – Entity Life History.

---
[⬅️ Ma trận CRUD](02-crud-matrix.md) · [➡️ Module 6](../README.md)
