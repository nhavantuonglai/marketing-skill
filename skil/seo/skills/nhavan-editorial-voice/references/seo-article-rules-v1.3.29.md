# Quy chuẩn biên tập nhavan.vn v1.3.29

[ĐÃ XÁC MINH: Chủ biên duyệt C1 – C10 ở v1.2 và làm rõ C1, C6, C9.4 cho v1.3 ngày 29 tháng 12 năm 2026] Áp dụng bản mới nhất đã duyệt trong registry. C1 – C10 của v1.3 thay phần xung đột ở bản trước. Bảo toàn nhận diện, quyền riêng tư và quyết định không bị thay thế. Các bản trước chỉ lưu trữ. Tên mã quyết định cũ trong nguồn được hiểu theo phiên bản tương ứng.

## Căn cứ Google và cách kết thúc tệp content

Khi nghiên cứu từ khóa, bắt buộc mở Microsoft Edge bên ngoài ứng dụng bằng `python skil/seo/scripts/open_keyword_planner.py --terms "cụm 1,cụm 2"` theo mục Lưu từng lượt Planner ở `skil/seo/skills/keyword-research/SKILL.md`, kiểm tra đúng phiên đã đăng nhập và thực sự truy vấn Google Keyword Planner. Không thay bằng trình duyệt tích hợp, CSV cũ hay suy đoán từ bài gốc. Nếu đã mở đúng trang trong lượt nghiên cứu này, dùng tiếp tab đó. Không lưu thông tin đăng nhập hoặc dùng API trả phí.

Khi biên tập, sau đánh giá thầm và trước quyết định đổi từ khóa, kiểm tra bằng chứng Google. Nếu thiếu, quá 30 ngày, không rõ kỳ, sai thị trường, sai biến thể, chưa khớp ý định hoặc chưa đủ căn cứ để điều chỉnh, bắt buộc tra lại Planner trên Edge ngoài như khi nghiên cứu. Tiêu đề, slug, tag và bài gốc chỉ gợi ý cụm cần tra. Nếu chưa đăng nhập, gặp lỗi hoặc không có hàng tương ứng, ghi rõ truy vấn chưa xác minh, giữ từ khóa hiện có và tiếp tục phần biên tập độc lập với lựa chọn từ khóa. Không gán số của cụm gần nghĩa, không biến thiếu dữ liệu thành 0.

Ghi trong dữ liệu hoặc hồ sơ phiên: Ngày lấy theo giờ Việt Nam, nguồn, thị trường, ngôn ngữ, mạng, kỳ đo, cụm đã nhập, biến thể Google trả về, số hoặc khoảng trung bình tháng đúng như hiển thị và quyết định theo từng bài. Phân biệt nhu cầu tìm kiếm trên Planner với hiệu suất trang trên Search Console. Chỉ mở Edge chưa phải bằng chứng đã tra.

Tệp content Markdown và MDX khi tạo hoặc sửa phải kết thúc ngay tại ký tự cuối bài, không có khoảng trắng, tab, CR hay LF cuối tệp, kể cả một lần xuống dòng. Không sửa bản sao trong tracking, không đổi xuống dòng bên trong. Ghi bằng byte UTF-8 đã bỏ đuôi `data.rstrip(b" \t\r\n")`. Với phiên đang mở, chạy `python marketing.py session trim-eof MÃ --van VAN BÀI.md` cho đúng bài đã biên tập trước validator và trước khi tính SHA-256. Kiểm tra lại sau mọi công cụ ghi tệp. Validator, checkpoint và finish phải từ chối bản còn ký tự thừa.

## 1. Chọn chế độ và giọng trước khi viết

Biên tập mới và tiếp tục phiên cũ đều dùng bản skill mới nhất đã duyệt trong registry. Nếu khác phiên bản, đối chiếu thay đổi và SHA, chạy `session align` trước khi sửa tiếp, tự kiểm lại theo chuẩn mới. Không đổi hồ sơ đã đóng. Bước đầu tiên khi biên tập là đánh giá thầm chất lượng nội dung ngay trên bản hiện hành trong `/van`. Đọc toàn bài, xác định nhu cầu độc giả, điểm mạnh, thiếu sót, độ chính xác, bố cục, giọng văn và hướng sửa. Không gửi báo cáo sơ bộ hoặc chờ duyệt bước này. Chỉ kiểm kê và đối chiếu lịch sử bài khi chủ biên yêu cầu. Sau đánh giá, sao lưu nguyên bản bằng `session start` trước khi sửa. Vẫn kiểm tra SHA, tự kiểm, ghi phiên và thực hiện QA hai vòng trong sáu bước.

| Trường | Quy tắc | Xác nhận |
|---|---|---|
| Mục đích | Phối hợp biên tập tiếng Việt, nghiên cứu và SEO. Bài chuyên khảo phục vụ tra cứu, nghiên cứu, giảng dạy đại học và tham khảo chuyên môn. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:1–4] |
| `pillar-academic` | Không giới hạn bài trong khoảng 5.000 – 7.000 chữ. Viết đến khi triển khai đủ vấn đề và chứng cứ, không đặt trần độ dài. Dưới 5.000 chữ, rà lại độ sâu, không kéo dài chỉ để đạt số chữ. | Chủ biên ngày 31/12/2026, thay mốc dung lượng trong cả 2 prompt. |
| Cấu trúc pillar | Đúng 1 H1 sau render. Có 1 H2 mở đầu, tối thiểu 3 H2 nội dung, 1 H2 kết luận. Mở và kết không có H3. Mỗi H2 nội dung có dẫn nhập 200 – 300 chữ trước mục con, nối phần trước và giới thiệu tối thiểu 3 H3. Mỗi H3 triển khai ít nhất 3 đoạn liên kết, không trùng ý. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:10–16,75–78] |
| Độ dài đoạn | Chuyên khảo có thể dùng đoạn 300 – 400 chữ. Tách đoạn theo đơn vị ý để đọc trên điện thoại, không ngắt giữa chứng cứ và lời giải thích. Giữ chức năng dẫn nhập dù chia đoạn. Không loại bài chỉ vì đoạn ngắn. | [ĐÃ XÁC MINH: Người dùng _D3: C._] |
| `refresh-existing` | Giữ mục đích tìm kiếm, thể loại, giọng và dung lượng phù hợp bài gốc. Chỉ sửa khoảng trống có lý do; không áp khung pillar. Không đổi slug, ngày xuất bản, tác giả hoặc chuyên mục khi chưa có yêu cầu. | [ĐÃ XÁC MINH: Người dùng _D1: A._ và _D7: Duyệt_] |
| Nghiên cứu | Từ một hiện tượng cụ thể, đặt câu hỏi, đối chiếu bằng chứng, nêu giới hạn rồi trở lại tác động thực tế. | [ĐÃ XÁC MINH: Người dùng _C1: Duyệt._] |
| Hướng dẫn | Đưa ví dụ, so hai cách làm, giải thích cơ chế, cho người đọc tiêu chí tự chọn; có thể trở lại ví dụ đầu khi kết. | [ĐÃ XÁC MINH: Người dùng _C2: Duyệt._] |
| Sáng tác | Bảo tồn ngôi kể, nhịp, ký ức và khoảng lặng. Chỉ giữ chữ thường có chủ đích trong thơ hoặc sáng tác khi chủ biên đã xác nhận đúng trường hợp. Nếu nghi ngờ dụng ý, giữ nguyên đoạn đang xét, ghi vị trí và câu hỏi ngoài bài, trao đổi với chủ biên trước khi sửa. Không tự suy ra ngoại lệ từ thể loại. Không ép cấu trúc, từ khóa hoặc kết luận học thuật vào tản văn. | [ĐÃ XÁC MINH: Chủ biên xác nhận C3 phương án B, v1.3.3] |

## 2. Lập luận và ngôn ngữ

| Trường | Quy tắc | Xác nhận |
|---|---|---|
| Văn phong | Tiếng Việt chính xác, rõ, gọn, có chiều sâu. Chỉ giữ ngoại ngữ cần thiết, giải nghĩa bằng câu văn hoặc sau dấu phẩy, không dùng ngoặc ngoài ghi chú lần đầu. | [ĐÃ XÁC MINH: Chủ biên C4, v1.3] |
| Viết tắt | Chỉ dùng thuật ngữ phổ biến, thông dụng với độc giả, ví dụ SEO, ADN, AI. Đây là ví dụ, không phải danh sách đóng. Nếu không chắc, viết đầy đủ. Không mặc định cho phép chữ tắt chức danh, địa danh, từ giao tiếp hay biệt ngữ. H1–H3 là ký hiệu kỹ thuật trong brief. | [ĐÃ XÁC MINH: Người dùng _D4: E, chỉ áp dụng từ viết tắt với các thuật ngữ phổ biến và thông dụng (SEO, ADN, AI…)_] |
| Tôn trọng độc giả | Không quy kết tập thể; thu hẹp nhận định về nhóm có bằng chứng. Chỉ dùng thuật ngữ tiêu cực hoặc kỳ thị khi cần làm rõ bối cảnh lịch sử, phân tích và giải thích lý do. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:33–34] |
| Phản biện | Mỗi luận điểm có lý lẽ, chứng cứ và quan điểm đối lập hoặc giới hạn. Khi thích hợp, nêu nguyên nhân, hậu quả, bên chịu tác động và điều thay đổi nếu bối cảnh khác. Đặt nhiều góc nhìn trước tổng hợp; không công kích cá nhân hay tập thể. Thận trọng với chính trị Việt Nam và quan hệ quốc tế. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:63–73] |
| Mạch ý | Mục ngang cấp cùng trục, cân lượng thông tin, không chồng phạm vi. Mục con cụ thể hóa thay vì lặp lại. Không liệt kê suông, loại câu sáo không bổ sung ý. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:15–16,65,75–78] |

## 3. Định dạng và dẫn nguồn

Áp dụng mục III của quy chuẩn biên tập cho phần văn bản hiển thị của mọi tệp Markdown trong bộ skill và bài viết trong `/van`. Giữ nguyên cú pháp kỹ thuật, ví dụ minh họa lỗi trong mã, tên tệp, URL, định danh và dữ liệu nguồn. Các bản sao `tracking/` và quy chuẩn cũ là bằng chứng bất biến, không phải tài liệu vận hành.

– Viết hoa đầu câu, sau dấu hai chấm và trong tên riêng. Viết tiêu đề theo kiểu câu, không viết hoa từng chữ.

– Khi tiêu đề bài hoặc đề mục nêu số lượng cụ thể, viết bằng chữ số Ả Rập, kể cả ở đầu tiêu đề. Ví dụ: 4 ý tưởng triết học thay đổi thế giới quan. Kiểm số nêu trong tiêu đề với các ý thực tế. Phân biệt số đếm với từ chỉ lượng không xác định, thành ngữ, tên riêng và nhan đề tác phẩm cần trích đúng. Không thay số bằng chữ số hàng loạt trong lời văn. Khi tự kiểm, đối chiếu cả title và H2 đến H4.

– Dùng `_…_` để trích dẫn và nhấn mạnh, đặt dấu câu bên trong. Dùng gạch ngang `–` và dấu `…`. Xóa khoảng trắng thừa cuối dòng.

– Viết số đếm, năm và tỷ lệ bằng chữ số, ví dụ 5, 20, 348, 2025, 10%, 10.000. Viết thứ tự bằng chữ, chẳng hạn thứ nhất, thứ hai, thứ ba. Dùng số La Mã cho thế kỷ, ví dụ thế kỷ XV, thế kỷ XIX. Viết niên đại như năm 500 TCN. Giữ số mục, mã quyết định, số phiên bản, ngày tháng và số trong tên riêng đúng chức năng.

– Khi soát, phân biệt số đếm với từ chỉ lượng không xác định và phân biệt tên riêng với viết hoa tùy tiện. Chỉ giữ chữ thường có chủ đích trong thơ hoặc sáng tác khi chủ biên đã xác nhận đúng trường hợp. Nếu nghi ngờ dụng ý, giữ nguyên đoạn đang xét, ghi vị trí và câu hỏi ngoài bài, trao đổi với chủ biên trước khi sửa. Không tự suy ra ngoại lệ từ thể loại.

Ví dụ chuyển từ `"văn học là một hành trình... đi tìm con người."` thành `_Văn học là một hành trình… đi tìm con người._`

[ĐÃ XÁC MINH: Chủ biên áp dụng chung mục III, đối chiếu `skil/seo/references/source-promt-seo.txt:36–51`.]

| Trường | Quy tắc | Xác nhận |
|---|---|---|
| Viết hoa | Đầu câu và tên riêng viết hoa, heading theo kiểu câu. Tôn trọng ngoại lệ sáng tác C3. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:37–39 và người dùng C3] |
| Dấu hai chấm | Sau dấu hai chấm trong văn bản trình bày, viết hoa chữ đầu tiên, kể cả khi có dấu mở trích dẫn, liên kết hoặc ký hiệu nhấn mạnh. Ví dụ: _Một câu chuyện._ Giữ nguyên cú pháp kỹ thuật, mã, khóa YAML, URL, email, đường dẫn và định danh. Quy chuẩn biên tập có ưu tiên cao nhất đối với văn bản hiển thị. Dữ liệu đầu vào là căn cứ đối chiếu. Giữ bản nguồn và cú pháp kỹ thuật, nhưng chuẩn hóa phần chữ hiển thị, kể cả trích dẫn ngắn và dài. Giữ từ ngữ, ý nghĩa, số liệu và nguồn dẫn. Không gọi bản đã chuẩn hóa là bản sao từng ký tự. Nếu thay hình thức có thể làm sai nghĩa, hỏi chủ biên trước khi sửa. | [ĐÃ XÁC MINH: Chủ biên duyệt v1.3.2 ngày 29/12/2026] |
| Dấu câu | Chỉ nhấn và trích ngắn bằng `_…_`. Dấu câu đặt bên trong, ví dụ `_Một câu trọn vẹn._` hoặc `_Tên sách,_ tiếp theo`. Không in đậm, dùng dấu nháy đơn, kép, ngoặc đơn hay backtick làm ngoặc. Dùng `…` thay ba dấu chấm. Gạch ngang `–` cách một khoảng trắng mỗi bên, kể cả giữa hai năm. Đầu câu chỉ cách phía sau. Không để khoảng trắng cuối dòng. | [ĐÃ XÁC MINH: Chủ biên C4, v1.3] |
| Ngoại lệ | Giữ cú pháp YAML, HTML, JSX, MDX, URL, đường dẫn, mã nội dòng, khối mã và JSON-LD. Văn xuôi hiển thị trong MDX vẫn áp dụng quy tắc bài. | [ĐÃ XÁC MINH: Người dùng _D6: Duyệt._] |
| Số và thời gian | Dùng chữ số cho số đếm và năm: 5, 2025, 10%, 10.000. Thứ tự viết chữ: Thứ nhất, thứ hai. Thế kỷ dùng số La Mã: Thế kỷ XIX. Niên đại trước Công nguyên dùng TCN, ví dụ năm 500 TCN. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:48–51 và người dùng D4] |
| Tác giả | Ví dụ `Nguyễn Du (1765 – 1820)` ở lần đầu. Năm sinh của người đang sống chỉ nêu khi cần và có căn cứ. Không suy tình trạng sống. Áp dụng B4, bỏ năm sinh chủ biên. | [ĐÃ XÁC MINH: Chủ biên C4, v1.3] |
| Tác phẩm | Ghi chú tác giả và năm xuất bản trong ngoặc ở lần nhắc đầu. Giữ tên gốc khi cần. Chưa dịch thì phân biệt lời chú nghĩa với nhan đề xuất bản. | [ĐÃ XÁC MINH: Chủ biên C4, v1.3] |
| Trích dưới 40 chữ | Nêu tác giả, ấn bản, năm và trang khi có trong lời dẫn. Trích `_Nội dung đã chuẩn hóa hình thức._` Không tự đặt tên nguồn, niên đại hoặc trang. | [ĐÃ XÁC MINH: Chủ biên C4, v1.3] |
| Trích từ 40 chữ | Dùng `>` cho khối trích dẫn đã chuẩn hóa hình thức. Cách một dòng ghi tác giả, năm, trang bằng câu không ngoặc. Nếu đổi ngôn từ, chuyển sang lời diễn giải có dẫn nguồn và bỏ dấu hiệu trích dẫn. | [ĐÃ XÁC MINH: Chủ biên C4, v1.3] |
| Thứ tự nguồn | Nghiên cứu khoa học và báo cáo chuyên môn → sách học thuật → báo chí uy tín → bài phổ thông. Chỉ dùng nguồn thấp để minh họa tính phổ quát. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:61] |
| Bằng chứng | Tra cứu công khai để kiểm chứng khi viết, ưu tiên nguồn gốc. Sửa theo chứng cứ, thu hẹp phần chứng minh được hoặc bỏ mệnh đề thiếu căn cứ. Không chỉ bỏ số mà giữ kết luận vô căn cứ. Ghi vị trí, nguồn, giới hạn và lý do trong JSON. Thiếu chứng cứ cốt lõi thì báo chặn ngoài bài. Giữ B3, B4. Không chèn cờ, QA hay nhật ký vào bài. | [ĐÃ XÁC MINH: Chủ biên C5, v1.3] |

Tra cứu khác với xuất liên kết. Cho phép kiểm tra nguồn ngoài bằng truy vấn công khai tối thiểu, không gửi tài liệu riêng. Giữ tên nguồn trong bài, URL ngoài chỉ ở hồ sơ phiên. Bỏ hyperlink ngoài khỏi văn xuôi, không làm mất chữ dẫn nguồn. Chỉ liên kết nội bộ đúng nghĩa, đối chiếu danh mục không gọi HTTP 200. Giữ ảnh nhavan.org và cú pháp kỹ thuật. Không bật dịch vụ tính phí. [ĐÃ XÁC MINH: C7, C8]

## 4. Tìm kiếm và giao bài

| Trường | Quy tắc | Xác nhận |
|---|---|---|
| Vị trí từ khóa | Với bài SEO, dùng cụm chính tự nhiên ở H1, sapo (ưu tiên 150 chữ đầu), ít nhất một H2 và kết luận. Đan xen đồng nghĩa và từ liên quan đúng nghĩa, không nhồi. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:82–83] |
| Mật độ | Không có mức tối thiểu. Đo số lần cụm chính xuất hiện trong thân bài chia tổng số chữ thân bài × 100. Trên 2% thì cảnh báo để đọc lại, không tự loại. Không ép lặp để đạt 1%. | [ĐÃ XÁC MINH: Người dùng _D2: C._] |
| Meta | Title tự nhiên, bắt đầu bằng từ khóa, tối đa 46 ký tự trước hậu tố. Kiểm riêng bản kết xuất tối đa 65 với hậu tố hiện tại. Description 150 – 160 ký tự, có từ khóa, vấn đề và thông điệp. Đếm ký tự NFC gồm khoảng trắng. Không nháy, ngoặc hoặc hai chấm trong giá trị title và description. | [ĐÃ XÁC MINH: Chủ biên C3, v1.3] |
| `chat` | Markdown thuần, Meta ngay dưới tiêu đề, không tạo tệp hoặc khung trình bày riêng. Trả một lần; chỉ ngắt khi vượt giới hạn và báo: Bài viết tiếp theo phần. | [ĐÃ XÁC MINH: skil/seo/references/source-promt-seo.txt:18–22 và người dùng D7] |
| astro | Sửa trực tiếp tệp đã giao sau khi sao lưu bản gốc tại `tracking/yyyymmdd-hhmmss/` theo phiên. Không tạo nháp, không chép Meta vào thân bài, không lặp H1 nếu Hero đã sinh. Mọi trạng thái và dấu QA nằm trong history. | [ĐÃ XÁC MINH: Chủ biên C1, v1.3] |

## 5. Mẫu Astro `van` dùng trực tiếp tại Pha 3

[Chủ biên duyệt ngày 30/12/2026] Khi biên tập từng bài, bắt buộc rà và bổ sung từ khóa phù hợp vào `tags` theo ý định tìm kiếm và nội dung thực tế. Kiểm tra từ khóa chính, chủ đề nhánh, tác phẩm, nhân vật hoặc địa danh nổi bật. Ưu tiên nhãn dùng chung trong kho. Thẻ mới viết thường, không dấu, cách từ bằng một khoảng trắng. Không thêm trường `keywords`, không nhồi biến thể, không suy lượng tìm kiếm từ nhãn.

Giữ nguyên giá trị và thứ tự tương đối của các thẻ cũ. Chèn thẻ mới sau nhóm chủ đề, trước thẻ tác giả cuối danh sách nếu có. Khi so trùng, bỏ dấu tiếng Việt, quy `đ` về `d`, không phân biệt hoa thường và khoảng trắng thừa. Kiểm tra lại YAML, đối chiếu với bản sao, ghi danh sách bổ sung và căn cứ trong hồ sơ phiên. Nếu đã đủ thẻ phù hợp, ghi lý do thay vì tạo thẻ thừa.

[ĐÃ XÁC MINH: ../nhavan.vn/src/content/config.ts:3–18 và ../nhavan.vn/src/content/van/ky-nang-bien-tap.md:1–24] Giữ thứ tự trường của bài thật. Thay tất cả phần trong `{{…}}` trước khi giao. `pubDatetime` là thời điểm ISO có múi giờ, `title` là chuỗi bắt buộc. Với bài mới, thiếu ngày thì hỏi; không lấy ngày chạy làm ngày xuất bản. Giữ giá trị cũ khi refresh trừ trường được yêu cầu sửa. Đặt `tags:` trên dòng riêng. Mỗi thẻ bắt đầu bằng hai khoảng trắng, dấu `-` và một khoảng trắng. Giữ nguyên giá trị và thứ tự thẻ hiện có, không chuyển thành mảng một dòng. Bỏ trường tùy chọn thiếu dữ liệu thay vì điền giả; thiếu description thì báo chưa đạt tiêu chí SEO. Giữ `metadata` gốc nếu có, không tự thêm `dateModified`, `slug`, `mode` hay trường quản lý brief.

```markdown
---
pubDatetime: {{thời điểm xuất bản ISO}}
title: {{tiêu đề}}
description: {{mô tả 150 – 160 ký tự}}
image: {{URL HTTPS nhavan.org đã xác minh}}
tags:
  - {{thẻ thứ nhất}}
  - {{thẻ thứ hai}}
writing: {{giá trị chuyên mục theo kho bài}}
author: {{định danh tác giả đúng bài}}
---

_{{Sapo hoàn chỉnh, có dấu câu bên trong.}}_

{{Đoạn dẫn nêu câu hỏi hoặc ví dụ cụ thể.}}

## {{Tiêu đề kiểu câu}}

{{Nội dung theo thể loại và mode.}}
```

Đây là khung đầu bài. Refresh giữ bố cục hữu ích, giọng và dung lượng. Có thể dùng description làm sapo nếu tự nhiên và không lặp đoạn sau. Kiểm hết biến mẫu, nguồn, diff, tệp kết xuất khi có. Hoàn thành tự kiểm rồi chuyển QA sáu bước theo README. Dùng `session queue`, kiểm độc lập, đối chiếu, phản biện trong cùng phiên QA, chỉ hỏi việc chưa rõ rồi nghiệm thu bản cuối. Ưu tiên `/van`, chỉ lưu trữ bản cũ. Chỉ QA lại bài đã đạt hai vòng khi chủ biên yêu cầu. Chỉ ghi căn cứ và trạng thái ngoài bài.

## Viết mới và lưu chứng cứ

Pha 3B theo `skil/seo/skills/nhavan-new-article/SKILL.md` dành cho đề tài mới đã giao. Pha 3 giữ chế độ biên tập bài có sẵn. Mọi lượt tra Planner phải có CSV và dòng tra ngược theo quy trình lưu từng lượt.

## Bảo toàn nội dung khi biên tập bài có sẵn

Mốc giảm 20% thân bài so với bản sao nguyên byte đầu phiên là ngưỡng phải giải trình, không phải chỉ tiêu. Trên 20% cần ngoại lệ riêng từng bài. Trên 30% vẫn được chấp nhận nếu có căn cứ chính đáng và chỉ rõ giá trị được bảo toàn. Ghi rõ từng đoạn, lý do và căn cứ trong hồ sơ bài. Không dùng ngoại lệ chung cho cả nhóm. Không chia nhỏ phiên để cắt tiếp, không thay toàn bài bằng bản tóm tắt, không thêm chữ để bù số. Đối chiếu cả bản đầu đợt, giữ mạch lập luận, giọng tác giả, dẫn chứng, trích dẫn, nguồn và chi tiết riêng. Đạt số chữ chưa đủ nếu mất ý. Mức 20% là giới hạn, không phải chỉ tiêu. Ưu tiên sửa tại chỗ, không bù đoạn bị xóa bằng ví dụ mới. Khi chủ biên yêu cầu hoàn nguyên thân bài, giữ nguyên byte phần đầu tệp và lấy đúng bản gần nhất trước khi cắt. Lưu riêng đối chiếu, nguồn và đính chính để áp dụng khi biên tập lại.

Dùng `sessions.body_words` đếm đơn vị cách nhau bằng khoảng trắng có chữ hoặc số, bỏ YAML, ảnh, đề mục, URL và danh sách đọc thêm cuối bài. So số nguyên trước khi làm tròn. Trước khi ghi chạy `sessions.check_cut` trên byte gốc và bản dự kiến. `checkpoint` và `finish` kiểm lại. Phiếu `cut_exception` ghi `category` là `lan man`, `lặp lại`, `sai thông tin khoa học` hoặc `khác có căn cứ`, kèm `location` và `reason`. Sai thông tin khoa học cần `source`. Trên 30% hoặc dùng nhóm khác phải có thêm `evidence` nêu căn cứ cụ thể và `preserved` chỉ rõ ý giữ ở vị trí nào. Không có căn cứ thì giữ ít nhất 80%. So bản đầu phiên và bản đầu đợt, dùng `baseline_session` để kiểm mốc gốc. Không coi thiếu nguồn là bằng chứng sai. Khi khôi phục, so với bản trước lần sửa đầu tiên của đợt, giữ các đính chính đã kiểm chứng và mọi thay đổi của chủ biên.

Khi khôi phục, bắt buộc ghi `baseline_session` là mã phiên sửa đầu đợt vào phiếu từng bài. Dùng `sessions.check_baseline` kiểm SHA và mức giữ nội dung so với bản gốc này, đồng thời kiểm riêng mức cắt so với bản sao đầu phiên hiện tại. Lưu kết quả vào `baseline_review` và `body_review`.

## Công thức và tài liệu tham khảo

Ưu tiên ký tự Unicode đúng nghĩa. Khi không có ký tự thay thế tương ứng, viết bằng văn bản thuần, giữ nguyên thứ tự, dấu, chỉ số, đơn vị và phạm vi phép toán. Ngay dòng kế tiếp ghi _Cách đọc: … Cách viết: …_ diễn giải bằng lời và chỉ rõ dạng ký hiệu gốc. Không tự diễn giải khi chưa xác định được ký hiệu. Giữ mã và tên chuẩn trong bản nguồn, URL, DOI và dữ liệu nguyên bản. Áp dụng cả khi tự kiểm và QA.

Dùng APA 7 cho danh mục Tài liệu tham khảo. Xếp theo tác giả, cùng tác giả theo năm, cùng năm phân biệt a, b; không đánh số. Tác giả. (Năm). _Tên sách hoặc báo cáo_ (Ấn bản hoặc mã báo cáo). Nhà xuất bản. Với bài báo ghi nhan đề, _Tên tạp chí, tập_(số), trang và DOI dạng https://doi.org/… nếu xác minh được. Không lặp nhà xuất bản trùng tác giả. Dùng `n.d.` / `n.d.-a` / `n.d.-b` khi không rõ năm; không suy năm từ số hiệu. Nêu đủ tác giả theo APA, kể cả tổ chức đồng tác giả trong danh sách dài, không tự điền dữ kiện thiếu. Bảo toàn nhan đề nguyên gốc, chữ hoa, dấu ngoặc, dấu lược và dấu câu APA trong mục thư mục. Với nguồn trực tuyến lưu URL xác minh trong hồ sơ, không chèn liên kết ngoài vào văn xuôi. Danh sách đọc thêm nội bộ không phải thư mục.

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

## Bảo toàn ý và tự kiểm trước khi giao QA

– Trước khi sửa, ghi luận điểm, bằng chứng, lời kể và giới hạn cần giữ. Sau khi sửa, chỉ rõ ý được giữ ở đâu, gộp với đoạn nào hoặc bỏ vì sao. Dòng tìm bằng từ khóa chỉ để định vị. Không dùng độ khớp hoặc số chữ làm căn cứ duy nhất. Không tự tạo trải nghiệm, lời trích, năm hoặc nguồn. Tư liệu cá nhân và điền dã kiểm nhất quán nội bộ, không đòi minh chứng công khai. Đối chiếu thông tin công khai riêng.

– Kiểm số trong ngoặc vuông với liên kết, định nghĩa chú thích và ngữ cảnh. Giữ dãy dữ liệu, chỉ số, mã và cú pháp. Chỉ gỡ số thực sự không có đích sau khi đọc, lưu dòng gốc và ghi dữ kiện cần truy nguồn. Không tự tạo nguồn. W chỉ lưu nội bộ trừ khi chủ biên yêu cầu.

– Đọc lại đoạn trước, sau, lời dẫn và kết luận liên quan. Đối chiếu phủ định, từ tuyệt đối, thiên kiến và cách giải thích khác có căn cứ. Phân biệt quan sát, giả thuyết, quan hệ nhân quả và khuyến nghị. Kiểm phép tính, tổng, đơn vị, mẫu số, năm, phạm vi và độ bất định. Tra tên khác, tên dịch, lần nhắc đầu và loại niên đại.

– Đọc thành câu để phát hiện thừa từ, thiếu từ, lối dịch cứng và ví dụ lặp. Dẫn nhập phải có giá trị riêng, không dời đề mục hoặc viết đệm cho đủ chữ. Sửa trực tiếp lỗi có căn cứ, ghi mốc, dòng trước và sau, nguồn, điều chấp nhận, mâu thuẫn và việc còn mở.

– Khi nâng phiên bản, lập bảng quy định thay đổi, nhóm có thể chịu ảnh hưởng, căn cứ nhận diện, phần đã kiểm và việc chuyển QA. Phiên ghi cuối không phản ánh toàn bộ lịch sử. Không tự biên tập lại chỉ vì phiên cũ. Tự kiểm phần sửa và mạch liên quan, không tổ chức thêm vòng tổng kiểm trước QA. QA đọc độc lập, chỉ mở hồ sơ sau khi khóa vòng đầu và vào vòng phản biện.