# Xác định ranh giới và trách nhiệm (Identifying Boundaries and Responsibilities)

> **M2 · Chương 1 · Khái niệm 9/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Ranh giới](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md), [Cohesion](07-do-ket-dinh-cohesion.md), [Coupling](08-do-phu-thuoc-coupling.md)
> [⬅️ Độ phụ thuộc](08-do-phu-thuoc-coupling.md) · [➡️ Chương 2](../C2-ky-thuat-phan-ra/00-tong-quan.md)

## 1. Mục tiêu học tập
- Áp dụng khái niệm ranh giới cho **bên trong** hệ thống: ranh giới giữa các hệ thống con.
- Gán trách nhiệm cho từng phần theo nguyên tắc "một trách nhiệm, một chủ".
- Dùng ma trận trách nhiệm để phát hiện chồng lấn và khoảng trống.
- Nhận ra các heuristic (quy tắc kinh nghiệm) để vạch ranh giới tốt.

## 2. Bối cảnh
Ở M1, ranh giới tách hệ thống khỏi môi trường. Khi phân rã, ta vạch thêm **ranh giới bên trong**: giữa các hệ thống con, module, dịch vụ. Vạch sai, ta có hai module cùng làm một việc (chồng lấn) hoặc một việc không ai làm (khoảng trống). Trong tổ chức, đây cũng là nguồn gốc của câu "không phải việc của tôi". Chương này tổng hợp các khái niệm của chương 1 thành một kỹ năng thực hành.

## 3. Khái niệm cốt lõi
- **Trách nhiệm (Responsibility):** một nghĩa vụ mà một phần của hệ thống **phải thực hiện** (làm một việc) hoặc **phải biết** (nắm giữ một thông tin).
- **Ranh giới trách nhiệm:** đường phân chia sao cho mỗi trách nhiệm thuộc về **đúng một** phần.
- **Chủ sở hữu (Owner):** phần duy nhất được quyền **thay đổi** một dữ liệu hoặc **quyết định** một quy tắc. Phần khác muốn dùng phải hỏi qua giao diện.

**Hình ảnh trực giác:** trong một bệnh viện, chỉ khoa xét nghiệm được ghi kết quả xét nghiệm; các khoa khác **đọc** kết quả qua hệ thống. Nếu khoa nào cũng được sửa kết quả, không ai tin kết quả nữa.

**Mô hình tư duy – "ai là nguồn sự thật?":** với mỗi dữ liệu và mỗi quy tắc, hỏi: ai là **nguồn sự thật duy nhất (single source of truth)**?

## 4. Nguyên lý hoạt động
**Các heuristic để vạch ranh giới tốt:**
1. **Gom theo lý do thay đổi:** những thứ thay đổi cùng nhau thì ở cùng nhau (cohesion cao).
2. **Tách theo tốc độ thay đổi:** phần thay đổi nhanh (prompt AI, nội dung tri thức) tách khỏi phần cần ổn định (quy tắc giao dịch).
3. **Tách theo mức độ rủi ro/bảo mật:** phần nhạy cảm (giao dịch tài chính) được cô lập.
4. **Dữ liệu đi cùng chủ của nó:** phần nào quyết định về dữ liệu thì sở hữu dữ liệu đó.
5. **Giao tiếp qua giao diện tối thiểu** (coupling thấp).
6. **Theo ngôn ngữ nghiệp vụ** [Mở rộng]: nơi một từ đổi nghĩa thường là nơi nên đặt ranh giới. Trong thiết kế hướng miền (Domain-Driven Design), vùng mà một tập thuật ngữ có nghĩa nhất quán gọi là **bounded context**.

**Ma trận trách nhiệm:** liệt kê trách nhiệm (hàng) × phần hệ thống (cột), đánh dấu chủ sở hữu. Mỗi hàng phải có **đúng một** chủ.

## 5. Phân loại trách nhiệm
| Loại | Câu hỏi | Ví dụ BankAssist |
|---|---|---|
| **Biết (Knowing)** | Ai nắm giữ thông tin này? | Ai biết trạng thái của một yêu cầu giao dịch? |
| **Làm (Doing)** | Ai thực hiện việc này? | Ai gửi lệnh chuyển tới Core Banking? |
| **Quyết định (Deciding)** | Ai áp quy tắc này? | Ai quyết định có cần OTP? |
| **Điều phối (Coordinating)** | Ai sắp xếp các bước? | Ai quyết định gọi Tri thức hay Giao dịch cho một câu hỏi? |

Mô hình **RACI** trong quản lý (Responsible – Accountable – Consulted – Informed) [Mở rộng] áp dụng cùng ý tưởng cho con người.

## 6. Minh họa: ma trận trách nhiệm BankAssist
| Trách nhiệm | 1 Hội thoại | 2 Hiểu ngôn ngữ | 3 Tri thức | 4 Giao dịch | 5 Chuyển giao | 6 Giám sát |
|---|---|---|---|---|---|---|
| Giữ ngữ cảnh phiên | **Chủ** | đọc | | | đọc | |
| Xác định ý định | | **Chủ** | | | | |
| Che dữ liệu trước khi gửi LLM | | **Chủ** | dùng chung cơ chế | | dùng chung cơ chế | |
| Điều phối: gọi Tri thức hay Giao dịch | **Chủ** | | | | | |
| Quyết định có cần OTP | | | | **Chủ** | | |
| Trạng thái `TransactionRequest` | | | | **Chủ** | | đọc (qua sự kiện) |
| Nội dung tài liệu tri thức | | | **Chủ** | | | |
| Tóm tắt hội thoại cho nhân viên | | | | | **Chủ** | |
| Bản ghi kiểm toán | | | | | | **Chủ** |

**Phát hiện từ ma trận:**
- "Che dữ liệu" được Tri thức và Chuyển giao cũng cần (vì chúng cũng gọi LLM). Quyết định: 2 Hiểu ngôn ngữ **sở hữu cơ chế che dữ liệu**, các phần khác **dùng chung** thay vì tự viết lại. Nếu không có ma trận, rất dễ có ba bộ che dữ liệu khác nhau.
- "Điều phối" ban đầu không ai sở hữu – một **khoảng trống**. Gán cho 1 Hội thoại.

## 7. Ứng dụng
- **Sau khi phân rã:** lập ma trận trách nhiệm để kiểm tra.
- **Khi thiết kế dữ liệu:** mỗi thực thể có đúng một chủ ([CRUD matrix](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md) giúp kiểm tra điều này).
- **Khi thiết kế kiến trúc:** ranh giới trách nhiệm trở thành ranh giới module/dịch vụ.
- **Khi có sự cố:** biết ngay phần nào chịu trách nhiệm.

## 8. So sánh
| | Ranh giới hệ thống (M1) | Ranh giới trách nhiệm (chương này) |
|---|---|---|
| Tách | Hệ thống với môi trường | Các phần bên trong hệ thống |
| Quyết định bởi | Phạm vi dự án | Cohesion, coupling, rủi ro, tốc độ thay đổi |
| Thể hiện ở | Context Diagram | FDD, ma trận trách nhiệm, C4 Container/Component |

## 9. Lỗi tư duy phổ biến
- **Hai chủ cho một dữ liệu** – dẫn tới dữ liệu mâu thuẫn.
- **Trách nhiệm "mồ côi"**: điều phối, xử lý lỗi, dọn dẹp dữ liệu hết hạn – thường bị quên.
- **Vạch ranh giới theo cơ cấu tổ chức hiện tại** mà không xét chức năng. [Mở rộng] *Định luật Conway*: hệ thống có xu hướng phản chiếu cấu trúc giao tiếp của tổ chức tạo ra nó – cần ý thức điều này để quyết định có chủ đích.
- **Tập trung mọi quyết định vào một "bộ não" trung tâm**, tạo ra một module kết dính thấp, coupling cao.

## 10. Tóm tắt
- Mỗi trách nhiệm (biết, làm, quyết định, điều phối) có **đúng một chủ**.
- Heuristic: gom theo lý do thay đổi, tách theo tốc độ thay đổi và mức rủi ro, dữ liệu đi theo chủ.
- **Ma trận trách nhiệm** phát hiện chồng lấn và khoảng trống.

**Kỹ năng thực hành cần đạt:** lập ma trận trách nhiệm cho một phương án phân rã và chỉ ra chồng lấn, khoảng trống.

## 11. Kiến thức liên quan
- Chương tiếp theo: [Kỹ thuật phân rã](../C2-ky-thuat-phan-ra/00-tong-quan.md).
- [CRUD matrix](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md).
- [Trách nhiệm và phụ thuộc thành phần](../../M8-kien-truc/C1-nen-tang-kien-truc/04-trach-nhiem-va-phu-thuoc.md).
- Nguồn: Wirfs-Brock & McKean (2003) *Object Design: Roles, Responsibilities, and Collaborations*; Evans (2003) *Domain-Driven Design*; Conway (1968).

---
[⬅️ Độ phụ thuộc](08-do-phu-thuoc-coupling.md) · [➡️ Chương 2: Kỹ thuật phân rã](../C2-ky-thuat-phan-ra/00-tong-quan.md)
