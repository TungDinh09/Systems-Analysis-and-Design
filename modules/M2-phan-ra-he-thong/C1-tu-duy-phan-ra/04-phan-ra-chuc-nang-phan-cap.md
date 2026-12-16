# Phân rã chức năng và phân rã phân cấp (Functional and Hierarchical Decomposition)

> **M2 · Chương 1 · Khái niệm 4/9** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Top-down](02-top-down-bottom-up.md), [Trừu tượng hóa](03-truu-tuong-hoa-abstraction.md)
> [⬅️ Trừu tượng hóa](03-truu-tuong-hoa-abstraction.md) · [➡️ Tách biệt mối quan tâm](05-tach-biet-moi-quan-tam.md)

## 1. Mục tiêu học tập
- Định nghĩa phân rã, phân rã phân cấp và phân rã chức năng.
- Áp dụng các quy tắc đặt tên và quy tắc dừng khi phân rã chức năng.
- Kiểm tra một cây phân rã theo các tiêu chí: đủ, không chồng lấn, cân đối.
- Phân biệt phân rã chức năng với phân rã theo dữ liệu, theo đối tượng, theo công việc.

## 2. Bối cảnh
Phân rã (decomposition) là kỹ thuật cổ nhất để đối phó với độ phức tạp: "chia để trị" (divide and conquer). Trong SA&D, trường phái **phân tích có cấu trúc** (Structured Analysis – DeMarco, Yourdon, Gane & Sarson, thập niên 1970) lấy **phân rã chức năng** làm xương sống: mọi hệ thống được hiểu là một chức năng lớn, chia thành các chức năng nhỏ dần.

## 3. Khái niệm cốt lõi
- **Phân rã (Decomposition):** chia một thứ phức tạp thành các phần nhỏ hơn, dễ hiểu và dễ xử lý hơn.
- **Phân rã phân cấp (Hierarchical decomposition):** phân rã lặp lại nhiều tầng, tạo thành **cây cha – con**. Mỗi nút cha bằng tổng các nút con của nó.
- **Phân rã chức năng (Functional decomposition):** phân rã phân cấp mà **tiêu chí chia là chức năng** – tức là "hệ thống **làm** gì". Mỗi nút là một chức năng, đặt tên bằng **động từ + danh từ**.

Như vậy: phân rã chức năng là **một dạng** phân rã phân cấp. Phân rã phân cấp còn có thể theo tổ chức, theo dữ liệu, theo sản phẩm, theo công việc.

**Hình ảnh trực giác:** "Nấu bữa tối" → "Chuẩn bị nguyên liệu", "Nấu món chính", "Nấu canh", "Dọn bàn". "Nấu món chính" → "Ướp thịt", "Rán thịt"… Mỗi tầng trả lời "để làm việc cha, cần làm những việc con nào?".

## 4. Nguyên lý hoạt động
**Quy tắc đặt tên:** chức năng = **động từ + tân ngữ** ("Xác thực OTP", "Tra cứu số dư"). Tránh danh từ thuần ("OTP", "Số dư") vì chúng mô tả dữ liệu, không mô tả việc.

**Quy tắc 100% (100% rule):** tổng các nút con phải bao trùm **đúng 100%** phạm vi của nút cha – không thiếu, không thừa. Quy tắc này xuất phát từ quản lý dự án (WBS) nhưng áp dụng cho mọi phân rã phân cấp.

**Quy tắc độc lập:** các nút anh em **không chồng lấn** trách nhiệm.

**Quy tắc cân đối:** các nhánh ở cùng tầng nên có mức chi tiết tương đương.

**Quy tắc dừng** – dừng phân rã một nhánh khi chức năng:
- Có thể mô tả đầy đủ bằng một đoạn văn ngắn hoặc một quy tắc nghiệp vụ;
- Có một đầu vào và một đầu ra rõ ràng (mô tả được bằng [IPO](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/07-ipo.md));
- Được thực hiện bởi một vai trò, tại một thời điểm;
- Chia tiếp chỉ ra các bước thao tác (bấm nút, nhập ô) – đó là mức thiết kế giao diện, không còn là chức năng.

**Kích thước gợi ý:** 3–9 nút con mỗi cha; độ sâu 3–4 tầng là đủ cho hầu hết hệ thống nghiệp vụ.

## 5. Phân loại các tiêu chí phân rã
| Tiêu chí | Câu hỏi | Kết quả | Dùng ở |
|---|---|---|---|
| **Chức năng** | Hệ thống làm gì? | Cây chức năng (FDD) | Phân tích có cấu trúc |
| **Dữ liệu** | Hệ thống quản lý dữ liệu gì? | Nhóm thực thể (subject area) | Mô hình dữ liệu |
| **Đối tượng / miền** | Có những khái niệm nghiệp vụ nào, mỗi khái niệm có trách nhiệm gì? | Các lớp, gói, miền (domain) | Hướng đối tượng, thiết kế hướng miền |
| **Công việc dự án** | Cần làm gì để giao sản phẩm? | WBS | Quản lý dự án |
| **Tổ chức** | Ai chịu trách nhiệm? | Sơ đồ tổ chức | Phân tích bên liên quan |

## 6. Minh họa: phân rã chức năng nhánh "4 Giao dịch"
```mermaid
flowchart TB
    G["4 Giao dịch"]
    G --> G1["4.1 Tra cứu tài khoản"]
    G --> G2["4.2 Chuyển tiền"]
    G --> G3["4.3 Quản lý thẻ"]
    G --> G4["4.4 Xác thực OTP"]
    G --> G5["4.5 Kiểm tra rủi ro"]
    G --> G6["4.6 Quản lý danh bạ người nhận"]
    G2 --> G21["4.2.1 Xác định người nhận"]
    G2 --> G22["4.2.2 Kiểm tra số dư và hạn mức"]
    G2 --> G23["4.2.3 Gửi lệnh chuyển"]
    G2 --> G24["4.2.4 Thông báo kết quả"]
```
**Cách đọc:** mũi tên là "gồm có". Mã số phân cấp (4 → 4.2 → 4.2.1) cho biết vị trí trong cây và giúp truy vết sang các mô hình khác (ví dụ process P5 trong DFD).

**Kiểm tra quy tắc 100%** cho 4.2 Chuyển tiền: để chuyển tiền cần xác định người nhận, kiểm tra số dư/hạn mức, gửi lệnh, thông báo. Còn kiểm tra rủi ro và OTP? Chúng nằm ở 4.5 và 4.4 vì được **dùng chung** với chức năng khác (OTP còn dùng cho mở khóa thẻ). Đây là quyết định có chủ đích để tránh chồng lấn, và phải được ghi chú.

**Kiểm tra quy tắc dừng:** 4.2.2 "Kiểm tra số dư và hạn mức" có một đầu vào (số tiền, tài khoản), một đầu ra (đạt/không đạt), một quy tắc – dừng ở đây là hợp lý.

## 7. Ứng dụng
- **Xác định phạm vi:** cây chức năng là danh sách đầy đủ "hệ thống phải làm gì" – nền của danh sách [yêu cầu chức năng](../../M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/04-yeu-cau-chuc-nang.md).
- **Ước lượng:** các nút lá là đơn vị để ước lượng công sức.
- **Đầu vào cho DFD:** các nút cấp 1 thường trở thành process ở DFD mức 0.
- **Đầu vào cho kiến trúc chức năng:** nhóm nút thành khối kiến trúc ([M8](../../M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md)).

## 8. So sánh
| | Phân rã chức năng | Phân rã hướng đối tượng |
|---|---|---|
| Đơn vị | Chức năng (động từ) | Đối tượng/khái niệm (danh từ) có dữ liệu và hành vi |
| Câu hỏi | Hệ thống làm gì? | Hệ thống gồm khái niệm nào, mỗi khái niệm chịu trách nhiệm gì? |
| Điểm mạnh | Dễ hiểu với người nghiệp vụ; tốt cho phạm vi | Dữ liệu và hành vi đi cùng nhau; ổn định hơn khi chức năng thay đổi |
| Điểm yếu | Dữ liệu dùng chung bị phân tán qua nhiều chức năng | Khó hiểu hơn với người không chuyên |

## 9. Lỗi tư duy phổ biến
- **Đặt tên bằng danh từ** ("Khách hàng", "Thẻ") – đó là dữ liệu, không phải chức năng.
- **Phân rã theo thứ tự thời gian**, biến cây thành các bước tuần tự. Cây chức năng không có thứ tự; thứ tự thuộc về flowchart, activity diagram.
- **Vi phạm quy tắc 100%:** nút con thiếu (chức năng ngầm bị bỏ sót) hoặc thừa (chức năng ngoài phạm vi lọt vào).
- **Lẫn cấu trúc tổ chức vào cây chức năng:** "Phòng CNTT", "Phòng Rủi ro" không phải chức năng.

## 10. Tóm tắt
- **Phân rã phân cấp:** chia nhiều tầng thành cây cha – con. **Phân rã chức năng:** phân rã phân cấp theo tiêu chí "làm gì".
- Quy tắc: **động từ + danh từ**, **100%**, **không chồng lấn**, **cân đối**, **dừng khi mô tả được bằng một IPO**.
- Còn có phân rã theo dữ liệu, đối tượng, công việc, tổ chức.

**Kỹ năng thực hành cần đạt:** phân rã một hệ thống thành cây chức năng 3 tầng, đánh mã số, và tự kiểm tra bằng quy tắc 100% và quy tắc dừng.

## 11. Kiến thức liên quan
- Tiếp theo: [Tách biệt mối quan tâm](05-tach-biet-moi-quan-tam.md).
- [Sơ đồ phân rã chức năng (FDD)](../C2-ky-thuat-phan-ra/03-fdd.md), [WBS](../C2-ky-thuat-phan-ra/05-wbs.md).
- [Phân mức DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md).
- Nguồn: DeMarco (1978); Yourdon (1989); PMI, *Practice Standard for WBS*.

---
[⬅️ Trừu tượng hóa](03-truu-tuong-hoa-abstraction.md) · [➡️ Tách biệt mối quan tâm](05-tach-biet-moi-quan-tam.md)
