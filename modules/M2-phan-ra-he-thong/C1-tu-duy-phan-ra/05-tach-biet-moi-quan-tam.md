# Tách biệt mối quan tâm (Separation of Concerns)

> **M2 · Chương 1 · Khái niệm 5/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân rã chức năng](04-phan-ra-chuc-nang-phan-cap.md)
> [⬅️ Phân rã chức năng](04-phan-ra-chuc-nang-phan-cap.md) · [➡️ Tính module](06-tinh-module-modularity.md)

## 1. Mục tiêu học tập
- Định nghĩa "mối quan tâm" (concern) và nguyên lý tách biệt mối quan tâm.
- Nhận ra các mối quan tâm cắt ngang (cross-cutting concerns).
- Áp dụng nguyên lý này cho mô hình phân tích, kiến trúc và tài liệu.

## 2. Bối cảnh
Năm 1974, Edsger Dijkstra viết bài *On the role of scientific thought*, đặt ra cụm từ **"separation of concerns"**: khi nghiên cứu một khía cạnh của vấn đề, hãy tạm gác các khía cạnh khác – không phải vì chúng không quan trọng, mà vì trộn tất cả cùng lúc thì không suy nghĩ rõ được. Nguyên lý này đã trở thành nền móng của gần như mọi kỹ thuật thiết kế phần mềm: module, phân tầng, MVC, microservices.

## 3. Khái niệm cốt lõi
**Mối quan tâm (Concern)** là một khía cạnh, một trách nhiệm hoặc một nhóm yêu cầu mà hệ thống phải xử lý. Ví dụ: hiển thị giao diện, quy tắc nghiệp vụ, lưu trữ dữ liệu, bảo mật, ghi log.

**Tách biệt mối quan tâm (Separation of Concerns, SoC)** là nguyên lý: **mỗi phần của hệ thống (hoặc của mô hình, của tài liệu) chỉ xử lý một mối quan tâm**, và các mối quan tâm khác nhau được đặt ở các phần khác nhau.

**Hình ảnh trực giác:** nhà bếp nhà hàng chia trạm: trạm rau, trạm nướng, trạm tráng miệng. Đầu bếp trạm nướng không cần biết công thức bánh. Khi đổi thực đơn tráng miệng, trạm nướng không bị ảnh hưởng.

**Mô hình tư duy:** với mỗi khối, hỏi "**khối này thay đổi vì lý do gì?**". Nếu có hai lý do độc lập (ví dụ: "khi đổi giao diện" và "khi đổi quy tắc lãi suất"), khối đang trộn hai mối quan tâm.

## 4. Nguyên lý hoạt động
**Vì sao tách giúp ích:**
- **Hiểu:** mỗi phần nhỏ, một chủ đề.
- **Thay đổi:** sửa một mối quan tâm chỉ chạm một phần.
- **Phân công:** chuyên gia mỗi lĩnh vực làm phần của mình.
- **Tái sử dụng:** phần chỉ lo một việc dễ dùng lại.

**Mối quan tâm cắt ngang (Cross-cutting concerns):** có những mối quan tâm **xuất hiện ở khắp nơi**, không gói gọn được vào một khối: bảo mật, ghi nhật ký kiểm toán, xử lý lỗi, đo hiệu năng. Cách xử lý thường là tách chúng thành **dịch vụ dùng chung** hoặc **cơ chế chung** (ví dụ: mọi khối phát sự kiện, một dịch vụ kiểm toán riêng thu thập – xem ADR-02 trong [case study](../../../case-study/bankassist.md)).

Liên hệ: nguyên lý **trách nhiệm đơn nhất (Single Responsibility Principle)** của Robert C. Martin – "một module chỉ nên có một lý do để thay đổi" – là cách diễn đạt SoC ở mức lớp/module.

## 5. Phân loại: tách theo chiều nào
| Chiều tách | Ví dụ | Áp dụng ở |
|---|---|---|
| Theo **chức năng nghiệp vụ** | Tri thức / Giao dịch / Chuyển giao | Phân rã chức năng, microservices |
| Theo **tầng kỹ thuật** | Trình bày / Nghiệp vụ / Dữ liệu | [Kiến trúc phân tầng](../../M8-kien-truc/C2-kieu-kien-truc/01-layered.md), [MVC](../../M8-kien-truc/C2-kieu-kien-truc/06-mvc.md) |
| Theo **góc nhìn mô hình** | Quy trình / Dữ liệu / Hành vi / Triển khai | Mỗi loại sơ đồ một góc nhìn |
| Theo **người đọc tài liệu** | Tài liệu nghiệp vụ / tài liệu kỹ thuật | Tổ chức tài liệu |
| **Yêu cầu chức năng / phi chức năng** | "Làm gì" / "tốt đến mức nào" | [Kỹ nghệ yêu cầu](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/00-tong-quan.md) |

## 6. Minh họa: BankAssist
**Thiết kế trộn lẫn (tệ):** một khối "Chatbot" vừa nhận tin nhắn, vừa gọi LLM, vừa quyết định chuyển tiền, vừa gọi Core Banking, vừa ghi log. Hậu quả: đổi nhà cung cấp LLM có thể làm hỏng luồng chuyển tiền; kiểm toán viên không chỉ ra được đâu là kiểm soát giao dịch.

**Thiết kế tách biệt (tốt):**
| Mối quan tâm | Đặt ở đâu |
|---|---|
| Hội thoại, ngữ cảnh | 1 Quản lý hội thoại |
| Hiểu ngôn ngữ (thay đổi khi đổi mô hình AI) | 2 Hiểu ngôn ngữ |
| Quy tắc giao dịch, an toàn (thay đổi khi đổi chính sách rủi ro) | 4 Giao dịch – Transaction Service riêng |
| Kiểm toán (cắt ngang) | Mọi khối phát sự kiện → Audit & Analytics Service |

```mermaid
flowchart LR
    U["Khách"] --> H["Hội thoại"]
    H --> N["Hiểu ngôn ngữ"]
    N -->|"ý định + tham số có cấu trúc"| T["Giao dịch"]
    H -.->|"sự kiện"| A["Kiểm toán"]
    N -.->|"sự kiện"| A
    T -.->|"sự kiện"| A
```
**Cách đọc:** mũi tên liền là luồng xử lý chính; mũi tên nét đứt là sự kiện gửi tới mối quan tâm cắt ngang "Kiểm toán". Điểm mấu chốt: "Hiểu ngôn ngữ" chỉ trao **ý định có cấu trúc** cho "Giao dịch" – quy tắc an toàn không phụ thuộc vào mô hình AI.

## 7. Ứng dụng
- **Phân tích:** tách yêu cầu chức năng khỏi phi chức năng; tách quy trình khỏi dữ liệu.
- **Thiết kế:** mỗi module/dịch vụ có một trách nhiệm chính.
- **Tài liệu:** mỗi sơ đồ một góc nhìn, mỗi tài liệu một nhóm người đọc.
- **AI an toàn:** tách "hiểu" (xác suất, có thể sai) khỏi "quyết định giao dịch" (quy tắc cứng, kiểm toán được).

## 8. So sánh
| | Tách biệt mối quan tâm | Phân rã |
|---|---|---|
| Bản chất | **Nguyên lý** (nên tách theo tiêu chí nào) | **Hành động** (chia nhỏ) |
| Quan hệ | SoC cho biết phân rã **theo đường nào** là tốt | |

| | SoC | Tính module | Cohesion |
|---|---|---|---|
| Là | Nguyên lý định hướng | Tính chất của hệ thống được chia tốt | Thước đo mức "một mối quan tâm" bên trong một module |

## 9. Lỗi tư duy phổ biến
- **Tách quá vụn:** mỗi hàm một dịch vụ, chi phí giao tiếp vượt lợi ích.
- **Tách theo công nghệ thay vì theo lý do thay đổi.**
- **Quên mối quan tâm cắt ngang**, để mỗi khối tự ghi log theo một kiểu.
- **Tưởng tách là xong**, không định nghĩa giao diện giữa các phần.

## 10. Tóm tắt
- Mỗi phần chỉ lo **một mối quan tâm**; câu hỏi kiểm tra: "khối này thay đổi vì mấy lý do?".
- Mối quan tâm **cắt ngang** (bảo mật, kiểm toán, log) cần cơ chế dùng chung.
- SoC là nguyên lý gốc của module, phân tầng, MVC, microservices.

**Kỹ năng thực hành cần đạt:** chỉ ra một khối đang trộn nhiều mối quan tâm và đề xuất cách tách kèm giao diện giữa các phần.

## 11. Kiến thức liên quan
- Tiếp theo: [Tính module](06-tinh-module-modularity.md).
- [Kiến trúc phân tầng](../../M8-kien-truc/C2-kieu-kien-truc/01-layered.md), [MVC](../../M8-kien-truc/C2-kieu-kien-truc/06-mvc.md).
- Nguồn: Dijkstra (1974/1982); Martin (2017) *Clean Architecture*.

---
[⬅️ Phân rã chức năng](04-phan-ra-chuc-nang-phan-cap.md) · [➡️ Tính module](06-tinh-module-modularity.md)
