# Kiểm tra nhất quán giữa các mô hình (Cross-model Consistency Checking)

> **M9 · Chương 1 · Khái niệm 3/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md), [Cân bằng DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md), [Ma trận CRUD](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md)
> [⬅️ Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md) · [➡️ Chọn sơ đồ và góc nhìn](04-chon-so-do-goc-nhin.md)

## 1. Mục tiêu học tập
- Liệt kê các quy tắc nhất quán giữa từng cặp mô hình.
- Thực hiện kiểm tra nhất quán bằng bảng kiểm.
- Xử lý mâu thuẫn: quyết định mô hình nào đúng và cập nhật mô hình còn lại.

## 2. Bối cảnh
Mỗi mô hình là một góc nhìn của **cùng một hệ thống**. Nếu DFD nói P6 đọc lịch sử hội thoại nhưng ma trận CRUD không có ô R tương ứng, ít nhất một mô hình sai. Mâu thuẫn giữa mô hình là **lỗi phân tích rẻ nhất để sửa** – rẻ hơn nhiều so với phát hiện khi kiểm thử hệ thống.

## 3. Khái niệm cốt lõi
**Kiểm tra nhất quán:** đối chiếu có hệ thống các mô hình theo **quy tắc nhất quán** đã định để tìm **mâu thuẫn**, **thiếu sót** và **dư thừa**.

| Loại lỗi | Nghĩa | Ví dụ |
|---|---|---|
| Mâu thuẫn | Hai mô hình nói trái nhau | Sequence cho Assistant Backend gọi Core Banking, Container nói không |
| Thiếu sót | Phần tử có ở mô hình A, thiếu ở mô hình B | Thực thể không thuộc kho dữ liệu nào |
| Dư thừa | Phần tử không truy vết được về yêu cầu | Container không phục vụ chức năng nào |

## 4. Nguyên lý hoạt động – bảng quy tắc
| # | Cặp mô hình | Quy tắc |
|---|---|---|
| R1 | Context ↔ DFD mức 0 | Cùng tập thực thể ngoài và luồng vào/ra (cân bằng) |
| R2 | DFD mức n ↔ mức n+1 | Luồng vào/ra của tiến trình cha = của sơ đồ con |
| R3 | FDD ↔ DFD | Mỗi chức năng lá thuộc đúng một tiến trình |
| R4 | DFD kho ↔ ERD | Mỗi thực thể thuộc ít nhất một kho; mỗi kho có thực thể |
| R5 | DFD ↔ CRUD | Luồng ghi vào kho ↔ C/U/D; luồng đọc ↔ R |
| R6 | CRUD | Mỗi thực thể có ít nhất một C và một R trong toàn hệ thống |
| R7 | ERD ↔ Class | Thực thể ↔ lớp; quan hệ và bản số khớp |
| R8 | State Machine ↔ ERD/Class | Thuộc tính `status` có đúng tập trạng thái |
| R9 | Use case ↔ Sequence/Activity | Mỗi bước của luồng chính có thông điệp/hành động tương ứng |
| R10 | Sequence ↔ Component/Container | Mọi thông điệp đi trên một phụ thuộc có thật |
| R11 | Container ↔ Deployment | Mọi container được triển khai ở đúng một vùng |
| R12 | NFR ↔ ADR/Deployment | Mỗi NFR có ít nhất một cơ chế đáp ứng |
| R13 | FR ↔ Use case ↔ Test | Mỗi FR có use case/story và ca kiểm thử |

**Khi phát hiện mâu thuẫn:** (1) truy ngược về yêu cầu/quy tắc nghiệp vụ để biết mô hình nào đúng; (2) sửa mô hình sai; (3) cập nhật sổ đăng ký nếu cần; (4) ghi lại thay đổi.

## 5. Phân loại cách kiểm tra
| Cách | Mô tả |
|---|---|
| Thủ công bằng bảng kiểm | Đọc chéo theo bảng R1–R13 – phù hợp học tập, dự án nhỏ |
| Rà soát chéo (peer review) | Người vẽ mô hình A kiểm tra mô hình B |
| Tự động bằng công cụ mô hình | Công cụ UML/C4 dùng một kho mô hình chung, báo phần tử không liên kết |
| Kiểm tra kiến trúc trong CI | Kiểm tra phụ thuộc mã khớp sơ đồ component |

## 6. Minh họa: các phát hiện thật trong quá trình biên soạn giáo trình
| Quy tắc | Phát hiện | Xử lý | Ở đâu |
|---|---|---|---|
| R4, R6 | Thực thể `Customer` có trong ERD nhưng không thuộc kho nào; P1 tạo `Customer` nhưng không có kho | Bổ sung `Customer` vào D1 | [M6 – Dữ liệu và quy trình](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/03-du-lieu-va-quy-trinh.md); sổ đăng ký mục 7.2 |
| R8 | Vòng đời `TransactionRequest` chỉ mô tả chuyển tiền; khóa thẻ không qua OTP, không qua chấm điểm | Thêm chuyển trạng thái `Draft → Submitted` (khóa) và `Draft → AwaitingOtp` (mở khóa) | [State Machine](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md); sổ đăng ký mục 9 |
| R10 | Kiểm tra Sequence UC-04: Assistant Backend có gọi Core Banking không? | Không – nhất quán với ADR-01 ✓ | [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md) |
| R11 | Audit Store không được sổ đăng ký gán vùng | Chọn vùng bảo mật cao, ghi rõ là lựa chọn của giáo trình, dùng nhất quán ở M7 và M8 | [Kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) |
| R12 | NFR-02 (99,9%) phụ thuộc LLM chỉ 99,5% (ASM-03) | Cần cơ chế suy giảm; ghi thành câu hỏi mở | [Kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) |
| R5 / nguyên tắc dữ liệu riêng | Transaction Service và Assistant Backend có thể dùng chung CT-05 | Đề xuất schema riêng; ghi thành câu hỏi mở cho ADR mới | [C4 Container](../../M8-kien-truc/C3-c4-va-trien-khai/03-c4-container.md) |

```mermaid
flowchart LR
    A["Vẽ mô hình mới"] --> B["Đối chiếu theo R1–R13"]
    B -->|"không lỗi"| C["Ghi nhận ✓"]
    B -->|"có mâu thuẫn"| D["Truy ngược về<br/>yêu cầu/quy tắc"]
    D --> E["Sửa mô hình sai"]
    E --> F["Cập nhật sổ đăng ký<br/>nếu đổi định danh/phạm vi"]
    F --> B
```
**Cách đọc:** kiểm tra là vòng lặp: mỗi lần sửa có thể gây lệch ở mô hình khác nên phải đối chiếu lại tới khi sạch.

## 7. Ứng dụng
- Cổng chất lượng trước khi chuyển từ phân tích sang xây dựng.
- Rà soát tài liệu thiết kế của đội khác.
- Sau mỗi thay đổi yêu cầu (kết hợp [phân tích tác động](02-truy-vet-xuyen-mo-hinh.md)).

## 8. So sánh
| | Kiểm tra nhất quán | Xác nhận (validation) | Kiểm chứng (verification) |
|---|---|---|---|
| Hỏi | Các mô hình có khớp nhau? | Có đúng nhu cầu? | Có đúng đặc tả? |
| Với ai | Giữa các mô hình | Với bên liên quan | Với tài liệu đặc tả |
| Học ở | Khái niệm này | [M4 – Xác nhận và kiểm chứng](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/09-xac-nhan-kiem-chung.md) | M4 |

## 9. Lỗi tư duy phổ biến
- **Mô hình nhất quán = mô hình đúng** – có thể nhất quán mà cùng sai nhu cầu.
- **Sửa mô hình dễ sửa nhất** thay vì mô hình sai.
- **Kiểm tra một lần cuối dự án.**

## 10. Tóm tắt
- Kiểm tra nhất quán tìm mâu thuẫn, thiếu sót, dư thừa giữa các mô hình theo quy tắc R1–R13.
- Mâu thuẫn được giải quyết bằng truy ngược về yêu cầu, sửa mô hình sai, cập nhật sổ đăng ký.
- Lặp đến khi sạch; nhất quán chưa chắc đúng nhu cầu.

**Kỹ năng thực hành cần đạt:** áp dụng bảng quy tắc nhất quán lên một bộ mô hình và lập danh sách phát hiện kèm cách xử lý.

## 11. Kiến thức liên quan
- Tiếp theo: [Chọn sơ đồ và góc nhìn](04-chon-so-do-goc-nhin.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 5–7 (balancing, CRUD); Spanoudakis, G., & Zisman, A. (2001). Inconsistency Management in Software Engineering: Survey and Open Research Issues. *Handbook of Software Engineering and Knowledge Engineering*; Rozanski & Woods (2011) ch. 23 (consistency across views).

---
[⬅️ Truy vết xuyên mô hình](02-truy-vet-xuyen-mo-hinh.md) · [➡️ Chọn sơ đồ và góc nhìn](04-chon-so-do-goc-nhin.md)
