# Mô hình – Khung nhìn – Bộ điều khiển (Model-View-Controller – MVC)

> **M8 · Chương 2 · Khái niệm 6/7** · Nhãn: **[Mở rộng]** · Cần đọc trước: [Layered](01-layered.md), [Tách biệt mối quan tâm](../../M2-phan-ra-he-thong/C1-tu-duy-phan-ra/05-tach-biet-moi-quan-tam.md)
> [⬅️ SOA](05-soa.md) · [➡️ Chọn kiến trúc và ADR](07-chon-kien-truc-adr.md)

## 1. Mục tiêu học tập
- Mô tả ba vai trò Model, View, Controller và luồng tương tác.
- Phân biệt MVC với các biến thể MVP, MVVM.
- Hiểu MVC là mẫu **cấu trúc giao diện người dùng**, không phải kiến trúc toàn hệ thống.

## 2. Bối cảnh
MVC do Trygve Reenskaug đề xuất (1979) cho Smalltalk, để tách **dữ liệu và quy tắc** khỏi **cách hiển thị** và **cách xử lý thao tác người dùng**. Ngày nay hầu hết framework web và di động dùng MVC hoặc biến thể của nó.

## 3. Khái niệm cốt lõi
| Vai trò | Trách nhiệm | Trong Chat Widget / Knowledge Admin Portal |
|---|---|---|
| Model | Dữ liệu và quy tắc; thông báo khi thay đổi | Danh sách tin nhắn của phiên; tài liệu tri thức |
| View | Hiển thị Model | Khung chat; trang danh sách tài liệu |
| Controller | Nhận thao tác người dùng, cập nhật Model | Xử lý nút "Gửi"; xử lý "Tải lên tài liệu" |

## 4. Nguyên lý hoạt động
1. Người dùng thao tác trên View → Controller nhận.
2. Controller cập nhật Model (có thể gọi API backend).
3. Model thay đổi → View được cập nhật (qua thông báo hoặc render lại).
Model **không biết** View → có thể có nhiều View cho cùng Model (khung chat trên web và trên di động).

## 5. Phân loại biến thể
| Biến thể | Khác biệt chính | Hay gặp ở |
|---|---|---|
| MVC | Controller xử lý đầu vào, View đọc Model | Web phía server (Spring MVC, ASP.NET MVC, Rails) |
| MVP (Model-View-Presenter) | Presenter đứng giữa, View thụ động | Ứng dụng desktop, Android cũ |
| MVVM (Model-View-ViewModel) | ViewModel + ràng buộc dữ liệu hai chiều (data binding) | WPF, Angular, SwiftUI, Jetpack Compose |
| Luồng một chiều (Flux/Redux) | Hành động → store → view | React |

## 6. Minh họa: MVC trong Knowledge Admin Portal (UC-09)
```mermaid
flowchart LR
    U(["Biên tập viên<br/>EX-03"]) -->|"1. bấm Tải lên"| C["Controller<br/>DocumentController"]
    C -->|"2. tạo bản mới"| M["Model<br/>KnowledgeDocument"]
    M -->|"3. đã thay đổi"| V["View<br/>Trang danh sách tài liệu"]
    V -->|"4. hiển thị"| U
```
**Cách đọc:** số thứ tự là trình tự: thao tác đi vào Controller, Controller cập nhật Model, Model thay đổi khiến View cập nhật, người dùng thấy kết quả. Ở đây "Model" phía portal là đại diện cho dữ liệu lấy qua API; quy tắc nghiệp vụ thật (phiên bản, ngày hiệu lực) nằm ở backend.

## 7. Ứng dụng
- Cấu trúc **bên trong** một container có giao diện (Chat Widget, Knowledge Admin Portal).
- Tầng trình bày của kiến trúc phân tầng.

## 8. So sánh
| | MVC | Layered | Microservices |
|---|---|---|---|
| Mức | Giao diện người dùng | Một ứng dụng | Toàn hệ thống |
| Giải quyết | Tách hiển thị khỏi dữ liệu | Tách loại trách nhiệm | Triển khai độc lập |

## 9. Lỗi tư duy phổ biến
- **Gọi MVC là kiến trúc toàn hệ thống** – nó chỉ tổ chức tầng giao diện.
- **"Fat controller":** dồn quy tắc nghiệp vụ vào Controller.
- **View truy cập CSDL trực tiếp.**

## 10. Tóm tắt
- MVC tách Model (dữ liệu, quy tắc), View (hiển thị), Controller (xử lý thao tác).
- Biến thể MVP, MVVM, luồng một chiều.
- Phạm vi: tầng giao diện, không phải kiến trúc toàn hệ thống.

**Kỹ năng thực hành cần đạt:** phân vai Model/View/Controller cho một màn hình và chỉ ra quy tắc nghiệp vụ nào không được đặt trong Controller.

## 11. Kiến thức liên quan
- Tiếp theo: [Chọn kiến trúc và ADR](07-chon-kien-truc-adr.md).
- Nguồn: Reenskaug, T. (1979). *Models-Views-Controllers* (Xerox PARC note); Krasner, G. E., & Pope, S. T. (1988). A Cookbook for Using the MVC User Interface Paradigm in Smalltalk-80. *JOOP*, 1(3); Fowler, M. (2006). *GUI Architectures* (martinfowler.com).

---
[⬅️ SOA](05-soa.md) · [➡️ Chọn kiến trúc và ADR](07-chon-kien-truc-adr.md)
