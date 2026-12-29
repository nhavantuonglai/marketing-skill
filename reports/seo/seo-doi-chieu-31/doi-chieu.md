# Đối chiếu nhavan-seo với marketing-skill sau đợt 31

Ngày 29 tháng 12 năm 2026. Tuyến H, Pha 0. Mốc đầu vào main `1eda2147bbcf`, sự kiện `9c7945aab3c5`. Chưa xác nhận đồng bộ từ xa. Báo cáo chờ duyệt, không thay quy tắc vận hành.

## Căn cứ

– [ĐÃ XÁC MINH: Yêu cầu tiếp nhận bộ mới và quyết định E1 trong skil/brand/brand-registry.md:9] Dùng marketing-skill làm chuẩn biên tập nhavan.vn. Đọc theo từng pha, không tự nhập phần phụ thuộc của bộ cũ. Không thay đổi nhận diện, quyền công bố hay thông tin tác giả.

– C là nhavan-seo/SKILL.md bên ngoài, SHA-256 `492d06a5e53de60ea3d86197f7200cc1b25a6e78620f4a1f95f4b82499ecc1d5`. Đã dùng marketing.py compare với hai điểm vào dưới đây. Đối chiếu chức năng, không thay nguyên tệp.

– Đ là [điều phối](../../../skil/seo/SKILL.md), `24b342bfdb04fcb761c5962bacc8e7ef492750ad2ff14c6bfdc9299c909cd50c`. G là [giọng văn](../../../skil/seo/skills/nhavan-editorial-voice/SKILL.md), `7666cc4a8676d45c06a73a733e39a47697e46dc951a65a8ce59fda3e66e91cf4`.

– V là [v1.1](../../../skil/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.1.md), `fc2634d565c3f57bfc186587bdf92e67e7dc792408d643192a8398bb6ba1ce8f`. R là [readme gốc](../../../README.md). H là yêu cầu hoặc kết quả trong hội thoại đợt 31, không tự trở thành luật. Vị trí prompt gốc theo dẫn chiếu của V, không mở bản lưu trữ để viết.

## Quyết định theo chuẩn hiện hành

| Mã | Cũ → mới | Phân loại và tác động | Cách kiểm |
|---|---|---|---|
| M1 | C:21,30,38 → V:12–16,25–26 | Trùng. Giữ thể loại, mạch lập luận, phản biện và dung lượng thích hợp. Đoạn trên 500 ký tự và mức giữ 90 phần trăm chỉ là số liệu lịch sử. | Đọc cả đoạn trước và sau, giữ chứng cứ cạnh lời giải thích. |
| M2 | C:39 → V:32–34,38–39 | Trùng một phần. Dùng gạch dưới thay ngoặc kép, dấu câu thuộc câu nhấn ở trong. Giữ cú pháp kỹ thuật. | Kiểm câu trọn vẹn, khối trích dài và YAML riêng. |
| M3 | C:34,41–42 → V:13,51,55 và Đ:19–23 | Trùng về bảo toàn bài, không tự xuất bản, tách đo sau đăng. Bổ sung quy trình giao nháp và kiểm riêng. | Kiểm slug, ngày, tác giả, metadata và H1 sau render khi có đầu vào. |
| X1 | H sửa trực tiếp 118 bài qua nhiều cụm → R:87–89, Đ:18–23 | Xung đột quy trình. Giao nháp riêng, có phiên bản, 3–5 bài, được thử 1. QA phiên sạch. Không chuyển trạng thái đợt 31 thành QA đạt. | Đối chiếu đúng bản trước khi giao; không ghi đè cùng slug. |
| X2 | C:39, H cấm ngoặc → V:22,36–39,41,55–65 | Xung đột với quy định chú giải, tên, năm, nguồn. Giữ ngoặc theo chức năng, ngoại lệ riêng tư B4 và dấu nháy cú pháp YAML. | Thử trích 39 và 40 chữ; thiếu trang thì ghi phiếu, không đoán. |
| X3 | C:39 → V:49 | Trần 46 và mô tả tối đa 160 chưa đủ để kết luận đạt. V yêu cầu title dưới 65, bắt đầu bằng từ khóa, kiểm thêm bản render; description 150–160 có thông điệp. | Kiểm riêng giá trị, hậu tố và ý nghĩa. Không tự cắt theo số ký tự. |
| X4 | C:8,24,31–33,38 → Đ:7,15–23 | Loại bỏ việc nạp thêm bộ cũ hoặc tự tra web trong lúc viết. Dữ liệu thiếu chuyển về đúng pha, không mở dịch vụ ngoài ở Pha 0, 3, 4. | Xác nhận phiếu nguồn và phạm vi đã giao, MCP tắt ngoài Pha 1. |
| X5 | C:20–21,38 và H → G:18, V:40–41 | Bổ sung cờ tại mệnh đề thiếu nguồn, phiếu ngoài bài và chặn xuất bản. Không thay lời kể chưa xác minh bằng sự kiện giả. | Kiểm từng số liệu, trích dẫn, tên gốc, niên đại và từng nguồn. |
| X6 | H giảm liên kết theo danh sách slug → C:40, V:13, Đ:18 | Cách xử lý cũ lệch cả C:40. Không dùng số liên kết giảm làm thước đo chất lượng hoặc tái chạy kịch bản. | Đọc ngữ cảnh và đích từng liên kết trước khi đề nghị gỡ. |
| X7 | C:38, H → V:10–13,16,47–48 | Bổ sung vị trí từ khóa cho bài SEO, không có mật độ tối thiểu, trên 2 phần trăm chỉ cảnh báo. Không áp khung chuyên khảo cho tản văn hay bài làm mới. | Xác định chế độ trước khi đánh giá tiêu đề và các mục. |

## Phần có thể nhập sau khi duyệt

[SUY LUẬN – CẦN DUYỆT: C và H so với tài liệu Pha 0] Đây là câu chữ đề nghị, không phải xác nhận các pha chưa mở đang thiếu chức năng. So lại mã băm và kiểm trùng tại pha đích trước khi ghi. Duyệt từng mã cho các lô sau, không hồi tố.

| Mã | Nguồn → nơi đề nghị | Câu đề nghị và lợi ích | Rủi ro và phép thử |
|---|---|---|---|
| B1 | C:30,34 và H → bàn giao Pha 2 | Lọc chính xác từng giá trị trong mảng tags sau chuẩn hóa Unicode, hoa thường, dấu và khoảng trắng. Giữ nhãn gốc và mọi nhóm khớp, chỉ giao một lần theo slug. | Không gộp slug gần giống. Nếu nhiều nhãn trùng sau chuẩn hóa, trình lại. Thử bài hai tag và bài chỉ khớp writing. |
| B2 | C:40 và H → Pha 3 | Dùng danh mục cục bộ cho liên kết nội bộ, không gọi HTTP 200. Ghi lý do từng thay đổi. Với liên kết ngoài trong văn xuôi, giữ tên nguồn và dẫn chiếu, chuyển URL sang phiếu. | Không đụng ảnh, mã, nguyên văn, nguồn bắt buộc. Có tệp không chứng minh URL công khai hoạt động. Thử ảnh nhavan.org và một tài liệu có URL. |
| B3 | C:41 và H → bàn giao Pha 3 và 5 | Ghi SHA-256 bài đầu vào, nháp và bản đích trước khi áp dụng. Lệch bản thì dừng, đối chiếu diff. Khi được giao sửa gốc, sao lưu ngoài website, kiểm YAML, UTF-8, BOM, xuống dòng, ảnh và Markdown kết xuất. | Không đưa bản sao riêng vào Git. Thử thay tag sau khi viết nháp, không để mất tag; tệp Markdown mới theo R:53. |
| B4 | C:32–33,42 → Pha 1, 2 và 6 | Khi được phép thu Google, dùng Edge ngoài với phiên đăng nhập. Tách URL chính xác, bộ lọc chứa slug và đường dẫn cũ. So hai kỳ 28 ngày đủ dữ liệu cùng bộ lọc; ít mẫu thì mở rộng hoặc hoãn kết luận. Ghi thị trường và kỳ Planner. | Không lưu phiên, không xem cạnh tranh quảng cáo là độ khó SEO. Thử 4 và 12 hiển thị trước đăng, không kết luận tác động của sửa bài. |
| B5 | C:39 → V:49, đề nghị làm rõ qua Pha 0 | Ghi riêng độ dài title gốc và title kết xuất cùng hậu tố thực tế. Nếu muốn áp dưới 65 cho cả bản kết xuất, báo vượt để biên tập viên xem xét. | Thay đổi tiêu chí cần duyệt rõ. Hậu tố 19 ký tự khiến 46 thành 65; 45 thành 64. Không cố định 45 cho mọi mẫu. |

## Kiểm tra và bàn giao

– [ĐÃ XÁC MINH: Đối chiếu trên dữ liệu hội thoại và phép đếm ký tự] Trường hợp thường: Mô tả 155 ký tự đạt phần độ dài của cả hai. Biên: 149 đạt trần cũ nhưng thiếu 1 theo V. Hậu tố ` | Nhà văn Việt Nam` dài 19. Trường hợp hai nhóm đợt 31 có 10 và 11 lượt, trùng ky-uc-lang-quen, còn 20 slug. Đây là phép đối chiếu quy tắc, chưa chạy lại pipeline hay kiểm HTML.

– [CẦN XÁC MINH] am-thanh-bien-mat xuất hiện trong cả đợt 31 và seo-batch-001. Chưa so phiên bản, không đồng nhất nháp với tệp hiện hành. Lô 5 nháp có 65 cờ theo trạng thái tiếp nhận, chưa QA. Phiên QA mới nhận đúng nháp và phiếu, không nhận đánh giá của phiên viết.

– [ĐÃ XÁC MINH: marketing.py changes trước báo cáo và đối chiếu SHA-256] Ba tệp .editorconfig, .gitattributes, .gitignore khớp nhật ký nếu chuyển CRLF sang LF. source-promt-seo.txt khớp mã registry dòng 64 nếu chuyển LF sang CRLF. Không sửa nguồn bất biến hoặc ghi nhận sai lệch này thành chuẩn mới. Kiểm tra riêng việc đóng gói và checkout trước khi đồng bộ.