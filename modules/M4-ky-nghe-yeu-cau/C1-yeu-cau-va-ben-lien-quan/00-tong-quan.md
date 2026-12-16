# Chương 1 – Yêu cầu và bên liên quan

> **Module 4 · Chương 1** · Mức độ: Cơ bản → Trung bình · Thời lượng gợi ý: 60–75 phút · Cần đọc trước: [Module 3](../../M3-sdlc/README.md)
> [⬅️ Module 4](../README.md) · [➡️ Yêu cầu](01-yeu-cau-requirement.md)

## Mục tiêu chương
- Hiểu yêu cầu là gì và các tầng yêu cầu từ nghiệp vụ tới hệ thống.
- Phân biệt yêu cầu nghiệp vụ, bên liên quan, chức năng, phi chức năng, ràng buộc, giả định.
- Biết xác định và phân loại bên liên quan để biết hỏi ai.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Yêu cầu](01-yeu-cau-requirement.md) | Cốt lõi | Yêu cầu là gì, thế nào là yêu cầu tốt? |
| 2 | [Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md) | Cốt lõi | Vì sao tổ chức cần? |
| 3 | [Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md) | Cốt lõi | Từng nhóm người cần gì? |
| 4 | [Yêu cầu chức năng](04-yeu-cau-chuc-nang.md) | Cốt lõi | Hệ thống phải làm gì? |
| 5 | [Yêu cầu phi chức năng](05-yeu-cau-phi-chuc-nang.md) | Cốt lõi | Tốt đến mức nào? |
| 6 | [Ràng buộc và giả định](06-rang-buoc-gia-dinh.md) | Cốt lõi | Giới hạn nào, điều gì chưa chắc? |
| 7 | [Phân tích bên liên quan](07-phan-tich-ben-lien-quan.md) | Cốt lõi | Hỏi ai, mức độ tham gia thế nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart TB
    SA["Phân tích bên liên quan"] -->|"cho biết hỏi ai"| SR["Yêu cầu bên liên quan"]
    BR["Yêu cầu nghiệp vụ"] --> SR
    SR --> FR["Yêu cầu chức năng"]
    SR --> NFR["Yêu cầu phi chức năng"]
    CA["Ràng buộc, giả định"] -.->|"giới hạn"| FR
    CA -.->|"giới hạn"| NFR
    NFR -->|"động lực của"| ARC["Kiến trúc (M8)"]
```
**Cách đọc:** yêu cầu đi từ tổ chức (BR) qua từng nhóm người (bên liên quan) tới hệ thống (FR, NFR); phân tích bên liên quan cho biết cần lấy yêu cầu từ ai; ràng buộc và giả định giới hạn không gian giải pháp; NFR dẫn dắt kiến trúc.

## Tóm tắt chương
- Yêu cầu có tầng, tầng dưới truy vết lên tầng trên.
- FR = làm gì; NFR = tốt đến đâu, phải đo được.
- Ràng buộc tuân thủ, giả định kiểm chứng.
- Phân tích bên liên quan trước khi thu thập yêu cầu.

## Kiến thức liên quan
- [Chương 2 – Thu thập và quản lý yêu cầu](../C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md).
- [Sổ đăng ký case study](../../../case-study/bankassist.md) – danh sách BR, FR, NFR, CON, ASM, SH đầy đủ.

## Tài liệu tham khảo chính
- ISO/IEC/IEEE 29148:2018 – Requirements engineering.
- IIBA (2015). *A Guide to the Business Analysis Body of Knowledge (BABOK Guide) v3*.
- Wiegers, K., & Beatty, J. (2013). *Software Requirements* (3rd ed.). Microsoft Press.
- ISO/IEC 25010:2023 – Product quality model.

---
[⬅️ Module 4](../README.md) · [➡️ Yêu cầu](01-yeu-cau-requirement.md)
