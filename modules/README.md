# Giáo trình tự học Phân tích và Thiết kế Hệ thống (Systems Analysis and Design – SA&D)

Bộ giáo trình tiếng Việt dành cho người tự học, đi từ tư duy hệ thống nền tảng tới kiến trúc và tích hợp đầu–cuối. Toàn bộ ví dụ xoay quanh **một case study xuyên suốt: BankAssist** – trợ lý AI của một ngân hàng số hư cấu – để bạn thấy mọi kỹ thuật áp dụng lên **cùng một hệ thống**.

> Đây là phần bài học của repo. Cách cài và dùng bộ skill nằm ở [README tiếng Việt](../README-vi.md) ở thư mục gốc.

- **Bắt đầu ở đâu:** đọc [Lộ trình](roadmap.md) để chọn nhịp học, sau đó mở [Module 1](M1-tu-duy-he-thong/README.md).
- **Tra cứu:** [Thuật ngữ](glossary.md) · [Tài liệu tham khảo](references.md) · [Case study BankAssist](case-study/bankassist.md).

## 1. Giáo trình gồm gì
| Module | Chủ đề | Chương |
|---|---|---|
| [M1](M1-tu-duy-he-thong/README.md) | Tư duy hệ thống và khái niệm nền tảng | 3 |
| [M2](M2-phan-ra-he-thong/README.md) | Giải quyết vấn đề và phân rã hệ thống | 2 |
| [M3](M3-sdlc/README.md) | Vòng đời phát triển hệ thống (SDLC) | 2 |
| [M4](M4-ky-nghe-yeu-cau/README.md) | Kỹ nghệ yêu cầu | 3 |
| [M5](M5-mo-hinh-quy-trinh/README.md) | Mô hình hóa quy trình | 3 |
| [M6](M6-mo-hinh-du-lieu/README.md) | Mô hình hóa dữ liệu | 3 |
| [M7](M7-uml/README.md) | UML – đủ 14 sơ đồ | 3 |
| [M8](M8-kien-truc/README.md) | Kiến trúc hệ thống | 3 |
| [M9](M9-tich-hop/README.md) | Tích hợp đầu–cuối | 2 |

Tổng cộng 24 chương, 126 khái niệm, khoảng 25–26 giờ đọc kỹ. Chi tiết thứ tự, thời lượng và nhịp học ở [roadmap.md](roadmap.md).

## 2. Cấu trúc thư mục
```
modules/
  README.md          ← file này: tổng quan và cách học
  roadmap.md         ← bản đồ kiến thức, thứ tự, nhịp học
  glossary.md        ← thuật ngữ Anh – Việt, có liên kết tới file giải thích
  references.md      ← mọi nguồn được trích
  case-study/
    bankassist.md    ← sổ đăng ký case study: mọi mã định danh (BR, FR, UC, P, D, CT, ADR…)
  M1-…/              ← mỗi module một thư mục
    README.md        ← danh sách chương, "sau module này bạn có thể"
    C1-…/            ← mỗi chương một thư mục
      00-tong-quan.md      ← mục tiêu chương, danh sách khái niệm, sơ đồ quan hệ, tóm tắt, tham khảo
      01-<khái-niệm>.md    ← mỗi khái niệm một file
      02-<khái-niệm>.md
      …
```

## 3. Cấu trúc một file khái niệm
Mọi file khái niệm có cùng 11 mục, để bạn biết tìm gì ở đâu:
| # | Mục | Dùng để |
|---|---|---|
| 1 | Mục tiêu học tập | Biết sẽ học được gì |
| 2 | Bối cảnh | Hiểu vì sao khái niệm tồn tại |
| 3 | Khái niệm cốt lõi | Định nghĩa, ký pháp |
| 4 | Nguyên lý hoạt động | Cách nó vận hành, quy tắc |
| 5 | Phân loại | Các dạng, biến thể |
| 6 | Minh họa | Sơ đồ/ví dụ trên BankAssist, kèm "Cách đọc" |
| 7 | Ứng dụng | Dùng khi nào trong thực tế |
| 8 | So sánh | Phân biệt với khái niệm dễ nhầm |
| 9 | Lỗi tư duy phổ biến | Tránh sai lầm thường gặp |
| 10 | Tóm tắt | Ôn nhanh + "Kỹ năng thực hành cần đạt" |
| 11 | Kiến thức liên quan | Liên kết khái niệm khác và nguồn |

Đầu mỗi file có: vị trí (module · chương · khái niệm k/n), **nhãn [Cốt lõi] hoặc [Mở rộng]**, "Cần đọc trước", và thanh điều hướng trước/sau (lặp lại ở cuối file).

## 4. Cách dùng hiệu quả
1. **Đi theo thứ tự** trong [roadmap.md](roadmap.md); lần đầu có thể bỏ các khái niệm [Mở rộng].
2. **Mở song song [case study](case-study/bankassist.md)** – mọi mã như FR-06, UC-04, P5, CT-03 đều tra được ở đó.
3. **Tự vẽ lại** sơ đồ ở mục 6 trước khi đọc phần "Cách đọc" – đây là cách học hiệu quả nhất với SA&D.
4. **Dùng dòng "Kỹ năng thực hành cần đạt"** để tự đánh giá: áp dụng được cho một hệ thống khác chưa?
5. **Tra [glossary.md](glossary.md)** khi gặp thuật ngữ quên nghĩa.

## 5. Quy ước
- **Ngôn ngữ:** tiếng Việt; thuật ngữ tiếng Anh ghi kèm ở lần xuất hiện đầu tiên; tên thực thể/lớp giữ tiếng Anh (`TransactionRequest`) cho khớp mã nguồn.
- **Ký pháp:** theo chuẩn quốc tế (UML 2.5.1, BPMN 2.0.2, DMN, Crow's Foot, Gane–Sarson, C4), chú giải tiếng Việt.
- **Mức DFD:** Context Diagram → DFD mức 0 (lần phân rã đầu tiên) → mức 1, theo Dennis, Wixom & Roth và Kendall & Kendall. Tài liệu khác có thể gọi sơ đồ ngữ cảnh là "mức 0".
- **Sơ đồ:** vẽ bằng Mermaid để xem được trực tiếp trên GitHub/VS Code. Mermaid không có ký pháp riêng cho DFD, BPMN, một số sơ đồ UML; những sơ đồ đó là **bản xấp xỉ**, và mỗi file ghi rõ chỗ khác với ký pháp chuẩn.
- **Số liệu:** ngân hàng, sản phẩm và số liệu BankAssist đều hư cấu; giá trị "minh họa" được ghi rõ.

## 6. Hỗ trợ học tập
- Giáo trình **không tự đưa bài tập, câu hỏi kiểm tra hay bài thi**.
- Khi bạn muốn: có thể yêu cầu giảng giải thêm, bài tập cho một khái niệm, gợi ý từng bước, đáp án, hoặc nhận xét bài làm (sơ đồ, đặc tả, ADR…) theo góc nhìn của một Systems Analyst/Architect.
- Đáp án chỉ đưa ra khi bạn yêu cầu, để bạn có thời gian tự giải.
