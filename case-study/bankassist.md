# Case study xuyên suốt: BankAssist – Trợ lý AI của Ngân hàng số Sao Mai

> **Vai trò của file này:** đây là **sổ đăng ký chuẩn (canonical registry)** của case study. Mọi chương trong giáo trình dùng **đúng** các tên gọi và mã định danh (ID) ở đây. Khi một chương nhắc đến "FR-06", "UC-04", "P5" hay thực thể `TransactionRequest`, bạn có thể tra ngược về file này.
>
> Ngân hàng, sản phẩm và mọi số liệu đều là **hư cấu**, dùng cho mục đích học tập.

---

## 1. Bối cảnh kinh doanh

Ngân hàng số Sao Mai có khoảng 3 triệu khách hàng cá nhân. Tổng đài chăm sóc khách hàng (CSKH) nhận khoảng **40.000 cuộc gọi mỗi ngày**, trong đó khoảng **70% là yêu cầu lặp lại**: tra số dư, tra giao dịch, khóa thẻ, hỏi lãi suất và biểu phí. Thời gian chờ trung bình vào giờ cao điểm là 9 phút, chỉ số hài lòng đang giảm.

Ban lãnh đạo quyết định xây **BankAssist**: một trợ lý AI hội thoại trên ứng dụng di động và website. BankAssist trả lời câu hỏi, thực hiện một số giao dịch an toàn, và chuyển cho nhân viên khi vượt khả năng.

**Tuyên bố mục đích:** *BankAssist giúp khách hàng tự giải quyết nhanh, an toàn các yêu cầu lặp lại 24/7, nhờ đó giảm tải cho tổng đài mà không làm tăng rủi ro gian lận.*

---

## 2. Phạm vi

### 2.1 Trong phạm vi (In scope)
1. Nhận và quản lý hội thoại chat văn bản trên app và web.
2. Hiểu ý định người dùng bằng mô hình ngôn ngữ lớn (Large Language Model, LLM).
3. Trả lời câu hỏi về sản phẩm và chính sách dựa trên kho tài liệu nội bộ, có trích nguồn (kỹ thuật RAG – Retrieval-Augmented Generation: sinh câu trả lời sau khi truy xuất tài liệu liên quan).
4. Tra cứu số dư và lịch sử giao dịch.
5. Chuyển tiền nội bộ và liên ngân hàng, có xác thực OTP (One-Time Password – mật khẩu dùng một lần).
6. Khóa và mở khóa thẻ.
7. Chuyển hội thoại sang nhân viên CSKH (handoff).
8. Ghi nhật ký kiểm toán (audit log), thu thập đánh giá, báo cáo chỉ số.
9. Cổng quản trị để biên tập viên cập nhật kho tri thức.

### 2.2 Ngoài phạm vi (Out of scope)
Mở tài khoản, cho vay, đầu tư, kênh thoại (voice), thay đổi ứng dụng di động ngoài khung chat.

### 2.3 Giả định về ranh giới
BankAssist cung cấp **khung chat nhúng (Chat Widget)** vào ứng dụng di động và website có sẵn của ngân hàng. Bản thân ứng dụng di động là **hệ thống ngoài**, do đội khác quản lý. Khách hàng đã **đăng nhập ứng dụng** trước khi chat, nên danh tính đã được xác thực.

---

## 3. Tác nhân và bên liên quan

### 3.1 Tác nhân ngoài (External entities / Actors)
| ID | Tác nhân | Loại | Trao đổi với BankAssist |
|---|---|---|---|
| EX-01 | Khách hàng (Customer) | Con người | Gửi câu hỏi/lệnh, nhận trả lời, nhập OTP |
| EX-02 | Nhân viên CSKH (Support Agent) | Con người | Nhận hội thoại chuyển giao (qua EX-09) |
| EX-03 | Biên tập viên tri thức (Knowledge Editor) | Con người | Tải lên, cập nhật tài liệu chính sách |
| EX-04 | Hệ thống ngân hàng lõi (Core Banking System) | Hệ thống | Số dư, lịch sử, thực hiện lệnh chuyển |
| EX-05 | Hệ thống quản lý thẻ (Card Management System) | Hệ thống | Danh sách thẻ, khóa/mở thẻ |
| EX-06 | Cổng OTP/SMS (OTP Gateway) | Hệ thống | Gửi mã OTP |
| EX-07 | Hệ thống chống gian lận (Fraud Detection System) | Hệ thống | Chấm điểm rủi ro giao dịch |
| EX-08 | Nhà cung cấp LLM (LLM Provider) | Hệ thống | Hiểu ngôn ngữ, sinh văn bản |
| EX-09 | Nền tảng tổng đài (Contact Center Platform) | Hệ thống | Nhận yêu cầu chuyển giao, gán nhân viên |

Mạng thanh toán liên ngân hàng **không** phải tác nhân ngoài trực tiếp: BankAssist gửi lệnh liên ngân hàng tới Core Banking (EX-04), Core Banking mới làm việc với mạng liên ngân hàng.

### 3.2 Bên liên quan (Stakeholders)
| ID | Bên liên quan | Mối quan tâm chính | Quyền lực / Quan tâm |
|---|---|---|---|
| SH-01 | Khách hàng cá nhân | Nhanh, dễ, an toàn | Thấp / Cao |
| SH-02 | Nhân viên CSKH | Ít việc lặp lại, nhận ca chuyển giao đủ ngữ cảnh | Thấp / Cao |
| SH-03 | Trưởng bộ phận CSKH | Giảm cuộc gọi, giữ chất lượng | Cao / Cao |
| SH-04 | Giám đốc Khối Ngân hàng số (nhà tài trợ dự án – sponsor) | Hiệu quả đầu tư, hình ảnh ngân hàng | Cao / Cao |
| SH-05 | Khối Quản trị rủi ro và chống gian lận | Không tăng tổn thất gian lận | Cao / Cao |
| SH-06 | Khối Công nghệ thông tin (đội Core Banking, hạ tầng) | Tích hợp ổn định, vận hành được | Cao / Trung bình |
| SH-07 | Pháp chế và Tuân thủ | Tuân thủ quy định, bảo vệ dữ liệu | Cao / Trung bình |
| SH-08 | An toàn thông tin | Không rò rỉ dữ liệu, kiểm soát truy cập | Cao / Cao |
| SH-09 | Cơ quan quản lý ngân hàng | Tuân thủ quy định về giao dịch điện tử | Rất cao / Thấp |
| SH-10 | Đội nội dung tri thức | Cập nhật tài liệu dễ dàng | Thấp / Trung bình |

---

## 4. Yêu cầu

### 4.1 Yêu cầu nghiệp vụ (Business Requirements)
| ID | Nội dung |
|---|---|
| BR-01 | Giảm 40% số cuộc gọi tổng đài thuộc nhóm yêu cầu lặp lại trong 12 tháng sau khi ra mắt |
| BR-02 | Phục vụ khách hàng 24/7 cho các yêu cầu trong phạm vi |
| BR-03 | Không làm tăng tỷ lệ tổn thất do gian lận trên kênh số |
| BR-04 | Tuân thủ quy định về giao dịch điện tử và bảo vệ dữ liệu cá nhân |

### 4.2 Yêu cầu chức năng (Functional Requirements)
| ID | Hệ thống phải… | Truy vết về |
|---|---|---|
| FR-01 | Tiếp nhận tin nhắn và duy trì ngữ cảnh phiên hội thoại | BR-01, BR-02 |
| FR-02 | Nhận diện ý định và trích xuất tham số (số tiền, người nhận, thẻ…) từ câu nói tự nhiên | BR-01 |
| FR-03 | Trả lời câu hỏi sản phẩm/chính sách dựa trên kho tri thức, kèm trích nguồn | BR-01 |
| FR-04 | Tra cứu số dư tài khoản | BR-01 |
| FR-05 | Tra cứu lịch sử giao dịch (tối đa 90 ngày) | BR-01 |
| FR-06 | Chuyển tiền nội bộ | BR-01 |
| FR-07 | Chuyển tiền liên ngân hàng | BR-01 |
| FR-08 | Xác thực OTP trước khi thực hiện giao dịch tài chính và mở khóa thẻ | BR-03, BR-04 |
| FR-09 | Kiểm tra rủi ro gian lận trước khi gửi lệnh chuyển tiền | BR-03 |
| FR-10 | Khóa thẻ | BR-01, BR-03 |
| FR-11 | Mở khóa thẻ | BR-01 |
| FR-12 | Chuyển hội thoại sang nhân viên kèm bản tóm tắt | BR-01 |
| FR-13 | Ghi nhật ký kiểm toán cho mọi hành động có tác động tài chính hoặc dữ liệu | BR-04 |
| FR-14 | Thu thập đánh giá của khách sau hội thoại | BR-01 |
| FR-15 | Cho phép biên tập viên tải lên, cập nhật, gỡ tài liệu tri thức | BR-01 |
| FR-16 | Quản lý danh bạ người nhận của khách | BR-01 |

### 4.3 Yêu cầu phi chức năng (Non-functional Requirements)
| ID | Nhóm | Nội dung |
|---|---|---|
| NFR-01 | Hiệu năng | 95% câu trả lời không liên quan giao dịch được trả trong ≤ 3 giây |
| NFR-02 | Khả dụng | Khả dụng ≥ 99,9% mỗi tháng (không tính bảo trì có kế hoạch) |
| NFR-03 | Bảo mật | Số tài khoản, số thẻ, số dư phải được che (mask) trước khi gửi tới nhà cung cấp LLM |
| NFR-04 | Bảo mật | Mã hóa dữ liệu khi truyền (TLS 1.2 trở lên) và khi lưu |
| NFR-05 | Khả năng mở rộng | Phục vụ 2.000 phiên hội thoại đồng thời, mở rộng được gấp 3 lần |
| NFR-06 | Lưu trữ | Nhật ký kiểm toán được lưu theo chính sách lưu trữ của ngân hàng, không sửa được (append-only) |
| NFR-07 | Khả dụng ngôn ngữ | Hiểu tiếng Việt có dấu, không dấu, viết tắt thông dụng |
| NFR-08 | Truy vết được | Mỗi câu trả lời tri thức ghi lại tài liệu nguồn đã dùng |

### 4.4 Ràng buộc và giả định
| ID | Loại | Nội dung |
|---|---|---|
| CON-01 | Ràng buộc | Phải dùng API hiện có của Core Banking, không được sửa Core Banking |
| CON-02 | Ràng buộc | Phải gửi OTP qua cổng OTP hiện có của ngân hàng |
| CON-03 | Ràng buộc | Dữ liệu khách hàng phải lưu trên hạ tầng của ngân hàng tại Việt Nam |
| CON-04 | Ràng buộc | Phát hành phiên bản đầu tiên trong 6 tháng |
| ASM-01 | Giả định | Khách đã đăng nhập ứng dụng trước khi chat |
| ASM-02 | Giả định | API Core Banking đáp ứng được 200 giao dịch/giây |
| ASM-03 | Giả định | Nhà cung cấp LLM cam kết khả dụng 99,5% |

---

## 5. Ca sử dụng (Use cases)
| ID | Tên | Tác nhân chính | FR liên quan |
|---|---|---|---|
| UC-01 | Hỏi đáp chính sách | Khách hàng | FR-01, FR-02, FR-03 |
| UC-02 | Tra cứu số dư | Khách hàng | FR-04 |
| UC-03 | Tra cứu lịch sử giao dịch | Khách hàng | FR-05 |
| UC-04 | Chuyển tiền | Khách hàng | FR-06, FR-07, FR-09 |
| UC-05 | Khóa thẻ | Khách hàng | FR-10 |
| UC-06 | Mở khóa thẻ | Khách hàng | FR-11 |
| UC-07 | Chuyển giao cho nhân viên | Khách hàng (hoặc hệ thống tự kích hoạt) | FR-12 |
| UC-08 | Đánh giá hội thoại | Khách hàng | FR-14 |
| UC-09 | Cập nhật kho tri thức | Biên tập viên tri thức | FR-15 |
| UC-10 | Xác thực OTP | (được UC-04, UC-06 bao gồm – include) | FR-08 |
| UC-11 | Quản lý danh bạ người nhận | Khách hàng | FR-16 |

---

## 6. Phân rã chức năng (dùng cho FDD và kiến trúc chức năng)
```
0  BankAssist
├── 1  Quản lý hội thoại         1.1 Tiếp nhận tin nhắn · 1.2 Quản lý phiên · 1.3 Soạn và gửi phản hồi
├── 2  Hiểu ngôn ngữ             2.1 Nhận diện ý định · 2.2 Trích xuất tham số · 2.3 Che dữ liệu nhạy cảm
├── 3  Tri thức                  3.1 Tìm kiếm tài liệu · 3.2 Sinh câu trả lời có trích nguồn · 3.3 Quản lý kho tri thức
├── 4  Giao dịch                 4.1 Tra cứu tài khoản · 4.2 Chuyển tiền · 4.3 Quản lý thẻ
│                                4.4 Xác thực OTP · 4.5 Kiểm tra rủi ro · 4.6 Quản lý danh bạ người nhận
├── 5  Chuyển giao               5.1 Tóm tắt hội thoại · 5.2 Định tuyến sang tổng đài
└── 6  Giám sát                  6.1 Ghi nhật ký kiểm toán · 6.2 Thu thập đánh giá · 6.3 Báo cáo chỉ số
```

---

## 7. Mô hình quy trình (DFD)

**Quy ước mức DFD trong giáo trình** (theo Dennis, Wixom & Roth và Kendall & Kendall): **Sơ đồ ngữ cảnh (Context Diagram)** → **DFD mức 0 (Level 0)**, tức lần phân rã đầu tiên → **DFD mức 1 (Level 1)**. Một số tài liệu khác gọi chính sơ đồ ngữ cảnh là "mức 0"; khi đọc tài liệu khác, hãy kiểm tra quy ước của tác giả.

### 7.1 Process mức 0
| ID | Process | Hệ thống con tương ứng |
|---|---|---|
| P1 | Quản lý hội thoại | 1 |
| P2 | Hiểu ý định | 2 |
| P3 | Trả lời tri thức | 3 |
| P4 | Xử lý tra cứu | 4 (4.1) |
| P5 | Xử lý giao dịch | 4 (4.2–4.6) |
| P6 | Chuyển giao | 5 |
| P7 | Ghi nhận và giám sát | 6 |

### 7.2 Kho dữ liệu (Data stores)
| ID | Kho dữ liệu | Thực thể ERD tương ứng |
|---|---|---|
| D1 | Phiên hội thoại | `Conversation`, `Message`, `Customer` (bản ghi tham chiếu, tạo khi khách chat lần đầu – *bổ sung sau kiểm tra nhất quán ở M6*) |
| D2 | Kho tri thức | `KnowledgeDocument`, `DocumentChunk` |
| D3 | Danh bạ người nhận | `Beneficiary` |
| D4 | Yêu cầu giao dịch | `TransactionRequest`, `OtpChallenge` |
| D5 | Nhật ký kiểm toán | `AuditLog` |
| D6 | Đánh giá | `Feedback` |
| D7 | Yêu cầu chuyển giao | `HandoffRequest` |

### 7.3 Quy tắc nghiệp vụ dùng cho bảng quyết định
| ID | Quy tắc |
|---|---|
| RULE-01 | Điểm rủi ro ≥ 80: từ chối tự động, chuyển giao cho nhân viên |
| RULE-02 | Điểm rủi ro 50–79, hoặc số tiền > 50.000.000đ, hoặc người nhận mới: yêu cầu OTP **và** xác nhận lại thông tin người nhận |
| RULE-03 | Còn lại: yêu cầu OTP |
| RULE-04 | OTP hết hạn sau 5 phút; nhập sai 3 lần thì hủy giao dịch |
| RULE-05 | Khóa thẻ không yêu cầu OTP (ưu tiên giảm thiệt hại); mở khóa thẻ yêu cầu OTP |

---

## 8. Mô hình dữ liệu

### 8.1 Thực thể (Entities)
Tên thực thể dùng tiếng Anh để thống nhất với mã nguồn và sơ đồ UML; giải thích tiếng Việt kèm theo.

| Thực thể | Nghĩa | Ghi chú |
|---|---|---|
| `Customer` | Khách hàng | Chỉ lưu mã tham chiếu tới Core Banking, không lưu bản sao hồ sơ |
| `Conversation` | Phiên hội thoại | |
| `Message` | Tin nhắn | Thuộc một phiên |
| `Beneficiary` | Người nhận đã lưu | Thuộc một khách hàng |
| `TransactionRequest` | Yêu cầu giao dịch (chuyển tiền, khóa/mở thẻ) | Phát sinh trong một phiên |
| `OtpChallenge` | Lần thử thách OTP | Thuộc một yêu cầu giao dịch |
| `HandoffRequest` | Yêu cầu chuyển giao | Tối đa một yêu cầu cho mỗi phiên |
| `KnowledgeDocument` | Tài liệu tri thức | |
| `DocumentChunk` | Đoạn tài liệu đã lập chỉ mục | Thuộc một tài liệu |
| `AuditLog` | Bản ghi kiểm toán | Có thể gắn với một phiên |
| `Feedback` | Đánh giá | Tối đa một đánh giá cho mỗi phiên |

### 8.2 Quan hệ
| Quan hệ | Bản số |
|---|---|
| `Customer` – `Conversation` | 1 – 0..* |
| `Conversation` – `Message` | 1 – 1..* |
| `Customer` – `Beneficiary` | 1 – 0..* |
| `Conversation` – `TransactionRequest` | 1 – 0..* |
| `Beneficiary` – `TransactionRequest` | 0..1 – 0..* |
| `TransactionRequest` – `OtpChallenge` | 1 – 0..* |
| `Conversation` – `HandoffRequest` | 1 – 0..1 |
| `Conversation` – `Feedback` | 1 – 0..1 |
| `KnowledgeDocument` – `DocumentChunk` | 1 – 1..* |
| `Conversation` – `AuditLog` | 0..1 – 0..* |

### 8.3 Thuộc tính chính (dùng cho ERD, lược đồ quan hệ, Class Diagram)
PK = khóa chính (primary key), FK = khóa ngoại (foreign key).

| Thực thể | Thuộc tính |
|---|---|
| `Customer` | `customerId` PK, `coreBankingRef`, `preferredLanguage`, `createdAt` |
| `Conversation` | `conversationId` PK, `customerId` FK, `channel` (app/web), `status`, `startedAt`, `lastActivityAt` |
| `Message` | `messageId` PK, `conversationId` FK, `sender` (customer/assistant/agent), `maskedContent`, `intent`, `createdAt` |
| `Beneficiary` | `beneficiaryId` PK, `customerId` FK, `accountNumber`, `bankCode`, `accountName`, `nickname`, `createdAt` |
| `TransactionRequest` | `requestId` PK, `conversationId` FK, `beneficiaryId` FK (có thể rỗng), `type` (internalTransfer/interbankTransfer/cardLock/cardUnlock), `amount` (có thể rỗng), `cardRef` (có thể rỗng), `riskScore`, `status`, `coreBankingRef`, `createdAt` |
| `OtpChallenge` | `challengeId` PK, `requestId` FK, `issuedAt`, `expiresAt`, `failedAttempts`, `status` |
| `HandoffRequest` | `handoffId` PK, `conversationId` FK (duy nhất), `reason`, `summary`, `priority`, `status`, `createdAt` |
| `KnowledgeDocument` | `documentId` PK, `title`, `version`, `effectiveDate`, `status`, `uploadedBy` |
| `DocumentChunk` | `chunkId` PK, `documentId` FK, `chunkIndex`, `text`, `embeddingRef` |
| `AuditLog` | `auditId` PK, `conversationId` FK (có thể rỗng), `actorType`, `action`, `entityRef`, `occurredAt`, `payloadHash` |
| `Feedback` | `feedbackId` PK, `conversationId` FK (duy nhất), `rating` (1–5), `comment`, `createdAt` |

---

## 9. Trạng thái (dùng cho State Machine Diagram)
| Đối tượng | Các trạng thái |
|---|---|
| `Conversation` | `Active` (đang hoạt động) → `HandedOff` (đã chuyển giao) / `Closed` (đã đóng) / `Expired` (hết hạn sau 15 phút không hoạt động) |
| `TransactionRequest` | `Draft` (khởi tạo) → `RiskChecking` (đang kiểm tra rủi ro) → `AwaitingOtp` (chờ OTP) → `Submitted` (đã gửi Core Banking) → `Completed` (thành công) / `Failed` (thất bại); nhánh khác: `Rejected` (bị từ chối do rủi ro), `Cancelled` (khách hủy hoặc OTP sai 3 lần/hết hạn). Riêng thao tác thẻ không qua chấm điểm rủi ro: khóa thẻ `Draft → Submitted` (không OTP – RULE-05), mở khóa thẻ `Draft → AwaitingOtp` *(bổ sung sau kiểm tra nhất quán ở M6)* |
| `OtpChallenge` | `Issued` (đã phát hành) → `Verified` (đúng) / `Failed` (sai 3 lần) / `Expired` (quá 5 phút) |

---

## 10. Kiến trúc

### 10.1 Container (theo mô hình C4)
| ID | Container | Công nghệ minh họa | Trách nhiệm |
|---|---|---|---|
| CT-01 | Chat Widget | Web component / SDK di động | Giao diện chat nhúng vào app và web |
| CT-02 | Assistant Backend | Ứng dụng nguyên khối dạng module (modular monolith) | Quản lý hội thoại, điều phối AI, tri thức, chuyển giao |
| CT-03 | Transaction Service | Dịch vụ riêng, đặt trong vùng mạng bảo mật cao | Tra cứu, chuyển tiền, thẻ, OTP, kiểm tra rủi ro |
| CT-04 | Knowledge Admin Portal | Ứng dụng web | Biên tập viên quản lý tài liệu |
| CT-05 | Operational Database | CSDL quan hệ (PostgreSQL) | Hội thoại, yêu cầu giao dịch, danh bạ, đánh giá |
| CT-06 | Vector Store | CSDL vector | Chỉ mục ngữ nghĩa của `DocumentChunk` |
| CT-07 | Message Broker | Hàng đợi/bus sự kiện | Phát sự kiện nghiệp vụ (giao dịch hoàn tất, chuyển giao…) |
| CT-08 | Audit & Analytics Service | Dịch vụ riêng | Ghi nhật ký kiểm toán, tính chỉ số |
| CT-09 | Audit Store | Kho lưu trữ chỉ-ghi-thêm (append-only) | Lưu `AuditLog` |

### 10.2 Quyết định kiến trúc (Architecture Decision Records)
| ID | Quyết định | Lý do chính |
|---|---|---|
| ADR-01 | Assistant Backend là modular monolith; tách riêng Transaction Service | Đội nhỏ, cần ra mắt trong 6 tháng (CON-04); phần giao dịch cần cô lập về bảo mật và tuân thủ (NFR-03, BR-03) |
| ADR-02 | Ghi kiểm toán và tính chỉ số theo hướng sự kiện qua Message Broker | Không làm chậm luồng chính (NFR-01); giảm phụ thuộc |
| ADR-03 | Dùng RAG với Vector Store thay vì tinh chỉnh (fine-tune) mô hình | Tài liệu thay đổi thường xuyên; cần trích nguồn (NFR-08) |
| ADR-04 | Che dữ liệu nhạy cảm trước mọi lời gọi tới nhà cung cấp LLM | NFR-03, CON-03 |

### 10.3 Triển khai (Deployment)
- **Vùng DMZ:** API Gateway nhận lưu lượng từ Chat Widget.
- **Vùng ứng dụng** (cụm Kubernetes trên đám mây riêng của ngân hàng): Assistant Backend, Knowledge Admin Portal, Audit & Analytics Service, Message Broker, Vector Store, Operational Database.
- **Vùng bảo mật cao:** Transaction Service; chỉ vùng này được gọi tới Core Banking, hệ thống thẻ, cổng OTP, hệ thống chống gian lận.
- **Đi ra Internet:** lời gọi tới nhà cung cấp LLM đi qua proxy kiểm soát đầu ra (egress proxy), sau khi đã che dữ liệu (ADR-04).

---

## 11. Bảng ánh xạ nhanh giữa các mô hình
| Hệ thống con (FDD) | Process (DFD) | Use case | Container (C4) | Thực thể chính |
|---|---|---|---|---|
| 1 Quản lý hội thoại | P1 | UC-01…UC-08 (điểm vào) | CT-01, CT-02 | `Conversation`, `Message` |
| 2 Hiểu ngôn ngữ | P2 | (dùng chung) | CT-02 | — |
| 3 Tri thức | P3 | UC-01, UC-09 | CT-02, CT-04, CT-06 | `KnowledgeDocument`, `DocumentChunk` |
| 4 Giao dịch | P4, P5 | UC-02…UC-06, UC-10, UC-11 | CT-03 | `TransactionRequest`, `OtpChallenge`, `Beneficiary` |
| 5 Chuyển giao | P6 | UC-07 | CT-02 | `HandoffRequest` |
| 6 Giám sát | P7 | UC-08 | CT-07, CT-08, CT-09 | `AuditLog`, `Feedback` |

Bảng này là "xương sống" để kiểm tra tính nhất quán giữa các mô hình, xem [M9 – Kiểm tra nhất quán](../modules/M9-tich-hop/C1-quy-trinh-phan-tich-dau-cuoi/03-kiem-tra-nhat-quan.md).
