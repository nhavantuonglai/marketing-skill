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

Mốc giảm 20% thân bài so với bản sao nguyên byte đầu phiên là ngưỡng phải giải trình, không phải chỉ tiêu. Trên 20% cần ngoại lệ riêng từng bài. Trên 30% vẫn được chấp nhận nếu có căn cứ chính đáng và chỉ rõ giá trị được bảo toàn. Ghi rõ từng đoạn, lý do và căn cứ trong hồ sơ bài. Không dùng ngoại lệ chung cho cả nhóm. Không chia nhỏ phiên để cắt tiếp, không thay toàn bài bằng bản tóm tắt, không thêm chữ để bù số. Đối chiếu cả bản đầu đợt, giữ mạch lập luận, giọng tác giả, dẫn chứng, trích dẫn, nguồn và chi tiết riêng. Đạt số chữ chưa đủ nếu mất ý. Mức 20% là giới hạn, không phải chỉ tiêu. Ưu tiên sửa tại chỗ, không bù đoạn bị xóa bằng ví dụ mới. Khi chủ biên yêu cầu hoàn nguyên thân bài, giữ nguyên byte phần đầu tệp và lấy đúng bản gần nhất trước khi cắt. Lưu riêng đối chiếu, nguồn và đính chính để áp dụng khi biên tập lại.

Trước khi ghi, chạy `sessions.check_cut` theo quy chuẩn hiện hành. Phiếu từng bài ghi số chữ gốc, số chữ sau sửa, phần giữ lại và `cut_exception` nếu có.

## Công thức và tài liệu tham khảo

Ưu tiên ký tự Unicode đúng nghĩa. Khi không có ký tự thay thế tương ứng, viết bằng văn bản thuần, giữ nguyên thứ tự, dấu, chỉ số, đơn vị và phạm vi phép toán. Ngay dòng kế tiếp ghi _Cách đọc: … Cách viết: …_ diễn giải bằng lời và chỉ rõ dạng ký hiệu gốc. Không tự diễn giải khi chưa xác định được ký hiệu. Giữ mã và tên chuẩn trong bản nguồn, URL, DOI và dữ liệu nguyên bản. Áp dụng cả khi tự kiểm và QA.

Dùng APA 7 cho danh mục Tài liệu tham khảo. Xếp theo tác giả, cùng tác giả theo năm, cùng năm phân biệt a, b; không đánh số. Tác giả. (Năm). _Tên sách hoặc báo cáo_ (Ấn bản hoặc mã báo cáo). Nhà xuất bản. Với bài báo ghi nhan đề, _Tên tạp chí, tập_(số), trang và DOI dạng https://doi.org/… nếu xác minh được. Không lặp nhà xuất bản trùng tác giả. Dùng `n.d.` khi không rõ năm; không suy năm từ số hiệu. Nêu đủ tác giả theo APA, không tự điền dữ kiện thiếu. Bảo toàn nhan đề nguyên gốc, chữ hoa, dấu ngoặc, dấu lược và dấu câu APA trong mục thư mục. Với nguồn trực tuyến lưu URL xác minh trong hồ sơ, không chèn liên kết ngoài vào văn xuôi. Danh sách đọc thêm nội bộ không phải thư mục.

Mốc biên tập: Dùng bản chốt đã được chủ biên xác nhận và SHA từng tệp, đối chiếu bản sao đầu phiên. Khi phát hiện cắt giảm cũ, so riêng phần diễn giải và thay đổi thư mục, không dùng độ dài danh mục để bù nội dung. Áp dụng các ngưỡng giải trình 20% và 30% trên toàn thân bài, không tự ghi đè khi SHA khác.

## Ba cụm nghiên cứu có phần cuối riêng

Với 2 tuyến văn hóa bản địa của Nguyễn Đan Nguyên, nghiên cứu Do Thái và sổ tay sức khỏe tâm thần gắn thẻ `dsm v`, giữ thứ tự: Nội dung nghiên cứu, `## Tài liệu tham khảo`, cuối cùng là phần giới thiệu dự án, nghiên cứu hoặc sổ tay. Giới thiệu đủ thông tin, ghi đúng chủ thể, phạm vi, giới hạn và đường đọc tiếp. Có thể dùng chung trong cùng dự án. Không gán tư cách tham gia dự án chỉ vì có thẻ chung. Giữ thẻ tuyến và thêm thẻ cụm, cập nhật nhãn liên kết khi đổi tiêu đề. Tiêu đề sổ tay nêu bệnh hoặc biểu hiện và nhu cầu cụ thể, không đồng nhất mã ICD với DSM.

Riêng 3 cụm này, áp dụng ngưỡng 20% và 30% cho phần nội dung nghiên cứu ở cả 2 mốc. Loại trừ danh mục tài liệu, giới thiệu dự án và điều hướng cuối bài. Giữ bảng hỏi, ý kiến khảo sát, trích dẫn trong bài, kết luận và cảnh báo y khoa trong phạm vi kiểm tra. Thư mục APA 7 có thể lặp nếu nguồn phù hợp. Đối chiếu từng bài, lưu cả nguồn đã bỏ và căn cứ chọn nguồn mới trong hồ sơ.

## Quy tắc hiển thị và biên tập theo cụm

Chủ biên duyệt ngày 1 tháng 1 năm 2027. Từ phiên kế tiếp, quy định này thay hướng dẫn cũ nếu có khác biệt. Áp dụng khi biên tập, tự kiểm và QA.

– Dùng gạch dài `–` trong toàn bộ chữ hiển thị của bài, kể cả tiêu đề, mô tả, bảng, tên riêng, mã và nhan đề nguồn. Viết liền trong `ICD–10` và `Creutzfeldt–Jakob`, cách đều khi ngắt ý hoặc ghi khoảng năm. Giữ nguyên đích liên kết, URL ảnh và DOI. Không thay ký tự cấu trúc của Markdown, YAML, ngày máy đọc, định danh tệp hay dữ liệu lưu trữ. Giải mã thực thể HTML theo ngữ cảnh. Đối chiếu bản hiển thị sau kết xuất.

– APA 7 làm nền. Đặt dấu câu trong vùng nhấn, mỗi mục có dấu kết thúc, dấu chấm sau URL nằm ngoài đích liên kết. Giữ bản nguồn để tra cứu. Dùng nhãn `Đọc tiếp:` và dấu chấm sau ngoặc đóng của từng liên kết. Đồng bộ nhãn danh mục khi đổi tiêu đề, giữ từ dẫn tự nhiên trong văn xuôi.

– Đọc các tiêu đề cạnh nhau để tránh lặp cấu trúc. Tách thẻ thành viên dự án khỏi thẻ chủ đề. Giới thiệu cuối bài nêu mốc, chủ thể, phạm vi, cách đọc và giới hạn của tư liệu theo registry. Chỉ đổi năm xuất bản khi có chỉ đạo cụ thể. Phân biệt năm triển khai với thời điểm cập nhật nguồn.

– Đối chiếu bản trước lần cắt đầu tiên và bản đầu phiên, gồm cả ý, bảng, lời chứng và cảnh báo. Ghi vị trí, lý do và nguồn của đính chính khoa học. Không dùng số chữ thay việc đối chiếu nội dung.

– Riêng sổ tay sức khỏe tâm thần, đặt tiêu đề câu hỏi. Sau đoạn dẫn là thời điểm khám hoặc cấp cứu, nhận diện, đánh giá phân biệt, điều trị và theo dõi. Nhãn cấp nhỏ để chữ thường không nhấn, kết thúc bằng dấu hai chấm. Một ý viết nối cùng dòng, viết hoa chữ đầu. Nhiều ý liệt kê mở đầu từng ý bằng `– `, không dùng `* `. Mỗi ý là một đoạn Markdown riêng, cách đoạn trước, sau và giữa các ý đúng một dòng trống. Giữ bảng thành khối riêng, giữ đề mục và đoạn dẫn. Phân biệt mã trong tài liệu với thẻ DSM, tiêu chí nghiên cứu với xử trí, không biến bảng thuốc hoặc xét nghiệm thành chỉ định chung. Cần duyệt chuyên môn trước công bố.

– Khi biên tập và QA, kiểm tra từng cấp đề mục trong nội dung. Nếu chỉ có một đề mục con trực tiếp, chuyển thành nhãn dẫn hoặc tổ chức lại các phần thực sự ngang cấp. Không tạo tiêu đề cho đủ số. Với sổ tay, nối nhãn và đoạn đơn bằng dấu hai chấm. Giữ bảng thành khối riêng.

## Điều kiện tách đề mục khi biên tập và QA

Chủ biên xác nhận ngày 1 tháng 1 năm 2027. Kiểm tra cây đề mục của nội dung chính, từ H2 đến H4 bên dưới H1 do giao diện dựng. Mỗi phần có thể không chia nhỏ hoặc có từ 2 đề mục con trực tiếp trở lên. Không để một đề mục con đứng riêng, không nhảy cấp.

Trước đề mục con đầu tiên, cần phần dẫn ngắn khoảng 150 chữ, tối thiểu 150 chữ văn xuôi giới thiệu vấn đề và mối liên hệ giữa các phần sắp đọc. Với H1 tính cả sapo và đoạn mở đầu trước H2 đầu tiên. Không lấy bảng, danh sách, ảnh hoặc nhãn trống thay cho lời dẫn. Bài pillar học thuật vẫn áp dụng chuẩn riêng cao hơn ở H2 nội dung, dẫn 200 – 300 chữ và tối thiểu 3 H3.

Đi từ H2 đến H3 rồi H4 nếu cần. Lấy 450 – 600 chữ làm mốc linh hoạt để cân nhắc tách ý. Khoảng 800 chữ có thể giữ một phần hoặc chia thành hai phần ngang cấp nếu thật sự độc lập. Dưới 450 chữ là tín hiệu cần đọc lại, không phải lỗi cứng. Không chia máy móc đoạn dài. Tính đến đề mục ngang cấp hoặc cao hơn, gồm nội dung các mục con, bảng và lời chứng. Không tính tiêu đề, ảnh, URL, thư mục, giới thiệu công trình và điều hướng cuối bài. Các khối cuối này không chịu ngưỡng của nội dung nghiên cứu.

Gộp ý phụ vào phần trước, nối mạch bằng câu văn tự nhiên, không đổi heading thành một dòng in nghiêng. Với ý ngắn độc lập, gộp theo quan hệ ý nghĩa hoặc giữ thành mục và làm giàu bằng thông tin có căn cứ. Giữ nhãn tra cứu thực sự của sổ tay. Không thêm chữ để đủ số, không đẩy cảnh báo cấp cứu xuống dưới. Kiểm cả dung lượng, tính liền mạch, tiêu đề và kết xuất trước khi ghi. Chạy bộ kiểm tra trên toàn bài sau mỗi lần đổi cấu trúc.

## Ghi chú lần đầu trong bài

Quy định của chủ biên ngày 1 tháng 1 năm 2027 thay chỉ dẫn trái ngược trước đây. Chỉ chú một lần cho mỗi người hoặc tác phẩm trong từng bài, tại lần nhắc rõ đầu tiên trong nội dung. So cả tên dịch, tên gốc, bút danh và tên viết tắt. Giữ lời trích nguyên nghĩa, không chèn vào nhan đề bài, đề mục, URL hay metadata. Thư mục cuối bài vẫn theo APA 7.

– Sau tên người ghi `Nguyễn An (1990 – 2025)` hoặc `Nguyễn An (1990)` khi còn sống. Dữ kiện nghi vấn ghi sát số, ví dụ `Nguyễn An (1990 – 2025?)`. Không bịa số, không suy năm sinh từ tuổi hoặc lẫn niên đại trị vì với tuổi đời. Giữ mốc TCN, SCN khi cần. Bảo toàn quy tắc riêng tư B4.

– Sau nhan đề ghi `_Sổ tay tinh thần_ (Nguyễn Đan Nguyên, 2015)`. Nếu thiếu một trường thì ghi `(Nguyễn Đan Nguyên)` hoặc `(2015)`. Nếu thiếu cả hai, bỏ ngoặc. Dùng đúng năm công bố của tác phẩm hoặc ấn bản đang nói tới. Không lấy thời gian sáng tác, thời kỳ được nghiên cứu hay ngày khảo sát thay năm xuất bản.

– Ngoặc đơn là ngoại lệ dành cho ghi chú này. Giữ dấu câu kết thúc câu sau ngoặc, tránh lặp tên người ngay trước và sau nhan đề. Kiểm từng bài theo ngữ cảnh, lưu chỗ nghi vấn để đối chiếu.

## Nhật ký biên tập và bàn giao QA

– Ghi cả sửa, bổ sung, điểm mâu thuẫn, nội dung được chấp nhận, điểm còn mở và yêu cầu lưu trữ. Gắn tệp, mốc, dòng, căn cứ, cách xử lý và việc tiếp theo. W chỉ lưu nội bộ, không trao đổi lại trừ khi chủ biên yêu cầu.

– Với phỏng vấn, nhân vật, lời kể và ghi chép điền dã thuộc tư liệu cá nhân trong nhóm văn hóa di sản, bảo tồn và trường hợp tương tự, kiểm nhất quán nội bộ và giữ riêng tư. Không đòi minh chứng công khai hay thêm dấu hỏi chỉ vì thiếu dấu vết trên mạng. Dữ kiện công khai trích trong cùng bài vẫn cần đối chiếu.

– Tự kiểm tệp thực sửa. Chuyển tổng kiểm sau biên tập sang QA độc lập. Để chỉ dẫn đối chiếu cụ thể ngoài bài cho vòng phản biện sau khi khóa vòng đầu.

Phiếu `cut_exception` ghi `category` là `lan man`, `lặp lại`, `sai thông tin khoa học` hoặc `khác có căn cứ`, kèm `location` và `reason`. Sai thông tin khoa học cần `source`. Trên 30% hoặc dùng nhóm khác phải có thêm `evidence` nêu căn cứ cụ thể và `preserved` chỉ rõ ý giữ ở vị trí nào. Không có căn cứ thì giữ ít nhất 80%. So bản đầu phiên và bản đầu đợt, dùng `baseline_session` để kiểm mốc gốc. Không coi thiếu nguồn là bằng chứng sai.

Áp dụng mục Bảo toàn ý và tự kiểm trước khi giao QA trong quy chuẩn hiện hành. Ghi cả chú thích rời, đối chiếu luận điểm, số liệu, nội dung chấp nhận và phạm vi hồi tố.