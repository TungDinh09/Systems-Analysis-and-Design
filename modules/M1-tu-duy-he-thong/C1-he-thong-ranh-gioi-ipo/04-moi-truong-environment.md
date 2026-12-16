# Môi trường (Environment)

> **M1 · Chương 1 · Khái niệm 4/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống](01-he-thong-system.md)
> [⬅️ Thành phần](03-thanh-phan-component.md) · [➡️ Ranh giới](05-ranh-gioi-boundary.md)

## 1. Mục tiêu học tập
- Định nghĩa môi trường của một hệ thống và tiêu chí đưa một thứ vào môi trường.
- Phân biệt tác nhân ngoài, bên liên quan và yếu tố ảnh hưởng gián tiếp.
- Lập danh sách môi trường của BankAssist.
- Nhận ra ràng buộc và rủi ro đến từ môi trường.

## 2. Bối cảnh
Hệ thống không sống một mình. Một ứng dụng chạy hoàn hảo trong phòng thử nghiệm vẫn có thể thất bại vì đối tác thay đổi API, vì luật mới, hay vì người dùng hành xử khác dự đoán. Phần lớn rủi ro của dự án nằm ở **chỗ hệ thống chạm vào thế giới bên ngoài**. Hiểu môi trường là cách nhìn thấy những rủi ro đó từ sớm.

## 3. Khái niệm cốt lõi
**Môi trường (Environment)** là mọi thứ **bên ngoài** hệ thống mà **có tác động qua lại** với hệ thống: người, tổ chức, hệ thống khác, quy định, điều kiện vật lý. Thứ gì không tác động gì đến hệ thống thì không cần đưa vào mô hình, dù nó nằm "gần" hệ thống.

Hai khái niệm đi kèm:
- **Tác nhân ngoài (External Entity):** phần của môi trường **tương tác trực tiếp** với hệ thống – gửi dữ liệu vào hoặc nhận dữ liệu ra.
- **Bên liên quan (Stakeholder):** người hoặc tổ chức **bị ảnh hưởng bởi, hoặc ảnh hưởng tới**, hệ thống. Họ có thể ở trong hoặc ngoài hệ thống. Khái niệm này được phân tích sâu ở [M4 – Phân tích bên liên quan](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md).

**Hình ảnh trực giác:** một cái cây cần đất, nước, ánh sáng và chịu tác động của gió, sâu bệnh. Người làm vườn giỏi nhìn cả khu vườn chứ không chỉ cái cây.

**Mô hình tư duy – hòn đảo:** hệ thống là một hòn đảo, môi trường là biển và các đảo xung quanh. Chia môi trường thành **hai vòng**:
- **Vòng trong:** những ai **trao đổi trực tiếp** với đảo (tàu ra vào) – đây là **tác nhân ngoài**.
- **Vòng ngoài:** những ai **ảnh hưởng** mà không trao đổi trực tiếp (thời tiết, luật hàng hải) – đây là **bên liên quan gián tiếp** và nguồn **ràng buộc**.

## 4. Nguyên lý hoạt động
Môi trường tác động lên hệ thống qua ba con đường:

| Con đường | Cơ chế | Ví dụ |
|---|---|---|
| **Luồng trao đổi** | Dữ liệu, yêu cầu đi qua giao diện | Khách gửi tin nhắn; Core Banking trả số dư |
| **Ràng buộc** | Quy định, chính sách giới hạn những gì hệ thống được làm | Dữ liệu khách hàng phải lưu tại Việt Nam (CON-03) |
| **Biến động** | Môi trường thay đổi buộc hệ thống thích nghi | Nhà cung cấp LLM đổi giá hoặc ngừng một mô hình |

Hệ thống thì tác động ngược lại môi trường qua **đầu ra**: câu trả lời cho khách, lệnh chuyển tiền tới Core Banking, báo cáo cho ban lãnh đạo. Mối quan hệ hai chiều này là cơ sở của khái niệm [hệ thống mở](../C2-hanh-vi-he-thong/03-he-thong-mo-dong-open-closed.md).

## 5. Phân loại
```
Môi trường
 ├── Tác nhân ngoài (trao đổi trực tiếp)
 │    ├── Con người / vai trò     (ví dụ: Khách hàng)
 │    └── Hệ thống bên ngoài      (ví dụ: Core Banking)
 └── Yếu tố ảnh hưởng gián tiếp
      ├── Bên liên quan gián tiếp (ví dụ: cơ quan quản lý)
      └── Ràng buộc               (ví dụ: luật bảo vệ dữ liệu cá nhân)
```
Ngoài ra có thể phân loại môi trường theo phạm vi: **môi trường tổ chức** (các phòng ban, hệ thống khác trong ngân hàng) và **môi trường bên ngoài tổ chức** (khách hàng, đối tác, cơ quan quản lý, thị trường).

## 6. Minh họa: môi trường của BankAssist
Mã EX-xx và SH-xx theo [case study](../../../case-study/bankassist.md).

| Thành phần môi trường | Loại | Tác động qua lại |
|---|---|---|
| EX-01 Khách hàng | Tác nhân ngoài – con người | Gửi câu hỏi, nhận câu trả lời |
| EX-02 Nhân viên CSKH | Tác nhân ngoài – con người | Nhận hội thoại được chuyển sang |
| EX-04 Core Banking | Tác nhân ngoài – hệ thống | Cung cấp số dư, nhận lệnh chuyển |
| EX-05 Hệ thống quản lý thẻ | Tác nhân ngoài – hệ thống | Nhận lệnh khóa/mở thẻ |
| EX-06 Cổng OTP/SMS | Tác nhân ngoài – hệ thống | Nhận yêu cầu gửi OTP |
| EX-07 Hệ thống chống gian lận | Tác nhân ngoài – hệ thống | Trả điểm rủi ro |
| EX-08 Nhà cung cấp LLM | Tác nhân ngoài – hệ thống | Nhận prompt, trả kết quả |
| SH-09 Cơ quan quản lý ngân hàng | Bên liên quan gián tiếp | Quy định về giao dịch điện tử → ràng buộc |
| Luật bảo vệ dữ liệu cá nhân | Ràng buộc | Giới hạn dữ liệu nào được gửi sang nhà cung cấp LLM |

```mermaid
flowchart TB
    subgraph VN["Vòng ngoài: ảnh hưởng gián tiếp"]
        direction LR
        QL["Cơ quan quản lý ngân hàng"]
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
**Cách đọc:** mũi tên liền là **trao đổi trực tiếp**; mũi tên nét đứt từ vòng ngoài là **ràng buộc**, không phải luồng dữ liệu. Sơ đồ chỉ lấy vài đại diện cho gọn; đây là sơ đồ minh họa tư duy.

## 7. Ứng dụng
- **Khi bắt đầu phân tích:** liệt kê môi trường để biết cần phỏng vấn ai, tích hợp với ai.
- **Khi phân tích rủi ro:** mỗi tác nhân ngoài là hệ thống ta **không kiểm soát**, cần phương án khi nó lỗi. Ví dụ: LLM không phản hồi thì dùng câu trả lời mặc định hoặc chuyển cho nhân viên.
- **Khi thu thập ràng buộc:** rà soát vòng ngoài để tìm luật, quy định, chính sách nội bộ.
- **Khi vẽ [sơ đồ ngữ cảnh](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md):** vòng trong chính là các tác nhân trên sơ đồ.

## 8. So sánh
| | Tác nhân ngoài | Bên liên quan | Môi trường |
|---|---|---|---|
| Phạm vi | Hẹp nhất | Rộng, có thể ở trong hoặc ngoài hệ thống | Mọi thứ bên ngoài có tác động |
| Tương tác trực tiếp? | **Có** | Không nhất thiết | Không nhất thiết |
| Ví dụ | Khách hàng, Core Banking | Ban giám đốc, cơ quan quản lý, đội vận hành | Tất cả những thứ trên cùng với luật, thị trường |
| Xuất hiện ở | Context Diagram, Use Case Diagram | Bản đồ bên liên quan (M4) | Ngầm định quanh mọi sơ đồ |

**Ví dụ phân biệt rõ nhất:** cơ quan quản lý ngân hàng là **bên liên quan** (quy định của họ ràng buộc hệ thống) nhưng **không** phải tác nhân ngoài, vì họ không gửi dữ liệu trực tiếp vào BankAssist.

## 9. Lỗi tư duy phổ biến
- **Đưa vào môi trường mọi thứ có thể nghĩ ra.** Chỉ đưa những thứ **có tác động qua lại thực sự**.
- **Chỉ nhớ tác nhân con người**, quên tác nhân là hệ thống máy. Trong BankAssist, phần lớn tác nhân ngoài là hệ thống.
- **Gộp bên liên quan với tác nhân ngoài**, rồi vẽ cơ quan quản lý lên Context Diagram với một luồng dữ liệu không có thật.
- **Bỏ qua vòng ngoài**, để rồi ràng buộc pháp lý chỉ bị phát hiện khi kiểm toán.

## 10. Tóm tắt
- Môi trường = mọi thứ bên ngoài **có tác động qua lại** với hệ thống.
- **Vòng trong** = tác nhân ngoài (trao đổi trực tiếp); **vòng ngoài** = ảnh hưởng gián tiếp, nguồn ràng buộc.
- Môi trường tác động qua **luồng trao đổi, ràng buộc, biến động**.
- Tác nhân ngoài ≠ bên liên quan.

**Kỹ năng thực hành cần đạt:** lập bảng môi trường hai vòng cho một hệ thống, ghi rõ loại và cách tác động của từng mục.

## 11. Kiến thức liên quan
- Tiếp theo: [Ranh giới](05-ranh-gioi-boundary.md) – đường phân chia hệ thống với môi trường.
- [Hệ thống mở và đóng](../C2-hanh-vi-he-thong/03-he-thong-mo-dong-open-closed.md).
- [Ràng buộc và giả định](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/06-rang-buoc-gia-dinh.md).
- [Phân tích bên liên quan](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md).

---
[⬅️ Thành phần](03-thanh-phan-component.md) · [➡️ Ranh giới](05-ranh-gioi-boundary.md)
