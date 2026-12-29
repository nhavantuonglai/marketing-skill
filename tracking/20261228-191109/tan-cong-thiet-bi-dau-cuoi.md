---
pubDatetime: 2023-09-30T10:10:00Z
title: Tấn công thiết bị đầu cuối và giới hạn của mã hóa
description: Phần mềm gián điệp như Pegasus có thể đọc tin nhắn Signal trực tiếp từ bộ nhớ thiết bị sau khi đã được giải mã, minh chứng rằng bảo mật giao thức mạnh nhất thế giới có thể bị vô hiệu hóa hoàn toàn bởi sự xâm phạm thiết bị đầu cuối – một.
image: https://nhavan.org/anh/van/mat-ma-hoc-10.jpg
tags:
  - bao mat
  - mat ma hoc
  - tan cong thiet bi
  - endpoint attack
  - pegasus
  - nso group
  - phan mem gian diep
  - spyware
  - zero click
  - zero day
  - ios security
  - lockdown mode
  - signal protocol
  - stalkerware
  - cellebrite
  - nguyen dan nguyen
  - nghien cuu bao mat
  - tan cong thiet bi dau cuoi
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Phần mềm gián điệp như Pegasus có thể đọc tin nhắn Signal trực tiếp từ bộ nhớ thiết bị sau khi đã được giải mã, minh chứng rằng bảo mật giao thức mạnh nhất thế giới có thể bị vô hiệu hóa hoàn toàn bởi sự xâm phạm thiết bị đầu cuối – một._

_Phần mềm gián điệp như Pegasus có thể đọc tin nhắn Signal trực tiếp từ bộ nhớ thiết bị sau khi đã được giải mã, minh chứng rằng bảo mật giao thức mạnh nhất thế giới có thể bị vô hiệu hóa hoàn toàn bởi sự xâm phạm thiết bị đầu cuối – một bề mặt tấn công mà mã hóa đầu cuối không được thiết kế để bảo vệ._

## Lịch sử và nghịch lý của công nghệ mã hóa đầu cuối

Trong [thế giới an toàn](https://nhavan.vn/bai-viet/tien-bo-an-toan) thông tin hiện đại, giao thức Signal Protocol từ lâu đã được giới chuyên gia suy tôn như một chuẩn mực vàng, cung cấp một trong những kiến trúc mã hóa có sức mạnh phòng thủ vượt trội nhất thế giới.

Hệ thống này sở hữu một lớp áo giáp toán học dường như không thể bị xuyên thủng: Giao thức X3DH đảm đương việc thiết lập khóa phiên đi kèm với cơ chế xác thực chéo lẫn nhau vô cùng chặt chẽ, tiếp đến là thuật toán Double Ratchet thực thi việc mã hóa từng thông điệp riêng biệt và cung cấp bảo mật chuyển tiếp vững chắc, và mới đây nhất là sự bổ sung của nền tảng PQXDH nhằm giương cao tấm khiên bảo vệ [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh).

Tuy nhiên, bài viết chuyên sâu này sẽ hướng sự tập trung vào một giới hạn vô cùng quan trọng nhưng lại là khía cạnh ít được các diễn đàn công nghệ đưa ra thảo luận một cách thẳng thắn nhất khi nhắc đến [mã hóa đầu cuối](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol): Đó chính là khái niệm tấn công trực diện vào thiết bị đầu cuối.

Nghịch lý đau đớn của ngành mật mã học nằm ở một sự thật vật lý vô cùng đơn giản: _Để một dòng tin nhắn có thể mang lại giá trị sử dụng cho con người, nó bắt buộc phải trải qua quá trình giải mã và hiển thị một cách rõ ràng trên màn hình thiết bị của người nhận._ Ngay tại cái khoảnh khắc mong manh đó – khi mà các chuỗi ký tự đã được giải mã hoàn toàn và nằm chễm chệ bên trong bộ nhớ vật lý của thiết bị, sẵn sàng để hiển thị lên màn hình – thì công nghệ [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) đầu cuối đã chính thức hoàn thành xong sứ mệnh lịch sử của nó và hoàn toàn không còn khả năng cung cấp thêm bất kỳ một sự bảo vệ nào nữa.

image: https://nhavan.org/anh/van/mat-ma-hoc-10.jpg

Nắm bắt được tử huyệt mang tính bản chất này, các thế hệ phần mềm gián điệp mang tính chất thương mại tàn nhẫn như Pegasus của tập đoàn NSO Group, Predator do Cytrox phát triển hay hệ thống FinFisher đã tìm ra phương thức khai thác chính xác vào điểm mù này: Thay vì điên rồ lao đầu vào việc tấn công phá vỡ lớp mã hóa toán học (một nhiệm vụ được đánh giá là không thể thực hiện được trong các điều kiện thực tiễn hiện nay), chúng chọn cách chuyển hướng tấn công trực tiếp vào thiết bị vật lý – nhắm thẳng vào các hệ điều hành iOS hay Android – nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) chiếm đoạt quyền đọc bộ nhớ thiết bị ngay sau khi các tin nhắn đã được phần mềm giải mã xong xuôi.

Hệ quả của chiến thuật đi đường vòng này là vô cùng tàn khốc: Các tin nhắn bảo mật trên Signal, WhatsApp và trên mọi nền tảng ứng dụng mã hóa khác đều có nguy cơ bị kẻ thù đọc được một cách dễ dàng, các ảnh chụp màn hình [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep) có thể bị chúng ra lệnh thực hiện một cách âm thầm, hệ thống micro và camera có thể bị kích hoạt bật lén để nghe trộm, và toàn bộ hệ thống lưu trữ file nhạy cảm trên máy hoàn toàn có thể bị truy cập tự do.

Một số quan điểm [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) từ những người bảo vệ nền tảng mã hóa cho rằng việc thiết bị bị hack là lỗi của người dùng hoặc hệ điều hành, không phải lỗi của giao thức mã hóa.

Mặc dù luận điểm này đúng về mặt phân định trách nhiệm kỹ thuật, nhưng đối với người dùng cuối, kết quả cuối cùng là dữ liệu của họ bị đánh cắp, bất kể nguyên nhân rò rỉ là từ đâu. Đây tuyệt đối không phải là một kịch bản tấn công giả thuyết để hù dọa người dùng: Mã độc Pegasus đã bị giới phân tích ghi lại vô số bằng chứng về việc xâm phạm [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) vào thiết bị di động của các nhà báo điều tra, các nhà hoạt động bảo vệ nhân quyền, giới luật sư, các nhà kinh doanh tầm cỡ và kinh hoàng hơn là cả các vị lãnh đạo cấp cao của nhà nước ở rất nhiều quốc gia khác nhau.

Vào năm 2021, Project Pegasus – một cuộc điều tra báo chí mang tầm cỡ quốc tế được phối hợp thực hiện bởi tổ chức Forbidden Stories và tổ chức Amnesty International – đã gây chấn động toàn cầu khi xác định được danh sách hơn 50.000 số điện thoại đang là mục tiêu giám sát tiềm năng của phần mềm Pegasus nằm rải rác ở hơn 50 quốc gia, và trong danh sách đen đó bao gồm rất nhiều các nhà báo và các thành viên nổi bật của tổ chức [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai) dân sự.

## Giải phẫu bề mặt tấn công của các thiết bị đầu cuối di động

Để có thể thực sự hiểu được nguyên nhân sâu xa giải thích tại sao các phần mềm gián điệp lại có thể dễ dàng gặt hái thành công trong khi các bức tường mã hóa kiên cố lại phải chịu cảnh [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung) thảm hại, chúng ta bắt buộc phải tiến hành mổ xẻ và hiểu rõ mô hình kiến trúc bảo mật của các thiết bị di động hiện đại, đồng thời vạch trần những điểm yếu mang tính chất cơ bản đang tồn tại bên trong nó.

image: https://nhavan.org/anh/van/tan-cong-thiet-bi-dau-cuoi-01.jpg

Điện thoại thông minh hiện nay không chỉ là một thiết bị liên lạc, mà nó là một cỗ máy tính di động phức tạp, chứa đựng hàng triệu dòng mã và hàng chục cảm biến khác nhau. Mỗi một dòng mã, mỗi một cổng kết nối đều có thể trở thành một cửa ngõ tiềm năng để các tổ chức tình báo xâm nhập.

Phần nội dung tiếp theo sẽ đi sâu vào việc phân tích kiến trúc hộp cát (sandbox) – lớp bảo vệ tưởng chừng như an toàn nhất của iOS và Android, nhưng lại mong manh dễ vỡ trước các lỗ hổng nhân hệ thống. Tiếp đó, chúng ta sẽ khám phá sự nguy hiểm khôn lường của các biến thể lỗ hổng zero – click và one – click, những thứ [vũ khí](https://nhavan.vn/bai-viet/tuyen-truyen-vu-khi) vô hình có khả năng chiếm đoạt thiết bị mà không cần sự đồng ý hay tương tác của người dùng.

Việc [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) những khái niệm kỹ thuật này là bước đệm cần thiết để nhận thức rõ rằng, không có bất kỳ một thiết bị điện tử nào là bất khả xâm phạm trên thế giới mạng.

### Sự sụp đổ của mô hình bảo mật Sandbox và chuỗi khai thác lỗ hổng

Về cơ bản, cả hai hệ điều hành thống trị thị trường là iOS và Android đều được các nhà thiết kế xây dựng dựa trên một mô hình bảo mật cốt lõi mang tên _sandbox_ (hộp cát): Theo kiến trúc này, mỗi một ứng dụng khi được khởi chạy sẽ bị giam lỏng để hoạt động bên trong một môi trường hoàn toàn cách ly, và nó chỉ có quyền được truy cập vào các [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) thuộc về chính mình cũng như một số lượng giới hạn các tài nguyên hệ thống đã được người dùng cấp phép một cách rõ ràng.

Nhờ có bức tường lửa này, ứng dụng Signal sẽ hoàn toàn không có khả năng đọc trộm bộ nhớ của ứng dụng WhatsApp và điều ngược lại cũng đúng.

Khi hoạt động trong điều kiện lý tưởng, mô hình hộp cát này thực sự đã cung cấp một cơ chế cách ly vô cùng hiệu quả, ngăn chặn sự can thiệp giữa các ứng dụng không có sự tin cậy lẫn nhau. Tuy nhiên, nhiều chuyên gia bảo mật hệ thống thường xuyên lên tiếng phản biện rằng sự tự tin thái quá vào kiến trúc sandbox đã khiến người dùng trở nên bất cẩn trong việc cài đặt phần mềm.

Họ chỉ ra rằng hộp cát không thể chống lại các cuộc tấn công phi kỹ thuật, nơi người dùng tự tay cấp toàn bộ quyền hạn hệ thống cho một ứng dụng độc hại ngụy trang.

Sự toàn vẹn của mô hình sandbox bị phụ thuộc hoàn toàn vào một điều kiện sống còn: Kernel (phần nhân) của hệ điều hành phải ở trong trạng thái không bị xâm phạm. Kernel đóng vai trò là [hạt nhân](https://nhavan.vn/bai-viet/xung-dot-teller-sagan) trung tâm của hệ điều hành, nó nắm giữ trong tay đặc quyền tối thượng để truy cập vào toàn bộ mọi tài nguyên phần cứng lẫn phần mềm của thiết bị – danh sách này bao gồm bộ nhớ làm việc của tất cả các tiến trình đang chạy, hệ thống quản lý file, cụm camera, micro thu âm và hệ thống kết nối mạng.

Nếu một kẻ tấn công khôn ngoan bằng cách nào đó giành được quyền thực thi các đoạn code độc hại ở cấp độ của kernel (hay ở các tầng quyền lực cao tương đương như không gian TrustZone trên kiến trúc vi xử lý ARM), thì ngay lập tức, toàn bộ mô hình bảo mật sandbox sẽ bị sụp đổ tan tành: Kẻ tấn công giờ đây có thể tùy ý đọc toàn bộ bộ nhớ của bất kỳ một tiến trình nào, kể cả tiến trình của Signal, và qua đó bỏ qua một cách hoàn toàn mọi hàng rào mã hóa đầu cuối.

Lỗ hổng bảo mật (vulnerability) thực chất là những lỗi kỹ thuật trong mã nguồn phần mềm, vô tình mở ra cánh cửa cho phép kẻ tấn công thực thi các đoạn code ngoài dự kiến của nhà sản xuất hay tiến hành thao tác leo thang đặc quyền. Trong môi trường phức tạp của iOS và Android, các phần mềm gián điệp tinh vi không bao giờ chỉ dựa vào một lỗi duy nhất, mà chúng thường sẽ khai thác một chuỗi liên hoàn nhiều lỗ hổng khác nhau để đạt được mục đích:

– Lỗ hổng đầu tiên (entry point): Đây là điểm đột phá, thường được tìm thấy trong các trình xử lý nội dung phức tạp như trình duyệt WebKit (của Safari), ứng dụng iMessage, WhatsApp hay các ứng dụng chuyên xử lý định dạng PDF/hình ảnh. Việc khai thác thành công lỗ hổng này sẽ cấp cho kẻ tấn công quyền thực thi code với mức quyền hạn tương đương của chính ứng dụng đang bị khai thác – mức quyền này tuy không cao, nhưng nó đã đủ lớn để làm bàn đạp bắt đầu chiến dịch.

– Lỗ hổng leo thang quyền (privilege escalation): Từ nền tảng quyền ứng dụng vừa chiếm được, kẻ tấn công sẽ tiếp tục tìm kiếm và khai thác một lỗ hổng khác để có thể leo thẳng lên mức quyền tối cao của kernel. Mục tiêu của bước này thường là khai thác các lỗ hổng nằm sâu bên trong trình điều khiển thiết bị (device driver), các subsystem quản lý bộ nhớ hay cơ chế [Giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) Liên Tiến trình (IPC).

– Thoát sandbox (sandbox escape): Ngay sau khi nắm trong tay đặc quyền kernel, kẻ tấn công sẽ lập tức vô hiệu hóa tất cả các cơ chế cách ly bảo vệ và tiến hành cài cắm các đoạn code độc hại vào sâu bên trong hệ thống.

– Duy trì quyền truy cập (persistence): Để đảm bảo sự hiện diện lâu dài, phần mềm gián điệp sẽ tự cài cắm mình vào các vị trí hệ thống trọng yếu, giúp nó có khả năng tồn tại và tự động khởi chạy lại qua những lần người dùng khởi động lại thiết bị.

### Hiểm họa tàng hình từ các lỗ hổng zero – click và thị trường ngầm zero – day

Trong thế giới ngầm của tin tặc, các lỗ hổng phần mềm được phần mềm gián điệp mang ra khai thác thường được phân loại một cách chi tiết dựa theo số lượng các hành động mà người dùng cần phải thực hiện để kích hoạt mã độc. Trong đó, _Zero – click vulnerability_ (lỗ hổng không cần nhấp chuột) được đánh giá là loại vũ khí mạng nguy hiểm và tàn bạo nhất: Với loại lỗ hổng này, thiết bị di động có thể bị xâm phạm hoàn toàn mà người dùng không hề cần phải làm bất cứ thao tác gì và cũng không hề nhận thấy bất kỳ một dấu hiệu bất thường nào xuất hiện trên màn hình.

Cơ chế hoạt động của nó dựa trên việc thiết bị sẽ tự động tiến hành xử lý các gói dữ liệu độc hại được gửi đến từ mạng internet (có thể là một tin nhắn iMessage, một tin nhắn WhatsApp, một bức email, hay một thông báo push notification), và chính quá trình xử lý ngầm đó đã vô tình kích hoạt lỗ hổng nằm trong các khối code phân tích cú pháp hay định dạng tệp tin.

Một ví dụ kinh điển minh họa cho [sức mạnh](https://nhavan.vn/bai-viet/bo-lo-tu-tin) của loại lỗ hổng này chính là lỗ hổng mang tên _FORCEDENTRY_ (mã định danh CVE – 2021 – 30860) được tìm thấy trong trình phân tích tệp PDF của hãng Apple và đã bị phần mềm Pegasus sử dụng triệt để vào năm 2021: Kẻ tấn công chỉ việc gửi một tệp hình ảnh GIF độc hại thông qua iMessage (nạn nhân hoàn toàn không cần phải mở nó ra xem, chỉ cần máy nhận được tin) là đã quá đủ để kích hoạt lỗ hổng nằm sâu trong thư viện xử lý ảnh CoreGraphics và kết cục cuối cùng là chiếm đoạt toàn bộ quyền kiểm soát trên các thiết bị iPhone đang chạy hệ điều hành iOS phiên bản 14.7.1.

Ở một cấp độ nguy hiểm thấp hơn một chút, _One – click vulnerability_ (lỗ hổng cần một nhấp chuột) lại yêu cầu người dùng phải chủ động nhấp tay vào một đường liên kết độc hại hay mở một tệp đính kèm chứa mã độc. Mặc dù cần sự tương tác, nhưng loại lỗ hổng này vẫn cực kỳ nguy hiểm bởi vì nó hoàn toàn có thể được ngụy trang và thực hiện một cách trơn tru thông qua các kỹ thuật [lừa đảo](https://nhavan.vn/bai-viet/phu-nu-nguy-hiem) tâm lý social engineering (ví dụ điển hình: Gửi một đường liên kết trông có vẻ rất hợp lệ và quen thuộc thông qua SMS hay email) nhằm khiến cho người dùng chủ quan không hề nghi ngờ.

Rất nhiều các cuộc tấn công mang tính chất tiền nhiệm của phần mềm Pegasus đã áp dụng phương pháp one – click này như một vũ khí chủ lực, trước khi công nghệ zero – click tiến hóa để trở thành một tiêu chuẩn bắt buộc trong các phiên bản vũ khí hiện đại. Một số nhà phân tích rủi ro thường phản biện rằng, việc giáo dục nhận thức an toàn thông tin cho người dùng có thể ngăn chặn hoàn toàn các cuộc tấn công one – click.

Tuy nhiên, lập luận này lại bỏ qua một thực tế rằng, các chiến dịch lừa đảo spear phishing ngày nay được thiết kế quá tinh vi, sử dụng cả [trí tuệ nhân tạo](https://nhavan.vn/bai-viet/minh-bach-suy-luan) để mô phỏng văn phong của người quen, khiến cho ngay cả những chuyên gia bảo mật sừng sỏ nhất cũng có lúc nhấp nhầm.

image: https://nhavan.org/anh/van/mat-ma-hoc-11.jpg

Sự nguy hiểm khôn lường của các lỗ hổng zero – click đã thổi bùng lên một thị trường chợ đen chuyên buôn bán các lỗ hổng zero – day (những lỗ hổng chưa từng được tung ra bản vá, và chưa hề được nhà sản xuất phần mềm biết đến) dành cho hệ điều hành iOS với một mức giá cao đến mức cực kỳ điên rồ: Zerodium – một tập đoàn chuyên làm trung gian môi giới lỗ hổng bảo mật – đã từng công khai tuyên bố sẵn sàng chi trả một số tiền lên đến 2, 5 triệu USD để mua đứt một chuỗi lỗ hổng zero – click trên iOS có khả năng cho phép thoát khỏi môi trường sandbox một cách hoàn toàn.

Mức giá khổng lồ này chính là một bức tranh phản chiếu rõ nét nhất về độ [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) về mặt kỹ thuật trong quá trình khai thác, cũng như giá trị thương mại khổng lồ trên thị trường của khả năng xâm phạm thiết bị iOS một cách tàng hình mà không cần bất kỳ sự tương tác nào từ phía người dùng.

## Giải mã Pegasus – Vũ khí gián điệp tinh vi nhất thế giới

Khi nhắc đến phần mềm gián điệp thương mại, Pegasus của tập đoàn NSO Group nổi lên như một bóng ma đáng sợ nhất. Không chỉ là một phần mềm độc hại thông thường, nó là một tổ hợp các công cụ tấn công được thiết kế với độ tinh vi ngang ngửa với các hệ thống vũ khí của quân đội. Việc nghiên cứu Pegasus không chỉ để thỏa mãn sự [tò mò](https://nhavan.vn/bai-viet/hoc-tap-hieu-qua), mà nó cung cấp một trường hợp điển hình hoàn hảo nhất đã được giới bảo mật mổ xẻ công khai, giúp chúng ta hiểu rõ về giới hạn kỹ thuật và khả năng tàn phá của một cuộc tấn công endpoint.

Những phần tiếp theo sẽ đi sâu vào việc liệt kê những khả năng kỹ thuật khủng khiếp của phần mềm này, từ việc biến điện thoại thành máy nghe lén cho đến việc vét sạch mọi thông tin lưu trữ.

Tiếp đó, các phương pháp phân phối và lây nhiễm đa dạng của Pegasus sẽ được làm sáng tỏ, cho thấy sự linh hoạt và khả năng ngụy trang tài tình của nó. Cuối cùng, những kỹ thuật né tránh các phần mềm diệt virus và công tác phân tích pháp y sẽ chứng minh tại sao việc phát hiện Pegasus trên thiết bị lại là một bài toán vô cùng nan giải đối với các chuyên gia an ninh mạng.

### Khả năng chiếm đoạt toàn diện và tước đoạt quyền riêng tư của Pegasus

Một khi phần mềm Pegasus đã được cấy ghép thành công vào sâu bên trong thiết bị của mục tiêu, nó lập tức cung cấp cho những kẻ vận hành một khả năng giám sát toàn diện mọi khía cạnh của thiết bị mà không hề bị cản bước hay hạn chế bởi bất kỳ một cơ chế bảo mật cấp ứng dụng nào. Dựa trên bản báo cáo phân tích chi tiết được công bố bởi Citizen Lab (thuộc Đại học Toronto) và tổ chức Amnesty International Tech, siêu vũ khí Pegasus có khả năng thực thi hàng loạt các tác vụ kinh hoàng sau:

– Đọc trộm toàn bộ tin nhắn: Nó không chỉ thực hiện việc đánh cắp từ bộ nhớ thiết bị ngay trong lúc người dùng đang mở xem, mà nó còn có thể thâm nhập thẳng vào cơ sở dữ liệu tin nhắn đang lưu trữ tĩnh trên thiết bị, bao gồm luôn cả những tin nhắn tự hủy của ứng dụng Signal (miễn là nó lấy được trước khi hệ thống kịp thực hiện lệnh xóa).

Pegasus thực hiện việc đọc các tin nhắn này ngay sau khi chúng vừa được ứng dụng Signal giải mã xong – vào thời điểm này mã hóa đầu cuối đã kết thúc sứ mệnh của mình trước đó và hoàn toàn không còn khả năng bảo vệ thông tin nữa.

– [Chụp ảnh](https://nhavan.vn/bai-viet/nhiep-anh-van-hanh) màn hình tàng hình: Pegasus được lập trình để có thể tự động chụp màn hình thiết bị theo một chu kỳ định kỳ hoặc kích hoạt theo các sự kiện cụ thể (ví dụ như ngay khi người dùng vừa mở một ứng dụng cụ thể nào đó), qua đó nó âm thầm ghi lại toàn bộ nội dung đang được hiển thị bao gồm tên người liên lạc, phần nội dung của tin nhắn và các bức ảnh nhạy cảm.

– Ghi âm lén lút: Nó có khả năng tự động bật micro thu âm mà hoàn toàn không để lại bất kỳ dấu hiệu nào cho người dùng biết, từ đó tiến hành ghi âm lại các [cuộc trò chuyện](https://nhavan.vn/bai-viet/tro-chuyen-cuoi-doi) diễn ra trong không gian phòng, nghe lén các cuộc gọi điện thoại thông thường (và kể cả các cuộc gọi qua Signal vốn đã được mã hóa – bởi vì âm thanh bị nó ghi lại ngay sau khi tín hiệu đã được thiết bị giải mã), hay bất kỳ một nguồn âm thanh nào lọt vào trong phạm vi phủ sóng của micro.

Nhiều chuyên gia luật riêng tư phản biện rằng hành vi ghi âm lén lút này vi phạm nghiêm trọng luật cấm nghe lén ở hầu hết các quốc gia dân chủ, và bất kỳ bằng chứng nào thu được theo cách này đều phải bị loại bỏ trước tòa. Tuy nhiên, đối với các cơ quan tình báo, mục tiêu của họ là thu thập thông tin tình báo chứ không phải là tìm kiếm bằng chứng kết tội hợp pháp.

– Chụp ảnh lén lút: Nó hoàn toàn có khả năng bí mật kích hoạt cụm camera phía trước hay phía sau mà người dùng không hề hay biết.

– Vét sạch toàn bộ hệ thống file: Nó có đặc quyền truy cập và sao chép toàn bộ kho ảnh, các tài liệu cá nhân, danh bạ điện thoại, ứng dụng lịch, [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) lướt web, và thậm chí là các mật khẩu được lưu trữ an toàn trong keychain.

– Theo dõi định vị vị trí theo thời gian thực: Nó liên tục đánh cắp các dữ liệu từ module GPS, mạng Wi – Fi và mạng sóng di động để tính toán và xác định vị trí tọa độ vô cùng chính xác của thiết bị.

– Chặn bắt thông tin liên lạc ngay trong thời gian thực: Nó có khả năng đọc được những dòng tin nhắn ngay trong lúc người dùng vừa gõ chúng vào bàn phím, trước cả khi những tin nhắn này kịp được phần mềm đưa vào mã hóa và gửi đi.

– Đánh cắp mật khẩu: Tính năng keylogging của Pegasus cho phép nó âm thầm ghi lại mọi phím bấm của người dùng trên bàn phím ảo, qua đó thu thập toàn bộ mật khẩu ngay khoảnh khắc người dùng nhập chúng vào thiết bị.

### Nghệ thuật ngụy trang và các phương thức lây nhiễm đa dạng

Phần mềm Pegasus không bó buộc mình vào một phương thức duy nhất, mà nó sở hữu và sử dụng rất nhiều các phương pháp lây nhiễm khác nhau được tùy chỉnh linh hoạt tùy theo từng phiên bản phát hành và tính chất của mục tiêu tấn công. Thông qua công tác phân tích kỹ thuật chuyên sâu, giới bảo mật đã xác nhận được các phương pháp lây nhiễm hiểm độc sau đây:

– Gửi liên kết độc hại thông qua tin nhắn SMS (tấn công spear phishing): Tin tặc sẽ gửi một tin nhắn SMS có chứa đường liên kết trông có vẻ cực kỳ hợp lệ, và khi người nhận nhẹ dạ nhấp tay vào, các trình duyệt web như Safari hay Chrome sẽ bị dụ dỗ tải về một trang web có chứa mã khai thác dành riêng cho một lỗ hổng trong engine WebKit.

Tuy phương pháp này đòi hỏi người dùng phải thực hiện thao tác nhấp vào liên kết, nhưng nó có thể đạt tỷ lệ thành công rất cao và mang tính thuyết phục cực kỳ lớn khi phần nội dung của tin nhắn được cá nhân hóa và thiết kế quá hoàn hảo.

– Lây nhiễm zero – click thông qua hệ thống iMessage: Kỹ thuật này nhắm vào việc khai thác các lỗ hổng tồn tại trong các tính năng xử lý nội dung phong phú của iMessage (như tính năng hiển thị link preview, hiển thị ảnh GIF, hay ảnh động). Ngay khi tin nhắn cập bến, thiết bị sẽ tự động tải về và xử lý phần nội dung độc hại mà hoàn toàn không cần người dùng phải mở tin nhắn ra xem.

– Lây nhiễm zero – click thông qua hệ thống WhatsApp: Tiêu biểu là lỗ hổng mang mã CVE – 2019 – 3568, một lỗi nằm trong phần code xử lý luồng VOIP của ứng dụng WhatsApp, đã tạo cơ hội cho Pegasus xâm phạm vào thiết bị của nạn nhân chỉ bằng một cuộc gọi điện thoại đơn giản – và kinh hoàng nhất là người dùng hoàn toàn không cần phải thao tác nghe máy.

Hệ quả của cuộc tấn công này là việc hãng WhatsApp đã tung bản vá lỗ hổng và sau đó khởi kiện tập đoàn NSO Group ra trước tòa án.

– Lây nhiễm lén lút qua đường mạng (network injection): Trong những kịch bản mà người trực tiếp vận hành Pegasus đang kiểm soát toàn bộ hay có quyền truy cập sâu vào hệ thống hạ tầng mạng viễn thông mà mục tiêu đang sử dụng (ví dụ như các điểm truy cập Wi – Fi công cộng hay trạm phát sóng mạng di động), họ hoàn toàn có thể chèn trực tiếp các đoạn payload độc hại vào trong các luồng lưu lượng mạng HTTP không được mã hóa, qua đó thực hiện lây nhiễm một cách hoàn toàn vô hình mà không cần đến bất kỳ một sự tương tác vật lý nào từ phía người dùng.

### Kỹ thuật tàng hình và né tránh các phân tích pháp y

Pegasus không chỉ là một sát thủ, mà nó còn là một bậc thầy ngụy trang khi được thiết kế cực kỳ tỉ mỉ để có thể tránh bị phát hiện bởi các phần mềm bảo mật thiết bị và qua mặt được sự cảnh giác của người dùng. Kho vũ khí ngụy trang của nó bao gồm hàng loạt các kỹ thuật tinh vi: Nó sở hữu khả năng tự động xóa sạch các dấu vết (removing traces) ngay sau mỗi lần hoàn thành chu kỳ chạy mã; nó biết cách giả mạo và đóng giả làm các tiến trình hệ thống hợp lệ của hệ điều hành; nó sẽ ngay lập tức tự ngắt mọi hoạt động nếu cảm biến của nó phát hiện ra sự tồn tại của các phần mềm giám sát bảo mật đang quét bộ nhớ; và đặc biệt nhất là khả năng tự động tiêu hủy xóa sổ chính mình nếu nó không thể thiết lập được liên lạc với máy chủ điều khiển trung tâm trong một khoảng thời gian đã được lập trình sẵn nhằm mục đích tránh để lại tang chứng vật chứng bị đem đi phân tích sau khi người mang thiết bị không còn nằm trong tầm ngắm quan tâm của kẻ tấn công nữa.

Các nhà nghiên cứu mã nguồn mở thường đưa ra ý kiến phản biện rằng, không có một phần mềm nào có thể xóa sạch 100% dấu vết trên hệ thống tập tin journaled (hệ thống có tính năng ghi nhật ký) của iOS và Android. Dù vậy, những mảnh vụn [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) còn sót lại thường quá nhỏ bé và đòi hỏi những công cụ pháp y chuyên dụng đắt tiền mới có thể thu thập được.

Để chống lại bóng ma này, công tác phân tích pháp y (forensic analysis) do tổ chức Amnesty International tiến hành đã cho ra đời một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) chuyên dụng mang tên _Mobile Verification Toolkit_ (MVT), có khả năng phát hiện ra những dấu vết mờ nhạt của Pegasus còn sót lại trên các thiết bị iOS và Android thông qua một quá trình phân tích chuyên sâu các file log hệ thống, rà soát các tiến trình hoạt động bất thường và phân tích các chỉ số thỏa hiệp (indicators of compromise) khác.

Tuy nhiên, một rào cản lớn là công cụ MVT này lại yêu cầu người sử dụng phải có những kỹ năng kỹ thuật cấu hình khá đáng kể và nó hoàn toàn không phải là một giải pháp phòng ngừa dễ sử dụng dành cho tầng lớp người dùng phổ thông.

## Các biến thể tấn công endpoint và sự đa dạng của phần mềm gián điệp

Pegasus có thể là cái tên gây ám ảnh nhất, nhưng nó tuyệt đối không phải là hiện thân duy nhất của các cuộc tấn công endpoint. Không gian mạng đang bị bao phủ bởi vô số các biến thể phần mềm gián điệp khác nhau, mỗi loại đều sở hữu năng lực phá hoại và đặc điểm vận hành riêng biệt, nhắm đến những tập khách hàng và nạn nhân hoàn toàn khác nhau.

Phần nội dung này sẽ tiếp tục mở rộng tầm nhìn của chúng ta về những mối đe dọa khác đang rình rập. Chúng ta sẽ bắt đầu với stalkerware, những phần mềm gián điệp giá rẻ nhưng lại gây ra những tổn thương tâm lý sâu sắc trong các [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) cá nhân.

Tiếp theo, những kỹ thuật tấn công vật lý tàn bạo, nơi mà việc chiếm đoạt trực tiếp thiết bị sẽ mở toang mọi cánh cửa bảo mật, sẽ được phân tích để thấy rõ giới hạn của mã hóa toàn bộ đĩa. Cuối cùng, bóng ma của các cuộc tấn công [chuỗi cung ứng](https://nhavan.vn/bai-viet/thuong-mai-tu-do), một phương thức gieo rắc mã độc từ tận gốc rễ của quá trình sản xuất, sẽ phơi bày một kịch bản đen tối nhất của ngành công nghiệp điện tử.

Việc thấu hiểu sự đa dạng của các mũi nhọn tấn công này là điều tối quan trọng để chúng ta không bị [ảo tưởng](https://nhavan.vn/bai-viet/ao-tuong-hap-hoi) về một bức tường bảo mật tuyệt đối.

### Hiểm họa bạo lực mạng từ Stalkerware thương mại

Ngược lại hoàn toàn với siêu vũ khí Pegasus vốn chỉ được chào bán cho các cơ quan chính phủ với mức giá cắt cổ lên đến hàng triệu USD, _stalkerware_ lại là một chủng loại phần mềm giám sát giá rẻ và dễ tiếp cận hơn rất nhiều, thường được rao bán trực tiếp cho các cá nhân với mục đích đen tối là dùng để kiểm soát và bạo hành tinh thần trong các mối quan hệ thân mật.

Những đại diện stalkerware vô cùng điển hình như mSpy, FlexiSPY, hoverwatch hoặc Spyfone đang được bày bán một cách công khai và trơ trẽn trên internet (chúng thường ngụy trang dưới những cái tên mỹ miều như phần mềm _parental control software_ để quản lý [trẻ em](https://nhavan.vn/bai-viet/tre-can-ton-giao) hay phần mềm _employee monitoring_ để theo dõi nhân viên) với mức giá thuê bao chỉ rơi vào khoảng vài chục cho đến vài trăm USD cho mỗi tháng sử dụng.

Về mặt kỹ thuật, các phần mềm stalkerware thường không có đủ trình độ để khai thác các lỗ hổng zero – day đắt tiền, mà thay vào đó, chúng bắt buộc phải được cài đặt một cách thủ công trực tiếp lên thiết bị của nạn nhân – đồng nghĩa với việc người vận hành chúng bắt buộc phải tìm cách truy cập vật lý được vào thiết bị trong khoảng vài phút và thông thường là họ phải biết luôn cả mật khẩu mở khóa màn hình.

Ngay sau khi quá trình cài đặt hoàn tất, stalkerware sẽ bắt đầu thực hiện các chức năng giám sát theo dõi gần tương tự như Pegasus nhưng lại tỏ ra kém tinh vi hơn rất nhiều trong khoản ngụy trang tránh phát hiện.

Do sự yếu kém này, stalkerware thường rất hay bị tóm gáy bởi các phần mềm bảo mật di động và quá trình hoạt động của nó cũng có thể để lại những dấu hiệu nhận biết rõ ràng hơn rất nhiều so với Pegasus (chẳng hạn như việc làm tăng nhiệt độ của thiết bị một cách bất thường, tiêu thụ cạn kiệt dung lượng pin nhanh hơn, hoặc sinh ra các luồng lưu lượng data mạng bất thường).

Các nhà hoạt động nhân quyền lên tiếng phản biện rằng việc các chợ ứng dụng vẫn tiếp tục cho phép stalkerware tồn tại dưới vỏ bọc phần mềm quản lý là một sự đồng lõa gián tiếp với bạo lực. Dù các công ty công nghệ đã có nhiều động thái thanh lọc, nhưng việc định nghĩa ranh giới giữa phần mềm quản lý hợp pháp và phần mềm gián điệp lạm dụng vẫn là một vùng xám [pháp lý](https://nhavan.vn/bai-viet/tieu-chuan-hop-ly) khó giải quyết.

image: https://nhavan.org/anh/van/mat-ma-hoc-12.jpg

Hậu quả thảm khốc mà stalkerware gây ra cho những nạn nhân của bạo lực gia đình hay bạo lực bạn bè là vô cùng tàn nhẫn và đặc biệt nghiêm trọng: Kẻ có hành vi lạm dụng hoàn toàn có thể [nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) được chính xác vị trí tọa độ của nạn nhân mọi lúc mọi nơi, tự do đọc mọi thông tin liên lạc (bao gồm luôn cả những kế hoạch trốn chạy khỏi mối quan hệ độc hại hay các liên lạc cầu cứu với cơ quan hỗ trợ pháp lý), và theo dõi sát sao mọi hành động thao tác trên thiết bị – điều này đã vô hiệu hóa một cách hoàn toàn khả năng nạn nhân có thể vạch ra một kế hoạch an toàn để tự cứu lấy mình mà không bị kẻ xấu phát hiện.

### Tấn công truy cập vật lý và các công cụ pháp y chuyên dụng

Hình thức tấn công vật lý (physical access attack) thường xuyên xảy ra khi kẻ tấn công bằng một cách nào đó giành được quyền truy cập vật lý mang tính chất tạm thời vào thiết bị của nạn nhân – khoảng thời gian này có thể chỉ kéo dài vỏn vẹn trong vài phút đồng hồ. Một khi đã nắm trong tay quyền truy cập vật lý, hàng loạt các kịch bản tấn công nguy hiểm sẽ lập tức trở nên khả thi:

– Thực hiện việc cài đặt stalkerware nếu như chúng đã nắm được mật khẩu mở khóa thiết bị.

– Dùng các thủ thuật để khởi động thiết bị vào chế độ khôi phục hệ thống (Recovery Mode) và sau đó tiến hành khai thác các lỗ hổng bảo mật nằm trong bootloader.

– Trên các thiết bị chạy Android đời cũ không được trang bị tính năng mã hóa toàn bộ đĩa, chúng có thể tháo máy và sao chép toàn bộ hệ thống file một cách trực tiếp từ phần cứng bộ nhớ flash.

– Áp dụng các công cụ pháp y thương mại đắt tiền như Cellebrite UFED hay GrayKey để tiến hành khai thác các lỗ hổng sâu bên trong trình tự khởi động hay tấn công vào cơ chế giải mã của thiết bị.

Cellebrite là một tập đoàn công nghệ sừng sỏ đến từ Israel chuyên cung cấp các giải pháp pháp y kỹ thuật số hạng nặng dành cho các cơ quan thực thi [pháp luật](https://nhavan.vn/bai-viet/do-luong-phap-luat) và các chính phủ trên toàn cầu. Hệ thống thiết bị UFED do Cellebrite sản xuất đang được rất nhiều các cơ quan cảnh sát điều tra trên thế giới tin tưởng sử dụng để bẻ khóa và truy cập vào kho dữ liệu từ các điện thoại bị tịch thu.

Mặc dù hãng Cellebrite tuyệt đối không công bố chi tiết về những khả năng kỹ thuật của mình, nhưng các hồ sơ thu thập được từ tòa án và những bản báo cáo điều tra từ giới báo chí đã chỉ ra một sự thật rằng công ty này hoàn toàn có thể trích xuất dữ liệu thành công từ rất nhiều mẫu điện thoại iPhone và Android ngay cả khi chúng đang được bảo vệ chặt chẽ bằng lớp mã PIN.

Nhằm phản kháng lại điều này, đội ngũ của Signal đã công bố một loạt các phát hiện về lỗ hổng phần mềm tồn tại trong chính phần mềm của hãng Cellebrite vào năm 2021 nhằm tạo ra một áp lực truyền thông buộc hãng Cellebrite phải lo đi cải thiện bảo mật cho chính các sản phẩm của họ.

Ở một bên kia chiến tuyến, GrayKey lại là một thiết bị pháp y tương tự được công ty Grayshift (có trụ sở tại Mỹ) phát triển, và hệ thống này được nhiều nguồn tin báo cáo là có năng lực bẻ khóa thành công các thiết bị iPhone sử dụng mã PIN sáu chữ số chỉ trong vòng vài giờ đồng hồ. Nguyên lý hoạt động của các thiết bị này không phải là lao đầu vào tấn công phá vỡ hệ thống mã hóa, mà chúng sử dụng thủ thuật để tấn công vào cơ chế giới hạn số lần nhập sai mã PIN – lợi dụng việc trong một số phiên bản iOS cũ có tồn tại lỗ hổng lập trình cho phép vô hiệu hóa đi tính năng giới hạn này.

### Sự tàn phá vô hình từ các cuộc tấn công chuỗi cung ứng

Trong tất cả các kịch bản, tấn công chuỗi cung ứng (supply chain attack) là một phương thức nhắm thẳng vào quy trình sản xuất hay các kênh phân phối phần mềm nhằm mục đích chèn các đoạn code độc hại vào sâu bên trong các ứng dụng hợp lệ ngay từ trước khi chúng kịp đến tay của người dùng cuối. Đây được giới an ninh mạng đánh giá là một trong những loại hình tấn công mạng khó bị phát hiện và khó [xây dựng hệ thống](https://nhavan.vn/bai-viet/xay-dung-truong-ton) phòng thủ nhất.

Một sự kiện lịch sử điển hình là cuộc tấn công XcodeGhost xảy ra vào năm 2015, khi những kẻ tấn công đã khéo léo chèn các đoạn code độc hại vào bên trong một phiên bản Xcode (bộ công cụ phát triển phần mềm chính thức của Apple) bị làm giả và phân phối trôi nổi qua các kênh không chính thức ở thị trường Trung Quốc.

Hậu quả là, vô số các nhà phát triển iOS đã vô tình sử dụng phải phiên bản Xcode bị lây nhiễm này để tiến hành biên dịch ứng dụng của họ, và kết quả là có rất nhiều các ứng dụng hoàn toàn hợp lệ đang nằm trên kho App Store đã bị tiêm nhiễm code độc hại – cuộc tấn công này đã ảnh hưởng nghiêm trọng đến hơn 4000 ứng dụng lớn nhỏ, bao gồm cả siêu ứng dụng WeChat.

Về mảng phần cứng, các cuộc tấn công chuỗi cung ứng phần cứng – liên quan đến việc chèn các con chip giám sát vật lý hay cố tình thay đổi cấu trúc firmware ngay trong quá trình sản xuất tại nhà máy – dù ít khi được xác nhận một cách công khai nhưng nó vẫn luôn là một mối lo ngại thường trực và ám ảnh trong môi trường an ninh quốc gia.

Một bản báo cáo chấn động của tờ Bloomberg vào năm 2018 (mặc dù đã gây ra rất nhiều tranh cãi) đã đưa ra cáo buộc cho rằng các vi mạch Supermicro được lắp đặt trong máy chủ của rất nhiều các công ty công nghệ Mỹ đã bị gián điệp chèn thêm các con chip lạ ngay trong chuỗi sản xuất tại nhà máy ở Trung Quốc – các cáo buộc này ngay lập tức bị các công ty có liên quan lên tiếng phủ nhận kịch liệt nhưng nó vẫn chưa bao giờ được xác nhận hay phủ nhận một cách dứt khoát và rõ ràng từ phía các cơ quan điều tra.

## Chiến lược phòng thủ và các biện pháp giảm thiểu rủi ro

Việc xây dựng một hệ thống có khả năng bảo vệ hoàn toàn và chống lại tất cả mọi hình thức tấn công endpoint là một điều viễn tưởng – đặc biệt là khi phải đối đầu với các cuộc tấn công zero – click tàng hình từ Pegasus hay các chủng loại phần mềm gián điệp tinh vi cấp nhà nước tương đương. Tuy nhiên, việc áp dụng một loạt các biện pháp giảm thiểu đa tầng có thể giúp làm giảm đi đáng kể các rủi ro an ninh, đặc biệt là mang lại hiệu quả cao trong việc chống lại các cuộc tấn công hoạt động ở những tầng thấp hơn.

Phần này sẽ trình bày một chiến lược phòng thủ toàn diện, bắt đầu bằng việc duy trì kỷ luật cập nhật hệ thống liên tục, một hành động tuy đơn giản nhưng lại là chìa khóa chặn đứng hầu hết các nguy cơ.

Kế đó, chúng ta sẽ tìm hiểu về sự hy sinh tính tiện dụng để đổi lấy sự an toàn tuyệt đối thông qua Lockdown Mode trên các thiết bị Apple. Việc thiết lập các thói quen vệ sinh bảo mật vật lý, quản lý mật khẩu nghiêm ngặt và tối thiểu hóa bề mặt tấn công sẽ là những lớp giáp cuối cùng bảo vệ thiết bị.

Cuối cùng, khả năng nhận biết các dấu hiệu bị xâm phạm và biết cách sử dụng các công cụ kiểm tra sẽ giúp người dùng đưa ra những quyết định phản ứng kịp thời trước khi quá muộn.

### Kỷ luật cập nhật hệ thống và vá lỗi phần mềm

Một trong những biện pháp phòng thủ mang ý nghĩa quan trọng nhất và đem lại hiệu quả cao nhất chính là việc người dùng phải duy trì kỷ luật cập nhật hệ điều hành và các ứng dụng trên máy ngay lập tức khi các nhà sản xuất tung ra bản vá lỗi. Thống kê đã chỉ ra rằng, phần lớn các lỗ hổng đang bị tin tặc khai thác trong môi trường thực tế đều là các _known vulnerabilities_ (tức là những lỗ hổng đã được biết đến và đã được phát hành bản vá) chứ hoàn toàn không phải là các siêu vũ khí zero – day: Quy trình thông thường là sau khi Apple hay Google phát hành bản vá cho một lỗ hổng và công bố thông tin bản cập nhật, chi tiết về lỗ hổng đó sẽ dần dần được giới bảo mật biết đến và đây cũng là lúc những kẻ tấn công bắt đầu xắn tay vào việc tạo ra các công cụ khai thác mã nguồn mở để nhắm trực diện vào các thiết bị chậm chạp chưa được cập nhật.

Một số người dùng có thói quen trì hoãn cập nhật vì lo ngại các bản vá mới sẽ làm giảm hiệu năng thiết bị hoặc gây lỗi không tương thích. Dù lo ngại này thỉnh thoảng trở thành hiện thực, nhưng rủi ro về hiệu năng hoàn toàn không đáng để đánh đổi với nguy cơ bị biến thành nạn nhân của tội phạm mạng.

Tập đoàn NSO Group và các nhà cung cấp phần mềm gián điệp sừng sỏ khác luôn phải đối mặt với một áp lực là liên tục đầu tư phát triển các lỗ hổng zero – day mới toanh, đơn giản bởi vì các zero – day cũ của họ thường xuyên bị Apple và Google vá lại một cách rất nhanh chóng ngay sau khi chúng bị giới phân tích phát hiện.

Điển hình như sau khi xảy ra sự cố FORCEDENTRY vào năm 2021, hãng Apple đã có phản ứng thần tốc khi phát hành ngay một bản vá khẩn cấp chỉ trong vòng vài ngày. Kịch bản sau đó rất rõ ràng: Những thiết bị được cập nhật ngay lập tức sẽ không còn bị đe dọa bởi lỗ hổng đó nữa; ngược lại, những thiết bị cập nhật chậm trễ sẽ tiếp tục trở thành mục tiêu dễ xơi của hacker.

Những dữ liệu thống kê uy tín từ nhóm Google Project Zero đã một lần nữa cho thấy rằng hầu hết các lỗ hổng đang bị lợi dụng để khai thác trong tự nhiên đều đã được các hãng phần mềm vá lại từ trước khi những cuộc khai thác đó bị các hệ thống giám sát ghi nhận – điều này chứng minh một cách cay đắng rằng, nhóm người dùng lười cập nhật chính là nhóm đối tượng dễ bị tổn thương và bị tấn công nhất.

### Sự đánh đổi của Lockdown Mode và bảo mật vật lý

Hãng Apple đã chính thức giới thiệu _Lockdown Mode_ (Chế độ khóa cứng) vào trong phiên bản hệ điều hành iOS 16 (ra mắt năm 2022), biến nó thành một tính năng bảo vệ đặc biệt dành riêng cho nhóm người dùng đang phải đối mặt với nguy cơ bị tấn công cao độ. Khi được kích hoạt, chế độ Lockdown Mode sẽ lạnh lùng vô hiệu hóa đi rất nhiều các tính năng tiện ích của iOS vốn dĩ có bề mặt tấn công khá lớn: Các loại tệp đính kèm phức tạp qua iMessage sẽ bị hệ thống chặn đứng; tính năng xem trước liên kết sinh động (link preview) bị tắt ngúm; một số công nghệ kết xuất web phức tạp trong Safari sẽ bị vô hiệu hóa; mọi kết nối qua cổng USB sẽ bị hạn chế tối đa khi thiết bị đang trong trạng thái khóa; các cấu hình quản lý thiết bị di động bị giới hạn nghiêm ngặt; và các lời mời gọi FaceTime đến từ những người không có trong danh bạ sẽ bị chặn không thương tiếc.

Việc áp đặt những hạn chế nghiêm ngặt này đã giúp giảm đi một cách đáng kể bề mặt tấn công của các lỗ hổng zero – click: Bởi vì rất nhiều vector tấn công của phần mềm Pegasus đều phụ thuộc hoàn toàn vào các tính năng xử lý nội dung phong phú nằm trong ứng dụng iMessage và trình duyệt Safari – và những tính năng này đã bị Lockdown Mode vô hiệu hóa hay hạn chế một cách đáng kể.

Apple đã tự hào báo cáo rằng họ chưa hề ghi nhận bất kỳ một trường hợp nào phần mềm Pegasus có thể xâm phạm thành công vào một thiết bị đang bật Lockdown Mode tính đến thời điểm thống kê của năm 2024.

Có thể thấy, chế độ Lockdown Mode là một sự lựa chọn phù hợp dành cho các nhà báo, các luật sư, những nhà hoạt động xã hội và các cá nhân đang có nguy cơ rủi ro cao – đó là những [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) sẵn sàng chấp nhận hi sinh đi một số tính năng tiện dụng để đổi lấy một sự bảo mật tuyệt vời hơn.

Đối với những người dùng phổ thông, việc sử dụng Lockdown Mode có thể là một sự bảo vệ thái quá và không thực sự cần thiết.

image: https://nhavan.org/anh/van/mat-ma-hoc-12.jpg

Về khía cạnh bảo vệ phần cứng, việc thiết lập một mã PIN hay một dải mật khẩu mạnh chính là tuyến phòng thủ vật lý quan trọng nhất để chống lại các cuộc tấn công vật lý. Một dãy mã PIN gồm sáu chữ số là tiêu chuẩn tối thiểu cần có; sử dụng một mật khẩu kết hợp cả chữ và số dài hơn thì sẽ mang lại độ an toàn tốt hơn nhưng nó sẽ làm giảm đi sự tiện lợi khi mở khóa.

Người dùng tuyệt đối không nên sử dụng các mã PIN quá dễ đoán như sử dụng ngày tháng năm sinh hay các mẫu số lặp đơn giản.

Việc chủ động bật tính năng _Erase Data_ (trên iOS) hay _Auto Factory Reset_ (trên Android) để máy tự động xóa sạch dữ liệu sau một số lần nhập sai mã PIN cho phép là một hành động cực kỳ thông minh – điều này sẽ [bảo vệ dữ liệu](https://nhavan.vn/bai-viet/bao-ve-du-lieu) chống lại các thuật toán phá mật khẩu brute – force vật lý khi thiết bị không may bị kẻ xấu tịch thu.

Nguyên tắc bất di bất dịch là không bao giờ được phép để thiết bị của mình nằm hớ hênh mà không có người giám sát ở những nơi mà nó có thể bị truy cập vật lý bởi những người không đáng tin cậy.

Người dùng cũng không được phép kết nối điện thoại vào các dàn máy tính lạ hay cắm vào các bộ sạc vô danh ở những nơi công cộng (cảnh giác với thuật ngữ _juice jacking_ – một hình thức tấn công cài cắm malware qua các cổng USB sạc công cộng). Việc luôn mang theo và sử dụng loại cáp sạc bị cắt đứt đường truyền dữ liệu (data – blocker cable) là một giải pháp an toàn tuyệt đối khi cần phải sạc pin ở các khu vực công cộng.

Công nghệ Mã hóa toàn bộ đĩa (full disk encryption) hiện nay đã trở thành một tiêu chuẩn kỹ thuật mặc định trên hầu hết cả hai nền tảng iOS và Android hiện đại, cung cấp khả năng bảo vệ dữ liệu mạnh mẽ khi thiết bị đang ở trạng thái tắt nguồn. Tuy nhiên, một điều vô cùng quan trọng cần phải khắc cốt ghi tâm là dữ liệu của bạn chỉ thực sự được bảo vệ khi thiết bị đang ở trạng thái _tắt nguồn hoàn toàn hay chưa từng được mở khóa lần đầu tiên sau khi khởi động máy_ – bởi vì ngay sau khi thiết bị đã được nhập mã mở khóa và hệ thống đang chạy, chiếc khóa dùng để giải mã dữ liệu sẽ thường trực nằm gọn trong bộ nhớ RAM và lúc này các công cụ pháp y hiện đại hoàn toàn có thể tìm cách tiếp cận và đánh cắp nó.

Đặc điểm kỹ thuật này đã tạo ra một _ngưỡng ranh giới_ (threshold) bảo mật: Một chiếc điện thoại đang bật nguồn và đang được sử dụng chính là một mục tiêu dễ dàng để bị tấn công hơn rất nhiều so với một chiếc điện thoại đang bị tắt nguồn hoàn toàn.

### Nghệ thuật tối thiểu hóa bề mặt tấn công và nhận diện sự thỏa hiệp

Triết lý tối thiểu hóa bề mặt tấn công là một chiến lược phòng thủ chủ động nhằm cắt giảm đi số lượng cũng như sự phức tạp của các khối code có tiềm năng bị kẻ thù khai thác. Để hiện thực hóa triết lý này, người dùng cần tuân thủ các biện pháp cụ thể sau:

– Chủ động tắt ngay các tính năng kết nối khi không có [nhu cầu](https://nhavan.vn/bai-viet/nhu-cau-doc-dao) sử dụng: Tắt sóng Bluetooth khi không dùng; điều chỉnh tính năng AirDrop chỉ mở cho danh bạ hoặc tắt nó hoàn toàn khi không có nhu cầu (từng có một lỗ hổng trong AirDrop cho phép tin tặc tấn công từ xa). Tính năng iMessage trên hệ điều hành iOS hoàn toàn có thể bị vô hiệu hóa nếu người dùng không dùng đến – thao tác này sẽ giúp giảm đi một cách đáng kể bề mặt tấn công của các lỗ hổng zero – click.

– Thiết lập hàng rào hạn chế tin nhắn từ người lạ: Các ứng dụng nhắn tin như Signal và WhatsApp đều có cung cấp các cài đặt cho phép chỉ nhận tin nhắn từ những người có trong danh bạ hay chỉ phản hồi tin nhắn từ những người đã được chủ nhân cho phép. Việc này sẽ giúp giảm thiểu đến mức thấp nhất nguy cơ thiết bị phải nhận các nội dung độc hại zero – click được phóng đến từ những kẻ tấn công hoàn toàn vô danh.

– Tuyệt đối nói không với việc cài đặt các ứng dụng đến từ các nguồn trôi nổi bên ngoài app store chính thức: Các file ứng dụng APK tải từ bên ngoài Google Play hay các ứng dụng bị sideloaded trên iOS không trải qua vòng kiểm duyệt gắt gao của Apple đều có nguy cơ rất cao bị nhúng sẵn các mã malware được ẩn giấu cực kỳ kỹ lưỡng.

– Dành thời gian xem xét thật kỹ lưỡng các quyền của ứng dụng (app permissions): Nếu một ứng dụng yêu cầu người dùng cấp cho nó những quyền hạn hoàn toàn không hề liên quan gì đến chức năng chính của nó (ví dụ dễ thấy nhất là một ứng dụng đèn pin lại đòi hỏi quyền truy cập vào danh bạ) thì đây chắc chắn là một dấu hiệu cực kỳ đáng ngờ cần phải bị xóa bỏ ngay lập tức.

Khả năng phát hiện sớm các dấu hiệu xâm nhập là vô cùng quan trọng bởi vì có một số biện pháp tự vệ vẫn có thể được thực hiện ngay sau khi phát hiện ra sự cố xâm phạm (như việc thay đổi ngay thiết bị, lập tức thay đổi các thông tin tài khoản, và gửi tin nhắn thông báo khẩn cấp cho các đối tác liên lạc).

Những dấu hiệu cảnh báo bất thường mà người dùng cần phải lưu tâm bao gồm: Thân máy của thiết bị đột nhiên nóng lên một cách bất thường ngay cả khi không chạy các tác vụ nặng; tốc độ tiêu thụ pin sụt giảm nhanh hơn mức bình thường rất nhiều; lưu lượng truy cập data mạng có dấu hiệu tăng vọt bất thường (người dùng nên thường xuyên kiểm tra thông số này trong phần cài đặt thiết bị); tốc độ xử lý của thiết bị trở nên chậm chạp một cách khó hiểu; và đèn báo hiệu của cụm camera hay micro tự động bật sáng mà không có lý do rõ ràng.

Công cụ bảo mật _iVerify_ do tổ chức Trail of Bits phát triển đang cung cấp một chức năng kiểm tra an ninh cơ bản dành cho các thiết bị iOS, giúp phát hiện ra một số các chỉ số thỏa hiệp [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong).

Ở một cấp độ chuyên nghiệp hơn, bộ công cụ _Mobile Verification Toolkit_ (MVT) do tổ chức Amnesty International cung cấp là một vũ khí mạnh mẽ hơn rất nhiều nhưng nó lại yêu cầu người thao tác phải có các kỹ năng kỹ thuật sâu rộng và đòi hỏi thiết bị phải được backup đầy đủ dữ liệu để công cụ có thể tiến hành phân tích.

Dành riêng cho những người dùng đang đối mặt với những nguy cơ đặc biệt cao, tổ chức Access Now hiện đang cung cấp một dịch vụ hỗ trợ mang tên _Digital Security Helpline_ chuyên trợ giúp phân tích và xử lý các thiết bị đang bị nghi ngờ là đã bị tin tặc xâm phạm.

## Bức tranh thực tế và sự lan rộng của ngành công nghiệp phần mềm gián điệp

Việc thấu hiểu chính xác ai là những người đang sử dụng phần mềm gián điệp và họ đang nhắm vào những mục tiêu nào sẽ giúp cộng đồng có được một cái nhìn đúng đắn để đánh giá đúng mức độ rủi ro trong thực tế. Tập đoàn NSO Group luôn mạnh miệng tuyên bố rằng siêu vũ khí Pegasus của họ chỉ được cấp phép bán cho các cơ quan chính phủ đã qua kiểm duyệt gắt gao để phục vụ duy nhất cho mục đích chống tội phạm và khủng bố.

Tuy nhiên, bản báo cáo chấn động của Project Pegasus vào năm 2021 sau khi phân tích một danh sách bị rò rỉ chứa 50.000 số điện thoại được coi là mục tiêu tiềm năng đã phát hiện ra rằng, trong danh sách đó có sự xuất hiện của rất nhiều các phóng viên báo chí, các nhà hoạt động nhân quyền quả cảm, giới luật sư, doanh nhân và cả các nhà chính trị đối lập – họ hoàn toàn không phải là tội phạm hay các phần tử khủng bố.

Tổ chức Công dân Lab (thuộc Đại học Toronto) trong suốt nhiều năm ròng rã theo dõi dấu vết của Pegasus đã thu thập đủ bằng chứng để xác nhận rằng phần mềm này đã xâm phạm thành công vào thiết bị của hơn 50 nhà báo điều tra độc lập, hơn 60 người có mối quan hệ thân cận với tỷ phú Jeff Bezos, vô số các thành viên chính phủ của nhiều quốc gia khác nhau và cả các nhà hoạt động dân chủ đang sinh sống tại Azerbaijan, Bahrain, Hungary, Ấn Độ, Kazakhstan, Mexico, Morocco, Rwanda, Saudi Arabia, Togo và cả UAE.

Những luận điểm phản biện chính trị thường cho rằng việc giám sát diện rộng là cần thiết để bảo vệ an ninh quốc gia.

Tuy nhiên, ranh giới giữa bảo vệ an ninh và đàn áp bất đồng chính kiến là vô cùng mong manh, và việc sử dụng các công cụ quân sự nhắm vào dân thường luôn là một sự vi phạm nhân quyền nghiêm trọng.

Sự lộng hành của NSO Group đã vấp phải những sự phản kháng mãnh liệt từ các tập đoàn công nghệ lớn: WhatsApp đã chính thức đâm đơn kiện NSO Group vào năm 2019 ngay sau khi họ phát hiện ra rằng Pegasus đã lợi dụng một lỗ hổng trên WhatsApp để nhắm thẳng mục tiêu vào hơn 1400 người dùng, và trong số đó có rất nhiều người là các nhà báo và nhà hoạt động xã hội.

Gã khổng lồ Apple cũng không chịu [ngồi yên](https://nhavan.vn/bai-viet/doi-mat-co-don) khi đã tiến hành khởi kiện NSO Group vào năm 2021 sau khi xảy ra sự cố bảo mật FORCEDENTRY.

Một bước ngoặt pháp lý đã diễn ra khi Tòa án Liên bang Mỹ đưa ra một phán quyết vào năm 2024 cho phép vụ kiện của hãng WhatsApp được tiếp tục tiến hành, và đây được ghi nhận là lần đầu tiên trong lịch sử một nhà cung cấp phần mềm gián điệp thương mại phải đứng ra đối mặt với những trách nhiệm pháp lý ngay tại nước Mỹ vì các hoạt động do khách hàng của họ gây ra.

Bộ Thương mại Mỹ cũng đã có những biện pháp trừng phạt cứng rắn khi chính thức đưa NSO Group vào danh sách đen (Entity List) vào năm 2021, từ đó hạn chế đi một cách đáng kể khả năng NSO Group có thể tiếp cận mua các công nghệ và dịch vụ có nguồn gốc từ Mỹ.

Rất nhiều các quốc gia thuộc khối EU cũng đã rục rịch bắt đầu mở các cuộc điều tra về việc phần mềm Pegasus đã được sử dụng như thế nào để giám sát các công dân và nhà chính trị ngay trong nội bộ khối EU, và ngọn lửa điều tra này càng bùng cháy mạnh mẽ hơn đặc biệt là sau khi có sự cố phát hiện ra điện thoại của Thủ tướng Tây Ban Nha Pedro Sánchez và một số các nhà lãnh đạo cấp cao khác đã bị tin tặc xâm phạm.

image: https://nhavan.org/anh/van/mat-ma-hoc-14.jpg

Tuy nhiên, sự thật đáng buồn là NSO Group không phải là công ty duy nhất đang kiếm tiền từ ngành công nghiệp hắc ám này. Một [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) rộng lớn của các phần mềm gián điệp thương mại đang hoạt động sôi nổi. _Predator_ do Cytrox (thuộc nhóm Intellexa Alliance) phát triển đang vươn lên trở thành một đối thủ cạnh tranh trực tiếp và đáng gờm của Pegasus với những khả năng phá hoại tương tự.

Tổ chức Citizen Lab cùng nhiều nhà nghiên cứu khác đã thu thập được hồ sơ cho thấy Predator đang ráo riết nhắm vào các nhà báo và chính trị gia hoạt động tại Ai Cập, Armenia, Hy Lạp, Ivory Coast, Madagascar, Serbia và rất nhiều những vùng lãnh thổ khác.

Phần mềm FinFisher (hay còn gọi là FinSpy) thuộc sở hữu của Gamma Group là một phần mềm gián điệp do liên minh Anh – Đức phát triển và nó đã bị Citizen Lab ghi nhận là đang được sử dụng để chống lại các nhà hoạt động dân chủ ở Bahrain, Ethiopia và vô số các quốc gia khác trên thế giới. Tổ chức RCS Lab (đến từ Italy) đã cho ra đời phần mềm gián điệp Hermit, và công cụ này đã được giới quan sát ghi nhận là đang được sử dụng rầm rộ ở Italy và Kazakhstan.

Công ty Hacking Team (cũng của Italy) – một tổ chức trớ trêu thay lại bị chính các hacker vô danh xâm nhập vào năm 2015 khiến cho hàng loạt tài liệu nội bộ bị phơi bày rò rỉ – cũng đã và đang bán phần mềm gián điệp _Remote Control System_ của họ cho rất nhiều các chính phủ có đường lối cai trị độc tài.

Khi cộng gộp lại tất cả các dữ liệu, theo công trình nghiên cứu của Citizen Lab và Amnesty International, hiện tại đang có tới hơn 20 công ty thương mại chuyên kinh doanh lĩnh vực bán phần mềm gián điệp với sức mạnh cấp độ nhà nước, và thị trường ngầm này được các chuyên gia [kinh tế](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam) ước tính có trị giá lên tới hàng tỷ USD trong mỗi một năm hoạt động.

Mặc dù không phải bất kỳ một người dùng thông thường nào cũng sẽ trở thành mục tiêu săn đuổi của các loại công cụ cực kỳ đắt tiền này, nhưng sự bành trướng và lan rộng của thị trường mua bán lỗ hổng này đã cho chúng ta thấy một điều rõ ràng rằng rào cản [tài chính](https://nhavan.vn/bai-viet/tien-bac-cua-cai) để sở hữu chúng không còn là đặc quyền chỉ dành riêng cho các cơ quan tình báo quy mô lớn nữa.

## Tầm nhìn chiến lược về an toàn thông tin toàn diện

Các cuộc tấn công vào thẳng thiết bị đầu cuối đã phơi bày một giới hạn cơ bản mang tính chất không thể vượt qua của công nghệ mã hóa đầu cuối: _Hệ thống máy tính không thể nào thực hiện đồng thời việc vừa mã hóa dữ liệu bảo mật lại vừa đem nó hiển thị ra cho người dùng đọc được._ Ngay tại cái điểm hiển thị thông tin ra màn hình, mọi lớp mã hóa đã hoàn thành xong nhiệm vụ bảo vệ của mình và thiết bị phần cứng bắt buộc phải được đặt [niềm tin](https://nhavan.vn/bai-viet/chan-ly-duy-nhat) để nó có thể xử lý các khối dữ liệu đã được giải mã.

Nếu như cái niềm tin mong manh đó bị phá vỡ hoàn toàn – bởi các loại phần mềm gián điệp đang âm thầm khai thác các lỗ hổng của hệ điều hành – thì toàn bộ cái hệ thống bảo mật bằng [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) được xây dựng cực kỳ công phu ở phía trên sẽ ngay lập tức trở nên vô nghĩa.

Mặc dù vậy, điều này tuyệt đối không đồng nghĩa với việc công nghệ mã hóa đầu cuối là một thứ đồ bỏ đi hay vô ích. Trái ngược lại hoàn toàn: Đối với đại đa số người dùng và trong phần lớn các kịch bản đối mặt với mối đe dọa thông thường, công nghệ mã hóa đầu cuối thực sự cung cấp một sự bảo vệ mang tính chất sống còn và vô cùng quan trọng.

Một kẻ tấn công mạng thông thường hoàn toàn không thể đọc trộm được các tin nhắn Signal khi chúng đang bay trên đường truyền, chúng không thể cạy phá để đọc chúng từ các máy chủ lưu trữ của Signal và chúng cũng bất lực trong việc giải mã chúng nếu có vô tình chặn bắt được các lưu lượng mạng đó.

Chỉ những kẻ nào có đủ khả năng để xâm phạm một cách trực tiếp vào sâu bên trong thiết bị phần cứng mới có hy vọng đọc được nội dung – và để làm được điều kiện đó đòi hỏi một sự đầu tư vô cùng đáng kể về trình độ kỹ thuật và thường tiêu tốn những nguồn tài nguyên tài chính khổng lồ.

Một hệ [tư tưởng](https://nhavan.vn/bai-viet/nghi-ngo-nhan-thuc) thực tiễn và đúng đắn nhất về bảo mật luôn đòi hỏi chúng ta phải có một cái nhìn bao quát về cả hai lớp phòng thủ: Người dùng cần phải sử dụng Signal hay các ứng dụng mã hóa mạnh mẽ _và_ đồng thời cũng phải chủ động áp dụng các thói quen vệ sinh bảo mật thiết bị ở một mức độ thật sự tốt – như việc cập nhật phần mềm thường xuyên, kích hoạt chế độ Lockdown Mode khi cảm thấy cần thiết, sử dụng các dải mật khẩu mạnh, và luôn ghi nhớ nguyên tắc tối thiểu hóa bề mặt tấn công.

Tuyệt đối không một ai trong chúng ta cần phải băn khoăn lựa chọn giữa một giao thức mã hóa tốt hay một sự bảo mật thiết bị tốt: Bởi vì cả hai yếu tố này luôn luôn bổ sung khiếm khuyết cho nhau và cả hai lớp phòng thủ này đều là những điều kiện tiên quyết và cần thiết để tạo nên một [kiến trúc bảo mật](https://nhavan.vn/bai-viet/nhan-tin-bao-mat) tổng thể thực sự vững vàng.

image: https://nhavan.org/anh/van/mat-ma-hoc-10.jpg