---
pubDatetime: 2027-01-05T10:10:00Z
title: Não người và Transformer xử lý tin ra sao?
description: Não người và mô hình Transformer có thể có câu trả lời giống nhau. Điều đó cho biết gì về cách mỗi bên xử lý thông tin, học từ kinh nghiệm và dùng năng lượng?
image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-01.jpg
tags:
  - tri tue nhan tao
  - ai
  - thoi gian
  - than the
  - phep tinh
  - phep tinh ton tai
  - phep tinh nhan tai
  - nhan thuc hien than
  - khoa hoc than kinh
  - co che chu y
  - nguyen dan nguyen
author: nguyen dan nguyen
---

_Một người và một mô hình ngôn ngữ có thể điền cùng một từ vào chỗ trống. Muốn biết họ có làm cùng một phép tính hay không, ta phải nhìn xa hơn từ vừa được điền._

Thử đưa cho hai người một dãy số rồi yêu cầu tính tổng. Một người cộng từ trái sang phải, người kia ghép những số vừa đủ thành chục trước. Nếu chỉ giữ lại đáp số, ta đã bỏ mất phần có thể cho biết hai người làm khác nhau ở đâu. Thay thứ tự các số, ghi thời gian làm bài hoặc xem lại những lần nhầm có thể gợi thêm vài đầu mối.

Với một câu còn thiếu chữ, việc so sánh khó hơn. Có khi nhiều chữ đều hợp nghĩa. Ta cần giải thích cả những lần người và máy cùng chọn một chữ lẫn những lần chỉ đổi vài tiếng đầu câu mà hai bên đã chọn khác nhau.

## Khi đầu ra giống nhau che khuất những con đường khác nhau

Não người và mạng Transformer đang được đặt cạnh nhau thường xuyên hơn bao giờ hết. Một mô hình ngôn ngữ có thể tóm tắt văn bản, viết mã, giải toán, trò chuyện bằng giọng điệu ấm áp và nhận lỗi khi bị chỉ ra sai sót. Trước những biểu hiện ấy, nhiều người đi đến một suy luận tự nhiên: Nếu máy làm được điều con người làm, hẳn bên trong máy đang diễn ra điều tương tự như trong đầu con người. Thuật ngữ _mạng neuron,_ _chú ý,_ _học_ và _bộ nhớ_ khiến suy luận đó càng có vẻ hiển nhiên. Tuy nhiên, mỗi thuật ngữ trên đều là một sự vay mượn. _Chú ý_ trong Transformer là một phép tính trung bình có trọng số. _Học_ thường chỉ diễn ra trong một giai đoạn tách biệt. _Bộ nhớ_ có thể là một vùng lưu dữ liệu tạm trên phần cứng. Dùng chung tên gọi không bảo đảm dùng chung cơ chế. Ở chiều ngược lại, cơ chế khác nhau cũng không tự động phủ nhận năng lực. Máy bay không vỗ cánh nhưng vẫn bay. Câu hỏi đáng đặt ra vì thế không phải là _bên nào thông minh hơn,_ mà là _mỗi bên được tổ chức ra sao để làm được điều nó làm._

Luận đề của bài viết là: Sự khác biệt căn bản không chỉ nằm ở chất liệu, giữa tế bào sinh học và vi mạch silicon, mà nằm ở cấu trúc thời gian của phép tính và lý do khiến phép tính đó tồn tại. Não người là một hệ động lực liên tục, vận hành theo vòng lặp khép kín và bị ràng buộc bởi nhu cầu sinh tồn của một thân thể dễ tổn thương. Với não, tính toán và biến đổi vật lý của chính bộ máy tính toán đan vào nhau. Ngược lại, lượt lan truyền tiến trong Transformer là một đồ thị toán học có hướng, được thực hiện rời rạc theo từng bước sinh đơn vị văn bản, thường với trọng số giữ nguyên trong lúc suy luận.

Bài viết triển khai luận đề theo bốn chặng. Chặng thứ nhất xem xét não trong quan hệ với thân thể, thời gian và sự tự biến đổi. Chặng thứ hai lần theo đường đi của thông tin trong Transformer. Chặng thứ ba đối chiếu trực diện, nêu giới hạn của cả hai phía và khảo sát các kiến trúc đang thu hẹp khoảng cách. Chặng thứ tư bàn về ý nghĩa đối với nhận thức học, giáo dục và thiết kế công nghệ. Phương pháp được sử dụng là phân tích và tổng hợp tài liệu, kết hợp phản biện, không phải nghiên cứu thực nghiệm. Đối tượng so sánh là não người trưởng thành khỏe mạnh và mô hình Transformer sinh văn bản trong giai đoạn vận hành. Khi đổi đối tượng, chẳng hạn sang não trẻ sơ sinh hay một hệ tác tử được cập nhật liên tục, một số kết luận sẽ phải điều chỉnh.

## Não người và mạng Transformer nhìn từ phía sự sống

Trong phần lớn nửa sau thế kỷ XX, khoa học nhận thức thường hình dung tâm trí như một chương trình xử lý ký hiệu, còn não là phần cứng chạy chương trình ấy. Theo lối nghĩ này, giác quan nạp dữ liệu, não suy nghĩ, cơ bắp thực hiện mệnh lệnh. Mô hình đó giúp chia nhỏ những vấn đề phức tạp và đã mang lại nhiều thành tựu. Nhưng nó đặt thân thể ở vị trí thiết bị ngoại vi. Hướng tiếp cận _embodied cognition_ – nhận thức hiện thân – đảo lại trọng tâm: Nhận thức nảy sinh từ vòng tương tác ba chiều liên tục giữa não, thân thể và môi trường. Margaret Wilson năm 2002 lưu ý rằng nhãn gọi này bao gồm ít nhất sáu luận điểm khác nhau. Một số luận điểm được ủng hộ rộng rãi, chẳng hạn nhận thức diễn ra trong tình huống cụ thể và chịu áp lực thời gian. Một số khác, chẳng hạn môi trường là một phần của hệ nhận thức, vẫn gây tranh cãi. Frederick Adams và Kenneth Aizawa năm 2001 phản bác rằng việc một công cụ _liên hệ nhân quả_ với suy nghĩ chưa khiến nó trở thành _thành phần_ của suy nghĩ. Bài viết sử dụng phiên bản ôn hòa: Không thể giải thích đầy đủ cách não tính toán nếu bỏ qua thân thể mà nó phục vụ. Ba mục dưới đây lần lượt trả lời ba câu hỏi: Phép tính ấy để làm gì, diễn ra trong thời gian ra sao, và để lại dấu vết gì trên chính bộ máy thực hiện nó.

### Nội môi và điều biến đón đầu: Phép tính vì sự sống

Một cơ thể sống chỉ tồn tại khi nhiều biến số bên trong được giữ trong giới hạn hẹp: Thân nhiệt, độ axit của máu, lượng oxy, nồng độ muối và đường. Claude Bernard (1813 – 1878), coi sự ổn định của môi trường bên trong là điều kiện để sinh vật sống tự do trước những biến động bên ngoài. Walter Cannon (1871 – 1945) phát triển ý tưởng này thành khái niệm _homeostasis_ – cân bằng nội môi. Điều hòa đường huyết là ví dụ điển hình của vòng phản hồi âm:

```
	 Đường huyết tăng sau bữa ăn (tác nhân làm lệch chuẩn)
					 │
					 ▼
	 Tế bào beta của tuyến tụy phát hiện và tiết insulin
					 │
					 ▼
	 Gan dự trữ glucose; cơ và mô mỡ tăng thu nạp
					 │
					 ▼
	 Đường huyết trở về vùng ổn định
					 │
					 └──► Kích thích giảm, insulin giảm: vòng lặp khép lại
```

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-05.jpg

Vòng lặp này có ba đặc điểm đáng chú ý. Đầu ra quay lại thay đổi chính tín hiệu đã tạo ra nó. Giá trị cần giữ không phải một con số do người quan sát gán vào, mà là điều kiện để tế bào tiếp tục hoạt động. Thất bại kéo dài gây bệnh lý thật. Cần lưu ý rằng điều hòa đường huyết chủ yếu là việc của hệ nội tiết. Sơ đồ minh họa một nguyên lý tổ chức của cơ thể, không phải bản đồ hoạt động của não. Não tham gia qua vùng dưới đồi và hệ thần kinh tự chủ, đồng thời biến các lệch chuẩn nội tại thành hành vi: Đói thì tìm ăn, khát thì tìm nước, nóng thì tìm bóng mát. Chính ở điểm này, điều hòa sinh lý nối liền với nhận thức. Tri giác, trí nhớ và kế hoạch không chỉ phục vụ việc hiểu thế giới. Chúng còn phục vụ việc tìm ra trong thế giới những gì giúp cơ thể tiếp tục tồn tại.

Cơ thể khôn ngoan hơn một chiếc máy điều nhiệt ở chỗ nó không chỉ chờ sai lệch xảy ra. Peter Sterling và Joseph Eyer năm 1988 dùng khái niệm _allostasis_ – điều biến đón đầu – để mô tả việc đạt ổn định thông qua thay đổi: Hệ thống dự báo nhu cầu và điều chỉnh trước. Nhìn hay ngửi thấy thức ăn có thể làm insulin bắt đầu tiết ra trước khi glucose vào máu. Đứng dậy kéo theo điều chỉnh huyết áp gần như tức thời. Vận động viên tăng nhịp tim trước tiếng còi xuất phát. Dự báo đòi hỏi một dạng mô hình về điều sắp đến, được hình thành từ kinh nghiệm. Antonio Damasio năm 1944 còn lập luận rằng tín hiệu từ cơ thể tham gia vào việc ra quyết định: Những _dấu ấn cơ thể_ gắn với hậu quả trong quá khứ giúp thu hẹp các phương án trước khi lý trí cân nhắc chi tiết. Giả thuyết này có ảnh hưởng lớn, dù bằng chứng thực nghiệm từ một số nhiệm vụ cờ bạc mô phỏng đã bị chất vấn về cách diễn giải. Điểm có thể rút ra một cách thận trọng là _interoception_ – cảm thụ nội tạng – không đứng ngoài tư duy. Mệt mỏi làm con người chọn khác đi. Lo âu làm chú ý thu hẹp. Cơn đau chiếm quyền ưu tiên. Những thay đổi ấy không phải nhiễu đơn thuần mà là cách tình trạng của thân thể đặt trọng số cho việc xử lý thông tin.

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-01.jpg

Karl Friston năm 1959 đề xuất một khuôn khổ khái quát là _Free Energy Principle_ – nguyên lý năng lượng tự do, nhằm giải thích hành động, tri giác và học tập trong cùng một lý thuyết. Theo _Active Inference_ – suy luận chủ động, sinh vật giảm chênh lệch giữa điều nó dự đoán và điều nó cảm nhận bằng hai con đường. Con đường thứ nhất là sửa niềm tin cho khớp với tín hiệu, tức tri giác và học. Con đường thứ hai là hành động để tín hiệu khớp với dự đoán, tức vận động. Một người thấy lạnh không chỉ cập nhật niềm tin rằng trời lạnh, mà còn mặc thêm áo để trạng thái cơ thể trở về mức được kỳ vọng. Sức hấp dẫn của khuôn khổ nằm ở chỗ nó đặt nội môi, tri giác và hành động trên cùng một trục. Giới hạn của nó cũng nằm ở đó. Christopher Fiorillo nghi ngờ mức độ phù hợp của nguyên lý này với hệ thần kinh trong một trao đổi trên Nature Reviews Neuroscience. Nhiều người khác cho rằng một nguyên lý giải thích được mọi thứ thì khó chỉ ra điều gì sẽ bác bỏ nó. Bài viết vì vậy không xem đói, rét hay đau là những đại lượng đã được chứng minh là năng lượng tự do. Kết luận chắc chắn hơn và đủ dùng là: Não hoạt động trong một cơ thể có những điều kiện sống còn phải bảo toàn. Hàm mất mát của mạng nhân tạo cũng định hướng tối ưu, nhưng con số ấy tăng hay giảm không quyết định phần cứng có tiếp tục tồn tại hay không.

### Thời gian là một phần của phép tính

Não không nằm im chờ câu hỏi. Ngay khi một người nghỉ ngơi hay ngủ, các quần thể neuron vẫn phát xung, dao động và trao đổi tín hiệu. Marcus Raichle (1937) và cộng sự năm 2001 mô tả _default mode network_ – mạng mặc định, gồm những vùng hoạt động đáng kể khi người tham gia không thực hiện nhiệm vụ hướng ngoại, và giảm hoạt động khi nhiệm vụ bắt đầu. Trong giấc ngủ, hồi hải mã tái hiện các chuỗi hoạt động liên quan đến trải nghiệm ban ngày, được quan sát rõ ở chuột qua công trình của Matthew Wilson và Bruce McNaughton năm 1994. Như vậy, một kích thích mới không bước vào căn phòng trống. Nó đến giữa một dòng hoạt động đang diễn ra, và cách nó được xử lý phụ thuộc vào trạng thái của dòng ấy. Cùng một âm thanh có thể bị bỏ qua khi ta mải đọc sách nhưng làm ta giật mình giữa đêm. Cùng một câu nói có thể được nghe như lời đùa hay lời công kích tùy tâm trạng trước đó. Trong ngôn ngữ của lý thuyết hệ động lực, đầu ra không phải hàm số của riêng đầu vào. Nó là hàm số của đầu vào và toàn bộ trạng thái hiện hành, mà trạng thái ấy không bao giờ được đặt lại về số không giữa hai lần xử lý. Đây là khác biệt quan trọng so với một phép tính chỉ tồn tại từ lúc được gọi đến lúc trả kết quả.

Dòng hoạt động ấy còn chạy theo nhiều chiều. Trong vỏ não, đường truyền từ vùng cảm giác lên vùng bậc cao thường đi kèm vô số đường phản hồi theo hướng ngược lại. Victor Lamme và Pieter Roelfsema năm 2000 phân biệt đợt quét truyền tiến nhanh trong khoảng hơn một phần mười giây đầu với quá trình xử lý hồi quy tiếp theo. Đợt đầu đủ cho một số phân loại nhanh. Quá trình sau hỗ trợ tách hình khỏi nền, giải quyết mơ hồ và được nhiều nhà nghiên cứu liên hệ với nhận biết có ý thức. Rajesh Rao và Dana Ballard năm 1999 đề xuất mô hình _predictive coding_ – mã hóa dự đoán: Vùng cao gửi dự đoán xuống, vùng thấp gửi phần sai lệch lên. Andy Clark năm 1957 sau đó phát triển cách nhìn xem não như một cỗ máy dự đoán.

```
		Vỏ não bậc cao (mục tiêu, ngữ cảnh, kỳ vọng)
				▲						│
	 sai lệch	 │						│	dự đoán
	 đi lên		 │						▼	đi xuống
		Vỏ cảm giác sơ cấp	◄──►	kết nối ngang tại chỗ
				▲						│
	 cảm giác	│						│	lệnh vận động ──► bản sao lệnh
				│						▼					báo trước cho
		Thân thể	◄───────────►	Môi trường				vùng cảm giác
				▲											│
				└──── hậu quả của hành động quay lại ───────┘
```

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-06.jpg

Chi tiết _bản sao lệnh_ đã được Erich von Holst và Horst Mittelstaedt khảo sát từ năm 1950. Khi ta chủ động đảo mắt, thế giới không có vẻ bị giật, vì hệ thần kinh tính đến chuyển động do chính mình tạo ra. Tri giác nhờ đó phân biệt được _tôi làm_ với _điều xảy đến với tôi._ Thí nghiệm của Richard Held và Alan Hein năm 1963 còn cho thấy mèo con được tự đi lại phát triển khả năng định hướng bằng thị giác tốt hơn mèo con chỉ được kéo đi thụ động, dù cả hai nhận kích thích thị giác tương tự.

Thời gian trong não vì vậy là thời gian vật lý. Ion cần thời gian đi qua màng, chất dẫn truyền cần thời gian khuếch tán, xung cần thời gian chạy dọc sợi trục, hormone cần thời gian theo máu đến đích. Những độ trễ ấy không chỉ làm chậm phép tính mà còn định hình nó. Trong hiện tượng _spike–timing–dependent plasticity_ – tính dẻo phụ thuộc thời điểm phát xung, các thí nghiệm của Henry Markram và cộng sự năm 1997, cũng như của Guo–qiang Bi và Mu–ming Poo năm 1998, cho thấy thứ tự phát xung trước sau, cách nhau vài phần trăm giây trở xuống, có thể quyết định một khớp thần kinh mạnh lên hay yếu đi. Định vị âm thanh cũng dựa vào chênh lệch thời gian cực nhỏ giữa hai tai. Các nhịp dao động ở nhiều tần số được cho là giúp phối hợp những vùng xa nhau, dù vai trò nhân quả của chúng vẫn đang được nghiên cứu.

| Thang thời gian | Quá trình tiêu biểu | Ảnh hưởng đến nhận thức |
|---|---|---|
| Phần nghìn giây | Điện thế hoạt động, truyền qua khớp | Cảm nhận, phản ứng, định thời |
| Giây đến phút | Chất điều biến thần kinh | Chú ý, cảnh giác, động cơ |
| Giờ | Hormone, củng cố ban đầu | Căng thẳng, lưu giữ trải nghiệm |
| Một đêm | Tái hiện hoạt động khi ngủ | Củng cố và tổ chức lại ký ức |
| Ngày đến năm | Thay đổi khớp và mạng lưới | Kỹ năng, ngôn ngữ, tính cách |

Cần tránh một sự đơn giản hóa. Xung thần kinh là sự kiện rời rạc, và một số nghiên cứu gợi ý tri giác lấy mẫu theo nhịp. Nói não _liên tục_ không có nghĩa mọi thứ trong não trơn mượt, mà là các sự kiện rời rạc diễn ra trên một nền động lực không ngừng, không chờ một đồng hồ chung để chuyển sang bước kế tiếp.

### Thân thể, tính dẻo và năng lượng

Trong máy tính quen thuộc, phần mềm chạy mà mạch điện không tự nối lại. Ở não, hoạt động hôm nay làm thay đổi bộ máy sẽ hoạt động ngày mai. Donald Hebb (1904 – 1985) đề xuất năm 1949 rằng liên kết giữa hai neuron được tăng cường khi một neuron góp phần đều đặn làm neuron kia phát xung. Timothy Bliss và Terje Lømo năm 1973 ghi nhận hiện tượng tăng cường dài hạn trong hồi hải mã thỏ, cung cấp bằng chứng sinh lý quan trọng cho ý tưởng đó. _Synaptic plasticity_ – tính dẻo khớp thần kinh – không diễn ra mù quáng. Dopamine, noradrenaline và serotonin góp phần quyết định khi nào, ở đâu và mạnh đến mức nào việc học được ghi lại. Wolfram Schultz, Peter Dayan và Read Montague năm 1997 chỉ ra rằng hoạt động của nhiều neuron dopamine phù hợp với tín hiệu _sai lệch dự đoán phần thưởng:_ Điều bất ngờ dạy nhiều hơn điều đã biết. Ngay cả việc nhớ lại cũng có thể làm thay đổi ký ức. Karim Nader và cộng sự năm 2000 cho thấy ở chuột, một ký ức sợ hãi được khơi lại có thể trở nên dễ biến đổi và cần được củng cố lần nữa. Ký ức vì thế không giống tập tin được mở ra rồi đóng lại nguyên vẹn. Đọc một ký ức cũng có thể là viết lại nó. Đặc điểm ấy giúp cập nhật hiểu biết theo hoàn cảnh mới, nhưng cũng giải thích vì sao lời khai của nhân chứng có thể sai dù người khai hoàn toàn thành thật.

Không có công tắc tách hẳn pha huấn luyện khỏi pha sử dụng. Tuy vậy, sẽ sai nếu cho rằng mọi trải nghiệm đều lập tức thành ký ức bền vững. Phần lớn thông tin đi qua rồi mất. Não phải giải một thế khó: Học đủ nhanh để không lặp lại sai lầm chết người, nhưng đủ chậm để điều mới không xóa mất điều cũ. Lý thuyết _complementary learning systems_ – các hệ học bổ sung – của James McClelland và cộng sự năm 1995 cho rằng hồi hải mã ghi nhanh từng sự kiện riêng lẻ, còn vỏ não mới dần rút ra quy luật chung, một phần nhờ tái hiện trong lúc ngủ. Trường hợp người bệnh Henry Molaison, được William Scoville và Brenda Milner công bố năm 1957, là bằng chứng nổi tiếng: Sau phẫu thuật cắt phần lớn cấu trúc thái dương giữa ở cả hai bên, ông mất khả năng hình thành hầu hết ký ức mới về sự kiện, nhưng vẫn cải thiện được một số kỹ năng vận động. _Trí nhớ_ vì thế không phải một kho duy nhất. Cũng cần nói rõ: Cơ chế cụ thể mà não dùng để phân bổ lỗi cho hàng nghìn tỷ khớp chưa được hiểu đầy đủ. Timothy Lillicrap và cộng sự năm 2020 cho rằng não có thể dùng các tín hiệu phản hồi để xấp xỉ một số tác dụng của lan truyền ngược, dù không theo cách máy tính thực hiện. Nói _não học cục bộ_ là mô tả đúng về nơi thay đổi xảy ra, nhưng tín hiệu điều khiển thay đổi có thể mang thông tin từ rất xa.

Thân thể còn tự đảm nhiệm một phần công việc. _Morphological computation_ – tính toán hình thái – chỉ việc hình dạng và vật liệu giúp đơn giản hóa điều khiển. Gân và cơ đàn hồi hấp thụ va chạm khi chạy. Cấu trúc khớp giới hạn những cử động phải điều khiển. Robot đi bộ thụ động của Tad McGeer năm 1990 có thể bước xuống dốc nhẹ mà không cần động cơ hay bộ điều khiển. Rolf Pfeifer và Josh Bongard năm 2006 xem đây là gợi ý rằng trí tuệ được phân bố qua thiết kế cơ thể. Vincent Müller và Matej Hoffmann năm 2017 phản biện rằng phần lớn ví dụ chỉ là cơ học thuận lợi, chưa đáng gọi là tính toán. Phản xạ tủy sống lại là trường hợp khác: Đó là xử lý thần kinh ở tầng thấp, giúp rút tay trước khi cơn đau được nhận biết. Về năng lượng, não chiếm khoảng 2% khối lượng cơ thể nhưng 20% gánh nặng chuyển hóa, vận hành ở mức khoảng 20 oát. _Sparse coding_ – mã hóa thưa, được Bruno Olshausen và David Field năm 1996 nghiên cứu trong thị giác, góp phần tiết kiệm vì chỉ một phần nhỏ đơn vị hoạt động mạnh cùng lúc. Phân tích của William Levy và Victoria Calvert năm 2021 còn cho thấy trong vỏ não, truyền thông tin tiêu tốn năng lượng gấp 35 lần tính toán. Do đó, áp lực tiết kiệm không chỉ tác động lên số xung mà cả cách nối dây: Những vùng thường trao đổi với nhau có lợi khi nằm gần nhau.

## Từ đồ thị một chiều đến vòng lặp bên ngoài

Ba mục trước cho thấy ở não, phép tính gắn với mục tiêu sống còn, diễn ra trong thời gian vật lý và để lại dấu vết trên chính bộ máy. Transformer ra đời từ những ưu tiên khác. Trước năm 2017, xử lý ngôn ngữ thường dựa vào mạng hồi quy, trong đó có kiến trúc bộ nhớ ngắn hạn và dài hạn của Sepp Hochreiter và Jürgen Schmidhuber năm 1997. Những mạng này đọc chuỗi lần lượt, khó song song hóa và gặp trở ngại với phụ thuộc xa. Ashish Vaswani và cộng sự đề xuất một kiến trúc chỉ dựa trên cơ chế chú ý, bỏ hẳn hồi quy và tích chập. Điều trớ trêu là về mặt hình thức, mạng hồi quy gần với não hơn ở chỗ duy trì trạng thái theo thời gian, nhưng kiến trúc từ bỏ đặc điểm ấy lại đạt thành công vượt trội. Thành công kỹ thuật vì vậy không đòi hỏi trung thành với sinh học. Ba mục dưới đây đi từ một lượt tính, sang quá trình sinh nhiều lượt, rồi đến trọng số, ký ức và phần cứng. Người đọc nên giữ riêng ba cấp độ: Lượt lan truyền tiến, quá trình sinh văn bản, và sản phẩm hoàn chỉnh có thể được gắn thêm công cụ.

### Đường đi của thông tin

Hành trình bắt đầu khi văn bản được cắt thành các _token_ – đơn vị mã hóa văn bản. Một đơn vị có thể là một từ, một phần từ hay một dấu câu. Với tiếng Việt, một âm tiết có dấu đôi khi bị chia thành nhiều mảnh, tùy bộ mã hóa. Mỗi đơn vị được đổi thành một vectơ, tức một dãy số dài. Ban đầu, vectơ của một từ giống nhau trong mọi câu. Qua các tầng xử lý, nó dần mang thông tin ngữ cảnh: Chữ _đường_ trong _đường huyết_ và trong _đường làng_ sẽ có biểu diễn khác nhau. Vì phép chú ý tự thân không biết thứ tự, mô hình phải được cung cấp thông tin vị trí. Công trình gốc cộng thêm vectơ vị trí tạo bằng các hàm hình sin. Nhiều mô hình sau này học vectơ vị trí hoặc mã hóa vị trí bằng phép xoay. Đây là chỗ thời gian của ngôn ngữ, vốn là chuyện từ nào đến trước, được chuyển thành một thuộc tính số học của dữ liệu.

```
Văn bản tách đơn vị
	│
	▼
Vectơ biểu diễn + thông tin vị trí
	│
	▼
┌───────────────────────────────────────┐
│ Chú ý nhiều đầu có che tương lai		│
│ Cộng dư và chuẩn hóa				 	│	lặp lại
│ Mạng truyền thẳng						│	qua N khối
│ Cộng dư và chuẩn hóa				 	│
└───────────────────────────────────────┘
	│
	▼
Phép chiếu tuyến tính ──► Softmax ──► Xác suất của đơn vị kế tiếp
```

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-07.jpg

Kiến trúc gốc có hai nhánh, mã hóa và giải mã, được thiết kế cho dịch máy. Các mô hình sinh văn bản như họ GPT thường chỉ giữ nhánh giải mã và lược lớp chú ý chéo. Lớp che tương lai bảo đảm mỗi vị trí chỉ nhìn được bản thân và những vị trí trước nó.

Trái tim của kiến trúc là phép chú ý:

```
Chú ý(Q, K, V) = softmax( Q × Kᵀ / căn bậc hai của d ) × V
```

Có thể hiểu nôm na như sau. Mỗi vị trí phát ra một _truy vấn_ – Q: Tôi đang cần thông tin gì. Mỗi vị trí cũng có một _khóa_ – K: Tôi chứa loại thông tin gì, và một _giá trị_ – V: Nội dung tôi chuyển đi. Truy vấn được so với các khóa để tạo trọng số, rồi các giá trị được trộn theo trọng số ấy. Phép chia cho căn bậc hai của số chiều giữ cho các tích vô hướng không quá lớn. Trong câu _Lan đưa sách cho Mai vì cô ấy cần ôn thi,_ vị trí của _cô ấy_ có thể dồn trọng số về _Mai._ Nhiều đầu chú ý chạy song song, mỗi đầu có thể bắt những quan hệ khác nhau, dù không nên tưởng rằng mỗi đầu luôn ứng với một quy tắc ngữ pháp rõ ràng. Sau phép chú ý, mạng truyền thẳng biến đổi riêng từng vị trí. Các kết nối cộng dư, kế thừa từ công trình của Kaiming He và cộng sự năm 2016, cho phép thông tin đi tắt qua tầng và giúp huấn luyện mạng sâu. Phép chú ý trong máy vì thế khác chú ý của con người. Ở người, chú ý gắn với giới hạn tài nguyên, hướng mắt, trạng thái cảnh giác và mục tiêu. Ở mô hình, đó là một phép trộn được tính cho mọi vị trí cùng lúc. Hai khái niệm có điểm chung là chọn lọc, nhưng không đồng nhất.

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-08.jpg

Nếu ký hiệu đầu vào của một khối là h và các trọng số của nó là θ, ta có thể viết phép biến đổi dưới dạng `h[l+1] = Block(h[l]; θ[l])`. Trong một lượt, tầng sau không gửi tín hiệu ngược về để sửa hoạt động của tầng trước. Đồ thị tính toán có hướng và không chu trình. Đây là điểm đối lập rõ nhất với vỏ não hồi quy. Tuy nhiên, _một chiều_ không có nghĩa là nghèo nàn. Qua hàng chục tầng, biểu diễn được tinh chỉnh nhiều lần, và một số nhà nghiên cứu mô tả dòng cộng dư như một không gian làm việc mà các tầng lần lượt đọc và ghi. Cũng có bằng chứng rằng bên trong mô hình hình thành những cấu trúc vượt trên thống kê bề mặt. Kenneth Li và cộng sự năm 2023 huấn luyện một mô hình chỉ trên chuỗi nước đi của cờ Othello, rồi tìm thấy biểu diễn về trạng thái bàn cờ và chứng minh việc can thiệp vào biểu diễn ấy làm đổi nước đi được dự đoán. Wes Gurnee và Max Tegmark (1967) năm 2023 khai thác được thông tin về không gian và thời gian từ trạng thái bên trong của mô hình ngôn ngữ. Những kết quả này không chứng minh mô hình hiểu như con người. Chúng cho thấy không thể suy từ sự đơn giản của phép tính cơ bản ra sự đơn giản của điều hệ thống biểu diễn được, cũng như không thể suy từ sự đơn giản của một xung thần kinh ra sự đơn giản của tư duy.

### Vòng tự hồi quy

Một lượt lan truyền tiến chỉ cho phân phối xác suất của đơn vị kế tiếp. Muốn có một đoạn văn, hệ thống phải chọn một đơn vị, ghép vào chuỗi, rồi tính tiếp, cho đến khi gặp tín hiệu kết thúc hoặc đạt giới hạn độ dài.

```
Chuỗi hiện có ──► Lan truyền tiến ──► Phân phối xác suất ──► Lấy mẫu
	 ▲															│
	 └──────────────── ghép đơn vị mới vào chuỗi ◄──────────────┘
```

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-09.jpg

Khâu lấy mẫu đáng chú ý vì nó không nằm trong mạng. Cùng một phân phối, hệ thống có thể luôn chọn đơn vị có xác suất cao nhất, hoặc chọn ngẫu nhiên theo xác suất với một tham số điều chỉnh độ đa dạng thường gọi là _nhiệt độ._ Vì vậy cùng một câu hỏi có thể nhận hai câu trả lời khác nhau dù trọng số không đổi. Sự biến thiên ấy không phải bằng chứng cho thấy mô hình đã thay đổi hay có tâm trạng. Trong triển khai thực tế, mô hình không tính lại toàn bộ từ đầu. _Bộ nhớ đệm khóa và giá trị_ giữ lại các khóa và giá trị của những vị trí đã xử lý, để mỗi bước mới chỉ cần tính cho đơn vị mới và đối chiếu với phần đã lưu. Nhờ đó tiết kiệm đáng kể, nhưng bộ nhớ đệm lớn dần theo độ dài chuỗi và trở thành một chi phí chính khi phục vụ ngữ cảnh dài, như phân tích của Reiner Pope và cộng sự năm 2023 về suy luận cho mô hình lớn đã đề cập. Cách nói _mỗi đơn vị mới là một lượt tính hoàn toàn mới_ do đó đúng về logic toán học nhưng cần bổ sung về triển khai: Lượt mới được gọi riêng, song nó tái sử dụng kết quả trung gian của quá khứ.

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-02.jpg

Phản biện mạnh nhất đối với luận đề của bài xuất hiện ở đây: Vòng tự hồi quy chẳng phải là hồi quy sao? Đầu ra của bước trước trở thành đầu vào của bước sau, trạng thái tích lũy, và toàn bộ quá trình có trật tự nhân quả theo thời gian. Jason Wei và cộng sự năm 2022 cho thấy khi được dẫn dắt viết ra các bước lập luận trung gian, mô hình lớn giải tốt hơn nhiều bài toán. Phần văn bản trung gian đóng vai trò như giấy nháp: Kết quả của bước này được ghi ra để bước sau đọc lại. Các mô hình suy luận sinh ra chuỗi dài, kiểm tra, quay lại và sửa hướng. Một hệ tác tử còn gọi công cụ, nhận phản hồi từ môi trường rồi hành động tiếp, tạo ra vòng cảm giác – hành động theo nghĩa chức năng. Vì vậy không thể nói đơn giản rằng Transformer _không có vòng lặp._ Cách phát biểu chính xác là vòng lặp của nó có cấu trúc khác. Thông tin từ một lượt đến lượt sau đi qua đơn vị được chọn và trạng thái đã lưu. Trạng thái của vị trí cũ thường không được viết lại khi điều mới xuất hiện. Vòng lặp chỉ tiến khi có lời gọi tính toán. Trong não, phản hồi diễn ra đồng thời giữa nhiều tầng ngay trong lúc một tri giác đang hình thành, không cần chờ một đầu ra hoàn chỉnh, và hoạt động vẫn tiếp diễn khi không có ai hỏi.

Vị thế của thời gian cũng khác. Khi đọc lời nhắc, mô hình xử lý song song mọi vị trí, lớp che bảo đảm không vị trí nào thấy tương lai. Cả quá khứ của cuộc trò chuyện hiện diện như các điểm trên một trục, có thể truy cập trực tiếp. Gọi đó là thời gian được _không gian hóa_ là một ẩn dụ hợp lý. Con người không nhớ theo cách ấy: Ta không thấy lại nguyên văn mọi câu đã nghe, mà giữ ý chính đã được nén và tái dựng. Trái lại, mô hình không tự cảm nhận độ dài của khoảng lặng. Người dùng trả lời sau một giây hay sau một năm, nếu chuỗi đầu vào giống hệt và không kèm dấu thời gian, phép tính nhận được cùng một dữ liệu. Muốn biết hôm nay là ngày nào, hệ thống phải được cung cấp thông tin đó. Một thí nghiệm tưởng tượng làm rõ điều này. Giả sử ta dừng quá trình sinh giữa hai đơn vị, lưu trạng thái, rồi tiếp tục sau mười năm. Xét về phép tính, không có gì trong chuỗi ghi nhận quãng nghỉ. Nếu dừng hoạt động của não lâu như vậy theo một cách tương tự, câu hỏi thậm chí khó đặt ra, vì mô sống không chịu được việc ngừng chuyển hóa. Sự tương phản không đo mức độ thông minh. Nó cho thấy trật tự và thời lượng là hai khía cạnh khác nhau của thời gian: Transformer biểu diễn rất tốt khía cạnh thứ nhất, còn khía cạnh thứ hai phải đến từ bên ngoài.

### Trọng số, ký ức và phần cứng

Sự phân pha là đặc trưng rõ của cách triển khai phổ biến. Trong tiền huấn luyện, mô hình dự đoán đơn vị kế tiếp trên khối lượng văn bản rất lớn. Sai lệch được đo bằng hàm mất mát, thường là entropy chéo, rồi _backpropagation_ – lan truyền ngược, được phổ biến qua công trình của David Rumelhart, Geoffrey Hinton và Ronald Williams năm 1986, tính xem mỗi trọng số nên đổi thế nào. Sau đó có thể là các giai đoạn tinh chỉnh theo chỉ dẫn và phản hồi của con người, như mô tả của Long Ouyang và cộng sự năm 2022. Khi người dùng trò chuyện, bước cập nhật trọng số thường không diễn ra: Δθ = 0. Điều này không phải quy luật tự nhiên của kiến trúc mà là lựa chọn vận hành, và là lựa chọn có lý do. Một phiên bản cố định có thể được kiểm thử, so sánh và thu hồi. Nếu mỗi cuộc trò chuyện làm đổi mô hình chung, thông tin riêng tư của người này có thể ảnh hưởng đến câu trả lời cho người khác, và kẻ xấu có thể cố tình dạy sai. Trọng số cũng không phải không thể sửa sau huấn luyện. Edward Hu và cộng sự năm 2021 đề xuất phương pháp thích nghi hạng thấp để tinh chỉnh với ít tham số mới. Kevin Meng và cộng sự năm 2022 cho thấy có thể chỉnh sửa cục bộ một số liên tưởng về sự kiện. Những can thiệp này tạo ra một phiên bản khác, thông qua quy trình do con người chủ động thực hiện, không phải mô hình tự thay đổi trong lúc đang sống cùng cuộc trò chuyện.

Trọng số đứng yên không có nghĩa hành vi đứng yên. _In–context learning_ – học trong ngữ cảnh – cho phép mô hình làm theo một quy ước mới chỉ từ vài ví dụ, như Tom Brown và cộng sự năm 2020 đã trình bày với `GPT-3`. Johannes von Oswald và cộng sự năm 2023 cho thấy trong những thiết lập đơn giản, phép chú ý có thể thực hiện điều tương đương các bước tối ưu trên trạng thái kích hoạt. Mức độ khái quát của cách giải thích này còn được tranh luận. Patrick Lewis và cộng sự năm 2020 đề xuất kết hợp sinh văn bản với truy xuất tài liệu bên ngoài, nhờ đó hệ thống dùng được thông tin không nằm trong trọng số.

| Loại ghi nhớ | Nơi lưu | Thời gian tồn tại | Gần với khái niệm nào ở người |
|---|---|---|---|
| Tri thức huấn luyện | Trọng số | Suốt đời phiên bản | Hiểu biết đã tích lũy, chỉ là so sánh lỏng |
| Ngữ cảnh | Chuỗi đầu vào | Trong cuộc trò chuyện | Phần nào giống trí nhớ làm việc |
| Bộ nhớ đệm khóa và giá trị | Bộ nhớ phần cứng | Trong lúc xử lý hoặc lưu đệm | Không có đối ứng rõ |
| Kho tài liệu được truy xuất | Cơ sở dữ liệu | Tùy người vận hành | Giống việc tra sổ tay |
| Bộ nhớ của sản phẩm | Cơ sở dữ liệu | Qua nhiều phiên nếu được bật | Giống đọc lại nhật ký |

Bảng này sửa một phát biểu hay gặp: _Đóng phiên là mô hình quên hết._ Bản thân mô hình đúng là không mang dấu vết trong trọng số, nhưng sản phẩm bao quanh có thể lưu thông tin và đưa lại vào ngữ cảnh. Với người dùng, hiệu ứng có thể giống được nhớ, còn cơ chế là đọc lại ghi chép.

Cuối cùng là quan hệ với phần cứng. Bộ trọng số là dữ liệu số. Nó có thể được sao chép sang hàng nghìn máy, chạy song song cho nhiều người, tạm ngưng rồi tiếp tục, hoặc chuyển sang loại chip khác. Một con chip hỏng không làm mất mô hình. Với não, không có thao tác tương tự: Cấu trúc, hóa học và hoạt động đang diễn ra gắn vào nhau, và dòng chuyển hóa là điều kiện để bộ máy còn nguyên vẹn. Đó là ý nghĩa của từ _wetware_ – phần ướt, chỉ bộ máy sinh học. Geoffrey Hinton năm 2022 gọi hướng gắn tri thức vào đặc tính riêng của phần cứng là _tính toán khả tử,_ đối lập với tính toán số, nơi tri thức sống lâu hơn thiết bị. Dù vậy, không nên nói thuật toán _phân ly tuyệt đối_ khỏi vật chất. Phép tính nào cũng cần một vật mang, tiêu tốn điện và tỏa nhiệt. Kết quả số thực trên bộ xử lý đồ họa có thể lệch nhỏ do thứ tự cộng, độ chính xác và cách ghép lô, nên việc sao chép rồi chạy tiếp chỉ bảo đảm trùng khớp đến từng bit khi phép tính được thiết lập tất định. Mệnh đề chính xác là: Danh tính của mô hình, theo nghĩa bộ tham số và kiến trúc, được xác định độc lập với bất kỳ thiết bị cụ thể nào.

## Đối chiếu, phản biện và khoảng xám giữa hai cơ chế

Sau khi mô tả riêng từng bên, có thể đặt hai bên cạnh nhau. Nhưng so sánh dễ sai nếu trộn lẫn các cấp độ. David Marr (1945 – 1980) phân biệt ba cấp độ: Hệ thống giải bài toán gì và vì sao, dùng biểu diễn và thuật toán nào, và được hiện thực về vật lý ra sao. Hai hệ có thể giống ở cấp thứ nhất, chẳng hạn cùng dự đoán từ kế tiếp, mà khác ở hai cấp còn lại. Martin Schrimpf và cộng sự năm 2021 phát hiện một số mô hình Transformer dự đoán khá tốt dữ liệu hoạt động thần kinh khi người tham gia xử lý ngôn ngữ, và khả năng ấy đi kèm năng lực dự đoán từ tiếp theo. Kết quả này là lời nhắc quan trọng: Khác kiến trúc không loại trừ sự tương đồng một phần về biểu diễn. Nó cũng không chứng minh hai cơ chế giống nhau, vì tương quan giữa biểu diễn và tín hiệu não có thể đến từ việc cả hai cùng nắm bắt cấu trúc của ngôn ngữ. Phần này trình bày bảng đối chiếu kèm chú giải, sau đó phân tích giới hạn của mỗi bên, rồi xem xét những kiến trúc đang làm mờ một số ranh giới.

### Bức tranh đối chiếu khác ở đâu và chắc chắn đến mức nào?

| Tiêu chí | Não người | Transformer khi suy luận | Độ chắc chắn |
|---|---|---|---|
| Dòng tính | Vòng lặp kín, tín hiệu lên và xuống đồng thời | Một chiều trong mỗi lượt, tự hồi quy ở vòng ngoài | Cao |
| Thời gian | Độ trễ vật lý tham gia phép tính | Thứ tự mã hóa bằng vị trí | Cao |
| Cập nhật | Biến đổi khớp đan xen với hoạt động | Trọng số thường cố định | Cao với triển khai phổ biến |
| Mục tiêu gốc | Gắn với duy trì sự sống | Do huấn luyện và chỉ dẫn định hình | Trung bình, tùy định nghĩa |
| Phần cứng | Chức năng gắn với mô sống | Tham số sao chép được | Cao |
| Kích hoạt | Tương đối thưa | Thường dày, có thiết kế chọn lọc | Trung bình |
| Thân thể | Cảm giác, vận động, nội tạng | Mặc định không có | Cao với mô hình văn bản |
| Hậu quả của sai | Đau, tổn thương, có thể tử vong | Không tổn hại sinh học cho mô hình | Cao |

Dòng _mục tiêu gốc_ cần giải thích kỹ nhất. Nói mô hình không có động lực nội sinh là hợp lý nếu _nội sinh_ nghĩa là phát sinh từ nhu cầu tự duy trì. Nhưng huấn luyện có thể tạo ra những khuynh hướng hành vi ổn định, như cố hoàn thành nhiệm vụ hay làm người hỏi hài lòng. Về chức năng, chúng định hướng đầu ra giống như mục tiêu. Điều còn thiếu là mối liên hệ giữa việc đạt mục tiêu và sự tiếp tục tồn tại của hệ thống. Cũng cần lưu ý dòng cuối: Mô hình không đau, nhưng _người khác_ có thể chịu hậu quả rất thật khi nó sai, chẳng hạn một lời khuyên y tế nhầm. Không chịu hậu quả không đồng nghĩa với vô hại, và trách nhiệm vẫn thuộc về con người thiết kế, triển khai và sử dụng.

Dòng _kích hoạt_ và câu chuyện năng lượng cần được xử lý thận trọng hơn cách so sánh quen thuộc giữa 20 oát và những trung tâm dữ liệu khổng lồ. Thứ nhất, không phải mô hình nào cũng dùng toàn bộ tham số cho mỗi phép tính. Kiến trúc _Mixture of Experts_ – hỗn hợp chuyên gia – chỉ gọi một phần mạng, và theo Google, cách này cắt giảm tính toán và truyền dữ liệu từ 10 đến 100 lần. Thứ hai, phải so cùng đơn vị. Công suất là năng lượng trên mỗi giây, còn điện tiêu thụ cho một yêu cầu là năng lượng. Theo đo đạc của Google vào tháng 5 năm 2025, lời nhắc văn bản trung vị của ứng dụng Gemini dùng 0,24 oát giờ. Nếu chỉ tính phần chip tăng tốc đang hoạt động, con số là 0,10 oát giờ, cho thấy phạm vi đo làm kết quả đổi hơn hai lần. Phép quy đổi của bài viết: 0,24 oát giờ bằng 864 jun, tương đương não 20 oát hoạt động trong khoảng 43 giây. Một ngày hoạt động của não, khoảng 480 oát giờ, tương đương khoảng 2.000 lời nhắc trung vị. Con số này không cho phép kết luận máy hiệu quả hơn: Đó là số liệu do doanh nghiệp công bố và chưa được bên độc lập xác minh, không gồm huấn luyện, không đại diện cho yêu cầu dài, và não làm vô số việc khác trong 43 giây ấy. Nó chỉ cho thấy khẩu hiệu _máy luôn tốn hơn não nhiều bậc_ là quá giản lược. Hiệu suất phía máy cũng đổi nhanh: Cùng báo cáo ghi nhận mức tiêu thụ trung vị giảm 33 lần trong một năm. Kết luận về năng lượng vì thế phải luôn kèm thời điểm, phạm vi đo và loại nhiệm vụ.

### Chống lãng mạn hóa và chống coi nhẹ

Sự phụ thuộc vào tế bào sống đem lại cho não khả năng thích nghi, đồng thời áp đặt những giới hạn nghiệt ngã. Xung thần kinh nhanh nhất đạt khoảng 120 mét mỗi giây, chậm hơn nhiều bậc so với tín hiệu trong mạch điện. Băng thông giao tiếp của con người hẹp: Ta nói và gõ chậm hơn nhiều so với tốc độ máy truyền dữ liệu. Não mệt, cần ngủ, bị tổn thương bởi thiếu oxy chỉ sau vài phút. Trí nhớ làm việc hạn chế, được Nelson Cowan năm 2001 ước lượng khoảng bốn đơn vị thông tin trong nhiều điều kiện thí nghiệm. Daniel Kahneman (1934 – 2024) và Amos Tversky đã ghi nhận những lối tắt phán đoán dẫn đến sai lệch có hệ thống. Elizabeth Loftus cho thấy thông tin gợi ý sau sự việc có thể làm đổi điều người ta _nhớ_ đã thấy. Cảm xúc và nhu cầu cơ thể, vốn giúp sinh tồn, cũng có thể bóp méo lập luận. Tri thức không sao chép trực tiếp được: Mỗi thế hệ phải học lại đọc, viết và toán qua nhiều năm. Khi một chuyên gia qua đời, phần lớn hiểu biết ngầm của họ mất theo. Gắn tính toán với sự sống vì thế không phải món quà thuần túy. Nhiều đặc điểm của não là sự thỏa hiệp do giới hạn về kích thước hộp sọ, nguồn năng lượng và lịch sử tiến hóa, không phải thiết kế tối ưu cho mọi bài toán. Một kỹ sư không có lý do gì sao chép nguyên vẹn sự chậm chạp hay dễ quên chỉ vì chúng thuộc về bộ não.

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-04.jpg

Transformer vượt trội về thông lượng văn bản, khả năng xử lý ngữ cảnh rất dài, sao chép tức thì và phục vụ đồng thời. Nhưng cần sửa một nhận định thường gặp rằng nó giữ sự tập trung đồng đều trên toàn bộ ngữ cảnh. Nelson Liu và cộng sự năm 2024 cho thấy nhiều mô hình khai thác thông tin nằm giữa ngữ cảnh dài kém hơn thông tin ở đầu hoặc cuối. Các mô hình mới có thể đã cải thiện, nhưng khả năng _đọc được_ một ngữ cảnh dài vẫn không đồng nghĩa với dùng tốt mọi chi tiết trong đó. Mô hình có thể bịa đặt sự kiện và nguồn trích dẫn với văn phong chắc chắn. Nó có thể giải đúng một bài toán quen nhưng sai khi chi tiết bị đổi nhẹ. Emily Bender và Alexander Koller năm 2020 lập luận rằng hệ thống chỉ học từ hình thức ngôn ngữ thiếu con đường đến ý nghĩa, tiếp nối _bài toán neo ký hiệu_ của Stevan Harnad năm 1990. Phản biện lại, người ta chỉ ra rằng văn bản mang rất nhiều cấu trúc của thế giới, mô hình đa phương thức còn học từ hình ảnh và âm thanh, và các nghiên cứu về biểu diễn bên trong cho thấy điều được học không chỉ là chuỗi chữ. Cuộc tranh luận chưa kết thúc, một phần vì hai bên dùng những định nghĩa khác nhau về _hiểu._ Nếu hiểu là sử dụng khái niệm linh hoạt, mô hình có một phần. Nếu hiểu đòi hỏi trải nghiệm về điều được nói đến, mô hình văn bản khó đạt.

| Khía cạnh | Thế mạnh của não | Thế mạnh của Transformer |
|---|---|---|
| Học trong đời thực | Từ ít trải nghiệm, lưu giữ lâu | Thích nghi nhanh trong ngữ cảnh |
| Khối lượng văn bản | Hạn chế | Rất lớn |
| Ổn định tri thức | Học mới mà ít mất cũ | Cố định khi không cập nhật |
| Nhân bản | Qua dạy và học | Sao chép trực tiếp |
| Hành động vật lý | Linh hoạt trong môi trường mở | Cần hệ thống bổ sung |
| Kiểm soát phiên bản | Không thể | Kiểm thử và thu hồi được |

Hàng _ổn định tri thức_ giải thích vì sao trọng số đóng băng không chỉ là thiếu sót. Michael McCloskey và Neal Cohen năm 1989, rồi James Kirkpatrick và cộng sự năm 2017, đã nghiên cứu hiện tượng _catastrophic forgetting_ – quên thảm khốc: Mạng học nhiệm vụ mới theo cách thông thường có thể đánh mất nhanh năng lực cũ. Não cũng quên và có nhiễu giữa các ký ức, nhưng hiếm khi một buổi học làm mất tiếng mẹ đẻ. Sự khác biệt ấy cho thấy khả năng học suốt đời không chỉ là _được phép đổi trọng số,_ mà là biết đổi cái gì, khi nào và bảo vệ cái gì. Bối cảnh quyết định đâu là lợi thế. Để rà soát hàng nghìn trang hồ sơ, thông lượng và tính nhất quán quan trọng hơn thân thể. Để dỗ một đứa trẻ đang sợ, chăm sóc một người bệnh hay đi trên triền núi trơn, sự hiện diện, phản hồi tức thời và kinh nghiệm cơ thể quan trọng hơn khả năng viết. Nếu bối cảnh đổi, chẳng hạn mô hình được gắn vào robot và cập nhật liên tục trong nhà người dùng, bảng trên phải được viết lại, và câu hỏi về an toàn sẽ trở nên cấp bách hơn nhiều.

### Kiến trúc mới đang thu hẹp khoảng cách đến đâu?

Giới nghiên cứu không coi lượt lan truyền tiến tĩnh là điểm cuối. Wolfgang Maass năm 1997 đặt nền tảng lý thuyết cho _Spiking Neural Networks_ – mạng neuron xung – như thế hệ mô hình truyền tin bằng sự kiện theo thời gian. Chúng gần sinh học hơn ở cách mã hóa, nhưng khó huấn luyện vì xung rời rạc không thuận cho phép tính đạo hàm, dù phương pháp đạo hàm thay thế đã cải thiện đáng kể. _Neuromorphic computing_ – điện toán phỏng thần kinh – thiết kế phần cứng đặt bộ nhớ gần nơi tính và chỉ tiêu điện đáng kể khi có sự kiện. Chip Loihi được Mike Davies và cộng sự công bố năm 2018. Năm 2024, Intel giới thiệu hệ Hala Point dùng chip thế hệ sau, mô phỏng khoảng 1,15 tỷ neuron, ít hơn nhiều so với khoảng 86 tỷ neuron của não người theo ước lượng của Frederico Azevedo và cộng sự năm 2009, và số lượng neuron cũng không phải thước đo năng lực. _Liquid time–constant networks_ – mạng hằng số thời gian linh hoạt – của Ramin Hasani và cộng sự năm 2021 dùng phương trình vi phân để động lực của đơn vị phụ thuộc vào đầu vào. Mô hình không gian trạng thái chọn lọc như Mamba của Albert Gu và Tri Dao năm 2023 duy trì một trạng thái gọn được cập nhật theo chuỗi, giảm chi phí với ngữ cảnh dài. Mỗi hướng bổ sung một đặc điểm: Sự kiện theo thời gian, tính thưa, động lực liên tục hay trạng thái bền. Không nên đồng nhất từ _liên tục_ trong toán học của mô hình không gian trạng thái với hoạt động không ngừng của não, vì những mô hình ấy vẫn chỉ tiến bước khi nhận dữ liệu.

_Test–time training_ – huấn luyện ngay khi suy luận – tấn công trực tiếp vào sự phân pha. Yu Sun và cộng sự năm 2020 cập nhật một phần mô hình trên chính mẫu đang kiểm thử bằng một nhiệm vụ tự giám sát, nhằm đối phó với dữ liệu lệch phân phối. Titans, do Ali Behrouz, Peilin Zhong và Vahab Mirrokni đề xuất, thêm một mô–đun bộ nhớ neuron được cập nhật khi đang đọc dữ liệu, với tín hiệu _bất ngờ_ dựa trên sai số dự đoán. Lúc vận hành, chỉ vòng cập nhật bộ nhớ chạy, còn tham số vòng ngoài giữ cố định. Thiết kế này gợi nhớ đến sự phân công giữa hệ học nhanh và hệ học chậm, và đến vai trò của điều bất ngờ trong học sinh học. Tuy nhiên, sự tương đồng dừng ở mức chức năng. Bộ nhớ được cập nhật bằng phép tính đạo hàm trên phần cứng số, mục tiêu cập nhật do người thiết kế chọn, và không có nhu cầu sống còn nào quy định điều gì đáng nhớ. Các hướng này còn phải giải quyết sự ổn định, quyên dữ liệu cũ, chi phí và nguy cơ bị đầu vào độc hại làm lệch. Ý nghĩa lý thuyết của chúng vẫn rất lớn: Mệnh đề Δθ = 0 mô tả đúng phần lớn triển khai hiện hành, nhưng không phải định nghĩa của trí tuệ nhân tạo, cũng không phải giới hạn bất biến của họ kiến trúc này.

| Đặc điểm của não | Hướng kỹ thuật tương ứng | Phần còn thiếu |
|---|---|---|
| Truyền tin bằng xung | Mạng neuron xung | Phương pháp học hiệu quả ở quy mô lớn |
| Tính thưa, nhớ gần nơi tính | Chip phỏng thần kinh, hỗn hợp chuyên gia | Hệ sinh thái phần mềm, phạm vi ứng dụng |
| Trạng thái kéo dài | Mô hình không gian trạng thái | Hoạt động tự phát |
| Học khi đang dùng | Huấn luyện khi suy luận, Titans | Ổn định và chọn lọc lâu dài |
| Vòng cảm giác – hành động | Hệ tác tử, robot | Nhu cầu tự duy trì |

Cột cuối cho thấy các mảnh ghép đang được tái tạo riêng rẽ. Đặt chúng vào cùng một hệ có thể tạo ra hành vi mới mà tổng các phần chưa dự báo được, nên không thể khẳng định khoảng cách sẽ mãi giữ nguyên. Nhưng cũng chưa có cơ sở cho rằng chỉ cần ghép đủ các đặc điểm thì sẽ có một thứ tương đương sinh vật. Robot có pin và biết tự đi sạc đã có một biến số cần duy trì. Liệu đó là nhu cầu, hay chỉ là một quy tắc được lập trình để bắt chước nhu cầu? Sự khác nhau có thể nằm ở chỗ cơ thể sống phải liên tục tái tạo chính chất liệu làm nên mình, còn robot thì không. Đây là cánh cửa dẫn đến câu hỏi triết học ở phần sau.

## Chủ thể, giáo dục và thiết kế công nghệ

Những khác biệt đã phân tích không chỉ thú vị về kỹ thuật. Chúng chi phối cách con người gán tư cách cho máy, cách nhà trường dạy về trí tuệ nhân tạo và cách doanh nghiệp xây dựng sản phẩm. Khi một hệ thống nói _tôi hiểu cảm giác của bạn,_ người nghe cần biết câu ấy được tạo ra bằng cơ chế nào để đánh giá nó đúng mức. Khi một mô hình giải bài tập giúp sinh viên, nhà trường cần hỏi điều gì xảy ra với tính dẻo thần kinh của chính người học. Khi nhà phát triển thêm bộ nhớ và quyền hành động cho hệ thống, xã hội cần hỏi ai chịu trách nhiệm. Phần này đi từ câu hỏi khó nhất, ý thức và chủ thể, đến hai lĩnh vực ứng dụng gần với đời sống: Học tập và thiết kế. Mức độ bất định tăng dần ở câu hỏi triết học, nên các kết luận được phân rõ giữa điều có bằng chứng, điều là lập trường và điều còn bỏ ngỏ.

### Sự sống, ý thức và câu hỏi về chủ thể trải nghiệm

Humberto Maturana (1928 – 2021) và Francisco Varela (1946 – 2001) dùng khái niệm _autopoiesis_ – tự kiến tạo – để mô tả hệ thống liên tục sản sinh các thành phần và ranh giới của chính mình. Một tế bào không chỉ xử lý tín hiệu. Nó tạo ra màng, sửa chữa protein, thay thế vật chất và nhờ đó tiếp tục là tế bào. Evan Thompson (1962) năm 2007 phát triển luận điểm về tính liên tục giữa sự sống và tâm trí: Những dạng tổ chức làm nên sự sống cũng là nền tảng của tâm trí. Theo cách nhìn này, điều neo phép tính sinh học vào giá trị là việc hệ thống có cái để mất, chính là sự tồn tại của nó. Một trạng thái là tốt hay xấu _đối với_ sinh vật, không chỉ trong mắt người quan sát. Anil Seth năm 1972 lập luận theo _biological naturalism_ – chủ nghĩa tự nhiên sinh học – rằng ý thức phụ thuộc vào bản chất sinh vật sống của chúng ta, và cho rằng ý thức nhân tạo thực sự khó xảy ra trên quỹ đạo hiện tại, nhưng khả dĩ hơn khi trí tuệ nhân tạo giống não hoặc giống sự sống hơn. Lập trường này không đồng nghĩa với việc khẳng định máy vĩnh viễn không thể có ý thức. Nó đặt điều kiện ở một chỗ khác với quy mô hay độ khéo léo ngôn ngữ. Sức mạnh của nó là giải thích được vì sao trí tuệ và trải nghiệm có thể tách rời. Điểm yếu là chưa chỉ ra một cách được đồng thuận đặc tính nào của sự sống là điều kiện cần, và vì sao một cơ chế không sống không thể thực hiện đặc tính ấy.

Phía đối diện là _computational functionalism_ – chủ nghĩa chức năng tính toán: Điều quyết định là tổ chức tính toán phù hợp, không phải chất liệu. Một lập luận ủng hộ là thí nghiệm tưởng tượng thay dần từng neuron bằng linh kiện thực hiện đúng chức năng. Nếu hành vi không đổi, ý thức biến mất ở bước nào? Người phản đối đáp rằng giả định thay thế được hoàn toàn đã cho sẵn điều cần chứng minh, vì neuron còn trao đổi chất, chịu tác động hóa học lan tỏa và tự sửa chữa. John Searle, qua thí nghiệm _căn phòng tiếng Trung_ năm 1980, lập luận rằng thao tác ký hiệu đúng quy tắc chưa đủ để tạo hiểu. Phản bác phổ biến cho rằng cả hệ thống có thể hiểu dù từng bộ phận không hiểu. Patrick Butlin, Robert Long cùng nhiều nhà nghiên cứu năm 2023 chọn con đường thực dụng: Tạm giả định chủ nghĩa chức năng, rút ra các _dấu hiệu chỉ báo_ từ những lý thuyết như xử lý hồi quy, không gian làm việc toàn cục của Bernard Baars (1946), lý thuyết bậc cao và tác tử tính, rồi đối chiếu với hệ thống hiện có. Kết luận khi đó là chưa hệ thống nào có ý thức, nhưng cũng không có rào cản hiển nhiên đối với việc xây dựng hệ thống đạt các dấu hiệu. Lý thuyết thông tin tích hợp của Giulio Tononi (1960) lại đánh giá theo cấu trúc nhân quả vật lý, do đó có thể đi đến kết luận khác hẳn về cùng một chương trình chạy trên các loại phần cứng khác nhau.

| Lập trường | Điều quyết định ý thức | Hệ quả đối với Transformer |
|---|---|---|
| Chủ nghĩa tự nhiên sinh học | Đặc tính của sự sống | Hệ hiện tại rất khó có ý thức |
| Chủ nghĩa chức năng | Tổ chức chức năng | Tùy có các chức năng cần thiết hay không |
| Lý thuyết thông tin tích hợp | Cấu trúc nhân quả vật lý | Phải xét phần cứng, không chỉ phần mềm |
| Thái độ bất khả tri | Chưa đủ cơ sở | Tiếp tục nghiên cứu, thận trọng |

Vì chưa có lý thuyết được chấp nhận chung, khẳng định chắc chắn theo bất kỳ hướng nào đều vượt quá bằng chứng. Lời tự thuật của mô hình cũng không giải quyết được vấn đề: Nó học từ vô số văn bản trong đó con người mô tả trải nghiệm, nên có thể nói trôi chảy về cảm xúc dù câu hỏi có cảm xúc hay không vẫn còn nguyên. Đánh giá năm 2023 cũng không tự động áp dụng cho các hệ thống ra đời sau đó. Thái độ hợp lý là giữ hai cảnh giác cùng lúc: Không gán trải nghiệm chỉ vì ngôn ngữ thuyết phục, và không xem câu hỏi là vô nghĩa mãi mãi.

### Học tập của con người trong thời đại của mô hình ngôn ngữ

So sánh cơ chế đem lại một bài học trực tiếp cho giáo dục. Câu trả lời hiện trên màn hình không tạo ra thay đổi nào trong trọng số của mô hình, và cũng không tự động tạo ra thay đổi bền vững trong não người đọc. Tính dẻo thần kinh phụ thuộc vào hoạt động của chính người học. Henry Roediger và Jeffrey Karpicke năm 2006 cho thấy tự kiểm tra, tức cố nhớ lại, giúp lưu giữ lâu hơn việc đọc lại, dù đọc lại có thể tạo cảm giác tự tin hơn. Robert Bjork gọi những trở ngại có lợi cho việc học là _desirable difficulties_ – khó khăn đáng có. Từ đó có thể suy ra một nguy cơ: Nếu công cụ làm thay toàn bộ phần vật lộn, sản phẩm tốt lên nhưng người viết không tiến bộ. Đây là suy luận từ khoa học học tập, không phải kết luận đã được chứng minh cho mọi cách dùng công cụ. Cùng một mô hình có thể được dùng để đưa gợi ý từng bước, đặt câu hỏi ngược, chỉ ra lỗ hổng lập luận hay tạo bài tập vừa sức, qua đó làm tăng nỗ lực có ích. Điều quyết định là thiết kế hoạt động học. Trong lớp dạy viết, giảng viên có thể yêu cầu người học nộp bản nháp đầu do chính mình viết, sau đó mới dùng công cụ để phản biện, rồi giải thích vì sao chấp nhận hay bác bỏ từng góp ý. Quá trình ấy giữ quyền phán đoán ở người học.

image: https://nhavan.org/anh/van/phep-tinh-nhan-tao-03.jpg

Góc nhìn hiện thân bổ sung một điểm nữa. Nhiều hiểu biết nghề nghiệp nằm trong tay, mắt và thói quen ứng xử. Người thợ mộc cảm được thớ gỗ, điều dưỡng nhận ra người bệnh khác thường trước khi chỉ số thay đổi rõ, nhà văn nghe được nhịp một câu khi đọc thành tiếng. Michael Polanyi (1891 – 1976) gọi đó là tri thức ngầm: Con người biết nhiều hơn điều có thể nói ra. Mô hình học từ văn bản tiếp cận được mô tả về những kinh nghiệm ấy, chứ không trải qua chúng. Vì vậy, chương trình đào tạo nên dành chỗ cho quan sát thực địa, thực hành và phản hồi trực tiếp, nhất là khi phần diễn đạt đã trở nên rẻ. Đồng thời, không nên lãng mạn hóa. Trải nghiệm cơ thể không tự bảo đảm đúng, và một người có thể lặp lại một thói quen sai trong nhiều năm. Kinh nghiệm cần được kiểm chứng bằng dữ liệu, phản hồi và tri thức chung, điều mà công cụ số hỗ trợ rất tốt. Đối với sinh viên, bốn nguyên tắc sau có thể áp dụng ngay:

1. Tự thử trước khi hỏi. Ghi ra cách hiểu của mình rồi mới đối chiếu.

2. Kiểm tra nguồn. Một trích dẫn trôi chảy vẫn có thể không tồn tại.

3. Giải thích lại bằng lời mình. Nếu không làm được, việc học chưa hoàn tất.

4. Áp dụng vào tình huống thật. Hành động tạo ra phản hồi mà đọc đơn thuần không có.

Những nguyên tắc này không chống công nghệ. Chúng dựa trên chính khác biệt giữa hai hệ: Máy có thể tạo ra văn bản mà trọng số không đổi, còn mục đích của giáo dục là làm cho _người học_ thay đổi.

### Nên học gì từ bộ não?

Câu hỏi cuối là liệu trí tuệ nhân tạo có nên mô phỏng não. Câu trả lời tùy mục tiêu. Nếu mục tiêu là tiết kiệm năng lượng cho cảm biến chạy bằng pin, tính thưa và xử lý theo sự kiện rất đáng học. Nếu mục tiêu là thích nghi lâu dài, sự phối hợp giữa học nhanh và học chậm là gợi ý giá trị, và Demis Hassabis cùng cộng sự năm 2017 đã lập luận rằng khoa học thần kinh là nguồn cảm hứng quan trọng cho trí tuệ nhân tạo. Nếu mục tiêu là một công cụ tính toán ổn định, dễ kiểm toán, thì việc trọng số cố định và sao chép được là ưu điểm cần giữ. Mô phỏng thêm không đồng nghĩa với tốt hơn. Đặc biệt, trao cho hệ thống động lực tự bảo tồn, dù chỉ theo nghĩa chức năng, có thể tạo xung đột với khả năng con người tắt, sửa hay thay thế nó. Đặc điểm làm nên sự bền bỉ của sinh vật không nhất thiết là đặc điểm ta muốn có ở công cụ. Thêm bộ nhớ dài hạn cũng kéo theo câu hỏi ai được xem, sửa và xóa thông tin. Thêm khả năng hành động kéo theo yêu cầu giới hạn quyền, ghi nhật ký và có người phê duyệt những việc khó đảo ngược. Tác động đến các bên khác nhau: Người dùng được tiện lợi nhưng chịu rủi ro riêng tư, doanh nghiệp tăng năng lực nhưng tăng trách nhiệm, cơ quan quản lý phải đánh giá một hệ thống có thể thay đổi sau ngày kiểm định.

Về nghiên cứu, khác biệt cơ chế có thể được chuyển thành những câu hỏi kiểm chứng được, thay vì dừng ở khẩu hiệu. Dưới đây là năm đề xuất của bài viết:

| Câu hỏi nghiên cứu | Cách kiểm tra khả dĩ | Kết quả nào làm yếu luận đề |
|---|---|---|
| Phản hồi nội tại có cần cho suy luận bền vững không | So mô hình hồi quy và không hồi quy cùng quy mô | Không có khác biệt trên nhiều nhiệm vụ |
| Học khi đang dùng có tránh được quên không | Theo dõi một hệ thống qua chuỗi nhiệm vụ dài | Giữ vững năng lực cũ mà vẫn học mới |
| Thân máy có cải thiện việc neo ý nghĩa không | So mô hình văn bản với hệ có cảm giác và hành động | Hệ không thân máy đạt tương đương trên tình huống vật lý mới |
| Ai hiệu quả năng lượng hơn | Đo trên cùng nhiệm vụ, cùng phạm vi tính | Kết quả đảo chiều tùy nhiệm vụ, buộc phải bỏ kết luận chung |
| Biểu diễn có tương đồng với não không | So với dữ liệu thần kinh, có đối chứng chặt | Tương đồng mất đi khi kiểm soát đặc điểm ngôn ngữ |

Cột thứ ba quan trọng vì một luận đề học thuật phải nói được điều gì sẽ khiến nó sai hoặc phải thu hẹp. Luận đề về _cấu trúc thời gian_ sẽ cần sửa nếu các hệ thống phổ biến chuyển sang hoạt động liên tục và tự cập nhật. Luận đề về _lý do tồn tại của phép tính_ sẽ khó bị thử thách hơn, vì nó chạm đến việc định nghĩa nhu cầu, giá trị và sự sống. Chính vì thế, hai phần của luận đề không có cùng địa vị: Phần thứ nhất chủ yếu là mô tả kỹ thuật và sinh lý, phần thứ hai có thêm một lớp diễn giải triết học. Người viết và người giảng dạy nên nói rõ mình đang đứng ở lớp nào.

## Kết luận

Đặt não người và mạng Transformer cạnh nhau, khác biệt sâu nhất không phải là _neuron thật_ đối với _neuron giả,_ mà là cách mỗi hệ tổ chức phép tính trong thời gian và điều gì phụ thuộc vào phép tính ấy.

7 kết luận chính:

1. Dòng tính: Não hồi quy đa chiều, đồng thời. Transformer truyền một chiều trong mỗi lượt và tạo vòng lặp qua đầu ra cùng trạng thái lưu đệm.

2. Thời gian: Độ trễ vật lý là thành phần của phép tính thần kinh. Transformer biểu diễn tốt trật tự, còn thời lượng phải được cung cấp từ bên ngoài.

3. Học tập: Hoạt động của não đan xen với biến đổi cấu trúc. Phần lớn mô hình triển khai giữ nguyên trọng số nhưng vẫn thích nghi trong ngữ cảnh.

4. Mục tiêu: Não phục vụ một cơ thể phải tự duy trì. Khuynh hướng của mô hình được định hình bởi huấn luyện và chỉ dẫn.

5. Vật mang: Chức năng của não gắn với mô sống. Danh tính của mô hình độc lập với một thiết bị cụ thể.

6. Giá trị tương đối: Không bên nào hơn trên mọi phương diện. Lợi thế phụ thuộc nhiệm vụ và bối cảnh.

7. Ranh giới đang di chuyển: Kiến trúc mới làm mờ một số khác biệt kỹ thuật, nhưng chưa giải quyết câu hỏi về chủ thể trải nghiệm.

Đóng góp về cách nhìn: Nên tách ba câu hỏi vốn thường bị gộp. _Hệ thống làm được gì?_ được trả lời bằng đánh giá năng lực. _Nó làm bằng cách nào?_ được trả lời bằng phân tích cơ chế. _Có ai đang trải nghiệm không?_ chưa có phương pháp được đồng thuận. Thành công ở câu thứ nhất không giải quyết hai câu còn lại, và khác biệt ở câu thứ hai không tự phủ nhận thành tựu ở câu thứ nhất.

Giới hạn: Bài viết tổng hợp tài liệu, không đo đạc thực nghiệm. Nó tập trung vào mô hình sinh văn bản và chưa bao quát hết mô hình đa phương thức, hệ tác tử hay sự đa dạng của não người theo lứa tuổi và bệnh lý. Kết luận cần được xem lại khi kiến trúc và bằng chứng thay đổi.

Sau cùng, việc so sánh có lẽ dạy ta nhiều nhất về chính mình. Khi một chiếc máy làm được điều từng được coi là dấu hiệu riêng của con người, ta buộc phải hỏi kỹ hơn điều gì trong suy nghĩ của mình gắn với ngôn ngữ, điều gì gắn với thân thể, và điều gì gắn với việc ta là một sinh vật có cuộc sống để gìn giữ.

## Tài liệu tham khảo

Vaswani và cộng sự. (2017). _Attention Is All You Need._

Friston. (2010). _The free–energy principle: A unified brain theory?_ Nature Reviews Neuroscience.

Balasubramanian. (2021). _Brain power._ Proceedings of the National Academy of Sciences.

Levy và Calvert. (2021). _Communication consumes 35 times more energy than computation in the human cortex._ Proceedings of the National Academy of Sciences.

Elsworth và cộng sự. (2025). _Measuring the environmental impact of delivering AI at Google Scale._

Butlin, Long và cộng sự. (2023). _Consciousness in Artificial Intelligence._

Seth. (2025). _Conscious artificial intelligence and biological naturalism._ Behavioral and Brain Sciences.

Đọc tiếp:

– [Căn phòng Trung Hoa và khả năng hiểu của AI](https://nhavan.vn/bai-viet/can-phong-trung-hoa).

– [AI thay đổi cách khám phá khoa học ra sao?](https://nhavan.vn/bai-viet/duong-cong-kham-pha).

image: https://nhavan.org/anh/bia/0001-0659.jpg