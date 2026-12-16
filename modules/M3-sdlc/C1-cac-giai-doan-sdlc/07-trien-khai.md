# Giai đoạn triển khai (Deployment / Installation Phase)

> **M3 · Chương 1 · Khái niệm 7/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Kiểm thử](06-kiem-thu.md)
> [⬅️ Kiểm thử](06-kiem-thu.md) · [➡️ Bảo trì](08-bao-tri.md)

## 1. Mục tiêu học tập
- Mô tả các hoạt động đưa hệ thống vào sử dụng.
- So sánh bốn chiến lược chuyển đổi: trực tiếp, song song, thí điểm, theo giai đoạn.
- Hiểu vì sao quản lý thay đổi tổ chức quan trọng ngang kỹ thuật.

## 2. Bối cảnh
Một hệ thống tốt vẫn có thể thất bại nếu đưa vào sai cách: người dùng không được đào tạo, dữ liệu chuyển đổi lỗi, chuyển đổi một lần gây gián đoạn. Giai đoạn triển khai biến hệ thống "đã kiểm thử" thành hệ thống **được dùng thực sự**.

## 3. Khái niệm cốt lõi
**Triển khai** là giai đoạn **chuyển hệ thống từ môi trường phát triển sang môi trường vận hành thực tế**, cùng với chuyển đổi dữ liệu, đào tạo người dùng và thay đổi cách tổ chức làm việc.

**Chuyển đổi (Conversion / Cutover)** là việc chuyển từ cách làm cũ sang hệ thống mới.

## 4. Nguyên lý hoạt động
Các hoạt động chính:
1. **Lập kế hoạch chuyển đổi:** chiến lược, lịch, kế hoạch quay lui (rollback).
2. **Chuẩn bị hạ tầng** vận hành theo kiến trúc triển khai.
3. **Chuyển đổi/nạp dữ liệu.**
4. **Đào tạo** người dùng và đội vận hành.
5. **Đưa vào hoạt động (go-live).**
6. **Hỗ trợ sau go-live** và đánh giá sau triển khai (post-implementation review).

## 5. Phân loại: chiến lược chuyển đổi
| Chiến lược | Cách làm | Rủi ro | Chi phí |
|---|---|---|---|
| **Trực tiếp (Direct / Big bang)** | Tắt cũ, bật mới cùng lúc | Cao | Thấp |
| **Song song (Parallel)** | Chạy cả cũ và mới, so sánh kết quả | Thấp | Cao (làm hai lần) |
| **Thí điểm (Pilot)** | Một nhóm dùng trước, sau đó mở rộng | Trung bình–thấp | Trung bình |
| **Theo giai đoạn (Phased)** | Đưa từng phần chức năng vào lần lượt | Trung bình–thấp | Trung bình |

Có thể kết hợp: thí điểm **và** theo giai đoạn.

**Kỹ thuật triển khai hiện đại [Mở rộng]:**
- **Blue-green:** hai môi trường giống nhau, chuyển lưu lượng tức thì, quay lui dễ.
- **Canary release:** đưa phiên bản mới cho một phần nhỏ lưu lượng trước.
- **Feature flag:** bật/tắt chức năng mà không triển khai lại.

## 6. Minh họa: kế hoạch triển khai BankAssist
BankAssist kết hợp **theo giai đoạn + thí điểm**:
| Đợt | Chức năng | Đối tượng | Điều kiện mở rộng |
|---|---|---|---|
| 1 | Hỏi đáp tri thức (FR-01…03), chuyển giao (FR-12), đánh giá (FR-14), cổng tri thức (FR-15); nhật ký kiểm toán (FR-13) có từ đợt này và mở rộng theo từng đợt | 5% khách | Tỷ lệ trả lời đúng ≥ 85%, không sự cố lộ dữ liệu |
| 2 | + Tra cứu số dư, lịch sử giao dịch (FR-04, FR-05), khóa thẻ (FR-10) | 20% khách | Thời gian phản hồi đạt NFR-01 |
| 3 | + Chuyển tiền, OTP, kiểm tra rủi ro, mở khóa thẻ, danh bạ (FR-06…FR-09, FR-11, FR-16) | 100% | Không sự cố an toàn giao dịch trong 4 tuần |

Lý do: khóa thẻ (không cần OTP theo RULE-05, giá trị cao, rủi ro tài chính thấp) được bật sớm; các chức năng cần OTP và kiểm tra rủi ro được bật sau cùng, khi các phần khác đã ổn định. Mọi chức năng đều có feature flag để tắt ngay nếu có sự cố, và khách luôn có thể gọi tổng đài (kênh cũ vẫn chạy song song).

**Quản lý thay đổi tổ chức:** đào tạo CSKH xử lý cuộc chuyển giao có kèm tóm tắt; truyền thông rằng BankAssist giảm việc lặp lại chứ không thay thế nhân viên; đào tạo đội biên tập tri thức (EX-03).

## 7. Ứng dụng
- Kế hoạch triển khai dựa trên [kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md).
- Tiêu chí mở rộng là **chỉ số đo được**, liên kết với BR và NFR.
- Đánh giá sau triển khai kiểm tra lợi ích kỳ vọng ở [giai đoạn lập kế hoạch](02-lap-ke-hoach-kha-thi.md) có đạt không.

## 8. So sánh
| | Kiểm thử chấp nhận | Thí điểm |
|---|---|---|
| Môi trường | Môi trường kiểm thử | Môi trường thật |
| Người dùng | Đại diện được chọn | Khách hàng thật |
| Mục đích | Xác nhận trước khi phát hành | Học từ sử dụng thật, giới hạn rủi ro |

## 9. Lỗi tư duy phổ biến
- **Triển khai chỉ là việc kỹ thuật** – bỏ qua đào tạo và thay đổi tổ chức.
- **Không có kế hoạch quay lui.**
- **Chọn chuyển đổi trực tiếp cho hệ thống rủi ro cao** vì tiết kiệm.
- **Không đánh giá sau triển khai**, không biết lợi ích có đạt.

## 10. Tóm tắt
- Triển khai đưa hệ thống vào vận hành thực tế: hạ tầng, dữ liệu, đào tạo, go-live, hỗ trợ.
- Bốn chiến lược chuyển đổi: trực tiếp, song song, thí điểm, theo giai đoạn – đánh đổi rủi ro và chi phí.
- Quản lý thay đổi tổ chức quan trọng ngang kỹ thuật.

**Kỹ năng thực hành cần đạt:** chọn chiến lược chuyển đổi cho một hệ thống và lập bảng đợt triển khai với tiêu chí mở rộng đo được.

## 11. Kiến thức liên quan
- Tiếp theo: [Bảo trì](08-bao-tri.md).
- [Kiến trúc triển khai](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md), [Incremental](../C2-mo-hinh-phat-trien/03-incremental.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 13; Kendall & Kendall (2019) ch. 16.

---
[⬅️ Kiểm thử](06-kiem-thu.md) · [➡️ Bảo trì](08-bao-tri.md)
