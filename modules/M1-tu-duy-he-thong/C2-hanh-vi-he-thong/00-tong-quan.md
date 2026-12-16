# M1 · Chương 2 – Hành vi hệ thống

> **Cấp độ:** 1 – Nền tảng · **Thời gian đọc:** khoảng 45 phút · **Cần đọc trước:** [Chương 1](../C1-he-thong-ranh-gioi-ipo/00-tong-quan.md)
> [⬅️ Chương 1](../C1-he-thong-ranh-gioi-ipo/00-tong-quan.md) · [⬆️ Module 1](../README.md) · [➡️ Chương 3](../C3-vi-tri-cua-sad/00-tong-quan.md)

## Mục tiêu chương
Chương 1 nhìn hệ thống như một "bức ảnh". Chương này thêm **thời gian**: hệ thống tự điều chỉnh, trao đổi với môi trường và thay đổi trạng thái ra sao. Sau chương này, bạn có thể:
1. Nhận ra và phân loại vòng phản hồi.
2. Thiết kế cơ chế điều khiển đủ bốn phần tử.
3. Đánh giá mức độ mở của hệ thống.
4. Phân biệt góc nhìn cấu trúc tĩnh và hành vi động, và chọn nhóm sơ đồ tương ứng.

## Nội dung chương
| # | File | Khái niệm | Nhãn |
|---|---|---|---|
| 1 | [01-vong-phan-hoi-feedback-loop.md](01-vong-phan-hoi-feedback-loop.md) | Vòng phản hồi (Feedback Loop) | [Cốt lõi] |
| 2 | [02-co-che-dieu-khien-control.md](02-co-che-dieu-khien-control.md) | Cơ chế điều khiển (Control) | [Cốt lõi] |
| 3 | [03-he-thong-mo-dong-open-closed.md](03-he-thong-mo-dong-open-closed.md) | Hệ thống mở và đóng | [Cốt lõi] |
| 4 | [04-cau-truc-tinh-hanh-vi-dong.md](04-cau-truc-tinh-hanh-vi-dong.md) | Cấu trúc tĩnh và hành vi động | [Cốt lõi] |

## Các khái niệm liên quan với nhau thế nào
```mermaid
flowchart LR
    IPO["IPO (chương 1)"] -->|"thêm mũi tên quay ngược"| FB["Vòng phản hồi"]
    FB -->|"thiết kế có chủ đích, có chuẩn"| CT["Cơ chế điều khiển"]
    FB -->|"trao đổi với môi trường qua thời gian"| OC["Hệ thống mở / đóng"]
    CT --> SD["Hành vi động"]
    OC --> SD
    SD <-->|"phải nhất quán"| ST["Cấu trúc tĩnh"]
```
**Cách đọc:** sơ đồ khái niệm; mỗi mũi tên kèm nhãn mô tả cách khái niệm sau phát triển từ khái niệm trước.

## Tóm tắt chương
1. **Vòng phản hồi:** đầu ra quay lại ảnh hưởng đầu vào. **Cân bằng** giữ ổn định; **tăng cường** khuếch đại. Độ trễ gây dao động.
2. **Cơ chế điều khiển:** chuẩn + cảm biến + bộ so sánh + bộ tác động. Feedback sửa sau, feedforward chặn trước. Kiểm soát phòng ngừa, phát hiện, khắc phục.
3. **Mở/đóng:** là thang trượt. Hệ thống mở cần đầu vào mới để chống entropy.
4. **Tĩnh/động:** "có gì, nối thế nào" vs "xảy ra gì, khi nào". Hành vi động gồm luồng, tương tác, trạng thái.

## Kiến thức liên quan
- [Yêu cầu phi chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md) – thường được đảm bảo bằng cơ chế điều khiển.
- [State Machine Diagram](../../M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md), [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md).
- [Chọn sơ đồ theo góc nhìn](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md).

## Tài liệu tham khảo chính
- Meadows, D. H. (2008). *Thinking in Systems*, ch. 1–2.
- Wiener, N. (1948). *Cybernetics*.
- Kendall & Kendall (2019), ch. 2.
- Đầy đủ: [references.md](../../../references.md).
