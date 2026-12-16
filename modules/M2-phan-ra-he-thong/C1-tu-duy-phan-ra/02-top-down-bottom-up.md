# Từ trên xuống và từ dưới lên (Top-down and Bottom-up)

> **M2 · Chương 1 · Khái niệm 2/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Hệ thống con](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/02-he-thong-con-subsystem.md)
> [⬅️ Giải quyết vấn đề](01-giai-quyet-van-de.md) · [➡️ Trừu tượng hóa](03-truu-tuong-hoa-abstraction.md)

## 1. Mục tiêu học tập
- Mô tả hai hướng tiếp cận: đi từ tổng thể xuống chi tiết và từ chi tiết lên tổng thể.
- Nêu ưu, nhược điểm và tình huống phù hợp của mỗi hướng.
- Kết hợp hai hướng (middle-out / hybrid) trong một dự án thực tế.

## 2. Bối cảnh
Trong thập niên 1970, **lập trình có cấu trúc** của Niklaus Wirth ("stepwise refinement" – tinh chỉnh từng bước, 1971) và Harlan Mills đề xuất giải bài toán bằng cách bắt đầu từ mục tiêu tổng thể rồi chi tiết hóa dần. Cùng lúc, những người làm với hệ thống có sẵn nhận ra họ thường phải **bắt đầu từ những gì đang tồn tại** – báo cáo, biểu mẫu, dữ liệu – rồi tổng hợp lên. Hai hướng này đến nay vẫn là hai cách cơ bản để tổ chức việc phân tích.

## 3. Khái niệm cốt lõi
- **Từ trên xuống (Top-down):** bắt đầu từ **tổng thể và mục đích**, chia dần thành các phần nhỏ hơn, chi tiết hơn, đến khi đủ cụ thể.
- **Từ dưới lên (Bottom-up):** bắt đầu từ **các chi tiết cụ thể** (dữ liệu, biểu mẫu, chức năng nhỏ, thành phần có sẵn), **nhóm và tổng hợp** dần lên thành cấu trúc lớn hơn.

**Hình ảnh trực giác:** viết một cuốn sách top-down là lập mục lục trước rồi viết từng chương. Bottom-up là viết nhiều bài ngắn trước rồi gom thành chương, thành sách.

**Mô hình tư duy:** top-down là **cái cây mọc ngược từ gốc** (gốc là mục đích); bottom-up là **xếp gạch thành tường, tường thành nhà**.

## 4. Nguyên lý hoạt động
**Top-down:**
1. Xác định mục đích và phạm vi tổng thể.
2. Chia thành 5–9 phần cấp 1.
3. Với mỗi phần, lặp lại bước 2 cho đến khi đạt mức chi tiết cần thiết.
4. Kiểm tra: các phần con có đủ để tạo nên phần cha không?

**Bottom-up:**
1. Thu thập các chi tiết: chức năng nhỏ, trường dữ liệu, biểu mẫu, câu hỏi khách hay hỏi.
2. Nhóm các chi tiết giống nhau (kỹ thuật **phân nhóm sở thích – affinity grouping**).
3. Đặt tên cho mỗi nhóm; nhóm các nhóm thành cấp cao hơn.
4. Kiểm tra: cấu trúc vừa nổi lên có phục vụ mục đích không?

**Kết hợp (Middle-out / Hybrid):** thực tế thường đi **cả hai chiều rồi gặp nhau ở giữa**: top-down để có khung, bottom-up để kiểm tra khung không bỏ sót chi tiết thực tế.

## 5. Phân loại
| | Top-down | Bottom-up | Kết hợp |
|---|---|---|---|
| Xuất phát | Mục đích, tổng thể | Chi tiết, thứ có sẵn | Cả hai |
| Mạnh khi | Hệ thống mới, mục tiêu rõ | Hệ thống cũ cần hiểu lại; nhiều dữ liệu thực tế | Hầu hết dự án thật |
| Rủi ro | Khung đẹp nhưng xa thực tế, bỏ sót chi tiết khó | Lạc trong chi tiết, cấu trúc lộn xộn, thiếu mục đích | Tốn công hơn |
| Kỹ thuật đi kèm | Phân rã chức năng, FDD | Affinity diagram, phân tích tài liệu | Cả hai |

## 6. Minh họa: phân rã BankAssist bằng hai hướng
**Top-down:** từ mục đích "giải quyết yêu cầu lặp lại" → 6 hệ thống con (xem [case study](../../../case-study/bankassist.md) mục 6) → các chức năng con.

**Bottom-up:** nhà phân tích lấy mẫu 500 cuộc gọi tổng đài, ghi lại nội dung:
| Câu khách nói | Nhóm |
|---|---|
| "Tài khoản tôi còn bao nhiêu?" | Tra cứu tài khoản |
| "Sao tôi bị trừ 11.000đ?" | Tra cứu giao dịch → hóa ra cần **giải thích phí** (tri thức) |
| "Tôi mất thẻ!" | Thẻ – khẩn cấp |
| "Lãi suất tiết kiệm 6 tháng?" | Tri thức sản phẩm |
| "Chuyển giúp tôi 2 triệu" | Giao dịch |

**Gặp nhau ở giữa:** bottom-up phát hiện một nhu cầu mà top-down bỏ sót: khách tra giao dịch thường để **hỏi vì sao bị trừ phí**. Vì vậy, tra cứu giao dịch (4.1) cần kết nối với tri thức về biểu phí (3.2). Top-down cho khung, bottom-up cho sự thật.

```mermaid
flowchart TB
    subgraph TD["Top-down: từ mục đích"]
        M["Mục đích BankAssist"] --> H1["Tri thức"]
        M --> H2["Giao dịch"]
    end
    subgraph BU["Bottom-up: từ dữ liệu cuộc gọi"]
        C1["'Sao bị trừ 11.000đ?'"] --> G1["Nhóm: giải thích phí"]
        C2["'Lãi suất 6 tháng?'"] --> G2["Nhóm: hỏi sản phẩm"]
    end
    G1 -.->|"gặp nhau"| H1
    G2 -.->|"gặp nhau"| H1
```
**Cách đọc:** hai khung là hai hướng; mũi tên nét đứt cho thấy các nhóm nổi lên từ dữ liệu được ghép vào khung top-down, và có nhóm ("giải thích phí") làm khung phải bổ sung.

## 7. Ứng dụng
- **Hệ thống mới hoàn toàn:** bắt đầu top-down.
- **Thay thế hệ thống cũ:** bắt đầu bottom-up từ màn hình, báo cáo, dữ liệu cũ để không bỏ sót chức năng ngầm.
- **Thu thập yêu cầu:** workshop dùng affinity grouping là bottom-up; FDD là top-down.
- **Thiết kế phần mềm:** top-down để chia module; bottom-up để tận dụng thư viện, dịch vụ có sẵn.

## 8. So sánh
| | Top-down | Phân rã (decomposition) |
|---|---|---|
| Quan hệ | Là **hướng đi** | Là **hành động** chia nhỏ |
| Ghi chú | Top-down **dùng** phân rã; bottom-up dùng **tổng hợp (composition)** | |

## 9. Lỗi tư duy phổ biến
- **Chỉ top-down cho hệ thống thay thế hệ thống cũ**, rồi phát hiện muộn các chức năng ẩn mà người dùng phụ thuộc.
- **Chỉ bottom-up**, kết quả là danh sách tính năng khổng lồ không có cấu trúc và không có ưu tiên.
- **Top-down quá sâu mà không kiểm chứng**, tạo ra cây chức năng "trên giấy".

## 10. Tóm tắt
- **Top-down:** mục đích → chi tiết. **Bottom-up:** chi tiết → cấu trúc.
- Mỗi hướng có điểm mù; dự án thật nên **kết hợp và gặp nhau ở giữa**.

**Kỹ năng thực hành cần đạt:** dựng khung top-down cho một hệ thống, rồi dùng một mẫu dữ liệu thực để kiểm tra và bổ sung khung.

## 11. Kiến thức liên quan
- Tiếp theo: [Trừu tượng hóa và mức chi tiết](03-truu-tuong-hoa-abstraction.md).
- [Phân rã chức năng và phân cấp](04-phan-ra-chuc-nang-phan-cap.md), [FDD](../C2-ky-thuat-phan-ra/03-fdd.md).
- [Hội thảo (workshop)](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/03-hoi-thao-workshop.md), [Phân tích tài liệu](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/06-phan-tich-tai-lieu.md).
- Nguồn: Wirth (1971); Sommerville (2015).

---
[⬅️ Giải quyết vấn đề](01-giai-quyet-van-de.md) · [➡️ Trừu tượng hóa](03-truu-tuong-hoa-abstraction.md)
