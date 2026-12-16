# Phân mức và cân bằng DFD (DFD Leveling and Balancing)

> **M5 · Chương 1 · Khái niệm 4/4** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [DFD](03-dfd.md), [Phân rã chức năng phân cấp](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/04-phan-ra-chuc-nang-phan-cap.md)
> [⬅️ DFD](03-dfd.md) · [➡️ Chương 2](../C2-bpmn-swimlane-activity/00-tong-quan.md)

## 1. Mục tiêu học tập
- Giải thích phân mức DFD và cách đánh số.
- Kiểm tra cân bằng giữa sơ đồ cha và sơ đồ con.
- Biết khi nào dừng phân rã.

## 2. Bối cảnh
Một DFD có 40 tiến trình trên một trang thì không ai đọc được. Giải pháp là **phân cấp**: mỗi tiến trình có thể được "mở ra" thành một DFD con chi tiết hơn – giống [phân rã chức năng](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/04-phan-ra-chuc-nang-phan-cap.md), nhưng giữ thông tin về dữ liệu. Để bộ sơ đồ nhất quán, mỗi cấp phải **cân bằng** với cấp trên.

## 3. Khái niệm cốt lõi
- **Phân mức (Leveling):** phân rã một tiến trình thành một DFD con gồm các tiến trình nhỏ hơn. Đánh số: P5 → 5.1, 5.2…; 5.2 → 5.2.1…
- **Cân bằng (Balancing):** **các luồng dữ liệu vào và ra** của sơ đồ con phải **tương đương** với các luồng vào và ra của tiến trình cha trên sơ đồ cha – không thêm, không bớt.
- **Tiến trình nguyên thủy (Functional primitive):** tiến trình không cần phân rã thêm; được mô tả bằng **đặc tả tiến trình** (process specification – văn bản có cấu trúc, bảng quyết định, cây quyết định).

## 4. Nguyên lý hoạt động
**Các mức (quy ước giáo trình):** Context Diagram (một tiến trình) → **DFD mức 0** (P1…P7) → **DFD mức 1** của từng tiến trình (5.1…5.5) → …

**Quy tắc cân bằng:**
1. Mỗi luồng vào/ra tiến trình cha phải xuất hiện ở sơ đồ con (cùng tên, hoặc được tách thành các luồng con có định nghĩa trong [từ điển dữ liệu](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/01-data-dictionary.md)).
2. Sơ đồ con không có luồng ra ngoài mới không có ở cha.
3. Kho dữ liệu **chỉ dùng bên trong** tiến trình cha có thể xuất hiện lần đầu ở sơ đồ con (kho cục bộ).

**Khi nào dừng phân rã:** khi tiến trình có thể mô tả trong khoảng nửa trang đặc tả; có một luồng vào và ra chính; một người hiểu được ngay.

## 5. Phân loại lỗi cân bằng
| Lỗi | Ví dụ |
|---|---|
| Thiếu luồng ở con | P5 nhận "Điểm rủi ro" nhưng DFD mức 1 không có |
| Thừa luồng ở con | DFD mức 1 gửi "Thông báo SMS" tới khách – cha không có |
| Đổi tên không định nghĩa | Cha "Lệnh chuyển tiền", con "Giao dịch" mà không ghi tương đương |
| Thực thể ngoài mới | Con có "Ngân hàng nhận" – không có ở cha |

## 6. Minh họa: DFD mức 1 của P5 Xử lý giao dịch
```mermaid
flowchart LR
    P1E["(từ/đến P1)<br/>Quản lý hội thoại"]
    P7E["(đến P7)<br/>Ghi nhận và giám sát"]
    CB["Core Banking"]
    TH["Hệ thống<br/>quản lý thẻ"]
    OTP["Cổng OTP/SMS"]
    FD["Hệ thống<br/>chống gian lận"]
    D3[["D3 Danh bạ người nhận"]]
    D4[["D4 Yêu cầu giao dịch"]]

    S1("5.1<br/>Lập yêu cầu<br/>giao dịch")
    S2("5.2<br/>Kiểm tra rủi ro")
    S3("5.3<br/>Xác thực OTP")
    S4("5.4<br/>Thực hiện<br/>chuyển tiền")
    S5("5.5<br/>Quản lý thẻ")

    P1E -->|"Yêu cầu giao dịch"| S1
    S1 <-->|"Người nhận"| D3
    S1 -->|"Yêu cầu giao dịch nháp"| D4
    S1 -->|"Yêu cầu chuyển tiền"| S2
    S1 -->|"Yêu cầu khóa/mở thẻ"| S5
    S2 -->|"Thông tin giao dịch"| FD
    FD -->|"Điểm rủi ro"| S2
    S2 -->|"Mức xác thực cần"| S3
    S2 -->|"Trạng thái rủi ro"| D4
    S5 -->|"Yêu cầu xác thực mở khóa"| S3
    P1E -->|"Mã OTP"| S3
    S3 -->|"Yêu cầu gửi OTP"| OTP
    S3 <-->|"Thử thách OTP"| D4
    S3 -->|"Giao dịch đã xác thực"| S4
    S3 -->|"Mở khóa đã xác thực"| S5
    S4 -->|"Lệnh chuyển tiền"| CB
    CB -->|"Kết quả lệnh"| S4
    S5 -->|"Lệnh khóa/mở thẻ"| TH
    TH -->|"Danh sách thẻ, kết quả"| S5
    S4 -->|"Kết quả giao dịch"| P1E
    S5 -->|"Kết quả giao dịch"| P1E
    S2 -->|"Kết quả giao dịch<br/>(bị từ chối)"| P1E
    S4 -->|"Trạng thái giao dịch"| D4
    S4 -->|"Sự kiện giao dịch"| P7E
    S5 -->|"Sự kiện giao dịch"| P7E
```
**Cách đọc:** hai khối "(từ/đến P1)", "(đến P7)" đại diện cho các tiến trình anh em ở mức 0 – đây là cách vẽ phổ biến để giữ ngữ cảnh. Các tiến trình 5.1…5.5 tương ứng chức năng FDD 4.6 + nhận yêu cầu, 4.5, 4.4, 4.2, 4.3.

**Kiểm tra cân bằng với P5 ở mức 0:**
| Luồng của P5 ở mức 0 | Xuất hiện ở mức 1 |
|---|---|
| Vào: Yêu cầu giao dịch, mã OTP (từ P1) | ✓ tách thành "Yêu cầu giao dịch" → 5.1 và "Mã OTP" → 5.3 |
| Ra: Kết quả giao dịch (tới P1) | ✓ từ 5.2 (từ chối), 5.4, 5.5 |
| Thông tin giao dịch ↔ Điểm rủi ro (Chống gian lận) | ✓ 5.2 |
| Yêu cầu gửi OTP (Cổng OTP) | ✓ 5.3 |
| Lệnh chuyển tiền ↔ Kết quả lệnh (Core Banking) | ✓ 5.4 |
| Lệnh khóa/mở thẻ ↔ Danh sách thẻ, kết quả (Hệ thống thẻ) | ✓ 5.5 |
| Người nhận (D3) | ✓ 5.1 |
| Yêu cầu giao dịch, thử thách OTP (D4) | ✓ 5.1, 5.2, 5.3, 5.4 |
| Sự kiện giao dịch (tới P7) | ✓ 5.4, 5.5 |

Không có luồng thừa: ✓ cân bằng. **Quan sát thêm:** khi 5.2 từ chối (RULE-01), yêu cầu chuyển giao được P1 khởi tạo tới P6 – nếu muốn 5.2 gọi thẳng P6 thì phải thêm luồng P5 → P6 ở **cả** mức 0, nếu không sẽ mất cân bằng.

**Tiến trình nguyên thủy:** 5.2 Kiểm tra rủi ro không cần phân rã thêm; logic của nó được đặc tả bằng [bảng quyết định](../C3-logic-quyet-dinh/02-decision-table.md) RULE-01…03.

## 7. Ứng dụng
- Quản lý độ phức tạp: mỗi trang 3–9 tiến trình.
- Phân công: mỗi nhóm phụ trách một nhánh.
- Kiểm tra nhất quán bộ mô hình ([M9](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md)).

## 8. So sánh
| | Phân mức DFD | Phân rã FDD |
|---|---|---|
| Cho thấy | Chức năng **và** dữ liệu giữa chúng | Chỉ cây chức năng |
| Ràng buộc | Phải cân bằng luồng | Chỉ cần đầy đủ, không trùng |
| Đánh số | 5 → 5.1 → 5.1.1 | 4 → 4.2 → … |

## 9. Lỗi tư duy phổ biến
- **Không kiểm tra cân bằng** – mức con "phát minh" luồng mới.
- **Phân rã không đều** – nhánh quá sâu, nhánh quá nông.
- **Phân rã tới mức thao tác giao diện.**
- **Cho rằng số DFD mức 0 phải bằng số chức năng FDD** – thường gần, nhưng không bắt buộc (ở đây chức năng 4 tách thành P4, P5).

## 10. Tóm tắt
- Phân mức: mở một tiến trình thành DFD con; đánh số phân cấp.
- Cân bằng: luồng vào/ra của con tương đương cha.
- Dừng khi tiến trình đủ đơn giản để đặc tả bằng văn bản có cấu trúc hoặc bảng quyết định.

**Kỹ năng thực hành cần đạt:** phân rã một tiến trình mức 0 thành DFD mức 1 và lập bảng kiểm tra cân bằng.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – BPMN, Swimlane, Activity](../C2-bpmn-swimlane-activity/00-tong-quan.md).
- [Data dictionary](../../M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/01-data-dictionary.md), [Kiểm tra nhất quán](../../M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md).
- Nguồn: Dennis, Wixom & Roth (2018) ch. 5; Kendall & Kendall (2019) ch. 7; Yourdon, E. (1989). *Modern Structured Analysis*. Prentice-Hall.

---
[⬅️ DFD](03-dfd.md) · [➡️ Chương 2](../C2-bpmn-swimlane-activity/00-tong-quan.md)
