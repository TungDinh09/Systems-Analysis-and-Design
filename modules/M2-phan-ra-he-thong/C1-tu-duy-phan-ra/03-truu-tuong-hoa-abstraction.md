# Trừu tượng hóa và mức chi tiết (Abstraction and Levels of Detail)

> **M2 · Chương 1 · Khái niệm 3/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Thành phần](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/03-thanh-phan-component.md)
> [⬅️ Top-down và bottom-up](02-top-down-bottom-up.md) · [➡️ Phân rã chức năng và phân cấp](04-phan-ra-chuc-nang-phan-cap.md)

## 1. Mục tiêu học tập
- Định nghĩa trừu tượng hóa và mức trừu tượng.
- Nhận ra các mức chi tiết chuẩn trong SA&D (ngữ cảnh → hệ thống con → chức năng → chi tiết).
- Giữ mỗi sơ đồ ở **một** mức trừu tượng nhất quán.
- Chọn mức trừu tượng phù hợp với người đọc.

## 2. Bối cảnh
Bộ não không thể xử lý mọi chi tiết cùng lúc. Edsger Dijkstra viết rằng mục đích của trừu tượng hóa "không phải để mơ hồ, mà để tạo ra một tầng ngữ nghĩa mới, nơi ta có thể **hoàn toàn chính xác**". Mọi mô hình trong SA&D đều là trừu tượng: chúng **chủ động bỏ bớt** thông tin để làm nổi bật điều cần nói.

## 3. Khái niệm cốt lõi
**Trừu tượng hóa (Abstraction)** là việc **giữ lại những đặc điểm cốt lõi cho mục đích hiện tại** và **lược bỏ hoặc che giấu những chi tiết không cần thiết**.

**Mức trừu tượng (Level of abstraction)** hay **mức chi tiết (Level of detail)** là "độ phóng" của một mô hình: càng cao càng ít chi tiết, càng thấp càng nhiều chi tiết.

**Hình ảnh trực giác:** bản đồ tàu điện ngầm vẽ các ga thành chấm, các tuyến thành đường thẳng màu, **sai hoàn toàn về khoảng cách thật** – nhưng hoàn hảo cho câu hỏi "đổi tuyến ở đâu?". Một mô hình không cần giống thực tế; nó cần **hữu ích cho câu hỏi**.

**Mô hình tư duy – núm zoom:** mỗi sơ đồ có một núm zoom cố định. Trước khi vẽ, hãy chọn núm zoom; trong khi vẽ, đừng xoay nó.

## 4. Nguyên lý hoạt động
Trừu tượng hóa có hai thao tác:
- **Lược bỏ (Omission):** không đưa vào những gì không liên quan.
- **Che giấu (Encapsulation / Information hiding):** gói chi tiết vào một khối, chỉ để lộ những gì người khác cần biết (xem [Thành phần](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/03-thanh-phan-component.md)).

**Quy tắc một mức:** mọi phần tử trong cùng một sơ đồ nên ở **cùng một mức trừu tượng**. Vi phạm quy tắc này làm người đọc không biết đang xem ở độ phóng nào.

**Các mức chuẩn trong SA&D** (dùng xuyên suốt giáo trình):
| Mức | Thể hiện | Ví dụ sơ đồ |
|---|---|---|
| 0 – Ngữ cảnh | Hệ thống là một khối, chỉ thấy tác nhân ngoài | Context Diagram, C4 Context |
| 1 – Hệ thống con | Các khối lớn bên trong | DFD mức 0, FDD cấp 1, C4 Container |
| 2 – Chức năng | Các chức năng trong mỗi khối | DFD mức 1, FDD cấp 2, C4 Component |
| 3 – Chi tiết | Bước xử lý, thuộc tính, phương thức | Activity, Class chi tiết, C4 Code |

## 5. Phân loại
| Loại trừu tượng | Bỏ đi cái gì | Ví dụ |
|---|---|---|
| **Trừu tượng thủ tục (Procedural)** | Cách thực hiện một thao tác | "Xác thực OTP" thay vì 12 bước kiểm tra |
| **Trừu tượng dữ liệu (Data)** | Cách lưu trữ dữ liệu | "Yêu cầu giao dịch" thay vì các cột của bảng |
| **Trừu tượng phân cấp (Hierarchical)** | Các tầng bên dưới | "4 Giao dịch" thay vì 6 chức năng con |
| **Tổng quát hóa (Generalization)** | Khác biệt giữa các loại cụ thể | "Yêu cầu giao dịch" bao gồm chuyển tiền, khóa thẻ, mở thẻ |

Ba mức của mô hình dữ liệu (khái niệm → logic → vật lý) ở [M6](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/02-ba-muc-mo-hinh-du-lieu.md) là một áp dụng trực tiếp của trừu tượng hóa.

## 6. Minh họa: BankAssist ở ba mức
| Mức | Mô tả "chuyển tiền" |
|---|---|
| 0 – Ngữ cảnh | Khách gửi yêu cầu chuyển tiền tới BankAssist; BankAssist gửi lệnh tới Core Banking |
| 1 – Hệ thống con | 1 Quản lý hội thoại → 2 Hiểu ngôn ngữ → 4 Giao dịch → Core Banking |
| 2 – Chức năng | 4.6 Tra danh bạ → 4.5 Kiểm tra rủi ro → 4.4 Xác thực OTP → 4.2 Gửi lệnh chuyển |
| 3 – Chi tiết | Kiểm tra mã OTP: so khớp băm (hash), kiểm tra thời hạn 5 phút, tăng bộ đếm sai, khóa sau 3 lần… |

**Ví dụ vi phạm quy tắc một mức:** một sơ đồ có các khối "1 Quản lý hội thoại", "3 Tri thức", "Hàm kiểm tra mã OTP", "Bảng `otp_challenge`". Hai khối đầu ở mức 1, khối thứ ba ở mức 3, khối cuối là chi tiết vật lý – người đọc bị rối.

## 7. Ứng dụng
- **Chọn mức theo người đọc:** lãnh đạo cần mức 0–1, đội phát triển cần mức 2–3.
- **Tổ chức tài liệu:** bắt đầu từ mức cao nhất, mỗi tài liệu chi tiết hơn liên kết về mức trên. Mô hình C4 được thiết kế đúng theo nguyên lý này.
- **Kiểm soát độ phức tạp:** một sơ đồ quá 15–20 phần tử thường là dấu hiệu nên tăng mức trừu tượng hoặc tách thành nhiều sơ đồ.

## 8. So sánh
| | Trừu tượng hóa | Mơ hồ |
|---|---|---|
| Có chủ đích? | Có, bỏ chi tiết **không cần** cho câu hỏi | Không, thiếu thông tin **cần** cho câu hỏi |
| Chính xác ở mức của nó? | Có | Không |
| Ví dụ | "Xác thực OTP" trong sơ đồ tổng thể | "Xử lý bảo mật" trong đặc tả chức năng OTP |

| | Trừu tượng hóa | Phân rã |
|---|---|---|
| Hướng | Đi **lên**: gộp, ẩn chi tiết | Đi **xuống**: tách, lộ chi tiết |
| Quan hệ | Hai thao tác ngược chiều trên cùng một hệ phân cấp | |

## 9. Lỗi tư duy phổ biến
- **Trộn mức trong một sơ đồ** – lỗi phổ biến nhất trong sơ đồ của người mới.
- **Nghĩ sơ đồ chi tiết hơn là tốt hơn.** Chi tiết thừa che mất thông điệp chính.
- **Trừu tượng thành mơ hồ:** đặt tên khối kiểu "Xử lý", "Quản lý", "Hệ thống" không nói lên gì.
- **Không ghi mức** của sơ đồ, khiến người đọc phải đoán.

## 10. Tóm tắt
- Trừu tượng hóa = **giữ cái cốt lõi cho mục đích, bỏ cái không cần**.
- Mỗi sơ đồ có **một mức** trừu tượng; bốn mức chuẩn: ngữ cảnh, hệ thống con, chức năng, chi tiết.
- Trừu tượng ≠ mơ hồ.

**Kỹ năng thực hành cần đạt:** mô tả cùng một chức năng ở bốn mức chi tiết và phát hiện phần tử lệch mức trong một sơ đồ.

## 11. Kiến thức liên quan
- Tiếp theo: [Phân rã chức năng và phân cấp](04-phan-ra-chuc-nang-phan-cap.md).
- [Ba mức mô hình dữ liệu](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/02-ba-muc-mo-hinh-du-lieu.md).
- [Tổng quan C4](../../M8-kien-truc/C3-c4-va-trien-khai/01-tong-quan-c4.md) – bốn mức thu phóng.
- Nguồn: Dijkstra (1972); Parnas (1972); Brown, *The C4 model*.

---
[⬅️ Top-down và bottom-up](02-top-down-bottom-up.md) · [➡️ Phân rã chức năng và phân cấp](04-phan-ra-chuc-nang-phan-cap.md)
