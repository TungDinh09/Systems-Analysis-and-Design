# Tổng quan UML (Unified Modeling Language Overview)

> **M7 · Chương 1 · Khái niệm 1/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [SA&D trong kỹ nghệ phần mềm](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/03-sad-trong-ky-nghe-phan-mem.md), [Cấu trúc tĩnh và hành vi động](../../M1-tu-duy-he-thong/C2-hanh-vi-he-thong/04-cau-truc-tinh-hanh-vi-dong.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Class Diagram](02-class-diagram.md)

## 1. Mục tiêu học tập
- Nêu UML là gì, ra đời thế nào, ai duy trì.
- Phân loại 14 loại sơ đồ UML 2.5.1 theo nhóm cấu trúc và hành vi.
- Biết ba cách dùng UML: phác thảo, bản thiết kế, ngôn ngữ lập trình.

## 2. Bối cảnh
Đầu thập niên 1990 có hàng chục phương pháp hướng đối tượng, mỗi phương pháp một ký pháp ("cuộc chiến phương pháp"). Grady Booch, James Rumbaugh (OMT) và Ivar Jacobson (OOSE) – "ba người bạn" (three amigos) – hợp nhất ký pháp tại Rational Software (1994–1996). **OMG** chấp nhận UML 1.1 năm 1997. UML 2.0 (2005) mở rộng mạnh; phiên bản hiện hành là **UML 2.5.1 (2017)**, đồng thời là chuẩn quốc tế ISO/IEC 19505.

## 3. Khái niệm cốt lõi
**UML** là **ngôn ngữ mô hình hóa trực quan, đa dụng, được chuẩn hóa** dùng để đặc tả, trực quan hóa, xây dựng và lập tài liệu cho các thành phần của hệ thống phần mềm (và rộng hơn).

UML là **ngôn ngữ (ký pháp + ngữ nghĩa)**, **không phải** phương pháp luận – nó không nói khi nào vẽ sơ đồ nào (xem [SDLC – phương pháp luận – kỹ thuật](../../M3-sdlc/C2-mo-hinh-phat-trien/07-sdlc-phuong-phap-luan-ky-thuat.md)).

## 4. Nguyên lý hoạt động
- **Mô hình ≠ sơ đồ:** mô hình là tập phần tử và quan hệ; sơ đồ là **một góc nhìn** lên mô hình. Một lớp có thể xuất hiện trên nhiều sơ đồ.
- **Phần tử chung:** classifier (lớp, giao diện, thành phần, tác nhân…), quan hệ (association, generalization, dependency, realization), **stereotype** «…» để mở rộng nghĩa, **ghi chú (note)**, **ràng buộc** {…}.
- **Cơ chế mở rộng:** stereotype, tagged value, profile ([Profile Diagram](08-profile-diagram.md)).

## 5. Phân loại: 14 loại sơ đồ UML 2.5.1
```mermaid
flowchart TB
    D["Sơ đồ UML"] --> S["Sơ đồ cấu trúc<br/>(Structure)"]
    D --> B["Sơ đồ hành vi<br/>(Behavior)"]
    S --> S1["Class"]
    S --> S2["Object"]
    S --> S3["Component"]
    S --> S4["Package"]
    S --> S5["Deployment"]
    S --> S6["Composite Structure"]
    S --> S7["Profile"]
    B --> B1["Use Case"]
    B --> B2["Activity"]
    B --> B3["State Machine"]
    B --> I["Sơ đồ tương tác<br/>(Interaction)"]
    I --> I1["Sequence"]
    I --> I2["Communication"]
    I --> I3["Interaction Overview"]
    I --> I4["Timing"]
```
**Cách đọc:** UML chia sơ đồ thành **cấu trúc** (7 loại – những gì tồn tại) và **hành vi** (7 loại – những gì xảy ra); bốn sơ đồ **tương tác** là một nhóm con nằm **bên trong** nhóm hành vi. Giáo trình tách nhóm tương tác thành [chương 3](../C3-so-do-tuong-tac/00-tong-quan.md) riêng chỉ để dễ học.

**Mức độ dùng trong thực tế** (khảo sát Petre, 2013 và kinh nghiệm phổ biến): Class, Sequence, Activity, State Machine, Use Case, Component, Deployment dùng nhiều; Object, Package dùng vừa; Composite Structure, Profile, Communication, Interaction Overview, Timing dùng ít, cho tình huống đặc thù. Các khái niệm ít dùng được gắn nhãn **[Mở rộng]**.

## 6. Minh họa: BankAssist trong các sơ đồ UML
| Câu hỏi về BankAssist | Sơ đồ |
|---|---|
| Ai dùng hệ thống để làm gì? | Use Case (UC-01…11) |
| Có những lớp miền nào? | Class (`Conversation`, `TransactionRequest`…) |
| Chuyển tiền diễn ra giữa các thành phần thế nào? | Sequence |
| `TransactionRequest` đi qua những trạng thái nào? | State Machine |
| Phần mềm chạy trên máy chủ, vùng mạng nào? | Deployment |
| Assistant Backend gồm module nào, phụ thuộc ra sao? | Component, Package |

## 7. Ứng dụng: ba cách dùng UML (Fowler)
| Cách | Mô tả | Phổ biến |
|---|---|---|
| **Phác thảo (sketch)** | Vẽ nhanh để trao đổi, không đầy đủ | Rất phổ biến |
| **Bản thiết kế (blueprint)** | Đầy đủ, chi tiết để giao lập trình | Dự án lớn, quy định chặt |
| **Ngôn ngữ lập trình (Model-Driven Architecture)** | Sinh mã từ mô hình | Ngách |

## 8. So sánh
| | UML | C4 | BPMN | ERD |
|---|---|---|---|---|
| Phạm vi | Phần mềm hướng đối tượng, rộng | Kiến trúc phần mềm | Quy trình nghiệp vụ | Dữ liệu |
| Chuẩn hóa | OMG/ISO | Không (cộng đồng) | OMG/ISO | Nhiều biến thể |
| Độ phức tạp | Cao | Thấp | Trung bình | Thấp |

## 9. Lỗi tư duy phổ biến
- **UML là phương pháp luận.**
- **Phải vẽ đủ 14 sơ đồ.** Chỉ vẽ sơ đồ trả lời câu hỏi đang có.
- **Đúng ký pháp quan trọng hơn truyền đạt.** Với phác thảo, truyền đạt là chính – nhưng với bản thiết kế, ký pháp sai gây hiểu sai.
- **UML đã lỗi thời trong Agile.** UML phác thảo vẫn phổ biến; chỉ cách dùng "bản thiết kế đầy đủ" giảm.

## 10. Tóm tắt
- UML: ngôn ngữ mô hình hóa chuẩn OMG/ISO, hiện hành 2.5.1.
- 14 sơ đồ: 7 cấu trúc, 7 hành vi (trong đó 4 tương tác).
- Mô hình ≠ sơ đồ; dùng UML như phác thảo, bản thiết kế, hoặc ngôn ngữ lập trình.

**Kỹ năng thực hành cần đạt:** chọn sơ đồ UML phù hợp với một câu hỏi phân tích/thiết kế cụ thể.

## 11. Kiến thức liên quan
- Tiếp theo: [Class Diagram](02-class-diagram.md).
- [Chọn sơ đồ theo góc nhìn (M9)](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md), [C4 và UML](../../M8-kien-truc/C3-c4-va-trien-khai/05-c4-va-uml.md).
- Nguồn: OMG (2017). *Unified Modeling Language Specification 2.5.1*; Booch, G., Rumbaugh, J. & Jacobson, I. (2005). *The Unified Modeling Language User Guide* (2nd ed.); Fowler, M. (2003). *UML Distilled* (3rd ed.); Petre, M. (2013). UML in practice. *ICSE 2013*.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Class Diagram](02-class-diagram.md)
