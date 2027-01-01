# marketing-skill

Quy tắc bền vững cho mọi phiên và thiết bị dùng repo này: Đầu phiên thường chạy `python marketing.py memory` rồi `status`, so mã bàn giao và tiếp nhận đề xuất còn chờ. Đọc mục Ghi nhớ qua phiên và thiết bị trong README.md. Mọi yêu cầu rõ về cách làm chung, dù nhỏ, đều cập nhật vào bộ skill, không cần nhắc lại yêu cầu ghi nhớ. Không coi mở phiên mới là phê duyệt. Với QA độc lập chỉ thực hiện bước này sau `session first`.

QA độc lập được giao rõ: Trước hết chỉ dùng `session queue` để lấy tên bài, đọc quy tắc, bài và nguồn độc lập. Hoãn mọi tra cứu lịch sử, status, đề xuất và bàn giao tới sau `session first`. Mỗi tin nhắn thực của người dùng: Xét đề xuất tạm đã thông báo ở lượt trước theo `README.md` trước khi làm việc mới. Chỉ tự duyệt điều chỉnh nhỏ có căn cứ nếu tin tiếp theo không từ chối. Tệp skill nhập ngoài luôn so sánh, chờ duyệt rõ từng thay đổi trước khi ghi. Nếu có xung đột với prompt gốc, trình bày ở mục cuối phản hồi. Ngoại lệ theo phiên không đưa vào bộ nhớ chung. Tab chỉ áp dụng cho danh sách con trong `SKILL.md`; bài viết theo prompt và chuẩn biên tập đã duyệt.

Đọc readme gốc. Đầu vào: Đọc skill tại: {địa chỉ/thư mục}. Đọc mã nguồn tại: {thư mục}. Cho tôi biết trạng thái hiện tại

Kiểm riêng khả năng đọc từng gốc, không suy quyền ghi. Phiên thường dùng `python marketing.py intake --skill "GỐC SKILL" --source "GỐC MÃ NGUỒN"` cho hai thư mục cục bộ, sau đó xem status, chỉ dùng `session resume` khi tiếp tục việc dở hoặc cần tra trạng thái. Chỉ tra JSON liên quan. Nếu chỉ hỏi trạng thái, báo kết quả và dừng. QA: Lấy tên bài → kiểm độc lập → đối chiếu → phản biện → giải quyết mâu thuẫn → nghiệm thu. Hai vòng trong cùng phiên QA. Ưu tiên `/van`, không ghi một phần bài chờ chủ biên. Dùng `session decide` để sao lưu và ghi bản cuối. Chỉ QA lại bài đã đạt hai vòng khi chủ biên yêu cầu.

Ghi lịch sử qua marketing.py và chạy check. Chỉ sửa trực tiếp bài được giao khi đã sao lưu trong tracking theo phiên. Không tự commit, push, xuất bản. Chỉ xác nhận đồng bộ khi có chứng cứ Git.

Sau dấu hai chấm trong văn bản trình bày, viết hoa chữ đầu tiên, kể cả khi có dấu mở trích dẫn, liên kết hoặc ký hiệu nhấn mạnh. Ví dụ: _Một câu chuyện._ Giữ nguyên cú pháp kỹ thuật, mã, khóa YAML, URL, email, đường dẫn và định danh. Quy chuẩn biên tập có ưu tiên cao nhất đối với văn bản hiển thị. Dữ liệu đầu vào là căn cứ đối chiếu. Giữ bản nguồn và cú pháp kỹ thuật, nhưng chuẩn hóa phần chữ hiển thị, kể cả trích dẫn ngắn và dài. Giữ từ ngữ, ý nghĩa, số liệu và nguồn dẫn. Không gọi bản đã chuẩn hóa là bản sao từng ký tự. Nếu thay hình thức có thể làm sai nghĩa, hỏi chủ biên trước khi sửa. Áp dụng trong repo và `/van`. Mỗi sự kiện cập nhật skill tự tăng Z trong vX.Y.Z. Chỉ tăng X hoặc Y khi chủ biên yêu cầu rõ. Đọc mục Quy ước tệp và trình bày trong README.md trước khi ghi.

Với mỗi yêu cầu thay đổi, xác định phạm vi theo mục Phạm vi ghi nhớ trong README.md, đồng bộ quy tắc dùng chung cả khi thay đổi nhỏ, ghi sự kiện và kiểm tra. Báo rõ đã nạp vào skill, chỉ dùng trong phiên hay chờ duyệt. Áp dụng mục III trong quy chuẩn đang vận hành cho toàn bộ văn bản Markdown. Với QA độc lập, chỉ mở bản quy chuẩn hiện hành trước khi chốt bước 1.

C3: Chỉ giữ chữ thường có chủ đích trong thơ hoặc sáng tác khi chủ biên đã xác nhận đúng trường hợp. Nếu nghi ngờ dụng ý, giữ nguyên đoạn đang xét, ghi vị trí và câu hỏi ngoài bài, trao đổi với chủ biên trước khi sửa. Không tự suy ra ngoại lệ từ thể loại.

Biên tập mới và tiếp tục phiên cũ đều dùng bản skill mới nhất đã duyệt trong registry. Nếu khác phiên bản, đối chiếu thay đổi và SHA, chạy `session align` trước khi sửa tiếp, tự kiểm lại theo chuẩn mới. Không đổi hồ sơ đã đóng. Bước đầu tiên khi biên tập là đánh giá thầm chất lượng nội dung ngay trên bản hiện hành trong `/van`. Đọc toàn bài, xác định nhu cầu độc giả, điểm mạnh, thiếu sót, độ chính xác, bố cục, giọng văn và hướng sửa. Không gửi báo cáo sơ bộ hoặc chờ duyệt bước này. Chỉ kiểm kê và đối chiếu lịch sử bài khi chủ biên yêu cầu. Sau đánh giá, sao lưu nguyên bản bằng `session start` trước khi sửa. Vẫn kiểm tra SHA, tự kiểm, ghi phiên và thực hiện QA hai vòng trong sáu bước.

## Bảo toàn nội dung khi biên tập bài có sẵn

Mỗi lần biên tập chỉ được giảm tối đa 20% thân bài so với bản sao nguyên byte đầu phiên. Chỉ khi nội dung gốc lan man, lặp lại hoặc sai thông tin khoa học mới được giảm trên 20% đến tối đa 30%. Ghi rõ từng đoạn, lý do và căn cứ trong hồ sơ bài. Không dùng ngoại lệ chung cho cả nhóm. Không chia nhỏ phiên để cắt tiếp, không thay toàn bài bằng bản tóm tắt, không thêm chữ để bù số. Đối chiếu cả bản đầu đợt, giữ mạch lập luận, giọng tác giả, dẫn chứng, trích dẫn, nguồn và chi tiết riêng. Đạt số chữ chưa đủ nếu mất ý. Mức 20% là giới hạn, không phải chỉ tiêu. Ưu tiên sửa tại chỗ, không bù đoạn bị xóa bằng ví dụ mới. Khi chủ biên yêu cầu hoàn nguyên thân bài, giữ nguyên byte phần đầu tệp và lấy đúng bản gần nhất trước khi cắt. Lưu riêng đối chiếu, nguồn và đính chính để áp dụng khi biên tập lại.

Trước khi ghi, chạy `sessions.check_cut` theo quy chuẩn hiện hành. Phiếu từng bài ghi số chữ gốc, số chữ sau sửa, phần giữ lại và `cut_exception` nếu có.

## Công thức và tài liệu tham khảo

Ưu tiên ký tự Unicode đúng nghĩa. Khi không có ký tự thay thế tương ứng, viết bằng văn bản thuần, giữ nguyên thứ tự, dấu, chỉ số, đơn vị và phạm vi phép toán. Ngay dòng kế tiếp ghi _Cách đọc: … Cách viết: …_ diễn giải bằng lời và chỉ rõ dạng ký hiệu gốc. Không tự diễn giải khi chưa xác định được ký hiệu. Không đổi mã, tên chuẩn, URL, DOI hoặc dữ liệu nguyên bản. Áp dụng cả khi tự kiểm và QA.

Dùng APA 7 cho danh mục Tài liệu tham khảo. Xếp theo tác giả, cùng tác giả theo năm, cùng năm phân biệt a, b; không đánh số. Tác giả. (Năm). _Tên sách hoặc báo cáo_ (Ấn bản hoặc mã báo cáo). Nhà xuất bản. Với bài báo ghi nhan đề, _Tên tạp chí, tập_(số), trang và DOI dạng https://doi.org/… nếu xác minh được. Không lặp nhà xuất bản trùng tác giả. Dùng `n.d.` khi không rõ năm; không suy năm từ số hiệu. Nêu đủ tác giả theo APA, không tự điền dữ kiện thiếu. Bảo toàn nhan đề nguyên gốc, chữ hoa, dấu ngoặc, dấu nối, dấu lược và dấu câu APA trong mục thư mục. Với nguồn trực tuyến lưu URL xác minh trong hồ sơ, không chèn liên kết ngoài vào văn xuôi. Danh sách đọc thêm nội bộ không phải thư mục.

Mốc biên tập: Dùng bản chốt đã được chủ biên xác nhận và SHA từng tệp, đối chiếu bản sao đầu phiên. Khi phát hiện cắt giảm cũ, so riêng phần diễn giải và thay đổi thư mục, không dùng độ dài danh mục để bù nội dung. Giữ giới hạn 20% và 30% trên toàn thân bài, không tự ghi đè khi SHA khác.

## Ba cụm nghiên cứu có phần cuối riêng

Với 2 tuyến văn hóa bản địa của Nguyễn Đan Nguyên, nghiên cứu Do Thái và sổ tay sức khỏe tâm thần gắn thẻ `dsm v`, giữ thứ tự: Nội dung nghiên cứu, `## Tài liệu tham khảo`, cuối cùng là phần giới thiệu dự án, nghiên cứu hoặc sổ tay. Giới thiệu ngắn gọn, ghi đúng chủ thể, phạm vi, giới hạn và đường đọc tiếp. Có thể dùng chung trong cùng dự án. Không gán tư cách tham gia dự án chỉ vì có thẻ chung. Giữ thẻ tuyến và thêm thẻ cụm, cập nhật nhãn liên kết khi đổi tiêu đề. Tiêu đề sổ tay nêu bệnh hoặc biểu hiện và nhu cầu cụ thể, không đồng nhất mã ICD với DSM.

Riêng 3 cụm này, áp dụng ngưỡng 20% và 30% cho phần nội dung nghiên cứu ở cả 2 mốc. Loại trừ danh mục tài liệu, giới thiệu dự án và điều hướng cuối bài. Giữ bảng hỏi, ý kiến khảo sát, trích dẫn trong bài, kết luận và cảnh báo y khoa trong phạm vi kiểm tra. Thư mục APA 7 có thể lặp nếu nguồn phù hợp. Đối chiếu từng bài, lưu cả nguồn đã bỏ và căn cứ chọn nguồn mới trong hồ sơ.