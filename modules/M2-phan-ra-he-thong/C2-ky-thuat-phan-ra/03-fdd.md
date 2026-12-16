# Sơ đồ phân rã chức năng (Functional Decomposition Diagram, FDD)

> **M2 · Chương 2 · Khái niệm 3/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân rã chức năng và phân cấp](../C1-tu-duy-phan-ra/04-phan-ra-chuc-nang-phan-cap.md)
> [⬅️ Sơ đồ ngữ cảnh](02-context-diagram.md) · [➡️ Hierarchy Chart](04-hierarchy-chart.md)

> **Lưu ý viết tắt:** trong giáo trình, **FDD = Functional Decomposition Diagram**. Đừng nhầm với **Feature-Driven Development** – một phương pháp phát triển Agile cũng viết tắt FDD.

## 1. Mục tiêu học tập
- Vẽ FDD đúng quy ước: cây chức năng, mã số phân cấp, tên động từ + danh từ.
- Kiểm tra FDD bằng quy tắc 100%, không chồng lấn, quy tắc dừng.
- Truy vết từ FDD sang yêu cầu chức năng, DFD và kiến trúc.

## 2. Bối cảnh
Kết quả của phân rã chức năng cần được thể hiện sao cho mọi người – nghiệp vụ lẫn kỹ thuật – cùng thấy **toàn bộ những gì hệ thống phải làm** trên một trang. FDD là sơ đồ phổ biến nhất cho việc này, đặc biệt trong các dự án theo trường phái phân tích có cấu trúc và trong các giáo trình SA&D ở nhiều nước.

## 3. Khái niệm cốt lõi
**Sơ đồ phân rã chức năng (FDD)** là sơ đồ **dạng cây** thể hiện **các chức năng của hệ thống** được chia từ tổng quát (gốc) đến chi tiết (lá). Quan hệ cha – con nghĩa là "**chức năng cha gồm các chức năng con**".

**Đặc điểm:**
- Gốc là tên hệ thống (hoặc chức năng tổng thể).
- Mỗi nút là một chức năng, tên dạng **động từ + danh từ**.
- Mỗi nút có **mã số phân cấp** (1, 1.1, 1.1.1).
- **Không** có thứ tự thời gian, không có điều kiện, không có luồng dữ liệu.

## 4. Nguyên lý hoạt động
Các bước xây FDD:
1. Đặt gốc là hệ thống, ghi mục đích (từ [câu mô tả hệ thống](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/01-he-thong-system.md)).
2. Xác định 5–9 chức năng cấp 1 (top-down), đối chiếu với danh sách yêu cầu thu thập được (bottom-up).
3. Chia tiếp từng chức năng cấp 1; dừng theo [quy tắc dừng](../C1-tu-duy-phan-ra/04-phan-ra-chuc-nang-phan-cap.md).
4. Kiểm tra: quy tắc 100% ở mỗi nút cha; không chồng lấn giữa anh em; các nhánh cân đối.
5. Đánh mã số, ghi chú các chức năng **dùng chung** (được nhiều nhánh sử dụng).

**Ký hiệu:** không có chuẩn quốc tế bắt buộc. Quy ước phổ biến: hình chữ nhật cho chức năng, đường nối thẳng hoặc gấp khúc từ cha xuống con, sắp xếp theo tầng từ trên xuống.

## 5. Phân loại
| Dạng trình bày | Khi dùng |
|---|---|
| **Cây dọc** (gốc trên cùng) | Ít tầng, ít nút – dễ đọc nhất |
| **Cây ngang / dạng thụt lề** (outline) | Nhiều nút, đưa vào tài liệu văn bản |
| **FDD kèm ánh xạ** (thêm cột yêu cầu, process DFD) | Khi dùng làm bảng truy vết |

## 6. Minh họa: FDD của BankAssist (cấp 1 và 2)
```mermaid
flowchart TB
    R["0 BankAssist"]
    R --> F1["1 Quản lý hội thoại"]
    R --> F2["2 Hiểu ngôn ngữ"]
    R --> F3["3 Tri thức"]
    R --> F4["4 Giao dịch"]
    R --> F5["5 Chuyển giao"]
    R --> F6["6 Giám sát"]
    F1 --> F11["1.1 Tiếp nhận tin nhắn"]
    F1 --> F12["1.2 Quản lý phiên"]
    F1 --> F13["1.3 Soạn và gửi phản hồi"]
    F2 --> F21["2.1 Nhận diện ý định"]
    F2 --> F22["2.2 Trích xuất tham số"]
    F2 --> F23["2.3 Che dữ liệu nhạy cảm"]
    F3 --> F31["3.1 Tìm kiếm tài liệu"]
    F3 --> F32["3.2 Sinh câu trả lời có trích nguồn"]
    F3 --> F33["3.3 Quản lý kho tri thức"]
    F4 --> F41["4.1 Tra cứu tài khoản"]
    F4 --> F42["4.2 Chuyển tiền"]
    F4 --> F43["4.3 Quản lý thẻ"]
    F4 --> F44["4.4 Xác thực OTP"]
    F4 --> F45["4.5 Kiểm tra rủi ro"]
    F4 --> F46["4.6 Quản lý danh bạ"]
    F5 --> F51["5.1 Tóm tắt hội thoại"]
    F5 --> F52["5.2 Định tuyến sang tổng đài"]
    F6 --> F61["6.1 Ghi nhật ký kiểm toán"]
    F6 --> F62["6.2 Thu thập đánh giá"]
    F6 --> F63["6.3 Báo cáo chỉ số"]
```
**Cách đọc:** đường nối từ cha xuống con nghĩa là "gồm có". Mã số trùng khớp với mục 6 của [case study](../../../case-study/bankassist.md). Sơ đồ không cho biết chức năng nào chạy trước.

**Truy vết sang mô hình khác:**
| Nút FDD | Yêu cầu | Process DFD | Use case |
|---|---|---|---|
| 3.2 | FR-03 | P3 | UC-01 |
| 4.2 | FR-06, FR-07 | P5 | UC-04 |
| 4.4 | FR-08 | P5 | UC-10 |
| 5.1, 5.2 | FR-12 | P6 | UC-07 |

**Ghi chú chức năng dùng chung:** 2.3 Che dữ liệu nhạy cảm được 3.2 và 5.1 sử dụng (vì cả hai đều gọi LLM); 4.4 Xác thực OTP được 4.2 và 4.3 (mở khóa thẻ) sử dụng.

## 7. Ứng dụng
- **Thống nhất phạm vi chức năng** với bên liên quan (dễ đọc hơn danh sách yêu cầu dài).
- **Kiểm tra độ đầy đủ** của yêu cầu: mỗi lá phải có ít nhất một FR; mỗi FR phải gắn với một lá.
- **Lập kế hoạch phát hành:** chọn nhánh cho từng giai đoạn.
- **Đầu vào cho DFD mức 0** (nút cấp 1 → process) và **kiến trúc chức năng**.

## 8. So sánh
| | FDD | DFD | Flowchart |
|---|---|---|---|
| Cấu trúc | Cây | Mạng | Chuỗi có rẽ nhánh |
| Quan hệ | "Gồm có" | "Gửi dữ liệu cho" | "Tiếp theo là" |
| Thời gian | Không | Không | Có |
| Câu hỏi | Hệ thống làm những gì? | Dữ liệu đi đâu? | Theo trình tự nào? |

So sánh với WBS ở [chương WBS](05-wbs.md).

## 9. Lỗi tư duy phổ biến
- **Vẽ FDD như flowchart**: các nút con xếp theo thứ tự thực hiện, có mũi tên ngang nối chúng.
- **Nút là danh từ** ("Thẻ", "OTP").
- **Lẫn công việc dự án vào FDD** ("Thiết kế CSDL", "Kiểm thử") – đó là WBS.
- **Một chức năng xuất hiện ở hai nhánh** mà không ghi chú là dùng chung.

## 10. Tóm tắt
- FDD = **cây chức năng**, cha "gồm" con, tên động từ + danh từ, có mã số phân cấp.
- Không có thời gian, điều kiện, dữ liệu.
- Là xương sống để truy vết sang FR, DFD, use case, kiến trúc.

**Kỹ năng thực hành cần đạt:** vẽ FDD ba cấp có mã số và bảng truy vết sang yêu cầu chức năng.

## 11. Kiến thức liên quan
- Tiếp theo: [Hierarchy Chart](04-hierarchy-chart.md), [WBS](05-wbs.md).
- [Yêu cầu chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/04-yeu-cau-chuc-nang.md).
- [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md), [Kiến trúc chức năng](../../M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md).
- Nguồn: Dennis, Wixom & Roth (2018); Valacich & George (2020).

---
[⬅️ Sơ đồ ngữ cảnh](02-context-diagram.md) · [➡️ Hierarchy Chart](04-hierarchy-chart.md)
