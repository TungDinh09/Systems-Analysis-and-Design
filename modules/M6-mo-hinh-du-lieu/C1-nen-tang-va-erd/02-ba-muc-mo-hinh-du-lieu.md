# Ba mức mô hình dữ liệu: khái niệm, logic, vật lý (Conceptual, Logical, Physical Data Models)

> **M6 · Chương 1 · Khái niệm 2/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Nền tảng mô hình dữ liệu](01-nen-tang-mo-hinh-du-lieu.md), [Trừu tượng hóa](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/03-truu-tuong-hoa-abstraction.md)
> [⬅️ Nền tảng mô hình dữ liệu](01-nen-tang-mo-hinh-du-lieu.md) · [➡️ Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md)

## 1. Mục tiêu học tập
- Phân biệt ba mức mô hình dữ liệu và người đọc của từng mức.
- Biết mỗi mức thêm thông tin gì.
- Hiểu nguồn gốc kiến trúc ba lược đồ ANSI/SPARC.

## 2. Bối cảnh
Nói về dữ liệu với giám đốc nghiệp vụ bằng "VARCHAR(255), chỉ mục B-tree" là vô ích; nói với lập trình viên bằng "khách có nhiều cuộc trò chuyện" là chưa đủ. Mỗi người đọc cần một **mức trừu tượng** khác. Ý tưởng tách mức bắt nguồn từ **kiến trúc ba lược đồ ANSI/SPARC** (1975): lược đồ ngoài (góc nhìn người dùng), khái niệm, trong (lưu trữ).

## 3. Khái niệm cốt lõi
| Mức | Định nghĩa | Chứa | Không chứa |
|---|---|---|---|
| **Khái niệm (Conceptual)** | Những khái niệm nghiệp vụ và quan hệ giữa chúng | Thực thể, quan hệ, bản số, có thể vài thuộc tính chính | Khóa ngoại, kiểu dữ liệu, công nghệ |
| **Logic (Logical)** | Cấu trúc dữ liệu đầy đủ theo một **loại** mô hình (thường quan hệ), độc lập sản phẩm cụ thể | Mọi thuộc tính, khóa chính, khóa ngoại, chuẩn hóa | Chỉ mục, phân vùng, kiểu riêng của sản phẩm |
| **Vật lý (Physical)** | Cách dữ liệu được hiện thực trong **một hệ quản trị CSDL cụ thể** | Bảng, cột, kiểu dữ liệu, chỉ mục, phân vùng, quyền | — |

## 4. Nguyên lý hoạt động
- Đi **từ khái niệm → logic → vật lý**, mỗi bước thêm quyết định.
- Quyết định ở mức thấp **không được làm sai** mức cao (ví dụ phi chuẩn hóa vì hiệu năng ở mức vật lý phải ghi lại lý do).
- Mức khái niệm thuộc **phân tích**; logic thuộc **phân tích/thiết kế**; vật lý thuộc **thiết kế**.

## 5. Phân loại theo người đọc và giai đoạn
| Mức | Người đọc chính | Giai đoạn SDLC |
|---|---|---|
| Khái niệm | Nghiệp vụ, nhà phân tích | Phân tích |
| Logic | Nhà phân tích, kiến trúc sư dữ liệu | Cuối phân tích – thiết kế |
| Vật lý | DBA, lập trình viên | Thiết kế – hiện thực |

## 6. Minh họa: `Conversation` và `Message` qua ba mức
**Khái niệm:**
```mermaid
erDiagram
    Customer ||--o{ Conversation : "mở"
    Conversation ||--|{ Message : "gồm"
```
**Logic** (quan hệ, có khóa):
```mermaid
erDiagram
    Customer ||--o{ Conversation : "mở"
    Conversation ||--|{ Message : "gồm"
    Customer {
        id customerId PK
        string coreBankingRef
    }
    Conversation {
        id conversationId PK
        id customerId FK
        string channel
        string status
        datetime startedAt
        datetime lastActivityAt
    }
    Message {
        id messageId PK
        id conversationId FK
        string sender
        text maskedContent
        string intent
        datetime createdAt
    }
```
**Vật lý** (PostgreSQL – CT-05, minh họa):
```sql
CREATE TABLE conversation (
  conversation_id  UUID PRIMARY KEY,
  customer_id      UUID NOT NULL REFERENCES customer(customer_id),
  channel          VARCHAR(10) NOT NULL CHECK (channel IN ('app','web')),
  status           VARCHAR(12) NOT NULL
                   CHECK (status IN ('Active','HandedOff','Closed','Expired')),
  started_at       TIMESTAMPTZ NOT NULL,
  last_activity_at TIMESTAMPTZ NOT NULL
);
CREATE INDEX idx_conversation_customer ON conversation(customer_id, started_at DESC);
```
**Cách đọc:** mức khái niệm chỉ có thực thể và quan hệ; mức logic thêm thuộc tính, PK, FK với kiểu tổng quát; mức vật lý chọn kiểu cụ thể (UUID, TIMESTAMPTZ), ràng buộc CHECK, chỉ mục phục vụ truy vấn "phiên gần nhất của khách". Ký pháp ERD dùng **Crow's Foot** (chân quạ), giải thích ở [Quan hệ và bản số](04-quan-he-ban-so.md).

## 7. Ứng dụng
- Mức khái niệm: xác nhận với nghiệp vụ, đặt cạnh Context Diagram.
- Mức logic: đầu vào thiết kế CSDL và API.
- Mức vật lý: tạo CSDL, tối ưu hiệu năng (NFR-01, NFR-05), bảo mật (mã hóa cột – NFR-04).

## 8. So sánh
| | Khái niệm | Logic | Vật lý |
|---|---|---|---|
| Độc lập công nghệ | Hoàn toàn | Độc lập sản phẩm | Phụ thuộc sản phẩm |
| Chi tiết | Thấp | Trung bình | Cao |
| Thay đổi khi đổi CSDL | Không | Ít | Có |

## 9. Lỗi tư duy phổ biến
- **Bắt đầu ở mức vật lý** – nghiệp vụ không xác nhận được.
- **Khóa ngoại trong mô hình khái niệm.**
- **Mức logic gắn với sản phẩm** (dùng kiểu riêng của PostgreSQL).
- **Không cập nhật mô hình khái niệm** khi mô hình vật lý thay đổi.

## 10. Tóm tắt
- Ba mức: **khái niệm** (nghiệp vụ), **logic** (cấu trúc đầy đủ, khóa, chuẩn hóa), **vật lý** (sản phẩm cụ thể).
- Mỗi mức cho một người đọc, thuộc một giai đoạn; đi từ trên xuống.

**Kỹ năng thực hành cần đạt:** biểu diễn một nhóm thực thể ở cả ba mức và giải thích thông tin thêm vào ở mỗi mức.

## 11. Kiến thức liên quan
- Tiếp theo: [Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md).
- [Trừu tượng hóa](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/03-truu-tuong-hoa-abstraction.md), [Mô hình quan hệ](../C2-co-so-du-lieu-quan-he/01-mo-hinh-quan-he.md).
- Nguồn: ANSI/X3/SPARC (1975). Interim report; Hoffer, Ramesh & Topi (2019) ch. 2, 4, 5; Simsion, G. & Witt, G. (2005). *Data Modeling Essentials* (3rd ed.). Morgan Kaufmann.

---
[⬅️ Nền tảng mô hình dữ liệu](01-nen-tang-mo-hinh-du-lieu.md) · [➡️ Thực thể và thuộc tính](03-thuc-the-thuoc-tinh.md)
