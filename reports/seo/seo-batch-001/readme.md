# Bàn giao SEO · 29/12/2026 · seo-batch-001

Mốc chuyển từ cache sang kho dùng chung. [Trạng thái hiện tại](../../../status.md) · [Dữ liệu](../../../data/seo/index.md) · [Bản đồ cụm](ban-do-cum.md) · [Hồ sơ từng bài](../../../skil/seo/work/seo-batch-001/index.md).

## Đã xử lý

– Pha 0: Chuẩn biên tập v1.1, giữ prompt nguồn và bản v1.0 để đối chiếu.

– Pha 1: GSC Web 28/08/2025–27/12/2026, 487 ngày, 758 truy vấn, 1.000 URL. Keyword Planner 01/12/2025–30/11/2026, Việt Nam, tiếng Việt, 507 từ khóa. Không có báo cáo trả phí Semrush vì hết units. MCP tắt.

– Pha 2: Từ 1.265 dòng phân cụm, giữ 757 dòng GSC và 507 Planner, bỏ một truy vấn chứa URL. Mỗi nhóm truy vấn có tệp riêng. Mã nhóm bài và nhóm từ khóa độc lập. Chỉ dùng số liệu làm mốc lịch sử, không suy ra nhu cầu hiện hành.

– Pha 3: Kiểm kê metadata 1.223 bài, 980 thiếu `writing`. Bảy cụm đầu có 127 bài. Ba nhóm chờ rà (520, 402, 174 bài) tách theo `writing` hoặc tag đầu. 95 tệp là đơn vị tra cứu, không phải 95 cụm đã duyệt. Bản nháp giữ tên tệp, không sửa website. Hai hồ sơ tác giả và đề xuất văn hóa đọc tạm gác, xem bản đồ.

## Kết luận dùng khi tiếp tục

GSC toàn kỳ: 367 click / 8.340 hiển thị. Hai kỳ 28 ngày kết thúc 29/11 và 27/12: 11/161 → 3/1.013. Chín ngày trong 11–20/12 có 935 hiển thị không click. Không có log để quy nguyên nhân cho công cụ dò index. Theo chủ website, tạm ngưng hoạt động 26/11–08/12; không dùng kỳ đó làm chuẩn. Hai lần đổi `/article/` → `/van/` → `/bai-viet/` giải thích lịch sử 190 URL của 93 slug, chưa chứng minh tranh hạng. Không sửa tiêu đề hàng loạt.

Lộ trình 90 ngày: Ngày 1 – 14 chốt cụm và chứng cứ, 15 – 42 biên tập và QA theo lô, 43 – 60 nối bài chính với nhánh, 61 – 90 so kỳ hoạt động ổn định và trình duyệt các bài lệch trục. Chỉ đề xuất viết mới sau khi đối chiếu kho.

## Chờ xử lý

Pha 4 cần phiên độc lập. Tổng 65 cờ ban đầu, 45 thuộc `am-thanh-bien-mat` gồm cả năm ấn bản. Cần nguồn văn bản, tư liệu điền dã, quyền trích dẫn và thống kê. Chưa có kết luận QA. Pha 5 – 6 chưa thực hiện. Không dùng danh sách rà soát làm danh sách xóa.

## Đồng bộ

Tại thời điểm tiếp nhận, Git đã theo dõi 16 tệp đầu vào cục bộ. Quy tắc bỏ qua chỉ áp dụng tệp mới. Chủ repo cần duyệt việc ngừng theo dõi riêng trước khi chia sẻ. Khi đóng gói, có thể bỏ các thư mục nguồn Google, briefs, snapshots và `.marketing-local/`; giữ `data/seo/articles/`, `data/seo/keywords/` cùng chỉ mục.