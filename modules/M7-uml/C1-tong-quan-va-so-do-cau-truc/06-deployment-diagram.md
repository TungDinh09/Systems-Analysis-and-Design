# Sơ đồ triển khai (Deployment Diagram)

> **M7 · Chương 1 · Khái niệm 6/8** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Component Diagram](04-component-diagram.md)
> [⬅️ Package Diagram](05-package-diagram.md) · [➡️ Composite Structure Diagram](07-composite-structure-diagram.md)

## 1. Mục tiêu học tập
- Định nghĩa nút (node), artifact, đường truyền thông.
- Vẽ Deployment Diagram thể hiện vùng mạng và nơi chạy phần mềm.
- Liên hệ sơ đồ triển khai với NFR bảo mật, khả dụng.

## 2. Bối cảnh
Cùng một phần mềm có thể chạy trên một máy chủ hay trên cụm hàng chục nút, trong một vùng mạng hay nhiều vùng. Với ngân hàng, **phần mềm chạy ở đâu và nói chuyện với ai qua kênh nào** quyết định an ninh và tuân thủ (CON-03). Deployment Diagram biểu diễn cấu trúc **vật lý thời chạy**.

## 3. Khái niệm cốt lõi
**Biểu diễn:** **nút** tính toán (thiết bị, môi trường thực thi), **artifact** (tệp triển khai) được đặt lên nút, và **đường truyền thông** giữa các nút.
**Mục đích:** thiết kế hạ tầng, vùng mạng, kế hoạch triển khai, phân tích khả dụng và bảo mật.

**Phần tử và ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Nút (Node) | Hình hộp 3D; «device» (phần cứng) hoặc «executionEnvironment» (hệ điều hành, container runtime) |
| Artifact | Hình chữ nhật «artifact» (ví dụ `assistant-backend.jar`, container image) |
| Triển khai (deployment) | Artifact nằm trong nút, hoặc mũi tên «deploy» |
| Đường truyền thông | Đường liền, ghi giao thức (HTTPS, gRPC, AMQP) |
| Hiện thực (manifestation) | Artifact «manifest» thành phần |

## 4. Nguyên lý hoạt động
- Nút có thể lồng: máy chủ → cụm Kubernetes → pod.
- Đường truyền thông ghi **giao thức và đặc tính bảo mật** (TLS – NFR-04).
- Ranh giới vùng mạng (DMZ, vùng ứng dụng, vùng bảo mật cao) thường vẽ bằng nút bao hoặc khung.

## 5. Phân loại
| Mức | Mô tả |
|---|---|
| Đặc tả (specification) | Loại nút, không chỉ số lượng – "Máy chủ ứng dụng" |
| Thể hiện (instance) | Nút cụ thể – "app-node-01" |
| Logic / vùng | Theo vùng mạng, đám mây |

## 6. Minh họa: triển khai BankAssist (sổ đăng ký mục 10.3)
```mermaid
flowchart LR
    subgraph CL["«device» Điện thoại / trình duyệt"]
        CW["«artifact»<br/>Chat Widget (CT-01)"]
    end
    subgraph DMZ["«node» Vùng DMZ"]
        GW["«executionEnvironment»<br/>API Gateway"]
    end
    subgraph APP["«node» Vùng ứng dụng – cụm Kubernetes (private cloud)"]
        AB["«artifact»<br/>assistant-backend (CT-02)"]
        KP["«artifact»<br/>knowledge-portal (CT-04)"]
        AA["«artifact»<br/>audit-analytics (CT-08)"]
        MB["«executionEnvironment»<br/>Message Broker (CT-07)"]
        DB["«executionEnvironment»<br/>PostgreSQL (CT-05)"]
        VS["«executionEnvironment»<br/>Vector Store (CT-06)"]
    end
    subgraph SEC["«node» Vùng bảo mật cao"]
        TS["«artifact»<br/>transaction-service (CT-03)"]
        AS["«executionEnvironment»<br/>Audit Store (CT-09)"]
    end
    subgraph EGR["«node» Egress proxy"]
        EP["«executionEnvironment»<br/>Proxy kiểm soát đầu ra"]
    end
    EXT["Hệ thống ngoài:<br/>Core Banking, Thẻ, OTP, Chống gian lận"]
    LLM["LLM Provider (Internet)"]
    CW -->|"HTTPS/TLS 1.2+"| GW
    GW -->|"HTTPS"| AB
    AB --> DB
    AB --> VS
    AB -->|"AMQP"| MB
    AB -->|"mTLS"| TS
    TS -->|"mTLS"| EXT
    TS -->|"AMQP"| MB
    MB --> AA
    AA --> AS
    AB -->|"văn bản đã che"| EP
    EP -->|"HTTPS"| LLM
    KP --> DB
    KP --> VS
```
**Cách đọc:** mỗi khung là một nút/vùng (UML vẽ hình hộp 3D – Mermaid xấp xỉ bằng khung); bên trong là artifact hoặc môi trường thực thi; mũi tên là đường truyền thông, nhãn là giao thức. Đặt **Audit Store trong vùng bảo mật cao** là một lựa chọn của sơ đồ này (sổ đăng ký chỉ quy định Transaction Service ở vùng đó) – lý do: nhật ký kiểm toán chỉ-ghi-thêm (NFR-06) cần bảo vệ như dữ liệu giao dịch.

**Kiểm tra với yêu cầu:**
- Chỉ Transaction Service nói chuyện với hệ thống lõi ✓ (ranh giới bảo mật, BR-03).
- Lời gọi LLM đi qua egress proxy sau khi che dữ liệu ✓ (NFR-03, ADR-04).
- Mọi dữ liệu khách lưu trong private cloud tại Việt Nam ✓ (CON-03).
- Câu hỏi khả dụng (NFR-02 99,9%): mỗi artifact chạy mấy bản sao? DB có bản dự phòng? → cần bổ sung ở mức thể hiện.

## 7. Ứng dụng
- Thiết kế hạ tầng, vùng mạng, tường lửa.
- Kế hoạch triển khai và [chuyển đổi](../../M3-sdlc/C1-cac-giai-doan-sdlc/07-trien-khai.md).
- Đánh giá bảo mật, khả dụng, chi phí hạ tầng.

## 8. So sánh
| | Deployment Diagram | Component Diagram | C4 Deployment |
|---|---|---|---|
| Biểu diễn | Nơi chạy (vật lý) | Khối logic và giao diện | Container trên hạ tầng |
| Phần tử | Nút, artifact | Thành phần, giao diện | Deployment node, container |
| Ký pháp | Chuẩn UML | Chuẩn UML | Nhẹ |

## 9. Lỗi tư duy phổ biến
- **Thiếu giao thức/bảo mật trên đường truyền.**
- **Không thể hiện vùng mạng** – mất thông tin quan trọng nhất cho bảo mật.
- **Trộn thành phần logic với nút vật lý** mà không có quan hệ «deploy»/«manifest».
- **Vẽ một lần** rồi không cập nhật khi hạ tầng đổi.

## 10. Tóm tắt
- Deployment Diagram: nút, artifact, đường truyền thông với giao thức.
- Thể hiện vùng mạng, nơi chạy, kênh kết nối – nền tảng cho bảo mật và khả dụng.
- Kiểm tra trực tiếp NFR và ràng buộc (CON-03, NFR-03, NFR-04).

**Kỹ năng thực hành cần đạt:** vẽ Deployment Diagram có vùng mạng, giao thức, và kiểm tra nó với các NFR bảo mật.

## 11. Kiến thức liên quan
- Tiếp theo: [Composite Structure Diagram](07-composite-structure-diagram.md).
- [Kiến trúc triển khai (M8)](../../M8-kien-truc/C3-c4-va-trien-khai/06-kien-truc-trien-khai.md).
- Nguồn: OMG (2017). *UML 2.5.1* §19; Fowler (2003) ch. 8.

---
[⬅️ Package Diagram](05-package-diagram.md) · [➡️ Composite Structure Diagram](07-composite-structure-diagram.md)
