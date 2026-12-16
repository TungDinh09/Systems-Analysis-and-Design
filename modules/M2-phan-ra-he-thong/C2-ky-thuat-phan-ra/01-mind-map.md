# Sơ đồ tư duy (Mind Map)

> **M2 · Chương 2 · Khái niệm 1/5** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Top-down và bottom-up](../C1-tu-duy-phan-ra/02-top-down-bottom-up.md)
> [⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Sơ đồ ngữ cảnh](02-context-diagram.md)

## 1. Mục tiêu học tập
- Hiểu mind map là công cụ **khám phá**, không phải mô hình chính thức.
- Vẽ mind map để động não về một hệ thống trong giai đoạn đầu.
- Biết khi nào phải chuyển từ mind map sang sơ đồ có ngữ nghĩa chặt chẽ.

## 2. Bối cảnh
Ở giai đoạn đầu dự án, ý tưởng đến lộn xộn: từ phỏng vấn, từ cuộc họp, từ tài liệu. Cần một công cụ ghi nhanh, không bắt buộc cấu trúc, để nhìn thấy toàn cảnh. Tony Buzan phổ biến **mind map** từ thập niên 1970 như một cách ghi chú mô phỏng cách bộ não liên tưởng: từ một ý trung tâm tỏa ra các nhánh.

## 3. Khái niệm cốt lõi
**Sơ đồ tư duy (Mind Map)** là sơ đồ dạng **tỏa tia** với **một chủ đề trung tâm**, các **nhánh chính** là các khía cạnh lớn, và **nhánh con** chi tiết hóa dần. Quan hệ giữa các nút chỉ là "**liên quan đến**", không có ngữ nghĩa chính xác như "gồm có" hay "gửi dữ liệu cho".

**Hình ảnh trực giác:** một cái cây nhìn từ trên xuống: gốc ở giữa, cành tỏa ra mọi phía.

**Mô hình tư duy:** mind map là **giấy nháp có tổ chức**. Nó giúp bạn **nghĩ**, không phải giúp bạn **đặc tả**.

## 4. Nguyên lý hoạt động
1. Viết chủ đề trung tâm.
2. Vẽ các nhánh chính – có thể dùng các câu hỏi gợi ý: **Ai? Làm gì? Dữ liệu gì? Ràng buộc gì? Rủi ro gì? Đo bằng gì?**
3. Thêm nhánh con bằng liên tưởng tự do, không phán xét.
4. Sau khi xong, **rà lại**: nhánh nào thực ra là bên liên quan, chức năng, dữ liệu, ràng buộc? Đây là cầu nối sang các mô hình chính thức.

## 5. Phân loại
| Cách dùng | Mục đích |
|---|---|
| Mind map **động não** | Thu thập ý tưởng nhanh trong workshop |
| Mind map **ghi chép** | Tóm tắt một buổi phỏng vấn hoặc một tài liệu |
| Mind map **cấu trúc sơ bộ** | Phác thảo khung trước khi làm FDD hoặc mục lục tài liệu |

Họ hàng gần: **sơ đồ khái niệm (Concept Map)** của Joseph Novak – mỗi liên kết có nhãn động từ (như các sơ đồ "khái niệm liên quan nhau thế nào" trong giáo trình này). Concept map chặt hơn mind map, nhưng vẫn không phải ký pháp mô hình hệ thống.

## 6. Minh họa: mind map khởi động dự án BankAssist
```mermaid
mindmap
  root((BankAssist))
    Ai dùng
      Khách hàng
      Nhân viên CSKH
      Biên tập viên tri thức
    Làm gì
      Trả lời chính sách
      Tra số dư và giao dịch
      Chuyển tiền
      Khóa và mở thẻ
      Chuyển cho nhân viên
    Kết nối với
      Core Banking
      Hệ thống thẻ
      Cổng OTP
      Nhà cung cấp LLM
    Lo ngại
      Gian lận
      Lộ dữ liệu
      AI trả lời sai
    Đo thành công
      Giảm cuộc gọi
      Hài lòng
```
**Cách đọc:** nút tròn giữa là chủ đề; năm nhánh chính là năm câu hỏi gợi ý; nhánh con là ý cụ thể. Không có chiều mũi tên vì quan hệ chỉ là "liên quan".

**Sau khi rà lại:** nhánh "Ai dùng" → tác nhân và bên liên quan (M4); "Làm gì" → cây chức năng (FDD); "Kết nối với" → tác nhân ngoài trên Context Diagram; "Lo ngại" → NFR và rủi ro; "Đo thành công" → yêu cầu nghiệp vụ.

## 7. Ứng dụng
- **Buổi khởi động dự án**, khi chưa rõ cấu trúc.
- **Ghi chép phỏng vấn** nhanh.
- **Chuẩn bị** trước khi vẽ các sơ đồ chính thức.
- **Không** dùng để bàn giao cho đội phát triển hay làm tài liệu đặc tả.

## 8. So sánh
| | Mind Map | FDD | Context Diagram |
|---|---|---|---|
| Ngữ nghĩa quan hệ | "Liên quan đến" (lỏng) | "Gồm có" (chặt) | "Trao đổi dữ liệu" (chặt) |
| Có chuẩn ký hiệu? | Không | Có quy ước | Có (DFD) |
| Mục đích | Khám phá, động não | Phân rã chức năng | Xác định ranh giới |
| Trộn nhiều loại khái niệm? | Được phép | Không | Không |

## 9. Lỗi tư duy phổ biến
- **Dùng mind map làm tài liệu đặc tả cuối cùng.** Nó trộn bên liên quan, chức năng, rủi ro – không ai triển khai được từ đó.
- **Ép mind map vào cấu trúc chặt quá sớm**, mất tác dụng động não.
- **Không có bước rà lại** để chuyển các nhánh sang mô hình phù hợp.

## 10. Tóm tắt
- Mind map: chủ đề trung tâm, nhánh tỏa ra, quan hệ lỏng "liên quan đến".
- Là công cụ **khám phá**, không phải **đặc tả**.
- Kết thúc bằng bước **rà lại**: mỗi nhánh chuyển sang mô hình chính thức nào.

**Kỹ năng thực hành cần đạt:** vẽ mind map năm câu hỏi cho một hệ thống mới, rồi phân loại các nhánh sang mô hình chính thức tương ứng.

## 11. Kiến thức liên quan
- Tiếp theo: [Sơ đồ ngữ cảnh](02-context-diagram.md).
- [Hội thảo (workshop)](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/03-hoi-thao-workshop.md).
- Nguồn: Buzan (1974); Novak & Cañas (2008) về concept map.

---
[⬅️ Tổng quan chương](00-tong-quan.md) · [➡️ Sơ đồ ngữ cảnh](02-context-diagram.md)
