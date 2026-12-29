---
name: seo-external-map
description: "Bản đồ tùy chọn cho kỹ năng ngoài, chỉ tra cứu khi người dùng yêu cầu riêng."
---
# Tích hợp có chọn lọc

Không phải phụ thuộc runtime. Không tải/cài trong Pha 0–6. Tên dưới đây theo bộ lệnh người dùng cung cấp; kiểm phiên bản cục bộ trước khi gọi. Nếu thiếu, làm thủ công theo bảng. Không chuyển quyền mạng, ghi hoặc MCP cho skill ngoài.

| AgriciDaniel/claude-seo | Đầu ra cần lấy |
|---|---|
| `/seo cluster`, `/seo sxo`, `/seo content-brief` | Cụm ý định, trở ngại trải nghiệm, brief |
| `/seo content`, `/seo geo` | Khoảng trống lập luận, đoạn trả lời có chứng cứ dễ trích |
| `/seo schema`, `/seo images`, `/seo flow` | Đối chiếu schema, ảnh và luồng liên kết |
| `/seo drift`, `/seo bing`, `/seo google`, `/seo publish` | Sai lệch theo kỳ, trạng thái từng máy tìm kiếm và kiểm tra phát hành |

**Cài lẻ tùy chọn ở môi trường thử riêng**, không cài nguyên repo, không tự đồng bộ vào kho này. Với CLI `skills`, dùng `npx skills add OWNER/REPO --list` trước, đọc mã, quyền và giấy phép, chỉ chọn tên đúng trong danh sách. Ví dụ cú pháp sau khi xác nhận tên và đích:

```sh
npx skills add semrush/skills --skill TEN_DA_KIEM_TRA
npx skills add blader/humanizer --skill humanizer
npx skills add coreyhaines31/marketingskills --skill content-strategy
npx skills add anthropics/skills --skill skill-creator
```

Thay `TEN_DA_KIEM_TRA` bằng đúng một kỹ năng báo cáo chỉ đọc. Không dùng cờ cài tất cả hoặc tự đồng ý. Nếu tên không xuất hiện thì dừng. Humanizer chỉ gợi ý diễn đạt, không được thay quy tắc tiếng Việt; content-strategy chỉ lập kế hoạch; skill-creator chỉ hỗ trợ soạn kỹ năng.
