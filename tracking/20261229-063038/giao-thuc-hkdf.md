---
pubDatetime: 2023-07-11T10:10:00Z
title: HKDF là gì và hai bước dẫn xuất khóa
description: Vì sao một bí mật chung có thể tạo ra nhiều khóa cho các mục đích khác nhau? Tìm hiểu hai bước Extract và Expand của HKDF theo RFC 5869.
image: https://nhavan.org/anh/van/mat-ma-hoc-57.jpg
tags:
  - bao mat
  - mat ma hoc
  - khoa hoc mat ma
  - signal protocol
  - hkdf
  - hmac
  - ham dan xuat khoa
  - key derivation function
  - ma hoa thong tin
  - bao mat thong tin
  - phan tach mien
  - domain separation
  - forward secrecy
  - double ratchet
  - x3dh
  - sha256
  - sha512
  - pseudorandom function
  - extract then expand
  - mat ma hoc ung dung
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Khi hai thiết bị đã có một bí mật chung, chúng vẫn có thể cần các khóa riêng cho từng chiều liên lạc. HKDF giúp tạo những khóa ấy và phân biệt mục đích sử dụng của từng khóa._

## HKDF giải quyết bài toán gì sau khi trao đổi khóa?

HKDF là hàm dẫn xuất khóa dựa trên HMAC, được mô tả trong RFC 5869. Hàm nhận vật liệu khóa đầu vào và tạo ra các byte dùng làm khóa cho một hoặc nhiều mục đích.

Ví dụ, sau bước [thỏa thuận khóa](https://nhavan.vn/bai-viet/giao-thuc-x3dh), hai thiết bị có thể có chung một giá trị bí mật. Một giao thức có thể cần khóa cho chiều gửi khác với khóa cho chiều nhận.

Bước _Extract_ trích xuất một khóa trung gian từ vật liệu đầu vào. Bước _Expand_ dùng khóa trung gian cùng thông tin ngữ cảnh để tạo đầu ra có độ dài cần thiết.

Hai chiều liên lạc cần được đặt tên nhất quán. Chiều Alice gửi cho Bob cũng chính là chiều Bob nhận từ Alice. Nếu mỗi người đều gọi khóa của mình là _khóa gửi_ mà không thống nhất chiều, hai bên có thể hiểu khác nhau.

Tham số _info_ là nơi giao thức có thể ghi nhận sự phân biệt ấy. Còn _salt_ là đầu vào của bước trích xuất. Hai tham số không thay thế cho nhau.

Một giới hạn quan trọng là HKDF không tự tạo thêm độ khó đoán cho một bí mật yếu. RFC 5869 cũng phân biệt nhiệm vụ này với việc xử lý mật khẩu do người dùng chọn.

## Vì sao không dùng một khóa cho mọi mục đích?

Một hàm dẫn xuất khóa và một [bộ sinh số ngẫu nhiên](https://nhavan.vn/bai-viet/ngau-nhien-may-tinh) phục vụ hai mục đích khác nhau. Khi hai thiết bị cung cấp cùng đầu vào và cùng tham số cho HKDF, ta cần chúng nhận được chính xác cùng kết quả.

Để có thể thực sự thấu hiểu được nguyên lý tại sao Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm lại được các nhà khoa học kiến trúc sư thiết kế theo một cấu trúc vận hành đặc thù như hiện tại, chúng ta bắt buộc phải tiến hành đào sâu nghiên cứu và nắm bắt một cách vô cùng vững chắc ba khối nền tảng lý thuyết toán học cốt lõi đang chống đỡ cho toàn bộ hệ thống.

Khối nền tảng thứ nhất chính là thuật toán Mã xác thực thông điệp dựa trên hàm băm, một cơ chế xác thực dữ liệu an toàn tuyệt đối đóng vai trò làm nền móng thuật toán bề dưới cho mọi phép biến đổi của hàm dẫn xuất.

Khối nền tảng thứ hai liên quan trực tiếp đến việc định nghĩa lại bản chất của bài toán dẫn xuất khóa nhiều lớp, đi kèm với việc vạch trần vô số những điểm yếu chí mạng và các rào cản thách thức kỹ thuật to lớn nếu như hệ thống chỉ ngây thơ áp dụng các phương pháp băm dữ liệu truyền thống. Cuối cùng, khối nền tảng thứ ba chính là việc thiết lập nên một mô hình bảo mật hình thức vô cùng nghiêm ngặt, đóng vai trò như một lăng kính học thuật sắc bén giúp giới chuyên gia có thể định nghĩa và đo lường một cách chính xác tuyệt đối những ranh giới giá trị an ninh mà hàm thuật toán này có khả năng cung cấp và đảm bảo cho toàn bộ cấu trúc kiến trúc của hệ thống mạng viễn thông.

## HMAC có vai trò gì trong HKDF?

Mã xác thực thông điệp dựa trên hàm băm, một công trình nghiên cứu mật mã học vô cùng nền tảng và mang tính chất định hình tiêu chuẩn an ninh toàn cầu, đã được chính thức giới thiệu và định nghĩa một cách vô cùng chặt chẽ bởi bộ ba nhà khoa học máy tính kiệt xuất bao gồm Mihir Bellare (1962), Ran Canetti (1963) cùng với Hugo Krawczyk vào thời điểm năm một ngàn chín trăm chín mươi sáu.

Thuật toán xác thực thông tin này sau đó đã nhanh chóng được cộng đồng kỹ thuật quốc tế công nhận và ban hành tiêu chuẩn hóa một cách chính thức thông qua Tài liệu yêu cầu bình luận số hai ngàn một trăm lẻ tư, qua đó thiết lập nên một cơ chế tổng hợp vô cùng tinh xảo nhằm mục đích biến đổi một thuật toán băm mật mã thông thường trở thành một hàm xác thực dữ liệu có sử dụng khóa bí mật.

Về mặt bản chất cấu trúc phương trình đại số, Mã xác thực thông điệp dựa trên hàm băm vận hành dựa trên một công thức toán học lồng ghép bao gồm việc lấy khóa bí mật tiến hành phép toán loại trừ với hằng số dải đệm bên ngoài, sau đó kết nối với kết quả của hàm băm bên trong khi lấy khóa bí mật loại trừ với hằng số dải đệm bên trong rồi kết nối với thông điệp đầu vào.

Cấu trúc thiết kế lồng ghép hai lớp băm liên tiếp này hoàn toàn không phải là một sự phức tạp hóa vấn đề một cách tùy tiện hay ngẫu nhiên từ phía các nhà thiết kế thuật toán, mà thực chất nó là một giải pháp kiến trúc phòng thủ vô cùng thông minh nhằm mục đích đảm bảo một cách chắc chắn tuyệt đối rằng kể cả trong kịch bản khi mà hàm băm cơ sở bên trong bị cộng đồng chuyên gia phát hiện ra và xác định là có chứa đựng một số điểm yếu lỗ hổng bảo mật nhất định, cụ thể nhất là điểm yếu trí mạng liên quan đến tính chất của các cuộc tấn công mở rộng chiều dài thông điệp, thì toàn bộ khối kiến trúc của Mã xác thực thông điệp dựa trên hàm băm vẫn sẽ tiếp tục kiên cường đứng vững và giữ được trọn vẹn đặc tính bảo mật chống giả mạo nguyên thủy của mình.

Chính nhờ vào triết lý thiết kế lớp vỏ bọc bảo vệ hoàn hảo này, Mã xác thực thông điệp dựa trên hàm băm đã giành được sự tin tưởng tuyệt đối từ phía các chuyên gia an ninh mạng và được ứng dụng rộng rãi phổ biến hơn gấp hàng ngàn lần so với các phương pháp tiếp cận và sử dụng hàm băm một cách ngây thơ sơ cấp khác, chẳng hạn như việc chỉ đơn giản băm nối tiếp khóa bí mật với thông điệp hoặc băm thông điệp trước rồi mới băm tiếp đến khóa bí mật.

Tính chất đại số mang ý nghĩa quan trọng bậc nhất và cũng là giá trị cốt lõi tạo nên sức mạnh vĩ đại của Mã xác thực thông điệp dựa trên hàm băm khi nó được tích hợp làm trái tim cho Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm chính là việc nó sở hữu một đặc tính mật mã học cực kỳ quý giá mang tên Hàm giả ngẫu nhiên.

Khái niệm học thuật này đưa ra một lời cam kết và một định nghĩa toán học vô cùng khắt khe rằng: Trong một điều kiện lý tưởng khi mà dải khóa bí mật hoàn toàn chưa bị lộ lọt và không hề được kẻ tấn công biết đến, thì khối lượng chuỗi dữ liệu đầu ra sinh ra từ quá trình tính toán của Mã xác thực thông điệp dựa trên hàm băm sẽ vĩnh viễn không bao giờ có thể bị các hệ thống máy tính phân tích nhận diện hay phân biệt được với một chuỗi giá trị ngẫu nhiên hỗn loạn thực sự, bất chấp việc kẻ tấn công có cố gắng thay đổi hay thao túng chuỗi thông điệp đầu vào theo bất kỳ một phương thức tinh vi nào đi chăng nữa.

Nền tảng bằng chứng chứng minh toán học của đặc tính tuyệt vời này hoàn toàn được xây dựng và dựa dẫm vào một giả định khoa học vô cùng vững chắc rằng bản thân hàm nén dữ liệu cơ sở nằm sâu bên trong cấu trúc của hàm băm cũng đã là một Hàm giả ngẫu nhiên khi nó được hệ thống tiến hành cung cấp tham số khóa hóa một cách đúng đắn chuẩn mực.

Giới khoa học nghiên cứu mật mã toàn cầu luôn luôn có một niềm tin sắt đá và cho rằng giả định lý thuyết này là hoàn toàn đúng đắn và chính xác tuyệt đối đối với các nền tảng thuật toán như Thuật toán băm an toàn phiên bản hai trăm năm mươi sáu bit hay Thuật toán băm an toàn phiên bản năm trăm mười hai bit, bởi vì cả hai hệ thống kiến trúc này đều được thiết kế và xây dựng một cách cực kỳ tinh xảo dựa trên nền tảng của hệ cấu trúc thiết kế Davies – Meyer kinh điển.

Tính chất Hàm giả ngẫu nhiên vô giá này đóng vai trò như một điều kiện tiên quyết mang tính chất sống còn và bắt buộc phải có để Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm có thể tự tin đứng ra đảm bảo một cách đanh thép rằng toàn bộ những chiếc khóa vật lý đầu ra của nó sẽ luôn luôn mang một hình thái bề ngoài trông cực kỳ ngẫu nhiên và hoàn toàn độc lập với nhau trước con mắt dò xét thèm thuồng của bất kỳ một thế lực kẻ tấn công nào đang cố gắng dòm ngó mà không hề nắm giữ được vật liệu khóa đầu vào bí mật.

image: https://nhavan.org/anh/van/mat-ma-hoc-57.jpg

Một đặc điểm phòng ngự ưu việt vô cùng đáng kinh ngạc khác của kiến trúc Mã xác thực thông điệp dựa trên hàm băm chính là khả năng duy trì trạng thái an toàn tuyệt đối và bất khả xâm phạm ngay cả trong những kịch bản ác mộng nhất khi mà hàm băm cơ sở bề dưới không may bị hệ thống tin tặc phát hiện ra lỗi và tạo ra được những điểm va chạm dữ liệu toán học.

Khái niệm an toàn chống va chạm này đưa ra một định lý bảo vệ mạnh mẽ rằng: Ngay cả trong trường hợp một kẻ tấn công sở hữu siêu máy tính lượng tử có khả năng tìm ra được hai khối thông điệp hoàn toàn khác biệt nhau nhưng lại cho ra cùng một kết quả băm giống hệt nhau y đúc, thì cái thành tựu bẻ khóa vĩ đại đó rốt cuộc cũng hoàn toàn không thể giúp ích gì cho chúng trong việc tiến hành làm giả mạo hay thao túng cấu trúc của Mã xác thực thông điệp dựa trên hàm băm nếu như chúng vẫn hoàn toàn mù tịt và không nắm giữ được giá trị của chiếc khóa bí mật.

Đặc tính kháng cự va chạm cực kỳ kiên cường này đóng một vai trò quan trọng mang tầm vóc chiến lược sinh tử trong toàn bộ bối cảnh ứng dụng thực tiễn của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm, bởi vì nó trực tiếp cung cấp một sự đảm bảo chắc chắn tuyệt đối rằng ngay cả khi có phát sinh ra những lỗ hổng tạo va chạm dữ liệu vô cùng nghiêm trọng nằm sâu bên trong nhân của hàm băm cơ sở đi chăng nữa, thì toàn bộ chuỗi quá trình tiến hành dẫn xuất khóa vật lý của hệ thống vẫn sẽ hoàn toàn miễn nhiễm và tuyệt đối không bao giờ bị ảnh hưởng tiêu cực suy giảm về mặt mức độ an toàn bảo mật tổng thể.

Đây cũng chính là một trong những nguyên nhân học thuật cốt lõi và là lý do giải thích vô cùng đanh thép tại sao Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm lại kiên quyết được các nhà thiết kế lựa chọn sử dụng nền tảng Mã xác thực thông điệp dựa trên hàm băm làm trái tim cơ học thay vì sử dụng các cấu trúc hàm băm đơn giản truyền thống hay bất kỳ một lựa chọn thiết kế thay thế nào khác đang tồn tại trên thị trường.

Mã xác thực thông điệp dựa trên hàm băm không chỉ xuất sắc cung cấp một nền tảng bảo mật mạnh mẽ và vững chắc hơn vô cùng nhiều so với các thuật toán đối thủ cạnh tranh, mà nó còn là một công trình đã được cộng đồng quốc tế đem ra phân tích mổ xẻ nghiên cứu kiểm chứng một cách cực kỳ kỹ lưỡng và sâu sắc trong suốt nhiều thập kỷ ròng rã, qua đó xứng đáng trở thành một viên gạch nền tảng hoàn hảo nhất để xây dựng nên các cỗ máy tạo khóa của tương lai.

## Dẫn xuất nhiều khóa từ một bí mật chung

Bài toán dẫn xuất khóa mật mã học phát sinh và trở nên đặc biệt hóc búa từ một nhu cầu vô cùng thực tiễn trong ngành công nghiệp an ninh không gian mạng: Khi hệ thống phần mềm được cung cấp một khối lượng giá trị bí mật thô mang tên gọi là Vật liệu khóa đầu vào, mà đặc điểm của khối lượng vật liệu này là nó hoàn toàn có thể sở hữu một đường cong phân phối xác suất thống kê không hề lý tưởng hay đồng đều một chút nào, thì hệ thống máy tính phải làm thế nào để có thể nhào nặn và tạo ra được một hoặc vô số những chiếc khóa mật mã hoàn toàn mới nhằm mục đích đáp ứng một cách trọn vẹn và đồng thời ba yêu cầu kỹ thuật vô cùng khắt khe.

image: https://nhavan.org/anh/van/giao-thuc-hkdf-01.jpg

Yêu cầu mang tính chất bắt buộc thứ nhất là mỗi một chiếc khóa đầu ra sinh ra đều phải đạt được một mức độ hỗn loạn dữ liệu toàn phần, hay còn gọi là đạt ngưỡng entropy tối đa, điều này đồng nghĩa với việc chúng phải sở hữu một hình thái kết cấu trông hoàn toàn giống như những chuỗi giá trị ngẫu nhiên thực sự đối với bất kỳ một cặp mắt quan sát dò xét nào từ phía những kẻ tấn công không hề hay biết về giá trị của Vật liệu khóa đầu vào.

Yêu cầu thứ hai bắt buộc các chiếc khóa đầu ra này phải hoàn toàn độc lập với nhau về mặt phân tích thống kê toán học, có nghĩa là việc một hệ thống tin tặc không may bẻ khóa và biết được giá trị của chiếc khóa thứ nhất cũng sẽ vĩnh viễn không bao giờ có thể cung cấp thêm cho chúng bất kỳ một mảnh manh mối dữ liệu thông tin hữu ích nào để có thể suy diễn hay tính toán ra được giá trị của chiếc khóa thứ hai.

Yêu cầu cuối cùng và cũng là thử thách nghiệt ngã nhất là hệ thống các chiếc khóa đầu ra này bắt buộc phải luôn luôn duy trì được trạng thái an toàn tuyệt đối ngay cả trong những kịch bản bất lợi nhất khi mà khối lượng Vật liệu khóa đầu vào ban đầu hoàn toàn không hề có sự phân bố đồng đều hoàn hảo trên toàn bộ không gian biến số, miễn là nó vẫn mang trong mình một khối lượng hỗn loạn entropy vừa đủ lớn để có thể chống lại các cuộc tấn công quét cạn vòng lặp.

Một câu trả lời giải pháp mang tính chất ngây thơ và cực kỳ nguy hiểm mà các lập trình viên thiếu kinh nghiệm thường hay lạm dụng chính là việc chỉ đơn giản đem toàn bộ khối lượng Vật liệu khóa đầu vào đó đi chạy trực tiếp qua một hàm băm dữ liệu thông thường, sau đó sử dụng các lệnh cắt xén chuỗi để lấy ra đúng một đoạn độ dài cần thiết làm khóa vật lý.

Lối tư duy thiết kế phần mềm hời hợt và đầy rẫy những lỗ hổng chí mạng này bộc lộ vô số những điểm yếu cấu trúc vô cùng nghiêm trọng khi phải đối mặt với các mô hình tấn công mạng chuyên nghiệp tinh vi.

Điểm yếu thứ nhất nằm ở bản chất cốt lõi của các thuật toán hàm băm thông thường điển hình như Thuật toán băm an toàn phiên bản hai trăm năm mươi sáu bit; những hệ thống này từ thuở sơ khai vốn dĩ chỉ được các nhà khoa học thiết kế với một mục tiêu tối thượng duy nhất là nhằm mục đích cung cấp tính năng kháng cự sự va chạm dữ liệu và khả năng kháng lại việc tìm kiếm tiền ảnh, chứ hoàn toàn không hề được bảo chứng hay nhất thiết phải cung cấp được một đặc tính Hàm giả ngẫu nhiên mạnh mẽ hoàn hảo khi mà nguồn dữ liệu đầu vào của nó sở hữu một biểu đồ phân phối xác suất thống kê không hề đồng đều.

Điểm yếu chết người thứ hai nằm ở chỗ việc hệ thống máy tính tiến hành cắt xén và lấy ra nhiều mẩu phân đoạn dữ liệu hoàn toàn khác nhau từ bên trong kết quả đầu ra của một hàm băm đơn lẻ hoàn toàn không bao giờ có thể tự mình đảm bảo được sự độc lập về mặt xác suất thống kê giữa các phân đoạn nhỏ bé đó, trực tiếp tạo ra nguy cơ rò rỉ chéo thông tin cực kỳ nguy hiểm.

Hơn thế nữa, một điểm yếu thứ ba đặc biệt nhức nhối là nếu như khối lượng Vật liệu khóa đầu vào mang trong mình một cấu trúc thiết kế hình thức mang tính chất đặc biệt – ví dụ vô cùng điển hình như các giá trị tọa độ của một điểm nằm trên hệ thống đường cong elliptic vốn luôn luôn có các bit nằm ở vị trí cao nhất bị ép buộc phải luôn luôn mang giá trị bằng số không – thì một phép băm dữ liệu đơn giản ngây thơ hoàn toàn có thể vô tình làm tiết lộ phơi bày chính cái cấu trúc đặc thù giấu kín đó ra bên ngoài thông qua các mẫu hình phân tích đầu ra, trực tiếp cung cấp cho kẻ thù một kho tàng dữ liệu vô giá để tiến hành bẻ khóa hệ thống.

Mức độ phức tạp của bài toán dẫn xuất khóa mật mã học này còn tiếp tục được nâng lên một tầm cao mới, trở thành một mê cung toán học khổng lồ vô cùng rắc rối mỗi khi hệ thống phần mềm bị ép buộc phải tiến hành tiếp nhận và kết hợp đồng thời vật liệu khóa vật lý đến từ rất nhiều nguồn thông tin hoàn toàn khác biệt nhau.

Trong cấu trúc kiến trúc của Giao thức Trao đổi Diffie – Hellman ba chiều mở rộng, Khóa phiên bí mật chung bắt buộc phải được hệ thống tính toán tổng hợp ra từ bốn giá trị kết quả đàm phán hoàn toàn độc lập: Thuật toán yêu cầu chạy Hàm dẫn xuất khóa trên một chuỗi kết nối khổng lồ bao gồm giá trị của thuật toán Diffie – Hellman thứ nhất, thuật toán Diffie – Hellman thứ hai, thuật toán Diffie – Hellman thứ ba và thuật toán Diffie – Hellman thứ tư nối tiếp nhau.

Nếu như các nhà thiết kế chỉ đơn giản sử dụng một cấu trúc hàm băm đơn cấp ngây thơ để thực thi giải quyết phương trình kết hợp này, thì mức độ bảo mật tổng thể của toàn bộ Khóa phiên bí mật chung sẽ lập tức bị kéo tụt và chỉ còn bằng đúng độ bảo mật của cái mảnh ghép thành phần yếu ớt và dễ bị bẻ khóa nhất nằm trong số bốn giá trị thành phần cấu thành đó.

Nguyên nhân học thuật của lỗ hổng này vô cùng rõ ràng: Bởi vì nếu như hệ thống kẻ tấn công bằng một cách nào đó có thể xâm phạm và biết được chính xác giá trị của ba trong số bốn tham số cấu thành kia, thì chúng sẽ chỉ còn phải đối mặt với một bài toán vô cùng đơn giản là tiến hành tìm kiếm rà soát quét cạn giá trị thứ tư còn thiếu thông qua việc đối chiếu với giá trị băm đã bị lộ lọt và ba mảnh ghép giá trị mà chúng đã nắm gọn trong tay.

Để đập tan hoàn toàn viễn cảnh ác mộng rò rỉ từng phần này, Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đã xuất sắc giải quyết triệt để vấn đề bằng cách áp dụng một cơ chế xử lý tính toán ép buộc toàn bộ chuỗi nối khổng lồ chứa bốn giá trị đó phải hòa quyện lại và được đối xử vận hành như thể nó là một khối lượng vật liệu khóa đơn nhất duy nhất, qua đó đảm bảo một cách chắc chắn tuyệt đối rằng việc một tổ chức tin tặc có nắm giữ được bất kỳ một tập hợp con tham số nào đi chăng nữa thì lượng dữ liệu đó cũng vĩnh viễn không bao giờ là đủ cơ sở tính toán để có thể giúp chúng tìm ra được giá trị của Khóa phiên bí mật chung cuối cùng.

## Mô hình phân tích bảo mật hình thức và các giả định an toàn mật mã học

Hugo Krawczyk, vị cha đẻ của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm, đã tiến hành một công cuộc phân tích đánh giá bảo mật của thuật toán này bên trong bản báo cáo nghiên cứu khoa học gốc của mình bằng cách thiết lập và xây dựng nên một mô hình bảo vệ an ninh phân tầng kép vô cùng tinh vi, trong đó mỗi một tầng lý thuyết toán học lại tương ứng trực tiếp và đại diện cho một trong hai bước vận hành cốt lõi của hệ thống hàm dẫn xuất.

Bước vận hành thực thi việc trích xuất dữ liệu đã được nhà khoa học này đặt lên bàn mổ và đem ra phân tích đánh giá vô cùng cặn kẽ bên trong khuôn khổ lý thuyết của một mô hình mang tên gọi là mô hình entropy yếu.

Trong giới hạn của mô hình thực nghiệm khắc nghiệt này, khối dữ liệu đầu vào mang tên Vật liệu khóa đầu vào chỉ được giả định là sở hữu một mức độ hỗn loạn dữ liệu giới hạn ở một lượng bit entropy tối thiểu nhất định, trong khi toàn bộ biểu đồ phân phối xác suất thống kê hình thái của nó thì lại được cho phép hoàn toàn tự do biến thiên có thể là tùy ý và hoàn toàn không hề bị bắt buộc phải tuân theo bất kỳ một quy luật đồng đều nào.

Bằng trí tuệ uyên bác của mình, Hugo Krawczyk đã thành công xuất sắc trong việc chứng minh một định lý toán học vô cùng đanh thép rằng: Nếu như thuật toán Mã xác thực thông điệp dựa trên hàm băm thực sự đóng vai trò là một Hàm giả ngẫu nhiên trọn vẹn và khối lượng dữ liệu đầu vào thực sự chứa đựng một hàm lượng entropy hỗn loạn vừa đủ lớn, thì toàn bộ khối dữ liệu đầu ra sinh ra từ bước trích xuất này – thường được giới lập trình gọi bằng một cái tên chuyên ngành là Khóa giả ngẫu nhiên – sẽ vĩnh viễn mang một hình thái bề ngoài hoàn toàn không thể nào bị hệ thống máy tính phân biệt được với một chuỗi giá trị biến số ngẫu nhiên có đường cong phân phối đồng đều tuyệt đối.

Nền tảng cốt lõi của bộ chứng minh toán học rực rỡ này được xây dựng và dựa dẫm hoàn toàn vào định lý Bổ đề băm thừa vô cùng kinh điển trong bộ môn lý thuyết thông tin mật mã học: Định lý này khẳng định một cách vô cùng chắc chắn rằng khi một hệ thống hàm băm được các kỹ sư kiến tạo và xây dựng lên từ nền tảng của một họ hàm băm phổ quát, thì khối lượng dữ liệu đầu ra của nó sẽ luôn luôn có xu hướng tịnh tiến và tiến thật sát lại gần đến ranh giới của một đường cong phân phối đồng đều tuyệt đối nếu như nguồn khối lượng dữ liệu đầu vào của nó sở hữu đầy đủ một lượng entropy cần thiết.

Mã xác thực thông điệp dựa trên hàm băm khi được trang bị hoạt động kết hợp với một chuỗi tham số muối ngẫu nhiên hoàn toàn đáp ứng trọn vẹn mọi điều kiện khắt khe của hệ thống họ hàm băm phổ quát khi xét trên phương diện ý nghĩa thống kê xác suất.

Bước Expand nhận PRK từ bước trước, một chuỗi thông tin ngữ cảnh (info) và độ dài đầu ra mong muốn:

Bước Expand tạo ra _OKM_ (_Output Keying Material_) có độ dài _L_ byte bằng cách lặp lại HMAC với bộ đếm tăng dần:

T(3) = HMAC – Hash(PRK, T(2) || info || 0x03)

…

OKM = T(1) || T(2) || T(3) || … (lấy L byte đầu tiên)

Tiến sang giai đoạn thứ hai của cấu trúc bảo vệ, bước thực thi việc mở rộng dữ liệu khóa lại tiếp tục được hệ thống đem ra phân tích và đánh giá cực kỳ nghiêm ngặt bên trong khuôn khổ của một môi trường toán học mang tên gọi là mô hình Khóa giả ngẫu nhiên lý tưởng. Trong không gian của mô hình lý luận này, hệ thống sẽ tự động thiết lập một giả định nền tảng rằng chuỗi Khóa giả ngẫu nhiên vừa được sinh ra từ bước trích xuất dữ liệu trước đó thực chất chính là một dải khóa bí mật hoàn toàn ngẫu nhiên thực sự và đạt độ tinh khiết tối đa, qua đó cấp quyền cho bước mở rộng có thể tự do tiến hành việc sử dụng thuật toán Mã xác thực thông điệp dựa trên hàm băm đóng vai trò như một cỗ máy Hàm giả ngẫu nhiên để liên tục quay vòng tạo ra một khối lượng vật liệu khóa khổng lồ có kích thước hoàn toàn tùy ý theo đúng yêu cầu cấu hình.

Hugo Krawczyk một lần nữa lại vận dụng kỹ năng suy luận bậc thầy của mình để tiếp tục chứng minh một cách vô cùng thuyết phục rằng: Nếu như thuật toán Mã xác thực thông điệp dựa trên hàm băm thực sự là một Hàm giả ngẫu nhiên – một giả định tiêu chuẩn vô cùng cơ bản và phổ biến trong hầu hết mọi bài toán phân tích bảo mật mật mã học hiện đại – thì toàn bộ khối lượng chuỗi byte dữ liệu đầu ra sinh ra từ bước mở rộng này sẽ vĩnh viễn mang một lớp vỏ ngụy trang hoàn hảo, hoàn toàn không thể nào bị phân biệt hay nhận diện được với một chuỗi giá trị ngẫu nhiên thực sự sở hữu cùng một mức độ dài dữ liệu tương đương.

Điều mang ý nghĩa sống còn đặc biệt tối quan trọng nhất nằm ở chỗ bộ chứng minh toán học hình thức này đã trực tiếp cung cấp một sự đảm bảo chắc chắn bằng văn bản về tính chất phân tách miền dữ liệu hoàn hảo: Toàn bộ các mảnh ghép phân đoạn dữ liệu hoàn toàn khác biệt nhau nằm trong tổng thể khối lượng đầu ra của bước mở rộng (tương ứng trực tiếp với vô số các chiếc khóa độc lập hoàn toàn khác nhau cần được hệ thống khởi tạo ra) đều hoàn toàn độc lập với nhau một cách tuyệt đối về mặt khả năng phân tích tính toán suy ngược – điều này có nghĩa là việc tin tặc có may mắn biết được hay giải mã thành công một mảnh ghép phân đoạn này cũng sẽ hoàn toàn vô dụng và không thể nào giúp ích gì cho chúng trong việc tính toán suy diễn hay đoán định ra được giá trị cấu trúc của các mảnh ghép phân đoạn còn lại.

Khi chúng ta tiến hành kết hợp và hòa quyện đồng thời cả hai bước chứng minh này lại với nhau, một mô hình bảo vệ an ninh không gian mạng toàn diện và đầy đủ nhất dành riêng cho Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đã chính thức được hình thành, hùng hồn đưa ra một lời khẳng định đanh thép vô tiền khoáng hậu: Nếu như Mã xác thực thông điệp dựa trên hàm băm thực sự là một Hàm giả ngẫu nhiên toàn vẹn và nguồn dữ liệu đầu vào chứa đựng đầy đủ lượng entropy hỗn loạn cần thiết, thì toàn bộ chuỗi dữ liệu đầu ra cuối cùng của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm sẽ mãi mãi là những chuỗi biến số vô danh, hoàn toàn không thể nào bị phân biệt được với các chuỗi giá trị ngẫu nhiên hoạt động độc lập sở hữu cùng một độ dài kích thước vật lý.

Chính bộ lời thề cam kết toán học kiên cố không thể phá vỡ này đã trở thành một nền tảng cơ sở hạ tầng cực kỳ vững chắc, cho phép nền tảng kiến trúc Signal Protocol có thể tự tin áp dụng và sử dụng Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm để tiến hành kết hợp trộn lẫn hàng loạt các dải giá trị thuật toán Diffie – Hellman lại với nhau nhằm mục đích đúc kết ra một Khóa phiên bí mật chung duy nhất, liên tục tạo ra hàng chuỗi các dải khóa tin nhắn mới mẻ liên tiếp bên trong hệ thống Giao thức bánh cóc kép, và xuất sắc đảm bảo một cách toàn vẹn tính năng phân tách miền giới hạn độc lập giữa hàng loạt các mục đích ứng dụng mã hóa thông tin hoàn toàn khác biệt nhau trên cùng một nền tảng thiết bị di động.

## Hai bước Extract và Expand trong RFC 5869

Để có thể hiện thực hóa những khái niệm lý thuyết mật mã học trừu tượng trở thành một công cụ phần mềm mạnh mẽ và đáng tin cậy, Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đã được các nhà kiến trúc sư hệ thống thiết kế và phân chia thành hai bước vận hành hoàn toàn độc lập nhưng lại có mối liên hệ tương hỗ vô cùng chặt chẽ với nhau.

Kiến trúc phân tầng này bao gồm bước trích xuất dữ liệu và bước mở rộng dữ liệu, mang đến một triết lý thiết kế phần mềm vô cùng linh hoạt, cho phép các lập trình viên có thể tùy ý sử dụng kết hợp cả hai bước cho những luồng dữ liệu phức tạp hoặc chỉ trích xuất sử dụng một bước duy nhất cho những tác vụ đã được tối ưu hóa từ trước.

Sự tách biệt rõ ràng về mặt chức năng này phản ánh một tư duy phân chia trách nhiệm vô cùng minh bạch: Bước đầu tiên chuyên tâm vào việc xử lý những sự hỗn loạn bất định của các nguồn dữ liệu thô để kiến tạo nên một nền tảng cơ sở ngẫu nhiên chuẩn hóa, trong khi bước thứ hai lại tập trung toàn bộ sức mạnh vào việc khai thác triệt để cái nền tảng cơ sở đó nhằm mục đích sản sinh ra một khối lượng vật liệu khóa khổng lồ đáp ứng mọi nhu cầu phân tách miền phức tạp nhất.

Việc thấu hiểu một cách tường tận, sâu sắc và chính xác nguyên lý hoạt động chi tiết của từng bước biến đổi đại số này chính là điều kiện tiên quyết và mang tính chất bắt buộc đối với bất kỳ một chuyên gia an ninh mạng nào muốn áp dụng triển khai cấu trúc thuật toán này một cách chuẩn xác vào bên trong các hệ thống giao thức viễn thông đa lớp phức tạp.

## Extract tạo khóa trung gian như thế nào?

Nằm ở vị trí cửa ngõ tiếp nhận thông tin đầu tiên của toàn bộ quy trình kiến trúc, bước trích xuất dữ liệu đóng một vai trò mang tính chất nền tảng sinh tử: Nó chịu trách nhiệm tiếp nhận hai luồng dữ liệu đầu vào hoàn toàn khác biệt nhau để từ đó nhào nặn và cho ra đời một khối dữ liệu đầu ra duy nhất mang tính chất quyết định.

Luồng dữ liệu đầu vào thứ nhất chính là Vật liệu khóa đầu vào, một khối lượng dữ liệu thô nguyên thủy có thể mang bất kỳ một hình thái cấu trúc nào – từ kết quả tọa độ của một điểm trên hệ thống đường cong elliptic, một chuỗi kết quả nối liền của hàng loạt các giá trị phép toán Diffie – Hellman, cho đến bất kỳ một chuỗi byte dữ liệu hệ thống nào miễn là nó có chứa đựng một hàm lượng entropy hỗn loạn nhất định.

Luồng dữ liệu đầu vào thứ hai đồng hành cùng nó là tham số muối, một chuỗi giá trị công khai mang tính chất tùy chọn; nếu như người lập trình hệ thống quyết định không cung cấp tham số này, thuật toán sẽ tự động điền vào một chuỗi mặc định bao gồm toàn bộ các giá trị số không với tổng chiều dài kích thước vật lý bằng đúng với độ dài đầu ra của thuật toán hàm băm cơ sở.

Thông qua việc vận hành thuật toán Mã xác thực thông điệp dựa trên hàm băm lên hai luồng dữ liệu này, hệ thống sẽ kết xuất ra được một dải Khóa giả ngẫu nhiên sở hữu một độ dài vật lý cố định vô cùng chuẩn mực, thường là ba mươi hai byte đối với Thuật toán băm an toàn phiên bản hai trăm năm mươi sáu bit hoặc sáu mươi tư byte đối với Thuật toán băm an toàn phiên bản năm trăm mười hai bit.

Khối lượng dữ liệu Khóa giả ngẫu nhiên này chính là kết tinh tinh khiết nhất của toàn bộ lượng entropy hỗn loạn đã được chắt lọc ra từ khối lượng Vật liệu khóa đầu vào thô ráp ban đầu.

HKDF(IKM, salt, info, L) = HKDF – Expand(HKDF – Extract(salt, IKM), info, L)

Khi đi sâu vào phân tích vai trò của tham số muối bên trong bước trích xuất dữ liệu này, chúng ta sẽ bắt gặp một sự thật học thuật vô cùng thú vị và thường xuyên bị giới lập trình viên hiểu lầm một cách tai hại: Tham số muối này hoàn toàn không mang bản chất là một mảnh dữ liệu bí mật cần phải giấu kín, mà trái lại, nó hoàn toàn có thể được công bố rộng rãi một cách công khai trên mạng viễn thông mà không hề làm suy giảm đi bất kỳ một phần trăm mức độ bảo mật nào của toàn bộ hệ thống.

Nhiệm vụ cốt lõi và thiêng liêng nhất của chuỗi tham số muối này chính là việc thiết lập nên một cơ chế phân tách miền thống kê: Thông qua việc sử dụng cùng một khối lượng Vật liệu khóa đầu vào nhưng kết hợp với vô số các dải tham số muối hoàn toàn khác biệt nhau, hệ thống phần mềm sẽ lập tức kiến tạo ra được hàng loạt các dải Khóa giả ngẫu nhiên hoàn toàn độc lập với nhau về mặt xác suất thống kê, qua đó xuất sắc ngăn chặn triệt để mọi nguy cơ xuất hiện các mối tương quan toán học nguy hiểm giữa vô số các nền tảng ứng dụng phần mềm đang phải dùng chung một nguồn tài nguyên vật liệu khóa gốc nguyên thủy.

Hơn thế nữa, dưới góc độ lý thuyết thông tin học thuật, sự hiện diện của một chuỗi tham số muối ngẫu nhiên còn đóng góp một phần công sức vô cùng to lớn vào việc cải thiện và nâng cao hiệu suất làm việc của quá trình trích xuất entropy, đặc biệt là trong những kịch bản bất lợi khi mà đường cong phân phối xác suất của khối Vật liệu khóa đầu vào tỏ ra vô cùng méo mó và không hề lý tưởng; tuy nhiên, đối với kiến trúc của Signal Protocol, hệ thống lại thường xuyên ưu tiên sử dụng một dải muối mặc định toàn số không – một quyết định thiết kế hoàn toàn hợp lệ và được bảo chứng khoa học bởi vì bản thân nguồn Vật liệu khóa đầu vào sinh ra từ các hệ thống đường cong đại số tối tân đã mang sẵn trong mình một đường cong phân phối cực kỳ tốt và không hề phải chịu áp lực chia sẻ tài nguyên với quá nhiều ứng dụng bên ngoài.

Trong X3DH, hàm _KDF(KM)_ được định nghĩa là đầu ra 32 byte của HKDF với cấu hình đặc biệt:

Bản chất hoạt động của bước trích xuất dữ liệu này được các nhà khoa học định nghĩa là một tiến trình vận hành một chiều và chỉ được phép sử dụng duy nhất một lần đối với mỗi một nguồn tài nguyên vật liệu khóa thô: Đi từ một khối lượng Vật liệu khóa đầu vào mang hình thái tùy ý và đầy rẫy sự bất định, bước trích xuất dữ liệu sẽ tiến hành thanh lọc, chuẩn hóa và cô đặc lại thành một dải Khóa giả ngẫu nhiên sở hữu một đường cong phân phối xấp xỉ mức đồng đều hoàn hảo cùng với một kích thước chiều dài hoàn toàn cố định.

Ngay sau khi bộ vi xử lý máy tính tuyên bố hoàn tất trọn vẹn tiến trình biến đổi đại số này, mọi dấu vết thông tin kỹ thuật số liên quan đến hình thái cấu trúc vật lý đặc thù hay các điểm yếu về mặt phân phối xác suất thống kê của khối lượng Vật liệu khóa đầu vào gốc nguyên thủy đều sẽ bị hệ thống xóa sổ và loại bỏ một cách hoàn toàn triệt để – dải Khóa giả ngẫu nhiên lúc này chỉ còn đóng vai trò là một người đại diện thuần túy, mang trong mình toàn bộ khối lượng năng lượng entropy tinh khiết nhất của hệ thống theo một định dạng đã được chuẩn hóa ở mức độ cao nhất.

Tính chất thanh lọc thông tin đặc biệt tuyệt vời này đóng một vai trò mang tầm vóc chiến lược sinh tử trong cấu trúc của Giao thức trao đổi khóa ba chiều mở rộng: Mặc dù bốn giá trị kết quả trung gian của các phép toán Diffie – Hellman khi được nối liền lại với nhau hoàn toàn có khả năng sẽ mang trong mình những đường cong phân phối xác suất có mối tương quan đại số chặt chẽ với nhau (bởi vì chúng đều được sinh ra từ các bộ cặp [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) có liên quan mật thiết đến nhau), nhưng ngay sau khi chúng được đưa qua bộ lọc của bước trích xuất dữ liệu, toàn bộ chuỗi Khóa giả ngẫu nhiên thu được sẽ lập tức trở thành một khối kết quả đầu ra xấp xỉ mức ngẫu nhiên đồng đều tuyệt đối, mang tính chất phụ thuộc và kế thừa toàn vẹn khối lượng entropy của cả bốn giá trị kết quả thành phần cộng gộp lại.

### Expand tạo đầu ra có độ dài cần thiết

Ngay sau khi tiếp nhận thành công dải Khóa giả ngẫu nhiên đã được thanh lọc vô cùng tinh khiết từ bước quy trình trước đó, hệ thống phần mềm sẽ lập tức kích hoạt bước mở rộng dữ liệu, một cỗ máy sản xuất khóa liên hoàn nhận vào ba tham số đầu vào vô cùng quan trọng: Bản thân dải Khóa giả ngẫu nhiên, một chuỗi thông tin ngữ cảnh chuyên biệt, và một con số nguyên định mức độ dài kích thước đầu ra mong muốn.

Trọng trách cốt lõi của bước vận hành này là phải kiến tạo ra được một khối lượng Vật liệu khóa đầu ra sở hữu một chiều dài vật lý chính xác bằng số byte đã được hệ thống yêu cầu thông qua việc tiến hành thực thi lặp đi lặp lại một cách liên tục các chu kỳ tính toán của thuật toán Mã xác thực thông điệp dựa trên hàm băm kết hợp cùng với một biến số bộ đếm gia tăng không ngừng nghỉ.

Cụ thể hơn về mặt quy trình toán học, khối dữ liệu đầu tiên sẽ được hệ thống sinh ra bằng cách đưa dải Khóa giả ngẫu nhiên kết hợp với một chuỗi rỗng, chuỗi thông tin ngữ cảnh và byte đếm mang giá trị không một; khối dữ liệu thứ hai tiếp tục được sinh ra bằng cách lấy chính khối dữ liệu thứ nhất vừa tạo kết hợp với chuỗi thông tin ngữ cảnh và byte đếm không hai; quá trình lặp vòng tuần hoàn này sẽ tiếp diễn liên tục cho đến khi tổng kích thước của toàn bộ các khối dữ liệu ghép lại đạt được đúng độ dài mong muốn.

Cấu trúc lặp vòng đại số này mang trong mình một đặc tính toán học vô cùng quan trọng và mang ý nghĩa sống còn đối với kiến trúc an ninh: Mỗi một khối lượng dữ liệu sinh ra sau đều mang tính chất phụ thuộc thuật toán một cách chặt chẽ và không thể tách rời vào chính khối lượng dữ liệu đã được sinh ra ngay trước nó, từ đó trực tiếp kiến tạo nên một chuỗi phương trình tính toán tuần tự khép kín vô cùng nghiêm ngặt.

Kẻ tấn công hệ thống mạng viễn thông hoàn toàn không bao giờ có thể sử dụng các hệ thống máy tính đa luồng để tính toán song song hay nhảy cóc tính toán khối dữ liệu thứ mười mà không bắt buộc phải hoàn thành tuần tự và chính xác toàn bộ các khối dữ liệu từ số một cho đến số chín (trừ phi chúng đã nắm gọn trong tay giá trị bí mật của dải Khóa giả ngẫu nhiên gốc).

Cơ chế ràng buộc này cam đoan một cách đanh thép rằng toàn bộ khối lượng Vật liệu khóa đầu ra cuối cùng sẽ luôn luôn là một chuỗi hệ thống nhất quán, không bao giờ có thể bị chia cắt hay xé lẻ thành các phân đoạn hoạt động độc lập – các phân đoạn khác biệt nhau nằm trong cùng một khối lượng đầu ra sẽ luôn luôn có mối tương quan ràng buộc về mặt tính toán đại số nhưng lại hoàn toàn độc lập với nhau về mặt phân tích xác suất thống kê, điều này mang một ý nghĩa thực tiễn là việc tin tặc biết được một phân đoạn mã khóa cũng không hề cho phép chúng có khả năng tính toán hay suy diễn ra các phân đoạn mã khóa còn lại nhanh hơn bất kỳ một phương pháp tấn công quét cạn vòng lặp nào.

image: https://nhavan.org/anh/van/mat-ma-hoc-58.jpg

Tham số thứ hai tham gia vào phương trình vòng lặp này mang tên gọi là thông tin ngữ cảnh, bản chất là một chuỗi ký tự dữ liệu tùy ý – thường được các lập trình viên sử dụng một chuỗi ký tự trao đổi thông tin chuẩn Hoa Kỳ để miêu tả một cách chi tiết và rõ ràng nhất về mục đích ứng dụng cụ thể của khối lượng khóa đầu ra đang chuẩn bị được hệ thống sinh ra.

Vai trò tối quan trọng và thiêng liêng nhất của chuỗi thông tin ngữ cảnh này chính là việc nó trực tiếp thiết lập nên một cơ chế phân tách miền tính toán khổng lồ: Thông qua việc sử dụng chung một dải Khóa giả ngẫu nhiên duy nhất nhưng kết hợp với vô số các chuỗi thông tin ngữ cảnh hoàn toàn khác biệt nhau, hệ thống phần mềm sẽ lập tức kiến tạo ra được hàng loạt các khối lượng Vật liệu khóa đầu ra hoàn toàn biệt lập và độc lập với nhau một cách tuyệt đối, ngay cả trong trường hợp các khối lượng khóa này sở hữu cùng một mức độ dài kích thước vật lý y hệt nhau.

Cơ chế phân tách miền kỳ diệu này cấp quyền cho phép một hệ thống phần mềm có thể sử dụng duy nhất một dải Khóa giả ngẫu nhiên ban đầu để làm hạt giống gốc tiến hành gieo mầm và tạo ra vô số hàng ngàn chiếc khóa mật mã thành phần nhằm mục đích phục vụ cho hàng loạt các tác vụ ứng dụng hoàn toàn khác biệt nhau – từ mã hóa thông điệp, xác thực chữ ký cho đến [quản lý phiên](https://nhavan.vn/bai-viet/thuat-toan-sesame) – mà tuyệt nhiên không bao giờ phải đối mặt với bất kỳ một rủi ro tương quan lộ lọt thông tin chéo nào có thể xảy ra.

Điển hình như trong hệ sinh thái của Signal Protocol, chuỗi thông tin ngữ cảnh này thường được hệ thống thiết kế dưới dạng một chuỗi văn bản dài định danh chính xác tên gọi của giao thức liên lạc kèm theo phiên bản cấu hình bảo mật, ví dụ như một chuỗi văn bản ghép vô cùng đồ sộ mang tên Giao thức của tôi kết hợp đường cong hai trăm năm mươi lăm mười chín kết hợp thuật toán băm năm trăm mười hai kết hợp Kyber một nghìn không trăm hai mươi tư bên trong Giao thức trao đổi khóa ba chiều mở rộng hậu lượng tử; sự định danh rạch ròi đến mức cực đoan này đảm bảo một cách chắc chắn tuyệt đối rằng những chiếc khóa được hệ thống kiến tạo ra để phục vụ độc quyền cho ứng dụng Giao thức của tôi sẽ vĩnh viễn không bao giờ có thể bị nhầm lẫn, đánh tráo hay sử dụng chồng chéo cho bất kỳ một phần mềm ứng dụng hay một bộ cấu hình bảo mật nào khác đang cùng tồn tại trên thiết bị.

Tuy nhiên, dù sở hữu sức mạnh mở rộng dữ liệu to lớn đến đâu, bước vận hành này vẫn luôn luôn bị ràng buộc và khống chế bởi một giới hạn toán học vật lý tối đa về mặt chiều dài kích thước đầu ra, cụ thể là nó chỉ được phép sinh ra một khối lượng dữ liệu có kích thước không vượt quá hai trăm năm mươi lăm lần độ dài đầu ra của thuật toán hàm băm cơ sở – một con số tương đương với tám ngàn một trăm sáu mươi byte nếu sử dụng Thuật toán băm an toàn phiên bản hai trăm năm mươi sáu bit, và phình to lên thành mười sáu ngàn ba trăm hai mươi byte nếu hệ thống quyết định vận hành trên nền tảng Thuật toán băm an toàn phiên bản năm trăm mười hai bit.

Mặc dù trong bối cảnh thực tiễn triển khai vận hành của đại đa số các hệ thống siêu ứng dụng viễn thông tối tân hiện đại, bao gồm cả hệ sinh thái khổng lồ của kiến trúc Signal Protocol, các kỹ sư phần mềm hoàn toàn chưa bao giờ phải sử dụng hay khai thác đến điểm giới hạn dung lượng khổng lồ này, bởi vì các giao thức đàm phán thông thường rốt cuộc cũng chỉ yêu cầu hệ thống phải trích xuất ra một vài chục hoặc nhiều nhất là vài trăm byte dữ liệu khóa để phục vụ cho các khối hàm mã hóa cơ sở; thế nhưng sự tồn tại của điểm giới hạn ranh giới toán học này vẫn luôn luôn là một thông số kỹ thuật cốt lõi cần phải được ghi nhớ cẩn trọng.

Việc giới hạn số vòng lặp tối đa này không phải là một khiếm khuyết của hệ thống, mà nó là một biện pháp thiết kế phòng vệ chủ động nhằm mục đích đảm bảo tính toàn vẹn của thuật toán Mã xác thực thông điệp dựa trên hàm băm, ngăn chặn triệt để mọi rủi ro về việc suy giảm mức độ entropy và bảo vệ hệ thống khỏi những phương pháp phân tích tìm kiếm chu kỳ lặp nếu như thuật toán bị ép buộc phải sinh ra một lượng dữ liệu giả ngẫu nhiên vô hạn.

### Mối liên hệ giữa Extract và Expand

Bản thể hoàn chỉnh và toàn diện nhất của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm rốt cuộc chính là một sự tổ hợp và ghép nối tuần tự vô cùng hoàn mỹ của cả hai bước vận hành độc lập vừa được phân tích ở trên. Nguyên nhân học thuật cốt lõi giải thích lý do tại sao các nhà khoa học kiến trúc sư lại quyết định phải chia cắt và tách rời hai tiến trình này thành hai khối hàm hoạt động hoàn toàn độc lập thay vì cố gắng gộp chung chúng lại thành một cỗ máy tính toán duy nhất nguyên khối chính là nhằm mục đích hướng tới một sự linh hoạt tối đa trong nghệ thuật thiết kế hệ thống phần mềm bảo mật.

Trong vô số những kịch bản ứng dụng mạng viễn thông thực tiễn, việc hệ thống ứng dụng cần phải sử dụng cùng một dải Khóa giả ngẫu nhiên hạt giống để kiến tạo và sinh ra hàng loạt các tập hợp khối Vật liệu khóa đầu ra với vô số những chuỗi thông tin ngữ cảnh hoàn toàn khác biệt nhau là một yêu cầu thường xuyên xảy ra; trong những bối cảnh đó, việc phần mềm chỉ cần khởi chạy bước trích xuất dữ liệu đúng một lần duy nhất để tạo ra hạt giống gốc, sau đó liên tục khởi chạy bước mở rộng dữ liệu vô số lần bằng cách tái sử dụng lại cái dải Khóa giả ngẫu nhiên gốc đó sẽ mang lại một mức độ hiệu quả tối ưu hóa vượt bậc về mặt hiệu năng tiêu thụ xung nhịp vi xử lý so với việc phải ngốc nghếch chạy lại toàn bộ một quy trình Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đầy đủ đồ sộ cho mỗi một lần hệ thống cần trích xuất khóa mới.

Ở một số kịch bản triển khai hệ thống chuyên biệt khác – ví dụ điển hình nhất là việc ứng dụng cỗ máy tăng cường khóa đối xứng bên trong cấu trúc của Giao thức bánh cóc kép – khi mà bản thân khối lượng Vật liệu khóa đầu vào vốn dĩ đã là một chiếc khóa bí mật đạt mức độ ngẫu nhiên lý tưởng với chiều dài chuẩn mực ba mươi hai byte và hoàn toàn không cần phải trải qua bước thanh lọc trích xuất dữ liệu nữa; thì phần mềm lúc này sẽ chỉ cần thực thi gọi trực tiếp bước mở rộng dữ liệu lên trên khối Vật liệu khóa đầu vào đó, coi nó như một dải Khóa giả ngẫu nhiên chuẩn mực, qua đó giúp tiết kiệm một cách triệt để tài nguyên tính toán của thiết bị di động mà không hề làm suy giảm đi bất kỳ một tiêu chuẩn an toàn bảo mật nào đã đề ra.

Nguyên lý thiết kế cốt lõi mang tên Trích xuất rồi mới Mở rộng này hoàn toàn không đơn thuần chỉ là một thủ thuật tối ưu hóa mã lệnh phần mềm, mà nó còn là một tấm gương phản chiếu vô cùng rõ nét triết lý tư duy thiết kế kiến trúc phân bổ trách nhiệm cực kỳ chính xác và rạch ròi trong ngành khoa học mật mã đương đại.

Bước trích xuất dữ liệu được giao phó cho một trọng trách duy nhất là phải xử lý và đối phó với mọi sự bất định, không đồng đều và nhiễu loạn của các nguồn khối lượng dữ liệu đầu vào, từ đó nỗ lực thanh lọc và kiến tạo nên một nền tảng cơ sở dữ liệu ngẫu nhiên chuẩn hóa tuyệt đối; trong khi đó, bước mở rộng dữ liệu lại vinh dự được kế thừa toàn bộ cái nền tảng cơ sở vững chắc đó để chuyên tâm vào việc khai thác, nhân bản và kiến tạo ra một khối lượng vật liệu khóa khổng lồ đáp ứng mọi nhu cầu tùy ý của phần mềm kết hợp với các cơ chế phân tách miền an toàn.

Mỗi một bước vận hành trong quy trình này đều trực tiếp đối mặt và giải quyết một bài toán mật mã học hoàn toàn khác biệt nhau, và chính nhờ vào sự tách bạch rạch ròi đó, hệ thống hoàn toàn có khả năng cho phép các kỹ sư lập trình có thể tự do tháo gỡ và thay thế một cách hoàn toàn độc lập bất kỳ một bước nào nếu như phát sinh nhu cầu kiến trúc mới – ví dụ như việc họ hoàn toàn có thể thay thế bước trích xuất bằng một cấu trúc hàm trích xuất entropy thế hệ mới tinh vi hơn, nhưng vẫn tiếp tục giữ nguyên và tái sử dụng lại bước mở rộng dữ liệu cũ, miễn là khối lượng dữ liệu đầu ra của bước trích xuất mới đó vẫn cam đoan thỏa mãn và duy trì được toàn bộ các tính chất toán học nền tảng bắt buộc của một dải Khóa giả ngẫu nhiên.

Sự uyển chuyển và linh hoạt về mặt kiến trúc module này đã biến hệ thống thuật toán hàm dẫn xuất trở thành một bộ khung xương sống vô cùng vững chãi, đủ sức để thích ứng, tiến hóa và tồn tại bền bỉ cùng với thời gian trước mọi sự thay đổi chóng mặt của các tiêu chuẩn bảo mật trong tương lai.

## HKDF trong các giao thức nhắn tin

Khi bước ra khỏi những trang giấy lý thuyết mô hình toán học hàn lâm và trực tiếp đi vào môi trường vận hành thực tiễn của kiến trúc hệ sinh thái Signal Protocol khổng lồ, Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đã kiêu hãnh khẳng định được vị thế độc tôn của mình thông qua việc được hệ thống tin tưởng sử dụng tại ba điểm nút giao thoa chiến lược hoàn toàn khác biệt nhau, tương ứng với ba bộ cấu hình thông số kỹ thuật được tinh chỉnh một cách cực kỳ chuyên biệt.

Sự hiện diện mang tính chất bao trùm và xuyên suốt này hoàn toàn không phải là một sự áp đặt công nghệ rập khuôn máy móc, mà nó là sự phản chiếu vô cùng chân thực và sinh động những bài toán dẫn xuất khóa hoàn toàn khác biệt nhau đang tồn tại khách quan trong từng ngữ cảnh giao thức mạng cụ thể.

Từ quá trình nhào nặn các dải khóa ban đầu bên trong Giao thức trao đổi khóa ba chiều mở rộng, tiến trình thiết lập liên lạc kháng lượng tử bên trong Giao thức trao đổi khóa ba chiều mở rộng hậu lượng tử, cho đến cơ chế xoay vòng sinh khóa liên tục không ngừng nghỉ của Giao thức bánh cóc kép; ở mỗi một mặt trận, hàm dẫn xuất khóa đều thể hiện một sự thích ứng và biến hóa kiến trúc vô cùng linh hoạt nhằm mục đích tối thượng là cung cấp một lớp rào chắn an ninh mạng lưới vững chãi, toàn diện và tuyệt đối không bao giờ tồn tại bất kỳ một điểm mù hay lỗ hổng khai thác nào.

### Vai trò của HKDF trong X3DH và PQXDH

Bên trong không gian cấu trúc của Giao thức trao đổi khóa ba chiều mở rộng, hàm dẫn xuất khóa đã được các nhà kiến trúc sư định nghĩa một cách vô cùng nghiêm ngặt là một khối lượng dữ liệu đầu ra sở hữu kích thước chuẩn xác ba mươi hai byte của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm, đi kèm với một bộ thông số cấu hình hệ thống mang tính chất đặc thù chuyên biệt.

Khối Vật liệu khóa đầu vào cung cấp cho hàm được thiết lập là một sự kết hợp nối liền giữa một dải hằng số đặc biệt mang tên F và toàn bộ khối lượng chuỗi vật liệu bí mật khổng lồ bao gồm bốn giá trị đàm phán nối tiếp nhau là thuật toán Diffie – Hellman thứ nhất, thuật toán Diffie – Hellman thứ hai, thuật toán Diffie – Hellman thứ ba và thuật toán Diffie – Hellman thứ tư.

Trong phương trình kết nối này, dải hằng số F đóng vai trò như một bức tường lửa ngăn cách: Nó là một chuỗi bao gồm ba mươi hai byte mang giá trị thập lục phân F F nếu hệ thống vận hành trên đường cong hai trăm năm mươi lăm mười chín, hoặc phình to thành năm mươi bảy byte mang giá trị thập lục phân F F nếu như hệ thống đang chạy trên đường cong bốn trăm bốn mươi tám; và nhiệm vụ thiêng liêng duy nhất của cái chuỗi tiền tố F này là nhằm mục đích thiết lập nên một sự phân tách miền vững chắc đối với thuật toán [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa) đường cong mở rộng, cam đoan một cách chắc chắn tuyệt đối rằng những khối byte dữ liệu đầu tiên của Vật liệu khóa đầu vào sẽ vĩnh viễn không bao giờ có thể bị hệ thống nhận diện nhầm lẫn thành một dạng mã hóa hợp lệ của một con số vô hướng hay một điểm tọa độ bất kỳ nào đó nằm trên không gian đường cong đại số, qua đó đập tan hoàn toàn mọi rủi ro về khả năng xảy ra sự nhầm lẫn chéo dữ liệu giữa các luồng thông tin đầu vào của hệ thống dẫn xuất và các biến số vật liệu mật mã khác đang cùng tồn tại lưu thông bên trong luồng giao thức truyền tải.

Quyết định lựa chọn sử dụng một chuỗi tham số muối bao gồm toàn bộ các giá trị số không của đội ngũ kỹ sư hệ thống hoàn toàn không phải là một sự lười biếng hay vô tình, mà đó là một sự lựa chọn có chủ đích và đã trải qua vô số các vòng thẩm định phân tích lý thuyết vô cùng khắt khe từ phía cộng đồng học thuật.

RFC 5869 quy định giá trị mặc định khi không cung cấp salt. Điều đó không có nghĩa mọi giao thức nên bỏ qua tham số này. Khi triển khai một giao thức đã có đặc tả, hai bên phải tuân theo cùng quy định về salt.

Khối lượng dữ liệu đầu ra sinh ra từ phép tính toán đường cong hai trăm năm mươi lăm mười chín luôn luôn mang trong mình một khối lượng hỗn loạn vô cùng lớn, đạt xấp xỉ khoảng hai trăm năm mươi bit entropy tinh khiết (trên tổng số hai trăm năm mươi sáu bit chiều dài vật lý, bởi vì một số bit đặc thù đã bị ràng buộc bởi cơ chế cắt gọt thông số), một con số hoàn toàn thừa thãi và dư sức để đảm bảo cho bước trích xuất dữ liệu có thể vận hành một cách cực kỳ hiệu quả và trơn tru ngay cả khi nó bị ép buộc phải kết hợp làm việc với một dải muối mang giá trị toàn số không.

Mặc dù dưới góc độ lý thuyết hàn lâm thuần túy, việc ứng dụng một chuỗi tham số muối ngẫu nhiên động học hoàn toàn có khả năng giúp hệ thống cải thiện và nâng cao mức độ bảo mật tổng thể lên một tầm cao mới, thế nhưng sự đánh đổi đó lại yêu cầu thiết bị phần cứng của cả hai bên tham gia giao tiếp phải thiết lập thêm các bước truyền tải để đồng bộ hóa giá trị muối trên không gian mạng – một sự gia tăng độ phức tạp cồng kềnh cho toàn bộ quy trình thiết lập giao thức viễn thông mà Giao thức trao đổi khóa ba chiều mở rộng hoàn toàn không hề muốn phải đánh đổi và gánh chịu.

image: https://nhavan.org/anh/van/mat-ma-hoc-60.jpg

Trong khi đó, tham số chuỗi thông tin ngữ cảnh – bản chất là một chuỗi văn bản ký tự trao đổi thông tin chuẩn Hoa Kỳ đóng vai trò định danh cho hệ thống ứng dụng – lại gánh vác trên vai trọng trách thiết lập nên sự phân tách miền an ninh ngay tại tầng giao diện phần mềm ứng dụng.

Đặc biệt khi hệ thống tiến hành nâng cấp và tích hợp vào bên trong Giao thức trao đổi khóa ba chiều mở rộng hậu lượng tử, chuỗi thông tin ngữ cảnh này đã được các chuyên gia kiến trúc sư cố tình thiết kế mở rộng phình to ra trở thành một chuỗi ghép nối đồ sộ bao gồm tới bốn thành tố tham số hoàn toàn độc lập, được phân định cách ly với nhau một cách rõ ràng rành mạch bởi các dấu gạch dưới, ví dụ như Giao thức của tôi kết hợp đường cong hai trăm năm mươi lăm mười chín kết hợp thuật toán băm năm trăm mười hai kết hợp Kyber một nghìn không trăm hai mươi tư.

Sự mở rộng phình to và chi tiết hóa đến mức cực đoan của chuỗi thông tin ngữ cảnh này không đơn thuần chỉ là để định danh tên gọi của phần mềm ứng dụng bề nổi, mà nó còn nhằm mục đích định danh và khóa chặt toàn bộ cấu hình mật mã học nền tảng đang được hệ thống sử dụng tại thời điểm đó, cam đoan một cách đanh thép rằng dải Khóa phiên bí mật chung của hệ thống Giao thức hậu lượng tử có kết hợp nền tảng kiến trúc mạng lưới module Kyber phiên bản một nghìn không trăm hai mươi tư sẽ vĩnh viễn không bao giờ có thể bị hệ thống hay tin tặc nhầm lẫn, đánh tráo hoặc tái sử dụng cho dải Khóa phiên bí mật chung của hệ thống Giao thức trao đổi khóa ba chiều mở rộng thuần túy cổ điển, dẫu cho cả hai luồng đàm phán đó đều được khởi tạo xuất phát từ cùng một phần mềm ứng dụng, bởi cùng một thực thể người dùng mạng và sử dụng chung một bộ cặp khóa định danh vật lý giống hệt nhau y đúc trên không gian mạng.

### Vai trò trung tâm trong Giao thức bánh cóc kép và quá trình cập nhật chuỗi gốc

Bên trong hệ sinh thái phức tạp của Giao thức bánh cóc kép, Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đã được phân tách và triển khai tại hai điểm nút vận hành hoàn toàn khác biệt nhau, đi kèm với hai mục tiêu ứng dụng chuyên biệt, phản ánh một cách chân thực cấu trúc hai tầng lồng ghép tinh xảo của cơ chế bánh cóc xoay kép khép kín.

Điểm nút thứ nhất là sự xuất hiện của khối hàm cỗ máy tăng cường thuật toán Diffie – Hellman, được hệ thống triệu hồi và sử dụng chuyên biệt nhằm mục đích liên tục tính toán cập nhật làm mới lại dải khóa chuỗi gốc nền tảng.

Các tham số đầu vào cung cấp cho cỗ máy toán học này bao gồm dải khóa gốc hiện tại và khối kết quả đầu ra vô cùng mới mẻ vừa thu được từ phép toán Diffie – Hellman mới nhất; khối lượng dữ liệu đầu ra kết xuất từ hàm này sẽ là một cặp hệ thống khóa bao gồm một chiếc khóa gốc hoàn toàn mới toanh sở hữu kích thước ba mươi hai byte, đi kèm với một chiếc khóa chuỗi tin nhắn cũng mới toanh mang cùng một kích thước ba mươi hai byte.

Cấu hình hệ thống được giới chuyên gia khuyến nghị mạnh mẽ nhất cho khâu này là việc áp dụng toàn vẹn Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm kết hợp với Thuật toán băm an toàn phiên bản hai trăm năm mươi sáu bit hoặc năm trăm mười hai bit, trong đó dải khóa gốc hiện tại sẽ trực tiếp đóng vai trò làm tham số muối, khối kết quả đầu ra của phép toán Diffie – Hellman mới sẽ đóng vai trò làm Vật liệu khóa đầu vào, và một chuỗi byte dữ liệu quy định cụ thể của phần mềm sẽ được dùng làm chuỗi thông tin ngữ cảnh.

Lưu ý cực kỳ quan trọng về mặt kiến trúc thiết kế: Tại khâu này, tham số muối được sử dụng chính là dải khóa gốc hiện tại chứ hoàn toàn không phải là một chuỗi toàn số không như cấu hình bên trong Giao thức trao đổi khóa ba chiều mở rộng; nguyên nhân học thuật sâu xa là do khối kết quả đầu ra của phép toán Diffie – Hellman đơn thuần chỉ sở hữu một đường cong phân phối xác suất chưa hoàn toàn đồng đều và chỉ mang trong mình khoảng hai trăm năm mươi hai bit entropy hỗn loạn, do vậy việc hệ thống ứng dụng chính chiếc khóa gốc vốn dĩ đã được chuẩn hóa ngẫu nhiên cực tốt từ trước để làm tham số muối sẽ giúp cho bước trích xuất dữ liệu có thể vận hành đạt được một mức độ hiệu quả tối đa, đồng thời đảm bảo chắc chắn rằng khối lượng đầu ra cuối cùng sẽ mang tính chất kế thừa phụ thuộc vào cả bề dày lịch sử của các bước bánh cóc xoay trong quá khứ (thông qua khóa gốc) lẫn lượng entropy mới mẻ hiện tại (thông qua kết quả Diffie – Hellman).

Điểm nút thứ hai đánh dấu sự góp mặt của thuật toán là sự xuất hiện của khối hàm cỗ máy tăng cường khóa đối xứng, được hệ thống phần mềm chuyên dùng để kiến tạo và sản sinh ra các cặp khóa liên tiếp bao gồm khóa chuỗi mới và khóa tin nhắn mã hóa từ chính dải khóa chuỗi hiện tại đang được sử dụng. Khác biệt hoàn toàn so với người anh em cỗ máy tăng cường thuật toán Diffie – Hellman của mình, khối hàm này hoàn toàn không hề có sự tham gia góp mặt của bất kỳ một khối lượng Vật liệu khóa đầu vào mang tính chất tùy ý hay hỗn loạn nào, mà nó chỉ nhận vào duy nhất dải khóa chuỗi hiện tại, vốn dĩ bản thân nó đã là một khối giá trị ngẫu nhiên tuyệt đối chuẩn hóa và sở hữu một chiều dài kích thước chuẩn mực ba mươi hai byte.

Chính vì đặc tính dữ liệu đầu vào quá đỗi hoàn hảo này, cấu hình hệ thống được khuyến nghị sử dụng chỉ là một thuật toán Mã xác thực thông điệp dựa trên hàm băm đơn giản thuần túy – hoàn toàn không còn bất kỳ một sự cần thiết nào để phải chạy qua bước trích xuất dữ liệu đồ sộ của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đầy đủ nữa.

Về mặt chi tiết kỹ thuật triển khai, chiếc khóa tin nhắn mã hóa mới sẽ được hệ thống tính toán sinh ra bằng cách đưa dải khóa chuỗi chạy qua Mã xác thực thông điệp dựa trên hàm băm kết hợp với Thuật toán băm an toàn hai trăm năm mươi sáu bit cùng với một hằng số byte mang giá trị thập lục phân không một; trong khi đó chiếc khóa chuỗi mới tiếp theo sẽ được sinh ra thông qua một phương trình tương tự nhưng sử dụng hằng số byte mang giá trị thập lục phân không hai; sự hiện diện của hai hằng số byte khác biệt này chính là những hạt nhân đóng vai trò thực thi cơ chế phân tách miền độc lập một cách hoàn mỹ.

Sự tinh giản cấu hình này thực chất chính là hình thái của bước mở rộng dữ liệu bên trong Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm khi đã bị lược bỏ đi bước trích xuất, mang lại một hiệu suất tốc độ xử lý nhanh hơn vô cùng nhiều cho bài toán mã hóa tin nhắn cục bộ cực kỳ đặc thù này.

Sự kết hợp và đan xen hài hòa giữa hai mô hình cấu hình thiết kế – một bên là Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đầy đủ toàn vẹn dành cho việc cập nhật chuỗi gốc, và một bên là thuật toán Mã xác thực thông điệp dựa trên hàm băm tinh giản đơn thuần dành cho chuỗi đối xứng – đã phản ánh một cách vô cùng sâu sắc sự thấu hiểu về bản chất của những bài toán dẫn xuất khóa hoàn toàn khác biệt nhau đang cùng tồn tại bên trong hệ thống: Chuỗi gốc nền tảng bắt buộc phải có khả năng xử lý, tiêu hóa và chuẩn hóa các nguồn dữ liệu đầu vào đến từ môi trường bên ngoài mạng (như khối kết quả đầu ra Diffie – Hellman) vốn có khả năng không hề đồng đều về mặt phân bố xác suất; trong khi đó, chuỗi đối xứng nội bộ lại chỉ cần tập trung xử lý và thao tác xoay vòng trên các trạng thái tài nguyên nội bộ vốn dĩ đã được hệ thống chuẩn hóa ngẫu nhiên một cách cực kỳ tốt từ trước đó.

Việc người kỹ sư phần mềm biết cách lựa chọn và ứng dụng đúng đắn một công cụ toán học mật mã sao cho phù hợp nhất với tính chất đặc thù của từng bài toán cụ thể chính là một nguyên tắc tư duy thiết kế phần mềm kinh điển tuyệt vời, không chỉ giúp hệ thống mạng lưới viễn thông đạt được một sự tối ưu hóa vượt bậc về mặt hiệu năng tiêu thụ phần cứng mà còn góp phần mang lại một sự rõ ràng, mạch lạc và trong sáng tuyệt đối cho toàn bộ bản đặc tả kiến trúc cấu trúc mã nguồn của giao thức, giúp cho quá trình kiểm thử an ninh sau này trở nên vô cùng thuận lợi.

### Dẫn xuất khóa và bảo mật chuyển tiếp

Vai trò trọng yếu của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm bên trong hệ sinh thái phần mềm viễn thông hoàn toàn không chỉ dừng lại bó hẹp ở việc biến đổi định dạng các chuỗi byte dữ liệu khô khan – mà thực chất nó chính là thành phần cốt lõi linh hồn, là cỗ máy bơm máu để nuôi dưỡng và duy trì sự sống cho hai đặc tính an ninh mạng vĩ đại nhất của nhân loại: Tính chất bảo mật chuyển tiếp chiều dài thời gian và khả năng phục hồi an toàn sau xâm phạm hệ thống bên trong Giao thức bánh cóc kép.

Tính chất bảo mật chuyển tiếp thời gian đặt ra một yêu cầu phòng ngự vô cùng khắc nghiệt rằng: Ngay cả khi một hệ thống tin tặc đã may mắn bẻ khóa và nắm giữ được trạng thái khóa của hệ thống ở thời điểm hiện tại, thì chúng vẫn hoàn toàn phải chịu bó tay bất lực và vĩnh viễn không bao giờ có thể tính toán ngược trở lại để tìm ra được các dải khóa tin nhắn mã hóa đã từng được hệ thống tạo ra và sử dụng trong các chu kỳ quá khứ.

Sự đảm bảo an ninh tuyệt đối này hoàn toàn được xây dựng và dựa dẫm vào đặc tính toán học hàm một chiều không thể đảo ngược của thuật toán Mã xác thực thông điệp dựa trên hàm băm: Việc một kẻ tấn công biết được giá trị đầu ra của chiếc khóa tin nhắn kết hợp với hằng số không một và chiếc khóa chuỗi mới kết hợp với hằng số không hai rốt cuộc cũng hoàn toàn không thể nào giúp chúng có thể tính toán nghịch đảo ngược trở lại để tìm ra được cái dải khóa chuỗi gốc ban đầu, trừ phi chúng sở hữu khả năng giải quyết thành công bài toán nghịch đảo Hàm giả ngẫu nhiên – một bài toán đại số học trừu tượng được toàn bộ giới khoa học thế giới giả định và công nhận là hoàn toàn bất khả thi dựa trên các định nghĩa tiêu chuẩn về Hàm giả ngẫu nhiên.

Nhờ vào cơ chế bức tường lửa một chiều này, ngay cả khi một tên tin tặc chuyên nghiệp chiếm đoạt được thành công dải khóa chuỗi tại một cột mốc thời điểm t bất kỳ nào đó, thì chúng cũng sẽ vĩnh viễn không bao giờ có thể tính toán lại được dải khóa chuỗi ở thời điểm t trừ một, hay bất kỳ một chiếc khóa tin nhắn mã hóa nào đã từng được xuất xưởng ra đời trước cái khoảnh khắc thời gian định mệnh t đó.

image: https://nhavan.org/anh/van/mat-ma-hoc-61.jpg

Song hành cùng với khả năng bảo vệ quá khứ, tính năng khả năng phục hồi an toàn sau xâm phạm hệ thống – một đặc tính phòng ngự cực kỳ độc đáo và xuất chúng chỉ có mặt bên trong kiến trúc của Giao thức bánh cóc kép – lại bắt nguồn trực tiếp từ chính cái phương thức mà Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm sử dụng để tiếp nhận, kết hợp và nhào nặn các khối kết quả đầu ra Diffie – Hellman mới mẻ vào bên trong cấu trúc của dải chuỗi gốc nền tảng.

Ngay sau khi mỗi một chu kỳ bước tăng cường thuật toán Diffie – Hellman được hệ thống thực thi hoàn tất, cỗ máy tăng cường khóa gốc sẽ lập tức hoạt động kiến tạo ra một chiếc khóa gốc hoàn toàn mới toanh từ hai nguồn nguyên liệu đầu vào thiết yếu: Dải khóa gốc cũ đóng vai trò là trạng thái lịch sử, và khối lượng kết quả đầu ra Diffie – Hellman đóng vai trò là một luồng sinh khí entropy hỗn loạn hoàn toàn mới mẻ vừa được bơm vào.

Trong một kịch bản hệ thống bị tin tặc tấn công bẻ khóa, ngay cả khi kẻ thù đã nắm rõ mồn một giá trị của dải khóa gốc tại cột mốc thời điểm t, nhưng nếu như chúng không thể nào đánh cắp và biết được chiếc khóa riêng tư Diffie – Hellman hoàn toàn mới của thiết bị phần cứng (bởi vì chiếc khóa mới này chỉ vừa mới được hệ thống tự động sinh ra ngay sau cái khoảnh khắc thiết bị bị xâm phạm đó), thì chúng sẽ lập tức bị chặn đứng và hoàn toàn không thể nào tính toán ra được khối kết quả đầu ra Diffie – Hellman mới, và hệ quả tất yếu kéo theo là chúng sẽ vĩnh viễn không bao giờ có thể tính toán hay đoán định ra được giá trị của dải khóa gốc mới tiếp theo.

Đây chính là một cơ chế tự chữa lành vết thương hệ thống vô cùng diệu kỳ: Luồng sinh khí entropy hoàn toàn mới mẻ sinh ra từ bước thực thi thuật toán Diffie – Hellman, một khi được hệ thống phần mềm trộn lẫn và hòa quyện vào bên trong cấu trúc của dải chuỗi gốc thông qua cỗ máy Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm, sẽ lập tức biến toàn bộ trạng thái an ninh của hệ thống trong tương lai trở thành một bức màn bí ẩn vô định và hoàn toàn không thể nào bị hệ thống máy tính của tin tặc dự đoán hay dò xét được từ những dữ liệu trạng thái mà chúng đã từng biết hay đánh cắp được trong quá khứ.

Để có thể thấu hiểu trọn vẹn sự vĩ đại của cơ chế phòng thủ này, chúng ta cần phải đối chiếu nó với một mô hình năng lực đối thủ tấn công cực kỳ mạnh mẽ, nơi mà kẻ thù được giả định là sở hữu một nguồn tài nguyên sức mạnh tính toán siêu việt và hoàn toàn không hề bị giới hạn bởi năng lực điện toán điện tử truyền thống.

Mặc dù kẻ tấn công có thể ghi lại toàn bộ mọi gói tin truyền tải trên mạng và biết được tất cả trạng thái trước khi bị lộ, đặc tính hàm một chiều của Hàm giả ngẫu nhiên vẫn sừng sững như một ngọn núi không thể vượt qua; ngay cả khi chúng có sử dụng những hệ thống siêu máy tính phân tích mạnh nhất (nhưng chưa đạt đến cấp độ lượng tử phá vỡ cơ sở hàm băm), việc đảo ngược quá trình mã hóa để tìm lại các khóa cũ hay đoán trước khóa mới từ một tập hợp dữ liệu không đầy đủ vẫn là một bài toán vượt quá giới hạn lý thuyết thông tin.

## Phân tách mục đích sử dụng khóa

Cơ chế phân tách miền mật mã đóng vai trò như một bức tường lửa nội bộ vô hình nhưng lại có sức mạnh phòng ngự sinh tử, cam đoan một cách chắc chắn rằng việc hệ thống phần mềm tái sử dụng cùng một khối lượng vật liệu khóa ban đầu để phục vụ cho vô số các ngữ cảnh ứng dụng hoàn toàn khác biệt nhau sẽ luôn luôn sản sinh ra những thế hệ khóa con hoàn toàn độc lập và cách ly tuyệt đối với nhau về mặt phân tích toán học.

Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm đã xuất sắc hiện thực hóa và triển khai cơ chế phân tách miền này một cách vô cùng uyển chuyển thông qua sự hỗ trợ đắc lực của tham số chuỗi thông tin ngữ cảnh, và trên cái nền tảng cơ sở vững chãi đó, kiến trúc tổng thể của Signal Protocol đã mạnh tay xây dựng nên một hệ thống mạng lưới phân tách miền hoạt động theo mô hình đa tầng nhiều lớp vô cùng phức tạp và an toàn.

Việc đi sâu vào phân tích sự cần thiết mang tính chất bắt buộc của hệ thống cơ chế phân tách miền này, cùng với việc mổ xẻ những sai lầm ngớ ngẩn phổ biến thường xuyên xảy ra trong quá trình các lập trình viên thực hiện công tác mã hóa viết mã nguồn, sẽ giúp chúng ta trang bị thêm một lăng kính đánh giá sắc bén, từ đó vạch trần và thấu hiểu rõ ràng tại sao ngay cả những thuật toán mật mã học sở hữu nền tảng toán học đúng đắn và chuẩn mực nhất trên thế giới vẫn hoàn toàn có thể trở nên vô dụng và sụp đổ thảm hại nếu như chúng không được triển khai thực thi một cách nghiêm ngặt, tuân thủ tuyệt đối theo đúng các quy chuẩn kiến trúc bảo mật đã được thiết kế.

### Khi nào cần dùng ngữ cảnh khác nhau?

Việc thiết lập cơ chế phân tách miền mật mã học hoàn toàn không phải là một bước thao tác tối ưu hóa phần mềm mang tính chất tùy chọn hay là một tính năng bổ sung phụ trợ có cũng được mà không có cũng chẳng sao – nó thực chất là một yêu cầu kỹ thuật bảo vệ an ninh mang tính chất bắt buộc, sống còn và không thể thương lượng bên trong cấu trúc của bất kỳ một hệ thống ứng dụng phần mềm viễn thông nào có nhu cầu sử dụng cùng một nguồn tài nguyên vật liệu khóa duy nhất để phục vụ cho nhiều mục đích mã hóa hoàn toàn khác biệt nhau.

Hậu quả tàn khốc của việc hệ thống lơ là thiếu vắng đi cơ chế phân tách miền này có thể diễn biến vô cùng nghiêm trọng đến mức làm sụp đổ và phá vỡ hoàn toàn mọi lớp hàng rào bảo mật an ninh của toàn bộ hệ thống mạng lưới thông tin. Chúng ta hãy cùng nhau xem xét và phân tích mổ xẻ một tình huống kịch bản tấn công thực tế vô cùng cụ thể: Giả sử như có một hệ thống ứng dụng mạng bất cẩn quyết định sử dụng cùng chung một dải Khóa phiên bí mật chung vừa để làm nhiệm vụ mã hóa nội dung tin nhắn thông qua thuật toán mã hóa xác thực kèm dữ liệu bổ sung, lại vừa đồng thời sử dụng chính dải khóa đó để tạo ra các chiếc khóa xác thực Mã xác thực thông điệp dựa trên hàm băm, và tệ hại hơn cả là cả hai tiến trình tạo khóa này đều được hệ thống ép buộc chạy qua Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm với cùng chung một chuỗi thông tin ngữ cảnh y hệt nhau.

Trong kịch bản ngớ ngẩn này, một kẻ tấn công chuyên nghiệp có năng lực và quyền kiểm soát tùy ý lựa chọn nội dung của các đoạn bản rõ tin nhắn hoàn toàn có khả năng nhào nặn và gửi đi những khối lượng tin nhắn mang cấu trúc đặc biệt được thiết kế tinh vi nhằm mục đích khai thác triệt để sự tương quan toán học giống hệt nhau giữa khối lượng dữ liệu đầu ra của hàm dẫn xuất dành cho việc mã hóa và khối lượng dữ liệu đầu ra dành cho việc xác thực – từ đó chúng có thể dễ dàng sử dụng phép nội suy để suy luận và đánh cắp thành công hàng loạt các thông tin nhạy cảm vô giá liên quan đến chính dải Khóa phiên bí mật chung ban đầu.

Tuy nhiên, nếu như hai khối lượng dữ liệu đầu ra đó được hệ thống thiết lập để hoạt động hoàn toàn độc lập và cách ly toán học với nhau (nhờ vào việc sử dụng các chuỗi thông tin ngữ cảnh hoàn toàn khác biệt), thì cuộc tấn công suy diễn tinh vi này sẽ lập tức bị đập tan và thất bại thảm hại ngay từ vòng gửi xe.

Đây hoàn toàn không phải là một viễn cảnh tấn công giả thuyết viễn vông trên giấy, mà thực tế lịch sử ngành công nghệ thông tin đã ghi nhận vô số những bộ thư viện mật mã phần mềm từng dính phải những lỗ hổng khai thác thực tế cực kỳ nghiêm trọng chỉ vì sự thiếu hiểu biết và bỏ quên không áp dụng nguyên tắc phân tách miền cách ly giữa hai tiến trình mã hóa bảo mật và xác thực thông điệp.

Trong bức tranh toàn cảnh bối cảnh kiến trúc của Signal Protocol, yêu cầu về việc phân tách miền dữ liệu trở nên cực kỳ cấp thiết và cần phải được hệ thống áp dụng thực thi rải rác ở vô số các cấp độ vòng lặp khác nhau. Ngay tại vị trí cấp độ nền tảng giao thức viễn thông cơ sở, dải Khóa phiên bí mật chung do Giao thức trao đổi khóa ba chiều mở rộng tự thân kiến tạo ra bắt buộc không bao giờ được phép có bất kỳ một sự nhầm lẫn hay chồng chéo nào với dải Khóa phiên bí mật chung do Giao thức trao đổi khóa ba chiều mở rộng hậu lượng tử sinh ra.

Tiến lên cấp độ phần mềm ứng dụng bề mặt, những chiếc khóa mật mã được hệ thống dày công tính toán tạo ra dành riêng cho giao thức mang tên Signal Protocol vĩnh viễn không bao giờ được phép xảy ra sự cố nhầm lẫn hay bị hệ thống tái sử dụng đánh tráo cho bất kỳ một phần mềm ứng dụng mạng lưới nào khác dẫu cho chúng có đang dùng chung một hệ thống bộ đặc tả kỹ thuật nền tảng giống nhau y đúc đi chăng nữa.

Lặn sâu xuống cấp độ vận hành của Giao thức bánh cóc kép, chiếc khóa chuỗi hoàn toàn mới toanh và chiếc khóa tin nhắn mã hóa được hệ thống sinh ra từ cùng chung một nguồn cội khóa chuỗi cũ bắt buộc phải sở hữu một cấu trúc độc lập cách ly với nhau một cách tuyệt đối.

Cuối cùng, ngay tại cấp độ vận hành của dải chuỗi gốc nền tảng, khối lượng dữ liệu đầu ra của cỗ máy tăng cường khóa gốc dành riêng cho luồng chuỗi tiếp nhận tin nhắn và luồng chuỗi gửi đi tin nhắn bên trong cùng chung một chu kỳ bước tăng cường thuật toán Diffie – Hellman cũng bắt buộc phải được hệ thống duy trì một trạng thái độc lập hoàn toàn với nhau.

Mỗi một cấp độ vòng lặp kiến trúc này đều đưa ra những yêu cầu đòi hỏi phải có một cơ chế phân tách miền hoạt động hoàn toàn độc lập, riêng rẽ, và Signal Protocol đã xuất sắc đứng ra giải quyết trọn vẹn tất cả mọi bài toán hóc búa thông qua sự kết hợp đan xen vô cùng tài tình giữa chuỗi thông tin ngữ cảnh, các hằng số byte dữ liệu đặc thù và những mô hình cấu hình Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm vô cùng phù hợp tương thích.

Việc không tuân thủ nghiêm ngặt nguyên lý phân tách miền này còn mở toang cánh cửa địa ngục dẫn đến hàng loạt các hình thức tấn công khai thác xuyên chéo vô cùng đáng sợ và nguy hiểm. Hình thức tấn công xuyên chéo phiên đàm thoại sẽ lập tức xảy ra khi mà hệ thống có sự tồn tại của hai phiên giao thức liên lạc mạng hoàn toàn khác biệt nhau (ví dụ điển hình như phiên đàm thoại giữa thực thể Mỹ Anh với thực thể Đan Nguyên và phiên đàm thoại giữa Mỹ Anh với kẻ tấn công Kỳ Lân) vô tình bị hệ thống tính toán tạo ra những dải khóa mật mã hoàn toàn không hề độc lập cách ly với nhau.

Nếu như chuỗi tham số thông tin ngữ cảnh bên trong hàm dẫn xuất khóa không hề chứa đựng những thông tin định danh chính xác về thân phận của các bên thực thể đang tham gia vào luồng giao tiếp, thì cả hai phiên liên lạc độc lập này hoàn toàn có nguy cơ tạo ra chung một dải Khóa phiên bí mật chung y hệt nhau nếu như chúng vô tình hay cố ý sử dụng chung một chiếc khóa tiền định trên mạng.

Cuộc tấn công xuyên chéo thuật toán lại là một hệ lụy thảm khốc khác xảy ra khi hệ thống ngây thơ sử dụng cùng chung một chiếc khóa mật mã duy nhất cho hai nền tảng thuật toán phần mềm hoàn toàn khác biệt nhau mà vốn dĩ ngay từ khâu thiết kế chúng đã không hề được trù định để có thể kết hợp hoạt động an toàn chung một môi trường.

Nguyên tắc vàng ngọc bất di bất dịch của ngành công nghiệp an ninh mạng quy định rằng mỗi khóa chỉ dùng cho một mục đích thực chất chính là một sự ứng dụng trực tiếp triết lý của cơ chế phân tách miền ngay tại tầng kiến trúc khởi tạo khóa mật mã, và Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm chính là công cụ bảo chứng tuyệt vời nhất để ép buộc toàn bộ hệ thống phải tuân thủ nghiêm ngặt nguyên lý vàng ngọc này.

### Các cấp độ phân tách miền bên trong kiến trúc tổng thể của Signal Protocol

Hệ thống kiến trúc bảo mật khổng lồ Signal Protocol đã cực kỳ khôn ngoan khi quyết định thiết lập và vận hành đồng thời ba hệ thống cơ chế phân tách miền hoàn toàn khác biệt nhau, được tổ chức sắp xếp theo một thứ tự mức độ đi từ quy mô bao quát thô sơ nhất cho đến những chi tiết tinh vi sắc sảo nhất.

Cơ chế phân tách miền hoạt động ngay tại tầng giao thức cơ sở được hệ thống phần mềm thực thi một cách vô cùng nghiêm ngặt thông qua sự hiện diện của chuỗi tiền tố F bên trong cấu trúc của khối Vật liệu khóa đầu vào, kết hợp chặt chẽ cùng với tham số chuỗi thông tin ngữ cảnh của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm.

Chuỗi tiền tố F này, bao gồm toàn bộ các byte mang giá trị thập lục phân F F, đóng vai trò như một vệ sĩ canh gác, đảm bảo một cách chắc chắn tuyệt đối rằng khối lượng dữ liệu đầu vào chuẩn bị bơm vào hàm dẫn xuất khóa sẽ vĩnh viễn không bao giờ có thể bị hệ thống nhận diện nhầm lẫn trở thành một dạng mã hóa cấu trúc hợp lệ của một điểm tọa độ hay một con số vô hướng đặc thù nào đó nằm trên không gian đường cong elliptic, qua đó tự động tạo ra một lá chắn thép đập tan hoàn toàn mọi âm mưu của các chiến dịch tấn công xuyên chéo giao thức vô cùng tinh vi xảo quyệt.

Tham số chuỗi thông tin ngữ cảnh bên trong cấu trúc của Giao thức trao đổi khóa ba chiều mở rộng đơn thuần chỉ là một chuỗi văn bản định danh tên gọi ứng dụng do chính tay người lập trình triển khai hệ thống tự do lựa chọn; thế nhưng, khi hệ thống bước sang nâng cấp ứng dụng bên trong Giao thức trao đổi khóa ba chiều mở rộng hậu lượng tử, chuỗi văn bản này đã lập tức bị hệ thống ép buộc mở rộng và phình to ra trở thành một chuỗi ghép nối đồ sộ bao gồm tới bốn thành tố tham số, được phân định ranh giới cách ly với nhau một cách cực kỳ rõ ràng rành mạch thông qua các ký tự dấu gạch dưới, trực tiếp làm nhiệm vụ mã hóa và khóa chặt toàn bộ cấu hình hệ thống mật mã học đang vận hành một cách vô cùng chi tiết.

Việc hai hệ thống phần mềm ứng dụng hoàn toàn khác biệt nhau hay thậm chí là cùng chung một ứng dụng nhưng lại sử dụng hai bộ cấu hình bảo mật hoàn toàn khác biệt nhau chắc chắn sẽ dẫn đến việc hệ thống tự động sinh ra những chuỗi thông tin ngữ cảnh khác biệt nhau, từ đó cam đoan một cách đanh thép rằng toàn bộ những dải Khóa phiên bí mật chung của chúng sẽ hoàn toàn độc lập cách ly và không bao giờ xảy ra tình trạng nhầm lẫn chồng chéo.

image: https://nhavan.org/anh/van/mat-ma-hoc-62.jpg

Cơ chế phân tách miền hoạt động ngay tại tầng Giao thức bánh cóc kép lại được hệ thống phần mềm khéo léo thực thi thông qua việc sử dụng các hằng số byte dữ liệu đặc thù nằm bên trong cấu trúc của khối hàm cỗ máy tăng cường khóa đối xứng. Việc hệ thống quyết định sử dụng hằng số byte mang giá trị thập lục phân không một dành riêng cho quá trình sinh khóa tin nhắn mã hóa và hằng số byte mang giá trị thập lục phân không hai dành riêng cho quá trình sinh khóa chuỗi mới đã cung cấp một sự đảm bảo chắc chắn tuyệt đối rằng hai khối lượng dữ liệu đầu ra của hàm Mã xác thực thông điệp dựa trên hàm băm này sẽ hoàn toàn độc lập với nhau về mặt phân tích tính toán, cho dù cả hai quá trình đó đều được khởi chạy xuất phát từ cùng chung một dải khóa chuỗi ban đầu.

Cách tiếp cận giải quyết bài toán thông qua việc sử dụng các hằng số byte có kích thước vô cùng nhỏ bé này được đánh giá là hiệu quả, thông minh và tối ưu hóa tốt hơn rất nhiều so với phương pháp sử dụng một chuỗi văn bản thông tin ngữ cảnh dài thòng lọng, bởi vì các hằng số này rốt cuộc chỉ chiếm đoạt vỏn vẹn đúng một khoảng trống byte dung lượng bên trong khối lượng dữ liệu đầu vào của hàm Mã xác thực thông điệp dựa trên hàm băm, qua đó trực tiếp giúp hệ thống cắt giảm đi một lượng lớn overhead dư thừa chi phí băng thông truyền tải không đáng có.

Bản đặc tả kỹ thuật tiêu chuẩn cũng liên tục nhấn mạnh và đưa ra những lời khuyến nghị khắt khe rằng toàn bộ các hằng số byte được sử dụng cho những mục đích ứng dụng hoàn toàn khác biệt nhau nằm trong cùng chung một hệ thống giao thức mạng bắt buộc phải là những con số không bao giờ được phép trùng lặp lại với nhau – đây chính là một điều kiện giới hạn tối thiểu và mang tính chất bắt buộc phải có để hệ thống phân tách miền có thể thực sự phát huy được hiệu lực bảo vệ an ninh của mình.

Cuối cùng, cơ chế phân tách miền hoạt động sâu nhất ngay tại tầng kiến trúc lõi của thuật toán hệ thống lại được thực thi một cách vô cùng tinh vi thông qua việc sử dụng họ hàng loạt các hàm băm khác biệt nhau bên trong bản đặc tả kỹ thuật của nền tảng thuật toán chữ ký số đường cong mở rộng: Các hàm băm từ số không cho đến số năm đều sử dụng hàng loạt các hằng số tiền tố byte hoàn toàn khác biệt nhau (trải dài từ giá trị thập lục phân F F cho đến F A) nhằm mục đích cam đoan chắc chắn rằng mỗi một lần hệ thống khởi gọi hàm băm bên trong quá trình chạy thuật toán ký kết và xác minh chữ ký điện tử đều là những phiên làm việc hoàn toàn độc lập và không liên quan gì đến nhau.

Mặc dù tính năng phân tách này hoàn toàn không phải là sự kiện diễn ra bên trong tầng vận hành của Hàm dẫn xuất khóa, nhưng nguyên lý triết học thiết kế nền tảng đứng sau nó lại hoàn toàn giống hệt và đồng nhất: Cùng chung một nguồn khối lượng dữ liệu đầu vào thô nhưng khi được hệ thống phần mềm đưa vào xử lý trong các môi trường bối cảnh ngữ cảnh ứng dụng hoàn toàn khác biệt nhau thì bắt buộc hệ thống phải cho ra đời những khối lượng dữ liệu đầu ra hoàn toàn độc lập và cách ly toán học với nhau.

Sự nhất quán xuyên suốt này chứng tỏ một tư duy bảo mật đồng bộ và chuyên nghiệp bậc nhất của những nhà thiết kế.

### Những nhầm lẫn khi triển khai HKDF

Mặc dù Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm sở hữu một bộ tài liệu đặc tả kỹ thuật vô cùng rõ ràng, minh bạch và có cấu trúc kiến trúc hết sức đơn giản dễ hiểu, thế nhưng việc các lập trình viên mắc phải những sai lầm ngớ ngẩn trong quá trình tự mình triển khai viết mã nguồn phần mềm vẫn hoàn toàn có khả năng phá vỡ mọi lớp hàng rào bảo mật hoặc trực tiếp gây ra vô số các mã lỗi hệ thống sụp đổ giao thức mạng.

Sai lầm phổ biến thứ nhất và cũng là nguyên nhân gây ra nhiều thảm họa an ninh nhất chính là việc các nhà phát triển phần mềm ngây thơ lạm dụng sử dụng các hàm băm dữ liệu thông thường để thay thế hoàn toàn cho vị trí của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm bên trong các môi trường ngữ cảnh đòi hỏi bắt buộc phải có sự hiện diện của hàm dẫn xuất khóa.

Một ví dụ vô cùng điển hình cho tư duy thiết kế sai lầm này là việc hệ thống tiến hành tính toán dải Khóa phiên bí mật chung bằng cách đưa chuỗi nối bốn giá trị Diffie – Hellman chạy trực tiếp qua Thuật toán băm an toàn phiên bản hai trăm năm mươi sáu bit thay vì phải đưa nó chạy qua một Hàm dẫn xuất khóa chuẩn mực.

Dẫu cho việc sử dụng hàm băm thông thường này có vẻ như vẫn giúp cho hệ thống phần mềm hoạt động trơn tru đúng theo kịch bản chức năng trong phần lớn các trường hợp thử nghiệm, thế nhưng nó lại hoàn toàn không thể cung cấp được bất kỳ một cơ chế phân tách miền độc lập nào, không hề có khả năng xử lý khắc phục những khiếm khuyết về mặt phân phối xác suất thống kê không đồng đều của nguồn dữ liệu đầu vào, và đáng sợ hơn cả là nó hoàn toàn không sở hữu bất kỳ một bộ hồ sơ bằng chứng bảo mật hình thức toán học nào tương đương với sức mạnh của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm.

Vô cùng nguy hiểm hơn, loại sai lầm thiết kế ngớ ngẩn này lại rất khó để có thể bị các công cụ kiểm thử tự động dò tìm lỗi thông thường phát hiện ra, bởi vì toàn bộ hệ thống phần mềm ứng dụng bề ngoài vẫn luôn luôn hoạt động báo cáo kết quả đúng đắn về mặt logic chức năng nghiệp vụ nhưng thực chất sâu thẳm bên trong nó lại đang mắc phải căn bệnh yếu sinh lý trầm trọng về mặt tiêu chuẩn an toàn bảo mật hệ thống.

Một sai lầm thiết kế phổ biến thứ hai cũng thường xuyên xuất hiện là việc các lập trình viên tùy ý bỏ qua, lơ là không sử dụng tham số chuỗi thông tin ngữ cảnh hoặc tệ hại hơn là việc họ lười biếng sử dụng chung một chuỗi thông tin ngữ cảnh y hệt nhau cho hàng loạt các mục đích ứng dụng tạo khóa hoàn toàn khác biệt nhau trên hệ thống.

Bất kỳ một dự án triển khai mã nguồn phần mềm nào có chứa những dòng lệnh gọi hàm dẫn xuất khóa với một chuỗi thông tin ngữ cảnh hoàn toàn rỗng tuếch, hay việc chúng dùng chung một chuỗi định danh đơn điệu cho hàng loạt các chủng loại khóa mã hóa hoàn toàn khác biệt nhau đều lập tức bị các chuyên gia đánh giá là một hệ thống thiếu vắng hoàn toàn cơ chế phân tách miền độc lập an ninh.

Hệ lụy kéo theo của sự tắc trách này có thể trở nên cực kỳ thảm khốc: Hai chiếc khóa mật mã đóng vai trò hoàn toàn khác biệt nhau nằm trong cùng chung một hệ thống giao thức mạng (ví dụ điển hình như chiếc khóa mã hóa dữ liệu và chiếc khóa xác thực thông điệp) nếu như bị hệ thống dẫn xuất tạo ra từ cùng chung một tham số chuỗi thông tin ngữ cảnh thì chắc chắn sẽ dẫn đến việc chúng sở hữu những mối tương quan phụ thuộc về mặt tính toán toán học, từ đó trực tiếp mở toang cánh cửa hậu tạo điều kiện thuận lợi cho vô số các cuộc chiến dịch tấn công khai thác cấu trúc tinh vi có cơ hội nhắm vào hệ thống.

Thêm vào đó, việc hệ thống thiết bị phần cứng tiến hành nhầm lẫn đảo lộn trật tự thứ tự của các tham số đầu vào hay việc thực hiện sai lệch phương pháp kết nối các chuỗi dữ liệu bên trong cấu trúc của khối Vật liệu khóa đầu vào cũng là những cạm bẫy lỗi lập trình vô cùng tai hại.

Tính chất AN TOÀN tuyệt đối của Giao thức trao đổi khóa ba chiều mở rộng hoàn toàn bị phụ thuộc một cách vô cùng chặt chẽ vào chính cái trật tự thứ tự kết nối tuần tự của bốn giá trị thuật toán Diffie – Hellman đó – bất kỳ một hành vi tự ý đảo lộn thay đổi vị trí thứ tự hay vô tình bỏ sót đi một thành phần tham số đại số nào cũng sẽ lập tức biến toàn bộ hệ thống giao thức đó trở thành một thực thể hoàn toàn khác lạ mang theo vô số những tính chất bảo mật an ninh hoàn toàn yếu kém khác biệt.

image: https://nhavan.org/anh/van/mat-ma-hoc-63.jpg

Chính vì đối mặt với quá nhiều rủi ro lỗi kỹ thuật lập trình như vậy, quá trình triển khai mã nguồn của Hàm dẫn xuất khóa dựa trên mã xác thực thông điệp hàm băm bắt buộc phải được hệ thống quản trị trải qua các quy trình kiểm thử đánh giá gắt gao trên cả hai cấp độ phương diện: Kiểm thử tính đúng đắn logic chức năng và kiểm thử tính toàn vẹn của các đặc tính an ninh bảo mật.

Việc kiểm thử đánh giá tính đúng đắn chức năng thường được các kỹ sư thực thi bằng cách đưa hệ thống mã nguồn chạy đối chiếu với các dải vector tiêu chuẩn thử nghiệm mẫu đã được đính kèm cung cấp sẵn bên trong tài liệu RFC năm ngàn tám trăm sáu mươi chín cũng như bên trong bộ tài liệu đặc tả cấu trúc chuyên biệt của chính cái giao thức mạng đang được triển khai.

Tài liệu RFC năm ngàn tám trăm sáu mươi chín này đã cung cấp vô số hàng loạt các bộ dải vector thử nghiệm bao phủ kiểm tra toàn diện hầu hết mọi trường hợp kịch bản hoạt động có thể xảy ra: Từ các kịch bản hệ thống có sử dụng muối hoặc không sử dụng muối, các tình huống độ dài khối lượng Vật liệu khóa đầu vào khác biệt nhau, các biến thiên về độ dài khối lượng đầu ra, cho đến việc kiểm tra tương thích chéo với cả Thuật toán băm an toàn hai trăm năm mươi sáu bit và năm trăm mười hai bit.

Bất kỳ một dự án triển khai mã nguồn đúng đắn chuẩn mực nào cũng bắt buộc phải cho ra được một kết quả đầu ra khớp nối một cách hoàn hảo và chính xác đến từng byte dữ liệu duy nhất so với các bộ dải vector kiểm thử tiêu chuẩn này.

Ở một mức độ chuyên sâu hơn, quá trình kiểm thử đánh giá bảo mật lại phức tạp hơn vô cùng nhiều và thường xuyên đòi hỏi các chuyên gia phải sử dụng đến những bộ công cụ phần mềm rà quét phân tích chuyên biệt, chẳng hạn như việc sử dụng các phần mềm phân tích mã nguồn tĩnh nhằm mục đích xác minh đảm bảo chắc chắn rằng quá trình thực thi mã lệnh của hàm Mã xác thực thông điệp dựa trên hàm băm và hàm dẫn xuất hoàn toàn không hề chứa đựng bất kỳ một nhánh phân luồng tính toán nào mang tính chất phụ thuộc vào các vùng dữ liệu bí mật nhạy cảm – một điều kiện tiên quyết bắt buộc phải có để hệ thống có thể đảm bảo được tính năng thực thi thời gian xử lý cố định bất biến chống lại các cuộc tấn công kênh kề bên.

Một nguyên tắc vàng ngọc và là một điều tối kỵ cần phải tuyệt đối tránh xa trong ngành công nghiệp an ninh mạng đó là việc các lập trình viên tự mình mày mò triển khai viết mã nguồn lại từ đầu các thuật toán Mã xác thực thông điệp dựa trên hàm băm hay hàm dẫn xuất khi mà trên thị trường hiện nay đã có sẵn vô số những bộ thư viện mã nguồn mở chuyên nghiệp đã được cộng đồng quốc tế kiểm toán chứng minh tính an toàn kỹ lưỡng; việc tái sử dụng các thư viện chuẩn mực này không chỉ đảm bảo tính đúng đắn về mặt logic toán học mà còn đảm bảo chắc chắn rằng mọi tính năng tối ưu hóa quan trọng sinh tử như khả năng duy trì thời gian xung nhịp cố định đều đã được hệ thống chuyên gia thực hiện một cách chuẩn xác hoàn hảo nhất mà một cá nhân lập trình viên thông thường rất khó có thể tự mình đảm bảo kiểm soát được một cách toàn diện.

## Cách đọc một đặc tả có sử dụng HKDF

Khi thấy tên HKDF, ta cần tìm xem giao thức lấy bí mật ban đầu ở đâu, dùng hàm băm nào và muốn tạo ra những khóa gì.

Tiếp theo là hai câu hỏi về dữ liệu đầu vào. Giá trị nào được dùng làm _salt_ trong bước trích xuất? Ngữ cảnh nào được ghi vào _info_ trong bước mở rộng?

Nếu cùng một bí mật được dùng cho nhiều mục đích, đặc tả cần làm rõ cách phân biệt từng mục đích đó.

Cuối cùng, hai bên phải hiểu giống nhau về độ dài và cách sử dụng đầu ra. Một bên cần khóa để gửi thì bên kia phải có khóa tương ứng để nhận.

HKDF không tự mã hóa nội dung hay kiểm tra người gửi. Những nhiệm vụ này thuộc về các thành phần khác của giao thức.

Chẳng hạn, sau khi đã có khóa, ứng dụng có thể dùng [mã hóa xác thực AEAD](https://nhavan.vn/bai-viet/thuat-toan-aead) để bảo vệ cả nội dung và dữ liệu đi kèm.

image: https://nhavan.org/anh/van/mat-ma-hoc-57.jpg