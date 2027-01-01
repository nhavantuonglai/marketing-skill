---
pubDatetime: 2026-12-11T10:10:00Z
title: Vì sao mật mã Vigenère từng được tin dùng?
description: Vì sao mật mã Vigenère từng được các triều đình châu Âu tin dùng? Lần theo lịch sử tên gọi và những câu chuyện về Charles Babbage và Friedrich Kasiski.
image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-01.jpg
tags:
  - mat ma hoc
  - lich su mat ma
  - mat ma
  - khoa hoc mat ma
  - tai lieu mat ma
  - tu co dien den luong tu
  - mat ma vigenere
  - phan tich tan suat
  - le chiffre indéchiffrable
  - mat mat khong the pha vo
  - babbage
  - kasiski
  - beale
  - lich su mat ma chau au
  - charles babbage
  - nguyen dan nguyen
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Người Pháp từng gọi mật mã Vigenère là le chiffre indéchiffrable, nghĩa là mật mã không thể giải được. Có một điều trớ trêu khác trong tên gọi ấy. Người mô tả phương pháp mà ngày nay ta quen gọi là Vigenère lại là một người Ý._

Lời khen dành cho một hệ thống trong thư từ ngoại giao trước hết cho ta biết người đương thời tin tưởng điều gì. Danh tiếng ấy và lịch sử đặt tên cho hệ thống là 2 câu chuyện cần đọc riêng.

Năm 1553, Giovan Battista Bellaso (1505 – 1565?) công bố cuốn _La cifra del Sig. Giovan Battista Bellaso._ Hơn ba mươi năm sau, nhà ngoại giao Pháp Blaise de Vigenère (1523 – 1596) xuất bản chuyên luận của mình. Để hiểu vì sao tên tuổi của những người này gắn với cùng một câu chuyện, ta cần trở lại nước Ý thời Phục hưng.

Trong nhiều thế kỷ, [mật mã thay thế](https://nhavan.vn/bai-viet/mat-ma-nu-hoang) đơn giản dùng một bảng chữ cái đã đủ để bảo vệ bí mật. Sự phát triển sau đó của phương pháp phân tích tần suất, đầu tiên là ở Ả Rập và sau đó là ở châu Âu, đã phá hủy sự an toàn của nó.

## Vì sao mật mã Vigenère nổi tiếng ở châu Âu?

Cuộc hành quyết bi thảm Nữ hoàng Mary xứ Scotland là một minh chứng đầy ấn tượng cho những yếu kém của mật mã thay thế dùng một bảng chữ cái, và trong trận chiến giữa các nhà lập mã và giải mã thì rõ ràng các nhà giải mã đã thắng thế.

Bất kỳ ai gửi đi một bức thư mã hóa đều phải chấp nhận rằng một chuyên gia phá mã của đối phương có thể bắt được và giải mã hầu hết những bí mật quý giá của họ.

Gánh nặng giờ đây rõ ràng đang đè lên vai các nhà lập mã. Họ phải tạo ra một loại mật mã mới, mạnh hơn, có thể đánh lừa được các nhà giải mã. Mặc dù loại mật mã này cho đến cuối thế kỷ XVI vẫn chưa xuất hiện, song nguồn gốc của nó đã có từ thời nhà thông thái xứ Florentine, thế kỷ XV, tên là Leon Battista Alberti.

Sinh năm 1404, Alberti là một trong những nhân vật hàng đầu thời Phục hưng – ông là họa sĩ, nhà soạn nhạc, nhà thơ và triết gia, đồng thời còn là tác giả của sự phân tích khoa học đầu tiên về phối cảnh, một chuyên luận về ruồi và một bài điếu văn dành cho con chó của mình.

Có lẽ ông nổi tiếng nhất là kiến trúc sư đã thiết kế Đài phun nước Trevi đầu tiên ở Rôm và viết cuốn _De re aedificatoria,_ cuốn sách in đầu tiên về kiến trúc, tác phẩm có ảnh hưởng như là một chất xúc tác cho sự chuyển đổi từ kiến trúc Gothic sang kiến trúc Phục hưng.

Vào khoảng những năm 1460, khi đang đi dạo trong khu vườn của Vatican, Alberti tình cờ gặp người bạn mình là Leonardo Dato, thư ký cho giáo hoàng, và Dato đứng tán gẫu với ông về một số khía cạnh tinh tế của khoa học mật mã.

Cuộc đối thoại ngẫu nhiên đó đã thôi thúc Alberti viết một tiểu luận về đề tài này, trong đó có phác thảo một thứ mà ông cho là một dạng mật mã mới.

Vào thời đó, tất cả các loại mã thay thế đều đòi hỏi cần chỉ một bảng chữ cái để giải mã mỗi bức thư. Tuy nhiên, Alberti đề xuất sử dụng 2 bảng chữ cái hoặc nhiều hơn, được dùng luân phiên nhau trong quá trình mã hóa, nhờ đó việc giải mã sẽ khó khăn hơn.

Chẳng hạn, ở đây chúng ta có 2 bảng chữ cái mật mã và chúng ta có thể mã hóa một bức thư bằng cách thay thế luân phiên giữa chúng.

Để mã hóa từ _hello,_ chúng ta sẽ mã hóa chữ cái đầu tiên theo bảng chữ cái thứ nhất, như vậy _h_ sẽ được thay bằng _A,_ nhưng chúng ta sẽ mã hóa chữ cái thứ 2 theo bảng mật mã thứ 2, như vậy _e_ sẽ được thay thế bằng _F._ Để mã hóa chữ cái thứ 3, chúng ta lại sử dụng bảng chữ cái mật mã thứ nhất và chữ cái thứ 4 bằng bảng mật mã thứ 2. Tức là chữ _l_ thứ nhất được thay bằng _P,_ chữ _l_ thứ 2 được thay bằng _A._ Và chữ cái cuối cùng, _o,_ được thay bằng _D_ theo bảng mật mã thứ nhất.

Từ mã hóa cuối cùng được đọc là _AFPAD._ Lợi thế quan trọng của hệ thống mật mã Alberti là các chữ cái giống nhau trong văn bản thường không nhất thiết phải ứng với cùng một chữ cái trong văn bản mã hóa, vì vậy mỗi chữ cái _l_ trong từ _hello_ được mã hóa khác nhau.

Tương tự, mỗi chữ cái _A_ trong văn bản mã hóa biểu thị cho các chữ cái khác nhau trong văn bản thường, chữ đầu thay thế cho _h_ và chữ sau cho _l._

Mặc dù đã tình cờ chạm được vào một đột phá quan trọng bậc nhất trong suốt hơn một ngàn năm, song Alberti lại không phát triển ý tưởng của mình thành một hệ thống mã hóa hoàn chỉnh. Nhiệm vụ này đã rơi vào tay một nhóm những trí thức khác nhau, nhưng tất cả họ đều dựa trên ý tưởng ban đầu của ông.

Người đầu tiên phải kể đến là Johannes Trithemius, Cha tu viện trưởng người Đức sinh năm 1462, sau đó là Giovanni Porta, một nhà khoa học người Italia sinh năm 1535 và cuối cùng là Blaise de Vigenère, một nhà ngoại giao người Pháp, sinh năm 1523. Vigenère bắt đầu làm quen với các bài viết của Alberti, Trithemius và Porta khi ông được cử sang Rôm làm công tác ngoại giao nhiệm kỳ 2 năm, lúc đó ông mới 26 tuổi.

Lúc đầu, sự quan tâm của ông đến khoa học mật mã chỉ đơn thuần có tính thực hành và gắn liền với công việc ngoại giao của ông.

Sau đó, vào tuổi 39, Vigenère quyết định rằng ông đã kiếm đủ tiền để có thể rời bỏ con đường công danh và tập trung vào việc nghiên cứu. Chỉ lúc đó, ông mới nghiên cứu kỹ các ý tưởng của Alberti, Trithemius và Porta, biến chúng thành một dạng mật mã mới chặt chẽ và mạnh hơn.

Tên Vigenère dần trở thành tên quen dùng cho phương pháp mà Bellaso đã mô tả trước đó. Bản thân Vigenère cũng đề xuất một hệ thống khác, dùng chính một phần thông điệp làm khóa. Sức mạnh của mật mã Vigenère là ở chỗ nó không chỉ sử dụng một mà là 26 bảng chữ cái mật mã khác nhau để mã hóa thông tin.

Bước đầu tiên trong quá trình mã hóa là vẽ một bảng gọi là hình vuông Vigenère như trình bày trong bảng minh họa, trong đó bảng chữ cái thường được tiếp nối bằng 26 bảng chữ cái mật mã, mỗi bảng lại dịch chuyển đi một chữ cái so với bảng chữ cái đứng ngay trước nó.

Như vậy, dòng 1 biểu thị bảng chữ cái mật mã với độ dịch chuyển Ceasar là 1, tức là nó có thể được dùng để thực hiện một mã dịch chuyển Ceasar, trong đó, mỗi chữ cái trong bảng chữ cái thường được thay thế bằng chữ cái đứng ngay sau nó. Tương tự, dòng 2 biểu thị bảng chữ cái mật mã với độ dịch chuyển Ceasar là 2 và cứ tiếp tục như vậy.

Dòng trên cùng của hình vuông, viết ở dạng chữ thường, biểu thị các chữ cái trong văn bản thường. Bạn có thể mã hóa mỗi chữ cái trong văn bản thường theo một trong 26 bảng chữ cái mật mã bất kỳ. Chẳng hạn, nếu sử dụng bảng mật mã số 2, thì chữ cái _a_ được mã hóa thành _C,_ nhưng nếu dùng bảng mật mã số 12 thì _a_ được mã hóa thành _M._

image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-01.jpg

Nếu người gửi chỉ sử dụng một bảng chữ cái mật mã để mã hóa toàn bộ văn bản, thì đó chính là mã Ceasar đơn giản, một dạng mã hóa rất yếu, dễ dàng bị đối phương giải mã.

Tuy nhiên, trong mã Vigenère, mỗi dòng trong hình vuông Vigenère – một bảng chữ cái riêng biệt – được sử dụng để mã hóa mỗi chữ cái trong văn bản. Nói cách khác, người gửi có thể mã hóa chữ cái đầu tiên theo dòng 5, chữ thứ 2 theo dòng 14, chữ thứ 3 theo dòng 21 …

Để giải mã văn bản, người nhận cần phải biết dòng nào trong hình vuông Vigenère được sử dụng để mã hóa từng chữ cái, vì vậy, phải có một hệ thống chuyển đổi giữa các dòng đã được thỏa thuận từ trước. Điều này có thể thực hiện được nhờ sử dụng một từ khóa.

Để minh họa cách sử dụng từ khóa với hình vuông Vigenère để mã hóa một đoạn thư ngắn, ví dụ thông báo _divert troops to east ridge_ _chuyển quân sang bờ phía đông,_ bằng cách dùng từ khóa là _WHITE._ Trước hết, từ khóa được viết bên trên đoạn thư và lặp lại liên tiếp cho đến khi mỗi chữ cái trong đoạn thư ứng với một chữ cái trong từ khóa. Văn bản mã hóa sau đó được thiết lập như sau.

Để mã hóa chữ cái đầu tiên, chữ _d,_ hãy xác định chữ cái của từ khóa bên trên nó, ở đây là _W,_ và chữ cái này sẽ xác định dòng cụ thể trong hình vuông Vigenère.

Dòng bắt đầu bằng chữ _W_ là dòng 22, đây chính là bảng chữ cái mật mã sẽ được sử dụng để tìm chữ cái thay thế cho chữ _d._ Chúng ta hãy nhìn vào cột bắt đầu bằng chữ _d,_ giao của cột này với dòng bắt đầu bằng chữ _W,_ chính là chữ _Z._ Kết quả, chữ cái _d_ trong văn bản thường được thay bằng chữ _Z_ trong văn bản mã hóa.

Để mã hóa chữ cái thứ 2, _i,_ ta lặp lại quá trình trên. Chữ cái của từ khóa ở bên trên _i_ là _H,_ vì vậy nó sẽ được mã hóa bằng một dòng khác trong hình vuông Vigenère: Dòng bắt đầu bằng chữ _H_ – dòng 7 – là một bảng mật mã mới.

Để mã hóa _i,_ ta hãy nhìn vào cột bắt đầu bằng _i,_ giao của cột này với dòng bắt đầu bằng _H,_ chính là chữ _P._ Kết quả, chữ _i_ trong văn bản thường được thay bằng _P._ Mỗi chữ cái trong từ khóa đều chỉ ra một bảng chữ cái mã cụ thể trong hình vuông Vigenère và vì từ khóa gồm có 5 chữ cái nên người gửi sẽ mã hóa thông tin bằng cách sử dụng quay vòng 5 dòng trong hình vuông Vigenère.

Chữ cái thứ 5 trong đoạn thư được mã hóa theo chữ cái thứ 5 trong từ khóa, tức là chữ _E,_ nhưng để mã hóa chữ cái thứ 6, chúng ta lại quay trở lại chữ cái đầu tiên trong từ khóa.

Một từ khóa dài hơn, hay một cụm từ khóa, sẽ sử dụng nhiều dòng hơn vào quá trình mã hóa và làm tăng mức độ phức tạp của mật mã. Bảng minh họa trình bày một hình vuông Vigenère, có làm nổi rõ 5 dòng – tức là năm bảng chữ cái mã – được xác định nhờ từ khóa _WHITE._

Lợi thế lớn nhất của mật mã Vigenère, đó là nó hoàn toàn an toàn trước phương pháp phân tích tần suất đã trình bày ở Chương 1. Chẳng hạn, một nhà phân tích mật mã áp dụng phép phân tích tần suất đối với một đoạn mật mã thường bắt đầu bằng việc xác định chữ cái thông dụng nhất trong đoạn đó, trong trường hợp này là chữ _Z,_ và sau đó giả định rằng nó biểu thị cho chữ cái thông dụng nhất trong tiếng Anh, đó là chữ _e._ Thực tế thì chữ cái _Z_ biểu thị 3 chữ cái khác nhau, đó là _d, r_ và _s,_ chứ không phải _e._ Đây rõ ràng là một vấn đề đối với người giải mã.

Việc một chữ cái xuất hiện một vài lần trong văn bản mật mã, mỗi lần lại có thể biểu thị một chữ cái khác nhau của văn bản thường, sẽ tạo ra một sự cực kỳ rối rắm, rất khó cho người giải mã.

Một sự rắc rối tương tự, đó là một chữ cái xuất hiện vài lần trong văn bản thường lại có thể được biểu thị bởi nhiều chữ cái trong văn bản mật mã. Chẳng hạn, chữ _o_ được lặp lại trong từ _troops,_ được thay thế bởi 2 chữ cái khác nhau – _oo_ được mã hóa thành _HS._

Đồng thời với việc không thể bị phá bởi phép phân tích tần suất, mật mã Vigenère còn có một số lượng từ khóa khổng lồ. Người gửi và người nhận có thể thỏa thuận với nhau bất kỳ một từ nào có trong từ điển, bất kỳ sự kết hợp từ nào hay thậm chí một từ do họ bịa ra.

Một nhà giải mã sẽ không thể hóa giải bản mật mã bằng việc thử tất cả các từ khóa khả dĩ, đơn giản vì số lượng lựa chọn là cực kỳ lớn.

Chuyên luận _Traicté des chiffres_ của Vigenère ra đời năm 1586. Cũng trong năm ấy, những lá thư của Mary Stuart gửi Anthony Babington rơi vào tay Thomas Phelippes. Người ta có thể tự hỏi liệu số phận của Nữ hoàng Scotland có đổi khác nếu thư ký của bà biết đến cuốn sách này. Đó vẫn là một câu hỏi của người đời sau.

Vì sức mạnh và sự đảm bảo an toàn của nó, lẽ tự nhiên là mật mã Vigenère đáng ra phải được các thư ký phụ trách về mật mã đón nhận một cách nhanh chóng khắp châu Âu. Chắc hẳn là một lần nữa họ sẽ an lòng tiếp cận một dạng mã hóa an toàn mới.

Nhưng ngược lại, họ có vẻ như chối bỏ mật mã Vigenère. Hệ thống rõ ràng là rất hoàn mỹ này lại gần như bị quên lãng trong suốt 2 thế kỷ sau đó.

image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-06.jpg

## Vigenère và câu chuyện Người đeo mặt nạ sắt

Các hình thái truyền thống của mật mã thay thế, tồn tại trước mật mã Vigenère, được gọi là mã thay thế dùng một bảng chữ cái, vì chúng chỉ sử dụng một bảng chữ cái mật mã cho một văn bản.

Ngược lại, mật mã Vigenère thuộc loại được gọi là mật mã _dùng nhiều bảng chữ cái,_ vì nó sử dụng một số bảng mã cho một văn bản.

Bản chất nhiều bảng chữ cái trong mật mã Vigenère đã mang lại cho nó sức mạnh song cũng làm cho việc sử dụng nó trở nên phức tạp hơn. Việc phải tốn thêm công sức để thực hiện mật mã Vigenère đã làm cho rất nhiều người ngại sử dụng nó.

Đối với nhiều mục đích ở thế kỷ XVII thì mật mã thay thế dùng một bảng chữ cái đã là hoàn toàn đủ. Nếu bạn muốn đảm bảo cho những người phục vụ không thể đọc được thư từ riêng của mình, hoặc nếu muốn bảo vệ nhật ký của mình khỏi sự tọc mạch của vợ – hoặc chồng – thì dạng mật mã cổ điển này đã là lý tưởng.

Sự thay thế dùng một bảng chữ cái thực hiện rất nhanh và dễ sử dụng, đủ an toàn đối với những người chưa được đào tạo bài bản về mật mã. Thực tế, mật mã thay thế dùng một bảng chữ cái đơn giản cũng đã trải qua nhiều hình thái khác nhau qua nhiều thế kỷ.

Đối với những ứng dụng quan trọng hơn, chẳng hạn như thông tin liên lạc của chính phủ và quân đội, mà độ an toàn là tối cao, thì mật mã dùng một bảng chữ cái đơn giản là chưa đủ.

Những nhà tạo mã chuyên nghiệp trong cuộc chiến với các nhà giải mã cần có thứ gì đó tốt hơn, nhưng họ vẫn do dự khi lựa chọn mật mã dùng nhiều bảng chữ cái vì sự phức tạp của nó.

Đặc biệt, thông tin liên lạc trong quân đội đòi hỏi phải nhanh và đơn giản, và một văn phòng ngoại giao có thể phải gửi và nhận hàng trăm thư từ mỗi ngày, vì vậy thời gian là yếu tố rất quan trọng.

Do đó, các nhà tạo mật mã cần có một dạng mật mã trung gian, khó giải mã hơn dạng mật mã dùng một bảng chữ cái nhưng lại đơn giản hơn mật mã dùng nhiều bảng chữ cái.

Có nhiều ứng cử viên khác nhau, trong đó _mật mã thay thế đồng âm_ có hiệu quả đáng kể. Ở loại này, mỗi chữ cái được thay thế bằng nhiều lựa chọn khác nhau, số lượng các lựa chọn tiềm năng tỷ lệ với tần suất của chữ cái đó. Ví dụ, chữ _a_ chiếm khoảng 8% trong chữ viết tiếng Anh và vì vậy chúng ta sẽ ấn định 8 ký hiệu thay thế cho nó.

Mỗi lần chữ _a_ xuất hiện trong văn bản thường, nó sẽ được thay thế bằng một trong 8 ký hiệu được lựa chọn ngẫu nhiên, và vì vậy cho đến cuối quá trình mã hóa thì mỗi ký hiệu chỉ chiếm khoảng 1% văn bản mật mã. Tương tự, chữ _b_ chiếm 2% và chúng ta ấn định 2 ký hiệu thay thế cho nó.

Mỗi lần _b_ xuất hiện trong văn bản thường, một trong 2 ký hiệu đó sẽ được chọn để thay thế nó và kết thúc quá trình mã hóa thì nó chiếm khoảng 1%. Quá trình phân bố số các ký hiệu khác nhau cho mỗi chữ cái cứ tiếp tục cho đến hết bảng chữ cái, đến chữ _z,_ rất hiếm khi xuất hiện nên chỉ một ký hiệu để thay thế nó.

Trong ví dụ trong bảng minh họa, các ký hiệu thay thế trong bảng mật mã là các số có 2 chữ số và mỗi chữ cái trong bảng chữ cái thường có số ký hiệu thay thế nằm trong khoảng từ 1 đến 12, tùy thuộc vào độ phổ cập tương đối của mỗi chữ cái.

Chúng ta có thể nghĩ về tất cả các số có 2 chữ số trong văn bản mật mã tương ứng với chữ cái _a_ trong văn bản thường như là sự biểu thị hiệu quả cùng một âm, tức là âm của chữ cái _a._ Đây chính là nguồn gốc của thuật ngữ thay thế _homophonic_ – thay thế đồng âm, vì _homos_ có nghĩa là _cùng, đồng_ và _phonos_ có nghĩa là _âm_ trong tiếng Hy Lạp.

Mấu chốt của việc đưa ra một số lựa chọn thay thế cho các chữ cái thông thường là nhằm cân bằng tần suất của các ký hiệu trong văn bản mật mã.

Nếu chúng ta mã hóa một văn bản bằng cách sử dụng bảng mật mã trong bảng minh họa thì mỗi số chỉ chiếm khoảng 1% toàn bộ văn bản mật mã. Nếu không có ký hiệu nào xuất hiện nhiều hơn ký hiệu nào thì có vẻ như nó chống lại được bất kỳ sự tấn công nào của phép phân tích tần suất. Phải chăng khi này sẽ là tuyệt đối an toàn? Không hẳn như vậy.

Đối với một nhà giải mã thông minh thì văn bản mật mã loại này vẫn còn chứa đựng nhiều đầu mối tinh tế. Như chúng ta đã biết ở Chương 1, mỗi chữ cái trong tiếng Anh đều có đặc tính riêng, được xác định trong mối quan hệ với tất cả các chữ cái khác, và những dấu vết này vẫn có thể nhận ra, ngay cả khi mã hóa bằng mật mã thay thế đồng âm.

Trong tiếng Anh, ví dụ tuyệt vời nhất về một chữ cái có đặc tính riêng biệt đó là chữ _q,_ nó luôn chỉ có một chữ cái đứng sau nó, đó là _u._ Nếu thử phá một bản mật mã, ta có thể bắt đầu bằng việc lưu ý _q_ là chữ cái hiếm xuất hiện và vì vậy chắc chắn nó chỉ được thay thế bằng một ký hiệu và chúng ta biết rằng _u,_ được tính là chỉ chiếm khoảng 3% trong tất cả các chữ cái và có thể được thay thế bằng 3 ký hiệu.

Do vậy, nếu ta tìm ra một ký hiệu trong bản mật mã mà đứng sau nó luôn là 3 ký hiệu riêng biệt thì có thể giả định chữ cái thứ nhất là _q_ và 3 ký hiệu kia là _u._ Các chữ cái khác thì khó nhận ra hơn, song cũng có thể bị lộ diện bởi mối quan hệ giữa chúng với chữ cái khác.

Tuy mật mã đồng âm vẫn có thể hóa giải được song dù sao nó cũng an toàn hơn rất nhiều so với mật mã dùng một bảng chữ cái.

Mật mã đồng âm có vẻ giống với mật mã dùng nhiều bảng chữ cái, nhất là ở chỗ mỗi chữ cái thường có thể được mã hóa bằng nhiều cách, song cũng có một khác biệt quan trọng, và mật mã đồng âm xét cho cùng cũng chỉ là một dạng của mật mã dùng một bảng chữ cái.

Trong bảng ví dụ về mật mã đồng âm trình bày ở trên, chữ cái _a_ có thể được biểu thị bằng 8 số.

Nhưng điều quan trọng là 8 số này chỉ biểu thị cho một chữ _a._ Nói cách khác, một chữ cái thường có thể được biểu thị bởi một số ký hiệu, song mỗi ký hiệu lại chỉ biểu thị cho một chữ cái.

Trong mật mã dùng nhiều bảng chữ cái, một chữ cái thường cũng được biểu thị bởi nhiều ký hiệu khác nhau, nhưng còn phức tạp hơn ở chỗ, các ký hiệu này lại biểu thị nhiều chữ cái khác nhau trong cả quá trình mã hóa.

Có lẽ lý do cơ bản của việc tại sao mật mã đồng âm vẫn được xem như là mật mã dùng một bảng chữ cái là vì một khi bảng chữ cái mật mã đã được thiết lập, thì nó sẽ được duy trì trong suốt quá trình mã hóa.

Việc bảng mật mã bao hàm một số lựa chọn để mã hóa một chữ cái là không quan trọng. Trong khi đó, một người sử dụng mật mã nhiều bảng chữ cái thì phải chuyển đổi liên tục giữa các bảng chữ cái khác nhau trong suốt quá trình mã hóa.

Bằng cách điều chỉnh mật mã dùng một bảng chữ cái cơ bản theo nhiều cách khác nhau, chẳng hạn như bổ sung mật mã đồng âm, nó đã trở nên an toàn hơn khi mã hóa thông tin mà không cần chuốc lấy những phức tạp của mật mã dùng nhiều bảng chữ cái.

Một trong những ví dụ ấn tượng nhất về mật mã dùng một bảng chữ cái được nâng cấp đó là Mật mã Vĩ đại của Louis XIV.

Mật mã Vĩ đại được sử dụng để mã hóa hầu hết các thư từ bí mật của nhà vua, bảo vệ những chi tiết trong các kế hoạch, âm mưu và chiến lược chính trị của ông.

Một trong những thư từ này có đề cập đến một trong số những nhân vật bí hiểm nhất trong lịch sử nước Pháp, Người Đeo Mặt Nạ Sắt, song sức mạnh của Mật mã Vĩ đại chính là ở chỗ lá thư này và phần lớn nội dung của nó đã không bị giải mã và không thể đọc được trong suốt 2 thế kỷ.

Mật mã Vĩ đại được phát minh bởi 2 cha con Antoine và Bonaventure Rossignol. Antoine trở nên nổi tiếng lần đầu tiên vào năm 1626 khi ông được giao giải mã một bức thư mã hóa bắt được của một người đưa thư thoát ra từ thành phố Réalmont đang bị bao vây.

Ngay trong ngày hôm đó, ông đã giải mã được bức thư, phát hiện ra rằng quân đội Huguenot trụ trong thành phố này đang bên bờ tan rã.

Người Pháp, trước đó không hề hay biết tình trạng khốn khó cùng cực của những người Huguenot, đã gửi trả lại bức thư này kèm theo bản giải mã. Người Huguenot, lúc này biết rằng kẻ thù của họ sẽ không lui quân, đã ngay lập tức đầu hàng. Bản giải mã đã làm nên một chiến thắng không đổ máu cho quân Pháp.

Sức mạnh của việc phá mã đã trở nên rõ ràng và cha con nhà Rossignols được bổ nhiệm vào các vị trí cao cấp trong triều đình.

Sau khi phục vụ cho Louis XIII, họ vẫn tiếp tục là những nhà phân tích mật mã cho Louis XIV, người đã bị ấn tượng đến mức cho chuyển văn phòng của họ đến ngay cạnh khu nhà ở của mình để Rossignol, _cả cha lẫn con,_ có thể đóng một vai trò trung tâm trong việc lập nên chính sách ngoại giao cho nước Pháp.

Một trong những bày tỏ sự kính phục nhất đối với tài năng của họ đó là từ _rossignol_ đã trở thành một từ lóng trong tiếng Pháp để chỉ dụng cụ mở khóa, ám chỉ khả năng phá khóa mã của họ.

Sự tinh xảo của Rossignol trong việc hóa giải mật mã đã mang lại cho họ sự thấu hiểu phải làm thế nào để tạo ra một dạng mã hóa mạnh hơn và họ đã phát minh ra cái gọi là Mật mã Vĩ đại. Mật mã Vĩ đại an toàn đến mức nó vô hiệu hóa mọi nỗ lực của các nhà phân tích mật mã đối phương hòng đánh cắp bí mật của nước Pháp.

Thật không may, sau khi cả 2 cha con họ chết đi thì Mật mã Vĩ đại cũng không được sử dụng nữa và những chi tiết chính xác của nó cũng mai một nhanh chóng, điều này có nghĩa là những giấy tờ mã hóa trong kho lưu trữ của Pháp cũng sẽ không thể đọc được nữa. Mật mã Vĩ đại mạnh đến mức nó chống lại được cả những nỗ lực của các thế hệ giải mã sau này.

Các nhà lịch sử biết rằng những giấy tờ được mã hóa bằng Mật mã Vĩ đại sẽ giúp họ hiểu rõ những âm mưu của nước Pháp thế kỷ XVII, song đến tận cuối thế kỷ XIX, họ vẫn không sao giải mã được chúng.

Sau đó, vào năm 1890, Victor Gendron, một nhà lịch sử quân sự đang nghiên cứu những chiến dịch của Louis XIV, đã lục tìm thấy một tập mới những lá thư được mã hóa bằng Mật mã Vĩ đại.

Không thể đọc nổi, ông đã chuyển chúng cho viên sĩ quan chỉ huy Étienne Bazeries, một chuyên gia xuất sắc của Cục khoa học mật mã thuộc Quân đội Pháp. Bazeries xem những lá thư này như là một thách thức tối hậu, và ông đã dành 3 năm sau đó để giải mã chúng.

Những trang mã hóa bao gồm hàng ngàn con số, nhưng chỉ có 587 số khác nhau. Rõ ràng là Mật mã Vĩ đại phức tạp hơn so với mật mã thay thế đơn giản, vì mật mã thay thế chỉ đòi hỏi có 26 số khác nhau, mỗi số thay thế cho một chữ cái.

Ban đầu, Bazeries nghĩ rằng các số thừa ra biểu thị các đồng âm và một vài số biểu thị cùng một chữ cái. Nghiên cứu theo hướng này, ông đã mất 3 tháng nỗ lực không mệt mỏi, nhưng tất cả đều vô ích. Mật mã Vĩ đại không phải là mật mã đồng âm.

Sau đó, ông đã nghĩ ra ý tưởng là mỗi số có thể biểu diễn một cặp chữ cái, hay một _âm kép._ Chỉ có 26 chữ cái riêng biệt nhưng có đến 676 cặp chữ cái và nó gần như tương đương với số lượng các số trong bản mật mã.

Bazeries thử giải mã bằng việc tìm những số xuất hiện thường xuyên nhất trong bản mật mã – _22,_ _42,_ _124,_ _125_ và _341,_ giả định rằng chúng có thể là những âm kép phổ biến nhất trong tiếng Pháp _es, en, ou, de, nt._ Đồng thời, ông cũng áp dụng phương pháp phân tích tần suất ở cấp độ cặp chữ cái.

Thật không may, lại sau vài tháng làm việc, lý thuyết này cũng thất bại, không mang lại một bản giải mã có nghĩa nào.

Đúng lúc Bazeries sắp từ bỏ nỗi ám ảnh của mình thì một cách tấn công mới chợt nảy ra. Có lẽ ý tưởng về các âm kép cũng không xa sự thực là mấy.

Ông bắt đầu để ý đến khả năng mỗi số biểu thị không phải một cặp chữ cái, mà là cả một âm tiết. Ông thử ghép mỗi số cho một âm tiết, số xuất hiện nhiều nhất có thể biểu thị cho âm tiết thông dụng nhất trong tiếng Pháp.

Ông đã thử những cách hoán vị khác nhau, song tất cả đều tối nghĩa – cho đến khi ông thành công xác định được một từ. Nhóm các số `124-22-125-46-345` xuất hiện vài lần trong mỗi trang và Bazeries cho rằng chúng biểu thị cho _lesen–ne–mi–s,_ tức là _les ennemis_ – kẻ thù. Đây quả là một đột phá quan trọng.

Sau đó Bazeries đã có thể tiếp tục bằng việc xem xét các phần khác của bản mật mã, những chỗ mà các số này xuất hiện trong các từ khác. Ông đã chèn các giá trị âm tiết rút ra từ _les ennemis,_ nhờ đó mà phát hiện ra các từ khác. Như những người mê chơi ô chữ đều biết, khi một từ đã được phát hiện một phần thì thường có thể đoán ra phần còn lại.

Khi Bazeries hoàn thành các từ mới, ông cũng xác định được thêm nhiều âm tiết và chúng lại dẫn đến các từ khác, và cứ tiếp tục như vậy.

Ông cũng thường xuyên bị vấp váp, một phần vì giá trị các âm tiết chẳng bao giờ là rõ ràng cả, một phần vì một vài số lại biểu thị cho các chữ cái riêng biệt chứ không phải là âm tiết, và một phần vì Rossignol đã đặt nhiều bẫy trong mật mã.

Ví dụ, một số không biểu thị cho âm tiết cũng chẳng biểu thị một chữ cái nào, mà thay vào đó, nó lại ranh ma xóa số ở ngay trước nó.

Khi bản giải mã cuối cùng đã hoàn tất, Bazeries trở thành người đầu tiên trong vòng 2 trăm năm biết đến những bí mật của Louis XIV.

Tư liệu mới được giải mã này đã làm các nhà lịch sử rất phấn khởi, bởi họ đang tập trung vào một lá thư đặc biệt đã trêu ngươi họ bấy lâu. Nó dường như đã giải quyết được một trong những điều bí ẩn nhất của thế kỷ XVII: Đó là bộ mặt thật của Người Đeo Mặt Nạ Sắt.

## Những giả thuyết về người đeo mặt nạ sắt

Người Đeo Mặt Nạ Sắt đã là đối tượng của rất nhiều suy đoán kể từ lần đầu tiên ông bị cầm tù ở pháo đài Pignerole của Pháp ở Savoy. Khi ông bị chuyển đến Bastille năm 1698, những người nông dân đã cố tìm mọi cách để nhìn thấy mặt ông. Và họ mô tả ông cũng rất khác nhau như cao hay thấp, tóc vàng hay sẫm, trẻ hay già.

Một số còn cho rằng ông là một phụ nữ. Với một vài điều xác thực, còn thì tất cả mọi người, từ Voltaire cho đến Benjamin Franklin, đều đã sáng tác ra những thuyết riêng của họ để giải thích về Người Đeo Mặt Nạ Sắt.

Một thuyết đầy ẩn ý phổ biến nhất liên quan đến Mặt Nạ – ông đôi khi bị gọi tắt như vậy – cho rằng ông là anh em sinh đôi với Louis XIV, bị kết án tù để tránh mọi sự tranh cãi về ai là người có quyền chính đáng thừa hưởng ngai vàng.

Một phiên bản của thuyết này cho rằng hậu duệ của Mặt Nạ vẫn còn sống sót và một dòng máu hoàng gia ẩn giấu vẫn đang tồn tại. Một cuốn sách nhỏ được xuất bản năm 1801 nói rằng chính Napoleon là một hậu duệ của Mặt Nạ, một tin đồn đã nâng cao vị thế của ông, nên vị hoàng đế này đã không hề phủ nhận.

image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-02.jpg

Huyền thoại về Mặt Nạ thậm chí còn gợi cảm hứng cho thơ, văn và kịch.

Năm 1848, Victor Hugo (1802 – 1885) đã bắt tay viết một vở kịch nhan đề _Sinh đôi,_ song khi phát hiện ra Alexandre Dumas đã lựa chọn đề tài này nên ông đã bỏ 2 hồi mà ông đã viết. Kể từ đó, cái tên của Dumas gắn liền với câu chuyện về Người Đeo Mặt Nạ Sắt.

Sự thành công của cuốn tiểu thuyết này càng củng cố thêm ý tưởng cho rằng Mặt Nạ có liên quan đến nhà vua, và thuyết này vẫn dai dẳng tồn tại ngay cả khi bằng chứng được tiết lộ ở một trong những bản giải mã của Bazeries.

Bazeries đã giải mã bức thư được viết bởi Franois de Louvois, Bộ trưởng Chiến tranh của Louis XIV, mở đầu bằng việc tường thuật lại tội lỗi của Vivien de Bulonde, viên thống chế chịu trách nhiệm chỉ huy một đội quân tấn công thị trấn Cuneo, nằm ở biên giới Pháp – Ý.

Mặc dù ông ta đã được lệnh giữ vững không được lui quân, song Bulonde thấy lo ngại trước những đội quân của kẻ thù tiến đến từ Áo và đã chạy trốn, bỏ lại đằng sau toàn bộ đạn dược và rất nhiều quân lính bị thương.

Theo Bộ trưởng Bộ Chiến tranh, hành động này đã gây nguy hiểm cho toàn bộ chiến dịch Piedmont, và bức thư này cũng cho thấy rõ nhà vua coi hành động của Bulonde như là một hành động cực kỳ hèn nhát:

Hoàng thượng biết rõ hơn ai hết về hậu quả của hành động này, và Ngài cũng nhận thức được sự thất bại của chúng ta trong việc chiếm lĩnh vị trí đó sẽ có tác hại sâu sắc như thế nào đến mục đích của chúng ta, một sự thất bại sẽ phải được sửa chữa trong mùa đông này.

Hoàng thượng muốn ông ngay lập tức bắt giữ thống chế Bulonde và dẫn giải ông ta về pháo đài Pignerole, ở đó ông ta sẽ bị giam vào ngục có lính canh vào ban đêm và được phép đi dạo trong sân vào ban ngày với một chiếc mặt nạ.

Đây chắc chắn là nói đến người tù đeo mặt nạ ở Pignerole, và một tội lỗi cực kỳ nghiêm trọng, mà ngày tháng có vẻ như ăn khớp với huyền thoại về Người Đeo Mặt Nạ Sắt.

Liệu điều đó có giải quyết được điều bí ẩn hay chưa? Không có gì đáng ngạc nhiên khi mà những người ưa thích các lời giải bí ẩn hơn đã thấy những sơ hở trong việc coi Bulonde là một ứng viên.

Chẳng hạn, vẫn có ý kiến cho rằng nếu Louis XIV thực sự muốn giam giữ bí mật người anh em sinh đôi không ai biết đến của mình, thì ông ta sẽ phải để lại một loạt những dấu vết giả. Có lẽ lá thư được mã hóa này là cố ý để cho người khác giải mã. Biết đâu nhà giải mã Bazeries ở thế kỷ XIX đã bị rơi vào một cái bẫy của thế kỷ XVII cũng nên.

## Phòng Đen và thư tín ngoại giao

Việc nâng cấp mật mã dùng một bảng chữ cái bằng cách áp dụng nó cho các âm tiết hay bổ sung thêm các đồng âm có lẽ đã rất hiệu quả trong suốt những năm 1600, nhưng đến những năm 1700 thì các nhà giải mã đã trở nên công nghiệp hóa hơn, với các nhóm giải mã thuộc chính phủ cùng làm việc với nhau để hóa giải rất nhiều những bản mật mã dùng một bảng chữ cái phức tạp nhất.

Mỗi cường quốc châu Âu đều có một cơ quan gọi là Phòng Đen, một trung tâm thần kinh của việc giải mã thông tin và tập hợp thông tin tình báo. Phòng Đen hiệu quả, có kỷ luật và được tán tụng bậc nhất đó là Geheime Kabinets–Kanzlei ở Vien.

Phòng này hoạt động theo một thời gian biểu nghiêm ngặt, bởi điều đó thực sự quan trọng để cho các hoạt động bất hợp pháp của nó không làm ngắt quãng sự vận hành trơn tru của dịch vụ bưu điện. Các lá thư, lẽ ra phải chuyển ngay đến các sứ quán ở Vien, thì trước hết đều phải đi qua Phòng Đen, vào lúc 7 giờ sáng.

Các thư ký làm chảy dấu niêm phong và một nhóm các nhân viên tốc ký phải đồng thời chép lại các thư tín. Nếu cần thiết, một chuyên gia về ngôn ngữ sẽ chịu trách nhiệm sao chép những bản chữ viết khác thường.

Trong vòng 3 giờ đồng hồ, các lá thư lại được cho vào phong bì cũ, gắn xi và trả về bưu điện trung tâm để chúng được chuyển đến địa chỉ đã định. Những thư từ chỉ chuyển qua nước Áo thì đến Phòng Đen vào 10 giờ sáng và thư từ gửi đi từ các sứ quán ở Vien đến các địa chỉ ở ngoài nước Áo sẽ đến vào 4 giờ chiều.

Tất cả thư từ đó cũng đều được sao lại trước khi được phép tiếp tục hành trình của chúng. Mỗi ngày, có tới một trăm lá thư lọc qua Phòng Đen của Vien.

image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-03.jpg

Các bản sao lập tức được chuyển đến cho các nhà giải mã, họ ngồi trong những quầy nhỏ, sẵn sàng chờ giải nghĩa các bức thư. Cùng với việc cung cấp cho các hoàng đế của nước Áo những thông tin tình báo có giá trị, Phòng Đen của Vien còn bán các thông tin họ thu lượm được cho các quốc gia khác ở châu Âu.

Vào năm 1774, một cuộc mua bán đã được thực hiện với Abbot Georgel, bí thư của Sứ quán Pháp, trong đó, ông ta có được trọn gói thông tin 2 tuần liền với giá 1.000 đồng tiền vàng. Sau đó ông ta đã gửi thẳng những lá thư trong đó có chứa những kế hoạch bí mật của nhiều quốc gia cho Louis XV ở Paris.

Phòng Đen đã làm cho tất cả các dạng của mật mã dùng một bảng chữ cái trở nên không an toàn. Đối mặt với những đối thủ giải mã chuyên nghiệp như vậy, các nhà tạo mật mã cuối cùng đã buộc phải lựa chọn mật mã an toàn nhưng phức tạp hơn, đó là mật mã Vigenère.

Dần dần, các thư ký về mật mã bắt đầu chuyển sang sử dụng các mật mã dùng nhiều bảng chữ cái. Ngoài việc phân tích mật mã có hiệu quả hơn, còn có thêm một áp lực nữa khuyến khích việc chuyển sang dạng mã hóa an toàn hơn: Đó là sự phát minh ra máy điện báo và sự cần thiết phải bảo vệ các bức điện tín không bị chặn bắt và giải mã.

Mặc dù máy điện báo, cùng với cuộc cách mạng viễn thông sau đó, ra đời vào thế kỷ XIX, song có thể coi nguồn gốc của nó đã có từ năm 1753. Một bức thư vô danh trên một tạp chí Scotland đã mô tả phương pháp gửi thư qua khoảng cách rất xa bằng cách nối giữa người gửi và người nhận 26 sợi dây cáp, mỗi dây được dùng cho một chữ cái trong bảng chữ cái.

Người gửi có thể chuyển đi từng chữ cái trong một bức thư bằng cách gửi đi những xung điện dọc theo mỗi đường dây.

Chẳng hạn, để chuyển đi chữ _hello,_ người gửi phải bắt đầu gửi đi một tín hiệu qua đường dây _h,_ sau đó là đường dây _e_ và cứ tiếp tục như vậy. Người nhận bằng cách nào đó cảm nhận được dòng điện đến ở mỗi dây và đọc được thư.

Tuy nhiên, _phương pháp truyền tải thông tin mau lẹ_ này, như người phát minh ra nó đã gọi như vậy, chưa bao giờ được thiết lập, bởi vì có một số trở ngại về mặt kỹ thuật cần phải vượt qua.

Chẳng hạn, các kỹ sư cần phải có một hệ thống đủ nhạy để bắt các tín hiệu điện. Ở Anh, Ngài Charles Wheatstone và William Fothergill Cooke đã chế tạo các máy dò từ các kim từ tính, chúng bị đổi hướng mỗi khi có sự hiện diện của dòng điện.

Đến năm 1839, hệ thống của Wheatstone và Cooke đã được sử dụng để gửi thư giữa các ga xe lửa ở West Drayton và Paddington, cách nhau 29 km.

Tiếng tăm về máy điện báo và tốc độ truyền tin đáng kể của nó nhanh chóng lan xa và không gì có thể quảng bá cho sức mạnh của nó hơn là truyền tin về sự chào đời đứa con trai thứ hai của Nữ hoàng Victoria, Hoàng tử Alfred, ở Windsor vào ngày 6 tháng 8 năm 1844. Tin tức về sự ra đời của Hoàng tử đã được đánh điện tới London, và trong vòng một giờ, tờ _Thời báo_ đã rải khắp các đường phố thông báo về tin vui này.

Tờ _Thời báo_ tuyên bố lập được chiến công này chính là nhờ công nghệ và nhấn mạnh rằng nó đã _mắc nợ sức mạnh phi thường của máy điện báo điện–từ._ Ngay năm sau, máy điện báo lại có thêm danh tiếng khi nó hỗ trợ cho việc bắt giữ John Tawell, người đã giết bà chủ nhà của mình ở Slough và đã cố tình bỏ trốn bằng cách nhảy lên một chuyến tàu đi London.

Cảnh sát địa phương đã đánh điện đến London mô tả về Tawell và anh ta đã bị bắt ngay khi vừa tới Paddington.

Trong khi đó ở Mỹ, Samuel Morse cũng vừa chế tạo đường dây điện báo đầu tiên của mình, một hệ thống kéo dài 60 km giữa Baltimore và Washington. Morse đã sử dụng một máy điện từ để tăng cường tín hiệu, nhờ đó khi đến phía người nhận, nó đủ mạnh để tạo nên một chuỗi các vạch ngắn và dài, đó là dấu chấm. – và dấu gạch – – trên một mẩu giấy.

Ông cũng đã phát minh ra mã Morse quen thuộc ngày nay để chuyển mỗi chữ trong bảng chữ cái thành các dấu chấm và dấu gạch, như trình bày trong bảng minh họa. Để hoàn thiện hệ thống của mình, ông đã thiết kế một cái máy nghe để người nhận có thể nghe được mỗi chữ cái như là một chuỗi các dấu chấm và dấu gạch.

Trở lại châu Âu, tiến bộ của Morse đã dần thay thế cho hệ thống Wheatstone–Cooke, và vào năm 1851, một dạng mã Morse của châu Âu, trong đó bao gồm cả các chữ cái có trọng âm, đã được đón nhận khắp châu lục.

Mỗi năm qua đi, mã Morse và máy điện báo lại có một ảnh hưởng ngày càng lớn đến thế giới, cho phép cảnh sát bắt được nhiều tội phạm hơn, giúp cho các tờ báo mang đến thông tin nóng hổi hơn, cung cấp thông tin có giá trị cho các doanh nghiệp và cho phép các công ty ở xa nhau có thể giao dịch tức thời.

Tuy nhiên, việc bảo vệ những thông tin thường là nhạy cảm này là một mối lo ngại lớn. Bản thân mã Morse không phải là một hình thức mã hóa, vì nó không che giấu thông tin. Các dấu chấm và dấu gạch chỉ là một cách thuận tiện để biểu thị các chữ cái qua môi trường điện báo; mã Morse đơn thuần chỉ là một dạng khác của bảng chữ cái mà thôi.

Vấn đề an toàn nổi lên hàng đầu bởi vì không ai lại muốn gửi đi một bức thư mà lại phải đưa cho một nhân viên đánh mã Morse đọc nó để chuyển đi cả.

Những nhân viên điện báo phải đọc tất cả thư từ và vì vậy sẽ có rủi ro nếu như một công ty nào đó mua chuộc được họ để tiếp cận những thông tin của đối phương. Vấn đề này đã được nêu trong một bài báo về điện báo xuất bản năm 1853 trên tờ _Quarterly Review_ ở Anh:

Lẽ ra người ta đã phải có biện pháp để ngăn ngừa sự phản đối gay gắt, hiện đang được cảm thấy đối với việc gửi những thông tin riêng tư bằng điện báo – một sự xâm phạm trắng trợn đến mọi bí mật – bất kể là thế nào cũng có đến nửa tá người hiểu được mọi từ mà người này viết cho người khác.

Nhân viên Công ty Điện báo Anh đã thề giữ bí mật, nhưng một điều không thể dung thứ được, là chúng ta phải chứng kiến ngay trước mắt cảnh người lạ đọc được những điều mà chúng ta vừa viết ra. Đây là một sai sót trầm trọng trong điện báo và nó phải được sửa chữa bằng mọi cách.

Giải pháp ở đây là phải mã hóa thư tín trước khi đưa nó cho điện báo viên. Điện báo viên sẽ chuyển bản mật mã này thành mã Morse trước khi truyền đi. Đồng thời với việc ngăn không cho điện báo viên đọc được những thông tin nhạy cảm, việc mã hóa còn ngăn chặn được những mưu toan của bất kỳ thám tử nào định ghi âm lại từ đường dây điện báo.

Mật mã dùng nhiều bảng chữ cái của Vigenère rõ ràng là cách tốt nhất để bảo đảm an toàn cho những thông tin kinh doanh quan trọng. Nó được xem như một mật mã là không thể giải nổi, và được biết đến dưới cái tên _le chiffre indéchiffrable_ – mật mã không thể phá nổi. Các nhà tạo mã rõ ràng là đã, ít nhất là trong lúc này, dẫn trước các nhà giải mã.

## Charles Babbage và lịch sử mật mã Vigenère

Một nhân vật gợi sự hiếu kỳ nhất trong lĩnh vực phân tích mật mã thế kỷ XIX đó là Charles Babbage, một thiên tài lập dị người Anh, người nổi tiếng nhất vì đã phát minh ra bản thiết kế máy tính hiện đại. Ông sinh năm 1791, là con trai của Benjamin Babbage, một ông chủ ngân hàng giàu có ở London.

Vì lấy vợ mà không được sự chấp thuận của cha, nên Charles không được hưởng tài sản giàu có của gia đình Babbage, song ông vẫn có tiền đủ để an toàn về phương diện tài chính và ông đã theo đuổi cuộc đời của một học giả lang thang, sử dụng trí tuệ của mình cho bất kỳ vấn đề nào khiến ông thích thú.

Những phát minh của ông bao gồm đồng hồ đo tốc độ và máy xua đuổi bò, một thiết bị gắn trước đầu máy xe lửa để đuổi gia súc ra khỏi đường ray.

Xét ở giác độ đột phá khoa học thì ông là người đầu tiên nhận ra độ rộng của tán cây phụ thuộc vào thời tiết trong năm, và ông đã suy luận rằng có thể xác định được các vùng khí hậu trong quá khứ bằng cách nghiên cứu các cây cổ thụ.

Ông cũng rất ham mê môn thống kê và như là một kiểu giải trí, ông đã lập ra một tập hợp các bảng về tỷ lệ tử vong, một công cụ cơ bản cho lĩnh vực bảo hiểm ngày hôm nay.

Babbage không chỉ đóng khung trong việc giải quyết các vấn đề về khoa học và kỹ thuật. Chi phí cho việc gửi thư thường được tính toán dựa trên khoảng cách giữa nơi gửi và nơi nhận, song Babbage đã chỉ ra rằng chi phí lao động cần cho việc tính toán giá mỗi bức thư còn lớn hơn cả bưu phí.

Vì vậy, ông đã đề xuất hệ thống mà chúng ta vẫn còn sử dụng cho đến ngày nay, tức là chỉ áp dụng một giá duy nhất cho tất cả các bức thư, bất kể địa chỉ gửi đến là ở đâu trong nước.

Ông cũng rất quan tâm đến các vấn đề chính trị và xã hội, và đến tận lúc cuối đời, ông vẫn bắt đầu một chiến dịch dẹp bỏ những người chơi đàn organ quay tay và những nghệ sĩ đường phố lang thang khắp London.

Ông phàn nàn rằng loại âm nhạc này _đôi khi khơi nguồn cho lũ trẻ con ăn mặc rách rưới và có khi cả những gã nửa say nửa tỉnh nhảy múa, hò hét ầm ĩ chói tai. Một tầng lớp khác cổ vũ nồng nhiệt cho thứ âm nhạc đường phố này bao gồm những phụ nữ đức hạnh đáng ngờ và ham chạy theo xu hướng thị thành, nó mang lại cho họ cơ hội vứt bỏ sự đoan trang để phô bày vẻ hấp dẫn của mình bên cửa sổ mở toang._ Không may cho Babbage, các nghệ sĩ đã trả đũa lại bằng cách tụ tập thành một nhóm lớn quanh nhà ông và chơi nhạc thật to.

## Charles Babbage và ước mơ chế tạo máy tính

Bước ngoặt trong sự nghiệp khoa học của Babbage là vào năm 1821, khi ông và nhà thiên văn học John Herschel tiến hành xem xét lại một tập hợp các bảng biểu toán học, được sử dụng làm cơ sở cho những tính toán trong thiên văn, kỹ thuật và hàng hải. 2 người đã cực kỳ khó chịu trước số lượng các sai sót trong các bảng biểu này, chúng có thể gây ra những sai lầm trong các tính toán quan trọng.

Một tập các bảng biểu có tên là _Cẩm nang hàng hải để xác định vĩ độ và kinh độ trên biển,_ có chứa tới hơn một nghìn lỗi. Thực sự thì rất nhiều vụ đắm tàu và các thảm họa kỹ thuật là do những bảng biểu có nhiều sai sót này.

Thực ra, các bảng biểu toán học này đều được tính toán bằng tay nên những sai sót đơn giản là kết quả của những nhầm lẫn rất con người.

Điều này khiến cho Babbage phải thốt lên _Cầu Chúa để cho những tính toán này được thực hiện bằng máy hơi nước!._ Điều này đã đánh dấu cho sự khởi đầu của một nỗ lực phi thường nhằm chế tạo ra một loại máy có thể tính toán không sai sót các bảng biểu với độ chính xác cao.

Để thấy một sai sót có thể lọt vào bảng số ở đâu, hãy lần theo đường đi của một con số. Có người tính ra nó, một người khác chép lại, rồi người thợ in phải nhặt từng con chữ bằng chì để xếp vào khuôn. Babbage muốn máy làm cả việc tính lẫn việc chuẩn bị bản in.

Bản thiết kế máy sai phân thứ nhất cần khoảng 25.000 chi tiết. Năm 1832, người thợ chế tạo dụng cụ Joseph Clement giao cho Babbage một bộ phận có thể hoạt động, chỉ bằng khoảng 1/7 phần tính toán của cả máy.

Năm sau, việc chế tạo đình lại vì bất đồng giữa Babbage và Clement về chi phí di chuyển xưởng. Cỗ máy lớn không thành hình, nhưng phần nhỏ đã làm xong đủ để Babbage biểu diễn cho khách đến thăm.

Có lẽ cũng chính vì việc cắt tài trợ này đã khiến Babbage sau đó đã than phiền rằng: _Hãy cứ đề xuất với một người Anh bất kỳ nguyên lý nào, hay công cụ nào, dù có được khâm phục đi nữa, bạn sẽ thấy toàn bộ những nỗ lực của trí tuệ nước Anh đều chỉ nhằm tìm ra những khó khăn, khiếm khuyết hay sự bất khả thi trong đó. Nếu bạn nói với ông ta về một cái máy có thể gọt được vỏ khoai tây, ông ta sẽ tuyên bố là không thể tin được: Nếu bạn gọt khoai tây ngay trước mặt ông ta, ông ta sẽ nói là vô dụng vì nó không thể cắt lát quả dứa._

Năm 1834, khi công việc ở xưởng đã đình trệ, Babbage nghĩ đến một cỗ máy khác. Ông gọi nó là máy phân tích. Điều mới mẻ ở đây là người dùng có thể thay đổi công việc giao cho máy bằng cách thay đổi các chỉ dẫn.

Trong số những người từng xem bộ phận máy sai phân chạy thử có Ada Lovelace, con gái nhà thơ Lord Byron. Năm 1843, bà công bố bản dịch từ tiếng Pháp một bài của kỹ sư Luigi Menabrea về máy phân tích. Phần ghi chú bà viết thêm dài gấp khoảng 3 lần bài gốc.

Lovelace nhận ra một điều thú vị. Nếu một con số có thể biểu thị một chữ cái hay một nốt nhạc, cỗ máy làm việc với các con số theo quy tắc cũng có thể làm việc với những ký hiệu ấy. Trong khi đó, Babbage đã tách riêng chỗ lưu trữ số liệu và bộ phận thực hiện phép tính trong bản thiết kế.

Từ năm 1847 đến năm 1849, Babbage mới trở lại thiết kế máy sai phân thứ hai. Cỗ máy này cần khoảng 8.000 chi tiết. Nó ra đời trên giấy sau máy phân tích, dù tên gọi dễ khiến người ta xếp 2 máy sai phân cạnh nhau rồi mới đến máy phân tích.

Babbage không được thấy một cỗ máy hoàn chỉnh nào trong số ấy hoạt động. Nhiều ý tưởng của ông về sau được những người làm máy tính điện tử tìm ra một cách độc lập.

Babbage thích mật mã từ khi còn rất ít tuổi. Sau này, ông nhớ lại sở thích này hồi còn nhỏ đôi khi đã khiến ông phải gặp rắc rối như thế nào: _Những đứa trẻ lớn hơn làm ra mật mã, nhưng chỉ cần nắm được một vài từ thì thế nào tôi cũng tìm ra chìa khóa giải mã. Hậu quả của sự thông minh này thường là rất đau đớn: Chủ nhân của những mật mã bị khám phá này đôi khi đã đón đánh tôi, mặc dù lỗi là ở chính sự ngu ngốc của họ._ Những trận đòn này đã không làm Babbage nản lòng và ông vẫn tiếp tục bị thú giải mã lôi cuốn.

Ông đã viết trong cuốn tự truyện của mình là _việc giải mã, theo tôi, là một trong những nghệ thuật hấp dẫn nhất._

Ông sớm có danh tiếng trong xã hội London với tư cách là một nhà phân tích mật mã, luôn sẵn sàng đương đầu mọi bức thư mã hóa và những người lạ đều có thể đến gặp ông với đủ mọi loại vấn đề rắc rối.

Chẳng hạn, Babbage đã giúp đỡ một người viết tiểu sử đang tuyệt vọng tìm cách giải mã những ghi chú tốc ký của John Flamsteed, nhà thiên văn học Hoàng gia đầu tiên của Anh.

Ông cũng đã giúp một nhà sử học giải được mật mã của Henrietta Maria, vợ của Charles I. Vào năm 1854, ông đã cộng tác với một luật sư và sử dụng phân tích mật mã để phát hiện ra một bằng chứng quan trọng trong một vụ án.

Trong nhiều năm, ông đã tích lũy được một tập hồ sơ dày những thư từ mã hóa mà ông dự định sẽ sử dụng để viết một cuốn sách về phân tích mật mã, với tựa đề _Triết lý giải mã._ Cuốn sách sẽ gồm 2 ví dụ cho mỗi loại mật mã, một được giải mã để minh họa và một sẽ dùng làm bài tập cho người đọc.

Không may, cũng giống như nhiều dự định lớn khác trong cuộc đời ông, cuốn sách này đã không bao giờ hoàn thành.

Trong khi hầu hết các nhà giải mã đều từ bỏ mọi hy vọng có thể giải được mật mã Vigenère, thì theo thư từ trao đổi với John Hall Brock Thwaites, một nha sĩ ở Bristol có cái nhìn khá ngây thơ về mật mã, Babbage lại rất có hứng thú thử giải mật mã đó.

Năm 1854, Thwaites tuyên bố đã phát minh ra một loại mật mã mới mà thực tế thì nó tương tự với mật mã Vigenère. Ông đã viết cho _Tạp chí của Hội nghệ thuật_ với ý định nhận bằng phát minh cho ý tưởng của mình, rõ ràng là không nhận thức được rằng ông đã bị muộn vài thế kỷ rồi.

Babbage viết thư cho tờ tạp chí, chỉ ra rằng _mật mã này… là một dạng đã quá cũ rồi, và có thể tìm thấy ở rất nhiều cuốn sách._ Thwaites không những không cảm thấy có lỗi mà còn thách đố Babbage giải được mật mã của ông ta.

Việc có giải mã được hay không chẳng liên quan gì đến chuyện loại mật mã này có mới hay không, song sự tò mò của Babbage cũng đủ để khiến ông bắt tay vào việc tìm ra điểm yếu của mật mã Vigenère.

Giải một loại mật mã khó cũng chẳng khác gì trèo lên một bề mặt vách đá hoàn toàn dốc đứng. Các nhà giải mã tìm kiếm bất cứ một cái gờ hay vết nứt nào để có một lực đẩy dù là nhỏ nhất.

Trong mật mã dùng một bảng chữ cái, họ bám vào tần suất của các chữ cái, vì những chữ cái thông dụng nhất, như _e, t,_ và _a,_ sẽ nổi bật lên bất kể chúng được che đậy bằng cách nào.

Trong mật mã Vigenère dùng nhiều bảng chữ cái, tần suất cân bằng hơn rất nhiều, vì người ta sử dụng khóa mã để chuyển đổi giữa các bảng chữ cái. Chính vì vậy, thoạt nhìn thì bề mặt vách đá dường như hoàn toàn trơn nhẵn.

Hãy nhớ rằng, sức mạnh lớn nhất của Vigenère đó là cùng một chữ cái sẽ được mã hóa bằng nhiều cách khác nhau. Chẳng hạn, nếu từ khóa là _KING_ thì mỗi chữ cái trong bảng chữ cái thường có thể được mã hóa theo 4 cách khác nhau, vì từ khóa có 4 chữ cái.

Mỗi chữ cái trong từ khóa xác định một bảng chữ cái riêng biệt trong hình vuông Vigenère, được trình bày trong bảng minh họa. Cột _e_ trong hình vuông được làm nổi rõ để thấy chữ cái _e_ được mã hóa khác nhau như thế nào, tùy thuộc vào chữ cái nào trong từ khóa xác định sự mã hóa đó.

Nếu _K_ trong _KING_ được dùng để mã hóa chữ cái _e,_ thì chữ cái tương ứng trong văn bản mật mã sẽ là _O._

Nếu _I_ trong _KING_ được dùng để mã hóa chữ cái _e,_ thì chữ cái tương ứng trong văn bản mật mã sẽ là _M._

Nếu _N_ trong _KING_ được dùng để mã hóa chữ cái _e,_ thì chữ cái tương ứng trong văn bản mật mã sẽ là _R._

Nếu _G_ trong _KING_ được dùng để mã hóa chữ cái _e,_ thì chữ cái tương ứng trong văn bản mật mã sẽ là _K._

Từ khóa xác định 4 bảng mật mã riêng rẽ, nên chữ cái _e_ có thể được mã hóa thành _O, M, R_ hoặc _K._

Tương tự, toàn bộ các từ cũng sẽ được mã hóa theo các cách khác nhau: Ví dụ như từ _the_ chẳng hạn, nó có thể được mã hóa thành _DPR, BUK,_ hay _ZRM,_ tùy thuộc vào vị trí của nó đối với từ khóa. Mặc dù điều đó làm cho việc giải mã trở nên khó khăn nhưng cũng không hẳn là không thể thực hiện được.

Điểm quan trọng phải lưu ý là nếu chỉ có 4 cách để mã hóa từ _the_ và trong bức thư gốc có một vài từ _the_ thì chắc chắn là một số trong 4 cách mã hóa đó sẽ được lặp lại trong văn bản mật mã. Ví dụ dưới đây sẽ minh họa cho điều này, với cụm từ _The Sun and the Man in the Moon_ được mã hóa bằng mật mã Vigenère với từ khóa _KING_ như sau.

Từ khóa: `K I N G K I N G K I N G K I N G K I N G K I N G.`

Văn bản thường: `t h e s u n a n d t h e m a n i n t h e m o o n.`

Văn bản mật mã: `D P R Y E V N T N B U K W I A O X B U K W W B T.`

Từ _the_ được mã hóa thành _DPR_ trong trường hợp thứ nhất, và sau đó là _BUK_ trong trường hợp thứ 2 và thứ 3. Nguyên nhân của sự lặp lại nhóm _BUK_ đó là từ _the_ thứ 2 ở vị trí cách từ _the_ thứ ba tám chữ cái và 8 là bội số của số các chữ cái trong từ khóa, tức là 4. Nói cách khác, từ _the_ thứ 2 được mã hóa theo mối quan hệ của nó đối với từ khóa – _the_ đứng ngay dưới _ING,_ và đến từ _the_ thứ 3 thì từ khóa đã quay vòng đúng 2 lần, lặp lại mối quan hệ đó và vì vậy mà lặp lại cách mã hóa.

Babbage đã nhận ra rằng kiểu lặp lại này đã giúp ông có được một chỗ đặt chân chính xác mà ông cần để chinh phục mật mã Vigenère. Ông đã có thể xác định được một chuỗi những bước đi tiếp tương đối là đơn giản mà bất kỳ nhà giải mã nào cũng có thể làm theo để giải loại _mật mã không thể phá nổi_ cho đến lúc này.

Để minh họa cho kỹ thuật tuyệt vời của ông, hãy tưởng tượng chúng ta bắt được một bản mật mã như trình bày trong hình ảnh minh họa. Chúng ta biết rằng nó đã được mã hóa bằng mật mã Vigenère, song chúng ta không biết gì về văn bản gốc và từ khóa vẫn còn là một bí ẩn.

Bước đầu tiên trong cách giải mã của Babbage đó là tìm những dãy chữ cái xuất hiện hơn một lần trong văn bản mật mã. Sự lặp lại này có thể xuất hiện theo 2 cách. Chắc chắn nhất là cùng một dãy các chữ cái trong văn bản gốc được mã hóa bằng cách dùng cùng một nhóm chữ cái trong từ khóa.

Cách thứ 2, ít gặp hơn, là 2 dãy chữ cái khác nhau trong văn bản gốc được mã hóa bằng cách sử dụng các nhóm chữ cái khác nhau trong từ khóa, nhưng ngẫu nhiên lại dẫn tới dãy các chữ cái giống nhau trong văn bản mật mã.

Nếu chúng ta hạn chế chỉ xét các dãy dài thì không cần tính đến khả năng thứ 2 và trong trường hợp này, chúng ta sẽ chỉ để ý đến những dãy gồm 4 chữ cái trở lên. Bảng minh họa thống kê những lần lặp lại như vậy và khoảng cách giữa mỗi lần lặp lại đó.

Chẳng hạn dãy _E–F–I–Q_ xuất hiện ở dòng đầu tiên trong bản mật mã và sau đó lặp lại ở dòng thứ 5, cách dãy đầu tiên 95 chữ cái.

Được sử dụng để mã hóa văn bản thường thành văn bản mật mã, từ khóa mã cũng được người nhận sử dụng để giải mã văn bản mật mã trở lại thành văn bản thường. Vì vậy, nếu chúng ta xác định được từ khóa thì việc giải mã là hoàn toàn dễ dàng.

Đến lúc này, chúng ta chưa có đủ thông tin để tìm ra từ khóa, song bảng minh họa cung cấp cho chúng ta một số đầu mối rất tốt để tìm ra số chữ cái trong từ khóa. Ngoài việc liệt kê các dãy lặp lại và khoảng cách giữa mỗi lần lặp lại này, phần còn lại của bảng cho biết _các thừa số_ – tức các ước số của khoảng cách.

Chẳng hạn, dãy _W–C–X–Y–M_ lặp lại sau 20 chữ cái và các số 1, 2, 4, 5, 10 và 20 là các thừa số, vì 20 chia hết cho chúng. Các thừa số này đặt ra 6 khả năng:

1. Từ khóa gồm một chữ cái và được quay vòng 20 lần giữa các lần mã hóa.

2. Khóa mã gồm 5 chữ cái và được quay vòng 10 lần giữa các lần mã hóa

3. Khóa mã gồm 5 chữ cái và được quay vòng 5 lần giữa các lần mã hóa

4. Khóa mã gồm 5 chữ cái và được quay vòng 4 lần giữa các lần mã hóa

5. Khóa mã gồm 10 chữ cái và được quay vòng 2 lần giữa các lần mã hóa

6. Khóa mã gồm 20 chữ cái và được quay vòng 1 lần giữa các lần mã hóa.

Khả năng đầu tiên có thể loại vì từ khóa mà chỉ có một chữ cái thì sẽ trở thành mật mã dùng một bảng chữ cái – tức là chỉ dùng một dòng của mật mã Vigenère để mã hóa toàn bộ bản mật mã, và bảng chữ cái mật mã là không thay đổi; chắc chắn là người lập mật mã sẽ không làm như vậy.

Để chỉ một trong các khả năng, dấu ✓ được điền vào các cột thích hợp trong bảng minh họa. Mỗi dấu ✓ chỉ một độ dài khả dĩ của từ khóa.

Để xác định độ dài của từ khóa là 2, 4, 5, 10 hay 20, chúng ta hãy nhìn vào các thừa số ở tất cả các khoảng cách. Vì từ khóa có vẻ như có 20 chữ cái hoặc ít hơn nên bảng minh họa liệt lê các thừa số từ 20 hoặc nhỏ hơn cho mỗi khoảng cách.

Có một khuynh hướng khá rõ ràng, đó là khoảng cách chia hết cho 5. Và thực tế, tất cả các khoảng cách đều chia hết cho 5. Dãy lặp lại đầu tiên, _E–F–I–Q,_ có thể được giải thích là từ khóa gồm 5 chữ cái, được quay vòng 19 lần giữa lần mã hóa thứ nhất và thứ 2. Dãy thứ 2, _P–S–D–L–P,_ có thể được giải thích là từ khóa gồm 5 chữ cái và được quay vòng 1 lần giữa lần mã hóa thứ nhất và thứ 2. Dãy lặp lại thứ 3, _W–C–X–Y–M_ với từ khóa gồm 5 chữ cái và được quay vòng 4 lần giữa lần mã hóa thứ nhất và thứ 2. Dãy thứ 4, _E–T–R–L,_ được giải thích với từ khóa gồm 5 chữ cái và quay vòng 24 lần giữa lần mã hóa thứ nhất và thứ 2. Tóm lại, tất cả trước sau đều có chung từ khóa gồm 5 chữ cái.

Giả sử từ khóa mã thực sự gồm có 5 chữ cái, bước tiếp theo là tìm ra các chữ cái thực của từ khóa. Lúc này, chúng ta ký hiệu từ khóa mã là `L1-L2-L3-L4-L5`, trong đó L1 biểu thị chữ cái thứ nhất và cứ tiếp tục như vậy.

Quá trình mã hóa sẽ bắt đầu với việc mã hóa chữ cái thứ nhất trong văn bản thường theo chữ cái thứ nhất trong từ khóa là L1. L1 xác định một dòng trong hình vuông Vigenère, nghĩa là cung cấp một bảng chữ cái mã dùng để thay thế cho chữ cái đầu tiên trong văn bản thường.

Tuy nhiên, đến khi mã hóa chữ cái thứ 2, người mã hóa sẽ phải sử dụng L2 để xác định một dòng khác trong hình vuông Vigenère, tức là cung cấp một bảng chữ cái mã khác. Chữ cái thứ 3 sẽ được mã hóa theo L3, chữ cái thứ 4 theo L4 và thứ 5 theo L5. Mỗi chữ cái trong từ khóa sẽ cung cấp một bảng chữ cái mật mã khác nhau cho việc mã hóa.

Tuy nhiên, đến chữ cái thứ 6 trong văn bản thường sẽ quay trở lại mã hóa theo L1, chữ cái thứ 7 theo L2 và cứ tiếp tục vòng lặp như vậy.

Nói cách khác, mật mã dùng nhiều bảng chữ cái ở đây gồm 5 bảng chữ cái mật mã, mỗi bảng chịu trách nhiệm mã hóa 1/5 văn bản gốc và điều quan trọng nhất là chúng ta đã biết làm thế nào để giải mã đối với bảng mật mã dùng một bảng chữ cái.

Chúng ta tiếp tục các bước tiếp sau. Chúng ta biết rằng một trong số các dòng trong hình vuông Vigenère, được xác định bởi L1 cung cấp bảng chữ cái mật mã để mã hóa các chữ cái thứ 1, thứ 6, thứ 11, thứ 16… trong văn bản gốc.

Chính vì vậy, nếu nhìn vào các chữ cái thứ 1, thứ 6, thứ 11, thứ 16… trong văn bản mật mã, chúng ta có thể sử dụng một phương pháp cũ là phân tích tần suất để tìm ra bảng chữ cái mật mã đang còn là ẩn số.

Hình ảnh minh họa cho thấy tần suất của từng chữ cái ở các vị trí thứ 1, thứ 6, thứ 11, thứ 16… của văn bản mật mã, đó là các chữ cái _W, I, R, E,…_ Đến đây, chúng ta hãy nhớ rằng mỗi bảng chữ cái mật mã trong hình vuông Vigenère chỉ đơn giản là một bảng chữ cái chuẩn bị dịch đi một giá trị nằm trong khoảng từ 1 đến 26. Vì vậy, tần suất từng chữ cái trong hình ảnh minh họa cũng phải có đặc điểm tương đồng với tần suất của từng chữ cái trong bảng chữ cái chuẩn, ngoại trừ việc nó đã bị dịch chuyển đi một đoạn nào đó.

Bằng cách so sánh phân bố – các chữ cái – theo L1 và phân bố chuẩn, có thể tìm ra khoảng dịch chuyển. Hình ảnh minh họa cho thấy phân bố tần suất chuẩn cho một đoạn văn bản thường bằng tiếng Anh.

Phân bố chuẩn có các đỉnh, những đoạn bằng phẳng và các thung lũng và để làm khớp với phân bố mật mã theo L1, chúng ta hãy tìm tập hợp những đặc điểm nổi bật nhất.

Chẳng hạn, trong phân bố chuẩn có 3 cột tại _R–S–T_ và sau đó tụt xuống một đoạn dài về phía bên phải kéo dài qua 6 chữ cái từ _U_ đến _Z_ cùng nhau tạo nên một cặp đặc điểm rất khác biệt. Đặc điểm tương tự trong phân bố theo L1 chỉ có thể là 3 cột tại _V–W–X_ và sau đó tụt xuống một đoạn dài từ _Y_ đến _D._ Điều này cho thấy tất cả các chữ cái mã hóa theo L1 đã dịch chuyển đi 4 vị trí, hay L1 xác định bảng mật mã bắt đầu từ _E, F, G, H,…_ Điều này có nghĩa là chữ cái đầu tiên trong từ khóa, tức L1, có thể là chữ _E._ Giả thuyết này có thể kiểm chứng lại bằng cách dịch phân bố theo L1 lùi lại 4 chữ cái và so sánh nó với phân bố chuẩn. Hình ảnh minh họa biểu diễn cả 2 sự phân bố để tiện so sánh. Sự tương ứng giữa các đỉnh chính là rất rõ, điều này cho thấy sẽ là an toàn nếu cho rằng từ khóa thực sự bắt đầu bằng chữ _E._

Tóm lại, việc tìm kiếm những chỗ lặp lại trong văn bản mật mã cho phép chúng ta xác định được độ dài của từ khóa, đó là 5, tức là gồm 5 chữ cái. Điều này cho phép ta chia bản mật mã thành 5 phần, mỗi phần được mã hóa theo một bảng chữ cái xác định bởi mỗi chữ cái trong từ khóa.

Bằng cách phân tích phân đoạn của văn bản mật mã được mã hóa theo chữ cái thứ nhất của từ khóa, chúng ta đã có thể biết được chữ cái này, tức L1, rất có thể là chữ _E._ Quá trình này được lặp lại để xác định chữ cái tiếp theo trong từ khóa.

Phân bố tần suất được thiết lập cho các chữ cái thứ 2, thứ 7, thứ 12, thứ 17… trong văn bản mật mã. Một lần nữa, phân bố này, trình bày trong hình ảnh minh họa, lại được so sánh với phân bố chuẩn để xác định được khoảng dịch chuyển.

image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-04.jpg

Phân bố lần này khó phân tích hơn một chút. Không có 3 đỉnh liền nhau nào rõ ràng tương ứng với _R–S–T._ Tuy nhiên, sự tụt xuống kéo dài từ _G_ đến _L_ cũng rất khác biệt, và có thể nó tương ứng với sự tụt xuống mà ta có thể thấy từ _U_ đến _Z_ trong phân bố chuẩn.

Nếu đúng như vậy thì chúng ta có thể hy vọng rằng 3 đỉnh _R–S–T_ xuất hiện tại _D–E–F_ nhưng tại _E_ lại không có đỉnh nào. Đến đây, chúng ta tạm bỏ qua cái đỉnh bị mất, coi như là một sự không đều về mặt thống kê, và trở lại cảm nhận ban đầu của chúng ta, đó là sự giảm dần từ G đến L là một đặc điểm bị dịch chuyển đáng chú ý.

Điều này cho thấy tất cả các chữ cái được mã hóa theo L2 đã được dịch chuyển 12 vị trí, hay L2 xác định một bảng mật mã bắt đầu bằng _M, N, O, P,…_ và chữ cái thứ 2 của từ khóa, tức L2, là _M._ Một lần nữa, giả thuyết này có thể kiểm chứng lại bằng việc dịch lùi phân bố theo L2 đi 12 vị trí và so sánh nó với phân bố chuẩn.

Hình ảnh minh họa trình bày cả 2 phân bố và sự tương ứng giữa các đỉnh chính là rất rõ. Điều này cho thấy đã an toàn để giả định rằng chữ cái thứ 2 của từ khóa mã thực sự là _M._

Tôi sẽ không tiếp tục phân tích nữa, chỉ cần nói rằng việc phân tích các chữ cái thứ 3, thứ 8, thứ 13… sẽ giúp ta nhận được chữ cái thứ 3 của từ khóa là _I,_ phân tích chữ cái thứ 4, thứ 9, thứ 14… sẽ cho chữ cái thứ 4 là _L_ và phân tích chữ cái thứ 5, thứ 10, thứ 15 sẽ cho chữ cái thứ 5 của từ khóa là _Y._ Vậy từ khóa là _EMILY._ Giờ thì ta có thể đảo ngược mật mã Vigenère và hoàn tất việc giải mã.

Chữ cái đầu tiên của văn bản mật mã là _W,_ và nó được mã hóa theo chữ cái đầu tiên của từ khóa là _E._ Làm ngược lại, chúng ta hãy nhìn vào hình vuông Vigenère, và tìm chữ cái _W_ ở dòng bắt đầu bằng chữ _E_ và chúng ta tìm ra chữ cái ở đầu cột.

Chữ cái này là _s,_ đó chính là chữ cái đầu tiên của văn bản thường. Lặp lại quá trình này, chúng ta thấy văn bản thường bắt đầu bằng _sittheedownandhavenoshamecheekbyjowl…_ Bằng việc thêm vào những dấu cách giữa các từ và dấu câu, cuối cùng chúng ta nhận được:

_Sit thee down, and have no shame,_

_Cheek by jowl, and knee by knee,_

_What care I for any name?_

_What for order or degree?_

_Let me screw thee up a peg,_

_Let me loose thy tongue with wine,_

_Callest thou that thing a leg?_

_Which is thinnest? thine or mine?_

_Thou shalt not be saved by works,_

_Thou hast been a sinner too,_

_Ruined trunks on withered forks,_

_Empty scarecrows,_

_I and you!_

_Fill the cup, and fill the can,_

_Have a rouse before the morn,_

_Every moment dies a man,_

_Every moment one is born._

Đây là một đoạn trong bài thơ _The Vision of Sin_ của Alfred Tennyson. Từ khóa hóa ra lại là tên của vợ Tennyson, Emily Sellwood. Sở dĩ tôi chọn một đoạn trong bài thơ này để làm ví dụ minh họa cho việc giải mã là bởi vì nó gợi đến sự trao đổi thư từ khá kỳ lạ giữa Babbage và nhà thơ vĩ đại này.

Là một nhà thống kê sắc sảo và cũng là người đã lập các bảng về tỷ lệ tử vong, nên Babbage cảm thấy bực bội với 2 câu _Every moment dies a man, Every moment one is born_ – Mỗi lúc có một người chết đi, Mỗi lúc lại có một người ra đời, đó chính là 2 dòng cuối trong văn bản thường ở trên. Vì vậy, ông đã đề nghị sửa lại bài thơ _đẹp khác lạ_ này của Tennyson:

_Thật rõ ràng là nếu điều này là đúng, thì dân số thế giới sẽ không thay đổi… Tôi xin đề nghị khi tái bản bài thơ này, ông nên viết lại là Mỗi lúc một người chết đi, Mỗi lúc lại có 1 người ra đời… Con số chính xác dài quá không thể ghi trong một dòng được, nhưng tôi tin là con số 1 là đủ chính xác cho thi ca rồi._

_Trân trọng chào Ngài, Charles Babbage._

Sự giải thành công mật mã Vigenère của Babbage có lẽ đạt được vào năm 1854, ngay sau xích mích của ông với Thwaites, song phát minh của ông hoàn toàn không được biết đến vì ông không bao giờ công bố nó. Phát minh này chỉ được biết đến vào thế kỷ XX, khi các học giả nghiên cứu một số lượng lớn những ghi chép của ông.

Trong khi đó, kỹ thuật của ông cũng đã được khám phá một cách độc lập bởi Friedrich Wilheim Kasiski, một sĩ quan quân đội Phổ đã nghỉ hưu.

Ngay từ năm 1863, khi ông này đã công bố đột phá giải mã của mình trong cuốn _Die Geheimschriften und die Dechiffrir–kunst_ – Chữ viết bí mật và Nghệ thuật giải mã, kỹ thuật này đã được biết đến dưới cái tên Phép thử Kasiski, và đóng góp của Babbage hầu như không được biết đến.

Vậy tại sao Babbage lại không công bố việc hóa giải thành công một loại mật mã có tính chất sống còn như vậy? Chắc có lẽ ông vốn có thói quen không bao giờ kết thúc các dự án và không công bố những khám phá của mình, và đây cũng chỉ là một ví dụ nữa về thái độ không mấy dấn thân của ông.

Tuy nhiên, cũng có một cách giải thích khác. Khám phá của ông xuất hiện ngay sau khi nổ ra Cuộc chiến tranh Crimê và có một thuyết cho rằng mật mã Vigenère là một lợi thế rõ ràng của người Anh trước kẻ thù người Nga của họ.

Cũng có thể là Tình báo Anh đã yêu cầu Babbage giữ bí mật kết quả của ông, nhờ đó đã giúp họ đi trước phần còn lại của thế giới 9 năm trời.

Nếu đúng là như vậy thì nó cũng phù hợp với truyền thống bưng bít những thành quả giải mã vì an ninh quốc gia đã tồn tại từ lâu, một tập quán vẫn còn tiếp tục trong thế kỷ XX.

## Từ cột nhắn tin đến kho báu bí mật

Nhờ những tiến bộ của Charles Babbage và Friedrich Kasiski (1805 – 1881), mật mã Vigenère không còn an toàn nữa. Các nhà tạo mã không thể đảm bảo được sự an toàn nữa, và giờ thì các nhà giải mã đã thành công đoạt lại thế kiểm soát trong cuộc chiến thông tin liên lạc.

Mặc dù các nhà tạo mã đã cố gắng thiết kế những dạng mật mã mới nhưng không có kết quả nào đáng kể trong suốt nửa sau của thế kỷ XIX, và lĩnh vực mật mã chuyên nghiệp đã rơi vào tình trạng khá lộn xộn. Tuy nhiên, thời kỳ này cũng đã chứng kiến sự gia tăng cực lớn sự quan tâm của công chúng đối với mật mã.

Sự phát triển của máy điện báo đã từng gây ra sự quan tâm về mặt thương mại đối với khoa mật mã, giờ lại dấy lên sự quan tâm của công chúng đối với nó.

Mọi người đã nhận ra sự cần thiết phải bảo vệ thư từ cá nhân vốn có bản chất nhạy cảm cao, và nếu cần thiết, họ sẵn sàng sử dụng mã hóa ngay cả khi phải mất thêm thời gian để gửi thư, và vì vậy điện phí cũng tăng.

Nhân viên điện báo có thể gửi thư thường bằng tiếng Anh với tốc độ 35 từ một phút vì họ có thể nhớ toàn bộ các cụm từ và truyền chúng đi chỉ trong nháy mắt, trong khi với mớ lộn xộn các chữ cái tạo nên một văn bản mật mã thì việc truyền đi chậm hơn rất nhiều, vì nhân viên điện báo phải kiểm tra từng dãy chữ cái một.

Tất nhiên, mật mã mà công chúng sử dụng không thể chống được sự tấn công của các nhà giải mã chuyên nghiệp, song cũng đủ để bảo vệ trước con mắt của những kẻ rình mò.

Vì con người trở nên thoải mái hơn với mật mã, họ bắt đầu bộc lộ những kỹ năng về mật mã của mình theo nhiều cách khác nhau. Chẳng hạn, những đôi bạn trẻ yêu nhau ở nước Anh thời nữ hoàng Victoria thường bị cấm không được công khai bày tỏ tình yêu và không thể liên lạc bằng thư từ vì bố mẹ họ có thể bắt gặp và đọc được nội dung của nó.

Điều này khiến họ phải gửi thư đã mã hóa cho nhau qua các cột nhắn tin trên báo. Những cột nhắn tin này đã gợi sự tò mò của những nhà giải mã, họ tìm những bức thư ngắn này và tìm cách giải mã những nội dung ướt át trong đó.

Người ta đồn rằng Charles Babbage cũng say mê trò chơi này cùng với những người bạn của mình là Charles Wheatstone và Nam tước Lyon Playfair, họ đã cùng nhau phát triển _mật mã Playfair_ khá tinh xảo. Có lần, Wheatstone giải mã một tin nhắn trên tờ _Times_ của một sinh viên Oxford, định rủ người yêu trốn nhà để cùng nhau đi xây tổ ấm.

Vài ngày sau, Wheatstone gửi đăng một bức thư, được mã hóa bằng cùng loại mật mã như của chàng sinh viên, khuyên đôi trẻ không nên nổi loạn và hành động nông nổi như vậy. Ngay sau đó, trên cột báo xuất hiện bức thư thứ ba, lần này thì không mã hóa gì hết và là của cô gái: _Charlie, đừng viết nữa. Mật mã của mình đã bị lộ rồi._

Trong suốt thời kỳ này, có rất nhiều những đoạn tin mã hóa xuất hiện trên các báo. Các nhà tạo mã bắt đầu đưa những đoạn văn bản mật mã lên báo đơn giản chỉ là để thách đố các đồng nghiệp của mình. Trong một số trường hợp khác, thì những đoạn tin mã hóa lại được sử dụng để đả kích các tổ chức hoặc nhân vật của công chúng.

Tờ _Times_ có lần đã bất cẩn cho đăng một tin được mã hóa: _Times là Jeffreys của giới báo chí._ Tờ báo được ví như quan tòa Jeffreys, một nhân vật đầy tai tiếng ở thế kỷ XVII, ý nói nó là một tờ báo nhẫn tâm và xấu xa, hành xử như một cái loa phát thanh của chính phủ.

Một ví dụ khác về sự quen thuộc của công chúng với mật mã đó là sự sử dụng rộng rãi việc mã hóa bằng lỗ châm kim.

Nhà viết sử người cổ Hy Lạp là Aeneas đã khuyến nghị chuyển thư tín bí mật bằng cách dùng kim châm những lỗ nhỏ dưới các chữ cái nhất định trong một trang văn bản, mà bề ngoài tưởng như là vô hại, nó nhìn giống như có một số chấm nhỏ dưới một số chữ cái trong đoạn văn mà bạn đang đọc. Nhưng xem kỹ ra, đây lại là lá thư bí mật mà người nhận định trước có thể đọc được dễ dàng.

Tuy nhiên, nếu người ngoài nhìn thoáng qua, họ có thể không nhận thấy những lỗ châm kim và do đó không biết đó là một bức thư bí mật. 2.000 năm sau, những người Anh viết thư cũng đã sử dụng chính phương pháp này, không phải để bảo vệ bí mật mà là để tránh phải trả cước phí.

Trước khi sử dụng hệ thống bưu phí vào giữa những năm 1800, gửi một bức thư đi cứ 100 dặm tốn một siling, vượt quá khả năng chi trả của hầu hết người dân.

Tuy nhiên, báo chí thì lại được gửi miễn cước phí và điều này đã tạo khe hở cho những thần dân tằn tiện của nữ hoàng Victoria. Thay vì viết và gửi thư, người ta sử dụng lỗ châm kim để viết thư trên trang nhất của tờ báo. Sau đó họ gửi báo qua bưu điện mà không phải trả một xu nào.

Sự say mê ngày càng tăng của công chúng với kỹ thuật mã hóa cũng có nghĩa là chẳng bao lâu sau, mật mã đã tìm ra con đường đi vào văn học thế kỷ XIX. Trong tiểu thuyết _Hành trình tới tâm Trái đất_ của Jules Verne, văn bản mật mã là một cuộn da ghi chi chít những mẫu tự _rune_ – chữ Đức cổ – chỉ dẫn bước đầu tiên đi vào cuộc hành trình vĩ đại.

Các ký tự này là bộ phận của một mã thay thế làm phát sinh ra một văn bản bằng tiếng Latin, nó chỉ có nghĩa khi các chữ cái đảo ngược lại: _Hỡi vị lữ khách táo bạo, hãy đi xuống miệng của núi lửa Sneffels khi bóng của ngọn núi Scartaris chạm tới nó trước ngày đầu tiên của tháng 7, từ đó bạn sẽ đi đến tâm của Trái đất._ Vào năm 1885, Verne cũng đã sử dụng mật mã như là một yếu tố then chốt trong cuốn tiểu thuyết _Mathias Sandorff_ của ông.

Ở Anh, một trong những nhà văn giỏi nhất trong việc hư cấu về mật mã, đó là Ngài Arthur Conan Doyle (1859 – 1930).

Và việc Sherlock Holmes là một chuyên gia trong lĩnh vực mật mã là điều không có gì phải ngạc nhiên và theo như ông ta giải thích với bác sĩ Watson thì – Holmes – là _tác giả của một cái chuyên khảo vặt vãnh về một chủ đề, mà trong đó, tôi đã phân tích 160 loại mật mã khác nhau._ Vụ giải mã nổi tiếng nhất của Holmes được kể trong truyện _Cuộc phiêu lưu của những hình nhân nhảy múa,_ trong đó mật mã là những người hình que, mỗi tư thế biểu thị cho một chữ cái.

Ở phía bên kia bờ Đại Tây dương, Edgar Allan Poe cũng rất quan tâm đến phân tích mật mã. Là cây bút của tờ _Người đưa thư hàng tuần Alexander_ ở Philadelphia, ông đã đưa ra một thách đố cho độc giả khi tuyên bố rằng ông có thể giải bất kỳ loại mật mã thay thế dùng một bảng chữ cái nào.

Hàng trăm độc giả đã gửi đến những bản mật mã của họ và ông đã giải mã thành công tất cả số đó. Mặc dù điều này chẳng đòi hỏi gì nhiều ngoài việc phân tích tần suất, song độc giả của Poe cũng rất ấn tượng trước những thành quả của ông. Một fan hâm mộ đã coi ông _là một nhà giải mã tài năng và uyên thâm bậc nhất từ trước tới nay._

## Từ truyện của Edgar Allan Poe đến kho báu Beale

Năm 1843, hăng hái khai thác sự ham thích mà ông đã tạo nên, Poe đã viết một truyện ngắn về mật mã, được các nhà giải mã chuyên nghiệp khắp nơi công nhận là một tác phẩm văn học hư cấu hay nhất về đề tài này. _Con bọ bằng vàng_ là một câu chuyện kể về William Legrand, người đã tìm thấy một con bọ lạ thường, một con bọ bằng vàng, và dùng một mẩu giấy nằm gần ngay cạnh để nhặt nó lên.

Tối đó, anh phác thảo hình con bọ lên chính mẩu giấy đó rồi đưa lại gần ánh sáng ngọn lửa lò sưởi để xem mình vẽ có chính xác không.

Tuy nhiên, hình phác thảo của anh bị mờ đi bởi một loại mực vô hình chợt hiện lên do hơi nóng của ngọn lửa. Legrand nghiên cứu những ký tự nổi trên mẩu giấy và hiểu rằng mình đã có trong tay một bản mật mã chỉ dẫn cách tìm kho báu của Thuyền trưởng Kidd.

Phần còn lại của câu chuyện là một minh họa cổ điển cho phương pháp phân tích tần suất, kết quả giải mã là Legrand đã tìm được những manh mối do Thuyền trưởng Kidd để lại và tìm ra kho báu bí mật của ông ta.

Câu chuyện bắt đầu ở khách sạn Washington ở Lynchburg, bang Virginia, 65 năm trước khi xuất bản cuốn sách nhỏ nói trên.

Theo cuốn sách này thì khách sạn và người chủ của nó, Robert Morriss, đã được đánh giá rất cao: _Tính tình tử tế, chân thật, nghiêm túc của ông, tài quản lý và cắt đặt công việc giỏi đã mau chóng khiến ông trở nên một ông chủ nổi tiếng và danh tiếng của ông lan truyền sang cả các bang khác. Khách sạn của ông là một ngôi nhà đặc biệt nhất trong thị trấn và chẳng có cuộc hội họp sang trọng nào lại không được tổ chức ở đó._ tháng 1 năm 1820, một người lạ mặt có tên là Thomas J. Beale cưỡi ngựa đến Lynchburg và nghỉ tại khách sạn Washington. _Ông ta cao khoảng 1,8m,_ Morriss nhớ lại, _cặp mắt đen và mái tóc cùng màu, ăn mặc kiểu cổ hơn so với thời đó. Vóc dáng cân đối cho thấy ông ta là một người có sức mạnh và khả năng hoạt động phi thường; song có một đặc điểm hơi khác biệt là da mặt ông ta đen sạm, như thể bị phơi nắng quá nhiều và thời tiết đã làm cho da sạm lại và bạc màu, tuy nhiên điều đó cũng không hề làm giảm phong độ của ông, và tôi nghĩ ông ấy là người đàn ông đẹp nhất mà tôi đã từng gặp._ Mặc dù Beale đã sống toàn bộ phần còn lại của mùa đông ở khách sạn của Morriss và _cực kỳ thân thiện với tất cả mọi người, đặc biệt là các quý bà,_ song ông ta không bao giờ nói gì về thân thế của mình, gia đình hay mục đích chuyến đi của ông. Sau đó, đến cuối tháng 3, ông ta rời khách sạn một cách đột ngột hệt như lúc đến.

2 năm sau, tháng 1 năm 1822, Beale trở lại khách sạn Washington, _da dẻ trông còn đen sạm hơn bao giờ hết._ Một lần nữa, ông lại dành cả phần còn lại của mùa đông ở Lynchburg và lại biến mất vào mùa xuân, nhưng trước đó, ông đã tin cậy giao lại cho Morriss một chiếc hộp bằng sắt được khóa kín và nói trong đó có chứa _những giấy tờ có giá trị và rất quan trọng._ Morriss cất chiếc hộp ở một nơi an toàn và không nghĩ gì đến nó nữa cho đến khi nhận được một lá thư của Beale, đề ngày 9 tháng 5 năm 1822, được gửi từ St. Louis. Sau vài lời đùa cợt và một đoạn nói về dự định đi đến vùng đồng cỏ _để săn bò rừng và đọ sức với gấu xám,_ lá thư của Beale đã tiết lộ tầm quan trọng của chiếc hộp:

Nó đựng những giấy tờ rất quan trọng đối với tài sản của bản thân tôi cũng như rất nhiều người khác cùng làm ăn với tôi, và trong trường hợp tôi chết, thì sự biến mất của nó là không thể nào cứu vãn nổi. Vì vậy, chắc ông hiểu sự cần thiết phải bảo vệ nó thật thận trọng và cảnh giác ngăn chặn không cho thảm họa khủng khiếp đó xảy ra.

Có thể không ai trong chúng tôi trở lại, nên ông làm ơn bảo vệ cẩn thận chiếc hộp này trong khoảng thời gian là 10 năm kể từ ngày ghi trên lá thư này, và nếu sau thời gian đó, tôi hoặc không ai được tôi ủy quyền đến đòi lại, thì ông hãy mở nó ra bằng cách phá khóa.

Ông sẽ thấy ngoài các giấy tờ đề gửi ông, còn có một số giấy tờ khác mà ông không thể đọc được nếu không có chìa khóa.

Chìa khóa đó tôi đã trao tận tay cho một người bạn ở đây, đã niêm phong và đề gửi ông, đồng thời được đảm bảo ông sẽ chưa thể nhận được nó cho tới tháng 6 năm 1832. Bằng chìa khóa này, ông sẽ hiểu tất cả những gì ông được yêu cầu phải làm.

Moriss đã bảo vệ chiếc hộp một cách đầy trách nhiệm, chờ Beale quay trở lại lấy, song người đàn ông da sạm đen đầy bí ẩn ấy đã không bao giờ quay trở lại Lynchburg.

Ông đã biến mất mà không một lời giải thích, và không bao giờ có ai còn trông thấy ông nữa. 10 năm sau, Moriss lẽ ra đã có thể theo chỉ dẫn của lá thư và mở hộp nhưng ông dường như vẫn lưỡng lự không muốn phá khóa.

Lá thư của Beale có nhắc tới một bức thư khác sẽ được gửi tới cho Moriss vào tháng 6 năm 1832 để giải thích cách giải mã những giấy tờ bên trong chiếc hộp.

Tuy nhiên, bức thư đã không bao giờ đến và có lẽ vì vậy mà Moriss cảm thấy là sẽ chẳng ích lợi gì khi mở chiếc hộp nếu như ông không thể giải mã được những gì có bên trong nó.

Cuối cùng, vào năm 1845, sự tò mò của Moriss đã chiến thắng và ông đã phá khóa. Trong chiếc hộp là 3 tờ giấy với các ký tự đã được mã hóa và một bức thư Beale viết bằng tiếng Anh thông thường.

Bức thư tiết lộ sự thật về Beale, về chiếc hộp và bản mật mã. Nó giải thích rằng vào tháng 4 năm 1817, gần 3 năm trước khi Beale lần đầu tiên gặp Moriss, Beale và 29 người khác đã tham gia một cuộc hành trình xuyên nước Mỹ.

Sau khi đi qua những vùng đất săn bắn giàu có của vùng đồng cỏ Viễn Tây, họ đã đến Santa Fe, và sống cả mùa đông trong một _thị trấn Mehicô nhỏ._ tháng 3, họ tiến lên phía bắc và bắt đầu lần theo dấu vết của một đàn bò rừng lớn, hạ gục được nhiều con suốt dọc đường. Sau đó, theo lời Beale, họ đã gặp may:

Một ngày, trong khi theo dấu vết lũ bò, cả bọn hạ trại trong một khe núi nhỏ, chừng 250 đến 350 dặm về phía bắc của Santa Fe.

Họ cột ngựa lại và khi đang chuẩn bị bữa tối, một người trong bọn đã phát hiện ra bên trong khe nứt của các tảng đá có dấu hiệu của vàng. Sau khi đưa nó cho những người khác xem, được xác nhận đúng là vàng, và kết quả tự nhiên là tất cả đều cực kỳ phấn khích.

Tiếp đó bức thư giải thích Beale và bạn bè ông với sự giúp đỡ của một bộ lạc địa phương, đã khai thác cả vùng trong vòng 18 tháng sau đó, và họ đã kiếm được một lượng vàng rất lớn và bạc cũng được tìm thấy ở gần đó.

Trong lúc ấy, họ thống nhất rằng của cải mà họ mới kiếm được cần phải được chuyển đến một nơi an toàn, và họ đã quyết định mang nó trở về chôn cất tại một địa điểm bí mật ở Virginia quê nhà.

Năm 1820, Beale đến Lynchburg cùng với số vàng bạc kiếm được, và ông đã tìm được một nơi thích hợp để cất giấu nó. Đó cũng chính là dịp ông trú tại khách sạn Washington lần đầu tiên và làm quen với Moriss. Khi ra đi vào cuối mùa đông, Beale nhập bọn trở lại với bạn bè, họ vẫn tiếp tục khai thác trong suốt thời gian ông vắng mặt.

Sau đó 18 tháng nữa, Beale trở lại Lynchburg để bổ sung thêm vào kho báu của mình. Lần này còn có thêm một lý do nữa:

_Trước khi tạm biệt bạn bè của mình ở vùng đồng cỏ, chúng tôi được khuyên là, nếu có tai nạn nào đó xảy ra với bản thân chúng tôi thì kho báu quá bí mật như vậy sẽ không thể đến với những người thân của mình nếu không trù tính trước cho những bất trắc như vậy. Vì vậy, tôi được giao lựa chọn một người nào đó thực sự đáng tin cậy, nếu tìm được và được cả nhóm chấp thuận, thì người đó sẽ được ủy thác thực hiện những ý nguyện của họ đối với phần của cải tương ứng của mỗi người._

Beale tin rằng Moriss là một người đàn ông liêm chính, chính vì vậy mà ông đã tin tưởng giao phó cho Moriss chiếc hộp có chứa 3 tờ giấy đã được mã hóa mà ngày nay được gọi là bản mật mã của Beale.

Mỗi tờ đều chứa hàng dãy các con số – được in lại trong các hình ảnh minh họa, và nếu giải mã được các con số này chắc sẽ tìm ra tất cả những chi tiết có liên quan; tờ giấy đầu tiên mô tả vị trí cất giấu kho báu, tờ giấy thứ hai liệt kê số lượng kho báu và tờ thứ 3 là danh sách họ hàng của những người sẽ được nhận phần trong kho báu.

Khi Moriss đọc được tất cả những điều này thì đã 23 năm trôi qua kể từ lần cuối cùng ông gặp Thomas Beale. Cho rằng Beale và bạn bè của ông đã chết, Moriss cảm thấy có trách nhiệm phải tìm ra kho vàng và chia nó cho họ hàng của họ.

Tuy nhiên, không có chìa khóa mà Beale đã hứa, ông buộc phải giải mã từ con số không, một công việc đã khiến ông đau đầu trong suốt 20 năm sau, và cuối cùng thì ông đã thất bại.

Năm 1862, ở tuổi 84, Moriss biết rằng mình đã gần đất xa trời, và rằng ông phải chia sẻ bí mật về bản mật mã của Beale, nếu không thì mọi hy vọng thực hiện ý nguyện của Beale sẽ đi theo ông xuống mồ. Moriss giao phó việc đó cho một người bạn, song không may là thân thế của người này vẫn còn là một điều bí ẩn.

Tất cả những gì chúng ta biết về người bạn của Moriss đó là ông ta chính là người đã viết cuốn sách nhỏ vào năm 1885, vì vậy sau đây, tôi sẽ gọi ông một cách đơn giản là _tác giả._ Tác giả lý giải lý do phải che giấu danh tính của mình trong cuốn sách nhỏ như sau:

Tôi đoán trước rằng những giấy tờ này sẽ có một sức lan truyền rất lớn và để tránh bị tấn công bởi một số lượng thư từ khổng lồ đến từ khắp nơi trong Hợp chủng quốc, đặt ra đủ các loại câu hỏi, và yêu cầu trả lời mà nếu định làm thì sẽ tốn toàn bộ thời gian của tôi, và chỉ làm thay đổi đặc tính công việc của tôi mà thôi, nên tôi đã quyết định không công bố danh tính, sau khi đảm bảo với tất cả những ai quan tâm rằng tôi đã nói ra tất cả những gì tôi biết và rằng tôi không hề thêm bớt một từ nào vào những nội dung trong cuốn sách này.

Để bảo vệ danh tính của mình, tác giả đã yêu cầu James B. Ward, một ủy viên đáng kính của hội đồng địa phương và là kiểm soát viên của hạt đường bộ làm đại diện và là người xuất bản cho mình.

Tất cả những gì chúng ta biết về câu chuyện lạ lùng về bản mật mã của Beale đều ở trong cuốn sách nhỏ này và chính nhờ tác giả mà chúng ta có được bản mật mã và những lời kể của Moriss về câu chuyện này.

Thêm vào đó, tác giả cũng là người giải mã thành công bản mật mã thứ 2 của Beale. Giống như bản mật mã thứ nhất và thứ 3, bản mật mã thứ 2 cũng chỉ có một trang gồm toàn các con số, và tác giả đã giả định rằng mỗi số biểu thị cho một chữ cái.

Tuy nhiên, số các con số lại vượt quá số các chữ cái trong bảng chữ cái, nên tác giả nhận ra rằng ông đang phải đương đầu với một loại mật mã, trong đó sử dụng một vài số để biểu thị cùng một chữ cái.

Loại mật mã thỏa mãn tiêu chuẩn này được gọi là _mật mã sách – book cipher,_ trong đó một cuốn sách hoặc một đoạn văn bản bất kỳ nào đó chính là chìa khóa mã.

Đầu tiên, người mã hóa cần phải đánh số mỗi từ trong văn bản khóa mã – _key text._ Như vậy, mỗi số sẽ thay thế cho chữ cái đầu tiên của từ tương ứng. 1For 2example, 3if 4the 5sender 6and 7receiver 8agreed 9that 10this 11sentence 12were 13to 14be 15the 16keytext, 17then 18every 19word 20would 21be 22numerically 23labeled, 24each 25number 26providing 27the 28basis 29for 30encryption. – Ví dụ, nếu người gửi và người nhận thỏa thuận rằng câu này là văn bản khóa mã, thì mỗi từ sẽ được đánh số, mỗi số sẽ là cơ sở để mã hóa.

Sau đó, thiết lập một bảng gắn mỗi số với chữ cái đầu tiên của từ tương ứng: 1 = f 2 = e 3 = i 4 = t 5 = s 6 = a 7 = r 8 = a 9 = t 10 = t 11 = s 12 = w 13 = t 14 = b 15 = t 16 = k 17 = t 18 = e 19 = w 20 = w 21 = b 22 = n 23 = l 24 = e 25 = n 26 = p 27 = t 28 = b 29 = f 30 = e Một bức thư giờ đã có thể được mã hóa bằng cách thay thế các chữ cái trong văn bản thường bằng các con số theo bảng trên.

Trong bảng này, chữ cái thường _f_ sẽ được thay thế bằng số _1,_ và chữ cái thường _e_ được thay thế bằng các số _2, 18, 24_ hoặc _30._ Vì văn bản khóa mã của chúng ta là một câu ngắn nên ta không có các số thay thế cho các chữ cái hiếm gặp, như _x_ và _z,_ song chúng ta có đủ các số thay thế để mã hóa từ _beale,_ đó là `14-2-8-23-18`. Nếu người nhận có một bản của văn bản khóa mã thì việc giải mã là rất đơn giản.

Tuy nhiên, nếu một bên thứ 3 chỉ bắt được văn bản mật mã thì việc giải mã phụ thuộc vào chuyện có xác định được văn bản khóa mã hay không.

Tác giả của cuốn sách nhỏ viết, _Với ý tưởng này, tôi đã thử kiểm tra với mọi cuốn sách mà tôi có thể kiếm được, bằng cách đánh số các chữ cái của nó và so sánh với các con số trong những bản viết tay của Beale; tuy nhiên, tất cả đều vô ích cho đến khi bản Tuyên ngôn Độc lập đã cho tôi đầu mối đối với một trong 3 bản mật mã, và làm sống lại mọi hy vọng của tôi._

image: https://nhavan.org/anh/van/le-chiffre-indechiffrable-05.jpg

Bản Tuyên ngôn Độc lập được lấy làm văn bản khóa mã cho bản mật mã thứ 2 của Beale, và bằng việc đánh số các từ trong bản Tuyên ngôn là có thể giải mã được nó. Hình ảnh minh họa trình bày trang đầu tiên của bản Tuyên ngôn Độc lập, cứ 10 từ được đánh số một lần để giúp người đọc hình dung việc giải mã diễn ra như thế nào.

Hình ảnh minh họa trình bày bản mật mã với số đầu tiên là _115,_ và từ thứ 115 trong bản Tuyên ngôn là _instituted,_ như vậy số đầu tiên biểu thị chữ _i._ Số thứ 2 trong bản mật mã là _73,_ chữ cái thứ 73 trong Tuyên ngôn là _hold,_ nên số thứ 2 biểu thị cho chữ _h._ Và đây là toàn bộ bản giải mã, được in trong cuốn sách nhỏ:

_Tôi đã để kho báu ở hạt Bedford, cách Buford khoảng 4 dặm, trong một cái hố hay hầm ở sâu dưới lòng đất khoảng 6 bộ, các điều khoản dưới đây, cùng thuộc về những người có tên trong tờ giấy số 3, gồm:_

_Kho thứ nhất gồm 1014 pound vàng và 3812 pound bạc, được nhập kho vào tháng 11 năm 1819._

_Kho thứ hai được làm vào tháng 12 năm 1281 bao gồm 1907 pound vàng và 1288 pound bạc;_

_Còn có cả đá quý đổi ra từ bạc ở St. Louis để vận chuyển cho an toàn, trị giá 13.000 dollar._

Tất cả những của cải trên được để trong những thùng sắt, nắp đậy bằng sắt. Hầm được lát thô bằng đá và các thùng đựng đặt trên đá và thùng nọ đặt trên thùng kia. Tờ giấy số _1_ mô tả chính xác vị trí của hầm nên tìm ra nó không có khó khăn gì.

Điều đáng lưu ý là có một số lỗi nhỏ trong bản mật mã. Chẳng hạn, bản giải mã có từ _4 dặm_ – _four miles,_ dựa vào từ thứ 95 trong bản Tuyên ngôn Độc lập bắt đầu bằng chữ _u._ Tuy nhiên, từ thứ 95 lại là từ _in_alienable._ Điều này có thể là do sự bất cẩn của Beale trong khi mã hóa, hoặc cũng có thể là do trong bản Tuyên ngôn mà Beale có, từ thứ 95 là _un_alienable,_ có xuất hiện ở một số bản vào thời kỳ đầu thế kỷ XIX.

Dù thế nào thì việc giải mã thành công này rõ ràng là đã cho thấy giá trị của kho báu – ít nhất là 20 triệu dollar tính theo giá vàng hiện nay.

Sẽ lại chẳng có gì đáng ngạc nhiên, một khi tác giả biết được giá trị của kho báu, ông càng dành nhiều thời gian để phân tích 2 bản mật mã còn lại, đặc biệt là bản mật mã thứ nhất mô tả vị trí của kho báu. Tuy đã cố gắng không mệt mỏi, nhưng tác giả vẫn thất bại, và 2 bản mật mã chẳng mang lại điều gì cho ông ngoài sự buồn phiền:

_When, in the course of human events, it becomes 10 necessary for one people to dissolve the political bands which 20 have connected them with another, and to assume among the 30 powers of the earth, the separate and equal station to 40 which the laws of nature and of natures God entitle 50 them, a decent respect to the opinions of mankind requires 60 that they should declare the causes which impel them to 70 the separation._

_We hold these truths to be self–evident, 80 that all men are created equal, that they are endowed 90 by their Creator with certain inalienable rights, that among these 100 are life, liberty and the pursuit of happiness; That to 110 secure these rights, governments are instituted among men, deriving their 120 just powers from the consent of the governed; That whenever 130 any form of government becomes destructive of these ends, it 140 is the right of the people to alter or to 150 abolish it, and to institute a new government, laying its 160 foundation on such principles and organizing its powers in such 170 form, as to them shall seem most likely to effect 180 their safety and happiness. Prudence, indeed, will dictate that governments 190 long established should not be changed for light and transient 200 causes; and accordingly all experience hath shewn, that mankind are 210 more disposed to suffer, while evils are sufferable, than to 220 right themselves by abolishing the forms to which they are 230 accustomed._

_But when a long train of abuses and usurpations, 240 pursuing invariably the same object evinces a design to reduce them 250 under absolute despotism, it is their right, it is their 260 duty, to throw off such government, and to provide new 270 Guards for their future security. Such has been the patient 280 sufferance of these Colonies; and such is now the necessity 290 which constrains them to alter their former systems of government. 300 The history of the present King of Great Britain is 310 a history of repeated injuries and usurpations, all having in 320 direct object the establishment of an absolute tyranny over these 330 States. To prove this, let facts be submitted to a 340 candid world._

Chính vì mất thời gian vào công việc nghiên cứu trên mà tôi bị sa sút từ chỗ đang giàu có sung túc đến cảnh bần hàn, làm cho những người mà tôi có trách nhiệm bảo vệ phải đau khổ, bất chấp sự phản đối của họ.

Cuối cùng thì tôi cũng phải mở mắt ra trước cảnh sống khốn khó của họ và tôi đã quyết định ngay lập tức và vĩnh viễn cắt đứt mọi liên hệ với câu chuyện này và chuộc lại những sai lầm của mình, nếu có thể.

Để làm được điều đó, cách tốt nhất là tránh thật xa sự cuốn hút của nó, vì vậy tôi quyết định công bố rộng rãi toàn bộ câu chuyện, và cất được gánh nặng trách nhiệm với ông Moriss.

Chính vì vậy, các bản mật mã này cùng với mọi chi tiết của câu chuyện mà tác giả biết đã được công bố vào năm 1885. Mặc dù một lần hỏa hoạn đã đốt cháy hầu hết các cuốn sách trong kho, song những quyển còn nguyên vẹn đã gây náo động ở Lynchburg.

Trong số những kẻ săn tìm kho báu hăng hái nhất bị quyến rũ bởi bản mật mã của Beale có anh em nhà Hart, George và Clayton.

Trong nhiều năm, họ đã nghiên cứu 2 bản mật mã còn lại, sử dụng nhiều cách giải mã khác nhau, và có lúc họ tưởng như là mình đã tìm ra lời giải. Một cách giải mã sai đôi khi cũng có thể dẫn đến một số từ đúng trong một biển các từ vô nghĩa, điều này đã khuyến khích người giải mã tạo ra đủ thứ cảnh báo để bào chữa cho những từ vô nghĩa đó.

Đối với một người quan sát vô tư thì bản mật mã này chỉ là điều mơ ước chứ ngoài ra chẳng có ý nghĩa gì cả, song với một kẻ săn tìm kho báu mê muội thì nó lại hoàn toàn có nghĩa. Một trong những bản giải mã thử nghiệm của Hart đã xúi giục họ dùng chất nổ để khai quật một địa điểm; nhưng khốn thay, cái hố đào được đó chẳng có vàng bạc gì.

Mặc dù Clayton Hart đã bỏ cuộc vào năm 1912 nhưng George vẫn tiếp tục cho đến năm 1952. Còn một fan cuồng nhiệt nữa của Beale là Hiram Herbert, Jr. Người này lần đầu tiên quan tâm đến chuyện này vào năm 1923 và sự ám ảnh của ông ta còn kéo dài cho đến tận những năm 1970. Nhưng những cố gắng của ông cũng không có kết quả gì.

Các nhà giải mã chuyên nghiệp cũng tham gia vào cuộc truy tìm kho báu của Beale. Herbert O. Yardley, người sáng lập ra Văn phòng Mật mã U.S – ngày nay là Phòng Đen của Mỹ – vào cuối Thế chiến I, cũng bị bản mật mã Beale cuốn hút giống như đại tá William Friedman, một nhân vật quan trọng bậc nhất trong lĩnh vực giải mã của Mỹ trong suốt nửa đầu thế kỷ XX.

Khi còn phụ trách Lực lượng Tình báo Tín hiệu, Friedman đã sử dụng bản mật mã của Beale như là một phần trong chương trình huấn luyện, chủ yếu là vì, như vợ ông kể, ông tin rằng mật mã này có _sự sáng tạo ma quỷ, được thiết kế đặc biệt để mê hoặc những người đọc thiếu cảnh giác._ Kho lưu trữ Friedman, được lập ra sau cái chết của ông vào năm 1969 tại Trung tâm Nghiên cứu George C. Marshall, thường được các nhà sử học quân sự tới tham khảo, song phần lớn các vị khách lại là những người hâm mộ Beale, với hy vọng học hỏi được một vài chỉ dẫn của người đàn ông vĩ đại này.

Gần đây hơn, một trong những nhân vật quan trọng trong cuộc săn tìm kho báu của Beale là Carl Hammer, giám đốc tin học của Sperry Univac đã nghỉ hưu và một trong những người đi tiên phong trong việc giải mã bằng máy tính.

Theo Hammer, _bản mật mã của Beale đã lôi cuốn ít nhất là 10% những bộ óc phân tích mật mã giỏi nhất trên cả nước. Nhưng không một chút nào trong những nỗ lực đó phải hối tiếc. Việc làm này – dù là những phương hướng dẫn tới ngõ cụt – đã được đền đáp một cách xứng đáng bằng cách làm cho khoa học máy tính phát triển và ngày càng tinh diệu._ Hammer là thành viên sáng lập của Hiệp hội Kho báu và Mật mã Beale, được thành lập trong những năm 1960 để khuyến khích sự quan tâm đến câu chuyện đầy bí ẩn này.

Ban đầu, Hiệp hội yêu cầu bất kỳ thành viên nào khám phá ra kho báu đều phải chia sẻ nó với các thành viên khác, nhưng nghĩa vụ này xem ra đã hạn chế rất nhiều người đi tìm kho báu Beale tham gia và vì vậy mà Hiệp hội đã bỏ đi điều kiện này.

Mặc cho những nỗ lực kết hợp của Hiệp hội, của những người săn tìm kho báu nghiệp dư lẫn những nhà giải mã chuyên nghiệp, bản mật mã thứ nhất và thứ ba của Beale vẫn còn là một bí ẩn trong suốt một thế kỷ, và vàng, bạc, đá quý vẫn chưa thấy tăm hơi đâu.

Rất nhiều cố gắng giải mã xoay quanh bản Tuyên ngôn Độc lập, là chìa khóa để giải mã thành công bản mật mã thứ 2. Tuy việc đánh số một cách đơn giản các từ trong bản Tuyên ngôn không mang lại điều gì hữu ích cho bản mật mã thứ nhất và thứ 3, song các nhà giải mã vẫn thử các phương cách khác nhau, chẳng hạn như đánh số từ dưới lên hoặc đánh số xen kẽ, song đến nay vẫn không có kết quả.

Một vấn đề là bản mật mã thứ nhất có một con số rất lớn là số _2906,_ trong khi đó bản Tuyên ngôn chỉ có 1.322 từ. Các cuốn sách và văn bản khác cũng được xem như là những chìa khóa mã tiềm năng, và rất nhiều nhà giải mã cũng đã nghĩ đến khả năng về một hệ thống mã hóa hoàn toàn khác.

Bạn có thể ngạc nhiên trước sức mạnh không thể phá nổi của mật mã Beale, đặc biệt là khi nhớ rằng trước lúc chúng ta tạm rời cuộc chiến triền miên giữa các nhà tạo mã và giải mã thì các nhà giải mã đang ở thế thượng phong.

Babbage và Kasiski đã tìm ra cách hóa giải mật mã Vigenère, và các nhà tạo mã đang phải vật lộn để tìm kiếm một loại mật mã khác thay thế cho nó.

Vậy bằng cách nào mà Beale lại có thể gây ra được chuyện động trời đến như vậy? Câu trả lời là các bản mật mã của Beale đã được tạo ra trong hoàn cảnh đã đem lại một lợi thế rất to lớn cho các nhà tạo mã.

Việc này chỉ liên quan đến 3 bức thư và vì chúng gắn với một kho báu có giá trị đến như vậy nên Beale có thể đã chuẩn bị một văn bản chìa khóa đặc biệt cho bản mật mã thứ nhất và thứ ba. Thực tế, nếu văn bản chìa khóa được chính Beale sáng tác ra, thì điều này có thể giải thích vì sao việc nghiên cứu những tác phẩm đã xuất bản không thể phát hiện ra nó.

Chúng ta có thể tưởng tượng rằng Beale đã tự viết một bài tiểu luận gồm 2.000 từ về chủ đề săn bò rừng mà chỉ có một bản duy nhất.

Chỉ người nào có trong tay bài tiểu luận đó, tức bản chìa khóa duy nhất, mới có thể giải được bản mật mã thứ nhất và thứ ba của Beale.

Chính Beale đã nói rằng ông ta đã đưa chìa khóa mã _tận tay một người bạn_ ở St. Louis, song nếu người bạn đó đã đánh mất hoặc hủy chìa khóa mã đó thì các nhà giải mã có thể sẽ không bao giờ hóa giải được các bản mật mã của Beale.

Tạo ra một văn bản chìa khóa mã cho một bức thư thì an toàn hơn nhiều so với việc sử dụng chìa khóa là một cuốn sách đã xuất bản, song điều đó có ý nghĩa thực tế chỉ nếu người gửi có thời gian để tạo ra văn bản chìa khóa và chuyển nó cho người nhận đã định. Đó là những yêu cầu không khả thi đối với những liên lạc có tính thường nhật.

Trong trường hợp của Beale, ông ta có thể đã sáng tác ra văn bản chìa khóa vào những lúc rỗi rãi, rồi chuyển nó cho người bạn ông ở St. Louis bất cứ khi nào ông tình cờ đi ngang qua và sau đó nó được gửi qua bưu điện vào một thời điểm thích hợp trong tương lai, khi kho báu cần được thu hồi.

Một thuyết khác giải thích về sức mạnh không thể phá nổi của Beale đó là tác giả cuốn sách đã thay đổi chúng một cách có cân nhắc trước khi cho xuất bản. Có lẽ tác giả chỉ muốn buộc chìa khóa mã, mà rõ ràng là nó đang ở trong tay người bạn của Beale ở St. Louis, phải lộ diện.

Nếu ông xuất bản chính xác bản mật mã thì người bạn đó có thể giải được mã, rồi đi chiếm đoạt kho vàng, và những nỗ lực của tác giả sẽ chẳng được đền đáp gì.

Tuy nhiên, nếu bản mật mã bị thay đổi đi thì người bạn đó cuối cùng cũng sẽ nhận ra rằng ông ta phải cần đến sự giúp đỡ của tác giả và sẽ liên lạc với nhà xuất bản Ward và người này sẽ thông báo cho tác giả. Tác giả sau đó có thể trao bản mật mã chính xác để đổi lấy một phần của kho báu.

Cũng có thể kho báu đã được tìm thấy từ rất nhiều năm trước, và người khám phá ra nó đã lấy mang đi mà không bị người dân địa phương bắt gặp. Những người mê Beale theo trường phái âm mưu thì cho rằng Cơ quan An ninh Quốc gia – NSA – đã tìm thấy kho báu.

Các cơ quan mật mã của Chính phủ trung ương của Mỹ có thể sử dụng những máy tính mạnh nhất cùng với một số bộ não xuất sắc nhất thế giới, họ có thể đã khám phá ra điều gì đó về những bản mật mã mà tất cả những người khác không thể vượt qua.

Việc không công bố có lẽ là để giữ gìn danh tiếng tối mật của NSA – có người cho rằng NSA không phải là chữ viết tắt của Cơ quan An ninh Quốc gia mà là của _Never Say Anything_ – Không bao giờ nói gì – hoặc _No Such Agency_ – Không có cơ quan nào như vậy.

Cuối cùng, chúng ta không thể loại trừ khả năng các bản mật mã của Beale chỉ là một trò lừa đảo tinh vi, và rằng Beale chưa bao giờ tồn tại.

Những người hoài nghi thì cho rằng tác giả ẩn danh này, lấy cảm hứng từ cuốn _Con bọ bằng vàng_ của Poe, đã hư cấu nên toàn bộ câu chuyện và xuất bản cuốn sách để kiếm lợi từ lòng tham của những người khác. Những người ủng hộ cho thuyết này đã tìm thấy những sơ hở và sự không thống nhất trong câu chuyện về Beale.

Chẳng hạn, theo cuốn sách thì bức thư của Beale được để trong hộp sắt và được cho là viết vào năm 1822, có chứa từ _stampede_ – sự chạy tán loạn, song từ này mãi đến năm 1834 mới được thấy xuất hiện trên các bản in.

Tuy nhiên, cũng hoàn toàn có thể là từ này đã rất thông dụng ở miền Viễn Tây hoang dã trước đó rất nhiều và Beale có thể đã học được từ này trong những chuyến chu du của mình.

Một trong số những người không tin đầu tiên đó là nhà tạo mã Louis Kruh, người tuyên bố đã tìm thấy bằng chứng chứng tỏ tác giả cuốn sách cũng chính là người đã viết các bức thư của Beale, bức thư được cho là gửi từ St. Louis và bức trong chiếc hộp sắt.

Ông đã tiến hành phân tích từ ngữ trong nguyên bản do tác giả viết và từ ngữ do Beale viết để tìm sự tương đồng giữa chúng.

Kruh đã so sánh các tiêu chí như tỷ lệ các câu bắt đầu bằng từ _The,_ _Of_ và _And,_ và số dấu phảy và dấu chấm phẩy trung bình trong mỗi câu, và cách viết – như việc sử dụng câu phủ định, bị động phủ định, động từ nguyên thể, mệnh đề quan hệ… Ngoài từ ngữ của tác giả và các bức thư của Beale, ông cũng phân tích bài viết của 3 người Virginia khác ở thế kỷ XIX.

Trong số 5 bài viết đó thì bài viết của tác giả và của Beale gần như tương tự nhau, cho thấy chúng có thể được viết bởi cùng một người. Nói cách khác, điều đó cho thấy tác giả đã làm giả các bức thư của Beale và bịa ra toàn bộ câu chuyện.

Trong khi đó, nhiều nguồn khác lại chứng tỏ bản mật mã của Beale là có thực. Thứ nhất, nếu các bản mật mã không thể phá được này là trò lừa bịp thì có thể suy ra rằng kẻ lừa bịp đó lựa chọn các con số ít hoặc không có gì đáng lưu ý. Tuy nhiên, các con số ở đây lại tạo ra các hình mẫu phức tạp khác nhau.

Một trong các hình mẫu này có thể tìm thấy bằng cách sử dụng chìa khóa mã là bản Tuyên ngôn Độc lập để giải bản mật mã thứ nhất.

Nó không mang lại một từ nào có nghĩa mà chỉ là một dãy các chữ cái như _abfdefghiijklmmnohpp._ Mặc dù đây không phải là một danh sách các chữ cái hoàn chỉnh, song chắc chắn không phải là ngẫu nhiên. James Gillogly thuộc Hiệp hội Mật mã Mỹ không tin rằng bản mật mã của Beale là xác thực.

Tuy nhiên, theo đánh giá của ông thì xác suất để dãy này xuất hiện một cách tình cờ chỉ nhỏ hơn một phần trăm triệu triệu, điều này cho thấy trong bản mật mã thứ nhất có tồn tại một nguyên tắc mã hóa nhất định.

Có một thuyết cho rằng bản Tuyên ngôn thực sự là chìa khóa mã, song bản mã hóa đó lại được mã hóa một lần nữa; nói cách khác, bản mật mã thứ nhất của Beale được mã hóa bằng một quá trình 2 bước, hay còn gọi là siêu mã hóa.

Nếu đúng như vậy thì dãy chữ cái này có thể đã được sắp đặt như là một dấu hiệu khích lệ, một sự gợi ý rằng bước mã hóa đầu tiên đã được hoàn tất thành công.

Một bằng chứng nữa ủng hộ cho tính chân thực của những bản mật mã Beale đến từ việc nghiên cứu lịch sử. Có thể sử dụng những nghiên cứu này để kiểm chứng câu chuyện về Thomas Beale.

Peter Viemeister, một nhà sử học địa phương, đã thu thập và cho in rất nhiều nghiên cứu trong cuốn _Kho báu của Beale – Lịch sử một bí ẩn._ Viemeister bắt đầu bằng việc đặt câu hỏi liệu có bằng chứng nào chứng tỏ Thomas Beale thực sự tồn tại hay không.

Sử dụng tài liệu về điều tra dân số năm 1790 và các tài liệu khác, Viemeister đã xác định được có vài Thomas Beale sinh tại Virginia và có nhân thân thích hợp với những chi tiết đã biết.

Viemeister cũng đã thử kiểm tra những chi tiết khác trong cuốn _Các giấy tờ của Beale…,_ chẳng hạn như hành trình của Beale đến Santa Fe và việc ông khám phá ra vàng. Chẳng hạn, một truyền thuyết của người Cheyenne – một bộ lạc da đỏ – vào khoảng năm 1820 có kể về vàng và bạc được lấy từ miền Viễn Tây và được giấu trong rặng Núi phía Đông.

Hơn nữa, trong danh sách lưu của bưu cục vào năm 1820 ở St. Louis có cái tên _Thomas Beall,_ điều này cũng phù hợp với tuyên bố trong cuốn sách nói rằng Beale đã từng đi qua thành phố này vào năm 1820 trong chuyến trở lại miền Viễn Tây sau khi rời Lynchburg. Cuốn sách cũng nói rằng Beale đã gửi một lá thư từ St. Louis vào năm 1822.

Như vậy, câu chuyện về các bản mật mã của Beale dường như là có cơ sở, và vì vậy nó vẫn tiếp tục lôi cuốn các nhà giải mã và những kẻ săn tìm kho báu, như Joseph Jancik, Marilyn Parsons và con chó Muffin của họ.

Vào tháng 2 năm 1983, họ đã bị phạt vì tội _xâm phạm một lăng mộ,_ sau khi bị bắt gặp đang đào bới bên trong nghĩa trang của Nhà thờ Mountain View vào lúc nửa đêm. Chẳng phát hiện được gì ngoài một chiếc quan tài, họ đã phải sống nốt phần còn lại của kỳ nghỉ cuối tuần trong nhà tù của hạt và cuối cùng là bị phạt 500 dollar.

Những kẻ đào mộ nghiệp dư này còn có thể tự an ủi mình khi biết rằng Mel Fisher, một người săn tìm kho báu chuyên nghiệp, đã từng kiếm được 40 triệu dollar vàng từ chiếc thuyền chiến _Nuestra Seíora de Atocha_ bị đắm của Tây Ban Nha mà ông đã tìm ra ở Key West, Florida vào năm 1985, cũng chẳng khá hơn họ là mấy.

Tháng 11 năm 1989, Fisher nhận được thông tin từ một chuyên gia về Beale ở Florida, nói rằng kho báu của Beale được giấu ở Nhà máy xay Graham thuộc hạt Budford, Virginia. Được ủng hộ bởi một nhóm các nhà đầu tư giàu có, Fisher đã mua một mảnh đất dưới cái tên Mr. Voda để tránh gây sự chú ý. Sau một thời gian dài đào bới, ông đã không tìm được gì.

Một số kẻ săn kho báu đã từ bỏ hy vọng hóa giải được 2 bản mật mã còn lại và thay vào đó, họ tập trung tìm đầu mối từ bản mật mã đã được giải mã.

Chẳng hạn, cùng với việc mô tả giá trị của kho báu, bức mật mã còn chỉ ra rằng nó được cất giấu ở nơi _cách Buford chừng 4 dặm,_ địa danh này có lẽ muốn nói là thị trấn Buford, hoặc cụ thể hơn, là Quán trọ Buford, nằm ở trung tâm của tấm bản đồ trong hình ảnh minh họa.

Bức mật mã cũng nói rằng _hầm được lát thô bằng đá,_ nên rất nhiều người đã tìm kiếm dọc theo Nhánh sông Goose, một nguồn cung cấp đá tảng rất dồi dào.

Mùa hè nào khu vực này cũng thu hút những người tràn trề hy vọng, một số được trang bị các máy dò kim loại, số khác đi cùng với những nhà chiêm tinh hay những nhà ngoại cảm.

Gần thị trấn Budford có rất nhiều cửa hàng cho thuê dụng cụ, kể cả các máy đào công nghiệp. Nông dân địa phương thì lại không mấy niềm nở với những vị khách không mời này, vì họ thường xâm phạm đất đai, phá hoại hàng rào và đào những cái hố lớn.

Sau khi đọc xong câu chuyện về các bản mật mã của Beale, biết đâu có thể chính bạn cũng nảy ra ham muốn theo đuổi thách thức này cũng nên. Sự cám dỗ của một loại mật mã chưa thể phá nổi của thế kỷ XIX cộng với một kho báu trị giá 20 triệu dollar thật khó mà cưỡng lại được.

Tuy nhiên, trước khi bạn khởi hành truy tìm kho báu, hãy lưu ý đến lời khuyên của tác giả cuốn sách nhỏ:

Trước khi công bố câu chuyện này, tôi xin có một vài lời nói với những ai có thể sẽ quan tâm tới nó, và đưa ra một lời khuyên nhỏ đúc rút từ những kinh nghiệm cay đắng của bản thân.

Đó là, chỉ nên cống hiến khoảng thời gian có thể dành ra từ công việc chính đáng của mình cho công việc này, còn nếu không thể dành được chút thời gian nào thì đừng dính dáng gì đến nó… Một lần nữa, đừng bao giờ, như tôi đã làm, hy sinh cả bản thân mình và sự quan tâm đến gia đình mình cho một thứ mà có thể chỉ là ảo ảnh; nhưng, như tôi đã nói, khi công việc một ngày của bạn đã xong và bạn ngồi thoải mái bên lò sưởi ấm áp, thì dành một chút thời gian để suy nghĩ đến nó cũng chẳng hại gì và biết đâu có thể bạn sẽ được đền đáp.

image: https://nhavan.org/anh/bia/0001-0657.jpg