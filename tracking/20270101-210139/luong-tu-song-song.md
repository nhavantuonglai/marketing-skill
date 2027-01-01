---
pubDatetime: 2023-05-12T10:10:00Z
title: Máy tính lượng tử có dùng vũ trụ song song?
description: Chip Willow của Google đã làm được gì trong chưa đầy 5 phút? Phân biệt kết quả lấy mẫu, phép thử sửa lỗi và cách diễn giải về nhiều thế giới song song.
image: https://nhavan.org/anh/van/luong-tu-song-song-10.jpg
tags:
  - khoa hoc
  - vu tru
  - vat ly thien van
  - khoa hoc vu tru
  - vat ly luong tu
  - luong tu hoc
  - phep tinh luong tu
  - vu tru song song
  - da vu tru
  - luong tu song song
  - chip willow
  - dien giai nhieu the gioi
  - nguyen dan nguyen
author: nguyen dan nguyen
---

_Một phép tính lượng tử chạy nhanh và một thiết bị giữ được thông tin lâu hơn nhờ sửa lỗi là hai thành tựu khác nhau. Liệu kết quả nào trong đó có thể cho ta biết có vũ trụ song song hay không?_

Một nhóm nghiên cứu công bố chiếc máy của họ hoàn thành một phép tính trong thời gian ngắn hơn nhiều so với ước tính cho một máy tính thông thường. Muốn hiểu con số ấy, ta cần biết họ giao cho máy việc gì, lấy cách tính nào làm mốc và chấp nhận sai số bao nhiêu. Một nhóm khác có thể dùng chính những thông tin ấy để kiểm tra lại phép so sánh.

Còn khi có người nói chiếc máy làm nhanh được như vậy là nhờ những bản sao của nó ở các thế giới khác, ta cần hỏi thêm một câu. Cách giải thích ấy dự đoán kết quả đo nào khác với những cách hiểu còn lại của cơ học lượng tử?

## Sự rạch ròi giữa đột phá công nghệ và những ảo tưởng truyền thông trong tính toán lượng tử

Trong những năm gần đây, máy tính lượng tử luôn đứng ở vị trí tâm điểm của những cuộc thảo luận khoa học cũng như những kỳ vọng công nghệ lớn lao nhất của nhân loại. Nó đồng thời là một thành tựu khoa học đáng kinh ngạc với tiềm năng giải quyết hàng loạt [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) hiện nay vốn không thể giải quyết được bằng phương pháp thông thường, và cũng là nguồn cơn của những tuyên bố khoa trương, sai lệch hoàn toàn với thực tế vật lý khách quan.

Lịch sử truyền thông công nghệ đã ghi nhận không ít những sự kiện cường điệu hóa nhằm mục đích thu hút sự chú ý. Chẳng hạn, vào năm 2021, có tuyên bố ồn ào rằng nhóm nghiên cứu máy tính lượng tử của Google đã phát triển một _tinh thể thời gian_ vi phạm các định luật nhiệt [động lực](https://nhavan.vn/bai-viet/dong-luc-noi-so) học; thực tế là phần đầu về tinh thể thời gian là đúng, nhưng phần thứ hai về việc vi phạm nhiệt động lực học thì hoàn toàn sai.

Sự việc tương tự lặp lại vào cuối năm 2022, khi một nhóm nghiên cứu tuyên bố đã chứng minh sự tồn tại của _hố giun_ bằng một máy tính [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon), một tuyên bố mà giới chuyên môn ngay lập tức chỉ trích là điều hoàn toàn sai từ đầu đến cuối.

Và giờ đây, trong năm 2024, Google đã giới thiệu một con chip lượng tử mới có tên Willow, mà người sáng lập và đứng đầu bộ phận AI lượng tử của Google lại tiếp tục gây chấn động khi đưa ra một phát ngôn vượt ngoài khuôn khổ [khoa học máy tính](https://nhavan.vn/bai-viet/lich-su-mat-ma): Ông tuyên bố rằng nó chứng minh sự tồn tại của các vũ trụ song song.

image: https://nhavan.org/anh/van/luong-tu-song-song-10.jpg

Đối diện với những tuyên bố mang tính chất giật gân và kỳ quặc như vậy từ một tập đoàn công nghệ hàng đầu, sự hoài nghi là một phản xạ hoàn toàn hợp lý và cần thiết của công chúng cũng như giới học thuật. Độc giả Whitney Clavin chắc chắn đã nghi ngờ điều đó khi cô viết thư đặt câu hỏi về những lời đồn điên rồ liên quan đến việc đột phá tính toán lượng tử của Google cung cấp bằng chứng cho [đa vũ trụ](https://nhavan.vn/bai-viet/da-vu-tru-ton-tai).

Trong một thời đại mà tin tức chủ yếu là những câu chuyện được giật tít, nơi một người hoặc một nhóm có thẩm quyền có thể tự do đưa ra những tuyên bố gây sốc thiếu kiểm chứng, việc duy trì tư duy [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) và đặt ra câu hỏi duy nhất thực sự quan trọng – _Sự thật ở đây là gì?_ – là một kỹ năng sống còn.

Bài viết này sẽ đi sâu vào việc giải phẫu nền tảng cốt lõi của tính toán lượng tử, phân tích chi tiết về những thành tựu thực sự ấn tượng mà chip Willow đã đạt được trong lĩnh vực sửa lỗi, và quan trọng nhất là bác bỏ một cách triệt để những liên hệ vô căn cứ giữa máy tính lượng tử và các khái niệm mang tính giả thuyết triết học như đa vũ trụ hay vũ trụ song song.

Việc phân tách rõ ràng giữa thành tựu kỹ thuật thực tế và những phát ngôn khoa trương là điều kiện tiên quyết để đánh giá đúng đắn vị trí hiện tại và [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) thực sự của kỷ nguyên lượng tử.

image: https://nhavan.org/anh/van/luong-tu-song-song-11.jpg

## Hai cách chuẩn bị qubit cho cùng kết quả trên một trục đo

Hãy hình dung 2 cách chuẩn bị một qubit đều cho 0 và 1 với xác suất ngang nhau khi đo theo cách quen thuộc. Nếu chỉ nhìn bản ghi của phép đo đó, ta không phân biệt được 2 cách chuẩn bị.

Nhưng nếu 2 trạng thái chồng chập có pha tương đối trái nhau, một thao tác thích hợp trước lúc đo có thể đưa trạng thái này về 0 và trạng thái kia về 1 một cách chắc chắn. Đây là điều hình ảnh tung đồng xu thông thường bỏ sót.

Để [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) tại sao máy tính lượng tử lại có tiềm năng vượt trội trong một số lĩnh vực nhất định, đồng thời không bị cuốn theo những lời hứa hẹn viển vông, chúng ta cần phải quay trở lại với những định lý nền tảng nhất của cả khoa học máy tính cổ điển và cơ học lượng tử.

Trước tiên, phải khẳng định rằng máy tính lượng tử là có thật, và chúng thực sự có tiềm năng rất lớn trong việc giúp chúng ta giải quyết một cách hiệu quả một loạt các vấn đề đặc thù mà các máy tính thông thường – hay máy tính cổ điển – không thể giải quyết một cách hiệu quả.

Tuy nhiên, cần phải lưu ý đặc biệt rằng từ _hiệu quả_ đã được nhấn mạnh, bởi vì một trong những lầm tưởng phổ biến và lớn nhất về máy tính lượng tử là chúng có khả năng giải quyết những vấn đề logic mà máy tính cổ điển hoàn toàn không thể giải quyết được; điều đó hoàn toàn không đúng. Bất kỳ vấn đề logic nào có thể được tính toán và mô phỏng trên một máy tính lượng tử thì về mặt lý thuyết, cũng có thể được mô phỏng chính xác trên một máy tính cổ điển, đây chính là cốt lõi của một khái niệm rất nổi tiếng và mang tính nền tảng trong khoa học máy tính: _Định đề Church – Turing._ Máy tính lượng tử không phát minh ra một loại toán học mới, chúng chỉ cung cấp một phương tiện để đi đến kết quả nhanh hơn trong những cấu trúc [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) cụ thể.

image: https://nhavan.org/anh/van/luong-tu-song-song-09.jpg

Sự khác biệt lớn và mang tính chất cơ bản nhất giữa máy tính cổ điển và máy tính lượng tử nằm ở cách chúng biểu diễn và xử lý đơn vị thông tin nhỏ nhất. Trong thế giới của máy tính cổ điển, cách các thiết bị lưu trữ thể rắn hoạt động ngày nay hoàn toàn dựa trên sự có mặt hoặc vắng mặt của các hạt mang điện trên một lớp nền hay một cổng vật lý – gate.

Sự hiện diện hay vắng mặt này làm nhiệm vụ cản hoặc cho phép dòng điện chạy qua, từ đó [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) thông tin thành trạng thái 0 hoặc một một cách dứt khoát.

Trong khi máy tính cổ điển dựa trên các bit cứng nhắc này, nơi mà tất cả thông tin luôn luôn và chỉ có thể tồn tại ở trạng thái nhị phân – tức là _0_ hoặc _1_ – ở cả hai thời điểm: Khi bạn đo nó và trong thời gian _giữa_ khi bạn thực hiện phép tính. Điều này có nghĩa là tại bất kỳ khoảnh khắc nào của quá trình xử lý, một bit cổ điển luôn có một giá trị xác định tuyệt đối.

Do đó, một hệ thống cổ điển hai trạng thái luôn thể hiện đặc tính mà trong đó mọi thứ đều ở trạng thái xác định là _0_ hoặc _1_ một cách độc lập. Sự rõ ràng và dễ đoán này là nền tảng tạo nên độ tin cậy của kỷ nguyên [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) hiện tại.

Ngược lại, thế giới lượng tử mở ra một cánh cửa cho sự mơ hồ có tính toán. Máy tính lượng tử dựa trên các đơn vị thông tin mới gọi là qubit, nơi mà thông tin chắc chắn luôn xuất hiện ở trạng thái nhị phân – _0_ hoặc _1_ – khi bạn thực hiện phép đo kết quả cuối cùng, nhưng điểm kỳ diệu nằm ở khoảng thời gian _giữa._ Trong khoảng thời gian _giữa_ này, khi bạn đang thực hiện phép tính trên nó, một qubit có thể tồn tại trong một trạng thái hoàn toàn không xác định, nơi nó có thể tồn tại trong trạng thái chồng chập của _0_ và _1_ đồng thời.

Về mặt nguyên tắc, chúng ta có thể chuyển từ bit sang qubit bằng cách thay vì sử dụng một gate với điện tích cố định, chúng ta sẽ có một bit lượng tử chỉ hiển thị kết quả đọc ra là 0 hoặc một khi được đo lường, nhưng lại có khả năng duy trì trạng thái chồng chập tinh tế đó trong toàn bộ quá trình các phép tính phức tạp được thực hiện trên đó.

Một qubit có thể tồn tại trong một trạng thái lượng tử mà nó đồng thời mang thuộc tính của cả hai trạng thái có thể có; ở một hệ thống siêu dẫn chẳng hạn, một vòng làm từ vật liệu siêu dẫn có thể cho phép dòng điện chạy theo cả hai hướng là _thuận chiều kim đồng hồ_ và _ngược chiều kim đồng hồ_ cùng một lúc, từ đó tạo ra một trạng thái chồng chập giữa hai trạng thái _lên_ và _xuống._ Trong khi máy tính cổ điển chỉ tính toán bằng các _bit,_ máy tính lượng tử tính toán bằng các _qubit,_ mang lại cho chúng một mức độ linh hoạt chưa từng có – và đi kèm với đó là [sức mạnh](https://nhavan.vn/bai-viet/bo-lo-tu-tin) tính toán khổng lồ theo cấp số nhân – mà máy tính cổ điển vĩnh viễn không thể đạt được do hạn chế vật lý.

image: https://nhavan.org/anh/van/luong-tu-song-song-02.jpg

Việc vận hành dựa trên hệ thống [cơ học lượng tử](https://nhavan.vn/bai-viet/hoa-hop-luong-tu) hai trạng thái này – nơi chỉ có hai kết quả có thể được đo – ví dụ điển hình như một electron có trạng thái spin _lên_ hoặc _xuống,_ một nguyên tử phóng xạ có trạng thái _chưa phân rã_ hoặc _đã phân rã,_ một hạt photon có tính phân cực _trái_ hoặc _phải,_ vân vân, nhưng trạng thái lượng tử chính xác lại vẫn còn không xác định cho đến khi thực hiện phép đo quan trọng đó – cho phép hệ thống duy trì được tính toán song song tự nhiên của các xác suất.

Khả năng duy trì sự chồng chập và tính [bất định](https://nhavan.vn/bai-viet/thich-nghi-bat-dinh) hai trạng thái này chính là yếu tố cho phép thực hiện những loại phép tính mới mang tính cơ bản – đôi khi được giới chuyên môn gọi là các _cổng lượng tử_ – trên máy tính lượng tử, bên cạnh các phép tính nhị phân cổ điển mà chúng vẫn hoàn toàn có thể thực hiện được.

Sự chuyển mình từ trạng thái xác định sang trạng thái xác suất này chính là nền tảng động lực cho mọi tuyên bố về sức mạnh ưu việt của máy tính lượng tử so với các siêu máy tính [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha) nhất.

## Phân loại bài toán và cuộc đua hướng tới lợi thế lượng tử

Sự ra đời của qubit không có nghĩa là sự thay thế hoàn toàn cho bit cổ điển. Mặc dù nhiều người trong giới truyền thông cũng như công chúng thường đưa ra tuyên bố thiếu cơ sở rằng sự ra đời của máy tính lượng tử sẽ tự động dẫn đến tốc độ tính toán vượt trội trên mọi lĩnh vực ứng dụng so với máy tính cổ điển, nhưng xét trên phương diện khoa học máy tính, điều này rất khó có khả năng xảy ra.

Trong thực tế thiết kế thuật toán, đối với hầu hết các loại phép tính thông thường, những khả năng bổ sung mạnh mẽ này của qubit lại hoàn toàn trở nên vô dụng và thừa thãi.

Nếu bạn muốn thực hiện các chức năng cơ bản như cộng hoặc trừ, nhân hoặc chia, hay thực thi các hàm logic điều kiện như IF, AND, OR, NOT, và vân vân, thì một chiếc máy tính cổ điển có thể thực hiện các chức năng này một cách cực kỳ hiệu quả, với chi phí thấp và tương đương, thậm chí nhỉnh hơn như một máy tính lượng tử; do đó, hoàn toàn không có lợi thế gì khi sử dụng cấu trúc tính toán lượng tử phức tạp cho các tác vụ này.

[Mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) giữa hai hệ thống này không phải là sự thay thế, mà là sự bổ sung. Nếu bạn có thể thiết kế một thuật toán rõ ràng – hay một phương pháp làm việc từng bước tuần tự – để thực hiện một tác vụ tính toán, bạn hoàn toàn có thể lập trình nó một cách ổn định vào một máy tính cổ điển.

Thay vào đó, những chiếc máy tính tốt nhất trong tương lai sẽ được thiết kế dưới dạng các _hệ thống lai:_ Chúng sẽ có khả năng chọn lọc tận dụng phần cứng lượng tử cho các ứng dụng đặc thù mà ở đó _Lợi Thế Lượng Tử_ có thể đạt được, nhưng vẫn kiên quyết sử dụng các kỹ thuật tính toán cổ điển tin cậy cho tất cả các ứng dụng còn lại, tức là phần lớn các ứng dụng đời sống hàng ngày.

image: https://nhavan.org/anh/van/luong-tu-song-song-01.jpg

Tuy nhiên, giá trị cốt lõi của máy tính lượng tử không nằm ở việc làm những việc cũ nhanh hơn, mà nằm ở việc mở ra những khả năng mới. Có một số lớp phép tính mà chúng ta gọi là những tác vụ _tốn kém về mặt tính toán_ khi bắt buộc phải sử dụng máy tính cổ điển. Những tác vụ này được định nghĩa bởi các đặc điểm vô cùng tốn kém: Chúng rất khó lập trình và đòi hỏi nhiều bước tính toán phức tạp; chúng yêu cầu một số lượng cực lớn các bit nhị phân chỉ để mã hóa toàn bộ thông tin trạng thái cần thiết; chúng yêu cầu một lượng lớn sức mạnh tính toán vi xử lý để thực thi các bước đó; và do đó, chúng luôn cần một khoảng thời gian tính toán khổng lồ, thường kéo dài hàng ngàn năm, để cho ra kết quả cuối cùng.

Đây chính là địa hạt nơi các định luật cơ học lượng tử bắt đầu phô diễn sức mạnh tuyệt đối của mình, biến những trở ngại không thể vượt qua của điện toán cổ điển thành những bài toán có thể giải quyết được.

image: https://nhavan.org/anh/van/luong-tu-song-song-08.jpg

Khi đặt ra câu hỏi rằng những vấn đề tính toán nào có thể được giải quyết hiệu quả hơn bởi một máy tính lượng tử so với sức mạnh của một máy tính cổ điển, [câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) từ cộng đồng nghiên cứu chỉ ra rằng có hai loại vấn đề chính như sau. Loại thứ nhất là những vấn đề vô ích, chúng được thiết kế một cách vô cùng cụ thể chỉ vì chúng _rẻ về mặt tính toán_ đối với các kiến trúc máy tính có thể tận dụng qubit, sử dụng tính bất định hai trạng thái, và/hoặc các cổng lượng tử cơ bản, nhưng lại tỏ ra _tốn kém_ một cách cực độ, bất khả thi đối với các máy tính cổ điển tốt nhất.

Loại thứ hai, cũng là đích đến cuối cùng của toàn bộ ngành công nghiệp, là những vấn đề hữu ích thực sự có giá trị thực tế cao đối với nhân loại, bao gồm việc mô phỏng chính xác hành vi của các hệ thống lượng tử hóa học và vật liệu dựa trên chính tính bất định hai trạng thái đó. Sự phân chia rạch ròi này không chỉ là một trò chơi ngôn từ học thuật, mà nó là thước đo duy nhất để đánh giá sự [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) của bất kỳ dự án lượng tử nào.

Cuộc đua hiện tại trong ngành công nghiệp được định nghĩa bằng hai cột mốc quan trọng. Cột mốc thứ nhất, một dạng minh chứng mang tính kỹ thuật, được gọi là _quyền lực lượng tử,_ nhưng đôi khi cũng được các nhà tiếp thị gọi mập mờ là _lợi thế lượng tử_ mà không có bất kỳ lưu ý nào thêm để giải thích về sự thiếu vắng tính ứng dụng của nó.

Dạng lợi thế lượng tử phi thực tế – hay quyền lực lượng tử – này lần đầu tiên đã được [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) đạt được vào khoảng từ năm 2017 đến 2019 và đã được chứng minh, xác nhận lại nhiều lần sau đó bởi các phòng thí nghiệm khác nhau.

Nó xảy ra khi chúng ta mới chỉ sử dụng được máy tính lượng tử để giải quyết những vấn đề vô dụng một cách nhanh hơn rất nhiều so với máy tính cổ điển: Những vấn đề mà máy tính lượng tử có thể thực thi một cách hiệu quả trong khi siêu máy tính cổ điển thì không thể, nhưng trớ trêu là chúng hoàn toàn không có bất kỳ giá trị khoa học nào hoặc tính ứng dụng nào trong thực tế đời sống hay công nghiệp.

Cột mốc thứ hai, vĩ đại hơn rất nhiều, là khi – hoặc nếu, bởi vì điều này cho đến nay vẫn chưa hề xảy ra – chúng ta có thể thực sự sử dụng được một hệ thống máy tính lượng tử để giải quyết trọn vẹn một vấn đề hữu ích nào đó nhanh hơn bất kỳ máy tính cổ điển nào có thể giải quyết.

Khi đó, chúng ta mới chính thức đạt được một cột mốc đáng kinh ngạc thực sự: _Lợi thế lượng tử_ – hoặc đôi khi được giới hạn lại bằng thuật ngữ rõ ràng hơn là _lợi thế lượng tử thực tiễn._ Khả năng mang tính đột phá này có khả năng sẽ xuất hiện và mang lại lợi ích đầu tiên trong các lĩnh vực nghiên cứu đòi hỏi mô phỏng phức tạp như khoa học vật liệu, vật lý năng lượng cao hoặc ứng dụng mô phỏng phân tử trong hóa học lượng tử.

Đây mới chính là đỉnh cao, là _Chén Thánh_ mà các tập đoàn công nghệ như Google, IBM hay Microsoft đang ráo riết đổ hàng tỷ đô la vào để theo đuổi.

## Những trở ngại vật lý và bước đột phá sửa lỗi lượng tử của chip Willow

Bất chấp những thành tựu ban đầu về _quyền lực lượng tử,_ con đường tiến tới _lợi thế lượng tử thực tiễn_ không hề rải đầy hoa hồng. Có ba thách thức lớn mang tính bản chất vật lý đang nổi lên và cản trở sự phát triển của công nghệ này. Thách thức lớn đầu tiên là tính mỏng manh của thông tin: Rất khó để duy trì trạng thái lượng tử của một qubit ổn định; thực tế là chúng chỉ có thể tồn tại trong các trạng thái không xác định này trong một khoảng thời gian vô cùng ngắn – thường tối đa chỉ kéo dài vài chục micro giây – trước khi chúng vô tình tương tác với môi trường bên ngoài dẫn đến hiện tượng _mất kết hợp lượng tử,_ một quá trình tàn nhẫn phá hủy hoàn toàn _tính lượng tử_ tinh vi của máy tính lượng tử.

Thách thức thứ hai là vấn đề quy mô: Rất khó để có thể duy trì số lượng lớn các qubit cùng hoạt động đồng thời một cách đáng tin cậy; trong khi các máy tính cổ điển hiện đại ngày nay có khả năng tận dụng và xử lý lượng thông tin khổng lồ ở mức megabyte, gigabyte, terabyte và thậm chí petabyte, thì chiếc máy tính lượng tử hiện tại tiên tiến nhất, ví dụ như với chip Willow của Google, mới chỉ khiêm tốn vượt qua được ngưỡng 100 qubit, với chính xác 105 qubit hoạt động trên một con chip lượng tử duy nhất.

Và, có lẽ là thách thức lớn nhất và hóc búa nhất về mặt toán học cũng như phần cứng, chính là vấn đề _sửa lỗi lượng tử:_ Thực tế phũ phàng là không có bất kỳ một mạch lượng tử nào có thể hoạt động đáng tin cậy 100% – chúng luôn luôn gây ra lỗi do bản chất thống kê. Lỗi phát sinh trong quá trình xử lý sẽ tăng lên theo cấp số nhân theo thời gian tính toán và tỷ lệ thuận với số lượng qubit được tích hợp trong mạch, và do đó, việc cần có một loại hệ thống sửa lỗi nào đó để giảm thiểu vấn đề này là một mệnh lệnh bắt buộc nếu muốn tiến xa hơn.

image: https://nhavan.org/anh/van/luong-tu-song-song-07.jpg

Đối mặt với những rào cản khổng lồ này, một quan niệm trực quan nhưng sai lầm thường xuất hiện: Nhiều qubit hơn thì hệ thống sẽ có nhiều lỗi hơn, đúng không? May mắn thay, câu trả lời là không hẳn vậy. Dựa trên những lý thuyết thông tin lượng tử, trong một số điều kiện kỹ thuật nhất định, như đã được các nhóm nghiên cứu chứng minh thực nghiệm vào năm 2023, việc thiết kế một hệ thống có nhiều qubit vật lý hơn – nhưng giữ số lượng qubit logic sử dụng cho thuật toán ở mức thấp – thực chất có thể dẫn đến việc cải thiện một cách đáng kể trong khả năng sửa lỗi, cho phép hệ thống tự động kéo dài thời gian tính toán hiệu dụng trước khi xảy ra mất kết hợp lượng tử và do đó, mở ra cánh cửa cho phép thực hiện các phép tính lượng tử phức tạp và mạnh mẽ hơn rất nhiều.

Sự gia tăng số lượng qubit không nhất thiết dẫn đến sự sụp đổ của mạch nếu chúng được tổ chức thành một cấu trúc sửa lỗi hoàn hảo.

Đây chính là lúc con chip Willow của Google tỏa sáng và khẳng định vị thế công nghệ của nó. Chip Willow của Google, mặc dù đã rất ấn tượng với thành tích vượt qua ngưỡng 100 qubit hoạt động trên một chip duy nhất và thực hiện thành công một phép tính – dù về cơ bản là một bài toán vô dụng – hiệu quả hơn bất kỳ siêu máy tính cổ điển nào, nhưng giá trị cốt lõi của nó nằm ở việc nó đã giải quyết được một vấn đề đã tồn tại lâu dài và vô cùng [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) trong cấu trúc việc sửa lỗi lượng tử.

Với việc ra mắt thành công chip Willow, đội ngũ kỹ sư của Google đã thực sự chứng minh được trên thực tế rằng lỗi lượng tử hoàn toàn có thể được hệ thống giảm thiểu một cách _lũy thừa_ khi máy tính lượng tử chủ động mở rộng số lượng các qubit vật lý trên bề mặt chip. [Nhà vật lý](https://nhavan.vn/bai-viet/vat-ly-y-thuc) Hartmut Neven, người sáng lập và giữ vai trò lãnh đạo dự án Google Quantum AI, đã có một nhận xét một cách chính xác về tầm vóc của công trình này: _Willow có thể giảm lỗi theo lũy thừa khi chúng tôi mở rộng số lượng qubit. Điều này giải quyết một thách thức quan trọng trong việc sửa lỗi lượng tử mà lĩnh vực này đã theo đuổi trong gần 30 năm qua._ Lời nhận định về kỹ thuật đó là hoàn toàn đúng và thành tựu này thực sự đáng kinh ngạc đối với toàn thể giới khoa học máy tính.

Việc kiểm soát được tỷ lệ lỗi là một bước ngoặt, đây là một thành tựu xuất sắc không thể phủ nhận, trực tiếp đẩy nhanh tiến bộ của nhân loại trên [con đường dài](https://nhavan.vn/bai-viet/thanh-cong-no-muon) và khó khăn cuối cùng hướng tới một dạng lợi thế lượng tử thực tiễn trong những thập kỷ tới.

image: https://nhavan.org/anh/van/luong-tu-song-song-03.jpg

Tuy nhiên, sự xuất sắc về mặt kỹ thuật không nên bị nhầm lẫn với sự hoàn thiện của ứng dụng. Chúng ta bắt buộc phải thừa nhận rằng chúng ta vẫn chưa đạt được cột mốc ứng dụng thực tế đó. _Chuẩn mực_ đo lường mà chip Willow của Google – và toàn bộ đội ngũ tiếp thị – đang quảng bá trên các phương tiện thông tin đại chúng thực chất chỉ là một bài toán vô dụng về mặt cơ bản, nó chỉ nổi bật và được lựa chọn vì tính độ tốn kém khủng khiếp trong tính toán đối với máy tính cổ điển: Quá trình này được gọi là _lấy mẫu mạch ngẫu nhiên._ Trong khi việc thực hiện quá trình lấy mẫu mạch ngẫu nhiên này được biết đến là một nhiệm vụ toán học khó nhất đối với hệ thống máy tính cổ điển, thì đồng thời nó cũng được đánh giá là một ứng dụng vô dụng nhất mà một máy tính lượng tử có thể thực hiện được.

Sự thật không thể phủ nhận là Willow đã thực hiện phép [tính ngẫu nhiên](https://nhavan.vn/bai-viet/su-kien-ngau-nhien) này nhanh hơn siêu máy tính cổ điển khoảng ~10³⁰ lần, một con số vượt mọi giới hạn trí tưởng tượng, nhưng đây tuyệt đối không phải là một phép tính có bất kỳ sự liên quan nào đến ứng dụng thực tế nào, ngay cả trên phương diện lý thuyết.

Nếu câu chuyện về chip Willow chỉ dừng lại và kết thúc tại đây, tại giới hạn của việc xử lý lỗi phần cứng và tăng tốc tính toán vô dụng, thì đây sẽ là một câu chuyện khoa học rất hay – và đúng sự thật – mô tả về vị trí thực tại của chúng ta trên con đường hướng tới nền tảng tính toán lượng tử hữu ích.

Sự dối trá chỉ xuất hiện khi ranh giới giữa vật lý thực nghiệm và triết học bị vượt qua một cách cố ý.

## Sự suy diễn viển vông về Đa Vũ Trụ và ranh giới triết học trong cơ học lượng tử

Thật không may, giống như rất nhiều câu chuyện giật gân về tính toán lượng tử từng xuất hiện trên các phương tiện truyền thông trước đây, câu chuyện về bước tiến kỹ thuật này lại đi kèm với một tuyên bố mà cộng đồng khoa học không thể mô tả gì khác ngoài một lời nói dối trắng trợn đầy phẫn nộ.

Phát ngôn này càng trở nên đáng tức giận hơn và khó tha thứ hơn vì Hartmut Neven là một người có nền tảng học thuật vững chắc, ông sở hữu tấm bằng tiến sĩ vật lý – được trao vào năm 1996 tại Đại học Ruhr Bochum danh tiếng, và lẽ ra với bề dày kiến thức đó, ông phải hiểu rõ hơn ai hết giới hạn của [ngôn ngữ khoa học](https://nhavan.vn/bai-viet/ngon-ngu-khoa-hoc) khi ông phát biểu như sau: _Willow thực hiện bài kiểm tra lấy mẫu mạch ngẫu nhiên với hiệu suất đáng kinh ngạc: Nó thực hiện phép tính trong chưa đầy năm phút mà một trong những siêu máy tính nhanh nhất hiện nay sẽ mất 10²⁵ hoặc 10 septillion năm. Nếu bạn muốn viết ra, đó là 10.000.000.000.000.000.000.000.000 năm._

_Con số không tưởng này vượt quá mọi khung thời gian đã biết trong vật lý và vượt xa tuổi của vũ trụ. Điều này làm tăng thêm tính hợp lý của ý tưởng rằng tính toán lượng tử diễn ra trong nhiều vũ trụ song song, phù hợp với ý tưởng rằng chúng ta đang sống trong một đa vũ trụ, một dự đoán được đưa ra lần đầu tiên bởi David Deutsch._

Phản ứng của cộng đồng [vật lý lượng tử](https://nhavan.vn/bai-viet/vat-the-hanh-tinh) đối với phát ngôn này là một sự bác bỏ hoàn toàn và dứt khoát. Không; điều đó không phải vậy, và hoàn toàn không đúng một chút nào. Việc một quá trình vật lý trên một con chip diễn ra nhanh hơn thời gian một chiếc máy tính khác mô phỏng lại nó không chứng minh bất cứ điều gì về cấu trúc không thời gian của vũ trụ.

Sự thật là tính toán lượng tử tuyệt đối không diễn ra trong nhiều vũ trụ song song; nó cũng hoàn toàn không diễn ra trong bất kỳ một vũ trụ song song tưởng tượng nào; và tất nhiên nó cũng không chứng minh hay thậm chí mang lại gợi ý vật lý nào về ý tưởng rằng chúng ta đang sống trong một cấu trúc đa vũ trụ.

Hơn nữa, nếu nhà vật lý tiên phong David Deutsch thực sự đồng ý với và ủng hộ tuyên bố này, thì ông ấy cũng hoàn toàn sai lầm giống hệt như Neven vậy – Và sai một cách hoàn toàn, 100% sai về mặt lập luận logic vật lý. Để hiểu tại sao phát ngôn của Neven lại phi logic đến vậy, chúng ta cần phải bóc tách những sai lầm cơ bản trong cách ông đánh tráo các khái niệm vật lý học thuật với những ý tưởng [khoa học viễn tưởng](https://nhavan.vn/bai-viet/khoa-hoc-vien-tuong).

### Hai phiên bản hoàn toàn khác biệt của khái niệm Vũ trụ song song

Có một sự hiểu lầm vô cùng cơ bản và tai hại ở đây về định nghĩa thế nào là vũ trụ song song, và rõ ràng khái niệm này đã bị nhầm lẫn, xào xáo trong đầu của Neven với một sự hiểu lầm khác về bản chất của cơ học lượng tử. Trong [vật lý học](https://nhavan.vn/bai-viet/hinh-dang-su-song) hiện đại, thực chất có hai khái niệm hoàn toàn tách biệt về vũ trụ song song – hay còn được gọi chung là _đa vũ trụ_ – có liên quan đến các mô hình thực tại vật lý của chúng ta.

Khái niệm thứ nhất, xuất phát từ [vũ trụ học](https://nhavan.vn/bai-viet/van-minh-vu-tru), được gọi là Đa vũ trụ lạm phát.

Theo mô hình của lý [thuyết lạm phát vũ trụ](https://nhavan.vn/bai-viet/khoi-dau-vu-tru) – một lý thuyết thành công trong việc giải thích điều gì đã xảy ra trước và tạo nên các điều kiện ban đầu của Big Bang nóng – thì cấu trúc vũ trụ không chỉ bao gồm vũ trụ quan sát được hữu hạn của chúng ta, cũng không chỉ giới hạn là phần không gian không quan sát được nằm vượt ngoài chân trời vũ trụ của chúng ta, mà nó còn bao hàm một số lượng cực kỳ lớn các _túi không gian_ hoàn toàn khác, nơi sự kiện lạm phát kết thúc cục bộ và khởi tạo ra một Big Bang riêng biệt, tạo nên những vũ trụ bong bóng độc lập hoàn toàn với vũ trụ của chúng ta.

Ý tưởng về một đa vũ trụ lạm phát như vậy cho rằng có tồn tại một số lượng rất lớn các vũ trụ có thuộc tính giống như vũ trụ của chúng ta ở ngoài kia, và bên cạnh đó cũng có những vũ trụ khác sở hữu các thuộc tính vật lý khác biệt cơ bản. Đây là một khái niệm không gian thực sự, nơi các vũ trụ nằm cách biệt nhau bằng những vùng không gian lạm phát vĩnh cửu.

image: https://nhavan.org/anh/van/luong-tu-song-song-06.jpg

Khái niệm thứ hai, xuất phát từ nỗ lực triết học hóa cơ học lượng tử, là Vũ trụ song song từ cách giải thích đa vũ trụ của cơ học lượng tử – hay còn gọi là diễn giải Nhiều Thế Giới. Thay vì tuân theo quan điểm thông thường – diễn giải Copenhagen – của cơ học lượng tử, trong đó thực tại vật lý được cho là tồn tại ở một trạng thái không xác định hoàn toàn – hoặc trạng thái chồng chất của vô số các trạng thái – cho đến khi có một phép đo đạc hoặc tương tác quan trọng xảy ra, làm sụp đổ hàm sóng và tiết lộ chỉ một thực tại duy nhất – chính là thực tại của chúng ta.

Cách giải thích _đa vũ trụ_ lượng tử này lại giả định một cách triết lý rằng mọi kết quả có thể của một phép đo đều thực sự xảy ra ở đâu đó: Mỗi kết quả tương ứng với việc sinh ra một vũ trụ trong một tập hợp vô hạn các vũ trụ song song. Hơn nữa, theo góc nhìn này, với mỗi một phép đo – hoặc tương tác vi mô – mới diễn ra liên tục, dòng thời gian thực tại lại tiếp tục tách ra thêm, không ngừng tạo ra ngày càng nhiều vũ trụ có thể mà chúng ta hoàn toàn không thể quan sát hay tương tác với chúng.

Cách giải thích _đa vũ trụ_ của cơ học lượng tử này cho rằng có tồn tại một số lượng vô hạn các vũ trụ song song tồn tại, chứa đựng tất cả mọi kết quả có thể có của một hệ thống cơ học lượng tử đang vận hành, và hành động việc quan sát của [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) chỉ đơn giản là trải nghiệm việc chọn một con đường trong vô số ngã rẽ đó.

Tuy nhiên, mặc dù cách giải thích này có ý nghĩa [thú vị](https://nhavan.vn/bai-viet/chu-x-bi-an) về mặt triết học, nhưng nó hoàn toàn không có ý nghĩa về mặt vật lý nếu không tồn tại đủ một lượng không gian _vũ trụ_ thực sự ngoài kia để có thể chứa đựng tất cả những khả năng vô hạn này trong thực tế vật chất.

Để cách giải thích _đa vũ trụ_ của cơ học lượng tử này có thể trở thành một phần của thực tại vật lý, bắt buộc cần phải có một nơi chốn không gian – ví dụ, một cấu trúc vũ trụ vật lý thực sự – để làm sân khấu cho những kết quả song song này có nơi tồn tại. Trừ khi giai đoạn [lạm phát vũ trụ](https://nhavan.vn/bai-viet/lam-phat-vu-tru) đã thực sự diễn ra trong một khoảng thời gian vô hạn tạo ra không gian vô hạn, thì các phép toán lượng tử không thể tự mình cho ra các kết quả không gian phù hợp để chứa đựng chúng.

Điểm mấu chốt là, bất kỳ quá trình tính toán lượng tử nào diễn ra trên con chip Willow, tất nhiên, hoàn toàn không áp dụng và không có liên quan đến bất kỳ một khái niệm nào kể trên. Không có bất kỳ [hạt lượng tử](https://nhavan.vn/bai-viet/truong-luong-tu) nào bay ra ngoài không gian để tạo Big Bang mới, và cũng không có bằng chứng nào cho thấy mạch tính toán tạo ra các thực tại phân nhánh.

Nếu chúng ta muốn thể hiện sự thông cảm tối đa cho phát ngôn của Neven, thì có thể cố gắng hiểu lời lý luận của ông ấy theo hướng triết học như sau: _Máy tính lượng tử là những hệ thống lượng tử phức tạp, và vì các cách giải thích lượng tử khác nhau – Copenhagen hay Nhiều Thế Giới – về mặt vật lý đều đưa ra các tiên đoán toán học tương đương với nhau, nên ý tưởng về vũ trụ song song cũng được coi là phù hợp với hệ thống máy tính lượng tử của tôi._ Cách nói này – giống hệt như việc [lạm dụng](https://nhavan.vn/bai-viet/nghia-vu-cha-me) thuật ngữ _quyền lực lượng tử_ – có thể được châm chước là đúng về mặt diễn đạt tương đương, nhưng nó hoàn toàn vô dụng về mặt khoa học thực chứng.

image: https://nhavan.org/anh/van/luong-tu-song-song-04.jpg

Tuy nhiên, sự cảm thông này không thể tồn tại, bởi vì Neven đã không nói như vậy. Neven đã nói một cách vô cùng rõ ràng và hàm ý vật lý rằng _Điều này làm tăng thêm tính hợp lý của ý tưởng rằng tính toán lượng tử diễn ra trong nhiều vũ trụ song song, phù hợp với ý tưởng rằng chúng ta đang sống trong một đa vũ trụ._ Lẽ ra, để giữ tính chính trực khoa học, ông phải khẳng định một cách đúng đắn và khách quan rằng _Kết quả nghiên cứu của chúng tôi hoàn toàn trung lập với các cách giải thích triết học khác nhau của cơ học lượng tử và hoàn toàn không nói lên bất cứ điều gì về việc chúng ta có đang sống trong một mô hình đa vũ trụ hay không,_ thì khi đó phát ngôn của ông mới có thể chấp nhận được.

Việc gắn ghép một phép tính giải quyết nhanh một bài toán trên một thiết bị siêu dẫn với cấu trúc nền tảng của vũ trụ là một sự ngụy biện.

### Sự đánh tráo khái niệm giữa không gian toán học Hilbert và thực tại vật lý

Vậy sự ngụy biện này bắt nguồn từ đâu? Thay vì coi đó là một lời nói dối có chủ đích, rất có thể Neven đã gặp phải một sự nhầm lẫn nghiêm trọng về mặt nền tảng khái niệm. Rất có khả năng Neven đã đánh tráo và nhầm lẫn giữa khái niệm trừu tượng không gian Hilbert của cơ học lượng tử – đây vốn là một không gian toán học vô hạn chiều – cụ thể nó được định nghĩa là một không gian vecto phức – được tạo ra chỉ nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) cung cấp một công cụ nơi các hàm sóng lượng tử có thể _tồn tại_ và được tính toán trên giấy – với khái niệm vật lý thực sự về vũ trụ song song và một cấu trúc đa vũ trụ.

Hàm sóng của 105 qubit trên chip Willow mô tả một trạng thái chồng chập khổng lồ trong không gian Hilbert $2^{105}$ chiều, nhưng [chiều không gian](https://nhavan.vn/bai-viet/ket-cau-thoi-gian) toán học này tuyệt đối không phải là chiều không gian vật lý nơi chúng ta có thể bước vào. Cơ học lượng tử vẫn luôn hoạt động vô cùng tốt, ổn định và chính xác cả về mặt vật lý thực nghiệm và sự nhất quán toán học, mà hoàn toàn không cần phải giới thiệu hay viện đến dù chỉ một giả thuyết về một vũ trụ song song nào, chứ đừng nói đến việc phải cần một số lượng vô hạn các vũ trụ ảo ảnh đó để tồn tại.

Điều duy nhất mà một nhà khoa học cần chỉ là hiểu đúng về cơ học lượng tử, một điều kiện cơ bản mà một tiến sĩ vật lý như Neven lẽ ra phải nắm rõ, và đừng bao giờ tự đánh lừa chính bản thân mình bằng cách xào xáo, nhầm lẫn các khái niệm triết học và toán học hoàn toàn không liên quan đến nhau, điều mà Neven cũng lẽ ra phải biết để tránh những phát ngôn gây tranh cãi.

Sự cường điệu này gây ra những hậu quả [tiêu cực](https://nhavan.vn/bai-viet/cam-xuc-tieu-cuc) cho cộng đồng khoa học. Thật vô cùng bực bội và đáng tiếc khi một bước tiến công nghệ thực sự xuất sắc trong thế giới phần cứng tính toán lượng tử – một bước tiến lớn giúp duy trì được sự vướng víu lượng tử giữa các hạt trong thời gian dài hơn hẳn và đồng thời giảm thiểu một cách đáng kể tỉ lệ lỗi phần cứng của máy tính lượng tử – lại không thể được công bố và trình bày một cách thuần túy, khoa học, ngay cả bởi chính đội ngũ xuất chúng đã tạo ra được đột phá này, mà thay vào đó lại bị nhét thêm vào một lời tuyên bố ngớ ngẩn, giật gân vốn dĩ hoàn toàn không đúng trong bất kỳ trường hợp vật lý nào.

Cần phải khẳng định lại một cách mạnh mẽ rằng, kết quả nghiên cứu mới nhất này hoàn toàn không có bất kỳ một sự liên quan gì đến giả thuyết vũ trụ song song, khái niệm đa vũ trụ, hay tính đúng sai triết học của bất kỳ một cách giải thích nào trong số các cách giải thích cơ học lượng tử vẫn còn đang được tranh luận khả thi hiện nay.

## Kỷ nguyên lượng tử diễn ra ngay trong Vũ trụ của chúng ta

Quan trọng nhất, thành tựu của chip Willow hoàn toàn không yêu cầu các lý thuyết vật lý phải sửa đổi hay thậm chí không gợi ý rằng quá trình thực thi các phép tính lượng tử phức tạp đó lại diễn ra ở bất cứ đâu khác ngoài đây, mà chúng đang diễn ra ngay tại [phòng thí nghiệm](https://nhavan.vn/bai-viet/nguon-goc-su-song), ngay trong cấu trúc của chính Vũ Trụ thực tại của chúng ta.

Một lời tuyên bố [lãng mạn](https://nhavan.vn/bai-viet/lua-chon-lang-man) hóa về việc tính toán ở các vũ trụ khác như vậy cũng ngớ ngẩn và phi logic chẳng khác gì việc khẳng định rằng một electron khi đi qua thí nghiệm khe đôi kinh điển sẽ phân thân và đi qua cả hai khe đôi đó trong vô số các vũ trụ song song khác nhau.

Chắc chắn, với tư cách là một triết gia, bạn hoàn toàn có thể tự do mô tả hiện tượng đó theo cách bay bổng này, nhưng với tư cách là một nhà vật lý, bạn cũng có thể mô tả nó một cách cực kỳ dễ dàng, trực quan và thành công không kém – thậm chí là chính xác hơn về mặt năng lượng – mà không bao giờ cần phải viện đến sự giúp đỡ của bất kỳ một điều gì nằm ngoài khuôn khổ của cơ học lượng tử tiêu chuẩn đã được kiểm chứng.

image: https://nhavan.org/anh/van/luong-tu-song-song-05.jpg

Để trả lời cho những người yêu thích khoa học viễn tưởng: Vũ trụ song song có tồn tại không? Về mặt toán học và lý thuyết, có thể. Có tồn tại một số lượng vô hạn các dạng vũ trụ như vậy không? Trả lời một cách khách quan, cũng có thể. Nhưng [câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi) cốt lõi là: Chúng có thực sự cần thiết để giải thích cho cơ chế hoạt động của tính toán lượng tử, và liệu có bất kỳ một phương pháp vật lý nào mà thông qua đó một cỗ máy tính lượng tử như Willow có thể tiết lộ bằng chứng thực nghiệm về sự tồn tại của chúng không?

Câu trả lời dứt khoát và duy nhất từ cộng đồng khoa học thực chứng là: Hoàn toàn không.

Dù cho nhà quản lý Hartmut Neven có thể tự mình làm rối trí bởi tất cả những ý nghĩa triết học sâu xa của vấn đề, thì công chúng cũng không cần và không nên để ông ấy hay giới truyền thông làm cho bản thân bị bối rối một cách hoàn toàn không cần thiết. Chúng ta hãy trân trọng kết quả nghiên cứu tuyệt vời này một cách đúng mực mà không cần phải đính kèm theo những rắc rối thừa thãi về mặt ý niệm.

Thực tế là, máy tính lượng tử đã và đang được con người cải thiện dần dần từng bước một, và – trên một mặt trận triết học và vũ trụ học hoàn toàn không liên quan đến việc chế tạo chip – khái niệm về vũ trụ song song vẫn sẽ mãi là một giả thuyết khoa học thú vị nhưng hoàn toàn chỉ mang tính lý thuyết và chỉ dừng lại ở mức độ khả năng mà thôi.

Thành tựu thực sự của khoa học lượng tử không nằm ở việc chứng minh những điều huyễn hoặc, mà ở khả năng biến những nghịch lý lượng tử thành [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) tính toán hữu ích ngay trong thực tại duy nhất mà chúng ta đang sống.

image: https://nhavan.org/anh/van/luong-tu-song-song-10.jpg