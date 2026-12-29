---
name: keyword-research
description: Phân tích một nhóm tìm kiếm và chọn bài đích dựa trên bằng chứng.
---
# Pha 2 · Nghiên cứu từ khóa

1. Nhận từ khóa gốc, nhóm hoặc tag, độc giả, thị trường và mục tiêu. Tra đúng cụm bài và cụm truy vấn được giao. Không coi mã của hai danh mục là khóa nối. So không dấu để tìm ứng viên, giữ nguyên dấu khi xác định nghĩa.
2. Khi nghiên cứu từ khóa, bắt buộc mở Microsoft Edge bên ngoài ứng dụng bằng `python skil/seo/scripts/open_keyword_planner.py` hoặc mở trực tiếp `https://ads.google.com/aw/keywordplanner/home` trong Edge, kiểm tra đúng phiên đã đăng nhập và thực sự truy vấn Google Keyword Planner. Không thay bằng trình duyệt tích hợp, CSV cũ hay suy đoán từ bài gốc. Nếu đã mở đúng trang trong lượt nghiên cứu này, dùng tiếp tab đó. Không lưu thông tin đăng nhập hoặc dùng API trả phí.

Ghi trong dữ liệu hoặc hồ sơ phiên: Ngày lấy theo giờ Việt Nam, nguồn, thị trường, ngôn ngữ, mạng, kỳ đo, cụm đã nhập, biến thể Google trả về, số hoặc khoảng trung bình tháng đúng như hiển thị và quyết định theo từng bài. Phân biệt nhu cầu tìm kiếm trên Planner với hiệu suất trang trên Search Console. Chỉ mở Edge chưa phải bằng chứng đã tra.

Kiểm nguồn, ngày lấy, kỳ, quốc gia và thiết bị. Dữ liệu quá 30 ngày chỉ dùng làm lịch sử. Tra trực tiếp theo yêu cầu trên. Không tự gọi API. Không diễn giải 0 của Planner là không có nhu cầu.
3. Tách truy vấn dò index, điều hướng, tìm hiểu, thực hành, tìm tác phẩm và truy vấn chưa rõ. Ghi câu hỏi độc giả cần giải quyết. Tách nhóm nếu câu trả lời hoặc thể loại khác nhau. Không gộp theo số lần trùng chữ.
4. So khớp câu hỏi với tiêu đề, slug, tag và vai trò. Chọn một bài chính và các nhánh hỗ trợ, hoặc HOLD nếu thiếu chứng cứ. Muốn kết luận tranh hạng phải thấy các trang cùng xuất hiện cho một truy vấn trong kỳ tương đương, kiểm tra canonical và lịch sử đổi URL.
5. Bàn giao bảng `nhóm | truy vấn | ý định giả định | nguồn/kỳ | số đo và đơn vị | slug | giữ/sửa/chờ | căn cứ | phép đo lại`. Không gán volume sang bài khác. Ghi thay đổi đúng tệp nhóm; không chép dữ liệu thô. Chỉ tạo brief sau khi đối chiếu bài hiện có.