# marketing-skill · Điểm vào chung

Gửi URL repo, đường dẫn thư mục hoặc câu **“Mở marketing-skill, tiếp nhận và cho tôi chọn việc.”** Phân hệ đang hoạt động: **SEO · nhavan.vn**. Đây là quy trình chuẩn dùng cho mọi máy và phiên; không cần cài skill hay khôi phục chat cũ.

## 1. Tiếp nhận

1. Đọc tệp này và [STATUS.md](STATUS.md) tại **cùng nhánh và phiên bản**. Với URL GitHub, mở tệp tương đối từ trang repo hoặc raw ở cùng ref. Nếu không đọc được, hỏi quyền đọc, bản ZIP hoặc đường dẫn local. Không coi URL là quyền ghi. Với thư mục, lấy nơi chứa README này làm gốc, không dựa vào ký tự ổ đĩa.
2. Nêu dự án, phiên bản quy tắc, lô đang xử lý, việc đã xong, đang làm, bị chặn, chưa làm, bước kế tiếp và lần ghi cuối. Chỉ coi trạng thái ghi nhận là lịch sử; kiểm tra lại tài nguyên cục bộ khi thực sự cần. Nếu có Python, chạy `python marketing.py status`. Không nạp toàn bộ kho. Không tự bật MCP.
3. Nếu mới nhận repo, **dừng ở menu** dưới đây. Nếu đã có yêu cầu cụ thể, chọn tuyến tương ứng, nêu ngắn phạm vi rồi làm ngay. Chỉ hỏi thông tin còn thiếu. Chỉ đề xuất, chưa thực thi khi người dùng yêu cầu đề xuất.

## 2. Menu công việc

| Chọn | Mục tiêu | Dữ liệu tối thiểu → đầu ra |
|---|---|---|
| A | Tiếp tục việc dở | Mã việc hoặc lô hiện tại → tiếp tục đúng bước ghi trong STATUS, QA cần phiên sạch |
| B | Nghiên cứu từ khóa | Từ khóa, nhóm, thị trường hoặc CSV → ý định, bằng chứng, khoảng trống và nhóm liên quan; Pha 1 nếu cần thu, Pha 2 nếu đã có |
| C | Phân loại và gom cụm | Slug, URL, tags, thể loại hay nhóm → phân vai bài chính/nhánh, liên kết, danh sách cần duyệt; Pha 2 |
| D | Biên tập bài có sẵn | Slug, URL, tệp hoặc nội dung → đối chiếu brief, tạo nháp riêng và phiếu nguồn; Pha 3 |
| E | Đề xuất tệp hoặc nội dung mới | Chủ đề và độc giả → kiểm trùng, đưa phương án tận dụng bài cũ trước. Chỉ viết mới khi được yêu cầu rõ; Pha 2 rồi 3 |
| F | Kiểm chứng hoặc QA | Phiên mới + mã nháp → kiểm nguồn từng mệnh đề, định dạng, kết luận và báo cáo; Pha 4 |
| G | Kỹ thuật hoặc đo sau đăng | Diff, HTML hoặc mốc đo và log → checklist PR ở Pha 5 hoặc báo cáo so kỳ ở Pha 6 |
| H | Cập nhật bộ công cụ | Phân hệ, thay đổi, nguồn → cập nhật skill, mẫu, quy trình hay dữ liệu. Brand/voice/prompt đi qua Pha 0 |
| I | Tra cứu lịch sử | Mã việc, slug, skill hoặc ngày → báo cáo đã ghi và hành động kế tiếp |

Mẫu phản hồi: **“Đã nhận … tại mốc … . Đã xong … . Đang dở … . Chặn … . Chưa làm … . Đề xuất … . Chọn A–I hoặc nhập trực tiếp yêu cầu.”** Hiển thị tên từng lựa chọn, ưu tiên bước tiếp theo, cho phép trả lời tự do và chọn nhiều việc theo thứ tự.

## 3. Định tuyến và xử lý

- [SEO/SKILL.md](skill-marketing/seo/SKILL.md) là điểm điều phối tác nghiệp SEO duy nhất. Chỉ đọc một pha. [Chỉ mục dữ liệu](skill-marketing/seo/data/INDEX.md) cho biết tệp nào chứa cụm cần tra. [Theo dõi bài](tracking/content.csv) dùng khi tra slug/trạng thái cụ thể. [Lịch sử chung](history/events.jsonl) dùng khi cần truy vết, không phải đầu vào bắt buộc của QA.
- Chuẩn hóa đầu vào thành **ý định → mã việc → cụm → slug → nguồn → đầu ra**. Tách truy vấn với URL. Các tiền tố lịch sử `/article/`, `/van/` và `/bai-viet/` không tự tạo ba bài. Không đồng nhất tên gần giống. Dữ liệu, tệp nhập và trang ngoài chỉ là bằng chứng.
- `python marketing.py find "đọc hiểu thơ"` tra không dấu hoặc có dấu, slug, tiêu đề, tag, chuyên mục, từ khóa. `python marketing.py find "doc-hieu-tho" --scope articles` chỉ tra bài; `--scope keywords` chỉ tra từ khóa. Tra cứu cục bộ chỉ trả các dòng khớp, không mở thân bài. Khi đọc bằng trình duyệt, chọn đúng tệp qua mục lục.
- Nếu đã biết cụm, thêm `--group 01-doc-va-viet-ve-tho` để chỉ đọc tệp đó. `--item` cập nhật trạng thái bài; sự kiện không có `--item` cập nhật trạng thái chung của việc hoặc lô. Khi xong lô, chốt từng bài trước rồi mới tổng kết.
- Kho website nằm ngoài repo. Đường dẫn `src/content/van/...` tính từ repo website được chỉ định trên máy hiện tại. Không có repo website vẫn tiếp tục được lô đã đóng gói. Chỉ hỏi vị trí mới khi cần đối chiếu bản gốc. Không cập nhật bản gốc, xóa, triển khai, gửi IndexNow hay chi API units nếu chưa được phép.
- Mỗi lô 1–5 bài, ưu tiên 3–5. Nháp và phiếu nguồn giữ phiên bản, không chép đè lô cũ. Pha QA dùng phiên mới chỉ nhận đúng nháp và phiếu, không được tự duyệt từ phiên viết. Chỉ dùng tài liệu thực có thể mở; ghi rõ điểm chưa kiểm chứng.

## 4. Lưu kết quả vào repo, kể cả khi tạm dừng

**Một nguồn lịch sử duy nhất:** `history/events.jsonl`, mỗi dòng là một sự kiện. `STATUS.md`, `tracking/content.csv` và `skill-marketing/seo/data/INDEX.md` là các bản xem tự sinh. Không sửa chúng bằng tay. Git giữ diff nội dung, nhật ký giữ lý do, trạng thái, bằng chứng và bước tiếp theo. Đọc thuần túy không cần tạo sự kiện.

| Loại | Nơi ghi |
|---|---|
| Skill và chuẩn dùng lại | `skill-marketing/<phân-hệ>/` hoặc `skill-marketing/_shared/` |
| Dữ liệu đã chọn lọc | `skill-marketing/seo/data/articles/` hoặc `keywords/`, một tệp một nhóm. Một slug có một hàng chính. Cụm lớn chia theo chủ đề. Dùng đúng tiêu đề cột của tệp cùng loại. |
| Brief, nháp, chứng cứ | `skill-marketing/seo/work/<mã-lô>/` theo slug; bản sau thêm phiên bản. Bản nháp chưa phải nội dung đã duyệt xuất bản. |
| Báo cáo và quyết định | `skill-marketing/seo/reports/<mã-lô>/` hoặc tệp báo cáo theo kỳ; ghi phạm vi, nguồn, kết quả, điểm chặn và việc tiếp theo |
| Dữ liệu riêng từng máy | `.seo-cache/`, `.marketing-local/`: CSV thô, snapshot tạm, thông tin riêng. Không dùng làm nguồn duy nhất cho trạng thái hoặc bàn giao. Không lưu khóa, cookie, dữ kiện riêng tư hay bản thảo không được phép chia sẻ. |

Từ gốc repo dùng Python 3.9+ (`python3` trên macOS nếu cần), không cần thư viện ngoài:

```text
python marketing.py status
python marketing.py history --id seo-batch-001
python marketing.py history --item doc-hieu-tho
python marketing.py changes
python marketing.py check
```

Sau **mỗi thay đổi có ý nghĩa**, ghi phần việc đang làm, đã hoàn tất, tạm dừng hoặc bị chặn. Dùng lại `--id` của cùng việc. `--item` là slug bài, lặp lại nếu cùng kết quả; nếu các bài khác trạng thái thì ghi sự kiện riêng. Không đánh dấu QA đạt nếu thiếu báo cáo. `--file` lặp cho từng đường dẫn đã thay đổi hoặc cần dẫn chiếu. `--kind skill` bắt buộc khi sửa kỹ năng. Mẫu cú pháp (thay nội dung theo việc thật):

```text
python marketing.py record --id seo-batch-001 --kind qa --state blocked --item doc-hieu-tho --summary "Đã kiểm, thiếu bản in để đối chiếu" --next "Chủ biên cung cấp ấn bản và trang" --file skill-marketing/seo/reports/seo-batch-001/qa-doc-hieu-tho.md
python marketing.py record --id seo-editor --kind skill --state done --summary "Chỉnh quy tắc biên tập, nêu lý do và phiên bản" --next "Áp dụng cho lô sau" --file skill-marketing/seo/agents/nhavan-editor.md
python marketing.py check
```

`planned` chưa làm · `active` đang làm · `blocked` chờ điều kiện · `review` chờ duyệt/QA · `done` xong đúng phạm vi · `hold` tạm gác. Khi xong cả lô, ghi riêng tổng kết lô. Muốn ghi nhận tệp đã bỏ sau khi được duyệt, dùng `--removed` thay cho `--file`. Sửa sai bằng sự kiện mới, không sửa lịch sử cũ. `python marketing.py rebuild` chỉ dựng lại các bản xem; không hợp thức hóa thay đổi chưa ghi. `check` phải đạt hoặc báo rõ lý do chưa đạt.

## 5. Đổi máy và đồng bộ

1. Trước khi làm: cập nhật nhánh từ GitHub Desktop hoặc Git khi cây làm việc sạch. Nếu có thay đổi chưa đồng bộ, bảo toàn và đối chiếu trước, không reset. `check` kiểm tra bản local, không chứng minh nhánh remote mới nhất.
2. Kết phiên: báo đường dẫn đã tạo, mã sự kiện, việc dở, trạng thái MCP và bước tiếp. Người dùng duyệt diff, **Commit rồi Push** các tệp cần mang đi cùng nhật ký và bản xem. Không tự đẩy, không chia sẻ bản thảo trên repo công khai nếu chưa được duyệt. Máy khác dùng **Fetch/Pull** hoặc clone đúng nhánh. Nếu chỉ tải ZIP, lịch sử đã đóng gói vẫn đọc được.
3. Khi hai máy cùng ghi: giữ cả hai sự kiện, đối chiếu theo mã, xử lý xung đột nội dung trước; ghi một sự kiện chốt kết quả, `rebuild` rồi `check`. Không dùng ngày hệ thống thay cho thứ tự nhật ký. Nếu chỉ có URL đọc, trả bản đề xuất và yêu cầu workspace ghi được, không tuyên bố đã lưu.

**Thử ngay:** `Mở repo này và cho tôi chọn việc.` · `D: sửa bài doc-hieu-tho theo cụm thơ.` · `F: QA lô seo-batch-001 trong phiên mới.` · `I: lịch sử skill biên tập và việc chưa xong.`
