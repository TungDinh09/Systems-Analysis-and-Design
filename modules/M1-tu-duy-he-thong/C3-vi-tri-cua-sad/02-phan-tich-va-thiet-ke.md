# Phân tích hệ thống và thiết kế hệ thống (Systems Analysis and Systems Design)

> **M1 · Chương 3 · Khái niệm 2/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tư duy hệ thống và phân tích](01-tu-duy-he-thong-va-phan-tich.md)
> [⬅️ Tư duy hệ thống và phân tích](01-tu-duy-he-thong-va-phan-tich.md) · [➡️ SA&D trong kỹ nghệ phần mềm](03-sad-trong-ky-nghe-phan-mem.md)

## 1. Mục tiêu học tập
- Phân biệt phân tích (hiểu vấn đề, xác định "cái gì") và thiết kế (đề xuất giải pháp, xác định "như thế nào").
- Nhận ra đầu vào, đầu ra và câu hỏi đặc trưng của mỗi hoạt động.
- Phân loại một hoạt động cụ thể là phân tích hay thiết kế.
- Hiểu mức thiết kế logic và thiết kế vật lý.

## 2. Bối cảnh
Lỗi đắt nhất trong phần mềm không phải lỗi lập trình mà là **xây sai thứ**: hệ thống chạy đúng đặc tả nhưng không giải quyết được vấn đề. Nguyên nhân thường là nhảy vào giải pháp ("dùng chatbot!", "dùng microservices!") trước khi hiểu vấn đề. Việc tách **phân tích** khỏi **thiết kế** buộc người làm phải trả lời "vấn đề là gì, cần gì" trước khi trả lời "làm thế nào".

## 3. Khái niệm cốt lõi
- **Phân tích hệ thống (Systems Analysis):** quá trình **tìm hiểu** hệ thống hiện tại và nhu cầu nghiệp vụ, để xác định hệ thống mới **phải làm gì** (WHAT). Tập trung vào **không gian vấn đề (problem space)**.
- **Thiết kế hệ thống (Systems Design):** quá trình **xác định hệ thống sẽ được xây như thế nào** (HOW) để đáp ứng kết quả phân tích: cấu trúc, thành phần, dữ liệu, giao diện, công nghệ. Tập trung vào **không gian giải pháp (solution space)**.

**Hình ảnh trực giác:** bác sĩ **chẩn đoán** (phân tích) trước khi **kê đơn** (thiết kế). Kê đơn trước khi chẩn đoán là nguy hiểm, dù đơn thuốc có hay đến đâu.

**Mô hình tư duy – hai câu hỏi:**
- Câu trả lời **vẫn đúng dù chọn công nghệ nào** → phân tích. Ví dụ: "khách phải xác thực OTP trước khi chuyển tiền".
- Câu trả lời **phụ thuộc vào lựa chọn giải pháp** → thiết kế. Ví dụ: "OTP được lưu trong bảng `OtpChallenge` với thời hạn 5 phút, kiểm tra tại Transaction Service".

## 4. Nguyên lý hoạt động
```mermaid
flowchart LR
    P["Vấn đề nghiệp vụ"] --> A["PHÂN TÍCH<br/>(cái gì)"]
    A -->|"yêu cầu, mô hình nghiệp vụ"| D["THIẾT KẾ<br/>(như thế nào)"]
    D -->|"đặc tả thiết kế"| I["Hiện thực"]
    D -.->|"phát hiện yêu cầu mâu thuẫn hoặc thiếu"| A
```
**Cách đọc:** phân tích cho ra yêu cầu, thiết kế biến yêu cầu thành đặc tả giải pháp. Mũi tên nét đứt thể hiện **vòng lặp**: khi thiết kế thường phát hiện yêu cầu chưa rõ và phải quay lại phân tích. Trong thực tế hai hoạt động **đan xen**, không phải tuần tự tuyệt đối.

**Hai mức thiết kế:**
- **Thiết kế logic (Logical design):** mô tả giải pháp **độc lập với công nghệ cụ thể**: các khối chức năng, dữ liệu logic, giao diện ở mức khái niệm.
- **Thiết kế vật lý (Physical design):** gắn với **công nghệ cụ thể**: hệ quản trị CSDL, ngôn ngữ, máy chủ, giao thức.

## 5. Phân loại hoạt động và sản phẩm
| | Phân tích | Thiết kế logic | Thiết kế vật lý |
|---|---|---|---|
| Câu hỏi | Vấn đề là gì? Cần gì? | Giải pháp gồm khối nào, dữ liệu gì? | Dùng công nghệ gì, đặt ở đâu? |
| Sản phẩm điển hình | Yêu cầu (BR, FR, NFR), use case, Context Diagram, DFD, ERD khái niệm, BPMN hiện trạng/mục tiêu | Kiến trúc chức năng, ERD logic, Class Diagram, Sequence Diagram | Lược đồ CSDL vật lý, Deployment Diagram, đặc tả API |
| Người đọc chính | Bên liên quan nghiệp vụ | Kiến trúc sư, trưởng nhóm | Lập trình viên, vận hành |

## 6. Minh họa: phân loại hoạt động trong dự án BankAssist
| Hoạt động | Loại | Lý do |
|---|---|---|
| Phỏng vấn trưởng bộ phận CSKH về các loại cuộc gọi | Phân tích | Tìm hiểu vấn đề |
| Viết FR-09 "kiểm tra rủi ro trước khi gửi lệnh chuyển" | Phân tích | Nói "cái gì", không nói "thế nào" |
| Vẽ DFD của quy trình chuyển tiền | Phân tích | Mô hình nghiệp vụ, độc lập công nghệ |
| Quyết định tách Transaction Service riêng (ADR-01) | Thiết kế logic | Chọn cấu trúc giải pháp |
| Vẽ Sequence Diagram Backend → Transaction Service → Fraud Detection | Thiết kế logic | Mô tả cách các khối tương tác |
| Chọn PostgreSQL cho Operational Database | Thiết kế vật lý | Gắn công nghệ cụ thể |
| Đặt Transaction Service ở vùng mạng bảo mật cao | Thiết kế vật lý | Quyết định hạ tầng |

## 7. Ứng dụng
- **Viết yêu cầu:** kiểm tra mỗi câu – nếu nó nói đến công nghệ cụ thể mà không phải ràng buộc thật, đó là thiết kế lọt vào yêu cầu.
- **Lập kế hoạch:** dành thời gian phân tích tương xứng với độ mơ hồ của vấn đề.
- **Review tài liệu:** tách người duyệt – nghiệp vụ duyệt phân tích, kỹ thuật duyệt thiết kế.

## 8. So sánh
| | Phân tích | Thiết kế |
|---|---|---|
| Không gian | Vấn đề | Giải pháp |
| Câu hỏi | Cái gì? Vì sao? | Như thế nào? |
| Phụ thuộc công nghệ | Không | Có (tăng dần từ logic đến vật lý) |
| Lỗi nếu bỏ qua | Xây đúng cách một thứ sai | Xây hệ thống không vận hành được, khó bảo trì |
| Kiểm tra bằng | **Xác nhận (validation)**: đúng nhu cầu chưa? | **Kiểm chứng (verification)**: đúng đặc tả chưa? |

Validation và verification được học kỹ ở [M4](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/09-xac-nhan-kiem-chung.md).

## 9. Lỗi tư duy phổ biến
- **Nhảy vào giải pháp:** "Khách muốn chatbot dùng GPT" là giải pháp; nhu cầu thật là "giảm thời gian chờ cho câu hỏi lặp lại".
- **Yêu cầu chứa thiết kế:** "Hệ thống phải dùng Redis để lưu OTP" – trừ khi đó là ràng buộc bắt buộc, đây là quyết định thiết kế.
- **Coi phân tích và thiết kế là hai giai đoạn tách biệt tuyệt đối**, không cho phép quay lại.
- **Nghĩ phân tích chỉ là viết tài liệu**; thực chất là **hiểu**, tài liệu chỉ là kết quả.

## 10. Tóm tắt
- **Phân tích** = hiểu vấn đề, xác định **cái gì**. **Thiết kế** = đề xuất giải pháp, xác định **như thế nào**.
- Thiết kế có hai mức: **logic** (độc lập công nghệ) và **vật lý** (gắn công nghệ).
- Hai hoạt động đan xen, có vòng lặp.

**Kỹ năng thực hành cần đạt:** phân loại một câu hoặc một sản phẩm tài liệu là phân tích, thiết kế logic hay thiết kế vật lý, và sửa yêu cầu bị lẫn thiết kế.

## 11. Kiến thức liên quan
- Tiếp theo: [SA&D trong kỹ nghệ phần mềm](03-sad-trong-ky-nghe-phan-mem.md).
- [Giai đoạn phân tích yêu cầu](../../M3-sdlc/C1-cac-giai-doan-sdlc/03-phan-tich-yeu-cau.md), [Giai đoạn thiết kế](../../M3-sdlc/C1-cac-giai-doan-sdlc/04-thiet-ke.md).
- [Kiến trúc và thiết kế](../../M8-kien-truc/C1-nen-tang-kien-truc/02-kien-truc-va-thiet-ke.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 1; Valacich & George (2020) ch. 1.

---
[⬅️ Tư duy hệ thống và phân tích](01-tu-duy-he-thong-va-phan-tich.md) · [➡️ SA&D trong kỹ nghệ phần mềm](03-sad-trong-ky-nghe-phan-mem.md)
