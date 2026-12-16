# SDLC, phương pháp luận và kỹ thuật (SDLC vs Methodology vs Technique)

> **M3 · Chương 2 · Khái niệm 7/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [SA&D trong kỹ nghệ phần mềm](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/03-sad-trong-ky-nghe-phan-mem.md), các khái niệm 1–6 của chương
> [⬅️ Prototyping](06-prototyping.md) · [➡️ Module 3](../README.md)

## 1. Mục tiêu học tập
- Phân biệt bốn tầng: vòng đời, mô hình/phương pháp luận, kỹ thuật, ngôn ngữ mô hình hóa.
- Biết cách chọn mô hình phát triển theo đặc điểm dự án.
- Hiểu rằng kỹ thuật SA&D dùng được trong mọi mô hình.

## 2. Bối cảnh
Người mới thường lẫn: "Dự án dùng Agile nên không vẽ DFD", "UML là một phương pháp", "SDLC là Waterfall". Các nhầm lẫn này dẫn tới bỏ những công cụ hữu ích hoặc áp dụng sai chỗ. Khái niệm này hệ thống lại các tầng đã giới thiệu ở [M1](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/03-sad-trong-ky-nghe-phan-mem.md) sau khi đã học các mô hình cụ thể.

## 3. Khái niệm cốt lõi
| Tầng | Định nghĩa | Ví dụ |
|---|---|---|
| **Vòng đời (SDLC)** | **Những** giai đoạn/việc cần làm | Kế hoạch, phân tích, thiết kế… |
| **Mô hình phát triển / Phương pháp luận (Process model / Methodology)** | **Cách sắp xếp** giai đoạn, vai trò, nhịp độ, sản phẩm | Waterfall, Spiral, Scrum, RUP |
| **Kỹ thuật (Technique)** | **Cách làm** một việc cụ thể | Phỏng vấn, phân rã chức năng, chuẩn hóa, MoSCoW |
| **Ngôn ngữ mô hình hóa / Ký pháp (Modeling language / Notation)** | **Cách biểu diễn** kết quả | UML, BPMN, ký pháp DFD Gane–Sarson, Crow's Foot |

Phân biệt nhỏ: **mô hình phát triển (process model)** là khuôn mẫu trừu tượng (Waterfall, Spiral); **phương pháp luận (methodology)** là bộ cụ thể có vai trò, sản phẩm, quy tắc (Scrum, RUP, SSADM). Trong thực tế hai từ thường dùng lẫn.

## 4. Nguyên lý hoạt động
- **Tầng trên chọn, tầng dưới phục vụ:** phương pháp luận quyết định **khi nào** và **mức chi tiết** dùng kỹ thuật; kỹ thuật tạo ra mô hình biểu diễn bằng ký pháp.
- **Kỹ thuật độc lập với mô hình phát triển:** ERD dùng được trong Waterfall (vẽ đầy đủ một lần) và Scrum (vẽ phần cần cho Sprint tới).
- **Chọn mô hình theo đặc điểm dự án**, không theo trào lưu.

## 5. Phân loại: chọn mô hình phát triển
| Đặc điểm dự án | Gợi ý |
|---|---|
| Yêu cầu rõ, ổn định; tuân thủ chặt | Waterfall / V-model |
| Yêu cầu chưa rõ, cần phản hồi người dùng | Iterative, Prototyping, Agile |
| Cần giá trị sớm, chia được phần | Incremental |
| Lớn, rủi ro cao, nhiều điều chưa biết | Spiral (hoặc lặp có cổng rủi ro) |
| Sản phẩm số, thay đổi nhanh, khách tham gia được | Agile (Scrum, Kanban) |

Thực tế thường **lai (hybrid)**.

## 6. Minh họa: lựa chọn cho BankAssist
| Phần | Đặc điểm | Cách làm |
|---|---|---|
| Toàn dự án | Rủi ro cao về chấp nhận và pháp lý | Cổng rủi ro kiểu Spiral ở đầu (thử LLM, pháp chế) |
| Hỏi đáp, trải nghiệm hội thoại | Yêu cầu chưa rõ, cần phản hồi | Scrum Sprint 2 tuần + Wizard of Oz, mẫu thử |
| Phát hành | Cần giá trị sớm | Incremental 3 đợt |
| Tích hợp Core Banking, OTP | Giao diện ổn định, an toàn cao | Đặc tả đầy đủ, kiểm thử kiểu V-model |

Trong mọi phần, **kỹ thuật SA&D** (Context Diagram, DFD, ERD, Sequence, decision table) vẫn được dùng – chỉ khác thời điểm và mức chi tiết.

## 7. Ứng dụng
- Khi tham gia dự án: hỏi rõ **đang dùng phương pháp luận nào**, để biết sản phẩm SA&D nào được kỳ vọng và khi nào.
- Khi đọc tài liệu: phân biệt "chuẩn ký pháp" (UML 2.5.1) với "quy trình" (Scrum Guide).

## 8. So sánh
| Câu nói | Đúng/Sai | Giải thích |
|---|---|---|
| "Scrum không dùng UML" | Sai | Scrum không quy định ký pháp; đội có thể dùng UML khi hữu ích |
| "UML là phương pháp luận" | Sai | UML là ngôn ngữ mô hình hóa; RUP mới là phương pháp luận |
| "Waterfall là một SDLC" | Không chính xác | Waterfall là một cách sắp xếp SDLC |
| "Phân tích yêu cầu chỉ có trong Waterfall" | Sai | Mọi mô hình đều phân tích, khác ở nhịp độ |

## 9. Lỗi tư duy phổ biến
- **Lẫn các tầng.**
- **Chọn mô hình theo trào lưu.**
- **Cho rằng đổi mô hình phát triển sẽ giải quyết vấn đề kỹ năng phân tích.**

## 10. Tóm tắt
- Bốn tầng: **SDLC** (cái gì) → **mô hình/phương pháp luận** (sắp xếp thế nào) → **kỹ thuật** (làm thế nào) → **ký pháp** (biểu diễn thế nào).
- Kỹ thuật SA&D độc lập với mô hình phát triển.
- Chọn mô hình theo đặc điểm dự án; thực tế thường lai.

**Kỹ năng thực hành cần đạt:** xếp một thuật ngữ bất kỳ vào đúng tầng và chọn mô hình phát triển phù hợp cho từng phần của một dự án.

## 11. Kiến thức liên quan
- Tiếp theo: [Module 4 – Kỹ nghệ yêu cầu](../../M4-ky-nghe-yeu-cau/README.md).
- [SA&D trong kỹ nghệ phần mềm](../../M1-tu-duy-he-thong/C3-vi-tri-cua-sad/03-sad-trong-ky-nghe-phan-mem.md).
- Nguồn: Sommerville (2015) ch. 2–3; Dennis, Wixom & Roth (2018) ch. 1; Boehm, B. & Turner, R. (2003). *Balancing Agility and Discipline*. Addison-Wesley.

---
[⬅️ Prototyping](06-prototyping.md) · [➡️ Module 3](../README.md)
