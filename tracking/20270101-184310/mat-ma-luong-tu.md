---
pubDatetime: 2026-12-16T10:10:00Z
title: Mật mã lượng tử và cách chia sẻ khóa
description: Phân phối khóa lượng tử có vai trò gì trong liên lạc bảo mật? Tìm hiểu cách phân biệt mật mã lượng tử với mật mã hậu lượng tử qua công việc của mỗi bên.
image: https://nhavan.org/anh/van/mat-ma-luong-tu-01.jpg
tags:
  - mat ma hoc
  - khoa hoc mat ma
  - mat ma
  - tai lieu mat ma
  - mat ma luong tu
  - vat ly luong tu
  - photon
  - phan cuc
  - trao doi khoa luong tu
  - nguyen dinh ly
  - phan phoi khoa luong tu
  - truyen thong luong tu
  - nguyen dan nguyen
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Cùng có chữ lượng tử, hai hướng nghiên cứu lại trả lời hai câu hỏi khác nhau. Một bên dùng hiện tượng vật lý để chia sẻ khóa. Bên kia tìm cách bảo vệ thông tin bằng những thuật toán chạy trên máy tính thông thường._

Phân phối khóa lượng tử liên quan đến cách 2 bên thiết lập khóa qua một hệ thống có kênh lượng tử. Mật mã hậu lượng tử lại chỉ những thuật toán có thể chạy trên máy tính thông thường. Chữ lượng tử trong 2 tên gọi không chỉ cùng một loại thiết bị.

Phân phối khóa lượng tử, thường viết tắt là QKD, sử dụng tín hiệu lượng tử cùng một kênh liên lạc cổ điển đã xác thực để giúp hai bên chia sẻ khóa. Việc bảo vệ nội dung bằng khóa ấy là một công đoạn riêng.

Trong khi đó, các chuẩn hậu lượng tử như [ML–KEM](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) được thiết kế để dùng trên máy tính thông thường. Cả hai cách tiếp cận đều cần những thiết bị đầu cuối đáng tin cậy.

## Mật mã lượng tử và mật mã hậu lượng tử khác nhau thế nào?

Trong 2 ngàn năm, các nhà tạo mã đã chiến đấu để bảo vệ những bí mật trong khi các nhà giải mã lại làm hết sức mình để khám phá những bí mật đó.

Đây luôn là một cuộc đua ngang sức ngang tài, trong đó các nhà giải mã luôn đánh trả khi các nhà tạo mã dường như đang kiểm soát tình hình, rồi các nhà tạo mã lại phát minh ra những dạng mật mã mới mạnh hơn.

Sự phát minh ra mật mã chìa [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) và cuộc tranh luận mang màu sắc chính trị xung quanh việc sử dụng mã hóa mạnh là hiện trạng của ngày hôm nay và rõ ràng là các nhà tạo mã đang thắng thế trong cuộc chiến tranh thông tin.

Theo Phil Zimmermann, chúng ta đang sống trong thời đại vàng của khoa mật mã: _Giờ thì trong khoa học mật mã hiện đại, có thể tạo ra những mật mã thực sự, thực sự nằm ngoài tầm với của tất cả các kỹ thuật giải mã đã biết. Và tôi cho rằng sẽ vẫn còn tiếp tục như vậy._ Quan điểm của Zimmermann được sự ủng hộ của William Crowell, Phó giám đốc của NSA: _Nếu tất cả các máy tính cá nhân trên thế giới – xấp xỉ khoảng 260 triệu máy – được kết hợp lại để xử lý một bức thư được mã hóa bằng PGP, thì sẽ phải mất một thời gian trung bình là 12 triệu lần tuổi của vũ trụ mới giải nổi chỉ một bức thư._

Tuy nhiên, kinh nghiệm trước đây cho chúng ta thấy rằng tất cả những mật mã từng được coi là không thể hóa giải nổi, sớm hay muộn gì, đều sẽ phải đầu hàng các nhà giải mã. [Mật mã Vigenère](https://nhavan.vn/bai-viet/le-chiffre-indechiffrable) còn được gọi là _mật mã không thể phá nổi,_ song Babbage đã phá vỡ nó; Enigma cũng được xem là không thể giải mã được cho đến khi người Ba Lan tìm ra những điểm yếu của nó. Vậy phải chăng các nhà giải mã đang đứng bên bờ của một đột phá mới, hay là Zimmermann đúng?

Dự đoán sự phát triển tương lai trong bất kỳ công nghệ nào luôn là một nhiệm vụ thiếu cơ sở chắc chắn, song với mật mã thì nhiệm vụ đó còn tiềm ẩn nhiều rủi ro hơn nữa.

Chúng ta không chỉ phải dự đoán những khám phá nằm trong tương lai mà còn phải dự đoán cả những khám phá ở ngay trong hiện tại. Giai thoại về James Ellis và GCHQ đã cảnh báo chúng ta rằng có thể đã có những đột phá lớn ẩn giấu sau tấm màn bí mật của chính phủ.

Trong câu chuyện tiếp theo, vật lý lượng tử xuất hiện hai lần. Lần đầu, nó gợi cho người ta ý tưởng chế tạo một loại máy tính mới. Lần sau, chính những tính chất của ánh sáng lại gợi ra cách để hai người ở xa nhau cùng có một dãy số bí mật.

## Tương lai của giải mã

Mặc cho sức mạnh cực lớn của RSA và các mật mã hiện đại khác, các nhà giải mã vẫn đóng một vai trò quan trọng trong việc thu thập thông tin tình báo. Thành công của họ được minh chứng bởi thực tế là nhu cầu về các nhà giải mã đang tăng cao hơn bao giờ hết – NSA vẫn là nơi sử dụng các nhà toán học nhiều nhất trên thế giới.

Chỉ có một tỷ lệ nhỏ thông tin lưu chuyển khắp thế giới là được mã hóa an toàn và phần còn lại thì được mã hóa yếu hoặc không mã hóa gì hết.

Đó là vì số lượng người sử dụng Internet tăng với tốc độ chóng mặt, nhưng lại rất ít người trong số họ quan tâm đầy đủ đến vấn đề bí mật. Như vậy có nghĩa là các cơ quan an ninh quốc gia, các nhà hành pháp và bất kỳ ai khác có ý tò mò đều có thể có trong tay nhiều thông tin hơn là họ có thể đương đầu.

Ngay cả nếu người sử dụng dùng mật mã RSA một cách hợp lý thì nhà giải mã vẫn thu lượm được nhiều thứ từ những bức thư bắt được.

Các nhà giải mã tiếp tục sử dụng những kỹ thuật cũ như phân tích luồng thông tin; nếu nhà giải mã không thể thăm dò được nội dung thư, thì chí ít họ cũng có thể biết được ai là người gửi và ai là người nhận mà bản thân bức thư để lộ ra.

Một phát minh mới đây được gọi là tấn công bằng thiết bị bắt tín hiệu điện từ _tempest attack,_ mà mục đích của nó là phát hiện các tín hiệu điện từ phát ra từ các thiết bị điện tử trong bộ phận hiển thị của máy tính.

Nếu Eve đỗ một chiếc xe tải bên ngoài nhà Alice, cô ta có thể sử dụng thiết bị bắt tín hiệu điện từ cực nhạy để nhận dạng mỗi lần Alice gõ trên bàn phím máy tính. Điều này cho phép Eve bắt được thư ngay khi nó còn đang được gõ trên máy vi tính, trước cả khi nó được mã hóa.

Để bảo vệ trước sự tấn công bằng thiết bị bắt tín hiệu này, các công ty đã cung cấp những vật liệu che chắn dùng để phủ các bức tường phòng nhằm ngăn chặn không cho các tín hiệu điện từ thoát ra ngoài.

Ở Mỹ, trước khi mua các vật liệu che chắn như vậy cần phải được phép của Chính phủ, điều này cho thấy các tổ chức như FBI thường dựa vào việc theo dõi bằng thiết bị bắt tín hiệu điện từ.

Các cách thức tấn công khác bao gồm việc sử dụng vi rút và các con ngựa thành Troy. Eve có thể thiết kế một con vi rút và cài vào phần mềm PGP và nằm yên đợi bên trong máy tính của Alice. Khi Alice sử dụng chìa khóa riêng để giải mã thư, con vi rút đó sẽ thức dậy và ghi lại chìa khóa đó.

Lần sau khi Alice nối mạng Internet, vi rút này sẽ lén gửi chìa khóa riêng của Alice cho Eve, nhờ đó cô ta có thể giải mã tất cả các bức thư được gửi tới cho Alice sau đó. Con ngựa Troy, một thủ đoạn phần mềm khác, trong đó Eve thiết kế một chương trình vận hành giống như một sản phẩm mã hóa chính cống, song thực sự lại đánh lừa người sử dụng.

Chẳng hạn, Alice nghĩ rằng cô đã tải về một bản sao đích thực của PGP, trong khi thực tế thì cô đã tải về một kiểu con ngựa thành Troy. Phiên bản trá hình này thoạt nhìn thì giống như chương trình PGP thật, song có chứa các lệnh để gửi bản sao văn bản thường của tất cả thư từ của Alice tới cho Eve.

Như Phil Zimmermann bình luận: _Bất kỳ ai cũng có thể sửa đổi mã nguồn và tạo ra một mô phỏng PGP vô hồn như người máy, trông giống như thật song lại thực hiện mệnh lệnh của những người chủ hiểm ác. Phiên bản dạng con ngựa thành Troy này của PGP có thể được lưu hành rộng rãi, và được xem như là của tôi. Thật là xảo quyệt! Bạn cần phải tìm mọi cách để có được bản PGP từ một nguồn đáng tin cậy, theo mọi nghĩa._

Một biến thể của con ngựa thành Troy, đó là một phần mềm mã hóa mới tinh tưởng như là an toàn, nhưng thực chất lại có chứa một _cửa sau,_ cho phép những người thiết kế ra nó giải mã được thư từ của tất cả mọi người.

Năm 1998, một báo cáo của Wayne Madsen cho thấy công ty mật mã Thụy sĩ Crypto AG đã lắp sẵn các cửa sau vào một số sản phẩm của nó, và cung cấp cho Chính phủ Hoa Kỳ chi tiết làm thế nào để tận dụng các cửa sau này.

Kết quả là Mỹ đã có thể đọc được thông tin của một số quốc gia. Năm 1991, những kẻ ám sát Shahpour Bakhtiar, nguyên thủ tướng Iran sống lưu vong, đã bị bắt là nhờ chặn bắt được và giải mã thành công các thư từ của Iran sử dụng thiết bị mã hóa của Crypto AG.

Mặc dù sự phân tích luồng thông tin, tấn công bằng các thiết bị bắt tín hiệu điện từ, vi rút và các con ngựa thành Troy đều là những kỹ thuật hữu dụng để thu thập thông tin, song các nhà giải mã hiểu rằng thành công thực sự của họ phải là tìm ra một cách để hóa giải được mật mã RSA, nền tảng của mã hóa hiện đại.

Mật mã RSA được sử dụng để bảo vệ những thông tin quan trọng nhất trong quân sự, ngoại giao, thương mại và tội phạm – đó mới chính là những thông tin mà các tổ chức thu thập thông tin tình báo muốn giải mã. Nếu định thách thức mã hóa RSA mạnh, thì các nhà giải mã sẽ phải làm được một đột phá quan trọng về lý thuyết hoặc công nghệ.

Một đột phá về lý thuyết sẽ phải là một phương cách mới về cơ bản để tìm ra chìa khóa riêng của Alice.

Chìa khóa riêng của Alice có chứa _p_ và _q,_ và chúng được tính ra bằng cách phân tích chìa khóa công khai, tức số _N,_ ra thừa số nguyên tố. Cách tiếp cận thông thường là kiểm tra các số nguyên tố, mỗi số một lần, để xem _N_ có chia hết cho nó hay không, song chúng ta biết rằng làm như vậy sẽ mất rất nhiều thời gian.

Các nhà giải mã đã cố gắng tìm kiếm một con đường tắt để phân tích ra thừa số, một phương pháp làm giảm một cách đáng kể số bước cần thiết để tìm ra _p_ và _q,_ song đến nay tất cả những nỗ lực đó đều kết thúc thất bại.

Các nhà toán học đã nghiên cứu về sự phân tích ra thừa số trong nhiều thế kỷ và kỹ thuật phân tích hiện đại cũng không tốt hơn bao nhiêu so với các kỹ thuật cổ đại. Thực tế, rất có thể là các định luật toán học không cho phép tồn tại một con đường tắt đáng kể đối với việc phân tích ra thừa số cũng nên.

image: https://nhavan.org/anh/van/mat-ma-luong-tu-04.jpg

Không có nhiều hy vọng có một đột phá về phương diện lý thuyết, các nhà giải mã buộc phải tìm kiếm một sự đổi mới về công nghệ. Nếu không có một cách rõ ràng để giảm được số bước cần thực hiện để phân tích ra thừa số thì các nhà giải mã cần phải có một công nghệ thực hiện các bước này một cách nhanh chóng hơn.

Các chíp silicon mỗi năm vẫn tiếp tục nhanh hơn, cứ 18 tháng tốc độ lại tăng khoảng gần gấp đôi, song như thế vẫn chưa đủ để có tác động thực sự đến tốc độ phân tích ra thừa số – các nhà giải mã cần một công nghệ nhanh hơn 1 tỉ lần so với các máy tính hiện tại.

Do vậy, các nhà giải mã đang hướng tới một dạng máy tính hoàn toàn mới, _máy tính lượng tử._ Nếu các nhà khoa học có thể chế tạo được một máy tính lượng tử thì nó sẽ thực hiện các tính toán với tốc độ cực lớn khiến cho các siêu máy tính hiện đại chỉ còn như một cái bàn tính vỡ.

Phần còn lại của mục này sẽ bàn về khái niệm máy tính lượng tử, và do đó cũng sẽ giới thiệu một số nguyên lý của vật lý lượng tử, mà đôi khi còn gọi là cơ học lượng tử.

Trước khi đi sâu hơn, xin vui lòng lưu ý một lời cảnh báo của Niels Bohr (1885 – 1962), một trong những cha đẻ của cơ học lượng tử: _Bất kỳ ai suy ngẫm về cơ học lượng tử mà không thấy choáng váng thì sẽ không hiểu được nó._ Nói cách khác, bạn hãy chuẩn bị để đón nhận một số ý tưởng khá kỳ quặc.

Để giải thích các nguyên lý của máy tính lượng tử, sẽ là hữu ích nếu ta quay trở lại cuối thế kỷ XVIII và thành quả của Thomas Young (1773 – 1829), một tài năng nhiều mặt của nước Anh, người đã có công đột phá đầu tiên trong việc giải mã các chữ tượng hình của người Ai Cập.

Là thành viên của trường Emmanuel College, Cambridge, Young thường dành những buổi chiều để thư giãn bên hồ vịt của trường. Vào một buổi chiều đặc biệt, – theo truyền thuyết kể lại, – ông chú ý thấy 2 chú vịt đang bơi lội tung tăng bên nhau.

Ông quan sát thấy rằng 2 con vịt để lại 2 vệt gợn sóng phía sau chúng, 2 gợn sóng tương tác và tạo nên một bức tranh kỳ lạ gồm những vết phẳng lặng và những vết dao động mạnh xen kẽ nhau.

Sở dĩ như vậy là vì, khi 2 sóng xòe ra phía sau 2 con vịt chồng chập lên nhau, nếu một đỉnh sóng của con vịt này chồng lên một hõm sóng của con vịt kia thì sẽ tạo nên một vệt nhỏ nước lặng yên, đỉnh và hõm đã triệt tiêu lẫn nhau.

Còn nếu 2 đỉnh hoặc 2 hõm đến cùng một chỗ đồng thời, thì kết quả sẽ là một đỉnh cao hơn hoặc một hõm sâu hơn. Ông đặc biệt thích thú vì các chú vịt gợi ông nhớ đến một thí nghiệm liên quan đến bản chất của ánh sáng mà ông đã thực hiện năm 1799.

Trong thí nghiệm trước đây của Young, ông đã chiếu ánh sáng qua một màn chắn, trên đó có 2 khe hở thẳng đứng và hẹp như trong hình ảnh minh họa a. Trên một màn ảnh đặt phía sau 2 khe, Young nghĩ là sẽ thấy 2 vạch sáng, hình chiếu của 2 khe.

Nhưng thay vì thế, ông lại thấy ánh sáng xòe ra từ 2 khe và tạo nên một hình ảnh gồm một số vạch sáng và tối xen kẽ nhau trên màn ảnh.

image: https://nhavan.org/anh/van/mat-ma-luong-tu-01.jpg

Hình ảnh các vạch sáng và tối trên màn lúc đó đã khiến ông bối rối song giờ đây ông tin rằng ông có thể giải thích được tất cả dựa trên những gì ông thấy trên hồ vịt.

Young bắt đầu bằng việc giả sử rằng ánh sáng là một dạng sóng. Nếu ánh sáng phát ra từ 2 khe hành xử như sóng thì nó cũng giống như các gợn sóng ở phía sau 2 chú vịt. Hơn nữa, các vạch sáng và tối trên màn ảnh được tạo bởi cùng những tương tác như đã làm cho sóng nước tạo nên các đỉnh cao hơn, các hõm sâu hơn và các vệt phẳng lặng.

Young đã hình dung ra ngay các điểm trên màn ảnh, ở đó một hõm sóng gặp một đỉnh sóng, chúng sẽ triệt tiêu lẫn nhau và tạo nên một vân tối, trong khi đó, tại những điểm trên màn ảnh mà 2 đỉnh – hoặc 2 hõm – sóng gặp nhau, chúng sẽ tăng cường lẫn nhau và là vân sáng như ta thấy trong hình ảnh minh họa b.

Như vậy các chú vịt đã giúp Young hiểu sâu hơn bản chất thực của ánh sáng, và cuối cùng ông đã cho công bố _Thuyết sóng ánh sáng,_ một trong những bài báo vật lý kinh điển của mọi thời đại.

Ngày nay, chúng ta đã biết rằng ánh sáng thực sự hành xử như một sóng, song chúng ta còn biết rằng nó cũng hành xử như một hạt. Việc ánh sáng ở dạng sóng hay dạng hạt còn tùy thuộc vào hoàn cảnh, và tình trạng nhập nhằng này của ánh sáng được gọi là lưỡng tính sóng–hạt của nó.

Chúng ta không cần bàn thêm về lưỡng tính này, ngoài việc nói thêm rằng vật lý học hiện đại cho rằng một tia sáng gồm vô số các hạt riêng lẻ, được gọi là phôtôn, nhưng các hạt này lại bộc lộ những tính chất giống như sóng.

Xem xét theo hướng này, chúng ta có thể diễn giải thí nghiệm của Young là do các phôtôn bay qua 2 khe, và sau đó tương tác với nhau ở phía sau màn chắn có 2 khe.

Cho đến đây, chưa có gì là kỳ lạ đặc biệt trong thí nghiệm của Young cả. Tuy nhiên, công nghệ hiện đại cho phép các nhà vật lý thực hiện lại thí nghiệm của Young, nhưng sử dụng một sợi tóc bóng đèn mờ đến mức nó chỉ phát ra các phôtôn ánh sáng riêng lẻ với tốc độ, chẳng hạn, một phôtôn trong một phút, và do đó mỗi lần chỉ có một phôtôn đi tới màn chắn có 2 khe.

Khi đó, thi thoảng lại có một phôtôn đi qua một trong 2 khe và đập vào màn ảnh. Mặc dù mắt ta không đủ nhạy để thấy được từng phôtôn riêng rẽ, song chúng có thể quan sát được bằng một máy dò đặc biệt, và trong nhiều giờ đồng hồ, chúng ta có thể xác lập được một bức tranh tổng thể về những chỗ mà các phôtôn đập vào màn ảnh.

Chỉ với một phôtôn mỗi lần đi qua các khe, chúng ta không nghĩ rằng sẽ lại nhìn thấy hình ảnh các vân như Young đã quan sát thấy, vì hiện tượng này dường như phụ thuộc vào 2 phôtôn đồng thời đi qua 2 khe và tương tác với nhau ở phía bên kia 2 khe.

Thay vì thế, chúng ta nghĩ là sẽ quan sát thấy 2 vạch sáng, đơn giản chỉ là hình chiếu của 2 khe trên màn ảnh. Tuy nhiên, vì một lý do kỳ lạ nào đó, ngay cả với các phôtôn đơn lẻ thì kết quả trên màn vẫn là hình ảnh các vân sáng và tối xen kẽ, như thể các phôtôn đã tương tác với nhau.

Kết quả kỳ lạ này thách thức lẽ phải thông thường. Không có cách nào lý giải được hiện tượng này thông qua các định luật của vật lý cổ điển, mà cụ thể là các định luật truyền thống mà chúng ta đã tìm ra để giải thích hành vi của các vật trong cuộc sống hằng ngày.

Vật lý học cổ điển có thể giải thích quỹ đạo của các hành tinh hay đường đi của một viên đạn, song không thể mô tả một cách đầy đủ thế giới của những vật thực sự bé như đường đi của một phôtôn. Để giải thích hiện tượng phôtôn, các nhà vật lý phải viện đến lý thuyết lượng tử, lý thuyết được dùng để mô tả hành vi của các vật ở cấp độ vi mô.

Tuy nhiên, ngay cả các nhà lý thuyết lượng tử cũng không thể nhất trí trong việc giải thích thí nghiệm này. Họ có xu hướng tách thành 2 phe đối lập nhau, mỗi phe có cách giải thích riêng của mình.

Phe thứ nhất thừa nhận một ý tưởng được gọi là _sự chồng chất._ Sự chồng chất bắt đầu bằng việc tuyên bố rằng chúng ta chỉ biết có 2 điều chắc chắn về phôtôn – đó là nó đi ra từ sợi tóc bóng đèn và đập vào màn hình. Mọi thứ khác đều hoàn toàn bí ẩn, kể cả việc các phôtôn đi qua khe bên trái hay khe bên phải.

Vì đường đi chính xác của phôtôn là không biết, những người đi theo thuyết chồng chất đưa ra một quan điểm kỳ lạ cho rằng bằng cách nào đó phôtôn đi qua cả 2 khe cùng lúc rồi sau đó nó tự ảnh hưởng đến chính mình và tạo nên hình ảnh các vân như quan sát được trên màn ảnh. Song làm sao cùng một lúc một phôtôn lại có thể đi qua được cả 2 khe?

Những người theo thuyết chồng chất lý luận như sau. Nếu chúng ta không biết một hạt làm gì, nó được phép làm đồng thời mọi thứ khả dĩ. Trong trường hợp của phôtôn, do không biết nó đi qua khe bên trái hay khe bên phải, nên chúng ta cứ giả sử rằng nó đi qua đồng thời cả 2 khe.

Mỗi khả năng được gọi là một _trạng thái,_ và vì phôtôn thực hiện đồng thời cả 2 khả năng nên nó được xem là một _trạng thái chồng chất._ Chúng ta biết rằng một phôtôn rời khỏi sợi dây tóc bóng đèn và chúng ta cũng biết rằng một phôtôn đập vào màn ảnh ở phía sau 2 khe, song trong khoảng giữa, bằng cách nào đó nó tách ra thành 2 _phôtôn ma_ đi qua cả 2 khe.

Thuyết chồng chất có vẻ như khá ngớ ngẩn, song ít nhất nó cũng giải thích được hình ảnh các vân tạo thành trong thí nghiệm Young được thực hiện với từng phôtôn riêng lẻ.

Để so sánh, quan điểm cổ điển kiểu cũ cho rằng phôtôn chỉ đi qua một trong 2 khe và chúng ta chỉ đơn giản không biết cụ thể là khe nào mà thôi – điều này có vẻ như dễ hiểu hơn nhiều so với quan điểm lượng tử, song không may nó lại không giải thích được kết quả quan sát.

Erwin Schrodinger, người đoạt giải Nobel về vật lý năm 1933, đã đặt ra một truyện ngụ ngôn có tên là _con mèo của Schrodinger,_ thường được sử dụng để giải thích khái niệm về sự chồng chất trạng thái. Hãy tưởng tượng một con mèo trong một cái hộp. Có 2 khả năng về trạng thái của con mèo, đó là chết hoặc sống.

Ban đầu chúng ta biết rằng con mèo nhất định phải ở một trạng thái cụ thể, vì chúng ta thấy nó còn sống. Lúc này, con mèo không ở trong một trạng thái chồng chất.

Sau đó, chúng ta đặt một lọ chất độc xianua vào bên trong hộp cùng với con mèo và đóng nắp hộp lại. Chúng ta giờ lâm vào tình trạng không biết gì nữa vì chúng ta không thấy cũng không đo đạc được trạng thái của con mèo.

Nó vẫn còn sống hay là nó đã giẫm lên lọ xianua và chết? Chúng ta có thể nói theo cách truyền thống là nó hoặc đã chết hoặc còn sống, nhưng chúng ta không biết cụ thể là nó rơi vào trạng thái nào. Tuy nhiên, thuyết lượng tử cho rằng con mèo đang ở tình trạng chồng chất của 2 trạng thái – nó vừa chết vừa sống, nghĩa là thỏa mãn mọi khả năng.

Sự chồng chất xuất hiện chỉ khi chúng ta không còn nhìn thấy một vật và đó là cách mô tả vật khi nó ở trong tình thế nhập nhằng không rõ ràng. Khi, cuối cùng, mở hộp ra, chúng ta thấy con mèo đã chết hoặc còn sống. Hành động nhìn vào con mèo buộc nó phải ở một trạng thái cụ thể và lúc đó trạng thái chồng chất cũng biến mất.

Đối với các bạn đọc cảm thấy không thoải mái với sự chồng chất, còn có một phe lượng tử thứ 2, ủng hộ cho một cách diễn giải khác về thí nghiệm của Young.

Không may là, quan điểm thứ 2 này cũng kỳ quặc không kém. _Cách giải thích đa vũ trụ_ tuyên bố rằng sau khi rời khỏi sợi tóc bóng đèn, phôtôn có 2 lựa chọn – hoặc đi qua khe bên trái hoặc đi qua khe bên phải – tại thời điểm đó vũ trụ tách thành 2 vũ trụ, trong một vũ trụ phôtôn đi qua khe bên trái, còn trong vũ trụ kia, phôtôn đi qua khe bên phải. 2 vũ trụ này bằng cách nào đó tương tác với nhau, tạo ra hình ảnh các vân giao thoa.

Những người theo cách giải thích đa vũ trụ tin rằng cứ mỗi khi một vật có khả năng rơi vào một trong nhiều trạng thái tiềm năng, thì vũ trụ lại tách ra thành nhiều vũ trụ, vì vậy mà mỗi khả năng đều được thỏa mãn ở một vụ trụ khác nhau. Sự sinh sôi vũ trụ như vậy được gọi là _đa vũ trụ._

Dù chúng ta có chấp nhận sự chồng chất hay cách giải thích đa vũ trụ, thì thuyết lượng tử vẫn là một khoa học khó hiểu. Tuy nhiên, nó đã chứng tỏ mình là một lý thuyết khoa học thực tiễn và thành công nhất từ trước đến nay. Ngoài khả năng giải thích được kết quả thí nghiệm của Young, thuyết lượng tử còn giải thích thành công nhiều hiện tượng khác.

Chỉ thuyết lượng tử mới cho phép các nhà vật lý tính toán được những hậu quả của các phản ứng hạt nhân trong các nhà máy điện nguyên tử; chỉ thuyết lượng tử mới có thể giải thích được những điều kỳ lạ của ADN; chỉ thuyết lượng tử mới giải thích được mặt trời chiếu sáng như thế nào; và chỉ thuyết lượng tử mới có thể được sử dụng để thiết kế các đầu đọc laser để đọc các đĩa CD trong máy nghe nhạc của bạn. Vì vậy, dù muốn hay không, chúng ta vẫn đang sống trong một thế giới lượng tử.

Trong tất cả các hệ quả của lý thuyết lượng tử, thì hệ quả quan trọng nhất về mặt công nghệ chính là máy tính lượng tử. Cùng với việc phá hủy độ an toàn của tất cả các mật mã hiện đại, máy tính lượng tử còn mở ra một kỷ nguyên mới về sức mạnh máy tính.

Một trong những nhà tiên phong trong lĩnh vực máy tính lượng tử là nhà vật lý người Anh, David Deutsche, người bắt đầu làm việc với khái niệm này vào năm 1984, khi ông tham dự một cuộc hội thảo về lý thuyết tính toán.

Trong khi nghe một diễn giả tại hội thảo, Deutsch đã chợt phát hiện ra một điều mà trước đây không để ý tới.

Trước đây người ta ngầm giả định rằng tất cả các máy tính đều thực sự vận hành theo các định luật của vật lý cổ điển, song Deutsch tin chắc rằng các máy tính phải tuân theo các định luật của vật lý lượng tử, vì các định luật lượng tử là cơ bản hơn.

Các máy tính thông thường vận hành ở cấp độ tương đối vĩ mô, cấp độ mà ở đó, các định luật lượng tử và định luật cổ điển là hầu như không thể phân biệt được. Vì vậy sẽ không thành vấn đề khi các nhà khoa học nói chung suy nghĩ về các máy tính thông thường thông qua vật lý học cổ điển.

Tuy nhiên, ở cấp độ vi mô, 2 hệ thống quy luật là hoàn toàn khác nhau, và ở cấp độ này chỉ các định luật của vật lý học lượng tử mới là chính xác. Ở cấp độ vi mô, các định luật lượng tử bộc lộ những điều kỳ quặc thực sự của chúng và một máy tính được tạo dựng để tận dụng những quy luật này sẽ hành xử theo một cách hoàn toàn khác.

Sau cuộc hội thảo, Deutsch trở về nhà và bắt đầu viết lại lý thuyết về máy tính dưới ánh sáng của cơ học lượng tử.

Trong một bài báo công bố năm 1985, ông đã mô tả hệ máy tính lượng tử của mình vận hành theo các định luật của vật lý học lượng tử. Đặc biệt là ông đã giải thích máy tính lượng tử của ông khác với một máy tính thông thường như thế nào.

Hãy tưởng tượng rằng bạn có 2 phiên bản của một vấn đề. Để trả lời cả 2 bằng máy tính thông thường, bạn sẽ phải đưa vào phiên bản thứ nhất và đợi câu trả lời, sau đó mới đưa vào phiên bản thứ 2 và đợi trả lời.

Nói cách khác, một máy tính thông thường chỉ có thể xử lý một vấn đề một lần và nếu có một số vấn đề thì nó phải xử lý chúng một cách lần lượt.

Tuy nhiên, với một máy tính lượng tử, 2 vấn đề có thể được tổ hợp lại thành một chồng chất của 2 trạng thái và nhập đồng thời vào máy tính – tự máy tính sẽ đưa vào một chồng chất của 2 trạng thái, mỗi trạng thái cho một vấn đề.

Hoặc, theo cách diễn giải nhiều vũ trụ, thì máy sẽ đi vào 2 vũ trụ khác nhau và trả lời mỗi phiên bản của một vấn đề trong mỗi vũ trụ khác nhau. Bất chấp cách giải thích là như thế nào, máy tính lượng tử có thể xử lý 2 vấn đề cùng một lúc bằng việc tận dụng các định luật của vật lý học lượng tử.

Để có một ý niệm nào đó về sức mạnh của máy tính lượng tử, chúng ta có thể so sánh việc vận hành của nó với máy tính truyền thống bằng cách xem điều gì sẽ xảy ra nếu mỗi máy được sử dụng để giải quyết một vấn đề cụ thể.

Chẳng hạn, 2 loại máy tính được dùng để giải quyết bài toán tìm một số mà bình phương và lập phương của nó chứa tất cả các chữ số từ 0 đến 9 một lần và chỉ một lần.

Nếu chúng ta thử số 19, ta có 192 = 361 và 193 = 6,859. Số 19 không phù hợp với yêu cầu vì bình phương và lập phương của nó chỉ chứa các chữ số 1, 3, 5, 6, 8, 9, tức là thiếu các số 0, 2, 4, 7 và số 6 bị lặp lại 2 lần.

Để giải bài toán này với máy tính thường, người sử dụng sẽ phải chấp nhận thực hiện theo cách sau. Người thực hiện nạp số 1 vào và sau đó để máy tính kiểm tra. Khi máy tính hoàn tất việc tính toán cần thiết, nó sẽ thông báo là số đó có thỏa mãn tiêu chí đặt ra hay không.

Số 1 không thỏa mãn, vì vậy, người sử dụng lại nạp vào số 2 và đợi máy tính tính ra một kết quả khác và cứ tiếp tục như vậy, cho đến khi cuối cùng con số thích hợp được tìm thấy. Kết quả là số 69, vì 692 = 4,761 và 693 = 328,509, và các số này thực sự chứa đủ 10 chữ số, mỗi chữ số xuất hiện một lần và chỉ một lần.

Trong thực tế, số 69 là số duy nhất thỏa mãn điều kiện này. Rõ ràng là quá trình này rất mất thời gian, vì máy tính thường chỉ kiểm tra được mỗi lần một số. Nếu máy tính phải mất 1 giây để kiểm tra một số thì nó phải mất 69 giây để tìm ra kết quả. Ngược lại, một máy tính lượng tử sẽ tìm ra đáp số chỉ trong 1 giây.

Người sử dụng bắt đầu bằng việc biểu thị các số theo một cách đặc biệt để tận dụng sức mạnh của máy tính lượng tử. Một cách để biểu diễn các con số là dưới dạng các hạt quay – nhiều hạt cơ bản vốn dĩ xoay tròn, chúng có thể quay theo hướng đông hoặc hướng tây, giống như quả bóng rổ quay trên đầu ngón tay.

Khi một hạt quay về phía đông, nó biểu diễn số _1,_ và khi nó quay về hướng tây, nó biểu diễn số _0._ Vì vậy, một chuỗi các hạt quay biểu diễn một chuỗi các số _1_ và _0_ hay là một số nhị phân.

Chẳng hạn, 7 hạt, quay hướng đông, đông, tây, đông, tây, tây, tây tương ứng, biểu diễn số nhị phân _1101000,_ tương đương với số thập phân 104. Dựa trên sự quay của chúng, một tổ hợp của 7 hạt quay có thể biểu diễn một số bất kỳ từ 0 đến 127.

Với một máy tính thường, người sử dụng sẽ phải nạp vào từng chuỗi riêng lẻ, chẳng hạn như tây, tây, tây, tây, tây, tây, đông, biểu diễn số _0000001,_ đây đơn giản là số thập phân 1. Người vận hành sau đó sẽ phải đợi máy tính kiểm tra xem số này có phù hợp với điều kiện ban đầu hay không.

Sau đó người sử dụng sẽ nạp tiếp số _0000010,_ là một chuỗi các hạt quay biểu diễn số 2 và cứ tiếp tục như vậy. Như trước, các số sẽ phải được nạp vào mỗi lần một số, mà chúng ta đã biết là rất tốn thời gian.

Tuy nhiên, nếu làm việc với một máy tính lượng tử, người sử dụng sẽ có một cách nạp số khác nhanh hơn nhiều. Vì mỗi hạt là cơ bản nên nó tuân theo các định luật của vật lý học lượng tử.

Vì vậy, khi một hạt không quan sát được thì nó có thể ở vào tình trạng chồng chất của các trạng thái, tức là nó quay đồng thời theo cả 2 hướng, và vì vậy biểu thị cả số _0_ và _1_ cùng một lúc.

Một cách khác, chúng ta có thể cho rằng các hạt đi vào 2 vũ trụ khác nhau: Trong một vũ trụ nó quay theo hướng đông và biểu thị cho số _1_ trong khi ở vũ trụ kia, nó quay theo hướng tây và biểu thị cho số _0._

Sự chồng chất đạt được bằng cách sau. Hãy tưởng tượng là chúng ta có thể quan sát được một trong các hạt và nó quay theo hướng tây. Để thay đổi chiều quay của nó, chúng ta sẽ phải cung cấp một xung năng lượng đủ mạnh để kích cho hạt đó quay theo hướng đông.

Nếu chúng ta cung cấp một xung yếu, thì khi chúng ta may mắn, hạt sẽ thay đổi chiều quay của nó, và khi chúng ta không may, hạt sẽ vẫn tiếp tục quay theo hướng tây. Cho đến đây, hạt đã được quan sát rõ ràng và chúng ta có thể theo dõi quá trình quay của nó.

Tuy nhiên, nếu hạt đang quay theo hướng tây và được đặt vào trong hộp, ngoài tầm quan sát của chúng ta, và nó được cung cấp một xung năng lượng yếu, thì chúng ta không biết được chiều quay của nó có thay đổi hay không.

Nghĩa là hạt ở tình trạng chồng chất của sự quay theo hướng đông và quay theo hướng tây, giống như con mèo ở tình trạng chồng chất của chết và sống. Bằng cách lấy 7 hạt quay theo hướng tây, đặt chúng vào trong hộp và cung cấp một xung năng lượng yếu cho mỗi hạt, thì cả 7 hạt sẽ đều ở tình trạng chồng chất.

Với cả 7 hạt ở tình trạng chồng chất, chúng sẽ biểu diễn được mọi tổ hợp khả dĩ của sự quay theo hướng đông và tây. 7 hạt đồng thời biểu diễn 128 trạng thái, hay 128 số khác nhau.

Người sử dụng nhập 7 hạt, trong khi chúng vẫn đang ở tình trạng chồng chất, vào máy tính lượng tử và nó sau đó sẽ thực hiện việc tính toán của mình như thể nó đang kiểm tra đồng thời tất cả 128 số. Sau 1 giây, máy tính đưa ra kết quả là số 69, thỏa mãn điều kiện yêu cầu. Người sử dụng lấy 128 phép tính làm giá của một phép tính.

Máy tính lượng tử thách thức sự hiểu biết thông thường. Bỏ qua chi tiết đã diễn ra trong 1 giây, máy tính lượng tử có thể được xem xét theo 2 cách khác nhau, phụ thuộc vào cách giải thích nào của cơ học lượng tử mà bạn thích hơn.

Một số nhà vật lý coi máy tính lượng tử như là một thực thể duy nhất thực hiện được sự tính toán đồng thời với 128 số. Quan điểm khác coi nó là 128 thực thể, mỗi thực thể là một vũ trụ riêng biệt, mỗi thực thể thực hiện chỉ một phép tính. Tính toán lượng tử là công nghệ của _vùng tranh tối tranh sáng._

Khi máy tính truyền thống thường vận hành trên các xâu gồm các số _1_ và số _0,_ các số _1_ và các số _0_ được gọi là các _bit,_ viết tắt của _binary digit_ – số nhị phân.

??n v? th?ng tin l??ng t? ???c g?i l? _qubit._ Kh?c v?i bit c? ?i?n, m?t qubit c? th? ? tr?ng th?i ch?ng ch?p c?a 2 tr?ng th?i c? s?. S? kh?c bi?t c?ng r? khi ta x?t h? g?m nhi?u qubit.

Với 250 hạt quay, hay 250 qubit, nó có thể biểu thị cho 1075 tổ hợp, nhiều hơn số nguyên tử trong vũ trụ. Nếu có thể đạt được sự chồng chất thích hợp với 250 hạt, thì máy tính lượng tử có thể thực hiện đồng thời 1075 phép tính, chỉ trong vòng 1 giây.

Việc khai thác các hiệu ứng lượng tử có thể dẫn đến máy tính lượng tử với sức mạnh không thể tưởng tượng nổi. Không may là khi Deutsch sáng tạo ra hệ máy tính lượng tử của mình vào giữa những năm 1980, không một ai biết làm thế nào để chế tạo được một máy tính như thế trong thực tế.

Chẳng hạn, các nhà khoa học không thể thực sự chế tạo ra bất cứ thứ gì có thể tính toán với các hạt quay ở tình trạng chồng chất trạng thái. Một trong những rào cản lớn nhất là vẫn duy trì sự chồng chất các trạng thái trong suốt quá trình tính toán.

Một tình trạng chồng chất tồn tại chỉ khi nó không được quan sát, song quan sát theo nghĩa chung nhất bao gồm bất kỳ một sự tương tác nào với bất kỳ thứ gì ở bên ngoài đối với tình trạng chồng chất đó.

Một nguyên tử riêng lẻ lang thang tương tác với một trong các hạt quay sẽ khiến cho sự chồng chất rơi vào một trạng thái và làm cho việc tính toán lượng tử hoàn toàn thất bại.

Một vấn đề khác là các nhà khoa học không tìm ra cách nào để lập trình cho một máy tính lượng tử, và vì vậy không biết chắc chắn nó có thể thực hiện những loại tính toán nào. Tuy nhiên, vào năm 1994, Peter Shor của Phòng Thí nghiệm AT&T Bell ở New Jersey đã thành công trong việc xác định một chương trình hữu dụng cho máy tính lượng tử.

Một tin tức quan trọng đối với các nhà giải mã đó là chương trình của Shor đã vạch ra một chuỗi các bước mà một máy tính lượng tử cần thực hiện để phân tích một số cực lớn ra thừa số – đó chính là điều cần thiết để hóa giải mật mã RSA.

Khi Martin Gardner đưa ra câu đố về RSA trên tờ _Scientific American,_ 600 máy tính đã phải làm việc cật lực trong vài tháng mới phân tích được một số gồm 129 chữ số ra thừa số nguyên tố.

Để so sánh, chương trình của Shor có thể phân tích ra thừa số một số lớn hơn một triệu lần, nhưng trong thời gian chỉ bằng 1 phần triệu. Không may là Shor không thể thực thi chương trình phân tích ra thừa số của mình, vì vẫn chưa có máy tính lượng tử.

Sau đó, vào năm 1996, Lov Grover, cũng tại Phòng thí nghiệm Bell, đã khám phá ra một chương trình rất mạnh khác. Chương trình của Grover là một cách tìm kiếm một danh sách với tốc độ cực cao, nó xem ra không có gì thú vị đặc biệt nếu bạn không biết rằng đó chính xác là điều cần có để giải mật mã DES.

Để phá vỡ một mật mã DES thì cần tìm kiếm một danh sách tất cả các chìa khóa mã tiềm năng để tìm ra chìa khóa mã đúng.

Nếu một máy tính thông thường có thể kiểm tra 1.000.000 chìa khóa mã trong một giây thì nó phải mất 1.000 năm để phá vỡ nổi mật mã DES, trong khi một máy tính lượng tử sử dụng chương trình của Grover có thể tìm thấy chìa khóa mã trong vòng chưa đến 4 phút.

Hoàn toàn tình cờ khi 2 chương trình máy tính lượng tử đầu tiên được phát minh lại chính là điều mà các nhà giải mã hiện đặt lên hàng đầu danh sách những điều mơ ước của họ.

Mặc dù chương trình của Shor và Grover đã tạo nên niềm lạc quan vô cùng to lớn trong các nhà giải mã, song vẫn còn sự thất vọng lớn vì vẫn chưa có một máy tính lượng tử thực sự để có thể chạy được các chương trình này.

Không có gì ngạc nhiên khi mà tiềm năng của thứ vũ khí tối thượng trong công nghệ giải mã lại gợi sự thèm muốn của các tổ chức như Cơ quan các Dự án Nghiên cứu Quốc phòng Tiên tiến – DARPA – và Phòng thí nghiệm quốc gia Los Alamos, những tổ chức đang cố gắng một cách độc lập nhằm chế tạo được những thiết bị có thể xử lý các qubit tương tự như chíp silicon xử lý các bit.

Mặc dù một số thành quả gần đây đã khích lệ tinh thần các nhà nghiên cứu rất nhiều, song công bằng mà nói thì công nghệ vẫn còn rất sơ khai.

Năm 1998, Serge Haroche của trường Đại học Paris VI đã đặt những điều phóng đại, cường điệu xung quanh những thành quả đó vào đúng vị trí khi ông bác bỏ những tuyên bố cho rằng máy tính lượng tử thực sự sẽ đạt được trong vài năm tới.

Ông nói điều này chẳng khác gì việc cần mẫn lắp ráp lớp thứ nhất của một ngôi nhà bằng những quân bài rồi sau đó khuếch khoác rằng lắp tiếp 15.000 lớp nữa chỉ đơn giản là vấn đề thủ tục.

Chỉ có thời gian mới trả lời được là liệu các vấn đề chế tạo một máy tính lượng tử có thể vượt qua được hay không và nếu được thì khi nào.

Vì vậy trong khi chờ đợi, chúng ta chỉ có thể suy luận về những ảnh hưởng của nó đối với thế giới của khoa học mật mã. Kể từ những năm 1970, các nhà tạo mã rõ ràng đã vượt lên trong cuộc đua với các nhà giải mã, nhờ những mật mã như DES và RSA.

Các loại mật mã này đúng là một nguồn quý báu, vì chúng hoàn toàn đáng tin cậy để mã hóa thư điện tử và bảo vệ bí mật riêng tư của chúng ta. Tương tự, khi bước vào thế kỷ XXI, ngày càng nhiều hoạt động thương mại được thực hiện trên Internet, và thị trường điện tử sẽ phải dựa vào các mật mã mạnh để bảo vệ và xác nhận các giao dịch tài chính.

Khi thông tin trở thành hàng hóa có giá trị nhất trên thế giới, vận mệnh về kinh tế, chính trị và quân sự của các quốc gia sẽ phụ thuộc vào sức mạnh của mật mã.

Do vậy, việc phát triển một máy tính lượng tử vận hành một cách đầy đủ sẽ gây nguy hiểm cho bí mật cá nhân, làm phương hại đến thương mại điện tử và phá hỏng khái niệm an ninh quốc gia. Một máy tính lượng tử sẽ hủy hoại sự ổn định của thế giới.

Quốc gia nào đạt đến đó trước tiên sẽ có khả năng kiểm soát được thông tin liên lạc của mọi công dân nước mình, đọc được ý nghĩ của mọi đối thủ về thương mại và nghe được mọi kế hoạch của kẻ thù.

Mặc dù vẫn còn đang trong giai đoạn phôi thai, song tính toán lượng tử đang đặt ra mối đe dọa tiềm tàng đối với cá nhân, với kinh doanh quốc tế và với an ninh toàn cầu.

## Phân phối khóa lượng tử và giới hạn của thiết bị thực

Hãy trở lại với Alice và Bob. Họ muốn có chung một chiếc chìa khóa trước khi gửi bức thư đầu tiên. Nếu hai người chưa từng gặp nhau, làm sao biết được liệu có ai khác cũng đã nhìn thấy chiếc chìa khóa ấy? Một ý tưởng về tiền giấy đã đưa các nhà vật lý đến với câu hỏi tưởng như chẳng liên quan này.

Câu chuyện về mật mã lượng tử bắt đầu từ một ý tưởng kỳ lạ được đưa ra vào cuối những năm 1960 bởi Stephen Wiesner, lúc đó là nghiên cứu sinh tại Đại học Columbia. Thật đáng buồn là Wiesner đã không may phát minh ra một ý tưởng đi trước thời đại đến mức chẳng ai ngó ngàng đến một cách nghiêm túc.

Ông vẫn còn nhớ phản ứng của những người đi trước: _Tôi không nhận được sự ủng hộ nào từ người hướng dẫn luận án – ông ấy hoàn toàn không để ý gì đến nó hết. Tôi cũng trình bày với một số người khác, nhưng tất cả họ đều có vẻ mặt lạ lùng, rồi quay trở lại với công việc mà họ đang làm._ Wiesner đã đưa ra khái niệm kỳ quặc là tiền lượng tử, với lợi ích rất lớn, đó là ngăn chặn được nạn tiền giả.

Tiền lượng tử của Wiesner chủ yếu dựa trên vật lý về phôtôn. Khi một phôtôn chuyển động qua không gian, nó dao động, như minh họa trong hình ảnh minh họa a. Cả 4 phôtôn đều chuyển động theo cùng một hướng, song góc dao động trong 4 trường hợp là khác nhau.

Góc dao động được gọi là phân cực của phôtôn và bóng đèn tạo ra các phôtôn với đủ loại phân cực, tức là một số phôtôn dao động lên xuống, một số từ bên này qua bên kia, số khác theo mọi góc trung gian. Để đơn giản hóa vấn đề, chúng ta giả sử rằng các phôtôn có 4 phân cực khả dĩ được ký hiệu là.

Bằng cách đặt một tấm lọc gọi là Polaroid – kính phân cực – trên đường đi của phôtôn, ta có thể chắc chắn rằng tia sáng ló ra sau Polaroid có chứa các phôtôn dao động chỉ theo một hướng nhất định; nói cách khác, tất cả các phôtôn này đều có cùng phân cực.

Trên một phương diện nào đó, chúng ta có thể coi Polaroid như là một lưới sắt và các phôtôn như là các que diêm được ném một cách ngẫu nhiên vào lưới sắt đó. Các que diêm sẽ chỉ lọt qua lưới sắt khi chúng tới dưới một góc đúng.

Bất kỳ phôtôn nào phân cực cùng hướng với tấm Polaroid sẽ tự động đi qua nó mà không thay đổi, còn những phôtôn nào phân cực vuông góc với tấm lọc sẽ bị chặn lại.

Không may là sự tương tự với que diêm không còn nữa khi ta xét đến các phôtôn phân cực chéo khi tiến đến gần một tấm Polaroid thẳng đứng.

Mặc dù các que diêm có hướng chéo sẽ bị chặn lại bởi một lưới sắt thẳng đứng, song lại thực sự không đúng với các phôtôn phân cực chéo tiến đến một tấm Polaroid thẳng đứng. Thực tế, các phôtôn phân cực chéo ở trong một tình huống nhoè lượng tử khi phía trước là tấm Polaroid thẳng đứng.

Điều thực sự xảy ra là một nửa trong số chúng bị chặn lại một cách ngẫu nhiên, và nửa còn lại thì đi qua, và số đi qua đó sẽ đổi hướng dao động theo chiều thẳng đứng.

Hình ảnh minh họa b cho thấy 8 phôtôn tiến đến một tấm Polaroid thẳng đứng, còn hình ảnh minh họa c cho thấy chỉ có 4 phôtôn lọt qua. Tất cả các phôtôn phân cực thẳng đứng đều đi qua, tất cả các phôtôn phân cực ngang bị chặn lại và một nửa số phôtôn phân cực chéo lọt qua.

Chính khả năng chặn lại một số phôtôn nhất định này đã giải thích sự hoạt động của các kính râm Polaroid. Thực tế, bạn có thể chứng minh tác dụng của tấm lọc Polaroid bằng cách thí nghiệm với một cặp kính râm này.

Trước hết, hãy tháo ra một mắt kính và nhắm mắt này lại để bạn chỉ nhìn bằng mắt kia qua mắt kính còn lại. Không có gì ngạc nhiên là xung quanh trông tối sầm lại vì mắt kính chặn lại rất nhiều phôtôn lẽ ra phải đi vào mắt bạn. Lúc này, tất cả các phôtôn đi vào mắt bạn đều có cùng phân cực.

Sau đó, lấy mắt kính đã tháo ra đặt phía trước mắt kính bạn đang đeo rồi xoay từ từ. Tại một vị trí trong quá trình quay này, mắt kính di động không ảnh hưởng tới lượng ánh sáng đi vào mắt bạn vì sự định hướng của nó trùng với sự định hướng của mắt kính cố định – tất cả các phôtôn đi qua mắt kính di động cũng sẽ đi qua mắt kính cố định. Nếu giờ bạn quay mắt kính di động đi 90°, tất cả sẽ biến thành màu đen.

Ở vị trí này, sự phân cực của mắt kính di động vuông góc với phân cực của mắt kính cố định, nên bất kỳ phôtôn nào qua được mắt kính di động đều bị chặn lại bởi mắt kính cố định.

Nếu bạn quay 45°, bạn sẽ đạt đến trạng thái trung gian, trong đó các mắt kính phần nào đó không thẳng hàng với nhau và một nửa phôtôn đi qua mắt kính di động sẽ đi qua mắt kính cố định.

Wiesner đã dự định sử dụng sự phân cực của các phôtôn để chế tạo những tờ giấy bạc dollar không bao giờ bị làm giả. Ý tưởng của ông là các tờ giấy bạc dollar sẽ chứa trong nó 20 bẫy ánh sáng, tức là những thiết bị bé xíu có khả năng bắt và giữ lại các phôtôn.

Ông khuyến nghị các ngân hàng sử dụng 4 tấm lọc Polaroid với 4 định hướng khác nhau để chứa 20 bẫy ánh sáng với một chuỗi 20 phôtôn phân cực, mỗi đồng giấy bạc sử dụng một chuỗi khác nhau.

image: https://nhavan.org/anh/van/mat-ma-luong-tu-02.jpg

Ví dụ, trong hình ảnh minh họa là một tờ giấy bạc 1 dollar với chuỗi phân cực. Mặc dù các phân cực được thể hiện tường minh trong hình ảnh minh họa, song trên thực tế ta không thể nhìn thấy chúng bằng mắt thường.

Mỗi tờ giấy bạc cũng vẫn có số sêri như thường lệ, là B2801695E đối với tờ 1 dollar trong hình. Ngân hàng phát hành có thể xác nhận đồng dollar theo chuỗi phân cực và số sêri của nó, và giữ danh sách gốc toàn bộ số sêri và chuỗi phân cực tương ứng.

Một kẻ làm tiền giả giờ đây phải đối mặt với một vấn đề – đó là hắn không đơn giản làm giả đồng dollar với số sêri tùy ý và chuỗi phân cực ngẫu nhiên trong các bẫy ánh sáng, vì cặp đặc tính này sẽ không có trong danh sách gốc của ngân hàng và ngân hàng sẽ phát hiện ra ngay đồng dollar đó là giả.

Để việc làm giả có hiệu quả, kẻ làm tiền giả phải sử dụng một tờ tiền thật để làm mẫu, bằng cách nào đó tính toán được 20 phân cực của nó rồi sau đó làm một đồng dollar y hệt, sao chép toàn bộ số sêri và đặt các bẫy ánh sáng một cách phù hợp.

Tuy nhiên, việc đo các phân cực của phôtôn là một nhiệm vụ cực kỳ tinh xảo, và nếu kẻ làm giả không đo được một cách chính xác thì hắn không thể hy vọng làm được một tờ y hệt như thật.

Để hiểu được việc đo phân cực của các phôtôn khó khăn như thế nào, chúng ta cần xét xem sẽ phải xoay xở như thế nào để thực hiện một phép đo như vậy. Chỉ có một cách duy nhất để biết được điều gì đó về phân cực của các phôtôn, đó là sử dụng một tấm lọc Polaroid.

Để đo phân cực của phôtôn trong một bẫy ánh sáng nhất định, kẻ làm giả lựa chọn một tấm Polaroid và định hướng nó theo một phương nhất định, chẳng hạn như thẳng đứng.

Nếu phôtôn đi ra từ bẫy ánh sáng cũng phân cực thẳng đứng thì nó sẽ đi qua tấm Polaroid và kẻ làm giả giả định một cách chính xác rằng nó là một phôtôn phân cực thẳng đứng. Nếu phôtôn đi ra có phân cực nằm ngang thì nó sẽ không qua tấm polaroid thẳng đứng và kẻ làm tiền giả biết được phôtôn đó phân cực ngang.

Tuy nhiên, nếu phôtôn đi ra phân cực chéo, nó có thể hoặc không thể đi qua tấm lọc, và dù là trường hợp nào thì kẻ làm tiền giả cũng không thể xác định được bản chất thật của nó.

Một phôtôn như vậy có thể đi qua tấm lọc Polaroid thẳng đứng, trong trường hợp đó kẻ làm giả lại giả định sai rằng đó là một phôtôn phân cực thẳng đứng, hoặc cũng phôtôn đó nhưng không đi qua tấm lọc, thì hắn lại tưởng nhầm đấy là phôtôn phân cực ngang.

Có một cách khác, nếu kẻ làm giả lựa chọn đo phôtôn trong một bẫy ánh sáng khác bằng cách đặt tấm lọc nằm chéo thì có thể xác định đúng các phôtôn phân cực chéo, song lại sai khi xác định các phôtôn phân cực ngang hoặc thẳng đứng.

Vấn đề của kẻ làm tiền giả là hắn phải sử dụng sự định hướng đúng của tấm lọc Polaroid để xác định phân cực của các phôtôn, song lại không biết hướng nào là đúng vì hắn không biết phân cực của các phôtôn.

Tình huống `catch-22` này là một bộ phận cố hữu của vật lý học phôtôn. Hãy tưởng tượng rằng kẻ làm giả tiền lựa chọn sự định hướng tấm lọc theo một phương để đo phôtôn đi ra từ bẫy ánh sáng thứ 2, và phôtôn không đi qua tấm lọc.

Từ đó hắn biết chắc rằng phân cực của phôtôn đó không phải là phương của tấm lọc, vì phôtôn có phân cực này nhất thiết sẽ phải đi qua. Tuy nhiên, hắn lại không thể biết chắc phôtôn đó có phân cực theo hướng nào khác hay không, vì các phôtôn có phân cực khác phương của tấm lọc cũng đều có xác suất 50% bị chặn lại.

Sự khó khăn trong việc đo phôtôn là một khía cạnh của nguyên lý bất định, được nhà vật lý Đức Werner Heisenberg (1901 – 1976) đưa ra vào những năm 1920. Ông đã dịch một mệnh đề có tính kỹ thuật cao thành một phát biểu đơn giản như sau: _Về nguyên tắc, chúng ta _không thể_ biết hiện tại với đầy đủ mọi chi tiết của nó._ Điều này không có nghĩa là chúng ta không thể biết mọi thứ vì chúng ta không có đủ thiết bị đo hay vì thiết bị của chúng ta được thiết kế tồi.

Mà theo Heisenberg, thì về mặt logic, không thể đo được mọi khía cạnh của một vật cụ thể một cách tuyệt đối chính xác. Trong trường hợp cụ thể đang xét, chúng ta không thể đo được mọi khía cạnh của các phôtôn trong các bẫy ánh sáng một cách tuyệt đối chính xác. Nguyên lý bất định là một hệ quả kỳ quặc khác của lý thuyết lượng tử.

Tiền lượng tử của Wiesner dựa trên thực tế việc làm giả là một quá trình gồm 2 bước: Thứ nhất là kẻ làm giả cần phải đo đạc tờ giấy bạc mẫu một cách chính xác, và sau đó hắn phải sao chép giống y hệt.

Bằng việc đưa các phôtôn vào thiết kế của đồng bạc dollar, Wiesner làm cho đồng tiền không thể đo đạc được một cách chính xác và vì vậy tạo nên một rào cản đối với việc làm giả.

Một kẻ làm tiền giả ngây thơ có thể nghĩ rằng nếu mình không thể đo được phân cực của các phôtôn trong các bẫy ánh sáng thì ngân hàng cũng không thể. Hắn có thể thử sản xuất các đồng dollar bằng cách cho vào các bẫy ánh sáng một chuỗi các phân cực tùy ý. Tuy nhiên, ngân hàng vẫn có thể xác định được đồng dollar nào là thật.

Ngân hàng nhìn vào số sêri, sau đó tra cứu danh sách mật của mình để xem phôtôn nào trong mỗi bẫy ánh sáng. Vì ngân hàng đã biết trước phân cực nào ở trong mỗi bẫy ánh sáng nên nó có thể đặt đúng hướng tấm Polaroid để thực hiện phép đo một cách chính xác.

Nếu tờ giấy bạc là giả, các phân cực tùy tiện của kẻ làm giả sẽ dẫn đến phép đo không đúng và tờ bạc giả sẽ bị loại ra.

Chẳng hạn, nếu ngân hàng sử dụng một tấm lọc có định hướngđể đo phôtôn có hướng dao động, song lại thấy tấm lọc chặn phôtôn lại, chứng tỏ kẻ làm giả đã đặt sai phôtôn vào bẫy. Tuy nhiên, nếu tờ giấy bạc hóa ra là thật thì ngân hàng sẽ đặt lại vào các bẫy ánh sáng các phôtôn thích hợp rồi đưa trở lại lưu thông.

Tóm lại, một kẻ làm tiền giả không thể đo được phân cực trong một tờ bạc thật vì hắn không biết loại phôtôn nào trong mỗi bẫy ánh sáng và vì vậy không thể biết hướng đặt tấm Polaroid để đo đạc nó một cách chính xác.

Trái lại, ngân hàng có thể kiểm tra các phân cực trong một tờ bạc thật vì ban đầu chính họ đã lựa chọn phân cực và vì vậy biết đặt hướng tấm Polaroid như thế nào.

Tiền lượng tử là một ý tưởng tuyệt vời. Nhưng nó cũng hoàn toàn phi thực tế. Điểm đầu tiên là các kỹ sư vẫn chưa phát minh ra công nghệ để giữ các phôtôn ở một trạng thái phân cực nhất định trong một thời gian dài.

Ngay cả nếu công nghệ đó thực sự tồn tại đi nữa thì cũng sẽ rất tốn kém để thực hiện được điều đó. Có thể sẽ phải chi 1 triệu dollar để bảo vệ cho đồng bạc 1 dollar.

Mặc dù là phi thực tế song tiền lượng tử đã vận dụng lý thuyết lượng tử theo một cách rất hấp dẫn và giàu trí tưởng tượng nên dù không được sự ủng hộ của người hướng dẫn, Wiesner vẫn gửi một bài báo tới một tạp chí khoa học.

Nhưng nó đã bị từ chối. Ông gửi tiếp cho 3 tạp chí khác và cả 3 lần cũng đều bị từ chối. Wiesner phàn nàn rằng họ đơn giản là không hiểu gì về vật lý cả.

Dường như là chỉ có một người chia sẻ niềm hứng khởi về khái niệm tiền lượng tử với Wiesner. Đó là một người bạn cũ tên là Charles Bennett, vài năm trước đã cùng là sinh viên với Wiesner ở Đại học Brandeis.

Sự ham hiểu biết của Bennett về mọi khía cạnh của khoa học là điều đáng nói nhất về tính cách của anh. Anh nói rằng từ lúc mới 3 tuổi anh đã muốn là một nhà khoa học, và sự say mê thời niên thiếu của anh đối với lĩnh vực này đã không bị suy giảm là nhờ mẹ của anh.

Một hôm về nhà, bà thấy một cái nồi có chứa một món hầm kỳ quặc đang sôi sùng sục trên bếp. May mắn là bà đã không nếm thử vì hóa ra nó là phần còn lại của một con rùa đã bị cậu bé Bennett nấu với kiềm để lọc thịt ra khỏi xương, nhờ đó đã thu được một một mẫu khung xương rùa hoàn hảo.

Trong thời niên thiếu, sự ham hiểu biết của Bennett đã chuyển từ sinh học sang hóa sinh học, và khi tới Brandeis, anh đã quyết định theo chuyên ngành hóa học. Ở trường sau đại học, anh tập trung vào hóa lý, sau đó chuyển sang nghiên cứu vật lý, toán học, logic và cuối cùng là khoa học máy tính.

Biết được mối quan tâm rộng lớn của Bennett, Wiesner hy vọng là anh sẽ hiểu rõ giá trị của tiền lượng tử, nên đã đưa cho anh tập bản thảo đã bị các báo từ chối. Bennett ngay lập tức thấy khái niệm này rất hấp dẫn và xem đó là một trong những ý tưởng tuyệt vời nhất mà anh từng gặp.

Trong hơn một thập kỷ sau đó, anh thường đọc lại bản thảo này, và luôn tự hỏi liệu có cách nào biến ý tưởng tài tình như vậy thành một cái gì đó hữu dụng hay không.

Ngay cả khi đã là một cán bộ nghiên cứu tại Phòng thí nghiệm Thomas J. Watson của IBM vào đầu những năm 1980, Bennett vẫn không ngừng suy ngẫm về ý tưởng của Wiesner. Các tạp chí có thể không muốn đăng nó song Bennett thì lại bị nó ám ảnh.

Một hôm, Bennett giải thích khái niệm về tiền lượng tử cho Gilles Brassard, một nhà khoa học về máy tính ở Đại học Montreal. Bennett và Brassard vốn đã từng cộng tác trong nhiều dự án nghiên cứu, họ đã thảo luận nhiều lần về những phức tạp trong bài báo của Wiesner.

Dần dần họ bắt đầu nhận thấy ý tưởng của Wiesner có thể ứng dụng được trong khoa học mật mã. Đối với Eve, để giải mã một bức thư đã được mã hóa giữa Bob và Alice, trước tiên cô ta phải chặn bắt được nó, tức là bằng cách nào đó phải nắm được chính xác nội dung được truyền đi.

Tiền lượng tử của Wiesner là an toàn vì không thể nắm bắt được một cách chính xác phân cực của các phôtôn bị giữ lại trên đồng bạc. Bennett và Brassard đã băn khoăn tự hỏi điều gì sẽ xảy ra nếu một bức thư đã mã hóa được biểu diễn và truyền đi bằng một chuỗi các phôtôn phân cực.

Về lý thuyết, dường như Eve sẽ không thể đọc được một cách chính xác bức thư mã hóa, và nếu đã không thể đọc được thư thì cũng không thể giải mã được nó.

Bennett và Brassard bắt đầu thiết lập một hệ thống dựa trên nguyên lý như sau. Hãy tưởng tượng rằng Alice muốn gửi cho Bob một bức thư mã hóa, có chứa một xâu các số _1_ và các số _0._ Cô biểu diễn các số _1_ và _0_ bằng cách gửi đi các phôtôn có phân cực nhất định.

Alice có 2 sơ đồ khả thi để gán phân cực của các phôtôn cho các số _1_ và _0._ Trong sơ đồ thứ nhất, được gọi là _thẳng_ hay sơ đồ +, cô gửiđể biểu diễn số _1,_ vàđể biểu diễn số _0._ Trong sơ đồ thứ 2, gọi là _chéo_ hay sơ đồ ´, cô gửiđể biểu diễn số _1_ vàđể biểu diễn số _0._ Để gửi một bức thư nhị phân, cô sẽ hoán đổi giữa 2 sơ đồ trên với nhau theo một cách không thể dự đoán trước được. Vì vậy, bức thư nhị phân _1101101001_ có thể được chuyển đi như sau:

Alice sử dụng sơ đồ + để truyền đi số _1_ thứ nhất, và sơ đồ ´ để truyền đi số _1_ thứ 2. Như vậy, ở cả 2 trường hợp đều truyền đi cùng số _1,_ song mỗi lần được biểu diễn bằng các phôtôn có phân cực khác nhau.

Nếu Eve muốn bắt được bức thư này, cô ta cần phải nhận dạng được phân cực của mỗi phôtôn, cũng giống như kẻ làm tiền giả phải nhận dạng được phân cực của phôtôn trong các bẫy ánh sáng của đồng dollar.

Để đo được phân cực của mỗi phôtôn, Eve phải quyết định hướng đặt tấm Polaroid của mình như thế nào mỗi khi có một phôtôn đi tới. Cô ta không thể biết chắc Alice sử dụng sơ đồ nào cho mỗi phôtôn, nên đành chọn bừa và sai đến một nửa.

Do vậy, cô không thể hiểu được đầy đủ cách truyền đi của Alice. Một cách khác để suy xét dễ dàng hơn tình trạng lưỡng nan của Eve đó là giả sử rằng cô có 2 kiểu máy dò Polaroid để tùy ý sử dụng.

Máy dò + có thể đo được các phôtôn phân cực ngang và thẳng đứng với độ chính xác hoàn hảo song lại không thể đo được chính xác các phôtôn phân cực chéo, và dễ hiểu sai rằng chúng là các phôtôn phân cực ngang hoặc thẳng đứng.

Mặt khác, máy dò ´ có thể đo được các phôtôn phân cực chéo với độ chính xác hoàn hảo song lại không thể đo các phôtôn phân cực ngang và thẳng đứng một cách chắc chắn và dễ hiểu sai chúng là các phôtôn phân cực chéo. Chẳng hạn, nếu Eve sử dụng máy dò × để đo phôtôn đầu tiên, cô sẽ hiểu nhầm hướng phân cực của nó.

Nếu cô hiểu nhầm theo hướng này thì không có vấn đề gì vì nó cũng biểu diễn số _1,_ song nếu cô dịch nhầm theo hướng kia thì sẽ gặp rắc rối vì nó biểu diễn số _0._ Vấn đề còn tồi tệ hơn đối với Eve, vì cô chỉ có một cơ hội để đo phôtôn một cách chính xác.

Một phôtôn là không thể chia nhỏ được nên cô không thể chia nó thành 2 phôtôn và sử dụng cả 2 sơ đồ để đo.

Hệ thống này có một số đặc tính thú vị. Eve không thể chắc chắn chặn bắt được chính xác bức thư được mã hóa nên cô không có hy vọng giải mã được nó.

Tuy nhiên, hệ thống lại có một vấn đề nghiêm trọng và rõ ràng là không thể khắc phục được – đó là Bob cũng ở cùng vị thế như Eve, bởi vì anh không có cách nào biết được Alice sử dụng sơ đồ phân cực nào cho mỗi phôtôn, nên anh cũng sẽ giải thích sai bức thư.

Giải pháp rõ ràng cho vấn đề này đối với Alice và Bob là họ phải thỏa thuận sẽ dùng sơ đồ phân cực nào cho mỗi phôtôn. Đối với ví dụ trên, Alice và Bob sẽ phải cùng chia sẻ một danh sách, hay chìa khóa, cụ thể là+ × + × × × + + × ×.

Tuy nhiên, đến đây chúng ta lại trở về vấn đề phân phối chìa khóa mã, cụ thể là bằng cách nào đó Alice phải gửi danh sách các sơ đồ phân cực cho Bob một cách an toàn.

Tất nhiên, Alice có thể mã hóa danh sách các sơ đồ này bằng cách sử dụng mật mã chìa khóa công khai như RSA, và sau đó chuyển đến Bob. Tuy nhiên, hãy tưởng tượng rằng giờ đây chúng ta đang sống trong thời đại mà RSA đã bị phá vỡ, có thể là sau khi sáng chế ra máy tính lượng tử mạnh.

Vì vậy, hệ thống của Bennett và Brassard phải độc lập và không phụ thuộc vào RSA. Trong hàng tháng trời, Bennett và Brassard đã cố xoay xở tìm kiếm một cách phân phối chìa khóa mã.

Sau đó, vào năm 1984, một lần cả 2 đang đứng trên sân ga Croton–Harmon, ở gần Phòng thí nghiệm Thomas J. Watson của hãng IBM. Họ đợi tàu đưa Brassard trở lại Montreal, và giết thời gian bằng cách tán gẫu về những gian nan và phiền phức của Alice, Bob và Eve.

Vì tàu đến sớm vài phút, lẽ ra họ đã vẫy chào tạm biệt mà không có thêm bất cứ tiến triển nào về vấn đề phân phối chìa khóa mã. Nhưng thay vì, trong một khoảnh khắc xuất thần, họ đã tạo ra mật mã lượng tử, một loại mật mã an toàn nhất đã từng được phát minh.

Phương pháp mật mã lượng tử của họ đòi hỏi 3 bước chuẩn bị trước.

Mặc dù các bước này không liên quan đến việc gửi một bức thư mã hóa, song chúng cho phép trao đổi một chìa khóa an toàn để sau đó có thể sử dụng để mã hóa một bức thư.

_Bước 1._ Alice bắt đầu bằng việc truyền đi một chuỗi ngẫu nhiên các số _1_ và _0_ – bit, bằng cách lựa chọn một cách ngẫu nhiên các sơ đồ phân cực thẳng – nằm ngang và thẳng đứng – và chéo. Hình ảnh minh họa cho thấy một chuỗi các phôtôn như vậy đang trên đường đi đến chỗ Bob.

_Bước 2._ Bob phải đo phân cực của các phôtôn này. Vì anh không biết Alice đã sử dụng sơ đồ phân cực nào cho mỗi phôtôn nên anh hoán đổi ngẫu nhiên máy dò + và máy dò ´ của mình. Đôi khi Bob chọn đúng máy dò và đôi khi anh chọn sai. Nếu Bob sử dụng sai máy dò, anh có thể sẽ đoán sai phôtôn của Alice. Bảng minh họa trình bày tất cả các khả năng có thể xảy ra. Chẳng hạn, ở dòng đầu tiên, Alice sử dụng sơ đồ phân cực thẳng để gửi số _1,_ và vì vậy truyền đi phôtôn; sau đó Bob sử dụng đúng máy dò, nên anh nhận được, và ghi lại đúng số _1_ là bit đầu tiên trong chuỗi. Trong dòng thứ 2, Alice vẫn làm như vậy, song Bob sử dụng sai máy dò, nên anh ta có thể nhận được hoặc, nghĩa là anh có thể ghi lại chính xác là số _1_ hoặc sai là số _0._

_Bước 3._ Tới lúc này, Alice đã gửi một chuỗi các số _1_ và _0_ và Bob đã một vài lần dò đúng và một vài lần sai. Để rà soát lại tình hình, Alice sau đó gọi điện lại cho Bob trên đường dây điện thoại bình thường không an toàn, và nói cho Bob biết sơ đồ phân cực mà cô đã sử dụng cho mỗi phôtôn – song không nói cụ thể phân cực của các phôtôn đó.

Như vậy, cô có thể nói rằng phôtôn đầu tiên được gửi đi theo sơ đồ phân cực thẳng, song không nói là cô gửi hay. Sau đó, Bob nói cho Alice trường hợp nào anh đoán đúng sơ đồ phân cực của cô.

Trong những trường hợp đó, anh đo được đúng phân cực và ghi lại đúng số _1_ hoặc số _0._ Cuối cùng, Alice và Bob bỏ qua mọi phôtôn mà Bob sử dụng sai sơ đồ, mà chỉ tập trung vào những trường hợp anh đoán đúng.

Như vậy, họ đã tạo ra một chuỗi mới các bit ngắn hơn, chỉ bao gồm những đo đạc chính xác của Bob. Toàn bộ bước này được minh họa trong bảng ở cuối hình ảnh minh họa.

3 bước trên đã cho phép Alice và Bob thiết lập một chuỗi các số chung, chẳng hạn là _11001001_ như trong hình ảnh minh họa. Tính chất quan trọng của chuỗi này là nó ngẫu nhiên, vì nó xuất phát từ chuỗi ban đầu vốn là ngẫu nhiên của Alice. Hơn nữa, những trường hợp Bob sử dụng đúng máy dò cũng là ngẫu nhiên. Vì vậy, chuỗi thống nhất của bên gửi và bên nhận không tạo nên một bức thư, nhưng nó có thể sử dụng như là một chìa khóa mã ngẫu nhiên. Rốt cuộc thì quá trình mã hóa an toàn thực sự đã có thể bắt đầu.

Sau khi đối chiếu một phần kết quả, Alice và Bob còn phải ước lượng mức sai lệch, sửa những chỗ không khớp và rút ngắn chuỗi còn lại để hạn chế thông tin mà người ngoài có thể biết. Nếu sai lệch quá lớn, họ bỏ kết quả của lần trao đổi ấy.

Muốn dùng khóa cho sổ tay dùng một lần, hai người cần một chuỗi ngẫu nhiên được giữ kín, dài bằng thông điệp và chỉ dùng đúng một lần. Còn bây giờ, hãy thử nhìn cuộc trao đổi từ phía Eve.

Khi Alice truyền đi các phôtôn phân cực, Eve tìm mọi cách để đo đạc chúng song cô không biết phải sử dụng máy dò + hay máy dò ×. Trong một nửa các trường hợp cô sẽ chọn sai máy dò. Điều này cũng hoàn toàn giống như Bob, vì anh cũng chọn sai máy dò khoảng một nửa số lần.

Tuy nhiên, sau khi truyền đi, Alice nói với Bob sơ đồ mà anh cần phải sử dụng đối với mỗi phôtôn và họ thống nhất là chỉ sử dụng các phôtôn được đo khi Bob sử dụng máy dò đúng.

Tuy nhiên, điều này không giúp gì được cho Eve vì cô cũng sẽ đo đạc sai một nửa số phôtôn do sử dụng sai máy dò, và vì vậy sẽ dịch sai một vài phôtôn tạo nên chìa khóa mã cuối cùng.

Một cách khác để xem xét mật mã lượng tử là dùng một bộ lá bài thay cho các phôtôn phân cực. Mỗi lá bài đều có giá trị và hoa khác nhau, chẳng hạn như quân J cơ hay 6 nhép – chuồn, và thường thì nhìn vào một lá bài chúng ta thấy cả giá trị lẫn hoa cùng lúc.

Tuy nhiên, hãy tưởng tượng rằng ta chỉ có thể biết được hoặc là giá trị hoặc là hoa mà không phải là cả 2. Alice rút ra một lá bài và phải quyết định tìm giá trị hay hoa. Giả sử cô lựa chọn tìm hoa, là _bích_ và cô ghi lại. Lá bài có thể là 4 bích, song Alice chỉ biết nó là bích.

Sau đó, cô chuyển lá bài qua đường dây điện thoại cho Bob. Trong khi điều này diễn ra, Eve tìm cách đoán lá bài, song không may là cô ta lại chọn xác định giá trị, đó là _4._ Khi lá bài đến tay Bob, anh quyết định xác định hoa của nó, vẫn là _bích,_ và anh ghi lại nó.

Sau đó, Alice gọi cho Bob và hỏi xem anh có xác định hoa không, anh đã làm thế và vì vậy Alice và Bob biết rằng họ cùng biết một thứ – đó là cả 2 đều ghi lại từ _bích_ trong sổ tay của mình. Tuy nhiên, trong khi đó Eve lại ghi trong sổ tay của cô ta là _4,_ điều này hoàn toàn không có tác dụng gì hết.

Tiếp đó, Alice rút ra một lá bài khác, lần này là con K rô, song một lần nữa, cô chỉ có thể xác định một tính chất mà thôi. Lần này, cô chọn xác định giá trị, tức là _K_ và chuyển lá bài cho Bob qua đường dây điện thoại.

Eve cố xác định lá bài và cô cũng chọn xác định giá trị, _K._ Khi lá bài đến tay Bob, anh quyết định xác định hoa, tức là _rô._ Sau đó, Alice gọi cho Bob và hỏi anh có xác định giá trị của lá bài không và anh thừa nhận là mình đã đoán sai nên lại xác định hoa của nó.

Alice và Bob không bận tâm vì họ có thể bỏ qua lá bài này và thử một lá bài khác được chọn ngẫu nhiên từ bộ bài. Trong lần cuối cùng này, Eve đã đúng và xác định giống như Alice, là _K,_ song lá bài bị loại ra vì Bob đã không xác định đúng.

Do vậy Bob không phải lo lắng về sai lầm của mình, vì Alice và anh có thể thống nhất với nhau là bỏ qua nó, song Eve lại sa lầy vào sai lầm của mình. Bằng việc gửi một số lá bài, Alice và Bob có thể thống nhất một chuỗi các giá trị và hoa mà sau đó có thể sử dụng làm cơ sở cho chìa khóa mã.

Mật mã lượng tử cho phép Alice và Bob thống nhất chìa khóa mã, trong khi Eve không thể bắt được chìa khóa mà không có sai sót. Hơn nữa, mật mã lượng tử có thêm một lợi ích nữa: Nó cho phép Alice và Bob biết được Eve đang nghe lén.

Sự hiện diện của Eve trên đường dây trở nên rõ ràng vì mỗi lần đo đạc một phôtôn, cô đều có nguy cơ là làm biến đổi nó và những biến đổi này đều dễ dàng nhận ra đối với Alice và Bob.

Hãy tưởng tượng rằng Alice gửi đi một phôtôn phân cực chéo, và Eve đo đạc nó bằng một máy dò sai, máy dò +. Kết quả là, máy dò + buộc phôtôn đi ra thành phôtôn phân cực thẳng đứng hoặc phân cực ngang, vì đó là cách duy nhất để phôtôn có thể đi qua máy dò của Eve.

Nếu Bob đo phôtôn đến này bằng máy dò x thì anh có thể dò được đúng phôtôn mà Alice đã gửi, hoặc có thể dò được một hướng khác, tức phép đo là sai.

Đây là một vấn đề đối với Alice và Bob vì Alice gửi phôtôn phân cực chéo và Bob đã sử dụng máy dò đúng nhưng anh lại đo nó sai.

Tóm lại, khi Eve lựa chọn sai máy dò, cô sẽ _làm xoắn_ một số phôtôn và điều này khiến Bob ngả theo hướng sai, ngay cả khi anh sử dụng đúng máy dò. Các sai sót này có thể bị phát hiện nếu Alice và Bob thực hiện quá trình rà soát lỗi không tốn mấy thời gian.

Việc rà soát lỗi được hoàn thành sau 3 bước sơ bộ, lúc mà Alice và Bob có các chuỗi số _1_ và _0_ y hệt nhau. Giả sử là họ đã thiết lập một chuỗi gồm 1.075 chữ số nhị phân.

Một cách để Alice và Bob kiểm tra sự tương thích của các chuỗi tương ứng của mình đó là Alice gọi cho Bob và đọc lên toàn bộ chuỗi của mình cho anh.

Không may là Eve đang nghe lén và cô ta có thể sẽ bắt được toàn bộ chìa khóa mã. Kiểm tra toàn bộ chuỗi rõ ràng là không khôn ngoan, và cũng không cần thiết. Thay vào đó, Alice chỉ lựa ra 75 chữ số bất kỳ và kiểm tra chúng.

Nếu Bob đồng ý với 75 chữ số này thì cũng không chắc là Eve đã nghe lén trong quá trình truyền các phôtôn ban đầu. Trong thực tế, cơ hội mà Eve ở trên đường dây và không ảnh hưởng đến đo đạc của Bob đối với 75 chữ số này là thấp hơn 1 phần tỉ.

Vì 75 chữ số này được trao đổi công khai giữa Alice và Bob, nên chúng sẽ bị loại bỏ và sổ tay dùng một lần của họ giảm xuống chỉ còn 1000 chữ số nhị phân.

Nói cách khác, nếu Alice và Bob tìm ra một sự không thống nhất trong số 75 chữ số thì họ sẽ biết Eve đã nghe lén, và họ sẽ hủy bỏ toàn bộ sổ tay dùng một lần đó, chuyển sang một đường dây mới và bắt đầu lại từ đầu.

Tóm tắt lại, mật mã lượng tử là một hệ thống bảo đảm độ an toàn cho một bức thư bằng cách làm cho Eve rất khó khăn để đọc được chính xác thông tin giữa Alice và Bob. Hơn nữa, nếu Eve cố nghe lén thì Alice và Bob có thể phát hiện ra sự hiện diện của cô ta.

Vì vậy mật mã lượng tử cho phép Alice và Bob trao đổi và thống nhất sổ tay dùng một lần một cách hoàn toàn bí mật và sau đó họ có thể sử dụng nó như là một chìa khóa để mã hóa thư. Quá trình này gồm 5 bước cơ bản:

1. Alice gửi Bob một chuỗi phôtôn và Bob đo đạc chúng.
2. Alice nói cho Bob những trường hợp nào Bob đo đúng – mặc dù Alice nói với Bob khi nào Bob đo đúng song cô không nói với anh kết quả đúng là gì, nên cuộc nói chuyện có thể bị ghi âm lại mà không có bất kỳ tổn hại nào đến sự an toàn.
3. Alice và Bob loại bỏ những đo đạc mà Bob thực hiện sai và tập trung vào những đo đạc đúng để tạo ra một cặp sổ tay dùng một lần giống hệt nhau.
4. Alice và Bob kiểm tra tính chính xác của sổ tay dùng một lần bằng cách thử một vài chữ số.
5. Nếu quá trình rà soát thỏa mãn, họ có thể sử dụng sổ tay dùng một lần đó để mã hóa thư; nếu sự rà soát phát hiện ra sai sót, họ biết rằng các phôtôn đã bị Eve ghi lại và họ cần phải bắt đầu lại từ đầu.

Nhiều năm sau khi bài báo về tiền lượng tử bị từ chối, ý tưởng của Wiesner đã gợi ra một cách phân phối khóa.

Khi ấy sống ở Israel, Wiesner đã yên lòng rằng thành quả của ông đang được ghi nhận: _Nhìn lại, tôi tự hỏi tại sao tôi không thể làm gì hơn. Người ta phê phán tôi là kẻ trốn chạy vì đã không nỗ lực hơn để ý tưởng của mình được công bố – tôi cho rằng theo nghĩa nào đó họ đúng – song tôi lúc đó mới chỉ là một nghiên cứu sinh trẻ tuổi và chưa tự tin lắm. Bất luận thế nào, lúc đó dường như không ai có hứng thú với tiền lượng tử._

Các nhà mật mã đã nhiệt thành chào đón mật mã lượng tử của Bennett và Brassard. Tuy nhiên, nhiều nhà thực nghiệm cho rằng hệ thống này vận hành tốt về lý thuyết song sẽ thất bại trong thực tiễn. Họ tin rằng khó khăn trong việc xử lý đối với từng phôtôn riêng lẻ sẽ khiến hệ thống không thể thực hiện được.

Mặc cho sự chỉ trích này, Bennett và Brassard vẫn tin chắc rằng mật mã lượng tử có thể vận hành được. Trong thực tế, họ tin tưởng vào hệ thống của mình nhiều đến mức không để ý đến việc chế tạo nó. Như Bennett đã từng nói: _Không có lý do gì phải đến Bắc Cực khi bạn biết chắc rằng nó ở đó._

Tuy nhiên, thái độ hoài nghi ngày càng tăng cuối cùng đã khiến Bennett phải chứng minh rằng hệ thống của mình có thể thực sự vận hành.

Năm 1988, ông bắt đầu tích lũy những cấu phần cần thiết cho một hệ thống mã hóa lượng tử, và nhận một nghiên cứu sinh, John Smolin, để giúp lắp ráp thiết bị. Sau một năm nỗ lực, họ đã sẵn sàng thử gửi đi bức thư đầu tiên được mã hóa bởi mật mã lượng tử.

Một tối muộn, họ lui vào phòng thí nghiệm cách ly ánh sáng, một môi trường tối để tránh các phôtôn lang thang có thể ảnh hưởng đến thí nghiệm của họ. Sau khi ăn một bữa tối thịnh soạn, họ đã sẵn sàng cho một đêm dài lắp đặt thiết bị.

Họ tiến hành gửi các phôtôn phân cực qua căn phòng và sau đó đo đạc chúng bằng một máy dò + và máy dò x. Một máy tính gọi là Alice thực hiện việc truyền phôtôn và một máy tính gọi là Bob quyết định máy dò nào được sử dụng để đo phôtôn.

Sau nhiều giờ vật lộn, vào khoảng 3 giờ sáng, Bennett đã chứng kiến sự trao đổi mật mã lượng tử đầu tiên.

Alice và Bob thực hiện việc gửi và nhận phôtôn, họ trao đổi về các sơ đồ phân cực mà Alice đã sử dụng, họ loại bỏ các phôtôn mà Bob đã đo bằng máy dò sai và thống nhất một sổ tay dùng một lần chứa các phôtôn còn lại. _Không còn nghi ngờ gì nữa, nó đã hoạt động,_ Bennett nhớ lại, _chỉ có điều là các ngón tay của chúng tôi còn vụng về chế tạo nó mà thôi._ Khoảng cách giữa hai đầu thiết bị chỉ chừng 30 cm.

Vậy mà trên quãng đường ngắn ngủi ấy, Alice và Bob đã làm được một việc trước đó mới chỉ có trên giấy. Họ dùng từng tín hiệu ánh sáng để thỏa thuận một chuỗi bit.

Từ thí nghiệm của Bennett, thách thức là phải chế tạo được một hệ thống mã hóa lượng tử vận hành trên những khoảng cách hữu ích. Đây không phải là một nhiệm vụ đơn giản vì các phôtôn không đi được xa lắm.

Nếu Alice truyền đi một phôtôn với phân cực nhất định qua không khí, các phân tử khí sẽ tương tác với nó, làm thay đổi phân cực mà điều đó thì không thể chấp nhận được.

Một môi trường hiệu quả hơn cho việc truyền phôtôn đó là qua dây cáp quang, và các nhà nghiên cứu mới đây đã thành công trong việc sử dụng kỹ thuật này để chế tạo hệ thống mã hóa lượng tử có thể vận hành trên một khoảng cách đáng kể.

Năm 1995, các nhà nghiên cứu của Đại học Geneva đã thành công trong việc thực hiện mã hóa lượng tử qua đường dây cáp quang dài 23 km từ Geneva đến một thị trấn ở Nyon.

Một nhóm nghiên cứu ở Phòng thí nghiệm Quốc gia Los Alamos tại New Mexico chọn cách truyền tín hiệu qua không khí. Thử nghiệm trên quãng đường một kilômét là một bước trong hành trình tìm hiểu liệu hai trạm có thể chia sẻ khóa mà không cần nối với nhau bằng sợi quang hay không.

image: https://nhavan.org/anh/van/mat-ma-luong-tu-03.jpg

Các chuyên gia an ninh giờ đây đang băn khăn không biết sẽ phải mất bao lâu để mật mã lượng tử trở thành một công nghệ thực tiễn. Hiện tại, việc có mã hóa lượng tử chưa mang lại lợi thế thực sự nào, vì mật mã RSA đã cho phép chúng ta có thể mã hóa không phá vỡ nổi rồi.

Tuy nhiên, nếu máy tính lượng tử trở thành hiện thực thì RSA và tất cả các mật mã hiện đại khác sẽ trở nên vô dụng và mã hóa lượng tử sẽ trở nên cần thiết. Vậy là cuộc chạy đua vẫn còn tiếp tục.

Vấn đề thực sự quan trọng đó là liệu mã hóa lượng tử có đến kịp thời để cứu chúng ta thoát khỏi mối đe dọa của máy tính lượng tử hay không, hay sẽ có một khoảng thời gian ngăn cách giữa việc tạo ra máy tính lượng tử và sự xuất hiện của mã hóa lượng tử.

Đến lúc này thì mã hóa lượng tử đang là công nghệ tiến bộ hơn. Thí nghiệm của người Thụy Sĩ với đường dây cáp quang chứng minh rằng có thể thiết lập một hệ thống cho phép liên lạc an toàn giữa các thiết chế tài chính trong phạm vi một thành phố.

Thực tế, hiện đã có thể thiết lập một liên kết mã hóa lượng tử giữa Nhà Trắng và Lầu Năm góc. Mà cũng có thể thực sự đã có một liên kết như vậy ở đó rồi cũng nên.

Từ những bảng chữ cái thay thế cho đến máy Enigma, người ta từng nhiều lần tin rằng cuối cùng đã tìm được cách giữ kín mọi bức thư. Phân phối khóa lượng tử đem đến một lý do mới để hy vọng. Lần này, Alice và Bob có thể dựa vào những tính chất vật lý của tín hiệu để đánh giá mức độ bí mật của khóa.

Nhưng Alice và Bob vẫn phải biết mình đang nói chuyện với ai. Họ cần một kênh cổ điển đã được xác thực để đối chiếu kết quả. Những bảo đảm trong mô hình lý thuyết cũng phụ thuộc vào việc thiết bị thực đáp ứng các giả định của mô hình đến đâu.

Dẫu một ngày kia Alice và Bob có thể chia sẻ khóa qua những khoảng cách rất xa, câu chuyện của lá thư vẫn chưa kết thúc. Ai giữ khóa sau khi nhận? Ai được phép đọc thư khi nó đã mở?

Từ chuyện riêng của hai người, ta lại trở về câu hỏi đã theo suốt lịch sử mật mã. Chính phủ có thể đặt ra những giới hạn nào đối với quyền giữ bí mật thư từ của công dân?

image: https://nhavan.org/anh/bia/0001-0655.jpg