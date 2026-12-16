# Kiến trúc và thiết kế (Architecture vs. Design)

> **M8 · Chương 1 · Khái niệm 2/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Kiến trúc là gì](01-kien-truc-la-gi.md), [Phân tích và thiết kế](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/02-phan-tich-va-thiet-ke.md)
> [⬅️ Kiến trúc là gì](01-kien-truc-la-gi.md) · [➡️ Kiến trúc chức năng](03-kien-truc-chuc-nang.md)

## 1. Mục tiêu học tập
- Phân biệt quyết định kiến trúc và quyết định thiết kế chi tiết bằng tiêu chí rõ ràng.
- Hiểu rằng ranh giới giữa hai loại là liên tục, không tuyệt đối.
- Biết khi nào một quyết định cần ghi ADR.

## 2. Bối cảnh
Ở [M3 – Thiết kế](../../M3-sdlc/C1-cac-giai-doan-sdlc/04-thiet-ke.md) bạn gặp hai mức "thiết kế kiến trúc" và "thiết kế chi tiết". Trong dự án thật, nhiều tranh luận tốn thời gian chỉ vì không rõ một quyết định thuộc mức nào: ai quyết, có cần họp, có cần ghi lại?

## 3. Khái niệm cốt lõi
**Quyết định kiến trúc:** ảnh hưởng **nhiều phần** hệ thống, **khó và tốn kém để đảo ngược**, thường do thuộc tính chất lượng thúc đẩy.
**Quyết định thiết kế chi tiết:** ảnh hưởng **cục bộ** (một module, một lớp), **dễ thay đổi** mà không ảnh hưởng nơi khác.

Grady Booch tóm gọn: *"Kiến trúc là các quyết định thiết kế quan trọng, nơi 'quan trọng' được đo bằng chi phí thay đổi."* Mọi kiến trúc đều là thiết kế, nhưng không phải mọi thiết kế đều là kiến trúc.

## 4. Nguyên lý hoạt động – bốn câu hỏi phân loại
| Câu hỏi | Nếu "có" → nghiêng về kiến trúc |
|---|---|
| Ảnh hưởng nhiều hơn một module/đội? | ✓ |
| Đảo ngược tốn hơn vài ngày công? | ✓ |
| Liên quan trực tiếp tới một NFR? | ✓ |
| Ảnh hưởng giao diện với hệ thống ngoài? | ✓ |

Hai "có" trở lên: coi là kiến trúc, ghi ADR. Ranh giới **co giãn theo quy mô**: với hệ thống nhỏ, chọn thư viện ORM có thể là kiến trúc; với hệ thống lớn, đó là thiết kế cục bộ.

## 5. Phân loại – ví dụ BankAssist
| Quyết định | Mức | Lý do |
|---|---|---|
| Tách Transaction Service khỏi Assistant Backend (ADR-01) | Kiến trúc | Ảnh hưởng triển khai, bảo mật, đội |
| Giao tiếp kiểm toán qua Message Broker (ADR-02) | Kiến trúc | Nhiều thành phần, NFR-01 |
| Dùng RAG thay vì fine-tune (ADR-03) | Kiến trúc | NFR-08, chi phí đổi cao |
| Lớp `TransactionRequest` là lớp trừu tượng có hai lớp con | Thiết kế chi tiết | Cục bộ trong Transaction Service |
| Thuật toán chia đoạn tài liệu (chunking) theo đoạn văn | Thiết kế chi tiết | Cục bộ trong Knowledge, đổi được |
| Định dạng `requestId` dùng UUID | Thiết kế chi tiết | Nhưng **đi qua API** với Core Banking → cân nhắc |

## 6. Minh họa: phổ quyết định
```mermaid
flowchart LR
    A["Kiểu kiến trúc<br/>(monolith/dịch vụ)"] --> B["Ranh giới container<br/>và giao tiếp"] --> C["Giao diện API<br/>giữa container"] --> D["Cấu trúc module<br/>trong container"] --> E["Lớp, thuật toán,<br/>tên biến"]
    style A fill:#c0392b,color:#fff
    style B fill:#e67e22,color:#fff
    style C fill:#f1c40f
    style D fill:#a9dfbf
    style E fill:#d5f5e3
```
**Cách đọc:** từ trái sang phải, chi phí thay đổi giảm dần (màu đỏ → xanh nhạt). Ranh giới kiến trúc/thiết kế nằm đâu đó quanh ô giữa, tùy quy mô hệ thống.

## 7. Ứng dụng
- Phân quyền quyết định: kiến trúc sư/nhóm kiến trúc với quyết định trái; đội phát triển với quyết định phải.
- Xác định quyết định nào cần ADR.
- Lên kế hoạch: quyết định kiến trúc nên đưa ra sớm (hoặc trì hoãn có chủ đích đến "thời điểm có trách nhiệm cuối cùng" – last responsible moment).

## 8. So sánh
| | Kiến trúc | Thiết kế chi tiết |
|---|---|---|
| Phạm vi | Toàn hệ thống | Cục bộ |
| Động lực | Thuộc tính chất lượng | Chức năng, tính rõ ràng mã |
| Sản phẩm | ADR, C4, Deployment | Class, Sequence mức đối tượng |
| Người quyết | Nhóm kiến trúc + bên liên quan | Đội phát triển |

## 9. Lỗi tư duy phổ biến
- **Coi mọi thứ là kiến trúc** → họp tràn lan, chậm.
- **Coi không gì là kiến trúc** → quyết định lớn bị đưa ra ngầm trong mã.
- **Ranh giới cố định** – thực tế phụ thuộc quy mô và ngữ cảnh.

## 10. Tóm tắt
- Kiến trúc = quyết định quan trọng, đo bằng chi phí thay đổi và phạm vi ảnh hưởng.
- Bốn câu hỏi phân loại: phạm vi, chi phí đảo ngược, NFR, giao diện ngoài.
- Ranh giới co giãn theo quy mô.

**Kỹ năng thực hành cần đạt:** phân loại một danh sách quyết định thành kiến trúc/thiết kế chi tiết, có lý do theo bốn câu hỏi.

## 11. Kiến thức liên quan
- Tiếp theo: [Kiến trúc chức năng](03-kien-truc-chuc-nang.md).
- [Chọn kiến trúc và ADR](../C2-kieu-kien-truc/07-chon-kien-truc-adr.md).
- Nguồn: Booch, G. (2006). On Design. *IBM developerWorks blog*; Fowler, M. (2003). Who Needs an Architect? *IEEE Software*, 20(5); Richards & Ford (2020) ch. 1.

---
[⬅️ Kiến trúc là gì](01-kien-truc-la-gi.md) · [➡️ Kiến trúc chức năng](03-kien-truc-chuc-nang.md)
