# Độ phụ thuộc (Coupling)

> **M2 · Chương 1 · Khái niệm 8/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Độ kết dính](07-do-ket-dinh-cohesion.md), [Giao diện](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md)
> [⬅️ Độ kết dính](07-do-ket-dinh-cohesion.md) · [➡️ Ranh giới và trách nhiệm](09-ranh-gioi-va-trach-nhiem.md)

## 1. Mục tiêu học tập
- Định nghĩa độ phụ thuộc (độ ghép nối) giữa các module và vì sao cần thấp.
- Nhận ra các mức coupling kinh điển và các dạng coupling ở cấp kiến trúc.
- Đề xuất cách giảm coupling cho một thiết kế cụ thể.

## 2. Bối cảnh
Hệ thống có coupling cao giống một khối dây điện rối: kéo một sợi, cả mớ chuyển động. Một thay đổi nhỏ ở module này gây lỗi ở module khác; không ai dám sửa gì. Constantine và Yourdon (1979) định nghĩa coupling như thước đo thứ hai bên cạnh cohesion. Ở cấp kiến trúc hiện đại, coupling là lý do chính khiến người ta chuyển sang giao tiếp qua sự kiện hay tách dịch vụ.

## 3. Khái niệm cốt lõi
**Độ phụ thuộc / độ ghép nối (Coupling)** là mức độ **một module phụ thuộc vào module khác**: cần biết bao nhiêu về module kia, và bị ảnh hưởng bao nhiêu khi module kia thay đổi. Coupling **thấp (loose coupling)** là tốt.

Coupling **bằng 0** là không thể (các module phải trao đổi mới tạo thành hệ thống). Mục tiêu là coupling **thấp và có chủ đích**: phụ thuộc vào **giao diện**, không phụ thuộc vào **chi tiết bên trong**.

**Hình ảnh trực giác:** bạn và nhà hàng giao đồ ăn có coupling thấp: bạn chỉ cần biết thực đơn và cách đặt (giao diện). Nếu bạn phải biết bếp trưởng là ai, nấu theo công thức nào, kho để ở đâu – coupling cao.

**Mô hình tư duy – "nếu tôi đổi X, ai phải đổi theo?":** danh sách càng dài, coupling càng cao.

## 4. Nguyên lý hoạt động
Coupling tăng khi module A cần biết về B:
- **Nhiều thứ hơn** (nhiều tham số, nhiều hàm);
- **Sâu hơn** (cấu trúc dữ liệu nội bộ thay vì giao diện);
- **Đồng bộ hơn** (A phải chờ B trả lời ngay);
- **Cứng hơn** (A gọi trực tiếp đúng địa chỉ B thay vì qua trung gian).

Các kỹ thuật giảm coupling:
| Kỹ thuật | Ý tưởng |
|---|---|
| Giao diện ổn định, tối thiểu | Chỉ để lộ những gì cần |
| Truyền dữ liệu, không truyền cờ điều khiển | Bên gọi không điều khiển logic bên trong bên được gọi |
| Dùng định dạng trao đổi trung lập | Không chia sẻ bảng CSDL; trao đổi qua thông điệp có cấu trúc |
| Giao tiếp bất đồng bộ qua sự kiện | Bên phát không cần biết ai nhận ([Event-Driven](../../M8-kien-truc/C2-kieu-kien-truc/04-event-driven.md)) |
| Bộ chuyển đổi (adapter) | Giấu hệ thống ngoài sau một lớp trung gian |

## 5. Phân loại
**Các mức coupling kinh điển** (từ **tệ nhất** đến **tốt nhất**):
| # | Mức | Ý nghĩa | Ví dụ |
|---|---|---|---|
| 1 | **Nội dung (Content)** | A sửa trực tiếp dữ liệu/logic bên trong B | Module Hội thoại ghi thẳng vào bảng `OtpChallenge` |
| 2 | **Chung (Common)** | Nhiều module dùng chung dữ liệu toàn cục | Mọi module đọc/ghi một biến cấu hình toàn cục |
| 3 | **Ngoài (External)** | Cùng phụ thuộc một định dạng/giao thức bên ngoài | Hai module cùng phân tích cú pháp phản hồi thô của LLM |
| 4 | **Điều khiển (Control)** | A truyền cờ để điều khiển logic của B | `process(request, mode="skip_otp")` |
| 5 | **Cấu trúc dữ liệu (Stamp)** | A truyền cả cấu trúc lớn khi B chỉ cần một phần | Truyền toàn bộ hội thoại khi chỉ cần số tiền |
| 6 | **Dữ liệu (Data)** | Chỉ truyền đúng dữ liệu cần | `checkLimit(accountId, amount)` |
| 7 | **Thông điệp (Message)** [Mở rộng] | Trao đổi qua thông điệp/sự kiện, không gọi trực tiếp | Phát sự kiện `TransferCompleted` |

**Các dạng coupling ở cấp kiến trúc** [Mở rộng]:
- **Coupling thời gian (Temporal):** A chỉ chạy được khi B đang chạy.
- **Coupling vị trí:** A phải biết địa chỉ mạng của B.
- **Coupling dữ liệu chung:** hai dịch vụ dùng chung một CSDL.
- **Coupling triển khai:** phải triển khai A và B cùng lúc.

## 6. Minh họa: BankAssist
**Thiết kế coupling cao:**
```mermaid
flowchart LR
    N["Hiểu ngôn ngữ"] -->|"ghi trực tiếp vào bảng giao dịch"| DB[("Bảng TransactionRequest")]
    T["Giao dịch"] -->|"đọc bảng"| DB
    N -->|"cờ skip_otp"| T
```
**Thiết kế coupling thấp:**
```mermaid
flowchart LR
    N2["Hiểu ngôn ngữ"] -->|"intent + amount + beneficiary"| T2["Giao dịch"]
    T2 --> DB2[("Dữ liệu riêng của Giao dịch")]
    T2 -.->|"sự kiện TransferCompleted"| A2["Kiểm toán"]
```
**Cách đọc:** ở sơ đồ trên, "Hiểu ngôn ngữ" ghi thẳng vào dữ liệu của "Giao dịch" (coupling nội dung/chung) và còn gửi cờ bỏ qua OTP (coupling điều khiển) – một lỗi bảo mật nghiêm trọng. Ở sơ đồ dưới, "Hiểu ngôn ngữ" chỉ truyền dữ liệu cần thiết (coupling dữ liệu); "Giao dịch" tự sở hữu dữ liệu của mình và tự quyết định có cần OTP; kiểm toán nhận sự kiện (coupling thông điệp).

## 7. Ứng dụng
- **Review giao diện:** mỗi tham số có thực sự cần không? Có cờ điều khiển nào không?
- **Quyết định kiến trúc:** dịch vụ không dùng chung CSDL; dùng sự kiện cho các mối quan tâm cắt ngang (ADR-02).
- **Tích hợp hệ thống ngoài:** bọc Core Banking, LLM sau adapter để giảm coupling ngoài.
- **Ước lượng tác động thay đổi:** coupling cao cho biết thay đổi sẽ lan rộng.

## 8. So sánh
| | Coupling thấp | Không có coupling |
|---|---|---|
| Ý nghĩa | Phụ thuộc vào giao diện, ít và có chủ đích | Không trao đổi gì |
| Kết quả | Hệ thống linh hoạt | Không phải là một hệ thống |

| Đồng bộ (gọi – chờ) | Bất đồng bộ (sự kiện) |
|---|---|
| Đơn giản, biết kết quả ngay | Coupling thấp hơn, chịu lỗi tốt hơn |
| Coupling thời gian cao | Khó theo dõi luồng, kết quả đến sau |

## 9. Lỗi tư duy phổ biến
- **Dùng chung CSDL giữa các dịch vụ** "cho tiện" – coupling ẩn, rất khó gỡ.
- **Nghĩ tách thành nhiều dịch vụ là giảm coupling.** Nếu các dịch vụ gọi nhau đồng bộ dày đặc, coupling vẫn cao, thậm chí tệ hơn.
- **Truyền "cả object cho chắc"** – coupling cấu trúc dữ liệu.
- **Theo đuổi coupling bằng 0**, thêm quá nhiều lớp trung gian làm hệ thống khó hiểu.

## 10. Tóm tắt
- Coupling = mức phụ thuộc **giữa** các module; càng **thấp** càng tốt, nhưng không thể bằng 0.
- Các mức: nội dung → chung → ngoài → điều khiển → cấu trúc → **dữ liệu** → **thông điệp**.
- Giảm coupling: giao diện tối thiểu, không dùng chung dữ liệu, sự kiện, adapter.
- Câu hỏi kiểm tra: "**Nếu tôi đổi X, ai phải đổi theo?**"

**Kỹ năng thực hành cần đạt:** chỉ ra các điểm coupling cao trong một sơ đồ và đề xuất cách thay đổi giao diện hoặc kiểu giao tiếp để giảm chúng.

## 11. Kiến thức liên quan
- Tiếp theo: [Ranh giới và trách nhiệm](09-ranh-gioi-va-trach-nhiem.md).
- [Interface và API](../../M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md), [Event-Driven Architecture](../../M8-kien-truc/C2-kieu-kien-truc/04-event-driven.md).
- Nguồn: Yourdon & Constantine (1979); Richards & Ford (2020).

---
[⬅️ Độ kết dính](07-do-ket-dinh-cohesion.md) · [➡️ Ranh giới và trách nhiệm](09-ranh-gioi-va-trach-nhiem.md)
