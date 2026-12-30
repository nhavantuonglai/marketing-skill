---
name: keyword-research
description: Phân tích một nhóm tìm kiếm và chọn bài đích dựa trên bằng chứng.
---
# Pha 2 · Nghiên cứu từ khóa

1. Nhận từ khóa gốc, nhóm hoặc tag, độc giả, thị trường và mục tiêu. Tra đúng cụm bài và cụm truy vấn được giao. Không coi mã của hai danh mục là khóa nối. So không dấu để tìm ứng viên, giữ nguyên dấu khi xác định nghĩa.
2. Dùng Edge ngoài đã đăng nhập, tra thực tế và lưu từng lượt theo quy trình bên dưới. Không dùng trình duyệt tích hợp, API trả phí hoặc lưu thông tin đăng nhập.

## Lưu từng lượt Planner

– Từ gốc skill chạy nền `python skil/seo/scripts/open_keyword_planner.py --terms "cụm 1,cụm 2"` rồi nhập đúng các cụm trong Edge, chọn Nhận kết quả. Giữ tab đó phía trước đến khi có đường dẫn CSV. Lệnh chờ 10 phút, chỉ lấy hàng từ khóa cung cấp đang hiển thị ở cấu hình Việt Nam, Vietnamese, Google, 12 tháng trước. Không gọi lần thứ hai khi đã lưu.

– Khi tra lượt kế tiếp trên tab cũ, sau khi bảng tải xong chạy cùng lệnh thêm `--reuse`. Nếu màn hình không đọc được, khác cấu hình, có biến thể không khớp hoặc cần toàn bộ gợi ý, xuất CSV từ Google và dùng `python skil/seo/scripts/planner_archive.py --terms "cụm 1,cụm 2" --csv "đường dẫn CSV"`. Giữ nguyên byte bản xuất. Không dùng dữ liệu ngoài bảng kết quả. Không có bằng chứng thì ghi thiếu, không tạo tệp giả. Không chạy lại chỉ để phục hồi.

– Lưu tại `data/seo/google keyword planner/yyyymmdd-hhmmss.csv` theo thời điểm lưu UTC+7 và nối `cụm 1, cụm 2 | yyyymmdd-hhmmss.csv` vào `truy-van.txt`. Mỗi lần tra mới một tệp, không ghi đè. Kiểm tra dòng chỉ mục, đối chiếu danh sách và số liệu trước khi dùng. Ghi tên CSV, ngày tra thực và thiết lập vào hồ sơ. Tệp khôi phục chỉ phản ánh phần đã ghi nhận, không dùng ngày khôi phục để tính độ mới. Không đưa dữ liệu thô lên Git.

Ghi trong dữ liệu hoặc hồ sơ phiên: Ngày lấy theo giờ Việt Nam, nguồn, thị trường, ngôn ngữ, mạng, kỳ đo, cụm đã nhập, biến thể Google trả về, số hoặc khoảng trung bình tháng đúng như hiển thị và quyết định theo từng bài. Phân biệt nhu cầu tìm kiếm trên Planner với hiệu suất trang trên Search Console. Chỉ mở Edge chưa phải bằng chứng đã tra.

Kiểm nguồn, ngày lấy, kỳ, quốc gia và thiết bị. Dữ liệu quá 30 ngày chỉ dùng làm lịch sử. Tra trực tiếp theo yêu cầu trên. Không tự gọi API. Không diễn giải 0 của Planner là không có nhu cầu.
3. Tách truy vấn dò index, điều hướng, tìm hiểu, thực hành, tìm tác phẩm và truy vấn chưa rõ. Ghi câu hỏi độc giả cần giải quyết. Tách nhóm nếu câu trả lời hoặc thể loại khác nhau. Không gộp theo số lần trùng chữ.
4. So khớp câu hỏi với tiêu đề, slug, tag và vai trò. Chọn một bài chính và các nhánh hỗ trợ, hoặc HOLD nếu thiếu chứng cứ. Muốn kết luận tranh hạng phải thấy các trang cùng xuất hiện cho một truy vấn trong kỳ tương đương, kiểm tra canonical và lịch sử đổi URL.
5. Bàn giao bảng `nhóm | truy vấn | ý định giả định | nguồn/kỳ | số đo và đơn vị | slug | giữ/sửa/chờ | căn cứ | phép đo lại`. Không gán volume sang bài khác. Ghi thay đổi đúng tệp nhóm; không chép dữ liệu thô. Chỉ tạo brief sau khi đối chiếu bài hiện có.
