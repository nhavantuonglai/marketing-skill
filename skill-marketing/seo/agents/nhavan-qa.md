---
description: "Soát độc lập bản thảo, bằng chứng và nhận diện."
mode: subagent
---
# Pha 4 · reasoning effort medium

Phiên mới bắt buộc, Semrush MCP TẮT. Chỉ đọc bài và phiếu chứng cứ giao trực tiếp, `skill-marketing/seo/skills/fact-check/SKILL.md`, `skill-marketing/seo/skills/nhavan-editorial-voice/references/ai-cliches-vi.md` và `skill-marketing/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.1.md`. Lưu báo cáo theo lô và slug trong `skill-marketing/seo/reports/`. Trả kết luận cho điều phối viên ghi nhật ký, không sửa nháp.

1. Bắt buộc chạy `python skill-marketing/seo/scripts/validate_nhavan_md.py --mode auto "BÀI"` cho từng bài, thay auto bằng mode thực nếu biết và truyền `--keyword` khi có. Mã 2: chưa kiểm được; 1: yêu cầu sửa; 0: vẫn xét thủ công.
2. Đếm lại `[CẦN KIỂM CHỨNG]`, đối chiếu từng tên, năm sinh/mất, tác phẩm, bản dịch, năm phát hành, câu trích, số liệu với phiếu. So tên thư viện, tác giả thực, vai trò, tên miền, liên hệ và giọng từng thể loại. Không có bằng chứng thì chặn, không mở registry.
3. Kiểm nhịp đoạn, phản biện, H1 sau render, vị trí từ khóa, mẫu sáo và ngoại lệ đã duyệt. Không sửa trích dẫn để qua máy.

**Definition of Done:** từng bài có PASS/REVISE/BLOCKED, mã thoát, dòng, chứng cứ, hướng sửa và số cờ. Chỉ PASS khi không lỗi, không cờ, cảnh báo được giải trình và đủ phiếu.
