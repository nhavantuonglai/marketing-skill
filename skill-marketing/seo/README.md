# Một chu kỳ 5 giờ

Từ gốc workspace, dùng `python` hoặc `python3` (3.9+). Chỉ cần thư viện chuẩn. Tạo lại `.seo-cache/gsc/`, `.seo-cache/snapshots/`, `.seo-cache/briefs/` nếu thiếu. Tự thêm mẫu `skill-marketing/seo/config/gitignore-seo.txt` vào quy tắc bỏ qua Git trước khi lưu dữ liệu thật. Xuất CSV GSC và Keyword Planner vào gsc, phân biệt tên và kỳ. Mẫu cấu hình chỉ để xem, mặc định tắt.

| Phút | Phiên và sản phẩm |
|---|---|
| 0–20 | 0 nếu có thay đổi: đối chiếu, hỏi duyệt; nếu không, chuẩn bị CSV |
| 20–35 | 1: xét cache, chỉ bật khi cần, đóng MCP sau snapshot |
| 35–90 | 2: chốt cụm, ý định, brief |
| 90–210 | 3: viết hoặc sửa bản nháp, lô 3–5, tách bài dài |
| 210–255 | 4: phiên mới, báo lỗi có vị trí |
| 255–285 | 5: kiểm diff, schema, chuẩn bị PR |
| 285–300 | 6: lập baseline hoặc so kỳ đã đủ dữ liệu, kiểm log sau triển khai |

Mỗi dòng sau là một prompt độc lập. Đính kèm đầu vào được nhắc tới. Chưa đủ dữ liệu thì dừng ở câu hỏi. Thời gian chờ phê duyệt, triển khai và tích lũy chỉ số nằm ngoài chu kỳ.

```text
Đọc skill-marketing/seo/SKILL.md, Pha 0, Semrush MCP TẮT. Đối chiếu prompt và hỏi tôi các điểm cần chốt.
Đọc skill-marketing/seo/SKILL.md, Pha 1, Semrush MCP chỉ BẬT sau duyệt. Kiểm cache cho “kỹ năng viết”, VN, 50 dòng, báo chi phí trước.
Đọc skill-marketing/seo/SKILL.md, Pha 2, Semrush MCP TẮT. Từ CSV và snapshot còn hạn, lập 3 brief ưu tiên.
Đọc skill-marketing/seo/SKILL.md, Pha 3, Semrush MCP TẮT. Theo brief và bài gửi kèm, tạo bản nháp refresh-existing.
Đọc skill-marketing/seo/SKILL.md, Pha 4 phiên mới, Semrush MCP TẮT. Kiểm các bản nháp cùng phiếu nguồn, báo lỗi theo dòng.
Đọc skill-marketing/seo/SKILL.md, Pha 5, Semrush MCP TẮT. Đối chiếu diff và HTML gửi kèm, lập checklist PR.
Đọc skill-marketing/seo/SKILL.md, Pha 6, Semrush MCP TẮT. So hai kỳ gửi kèm, kiểm log IndexNow và ghi baseline.
```

Kiểm tra nhanh: `python skill-marketing/seo/scripts/cache_status.py`. Kiểm bài: `python skill-marketing/seo/scripts/validate_nhavan_md.py --mode refresh-existing --keyword "kỹ năng viết" "đường-dẫn-bài.md"`. Mã 0 không thay thế duyệt thủ công. Mẫu bài thật có tags nhiều dòng; quy định một dòng là yêu cầu mới cho bản biên tập.
