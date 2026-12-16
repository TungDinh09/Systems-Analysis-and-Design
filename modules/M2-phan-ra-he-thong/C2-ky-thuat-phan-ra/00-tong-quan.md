# M2 · Chương 2 – Kỹ thuật phân rã

> **Cấp độ:** 1 – Nền tảng · **Thời gian đọc:** khoảng 60 phút · **Cần đọc trước:** [Chương 1](../C1-tu-duy-phan-ra/00-tong-quan.md)
> [⬅️ Chương 1](../C1-tu-duy-phan-ra/00-tong-quan.md) · [⬆️ Module 2](../README.md) · [➡️ Module 3](../../M3-sdlc/README.md)

## Mục tiêu chương
Chương 1 dạy cách **nghĩ** khi phân rã. Chương này dạy cách **vẽ** kết quả. Sau chương này, bạn có thể:
1. Dùng mind map để khám phá, và biết khi nào phải chuyển sang sơ đồ chính thức.
2. Vẽ sơ đồ ngữ cảnh đúng quy tắc.
3. Vẽ FDD có mã số và bảng truy vết.
4. Đọc hierarchy/structure chart.
5. Phân biệt FDD với WBS, và xây WBS từ FDD.

## Nội dung chương
| # | File | Kỹ thuật | Nhãn |
|---|---|---|---|
| 1 | [01-mind-map.md](01-mind-map.md) | Mind Map | [Cốt lõi] |
| 2 | [02-context-diagram.md](02-context-diagram.md) | System Context Diagram | [Cốt lõi] |
| 3 | [03-fdd.md](03-fdd.md) | Functional Decomposition Diagram | [Cốt lõi] |
| 4 | [04-hierarchy-chart.md](04-hierarchy-chart.md) | Hierarchy Chart / Structure Chart | [Mở rộng] |
| 5 | [05-wbs.md](05-wbs.md) | Work Breakdown Structure | [Cốt lõi] |

## Các kỹ thuật liên quan với nhau thế nào
```mermaid
flowchart LR
    MM["Mind Map<br/>(khám phá)"] -->|"nhánh 'kết nối với'"| CD["Context Diagram<br/>(ranh giới)"]
    MM -->|"nhánh 'làm gì'"| FDD["FDD<br/>(chức năng)"]
    CD -->|"phân rã process 0"| DFD["DFD mức 0 (M5)"]
    FDD -->|"nút cấp 1 thành process"| DFD
    FDD -->|"thiết kế chương trình"| HC["Hierarchy Chart"]
    FDD -->|"thêm việc dự án"| WBS["WBS"]
```
**Cách đọc:** mind map là điểm xuất phát; context diagram và FDD là hai sơ đồ phân tích chính; chúng hội tụ ở DFD (M5); FDD còn dẫn tới hierarchy chart (thiết kế) và WBS (quản lý dự án).

## Bảng chọn kỹ thuật
| Câu hỏi | Kỹ thuật |
|---|---|
| Chưa rõ gì, cần động não | Mind Map |
| Hệ thống nói chuyện với ai, trao đổi gì? | Context Diagram |
| Hệ thống làm những gì? | FDD |
| Module chương trình gọi nhau thế nào? | Hierarchy / Structure Chart |
| Đội dự án phải làm những gì? | WBS |

## Tóm tắt chương
- **Mind map:** khám phá, quan hệ lỏng; luôn kết thúc bằng bước rà lại.
- **Context Diagram:** một process, mọi tác nhân ngoài, luồng dữ liệu danh từ, không kho dữ liệu.
- **FDD:** cây "gồm có", động từ + danh từ, mã số, không thời gian.
- **Hierarchy chart:** cây module "gọi", thuộc thiết kế.
- **WBS:** cây sản phẩm bàn giao của dự án; khác FDD ở chỗ chia **công việc**, không chia **chức năng**.

## Tài liệu tham khảo chính
- DeMarco (1978); Gane & Sarson (1979); Dennis, Wixom & Roth (2018) ch. 4–5; PMI (2019).
- Đầy đủ: [references.md](../../../references.md).
