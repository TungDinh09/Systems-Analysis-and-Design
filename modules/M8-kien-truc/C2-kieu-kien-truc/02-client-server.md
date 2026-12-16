# Kiến trúc khách – chủ (Client-Server Architecture)

> **M8 · Chương 2 · Khái niệm 2/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Interface và API](../C1-nen-tang-kien-truc/05-interface-va-api.md)
> [⬅️ Layered](01-layered.md) · [➡️ Monolith và Microservices](03-monolith-microservices.md)

## 1. Mục tiêu học tập
- Mô tả vai trò client và server, mô hình yêu cầu – phản hồi.
- Phân biệt kiến trúc 2-tier, 3-tier, N-tier; client mỏng và client dày.
- Nhận diện các mối quan tâm: trạng thái phiên, mở rộng, bảo mật.

## 2. Bối cảnh
Hầu như mọi hệ thống thông tin hiện nay đều là client-server: ứng dụng di động gọi máy chủ, trình duyệt gọi web server. Hiểu kiểu này giúp quyết định **logic đặt ở đâu** (client hay server) và **trạng thái giữ ở đâu**.

## 3. Khái niệm cốt lõi
**Client-Server:** kiểu kiến trúc trong đó **server** cung cấp dịch vụ tập trung, **nhiều client** gửi **yêu cầu** và nhận **phản hồi**. Client chủ động khởi tạo; server chờ và phục vụ.

| Thuật ngữ | Nghĩa |
|---|---|
| Client mỏng (thin client) | Client chủ yếu hiển thị, logic ở server |
| Client dày (thick/rich client) | Client chứa nhiều logic, có thể chạy offline |
| Phi trạng thái (stateless) server | Server không nhớ phiên giữa các yêu cầu; trạng thái ở client hoặc kho chung |
| Tier | Một tầng vật lý (máy/tiến trình riêng) |

## 4. Nguyên lý hoạt động
- **Tập trung hóa** dữ liệu và quy tắc ở server → một nguồn sự thật, dễ kiểm soát bảo mật.
- **Server phi trạng thái** mở rộng ngang dễ: thêm bản sao sau bộ cân bằng tải (load balancer). Trạng thái phiên đặt ở CSDL/cache chung.
- **Không tin client:** mọi kiểm tra quan trọng (hạn mức, OTP) phải ở server – client có thể bị sửa.

## 5. Phân loại
| Dạng | Cấu trúc | Ví dụ |
|---|---|---|
| 2-tier | Client ↔ CSDL | Ứng dụng desktop nội bộ cũ |
| 3-tier | Client ↔ Application server ↔ CSDL | Web app kinh điển |
| N-tier | Thêm gateway, cache, dịch vụ… | BankAssist |
| Peer-to-peer (đối lập) | Mỗi nút vừa client vừa server | Chia sẻ tệp |

## 6. Minh họa: BankAssist là N-tier
```mermaid
flowchart LR
    subgraph C["Client (mỏng)"]
        CW["Chat Widget<br/>trên app/web"]
    end
    subgraph T1["Tier biên"]
        GW["API Gateway<br/>+ load balancer"]
    end
    subgraph T2["Tier ứng dụng (phi trạng thái, nhiều bản sao)"]
        AB1["Assistant Backend #1"]
        AB2["Assistant Backend #2"]
    end
    subgraph T3["Tier dữ liệu"]
        DB[("Operational DB<br/>phiên hội thoại")]
    end
    CW -->|"yêu cầu"| GW
    GW --> AB1
    GW --> AB2
    AB1 --> DB
    AB2 --> DB
```
**Cách đọc:** Chat Widget là client mỏng – chỉ hiển thị, không chứa quy tắc nghiệp vụ. API Gateway phân phối yêu cầu cho nhiều bản sao Assistant Backend. Vì ngữ cảnh phiên (FR-01) lưu trong Operational DB chứ không trong bộ nhớ một bản sao, yêu cầu tiếp theo có thể vào bản sao khác → mở rộng ngang đáp ứng NFR-05 (2.000 phiên, ×3).

## 7. Ứng dụng
- Ứng dụng web và di động; API công khai.
- Quyết định thin/thick client: BankAssist chọn thin vì không được thay đổi ứng dụng di động ngoài khung chat (phạm vi 2.2) và vì bảo mật.

## 8. So sánh
| | Client-Server | Peer-to-peer | Event-driven |
|---|---|---|---|
| Khởi tạo | Client | Bất kỳ nút | Bên phát sự kiện |
| Điều khiển | Tập trung | Phân tán | Phân tán qua broker |
| Điểm lỗi đơn | Server (giảm bằng bản sao) | Ít | Broker |

## 9. Lỗi tư duy phổ biến
- **Kiểm tra nghiệp vụ chỉ ở client.**
- **Server giữ trạng thái phiên trong bộ nhớ** → không mở rộng ngang được, mất phiên khi bản sao chết.
- **Coi "client-server" là đủ mô tả kiến trúc** – cần chi tiết hơn bên trong server.

## 10. Tóm tắt
- Client khởi tạo yêu cầu, server phục vụ tập trung.
- 2-tier, 3-tier, N-tier; client mỏng/dày.
- Server phi trạng thái để mở rộng; không tin client.

**Kỹ năng thực hành cần đạt:** xác định các tier của một hệ thống, chỉ ra trạng thái phiên lưu ở đâu và hệ quả với khả năng mở rộng.

## 11. Kiến thức liên quan
- Tiếp theo: [Monolith và Microservices](03-monolith-microservices.md).
- [Kiến trúc triển khai](../C3-c4-va-trien-khai/06-kien-truc-trien-khai.md).
- Nguồn: Fielding (2000) ch. 3, 5; Richards & Ford (2020) ch. 9; Bass, Clements & Kazman (2021) ch. 13.

---
[⬅️ Layered](01-layered.md) · [➡️ Monolith và Microservices](03-monolith-microservices.md)
