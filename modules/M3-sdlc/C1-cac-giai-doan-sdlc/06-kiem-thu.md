# Giai đoạn kiểm thử (Testing Phase)

> **M3 · Chương 1 · Khái niệm 6/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hiện thực](05-hien-thuc.md)
> [⬅️ Hiện thực](05-hien-thuc.md) · [➡️ Triển khai](07-trien-khai.md)

## 1. Mục tiêu học tập
- Phân biệt kiểm chứng (verification) và xác nhận (validation).
- Nêu các mức kiểm thử và mô hình chữ V.
- Thấy mối liên hệ trực tiếp giữa yêu cầu và ca kiểm thử.

## 2. Bối cảnh
Kiểm thử là cách tổ chức **có bằng chứng** rằng hệ thống đúng trước khi đưa cho khách hàng. Với ngân hàng, lỗi lọt ra ngoài có thể gây mất tiền, phạt pháp lý, mất uy tín. Nhà phân tích quan tâm vì **yêu cầu chính là thước đo** của kiểm thử: yêu cầu không kiểm thử được thì không có cách chứng minh hệ thống đạt.

## 3. Khái niệm cốt lõi
**Kiểm thử (Testing)** là hoạt động **chạy hệ thống hoặc thành phần trong điều kiện xác định** để so sánh kết quả thực tế với kết quả mong đợi, nhằm phát hiện lỗi và đánh giá chất lượng.

Hai câu hỏi khác nhau (Boehm, 1979):
- **Kiểm chứng (Verification):** *"Ta có xây sản phẩm đúng cách không?"* – đúng với đặc tả.
- **Xác nhận (Validation):** *"Ta có xây đúng sản phẩm không?"* – đúng với nhu cầu thực.

## 4. Nguyên lý hoạt động
**Mô hình chữ V (V-model):** mỗi giai đoạn phía trái (đặc tả) tương ứng một mức kiểm thử phía phải.
```mermaid
flowchart LR
    R["Yêu cầu nghiệp vụ<br/>và người dùng"] -.->|"là cơ sở của"| UAT["Kiểm thử<br/>chấp nhận"]
    S["Đặc tả hệ thống<br/>FR, NFR"] -.->|"là cơ sở của"| ST["Kiểm thử<br/>hệ thống"]
    A["Thiết kế<br/>kiến trúc"] -.->|"là cơ sở của"| IT["Kiểm thử<br/>tích hợp"]
    D["Thiết kế<br/>chi tiết"] -.->|"là cơ sở của"| UT["Kiểm thử<br/>đơn vị"]
    R --> S --> A --> D --> C["Mã nguồn"]
    C --> UT --> IT --> ST --> UAT
```
**Cách đọc:** mũi tên liền là trình tự làm việc (xuống bên trái, lên bên phải); mũi tên nét đứt cho biết mỗi tài liệu đặc tả là **cơ sở để viết ca kiểm thử** cho mức tương ứng. Ca kiểm thử nên được **chuẩn bị ngay khi tài liệu đặc tả hoàn thành**, không đợi tới khi có mã.

Một **ca kiểm thử (test case)** gồm: mã, yêu cầu được kiểm tra, điều kiện đầu, các bước, dữ liệu, kết quả mong đợi.

## 5. Phân loại
**Theo mức:**
| Mức | Kiểm tra | Ai làm |
|---|---|---|
| Đơn vị (Unit) | Một hàm/lớp | Lập trình viên |
| Tích hợp (Integration) | Giao tiếp giữa thành phần/hệ thống | Lập trình viên, kiểm thử viên |
| Hệ thống (System) | Toàn hệ thống so với FR, NFR | Đội kiểm thử |
| Chấp nhận (Acceptance, UAT) | Hệ thống đáp ứng nhu cầu nghiệp vụ | Người dùng, bên nghiệp vụ |

**Theo mục tiêu:** chức năng; hiệu năng (NFR-01, NFR-05); bảo mật (NFR-03, NFR-04); khả dụng (NFR-02); ngôn ngữ (NFR-07); hồi quy (regression – sửa chỗ này có làm hỏng chỗ khác không).

**Theo cách nhìn:** hộp đen (black-box – dựa trên đặc tả, không nhìn mã) và hộp trắng (white-box – dựa trên cấu trúc mã).

**Đặc thù hệ thống AI [Mở rộng]:** kết quả LLM không cố định, nên ngoài kiểm thử truyền thống còn cần **đánh giá (evaluation)** trên bộ câu hỏi mẫu: tỷ lệ trả lời đúng, có trích nguồn (FR-03, NFR-08), có từ chối thay vì bịa khi không đủ căn cứ, có bị lộ dữ liệu (NFR-03).

## 6. Minh họa: ca kiểm thử từ RULE-02
| Mã | TC-UC04-03 |
|---|---|
| Yêu cầu | FR-06, FR-09, RULE-02 (UC-04 Chuyển tiền) |
| Điều kiện đầu | Khách đã đăng nhập; người nhận chưa có trong danh bạ; điểm rủi ro giả lập = 30 |
| Bước | Yêu cầu chuyển 10.000.000 đ tới người nhận mới |
| Kết quả mong đợi | Hệ thống hiển thị bước xác nhận lại thông tin người nhận **và** yêu cầu OTP; `TransactionRequest` chuyển `RiskChecking → AwaitingOtp` |

Một yêu cầu thường sinh **nhiều** ca kiểm thử: trường hợp chuẩn, biên (đúng 50 triệu), ngoại lệ (OTP sai 3 lần).

## 7. Ứng dụng
- **RTM** nối yêu cầu với ca kiểm thử để biết yêu cầu nào chưa được kiểm thử.
- **Tiêu chí chấp nhận** trong user story là bản nháp của ca kiểm thử chấp nhận.
- **Kiểm thử tự động** chạy trong CI để bắt lỗi hồi quy.

## 8. So sánh
| | Kiểm chứng (Verification) | Xác nhận (Validation) |
|---|---|---|
| Câu hỏi | Đúng đặc tả? | Đúng nhu cầu? |
| Ví dụ | Hệ thống có yêu cầu OTP khi số tiền >50 triệu như đặc tả | Khách hàng thấy bước OTP đó hợp lý, không gây bỏ dở |
| Kỹ thuật | Rà soát, kiểm thử hệ thống | Kiểm thử chấp nhận, thí điểm, mẫu thử |

## 9. Lỗi tư duy phổ biến
- **Kiểm thử chứng minh hệ thống không có lỗi.** Dijkstra: kiểm thử chỉ cho thấy sự hiện diện của lỗi, không chứng minh sự vắng mặt của lỗi.
- **Chỉ kiểm thử trường hợp chuẩn**, bỏ qua biên và ngoại lệ.
- **Để kiểm thử tới cuối dự án.**
- **Bỏ qua NFR** vì "khó kiểm thử".

## 10. Tóm tắt
- Kiểm thử so sánh kết quả thực tế với mong đợi; gồm **kiểm chứng** (đúng đặc tả) và **xác nhận** (đúng nhu cầu).
- Bốn mức: đơn vị, tích hợp, hệ thống, chấp nhận – tương ứng các tài liệu đặc tả theo mô hình chữ V.
- Yêu cầu là cơ sở của ca kiểm thử; hệ thống AI cần thêm đánh giá chất lượng câu trả lời.

**Kỹ năng thực hành cần đạt:** viết ca kiểm thử chuẩn, biên và ngoại lệ từ một yêu cầu hoặc quy tắc nghiệp vụ.

## 11. Kiến thức liên quan
- Tiếp theo: [Triển khai](07-trien-khai.md).
- [Kiểm chứng và xác nhận yêu cầu](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/09-xac-nhan-kiem-chung.md), [Từ mơ hồ đến kiểm thử được](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/10-tu-mo-ho-den-kiem-thu-duoc.md).
- [Decision Table](../../M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md) – sinh ca kiểm thử từ bảng quyết định.
- Nguồn: Sommerville (2015) ch. 8; Boehm (1979); ISO/IEC/IEEE 29119.

---
[⬅️ Hiện thực](05-hien-thuc.md) · [➡️ Triển khai](07-trien-khai.md)
