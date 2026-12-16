# Nền tảng mô hình hóa dữ liệu (Data Modeling Fundamentals)

> **M6 · Chương 1 · Khái niệm 1/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Cấu trúc tĩnh và hành vi động](../../M1-tu-duy-he-thong/C2-hanh-vi-he-thong/04-cau-truc-tinh-hanh-vi-dong.md), [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md)

## 1. Mục tiêu học tập
- Định nghĩa dữ liệu, thông tin, mô hình dữ liệu.
- Giải thích vì sao mô hình dữ liệu ổn định hơn mô hình quy trình.
- Nhận biết các khối xây dựng: thực thể, thuộc tính, quan hệ, ràng buộc.

## 2. Bối cảnh
Quy trình thay đổi thường xuyên (đổi kênh, đổi bước, đổi quy tắc), nhưng **những thứ tổ chức cần ghi nhớ** – khách hàng, giao dịch, tài liệu – thay đổi chậm hơn nhiều. Vì vậy mô hình dữ liệu tốt là **nền móng bền** của hệ thống. Lỗi trong mô hình dữ liệu (thiếu quan hệ, sai bản số) rất đắt để sửa khi đã có dữ liệu thật.

## 3. Khái niệm cốt lõi
- **Dữ liệu (Data):** sự kiện thô được ghi lại ("50000000", "2026-12-16").
- **Thông tin (Information):** dữ liệu được đặt trong ngữ cảnh, có ý nghĩa ("Khách A chuyển 50 triệu hôm nay").
- **Mô hình dữ liệu (Data model):** biểu diễn **cấu trúc** của dữ liệu mà hệ thống cần lưu: **những gì** được lưu, **đặc điểm** của chúng, và **quan hệ** giữa chúng, cùng các **ràng buộc**.

**Khối xây dựng:**
| Khối | Ý nghĩa | Ví dụ |
|---|---|---|
| Thực thể (Entity) | Thứ cần lưu thông tin | `Conversation` |
| Thuộc tính (Attribute) | Đặc điểm của thực thể | `status`, `startedAt` |
| Quan hệ (Relationship) | Liên kết giữa thực thể | Một `Conversation` có nhiều `Message` |
| Ràng buộc (Constraint) | Quy tắc dữ liệu phải thỏa | `rating` từ 1 đến 5 |

## 4. Nguyên lý hoạt động
- **Nguồn phát hiện thực thể:** kho dữ liệu trong DFD (D1…D7), danh từ trong yêu cầu và use case, tài liệu, màn hình hệ thống cũ.
- **Mô hình dữ liệu và mô hình quy trình phải khớp:** mỗi kho dữ liệu DFD tương ứng một hoặc nhiều thực thể; mỗi thực thể được ít nhất một tiến trình tạo ra và đọc (kiểm tra bằng [ma trận CRUD](../C3-tu-dien-du-lieu-crud/02-crud-matrix.md)).
- **Đi từ khái niệm tới vật lý** ([ba mức](02-ba-muc-mo-hinh-du-lieu.md)).

## 5. Phân loại mô hình dữ liệu (theo cách tổ chức)
| Loại | Đặc điểm | Dùng khi |
|---|---|---|
| **Quan hệ (Relational)** | Bảng, hàng, cột, khóa (Codd, 1970) | Giao dịch, nhất quán cao – trọng tâm giáo trình |
| Tài liệu (Document) | JSON lồng nhau | Cấu trúc linh hoạt |
| Khóa – giá trị (Key-value) | Tra cứu nhanh theo khóa | Bộ nhớ đệm, phiên |
| Đồ thị (Graph) | Nút và cạnh | Quan hệ phức tạp (mạng lừa đảo) |
| Vector [Mở rộng] | Vector số nhiều chiều | Tìm kiếm ngữ nghĩa (RAG) |

BankAssist dùng **nhiều loại**: CSDL quan hệ (CT-05) cho hội thoại, giao dịch; CSDL vector (CT-06) cho `DocumentChunk`; kho chỉ-ghi-thêm (CT-09) cho `AuditLog`. Mô hình **khái niệm** vẫn chung một ERD.

## 6. Minh họa: phát hiện thực thể từ DFD và yêu cầu
| Nguồn | Danh từ | Thực thể? |
|---|---|---|
| D1 Phiên hội thoại | phiên, tin nhắn | ✓ `Conversation`, `Message` |
| D3 Danh bạ người nhận | người nhận | ✓ `Beneficiary` |
| D4 Yêu cầu giao dịch | yêu cầu, thử thách OTP | ✓ `TransactionRequest`, `OtpChallenge` |
| FR-04 "tra cứu số dư" | số dư | ✗ – số dư thuộc Core Banking, BankAssist chỉ đọc qua API, **không lưu** |
| FR-02 "ý định" | ý định | ✗ thực thể riêng – là **thuộc tính** `intent` của `Message` |
| Thẻ | thẻ | ✗ – thuộc Card Management System; chỉ lưu `cardRef` trong `TransactionRequest` |

Bài học: **không phải danh từ nào cũng là thực thể**; câu hỏi quyết định là "hệ thống **này** có cần **lưu** nhiều bản ghi về nó không?".

## 7. Ứng dụng
- Cơ sở thiết kế cơ sở dữ liệu.
- Thống nhất thuật ngữ giữa nghiệp vụ và kỹ thuật.
- Phân tích tác động khi dữ liệu thay đổi; tuân thủ bảo vệ dữ liệu (biết dữ liệu cá nhân nằm ở đâu).

## 8. So sánh
| | Mô hình dữ liệu | Mô hình quy trình |
|---|---|---|
| Biểu diễn | Cấu trúc tĩnh | Hành vi động |
| Tốc độ thay đổi | Chậm | Nhanh |
| Câu hỏi | Lưu gì, quan hệ gì | Làm gì, theo thứ tự nào |
| Sơ đồ | ERD, Class Diagram | DFD, BPMN, Activity |

## 9. Lỗi tư duy phổ biến
- **Mọi danh từ là thực thể.**
- **Lưu bản sao dữ liệu của hệ thống khác** (số dư, hồ sơ khách) – gây lệch dữ liệu và rủi ro bảo mật.
- **Thiết kế bảng ngay** mà bỏ qua mô hình khái niệm.
- **Coi mô hình dữ liệu là việc của DBA**, không phải nhà phân tích.

## 10. Tóm tắt
- Mô hình dữ liệu biểu diễn những gì cần lưu, đặc điểm, quan hệ, ràng buộc.
- Ổn định hơn quy trình; phải khớp với DFD (kho dữ liệu, CRUD).
- Phát hiện thực thể từ kho dữ liệu, danh từ, tài liệu – nhưng chọn lọc.

**Kỹ năng thực hành cần đạt:** từ DFD và yêu cầu, lập danh sách ứng viên thực thể và loại bỏ những thứ không cần lưu.

## 11. Kiến thức liên quan
- Tiếp theo: [Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md).
- [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md), [Class Diagram](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md).
- Nguồn: Hoffer, J., Ramesh, V. & Topi, H. (2019). *Modern Database Management* (13th ed.) ch. 1–2; Codd, E. F. (1970). A relational model of data for large shared data banks. *CACM*, 13(6).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Ba mức mô hình dữ liệu](02-ba-muc-mo-hinh-du-lieu.md)
