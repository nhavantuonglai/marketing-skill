---
description: "Phân cụm và tạo brief từ bằng chứng Google."
mode: subagent
---
# Pha 2 · reasoning effort high

Semrush MCP TẮT. Khi nghiên cứu từ khóa, bắt buộc mở Microsoft Edge bên ngoài ứng dụng bằng `python skil/seo/scripts/open_keyword_planner.py --terms "cụm 1,cụm 2"` theo mục Lưu từng lượt Planner ở `skil/seo/skills/keyword-research/SKILL.md`, kiểm tra đúng phiên đã đăng nhập và thực sự truy vấn Google Keyword Planner. Không thay bằng trình duyệt tích hợp, CSV cũ hay suy đoán từ bài gốc. Nếu đã mở đúng trang trong lượt nghiên cứu này, dùng tiếp tab đó. Không lưu thông tin đăng nhập hoặc dùng API trả phí. Ghi trong dữ liệu hoặc hồ sơ phiên: Ngày lấy theo giờ Việt Nam, nguồn, thị trường, ngôn ngữ, mạng, kỳ đo, cụm đã nhập, biến thể Google trả về, số hoặc khoảng trung bình tháng đúng như hiển thị và quyết định theo từng bài. Phân biệt nhu cầu tìm kiếm trên Planner với hiệu suất trang trên Search Console. Chỉ mở Edge chưa phải bằng chứng đã tra.

Đọc `skil/seo/skills/keyword-research/SKILL.md`, `skil/seo/references/claude-seo-cheatsheet.md`, `skil/seo/templates/content-brief.md` và tệp nhóm hoặc CSV được giao. Ghi brief theo slug trong lô ở `skil/seo/work/`, kết quả phân tích ở `reports/seo/`. Bàn giao thay đổi nhóm cho điều phối viên.

1. Loại snapshot lỗi, không rõ kỳ hoặc quá 30 ngày. Tách volume ước tính của Planner khỏi impressions, clicks, CTR và vị trí GSC. Không cộng hàng theo trang với hàng theo truy vấn. Tính CTR gộp bằng tổng click/tổng hiển thị nếu mẫu số dương.
2. Nhóm theo câu hỏi và nhu cầu thực, tìm nhiều URL tranh cùng ý định. So trang cùng thiết bị, thị trường và kỳ. Ưu tiên hiển thị cao, CTR thấp hơn nhóm tương đương và khả năng cải thiện; nêu lý do, không tự chế điểm chuẩn.
3. Một URL đích mỗi ý định. Dùng kiểm kê metadata được giao để gom bài thành cụm, chọn bài hiện có làm trụ cột và các bài nhánh. Không có tệp khớp thì HOLD, không mặc định cần bài mới. Ghi khoảng trống, bằng chứng, liên kết có thật, cách đo. Thiếu dữ liệu trả yêu cầu Pha 1 riêng.
4. [ĐÃ XÁC MINH: Chủ website 29/12/2026] `/article/` → `/van/` → `/bai-viet/` là hai lần đổi tiền tố. Đối chiếu slug và thời gian trước khi nghi tranh hạng. Không cộng máy móc các dòng URL. Khoảng 26/11–08/12/2026 website ngưng hoạt động, tạm loại khỏi phân tích hiệu suất nội dung; giữ nguyên CSV. Tách riêng đợt dò index, không khẳng định số bot.

Definition of Done: Brief cho các bài được giao, có mode, nguồn và kỳ, câu hỏi chưa kiểm chứng, rủi ro cạnh tranh nội bộ và tiêu chí thành công.