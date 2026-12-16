# Sơ đồ hồ sơ (Profile Diagram)

> **M7 · Chương 1 · Khái niệm 8/8** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Tổng quan UML](01-tong-quan-uml.md), [Class Diagram](02-class-diagram.md)
> [⬅️ Composite Structure Diagram](07-composite-structure-diagram.md) · [➡️ Chương 2](../C2-so-do-hanh-vi/00-tong-quan.md)

## 1. Mục tiêu học tập
- Định nghĩa profile, stereotype, tagged value, metaclass.
- Hiểu cách UML được mở rộng cho một miền cụ thể.
- Đọc một Profile Diagram đơn giản.

## 2. Bối cảnh
UML là ngôn ngữ đa dụng; mỗi miền (ngân hàng, hệ thống nhúng, đám mây) cần thêm khái niệm riêng. Thay vì tạo ngôn ngữ mới, UML cho phép **mở rộng nhẹ** bằng profile. Các ngôn ngữ như **SysML** (kỹ thuật hệ thống) và **MARTE** (hệ thời gian thực) được định nghĩa như profile của UML.

## 3. Khái niệm cốt lõi
**Biểu diễn:** định nghĩa **stereotype** mở rộng các **metaclass** của UML, cùng **tagged value** (thuộc tính của stereotype) và ràng buộc.
**Mục đích:** tùy biến UML cho miền/nền tảng, áp quy tắc mô hình hóa thống nhất trong tổ chức.

| Thuật ngữ | Ý nghĩa |
|---|---|
| Metaclass | Khái niệm của chính UML (Class, Property, Component…) |
| Stereotype | Loại con của metaclass với ý nghĩa thêm, viết «tên» |
| Tagged value | Thuộc tính của stereotype, ví dụ `{retention = 10 năm}` |
| Profile | Gói «profile» chứa các stereotype |
| Extension | Mũi tên liền với **tam giác đặc** từ stereotype tới metaclass |

## 4. Nguyên lý hoạt động
1. Định nghĩa profile chứa stereotype mở rộng metaclass.
2. **Áp dụng (apply)** profile vào một gói mô hình.
3. Gắn stereotype lên phần tử; công cụ có thể kiểm tra ràng buộc và sinh tài liệu.

## 5. Phân loại
| Loại profile | Ví dụ |
|---|---|
| Chuẩn OMG | SysML, MARTE, SoaML |
| Của tổ chức | Quy ước mô hình hóa nội bộ |
| Theo công nghệ | Profile cho EJB, .NET |

## 6. Minh họa: profile "BankingCompliance" cho BankAssist
```mermaid
classDiagram
    class Property {
        <<metaclass>>
    }
    class Class {
        <<metaclass>>
    }
    class PII {
        <<stereotype>>
        +maskBeforeLLM : Boolean
        +encryptAtRest : Boolean
    }
    class AuditRequired {
        <<stereotype>>
        +retentionYears : Integer
        +appendOnly : Boolean
    }
    class ExternalSystem {
        <<stereotype>>
        +owner : String
        +sla : String
    }
    Property <|-- PII : extension
    Class <|-- AuditRequired : extension
    Class <|-- ExternalSystem : extension
```
**Cách đọc:** ba stereotype mở rộng hai metaclass của UML. Ký pháp UML chuẩn cho **extension** là mũi tên liền với **tam giác đặc**; Mermaid chỉ có tam giác rỗng nên sơ đồ ghi nhãn "extension" để phân biệt với kế thừa thông thường.

**Áp dụng:** trong Class Diagram, `Beneficiary.accountNumber` được gắn «PII» `{maskBeforeLLM = true, encryptAtRest = true}` → thể hiện NFR-03, NFR-04 ngay trên mô hình; `TransactionRequest` gắn «AuditRequired» `{appendOnly = true}` → FR-13, NFR-06. Công cụ mô hình có thể sinh danh sách mọi trường «PII» cho SH-07 rà soát.

## 7. Ứng dụng
- Thống nhất quy ước mô hình hóa trong tổ chức lớn.
- Gắn yêu cầu tuân thủ, bảo mật lên mô hình.
- Sinh mã/tài liệu có định hướng.

## 8. So sánh
| | Profile | Stereotype dùng tự do | Ngôn ngữ riêng (DSL) |
|---|---|---|---|
| Định nghĩa hình thức | Có | Không | Có |
| Tương thích công cụ UML | Có | Có (yếu) | Không |
| Công sức | Trung bình | Thấp | Cao |

## 9. Lỗi tư duy phổ biến
- **Tự đặt stereotype tùy tiện** mà không định nghĩa → mỗi người hiểu một kiểu.
- **Nhầm extension với generalization.**
- **Tạo profile cho dự án nhỏ** – chi phí lớn hơn lợi ích.

## 10. Tóm tắt
- Profile mở rộng UML bằng stereotype (trên metaclass) và tagged value.
- Dùng để tùy biến UML cho miền, gắn quy tắc tuân thủ lên mô hình.
- Ít dùng trong dự án nhỏ; quan trọng ở tổ chức lớn và chuẩn như SysML.

**Kỹ năng thực hành cần đạt:** đọc một stereotype trong sơ đồ và tra được định nghĩa, tagged value của nó trong profile.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – Sơ đồ hành vi](../C2-so-do-hanh-vi/00-tong-quan.md).
- [Yêu cầu phi chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md).
- Nguồn: OMG (2017). *UML 2.5.1* §12.3 (Profiles); OMG (2019). *SysML 1.6*.

---
[⬅️ Composite Structure Diagram](07-composite-structure-diagram.md) · [➡️ Chương 2](../C2-so-do-hanh-vi/00-tong-quan.md)
