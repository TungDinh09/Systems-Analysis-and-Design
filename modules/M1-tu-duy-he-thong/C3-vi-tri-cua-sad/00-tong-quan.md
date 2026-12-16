# M1 · Chương 3 – Vị trí của SA&D

> **Cấp độ:** 1 – Nền tảng · **Thời gian đọc:** khoảng 35 phút · **Cần đọc trước:** [Chương 1](../C1-he-thong-ranh-gioi-ipo/00-tong-quan.md), [Chương 2](../C2-hanh-vi-he-thong/00-tong-quan.md)
> [⬅️ Chương 2](../C2-hanh-vi-he-thong/00-tong-quan.md) · [⬆️ Module 1](../README.md) · [➡️ Module 2](../../M2-phan-ra-he-thong/README.md)

## Mục tiêu chương
Sau chương này, bạn có thể:
1. Phân biệt và kết hợp tư duy hệ thống với tư duy phân tích.
2. Phân biệt phân tích (cái gì) với thiết kế (như thế nào), thiết kế logic với vật lý.
3. Đặt SA&D vào bức tranh kỹ nghệ phần mềm, phân biệt vòng đời – phương pháp luận – kỹ thuật – ngôn ngữ mô hình.

## Nội dung chương
| # | File | Khái niệm | Nhãn |
|---|---|---|---|
| 1 | [01-tu-duy-he-thong-va-phan-tich.md](01-tu-duy-he-thong-va-phan-tich.md) | Tư duy hệ thống và tư duy phân tích | [Cốt lõi] |
| 2 | [02-phan-tich-va-thiet-ke.md](02-phan-tich-va-thiet-ke.md) | Phân tích hệ thống và thiết kế hệ thống | [Cốt lõi] |
| 3 | [03-sad-trong-ky-nghe-phan-mem.md](03-sad-trong-ky-nghe-phan-mem.md) | SA&D trong kỹ nghệ phần mềm | [Cốt lõi] |

## Các khái niệm liên quan với nhau thế nào
```mermaid
flowchart TB
    TH["Tư duy hệ thống<br/>(nhìn rộng)"] --> PT["Phân tích hệ thống<br/>(cái gì)"]
    TP["Tư duy phân tích<br/>(nhìn sâu)"] --> PT
    PT --> TK["Thiết kế hệ thống<br/>(như thế nào)"]
    PT --> SAD["SA&D"]
    TK --> SAD
    SAD -->|"là một phần của"| SE["Kỹ nghệ phần mềm"]
```
**Cách đọc:** hai cách tư duy là "nguyên liệu" của hoạt động phân tích; phân tích dẫn đến thiết kế; cả hai hợp thành SA&D, một phần của kỹ nghệ phần mềm.

## Tóm tắt chương
1. **Phân tích** chia nhỏ để hiểu; **tư duy hệ thống** nhìn quan hệ và hệ quả. Luân phiên: nhìn rộng → nhìn sâu → nhìn rộng lại.
2. **Phân tích hệ thống** xác định *cái gì* trong không gian vấn đề; **thiết kế** xác định *như thế nào* trong không gian giải pháp, gồm mức logic và vật lý.
3. **SA&D** là cầu nối nghiệp vụ – kỹ thuật. Bốn tầng không được trộn lẫn: vòng đời, phương pháp luận, kỹ thuật, ngôn ngữ mô hình.

## Kiến thức liên quan
- [M2 – Phân rã hệ thống](../../M2-phan-ra-he-thong/README.md): công cụ cụ thể của tư duy phân tích.
- [M3 – SDLC](../../M3-sdlc/README.md): khung vòng đời đặt phân tích và thiết kế vào đúng chỗ.

## Tài liệu tham khảo chính
- Ackoff, R. L. (1999). *Ackoff's Best*.
- Dennis, Wixom & Roth (2018), ch. 1.
- Sommerville (2015), ch. 1.
- Đầy đủ: [references.md](../../../references.md).
