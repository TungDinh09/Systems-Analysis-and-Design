# Mô hình tăng dần (Incremental Model)

> **M3 · Chương 2 · Khái niệm 3/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Iterative](02-iterative.md)
> [⬅️ Iterative](02-iterative.md) · [➡️ Spiral](04-spiral.md)

## 1. Mục tiêu học tập
- Định nghĩa phát triển tăng dần.
- Phân biệt rõ tăng dần và lặp.
- Biết cách chia hệ thống thành các phần tăng (increment).

## 2. Bối cảnh
Tổ chức thường không thể đợi toàn bộ hệ thống mới có giá trị. Nếu chia hệ thống thành các phần, mỗi phần **dùng được ngay**, thì giá trị đến sớm hơn và rủi ro được chia nhỏ.

## 3. Khái niệm cốt lõi
**Phát triển tăng dần (Incremental development)** là cách phát triển trong đó hệ thống được **chia thành các phần (increment)**, mỗi phần được xây và **bàn giao để sử dụng**, phần sau **bổ sung chức năng** lên phần trước cho tới khi hoàn chỉnh.

**Ý tưởng chủ đạo:** *thêm từng mảnh* (add-on).

Hình ảnh của Jeff Patton (2008) giúp phân biệt:
- **Tăng dần:** vẽ bức tranh Mona Lisa **từng ô một**, mỗi ô hoàn chỉnh.
- **Lặp:** vẽ **toàn bộ bức** dưới dạng phác thảo, rồi tô lại nhiều lần cho rõ dần.

## 4. Nguyên lý hoạt động
1. Xác định **yêu cầu tổng thể** và **kiến trúc nền** đủ để các phần ghép được.
2. **Ưu tiên** yêu cầu, chia thành các phần.
3. Mỗi phần: phân tích chi tiết → thiết kế → hiện thực → kiểm thử → **bàn giao**.
4. Phần sau tích hợp với phần đã có; chạy kiểm thử hồi quy.

**Tiêu chí chọn phần đầu tiên:** giá trị cao, rủi ro chấp nhận được, ít phụ thuộc, có thể dùng độc lập.

## 5. Phân loại
| Kiểu chia | Cách chia | BankAssist |
|---|---|---|
| Theo chức năng | Mỗi phần là một nhóm chức năng | Đợt 1: hỏi đáp; đợt 2: tra cứu; đợt 3: giao dịch |
| Theo nhóm người dùng | Phục vụ nhóm này trước | Khách cá nhân trước, doanh nghiệp sau |
| Theo kênh | Kênh này trước | App di động trước, web sau |

## 6. Minh họa
Kế hoạch [triển khai BankAssist](../C1-cac-giai-doan-sdlc/07-trien-khai.md) là tăng dần:
- **Phần 1:** FR-01…03, FR-12, FR-13, FR-14, FR-15 – hỏi đáp, chuyển giao, đánh giá, cổng tri thức (giá trị cao, rủi ro tài chính thấp).
- **Phần 2:** + FR-04, FR-05 – tra cứu (cần tích hợp Core Banking chỉ đọc); FR-10 khóa thẻ (không cần OTP).
- **Phần 3:** + FR-06…FR-09, FR-11, FR-16 – chuyển tiền, OTP, kiểm tra rủi ro, mở khóa thẻ, danh bạ (rủi ro cao nhất).

Bên trong mỗi phần, đội vẫn **lặp** để tinh chỉnh (ví dụ 4 vòng cho chất lượng hỏi đáp) → đây là **lặp và tăng dần (IID)**.

## 7. Ứng dụng
- Cần **giá trị sớm** và có thể dùng từng phần.
- Ngân sách được cấp theo đợt.
- Muốn giới hạn rủi ro bằng cách bàn giao phần ít rủi ro trước.

## 8. So sánh
| | Lặp (Iterative) | Tăng dần (Incremental) |
|---|---|---|
| Mỗi vòng làm gì | Tinh chỉnh cái đã có | Thêm phần mới |
| Kết quả mỗi vòng | Phiên bản tốt hơn | Phiên bản nhiều chức năng hơn |
| Có thể bàn giao? | Không nhất thiết | Có, mỗi phần dùng được |
| Câu hỏi | "Làm tốt hơn thế nào?" | "Làm thêm gì tiếp?" |

## 9. Lỗi tư duy phổ biến
- **Không có kiến trúc nền**: các phần sau không ghép được, phải làm lại.
- **Chia theo tầng kỹ thuật** (làm hết CSDL, rồi hết backend, rồi giao diện) – không phần nào dùng được. Phải chia theo **lát cắt dọc** có giá trị cho người dùng.
- **Lẫn lặp và tăng dần.**

## 10. Tóm tắt
- Tăng dần = **chia hệ thống thành phần**, mỗi phần bàn giao dùng được, phần sau thêm chức năng.
- Khác lặp: tăng dần **thêm**, lặp **tinh chỉnh**; thực tế kết hợp (IID).
- Cần kiến trúc nền và chia theo lát cắt có giá trị.

**Kỹ năng thực hành cần đạt:** chia một hệ thống thành 3–4 phần tăng có thứ tự hợp lý và giải thích tiêu chí.

## 11. Kiến thức liên quan
- Tiếp theo: [Spiral](04-spiral.md).
- [Ưu tiên hóa yêu cầu](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/08-uu-tien-hoa.md).
- Nguồn: Larman & Basili (2003); Sommerville (2015) ch. 2; Patton, J. (2008). "Don't know what I want, but I know how to get it" (blog, minh họa Mona Lisa).

---
[⬅️ Iterative](02-iterative.md) · [➡️ Spiral](04-spiral.md)
