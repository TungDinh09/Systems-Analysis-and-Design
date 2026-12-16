# Bảng quyết định (Decision Table)

> **M5 · Chương 3 · Khái niệm 2/2** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Decision tree](01-decision-tree.md)
> [⬅️ Decision tree](01-decision-tree.md) · [➡️ Module 5](../README.md)

## 1. Mục tiêu học tập
- Nhận biết bốn phần của bảng quyết định.
- Lập bảng đầy đủ, rút gọn bằng "không quan tâm" (–), kiểm tra đầy đủ và mâu thuẫn.
- Sinh ca kiểm thử từ bảng quyết định.

## 2. Bối cảnh
Khi quy tắc có nhiều điều kiện, số tổ hợp tăng theo cấp số nhân (n điều kiện nhị phân → 2ⁿ tổ hợp). Con người dễ bỏ sót tổ hợp hoặc viết hai quy tắc mâu thuẫn. Bảng quyết định (dùng từ thập niên 1960, chuẩn hóa trong CODASYL 1982) buộc ta xét **mọi** tổ hợp một cách có hệ thống. Ngày nay chuẩn **DMN (Decision Model and Notation)** của OMG đưa bảng quyết định vào quy trình BPMN và có thể thực thi.

## 3. Khái niệm cốt lõi
**Bảng quyết định** là bảng biểu diễn logic gồm **điều kiện** và **hành động**, trong đó mỗi **cột quy tắc** là một tổ hợp giá trị điều kiện và các hành động tương ứng.

**Bốn phần:**
| | Cột quy tắc |
|---|---|
| **Gốc điều kiện (condition stub)** – liệt kê điều kiện | **Mục điều kiện (condition entries)** – giá trị |
| **Gốc hành động (action stub)** – liệt kê hành động | **Mục hành động (action entries)** – X nếu thực hiện |

## 4. Nguyên lý hoạt động
1. Liệt kê điều kiện và số giá trị của mỗi điều kiện.
2. **Số quy tắc tối đa** = tích số giá trị các điều kiện.
3. Điền tất cả tổ hợp (bảng đầy đủ).
4. Điền hành động cho mỗi quy tắc.
5. **Rút gọn:** gộp các quy tắc có cùng hành động và chỉ khác nhau ở một điều kiện → thay giá trị đó bằng "–" (không quan tâm).
6. **Kiểm tra:** đầy đủ (tổng số tổ hợp được bao phủ = số tối đa), không trùng, không mâu thuẫn.

## 5. Phân loại
| Loại | Mục điều kiện |
|---|---|
| Mục giới hạn (limited-entry) | Chỉ Y/N |
| Mục mở rộng (extended-entry) | Nhiều giá trị (<50, 50–79, ≥80) |
| Hỗn hợp (mixed) | Kết hợp |

**Chính sách khớp (hit policy) trong DMN [Mở rộng]:** Unique (chỉ một quy tắc khớp), First (lấy quy tắc khớp đầu tiên), Collect (gom mọi quy tắc khớp)…

## 6. Minh họa: RULE-01…03
Điều kiện: C1 Điểm rủi ro (3 giá trị), C2 Số tiền > 50 triệu (Y/N), C3 Người nhận mới (Y/N) → tối đa 3 × 2 × 2 = **12** tổ hợp.

**Bảng rút gọn:**
| | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| C1 Điểm rủi ro | ≥ 80 | 50–79 | < 50 | < 50 | < 50 |
| C2 Số tiền > 50 triệu | – | – | Y | N | N |
| C3 Người nhận mới | – | – | – | Y | N |
| A1 Từ chối | X | | | | |
| A2 Chuyển giao nhân viên | X | | | | |
| A3 Xác nhận lại người nhận | | X | X | X | |
| A4 Yêu cầu OTP | | X | X | X | X |
| **Số tổ hợp bao phủ** | 4 | 4 | 2 | 1 | 1 |

**Kiểm tra đầy đủ:** 4 + 4 + 2 + 1 + 1 = 12 ✓. Không có tổ hợp nào khớp hai quy tắc ✓ (hit policy Unique).

**Bảng bổ sung RULE-05 (thẻ):**
| | R6 | R7 |
|---|---|---|
| Loại thao tác | Khóa thẻ | Mở khóa thẻ |
| Yêu cầu OTP | | X |
| Gửi lệnh tới hệ thống thẻ | X | X (sau OTP đúng) |

**Sinh ca kiểm thử:** mỗi cột ít nhất một ca; với điều kiện khoảng, thêm ca biên: điểm 49/50, 79/80; số tiền 50.000.000/50.000.001. Đây chính là nguồn của TC-UC04-03 và ca biên trong [tiêu chí chấp nhận](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md).

## 7. Ứng dụng
- Đặc tả quy tắc nghiệp vụ phức tạp (phí, hạn mức, phê duyệt).
- Thiết kế kiểm thử (kỹ thuật kiểm thử hộp đen "decision table testing" trong ISTQB).
- Tách quy tắc ra khỏi mã: Transaction Service đọc bảng cấu hình → đổi ngưỡng không cần sửa mã (hỗ trợ [bảo trì](../../M3-sdlc/C1-cac-giai-doan-sdlc/08-bao-tri.md)).
- Business rule task trong BPMN gọi bảng DMN.

## 8. So sánh
| | Bảng quyết định | Cây quyết định |
|---|---|---|
| Kiểm tra đầy đủ, mâu thuẫn | **Có hệ thống** | Dễ sót |
| Thứ tự kiểm tra | Không thể hiện | Thể hiện |
| Người đọc | Phân tích, kiểm thử, lập trình | Nghiệp vụ |
| Quy mô | Tốt với nhiều điều kiện | Phình to nhanh |

Thực hành tốt: **dùng bảng để kiểm tra đầy đủ, dùng cây để trình bày**.

## 9. Lỗi tư duy phổ biến
- **Không tính số tổ hợp tối đa** → không biết thiếu.
- **Rút gọn sai** – gộp hai quy tắc có hành động khác nhau.
- **Hai quy tắc cùng khớp nhưng hành động khác** – mâu thuẫn ẩn.
- **Bỏ qua điều kiện "không thể xảy ra"** mà không ghi chú vì sao.

## 10. Tóm tắt
- Bảng quyết định: gốc/mục điều kiện, gốc/mục hành động; mỗi cột là một quy tắc.
- Số quy tắc tối đa = tích số giá trị; rút gọn bằng "–"; kiểm tra đầy đủ và mâu thuẫn.
- Nguồn trực tiếp của ca kiểm thử; có thể thực thi qua DMN.

**Kỹ năng thực hành cần đạt:** lập bảng quyết định từ một quy tắc văn bản, rút gọn, kiểm tra tổng tổ hợp và sinh ca kiểm thử biên.

## 11. Kiến thức liên quan
- Tiếp theo: [Module 6 – Mô hình hóa dữ liệu](../../M6-mo-hinh-du-lieu/README.md).
- [Tiêu chí chấp nhận](../../M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md), [Kiểm thử](../../M3-sdlc/C1-cac-giai-doan-sdlc/06-kiem-thu.md).
- Nguồn: CODASYL (1982). *A Modern Appraisal of Decision Tables*; OMG (2021). *Decision Model and Notation (DMN) 1.3*; ISTQB (2023). *Certified Tester Foundation Level Syllabus v4.0* §4.2.

---
[⬅️ Decision tree](01-decision-tree.md) · [➡️ Module 5](../README.md)
