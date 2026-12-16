# BankAssist (4): kiến trúc và triển khai (Architecture & Deployment)

> **M9 · Chương 2 · Khái niệm 4/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [BankAssist (3)](03-du-lieu-hanh-vi-cau-truc.md), [Module 8](../../M8-kien-truc/README.md)
> [⬅️ Dữ liệu, hành vi và cấu trúc](03-du-lieu-hanh-vi-cau-truc.md) · [➡️ Bảng truy vết tổng hợp](05-bang-truy-vet-tong-hop.md)

## 1. Mục tiêu học tập
- Đi lại bước 8 của chuỗi: NFR/ràng buộc → kiến trúc chức năng → kiểu kiến trúc → ADR → C4 → triển khai.
- Đối chiếu mỗi NFR với cơ chế đáp ứng và chỉ ra NFR còn rủi ro.
- Liệt kê các câu hỏi mở cần quyết định tiếp.

## 2. Bối cảnh
Đến đây ta đã biết hệ thống làm gì, dữ liệu gì, hành vi ra sao. Bước cuối của chuỗi tổ chức tất cả thành **các đơn vị phần mềm chạy được trên hạ tầng thật**, sao cho đạt các thuộc tính chất lượng. Mọi sản phẩm của bước này đã có ở M7–M8; khái niệm này nối chúng lại và đánh giá tổng thể.

## 3. Khái niệm cốt lõi
| Bước con | Sản phẩm BankAssist | Học ở |
|---|---|---|
| 8a Động lực | NFR-01…08, CON-01…04, ASM-01…03 | [M4](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md) |
| 8b Kiến trúc chức năng | Chức năng 1…6 → container | [M8](../../M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md) |
| 8c Kiểu và quyết định | Modular monolith + dịch vụ giao dịch; sự kiện cho kiểm toán; RAG; masking – ADR-01…04 | [M8 C2](../../M8-kien-truc/C2-kieu-kien-truc/00-tong-quan.md) |
| 8d Mô tả cấu trúc | C4 Context, Container, Component; UML Component | [M8 C3](../../M8-kien-truc/C3-c4-va-trien-khai/00-tong-quan.md) |
| 8e Triển khai | Ba vùng mạng, bản sao, egress proxy | [Kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) |

## 4. Nguyên lý hoạt động
- **Từ động lực tới cơ chế:** mỗi NFR/CON phải chỉ ra được ADR hoặc cơ chế triển khai đáp ứng nó (quy tắc R12).
- **Mô hình phân tích gợi ý kiến trúc:** P5 gom tương tác tài chính → CT-03; P2 gom lời gọi LLM → ADR-04; P7 chỉ ghi → xử lý bất đồng bộ (ADR-02).
- **Rủi ro còn lại** được ghi thành câu hỏi mở, không giấu đi.

## 5. Phân loại: đối chiếu NFR/CON với cơ chế
| Động lực | Cơ chế đáp ứng | Đánh giá |
|---|---|---|
| NFR-01 ≤ 3 giây | Kiểm toán bất đồng bộ (ADR-02); Vector Store cho truy xuất nhanh | ⚠ Phụ thuộc độ trễ LLM – cần đo sớm |
| NFR-02 99,9% | Bản sao, 2 vùng khả dụng | ⚠ LLM chỉ 99,5% (ASM-03) → cần chế độ suy giảm |
| NFR-03 che dữ liệu | Masking trong Language Understanding, egress proxy (ADR-04) | ✓ |
| NFR-04 mã hóa | TLS/mTLS, mã hóa lưu trữ | ✓ |
| NFR-05 2.000 phiên ×3 | Backend phi trạng thái, mở rộng ngang | ✓ (cần kiểm thử tải) |
| NFR-06 append-only | Audit Store riêng, vùng bảo mật cao, outbox | ✓ |
| NFR-07 tiếng Việt không dấu | Năng lực LLM + chuẩn hóa văn bản trong P2 | ⚠ Cần đánh giá trên dữ liệu thật |
| NFR-08 truy vết nguồn | RAG lưu `DocumentChunk` đã dùng (ADR-03) | ✓ |
| CON-01 API Core Banking | Chỉ Transaction Service gọi, qua API sẵn có | ✓ |
| CON-03 dữ liệu tại VN | Đám mây riêng; LLM chỉ nhận dữ liệu đã che | ✓ (pháp chế cần xác nhận) |
| CON-04 6 tháng | Modular monolith, 3 đợt phát hành | ✓ |

## 6. Minh họa: từ động lực tới triển khai
```mermaid
flowchart LR
    subgraph DL["Động lực"]
        N3["NFR-03, CON-03"]
        B3["BR-03, CON-01"]
        N1["NFR-01"]
        C4x["CON-04"]
        N8["NFR-08"]
    end
    subgraph QD["Quyết định"]
        A4["ADR-04 masking"]
        A1["ADR-01 tách giao dịch<br/>+ modular monolith"]
        A2["ADR-02 sự kiện"]
        A3["ADR-03 RAG"]
    end
    subgraph HT["Hiện thực"]
        K1["CT-02 Language Understanding<br/>+ egress proxy"]
        K2["CT-03 trong vùng bảo mật cao"]
        K3["CT-07 Broker → CT-08 → CT-09"]
        K4["CT-06 Vector Store"]
    end
    N3 --> A4 --> K1
    B3 --> A1
    C4x --> A1 --> K2
    N1 --> A2 --> K3
    N8 --> A3 --> K4
```
**Cách đọc:** trái là động lực (NFR, BR, ràng buộc), giữa là quyết định kiến trúc, phải là phần tử container/triển khai hiện thực quyết định. Một quyết định có thể do nhiều động lực (ADR-01 do cả bảo mật lẫn thời hạn).

**Câu hỏi mở (đầu vào cho ADR tiếp theo):**
1. Chế độ suy giảm khi LLM không khả dụng (NFR-02 vs ASM-03).
2. Dữ liệu của Transaction Service: schema riêng hay CSDL riêng ([C4 Container](../../M8-kien-truc/C3-c4-va-trien-khai/03-c4-container.md)).
3. Ngân sách thời gian cho từng bước để đạt NFR-01.

## 7. Ứng dụng
- Mẫu đánh giá kiến trúc trước khi xây dựng: mọi động lực có cơ chế, mọi rủi ro có tên.
- Tài liệu cho rà soát của ATTT (SH-08) và đội CNTT (SH-06).

## 8. So sánh
| | Kiến trúc chức năng | Kiến trúc kỹ thuật/triển khai |
|---|---|---|
| Ở BankAssist | 6 khối chức năng → 4 container ứng dụng | 9 container trên 3 vùng mạng |
| Động lực chính | Cohesion, trách nhiệm | NFR, ràng buộc |

## 9. Lỗi tư duy phổ biến
- **Đánh dấu ✓ mọi NFR** mà không kiểm chứng – NFR-01, NFR-07 chỉ chắc khi đo.
- **Giấu câu hỏi mở** để tài liệu "trông hoàn chỉnh".
- **Kiến trúc không truy ngược được về động lực nào.**

## 10. Tóm tắt
- Bước 8: động lực → kiến trúc chức năng → kiểu → ADR → C4 → triển khai.
- Mỗi NFR/CON được đối chiếu với cơ chế; rủi ro còn lại ghi thành câu hỏi mở.
- Mô hình phân tích (P2, P5, P7) đã gợi ý trực tiếp các quyết định kiến trúc.

**Kỹ năng thực hành cần đạt:** lập bảng đối chiếu NFR/ràng buộc ↔ cơ chế kiến trúc, đánh giá trung thực từng dòng và liệt kê câu hỏi mở.

## 11. Kiến thức liên quan
- Tiếp theo: [Bảng truy vết tổng hợp](05-bang-truy-vet-tong-hop.md).
- Nguồn: Bass, Clements & Kazman (2021) ch. 3, 21; Brown, S. (c4model.com); Nygard (2011).

---
[⬅️ Dữ liệu, hành vi và cấu trúc](03-du-lieu-hanh-vi-cau-truc.md) · [➡️ Bảng truy vết tổng hợp](05-bang-truy-vet-tong-hop.md)
