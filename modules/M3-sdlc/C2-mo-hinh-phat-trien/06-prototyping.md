# Mô hình làm mẫu thử (Prototyping Model)

> **M3 · Chương 2 · Khái niệm 6/7** · Nhãn: **[Cốt lõi]** · Cần đọc trước: [Iterative](02-iterative.md)
> [⬅️ Agile](05-agile.md) · [➡️ SDLC – phương pháp luận – kỹ thuật](07-sdlc-phuong-phap-luan-ky-thuat.md)

## 1. Mục tiêu học tập
- Định nghĩa mẫu thử và mô hình làm mẫu thử.
- Phân biệt mẫu thử bỏ đi (throwaway) và mẫu thử tiến hóa (evolutionary).
- Biết rủi ro khi người dùng nhầm mẫu thử là sản phẩm.

## 2. Bối cảnh
Người dùng thường **khó mô tả** điều mình muốn bằng lời, nhưng **dễ nhận xét** khi thấy một thứ cụ thể: "Không phải thế này, tôi muốn…". Mẫu thử khai thác đặc điểm này để làm rõ yêu cầu nhanh và rẻ.

## 3. Khái niệm cốt lõi
- **Mẫu thử (Prototype):** phiên bản **sơ bộ, chưa đầy đủ** của hệ thống hoặc một phần, dùng để **khám phá, minh họa, hoặc thử nghiệm** ý tưởng.
- **Mô hình làm mẫu thử:** cách phát triển dùng các mẫu thử làm phương tiện chính để **thu thập và xác nhận yêu cầu**, trước hoặc trong khi xây hệ thống thật.

Mẫu thử vừa là **mô hình phát triển** (chương này) vừa là **kỹ thuật thu thập yêu cầu** ([M4](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/07-lam-mau-thu.md)).

## 4. Nguyên lý hoạt động
```mermaid
flowchart LR
    A["Yêu cầu sơ bộ"] --> B["Xây mẫu thử nhanh"]
    B --> C["Người dùng<br/>dùng thử, nhận xét"]
    C --> D{"Yêu cầu<br/>đã rõ?"}
    D -->|"Chưa"| E["Sửa mẫu thử"]
    E --> C
    D -->|"Rõ"| F["Xây hệ thống thật<br/>hoặc hoàn thiện mẫu thử"]
```
**Cách đọc:** vòng lặp "xây nhanh → người dùng nhận xét → sửa" chạy tới khi yêu cầu đủ rõ; sau đó tùy loại mẫu thử mà bỏ đi hoặc phát triển tiếp.

## 5. Phân loại
**Theo số phận của mẫu thử:**
| Loại | Mô tả | Lưu ý |
|---|---|---|
| **Bỏ đi (Throwaway / Rapid)** | Xây nhanh, chất lượng thấp, chỉ để học; sau đó **bỏ**, xây hệ thống thật từ đầu | Phải nói rõ với người dùng là sẽ bỏ |
| **Tiến hóa (Evolutionary)** | Bắt đầu từ phần đã hiểu rõ, **hoàn thiện dần** thành hệ thống thật | Phải xây với chất lượng thật từ đầu |

**Theo độ trung thực (fidelity):**
| Mức | Ví dụ |
|---|---|
| Thấp (low-fidelity) | Phác giấy, wireframe, kịch bản hội thoại trên giấy |
| Trung bình | Mẫu click được (Figma) |
| Cao (high-fidelity) | Phần mềm chạy được với dữ liệu giả |

**Theo phạm vi:** ngang (horizontal – nhiều màn hình, không logic thật) và dọc (vertical – một chức năng xuyên mọi tầng).

**Kỹ thuật đặc thù cho hệ thống hội thoại [Mở rộng]:** **Wizard of Oz** – người thật đóng vai trợ lý phía sau giao diện chat để thử nghiệm luồng hội thoại trước khi có AI.

## 6. Minh họa: BankAssist
| Mẫu thử | Loại | Học được gì |
|---|---|---|
| Kịch bản hội thoại chuyển tiền trên giấy với 8 khách | Bỏ đi, độ trung thực thấp | Khách muốn thấy lại tên người nhận trước khi nhập OTP → củng cố RULE-02 |
| Wizard of Oz: CSKH trả lời qua giao diện chat | Bỏ đi | Khách hỏi nhiều câu ghép ("số dư và phí chuyển tiền") → FR-02 phải nhận diện được nhiều ý định trong một câu |
| Hỏi đáp RAG với 20 tài liệu | Tiến hóa | Trở thành nền của module Tri thức |

## 7. Ứng dụng
- Yêu cầu giao diện, trải nghiệm chưa rõ.
- Người dùng khó diễn đạt nhu cầu.
- Kiểm tra tính khả thi kỹ thuật (mẫu thử kỹ thuật, còn gọi **spike** hoặc **proof of concept**).

## 8. So sánh
| | Mẫu thử bỏ đi | Mẫu thử tiến hóa | Iterative |
|---|---|---|---|
| Mục đích | Học yêu cầu | Học và xây dần | Xây và tinh chỉnh |
| Chất lượng mã | Không quan trọng | Phải tốt | Phải tốt |
| Kết quả cuối | Bị bỏ | Thành hệ thống | Thành hệ thống |

## 9. Lỗi tư duy phổ biến
- **Người dùng (hoặc quản lý) thấy mẫu thử chạy được và muốn "đưa luôn vào dùng"** – mẫu thử bỏ đi thiếu bảo mật, hiệu năng, khả năng bảo trì.
- **Mẫu thử bỏ đi lỡ thành tiến hóa** mà không xây lại – mang theo nợ kỹ thuật.
- **Chỉ thử với 1–2 người** – phản hồi không đại diện.
- **Mẫu thử chỉ dùng cho giao diện.** Cũng dùng để thử khả thi kỹ thuật.

## 10. Tóm tắt
- Mẫu thử là phiên bản sơ bộ để **khám phá và xác nhận yêu cầu**.
- Hai loại chính: **bỏ đi** và **tiến hóa**; độ trung thực từ giấy tới phần mềm.
- Rủi ro lớn nhất: nhầm mẫu thử với sản phẩm.

**Kỹ năng thực hành cần đạt:** chọn loại và độ trung thực mẫu thử phù hợp với câu hỏi cần trả lời.

## 11. Kiến thức liên quan
- Tiếp theo: [SDLC – phương pháp luận – kỹ thuật](07-sdlc-phuong-phap-luan-ky-thuat.md).
- [Làm mẫu thử (kỹ thuật thu thập)](../../M4-ky-nghe-yeu-cau/C2-thu-thap-va-quan-ly-yeu-cau/07-lam-mau-thu.md).
- Nguồn: Sommerville (2015) ch. 2; Dennis, Wixom & Roth (2018) ch. 1; Kelley, J. F. (1984). An iterative design methodology for user-friendly natural language office information applications. *ACM TOIS*, 2(1) – nguồn của Wizard of Oz.

---
[⬅️ Agile](05-agile.md) · [➡️ SDLC – phương pháp luận – kỹ thuật](07-sdlc-phuong-phap-luan-ky-thuat.md)
