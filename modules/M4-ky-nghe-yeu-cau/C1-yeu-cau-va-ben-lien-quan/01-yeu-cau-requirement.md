# Yêu cầu (Requirement)

> **M4 · Chương 1 · Khái niệm 1/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân tích yêu cầu](../../M3-sdlc/C1-cac-giai-doan-sdlc/03-phan-tich-yeu-cau.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md)

## 1. Mục tiêu học tập
- Định nghĩa yêu cầu và kỹ nghệ yêu cầu.
- Nêu các tầng yêu cầu và các đặc tính của một yêu cầu tốt.
- Phân biệt yêu cầu với giải pháp, mong muốn, giả định.

## 2. Bối cảnh
Mọi hoạt động sau phân tích – thiết kế, xây dựng, kiểm thử, nghiệm thu – đều đo bằng yêu cầu. Yêu cầu sai hoặc mơ hồ thì mọi thứ phía sau đều lệch. **Kỹ nghệ yêu cầu (Requirements Engineering, RE)** ra đời như một ngành con để làm việc với yêu cầu một cách có hệ thống.

## 3. Khái niệm cốt lõi
**Yêu cầu (Requirement)** – theo IEEE/ISO 29148 – là một phát biểu **diễn đạt một nhu cầu và các ràng buộc, điều kiện đi kèm**. Nói đơn giản: một **điều kiện hoặc năng lực** mà hệ thống phải có để giải quyết vấn đề hoặc đạt mục tiêu của bên liên quan.

**Kỹ nghệ yêu cầu** gồm các hoạt động: **thu thập (elicitation) → phân tích (analysis) → đặc tả (specification) → xác nhận (validation) → quản lý (management)**.

Một yêu cầu thường gồm: **mã định danh** (FR-09), **phát biểu**, **nguồn** (ai yêu cầu), **lý do**, **độ ưu tiên**, **tiêu chí chấp nhận**.

## 4. Nguyên lý hoạt động
**Các tầng yêu cầu** (theo BABOK và Wiegers & Beatty), từ "vì sao" đến "cái gì":
```mermaid
flowchart TB
    BR["Yêu cầu nghiệp vụ<br/>Business requirement<br/>VÌ SAO tổ chức cần"] --> SR["Yêu cầu bên liên quan / người dùng<br/>Stakeholder / User requirement<br/>AI cần làm được GÌ"]
    SR --> FR["Yêu cầu chức năng<br/>Functional requirement<br/>HỆ THỐNG phải làm gì"]
    SR --> NFR["Yêu cầu phi chức năng<br/>Non-functional requirement<br/>TỐT đến mức nào"]
    CON["Ràng buộc, giả định"] -.->|"giới hạn"| FR
    CON -.->|"giới hạn"| NFR
```
**Cách đọc:** mỗi tầng dưới phải **truy vết lên** tầng trên; một yêu cầu chức năng không phục vụ yêu cầu nào ở trên là dấu hiệu thừa. Ràng buộc và giả định giới hạn không gian giải pháp.

**Đặc tính của yêu cầu tốt** (ISO 29148): cần thiết, phù hợp mức, rõ ràng không mơ hồ, đầy đủ, đơn nhất (một ý), khả thi, **kiểm chứng được**, đúng, nhất quán, truy vết được.

## 5. Phân loại
| Loại | Ví dụ BankAssist | Chi tiết |
|---|---|---|
| Nghiệp vụ | BR-01 giảm 40% cuộc gọi lặp lại | [02](02-yeu-cau-nghiep-vu.md) |
| Bên liên quan | Khách muốn khóa thẻ ngay khi mất | [03](03-yeu-cau-ben-lien-quan.md) |
| Chức năng | FR-10 khóa/mở thẻ | [04](04-yeu-cau-chuc-nang.md) |
| Phi chức năng | NFR-01 phản hồi ≤ 3 giây | [05](05-yeu-cau-phi-chuc-nang.md) |
| Ràng buộc / Giả định | CON-03, ASM-01 | [06](06-rang-buoc-gia-dinh.md) |
| Chuyển đổi (transition) [Mở rộng] | Đào tạo CSKH trước go-live | BABOK có loại này cho các nhu cầu tạm thời |

## 6. Minh họa: yêu cầu, giải pháp, mong muốn
| Phát biểu | Là gì? | Vì sao |
|---|---|---|
| "Khách phải tự khóa thẻ được mà không cần gọi tổng đài" | Yêu cầu bên liên quan | Nêu nhu cầu, chưa chọn cách |
| "Dùng GPT để làm chatbot" | Giải pháp (hoặc ràng buộc nếu bắt buộc) | Đã chọn công nghệ |
| "Chatbot thật thông minh" | Mong muốn mơ hồ | Không kiểm chứng được |
| "Khách đã đăng nhập ứng dụng trước khi chat" | Giả định | Điều tin là đúng, chưa kiểm chứng → ghi thành ASM-01 |

## 7. Ứng dụng
- Yêu cầu là **hợp đồng** giữa bên nghiệp vụ và đội phát triển.
- Là cơ sở cho **ước lượng**, **thiết kế**, **kiểm thử**, **nghiệm thu**.
- Mã định danh cho phép **truy vết** ([RTM](../C3-dac-ta-yeu-cau/04-rtm.md)).

## 8. So sánh
| | Yêu cầu | Đặc tả thiết kế |
|---|---|---|
| Trả lời | Cái gì, tốt đến đâu | Làm thế nào |
| Thuộc | Không gian vấn đề | Không gian giải pháp |
| Ví dụ | "Phải xác thực OTP trước khi chuyển tiền" | "Transaction Service gọi OTP Gateway qua REST" |

## 9. Lỗi tư duy phổ biến
- **Ghi giải pháp thay cho yêu cầu** – khóa chặt thiết kế quá sớm.
- **Một câu chứa nhiều yêu cầu** ("tra số dư và lịch sử giao dịch và xuất PDF").
- **Yêu cầu không kiểm chứng được** ("dễ dùng", "nhanh").
- **Chỉ ghi yêu cầu chức năng.**

## 10. Tóm tắt
- Yêu cầu là điều kiện/năng lực hệ thống phải có; kỹ nghệ yêu cầu gồm thu thập, phân tích, đặc tả, xác nhận, quản lý.
- Các tầng: nghiệp vụ → bên liên quan → chức năng / phi chức năng, kèm ràng buộc, giả định; tầng dưới truy vết lên tầng trên.
- Yêu cầu tốt: rõ, đơn nhất, khả thi, kiểm chứng được, truy vết được.

**Kỹ năng thực hành cần đạt:** phân loại một phát biểu là yêu cầu (tầng nào), giải pháp, mong muốn hay giả định.

## 11. Kiến thức liên quan
- Tiếp theo: [Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md).
- [Từ mơ hồ đến kiểm thử được](../C2-thu-thap-va-quan-ly-yeu-cau/10-tu-mo-ho-den-kiem-thu-duoc.md).
- Nguồn: ISO/IEC/IEEE 29148:2018; IIBA (2015). *BABOK Guide v3*; Wiegers, K. & Beatty, J. (2013). *Software Requirements* (3rd ed.).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Yêu cầu nghiệp vụ](02-yeu-cau-nghiep-vu.md)
