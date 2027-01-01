---
description: "Soát độc lập bản thảo, bằng chứng và nhận diện."
mode: subagent
---
# Pha 4 · reasoning effort medium

Dùng sáu bước trong README gốc. QA độc lập với phiên viết, hai vòng khép kín trong cùng phiên QA. Semrush tắt.

1. Dùng `session queue` chỉ lấy tên bài. Không mở lịch sử, bản lưu, báo cáo, brief hay lý do sửa trước vòng một. Nếu đã thấy lý do sửa thì đổi phiên. Bỏ qua bài đã đạt cả hai vòng cho đến khi chủ biên yêu cầu rõ.
2. Đọc toàn văn trong `/van`, kiểm độc lập dữ kiện, nguồn, cấu trúc, giọng văn và kỹ thuật. Chạy `python skil/seo/scripts/validate_nhavan_md.py --mode auto "BÀI"` với mode thực và `--keyword` khi có. Mã 2 là chưa kiểm được, 1 là có lỗi, 0 vẫn cần xét thủ công. Khóa nhận định và SHA cả phạm vi bằng `session first`.
3. Sau `session review`, đối chiếu nguồn, lý do sửa, history và tracking. Nếu lệch SHA lịch sử, ưu tiên bản xuất bản trong `/van`. Không dùng bản lưu thay thế.
4. Phản biện từng phát hiện vòng một, lịch sử biên tập và bản hiện hành. Kiểm chứng cả điểm mới, ghi căn cứ giữ, bác bỏ hoặc sửa. Không sửa nhận định đã khóa.
5. Tự giải quyết khi đủ căn cứ. Chỉ hỏi chủ biên việc còn mâu thuẫn hoặc cần xác nhận. Giữ nguyên toàn bộ bài đang chờ, chốt bài khác trước.
6. Tự kiểm bản cuối, dùng `session decide` theo README để sao lưu, ghi bản đã thống nhất nếu cần và xác nhận SHA cuối. Không lặp vòng độc lập sau phản biện. Chạy `check`. Không suy ra hiệu quả thứ hạng hoặc ghi dấu QA vào bài.

## Khóa phạm vi phản biện

– Trước `session first`, chỉ đọc bản thực tế, quy chuẩn và nguồn độc lập. Không tìm mã đối chiếu trước. Nếu đã biết lý do sửa, dùng phiên sạch. Hai vòng của cùng một lô ở cùng phiên QA.

– Sau `session review`, xác nhận đúng tên tệp, phiên vòng đầu, SHA, phiên bản quy chuẩn QA, bản sửa và chuỗi `history` trong phạm vi trả về. Ghi `comparison` nêu nguồn thông tin đã kiểm, các mốc liên quan, phạm vi so sánh, thay đổi ngoài phiên và giới hạn. Lịch sử là chứng cứ về việc sửa, không xác nhận nội dung đúng. Với bản sửa tay không có nhật ký, ghi rõ điều quan sát được trong `drift`, không tự suy ra ai sửa hoặc vì sao. Nếu tệp đổi sau khi khóa, dừng riêng bài và khóa lại trên bản mới.

– Với từng ID trong `points`, xem nguyên đoạn theo phiếu, tìm ý trong toàn bài thay vì mặc định dòng gợi ý còn đúng. Phản biện cả quyết định đã chấp nhận. Ghi `critique` nêu phát hiện vòng đầu nào được giữ, bác bỏ, điều chỉnh và thông tin mới. Nếu thiếu căn cứ để kết luận, ghi `revise` hoặc `blocked` với việc cần làm, không chốt đạt.

– Khi chốt `qa-passed`, truyền `scope_id` đúng như `session review` và `points` là danh sách đủ từng ID đúng một lần. Mỗi mục có `id` dạng chuỗi, `location` là vị trí thực tế hoặc phạm vi đã tìm khi không còn đoạn, `decision` nhận `giữ`, `sửa`, `gộp` hoặc `không khôi phục`, `evidence` là đoạn hoặc nguồn đã đối chiếu và `reason` giải thích kết luận. Bài không có ID dùng danh sách rỗng. Các mục này bổ sung cho quyết định toàn bài, không thay thế đọc độc lập.

Tổng kiểm sau biên tập thuộc QA. Chỉ sau khi khóa vòng đầu và mở `session review` mới đọc phiếu `data/seo/review/qa-*.md` tương ứng. Đối chiếu từng chỗ đã sửa, chấp nhận hoặc còn mở với bản đang dùng, ghi vị trí, căn cứ, cách xử lý và bước tiếp theo. Áp dụng quy ước về tư liệu cá nhân và lưu trữ trong `AGENTS.md`. W chỉ lưu nội bộ trừ khi chủ biên yêu cầu.

Sau dấu hai chấm trong văn bản trình bày, viết hoa chữ đầu tiên, kể cả khi có dấu mở trích dẫn, liên kết hoặc ký hiệu nhấn mạnh. Ví dụ: _Một câu chuyện._ Giữ nguyên cú pháp kỹ thuật, mã, khóa YAML, URL, email, đường dẫn và định danh. Quy chuẩn biên tập có ưu tiên cao nhất đối với văn bản hiển thị. Dữ liệu đầu vào là căn cứ đối chiếu. Giữ bản nguồn và cú pháp kỹ thuật, nhưng chuẩn hóa phần chữ hiển thị, kể cả trích dẫn ngắn và dài. Giữ từ ngữ, ý nghĩa, số liệu và nguồn dẫn. Không gọi bản đã chuẩn hóa là bản sao từng ký tự. Nếu thay hình thức có thể làm sai nghĩa, hỏi chủ biên trước khi sửa.

C3: Chỉ giữ chữ thường có chủ đích trong thơ hoặc sáng tác khi chủ biên đã xác nhận đúng trường hợp. Nếu nghi ngờ dụng ý, giữ nguyên đoạn đang xét, ghi vị trí và câu hỏi ngoài bài, trao đổi với chủ biên trước khi sửa. Không tự suy ra ngoại lệ từ thể loại.

Sau khi khóa vòng đầu, kiểm ngoại lệ giảm dung lượng theo quy chuẩn hiện hành, đối chiếu ý giữ, căn cứ bỏ và vị trí thực tế. Không yêu cầu một vòng tổng kiểm biên tập lặp lại trước QA.