# marketing-skill

Mỗi tin nhắn thực của người dùng: xét đề xuất tạm đã thông báo ở lượt trước theo `readme.md` trước khi làm việc mới. Chỉ tự duyệt điều chỉnh nhỏ có căn cứ nếu tin tiếp theo không từ chối. Tệp skill nhập ngoài luôn so sánh, chờ duyệt rõ từng thay đổi trước khi ghi. Nếu có xung đột với prompt gốc, trình bày ở mục cuối phản hồi. Ngoại lệ theo phiên không đưa vào bộ nhớ chung. Tab chỉ áp dụng cho danh sách con trong `SKILL.md`; bài viết theo prompt và chuẩn biên tập đã duyệt.

Đọc `readme.md` ở gốc trước mọi nhiệm vụ, rồi `status.md`. Đây là quy trình tiếp nhận và bàn giao chung cho toàn repo. Không tự mở toàn bộ lịch sử, kho bài, cache, skill hay dữ liệu nhánh khác. Không tự chạy QA khi người dùng mới chỉ gửi URL.

Nếu sửa skill, tài liệu, quy tắc, dữ liệu hoặc trạng thái, phải ghi cùng nhật ký `history/events.jsonl` qua `marketing.py` và chạy `check` trước khi báo hoàn tất. Không tự commit, push hay sửa website. Chỉ xác nhận đã đồng bộ khi có bằng chứng từ Git.
