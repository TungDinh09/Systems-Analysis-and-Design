# Lộ trình học (Roadmap)

Tài liệu này cho bạn **bản đồ kiến thức**, **thứ tự đọc**, **phân biệt phần cốt lõi và mở rộng**, và **ba nhịp học tùy chọn**. Giáo trình **không có bài kiểm tra chấm điểm**; bài tập, câu hỏi, đáp án hay đánh giá chỉ có khi bạn chủ động yêu cầu.

## 1. Bản đồ kiến thức
```mermaid
flowchart TB
    M1["M1 Tư duy hệ thống<br/>hệ thống, ranh giới, IPO, phản hồi"]
    M2["M2 Phân rã<br/>trừu tượng, module, cohesion/coupling,<br/>Context, FDD"]
    M3["M3 SDLC<br/>giai đoạn, mô hình phát triển"]
    M4["M4 Kỹ nghệ yêu cầu<br/>BR/FR/NFR, thu thập, use case, RTM"]
    M5["M5 Mô hình quy trình<br/>DFD, BPMN, bảng quyết định"]
    M6["M6 Mô hình dữ liệu<br/>ERD, chuẩn hóa, CRUD"]
    M7["M7 UML<br/>14 sơ đồ cấu trúc và hành vi"]
    M8["M8 Kiến trúc<br/>kiểu kiến trúc, ADR, C4, triển khai"]
    M9["M9 Tích hợp đầu–cuối<br/>truy vết, nhất quán, BankAssist"]
    M1 --> M2
    M1 --> M3
    M2 --> M4
    M3 --> M4
    M4 --> M5
    M2 --> M5
    M5 --> M6
    M6 --> M7
    M5 --> M7
    M7 --> M8
    M2 --> M8
    M8 --> M9
    M4 --> M9
```
**Cách đọc:** mũi tên A → B nghĩa là "nên đọc A trước B". M1–M2 là nền tư duy; M3–M4 đặt phân tích vào bối cảnh dự án và yêu cầu; M5–M7 là ba họ mô hình (quy trình, dữ liệu, đối tượng); M8 tổ chức tất cả thành kiến trúc; M9 nối mọi thứ trên một case study.

**Ba mạch xuyên suốt:**
| Mạch | Đi qua |
|---|---|
| Ranh giới và phân rã | M1 ranh giới → M2 Context, FDD → M5 DFD các mức → M8 C4 các mức |
| Cấu trúc tĩnh | M1 cấu trúc tĩnh → M6 ERD → M7 Class, Component → M8 Container |
| Hành vi động | M1 phản hồi, điều khiển → M5 quy trình → M7 State, Sequence → M8 sự kiện |

## 2. Thứ tự đọc và thời lượng
| # | Module | Mức độ | Thời lượng gợi ý | Khái niệm (Cốt lõi / Mở rộng) |
|---|---|---|---|---|
| 1 | [M1 – Tư duy hệ thống](modules/M1-tu-duy-he-thong/README.md) | Nền tảng | 2,5 giờ | 14 / 0 |
| 2 | [M2 – Phân rã hệ thống](modules/M2-phan-ra-he-thong/README.md) | Nền tảng | 2,5 giờ | 13 / 1 |
| 3 | [M3 – SDLC](modules/M3-sdlc/README.md) | Cơ bản – Trung bình | 2–2,5 giờ | 15 / 0 |
| 4 | [M4 – Kỹ nghệ yêu cầu](modules/M4-ky-nghe-yeu-cau/README.md) | Trung bình | 3,5–4 giờ | 21 / 0 |
| 5 | [M5 – Mô hình quy trình](modules/M5-mo-hinh-quy-trinh/README.md) | Trung bình | 3–3,5 giờ | 10 / 0 |
| 6 | [M6 – Mô hình dữ liệu](modules/M6-mo-hinh-du-lieu/README.md) | Trung bình | 3 giờ | 10 / 0 |
| 7 | [M7 – UML](modules/M7-uml/README.md) | Trung bình – Nâng cao | 3,5 giờ | 8 / 7 |
| 8 | [M8 – Kiến trúc](modules/M8-kien-truc/README.md) | Trung bình – Nâng cao | 3 giờ | 15 + 1 hỗn hợp / 2 |
| 9 | [M9 – Tích hợp đầu–cuối](modules/M9-tich-hop/README.md) | Nâng cao | 1,75 giờ | 9 / 0 |
| | **Tổng** | | **khoảng 25–26 giờ** | **126 khái niệm** |

Thời lượng tính cho việc **đọc kỹ và tự vẽ lại sơ đồ chính**; đọc lướt nhanh hơn khoảng một nửa.

## 3. Cốt lõi và Mở rộng
- **[Cốt lõi]:** kiến thức mọi nhà phân tích cần; các khái niệm sau phụ thuộc vào nó.
- **[Mở rộng]:** sâu hơn hoặc ít dùng; có thể bỏ qua lần đầu mà không mất mạch.

Danh sách [Mở rộng] (10 khái niệm):
| Module | Khái niệm |
|---|---|
| M2 | [Hierarchy Chart](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/04-hierarchy-chart.md) |
| M7 | [Object](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/03-object-diagram.md), [Package](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/05-package-diagram.md), [Composite Structure](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/07-composite-structure-diagram.md), [Profile](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/08-profile-diagram.md), [Communication](modules/M7-uml/C3-so-do-tuong-tac/02-communication-diagram.md), [Interaction Overview](modules/M7-uml/C3-so-do-tuong-tac/03-interaction-overview-diagram.md), [Timing](modules/M7-uml/C3-so-do-tuong-tac/04-timing-diagram.md) |
| M8 | [SOA](modules/M8-kien-truc/C2-kieu-kien-truc/05-soa.md), [MVC](modules/M8-kien-truc/C2-kieu-kien-truc/06-mvc.md); phần Code của [C4 Component và Code](modules/M8-kien-truc/C3-c4-va-trien-khai/04-c4-component-code.md) |

## 4. Ba nhịp học tùy chọn
Chọn nhịp hợp với bạn; không có nhịp nào bắt buộc.

| Nhịp | Phạm vi | Thời gian | Hợp với |
|---|---|---|---|
| A. Đầy đủ | Mọi khái niệm theo thứ tự M1 → M9 | 3–4 tuần, 1–1,5 giờ/ngày | Muốn nắm chắc toàn bộ |
| B. Cốt lõi | Bỏ 10 khái niệm [Mở rộng] | Khoảng 22 giờ | Muốn nhanh mà vẫn đủ mạch |
| C. Một ngày cấp tốc | Chỉ các khái niệm dưới đây, đọc mục 3, 6, 10 của mỗi file | Khoảng 8 giờ | Cần bức tranh tổng thể gấp |

**Nhịp C – một ngày (gợi ý, 8 phiên × khoảng 1 giờ):**
| Phiên | Nội dung |
|---|---|
| 1 | M1: [Hệ thống](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/01-he-thong-system.md), [Ranh giới](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md), [IPO](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/07-ipo.md), [Phân tích và thiết kế](modules/M1-tu-duy-he-thong/C3-vi-tri-cua-sad/02-phan-tich-va-thiet-ke.md); [case study](case-study/bankassist.md) mục 1–3 |
| 2 | M2: [Cohesion](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/07-do-ket-dinh-cohesion.md), [Coupling](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md), [Context Diagram](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md), [FDD](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md) |
| 3 | M3: [Tổng quan SDLC](modules/M3-sdlc/C1-cac-giai-doan-sdlc/01-tong-quan-sdlc.md), [Agile](modules/M3-sdlc/C2-mo-hinh-phat-trien/05-agile.md); M4: [FR](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/04-yeu-cau-chuc-nang.md), [NFR](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md) |
| 4 | M4: [Use case](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md), [User story](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/02-user-story.md), [Tiêu chí chấp nhận](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md), [RTM](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md) |
| 5 | M5: [DFD](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md), [Phân mức DFD](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md), [BPMN](modules/M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/01-bpmn.md), [Bảng quyết định](modules/M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md) |
| 6 | M6: [Thực thể và thuộc tính](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md), [Quan hệ và bản số](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/04-quan-he-ban-so.md), [Chuẩn hóa](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/03-chuan-hoa.md), [CRUD](modules/M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md) |
| 7 | M7: [Class](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md), [State Machine](modules/M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md), [Sequence](modules/M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md); M8: [Kiến trúc là gì](modules/M8-kien-truc/C1-nen-tang-kien-truc/01-kien-truc-la-gi.md) |
| 8 | M8: [Monolith/Microservices](modules/M8-kien-truc/C2-kieu-kien-truc/03-monolith-microservices.md), [ADR](modules/M8-kien-truc/C2-kieu-kien-truc/07-chon-kien-truc-adr.md), [C4 Container](modules/M8-kien-truc/C3-c4-va-trien-khai/03-c4-container.md); M9: [Chuỗi phân tích](modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/01-chuoi-phan-tich.md), [Bảng truy vết tổng hợp](modules/M9-tich-hop/C2-bankassist-dau-cuoi/05-bang-truy-vet-tong-hop.md) |

## 5. Cách tự theo dõi tiến độ (không chấm điểm)
- Mỗi file kết thúc bằng dòng **"Kỹ năng thực hành cần đạt"** – dùng làm thước tự kiểm: bạn có làm được điều đó với một hệ thống khác BankAssist không?
- Khi muốn luyện tập, hãy yêu cầu: bài tập, câu hỏi gợi mở, gợi ý, hoặc nhận xét bài làm – cho đúng một khái niệm hoặc một chương.
- Muốn biết mình đã sẵn sàng cho module tiếp theo: đọc mục "Tóm tắt chương" trong các file `00-tong-quan.md`; nếu mọi ý đều quen thuộc, hãy đi tiếp.

## 6. Tài liệu đi kèm
- [README](README.md) – cấu trúc thư mục và cách dùng.
- [Thuật ngữ](glossary.md) – tra cứu nhanh, có liên kết tới file giải thích.
- [Tài liệu tham khảo](references.md) – mọi nguồn được trích.
- [Case study BankAssist](case-study/bankassist.md) – sổ đăng ký mã định danh dùng xuyên suốt.
