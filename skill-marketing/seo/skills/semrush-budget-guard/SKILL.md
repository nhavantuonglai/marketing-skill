---
name: semrush-budget-guard
description: "Giới hạn chi phí truy vấn Semrush chỉ đọc theo khóa cache và ngân sách."
---
# Cổng chi phí Pha 1

1. Khi MCP còn tắt, xác định câu hỏi chưa trả lời được bằng CSV GSC/Planner. Khóa gồm báo cáo, đối tượng chuẩn hóa, database, thiết bị, kỳ, bộ lọc, cột, sắp xếp và giới hạn. Không dùng khóa chứa bí mật.
2. Đối chiếu c?c t?p c? ?u?i `.meta.json` trong `.seo-cache/snapshots/` với payload cùng thư mục: đúng khóa, `status=complete`, đủ cột, có tệp, `fetched_at` ISO 8601 có múi giờ, tuổi từ 0 đến 30 × 24 giờ. Trúng thì dùng lại, không bật. Tương lai, thiếu ngày, cũ, hỏng hoặc thiếu dòng cần thiết: ghi lý do, không tự làm mới.
3. Một truy vấn đặt limit 50–100 dòng, mặc định 50, không tự phân trang. Tính trần từng truy vấn = limit × units/dòng theo bảng giá đúng báo cáo + phí cố định hoặc mức tối thiểu nếu áp dụng. Cộng tất cả, trừ phần đã tiêu khỏi ngân sách. Ví dụ giả định 50 × 2 = 100 units nếu không phụ phí, không phải giá thật. Không biết đơn giá, số dư, phí hoặc giới hạn đã duyệt thì dừng hỏi.
4. Trình khóa, số truy vấn, giới hạn, dự toán từng phần/tổng và lý do. Chỉ bật sau xác nhận, gọi đúng công cụ đọc đã duyệt. Không tự thử lại, mở rộng, gọi ghi hoặc đổi báo cáo. Dừng khi lỗi, phí bất thường hoặc lần tiếp có thể vượt trần.
5. Lưu payload đã lọc và metadata theo `skill-marketing/seo/templates/snapshot-meta.json`, cùng tên gốc, ghi metadata sau cùng. Ghi actual nếu dịch vụ trả, không suy từ dự toán. Khi lỗi đánh dấu partial/failed. Trong mọi trường hợp nhắc người vận hành đặt `"disabled": true`, xác nhận trạng thái ngắt bằng giao diện, không gọi API thử; chưa xác nhận thì chặn chuyển pha.
