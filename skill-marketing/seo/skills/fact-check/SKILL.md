---
name: fact-check
description: Kiểm chứng từng mệnh đề trên nháp và phiếu nguồn trong phiên QA độc lập.
---
# Pha 4 · Kiểm chứng

1. Ghi slug, phiên bản nháp, mã thoát validator và tổng cờ. Đối chiếu từng mệnh đề có thể kiểm tra, kể cả phần cũ chưa gắn cờ. Phân biệt sự kiện với diễn giải văn học.
2. Với tên người, tác phẩm, niên đại và trích dẫn, yêu cầu đúng chủ thể, ấn bản, trang hoặc đoạn nguồn được giao. Với số liệu, so mẫu, đơn vị, địa bàn, kỳ và mẫu số. Với lời kể, cần ghi chép gốc, bối cảnh và quyền sử dụng. Danh mục tài liệu không tự chứng minh mệnh đề.
3. Ghi `dòng nháp | mệnh đề | nguồn và vị trí | khớp / mâu thuẫn / thiếu / diễn giải | cách sửa hoặc chứng cứ cần thêm`. Không tự mở nguồn ngoài, không lấy nháp làm chứng cứ cho chính nó. Không đưa dữ liệu riêng vào báo cáo.
4. Thiếu bằng chứng bắt buộc hoặc không chạy được công cụ: BLOCKED. Có lỗi cần sửa: REVISE. Chỉ PASS khi kiểm thủ công đạt, validator trả 0 và không còn cờ chưa giải quyết. Ghi báo cáo mới theo slug, dùng `blocked`, `active` hoặc `done` tương ứng cho việc QA riêng. Không sửa nháp, không coi PASS là quyền xuất bản.
