---
pubDatetime: 2025-08-29T10:10:00Z
title: So sánh bảo mật của Signal, WhatsApp, Telegram và iMessage
description: Bốn ứng dụng nhắn tin phổ biến nhất thế giới áp dụng các kiến trúc bảo mật khác nhau căn bản – từ mã hóa đầu cuối mặc định với mã nguồn mở đến mã hóa tùy chọn và hệ sinh thái độc quyền – tạo ra sự khác biệt thực tiễn lớn mà người dùng.
image: https://nhavan.org/anh/van/mat-ma-hoc-36.jpg
tags:
  - bao mat
  - mat ma hoc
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
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Bốn ứng dụng nhắn tin phổ biến nhất thế giới áp dụng các kiến trúc bảo mật khác nhau căn bản – từ mã hóa đầu cuối mặc định với mã nguồn mở đến mã hóa tùy chọn và hệ sinh thái độc quyền – tạo ra sự khác biệt thực tiễn lớn mà người dùng._

_Bốn ứng dụng nhắn tin phổ biến nhất thế giới áp dụng các kiến trúc bảo mật khác nhau căn bản – từ mã hóa đầu cuối mặc định với mã nguồn mở đến mã hóa tùy chọn và hệ sinh thái độc quyền – tạo ra sự khác biệt thực tiễn lớn mà người dùng thường không nhận ra._

## Sự cấp thiết của việc hiểu rõ các tiêu chuẩn bảo mật trong giao tiếp số

Trong thời đại mà mọi thông tin cá nhân và doanh nghiệp đều được trao đổi qua [môi trường kỹ thuật số](https://nhavan.vn/bai-viet/nhan-thuc-the-he), việc lựa chọn một ứng dụng nhắn tin không còn đơn thuần là vấn đề về sở thích giao diện hay sự tiện lợi, mà nó đã trở thành một quyết định mang tính chiến lược liên quan trực tiếp đến sự an toàn của thông tin.

Bài viết này sẽ đưa ra một bảng phân tích và so sánh kiến trúc bảo mật của bốn gã khổng lồ đang thống trị thị trường ứng dụng nhắn tin toàn cầu: Signal, WhatsApp, Telegram và iMessage. Đây là những nền tảng công nghệ khổng lồ, mỗi ứng dụng đều sở hữu từ hàng trăm triệu cho đến hàng tỷ người dùng thường xuyên, và chúng luôn được các nhà phát hành tung hô bằng những chiến dịch quảng cáo rầm rộ về các tính năng bảo mật tuyệt đỉnh.

Tuy nhiên, khi đi sâu vào phân tích mổ xẻ, sự khác biệt thực sự nằm ẩn sâu bên dưới các kiến trúc cốt lõi của chúng lại mang tính chất sâu sắc và phức tạp hơn rất nhiều so với những gì mà các thông cáo báo chí hay các thông tin marketing màu hồng thường truyền đạt đến người tiêu dùng. Việc hiểu rõ được sự khác biệt giữa các nền tảng này hoàn toàn không phải là một bài toán mang tính học thuật thuần túy chỉ dành riêng cho giới kỹ sư phần mềm, mà nó mang theo những hệ quả trực tiếp, có khả năng quyết định sự an toàn hay rủi ro của hàng tỷ [cuộc trò chuyện](https://nhavan.vn/bai-viet/tro-chuyen-cuoi-doi) đang diễn ra mỗi ngày trên hành tinh này.

image: https://nhavan.org/anh/van/mat-ma-hoc-36.jpg

Những kiến thức kỹ thuật phức tạp về giao thức Signal Protocol – bao gồm thuật toán X3DH để thiết lập khóa phiên, thuật toán Double Ratchet để mã hóa độc lập từng tin nhắn, thuật toán XEdDSA dùng để tạo chữ ký số, kiến trúc Sesame hỗ trợ quản lý phiên trên đa thiết bị, nền tảng PQXDH dùng để bổ sung lớp bảo vệ [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh) và các hàm toán học như HKDF hay AEAD làm nền tảng mật mã – khi được đặt vào trong ngữ cảnh thực tiễn sẽ phơi bày một bức tranh toàn cảnh vô cùng sinh động.

Chúng ta sẽ thấy rõ các ứng dụng khác nhau đã quyết định triển khai các tiêu chuẩn [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) này ở những mức độ nào, họ đã cố tình thêm vào hay bỏ bớt đi những gì so với thiết kế nguyên bản, và những quyết định kỹ thuật đó sẽ đem lại những hệ quả bảo mật thực sự gì cho quyền lợi của người dùng cuối.

Khung so sánh được sử dụng để bóc tách sự thật trong bài viết này bao gồm bảy tiêu chí cốt lõi: Giao thức [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) nền tảng và mức độ được kiểm chứng; việc thiết lập mã hóa đầu cuối là tính năng mặc định hay chỉ là tùy chọn; năng lực bảo mật siêu dữ liệu; các cơ chế quản lý khóa và quy trình xác minh danh tính; sự công khai mã nguồn mở và khả năng cho phép kiểm toán độc lập; độ an toàn trong môi trường đa thiết bị; và cuối cùng là chính sách dữ liệu của nhà phát triển.

Một ứng dụng có thể tỏ ra cực kỳ xuất sắc ở một số tiêu chí nhất định nhưng lại lộ rõ điểm yếu chí mạng ở các tiêu chí khác – và chính sự kết hợp tổng thể của cả bảy yếu tố này mới là thước đo cuối cùng quyết định mức độ bảo mật thực sự của nền tảng.

## Signal là hình mẫu lý tưởng và tiêu chuẩn tham chiếu tuyệt đối

Nếu phải chọn ra một vị vua không ngai trong thế giới của các ứng dụng nhắn tin bảo mật, thì Signal chắc chắn là cái tên duy nhất xứng đáng. Khác biệt hoàn toàn với phần còn lại của thế giới công nghệ, Signal là ứng dụng duy nhất được thai nghén và thiết kế ngay từ những dòng code đầu tiên với một triết lý duy nhất: Bảo mật và [quyền riêng tư](https://nhavan.vn/bai-viet/rieng-tu-ai) là ưu tiên sống còn, chứ tuyệt đối không phải là một tính năng được chắp vá thêm vào sau này.

image: https://nhavan.org/anh/van/nhan-tin-bao-mat-02.jpg

Việc thấu hiểu kiến trúc của Signal ở mức độ sâu sắc nhất chính là điều kiện tiên quyết và là [hệ quy chiếu](https://nhavan.vn/bai-viet/ao-giac-thoi-gian) chuẩn mực để chúng ta có thể đánh giá một cách công bằng và chính xác các ứng dụng đối thủ khác.

Phần tiếp theo sẽ đi sâu vào phân tích kiến trúc kỹ thuật không khoan nhượng của Signal, nơi mọi giao tiếp đều bị khóa chặt, mọi dòng mã đều phơi bày dưới ánh sáng mặt trời, và mọi siêu [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) đều bị giấu kín. Hơn thế nữa, chúng ta sẽ xem xét mô hình kinh doanh phi lợi nhuận của tổ chức đứng sau nó, minh chứng cho việc khi không bị chi phối bởi áp lực doanh thu quảng cáo, một ứng dụng có thể trở nên an toàn đến mức nào đối với người sử dụng.

### Kiến trúc kỹ thuật không thỏa hiệp và sự minh bạch của mã nguồn mở

Ứng dụng Signal tự hào khi nó là nền tảng thực hiện việc triển khai đầy đủ, trọn vẹn và mang tính nguyên bản nhất của kiến trúc Signal Protocol, bao trọn toàn bộ các thành phần công nghệ tối tân nhất: Thuật toán X3DH phục vụ cho quá trình thiết lập phiên liên lạc bất đồng bộ, thuật toán Double Ratchet phụ trách mã hóa riêng biệt cho từng tin nhắn, kiến trúc Sesame lo việc [quản lý phiên](https://nhavan.vn/bai-viet/thuat-toan-sesame) đồng bộ trên đa thiết bị và đặc biệt, kể từ cột mốc tháng chín năm 2023, nền tảng PQXDH đã được tích hợp để giương cao tấm khiên bảo vệ hậu lượng tử cho toàn bộ các phiên làm việc mới được khởi tạo.

Một quy tắc bất di bất dịch của hệ thống là: Mỗi một tin nhắn văn bản, một cuộc gọi thoại, một cuộc gọi video hay một tệp tin đính kèm đều bắt buộc phải được mã hóa đầu cuối một cách mặc định, hệ thống không chấp nhận bất kỳ một trường hợp ngoại lệ nào và cũng hoàn toàn không cung cấp tùy chọn nào để người dùng có thể vô hiệu hóa lớp bảo vệ này.

Khác biệt với các đối thủ, Signal không hề có các chế độ nửa vời như _chế độ bí mật_ hay _cuộc trò chuyện riêng tư_ – bởi vì toàn bộ không gian của Signal luôn luôn là bí mật theo mặc định.

Một trong những điểm tạo nên sự tin cậy tuyệt đối của Signal chính là việc toàn bộ mã nguồn của nó – bao gồm các ứng dụng client chạy trên iOS, Android, Desktop cho đến các hệ thống server trung tâm – đều được công bố công khai và minh bạch trên nền tảng GitHub dưới các chứng chỉ giấy phép AGPL – 3.0 và GPL – 3.0.

Quyết định dũng cảm này cho phép toàn bộ cộng đồng chuyên gia mật mã học toàn cầu có quyền được truy cập kiểm tra, tiến hành phân tích và đào bới để tìm kiếm mọi điểm yếu có thể tồn tại trong quá trình triển khai thực tế, chứ không chỉ đơn thuần là đánh giá trên các bản đặc tả lý thuyết suông.

Bên cạnh đó, tổ chức Signal Foundation còn thường xuyên chủ động thuê các công ty an ninh mạng danh tiếng như Cure53 và TrailOfBits để thực hiện các cuộc kiểm toán bảo mật độc lập định kỳ và sau đó công bố toàn văn kết quả cho công chúng. Chính chuỗi hành động này đã đặt Signal lên một đẳng cấp hoàn toàn khác biệt về tính minh bạch so với các ứng dụng sử dụng nguồn đóng mờ ám.

Nhiều kỹ sư phần mềm [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) rằng việc mở hoàn toàn mã nguồn máy chủ sẽ tiếp tay cho tin tặc dễ dàng tìm ra lỗ hổng để tấn công hạ tầng.

Tuy nhiên, giới bảo mật học lại có quan điểm trái ngược: Khi hàng vạn con mắt của các chuyên gia toàn cầu cùng săm soi vào một đoạn mã, các lỗ hổng sẽ nhanh chóng được phát hiện và vá lại trước khi tin tặc kịp lợi dụng, tạo ra một sự an toàn từ đám đông vững chắc hơn bất kỳ hệ thống đóng kín nào.

Trong [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) của Signal, chiếc khóa định danh của người dùng sẽ bị hệ thống ràng buộc chặt chẽ với số điện thoại cá nhân – một quyết định thiết kế mang theo sự đánh đổi vô cùng quan trọng: Nó mang lại sự dễ sử dụng (người dùng không cần phải nhớ các tên đăng nhập hay ID phức tạp) nhưng bù lại, nó yêu cầu người dùng phải cung cấp số điện thoại thật để đăng ký, một dạng nhận dạng không hoàn toàn đảm bảo tính ẩn danh tuyệt đối.

Dẫu vậy, Signal Foundation luôn khẳng định đanh thép rằng họ hoàn toàn không lưu trữ số điện thoại của người dùng dưới bất kỳ dạng định dạng nào có thể truy xuất được, và họ ứng dụng công nghệ _Private Contact Discovery_ được thiết kế dựa trên nền tảng phần cứng Intel SGX (Secure Enclave) để cho phép người dùng có thể tìm kiếm liên lạc một cách an toàn mà không làm rò rỉ danh sách liên lạc cá nhân lên máy chủ.

Tuy nhiên, việc phụ thuộc vào nền tảng SGX cũng đặt ra một dấu hỏi lớn về việc liệu người dùng có nên đặt trọn [niềm tin](https://nhavan.vn/bai-viet/chan-ly-duy-nhat) vào phần cứng của hãng Intel hay không, đặc biệt là khi các lỗ hổng của SGX đã từng bị công bố trong quá khứ, làm cho quá trình phân tích bảo mật trở nên phức tạp hơn.

Một tính năng xuất sắc khác là _Số an toàn_ (Safety Number), cung cấp cơ chế cho phép hai người dùng có thể tự mình xác minh khóa định danh của đối phương bằng cách so sánh một chuỗi số dài 60 chữ số thông qua các kênh ngoài băng tần (chẳng hạn như gặp gỡ trực tiếp hoặc xác minh qua điện thoại). Đây là một lớp phòng thủ chủ động chống lại kỹ thuật tấn công người đứng giữa: Nếu có bất kỳ thế lực nào đang cố tình can thiệp vào quá trình trao đổi khóa, chuỗi Số an toàn sẽ lập tức không khớp nhau và người dùng sẽ phát hiện ra sự bất thường ngay lập tức.

Ứng dụng Signal cũng sẽ tự động phát đi thông báo khi Số an toàn có sự thay đổi – tức là khi người dùng vừa tiến hành cài đặt lại ứng dụng hay vừa thêm một thiết bị mới vào tài khoản – giúp cho việc phát hiện các hành vi thay đổi khóa đáng ngờ diễn ra một cách kịp thời.

### Mô hình kinh doanh phi lợi nhuận và nguyên tắc tối giản dữ liệu

Tổ chức Signal Foundation mang một tư cách pháp nhân là tổ chức phi lợi nhuận và nguồn kinh phí hoạt động của họ hoàn toàn dựa vào các khoản tiền quyên góp tự nguyện từ cộng đồng. Việc họ không có mô hình kinh doanh dựa vào quảng cáo hay hành vi buôn bán dữ liệu người dùng là một lợi thế vô giá – điều này giúp loại bỏ triệt để toàn bộ các [động lực](https://nhavan.vn/bai-viet/dong-luc-noi-so) kinh tế có thể xúi giục họ thực hiện việc thu thập hay khai thác dữ liệu đời tư của người dùng.

Chính sách dữ liệu mà Signal đang theo đuổi có thể được miêu tả là một sự tối giản đạt đến mức độ cực đoan: Họ tuyệt đối không lưu trữ danh sách liên lạc cá nhân, không lưu trữ [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) các tin nhắn, và cũng không lưu lại bất kỳ siêu dữ liệu cuộc gọi nào.

Khối lượng thông tin duy nhất mà máy chủ Signal có thể trích xuất để cung cấp khi phải đối mặt với lệnh của tòa án chỉ vỏn vẹn là ngày đăng ký khởi tạo tài khoản và ngày đăng nhập vào ứng dụng cuối cùng – sự thật này đã được chứng minh một cách hùng hồn qua rất nhiều lần Signal phải nhận trát hầu tòa từ các cơ quan thực thi [pháp luật](https://nhavan.vn/bai-viet/do-luong-phap-luat) Mỹ và họ chỉ có thể giao nộp đúng hai mảnh thông tin nghèo nàn đó.

Bên cạnh sự bảo vệ từ máy chủ, tính năng Tin nhắn tự hủy (Disappearing Messages) trên ứng dụng cho phép người dùng có thể chủ động cài đặt thời gian tự động xóa tin nhắn sau khi người nhận đã đọc – với các mốc thời gian linh hoạt từ 30 giây cho đến tối đa bốn tuần. Cần phải làm rõ rằng tính năng này hoàn toàn không phải là một phương thức mã hóa (bởi vì các tin nhắn vẫn luôn được mã hóa trong suốt toàn bộ quá trình) mà bản chất của nó là một công cụ giảm thiểu sự tồn tại của dữ liệu: Việc tin nhắn không bị lưu trữ [mãi mãi](https://nhavan.vn/bai-viet/tinh-yeu-trao-em) trên bộ nhớ thiết bị sẽ giúp giảm đi rất nhiều rủi ro nếu như thiết bị không may bị kẻ gian xâm phạm về sau này.

Cuối cùng, tính năng Note Tự Hủy (Sealed Sender) chính là [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) tối thượng giúp ẩn danh hóa siêu dữ liệu của người gửi tin nhắn: Nhờ vào nó, máy chủ Signal hoàn toàn mù lòa và không thể biết được ai đang gửi tin nhắn cho ai, mà chỉ có thể biết được ai là người nhận. Sự che giấu này đóng một vai trò đặc biệt sống còn trong bối cảnh các chương trình giám sát mạng lưới hàng loạt đang hoành hành.

## WhatsApp có lượng người dùng khổng lồ và sự đánh đổi siêu dữ liệu

Đứng ở vị thế thống trị toàn cầu với tư cách là ứng dụng nhắn tin có số lượng người dùng lớn nhất thế giới – cán mốc hơn hai tỷ người dùng thường xuyên tính đến thời điểm năm 2024 – WhatsApp đã có một bước tiến dài khi quyết định triển khai áp dụng giao thức Signal Protocol cho toàn bộ hệ thống tin nhắn, cuộc gọi và tệp đính kèm bắt đầu từ năm 2016.

Tuy nhiên, việc sử dụng thuật ngữ _dùng Signal Protocol_ như một câu cửa miệng quảng cáo đôi khi đã vô tình che giấu đi những sự khác biệt cực kỳ quan trọng mà mọi người dùng đều cần phải hiểu rõ.

Dù sở hữu chung một bộ mã hóa cốt lõi, nhưng sự chi phối của tập đoàn mẹ Meta và mô hình kinh doanh dựa trên quảng cáo đã bẻ lái WhatsApp đi theo một quỹ đạo bảo mật hoàn toàn khác biệt so với Signal. Chúng ta sẽ cùng xem xét cách mà WhatsApp triển khai mã hóa, những điểm khác biệt chí mạng trong thiết kế tính năng xác minh khóa và tính năng sao lưu.

Quan trọng hơn hết, phần này sẽ vạch trần bức tranh thực sự về việc WhatsApp thu thập và [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) siêu dữ liệu khổng lồ với Meta, minh chứng rõ nét nhất cho câu nói: Khi sản phẩm là miễn phí, chính bạn mới là sản phẩm.

### Khác biệt trong triển khai và những điểm mù của người dùng phổ thông

Vào năm 2016, nền tảng WhatsApp đã có một quyết định [hợp tác](https://nhavan.vn/bai-viet/vong-tron-hop-tac) trực tiếp với tổ chức Open Whisper Systems (chính là tổ chức tiền thân của Signal Foundation hiện nay) để thực hiện quá trình tích hợp giao thức Signal Protocol vào sâu bên trong ứng dụng. Đánh giá một cách khách quan về mặt kỹ thuật mật mã cốt lõi, quá trình triển khai của WhatsApp bám rất sát và cực kỳ trung thành với các bản đặc tả kỹ thuật: Hệ thống sử dụng X3DH để thiết lập các phiên làm việc ban đầu, sử dụng Double Ratchet để mã hóa riêng rẽ cho từng tin nhắn, và áp dụng chung một cấu trúc khóa định danh cùng với hệ thống khóa tiền.

image: https://nhavan.org/anh/van/nhan-tin-bao-mat-01.jpg

Điều này mang lại một cam kết vững chắc rằng phần nội dung của các tin nhắn thực sự đã được ứng dụng mã hóa đầu cuối hoàn hảo, và cả WhatsApp (cũng như công ty mẹ Meta) đều hoàn toàn không có khả năng đọc được nội dung tin nhắn của người dùng trong các điều kiện vận hành bình thường.

Tuy nhiên, cấu trúc triển khai của WhatsApp lại bộc lộ ba điểm khác biệt vô cùng quan trọng khi đặt lên bàn cân so sánh với Signal. Khác biệt thứ nhất, mã nguồn của ứng dụng client WhatsApp là một khối mã nguồn đóng kín hoàn toàn – hệ quả là cộng đồng bảo mật thế giới không thể nào xác minh một cách độc lập rằng phần mềm đang chạy thực sự trên thiết bị điện thoại của người dùng có đang được triển khai đúng y hệt như những gì mà tài liệu kỹ thuật đã mô tả hay không.

Mặc dù WhatsApp đã có nỗ lực công bố một tài liệu mang tên _Security Whitepaper_ nhằm mô tả về mặt kiến trúc, nhưng một cuốn sách trắng kỹ thuật thì mãi mãi không bao giờ có thể mang giá trị tương đương với một bộ mã nguồn mở.

Lịch sử an ninh mạng đã chứng kiến rất nhiều lần các ứng dụng lớn tự tin đưa ra những tuyên bố đanh thép về khả năng mã hóa trong các tài liệu, nhưng rồi thực tế triển khai lại lộ ra đầy rẫy các điểm yếu – và đáng buồn là, đối với WhatsApp, người ta hoàn toàn không có cách nào tiếp cận độc lập để kiểm tra tính xác thực của những lời hứa đó.

Một số chuyên gia [kinh tế](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam) cho rằng việc đóng mã nguồn là cần thiết để bảo vệ tài sản sở hữu trí tuệ của Meta trước các đối thủ cạnh tranh. Dù luận điểm này hợp lý về mặt kinh doanh, nhưng nó lại tước đi quyền được biết của người dùng về những gì phần mềm đang thực sự làm với dữ liệu của họ.

Khác biệt thứ hai nằm ở tính năng _xác minh số an toàn_ bên trong ứng dụng WhatsApp – được họ đặt tên là tính năng _Mã an toàn_ (Security Code) – lại được thiết kế một cách ít nổi bật hơn rất nhiều và cực kỳ hiếm khi được nhóm người dùng phổ thông chú ý tới nếu so sánh với tính năng tương đương đang có mặt trên Signal.

Mặc dù ứng dụng WhatsApp có tích hợp cơ chế thông báo cho người dùng biết khi nào mã an toàn có sự thay đổi, nhưng tính năng thông báo này lại bị hệ thống mặc định tắt đi, và nó yêu cầu người dùng phải chủ động tự mày mò trong phần cài đặt để bật lên.

Kết quả nhãn tiền của lối thiết kế này là, tuyệt đại đa số khối lượng người dùng khổng lồ của WhatsApp không bao giờ thực hiện việc xác minh khóa của đối tác liên lạc và họ cũng hoàn toàn ngây ngô không nhận thấy bất kỳ điều gì khi chiếc khóa đó đột ngột bị thay đổi – đây là một sự khác biệt mang tính thực tiễn vô cùng nghiêm trọng ngay cả khi xét về mặt lý thuyết thì cơ chế bảo vệ là hoàn toàn tồn tại giống nhau.

Khác biệt thứ ba xuất hiện từ cột mốc năm 2021, khi nền tảng WhatsApp bắt đầu cung cấp tính năng cho phép người dùng được sao lưu toàn bộ tin nhắn lên các dịch vụ [đám mây](https://nhavan.vn/bai-viet/y-thuc-dam-may) như Google Drive và iCloud _đi kèm với tùy chọn cho phép mã hóa đầu cuối._ Rủi ro nằm ở chỗ, nếu người dùng vô tình không bật tính năng mã hóa sao lưu này (và thực tế là hầu hết người dùng đều không bao giờ bật vì họ hoàn toàn không biết đến nó), thì toàn bộ lịch sử các cuộc trò chuyện của họ sẽ được tự do lưu trữ trên các hệ thống máy chủ của Google hay Apple dưới một định dạng không được mã hóa đầu cuối – điều này đồng nghĩa với việc các ông lớn Google/Apple và các cơ quan thực thi pháp luật hoàn toàn có đủ đặc quyền để truy cập và xem xét nội dung.

Có thể khẳng định rằng, toàn bộ giá trị bảo mật tuyệt vời của công nghệ mã hóa đầu cuối hoàn toàn có thể bị một bản sao lưu đám mây không được mã hóa làm cho vô hiệu hóa một cách dễ dàng.

### Siêu dữ liệu và cỗ máy thu thập dữ liệu khổng lồ của Meta

Điểm khác biệt mang tính chất cốt tử và quan trọng nhất khi tiến hành so sánh giữa nền tảng WhatsApp và Signal không nằm ở [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) bảo mật nội dung tin nhắn, mà nó nằm trọn ở khía cạnh siêu dữ liệu. Tập đoàn Meta – tổ chức mẹ đang điều hành WhatsApp – vận hành một mô hình kinh doanh sống còn dựa trên nguồn thu từ quảng cáo có mục tiêu, và mô hình này lại phụ thuộc hoàn toàn vào việc phân tích chính xác hành vi của người dùng.

Bất chấp việc nội dung cốt lõi của các tin nhắn đã được mã hóa cẩn thận, WhatsApp vẫn ngang nhiên tiến hành thu thập và chia sẻ vô số thông tin với Meta, bao gồm: Số điện thoại của người dùng và các thông tin hồ sơ tài khoản; toàn bộ danh sách liên lạc (bao gồm cả tên gọi và số điện thoại của mọi người có mặt trong danh bạ); siêu dữ liệu chi tiết của các cuộc gọi (ai đã thực hiện cuộc gọi cho ai, gọi vào thời điểm nào, và thời gian cuộc gọi dài bao lâu); thông tin về thời gian đăng nhập và tần suất hoạt động trên nền tảng; địa chỉ IP kết nối và các cấu hình thông tin thiết bị phần cứng; cùng với các thông tin thanh toán nếu người dùng có sử dụng tính năng WhatsApp Pay.

Một phát biểu nổi tiếng của ngài James Comey, cựu giám đốc tổ chức FBI, đã từng vạch trần một sự thật rằng công nghệ mã hóa đầu cuối được trang bị trên WhatsApp hoàn toàn không phải là một vấn đề gây khó dễ cho các cơ quan thực thi pháp luật, bởi lẽ _khối lượng siêu dữ liệu_ vẫn luôn có thể bị họ thu thập một cách dễ dàng.

Sức mạnh của siêu dữ liệu – biết chính xác ai đang giao tiếp với ai, ở vào khoảng thời gian nào, và với tần suất ra sao – hoàn toàn có năng lực tiết lộ ra những thông tin mang tính chất nhạy cảm hơn rất nhiều so với chính nội dung của đoạn tin nhắn: Nó có thể cho biết rằng một nhà báo đang liên lạc một cách thường xuyên với một nhân vật người tố giác mà hoàn toàn không cần phải bẻ khóa để đọc tin nhắn; nó có thể tố cáo một người đang có [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) mờ ám ngoài luồng hôn nhân thông qua việc phân tích mẫu giao tiếp hành vi; nó cũng có thể chỉ ra chính xác nhóm chính trị hay tổ chức tôn giáo của một người thông qua việc xem xét các danh sách liên lạc của họ.

Đây chính là cái mỏ vàng mà tập đoàn Meta đang có lợi ích thương mại cực kỳ rõ ràng để ra sức thu thập, và ứng dụng WhatsApp lại hoàn toàn không được trang bị bất kỳ một cơ chế nào để che giấu siêu dữ liệu giống như tính năng Sealed Sender của ứng dụng Signal.

Vào năm 2021, nền tảng WhatsApp đã tung ra một bản cập nhật điều khoản dịch vụ gây tranh cãi, mang tính chất ép buộc người dùng phải đồng ý cho phép họ chia sẻ dữ liệu với công ty mẹ Meta để có thể tiếp tục được sử dụng ứng dụng. May mắn thay, tại các thị trường như Liên minh Châu Âu và Vương quốc Anh, đạo luật quy định [bảo vệ dữ liệu](https://nhavan.vn/bai-viet/bao-ve-du-lieu) GDPR đã can thiệp và ngăn chặn thành công điều khoản vô lý này, ép buộc WhatsApp phải ngậm ngùi duy trì một chính sách riêng biệt và tách bạch dành riêng cho các thị trường đó.

Sự việc tranh cãi này đã tạo ra một làn sóng [di cư](https://nhavan.vn/bai-viet/ban-sac-tan-phai) ồ ạt chưa từng có của người dùng khi họ quyết định rời bỏ WhatsApp để chuyển sang sử dụng Signal và Telegram vào những tháng đầu năm 2021 – Signal đã tự hào báo cáo mức tăng trưởng người dùng bùng nổ từ 10 triệu lên tới 50 triệu chỉ trong vòng vỏn vẹn một tuần lễ.

Sự kiện lịch sử này đã minh họa một cách rõ nét rằng nhận thức của người dùng ngày càng được nâng cao khi họ đã bắt đầu phân biệt được sự khác biệt to lớn giữa khái niệm bảo mật nội dung tin nhắn (một điểm mà WhatsApp thực sự làm rất tốt) và khái niệm bảo vệ dữ liệu tổng thể (một khía cạnh vô cùng đáng lo ngại với mô hình kinh doanh của Meta).

image: https://nhavan.org/anh/van/nhan-tin-bao-mat-03.jpg

## Telegram và nghịch lý giữa danh tiếng bảo mật và thực tại kiến trúc lỏng lẻo

Đứng dưới góc độ phân tích của một chuyên gia kiến trúc bảo mật, Telegram thực sự là một trường hợp vô cùng thú vị và đầy mâu thuẫn: Trong khi hình ảnh công khai của Telegram luôn được khoác lên mình lớp áo mạnh mẽ về khả năng bảo mật và bảo vệ quyền [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep), thì kiến trúc kỹ thuật thực sự nằm bên dưới của nó lại _yếu đuối hơn một cách đáng kể_ nếu đem so sánh với cả Signal lẫn WhatsApp, đặc biệt là đối với đại đa số người dùng trong hầu hết các trường hợp sử dụng thông thường.

Đằng sau vỏ bọc của một ứng dụng nhắn tin siêu bảo mật, sự thật về việc Telegram lưu trữ tin nhắn dạng văn bản thô trên máy chủ đám mây đã khiến nhiều nhà nghiên cứu phải rùng mình.

Chúng ta sẽ cùng nhau bóc trần sự thật về tính năng Secret Chat, đi sâu vào phân tích giao thức MTProto tự chế của họ, và cuối cùng là nhìn nhận rủi ro khổng lồ khi toàn bộ dữ liệu của hàng trăm triệu người dùng bị tập trung vào tay một nhóm nhỏ điều hành. Những mâu thuẫn này không làm Telegram bớt phổ biến, nhưng nó là lời cảnh báo đanh thép cho những ai vẫn đang [ảo tưởng](https://nhavan.vn/bai-viet/ao-tuong-hap-hoi) về mức độ an toàn của nền tảng này.

### Huyền thoại về mã hóa đầu cuối và sự thật về lưu trữ đám mây

Có một điểm cốt lõi và quan trọng nhất mà mọi người dùng bắt buộc phải hiểu rõ về ứng dụng Telegram: _Các tin nhắn thông thường được trao đổi trong Telegram hoàn toàn không được hệ thống mã hóa đầu cuối._ Sự thật phũ phàng này được áp dụng cho tuyệt đại đa số các loại hình tin nhắn đang được gửi qua Telegram, bao trọn toàn bộ các tin nhắn hoạt động trong nhóm, tất cả các nội dung trên các kênh (channels), tất cả các tin nhắn có thể được người dùng truy cập từ nhiều thiết bị khác nhau và tất cả các cuộc trò chuyện thông thường mà người dùng không chủ động sử dụng tính năng _Secret Chat._

Về mặt kỹ thuật, Telegram chỉ thực hiện việc mã hóa dữ liệu trong quá trình chúng đang di chuyển trên đường truyền tải mạng (transport encryption) bằng cách sử dụng giao thức MTProto do chính họ tự tay phát triển để bảo vệ dữ liệu truyền giữa thiết bị người dùng và máy chủ Telegram, nhưng điều đáng sợ là Telegram hoàn toàn có chìa khóa để giải mã và đọc trộm mọi nội dung tin nhắn của người dùng ngay trên chính các máy chủ của họ.

Rất nhiều người dùng bình thường thường xuyên [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) phản biện rằng việc lưu trữ tin nhắn trên đám mây của Telegram mang lại sự tiện lợi tuyệt vời khi chuyển đổi thiết bị, và họ sẵn sàng đánh đổi sự riêng tư để đổi lấy sự tiện lợi đó. Mặc dù đây là một sự lựa chọn cá nhân hợp lệ, nhưng vấn đề nằm ở chỗ bộ máy tiếp thị của Telegram thường xuyên lập lờ đánh lận con đen, khiến người dùng lầm tưởng rằng họ đang được bảo vệ bởi mã hóa đầu cuối trong mọi tình huống.

image: https://nhavan.org/anh/van/mat-ma-hoc-37.jpg

Tính năng _Cuộc trò chuyện bí mật_ (Secret Chat) trên lý thuyết là cung cấp cơ chế mã hóa đầu cuối thực sự, thế nhưng nó lại mang theo vô vàn những hạn chế gây khó chịu: Nó chỉ có khả năng hoạt động giữa hai người dùng độc lập (hoàn toàn không hỗ trợ cho các nhóm chat); người dùng không thể nào truy cập đồng bộ các cuộc chat này từ nhiều thiết bị; hệ thống không hỗ trợ sao lưu dữ liệu; và điều quan trọng nhất, nó bắt buộc phải được người dùng _chủ động tự tay bật lên_ thay vì được hệ thống ưu ái thiết lập làm tùy chọn mặc định.

Thực tế cho thấy, tuyệt đại đa số người dùng Telegram không bao giờ ngó ngàng hay sử dụng đến tính năng Secret Chat, và do hệ quả đó, toàn bộ khối lượng tin nhắn khổng lồ của họ đều đang được lưu trữ dưới một định dạng hoàn toàn có thể đọc được trên các hệ thống máy chủ của Telegram, nằm phân tán tại rất nhiều các trung tâm dữ liệu rải rác ở nhiều quốc gia trên thế giới.

Ở một khía cạnh khác, Telegram thực sự cũng đã nỗ lực cung cấp một số tính năng bảo mật khác biệt không liên quan đến công nghệ mã hóa đầu cuối: Họ cam kết không lưu trữ địa chỉ IP của người dùng sau khi những người này đã ngắt kết nối khỏi hệ thống; cung cấp tính năng tùy chọn cho phép ẩn giấu số điện thoại cá nhân khỏi danh sách liên lạc chung; và cung cấp cho người dùng một tên người dùng (username) để cho phép liên lạc với nhau mà không cần phải trao đổi số điện thoại thật.

Tất cả những tính năng này thực chất chỉ cung cấp một dạng thức _ẩn danh xã hội_ (social anonymity) chứ nó tuyệt đối không phải là một sự bảo mật nội dung theo đúng định nghĩa chuẩn mực của mã hóa đầu cuối.

### Rủi ro từ giao thức MTProto tự chế và thiếu hụt Forward Secrecy

Ứng dụng Telegram đã quyết định sử dụng giao thức MTProto do chính đội ngũ của họ tự tay phát triển để bảo vệ dữ liệu, thay vì tin dùng Signal Protocol hay các tiêu chuẩn mật mã học đã được cộng đồng quốc tế chấp nhận và kiểm chứng rộng rãi. Cấu trúc của giao thức MTProto kết hợp giữa thuật toán mã hóa AES – 256 và RSA – 2048 cùng với hàm băm SHA – 256, thế nhưng, cách thức mà họ kết hợp các thuật toán này cũng như thiết kế tổng thể của giao thức lại chưa bao giờ được đem ra phân tích một cách kỹ lưỡng và thấu đáo bởi cộng đồng chuyên gia mật mã học chuyên nghiệp giống như cách mà Signal Protocol hay TLS đã phải trải qua.

Trải qua nhiều năm, các nhà mật mã học hàng đầu thế giới đã liên tục chỉ ra rất nhiều điểm đáng lo ngại nằm ẩn sâu trong thiết kế của MTProto. Ở phiên bản MTProto 1.0 (phiên bản gốc), giới chuyên gia đã phát hiện ra một lỗ hổng cho phép kẻ thù thực hiện tấn công chosen – plaintext (bản rõ được chọn) ở trong một số điều kiện vận hành cụ thể – sau sự cố này Telegram đã phải vội vã vá lỗi và tung ra phiên bản MTProto 2.0.

Mặc dù phiên bản MTProto 2.0 được đánh giá là đã có sự cải thiện tốt hơn, nhưng nó vẫn tiếp tục thiếu hụt đi thuộc tính bảo mật _forward secrecy_ (tính bí mật chuyển tiếp) ở trong các cuộc trò chuyện thông thường – điều này có nghĩa là nếu như máy chủ của Telegram không may bị tin tặc xâm phạm và chiếc khóa mã hóa dài hạn bị lọt vào tay kẻ xấu, toàn bộ kho lịch sử tin nhắn khổng lồ của người dùng hoàn toàn có nguy cơ bị giải mã hồi tố một cách toàn diện.

Dù tính năng Secret Chat có được trang bị forward secrecy, nhưng như đã phân tích ở trên, đây lại không phải là một tính năng được bật theo mặc định.

Một nguyên tắc vàng được cộng đồng mật mã học đồng thuận và tôn thờ rộng rãi là _đừng tự mình thiết kế giao thức mật mã_ (don't roll your own crypto) và nguyên tắc này có lý do vô cùng xác đáng của nó: Quá trình thiết kế ra một giao thức mật mã thực sự an toàn luôn luôn đòi hỏi một quá trình phân tích chuyên sâu đến từ rất nhiều chuyên gia độc lập kéo dài trong suốt nhiều năm ròng rã.

Đáng tiếc thay, MTProto 2.0 vẫn chưa hề được trải qua mức độ phân tích khắc nghiệt đó, và chính sự thiếu hụt này tự bản thân nó đã là một lý do hợp lý để cộng đồng phải hết sức thận trọng, ngay cả khi các chuyên gia vẫn chưa tìm thấy một lỗ hổng cụ thể nào khác.

Các chuyên gia mật mã của Telegram thường phản biện bảo vệ đứa con tinh thần của mình, cho rằng MTProto tối ưu hóa tốc độ truyền tải trên các mạng di động chập chờn tốt hơn bất kỳ giao thức tiêu chuẩn nào. Tuy nhiên, tốc độ không bao giờ được phép ưu tiên hơn sự an toàn trong lĩnh vực mã hóa. Việc phớt lờ các tiêu chuẩn quốc tế và tự mình sáng tạo lại bánh xe luôn tiềm ẩn những rủi ro thảm khốc chưa thể lường trước.

### Mô hình quản trị độc đoán và rủi ro tập trung dữ liệu

Nền tảng Telegram thuộc quyền sở hữu và được điều hành trực tiếp bởi cá nhân tỷ phú Pavel Durov cùng với một nhóm nhỏ thân tín của ông. Nguồn sống của mô hình kinh doanh này dựa dẫm vào gói dịch vụ Telegram Premium (dành cho người dùng đăng ký trả phí) và nguồn thu từ việc cho phép hiển thị quảng cáo trong các kênh cộng đồng công khai.

Sự tập trung toàn bộ quyền lực kiểm soát ứng dụng vào tay một cá nhân duy nhất và một nhóm nhỏ thân cận đã vô tình tạo ra một rủi ro quản trị vô cùng đặc biệt: Nền tảng này hoàn toàn không có một cấu trúc quản trị đa bên, thiếu vắng bóng dáng của một hội đồng giám sát độc lập, và mọi chính sách quan trọng hoàn toàn có thể bị thay đổi một cách tùy tiện theo quyết định cá nhân của người lãnh đạo.

Một minh chứng hùng hồn cho rủi ro này là sự kiện tỷ phú Pavel Durov đã bị cơ quan chức năng bắt giữ tại nước Pháp vào tháng tám năm 2024 với các cáo buộc có liên quan đến việc chứa chấp nội dung vi phạm pháp luật trên hệ thống Telegram – sự kiện chấn động này đã minh họa một cách rõ nét nhất về những rủi ro [pháp lý](https://nhavan.vn/bai-viet/tieu-chuan-hop-ly) khủng khiếp mà một cá nhân cầm quyền có thể phải đối mặt và hệ quả của nó sẽ gây ảnh hưởng nghiêm trọng đến cách mà toàn bộ nền tảng hoạt động.

Việc Telegram ngang nhiên lưu trữ siêu dữ liệu và cả nội dung tin nhắn thông thường của người dùng tạo ra một rủi ro tập trung dữ liệu cực kỳ đáng báo động: Nếu như các hệ thống máy chủ của Telegram không may bị tin tặc xâm phạm, hoặc bị chính phủ chiếm quyền kiểm soát bằng vũ lực, hay bản thân công ty Telegram bị tòa án ép buộc phải cung cấp dữ liệu theo lệnh tư pháp, thì toàn bộ kho tàng lịch sử tin nhắn thông thường của hàng triệu người dùng sẽ hoàn toàn có khả năng bị phơi bày.

Đây chính là cái rủi ro cơ bản chết người của mô hình _mã hóa đặt trên máy chủ_ (server – side encryption) khi đem so sánh với sự an toàn của hệ thống mã hóa đầu cuối thực thụ.

## IMessage có hệ sinh thái đóng kín và những lỗ hổng từ iCloud

Đóng vai trò là ứng dụng nhắn tin mặc định được cài đặt sẵn trên mọi thiết bị iOS và macOS của hãng Apple, iMessage mang đến công nghệ mã hóa đầu cuối thực sự áp dụng cho tất cả các luồng tin nhắn được truyền tải giữa những người dùng đang sử dụng hệ sinh thái thiết bị của Apple. Mặc dù kiến trúc bảo mật của iMessage sở hữu những điểm mạnh rất đáng kể, nhưng nó vẫn không thể tránh khỏi những giới hạn kỹ thuật quan trọng bắt nguồn từ việc bị trói buộc và gắn kết quá đỗi chặt chẽ với hệ sinh thái đóng kín của Apple.

Chúng ta sẽ cùng nhau [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu) sâu hơn về giao thức mã hóa nội bộ của iMessage, những điểm mù về tính bí mật chuyển tiếp, và đặc biệt là cách mà tính năng sao lưu iCloud đang âm thầm vô hiệu hóa toàn bộ nỗ lực mã hóa của hệ thống. Đồng thời, sự khác biệt giữa bong bóng xanh dương và bong bóng xanh lá cũng sẽ được giải mã dưới góc nhìn của an toàn thông tin.

### Giao thức độc quyền và sự thiếu vắng khả năng kiểm chứng độc lập

Kiến trúc iMessage thực hiện việc triển khai lớp mã hóa đầu cuối cho các tin nhắn được gửi qua lại giữa các thiết bị Apple bằng cách sử dụng một [giao thức bảo mật](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) riêng biệt do chính Apple tự tay thiết kế, chứ họ hoàn toàn không sử dụng giao thức Signal Protocol.

Theo cơ chế này, mỗi một thiết bị Apple sẽ được hệ thống cấp cho một cặp khóa RSA – 1280 và một cặp khóa ECDH – 256 ngay trong quá trình thiết lập cấu hình iMessage. Chiếc [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) sau đó sẽ được hệ thống đẩy lên và lưu trữ tại máy chủ nhận dạng IDS (Identity Directory Service) của Apple; khi muốn liên lạc, một thiết bị khác sẽ phải thực hiện thao tác tải chiếc khóa công khai đó từ IDS về để tiến hành mã hóa cho gói tin nhắn.

Quá trình mã hóa cho tin nhắn văn bản sẽ sử dụng thuật toán AES – 128 và dùng chuẩn ECDSA – 256 để thực thi xác thực; trong khi đó các tệp đính kèm sẽ được mã hóa tách biệt bằng thuật toán AES – 256 mạnh mẽ hơn. Dù hãng Apple đã [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) viết ra các tài liệu kỹ thuật nhằm mô tả chi tiết về kiến trúc hoạt động của iMessage (được công bố trong tài liệu _Apple Platform Security Guide_) và họ cũng hào phóng cho phép một số các đợt kiểm toán độc lập được diễn ra.

Tuy nhiên, một sự thật không thể chối cãi là mã nguồn của iMessage vẫn là một khối mã nguồn đóng kín hoàn toàn – cộng đồng bảo mật hoàn toàn không thể nào xác minh một cách độc lập để xem liệu quy trình triển khai thực tế có đang diễn ra khớp hoàn toàn với những gì mà tài liệu mô tả hay không. Đây chính là điểm khác biệt mang tính chất cơ bản nhất nếu so sánh với nền tảng Signal: Khi mà toàn bộ niềm tin vào độ bảo mật của hệ thống iMessage phải dựa dẫm hoàn toàn vào sự tin tưởng đối với Apple như một tổ chức kinh doanh, chứ không phải dựa trên nền tảng tính minh bạch kỹ thuật có khả năng được kiểm chứng.

Một điểm yếu kỹ thuật đáng chú ý khác là hệ thống iMessage đang thiếu vắng đi thuộc tính _forward secrecy_ (tính bí mật chuyển tiếp) một cách đầy đủ giống như những gì mà Signal Protocol đang sở hữu. Trong khi thuật toán Double Ratchet của Signal liên tục tạo ra một chiếc khóa tin nhắn mới tinh cho mỗi một tin nhắn riêng biệt và ngay lập tức xóa bỏ chiếc khóa cũ đi, nhằm đảm bảo một cách chắc chắn rằng kể cả khi hệ thống khóa thiết bị không may bị kẻ gian xâm phạm, các tin nhắn cũ vẫn không thể nào bị giải mã.

Trái lại, hệ thống iMessage lại sử dụng một chiếc khóa mang tính chất dài hạn để tiến hành mã hóa – điều này dẫn đến một rủi ro lý thuyết là nếu như chiếc khóa riêng RSA hay ECDH của thiết bị không may bị rò rỉ, thì kẻ gian hoàn toàn có thể giải mã được toàn bộ các tin nhắn cũ đã từng bị chúng chặn bắt và ghi lại từ trước đó.

Trên thực tế vận hành, Apple vẫn thường xuyên chủ động luân chuyển hệ thống khóa cho mỗi phiên kết nối, cung cấp một mức độ forward secrecy nhất định nào đó, nhưng do hệ thống không có bất kỳ một bản đặc tả chi tiết công khai nào nên giới bảo mật không thể nào phân tích và đánh giá chính xác được mức độ an toàn đó.

Thêm vào đó, quá trình xác minh danh tính bên trong hệ thống iMessage lại đang bị phụ thuộc một cách hoàn toàn vào máy chủ Apple IDS – điều này có nghĩa là người dùng hoàn toàn không được cung cấp một cơ chế xác minh độc lập nào để tự mình kiểm tra xem chiếc khóa mà họ tải về từ IDS có thực sự là chiếc khóa thuộc về người mà họ đang muốn nhắn tin hay không.

Về mặt lý thuyết kỹ thuật, điều này mở ra một khả năng là Apple hoàn toàn có thể tự mình thực hiện một cuộc tấn công người đứng giữa bằng cách âm thầm thay thế các khóa công khai đang nằm trong IDS, và người dùng sẽ hoàn toàn không có cách nào để phát hiện ra sự giả mạo đó.

Trong thực tế kinh doanh, Apple vẫn luôn một mực khẳng định rằng họ không bao giờ làm điều tồi tệ này và bằng chứng là họ đã rất nhiều lần kiên quyết từ chối các yêu cầu ép buộc cài đặt backdoor của cơ quan thực thi pháp luật. Dẫu vậy, đây vẫn luôn là một điểm khác biệt cực lớn về mô hình xây dựng lòng tin khi đem ra so sánh với kiến trúc của Signal.

Có những luồng ý kiến phản biện từ phía các chuyên gia an ninh hệ thống lập luận rằng, kiến trúc mã hóa tập trung của Apple giúp tối ưu hóa thời lượng pin cho các thiết bị di động, vốn là một ưu tiên hàng đầu của người dùng.

Sự đánh đổi giữa tính minh bạch tuyệt đối và [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) phần cứng mượt mà luôn là một bài toán khó mà Apple đã chọn cách giải quyết theo hướng có lợi cho hệ sinh thái độc quyền của họ.

### Điểm mù iCloud và sự đứt gãy bảo mật đa nền tảng

Điểm yếu mang tính chất lớn nhất và gây ra những hệ quả thực tiễn nghiêm trọng nhất đối với hệ thống bảo mật của iMessage lại chính là tính năng sao lưu iCloud thần thánh. Dựa theo cấu hình mặc định, mọi tin nhắn iMessage đều sẽ được hệ thống tự động sao lưu lên máy chủ đám mây iCloud – và điều đáng nói là bản sao lưu đó _hoàn toàn không được mã hóa đầu cuối_ (nếu như người dùng không chủ động bật tính năng _Advanced Data Protection_ được liên kết với iCloud, một tính năng an toàn cấp cao được Apple tung ra vào cuối năm 2022 nhưng lại bị cấu hình mặc định ở trạng thái tắt).

Cấu hình lỏng lẻo này đồng nghĩa với việc hãng Apple hoàn toàn có quyền lực để tự ý giải mã bản sao lưu iMessage của người dùng và họ bắt buộc phải giao nộp nó khi nhận được các lệnh yêu cầu hợp lệ từ phía tòa án – và sự thật là điều này đã xảy ra vô số lần trong quá khứ. Rất nhiều các cơ quan thực thi pháp luật như FBI đã không ít lần tự hào vì họ đã [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) trong việc truy cập vào nội dung tin nhắn iMessage thông qua các bản sao lưu iCloud, vô hiệu hóa hoàn toàn mọi nỗ lực mã hóa đầu cuối của iMessage.

Đây tuyệt đối không phải là một điểm yếu chỉ tồn tại trên lý thuyết suông mà nó là một sự thật cay đắng đã được ghi lại rõ ràng trong các hồ sơ lưu trữ của tòa án.

Đối với những người dùng có kiến thức và chủ động bật tính năng _Advanced Data Protection,_ họ sẽ giảm thiểu được rủi ro này một cách đáng kể, nhưng đáng buồn thay đây lại không phải là một cấu hình mặc định và có rất nhiều người dùng ngoài kia hoàn toàn không hề biết đến sự tồn tại của tính năng này hay họ cố tình không muốn kích hoạt nó chỉ vì sợ mất đi khả năng nhờ Apple khôi phục lại tài khoản nếu như lỡ quên mật khẩu.

Một kẽ hở nghiêm trọng khác xuất hiện khi người dùng gửi một tin nhắn iMessage đến một thiết bị điện thoại không phải là của hãng Apple (lúc này tin nhắn sẽ hiển thị với giao diện bong bóng màu xanh lá cây thay vì màu xanh dương quen thuộc), khi đó tin nhắn sẽ tự động được hệ thống chuyển đổi định dạng và gửi đi qua đường SMS/MMS thông thường – và tất nhiên là nó hoàn toàn không có bất kỳ một lớp mã hóa nào bảo vệ.

Đây là một điểm thiết kế cực kỳ dễ gây nhầm lẫn và tạo ra ảo giác an toàn cho người dùng: Họ hoàn toàn có thể vẫn đang đinh ninh tin tưởng rằng mình đang gửi tin nhắn bằng iMessage siêu an toàn nhưng thực ra lại đang vô tình gửi đi những đoạn SMS không hề được mã hóa chỉ vì đầu dây bên kia người nhận không dùng thiết bị của Apple.

Các nền tảng như Signal và WhatsApp hoàn toàn miễn nhiễm với vấn đề ngớ ngẩn này bởi vì cơ chế mã hóa của chúng được áp dụng một cách độc lập và không hề phân biệt hệ điều hành hay nền tảng thiết bị.

image: https://nhavan.org/anh/van/mat-ma-hoc-38.jpg

Bù lại những khiếm khuyết đó, một điểm mạnh thực sự không thể chối cãi của hệ thống iMessage là khả năng tích hợp vô cùng sâu sắc với hệ sinh thái bảo mật khép kín của phần cứng Apple. Con chip Secure Enclave (một bộ vi xử lý chuyên dụng chịu trách nhiệm bảo mật phần cứng được tích hợp trong các thiết bị Apple) sẽ đảm nhận trọng trách lưu trữ các chiếc khóa riêng của iMessage và nó sẽ đảm bảo một cách tuyệt đối rằng những chiếc khóa này sẽ không bao giờ có thể bị trích xuất hay rời khỏi thiết bị ngay cả trong kịch bản hệ điều hành bị tin tặc xâm phạm hoàn toàn – đây là một mức độ bảo vệ ở tầng phần cứng vật lý mà có rất ít các hệ sinh thái khác trên thị trường có thể cung cấp ở cùng một mức độ tích hợp đồng bộ như vậy.

Các công nghệ sinh trắc học như Face ID hay Touch ID cũng góp phần bảo vệ quyền truy cập vật lý vào ứng dụng; trong khi tính năng mã hóa toàn bộ đĩa sẽ bảo vệ an toàn cho dữ liệu trong trường hợp thiết bị không may bị đánh cắp hay thất lạc. Tất cả những tính năng bảo mật tối tân này chỉ có thể hoạt động một cách trơn tru và phát huy hiệu quả tốt nhất khi mà [toàn bộ hệ sinh thái](https://nhavan.vn/bai-viet/sac-mau-dai-duong) thiết bị được sử dụng đều là đồ của Apple – đây cũng chính là một luận điểm mạnh mẽ nhất để lên tiếng ủng hộ cho mô hình phát triển đóng kín của Apple khi nhìn từ góc độ đảm bảo an toàn bảo mật tổng thể, dẫu cho người dùng sẽ phải chấp nhận đi kèm với sự đánh đổi về mặt quyền tự chủ công nghệ và khả năng cho phép kiểm chứng chéo độc lập.

## Chiến lược lựa chọn ứng dụng nhắn tin theo từng mô hình rủi ro

Không có bất kỳ một ứng dụng nhắn tin nào có thể vỗ ngực tự xưng là giải pháp tốt nhất và hoàn hảo nhất trong mọi tình huống [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) – việc lựa chọn sử dụng ứng dụng nào bắt buộc phải phụ thuộc hoàn toàn vào việc người dùng phải xác định rõ mô hình đối thủ (threat model) của bản thân, đánh giá các yêu cầu về tính tiện lợi, và xét đến đặc điểm kỹ thuật của những đối tượng mà họ cần liên lạc.

Quyết định này không nên dựa vào cảm tính mà phải được cân nhắc thông qua một lăng kính phân tích rủi ro thực tế. Phần tiếp theo sẽ cung cấp một bản hướng dẫn chi tiết giúp người dùng tự định hướng và lựa chọn công cụ giao tiếp phù hợp nhất dựa trên từng hoàn cảnh cụ thể.

### Giải pháp tối thượng khi bảo mật là ưu tiên sống còn

Trong những hoàn cảnh mà mức độ bảo mật yêu cầu phải được đặt ở mức cao nhất, Signal hiển nhiên là sự lựa chọn không cần phải bàn cãi với những bằng chứng kỹ thuật hoàn toàn có khả năng được kiểm chứng độc lập. Nền tảng này được thiết kế để đặc biệt phù hợp dành cho các nhà báo chuyên viết bài điều tra, các nhà hoạt động đấu tranh cho nhân quyền, các luật sư bảo vệ thân chủ trong các vụ án nhạy cảm, những người dũng cảm đứng ra tố giác tội phạm (whistleblowers), các cá nhân đang phải hoạt động trong những môi trường pháp lý hay chính trị tiềm ẩn rủi ro cực kỳ cao, hay đơn giản là bất kỳ một công dân nào đang mong muốn bảo vệ một cách tuyệt đối nội dung liên lạc cá nhân trước sự dòm ngó của ngay cả chính nhà phát triển ứng dụng.

Hơn thế nữa, Signal cũng là sự lựa chọn duy nhất và đúng đắn nhất khi người dùng có khao khát muốn bảo vệ luôn cả khối lượng siêu dữ liệu chứ không chỉ giới hạn ở nội dung văn bản – bởi vì nguyên tắc là không một ai có quyền được biết họ đang giao tiếp với ai. Dù hoàn hảo là vậy, nhưng Signal vẫn tồn tại những hạn chế mang tính thực tế: Nó ép buộc người dùng phải cung cấp số điện thoại cá nhân để tiến hành đăng ký và số điện thoại của bạn cũng sẽ mặc định hiển thị với người mà bạn đang nhắn tin (trừ phi bạn tìm được cách sử dụng một số điện thoại ảo).

Mạng lưới cộng đồng người dùng của Signal hiện tại vẫn còn nhỏ bé hơn rất nhiều nếu so với các ông trùm như WhatsApp hay Telegram, và sự yếu thế này thể hiện rõ nhất ở nhiều thị trường nằm ngoài khu vực Bắc Mỹ và Tây Âu – rào cản này đã tạo ra một sự ma sát [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai) không hề nhỏ khi người dùng muốn cố gắng thuyết phục và chuyển đổi các đối tác liên lạc của mình sang sử dụng Signal.

### Cân bằng giữa tiện lợi đại chúng và bảo mật nội dung

Ứng dụng WhatsApp lại nổi lên như một sự lựa chọn mang tính thực tiễn cực kỳ tốt dành cho nhóm những người chỉ cần bảo mật an toàn cho phần nội dung của các tin nhắn (chứ không khắt khe về vấn đề siêu dữ liệu) và đồng thời họ lại có một mạng lưới đối tác liên lạc vô cùng rộng lớn đã và đang quen thuộc với hệ sinh thái WhatsApp.

Nội dung của các tin nhắn truyền qua WhatsApp thực sự đã được ứng dụng mã hóa đầu cuối cực kỳ an toàn và ngay cả Meta hay WhatsApp cũng không thể nào đọc được chúng ở trong các điều kiện vận hành bình thường.

Những người dùng cẩn thận khi sử dụng WhatsApp nên ghi nhớ các thao tác: Chủ động bật tính năng thông báo mỗi khi Mã an toàn thay đổi, bắt buộc phải bật mã hóa cho các bản sao lưu đầu cuối (hoặc phương án an toàn nhất là tắt hẳn việc sao lưu đám mây), và quan trọng nhất là phải luôn giữ trong đầu một sự hiểu biết rõ ràng rằng toàn bộ siêu dữ liệu về việc họ đang giao tiếp với những ai sẽ luôn bị tập đoàn Meta khai thác và sử dụng.

Ở một khía cạnh khác, WhatsApp hoàn toàn không phải là một sự lựa chọn khôn ngoan nếu như mô hình đối thủ của người dùng có bao gồm cả kịch bản tập đoàn Meta có thể bị chính phủ ép buộc phải cung cấp dữ liệu người dùng, hay nếu như loại siêu dữ liệu giao tiếp của người dùng mang một tính chất cực kỳ nhạy cảm, hay nếu như tính năng bảo vệ khỏi máy tính hậu [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) là một yếu tố quan trọng (bởi vì tính năng này hiện tại vẫn chưa được nền tảng này tích hợp).

### Sự lựa chọn khi cộng đồng và tiện ích vượt lên trên tính riêng tư

Sự hấp dẫn của Telegram nằm ở chỗ nó cung cấp vô số các tính năng vượt trội mà các ứng dụng đối thủ khác hoàn toàn không có: Khả năng tạo lập các siêu nhóm trò chuyện lên đến 200.000 thành viên, hệ thống kênh phát sóng thông tin cho phép không giới hạn số lượng người theo dõi, mạng lưới bot tự động vô cùng mạnh mẽ, và khả năng tích hợp API tùy biến cực kỳ linh hoạt.

Tất cả những tiện ích tuyệt vời này chính là lý do giải thích tại sao Telegram lại trở nên [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) đến như vậy trong các cộng đồng người dùng trực tuyến, các hội nhóm hoạt động xã hội, các cộng đồng đầu tư tiền điện tử và trong vô vàn các ngữ cảnh sử dụng đông người khác.

Tuy nhiên, người sử dụng Telegram luôn cần phải được cảnh báo và hiểu rõ một sự thật tàn nhẫn: Máy chủ của Telegram biết rõ mồn một nội dung của mọi tin nhắn thông thường mà họ gửi đi và công ty này hoàn toàn có đủ khả năng để cung cấp những nội dung đó khi bị các cơ quan hành pháp ép buộc bằng các yêu cầu pháp lý.

Nếu như yêu cầu bảo mật nội dung thực sự là một đòi hỏi bức thiết, thì tính năng Secret Chat chính là chiếc phao cứu sinh và là tùy chọn an toàn duy nhất có mặt trong Telegram, dẫu cho nó mang theo rất nhiều hạn chế vô cùng khó chịu về mặt tính năng.

### Tối ưu hóa trải nghiệm trong khu vườn đóng của Apple

Hệ thống iMessage mang đến một trải nghiệm nhắn tin vô cùng mượt mà và khả năng bảo mật đầu cuối thực sự tuyệt vời khi nó được vận hành bên trong hệ sinh thái đóng kín của Apple, đặc biệt là khi hệ thống được kết hợp cùng với tính năng bảo vệ Advanced Data Protection. Nếu như tất cả những người mà bạn cần liên lạc giao tiếp đều đang sử dụng đồng nhất các thiết bị iPhone và máy Mac, thì iMessage chính là một sự lựa chọn mang tính tiện lợi tối đa đi kèm với một nền tảng bảo mật rất đáng tin cậy – tuy nhiên, điều này chỉ đúng với điều kiện là các bản sao lưu tin nhắn phải được người dùng cấu hình và quản lý một cách cực kỳ cẩn thận, và bản thân người dùng cũng phải hiểu thấu đáo giới hạn của mô hình bảo mật được xây dựng dựa trên niềm tin tuyệt đối vào Apple.

## Tổng kết về bức tranh an toàn thông tin của các nền tảng giao tiếp số

Tổng hợp lại toàn bộ quá trình phân tích so sánh khắt khe trên bốn ứng dụng hàng đầu, Signal đã khẳng định một cách tuyệt đối vị thế tiêu chuẩn vàng của mình về cả mặt bảo mật kỹ thuật lẫn quyền riêng tư cá nhân: Nền tảng này áp dụng mã hóa đầu cuối một cách mặc định cho mọi luồng giao tiếp, cung cấp một bộ mã nguồn mở hoàn toàn minh bạch để bất kỳ ai cũng có thể kiểm chứng, theo đuổi một chính sách thu thập thông tin tối thiểu đến mức cực đoan và đi tiên phong trong việc tích hợp lớp bảo vệ hậu lượng tử thông qua giao thức PQXDH.

Nền tảng WhatsApp, ở một vị thế khác, cung cấp được khả năng bảo mật nội dung rất tốt trên một quy mô khổng lồ đạt mức tỷ người dùng, nhưng họ lại bắt người dùng phải đánh đổi sự riêng tư của khối siêu dữ liệu để phục vụ cho cỗ máy [kiếm tiền](https://nhavan.vn/bai-viet/thien-tai-kiem-song) mô hình kinh doanh của Meta. Ứng dụng Telegram luôn xây dựng cho mình một hình ảnh công khai về bảo mật cực kỳ mạnh mẽ, nhưng thực tế kiến trúc hạ tầng của họ lại tỏ ra yếu đuối hơn một cách đáng kể – với sự thật là phần lớn các tin nhắn truyền tải qua lại hoàn toàn không được trang bị mã hóa đầu cuối.

Hệ thống iMessage cung cấp một khả năng bảo mật rất tốt khi hoạt động trong khu vườn hệ sinh thái của Apple, nhưng hệ thống này lại phụ thuộc quá nhiều vào niềm tin đặt vào nhà sản xuất Apple và nó rất dễ bị vô hiệu hóa hoàn toàn mọi lớp giáp bảo vệ chỉ bởi tính năng sao lưu iCloud mặc định.

Cuối cùng, để có thể đưa ra một lựa chọn ứng dụng nhắn tin thật sự phù hợp, người dùng đòi hỏi phải có một sự hiểu biết thấu đáo và tường tận về mô hình đối thủ của chính bản thân mình, chứ tuyệt đối không bao giờ được phép chỉ nghe và tin theo những lời tuyên bố mang đầy tính chất marketing hào nhoáng của các nhà phát triển.

Sự khác biệt thực sự tạo nên đẳng cấp bảo mật không nằm ở thuật ngữ _mã hóa đầu cuối_ rỗng tuếch, mà nó được cấu thành từ hàng loạt các chi tiết thiết kế kỹ thuật: Đó là tính năng mặc định hay chỉ là một tùy chọn bị ẩn giấu; nó bảo vệ tất cả mọi luồng giao tiếp hay chỉ bảo vệ nhỏ giọt một số ít; nó che giấu nội dung hay là bảo vệ được cả hệ thống siêu dữ liệu; nó cung cấp một bộ mã nguồn mở để thế giới có thể kiểm chứng hay nó bắt người dùng phải đặt trọn niềm tin mù quáng vào một tổ chức; và cuối cùng, chính sách thu thập dữ liệu của nó đang phục vụ lợi ích của người dùng hay đang phục vụ cho túi tiền của mô hình kinh doanh.

Việc hiểu thấu đáo những chi tiết kỹ thuật cốt lõi đó mới chính là yếu tố quyết định cuối cùng giúp bạn nhận ra rằng bản thân mình đang thực sự bảo vệ những gì và mình đang [đặt niềm tin](https://nhavan.vn/bai-viet/niem-tin-vo-than) vào tổ chức nào.

image: https://nhavan.org/anh/van/mat-ma-hoc-36.jpg