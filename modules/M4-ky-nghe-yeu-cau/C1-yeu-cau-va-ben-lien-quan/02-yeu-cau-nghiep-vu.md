# Yêu cầu nghiệp vụ (Business Requirement)

> **M4 · Chương 1 · Khái niệm 2/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu](01-yeu-cau-requirement.md)
> [⬅️ Yêu cầu](01-yeu-cau-requirement.md) · [➡️ Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md)

## 1. Mục tiêu học tập
- Định nghĩa yêu cầu nghiệp vụ và vai trò "kim chỉ nam" của nó.
- Viết yêu cầu nghiệp vụ đo được (dạng mục tiêu SMART).
- Nối yêu cầu nghiệp vụ với các yêu cầu bên dưới.

## 2. Bối cảnh
Một dự án có thể làm đúng mọi chức năng mà vẫn thất bại nếu không mang lại giá trị cho tổ chức. Yêu cầu nghiệp vụ trả lời **"Vì sao tổ chức bỏ tiền cho dự án này?"** – và là thước đo cuối cùng của thành công.

## 3. Khái niệm cốt lõi
**Yêu cầu nghiệp vụ (Business requirement)** là phát biểu về **mục tiêu, mục đích hoặc kết quả mong muốn ở mức tổ chức** mà dự án phải góp phần đạt được. Nó thuộc về **nhà tài trợ và lãnh đạo**, không mô tả chức năng hệ thống.

Thường viết dưới dạng **mục tiêu SMART**: Cụ thể (Specific), Đo được (Measurable), Khả thi (Achievable), Liên quan (Relevant), Có thời hạn (Time-bound).

## 4. Nguyên lý hoạt động
- Xuất phát từ **tuyên bố vấn đề** ở [giai đoạn lập kế hoạch](../../M3-sdlc/C1-cac-giai-doan-sdlc/02-lap-ke-hoach-kha-thi.md).
- Là **gốc của cây truy vết**: mọi yêu cầu bên dưới phải góp phần vào ít nhất một BR.
- Dùng để **ưu tiên**: yêu cầu đóng góp nhiều vào BR quan trọng được làm trước.
- Đo ở **đánh giá sau triển khai**.

## 5. Phân loại
| Loại | Ví dụ |
|---|---|
| Tăng doanh thu | Tăng tỷ lệ khách dùng thêm sản phẩm |
| Giảm chi phí | Giảm cuộc gọi tổng đài |
| Tăng chất lượng dịch vụ | Phục vụ 24/7, giảm thời gian chờ |
| Tuân thủ / giảm rủi ro | Không để xảy ra giao dịch trái phép |

## 6. Minh họa: BR của BankAssist
| Mã | Yêu cầu nghiệp vụ | Đo bằng |
|---|---|---|
| BR-01 | Giảm 40% số cuộc gọi tổng đài thuộc nhóm yêu cầu lặp lại trong 12 tháng sau khi ra mắt | Số cuộc gọi theo nhóm lý do |
| BR-02 | Phục vụ khách hàng 24/7 cho các yêu cầu trong phạm vi | Tỷ lệ yêu cầu được xử lý ngoài giờ hành chính |
| BR-03 | Không làm tăng tỷ lệ tổn thất do gian lận trên kênh số | Tỷ lệ tổn thất gian lận trước và sau ra mắt |
| BR-04 | Tuân thủ quy định về giao dịch điện tử và bảo vệ dữ liệu cá nhân | Kết quả kiểm toán tuân thủ, số vi phạm |

BR-01 là mục tiêu SMART đầy đủ (có con số, có thời hạn). BR-02, BR-03, BR-04 cần **cột "Đo bằng"** để trở thành đo được – đây là việc nhà phân tích làm cùng nhà tài trợ.

**Truy vết xuống (theo cột "Truy vết về" trong [sổ đăng ký case study](../../../case-study/bankassist.md)):** BR-01 ← FR-03 (hỏi đáp), FR-04 (tra số dư), FR-10 (khóa thẻ)…; BR-03 ← FR-08 (OTP), FR-09 (kiểm tra rủi ro), FR-10; BR-04 ← FR-08, FR-13 (nhật ký kiểm toán), cùng NFR-03, NFR-04.

## 7. Ứng dụng
- **Phạm vi:** đề xuất chức năng mới → hỏi "nó phục vụ BR nào?".
- **Ưu tiên** backlog.
- **Tiêu chí thành công dự án** và tiêu chí mở rộng khi triển khai theo đợt.

## 8. So sánh
| | Yêu cầu nghiệp vụ | Yêu cầu chức năng |
|---|---|---|
| Chủ thể | Tổ chức | Hệ thống |
| Ví dụ | Giảm 40% cuộc gọi | Hệ thống trả lời câu hỏi từ Kho tri thức |
| Đo khi nào | Sau vận hành nhiều tháng | Khi kiểm thử |
| Hệ thống đạt FR có chắc đạt BR? | — | Không – còn phụ thuộc người dùng, giả định |

## 9. Lỗi tư duy phổ biến
- **Viết BR như chức năng** ("Xây chatbot") – đó là giải pháp.
- **BR không đo được** ("Nâng cao trải nghiệm").
- **Coi đạt mọi FR là đạt BR.**
- **Không có đường truy vết từ FR lên BR.**

## 10. Tóm tắt
- Yêu cầu nghiệp vụ = mục tiêu ở mức tổ chức, trả lời "vì sao".
- Viết theo SMART; là gốc của truy vết và ưu tiên.
- Đạt FR là cần nhưng chưa đủ để đạt BR.

**Kỹ năng thực hành cần đạt:** viết lại một mục tiêu mơ hồ thành BR SMART và chỉ ra FR nào góp phần vào nó.

## 11. Kiến thức liên quan
- Tiếp theo: [Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md).
- [Giải quyết vấn đề](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/01-giai-quyet-van-de.md), [Ưu tiên hóa](../C2-thu-thap-va-quan-ly-yeu-cau/08-uu-tien-hoa.md).
- Nguồn: IIBA (2015). *BABOK v3* §2.3; Wiegers & Beatty (2013) ch. 5; Doran, G. T. (1981). There's a S.M.A.R.T. way to write management's goals and objectives. *Management Review*, 70(11).

---
[⬅️ Yêu cầu](01-yeu-cau-requirement.md) · [➡️ Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md)
