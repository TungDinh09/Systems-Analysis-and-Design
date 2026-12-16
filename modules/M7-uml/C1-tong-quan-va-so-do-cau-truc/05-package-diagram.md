# Sơ đồ gói (Package Diagram)

> **M7 · Chương 1 · Khái niệm 5/8** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Component Diagram](04-component-diagram.md)
> [⬅️ Component Diagram](04-component-diagram.md) · [➡️ Deployment Diagram](06-deployment-diagram.md)

## 1. Mục tiêu học tập
- Định nghĩa gói (package) và mục đích nhóm phần tử mô hình.
- Đọc phụ thuộc, «import», «access» giữa các gói.
- Dùng Package Diagram để kiểm soát phụ thuộc giữa các tầng/module.

## 2. Bối cảnh
Một mô hình có hàng trăm lớp cần được **tổ chức** như thư mục. Gói nhóm các phần tử liên quan và cho phép nhìn **phụ thuộc ở mức nhóm** – nơi lộ rõ kiến trúc tầng bị vi phạm hoặc phụ thuộc vòng.

## 3. Khái niệm cốt lõi
**Biểu diễn:** các **gói** (không gian tên nhóm phần tử mô hình) và **phụ thuộc** giữa chúng.
**Mục đích:** tổ chức mô hình/mã, kiểm soát phụ thuộc, thể hiện kiến trúc tầng.

**Ký pháp:**
| Phần tử | Ký pháp |
|---|---|
| Gói | Hình "thư mục" có tab, tên trên tab hoặc thân |
| Phụ thuộc | Mũi tên nét đứt |
| «import» | Gói nguồn dùng tên công khai của gói đích như của mình |
| «access» | Như import nhưng không truyền tiếp |
| Lồng nhau | Gói chứa gói; tên đầy đủ `A::B` |

## 4. Nguyên lý hoạt động
- **Nguyên lý phụ thuộc không vòng (Acyclic Dependencies Principle – Martin):** đồ thị phụ thuộc giữa gói không được có chu trình.
- Gói ở **tầng trên phụ thuộc tầng dưới**, không ngược lại.
- Gói miền (domain) nên **không phụ thuộc** gói hạ tầng – hạ tầng phụ thuộc miền qua giao diện (đảo ngược phụ thuộc).

## 5. Phân loại cách tổ chức gói
| Cách | Ví dụ |
|---|---|
| Theo tầng | `presentation`, `application`, `domain`, `infrastructure` |
| Theo tính năng/module | `conversation`, `knowledge`, `handoff` |
| Kết hợp | Mỗi module có các tầng bên trong |

## 6. Minh họa: gói trong Assistant Backend (modular monolith)
```mermaid
flowchart TB
    subgraph M["Assistant Backend"]
        CONV["📁 conversation"]
        LANG["📁 language"]
        KNOW["📁 knowledge"]
        HAND["📁 handoff"]
        SH["📁 shared-kernel<br/>(kiểu chung, sự kiện)"]
        INF["📁 infrastructure<br/>(DB, broker, HTTP client)"]
    end
    CONV -.->|"«import»"| LANG
    CONV -.->|"«import»"| KNOW
    CONV -.->|"«import»"| HAND
    KNOW -.->|"«import»"| LANG
    CONV -.-> SH
    LANG -.-> SH
    KNOW -.-> SH
    HAND -.-> SH
    INF -.->|"hiện thực giao diện của"| CONV
    INF -.->|"hiện thực giao diện của"| KNOW
```
**Cách đọc:** mỗi khối 📁 là một gói; mũi tên nét đứt là phụ thuộc. Đồ thị **không có chu trình** ✓; mọi module phụ thuộc `shared-kernel`, còn `infrastructure` phụ thuộc **vào** module (đảo ngược phụ thuộc) thay vì ngược lại. Nếu ai đó thêm phụ thuộc `language → conversation` (ví dụ để đọc lịch sử phiên) thì sẽ tạo chu trình – Package Diagram làm lộ ra ngay. Mermaid không có ký hiệu gói chuẩn nên dùng biểu tượng thư mục.

## 7. Ứng dụng
- Thiết kế cấu trúc mã nguồn; kiểm tra bằng công cụ (ArchUnit, dependency-cruiser).
- Giữ ranh giới module trong modular monolith để sau này có thể tách dịch vụ.
- Tổ chức mô hình UML lớn.

## 8. So sánh
| | Package Diagram | Component Diagram |
|---|---|---|
| Đơn vị | Không gian tên (tổ chức) | Khối thay thế được (thực thi) |
| Giao diện | Không nhấn mạnh | Trung tâm |
| Dùng cho | Tổ chức mã/mô hình | Kiến trúc thời chạy |

## 9. Lỗi tư duy phổ biến
- **Phụ thuộc vòng giữa gói.**
- **Gói "utils" khổng lồ** mà mọi thứ phụ thuộc.
- **Tổ chức theo kiểu kỹ thuật** (`controllers`, `models`) khiến một tính năng trải khắp nơi.

## 10. Tóm tắt
- Package Diagram: gói và phụ thuộc giữa gói (`«import»`, `«access»`).
- Nguyên lý: không vòng; tầng trên phụ thuộc tầng dưới; miền không phụ thuộc hạ tầng.
- Hữu ích để giữ kỷ luật module.

**Kỹ năng thực hành cần đạt:** vẽ Package Diagram cho một hệ thống và phát hiện phụ thuộc vòng.

## 11. Kiến thức liên quan
- Tiếp theo: [Deployment Diagram](06-deployment-diagram.md).
- [Layered architecture](../../M8-kien-truc/C2-kieu-kien-truc/01-layered.md), [Trách nhiệm và phụ thuộc](../../M8-kien-truc/C1-nen-tang-kien-truc/04-trach-nhiem-va-phu-thuoc.md).
- Nguồn: OMG (2017). *UML 2.5.1* §12; Martin (2017) ch. 14.

---
[⬅️ Component Diagram](04-component-diagram.md) · [➡️ Deployment Diagram](06-deployment-diagram.md)
