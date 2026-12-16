# Sơ đồ ngữ cảnh (System Context Diagram)

> **M2 · Chương 2 · Khái niệm 2/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Ranh giới](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md), [Môi trường](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/04-moi-truong-environment.md)
> [⬅️ Mind Map](01-mind-map.md) · [➡️ FDD](03-fdd.md)

## 1. Mục tiêu học tập
- Vẽ sơ đồ ngữ cảnh đúng quy ước: một process duy nhất, tác nhân ngoài, luồng dữ liệu có tên.
- Nắm các quy tắc: không vẽ kho dữ liệu, không vẽ luồng giữa hai tác nhân ngoài.
- Hiểu vị trí của sơ đồ ngữ cảnh trong DFD và trong mô hình C4.

## 2. Bối cảnh
Câu hỏi đầu tiên mà mọi bên liên quan cần thống nhất là: **hệ thống của chúng ta là gì, và nó nói chuyện với ai?** Trường phái phân tích có cấu trúc (DeMarco, Yourdon, Gane & Sarson) trả lời bằng sơ đồ ngữ cảnh – sơ đồ ở tầng cao nhất của bộ DFD. Đây là sơ đồ đơn giản nhất nhưng lại có giá trị thỏa thuận phạm vi lớn nhất.

## 3. Khái niệm cốt lõi
**Sơ đồ ngữ cảnh (System Context Diagram)** thể hiện **toàn bộ hệ thống như một process duy nhất**, cùng **tất cả tác nhân ngoài (external entities)** và **các luồng dữ liệu (data flows)** giữa hệ thống và từng tác nhân.

Nó là bản vẽ chính thức của [ranh giới](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md): bên trong process là hệ thống, bên ngoài là môi trường, mỗi luồng dữ liệu là một phần nội dung của một [giao diện](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md).

**Quy ước mức trong giáo trình** (theo Dennis, Wixom & Roth và Kendall & Kendall): Sơ đồ ngữ cảnh → **DFD mức 0** (lần phân rã đầu tiên) → **DFD mức 1**. Một số tài liệu khác gọi sơ đồ ngữ cảnh là "mức 0"; hãy kiểm tra quy ước của từng tài liệu.

## 4. Nguyên lý hoạt động
**Ký hiệu** (DFD, hai ký pháp phổ biến):
| Phần tử | Gane-Sarson | Yourdon-DeMarco | Trên sơ đồ ngữ cảnh |
|---|---|---|---|
| Process | Hình chữ nhật bo góc | Hình tròn | **Đúng một**, đánh số 0 |
| Tác nhân ngoài | Hình vuông (có thể đổ bóng) | Hình chữ nhật | Nhiều |
| Luồng dữ liệu | Mũi tên có nhãn (danh từ) | Mũi tên có nhãn | Nhiều |
| Kho dữ liệu | Hình chữ nhật hở một đầu | Hai đường song song | **Không vẽ** |

**Quy tắc:**
1. Chỉ **một** process, đại diện toàn hệ thống.
2. **Không** vẽ kho dữ liệu nội bộ (chúng nằm bên trong process).
3. Mỗi luồng **có tên là danh từ** chỉ dữ liệu ("Yêu cầu chuyển tiền", không phải "Chuyển tiền").
4. **Không** có luồng nối trực tiếp hai tác nhân ngoài (đó là việc ngoài hệ thống).
5. Mỗi tác nhân ngoài có **ít nhất một** luồng với hệ thống.
6. Tác nhân là **vai trò**, không phải người cụ thể ("Khách hàng", không phải "anh Nam").

**Các bước vẽ:**
1. Liệt kê tác nhân ngoài (từ bảng môi trường vòng trong).
2. Với mỗi tác nhân: hệ thống **nhận gì** từ họ, **gửi gì** cho họ?
3. Vẽ, đặt tên luồng, kiểm tra sáu quy tắc.

## 5. Phân loại
| Biến thể | Đặc điểm |
|---|---|
| Sơ đồ ngữ cảnh DFD | Ký pháp DFD, nhấn mạnh **luồng dữ liệu** |
| [C4 System Context](../../M8-kien-truc/C3-c4-va-trien-khai/02-c4-context.md) | Hộp và mũi tên có mô tả, nhấn mạnh **người dùng và hệ thống phụ thuộc**, ít chi tiết dữ liệu |
| Use Case Diagram cấp hệ thống | Tác nhân + ca sử dụng, nhấn mạnh **mục tiêu người dùng** |

## 6. Minh họa: sơ đồ ngữ cảnh BankAssist
> Mermaid không có ký hiệu DFD gốc. Sơ đồ dưới là **bản xấp xỉ**: hình tròn là process (theo Yourdon-DeMarco), hình chữ nhật là tác nhân ngoài.

```mermaid
flowchart LR
    KH["Khách hàng"]
    BT["Biên tập viên tri thức"]
    CB["Core Banking"]
    TH["Hệ thống quản lý thẻ"]
    OTP["Cổng OTP/SMS"]
    FR["Hệ thống chống gian lận"]
    LLM["Nhà cung cấp LLM"]
    CC["Nền tảng tổng đài"]
    S(("0<br/>BankAssist"))

    KH -->|"Tin nhắn, mã OTP, đánh giá"| S
    S -->|"Câu trả lời, xác nhận giao dịch"| KH
    BT -->|"Tài liệu chính sách"| S
    S -->|"Trạng thái lập chỉ mục"| BT
    S -->|"Truy vấn tài khoản, lệnh chuyển tiền"| CB
    CB -->|"Số dư, lịch sử, kết quả lệnh"| S
    S -->|"Lệnh khóa/mở thẻ"| TH
    TH -->|"Danh sách thẻ, kết quả"| S
    S -->|"Yêu cầu gửi OTP"| OTP
    S -->|"Thông tin giao dịch"| FR
    FR -->|"Điểm rủi ro"| S
    S -->|"Văn bản đã che dữ liệu"| LLM
    LLM -->|"Kết quả ngôn ngữ"| S
    S -->|"Yêu cầu chuyển giao kèm tóm tắt"| CC
```
**Cách đọc:** khối tròn số 0 là toàn bộ BankAssist; tám khối chữ nhật là tác nhân ngoài EX-01, EX-03…EX-09 trong [case study](../../../case-study/bankassist.md). Nhân viên CSKH (EX-02) không xuất hiện vì họ tương tác **qua** nền tảng tổng đài, không trực tiếp với BankAssist. Mỗi mũi tên là luồng dữ liệu có tên danh từ. Không có kho dữ liệu nào được vẽ.

**Kiểm tra quy tắc:** một process ✓; không kho dữ liệu ✓; luồng là danh từ ✓; không có luồng tác nhân – tác nhân ✓ (luồng Nền tảng tổng đài – Nhân viên nằm ngoài hệ thống nên không vẽ); mỗi tác nhân có ít nhất một luồng ✓.

## 7. Ứng dụng
- **Thỏa thuận phạm vi** với bên liên quan ngay đầu dự án – đặt cạnh tài liệu phạm vi.
- **Lập danh sách giao diện** cần tích hợp, ước lượng rủi ro tích hợp.
- **Điểm khởi đầu của DFD:** DFD mức 0 phải [cân bằng](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md) với sơ đồ ngữ cảnh – cùng tác nhân, cùng luồng vào/ra.
- **Giới thiệu hệ thống** cho người mới trong một trang.

## 8. So sánh
| | Sơ đồ ngữ cảnh (DFD) | C4 System Context | Use Case Diagram |
|---|---|---|---|
| Trung tâm | Một process | Một hộp hệ thống | Nhiều use case trong khung hệ thống |
| Nhấn mạnh | Dữ liệu vào/ra | Ai dùng, phụ thuộc hệ thống nào | Mục tiêu người dùng |
| Nhãn mũi tên | Tên dữ liệu (danh từ) | Mô tả tương tác (động từ) | Không có nhãn (đường liên kết) |
| Dùng tốt cho | Phân tích có cấu trúc | Giao tiếp kiến trúc | Phân tích yêu cầu chức năng |

## 9. Lỗi tư duy phổ biến
- **Vẽ nhiều process** – đó là DFD mức 0, không phải ngữ cảnh.
- **Vẽ kho dữ liệu nội bộ** ra ngoài như một tác nhân.
- **Đặt tên luồng bằng động từ** ("Gửi OTP") thay vì danh từ ("Yêu cầu gửi OTP").
- **Bỏ sót tác nhân là hệ thống máy** hoặc **thêm bên liên quan không tương tác** (cơ quan quản lý).
- **Một mũi tên hai đầu cho mọi thứ**, làm mất thông tin luồng nào đi chiều nào.

## 10. Tóm tắt
- Một process duy nhất (số 0), tất cả tác nhân ngoài, luồng dữ liệu có tên danh từ, **không** kho dữ liệu.
- Là bản vẽ chính thức của ranh giới và danh sách giao diện.
- Ngữ cảnh → DFD mức 0 → mức 1 (quy ước giáo trình); DFD mức 0 phải cân bằng với ngữ cảnh.

**Kỹ năng thực hành cần đạt:** vẽ sơ đồ ngữ cảnh cho một hệ thống từ bảng môi trường, và tự kiểm tra sáu quy tắc.

## 11. Kiến thức liên quan
- Tiếp theo: [FDD](03-fdd.md).
- [DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md), [Phân mức và cân bằng DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md).
- [C4 System Context](../../M8-kien-truc/C3-c4-va-trien-khai/02-c4-context.md).
- Nguồn: DeMarco (1978); Gane & Sarson (1979); Dennis, Wixom & Roth (2018) ch. 5; Kendall & Kendall (2019) ch. 7.

---
[⬅️ Mind Map](01-mind-map.md) · [➡️ FDD](03-fdd.md)
