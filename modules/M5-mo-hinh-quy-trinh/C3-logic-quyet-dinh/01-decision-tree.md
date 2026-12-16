# Cây quyết định (Decision Tree)

> **M5 · Chương 3 · Khái niệm 1/2** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân mức và cân bằng DFD](../C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Decision table](02-decision-table.md)

## 1. Mục tiêu học tập
- Định nghĩa cây quyết định trong phân tích hệ thống.
- Vẽ cây quyết định từ quy tắc nghiệp vụ dạng văn bản.
- Biết khi nào dùng cây, khi nào dùng bảng.

## 2. Bối cảnh
Quy tắc nghiệp vụ viết bằng câu dài ("nếu… hoặc… trừ khi…") rất dễ hiểu sai. Trong phân tích có cấu trúc, cây quyết định là một trong ba công cụ đặc tả **tiến trình nguyên thủy** (cùng với bảng quyết định và văn bản có cấu trúc – structured English).

**Lưu ý thuật ngữ:** "cây quyết định" ở đây là **công cụ mô tả logic nghiệp vụ**, khác với cây quyết định trong học máy (thuật toán phân loại học từ dữ liệu).

## 3. Khái niệm cốt lõi
**Cây quyết định** là sơ đồ phân nhánh biểu diễn **chuỗi điều kiện** dẫn tới **hành động**: mỗi nút trong là một điều kiện, mỗi nhánh là một giá trị của điều kiện, mỗi lá là hành động (hoặc tập hành động) được thực hiện.

## 4. Nguyên lý hoạt động
1. Liệt kê **điều kiện** và **hành động** từ văn bản quy tắc.
2. Chọn **thứ tự kiểm tra** điều kiện (thường: điều kiện quan trọng/loại trừ nhiều nhất trước).
3. Vẽ nhánh cho mọi giá trị của mỗi điều kiện.
4. Ghi hành động ở lá.
5. Kiểm tra: mọi đường đi đều kết thúc bằng hành động; không có tổ hợp bị bỏ sót.

## 5. Phân loại
| Loại | Đặc điểm |
|---|---|
| Nhị phân | Mỗi điều kiện Có/Không |
| Nhiều nhánh | Điều kiện có nhiều giá trị (điểm rủi ro: <50, 50–79, ≥80) |
| Có xác suất/giá trị kỳ vọng [Mở rộng] | Dùng trong phân tích quyết định quản trị – ngoài trọng tâm giáo trình |

## 6. Minh họa: RULE-01…03 – chọn mức xác thực cho lệnh chuyển tiền
```mermaid
flowchart LR
    C1{"Điểm rủi ro?"}
    C1 -->|"≥ 80"| A1["Từ chối,<br/>chuyển giao nhân viên<br/>(RULE-01)"]
    C1 -->|"50–79"| A2["OTP + xác nhận lại<br/>người nhận (RULE-02)"]
    C1 -->|"< 50"| C2{"Số tiền<br/>> 50 triệu?"}
    C2 -->|"Có"| A3["OTP + xác nhận lại<br/>(RULE-02)"]
    C2 -->|"Không"| C3{"Người nhận mới?"}
    C3 -->|"Có"| A4["OTP + xác nhận lại<br/>(RULE-02)"]
    C3 -->|"Không"| A5["Chỉ OTP<br/>(RULE-03)"]
```
**Cách đọc:** đọc từ trái sang phải; mỗi hình thoi là một điều kiện, mỗi nhánh là một giá trị, mỗi khối chữ nhật cuối là hành động. Có 5 đường đi tới lá.

**Phát hiện nhờ vẽ:** thứ tự kiểm tra rủi ro trước được chọn vì RULE-01 loại trừ mạnh nhất (từ chối luôn, không cần xét các điều kiện khác). Cây còn làm lộ câu hỏi: điểm rủi ro là số nguyên hay thập phân – 79,5 thuộc nhánh nào? → câu hỏi cho SH-05.

## 7. Ứng dụng
- Trình bày quy tắc cho bên nghiệp vụ – dễ đọc hơn bảng.
- Đặc tả tiến trình nguyên thủy trong DFD (5.2 Kiểm tra rủi ro).
- Sinh ca kiểm thử: mỗi đường đi tới lá là một ca.

## 8. So sánh
| | Cây quyết định | Bảng quyết định | Văn bản có cấu trúc |
|---|---|---|---|
| Dễ đọc với người không chuyên | Cao | Trung bình | Trung bình |
| Kiểm tra đầy đủ tổ hợp | Trung bình | **Cao** | Thấp |
| Thể hiện thứ tự kiểm tra | **Có** | Không | Có |
| Quy mô lớn | Phình to | Gọn hơn | Dài |

## 9. Lỗi tư duy phổ biến
- **Nhánh thiếu giá trị** (chỉ vẽ "≥80" và "<50", quên "50–79").
- **Khoảng giá trị chồng lấn hoặc hở** (≥80 và >79).
- **Lặp lại cùng điều kiện** ở nhiều nhánh khiến cây phình – dấu hiệu nên chuyển sang bảng.
- **Nhầm với cây quyết định học máy.**

## 10. Tóm tắt
- Cây quyết định: nút là điều kiện, nhánh là giá trị, lá là hành động.
- Thể hiện thứ tự kiểm tra; dễ đọc; mỗi đường đi là một ca kiểm thử.
- Dễ bỏ sót tổ hợp khi nhiều điều kiện → kiểm tra bằng bảng quyết định.

**Kỹ năng thực hành cần đạt:** chuyển một quy tắc văn bản thành cây quyết định với khoảng giá trị không chồng lấn, không hở.

## 11. Kiến thức liên quan
- Tiếp theo: [Decision table](02-decision-table.md).
- [Activity Diagram UC-04](../C2-bpmn-swimlane-activity/03-activity-diagram-quy-trinh.md) – cùng quy tắc ở dạng điều kiện canh.
- Nguồn: Kendall & Kendall (2019) ch. 9; Gane & Sarson (1979) ch. 5.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Decision table](02-decision-table.md)
