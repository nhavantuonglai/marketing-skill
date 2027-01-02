---
pubDatetime: 2018-09-24T10:10:00Z
title: 5 nguyên tắc dùng Claude để vận hành startup như đội nhóm lớn
description: Tổng hợp insights từ các nhà sáng lập Claude Artemis Security, Cainex, Clay, ClickHouse, Commure, Crosby, Emergent, Harvey, Heidi, Higgsfield, Omni, Parahelp, Translucent, Zingage.
image: https://nhavan.org/anh/van/nguyen-tac-claude-01.jpg
tags:
  - khoa hoc
  - khoa hoc mat ma
  - khoa hoc may tinh
  - ai
  - tri tue nhan tao
  - claude
  - nguyen tac claude
  - su dung claude
  - claude ai
author: nguyen dan nguyen
---

_Tổng hợp insights từ các nhà sáng lập Claude Artemis Security, Cainex, Clay, ClickHouse, Commure, Crosby, Emergent, Harvey, Heidi, Higgsfield, Omni, Parahelp, Translucent, Zingage._

## Những công ty thuần AI đang hoạt động ở ranh giới tiên phong

Nếu muốn nhìn thoáng qua [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) của công việc, hãy hỏi các startup đang vận hành như thế nào ngày hôm nay.

Vậy là chúng tôi đã làm điều đó.

Chúng tôi đã nói chuyện với hơn chục startup tăng trưởng nhanh về cách họ sử dụng các [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) lập trình agentic (lập trình tự trị theo tác nhân) để xây dựng sản phẩm và mở rộng quy mô công ty. Những startup này đang thay đổi các quy tắc về việc ai được phép xây dựng, điều gì cần loại bỏ, và cách tạo ra vòng lặp cải tiến giữa cách bạn xây dựng và những gì bạn xây dựng.

Và họ đang triển khai sản phẩm như những tổ chức lớn gấp 10 lần.

– ClickHouse đang triển khai thêm 30% tính năng.

– Omni tăng năng suất kỹ thuật lên 2 – 3 lần.

– Clay tự động hóa 100% quy trình phân loại lỗi.

– Artemis Security triển khai hơn 6.000 pull request mỗi tuần.

Trong hướng dẫn này, chúng ta sẽ đi sâu vào các triển khai độc đáo của từng tổ chức, để tìm hiểu những nguyên tắc họ tuân theo nhằm triển khai nhanh và duy trì lợi thế cạnh tranh.

Qua đó, chúng ta cũng sẽ bắt đầu hé lộ [câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) cho câu hỏi: Sẽ trông như thế nào nếu một tổ chức xây dựng vòng đời phát triển sản phẩm của mình với Claude Code ngay từ điểm xuất phát?

Chỉ quan tâm đến các bước thực tế tiếp theo? _Chúng tôi đã đặt một danh sách kiểm tra ở cuối hướng dẫn, tổng hợp các mẹo kỹ thuật cốt lõi trong mỗi chương._

## Nguyên tắc 01 – Mọi người đều triển khai sản phẩm

_Lập trình agentic hạ thấp rào cản gia nhập, để người thực sự hiểu vấn đề có thể tự triển khai phiên bản đầu tiên của giải pháp._

Lập trình agentic hạ thấp rào cản gia nhập để những nhân viên không có nền tảng kỹ thuật cũng có thể xây dựng sản phẩm. Với Claude Code, bạn có thể tạo ra các tính năng thực sự hoạt động mà không cần thành thạo một ngôn ngữ lập trình hay biết cách sử dụng một môi trường phát triển tích hợp (IDE).

Như Mads Lunau Liechti, đồng sáng lập Parahelp, [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin): _Không chỉ các kỹ sư triển khai nhiều hơn, mà những người không có nền tảng kỹ thuật (như tôi) cũng đột nhiên có thể tự mình triển khai các thay đổi giao diện và những cải tiến sản phẩm khác._

Với những người sáng lập startup, điều này mang lại lợi thế rõ ràng. Thứ nhất, họ không có quy mô nhân sự như các đối thủ lớn hơn, nên mọi thành viên đều phải góp sức. Nhưng điều các [nhà sáng lập](https://nhavan.vn/bai-viet/khoi-nghiep-thieu-von) tìm kiếm không chỉ là năng lực thô thuần túy – những thành viên phi kỹ thuật này còn mang theo chuyên môn lĩnh vực quan trọng.

Ryan Daniels, đồng sáng lập kiêm Giám đốc điều hành của Crosby, cho biết: _Claude Code đã thay đổi định nghĩa về việc là một luật sư tại Crosby. Các luật sư có những insight sản phẩm sâu sắc nhất, bởi vì họ chính là người dùng. Thật tuyệt vời khi nhìn họ thực hành._

Tiến sĩ Thomas Kelly, đồng sáng lập kiêm Giám đốc điều hành của Heidi, cũng chia sẻ điều tương tự: _Với chúng tôi, Claude Code đã giải quyết vấn đề truyền đạt bị vỡ ý. Trước đây, một ý tưởng mới di chuyển qua một đội nhóm theo kiểu: Người có ý tưởng nói với quản lý sản phẩm, người đó nói với nhà thiết kế, nhà thiết kế lại nói với kỹ sư… và chắc chắn tinh thần cốt lõi của ý tưởng sẽ bị thất lạc trong chuỗi đó._

image: https://nhavan.org/anh/van/nguyen-tac-claude-01.jpg

_Đến khi sản phẩm được triển khai, nó thường chẳng còn giống với những gì người nghĩ ra ban đầu hình dung. Và phải mất nhiều tuần. Claude Code rút gọn chuỗi đó lại. Người thực sự hiểu vấn đề có thể tự triển khai một pull request, rồi mời nhà thiết kế và kỹ sư vào những phần mà chuyên môn của họ thực sự cần thiết._

Nói _mọi người đều triển khai sản phẩm_ nghe hay trên LinkedIn, nhưng thực tế điều đó diễn ra như thế nào? Liệu đội marketing có đang xét duyệt pull request không? Liệu đội pháp lý có đang chật vật với việc tìm nguyên nhân các [bài kiểm tra](https://nhavan.vn/bai-viet/kiem-tra-dao-duc) không ổn định không?

Câu trả lời chúng tôi nhận được là vẫn có sự phân công lao động. Nhân viên marketing vẫn tập trung vào marketing, kỹ sư vẫn tập trung vào phát triển. Nhưng bước đầu tiên quan trọng nhất – đưa một ý tưởng thành nguyên mẫu hoạt động được, đi từ 0 đến 1 – thì giờ đây mở ra cho tất cả mọi người.

Chúng tôi cũng thấy những startup hiệu quả nhất tạo ra các cơ chế để những đóng góp này trở thành hệ thống, thay vì phụ thuộc vào sự tình cờ hay tham vọng cá nhân.

### Tạo kết nối

Việc đặt kỳ vọng để nhân viên sử dụng AI là một chuyện; cho họ quyền truy cập vào Claude Code và các công cụ cần thiết lại là chuyện khác.

Kareem Amin, đồng sáng lập kiêm Giám đốc điều hành của Clay, nói: _Thực ra chúng tôi không tránh né điều đó [việc để nhân viên phi kỹ thuật đóng góp], mà chúng tôi đang tiến về phía đó. Quan điểm của chúng tôi là mọi vai trò đang trở thành vai trò kỹ thuật, bởi vì bạn có thể xây dựng phần mềm cho bất kỳ vai trò nào… nên chúng tôi tuyển dụng những người thích mày mò, những người thích xây dựng._

Tại Crosby, đội ngũ không đưa các luật sư đến với Claude Code – họ đưa Claude Code đến với các luật sư bằng cách kết nối nó với các công cụ và hệ thống vận hành mà luật sư đã quen thuộc và làm việc hằng ngày.

_Claude không thể hiểu những gì nó không nhìn thấy. Một trong những cách hiệu quả nhất để mở rộng giá trị của Claude là kết nối nó với các nguồn thông tin tin cậy và các công cụ đội ngũ bạn sử dụng mỗi ngày. MCP (Model Context Protocol – Giao thức ngữ cảnh mô hình) là tiêu chuẩn mã nguồn mở cho các tích hợp công cụ AI, giúp Claude Code truy cập vào công cụ, cơ sở dữ liệu và giao diện lập trình ứng dụng (API) của bạn. Hãy khám phá việc thêm các kết nối này bất cứ khi nào đội nhóm bạn thấy mình đang sao chép và dán thông tin từ một công cụ vào Claude. Kết nối qua giao diện dòng lệnh (CLI) có thể tiết kiệm token hơn khi đã có sẵn một công cụ dòng lệnh trưởng thành (gh, kubectl, bq, psql) và bạn muốn Claude làm việc trên cùng một nguồn dữ liệu gốc như kỹ sư của bạn._

### Buổi trình bày nội bộ

Vào một thời điểm nào đó, các ý tưởng cần được trao cơ hội ưu tiên hóa để nguồn lực tổ chức có thể giúp đưa chúng ra thị trường. Con đường đó rõ ràng với các quản lý sản phẩm – đó là công việc của họ – nhưng không rõ ràng với những nhân viên phi kỹ thuật.

Clay tổ chức các buổi đánh giá hằng quý nơi các nguyên mẫu được xem xét và có thể gia nhập lộ trình sản phẩm chính thức. Đây là cách một thành viên đội go – to – market tại Clay đã xây dựng một tác nhân tự trị có thể truy cập website của bạn, điền vào các biểu mẫu thu thập khách hàng tiềm năng, đo thời gian phản hồi, đánh giá trải nghiệm và tạo báo cáo [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong).

Omni có một kênh Slack chuyên dành cho các nguyên mẫu được tạo bởi Claude, với sự đóng góp từ tất cả mọi người kể cả nhân viên kỹ thuật cấp cao. Họ cũng thực hành quy tắc bổ sung của _mọi người đều triển khai,_ đó là _mọi người đều nói chuyện với khách hàng._

Chris Merrick, đồng sáng lập kiêm Giám đốc công nghệ của Omni, cho biết dù các kỹ sư không tự nhiên hướng đến các cuộc gọi với khách hàng, Omni vẫn cố tình đặt họ trước mặt khách hàng vì điều đó giúp đóng vòng phản hồi nhanh hơn.

### Chia sẻ kỹ năng

Ranh giới giữa _mọi người đều triển khai_ và _rời rạc thiếu nhất quán_ có thể rất mỏng. Các nguyên mẫu tính năng, dù đến từ ai, vẫn cần được tích hợp vào một sản phẩm cảm giác như một thể thống nhất. Đây là lúc các skill (tệp hướng dẫn tái sử dụng, [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) các tiêu chuẩn và ngữ cảnh của đội nhóm) có thể giúp đảm bảo quá trình phát triển vẫn đồng nhất ngay cả khi quá trình ngày càng được dân chủ hóa.

Tiến sĩ Thomas Kelly của Heidi cho biết: _Bất kỳ ai trong đội ngũ cũng có thể soạn thảo các thành phần sản phẩm, tài liệu marketing hay nội dung thuyết trình từ Claude Code bằng cách tham chiếu hệ thống thiết kế của chúng tôi. AI khi can thiệp vào sản phẩm phải đáp ứng tiêu chuẩn cao hơn nhiều – và Claude Code giúp chúng tôi đạt điều đó với độ chính xác cao hơn._

Các skill cũng giúp nhanh chóng onboard kỹ sư mới và nhân viên phi kỹ thuật. Mukund Jha, đồng sáng lập kiêm Giám đốc điều hành của Emergent, mô tả cách thực hành tốt này: _… Chúng tôi cũng có một kho GitHub chứa các Claude Code skill, hoạt động như một cơ sở tri thức chung để nhanh chóng khởi động một phiên Claude Code với các thông tin đã biết của Emergent như vị trí cơ sở dữ liệu, một số thông tin schema, ngữ cảnh công ty tổng thể… thay vì cố gắng hoàn hảo ở đây, chúng tôi chấp nhận tồn tại với các tệp ngữ cảnh hơi lỗi thời miễn là tác nhân có thể nhanh chóng xác minh và điều chỉnh._

Jack O'Hara, nhà sáng lập kiêm Giám đốc điều hành của Translucent, chia sẻ: _Các kỹ sư của chúng tôi dùng Claude Code để xây dựng một thị trường nội bộ gồm các tác nhân chuyên biệt, tổ chức theo vai trò, để kỹ thuật, giao hàng và bán hàng đều có công cụ được xây dựng phù hợp với cách họ thực sự làm việc._

_Các skill có thể được chia sẻ trong toàn công ty thông qua một thư mục, để cách thực hành tốt nhất của một nhân viên có thể ngay lập tức chuyển giao cho người khác. Sử dụng tệp CLAUDE. md trong mỗi thư mục con của kho lưu trữ cho các quy ước lập trình đặc thù của thư mục đó, áp dụng mọi lúc. Sử dụng skill cho các quy trình thủ tục theo nhu cầu. Để biết thêm thông tin, hãy đọc: Điều hướng Claude Code: Khi nào dùng CLAUDE. md, skill, hook và subagent._

Tóm lại:

– Claude không thể hiểu những gì nó không nhìn thấy. Kết nối nó với các nguồn thông tin tin cậy và các công cụ đội ngũ bạn sử dụng mỗi ngày qua MCP hoặc giao diện dòng lệnh.

– Tạo một thị trường plugin nội bộ công ty để cách thực hành tốt nhất của một nhân viên có thể ngay lập tức chuyển giao cho người khác qua một skill. Sử dụng tệp CLAUDE. md trong mỗi thư mục con của kho lưu trữ cho các quy ước lập trình đặc thù của thư mục đó, áp dụng mọi lúc. Sử dụng skill cho các quy trình thủ tục theo [nhu cầu](https://nhavan.vn/bai-viet/nhu-cau-doc-dao).

## Nguyên tắc 02 – Tự động hóa những công việc nhàm chán

_Các tác nhân đảm nhận 80% phần việc mang tính cơ học trong vòng đời, để kỹ sư dành thời gian cho những trường hợp thực sự cần phán đoán._

Mọi công ty đều tìm cách đạt hiệu quả thông qua công nghệ kể từ buổi bình minh của [cuộc cách mạng công nghiệp](https://nhavan.vn/bai-viet/noi-sau-nguoi-anh), nhưng những startup này tự phân biệt mình qua tốc độ và chiều sâu áp dụng.

Những nhà sáng lập này tin rằng AI là thành phần thiết yếu trong sứ mệnh của họ. Nhiều người nói thẳng rằng các tác nhân đảm nhận 80% phần việc mang tính cơ học để kỹ sư dành thời gian cho những trường hợp thực sự cần phán đoán.

Shachar Hirshberg, đồng sáng lập kiêm Giám đốc điều hành của Artemis Security, nói: _Mọi người đang chạy đua xây dựng sản phẩm AI. Rất ít người đang xây dựng lại cách công ty của họ thực sự vận hành. Điều thứ hai mới là điểm mở khóa lớn hơn. Artemis Security vận hành như một công ty thuần AI, không phải một công ty tình cờ sử dụng AI. Điều này tăng tốc vận tốc của chúng tôi và cho phép chúng tôi giúp khách hàng ngăn chặn các cuộc tấn công ở tốc độ máy móc._

Cụ thể, chúng tôi thấy AI được tích hợp chặt chẽ hơn qua các giai đoạn vòng đời phát triển phần mềm (SDLC – Software Development Lifecycle) so với các công ty khác, cũng như nhiều tác nhân được xây dựng có [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) hơn, được thiết kế để xử lý các tác vụ lặp lại từ đầu đến cuối. Hãy cùng xem xét một vài ví dụ điển hình.

### Vòng đời phát triển phần mềm thuần AI

Nhiều startup được giới thiệu trong tài liệu này đã triển khai các biện pháp tăng tốc quá trình onboard đội ngũ vào các quy trình lập trình agentic.

Ví dụ, tại Emergent, Mukund cho biết: _Vào ngày đầu tiên, nhân viên mới khởi động toàn bộ môi trường phát triển bằng cách trỏ Claude đến đúng tệp markdown. Nếu Claude gặp bất cứ điều gì bị hỏng hoặc lỗi thời trong quá trình onboard, nó sẽ cập nhật tệp đó._

_Code Review (bản xem trước nghiên cứu) là một dịch vụ đa tác nhân được quản lý trong Claude Code. Nó chạy một lượt đánh giá tự động trên các pull request trong các kho lưu trữ bạn kích hoạt. Bạn có thể tự sửa phát hiện và đẩy lên, hoặc đóng vòng lặp bằng cách bình luận @Claude vào phát hiện đó (nếu bạn đã thiết lập và cấu hình GitHub Actions). Code Review gắn thẻ mỗi phát hiện theo mức độ nghiêm trọng._

Những kỹ sư này cần được onboard nhanh vì các đội nhóm này triển khai rất nhanh.

Tanay Tandon, Giám đốc điều hành và nhà sáng lập của Commure, cho biết: _Các kỹ sư ở đây đang điều phối các đội tác nhân, triển khai bản sửa lỗi vào dữ liệu sản xuất ngay trong ngày phát hiện ra, và chạy nhiều pull request đồng thời. Một kỹ sư đã chạy một sáng kiến khoảng 13 ticket với các subagent của Claude chạy song song, mỗi subagent đảm nhận một ticket và pull request tương ứng._

Tại các tổ chức này, Claude Code không chỉ giúp tạo mã mà còn đánh giá mã. Tiến sĩ Kelly của Heidi nói: _Chúng tôi chạy đánh giá mã tự động theo các khung kỹ thuật và tuân thủ đã được kiểm chứng, gắn cờ các vấn đề nghiêm trọng và định tuyến các thay đổi được đề xuất đến đúng người đánh giá trước khi bất cứ điều gì được triển khai._

Một số tổ chức này còn xây dựng các tác nhân tùy chỉnh cho đánh giá mã, kiểm thử và tích hợp liên tục (CI). Những startup này đặt sự chú ý đáng kể vào việc xây dựng các vòng lặp thay vì chỉ triển khai mã.

Jack của Translucent nói: _Tác nhân yêu thích của tôi là Trình đánh giá mã Translucent, có khả năng mở rộng ra trên một thay đổi, đánh giá nó từ nhiều góc độ khác nhau và tổng hợp kết quả theo cách một kỹ sư cấp cao của chúng tôi sẽ làm – nhưng nhanh hơn bất kỳ cá nhân nào._

Kareem cho biết Clay _… Đã xây dựng một tác nhân xử lý phân loại lỗi, từ lượt đánh giá đầu tiên đến việc đề xuất các thay đổi mã để sửa lỗi._

_Trong vài tháng vừa qua, Claude Tag đã là người trực ứng cứu đầu tiên cho các sự cố CI/CD (Tích hợp liên tục/Triển khai liên tục) tại Anthropic. Claude là tác giả báo cáo tình huống đầu tiên trong mọi sự cố gần đây có báo cáo, thường công bố phân tích đầu tiên trong vòng 15 phút. Claude Tag có tài khoản dịch vụ riêng và quyền truy cập vào các công cụ mà kỹ sư CI của Anthropic cần như Datadog hay Grafana. Các hướng dẫn thường trực được lưu trong các tệp markdown dưới dạng skill, được commit vào kho GitHub. Nhờ đó nhiều thành viên nhóm có thể lặp lại trên chúng và chúng tôi có thể quản lý thay đổi giống như quản lý mã._

### Tăng tốc quy trình với các tác nhân

Alexey Milovidov, đồng sáng lập kiêm Giám đốc công nghệ của ClickHouse, báo cáo rằng công ty cơ sở [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) này đã biến gần như mọi giai đoạn vòng đời phát triển phần mềm thành một vòng lặp tự trị. 2 tác nhân được xây dựng có mục đích để sửa các bài kiểm tra không ổn định và tìm phần kiểm thử còn thiếu hiện là người đóng góp số 2 và số 3 cho kho ClickHouse.

Một gia đình tác nhân riêng biệt xử lý các hoạt động vận hành, và đội nhóm sử dụng Claude Code để xây dựng và lặp lại trên chính các tác nhân đó.

Một mẫu hình nhất quán khác là các startup này không chỉ sử dụng các vòng lặp agentic trong Claude Code để tăng tốc nỗ lực phát triển, mà còn tạo ra các tác nhân để tăng tốc các quy trình lặp lại thường nhàm chán.

Đây thường là những công việc thường nhật để có thể tập trung nhiều hơn vào lợi thế cạnh tranh, quan hệ khách hàng và tăng trưởng doanh thu. Một trong những quy trình [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) nhất chúng tôi thấy được tăng tốc bởi Claude là phân tích dữ liệu tự phục vụ.

Gần như mọi công ty trong số này đều có quy trình để đưa ra quyết định nhanh với dữ liệu mới, kể cả dữ liệu phi cấu trúc – nhiên liệu cho sự xoay chuyển chiến lược thiết yếu trong vòng đời của một startup.

Ví dụ, Clay đã xây dựng một tác nhân phân tích nội bộ và Heidi sử dụng Claude Code để phân loại phản hồi của khách hàng và nhân viên y tế cùng với dữ liệu sử dụng để nổi bật các tín hiệu quan trọng cho insight sản phẩm.

Cả ClickHouse và Omni đều có sản phẩm tích hợp loại phân tích dữ liệu AI này bên trong, tất cả đều được vận hành bởi Claude.

image: https://nhavan.org/anh/van/nguyen-tac-claude-02.jpg

Các ví dụ khác bao gồm tóm tắt hàng nghìn tài liệu pháp lý với các subagent (Crosby), quét dữ liệu yêu cầu để gắn cờ các bất thường trên các cơ sở (Commure), và liên tục khai thác dữ liệu tài chính [bệnh viện](https://nhavan.vn/bai-viet/tho-lo-bac-si) để tìm dấu hiệu cảnh báo mà không một đội phân tích nào có thể phát hiện kịp thời (Translucent).

_Các quy trình động (dynamic workflows) có thể được dùng để triển khai nhiều subagent phân tích lượng lớn dữ liệu song song hoặc tiến hành đánh giá đối nghịch về công việc của một tác nhân khác. Khi sử dụng mô hình như Claude Opus hay Claude Fable, hãy nói triển khai nhiều subagent song song hoặc dùng một quy trình._

## Sáu mẫu quy trình

1. Phân loại và hành động (Classify and act): Phân loại tác vụ rồi định tuyến đến tác nhân phù hợp.

2. Triển khai và tổng hợp (Fanout and synthesize): Triển khai song song rồi hợp nhất kết quả.

3. Xác minh đối nghịch (Adversarial verification): Một tác nhân làm, tác nhân khác kiểm chứng.

4. Tạo và lọc (Generate and filter): Tạo nhiều ý tưởng, lọc theo tiêu chí.

5. Giải đấu (Tournament): Nhiều phương án cạnh tranh, hội đồng phán xét chọn người thắng.

6. Lặp đến khi hoàn thành (Loop Until Done): Lặp lại cho đến khi điều kiện dừng được thỏa mãn.

image: https://nhavan.org/anh/van/nguyen-tac-claude-04.jpg

Tóm lại:

– Thiết lập Code Review (bản xem trước nghiên cứu) trên một kho lưu trữ để có lượt đánh giá tự động trên các pull request.

– Làm Claude Tag (phiên bản thử nghiệm công khai) trở thành một phần trong phản hồi trực ứng cứu và phân loại lỗi CI/CD của bạn.

– Quy trình động có thể được dùng để triển khai nhiều subagent phân tích lượng lớn dữ liệu song song hoặc tiến hành đánh giá đối nghịch về công việc của một tác nhân khác.

## Nguyên tắc 03 – Tin tưởng nhưng kiểm chứng

_Bạn không thể tự động hóa một quy trình nếu không có phương tiện đáng tin cậy để giám sát và xác minh kết quả._

Quy tắc này là hệ quả tất yếu của Quy tắc 2: Tự động hóa công việc nhàm chán. Bạn không thể tự động hóa một quy trình nếu không có phương tiện đáng tin cậy để giám sát và xác minh kết quả.

Dan Shiebler, đồng sáng lập Artemis Security, cho biết tốc độ triển khai tăng cao của họ chỉ hoạt động được _… vì chúng tôi đã đầu tư sâu vào hạ tầng kiểm thử, tổ chức cơ sở mã và các hệ thống tri thức đội nhóm cho phép tác nhân triển khai từ đầu đến cuối. Đây là bánh đà chúng tôi đã xây dựng với Claude: Cấu trúc cơ sở mã, cơ sở tri thức và đội nhóm đúng cách, và mỗi đóng góp sẽ nhân lên._

Victor Hunt, đồng sáng lập kiêm Giám đốc điều hành của Zingage, nói: _Ban đầu chúng tôi trao cho Claude toàn quyền tự trị và nó đã làm đúng những gì AI thường làm. Nó triển khai mã nghe có vẻ hợp lý rất nhanh. Vấn đề là nó dần lệch khỏi kiến trúc của chúng tôi theo những cách trông đúng nhưng lại sai. Vì vậy chúng tôi… đã ghi lại mọi bất biến. Cách chúng tôi đặt vấn đề. Những gì phải đúng bất kể thế nào. Cách chứng minh điều gì đó hoạt động thay vì tin tưởng vào một câu trả lời tự tin. 567 dòng về cách đội nhóm này tư duy._

_Đặt những gì không thể thay đổi vào CLAUDE. md ở gốc của kho lưu trữ. Claude đọc nó vào đầu mỗi phiên, vì vậy các quy tắc kiến trúc, ranh giới bảo mật và những điều không thể thỏa hiệp sẽ theo kèm mỗi phiên làm việc._

Phải nói rõ, không có startup nào trong số này để các tác nhân hợp nhất vào nhánh chính và hy vọng mọi thứ ổn. Nhiều trong số họ hoạt động trong các ngành được quản lý chặt chẽ và đòi hỏi các khung quản trị mạnh mẽ. Cainex là một ví dụ minh họa đặc biệt về việc kết [hợp tác](https://nhavan.vn/bai-viet/vong-tron-hop-tac) nhân với các kiểm tra xác định để đọc hồ sơ bệnh án và tạo mã hướng dẫn thanh toán viện phí bệnh viện.

Uriah Israel, đồng sáng lập kiêm Giám đốc công nghệ của Cainex, nói: _Trong mã hóa y tế, một mã sai không phải là lỗi đánh máy. Đó là một sự kiện thanh toán và tuân thủ. Thực tế đó chi phối cách chúng tôi xây dựng._

_Đây là vòng lặp Claude Code chạy cho chúng tôi. Chúng tôi xử lý một lô bằng tác nhân, và những người kiểm toán của chúng tôi xem xét kết quả trong một ứng dụng nội bộ. Họ không chỉ nhìn thấy các mã. Họ nhìn thấy lý luận của mô hình, và họ bình luận về cả hai… Mọi thứ đều được phiên bản hóa và có thể kiểm tra,_ ông chia sẻ.

_Sau đó Claude Code tiếp quản. Nó đọc các dự đoán ban đầu, cùng với mọi sửa đổi và bình luận, trực tiếp từ cơ sở dữ liệu. Mỗi sửa đổi được gắn thẻ theo loại mã liên quan, vì vậy Claude Code biết liệu nó đang xem xét vấn đề chẩn đoán, vấn đề thủ thuật hay danh mục khác, và nó có thể đi thẳng đến hướng dẫn chi phối loại mã cụ thể đó._

_Từ đó, nó tìm phần trong hướng dẫn của tác nhân đã tạo ra lỗi và sửa đổi nó, hoặc viết hướng dẫn mới khi trường hợp thực sự mới. Mọi thay đổi đều được thực hiện theo một bộ hướng dẫn được phiên bản hóa và kiểm tra trên các hồ sơ bị lỗi. Quy tắc chúng tôi thực thi: Sửa nguyên tắc, không sửa ví dụ._

_Sau đó là kiểm tra ngược. Một hồ sơ có thể có nhiều hơn một mã hóa chấp nhận được, vì vậy không phải là so khớp chuỗi. Việc kiểm tra kết hợp so khớp ngữ nghĩa với các bộ được chấp nhận của chúng tôi cùng một mô hình đánh giá đặt câu hỏi: Đây có phải là lỗi thực sự hay chỉ là con đường hợp lệ khác không? và Claude Code thêm các so sánh của riêng mình._

_Nó chạy thay đổi ứng viên trên một bộ vàng cộng với các mẫu ngẫu nhiên và nổi bật bất kỳ sự hồi quy nào trước khi bất cứ điều gì được triển khai. Những gì trả về là một danh sách ngắn: Các chỉnh sửa được đề xuất, các hồ sơ không thể giải quyết được và các câu hỏi muốn được trả lời. Các kỹ sư dành thời gian của họ cho các trường hợp thực sự khó thay vì 80% phần việc mang tính cơ học._

Có nhiều bài học tổng quát mà các nhà sáng lập có thể rút ra từ quy trình đặc thù thanh toán chăm sóc sức khỏe này.

Ví dụ, Cainex sử dụng các chuyên gia chuyên môn để thường xuyên xem xét và hướng dẫn lý luận của Claude, và đảm bảo hướng dẫn đó trở thành một phần của vòng lặp tự cải thiện. Tuy nhiên, những chuyên gia đó không có mặt để sửa từng ví dụ một – hướng dẫn của họ được sử dụng như một phần của vòng lặp tự cải thiện.

Như Uriah nói: _Sửa nguyên tắc, không sửa ví dụ._

_Vòng lặp là các tác nhân lặp lại các chu kỳ làm việc cho đến khi điều kiện dừng được đáp ứng. Chúng có thể là cách hiệu quả để sử dụng Claude Code cho các công việc tự trị hơn hoặc dài hạn hơn. Bạn có thể dùng skill để xác định tiêu chí tác nhân cần đáp ứng (càng được xác định rõ ràng càng tốt) và để tác nhân lặp đến khi đạt mục tiêu. Ví dụ, nhiều tổ chức tạo các tác nhân sửa bài kiểm tra không ổn định hoặc vòng lặp, vì điều kiện dừng rõ ràng và khép kín: Tác nhân có thể tự xác minh sửa chữa của mình bằng cách chạy lại bài kiểm tra cho đến khi nó qua._

Bài học còn lại là sự cẩn thận trong việc duy trì một _bộ vàng_ đánh giá mạnh mẽ – tức một nhóm cặp [câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi) – câu trả lời đã được xác minh mà đội nhóm sử dụng để kiểm chứng độ chính xác của tác nhân. Mọi startup nên duy trì nhiều bộ đánh giá cho các trường hợp sử dụng chính và cập nhật chúng thường xuyên để có thể ngăn chặn sự trôi dạt và đánh giá các mô hình trong tương lai.

image: https://nhavan.org/anh/van/nguyen-tac-claude-03.jpg

Alex Mashrabov, đồng sáng lập kiêm Giám đốc điều hành của Higgsfield, nói: _Claude Code cũng đã thay đổi cách chúng tôi quản lý vận tốc mô hình. Các mô hình video và hình ảnh mới xuất hiện liên tục. Mỗi mô hình đòi hỏi các skill mới, đánh giá mới, logic định tuyến mới và kiểm thử sản xuất trước khi triển khai. Claude Code đã rút ngắn chu kỳ đó từ vài ngày xuống vài giờ, cho phép chúng tôi xác định vấn đề trong sản xuất và triển khai bản sửa lỗi trong cùng một phiên… Khi bạn đang cạnh tranh với các công ty có nhân sự gấp 10 lần, loại đòn bẩy đó thay đổi tất cả._

_Các tác nhân AI không có tính xác định, nhưng nhiều công việc được quản lý chặt chẽ đòi hỏi các quy trình được thực hiện theo cùng một cách mỗi lần. Claude Code có các tính năng có thể giúp kết hợp trí thông minh tiên tiến với các quy trình xác định._

_Hook là các lệnh do người dùng định nghĩa, kích hoạt tại các điểm cố định trong vòng đời của Claude Code và có thể phục vụ như các cổng cứng. Chúng thực thi mỗi lần bất kể mô hình quyết định gì. Ví dụ, chúng có thể được dùng để chặn một lần ghi không qua kiểm tra lint, yêu cầu bài kiểm tra qua trước khi commit, hoặc loại bỏ bí mật trước khi bất cứ điều gì rời khỏi sandbox._

_Quy trình động (dynamic workflows) điều phối các subagent với trình tự xác định, cửa sổ ngữ cảnh riêng biệt và mục tiêu tập trung. Lệnh /goal hữu ích cho các tác vụ phức tạp dài hạn nơi Claude có thể kết thúc công việc sớm, ưu tiên kết quả của chính mình khi đánh giá và lệch khỏi mục tiêu ban đầu._

Tóm lại:

– Đặt những gì không thể thay đổi vào CLAUDE. md ở gốc của kho lưu trữ.

– Sử dụng vòng lặp – các tác nhân lặp lại các chu kỳ làm việc cho đến khi điều kiện dừng được đáp ứng – cho các công việc tự trị hơn hoặc dài hạn hơn.

– Thiết lập quy trình tạo và duy trì đánh giá tác nhân.

– Hook là các lệnh do người dùng định nghĩa, kích hoạt tại các điểm cố định trong vòng đời của Claude Code và có thể phục vụ như các cổng cứng. Sử dụng những thứ này khi các thành phần của công việc cần có tính xác định.

## Nguyên tắc 04 – Xây dựng để xây dựng lại

_Khả năng của mô hình liên tục thay đổi bên dưới các đội nhóm này, nên rất ít thứ được coi là vĩnh viễn._

Nhiều startup thuần AI này đang trong trạng thái tái phát minh liên tục.

AI thường nằm ở trung tâm của cả những gì họ đang xây dựng lẫn cách họ xây dựng. Vì khả năng mô hình liên tục phát triển, những tính năng đột phá và hạ tầng quan trọng bị loại bỏ ngay khi chúng trở thành chi phí chìm. Nhiều tổ chức này xem việc xây dựng lại liên tục là một phần lợi thế cạnh tranh của họ.

Kareem nói: _Những gì chúng tôi làm tại Clay là bạn xây dựng nó rồi bạn xây dựng lại, rồi xây dựng lại. Và đến lần thứ tư bạn xây dựng nó, bạn đã biết mọi thứ cần thiết và làm đúng. Vì vậy chúng tôi không nhất thiết vứt bỏ mọi thứ. Chúng tôi chỉ xây dựng lại, và lần này với sự rõ ràng hơn._

Tanay của Commure nói: _Một lần xây dựng lại chưa xong khi con đường mới được triển khai. Nó xong khi con đường cũ đã biến mất. Việc dọn dẹp luôn thua trong cuộc chiến ưu tiên hóa trước đây: Nó nhàm chán và không triển khai tính năng nào. Bây giờ một trong các kỹ sư của Commure chỉ cần gọi một Claude skill theo kiểu với mỗi feature flag đã được phát hành cho tất cả mọi người, hãy mở một pull request xóa nó và mã liên quan, rồi kỹ sư xem xét những gì trả về. Các cuộc di cư trước đây tốn nhiều chu kỳ phát triển giờ chỉ là một kế hoạch và một lần triển khai song song, hoàn thành trong vài giờ._

_Sử dụng git worktree để chạy một lần xây dựng lại trong một bản sao tách biệt của kho lưu trữ trong khi phiên bản hiện tại vẫn không bị ảnh hưởng. Claude Code có thể thiết lập cho bạn – bạn có phiên bản 2 chạy song song với phiên bản 1, chạy đánh giá trên cả hai và chỉ hợp nhất khi phiên bản mới thắng. Đây là điều làm cho xây dựng bốn lần trở nên rẻ._

Kareem cũng mô tả một phần hào lũy của Clay là khả năng liên tục xây dựng lại, phát triển và tạo ra các vòng lặp tự cải thiện.

_Tôi nghĩ hào lũy của bất kỳ công ty nào hiện nay là cần phải tự cải thiện. Clay là một cỗ máy doanh thu tự học. Càng sử dụng nhiều, chúng tôi càng biết khách hàng tốt nhất của bạn là ai, bạn nên nói gì, điều gì đã hiệu quả, điều gì chưa và điều đó đang thay đổi theo thời gian. Cuộc đua thực sự là, ai có thể đến được phân phối nhanh nhất… để bạn có thể giúp từng khách hàng để bạn có thể tự cải thiện._

Niko Grupen, Trưởng bộ phận AI Ứng dụng của Harvey, tại sự kiện Code with Claude tháng 5 năm 2026, đã chia sẻ về cách mỗi làn sóng khả năng mô hình mới – lý luận nổi trội, tự động hóa agentic, lập kế hoạch và điều phối – đều đòi hỏi tái kiến trúc hoàn toàn nền tảng.

_Nếu bạn hỏi tôi sáu tháng trước kiến trúc của chúng tôi trông như thế nào, tôi sẽ đưa ra câu trả lời về cơ bản khác với những gì nó trông như thế nào hôm nay. Nếu chúng tôi không sẵn sàng nói Này, chúng ta cần bỏ cái này và chuyển sang thuần tác nhân, chúng tôi đơn giản là không thể có những khả năng này trong nền tảng của mình ngay bây giờ,_ ông nói.

_Với những lần viết lại không nhỏ, hãy khởi động Claude Code ở chế độ lập kế hoạch ( – – plan hoặc nhấn Shift + Tab). Claude sẽ khám phá cơ sở mã và đề xuất cách tiếp cận xây dựng lại trước khi viết bất kỳ mã nào – bạn phê duyệt hoặc điều chỉnh hướng. Đây là nơi rẻ nhất để phát hiện một lần xây dựng lại sắp lệch khỏi kiến trúc của bạn._

Tóm lại:

– Sử dụng git worktree để chạy một lần xây dựng lại trong một bản sao tách biệt của kho lưu trữ trong khi phiên bản hiện tại vẫn không bị ảnh hưởng. Đây là điều làm cho xây dựng bốn lần trở nên rẻ.

– Với những lần viết lại không nhỏ, hãy khởi động Claude Code ở chế độ lập kế hoạch (/plan hoặc nhấn Shift + Tab). Claude sẽ [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu) cơ sở mã và đề xuất cách tiếp cận xây dựng lại trước khi viết bất kỳ mã nào – bạn phê duyệt hoặc điều chỉnh hướng. Đây là nơi rẻ nhất để phát hiện một lần xây dựng lại sắp lệch khỏi kiến trúc của bạn.

## Nguyên tắc 05 – Nguyên mẫu, dùng thử nội bộ, đưa vào sản xuất

_Xây dựng với AI giúp những startup này tạo ra sản phẩm đột phá với AI – bánh đà nằm ở trung tâm quy trình của họ._

Nhiều startup này có một bánh đà chính ở trung tâm quy trình phát triển của họ: Xây dựng với AI giúp họ tạo ra sản phẩm đột phá với AI.

Khi các nhà phát triển nâng cao các phương pháp lập trình agentic, họ có sự [nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) sâu hơn về khả năng của mô hình và insight về cách thiết kế harness (bộ khung khai thác) phát triển ở ranh giới tiên phong. Họ có thể dùng nguồn cảm hứng này trong các tác nhân và sản phẩm của chính mình.

Chris của Omni nói: _Chúng tôi lấy cảm hứng từ cách tiếp cận tệp so với nhúng vector của Anthropic, điều này đã cho chúng tôi dũng cảm giữ mọi thứ đơn giản trong sản phẩm của chính mình. Chúng tôi đã tránh được rất nhiều sự phức tạp đến từ một pipeline RAG (Retrieval – Augmented Generation – Tạo sinh tăng cường bằng truy xuất). Chúng tôi cũng thấy cách harness của Claude Code cho phép người dùng làm mọi thứ song song và đã điều chỉnh một số khái niệm đó vào giao diện người dùng của chúng tôi._

Điều này cũng giúp họ duy trì sự nhạy cảm với hiệu suất sản phẩm của chính mình.

Mukund của Emergent cho biết: _Vì ứng dụng của chúng tôi cũng sử dụng các mô hình Anthropic đằng sau, nếu chúng tôi thấy một hành vi trên sản phẩm của mình… chúng tôi có thể nhanh chóng gỡ lỗi cục bộ qua Claude Code để xác định đó là hành vi mô hình hay vấn đề harness. Điều này đã giúp cải thiện đáng kể chu kỳ phân loại lỗi của chúng tôi._

Mẫu hình chúng tôi nghe đi nghe lại là: Xây dựng tác nhân nội bộ bằng Claude Code, sử dụng nội bộ (dogfood – dùng thử sản phẩm của chính mình), và tùy thuộc vào phản hồi, nâng cấp thành sản phẩm hướng đến khách hàng thường sử dụng Claude API, SDK hay Claude Managed Agents.

Alexey của ClickHouse chia sẻ: _Chúng tôi đã xây dựng các tác nhân AI của riêng mình (trong sản phẩm) mà các đội nhóm tương tác trực tiếp, bao gồm một tác nhân trong bảng điều khiển SQL và một tác nhân SRE (Kỹ sư Độ tin cậy website) AI. Chúng tôi dùng Claude Code để xây dựng và lặp lại trên các tác nhân này. Bộ công cụ vận hành trải nghiệm AI của khách hàng chúng tôi, một phần được xây dựng bằng AI._

image: https://nhavan.org/anh/bia/0001-0912.jpg