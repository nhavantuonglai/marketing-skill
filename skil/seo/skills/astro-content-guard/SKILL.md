---
name: astro-content-guard
description: "Ánh xạ bài nhavan.vn vào collection van và kiểm tra kết xuất Astro."
---
# Hợp đồng Astro đã khảo sát

Tệp content Markdown và MDX khi tạo hoặc sửa phải kết thúc ngay tại ký tự cuối bài, không có khoảng trắng, tab, CR hay LF cuối tệp, kể cả một lần xuống dòng. Không sửa bản sao trong tracking, không đổi xuống dòng bên trong. Ghi bằng byte UTF-8 đã bỏ đuôi `data.rstrip(b" \t\r\n")`. Với phiên đang mở, chạy `python marketing.py session trim-eof MÃ --van VAN BÀI.md` cho đúng bài đã biên tập trước validator và trước khi tính SHA-256. Kiểm tra lại sau mọi công cụ ghi tệp. Validator, checkpoint và finish phải từ chối bản còn ký tự thừa.

Nguồn ghi dưới đây là xuất xứ, không phải lệnh mở thêm repo. Dùng bản đồ này ở Pha 3; Pha 5 so với diff và HTML được giao. Khi có thay đổi schema, yêu cầu khảo sát lại.

| Phạm vi | Ánh xạ | Bằng chứng |
|---|---|---|
| Bài | Collection `van` trong `../nhavan.vn/src/content/van/`: Bắt buộc `pubDatetime` ép kiểu Date và `title` chuỗi; tùy chọn `description`, `image`, `author`, `writing` đều chuỗi, `tags` mảng chuỗi; `metadata` tùy chọn gồm `noindex`, `nofollow` boolean và `canonical` chuỗi, từng khóa tùy chọn | [ĐÃ XÁC MINH: ../nhavan.vn/src/content/config.ts:3–18] |
| Hồ sơ | Collection `author` cần `title`, `description` chuỗi, `image` chuỗi tùy chọn. Không dùng schema này để kiểm bài `van`. | [ĐÃ XÁC MINH: ../nhavan.vn/src/content/config.ts:20–32] |
| Metadata | Dùng `title` và `description`, không tự thêm `metaTitle` hoặc `metaDescription`. `blog.ts` không chuyển `metadata` trong object chuẩn hóa; kiểm trực tiếp canonical và robots sau render. Kiểm hậu tố `%s \| Nhà văn Việt Nam` trong thẻ title cuối. | [ĐÃ XÁC MINH: ../nhavan.vn/src/utils/blog.ts:52–81 và ../nhavan.vn/src/config.yaml:13–17] |
| H1 | Hero nhận `post.title`; kiểm DOM đúng một H1 trước khi thêm heading, thường bắt đầu thân bài bằng H2 | [ĐÃ XÁC MINH: ../nhavan.vn/src/components/article/single.astro:45] |
| URL | Không đổi tên tệp, slug hay URL đã index. Đích `https://nhavan.vn/bai-viet/{slug}` không slash cuối. Ảnh mới dùng `https://nhavan.org` và đường dẫn có thật; gặp ảnh cũ host khác thì báo, không tự thay host. | [ĐÃ XÁC MINH: ../nhavan.vn/src/config.yaml:5–7,61 và người dùng “media https://nhavan.org”] |
| Ngày | Giữ `pubDatetime` gốc. JSON-LD lấy `post.updateDate` rồi fallback `pubDatetime`, sitemap lại đọc `updatedDate`; schema và normalize hiện không truyền ngày sửa. | [ĐÃ XÁC MINH: ../nhavan.vn/src/components/javascript/schema-article.astro:42,67 và ../nhavan.vn/src/pages/sitemap.xml.ts:15 và ../nhavan.vn/src/utils/blog.ts:52–81] |
| Tags | Đặt `tags:` trên dòng riêng. Mỗi thẻ bắt đầu bằng hai khoảng trắng, dấu `-` và một khoảng trắng. Giữ nguyên giá trị và thứ tự thẻ hiện có, không chuyển thành mảng một dòng. | [ĐÃ XÁC MINH: Mẫu chủ biên và 1.223 bài trong /van ngày 29/12/2026] |

Cổng ngày sửa: Khi có thay đổi nội dung thực, ghi thời điểm thật có múi giờ trong phiếu bàn giao. Đề nghị PR riêng bổ sung `updateDate` tùy chọn kiểu ngày vào schema, type và normalize, đồng bộ sitemap, kiểm JSON-LD `dateModified` bằng ngày đó và không trước ngày đăng. Chưa hỗ trợ thì báo BLOCKED cho cập nhật ngày, không nhét `dateModified` vào YAML hoặc đổi ngày đăng để giả lập.

Trước PR kiểm build do người vận hành cung cấp, liên kết, ảnh/alt, H1, canonical, title, description, robots và JSON-LD. Không thực thi MDX không tin cậy.