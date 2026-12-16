# Chọn sơ đồ theo góc nhìn (Choosing Diagrams by Viewpoint)

> **M9 · Chương 1 · Khái niệm 4/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Kiến trúc là gì](../../M8-kien-truc/C1-nen-tang-kien-truc/01-kien-truc-la-gi.md) (view, viewpoint), [C4 và UML](../../M8-kien-truc/C3-c4-va-trien-khai/05-c4-va-uml.md)
> [⬅️ Kiểm tra nhất quán](03-kiem-tra-nhat-quan.md) · [➡️ Chương 2](../C2-bankassist-dau-cuoi/00-tong-quan.md)

## 1. Mục tiêu học tập
- Chọn sơ đồ dựa trên **câu hỏi cần trả lời** và **người đọc**.
- Dùng bảng tra "câu hỏi → sơ đồ" cho toàn bộ kỹ thuật đã học.
- Xác định bộ sơ đồ tối thiểu cho một dự án.

## 2. Bối cảnh
Giáo trình đã giới thiệu hơn 30 loại sơ đồ và bảng. Không dự án nào vẽ tất cả. Kỹ năng quan trọng của nhà phân tích không phải vẽ được mọi sơ đồ mà là **chọn đúng sơ đồ** cho đúng câu hỏi và đúng người đọc.

## 3. Khái niệm cốt lõi
**Chọn sơ đồ theo góc nhìn:** mỗi sơ đồ là một **view** trả lời một nhóm **mối quan tâm (concern)** của một nhóm **bên liên quan**. Chọn sơ đồ = xác định (1) ai đọc, (2) họ cần trả lời câu hỏi gì, (3) sơ đồ nào trả lời câu đó với ít nhiễu nhất.

## 4. Nguyên lý hoạt động – bảng tra câu hỏi → sơ đồ
| Câu hỏi | Sơ đồ/kỹ thuật | Module |
|---|---|---|
| Hệ thống tương tác với ai bên ngoài? | Context Diagram, C4 Context | M2, M8 |
| Gồm những chức năng gì? | FDD | M2 |
| Người dùng muốn đạt mục tiêu gì? | Use Case Diagram + đặc tả | M4, M7 |
| Dữ liệu chảy và được lưu thế nào? | DFD | M5 |
| Ai làm bước nào trong quy trình nghiệp vụ? | BPMN, swimlane | M5 |
| Logic quyết định phức tạp ra sao? | Bảng quyết định, cây quyết định | M5 |
| Lưu thông tin gì, quan hệ ra sao? | ERD, lược đồ quan hệ | M6 |
| Chức năng nào động tới dữ liệu nào? | Ma trận CRUD | M6 |
| Đối tượng có cấu trúc gì? | Class Diagram | M7 |
| Đối tượng đi qua những trạng thái nào? | State Machine | M7 |
| Các thành phần gọi nhau theo thứ tự nào? | Sequence Diagram | M7 |
| Hệ thống gồm những đơn vị chạy nào? | C4 Container | M8 |
| Chạy ở đâu, vùng mạng nào? | Deployment | M7, M8 |
| Vì sao thiết kế như vậy? | ADR | M8 |
| Yêu cầu đã được hiện thực/kiểm thử chưa? | RTM | M4, M9 |

## 5. Phân loại theo người đọc
| Người đọc | Quan tâm | Sơ đồ phù hợp |
|---|---|---|
| Sponsor, lãnh đạo (SH-03, SH-04) | Phạm vi, giá trị | Context, Use Case Diagram, roadmap |
| Người dùng nghiệp vụ | Quy trình, quy tắc | BPMN, bảng quyết định, user story |
| Lập trình viên | Cấu trúc, hành vi | Class, Sequence, State, C4 Component |
| Vận hành, ATTT (SH-06, SH-08) | Triển khai, bảo mật | C4 Container, Deployment, ADR |
| Kiểm thử | Hành vi cần kiểm chứng | Use case, tiêu chí chấp nhận, State Machine, RTM |
| Pháp chế, kiểm toán (SH-07, SH-09) | Kiểm soát, bằng chứng | RTM, DFD (luồng dữ liệu nhạy cảm), ADR-04 |

## 6. Minh họa: bộ sơ đồ tối thiểu cho BankAssist theo đợt phát hành
```mermaid
flowchart TB
    subgraph D1["Đợt 1 – hỏi đáp, chuyển giao"]
        A1["Context"] --- A2["Use Case Diagram"] --- A3["DFD mức 0"] --- A4["ERD<br/>(hội thoại, tri thức)"] --- A5["C4 Container"]
    end
    subgraph D2["Đợt 2 – tra cứu, khóa thẻ"]
        B1["Sequence khóa thẻ"] --- B2["State Machine<br/>TransactionRequest"]
    end
    subgraph D3["Đợt 3 – chuyển tiền"]
        C1["Bảng quyết định<br/>RULE-01..03"] --- C2["DFD mức 1 của P5"] --- C3["Sequence UC-04"] --- C4["Deployment<br/>vùng bảo mật cao"]
    end
    D1 --> D2 --> D3
```
**Cách đọc:** mỗi khung là một đợt phát hành (xem phương án ba đợt ở [M3 – Triển khai](../../M3-sdlc/C1-cac-giai-doan-sdlc/07-trien-khai.md)); bên trong là các sơ đồ **mới** cần có ở đợt đó. Sơ đồ đợt trước được cập nhật, không vẽ lại. Các sơ đồ [Mở rộng] (Object, Timing, Communication…) chỉ vẽ khi xuất hiện câu hỏi cụ thể.

## 7. Ứng dụng
- Lập kế hoạch tài liệu cho dự án.
- Chuẩn bị buổi trình bày: chọn 2–3 sơ đồ cho đúng khán giả.
- Tránh "tài liệu cho có".

## 8. So sánh
| Cách tiếp cận | Đặc điểm |
|---|---|
| Vẽ mọi thứ | Tốn công, lỗi thời nhanh, không ai đọc |
| Không vẽ gì | Hiểu biết nằm trong đầu, rủi ro khi người rời đội |
| **Chọn theo câu hỏi và người đọc** | Tối thiểu đủ dùng, cập nhật được |

## 9. Lỗi tư duy phổ biến
- **Một sơ đồ cho mọi người đọc** – quá chi tiết cho sponsor, quá sơ sài cho lập trình viên.
- **Chọn sơ đồ theo thói quen** (luôn vẽ Class Diagram) thay vì theo câu hỏi.
- **Vẽ sơ đồ [Mở rộng] khi chưa có câu hỏi cần nó.**

## 10. Tóm tắt
- Sơ đồ là view cho mối quan tâm của người đọc; chọn theo câu hỏi + người đọc.
- Bảng tra câu hỏi → sơ đồ bao trùm toàn bộ giáo trình.
- Bộ tối thiểu, tăng dần theo đợt phát hành.

**Kỹ năng thực hành cần đạt:** với một dự án và danh sách người đọc, chọn bộ sơ đồ tối thiểu và giải thích câu hỏi mà mỗi sơ đồ trả lời.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – BankAssist đầu–cuối](../C2-bankassist-dau-cuoi/00-tong-quan.md).
- Nguồn: ISO/IEC/IEEE 42010:2022 (viewpoint, concern); Rozanski & Woods (2011). *Software Systems Architecture* (2nd ed.); Ambler, S. (2002). *Agile Modeling*.

---
[⬅️ Kiểm tra nhất quán](03-kiem-tra-nhat-quan.md) · [➡️ Chương 2](../C2-bankassist-dau-cuoi/00-tong-quan.md)
