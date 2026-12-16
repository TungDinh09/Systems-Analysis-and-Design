# Chương 1 – Flowchart và DFD

> **Module 5 · Chương 1** · Mức độ: Trung bình · Thời lượng gợi ý: 75 phút · Cần đọc trước: [Module 2](../../M2-phan-ra-he-thong/README.md), [Module 4](../../M4-ky-nghe-yeu-cau/README.md)
> [⬅️ Module 5](../README.md) · [➡️ Tổng quan mô hình quy trình](01-tong-quan-mo-hinh-quy-trinh.md)

## Mục tiêu chương
- Hiểu mô hình quy trình là gì và chọn sơ đồ theo câu hỏi.
- Vẽ flowchart cho luồng điều khiển.
- Vẽ DFD nhiều mức, đúng quy tắc và cân bằng.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Tổng quan mô hình quy trình](01-tong-quan-mo-hinh-quy-trinh.md) | Cốt lõi | Mô hình quy trình nào trả lời câu hỏi nào? |
| 2 | [Flowchart](02-flowchart.md) | Cốt lõi | Các bước và nhánh theo thứ tự nào? |
| 3 | [DFD](03-dfd.md) | Cốt lõi | Dữ liệu đi đâu, biến đổi ở đâu, lưu ở đâu? |
| 4 | [Phân mức và cân bằng DFD](04-phan-muc-va-can-bang-dfd.md) | Cốt lõi | Chi tiết hóa DFD mà vẫn nhất quán thế nào? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    PM["Mô hình quy trình"] --> CF["Luồng điều khiển<br/>Flowchart"]
    PM --> DF["Luồng dữ liệu<br/>DFD"]
    CTX["Context Diagram (M2)"] -->|"phân rã"| L0["DFD mức 0"]
    DF --- L0
    L0 -->|"phân rã, cân bằng"| L1["DFD mức 1"]
    L1 -->|"tiến trình nguyên thủy<br/>đặc tả bằng"| DT["Bảng quyết định (C3)"]
```
**Cách đọc:** flowchart và DFD là hai góc nhìn khác nhau của mô hình quy trình; DFD đi từ sơ đồ ngữ cảnh xuống các mức, mỗi mức cân bằng với mức trên; tiến trình không phân rã nữa được đặc tả bằng logic quyết định.

## Tóm tắt chương
- Flowchart: điều khiển, quyết định, vòng lặp.
- DFD: dữ liệu, bốn thành phần, quy tắc không có điều khiển.
- Phân mức để quản lý độ phức tạp; cân bằng để giữ nhất quán.

## Kiến thức liên quan
- [Chương 2 – BPMN, Swimlane, Activity](../C2-bpmn-swimlane-activity/00-tong-quan.md).

## Tài liệu tham khảo chính
- DeMarco, T. (1978). *Structured Analysis and System Specification*. Yourdon Press.
- Gane, C., & Sarson, T. (1979). *Structured Systems Analysis: Tools and Techniques*. Prentice-Hall.
- Yourdon, E. (1989). *Modern Structured Analysis*. Prentice-Hall.
- ISO 5807:1985 – Documentation symbols and conventions for data, program and system flowcharts.

---
[⬅️ Module 5](../README.md) · [➡️ Tổng quan mô hình quy trình](01-tong-quan-mo-hinh-quy-trinh.md)
