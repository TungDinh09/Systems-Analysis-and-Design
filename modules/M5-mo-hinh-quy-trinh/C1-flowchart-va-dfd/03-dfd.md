# Sơ đồ luồng dữ liệu (Data Flow Diagram, DFD)

> **M5 · Chương 1 · Khái niệm 3/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Context Diagram](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md), [Flowchart](02-flowchart.md)
> [⬅️ Flowchart](02-flowchart.md) · [➡️ Phân mức và cân bằng DFD](04-phan-muc-va-can-bang-dfd.md)

## 1. Mục tiêu học tập
- Nhận biết bốn thành phần của DFD và hai bộ ký pháp chính.
- Áp dụng các quy tắc vẽ DFD đúng.
- Vẽ DFD mức 0 cho một hệ thống.

## 2. Bối cảnh
DFD là công cụ trung tâm của **phân tích có cấu trúc** (structured analysis) do DeMarco (1978), Gane & Sarson (1979), Yourdon (1989) phát triển. Ý tưởng: hệ thống thông tin về bản chất là **biến đổi dữ liệu**; nếu hiểu dữ liệu đến từ đâu, biến đổi ở đâu, lưu ở đâu, đi đâu – ta hiểu hệ thống, **độc lập với công nghệ**.

## 3. Khái niệm cốt lõi
**DFD** là sơ đồ biểu diễn **dòng chảy của dữ liệu** qua hệ thống: dữ liệu vào từ đâu, được các tiến trình biến đổi thế nào, được lưu ở đâu, và đi ra tới đâu.

**Bốn thành phần:**
| Thành phần | Ý nghĩa | Yourdon–DeMarco | Gane–Sarson |
|---|---|---|---|
| **Tiến trình (Process)** | Biến đổi dữ liệu vào thành dữ liệu ra; tên = động từ + bổ ngữ | Hình tròn | Chữ nhật bo góc, có ô số hiệu |
| **Luồng dữ liệu (Data flow)** | Dữ liệu di chuyển; tên = danh từ | Mũi tên | Mũi tên |
| **Kho dữ liệu (Data store)** | Dữ liệu được lưu lại (dữ liệu "nghỉ") | Hai đường song song | Chữ nhật hở một đầu, có mã D |
| **Thực thể ngoài (External entity)** | Nguồn/đích dữ liệu ngoài ranh giới | Chữ nhật | Chữ nhật (đổ bóng) |

## 4. Nguyên lý hoạt động
**Quy tắc vẽ:**
1. Mọi luồng dữ liệu phải **đi qua ít nhất một tiến trình** – không có luồng trực tiếp thực thể → kho, kho → kho, thực thể → thực thể.
2. Mỗi tiến trình có **ít nhất một luồng vào và một luồng ra** (tránh "hố đen" – chỉ vào không ra; "phép màu" – chỉ ra không vào).
3. **Bảo toàn dữ liệu:** luồng ra phải tạo được từ luồng vào (tránh "hố xám").
4. Kho dữ liệu phải có ít nhất một luồng vào (ghi) và một luồng ra (đọc) **trong toàn bộ hệ thống**.
5. DFD **không** có quyết định, vòng lặp, thứ tự thời gian.

## 5. Phân loại
**Theo mức:** Context Diagram → DFD mức 0 → mức 1 → … ([khái niệm tiếp](04-phan-muc-va-can-bang-dfd.md)). Quy ước giáo trình: theo Dennis, Wixom & Roth và Kendall & Kendall, **mức 0 là lần phân rã đầu tiên**; một số tài liệu gọi sơ đồ ngữ cảnh là mức 0.

**Theo tính vật lý:**
| Loại | Mô tả |
|---|---|
| DFD logic | Hệ thống làm gì với dữ liệu, độc lập công nghệ – dùng trong phân tích |
| DFD vật lý | Ai/cái gì làm, bằng công nghệ nào (tệp, CSDL cụ thể, người cụ thể) – dùng mô tả hiện trạng hoặc thiết kế |

## 6. Minh họa: DFD mức 0 BankAssist (logic)
```mermaid
flowchart LR
    KH["Khách hàng"]
    BT["Biên tập viên<br/>tri thức"]
    LLM["Nhà cung cấp LLM"]
    CB["Core Banking"]
    TH["Hệ thống<br/>quản lý thẻ"]
    OTP["Cổng OTP/SMS"]
    FD["Hệ thống<br/>chống gian lận"]
    CC["Nền tảng<br/>tổng đài"]

    P1("P1<br/>Quản lý hội thoại")
    P2("P2<br/>Hiểu ý định")
    P3("P3<br/>Trả lời tri thức")
    P4("P4<br/>Xử lý tra cứu")
    P5("P5<br/>Xử lý giao dịch")
    P6("P6<br/>Chuyển giao")
    P7("P7<br/>Ghi nhận và giám sát")

    D1[["D1 Phiên hội thoại"]]
    D2[["D2 Kho tri thức"]]
    D3[["D3 Danh bạ người nhận"]]
    D4[["D4 Yêu cầu giao dịch"]]
    D5[["D5 Nhật ký kiểm toán"]]
    D6[["D6 Đánh giá"]]
    D7[["D7 Yêu cầu chuyển giao"]]

    KH -->|"Tin nhắn, mã OTP, đánh giá"| P1
    P1 -->|"Câu trả lời, xác nhận giao dịch"| KH
    P1 <-->|"Phiên, tin nhắn"| D1
    P1 -->|"Văn bản tin nhắn"| P2
    P2 -->|"Ý định, tham số"| P1
    P2 -->|"Văn bản đã che dữ liệu"| LLM
    LLM -->|"Kết quả ngôn ngữ"| P2
    P1 -->|"Câu hỏi"| P3
    P3 -->|"Câu hỏi kèm đoạn tài liệu"| P2
    P2 -->|"Câu trả lời nháp"| P3
    P3 -->|"Câu trả lời có trích nguồn"| P1
    BT -->|"Tài liệu chính sách"| P3
    P3 -->|"Trạng thái lập chỉ mục"| BT
    P3 <-->|"Tài liệu, đoạn tài liệu"| D2
    P1 -->|"Yêu cầu tra cứu"| P4
    P4 -->|"Truy vấn tài khoản"| CB
    CB -->|"Số dư, lịch sử"| P4
    P4 -->|"Kết quả tra cứu"| P1
    P1 -->|"Yêu cầu giao dịch, mã OTP"| P5
    P5 -->|"Kết quả giao dịch"| P1
    P5 <-->|"Người nhận"| D3
    P5 <-->|"Yêu cầu giao dịch, thử thách OTP"| D4
    P5 -->|"Thông tin giao dịch"| FD
    FD -->|"Điểm rủi ro"| P5
    P5 -->|"Yêu cầu gửi OTP"| OTP
    P5 -->|"Lệnh chuyển tiền"| CB
    CB -->|"Kết quả lệnh"| P5
    P5 -->|"Lệnh khóa/mở thẻ"| TH
    TH -->|"Danh sách thẻ, kết quả"| P5
    P1 -->|"Yêu cầu chuyển giao"| P6
    D1 -->|"Lịch sử hội thoại"| P6
    P6 -->|"Yêu cầu chuyển giao"| D7
    P6 -->|"Yêu cầu chuyển giao kèm tóm tắt"| CC
    P1 -->|"Sự kiện hội thoại, đánh giá"| P7
    P5 -->|"Sự kiện giao dịch"| P7
    P6 -->|"Sự kiện chuyển giao"| P7
    P7 -->|"Bản ghi kiểm toán"| D5
    P7 -->|"Đánh giá"| D6
```
**Cách đọc:** ký pháp theo **Gane–Sarson**, vẽ xấp xỉ bằng Mermaid (Mermaid không có ký hiệu DFD riêng): khối bo góc có số P là tiến trình; khối hai cạnh kép có mã D là kho dữ liệu (thay cho chữ nhật hở một đầu); khối chữ nhật là thực thể ngoài; mũi tên hai đầu là viết gọn cho cặp luồng đọc và ghi. Tám thực thể ngoài và các luồng vào/ra **trùng khớp** với [Context Diagram](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md) – xem [cân bằng](04-phan-muc-va-can-bang-dfd.md).

**Quyết định mô hình đáng chú ý:**
- **Mọi lời gọi LLM đi qua P2** (kể cả khi P3 cần sinh câu trả lời) vì P2 chứa chức năng 2.3 Che dữ liệu nhạy cảm → DFD thể hiện trực tiếp NFR-03 và ADR-04.
- Chỉ **P5** nói chuyện với hệ thống thẻ, OTP, chống gian lận và gửi lệnh chuyển tiền → khớp với việc tách Transaction Service (CT-03) ở vùng bảo mật cao.
- D5 và D6 chỉ có luồng ghi ở mức này; luồng đọc (tra cứu kiểm toán, báo cáo chỉ số – chức năng 6.3) xuất hiện khi phân rã P7 ở mức 1. Quy tắc 4 áp dụng cho **toàn bộ bộ DFD**, không bắt buộc trên từng sơ đồ.

## 7. Ứng dụng
- Phân tích hiện trạng và mục tiêu, độc lập công nghệ.
- Xác định kho dữ liệu → đầu vào cho [ERD](../../M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md).
- Xác định ranh giới bảo mật: luồng nào chứa dữ liệu nhạy cảm đi ra ngoài.
- Ma trận CRUD: tiến trình × kho dữ liệu.

## 8. So sánh
| | DFD | Flowchart | BPMN |
|---|---|---|---|
| Trọng tâm | Dữ liệu | Điều khiển | Quy trình nghiệp vụ, trách nhiệm |
| Thứ tự, quyết định | Không | Có | Có |
| Kho dữ liệu | Có | Không | Có (data store, ít dùng) |
| Thời kỳ | Phân tích có cấu trúc | Lâu đời, phổ thông | Hiện đại (OMG) |

## 9. Lỗi tư duy phổ biến
- **Vẽ DFD như flowchart** – thêm hình thoi quyết định, mũi tên "sau đó".
- **Luồng không qua tiến trình** (Khách → D3).
- **Tên luồng là động từ** ("gửi OTP") thay vì danh từ ("yêu cầu gửi OTP").
- **Hố đen, phép màu, hố xám.**
- **Quá nhiều tiến trình ở một mức** – quy tắc thực hành 7 ± 2.

## 10. Tóm tắt
- DFD biểu diễn dòng dữ liệu: tiến trình, luồng, kho, thực thể ngoài.
- Quy tắc: mọi luồng qua tiến trình; tiến trình có vào và ra; bảo toàn dữ liệu; không có điều khiển.
- DFD logic độc lập công nghệ; DFD mức 0 là lần phân rã đầu tiên của sơ đồ ngữ cảnh.

**Kỹ năng thực hành cần đạt:** vẽ DFD mức 0 đúng quy tắc từ một sơ đồ ngữ cảnh và danh sách chức năng.

## 11. Kiến thức liên quan
- Tiếp theo: [Phân mức và cân bằng DFD](04-phan-muc-va-can-bang-dfd.md).
- [FDD](../../M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md) – P1…P7 tương ứng chức năng 1…6; [CRUD](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md).
- Nguồn: DeMarco, T. (1978). *Structured Analysis and System Specification*. Yourdon Press; Gane, C. & Sarson, T. (1979). *Structured Systems Analysis*. Prentice-Hall; Dennis, Wixom & Roth (2018) ch. 5.

---
[⬅️ Flowchart](02-flowchart.md) · [➡️ Phân mức và cân bằng DFD](04-phan-muc-va-can-bang-dfd.md)
