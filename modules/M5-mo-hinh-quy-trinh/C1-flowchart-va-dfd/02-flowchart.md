# Lưu đồ (Flowchart)

> **M5 · Chương 1 · Khái niệm 2/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Tổng quan mô hình quy trình](01-tong-quan-mo-hinh-quy-trinh.md)
> [⬅️ Tổng quan mô hình quy trình](01-tong-quan-mo-hinh-quy-trinh.md) · [➡️ DFD](03-dfd.md)

## 1. Mục tiêu học tập
- Nhận biết các ký hiệu flowchart chuẩn.
- Vẽ flowchart có rẽ nhánh và vòng lặp đúng quy tắc.
- Biết giới hạn của flowchart.

## 2. Bối cảnh
Flowchart là một trong những ký pháp mô hình hóa lâu đời nhất (Goldstine & von Neumann, 1947; chuẩn hóa ANSI 1970, ISO 5807:1985). Vì đơn giản, nó được người không chuyên hiểu ngay – điểm mạnh lớn khi trao đổi với bên nghiệp vụ.

## 3. Khái niệm cốt lõi
**Flowchart** là sơ đồ biểu diễn **luồng điều khiển** – trình tự các bước, các quyết định và vòng lặp – của một quy trình hoặc thuật toán.

**Ký hiệu cơ bản (ISO 5807):**
| Ký hiệu | Ý nghĩa |
|---|---|
| Hình bầu dục (terminator) | Bắt đầu / Kết thúc |
| Hình chữ nhật (process) | Một bước xử lý |
| Hình thoi (decision) | Quyết định có/không hoặc nhiều nhánh |
| Hình bình hành (input/output) | Nhập / xuất dữ liệu |
| Mũi tên | Hướng luồng điều khiển |
| Hình chữ nhật hai cạnh kép (predefined process) | Quy trình con đã định nghĩa ở chỗ khác |

## 4. Nguyên lý hoạt động
- **Một điểm bắt đầu**; mọi đường đều tới **kết thúc**.
- **Hình thoi có ít nhất hai nhánh ra, mỗi nhánh có nhãn** (Có/Không, hoặc điều kiện).
- **Vòng lặp** = mũi tên quay lại bước trước, phải có **điều kiện thoát**.
- Ba cấu trúc điều khiển cơ bản (Böhm & Jacopini, 1966): **tuần tự, chọn lựa, lặp** – đủ để biểu diễn mọi thuật toán.

## 5. Phân loại
| Loại | Dùng cho |
|---|---|
| Flowchart chương trình | Thuật toán, logic mã |
| Flowchart quy trình nghiệp vụ | Các bước công việc |
| Flowchart có làn (swimlane flowchart) | Thêm trách nhiệm → [Swimlane](../C2-bpmn-swimlane-activity/02-swimlane.md) |

## 6. Minh họa: xác thực OTP (UC-10, RULE-04)
```mermaid
flowchart TB
    S([Bắt đầu]) --> A["Gửi yêu cầu OTP<br/>tới Cổng OTP"]
    A --> B["Đặt số lần sai = 0<br/>ghi thời điểm phát hành"]
    B --> C[/"Nhận mã OTP<br/>khách nhập"/]
    C --> D{"Quá 5 phút<br/>từ khi phát hành?"}
    D -->|"Có"| X["Đánh dấu Hết hạn<br/>hủy giao dịch"]
    D -->|"Không"| E{"Mã đúng?"}
    E -->|"Có"| V["Đánh dấu Đã xác thực"]
    E -->|"Không"| F["Tăng số lần sai"]
    F --> G{"Số lần sai = 3?"}
    G -->|"Có"| Y["Đánh dấu Thất bại<br/>hủy giao dịch"]
    G -->|"Không"| C
    V --> K([Kết thúc: tiếp tục giao dịch])
    X --> K2([Kết thúc: giao dịch đã hủy])
    Y --> K2
```
**Cách đọc:** hình bầu dục là bắt đầu/kết thúc; hình bình hành là nhập dữ liệu; hình thoi là quyết định, mỗi nhánh có nhãn; vòng lặp quay lại bước nhập OTP cho tới khi đúng, quá hạn, hoặc sai 3 lần. Ba kết cục tương ứng ba trạng thái `Verified`, `Expired`, `Failed` của `OtpChallenge`.

**Phát hiện nhờ vẽ:** khách có được yêu cầu **gửi lại OTP** không? RULE-04 chưa nói → câu hỏi cho SH-05.

## 7. Ứng dụng
- Thuật toán, quy tắc có vòng lặp.
- Trao đổi nhanh với người không chuyên.
- Sinh ca kiểm thử: mỗi đường đi là một ca (đúng ngay; sai 1–2 lần rồi đúng; sai 3 lần; quá hạn).

## 8. So sánh
| | Flowchart | DFD |
|---|---|---|
| Biểu diễn | Luồng **điều khiển** | Luồng **dữ liệu** |
| Có quyết định, vòng lặp | Có | Không |
| Có kho dữ liệu | Không (chuẩn) | Có |
| Thứ tự thời gian | Có | Không |

## 9. Lỗi tư duy phổ biến
- **Hình thoi không có nhãn nhánh.**
- **Đường cụt** – nhánh không dẫn tới kết thúc.
- **Vòng lặp không có điều kiện thoát.**
- **Dùng flowchart cho hệ thống lớn** – thành "mì spaghetti"; cần phân cấp bằng quy trình con.

## 10. Tóm tắt
- Flowchart biểu diễn luồng điều khiển: bước, quyết định, vòng lặp.
- Ký hiệu chuẩn ISO 5807; mọi nhánh có nhãn, mọi đường tới kết thúc.
- Mạnh với logic chi tiết, yếu với hệ thống lớn và luồng dữ liệu.

**Kỹ năng thực hành cần đạt:** vẽ flowchart cho một quy tắc có vòng lặp và liệt kê các đường đi để làm ca kiểm thử.

## 11. Kiến thức liên quan
- Tiếp theo: [DFD](03-dfd.md).
- [Activity Diagram](../C2-bpmn-swimlane-activity/03-activity-diagram-quy-trinh.md) – phiên bản UML mạnh hơn.
- Nguồn: ISO 5807:1985; Böhm, C. & Jacopini, G. (1966). Flow diagrams, Turing machines and languages with only two formation rules. *CACM*, 9(5).

---
[⬅️ Tổng quan mô hình quy trình](01-tong-quan-mo-hinh-quy-trinh.md) · [➡️ DFD](03-dfd.md)
