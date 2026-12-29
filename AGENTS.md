# marketing-skill

Quy tắc bền vững cho mọi phiên và thiết bị dùng repo này: Đầu phiên thường chạy `python marketing.py memory` rồi `status`, so mã bàn giao và tiếp nhận đề xuất còn chờ. Đọc mục Ghi nhớ qua phiên và thiết bị trong README.md. Mọi yêu cầu rõ về cách làm chung, dù nhỏ, đều cập nhật vào bộ skill, không cần nhắc lại yêu cầu ghi nhớ. Không coi mở phiên mới là phê duyệt. Với QA độc lập chỉ thực hiện bước này sau `session first`.

QA độc lập được giao rõ: Trước hết chỉ đọc quy tắc, bài và nguồn độc lập. Hoãn mọi tra cứu lịch sử, status, đề xuất và bàn giao tới sau `session first`. Mỗi tin nhắn thực của người dùng: Xét đề xuất tạm đã thông báo ở lượt trước theo `README.md` trước khi làm việc mới. Chỉ tự duyệt điều chỉnh nhỏ có căn cứ nếu tin tiếp theo không từ chối. Tệp skill nhập ngoài luôn so sánh, chờ duyệt rõ từng thay đổi trước khi ghi. Nếu có xung đột với prompt gốc, trình bày ở mục cuối phản hồi. Ngoại lệ theo phiên không đưa vào bộ nhớ chung. Tab chỉ áp dụng cho danh sách con trong `SKILL.md`; bài viết theo prompt và chuẩn biên tập đã duyệt.

Đọc readme gốc. Đầu vào: Đọc skill tại: {địa chỉ/thư mục}. Đọc mã nguồn tại: {thư mục}. Cho tôi biết trạng thái hiện tại

Kiểm riêng khả năng đọc từng gốc, không suy quyền ghi. Phiên thường dùng `python marketing.py intake --skill "GỐC SKILL" --source "GỐC MÃ NGUỒN"` cho hai thư mục cục bộ, sau đó `python marketing.py session resume` rồi status. Chỉ tra JSON liên quan. Nếu chỉ hỏi trạng thái, báo kết quả và dừng. QA: Kiểm độc lập → đối chiếu history → xác minh hoặc cập nhật có căn cứ.

Ghi lịch sử qua marketing.py và chạy check. Chỉ sửa trực tiếp bài được giao khi đã sao lưu trong tracking theo phiên. Không tự commit, push, xuất bản. Chỉ xác nhận đồng bộ khi có chứng cứ Git.

Sau dấu hai chấm trong văn bản trình bày, viết hoa chữ đầu tiên, kể cả khi có dấu mở trích dẫn, liên kết hoặc ký hiệu nhấn mạnh. Ví dụ: _Một câu chuyện._ Giữ nguyên cú pháp kỹ thuật, mã, khóa YAML, URL, email, đường dẫn và định danh. Quy chuẩn biên tập có ưu tiên cao nhất đối với văn bản hiển thị. Dữ liệu đầu vào là căn cứ đối chiếu. Giữ bản nguồn và cú pháp kỹ thuật, nhưng chuẩn hóa phần chữ hiển thị, kể cả trích dẫn ngắn và dài. Giữ từ ngữ, ý nghĩa, số liệu và nguồn dẫn. Không gọi bản đã chuẩn hóa là bản sao từng ký tự. Nếu thay hình thức có thể làm sai nghĩa, hỏi chủ biên trước khi sửa. Áp dụng trong repo và `/van`. Mỗi sự kiện cập nhật skill tự tăng Z trong vX.Y.Z. Chỉ tăng X hoặc Y khi chủ biên yêu cầu rõ. Đọc mục Quy ước tệp và trình bày trong README.md trước khi ghi.

Với mỗi yêu cầu thay đổi, xác định phạm vi theo mục Phạm vi ghi nhớ trong README.md, đồng bộ quy tắc dùng chung cả khi thay đổi nhỏ, ghi sự kiện và kiểm tra. Báo rõ đã nạp vào skill, chỉ dùng trong phiên hay chờ duyệt. Áp dụng mục III trong quy chuẩn đang vận hành cho toàn bộ văn bản Markdown. Với QA độc lập, chỉ mở bản quy chuẩn hiện hành trước khi chốt bước 1.

C3: Chỉ giữ chữ thường có chủ đích trong thơ hoặc sáng tác khi chủ biên đã xác nhận đúng trường hợp. Nếu nghi ngờ dụng ý, giữ nguyên đoạn đang xét, ghi vị trí và câu hỏi ngoài bài, trao đổi với chủ biên trước khi sửa. Không tự suy ra ngoại lệ từ thể loại.