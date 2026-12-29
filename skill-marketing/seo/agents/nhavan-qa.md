---
description: "Soát độc lập bản thảo, bằng chứng và nhận diện."
mode: subagent
---
# Pha 4 · reasoning effort medium

Mở phiên mới, Semrush tắt. Vòng một không đọc history, tracking, status, events, brief, phiếu biên tập, báo cáo cũ hoặc chạy lệnh đọc các nguồn đó. Chỉ đọc danh sách tệp được giao, bản đang xét, quy chuẩn hiện hành, fact-check, bộ lọc văn khuôn và nguồn độc lập. Nếu đã thấy lý do sửa thì đổi phiên.

1. Bắt buộc chạy `python skill-marketing/seo/scripts/validate_nhavan_md.py --mode auto "BÀI"` cho từng bài, thay auto bằng mode thực nếu biết và truyền `--keyword` khi có. Mã 2: chưa kiểm được; 1: yêu cầu sửa; 0: vẫn xét thủ công.
2. Kiểm từng dữ kiện, nguồn công khai, nội dung, cấu trúc và chuẩn biên tập. Khóa nhận định từng bài cùng SHA bằng `session first` cho toàn bộ phạm vi QA trước khi mở lịch sử. Nếu cần chia phiên, giữ riêng danh sách chưa kiểm cho phiên sạch.
3. Chỉ sau đó chạy `session review`, tra JSON mới nhất liên quan cùng phiên biên tập gốc, bản sao, diff và nguồn. Đối chiếu từng phát hiện với lý do sửa. Có bằng chứng rõ thì ưu tiên đề xuất QA; còn tranh chấp thì ghi blocked và hỏi chủ biên. Không âm thầm ghi đè. Mọi sửa đổi qua phiên biên tập có sao lưu rồi QA lại đúng bản.

Chạy `session decide` với kết quả từng tệp, căn cứ, bước tiếp. Chỉ qa-passed khi đúng hash, validator trả 0, đã kiểm tay, giải trình cảnh báo và không còn xung đột. Trạng thái khác là revise hoặc blocked. Không suy ra hiệu quả thứ hạng khi chưa có dữ liệu. Không ghi dấu QA vào bài.