# Sơ đồ thành phần (Component Diagram)

> **M7 · Chương 1 · Khái niệm 4/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Class Diagram](02-class-diagram.md), [Giao diện](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md), [Tính module](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/06-tinh-module-modularity.md)
> [⬅️ Object Diagram](03-object-diagram.md) · [➡️ Package Diagram](05-package-diagram.md)

## 1. Mục tiêu học tập
- Định nghĩa thành phần (component) trong UML và giao diện cung cấp/yêu cầu.
- Đọc ký pháp ball-and-socket, port, dependency.
- Vẽ Component Diagram cho cấu trúc module của BankAssist.

## 2. Bối cảnh
Khi hệ thống lớn, nhìn ở mức lớp là quá chi tiết. Ta cần thấy các **khối có thể thay thế** – module, dịch vụ, thư viện – và **hợp đồng** giữa chúng. Component Diagram biểu diễn đúng điều đó, gắn trực tiếp với nguyên lý [coupling thấp](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md) và [giao diện](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md).

## 3. Khái niệm cốt lõi
**Biểu diễn:** các **thành phần** – đơn vị module hóa, **thay thế được**, che giấu nội dung bên trong, tương tác qua **giao diện** – và sự phụ thuộc giữa chúng.
**Mục đích:** thiết kế cấu trúc module/dịch vụ, xác định hợp đồng giao diện, phân công đội.

**Phần tử và ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Thành phần | Hộp có «component» hoặc biểu tượng hai thanh nhỏ |
| Giao diện cung cấp (provided) | "Quả bóng" (ball) – vòng tròn trên que |
| Giao diện yêu cầu (required) | "Ổ cắm" (socket) – nửa vòng tròn |
| Lắp ráp (assembly connector) | Bóng cắm vào ổ |
| Cổng (port) | Ô vuông nhỏ trên biên thành phần |
| Phụ thuộc | Mũi tên nét đứt |

## 4. Nguyên lý hoạt động
- Thành phần chỉ phụ thuộc vào **giao diện**, không vào nội dung thành phần khác → thay thế được.
- Hướng phụ thuộc nên đi **từ ổn định kém tới ổn định hơn** (nguyên lý phụ thuộc ổn định – Martin).
- Thành phần có thể lồng nhau (thành phần con bên trong).

## 5. Phân loại theo mức
| Mức | Thành phần là |
|---|---|
| Logic | Module chức năng (Hội thoại, Tri thức…) |
| Hiện thực | Thư viện, gói triển khai (.jar, container image) |
| Dịch vụ | Microservice, dịch vụ ngoài |

## 6. Minh họa: thành phần chính của BankAssist
```mermaid
flowchart LR
    subgraph AB["«component» Assistant Backend (CT-02)"]
        CONV["«component»<br/>Conversation"]
        LANG["«component»<br/>Language Understanding<br/>(gồm Masking)"]
        KNOW["«component»<br/>Knowledge"]
        HAND["«component»<br/>Handoff"]
    end
    TS["«component»<br/>Transaction Service (CT-03)"]
    AUD["«component»<br/>Audit & Analytics (CT-08)"]
    LLMP["«external»<br/>LLM Provider"]
    CCP["«external»<br/>Contact Center Platform"]

    CONV -->|"requires ◐ LanguageAPI"| LANG
    CONV -->|"requires ◐ KnowledgeAPI"| KNOW
    KNOW -->|"requires ◐ LanguageAPI"| LANG
    CONV -->|"requires ◐ TransactionAPI"| TS
    CONV -->|"requires ◐ HandoffAPI"| HAND
    LANG -->|"requires ◐ LLM API"| LLMP
    HAND -->|"requires ◐ Contact Center API"| CCP
    CONV -.->|"publishes events"| AUD
    TS -.->|"publishes events"| AUD
```
**Cách đọc:** mỗi hộp «component» là một thành phần; nhãn "requires ◐ X" trên mũi tên nghĩa là thành phần ở gốc **yêu cầu** giao diện X mà thành phần ở đích **cung cấp** – trong UML chuẩn đây là ký hiệu ổ cắm (◐) lắp vào quả bóng (○). Mũi tên nét đứt là phụ thuộc **gián tiếp qua sự kiện** (Message Broker, ADR-02). Mermaid không có ký hiệu ball-and-socket nên dùng nhãn thay thế.

**Đối chiếu với các mô hình khác:**
- Các thành phần tương ứng chức năng FDD 1, 2, 3, 5 (trong CT-02), 4 (CT-03), 6 (CT-08) – xem [bảng ánh xạ](../../../case-study/bankassist.md) mục 11.
- **Chỉ Language Understanding** gọi LLM Provider → khớp DFD (mọi lời gọi LLM qua P2) và ADR-04.
- Knowledge cần LanguageAPI để sinh câu trả lời – phụ thuộc này cũng xuất hiện trong DFD (P3 ↔ P2).

## 7. Ứng dụng
- Thiết kế ranh giới module trong modular monolith (ADR-01) và ranh giới dịch vụ.
- Định nghĩa hợp đồng API giữa các đội.
- Phân tích tác động khi đổi một giao diện.

## 8. So sánh
| | Component Diagram | Class Diagram | C4 Component |
|---|---|---|---|
| Mức | Khối thay thế được | Lớp | Khối trong một container |
| Giao diện | Trung tâm (bóng/ổ) | Có (interface) | Mô tả bằng lời trên mũi tên |
| Ký pháp | Chuẩn UML | Chuẩn UML | Nhẹ, không chuẩn hóa |

## 9. Lỗi tư duy phổ biến
- **Vẽ thành phần mà không có giao diện** – mất ý chính của sơ đồ.
- **Phụ thuộc vòng** (A cần B, B cần A).
- **Một thành phần làm mọi thứ** – vi phạm [cohesion](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/07-do-ket-dinh-cohesion.md).
- **Lẫn thành phần (logic) với nút triển khai (vật lý)** – vật lý thuộc Deployment Diagram.

## 10. Tóm tắt
- Component Diagram: thành phần thay thế được, giao diện cung cấp/yêu cầu, lắp ráp, cổng.
- Phụ thuộc qua giao diện; tránh phụ thuộc vòng.
- Gắn trực tiếp với modularity, coupling, cohesion và quyết định kiến trúc.

**Kỹ năng thực hành cần đạt:** vẽ Component Diagram với giao diện rõ ràng và kiểm tra phụ thuộc vòng.

## 11. Kiến thức liên quan
- Tiếp theo: [Package Diagram](05-package-diagram.md).
- [C4 Component](../../M8-kien-truc/C3-c4-va-trien-khai/04-c4-component-code.md), [Interface và API](../../M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md).
- Nguồn: OMG (2017). *UML 2.5.1* §11.6; Martin, R. C. (2017). *Clean Architecture* ch. 12–14.

---
[⬅️ Object Diagram](03-object-diagram.md) · [➡️ Package Diagram](05-package-diagram.md)
