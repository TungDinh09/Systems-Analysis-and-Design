# Sơ đồ container C4 (C4 Container Diagram)

> **M8 · Chương 3 · Khái niệm 3/6** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [C4 Context](02-c4-context.md), [Kiến trúc chức năng](../C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md), [Interface và API](../C1-nen-tang-kien-truc/05-interface-va-api.md)
> [⬅️ C4 Context](02-c4-context.md) · [➡️ C4 Component và Code](04-c4-component-code.md)

## 1. Mục tiêu học tập
- Vẽ C4 Container Diagram: container, công nghệ, giao thức, ranh giới hệ thống.
- Thể hiện các quyết định ADR trên sơ đồ.
- Dùng sơ đồ để kiểm tra luồng dữ liệu nhạy cảm.

## 2. Bối cảnh
Mức 2 là sơ đồ **hữu ích nhất** của C4: đủ chi tiết để lập trình viên và vận hành làm việc, đủ khái quát để nhìn toàn hệ thống. Đây là nơi các quyết định ADR-01…04 hiện ra thành hình.

## 3. Khái niệm cốt lõi
**C4 Container Diagram:** phóng to hệ thống đang mô tả thành các **container** – đơn vị chạy hoặc lưu trữ tách biệt – kèm **công nghệ**, và **quan hệ có nhãn + giao thức** giữa chúng và với Person/hệ thống ngoài.

## 4. Nguyên lý hoạt động
- Ranh giới hệ thống là khung bao các container; bên ngoài là phần tử từ sơ đồ Context.
- Mỗi container ghi: tên, loại công nghệ, trách nhiệm một dòng.
- Mỗi mũi tên ghi: việc làm + giao thức (`REST/HTTPS`, `SQL`, `sự kiện`).
- Mọi quan hệ ra ngoài trên sơ đồ Context phải xuất hiện ở đây, gắn với container cụ thể (**cân bằng giữa các mức**, giống cân bằng DFD).

## 5. Phân loại container
| Loại | BankAssist |
|---|---|
| Ứng dụng phía client | CT-01 Chat Widget, CT-04 Knowledge Admin Portal |
| Ứng dụng phía server | CT-02 Assistant Backend, CT-03 Transaction Service, CT-08 Audit & Analytics |
| Kho dữ liệu | CT-05 Operational DB, CT-06 Vector Store, CT-09 Audit Store |
| Hạ tầng truyền thông | CT-07 Message Broker |

## 6. Minh họa
```mermaid
C4Container
    title BankAssist – Container
    Person(kh, "Khách hàng")
    Person(btv, "Biên tập viên tri thức")
    System_Boundary(ba, "BankAssist") {
        Container(cw, "Chat Widget", "Web component / SDK", "CT-01 Giao diện chat")
        Container(kap, "Knowledge Admin Portal", "Ứng dụng web", "CT-04 Quản lý tài liệu")
        Container(ab, "Assistant Backend", "Modular monolith", "CT-02 Hội thoại, AI, tri thức, chuyển giao")
        Container(ts, "Transaction Service", "Dịch vụ, vùng bảo mật cao", "CT-03 Tra cứu, chuyển tiền, thẻ, OTP, rủi ro")
        ContainerDb(db, "Operational Database", "PostgreSQL", "CT-05")
        ContainerDb(vs, "Vector Store", "CSDL vector", "CT-06")
        ContainerQueue(mb, "Message Broker", "Bus sự kiện", "CT-07")
        Container(aa, "Audit & Analytics", "Dịch vụ", "CT-08")
        ContainerDb(as, "Audit Store", "Append-only", "CT-09")
    }
    System_Ext(cb, "Core Banking")
    System_Ext(llm, "Nhà cung cấp LLM")
    Rel(kh, cw, "Chat")
    Rel(cw, ab, "Tin nhắn", "HTTPS/WebSocket")
    Rel(btv, kap, "Quản lý tài liệu")
    Rel(kap, ab, "API tri thức", "HTTPS")
    Rel(ab, db, "Đọc/ghi phiên", "SQL")
    Rel(ab, vs, "Tìm đoạn tài liệu", "HTTPS")
    Rel(ab, ts, "TransactionAPI", "HTTPS/gRPC, mTLS")
    Rel(ab, llm, "Văn bản đã che", "HTTPS qua egress proxy")
    Rel(ts, cb, "Lệnh, tra cứu", "API có sẵn")
    Rel(ts, mb, "Phát sự kiện")
    Rel(ab, mb, "Phát sự kiện")
    Rel(mb, aa, "Giao sự kiện")
    Rel(aa, as, "Ghi AuditLog", "append-only")
```
**Cách đọc:** khung "BankAssist" là ranh giới hệ thống; hộp bên trong là container (hình trụ là kho dữ liệu, hình ống là hàng đợi); mỗi mũi tên ghi việc làm và giao thức. Để gọn, sơ đồ chỉ giữ 2 trong 7 hệ thống ngoài; trong tài liệu thật, Card, OTP, Fraud nối với Transaction Service và tổng đài nối với Assistant Backend. Mermaid C4 ở mức thử nghiệm nên bố cục có thể chồng chéo.

**Kiểm tra bằng sơ đồ:**
- Chỉ `ts` nối với Core Banking ✓ (ADR-01). Chỉ `ab` nối với LLM, qua egress proxy ✓ (ADR-04, NFR-03).
- Kiểm toán đi qua broker, không chặn luồng chính ✓ (ADR-02).
- **Câu hỏi mở:** Transaction Service lưu `TransactionRequest`, `OtpChallenge`, `Beneficiary` ở đâu? Sổ đăng ký ghi CT-05 chứa "yêu cầu giao dịch, danh bạ" → nếu dùng chung CSDL với Assistant Backend thì vi phạm nguyên tắc "dữ liệu riêng" ([monolith vs microservices](../C2-kieu-kien-truc/03-monolith-microservices.md)). Phương án hợp lý: **schema riêng** trong CT-05, chỉ Transaction Service có quyền truy cập – nên ghi thành ADR bổ sung.

## 7. Ứng dụng
- Tài liệu kiến trúc chính cho đội phát triển và vận hành.
- Đầu vào cho sơ đồ triển khai và đánh giá an ninh.
- Thảo luận thay đổi: thêm container mới ảnh hưởng gì.

## 8. So sánh
| | C4 Container | UML Component | UML Deployment |
|---|---|---|---|
| Phần tử | Đơn vị chạy/lưu trữ | Khối thay thế được | Nút phần cứng/môi trường |
| Công nghệ | Ghi trên phần tử | Không bắt buộc | Có |
| Vị trí vật lý | Không | Không | Có |

## 9. Lỗi tư duy phổ biến
- **Liệt kê thư viện/module như container** – module trong một tiến trình là component.
- **Bỏ kho dữ liệu và broker** – mất thông tin quan trọng nhất về dữ liệu.
- **Quan hệ không có giao thức.**
- **Không cân bằng với sơ đồ Context.**

## 10. Tóm tắt
- C4 Container: các đơn vị chạy/lưu trữ trong ranh giới hệ thống, kèm công nghệ và giao thức.
- Là nơi quyết định ADR hiện thành hình; dùng để kiểm tra luồng dữ liệu nhạy cảm.
- Phải cân bằng với sơ đồ Context.

**Kỹ năng thực hành cần đạt:** vẽ C4 Container đầy đủ, ghi giao thức, cân bằng với sơ đồ Context, và chỉ ra ít nhất một câu hỏi thiết kế mở.

## 11. Kiến thức liên quan
- Tiếp theo: [C4 Component và Code](04-c4-component-code.md).
- [Deployment Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/06-deployment-diagram.md), [Kiến trúc triển khai](06-kien-truc-trien-khai.md).
- Nguồn: Brown, S. *C4 model – Container diagram* (c4model.com).

---
[⬅️ C4 Context](02-c4-context.md) · [➡️ C4 Component và Code](04-c4-component-code.md)
