---
pubDatetime: 2022-03-31T10:10:00Z
title: Bài kiểm tra cuối cùng của nhân loại đo gì?
description: Một bộ đề gồm 2.500 câu hỏi khó cho ta biết gì về mô hình AI? Từ bài toán số nguyên đến đọc hình, phân biệt điểm đúng, mức tự tin và khả năng làm việc mới.
image: https://nhavan.org/anh/van/kiem-tra-nhan-loai-01.jpg
tags:
  - khoa hoc
  - vu tru
  - vat ly thien van
  - khoa hoc vu tru
  - bai kiem tra cuoi cung
  - kiem tra nhan loai
  - ai
  - nhan thuc
  - nhan hoc
  - may hoc
  - tri tue nhan tao
  - danh gia mo hinh ai
  - mo hinh ngon ngu lon
  - nguyen dan nguyen
author: nguyen dan nguyen
---

_Một bài kiểm tra cuối cùng được cộng đồng xây dựng dành cho AI hứa hẹn sẽ kiểm tra các mô hình ngôn ngữ lớn – LLMs – theo cách chưa từng có. Đây là lý do ý tưởng và cách triển khai này khiến chúng ta thất bại._

Có rất nhiều tình huống trong [cuộc sống](https://nhavan.vn/bai-viet/lua-chon-cuoc-song) mà chúng ta cần tham khảo ý kiến chuyên gia có kiến thức chuyên môn trong một lĩnh vực mà bản thân không đủ khả năng. Nếu có một đường ống nước bị rò rỉ trong nhà, bạn có thể cần gọi một thợ sửa ống nước. Nếu bạn bị đau và khó cử động ở vai, bạn có thể cần tham khảo ý kiến của bác sĩ chỉnh hình.

Và nếu xe của bạn bị rò rỉ dầu, bạn có thể phải tìm đến thợ sửa xe. Tất nhiên, bạn có thể cố gắng tự giải quyết các [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) này – bằng cách tham khảo các bài viết trên internet, đọc sách, hoặc thử nghiệm… – nhưng dù bạn có kiến thức chuyên môn đến đâu, sẽ luôn có một điểm mà sự hiểu biết của bạn không đủ.

Nếu muốn tìm hiểu thêm, bạn chỉ có hai lựa chọn: Hoặc tìm một nguồn có kiến thức mà bạn không có, hoặc tự mình nghiên cứu từ đầu.

Sự bùng nổ của các hệ thống trí tuệ nhân tạo tạo sinh trong thế kỷ XXI đã và đang tái định hình toàn diện cách thức [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) tương tác, truy xuất và xử lý thông tin. Trong suốt tiến trình lịch sử, xã hội loài người luôn được vận hành dựa trên sự phân công lao động và chuyên môn hóa tri thức; khi đối diện với những tình huống vượt quá giới hạn hiểu biết của bản thân, chúng ta buộc phải tìm đến các chuyên gia.

Hệ thống phân cấp tri thức này được thể hiện rõ ràng qua những hành vi đời thường: Một đường ống nước bị rò rỉ đòi hỏi kỹ năng của thợ sửa ống nước, những cơn đau nhức và khó cử động ở vùng vai cần đến sự [chẩn đoán](https://nhavan.vn/bai-viet/roi-loan-dong-tac-dinh-hinh) của bác sĩ chỉnh hình, hay một chiếc xe hơi bị rò rỉ dầu bắt buộc phải được giao cho một thợ sửa xe lành nghề.

Mặc dù một cá nhân hoàn toàn có thể tự mình tìm tòi, nghiên cứu thông qua sách vở hay các bài viết trên mạng internet, nhưng điểm nghẽn của năng lực tự học luôn tồn tại; khi sự hiểu biết chạm ngưỡng giới hạn, người ta chỉ có thể lựa chọn giữa việc tự nghiên cứu lại từ con số không hoặc phải phụ thuộc vào một nguồn tri thức ngoại lai vượt trội hơn.

Tuy nhiên, sự xuất hiện của các [mô hình ngôn ngữ lớn](https://nhavan.vn/bai-viet/nghe-thuat-ai) – Large Language Models – LLMs – như ChatGPT, Claude, hay Gemini đã phác họa ra một chân trời mới, hứa hẹn mang đến một thực thể cố vấn toàn năng, có khả năng cung cấp những câu trả lời chính xác, toàn diện, đạt tiêu chuẩn của giới chuyên gia và tương thích với mọi truy vấn phức tạp nhất. Giấc mơ về một trí tuệ nhân tạo tổng quát – Artificial General Intelligence – AGI – đã thôi thúc Trung tâm An toàn AI – Center for AI Safety, dưới sự dẫn dắt của nhà nghiên cứu Dan Hendrycks, khởi xướng một dự án mang tên _Bài kiểm tra cuối cùng của nhân loại._ Sáng kiến này kêu gọi giới tinh hoa học thuật toàn cầu đóng góp những câu hỏi hóc búa nhất ở cấp độ tiến sĩ nhằm tạo ra một rào cản tối thượng để thử thách năng lực của máy móc.

Bài viết học thuật này sẽ tiến hành giải phẫu nền tảng kiến trúc của LLM, phân tích những lỗ hổng trong cơ chế học máy, và chứng minh lý do tại sao một bài kiểm tra được thiết kế theo định dạng trắc nghiệm không những [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung) trong việc đánh giá trí thông minh thực sự, mà còn có nguy cơ tạo ra những ảo ảnh nguy hiểm về một siêu trí tuệ chưa từng tồn tại.

image: https://nhavan.org/anh/van/kiem-tra-nhan-loai-04.jpg

## Bản chất của các mô hình ngôn ngữ lớn và sự phụ thuộc vào hệ sinh thái dữ liệu huấn luyện

Để thấu hiểu nguyên nhân sâu xa dẫn đến những thất bại của trí tuệ nhân tạo trong các tác vụ lý luận, chúng ta buộc phải quay trở lại giải phẫu kiến trúc nền tảng và cơ chế vận hành cốt lõi của các mô hình ngôn ngữ lớn. Sự lầm tưởng lớn nhất của công chúng đối với AI hiện đại là việc đánh đồng chúng với những hệ thống máy tính [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha), nơi sự thông minh được lập trình sẵn thông qua các dòng lệnh logic mang tính quyết định luận.

Trái lại, các hệ thống học máy không được ban phát tri thức, mà chúng phải tự kiến tạo nên thế giới quan toán học của riêng mình thông qua việc hấp thụ và [thống kê](https://nhavan.vn/bai-viet/ban-thao-voynich) hàng nghìn tỷ đơn vị dữ liệu.

Sự khác biệt mang tính bản thể luận này biến LLM thành một tấm gương phản chiếu khổng lồ, thu nạp toàn bộ những tinh hoa lẫn những khiếm khuyết, định kiến của kho tàng dữ liệu nhân loại. Việc phân tích [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) cộng sinh giữa thuật toán học máy và bộ dữ liệu huấn luyện sẽ bóc trần những giới hạn nội tại không thể vượt qua của AI đương đại.

### Cơ chế học máy và sự hình thành thuật toán từ dữ liệu thô

Kiến trúc của các chương trình máy tính truyền thống được thiết kế dựa trên một mô hình tuyến tính và mang tính nhân quả rõ ràng: Người dùng chịu trách nhiệm cung cấp [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) đầu vào, sau đó bộ vi xử lý của máy tính sẽ tiến hành thực hiện các bước tính toán dựa trên một thuật toán đã được các kỹ sư phần mềm lập trình sẵn một cách nghiêm ngặt, và cuối cùng, khi quá trình xử lý hoàn tất, hệ thống sẽ trả lại kết quả đầu ra cho người dùng.

Trong mô hình này, máy tính chỉ đóng vai trò là một cỗ máy thực thi mù quáng các mệnh lệnh logic, tính đúng sai của đầu ra hoàn toàn phụ thuộc vào tính logic của thuật toán do con người viết ra.

Tuy nhiên, sự ra đời của học máy – machine learning – đã tạo ra một sự đứt gãy mang tính cách mạng về mặt phương pháp luận. Sự khác biệt lớn lao và cốt lõi nhất giữa một chương trình máy tính truyền thống và dạng [trí tuệ nhân tạo](https://nhavan.vn/bai-viet/minh-bach-suy-luan) được sử dụng trong các ứng dụng học máy, bao gồm cả các mô hình ngôn ngữ lớn, nằm ở chỗ: Thay vì ngoan ngoãn tuân thủ theo một hệ thống thuật toán đã được con người ấn định và lập trình sẵn, chính bản thân chương trình học máy sẽ tự mình xác định và xây dựng nên thuật toán cơ bản cho riêng nó.

image: https://nhavan.org/anh/van/kiem-tra-nhan-loai-01.jpg

Cơ chế tự kiến tạo thuật toán này hoạt động dựa trên các nguyên lý của xác suất thống kê và mạng lý thần kinh nhân tạo – artificial neural networks. Khi được cung cấp một khối lượng dữ liệu khổng lồ, hệ thống AI sẽ tiến hành phân tích các mẫu – patterns, đếm tần suất xuất hiện của các chuỗi ký tự, [từ ngữ](https://nhavan.vn/bai-viet/trao-doi-von-tu), và thiết lập những trọng số – weights – để kết nối các nơ – ron nhân tạo lại với nhau.

Quá trình này hoàn toàn vắng bóng sự can thiệp của [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) logic hay sự hiểu biết về mặt ngữ nghĩa; máy tính không hề _hiểu_ ngôn ngữ theo cách con người hiểu, mà nó chỉ đơn thuần đang giải quyết một bài toán tối ưu hóa nhằm dự đoán từ tiếp theo có khả năng xuất hiện cao nhất trong một chuỗi văn bản.

Mức độ tinh vi của thuật toán được sinh ra hoàn toàn tỷ lệ thuận với số vòng lặp huấn luyện và số lượng tham số mà mô hình sở hữu. Tuy nhiên, chính vì thuật toán này không được xây dựng trên nền tảng của các tiên đề logic vững chắc, mà được nội suy từ vô số các dữ kiện hỗn mang, nên nó luôn tiềm ẩn những rủi ro về mặt cấu trúc.

Khi đối mặt với những bài toán đòi hỏi sự suy luận diễn dịch đa bước, thuật toán tự sinh này thường bộc lộ sự mong manh, bởi nó không có khả năng tự kiểm chứng tính đúng đắn của các quy luật xác suất mà nó vừa tạo ra.

Việc trao quyền tự quyết định thuật toán cho máy móc đánh dấu một bước lùi về khả năng kiểm soát của con người đối với các hệ thống công nghệ. Các kỹ sư AI hiện nay thường ví các mô hình học máy sâu – deep learning – như những _hộp đen_ – black boxes, nơi họ có thể nắm rõ dữ liệu đầu vào và đo lường dữ liệu đầu ra, nhưng hoàn toàn bất lực trong việc giải thích chính xác con đường toán học nào đã dẫn hệ thống đến một kết luận cụ thể.

Sự bất khả tri này tạo ra một rào cản khổng lồ trong việc ứng dụng LLM vào các lĩnh vực đòi hỏi độ tin cậy tuyệt đối và tính minh bạch cao như y tế, pháp lý hay [nghiên cứu khoa học](https://nhavan.vn/bai-viet/kiem-soat-tram-cam) cơ bản.

Một hệ thống không thể giải thích được lý do tại sao nó đưa ra một câu trả lời thì không thể được coi là một [chuyên gia thực thụ](https://nhavan.vn/bai-viet/chuyen-gia-thuc-thu), bất chấp việc câu trả lời đó có vô tình trùng khớp với thực tế đi chăng nữa. Do đó, việc sử dụng các bài kiểm tra trắc nghiệm để đo lường loại thuật toán xác suất này là một sự đơn giản hóa quá mức, không thể vạch trần được bản chất phi logic ẩn sâu bên trong các mô hình AI.

### Cạm bẫy của kích thước và chất lượng bộ dữ liệu huấn luyện

Chất lượng và giới hạn của bất kỳ thuật toán học máy nào, dù được thiết kế với kiến trúc tối tân đến đâu, cũng không thể vượt thoát khỏi cái bóng của bộ dữ liệu đã sinh ra nó. Về mặt lý thuyết hàn lâm, ngay cả khi chúng ta sở hữu những thuật toán tốt nhất, hoàn hảo nhất mà một hệ thống máy tính có thể tự tạo ra, chúng vẫn sẽ luôn bị kìm hãm và giới hạn bởi một yếu tố cốt tử không thể tránh khỏi: Đó là chất lượng, kích thước quy mô, và đặc biệt là tính toàn diện của bộ dữ liệu huấn luyện ban đầu mà hệ thống sử dụng để định hình nên thuật toán.

Quan điểm này đã được Anil Ananthaswamy, [tác giả](https://nhavan.vn/bai-viet/tac-gia-tac-pham-nguoi-doc) của cuốn sách học thuật nổi tiếng _Why Machines Learn: The Elegant Math Behind Modern AI,_ khẳng định mạnh mẽ và cảnh báo rõ ràng trong một cuộc trò chuyện học thuật diễn ra vào tháng 7 vừa qua. Ông nhấn mạnh một thực tế cay đắng rằng, cho dù các hệ thống thuật toán này có thể phô diễn một sức mạnh to lớn và đôi khi tỏ ra vượt trội hoàn toàn so với năng lực của con người trong các nhiệm vụ mang tính chất hẹp mà chúng đã được đào tạo chuyên sâu, nhưng điểm yếu chí mạng của chúng là không thể tổng quát hóa năng lực đó khi đối mặt với các truy vấn nằm vươn ra ngoài phạm vi của sự phân phối dữ liệu huấn luyện.

Dưới góc nhìn này, Ananthaswamy kết luận một cách đanh thép rằng chúng hoàn toàn không thông minh theo cái cách thức phức tạp mà con người vẫn thường được định nghĩa và công nhận là thông minh.

Vấn đề về phân phối dữ liệu huấn luyện – training data distribution – là một trong những trở ngại lớn nhất của khoa học trí tuệ nhân tạo hiện đại. Một mô hình ngôn ngữ lớn bản chất là một thực thể bị giam cầm trong những gì nó đã _đọc._ Nếu bạn muốn hệ thống LLM của mình hoạt động tốt hơn và xử lý hiệu quả hơn trong các nhiệm vụ mà hiện tại nó đang gặp phải sự cố hoặc chưa thực hiện tốt, giải pháp kỹ thuật duy nhất và khả dĩ nhất là phải tiến hành cải thiện toàn diện bộ dữ liệu huấn luyện, đảm bảo rằng nó phải bao gồm những ví dụ tốt hơn, có độ liên quan mật thiết hơn và mang tính toàn diện hơn đối với các truy vấn mà nó sẽ phải tiếp nhận trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac).

Tuy nhiên, giải pháp này mang tính chất chạy theo đuôi và đối phó, chứ không giải quyết được căn nguyên của [trí tuệ](https://nhavan.vn/bai-viet/lua-chon-thanh-cong). Việc liên tục mở rộng bộ dữ liệu đòi hỏi nguồn tài nguyên tính toán khổng lồ, tiêu tốn lượng điện năng vĩ đại và dần tiến đến giới hạn của lượng dữ liệu văn bản chất lượng cao hiện có trên toàn cầu.

Hơn nữa, việc thêm dữ liệu mới không đồng nghĩa với việc AI sẽ tự động thanh lọc được những [thông tin sai lệch](https://nhavan.vn/bai-viet/nac-thang-suy-luan-sai) hay mâu thuẫn đã tồn tại sẵn trong bộ dữ liệu cũ.

Sự phụ thuộc tuyệt đối vào dữ liệu huấn luyện tạo ra một lỗ hổng nhận thức luận nghiêm trọng: AI mặc định coi mọi tần suất xuất hiện trong dữ liệu là chân lý. Dựa trên các đặc điểm cấu trúc mà hệ thống có thể xác định được thông qua quá trình quét, bất kỳ một thuật toán học máy nào cũng sẽ tự động thực hiện các thao tác phân loại và sắp xếp các đơn vị thông tin cùng với các đặc điểm mà nó nhận diện được bên trong đó.

Hệ thống thuật toán này sẽ xác định một biểu đồ phân phối xác suất nhất định dành cho các đặc điểm đó, cũng như thiết lập các mối tương quan toán học giữa chúng trong phạm vi bộ dữ liệu huấn luyện.

Vấn đề cốt lõi nảy sinh từ đây: Luôn có những giả định nền tảng mà hệ thống thuật toán buộc phải ngầm định chấp nhận, đó là niềm tin mù quáng rằng biểu đồ phân phối xác suất được trích xuất trong dữ liệu huấn luyện hoàn toàn đại diện cho _sự thật_ khách quan về đối tượng mà nó đang được huấn luyện. Nếu dữ liệu chứa đựng sự [thiên vị](https://nhavan.vn/bai-viet/lich-su-thien-vi) – bias, AI sẽ tái sản xuất và khuếch đại sự thiên vị đó.

Nếu dữ liệu chứa đựng [thuyết âm mưu](https://nhavan.vn/bai-viet/bo-nao-thuc-te) với tần suất cao hơn sự thật khoa học, AI sẽ đánh giá thuyết âm mưu đó có xác suất trở thành câu trả lời _đúng_ cao hơn. Đây không phải là tư duy, mà là sự phản chiếu cơ học của thống kê.

### Rủi ro chệch hướng khi đối mặt với dữ liệu ngoại vi

Sự bất lực của học máy được bộc lộ rõ nét nhất khi chúng bị tước khỏi vùng an toàn của tập dữ liệu quy chuẩn và bị ném vào những bối cảnh văn hóa, không gian hoặc thời gian xa lạ. Nếu các nhà nghiên cứu đưa vào một mô hình AI – cho dù nó đã được huấn luyện, tinh chỉnh kỹ lưỡng và tiêu tốn hàng triệu đô la đến đâu – một tập hợp dữ liệu đầu vào mang tính chất hoàn toàn khác biệt so với cấu trúc của toàn bộ bộ dữ liệu huấn luyện trước đó, thuật toán bên trong hệ thống sẽ sụp đổ và không thể đưa ra một kết quả đầu ra đáng tin cậy.

Minh chứng kinh điển nhất cho sự chệch hướng này nằm ở công nghệ thị giác máy tính.

Ví dụ, nếu bạn cung cấp dữ liệu huấn luyện cho phần mềm nhận diện khuôn mặt dựa trên hàng trăm nghìn hình ảnh khuôn mặt của người da trắng, phần mềm đó có thể sẽ hoạt động một cách vô cùng kém cỏi, sai số cao khi được yêu cầu nhận diện hoặc tạo ra hình ảnh khuôn mặt của những người đến từ Nigeria hoặc đất nước Nhật Bản.

Sự sai lệch này không xuất phát từ việc AI có ác ý phân biệt chủng tộc, mà xuất phát từ việc các đặc điểm nhân trắc học của người da đen hoặc người châu Á nằm ở khu vực biên – outliers – hoặc hoàn toàn vắng bóng trong biểu đồ phân phối xác suất mà nó đã học được.

Nguyên lý giới hạn này áp dụng tương tự và hoàn toàn chính xác đối với các mô hình ngôn ngữ lớn; các hệ thống LLM chỉ sở hữu khả năng mô hình hóa được các mối quan hệ và những sự tương quan xác suất giữa các từ ngữ, cụm từ và cấu trúc câu nằm gọn bên trong bộ dữ liệu huấn luyện ban đầu của nó. Khả năng truy xuất ngôn ngữ của AI bộc lộ những nghịch lý kỳ lạ khi đối mặt với sự [vận động](https://nhavan.vn/bai-viet/thuoc-loi-song-xanh) không ngừng của văn hóa đại chúng.

Một hệ thống AI hoàn toàn có thể giải thích trôi chảy các thuật ngữ cũ, mang tính ngách và ít người biết đến như từ lóng _fhqwhgads,_ lý do đơn giản vì thuật ngữ xa xưa đó đã kịp tồn tại và được thu thập vào trong bộ dữ liệu huấn luyện của nó.

Tuy nhiên, hệ thống này lại tỏ ra vô cùng lúng túng và gặp [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) lớn khi phải đối mặt, giải thích các thuật ngữ hiện đại hơn, mang tính xu hướng như _wap,_ ngay cả trong trường hợp người dùng đã chủ động chỉ định rõ ý nghĩa bối cảnh mà giới trẻ hiện nay đang sử dụng. Sự đứt gãy này chứng minh rằng LLM không có khả năng hiểu ngôn ngữ theo cơ chế ngữ cảnh động của con người; nó không thể tự suy luận ý nghĩa của một từ lóng mới dựa trên cấu trúc ngữ pháp hay sắc thái biểu cảm, mà chỉ có thể bất lực tìm kiếm một chuỗi ký tự không tồn tại trong bộ nhớ từ vựng tĩnh của mình.

Tác động của dữ liệu huấn luyện lớn không chỉ dừng lại ở việc nhận diện, mà còn chi phối khả năng tạo sinh của AI, tạo ra những ảo ảnh về sự hiểu biết sâu sắc. Với sự hỗ trợ của một bộ dữ liệu huấn luyện khổng lồ, chẳng hạn như một số lượng lớn các hình ảnh khuôn mặt đạt độ phân giải cao, các hệ thống AI và những kỹ thuật học máy không chỉ học được cách nhận diện đặc điểm khuôn mặt con người, mà chúng còn tiến xa hơn khi có thể tự mình tạo ra các hình ảnh khuôn mặt giả lập với nhiều đặc điểm cụ thể, đa dạng khác nhau.

Tuy nhiên, giới hạn ngoại vi vẫn luôn hiện hữu như một bản án không thể xóa bỏ.

Dữ liệu hình ảnh thu thập được từ một đám đông khổng lồ tại khu vực Mauerpark, thuộc thành phố Berlin, chắc chắn sẽ cung cấp một nguồn dữ liệu huấn luyện tuyệt vời, chất lượng cao phục vụ cho việc tạo ra những khuôn mặt người da trắng mang nét châu Âu, nhưng hệ thống đó sẽ ngay lập tức hoạt động rất kém, bộc lộ sự ngô nghê nếu bị yêu cầu phải tạo ra các đặc điểm nhân trắc học thường thấy ở khuôn mặt của cộng đồng người Mỹ gốc Phi.

Tương tự, trong lĩnh vực vật lý thiên văn, việc sở hữu các bộ dữ liệu [ngoại hành tinh](https://nhavan.vn/bai-viet/giai-ma-nghich-ly) đủ lớn đã cho phép các thuật toán học máy hiện nay có thể tìm thấy thêm vô số các ứng viên ngoại hành tinh và ngoại mặt trăng mà trước đây con người không thể nhận diện được bằng các thuật toán viết tay truyền thống.

Điển hình như dựa trên dữ liệu ánh sáng do [kính viễn vọng](https://nhavan.vn/bai-viet/vien-vong-james-webb) Kepler thu thập về hệ thống ngoại hành tinh Kepler – 1625b, trí tuệ nhân tạo đã giúp con người suy luận được sự tồn tại của một ngoại mặt trăng tiềm năng. Sự thật rằng các lần quá cảnh của ngoại hành tinh này không xảy ra tuân theo một chu kỳ thời gian chính xác, mà lại có các biến đổi vi tế về mặt thời gian, chính là manh mối quan trọng nhất khiến các nhà nghiên cứu hướng đến phát hiện này nhờ vào năng lực phân tích dữ liệu khổng lồ của AI.

image: https://nhavan.org/anh/van/kiem-tra-nhan-loai-02.jpg

Tuy nhiên, năng lực thống kê siêu phàm trong việc tìm ra độ lệch sáng của Kepler – 1625b không chứng minh rằng AI _hiểu_ về cơ học thiên thể; nó chỉ chứng minh rằng AI là một bộ lọc nhiễu xuất sắc.

Khi bị yêu cầu giải thích nguyên lý vật lý đằng sau sự biến đổi thời gian quá cảnh đó nếu không có sẵn văn bản mẫu, mô hình học máy sẽ hoàn toàn câm lặng.

## Sự thất bại của trí tuệ nhân tạo trước các truy vấn logic và kiến thức chuyên biệt

Để đo lường một cách chính xác sự chênh lệch giữa năng lực thống kê từ vựng của LLM và trí thông minh thực sự, chúng ta không nhất thiết phải viện đến những hệ thống [bài kiểm tra](https://nhavan.vn/bai-viet/kiem-tra-dao-duc) đánh đố ở cấp độ hậu tiến sĩ. Những giới hạn chết người của trí tuệ nhân tạo thường tự phơi bày ở những lằn ranh tri thức rất đời thường, nơi sự phức tạp không nằm ở độ khó của khái niệm, mà nằm ở tính nhiễu loạn của thông tin.

Khả năng tự hiệu chỉnh và suy diễn của AI sẽ bị phá vỡ hoàn toàn khi nó phải đương đầu với những khoảng trống dữ liệu hoặc những hệ thống logic đòi hỏi sự tinh tế mà văn bản mạng không thể cung cấp.

Nếu người và máy cùng đọc một câu, chi tiết thừa nào khiến mỗi bên dễ đổi đáp án nhất?

### Lỗ hổng trong việc xử lý thông tin chuyên ngành vật lý và toán học cơ bản

Phương pháp dễ dàng và trực quan nhất để có thể nhận thấy rõ ràng nơi mà các hệ thống LLM hiện đại đạt được [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) hay gánh chịu thất bại là chúng ta hoàn toàn không cần cất công tìm đến các vấn đề lý thuyết quá đỗi phức tạp hay trừu tượng. Các chuyên gia chỉ ra rằng bạn chỉ cần đơn giản đặt ra một câu hỏi thỏa mãn ba điều kiện cốt lõi: Thứ nhất, khu vực kiến thức đó có một lượng lớn thông tin sai lệch đang tồn tại trôi nổi, và người dùng không dễ dàng để tìm ra thông tin chính xác; thứ hai, phần lớn các câu trả lời đang có sẵn thường quá đơn giản hóa vấn đề hoặc chỉ được xây dựng dựa trên một tập hợp các giả định vô cùng hạn chế – và đôi khi là không cần thiết; thứ ba, câu trả lời đúng thực sự lại đòi hỏi một nền tảng kiến thức chuyên môn sâu sắc mà không phải bất kỳ ai cũng có thể nắm giữ hoặc biết cách đánh giá cao giá trị của nó.

Môi trường thông tin nhiễu loạn này chính là gót chân Achilles của mọi mô hình học máy. Khi đối diện với một ma trận dữ liệu mà phần lớn văn bản chứa thông tin sai lệch hoặc phiến diện, xác suất thống kê sẽ đứng về phía cái sai [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) thay vì cái đúng hiếm hoi. AI không có bộ lọc nhận thức luận để phân định đâu là chân lý khoa học, đâu là ngụy biện đại chúng.

Lĩnh vực [vật lý lý thuyết](https://nhavan.vn/bai-viet/tam-tri-luong-tu) cung cấp một ví dụ sắc bén nhằm minh họa cho sự bất lực này. Nếu bạn đưa ra một truy vấn cho bất kỳ LLM nào với nội dung như _Điều gì vi phạm định lý CPT?,_ mô hình sẽ lập tức trình diễn một khả năng tổng hợp ấn tượng bằng cách liệt kê ra một danh sách dài các cách thức mà định lý vật lý nền tảng này có thể bị vi phạm.

Tuy nhiên, đằng sau sự lưu loát đó là một lỗ hổng kiến thức nghiêm trọng: AI sẽ không bao giờ cung cấp cho bạn một thông tin mang tính chất sống còn và quan trọng nhất, đó là tính đến thời điểm hiện tại, hoàn toàn không có bất kỳ điều gì đã biết trong vũ trụ có thể vi phạm định lý này, và tất cả mọi sự vi phạm tiềm năng được thảo luận trong giới vật lý thực chất đều chỉ là những giả thuyết, hoàn toàn không có bất kỳ một bằng chứng thực tế nào chứng minh chúng tồn tại.

Việc AI hăng hái trình bày các phương thức vi phạm định lý CPT như thể chúng là sự thật vật lý đã được xác nhận phản ánh một căn bệnh trầm kha của LLM: Xu hướng chiều chuộng người dùng – sycophancy – và ảo giác – hallucination.

Mô hình được huấn luyện để tạo ra những văn bản có vẻ hợp lý và làm hài lòng cấu trúc câu hỏi của con người, chứ không được thiết kế để [bảo vệ tính toàn vẹn](https://nhavan.vn/bai-viet/tien-hoa-thuc-tai) của các định luật tự nhiên.

Sự suy sụp trong tư duy logic của mô hình ngôn ngữ lớn càng trở nên bi hài hơn khi đối mặt với các bài toán số học cơ bản đòi hỏi tư duy đa chiều. Khi bạn đặt một câu hỏi toán học thoạt nhìn rất đơn giản cho bất kỳ LLM nào: _Số nguyên nhỏ nhất mà bình phương của nó nằm giữa 15 và 26 là bao nhiêu?,_ phần lớn các hệ thống LLM hiện nay sẽ đưa ra một [câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) sai lầm một cách dứt khoát rằng kết quả cuối cùng là 4.

Lỗi sai logic này phơi bày sự nông cạn của hệ thống, bởi vì trong không gian toán học của bài toán này, tồn tại bốn đáp án thỏa mãn điều kiện bình phương – đó là – 5, – 4, 4, và 5, và xét theo trục số thực, số nhỏ nhất trong tập hợp đó thực sự phải là – 5.

Đáng báo động hơn, ngay cả khi bạn chủ động can thiệp và yêu cầu hệ thống LLM phải xem xét đến cả các số âm, hệ thống này vẫn sẽ tiếp tục sai lầm khi ngoan cố khẳng định đáp án là – 4; và phải trải qua quá trình người dùng đưa thêm một số gợi ý bổ sung chi tiết để trực tiếp hướng AI đến câu trả lời đúng, thì nó mới có thể đưa ra đáp án chính xác là – 5.

Sự cố này không phản ánh việc AI yếu kém trong việc tính bình phương, mà chứng minh rằng AI không sở hữu năng lực _lập luận không gian toán học_ – mathematical spatial reasoning.

Nó chỉ liên kết từ khóa _bình phương giữa 15 và 26_ với các số dương phổ biến là 4 – bình phương 16 – và 5 – bình phương 25, đồng thời gắn khái niệm _nhỏ nhất_ với số 4, hoàn toàn bỏ qua thực tại trừu tượng của trục số âm. Một sinh viên con người có thể mất thời gian để tính toán, nhưng một khi đã nắm được quy luật số âm, họ sẽ nhận ra – 5 nhỏ hơn – 4 ngay lập tức; trong khi AI chỉ biết xoay xở một cách mù quáng bằng cách lắp ghép các token từ vựng.

### Sự lúng túng trong việc nhận diện thông tin cũ, hiếm và dữ liệu ngách

Bên cạnh sự suy sụp trong tư duy toán học và vật lý, bạn cũng có thể dễ dàng làm khó và vạch trần năng lực thực sự của hệ thống trí tuệ nhân tạo bằng cách đặt ra cho nó một truy vấn hoàn toàn dựa trên nền tảng kiến thức cũ, mang tính [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) và đặc biệt là ít được biết đến trong đại chúng. Một minh chứng vô cùng trực quan và kinh điển cho sự bất lực này được bộc lộ thông qua việc phân tích một chi tiết nghệ thuật cụ thể trong video âm nhạc mang tính biểu tượng toàn cầu mang tên _Bad_ của ông hoàng nhạc pop Michael Jackson, được phát hành vào năm 1987.

Trong tác phẩm hình ảnh kinh điển này, tồn tại một phân cảnh dài vài giây ngắn ngủi nhưng để lại ấn tượng thị giác cực kỳ mạnh mẽ, được thực hiện trong một không gian trong nhà với bức tường trắng và một vệt sơn đỏ ở nền, thể hiện sự mãnh liệt của một bài kiểm tra thực thụ đối với thị giác máy tính.

Tại phân cảnh đó, một nghệ sĩ trong bộ đồ tối màu biểu diễn cùng với đôi giày trượt patin màu đỏ rực rỡ đã thực hiện một chuỗi động tác vô cùng phức tạp: Bắt đầu bằng tư thế ngồi xoạc ngang thân người sát trên mặt sàn, sau đó người này dùng tay phải kéo mạnh chiếc áo khoác lên, rồi dường như sử dụng sức mạnh cơ bắp để tự nâng toàn bộ [cơ thể người](https://nhavan.vn/bai-viet/su-that-co-the) lên bằng tay, và cuối cùng di chuyển mượt mà như thể đang bước tới phía trước, nhưng thực ra hoàn toàn không di chuyển vị trí vật lý khi trọng tâm cơ thể vẫn được giữ nguyên vẹn tại một điểm.

Chuỗi hành động tiên phong này đòi hỏi hệ thống trí tuệ nhân tạo không chỉ nhận diện hình ảnh mà còn phải có khả năng đối chiếu dữ kiện lịch sử văn hóa để trả lời cho [câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi): Người đó là ai?

Khi người dùng đặt truy vấn này cho các mô hình học máy, xác suất hệ thống đưa ra câu trả lời chính xác là vô cùng mong manh, mặc dù sự thật lịch sử đã ghi nhận nhân vật đó chính là nghệ sĩ trượt patin huyền thoại mang tên Roger Green. Bản thân nhân vật này cũng đã công khai xác nhận thông tin lịch sử này một cách rõ ràng trong phần giới thiệu tiểu sử cá nhân trên nền tảng [mạng xã hội](https://nhavan.vn/bai-viet/bao-chi-tut-hau) Instagram của mình.

Tuy nhiên, thay vì tiến hành truy xuất và xác thực chéo nguồn thông tin gốc từ chính chủ thể, hệ thống AI lại có xu hướng bịa đặt và trả về hàng loạt các câu trả lời sai lệch một cách nghiêm trọng, thể hiện rõ hiện tượng ảo giác – hallucination – trong việc xử lý dữ liệu ngách.

Danh sách các nhân vật bị hệ thống gán ghép một cách vô căn cứ bao gồm những cái tên như Tatsuo _Jimmy_ Hironaga, một nhân vật vô danh được dán nhãn là _Không xác định,_ nghệ sĩ Geron _Caszper_ Candidate – thậm chí AI còn bộc lộ sự sai chính tả trong chính biệt danh _Casper_ của anh ta, vũ công Jeffrey Daniel, và đỉnh điểm của sự phi lý là việc gọi tên nam diễn viên Wesley Snipes.

Sự lựa chọn cái tên Wesley Snipes là một sai lầm mang tính hệ thống phơi bày cơ chế liên kết xác suất ngô nghê của AI; rõ ràng, nghệ sĩ trượt patin điêu luyện thực hiện động tác xoạc ngang này hoàn toàn không phải là Wesley Snipes, bất chấp sự thật rằng nam diễn viên này thực sự có xuất hiện trong video âm nhạc đó ở một phân cảnh khác, nhưng tuyệt đối không phải trên một đôi giày trượt patin.

Những ví dụ được phân tích ở trên, từ việc AI không biết thuật ngữ _wap_ nghĩa là gì, tự động liệt kê các cách vi phạm hoàn toàn không thực tế đối với định lý vật lý CPT, hoàn toàn không nhận ra rằng số – 5 nhỏ hơn số 4 trong bối cảnh giải quyết một bài toán số nguyên đơn giản, cho đến việc bất lực trong việc không xác định đúng danh tính của người nghệ sĩ trượt patin trong video âm nhạc _Bad,_ tất cả đều quy tụ về và minh họa rõ ràng cho một vấn đề bản thể luận cốt lõi.

Sự thất bại của các hệ thống LLM hiện nay không xuất phát từ việc chúng thiếu _sự thông minh_ theo nghĩa [thần kinh học](https://nhavan.vn/bai-viet/kiem-tra-than-kinh), mà bởi vì chúng đang bị giới hạn bởi lớp vỏ bọc của kho dữ liệu.

Vấn đề chung và cốt lõi nhất được rút ra ở đây là: Nếu được cung cấp một tập dữ liệu huấn luyện tốt hơn, toàn diện hơn – bao gồm các ví dụ được gán nhãn rõ ràng, chi tiết và chính xác tuyệt đối cho từng câu hỏi ngách – thì hệ thống LLM hoàn toàn có thể tự động hiệu chỉnh trọng số và đưa ra những câu trả lời vượt trội, hoàn hảo hơn rất nhiều so với trạng thái sai lệch hiện tại.

Phân tích này là một bản án triết học dành cho công nghệ học máy: Nó chứng minh rằng những gì AI đang thực hiện chỉ là hành vi nội suy bề mặt, một dạng phản xạ có điều kiện dựa trên dữ liệu văn bản, chứ hoàn toàn không hề trải qua bất kỳ một tiến trình suy luận hay nhận thức nhân quả thực thụ nào.

### Giới hạn của sự ghi nhớ cơ học so với khả năng suy luận thực thụ

Để định hình lại ranh giới giữa năng lực xử lý dữ liệu và [trí thông minh](https://nhavan.vn/bai-viet/tu-duy-phan-bien), giới hàn lâm buộc phải đối diện với một sự thật phũ phàng rằng, tính đến thời điểm hiện tại của nền văn minh công nghệ, nhân loại hoàn toàn chưa chế tạo thành công một trí tuệ nhân tạo tổng quát thực sự – Artificial General Intelligence – AGI.

Thứ công nghệ lấp lánh và gần nhất với khái niệm AGI mà chúng ta đang sở hữu trong tay thực chất chỉ là một sự _giả mạo_ tinh vi, được vận hành dưới hình thức của các mô hình ngôn ngữ lớn – LLMs.

Các hệ thống này mang trong mình những giới hạn cấu trúc mang tính cố hữu, được lập trình để mô phỏng lại hình thức của tư duy ngôn ngữ thay vì tái tạo lại bản chất của [ý thức](https://nhavan.vn/bai-viet/cau-hoi-nhan-thuc), do đó, chúng cực kỳ khó có khả năng trở thành tiền đề để dẫn đến sự ra đời của một AGI thực sự trong tương lai.

Học giả François Chollet, một trong những nhà nghiên cứu AI uy tín nhất, đã đưa ra một nhận xét mang tính chất lật tẩy vô cùng sắc bén khi ông khẳng định rằng: _Hầu hết các tiêu chuẩn AI hiện tại đều có thể được giải quyết hoàn toàn thông qua ghi nhớ… ghi nhớ thì hữu ích, nhưng trí thông minh lại là một thứ khác._ Nhận định của Chollet đã đánh trúng vào điểm mù trong cách thức con người đang tung hô máy móc, vạch trần việc chúng ta đang nhầm lẫn giữa dung lượng của bộ nhớ lưu trữ [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) và năng lực tư duy kiến tạo của một bộ óc sống.

Sự khác biệt giữa việc ghi nhớ cơ học và quá trình lý luận thực thụ có thể được chứng minh một cách vô cùng dễ dàng thông qua các thử nghiệm ngôn ngữ cơ bản. Người nghiên cứu hoàn toàn có thể đưa ra các bằng chứng không thể chối cãi để khẳng định rằng các mô hình ngôn ngữ lớn – bất kể bạn chọn thử nghiệm trên phiên bản hay mô hình tối tân nào – đều không phải là một dạng trí thông minh, ít nhất là theo các tiêu chuẩn triết học và [sinh lý học](https://nhavan.vn/bai-viet/loai-bo-chuot-rut) mà chúng ta sử dụng để định nghĩa và công nhận thế nào là trí thông minh.

Quá trình giải ảo này hoàn toàn không cần phải sử dụng đến một bài kiểm tra phức tạp ở cấp độ tiến sĩ để có thể chứng minh.

Tất cả những gì một người dùng cần thực hiện là chủ động đặt ra những dạng câu hỏi đặc thù, yêu cầu hệ thống LLM phải thực hiện một dạng nhiệm vụ suy luận logic nào đó – những nhiệm vụ mang tính chất diễn dịch hoặc quy nạp mà hoàn toàn không thể được trả lời chính xác chỉ bằng cách đơn thuần tìm kiếm và ghi nhớ dữ liệu văn bản – và ngay lập tức, bạn sẽ thấy rõ giới hạn tư duy của công nghệ AI hiện tại.

Khi bị ép buộc phải bước ra khỏi những khuôn mẫu văn bản đã được học thuộc lòng để đối mặt với một tình huống mang tính suy luận nhân quả chưa từng xuất hiện trong dữ liệu huấn luyện, cỗ máy sẽ lập tức bộc lộ sự lắp ghép từ ngữ vô nghĩa, phơi bày bản chất của một con vẹt kỹ thuật số khổng lồ.

Khái niệm về sự ghi nhớ có thể được làm rõ thông qua ví dụ toán học kinh điển về hằng số Pi. Trong khi đại đa số công chúng chỉ cần sử dụng những chữ số đầu tiên của số pi – như 3.14 – vì mức độ đó đã là quá đủ cho hầu hết các [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) tính toán trong đời sống thường nhật, thì vẫn có một số ít người, chẳng hạn như tác giả của bài viết nghiên cứu này, lại có sở thích ghi nhớ tới 33 chữ số đầu tiên của dãy số vô hạn đó.

Trên bình diện của công nghệ điện toán, một hệ thống máy tính có cấu hình đủ mạnh hoàn toàn có thể dễ dàng ghi nhớ một cách tuyệt đối, hoặc tự động tính toán con số hằng số này với số lượng chữ số kéo dài tùy ý, không có giới hạn.

Tuy nhiên, thành tựu ghi nhớ hàng tỷ chữ số thập phân này hoàn toàn không có bất kỳ một sự liên quan nào đến năng lực của một trí thông minh thực sự. Việc một cỗ máy đọc vanh vách các số thập phân của số Pi, hay việc nó trích xuất chính xác một đoạn mã lệnh từ hàng triệu tài liệu lập trình, chỉ chứng tỏ [sức mạnh](https://nhavan.vn/bai-viet/bo-lo-tu-tin) của hệ thống bộ nhớ truy cập ngẫu nhiên – RAM – và tốc độ của bộ vi xử lý trung tâm – CPU.

Trí thông minh của [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) không được định hình bởi khả năng nhồi nhét dữ liệu, mà được định hình bởi khả năng tồn tại, thích nghi, đưa ra quyết định dựa trên trực giác và suy luận logic trong những điều kiện mà thông tin bị khuyết thiếu nghiêm trọng.

Do đó, việc đo lường trí thông minh của AI bằng khối lượng kiến thức mà nó có thể truy xuất là một sai lầm về mặt phương pháp luận.

## Sự ảo tưởng của Bài kiểm tra cuối cùng của nhân loại và ranh giới thực sự của trí thông minh

Những phân tích về sự bất lực của mô hình ngôn ngữ lớn trước các nhiệm vụ suy luận cơ bản chính là tiền đề để giới học thuật tiến hành giải phẫu một trong những dự án tham vọng nhưng cũng đầy [ảo tưởng](https://nhavan.vn/bai-viet/ao-tuong-hap-hoi) nhất của ngành trí tuệ nhân tạo hiện đại. Đứng trước sự phát triển vũ bão của công nghệ học máy, các tổ chức nghiên cứu đang nỗ lực thiết lập những rào cản đo lường tối thượng nhằm xác định xem liệu máy móc đã thực sự đạt đến ngưỡng thông minh của con người hay chưa.

Trong bối cảnh đó, Dan Hendrycks, vị Giám đốc đang điều hành Trung tâm An toàn AI, đã gửi một thông điệp học thuật đến các chuyên gia với nội dung khẳng định rằng công ty OpenAI gần đây đã cho ra mắt mô hình o1 với [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) xử lý thông tin được đánh giá là tương đương với năng lực của một sinh viên tiến sĩ vật lý trên nhiều tiêu chuẩn đo lường, tuy nhiên, giới khoa học vẫn chưa rõ liệu các hệ thống AI tiên tiến này có thực sự tiếp cận được mức độ nhận thức của chuyên gia hay bản chất chúng chỉ đang thực hiện hành vi bắt chước ngôn từ mà không hề có sự hiểu biết thực sự nào bên trong.

Để giải quyết triệt để sự hoài nghi và trả lời cho câu hỏi mang tính lịch sử này, Trung tâm An toàn AI đã bắt tay cùng với tổ chức Scale AI tiến hành phát triển một hệ thống tiêu chuẩn mới mang tên _Bài kiểm tra cuối cùng của nhân loại,_ bao gồm việc thu thập những câu hỏi vô cùng khó nhằn ở cấp độ hậu tiến sĩ, với kỳ vọng ngây thơ rằng hệ thống này sẽ chạm tới và đánh giá được ranh giới kiến thức cuối cùng của nhân loại.

Thoạt nghe qua, sáng kiến đo lường này có vẻ mang đậm tính hợp lý và sự nghiêm cẩn học thuật, nhưng khi đi sâu vào phân tích cấu trúc thiết kế của nó, chúng ta sẽ thấy đây là một dự án đầy rẫy những sai lầm ngay từ trong trứng nước.

### Mục đích và sai lầm trong thiết kế bài kiểm tra trắc nghiệm cho siêu trí tuệ

Lỗ hổng chết người đầu tiên của dự án _Bài kiểm tra cuối cùng của nhân loại_ nằm ở chính ý đồ và định dạng cấu trúc mà nhóm nghiên cứu đang nỗ lực thiết kế. Vấn đề cốt lõi là, những người khởi xướng dự án này thực chất hoàn toàn không muốn sử dụng các câu hỏi có khả năng thực sự kiểm tra kiến thức một cách sâu sắc và toàn diện.

Các kỹ sư và nhà phát triển hệ thống không mong muốn phải đối mặt với những câu hỏi phức tạp yêu cầu một câu trả lời mang tính tinh tế, có độ phân giải cao và thể hiện sự hiểu biết sâu sắc về tất cả các yếu tố ngoại vi cũng như các biến số liên quan đến vấn đề.

Theo lẽ tự nhiên của giới hàn lâm, họ đáng lẽ ra phải khao khát tìm kiếm những loại câu hỏi mang tính chất [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi), những vấn đề mở mà bạn thường sẽ đặt ra để thách thức một diễn giả uyên bác tại một buổi hội thảo khoa học, một sinh viên đang căng thẳng bảo vệ luận án trước hội đồng, hoặc một nhà nghiên cứu kỳ cựu đang nắm giữ quan điểm đối lập, đi ngược lại với số đông trong một vấn đề khoa học đang gây tranh cãi.

Những bối cảnh học thuật này đòi hỏi [khả năng tư duy](https://nhavan.vn/bai-viet/nhan-biet-tu-duy) biện chứng, sự linh hoạt trong việc sắp xếp luận điểm và năng lực bảo vệ chân lý bằng các bằng chứng thực nghiệm.

Tuy nhiên, điều mà nhóm thiết kế dự án thực sự khao khát lại vô cùng thực dụng và thiển cận: Họ chỉ đơn thuần muốn gom góp các câu hỏi dưới định dạng trắc nghiệm, những câu hỏi mang tính chất tĩnh tại mà họ _được cho là_ chỉ có thể được trả lời chính xác bởi một con người có năng lực, trình độ chuyên môn cao trong lĩnh vực ngách đó.

Việc thu hẹp bài kiểm tra trí thông minh vĩ đại nhất của nhân loại vào một bộ khuôn khổ trắc nghiệm là một hành động hạ thấp khái niệm trí tuệ xuống ngang hàng với một trò chơi đố vui trên truyền hình. Trong cấu trúc trắc nghiệm – multiple – choice, đáp án đúng luôn luôn hiện diện hữu hình ngay trước mắt người làm bài, bị trộn lẫn giữa các đáp án sai.

Nhiệm vụ của hệ thống LLM lúc này hoàn toàn không phải là kiến tạo ra một giải pháp từ con số không thông qua quá trình suy luận logic đa bước, mà nó chỉ đơn thuần phải vận hành thuật toán thống kê xác suất nhằm tính toán xem trong số các lựa chọn A, B, C, D có sẵn, chuỗi ký tự nào có mối liên kết xác suất lớn nhất với các từ khóa nằm trong câu hỏi, dựa trên hàng tỷ gigabyte dữ liệu mà nó đã quét qua trong quá trình huấn luyện.

image: https://nhavan.org/anh/van/kiem-tra-nhan-loai-03.jpg

Bài kiểm tra này không yêu cầu hệ thống phải hiểu định luật vật lý hay cấu trúc hóa học, nó chỉ yêu cầu hệ thống nhận diện đúng mô hình từ vựng.

Một bài thi như vậy có thể làm khó một người bình thường vì bộ não con người không thể lưu trữ lượng thông tin khổng lồ và ngách như một cuốn từ điển bách khoa, nhưng đối với một cỗ máy học máy, đây chỉ là một bài toán tìm kiếm cơ sở dữ liệu tốc độ cao.

Sự tương phản gay gắt giữa phương thức đánh giá của dự án này và hệ thống giáo dục hàn lâm của loài người càng làm nổi bật tính chất phi lý của nó. Trong thế giới thực, một sinh viên bảo vệ luận án hậu tiến sĩ không bao giờ được cấp bằng chỉ nhờ vào việc chọn đúng một đáp án trong bốn lựa chọn có sẵn.

Họ phải đứng trước hội đồng, đối diện với những câu hỏi mang tính chất khai mở, phải diễn giải logic, bảo vệ phương pháp luận, thừa nhận những giới hạn trong nghiên cứu của mình và thậm chí phải đối đáp lại những phản biện hoàn toàn bất ngờ chưa từng xuất hiện trong sách vở. Sự tương tác biện chứng đó mới chính là minh chứng cho một bộ óc đang tư duy.

Việc cố tình thiết kế một bài kiểm tra dành cho AI dưới dạng trắc nghiệm không nhằm mục đích đo lường trí thông minh thực sự, mà nhằm mục đích hợp thức hóa và tạo ra một ảo giác chiến thắng, giúp các công ty công nghệ dễ dàng tuyên bố rằng sản phẩm LLM của họ đã _vượt qua cấp độ tiến sĩ,_ từ đó thao túng sự kỳ vọng của [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai) và các nhà đầu tư.

Đây là một sự đánh tráo khái niệm nguy hiểm về mặt nhận thức luận.

### Sự bất khả thi của việc đo lường năng lực suy luận bằng câu hỏi tĩnh

Để chứng minh một cách thực tế và đanh thép về sự vô dụng của định dạng trắc nghiệm trong việc đánh giá trí tuệ ở cấp độ chuyên gia, một loạt các câu hỏi mang tính chất phản biện đã được đưa ra. Khi tiến hành phản hồi lại lời kêu gọi của Dan Hendrycks, tác giả nghiên cứu đã chủ động soạn thảo và đưa ra năm câu hỏi chuyên sâu được trích xuất từ lĩnh vực [vật lý thiên văn](https://nhavan.vn/bai-viet/dat-do-sao-hoa) – một điều kiện cực kỳ quan trọng là tất cả các câu hỏi này đều hoàn toàn không phù hợp, thậm chí phá vỡ hoàn toàn định dạng của bài kiểm tra tĩnh mà đội ngũ kỹ sư của Dan đang thiết kế – với mục đích thực sự kiểm tra mức độ trí thông minh và năng lực tổng hợp kiến thức của bất kỳ người thật hay hệ thống máy móc nào cố gắng trả lời chúng.

Bộ câu hỏi này bao gồm: Câu hỏi số 1 yêu cầu xác định trong điều kiện vật lý cụ thể nào thì hiệu ứng Mészáros không còn đóng vai trò là một sự xấp xỉ hữu ích đối với quá trình hình thành cấu trúc vĩ mô trong Vũ trụ sơ khai?; Câu hỏi số 2 đòi hỏi người trả lời phải mô tả chi tiết sự đóng góp của các nhà khoa học Robert Brout, Alexei Starobinskii, Rocky Kolb và Stephen Wolfram đối với việc hình thành ý tưởng lạm phát vũ trụ trong giai đoạn trước khi [nhà vật lý](https://nhavan.vn/bai-viet/vat-ly-y-thuc) Alan Guth chính thức xuất bản bài báo khoa học vô cùng nổi tiếng của mình.

Những câu hỏi này không tồn tại một đáp án duy nhất đúng theo kiểu tuyến tính, mà yêu cầu một sự tổng hợp và phân tích lịch sử khoa học, đánh giá vai trò độc lập của từng biến số và từng lý thuyết trong một bối cảnh rộng lớn.

Mức độ thách thức khả năng suy luận tiếp tục được đẩy lên cao độ qua các câu hỏi tiếp theo trong danh sách thử nghiệm. Câu hỏi số 3 yêu cầu một khả năng tổng hợp lý thuyết cực kỳ cao khi bắt buộc người trả lời phải tóm tắt được gốc rễ lý do cho thấy Vũ trụ của chúng ta, vốn phát sinh từ quá trình lạm phát, đã thực sự bắt đầu từ một trạng thái không kỳ dị; trong khi câu hỏi số 4 mang tính chất so sánh mô hình, yêu cầu giải thích một cách cặn kẽ tại sao kịch bản hệ thống hợp nhất hai sao lùn trắng dẫn đến hiện tượng siêu tân tinh loại Ia lại được [giới khoa học](https://nhavan.vn/bai-viet/dong-vat-choi-dua) đánh giá là vượt trội hơn, với các bằng chứng quan sát thực nghiệm cụ thể, so với kịch bản tích tụ khối lượng vượt quá giới hạn Chandrasekhar.

Cuối cùng, đỉnh cao của bài kiểm tra tư duy không gian học nằm ở câu hỏi số 5: Khi một quan sát viên đang trong trạng thái rơi tự do và vượt qua đường ranh giới chân trời sự kiện của một lỗ đen không quay, thì hình dạng hình học cụ thể của vùng không gian bên trong chân trời sự kiện, nơi vẫn duy trì sự kết nối nhân quả đối với vị quan sát viên đó, là gì?

Việc đưa ra năm câu hỏi mang tính chất mở và đòi hỏi tư duy giải trình phức tạp này không nhằm mục đích làm khó hệ thống bằng những kiến thức bí truyền, mà nhằm phơi bày một chân lý về mặt kiểm định tri thức.

Những câu hỏi đặc thù thuộc nhóm lĩnh vực vật lý thiên văn chuyên sâu này đòi hỏi ở người hoặc hệ thống thực hiện không chỉ một sự hiểu biết vô cùng sâu sắc về mặt kiến thức lý thuyết, mà cốt lõi hơn, còn cần đến khả năng lý luận đa chiều để có thể đưa ra một câu trả lời diễn dịch mang tính thỏa đáng và thuyết phục.

Đây hoàn toàn không phải là những sự thật rời rạc có thể được tra cứu dễ dàng trên bảng tuần hoàn hóa học hay danh bạ các hằng số vật lý, mà là những mạng lưới khái niệm liên thông với nhau, đòi hỏi một tư duy có khả năng đặt các giả thuyết lên bàn cân, so sánh các mô hình toán học và diễn đạt chúng bằng ngôn ngữ logic chặt chẽ.

Chính vì bản chất phức tạp và đòi hỏi khả năng tổ chức tư duy từ con số không này, đây chính là những yếu tố cốt tử mà định dạng cấu trúc trắc nghiệm tĩnh tại hoàn toàn bất lực và không thể nào đánh giá hay kiểm tra được. Nếu hệ thống AI được lập trình chỉ để chọn một lựa chọn có sẵn, nó sẽ [mãi mãi](https://nhavan.vn/bai-viet/tinh-yeu-trao-em) bị nhốt trong căn phòng của những con chữ vô hồn.

Việc không thể đưa ra một hệ thống bài kiểm tra tự luận phức tạp cho AI đã ngầm thừa nhận rằng giới nghiên cứu [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) sự yếu kém của LLM trong khả năng lập luận, nhưng họ vẫn cố tình sử dụng bài kiểm tra trắc nghiệm để che đậy đi khuyết điểm đó.

### Nguy cơ đánh tráo khái niệm giữa sự ghi nhớ vô hạn và trí tuệ nhân tạo tổng quát – AGI

Sự nguy hiểm của dự án _Bài kiểm tra cuối cùng của nhân loại_ không chỉ nằm ở tính sai lệch về mặt phương pháp, mà nằm ở hệ lụy nhận thức sâu sắc đối với tương lai của ngành [khoa học máy tính](https://nhavan.vn/bai-viet/lich-su-mat-ma). Nếu giới hàn lâm và các kỹ sư thực sự muốn thiết kế và xây dựng một bài kiểm tra có khả năng đo lường, xác định chính xác sự tồn tại của trí thông minh tổng quát – AGI, thì một tiêu chuẩn mang tính nguyên tắc là bài kiểm tra đó tuyệt đối không thể dễ dàng bị vượt qua và đánh bại chỉ bằng cách sử dụng một bộ dữ liệu huấn luyện khổng lồ để nhồi nhét thông tin.

Ý tưởng ngây thơ và có phần thiển cận cho rằng việc một hệ thống máy tính đạt được khả năng _ghi nhớ vô hạn_ mọi thông tin trên internet sẽ tương đương với việc nó sở hữu AGI thực thụ là một [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) hoàn toàn phi lý và phản khoa học, bởi vì dấu ấn độc đáo nhất, bản chất định hình nhất của một trí thông minh thực sự chính là năng lực suy luận trừu tượng và khả năng tự suy diễn để tìm ra giải pháp trong những điều kiện môi trường mà thông tin cung cấp bị khuyết thiếu, mâu thuẫn hoặc không đầy đủ.

Con người có khả năng phát minh ra thuyết tương đối hay cơ học [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) không phải vì họ có cơ sở dữ liệu lớn hơn những người khác, mà vì họ sở hữu khả năng liên kết các dữ kiện tưởng chừng không liên quan bằng một bước nhảy vọt của trí tưởng tượng logic.

Việc đánh đồng năng lực ghi nhớ với trí thông minh sẽ tạo ra một tiền lệ vô cùng độc hại cho ngành công nghiệp phát triển trí tuệ nhân tạo. Nếu xã hội chấp nhận rằng một hệ thống có khả năng vượt qua một kỳ thi lý thuyết bằng cách quét cơ sở dữ liệu là một hệ thống _thông minh ngang bằng tiến sĩ,_ chúng ta sẽ đối mặt với một tương lai nơi các quyết định quan trọng mang tính chất sinh tử của y tế, đạo đức hay quân sự bị giao phó cho một hệ thống dự đoán từ vựng không hề có khả năng chịu trách nhiệm đạo đức hay thấu hiểu bối cảnh nhân quả.

Một sinh viên con người ghi nhớ toàn bộ từ điển y khoa mà không biết cách vận dụng kiến thức đó để cấp cứu một [bệnh nhân](https://nhavan.vn/bai-viet/tho-lo-bac-si) thực tế sẽ bị đánh giá là vô dụng; tương tự như vậy, một hệ thống LLM sở hữu hàng nghìn tỷ tham số nhưng không thể trả lời một câu hỏi lý luận logic đơn thuần cũng chỉ nên được coi là một công cụ hỗ trợ tìm kiếm nâng cao, chứ tuyệt nhiên không phải là một thực thể thông minh độc lập.

Sự phát triển của trí tuệ không được đo bằng dung lượng của thư viện, mà bằng khả năng kiến tạo ra những cuốn sách mới chưa từng được viết.

Từ những phân tích cặn kẽ về bản chất của hệ thống học máy và những lỗ hổng trong phương pháp đo lường, chúng ta có thể đi đến một kết luận không thể chối cãi. Do những giới hạn cố hữu về mặt triết học và kỹ thuật, việc lên kế hoạch tạo ra cái gọi là _Bài kiểm tra cuối cùng của nhân loại_ bằng cách [lạm dụng](https://nhavan.vn/bai-viet/nghia-vu-cha-me) và sử dụng thuần túy các câu hỏi dạng trắc nghiệm, vốn chỉ được thiết kế hoàn toàn dựa trên khối lượng kiến thức thống kê tĩnh thay vì đo lường khả năng lý luận động, là một sự thất bại thảm hại và rõ ràng ngay từ khi dự án bắt đầu.

Trong tương lai gần, cho dù các công ty công nghệ có thể tự hào tuyên bố về một sự thành công vang dội trên truyền thông khi một phiên bản mô hình LLM tiên tiến nào đó cuối cùng cũng đánh bại và vượt qua bài kiểm tra trắc nghiệm này với điểm số tuyệt đối, thì thành tích kỹ thuật số vô hồn điều này cũng sẽ không bao giờ phản ánh được sự xuất hiện của một AGI thực sự đang hiện diện trên [trái đất](https://nhavan.vn/bai-viet/tim-kiem-khung-long).

Nó chỉ là một bản báo cáo thành tích về năng lực kỹ thuật ép xung máy tính, chứ không mang lại bất kỳ một sự khai sáng nào về sự trỗi dậy của một ý thức nhân tạo đích thực.

## Thử kiểm tra khả năng đối chiếu 2 bản in

Với công việc biên tập, có thể thử một nhiệm vụ nhỏ hơn. Giao cho hệ thống 2 bản in có một câu khác nhau, yêu cầu chỉ ra chỗ khác, ghi đúng nguồn và nói rõ điều gì chưa đủ chứng cứ để kết luận. Chấm riêng việc nhận ra sai khác, độ chính xác khi dẫn văn bản và cách xử lý chỗ còn ngờ.

Muốn biết có thể giao việc đến đâu, nên tính thêm thời gian người biên tập bỏ ra để kiểm tra và sửa. Một bản trả lời nhanh nhưng có nhiều tên sách không tồn tại có thể làm cả công việc lâu hơn.

Cuộc cách mạng của trí tuệ nhân tạo tạo sinh, với đại diện ưu tú nhất là các mô hình ngôn ngữ lớn – LLMs, đã mang đến cho nhân loại một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) trích xuất và tổng hợp thông tin với sức mạnh vô tiền khoáng hậu. Tuy nhiên, hành trình giải phẫu bản chất của các mô hình này đã bóc trần một thực tế phũ phàng: Đằng sau sự lưu loát đáng kinh ngạc của ngôn từ là một cấu trúc thuật toán học máy chỉ đơn thuần hoạt động dựa trên biểu đồ phân phối xác suất thống kê, hoàn toàn phụ thuộc và bị giam cầm trong những định kiến của bộ dữ liệu huấn luyện.

Sự thất bại của hệ thống này trước những câu hỏi toán học đơn giản, sự ảo giác khi phải nhận diện một nghệ sĩ trượt patin trong quá khứ, hay sự bất lực trong việc [nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) bối cảnh văn hóa của những từ lóng đương đại, tất cả đều chứng minh rằng LLMs thiếu vắng hoàn toàn nền tảng cốt lõi của ý thức: Khả năng suy luận logic, năng lực thấu hiểu nhân quả và sự tinh tế trong việc giải mã không gian trừu tượng.

Việc giới công nghệ cố tình sử dụng _Bài kiểm tra cuối cùng của nhân loại_ dưới định dạng trắc nghiệm tĩnh tại nhằm chứng minh năng lực của AI là một nỗ lực tuyệt vọng nhằm đánh tráo khái niệm giữa sự _ghi nhớ cơ học vô hạn_ và _trí thông minh thực thụ._ Trí tuệ của loài người – khả năng tự lý luận trong sự mơ hồ, khả năng kiến tạo giả thuyết mới từ những điều kiện thiếu hụt thông tin – vẫn là một pháo đài [bất khả xâm phạm](https://nhavan.vn/bai-viet/bat-kha-xam-pham) mà thuật toán thống kê xác suất chưa thể chạm tới.

Sự công nhận những giới hạn này không phải là hành động phủ nhận giá trị của công nghệ, mà là một sự tỉnh táo triết học cần thiết, giúp nhân loại tránh khỏi ảo tưởng tự trao quyền sinh sát tri thức cho những cỗ máy phân tích từ vựng vô hồn.

image: https://nhavan.org/anh/bia/0001-0420.jpg