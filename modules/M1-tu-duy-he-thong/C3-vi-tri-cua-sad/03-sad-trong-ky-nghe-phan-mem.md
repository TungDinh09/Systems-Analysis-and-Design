# SA&D và vai trò trong kỹ nghệ phần mềm

> **M1 · Chương 3 · Khái niệm 3/3** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Phân tích và thiết kế](02-phan-tich-va-thiet-ke.md)
> [⬅️ Phân tích và thiết kế](02-phan-tich-va-thiet-ke.md) · [➡️ Module 2](../../M2-phan-ra-he-thong/README.md)

## 1. Mục tiêu học tập
- Định nghĩa SA&D như một lĩnh vực và vị trí của nó trong kỹ nghệ phần mềm.
- Mô tả vai trò và kỹ năng của nhà phân tích hệ thống (Systems Analyst).
- Phân biệt bốn loại khái niệm hay bị trộn lẫn: vòng đời, phương pháp luận, kỹ thuật, ngôn ngữ mô hình.
- Nắm hai trường phái lớn: phân tích cấu trúc và hướng đối tượng.

## 2. Bối cảnh
Cuối thập niên 1960, ngành phần mềm rơi vào **"cuộc khủng hoảng phần mềm" (software crisis)**: dự án trễ hạn, vượt ngân sách, sản phẩm không dùng được. Hội nghị NATO năm 1968 đề xuất khái niệm **kỹ nghệ phần mềm (Software Engineering)**: xây phần mềm có kỷ luật như các ngành kỹ thuật khác. SA&D là phần của kỹ nghệ phần mềm lo việc **hiểu vấn đề và định hình giải pháp** trước khi xây dựng, và cũng là cầu nối giữa người làm nghiệp vụ với người làm kỹ thuật.

## 3. Khái niệm cốt lõi
**Phân tích và Thiết kế Hệ thống (Systems Analysis and Design, SA&D)** là tập hợp các **phương pháp, kỹ thuật và công cụ** để: tìm hiểu một vấn đề nghiệp vụ, xác định yêu cầu, mô hình hóa hệ thống từ nhiều góc nhìn, và đặc tả giải pháp để hệ thống thông tin có thể được xây dựng, vận hành và bảo trì.

**Nhà phân tích hệ thống (Systems Analyst)** là người thực hiện SA&D. Vai trò của họ giống **người phiên dịch kiêm kiến trúc sư**: hiểu ngôn ngữ nghiệp vụ, chuyển thành mô hình và đặc tả mà đội kỹ thuật dùng được.

Các vai trò lân cận:
| Vai trò | Trọng tâm |
|---|---|
| Chuyên viên phân tích nghiệp vụ (Business Analyst, BA) | Nhu cầu nghiệp vụ, quy trình, yêu cầu |
| Nhà phân tích hệ thống (Systems Analyst) | Yêu cầu + mô hình hệ thống + thiết kế logic |
| Kiến trúc sư hệ thống/phần mềm (System/Software Architect) | Các quyết định cấu trúc quan trọng, công nghệ |

Ranh giới giữa ba vai trò khác nhau tùy tổ chức; nhiều nơi một người đảm nhận nhiều vai.

## 4. Nguyên lý hoạt động: bốn tầng khái niệm
Người mới hay trộn lẫn bốn loại khái niệm. Phân biệt rõ chúng là điều kiện để đọc mọi tài liệu SA&D:

| Tầng | Là gì | Trả lời câu hỏi | Ví dụ |
|---|---|---|---|
| **Vòng đời (Life cycle)** | Các giai đoạn mà mọi hệ thống trải qua | Hệ thống đi qua những giai đoạn nào? | SDLC: kế hoạch → phân tích → thiết kế → hiện thực → kiểm thử → triển khai → bảo trì |
| **Phương pháp luận / mô hình phát triển (Methodology / Process model)** | Cách **tổ chức** các giai đoạn và công việc | Làm các giai đoạn theo thứ tự, nhịp độ nào? | Waterfall, Spiral, Agile/Scrum |
| **Kỹ thuật (Technique)** | Cách làm một việc cụ thể | Làm việc này thế nào? | Phỏng vấn, phân rã chức năng, chuẩn hóa dữ liệu |
| **Ngôn ngữ / ký pháp mô hình hóa (Modeling language / notation)** | Bộ ký hiệu để vẽ mô hình | Vẽ mô hình bằng ký hiệu gì? | UML, BPMN, ký pháp ERD Crow's Foot, ký pháp DFD Gane-Sarson |

**Ví dụ câu đúng:** "Dự án dùng **Scrum** (phương pháp luận), trong giai đoạn **phân tích** (vòng đời) dùng **phỏng vấn** và **phân rã chức năng** (kỹ thuật), vẽ kết quả bằng **UML** và **BPMN** (ngôn ngữ)."

**Ví dụ câu sai:** "Dự án dùng phương pháp UML" – UML là ngôn ngữ, không phải phương pháp. Chi tiết hơn ở [M3 – SDLC, phương pháp luận và kỹ thuật](../../M3-sdlc/C2-mo-hinh-phat-trien/07-sdlc-phuong-phap-luan-ky-thuat.md).

## 5. Phân loại: các trường phái SA&D
| Trường phái | Thời kỳ | Tư tưởng | Kỹ thuật và sơ đồ chính |
|---|---|---|---|
| **Phân tích và thiết kế có cấu trúc (Structured Analysis and Design)** | 1970s – nay | Tách **quy trình** và **dữ liệu**; phân rã chức năng từ trên xuống | DFD, ERD, FDD, Data Dictionary, Structure Chart |
| **Phân tích và thiết kế hướng đối tượng (Object-Oriented Analysis and Design, OOAD)** | 1990s – nay | Gộp dữ liệu và hành vi vào **đối tượng** | UML: Use Case, Class, Sequence, State Machine… |
| **Mô hình hóa quy trình nghiệp vụ** | 2000s – nay | Tập trung vào quy trình liên phòng ban | BPMN |
| **Agile và mô hình hóa tinh gọn** | 2000s – nay | Mô hình "vừa đủ", tiến hóa cùng sản phẩm | User story, mô hình phác thảo, C4 |

Giáo trình này dạy **cả hai trường phái** chính, vì thực tế dự án dùng kết hợp: DFD và ERD vẫn rất hữu ích để phân tích nghiệp vụ, UML mạnh khi thiết kế phần mềm.

## 6. Minh họa: SA&D trong dự án BankAssist
| Việc | Ai làm | Sản phẩm SA&D |
|---|---|---|
| Hiểu vì sao tổng đài quá tải | BA / Systems Analyst | Bảng phân loại cuộc gọi, BR-01…04 |
| Xác định ai bị ảnh hưởng | Systems Analyst | Bảng bên liên quan SH-01…10 |
| Xác định hệ thống phải làm gì | Systems Analyst | FR, NFR, use case UC-01…11 |
| Mô hình hóa quy trình và dữ liệu | Systems Analyst | DFD, BPMN, ERD |
| Quyết định cấu trúc giải pháp | Architect | ADR-01…04, C4 Container |
| Đặc tả chi tiết cho lập trình | Systems Analyst + Architect | Sequence, Class, State Machine, đặc tả API |

## 7. Ứng dụng
- **Đọc tài liệu và tin tuyển dụng:** biết "BA", "SA", "Architect" thường làm gì để tìm đúng nguồn học và đúng vai trò.
- **Lập kế hoạch dự án:** chọn vòng đời, phương pháp luận, kỹ thuật, ngôn ngữ là **bốn quyết định riêng**.
- **Giao tiếp:** dùng đúng thuật ngữ giúp tránh tranh luận vô ích ("dùng UML hay dùng Agile?" là câu hỏi sai vì hai thứ không cùng loại).

## 8. So sánh
| | SA&D | Kỹ nghệ phần mềm (Software Engineering) | Lập trình |
|---|---|---|---|
| Phạm vi | Hiểu vấn đề, mô hình hóa, thiết kế | Toàn bộ vòng đời phần mềm | Viết mã |
| Quan hệ | Một phần của kỹ nghệ phần mềm | Bao trùm | Một phần của kỹ nghệ phần mềm |
| Đầu ra chính | Yêu cầu, mô hình, đặc tả | Phần mềm chất lượng | Mã nguồn |

## 9. Lỗi tư duy phổ biến
- **"Dùng phương pháp UML".** UML là ngôn ngữ mô hình hóa, không phải phương pháp luận.
- **"Agile không cần phân tích."** Agile vẫn phân tích, nhưng làm liên tục và vừa đủ, không làm hết một lần ở đầu dự án.
- **Nghĩ SA&D chỉ là vẽ sơ đồ.** Sơ đồ là công cụ; mục tiêu là hiểu và truyền đạt đúng.
- **Nghĩ nhà phân tích chỉ cần kỹ năng kỹ thuật.** Phỏng vấn, đàm phán, viết rõ ràng quan trọng không kém.

## 10. Tóm tắt
- SA&D là phần của kỹ nghệ phần mềm lo **hiểu vấn đề và định hình giải pháp**.
- Nhà phân tích hệ thống là cầu nối giữa nghiệp vụ và kỹ thuật.
- Phân biệt bốn tầng: **vòng đời, phương pháp luận, kỹ thuật, ngôn ngữ mô hình**.
- Hai trường phái chính: **có cấu trúc** và **hướng đối tượng**; thực tế dùng kết hợp.

**Kỹ năng thực hành cần đạt:** xếp một thuật ngữ bất kỳ (Scrum, DFD, UML, phỏng vấn, Waterfall, BPMN…) vào đúng một trong bốn tầng.

## 11. Kiến thức liên quan
- Module tiếp theo: [M2 – Giải quyết vấn đề và phân rã](../../M2-phan-ra-he-thong/README.md).
- [SDLC, phương pháp luận và kỹ thuật SA&D](../../M3-sdlc/C2-mo-hinh-phat-trien/07-sdlc-phuong-phap-luan-ky-thuat.md).
- [Tổng quan UML](../../M7-uml/C1-tong-quan-va-so-do-cau-truc/01-tong-quan-uml.md).
- Nguồn: Sommerville (2015) ch. 1; Dennis, Wixom & Roth (2018) ch. 1; IIBA BABOK v3.

---
[⬅️ Phân tích và thiết kế](02-phan-tich-va-thiet-ke.md) · [➡️ Module 2](../../M2-phan-ra-he-thong/README.md)
