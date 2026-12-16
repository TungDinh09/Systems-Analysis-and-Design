# Môi trường (Environment)

[⬅️ Thành phần](03-thanh-phan-component.md) | **4/7** | [Tiếp: Ranh giới ➡️](05-ranh-gioi-boundary.md)

**Nhãn:** [Nền tảng] | **Cần biết trước:** [Hệ thống](01-he-thong-system.md)

## 1. Định nghĩa
**Môi trường (Environment)** là mọi thứ **bên ngoài** hệ thống mà **có tác động qua lại** với hệ thống. Nó gồm người, tổ chức, hệ thống khác, quy định, điều kiện vật lý.

Thứ gì **không tác động gì** đến hệ thống thì không cần đưa vào mô hình, dù nó nằm "gần" hệ thống.

Hai khái niệm đi kèm:
- **Tác nhân ngoài (External Entity):** phần của môi trường **tương tác trực tiếp** với hệ thống: gửi dữ liệu vào hoặc nhận dữ liệu ra.
- **Bên liên quan (Stakeholder):** người hoặc tổ chức **bị ảnh hưởng bởi, hoặc ảnh hưởng tới**, hệ thống. Họ có thể ở trong hoặc ngoài hệ thống. Khái niệm này học kỹ ở M4-S1.

## 2. Mục đích
Hệ thống không sống một mình. Hiểu môi trường giúp bạn:
- Biết **hệ thống phải phục vụ ai, phụ thuộc vào ai**.
- Phát hiện **ràng buộc (constraint)** đến từ bên ngoài, như luật, quy định, giới hạn của hệ thống đối tác.
- Nhận ra **rủi ro bạn không kiểm soát được**, ví dụ nhà cung cấp LLM bị gián đoạn.

## 3. Trực giác
Một cái cây cần đất, nước, ánh sáng, và chịu tác động của gió và sâu bệnh. Người làm vườn giỏi không chỉ nhìn cái cây mà nhìn cả khu vườn quanh nó. **Hệ thống tốt đến đâu cũng có thể chết vì môi trường.**

## 4. Mô hình tư duy
Hình dung hệ thống là **một hòn đảo**. Môi trường là **biển và các hòn đảo xung quanh**. Hãy chia môi trường thành **hai vòng**:
- **Vòng trong:** những ai **trao đổi trực tiếp** với đảo (tàu ra vào). Đây là **tác nhân ngoài**.
- **Vòng ngoài:** những ai **ảnh hưởng** nhưng không trao đổi trực tiếp (thời tiết, luật hàng hải). Đây là **bên liên quan gián tiếp** và nguồn **ràng buộc**.

## 5. Cấu trúc
```
Môi trường
 ├── Tác nhân ngoài (trao đổi trực tiếp)
 │    ├── Con người / vai trò     (ví dụ: Khách hàng)
 │    └── Hệ thống bên ngoài      (ví dụ: Core Banking)
 └── Yếu tố ảnh hưởng gián tiếp
      ├── Bên liên quan gián tiếp (ví dụ: cơ quan quản lý)
      └── Ràng buộc               (ví dụ: luật bảo vệ dữ liệu cá nhân)
```

## 6. Ví dụ thực tế: môi trường của BankAssist
| Thành phần môi trường | Loại | Tác động qua lại |
|---|---|---|
| Khách hàng | Tác nhân ngoài – con người | Gửi câu hỏi, nhận câu trả lời |
| Nhân viên CSKH | Tác nhân ngoài – con người | Nhận hội thoại được chuyển sang |
| Core Banking | Tác nhân ngoài – hệ thống | Cung cấp số dư, nhận lệnh chuyển |
| Hệ thống quản lý thẻ | Tác nhân ngoài – hệ thống | Nhận lệnh khóa/mở thẻ |
| Cổng OTP/SMS | Tác nhân ngoài – hệ thống | Nhận yêu cầu gửi OTP |
| Hệ thống chống gian lận | Tác nhân ngoài – hệ thống | Trả điểm rủi ro |
| Nhà cung cấp LLM | Tác nhân ngoài – hệ thống | Nhận prompt, trả kết quả |
| Nền tảng tổng đài | Tác nhân ngoài – hệ thống | Nhận hội thoại chuyển giao |
| Ngân hàng Nhà nước | Bên liên quan gián tiếp | Quy định về xác thực giao dịch điện tử → ràng buộc |
| Luật bảo vệ dữ liệu cá nhân | Ràng buộc | Giới hạn dữ liệu nào được gửi sang nhà cung cấp LLM |

## 7. Sơ đồ
```mermaid
flowchart TB
    subgraph VN["Vòng ngoài: ảnh hưởng gián tiếp"]
        direction LR
        NHNN["Ngân hàng Nhà nước"]
        LUAT["Luật bảo vệ dữ liệu cá nhân"]
    end
    subgraph VT["Vòng trong: tác nhân ngoài"]
        direction LR
        KH["Khách hàng"]
        NV["Nhân viên CSKH"]
        CB["Core Banking"]
        LLM["Nhà cung cấp LLM"]
    end
    BA["BankAssist (hệ thống)"]
    KH <--> BA
    NV <--> BA
    CB <--> BA
    LLM <--> BA
    VN -.->|"ràng buộc"| BA
```
**Cách đọc:** khung "Vòng trong" chứa các tác nhân ngoài, mũi tên liền là **trao đổi trực tiếp**. Khung "Vòng ngoài" chứa các yếu tố ảnh hưởng gián tiếp, mũi tên nét đứt là **ràng buộc**, không phải luồng dữ liệu. Sơ đồ chỉ lấy vài đại diện cho gọn. Đây là sơ đồ minh họa tư duy, không phải loại sơ đồ chuẩn.

## 8. So sánh
| | Tác nhân ngoài | Bên liên quan | Môi trường |
|---|---|---|---|
| Phạm vi | Hẹp nhất | Rộng, có thể ở trong hoặc ngoài hệ thống | Mọi thứ bên ngoài có tác động |
| Tương tác trực tiếp? | **Có** | Không nhất thiết | Không nhất thiết |
| Ví dụ | Khách hàng, Core Banking | Ban giám đốc, Ngân hàng Nhà nước, đội vận hành | Tất cả những thứ trên cùng với luật, thị trường |
| Xuất hiện ở sơ đồ | Context Diagram, Use Case Diagram | Bản đồ bên liên quan (M4) | Ngầm định quanh mọi sơ đồ |

**Ví dụ phân biệt rõ nhất:** Ngân hàng Nhà nước là **bên liên quan** (quy định của họ ràng buộc hệ thống) nhưng **không** phải tác nhân ngoài, vì họ không gửi dữ liệu trực tiếp vào BankAssist.

## 9. Ứng dụng
- **Khi bắt đầu phân tích:** liệt kê môi trường để biết phải phỏng vấn ai, tích hợp với ai.
- **Khi phân tích rủi ro:** mỗi tác nhân ngoài là hệ thống ta **không kiểm soát** → cần phương án khi nó lỗi. Ví dụ LLM không phản hồi thì chuyển sang câu trả lời mặc định hoặc chuyển cho nhân viên.
- **Khi thu thập ràng buộc:** quét vòng ngoài để tìm luật, quy định, chính sách.

## 10. Lỗi thường gặp
- **Đưa vào môi trường mọi thứ có thể nghĩ ra.** Chỉ đưa những thứ **có tác động qua lại thực sự**.
- **Quên các tác nhân là hệ thống máy**, chỉ nhớ con người. Trong BankAssist, phần lớn tác nhân ngoài là hệ thống.
- **Gộp bên liên quan với tác nhân ngoài**, rồi vẽ "Ngân hàng Nhà nước" lên Context Diagram với một luồng dữ liệu không có thật.
- **Bỏ qua vòng ngoài:** quên ràng buộc pháp lý cho đến khi kiểm toán phát hiện.

---
[⬅️ Thành phần](03-thanh-phan-component.md) | [Tiếp: Ranh giới ➡️](05-ranh-gioi-boundary.md)
