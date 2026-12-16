# Chương 2 – Sơ đồ hành vi

> **Module 7 · Chương 2** · Mức độ: Trung bình · Thời lượng gợi ý: 60 phút · Cần đọc trước: [Chương 1 – Tổng quan UML và sơ đồ cấu trúc](../C1-tong-quan-va-so-do-cau-truc/00-tong-quan.md)
> [⬅️ Profile Diagram](../C1-tong-quan-va-so-do-cau-truc/08-profile-diagram.md) · [➡️ Use Case Diagram](01-use-case-diagram.md)

## Mục tiêu chương
- Đọc và vẽ ba sơ đồ hành vi không thuộc nhóm tương tác: Use Case, Activity, State Machine.
- Biết sơ đồ nào trả lời câu hỏi hành vi nào.

## Nội dung chương
| # | Khái niệm | Nhãn | Câu hỏi trả lời |
|---|---|---|---|
| 1 | [Use Case Diagram](01-use-case-diagram.md) | Cốt lõi | Ai dùng hệ thống để đạt mục tiêu gì? |
| 2 | [Activity Diagram](02-activity-diagram.md) | Cốt lõi | Việc gì được làm theo thứ tự nào? |
| 3 | [State Machine Diagram](03-state-machine-diagram.md) | Cốt lõi | Một đối tượng đi qua những trạng thái nào? |

Bốn sơ đồ **tương tác** (Sequence, Communication, Interaction Overview, Timing) cũng thuộc nhóm hành vi, được trình bày riêng ở [chương 3](../C3-so-do-tuong-tac/00-tong-quan.md).

## Quan hệ giữa các khái niệm
```mermaid
flowchart LR
    UC["Use Case<br/>mục tiêu"] -->|"luồng chi tiết"| AD["Activity<br/>việc làm"]
    UC -->|"tương tác chi tiết"| SQ["Sequence (C3)"]
    AD -->|"thay đổi trạng thái của"| SM["State Machine<br/>vòng đời đối tượng"]
```
**Cách đọc:** use case nêu mục tiêu; Activity chi tiết luồng việc; Sequence chi tiết thông điệp giữa đối tượng; State Machine mô tả trạng thái mà các việc đó làm thay đổi.

## Tóm tắt chương
- Use Case Diagram là bản đồ phạm vi; chi tiết nằm trong đặc tả.
- Activity: luồng việc, song song, ngắt, luồng đối tượng.
- State Machine: trạng thái, sự kiện, điều kiện, hành động; chặn thao tác không hợp lệ.

## Kiến thức liên quan
- [Chương 3 – Sơ đồ tương tác](../C3-so-do-tuong-tac/00-tong-quan.md).

## Tài liệu tham khảo chính
- OMG (2017). *UML 2.5.1*, ch. 14–16, 18.
- Harel, D. (1987). Statecharts: A visual formalism for complex systems.
- Cockburn, A. (2001). *Writing Effective Use Cases*.

---
[⬅️ Profile Diagram](../C1-tong-quan-va-so-do-cau-truc/08-profile-diagram.md) · [➡️ Use Case Diagram](01-use-case-diagram.md)
