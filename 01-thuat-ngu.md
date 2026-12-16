# Bảng thuật ngữ (Glossary)

Bảng này dùng để **tra cứu**. Mỗi thuật ngữ sẽ được giải thích kỹ trong đúng buổi học của nó, nên bạn chưa cần đọc hết ngay. Thuật ngữ được nhóm theo module, cột cuối ghi buổi học giới thiệu thuật ngữ đó.

## M1 – Tư duy hệ thống

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ với khái niệm khác | Buổi |
|---|---|---|---|---|
| System | Hệ thống | Tập hợp các phần tử liên kết với nhau, được tổ chức để cùng đạt một mục đích | Gồm subsystem/component; có boundary; nằm trong environment | M1-S1 |
| Element | Phần tử | Bất kỳ "thứ" nào nằm trong hệ thống: người, phần mềm, dữ liệu, quy tắc | Khái niệm chung nhất; component là phần tử ở mức chi tiết đang xét | M1-S1 |
| Subsystem | Hệ thống con | Một phần của hệ thống lớn, bản thân nó cũng là một hệ thống | Kết quả của phân rã (decomposition) | M1-S1 |
| Component | Thành phần | Phần tử mà ta không chia nhỏ thêm ở mức trừu tượng đang xét | Mang nghĩa hẹp hơn trong UML Component Diagram và C4 | M1-S1 |
| Environment | Môi trường | Mọi thứ bên ngoài hệ thống có tác động qua lại với hệ thống | Ngăn cách với hệ thống bởi boundary | M1-S1 |
| Boundary | Ranh giới | Đường phân định cái gì thuộc hệ thống, cái gì không | Xác định phạm vi (scope); thể hiện trong Context Diagram | M1-S1 |
| Interface | Giao diện | Điểm mà hệ thống (hoặc hệ thống con) trao đổi với bên ngoài | Nằm trên boundary; về sau hiện thực thành API | M1-S1 |
| Input–Process–Output (IPO) | Đầu vào – Xử lý – Đầu ra | Mô hình cơ bản: hệ thống nhận đầu vào, biến đổi, tạo đầu ra | Nền tảng của DFD; mở rộng thêm feedback | M1-S1 |
| Feedback Loop | Vòng phản hồi | Đầu ra được đưa ngược lại để ảnh hưởng đến đầu vào hoặc xử lý | Có hai loại: cân bằng (balancing) và tăng cường (reinforcing) | M1-S2 |
| Control | Điều khiển | Cơ chế so sánh kết quả với mục tiêu và điều chỉnh | Dựa trên feedback | M1-S2 |
| Open System | Hệ thống mở | Hệ thống trao đổi thường xuyên với môi trường | Hầu hết hệ thống thông tin là hệ thống mở | M1-S2 |
| Closed System | Hệ thống đóng | Hệ thống (gần như) không trao đổi với môi trường | Hiếm gặp trong thực tế; thường chỉ "tương đối đóng" | M1-S2 |
| Static Structure | Cấu trúc tĩnh | Hệ thống **gồm những gì** và chúng liên kết ra sao | Class, ERD, Component Diagram | M1-S2 |
| Dynamic Behavior | Hành vi động | Hệ thống **thay đổi và phản ứng** theo thời gian ra sao | Sequence, Activity, State Machine | M1-S2 |
| Systems Thinking | Tư duy hệ thống | Hiểu một thứ bằng cách xem các mối quan hệ và tổng thể | Bổ sung cho analytical thinking | M1-S3 |
| Analytical Thinking | Tư duy phân tích | Hiểu một thứ bằng cách chia nhỏ và xem từng phần | Bổ sung cho systems thinking | M1-S3 |
| Systems Analysis | Phân tích hệ thống | Hiểu vấn đề và xác định hệ thống **phải làm gì** | Đầu ra là yêu cầu và mô hình nghiệp vụ | M1-S3 |
| Systems Design | Thiết kế hệ thống | Xác định hệ thống **sẽ được xây như thế nào** | Đầu vào là kết quả phân tích | M1-S3 |
| Stakeholder | Bên liên quan | Người hoặc tổ chức bị ảnh hưởng bởi, hoặc ảnh hưởng tới, hệ thống | Nguồn của yêu cầu | M1-S1 (giới thiệu), M4-S1 |

## M2 – Phân rã

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| Decomposition | Phân rã | Chia một thứ phức tạp thành các phần nhỏ hơn | Ngược lại là tổng hợp (composition) | M2-S1 |
| Functional Decomposition | Phân rã chức năng | Chia theo **việc hệ thống làm** | Thể hiện bằng FDD | M2-S1 |
| Hierarchical Decomposition | Phân rã phân cấp | Chia thành nhiều tầng cha – con | Bao trùm phân rã chức năng | M2-S1 |
| Top-down / Bottom-up | Từ trên xuống / Từ dưới lên | Đi từ tổng thể xuống chi tiết, hoặc ngược lại | Thường kết hợp cả hai | M2-S1 |
| Abstraction | Trừu tượng hóa | Giữ lại cái cốt lõi, giấu chi tiết không cần ở mức đang xét | Tạo nên các mức chi tiết (levels of detail) | M2-S1 |
| Separation of Concerns | Tách biệt mối quan tâm | Mỗi phần chỉ lo một khía cạnh | Dẫn tới modularity | M2-S1 |
| Modularity | Tính module | Hệ thống được tạo từ các khối độc lập, thay thế được | Đo bằng cohesion và coupling | M2-S1 |
| Cohesion | Độ kết dính | Mức độ các phần bên trong một module cùng phục vụ một mục đích | Càng **cao** càng tốt | M2-S1 |
| Coupling | Độ phụ thuộc (độ ghép nối) | Mức độ các module phụ thuộc vào nhau | Càng **thấp** càng tốt | M2-S1 |
| Mind Map | Sơ đồ tư duy | Sơ đồ tỏa nhánh để khám phá ý tưởng | Không có ngữ nghĩa chặt chẽ | M2-S2 |
| System Context Diagram | Sơ đồ ngữ cảnh | Hệ thống là một khối duy nhất, cùng các tác nhân ngoài và luồng trao đổi | Chính là DFD mức 0; tương ứng C4 tầng 1 | M2-S2 |
| Functional Decomposition Diagram (FDD) | Sơ đồ phân rã chức năng | Cây chức năng từ tổng quát đến chi tiết | Không phải Feature-Driven Development | M2-S2 |
| Hierarchy Chart | Sơ đồ phân cấp | Cây module của chương trình và quan hệ gọi nhau | Gần với structure chart trong lập trình cấu trúc | M2-S2 |
| Work Breakdown Structure (WBS) | Cấu trúc phân chia công việc | Cây **công việc dự án** cần làm để tạo ra sản phẩm | Khác FDD: WBS chia **công việc**, FDD chia **chức năng** | M2-S2 |

## M3 – SDLC

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| SDLC (Systems Development Life Cycle) | Vòng đời phát triển hệ thống | Các giai đoạn từ khi có ý tưởng đến khi vận hành và loại bỏ hệ thống | Khung chung; các mô hình phát triển tổ chức nó theo cách khác nhau | M3 |
| Feasibility Study | Nghiên cứu khả thi | Đánh giá có nên làm và có làm được không (kỹ thuật, kinh tế, vận hành, pháp lý, thời gian) | Thuộc giai đoạn Planning | M3 |
| Waterfall | Mô hình thác nước | Các giai đoạn tuần tự, xong giai đoạn này mới sang giai đoạn kia | Đối lập với Iterative/Agile | M3 |
| Iterative | Lặp | Lặp lại chu trình để **tinh chỉnh** dần sản phẩm | Thường đi cùng incremental | M3 |
| Incremental | Tăng dần | Giao sản phẩm theo **từng phần** chức năng | Khác iterative: thêm phần mới, không làm lại phần cũ | M3 |
| Spiral | Xoắn ốc | Mỗi vòng lặp xoay quanh việc **phân tích rủi ro** | Boehm, 1986 | M3 |
| Agile | Linh hoạt | Họ các phương pháp dựa trên Agile Manifesto: giao sớm, thích nghi thay đổi | Scrum, Kanban, XP là phương pháp cụ thể | M3 |
| Prototyping | Làm mẫu thử | Xây bản thử nhanh để hiểu và kiểm tra yêu cầu | Vừa là mô hình phát triển, vừa là kỹ thuật thu thập yêu cầu | M3, M4 |
| Methodology | Phương pháp luận | Bộ quy trình, vai trò, sản phẩm để tổ chức việc phát triển | **Không** phải ngôn ngữ mô hình (UML không phải methodology) | M3 |

## M4 – Kỹ nghệ yêu cầu

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| Requirement | Yêu cầu | Một khả năng hoặc điều kiện mà hệ thống phải có hoặc phải thỏa mãn | Nguồn gốc của mọi mô hình | M4-S1 |
| Business Requirement | Yêu cầu nghiệp vụ | Mục tiêu ở cấp tổ chức (vì sao làm dự án) | Cấp cao nhất | M4-S1 |
| Stakeholder Requirement | Yêu cầu bên liên quan | Nhu cầu của một nhóm bên liên quan cụ thể | Cầu nối giữa nghiệp vụ và hệ thống | M4-S1 |
| Functional Requirement (FR) | Yêu cầu chức năng | Hệ thống **phải làm gì** | Thể hiện qua use case, user story | M4-S1 |
| Non-functional Requirement (NFR) | Yêu cầu phi chức năng | Hệ thống phải **tốt đến mức nào** (hiệu năng, bảo mật, khả dụng…) | Ảnh hưởng mạnh tới kiến trúc | M4-S1 |
| Constraint | Ràng buộc | Giới hạn bắt buộc phải tuân theo (pháp lý, công nghệ, ngân sách) | Thu hẹp không gian giải pháp | M4-S1 |
| Assumption | Giả định | Điều được coi là đúng nhưng chưa kiểm chứng | Là rủi ro nếu sai | M4-S1 |
| Elicitation | Thu thập (khơi gợi) yêu cầu | Quá trình khám phá yêu cầu từ bên liên quan | Phỏng vấn, workshop, quan sát… | M4-S2 |
| Prioritization (MoSCoW) | Ưu tiên hóa | Must / Should / Could / Won't (this time) | Quyết định phạm vi phát hành | M4-S2 |
| Validation | Xác nhận | "Có đang xây **đúng thứ** cần xây?" (đúng nhu cầu) | Khác verification | M4-S2 |
| Verification | Kiểm chứng | "Có đang xây **đúng cách**?" (đúng đặc tả) | Khác validation | M4-S2 |
| Use Case | Ca sử dụng | Chuỗi tương tác giữa tác nhân và hệ thống để đạt một mục tiêu | Có dạng đặc tả văn bản và dạng sơ đồ UML | M4-S3 |
| User Story | Câu chuyện người dùng | "Là [vai trò], tôi muốn [mục tiêu] để [lợi ích]" | Đơn vị yêu cầu trong Agile | M4-S3 |
| Acceptance Criteria | Tiêu chí chấp nhận | Điều kiện kiểm thử được để coi một yêu cầu là hoàn thành | Thường viết theo Given–When–Then (Gherkin) | M4-S3 |
| Requirements Traceability Matrix (RTM) | Ma trận truy vết yêu cầu | Bảng nối yêu cầu với nguồn gốc, thiết kế, mã nguồn và test | Công cụ giữ tính nhất quán | M4-S3 |

## M5 – Mô hình quy trình

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| Flowchart | Lưu đồ | Sơ đồ các bước và rẽ nhánh theo **luồng điều khiển** | Đơn giản, không chuẩn hóa chặt | M5-S1 |
| Data Flow Diagram (DFD) | Sơ đồ luồng dữ liệu | Process, data store, external entity và data flow; **không** thể hiện thứ tự hay điều kiện | Context Diagram là DFD mức 0 | M5-S1 |
| Balancing | Cân bằng (DFD) | Luồng vào/ra của process cha phải khớp với sơ đồ con | Quy tắc nhất quán của DFD | M5-S1 |
| BPMN | Ký pháp mô hình quy trình nghiệp vụ | Chuẩn OMG cho quy trình nghiệp vụ: event, activity, gateway, flow, pool, lane | Chuẩn hóa hơn swimlane | M5-S2 |
| Swimlane Diagram | Sơ đồ làn bơi | Quy trình chia theo làn, mỗi làn là một vai trò | Khái niệm được BPMN và UML Activity dùng lại | M5-S2 |
| Activity Diagram | Sơ đồ hoạt động (UML) | Luồng hành động, rẽ nhánh, song song (fork/join) | Gần với flowchart nhưng có ngữ nghĩa chuẩn | M5-S2, M7 |
| Decision Tree | Cây quyết định | Các điều kiện xét lần lượt, dẫn tới hành động | Dễ đọc khi điều kiện có thứ tự | M5-S3 |
| Decision Table | Bảng quyết định | Mọi tổ hợp điều kiện → hành động | Đảm bảo không bỏ sót tổ hợp | M5-S3 |

## M6 – Mô hình dữ liệu

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| Conceptual / Logical / Physical Data Model | Mô hình dữ liệu khái niệm / logic / vật lý | Ba mức chi tiết: nghiệp vụ → cấu trúc độc lập DBMS → cài đặt cụ thể | Áp dụng abstraction vào dữ liệu | M6-S1 |
| Entity Relationship Diagram (ERD) | Sơ đồ thực thể – liên kết | Thực thể, thuộc tính và quan hệ giữa chúng | Chen (1976); ký hiệu Crow's Foot phổ biến | M6-S1 |
| Entity | Thực thể | "Thứ" mà hệ thống cần lưu thông tin | Thường tương ứng data store trong DFD | M6-S1 |
| Attribute | Thuộc tính | Một đặc điểm của thực thể | Được mô tả trong Data Dictionary | M6-S1 |
| Cardinality | Bản số | Số lượng tối đa thực thể tham gia quan hệ (1:1, 1:N, M:N) | Đi cùng optionality (tối thiểu) | M6-S1 |
| Primary Key (PK) | Khóa chính | Thuộc tính định danh duy nhất mỗi bản ghi | Được FK tham chiếu | M6-S2 |
| Foreign Key (FK) | Khóa ngoại | Thuộc tính tham chiếu PK của bảng khác | Hiện thực quan hệ | M6-S2 |
| Normalization (1NF/2NF/3NF) | Chuẩn hóa | Quy trình loại bỏ dư thừa và bất thường khi cập nhật | Dựa trên phụ thuộc hàm (functional dependency) | M6-S2 |
| Data Dictionary | Từ điển dữ liệu | Danh mục định nghĩa mọi phần tử dữ liệu | Nguồn thống nhất tên gọi | M6-S3 |
| CRUD Matrix | Ma trận CRUD | Process/use case × thực thể, ghi Create/Read/Update/Delete | Nối mô hình quy trình với mô hình dữ liệu | M6-S3 |

## M7 – UML

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| UML (Unified Modeling Language) | Ngôn ngữ mô hình hóa thống nhất | **Ngôn ngữ** ký hiệu chuẩn của OMG (bản 2.5.1) | **Không** phải phương pháp luận hay SDLC | M7-S1 |
| Structure Diagram | Sơ đồ cấu trúc | Thể hiện cấu trúc tĩnh | Class, Object, Component, Package, Deployment, Composite Structure, Profile | M7 |
| Behavior Diagram | Sơ đồ hành vi | Thể hiện hành vi động | Use Case, Activity, State Machine, cùng nhóm con Interaction | M7 |
| Interaction Diagram | Sơ đồ tương tác | Nhóm con của Behavior: các đối tượng trao đổi thông điệp | Sequence, Communication, Interaction Overview, Timing | M7-S2 |
| Actor | Tác nhân | Vai trò bên ngoài tương tác với hệ thống | Tương ứng external entity trong DFD | M7-S1 |
| Include / Extend | Bao gồm / Mở rộng | Quan hệ giữa các use case: bắt buộc / có điều kiện | Lỗi rất hay gặp khi dùng | M7-S1 |
| Association / Aggregation / Composition | Liên kết / Kết tập / Hợp thành | Các mức gắn bó giữa các lớp | Composition: phần mất khi tổng thể mất | M7-S1 |
| Generalization | Tổng quát hóa | Quan hệ "là một loại của" (kế thừa) | — | M7-S1 |
| Lifeline / Message | Đường đời / Thông điệp | Thành phần chính của Sequence Diagram | Message tương ứng operation trong Class | M7-S2 |
| State / Transition | Trạng thái / Chuyển trạng thái | Tình trạng của đối tượng và sự kiện làm nó đổi tình trạng | State Machine Diagram | M7-S2 |

## M8 – Kiến trúc

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| Software Architecture | Kiến trúc phần mềm | Các quyết định cấu trúc **quan trọng, khó thay đổi**: các khối, quan hệ, nguyên tắc | Khác design (quyết định chi tiết hơn) | M8-S1 |
| Functional Architecture | Kiến trúc chức năng | Phân bổ chức năng vào các khối logic | Cầu nối giữa FDD và kiến trúc kỹ thuật | M8-S1 |
| Layered Architecture | Kiến trúc phân tầng | Chia theo tầng: trình bày, nghiệp vụ, dữ liệu | Áp dụng separation of concerns | M8-S1 |
| Client-Server | Khách – chủ | Client yêu cầu, server phục vụ | — | M8-S1 |
| Monolithic / Microservices | Nguyên khối / Vi dịch vụ | Một khối triển khai, hoặc nhiều dịch vụ nhỏ triển khai độc lập | Đánh đổi giữa sự đơn giản và khả năng mở rộng độc lập | M8-S1 |
| Event-Driven Architecture (EDA) | Kiến trúc hướng sự kiện | Thành phần giao tiếp qua sự kiện bất đồng bộ | Giảm coupling | M8-S1 |
| Service-Oriented Architecture (SOA) | Kiến trúc hướng dịch vụ | Chức năng doanh nghiệp đóng gói thành dịch vụ dùng chung | Tiền thân về tư tưởng của microservices | M8-S1 |
| MVC (Model–View–Controller) | Mô hình – Giao diện – Bộ điều khiển | Mẫu tách dữ liệu, hiển thị và điều khiển ở tầng ứng dụng | Mẫu thiết kế, phạm vi nhỏ hơn kiến trúc hệ thống | M8-S1 |
| API (Application Programming Interface) | Giao diện lập trình ứng dụng | Hợp đồng kỹ thuật để các phần mềm gọi nhau | Hiện thực của interface | M8-S2 |
| C4 Model | Mô hình C4 | Bốn tầng thu phóng: Context, Container, Component, Code | Bổ trợ cho UML, không thay thế | M8-S2 |
| Container (C4) | Container (theo C4) | Một khối **chạy được hoặc lưu dữ liệu** riêng (ứng dụng web, CSDL, …) | **Không** đồng nghĩa với Docker container | M8-S2 |
| Deployment Architecture | Kiến trúc triển khai | Phần mềm được đặt lên hạ tầng nào | UML Deployment Diagram | M8-S2 |
| Architecture Decision Record (ADR) | Bản ghi quyết định kiến trúc | Tài liệu ngắn: bối cảnh, quyết định, hệ quả | Lưu lý do thiết kế | M8-S1 |

## M9 – Tích hợp

| English | Tiếng Việt | Định nghĩa ngắn | Quan hệ | Buổi |
|---|---|---|---|---|
| Traceability | Khả năng truy vết | Nối được một phần tử ở mô hình này với phần tử tương ứng ở mô hình khác | RTM là công cụ chính | M9 |
| Consistency | Tính nhất quán | Các mô hình không mâu thuẫn nhau (tên, dữ liệu, luồng) | Tiêu chí đánh giá cuối ngày | M9 |
| View / Viewpoint | Góc nhìn | Mỗi sơ đồ thể hiện hệ thống từ một góc nhìn cho một nhóm người đọc | ISO/IEC/IEEE 42010 | M9 |
