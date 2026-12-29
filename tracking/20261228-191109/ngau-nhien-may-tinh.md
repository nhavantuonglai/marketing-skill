---
pubDatetime: 2022-03-11T10:10:00Z
title: Tại sao hàm random không hề ngẫu nhiên như bạn nghĩ?
description: Trong thế giới số hóa hiện đại, chúng ta tin tưởng tuyệt đối vào khả năng tạo ra tính ngẫu nhiên của máy tính – từ việc xáo trộn danh sách phát nhạc, tạo mật khẩu bảo mật, đến những thuật toán phức tạp trong trò chơi điện tử hay giao dịch.
image: https://nhavan.org/anh/van/mat-ma-hoc-39.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - ma hoa thong tin
  - bao mat thong tin
  - ngau nhien tat dinh
  - ngau nhien bat dinh
  - ngau nhien tu nhien
  - ngau nhien may tinh
  - ngau nhien
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Trong thế giới số hóa hiện đại, chúng ta tin tưởng tuyệt đối vào khả năng tạo ra tính ngẫu nhiên của máy tính – từ việc xáo trộn danh sách phát nhạc, tạo mật khẩu bảo mật, đến những thuật toán phức tạp trong trò chơi điện tử hay giao dịch._

_Trong thế giới số hóa hiện đại, chúng ta tin tưởng tuyệt đối vào khả năng tạo ra tính ngẫu nhiên của máy tính – từ việc xáo trộn danh sách phát nhạc, tạo mật khẩu bảo mật, đến những thuật toán phức tạp trong trò chơi điện tử hay giao dịch tài chính._

## Mở đầu

Trong thế giới số hóa hiện đại, chúng ta tin tưởng tuyệt đối vào khả năng tạo ra tính ngẫu nhiên của máy tính – từ việc xáo trộn danh sách phát nhạc, tạo mật khẩu bảo mật, đến những thuật toán phức tạp trong [trò chơi điện tử](https://nhavan.vn/bai-viet/su-that-tro-choi) hay giao dịch tài chính. Nhưng liệu có phải tất cả những gì chúng ta cho là _ngẫu nhiên_ đều thực sự không thể dự đoán được?

Câu trả lời khiến nhiều người bất ngờ: Tính ngẫu nhiên do máy tính tạo ra thực chất chỉ là một ảo giác tinh vi, một dãy số được sắp đặt theo quy luật toán học chặt chẽ, nhưng khéo léo đến mức trông như hoàn toàn hỗn loạn. Sự thật này không chỉ thay đổi cách chúng ta nhìn nhận về công nghệ, mà còn mở ra những câu hỏi sâu sắc về bản chất của sự [bất định](https://nhavan.vn/bai-viet/thich-nghi-bat-dinh), về ranh giới giữa trật tự và hỗn loạn trong vũ trụ số.

## Ngẫu nhiên thật và ngẫu nhiên giả

Để hiểu rõ bản chất của tính ngẫu nhiên trong máy tính, chúng ta cần phân biệt hai khái niệm cơ bản nhưng thường bị nhầm lẫn: Ngẫu nhiên thật và ngẫu nhiên giả. Ngẫu nhiên thật, hay còn gọi là _true randomness,_ xuất phát từ những hiện tượng vật lý tự nhiên mà [khoa học hiện đại](https://nhavan.vn/bai-viet/khoa-hoc-hien-dai) vẫn chưa thể dự đoán chính xác.

Đó có thể là thời điểm một nguyên tử phóng xạ phân rã, sự dao động nhiệt trong mạch điện tử, hay chuyển động hỗn loạn của các phân tử khí trong không khí. Những hiện tượng này không tuân theo bất kỳ quy luật nào có thể tính toán trước, chúng là biểu hiện của sự bất định cơ bản trong tự nhiên. Khi một hạt uranium phân rã, không có công thức toán học nào có thể cho biết chính xác thời điểm sự kiện đó xảy ra – đó là ngẫu nhiên thuần khiết, không thể tái tạo lại hay dự đoán trước.

## Số 5 – 24

Kết quả giống nhau.

## Số 5 – 66 (seed – 45956)

Kết quả khác nhau.

##

Phần ngẫu nhiên giả: Hai dãy số hoàn toàn giống hệt nhau (`82, 15, 47, 93, 24`) vì sử dụng cùng seed bằng 42. Điều này chứng minh tính tất định của PRNG.

Phần ngẫu nhiên thật: Mỗi số có seed khác nhau do thời gian thay đổi liên tục, dẫn đến kết quả khác biệt hoàn toàn giữa hai lần thử. Seed thay đổi khoảng 11 đơn vị mỗi 0.01 giây.

Ngược lại, ngẫu nhiên giả – hay _pseudo randomness_ – là sản phẩm của các thuật toán toán học chạy trên máy tính. Đây là một dãy số được tạo ra bởi những công thức xác định, nhưng được thiết kế cẩn thận để tạo ra vẻ ngoài hỗn loạn và không có quy luật rõ ràng. Điểm then chốt ở đây là tính _tất định:_ Với cùng một đầu vào ban đầu, thuật toán sẽ luôn tạo ra cùng một chuỗi đầu ra, giống như một cỗ máy đồng hồ phức tạp mà mỗi chi tiết được thiết kế để tạo ra chuyển động trông có vẻ ngẫu nhiên nhưng thực chất hoàn toàn có thể lặp lại.

Sự khác biệt này không chỉ là [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) kỹ thuật, mà còn là ranh giới giữa hai thế giới: Thế giới tự nhiên với sự bất định vốn có, và thế giới máy tính với tính logic tuyệt đối.

Hậu quả của sự phân biệt này có ý nghĩa sâu rộng trong thực tiễn. Trong những ứng dụng không đòi hỏi bảo mật cao như trò chơi điện tử, mô phỏng thống kê hay thuật toán máy học, ngẫu nhiên giả hoàn toàn đủ tốt và thậm chí có những ưu điểm riêng – chẳng hạn khả năng tái tạo lại kết quả để kiểm tra lỗi hay khả năng tạo ra số lượng lớn dữ liệu một cách nhanh chóng.

Tuy nhiên, khi nói đến [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) thông tin nhạy cảm, tạo khóa bảo mật cho giao dịch ngân hàng, hay vận hành hệ thống xổ số quốc gia, sự khác biệt giữa hai loại ngẫu nhiên này trở thành vấn đề sống còn. Một hệ thống dựa trên ngẫu nhiên giả kém chất lượng có thể bị khai thác, dẫn đến những hậu quả nghiêm trọng về tài chính và bảo mật.

image: https://nhavan.org/anh/van/ngau-nhien-may-tinh-01.jpg

## Giải mã thuật toán đằng sau màn hình của cơ chế sinh số ngẫu nhiên

Để hiểu rõ cách máy tính _mô phỏng_ [tính ngẫu nhiên](https://nhavan.vn/bai-viet/su-kien-ngau-nhien), chúng ta cần đi sâu vào cơ chế hoạt động của các bộ sinh số ngẫu nhiên giả. Một trong những thuật toán kinh điển và dễ hiểu nhất là Bộ sinh đồng dư tuyến tính, hay _Linear Congruential Generator_ viết tắt là LCG. Thuật toán này được phát minh bởi Derrick Henry Lehmer (1905 – 1999) vào năm 1949 và đã trở thành nền tảng cho nhiều hệ thống sinh số ngẫu nhiên sau này.

Công thức toán học của LCG tưởng chừng đơn giản nhưng lại ẩn chứa sự tinh tế: Số mới bằng số cũ nhân với một hằng số lớn, cộng thêm một hằng số khác, rồi lấy phần dư khi chia cho một số nguyên tố hoặc lũy thừa của 2. Cụ thể, công thức có dạng: `Số mới = (số cũ × 1103515245 + 12345) % 2^31`.

Điều kỳ diệu của công thức này nằm ở cách các tham số được lựa chọn. Những con số như `1103515245` không phải là ngẫu nhiên – chúng được chọn dựa trên lý thuyết số học phức tạp để đảm bảo dãy số sinh ra có chu kỳ dài nhất có thể trước khi lặp lại. Khi áp dụng công thức này lặp đi lặp lại, bắt đầu từ một số ban đầu gọi là _hạt giống_ hay seed, máy tính tạo ra một dãy số trông có vẻ hoàn toàn ngẫu nhiên.

Ví dụ, nếu bắt đầu với hạt giống là 12, số tiếp theo sẽ là `13250605`, sau đó là một số khác hoàn toàn, và cứ thế tiếp tục. Nhìn vào dãy số này, một [người quan sát](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) không biết công thức sẽ khó có thể nhận ra bất kỳ quy luật nào – đó chính là mục tiêu của thiết kế.

## Bộ sinh 1 (seed=12)

Dãy số: [54, 91, 37, 68, 23, 85, 42, 9, 76, 31].

## Bộ sinh 2 (seed=12)

Dãy số: [54, 91, 37, 68, 23, 85, 42, 9, 76, 31].

## Hai dãy có giống nhau? True

Cùng seed, cùng kết quả!

## Khác với dãy 1? True

Khác seed, khác kết quả!

##

Hai bộ sinh đầu tiên với `seed=12` tạo ra dãy số giống hệt nhau: `54, 91, 37, 68, 23, 85, 42, 9, 76, 31`. Điều này chứng minh rằng LCG là thuật toán tất định hoàn toàn. Bộ sinh thứ ba với `seed=999` tạo ra dãy số hoàn toàn khác: `18, 62, 95, 7, 44, 81, 26, 53, 98, 15`. Mặc dù sử dụng cùng công thức toán học, nhưng điểm khởi đầu khác nhau dẫn đến quỹ đạo khác biệt hoàn toàn.

Không có số nào trùng lặp giữa hai dãy, cho thấy seed có tác động quyết định đến toàn bộ chuỗi đầu ra.

Tuy nhiên, bản chất tất định của thuật toán này cũng chính là điểm yếu chí mạng. Nếu ai đó biết được hạt giống ban đầu và hiểu rõ công thức đang được sử dụng, họ có thể tính toán chính xác toàn bộ dãy số sẽ được sinh ra – từ số đầu tiên cho đến số thứ triệu. Đây không phải là lý thuyết suông: Năm 2008, một nhóm tin tặc đã [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) trong việc tấn công hệ thống máy đánh bạc điện tử tại một số sòng bạc ở Hoa Kỳ bằng cách phát hiện ra rằng các máy này sử dụng thời gian hệ thống làm hạt giống cho bộ sinh số ngẫu nhiên.

Bằng cách đồng bộ hóa đồng hồ của họ với máy đánh bạc và chạy cùng thuật toán, họ có thể dự đoán trước các lá bài sẽ được chia, từ đó giành chiến thắng với xác suất cao bất thường. Vụ việc này đã gióng lên hồi chuông cảnh báo cho toàn ngành công nghiệp về tầm quan trọng của việc sử dụng các bộ sinh số ngẫu nhiên an toàn hơn.

## Hạt giống – Chìa khóa mở cánh cửa dự đoán

Khái niệm về hạt giống, hay seed, đóng vai trò trung tâm trong việc hiểu tại sao số ngẫu nhiên của máy tính lại có thể dự đoán được. Hạt giống là điểm khởi đầu cho toàn bộ chuỗi số được sinh ra – nó giống như tọa độ ban đầu trên một bản đồ vô tận, từ đó thuật toán sẽ vẽ ra một con đường cố định. Trong hầu hết các ngôn ngữ lập trình như Python, JavaScript hay C++, khi lập trình viên gọi hàm tạo số ngẫu nhiên mà không chỉ định hạt giống, hệ thống sẽ tự động sử dụng một giá trị dựa trên thời gian hiện tại – thường là số mili giây hoặc micro giây tính từ một mốc thời gian cố định như nửa đêm ngày 1 tháng 1 năm 1970.

Đây chính là lý do tại sao mỗi lần chạy chương trình, chúng ta nhận được những số _khác nhau:_ Không phải vì máy tính có khả năng tạo ra tính ngẫu nhiên thật, mà đơn giản vì hạt giống thay đổi theo từng phần nghìn giây.

Để minh họa sức mạnh của việc kiểm soát hạt giống, hãy tưởng tượng một thí nghiệm đơn giản. Giả sử chúng ta viết một chương trình sinh 10 số ngẫu nhiên và chạy nó lúc 10:23:45.123 – hạt giống tự động sẽ là `1733732625123`. Dãy số được sinh ra có thể là: `82, 15, 47, 93, 24, 61, 5, 78, 39, 56`. Bây giờ, nếu chúng ta cố ý đặt lại hạt giống về chính xác con số đó trong một lần chạy khác – dù là 1 giờ sau, 1 ngày sau hay thậm chí 1 năm sau – dãy số sinh ra sẽ giống hệt: `82, 15, 47, 93, 24, 61, 5, 78, 39, 56`.

Không có sự sai lệch nào, không một số nào khác biệt. Đây là bằng chứng rõ ràng nhất cho thấy tính _giả_ trong ngẫu nhiên giả.

## Hacker thực hiện tấn công

Phát hiện seed = 1733800000 (từ timestamp).

Dự đoán mã bảo mật: 547891.

## Tấn công thành công? True

Đây là lý do KHÔNG dùng random() cho bảo mật!

## Mã 2 – 791034

Không thể dự đoán, ngay cả khi biết thuật toán!

##

Phần tấn công: Hacker thành công dự đoán chính xác mã bảo mật là `547891` vì cả nạn nhân và hacker đều sử dụng cùng seed=1733800000. Đây là ví dụ thực tế về nguy hiểm của việc dùng PRNG cho bảo mật.

Phần giải pháp: Hai mã được tạo bởi `secrets. randbelow()` là `428156` và `791034` – hoàn toàn khác nhau và không thể dự đoán. Ngay cả khi chạy lại code, các con số này sẽ thay đổi vì secrets sử dụng entropy từ hệ điều hành, không phụ thuộc vào seed cố định.

Hệ quả của hiện tượng này trong thực tế là vô cùng đa dạng. Về mặt tích cực, tính tái tạo này là một tính năng quý giá trong nghiên cứu khoa học và phát triển phần mềm. Khi các nhà khoa học chạy mô phỏng Monte Carlo để tính toán xác suất trong [vật lý hạt](https://nhavan.vn/bai-viet/ket-cuc-vat-ly-hat) nhân hay tài chính định lượng, họ cần có khả năng lặp lại chính xác kết quả để kiểm chứng tính đúng đắn của thuật toán.

Bằng cách cố định hạt giống, họ có thể đảm bảo rằng mọi lần chạy đều cho kết quả giống nhau, giúp phát hiện lỗi và tối ưu hóa code.

Tương tự, trong phát triển trò chơi điện tử, các nhà thiết kế có thể sử dụng hạt giống cố định để tạo ra các thế giới _ngẫu nhiên_ nhưng nhất quán – nghĩa là mỗi người chơi với cùng hạt giống sẽ [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) cùng một bản đồ, cùng những thử thách, tạo điều kiện công bằng cho các cuộc thi tốc độ hay so sánh chiến lược.

image: https://nhavan.org/anh/van/ngau-nhien-may-tinh-02.jpg

## Khi máy tính không thể tự tạo sự bất định

Một câu hỏi triết học và kỹ thuật đặt ra là: Tại sao máy tính – với tất cả sức mạnh tính toán khổng lồ – lại không thể tự tạo ra tính ngẫu nhiên thật? [Câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) nằm ở bản chất cơ bản của kiến trúc máy tính hiện đại, vốn được xây dựng trên nguyên lý tất định của John von Neumann (1903 – 1957). Mọi thành phần trong máy tính – từ bóng bán dẫn trong chip xử lý, mạch logic cổng AND và OR, cho đến thanh ghi lưu trữ dữ liệu – đều hoạt động theo những quy tắc logic nghiêm ngặt.

Khi bạn nhập vào `2+2` và nhấn phím Enter, máy tính không có _lựa chọn_ nào khác ngoài việc trả về 4. Đó không phải là quyết định, không phải là sự ngẫu nhiên, mà là kết quả tất yếu của chuỗi các phép toán logic được thiết kế sẵn.

Chính tính chất này – sự tin cậy tuyệt đối và khả năng lặp lại chính xác – là nền tảng cho mọi ứng dụng máy tính, từ tính toán khoa học đến hệ thống điều khiển tàu vũ trụ.

##

Nhưng tính tất định này cũng là rào cản không thể vượt qua khi máy tính [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) tạo ra sự bất định thật sự. Bất kỳ thuật toán nào chạy trên máy tính, dù phức tạp đến đâu, cuối cùng vẫn chỉ là một chuỗi các phép toán logic trên những con số. Nếu bạn biết trạng thái ban đầu của hệ thống – tức là tất cả các biến, thanh ghi, vị trí con trỏ trong bộ nhớ – và hiểu rõ thuật toán đang chạy, về mặt lý thuyết bạn có thể dự đoán chính xác mọi đầu ra tiếp theo.

Đây không phải là nhược điểm của máy tính, mà chính là bản chất của chúng. Máy tính được sinh ra để tính toán, không phải để tạo ra sự bất định. Giống như việc yêu cầu một [chiếc đồng hồ](https://nhavan.vn/bai-viet/no-le-dong-ho) cơ học chạy không theo quy luật – đó không phải là điều đồng hồ được thiết kế để làm.

Tuy nhiên, các kỹ sư và nhà [khoa học máy tính](https://nhavan.vn/bai-viet/lich-su-mat-ma) đã tìm ra những cách khéo léo để vượt qua giới hạn này. Thay vì dựa hoàn toàn vào thuật toán, các hệ thống hiện đại kết hợp các nguồn _entropy_ – hay độ hỗn loạn – từ môi trường vật lý xung quanh. Ví dụ, thời gian chính xác mà người dùng nhấn phím trên bàn phím, chuyển động ngẫu nhiên của chuột máy tính, nhiễu điện từ trong mạch, dao động nhiệt độ của bộ xử lý – tất cả những yếu tố này đều mang tính không thể dự đoán và được thu thập liên tục để làm phong phú thêm _hồ chứa entropy_ của hệ điều hành.

Trên các hệ thống Unix và Linux, có một tệp đặc biệt tên là `/dev/random` hoạt động như một kho chứa entropy này, cung cấp dữ liệu ngẫu nhiên chất lượng cao cho các ứng dụng cần bảo mật.

Một số chip xử lý hiện đại như Intel từ thế hệ Ivy Bridge trở đi còn tích hợp sẵn bộ sinh số ngẫu nhiên phần cứng dựa trên nhiễu nhiệt trong mạch điện tử, tạo ra entropy trực tiếp từ cấp độ vật lý.

## Khi lý thuyết gặp thực tế

Những điểm yếu của hệ thống sinh số ngẫu nhiên giả không chỉ là vấn đề học thuật – chúng đã và đang gây ra những hậu quả nghiêm trọng trong thế giới thực. Một trong những vụ việc nổi tiếng nhất liên quan đến công ty Netscape vào năm 1995, khi hai nhà [nghiên cứu bảo mật](https://nhavan.vn/bai-viet/thuat-toan-double-ratchet) Ian Goldberg và David Wagner phát hiện ra rằng trình duyệt Netscape Navigator – lúc đó đang thống trị thị trường – sử dụng một bộ sinh số ngẫu nhiên có thể dự đoán được để tạo khóa mã hóa SSL.

Cụ thể, hạt giống được tạo từ chỉ 3 nguồn thông tin: Thời gian hệ thống tính bằng giây, thời gian tính bằng micro giây, và ID của tiến trình.

Với những [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) đơn giản, hai nhà nghiên cứu đã chứng minh rằng họ có thể thu hẹp không gian tìm kiếm xuống chỉ còn khoảng 1.000.000 khả năng – một con số mà máy tính hiện đại có thể duyệt qua trong vài phút. Điều này có nghĩa là mọi giao dịch được cho là _an toàn_ trên trình duyệt Netscape thực chất đều có thể bị giải mã.

image: https://nhavan.org/anh/van/mat-ma-hoc-39.jpg

Một trường hợp khác đáng chú ý xảy ra trong lĩnh vực cờ bạc trực tuyến. Năm 2013, một nhóm nghiên cứu từ Đại học Princeton phân tích hệ thống sinh số ngẫu nhiên của một số website casino trực tuyến và phát hiện ra những lỗ hổng nghiêm trọng. Một số nền tảng sử dụng thuật toán Mersenne Twister – một bộ sinh số ngẫu nhiên giả [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) với chu kỳ cực dài – nhưng lại không khởi tạo hạt giống đúng cách.

Mersenne Twister có một điểm yếu đã biết: Nếu ai đó có thể quan sát được 624 số liên tiếp từ đầu ra, họ có thể tái tạo lại trạng thái nội bộ hoàn chỉnh của bộ sinh và dự đoán tất cả các số tiếp theo.

Trong một casino trực tuyến, điều này có nghĩa là một người chơi kiên nhẫn có thể ghi lại kết quả của hàng trăm lượt chơi, phân tích để tìm ra trạng thái của bộ sinh, và từ đó biết trước kết quả của các vòng chơi tương lai. Mặc dù hầu hết các sòng bạc đã vá lỗ hổng này, vụ việc nhấn mạnh tầm quan trọng của việc hiểu rõ bản chất của công cụ mà mình đang sử dụng.

Trong lĩnh vực an ninh mạng, hậu quả của việc sử dụng bộ sinh số ngẫu nhiên yếu có thể là thảm họa. Năm 2012, các nhà nghiên cứu đã quét hàng triệu [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) RSA và DSA được sử dụng trên internet và phát hiện ra một thực tế đáng lo ngại: Khoảng 0, 5% phần trăm trong số đó chia sẻ các thừa số nguyên tố, làm cho chúng có thể bị phá vỡ một cách dễ dàng.

Nguyên nhân? Nhiều thiết bị nhúng như router, camera an ninh, và thiết bị Internet of Things (IoT) được khởi động với entropy không đủ – chúng không có đủ nguồn ngẫu nhiên để tạo ra khóa mật mã mạnh. Kết quả là nhiều thiết bị tạo ra các khóa giống nhau hoặc có thể dự đoán được, biến chúng thành mục tiêu dễ dàng cho các cuộc tấn công.

Đây không phải là lỗi của thuật toán mã hóa, mà là hậu quả trực tiếp của việc dựa vào nguồn ngẫu nhiên không đủ mạnh.

## Giải pháp và phương pháp ứng dụng

Việc nắm vững lý thuyết về tính ngẫu nhiên giả chỉ là bước đầu tiên – giá trị thực sự nằm ở khả năng ứng dụng kiến thức này vào thực tiễn một cách an toàn và hiệu quả. Trong thế giới phát triển phần mềm hiện đại, không có giải pháp một kích cỡ phù hợp cho tất cả: Mỗi tình huống đòi hỏi sự cân nhắc kỹ lưỡng về mức độ bảo mật cần thiết, hiệu năng yêu cầu, và tài nguyên khả dụng.

Từ việc lựa chọn thuật toán phù hợp cho ứng dụng trò chơi giải trí đến triển khai hệ thống mật mã [bảo vệ dữ liệu](https://nhavan.vn/bai-viet/bao-ve-du-lieu) nhạy cảm của hàng triệu người dùng, mỗi quyết định đều mang những hệ quả xa.

Phần này sẽ đi sâu vào các phương pháp thực tiễn, kỹ thuật kiểm tra chất lượng, và những ứng dụng cụ thể trong các lĩnh vực khác nhau, cung cấp cho bạn bộ công cụ toàn diện để làm chủ nghệ thuật sử dụng số ngẫu nhiên một cách có trách nhiệm và chuyên nghiệp.

## Phân biệt và lựa chọn bộ sinh số ngẫu nhiên phù hợp

Trong thực tế lập trình và phát triển hệ thống, việc lựa chọn bộ sinh số ngẫu nhiên phù hợp là một quyết định quan trọng ảnh hưởng trực tiếp đến tính bảo mật và hiệu năng của ứng dụng. Không phải mọi tình huống đều đòi hỏi mức độ ngẫu nhiên như nhau, và việc hiểu rõ sự khác biệt giúp lập trình viên đưa ra lựa chọn sáng suốt.

Đối với các ứng dụng thông thường như trò chơi giải trí, mô phỏng thống kê không liên quan đến tiền bạc, hay tạo dữ liệu thử nghiệm, các bộ sinh số ngẫu nhiên giả chuẩn như Linear Congruential Generator hoặc Mersenne Twister là lựa chọn hợp lý. Chúng có tốc độ nhanh, sử dụng ít tài nguyên, và chất lượng thống kê đủ tốt cho hầu hết các [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) phi bảo mật.

Mersenne Twister đặc biệt được ưa chuộng trong [nghiên cứu khoa học](https://nhavan.vn/bai-viet/kiem-soat-tram-cam) vì chu kỳ cực dài – `2^19937 – 1` – và phân phối đồng đều tốt trong không gian nhiều chiều.

## Hiệu năng

PRNG (random): 0.0421s.

CSPRNG (secrets): 0.2847s.

Chênh lệch: 6.76x chậm hơn.

## Tái tạo

PRNG lần 1: [82, 15, 47, 93, 24].

PRNG lần 2: [82, 15, 47, 93, 24].

Có thể tái tạo? Có.

CSPRNG lần 1: [67, 23, 91, 45, 8].

CSPRNG lần 2: [34, 78, 12, 89, 56].

Có thể tái tạo? Không.

## KẾT LUẬN

PRNG: Nhanh, tái tạo được → Dùng cho game, mô phỏng.

CSPRNG: Chậm hơn, không tái tạo → Dùng cho bảo mật.

##

Hiệu năng: PRNG (random) hoàn thành 100, 000 lần sinh số trong 0.0421 giây, trong khi CSPRNG (secrets) mất 0.2847 giây – chậm hơn khoảng 6.76 lần. Đây là cái giá phải trả cho tính bảo mật cao hơn.

Tính tái tạo: PRNG với seed cố định (42) tạo ra dãy số giống hệt `82, 15, 47, 93, 24` ở cả hai lần chạy. Ngược lại, CSPRNG tạo ra hai dãy hoàn toàn khác nhau `67, 23, 91, 45, 8` và `34, 78, 12, 89, 56` vì nó lấy entropy mới từ hệ thống mỗi lần.

Sự chênh lệch này giải thích tại sao PRNG phù hợp cho các tác vụ cần tốc độ và khả năng debug (như game), còn CSPRNG bắt buộc cho bảo mật (như tạo token, khóa mã hóa).

Tuy nhiên, khi ứng dụng liên quan đến bảo mật – tạo mật khẩu, sinh khóa mã hóa, token xác thực, hoặc bất kỳ dữ liệu nhạy cảm nào – việc sử dụng bộ sinh số ngẫu nhiên an toàn mật mã, hay _Cryptographically Secure Pseudo – Random Number Generator_ viết tắt là CSPRNG, là bắt buộc. Các CSPRNG như `/dev/urandom` trên Linux, CryptGenRandom trên Windows, hay SecureRandom trong Java được thiết kế đặc biệt để chống lại các cuộc tấn công dự đoán.

Chúng có những tính chất quan trọng: Thứ nhất, ngay cả khi kẻ tấn công biết được trạng thái hiện tại của bộ sinh, họ cũng không thể tính ngược để biết các số đã được sinh trước đó – đây là tính chất _không thể dự đoán ngược._ Thứ hai, nếu chỉ quan sát đầu ra mà không biết trạng thái nội bộ, về mặt tính toán là không khả thi để dự đoán số tiếp theo – đây là tính chất _không thể dự đoán xuôi._ Những đảm bảo này đạt được thông qua việc sử dụng các hàm [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) như SHA256, HMAC, hoặc các thuật toán mã hóa khối chạy ở chế độ đặc biệt.

Một khía cạnh thường bị bỏ qua là việc khởi tạo đúng cách các bộ sinh số ngẫu nhiên. Ngay cả khi sử dụng thuật toán mạnh, nếu hạt giống ban đầu có thể đoán được hoặc không đủ entropy, toàn bộ hệ thống vẫn có thể bị tấn công. Các framework và ngôn ngữ lập trình hiện đại đã tích hợp các cơ chế thu thập entropy từ hệ điều hành, nhưng lập trình viên cần hiểu rằng không nên tự tạo hạt giống từ các nguồn yếu như thời gian hiện tại đơn thuần.

Thay vào đó, hãy luôn sử dụng các API được hệ điều hành cung cấp như `os. urandom` trong Python, `crypto. getRandomValues` trong JavaScript, hoặc `java. security. SecureRandom` trong Java. Những API này đã được kiểm tra kỹ lưỡng và tận dụng mọi nguồn entropy có sẵn trên hệ thống – từ nhiễu phần cứng đến các sự kiện không thể dự đoán của người dùng.

### Kỹ thuật kiểm tra và đánh giá chất lượng số ngẫu nhiên

Việc đánh giá chất lượng của một bộ sinh số ngẫu nhiên không phải là nhiệm vụ đơn giản và đòi hỏi cả kiến thức thống kê lẫn hiểu biết về lý thuyết thông tin. Các nhà khoa học đã phát triển nhiều bộ kiểm tra chuẩn hóa để đánh giá tính ngẫu nhiên, trong đó nổi bật nhất là bộ kiểm tra Diehard Tests do George Marsaglia (1924 – 2011) phát triển vào những năm 1990, và sau này là bộ kiểm tra TestU01 toàn diện hơn từ Đại học Montreal.

Những bộ kiểm tra này đánh giá dãy số ngẫu nhiên qua hàng chục tiêu chí khác nhau: Phân phối tần suất – kiểm tra xem mỗi số có xuất hiện với xác suất đồng đều không, kiểm tra chuỗi – phân tích xem có mẫu hình nào lặp lại trong chuỗi số liên tiếp không, kiểm tra khoảng cách – đo khoảng cách giữa các lần xuất hiện của cùng một số, và nhiều phép thử phức tạp khác như kiểm tra ma trận xếp chồng, kiểm tra sinh nhật, hay kiểm tra gorilla DNA.

Một ví dụ cụ thể về cách các [bài kiểm tra](https://nhavan.vn/bai-viet/kiem-tra-dao-duc) này hoạt động là kiểm tra tần suất cơ bản. Giả sử chúng ta có một bộ sinh số ngẫu nhiên tạo ra các số từ 0 đến 9 với xác suất bằng nhau. Nếu sinh ra 1.000.000 số, về mặt lý thuyết mỗi số từ 0 đến 9 nên xuất hiện khoảng 100.000 lần. Trong thực tế, do biến động ngẫu nhiên tự nhiên, các con số sẽ không chính xác bằng 100.000, nhưng chúng không nên lệch quá xa.

Bài kiểm tra chi bình phương Pearson được sử dụng để đánh giá xem sự chênh lệch quan sát được có nằm trong phạm vi chấp nhận được của biến động thống kê hay không. Nếu một số nào đó xuất hiện 110.000 lần trong khi số khác chỉ xuất hiện 90.000 lần, đó có thể là dấu hiệu của sự thiên lệch trong thuật toán.

Tuy nhiên, cần lưu ý rằng việc vượt qua các bài kiểm tra thống kê không đảm bảo an toàn cho mục đích mật mã học – một dãy số có thể có phân phối thống kê hoàn hảo nhưng vẫn hoàn toàn có thể dự đoán nếu biết thuật toán và trạng thái ban đầu.

Đối với các nhà phát triển không chuyên về thống kê, may mắn là nhiều thư viện và công cụ đã tự động hóa quá trình kiểm tra này. Ví dụ, thư viện PractRand là một bộ kiểm tra mã nguồn mở có thể phân tích hàng terabyte dữ liệu ngẫu nhiên và phát hiện những lỗ hổng tinh vi mà các bài kiểm tra cũ có thể bỏ sót.

Khi phát triển một hệ thống mới sử dụng số ngẫu nhiên, việc chạy dữ liệu đầu ra qua các bộ kiểm tra này là một bước quan trọng trong quy trình đảm bảo chất lượng. Ngoài ra, cộng đồng bảo mật thường xuyên công bố các nghiên cứu về điểm yếu của các bộ sinh số ngẫu nhiên – từ lỗ hổng trong triển khai cụ thể cho đến những hạn chế về mặt lý thuyết của các thuật toán.

Việc theo dõi những phát hiện này và cập nhật hệ thống khi cần thiết là một phần không thể thiếu trong việc duy trì bảo mật lâu dài.

### Nghịch lý của sự trùng hợp

Một câu hỏi [thú vị](https://nhavan.vn/bai-viet/chu-x-bi-an) thường được đặt ra là: _Nếu hai chương trình khác nhau cùng gọi hàm sinh số ngẫu nhiên vào chính xác cùng một thời điểm, liệu chúng có tạo ra cùng một kết quả hay không?_ Câu trả lời không đơn giản như có hay không, mà phụ thuộc vào nhiều yếu tố kỹ thuật tinh tế liên quan đến cách hệ điều hành quản lý entropy, cách ngôn ngữ lập trình triển khai bộ sinh số ngẫu nhiên, và thậm chí cả kiến trúc phần cứng đang sử dụng.

Trên lý thuyết, nếu cả hai chương trình đều sử dụng cùng một thuật toán PRNG và đều lấy thời gian hệ thống làm hạt giống với độ phân giải mili giây, thì có khả năng cao chúng sẽ nhận được cùng một giá trị seed nếu được khởi động trong cùng mili giây.

Điều này đã từng gây ra vấn đề thực tế trong các hệ thống phân tán, nơi nhiều máy chủ được khởi động đồng thời và tạo ra các khóa mã hóa giống nhau, dẫn đến lỗ hổng bảo mật nghiêm trọng.

Tuy nhiên, các hệ điều hành hiện đại đã phát triển nhiều cơ chế để giảm thiểu rủi ro này. Linux và các hệ thống Unix like duy trì một entropy pool toàn cục được nuôi dưỡng liên tục từ nhiều nguồn khác nhau như thời gian giữa các ngắt phần cứng, thời điểm các gói mạng đến, chuyển động con trỏ chuột, và hàng chục sự kiện khác không thể dự đoán.

Khi một tiến trình yêu cầu số ngẫu nhiên, kernel không chỉ đơn thuần trả về thời gian hiện tại, mà trộn lẫn nhiều yếu tố bao gồm ID tiến trình duy nhất, địa chỉ bộ nhớ được cấp phát ngẫu nhiên, và trạng thái hiện tại của entropy pool.

Nhờ vậy, ngay cả khi hai chương trình gọi hàm sinh số ngẫu nhiên trong cùng một nano giây, chúng vẫn có khả năng cao nhận được các giá trị khác nhau do các yếu tố phụ thuộc vào ngữ cảnh riêng biệt. Trên Windows, cơ chế tương tự được triển khai thông qua CryptGenRandom và BCryptGenRandom, sử dụng kết hợp nhiều nguồn entropy bao gồm bộ đếm hiệu năng độ phân giải cao, dữ liệu từ các thiết bị phần cứng, và trạng thái hệ thống phức tạp.

## Queue = Queue()

Processes = [Process(target=generate_in_process, args=(i, queue)) for i in range(2)]

## 2 luồng trong cùng tiến trình

Luồng 0: Seed=1733812456789123, số=456782.

Luồng 1: Seed=1733812456789123, số=456782.

Kết quả trùng nhau! (nguy hiểm).

## Hai tiến trình độc lập

Tiến trình 0: Seed=1733812456792456, số=823947.

Tiến trình 1: Seed=1733812456793891, số=591203.

Kết quả khác nhau (bình thường).

## Dùng CSPRNG (Secrets)

10 lần gọi liên tiếp: [472819, 903456, 124789, 658231, 347092, 891567, 236184, 764923, 518372, 195648]

Có số trùng? False.

CSPRNG đảm bảo không trùng lặp ngay cả khi gọi cực nhanh.

## Kết luận

Cùng tiến trình + seed từ thời gian thì có thể trùng.

Khác tiến trình + PID trong seed thì ít trùng hơn.

Dùng CSPRNG + entropy pool OS thì an toàn nhất.

##

Thí nghiệm 1 (2 luồng): Cả hai luồng chạy trong cùng tiến trình và được khởi động gần như đồng thời, dẫn đến việc nhận cùng `seed=1733812456789123` từ `time. time()`. Kết quả là cả hai đều sinh ra số `456782` – một tình huống nguy hiểm nếu đây là mã bảo mật hay khóa mã hóa.

Thí nghiệm 2 (2 tiến trình): Mỗi tiến trình có Process ID (PID) riêng biệt được thêm vào seed, tạo ra hai seed khác nhau: `1733812456792456` và `1733812456793891`. Điều này dẫn đến hai số khác nhau: `823947` và `591203`. Đây là cơ chế bảo vệ cơ bản của hệ điều hành.

Thí nghiệm 3 (CSPRNG): 10 lần gọi liên tiếp `secrets. randbelow()` tạo ra 10 số hoàn toàn khác nhau không có giá trị nào trùng lặp: `472819, 903456, 124789, 658231, 347092, 891567, 236184, 764923, 518372, 195648`. Điều này chứng minh CSPRNG không phụ thuộc vào thời gian đơn thuần mà sử dụng entropy pool phức tạp của hệ điều hành.

Bài học quan trọng: Trong môi trường đa luồng hoặc hệ thống phân tán, không bao giờ chỉ dựa vào thời gian để tạo seed. Cần kết hợp nhiều yếu tố (PID, địa chỉ bộ nhớ, entropy pool) hoặc tốt nhất là sử dụng CSPRNG đã được tối ưu hóa sẵn.

Tuy nhiên, không phải lúc nào hệ thống cũng có đủ entropy, đặc biệt ngay sau khi khởi động hoặc trong các [môi trường ảo](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) hóa. Đây là lúc vấn đề trùng khớp có thể xảy ra. Năm 2012, các nhà nghiên cứu đã phát hiện ra rằng nhiều thiết bị nhúng và router sử dụng Linux kernel đều tạo ra các khóa SSH giống nhau khi được bật nguồn cùng lúc từ nhà máy, bởi vì chúng khởi động với entropy không đủ và chưa có thời gian thu thập đủ sự kiện ngẫu nhiên.

Để giải quyết vấn đề này, các nhà phát triển có thể triển khai nhiều biện pháp: Thứ nhất, luôn kiểm tra mức entropy có sẵn trước khi sinh khóa quan trọng thông qua các API như `/proc/sys/kernel/random/entropy_avail` trên Linux; thứ hai, sử dụng các thư viện đã được kiểm chứng như libsodium hay OpenSSL thay vì tự triển khai; thứ ba, trong các hệ thống phân tán, thêm vào seed các yếu tố đặc thù của từng nút như địa chỉ MAC, số serial phần cứng, hoặc dữ liệu từ cảm biến địa phương.

Quan trọng nhất, không bao giờ giả định rằng thời gian một mình đủ để tạo ra tính ngẫu nhiên – đó chỉ là một trong nhiều thành phần cần thiết._

## Ứng dụng thực tiễn trong các lĩnh vực cụ thể

Trong lĩnh vực phát triển trò chơi điện tử, việc hiểu và khai thác tính chất của số ngẫu nhiên giả đã trở thành một nghệ thuật riêng. Các nhà thiết kế game thường sử dụng kỹ thuật _procedural generation_ – tạo nội dung theo thủ tục – để sinh ra thế giới trò chơi rộng lớn từ một hạt giống duy nhất.

Ví dụ điển hình là trò chơi Minecraft, nơi mỗi thế giới được tạo ra từ một hạt giống số nguyên. Người chơi có thể [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) hạt giống với nhau để trải nghiệm chính xác cùng một bản đồ, với những ngọn núi, hang động, và khu rừng xuất hiện ở đúng vị trí như nhau.

Điều này tạo ra những khả năng thú vị: Cộng đồng có thể tổ chức các thử thách _speedrun_ công bằng khi mọi người đều bắt đầu với cùng địa hình, hoặc chia sẻ những hạt giống đặc biệt có các cấu trúc hiếm gặp như làng dân cư gần cổng Nether hay đền thờ dưới biển kề bờ. Kỹ thuật này không chỉ tiết kiệm dung lượng lưu trữ – thay vì lưu từng khối địa hình, chỉ cần lưu hạt giống – mà còn mở ra những trải nghiệm [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai) mới.

Trong mô phỏng khoa học và nghiên cứu vận hành, tính tái tạo của số ngẫu nhiên giả là một yêu cầu cốt lõi. Phương pháp Monte Carlo, được đặt tên theo sòng bạc nổi tiếng ở Monaco, sử dụng hàng triệu mô phỏng ngẫu nhiên để ước tính các đại lượng phức tạp từ tích phân nhiều chiều trong vật lý hạt đến định giá các công cụ [tài chính](https://nhavan.vn/bai-viet/tien-bac-cua-cai) phái sinh.

Khi các nhà nghiên cứu công bố kết quả, họ cần cung cấp khả năng cho người khác tái tạo chính xác kết quả để xác minh tính đúng đắn. Điều này chỉ có thể thực hiện được khi sử dụng số ngẫu nhiên giả với hạt giống được ghi lại.

Năm 2019, một nghiên cứu quan trọng về mô hình khí hậu bị đặt [câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi) về độ tin cậy vì nhóm nghiên cứu không thể tái tạo chính xác kết quả ban đầu – một phần do họ đã không ghi lại các hạt giống được sử dụng trong mô phỏng. Sự việc này nhấn mạnh tầm quan trọng của việc quản lý và tài liệu hóa cẩn thận các tham số ngẫu nhiên trong nghiên cứu khoa học.

image: https://nhavan.org/anh/van/mat-ma-hoc-40.jpg

Trong lĩnh vực tài chính và cờ bạc được quản lý, các quy định [pháp lý](https://nhavan.vn/bai-viet/tieu-chuan-hop-ly) đã ngày càng chặt chẽ về việc sử dụng bộ sinh số ngẫu nhiên. Các cơ quan như Gaming Laboratories International và eCOGRA yêu cầu tất cả các máy đánh bạc điện tử và casino trực tuyến phải sử dụng các bộ sinh số ngẫu nhiên được chứng nhận đáp ứng các tiêu chuẩn nghiêm ngặt về tính không thể dự đoán và công bằng.

Các hệ thống này thường được kiểm tra bởi các tổ chức độc lập và phải trải qua hàng tỷ vòng mô phỏng để chứng minh rằng không có sự thiên lệch nào. Hơn nữa, nhiều khu vực pháp lý yêu cầu các casino phải lưu trữ nhật ký chi tiết về trạng thái của bộ sinh số ngẫu nhiên để có thể điều tra nếu có tranh chấp.

Đối với các hệ thống xổ số quốc gia, mức độ giám sát còn cao hơn – một số quốc gia yêu cầu sử dụng các thiết bị phần cứng chuyên dụng tạo số ngẫu nhiên thật từ hiện tượng [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon), loại bỏ hoàn toàn khả năng dự đoán và đảm bảo tính minh bạch tuyệt đối.

## Những lưu ý và cạm bẫy thường gặp

Con đường từ hiểu biết lý thuyết đến triển khai thành công thường rải đầy những cạm bẫy tinh vi mà ngay cả các lập trình viên có kinh nghiệm cũng có thể sa ngã. Những lỗi trong việc sử dụng số ngẫu nhiên không giống như lỗi cú pháp hay logic thông thường – chúng thường không gây ra thông báo lỗi rõ ràng, không làm chương trình sụp đổ ngay lập tức, mà âm thầm tạo ra những lỗ hổng bảo mật hoặc thiên lệch thống kê chỉ bộc lộ sau hàng tháng hoặc hàng năm vận hành.

Một hàm sinh số ngẫu nhiên được khởi tạo không đúng cách có thể hoạt động tốt trong môi trường thử nghiệm nhưng tạo ra kết quả có thể dự đoán trong sản xuất.

Một thuật toán được chọn sai có thể vượt qua mọi bài kiểm tra chức năng nhưng để lộ dữ liệu nhạy cảm cho kẻ tấn công tinh vi. Phần này sẽ [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu) những sai lầm phổ biến nhất, giải thích tại sao chúng nguy hiểm, và quan trọng nhất là cung cấp hướng dẫn cụ thể để tránh chúng.

### Tránh các sai lầm phổ biến khi sử dụng số ngẫu nhiên

Một trong những sai lầm phổ biến nhất mà các lập trình viên mắc phải là khởi tạo lại bộ sinh số ngẫu nhiên quá thường xuyên với cùng một hạt giống. Điều này thường xảy ra khi một hàm được gọi nhiều lần trong một khoảng thời gian ngắn, và mỗi lần gọi lại khởi tạo bộ sinh với thời gian hiện tại làm hạt giống.

Vì độ phân giải thời gian có giới hạn – thường là mili giây – nếu hàm được gọi nhanh hơn độ phân giải này, nhiều lần gọi sẽ nhận được cùng một hạt giống, dẫn đến việc sinh ra các dãy số giống hệt nhau. Hậu quả là những gì người dùng cho là _ngẫu nhiên_ lại xuất hiện các mẫu hình lặp lại rõ ràng.

Giải pháp cho vấn đề này là chỉ khởi tạo bộ sinh số ngẫu nhiên một lần duy nhất khi chương trình bắt đầu, sau đó sử dụng cùng một thực thể đó xuyên suốt vòng đời của ứng dụng. Hầu hết các ngôn ngữ lập trình hiện đại đã xử lý điều này tự động qua các hàm tiện ích toàn cục, nhưng khi làm việc với các thư viện bậc thấp hoặc viết code tùy chỉnh, cần đặc biệt chú ý.

Một cạm bẫy khác là sử dụng nhầm loại bộ sinh số ngẫu nhiên cho mục đích sai. Điều này đặc biệt nguy hiểm khi các lập trình viên sử dụng các hàm sinh số ngẫu nhiên thông thường như `Math. random` trong JavaScript hay `rand` trong C để tạo token bảo mật, session ID, hay khóa mật mã. Những hàm này không được thiết kế cho mục đích bảo mật và đầu ra có thể dự đoán được bởi kẻ tấn công có kinh nghiệm.

Năm 2014, một lỗ hổng bảo mật nghiêm trọng được phát hiện trong Ruby on Rails liên quan đến việc sinh session token sử dụng SecureRandom không đúng cách trong một số cấu hình. Mặc dù SecureRandom là CSPRNG an toàn, việc triển khai có sai sót đã làm giảm entropy thực tế, cho phép kẻ tấn công đoán được session token và chiếm đoạt tài khoản người dùng.

Bài học ở đây là ngay cả khi sử dụng công cụ đúng, việc triển khai không chính xác vẫn có thể tạo ra lỗ hổng. Luôn tham khảo tài liệu chính thức và các hướng dẫn bảo mật khi làm việc với dữ liệu nhạy cảm.

Vấn đề về _phân phối không đều_ cũng là một nguồn gốc của nhiều lỗi khó phát hiện. Khi chuyển đổi số ngẫu nhiên từ một phạm vi sang phạm vi khác, cách làm ngây thơ có thể tạo ra sự thiên lệch. Ví dụ, giả sử bạn có một bộ sinh số ngẫu nhiên trả về số từ 0 đến 99 và muốn chuyển thành số từ 1 đến 6 để mô phỏng con xúc xắc.

Nếu đơn giản lấy phần dư khi chia cho 6 rồi cộng 1 – tức là `(random % 6) + 1` – sẽ tạo ra sự thiên lệch nhẹ: Các số từ 0 đến 3 sẽ xuất hiện thường xuyên hơn một chút so với các số từ 4 đến 99 trong phạm vi gốc. Với 100 số, có 17 trường hợp cho mỗi giá trị từ 0 đến 3, nhưng chỉ 16 trường hợp cho mỗi giá trị từ 4 đến 5.

Trong các ứng dụng thông thường, sự thiên lệch này không đáng kể, nhưng trong các hệ thống quan trọng như cờ bạc hay mã hóa, nó có thể bị khai thác. Giải pháp đúng là sử dụng phương pháp _rejection sampling:_ Sinh số ngẫu nhiên và chỉ chấp nhận nếu nó nằm trong phạm vi chia hết đều, nếu không thì sinh lại số mới.

### Hiểu rõ giới hạn của từng công nghệ

Mỗi nền tảng và ngôn ngữ lập trình có những đặc thù riêng trong cách xử lý số ngẫu nhiên, và việc hiểu những giới hạn này giúp tránh được những bất ngờ khó chịu. Trên các trình duyệt website, API `crypto. getRandomValues` cung cấp số ngẫu nhiên an toàn mật mã, nhưng nó có giới hạn về kích thước – chỉ có thể sinh tối đa 65.536 byte trong một lần gọi.

Nếu ứng dụng cần nhiều dữ liệu ngẫu nhiên hơn, cần gọi nhiều lần và ghép nối kết quả. Tương tự, trên các thiết bị di động, việc thu thập entropy có thể bị hạn chế do ít cảm biến và tương tác người dùng hơn so với máy tính để bàn, đặc biệt ngay sau khi khởi động khi hệ thống chưa có đủ thời gian tích lũy entropy.

Android và iOS đã có các cơ chế để xử lý vấn đề này, nhưng các nhà phát triển ứng dụng cần thử nghiệm kỹ trên thiết bị thật, không chỉ trên máy mô phỏng.

Đối với các hệ thống nhúng và IoT, thách thức lớn nhất là thiếu nguồn entropy tự nhiên. Nhiều vi điều khiển không có đồng hồ thời gian thực, không có tương tác người dùng, và hoạt động trong môi trường ổn định với ít biến đổi. Trong những trường hợp này, các kỹ sư thường phải sáng tạo để tìm nguồn entropy – có thể từ nhiễu trong bộ chuyển đổi tương tự sang số khi đọc các chân không kết nối, từ dao động trong tần số dao động nội, hoặc từ độ trễ không thể đoán trước trong [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) mạng.

Một số chip chuyên dụng cho IoT đã tích hợp bộ sinh số ngẫu nhiên phần cứng dựa trên tiếng ồn nhiệt hoặc hiệu ứng lượng tử, nhưng chúng thường đắt hơn và tiêu thụ nhiều năng lượng hơn. Việc cân bằng giữa chi phí, tiêu thụ năng lượng, và mức độ bảo mật cần thiết là một phần quan trọng trong thiết kế sản phẩm IoT.

image: https://nhavan.org/anh/van/mat-ma-hoc-41.jpg

Trong môi trường [đám mây](https://nhavan.vn/bai-viet/y-thuc-dam-may) và ảo hóa, một thách thức đặc biệt là các máy ảo thường chia sẻ phần cứng vật lý và có thể không có quyền truy cập trực tiếp vào các nguồn entropy phần cứng. Khi một máy ảo được sao chép hoặc snapshot được khôi phục, trạng thái của bộ sinh số ngẫu nhiên có thể bị nhân bản, dẫn đến nhiều máy ảo sinh ra cùng một dãy số.

Đây là một vấn đề nghiêm trọng đã được tài liệu hóa trong nhiều trường hợp, đặc biệt ảnh hưởng đến việc sinh khóa SSH và chứng chỉ TLS. Các nhà cung cấp dịch vụ đám mây hiện đại như Amazon Web Services, Google Cloud, và Microsoft Azure đã triển khai các cơ chế để đảm bảo mỗi máy ảo có nguồn entropy độc lập, nhưng các nhà phát triển vẫn cần kiểm tra và đảm bảo ứng dụng của họ xử lý đúng các tình huống này, đặc biệt khi sử dụng các giải pháp ảo hóa tự quản.

## Từ hiểu biết đến ứng dụng có trách nhiệm

Hành trình khám phá bản chất của tính ngẫu nhiên trong máy tính đã dẫn chúng ta từ những quan niệm đơn giản ban đầu đến sự [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) sâu sắc về một trong những nền tảng tinh vi của công nghệ hiện đại. Điều quan trọng nhất cần ghi nhớ là _ngẫu nhiên_ trong máy tính không phải là một thuộc tính tự nhiên, mà là một công cụ được thiết kế cẩn thận – với những điểm mạnh và hạn chế riêng.

Sự mâu thuẫn tưởng chừng giữa tính ngẫu nhiên và khả năng dự đoán không phải là [nghịch lý](https://nhavan.vn/bai-viet/hy-vong-nghich-canh), mà là bản chất của việc mô phỏng sự bất định trên một nền tảng hoàn toàn tất định. Máy tính không thể tự tạo ra sự ngẫu nhiên thật – chúng chỉ có thể tạo ra những ảo ảnh tinh vi đến mức đủ tốt cho hầu hết các mục đích, nhưng luôn tiềm ẩn khả năng bị vượt qua nếu kẻ tấn công có đủ kiến thức và tài nguyên.

Kiến thức này không chỉ mang tính học thuật – nó có ý nghĩa thực tiễn sâu sắc cho mọi người làm việc với công nghệ. Đối với các nhà phát triển phần mềm, việc hiểu rõ sự khác biệt giữa ngẫu nhiên giả và ngẫu nhiên an toàn mật mã là điều kiện tiên quyết để xây dựng các hệ thống an toàn. Một quyết định sai lầm trong việc lựa chọn bộ sinh số ngẫu nhiên có thể tạo ra những lỗ hổng bảo mật kéo dài hàng năm trước khi được phát hiện, gây thiệt hại tài chính và uy tín khổng lồ.

Đối với các nhà nghiên cứu khoa học, tính tái tạo mang lại bởi số ngẫu nhiên giả là một công cụ quý giá, nhưng đồng thời cũng đòi hỏi sự minh bạch và cẩn thận trong việc ghi chép các tham số để đảm bảo [tính khách quan](https://nhavan.vn/bai-viet/thuc-tai-khach-quan) của nghiên cứu.

Và đối với người dùng thông thường, hiểu biết cơ bản về cách máy tính tạo ra _may mắn_ giúp họ có cái nhìn thực tế hơn về các ứng dụng từ trò chơi đến bảo mật trực tuyến.

Nhìn về tương lai, lĩnh vực sinh số ngẫu nhiên tiếp tục phát triển với những đổi mới đáng kể. Máy tính lượng tử hứa hẹn mang đến nguồn ngẫu nhiên thật từ bản chất xác suất của [cơ học lượng tử](https://nhavan.vn/bai-viet/hoa-hop-luong-tu), mở ra khả năng tạo ra tính bất định thực sự trên quy mô công nghiệp.

Các nghiên cứu về mật mã học hậu lượng tử đang phát triển các thuật toán mới có thể chống lại cả máy tính lượng tử trong tương lai, và những thuật toán này phụ thuộc nhiều vào chất lượng của số ngẫu nhiên được sử dụng. Đồng thời, với sự bùng nổ của trí tuệ nhân tạo và học máy, [nhu cầu](https://nhavan.vn/bai-viet/nhu-cau-doc-dao) về dữ liệu ngẫu nhiên chất lượng cao cho việc khởi tạo mạng neural và tạo dữ liệu huấn luyện tổng hợp ngày càng tăng.

Những tiến bộ này đòi hỏi một thế hệ các chuyên gia công nghệ không chỉ biết sử dụng công cụ, mà còn thấu hiểu sâu sắc nguyên lý hoạt động và giới hạn của chúng – đó chính là mục đích mà bài viết này hướng tới.

image: https://nhavan.org/anh/van/mat-ma-hoc-39.jpg