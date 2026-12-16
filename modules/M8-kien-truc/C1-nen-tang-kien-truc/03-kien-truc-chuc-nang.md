# Kiến trúc chức năng (Functional Architecture)

> **M8 · Chương 1 · Khái niệm 3/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [FDD](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md), [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md)
> [⬅️ Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md) · [➡️ Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md)

## 1. Mục tiêu học tập
- Định nghĩa kiến trúc chức năng và phân biệt với kiến trúc kỹ thuật.
- Ánh xạ khối chức năng (từ FDD/DFD) sang thành phần/container.
- Dùng ma trận ánh xạ để phát hiện chức năng "mồ côi" hoặc thành phần quá tải.

## 2. Bối cảnh
Phân tích cho ta danh sách chức năng (FDD) và luồng dữ liệu (DFD) – **hệ thống làm gì**. Thiết kế cần trả lời **khối phần mềm nào làm việc đó**. Kiến trúc chức năng là cây cầu: nhóm chức năng thành khối có trách nhiệm rõ, trước khi quyết định công nghệ.

## 3. Khái niệm cốt lõi
**Kiến trúc chức năng:** cách tổ chức **các khối chức năng** của hệ thống, **trách nhiệm** của mỗi khối và **luồng thông tin** giữa chúng, **độc lập với công nghệ**.
**Kiến trúc kỹ thuật (technical architecture):** cách hiện thực các khối đó bằng tiến trình, container, CSDL, mạng, công nghệ cụ thể.

Một khối chức năng có thể nằm trong một container; một container có thể chứa nhiều khối (Assistant Backend chứa 4 khối).

## 4. Nguyên lý hoạt động
1. Lấy khối chức năng cấp 1 từ FDD (hoặc process mức 0 từ DFD).
2. Gom/tách theo **độ kết dính** (cohesion): chức năng cùng dữ liệu, cùng tốc độ thay đổi, cùng yêu cầu bảo mật thì ở cùng khối.
3. Gán mỗi khối vào container dựa trên **thuộc tính chất lượng** (bảo mật, mở rộng, đội sở hữu).
4. Kiểm tra: mọi chức năng có chủ; không container nào ôm chức năng không liên quan.

## 5. Phân loại cách gom khối
| Tiêu chí gom | Ví dụ |
|---|---|
| Theo năng lực nghiệp vụ (business capability) | Hội thoại, Tri thức, Giao dịch |
| Theo dữ liệu sở hữu | Khối nào sở hữu `TransactionRequest` |
| Theo yêu cầu chất lượng | Giao dịch cô lập vì bảo mật |
| Theo đội (định luật Conway) | Đội Core Banking quen tích hợp → sở hữu Transaction Service |

**Định luật Conway (Conway's law):** cấu trúc hệ thống có xu hướng phản chiếu cấu trúc giao tiếp của tổ chức xây dựng nó.

## 6. Minh họa: ánh xạ chức năng → container của BankAssist
```mermaid
flowchart LR
    subgraph CN["Khối chức năng (FDD)"]
        F1["1 Quản lý hội thoại"]
        F2["2 Hiểu ngôn ngữ"]
        F3["3 Tri thức"]
        F4["4 Giao dịch"]
        F5["5 Chuyển giao"]
        F6["6 Giám sát"]
    end
    subgraph CT["Container (C4)"]
        C2["CT-02 Assistant Backend"]
        C3["CT-03 Transaction Service"]
        C4["CT-04 Knowledge Admin Portal"]
        C8["CT-08 Audit & Analytics"]
    end
    F1 --> C2
    F2 --> C2
    F3 --> C2
    F3 -->|"3.3 Quản lý kho"| C4
    F4 --> C3
    F5 --> C2
    F6 --> C8
```
**Cách đọc:** trái là khối chức năng (công nghệ trung lập), phải là container (đơn vị triển khai). Khối 3 trải trên hai container: tìm kiếm/sinh câu trả lời trong Assistant Backend, quản lý kho (3.3) trong Knowledge Admin Portal. Khối 4 tách riêng vì bảo mật (ADR-01).

**Ma trận kiểm tra** (rút gọn từ [bảng ánh xạ](../../../case-study/bankassist.md) mục 11):
| Khối | Process DFD | Container | Nhận xét |
|---|---|---|---|
| 1 | P1 | CT-01, CT-02 | ✓ |
| 2 | P2 | CT-02 | ✓ Duy nhất gọi LLM (ADR-04) |
| 3 | P3 | CT-02, CT-04, CT-06 | ✓ |
| 4 | P4, P5 | CT-03 | ✓ |
| 5 | P6 | CT-02 | ✓ |
| 6 | P7 | CT-07, CT-08, CT-09 | ✓ |

## 7. Ứng dụng
- Cầu nối phân tích → thiết kế; đầu vào cho C4 Container.
- Chia đội và phạm vi trách nhiệm.
- Đánh giá tác động khi thêm chức năng: rơi vào khối nào?

## 8. So sánh
| | Kiến trúc chức năng | Kiến trúc kỹ thuật | FDD |
|---|---|---|---|
| Hỏi | Khối nào làm gì | Chạy trên gì | Hệ thống làm gì |
| Công nghệ | Không | Có | Không |
| Luồng giữa khối | Có | Có (giao thức) | Không |

## 9. Lỗi tư duy phổ biến
- **Một container cho mỗi chức năng cấp 1** một cách máy móc – bỏ qua chi phí vận hành.
- **Chia theo tầng kỹ thuật** (UI/logic/DB) mà quên năng lực nghiệp vụ.
- **Chức năng mồ côi** – có trong FDD nhưng không thuộc khối nào.

## 10. Tóm tắt
- Kiến trúc chức năng: khối chức năng, trách nhiệm, luồng – trung lập công nghệ.
- Gom theo cohesion, dữ liệu, chất lượng, đội; ánh xạ sang container.
- Ma trận ánh xạ giúp phát hiện thiếu sót.

**Kỹ năng thực hành cần đạt:** lập ma trận ánh xạ khối chức năng ↔ process ↔ container và giải thích mỗi ánh xạ.

## 11. Kiến thức liên quan
- Tiếp theo: [Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md).
- [C4 Container](../C3-c4-va-trien-khai/03-c4-container.md), [Truy vết xuyên mô hình](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md).
- Nguồn: Conway, M. E. (1968). How Do Committees Invent? *Datamation*; Rozanski & Woods (2011). *Software Systems Architecture* (2nd ed.), Functional viewpoint.

---
[⬅️ Kiến trúc và thiết kế](02-kien-truc-va-thiet-ke.md) · [➡️ Trách nhiệm và phụ thuộc](04-trach-nhiem-va-phu-thuoc.md)
