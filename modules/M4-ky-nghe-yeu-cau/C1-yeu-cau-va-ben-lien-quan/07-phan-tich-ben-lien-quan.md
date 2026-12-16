# Phân tích bên liên quan (Stakeholder Analysis)

> **M4 · Chương 1 · Khái niệm 7/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Yêu cầu bên liên quan](03-yeu-cau-ben-lien-quan.md), [Môi trường](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/04-moi-truong-environment.md)
> [⬅️ Ràng buộc và giả định](06-rang-buoc-gia-dinh.md) · [➡️ Chương 2](../C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md)

## 1. Mục tiêu học tập
- Định nghĩa bên liên quan và phân biệt với tác nhân (actor).
- Xác định và phân loại bên liên quan bằng ma trận quyền lực – quan tâm.
- Lập kế hoạch tương tác với từng nhóm.

## 2. Bối cảnh
Yêu cầu đến từ con người. Bỏ sót một bên liên quan có quyền lực (ví dụ pháp chế) có thể khiến dự án bị chặn ở phút cuối; bỏ sót người dùng trực tiếp (nhân viên CSKH) có thể khiến hệ thống bị tẩy chay. Phân tích bên liên quan là bước **trước** khi thu thập yêu cầu: biết **hỏi ai**.

## 3. Khái niệm cốt lõi
**Bên liên quan (Stakeholder)** là cá nhân, nhóm hoặc tổ chức **có thể ảnh hưởng, bị ảnh hưởng, hoặc cho rằng mình bị ảnh hưởng** bởi dự án hoặc hệ thống (PMBOK).

**Tác nhân (Actor)** là vai trò **tương tác trực tiếp** với hệ thống (người hoặc hệ thống khác). Mọi tác nhân con người đều là bên liên quan, nhưng nhiều bên liên quan **không** phải tác nhân (nhà tài trợ, pháp chế, cơ quan quản lý).

**Phân tích bên liên quan** = xác định, phân loại, hiểu mối quan tâm, và lập kế hoạch tương tác với bên liên quan.

## 4. Nguyên lý hoạt động
1. **Xác định:** động não, dùng sơ đồ tổ chức, Context Diagram, hỏi "ai còn liên quan?" (kỹ thuật **quả cầu tuyết – snowball**).
2. **Phân tích:** mối quan tâm, kỳ vọng, quyền lực, mức quan tâm, thái độ (ủng hộ/phản đối).
3. **Phân loại** bằng ma trận quyền lực – quan tâm (Mendelow, 1991).
4. **Lập kế hoạch tương tác:** ai tham gia hoạt động nào, tần suất, kênh.
5. **Cập nhật** suốt dự án.

**Ma trận quyền lực – quan tâm:**
```mermaid
quadrantChart
    title Ma trận quyền lực - quan tâm BankAssist
    x-axis "Quan tâm thấp" --> "Quan tâm cao"
    y-axis "Quyền lực thấp" --> "Quyền lực cao"
    quadrant-1 "Quản lý chặt chẽ"
    quadrant-2 "Giữ hài lòng"
    quadrant-3 "Theo dõi"
    quadrant-4 "Thông tin đầy đủ"
    "SH-04 Nhà tài trợ": [0.85, 0.9]
    "SH-05 Rủi ro": [0.8, 0.85]
    "SH-08 ATTT": [0.75, 0.8]
    "SH-03 Trưởng CSKH": [0.9, 0.75]
    "SH-07 Pháp chế": [0.45, 0.8]
    "SH-06 CNTT": [0.5, 0.72]
    "SH-09 Cơ quan quản lý": [0.2, 0.95]
    "SH-01 Khách hàng": [0.85, 0.25]
    "SH-02 Nhân viên CSKH": [0.8, 0.15]
    "SH-10 Đội nội dung": [0.55, 0.2]
```
**Cách đọc:** trục ngang là mức quan tâm, trục dọc là quyền lực. Góc phải trên (**quản lý chặt chẽ**): tham gia sâu, ra quyết định. Góc trái trên (**giữ hài lòng**): quyền lực cao nhưng ít quan tâm thường ngày – báo cáo định kỳ, xin ý kiến ở điểm then chốt. Góc phải dưới (**thông tin đầy đủ**): quan tâm cao nhưng ít quyền – mời tham gia thu thập yêu cầu, kiểm thử. Góc trái dưới (**theo dõi**). Vị trí các điểm dựa trên cột Quyền lực/Quan tâm của [sổ đăng ký](../../../case-study/bankassist.md); "Trung bình" được đặt quanh giữa trục.

## 5. Phân loại
| Cách phân loại | Nhóm |
|---|---|
| Theo vị trí | Nội bộ (nhân viên, lãnh đạo) / Bên ngoài (khách, cơ quan quản lý, nhà cung cấp) |
| Theo vai trò với hệ thống | Người dùng trực tiếp / Người dùng gián tiếp / Người ra quyết định / Người vận hành / Người kiểm soát (pháp chế, kiểm toán) |
| Theo thái độ | Ủng hộ / Trung lập / Phản đối |
| Theo quyền lực – quan tâm | Bốn ô ma trận |

**Mô hình onion (củ hành) [Mở rộng]** (Alexander, 2005): các vòng đồng tâm – sản phẩm → hệ thống (người vận hành) → hệ thống chứa (người hưởng lợi, sponsor) → môi trường rộng (cơ quan quản lý, xã hội).

## 6. Minh họa: kế hoạch tương tác BankAssist
| Bên liên quan | Ô ma trận | Tham gia vào | Kênh / tần suất |
|---|---|---|---|
| SH-04 Sponsor | Quản lý chặt | Phê duyệt phạm vi, cổng giai đoạn | Họp điều hành 2 tuần/lần |
| SH-05 Rủi ro | Quản lý chặt | Định nghĩa RULE-01…05, duyệt thay đổi ngưỡng | Workshop, duyệt bằng văn bản |
| SH-07 Pháp chế | Giữ hài lòng (cần chủ động mời) | Rà soát NFR-03, CON-03, nội dung hiển thị | Rà soát tại các mốc |
| SH-09 Cơ quan quản lý | Giữ hài lòng | Gián tiếp qua SH-07 | Theo quy trình báo cáo của ngân hàng |
| SH-02 Nhân viên CSKH | Thông tin đầy đủ | Phỏng vấn, quan sát, kiểm thử chấp nhận luồng chuyển giao | Quan sát 2 ca; demo mỗi Sprint |
| SH-01 Khách hàng | Thông tin đầy đủ | Bảng hỏi, mẫu thử, thí điểm | Nghiên cứu người dùng |

**Thái độ:** SH-02 có thể lo ngại mất việc → cần truyền thông rằng BankAssist giảm việc lặp lại, và mời họ đóng góp vào thiết kế chuyển giao. Đây là **rủi ro tổ chức** mà phân tích bên liên quan phát hiện sớm.

## 7. Ứng dụng
- **Chọn người cho từng kỹ thuật thu thập** ([chương 2](../C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md)).
- **Giải quyết mâu thuẫn yêu cầu:** biết ai có quyền quyết định.
- **Lập kế hoạch truyền thông và quản lý thay đổi.**
- Ma trận **RACI** [Mở rộng] (Responsible – thực hiện, Accountable – chịu trách nhiệm cuối, Consulted – được hỏi ý kiến, Informed – được thông báo) để phân vai rõ.

## 8. So sánh
| | Bên liên quan | Tác nhân (Actor) | Thực thể ngoài (DFD) |
|---|---|---|---|
| Định nghĩa | Ảnh hưởng hoặc bị ảnh hưởng | Tương tác trực tiếp với hệ thống | Nguồn/đích dữ liệu ngoài ranh giới |
| Ví dụ | SH-07 Pháp chế | EX-01 Khách hàng | EX-04 Core Banking |
| Dùng ở | Lập kế hoạch thu thập | Use case | Context Diagram, DFD |

## 9. Lỗi tư duy phổ biến
- **Chỉ tính người dùng trực tiếp.**
- **Một người đại diện cho cả nhóm** (một trưởng phòng nói thay cho mọi nhân viên).
- **Phân tích một lần** rồi không cập nhật khi tổ chức thay đổi.
- **Lẫn bên liên quan với tác nhân.**

## 10. Tóm tắt
- Bên liên quan = ai ảnh hưởng hoặc bị ảnh hưởng; rộng hơn tác nhân.
- Xác định → phân tích → phân loại (quyền lực – quan tâm) → kế hoạch tương tác → cập nhật.
- Phát hiện sớm bên có quyền phủ quyết và rủi ro thái độ.

**Kỹ năng thực hành cần đạt:** lập danh sách bên liên quan, đặt vào ma trận quyền lực – quan tâm và ghi kế hoạch tương tác cho từng ô.

## 11. Kiến thức liên quan
- Tiếp theo: [Chương 2 – Thu thập và quản lý yêu cầu](../C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md).
- [Môi trường](../../M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/04-moi-truong-environment.md), [Use case](../C3-dac-ta-yeu-cau/01-use-case.md).
- Nguồn: PMI (2021). *PMBOK Guide* (7th ed.); Mendelow, A. (1991). Stakeholder mapping. *Proc. 2nd Int. Conf. on Information Systems*; Alexander, I. (2005). A taxonomy of stakeholders. *Int. J. Technology and Human Interaction*, 1(1).

---
[⬅️ Ràng buộc và giả định](06-rang-buoc-gia-dinh.md) · [➡️ Chương 2](../C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md)
