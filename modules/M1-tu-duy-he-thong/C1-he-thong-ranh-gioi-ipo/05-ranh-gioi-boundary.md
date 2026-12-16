# Ranh giới (Boundary)

> **M1 · Chương 1 · Khái niệm 5/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống](01-he-thong-system.md), [Môi trường](04-moi-truong-environment.md)
> [⬅️ Môi trường](04-moi-truong-environment.md) · [➡️ Giao diện](06-giao-dien-interface.md)

## 1. Mục tiêu học tập
- Định nghĩa ranh giới và quan hệ của nó với phạm vi dự án.
- Dùng ba câu hỏi kiểm tra để quyết định một thứ nằm trong hay ngoài hệ thống.
- Phân biệt "ngoài ranh giới" với "ngoài phạm vi", ranh giới logic với ranh giới vật lý.
- Vẽ ranh giới của BankAssist và chỉ ra các điểm trao đổi cắt qua nó.

## 2. Bối cảnh
Phạm vi phình to (scope creep) – yêu cầu cứ âm thầm mở rộng sau khi dự án đã bắt đầu – là một trong những nguyên nhân hàng đầu khiến dự án trễ hạn và vượt ngân sách. Gốc rễ thường là: không ai vạch rõ **"chúng ta chịu trách nhiệm đến đâu"** ngay từ đầu. Khái niệm ranh giới giải quyết đúng vấn đề này.

## 3. Khái niệm cốt lõi
**Ranh giới (Boundary)** là đường phân định cái gì **thuộc** hệ thống và cái gì **không thuộc** (tức thuộc môi trường). Ranh giới xác định **phạm vi (scope)**: những gì ta **chịu trách nhiệm xây dựng, kiểm soát và thay đổi**.

**Hình ảnh trực giác:** màng tế bào. Tế bào không kiểm soát được dịch xung quanh, nhưng kiểm soát được những gì đi qua màng của nó.

**Điểm quan trọng nhất:** ranh giới **là một quyết định của người phân tích** (cùng các bên liên quan), **không phải sự thật tự nhiên có sẵn**. Cùng một ngân hàng, dự án BankAssist đặt Core Banking ở ngoài; còn dự án hiện đại hóa Core Banking lại đặt nó ở trong, và khi đó BankAssist trở thành một hệ thống ngoài.

## 4. Nguyên lý hoạt động
**Ba câu hỏi kiểm tra** khi đặt một thứ vào trong hay ngoài ranh giới:

| Câu hỏi | Nếu "Có" thì thường… |
|---|---|
| 1. Ta có **xây dựng hoặc thay đổi** nó trong dự án này không? | Bên trong |
| 2. Ta có **toàn quyền kiểm soát** hành vi của nó không? | Bên trong |
| 3. Ta **chỉ trao đổi** với nó qua một hợp đồng, quy ước hay API mà không quyết định được bên trong nó? | Bên ngoài (môi trường) |

**Hệ quả của việc đặt ranh giới:**
- Bên trong: ta **thiết kế** được.
- Bên ngoài: ta chỉ **thỏa thuận** được.
- Trên đường ranh giới: mọi trao đổi cắt qua nó là một [giao diện](06-giao-dien-interface.md) cần đặc tả.

```
            Môi trường
   ┌──────── Ranh giới ────────┐
   │   Hệ thống                 │
   │   (ta xây, ta kiểm soát)   │
   └────────────────────────────┘
   Mỗi trao đổi cắt qua đường này = một giao diện
```

## 5. Phân loại
| Loại ranh giới | Ý nghĩa | Khi nào dùng |
|---|---|---|
| **Ranh giới logic** | Theo **trách nhiệm**: ai chịu trách nhiệm phần nào | Giai đoạn phân tích (mặc định) |
| **Ranh giới vật lý** | Theo **hạ tầng**: máy chủ, mạng, vùng bảo mật | Giai đoạn thiết kế triển khai |
| **Ranh giới tổ chức** | Theo **đơn vị sở hữu**: phòng ban, công ty | Khi xác định ai phê duyệt, ai vận hành |

Ba loại thường **không trùng nhau**. Ví dụ, Transaction Service của BankAssist nằm trong ranh giới logic của BankAssist nhưng được đặt ở vùng mạng bảo mật cao, khác vùng với phần còn lại (xem [kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md)).

Ranh giới được ghi lại trong **tài liệu phạm vi (scope statement)**, gồm:
- **Trong phạm vi (In scope)**
- **Ngoài phạm vi (Out of scope)**: những thứ ta **chủ động không làm**
- **Tác nhân ngoài** sẽ tương tác

## 6. Minh họa: ranh giới BankAssist
| Thứ cần xét | Câu 1 (xây/đổi?) | Câu 2 (kiểm soát?) | Kết luận |
|---|---|---|---|
| Bộ hiểu ý định | Có | Có | **Trong** |
| Kho tài liệu chính sách đã lập chỉ mục | Có (ta xây chỉ mục) | Có | **Trong** |
| Mô hình LLM của nhà cung cấp | Không | Không (chỉ gọi API) | **Ngoài.** Ta chỉ kiểm soát **cách gọi** (prompt, tham số), phần đó nằm trong |
| Core Banking | Không | Không | **Ngoài**, là nguồn sự thật về số dư |
| Ứng dụng di động của ngân hàng | Không (chỉ nhúng Chat Widget) | Không | **Ngoài** (giả định ở mục 2.3 của case study) |
| Quy tắc "trên 50 triệu phải xác nhận thêm" (RULE-02) | Có (ta hiện thực) | Có | **Trong.** Ngân hàng **ban hành**, BankAssist **thực thi** |
| Mở tài khoản, cho vay | — | — | **Ngoài phạm vi** |

Chú ý sự khác nhau: **"ngoài ranh giới"** (Core Banking – có tồn tại, ta trao đổi với nó) khác **"ngoài phạm vi"** (cho vay – ta không làm, cũng không trao đổi).

```mermaid
flowchart LR
    KH["Khách hàng (Customer)"]
    NV["Nhân viên CSKH (Support Agent)"]
    subgraph RG["Ranh giới hệ thống: BankAssist"]
        direction TB
        HT["1 Quản lý hội thoại"]
        NN["2 Hiểu ngôn ngữ"]
        GD["4 Giao dịch"]
        CG["5 Chuyển giao"]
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
**Cách đọc:** khung "Ranh giới hệ thống" là **boundary**; trong khung là hệ thống, ngoài khung là môi trường. Mỗi mũi tên **cắt qua khung** là một giao diện. Liên kết bên trong và một số tác nhân được lược bớt cho gọn. Ở M2 bạn sẽ học [sơ đồ ngữ cảnh](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md), gom toàn bộ phần bên trong thành **một khối duy nhất**.

## 7. Ứng dụng
- **Đầu dự án:** vẽ ranh giới, viết tài liệu phạm vi, để các bên liên quan **ký xác nhận**.
- **Khi tranh cãi** "cái này có phải việc của mình không?": dùng ba câu hỏi kiểm tra.
- **Khi có yêu cầu mới giữa dự án:** kiểm tra xem nó có **dịch chuyển ranh giới** không. Nếu có, đó là thay đổi phạm vi và cần phê duyệt.
- **Khi phân tích bảo mật:** mỗi điểm cắt qua ranh giới là một bề mặt tấn công (attack surface) cần bảo vệ.

## 8. So sánh
| | Ranh giới | Môi trường | Phạm vi (scope) |
|---|---|---|---|
| Là gì? | Đường phân chia | Vùng bên ngoài đường đó | Nội dung bên trong đường đó, kèm danh sách "không làm" |
| Ta kiểm soát? | Ta **quyết định** vị trí | Không | Có – là cam kết của dự án |
| Câu hỏi trả lời | "Ta chịu trách nhiệm đến đâu?" | "Ai/cái gì tác động đến ta?" | "Dự án giao những gì?" |
| Sản phẩm SA&D | Context Diagram | Danh sách tác nhân, bên liên quan | Tài liệu phạm vi |

## 9. Lỗi tư duy phổ biến
- **Đặt người dùng vào trong hệ thống phần mềm.** Khách hàng là tác nhân ngoài dù họ "dùng" hệ thống. *Ngoại lệ có chủ đích:* khi phân tích **hệ thống nghiệp vụ** như "toàn bộ dịch vụ CSKH", nhân viên CSKH là phần tử bên trong. Luôn nói rõ đang xét **hệ thống nào**.
- **Đặt cơ sở dữ liệu của chính hệ thống ra ngoài.** Nếu ta thiết kế và quản lý nó thì nó ở bên trong.
- **Nhầm ranh giới logic với vật lý:** "cùng nằm trên một server" không có nghĩa là "cùng hệ thống".
- **Không ghi danh sách "ngoài phạm vi"**, mở cửa cho phạm vi phình to.
- **Vẽ ranh giới một lần rồi quên**, không kiểm tra lại khi có yêu cầu mới.

## 10. Tóm tắt
- Ranh giới phân định hệ thống và môi trường, xác định **phạm vi trách nhiệm**.
- Ranh giới là **quyết định**, không phải sự thật có sẵn.
- **Ba câu hỏi kiểm tra:** xây/đổi? kiểm soát? hay chỉ trao đổi?
- Phân biệt: ngoài ranh giới ≠ ngoài phạm vi; ranh giới logic ≠ vật lý.

**Kỹ năng thực hành cần đạt:** viết tài liệu phạm vi ba danh sách (trong, ngoài, tác nhân) và bảo vệ được từng quyết định bằng ba câu hỏi kiểm tra.

## 11. Kiến thức liên quan
- Tiếp theo: [Giao diện](06-giao-dien-interface.md) – các "cánh cửa" trên ranh giới.
- [Sơ đồ ngữ cảnh](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md) – cách chuẩn để vẽ ranh giới.
- [Xác định ranh giới và trách nhiệm](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/09-ranh-gioi-va-trach-nhiem.md) – áp dụng ranh giới cho các phần bên trong.
- [C4 – System Context](../../M8-kien-truc/C3-c4-va-trien-khai/02-c4-context.md).

---
[⬅️ Môi trường](04-moi-truong-environment.md) · [➡️ Giao diện](06-giao-dien-interface.md)
