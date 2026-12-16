# C4 và UML (C4 vs. UML)

> **M8 · Chương 3 · Khái niệm 5/6** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan UML](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/01-tong-quan-uml.md), [Tổng quan C4](01-tong-quan-c4.md)
> [⬅️ C4 Component và Code](04-c4-component-code.md) · [➡️ Kiến trúc triển khai](06-kien-truc-trien-khai.md)

## 1. Mục tiêu học tập
- So sánh C4 và UML về mục đích, ký pháp, mức trừu tượng.
- Ánh xạ từng mức C4 sang sơ đồ UML tương ứng.
- Chọn kết hợp C4 + UML phù hợp cho một dự án.

## 2. Bối cảnh
Người học thường hỏi: "Đã có UML sao còn C4?" và ngược lại. Hai thứ **không cạnh tranh**: C4 là **cách tổ chức các mức nhìn** kiến trúc tĩnh, UML là **ngôn ngữ ký pháp** đầy đủ cả cấu trúc lẫn hành vi. Dự án thực thường dùng C4 cho bức tranh lớn và UML cho chi tiết.

## 3. Khái niệm cốt lõi
| Khía cạnh | C4 | UML |
|---|---|---|
| Bản chất | Mô hình phân mức + quy ước ký pháp nhẹ | Ngôn ngữ mô hình hóa chuẩn OMG |
| Chuẩn hóa | Không chuẩn quốc tế | ISO/IEC 19505 |
| Trọng tâm | Cấu trúc tĩnh kiến trúc | Cấu trúc + hành vi, mọi mức |
| Đường cong học | Thấp | Cao hơn |
| Hành vi | Hạn chế (Dynamic diagram) | Đầy đủ (Sequence, State, Activity…) |

## 4. Nguyên lý hoạt động – ánh xạ mức
| Mức C4 | Sơ đồ UML gần nhất | Ghi chú |
|---|---|---|
| System Context | Use Case Diagram (một phần), Component mức hệ thống | UML không có sơ đồ ngữ cảnh chuyên biệt |
| Container | Component Diagram, Deployment Diagram (một phần) | C4 tách rõ "đơn vị chạy" mà UML không có khái niệm riêng |
| Component | Component Diagram, Package Diagram | Gần tương đương |
| Code | Class Diagram | Tương đương |
| Dynamic | Sequence / Communication Diagram | UML chi tiết hơn |
| Deployment | Deployment Diagram | Tương đương |

## 5. Phân loại cách kết hợp
| Cách | Khi nào |
|---|---|
| Chỉ C4 + ADR | Đội nhỏ, hệ thống vừa, ưu tiên tài liệu nhẹ |
| C4 cho cấu trúc + UML cho hành vi | Phổ biến nhất – C4 mức 1–2, UML Sequence/State cho luồng phức tạp |
| UML đầy đủ | Miền yêu cầu chuẩn hóa cao, sinh mã từ mô hình, hệ thống nhúng an toàn |

## 6. Minh họa: bộ tài liệu kiến trúc đề xuất cho BankAssist
```mermaid
flowchart TB
    subgraph C4["C4 – cấu trúc tĩnh"]
        A1["Context"] --> A2["Container"] --> A3["Component<br/>(CT-02, CT-03)"]
        A2 --> A4["Deployment"]
    end
    subgraph UML["UML – chi tiết và hành vi"]
        U1["Class<br/>(miền giao dịch)"]
        U2["Sequence<br/>(UC-04, UC-07)"]
        U3["State Machine<br/>(TransactionRequest)"]
    end
    ADR["ADR-01..04"]
    A3 --> U1
    A2 --> U2
    U1 --> U3
    ADR -.->|"giải thích lý do"| A2
```
**Cách đọc:** khung trái là các sơ đồ C4 phóng to dần; khung phải là các sơ đồ UML dùng khi cần chi tiết; mũi tên liền nghĩa là "chi tiết hóa bằng". ADR (nét đứt) đi kèm để giải thích **vì sao** sơ đồ Container có hình dạng như vậy.

## 7. Ứng dụng
- Lập kế hoạch tài liệu kiến trúc: chọn tập sơ đồ tối thiểu đủ dùng.
- Đọc tài liệu từ đội khác dùng ký pháp khác.

## 8. So sánh
Xem bảng ở mục 3 và 4.

## 9. Lỗi tư duy phổ biến
- **"C4 thay thế UML"** – C4 thiếu sơ đồ hành vi chi tiết.
- **"UML lỗi thời"** – Sequence, State, Class vẫn được dùng rộng rãi.
- **Trộn ký pháp không chú giải** – người đọc không biết hộp này là container C4 hay component UML.

## 10. Tóm tắt
- C4: cách tổ chức mức nhìn kiến trúc, ký pháp nhẹ; UML: ngôn ngữ chuẩn đầy đủ.
- Ánh xạ: Context ~ (Use Case), Container ~ Component/Deployment, Component ~ Component/Package, Code ~ Class.
- Kết hợp phổ biến: C4 cho cấu trúc, UML cho hành vi.

**Kỹ năng thực hành cần đạt:** đề xuất bộ sơ đồ tối thiểu (C4 + UML + ADR) cho một hệ thống và giải thích vai trò của từng sơ đồ.

## 11. Kiến thức liên quan
- Tiếp theo: [Kiến trúc triển khai](06-kien-truc-trien-khai.md).
- [Chọn sơ đồ và góc nhìn (M9)](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md).
- Nguồn: Brown, S. *C4 model – FAQ: C4 and UML* (c4model.com); OMG (2017). *UML 2.5.1*.

---
[⬅️ C4 Component và Code](04-c4-component-code.md) · [➡️ Kiến trúc triển khai](06-kien-truc-trien-khai.md)
