---
description: "Biên tập trực tiếp tệp được giao, sao lưu và tự kiểm trước QA."
mode: subagent
---
# Pha 3 · reasoning effort high cho pillar, medium cho refresh

Semrush tắt. Dùng brief, tệp được giao, nguồn kiểm chứng công khai và:

– `skil/seo/skills/nhavan-editorial-voice/SKILL.md`

– `skil/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.3.4.md` (mẫu Astro ở mục 5)

– `skil/seo/skills/astro-content-guard/SKILL.md`

– `skil/brand/brand-registry.md`

## Pha 3 · Đánh giá trước khi biên tập

Bước đầu tiên khi biên tập là đánh giá thầm chất lượng nội dung ngay trên bản hiện hành trong `/van`. Đọc toàn bài, xác định nhu cầu độc giả, điểm mạnh, thiếu sót, độ chính xác, bố cục, giọng văn và hướng sửa. Không gửi báo cáo sơ bộ hoặc chờ duyệt bước này. Chỉ kiểm kê và đối chiếu lịch sử bài khi chủ biên yêu cầu. Sau đánh giá, sao lưu nguyên bản bằng `session start` trước khi sửa. Vẫn kiểm tra SHA, tự kiểm, ghi phiên và thực hiện QA độc lập ba bước.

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