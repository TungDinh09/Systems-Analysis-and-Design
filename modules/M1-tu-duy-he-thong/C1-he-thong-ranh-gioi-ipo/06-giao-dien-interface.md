# Giao diện (Interface)

> **M1 · Chương 1 · Khái niệm 6/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Ranh giới](05-ranh-gioi-boundary.md), [Thành phần](03-thanh-phan-component.md)
> [⬅️ Ranh giới](05-ranh-gioi-boundary.md) · [➡️ IPO](07-ipo.md)

## 1. Mục tiêu học tập
- Định nghĩa giao diện như điểm trao đổi trên ranh giới.
- Mô tả một giao diện bằng năm câu hỏi, đặc biệt là câu "khi lỗi thì sao".
- Phân biệt giao diện nói chung với giao diện người dùng (UI) và API.
- Liệt kê các giao diện của BankAssist.

## 2. Bối cảnh
Khi nhiều nhóm hoặc nhiều tổ chức cùng xây một hệ thống, mỗi bên chỉ nắm rõ phần của mình. Phần lớn lỗi tích hợp xảy ra ở **chỗ hai bên gặp nhau**: bên này gửi số tiền theo đơn vị đồng, bên kia hiểu là nghìn đồng; bên này chờ 3 giây, bên kia cần 5 giây. Giao diện là khái niệm giúp xác định và thỏa thuận rõ ràng những điểm gặp nhau đó.

## 3. Khái niệm cốt lõi
**Giao diện (Interface)** là **điểm trên ranh giới** nơi hệ thống trao đổi (dữ liệu, yêu cầu, tín hiệu) với môi trường, hoặc nơi các hệ thống con/thành phần trao đổi với nhau. Giao diện xác định **cái gì được trao đổi, theo chiều nào, theo quy ước nào**, và **che giấu** cách mỗi bên làm việc bên trong.

**Hình ảnh trực giác:** ổ cắm điện. Bạn không cần biết nhà máy điện hoạt động ra sao, chỉ cần phích cắm đúng chuẩn, đúng điện áp. Nhà máy có thể đổi từ than sang điện mặt trời mà bạn không phải thay ấm siêu tốc.

**Mô hình tư duy:** ranh giới là **bức tường**, giao diện là **cánh cửa** trên tường. Có tường mới xác định được cửa.

## 4. Nguyên lý hoạt động
**Nguyên lý hợp đồng:** giao diện là một **hợp đồng (contract)** giữa hai bên. Miễn cả hai giữ đúng hợp đồng, mỗi bên tự do thay đổi bên trong. Nhờ vậy:
- Hai bên **làm việc song song** sau khi thống nhất giao diện.
- Thay đổi bên trong một bên **không lan** sang bên kia.

**Năm câu hỏi cho mỗi giao diện (mỗi cánh cửa):**
1. **Ai** ở hai bên cửa?
2. **Cái gì** đi qua?
3. **Chiều nào:** vào, ra hay cả hai?
4. **Theo quy ước nào:** định dạng, giao thức, kênh?
5. **Khi cửa kẹt thì sao:** lỗi, hết thời gian chờ, bên kia không phản hồi?

Câu 5 là câu người mới hay quên nhất và cũng gây nhiều sự cố nhất.

```
Giao diện
 ├── Hai bên tham gia
 ├── Nội dung trao đổi     (dữ liệu / yêu cầu / sự kiện)
 ├── Chiều                 (vào / ra / hai chiều)
 ├── Quy ước               (UI, API, file, tin nhắn…)
 └── Xử lý khi lỗi         (thử lại, báo lỗi, chuyển hướng)
```
Chi tiết kỹ thuật như giao thức hay định dạng thuộc giai đoạn **thiết kế** ([Interface và API](../../M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md)). Ở giai đoạn phân tích, cần trả lời câu 1, 2, 3 và 5.

## 5. Phân loại
| Tiêu chí | Loại | Ví dụ BankAssist |
|---|---|---|
| Hai bên là ai | **Giao diện người – máy** (UI) | Khung chat |
| | **Giao diện máy – máy** | API tới Core Banking |
| Vị trí | **Giao diện ngoài** (cắt ranh giới hệ thống) | API tới cổng OTP |
| | **Giao diện trong** (giữa hệ thống con) | "2 Hiểu ngôn ngữ" → "4 Giao dịch" |
| Kiểu tương tác | **Đồng bộ** (chờ trả lời) | Truy vấn số dư |
| | **Bất đồng bộ** (gửi rồi đi tiếp) | Phát sự kiện ghi kiểm toán |
| Hình thức | Màn hình, API, file trao đổi, tin nhắn/sự kiện | — |

## 6. Minh họa: các giao diện của BankAssist
| Giao diện | Hai bên | Nội dung | Chiều | Loại | Khi lỗi |
|---|---|---|---|---|---|
| Chat | Khách hàng ↔ BankAssist | Câu hỏi, câu trả lời, mã OTP | Hai chiều | UI | Hiển thị thông báo, cho thử lại |
| Tài khoản | BankAssist ↔ Core Banking | Truy vấn số dư/lịch sử, lệnh chuyển tiền | Hai chiều | API | Không trả số dư cũ; báo "tạm thời không tra được" |
| Thẻ | BankAssist → Hệ thống quản lý thẻ | Lệnh khóa/mở thẻ | Ra (kèm kết quả trả về) | API | Khóa thẻ lỗi thì chuyển ngay cho nhân viên vì đây là việc khẩn |
| OTP | BankAssist → Cổng OTP/SMS | Yêu cầu gửi mã | Ra | API | Cho gửi lại sau 60 giây |
| Rủi ro | BankAssist ↔ Hệ thống chống gian lận | Thông tin giao dịch, điểm rủi ro | Hai chiều | API | Không có điểm thì coi là rủi ro cao, chuyển nhân viên |
| LLM | BankAssist ↔ Nhà cung cấp LLM | Prompt đã che dữ liệu, kết quả | Hai chiều | API | Câu trả lời mặc định hoặc chuyển nhân viên |
| Chuyển giao | BankAssist → Nền tảng tổng đài | Hội thoại và bản tóm tắt | Ra | API | Xếp hàng chờ, báo khách thời gian chờ |
| Quản trị tri thức | Biên tập viên ↔ BankAssist | Tài liệu, trạng thái lập chỉ mục | Hai chiều | UI | Báo lỗi định dạng, giữ bản cũ |

```mermaid
flowchart LR
    subgraph RG["Ranh giới BankAssist"]
        GD["4 Giao dịch"]
    end
    CB["Core Banking"]
    GD -->|"1. truy vấn số dư"| CB
    CB -->|"2. số dư khả dụng, hạn mức"| GD
    GD -->|"3. lệnh chuyển tiền"| CB
    CB -->|"4. kết quả: thành công hoặc mã lỗi"| GD
```
**Cách đọc:** sơ đồ phóng to **một** giao diện, giao diện Tài khoản. Mỗi mũi tên là một nội dung trao đổi; chiều mũi tên là chiều đi. Con số chỉ để gọi tên, **không đảm bảo thứ tự thời gian**. Muốn biểu diễn thứ tự chặt chẽ, dùng [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md).

## 7. Ứng dụng
- **Ngay sau khi vẽ ranh giới:** liệt kê mọi giao diện. Đây là danh sách việc cần thỏa thuận với các đội và đối tác khác.
- **Đánh giá rủi ro dự án:** đếm số giao diện với hệ thống ngoài; càng nhiều thì rủi ro tích hợp càng cao.
- **Chia việc cho nhiều nhóm:** thống nhất giao diện **trước**, sau đó mỗi nhóm làm song song.
- **Lập kế hoạch kiểm thử tích hợp:** mỗi giao diện cần kịch bản kiểm thử cho cả luồng thành công và luồng lỗi.

## 8. So sánh
| | Giao diện (interface) | Giao diện người dùng (UI) | API |
|---|---|---|---|
| Phạm vi | Khái niệm chung nhất | Một **loại** giao diện, cho con người | Một **loại** giao diện, cho phần mềm |
| Giai đoạn | Phân tích và thiết kế | Thiết kế (màn hình, luồng) | Thiết kế và hiện thực |
| Ví dụ | "BankAssist trao đổi số dư với Core Banking" | Khung chat trong app | Điểm cuối `GET /accounts/{id}/balance` |

**Mọi UI và API đều là interface, nhưng interface không chỉ là UI.**

| | Ranh giới | Giao diện |
|---|---|---|
| Hình ảnh | Bức tường | Cánh cửa trên tường |
| Trả lời câu hỏi | Cái gì ở trong, cái gì ở ngoài? | Trong và ngoài trao đổi gì, thế nào? |

## 9. Lỗi tư duy phổ biến
- **Hiểu "giao diện" chỉ là màn hình**, quên các giao diện máy – máy, vốn chiếm phần lớn trong BankAssist.
- **Vẽ ranh giới mà không liệt kê giao diện**, bỏ lỡ phần giá trị nhất của việc vẽ ranh giới.
- **Chỉ mô tả luồng thành công**, quên "khi cửa kẹt thì sao".
- **Để lộ chi tiết bên trong qua giao diện**, ví dụ bắt bên gọi phải biết cấu trúc bảng dữ liệu của mình. Khi đó hai bên không còn thay đổi độc lập được. Đây là dấu hiệu [phụ thuộc chặt (tight coupling)](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md).

## 10. Tóm tắt
- Giao diện = **điểm trao đổi trên ranh giới**, là một **hợp đồng** giữa hai bên.
- Năm câu hỏi: **ai, cái gì, chiều nào, quy ước nào, khi lỗi thì sao**.
- Có giao diện người – máy và máy – máy, ngoài và trong, đồng bộ và bất đồng bộ.
- UI và API là hai **loại** giao diện.

**Kỹ năng thực hành cần đạt:** lập bảng giao diện đầy đủ năm cột cho mọi điểm cắt qua ranh giới của một hệ thống.

## 11. Kiến thức liên quan
- Tiếp theo: [IPO](07-ipo.md) – những gì đi qua giao diện và được biến đổi bên trong.
- [Độ phụ thuộc (Coupling)](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md).
- [Interface và API](../../M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md).
- [Sequence Diagram](../../M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md).

---
[⬅️ Ranh giới](05-ranh-gioi-boundary.md) · [➡️ IPO](07-ipo.md)
