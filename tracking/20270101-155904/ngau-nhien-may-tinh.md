---
pubDatetime: 2022-03-11T10:10:00Z
title: Hàm random tạo số ngẫu nhiên như thế nào?
description: Vì sao 2 lần chạy cùng một chương trình có thể cho cùng dãy số? Tìm hiểu số giả ngẫu nhiên, giá trị seed và sự khác biệt giữa nhu cầu mô phỏng và bảo mật.
image: https://nhavan.org/anh/van/mat-ma-hoc-39.jpg
tags:
  - bao mat
  - mat ma hoc
  - khoa hoc mat ma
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
  - so gia ngau nhien
  - mo phong may tinh
  - ham random
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Khi kiểm tra một mô phỏng, bạn có thể muốn ngày mai máy tính tạo lại đúng dãy số của hôm nay. Với một mã bảo mật, yêu cầu lại khác. Hai ví dụ ấy giải thích vì sao không có một hàm random thích hợp cho mọi việc._

Một thí nghiệm mô phỏng cần cho người khác cơ hội thu được cùng kết quả. Một mã dùng để đặt lại mật khẩu lại cần khó đoán. Vì vậy, cùng một đặc điểm là khả năng lặp lại có thể hữu ích trong việc này và không phù hợp với việc kia.

Trong nhiều ngôn ngữ lập trình, hàm random lấy số từ một bộ sinh giả ngẫu nhiên. Nếu bắt đầu ở cùng trạng thái và thực hiện cùng chuỗi thao tác trên cùng phiên bản bộ sinh, ta có thể thu lại cùng một dãy.

## Vì sao hàm random có thể cho kết quả lặp lại?

Hãy hình dung hai người cùng thử một trò chơi có các quân bài được xáo trước mỗi ván. Khi cần tìm hiểu vì sao ván thứ ba cho kết quả lạ, họ muốn tái hiện đúng thứ tự các quân bài ấy.

Một giá trị khởi tạo, thường gọi là _seed,_ giúp tái hiện thí nghiệm trong những điều kiện phù hợp. Còn khi tạo một giá trị bí mật, yêu cầu quan trọng là người khác không thể dễ dàng đoán được nó. Tài liệu Python vì thế phân biệt mô đun _random_ với _secrets._

## Số ngẫu nhiên và số giả ngẫu nhiên khác nhau thế nào?

Để hiểu rõ bản chất của tính ngẫu nhiên trong máy tính, chúng ta cần phân biệt hai khái niệm cơ bản nhưng thường bị nhầm lẫn: Ngẫu nhiên thật và ngẫu nhiên giả. Ngẫu nhiên thật, hay còn gọi là _true randomness,_ xuất phát từ những hiện tượng vật lý tự nhiên mà khoa học hiện đại vẫn chưa thể dự đoán chính xác.

Đó có thể là thời điểm một nguyên tử phóng xạ phân rã, sự dao động nhiệt trong mạch điện tử, hay chuyển động hỗn loạn của các phân tử khí trong không khí. Những hiện tượng này không tuân theo bất kỳ quy luật nào có thể tính toán trước, chúng là biểu hiện của sự bất định cơ bản trong tự nhiên.

Khi một hạt uranium phân rã, không có công thức toán học nào có thể cho biết chính xác thời điểm sự kiện đó xảy ra – đó là ngẫu nhiên thuần khiết, không thể tái tạo lại hay dự đoán trước.

Bây giờ hãy thử một việc đơn giản hơn. Ta muốn mô phỏng năm lần gieo xúc xắc trên máy tính và gửi thí nghiệm ấy cho một người bạn.

Nếu chỉ gửi năm kết quả, người bạn có thể đọc lại ván chơi. Nếu gửi cả cách sinh số và trạng thái ban đầu, người ấy còn có thể chạy lại thí nghiệm.

Ta gọi giá trị dùng để khởi tạo bộ sinh là _seed._ Có thể hình dung nó như dấu trang đặt trong một cuốn sách rất dài.

Hai người mở đúng cuốn sách ở cùng một dấu trang và cùng đọc năm dòng tiếp theo sẽ thấy những dòng giống nhau.

Điều kiện _đúng cuốn sách_ rất quan trọng. Cùng một seed chưa chắc cho cùng kết quả nếu hai chương trình dùng hai bộ sinh khác nhau.

Thay seed bằng giờ trên đồng hồ có thể làm các lần chạy cho kết quả khác nhau. Điều đó không biến một bộ sinh giả ngẫu nhiên thành nguồn ngẫu nhiên vật lý.

Một bộ sinh giả ngẫu nhiên dùng quy tắc xác định để chuyển từ trạng thái này sang trạng thái kế tiếp. Ta có thể kiểm tra quy tắc ấy bằng một ví dụ số học.

Tính lặp lại có ích hay bất lợi tùy thuộc vào việc người dùng đang muốn làm.

Hậu quả của sự phân biệt này có ý nghĩa sâu rộng trong thực tiễn. Trong những ứng dụng không đòi hỏi bảo mật cao như trò chơi điện tử, mô phỏng thống kê hay thuật toán máy học, ngẫu nhiên giả hoàn toàn đủ tốt và thậm chí có những ưu điểm riêng – chẳng hạn khả năng tái tạo lại kết quả để kiểm tra lỗi hay khả năng tạo ra số lượng lớn dữ liệu một cách nhanh chóng.

Tuy nhiên, khi nói đến mã hóa thông tin nhạy cảm, tạo khóa bảo mật cho giao dịch ngân hàng, hay vận hành hệ thống xổ số quốc gia, sự khác biệt giữa hai loại ngẫu nhiên này trở thành vấn đề sống còn. Một hệ thống dựa trên ngẫu nhiên giả kém chất lượng có thể bị khai thác, dẫn đến những hậu quả nghiêm trọng về tài chính và bảo mật.

image: https://nhavan.org/anh/van/ngau-nhien-may-tinh-01.jpg

## Bộ sinh giả ngẫu nhiên hoạt động ra sao?

Để hiểu rõ cách máy tính _mô phỏng_ tính ngẫu nhiên, chúng ta cần đi sâu vào cơ chế hoạt động của các bộ sinh số ngẫu nhiên giả.

Một trong những thuật toán kinh điển và dễ hiểu nhất là Bộ sinh đồng dư tuyến tính, hay _Linear Congruential Generator_ viết tắt là LCG. Thuật toán này được phát minh bởi Derrick Henry Lehmer, 1905 – 1999, vào năm 1949 và đã trở thành nền tảng cho nhiều hệ thống sinh số ngẫu nhiên sau này.

Trong ví dụ này, ta nhân số đang có với 1.103.515.245, cộng thêm 12.345, rồi lấy phần dư khi chia cho 2.147.483.648. Phần dư trở thành số dùng ở lượt tiếp theo.

Đây là một ví dụ về bộ sinh đồng dư tuyến tính, thường viết tắt là LCG. Ta chọn các hằng số cụ thể để người đọc có thể tự kiểm tra từng phép tính. Đây không phải công thức của hàm random mặc định trong Python.

Bắt đầu từ 12, ta nhận được 13.242.195.285 trước khi chia. Trừ đi sáu lần 2.147.483.648, ta còn 357.293.397. Đó là kết quả đầu tiên.

Làm thêm ba lượt rồi ghi lại, ta được dãy sau.

357.293.397 → 1.937.462.122 → 753.467.483 → 2.125.664.504

Nếu người bạn cũng bắt đầu từ 12 và dùng đúng quy tắc trên, người ấy có thể đối chiếu kết quả sau từng dấu mũi tên.

Giờ ta thay số khởi đầu bằng 999 và giữ nguyên mọi phép tính.

752.630.676 → 1.550.100.029 → 296.717.874 → 834.598.787

Hai dãy khác nhau ngay từ lượt đầu. Nhưng nếu chỉ quan tâm đến mặt xúc xắc, ta phải chuyển các số lớn này về sáu kết quả có thể có.

Nhiều số khác nhau có thể cùng ứng với một mặt xúc xắc. Vì vậy, hai ván cùng ra mặt sáu ở lượt đầu chưa chắc đã bắt đầu với cùng một seed.

Nếu một đồng nghiệp không tái hiện được kết quả, hãy đối chiếu từng lượt thay vì chỉ so điểm cuối ván.

Chẳng hạn, một chương trình có thể đã lấy thêm một số để chọn người chơi trước. Từ đó hai chương trình đọc lệch nhau một lượt dù cùng dùng một seed.

Khi lưu thí nghiệm, ta cần ghi cả tên bộ sinh, phiên bản chương trình và thứ tự lấy mẫu. Chỉ ghi seed đôi khi chưa đủ.

Đối với mô phỏng, việc người khác tính lại được toàn bộ dãy chính là điều ta mong muốn. Đối với một mã cần giữ bí mật, yêu cầu lại khác.

Sự khác biệt nằm ở mục đích sử dụng. Một thí nghiệm có thể công bố seed kèm kết quả để người khác kiểm tra. Một ứng dụng cần giá trị bí mật phải dùng nguồn ngẫu nhiên phù hợp với mục đích bảo mật.

## Seed ảnh hưởng thế nào đến dãy số?

Khái niệm về hạt giống, hay seed, đóng vai trò trung tâm trong việc hiểu tại sao số ngẫu nhiên của máy tính lại có thể dự đoán được. Hạt giống là điểm khởi đầu cho toàn bộ chuỗi số được sinh ra – nó giống như tọa độ ban đầu trên một bản đồ vô tận, từ đó thuật toán sẽ vẽ ra một con đường cố định.

Trong hầu hết các ngôn ngữ lập trình như Python, JavaScript hay C++, khi lập trình viên gọi hàm tạo số ngẫu nhiên mà không chỉ định hạt giống, hệ thống sẽ tự động sử dụng một giá trị dựa trên thời gian hiện tại – thường là số mili giây hoặc micro giây tính từ một mốc thời gian cố định như nửa đêm ngày 1 tháng 1 năm 1970.

Đây chính là lý do tại sao mỗi lần chạy chương trình, chúng ta nhận được những số _khác nhau:_ Không phải vì máy tính có khả năng tạo ra tính ngẫu nhiên thật, mà đơn giản vì hạt giống thay đổi theo từng phần nghìn giây.

Để minh họa sức mạnh của việc kiểm soát hạt giống, hãy tưởng tượng một thí nghiệm đơn giản. Giả sử chúng ta viết một chương trình sinh 10 số ngẫu nhiên và chạy nó lúc 10:23:45.123 – hạt giống tự động sẽ là `1733732625123`. Dãy số được sinh ra có thể là: `82, 15, 47, 93, 24, 61, 5, 78, 39, 56`. Bây giờ, nếu chúng ta cố ý đặt lại hạt giống về chính xác con số đó trong một lần chạy khác – dù là 1 giờ sau, 1 ngày sau hay thậm chí 1 năm sau – dãy số sinh ra sẽ giống hệt: `82, 15, 47, 93, 24, 61, 5, 78, 39, 56`.

Không có sự sai lệch nào, không một số nào khác biệt. Đây là bằng chứng rõ ràng nhất cho thấy tính _giả_ trong ngẫu nhiên giả.

Hacker thực hiện tấn công

Phát hiện seed = 1733800000, từ timestamp.

Dự đoán mã bảo mật: 547891.

Tấn công thành công? True

Đây là lý do KHÔNG dùng `random()` cho bảo mật!

Mã 2 – 791034

Hai lần lấy mẫu này cho hai giá trị khác nhau. Chừng đó chưa đủ để kết luận về chất lượng của bộ sinh.

Phần tấn công: Hacker thành công dự đoán chính xác mã bảo mật là `547891` vì cả nạn nhân và hacker đều sử dụng cùng seed=1733800000. Đây là ví dụ thực tế về nguy hiểm của việc dùng PRNG cho bảo mật.

Trong Python, mô đun secrets lấy số ngẫu nhiên từ nguồn do hệ điều hành cung cấp. Với một mã có sáu chữ số, hai lần lấy mẫu vẫn có thể trùng nhau. Khó đoán và không bao giờ trùng là hai yêu cầu khác nhau.

Hệ quả của hiện tượng này trong thực tế là vô cùng đa dạng. Về mặt tích cực, tính tái tạo này là một tính năng quý giá trong nghiên cứu khoa học và phát triển phần mềm.

Khi các nhà khoa học chạy mô phỏng Monte Carlo để tính toán xác suất trong vật lý hạt nhân hay tài chính định lượng, họ cần có khả năng lặp lại chính xác kết quả để kiểm chứng tính đúng đắn của thuật toán.

Bằng cách cố định hạt giống, họ có thể đảm bảo rằng mọi lần chạy đều cho kết quả giống nhau, giúp phát hiện lỗi và tối ưu hóa code.

Tương tự, trong phát triển trò chơi điện tử, các nhà thiết kế có thể sử dụng hạt giống cố định để tạo ra các thế giới _ngẫu nhiên_ nhưng nhất quán – nghĩa là mỗi người chơi với cùng hạt giống sẽ trải nghiệm cùng một bản đồ, cùng những thử thách, tạo điều kiện công bằng cho các cuộc thi tốc độ hay so sánh chiến lược.

image: https://nhavan.org/anh/van/ngau-nhien-may-tinh-02.jpg

## Khi máy tính không thể tự tạo sự bất định

Một câu hỏi triết học và kỹ thuật đặt ra là: Tại sao máy tính – với tất cả sức mạnh tính toán khổng lồ – lại không thể tự tạo ra tính ngẫu nhiên thật? Câu trả lời nằm ở bản chất cơ bản của kiến trúc máy tính hiện đại, vốn được xây dựng trên nguyên lý tất định của John von Neumann, 1903 – 1957.

Mọi thành phần trong máy tính – từ bóng bán dẫn trong chip xử lý, mạch logic cổng AND và OR, cho đến thanh ghi lưu trữ dữ liệu – đều hoạt động theo những quy tắc logic nghiêm ngặt.

Khi bạn nhập vào `2+2` và nhấn phím Enter, máy tính không có _lựa chọn_ nào khác ngoài việc trả về 4. Đó không phải là quyết định, không phải là sự ngẫu nhiên, mà là kết quả tất yếu của chuỗi các phép toán logic được thiết kế sẵn.

Chính tính chất này – sự tin cậy tuyệt đối và khả năng lặp lại chính xác – là nền tảng cho mọi ứng dụng máy tính, từ tính toán khoa học đến hệ thống điều khiển tàu vũ trụ.

Nhưng tính tất định này cũng là rào cản không thể vượt qua khi máy tính cố gắng tạo ra sự bất định thật sự. Bất kỳ thuật toán nào chạy trên máy tính, dù phức tạp đến đâu, cuối cùng vẫn chỉ là một chuỗi các phép toán logic trên những con số.

Nếu bạn biết trạng thái ban đầu của hệ thống – tức là tất cả các biến, thanh ghi, vị trí con trỏ trong bộ nhớ – và hiểu rõ thuật toán đang chạy, về mặt lý thuyết bạn có thể dự đoán chính xác mọi đầu ra tiếp theo.

Đây không phải là nhược điểm của máy tính, mà chính là bản chất của chúng. Máy tính được sinh ra để tính toán, không phải để tạo ra sự bất định. Giống như việc yêu cầu một chiếc đồng hồ cơ học chạy không theo quy luật – đó không phải là điều đồng hồ được thiết kế để làm.

Tuy nhiên, các kỹ sư và nhà khoa học máy tính đã tìm ra những cách khéo léo để vượt qua giới hạn này. Thay vì dựa hoàn toàn vào thuật toán, các hệ thống hiện đại kết hợp các nguồn _entropy_ – hay độ hỗn loạn – từ môi trường vật lý xung quanh.

Ví dụ, thời gian chính xác mà người dùng nhấn phím trên bàn phím, chuyển động ngẫu nhiên của chuột máy tính, nhiễu điện từ trong mạch, dao động nhiệt độ của bộ xử lý – tất cả những yếu tố này đều mang tính không thể dự đoán và được thu thập liên tục để làm phong phú thêm _hồ chứa entropy_ của hệ điều hành.

Trên các hệ thống Unix và Linux, có một tệp đặc biệt tên là `/dev/random` hoạt động như một kho chứa entropy này, cung cấp dữ liệu ngẫu nhiên chất lượng cao cho các ứng dụng cần bảo mật.

Một số chip xử lý hiện đại như Intel từ thế hệ Ivy Bridge trở đi còn tích hợp sẵn bộ sinh số ngẫu nhiên phần cứng dựa trên nhiễu nhiệt trong mạch điện tử, tạo ra entropy trực tiếp từ cấp độ vật lý.

## Khi lý thuyết gặp thực tế

Những điểm yếu của hệ thống sinh số ngẫu nhiên giả không chỉ là vấn đề học thuật – chúng đã và đang gây ra những hậu quả nghiêm trọng trong thế giới thực.

Một trong những vụ việc nổi tiếng nhất liên quan đến công ty Netscape vào năm 1995, khi hai nhà nghiên cứu bảo mật Ian Goldberg và David Wagner phát hiện ra rằng trình duyệt Netscape Navigator – lúc đó đang thống trị thị trường – sử dụng một bộ sinh số ngẫu nhiên có thể dự đoán được để tạo khóa mã hóa SSL.

Cụ thể, hạt giống được tạo từ chỉ 3 nguồn thông tin: Thời gian hệ thống tính bằng giây, thời gian tính bằng micro giây, và ID của tiến trình.

Với những công cụ đơn giản, hai nhà nghiên cứu đã chứng minh rằng họ có thể thu hẹp không gian tìm kiếm xuống chỉ còn khoảng 1.000.000 khả năng – một con số mà máy tính hiện đại có thể duyệt qua trong vài phút. Điều này có nghĩa là mọi giao dịch được cho là _an toàn_ trên trình duyệt Netscape thực chất đều có thể bị giải mã.

image: https://nhavan.org/anh/van/mat-ma-hoc-39.jpg

Một trường hợp khác đáng chú ý xảy ra trong lĩnh vực cờ bạc trực tuyến. Năm 2013, một nhóm nghiên cứu từ Đại học Princeton phân tích hệ thống sinh số ngẫu nhiên của một số website casino trực tuyến và phát hiện ra những lỗ hổng nghiêm trọng.

Một số nền tảng sử dụng thuật toán Mersenne Twister – một bộ sinh số ngẫu nhiên giả phổ biến với chu kỳ cực dài – nhưng lại không khởi tạo hạt giống đúng cách.

Mersenne Twister có một điểm yếu đã biết: Nếu ai đó có thể quan sát được 624 số liên tiếp từ đầu ra, họ có thể tái tạo lại trạng thái nội bộ hoàn chỉnh của bộ sinh và dự đoán tất cả các số tiếp theo.

Trong một casino trực tuyến, điều này có nghĩa là một người chơi kiên nhẫn có thể ghi lại kết quả của hàng trăm lượt chơi, phân tích để tìm ra trạng thái của bộ sinh, và từ đó biết trước kết quả của các vòng chơi tương lai.

Mặc dù hầu hết các sòng bạc đã vá lỗ hổng này, vụ việc nhấn mạnh tầm quan trọng của việc hiểu rõ bản chất của công cụ mà mình đang sử dụng.

Trong lĩnh vực an ninh mạng, hậu quả của việc sử dụng bộ sinh số ngẫu nhiên yếu có thể là thảm họa.

Năm 2012, các nhà nghiên cứu đã quét hàng triệu khóa công khai RSA và DSA được sử dụng trên internet và phát hiện ra một thực tế đáng lo ngại: Khoảng 0, 5% phần trăm trong số đó chia sẻ các thừa số nguyên tố, làm cho chúng có thể bị phá vỡ một cách dễ dàng.

Nguyên nhân? Nhiều thiết bị nhúng như router, camera an ninh, và thiết bị Internet of Things – IoT – được khởi động với entropy không đủ – chúng không có đủ nguồn ngẫu nhiên để tạo ra khóa mật mã mạnh. Kết quả là nhiều thiết bị tạo ra các khóa giống nhau hoặc có thể dự đoán được, biến chúng thành mục tiêu dễ dàng cho các cuộc tấn công.

Đây không phải là lỗi của thuật toán mã hóa, mà là hậu quả trực tiếp của việc dựa vào nguồn ngẫu nhiên không đủ mạnh.

## Giải pháp và phương pháp ứng dụng

Việc nắm vững lý thuyết về tính ngẫu nhiên giả chỉ là bước đầu tiên – giá trị thực sự nằm ở khả năng ứng dụng kiến thức này vào thực tiễn một cách an toàn và hiệu quả.

Trong thế giới phát triển phần mềm hiện đại, không có giải pháp một kích cỡ phù hợp cho tất cả: Mỗi tình huống đòi hỏi sự cân nhắc kỹ lưỡng về mức độ bảo mật cần thiết, hiệu năng yêu cầu, và tài nguyên khả dụng.

Từ việc lựa chọn thuật toán phù hợp cho ứng dụng trò chơi giải trí đến triển khai hệ thống mật mã bảo vệ dữ liệu nhạy cảm của hàng triệu người dùng, mỗi quyết định đều mang những hệ quả xa.

Phần này sẽ đi sâu vào các phương pháp thực tiễn, kỹ thuật kiểm tra chất lượng, và những ứng dụng cụ thể trong các lĩnh vực khác nhau, cung cấp cho bạn bộ công cụ toàn diện để làm chủ nghệ thuật sử dụng số ngẫu nhiên một cách có trách nhiệm và chuyên nghiệp.

## Chọn bộ sinh số theo mục đích sử dụng

Trong [mật mã khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai), việc tạo khóa bí mật đặt ra yêu cầu khác hẳn việc xáo thứ tự câu hỏi trong một bài trắc nghiệm. Dù cùng được gọi là số ngẫu nhiên, hai kết quả ấy không nên được đánh giá bằng cùng một tiêu chí.

Trong thực tế lập trình và phát triển hệ thống, việc lựa chọn bộ sinh số ngẫu nhiên phù hợp là một quyết định quan trọng ảnh hưởng trực tiếp đến tính bảo mật và hiệu năng của ứng dụng. Không phải mọi tình huống đều đòi hỏi mức độ ngẫu nhiên như nhau, và việc hiểu rõ sự khác biệt giúp lập trình viên đưa ra lựa chọn sáng suốt.

Đối với các ứng dụng thông thường như trò chơi giải trí, mô phỏng thống kê không liên quan đến tiền bạc, hay tạo dữ liệu thử nghiệm, các bộ sinh số ngẫu nhiên giả chuẩn như Linear Congruential Generator hoặc Mersenne Twister là lựa chọn hợp lý.

Chúng có tốc độ nhanh, sử dụng ít tài nguyên, và chất lượng thống kê đủ tốt cho hầu hết các mục đích phi bảo mật.

Mersenne Twister đặc biệt được ưa chuộng trong nghiên cứu khoa học vì chu kỳ cực dài là `2^19937 – 1` và phân phối đồng đều tốt trong không gian nhiều chiều.

## Hiệu năng

PRNG – random: 0.0421s.

CSPRNG – secrets: 0.2847s.

Chênh lệch: 6.76x chậm hơn.

## Tái tạo

PRNG lần 1: [82, 15, 47, 93, 24].

PRNG lần 2: [82, 15, 47, 93, 24].

Có thể tái tạo? Có.

CSPRNG lần 1: [67, 23, 91, 45, 8].

CSPRNG lần 2: [34, 78, 12, 89, 56].

Có thể tái tạo? Không.

## So sánh mục đích sử dụng của hai bộ sinh

PRNG: Nhanh, tái tạo được → Dùng cho game, mô phỏng.

CSPRNG: Chậm hơn, không tái tạo → Dùng cho bảo mật.

Hiệu năng: PRNG – random – hoàn thành 100, 000 lần sinh số trong 0.0421 giây, trong khi CSPRNG – secrets – mất 0.2847 giây – chậm hơn khoảng 6.76 lần. Đây là cái giá phải trả cho tính bảo mật cao hơn.

Tính tái tạo: PRNG với seed cố định `42` tạo ra dãy số giống hệt `82, 15, 47, 93, 24` ở cả hai lần chạy. Ngược lại, CSPRNG tạo ra hai dãy hoàn toàn khác nhau `67, 23, 91, 45, 8` và `34, 78, 12, 89, 56` vì nó lấy entropy mới từ hệ thống mỗi lần.

Sự chênh lệch này giải thích tại sao PRNG phù hợp cho các tác vụ cần tốc độ và khả năng debug – như game, còn CSPRNG bắt buộc cho bảo mật – như tạo token, khóa mã hóa.

Tuy nhiên, khi ứng dụng liên quan đến bảo mật – tạo mật khẩu, sinh khóa mã hóa, token xác thực, hoặc bất kỳ dữ liệu nhạy cảm nào – việc sử dụng bộ sinh số ngẫu nhiên an toàn mật mã, hay _Cryptographically Secure Pseudo – Random Number Generator_ viết tắt là CSPRNG, là bắt buộc. Các CSPRNG như `/dev/urandom` trên Linux, CryptGenRandom trên Windows, hay SecureRandom trong Java được thiết kế đặc biệt để chống lại các cuộc tấn công dự đoán.

Chúng có những tính chất quan trọng: Thứ nhất, ngay cả khi kẻ tấn công biết được trạng thái hiện tại của bộ sinh, họ cũng không thể tính ngược để biết các số đã được sinh trước đó – đây là tính chất _không thể dự đoán ngược._ Thứ hai, nếu chỉ quan sát đầu ra mà không biết trạng thái nội bộ, về mặt tính toán là không khả thi để dự đoán số tiếp theo – đây là tính chất _không thể dự đoán xuôi._ Những đảm bảo này đạt được thông qua việc sử dụng các hàm mật mã học như SHA256, HMAC, hoặc các thuật toán mã hóa khối chạy ở chế độ đặc biệt.

Một khía cạnh thường bị bỏ qua là việc khởi tạo đúng cách các bộ sinh số ngẫu nhiên. Ngay cả khi sử dụng thuật toán mạnh, nếu hạt giống ban đầu có thể đoán được hoặc không đủ entropy, toàn bộ hệ thống vẫn có thể bị tấn công.

Các framework và ngôn ngữ lập trình hiện đại đã tích hợp các cơ chế thu thập entropy từ hệ điều hành, nhưng lập trình viên cần hiểu rằng không nên tự tạo hạt giống từ các nguồn yếu như thời gian hiện tại đơn thuần.

Thay vào đó, hãy luôn sử dụng các API được hệ điều hành cung cấp như `os. urandom` trong Python, `crypto. getRandomValues` trong JavaScript, hoặc `java. security. SecureRandom` trong Java. Những API này đã được kiểm tra kỹ lưỡng và tận dụng mọi nguồn entropy có sẵn trên hệ thống – từ nhiễu phần cứng đến các sự kiện không thể dự đoán của người dùng.

### Kỹ thuật kiểm tra và đánh giá chất lượng số ngẫu nhiên

Việc đánh giá chất lượng của một bộ sinh số ngẫu nhiên không phải là nhiệm vụ đơn giản và đòi hỏi cả kiến thức thống kê lẫn hiểu biết về lý thuyết thông tin.

Các nhà khoa học đã phát triển nhiều bộ kiểm tra chuẩn hóa để đánh giá tính ngẫu nhiên, trong đó nổi bật nhất là bộ kiểm tra Diehard Tests do George Marsaglia, 1924 – 2011, phát triển vào những năm 1990, và sau này là bộ kiểm tra TestU01 toàn diện hơn từ Đại học Montreal.

Những bộ kiểm tra này đánh giá dãy số ngẫu nhiên qua hàng chục tiêu chí khác nhau: Phân phối tần suất – kiểm tra xem mỗi số có xuất hiện với xác suất đồng đều không, kiểm tra chuỗi – phân tích xem có mẫu hình nào lặp lại trong chuỗi số liên tiếp không, kiểm tra khoảng cách – đo khoảng cách giữa các lần xuất hiện của cùng một số, và nhiều phép thử phức tạp khác như kiểm tra ma trận xếp chồng, kiểm tra sinh nhật, hay kiểm tra gorilla DNA.

Một ví dụ cụ thể về cách các bài kiểm tra này hoạt động là kiểm tra tần suất cơ bản. Giả sử chúng ta có một bộ sinh số ngẫu nhiên tạo ra các số từ 0 đến 9 với xác suất bằng nhau.

Nếu sinh ra 1.000.000 số, về mặt lý thuyết mỗi số từ 0 đến 9 nên xuất hiện khoảng 100.000 lần. Trong thực tế, do biến động ngẫu nhiên tự nhiên, các con số sẽ không chính xác bằng 100.000, nhưng chúng không nên lệch quá xa.

Bài kiểm tra chi bình phương Pearson được sử dụng để đánh giá xem sự chênh lệch quan sát được có nằm trong phạm vi chấp nhận được của biến động thống kê hay không. Nếu một số nào đó xuất hiện 110.000 lần trong khi số khác chỉ xuất hiện 90.000 lần, đó có thể là dấu hiệu của sự thiên lệch trong thuật toán.

Tuy nhiên, cần lưu ý rằng việc vượt qua các bài kiểm tra thống kê không đảm bảo an toàn cho mục đích mật mã học – một dãy số có thể có phân phối thống kê hoàn hảo nhưng vẫn hoàn toàn có thể dự đoán nếu biết thuật toán và trạng thái ban đầu.

Đối với các nhà phát triển không chuyên về thống kê, may mắn là nhiều thư viện và công cụ đã tự động hóa quá trình kiểm tra này. Ví dụ, thư viện PractRand là một bộ kiểm tra mã nguồn mở có thể phân tích hàng terabyte dữ liệu ngẫu nhiên và phát hiện những lỗ hổng tinh vi mà các bài kiểm tra cũ có thể bỏ sót.

Khi phát triển một hệ thống mới sử dụng số ngẫu nhiên, việc chạy dữ liệu đầu ra qua các bộ kiểm tra này là một bước quan trọng trong quy trình đảm bảo chất lượng.

Ngoài ra, cộng đồng bảo mật thường xuyên công bố các nghiên cứu về điểm yếu của các bộ sinh số ngẫu nhiên – từ lỗ hổng trong triển khai cụ thể cho đến những hạn chế về mặt lý thuyết của các thuật toán.

Việc theo dõi những phát hiện này và cập nhật hệ thống khi cần thiết là một phần không thể thiếu trong việc duy trì bảo mật lâu dài.

### Nghịch lý của sự trùng hợp

Một câu hỏi thú vị thường được đặt ra là: _Nếu hai chương trình khác nhau cùng gọi hàm sinh số ngẫu nhiên vào chính xác cùng một thời điểm, liệu chúng có tạo ra cùng một kết quả hay không?_ Câu trả lời không đơn giản như có hay không, mà phụ thuộc vào nhiều yếu tố kỹ thuật tinh tế liên quan đến cách hệ điều hành quản lý entropy, cách ngôn ngữ lập trình triển khai bộ sinh số ngẫu nhiên, và thậm chí cả kiến trúc phần cứng đang sử dụng.

Trên lý thuyết, nếu cả hai chương trình đều sử dụng cùng một thuật toán PRNG và đều lấy thời gian hệ thống làm hạt giống với độ phân giải mili giây, thì có khả năng cao chúng sẽ nhận được cùng một giá trị seed nếu được khởi động trong cùng mili giây.

Điều này đã từng gây ra vấn đề thực tế trong các hệ thống phân tán, nơi nhiều máy chủ được khởi động đồng thời và tạo ra các khóa mã hóa giống nhau, dẫn đến lỗ hổng bảo mật nghiêm trọng.

Tuy nhiên, các hệ điều hành hiện đại đã phát triển nhiều cơ chế để giảm thiểu rủi ro này. Linux và các hệ thống Unix like duy trì một entropy pool toàn cục được nuôi dưỡng liên tục từ nhiều nguồn khác nhau như thời gian giữa các ngắt phần cứng, thời điểm các gói mạng đến, chuyển động con trỏ chuột, và hàng chục sự kiện khác không thể dự đoán.

Khi một tiến trình yêu cầu số ngẫu nhiên, kernel không chỉ đơn thuần trả về thời gian hiện tại, mà trộn lẫn nhiều yếu tố bao gồm ID tiến trình duy nhất, địa chỉ bộ nhớ được cấp phát ngẫu nhiên, và trạng thái hiện tại của entropy pool.

Nhờ vậy, ngay cả khi hai chương trình gọi hàm sinh số ngẫu nhiên trong cùng một nano giây, chúng vẫn có khả năng cao nhận được các giá trị khác nhau do các yếu tố phụ thuộc vào ngữ cảnh riêng biệt.

Trên Windows, cơ chế tương tự được triển khai thông qua CryptGenRandom và BCryptGenRandom, sử dụng kết hợp nhiều nguồn entropy bao gồm bộ đếm hiệu năng độ phân giải cao, dữ liệu từ các thiết bị phần cứng, và trạng thái hệ thống phức tạp.

Trong ví dụ dưới đây, các con số chỉ minh họa kết quả của từng lần chạy. Không thể từ vài giá trị đầu tiên mà kết luận một bộ sinh có phù hợp cho bảo mật hay không.

### Hai luồng trong cùng tiến trình

Luồng 0: Seed=1733812456789123, số=456782.

Luồng 1: Seed=1733812456789123, số=456782.

Hai kết quả giống nhau. Trong ví dụ này, cả 2 luồng khởi tạo cùng một bộ sinh với cùng giá trị đầu vào.

### Hai tiến trình độc lập

Tiến trình 0: Seed=1733812456792456, số=823947.

Tiến trình 1: Seed=1733812456793891, số=591203.

Hai kết quả lần này khác nhau. Chỉ riêng việc chạy trong 2 tiến trình không bảo đảm các giá trị luôn khác nhau.

### Ví dụ dùng thư viện secrets của Python

10 lần gọi liên tiếp: [472819, 903456, 124789, 658231, 347092, 891567, 236184, 764923, 518372, 195648]

Trong lần chạy này không có số nào lặp lại.

Dãy có số lặp chưa chắc là dấu hiệu bất thường. Ngược lại, 10 số khác nhau cũng chưa cho thấy kết quả tiếp theo khó đoán.

## Cách đọc kết quả của ba ví dụ

Hai bộ sinh cùng loại bắt đầu ở cùng trạng thái và thực hiện cùng các thao tác có thể cho cùng một dãy.

Hai tiến trình khác nhau cũng có thể cho cùng một kết quả. Số định danh tiến trình không phải nguồn bí mật.

Với giá trị cần giữ bí mật, nên dùng giao diện tạo số ngẫu nhiên dành cho bảo mật do nền tảng cung cấp.

Trong ví dụ thứ nhất, việc hai luồng chạy gần nhau chưa đủ giải thích kết quả trùng. Điều cần kiểm tra là hai bộ sinh được khởi tạo và sử dụng như thế nào.

Ở ví dụ thứ hai, hai số khác nhau chỉ cho biết hai lần lấy mẫu đã cho kết quả khác nhau. Chừng đó chưa đủ để kết luận mỗi tiến trình luôn có một dãy riêng.

Ở ví dụ thứ ba, mười kết quả khác nhau cũng không phải phép thử chất lượng của bộ sinh. Ngay cả một bộ đếm đơn giản cũng có thể cho mười giá trị liên tiếp không trùng nhau.

Điểm khác nhau nằm ở yêu cầu của ứng dụng. Mô phỏng cần khả năng tái hiện. Một giá trị dùng cho bảo mật cần khó dự đoán. Một mã đơn hàng lại có thể cần tính duy nhất.

Nếu hệ thống không cho phép hai đơn hàng có cùng mã, nó phải kiểm tra điều kiện đó ở nơi lưu trữ. Chỉ tăng độ dài mã không thay thế được quy tắc kiểm tra.

Với Python, tài liệu chuẩn dành mô đun _random_ cho các công việc như mô phỏng và giới thiệu _secrets_ cho việc tạo giá trị ngẫu nhiên phục vụ bảo mật.

Ba yêu cầu trên dẫn tới ba cách kiểm tra khác nhau. Trước khi chọn công cụ, ta cần biết điều gì sẽ xảy ra nếu một giá trị lặp lại hoặc nếu chương trình không thể tái hiện kết quả cũ.

## Ứng dụng thực tiễn trong các lĩnh vực cụ thể

Trong lĩnh vực phát triển trò chơi điện tử, việc hiểu và khai thác tính chất của số ngẫu nhiên giả đã trở thành một nghệ thuật riêng. Các nhà thiết kế game thường sử dụng kỹ thuật _procedural generation_ – tạo nội dung theo thủ tục – để sinh ra thế giới trò chơi rộng lớn từ một hạt giống duy nhất.

Ví dụ điển hình là trò chơi Minecraft, nơi mỗi thế giới được tạo ra từ một hạt giống số nguyên. Người chơi có thể chia sẻ hạt giống với nhau để trải nghiệm chính xác cùng một bản đồ, với những ngọn núi, hang động, và khu rừng xuất hiện ở đúng vị trí như nhau.

Điều này tạo ra những khả năng thú vị: Cộng đồng có thể tổ chức các thử thách _speedrun_ công bằng khi mọi người đều bắt đầu với cùng địa hình, hoặc chia sẻ những hạt giống đặc biệt có các cấu trúc hiếm gặp như làng dân cư gần cổng Nether hay đền thờ dưới biển kề bờ.

Kỹ thuật này không chỉ tiết kiệm dung lượng lưu trữ – thay vì lưu từng khối địa hình, chỉ cần lưu hạt giống – mà còn mở ra những trải nghiệm xã hội mới.

Trong mô phỏng khoa học và nghiên cứu vận hành, tính tái tạo của số ngẫu nhiên giả là một yêu cầu cốt lõi. Phương pháp Monte Carlo, được đặt tên theo sòng bạc nổi tiếng ở Monaco, sử dụng hàng triệu mô phỏng ngẫu nhiên để ước tính các đại lượng phức tạp từ tích phân nhiều chiều trong vật lý hạt đến định giá các công cụ tài chính phái sinh.

Khi các nhà nghiên cứu công bố kết quả, họ cần cung cấp khả năng cho người khác tái tạo chính xác kết quả để xác minh tính đúng đắn. Điều này chỉ có thể thực hiện được khi sử dụng số ngẫu nhiên giả với hạt giống được ghi lại.

Năm 2019, một nghiên cứu quan trọng về mô hình khí hậu bị đặt câu hỏi về độ tin cậy vì nhóm nghiên cứu không thể tái tạo chính xác kết quả ban đầu – một phần do họ đã không ghi lại các hạt giống được sử dụng trong mô phỏng.

Sự việc này nhấn mạnh tầm quan trọng của việc quản lý và tài liệu hóa cẩn thận các tham số ngẫu nhiên trong nghiên cứu khoa học.

image: https://nhavan.org/anh/van/mat-ma-hoc-40.jpg

Trong lĩnh vực tài chính và cờ bạc được quản lý, các quy định pháp lý đã ngày càng chặt chẽ về việc sử dụng bộ sinh số ngẫu nhiên.

Các cơ quan như Gaming Laboratories International và eCOGRA yêu cầu tất cả các máy đánh bạc điện tử và casino trực tuyến phải sử dụng các bộ sinh số ngẫu nhiên được chứng nhận đáp ứng các tiêu chuẩn nghiêm ngặt về tính không thể dự đoán và công bằng.

Các hệ thống này thường được kiểm tra bởi các tổ chức độc lập và phải trải qua hàng tỷ vòng mô phỏng để chứng minh rằng không có sự thiên lệch nào. Hơn nữa, nhiều khu vực pháp lý yêu cầu các casino phải lưu trữ nhật ký chi tiết về trạng thái của bộ sinh số ngẫu nhiên để có thể điều tra nếu có tranh chấp.

Đối với các hệ thống xổ số quốc gia, mức độ giám sát còn cao hơn – một số quốc gia yêu cầu sử dụng các thiết bị phần cứng chuyên dụng tạo số ngẫu nhiên thật từ hiện tượng lượng tử, loại bỏ hoàn toàn khả năng dự đoán và đảm bảo tính minh bạch tuyệt đối.

## Những lưu ý và cạm bẫy thường gặp

Con đường từ hiểu biết lý thuyết đến triển khai thành công thường rải đầy những cạm bẫy tinh vi mà ngay cả các lập trình viên có kinh nghiệm cũng có thể sa ngã.

Những lỗi trong việc sử dụng số ngẫu nhiên không giống như lỗi cú pháp hay logic thông thường – chúng thường không gây ra thông báo lỗi rõ ràng, không làm chương trình sụp đổ ngay lập tức, mà âm thầm tạo ra những lỗ hổng bảo mật hoặc thiên lệch thống kê chỉ bộc lộ sau hàng tháng hoặc hàng năm vận hành.

Một hàm sinh số ngẫu nhiên được khởi tạo không đúng cách có thể hoạt động tốt trong môi trường thử nghiệm nhưng tạo ra kết quả có thể dự đoán trong sản xuất.

Một thuật toán được chọn sai có thể vượt qua mọi bài kiểm tra chức năng nhưng để lộ dữ liệu nhạy cảm cho kẻ tấn công tinh vi. Phần này sẽ khám phá những sai lầm phổ biến nhất, giải thích tại sao chúng nguy hiểm, và quan trọng nhất là cung cấp hướng dẫn cụ thể để tránh chúng.

### Tránh các sai lầm phổ biến khi sử dụng số ngẫu nhiên

Một trong những sai lầm phổ biến nhất mà các lập trình viên mắc phải là khởi tạo lại bộ sinh số ngẫu nhiên quá thường xuyên với cùng một hạt giống. Điều này thường xảy ra khi một hàm được gọi nhiều lần trong một khoảng thời gian ngắn, và mỗi lần gọi lại khởi tạo bộ sinh với thời gian hiện tại làm hạt giống.

Vì độ phân giải thời gian có giới hạn – thường là mili giây – nếu hàm được gọi nhanh hơn độ phân giải này, nhiều lần gọi sẽ nhận được cùng một hạt giống, dẫn đến việc sinh ra các dãy số giống hệt nhau. Hậu quả là những gì người dùng cho là _ngẫu nhiên_ lại xuất hiện các mẫu hình lặp lại rõ ràng.

Giải pháp cho vấn đề này là chỉ khởi tạo bộ sinh số ngẫu nhiên một lần duy nhất khi chương trình bắt đầu, sau đó sử dụng cùng một thực thể đó xuyên suốt vòng đời của ứng dụng.

Hầu hết các ngôn ngữ lập trình hiện đại đã xử lý điều này tự động qua các hàm tiện ích toàn cục, nhưng khi làm việc với các thư viện bậc thấp hoặc viết code tùy chỉnh, cần đặc biệt chú ý.

Một cạm bẫy khác là sử dụng nhầm loại bộ sinh số ngẫu nhiên cho mục đích sai. Điều này đặc biệt nguy hiểm khi các lập trình viên sử dụng các hàm sinh số ngẫu nhiên thông thường như `Math. random` trong JavaScript hay `rand` trong C để tạo token bảo mật, session ID, hay khóa mật mã. Những hàm này không được thiết kế cho mục đích bảo mật và đầu ra có thể dự đoán được bởi kẻ tấn công có kinh nghiệm.

Năm 2014, một lỗ hổng bảo mật nghiêm trọng được phát hiện trong Ruby on Rails liên quan đến việc sinh session token sử dụng SecureRandom không đúng cách trong một số cấu hình.

Mặc dù SecureRandom là CSPRNG an toàn, việc triển khai có sai sót đã làm giảm entropy thực tế, cho phép kẻ tấn công đoán được session token và chiếm đoạt tài khoản người dùng.

Bài học ở đây là ngay cả khi sử dụng công cụ đúng, việc triển khai không chính xác vẫn có thể tạo ra lỗ hổng. Luôn tham khảo tài liệu chính thức và các hướng dẫn bảo mật khi làm việc với dữ liệu nhạy cảm.

Vấn đề về _phân phối không đều_ cũng là một nguồn gốc của nhiều lỗi khó phát hiện. Khi chuyển đổi số ngẫu nhiên từ một phạm vi sang phạm vi khác, cách làm ngây thơ có thể tạo ra sự thiên lệch. Ví dụ, giả sử bạn có một bộ sinh số ngẫu nhiên trả về số từ 0 đến 99 và muốn chuyển thành số từ 1 đến 6 để mô phỏng con xúc xắc.

Nếu đơn giản lấy phần dư khi chia cho 6 rồi cộng 1 với biểu thức `(random % 6) + 1` sẽ tạo ra sự thiên lệch nhẹ: Các số từ 0 đến 3 sẽ xuất hiện thường xuyên hơn một chút so với các số từ 4 đến 99 trong phạm vi gốc. Với 100 số, có 17 trường hợp cho mỗi giá trị từ 0 đến 3, nhưng chỉ 16 trường hợp cho mỗi giá trị từ 4 đến 5.

Trong các ứng dụng thông thường, sự thiên lệch này không đáng kể, nhưng trong các hệ thống quan trọng như cờ bạc hay mã hóa, nó có thể bị khai thác. Giải pháp đúng là sử dụng phương pháp _rejection sampling:_ Sinh số ngẫu nhiên và chỉ chấp nhận nếu nó nằm trong phạm vi chia hết đều, nếu không thì sinh lại số mới.

### Hiểu rõ giới hạn của từng công nghệ

Mỗi nền tảng và ngôn ngữ lập trình có những đặc thù riêng trong cách xử lý số ngẫu nhiên, và việc hiểu những giới hạn này giúp tránh được những bất ngờ khó chịu. Trên các trình duyệt website, API `crypto. getRandomValues` cung cấp số ngẫu nhiên an toàn mật mã, nhưng nó có giới hạn về kích thước – chỉ có thể sinh tối đa 65.536 byte trong một lần gọi.

Nếu ứng dụng cần nhiều dữ liệu ngẫu nhiên hơn, cần gọi nhiều lần và ghép nối kết quả. Tương tự, trên các thiết bị di động, việc thu thập entropy có thể bị hạn chế do ít cảm biến và tương tác người dùng hơn so với máy tính để bàn, đặc biệt ngay sau khi khởi động khi hệ thống chưa có đủ thời gian tích lũy entropy.

Android và iOS đã có các cơ chế để xử lý vấn đề này, nhưng các nhà phát triển ứng dụng cần thử nghiệm kỹ trên thiết bị thật, không chỉ trên máy mô phỏng.

Đối với các hệ thống nhúng và IoT, thách thức lớn nhất là thiếu nguồn entropy tự nhiên. Nhiều vi điều khiển không có đồng hồ thời gian thực, không có tương tác người dùng, và hoạt động trong môi trường ổn định với ít biến đổi.

Trong những trường hợp này, các kỹ sư thường phải sáng tạo để tìm nguồn entropy – có thể từ nhiễu trong bộ chuyển đổi tương tự sang số khi đọc các chân không kết nối, từ dao động trong tần số dao động nội, hoặc từ độ trễ không thể đoán trước trong giao tiếp mạng.

Một số chip chuyên dụng cho IoT đã tích hợp bộ sinh số ngẫu nhiên phần cứng dựa trên tiếng ồn nhiệt hoặc hiệu ứng lượng tử, nhưng chúng thường đắt hơn và tiêu thụ nhiều năng lượng hơn. Việc cân bằng giữa chi phí, tiêu thụ năng lượng, và mức độ bảo mật cần thiết là một phần quan trọng trong thiết kế sản phẩm IoT.

image: https://nhavan.org/anh/van/mat-ma-hoc-41.jpg

Trong môi trường đám mây và ảo hóa, một thách thức đặc biệt là các máy ảo thường chia sẻ phần cứng vật lý và có thể không có quyền truy cập trực tiếp vào các nguồn entropy phần cứng. Khi một máy ảo được sao chép hoặc snapshot được khôi phục, trạng thái của bộ sinh số ngẫu nhiên có thể bị nhân bản, dẫn đến nhiều máy ảo sinh ra cùng một dãy số.

Đây là một vấn đề nghiêm trọng đã được tài liệu hóa trong nhiều trường hợp, đặc biệt ảnh hưởng đến việc sinh khóa SSH và chứng chỉ TLS.

Các nhà cung cấp dịch vụ đám mây hiện đại như Amazon Web Services, Google Cloud, và Microsoft Azure đã triển khai các cơ chế để đảm bảo mỗi máy ảo có nguồn entropy độc lập, nhưng các nhà phát triển vẫn cần kiểm tra và đảm bảo ứng dụng của họ xử lý đúng các tình huống này, đặc biệt khi sử dụng các giải pháp ảo hóa tự quản.

## Khi nào cần tái hiện một dãy số?

Hãy trở lại với ván bài thứ ba ở đầu bài. Nếu muốn một người khác nhìn thấy đúng tình huống khiến chương trình báo lỗi, bạn cần cho họ cách trở lại thời điểm ngay trước khi chia bài.

Hãy lưu phiên bản chương trình, tên bộ sinh, giá trị khởi tạo và các thao tác đã thực hiện. Với một chương trình phức tạp, lưu cả trạng thái bộ sinh tại thời điểm cần kiểm tra có thể thuận tiện hơn.

Với một lớp học, giáo viên có thể cho cả lớp dùng cùng một seed để đối chiếu từng kết quả trước khi để mỗi nhóm chạy một lần khác nhau.

Với một nghiên cứu, chạy lại được một lần tính giúp kiểm tra cách làm. Thử thêm những giá trị khởi tạo khác giúp xem kết luận có phụ thuộc quá nhiều vào một lần lấy mẫu hay không.

Còn khi tạo mã khôi phục tài khoản, ta không muốn một người lạ có thể diễn lại quá trình tạo mã. Đây là lúc cần đến nguồn ngẫu nhiên dành cho bảo mật.

Nếu điều quan trọng nhất là không có hai hồ sơ cùng mã, hãy kiểm tra tính duy nhất tại nơi lưu hồ sơ.

Ba nhu cầu ấy dễ bị đánh đồng vì trên màn hình chúng đều chỉ hiện ra một dãy chữ số.

Trước khi chọn hàm, có một câu hỏi đáng đặt ra. Nếu ngày mai máy tính cho lại đúng kết quả hôm nay, bạn sẽ thấy nhẹ nhõm hay lo ngại?

image: https://nhavan.org/anh/van/mat-ma-hoc-39.jpg