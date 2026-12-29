# marketing-skill

QA độc lập được giao rõ: trước hết chỉ đọc quy tắc, bài và nguồn độc lập. Hoãn mọi tra cứu lịch sử, status, đề xuất và bàn giao tới sau `session first`. Mỗi tin nhắn thực của người dùng: xét đề xuất tạm đã thông báo ở lượt trước theo `readme.md` trước khi làm việc mới. Chỉ tự duyệt điều chỉnh nhỏ có căn cứ nếu tin tiếp theo không từ chối. Tệp skill nhập ngoài luôn so sánh, chờ duyệt rõ từng thay đổi trước khi ghi. Nếu có xung đột với prompt gốc, trình bày ở mục cuối phản hồi. Ngoại lệ theo phiên không đưa vào bộ nhớ chung. Tab chỉ áp dụng cho danh sách con trong `SKILL.md`; bài viết theo prompt và chuẩn biên tập đã duyệt.

Đọc readme gốc. Phiên thường dùng `python marketing.py session resume` rồi status, chỉ tra JSON liên quan. Không tự chạy QA khi chỉ nhận URL.

Ghi lịch sử qua marketing.py và chạy check. Chỉ sửa trực tiếp bài được giao khi đã sao lưu trong tracking theo phiên. Không tự commit, push, xuất bản. Chỉ xác nhận đồng bộ khi có chứng cứ Git.