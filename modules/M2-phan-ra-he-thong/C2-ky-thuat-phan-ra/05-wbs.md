# Cấu trúc phân chia công việc (Work Breakdown Structure, WBS)

> **M2 · Chương 2 · Khái niệm 5/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [FDD](03-fdd.md)
> [⬅️ Hierarchy Chart](04-hierarchy-chart.md) · [➡️ Module 3](../../M3-sdlc/README.md)

## 1. Mục tiêu học tập
- Định nghĩa WBS và phân biệt rõ với FDD.
- Áp dụng quy tắc 100% và khái niệm gói công việc (work package).
- Xây WBS cho dự án BankAssist dựa trên FDD.

## 2. Bối cảnh
FDD trả lời "**hệ thống làm gì**". Nhưng người quản lý dự án cần biết "**đội dự án phải làm gì** để giao được hệ thống đó" – bao gồm cả những việc không phải chức năng: phân tích, thiết kế, kiểm thử, đào tạo, chuyển đổi dữ liệu, quản lý dự án. WBS là công cụ chuẩn của quản lý dự án (Viện Quản lý Dự án PMI – PMBOK Guide) cho câu hỏi này.

## 3. Khái niệm cốt lõi
**Cấu trúc phân chia công việc (Work Breakdown Structure, WBS)** là **phân rã phân cấp hướng sản phẩm bàn giao (deliverable-oriented)** của **toàn bộ phạm vi công việc** mà đội dự án phải thực hiện để đạt mục tiêu dự án và tạo ra các sản phẩm bàn giao.

- **Sản phẩm bàn giao (Deliverable):** kết quả cụ thể, kiểm chứng được (tài liệu yêu cầu, module phần mềm, bộ test, tài liệu đào tạo).
- **Gói công việc (Work package):** nút lá của WBS – đủ nhỏ để **ước lượng chi phí, thời gian và giao cho một người/nhóm**.

**Hình ảnh trực giác:** FDD của một ngôi nhà là "nhà có phòng ngủ, bếp, phòng tắm" (nhà **làm được gì**). WBS là "đổ móng, xây tường, lắp điện, lắp nước, sơn, nghiệm thu" (thợ **phải làm gì**).

## 4. Nguyên lý hoạt động
**Quy tắc 100% (100% rule):** WBS bao gồm **100% công việc** của dự án – không thiếu việc nào, và không có việc nào ngoài phạm vi. Ở mỗi tầng, tổng các nút con bằng 100% nút cha.

**Tiêu chí gói công việc:** thường theo quy tắc kinh nghiệm "8/80": mỗi gói khoảng 8–80 giờ công; có kết quả kiểm chứng được; có một người chịu trách nhiệm.

**Tổ chức cấp 2** thường theo một trong hai cách:
- Theo **sản phẩm/chức năng** (mỗi hệ thống con một nhánh) – lúc này WBS dùng FDD làm khung.
- Theo **giai đoạn SDLC** (phân tích, thiết kế, xây dựng, kiểm thử, triển khai).

**Từ điển WBS (WBS dictionary):** tài liệu mô tả từng gói: phạm vi, sản phẩm, tiêu chí hoàn thành, người phụ trách, ước lượng.

## 5. Phân loại
| Kiểu WBS | Cấp 2 là | Ưu | Nhược |
|---|---|---|---|
| Theo sản phẩm | Các hệ thống con / sản phẩm | Truy vết tốt với FDD, kiến trúc | Việc chung (quản lý, đào tạo) cần nhánh riêng |
| Theo giai đoạn | Các giai đoạn SDLC | Hợp với Waterfall | Khó thấy tiến độ của từng chức năng |
| Kết hợp | Sản phẩm, trong mỗi sản phẩm là giai đoạn | Cân bằng | Phức tạp hơn |

## 6. Minh họa: WBS dự án BankAssist (theo sản phẩm, rút gọn)
```mermaid
flowchart TB
    P["Dự án BankAssist"]
    P --> W1["1 Quản lý dự án"]
    P --> W2["2 Phân tích và thiết kế"]
    P --> W3["3 Assistant Backend"]
    P --> W4["4 Transaction Service"]
    P --> W5["5 Kho tri thức và cổng quản trị"]
    P --> W6["6 Tích hợp hệ thống ngoài"]
    P --> W7["7 Kiểm thử hệ thống và an ninh"]
    P --> W8["8 Triển khai và chuyển giao"]
    W2 --> W21["2.1 Tài liệu yêu cầu"]
    W2 --> W22["2.2 Mô hình quy trình và dữ liệu"]
    W2 --> W23["2.3 Tài liệu kiến trúc"]
    W6 --> W61["6.1 Tích hợp Core Banking"]
    W6 --> W62["6.2 Tích hợp cổng OTP"]
    W6 --> W63["6.3 Tích hợp nhà cung cấp LLM"]
    W8 --> W81["8.1 Đào tạo nhân viên CSKH"]
    W8 --> W82["8.2 Nạp tài liệu tri thức ban đầu"]
    W8 --> W83["8.3 Ra mắt thí điểm"]
```
**Cách đọc:** cây công việc; mỗi nút là một **sản phẩm bàn giao** (danh từ), không phải chức năng của hệ thống. Các nhánh 1, 2, 7, 8 **không có** trong FDD – chúng là công việc dự án, không phải việc hệ thống làm.

**Đối chiếu với FDD:** chức năng "4.4 Xác thực OTP" (FDD) được hiện thực trong gói WBS "4 Transaction Service" và "6.2 Tích hợp cổng OTP". Một chức năng có thể cần nhiều gói công việc; một gói có thể phục vụ nhiều chức năng.

## 7. Ứng dụng
- **Ước lượng và lập ngân sách** từ dưới lên (cộng các gói).
- **Lập lịch:** gói công việc trở thành công việc trong biểu đồ Gantt.
- **Phân công và theo dõi:** mỗi gói một chủ.
- **Kiểm soát phạm vi:** công việc không có trong WBS là công việc ngoài phạm vi.

## 8. So sánh
| | FDD | WBS |
|---|---|---|
| Chia cái gì | **Chức năng của hệ thống** | **Công việc của dự án** |
| Câu hỏi | Hệ thống làm gì? | Đội phải làm (giao) gì? |
| Tên nút | Động từ + danh từ ("Xác thực OTP") | Danh từ – sản phẩm bàn giao ("Tài liệu yêu cầu") |
| Có việc quản lý, kiểm thử, đào tạo? | Không | **Có** |
| Tồn tại sau dự án? | Có – hệ thống vẫn làm các chức năng đó | Không – dự án kết thúc thì WBS hoàn thành |
| Người dùng chính | Phân tích viên, kiến trúc sư | Quản lý dự án |
| Thuộc | SA&D | Quản lý dự án (PMBOK) |

## 9. Lỗi tư duy phổ biến
- **Dùng FDD làm WBS**, quên toàn bộ công việc không phải chức năng (kiểm thử, đào tạo, chuyển đổi dữ liệu) – dự án bị ước lượng thiếu nghiêm trọng.
- **Đưa chức năng vào WBS dưới dạng động từ** ("Xác thực OTP") thay vì sản phẩm ("Module xác thực OTP đã kiểm thử").
- **WBS theo thứ tự thời gian:** WBS không phải lịch; lịch là bước sau.
- **Gói công việc quá lớn**, không ước lượng được.

## 10. Tóm tắt
- WBS = phân rã **công việc dự án** theo **sản phẩm bàn giao**; FDD = phân rã **chức năng hệ thống**.
- Quy tắc 100%; nút lá là **gói công việc** ước lượng và giao được.
- WBS chứa cả việc không phải chức năng: quản lý, kiểm thử, đào tạo, triển khai.

**Kỹ năng thực hành cần đạt:** từ một FDD, xây WBS hai cấp có thêm đủ các nhánh công việc không phải chức năng.

## 11. Kiến thức liên quan
- Module tiếp theo: [M3 – SDLC](../../M3-sdlc/README.md) – các giai đoạn thường xuất hiện trong WBS.
- [FDD](03-fdd.md).
- Nguồn: PMI, *PMBOK Guide* (7th ed., 2021) và *Practice Standard for Work Breakdown Structures* (3rd ed., 2019).

---
[⬅️ Hierarchy Chart](04-hierarchy-chart.md) · [➡️ Module 3](../../M3-sdlc/README.md)
