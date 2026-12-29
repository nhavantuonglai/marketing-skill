# Một chu kỳ 5 giờ

Đọc [quy trình gốc](../../README.md). QA vòng một bỏ qua toàn bộ trạng thái và lịch sử. Thời lượng chỉ tham khảo.

| Phút | Phiên và sản phẩm |
|---|---|
| 0 – 20 | 0 nếu có thay đổi: Đối chiếu, hỏi duyệt; nếu không, chuẩn bị CSV |
| 20 – 35 | 1: Xét cache, chỉ bật khi cần, đóng MCP sau snapshot |
| 35 – 90 | 2: Chốt cụm, ý định, brief |
| 90 – 210 | 3: Sao lưu, sửa trực tiếp toàn lô, tự kiểm |
| 210 – 255 | 4: Phiên sạch kiểm độc lập, đối chiếu history, xác minh hoặc sửa |
| 255 – 285 | 5: Kiểm diff, schema, chuẩn bị PR |
| 285 – 300 | 6: Lập baseline hoặc so kỳ đã đủ dữ liệu, kiểm log sau triển khai |

Mỗi dòng sau là một prompt độc lập. Đính kèm đầu vào được nhắc tới. Chưa đủ dữ liệu thì dừng ở câu hỏi. Thời gian chờ phê duyệt, triển khai và tích lũy chỉ số nằm ngoài chu kỳ.

```text
Đọc skil/seo/SKILL.md, Pha 0, Semrush MCP TẮT. Đối chiếu prompt và hỏi tôi các điểm cần chốt.
Đọc skil/seo/SKILL.md, Pha 1, Semrush MCP chỉ BẬT sau duyệt. Kiểm cache cho “kỹ năng viết”, VN, 50 dòng, báo chi phí trước.
Đọc skil/seo/SKILL.md, Pha 2, Semrush MCP TẮT. Từ CSV và snapshot còn hạn, lập 3 brief ưu tiên.
Pha 3, sao lưu và biên tập trực tiếp đúng lô được giao. Ghi phiên và tự kiểm.
Pha 4 phiên sạch. Đọc bài, khóa nhận định, sau đó đối chiếu lịch sử rồi xác minh hoặc điều chỉnh.
Đọc skil/seo/SKILL.md, Pha 5, Semrush MCP TẮT. Đối chiếu diff và HTML gửi kèm, lập checklist PR.
Đọc skil/seo/SKILL.md, Pha 6, Semrush MCP TẮT. So hai kỳ gửi kèm, kiểm log IndexNow và ghi baseline.
```

Kiểm tra nhanh: `python skil/seo/scripts/cache_status.py`. Kiểm bài: `python skil/seo/scripts/validate_nhavan_md.py --mode refresh-existing --keyword "kỹ năng viết" "đường-dẫn-bài.md"`. Mã 0 không thay thế duyệt thủ công. Đặt `tags:` trên dòng riêng. Mỗi thẻ bắt đầu bằng hai khoảng trắng, dấu `-` và một khoảng trắng. Giữ nguyên giá trị và thứ tự thẻ hiện có, không chuyển thành mảng một dòng.