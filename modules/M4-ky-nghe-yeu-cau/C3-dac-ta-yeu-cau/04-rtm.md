# Ma trận truy vết yêu cầu (Requirements Traceability Matrix, RTM)

> **M4 · Chương 3 · Khái niệm 4/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu](../C1-yeu-cau-va-ben-lien-quan/01-yeu-cau-requirement.md), [Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md)
> [⬅️ Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md) · [➡️ Module 4](../README.md)

## 1. Mục tiêu học tập
- Định nghĩa truy vết và RTM.
- Phân biệt truy vết xuôi và truy vết ngược.
- Dùng RTM để phân tích tác động và kiểm tra độ phủ.

## 2. Bối cảnh
Một dự án có hàng trăm yêu cầu, sơ đồ, thành phần, ca kiểm thử. Khi ai đó hỏi "Yêu cầu này đã được kiểm thử chưa?", "Đổi RULE-02 ảnh hưởng gì?", "Thành phần này tồn tại vì sao?" – cần một bản đồ liên kết. RTM là bản đồ đó, và là yêu cầu bắt buộc trong nhiều ngành có quy định (ngân hàng, y tế, hàng không).

## 3. Khái niệm cốt lõi
- **Khả năng truy vết (Traceability):** khả năng **theo dõi mối liên hệ** của một yêu cầu tới nguồn gốc của nó và tới các sản phẩm được tạo ra từ nó, theo cả hai chiều (Gotel & Finkelstein, 1994).
- **RTM:** bảng ghi các liên kết đó – mỗi hàng thường là một yêu cầu, các cột là sản phẩm liên quan.

**Hai chiều:**
- **Truy vết xuôi (forward):** yêu cầu → thiết kế → mã → kiểm thử. Trả lời: "Yêu cầu này đã được hiện thực và kiểm thử chưa?"
- **Truy vết ngược (backward):** sản phẩm → yêu cầu → nguồn (BR, bên liên quan). Trả lời: "Vì sao có thứ này?"

## 4. Nguyên lý hoạt động
- Gán **mã định danh duy nhất** cho mọi phần tử (BR, FR, UC, P, CT, TC…).
- Ghi liên kết **khi tạo** sản phẩm, không để dồn cuối dự án.
- Dùng RTM cho:
  - **Kiểm tra độ phủ:** hàng có cột kiểm thử trống → yêu cầu chưa kiểm thử; thành phần không có yêu cầu → có thể thừa (gold plating).
  - **Phân tích tác động:** thay đổi một yêu cầu → xem tất cả liên kết xuôi.

## 5. Phân loại
| Loại liên kết | Ví dụ |
|---|---|
| Dọc (giữa các tầng) | BR → FR → UC |
| Ngang (giữa các mô hình cùng mức) | UC ↔ Process DFD ↔ Thực thể ERD |
| Tới sản phẩm sau | FR → Container → Ca kiểm thử |

**Công cụ:** bảng tính cho dự án nhỏ; công cụ quản lý yêu cầu (Jira + plugin, IBM DOORS, Polarion) cho dự án lớn.

## 6. Minh họa: RTM rút gọn BankAssist
| FR | BR | Use case | Process DFD | Thực thể | Container | Ca kiểm thử |
|---|---|---|---|---|---|---|
| FR-03 | BR-01 | UC-01 | P3 | `KnowledgeDocument`, `DocumentChunk` | CT-02, CT-06 | TC-UC01-01…05 |
| FR-06 | BR-01 | UC-04 | P5 | `TransactionRequest` | CT-03 | TC-UC04-01…08 |
| FR-08 | BR-03, BR-04 | UC-10 | P5 | `OtpChallenge` | CT-03 | TC-UC10-01…04 |
| FR-09 | BR-03 | UC-04 | P5 | `TransactionRequest` | CT-03 | TC-UC04-03, 05, 06 |
| FR-10 | BR-01, BR-03 | UC-05 | P5 | `TransactionRequest` | CT-03 | TC-UC05-01…03 |
| FR-12 | BR-01 | UC-07 | P6 | `HandoffRequest` | CT-02 | TC-UC07-01…03 |
| FR-13 | BR-04 | (nhiều) | P7 | `AuditLog` | CT-07, CT-08, CT-09 | TC-AUD-01…04 |
| FR-16 | BR-01 | UC-11 | P5 | `Beneficiary` | CT-03 | *(chưa có)* |

**Đọc RTM:**
- FR-16 chưa có ca kiểm thử → **lỗ hổng độ phủ**.
- **Phân tích tác động** đổi RULE-02: lần theo FR-09 → UC-04, P5, CT-03, TC-UC04-03/05/06 → biết chính xác cần sửa và kiểm thử lại gì.

## 7. Ứng dụng
- Kiểm thử, nghiệm thu, kiểm toán tuân thủ (SH-07, SH-09).
- Quản lý thay đổi ([bảo trì](../../M3-sdlc/C1-cac-giai-doan-sdlc/08-bao-tri.md)).
- Kiểm tra nhất quán giữa các mô hình ([M9](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md)).

## 8. So sánh
| | RTM | Ma trận CRUD |
|---|---|---|
| Liên kết | Yêu cầu ↔ mọi sản phẩm | Chức năng/tiến trình ↔ thực thể dữ liệu |
| Câu hỏi | Đã hiện thực/kiểm thử chưa? Ảnh hưởng gì? | Ai tạo/đọc/sửa/xóa dữ liệu nào? |
| Học ở | Module này | [M6](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md) |

## 9. Lỗi tư duy phổ biến
- **Lập RTM cuối dự án** cho đủ hồ sơ – lúc đó không còn giá trị phân tích tác động.
- **RTM quá chi tiết** không ai cập nhật nổi → lỗi thời.
- **Chỉ truy vết xuôi**, không biết thành phần nào thừa.

## 10. Tóm tắt
- Truy vết = theo dõi liên kết của yêu cầu tới nguồn và tới sản phẩm, hai chiều.
- RTM ghi các liên kết; dùng để kiểm tra độ phủ và phân tích tác động.
- Cần mã định danh duy nhất và ghi liên kết ngay khi tạo sản phẩm.

**Kỹ năng thực hành cần đạt:** lập RTM cho một nhóm yêu cầu, phát hiện ô trống và thực hiện phân tích tác động cho một thay đổi.

## 11. Kiến thức liên quan
- Tiếp theo: [Module 5 – Mô hình hóa quy trình](../../M5-mo-hinh-quy-trinh/README.md).
- [Truy vết xuyên mô hình](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md), [Bảng truy vết tổng hợp](../../M9-tich-hop/C2-bankassist-dau-cuoi/05-bang-truy-vet-tong-hop.md).
- Nguồn: Gotel, O. & Finkelstein, A. (1994). An analysis of the requirements traceability problem. *IEEE ICRE*; ISO/IEC/IEEE 29148:2018; IIBA (2015). *BABOK v3* §5.1.

---
[⬅️ Tiêu chí chấp nhận](03-tieu-chi-chap-nhan.md) · [➡️ Module 4](../README.md)
