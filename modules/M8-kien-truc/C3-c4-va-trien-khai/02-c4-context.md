# Sơ đồ ngữ cảnh hệ thống C4 (C4 System Context Diagram)

> **M8 · Chương 3 · Khái niệm 2/6** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan C4](01-tong-quan-c4.md), [Context Diagram (M2)](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md)
> [⬅️ Tổng quan C4](01-tong-quan-c4.md) · [➡️ C4 Container](03-c4-container.md)

## 1. Mục tiêu học tập
- Vẽ C4 System Context cho một hệ thống: người dùng, hệ thống ngoài, quan hệ có nhãn.
- So sánh với Context Diagram của DFD.

## 2. Bối cảnh
Mức 1 là "bức ảnh vệ tinh": cho người không kỹ thuật (sponsor SH-04, pháp chế SH-07) thấy hệ thống nằm đâu trong bức tranh lớn. Ở M2 bạn đã vẽ Context Diagram theo DFD – tập trung **luồng dữ liệu**; C4 Context tập trung **ai dùng và phụ thuộc hệ thống nào**.

## 3. Khái niệm cốt lõi
**C4 System Context:** một hộp ở giữa là **hệ thống đang mô tả**; xung quanh là **Person** và **Software System ngoài**; mũi tên có nhãn mô tả **mục đích** tương tác.
**Mục đích:** xác định phạm vi, ranh giới, phụ thuộc ngoài – không chi tiết công nghệ.

## 4. Nguyên lý hoạt động
- Chỉ **một** hệ thống ở trung tâm, xem như hộp đen.
- Mũi tên một chiều theo hướng **phụ thuộc/khởi tạo**, nhãn là động từ ("Gửi OTP qua").
- Người và hệ thống ngoài đều có mô tả một dòng.

## 5. Phân loại phần tử trên sơ đồ
| Loại | BankAssist |
|---|---|
| Person | Khách hàng (EX-01), Biên tập viên tri thức (EX-03), Nhân viên CSKH (EX-02 – gián tiếp) |
| Hệ thống ngoài trong ngân hàng | Core Banking (EX-04), Quản lý thẻ (EX-05), Cổng OTP (EX-06), Chống gian lận (EX-07), Tổng đài (EX-09), Ứng dụng di động/web |
| Hệ thống ngoài ngoài ngân hàng | Nhà cung cấp LLM (EX-08) |

## 6. Minh họa
```mermaid
C4Context
    title BankAssist – System Context
    Person(kh, "Khách hàng", "Khách cá nhân đã đăng nhập app/web")
    Person(btv, "Biên tập viên tri thức", "Cập nhật tài liệu chính sách")
    Person(nv, "Nhân viên CSKH", "Xử lý hội thoại chuyển giao")
    System(ba, "BankAssist", "Trợ lý AI: hỏi đáp, tra cứu, giao dịch an toàn, chuyển giao")
    System_Ext(app, "Ứng dụng di động / web", "Nhúng khung chat")
    System_Ext(cb, "Core Banking", "Tài khoản, giao dịch")
    System_Ext(card, "Quản lý thẻ", "Khóa/mở thẻ")
    System_Ext(otp, "Cổng OTP", "Gửi OTP qua SMS")
    System_Ext(fd, "Chống gian lận", "Chấm điểm rủi ro")
    System_Ext(llm, "Nhà cung cấp LLM", "Hiểu và sinh ngôn ngữ")
    System_Ext(cc, "Nền tảng tổng đài", "Hàng đợi, gán nhân viên")
    Rel(kh, app, "Chat qua")
    Rel(app, ba, "Nhúng khung chat của")
    Rel(btv, ba, "Quản lý tài liệu trong")
    Rel(ba, cb, "Tra cứu, gửi lệnh chuyển tiền")
    Rel(ba, card, "Khóa/mở thẻ")
    Rel(ba, otp, "Gửi OTP qua")
    Rel(ba, fd, "Chấm điểm rủi ro")
    Rel(ba, llm, "Gửi văn bản đã che dữ liệu")
    Rel(ba, cc, "Chuyển giao hội thoại")
    Rel(nv, cc, "Nhận hội thoại qua")
```
**Cách đọc:** hình người là Person; hộp đậm ở giữa là hệ thống đang mô tả; hộp xám là hệ thống ngoài; mũi tên có nhãn mục đích. Mermaid hỗ trợ cú pháp C4 ở mức thử nghiệm nên bố cục tự động có thể chưa đẹp; nội dung phần tử và quan hệ mới là trọng tâm.

**So với Context Diagram DFD ở M2:** cùng tập tác nhân (EX-01…EX-09), nhưng DFD ghi **luồng dữ liệu** hai chiều (yêu cầu chuyển tiền, kết quả…) còn C4 ghi **quan hệ phụ thuộc** một chiều. C4 cũng thể hiện ứng dụng di động/web như hệ thống chủ – khớp giả định ranh giới mục 2.3 của case study.

## 7. Ứng dụng
- Thống nhất phạm vi với sponsor và pháp chế.
- Danh sách tích hợp cần đàm phán với các đội khác (SH-06).
- Điểm khởi đầu đánh giá an ninh: mọi mũi tên đi ra ngoài ngân hàng (LLM) cần kiểm soát đặc biệt.

## 8. So sánh
| | C4 Context | DFD Context | Use Case Diagram |
|---|---|---|---|
| Nội dung chính | Phụ thuộc giữa hệ thống | Luồng dữ liệu | Mục tiêu người dùng |
| Mũi tên | Một chiều, nhãn mục đích | Luồng dữ liệu có tên | Liên kết tác nhân–use case |
| Ký pháp | C4 | Gane–Sarson / Yourdon | UML |

## 9. Lỗi tư duy phổ biến
- **Đưa container vào sơ đồ Context** (CSDL, broker) – sai mức.
- **Bỏ người dùng gián tiếp** hoặc hệ thống ngoài "hiển nhiên".
- **Nhãn chung chung** ("dùng", "gọi").

## 10. Tóm tắt
- C4 Context: một hệ thống ở giữa, Person và hệ thống ngoài xung quanh, quan hệ có nhãn.
- Cho người đọc phi kỹ thuật; khác DFD Context ở trọng tâm phụ thuộc thay vì luồng dữ liệu.

**Kỹ năng thực hành cần đạt:** vẽ C4 System Context đầy đủ người dùng và hệ thống ngoài, mỗi quan hệ có nhãn mục đích.

## 11. Kiến thức liên quan
- Tiếp theo: [C4 Container](03-c4-container.md).
- [Ranh giới hệ thống](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md).
- Nguồn: Brown, S. *C4 model – System context diagram* (c4model.com).

---
[⬅️ Tổng quan C4](01-tong-quan-c4.md) · [➡️ C4 Container](03-c4-container.md)
