---
pubDatetime: 2020-11-10T10:10:00Z
title: Bảo mật siêu dữ liệu và giới hạn của mã hóa đầu cuối
description: Siêu dữ liệu – thông tin về ai liên lạc với ai, khi nào, tần suất và từ đâu – có thể tiết lộ nhiều thông tin nhạy cảm hơn nội dung tin nhắn, và mã hóa đầu cuối hoàn toàn không bảo vệ siêu dữ liệu trong phần lớn triển khai thực tế.
image: https://nhavan.org/anh/van/mat-ma-hoc-03.jpg
tags:
  - bao mat
  - mat ma hoc
  - sieu du lieu
  - metadata
  - sealed sender
  - signal protocol
  - traffic analysis
  - private contact discovery
  - tor
  - vpn
  - nsa
  - prism
  - quyen rieng tu
  - push notification surveillance
  - nguyen dan nguyen
  - nghien cuu bao mat
  - bao mat sieu du lieu
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Siêu dữ liệu – thông tin về ai liên lạc với ai, khi nào, tần suất và từ đâu – có thể tiết lộ nhiều thông tin nhạy cảm hơn nội dung tin nhắn, và mã hóa đầu cuối hoàn toàn không bảo vệ siêu dữ liệu trong phần lớn triển khai thực tế._

## Bức tranh toàn cảnh về quyền riêng tư và sự lên ngôi của siêu dữ liệu

Trong cuộc chiến bảo vệ [quyền riêng tư](https://nhavan.vn/bai-viet/rieng-tu-ai) trên không gian mạng, mã hóa đầu cuối thường được ca tụng như một tấm khiên bất khả chiến bại, một giải pháp công nghệ hoàn hảo nhằm bảo vệ những bí mật thầm kín nhất của con người. Thực tế đã chứng minh, khi giao thức Signal Protocol tiến hành mã hóa một dòng tin nhắn được gửi từ thiết bị của Mỹ Anh đến thiết bị của Đan Nguyên, nội dung của bức thông điệp đó sẽ lập tức biến thành một chuỗi ký tự vô nghĩa, hoàn toàn không thể bị giải mã hay đọc trộm bởi bất kỳ một bên thứ ba nào đang rình rập trên mạng internet.

Thế nhưng, đằng sau bức màn an toàn rực rỡ đó lại tồn tại một giới hạn vô cùng cơ bản nhưng lại rất hiếm khi được các tập đoàn công nghệ đưa ra thảo luận công khai: Sự khác biệt một trời một vực giữa khái niệm bảo mật nội dung và khái niệm bảo mật siêu [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con).

Mặc dù nội dung tin nhắn đã được khóa chặt, nhưng hàng loạt các thông tin xoay quanh cuộc trò chuyện đó vẫn ngang nhiên tồn tại dưới một định dạng hoàn toàn có thể quan sát được bằng các [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) phân tích lưu lượng mạng: Sự thật không thể chối cãi rằng Mỹ Anh và Đan Nguyên đang duy trì một kênh liên lạc với nhau, thời điểm chính xác mà cuộc hội thoại diễn ra, tần suất trao đổi thông điệp dày đặc hay thưa thớt, kích thước tổng thể của các gói tin, và đặc biệt là địa chỉ IP định vị vị trí địa lý của cả hai thiết bị đầu cuối.

Toàn bộ khối lượng thông tin kỹ thuật tưởng chừng như vô hại này được giới chuyên môn gọi chung bằng thuật ngữ _siêu dữ liệu,_ và sức mạnh thực sự của nó có thể tiết lộ nhiều thông tin nhạy cảm về đời tư của một [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) hơn những gì mà xã hội có thể tưởng tượng.

Một lời khẳng định đanh thép và đầy ám ảnh từng được thốt ra bởi cựu giám đốc của hai cơ quan tình báo quyền lực nhất Hoa Kỳ, NSA và CIA, ông Michael Hayden, đã tóm gọn sức mạnh tàn khốc của siêu dữ liệu: _Chúng tôi giết người dựa trên siêu dữ liệu._ Câu nói nổi tiếng này không phải là một lời nói đùa, mà nó phản ánh một thực tế vô cùng khắc nghiệt trong nghiệp vụ phân tích tình báo hiện đại: Chỉ cần nắm trong tay một lượng siêu dữ liệu đủ lớn về một cá nhân – bao gồm danh sách những người họ thường xuyên gọi điện, thời điểm thực hiện cuộc gọi, thời lượng của mỗi lần liên lạc, và vị trí địa lý nơi cuộc gọi được bắt đầu – các chuyên gia phân tích hoàn toàn có thể phác họa nên một bức tranh chi tiết đến rợn người về cuộc sống [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep), các mối quan hệ xã hội chằng chịt, những niềm tin chính trị sâu kín và thói quen hành vi hàng ngày của mục tiêu mà không bao giờ cần phải trực tiếp nghe trộm hay đọc lén một dòng tin nhắn nào.

Đây tuyệt đối không phải là một kỹ thuật tình báo chỉ tồn tại trên lý thuyết giả thuyết: Vào năm 2013, thế giới đã chấn động trước những tiết lộ động trời của Edward Snowden về các chương trình giám sát hàng loạt quy mô toàn cầu như PRISM và XKeyscore, và sự thật phũ phàng là những hệ thống khổng lồ này được thiết kế để chuyên đi thu thập chủ yếu là các siêu dữ liệu viễn thông, chứ không tập trung vào việc bẻ khóa nội dung của các tin nhắn đã được [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich).

Sự thiếu đồng đều giữa mức độ bảo mật kỹ thuật dành cho nội dung và sự lỏng lẻo trong việc bảo vệ siêu dữ liệu là lý do cốt lõi giải thích tại sao việc giảm thiểu rò rỉ siêu dữ liệu ngay từ giai đoạn thiết kế kỹ thuật – chứ không chỉ trông chờ vào các rào cản chính sách [pháp lý](https://nhavan.vn/bai-viet/tieu-chuan-hop-ly) – lại mang một tầm quan trọng sống còn đối với sự tồn vong của quyền riêng tư cá nhân.

image: https://nhavan.org/anh/van/bao-mat-sieu-du-lieu-02.jpg

## Khái niệm siêu dữ liệu và sức mạnh vô hình của công nghệ phân tích hành vi

Để có thể xây dựng những chiến lược phòng thủ hiệu quả, bước đầu tiên và quan trọng nhất là phải định nghĩa một cách chính xác siêu dữ liệu là gì và tại sao nó lại sở hữu sức mạnh đáng sợ đến vậy. Trong lĩnh vực [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) điện tử, siêu dữ liệu được hiểu một cách đơn giản là tất cả mọi thông tin có liên quan đến một cuộc giao tiếp, ngoại trừ phần nội dung cốt lõi của chính cuộc giao tiếp đó.

Lấy ví dụ trong một ứng dụng nhắn tin điện tử thông thường, siêu dữ liệu sẽ bao trùm lên hàng loạt các thông số kỹ thuật như: Địa chỉ nhận dạng của người gửi và người nhận, thời điểm chính xác khi gói tin được đẩy đi và cập bến, kích thước đo bằng byte của tin nhắn văn bản và các tệp tin đính kèm, địa chỉ IP mạng của cả bên gửi lẫn bên nhận, thông tin về loại thiết bị phần cứng đang được sử dụng, và đặc biệt nhất là mẫu giao tiếp hành vi – bao gồm tần suất nhắn tin, khoảng thời gian ưa thích trong ngày để liên lạc, và các nhóm liên lạc thường xuyên tương tác.

Sức mạnh thực sự của các thuật toán phân tích siêu dữ liệu nằm ở sự đơn giản của nó nhưng lại có khả năng bóc trần những thông tin cực kỳ nhạy cảm theo những phương thức không hề mang tính trực quan. Hãy xem xét một số ví dụ thực tiễn để thấy rõ sự nguy hiểm này: Nếu siêu dữ liệu cho thấy một cá nhân gọi điện thoại cho một bác sĩ chuyên khoa ung thư vào ngày thứ Hai, tiếp đó gọi cho công ty bảo hiểm y tế vào ngày thứ Ba, và cuối cùng gọi điện cho những người thân trong gia đình vào ngày thứ Tư – thì chính khối lượng siêu dữ liệu này đã tiết lộ một khả năng rất cao rằng người này vừa nhận được một kết quả chẩn đoán mắc [bệnh ung thư](https://nhavan.vn/bai-viet/ham-luong-cafe), ngay cả khi không có bất kỳ một cuộc gọi nào trong chuỗi sự kiện trên bị ghi âm lại nội dung.

Tương tự, nếu một vị luật sư liên tục duy trì các cuộc gọi dày đặc cho một nhân chứng quan trọng trong một vụ án cụ thể, rồi đột ngột cắt đứt liên lạc và bắt đầu chuyển hướng gọi cho một vị luật sư khác hoạt động trong cùng một lĩnh vực chuyên môn – thì mẫu siêu dữ liệu này có thể tiết lộ về một sự bất đồng nghiêm trọng trong chiến lược pháp lý đang diễn ra mà hoàn toàn không cần phải biết nội dung thực sự của các [cuộc trò chuyện](https://nhavan.vn/bai-viet/tro-chuyen-cuoi-doi) đó là gì.

Hay trong lĩnh vực báo chí, nếu một nhà báo duy trì liên lạc thường xuyên với một quan chức chính phủ cấp cao trong suốt nhiều tuần lễ liên tục – thì siêu dữ liệu đã tự nó phơi bày một [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) trao đổi nguồn tin có thể cực kỳ nhạy cảm mà cơ quan điều tra không cần phải nắm được bất kỳ thông tin nào đã được hai bên chia sẻ với nhau.

Các ý kiến [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) thường cho rằng suy luận từ siêu dữ liệu chỉ là những phỏng đoán mang tính xác suất và không thể được dùng làm bằng chứng kết tội trước tòa.

Tuy nhiên, trong bối cảnh các cơ quan tình báo cần khoanh vùng mục tiêu để tiến hành giám sát chuyên sâu, những phỏng đoán có cơ sở này chính là manh mối đầu tiên và quan trọng nhất để họ quyết định tung ra các công cụ bẻ khóa đắt tiền nhằm vào thiết bị của mục tiêu.

image: https://nhavan.org/anh/van/mat-ma-hoc-03.jpg

Nhằm chứng minh một cách khoa học về khả năng xâm phạm quyền riêng tư của siêu dữ liệu, một nhóm nghiên cứu bao gồm các chuyên gia Mayer, Mutchler và Mitchell đến từ Đại học Stanford danh tiếng đã tiến hành một công trình nghiên cứu mang tên MetaPhone vào năm 2016.

Nhóm nghiên cứu này đã thu thập một lượng lớn siêu dữ liệu điện thoại từ 823 tình nguyện viên và [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) áp dụng các thuật toán máy học để suy ra các thông tin nhạy cảm về đời tư của họ chỉ dựa vào phân tích mẫu cuộc gọi.

Kết quả thu được thật sự đáng báo động: Các nhà khoa học đã có thể suy luận chính xác về tình trạng y tế (dựa trên việc liên lạc với các bác sĩ chuyên khoa cụ thể), các quan điểm tôn giáo và hệ [tư tưởng](https://nhavan.vn/bai-viet/nghi-ngo-nhan-thuc) chính trị, tình trạng tài chính cá nhân, các rắc rối pháp lý đang gặp phải và thậm chí là tình trạng của các mối quan hệ tình cảm cá nhân với một độ chính xác đáng kinh ngạc – và tất cả những kết quả này đều được suy ra chỉ từ việc phân tích dữ liệu _ai gọi cho ai và gọi khi nào,_ hoàn toàn không hề có sự xuất hiện của bất kỳ nội dung đàm thoại nào.

## Xây dựng đồ thị xã hội và nhận diện các mạng lưới ngầm

Sự nguy hiểm của siêu dữ liệu không chỉ dừng lại ở cấp độ cá nhân, mà nó còn là công cụ đắc lực nhất để xây dựng nên một _đồ thị xã hội_ khổng lồ, mô tả chi tiết toàn bộ mạng lưới các mối quan hệ phức tạp của một con người trong [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai). Dưới góc độ của một chuyên gia phân tích dữ liệu lớn, một đồ thị xã hội được xây dựng từ siêu dữ liệu thậm chí còn mang lại một giá trị phân tích cao hơn rất nhiều so với việc phân tích nội dung văn bản thuần túy bởi vì hai lý do mang tính nền tảng.

Trước tiên, theo đặc tính [tâm lý học](https://nhavan.vn/bai-viet/cai-thien-tu-trong) hành vi, mọi người thường có xu hướng không giao tiếp với tần suất cao đối với những người hoàn toàn xa lạ – do đó, tần suất liên lạc đóng vai trò như một biến số đại diện tuyệt vời nhất để đo lường mức độ thân thiết của một mối quan hệ. Kế tiếp, không giống như nội dung tin nhắn vốn có thể dễ dàng bị con người nói dối, giả mạo hay cố tình làm lộn xộn để đánh lừa các thuật toán phân tích ngữ nghĩa, một đồ thị xã hội được vẽ nên từ siêu dữ liệu viễn thông là những con số vật lý không thể bị làm giả.

Các phương pháp phân tích đồ thị xã hội cho phép các cơ quan chức năng có thể dễ dàng nhận dạng được các cá nhân đang là thành viên ẩn danh trong các tổ chức, các hội nhóm chính trị hay tôn giáo cực đoan – và sự nhận dạng này hoàn toàn không phải thông qua việc đọc trộm nội dung [tuyên truyền](https://nhavan.vn/bai-viet/tuyen-truyen-vu-khi), mà là thông qua việc tìm kiếm các mẫu liên lạc chung giữa các thành viên.

Một trong những kỹ thuật phân tích lợi hại nhất được áp dụng trên đồ thị xã hội là _homophily_ (xu hướng thích liên lạc với những người có đặc điểm tương đồng), cho phép các thuật toán máy học có thể suy luận ra những niềm tin sâu kín, [hệ tư tưởng chính trị](https://nhavan.vn/bai-viet/ranh-gioi-antisemitism) và hành vi cá nhân dựa trên việc phân tích đặc điểm của những người mà một cá nhân thường xuyên kết nối liên lạc nhất.

Thêm vào đó, kỹ thuật _structural equivalence_ (tương đương cấu trúc) có khả năng xác định chính xác những cá nhân đang đóng những vai trò xã hội tương tự nhau (như người đứng ra tổ chức sự kiện, hay những người chuyên làm môi giới thông tin) thông qua việc phân tích vị trí tọa độ của họ trong không gian đồ thị mạng lưới mà hoàn toàn không cần phải biết họ đang bàn bạc về nội dung gì.

Hai chương trình giám sát khét tiếng của Cơ quan An ninh Quốc gia Hoa Kỳ (NSA) là PRISM và các hệ thống thu thập siêu dữ liệu hàng loạt khác đã và đang sử dụng chính xác các kỹ thuật phân tích đồ thị này. Các tài liệu mật do Snowden tiết lộ đã vạch trần một sự thật rằng NSA đã tiến hành thu thập siêu dữ liệu điện thoại của hàng triệu công dân Mỹ, sau đó sử dụng các thuật toán phân tích đồ thị xã hội để xác định các cá nhân nằm cách các mục tiêu tình báo đã biết trong khoảng _hai hay ba bước_ liên kết mạng lưới.

Hệ quả của thuật toán giám sát này vô cùng đáng sợ: Điều đó có nghĩa là nếu bạn chỉ đơn thuần là có liên lạc với một người, và người đó lại có liên lạc với một đối tượng mà NSA đang đặc biệt quan tâm, thì ngay lập tức, bạn hoàn toàn có nguy cơ bị đưa vào danh sách giám sát đặc biệt ngay cả khi bản thân bạn không hề có bất kỳ một hành vi phạm pháp nào và không phải là mục tiêu điều tra ban đầu.

## Các tầng rò rỉ siêu dữ liệu và mức độ bảo vệ của các ứng dụng nhắn tin

Một khi đã bước chân vào thế giới của các ứng dụng nhắn tin [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so), siêu dữ liệu sẽ không bị rò rỉ tại một điểm duy nhất, mà nó sẽ chảy ra từ nhiều lỗ hổng khác nhau nằm ở các tầng kiến trúc khác nhau: Tầng ứng dụng (nơi các thông tin được ứng dụng chủ động thu thập và gửi lên hệ thống máy chủ), tầng mạng lưới (nơi các thông tin kỹ thuật có thể bị nhìn thấy trong các gói lưu lượng mạng truyền tải), và tầng hệ điều hành (nơi các thông tin mà nền tảng hệ điều hành di động có đặc quyền tiếp cận).

Việc hiểu rõ đặc điểm của từng tầng rò rỉ này là vô cùng quan trọng để đánh giá mức độ cam kết bảo vệ quyền riêng tư thực sự của các tập đoàn công nghệ lớn.

Một số chuyên gia an ninh mạng thường phản biện rằng không thể đòi hỏi một ứng dụng hoàn toàn không phát sinh siêu dữ liệu, bởi vì nếu không có siêu dữ liệu thì các thiết bị mạng định tuyến không thể biết cách chuyển tiếp gói tin, và máy chủ không thể xác định được người nhận để gửi thông báo. Lập luận này hoàn toàn đúng đắn về mặt kỹ thuật, tuy nhiên, điều mà cộng đồng bảo mật lên án không phải là sự tồn tại của siêu dữ liệu, mà là hành vi cố tình thu thập, lưu trữ vô thời hạn và khai thác trái phép các siêu dữ liệu không cần thiết cho [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) định tuyến cơ bản của một số nhà cung cấp dịch vụ.

### Cuộc chiến tối thiểu hóa dữ liệu

Ở phạm vi của tầng ứng dụng, siêu dữ liệu được định nghĩa là những khối thông tin mà phần mềm ứng dụng trên điện thoại chủ động thiết kế để gửi lên máy chủ trung tâm của nhà phát triển. Chính tại tầng kiến trúc này, sự khác biệt về triết lý thiết kế và mô hình kinh doanh giữa các ứng dụng nhắn tin thể hiện một cách rõ ràng và trực tiếp nhất.

Ứng dụng Signal nổi lên như một điểm sáng khi nó thực hiện việc tối thiểu hóa việc thu thập siêu dữ liệu ở tầng này một cách đáng kể và triệt để hơn rất nhiều so với các ứng dụng đối thủ khác.

Khối lượng thông tin ít ỏi mà máy chủ Signal có thể biết về một người dùng chỉ bao gồm: Số điện thoại (được dùng để xác thực và đăng ký tài khoản); mốc thời gian đăng ký khởi tạo tài khoản; và mốc ngày đăng nhập vào hệ thống gần nhất. Đáng kinh ngạc hơn, hệ thống máy chủ Signal _hoàn toàn không_ thể biết được: Danh sách liên lạc cá nhân của người dùng (tính năng này được xử lý hoàn toàn khép kín thông qua công nghệ Private Contact Discovery, một kỹ thuật mật mã phần cứng đặc biệt); thông tin ai đang nhắn tin với ai (được che giấu thông qua tính năng Sealed Sender); nội dung chi tiết của các tin nhắn; thời điểm chính xác đến từng giây mà một tin nhắn được gửi đi (hệ thống chỉ cần biết một khoảng thời gian xấp xỉ để phục vụ cho việc định tuyến mạng); hay thậm chí là kích thước thực sự của tin nhắn sau khi nó đã trải qua quá trình độn padding.

Tính năng _Người gửi được niêm phong_ (Sealed Sender) chính là một trong những đóng góp kỹ thuật mang tính cách mạng và quan trọng nhất của kiến trúc Signal Protocol trong nỗ lực bảo vệ siêu dữ liệu ở tầng ứng dụng. Trong các mô hình định tuyến thông thường, khi một tin nhắn điện tử được gửi đi, máy chủ trung tâm bắt buộc phải biết rõ cả địa chỉ của người gửi lẫn người nhận để có thể định tuyến gói tin một cách chính xác.

Tuy nhiên, công nghệ Sealed Sender đã cho phép ứng dụng có thể ẩn danh hóa hoàn toàn danh tính của người gửi: Bản thân bản mã của tin nhắn sẽ được bao bọc thêm một lần nữa bên trong một lớp mã hóa bổ sung sử dụng chính chiếc [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) của người nhận, từ đó che giấu hoàn toàn danh tính của người gửi khỏi tầm mắt của hệ thống máy chủ Signal.

Nhờ thiết kế này, máy chủ trung gian chỉ có thể nhìn thấy _đích đến_ (địa chỉ của thiết bị người nhận) mà hoàn toàn mù lòa trước thông tin _từ đâu đến_ (địa chỉ của thiết bị người gửi). Khi gói tin đến nơi, người nhận sẽ tiến hành giải mã lớp vỏ bọc bên ngoài và qua đó biết được chính xác ai là người gửi; trong khi đó, máy chủ hoàn toàn không có bất kỳ một bằng chứng kỹ thuật nào để biết được điều đó.

Mặc dù tính năng Sealed Sender rất ưu việt, nhưng nó không phải là một giải pháp ẩn danh hóa người gửi một cách tuyệt đối và hoàn hảo: Hệ thống máy chủ Signal thực chất vẫn phải nhận được một kết nối mạng được thiết lập từ địa chỉ IP của người gửi, chỉ là ở lớp giao thức ứng dụng không hề chứa thông tin danh tính của họ.

Nếu một kẻ tấn công sở hữu quyền lực vô biên, kiểm soát được cả máy chủ Signal lẫn toàn bộ hạ tầng mạng viễn thông, chúng hoàn toàn có thể sử dụng các thuật toán tương quan hóa địa chỉ IP và thời điểm phát sinh kết nối để suy luận ngược ra danh tính của người gửi. Có thể nói, Sealed Sender là một lớp bảo vệ xuất sắc trước một mô hình đối thủ trong đó máy chủ Signal bị xem là một bên không đáng tin cậy, nhưng nó lại hoàn toàn bất lực và không thể bảo vệ người dùng trước một đối thủ có khả năng kiểm soát toàn bộ cơ sở hạ tầng mạng viễn thông quốc gia.

image: https://nhavan.org/anh/van/bao-mat-sieu-du-lieu-01.jpg

Trái ngược với triết lý của Signal, ứng dụng WhatsApp của Meta lại tiến hành thu thập một lượng siêu dữ liệu khổng lồ hơn rất nhiều ở tầng ứng dụng: Họ hút toàn bộ danh sách liên lạc (bao gồm số điện thoại của tất cả mọi người có trong danh bạ thiết bị); lưu trữ thông tin hồ sơ của tất cả các liên lạc đó; ghi chép chi tiết siêu dữ liệu của các cuộc gọi (ai đã gọi cho ai, vào thời điểm nào, và thời lượng cuộc gọi kéo dài bao lâu); thu thập thông tin phần cứng thiết bị một cách cực kỳ chi tiết; và phân tích các mẫu hoạt động hành vi (ghi nhận khi nào người dùng đang trong trạng thái trực tuyến, tần suất mở ứng dụng sử dụng).

Điều đáng lo ngại là toàn bộ khối lượng thông tin khổng lồ này đều được WhatsApp chia sẻ thẳng với công ty mẹ Meta và sau đó được tích hợp sâu vào bên trong hồ sơ theo dõi quảng cáo Meta của người dùng, bất kể việc những người dùng đó có đang sử dụng các nền tảng [mạng xã hội](https://nhavan.vn/bai-viet/bao-chi-tut-hau) Facebook hay Instagram hay không.

Ở một mức độ xâm phạm riêng tư tồi tệ hơn, ứng dụng Telegram lại tiến hành thu thập và lưu trữ vĩnh viễn trên các máy chủ [đám mây](https://nhavan.vn/bai-viet/y-thuc-dam-may) của mình: Toàn bộ nội dung của tất cả các tin nhắn thông thường (không sử dụng chế độ trò chuyện bí mật); chi tiết siêu dữ liệu tin nhắn bao gồm danh tính người gửi, người nhận, thời điểm gửi; danh sách liên lạc cá nhân; lịch sử tham gia của người dùng vào các hội nhóm và kênh truyền thông; cùng với thời gian hoạt động trực tuyến.

Có thể khẳng định rằng, đây là lượng siêu dữ liệu bị thu thập lớn nhất trong số bốn ứng dụng nhắn tin [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong), bởi vì hệ thống của Telegram ngang nhiên lưu trữ cả nội dung văn bản thô lẫn siêu dữ liệu hành vi trên các máy chủ mà nhân viên của họ hoàn toàn có khả năng truy cập được.

### Tầng mạng viễn thông và thách thức từ các kỹ thuật phân tích lưu lượng

Ngay cả trong kịch bản hệ thống đã áp dụng công nghệ mã hóa đầu cuối hoàn hảo nhất ở tầng ứng dụng, thì không gian của tầng mạng viễn thông vẫn luôn tồn tại những rò rỉ siêu dữ liệu không thể tránh khỏi. Địa chỉ IP của thiết bị người dùng là một dạng thông tin kỹ thuật không thể nào bị che giấu hoàn toàn mỗi khi thiết bị cần thiết lập một kết nối với máy chủ ứng dụng: Bởi vì theo nguyên tắc của giao thức TCP/IP, máy chủ bắt buộc phải biết được địa chỉ IP nguồn để có thể gửi các gói tin phản hồi trở lại.

Địa chỉ IP vật lý này hoàn toàn có thể được sử dụng để liên kết và định vị vị trí địa lý của người dùng ở một mức độ xấp xỉ (có thể chi tiết đến mức độ thành phố hoặc nhận diện được nhà cung cấp dịch vụ mạng đang sử dụng), và trong môi trường pháp lý của rất nhiều quốc gia, các nhà cung cấp dịch vụ mạng internet hoàn toàn có thể bị cơ quan chức năng yêu cầu cung cấp các thông tin nhận dạng cá nhân có liên quan trực tiếp đến một địa chỉ IP cụ thể khi có lệnh của tòa án.

Phân tích lưu lượng mạng là một kỹ thuật tấn công vô cùng nguy hiểm, cho phép kẻ thù có thể suy ra các thông tin nhạy cảm từ việc phân tích các đặc điểm thống kê của luồng lưu lượng mạng đang truyền tải như: Thời điểm gói tin xuất hiện, kích thước của từng gói tin và tần suất lặp lại của chúng – mà hoàn toàn không bao giờ cần phải bẻ khóa để đọc nội dung.

Ngay cả khi toàn bộ lưu lượng dữ liệu đã được mã hóa chặt chẽ, một trạm quan sát mạng nằm dưới sự kiểm soát của kẻ tấn công (ví dụ như một trạm phát sóng Wi – Fi giả mạo hoặc một bộ định tuyến bị hack) vẫn có thể dễ dàng quan sát được: Thời điểm chính xác khi nào người dùng bắt đầu kết nối với máy chủ ứng dụng; kích thước xấp xỉ của các luồng giao tiếp dữ liệu; các mẫu thời gian đặc trưng của quá trình trao đổi (ví dụ: Luồng dữ liệu của một cuộc trò chuyện văn bản sẽ có mẫu lưu lượng hoàn toàn khác biệt so với luồng dữ liệu của một cuộc gọi video); và thu thập toàn bộ các địa chỉ IP của tất cả các bên tham gia kết nối.

Nhằm đối phó với những cặp mắt dò xét này, Padding (kỹ thuật đệm kích thước) là một biện pháp phòng vệ kỹ thuật mà ứng dụng Signal đang sử dụng nhằm mục đích che giấu đi kích thước thực sự của một tin nhắn: Trước khi trải qua quá trình mã hóa, mọi tin nhắn văn bản đều sẽ được hệ thống chèn thêm các byte dữ liệu giả mạo (đệm padding) để đẩy kích thước của nó lên thành một bội số chẵn của 160 byte, từ đó che giấu đi độ dài thật sự của nội dung.

Biện pháp kỹ thuật này giúp ngăn chặn các trạm quan sát mạng suy ra được độ dài của tin nhắn gốc và từ đó thu thập được các thông tin có giá trị về mặt nội dung (lấy một ví dụ đơn giản: Một tin nhắn có độ dài khác thường mang nội dung _cuộc họp bị hủy vì lý do y thì z_ khi so sánh với một tin nhắn cực ngắn chỉ mang nội dung _ok_ hoàn toàn có thể bị suy luận ra thông qua việc phân tích kích thước gói tin chưa được đệm).

Mặc dù vậy, kỹ thuật đệm padding cũng không phải là một chiếc áo tàng hình che giấu được hoàn toàn các mẫu giao tiếp – nó chỉ có tác dụng ẩn đi kích thước của từng tin nhắn cụ thể mà thôi.

Có những ý kiến phản biện về kỹ thuật đệm padding cho rằng việc cố tình làm phình to kích thước của mọi gói tin sẽ gây ra sự [lãng phí](https://nhavan.vn/bai-viet/quy-tac-5-gio) băng thông mạng cực kỳ lớn, đặc biệt là đối với các quốc gia đang phát triển nơi mà cước phí dữ liệu di động vẫn còn đắt đỏ. Dẫu sự lãng phí là có thật, nhưng các nhà phát triển Signal vẫn kiên định với giải pháp này, bởi họ tin rằng việc người dùng phải trả thêm một chút tiền cước viễn thông vẫn rẻ hơn rất nhiều so với cái giá phải trả khi bị xâm phạm quyền riêng tư bởi các hệ thống giám sát tự động.

### Tầng hệ điều hành di động và lỗ hổng từ các dịch vụ thông báo đẩy

Trong thế giới điện thoại thông minh hiện đại, Thông báo đẩy (push notifications) là một tầng siêu dữ liệu cực kỳ quan trọng trong thực tế nhưng lại rất ít khi được các chuyên gia đưa ra bàn luận. Đa phần các dòng điện thoại thông minh hiện nay đều bị ép buộc phải sử dụng các dịch vụ thông báo đẩy mang tính chất tập trung: Đó là hệ thống Firebase Cloud Messaging (FCM) do Google vận hành dành cho [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) Android và hệ thống Apple Push Notification Service (APNs) của Apple dành riêng cho các thiết bị iOS.

Về mặt cơ chế, mỗi khi có một tin nhắn mới được gửi đến, máy chủ ứng dụng sẽ phải tạo ra một thông báo và gửi nó đi qua cổng FCM/APNs để các hệ thống này chuyển tiếp đến màn hình thiết bị của người dùng.

Cấu trúc kỹ thuật này đồng nghĩa với việc hai gã khổng lồ Google và Apple luôn luôn biết được chính xác _khi nào_ và _bao nhiêu lần_ một người dùng đã nhận được các thông báo phát ra từ một ứng dụng cụ thể – mặc dù họ không thể nào biết được phần nội dung đã được mã hóa bên trong.

Trong bối cảnh của các hoạt động tình báo và công tác thực thi [pháp luật](https://nhavan.vn/bai-viet/do-luong-phap-luat), những mẩu thông tin về thời điểm xuất hiện của các thông báo này hoàn toàn có thể cung cấp một bức tranh bối cảnh vô cùng quan trọng cho các nhà điều tra. Trên thực tế, đã có một số cơ quan thực thi pháp luật gửi các văn bản yêu cầu chính thức đến trụ sở của Apple và Google để đòi hỏi họ phải trích xuất và cung cấp các danh sách Apple ID hay các tài khoản Google đã từng nhận được thông báo từ một số ứng dụng cụ thể nào đó – kỹ thuật điều tra theo dõi này được giới an ninh mạng gọi bằng thuật ngữ _push notification surveillance_ (giám sát thông báo đẩy) và mức độ nghiêm trọng của nó đã từng được Thượng nghị sĩ Ron Wyden công khai báo cáo trước công luận vào năm 2023.

Nhằm thoát khỏi sự kìm kẹp này, ứng dụng Signal đã tiên phong chuyển sang sử dụng công nghệ _Web Push_ (nhằm thay thế cho FCM/APNs) trên một số nền tảng hệ điều hành và thiết kế lại cấu trúc của các thông báo nhằm mục đích tối thiểu hóa đến mức thấp nhất các thông tin kỹ thuật tiết lộ cho hệ thống của Google và Apple: Giờ đây, các thông báo được gửi đi từ máy chủ Signal đến thiết bị của người dùng đều đã được mã hóa hoàn toàn và tuyệt đối không chứa bất kỳ một thông tin nào liên quan đến người gửi hay nội dung.

Tuy nhiên, một sự thật phũ phàng vẫn tồn tại là thực tế _có một thông báo vừa mới xuất hiện_ vẫn bị hệ thống log của Google/Apple ghi nhận lại.

## Những giới hạn mang tính chất vật lý và nỗ lực tìm kiếm giải pháp ẩn danh

Chúng ta phải thừa nhận một giới hạn cơ bản về mặt kỹ thuật mang tính chất vật lý đối với công cuộc bảo vệ siêu dữ liệu trong các hệ thống giao tiếp thực dụng hiện đại: _Để một cuộc giao tiếp có thể xảy ra thành công trên mạng lưới internet, hệ thống định tuyến bắt buộc phải biết được tin nhắn đó cần đi đến đâu._ [Nghịch lý](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) này tạo ra một sự mâu thuẫn mang tính chất nền tảng không thể hòa giải giữa khả năng duy trì giao tiếp tốc độ cao và việc bảo mật tuyệt đối siêu dữ liệu.

Trong [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu), một giải pháp mang tính lý thuyết cổ điển nhằm giải quyết bài toán bảo vệ siêu dữ liệu đã được đề xuất với tên gọi _Mix Networks_ (mạng lưới trộn), một khái niệm được nhà khoa học David Chaum đưa ra từ tận năm 1981.

Bên trong kiến trúc của một mạng lưới trộn, các gói tin nhắn sẽ được hệ thống mã hóa qua nhiều lớp liên tiếp (tương tự như cấu trúc của một củ hành tây), và sau đó được gửi đi qua một chuỗi các trạm chuyển tiếp trung gian (mix nodes), nơi mà mỗi một trạm trung gian chỉ có khả năng biết được gói tin đến từ trạm nào và nó cần phải đi tiếp đến trạm nào, mà hoàn toàn không thể biết được đích đến cuối cùng nằm ở đâu hay xuất phát điểm thực sự của gói tin là từ ai.

Để gia tăng mức độ an toàn, mỗi một trạm trung gian sẽ tiến hành giữ lại gói tin trong một khoảng thời gian nhất định, trộn lẫn nó cùng với hàng ngàn các tin nhắn khác đang có trong trạm và sau cùng là gửi chúng đi theo một thứ tự hoàn toàn ngẫu nhiên nhằm mục đích phá vỡ mọi thuật toán phân tích thời gian của kẻ thù.

image: https://nhavan.org/anh/van/mat-ma-hoc-04.jpg

Hệ thống Tor (The Onion Router) chính là một bản triển khai mang tính thực tiễn và phổ biến nhất của nguyên lý lý thuyết mạng lưới trộn này: Toàn bộ lưu lượng mạng của người dùng sẽ được mã hóa thành nhiều lớp và được định tuyến đi qua ba trạm tình nguyện viên ngẫu nhiên, nơi mà mỗi trạm chỉ biết được danh tính của trạm liền kề với nó.

Dù hệ thống Tor cung cấp một mức độ ẩn danh mạng vô cùng đáng nể, nhưng nó lại mang trong mình một nhược điểm thực tiễn vô cùng quan trọng: Độ trễ của mạng luôn ở mức rất cao (thường sẽ bị cộng thêm khoảng từ 200 đến 500 mili giây); điều này khiến nó hoàn toàn không phù hợp cho các hình thức giao tiếp yêu cầu thời gian thực như các cuộc gọi thoại hay gọi video; và nguy hiểm hơn, các cuộc tấn công tương quan hóa thời gian hoàn toàn có thể làm giảm đi hiệu quả ẩn danh khi mà kẻ tấn công có đủ tiềm lực để kiểm soát đồng thời cả điểm đầu vào và điểm cuối của mạng lưới.

Dự án Signal đã từng nghiên cứu rất nghiêm túc việc tích hợp mạng Tor vào ứng dụng, nhưng cuối cùng họ đã đi đến quyết định không triển khai vì độ trễ mạng quá cao hoàn toàn không thể tương thích với [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) gọi thoại và làm giảm sút độ tin cậy của kết nối. Quyết định này là một minh chứng rõ ràng nhất cho sự đánh đổi bắt buộc giữa việc bảo vệ tối đa siêu dữ liệu và việc duy trì tính khả dụng thực tế của một ứng dụng phục vụ đại chúng.

Nhiều chuyên gia cực đoan đã lên tiếng phản biện rằng Signal đã [phản bội](https://nhavan.vn/bai-viet/niem-tin-bien-minh) lại lý tưởng ẩn danh tuyệt đối khi từ chối tích hợp Tor.

Tuy nhiên, nếu một ứng dụng an toàn đến mức không ai có thể sử dụng được nó để thực hiện một cuộc gọi âm thanh cơ bản, thì nó cũng chỉ là một món đồ chơi đắt tiền trong [phòng thí nghiệm](https://nhavan.vn/bai-viet/nguon-goc-su-song) chứ không thể tạo ra được một cuộc cách mạng bảo vệ quyền riêng tư cho hàng tỷ người dùng trên toàn cầu.

### Giải pháp tra cứu danh bạ an toàn và rủi ro từ sự phụ thuộc phần cứng

Công nghệ Private Contact Discovery được triển khai bên trong ứng dụng Signal là một nỗ lực tuyệt vời nhằm giải quyết một bài toán siêu dữ liệu cực kỳ cụ thể: Làm thế nào để ứng dụng có thể kiểm tra xem một số điện thoại nào đó trong danh bạ có đăng ký sử dụng Signal hay không, mà hoàn toàn không cần phải cho hệ thống máy chủ Signal biết được người dùng đang tiến hành kiểm tra số điện thoại nào.

Giải pháp công nghệ cao này sử dụng sức mạnh của nền tảng Intel SGX (Software Guard Extensions) – một môi trường thực thi tin cậy (enclave) được bảo mật bằng phần cứng nằm sâu bên trong CPU của hãng Intel – để có thể thực hiện một quá trình tra cứu bí mật: Thiết bị của người dùng sẽ tiến hành gửi các số điện thoại đã được băm mã hóa đến không gian SGX enclave đang chạy trên máy chủ; hệ thống enclave sẽ thực hiện việc tra cứu so sánh và trả về kết quả cho người dùng; nhưng một điều đặc biệt là phần nội dung đang chạy bên trong enclave này hoàn toàn không thể bị đọc được, ngay cả đối với chính các kỹ sư hệ thống của Signal.

Tuy nhiên, giải pháp sử dụng công nghệ SGX này mang lại một giới hạn vô cùng nguy hiểm: Nó hoàn toàn phụ thuộc vào tính bảo mật của phần cứng do Intel sản xuất, và trong quá khứ, công nghệ Intel SGX đã bị giới bảo mật phát hiện ra rất nhiều lỗ hổng nghiêm trọng (như Spectre, Meltdown và các biến thể tàn khốc của chúng).

Đây cũng chính là một trong những điểm yếu lớn nhất mà đội ngũ Signal hiện đang [tích cực](https://nhavan.vn/bai-viet/vuot-qua-kho-khan) dồn toàn lực nghiên cứu để tìm kiếm các phương án thay thế bằng các kỹ thuật mã hóa thuần túy phần mềm, chẳng hạn như ứng dụng công nghệ _Private Set Intersection_ (giao điểm tập hợp bí mật) được thiết kế dựa trên các thuật toán mã hóa đồng cấu hiện đại hay các kỹ thuật mật mã nâng cao khác, với mục tiêu thoát khỏi sự phụ thuộc vào các phần cứng đặc biệt.

### Thực trạng của phân tích lưu lượng mạng và sự bất lực của kỹ thuật đệm Padding

Một sự thật phũ phàng là, ngay cả khi toàn bộ nội dung của các gói tin đã được mã hóa một cách hoàn toàn, thì kỹ thuật phân tích lưu lượng mạng vẫn luôn là một kỹ thuật tấn công mang lại hiệu quả thực sự. Vào năm 2010, một nhóm nghiên cứu bao gồm các nhà khoa học Wright, Ballard, Monrose và Masson đã thực hiện một công trình chứng minh rằng các cuộc gọi âm thanh VoIP dù đã được mã hóa mạnh mẽ vẫn hoàn toàn có thể bị nhận dạng xem người dùng đang nói bằng ngôn ngữ gì với một độ chính xác rất cao, và tất cả chỉ dựa trên việc phân tích kích thước của các gói tin truyền tải.

Đến năm 2015, hai chuyên gia Chen, Jiang và Wang tiếp tục chứng minh rằng các hoạt động duyệt web thông qua [giao thức bảo mật](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) HTTPS vẫn có thể bị các thuật toán nhận dạng với một độ chính xác cao xuất phát từ việc phân tích sự chênh lệch kích thước của các gói tin phản hồi và thời gian trễ – mà hoàn toàn không bao giờ cần phải thực hiện việc giải mã nội dung trang web.

Các kỹ thuật phân tích tương tự cũng có thể được áp dụng một cách hiệu quả cho các ứng dụng tin nhắn: Sự chênh lệch về mẫu kích thước gói tin và khoảng thời gian của các phiên trao đổi tin nhắn hoàn toàn có khả năng tiết lộ về loại ngôn ngữ đang được sử dụng, định dạng của các loại tệp đính kèm và thậm chí là có thể đoán được tính chất của cuộc trò chuyện.

Các học giả bảo mật thường phản biện rằng các thuật toán phân tích này chỉ hoạt động tốt trong các môi trường phòng thí nghiệm ít nhiễu loạn, và sẽ nhanh chóng bị sai lệch khi áp dụng vào các mạng lưới Wi – Fi công cộng có quá nhiều thiết bị cùng truyền tải dữ liệu. Lập luận này là đúng, nhưng đối với các tổ chức tình báo cấp quốc gia, họ sở hữu các trung tâm dữ liệu khổng lồ với khả năng bóc tách nhiễu bằng [trí tuệ nhân tạo](https://nhavan.vn/bai-viet/minh-bach-suy-luan), biến mọi rào cản phòng thí nghiệm trở nên vô nghĩa.

Kỹ thuật Padding – một phương pháp chèn thêm các byte giả mạo vào bên trong tin nhắn nhằm mục đích che giấu đi kích thước thực sự của nó – được xem là một biện pháp đối phó kỹ thuật chính yếu. Ứng dụng Signal thực hiện việc đệm padding cho tất cả các tin nhắn văn bản để kéo kích thước của chúng lên thành một bội số chẵn của 160 byte.

Tuy nhiên, kỹ thuật đệm padding này lại mang đến một cái giá phải trả rất đắt về việc lãng phí băng thông truyền tải và nó cũng không thể nào che giấu được một cách hoàn toàn các loại dữ liệu: Một tin nhắn chứa văn bản ngắn (sẽ có kích thước 160 byte sau khi padding) sẽ thể hiện một sự khác biệt vô cùng rõ ràng so với một tin nhắn có chứa một tệp đính kèm hình ảnh dung lượng lớn (sẽ là một chuỗi gồm nhiều gói tin 160 byte truyền đi liên tiếp nhau).

Một kỹ thuật padding mang tính lý tưởng nhất sẽ là một kỹ thuật có khả năng làm cho _mọi_ tin nhắn bất kể dung lượng đều có chung một kích thước khổng lồ như nhau – nhưng giải pháp này lại hoàn toàn không có tính thực tiễn bởi vì chi phí tiêu tốn cho băng thông mạng sẽ là quá sức tưởng tượng đối với các nhà cung cấp dịch vụ viễn thông.

## Hành lang pháp lý lỏng lẻo và tương lai của quyền riêng tư kỹ thuật số

Sự lỏng lẻo trong khung pháp lý hiện hành liên quan đến việc cấp phép cho các cơ quan chức năng tiến hành thu thập siêu dữ liệu thể hiện một sự khác biệt đáng sợ so với những quy định chặt chẽ áp dụng cho việc thu thập nội dung tin nhắn, và chính sự khác biệt mang tính [thiên vị](https://nhavan.vn/bai-viet/lich-su-thien-vi) này đã mang lại những hệ quả vô cùng nghiêm trọng cho nền dân chủ.

Tại nước Mỹ, _học thuyết bên thứ ba_ (third – party doctrine) tồn tại trong hệ thống luật Hiến pháp – được xây dựng dựa trên một án lệ từ vụ kiện Smith v. Maryland (vào năm 1979) – đã xác định một cách pháp lý rằng mọi thông tin được công dân [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) một cách tự nguyện cho một bên thứ ba (chẳng hạn như các công ty cung cấp dịch vụ điện thoại hay các tập đoàn phát triển ứng dụng di động) sẽ không còn được nhận sự bảo vệ hợp pháp bởi Tu Chính Án thứ Tư (đạo luật quy định về quyền bất khả xâm phạm cá nhân).

Diễn giải một cách thực tế, điều này có nghĩa là ở trong các ngữ cảnh [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha), việc các cơ quan hành pháp muốn thu thập siêu dữ liệu điện thoại của người dân – như ai đang gọi cho ai, gọi khi nào, cuộc gọi kéo dài bao lâu – hoàn toàn không cần phải xin một lệnh tìm kiếm (search warrant) từ tòa án, mà họ chỉ cần một tờ _trát hầu tòa_ (subpoena) hay một _lệnh tòa_ (court order) với quy trình phê duyệt ít nghiêm ngặt hơn rất nhiều.

Các luật sư nhân quyền đã nhiều lần phản biện gay gắt về học thuyết lỗi thời này, cho rằng nó được tạo ra ở thời đại của những chiếc điện thoại quay số bàn, và hoàn toàn không còn phù hợp để áp dụng cho những [chiếc điện thoại thông minh](https://nhavan.vn/bai-viet/hoi-phuc-kiet-suc) chứa đựng toàn bộ cuộc đời của một con người.

Sự phẫn nộ của cộng đồng pháp lý là có cơ sở, nhưng việc thay đổi một án lệ đã ăn sâu vào hệ thống tư pháp Mỹ là một cuộc chiến dai dẳng và đòi hỏi một sự nỗ lực không ngừng nghỉ từ giới lập pháp.

image: https://nhavan.org/anh/van/mat-ma-hoc-05.jpg

Một tia sáng hy vọng mong manh đã lóe lên khi Án lệnh Carpenter v. United States (đưa ra vào năm 2018) của Tòa án Tối cao Mỹ đã có động thái giới hạn lại sự lộng quyền của học thuyết bên thứ ba đối với một loại siêu dữ liệu vô cùng cụ thể: Dữ liệu theo dõi vị trí của điện thoại di động trong một khoảng thời gian dài.

Tòa án đã đưa ra phán quyết xác định rằng việc cảnh sát cố tình thu thập dữ liệu vị trí của công dân trong khoảng thời gian 127 ngày bắt buộc phải có search warrant phù hợp với tinh thần của Tu Chính Án thứ Tư.

Tuy nhiên, phán quyết Carpenter này lại không được áp dụng một cách rộng rãi cho tất cả các loại siêu dữ liệu khác, và do đó, học thuyết bên thứ ba vẫn tiếp tục được các cơ quan chức năng áp dụng để thu thập phần lớn các siêu dữ liệu giao tiếp của người dân. Ở một phương trời khác, tại Liên minh Châu Âu, đạo luật GDPR và trước đó là Chỉ thị Bảo vệ Dữ liệu Điện tử (ePrivacy Directive) đã thiết lập nên một hành lang bảo vệ pháp lý mạnh mẽ hơn rất nhiều dành cho siêu dữ liệu giao tiếp: Các dữ liệu về lưu lượng truyền tải (traffic data) và dữ liệu theo dõi vị trí được pháp luật công nhận là các dạng [dữ liệu cá nhân](https://nhavan.vn/bai-viet/du-lieu-ca-nhan) nhạy cảm cần phải được bảo vệ nghiêm ngặt và chỉ được phép xử lý khi đáp ứng được các điều kiện cụ thể vô cùng khắt khe.

Điều này đã tạo ra một môi trường pháp lý hoàn toàn khác biệt và buộc các ứng dụng hoạt động tại thị trường EU phải điều chỉnh lại chính sách dữ liệu của mình.

Sự khác biệt một trời một vực về mức độ bảo vệ pháp lý giữa nội dung văn bản và siêu dữ liệu đã vô tình tạo ra một tình trạng bất cân xứng pháp lý vô cùng đáng lo ngại: Trớ trêu thay, chính xác cái loại thông tin ít nhận được sự bảo vệ từ pháp lý nhất (siêu dữ liệu) lại chính là loại thông tin mà rất nhiều ứng dụng công nghệ đang ra sức thu thập nhiều nhất và tích lũy nó vào các kho dữ liệu khổng lồ theo thời gian.

Nội dung các tin nhắn được mã hóa trên Signal hoàn toàn không thể bị thu thập theo pháp luật ngay cả khi FBI có trong tay lệnh search warrant, đơn giản bởi vì hệ thống máy chủ của Signal hoàn toàn không có chứa nó; nhưng siêu dữ liệu giao tiếp của hàng tỷ người dùng trên WhatsApp lại hoàn toàn có thể bị các cơ quan tình báo thu thập một cách hợp pháp thông qua các yêu cầu pháp lý ít nghiêm ngặt hơn rất nhiều.

Điều này đã dẫn đến một hệ quả thực tiễn vô cùng nguy hiểm: Đại đa số người dùng có thể đang mang một [ảo tưởng](https://nhavan.vn/bai-viet/ao-tuong-hap-hoi) sai lầm rằng, chỉ bởi vì nội dung tin nhắn của họ đã được mã hóa đầu cuối, nên họ đã được hệ thống bảo vệ một cách hoàn toàn tuyệt đối.

Trên thực tế, toàn bộ kiểu giao tiếp hành vi của họ – ai là người họ hay nói chuyện cùng, vào thời điểm nào, tần suất liên lạc ra sao – hoàn toàn có nguy cơ bị các thế lực thu thập và phân tích một cách hợp pháp dựa theo rất nhiều khung pháp lý khác nhau mà những kẻ theo dõi hoàn toàn không cần phải tốn công đọc lấy một tin nhắn nào.

Mã hóa đầu cuối là một công cụ toán học mạnh mẽ nhằm bảo vệ tính bí mật của nội dung giao tiếp, nhưng sự thật phũ phàng là, nó không phải là một giải pháp toàn diện để cứu rỗi quyền riêng tư kỹ thuật số của [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao).

Hiểu rõ được những giới hạn tàn khốc này không phải là để chúng ta rơi vào hố sâu của sự tuyệt vọng, mà là để mỗi cá nhân có thể đưa ra những sự lựa chọn công nghệ sáng suốt nhất nhằm bảo vệ chính mình trong một kỷ nguyên số không còn chốn dung thân.

image: https://nhavan.org/anh/van/mat-ma-hoc-03.jpg