---
pubDatetime: 2025-08-29T10:10:00Z
title: Bảo mật Signal, WhatsApp, Telegram và iMessage
description: So sánh bảo mật tin nhắn trên Signal, WhatsApp, Telegram và iMessage. Xem khi nào tin được mã hóa đầu cuối và cách kiểm tra bản sao lưu trước khi đổi máy.
image: https://nhavan.org/anh/van/mat-ma-hoc-36.jpg
tags:
  - bao mat
  - mat ma hoc
  - khoa hoc mat ma
  - signal
  - whatsapp
  - telegram
  - imessage
  - ma hoa dau cuoi
  - so sanh ung dung
  - signal protocol
  - metadata
  - kien truc bao mat
  - pqxdh
  - forward secrecy
  - sealed sender
  - nguyen dan nguyen
  - nghien cuu bao mat
  - nhan tin bao mat
  - bao mat ban sao luu
  - thiet bi lien ket
  - quyen rieng tu tin nhan
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Khi đổi điện thoại, liệu bạn còn đọc được tin cũ? Câu trả lời phụ thuộc vào cách ứng dụng quản lý thiết bị và bản sao lưu, chứ không chỉ vào dòng chữ đã mã hóa trên màn hình._

Khi so sánh, hãy chọn cùng một tình huống. Ví dụ, nếu bạn chuyển sang điện thoại mới và vẫn giữ số cũ, ứng dụng nào cần bản sao lưu, ứng dụng nào đồng bộ lịch sử và cuộc trò chuyện nào chỉ còn trên máy cũ?

Trò chuyện thông thường có được mã hóa đầu cuối theo mặc định không? Khi thêm một thiết bị, những tin nhắn nào có thể xuất hiện trên đó? Nếu mất máy, ai có thể khôi phục bản sao lưu?

Signal và WhatsApp dùng mã hóa đầu cuối theo mặc định cho tin nhắn cá nhân giữa người dùng. Với Telegram, phải phân biệt cuộc trò chuyện đám mây với chế độ _Secret Chat_ giữa hai người.

Trên thiết bị Apple, iMessage khác với SMS. Khi xem xét khả năng khôi phục tin nhắn, ta còn phải kiểm tra cách đặt cấu hình iCloud và chế độ bảo vệ dữ liệu.

Bởi vậy, hai ứng dụng cùng quảng bá mã hóa đầu cuối vẫn có thể khác nhau đáng kể về [siêu dữ liệu](https://nhavan.vn/bai-viet/bao-mat-sieu-du-lieu), thiết bị liên kết và bản sao lưu.

image: https://nhavan.org/anh/van/mat-ma-hoc-36.jpg

| Ứng dụng | Khi nhắn riêng | Điều cần xem khi đổi máy |
|---|---|---|
| Signal | Mã hóa đầu cuối mặc định | Có bản sao lưu an toàn và khóa khôi phục hay chưa |
| WhatsApp | Mã hóa đầu cuối mặc định cho tin cá nhân | Bản sao lưu có bật mã hóa đầu cuối không |
| Telegram | Chỉ Secret Chat dùng mã hóa đầu cuối cho tin nhắn riêng | Secret Chat gắn với thiết bị tạo cuộc trò chuyện |
| iMessage | Mã hóa đầu cuối giữa các thiết bị dùng iMessage | Kiểm tra Tin nhắn trong iCloud và cách bảo vệ bản sao lưu |

Bảng này nói về tin nhắn cá nhân giữa người dùng. Khi liên hệ với doanh nghiệp hoặc dùng dịch vụ tự động, bạn còn cần biết ai có quyền đọc và lưu tin ở phía nhận.

Nếu sắp đổi điện thoại, hãy xem cột cuối trước khi xóa máy cũ. Có ứng dụng cho phép tiếp tục nhận tin mới ngay cả khi bạn không còn cách nào khôi phục tin cũ.

Nếu dùng chung máy tính, câu hỏi đầu tiên lại là máy nào vẫn đăng nhập và có thể hiện nội dung thông báo.

## Signal bảo vệ nội dung và thông tin người gửi ra sao?

Nếu phải chọn ra một vị vua không ngai trong thế giới của các ứng dụng nhắn tin bảo mật, thì Signal chắc chắn là cái tên duy nhất xứng đáng.

Khác biệt hoàn toàn với phần còn lại của thế giới công nghệ, Signal là ứng dụng duy nhất được thai nghén và thiết kế ngay từ những dòng code đầu tiên với một triết lý duy nhất: Bảo mật và quyền riêng tư là ưu tiên sống còn, chứ tuyệt đối không phải là một tính năng được chắp vá thêm vào sau này.

image: https://nhavan.org/anh/van/nhan-tin-bao-mat-02.jpg

Việc thấu hiểu kiến trúc của Signal ở mức độ sâu sắc nhất chính là điều kiện tiên quyết và là hệ quy chiếu chuẩn mực để chúng ta có thể đánh giá một cách công bằng và chính xác các ứng dụng đối thủ khác.

Phần tiếp theo sẽ đi sâu vào phân tích kiến trúc kỹ thuật không khoan nhượng của Signal, nơi mọi giao tiếp đều bị khóa chặt, mọi dòng mã đều phơi bày dưới ánh sáng mặt trời, và mọi siêu dữ liệu đều bị giấu kín.

Hơn thế nữa, chúng ta sẽ xem xét mô hình kinh doanh phi lợi nhuận của tổ chức đứng sau nó, minh chứng cho việc khi không bị chi phối bởi áp lực doanh thu quảng cáo, một ứng dụng có thể trở nên an toàn đến mức nào đối với người sử dụng.

### Kiến trúc kỹ thuật không thỏa hiệp và sự minh bạch của mã nguồn mở

Ứng dụng Signal tự hào khi nó là nền tảng thực hiện việc triển khai đầy đủ, trọn vẹn và mang tính nguyên bản nhất của kiến trúc Signal Protocol, bao trọn toàn bộ các thành phần công nghệ tối tân nhất: Thuật toán X3DH phục vụ cho quá trình thiết lập phiên liên lạc bất đồng bộ, thuật toán Double Ratchet phụ trách mã hóa riêng biệt cho từng tin nhắn, kiến trúc Sesame lo việc [quản lý phiên](https://nhavan.vn/bai-viet/thuat-toan-sesame) đồng bộ trên đa thiết bị và đặc biệt, kể từ cột mốc tháng chín năm 2023, nền tảng PQXDH đã được tích hợp để giương cao tấm khiên bảo vệ hậu lượng tử cho toàn bộ các phiên làm việc mới được khởi tạo.

Một quy tắc bất di bất dịch của hệ thống là: Mỗi một tin nhắn văn bản, một cuộc gọi thoại, một cuộc gọi video hay một tệp tin đính kèm đều bắt buộc phải được mã hóa đầu cuối một cách mặc định, hệ thống không chấp nhận bất kỳ một trường hợp ngoại lệ nào và cũng hoàn toàn không cung cấp tùy chọn nào để người dùng có thể vô hiệu hóa lớp bảo vệ này.

Khác biệt với các đối thủ, Signal không hề có các chế độ nửa vời như _chế độ bí mật_ hay _cuộc trò chuyện riêng tư_ – bởi vì toàn bộ không gian của Signal luôn luôn là bí mật theo mặc định.

Signal công bố mã nguồn của ứng dụng và phần mềm máy chủ để người khác có thể xem xét. Việc công bố giúp các nhà nghiên cứu kiểm tra cách triển khai. Nó không tự xác nhận phiên bản nào đang chạy trên một máy chủ cụ thể.

Quyết định dũng cảm này cho phép toàn bộ cộng đồng chuyên gia mật mã học toàn cầu có quyền được truy cập kiểm tra, tiến hành phân tích và đào bới để tìm kiếm mọi điểm yếu có thể tồn tại trong quá trình triển khai thực tế, chứ không chỉ là đánh giá trên các bản đặc tả lý thuyết suông.

Bên cạnh đó, tổ chức Signal Foundation còn thường xuyên chủ động thuê các công ty an ninh mạng danh tiếng như Cure53 và TrailOfBits để thực hiện các cuộc kiểm toán bảo mật độc lập định kỳ và sau đó công bố toàn văn kết quả cho công chúng.

Chính chuỗi hành động này đã đặt Signal lên một đẳng cấp hoàn toàn khác biệt về tính minh bạch so với các ứng dụng sử dụng nguồn đóng mờ ám.

Nhiều kỹ sư phần mềm phản biện rằng việc mở hoàn toàn mã nguồn máy chủ sẽ tiếp tay cho tin tặc dễ dàng tìm ra lỗ hổng để tấn công hạ tầng.

Tuy nhiên, giới bảo mật học lại có quan điểm trái ngược: Khi hàng vạn con mắt của các chuyên gia toàn cầu cùng săm soi vào một đoạn mã, các lỗ hổng sẽ nhanh chóng được phát hiện và vá lại trước khi tin tặc kịp lợi dụng, tạo ra một sự an toàn từ đám đông vững chắc hơn bất kỳ hệ thống đóng kín nào.

Signal vẫn yêu cầu số điện thoại khi đăng ký. Nhưng cung cấp số cho dịch vụ và để người đang trò chuyện nhìn thấy số của bạn là hai việc khác nhau.

Bạn có thể chia sẻ tên người dùng để người khác bắt đầu cuộc trò chuyện mà không phải đưa cho họ số điện thoại của mình.

Trong phần quyền riêng tư, hãy xem riêng hai lựa chọn. Ai có thể nhìn thấy số điện thoại và ai có thể tìm bạn bằng số ấy? Việc đổi cài đặt không xóa số đã có trong danh bạ của người khác.

Một tính năng xuất sắc khác là _Số an toàn_ – Safety Number, cung cấp cơ chế cho phép hai người dùng có thể tự mình xác minh khóa định danh của đối phương bằng cách so sánh một chuỗi số dài 60 chữ số thông qua các kênh ngoài băng tần – chẳng hạn như gặp gỡ trực tiếp hoặc xác minh qua điện thoại.

Đây là một lớp phòng thủ chủ động chống lại kỹ thuật tấn công người đứng giữa: Nếu có bất kỳ thế lực nào đang cố tình can thiệp vào quá trình trao đổi khóa, chuỗi Số an toàn sẽ lập tức không khớp nhau và người dùng sẽ phát hiện ra sự bất thường ngay lập tức.

Ứng dụng Signal cũng sẽ tự động phát đi thông báo khi Số an toàn có sự thay đổi – tức là khi người dùng vừa tiến hành cài đặt lại ứng dụng hay vừa thêm một thiết bị mới vào tài khoản – giúp cho việc phát hiện các hành vi thay đổi khóa đáng ngờ diễn ra một cách kịp thời.

### Mô hình kinh doanh phi lợi nhuận và nguyên tắc tối giản dữ liệu

Tổ chức Signal Foundation mang một tư cách pháp nhân là tổ chức phi lợi nhuận và nguồn kinh phí hoạt động của họ hoàn toàn dựa vào các khoản tiền quyên góp tự nguyện từ cộng đồng.

Việc họ không có mô hình kinh doanh dựa vào quảng cáo hay hành vi buôn bán dữ liệu người dùng là một lợi thế vô giá – điều này giúp loại bỏ triệt để toàn bộ các động lực kinh tế có thể xúi giục họ thực hiện việc thu thập hay khai thác dữ liệu đời tư của người dùng.

Signal công bố chính sách hạn chế những dữ liệu được giữ trên máy chủ. Khi đánh giá một tính năng, cần phân biệt dữ liệu dịch vụ cần để chuyển tin với lịch sử trò chuyện nằm trên máy của người dùng.

Với tùy chọn Signal Secure Backups, người dùng có thể tạo bản sao lưu mã hóa đầu cuối. Muốn khôi phục từ bản sao này, bạn cần khóa khôi phục do thiết bị tạo. Signal không giữ hộ khóa đó.

Hẹn giờ xóa tin là một chức năng khác. Nó giúp giới hạn thời gian tin còn hiện trong cuộc trò chuyện nhưng không ngăn người nhận chụp lại nội dung.

_Sealed Sender_ nhằm giảm thông tin về người gửi mà máy chủ cần biết khi giao tin. Tính năng này không đặt giờ xóa tin và cũng không thay thế bản sao lưu.

## WhatsApp có an toàn không khi sao lưu trò chuyện?

Tin nhắn cá nhân trên đường truyền và bản sao lưu là hai đối tượng cần kiểm tra riêng. Với WhatsApp, hãy xem tùy chọn mã hóa đầu cuối cho bản sao lưu trong phần cài đặt trò chuyện thay vì suy từ biểu tượng khóa trong một cuộc hội thoại.

Hãy lấy ví dụ một gia đình có người dùng iPhone, người dùng điện thoại Android. Cả nhà nhắn tin qua WhatsApp nhưng mỗi người có thể đang lưu lịch sử trò chuyện theo một cách khác nhau.

Tin đi từ máy này sang máy kia được mã hóa đầu cuối. Sau khi tin đã đến nơi, ứng dụng trên mỗi máy lại xử lý việc lưu và khôi phục theo cài đặt của chính người dùng máy đó.

Vì thế, khi giúp người thân đổi máy, bạn cần xem ba chỗ riêng biệt là thông tin liên hệ, danh sách thiết bị liên kết và cài đặt sao lưu.

Ngoài nội dung, dịch vụ còn cần dữ liệu để vận hành tài khoản và chuyển tin. Phần dưới đây sẽ phân biệt những thông tin ấy với chính lời nhắn của người gửi.

### Khác biệt trong triển khai và những điểm mù của người dùng phổ thông

Vào năm 2016, nền tảng WhatsApp đã có một quyết định hợp tác trực tiếp với tổ chức Open Whisper Systems – chính là tổ chức tiền thân của Signal Foundation hiện nay – để thực hiện quá trình tích hợp giao thức Signal Protocol vào sâu bên trong ứng dụng.

Đánh giá một cách khách quan về mặt kỹ thuật mật mã cốt lõi, quá trình triển khai của WhatsApp bám rất sát và cực kỳ trung thành với các bản đặc tả kỹ thuật: Hệ thống sử dụng X3DH để thiết lập các phiên làm việc ban đầu, sử dụng Double Ratchet để mã hóa riêng rẽ cho từng tin nhắn, và áp dụng chung một cấu trúc khóa định danh cùng với hệ thống khóa tiền.

image: https://nhavan.org/anh/van/nhan-tin-bao-mat-01.jpg

Điều này mang lại một cam kết vững chắc rằng phần nội dung của các tin nhắn thực sự đã được ứng dụng mã hóa đầu cuối hoàn hảo, và cả WhatsApp – cũng như công ty mẹ Meta – đều hoàn toàn không có khả năng đọc được nội dung tin nhắn của người dùng trong các điều kiện vận hành bình thường.

Tuy nhiên, cấu trúc triển khai của WhatsApp lại bộc lộ ba điểm khác biệt vô cùng quan trọng khi đặt lên bàn cân so sánh với Signal.

Khác biệt thứ nhất, mã nguồn của ứng dụng client WhatsApp là một khối mã nguồn đóng kín hoàn toàn – hệ quả là cộng đồng bảo mật thế giới không thể nào xác minh một cách độc lập rằng phần mềm đang chạy thực sự trên thiết bị điện thoại của người dùng có đang được triển khai đúng y hệt như những gì mà tài liệu kỹ thuật đã mô tả hay không.

Mặc dù WhatsApp đã có nỗ lực công bố một tài liệu mang tên _Security Whitepaper_ nhằm mô tả về mặt kiến trúc, nhưng một cuốn sách trắng kỹ thuật thì mãi mãi không bao giờ có thể mang giá trị tương đương với một bộ mã nguồn mở.

Lịch sử an ninh mạng đã chứng kiến rất nhiều lần các ứng dụng lớn tự tin đưa ra những tuyên bố đanh thép về khả năng mã hóa trong các tài liệu, nhưng rồi thực tế triển khai lại lộ ra đầy rẫy các điểm yếu – và đáng buồn là, đối với WhatsApp, người ta hoàn toàn không có cách nào tiếp cận độc lập để kiểm tra tính xác thực của những lời hứa đó.

Một số chuyên gia kinh tế cho rằng việc đóng mã nguồn là cần thiết để bảo vệ tài sản sở hữu trí tuệ của Meta trước các đối thủ cạnh tranh. Dù luận điểm này hợp lý về mặt kinh doanh, nhưng nó lại tước đi quyền được biết của người dùng về những gì phần mềm đang thực sự làm với dữ liệu của họ.

Khác biệt thứ hai nằm ở tính năng _xác minh số an toàn_ bên trong ứng dụng WhatsApp – được họ đặt tên là tính năng _Mã an toàn_ – Security Code – lại được thiết kế một cách ít nổi bật hơn rất nhiều và cực kỳ hiếm khi được nhóm người dùng phổ thông chú ý tới nếu so sánh với tính năng tương đương đang có mặt trên Signal.

Mặc dù ứng dụng WhatsApp có tích hợp cơ chế thông báo cho người dùng biết khi nào mã an toàn có sự thay đổi, nhưng tính năng thông báo này lại bị hệ thống mặc định tắt đi, và nó yêu cầu người dùng phải chủ động tự mày mò trong phần cài đặt để bật lên.

Khi cần xác nhận một liên hệ, hai người có thể đối chiếu mã bảo mật qua một kênh mà họ tin cậy. Cách này đặc biệt hữu ích khi một người vừa đổi máy và người kia nhận được một yêu cầu bất thường.

Từ năm 2021, WhatsApp cung cấp tùy chọn mã hóa đầu cuối cho bản sao lưu trên Google Drive hoặc iCloud. Hãy kiểm tra trạng thái của chính bản sao lưu trong phần cài đặt trò chuyện.

Nếu bạn chỉ nhìn thông báo mã hóa trong cửa sổ trò chuyện, bạn mới biết cách tin được bảo vệ khi hai người trao đổi. Thông báo ấy không trả lời câu hỏi ai có thể khôi phục lịch sử tin từ đám mây.

### WhatsApp thu thập những dữ liệu nào ngoài nội dung tin?

Muốn so sánh WhatsApp với Signal, hãy thử tách một bức ảnh bạn gửi thành hai câu hỏi. Ai có thể xem ảnh? Dịch vụ biết gì về chiếc điện thoại đã gửi ảnh?

Theo chính sách quyền riêng tư của WhatsApp, dữ liệu về thiết bị và kết nối có thể gồm kiểu máy, phiên bản hệ điều hành, múi giờ và địa chỉ IP. Những thông tin này khác với nội dung của bức ảnh.

Một địa chỉ IP có thể được dùng chung cho nhiều điện thoại trong cùng một gia đình. Vì vậy, biết địa chỉ IP chưa đủ để chỉ ra ai là người cầm máy.

Ngược lại, nếu trong ảnh có địa chỉ nhà hay biển số xe, người nhận có thể thấy các chi tiết đó ngay khi mở ảnh. Ẩn địa chỉ IP không giúp che những gì đã có trong hình.

Giả sử bạn gửi hình hóa đơn cho một cửa hàng. Sau khi nhận tin, cửa hàng có thể cần lưu hóa đơn để xử lý đơn hàng. Việc lưu này thuộc về quy trình của bên nhận.

Trước khi gửi, hãy xem cửa hàng có cần toàn bộ ảnh hay chỉ cần mã đơn hàng. Nếu chỉ cần mã, bạn có thể gửi riêng dòng đó.

Nếu muốn biết ứng dụng thu thập những trường dữ liệu nào, hãy xem chính sách áp dụng tại nơi bạn sử dụng dịch vụ. Còn muốn biết cửa hàng giữ hóa đơn bao lâu, bạn cần hỏi chính cửa hàng.

Hai câu hỏi này có hai người trả lời khác nhau. Đó cũng là lý do một dòng thông báo mã hóa trong cửa sổ trò chuyện không thể thay cho cả hai chính sách.

image: https://nhavan.org/anh/van/nhan-tin-bao-mat-03.jpg

## Telegram có an toàn không với trò chuyện thông thường?

Theo tài liệu Telegram, trò chuyện đám mây dùng mã hóa giữa ứng dụng và máy chủ. Muốn mã hóa đầu cuối cho cuộc trò chuyện riêng giữa hai người, cần mở _Secret Chat._ Lịch sử của chế độ này gắn với thiết bị đã tạo cuộc trò chuyện.

Hãy thử mở một cuộc trò chuyện có từ tháng trước trên chiếc máy tính vừa đăng nhập Telegram. Nếu đó là trò chuyện đám mây, bạn có thể đọc lại lịch sử đã đồng bộ.

Với nhiều người, chính sự tiện lợi này là lý do chọn Telegram. Nó cũng giải thích vì sao người dùng cần phân biệt hai cách lưu và chuyển tin.

Nếu cần gửi một tin riêng cho một người, hãy kiểm tra loại cuộc trò chuyện trước khi nhập nội dung.

Với trò chuyện đám mây, Telegram lưu tin trên hạ tầng của dịch vụ để các thiết bị đã đăng nhập có thể đồng bộ.

Kết nối từ ứng dụng đến máy chủ được mã hóa. Đây là cách bảo vệ khác với việc chỉ hai thiết bị tham gia cuộc trò chuyện nắm khóa đọc nội dung.

Vì thế, khi bạn đăng nhập trên máy tính dùng chung, hãy nhớ kiểm tra và kết thúc phiên đăng nhập sau khi dùng.

image: https://nhavan.org/anh/van/mat-ma-hoc-37.jpg

Secret Chat chỉ dành cho hai người và gắn với thiết bị đã tạo cuộc trò chuyện. Khi đăng nhập Telegram trên máy tính, bạn có thể thấy các cuộc trò chuyện đám mây nhưng không thấy lịch sử Secret Chat đã mở trên điện thoại.

Đó là điều đáng lưu ý khi chuẩn bị đổi máy. Nếu muốn trò chuyện nhóm, bạn cũng không thể chuyển cả nhóm sang chế độ Secret Chat.

Theo mục 5.2 trong chính sách quyền riêng tư, Telegram có thể thu thập một số siêu dữ liệu như địa chỉ IP và thông tin thiết bị để phòng chống lạm dụng. Nếu được thu thập, các dữ liệu này có thể được giữ tối đa 12 tháng.

Ẩn số điện thoại với người dùng khác là một lựa chọn riêng. Nó không thay đổi cách Telegram bảo vệ nội dung của cuộc trò chuyện đám mây.

### MTProto và hai loại trò chuyện trên Telegram

MTProto là tên giao thức Telegram sử dụng. Chỉ biết một cuộc trò chuyện dùng MTProto chưa đủ để kết luận cuộc trò chuyện ấy có mã hóa đầu cuối.

Để hình dung sự khác nhau, hãy đặt cạnh nhau một tin gửi trong nhóm gia đình và một tin gửi qua Secret Chat cho một thành viên của nhóm.

Tin trong nhóm được đồng bộ qua dịch vụ đám mây. Các thành viên có thể đọc trên những thiết bị đã đăng nhập, tùy theo quyền xem lịch sử của nhóm.

Tin gửi qua Secret Chat đi tới thiết bị đã tham gia cuộc trò chuyện bí mật. Mở Telegram trên một thiết bị khác không tự chuyển cuộc trò chuyện ấy sang máy mới.

Tính năng hẹn giờ xóa lại giải quyết một việc khác. Nó quy định tin tồn tại trong bao lâu chứ không quyết định ai có khóa đọc tin.

Nếu người nhận đã đọc và ghi lại nội dung, việc xóa tin trên ứng dụng không thể thu hồi bản ghi riêng đó.

Với một nhóm làm việc, hãy thống nhất trước nội dung nào có thể đưa vào nhóm và điều gì cần trao đổi riêng.

### Dịch vụ giữ những thông tin nào?

Telegram công bố riêng các điều khoản về tin nhắn đám mây, trò chuyện bí mật và dữ liệu phục vụ việc chống lạm dụng.

Một tài khoản có thể đồng thời sử dụng cả hai kiểu trò chuyện. Do đó, không thể lấy chính sách của Secret Chat để mô tả toàn bộ lịch sử tin của tài khoản ấy.

Khi kiểm tra tài khoản, hãy mở danh sách phiên đăng nhập và tìm những thiết bị bạn không còn sử dụng.

Kết thúc một phiên giúp ngăn thiết bị ấy tiếp tục truy cập tài khoản. Thao tác này không bảo đảm mọi tệp đã tải về máy đều biến mất.

Trước khi gửi tài liệu, hãy xem cả danh sách người nhận lẫn cách tài liệu có thể được lưu sau khi họ mở nó.

## iMessage và bản sao lưu iCloud khác nhau thế nào?

Nếu một tin nhắn vẫn hiện trên máy Mac sau khi bạn cất điện thoại, có thể cả hai thiết bị đều đã được đăng ký để nhận tin. Chỉ quan sát điều đó chưa đủ để biết bản sao lưu trên iCloud được bảo vệ thế nào.

Trên iPhone, cùng một ứng dụng Tin nhắn có thể gửi tin bằng nhiều dịch vụ. Tên ứng dụng không đủ để xác định phương thức bảo vệ của từng tin. Trước khi so sánh với Signal hay WhatsApp, cần kiểm tra tin đang được gửi bằng iMessage hay qua dịch vụ khác.

Trên cùng một điện thoại, ta cần xem cả dịch vụ đã chuyển tin, các thiết bị được phép nhận tin và cách dữ liệu được lưu trên iCloud.

Khi một người dùng iMessage trên cả iPhone và máy Mac, một tin gửi cho người ấy có thể đến cả hai máy. Mỗi thiết bị có thông tin khóa riêng.

### iMessage xác minh người liên lạc như thế nào?

Để gửi tin, ứng dụng cần tìm đúng [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) của các thiết bị nhận. Người gửi thường chỉ thấy tên liên hệ và không phải tự quản lý từng khóa.

Năm 2024, Apple công bố PQ3 cho iMessage. Tài liệu về các đời iMessage trước đó không mô tả đầy đủ cách các thiết bị hỗ trợ PQ3 trao đổi tin với nhau.

Apple đã công bố mô tả kỹ thuật của PQ3 và các phân tích độc lập về mô hình giao thức. Đọc những tài liệu này khác với việc kiểm tra toàn bộ mã nguồn đang chạy trên một chiếc điện thoại.

Một điểm đáng chú ý của PQ3 là khóa được cập nhật cả trong quá trình trò chuyện. Vì vậy, hình dung hai người dùng mãi một khóa cố định từ tin đầu đến tin cuối là không chính xác.

Với người dùng, một câu hỏi thường thiết thực hơn là làm sao biết mình đang nói chuyện với đúng người.

Apple cung cấp tính năng iMessage Contact Key Verification để những người có nhu cầu xác minh cao hơn nhận cảnh báo và đối chiếu mã với nhau.

Chẳng hạn, hai người có thể gặp trực tiếp, mở thông tin của cuộc trò chuyện và so sánh mã xác minh trên hai thiết bị.

Việc đối chiếu chỉ có ý nghĩa khi mỗi người biết chắc ai đang đưa cho mình mã ở đầu bên kia.

Nếu nhận cảnh báo bất thường, hãy xác nhận lại qua một cách liên lạc đã biết trước khi gửi thông tin riêng tư.

Một việc khác là kiểm tra danh sách thiết bị gắn với tài khoản Apple. Máy tính đã cho người khác mượn có thể vẫn đang nhận tin của bạn.

Xác minh liên hệ trả lời câu hỏi về người ở đầu bên kia. Còn muốn biết tin cũ sẽ đi đâu khi mất điện thoại, ta phải xem cách đặt cấu hình iCloud.

### Bản sao lưu iCloud và tin nhắn ngoài iMessage

Hãy phân biệt việc đồng bộ Tin nhắn trong iCloud với việc sao lưu thiết bị lên iCloud. Đồng bộ giúp tin xuất hiện trên các thiết bị của bạn. Sao lưu giúp khôi phục dữ liệu khi cần.

Khi dùng chế độ bảo vệ tiêu chuẩn và bật cả hai chức năng, bản sao lưu iCloud chứa một bản sao khóa dùng cho Tin nhắn trong iCloud. Nhờ đó, người dùng có thể khôi phục tin nhắn khi mất thiết bị.

Khi bật chế độ bảo vệ dữ liệu nâng cao, bản sao lưu và khóa này đều được mã hóa đầu cuối. Người dùng cần chuẩn bị phương thức khôi phục tài khoản.

Trước khi xóa điện thoại cũ, hãy kiểm tra thiết bị tin cậy và cách khôi phục mà bạn còn sử dụng được.

Một câu hỏi khác thường xuất hiện khi người nhận không dùng iMessage. Bong bóng màu xanh lá có nghĩa là tin đã đi qua dịch vụ nào?

Trên iPhone, cả RCS lẫn SMS và MMS đều có thể hiện màu xanh lá. Màu sắc ấy không đủ để kết luận tin có được mã hóa đầu cuối hay không.

SMS và MMS không có mã hóa đầu cuối. Với RCS, khả năng này còn phụ thuộc vào thiết bị, phần mềm và nhà mạng của những người tham gia. Hãy xem chỉ báo mã hóa của cuộc trò chuyện.

image: https://nhavan.org/anh/van/mat-ma-hoc-38.jpg

Dù tin được chuyển bằng dịch vụ nào, một người đang cầm chiếc máy đã mở khóa vẫn có thể nhìn thấy nội dung trên màn hình.

Các công nghệ sinh trắc học như Face ID hay Touch ID cũng góp phần bảo vệ quyền truy cập vật lý vào ứng dụng; trong khi tính năng mã hóa toàn bộ đĩa sẽ bảo vệ an toàn cho dữ liệu trong trường hợp thiết bị không may bị đánh cắp hay thất lạc.

Tất cả những tính năng bảo mật tối tân này chỉ có thể hoạt động một cách trơn tru và phát huy hiệu quả tốt nhất khi mà toàn bộ hệ sinh thái thiết bị được sử dụng đều là đồ của Apple – đây cũng chính là một luận điểm mạnh mẽ nhất để lên tiếng ủng hộ cho mô hình phát triển đóng kín của Apple khi nhìn từ góc độ đảm bảo an toàn bảo mật tổng thể, dẫu cho người dùng sẽ phải chấp nhận đi kèm với sự đánh đổi về mặt quyền tự chủ công nghệ và khả năng cho phép kiểm chứng chéo độc lập.

## Chọn ứng dụng theo nhu cầu riêng tư

Không có bất kỳ một ứng dụng nhắn tin nào có thể vỗ ngực tự xưng là giải pháp tốt nhất và hoàn hảo nhất trong mọi tình huống giao tiếp – việc lựa chọn sử dụng ứng dụng nào bắt buộc phải phụ thuộc hoàn toàn vào việc người dùng phải xác định rõ mô hình đối thủ – threat model – của bản thân, đánh giá các yêu cầu về tính tiện lợi, và xét đến đặc điểm kỹ thuật của những đối tượng mà họ cần liên lạc.

Quyết định này không nên dựa vào cảm tính mà phải được cân nhắc thông qua một lăng kính phân tích rủi ro thực tế. Phần tiếp theo sẽ cung cấp một bản hướng dẫn chi tiết giúp người dùng tự định hướng và lựa chọn công cụ giao tiếp phù hợp nhất dựa trên từng hoàn cảnh cụ thể.

Nếu cả hai người đều dùng Signal, bạn có thể gửi tên người dùng thay cho số điện thoại để bắt đầu trò chuyện.

Trước khi chia sẻ tên ấy, hãy kiểm tra ai có thể thấy số của bạn trong phần quyền riêng tư. Nếu hai người đã trao đổi số từ trước, cài đặt mới cũng không xóa thông tin bên kia đã biết.

Điều kiện thực tế là người bên kia cũng cần dùng Signal. Với một nhóm đông người, hãy xác nhận mọi thành viên có thể dùng ứng dụng trước khi chuyển cuộc trò chuyện.

### Khi nhóm gia đình dùng WhatsApp

Nếu mọi người đã quen dùng WhatsApp, việc hữu ích trước khi đổi máy là kiểm tra cách sao lưu của từng người.

Mã hóa đầu cuối của cuộc trò chuyện cá nhân không tự đặt cùng một cấu hình sao lưu cho hai đầu liên lạc.

Hãy kiểm tra cả thiết bị liên kết, nhất là máy tính từng dùng để mở WhatsApp trong lúc điện thoại đang sạc hoặc hết pin.

Nếu một người bị mất máy, cả nhóm nên xác nhận lại qua kênh quen thuộc khi có yêu cầu bất thường từ tài khoản ấy.

### Đồng bộ tin nhắn trên nhiều thiết bị

Trò chuyện đám mây thuận tiện cho nhóm thường xuyên đổi thiết bị hoặc cần xem lại tài liệu chung.

Đổi lại, kiểu trò chuyện này không có mã hóa đầu cuối. Đây là điều cần cân nhắc trước khi đưa tài liệu riêng của một thành viên vào nhóm.

Nếu chỉ muốn trao đổi riêng giữa hai người trên hai thiết bị cụ thể, bạn có thể mở Secret Chat.

Nếu cả nhóm cần mã hóa đầu cuối, hãy chọn một dịch vụ có tính năng ấy cho nhóm. Secret Chat không chuyển một nhóm Telegram thành nhóm mã hóa đầu cuối.

Nếu cả gia đình dùng iMessage trên nhiều thiết bị Apple, hãy kiểm tra những máy đang nhận tin, cách bảo vệ iCloud và phương thức khôi phục trước khi đổi điện thoại.

## Ba điều cần kiểm tra trước khi gửi tin riêng

Thử hình dung bạn đã chuyển hết trò chuyện sang điện thoại mới. Buổi tối, một tin nhắn vừa nhận vẫn hiện ở góc màn hình chiếc máy tính dùng chung trong nhà. Đổi điện thoại đã giải quyết việc mang theo lịch sử trò chuyện. Chiếc máy tính lại là một thiết bị đã được cho phép nhận tin từ trước.

Hãy mở danh sách thiết bị trong chính tài khoản của bạn, đối chiếu từng mục với những máy bạn còn dùng và đăng xuất ở máy không còn thuộc quyền quản lý của mình. Sau đó kiểm tra riêng phần xem trước thông báo. Có người cần biết ngay ai vừa nhắn để kịp chăm sóc người thân, nhưng không cần hiện cả nội dung trên màn hình khóa.

Còn một việc nên làm trước khi giao máy cũ cho người khác. Hãy thử mở trên máy mới một tin từ lâu, một tệp đính kèm và một cuộc trò chuyện gần đây. Nếu có thứ cần giữ mà chưa chuyển sang, bạn còn thời gian kiểm tra cách chuyển dữ liệu của ứng dụng. Đừng đợi đến sau khi xóa máy cũ mới thử khôi phục.

Trước hết, hãy xem loại cuộc trò chuyện đang mở. Trên Telegram, một cuộc trò chuyện đám mây và một cuộc trò chuyện bí mật có cách bảo vệ khác nhau dù cùng hiện trong một ứng dụng.

Tiếp theo, hãy kiểm tra danh sách thiết bị còn liên kết. Một máy tính cũ vẫn đăng nhập có thể tiếp tục nhận tin dù điện thoại mới đã được khóa cẩn thận.

Cuối cùng, hãy xem bản sao lưu được lưu ở đâu, được bảo vệ bằng gì và điều gì xảy ra nếu bạn mất phương tiện khôi phục.

Với người thường xuyên đổi máy, khôi phục lịch sử trò chuyện có thể là ưu tiên lớn. Với người dùng chung máy tính, việc kiểm soát thiết bị nhận tin có thể quan trọng hơn.

Ngoài ra, cần phân biệt [bảo mật thiết bị đầu cuối](https://nhavan.vn/bai-viet/tan-cong-thiet-bi-dau-cuoi) với bảo mật đường truyền. Một tin đã hiện trên màn hình không còn được che khỏi người đang nhìn vào màn hình ấy.

Ba câu hỏi về loại cuộc trò chuyện, thiết bị và bản sao lưu giúp ta so sánh những lựa chọn cụ thể hơn là chỉ xếp hạng các ứng dụng theo một nhãn chung.

image: https://nhavan.org/anh/van/mat-ma-hoc-36.jpg