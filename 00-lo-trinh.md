# Lộ trình một ngày: Phân tích và Thiết kế Hệ thống (Systems Analysis and Design – SA&D)

> **Phạm vi:** đây là chương trình **tổng quan chuyên sâu trong một ngày**. Học xong, bạn sẽ hiểu đúng bản chất các khái niệm, biết **chọn và áp dụng** đúng kỹ thuật mô hình hóa, và **tự xây được mô hình cơ bản** cho một hệ thống thực tế.
> Học xong bạn **chưa** đạt trình độ chuyên nghiệp. Muốn thành thạo thực sự (practical proficiency) thì cần thêm vài tháng làm dự án thật, được người có kinh nghiệm review, và đọc sâu các giáo trình ở mục 8.

Bộ tài liệu gồm:

| File | Nội dung |
|---|---|
| `00-lo-trinh.md` (file này) | Lộ trình, bản đồ phụ thuộc, thời khóa biểu, danh mục khái niệm, kế hoạch case study, đánh giá, tài liệu tham khảo |
| `01-thuat-ngu.md` | Bảng thuật ngữ Anh – Việt |
| `TIEN-DO.md` | Theo dõi tiến độ học |
| `bai-hoc/` | Bài học: **mỗi buổi một thư mục** (xem quy ước ở mục 7) |

---

## 1. Lộ trình tổng thể theo ba cấp độ

### Cấp 1 – Nền tảng (Foundation): *nhìn ra hệ thống*
Mục tiêu: có bộ khung tư duy để nhìn bất kỳ thứ gì như một hệ thống, biết chia nhỏ nó, và biết SA&D nằm ở đâu trong quá trình làm phần mềm.

| Module | Chủ đề | Câu hỏi cốt lõi |
|---|---|---|
| M1 | Tư duy hệ thống và khái niệm nền tảng | Hệ thống là gì, gồm những gì, ranh giới ở đâu, vận hành ra sao? |
| M2 | Giải quyết vấn đề và phân rã hệ thống | Làm sao chia một thứ phức tạp thành các phần dễ hiểu mà không làm mất quan hệ giữa chúng? |
| M3 | Vòng đời phát triển hệ thống (SDLC) | Phân tích và thiết kế diễn ra ở giai đoạn nào, và khác nhau thế nào giữa các mô hình phát triển? |

### Cấp 2 – Ứng dụng (Application): *mô tả hệ thống bằng mô hình*
Mục tiêu: biết thu thập yêu cầu, rồi mô tả hệ thống từ nhiều góc nhìn: quy trình, dữ liệu, hành vi, cấu trúc.

| Module | Chủ đề | Góc nhìn |
|---|---|---|
| M4 | Kỹ nghệ yêu cầu (Requirements Engineering) | Hệ thống **phải làm gì** và **tốt đến mức nào** |
| M5 | Mô hình hóa quy trình (Process Modeling) | Công việc **diễn ra theo trình tự nào** |
| M6 | Mô hình hóa dữ liệu (Data Modeling) | Hệ thống **cần nhớ những gì** |
| M7 | UML | Ngôn ngữ chung để vẽ **cấu trúc** và **hành vi** |

### Cấp 3 – Tích hợp (Integration): *thiết kế và ghép mọi mô hình lại*
Mục tiêu: chuyển từ "hiểu bài toán" sang "đề xuất giải pháp", và giữ cho mọi mô hình nhất quán với nhau.

| Module | Chủ đề | Câu hỏi cốt lõi |
|---|---|---|
| M8 | Kiến trúc và thiết kế hệ thống | Chia hệ thống thành những khối nào, chúng giao tiếp ra sao, chạy ở đâu? |
| M9 | Tích hợp và mô hình hóa đầu-cuối (End-to-End) | Từ bài toán kinh doanh đến thiết kế triển khai, các mô hình nối với nhau thế nào? |
| Cuối ngày | Bài đánh giá tổng hợp | Tự phân tích một hệ thống lạ |

---

## 2. Bản đồ phụ thuộc kiến thức (Dependency Map)

Mũi tên `A --> B` nghĩa là **cần hiểu A trước khi học B**. Đường nét đứt là quan hệ "bổ trợ" (không bắt buộc học trước).

```mermaid
flowchart TD
    M1["M1. Tư duy hệ thống<br/>(Systems Thinking)"]
    M2["M2. Phân rã hệ thống<br/>(Decomposition)"]
    M3["M3. Vòng đời SDLC"]
    M4["M4. Kỹ nghệ yêu cầu<br/>(Requirements)"]
    M5["M5. Mô hình quy trình<br/>(Process Modeling)"]
    M6["M6. Mô hình dữ liệu<br/>(Data Modeling)"]
    M7["M7. UML"]
    M8["M8. Kiến trúc<br/>(Architecture)"]
    M9["M9. Tích hợp đầu-cuối<br/>(End-to-End)"]
    FA["Bài đánh giá cuối ngày"]

    M1 --> M2
    M1 --> M3
    M2 --> M4
    M3 --> M4
    M4 --> M5
    M4 --> M6
    M5 --> M7
    M6 --> M7
    M2 --> M8
    M7 --> M8
    M5 --> M9
    M6 --> M9
    M8 --> M9
    M9 --> FA
    M5 -.->|"CRUD matrix nối quy trình với dữ liệu"| M6
    M2 -.->|"Context Diagram là tầng C4 đầu tiên"| M8
```

**Cách đọc bản đồ:**
- **M1 → M2:** muốn phân rã thì phải biết hệ thống, hệ thống con, ranh giới là gì.
- **M3 → M4:** yêu cầu là đầu ra của giai đoạn phân tích trong SDLC, nên phải biết SDLC trước.
- **M4 → M5, M6:** mọi mô hình quy trình và dữ liệu đều phải truy vết (trace) được về một yêu cầu.
- **M5, M6 → M7:** UML Activity Diagram là "họ hàng" của flowchart; UML Class Diagram là "họ hàng" của ERD. Học cái quen trước, cái chuẩn hóa sau.
- **M7 → M8:** kiến trúc dùng Component Diagram và Deployment Diagram của UML, cùng với mô hình C4.
- **M9** gom tất cả lại thành một chuỗi phân tích liền mạch.

---

## 3. Thời khóa biểu chi tiết (khoảng 08:00 – 21:45)

Tổng khoảng **10,5 giờ học** và **3 giờ nghỉ**. Thời lượng phân bổ theo mức quan trọng: yêu cầu, quy trình, dữ liệu và tích hợp chiếm nhiều thời gian nhất. Các ký hiệu UML ít dùng chỉ học ở mức **nhận biết**.

Ký hiệu cột "Mức": **N** = nắm vững, áp dụng được; **B** = nhận biết, đọc hiểu được.

### Buổi sáng

| Giờ | Buổi | Mục tiêu | Khái niệm | Sơ đồ / kỹ thuật thực hành | Kết quả mong đợi | Bài tập ngắn |
|---|---|---|---|---|---|---|
| 08:00–08:10 | **S0. Định hướng** | Nắm bức tranh chung và case study | Mục tiêu ngày học, case study BankAssist | Đọc lộ trình | Biết mình sẽ học gì, theo thứ tự nào | — |
| 08:10–08:40 | **M1-S1. Hệ thống, ranh giới, IPO** | Nhìn một thứ bất kỳ như một hệ thống | System, Subsystem, Component, Environment, Boundary, Interface, IPO | Sơ đồ ranh giới, sơ đồ IPO | Vẽ được ranh giới BankAssist và chỉ ra Input/Output | Phân loại 10 thứ: trong hay ngoài ranh giới |
| 08:40–09:05 | **M1-S2. Hành vi hệ thống** | Hiểu hệ thống tự điều chỉnh và thay đổi thế nào | Feedback loop, control, mở/đóng, cấu trúc tĩnh và hành vi động | Sơ đồ vòng phản hồi | Chỉ ra được vòng phản hồi trong hệ thống chống gian lận | Vẽ 1 vòng phản hồi cân bằng |
| 09:05–09:25 | **M1-S3. Vị trí của SA&D** | Phân biệt cách tư duy và vai trò | Tư duy hệ thống và tư duy phân tích, Phân tích và Thiết kế, SA&D trong kỹ nghệ phần mềm | Bảng so sánh | Nói được việc nào là phân tích, việc nào là thiết kế | Phân loại 8 hoạt động |
| 09:25–09:35 | *Nghỉ* | | | | | |
| 09:35–10:05 | **M2-S1. Tư duy phân rã** | Biết cách chia nhỏ hệ thống đúng cách | Giải quyết vấn đề, top-down, bottom-up, phân rã chức năng/phân cấp, trừu tượng hóa, tách biệt mối quan tâm, tính module, cohesion, coupling | Cây phân rã | Đánh giá được một cách chia là tốt hay tệ | Chấm cohesion/coupling cho 2 phương án chia |
| 10:05–10:40 | **M2-S2. Kỹ thuật phân rã** | Vẽ được bốn loại sơ đồ phân rã | Mind Map, Context Diagram, FDD, Hierarchy Chart, WBS | **Context Diagram và FDD của BankAssist** | Có Context Diagram và FDD cấp 2 | Vẽ FDD; phân biệt FDD với WBS |
| 10:40–11:20 | **M3. SDLC** | Đặt SA&D vào vòng đời dự án | 7 giai đoạn SDLC; Waterfall, Iterative, Incremental, Spiral, Agile, Prototyping | Bảng so sánh, sơ đồ vòng đời | Chọn được mô hình phù hợp và giải thích được | Chọn mô hình cho BankAssist |
| 11:20–11:30 | *Nghỉ* | | | | | |
| 11:30–11:55 | **M4-S1. Loại yêu cầu và bên liên quan** | Phân loại yêu cầu đúng | Yêu cầu nghiệp vụ, yêu cầu bên liên quan, yêu cầu chức năng (FR), phi chức năng (NFR), ràng buộc, giả định, phân tích bên liên quan | Ma trận quyền lực–quan tâm (Power/Interest Grid) | Lập được danh sách stakeholder BankAssist | Phân loại 12 câu yêu cầu |
| 11:55–12:20 | **M4-S2. Thu thập và quản lý yêu cầu** | Biến lời nói mơ hồ thành yêu cầu kiểm thử được | Kỹ thuật thu thập (elicitation), MoSCoW, xác nhận (validation) và kiểm chứng (verification) | Bảng ưu tiên | Viết lại yêu cầu mơ hồ theo tiêu chí SMART | Sửa 5 yêu cầu tệ |
| 12:20–12:50 | **M4-S3. Use case, user story, RTM** | Đặc tả yêu cầu có cấu trúc | Use case, user story, tiêu chí chấp nhận (Gherkin), RTM | Đặc tả use case "Chuyển tiền" | Có 1 use case đầy đủ và RTM rút gọn | Viết 3 user story kèm tiêu chí chấp nhận |
| 12:50–13:50 | *Nghỉ trưa* | | | | | |

### Buổi chiều

| Giờ | Buổi | Mục tiêu | Khái niệm | Sơ đồ / kỹ thuật thực hành | Kết quả mong đợi | Bài tập ngắn |
|---|---|---|---|---|---|---|
| 13:50–14:20 | **M5-S1. Flowchart và DFD** | Phân biệt luồng điều khiển với luồng dữ liệu | Flowchart, DFD (mức 0, 1), ký hiệu Gane-Sarson / Yourdon-DeMarco, cân bằng DFD (balancing) | **DFD mức 1 của BankAssist** | Vẽ DFD cân bằng với Context Diagram | Tìm lỗi trong một DFD sai |
| 14:20–14:55 | **M5-S2. BPMN, Swimlane, Activity** | Mô hình quy trình nhiều vai trò | BPMN (event, activity, gateway, pool/lane), Swimlane, UML Activity | **BPMN "Chuyển tiền có OTP"** | Vẽ được luồng chính, luồng rẽ nhánh và luồng ngoại lệ | Thêm luồng "OTP hết hạn" |
| 14:55–15:20 | **M5-S3. Bảng quyết định và cây quyết định** | Mô hình hóa logic nghiệp vụ phức tạp | Decision Tree, Decision Table | Bảng quyết định "Có cần xác thực thêm?" | Bao phủ đủ mọi tổ hợp điều kiện | Rút gọn một bảng quyết định |
| 15:20–15:30 | *Nghỉ* | | | | | |
| 15:30–15:55 | **M6-S1. Nền tảng mô hình dữ liệu và ERD** | Xác định thực thể và quan hệ | Mô hình khái niệm/logic/vật lý, ERD, thực thể, thuộc tính, quan hệ, bản số (cardinality) | **ERD của BankAssist** | ERD 6–8 thực thể, đúng bản số | Xác định bản số cho 5 cặp quan hệ |
| 15:55–16:25 | **M6-S2. Khóa và chuẩn hóa** | Thiết kế dữ liệu không dư thừa | PK, FK, 1NF, 2NF, 3NF, nền tảng CSDL quan hệ | Chuẩn hóa một bảng thô | Đưa được bảng về 3NF | Chuẩn hóa bảng "lịch sử hội thoại" |
| 16:25–16:45 | **M6-S3. Từ điển dữ liệu và CRUD** | Nối dữ liệu với quy trình | Data Dictionary, CRUD Matrix | **CRUD matrix** của các process trong DFD và các thực thể trong ERD | Phát hiện thực thể "mồ côi" | Điền ma trận CRUD |
| 16:45–16:55 | *Nghỉ* | | | | | |
| 16:55–17:25 | **M7-S1. Tổng quan UML, Use Case, Class, Object** | Hiểu UML là ngôn ngữ, không phải phương pháp | 14 loại sơ đồ UML 2.5.1, Use Case Diagram, Class Diagram, Object Diagram | **Use Case Diagram và Class Diagram** | Phân biệt include/extend; association/aggregation/composition | Sửa một Use Case Diagram sai |
| 17:25–18:00 | **M7-S2. Sơ đồ tương tác và trạng thái** | Mô hình hóa hành vi động | Sequence, Communication, State Machine (N); Interaction Overview, Timing (B) | **Sequence "Chuyển tiền"**, **State Machine "Phiên hội thoại"** | Sequence nhất quán với Class Diagram | Vẽ máy trạng thái "Giao dịch" |
| 18:00–18:25 | **M7-S3. Sơ đồ cấu trúc cấp hệ thống** | Mô hình hóa cấu trúc triển khai | Component, Package, Deployment (N); Composite Structure, Profile (B) | Component Diagram | Đọc được mọi loại sơ đồ UML | Ghép đúng tên sơ đồ với câu hỏi nó trả lời |
| 18:25–19:05 | *Nghỉ tối* | | | | | |
| 19:05–19:35 | **M8-S1. Kiến trúc và các kiểu kiến trúc** | Chọn kiểu kiến trúc có lý do | Kiến trúc và thiết kế, kiến trúc chức năng, Layered, Client-Server, Monolith và Microservices, Event-Driven, SOA, MVC | Bảng đánh đổi (trade-off) | Chọn kiến trúc cho BankAssist và giải thích | Viết 1 ADR ngắn |
| 19:35–20:00 | **M8-S2. C4, giao diện và triển khai** | Mô tả kiến trúc theo nhiều tầng thu phóng | Interface, API, trách nhiệm và phụ thuộc thành phần, C4 (Context, Container, Component, Code), kiến trúc triển khai | **C4 Container** và **Deployment Diagram** | Biết khi nào dùng C4, khi nào dùng UML | Vẽ C4 Container |
| 20:00–20:35 | **M9. Tích hợp đầu-cuối** | Nối toàn bộ mô hình lại | Chuỗi phân tích 11 bước, truy vết xuyên mô hình, kiểm tra tính nhất quán | Bảng kiểm tra nhất quán | Tự kiểm tra chéo bộ mô hình BankAssist | Tìm 5 điểm mâu thuẫn được cài sẵn |
| 20:35–21:35 | **Đánh giá cuối ngày** | Tự phân tích một hệ thống lạ | Toàn bộ | Bạn tự chọn sơ đồ | Bộ mô hình kèm giải thích lựa chọn | Bài tập tổng hợp (mục 6) |
| 21:35–21:45 | **Tổng kết** | Củng cố, lên kế hoạch học tiếp | — | — | Biết điểm mạnh, điểm yếu, bước học tiếp theo | Tự đánh giá |

> **Lưu ý:** thời khóa biểu chỉ là gợi ý. Nếu một buổi chưa vững thì nên kéo dài buổi đó và rút ngắn các sơ đồ UML mức **B**, đừng rút ngắn M4, M5, M6 hay M9.

---

## 4. Danh mục khái niệm và sơ đồ

Cột "Cấp": 1 = Nền tảng, 2 = Ứng dụng, 3 = Tích hợp. Cột "Mức": N = nắm vững, B = nhận biết.

### M1 – Tư duy hệ thống
| Khái niệm | Cấp | Mức |
|---|---|---|
| Hệ thống (System), hệ thống con (Subsystem), thành phần (Component) | 1 | N |
| Môi trường (Environment), ranh giới (Boundary), giao diện (Interface) | 1 | N |
| Đầu vào – Xử lý – Đầu ra (Input–Process–Output, IPO) | 1 | N |
| Vòng phản hồi (Feedback Loop), cơ chế điều khiển (Control) | 1 | N |
| Hệ thống mở và hệ thống đóng (Open/Closed System) | 1 | N |
| Cấu trúc tĩnh và hành vi động (Static Structure / Dynamic Behavior) | 1 | N |
| Tư duy hệ thống và tư duy phân tích (Systems Thinking / Analytical Thinking) | 1 | N |
| Phân tích hệ thống và thiết kế hệ thống (Systems Analysis / Systems Design) | 1 | N |

### M2 – Phân rã
| Khái niệm / Kỹ thuật | Cấp | Mức |
|---|---|---|
| Phương pháp giải quyết vấn đề (Problem-solving) | 1 | N |
| Từ trên xuống, từ dưới lên (Top-down / Bottom-up) | 1 | N |
| Phân rã chức năng, phân rã phân cấp (Functional / Hierarchical Decomposition) | 1 | N |
| Trừu tượng hóa và mức chi tiết (Abstraction, Levels of Detail) | 1 | N |
| Tách biệt mối quan tâm (Separation of Concerns) | 1 | N |
| Tính module, độ kết dính, độ phụ thuộc (Modularity, Cohesion, Coupling) | 1 | N |
| Sơ đồ tư duy (Mind Map) | 1 | N |
| Sơ đồ ngữ cảnh (System Context Diagram) | 1 | N |
| Sơ đồ phân rã chức năng (Functional Decomposition Diagram, FDD)* | 1 | N |
| Sơ đồ phân cấp (Hierarchy Chart) | 1 | B |
| Cấu trúc phân chia công việc (Work Breakdown Structure, WBS) | 1 | N |

\* Trong tài liệu này, **FDD = Functional Decomposition Diagram**. Đừng nhầm với **Feature-Driven Development**, một phương pháp phát triển Agile cũng viết tắt là FDD.

### M3 – SDLC
| Khái niệm | Cấp | Mức |
|---|---|---|
| 7 giai đoạn: lập kế hoạch và nghiên cứu khả thi, phân tích yêu cầu, thiết kế, hiện thực, kiểm thử, triển khai, bảo trì | 1 | N |
| Waterfall, Iterative, Incremental, Spiral, Agile, Prototyping | 1 | N |
| Quan hệ giữa SDLC, phương pháp luận phát triển và kỹ thuật SA&D | 1 | N |

### M4 – Kỹ nghệ yêu cầu
| Khái niệm / Kỹ thuật | Cấp | Mức |
|---|---|---|
| Yêu cầu nghiệp vụ, yêu cầu bên liên quan, yêu cầu chức năng, yêu cầu phi chức năng | 2 | N |
| Ràng buộc (Constraint), giả định (Assumption) | 2 | N |
| Xác định và phân tích bên liên quan (Stakeholder Analysis) | 2 | N |
| Kỹ thuật thu thập: phỏng vấn, hội thảo (workshop), quan sát, bảng hỏi, phân tích tài liệu, làm mẫu thử (prototyping) | 2 | N |
| Ưu tiên hóa yêu cầu (MoSCoW, Kano – B) | 2 | N |
| Xác nhận và kiểm chứng yêu cầu (Validation / Verification) | 2 | N |
| Use case, user story, tiêu chí chấp nhận (Acceptance Criteria) | 2 | N |
| Ma trận truy vết yêu cầu (Requirements Traceability Matrix, RTM) | 2 | N |

### M5 – Mô hình quy trình
| Sơ đồ | Câu hỏi nó trả lời | Cấp | Mức |
|---|---|---|---|
| Lưu đồ (Flowchart) | Các bước nối tiếp nhau thế nào? | 2 | N |
| Sơ đồ luồng dữ liệu (Data Flow Diagram, DFD) | Dữ liệu đi từ đâu, qua xử lý nào, lưu ở đâu? | 2 | N |
| BPMN 2.0 | Quy trình nghiệp vụ giữa nhiều bên diễn ra thế nào, theo chuẩn? | 2 | N |
| UML Activity Diagram | Luồng hành động, kể cả song song, của một use case hay thuật toán | 2 | N |
| Sơ đồ làn bơi (Swimlane Diagram) | Ai chịu trách nhiệm bước nào? | 2 | N |
| Cây quyết định (Decision Tree) | Quyết định theo trình tự các điều kiện | 2 | N |
| Bảng quyết định (Decision Table) | Mọi tổ hợp điều kiện dẫn đến hành động nào? | 2 | N |

### M6 – Mô hình dữ liệu
| Khái niệm / Kỹ thuật | Cấp | Mức |
|---|---|---|
| Mô hình dữ liệu khái niệm, logic, vật lý (Conceptual / Logical / Physical) | 2 | N |
| ERD: thực thể, thuộc tính, quan hệ, bản số (Cardinality), tính bắt buộc (Optionality) | 2 | N |
| Khóa chính, khóa ngoại (Primary Key / Foreign Key) | 2 | N |
| Chuẩn hóa 1NF, 2NF, 3NF (Normalization) | 2 | N |
| Nền tảng CSDL quan hệ (Relational Database) | 2 | N |
| Từ điển dữ liệu (Data Dictionary) | 2 | N |
| Ma trận CRUD (CRUD Matrix) | 2 | N |

### M7 – UML 2.5.1 (14 loại sơ đồ)
| Nhóm | Sơ đồ | Mức |
|---|---|---|
| Cấu trúc (Structure) | Class | N |
| | Object | N |
| | Component | N |
| | Package | N |
| | Deployment | N |
| | Composite Structure | B |
| | Profile | B |
| Hành vi (Behavior) | Use Case | N |
| | Activity | N |
| | State Machine | N |
| Hành vi → nhóm con Tương tác (Interaction) | Sequence | N |
| | Communication | N |
| | Interaction Overview | B |
| | Timing | B |

> Theo đặc tả OMG UML 2.5.1, Sequence, Communication, Interaction Overview và Timing là **nhóm con "Interaction Diagrams"** nằm trong nhóm Behavior. Đề bài liệt kê 7 + 7 sơ đồ; cách liệt kê đó vẫn đúng, chỉ là chưa thể hiện nhóm con này.

### M8 – Kiến trúc
| Khái niệm | Cấp | Mức |
|---|---|---|
| Kiến trúc hệ thống, kiến trúc và thiết kế, kiến trúc chức năng | 3 | N |
| Layered, Client-Server, Monolithic, Microservices, Event-Driven, SOA | 3 | N |
| MVC (mẫu thiết kế/kiến trúc ở tầng ứng dụng) | 3 | N |
| Interface, API, trách nhiệm và phụ thuộc của thành phần | 3 | N |
| Kiến trúc triển khai (Deployment Architecture) | 3 | N |
| Mô hình C4: Context, Container, Component, Code | 3 | N |
| Bản ghi quyết định kiến trúc (Architecture Decision Record, ADR) | 3 | B |

### M9 – Tích hợp
| Khái niệm | Cấp | Mức |
|---|---|---|
| Chuỗi phân tích đầu-cuối (11 bước) | 3 | N |
| Truy vết xuyên mô hình (Cross-model Traceability) | 3 | N |
| Kiểm tra tính nhất quán giữa các sơ đồ (Consistency Checking) | 3 | N |

### Lưu ý về công cụ vẽ
Tài liệu dùng **Mermaid** để minh họa vì nó đọc được ngay trong VS Code và GitHub. Mermaid có những giới hạn sau:
- **Không có ký hiệu DFD và BPMN gốc.** Các sơ đồ DFD và BPMN trong tài liệu là bản **xấp xỉ** bằng flowchart. Bài học sẽ nói rõ ký hiệu chuẩn trông thế nào. Muốn vẽ đúng chuẩn, hãy dùng draw.io, Camunda Modeler hoặc bpmn.io.
- **Hỗ trợ C4 còn ở mức thử nghiệm.** Với C4, nên dùng Structurizr.
- **Không vẽ được mọi sơ đồ UML.** Mermaid vẽ được Class, Sequence và State. Các sơ đồ còn lại sẽ được xấp xỉ, hoặc mô tả bằng PlantUML hoặc draw.io.

---

## 5. Kế hoạch case study: **BankAssist – Trợ lý AI của một ngân hàng số**

Toàn bộ chương trình dùng **một** case study duy nhất. Ngân hàng trong case study là **hư cấu**, gọi là "Ngân hàng số Sao Mai".

### 5.1 Bối cảnh kinh doanh
- Tổng đài chăm sóc khách hàng (CSKH) nhận khoảng 40.000 cuộc gọi mỗi ngày. Khoảng 70% là câu hỏi lặp lại: tra số dư, tra giao dịch, khóa thẻ, hỏi lãi suất.
- Ngân hàng muốn có một **trợ lý AI hội thoại** trên ứng dụng di động và website. Trợ lý này trả lời câu hỏi, thực hiện một số giao dịch an toàn, và **chuyển cho nhân viên** khi vượt khả năng.

### 5.2 Phạm vi chốt (dùng xuyên suốt, không thay đổi tùy tiện)

**Trong ranh giới BankAssist (ta xây dựng và chịu trách nhiệm):**
1. Nhận và quản lý hội thoại (chat văn bản trên app/web).
2. Hiểu ý định người dùng (intent) bằng LLM.
3. Trả lời câu hỏi về sản phẩm và chính sách, dựa trên kho tài liệu nội bộ (RAG – Retrieval-Augmented Generation, tức sinh câu trả lời có truy xuất tài liệu).
4. Tra cứu số dư và lịch sử giao dịch.
5. Chuyển tiền nội bộ và liên ngân hàng, có xác thực OTP.
6. Khóa và mở khóa thẻ.
7. Chuyển hội thoại sang nhân viên CSKH (handoff).
8. Ghi nhật ký kiểm toán (audit log) và thu thập phản hồi.

**Ngoài ranh giới (tác nhân bên ngoài – external entities):**
| Tác nhân | Vai trò |
|---|---|
| Khách hàng (Customer) | Người dùng cuối |
| Nhân viên CSKH (Support Agent) | Nhận hội thoại được chuyển sang |
| Hệ thống ngân hàng lõi (Core Banking System) | Nguồn sự thật về tài khoản, số dư, giao dịch |
| Hệ thống quản lý thẻ (Card Management System) | Thực hiện khóa/mở thẻ |
| Cổng OTP/SMS (OTP Gateway) | Gửi mã OTP |
| Hệ thống chống gian lận (Fraud Detection System) | Chấm điểm rủi ro giao dịch |
| Nhà cung cấp mô hình ngôn ngữ lớn (LLM Provider) | Dịch vụ AI bên ngoài |
| Mạng thanh toán liên ngân hàng (Interbank Payment Network) | Chuyển tiền liên ngân hàng |
| Nền tảng tổng đài (Contact Center Platform) | Nơi nhân viên CSKH làm việc |

**Ngoài phạm vi (không làm trong dự án này):** mở tài khoản, cho vay, kênh thoại (voice), đầu tư.

### 5.3 Tiến trình phân tích case study qua từng module
| Module | Phần việc trên BankAssist | Sản phẩm (artifact) |
|---|---|---|
| M1 | Hiểu bối cảnh, vẽ ranh giới, IPO, vòng phản hồi chống gian lận | Sơ đồ ranh giới, IPO |
| M2 | Context Diagram, phân rã chức năng | Context Diagram, FDD, WBS (để so sánh) |
| M3 | Chọn mô hình phát triển | Lý giải lựa chọn SDLC |
| M4 | Stakeholder, FR, NFR, use case "Chuyển tiền", user story, RTM | Danh sách yêu cầu, đặc tả use case, RTM |
| M5 | DFD mức 0–1, BPMN "Chuyển tiền có OTP", bảng quyết định xác thực | DFD, BPMN, Decision Table |
| M6 | ERD, chuẩn hóa, từ điển dữ liệu, CRUD | ERD, Data Dictionary, CRUD Matrix |
| M7 | Use Case, Class, Sequence, State Machine, Component | Bộ sơ đồ UML |
| M8 | Chọn kiến trúc, C4, triển khai | ADR, C4 Context/Container, Deployment |
| M9 | Kiểm tra nhất quán toàn bộ | Bảng truy vết xuyên mô hình |

---

## 6. Kết quả học tập và tiêu chí đánh giá

### 6.1 Kết quả học tập cuối ngày
Sau một ngày, bạn có thể:
1. Mô tả một hệ thống bất kỳ bằng các khái niệm: thành phần, ranh giới, môi trường, IPO, phản hồi.
2. Phân rã hệ thống theo top-down và đánh giá cách chia dựa trên cohesion và coupling.
3. Đặt các hoạt động SA&D đúng giai đoạn SDLC, và chọn được mô hình phát triển phù hợp.
4. Biến một vấn đề kinh doanh mơ hồ thành yêu cầu có cấu trúc, kiểm thử được, truy vết được.
5. Chọn đúng sơ đồ cho câu hỏi đang cần trả lời: quy trình, dữ liệu, tương tác, trạng thái, cấu trúc hay triển khai.
6. Vẽ được các sơ đồ mức **N** đúng ký hiệu, và đọc hiểu được các sơ đồ mức **B**.
7. Đề xuất kiến trúc cấp cao và giải thích được sự đánh đổi.
8. Kiểm tra tính nhất quán giữa yêu cầu, quy trình, dữ liệu và kiến trúc.

### 6.2 Bài đánh giá tổng hợp (cuối ngày)
Bạn sẽ nhận mô tả một hệ thống **khác lĩnh vực ngân hàng**, để kiểm tra khả năng chuyển giao kỹ năng. Đề cụ thể sẽ được đưa ra ở buổi đánh giá. Bạn cần độc lập làm 10 việc:

1. Xác định mục đích và ranh giới.
2. Xác định bên liên quan và yêu cầu.
3. Phân rã chức năng.
4. Xác định quy trình và luồng công việc.
5. Xác định thực thể dữ liệu và quan hệ.
6. Mô hình hóa tương tác giữa các thành phần.
7. Xác định trạng thái quan trọng và chuyển trạng thái.
8. Đề xuất kiến trúc cấp cao.
9. Chọn sơ đồ phù hợp để truyền đạt thiết kế.
10. Giải thích lý do chọn từng sơ đồ và kỹ thuật.

### 6.3 Thang chấm (Rubric)
| Tiêu chí | Trọng số | Đạt cơ bản (1) | Tốt (2) | Xuất sắc (3) |
|---|---|---|---|---|
| Đúng logic (Logical correctness) | 25% | Có vài lỗi logic nhưng không phá vỡ mô hình | Logic đúng, có lỗi nhỏ ở luồng ngoại lệ | Đúng cả luồng chính lẫn ngoại lệ |
| Đầy đủ (Completeness) | 15% | Có 6/10 việc | Có 8/10 việc | Đủ 10/10 việc, có xét ngoại lệ |
| Nhất quán giữa sơ đồ (Consistency) | 20% | Tên gọi không thống nhất | Thống nhất tên, còn lệch nhỏ (ví dụ thực thể có trong ERD nhưng không process nào dùng) | Truy vết được từ yêu cầu đến mọi sơ đồ |
| Mức trừu tượng phù hợp (Abstraction) | 15% | Trộn chi tiết kỹ thuật vào sơ đồ nghiệp vụ | Phần lớn đúng tầng | Mỗi sơ đồ đúng một tầng, chuyển tầng có chủ đích |
| Dùng đúng kỹ thuật (Correct technique) | 15% | Sai ký hiệu ở vài chỗ | Ký hiệu đúng, chọn sơ đồ hợp lý | Ký hiệu đúng, chọn sơ đồ tối ưu cho câu hỏi |
| Giải thích quyết định (Rationale) | 10% | Chỉ mô tả | Có lý do | Có lý do, có xét phương án thay thế và đánh đổi |

**Quy đổi:** điểm = Σ(trọng số × mức). Từ 2,4 trở lên: nền tảng vững. Từ 1,7 đến dưới 2,4: hiểu đúng nhưng cần luyện thêm. Dưới 1,7: nên học lại các module yếu.

---

## 7. Phương pháp dạy trong từng bài
Mỗi khái niệm đi qua 10 bước: **Định nghĩa → Mục đích → Trực giác → Mô hình tư duy → Cấu trúc → Ví dụ thực tế → Sơ đồ → So sánh → Ứng dụng → Lỗi thường gặp**.

Cuối mỗi buổi có: **tóm tắt**, **bài tập thực hành**, **câu hỏi kiểm tra nhanh**, và **đáp án gợi ý** (đóng mặc định, làm xong mới mở xem). Mỗi buổi chỉ chuyển sang buổi sau khi bạn xác nhận.

Mỗi khái niệm được gắn nhãn **[Nền tảng]** hoặc **[Nâng cao]**.

### Quy ước tổ chức file bài học
Mỗi buổi (từ M1-S1 đến M9) là **một thư mục** trong `bai-hoc/`, đặt tên `<mã buổi>-<chủ đề không dấu>`. Bên trong thư mục:

| File | Nội dung |
|---|---|
| `00-tong-quan.md` | Mục tiêu buổi, danh sách khái niệm kèm link, thứ tự đọc, sơ đồ quan hệ giữa các khái niệm, tài liệu tham khảo |
| `01-...md`, `02-...md`, … | **Mỗi khái niệm một file**, đủ 10 bước, tên file gồm tên tiếng Việt và tiếng Anh (ví dụ `05-ranh-gioi-boundary.md`) |
| `NN-tong-ket-bai-tap.md` | File cuối: tóm tắt, bài tập, câu hỏi kiểm tra, đáp án |

Ví dụ: `bai-hoc/M1-S1-he-thong-ranh-gioi-IPO/` có `00-tong-quan.md`, `01-he-thong-system.md` … `07-ipo.md`, `08-tong-ket-bai-tap.md`.

---

## 8. Tài liệu tham khảo

**Giáo trình SA&D**
- Dennis, A., Wixom, B. H., & Roth, R. M. *Systems Analysis and Design* (7th ed.). Wiley, 2018.
- Kendall, K. E., & Kendall, J. E. *Systems Analysis and Design* (10th ed.). Pearson, 2019.
- Valacich, J. S., & George, J. F. *Modern Systems Analysis and Design* (9th ed.). Pearson, 2020.

**Tư duy hệ thống**
- Meadows, D. H. *Thinking in Systems: A Primer*. Chelsea Green, 2008.
- von Bertalanffy, L. *General System Theory*. George Braziller, 1968. Đây là nguồn gốc lý thuyết hệ thống.

**Kỹ nghệ phần mềm và yêu cầu**
- Sommerville, I. *Software Engineering* (10th ed.). Pearson, 2015.
- IIBA. *A Guide to the Business Analysis Body of Knowledge (BABOK Guide) v3*. 2015.
- ISO/IEC/IEEE 29148:2018. *Systems and software engineering — Life cycle processes — Requirements engineering*.
- Wiegers, K., & Beatty, J. *Software Requirements* (3rd ed.). Microsoft Press, 2013.
- Cohn, M. *User Stories Applied*. Addison-Wesley, 2004.

**Mô hình hóa và chuẩn**
- OMG. *Unified Modeling Language (UML) Specification, Version 2.5.1*. 2017. https://www.omg.org/spec/UML/2.5.1
- OMG. *Business Process Model and Notation (BPMN), Version 2.0.2*. 2013. https://www.omg.org/spec/BPMN/2.0.2
- Fowler, M. *UML Distilled* (3rd ed.). Addison-Wesley, 2003.
- DeMarco, T. *Structured Analysis and System Specification*. Yourdon Press, 1978. Đây là nguồn gốc DFD.
- Chen, P. "The Entity-Relationship Model — Toward a Unified View of Data." *ACM TODS*, 1976.

**Kiến trúc**
- Brown, S. *The C4 model for visualising software architecture*. https://c4model.com
- Bass, L., Clements, P., & Kazman, R. *Software Architecture in Practice* (4th ed.). Addison-Wesley, 2021.
- Richards, M., & Ford, N. *Fundamentals of Software Architecture*. O'Reilly, 2020.
- ISO/IEC/IEEE 42010:2022. *Architecture description*.
