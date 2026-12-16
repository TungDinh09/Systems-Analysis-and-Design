# Trách nhiệm và phụ thuộc (Responsibility & Dependency)

> **M8 · Chương 1 · Khái niệm 4/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Cohesion](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/07-do-ket-dinh-cohesion.md), [Coupling](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md), [Ranh giới và trách nhiệm](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/09-ranh-gioi-va-trach-nhiem.md)
> [⬅️ Kiến trúc chức năng](03-kien-truc-chuc-nang.md) · [➡️ Interface và API](05-interface-va-api.md)

## 1. Mục tiêu học tập
- Áp dụng nguyên tắc một trách nhiệm (Single Responsibility) ở mức thành phần.
- Phân tích hướng phụ thuộc; phát hiện phụ thuộc vòng.
- Áp dụng nguyên lý đảo ngược phụ thuộc (Dependency Inversion) để bảo vệ lõi nghiệp vụ.

## 2. Bối cảnh
M2 dạy cohesion và coupling ở mức khái niệm. Ở mức kiến trúc, câu hỏi trở nên cụ thể: **thành phần A được phép gọi B không? Nếu B thay đổi, những ai phải sửa?** Kiểm soát hướng phụ thuộc là công cụ chính để giữ hệ thống dễ thay đổi.

## 3. Khái niệm cốt lõi
**Trách nhiệm (responsibility):** việc mà một thành phần **cam kết làm** và **thông tin nó sở hữu**. Một thành phần tốt có **một lý do để thay đổi** (Martin: Single Responsibility Principle – SRP, mở rộng ở mức thành phần thành Common Closure Principle).

**Phụ thuộc (dependency):** A phụ thuộc B nếu A **cần** B để hoạt động hoặc biên dịch; thay đổi B có thể buộc A thay đổi.

**Ba nguyên tắc chính ở mức thành phần (Martin, 2017):**
| Nguyên tắc | Nội dung |
|---|---|
| ADP – Acyclic Dependencies Principle | Đồ thị phụ thuộc **không có vòng** |
| SDP – Stable Dependencies Principle | Phụ thuộc theo hướng **ổn định hơn** |
| DIP – Dependency Inversion Principle | Mã chính sách cấp cao không phụ thuộc chi tiết cấp thấp; **cả hai phụ thuộc trừu tượng (interface)** |

## 4. Nguyên lý hoạt động
- **Sở hữu dữ liệu:** mỗi thực thể có đúng một thành phần chủ (ghi được); thành phần khác chỉ đọc qua giao diện. Ma trận CRUD ở [M6](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md) là công cụ kiểm tra.
- **Phụ thuộc vòng** làm hai thành phần thực chất là một: không thể phát hành, kiểm thử, hiểu riêng.
- **Đảo ngược phụ thuộc:** thay vì lõi nghiệp vụ gọi thẳng thư viện LLM của một nhà cung cấp, lõi định nghĩa interface `LanguageModelPort`; bộ chuyển đổi (adapter) cho từng nhà cung cấp hiện thực interface đó. Đổi nhà cung cấp → chỉ đổi adapter.

## 5. Phân loại phụ thuộc
| Loại | Ví dụ | Mức gắn kết |
|---|---|---|
| Đồng bộ lúc chạy (gọi API) | Assistant Backend → Transaction Service | Cao: B chết thì A lỗi |
| Bất đồng bộ qua sự kiện | Transaction Service → Broker → Audit | Thấp: B chết, A vẫn chạy |
| Dữ liệu dùng chung (shared DB) | Hai dịch vụ cùng ghi một bảng | Rất cao, ẩn – tránh |
| Lúc biên dịch (thư viện) | Dùng chung thư viện masking | Trung bình |

## 6. Minh họa: phụ thuộc trong BankAssist và một phụ thuộc vòng cần tránh
```mermaid
flowchart TB
    CONV["Conversation"] --> LANG["Language Understanding"]
    CONV --> KNOW["Knowledge"]
    KNOW --> LANG
    CONV --> HAND["Handoff"]
    CONV --> TS["Transaction Service"]
    LANG --> PORT["«interface»<br/>LanguageModelPort"]
    ADP1["Adapter nhà cung cấp A"] -.->|"hiện thực"| PORT
    HAND -. "❌ nếu Handoff gọi ngược<br/>Conversation để lấy lịch sử" .-> CONV
```
**Cách đọc:** mũi tên liền là "phụ thuộc vào". Đồ thị chính không có vòng. Mũi tên nét đứt từ Adapter tới interface là **đảo ngược phụ thuộc**: Language Understanding chỉ biết interface, không biết nhà cung cấp cụ thể. Mũi tên nét đứt có ký hiệu ❌ là thiết kế sai cần tránh: nếu Handoff gọi ngược Conversation thì Conversation ↔ Handoff tạo vòng. Cách sửa: Conversation **truyền** lịch sử (đã che) khi gọi Handoff, hoặc Handoff đọc qua interface chỉ-đọc.

## 7. Ứng dụng
- Đánh giá thiết kế: vẽ đồ thị phụ thuộc, tìm vòng, tìm thành phần bị phụ thuộc quá nhiều.
- Thiết kế kiến trúc lục giác/cổng-bộ chuyển đổi (Hexagonal, Ports & Adapters) dựa trên DIP.
- Tự động kiểm tra phụ thuộc trong CI bằng công cụ kiểm tra kiến trúc.

## 8. So sánh
| | Cohesion | Coupling | Hướng phụ thuộc |
|---|---|---|---|
| Hỏi | Bên trong có liên quan không | Giữa các khối buộc chặt bao nhiêu | Ai biết ai |
| Mục tiêu | Cao | Thấp | Hướng về phần ổn định, không vòng |

## 9. Lỗi tư duy phổ biến
- **Dùng chung CSDL giữa dịch vụ** – phụ thuộc ẩn mạnh nhất.
- **Thành phần "Utils/Common" phình to** – mọi thứ phụ thuộc vào nó, không ai dám sửa.
- **Lõi nghiệp vụ phụ thuộc framework/nhà cung cấp** – đổi nhà cung cấp phải viết lại lõi.

## 10. Tóm tắt
- Trách nhiệm = việc cam kết + dữ liệu sở hữu; một lý do để thay đổi.
- Phụ thuộc không vòng, hướng về phần ổn định; đảo ngược phụ thuộc bằng interface.
- Phụ thuộc bất đồng bộ lỏng hơn đồng bộ; shared DB là phụ thuộc ẩn nguy hiểm.

**Kỹ năng thực hành cần đạt:** vẽ đồ thị phụ thuộc giữa các thành phần, phát hiện vòng và đề xuất cách phá vòng.

## 11. Kiến thức liên quan
- Tiếp theo: [Interface và API](05-interface-va-api.md).
- [Component Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md), [Layered](../C2-kieu-kien-truc/01-layered.md).
- Nguồn: Martin, R. C. (2017). *Clean Architecture*, ch. 7–14; Cockburn, A. (2005). Hexagonal Architecture; Parnas, D. L. (1972). On the Criteria To Be Used in Decomposing Systems into Modules. *CACM*, 15(12).

---
[⬅️ Kiến trúc chức năng](03-kien-truc-chuc-nang.md) · [➡️ Interface và API](05-interface-va-api.md)
