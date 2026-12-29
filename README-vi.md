# Phân tích và Thiết kế Hệ thống

[English](README.md) · **Tiếng Việt**

Repo này gồm hai phần độc lập:

| Phần | Là gì | Ở đâu |
|---|---|---|
| **Skill** | Bộ skill và lệnh cho AI agent: thu thập yêu cầu, phân rã hệ thống, vẽ 33 loại sơ đồ | [plugins/system-analysis-design/](plugins/system-analysis-design/README.md) |
| **Bài học** | Giáo trình tự học tiếng Việt: 9 module, 126 khái niệm, một case study xuyên suốt | [modules/](modules/README.md) |

Bạn có thể dùng skill mà không cần đọc bài học, và ngược lại.

## Cài đặt skill

Đã kiểm thử trên Claude Code. Với Codex, đã kiểm thử việc cài và liệt kê skill (CLI 0.180.0). Các bước cho công cụ khác được viết theo tài liệu của công cụ đó.

Trước hết tải repo về, rồi chạy lệnh của công cụ bạn dùng từ thư mục gốc của repo:

```
git clone https://github.com/TungDinh09/Systems-Analysis-and-Design.git
cd Systems-Analysis-and-Design
```

### Claude Code

```
claude plugin marketplace add ./
claude plugin install system-analysis-design@sad-skills
```

### Gemini CLI

```
gemini extensions install ./plugins/system-analysis-design
```

### Codex

```
codex plugin marketplace add ./
codex plugin add system-analysis-design@sad-skills
```

Lệnh này cài 46 skill: sáu skill bên dưới, cộng một skill cho mỗi lệnh trong 40 lệnh, ví dụ `$system-analysis-design:dfd`. Mở phiên Codex mới rồi gõ `$` để chọn.

Từ bản 0.176, Codex CLI chỉ cho mô hình thấy tên skill, không kèm mô tả. Nếu Codex không tự chọn đúng skill, hãy gọi tên skill, hoặc đặt `omit_skill_descriptions = false` trong mục `[features]` của `~/.codex/config.toml`.

### Antigravity

Nếu có Antigravity CLI:

```
agy plugin validate ./plugins/system-analysis-design
agy plugin install ./plugins/system-analysis-design
```

Nếu chỉ có ứng dụng, hãy copy thư mục plugin.

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.gemini\config\plugins"
Copy-Item -Recurse -Force .\plugins\system-analysis-design "$HOME\.gemini\config\plugins\"
```

macOS hoặc Linux:

```bash
mkdir -p ~/.gemini/config/plugins
cp -R ./plugins/system-analysis-design ~/.gemini/config/plugins/
```

### Cursor và công cụ khác

Copy các thư mục con trong `plugins/system-analysis-design/skills/` vào một trong các nơi sau:

| Thư mục | Phạm vi |
|---|---|
| `~/.agents/skills/` | Mọi project; Cursor, Codex, Gemini CLI và Antigravity đều đọc |
| `<project>/.agents/skills/` | Một project |
| `~/.gemini/config/skills/` | Mọi project, chỉ Antigravity |

Với mỗi công cụ, chỉ dùng plugin hoặc bản copy, không dùng cả hai, nếu không skill có thể bị liệt kê hai lần. Bản copy không tự cập nhật: khi skill thay đổi, hãy copy lại.

## Sử dụng skill

Mở project bạn cần phân tích rồi mô tả công việc, hoặc gọi tên skill:

| Skill | Dùng để | Bài học liên quan |
|---|---|---|
| `gather-system-requirements` | Phỏng vấn bạn, rồi viết và kiểm tra yêu cầu | [M4](modules/M4-ky-nghe-yeu-cau/README.md) |
| `decompose-system` | Chia hệ thống hoặc dự án thành các phần có ranh giới rõ | [M2](modules/M2-phan-ra-he-thong/README.md) |
| `draw-system-diagram` | Chọn, vẽ, đặt tên và tách sơ đồ bằng Mermaid | [M2](modules/M2-phan-ra-he-thong/README.md), [M5](modules/M5-mo-hinh-quy-trinh/README.md)–[M8](modules/M8-kien-truc/README.md) |
| `plan-sdlc` | Đánh giá khả thi và chọn mô hình phát triển | [M3](modules/M3-sdlc/README.md) |
| `choose-architecture` | So sánh các kiểu kiến trúc và ghi lại quyết định | [M8](modules/M8-kien-truc/README.md) |
| `track-system-analysis` | Kiểm tra tiến độ, tên gọi, liên kết và tính nhất quán của sơ đồ | [M9](modules/M9-tich-hop/README.md) |

Trình tự thường dùng trong Claude Code:

```
/system-analysis-design:gather-system-requirements <ý tưởng hoặc tài liệu của bạn>
/system-analysis-design:diagram-plan <file yêu cầu>
/system-analysis-design:analysis-status
```

`diagram-plan` chỉ đề xuất sơ đồ; agent bắt đầu vẽ sau khi bạn xác nhận theo số. Sơ đồ được lưu trong `docs/analysis/` của project đang mở.

Toàn bộ 40 lệnh và cách gọi trên từng công cụ nằm ở [COMMANDS.md](plugins/system-analysis-design/COMMANDS.md).

## Tìm kiến thức ở đâu

Bắt đầu từ [lộ trình](modules/roadmap.md), hoặc vào thẳng chủ đề cần đọc:

| Thư mục | Chủ đề |
|---|---|
| [M1-tu-duy-he-thong](modules/M1-tu-duy-he-thong/README.md) | Tư duy hệ thống: hệ thống, ranh giới, đầu vào – xử lý – đầu ra, phản hồi |
| [M2-phan-ra-he-thong](modules/M2-phan-ra-he-thong/README.md) | Phân rã: độ kết dính, độ phụ thuộc, sơ đồ ngữ cảnh, FDD, WBS |
| [M3-sdlc](modules/M3-sdlc/README.md) | Vòng đời phát triển: các giai đoạn, Waterfall, Spiral, Agile, làm mẫu thử |
| [M4-ky-nghe-yeu-cau](modules/M4-ky-nghe-yeu-cau/README.md) | Kỹ nghệ yêu cầu: thu thập, use case, user story, RTM |
| [M5-mo-hinh-quy-trinh](modules/M5-mo-hinh-quy-trinh/README.md) | Mô hình quy trình: lưu đồ, DFD, BPMN, bảng quyết định |
| [M6-mo-hinh-du-lieu](modules/M6-mo-hinh-du-lieu/README.md) | Mô hình dữ liệu: ERD, chuẩn hóa, từ điển dữ liệu, CRUD |
| [M7-uml](modules/M7-uml/README.md) | Đủ 14 sơ đồ UML |
| [M8-kien-truc](modules/M8-kien-truc/README.md) | Kiến trúc: các kiểu kiến trúc, ADR, C4, triển khai |
| [M9-tich-hop](modules/M9-tich-hop/README.md) | Phân tích đầu–cuối, truy vết, kiểm tra nhất quán |

| Tài liệu tra cứu | Nội dung |
|---|---|
| [modules/README.md](modules/README.md) | Cách giáo trình được tổ chức và cách học |
| [modules/roadmap.md](modules/roadmap.md) | Thứ tự đọc, thời lượng, ba nhịp học |
| [modules/glossary.md](modules/glossary.md) | Thuật ngữ Anh – Việt, có liên kết tới bài học |
| [modules/references.md](modules/references.md) | Sách, bài báo và tiêu chuẩn được trích |
| [modules/case-study/bankassist.md](modules/case-study/bankassist.md) | BankAssist, trợ lý ngân hàng hư cấu dùng trong các ví dụ |

## Cấu trúc repo

```
README.md, README-vi.md        hướng dẫn này, bản tiếng Anh và tiếng Việt
modules/                       bài học M1–M9, lộ trình, thuật ngữ, tài liệu tham khảo, case study
plugins/system-analysis-design/
  skills/                      sáu skill
  commands/                    40 lệnh
  shared/                      các rule được copy vào skill
  scripts/                     script kiểm tra và sinh file
plugins/codex/                 bản plugin cho Codex, được sinh tự động
.claude-plugin/, .agents/, .cursor-plugin/   file marketplace
```

Trước khi sửa skill, hãy đọc [README của package](plugins/system-analysis-design/README.md), vì một số file được sinh ra hoặc copy tự động.
