# Bảng thuật ngữ (Glossary)

Bảng dùng để **tra cứu**, không cần đọc hết. Thuật ngữ nhóm theo module; cột "Học ở" dẫn tới file giải thích đầy đủ. Viết tắt: **CL** = [Cốt lõi], **MR** = [Mở rộng].

> **Quy ước về mức DFD:** giáo trình theo Dennis, Wixom & Roth và Kendall & Kendall: **Sơ đồ ngữ cảnh (Context Diagram)** → **DFD mức 0** (lần phân rã đầu tiên) → **DFD mức 1**. Một số tài liệu khác gọi chính sơ đồ ngữ cảnh là "mức 0" – khi đọc tài liệu khác, hãy kiểm tra quy ước của tác giả.

Đường dẫn gốc: `modules/`. Mã định danh BankAssist (FR-xx, UC-xx, P1…) tra ở [sổ đăng ký case study](case-study/bankassist.md).

## M1 – Tư duy hệ thống
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| System | Hệ thống | Tập phần tử liên kết, tổ chức để cùng đạt một mục đích | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/01-he-thong-system.md) |
| Subsystem | Hệ thống con | Một phần của hệ thống lớn, bản thân cũng là hệ thống | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/02-he-thong-con-subsystem.md) |
| Component | Thành phần | Phần tử không chia nhỏ thêm ở mức trừu tượng đang xét | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/03-thanh-phan-component.md) |
| Environment | Môi trường | Mọi thứ bên ngoài có tác động qua lại với hệ thống | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/04-moi-truong-environment.md) |
| Boundary | Ranh giới | Đường phân định cái gì thuộc hệ thống | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md) |
| Scope | Phạm vi | Những gì hệ thống/dự án bao gồm và loại trừ | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/05-ranh-gioi-boundary.md) |
| Interface | Giao diện | Điểm hệ thống trao đổi với bên ngoài | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/06-giao-dien-interface.md) |
| Input–Process–Output (IPO) | Đầu vào – Xử lý – Đầu ra | Mô hình hệ thống nhận, biến đổi, tạo kết quả | [M1](modules/M1-tu-duy-he-thong/C1-he-thong-ranh-gioi-ipo/07-ipo.md) |
| Feedback loop | Vòng phản hồi | Đầu ra quay lại ảnh hưởng đầu vào/xử lý; cân bằng hoặc tăng cường | [M1](modules/M1-tu-duy-he-thong/C2-hanh-vi-he-thong/01-vong-phan-hoi-feedback-loop.md) |
| Control | Cơ chế điều khiển | So sánh kết quả với mục tiêu và điều chỉnh | [M1](modules/M1-tu-duy-he-thong/C2-hanh-vi-he-thong/02-co-che-dieu-khien-control.md) |
| Open / Closed system | Hệ thống mở / đóng | Trao đổi / (gần như) không trao đổi với môi trường | [M1](modules/M1-tu-duy-he-thong/C2-hanh-vi-he-thong/03-he-thong-mo-dong-open-closed.md) |
| Static structure / Dynamic behavior | Cấu trúc tĩnh / Hành vi động | Hệ thống gồm gì / thay đổi theo thời gian ra sao | [M1](modules/M1-tu-duy-he-thong/C2-hanh-vi-he-thong/04-cau-truc-tinh-hanh-vi-dong.md) |
| Systems thinking | Tư duy hệ thống | Hiểu qua quan hệ và tổng thể | [M1](modules/M1-tu-duy-he-thong/C3-vi-tri-cua-sad/01-tu-duy-he-thong-va-phan-tich.md) |
| Analytical thinking | Tư duy phân tích | Hiểu bằng cách chia nhỏ | [M1](modules/M1-tu-duy-he-thong/C3-vi-tri-cua-sad/01-tu-duy-he-thong-va-phan-tich.md) |
| Systems analysis | Phân tích hệ thống | Xác định hệ thống **phải làm gì** | [M1](modules/M1-tu-duy-he-thong/C3-vi-tri-cua-sad/02-phan-tich-va-thiet-ke.md) |
| Systems design | Thiết kế hệ thống | Xác định hệ thống **được xây thế nào** | [M1](modules/M1-tu-duy-he-thong/C3-vi-tri-cua-sad/02-phan-tich-va-thiet-ke.md) |
| Systems Analysis and Design (SA&D) | Phân tích và thiết kế hệ thống | Lĩnh vực hiểu vấn đề và thiết kế giải pháp hệ thống thông tin | [M1](modules/M1-tu-duy-he-thong/C3-vi-tri-cua-sad/03-sad-trong-ky-nghe-phan-mem.md) |

## M2 – Phân rã hệ thống
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Problem-solving methodology | Phương pháp giải quyết vấn đề | Các bước có hệ thống từ hiểu vấn đề tới đánh giá giải pháp | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/01-giai-quyet-van-de.md) |
| Top-down / Bottom-up | Từ trên xuống / Từ dưới lên | Từ tổng thể xuống chi tiết, hoặc ngược lại | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/02-top-down-bottom-up.md) |
| Abstraction | Trừu tượng hóa | Giữ cái cốt lõi, giấu chi tiết không cần ở mức đang xét | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/03-truu-tuong-hoa-abstraction.md) |
| Decomposition | Phân rã | Chia cái phức tạp thành phần nhỏ hơn | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/04-phan-ra-chuc-nang-phan-cap.md) |
| Separation of concerns | Tách biệt mối quan tâm | Mỗi phần lo một khía cạnh | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/05-tach-biet-moi-quan-tam.md) |
| Modularity | Tính module | Hệ thống gồm các khối độc lập, thay thế được | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/06-tinh-module-modularity.md) |
| Cohesion | Độ kết dính | Mức các phần trong một module cùng phục vụ một mục đích – càng cao càng tốt | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/07-do-ket-dinh-cohesion.md) |
| Coupling | Độ phụ thuộc | Mức các module buộc vào nhau – càng thấp càng tốt | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/08-do-phu-thuoc-coupling.md) |
| Responsibility | Trách nhiệm | Việc một phần cam kết làm và thông tin nó sở hữu | [M2](modules/M2-phan-ra-he-thong/C1-tu-duy-phan-ra/09-ranh-gioi-va-trach-nhiem.md) |
| Mind map | Sơ đồ tư duy | Sơ đồ tỏa nhánh để khám phá ý tưởng | [M2](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/01-mind-map.md) |
| Context Diagram | Sơ đồ ngữ cảnh | Hệ thống là một khối cùng tác nhân ngoài và luồng dữ liệu | [M2](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md) |
| External entity | Thực thể ngoài | Nguồn/đích dữ liệu ngoài ranh giới | [M2](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/02-context-diagram.md) |
| Functional Decomposition Diagram (FDD) | Sơ đồ phân rã chức năng | Cây chức năng cha – con | [M2](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/03-fdd.md) |
| Hierarchy / Structure chart (MR) | Sơ đồ phân cấp module | Cây module và lời gọi giữa chúng | [M2](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/04-hierarchy-chart.md) |
| Work Breakdown Structure (WBS) | Cấu trúc phân chia công việc | Cây sản phẩm/công việc của dự án | [M2](modules/M2-phan-ra-he-thong/C2-ky-thuat-phan-ra/05-wbs.md) |

## M3 – Vòng đời phát triển
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Systems Development Life Cycle (SDLC) | Vòng đời phát triển hệ thống | Các giai đoạn từ lập kế hoạch tới bảo trì | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/01-tong-quan-sdlc.md) |
| Feasibility study | Nghiên cứu khả thi | Đánh giá kỹ thuật, kinh tế, vận hành, lịch, pháp lý | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/02-lap-ke-hoach-kha-thi.md) |
| Analysis / Design phase | Giai đoạn phân tích / thiết kế | Xác định yêu cầu / xác định giải pháp | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/03-phan-tich-yeu-cau.md), [thiết kế](modules/M3-sdlc/C1-cac-giai-doan-sdlc/04-thiet-ke.md) |
| Implementation | Hiện thực | Xây dựng mã và tích hợp | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/05-hien-thuc.md) |
| Testing (unit, integration, system, UAT) | Kiểm thử (đơn vị, tích hợp, hệ thống, chấp nhận) | Các mức kiểm tra hệ thống | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/06-kiem-thu.md) |
| Deployment / Rollout | Triển khai | Đưa hệ thống vào sử dụng; chiến lược chuyển đổi | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/07-trien-khai.md) |
| Maintenance | Bảo trì | Sửa lỗi, thích nghi, hoàn thiện, phòng ngừa | [M3](modules/M3-sdlc/C1-cac-giai-doan-sdlc/08-bao-tri.md) |
| Waterfall | Thác nước | Giai đoạn tuần tự, làm xong mới chuyển | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/01-waterfall.md) |
| Iterative | Lặp | Làm lại nhiều vòng để hoàn thiện | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/02-iterative.md) |
| Incremental | Tăng dần | Giao từng phần chức năng | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/03-incremental.md) |
| Spiral | Xoắn ốc | Vòng lặp hướng rủi ro | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/04-spiral.md) |
| Agile, Scrum | Phát triển linh hoạt | Giao giá trị thường xuyên, thích ứng thay đổi | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/05-agile.md) |
| Prototyping | Làm mẫu thử | Dựng bản thử để học yêu cầu | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/06-prototyping.md) |
| Methodology / Technique | Phương pháp luận / Kỹ thuật | Cách tổ chức công việc / công cụ cụ thể | [M3](modules/M3-sdlc/C2-mo-hinh-phat-trien/07-sdlc-phuong-phap-luan-ky-thuat.md) |

## M4 – Kỹ nghệ yêu cầu
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Requirement | Yêu cầu | Điều hệ thống phải làm hoặc phải đạt | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/01-yeu-cau-requirement.md) |
| Business requirement (BR) | Yêu cầu nghiệp vụ | Mục tiêu tổ chức đo được | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/02-yeu-cau-nghiep-vu.md) |
| Stakeholder / User requirement | Yêu cầu bên liên quan / người dùng | Nhu cầu của một nhóm người | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/03-yeu-cau-ben-lien-quan.md) |
| Functional requirement (FR) | Yêu cầu chức năng | Hành vi hệ thống phải có | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/04-yeu-cau-chuc-nang.md) |
| Non-functional requirement (NFR) / Quality attribute | Yêu cầu phi chức năng / Thuộc tính chất lượng | Hệ thống phải tốt đến đâu (hiệu năng, bảo mật…) | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/05-yeu-cau-phi-chuc-nang.md) |
| Constraint / Assumption | Ràng buộc / Giả định | Giới hạn bắt buộc / điều coi là đúng chưa kiểm chứng | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/06-rang-buoc-gia-dinh.md) |
| Stakeholder | Bên liên quan | Người/tổ chức ảnh hưởng hoặc bị ảnh hưởng bởi hệ thống | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md) |
| Power/Interest grid | Lưới quyền lực – quan tâm | Phân nhóm bên liên quan để chọn cách tương tác | [M4](modules/M4-ky-nghe-yeu-cau/C1-yeu-cau-va-ben-lien-quan/07-phan-tich-ben-lien-quan.md) |
| Elicitation | Thu thập yêu cầu | Khám phá yêu cầu cùng bên liên quan | [M4](modules/M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/01-tong-quan-thu-thap.md) |
| Interview / Workshop (JAD) / Observation / Questionnaire / Document analysis | Phỏng vấn / Hội thảo / Quan sát / Bảng hỏi / Phân tích tài liệu | Các kỹ thuật thu thập | [M4 Chương 2](modules/M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/00-tong-quan.md) |
| MoSCoW | Phân loại Must/Should/Could/Won't | Kỹ thuật ưu tiên hóa | [M4](modules/M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/08-uu-tien-hoa.md) |
| Validation / Verification | Xác nhận / Kiểm chứng | Đúng nhu cầu? / Đúng đặc tả và viết đúng? | [M4](modules/M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/09-xac-nhan-kiem-chung.md) |
| Testable requirement | Yêu cầu kiểm thử được | Có tiêu chí đo để quyết định đạt/không | [M4](modules/M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/10-tu-mo-ho-den-kiem-thu-duoc.md) |
| Use case | Ca sử dụng | Chuỗi tương tác để tác nhân đạt một mục tiêu | [M4](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md) |
| Actor | Tác nhân | Vai trò bên ngoài tương tác với hệ thống | [M4](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/01-use-case.md) |
| User story | Câu chuyện người dùng | "Là…, tôi muốn…, để…" | [M4](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/02-user-story.md) |
| Acceptance criteria (Given–When–Then) | Tiêu chí chấp nhận | Điều kiện để chấp nhận một yêu cầu/story | [M4](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/03-tieu-chi-chap-nhan.md) |
| Requirements Traceability Matrix (RTM) | Ma trận truy vết yêu cầu | Bảng nối yêu cầu với nguồn và sản phẩm | [M4](modules/M4-ky-nghe-yeu-cau/C3-dac-ta-yeu-cau/04-rtm.md) |

## M5 – Mô hình hóa quy trình
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Process model | Mô hình quy trình | Biểu diễn công việc và dòng dữ liệu/điều khiển | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/01-tong-quan-mo-hinh-quy-trinh.md) |
| Flowchart | Lưu đồ | Sơ đồ luồng điều khiển với bước và quyết định | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/02-flowchart.md) |
| Data Flow Diagram (DFD) | Sơ đồ luồng dữ liệu | Tiến trình, luồng, kho dữ liệu, thực thể ngoài | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md) |
| Process / Data flow / Data store | Tiến trình / Luồng dữ liệu / Kho dữ liệu | Ba thành phần bên trong DFD | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md) |
| Gane–Sarson / Yourdon–DeMarco | Hai bộ ký pháp DFD | Khác nhau ở hình vẽ tiến trình/kho | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md) |
| Leveling / Balancing | Phân mức / Cân bằng | Phân rã tiến trình; giữ luồng vào/ra khớp giữa các mức | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/04-phan-muc-va-can-bang-dfd.md) |
| Black hole / Miracle / Grey hole | Hố đen / Phép màu / Hố xám | Lỗi DFD: chỉ vào / chỉ ra / ra không tạo được từ vào | [M5](modules/M5-mo-hinh-quy-trinh/C1-flowchart-va-dfd/03-dfd.md) |
| BPMN (Business Process Model and Notation) | Ký pháp mô hình quy trình nghiệp vụ | Chuẩn OMG: sự kiện, tác vụ, cổng, làn | [M5](modules/M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/01-bpmn.md) |
| Gateway (XOR, AND, OR) | Cổng | Điểm rẽ/hợp nhánh trong BPMN | [M5](modules/M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/01-bpmn.md) |
| Pool / Lane | Bể / Làn | Bên tham gia / vai trò trong BPMN | [M5](modules/M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/02-swimlane.md) |
| Swimlane diagram | Sơ đồ làn bơi | Quy trình chia làn theo trách nhiệm | [M5](modules/M5-mo-hinh-quy-trinh/C2-bpmn-swimlane-activity/02-swimlane.md) |
| Decision tree | Cây quyết định | Nhánh điều kiện dẫn tới hành động | [M5](modules/M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/01-decision-tree.md) |
| Decision table / DMN | Bảng quyết định / Ký pháp mô hình quyết định | Bảng điều kiện × hành động; chuẩn OMG DMN | [M5](modules/M5-mo-hinh-quy-trinh/C3-logic-quyet-dinh/02-decision-table.md) |

## M6 – Mô hình hóa dữ liệu
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Data model | Mô hình dữ liệu | Biểu diễn thông tin hệ thống lưu giữ | [M6](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/01-nen-tang-mo-hinh-du-lieu.md) |
| Conceptual / Logical / Physical model | Mô hình khái niệm / logic / vật lý | Ba mức chi tiết của mô hình dữ liệu | [M6](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/02-ba-muc-mo-hinh-du-lieu.md) |
| Entity / Attribute | Thực thể / Thuộc tính | "Thứ" cần lưu / đặc điểm của nó | [M6](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md) |
| Entity-Relationship Diagram (ERD) | Sơ đồ thực thể – quan hệ | Thực thể, thuộc tính, quan hệ | [M6](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/03-thuc-the-thuoc-tinh.md) |
| Relationship / Cardinality / Optionality | Quan hệ / Bản số / Tính tùy chọn | Liên kết thực thể; số lượng tối đa / tối thiểu | [M6](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/04-quan-he-ban-so.md) |
| Crow's Foot notation | Ký pháp chân chim | Ký pháp ERD dùng trong giáo trình | [M6](modules/M6-mo-hinh-du-lieu/C1-nen-tang-va-erd/04-quan-he-ban-so.md) |
| Relational model | Mô hình quan hệ | Dữ liệu là các bảng (quan hệ) | [M6](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/01-mo-hinh-quan-he.md) |
| Primary key (PK) / Foreign key (FK) | Khóa chính / Khóa ngoại | Định danh dòng / tham chiếu bảng khác | [M6](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/02-khoa-chinh-khoa-ngoai.md) |
| Referential integrity | Toàn vẹn tham chiếu | FK luôn trỏ tới dòng tồn tại | [M6](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/02-khoa-chinh-khoa-ngoai.md) |
| Soft delete | Xóa mềm | Đánh dấu đã xóa thay vì xóa dòng | [M6](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/02-khoa-chinh-khoa-ngoai.md) |
| Normalization (1NF, 2NF, 3NF) | Chuẩn hóa | Loại bỏ dư thừa và dị thường cập nhật | [M6](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/03-chuan-hoa.md) |
| Functional dependency | Phụ thuộc hàm | A xác định duy nhất B | [M6](modules/M6-mo-hinh-du-lieu/C2-co-so-du-lieu-quan-he/03-chuan-hoa.md) |
| Data dictionary | Từ điển dữ liệu | Định nghĩa từng phần tử dữ liệu | [M6](modules/M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/01-data-dictionary.md) |
| CRUD matrix | Ma trận CRUD | Tiến trình × thực thể: Tạo, Đọc, Sửa, Xóa | [M6](modules/M6-mo-hinh-du-lieu/C3-tu-dien-du-lieu-crud/02-crud-matrix.md) |

## M7 – UML
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Unified Modeling Language (UML) | Ngôn ngữ mô hình hóa thống nhất | Chuẩn OMG gồm 14 sơ đồ | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/01-tong-quan-uml.md) |
| Class Diagram | Sơ đồ lớp | Lớp, thuộc tính, phương thức, quan hệ | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md) |
| Association / Aggregation / Composition / Generalization | Kết hợp / Tập hợp / Hợp thành / Tổng quát hóa | Các quan hệ giữa lớp | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/02-class-diagram.md) |
| Object Diagram (MR) | Sơ đồ đối tượng | Ảnh chụp đối tượng cụ thể tại một thời điểm | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/03-object-diagram.md) |
| Component Diagram | Sơ đồ thành phần | Khối thay thế được và giao diện cung cấp/yêu cầu | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/04-component-diagram.md) |
| Package Diagram (MR) | Sơ đồ gói | Nhóm phần tử mô hình và phụ thuộc | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/05-package-diagram.md) |
| Deployment Diagram | Sơ đồ triển khai | Nút, artifact, đường truyền | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/06-deployment-diagram.md) |
| Composite Structure Diagram (MR) | Sơ đồ cấu trúc hỗn hợp | Cấu trúc bên trong một bộ phân loại | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/07-composite-structure-diagram.md) |
| Profile Diagram / Stereotype (MR) | Sơ đồ hồ sơ / Khuôn mẫu | Mở rộng UML cho một miền | [M7](modules/M7-uml/C1-tong-quan-va-so-do-cau-truc/08-profile-diagram.md) |
| Use Case Diagram | Sơ đồ ca sử dụng | Tác nhân, use case, include/extend | [M7](modules/M7-uml/C2-so-do-hanh-vi/01-use-case-diagram.md) |
| «include» / «extend» | Bao gồm / Mở rộng | Use case luôn gọi / có điều kiện chèn vào | [M7](modules/M7-uml/C2-so-do-hanh-vi/01-use-case-diagram.md) |
| Activity Diagram | Sơ đồ hoạt động | Luồng hành động, rẽ nhánh, song song | [M7](modules/M7-uml/C2-so-do-hanh-vi/02-activity-diagram.md) |
| State Machine Diagram | Sơ đồ máy trạng thái | Trạng thái, sự kiện, điều kiện, chuyển trạng thái | [M7](modules/M7-uml/C2-so-do-hanh-vi/03-state-machine-diagram.md) |
| Sequence Diagram | Sơ đồ tuần tự | Thông điệp giữa lifeline theo thời gian | [M7](modules/M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md) |
| Lifeline / Combined fragment (alt, opt, loop, par) | Đường sống / Khung kết hợp | Phần tử của Sequence Diagram | [M7](modules/M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md) |
| Synchronous / Asynchronous message | Thông điệp đồng bộ / bất đồng bộ | Bên gửi chờ / không chờ | [M7](modules/M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md) |
| Communication Diagram (MR) | Sơ đồ giao tiếp | Thông điệp đánh số dọc liên kết | [M7](modules/M7-uml/C3-so-do-tuong-tac/02-communication-diagram.md) |
| Interaction Overview Diagram (MR) | Sơ đồ tổng quan tương tác | Khung Activity nối các tương tác | [M7](modules/M7-uml/C3-so-do-tuong-tac/03-interaction-overview-diagram.md) |
| Timing Diagram (MR) | Sơ đồ thời gian | Trạng thái theo trục thời gian thực | [M7](modules/M7-uml/C3-so-do-tuong-tac/04-timing-diagram.md) |
| Idempotency | Tính lũy đẳng | Gọi lặp không gây tác dụng lặp | [M7](modules/M7-uml/C3-so-do-tuong-tac/01-sequence-diagram.md), [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md) |

## M8 – Kiến trúc
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Software architecture | Kiến trúc phần mềm | Phần tử, quan hệ, thuộc tính và nguyên tắc nền tảng | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/01-kien-truc-la-gi.md) |
| View / Viewpoint | Khung nhìn / Góc nhìn | Sơ đồ cụ thể / quy ước cách nhìn cho một mối quan tâm | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/01-kien-truc-la-gi.md) |
| Trade-off | Đánh đổi | Được thứ này, mất thứ kia | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/01-kien-truc-la-gi.md) |
| Architectural decision | Quyết định kiến trúc | Lựa chọn phạm vi rộng, khó đảo ngược | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/02-kien-truc-va-thiet-ke.md) |
| Functional architecture | Kiến trúc chức năng | Khối chức năng, trách nhiệm, luồng – trung lập công nghệ | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md) |
| Conway's law | Định luật Conway | Cấu trúc hệ thống phản chiếu cấu trúc giao tiếp của tổ chức | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/03-kien-truc-chuc-nang.md) |
| Dependency Inversion Principle (DIP) | Nguyên lý đảo ngược phụ thuộc | Cả cấp cao và cấp thấp phụ thuộc interface | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/04-trach-nhiem-va-phu-thuoc.md) |
| API | Giao diện lập trình ứng dụng | Hợp đồng thao tác, dữ liệu, lỗi, phiên bản | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md) |
| REST / RPC (gRPC) | REST / Gọi thủ tục từ xa | Hai kiểu API đồng bộ | [M8](modules/M8-kien-truc/C1-nen-tang-kien-truc/05-interface-va-api.md) |
| Architectural style | Kiểu kiến trúc | Mẫu tổ chức có tên và đánh đổi đã biết | [M8 Chương 2](modules/M8-kien-truc/C2-kieu-kien-truc/00-tong-quan.md) |
| Layered / Hexagonal / Clean architecture | Phân tầng / Lục giác / Kiến trúc sạch | Tổ chức theo tầng; biến thể đặt miền ở tâm | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/01-layered.md) |
| Layer / Tier | Tầng logic / Tầng vật lý | Trong mã / trên máy khác nhau | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/01-layered.md) |
| Client-Server, Stateless | Khách – chủ, Phi trạng thái | Client yêu cầu, server phục vụ; server không nhớ phiên | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/02-client-server.md) |
| Monolith / Modular monolith / Microservices | Nguyên khối / Nguyên khối dạng module / Vi dịch vụ | Một đơn vị triển khai / có ranh giới module / nhiều dịch vụ độc lập | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/03-monolith-microservices.md) |
| Event-driven architecture, Broker | Kiến trúc hướng sự kiện, Trung gian | Giao tiếp bằng phát/nhận sự kiện qua broker | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/04-event-driven.md) |
| Eventual consistency | Nhất quán cuối cùng | Dữ liệu các nơi khớp nhau sau một độ trễ | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/04-event-driven.md) |
| Outbox pattern | Mẫu hộp thư đi | Ghi sự kiện cùng transaction rồi mới đẩy lên broker | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/04-event-driven.md) |
| SOA, ESB (MR) | Kiến trúc hướng dịch vụ, Bus dịch vụ doanh nghiệp | Dịch vụ doanh nghiệp tái sử dụng qua bus | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/05-soa.md) |
| MVC / MVP / MVVM (MR) | Mô hình – Khung nhìn – Bộ điều khiển và biến thể | Mẫu cấu trúc giao diện người dùng | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/06-mvc.md) |
| Architecture Decision Record (ADR) | Hồ sơ quyết định kiến trúc | Tài liệu ngắn ghi một quyết định, bối cảnh, hệ quả | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/07-chon-kien-truc-adr.md) |
| Quality attribute scenario | Kịch bản thuộc tính chất lượng | NFR viết thành kích thích – phản hồi – thước đo | [M8](modules/M8-kien-truc/C2-kieu-kien-truc/07-chon-kien-truc-adr.md) |
| C4 model | Mô hình C4 | Context, Container, Component, Code | [M8](modules/M8-kien-truc/C3-c4-va-trien-khai/01-tong-quan-c4.md) |
| Container (C4) | Container (C4) | Đơn vị chạy/lưu trữ tách biệt – không phải Docker container | [M8](modules/M8-kien-truc/C3-c4-va-trien-khai/03-c4-container.md) |
| Network zone, DMZ | Vùng mạng, Vùng phi quân sự | Phân đoạn mạng có chính sách riêng | [M8](modules/M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) |
| Replica, Availability zone | Bản sao, Vùng khả dụng | Nhiều phiên bản chạy; trung tâm dữ liệu độc lập | [M8](modules/M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) |
| Egress proxy | Proxy kiểm soát đầu ra | Điểm duy nhất cho lưu lượng ra Internet | [M8](modules/M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md) |

## M9 – Tích hợp
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| End-to-end analysis chain | Chuỗi phân tích đầu–cuối | Trình tự gợi ý tám bước từ bài toán tới kiến trúc | [M9](modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/01-chuoi-phan-tich.md) |
| Cross-model traceability | Truy vết xuyên mô hình | Đi từ phần tử mô hình này tới phần tử tương ứng ở mô hình khác | [M9](modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md) |
| Impact analysis | Phân tích tác động | Liệt kê phần tử bị ảnh hưởng bởi một thay đổi | [M9](modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/02-truy-vet-xuyen-mo-hinh.md) |
| Consistency checking | Kiểm tra nhất quán | Đối chiếu mô hình theo quy tắc để tìm mâu thuẫn, thiếu, thừa | [M9](modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md) |
| Concern | Mối quan tâm | Điều một bên liên quan cần biết về hệ thống | [M9](modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/04-chon-so-do-goc-nhin.md) |

## Thuật ngữ của case study BankAssist
| English | Tiếng Việt | Định nghĩa ngắn | Học ở |
|---|---|---|---|
| Large Language Model (LLM) | Mô hình ngôn ngữ lớn | Mô hình AI hiểu và sinh văn bản | [Case study](case-study/bankassist.md) |
| Retrieval-Augmented Generation (RAG) | Sinh có truy xuất bổ trợ | Tìm tài liệu liên quan rồi mới sinh câu trả lời | [Case study](case-study/bankassist.md), [ADR-03](modules/M8-kien-truc/C2-kieu-kien-truc/07-chon-kien-truc-adr.md) |
| One-Time Password (OTP) | Mật khẩu dùng một lần | Mã xác thực ngắn hạn gửi qua SMS | [Case study](case-study/bankassist.md) |
| Masking | Che dữ liệu | Thay dữ liệu nhạy cảm bằng ký hiệu trước khi gửi ra ngoài | [Case study](case-study/bankassist.md) (NFR-03, ADR-04) |
| Handoff | Chuyển giao | Chuyển hội thoại từ trợ lý sang nhân viên | [Case study](case-study/bankassist.md) (FR-12) |
| Audit log (append-only) | Nhật ký kiểm toán (chỉ ghi thêm) | Bản ghi không sửa được về ai làm gì | [Case study](case-study/bankassist.md) (FR-13, NFR-06) |
