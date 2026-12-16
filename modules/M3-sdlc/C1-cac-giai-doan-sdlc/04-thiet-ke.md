# Giai đoạn thiết kế hệ thống (System Design Phase)

> **M3 · Chương 1 · Khái niệm 4/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân tích yêu cầu](03-phan-tich-yeu-cau.md)
> [⬅️ Phân tích yêu cầu](03-phan-tich-yeu-cau.md) · [➡️ Hiện thực](05-hien-thuc.md)

## 1. Mục tiêu học tập
- Mô tả các hoạt động và sản phẩm của giai đoạn thiết kế.
- Phân biệt thiết kế kiến trúc, thiết kế chi tiết, thiết kế dữ liệu, thiết kế giao diện.
- Hiểu chiến lược thu nhận hệ thống: tự xây, mua, thuê ngoài.

## 2. Bối cảnh
Yêu cầu cho biết "cái gì", nhưng có vô số cách hiện thực. Mỗi cách có đánh đổi về chi phí, hiệu năng, bảo mật, khả năng bảo trì. Giai đoạn thiết kế đưa ra các **quyết định có lý do** để biến yêu cầu thành bản vẽ mà đội phát triển làm theo được.

## 3. Khái niệm cốt lõi
**Giai đoạn thiết kế (Design)** là giai đoạn xác định **hệ thống sẽ được xây như thế nào**: cấu trúc tổng thể, các thành phần và trách nhiệm, dữ liệu, giao diện, công nghệ, cách triển khai – sao cho đáp ứng yêu cầu chức năng và phi chức năng.

## 4. Nguyên lý hoạt động
Các hoạt động chính, từ tổng quát đến chi tiết:
1. **Chọn chiến lược thu nhận:** tự xây, mua, thuê ngoài, hay kết hợp.
2. **Thiết kế kiến trúc:** chia hệ thống thành các khối lớn, chọn kiểu kiến trúc, ghi quyết định (ADR) – [M8](../../M8-kien-truc/README.md).
3. **Thiết kế dữ liệu:** ERD logic → lược đồ vật lý – [M6](../../M6-mo-hinh-du-lieu/README.md).
4. **Thiết kế giao diện:** giao diện người dùng (màn hình, luồng hội thoại) và giao diện hệ thống (API).
5. **Thiết kế chi tiết:** lớp, tương tác, trạng thái – [M7](../../M7-uml/README.md).
6. **Thiết kế bảo mật, vận hành:** kiểm soát truy cập, giám sát, sao lưu.
7. **Rà soát thiết kế (design review):** kiểm tra với yêu cầu (truy vết), với NFR, với các ràng buộc.

NFR là động lực chính của thiết kế kiến trúc: ví dụ NFR-03 (che dữ liệu) dẫn tới ADR-04; NFR-01 (≤3 giây) dẫn tới ADR-02 (ghi kiểm toán bất đồng bộ).

## 5. Phân loại
**Theo mức:**
| Mức | Nội dung | Sơ đồ điển hình |
|---|---|---|
| Thiết kế kiến trúc (high-level) | Các khối lớn, quan hệ, công nghệ chính | C4 Context/Container, Deployment |
| Thiết kế chi tiết (low-level) | Lớp, phương thức, tương tác, trạng thái | Class, Sequence, State Machine |

**Theo đối tượng:** kiến trúc, dữ liệu, giao diện người dùng, giao diện hệ thống, bảo mật, hạ tầng.

**Chiến lược thu nhận:**
| Chiến lược | Ưu | Nhược | BankAssist |
|---|---|---|---|
| Tự xây (custom) | Đúng nhu cầu, làm chủ | Tốn thời gian, cần đội mạnh | Transaction Service, logic điều phối |
| Mua sẵn (packaged / SaaS) | Nhanh, đã kiểm chứng | Ít linh hoạt, phụ thuộc nhà cung cấp | Mô hình LLM, CSDL vector |
| Thuê ngoài (outsourcing) | Bổ sung năng lực | Rủi ro chất lượng, chuyển giao tri thức | Có thể thuê thiết kế giao diện chat |

## 6. Minh họa: từ yêu cầu đến quyết định thiết kế
| Yêu cầu | Quyết định thiết kế | Sản phẩm |
|---|---|---|
| FR-09, BR-03 | Transaction Service gọi Fraud Detection trước khi gửi lệnh | Sequence Diagram chuyển tiền |
| NFR-03 | Mọi lời gọi LLM đi qua bộ che dữ liệu trong module Hiểu ngôn ngữ | ADR-04, Component Diagram |
| NFR-06 | Audit Store chỉ cho ghi thêm | ADR-02, Deployment Diagram |
| FR-01 | Phiên lưu trong Operational Database, hết hạn sau 15 phút | ERD, State Machine `Conversation` |

## 7. Ứng dụng
- Tài liệu thiết kế là **đầu vào của hiện thực** và **cơ sở của kiểm thử tích hợp**.
- **Rà soát thiết kế** phát hiện lỗi khi còn rẻ để sửa.
- ADR lưu **lý do**, giúp người sau hiểu vì sao hệ thống như vậy.

## 8. So sánh
| | Phân tích | Thiết kế |
|---|---|---|
| Không gian | Vấn đề | Giải pháp |
| Sản phẩm | Yêu cầu, mô hình nghiệp vụ | Kiến trúc, đặc tả kỹ thuật |
| Được đánh giá bằng | Xác nhận với bên liên quan | Đáp ứng yêu cầu + chất lượng kỹ thuật |

So sánh kiến trúc với thiết kế chi tiết ở [M8 – Kiến trúc và thiết kế](../../M8-kien-truc/C1-nen-tang-kien-truc/02-kien-truc-va-thiet-ke.md).

## 9. Lỗi tư duy phổ biến
- **Thiết kế không truy vết về yêu cầu**, thêm thành phần "cho hay" không phục vụ yêu cầu nào.
- **Bỏ qua NFR** khi thiết kế, để rồi hệ thống chậm, không an toàn.
- **Thiết kế quá chi tiết quá sớm**, khóa chặt các quyết định chưa cần.
- **Không ghi lý do quyết định.**

## 10. Tóm tắt
- Thiết kế xác định **hệ thống được xây thế nào**.
- Từ kiến trúc → dữ liệu → giao diện → chi tiết → bảo mật/vận hành → rà soát.
- NFR là động lực chính của kiến trúc; mọi quyết định cần truy vết về yêu cầu.
- Chiến lược thu nhận: tự xây, mua, thuê ngoài.

**Kỹ năng thực hành cần đạt:** với mỗi yêu cầu quan trọng, chỉ ra quyết định thiết kế đáp ứng nó và sản phẩm thiết kế ghi lại quyết định đó.

## 11. Kiến thức liên quan
- Tiếp theo: [Hiện thực](05-hien-thuc.md).
- [M8 – Kiến trúc](../../M8-kien-truc/README.md), [M7 – UML](../../M7-uml/README.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 7–8; Sommerville (2015) ch. 6–7.

---
[⬅️ Phân tích yêu cầu](03-phan-tich-yeu-cau.md) · [➡️ Hiện thực](05-hien-thuc.md)
