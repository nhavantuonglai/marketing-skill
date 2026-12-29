# Phiếu bàn giao độc lập · nhavan.vn · 29/12/2026

Lô 5 bản nháp `refresh-existing`, Astro v1.1, chia đoạn theo ý, không ép số chữ. Đây là lần sửa có phạm vi, không phải kết luận đã kiểm hết nội dung cũ. Chưa bài nào được duyệt xuất bản. Đường dẫn bài theo `https://nhavan.vn/bai-viet/{slug}` do chủ website xác nhận; chưa kiểm HTTP. Hai tiền tố cũ không phải bằng chứng tranh hạng.

Nguồn bài: `src/content/van/` + tên nháp. Không mở repo trong QA; số dòng và SHA-256 bên dưới để truy xuất khi trả lỗi. Cờ là các điểm đã nhận diện, không thay cho kiểm định độc lập các trích dẫn và số liệu còn lại. Chưa có ấn bản hoặc ghi chép điền dã đi kèm: chặn mệnh đề thiếu chứng cứ. Giữ các dòng image: là cú pháp của kho bài; kiểm xuất ảnh sau render.

[ĐÃ XÁC MINH: người dùng A1, B1–B4, C1–C3, D1–D7 ngày 29/12/2026] Thư viện nghiên cứu văn hóa Nhà văn Việt Nam, tên ngắn Nhà văn Việt Nam; định danh Nguyễn Đan Nguyên (nhavantuonglai). Cả 5 bản gốc khai `author: nguyen dan nguyen`. Không thêm năm sinh của chủ biên, danh mục sách, học vấn, giải thưởng, đơn vị công tác hoặc sameAs. Không suy tác giả tác phẩm được thảo luận là người viết bài. Media https://nhavan.org. Giọng nghiên cứu hoặc thực hành theo từng bài.

Chạy validator lần lượt với từng từ khóa, không dùng auto. Đối chiếu từng lỗi theo dòng, kể cả phần cũ; ghi BLOCKED nếu thiếu nguồn, REVISE nếu cần biên tập, PASS chỉ khi đủ chứng cứ và không còn lỗi. Không phát hành.

## 04 · `am-thanh-bien-mat.md` · âm nhạc nghi lễ

Nhánh nghiên cứu văn hóa. Bản gốc mở về Êđê nhưng chuyển sang Điện Biên và nhiều cộng đồng. HOLD xuất bản đến khi xác định đúng phạm vi và bằng chứng. Tiêu đề mới là phương án thử.

Bỏ sapo trùng, không đồng nhất các cộng đồng. Phân biệt lưu âm với truyền dạy; giữ phần dự án và tài liệu tham khảo để đối chiếu. Kiểm liên kết ky-uc-cong-dong sẵn có ở L424. Không đổi theo truy vấn lỗi thiết bị.

Bản gốc SHA-256 `b4360f8c6ee0c999b873ecaca56356a06c05f437b2eaa56ca20694a128a641b0`. Giữ nguyên pubDatetime `2022-05-01 10:10:00+00:00`, author, writing, image và giá trị tags. Độ dài title/description: 40/154. Dòng biên tập trong nguồn: 28, 30, 32, 34, 44, 46, 48, 132, 270, 272, 274, 276, 278, 280, 282, 284, 288, 290.

Cờ trong nháp (45): 17, 19, 21, 115, 129, 159, 207, 209, 265, 267, 269, 271, 281, 283, 285, 293, 297, 299, 301, 305, 309, 311, 313, 315, 323, 325, 327, 331, 333, 337, 343, 345, 349, 351, 355, 357, 361, 363, 365, 367, 369, 371, 373, 375, 381. BLOCKED: cần ghi chép gốc và sự cho phép trích lời nhân vật, địa bàn, thống kê và danh mục tài liệu. Không dùng thư mục cuối bài làm bằng chứng tự động. L36–40,132–134,178,226 và 286 trở đi.

`python skill-marketing/seo/scripts/validate_nhavan_md.py --mode refresh-existing --keyword "âm nhạc nghi lễ" skill-marketing/seo/work/seo-batch-001/am-thanh-bien-mat/am-thanh-bien-mat.md`
