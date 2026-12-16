# Ma trận CRUD (CRUD Matrix)

> **M6 · Chương 3 · Khái niệm 2/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md), [Thực thể và thuộc tính](../C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md)
> [⬅️ Data dictionary](01-data-dictionary.md) · [➡️ Dữ liệu và quy trình](03-du-lieu-va-quy-trinh.md)

## 1. Mục tiêu học tập
- Định nghĩa ma trận CRUD.
- Lập ma trận tiến trình × thực thể.
- Đọc ma trận để phát hiện lỗi mô hình và quyết định phân chia trách nhiệm.

## 2. Bối cảnh
Mô hình quy trình (DFD) và mô hình dữ liệu (ERD) được vẽ riêng nên dễ lệch nhau: thực thể không ai tạo, tiến trình đọc dữ liệu không tồn tại. Ma trận CRUD đặt hai mô hình **cạnh nhau** để kiểm tra chéo – một kỹ thuật từ phương pháp lập kế hoạch hệ thống thông tin của IBM (Business Systems Planning, BSP, thập niên 1970–1980).

## 3. Khái niệm cốt lõi
**Ma trận CRUD** là bảng hai chiều: hàng là **tiến trình/chức năng/use case**, cột là **thực thể dữ liệu**, mỗi ô ghi các thao tác tiến trình thực hiện trên thực thể:
- **C (Create)** – tạo
- **R (Read)** – đọc
- **U (Update)** – cập nhật
- **D (Delete)** – xóa

## 4. Nguyên lý hoạt động
**Quy tắc kiểm tra:**
| Kiểm tra | Dấu hiệu lỗi |
|---|---|
| Mỗi thực thể có **ít nhất một C** | Thực thể không ai tạo → thiếu tiến trình hoặc dữ liệu đến từ ngoài (cần ghi rõ) |
| Mỗi thực thể có **ít nhất một R** | Dữ liệu lưu mà không ai dùng → có thể thừa |
| Thực thể có D | Phù hợp chính sách lưu trữ không? |
| Mỗi thực thể **chỉ một tiến trình C** (lý tưởng) | Nhiều nơi tạo → nguy cơ không nhất quán, trách nhiệm mờ |
| Tiến trình không có ô nào | Tiến trình không dùng dữ liệu lưu trữ – hợp lý không? |

**Gom cụm (affinity) [Mở rộng]:** sắp xếp lại hàng/cột để các C tập trung theo khối chéo → mỗi khối là ứng viên cho một **module/dịch vụ** sở hữu dữ liệu đó.

## 5. Phân loại
| Hàng là | Dùng khi |
|---|---|
| Tiến trình DFD | Phân tích có cấu trúc |
| Use case | Phân tích hướng đối tượng |
| Chức năng FDD | Lập kế hoạch kiến trúc |
| Vai trò người dùng | Thiết kế phân quyền |

## 6. Minh họa: ma trận CRUD BankAssist (tiến trình DFD mức 0 × thực thể)
| | `Customer` | `Conversation` | `Message` | `Beneficiary` | `TransactionRequest` | `OtpChallenge` | `HandoffRequest` | `KnowledgeDocument` | `DocumentChunk` | `AuditLog` | `Feedback` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 Quản lý hội thoại | CR | CRU | CR | | | | | | | | |
| P2 Hiểu ý định | | | | | | | | | | | |
| P3 Trả lời tri thức | | | | | | | | CRUD | CRD | | |
| P4 Xử lý tra cứu | | | | | | | | | | | |
| P5 Xử lý giao dịch | | | | CRUD | CRU | CRU | | | | | |
| P6 Chuyển giao | | R | R | | | | CRU | | | | |
| P7 Ghi nhận và giám sát | | R | | | R | | R | | | CR | CR |

**Đọc ma trận:**
- Mỗi thực thể có đúng **một** tiến trình C ✓ → trách nhiệm dữ liệu rõ.
- `AuditLog` chỉ có C và R, không U/D ✓ – khớp NFR-06 (chỉ ghi thêm).
- `Beneficiary` có D – nhưng [quyết định xóa mềm](../C2-co-so-du-lieu-quan-he/02-khoa-chinh-khoa-ngoai.md) nghĩa là "D" nghiệp vụ được hiện thực bằng U kỹ thuật; cần ghi chú.
- **P2 và P4 không có ô nào:** P2 không lưu trạng thái (stateless), P4 chỉ đọc từ Core Banking (hệ thống ngoài) – hợp lý, và là dấu hiệu tốt cho thiết kế (P2 dễ mở rộng ngang; P4 không giữ bản sao số dư).
- **Gom cụm:** P5 sở hữu `Beneficiary`, `TransactionRequest`, `OtpChallenge` → khớp với việc tách **Transaction Service (CT-03)** có dữ liệu riêng (ADR-01). P3 sở hữu tài liệu → module Tri thức + Vector Store (CT-06).
- P7 đọc `TransactionRequest`, `HandoffRequest` để tính chỉ số – trong kiến trúc hướng sự kiện (ADR-02), P7 nhận **sự kiện** thay vì đọc trực tiếp CSDL của P5 → ô R này nên được hiện thực qua Message Broker.

## 7. Ứng dụng
- Kiểm tra nhất quán DFD ↔ ERD.
- Gợi ý ranh giới module/dịch vụ và quyền sở hữu dữ liệu.
- Thiết kế phân quyền (vai trò × thực thể).
- Phân tích tác động khi thay đổi một thực thể.

## 8. So sánh
| | Ma trận CRUD | RTM |
|---|---|---|
| Hai trục | Tiến trình × dữ liệu | Yêu cầu × sản phẩm |
| Câu hỏi | Ai làm gì với dữ liệu nào? | Yêu cầu đã hiện thực/kiểm thử chưa? |

## 9. Lỗi tư duy phổ biến
- **Điền theo cảm tính**, không đối chiếu luồng DFD.
- **Nhiều tiến trình cùng C một thực thể** mà không đặt câu hỏi.
- **Bỏ qua hàng/cột trống** – chính chúng là phát hiện quan trọng.
- **Coi R là vô hại** – R trên dữ liệu nhạy cảm cũng cần phân quyền.

## 10. Tóm tắt
- Ma trận CRUD: tiến trình × thực thể, ô ghi C/R/U/D.
- Kiểm tra: mỗi thực thể có C và R; ít nơi C; hàng/cột trống phải giải thích được.
- Gom cụm gợi ý ranh giới module và quyền sở hữu dữ liệu.

**Kỹ năng thực hành cần đạt:** lập ma trận CRUD từ DFD và ERD, áp các quy tắc kiểm tra và rút ra kết luận về ranh giới module.

## 11. Kiến thức liên quan
- Tiếp theo: [Dữ liệu và quy trình](03-du-lieu-va-quy-trinh.md).
- [Ranh giới và trách nhiệm](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/09-ranh-gioi-va-trach-nhiem.md), [Monolith và microservices](../../M8-kien-truc/C2-kieu-kien-truc/03-monolith-microservices.md).
- Nguồn: IBM (1984). *Business Systems Planning – Information Systems Planning Guide* (GE20-0527); Dennis, Wixom & Roth (2018) ch. 6; Martin, J. (1989). *Information Engineering*. Prentice-Hall.

---
[⬅️ Data dictionary](01-data-dictionary.md) · [➡️ Dữ liệu và quy trình](03-du-lieu-va-quy-trinh.md)
