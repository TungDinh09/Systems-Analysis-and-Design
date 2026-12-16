# Tổng quan mô hình C4 (C4 Model)

> **M8 · Chương 3 · Khái niệm 1/6** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Kiến trúc là gì](../C1-nen-tang-kien-truc/01-kien-truc-la-gi.md), [Trừu tượng hóa](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/03-truu-tuong-hoa-abstraction.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ C4 Context](02-c4-context.md)

## 1. Mục tiêu học tập
- Mô tả bốn mức của C4: Context, Container, Component, Code.
- Hiểu các phần tử của C4: Person, Software System, Container, Component, quan hệ.
- Biết các sơ đồ bổ trợ: System Landscape, Dynamic, Deployment.

## 2. Bối cảnh
Nhiều đội vẽ sơ đồ kiến trúc "hộp và mũi tên" tùy hứng: hộp này là máy chủ, hộp kia là lớp, mũi tên không nhãn. UML thì đầy đủ nhưng nhiều đội thấy nặng. Simon Brown đề xuất **C4** (khoảng 2006–2011) như "bản đồ số" của phần mềm: **phóng to dần** qua bốn mức, ký pháp đơn giản, mỗi mức cho một nhóm người đọc.

## 3. Khái niệm cốt lõi
**C4** = Context, Containers, Components, Code – bốn mức trừu tượng phân cấp:
| Mức | Hỏi | Người đọc |
|---|---|---|
| 1. System Context | Hệ thống là gì, ai dùng, nối với hệ thống nào? | Mọi người, kể cả phi kỹ thuật |
| 2. Container | Hệ thống gồm những ứng dụng/kho dữ liệu nào, giao tiếp ra sao? | Kiến trúc sư, lập trình viên, vận hành |
| 3. Component | Bên trong một container gồm thành phần nào? | Lập trình viên |
| 4. Code | Thành phần hiện thực bằng lớp nào? | Lập trình viên (thường sinh tự động hoặc bỏ qua) |

**Phần tử:**
| Phần tử | Nghĩa |
|---|---|
| Person | Người dùng (vai trò) |
| Software System | Hệ thống phần mềm mang lại giá trị; hệ thống đang mô tả và hệ thống ngoài |
| Container | **Đơn vị chạy/lưu trữ tách biệt**: ứng dụng web, ứng dụng di động, dịch vụ, CSDL, hàng đợi. **Không** phải Docker container |
| Component | Nhóm chức năng sau một giao diện rõ, **bên trong** một container, không triển khai riêng |
| Relationship | Mũi tên một chiều, **có nhãn** mô tả việc làm và (ở mức container) công nghệ/giao thức |

## 4. Nguyên lý hoạt động
- **Phóng to:** mỗi container ở mức 2 có thể mở ra thành sơ đồ mức 3; mỗi hệ thống ở mức 1 mở ra thành mức 2.
- **Ký pháp không chuẩn hóa nhưng phải tự giải thích:** mỗi sơ đồ có tiêu đề, chú giải (legend), mỗi phần tử có tên + loại + mô tả ngắn, mỗi mũi tên có nhãn.
- **Mô hình trước, sơ đồ sau:** cùng một mô hình (danh sách phần tử, quan hệ) sinh nhiều sơ đồ nhất quán (công cụ như Structurizr).

## 5. Phân loại sơ đồ
| Sơ đồ | Loại | Ghi chú |
|---|---|---|
| System Context | Cốt lõi | Mức 1 |
| Container | Cốt lõi | Mức 2 – hữu ích nhất |
| Component | Tùy chọn | Mức 3 – khi container phức tạp |
| Code | Tùy chọn | Mức 4 – thường dùng UML Class |
| System Landscape | Bổ trợ | Nhiều hệ thống của doanh nghiệp |
| Dynamic | Bổ trợ | Tương tác cho một kịch bản (giống Sequence/Communication) |
| Deployment | Bổ trợ | Container đặt trên hạ tầng nào |

## 6. Minh họa: bốn mức của BankAssist
```mermaid
flowchart LR
    L1["Mức 1 – Context<br/>BankAssist + 2 người dùng<br/>+ 7 hệ thống ngoài"] -->|"phóng to BankAssist"| L2["Mức 2 – Container<br/>CT-01 … CT-09"]
    L2 -->|"phóng to CT-02"| L3["Mức 3 – Component<br/>Conversation, Language Understanding,<br/>Knowledge, Handoff"]
    L3 -->|"phóng to Knowledge"| L4["Mức 4 – Code<br/>các lớp Retriever, AnswerComposer…"]
```
**Cách đọc:** mỗi mũi tên là một bước phóng to vào một phần tử của mức trước. Mức 1 cho thấy 2 người dùng trực tiếp (Khách hàng, Biên tập viên tri thức) và 7 hệ thống ngoài (EX-04…EX-09 và ứng dụng di động/web chủ). Nhân viên CSKH (EX-02) làm việc qua nền tảng tổng đài. Chi tiết từng mức ở các khái niệm tiếp theo.

## 7. Ứng dụng
- Tài liệu kiến trúc nhẹ, cập nhật được, dùng cùng ADR.
- Giới thiệu hệ thống cho người mới; trao đổi với ATTT, vận hành.
- Bản đồ chung để thảo luận thay đổi.

## 8. So sánh
| | C4 | UML | Sơ đồ tự do |
|---|---|---|---|
| Ký pháp | Nhẹ, có quy ước | Chuẩn hóa đầy đủ | Không |
| Mức trừu tượng | Rõ 4 mức | Nhiều sơ đồ, không phân mức cố định | Lẫn lộn |
| Hành vi chi tiết | Hạn chế (Dynamic) | Đầy đủ | — |

Xem chi tiết ở [C4 và UML](05-c4-va-uml.md).

## 9. Lỗi tư duy phổ biến
- **Nhầm "container" C4 với Docker container.**
- **Trộn mức** trong một sơ đồ (lớp cạnh hệ thống ngoài).
- **Mũi tên không nhãn, hai chiều** – không biết ai gọi ai, làm gì.
- **Vẽ cả 4 mức cho mọi thứ** – mức 3, 4 chỉ khi có giá trị.

## 10. Tóm tắt
- C4: Context → Container → Component → Code, phóng to dần.
- Phần tử: Person, Software System, Container, Component, quan hệ có nhãn.
- Sơ đồ bổ trợ: Landscape, Dynamic, Deployment.

**Kỹ năng thực hành cần đạt:** xác định đúng mức C4 của một phần tử bất kỳ và chọn sơ đồ C4 phù hợp với người đọc.

## 11. Kiến thức liên quan
- Tiếp theo: [C4 Context](02-c4-context.md).
- Nguồn: Brown, S. *The C4 model for visualising software architecture* (c4model.com); Brown, S. (2018). *Software Architecture for Developers, Vol. 2*.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ C4 Context](02-c4-context.md)
