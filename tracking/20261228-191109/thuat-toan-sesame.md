---
pubDatetime: 2024-03-22T10:10:00Z
title: Thuật toán Sesame và quản lý mã hóa đa thiết bị
description: SESAME là kiến trúc bảo mật tiên tiến được phát triển nhằm cung cấp giải pháp xác thực và quản lý khóa toàn diện trong môi trường phân tán. Trong kỷ nguyên viễn thông kỹ thuật số hiện đại, việc đảm bảo an toàn thông tin không chỉ dừng lại.
image: https://nhavan.org/anh/van/mat-ma-hoc-14.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - ma hoa thong tin
  - bao mat thong tin
  - sesame
  - da thiet bi
  - quan ly phien
  - session management
  - double ratchet
  - x3dh
  - forward secrecy
  - future secrecy
  - delivery receipt
  - message retransmission
  - identity key
  - device record
  - ma hoa dau cuoi
  - bat dong bo
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_SESAME là kiến trúc bảo mật tiên tiến được phát triển nhằm cung cấp giải pháp xác thực và quản lý khóa toàn diện trong môi trường phân tán._

## Bối cảnh ra đời và vai trò cốt lõi của thuật toán Sesame

Trong kỷ nguyên viễn thông kỹ thuật số hiện đại, việc đảm bảo an toàn thông tin không chỉ dừng lại ở các phương trình mật mã học đối xứng hay bất đối xứng đơn thuần, mà còn vấp phải một rào cản vô cùng to lớn mang tên sự phân mảnh thiết bị phần cứng. Thuật toán Sesame ra đời như một câu trả lời hoàn hảo cho bài toán quản lý phiên [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) trong một môi trường mạng lưới đa thiết bị hoàn toàn không đồng bộ.

Khi các giao thức nền tảng cốt lõi như giao thức thỏa thuận khóa Diffie – Hellman mở rộng ba bước hay hệ thống bánh răng kép tỏ ra bất lực trước các kịch bản người dùng liên tục thêm mới, xóa bỏ thiết bị hoặc khôi phục [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) từ các bản sao lưu cũ, thuật toán Sesame đã thiết lập một hệ thống quản trị trạng thái vô cùng tinh vi.

Bằng cách điều hướng luồng dữ liệu thông qua cơ chế phân định phiên hoạt động và phiên dự phòng, hệ thống đảm bảo quá trình liên lạc mã hóa luôn diễn ra xuyên suốt, an toàn và hội tụ tuyệt đối mà không cần đến sự can thiệp của các máy chủ đồng bộ thời gian trung tâm.

Bài viết này đi sâu vào việc mổ xẻ và phân tích kiến trúc của thuật toán Sesame, một nền tảng quản lý phiên mã hóa tin nhắn được thiết kế đặc biệt cho các môi trường truyền thông không đồng bộ và có sự tham gia của nhiều thiết bị phần cứng khác nhau trên cùng một tài khoản người dùng. Mặc dù trong các tài liệu đặc tả ban đầu, thuật toán Sesame được giới thiệu như một bộ phận quản lý chuyên trách dành riêng cho các phiên liên lạc của hệ thống bánh răng kép vốn được khởi tạo thông qua giao thức thỏa thuận khóa Diffie – Hellman mở rộng ba bước, nhưng xét về mặt bản chất cấu trúc toán học và logic vận hành, đây là một thuật toán mang tính tổng quát hóa cực cao.

Thuật toán Sesame hoàn toàn có đủ năng lực để tích hợp và hoạt động trơn tru với bất kỳ một sơ đồ thuật toán mã hóa tin nhắn dựa trên phiên nào, miễn là các sơ đồ đó đáp ứng được một số điều kiện kỹ thuật nhất định liên quan đến quy trình khởi tạo phiên kết nối và cách thức xử lý các thông điệp làm quen ban đầu.

Bài toán hóc búa nhất mà thuật toán Sesame được sinh ra để giải quyết bắt nguồn trực tiếp từ khoảng cách vời vợi giữa thế giới lý tưởng của các mô hình [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) lý thuyết và thế giới thực đầy rẫy sự hỗn loạn của các ứng dụng nhắn tin hiện đại.

image: https://nhavan.org/anh/van/mat-ma-hoc-14.jpg

Khi đứng độc lập, các giao thức nền tảng như giao thức thỏa thuận khóa Diffie – Hellman mở rộng ba bước và hệ thống bánh răng kép luôn mặc định giả định rằng hai bên tham gia [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) đang kết nối với nhau thông qua một kênh truyền dẫn duy nhất và ổn định. Tuy nhiên, thực tế môi trường mạng lại diễn biến phức tạp hơn rất nhiều: Một người dùng giả định là Mỹ Anh hoàn toàn có thể đang thao tác đồng thời trên cả điện thoại thông minh và máy tính bảng; trong khi đối tác liên lạc là Đan Nguyên lại liên tục thực hiện các thao tác thêm mới hoặc xóa bỏ các thiết bị phần cứng khỏi tài khoản của mình.

Tình huống sẽ càng trở nên rắc rối khi cả hai người dùng này cùng đồng thời khởi tạo các phiên liên lạc hướng về nhau, dẫn đến hệ quả là tạo ra hai phiên kết nối mã hóa chạy song song độc lập; hoặc khi một thiết bị gặp sự cố và bị khôi phục về một bản sao lưu dữ liệu cũ, làm phá vỡ hoàn toàn sự đồng bộ của trạng thái mã hóa hiện tại.

Mỗi một kịch bản biến động này đều có nguy cơ tạo ra các phiên liên lạc bị mồ côi, các phiên bị trùng lặp dữ liệu hoặc các trạng thái khóa mã hóa không ăn khớp với nhau – đây chính là những lỗ hổng mang tính hệ thống mà bản thân các giao thức mật mã cốt lõi không bao giờ tự mình giải quyết được.

Thuật toán Sesame giải quyết triệt để toàn bộ lớp [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) hóc búa này thông qua việc thiết lập một mô hình quản lý phiên nhất quán và mang tính tự hội tụ. Theo đó, mỗi một thiết bị phần cứng sẽ chủ động theo dõi và duy trì một phiên được đánh dấu là trạng thái hoạt động đối với mỗi một thiết bị từ xa mà nó đang giao tiếp, và bắt buộc phải sử dụng chính phiên hoạt động đó khi tiến hành mã hóa để gửi tin nhắn đi.

Khi một tin nhắn được hệ thống nhận vào thông qua một phiên vốn đang nằm ở trạng thái không hoạt động, thuật toán sẽ ngay lập tức thăng cấp phiên đó lên thành phiên hoạt động mới, đồng thời giáng cấp phiên hoạt động cũ và đẩy nó vào một danh sách dự phòng chờ xử lý.

Cơ chế luân chuyển trạng thái vô cùng đơn giản nhưng tinh tế này cung cấp một sự đảm bảo chắc chắn bằng toán học rằng trải qua không gian và thời gian, bất kể hệ thống có tạo ra bao nhiêu phiên kết nối chạy song song đi chăng nữa, tất cả các thiết bị sẽ dần dần tự động hội tụ về việc sử dụng chung một phiên liên lạc duy nhất.

## Nền tảng giả định và mô hình kiến trúc của hệ thống phân tán

Trước khi tiến hành giải phẫu các thành phần kỹ thuật chi tiết của thuật toán, giới nghiên cứu mật mã học cần phải [nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) một cách tường tận bức tranh tổng quan về những nền tảng lý thuyết mà thuật toán Sesame được xây dựng trên đó, những bài toán thực tế đầy thách thức mà nó bắt buộc phải đối mặt và giải quyết, cũng như hệ thống các giả định dùng để mô hình hóa môi trường vận hành không dây.

Việc cung cấp một nền tảng phân tích vững chắc này là điều kiện tiên quyết để chúng ta có thể [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) một cách sâu sắc lý do tại sao từng quyết định thiết kế kiến trúc bên trong thuật toán Sesame lại được định hình theo cách thức như vậy.

Khác biệt hoàn toàn với các mô hình mật mã học lý thuyết thường tự ru ngủ mình trong các điều kiện môi trường vô trùng lý tưởng, thuật toán Sesame lựa chọn một con đường tiếp cận khắc nghiệt nhưng thực dụng hơn rất nhiều: Nó dựa trên một bộ khung giả định mô hình hóa một cách chính xác đến từng chi tiết môi trường vận hành thực tế của không gian mạng internet.

Thuật toán này tuyệt đối không đưa ra bất kỳ một giả định lý tưởng nào về sự an toàn hay độ tin cậy của hạ tầng mạng, mà thay vào đó, nó dũng cảm thừa nhận một thực tế phũ phàng rằng sự không đáng tin cậy trong truyền tải, sự thiếu đồng bộ về mặt thời gian giữa các thiết bị, và khả năng bị các thế lực thù địch tấn công đánh chặn là những đặc điểm cố hữu không thể tách rời của bất kỳ một hệ thống viễn thông công cộng nào.

### Giả định về giới hạn của máy chủ trung gian và tính chất hộp thư

Trong kiến trúc của thuật toán Sesame, một trong những nền tảng giả định quan trọng nhất và mang tính chất đột phá nhất chính là việc mô hình hóa giới hạn an toàn của máy chủ trung gian. Khác biệt hoàn toàn với các mô hình mạng viễn thông [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha) vốn thường đặt một niềm tin tuyệt đối vào tính trung thực và sự bảo mật của các hệ thống máy chủ định tuyến trung tâm, thuật toán Sesame được thiết kế dựa trên một triết lý phòng thủ cực đoan mang tên kiến trúc không tin cậy.

Trong hệ thống giả định này, máy chủ trung gian chỉ được giao phó một nhiệm vụ duy nhất là lưu trữ tạm thời các thông tin hiện tại của toàn bộ người dùng và thiết bị, đồng thời hoạt động như một trạm trung chuyển lưu trữ các tin nhắn mã hóa cho đến khi chúng được các thiết bị đích truy xuất.

Tuy nhiên, bản đặc tả kỹ thuật nhấn mạnh một cách rõ ràng rằng máy chủ này tuyệt đối không nhất thiết phải là một thực thể trung thực; hệ thống luôn luôn được đặt trong tình trạng báo động cao nhất, giả định rằng một kẻ tấn công mạng có trình độ cao đã hoàn toàn chiếm quyền kiểm soát hệ thống máy chủ đó.

Dưới sự thao túng của kẻ thù, máy chủ trung gian hoàn toàn có khả năng thực hiện hàng loạt các hành vi phá hoại tinh vi như cố tình làm hỏng cấu trúc gói tin, tự ý xóa bỏ các luồng dữ liệu quan trọng, xáo trộn thứ tự sắp xếp của các tin nhắn truyền đến, nhân bản trùng lặp các thông điệp cũ, hoặc thậm chí là tiêm nhiễm các tin nhắn giả mạo vào bên trong đường truyền trước khi chúng kịp cập bến hộp thư của người dùng cuối.

Điểm khác biệt mang tính chất sống còn ở đây là thuật toán Sesame tuyệt đối không dựa dẫm vào máy chủ để [bảo vệ tính toàn vẹn](https://nhavan.vn/bai-viet/tien-hoa-thuc-tai) hay tính bí mật của nội dung giao tiếp, mà nó chỉ khai thác máy chủ ở mức độ tối thiểu nhất có thể để duy trì sự vận hành vật lý của mạng lưới, chuyển giao toàn bộ gánh nặng bảo mật và xác thực về phía các thiết bị đầu cuối của người dùng.

Tiếp nối các giả định về máy chủ, thuật toán Sesame cũng xây dựng một mô hình thực tế và nghiêm ngặt đối với kiến trúc của hộp thư lưu trữ và vòng đời của các luồng tin nhắn. Theo thiết kế, mỗi một thiết bị phần cứng khi tham gia vào mạng lưới đều được hệ thống cấp phát một hộp thư chuyên biệt đặt trên máy chủ trung tâm.

Tuy nhiên, hệ thống thiết lập một nguyên tắc vàng rằng các tin nhắn được gửi đến hộp thư này hoàn toàn không đáng tin cậy ngay cả trong trạng thái hoạt động bình thường nhất của mạng lưới – chúng luôn phải đối mặt với nguy cơ bị hỏng hóc do nhiễu sóng, bị xóa bỏ do lỗi phần mềm, bị sắp xếp sai thứ tự thời gian, bị trì hoãn vô thời hạn hoặc bị nhân bản lỗi.

Để có thể quản lý sự hỗn loạn này, thuật toán Sesame đưa ra một tham số định lượng mang tên thời gian trễ tối đa (MAXLATENCY). Tham số này đóng vai trò như một bản án tử hình đối với các gói tin thất lạc: Nếu một tin nhắn đã được gửi đi nhưng không thể cập bến hộp thư của người nhận trong khoảng thời gian trễ tối đa đã được quy định, hệ thống sẽ tự động coi như tin nhắn đó đã bị tiêu hủy và mất vĩnh viễn trên không gian mạng, buộc các giao thức tầng trên phải tiến hành các biện pháp gửi lại hoặc báo lỗi.

Sự rạch ròi trong việc định nghĩa vòng đời sống còn của tin nhắn giúp thuật toán Sesame có thể chủ động giải phóng các tài nguyên bộ nhớ bị treo, đồng thời thiết lập một nhịp độ đồng bộ hóa rõ ràng giữa các thiết bị mà không cần phải chờ đợi những phản hồi vô vọng từ các gói tin đã bị nghiền nát bởi lỗi đường truyền.

Cuối cùng, hệ thống đưa ra các giả định vô cùng chặt chẽ về bản chất của các phiên mã hóa và những giới hạn không thể vượt qua trong quá trình giải mã dữ liệu. Mỗi một phiên liên lạc mã hóa được hệ thống kiến tạo đều được cấp phát một định danh phiên (SessionID) mang tính chất duy nhất tuyệt đối trên toàn mạng lưới.

Nguyên tắc mật mã học cốt lõi khẳng định rằng một bản tin đã được mã hóa chỉ có thể được mở khóa và đọc hiểu bằng chính xác phiên mã hóa khớp nối với nó; bất kỳ nỗ lực giải mã nào sử dụng sai phiên đều sẽ dẫn đến kết quả [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung).

Hơn thế nữa, một phiên liên lạc hoàn toàn có khả năng tự động thay đổi trạng thái nội bộ của nó ngay sau khi thực thi xong một lệnh mã hóa hoặc giải mã – điển hình nhất là việc hệ thống bánh răng kép sẽ tự động xóa bỏ vĩnh viễn các khóa mã hóa cũ ngay sau khi sử dụng nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) bảo vệ tính bảo mật chuyển tiếp trong quá khứ.

Chính vì đặc tính biến đổi trạng thái liên tục này, quá trình giải mã hoàn toàn có thể đối mặt với nguy cơ thất bại thảm hại nếu như bản mã đã bị kẻ tấn công can thiệp giả mạo hoặc thay đổi cấu trúc trên đường truyền.

Tổng hợp lại, tất cả những giả định về sự bất trắc của máy chủ, sự mong manh của hộp thư và sự biến động của phiên mã hóa đã vẽ nên một bức tranh vô cùng chân thực về một hệ thống mạng phân tán hoạt động trong những điều kiện thực tế khắc nghiệt nhất, nơi mà thuật toán Sesame phải vươn lên như một pháo đài để chống chọi lại với đầy đủ mọi điểm yếu và rủi ro tiềm tàng của thế giới công nghệ.

### Mô hình quản lý định danh người dùng, thiết bị và cấu trúc khóa

Trong hệ sinh thái của thuật toán Sesame, việc định hình và quản lý các thực thể tham gia giao tiếp được xây dựng trên một mô hình phân cấp động vô cùng linh hoạt, phản ánh chính xác xu hướng sử dụng công nghệ đa nền tảng của [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) hiện đại. Ở tầng kiến trúc cao nhất, mỗi một cá nhân tham gia vào mạng lưới đều được gán cho một định danh người dùng (User Identifier) duy nhất, có thể tồn tại dưới định dạng là một chuỗi tên đăng nhập tùy biến hoặc một số điện thoại viễn thông.

image: https://nhavan.org/anh/van/thuat-toan-sesame-01.jpg

Nằm dưới sự quản lý của định danh người dùng này là một tập hợp các thiết bị phần cứng, được hệ thống quy định là phải luôn duy trì ở trạng thái không rỗng tại bất kỳ một thời điểm nào.

Môi trường mạng lưới này tuyệt đối không phải là một không gian tĩnh lặng, mà nó là một dòng chảy liên tục: Người dùng và các thiết bị phần cứng có thể tự do được thêm mới vào hệ thống hoặc bị xóa bỏ vĩnh viễn bất cứ lúc nào tùy thuộc vào [nhu cầu](https://nhavan.vn/bai-viet/nhu-cau-doc-dao) sử dụng thực tế. Một khía cạnh mang hàm ý bảo mật cực kỳ sâu sắc mà thuật toán Sesame phải giải quyết là kịch bản tái sử dụng định danh: Khi một người dùng chủ động xóa bỏ tài khoản của mình khỏi hệ thống, định danh người dùng của họ hoàn toàn có khả năng được máy chủ phân bổ và gán lại cho một người dùng hoàn toàn mới sau một khoảng thời gian nhất định.

Sự tái sinh định danh này tạo ra một lỗ hổng nhận dạng nguy hiểm, buộc các thiết bị tham gia giao thức phải thiết lập các cơ chế kiểm tra chéo liên tục để đảm bảo rằng họ không vô tình gửi những thông điệp tối mật cho một người lạ đang sử dụng lại số điện thoại hoặc tên đăng nhập của người quen cũ. Để hỗ trợ cho việc phân biệt các thiết bị, mỗi một phần cứng vật lý đều được cấp phát một định danh thiết bị (Device Identifier) mang tính chất duy nhất và bị giới hạn nghiêm ngặt trong phạm vi kiểm soát của định danh người dùng sở hữu nó.

Một trong những bài toán hóc búa nhất mà thuật toán Sesame phải đương đầu là sự mỏng manh và dễ tổn thương của trạng thái lưu trữ trên các thiết bị phần cứng vật lý. Mỗi một thiết bị đều được trao quyền lưu trữ cục bộ các trạng thái mã hóa, các khóa bảo mật và [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) phiên liên lạc. Tuy nhiên, bản đặc tả kỹ thuật dũng cảm thừa nhận một thực tế rằng toàn bộ khối lượng trạng thái cục bộ này hoàn toàn có thể bị bốc hơi, bị xóa sạch toàn bộ hoặc một phần vào bất kỳ một thời điểm nào mà không hề có cảnh báo trước.

Sự cố mất mát dữ liệu này có thể xuất phát từ những hỏng hóc vật lý của chip nhớ, do sự vô ý xóa dữ liệu của người dùng, hoặc [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) nhất là do hành vi khôi phục lại hệ điều hành từ một bản sao lưu dữ liệu đã lỗi thời. Sự bốc hơi trạng thái này có sức tàn phá khủng khiếp đối với các giao thức mã hóa đồng bộ, bởi vì nó lập tức bẻ gãy mọi sợi dây liên kết toán học đã được thiết lập trước đó giữa hai thiết bị.

Thêm vào đó, một rào cản kỹ thuật khổng lồ khác là các thiết bị phần cứng chỉ được trang bị các đồng hồ đo [thời gian trôi](https://nhavan.vn/bai-viet/thoi-gian-troi-nhanh) qua độc lập nhưng lại hoàn toàn không được đồng bộ hóa hệ thống với nhau.

Sự sai lệch về múi giờ và nhịp xung nhịp đồng hồ này dẫn đến một hệ quả tất yếu là hệ thống mạng lưới hoàn toàn không thể dựa dẫm vào các mốc thời gian cục bộ để làm trọng tài phân định thứ tự ưu tiên hay tính trước sau của các sự kiện giao tiếp diễn ra giữa các thiết bị khác biệt, buộc thuật toán Sesame phải sáng tạo ra những cơ chế logic vòng lặp để tự động thiết lập lại trật tự cho dòng chảy thông tin.

image: https://nhavan.org/anh/van/mat-ma-hoc-15.jpg

Để kiến tạo nên nền móng xác thực cho toàn bộ kiến trúc mạng, thuật toán Sesame hỗ trợ và cho phép các nhà phát triển triển khai một trong hai mô hình quản lý khóa định danh mật mã học, mỗi mô hình đều mang những triết lý bảo mật và sự đánh đổi về tính tiện dụng hoàn toàn trái ngược nhau. Mô hình thứ nhất là hệ thống khóa định danh theo người dùng (per – user identity keys), trong đó toàn bộ tất cả các thiết bị phần cứng thuộc quyền sở hữu của cùng một người dùng sẽ dùng chung và [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) một cặp khóa định danh duy nhất, được lưu trữ tập trung tại bản ghi người dùng.

Mô hình này mang lại một [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) vô cùng đơn giản và thân thiện cho người dùng cuối cũng như những đối tác liên lạc của họ, bởi vì họ chỉ cần tiến hành xác minh dấu vân tay khóa bảo mật đúng một lần duy nhất cho toàn bộ tài khoản; tuy nhiên, nó lại đặt ra một thách thức kỹ thuật khổng lồ trong việc thiết lập một kênh truyền tải siêu bảo mật để có thể phân phối khóa tư nhân một cách an toàn tuyệt đối giữa các thiết bị nội bộ với nhau.

Ở thái cực ngược lại, mô hình thứ hai là hệ thống khóa định danh theo thiết bị (per – device identity keys), nơi mỗi một thiết bị vật lý sẽ được hệ thống cấp phát và tự quản lý một cặp khóa định danh hoàn toàn độc lập, được cất giữ an toàn bên trong bản ghi thiết bị riêng biệt.

Mô hình này cung cấp một năng lực cách ly bảo mật ở mức độ hoàn hảo, đảm bảo rằng nếu một chiếc điện thoại bị tin tặc đánh cắp và xâm phạm, thì máy tính bảng của cùng người dùng đó vẫn hoàn toàn an toàn và miễn nhiễm; nhưng bù lại, nó đòi hỏi các đối tác liên lạc phải tốn rất nhiều công sức để thực hiện xác minh chéo dấu vân tay khóa cho từng thiết bị riêng lẻ một cách thủ công, gây ra sự bất tiện không nhỏ trong quá trình sử dụng thực tế.

### Cơ chế thiết lập phiên khởi tạo cho thiết bị gửi và phản ứng của thiết bị nhận

Khả năng chủ động thiết lập một phiên giao tiếp mã hóa mới mẻ chính là viên gạch nền tảng đầu tiên để khởi động bất kỳ một luồng liên lạc bảo mật nào trên không gian mạng. Trong hệ sinh thái của thuật toán Sesame, mỗi một thiết bị phần cứng đều bắt buộc phải nắm giữ trong tay một cặp khóa nhận dạng cốt lõi bao gồm một [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) và một khóa tư nhân, đóng vai trò như một chứng minh thư kỹ thuật số dùng để thực thi các phép xác thực mật mã học trong quá trình phôi thai tạo lập phiên.

Cặp khóa nhận dạng sống còn này được hệ thống gắn kết chặt chẽ như hình với bóng vào định danh thiết bị và tuyệt đối không bao giờ được phép thay đổi trong suốt toàn bộ vòng đời logic của thiết bị đó trên hệ thống mạng – nếu một người dùng có ý định muốn thay đổi cặp khóa bảo mật này trên một thiết bị vật lý, thiết bị đó bắt buộc phải chịu án tử hình logic, tức là bị xóa bỏ hoàn toàn khỏi hệ thống máy chủ và phải tiến hành thủ tục đăng ký lại từ đầu với các giá trị định danh hoàn toàn mới.

Dựa trên nền tảng khóa định danh này, một thiết bị có toàn quyền chủ động khởi tạo một phiên khởi tạo mới vào bất kỳ thời điểm nào mà nó muốn.

Điểm khác biệt mang tính chất cách mạng của phiên khởi tạo so với các phiên thông thường (vốn chỉ được thiết lập sau khi hai bên đã có sự trao đổi thông điệp qua lại) là nó cho phép thiết bị gửi có thể ngay lập tức mã hóa và ném đi tin nhắn đầu tiên đến thiết bị nhận mà không hề cần đến bất kỳ một sự phối hợp hay cái gật đầu đồng ý nào từ phía đối tác trước đó – đây chính là đỉnh cao của tính chất [bất đồng bộ](https://nhavan.vn/bai-viet/giao-thuc-x3dh) vĩ đại mà giao thức thỏa thuận khóa Diffie – Hellman mở rộng ba bước cung cấp khi được dung hợp cùng với thuật toán Sesame.

Để có thể rèn ra phiên khởi tạo này, thiết bị gửi chỉ cần sở hữu một manh mối duy nhất là khóa công khai nhận dạng của thiết bị nhận, thông tin này sẽ được nhúng vào lệnh tạo phiên và đóng vai trò như một bản thiết kế để thiết bị nhận có thể kiến tạo ra một phiên khớp nối hoàn hảo về sau.

Tuy nhiên, con đường kiến tạo phiên khởi tạo không bao giờ trải đầy hoa hồng; nó hoàn toàn có thể vấp phải vô số sự cố thất bại bắt nguồn từ những lý do thực tế phũ phàng của môi trường mạng. Thiết bị gửi có thể bị tắc nghẽn trong quá trình truy xuất dữ liệu từ máy chủ, hoặc gặp lỗi khi phải xác thực mật mã các tham số quan trọng như gói khóa tiền sơ bộ trong giao thức thỏa thuận khóa.

Hệ thống máy chủ có thể lăn ra chết và không đưa ra bất kỳ phản hồi nào, hoặc cố tình trả về những khối dữ liệu rác không hợp lệ; hoặc tồi tệ hơn, quá trình xác thực mật mã có thể sụp đổ hoàn toàn nếu như chữ ký điện tử đính kèm trên gói khóa tiền bị hệ thống phát hiện là giả mạo.

Trong những khoảnh khắc tạo phiên thất bại này, một nguyên tắc thiết kế tối thượng của thuật toán Sesame là thiết bị gửi tuyệt đối không bao giờ được phép tự đẩy mình rơi vào những trạng thái lấp lửng hay không nhất quán – toàn bộ mọi thay đổi trạng thái cục bộ đã được hệ thống tạm thời ghi nhận trước đó đều phải bị hủy bỏ và bãi bỏ ngay lập tức.

Các [kiến trúc sư](https://nhavan.vn/bai-viet/nhung-ngoi-nha-nho) hệ thống luôn nhắc nhở một chân lý vô cùng quan trọng: Việc tạo phiên thất bại không nhất thiết phải là một dấu hiệu cảnh báo về một cuộc tấn công mạng hiểm độc; nó hoàn toàn có thể chỉ là một sự cố rớt mạng thông thường hay do dữ liệu tạm thời bị hỏng hóc.

Khối óc logic của thiết bị cần phải được lập trình để phân biệt rõ ràng các loại lỗi kỹ thuật này và có những phản ứng xử lý khôn khéo, phù hợp, thay vì luôn mắc chứng hoang tưởng và coi mọi sự cố tạo phiên đều là dấu vết của những kẻ tấn công trên không gian mạng.

Trái ngược hoàn toàn với sự chủ động của thiết bị gửi, phía bên kia của hệ thống tiếp nhận quá trình tạo phiên hoạt động dựa trên một triết lý phản ứng hoàn toàn thụ động: Thiết bị nhận tuyệt đối không bao giờ chủ động đi tạo phiên kết nối trước, mà nó chỉ ngoan ngoãn tiến hành tạo ra một phiên khớp nối khi và chỉ khi nó nhận được một thông điệp khởi tạo hoàn toàn hợp lệ từ không gian mạng gửi đến.

Toàn bộ tất cả các luồng tin nhắn được mã hóa bằng một phiên khởi tạo ban đầu đều được hệ thống gọi chung bằng một cái tên là tin nhắn khởi tạo, và chúng luôn luôn phải cõng theo những thông tin siêu dữ liệu đặc biệt nằm phơi bày trong phần tiêu đề không mã hóa, nhằm mục đích đánh tín hiệu cho thiết bị nhận có thể nhận diện ra chúng giữa muôn vàn các tin nhắn thông thường.

Cụ thể hơn, bộ khung của tất cả các tin nhắn khởi tạo đều phải chứa đựng trần trụi khóa công khai nhận dạng của thiết bị gửi nằm ở phần tiêu đề.

Khối thông tin này là điều kiện cần thiết mang tính sinh tử để thiết bị nhận có thể rèn ra một phiên khớp nối: Nó bắt buộc phải biết rõ mình đang tiếp nhận thông tin từ ai để có thể tiến hành xác thực chéo và thiết lập các trạng thái phiên mã hóa sao cho thật sự phù hợp. Khi bắt được một tin nhắn khởi tạo, thiết bị nhận sẽ ngay lập tức huy động mọi nguồn lực, sử dụng thông tin trong tiêu đề kết hợp với các tham số mật mã nội bộ của chính mình (ví dụ như khóa tiền tương ứng đã được tham chiếu thẳng trong tin nhắn thỏa thuận khóa) để [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) nhào nặn ra một phiên khớp nối.

Phiên khớp nối vừa mới ra lò này sẽ lập tức được hệ thống trưng dụng để tiến hành giải mã chính khối tin nhắn khởi tạo đó.

Tương tự như phía gửi, việc kiến tạo phiên khớp nối ở phía nhận cũng có nguy cơ thất bại thảm hại, chẳng hạn như khi quá trình xác thực mật mã của tin nhắn khởi tạo đổ vỡ – một thảm họa có thể xảy ra nếu tin nhắn đã bị kẻ thù nhúng tay giả mạo, bị bóp méo trên đường truyền tải sóng, hoặc bi đát hơn là do thiết bị nhận đã vô tình xóa mất khóa tư nhân của khóa tiền được tham chiếu do việc dọn dẹp bộ nhớ định kỳ hoặc do khôi phục từ bản sao lưu cũ.

Khi việc tạo phiên khớp thất bại, thiết bị nhận bắt buộc phải thực thi lệnh vứt bỏ tin nhắn độc hại đó vào thùng rác và hủy diệt toàn bộ mọi sự thay đổi trạng thái đã lỡ lưu.

Hành động dứt khoát này là vô cùng quan trọng để bảo vệ thiết bị không bị rơi vào trạng thái nguy hiểm khi chỉ nhận biết được một phần thông tin về phiên nhưng lại không đủ khả năng để hoàn thiện nó – một loại trạng thái không nhất quán sẽ gieo rắc vô số các lỗi giải mã kinh hoàng về sau. Ngược lại, khi quá trình giải mã tin nhắn lần đầu tiên diễn ra [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) rực rỡ, phiên khởi tạo sẽ chính thức lột xác trở thành một phiên thông thường và vĩnh viễn ngừng việc sản sinh ra các tin nhắn khởi tạo.

Sự chuyển đổi trạng thái này mang tính chất một chiều và tuyệt đối không thể đảo ngược: Một khi phiên liên lạc đã tự tin bước qua giai đoạn khởi tạo đầy chông gai, nó sẽ hoạt động trơn tru theo cơ chế của thuật toán bánh răng kép thông thường và rũ bỏ hoàn toàn việc mang vác các thông tin khởi tạo thỏa thuận khóa trong các khối tin nhắn tiếp theo.

## Kiến trúc dữ liệu phân cấp và quy trình cập nhật trạng thái thiết bị

[Linh hồn](https://nhavan.vn/bai-viet/nhat-ky-linh-hon) của thuật toán Sesame không chỉ nằm ở những phương trình mật mã học khô khan, mà nó được cấu thành từ một mô hình quản lý cấu trúc dữ liệu cực kỳ tinh xảo và phân cấp rõ ràng. Để có thể giải quyết bài toán hỗn loạn của vô số các thiết bị phần cứng đang liên tục ngắt kết nối, chuyển đổi mạng và khởi tạo lại trạng thái, thuật toán này yêu cầu mỗi một thiết bị tham gia mạng lưới phải tự mình xây dựng và duy trì một bản đồ trạng thái nội bộ phản ánh chính xác cấu trúc viễn thông của thế giới thực.

Hệ thống dữ liệu này không được phép tồn tại dưới dạng những bản ghi phẳng lộn xộn, mà nó phải được sắp xếp theo một hệ thống phân tầng chặt chẽ, nơi mà mỗi cấp độ dữ liệu đều mang những quy tắc vòng đời và cơ chế dọn dẹp bộ nhớ riêng biệt. Việc thiết lập một cấu trúc phân cấp hoàn hảo chính là bệ phóng vững chắc cho phép thiết bị có thể thực thi các quy trình cập nhật trạng thái một cách trơn tru, dập tắt mọi xung đột dữ liệu, và quan trọng nhất là kích hoạt thành công cơ chế tự động hội tụ phiên mã hóa.

Phần phân tích dưới đây sẽ đưa chúng ta đi sâu vào việc giải phẫu từng tầng lớp của cấu trúc dữ liệu này, khám phá các quy tắc vàng trong việc cập nhật trạng thái liên hoàn, mổ xẻ nguyên lý hoạt động của vòng lặp gửi tin nhắn [thích nghi](https://nhavan.vn/bai-viet/thich-nghi-bat-dinh), và cuối cùng là giải mã các chiến lược xử lý phân nhánh phức tạp khi thiết bị tiến hành tiếp nhận các thông điệp từ không gian mạng.

### Cấu trúc phân cấp ba tầng của dữ liệu trạng thái thiết bị

Mỗi một thiết bị phần cứng chạy thuật toán Sesame đều được trang bị một hệ thống lưu trữ để duy trì một cấu trúc dữ liệu phân cấp ba tầng vô cùng chặt chẽ, phản ánh một cách chân thực và chính xác nhất mô hình tổ chức phân nhánh giữa người dùng và thiết bị của toàn bộ mạng lưới hệ thống. Ngự trị ở tầng kiến trúc cao nhất là một tập hợp các bản ghi người dùng (UserRecord) khổng lồ, được hệ thống lập chỉ mục và phân loại một cách cẩn trọng dựa trên các định danh người dùng, với mỗi một bản ghi đóng vai trò như một hồ sơ đại diện cho từng đối tác liên lạc riêng biệt trên mạng.

Nằm sâu bên trong ruột của mỗi bản ghi người dùng này là một tập hợp các bản ghi thiết bị (DeviceRecord), được hệ thống tiếp tục lập chỉ mục một cách tỷ mỉ theo các định danh thiết bị, đóng vai trò như những thẻ căn cước đại diện cho từng thiết bị vật lý cụ thể thuộc quyền sở hữu của người dùng đó.

Và ở tầng cấu trúc thấp nhất nhưng lại mang tính chất cốt lõi nhất, mỗi một bản ghi thiết bị bắt buộc phải chứa đựng và duy trì ít nhất một phiên liên lạc – một phiên đang ở trạng thái hoạt động năng nổ, và có thể đi kèm tùy chọn với một danh sách được sắp xếp thứ tự cẩn thận gồm các phiên đã bị đẩy vào trạng thái không hoạt động.

image: https://nhavan.org/anh/van/mat-ma-hoc-16.jpg

Một trong những [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) toán học quan trọng nhất giúp thuật toán Sesame có thể kiểm soát và xử lý mượt mà vòng đời của các bản ghi dữ liệu chính là khái niệm trạng thái cũ (stale). Theo định nghĩa của hệ thống, một bản ghi người dùng hay một bản ghi thiết bị sẽ lập tức bị hệ thống đóng dấu là trạng thái lỗi thời khi mà người dùng hay thiết bị tương ứng của nó đã bị xóa sổ hoàn toàn khỏi mạng lưới trung tâm; tuy nhiên, bản ghi cục bộ này vẫn sẽ được thiết bị ngoan ngoãn giữ lại trong bộ nhớ nhằm mục đích duy trì khả năng giải mã cho các tin nhắn không may bị trễ nải đang bơ vơ trên đường truyền đến.

Mỗi một bản ghi lỗi thời này bắt buộc phải mang theo một dấu thời gian [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) ghi nhận chính xác thời điểm mà nó bị dán nhãn; và khi dấu thời gian này trôi qua vượt mốc thời gian trễ tối đa (MAXLATENCY) đồng thời thiết bị đã hoàn thành việc xử lý sạch sẽ toàn bộ hộp thư lưu trữ, bản ghi cũ đó mới thực sự được hệ thống cấp phép xóa bỏ một cách an toàn.

Chính sách tiêu hủy dữ liệu dựa trên thời gian kết hợp chặt chẽ với điều kiện tiên quyết là phải xử lý xong hộp thư này đóng vai trò như một điều kiện đủ tuyệt đối, đảm bảo một cách chắc chắn rằng hệ thống sẽ không bao giờ xóa nhầm các bản ghi mật mã khi mà vẫn còn những tin nhắn lang thang trên mạng đang khao khát cần đến nó để giải mã.

Bên cạnh việc theo dõi các đối tác liên lạc, mỗi một thiết bị phần cứng còn bắt buộc phải tự lưu trữ một bản ghi người dùng dành riêng cho chính định danh người dùng của mình (nhưng một điểm khác biệt [thú vị](https://nhavan.vn/bai-viet/chu-x-bi-an) là nó lại hoàn toàn không thiết lập bản ghi thiết bị cho định danh thiết bị của chính nó). Sự tồn tại của bản ghi tự thân này là một điều kiện kỹ thuật thiết yếu để thiết bị có khả năng tự động sao chép và gửi các bản sao của mỗi tin nhắn vừa gửi đi đến các thiết bị phần cứng khác của cùng một người dùng – một cơ chế xương sống nhằm đảm bảo sự đồng bộ hóa hoàn hảo về mặt lịch sử tin nhắn giữa nhiều thiết bị thuộc chung một tài khoản.

Nhìn từ góc độ kiến trúc, hoàn toàn không hề tồn tại bất kỳ một sự thiết kế khác biệt hay phân biệt [đối xử](https://nhavan.vn/bai-viet/y-thuc-ai) nào giữa thiết bị gửi và thiết bị nhận ở cấp độ lưu trữ dữ liệu cơ sở: Mỗi một thiết bị đơn giản chỉ là những cỗ máy cần mẫn duy trì một bản ghi chép đầy đủ và toàn diện về tất cả các mối quan hệ phiên mã hóa của chính mình đối với mọi thiết bị xa lạ khác mà nó đã từng vươn ăng – ten liên lạc.

### Quy tắc cập nhật trạng thái liên hoàn và cơ chế tự hội tụ phiên

Hệ thống thiết bị thực thi các phép toán cập nhật lên cấu trúc trạng thái nội bộ dựa trên một tập hợp các quy tắc toán học đã được xác định một cách cực kỳ nghiêm ngặt nhằm mục đích bảo vệ tính nhất quán tuyệt đối của cấu trúc phân cấp. Việc thấu hiểu các phép cập nhật liên hoàn này là một điều kiện mang tính chất sống còn để các kỹ sư có thể phân tích chính xác hành vi của thuật toán Sesame khi hệ thống phải đương đầu với các tình huống biến động phức tạp như thêm mới thiết bị, xóa bỏ phần cứng hay khôi phục dữ liệu từ các bản sao lưu.

Liên quan đến quy trình xóa bản ghi: Mặc dù thiết bị được cấp quyền tự do xóa bỏ các bản ghi người dùng, bản ghi thiết bị và các phiên liên lạc vào bất kỳ thời điểm nào, nhưng mọi phép xóa trong hệ thống đều mang tính chất thác đổ (cascading) dây chuyền. Nếu như phiên liên lạc cuối cùng nằm lay lắt bên trong một bản ghi thiết bị bị hệ thống xóa sổ, thì toàn bộ bản ghi thiết bị đó cũng sẽ tự động bị tiêu hủy theo; và nếu như bản ghi thiết bị cuối cùng bên trong một bản ghi người dùng bị gỡ bỏ, thì bản ghi người dùng đó cũng sẽ chịu chung số phận bị xóa sổ hoàn toàn khỏi bộ nhớ.

Cơ chế xóa thác đổ này cung cấp một sự đảm bảo chắc chắn rằng hệ thống sẽ không bao giờ phải chứa chấp các bản ghi rỗng tuếch, vô giá trị bên trong cấu trúc phân cấp – một bất biến hệ thống vô cùng quan trọng giúp đơn giản hóa đến mức tối đa các logic xử lý mã nguồn của ứng dụng.

Về các thao tác chèn phiên mã hóa: Khi một thiết bị thực hiện thao tác chèn một phiên liên lạc hoàn toàn mới vào bên trong một bản ghi thiết bị, phiên mới này sẽ luôn luôn và mặc định được thăng cấp để trở thành phiên hoạt động chính thức; trong khi đó, phiên hoạt động cũ kỹ trước đó (nếu có tồn tại) sẽ ngay lập tức bị giáng cấp và đẩy lên vị trí đầu tiên của danh sách các phiên không hoạt động.

Quy tắc thăng giáng này phản ánh một cách rõ nét triết lý thiết kế cốt lõi của toàn bộ hệ thống: Phiên liên lạc mới nhất luôn luôn phải được ưu tiên sử dụng hàng đầu.

Trong trường hợp danh sách các phiên không hoạt động ngày càng phình to và vượt quá ngưỡng giới hạn dung lượng đã được định nghĩa từ trước, các phiên già cỗi nhất nằm ở vị trí bét bảng của danh sách sẽ bị hệ thống vứt bỏ không thương tiếc – đây là một biện pháp kiểm soát tài nguyên bộ nhớ cực kỳ quan trọng nhằm dựng lên một phòng tuyến chống lại các hành vi của những máy chủ độc hại hay các lỗi triển khai phần mềm có mưu đồ làm phình to danh sách một cách không kiểm soát.

Về cơ chế kích hoạt lại các phiên không hoạt động: Khi một thiết bị bắt được một tin nhắn truyền đến thông qua một phiên vốn đang nằm im lìm trong danh sách không hoạt động, phiên ngủ đông đó sẽ ngay lập tức được hệ thống đánh thức và kích hoạt – nó sẽ vươn lên trở thành phiên hoạt động mới, đồng thời đạp phiên hoạt động hiện tại xuống vị trí đầu tiên của danh sách dự phòng.

Cơ chế đánh thức này chính là trái tim và linh hồn của quá trình tự hội tụ phiên mã hóa: Ví dụ, khi Đan Nguyên thực hiện gửi một tin nhắn phản hồi thông qua phiên mã hóa mà thiết bị của anh đang xem là hoạt động, thiết bị của Mỹ Anh khi nhận được tin nhắn sẽ lập tức kích hoạt chính phiên đó, qua đó đảm bảo một cách hoàn hảo rằng cả hai bên đang dần dần điều chỉnh để dùng chung một phiên liên lạc duy nhất.

Cuối cùng, thiết bị còn được trang bị khả năng thực thi các lệnh cập nhật có điều kiện dựa trên một bộ ba tham số bất di bất dịch (bao gồm định danh người dùng, định danh thiết bị, và khóa công khai) – một thao tác kiểm tra chéo vô cùng tinh vi xem khóa công khai truyền đến có hoàn toàn trùng khớp với bản ghi hiện đang được lưu trữ hay không trước khi tiến hành cập nhật, cho phép hệ thống phát hiện ra mọi dấu hiệu thay đổi bất thường của khóa định danh trên mạng.

### Thuật toán xử lý vòng lặp thích nghi trong quy trình gửi tin nhắn

Quá trình xuất bản và gửi tin nhắn bên trong thuật toán Sesame được khởi động bằng việc hệ thống tiếp nhận hai tham số đầu vào cơ bản: Một [đoạn văn](https://nhavan.vn/bai-viet/bat-dau-moi-thu) bản thuần túy chưa mã hóa và một tập hợp chứa các định danh người dùng của những người nhận mục tiêu. Điểm đặc biệt là tập hợp những người nhận này bắt buộc phải bao gồm cả định danh người dùng của chính bản thân thiết bị gửi, bởi vì tin nhắn văn bản cũng cần phải được hệ thống nhân bản và gửi ngược lại đến các thiết bị phần cứng khác của chính người dùng đó nhằm mục đích đồng bộ hóa lịch sử trò chuyện.

Đối với mỗi một định danh người dùng nằm trong danh sách người nhận, quy trình gửi tin nhắn sẽ thiết lập và thực thi một vòng lặp thích nghi (adaptive loop) vô cùng dẻo dai nhằm đảm bảo một cách chắc chắn rằng tin nhắn sẽ tìm được đường đến đúng hộp thư đích. Nếu hệ thống phát hiện ra sự tồn tại của một bản ghi người dùng không nằm trong trạng thái lỗi thời dành cho định danh người dùng đó, thiết bị sẽ lập tức tiến hành mã hóa văn bản thuần túy bằng cách sử dụng phiên hoạt động của từng bản ghi thiết bị không lỗi thời nằm bên trong bản ghi người dùng đó.

Tập hợp toàn bộ các tin nhắn đã được mã hóa này, kết hợp cùng với danh sách các định danh thiết bị tương ứng, sẽ được thiết bị đóng gói và gửi vút lên máy chủ trung tâm.

Đây chính là khoảnh khắc khởi đầu cho một vòng thương lượng đầy [căng thẳng](https://nhavan.vn/bai-viet/hanh-tinh-on-ao) với máy chủ: Nếu như danh sách định danh thiết bị mà phía thiết bị gửi nhìn nhận và báo cáo hoàn toàn trùng khớp với cơ sở dữ liệu bản ghi của máy chủ, chùm tin nhắn sẽ được máy chủ vui vẻ chấp nhận và phân phối đến các hộp thư.

Ngược lại, nếu có bất kỳ một sự sai lệch nào, máy chủ sẽ thẳng thừng từ chối yêu cầu và gửi trả về một bảng báo cáo thông tin chi tiết về các định danh thiết bị cũ (những thiết bị đã bị xóa) và các định danh thiết bị mới (những thiết bị vừa tham gia mạng nhưng chưa có trong bản ghi của thiết bị gửi).

Ngay khi tiếp nhận được bảng báo cáo thông tin quý giá này từ máy chủ, thiết bị gửi sẽ lao vào cập nhật lại cơ sở dữ liệu bản ghi nội bộ của chính mình: Nó sẽ đóng dấu trạng thái lỗi thời (stale) cho tất cả các bản ghi thuộc về định danh thiết bị cũ; và đối với những định danh thiết bị mới toanh, thiết bị sẽ tất bật chuẩn bị các tài nguyên mật mã để khởi tạo các phiên khởi tạo hoàn toàn mới.

Sau khi quá trình cập nhật trạng thái kết thúc êm đẹp, vòng lặp thích nghi sẽ lại được hệ thống khởi động lại từ đầu.

Quá trình này được giới học thuật gọi là một quá trình tự [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu) (autodiscovery) và tự hội tụ: Thông thường chỉ sau một vài vòng lặp ngắn ngủi, cơ sở dữ liệu bản ghi cục bộ của thiết bị gửi sẽ hoàn toàn khớp nối với cơ sở dữ liệu bản ghi của máy chủ, và chùm tin nhắn sẽ được chấp nhận lưu thông. Tuy nhiên, để ngăn chặn nguy cơ vòng lặp này rơi vào trạng thái vô hạn do sự phá hoại của các máy chủ độc hại hay do các lỗi rò rỉ bộ nhớ triển khai, thiết bị bắt buộc phải được lập trình để đặt ra một giới hạn tối đa cho số lần lặp và phải biết cách tự kích hoạt cảnh báo lỗi nếu như vượt quá ngưỡng an toàn này.

Nếu như có bất kỳ một sự cố lỗi kỹ thuật nào phát sinh trong bất kỳ một bước nào của quá trình mã hóa hay gửi dữ liệu, toàn bộ mọi sự thay đổi đối với bản ghi người dùng có liên quan đều bắt buộc phải bị hệ thống bãi bỏ và khôi phục lại trạng thái cũ nhằm tránh việc thiết bị rơi vào các trạng thái dữ liệu không nhất quán đầy hiểm nguy.

### Quy trình nhận tin nhắn và chiến lược xử lý phân nhánh

Quá trình tiếp nhận tin nhắn trong [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) của thuật toán Sesame được kích hoạt khi hệ thống nhận được các luồng đầu vào bao gồm một khối tin nhắn đã được mã hóa, đi kèm với định danh người dùng và định danh thiết bị của người gửi – toàn bộ khối thông tin siêu dữ liệu này đều được thiết bị truy xuất trực tiếp từ máy chủ trung gian.

Phương thức mà thiết bị sử dụng để truy vấn định kỳ (polling) hay cách thức nó tiếp nhận các thông báo đẩy (push notifications) hoàn toàn nằm ngoài phạm vi bao phủ của bản đặc tả Sesame và được giao phó hoàn toàn cho các quyết định kiến trúc của từng triển khai ứng dụng cụ thể. Khi luồng dữ liệu tiến vào khối giải mã, hệ thống sẽ thực hiện một thao tác phân nhánh (branching) từ rất sớm dựa trên các đặc điểm nhận dạng của tin nhắn.

Nếu hệ thống nhận diện đây là một tin nhắn khởi tạo và bản thân thiết bị nhận hiện đang không sở hữu bất kỳ một bản ghi thiết bị tương ứng nào chứa đựng phiên liên lạc có khả năng giải mã nó, thiết bị sẽ xắn tay áo tiến hành quy trình tạo phiên khớp nối: Nó sẽ dùng thuật toán bóc tách khóa công khai ra khỏi phần tiêu đề gói tin, thực thi lệnh cập nhật có điều kiện lên bản ghi dựa trên bộ ba tham số (định danh người dùng của người gửi, định danh thiết bị của người gửi, và khóa công khai), sau đó mới thực sự tạo ra một phiên khớp nối từ nội dung tin nhắn khởi tạo và chèn phiên liên lạc mới toanh này vào bên trong bản ghi thiết bị tương ứng.

Bước cập nhật có điều kiện này đóng vai trò như một cơ hội ngàn vàng để hệ thống có thể phát hiện ra mọi sự thay đổi bất thường của khóa định danh: Nếu như khóa công khai nằm trong tiêu đề gói tin hoàn toàn khác biệt với chiếc khóa đã được hệ thống ghi nhận từ trước, thiết bị hoàn toàn có quyền phát ra các tín hiệu cảnh báo cho người dùng và tạm thời đóng băng toàn bộ quy trình để chờ đợi sự xác nhận thủ công.

Sau khi đã nắm trong tay một phiên liên lạc hợp lệ – bất kể đó là một phiên vừa mới được hệ thống nhào nặn ra hay là một phiên đã tồn tại từ lâu trong kho lưu trữ – thiết bị sẽ dồn toàn lực cố gắng giải mã khối tin nhắn bằng chính phiên tương ứng đó. Nếu như quá trình giải mã diễn ra thành công tốt đẹp và phiên liên lạc đó hiện đang không nằm ở trạng thái hoạt động, hệ thống sẽ ngay lập tức ban hành lệnh kích hoạt nó – đây chính là bước nhảy cuối cùng hoàn thiện quá trình hội tụ phiên.

Trong kịch bản tồi tệ nhất, nếu như hệ thống rà soát và không tìm thấy bất kỳ một phiên liên lạc nào nằm bên trong bản ghi thiết bị có liên quan đủ khả năng để giải mã khối tin nhắn (bao gồm cả trường hợp nỗ lực tạo phiên khớp nối ban đầu bị thất bại thảm hại), khối tin nhắn đó sẽ bị hệ thống thẳng thừng loại bỏ vào thùng rác và tất cả mọi sự thay đổi trạng thái vừa được nhen nhóm đều sẽ bị hủy bỏ toàn bộ.

Nếu như có bất kỳ một lỗi kỹ thuật nào phát sinh trong suốt quá trình phân tích hay xử lý dữ liệu – bao gồm cả các lỗi mật mã học nghiêm trọng trong khâu tạo phiên hay khâu giải mã – thiết bị sẽ kích hoạt cơ chế tự vệ, hủy bỏ sạch sẽ tất cả các thay đổi và lập tức kết thúc quy trình.

Hành vi kiên quyết hủy bỏ toàn bộ mọi thứ khi gặp lỗi (all – or – nothing) này là một nguyên tắc bất biến mang tính thiết yếu nhất, đảm bảo một cách tuyệt đối rằng sẽ không bao giờ có bất kỳ một trạng thái cục bộ nào của thiết bị bị tổn hại hay biến đổi một phần, giữ cho pháo đài bảo mật luôn ở trong tình trạng nguyên vẹn và an toàn trước mọi sóng gió của môi trường mạng.

## Các tính năng tùy chọn và cơ chế nâng cao độ tin cậy của hệ thống

Bên cạnh bộ khung thuật toán cốt lõi xử lý các tác vụ phân phối và mã hóa thông điệp tiêu chuẩn, bản đặc tả của thuật toán Sesame còn cung cấp một loạt các tính năng bổ sung mà các nhà phát triển triển khai có thể tùy chọn tích hợp nhằm mục đích cải thiện độ tin cậy và gia tăng mức độ bảo mật trong các tình huống vận hành đặc biệt.

Khác biệt với các cơ chế nền tảng bắt buộc phải có, những tính năng mở rộng này không phải là điều kiện tiên quyết để hệ thống có thể hoạt động cơ bản, nhưng chúng lại được giới chuyên gia mã liệt khuyến nghị áp dụng cho hầu hết các kịch bản triển khai trong thực tế.

Sự cần thiết của các tính năng này bắt nguồn từ việc môi trường mạng viễn thông luôn tiềm ẩn những sự cố bất khả kháng như mất mát gói tin, lỗi đồng bộ hóa trạng thái do thiết bị sập nguồn, hoặc rủi ro an ninh khi lưu trữ dữ liệu nhạy cảm trong thời gian quá dài. Nếu chỉ dựa dẫm vào các giao thức cốt lõi, hệ thống sẽ thiếu đi sự linh hoạt để tự phục hồi sau các thảm họa dữ liệu cục bộ.

Phần phân tích dưới đây sẽ lần lượt mổ xẻ ba cơ chế tùy chọn mang [tính chiến lược](https://nhavan.vn/bai-viet/khoi-phuc-tu-duy) nhất: Hệ thống yêu cầu gửi lại kết hợp biên nhận giao hàng giúp khắc phục triệt để tình trạng tin nhắn không thể giải mã, quy trình hết hạn phiên tự động giúp thu hẹp cửa sổ rủi ro của các khóa bảo mật, và cuối cùng là các chiến lược quản lý vòng đời của bản ghi tin nhắn nhằm bảo vệ tuyệt đối nội dung văn bản gốc trước các cuộc xâm nhập vật lý.

### Cơ chế yêu cầu gửi lại và phát hành biên nhận giao hàng

Trong thực tế vận hành của các thiết bị thông minh, một tình huống vô cùng oái oăm nhưng lại thường xuyên xảy ra là khi trạng thái dữ liệu của thiết bị gửi hoặc thiết bị nhận đột ngột bị khôi phục về một phiên bản trong quá khứ – nguyên nhân có thể do người dùng tiến hành khôi phục hệ điều hành từ một bản sao lưu cũ, hoặc do lỗi phân vùng lưu trữ làm hỏng cơ sở dữ liệu hiện tại.

Sự cố này dẫn đến một hệ quả tất yếu là thiết bị nhận hoàn toàn có thể tiếp nhận được một khối tin nhắn hợp lệ về mặt cấu trúc và cú pháp mạng, nhưng lại hoàn toàn bất lực trong việc giải mã nội dung bên trong bởi vì phiên mã hóa tương ứng đã không còn tồn tại trong bộ nhớ hoặc đã bị tách rời khỏi chuỗi đồng bộ.

Đây là một tình huống thực tế cực kỳ quan trọng mà các cơ chế cốt lõi của thuật toán Sesame không thể tự mình giải quyết được một cách triệt để, và chính vì lẽ đó, cơ chế gửi lại tin nhắn đã ra đời như một vị cứu tinh để xử lý chính xác lỗ hổng đồng bộ hóa này. Để hiện thực hóa cơ chế này, thiết bị gửi được cấp quyền lưu trữ một tập hợp các bản ghi tin nhắn (MessageRecord), được hệ thống lập chỉ mục một cách cẩn trọng bằng một định danh tin nhắn (MessageID) duy nhất cho mỗi một bản mã đã được phát đi.

Khi một tin nhắn được người dùng gửi đến nhiều thiết bị nhận khác nhau, thiết bị gửi sẽ tự động nhân bản và tạo ra một bản ghi tin nhắn riêng biệt cho từng thiết bị nhận mục tiêu đó.

image: https://nhavan.org/anh/van/mat-ma-hoc-17.jpg

Mỗi một bản ghi tin nhắn được tạo ra sẽ đóng vai trò như một kho lưu trữ an toàn chứa đựng nội dung văn bản gốc chưa mã hóa, định danh người dùng của thiết bị nhận, và định danh phiên liên lạc của chính phiên đã được sử dụng để mã hóa khối văn bản đó. Khi một thiết bị nhận rơi vào tình trạng nhận được tin nhắn nhưng không thể giải mã, nó sẽ chủ động soạn thảo và gửi đi một yêu cầu gửi lại dưới định dạng không mã hóa hướng thẳng đến hộp thư của thiết bị gửi, mang theo định danh tin nhắn của chính khối dữ liệu cứng đầu không thể giải mã đó.

Ngay khi thiết bị gửi tiếp nhận được yêu cầu cứu viện này, nó sẽ lập tức kích hoạt một chuỗi các bước kiểm tra an ninh khắt khe: Nếu như định danh tin nhắn trong yêu cầu không hề khớp với bất kỳ một bản ghi tin nhắn nào đang được lưu trữ, yêu cầu đó sẽ bị hệ thống vứt bỏ không thương tiếc; tiếp đó, nếu định danh người dùng trong yêu cầu không trùng khớp với định danh người dùng đã được ghi nhận trong bản ghi tin nhắn, yêu cầu cũng sẽ bị hệ thống làm ngơ (đây là một chốt chặn kiểm tra sinh tử nhằm ngăn chặn kịch bản thiết bị của người dùng này lại đi yêu cầu gửi lại một tin nhắn vốn dĩ được dành riêng cho người dùng khác).

Chỉ khi tất cả các vòng kiểm duyệt đều báo cáo hợp lệ, thiết bị gửi mới tiến hành kiểm tra trạng thái phiên: Nếu như không có bất kỳ một phiên hoạt động hợp lệ nào cho cặp định danh người dùng và thiết bị đó, hoặc nếu phiên hoạt động hiện tại lại mang cùng một định danh phiên với phiên nằm trong bản ghi tin nhắn (chứng tỏ phiên này đã hoàn toàn lỗi thời và mất đồng bộ), thiết bị sẽ chủ động tạo ra một phiên liên lạc hoàn toàn mới.

Sau khi phiên liên lạc mới được kiến tạo thành công, nội dung tin nhắn gốc sẽ được hệ thống mã hóa lại từ đầu bằng chính phiên mới này và được phát lại lên không gian mạng. Bản ghi tin nhắn cũ kỹ sẽ bị hệ thống xóa sổ ngay lập tức, và một bản ghi tin nhắn mới toanh sẽ được khởi tạo để theo dõi cho khối bản mã vừa mới được gửi đi.

Bên cạnh cơ chế yêu cầu gửi lại, các thiết bị tham gia mạng lưới còn có khả năng tự động gửi đi các biên nhận giao hàng (delivery receipts) ngay sau khi chúng thực hiện giải mã thành công một khối tin nhắn, qua đó cho phép thiết bị gửi có thể an tâm xóa bỏ bản ghi tin nhắn lưu trữ ngay lập tức khi không còn cần thiết nữa, thay vì phải thấp thỏm chờ đợi cho đến khi bản ghi đó hết hạn theo thời gian.

Tuy nhiên, để ngăn chặn nguy cơ cơ chế gửi lại bị những kẻ tấn công lợi dụng để thực hiện các cuộc tấn công từ chối dịch vụ hay làm cạn kiệt tài nguyên xử lý, thiết bị bắt buộc phải được lập trình để đặt ra một giới hạn tối đa cho số lần cho phép gửi lại đối với mỗi một tin nhắn cụ thể.

Việc thiết lập trần giới hạn này đảm bảo rằng hệ thống sẽ không bị sa lầy vào những vòng lặp gửi lại vô tận khi đường truyền liên tục gặp sự cố hoặc khi thiết bị nhận đã thực sự mất kết nối vĩnh viễn với mạng lưới.

### Quy trình hết hạn phiên và thu hẹp cửa sổ rủi ro an ninh

Ngay cả trong những kịch bản vận hành lý tưởng nhất khi không hề có bất kỳ một sự cố lỗi phần mềm hay tấn công mạng nào xảy ra, việc thiết bị duy trì trạng thái tồn tại của một phiên liên lạc vô thời hạn vẫn luôn được giới chuyên gia đánh giá là một rủi ro bảo mật vô cùng nghiêm trọng. Nguyên nhân cốt lõi là do khóa phiên mã hóa sẽ liên tục tích lũy thêm giá trị tình báo theo thời gian hoạt động của nó: Nếu một kẻ tấn công có đủ kiên nhẫn để nghe lén và ghi lại một khối lượng đủ lớn các bản mã lưu thông qua một phiên duy nhất, chúng hoàn toàn có thể tập trung toàn bộ năng lực tính toán của các siêu máy tính vào việc giải mã khối dữ liệu khổng lồ của một phiên đó nhằm mục đích bẻ gãy thuật toán.

Hơn thế nữa, thời gian tồn tại kéo dài của một phiên liên lạc cũng trực tiếp làm gia tăng biên độ của cửa sổ thiệt hại trong trường hợp phiên đó không may bị xâm phạm – kẻ thù sẽ có quyền truy cập vào một lịch sử trò chuyện dài hơn rất nhiều. Nhằm mục đích giải quyết triệt để bài toán rủi ro tích lũy này, cơ chế hết hạn phiên tự động đã được tích hợp vào hệ thống, mang theo một mệnh lệnh cưỡng chế buộc các phiên mã hóa cũ kỹ phải liên tục được thay thế định kỳ bằng những phiên mới mẻ hơn.

Để vận hành cơ chế kiểm soát vòng đời này, mỗi một phiên liên lạc ngay tại khoảnh khắc được khởi tạo sẽ được hệ thống gán cho một dấu thời gian kỹ thuật số, được thiết lập dựa trên thông số thời gian hiện tại của thiết bị. Tuy nhiên, do bản chất hệ thống đồng hồ nội bộ giữa các thiết bị di động hoàn toàn không được đồng bộ hóa với nhau, hiện tượng sai lệch mốc thời gian là điều chắc chắn sẽ phát sinh trong môi trường mạng lưới thực tế.

Nhằm mục đích khắc phục sự cố sai số này, thuật toán Sesame cung cấp một phương pháp hiệu chỉnh vô cùng thông minh: Khi một khối tin nhắn khởi tạo được thiết bị truy xuất về từ hộp thư trên máy chủ, máy chủ trung gian có thể đính kèm thêm một thông báo cho thiết bị nhận biết về khoảng thời gian thực tế đã trôi qua tính từ lúc tin nhắn đó cập bến hộp thư cho đến thời điểm hiện tại; thiết bị nhận sẽ sử dụng thông tin quý giá này để tiến hành hiệu chỉnh lại dấu thời gian của phiên mã hóa bằng cách thực hiện phép toán trừ đi khoảng thời gian trễ đó.

Việc bù trừ sai số này giúp thiết bị nhận có thể thiết lập được một mốc thời gian tương đối chính xác, phản ánh đúng tuổi thọ thực sự của phiên mã hóa đó trên không gian mạng.

Vòng đời sinh tử của một phiên liên lạc được hệ thống điều chỉnh thông qua hai hằng số thời gian mang tính chất chiến lược. Hằng số thứ nhất, mang tên MAXSEND, xác định một khoảng thời gian giới hạn mà sau khi vượt qua cột mốc đó, phiên mã hóa sẽ không còn được hệ thống cấp phép để sử dụng cho việc mã hóa bất kỳ một tin nhắn gửi đi nào nữa; lúc này, phiên đang hoạt động sẽ tự động bị hệ thống giáng cấp và đẩy vào danh sách các phiên không hoạt động, và mọi nỗ lực của thiết bị nhằm kích hoạt lại nó đều sẽ trở nên vô hiệu hóa hoàn toàn.

Hằng số thứ hai, mang tên MAXRECV, đóng vai trò định nghĩa một khoảng thời gian dài hơn, xác định thời điểm mà sau đó phiên mã hóa có thể bị hệ thống tiêu hủy vĩnh viễn và xóa sạch khỏi bộ nhớ với điều kiện là thiết bị đã xử lý xong toàn bộ các tin nhắn còn tồn đọng trong hộp thư. [Mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) tương quan toán học giữa hai hằng số này được thiết lập bằng bất đẳng thức: MAXRECV bắt buộc phải lớn hơn tổng của MAXSEND cộng với hai lần khoảng thời gian trễ tối đa MAXLATENCY.

Bất đẳng thức toán học này là một điều kiện bất biến cốt lõi, cung cấp một sự đảm bảo chắc chắn rằng bất kỳ một tin nhắn nào được thiết bị gửi đi trong thời hạn cho phép của MAXSEND đều sẽ luôn có được một khoảng thời gian dư dả để có thể cập bến an toàn tại hộp thư đích và được giải mã thành công trước khi phiên mã hóa tương ứng bị hệ thống xóa sổ – đây là lá chắn vững chắc đảm bảo rằng hệ thống sẽ không bao giờ tàn nhẫn xóa bỏ một phiên liên lạc khi mà trên mạng lưới vẫn còn tồn tại những tin nhắn bơ vơ đang rất cần đến nó.

### Chiến lược quản lý vòng đời của bản ghi tin nhắn nhạy cảm

Mặc dù cơ chế thiết lập bản ghi tin nhắn (MessageRecord) tỏ ra vô cùng hữu dụng và là cứu cánh tuyệt vời để xử lý trơn tru các yêu cầu gửi lại dữ liệu, nhưng chính sự tồn tại của nó lại vô tình tạo ra một bề mặt tấn công hoàn toàn mới trên thiết bị vật lý nếu như không được hệ thống quản lý một cách đúng đắn theo vòng đời dữ liệu.

Việc thấu hiểu một cách tường tận khi nào cần phải xóa và tại sao lại bắt buộc phải tiêu hủy bản ghi tin nhắn chính là điều kiện tiên quyết mang tính chất sống còn để các kiến trúc sư có thể triển khai tính năng gửi lại một cách thực sự an toàn.

Điểm mấu chốt gây ra rủi ro nằm ở chỗ: Bản ghi tin nhắn là nơi chứa đựng toàn bộ nội dung văn bản gốc chưa hề qua mã hóa của tin nhắn – đây được xem là khối lượng thông tin nhạy cảm bậc nhất tồn tại bên trong toàn bộ hệ thống lưu trữ của thiết bị. Việc hệ thống chần chừ và lưu giữ bản ghi tin nhắn này trong một khoảng thời gian lâu hơn mức cần thiết đồng nghĩa với việc nó đang tự tay mở rộng cánh cửa của sổ thiệt hại trong trường hợp thiết bị phần cứng không may bị tin tặc xâm phạm: Kẻ tấn công sẽ không chỉ có cơ hội đọc được những tin nhắn hiện tại đang hiển thị trên màn hình, mà chúng còn có thể khai thác và trích xuất được toàn bộ nội dung của tất cả các tin nhắn chưa được xác nhận giao hàng hiện đang nằm im lìm bên trong các bản ghi tin nhắn ẩn.

Để đối phó với thảm họa rò rỉ dữ liệu tiềm tàng này, hệ thống thuật toán đã thiết lập một quy trình nghiêm ngặt với ba điều kiện độc lập có khả năng tự động kích hoạt lệnh tiêu hủy vĩnh viễn bản ghi tin nhắn. Điều kiện kích hoạt thứ nhất: Ngay tại khoảnh khắc thiết bị nhận được một biên nhận giao hàng phản hồi từ thiết bị nhận, xác nhận một cách chắc chắn rằng khối dữ liệu đã được giải mã thành công, bản ghi tin nhắn tương ứng sẽ lập tức bị xóa bỏ.

Điều kiện kích hoạt thứ hai liên quan trực tiếp đến hành vi của con người: Khi người dùng chủ động thực hiện thao tác xóa nội dung tin nhắn khỏi giao diện hiển thị của ứng dụng, khi đó tất cả các bản ghi tin nhắn đang chứa đựng bản sao văn bản của tin nhắn đó cũng bắt buộc phải bị hệ thống săn lùng và tiêu hủy ngay lập tức không chậm trễ một giây nào.

Điều kiện kích hoạt thứ ba đóng vai trò như một cơ chế an toàn cuối cùng: Bản ghi tin nhắn sẽ tự động hết hạn và tự hủy sau khi một khoảng thời gian lưu trữ tối đa nhất định đã trôi qua, cơ chế hẹn giờ này cung cấp một sự đảm bảo chắc chắn rằng sẽ không có bất kỳ một bản ghi tin nhắn nào được phép tồn tại vô thời hạn bên trong thiết bị, ngay cả trong trường hợp tồi tệ nhất là thiết bị gửi vĩnh viễn không bao giờ nhận được biên nhận giao hàng từ đối tác.

Nhằm mục đích ngăn chặn triệt để kịch bản cơ chế gửi lại bị [lạm dụng](https://nhavan.vn/bai-viet/nghia-vu-cha-me) bởi những kẻ xấu, thiết bị bắt buộc phải được lập trình để đặt ra một giới hạn cứng cho số lần cho phép gửi lại đối với mỗi một bản ghi tin nhắn cụ thể, và quan trọng hơn hết, con số giới hạn này phải được lưu trữ trực tiếp bên trong chính bản ghi tin nhắn đó để đảm bảo tính bền vững của dữ liệu ngay cả khi thiết bị trải qua quá trình khởi động lại hệ điều hành.

Ngay khi bộ đếm số lần gửi lại vượt qua ngưỡng giới hạn cho phép, thiết bị sẽ lập tức thi hành lệnh xóa bỏ bản ghi tin nhắn và kết thúc hoàn toàn quy trình nỗ lực gửi lại cho tin nhắn cứng đầu đó – đây được giới chuyên gia đánh giá là một hành vi xử lý an toàn và bảo thủ hơn rất nhiều so với việc thiết bị cứ mù quáng tiếp tục cố gắng gửi lại dữ liệu một cách vô hạn định.

Bên cạnh đó, số lượng tổng cộng các bản ghi tin nhắn được phép lưu trữ đồng thời trên thiết bị cũng cần phải được thiết lập một mức giới hạn trên rõ ràng, qua đó giúp thiết bị tránh được kịch bản bị sập nguồn bộ nhớ do phải tích lũy một khối lượng quá lớn các văn bản gốc chưa được xác nhận do lỗi mạng kết nối hoặc do thiết bị nhận đã hoàn toàn mất liên lạc trong một khoảng thời gian quá dài.

image: https://nhavan.org/anh/van/thuat-toan-sesame-02.jpg

## Các cân nhắc triển khai hệ thống trong môi trường mạng lưới phân tán

Quá trình chuyển hóa một thuật toán mật mã học từ những trang tài liệu đặc tả trừu tượng thành một hệ thống phần mềm hoạt động trơn tru trong thực tế luôn luôn đòi hỏi những quyết định mang tính chất chiến lược về mặt kiến trúc tổng thể. Để duy trì tính mạch lạc và đơn giản hóa cho quá trình mô tả lý thuyết, các tài liệu hướng dẫn thường mặc định thảo luận về một mô hình hệ thống giả định nơi chỉ có một máy chủ trung tâm duy nhất làm nhiệm vụ xử lý mọi bản ghi người dùng, quản trị thiết bị và định tuyến tin nhắn.

Tuy nhiên, khi bước ra môi trường vận hành thực tiễn với hàng triệu người dùng truy cập đồng thời, mô hình máy chủ đơn lẻ này sẽ ngay lập tức bộc lộ những điểm yếu chết người về năng lực chịu tải và trở thành một nút [thắt cổ chai](https://nhavan.vn/bai-viet/ty-suat-nu-gioi) khổng lồ. Trong các hệ thống mạng lưới quy mô lớn, mô hình này bắt buộc phải được các kỹ sư mở rộng và phân tách theo vô số những cách thức khác nhau tùy thuộc vào những yêu cầu khắt khe về khả năng mở rộng quy mô, độ tin cậy của dịch vụ và cấp độ bảo mật dữ liệu.

Phần phân tích dưới đây sẽ đưa chúng ta đi sâu vào khám phá các mô hình kiến trúc phân tán tiên tiến nhất, mổ xẻ quy trình tích hợp liền mạch giữa thuật toán Sesame và các giao thức cốt lõi như X3DH cùng hệ thống Double Ratchet, và cuối cùng là vạch ra những chiến lược tối ưu hóa để kiểm soát chặt chẽ các giới hạn vòng lặp tính toán và tài nguyên lưu trữ của thiết bị.

### Kiến trúc mạng phân tán và mô hình phân tách máy chủ trung gian

Trong các kịch bản triển khai hệ thống mạng lưới ở quy mô toàn cầu, toàn bộ các chức năng vận hành của máy chủ trung tâm thường xuyên được các kiến trúc sư hệ thống tiến hành phân tách và phân phối rải rác giữa nhiều thực thể máy chủ độc lập khác nhau nhằm đạt được một khả năng mở rộng vô hạn và thiết lập cơ chế cô lập lỗi (fault isolation) ở mức độ tối ưu nhất.

Hai mô hình kiến trúc phân tách phổ biến và được ứng dụng rộng rãi nhất trong ngành viễn thông hiện nay là phân tách theo nhóm người dùng và phân tách theo chức năng nhiệm vụ.

Khi hệ thống áp dụng chiến lược phân tách theo nhóm người dùng, điều này đồng nghĩa với việc các cụm máy chủ khác biệt nhau sẽ được phân công xử lý dữ liệu cho các nhóm người dùng khác biệt nhau, việc phân nhóm này thường được tính toán dựa trên một tiêu chí logic nào đó – phổ biến nhất là dựa vào hàm băm của định danh người dùng hoặc phân chia theo khu vực địa lý vật lý của thiết bị.

Khi vận hành trong mô hình này, nếu người dùng Mỹ Anh có nhu cầu gửi tin nhắn bảo mật cho người dùng Đan Nguyên, thiết bị đầu cuối của Mỹ Anh sẽ phải chủ động liên hệ trực tiếp với cụm máy chủ đang nắm quyền quản lý Đan Nguyên để thực hiện việc đẩy tin nhắn vào đúng hộp thư của anh ta; và ở chiều hướng ngược lại, khi Đan Nguyên muốn gửi phản hồi, thiết bị của anh ta lại phải tìm đường kết nối với cụm máy chủ đang quản lý Mỹ Anh.

image: https://nhavan.org/anh/van/mat-ma-hoc-18.jpg

Ở một hướng tiếp cận khác, chiến lược phân tách theo chức năng lại chia nhỏ hệ thống thành các khối chuyên biệt, nghĩa là các cụm máy chủ chịu trách nhiệm quản lý cơ sở dữ liệu bản ghi người dùng và bản ghi thiết bị sẽ được cô lập và tách biệt hoàn toàn về mặt vật lý cũng như logic khỏi các cụm máy chủ chuyên làm nhiệm vụ xử lý luồng hộp thư tin nhắn.

Sự chia cắt chức năng này mang lại một lợi thế khổng lồ khi nó cho phép các quản trị viên hệ thống có thể áp dụng các kỹ thuật tối ưu hóa phần cứng riêng biệt cho từng cụm: Cụm máy chủ quản lý bản ghi cần ưu tiên sử dụng các ổ cứng tốc độ cực cao để đáp ứng yêu cầu đọc/ghi chớp nhoáng và duy trì tính nhất quán dữ liệu ở mức độ khắt khe nhất; trong khi đó, cụm máy chủ quản lý hộp thư lại đòi hỏi một hệ thống có thông lượng truyền tải mạng khổng lồ và khả năng chịu lỗi cực tốt để đối phó với các đợt lưu lượng tin nhắn bùng nổ.

Điều tuyệt vời và đáng kinh ngạc nhất là cả hai mô hình phân tách phức tạp này đều hoàn toàn tương thích và hoạt động trơn tru với các tiêu chuẩn của đặc tả Sesame.

Nguyên nhân là do thuật toán Sesame được thiết kế với một tầm nhìn trừu tượng hóa cực cao: Nó hoàn toàn không áp đặt hay giả định bất kỳ một kiến trúc cấu trúc hạ tầng vật lý cụ thể nào của máy chủ – mà nó chỉ tập trung định nghĩa một giao diện lập trình logic chuẩn mực giữa thiết bị đầu cuối và hệ thống máy chủ (bao gồm các lệnh gửi tin nhắn vào hộp thư, truy xuất cấu trúc bản ghi người dùng/thiết bị, và tiếp nhận các báo cáo thông báo về định danh thiết bị cũ/mới).

Bất kỳ một phương án triển khai phần mềm nào trên máy chủ chỉ cần tuân thủ và thực hiện chính xác đúng giao diện logic đó thì đều sẽ tương thích hoàn toàn với thuật toán Sesame ở phía thiết bị người dùng, bất chấp việc hệ thống hạ tầng bên dưới có được thiết kế phức tạp và đan xen đến mức độ nào đi chăng nữa.

Đây chính là một quyết định thiết kế mang đầy tính chủ ý của các chuyên gia: Bằng cách trừu tượng hóa toàn bộ mạng lưới máy chủ thành một thực thể giao tiếp đơn lẻ, bản đặc tả kỹ thuật đã gìn giữ được tính độc lập tuyệt đối với hạ tầng phần cứng và mở toang cánh cửa cho phép vô số các mô hình triển khai kiến trúc máy chủ khác nhau có thể tự do thay thế và nâng cấp lẫn nhau mà không làm gián đoạn dịch vụ của người dùng.

### Quy trình tích hợp liền mạch với hệ thống X3DH và Double Ratchet

Bản chất cốt lõi của thuật toán Sesame là nó được sinh ra và thiết kế chuyên biệt để hoạt động phối hợp một cách hoàn hảo với các phiên liên lạc của hệ thống bánh răng kép (Double Ratchet) vốn được khởi tạo thông qua giao thức thỏa thuận khóa X3DH – đây cũng chính là cấu hình tham chiếu kinh điển nhất được [toàn bộ hệ sinh thái](https://nhavan.vn/bai-viet/sac-mau-dai-duong) Signal Protocol sử dụng, và là bối cảnh thực tiễn rõ ràng nhất mà bản đặc tả kỹ thuật Sesame nhắm đến để giải quyết.

Trong mô hình cấu hình chuẩn mực này, tất cả các thiết bị tham gia mạng lưới đều có nghĩa vụ phải công bố một gói khóa tiền sơ bộ lên hệ thống máy chủ trung tâm, cấu trúc của gói khóa này bao gồm khóa nhận dạng gốc, khóa tiền ký đi kèm với chữ ký điện tử hợp lệ, và một tập hợp khổng lồ các khóa tiền dùng một lần.

Khi một thiết bị có nhu cầu kiến tạo một phiên khởi tạo mới với một đối tác bất kỳ, nó sẽ bắt đầu bằng việc truy xuất gói khóa tiền của đối tác đó từ máy chủ về, sau đó hệ thống sẽ khởi chạy toàn bộ thuật toán X3DH để thực hiện tính toán và nhào nặn ra khóa phiên gốc (SK) cùng với khối tin nhắn khởi tạo chuẩn X3DH.

Khóa gốc SK này sẽ ngay lập tức được hệ thống trưng dụng để làm hạt giống ban đầu cung cấp năng lượng cho phiên bánh răng kép; trong khi đó, khối tin nhắn khởi tạo X3DH sẽ được hệ thống cẩn thận đính kèm vào tất cả các tin nhắn khởi tạo của thuật toán Sesame để gửi đi, nhằm mục đích đảm bảo rằng thiết bị nhận ở đầu dây bên kia luôn có đầy đủ mọi dữ liệu cần thiết để có thể kiến tạo ra một phiên bánh răng kép tương ứng một cách hoàn hảo.

Một điểm kỹ thuật vô cùng quan trọng và tinh tế trong quy trình này là: Khối lượng tin nhắn khởi tạo X3DH nặng nề này sẽ chỉ được hệ thống gửi kèm liên tục cho đến khi thiết bị gửi nhận được tin nhắn phản hồi Double Ratchet đầu tiên từ thiết bị đích. Ngay tại khoảnh khắc tin nhắn phản hồi đó cập bến – thông qua nền tảng phiên Sesame, và được giải mã thành công tốt đẹp bằng cơ chế của phiên Double Ratchet – thiết bị gửi sẽ ngầm hiểu một cách chắc chắn rằng phiên liên lạc đã được thiết lập thành công mỹ mãn ở cả hai phía của mạng lưới, và nó sẽ lập tức ban hành lệnh ngừng đính kèm các thông tin X3DH cồng kềnh đó vào các gói tin tiếp theo.

Từ thời điểm mang tính chất bước ngoặt đó trở đi, hai thiết bị sẽ chỉ giao tiếp thuần túy bằng các bản mã của thuật toán Double Ratchet siêu nhẹ mà hoàn toàn không cần phải mang vác thêm gánh nặng của các siêu dữ liệu tin nhắn khởi tạo nữa. Cơ chế gửi kèm có điều kiện này đã giải quyết một cách xuất sắc một vấn đề vô cùng nhức nhối trong mạng viễn thông: Hiện tượng tin nhắn đầu tiên bị thất lạc hoặc cập bến quá trễ do lỗi định tuyến mạng.

Thay vì ngây thơ coi rằng phiên liên lạc đã tự động thành công ngay sau khi tin nhắn đầu tiên vừa rời khỏi thiết bị, thuật toán Sesame thiết lập một cơ chế đảm bảo rằng thiết bị gửi sẽ kiên trì liên tục gửi các thông tin X3DH dự phòng cho đến khi nhận được xác nhận chính thức về sự tồn tại của phiên đã được thiết lập, qua đó loại bỏ hoàn toàn các lỗi sập phiên giao tiếp do rớt gói tin.

### Tối ưu hóa và kiểm soát giới hạn tài nguyên lưu trữ cục bộ

Hai loại tài nguyên hệ thống mang tính chất sinh tử cần phải được thuật toán kiểm soát một cách cực kỳ chặt chẽ trong môi trường Sesame chính là số lần lặp của các vòng lặp thích nghi và mức độ chiếm dụng dung lượng lưu trữ cục bộ trên thiết bị phần cứng. Sự thiếu vắng các cơ chế kiểm soát cứng rắn ở cả hai điểm nghẽn này hoàn toàn có thể bị các tin tặc nham hiểm khai thác để thực hiện các chiến dịch tấn công từ chối dịch vụ (DoS) tàn khốc hay làm cạn kiệt toàn bộ tài nguyên năng lượng và RAM của thiết bị di động.

Vòng lặp gửi tin nhắn thích nghi – quá trình mà thiết bị liên tục phải tự động điều chỉnh cơ sở dữ liệu bản ghi cục bộ sao cho khớp nối hoàn hảo với trạng thái của máy chủ rồi mới tiến hành gửi lại dữ liệu – luôn được xem là một vector tấn công đầy tiềm năng nếu như một máy chủ độc hại cố tình liên tục bắn ra các thông báo sai lệch về danh sách định danh thiết bị mới.

Mỗi một vòng lặp bị thao túng này sẽ yêu cầu thiết bị phần cứng phải khởi tạo hàng loạt các phiên mã hóa mới mẻ, tiêu tốn một lượng khổng lồ tài nguyên tính toán của vi xử lý và vắt kiệt băng thông mạng của thiết bị.

Biện pháp phòng thủ hữu hiệu nhất để ứng phó với thảm họa này là hệ thống phần mềm bắt buộc phải sử dụng một bộ đếm số lần lặp được lưu trữ chặt chẽ trong vùng nhớ an toàn trong suốt quá trình gửi; nếu như bộ đếm này chạm đến một ngưỡng giới hạn cứng đã được thiết lập cố định (chẳng hạn như mốc năm lần thử), thiết bị sẽ lập tức kích hoạt chuông báo lỗi và thẳng thừng hủy bỏ toàn bộ thao tác gửi gói tin.

Tương tự như vậy, vòng lặp yêu cầu gửi lại dựa trên bản ghi tin nhắn cũng vô cùng cần thiết phải trang bị một bộ đếm tương tự – nhưng ở trường hợp này, giá trị của bộ đếm phải được lưu trữ một cách bền vững trên ổ cứng nằm bên trong chính bản ghi tin nhắn đó để có thể đảm bảo khả năng chống chịu và ghi nhớ vượt qua cả những lần khởi động lại thiết bị.

Liên quan đến mặt trận kiểm soát không gian lưu trữ, bộ nhớ của thiết bị cần phải thiết lập các rào chắn giới hạn trên cực kỳ rõ ràng cho ba đại lượng vĩ mô: Số lượng bản ghi thiết bị tối đa được phép tồn tại trong một bản ghi người dùng (một biện pháp nhằm chặn đứng âm mưu của các máy chủ độc hại khi chúng muốn đánh sập thiết bị bằng cách báo cáo hàng nghìn thiết bị giả mạo); số lượng các phiên liên lạc không hoạt động tối đa được phép nằm trong một bản ghi thiết bị (đóng vai trò quan trọng trong việc kiểm soát mức độ chiếm dụng bộ nhớ RAM); và tổng số lượng các bản ghi tin nhắn lưu trữ cộng dồn (đóng vai trò như một van an toàn kiểm soát dung lượng không gian đĩa dùng để lưu trữ các văn bản gốc mang tính nhạy cảm cao).

Khi bất kỳ một đại lượng nào trong số các giới hạn này bị hệ thống báo động vi phạm, chiến lược loại bỏ dữ liệu (eviction strategy) tối ưu nhất nên được ưu tiên áp dụng là hệ thống sẽ cố gắng giữ lại nguyên vẹn các bản ghi mới nhất và thẳng tay tiêu hủy các bản ghi có tuổi đời cũ nhất – đây được giới chuyên gia đánh giá là một heuristic (thuật toán kinh nghiệm) vô cùng hợp lý, bởi vì theo lẽ thường tình, các dữ liệu bản ghi càng mới mẻ thì lại càng có xác suất cao là vẫn còn đang được hệ thống cần đến để giải mã.

Các ngưỡng giới hạn dung lượng cụ thể này tuyệt đối không nên được quy định cứng nhắc ở cấp độ của bản đặc tả Sesame, mà chúng cần phải được các kỹ sư phần mềm xác định và tinh chỉnh linh hoạt ở cấp độ của từng ứng dụng cụ thể, dựa trên việc đánh giá nguồn tài nguyên phần cứng điển hình của các thiết bị mục tiêu – sự tự do và linh hoạt trong thiết kế này chính là chìa khóa cho phép cùng một bản đặc tả mật mã học uyên bác có thể dễ dàng được nhúng và vận hành mượt mà trên cả những chiếc điện thoại phổ thông cấu hình thấp lẫn các hệ thống máy tính để bàn có sức mạnh siêu việt.

## Đánh giá các rủi ro bảo mật và chiến lược phòng thủ kiến trúc

Bản chất thuật toán Sesame là một cấu trúc bảo vệ được kế thừa và thụ hưởng phần lớn các tính chất an ninh toán học vững chắc từ hai trụ cột X3DH và Double Ratchet mà nó đang chịu trách nhiệm quản lý, nhưng đồng thời, tự thân thuật toán này cũng kiến tạo nên những khái niệm và các cân nhắc bảo mật đặc thù riêng biệt nhằm đối phó với những biến số rủi ro phát sinh ở tầng quản trị phiên và thiết bị.

Sự gia tăng độ phức tạp trong một môi trường đa nền tảng đòi hỏi các kiến trúc sư không chỉ tập trung vào việc ngăn chặn những kẻ nghe lén trên sóng radio, mà còn phải chống lại các hình thức giả mạo định danh, đánh cắp quyền kiểm soát vật lý của thiết bị và những máy chủ có mưu đồ thao túng dữ liệu truy cập.

Việc thấu hiểu tường tận những rủi ro bảo mật ẩn tàng này không chỉ giúp cho những người chịu trách nhiệm triển khai hệ thống có thể đưa ra những quyết định kiến trúc đúng đắn và an toàn nhất, mà còn trang bị cho người dùng cuối một kiến thức rõ ràng về những lằn ranh giới hạn bảo vệ thực sự mà hệ thống có thể cung cấp.

Phần phân tích dưới đây sẽ đưa chúng ta thâm nhập vào các mặt trận an ninh nhạy cảm nhất của hệ thống: Từ việc mổ xẻ những lỗ hổng tiềm tàng trong cơ chế xác thực danh tính ngoài băng, phân tích các thảm họa dây chuyền khi một thiết bị vật lý bị kẻ thù chiếm quyền kiểm soát toàn diện, cho đến việc thiết lập các lá chắn thép nhằm bảo vệ an toàn cho các luồng giao tiếp nhạy cảm giữa thiết bị người dùng và hệ thống máy chủ trung tâm.

### Giới hạn của cơ chế xác thực danh tính chéo ngoài băng

Một sự thật thường gây ngạc nhiên đối với nhiều nhà nghiên cứu khi tìm hiểu về thuật toán Sesame là: Bản thân thuật toán này hoàn toàn dựa dẫm vào người dùng cuối để thực hiện công tác xác thực các khóa công khai nhận dạng của đối tác liên lạc thông qua một kênh xác minh ngoài băng (out – of – band channel).

Giao thức mã hóa này hoàn toàn từ chối và không tự mình đảm nhận việc thực thi bước kiểm tra xác thực danh tính này – đây không phải là một sự thiếu sót do cẩu thả, mà nó là một quyết định thiết kế kiến trúc mang đầy tính chủ ý, phản ánh một thực tế không thể chối cãi rằng trên thế giới này hoàn toàn không tồn tại bất kỳ một phương pháp xác thực kỹ thuật số nào có thể phù hợp và bao quát được cho tất cả các ngữ cảnh giao tiếp [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai).

Hai người dùng khi muốn thiết lập sự tin cậy hoàn toàn có quyền tự do lựa chọn phương thức xác minh: Họ có thể kiên nhẫn so sánh từng ký tự của dấu vân tay khóa công khai của tất cả các thiết bị theo phương pháp thủ công, họ có thể sử dụng camera để quét các mã QR mã hóa khi có cơ hội gặp mặt trực tiếp ngoài đời thực, hay thậm chí là đọc xác nhận chéo các chuỗi mã an toàn thông qua một kênh liên lạc âm thanh truyền thống đã được thiết lập sự tin cậy từ trước.

Chi tiết kỹ thuật về các phương thức xác thực đa phương tiện này được hệ thống xếp vào một phạm trù hoàn toàn khác và nằm ngoài giới hạn bao phủ của các phương trình mã hóa.

Tuy nhiên, hệ quả tất yếu của thiết kế mở này là: Nếu quá trình xác thực ngoài băng này bị người dùng phớt lờ và không được thực hiện, họ sẽ vĩnh viễn không bao giờ nhận được bất kỳ một sự đảm bảo mật mã học nào về danh tính thực sự của cá nhân hay tổ chức mà họ đang giao tiếp. Mặc dù tính năng bảo mật che giấu nội dung của các tin nhắn vẫn sẽ hoạt động một cách hoàn hảo và trơn tru, nhưng người dùng sẽ rơi vào trạng thái mù lòa, hoàn toàn không thể biết chắc chắn mình đang cung cấp các bí mật cho ai.

Đây là một điểm yếu mang tính chất [xã hội học](https://nhavan.vn/bai-viet/choi-dua-ton-giao), hoàn toàn không phải là sự đổ vỡ của các phương trình mật mã, mà là hệ quả của việc triển khai một quy trình an ninh mạng không đầy đủ.

Một thách thức đặc biệt hóc búa khác mà thuật toán Sesame phải đối mặt là khi thiết bị phần cứng vô tình gặp phải hiện tượng thay đổi đột ngột của khóa công khai nhận dạng đến từ người dùng ở xa ngay trong lúc đang tiến hành gửi, nhận hoặc yêu cầu gửi lại tin nhắn. Sự thay đổi khóa này hoàn toàn có thể xuất phát từ những nguyên nhân dân sự vô cùng hợp lệ: Một người dùng mới tình cờ đăng ký và đang sử dụng lại định danh người dùng cũ của người khác; người dùng đối tác vừa mới thực hiện cài đặt lại toàn bộ ứng dụng phần mềm; hay người dùng vừa sắm thêm một thiết bị mới toanh đi kèm với một cặp khóa riêng biệt (đối với trường hợp hệ thống đang áp dụng mô hình quản lý khóa theo thiết bị).

Mặc dù vậy, sự thay đổi khóa đột ngột này cũng hoàn toàn có thể là một dấu hiệu cảnh báo đỏ rực về một cuộc tấn công mạng hiểm độc: Một máy chủ trung gian mang dã tâm đang cố tình ngụy tạo ra một thiết bị mới để chèn vào luồng liên lạc, hay một tên tin tặc đã đánh cắp thành công quyền kiểm soát định danh người dùng của nạn nhân.

Lỗ hổng chết người ở đây là các phương trình toán học của thuật toán Sesame hoàn toàn không có khả năng nhận thức để phân biệt được sự khác biệt giữa các kịch bản hợp lệ và các vụ tấn công này về mặt mật mã học.

Đứng trước các ngã rẽ sinh tử này, khi hệ thống phát hiện ra sự thay đổi khóa định danh, thiết bị bắt buộc phải tự động kích hoạt chế độ tạm dừng mọi hoạt động giao tiếp và lập tức gửi thông báo khẩn cấp yêu cầu người dùng phải tự mình xác nhận lại tính hợp pháp của khóa, chứ tuyệt đối không được phép cứ thế nhắm mắt tiếp tục tự động xử lý gửi tin.

Chỉ khi người dùng thực hiện thao tác xác nhận rằng sự thay đổi này là hoàn toàn hợp lệ thì thiết bị mới được hệ thống cấp phép mở khóa để tiếp tục vận hành; nếu người dùng từ chối, thiết bị phải lập tức đưa ra giả định tồi tệ nhất rằng đây là một cuộc tấn công mạng đang hiện hữu và tiến hành phong tỏa toàn bộ luồng tin nhắn gửi đến đối tác đáng ngờ đó cho đến khi danh tính thực sự được xác minh làm rõ.

### Hậu quả và phương thức ứng phó khi thiết bị bị xâm nhập vật lý

Khi một thiết bị di động rơi vào tình trạng bị xâm nhập vật lý – nghĩa là một kẻ tấn công bằng cách nào đó đã vượt qua màn hình khóa và nắm được toàn quyền truy cập sâu vào bên trong không gian lưu trữ của khóa riêng định danh cũng như các dữ liệu trạng thái phiên – thành trì bảo mật sẽ ngay lập tức bị phá vỡ trên rất nhiều cấp độ đồng thời.

Việc thấu hiểu một cách rõ ràng và không [ảo tưởng](https://nhavan.vn/bai-viet/ao-tuong-hap-hoi) về từng loại thiệt hại có thể xảy ra trong kịch bản đen tối này sẽ giúp người dùng và các quản trị viên hệ thống có thể xây dựng được những phương án phản ứng đúng mức và giảm thiểu tổn thất.

Nếu như kẻ tấn công nắm được trong tay khóa riêng định danh của thiết bị, chúng có thể hiên ngang giả mạo thiết bị đó trong mọi cuộc giao tiếp với các thiết bị khác trên mạng lưới: Chúng có thể thoải mái gửi các thông điệp giả mạo dưới lớp vỏ bọc tên người dùng hợp pháp, chủ động tạo ra các phiên liên lạc X3DH mới mẻ, và thậm chí là duy trì một vỏ bọc mạo danh lâu dài để [lừa đảo](https://nhavan.vn/bai-viet/phu-nu-nguy-hiem) các đối tác.

Nguy hiểm hơn, nếu như kẻ tấn công có khả năng duy trì quyền truy cập liên tục vào hệ thống thiết bị bị lỗi, chúng hoàn toàn có khả năng cài cắm các đoạn mã cửa hậu (backdoor), làm suy yếu các thuật toán sinh số ngẫu nhiên của hệ điều hành để biến các khóa bảo mật được sinh ra trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) trở nên vô dụng và dễ dàng dự đoán, hay trắng trợn hơn là đọc trực tiếp các văn bản thuần túy của tin nhắn đang được lưu trên bộ nhớ truy cập ngẫu nhiên.

Kẻ tấn công cũng hoàn toàn có thể trích xuất và đánh cắp các văn bản thuần túy từ kho chứa của các bản ghi tin nhắn (MessageRecord) đang nằm trên đĩa cứng hay từ cơ sở dữ liệu lưu trữ tin nhắn cục bộ của ứng dụng.

image: https://nhavan.org/anh/van/mat-ma-hoc-19.jpg

Tuy phải đối mặt với thảm họa xâm phạm sâu, kiến trúc của thuật toán Sesame vẫn cung cấp một lớp lót an toàn nhờ vào việc kế thừa khả năng chống lại các nỗ lực giải mã thụ động từ hệ thống Double Ratchet và giao thức X3DH: Theo đó, tất cả các khối tin nhắn đã được gửi và nhận từ trước khi sự kiện xâm phạm xảy ra vẫn sẽ được lớp lá chắn của thuộc tính bảo mật chuyển tiếp bảo vệ nguyên vẹn (bởi vì các khóa mã hóa cũ dùng để giải mã chúng đã bị hệ thống tiêu hủy từ lâu), và tuyệt vời hơn, các tin nhắn được gửi đi sau sự kiện xâm phạm cũng sẽ dần dần được lớp giáp bảo mật này che chở trở lại nhờ vào cơ chế tự phục hồi đáng kinh ngạc sau xâm nhập của hệ thống bánh răng kép.

Dù vậy, người dùng cần phải tỉnh táo nhận thức rõ giới hạn của sự bảo vệ này: Nó chỉ có tác dụng chống lại những kẻ nghe lén thụ động đứng từ xa trên mạng lưới, chứ hoàn toàn vô dụng trước một kẻ tấn công đang trực tiếp cầm thiết bị trên tay và duy trì quyền truy cập vật lý liên tục.

Khi một thiết bị đã chính thức bị xâm nhập và phá vỡ phần cứng, biện pháp khắc phục duy nhất có tính thực tiễn và mang lại hiệu quả tuyệt đối là người dùng phải thẳng tay thay thế hoàn toàn thiết bị vật lý đó, ban hành lệnh thu hồi và tiêu hủy toàn bộ các khóa bảo mật đã bị hệ thống đánh giá là bị xâm phạm, đồng thời phải phát ra cảnh báo khẩn cấp thông báo cho tất cả các đối tác liên lạc biết về sự cố để họ có thể tiến hành xác minh lại từ đầu các khóa định danh mới toanh.

### Thiết lập kênh giao tiếp an toàn với hệ thống máy chủ trung gian

Trong toàn bộ vòng đời truyền tải dữ liệu, quá trình giao tiếp giữa thiết bị người dùng và máy chủ trung tâm – bao gồm các hoạt động bơm tin nhắn vào hộp thư, truy xuất các bản ghi thiết bị từ xa, và tiếp nhận các gói thông báo đẩy – luôn luôn phải được hệ thống mã hóa và xác thực một cách nghiêm ngặt thông qua các [giao thức bảo mật](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) tầng vận chuyển (chẳng hạn như chuẩn mã hóa TLS kết hợp với kỹ thuật ghim chứng chỉ số certificate pinning).

Việc thiếu vắng các lớp bảo vệ vận chuyển này sẽ ngay lập tức mở toang các cửa ngõ, tạo ra vô số các vector tấn công vô cùng nghiêm trọng đe dọa sự sống còn của toàn mạng lưới.

Một kẻ nghe trộm tinh ranh bám rễ trên kênh kết nối giữa thiết bị và máy chủ hoàn toàn có khả năng thu thập và phân tích một khối lượng khổng lồ các siêu dữ liệu nhạy cảm: Chúng có thể lập bản đồ ai đang liên lạc với ai, tính toán tần suất trao đổi thông tin, ghi nhận thời điểm hoạt động trực tuyến, và phân tích kích thước của từng khối tin nhắn – ngay cả trong trường hợp chúng hoàn toàn bất lực trong việc giải mã được nội dung văn bản bên trong.

Cần phải nhấn mạnh rằng, trong rất nhiều bối cảnh tình báo và điều tra, những siêu dữ liệu giao tiếp mạng này chứa đựng những thông tin nhạy cảm và có khả năng sát thương không hề kém cạnh so với chính nội dung của văn bản.

Một tên tin tặc nguy hiểm hơn khi thực thi cuộc tấn công người đứng giữa (man – in – the – middle) trên chính kênh truyền tải thiết bị – máy chủ này hoàn toàn có thể tự ý giả mạo các luồng phản hồi trả về của máy chủ nhằm mục đích chèn các định danh thiết bị giả mạo vào danh sách thiết bị hợp pháp của nạn nhân, hay kinh khủng hơn là tráo đổi toàn bộ gói khóa tiền sơ bộ.

Để đập tan các âm mưu phá hoại này, hệ thống phải triển khai một loạt các biện pháp đối phó mạnh tay bao gồm: Áp dụng chuẩn mã hóa TLS đi kèm kỹ thuật ghim chứng chỉ số để ngăn chặn triệt để mọi hành vi giả mạo chứng chỉ máy chủ từ các tổ chức cấp phát chứng chỉ bị xâm phạm; ép buộc hệ thống thực hiện xác thực thiết bị với máy chủ bằng cách yêu cầu thiết bị phải ký một số ngẫu nhiên (nonce) bằng khóa riêng định danh gốc trong suốt quá trình đăng ký tài khoản – hàng rào phòng thủ này ngăn chặn hoàn toàn việc kẻ tấn công tự ý giả mạo thiết bị của nạn nhân hòng đánh cắp các khối tin nhắn đang chờ trong hộp thư; và cuối cùng là việc cấp phát các định danh thiết bị hoàn toàn ngẫu nhiên thay vì sử dụng các định danh có tính chất tuần tự dễ dự đoán để làm khó các nỗ lực tấn công liệt kê vét cạn (enumeration attacks).

Một điểm an ủi cuối cùng mang tính chất toán học là: Ngay cả khi một kẻ tấn công bằng cách nào đó đã vượt qua mọi rào cản, giả mạo thành công thiết bị của nạn nhân và cuỗm đi được các bản mã đang nằm im lìm trong hộp thư đó, chúng vẫn sẽ phải đối mặt với một bức tường đá không thể vượt qua là hoàn toàn không thể nào giải mã được nội dung vì chúng không hề sở hữu khóa phiên mã hóa tương ứng – đây được xem là lớp giáp phòng vệ cuối cùng và vững chắc nhất của toàn hệ thống.

## Nguyên tắc xử lý lỗi và đảm bảo tính nhất quán của hệ thống

Việc thiết lập các cơ chế xử lý lỗi một cách chuẩn mực và cứng rắn bên trong kiến trúc của thuật toán Sesame không chỉ dừng lại ở phạm trù là những thực hành lập trình tốt để nâng cao trải nghiệm phần mềm, mà nó đã được nâng tầm lên thành một yêu cầu bảo mật mang tính bắt buộc tuyệt đối. Một sự cố lỗi nếu như không được hệ thống xử lý một cách triệt để – đặc biệt là các dạng lỗi khiến cho trạng thái dữ liệu của thiết bị bị mắc kẹt ở một trạng thái thay đổi chỉ một phần – hoàn toàn có nguy cơ làm bốc hơi vô số các tin nhắn quan trọng, gây ra tình trạng đứt gãy không thể phục hồi trong giao tiếp, hoặc thậm chí là sinh ra những lỗ hổng bảo mật vô cùng tinh vi khó phát hiện.

Quá trình xử lý các tín hiệu lỗi trong một môi trường phân tán đòi hỏi các hệ thống thiết bị phải luôn duy trì một sự nhất quán tuyệt đối về mặt trạng thái dữ liệu, bất chấp việc các gói tin liên tục bị đứt gãy hoặc máy chủ trung gian không phản hồi. Phần trình bày cuối cùng này sẽ đi sâu vào việc xác định các nguyên tắc thiết kế bất di bất dịch trong quá trình dọn dẹp lỗi của thuật toán, phân tích các rủi ro dẫn đến sự đứt gãy thông tin trong quá trình gửi và truyền tải, đồng thời vạch ra những chiến lược khôi phục sự đồng bộ thông tin tại tầng giao thức ứng dụng để mang lại một kiến trúc phần mềm hoàn hảo nhất.

### Triết lý xử lý lỗi tất cả hoặc không có gì

Nguyên lý triết học mang tính chất cốt lõi và định hình toàn bộ [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) xử lý lỗi bên trong thuật toán Sesame được gọi tên là nguyên tắc _tất cả hoặc không có gì_ (all – or – nothing): Theo quy tắc thép này, bất kỳ một sự cố lỗi hệ thống nào phát sinh trong quá trình thiết bị gửi đi, nhận vào hay yêu cầu gửi lại một tin nhắn đều phải bắt buộc hệ thống chấm dứt và tiêu hủy toàn bộ quá trình đó ngay lập tức, đồng thời thi hành lệnh hủy bỏ sạch sẽ mọi sự thay đổi trạng thái nội bộ mà thiết bị đã trót thực hiện trong quá trình đó, đưa thiết bị quay ngược thời gian trở về lại đúng trạng thái nhất quán nguyên vẹn như trước khi thao tác bắt đầu được kích hoạt.

Các trạng thái dữ liệu bị lơ lửng không nhất quán – lấy ví dụ như hệ thống đã hoàn tất việc gửi tin nhắn đến một số hộp thư mục tiêu nhưng lại chưa gửi được đến tất cả các hộp thư còn lại, hay hệ thống đã cập nhật xong xuôi bản ghi lưu trữ cục bộ trên RAM nhưng lại chưa kịp lưu các thay đổi đó xuống ổ cứng vật lý – chính là nguồn cơn và là gốc rễ của hầu hết các lỗi hệ thống mang tính chất bí ẩn và khó [chẩn đoán](https://nhavan.vn/bai-viet/roi-loan-dong-tac-dinh-hinh) nhất bên trong các hệ thống nhắn tin phân tán khổng lồ.

Để có thể biến nguyên lý _tất cả hoặc không có gì_ này thành hiện thực, các ngôn ngữ lập trình đòi hỏi hệ thống phải trang bị một cơ chế ngữ nghĩa giao dịch (transactional semantics) bao trùm lên toàn bộ quá trình cập nhật trạng thái dữ liệu: Theo đó, tất cả các sự thay đổi mang tính chất cục bộ sẽ được hệ thống tạm thời tích lũy và gom lại bên trong một vùng nhớ RAM an toàn, và chúng sẽ chỉ thực sự được hệ thống cam kết (committed) ghi đè xuống các thiết bị lưu trữ bền vững khi và chỉ khi toàn bộ chuỗi thao tác viễn thông đã báo cáo thành công mỹ mãn.

Nếu như có bất kỳ một lỗi kỹ thuật nào bất ngờ xảy ra trước khi khoảnh khắc cam kết diễn ra, tuyệt đối sẽ không có bất kỳ một sự thay đổi dữ liệu nào được phép rò rỉ hay ghi chép xuống ổ đĩa. Việc kết hợp chặt chẽ cơ chế giao dịch này cùng với các thuật toán ghi nguyên tử (atomic write) ở tầng hệ điều hành – một kỹ thuật ghi dữ liệu vào một tệp tin tạm thời rồi sau đó mới tiến hành thay thế đè lên tệp tin cũ – sẽ cung cấp một sự bảo đảm chắc chắn rằng sẽ không bao giờ xuất hiện bất kỳ một trạng thái cơ sở dữ liệu không nhất quán nào nằm lại trên đĩa cứng, ngay cả trong kịch bản thảm họa khi thiết bị điện tử bị tắt nguồn hay sập hệ điều hành đột ngột ngay giữa chừng của một chu kỳ xử lý.

Việc phân loại một cách chi tiết các loại lỗi hệ thống sẽ giúp các thuật toán định vị và đưa ra các phản ứng tự vệ phù hợp nhất. Các loại lỗi mang tính chất tạm thời – chẳng hạn như rớt mạng đột ngột, máy chủ bị quá tải lưu lượng, hay hết thời gian chờ kết nối (timeout) – thường có thể được hệ thống linh hoạt xử lý bằng cách chờ đợi một khoảng thời gian ngắn rồi tự động thử lại.

Tuy nhiên, đối với các loại lỗi liên quan đến mật mã học – ví dụ như việc quá trình xác thực AEAD thất bại thảm hại, hay chữ ký điện tử bị phát hiện là không hợp lệ – thì đây là những dấu hiệu cảnh báo rõ ràng rằng dữ liệu đã bị kẻ thù nhúng tay giả mạo hay các phiên mã hóa đang gặp tình trạng không khớp nối, đối với những lỗi này hệ thống tuyệt đối không được phép thử lại mù quáng mà phải lập tức hủy bỏ tin nhắn và lưu lại nhật ký lỗi (log) để các chuyên gia phân tích an ninh mạng vào cuộc.

Đối với các lỗi liên quan đến trạng thái dữ liệu nội bộ – ví dụ như bản ghi thiết bị không tồn tại, phiên mã hóa bị hỏng hóc cấu trúc, hay dữ liệu đọc được không có sự nhất quán – chúng thường là những chỉ báo cho thấy đang có một vấn đề vô cùng nghiêm trọng nằm ẩn sâu bên trong logic triển khai của phần mềm và đòi hỏi các lập trình viên phải tiến hành điều tra gỡ lỗi kỹ lưỡng hơn.

Việc phân loại một cách chuẩn xác và tiến hành xử lý riêng biệt rạch ròi cho từng loại lỗi này là một điều kiện bắt buộc để hệ thống phần mềm có thể vừa đảm bảo được tính khả dụng đáng tin cậy vừa duy trì được sự an toàn tuyệt đối.

### Xử lý sự cố trong quá trình gửi và truyền tải dữ liệu đa chiều

Các sự cố lỗi kỹ thuật phát sinh trong quá trình thiết bị tiến hành gửi đi các tin nhắn bảo mật hoàn toàn có thể xuất hiện tại rất nhiều điểm nút [giao thông](https://nhavan.vn/bai-viet/xa-lo-lien-my) khác nhau của một quy trình truyền tải phức tạp. Các sự cố lỗi nằm ở khâu tạo phiên (thường xảy ra khi hệ thống cần kiến tạo một phiên khởi tạo mới toanh cho một định danh thiết bị vừa mới được khám phá ra) được xem là loại lỗi xuất hiện sớm nhất và cũng là loại lỗi mang tính chất _sạch sẽ_ nhất để hệ thống có thể dọn dẹp và xử lý: Bởi vì ngay tại thời điểm này, vẫn chưa có bất kỳ một khối tin nhắn nào được hệ thống truyền tải hay gửi đến bất kỳ một hộp thư nào, do đó thiết bị chỉ cần đơn giản thực hiện lệnh hủy bỏ tất cả các sự thay đổi trạng thái đối với các bản ghi cục bộ rồi nhẹ nhàng kết thúc quy trình.

Tuy nhiên, mọi việc sẽ trở nên tồi tệ và phức tạp hơn rất nhiều nếu như sự cố lỗi lại bùng nát tại bước gửi dữ liệu lên máy chủ trung gian – cụ thể là sau khi thiết bị đã tốn công sức mã hóa xong tin nhắn nhưng máy chủ lại dở chứng từ chối tiếp nhận hay kết nối mạng đột ngột bị đứt gãy: Trong kịch bản này, rất có khả năng một số hộp thư mục tiêu đã may mắn nhận được tin nhắn trong khi các hộp thư khác lại không nhận được gì cả.

Đây chính là trường hợp lỗi viễn thông kinh điển mang tên gửi một phần (partial delivery) mà các tầng kiến trúc ứng dụng cao hơn bắt buộc phải chuẩn bị sẵn sàng các kịch bản để xử lý.

image: https://nhavan.org/anh/van/mat-ma-hoc-20.jpg

Một sự thật phũ phàng là lỗi gửi một phần là một hiện tượng vật lý hoàn toàn không thể nào tránh khỏi trong các kiến trúc hệ thống mạng phân tán, bởi vì ngay cả khi hệ thống áp dụng các giao dịch nguyên tử hoàn hảo ở phía phần mềm thiết bị, mạng internet vật lý vẫn hoàn toàn có thể bị đứt cáp hay thất bại định tuyến ngay sau khi một vài hộp thư đã nhận được tin nhắn thành công.

Thuật toán Sesame được thiết kế với một tư duy vô cùng khiêm tốn: Nó không hề cố gắng ôm đồm và giải quyết hoàn toàn vấn đề hóc búa này ở tầng giao thức cơ sở – đây được xem là một quyết định thiết kế kiến trúc hoàn toàn đúng đắn, bởi vì một giải pháp hoàn chỉnh và triệt để cho bài toán này đòi hỏi các cơ chế phối hợp phân tán đồng thuận phức tạp hơn rất nhiều so với một thuật toán quản lý khóa.

Thay vào đó, thuật toán Sesame thông minh chuyển giao toàn bộ gánh nặng và trách nhiệm xử lý các lỗi gửi một phần này cho các tầng giao thức ứng dụng cao hơn đang được xây dựng trên nền tảng của nó.

Cơ chế lưu trữ bản ghi tin nhắn và các thuật toán hỗ trợ gửi lại tin nhắn chính là những công cụ [nguyên thủy](https://nhavan.vn/bai-viet/tien-hoa-don-bao) mạnh mẽ nhất mà tầng ứng dụng cao hơn có thể khai thác và sử dụng để cung cấp một sự đảm bảo rằng cuối cùng thì tất cả mọi người nhận hợp pháp trên mạng đều sẽ nhận được đầy đủ tin nhắn của mình.

Bên cạnh đó, các lỗi kỹ thuật phát sinh trong quá trình nỗ lực gửi lại tin nhắn cũng hoàn toàn có khả năng xuất hiện ở rất nhiều bước vận hành khác nhau: Chúng có thể xảy ra khi thiết bị cố gắng truy vấn tải về khóa công khai từ máy chủ, khi hệ thống đang chật vật tạo ra một phiên liên lạc mới, khi vi xử lý đang thực thi lệnh mã hóa lại từ đầu hay khi card mạng đang cố gắng đẩy dữ liệu lên máy chủ.

Ở bất kỳ một bước nào trong chuỗi quy trình này, nếu như có một tín hiệu lỗi được phát ra, toàn bộ thao tác nỗ lực gửi lại của hệ thống bắt buộc phải bị bãi bỏ hoàn toàn, và đồng thời bộ đếm số lần thử gửi lại nằm gọn bên trong bản ghi tin nhắn sẽ được hệ thống cộng thêm một đơn vị.

Sau khi bộ đếm này chạm đến và vượt qua ngưỡng giới hạn cho phép, bản ghi tin nhắn cứng đầu đó sẽ bị hệ thống xóa sổ vĩnh viễn và tuyệt đối sẽ không có bất kỳ một lần nỗ lực gửi lại nào được hệ thống cấp phép nữa. Quy trình ứng xử giới hạn này được giới công nghệ đánh giá là một hành vi bảo mật an toàn và khôn ngoan hơn rất nhiều so với việc để mặc cho hệ thống tiếp tục thử nghiệm mù quáng một cách vô hạn định.

### Cơ chế phục hồi tự động ở tầng giao thức ứng dụng cao cấp

Mặc dù thuật toán Sesame đã xuất sắc hoàn thành nhiệm vụ định nghĩa và cung cấp các nguyên thủy (primitives) mật mã học cốt lõi cần thiết để xây dựng nên một nền tảng giao tiếp mã hóa đa thiết bị vô cùng đáng tin cậy, nhưng bản thân nó lại không tự mình đứng ra để cung cấp một sự đảm bảo về tính nhất quán trạng thái đầu cuối một cách toàn vẹn.

Để có thể đạt được sự hoàn mỹ này, các giao thức ứng dụng được xây dựng trên bệ phóng của Sesame bắt buộc phải tự mình thiết kế và thực thi các chiến lược kiến trúc bổ sung nhằm đảm bảo mang lại một trải nghiệm người dùng tuyệt vời và thông suốt ngay cả trong những thời khắc hệ thống ngập tràn lỗi.

Các cơ chế giao dịch được vận hành ở tầng giao thức ứng dụng cao hơn hoàn toàn có quyền đưa ra các yêu cầu khắt khe buộc hệ thống máy chủ chỉ được phép xác nhận việc phân phối tin nhắn vào trong hộp thư sau khi đã kiểm tra và chứng minh được rằng tất cả các hộp thư dự kiến đều đã tiếp nhận thành công toàn bộ dữ liệu.

Nếu như có bất kỳ một hộp thư đơn lẻ nào bị báo cáo là thất bại trong việc tiếp nhận, toàn bộ thao tác phân phối của máy chủ đối với tin nhắn đó sẽ bị hệ thống đảo ngược (rollback) lại từ đầu.

Đây được xem là một giải pháp phòng thủ mạnh mẽ và triệt để nhất đối với bài toán lỗi gửi một phần, nhưng đồng thời nó cũng đặt ra một yêu cầu kỹ thuật khổng lồ về mặt đồng nhất trạng thái (distributed consensus) trên toàn bộ hệ thống cụm máy chủ – một bài toán đánh đổi mang theo độ phức tạp về mặt thuật toán và chi phí vận hành bảo trì lên tới mức đáng kể.

Trong môi trường công nghiệp thực tế hiện nay, hầu hết các hệ thống viễn thông lớn đều lựa chọn một cách tiếp cận mềm mỏng hơn mang tên mô hình cuối cùng nhất quán (eventual consistency) thay vì cố gắng bám đuổi sự đồng nhất tức thì tốn kém: Họ chấp nhận một sự thật rằng hiện tượng gửi tin nhắn một phần là hoàn toàn có thể xảy ra, nhưng họ cung cấp một sự đảm bảo bằng công nghệ rằng thông qua hệ thống cơ chế gửi lại tự động và các bản ghi tin nhắn bền bỉ, cuối cùng thì tất cả mọi người nhận hợp pháp trên mạng đều sẽ nhận được trọn vẹn thông điệp của mình trong một khoảng thời gian trễ hoàn toàn có thể chấp nhận được.

Cuối cùng, một giao thức phần mềm được thiết kế tốt cũng phải xây dựng và định nghĩa các hành vi xử lý vô cùng rõ ràng và minh bạch khi người dùng rơi vào tình trạng trải nghiệm các tin nhắn chỉ xuất hiện rải rác trên một số thiết bị của mình trong khi lại hoàn toàn bốc hơi trên các thiết bị khác: Phần mềm có thể linh hoạt phát ra các cảnh báo thông báo cho người dùng biết về sự cố, cung cấp một nút bấm cho phép họ thử gửi lại thủ công, hay tốt nhất là triển khai các thuật toán ngầm để tự động đồng bộ hóa lịch sử tin nhắn giữa các thiết bị nội bộ với nhau thông qua mạng ngang hàng.

Sự kết hợp đúng đắn và hài hòa của toàn bộ các chiến lược kiến trúc này sẽ phụ thuộc hoàn toàn vào những yêu cầu kinh doanh cụ thể của từng ứng dụng, và mức độ bao dung của nhà phát triển đối với sự không nhất quán trạng thái tạm thời của người dùng.

## Kết luận

Thuật toán Sesame đã thực hiện một cuộc cách mạng vĩ đại khi giải quyết thành công một bài toán có độ phức tạp vượt xa hơn rất nhiều so với khả năng chịu đựng của hệ thống bánh răng kép đơn lẻ: Nó nắm giữ năng lực quản lý đồng thời và trơn tru hàng loạt các phiên Double Ratchet chạy song song cho vô số các thiết bị phần cứng của cùng một người dùng, cung cấp một sự đảm bảo vững chắc bằng toán học rằng nội dung của các tin nhắn sẽ luôn đến được tất cả mọi màn hình thiết bị hợp pháp mà không hề làm sứt mẻ hay phá vỡ bất kỳ một tính chất bảo mật cốt lõi nào của từng phiên giao tiếp.

Việc sáng tạo ra cơ chế lưu trữ bản ghi tin nhắn và thiết lập một quy trình truyền tải qua hai pha chặt chẽ – tiến hành kiểm tra xác minh trước rồi mới thực thi lệnh gửi dữ liệu thực sự – được đánh giá là một giải pháp kiến trúc mang đậm tính thực tiễn, tạo ra một sự cân bằng hoàn hảo giữa tính nhất quán của cơ sở dữ liệu và [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) xung nhịp, trong khi hệ thống các chiến lược xử lý lỗi đa tầng lại đóng vai trò như một bộ áo giáp đảm bảo toàn bộ hệ thống mạng luôn có khả năng tự phục hồi mạnh mẽ từ các sự cố viễn thông phổ biến mà hoàn toàn không cần phải bảo trì một hệ thống trạng thái phức tạp ở phía người dùng.

Sự tách biệt rạch ròi về mặt thiết kế giữa các hệ thống cụm máy chủ lưu trữ phiên và các trung tâm máy chủ truyền tải tin nhắn là một quyết định kiến trúc mang tầm vóc lịch sử: Nó thiết lập một bức tường lửa không cho phép bất kỳ một cỗ máy chủ đơn lẻ nào có đặc quyền được nhìn thấy đầy đủ khối lượng thông tin cần thiết để có thể suy luận ra mẫu giao tiếp toàn cảnh của người dùng, trong khi vẫn cung cấp một dịch vụ viễn thông và nhắn tin hoạt động trơn tru với hiệu suất cao nhất.

Việc thấu hiểu tường tận cấu trúc của thuật toán Sesame chính là lăng kính rõ nét nhất giúp chúng ta có thể hiểu được tại sao hệ sinh thái Signal Protocol lại có khả năng đạt được cùng một lúc hai đỉnh cao của công nghệ: Vừa bảo mật tuyệt đối bất khả xâm phạm lại vừa tương thích mượt mà trên môi trường đa thiết bị – hai tính chất vốn dĩ luôn được xem là mâu thuẫn và bài xích lẫn nhau trong ngành [khoa học máy tính](https://nhavan.vn/bai-viet/lich-su-mat-ma), nay lại được các kỹ sư kiến tạo để cùng tồn tại và phát triển một cách hài hòa thông qua một cơ chế quản lý phiên chuyên biệt và hoàn hảo này.

image: https://nhavan.org/anh/van/mat-ma-hoc-14.jpg