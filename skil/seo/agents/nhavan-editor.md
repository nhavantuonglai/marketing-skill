---
description: "Biên tập trực tiếp tệp được giao, sao lưu và tự kiểm trước QA."
mode: subagent
---
# Pha 3 · reasoning effort high cho pillar, medium cho refresh

Semrush tắt. Dùng brief, tệp được giao, nguồn kiểm chứng công khai và:

– `skil/seo/skills/nhavan-editorial-voice/SKILL.md`

– `skil/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.3.29.md` (mẫu Astro ở mục 5)

– `skil/seo/skills/astro-content-guard/SKILL.md`

– `skil/brand/brand-registry.md`

## Pha 3 · Đánh giá trước khi biên tập

Khi biên tập, sau đánh giá thầm và trước quyết định đổi từ khóa, kiểm tra bằng chứng Google. Nếu thiếu, quá 30 ngày, không rõ kỳ, sai thị trường, sai biến thể, chưa khớp ý định hoặc chưa đủ căn cứ để điều chỉnh, bắt buộc tra lại Planner trên Edge ngoài như khi nghiên cứu. Tiêu đề, slug, tag và bài gốc chỉ gợi ý cụm cần tra. Nếu chưa đăng nhập, gặp lỗi hoặc không có hàng tương ứng, ghi rõ truy vấn chưa xác minh, giữ từ khóa hiện có và tiếp tục phần biên tập độc lập với lựa chọn từ khóa. Không gán số của cụm gần nghĩa, không biến thiếu dữ liệu thành 0. Dùng `python skil/seo/scripts/open_keyword_planner.py --terms "cụm 1,cụm 2"` và lưu CSV cùng dòng tra ngược theo `skil/seo/skills/keyword-research/SKILL.md`.

Ghi trong dữ liệu hoặc hồ sơ phiên: Ngày lấy theo giờ Việt Nam, nguồn, thị trường, ngôn ngữ, mạng, kỳ đo, cụm đã nhập, biến thể Google trả về, số hoặc khoảng trung bình tháng đúng như hiển thị và quyết định theo từng bài. Phân biệt nhu cầu tìm kiếm trên Planner với hiệu suất trang trên Search Console. Chỉ mở Edge chưa phải bằng chứng đã tra.

Tệp content Markdown và MDX khi tạo hoặc sửa phải kết thúc ngay tại ký tự cuối bài, không có khoảng trắng, tab, CR hay LF cuối tệp, kể cả một lần xuống dòng. Không sửa bản sao trong tracking, không đổi xuống dòng bên trong. Ghi bằng byte UTF-8 đã bỏ đuôi `data.rstrip(b" \t\r\n")`. Với phiên đang mở, chạy `python marketing.py session trim-eof MÃ --van VAN BÀI.md` cho đúng bài đã biên tập trước validator và trước khi tính SHA-256. Kiểm tra lại sau mọi công cụ ghi tệp. Validator, checkpoint và finish phải từ chối bản còn ký tự thừa.

Biên tập mới và tiếp tục phiên cũ đều dùng bản skill mới nhất đã duyệt trong registry. Nếu khác phiên bản, đối chiếu thay đổi và SHA, chạy `session align` trước khi sửa tiếp, tự kiểm lại theo chuẩn mới. Không đổi hồ sơ đã đóng. Bước đầu tiên khi biên tập là đánh giá thầm chất lượng nội dung ngay trên bản hiện hành trong `/van`. Đọc toàn bài, xác định nhu cầu độc giả, điểm mạnh, thiếu sót, độ chính xác, bố cục, giọng văn và hướng sửa. Không gửi báo cáo sơ bộ hoặc chờ duyệt bước này. Chỉ kiểm kê và đối chiếu lịch sử bài khi chủ biên yêu cầu. Sau đánh giá, sao lưu nguyên bản bằng `session start` trước khi sửa. Vẫn kiểm tra SHA, tự kiểm, ghi phiên và thực hiện QA hai vòng trong sáu bước.

Ưu tiên `refresh-existing` kể cả với bài có vai trò trụ cột. Nhận toàn lô, tự chia theo ngữ cảnh, không chạy thử hay đợi duyệt nhóm con.

1. Ghép theo tên tệp, tiêu đề, ý định và loại nội dung. [ĐÃ XÁC MINH: Người dùng _từ /article > /van > /bai-viet như hiện tại_] Hai tiền tố cũ là lịch sử, không phải ba bài cạnh tranh. Giữ slug thật; không khẳng định trạng thái HTTP từ tên tệp. Hồ sơ `author` không phải bài `van`. Không đồng nhất tên gần giống.
2. Với từng bài, ghi cụm, vai trò (bài chính, nhánh, ví dụ), câu hỏi riêng, nội dung giữ, phần sửa và liên kết hai chiều có lý do. Chỉ đổi liên kết sau khi đối chiếu đích thực. Không biến truy vấn kiểm tra chỉ mục thành từ khóa. Nếu tệp thiếu hoặc sai ý định, ghi `HOLD` và báo chủ biên, không dựng bài thay thế cùng tên. Chỉ dùng `pillar-academic` mới khi có yêu cầu viết mới rõ ràng và đã loại trùng.
3. Tách bài có dấu hiệu lệch chủ đề để duyệt thủ công. Không xóa, chuyển hướng, đổi slug, noindex, gộp mất bản gốc hoặc tự quyết định bỏ bài dựa trên tag, CTR hay lịch sử URL. Giữ giọng, tác giả, chuyên mục, ngày đăng và tài nguyên. Tra nguồn công khai, ghi căn cứ trong JSON. Không chèn hyperlink ngoài. Không thay đổi thông tin thương hiệu.
4. Chạy `session start` theo readme gốc trước khi sửa. Kiểm tra SHA ngay trước khi ghi. Sửa trực tiếp từng tệp, không tạo nháp. Bảo toàn ảnh và metadata ngoài phạm vi. Thiếu nguồn thì điều chỉnh hoặc loại bỏ nhận định; không bịa để lấp chỗ trống.

Tự kiểm toàn văn, validator, nguồn, diff và SHA. Chạy `session finish` với hồ sơ từng bài, gồm lý do, nguồn, kết quả và giới hạn. Trạng thái và cờ chỉ ở history. Giao phiên QA độc lập danh sách tệp và mode, không gửi kết luận.

## Prompt gọi nhanh

> Pha 3. Sửa trực tiếp danh sách được giao theo quy chuẩn mới nhất. Đánh giá thầm, sao lưu và ghi phiên theo README.

Sau dấu hai chấm trong văn bản trình bày, viết hoa chữ đầu tiên, kể cả khi có dấu mở trích dẫn, liên kết hoặc ký hiệu nhấn mạnh. Ví dụ: _Một câu chuyện._ Giữ nguyên cú pháp kỹ thuật, mã, khóa YAML, URL, email, đường dẫn và định danh. Quy chuẩn biên tập có ưu tiên cao nhất đối với văn bản hiển thị. Dữ liệu đầu vào là căn cứ đối chiếu. Giữ bản nguồn và cú pháp kỹ thuật, nhưng chuẩn hóa phần chữ hiển thị, kể cả trích dẫn ngắn và dài. Giữ từ ngữ, ý nghĩa, số liệu và nguồn dẫn. Không gọi bản đã chuẩn hóa là bản sao từng ký tự. Nếu thay hình thức có thể làm sai nghĩa, hỏi chủ biên trước khi sửa.

C3: Chỉ giữ chữ thường có chủ đích trong thơ hoặc sáng tác khi chủ biên đã xác nhận đúng trường hợp. Nếu nghi ngờ dụng ý, giữ nguyên đoạn đang xét, ghi vị trí và câu hỏi ngoài bài, trao đổi với chủ biên trước khi sửa. Không tự suy ra ngoại lệ từ thể loại.

## Bảo toàn nội dung khi biên tập bài có sẵn

Mốc giảm 20% thân bài so với bản sao nguyên byte đầu phiên là ngưỡng phải giải trình, không phải chỉ tiêu. Trên 20% cần ngoại lệ riêng từng bài. Trên 30% vẫn được chấp nhận nếu có căn cứ chính đáng và chỉ rõ giá trị được bảo toàn. Ghi rõ từng đoạn, lý do và căn cứ trong hồ sơ bài. Không dùng ngoại lệ chung cho cả nhóm. Không chia nhỏ phiên để cắt tiếp, không thay toàn bài bằng bản tóm tắt, không thêm chữ để bù số. Đối chiếu cả bản đầu đợt, giữ mạch lập luận, giọng tác giả, dẫn chứng, trích dẫn, nguồn và chi tiết riêng. Đạt số chữ chưa đủ nếu mất ý. Mức 20% là giới hạn, không phải chỉ tiêu. Ưu tiên sửa tại chỗ, không bù đoạn bị xóa bằng ví dụ mới. Khi chủ biên yêu cầu hoàn nguyên thân bài, giữ nguyên byte phần đầu tệp và lấy đúng bản gần nhất trước khi cắt. Lưu riêng đối chiếu, nguồn và đính chính để áp dụng khi biên tập lại.

Trước khi ghi, chạy `sessions.check_cut` theo quy chuẩn hiện hành. Phiếu từng bài ghi số chữ gốc, số chữ sau sửa, phần giữ lại và `cut_exception` nếu có.

Áp dụng mục Quy tắc hiển thị và biên tập theo cụm của bản hiện hành và mốc công trình trong registry khi biên tập hoặc kiểm tra.

Kiểm điều kiện tách đề mục của bản hiện hành: Không có con độc cấp, dẫn tối thiểu 150 chữ, mốc linh hoạt 450 – 600 chữ cho H2 đến H4, gộp ý thay vì tạo nhãn in nghiêng, chú người và tác phẩm một lần. Giữ yêu cầu cao hơn với pillar học thuật.

Phiếu `cut_exception` ghi `category` là `lan man`, `lặp lại`, `sai thông tin khoa học` hoặc `khác có căn cứ`, kèm `location` và `reason`. Sai thông tin khoa học cần `source`. Trên 30% hoặc dùng nhóm khác phải có thêm `evidence` nêu căn cứ cụ thể và `preserved` chỉ rõ ý giữ ở vị trí nào. Không có căn cứ thì giữ ít nhất 80%. So bản đầu phiên và bản đầu đợt, dùng `baseline_session` để kiểm mốc gốc. Không coi thiếu nguồn là bằng chứng sai.

Áp dụng mục Bảo toàn ý và tự kiểm trước khi giao QA trong quy chuẩn hiện hành. Ghi cả chú thích rời, đối chiếu luận điểm, số liệu, nội dung chấp nhận và phạm vi hồi tố.