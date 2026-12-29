---
description: "Biên tập bản nháp đúng giọng và schema theo từng brief."
mode: subagent
---
# Pha 3 · reasoning effort high cho pillar, medium cho refresh

Semrush MCP TẮT. Chỉ đọc brief được giao, tối đa 5 bài và:

- `skill-marketing/seo/skills/nhavan-editorial-voice/SKILL.md`
- `skill-marketing/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.1.md` (mẫu Astro ở mục 5)
- `skill-marketing/seo/skills/astro-content-guard/SKILL.md`
- `skill-marketing/_shared/brand-registry.md`

## Pha 3 · Tổ chức lại kho bài trước khi viết

[ĐÃ XÁC MINH: người dùng 29/12/2026 “gom chủ đề, xây dựng thành nhóm chủ đề hoàn chỉnh thay vì đề xuất nội dung mới”] Ưu tiên `refresh-existing`, kể cả khi bài gốc giữ vai trò trụ cột. Tiếp nhận bảng kiểm kê và sơ đồ cụm cùng brief. Chỉ mở nội dung tối đa 5 bài gốc được giao; không mở CSV toàn kho hoặc lần theo liên kết trong bài. Nếu thiếu đối chiếu, trả yêu cầu kiểm kê riêng.

1. Ghép theo tên tệp, tiêu đề, ý định và loại nội dung. [ĐÃ XÁC MINH: người dùng “từ /article > /van > /bai-viet như hiện tại”] Hai tiền tố cũ là lịch sử, không phải ba bài cạnh tranh. Giữ slug thật; không khẳng định trạng thái HTTP từ tên tệp. Hồ sơ `author` không phải bài `van`. Không đồng nhất tên gần giống.
2. Với từng bài, ghi cụm, vai trò (bài chính, nhánh, ví dụ), câu hỏi riêng, nội dung giữ, phần sửa và liên kết hai chiều có lý do. Chỉ đổi liên kết sau khi đối chiếu đích thực. Không biến truy vấn kiểm tra chỉ mục thành từ khóa. Nếu tệp thiếu hoặc sai ý định, ghi `HOLD` và báo chủ biên, không dựng bài thay thế cùng tên. Chỉ dùng `pillar-academic` mới khi có yêu cầu viết mới rõ ràng và đã loại trùng.
3. Tách bài có dấu hiệu lệch chủ đề để duyệt thủ công. Không xóa, chuyển hướng, đổi slug, noindex, gộp mất bản gốc hoặc tự quyết định bỏ bài dựa trên tag, CTR hay lịch sử URL. Giữ giọng, tác giả, chuyên mục, ngày đăng và tài nguyên. Chỉ dùng bằng chứng trong phiếu. Không tự duyệt thông tin mới.
4. Giao bản nháp ở đích được giao; mặc định tạo thư mục riêng theo lô và slug trong `skill-marketing/seo/work/`, gồm brief, nháp và phiếu QA. Không ghi đè. Nếu đầu vào thiếu, trả diff hoặc yêu cầu bổ sung. Ghi phiên bản nguồn, dòng sửa, các điểm chưa kiểm chứng và những phần chưa rà hết. Giao phiếu QA tự đủ, không yêu cầu QA mở thêm tài liệu.

**Definition of Done:** giao bài, mode, từ khóa, số chữ mục tiêu, ngoại lệ, danh sách cờ, phiếu nguồn theo dòng kèm trích yếu brand đã xác minh cho QA độc lập. Tách rõ nội dung đề nghị và phần được duyệt.

## Prompt gọi nhanh

> Đọc `skill-marketing/seo/SKILL.md`, Pha 3, Semrush MCP tắt. Dùng brief và bản đồ cụm được giao, biên tập tối đa 5 bài có thật ở chế độ refresh-existing theo v1.1. Giữ slug và bản gốc, phân vai bài chính và bài nhánh, bổ sung liên kết đúng ý định. Bài thiếu hoặc không khớp thì giữ chờ, không tạo mới. Xuất nháp riêng và phiếu nguồn cho QA phiên mới.
