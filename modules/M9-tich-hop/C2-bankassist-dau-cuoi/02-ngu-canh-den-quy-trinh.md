# BankAssist (2): từ ngữ cảnh đến quy trình (Context to Process)

> **M9 · Chương 2 · Khái niệm 2/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [BankAssist (1)](01-bai-toan-den-yeu-cau.md), [Module 5](../../M5-mo-hinh-quy-trinh/README.md)
> [⬅️ Từ bài toán đến yêu cầu](01-bai-toan-den-yeu-cau.md) · [➡️ Dữ liệu, hành vi và cấu trúc](03-du-lieu-hanh-vi-cau-truc.md)

## 1. Mục tiêu học tập
- Đi lại bước 2, 4, 5 của chuỗi: Context → FDD → DFD mức 0 → DFD mức 1 → BPMN/Activity → bảng quyết định.
- Thấy cách mỗi mô hình chi tiết hóa mô hình trước mà vẫn cân bằng.
- Nhận ra quyết định mô hình hóa nào đã dẫn tới quyết định kiến trúc.

## 2. Bối cảnh
Sau khi có yêu cầu, ta cần hiểu **hệ thống làm việc thế nào**: chức năng gồm gì, dữ liệu chảy ra sao, ai làm bước nào, quyết định theo quy tắc nào. Các mô hình này được vẽ ở M2 và M5; ở đây ta xem chúng như một chuỗi phóng to liên tục.

## 3. Khái niệm cốt lõi
Chuỗi phóng to cho quy trình:
| Mức | Mô hình | Nội dung BankAssist | Học ở |
|---|---|---|---|
| Ngoài | Context Diagram | BankAssist + EX-01…09 | [M2](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md) |
| Chức năng | FDD | 6 chức năng cấp 1, 20 chức năng lá | [M2](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md) |
| Dữ liệu – mức 0 | DFD mức 0 | P1…P7, D1…D7 | [M5](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md) |
| Dữ liệu – mức 1 | DFD mức 1 của P5 | 5.1…5.5 | [M5](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md) |
| Công việc | BPMN, swimlane, Activity | Chuyển tiền, chuyển giao | [M5 Chương 2](../../M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/00-tong-quan.md) |
| Quyết định | Bảng/cây quyết định | RULE-01…03 | [M5 Chương 3](../../M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/00-tong-quan.md) |

## 4. Nguyên lý hoạt động
- **Cân bằng** giữa các mức (R1, R2): luồng ra/vào của Context = của DFD mức 0; của P5 = của sơ đồ mức 1.
- **FDD ↔ DFD (R3):** chức năng 1…6 ↔ P1…P7 (chức năng 4 tách thành P4 tra cứu và P5 giao dịch vì khác biệt rủi ro).
- **DFD không có thứ tự** – thứ tự và trách nhiệm thuộc BPMN/Activity; logic điều kiện thuộc bảng quyết định.

## 5. Phân loại câu hỏi và mô hình trả lời
| Câu hỏi về chuyển tiền | Mô hình |
|---|---|
| Dữ liệu chuyển tiền đi qua những kho nào? | DFD mức 1 của P5 |
| Khách, hệ thống, Core Banking làm bước nào theo thứ tự nào? | BPMN/swimlane |
| Khi nào cần OTP, khi nào xác nhận lại, khi nào từ chối? | Bảng quyết định RULE-01…03 |

## 6. Minh họa: chuỗi phóng to cho giao dịch
```mermaid
flowchart TB
    CX["Context: Khách hàng → BankAssist → Core Banking,<br/>Cổng OTP, Chống gian lận, Hệ thống thẻ"]
    CX -->|"phân rã lần 1"| L0["DFD mức 0: P5 Xử lý giao dịch<br/>+ D3 Danh bạ, D4 Yêu cầu giao dịch"]
    L0 -->|"phân rã P5"| L1["DFD mức 1: 5.1 Lập yêu cầu · 5.2 Kiểm tra rủi ro ·<br/>5.3 Xác thực OTP · 5.4 Thực hiện chuyển tiền · 5.5 Quản lý thẻ"]
    L1 -->|"thêm thứ tự, trách nhiệm"| BP["BPMN chuyển tiền:<br/>làn Khách hàng / BankAssist / Core Banking"]
    L1 -->|"logic tại 5.2"| DT["Bảng quyết định:<br/>điểm rủi ro × số tiền × người nhận mới"]
    L0 -->|"chỉ P5 nói chuyện với<br/>hệ thống tài chính"| ARCH["→ Quyết định kiến trúc ADR-01:<br/>tách Transaction Service"]
```
**Cách đọc:** mỗi mũi tên là một bước chi tiết hóa; nhãn ghi điều được thêm vào. Mũi tên cuối cho thấy **mô hình quy trình đã gợi ý kiến trúc**: vì DFD gom mọi tương tác với hệ thống tài chính vào P5, việc tách P5 thành một dịch vụ cô lập (CT-03) trở nên tự nhiên. Tương tự, việc mọi lời gọi LLM đi qua P2 dẫn tới ADR-04.

## 7. Ứng dụng
- Mẫu để đi từ yêu cầu tới mô hình quy trình cho một hệ thống mới.
- Giải thích cho đội kỹ thuật vì sao ranh giới dịch vụ nằm ở đó.

## 8. So sánh
| | DFD | BPMN | Bảng quyết định |
|---|---|---|---|
| Trả lời | Dữ liệu đi đâu | Ai làm gì, thứ tự | Điều kiện → hành động |
| Ở BankAssist | P5 và 5.1…5.5 | Làn Khách/BankAssist/Core Banking | RULE-01…03 |

## 9. Lỗi tư duy phổ biến
- **Vẽ BPMN trước khi biết ranh giới** – làn bên ngoài lẫn với làn bên trong.
- **Nhét quy tắc vào hình thoi BPMN lồng nhau** thay vì một bảng quyết định.
- **Không cân bằng khi phân rã.**

## 10. Tóm tắt
- Context → FDD → DFD 0 → DFD 1 → BPMN/Activity → bảng quyết định: phóng to liên tục, giữ cân bằng.
- Mỗi mô hình trả lời một câu hỏi khác về cùng quy trình.
- Mô hình quy trình (P2, P5) đã gợi ý trực tiếp quyết định kiến trúc.

**Kỹ năng thực hành cần đạt:** từ một sơ đồ ngữ cảnh, dẫn ra DFD mức 0, phân rã một tiến trình, và chỉ ra quyết định kiến trúc được gợi ý từ đó.

## 11. Kiến thức liên quan
- Tiếp theo: [Dữ liệu, hành vi và cấu trúc](03-du-lieu-hanh-vi-cau-truc.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 4–5; OMG (2014). *BPMN 2.0.2*; OMG (2021). *DMN 1.3*.

---
[⬅️ Từ bài toán đến yêu cầu](01-bai-toan-den-yeu-cau.md) · [➡️ Dữ liệu, hành vi và cấu trúc](03-du-lieu-hanh-vi-cau-truc.md)
