# Kiến trúc triển khai (Deployment Architecture)

> **M8 · Chương 3 · Khái niệm 6/6** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Deployment Diagram (M7)](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/06-deployment-diagram.md), [C4 Container](03-c4-container.md)
> [⬅️ C4 và UML](05-c4-va-uml.md) · [➡️ Module 9](../../M9-tich-hop/README.md)

## 1. Mục tiêu học tập
- Mô tả kiến trúc triển khai: môi trường, vùng mạng, nút, bản sao, dự phòng.
- Liên hệ quyết định triển khai với NFR về khả dụng, bảo mật, mở rộng, lưu trữ dữ liệu.
- Vẽ C4 Deployment Diagram và đối chiếu với UML Deployment.

## 2. Bối cảnh
Container Diagram nói **có gì**; triển khai nói **chạy ở đâu, bao nhiêu bản, trong vùng mạng nào**. Nhiều NFR chỉ đạt được ở tầng này: 99,9% khả dụng (NFR-02) cần nhiều bản sao và nhiều vùng; dữ liệu tại Việt Nam (CON-03) quyết định vị trí trung tâm dữ liệu; cô lập giao dịch cần vùng mạng riêng.

## 3. Khái niệm cốt lõi
**Kiến trúc triển khai:** ánh xạ container lên **hạ tầng** – môi trường (production, staging), vị trí (trung tâm dữ liệu, vùng khả dụng), vùng mạng, nút (máy, cụm Kubernetes), số bản sao – cùng cơ chế dự phòng và kiểm soát truy cập mạng.

| Thuật ngữ | Nghĩa |
|---|---|
| Vùng mạng (network zone) | Phân đoạn mạng có chính sách truy cập riêng (DMZ, ứng dụng, bảo mật cao) |
| Bản sao (replica) | Nhiều phiên bản cùng container để chịu tải và chịu lỗi |
| Vùng khả dụng (availability zone) | Trung tâm dữ liệu độc lập về điện, mạng |
| Active-active / active-passive | Mọi nơi cùng phục vụ / một nơi dự phòng chờ |
| Egress proxy | Điểm kiểm soát duy nhất cho lưu lượng đi ra Internet |

## 4. Nguyên lý hoạt động
- **Phòng thủ nhiều lớp (defense in depth):** Internet → DMZ → vùng ứng dụng → vùng bảo mật cao; mỗi ranh giới có tường lửa, chỉ mở cổng cần thiết.
- **Khả dụng theo chuỗi:** khả dụng của luồng = tích khả dụng các thành phần nối tiếp. Nếu LLM 99,5% (ASM-03) nằm trên đường chính, hỏi đáp tri thức không thể đạt 99,9% → cần phương án suy giảm (trả lời từ câu hỏi thường gặp, hoặc mời chuyển giao).
- **Mở rộng ngang** thành phần phi trạng thái; thành phần có trạng thái (CSDL) cần nhân bản và chuyển đổi dự phòng.

## 5. Phân loại môi trường và mô hình
| Mô hình | Mô tả | BankAssist |
|---|---|---|
| On-premises | Hạ tầng riêng của tổ chức | — |
| Đám mây riêng (private cloud) | Hạ tầng riêng, quản lý kiểu đám mây | ✓ Cụm Kubernetes của ngân hàng (CON-03) |
| Đám mây công cộng | Hạ tầng nhà cung cấp | Chỉ nhà cung cấp LLM (bên ngoài) |
| Lai (hybrid) | Kết hợp | Hệ thống tổng thể là lai |

## 6. Minh họa: triển khai production của BankAssist
```mermaid
flowchart LR
    NET(["Internet<br/>app/web của khách"]) --> GW
    subgraph DMZ["Vùng DMZ"]
        GW["API Gateway<br/>+ WAF, ×2"]
    end
    subgraph APPZ["Vùng ứng dụng – cụm Kubernetes, 2 vùng khả dụng"]
        AB["Assistant Backend ×4"]
        KAP["Knowledge Admin Portal ×2"]
        AA["Audit & Analytics ×2"]
        MB["Message Broker cụm 3 nút"]
        DB[("Operational DB<br/>chính + bản sao")]
        VS[("Vector Store")]
        EP["Egress proxy"]
    end
    subgraph SEC["Vùng bảo mật cao"]
        TS["Transaction Service ×3"]
        AS[("Audit Store<br/>append-only")]
    end
    subgraph CORE["Hệ thống lõi ngân hàng"]
        CB["Core Banking, Thẻ,<br/>OTP, Chống gian lận"]
    end
    GW --> AB
    GW --> KAP
    AB --> DB
    AB --> VS
    AB -->|"mTLS"| TS
    AB --> MB
    TS --> MB
    MB --> AA
    AA --> AS
    TS --> CB
    AB --> EP
    EP -->|"đã che dữ liệu"| LLM(["Nhà cung cấp LLM"])
```
**Cách đọc:** mỗi khung là một vùng mạng; "×n" là số bản sao (giá trị minh họa). Lưu lượng từ Internet chỉ vào DMZ; chỉ vùng bảo mật cao được nối tới hệ thống lõi; mọi lưu lượng ra Internet đi qua egress proxy. Vị trí Audit Store trong vùng bảo mật cao giữ nhất quán với [Deployment Diagram ở M7](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/06-deployment-diagram.md) – đây là lựa chọn của giáo trình (sổ đăng ký chỉ quy định Transaction Service ở vùng này).

**Đối chiếu NFR:**
| NFR/CON | Đáp ứng bằng |
|---|---|
| NFR-02 khả dụng 99,9% | Bản sao trên 2 vùng khả dụng; CSDL có bản sao dự phòng |
| NFR-03, ADR-04 | Egress proxy + masking trước LLM |
| NFR-04 mã hóa | TLS/mTLS giữa các vùng; mã hóa lưu trữ |
| NFR-05 mở rộng ×3 | Tự động mở rộng ngang Assistant Backend |
| NFR-06 append-only | Audit Store trong vùng bảo mật cao, chỉ CT-08 được ghi |
| CON-03 dữ liệu tại VN | Toàn bộ kho dữ liệu trên đám mây riêng tại Việt Nam |

## 7. Ứng dụng
- Đánh giá an ninh và tuân thủ với ATTT (SH-08), pháp chế (SH-07).
- Lập kế hoạch hạ tầng, chi phí, khôi phục thảm họa.
- Đầu vào cho [giai đoạn Triển khai](../../M3-sdlc/C1-cac-giai-doan-sdlc/07-trien-khai.md).

## 8. So sánh
| | C4 Deployment | UML Deployment | Sơ đồ mạng của hạ tầng |
|---|---|---|---|
| Phần tử | Deployment node + container instance | Node, artifact, execution environment | Thiết bị mạng, IP |
| Mức chi tiết | Vừa | Vừa – chi tiết | Rất chi tiết |
| Người đọc | Kiến trúc, vận hành | Kiến trúc | Đội mạng |

## 9. Lỗi tư duy phổ biến
- **Một bản sao cho mọi thứ** rồi hứa 99,9%.
- **Bỏ qua phụ thuộc ngoài** khi tính khả dụng (LLM 99,5%).
- **Chỉ có môi trường production trên sơ đồ** – staging khác production gây lỗi khi phát hành.
- **Vẽ vùng mạng mà không nói luồng nào được phép đi qua ranh giới.**

## 10. Tóm tắt
- Kiến trúc triển khai ánh xạ container lên hạ tầng: vùng mạng, nút, bản sao, dự phòng.
- Nhiều NFR (khả dụng, bảo mật, lưu trữ, vị trí dữ liệu) chỉ đạt được ở mức này.
- Khả dụng theo chuỗi; phòng thủ nhiều lớp; kiểm soát đi ra.

**Kỹ năng thực hành cần đạt:** vẽ kiến trúc triển khai có vùng mạng, số bản sao, và lập bảng đối chiếu từng NFR liên quan với cơ chế đáp ứng.

## 11. Kiến thức liên quan
- Tiếp theo: [Module 9 – Tích hợp đầu–cuối](../../M9-tich-hop/README.md).
- Nguồn: Brown, S. *C4 model – Deployment diagram* (c4model.com); Bass, Clements & Kazman (2021) ch. 4 (Availability), ch. 8 (Security); Nygard, M. (2018). *Release It!* (2nd ed.).

---
[⬅️ C4 và UML](05-c4-va-uml.md) · [➡️ Module 9](../../M9-tich-hop/README.md)
