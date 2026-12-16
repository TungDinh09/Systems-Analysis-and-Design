# Phát triển linh hoạt (Agile Development)

> **M3 · Chương 2 · Khái niệm 5/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Iterative](02-iterative.md), [Incremental](03-incremental.md)
> [⬅️ Spiral](04-spiral.md) · [➡️ Prototyping](06-prototyping.md)

## 1. Mục tiêu học tập
- Nêu bốn giá trị của Tuyên ngôn Agile.
- Mô tả Scrum: vai trò, sự kiện, sản phẩm.
- Hiểu vị trí của phân tích và tài liệu trong Agile.

## 2. Bối cảnh
Thập niên 1990, nhiều người thấy các phương pháp nặng tài liệu không theo kịp thay đổi nghiệp vụ. Các phương pháp nhẹ ra đời: Scrum, Extreme Programming (XP), DSDM, Crystal… Năm 2001, 17 người đại diện các phương pháp này viết **Tuyên ngôn Agile (Agile Manifesto)**.

## 3. Khái niệm cốt lõi
**Agile** là một **tập giá trị và nguyên tắc** (không phải một quy trình cụ thể) cho phát triển phần mềm **lặp và tăng dần**, nhấn mạnh hợp tác với khách hàng, phần mềm chạy được thường xuyên, và thích ứng với thay đổi.

**Bốn giá trị** (Agile Manifesto, 2001) – *coi trọng vế trái hơn vế phải, dù vế phải vẫn có giá trị*:
1. **Cá nhân và tương tác** hơn quy trình và công cụ.
2. **Phần mềm chạy được** hơn tài liệu đầy đủ.
3. **Hợp tác với khách hàng** hơn đàm phán hợp đồng.
4. **Thích ứng với thay đổi** hơn bám theo kế hoạch.

Kèm theo là **12 nguyên tắc**, ví dụ: bàn giao phần mềm chạy được thường xuyên (vài tuần), chào đón thay đổi yêu cầu kể cả khi muộn, người nghiệp vụ và nhà phát triển làm việc cùng nhau hằng ngày, đơn giản là thiết yếu.

## 4. Nguyên lý hoạt động: Scrum
**Scrum** (Schwaber & Sutherland, *The Scrum Guide*, 2020) là khung Agile phổ biến nhất.
```mermaid
flowchart LR
    PB["Product Backlog<br/>danh sách ưu tiên"] --> SP["Sprint Planning"]
    SP --> SB["Sprint Backlog"]
    SB --> S["Sprint 1–4 tuần<br/>Daily Scrum mỗi ngày"]
    S --> INC["Increment<br/>đạt Definition of Done"]
    INC --> RV["Sprint Review<br/>với bên liên quan"]
    RV --> RT["Sprint Retrospective<br/>cải tiến cách làm"]
    RV -.->|"phản hồi, cập nhật"| PB
```
**Cách đọc:** mỗi Sprint lấy phần ưu tiên cao nhất từ Product Backlog, xây thành Increment dùng được, trình bày ở Review; phản hồi quay về Backlog.

| Thành phần | Nội dung |
|---|---|
| **Vai trò** | Product Owner (quyết định ưu tiên, giá trị), Scrum Master (giúp đội áp dụng Scrum), Developers (đội liên chức năng xây sản phẩm) |
| **Sự kiện** | Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective |
| **Sản phẩm (artifact)** | Product Backlog, Sprint Backlog, Increment |

**Product Backlog** thường gồm **user story** có **tiêu chí chấp nhận** ([M4 – Đặc tả](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/02-user-story.md)).

## 5. Phân loại phương pháp Agile
| Phương pháp | Trọng tâm |
|---|---|
| **Scrum** | Khung quản lý theo Sprint |
| **Kanban** | Luồng công việc liên tục, giới hạn việc đang làm (WIP limit) |
| **Extreme Programming (XP)** | Thực hành kỹ thuật: lập trình cặp, TDD, tích hợp liên tục |
| **Khung mở rộng [Mở rộng]** | SAFe, LeSS – Agile cho nhiều đội |

## 6. Minh họa: phân tích trong Agile với BankAssist
Phân tích **không biến mất**; nó được **phân bổ** theo thời gian:
- **Đầu dự án:** tầm nhìn, Context Diagram, NFR quan trọng (NFR-03 an toàn dữ liệu không thể "để sprint sau"), kiến trúc nền (ADR-01…04), story map.
- **Trước mỗi Sprint (backlog refinement):** chi tiết hóa các story sắp làm, viết tiêu chí chấp nhận, vẽ sơ đồ khi cần (ví dụ decision table RULE-02 trước khi làm chuyển tiền).
- **Trong Sprint:** làm rõ khi đội hỏi.

Ví dụ một story:
> *Là khách hàng, tôi muốn khóa thẻ ngay qua trò chuyện để tránh bị dùng trái phép khi mất thẻ.*
> Tiêu chí: Khóa xong trong 1 lượt xác nhận, không cần OTP (RULE-05); ghi AuditLog; nếu hệ thống thẻ lỗi → chuyển nhân viên.

## 7. Ứng dụng
- Yêu cầu **thay đổi nhanh**, khách hàng tham gia được thường xuyên.
- Đội nhỏ, liên chức năng, cùng chỗ hoặc phối hợp tốt.
- Sản phẩm số cần ra thị trường sớm.

Hạn chế cần lưu ý: hệ thống an toàn cao, yêu cầu tuân thủ chặt, đội phân tán lớn – cần bổ sung tài liệu và kiểm soát (ví dụ ngân hàng thường dùng Agile **kết hợp** cổng kiểm soát rủi ro).

## 8. So sánh
| | Waterfall | Agile (Scrum) |
|---|---|---|
| Kế hoạch | Toàn bộ từ đầu | Chi tiết cho Sprint tới, thô cho phần sau |
| Yêu cầu | Đặc tả đầy đủ, đóng băng | Backlog tiến hóa |
| Khách hàng | Đầu và cuối | Mỗi Sprint |
| Tài liệu | Phương tiện bàn giao chính | "Vừa đủ" |
| Đo tiến độ | Hoàn thành giai đoạn | Phần mềm chạy được |

## 9. Lỗi tư duy phổ biến
- **Agile = không tài liệu, không phân tích.** Tuyên ngôn nói "hơn", không nói "thay vì".
- **Agile = không kế hoạch.**
- **Áp dụng nghi thức Scrum mà không thay đổi tư duy** ("cargo cult Agile").
- **Bỏ NFR và kiến trúc** vì chỉ làm từng story – dẫn tới hệ thống không an toàn, khó mở rộng.

## 10. Tóm tắt
- Agile là **tập giá trị** (4 giá trị, 12 nguyên tắc) cho phát triển lặp và tăng dần, hợp tác, thích ứng.
- Scrum: 3 vai trò, 5 sự kiện, 3 sản phẩm; phản hồi sau mỗi Sprint.
- Phân tích trong Agile được **phân bổ liên tục**, không bị bỏ; NFR và kiến trúc nền vẫn cần làm sớm.

**Kỹ năng thực hành cần đạt:** chuyển một yêu cầu chức năng thành user story có tiêu chí chấp nhận và chỉ ra phần phân tích nào phải làm trước Sprint.

## 11. Kiến thức liên quan
- Tiếp theo: [Prototyping](06-prototyping.md).
- [User story](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/02-user-story.md), [Tiêu chí chấp nhận](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md).
- Nguồn: Beck, K. et al. (2001). *Manifesto for Agile Software Development* (agilemanifesto.org); Schwaber, K. & Sutherland, J. (2020). *The Scrum Guide*; Cohn, M. (2004). *User Stories Applied*.

---
[⬅️ Spiral](04-spiral.md) · [➡️ Prototyping](06-prototyping.md)
