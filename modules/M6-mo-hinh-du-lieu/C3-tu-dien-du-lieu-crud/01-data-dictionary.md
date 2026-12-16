# Từ điển dữ liệu (Data Dictionary)

> **M6 · Chương 3 · Khái niệm 1/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Thực thể và thuộc tính](../C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md), [Phân mức và cân bằng DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Ma trận CRUD](02-crud-matrix.md)

## 1. Mục tiêu học tập
- Định nghĩa từ điển dữ liệu và các loại mục từ.
- Viết mục từ cho phần tử dữ liệu và cho luồng dữ liệu bằng ký pháp cấu trúc.
- Dùng từ điển để thống nhất thuật ngữ và kiểm tra cân bằng DFD.

## 2. Bối cảnh
Sơ đồ cho thấy **tên** – "Yêu cầu giao dịch", `amount` – nhưng không nói chính xác nó gồm gì, kiểu gì, giới hạn ra sao. Khi mỗi người hiểu một kiểu ("số tiền" có gồm phí không? đơn vị gì?), lỗi tích hợp và kiểm thử xuất hiện. Từ điển dữ liệu là **"nguồn sự thật"** cho định nghĩa dữ liệu, ra đời cùng phân tích có cấu trúc (DeMarco, 1978).

## 3. Khái niệm cốt lõi
**Từ điển dữ liệu** là kho tập trung chứa **định nghĩa chính xác** của mọi phần tử dữ liệu, cấu trúc dữ liệu, luồng dữ liệu và kho dữ liệu trong hệ thống: tên, ý nghĩa, kiểu, định dạng, miền giá trị, nguồn, quy tắc, và nơi được dùng.

**Ký pháp cấu trúc (DeMarco):**
| Ký hiệu | Ý nghĩa |
|---|---|
| `=` | gồm có |
| `+` | và |
| `[ a \| b ]` | chọn một trong |
| `{ x }` | lặp lại (0 hoặc nhiều lần) |
| `( x )` | tùy chọn |
| `* … *` | chú thích |

## 4. Nguyên lý hoạt động
- Mỗi tên xuất hiện trên DFD, ERD, use case **phải có** mục từ.
- Luồng dữ liệu được định nghĩa bằng **thành phần**; dùng để kiểm tra cân bằng khi luồng cha tách thành luồng con.
- Từ điển là **tài liệu sống**, cập nhật khi mô hình thay đổi; trong thực tế thường nằm trong công cụ mô hình hóa hoặc danh mục dữ liệu (data catalog).

## 5. Phân loại mục từ
| Loại | Nội dung chính |
|---|---|
| Phần tử dữ liệu (data element) | Tên, định nghĩa, kiểu, độ dài, định dạng, miền, mặc định, nhạy cảm?, nguồn |
| Cấu trúc dữ liệu / luồng dữ liệu | Thành phần theo ký pháp cấu trúc, nguồn, đích |
| Kho dữ liệu | Thành phần, khối lượng, thời gian lưu giữ, thực thể tương ứng |
| Tiến trình | Đầu vào, đầu ra, tóm tắt logic (hoặc tham chiếu bảng quyết định) |

## 6. Minh họa: một số mục từ BankAssist
**Phần tử dữ liệu:**
| Tên | Định nghĩa | Kiểu / định dạng | Miền / quy tắc | Nhạy cảm | Nguồn |
|---|---|---|---|---|---|
| `amount` | Số tiền khách yêu cầu chuyển, **chưa gồm phí** | Số nguyên, đơn vị VND | > 0; ≤ hạn mức ngày của khách (lấy từ Core Banking) | Có | Trích từ tin nhắn (FR-02), khách xác nhận |
| `riskScore` | Điểm rủi ro gian lận của yêu cầu | Số nguyên | 0–100; ≥ 80 từ chối (RULE-01) | Không | Fraud Detection (EX-07) |
| `status` (`TransactionRequest`) | Trạng thái vòng đời yêu cầu | Chuỗi liệt kê | Draft, RiskChecking, AwaitingOtp, Submitted, Completed, Failed, Rejected, Cancelled | Không | Hệ thống |
| `accountNumber` | Số tài khoản người nhận | Chuỗi số, 6–19 ký tự | Che khi gửi LLM (NFR-03) | Có | Khách nhập |
| `maskedContent` | Nội dung tin nhắn sau khi che | Văn bản | Không chứa số tài khoản, số thẻ, số dư rõ | Đã che | P2 (2.3) |

**Luồng dữ liệu (DFD):**
```text
Yêu cầu giao dịch = loại giao dịch
                  + [ thông tin chuyển tiền | thông tin thẻ ]
thông tin chuyển tiền = số tiền + ( người nhận đã lưu ) + ( người nhận mới ) + ( nội dung )
người nhận mới = số tài khoản + mã ngân hàng
thông tin thẻ = mã tham chiếu thẻ + [ "khóa" | "mở khóa" ]
Danh sách thẻ = { mã tham chiếu thẻ + 4 số cuối + trạng thái thẻ }
```
**Kho dữ liệu:**
| Kho | Thành phần | Thực thể | Lưu giữ |
|---|---|---|---|
| D4 Yêu cầu giao dịch | { yêu cầu giao dịch } + { thử thách OTP } | `TransactionRequest`, `OtpChallenge` | Theo chính sách lưu trữ của ngân hàng |
| D5 Nhật ký kiểm toán | { bản ghi kiểm toán } | `AuditLog` | Chỉ ghi thêm (NFR-06) |

**Phát hiện nhờ từ điển:** định nghĩa `amount` buộc trả lời "có gồm phí không" – nếu không ghi, hai đội (P5 và hiển thị xác nhận) có thể hiểu khác nhau và ngưỡng 50 triệu của RULE-02 bị áp sai.

## 7. Ứng dụng
- Thống nhất thuật ngữ giữa nghiệp vụ, phân tích, phát triển, kiểm thử.
- Kiểm tra cân bằng DFD (luồng "Yêu cầu giao dịch, mã OTP" tách thành hai luồng ở mức 1).
- Thiết kế CSDL, API (lược đồ JSON), kiểm tra hợp lệ dữ liệu.
- Quản trị dữ liệu, tuân thủ: biết trường nào nhạy cảm.

## 8. So sánh
| | Từ điển dữ liệu | Bảng thuật ngữ (glossary) | Lược đồ CSDL |
|---|---|---|---|
| Đối tượng | Phần tử, luồng, kho dữ liệu | Thuật ngữ nghiệp vụ | Bảng, cột vật lý |
| Độ chính xác | Kiểu, miền, định dạng | Định nghĩa bằng lời | Kiểu cụ thể của sản phẩm |
| Người dùng | Phân tích, phát triển, kiểm thử | Mọi người | DBA, lập trình viên |

## 9. Lỗi tư duy phổ biến
- **Chỉ ghi tên và kiểu**, thiếu định nghĩa và miền.
- **Không cập nhật** khi mô hình đổi.
- **Một khái niệm nhiều tên** (`amount`, "số tiền GD", `txnAmt`) không gom về một mục.
- **Bỏ qua cột "nhạy cảm"** trong hệ thống có dữ liệu cá nhân.

## 10. Tóm tắt
- Từ điển dữ liệu định nghĩa chính xác phần tử, luồng, kho, tiến trình.
- Ký pháp cấu trúc `= + [|] {} ()` cho luồng và cấu trúc dữ liệu.
- Dùng để thống nhất thuật ngữ, kiểm tra cân bằng, thiết kế CSDL/API, tuân thủ.

**Kỹ năng thực hành cần đạt:** viết mục từ đầy đủ cho phần tử dữ liệu và định nghĩa luồng dữ liệu bằng ký pháp cấu trúc.

## 11. Kiến thức liên quan
- Tiếp theo: [Ma trận CRUD](02-crud-matrix.md).
- [Phân mức và cân bằng DFD](../../M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md), [Glossary của giáo trình](../../../glossary.md).
- Nguồn: DeMarco (1978) ch. 13–14; Kendall & Kendall (2019) ch. 8; DAMA International (2017). *DAMA-DMBOK* (2nd ed.).

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Ma trận CRUD](02-crud-matrix.md)
