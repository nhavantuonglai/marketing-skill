---
mode: refresh-existing
brand_facts_to_verify: []
paragraph_policy: mobile
editorial_version: "1.3.15"
output_format: astro
---
# Brief cho một URL

Chọn đúng một `mode: pillar-academic|refresh-existing`. Các giá trị mẫu không thể hiện phê duyệt. Điền `brand_facts_to_verify` bằng danh sách trường chưa có bằng chứng; chỉ để rỗng sau khi kiểm.

| Hạng mục | Dữ liệu cần bàn giao |
|---|---|
| Đích | URL, slug bất biến nếu đã index, tệp đầu vào, mã phiên và tệp gốc |
| Người đọc | Ai, câu hỏi chính, việc cần làm sau khi đọc, thể loại và ngôi kể |
| Căn cứ | Tên CSV/snapshot, ngày thu, kỳ so sánh, thị trường, thiết bị, hạn và giới hạn mẫu |
| Cơ hội | Click, impression, CTR, vị trí, volume tách nguồn; URL cạnh tranh, lý do chọn |
| Từ khóa | Cụm chính, biến thể duyệt riêng, H1/sapo/H2/kết dự kiến |
| Bố cục | H2 mở → H2 nội dung với H3, dẫn chứng, giới hạn → kết; với refresh ghi đoạn giữ/sửa và lý do |
| Quy tắc v1.3.15 | Pillar không giới hạn trần; refresh theo bài gốc. Tách đoạn theo ý, viết tắt thông dụng, mật độ trên 2% chỉ cảnh báo. Ghi ngoại lệ nếu có. |
| Dữ liệu giao Astro | pubDatetime gốc hoặc ngày đã chốt, title, description, image đã kiểm, tags dạng danh sách YAML nhiều dòng, giữ giá trị và thứ tự tương đối của thẻ cũ, bổ sung thẻ từ khóa phù hợp từng bài theo mục 5, kiểm tra trùng và ghi thẻ mới trong hồ sơ phiên, writing, author đúng bài, metadata gốc nếu có. Không đưa các trường quản lý brief vào bài. |
| Meta | Đặt title trước description, ghi độ dài trước và sau hậu tố, title tối đa 46, description 150 – 160 |
| Liên kết, ảnh | URL nguồn/đích, anchor theo ý nghĩa, ảnh nhavan.org đã kiểm, alt và quyền sử dụng |
| Thành công | Chỉ số gốc, ngưỡng đã thống nhất, kỳ đo lại, điều kiện dừng |

## Bằng chứng cho JSON phiên, chỉ mở sau vòng QA đầu

Mỗi hàng một mệnh đề; không dùng dấu gạch trống để ngụ ý đã duyệt.

| Mục/dòng | Mệnh đề, trường brand hoặc câu trích | Nguồn, trang, ngày, đoạn đối chiếu | Nhãn xác minh | Người cần trả lời |
|---|---|---|---|---|
| Hồ sơ | Tác giả thực của bài | Cung cấp hồ sơ đối chiếu | [CẦN XÁC MINH] | Chủ biên |

## Bảo toàn nội dung khi biên tập bài có sẵn

Mỗi lần biên tập chỉ được giảm tối đa 20% thân bài so với bản sao nguyên byte đầu phiên. Chỉ khi nội dung gốc lan man, lặp lại hoặc sai thông tin khoa học mới được giảm trên 20% đến tối đa 30%. Ghi rõ từng đoạn, lý do và căn cứ trong hồ sơ bài. Không dùng ngoại lệ chung cho cả nhóm. Không chia nhỏ phiên để cắt tiếp, không thay toàn bài bằng bản tóm tắt, không thêm chữ để bù số. Đối chiếu cả bản đầu đợt, giữ mạch lập luận, giọng tác giả, dẫn chứng, trích dẫn, nguồn và chi tiết riêng. Đạt số chữ chưa đủ nếu mất ý. Mức 20% là giới hạn, không phải chỉ tiêu. Ưu tiên sửa tại chỗ, không bù đoạn bị xóa bằng ví dụ mới. Khi chủ biên yêu cầu hoàn nguyên thân bài, giữ nguyên byte phần đầu tệp và lấy đúng bản gần nhất trước khi cắt. Lưu riêng đối chiếu, nguồn và đính chính để áp dụng khi biên tập lại.

Trước khi ghi, chạy `sessions.check_cut` theo quy chuẩn hiện hành. Phiếu từng bài ghi số chữ gốc, số chữ sau sửa, phần giữ lại và `cut_exception` nếu có.