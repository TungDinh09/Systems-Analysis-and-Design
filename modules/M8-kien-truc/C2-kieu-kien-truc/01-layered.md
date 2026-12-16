# Kiến trúc phân tầng (Layered Architecture)

> **M8 · Chương 2 · Khái niệm 1/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Trách nhiệm và phụ thuộc](../C1-nen-tang-kien-truc/04-trach-nhiem-va-phu-thuoc.md), [Tách biệt mối quan tâm](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/05-tach-biet-moi-quan-tam.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Client-Server](02-client-server.md)

## 1. Mục tiêu học tập
- Mô tả kiến trúc phân tầng và quy tắc phụ thuộc giữa tầng.
- Phân biệt tầng đóng/mở, và phân tầng truyền thống với Clean/Hexagonal.
- Nhận diện ưu nhược điểm và khi nào nên dùng.

## 2. Bối cảnh
Kiểu kiến trúc (architectural style) là **mẫu tổ chức đã được kiểm chứng**, có tên, có quy tắc và đánh đổi đã biết. Phân tầng là kiểu phổ biến nhất – gần như mặc định cho ứng dụng nghiệp vụ – vì nó áp dụng trực tiếp [tách biệt mối quan tâm](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/05-tach-biet-moi-quan-tam.md).

## 3. Khái niệm cốt lõi
**Kiến trúc phân tầng:** tổ chức mã thành các **tầng (layer)** xếp chồng, mỗi tầng có một loại trách nhiệm, và **tầng trên chỉ phụ thuộc tầng dưới**.

Bốn tầng điển hình:
| Tầng | Trách nhiệm | Trong Transaction Service |
|---|---|---|
| Trình bày / API (presentation) | Nhận yêu cầu, định dạng trả lời | Controller `POST /transfers` |
| Ứng dụng (application) | Điều phối ca sử dụng | `TransferUseCase`: tạo yêu cầu, gọi chấm điểm, phát OTP |
| Miền (domain) | Quy tắc nghiệp vụ | `TransactionRequest`, RULE-01…05 |
| Hạ tầng / dữ liệu (infrastructure) | CSDL, gọi hệ thống ngoài | Repository, client Core Banking, client OTP |

## 4. Nguyên lý hoạt động
- **Tầng đóng (closed layer):** yêu cầu phải đi qua từng tầng; không được nhảy cóc. Giữ cô lập.
- **Tầng mở (open layer):** cho phép nhảy qua (ví dụ tầng dịch vụ dùng chung). Linh hoạt hơn nhưng dễ lẫn lộn.
- **Biến thể đảo ngược (Clean / Hexagonal / Onion):** tầng miền nằm **ở tâm**, không phụ thuộc gì; hạ tầng phụ thuộc vào interface do miền định nghĩa (DIP). Quy tắc nghiệp vụ không bị kéo theo khi đổi CSDL hay nhà cung cấp.

## 5. Phân loại
| Biến thể | Hướng phụ thuộc |
|---|---|
| Phân tầng truyền thống (N-layer) | Trên → dưới, miền phụ thuộc hạ tầng |
| Hexagonal / Ports & Adapters (Cockburn) | Adapter → port (interface) của lõi |
| Clean Architecture (Martin) | Mọi vòng ngoài → vòng trong |
| Phân tầng vật lý (N-tier) | Tầng triển khai trên máy khác nhau (xem [Client-Server](02-client-server.md)) |

Lưu ý: **layer** (tầng logic trong mã) khác **tier** (tầng vật lý, máy chủ riêng).

## 6. Minh họa: Transaction Service theo kiểu Clean/Hexagonal
```mermaid
flowchart TB
    subgraph OUT["Vòng ngoài – adapter"]
        API["REST Controller"]
        REPO["PostgreSQL Repository"]
        CBC["Core Banking Client"]
        OTPC["OTP Gateway Client"]
    end
    subgraph APP["Tầng ứng dụng"]
        UC["TransferUseCase<br/>CardUseCase"]
    end
    subgraph DOM["Tầng miền (tâm)"]
        D["TransactionRequest<br/>OtpChallenge<br/>RiskPolicy (RULE-01..05)"]
        P["«interface» ports:<br/>TransactionRepository,<br/>CoreBankingPort, OtpPort"]
    end
    API --> UC
    UC --> D
    UC --> P
    REPO -.->|"hiện thực"| P
    CBC -.->|"hiện thực"| P
    OTPC -.->|"hiện thực"| P
```
**Cách đọc:** mũi tên là "phụ thuộc vào". Mọi mũi tên đều chỉ **vào trong**: controller gọi use case; use case dùng miền và các port (interface); adapter hạ tầng **hiện thực** port (nét đứt). Tầng miền không biết PostgreSQL hay Core Banking → kiểm thử RULE-01…05 không cần hệ thống ngoài.

## 7. Ứng dụng
- Cấu trúc bên trong **mỗi** container (Assistant Backend, Transaction Service).
- Ứng dụng nghiệp vụ CRUD, hệ thống doanh nghiệp.
- Kết hợp với kiểu khác ở mức hệ thống (layered bên trong, microservices bên ngoài).

## 8. So sánh
| | Phân tầng truyền thống | Clean/Hexagonal |
|---|---|---|
| Miền phụ thuộc hạ tầng | Có | Không |
| Dễ kiểm thử quy tắc nghiệp vụ | Trung bình | Cao |
| Số lớp/interface | Ít | Nhiều hơn |
| Hợp với | Ứng dụng đơn giản | Miền nghiệp vụ phức tạp |

## 9. Lỗi tư duy phổ biến
- **Tầng "chui qua" (sinkhole):** mỗi tầng chỉ chuyển tiếp lời gọi, không làm gì → thêm mã vô ích.
- **Quy tắc nghiệp vụ rò lên controller** hoặc xuống câu SQL.
- **Nhầm layer với tier** → nghĩ phân tầng bắt buộc nhiều máy chủ.

## 10. Tóm tắt
- Phân tầng: trình bày – ứng dụng – miền – hạ tầng; tầng trên phụ thuộc tầng dưới.
- Biến thể Clean/Hexagonal đặt miền ở tâm, hạ tầng phụ thuộc vào interface.
- Phù hợp cấu trúc bên trong một container; layer ≠ tier.

**Kỹ năng thực hành cần đạt:** phân loại các lớp của một container vào đúng tầng và kiểm tra mọi phụ thuộc đi đúng hướng.

## 11. Kiến thức liên quan
- Tiếp theo: [Client-Server](02-client-server.md).
- [MVC](06-mvc.md), [C4 Component](../C3-c4-va-trien-khai/04-c4-component-code.md).
- Nguồn: Buschmann et al. (1996). *Pattern-Oriented Software Architecture Vol. 1* (Layers); Richards & Ford (2020) ch. 10; Martin (2017) ch. 22; Cockburn (2005).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Client-Server](02-client-server.md)
