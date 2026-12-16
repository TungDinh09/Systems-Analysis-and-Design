# Chương 3 – Logic quyết định

> **Module 5 · Chương 3** · Mức độ: Trung bình · Thời lượng gợi ý: 40 phút · Cần đọc trước: [Chương 1](../C1-flowchart-va-dfd/00-tong-quan.md), [Chương 2](../C2-bpmn-swimlane-activity/00-tong-quan.md)
> [⬅️ Từ tổng quát đến chi tiết](../C2-bpmn-swimlane-activity/04-tu-tong-quat-den-chi-tiet.md) · [➡️ Decision tree](01-decision-tree.md)

## Mục tiêu chương
- Đặc tả quy tắc nghiệp vụ có nhiều điều kiện một cách chính xác.
- Dùng cây quyết định để trình bày và bảng quyết định để kiểm tra đầy đủ.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Decision tree](01-decision-tree.md) | Cốt lõi | Điều kiện được xét theo thứ tự nào, dẫn tới hành động gì? |
| 2 | [Decision table](02-decision-table.md) | Cốt lõi | Đã xét đủ mọi tổ hợp điều kiện chưa? |

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    R["Quy tắc nghiệp vụ<br/>RULE-01…05"] --> T["Cây quyết định<br/>trình bày"]
    R --> B["Bảng quyết định<br/>kiểm tra đầy đủ"]
    T <-->|"chuyển đổi qua lại"| B
    B --> TC["Ca kiểm thử"]
    B --> P["Đặc tả tiến trình<br/>nguyên thủy (5.2)"]
```
**Cách đọc:** cùng một quy tắc có thể biểu diễn bằng cây hoặc bảng; bảng là nguồn chính để sinh ca kiểm thử và đặc tả tiến trình nguyên thủy trong DFD.

## Tóm tắt chương
- Cây: thể hiện thứ tự, dễ đọc.
- Bảng: tính tổ hợp tối đa, rút gọn, kiểm tra đầy đủ và mâu thuẫn.
- Cả hai sinh ca kiểm thử; DMN cho phép thực thi bảng quyết định.

## Kiến thức liên quan
- [Module 6 – Mô hình hóa dữ liệu](../../M6-mo-hinh-du-lieu/README.md).

## Tài liệu tham khảo chính
- Gane, C., & Sarson, T. (1979). *Structured Systems Analysis*, ch. 5.
- Kendall, K. E., & Kendall, J. E. (2019). *Systems Analysis and Design* (10th ed.), ch. 9.
- OMG (2021). *Decision Model and Notation (DMN) 1.3*.

---
[⬅️ Từ tổng quát đến chi tiết](../C2-bpmn-swimlane-activity/04-tu-tong-quat-den-chi-tiet.md) · [➡️ Decision tree](01-decision-tree.md)
