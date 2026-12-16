# M2 · Chương 1 – Tư duy phân rã

> **Cấp độ:** 1 – Nền tảng · **Thời gian đọc:** khoảng 90 phút · **Cần đọc trước:** [Module 1](../../M1-tu-duy-he-thong/README.md)
> [⬆️ Module 2](../README.md) · [➡️ Chương 2](../C2-ky-thuat-phan-ra/00-tong-quan.md)

## Mục tiêu chương
Chương này trả lời câu hỏi: **làm sao chia một thứ phức tạp thành các phần dễ hiểu, mà vẫn giữ được quan hệ giữa chúng, và biết cách chia nào là tốt?** Sau chương này, bạn có thể:
1. Đi từ triệu chứng đến tuyên bố vấn đề rõ ràng.
2. Chọn hướng top-down, bottom-up hoặc kết hợp.
3. Giữ mỗi mô hình ở một mức trừu tượng.
4. Phân rã chức năng theo các quy tắc chuẩn.
5. Đánh giá một cách chia bằng tách biệt mối quan tâm, cohesion, coupling, và ma trận trách nhiệm.

## Nội dung chương
| # | File | Khái niệm | Nhãn |
|---|---|---|---|
| 1 | [01-giai-quyet-van-de.md](01-giai-quyet-van-de.md) | Phương pháp giải quyết vấn đề | [Cốt lõi] |
| 2 | [02-top-down-bottom-up.md](02-top-down-bottom-up.md) | Từ trên xuống và từ dưới lên | [Cốt lõi] |
| 3 | [03-truu-tuong-hoa-abstraction.md](03-truu-tuong-hoa-abstraction.md) | Trừu tượng hóa và mức chi tiết | [Cốt lõi] |
| 4 | [04-phan-ra-chuc-nang-phan-cap.md](04-phan-ra-chuc-nang-phan-cap.md) | Phân rã chức năng và phân cấp | [Cốt lõi] |
| 5 | [05-tach-biet-moi-quan-tam.md](05-tach-biet-moi-quan-tam.md) | Tách biệt mối quan tâm | [Cốt lõi] |
| 6 | [06-tinh-module-modularity.md](06-tinh-module-modularity.md) | Tính module | [Cốt lõi] |
| 7 | [07-do-ket-dinh-cohesion.md](07-do-ket-dinh-cohesion.md) | Độ kết dính (Cohesion) | [Cốt lõi] |
| 8 | [08-do-phu-thuoc-coupling.md](08-do-phu-thuoc-coupling.md) | Độ phụ thuộc (Coupling) | [Cốt lõi] |
| 9 | [09-ranh-gioi-va-trach-nhiem.md](09-ranh-gioi-va-trach-nhiem.md) | Xác định ranh giới và trách nhiệm | [Cốt lõi] |

## Các khái niệm liên quan với nhau thế nào
```mermaid
flowchart TB
    PS["Giải quyết vấn đề"] --> TD["Top-down / Bottom-up<br/>(hướng đi)"]
    TD --> DEC["Phân rã chức năng<br/>(hành động chia)"]
    AB["Trừu tượng hóa<br/>(mức chi tiết)"] --> DEC
    SOC["Tách biệt mối quan tâm<br/>(nguyên lý: chia theo đường nào)"] --> MOD["Tính module<br/>(kết quả mong muốn)"]
    DEC --> MOD
    MOD --> COH["Cohesion cao"]
    MOD --> COU["Coupling thấp"]
    COH --> RES["Ranh giới và trách nhiệm<br/>(áp dụng tổng hợp)"]
    COU --> RES
```
**Cách đọc:** đi từ trên xuống: xác định vấn đề, chọn hướng, chia ở đúng mức, theo đúng nguyên lý, để đạt tính module được đo bằng cohesion và coupling, và cuối cùng thể hiện thành ranh giới trách nhiệm.

## Tóm tắt chương
1. **Vấn đề** = khoảng cách hiện trạng – mong muốn; tách khỏi triệu chứng và giải pháp.
2. **Top-down** cho khung, **bottom-up** cho sự thật; kết hợp và gặp nhau ở giữa.
3. **Trừu tượng hóa**: mỗi sơ đồ một mức; trừu tượng ≠ mơ hồ.
4. **Phân rã chức năng**: động từ + danh từ, quy tắc 100%, không chồng lấn, dừng khi mô tả được bằng IPO.
5. **SoC**: mỗi phần một mối quan tâm; xử lý riêng mối quan tâm cắt ngang.
6. **Module**: trách nhiệm + giao diện + che giấu + thay thế được.
7. **Cohesion cao**: câu mô tả không có "và". **Coupling thấp**: "đổi X thì ai phải đổi theo?".
8. **Trách nhiệm**: mỗi trách nhiệm một chủ; ma trận trách nhiệm phát hiện chồng lấn và khoảng trống.

## Kiến thức liên quan
- [Chương 2 – Kỹ thuật phân rã](../C2-ky-thuat-phan-ra/00-tong-quan.md): các sơ đồ thể hiện kết quả phân rã.
- [M8 – Kiến trúc](../../M8-kien-truc/README.md): cohesion, coupling, trách nhiệm ở cấp kiến trúc.

## Tài liệu tham khảo chính
- Parnas (1972); Yourdon & Constantine (1979); Dijkstra (1974); DeMarco (1978).
- Đầy đủ: [references.md](../../../references.md).
