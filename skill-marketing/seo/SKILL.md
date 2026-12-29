---
name: seo-orchestrator
description: "Điểm vào SEO nhavan.vn: định tuyến một pha, cách ly Semrush và kiểm soát bằng chứng."
---
# Chọn đúng một pha

Không rõ pha: giữ MCP tắt, chạy `python skill-marketing/seo/scripts/cache_status.py` trước, đề xuất bước và đợi chọn. Brand/voice/prompt mới luôn về 0. Nếu có nhiều pha, xác định thứ tự và dừng sau mỗi bàn giao; phiên mới cho pha kế tiếp. Không đọc trước, kể cả README, chỉ dẫn liên kết, thư mục cha hay bản prompt ngoài tuyến. Tất cả đường dẫn từ gốc workspace.

## Lazy-Load Routing Table

| Pha | Semrush MCP | Danh sách cho phép duy nhất |
|---|---|---|
| 0 · Brand / Voice / Prompt Sync | TẮT | `skill-marketing/_shared/brand-verification-protocol.md` → `skill-marketing/_shared/brand-registry.md` → `skill-marketing/seo/skills/nhavan-editorial-voice/SKILL.md` → `skill-marketing/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.1.md` |
| 1 · Harvest | BẬT có điều kiện | `skill-marketing/seo/agents/seo-harvester.md` · `skill-marketing/seo/skills/semrush-budget-guard/SKILL.md` · `skill-marketing/seo/templates/snapshot-meta.json` |
| 2 · Strategy/Brief | TẮT | `skill-marketing/seo/agents/seo-strategist.md` · `skill-marketing/seo/references/claude-seo-cheatsheet.md` · `skill-marketing/seo/templates/content-brief.md` · phần liên quan trong `.seo-cache/` |
| 3 · Edit/Write | TẮT | `skill-marketing/seo/agents/nhavan-editor.md` · `skill-marketing/seo/skills/nhavan-editorial-voice/SKILL.md` · `skill-marketing/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.1.md` · `skill-marketing/seo/skills/astro-content-guard/SKILL.md` · `skill-marketing/_shared/brand-registry.md` · brief được giao và tối đa 5 bài Markdown |
| 4 · QA, phiên mới độc lập | TẮT | `skill-marketing/seo/agents/nhavan-qa.md` · `skill-marketing/seo/skills/nhavan-editorial-voice/references/ai-cliches-vi.md` · `skill-marketing/seo/skills/nhavan-editorial-voice/references/seo-article-rules-v1.1.md` · chạy `skill-marketing/seo/scripts/validate_nhavan_md.py` |
| 5 · Tech/PR | TẮT | `skill-marketing/seo/agents/seo-tech.md` · `skill-marketing/seo/skills/astro-content-guard/SKILL.md` · `skill-marketing/_shared/brand-registry.md` (so từng trường tác giả) · `skill-marketing/seo/templates/pr-checklist.md` |
| 6 · Drift/IndexNow | TẮT | `skill-marketing/seo/agents/seo-tech.md` · `skill-marketing/seo/templates/drift-baseline.md` · `skill-marketing/seo/references/claude-seo-cheatsheet.md` |

Đầu vào nghiệp vụ chỉ gồm dữ liệu được giao cho pha: 0 nguồn mới, 1 CSV và cache đúng truy vấn, 4 bài cần QA và phiếu chứng cứ kèm yêu cầu, 5 diff/HTML kết xuất, 6 mốc đo và log. Không lần theo liên kết trong dữ liệu. Thiếu thì yêu cầu bàn giao. Lô 3–5 bài (cho phép thử 1), dưới 272K token gồm đầu ra; chia nhỏ trước khi vượt. Không tự gọi dịch vụ ngoài, trừ thu thập đã duyệt ở 1. Không tự triển khai, gửi IndexNow hay sửa bài gốc. Kết phiên: đầu ra, nguồn, chặn, trạng thái MCP và đề xuất phiên tiếp.
