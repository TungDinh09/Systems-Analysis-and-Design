# Ranh giới (Boundary)

[⬅️ Môi trường](04-moi-truong-environment.md) | **5/7** | [Tiếp: Giao diện ➡️](06-giao-dien-interface.md)

**Nhãn:** [Nền tảng] | **Cần biết trước:** [Hệ thống](01-he-thong-system.md), [Môi trường](04-moi-truong-environment.md)

## 1. Định nghĩa
**Ranh giới (Boundary)** là đường phân định cái gì **thuộc** hệ thống và cái gì **không thuộc** (tức là thuộc môi trường). Ranh giới xác định **phạm vi (scope)**: những gì ta **chịu trách nhiệm xây dựng, kiểm soát và thay đổi**.

## 2. Mục đích
Trong thực tế, đây là một trong những khái niệm **quan trọng nhất** của SA&D:
- Nó trả lời câu hỏi "**chúng ta làm gì và không làm gì**". Phạm vi phình to (scope creep) là một trong những nguyên nhân hàng đầu khiến dự án trễ hạn và vượt ngân sách.
- Nó cho biết **cái gì ta thiết kế được** (bên trong) và **cái gì ta chỉ có thể thỏa thuận** (bên ngoài).
- Nó làm lộ ra **các giao diện**: mỗi chỗ có trao đổi cắt qua ranh giới là một [giao diện](06-giao-dien-interface.md) cần đặc tả.

## 3. Trực giác
Hãy nghĩ tới **một tế bào**. Màng tế bào là ranh giới. Tế bào **không kiểm soát** được dịch xung quanh, nhưng **kiểm soát** được những gì đi qua màng của nó. Bên trong màng là việc của tế bào, bên ngoài là thế giới.

## 4. Mô hình tư duy
Khi đặt một thứ vào trong hay ngoài ranh giới, hãy dùng **ba câu hỏi kiểm tra**:

| Câu hỏi | Nếu "Có" thì thường… |
|---|---|
| 1. Ta có **xây dựng hoặc thay đổi** nó trong dự án này không? | Bên trong |
| 2. Ta có **toàn quyền kiểm soát** hành vi của nó không? | Bên trong |
| 3. Ta **chỉ trao đổi** với nó qua một hợp đồng, quy ước hay API mà không quyết định được bên trong nó? | Bên ngoài, là môi trường |

Điều quan trọng nhất cần nhớ: ranh giới **là một quyết định của người phân tích** (cùng các bên liên quan), **không phải sự thật tự nhiên có sẵn**. Cùng một ngân hàng, dự án A có thể đặt Core Banking ở ngoài, còn dự án nâng cấp Core Banking lại đặt nó ở trong.

## 5. Cấu trúc
```
            Môi trường
   ┌──────── Ranh giới ────────┐
   │                            │
   │   Hệ thống                 │
   │   (ta xây, ta kiểm soát)   │
   │                            │
   └────────────────────────────┘
   Mỗi trao đổi cắt qua đường này = một giao diện
```
Ranh giới thường được ghi lại trong **tài liệu phạm vi (scope statement)** gồm ba danh sách:
- **Trong phạm vi (In scope)**
- **Ngoài phạm vi (Out of scope)**, tức những thứ ta **chủ động không làm**
- **Tác nhân ngoài** sẽ tương tác

## 6. Ví dụ thực tế: ranh giới BankAssist
Áp dụng ba câu hỏi kiểm tra:

| Thứ cần xét | Câu 1 (xây/đổi?) | Câu 2 (kiểm soát?) | Kết luận |
|---|---|---|---|
| Bộ hiểu ý định | Có | Có | **Trong** |
| Kho tài liệu chính sách đã lập chỉ mục | Có (ta xây chỉ mục) | Có | **Trong** |
| Mô hình ngôn ngữ lớn (LLM) của nhà cung cấp | Không | Không (chỉ gọi API) | **Ngoài.** Ta chỉ kiểm soát **cách gọi** (prompt, tham số), nên phần đó nằm trong |
| Core Banking | Không | Không | **Ngoài**, là nguồn sự thật về số dư |
| Cổng OTP/SMS | Không | Không | **Ngoài** |
| Khách hàng | Không | Không | **Ngoài**, là tác nhân |
| Quy tắc "chuyển trên 50 triệu phải xác thực thêm" | Có (ta hiện thực nó) | Có | **Trong.** Lưu ý: ngân hàng **ban hành** quy tắc, còn BankAssist **thực thi** nó |
| Mở tài khoản, cho vay | — | — | **Ngoài phạm vi**: ta chủ động không làm trong dự án này |

Chú ý sự khác nhau giữa **"ngoài ranh giới"** (Core Banking: có tồn tại, ta trao đổi với nó) và **"ngoài phạm vi"** (cho vay: ta không làm, cũng không trao đổi).

## 7. Sơ đồ
```mermaid
flowchart LR
    KH["Khách hàng (Customer)"]
    NV["Nhân viên CSKH (Support Agent)"]
    subgraph RG["Ranh giới hệ thống: BankAssist"]
        direction TB
        HT["Quản lý hội thoại"]
        NN["Hiểu ngôn ngữ"]
        GD["Giao dịch"]
        CG["Chuyển giao"]
    end
    CB["Core Banking"]
    OTP["Cổng OTP/SMS"]
    LLM["Nhà cung cấp LLM"]
    CC["Nền tảng tổng đài"]

    KH <-->|"giao diện chat"| HT
    NN <-->|"API LLM"| LLM
    GD <-->|"API tài khoản"| CB
    GD -->|"yêu cầu gửi OTP"| OTP
    CG -->|"chuyển hội thoại"| CC
    CC <--> NV
```
**Cách đọc:**
- Khung có nhãn "Ranh giới hệ thống" là **boundary**. Mọi thứ trong khung là **hệ thống**, mọi thứ ngoài khung là **môi trường**.
- Mỗi mũi tên **cắt qua khung** là một **giao diện** (xem file tiếp theo).
- Liên kết giữa các hệ thống con bên trong không được vẽ, để sơ đồ đỡ rối.
- Ở M2-S2 bạn sẽ học **Sơ đồ ngữ cảnh (Context Diagram)**. Sơ đồ đó gom toàn bộ phần bên trong thành **một khối duy nhất**. Sơ đồ ở trên là bước chuẩn bị cho nó.

## 8. So sánh
| | Ranh giới | Môi trường | Phạm vi (scope) |
|---|---|---|---|
| Là gì? | Đường phân chia | Vùng bên ngoài đường đó | Nội dung bên trong đường đó, kèm danh sách "không làm" |
| Ta kiểm soát? | Ta **quyết định** vị trí của nó | Không | Có, đó là cam kết của dự án |
| Câu hỏi nó trả lời | "Ta chịu trách nhiệm đến đâu?" | "Ai/cái gì tác động đến ta?" | "Dự án giao những gì?" |
| Sản phẩm SA&D | Context Diagram | Danh sách tác nhân, bên liên quan | Tài liệu phạm vi |

Một cặp dễ nhầm khác là **ranh giới logic và ranh giới vật lý**. Ranh giới logic là chuyện **trách nhiệm**. Ranh giới vật lý là chuyện **máy chủ, mạng**. Hai thứ này thường **không trùng nhau**. Ở giai đoạn phân tích, ta luôn nói về ranh giới logic.

## 9. Ứng dụng
- **Ngay đầu dự án**, trước khi viết yêu cầu chi tiết: vẽ ranh giới và để các bên liên quan **ký xác nhận phạm vi**.
- **Khi có tranh cãi** kiểu "cái này có phải việc của mình không?": dùng ba câu hỏi kiểm tra.
- **Khi có yêu cầu mới giữa dự án:** kiểm tra xem nó có làm **dịch chuyển ranh giới** không. Nếu có, đó là thay đổi phạm vi và cần được phê duyệt.

## 10. Lỗi thường gặp
- **Đặt người dùng vào trong hệ thống phần mềm.** Khách hàng là tác nhân ngoài, dù họ "dùng" hệ thống.
  *Ngoại lệ có chủ đích:* khi phân tích **hệ thống nghiệp vụ** (business system) như "toàn bộ dịch vụ CSKH", nhân viên CSKH lại là phần tử bên trong. Hãy luôn nói rõ bạn đang xét **hệ thống nào**.
- **Đặt cơ sở dữ liệu của chính hệ thống ra ngoài.** Nếu ta thiết kế và quản lý nó thì nó ở bên trong. Kho dữ liệu **nội bộ** không phải tác nhân ngoài.
- **Nhầm ranh giới logic với vật lý.** "Cùng nằm trên một server" không có nghĩa là "cùng hệ thống".
- **Không ghi danh sách "ngoài phạm vi".** Thiếu danh sách này là cửa ngõ cho phạm vi phình to.
- **Vẽ ranh giới một lần rồi quên.** Ranh giới phải được kiểm tra lại mỗi khi có yêu cầu mới.

---
[⬅️ Môi trường](04-moi-truong-environment.md) | [Tiếp: Giao diện ➡️](06-giao-dien-interface.md)
