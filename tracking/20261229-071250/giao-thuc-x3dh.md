---
pubDatetime: 2020-04-24T10:10:00Z
title: X3DH mở phiên khi người nhận ngoại tuyến
description: X3DH giúp người gửi bắt đầu phiên liên lạc khi người nhận chưa trực tuyến như thế nào? Tìm hiểu vai trò của khóa định danh và khóa công bố trước.
image: https://nhavan.org/anh/van/mat-ma-hoc-01.jpg
tags:
  - bao mat
  - mat ma hoc
  - khoa hoc mat ma
  - signal protocol
  - ma hoa thong tin
  - bao mat thong tin
  - x3dh
  - extended triple diffie hellman
  - key agreement
  - key agreement protocol
  - shared secret key
  - khoa bi mat chung
  - forward secrecy
  - prekey
  - one time prekey
  - signed prekey
  - identity key
  - giao thuc bao mat
  - ma hoa dau cuoi
  - bat dong bo
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Trong một cuộc gọi, hai người phải cùng có mặt. Với tin nhắn thì không. X3DH cho phép người gửi bắt đầu một phiên nhờ những khóa công khai mà thiết bị nhận đã gửi lên máy chủ từ trước._

## Vì sao X3DH cần các khóa công bố trước?

Hãy gọi người gửi là Alice và người nhận là Bob. Trước khi ngoại tuyến, thiết bị của Bob đã cung cấp cho máy chủ một gói khóa công khai. Khóa bí mật tương ứng vẫn nằm trên thiết bị của Bob.

Khi Alice muốn gửi lời chào đầu tiên, ứng dụng lấy gói khóa này từ máy chủ. Alice không phải chờ Bob mở ứng dụng để hai người cùng thực hiện một cuộc trao đổi trực tiếp.

Đây là ý nghĩa của từ _bất đồng bộ_. Người nhận có thể xử lý thông điệp mở đầu sau khi người gửi đã rời mạng. Máy chủ vẫn có vai trò phân phối khóa công khai và chuyển tin.

X3DH là viết tắt của _Extended Triple Diffie-Hellman_. Kết quả mà giao thức hướng tới là một bí mật chung cho hai thiết bị.

Để biết khóa định danh thực sự thuộc về ai, người dùng còn cần một cách kiểm tra độc lập. Chẳng hạn, họ có thể đối chiếu thông tin xác minh khi gặp nhau.

Sau bước thiết lập, ứng dụng có thể dùng [Double Ratchet](https://nhavan.vn/bai-viet/thuat-toan-double-ratchet) để quản lý khóa của từng tin nhắn. Còn [PQXDH](https://nhavan.vn/bai-viet/giao-thuc-pqxdh) mở rộng chính bước thiết lập ban đầu.

## Các loại khóa và tham số của X3DH

Để có thể vận hành một cách mượt mà, chính xác và không bao giờ xảy ra các tình huống xung đột lỗi hệ thống, bất kỳ một phần mềm ứng dụng nhắn tin nào khi quyết định tích hợp giao thức X3DH đều bắt buộc phải tiến hành bước thỏa thuận và thống nhất từ trước một bộ các tham số cấu hình hệ thống cốt lõi.

Những tham số kỹ thuật này hoàn toàn không phải là những con số tùy ý vô tri vô giác, mà chúng đóng một vai trò quyết định mang tính chất sinh tử, ảnh hưởng trực tiếp và sâu sắc đến toàn bộ mức độ bảo mật tổng thể của kênh liên lạc, xác định kích thước vật lý không gian lưu trữ của các bộ khóa mật mã và chi phối toàn bộ khả năng tương tác đồng bộ giữa những nền tảng phần mềm độc lập khác nhau.

Trong thế giới mật mã học thực tiễn, việc hai thiết bị đầu cuối lựa chọn sử dụng hai bộ tham số cấu hình không hề có sự nhất quán với nhau sẽ lập tức dẫn đến hậu quả là sự thất bại thảm hại của toàn bộ giao thức đàm phán khóa, ngay cả trong trường hợp cả hai phía hệ thống ứng dụng đều được các kỹ sư lập trình triển khai viết mã lệnh một cách hoàn toàn chuẩn xác về mặt nguyên lý kỹ thuật.

Chính vì tầm quan trọng mang tính chất sống còn đó, bộ các tham số cấu hình nền tảng này luôn luôn được các nhà kiến trúc hệ thống quy định thiết lập cố định ở ngay tại cấp độ giao thức nền tảng của phần mềm ứng dụng, tuyệt đối không bao giờ được phép giao phó quyền tự do lựa chọn hay tinh chỉnh thông số cho những người sử dụng thiết bị thông thường.

Việc nắm vững và thấu hiểu một cách tường tận ý nghĩa đại số học cũng như những lý do ẩn sau quyết định lựa chọn từng tham số kỹ thuật, bao gồm nền tảng đường cong toán học, thuật toán hàm băm dữ liệu và các chuỗi ký tự định danh ứng dụng, chính là bước đi đầu tiên và cũng là nền tảng thiết yếu nhất để chúng ta có thể tiến hành mổ xẻ phân tích sâu hơn vào cấu trúc kiến trúc phức tạp của toàn bộ hệ thống trao đổi khóa vĩ đại này.

### Đường cong elliptic và hàm băm trong X3DH

Tham số kỹ thuật đầu tiên và cũng là yếu tố mang tính chất quyết định hình thành nên toàn bộ không gian đại số toán học của giao thức X3DH chính là việc xác định hệ thống đường cong elliptic nền tảng. Trong các bản đặc tả kỹ thuật tiêu chuẩn, các kiến trúc sư hệ thống thường đưa ra hai sự lựa chọn tối ưu nhất mang tên đường cong X hai trăm năm mươi lăm mười chín và đường cong X bốn trăm bốn mươi tám.

Đối với hệ thống đường cong X hai trăm năm mươi lăm mười chín, một công trình toán học kiệt xuất được cộng đồng học thuật đánh giá cực kỳ cao, nó có khả năng cung cấp một rào cản bảo mật tương đương với sức mạnh của một trăm hai mươi tám bit an toàn, đi kèm với đó là một kích thước khóa công khai vô cùng nhỏ gọn chỉ chiếm vỏn vẹn ba mươi hai byte dung lượng bộ nhớ vật lý.

Sự kết hợp hoàn mỹ giữa một mức độ an toàn chống lại các hệ thống siêu máy tính giải mã cổ điển và một kích thước dữ liệu siêu nhẹ đã biến đường cong này trở thành một sự lựa chọn lý tưởng và phù hợp nhất đối với đại đa số các hệ thống phần mềm ứng dụng nhắn tin trực tuyến thời gian thực, nơi mà bài toán tối ưu hóa hiệu suất vi xử lý thiết bị di động và bài toán tiết kiệm tài nguyên băng thông truyền tải mạng viễn thông luôn luôn được đặt lên vị trí ưu tiên hàng đầu.

Ngược lại, đối với những hệ thống mạng lưới đòi hỏi một cơ chế phòng thủ cực đoan hơn, chẳng hạn như khi phải bảo vệ những luồng thông tin tài liệu mang tính chất bí mật quốc gia cần được lưu trữ an toàn trong nhiều thập kỷ tới hoặc khi phải trực tiếp đối mặt với những nhóm đối thủ tấn công sở hữu nguồn tài nguyên tính toán điện toán khổng lồ, đường cong X bốn trăm bốn mươi tám sẽ lập tức được hệ thống tin tưởng triệu hồi.

Tuyến phòng thủ toán học này xuất sắc cung cấp một biên độ an toàn khổng lồ lên đến khoảng hai trăm hai mươi tư bit bảo mật, nhưng đồng thời nó cũng bắt buộc hệ thống phải đánh đổi bằng việc sử dụng một chiếc khóa công khai có kích thước phình to hơn đáng kể, đạt mức năm mươi bảy byte dung lượng lưu trữ vật lý, phản ánh một quy luật muôn thuở của ngành mật mã học về sự đánh đổi khắc nghiệt giữa mức độ an ninh tối đa và tính hiệu quả trong việc vận hành tiêu thụ tài nguyên hệ thống thiết bị phần cứng.

| Tên | Định nghĩa |
|----------|------------|
| Curve | X25519 hoặc X448. |
| Hàm băm (hash) | Một hàm băm 256 hoặc 512 bit (Ví dụ: SHA256 hoặc SHA512). |
| Mô tả (info) | Một chuỗi ASCII xác định ứng dụng, có độ dài tối thiểu 8 byte. |

Đồng hành chặt chẽ cùng với hệ thống đường cong đại số chính là tham số thuật toán hàm băm dữ liệu, một công cụ toán học tinh xảo được thiết kế để nhào nặn và biến đổi các chuỗi dữ liệu thô trở thành những đoạn mã bảo mật có độ dài cố định nhằm phục vụ cho quá trình dẫn xuất khóa vật lý. Theo những khuyến nghị từ các bản tài liệu tiêu chuẩn, hệ thống giao thức thường ưu tiên sử dụng các thuật toán hàm băm an toàn thế hệ thứ hai với độ dài đầu ra là hai trăm năm mươi sáu bit hoặc năm trăm mười hai bit.

Quyết định lựa chọn sử dụng thuật toán hàm băm nào hoàn toàn bị chi phối và phải tuân thủ nghiêm ngặt theo đặc tính sức mạnh của đường cong nền tảng đã được lựa chọn trước đó nhằm mục đích duy trì một sự cân bằng sinh thái học trong toàn bộ cấu trúc kiến trúc mã hóa tổng thể. Cụ thể hơn, nếu như phần mềm ứng dụng quyết định vận hành trên không gian của đường cong X hai trăm năm mươi lăm mười chín, thì việc sử dụng thuật toán hàm băm độ dài hai trăm năm mươi sáu bit được giới chuyên gia đánh giá là hoàn toàn đầy đủ, an toàn và tối ưu hóa vô cùng tốt về mặt hiệu năng tiêu thụ năng lượng.

Ở một kịch bản hệ thống hoàn toàn đối lập, khi kiến trúc phần mềm chuyển sang sử dụng hệ thống đường cong X bốn trăm bốn mươi tám vô cùng nặng nề, việc bắt buộc phải nâng cấp lên sử dụng thuật toán hàm băm độ dài năm trăm mười hai bit trở thành một yêu cầu kỹ thuật sống còn nhằm mục đích cung cấp một biên độ bảo mật phù hợp và tương xứng tuyệt đối với sức mạnh toán học khổng lồ mà đường cong nền tảng này mang lại.

Sự tương thích hoàn hảo giữa hàm băm và đường cong toán học này đảm bảo một cách chắc chắn rằng sẽ không bao giờ xuất hiện bất kỳ một điểm nghẽn cổ chai bảo mật nào bên trong toàn bộ chuỗi quy trình biến đổi đại số, ngăn chặn hoàn toàn nguy cơ hệ thống bị các nhóm tin tặc khai thác thông qua những điểm yếu phát sinh từ sự mất cân đối sức mạnh giữa các lớp thuật toán phòng thủ cấu thành nên toàn bộ kiến trúc phần mềm.

image: https://nhavan.org/anh/van/mat-ma-hoc-01.jpg

Yếu tố thông số tham số quan trọng thứ ba, mặc dù thường ít được công chúng chú ý nhưng lại nắm giữ một vai trò bảo vệ cốt lõi vô cùng thầm lặng, chính là chuỗi ký tự mô tả định danh ứng dụng hay còn được gọi là tham số thông tin. Tham số này bản chất là một chuỗi ký tự văn bản chuẩn Hoa Kỳ, mang nhiệm vụ xác định một cách vô cùng chính xác danh tính của nền tảng phần mềm ứng dụng đang được chạy thực thi, và bắt buộc phải sở hữu một chiều dài tối thiểu quy định là tám byte dữ liệu.

Chuỗi thông tin định danh này sẽ được hệ thống phần mềm bơm trực tiếp vào bên trong quy trình hoạt động của thuật toán [hàm dẫn xuất khóa](https://nhavan.vn/bai-viet/giao-thuc-hkdf) nhằm mục đích thực thi một nguyên lý an ninh mạng vô cùng tối quan trọng mang tên gọi là sự phân tách miền độc lập. Nguyên lý phân tách này tạo ra một vách ngăn cách ly toán học tuyệt đối, cam đoan một cách chắc chắn rằng dải khóa phiên bí mật do giao thức X3DH dày công tính toán và tạo ra để phục vụ độc quyền cho một phần mềm ứng dụng đàm thoại cụ thể nào đó sẽ vĩnh viễn không bao giờ có thể bị hệ thống nhầm lẫn, hay tệ hơn là bị tin tặc đánh cắp để tái sử dụng một cách trái phép cho một ứng dụng phần mềm độc lập khác, ngay cả trong kịch bản thảm họa khi mà người dùng vô tình sử dụng chung một cặp khóa vật lý công khai cho cả hai nền tảng dịch vụ viễn thông hoàn toàn khác biệt nhau đó.

Ngoài ra, để củng cố thêm bức tường thành bảo vệ sự toàn vẹn của hệ thống đường cong, mọi ứng dụng đều bị bắt buộc phải định nghĩa rõ ràng một hàm mã hóa dữ liệu đặc thù nhằm mục đích chuyển đổi cấu trúc toán học của các khóa công khai trở thành một chuỗi byte dữ liệu truyền tải liên tục. Phương pháp chuyển đổi mã hóa được các nhà khoa học khuyến nghị mạnh mẽ nhất bao gồm việc luôn luôn phải chèn thêm một byte hằng số đặc biệt nằm ở ngay vị trí đầu tiên của chuỗi dữ liệu nhằm mục đích biểu thị chính xác phân loại của hệ thống đường cong đang được áp dụng, tiếp nối ngay sau đó mới là phần dữ liệu mã hóa cấu trúc tọa độ điểm theo đúng định dạng byte thứ tự ngược lại.

Việc cẩn trọng nhúng thêm byte định danh phân loại đường cong vào bên trong tiến trình mã hóa chuỗi dữ liệu này chính là một lá chắn thép hoàn hảo giúp hệ thống tự động ngăn chặn và đập tan triệt để các hình thái tấn công nhầm lẫn đường cong, một phương thức tấn công cực kỳ xảo quyệt nơi mà những kẻ tin tặc cố tình tìm cách lừa gạt hệ thống thiết bị phần cứng sử dụng cấu trúc khóa của một nền tảng đường cong toán học này như thể nó là dữ liệu thuộc về một hệ thống đường cong đại số hoàn toàn khác biệt.

### Ký hiệu toán học và ngôn ngữ định nghĩa chuẩn mực cho các phép toán nền tảng

Nhằm mục đích xóa bỏ hoàn toàn mọi sự mơ hồ và những sai lệch trong quá trình các kỹ sư phần mềm tiến hành đọc hiểu tài liệu và trực tiếp triển khai lập trình viết mã nguồn, bản đặc tả kỹ thuật của giao thức X3DH đã chủ động xây dựng và sử dụng một hệ thống ký hiệu quy ước mật mã học vô cùng nhất quán, chặt chẽ và tuân thủ theo các tiêu chuẩn học thuật cao nhất.

Hệ thống ngôn ngữ ký hiệu này đóng vai trò như một bộ từ điển bách khoa toàn thư định nghĩa rõ ràng ngữ nghĩa của từng thao tác phép toán mật mã, giúp cho toàn bộ các bản thiết kế kiến trúc hệ thống trở nên vô cùng chính xác, minh bạch và hoàn toàn không bao giờ tồn tại bất kỳ một khe hở nào dành cho sự suy diễn chủ quan lệch lạc từ phía con người.

Đầu tiên và cơ bản nhất, phép toán thực hiện việc nối liền hai chuỗi byte dữ liệu vật lý lại với nhau sẽ luôn luôn được các văn bản tài liệu biểu diễn một cách thống nhất bằng ký hiệu hai dấu gạch dọc song song. Cần phải đặc biệt lưu ý và nhấn mạnh một cách vô cùng sâu sắc rằng, khi hệ thống vi xử lý thực thi lệnh kết nối nhiều chuỗi giá trị biến số lại với nhau thành một dải dữ liệu khổng lồ, thì trật tự thứ tự sắp xếp của từng khối dữ liệu con bên trong chuỗi kết quả mang một ý nghĩa mật mã học vô cùng quan trọng, có tính chất sống còn và bắt buộc mọi thư viện phần mềm lập trình đều phải tuân thủ tái tạo lại một cách chính xác tuyệt đối như những gì tài liệu đã quy định để tránh việc hàm băm sinh ra kết quả sai lệch hoàn toàn.

Ở một mức độ phức tạp cao hơn, hàm tính toán biểu thị quá trình tạo ra chuỗi byte dữ liệu đầu ra từ thuật toán trao đổi khóa Diffie – Hellman dựa trên nền tảng đường cong elliptic sẽ được hệ thống văn bản định danh bằng ký hiệu kết hợp chữ cái và cặp dấu ngoặc đơn chứa đựng hai tham số khóa công khai mục tiêu.

Mặc dù xét về bản chất toán học đại số thuần túy, hàm tính toán đàm phán khóa Diffie – Hellman sở hữu tính chất đối xứng hoàn hảo, điều này đồng nghĩa với việc dù cho hệ thống có đảo ngược trật tự vị trí của hai chiếc khóa công khai tham gia vào phương trình thì kết quả chuỗi byte thu về cuối cùng vẫn luôn luôn đồng nhất và không hề có sự thay đổi; tuy nhiên, hệ thống ký hiệu quy chuẩn bên trong cấu trúc của giao thức X3DH vẫn luôn luôn duy trì một quy ước viết mã nghiêm ngặt nhằm mục đích minh định rõ ràng và chỉ điểm chính xác xem hệ thống thiết bị phần cứng của phía bên nào đang thực sự nắm giữ chiếc khóa riêng tư tương ứng đối với từng cặp khóa công khai tham gia vào quá trình giải phương trình toán học đó, qua đó giúp triệt tiêu hoàn toàn mọi nguy cơ nhầm lẫn logic luồng dữ liệu khi các lập trình viên bắt tay vào việc triển khai xây dựng mã lệnh hệ thống.

| Tên | Định nghĩa |
|----------|------------|
| IKA | Khóa nhận dạng của Mỹ Anh. |
| EKA | Khóa tạm thời của Mỹ Anh. |
| IKB | Khóa nhận dạng của Đan Nguyên. |
| SPKB | Khóa tiền ký (signed prekey) có chữ ký của Đan Nguyên. |
| OPKB | Khóa tiền một lần (one – time prekey) của Đan Nguyên. |

Bước sang địa hạt của các thuật toán bảo vệ tính toàn vẹn và xác minh nguồn gốc dữ liệu, khái niệm chữ ký số cũng được hệ thống đặc tả kỹ thuật quy định bằng một phương thức ký hiệu toán học vô cùng rõ ràng và minh bạch. Phép toán biểu thị cho quá trình sinh ra một khối chữ ký số điện tử dựa trên một nền tảng thuật toán chuyên biệt tác động lên một chuỗi byte thông điệp dữ liệu sẽ được tài liệu kỹ thuật viết tắt bằng một cụm ký hiệu bao gồm các chữ cái đại diện cho hàm chữ ký, đi kèm với đó là tham số chiếc khóa công khai đóng vai trò dùng để thực thi lệnh xác minh và tham số chuỗi thông điệp văn bản cần được bảo vệ.

Khối chữ ký số điện tử mật mã này được hệ thống vi xử lý của người gửi tạo ra một cách vô cùng cẩn trọng thông qua việc lấy chuỗi thông điệp gốc đem đi tiến hành ký kết toán học với chính chiếc khóa riêng tư bí mật tương ứng nằm trong cùng một bộ cặp khóa với chiếc khóa công khai đã được công bố. Quyết định mang tính chất đột phá học thuật của các nhà thiết kế hệ thống khi họ kiên quyết lựa chọn ứng dụng một phiên bản thuật toán chữ ký số đường cong mở rộng hoàn toàn đặc thù thay vì tiếp tục sử dụng các chuẩn mực thuật toán chữ ký số kỹ thuật số đường cong elliptic thông thường vốn đang rất thịnh hành trên thị trường chính là một nước cờ chiến lược vô cùng sâu sắc.

Sự lựa chọn định hướng kiến trúc này cấp quyền cho phép toàn bộ nền tảng hệ thống phần mềm có khả năng tái sử dụng lại cùng chung một chuẩn định dạng cấu trúc khóa toán học duy nhất cho việc thực thi đồng thời cả hai tiến trình phép toán hoàn toàn khác biệt nhau: Quá trình thỏa thuận khóa Diffie – Hellman phức tạp và quá trình ký xác thực thông điệp số hóa.

Đặc điểm tương thích chéo cấu trúc khóa một cách hoàn hảo tuyệt đối này chính là nguyên nhân học thuật cốt lõi giải thích một cách vô cùng cặn kẽ tại sao toàn bộ cỗ máy giao thức X3DH đồ sộ lại có khả năng vận hành trơn tru và hoạt động một cách cực kỳ trọn vẹn chỉ với một bộ cặp khóa định danh vật lý duy nhất được cấp phát cho mỗi một cá nhân người sử dụng mạng, giúp tối ưu hóa không gian lưu trữ và làm tinh gọn đáng kể toàn bộ quy trình quản trị vòng đời tài khoản số trên các hệ thống cơ sở hạ tầng đám mây.

Mắt xích toán học cuối cùng nhưng lại nắm giữ quyền lực tối cao trong việc chuyển hóa các kết quả đàm phán sơ cấp trở thành những chiếc chìa khóa bảo vệ thông tin vững chắc chính là hàm dẫn xuất khóa dựa trên nền tảng hàm băm có xác thực thông điệp. Phép toán mật mã học này được hệ thống tài liệu quy ước bằng một cụm ký hiệu đặc trưng chỉ định rõ quá trình tạo ra một dải dữ liệu đầu ra an toàn có kích thước chuẩn xác là ba mươi hai byte thông qua việc sử dụng các thông số đầu vào được kiểm soát cực kỳ nghiêm ngặt.

Khối lượng dữ liệu đầu vào cốt lõi được hệ thống bơm trực tiếp vào hàm dẫn xuất khóa này thực chất là một chuỗi kết hợp được tạo ra từ việc nối liền một hằng số dải byte đặc biệt với một khối dữ liệu vật liệu khóa bí mật vừa được thu thập từ các phép toán trước đó. Chuỗi hằng số dải byte đặc biệt này được hệ thống lập trình cấp phát với một kích thước là ba mươi hai byte mang toàn bộ giá trị thập lục phân F F đối với hệ thống sử dụng đường cong X hai trăm năm mươi lăm mười chín, hoặc phình to lên thành năm mươi bảy byte mang toàn bộ giá trị thập lục phân F F nếu như kiến trúc hệ thống đang chạy trên nền tảng đường cong X bốn trăm bốn mươi tám.

Sự hiện diện của chuỗi hằng số byte đặc thù này hoàn toàn không phải là sự ngẫu nhiên vô cớ, mà nó gánh vác trên vai một sứ mệnh bảo mật vô cùng vĩ đại: Phục vụ cho mục tiêu thiết lập nên một ranh giới phân tách miền độc lập một cách tuyệt đối đối với nền tảng thuật toán [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa) đường cong mở rộng.

Bằng sự chèn ép của chuỗi hằng số này, hệ thống cam đoan một cách chắc chắn tuyệt đối rằng những bit dữ liệu đầu tiên khi bắt đầu chảy vào bên trong ống dẫn của hàm dẫn xuất khóa sẽ vĩnh viễn không bao giờ có thể tạo thành một dạng cấu trúc mã hóa hợp lệ có khả năng đại diện cho một con số vô hướng hay một điểm tọa độ bất kỳ nào đó nằm trên không gian đường cong toán học, qua đó tự động tạo ra một lá chắn thép đập tan hoàn toàn mọi âm mưu của các chiến dịch tấn công chéo miền vô cùng tinh vi tinh xảo nhằm mục đích lừa gạt hệ thống nhận diện sai lệch loại hình dữ liệu.

Để hoàn thiện nốt phần còn lại của phương trình, giá trị muối ngẫu nhiên cung cấp cho hàm dẫn xuất khóa sẽ được hệ thống phần mềm chủ động điền đầy bằng một chuỗi byte mang toàn bộ giá trị số không với tổng chiều dài kích thước hoàn toàn tương đương với độ dài đầu ra của thuật toán hàm băm đã chọn; trong khi đó, tham số thông tin ngữ cảnh cung cấp cho hàm dẫn xuất khóa chính là chuỗi ký tự định danh ứng dụng đã được đề cập từ trước, qua đó xuất sắc hoàn thành trọn vẹn và đóng lại một cách hoàn hảo toàn bộ quy trình thiết lập sự phân tách miền bảo mật ngay tại cấp độ vận hành của lớp phần mềm ứng dụng.

### Vai trò của người gửi, người nhận và máy chủ

Trong khuôn khổ kiến trúc vận hành thực tiễn của giao thức X3DH, toàn bộ mạng lưới sinh thái liên lạc được phân chia và cấu thành từ ba thực thể cá biệt, trong đó mỗi một thực thể đều được hệ thống giao phó cho một hệ thống quyền hạn, một danh sách các nghĩa vụ vận hành và một mức độ ràng buộc về mô hình niềm tin bảo mật hoàn toàn khác biệt nhau.

Việc hệ thống tiến hành phân tách các vai trò vận hành một cách vô cùng rạch ròi và sâu sắc này hoàn toàn không đơn thuần chỉ là một sự quy ước đặt tên nhằm mục đích thuận tiện cho quá trình soạn thảo tài liệu hướng dẫn bề nổi, mà thực chất nó chính là sự phản ánh một cách vô cùng chính xác, trung thực và trần trụi nhất về một mô hình đối thủ tấn công trong môi trường mạng internet thực tế.

Giao thức bảo mật này đã được các nhà khoa học kiến trúc sư thiết kế định hình từ những ngày đầu thai nghén với một triết lý tư duy phòng thủ cực đoan nhất: Hệ thống bắt buộc phải duy trì được sự an toàn tuyệt đối và bảo vệ trọn vẹn nội dung thông điệp giao tiếp của người sử dụng ngay cả trong một kịch bản tồi tệ nhất khi mà hệ thống máy chủ trung tâm điều phối lưu lượng mạng vô tình rơi vào tay kẻ xấu hoặc bắt đầu thực hiện các hành vi hoạt động thiếu đi sự trung thực và minh bạch.

Đi sâu vào phân tích từng mắt xích thực thể, người đóng vai trò khởi xướng hệ thống chủ động, giả định mang tên gọi là Mỹ Anh, chính là thực thể đang mang trong mình mong muốn thiết lập nên một kênh luồng liên lạc an toàn truyền tải dữ liệu mã hóa ban đầu và kiến tạo nên một chiếc khóa phiên bí mật chung nhằm mục đích phục vụ cho quá trình giao tiếp hai chiều kéo dài về sau với đối tác.

Thực thể Mỹ Anh này sẽ chịu trách nhiệm trực tiếp gánh vác toàn bộ khối lượng công việc tính toán các phương trình đại số ở phía đầu gửi dữ liệu mà hoàn toàn không bao giờ phải cần bận tâm đến việc thiết bị của đối tác có đang duy trì trạng thái kết nối trực tuyến với hệ thống lưới mạng internet vào cùng thời điểm đó hay không.

Để có thể thực thi được điều kỳ diệu này, phần mềm máy tính của Mỹ Anh sẽ phải đặt toàn bộ niềm tin vận hành dựa dẫm hoàn toàn vào khối lượng thông tin dữ liệu cấu trúc khóa bảo mật mà thực thể đối tác đã chủ động tiến hành công bố rộng rãi lên hệ thống lưu trữ máy chủ đám mây từ trước đó rất lâu.

Chính sự phụ thuộc hệ thống một chiều này đã trực tiếp đặt thiết bị của Mỹ Anh vào một thế vô cùng thụ động về mặt kiểm chứng nguồn gốc dữ liệu: Phần mềm bắt buộc phải hình thành nên một cơ chế niềm tin tạm thời rằng toàn bộ khối lượng thông tin cấu trúc khóa do hệ thống máy chủ trung gian vừa cung cấp tải về là hoàn toàn chính xác tuyệt đối; tuy nhiên, rủi ro an ninh khổng lồ của giả định niềm tin tạm thời này đã nhanh chóng được toàn bộ cấu trúc giao thức chủ động khắc chế và giảm thiểu xuống mức tiệm cận con số không thông qua việc áp dụng một cơ chế xác thực vô cùng nghiêm ngặt yêu cầu thiết bị phải kiểm tra độ xác thực của chữ ký điện tử đính kèm trên các tệp tin khóa tiền định trước khi bắt đầu thực thi bất kỳ một thuật toán giải mã nào.

Thực thể nắm giữ vai trò vô cùng quan trọng thứ hai chính là người tiếp nhận thông tin bị động, giả định mang tên gọi là Đan Nguyên, người mang trọng trách phải thiết lập một cấu hình hệ thống cấp quyền cho phép vô số những thực thể người dùng mạng chủ động khác giống như Mỹ Anh có thể tự do và dễ dàng khởi tạo thành công quá trình tính toán đàm phán ra các dải khóa bí mật chung, cũng như gửi đến cho anh ta vô vàn những đoạn thông điệp nội dung đã được mã hóa an toàn, ngay cả trong thời điểm mà bản thân chiếc điện thoại cá nhân của Đan Nguyên có thể đang bị ngắt kết nối vật lý hoàn toàn khỏi không gian mạng internet toàn cầu.

Để có thể hiện thực hóa và hỗ trợ một cách trọn vẹn cho kịch bản giao tiếp bất đồng bộ thời gian tuyệt vời này, thiết bị ứng dụng của Đan Nguyên bắt buộc phải duy trì một mối liên hệ giao tiếp định kỳ vô cùng chặt chẽ với hệ thống lưới máy chủ trung tâm định tuyến, đồng thời chịu trách nhiệm liên tục tính toán, cập nhật và tải lên lưu trữ sẵn một khối lượng khổng lồ các tập hợp cấu trúc khóa tiền định kỳ.

Nếu đem ra so sánh trực tiếp, vòng đời quản lý hệ thống dữ liệu khóa vật lý của thiết bị Đan Nguyên tỏ ra phức tạp, nặng nề và tiêu tốn nhiều tài nguyên xung nhịp xử lý hơn vô cùng nhiều so với thiết bị của Mỹ Anh.

Nguyên nhân sâu xa xuất phát từ việc phần mềm ứng dụng của Đan Nguyên luôn luôn phải rơi vào trạng thái hoạt động cảnh giác cao độ nhằm mục đích vừa phải bảo quản an toàn cho khối cấu trúc khóa định danh mang tính chất dài hạn vĩnh viễn, vừa phải liên tục thực thi việc ký điện tử định kỳ để thay mới luân phiên các dải khóa tiền ký, đồng thời còn phải liên tục thực hiện tác vụ sinh số ngẫu nhiên để tạo ra và quản lý một kho tàng dự trữ khổng lồ chứa đựng hàng loạt các dải khóa tiền một lần vô cùng nhỏ gọn nhưng lại biến động liên tục.

Sự chuẩn bị hậu cần kỹ thuật vô cùng chu đáo và đồ sộ này từ phía đầu nhận thông tin chính là chiếc chìa khóa vàng cốt lõi nhất giúp giải phóng hoàn toàn sự phụ thuộc về mặt yếu tố thời gian thực trong tiến trình giao tiếp trực tuyến, tạo ra một sự linh hoạt vô tiền khoáng hậu cho người sử dụng ứng dụng khi họ không còn phải căng mình chờ đợi sự phản hồi đồng bộ tức thời từ đối phương nữa.

image: https://nhavan.org/anh/van/mat-ma-hoc-02.jpg

Mảnh ghép cuối cùng và cũng là thực thể luôn phải gánh chịu nhiều ánh mắt nghi ngờ nhất trong toàn bộ mô hình kiến trúc liên lạc chính là hệ thống máy chủ định tuyến trung gian. Thực thể này hoạt động miệt mài với vai trò như một trạm bưu điện điện toán đám mây khổng lồ, làm nhiệm vụ liên tục lưu trữ tạm thời các gói tin và chuyển tiếp vô số các luồng thông điệp số hóa đi từ thiết bị của Mỹ Anh tiếp cận đến thiết bị của Đan Nguyên, đồng thời đóng vai trò là một kho chứa dữ liệu cung cấp phân phối các gói khóa tiền định kỳ của Đan Nguyên cho thiết bị của Mỹ Anh mỗi khi có yêu cầu truy vấn tải xuống xuất hiện trên hệ thống mạng.

Điểm sáng tạo nghệ thuật chói lọi nhất trong triết lý tư duy thiết kế phần mềm của giao thức X3DH nằm ở chỗ mức độ niềm tin an ninh mà hệ thống người dùng bị ép buộc phải đặt cược vào cái hệ thống máy chủ trung tâm này đã được các chuyên gia kiến trúc sư cố tình đè nén và giới hạn lại ở một mức độ tối thiểu cực đoan nhất có thể.

Sự tồn tại hiện diện của một cỗ máy chủ trung thực và hoạt động ổn định về mặt kết nối viễn thông thực tế chỉ đóng vai trò cần thiết và thiết yếu nhất nhằm mục đích duy trì một tỷ lệ thành công kết nối luồng giao tiếp cơ học thông thường; thế nhưng, ngay cả trong một kịch bản tồi tệ thảm khốc khi mà bản thân hệ thống máy chủ viễn thông đó bị tin tặc thỏa hiệp và bắt đầu thực hiện các hành vi hoạt động hoàn toàn không còn sự trung thực minh bạch, nó vẫn sẽ vĩnh viễn phải đối mặt với một bức tường thành toán học đại số bất khả xâm phạm.

Bất chấp việc sở hữu quyền lực kiểm soát lưu lượng định tuyến bao la rộng lớn, cỗ máy chủ độc hại này vẫn hoàn toàn bị hệ thống phần mềm tước đoạt triệt để đi mọi khả năng có thể đọc lén nội dung giải mã của các khối thông điệp truyền tải, và nó cũng vĩnh viễn không bao giờ có thể tạo ra các hành vi giả mạo mạo danh tinh vi để đóng giả thành danh tính của các thực thể cá nhân tham gia vào mạng lưới giao tiếp (với một điều kiện tiền đề mang tính chất bắt buộc là các thực thể người dùng mạng này đã chủ động thực thi quá trình kiểm tra đối chiếu và xác minh tính toàn vẹn của các khối khóa định danh dài hạn của nhau thông qua một phương thức kênh giao tiếp ngoài băng an toàn tuyệt đối từ trước đó).

Mặc dù trong thực tiễn vận hành triển khai cấu trúc của các hệ thống phần mềm khổng lồ ngoài đời thực, vai trò trọng trách công việc phân phối của trạm máy chủ trung gian này hoàn toàn có thể được giới kỹ sư tiến hành chia cắt và phân tách gánh vác san sẻ giữa vô vàn vô số các hệ thống thực thể phần cứng máy tính điện toán phân tán độc lập hoàn toàn khác biệt nhau, nhưng để hướng tới mục đích tối giản hóa mô hình và giúp người đọc dễ dàng theo dõi thấu hiểu các lý thuyết đặc tả mô tả thuật toán, tài liệu kỹ thuật cốt lõi luôn luôn tiến hành một phép giả định học thuật rằng chỉ tồn tại duy nhất một cụm máy chủ trung tâm độc lập đang điều hành toàn bộ quy trình giao tiếp mạng.

## Vòng đời của các khóa trong X3DH

Để có thể cung cấp một lớp khiên bảo vệ bất khả xâm phạm đáp ứng được cùng một lúc cả hai yêu cầu kỹ thuật vô cùng khắt khe là khả năng xác thực chéo danh tính đối tác và tính bảo mật luân chuyển tiếp sóng vững chắc trong một không gian mạng lưới liên lạc bất đồng bộ, giao thức X3DH đã mạnh dạn kiến tạo nên một hệ sinh thái toán học đồ sộ sử dụng kết hợp đồng thời lên tới năm loại hình cấu trúc khóa công khai đường cong elliptic hoàn toàn chuyên biệt.

Mỗi một chủng loại dải khóa mật mã này đều được các nhà kiến trúc sư phần mềm thổi hồn và gắn chặt cho một sứ mệnh nhiệm vụ bảo vệ, một định mức quyền hạn truy cập hệ thống và một chu trình vòng đời tồn tại luân chuyển hoàn toàn khác biệt nhau trên hệ thống thiết bị phần cứng.

Sự phân tầng chia lớp hệ thống khóa vật lý này hoàn toàn không phải là một sự phức tạp hóa vấn đề một cách thừa thãi vô ích, mà trái ngược lại, nó chính là một chiến lược thiết kế phòng ngự chiều sâu đa lớp vô cùng tinh vi xảo diệu, giúp hệ thống không chỉ giải quyết trọn vẹn triệt để bài toán khó khăn về việc làm thế nào để có thể bắt tay thỏa thuận khóa mạng lưới mà không cần cả hai bên phải trực tuyến hiển diện cùng lúc, mà còn tạo ra hàng loạt các kẽ hở thoát hiểm và các vách ngăn giới hạn hậu quả vô cùng an toàn vững chắc mỗi khi thiết bị gặp phải các rủi ro sự cố bị xâm phạm thỏa hiệp đánh cắp lộ lọt vật liệu mật mã.

## Khóa nhận dạng dài hạn và bài toán xác thực danh tính trong môi trường số

Nằm ở vị trí nền tảng móng vuốt sâu nhất và đóng vai trò như một trụ cột chống đỡ kiên cố nhất của toàn bộ tòa lâu đài kiến trúc xác thực niềm tin bên trong cấu trúc giao thức X3DH chính là bộ đôi các dải khóa nhận dạng dài hạn, thường được giới chuyên gia quy định viết tắt bằng các ký hiệu mang tính định danh hệ thống như khóa nhận dạng của người khởi xướng và khóa nhận dạng của người tiếp nhận.

Khác biệt hoàn toàn về mặt tính chất thời gian so với các tập hợp dữ liệu khóa mật mã tồn tại ngắn ngủi chỉ xuất hiện chớp nhoáng rồi lập tức bị tiêu hủy trong các phần sau của giao thức, những chiếc khóa nhận dạng vật lý này được hệ thống phần mềm sinh số thiết kế để mang một bản chất là những thực thể toán học dài hạn, sở hữu một tính ổn định trạng thái cực kỳ cao và gần như sẽ bám rễ tồn tại song hành bền bỉ kiên cố vĩnh viễn trong suốt toàn bộ chu kỳ vòng đời hoạt động sử dụng của một tài khoản phần mềm mạng trực tuyến.

Chúng đóng một vai trò thiêng liêng như một tấm thẻ căn cước công dân số hóa đại diện trực tiếp cho danh tính của người sử dụng trên không gian môi trường mạng internet mênh mông, và cũng chính là những mảnh ghép nền tảng vật lý duy nhất được sử dụng để làm cơ sở hạ tầng cho mọi quy trình tiến hành thiết lập kiểm tra xác thực độ tin cậy của toàn bộ luồng giao tiếp.

Khi thực thể Mỹ Anh và thực thể Đan Nguyên vô tình gặp gỡ nhau ngoài đời thực và cùng nhau tiến hành một quy trình xác minh tính đối chiếu chéo cấu trúc bề mặt dấu vân tay chuỗi hệ thống khóa nhận dạng của nhau thông qua việc sử dụng một nền tảng kênh thông tin giao tiếp ngoài băng an toàn – ví dụ điển hình như việc quét mã vạch hình ảnh hai chiều trên màn hình điện thoại hoặc trực tiếp đọc to các dải ký tự số xác nhận – thì mọi luồng giao tiếp trao đổi gói tin mạng phát sinh diễn ra về sau sẽ lập tức được hệ thống thuật toán tự động lấy làm cơ sở căn cứ và tiến hành thao tác ràng buộc chặt chẽ vĩnh viễn vào trong đúng cái danh tính cá nhân vật lý đã được hệ thống xác minh kiểm chứng thực tế đó.

Sau khi xác minh thành công, Mỹ Anh tạo cặp khóa tạm thời mới với khóa công khai _EKA,_ rồi thực hiện các phép tính DH. Nếu gói khóa tiền không có OPKB:

Khi đi sâu vào phân tích vai trò cơ học của chúng trong từng bước tính toán đại số của các phép toán Diffie – Hellman đàm phán khóa, chúng ta sẽ thấy rằng chiếc khóa nhận dạng của người gửi sẽ được hệ thống chủ động đẩy vào và tham gia trực tiếp vào trong tiến trình tính toán giải mã của hàm phép toán số một nhằm mục đích cung cấp và bảo chứng tính xác thực danh tính xuất xứ cho phía bên đầu gửi tin nhắn; trong khi đó, chiếc khóa nhận dạng của người tiếp nhận lại được hệ điều hành ưu tiên tham gia vào trong phương trình tính toán của hàm phép toán số hai nhằm mục đích hoàn thành trọn vẹn một nửa còn lại là cung cấp tính xác thực danh tính điểm đến cho phía bên đầu nhận thông tin.

Tuy nhiên, để có thể giữ vững được một cái nhìn học thuật phân tích khách quan và toàn diện đa chiều nhất, chúng ta cũng cần phải thẳng thắn thừa nhận một thực tế phũ phàng rằng mặc dù bản thân các dải khóa nhận dạng này chính là nền tảng cốt lõi của mọi cơ chế xác thực nội tại bên trong giao thức X3DH, thế nhưng bản thân bản thiết kế kiến trúc của giao thức này lại hoàn toàn không hề sở hữu bất kỳ một phép thuật toán học nào có khả năng tự mình đưa ra một sự đảm bảo chắc chắn tuyệt đối về việc chiếc khóa nhận dạng mục tiêu kia thực sự thuộc về quyền sở hữu độc quyền hợp pháp của chính cái thực thể con người mà vị người gửi tin nhắn đang đặt niềm tin mù quáng vào.

Bài toán nan giải hóc búa về việc làm thế nào để có thể ràng buộc một cách bất khả xâm phạm giữa một dãy số danh tính mật mã trừu tượng với một con người thực thể bằng xương bằng thịt vật lý rốt cuộc vẫn luôn luôn nằm trôi dạt hoàn toàn ở phía bên ngoài giới hạn phạm vi phủ sóng giải quyết và năng lực xử lý của giao thức trao đổi khóa mạng lưới này.

Giao thức mã nguồn hệ thống vi tính chỉ có khả năng đưa ra một lời cam kết và đảm bảo về mặt tính toán học thuật duy nhất rằng: Nếu như chiếc khóa nhận dạng mục tiêu kia đã thực sự từng được người sử dụng tiến hành kiểm tra xác thực vật lý chéo thành công từ trước, thì chiếc khóa phiên bí mật chung do các khối hàm đại số toán học của nó dày công nhào nặn tạo ra chắc chắn sẽ chỉ được phép chia sẻ đặc quyền sử dụng truy cập an toàn với đúng duy nhất cái vị chủ nhân thực sự đang nắm giữ chiếc chìa khóa định danh dài hạn đó, và hoàn toàn không bao giờ tồn tại một thế lực thực thể thứ ba nào khác có quyền can thiệp vào.

Nếu như quy trình kiểm tra thao tác xác thực ngoài băng này bị người sử dụng lơ là bỏ qua một cách thiếu trách nhiệm, thì các thực thể cá nhân tham gia vào mạng lưới giao tiếp liên lạc sẽ vĩnh viễn không bao giờ có thể có được bất kỳ một bằng chứng đảm bảo toán học xác thực mật mã nào về danh tính thực sự trần trụi của cái con người mà mình đang trực tiếp tương tác gửi gắm thông điệp; khi đó, mặc dù toàn bộ hệ thống cơ chế mã hóa bảo vệ vỏ bọc nội dung vẫn sẽ tiếp tục duy trì trạng thái hoạt động vận hành trơn tru hoàn hảo, nhưng tuyệt nhiên không một ai trong số họ có thể tự tin khẳng định một cách vô cùng chắc chắn rằng khối lượng nội dung tài liệu nhạy cảm đó đang thực sự được hệ thống viễn thông vận chuyển định tuyến và chuyển phát đến đúng chính xác cái địa chỉ người nhận mong muốn chứ không phải là đang tự ném thông tin vào tay một kẻ gian đang tiến hành hành vi mạo danh lừa đảo tinh vi.

### Khóa tạm thời và vai trò thiết lập tính bảo mật chuyển tiếp trong phiên giao tiếp

Đối lập hoàn toàn với tính chất trường tồn và kiên cố vĩnh viễn của những chiếc khóa nhận dạng dài hạn, thành phần khóa công khai thứ hai tham gia vào ma trận đại số của giao thức X3DH mang tên gọi là khóa tạm thời của người gửi, thường được giới phân tích kỹ thuật quy định bằng ký hiệu viết tắt là EKA.

Sự ra đời của chiếc khóa công khai tạm thời này hoàn toàn không tuân theo bất kỳ một chu kỳ tạo lập định sẵn nào, mà nó được hệ thống phần mềm ứng dụng trên thiết bị vi tính của thực thể Mỹ Anh tính toán và sinh ra một cách chớp nhoáng, hoàn toàn ngẫu nhiên và mới mẻ cho từng phiên bản khởi tạo thỏa thuận đàm phán khóa độc lập.

Bản chất phù du và vòng đời tồn tại cực kỳ ngắn ngủi của chiếc khóa EKA này chính là nguồn cội toán học vững chắc nhất để kiến tạo nên một trong những đặc tính an ninh mạng thiêng liêng và quan trọng bậc nhất của kỷ nguyên truyền thông hiện đại: Tính bảo mật chuyển tiếp vô song. Ngay tại khoảnh khắc mà toàn bộ hệ thống các hàm thuật toán trao đổi khóa Diffie – Hellman đã thực thi tính toán xong xuôi và dải khóa phiên bí mật chung SK đã được hệ thống dẫn xuất thành công, phần mềm thiết bị của Mỹ Anh sẽ lập tức kích hoạt một lệnh hệ thống yêu cầu nhân hệ điều hành phải xóa sổ và tiêu hủy một cách triệt để vĩnh viễn chiếc khóa riêng tư tạm thời tương ứng với khóa công khai EKA ra khỏi mọi không gian phân vùng bộ nhớ vật lý nội bộ.

Hành động tự hủy dữ liệu không hề khoan nhượng này cam đoan một cách chắc chắn tuyệt đối rằng, ngay cả khi thiết bị phần cứng của Mỹ Anh không may bị các cơ quan chức năng tiến hành tịch thu hoặc bị các nhóm tin tặc đánh cắp và thỏa hiệp toàn diện trong tương lai, thì vĩnh viễn không một thế lực nào có thể sử dụng các công cụ trích xuất bộ nhớ để tìm lại được chiếc khóa riêng tư EKA đó, qua đó biến mọi nỗ lực nhằm tính toán tái tạo lại các dải khóa trung gian DH3 và DH4 trở thành một nhiệm vụ toán học bất khả thi hoàn toàn, giúp bảo vệ vững chắc nội dung của toàn bộ các gói tin nhắn lịch sử đã từng được gửi đi trong quá khứ.

Nếu chúng ta đặt chiếc khóa tạm thời EKA lên bàn cân phân tích học thuật để đối chiếu trực diện với chiếc khóa nhận dạng IKA, chúng ta sẽ lập tức chiêm ngưỡng được một bức tranh kiến trúc hệ thống phân tầng bảo mật vô cùng tinh xảo, nơi mà sự tĩnh lặng tuyệt đối được kết hợp hài hòa với tính biến động không ngừng nghỉ.

Khóa nhận dạng IKA mang đến một điểm tựa vững chãi về mặt danh tính vật lý con người, giúp cho đối tác tiếp nhận thông tin có thể tự tin xác nhận được nguồn cội xuất xứ của gói tin mạng, nhưng chính sự tĩnh lặng không biến đổi của IKA lại vô tình biến nó trở thành một điểm yếu tiềm tàng, một mục tiêu tĩnh hấp dẫn béo bở cho các hệ thống siêu máy tính giải mã công suất lớn nếu như nó bị kẻ thù nhắm tới rình rập thu thập dữ liệu trong một khoảng thời gian dài hàng năm trời.

Chính vì lẽ đó, sự can thiệp bổ sung của chiếc khóa tạm thời EKA vào bên trong hệ thống cấu trúc phương trình trao đổi khóa đóng vai trò như một bức màn nhiễu loạn động học hoàn hảo, liên tục thay đổi và biến thiên ngẫu nhiên theo từng phiên kết nối liên lạc vô tuyến, trực tiếp phá vỡ đi mọi nỗ lực thiết lập mô hình học máy phân tích xác suất thống kê định hướng của các nhóm tin tặc.

Việc hệ thống kết hợp đồng thời cả hai loại khóa này vào trong cùng một tiến trình đàm phán bảo mật đã mang đến một điểm cân bằng lý tưởng tuyệt mỹ: Hệ thống vừa có đủ năng lực để duy trì sự đảm bảo tính xác thực nguồn gốc thông tin không thể chối cãi thông qua hàm tính toán DH1, lại vừa đồng thời kiến tạo nên được một tấm khiên bảo vệ sự riêng tư cách ly tuyệt đối về mặt chiều dài thời gian thông qua sự biến mất vĩnh viễn của các hàm tính toán DH3 và DH4.

Sự phân công nhiệm vụ lao động mật mã học cực kỳ rạch ròi và tinh tế này chính là minh chứng rõ ràng đanh thép nhất cho thấy trí tuệ uyên bác của đội ngũ kỹ sư kiến trúc sư, những người đã khéo léo biến những sự hạn chế yếu điểm của từng loại hình thuật toán khóa công khai riêng lẻ trở thành một sức mạnh phòng thủ tổng hợp vô địch khi chúng được liên kết vận hành đồng bộ cùng nhau.

Hơn thế nữa, tính chất tạm thời của dải khóa công khai EKA còn mang lại một lợi thế kỹ thuật vô cùng to lớn trong việc giải quyết bài toán chống lại các chiến dịch tấn công mạo danh danh tính và các phương thức nghe lén thụ động trên không gian hạ tầng mạng lưới vô tuyến công cộng. Trong một kịch bản giả định khi mà một kẻ tấn công đứng giữa kênh truyền sở hữu năng lực đánh chặn toàn bộ các gói dữ liệu vô tuyến bay lơ lửng trong không gian mạng, chúng hoàn toàn có thể dễ dàng sao chép và lưu trữ lại được phần cấu trúc bề mặt của chiếc khóa EKA khi khối dữ liệu này đang trên đường di chuyển từ thiết bị của Mỹ Anh đến máy chủ trung tâm viễn thông.

Tuy nhiên, vì bản thân cấu trúc toán học của thuật toán Diffie – Hellman yêu cầu bắt buộc kẻ tấn công phải sở hữu được chiếc khóa riêng tư tương ứng ẩn giấu sâu bên trong thiết bị vật lý thì mới có thể tính toán ra được kết quả cuối cùng, nên việc chỉ đơn thuần nắm giữ trong tay phần khóa công khai EKA bề nổi rốt cuộc hoàn toàn không mang lại bất kỳ một giá trị giải mã thông tin thực tiễn nào.

Đáng chú ý hơn, vì chiếc khóa EKA này được thiết bị tạo ra một cách hoàn toàn độc lập và không hề bị ràng buộc hay mang theo bất kỳ một đặc điểm nhận dạng toán học nào có liên quan đến khóa định danh IKA, nên những kẻ giám sát mạng viễn thông hoàn toàn không có cách nào để có thể trực tiếp liên kết hoặc chứng minh được sự liên quan giữa phiên bản khóa tạm thời đang truyền tải đó với danh tính cá nhân thực sự của thực thể Mỹ Anh ngoài đời thực.

Thuộc tính ngụy trang danh tính tuyệt vời và không lưu vết này đã góp phần củng cố thêm một cách vô cùng vững chắc cho nguyên lý khả năng phủ nhận ngoại tuyến của toàn bộ hệ thống giao thức mạng, đảm bảo rằng mọi cá nhân công dân số đều có quyền tự do khởi tạo và tiến hành đàm phán các phiên liên lạc trao đổi thông tin bí mật mà không bao giờ phải lo sợ về việc sẽ vô tình để lại bất kỳ một bằng chứng kỹ thuật số điện tử nào có khả năng bị truy vết ngược trở lại để chống lại chính họ trong các bối cảnh pháp lý dân sự tương lai.

### Khóa tiền ký định kỳ và lá chắn chống lại sự can thiệp từ hệ thống máy chủ

Bên cạnh những lớp bảo vệ mang tính chất vĩnh cửu như khóa nhận dạng, hệ thống giao thức X3DH còn triển khai một tuyến phòng thủ trung hạn vô cùng tinh vi mang tên gọi là khóa tiền ký, thường được cộng đồng các nhà phát triển phần mềm định danh bằng cụm ký hiệu SPKB. Khác biệt với sự ổn định tĩnh lặng bất biến của chiếc khóa IKB hay sự phù du tan biến nhanh chóng của khóa EKA, chiếc khóa tiền ký SPKB này được thiết bị vi tính của thực thể Đan Nguyên thiết lập và quản lý dựa trên một cơ chế vòng đời luân chuyển định kỳ vô cùng nghiêm ngặt, thông thường sẽ được hệ thống phần mềm ép buộc tự động tiến hành quá trình tạo mới và thay thế liên tục sau mỗi một khoảng thời gian chu kỳ kéo dài một tuần lễ hoặc tối đa là một tháng.

Mỗi khi hệ thống đến hạn chu kỳ và khởi tạo ra một chiếc khóa SPKB hoàn toàn mới, một quy trình bảo mật cốt lõi mang tính chất sống còn sẽ ngay lập tức được hệ điều hành kích hoạt: Chiếc khóa SPKB mới toanh này bắt buộc phải được đưa qua một hàm thuật toán mã hóa dữ liệu đặc thù, sau đó sẽ được thiết bị sử dụng chính chiếc khóa riêng tư của cụm khóa nhận dạng dài hạn IKB để tiến hành thực thi việc ký kết và đóng dấu một khối chữ ký số điện tử mật mã học vô cùng phức tạp lên trên bề mặt cấu trúc của nó.

Toàn bộ khối lượng gói dữ liệu bao gồm chiếc khóa công khai SPKB mới và khối chữ ký số điện tử đi kèm này sau đó mới được hệ thống cấp phép đẩy lên và lưu trữ tại các trạm máy chủ định tuyến trung gian, sẵn sàng chờ đợi phục vụ cho các yêu cầu khởi tạo liên lạc đàm phán khóa từ phía các đối tác người dùng mạng lưới.

Sự hiện diện và tồn tại bắt buộc của khối chữ ký số điện tử này hoàn toàn không phải là một bước thao tác kỹ thuật dư thừa làm lãng phí băng thông truyền tải mạng, mà thực chất nó chính là một thanh gươm sắc bén nhất được các nhà thiết kế hệ thống trang bị nhằm mục đích đập tan hoàn toàn mọi tham vọng thao túng cấu trúc gói dữ liệu đàm phán khóa từ phía một hệ thống máy chủ đám mây độc hại hoặc bị tin tặc kiểm soát.

image: https://nhavan.org/anh/van/mat-ma-hoc-03.jpg

Hãy cùng phân tích một cách thấu đáo và sâu sắc về một kịch bản tấn công mạng viễn thông giả định, nơi mà một cỗ máy chủ định tuyến trung tâm đã bị các thế lực thù địch xâm nhập chiếm quyền điều khiển và đang cố gắng thực thi một cuộc tấn công bảo mật chuyển tiếp ở mức độ yếu nhằm mục đích nghe lén luồng thông tin.

Hệ thống máy chủ độc hại này hoàn toàn có thể tự mình sinh ra một chiếc khóa giả mạo, tạm gọi là khóa SPKB phẩy, và âm thầm tiến hành việc đánh tráo, thay thế chiếc khóa SPKB hợp lệ gốc của thực thể Đan Nguyên bằng chiếc khóa giả mạo do chính nó đang nắm giữ chiếc khóa riêng tư bí mật.

Nếu như trong thiết kế kiến trúc của giao thức X3DH hoàn toàn không có sự tồn tại của cơ chế chữ ký số bảo vệ, thiết bị phần cứng của thực thể Mỹ Anh sẽ ngây thơ tải về chiếc khóa giả mạo SPKB phẩy này và sử dụng nó để làm cơ sở tham số toán học trực tiếp tính toán ra dải khóa phiên bí mật chung SK.

Hậu quả thảm khốc của cuộc tấn công này là hệ thống máy chủ độc hại đó, nhờ vào việc sở hữu chiếc khóa riêng tư của SPKB phẩy, cũng sẽ hoàn toàn có khả năng tự mình tính toán và dịch ngược ra được chính xác dải khóa phiên SK đó, từ đó tự do ngang nhiên mở toang cánh cửa giải mã và đọc trộm toàn bộ nội dung của những gói tin nhắn riêng tư truyền tải trên mạng.

Tuy nhiên, nhờ vào sự tồn tại uy lực của bức tường thành chữ ký số điện tử, âm mưu tấn công tinh vi này đã bị chặn đứng và đập tan hoàn toàn ngay từ trong trứng nước; bởi lẽ, khi hệ thống máy chủ độc hại cố tình đẩy chiếc khóa giả mạo SPKB phẩy xuống cho thiết bị của Mỹ Anh, nó hoàn toàn không có cách nào để có thể ngụy tạo và làm giả ra được một khối chữ ký số điện tử hợp lệ của khóa nhận dạng IKB đính kèm theo chiếc khóa giả mạo đó.

Ngay tại thời điểm thiết bị phần mềm của Mỹ Anh tiến hành bước xác minh thuật toán chữ ký đầu tiên, hệ thống sẽ lập tức phát hiện ra sự bất đồng bộ dữ liệu nghiêm trọng, qua đó tự động kích hoạt tín hiệu báo động đỏ, kiên quyết từ chối thực thi toàn bộ các bước tính toán thỏa thuận khóa tiếp theo và lập tức cắt đứt mọi kết nối mạng, bảo vệ an toàn tuyệt đối cho luồng dữ liệu thông tin trước sự phản bội trắng trợn của hệ thống nền tảng cơ sở hạ tầng đám mây.

Bên cạnh vai trò cốt lõi trong việc chống lại sự can thiệp từ hệ thống máy chủ, chiến lược luân chuyển định kỳ thay mới vòng đời của các dải khóa tiền ký SPKB còn đóng góp một phần công lao vô cùng to lớn vào việc củng cố và gia tăng thêm một lớp phòng thủ bảo mật chuyển tiếp thời gian cực kỳ hiệu quả cho toàn bộ kiến trúc mạng lưới liên lạc viễn thông.

Mặc dù tính năng bảo mật chuyển tiếp tuyệt đối mạnh mẽ nhất của hệ thống vốn dĩ được giao phó cho chiếc khóa tiền một lần, thế nhưng trong những điều kiện môi trường thực tế mạng khắc nghiệt khi mà kho dự trữ các dải khóa một lần trên máy chủ đã hoàn toàn cạn kiệt, thì chiếc khóa SPKB này sẽ lập tức phải đứng lên gánh vác toàn bộ trọng trách duy trì ranh giới bảo vệ chống rò rỉ dữ liệu lịch sử.

Theo những khuyến cáo hướng dẫn triển khai kỹ thuật chuẩn mực, sau khi thực thể Đan Nguyên thực hiện thao tác tải lên hệ thống máy chủ đám mây một chiếc khóa SPKB hoàn toàn mới, thiết bị điện thoại thông minh của anh ta vẫn sẽ chủ động giữ lại và lưu trữ chiếc khóa riêng tư của phiên bản khóa SPKB cũ trong một khoảng thời gian trễ dung sai vô cùng ngắn hạn, thường là vài ngày, nhằm mục đích đảm bảo hệ thống vẫn có khả năng tiếp nhận và giải mã thành công những luồng thông điệp tin nhắn ban đầu đã bị hệ thống viễn thông làm chậm trễ truyền tải.

Ngay sau khi khoảng thời gian trễ an toàn này chính thức kết thúc, nhân hệ điều hành phần mềm sẽ lập tức thực thi một lệnh xóa vĩnh viễn không thể phục hồi đối với chiếc khóa riêng tư SPKB cũ đó, qua đó đảm bảo một cách chắc chắn rằng dù cho bản thân thiết bị di động của Đan Nguyên có bị kẻ gian đánh cắp và bẻ khóa xâm nhập trực tiếp vào bộ nhớ ngay trong ngày hôm sau, thì toàn bộ khối lượng các phiên giao tiếp nhắn tin đàm thoại đã từng được mã hóa sử dụng bằng chiếc khóa SPKB cũ đó trong quá khứ cũng sẽ vĩnh viễn chìm vào bóng tối và không bao giờ có thể bị hệ thống máy tính khôi phục tính toán lại được nữa.

Quy trình quản lý vòng đời luân chuyển khóa vô cùng chặt chẽ và khắt khe này chính là một yếu tố kỹ thuật tiên quyết giúp giới hạn một cách cực đoan nhất cửa sổ thời gian phơi bày rủi ro an ninh của toàn bộ hệ thống, đảm bảo rằng mọi sự cố lộ lọt thông tin khóa nếu có xảy ra rốt cuộc cũng chỉ có khả năng gây ảnh hưởng cục bộ đến một lượng rất nhỏ các đoạn hội thoại nằm trong một chu kỳ tuần lễ cụ thể, chứ không bao giờ có thể gây ra một thảm họa sụp đổ dây chuyền dẫn đến việc phơi bày toàn bộ kho tàng lịch sử thông tin giao tiếp riêng tư kéo dài hàng năm trời của một cá nhân người dùng.

### Khóa tiền một lần và mức độ bảo vệ an ninh cao nhất cho từng thông điệp

Nằm ở đỉnh cao chói lọi nhất của tháp kiến trúc bảo mật trong không gian đàm phán khóa bất đồng bộ, chiếc khóa tiền một lần, hay còn được các kỹ sư bảo mật định danh bằng cụm ký tự OPKB, chính là thứ vũ khí toán học tối thượng mang đến một sức mạnh phòng ngự an ninh tuyệt đối mạnh mẽ nhất cho toàn bộ hệ thống giao thức X3DH.

Đúng như tên gọi vô cùng trực quan và mang tính chất định nghĩa đặc thù của nó, mỗi một dải khóa công khai OPKB chỉ được hệ thống phần mềm cấp phép tham gia sử dụng để phục vụ cho đúng một phiên giao tiếp đàm phán thỏa thuận khóa duy nhất giữa hai thực thể trên mạng lưới, tuyệt đối không bao giờ có sự ngoại lệ hay tái sử dụng lại dưới bất kỳ hình thức nào.

Trong tiến trình chuẩn bị cơ sở hạ tầng giao tiếp ban đầu, thiết bị vi tính cá nhân của thực thể Đan Nguyên sẽ tiến hành vận hành các thuật toán sinh số giả ngẫu nhiên vô cùng phức tạp để khởi tạo ra một kho tàng dự trữ khổng lồ chứa đựng hàng trăm hoặc thậm chí hàng ngàn chiếc khóa công khai OPKB hoàn toàn khác biệt nhau, sau đó đóng gói và đẩy toàn bộ danh sách này lên hệ thống trạm máy chủ định tuyến trung gian.

Điểm mấu chốt tạo nên cơ chế vận hành độc đáo của loại khóa này nằm ở chính sách phân phối dữ liệu khắt khe của hệ thống máy chủ: Mỗi khi có một thiết bị phần cứng của người khởi xướng như Mỹ Anh tiến hành kết nối mạng và đưa ra yêu cầu truy xuất gói khóa tiền để bắt đầu liên lạc, máy chủ trung tâm sẽ rút ra đúng một chiếc khóa OPKB duy nhất từ trong kho lưu trữ của Đan Nguyên để gửi đi, và ngay lập tức tại khoảnh khắc đó, hệ thống cơ sở dữ liệu đám mây sẽ thực thi lệnh xóa sổ vĩnh viễn phần khóa công khai OPKB vừa được cấp phát đó ra khỏi danh sách quản lý, đảm bảo một cách chắc chắn tuyệt đối rằng chiếc khóa đó sẽ không bao giờ được phân phối lại cho bất kỳ một luồng truy vấn nào khác trong tương lai.

Sự nghiêm ngặt cực đoan trong quy trình tiêu thụ tài nguyên khóa một lần này chính là hạt nhân cốt lõi kiến tạo nên một tấm khiên bảo vệ sự riêng tư số hóa tuyệt đối, chống lại mọi âm mưu khai thác lỗ hổng và phát lại các gói tin tấn công thông qua đường truyền mạng lưới vô tuyến cáp quang.

Sức mạnh vĩ đại nhất và cũng là giá trị học thuật vô giá nhất mà khối lượng khóa tiền một lần OPKB đóng góp vào bên trong ma trận phương trình đại số của giao thức X3DH chính là khả năng cung cấp một tính chất bảo mật chuyển tiếp ở cấp độ tối đa hoàn hảo nhất thông qua việc tham gia trực tiếp vào quá trình tính toán của hàm phép toán DH4.

Bằng cách đưa chiếc khóa tạm thời ngẫu nhiên EKA của phía người khởi tạo tiến hành trao đổi toán học với chiếc khóa chỉ dùng đúng một lần duy nhất OPKB của phía người tiếp nhận, hệ thống thuật toán phần mềm đã thành công tạo ra một dải dữ liệu trung gian vô cùng nhạy cảm và hoàn toàn không thể bị dịch ngược hay suy diễn logic từ bất kỳ một bộ tham số tĩnh nào khác trên toàn bộ hệ thống mạng.

Ngay khi thiết bị vi tính của thực thể Đan Nguyên tiếp nhận thành công gói thông điệp mã hóa ban đầu, thực hiện trích xuất tham số, chạy hàm giải mã thông tin và hoàn tất trọn vẹn tiến trình đồng bộ hóa khóa phiên bí mật chung SK, nhân hệ điều hành nền tảng sẽ không chần chừ mà ngay lập tức thực thi một thao tác an ninh mạng mang tính chất quyết định sinh tử: Kích hoạt ghi đè dữ liệu và xóa sổ triệt để vĩnh viễn chiếc khóa riêng tư OPKB tương ứng đó ra khỏi toàn bộ mọi ngóc ngách của phân vùng không gian bộ nhớ lưu trữ vật lý của chiếc điện thoại di động.

Từ ngay chính thời khắc sự kiện tự hủy an ninh đó diễn ra trở đi, một bức tường lửa cách ly chiều dài thời gian vĩnh cửu đã chính thức được hệ thống thiết lập thành công: Không một ai, kể cả là một tổ chức tình báo sở hữu những cỗ máy tính lượng tử tiên tiến nhất, và thậm chí là kể cả chính bản thân thực thể Đan Nguyên nếu bị ép buộc cung cấp lại dữ liệu, có thể nào có đủ khả năng để phục hồi và tính toán tái tạo lại được giá trị của hàm DH4 đó nữa.

Nhờ vào cơ chế hủy diệt bằng chứng toán học vô cùng sắc bén này, hệ thống cam đoan một cách đanh thép rằng ngay cả trong những kịch bản ác mộng kinh hoàng nhất, khi mà toàn bộ chiếc khóa nhận dạng IKB thiêng liêng lẫn tất cả mọi dải khóa tiền ký SPKB của Đan Nguyên đều không may bị các nhóm tin tặc đánh cắp và xâm phạm thỏa hiệp thành công, thì dải khóa phiên bí mật chung SK của cái cuộc đàm thoại đã từng sử dụng chiếc khóa OPKB đó vẫn vĩnh viễn nằm ngoài tầm với và an toàn bất khả xâm phạm trước mọi nỗ lực phân tích giải mã của chúng.

Tuy nhiên, trong quá trình triển khai vận hành thực tế của các siêu ứng dụng viễn thông quy mô toàn cầu, việc duy trì một nguồn cung cấp tài nguyên khóa OPKB dồi dào và liên tục không ngừng nghỉ luôn luôn là một bài toán kỹ thuật chứa đựng vô vàn sự đánh đổi và những giới hạn phần cứng không thể tránh khỏi.

Sẽ luôn có những thời điểm gián đoạn định mệnh xảy ra, chẳng hạn như khi thiết bị điện thoại thông minh của thực thể Đan Nguyên bị rơi vào tình trạng mất kết nối mạng internet dài hạn do di chuyển vào vùng sâu vùng xa, khiến cho ứng dụng phần mềm hoàn toàn không thể chủ động thực hiện quá trình tạo mới và tải bổ sung kịp thời các dải khóa OPKB lên trên hệ thống máy chủ đám mây, dẫn đến một hệ quả tất yếu là kho dự trữ khóa một lần của anh ta sẽ dần dần bị vơi đi và cuối cùng rơi vào trạng thái cạn kiệt hoàn toàn trắng tay.

Đứng trước tình huống khủng hoảng thiếu hụt tài nguyên mật mã này, bản thiết kế kiến trúc thông minh của giao thức X3DH hoàn toàn không hề chọn cách cứng nhắc báo lỗi sụp đổ hệ thống hay đóng băng toàn bộ khả năng giao tiếp của người dùng; thay vào đó, hệ thống phần mềm sẽ kích hoạt một cơ chế linh hoạt vô cùng tinh tế, cho phép máy chủ trung tâm tiến hành phân phối các gói khóa tiền định mà hoàn toàn không cần phải có sự hiện diện bắt buộc của bất kỳ chiếc khóa OPKB nào bên trong đó.

Khi tiếp nhận gói dữ liệu khuyết thiếu này, thiết bị khởi tạo của Mỹ Anh vẫn sẽ tiếp tục thực thi tiến trình đàm phán khóa một cách trơn tru bình thường, nhưng thay vì sử dụng bốn hàm đại số, hệ thống sẽ chỉ tiến hành tính toán ba hàm Diffie – Hellman cơ sở là DH1, DH2 và DH3 để tổng hợp ra khóa phiên bí mật chung SK.

Đây chính là một sự đánh đổi kiến trúc có chủ đích vô cùng sâu sắc của giới chuyên gia bảo mật: Họ sẵn sàng chấp nhận việc hy sinh và làm suy giảm đi một phần nhỏ mức độ mạnh mẽ tối đa của đặc tính bảo mật chuyển tiếp hoàn hảo để đổi lấy một sự đảm bảo tuyệt đối về khả năng duy trì tính liên tục khả dụng của luồng kênh giao tiếp viễn thông, đảm bảo rằng những dòng chảy thông tin đàm thoại quan trọng trong xã hội số vẫn luôn luôn được truyền tải thông suốt ngay cả khi hệ thống cơ sở hạ tầng mạng đang phải đối mặt với tình trạng thiếu hụt tài nguyên mật mã dự trữ một cách trầm trọng.

## Ba giai đoạn thiết lập phiên

Để có thể biến những khái niệm phương trình đại số học trừu tượng trở thành một hệ thống nền tảng phần mềm có khả năng kết nối hàng tỷ thiết bị thông minh trên toàn cầu, giao thức trao đổi khóa X3DH đã được các nhà kiến trúc sư thiết kế chia nhỏ thành một chuỗi quy trình vận hành vô cùng nhịp nhàng, bao gồm ba giai đoạn hoạt động cốt lõi mang tính chất tuần tự nhưng lại hoàn toàn độc lập với nhau về mặt chiều dài thời gian kết nối thực tế.

Ba chặng đường mật mã học này bao gồm: Giai đoạn đầu tiên là việc người tiếp nhận chủ động công bố các gói dữ liệu khóa tiền định lên hệ thống mạng lưới máy chủ; giai đoạn thứ hai là khoảnh khắc người khởi xướng tiến hành truy xuất thông tin, xử lý tính toán khóa phiên và gửi đi các gói tin nhắn mã hóa ban đầu; và giai đoạn cuối cùng là khi thiết bị đích tiếp nhận được gói thông điệp, thực thi các bước giải mã đối chiếu và hoàn tất trọn vẹn toàn bộ tiến trình đồng bộ hóa hệ thống đàm phán khóa.

image: https://nhavan.org/anh/van/giao-thuc-x3dh-01.jpg

Tính đột phá mang tầm vóc cách mạng lịch sử nhất của quy trình kiến trúc ba bước này hoàn toàn nằm ở tính chất bất đồng bộ sâu sắc của nó; giai đoạn công bố khóa của người tiếp nhận hoàn toàn có thể được thực thi thành công từ trước đó hàng tháng trời ròng rã, trong khi giai đoạn người khởi xướng gửi đi gói tin ban đầu lại có thể diễn ra vào đúng cái khoảnh khắc mà chiếc điện thoại của người nhận đang bị tắt nguồn hoàn toàn, và giai đoạn giải mã cuối cùng rốt cuộc chỉ được kích hoạt khi mà người nhận kết nối mạng trực tuyến trở lại sau một khoảng thời gian gián đoạn vô định.

Việc đi sâu vào phân tích mổ xẻ từng thao tác lệnh kỹ thuật chi tiết của hệ thống phần mềm tại mỗi một giai đoạn sẽ giúp chúng ta thấu hiểu một cách cặn kẽ và chân thực nhất về cái cách mà các thuật toán toán học đã phối hợp đan xen với nhau như thế nào để kiến tạo nên một tấm khiên bảo vệ bất khả xâm phạm cho mọi ứng dụng giao tiếp nhắn tin hiện đại.

### Giai đoạn công bố gói khóa tiền và thiết lập trạng thái sẵn sàng đón nhận kết nối

Điểm khởi thủy đầu tiên và cũng là nền tảng cơ sở dữ liệu quan trọng nhất để toàn bộ hệ thống cỗ máy giao thức X3DH có thể bắt đầu chuyển động chính là giai đoạn thực thể người tiếp nhận thông tin, giả định là Đan Nguyên, tiến hành đóng gói và công bố hàng loạt các tập hợp bộ khóa công khai elliptic của mình lên trên nền tảng cơ sở hạ tầng đám mây của hệ thống máy chủ trung tâm.

Tiến trình chuẩn bị hậu cần kỹ thuật này hoàn toàn không phải là một công việc đơn giản, mà nó yêu cầu thiết bị điện thoại thông minh của Đan Nguyên phải vận hành hết công suất vi xử lý để biên dịch và tạo ra một gói dữ liệu vô cùng phức tạp bao gồm: Chiếc khóa nhận dạng định danh dài hạn thiêng liêng IKB, chiếc khóa tiền ký định kỳ SPKB kèm theo một khối lượng chữ ký số điện tử dày đặc được tạo ra bằng cách lấy khóa riêng tư của IKB ký xác nhận trực tiếp lên trên cấu trúc mã hóa của SPKB, và cuối cùng là một bản danh sách trải dài chứa đựng hàng trăm hoặc hàng ngàn những chiếc khóa tiền một lần OPKB hoàn toàn khác biệt nhau.

Toàn bộ khối lượng gói tài nguyên mật mã khổng lồ này sau khi được định dạng theo đúng chuẩn cấu trúc quy định sẽ được ứng dụng phần mềm đẩy lên lưu trữ một cách an toàn tại các cơ sở dữ liệu của trạm máy chủ định tuyến mạng, trực tiếp đánh dấu hoàn tất quá trình thiết lập trạng thái sẵn sàng đón nhận mọi yêu cầu khởi tạo liên lạc đàm phán khóa từ bất kỳ một cá nhân người dùng nào đang hoạt động trên hệ sinh thái mạng lưới viễn thông.

Cấu trúc thiết kế đóng gói dữ liệu độc đáo và thông minh này đã xuất sắc đưa ra lời giải đáp trọn vẹn cho bài toán nghịch lý cơ bản nhất của môi trường giao tiếp viễn thông bất đồng bộ: Nó cung cấp đầy đủ mọi nguyên liệu vật liệu toán học cần thiết nhất cho người khởi tạo để họ có thể tự do tiến hành tính toán đàm phán ra các dải khóa phiên bí mật chung vô cùng an toàn, mà tuyệt đối không bao giờ phải cần đến sự hiện diện xác nhận trực tuyến ngay tại thời điểm đó của phía người tiếp nhận thông tin.

Đứng từ góc độ phân tích của một nhà quản trị mô hình rủi ro an ninh mạng, vai trò của hệ thống trạm máy chủ định tuyến đám mây trong giai đoạn công bố thông tin dữ liệu này được thể hiện rõ nét như một kho lưu trữ phân phối vô cùng thụ động và hoàn toàn mù lòa về mặt tri thức giải mã toán học. Máy chủ mạng viễn thông chỉ được hệ thống người dùng tin tưởng giao phó cho trách nhiệm cất giữ và bảo quản phần cấu trúc bề mặt của các chiếc khóa công khai, hoàn toàn không bao giờ được phép tiếp cận hay nắm giữ bất kỳ một mảnh dữ liệu nhạy cảm nào liên quan đến các chiếc khóa riêng tư tương ứng đang được bảo vệ giấu kín đằng sau bức tường lửa nội bộ của các thiết bị phần cứng điện thoại di động thông minh cá nhân.

Chính vì sự thiếu hụt hoàn toàn về mặt tài nguyên khóa riêng tư này, dù cho bản thân hệ thống máy chủ đám mây có sở hữu một khả năng tính toán điện toán lượng tử mạnh mẽ đến mức khủng khiếp như thế nào đi chăng nữa, thì nó cũng vĩnh viễn không bao giờ có thể tự mình khởi chạy hay thực thi được bất kỳ một phép toán trao đổi đàm phán khóa Diffie – Hellman nào để tiến hành nghe lén hay giải mã nội dung của các luồng thông tin truyền tải.

Hơn thế nữa, sự hiện diện bắt buộc không thể thiếu của khối chữ ký số điện tử do chiếc khóa định danh IKB đóng dấu trực tiếp lên trên chiếc khóa tiền ký SPKB đã kiến tạo nên một sợi dây xích liên kết toán học vô hình nhưng lại cực kỳ vững chắc, ràng buộc một cách chặt chẽ không thể tách rời giữa các khối dữ liệu khóa tiền định kỳ vô tri vô giác đó với một danh tính cá nhân con người đã được xác thực từ trước.

Chữ ký giúp người gửi kiểm tra khóa công bố trước có khớp với khóa định danh đã nhận hay không. Việc xác nhận khóa định danh thực sự thuộc về người mình muốn liên lạc vẫn là một câu hỏi riêng.

Số khóa dùng một lần trên máy chủ sẽ giảm dần mỗi khi có người lấy một gói khóa để bắt đầu phiên mới.

Thiết bị của Đan Nguyên có thể kiểm tra định kỳ và bổ sung khóa khi cần. [Đặc tả X3DH](https://signal.org/docs/specifications/x3dh/) không bắt điện thoại chạy nền liên tục để theo dõi số lượng khóa còn lại.

Khóa công bố trước có chữ ký cũng được thay theo định kỳ. Thiết bị có thể giữ khóa riêng cũ thêm một thời gian để xử lý những tin mở phiên đã gửi trước lúc thay khóa nhưng đến muộn.

Nếu máy chủ đã hết khóa dùng một lần thì sao? Theo X3DH, máy chủ vẫn trả các khóa còn lại trong gói. Bên gửi có thể mở phiên mà không có thành phần tùy chọn ấy.

### Giai đoạn thiết bị khởi tạo truy xuất dữ liệu và gửi đi thông điệp mã hóa ban đầu

Khi một thực thể người dùng mạng đóng vai trò chủ động, giả định là Mỹ Anh, đưa ra quyết định muốn tiến hành khởi tạo một kênh luồng kết nối đàm thoại mã hóa bảo mật với đối tác của mình, thiết bị phần mềm ứng dụng của cô ấy sẽ lập tức bước vào giai đoạn thứ hai của quy trình giao thức bằng cách gửi đi một tín hiệu yêu cầu kết nối truy xuất dữ liệu gói khóa tiền định hướng thẳng đến hệ thống trạm máy chủ đám mây trung gian.

Ngay sau khi hệ thống cơ sở hạ tầng mạng viễn thông phản hồi và trả về thành công một gói tài nguyên mật mã bao gồm chiếc khóa nhận dạng IKB, chiếc khóa tiền ký SPKB kèm theo khối chữ ký số điện tử của nó, và có thể kèm theo cả một chiếc khóa tiền một lần OPKB tùy thuộc vào tình trạng tồn kho, bộ vi xử lý trung tâm của chiếc điện thoại di động sẽ không vội vàng tiến hành đàm phán ngay mà lập tức kích hoạt một bước kiểm tra phòng thủ an ninh mang tính chất sống còn.

Phần mềm sẽ sử dụng một tập lệnh toán học phức tạp để tiến hành rà soát, mổ xẻ và xác minh một cách cực kỳ khắt khe tính toàn vẹn hợp lệ của khối chữ ký số điện tử đang được đính kèm trên chiếc khóa SPKB bằng cách đối chiếu trực tiếp với phần thông tin xác thực từ chiếc khóa định danh IKB.

Nếu như quá trình chạy thuật toán xác minh xác suất thống kê này vô tình phát hiện ra bất kỳ một sự sai lệch nào dù là nhỏ bé nhất hoặc kết quả trả về là thất bại thảm hại, thiết bị hệ thống của Mỹ Anh sẽ đưa ra một phản ứng phòng vệ cực đoan: Lập tức hủy bỏ ngay mọi tiến trình thực thi giao thức tiếp theo, báo cáo mã lỗi sụp đổ kỹ thuật và kiên quyết cắt đứt toàn bộ mọi luồng định tuyến kết nối mạng liên lạc, bởi lẽ đó chính là một bằng chứng điện tử rõ ràng đanh thép nhất tố cáo rằng hệ thống máy chủ mạng trung gian đã bị thỏa hiệp đen tối và đã cố tình thực hiện hành vi can thiệp trái phép, đánh tráo hoặc làm giả mạo các tệp tin gói khóa tiền định nhằm mục đích phục vụ cho một âm mưu tấn công lừa đảo đánh cắp dữ liệu tinh vi nhắm vào người sử dụng.

image: https://nhavan.org/anh/van/mat-ma-hoc-04.jpg

Sau khi đã vượt qua xuất sắc bài kiểm tra xác minh chữ ký số an ninh sơ bộ đầu tiên, thiết bị vi tính của thực thể Mỹ Anh sẽ bắt tay vào việc thực thi các bước biến đổi phương trình đại số học cốt lõi nhằm mục đích trực tiếp nhào nặn ra dải khóa phiên bí mật chung SK. Phần mềm hệ thống sẽ lập tức ra lệnh cho bộ vi xử lý tiến hành khởi tạo ra một cặp khóa công khai và khóa riêng tư tạm thời hoàn toàn mới tinh mang ký hiệu EKA, sau đó sẽ sử dụng hệ thống các tham số khóa công khai vừa truy xuất được từ máy chủ để đưa vào chạy liên hoàn một chuỗi bao gồm ba hoặc bốn phép tính toán đàm phán trao đổi khóa Diffie – Hellman hoạt động hoàn toàn độc lập và song song với nhau.

Cụ thể hơn về mặt chi tiết kỹ thuật số, hàm DH1 sẽ chịu trách nhiệm kết hợp chiếc khóa IKA với khóa SPKB, hàm DH2 sẽ hòa trộn chiếc khóa EKA với khóa IKB, hàm DH3 sẽ tiến hành phép toán giữa khóa EKA và khóa SPKB, và cuối cùng, nếu như gói dữ liệu mạng có cung cấp sẵn một chiếc khóa OPKB hợp lệ, hàm DH4 sẽ tiếp tục kết hợp khóa EKA với khóa OPKB này để hoàn tất bức tranh tổng thể đa chiều.

Bốn dải byte giá trị kết quả sinh ra từ các hàm đại số phức tạp này sau đó sẽ được hệ thống phần mềm nối đuôi lại với nhau theo một trật tự sắp xếp quy định vô cùng nghiêm ngặt, tạo thành một chuỗi dữ liệu nguyên liệu đầu vào đồ sộ khổng lồ để bơm thẳng vào trong ống dẫn của hàm dẫn xuất khóa dựa trên nền tảng hàm băm KDF, từ đó chiết xuất và kết tinh ra được thành quả cuối cùng là dải khóa phiên bí mật chung SK hoàn chỉnh, một chuỗi mã bảo vệ cực kỳ kiên cố mà vĩnh viễn không một tổ chức cá nhân nào trên thế giới có thể dịch ngược lại được nếu như không sở hữu đầy đủ toàn bộ các chiếc khóa riêng tư thành phần tương ứng đang giấu kín trên thiết bị.

Tại khoảnh khắc hệ trọng ngay sau khi dải khóa phiên bí mật chung SK vừa được hệ thống kết tinh tạo ra thành công bên trong không gian bộ nhớ tạm thời, nhân hệ điều hành nền tảng sẽ thực thi một hành động dọn dẹp vệ sinh an ninh mang tính chất bắt buộc: Ra lệnh xóa sổ và tiêu hủy triệt để vĩnh viễn chiếc khóa riêng tư tạm thời của EKA cùng với toàn bộ các chuỗi byte kết quả trung gian của các hàm DH1, DH2, DH3 và DH4 ra khỏi cấu trúc phân vùng bộ nhớ vật lý của chiếc máy điện thoại.

Việc triệt tiêu hoàn toàn các bằng chứng đại số vật lý sinh ra trong quá trình thiết lập giao tiếp này chính là một yếu tố nền tảng cốt lõi đảm bảo sự vững chắc tuyệt đối cho đặc tính bảo mật chuyển tiếp thời gian của toàn bộ hệ thống giao thức mạng.

Kế tiếp sau đó, thiết bị phần cứng sẽ bắt tay vào tính toán và tạo ra một khối dữ liệu liên kết bổ sung mang định danh AD bằng cách đem nối liền phần mã hóa chuỗi byte của khóa nhận dạng IKA với phần mã hóa chuỗi byte của khóa nhận dạng IKB, tạo thành một lớp rào chắn ngữ cảnh xác thực thứ hai vô cùng quan trọng.

Cuối cùng, để khép lại trọn vẹn giai đoạn khởi tạo đầy phức tạp này, phần mềm ứng dụng của Mỹ Anh sẽ tiến hành sử dụng dải khóa SK vừa tính toán được để mã hóa đoạn thông điệp văn bản giao tiếp ban đầu của mình thông qua một cơ chế thuật toán mã hóa xác thực kèm dữ liệu bổ sung AEAD, trong đó khối dữ liệu AD sẽ đóng vai trò trực tiếp làm tham số xác thực phụ trợ; toàn bộ khối bản mã đồ sộ vừa sinh ra này, kết hợp cùng với phần thông tin bề mặt của chiếc khóa IKA, chiếc khóa EKA và một chuỗi các mã số danh tính định danh chỉ rõ chính xác những chiếc khóa tiền định nào đã được sử dụng tham gia vào quá trình tính toán, sẽ được hệ thống đóng gói một cách cẩn trọng và đẩy thẳng vào đường truyền mạng lưới cáp quang viễn thông để chuyển phát bay đến địa chỉ của người nhận đích.

### Thiết bị nhận xử lý thông điệp mở đầu

Vượt qua hàng ngàn dặm không gian mạng cáp quang viễn thông đầy rẫy sự hỗn loạn và các luồng sóng nhiễu vô tuyến, khối thông điệp gói tin mã hóa ban đầu cuối cùng cũng tiếp cận và hạ cánh an toàn xuống thiết bị điện thoại thông minh của thực thể Đan Nguyên, chính thức kích hoạt giai đoạn cuối cùng của chuỗi tiến trình giao thức X3DH vô cùng tinh xảo.

Ngay khi hệ điều hành phát hiện và tiếp nhận được gói dữ liệu truyền tải mới này, bộ vi xử lý trung tâm sẽ lập tức hoạt động khởi chạy tiến trình phân tách và giải phẫu bề mặt phần tiêu đề siêu dữ liệu của gói tin, qua đó dễ dàng trích xuất và bóc tách ra được phần cấu trúc mã hóa bề mặt của chiếc khóa nhận dạng IKA cùng với chiếc khóa tạm thời EKA của phía thực thể người gửi.

Tiếp nối quy trình phân tích đó, ứng dụng phần mềm sẽ sử dụng các chuỗi mã số định danh đính kèm bên trong gói tin để đối chiếu, dò tìm và định vị một cách vô cùng chuẩn xác xem thực thể Mỹ Anh ngoài kia đã quyết định lựa chọn sử dụng đúng chiếc khóa tiền ký SPKB cụ thể nào và chiếc khóa tiền một lần OPKB tương ứng nào (nếu có) từ trong kho dự trữ khổng lồ của mình để tiến hành thực thi quá trình tính toán đàm phán khóa.

Bước xác định phương hướng tham số đầu vào này đóng một vai trò mang tính chất sống còn và quyết định sinh tử nhất đối với sự thành bại của toàn bộ quy trình giải mã hệ thống; bởi vì hệ điều hành máy tính bắt buộc phải xác định chính xác và tải đúng những chiếc khóa riêng tư bí mật tương ứng đang được cất giấu bảo vệ nghiêm ngặt bên trong phân vùng dữ liệu nội bộ thì mới có hy vọng tính toán và tái tạo lại được chính xác các hàm phương trình đại số, nếu xảy ra bất kỳ sự nhầm lẫn tải sai lệch khóa riêng tư nào, dù chỉ là một lỗi nhỏ nhặt nhất, thì kết quả dải khóa SK sinh ra sẽ lập tức hoàn toàn khác biệt và tiến trình giải mã bản mã cuối cùng sẽ dẫn đến một sự sụp đổ thất bại thảm hại không thể cứu vãn.

Được trang bị đầy đủ trong tay toàn bộ kho tàng vũ khí là các dải khóa riêng tư bí mật đã được lựa chọn tải về một cách chuẩn xác, thiết bị phần mềm của Đan Nguyên sẽ tự tin bước vào thao tác thực thi tính toán ngược lại toàn bộ chuỗi hệ thống các phương trình đại số đàm phán trao đổi khóa Diffie – Hellman và hàm dẫn xuất khóa theo đúng một trình tự diễn biến quy chuẩn y hệt như những gì thiết bị của Mỹ Anh đã từng làm trước đó, nhằm mục đích thu hồi lại được cùng một dải giá trị khóa phiên bí mật chung SK.

Toàn bộ nền tảng sự thành công và tính đúng đắn đại số học của bước thao tác dịch ngược hệ thống này hoàn toàn dựa dẫm và phụ thuộc tuyệt đối vào đặc tính bảo tồn đối xứng toán học kỳ diệu của hệ phương trình Diffie – Hellman: Ví dụ điển hình như việc kết quả tính toán của phép hàm DH1 khi được thiết bị Mỹ Anh khởi chạy tính từ phía bên ngoài với tham số đầu vào là chiếc khóa riêng tư IKA kết hợp cùng chiếc khóa công khai SPKB, sẽ luôn luôn đưa ra một kết quả chuỗi byte giá trị hoàn toàn tương đương và bằng phẳng tuyệt đối với kết quả tính toán do thiết bị Đan Nguyên khởi chạy từ phía bên trong với tham số đầu vào là chiếc khóa riêng tư SPKB kết hợp cùng chiếc khóa công khai IKA.

Nguyên lý bảo toàn đối xứng toán học sâu sắc này tiếp tục được hệ thống áp dụng một cách đồng loạt và nhất quán cho toàn bộ các hàm tính toán DH2, DH3 và DH4 còn lại trong phương trình, đảm bảo một cách chắc chắn rằng dù cho hai thực thể máy móc đang thực thi các khối lệnh tính toán đại số từ hai đầu ranh giới hệ thống mạng lưới vật lý hoàn toàn khác biệt nhau và sử dụng các cặp tham số khóa đầu vào nghịch đảo chéo nhau, thì rốt cuộc cuối cùng chúng vẫn sẽ hội tụ và cùng nhau dẫn xuất ra được đúng một dải khóa phiên mã hóa SK hoàn toàn đồng nhất, tạo nên một sự đồng bộ hóa khóa bí mật kỳ diệu trong không gian mạng internet bất đồng bộ thời gian thực.

Trong bước thử thách bảo mật cuối cùng để xác nhận tính toàn vẹn của hệ thống, thiết bị phần cứng của Đan Nguyên sẽ tiến hành tự động tính toán và tái tạo lại khối dữ liệu liên kết bổ sung mang định danh AD theo đúng một phương thức quy trình thuật toán mà Mỹ Anh đã thực thi, sau đó nhân hệ điều hành sẽ rụt rè đem dải khóa SK và chuỗi AD vừa thu được để thử chạy hàm giải mã phân tích khối bản mã ban đầu đang nằm chờ trong bộ nhớ tạm.

Nếu như quá trình chạy hàm giải mã xác thực thông tin này bất ngờ thông báo trả về một kết quả thất bại – một dấu hiệu cảnh báo điện tử vô cùng rõ ràng cho thấy hàm xác thực tính toàn vẹn dữ liệu mạng AEAD đã không thể đối chiếu thành công – hệ thống ứng dụng sẽ không nương tay mà lập tức thực thi lệnh hủy bỏ toàn bộ quy trình giao thức đang diễn ra, xóa sổ hoàn toàn dải khóa SK lỗi và quét sạch mọi dấu vết trạng thái của phiên liên lạc đó ra khỏi cấu trúc phân vùng máy tính.

Nguyên nhân sâu xa dẫn đến sự cố giải mã sụp đổ này có thể xuất phát từ việc các gói dữ liệu truyền tải đã bị méo mó hỏng hóc trên đường cáp quang, do thiết bị đối tác đã thiết lập sai lệch các tham số cấu hình thuật toán, hoặc đáng sợ hơn cả là do có một hệ thống máy chủ mạng độc hại nào đó đã nhúng tay can thiệp và cố tình sửa đổi cấu trúc gói tin trên đường truyền tải; tuy nhiên, nhờ vào cơ chế bảo vệ xác thực AEAD vô cùng chặt chẽ này, Đan Nguyên hoàn toàn có thể tự tin kê cao gối ngủ và tin tưởng một cách tuyệt đối rằng: Một khi khối bản mã đã được thiết bị thông báo giải mã thành công một cách trọn vẹn, thì nội dung thông điệp ẩn chứa bên trong đó chắc chắn là hoàn toàn nguyên vẹn thuần khiết chưa từng bị bất kỳ ai chỉnh sửa thao túng, và dải khóa SK đang nằm trong bộ nhớ máy tính thực sự chính xác là chiếc chìa khóa an toàn đã được đối tác Mỹ Anh tính toán và tin tưởng trao gửi.

Ngay khi hệ thống xác nhận quy trình giải mã diễn ra thành công tốt đẹp và giao thức X3DH báo cáo hoàn tất trọn vẹn mọi sứ mệnh của mình đối với Đan Nguyên, thiết bị sẽ lập tức tiến hành thiêu hủy và xóa bỏ vĩnh viễn chiếc khóa riêng tư OPKB đã được tham gia sử dụng nhằm mục đích thực thi tuyệt đối quyền năng bảo vệ chuyển tiếp; sau khoảnh khắc lịch sử này, vĩnh viễn không một thế lực thực thể nào có thể tự mình tái tạo lại được hàm phương trình DH4, qua đó cam đoan khóa cứng cánh cửa giải mã của luồng thông tin giao tiếp ban đầu, và mở ra một con đường thênh thang bảo mật để cả hai thiết bị phần cứng có thể tự tin chuyển đổi nâng cấp sang sử dụng một nền tảng giao thức liên lạc thời gian thực tiếp theo – thường là hệ thống thuật toán Double Ratchet – sử dụng chính dải khóa SK này để làm nguồn gốc hạt giống cơ sở dữ liệu ban đầu bảo vệ cho toàn bộ lịch sử đàm thoại về sau.

## Phân tích các giới hạn an ninh, rủi ro tiềm ẩn và mô hình phòng thủ của hệ thống

Việc xây dựng nên một kiến trúc giao thức trao đổi khóa đa chiều phức tạp như X3DH hoàn toàn không phải là một công trình thiết kế kiến tạo nên một tấm khiên bất hoại trước mọi thứ vũ khí trên không gian mạng, mà thực chất nó là một quá trình liên tục đánh giá và xây dựng các rào chắn phòng thủ dựa trên một mô hình đối thủ tấn công giả định có sức mạnh vô cùng khủng khiếp.

Các nhà phát triển hệ thống bảo mật đã đặt ra những kịch bản đối đầu cực đoan nhất, nơi mà những kẻ tấn công chuyên nghiệp không chỉ sở hữu quyền lực kiểm soát và thao túng toàn diện hệ thống băng thông truyền tải kênh vô tuyến, mà chúng còn có khả năng trực tiếp vận hành thao túng các cỗ máy chủ mạng định tuyến một cách hoàn toàn độc hại, và đáng sợ hơn cả là việc chúng có thể tổ chức các chiến dịch đột nhập vật lý đánh cắp và thu thập vô số các hệ thống tài liệu khóa mã hóa bí mật của người dùng bị xâm phạm để chờ cơ hội tiến hành giải mã ngược trong tương lai.

Bằng cách mạnh dạn đi sâu vào tiến hành mổ xẻ phân tích một cách tường tận và khách quan từng ngóc ngách góc độ bảo mật, từ những lỗ hổng kỹ thuật có khả năng tạo ra các cuộc tấn công phát lại đường truyền, những nghịch lý pháp lý xoay quanh khả năng phủ nhận ngoại tuyến, cho đến những hệ lụy thảm khốc phát sinh từ việc lộ lọt đánh mất vật liệu khóa mật mã nhạy cảm, chúng ta sẽ có cơ hội thấu hiểu một cách trọn vẹn nhất về ranh giới giới hạn khả năng phòng ngự của toàn bộ hệ thống.

Sự thấu hiểu học thuật đa chiều này không chỉ giúp cho các chuyên gia kiến trúc sư phần mềm có thể đưa ra được những quyết định đánh đổi chiến lược lựa chọn thông số một cách chính xác và phù hợp nhất cho từng bối cảnh triển khai ứng dụng thực tế, mà nó còn góp phần vạch trần và dập tắt hoàn toàn mọi ảo tưởng ngây thơ về một khái niệm hệ thống an ninh mạng lưới viễn thông hoàn hảo không tì vết.

### Vấn đề phát lại giao thức, nguy cơ tái sử dụng khóa và giải pháp ngẫu nhiên hóa

Trong một kịch bản giao tiếp viễn thông khắc nghiệt khi mà gói thông điệp mã hóa ban đầu của thực thể Mỹ Anh gửi đi hoàn toàn không được hệ thống trang bị kèm theo sự hiện diện bảo vệ của một chiếc khóa tiền một lần OPKB nào, thì toàn bộ khối dữ liệu thông điệp đó sẽ lập tức bị phơi bày và đối mặt trực diện với một nguy cơ an ninh cực kỳ nghiêm trọng: Hệ thống có thể bị kẻ thù lợi dụng để tiến hành phát lại gói tin nhiều lần nhắm thẳng vào thiết bị của Đan Nguyên, và đáng lo ngại hơn cả là ứng dụng của anh ta sẽ ngây thơ tiếp nhận và chấp thuận giải mã thành công tất cả những lần tấn công lặp đi lặp lại đó.

Nguyên nhân sâu xa về mặt học thuật lý giải cho hiện tượng lỗ hổng kỳ lạ này hoàn toàn xuất phát từ việc cấu trúc của gói thông điệp ban đầu đó đã hoàn toàn thiếu vắng đi một thành tố biến số toán học ngẫu nhiên duy nhất để có thể trực tiếp ràng buộc và khóa chặt vòng đời của nó vào trong một chu kỳ phiên làm việc độc nhất vô nhị: Bởi vì chiếc khóa tiền ký SPKB bên trong máy Đan Nguyên vẫn còn đang trong thời hạn hiệu lực hợp lệ, chiếc khóa IKA vẫn luôn luôn đóng vai trò là một tấm thẻ nhận dạng dài hạn bất biến của Mỹ Anh, và chiếc khóa EKA thì vẫn luôn là một cấu trúc khóa tạm thời hợp lệ do chính tay hệ thống Mỹ Anh khởi tạo tạo ra.

Bất kỳ một tổ chức tin tặc nghe lén nào nếu may mắn thu thập và sở hữu được một bản sao lưu kỹ thuật số của gói thông điệp gửi đi ban đầu này – ngay cả khi chúng hoàn toàn mù tịt và không có khả năng giải mã được bất kỳ một ký tự nội dung thông tin nào ẩn chứa bên trong đó – thì chúng vẫn hoàn toàn có thừa khả năng để thực hiện hành vi phát lại gửi lại gói dữ liệu đó vô số lần trên đường truyền, trực tiếp đánh lừa và lôi kéo thiết bị hệ thống của Đan Nguyên khởi tạo sinh ra vô vàn các luồng phiên làm việc tính toán độc lập riêng biệt nhưng lại sở hữu chung một giá trị dải khóa phiên SK đồng nhất, và ngớ ngẩn lặp đi lặp lại quá trình chạy giải mã đối với cùng một khối bản mã nội dung ban đầu đó một cách thừa thãi vô ích.

Hệ quả thực tiễn và tác động tiêu cực mà lỗ hổng phát lại giao thức này gây ra cho người sử dụng ứng dụng cuối là vô cùng to lớn và nhức nhối: Màn hình thiết bị của Đan Nguyên có thể sẽ liên tục hiển thị ảo giác rằng Mỹ Anh đang cố tình gửi đi cùng một đoạn tin nhắn văn bản lặp đi lặp lại gây phiền toái, hoặc ở một kịch bản thảm họa bảo mật tồi tệ hơn gấp trăm lần, đó là việc cùng một hệ thống phiên giao tiếp mạng đã bị kẻ tấn công thao túng tái sử dụng khởi tạo với một dải khóa SK đồng nhất hoàn toàn – một sự vi phạm trắng trợn và nghiêm trọng phá vỡ mọi quy tắc thiết kế nguyên lý an ninh mạng cơ bản nếu như nền tảng giao thức mã hóa sau X3DH hoàn toàn không có khả năng xử lý và khắc phục tình trạng tái sử dụng tài nguyên khóa này một cách đúng đắn.

Chính vì lẽ đó, biện pháp phòng ngự giảm thiểu rủi ro kỹ thuật mang tính chất phổ quát và luôn được các nhà khoa học khuyến nghị ưu tiên áp dụng hàng đầu chính là việc hệ thống phải cố gắng thiết lập sử dụng các dải khóa OPKB bất cứ khi nào có thể và trong mọi điều kiện cho phép: Bởi vì do bản chất chiếc khóa OPKB sẽ bị hệ thống lạnh lùng xóa bỏ tiêu hủy ngay tức khắc sau lần giao dịch sử dụng đầu tiên, nên bất kỳ một gói tin nhắn phát lại nào có chứa cấu trúc yêu cầu khởi tạo bằng OPKB cũng sẽ vĩnh viễn không bao giờ có thể thực thi lừa gạt thành công được nữa, do thiết bị của Đan Nguyên lúc này đã hoàn toàn không còn lưu giữ chiếc khóa riêng tư OPKB tương ứng để có thể chạy hàm toán học DH4.

Tuy nhiên, trong những tình huống mạng lưới cạn kiệt tài nguyên khi mà sự xuất hiện của khóa OPKB là không thể, thì trọng trách bảo vệ hệ thống sẽ hoàn toàn được đổ dồn lên vai của các nền tảng giao thức liên lạc được thiết lập chạy nối tiếp ngay sau X3DH – thường là hệ thống thuật toán Double Ratchet – chúng bắt buộc phải sở hữu một khả năng phản xạ tự động đàm phán và thiết lập luân chuyển ra những dải khóa mã hóa hoàn toàn mới dựa trên các nguồn dữ liệu thông số hạt giống ngẫu nhiên vô cùng mới lạ do chính thiết bị của Đan Nguyên vừa sinh ra, qua đó nhanh chóng thay thế và loại bỏ vĩnh viễn dải khóa phiên SK cũ trở thành một loại khóa trung gian không bao giờ còn giá trị tái sử dụng.

image: https://nhavan.org/anh/van/mat-ma-hoc-05.jpg

Hệ lụy phá hoại trực tiếp sâu sắc nhất phát sinh từ vấn đề tấn công phát lại chính là nguy cơ hệ thống mạng rơi vào kịch bản thảm họa tái sử dụng khóa mật mã: Nếu như gói tin nhắn ban đầu bị kẻ thù phát lại và đánh lừa thành công hệ thống đích, thiết bị của Đan Nguyên hoàn toàn có thể sẽ ngây thơ tự động tạo ra và đưa vào sử dụng cùng một dải khóa SK giống hệt nhau trong hàng loạt các lần thực thi giao thức độc lập khác biệt.

Việc có sự tồn tại đồng thời của hai hoặc nhiều luồng phiên liên lạc mạng hoàn toàn khác nhau nhưng lại cùng chia sẻ chung một dải khóa SK duy nhất chính là một thảm họa bảo mật kinh hoàng và là một bản án tử hình đối với mọi hệ thống thông tin nếu như giao thức ứng dụng đằng sau lại quyết định sử dụng trực tiếp dải SK này để tiến hành mã hóa thông điệp: Bởi vì việc hệ thống sử dụng cùng chung một dải khóa mã hóa tĩnh để tiến hành đóng gói bảo vệ cho hai khối bản mã mang nội dung hoàn toàn khác biệt nhau sẽ tạo ra một lỗ hổng hớ hênh tạo điều kiện cho phép các tổ chức tin tặc có thể dễ dàng khôi phục dịch ngược lại toàn bộ nội dung văn bản gốc thông qua việc ứng dụng các phương pháp phân tích đại số loại trừ XOR vô cùng đơn giản nhưng lại cực kỳ hiệu quả trong nhiều sơ đồ mã hóa luồng thông tin đương đại.

Chính vì để né tránh triệt để bài toán tử thần này, bất kỳ một hệ thống giao thức truyền thông nào được thiết kế xếp chồng hoạt động ngay sau nền tảng X3DH cũng bắt buộc phải tuân thủ nghiêm ngặt nguyên lý ngẫu nhiên hóa thay đổi toàn diện dải khóa mã hóa trước khi thiết bị của Đan Nguyên được phép chính thức gửi đi khối dữ liệu phản hồi mã hóa đầu tiên của mình.

Giải pháp kiến trúc kỹ thuật chuẩn mực và đúng đắn nhất là việc ứng dụng phần mềm của Đan Nguyên phải sử dụng một hệ thống giao thức liên lạc có trang bị cơ chế bánh cóc xoay toán học luân chuyển dựa trên nền tảng Diffie – Hellman để trực tiếp kết hợp nhào nặn dải khóa phiên SK với một luồng thông số đầu ra DH hoàn toàn ngẫu nhiên mới tinh vừa được hệ thống khởi tạo, qua đó xuất sắc tạo ra được một chiếc khóa bảo mật mã hóa thực sự ngẫu nhiên, vô cùng hỗn loạn và tuyệt đối không bao giờ tồn tại nguy cơ bị tái sử dụng trùng lặp giữa các phiên làm việc độc lập.

Kiến trúc thuật toán Double Ratchet đã tự động thực thi và hiện thực hóa triết lý phòng ngự tuyệt vời này một cách vô cùng tự nhiên và trơn tru ngay từ khoảnh khắc hệ thống gửi đi đoạn tin nhắn đáp trả đầu tiên của Đan Nguyên, mang theo bên trong nó một chiếc khóa công khai Ratchet ngẫu nhiên hoàn toàn mới; việc thiếu sót không thực thi nghiêm túc bước ngẫu nhiên hóa bắt buộc này – tức là hành vi lười biếng dùng thẳng dải SK để làm khóa mã hóa bảo vệ mà hoàn toàn không có thêm bất kỳ một biện pháp phòng vệ chống tái sử dụng dữ liệu nào bổ sung – sẽ bị cộng đồng chuyên gia coi là một sai lầm lỗi thiết kế mã nguồn phần mềm cực kỳ nghiêm trọng, trực tiếp mở đường dẫn đến những hậu quả mật mã học thảm khốc và sự sụp đổ lộ lọt dữ liệu toàn diện của cả một hệ thống thông tin.

### Khả năng phủ nhận ngoại tuyến và nghịch lý về bằng chứng pháp lý mật mã học

Một trong những đặc điểm thiết kế kiến trúc mang tính triết lý xã hội sâu sắc và gây ra nhiều tranh cãi học thuật nhất của nền tảng giao thức X3DH chính là việc nó hoàn toàn không bao giờ cung cấp cho cả thực thể Mỹ Anh lẫn Đan Nguyên bất kỳ một dạng bằng chứng mật mã học mang tính pháp lý nào có khả năng công bố rộng rãi để chứng minh về tính xác thực nội dung của cuộc hội thoại giao tiếp hay thậm chí là việc chứng minh một sự thật trần trụi rằng họ đã từng thực sự tham gia kết nối liên lạc với nhau.

Tính chất bảo vệ che đậy thông tin vô danh vô cùng đặc thù này – được cộng đồng chuyên gia định nghĩa bằng một thuật ngữ chuyên ngành vô cùng kêu là khả năng phủ nhận ngoại tuyến – hoàn toàn không phải là một sự vô tình đánh rơi tính năng xác thực trong quá trình lập trình phần mềm, mà thực chất nó là một đặc điểm định hướng thiết kế bảo mật có chủ đích vô cùng sâu sắc, đóng vai trò bảo vệ an toàn sinh tử đặc biệt quan trọng sống còn khi hệ thống được đưa vào vận hành trong các ngữ cảnh môi trường không gian chính trị độc đoán đàn áp hay các rủi ro pháp lý xã hội cực kỳ nhạy cảm.

Nhờ vào khả năng che giấu vô hình này, những nhà báo hoạt động điều tra độc lập, các nhà hoạt động nhân quyền phong trào hay những cá nhân đang phải đối mặt với vô vàn những sự đe dọa truy bức từ các thế lực chính quyền có thể tự do tiến hành giao tiếp trao đổi nguồn tin tình báo mật với nhau mà hoàn toàn không bao giờ phải nơm nớp lo sợ về việc một ngày nào đó đoạn lịch sử tin nhắn trò chuyện của họ sẽ bị ai đó trích xuất giải mã thành công và biến thành một loại bằng chứng điện tử kỹ thuật số sắc bén chống lại chính bản thân họ trước hệ thống tòa án xét xử.

Cơ sở nền tảng toán học logic cốt lõi tạo nên khả năng chối bỏ phủ nhận xuất sắc này bên trong cấu trúc của giao thức X3DH có chung một xuất phát điểm lý thuyết vô cùng tương đồng với nền tảng kiến trúc của giao thức truyền thông OTR (Off – the – Record Messaging) vô cùng nổi tiếng: Toàn bộ quy trình kiểm tra đối chiếu xác thực chéo danh tính giữa hai bên hoàn toàn được hệ thống thực thi thông qua việc tính toán giải quyết các hàm phương trình đàm phán trao đổi khóa Diffie – Hellman ẩn danh, chứ hoàn toàn không phải là thông qua việc các thiết bị vi tính phải tiến hành đóng dấu các khối chữ ký điện tử trực tiếp lên trên bề mặt cấu trúc của từng đoạn thông điệp văn bản truyền tải rõ ràng.

Sự lựa chọn thiết kế thuật toán mã hóa khôn ngoan này đã trực tiếp tạo ra một hệ quả mang ý nghĩa mật mã học vô cùng quan trọng và sâu sắc: Bất kỳ một cá nhân thực thể nào khi tham gia vào quá trình hội thoại cũng đều hoàn toàn có khả năng tự mình dàn dựng và ngụy tạo ra một bản ghi chép sao lưu lịch sử cuộc trò chuyện trông có vẻ cực kỳ hợp lệ chuẩn mực về mặt tiêu chuẩn thông số mật mã học mà hoàn toàn không bao giờ cần phải có sự đồng thuận hay tham gia xác nhận phản hồi từ phía thực thể đối tác còn lại, tất cả những gì chúng cần làm chỉ là sử dụng đúng chiếc khóa riêng tư của chính bản thân mình và kết hợp với chiếc khóa công khai bề nổi của phía bên kia.

Vì thực tế không có bất kỳ một cá nhân hay tổ chức chuyên gia nào có đủ năng lực thuật toán để có thể đưa ra bằng chứng chứng minh một cách toán học chắc chắn rằng một trong hai cá nhân kia đã không tự mình dàn dựng và ngụy tạo ra cái bản sao lưu lịch sử đó, nên theo nguyên lý suy luận logic, bản ghi chép đó sẽ lập tức bị vô hiệu hóa hoàn toàn về mặt giá trị pháp lý và không thể được sử dụng như một nguồn tài liệu bằng chứng điện tử có khả năng xác thực về nội dung luồng giao tiếp thực tế đã từng diễn ra.

Thế nhưng, dưới lăng kính phản biện đa chiều của các nhà nghiên cứu lý luận an ninh mạng, chúng ta vẫn buộc phải đối mặt và thẳng thắn thừa nhận một thực tế giới hạn kỹ thuật phũ phàng rằng khả năng từ chối chối bỏ này hoàn toàn có thể bị đánh sập và trở nên vô dụng nếu như có sự xuất hiện của yếu tố con người phản bội: Nếu như một trong hai thực thể tham gia giao tiếp đã chủ động thực hiện hành vi cấu kết thông đồng làm gián điệp cho một bên thế lực thứ ba ngay trong thời điểm mà quá trình thực thi thuật toán giao thức đang diễn ra theo thời gian thực – ví dụ điển hình như việc chúng âm thầm cung cấp quyền truy cập trích xuất trực tiếp vào hệ thống khóa riêng tư bộ nhớ hoặc tự động quay phim ghi hình lại toàn bộ diễn biến thao tác màn hình của toàn bộ phiên làm việc hệ thống – thì chúng hoàn toàn có đủ khả năng để thu thập và cung cấp ra những loại bằng chứng bằng chứng điện tử vô cùng sắc bén và mang tính chất thuyết phục tuyệt đối trước bồi thẩm đoàn tòa án.

Sự hạn chế và điểm yếu chí mạng đối với tính năng khả năng phủ nhận trực tuyến này rốt cuộc lại chính là một đặc điểm tính chất cố hữu bất di bất dịch của mọi mô hình kiến trúc liên lạc mạng lưới truyền thông bất đồng bộ và hoàn toàn không bao giờ có thể có một giải pháp phần mềm thuật toán nào có khả năng tránh khỏi hay khắc phục được một cách triệt để trong khuôn khổ của các thiết kế mạng hiện tại.

Bất kỳ mọi nỗ lực cố gắng đưa vào áp dụng thêm các cơ chế xác minh chống lại sự can thiệp trực tuyến của bên thứ ba nào cũng đều sẽ vô hình trung làm gia tăng thêm mức độ phức tạp cồng kềnh cho toàn bộ hệ thống giao thức mạng, và có thể sẽ trực tiếp phá vỡ đi tính chất tiện lợi cốt lõi của trải nghiệm giao tiếp bất đồng bộ; do vậy, thay vì mộng tưởng theo đuổi một sự hoàn hảo ảo tưởng phi thực tế, hệ thống cấu trúc X3DH đã đưa ra một sự lựa chọn chấp nhận một mức độ rủi ro đánh đổi kỹ thuật ở mức có thể kiểm soát được, ưu tiên đảm bảo khả năng ngụy trang an toàn cao nhất có thể trong các bối cảnh phân tích điều tra hồi tố xảy ra sau khi phiên liên lạc đàm phán mạng đã chính thức kết thúc từ lâu.

### Giới hạn tin cậy đối với máy chủ và khóa định danh

Trong mọi hệ thống bảo mật không gian mạng phức tạp, việc một thực thể không may bị tin tặc đánh cắp và xâm phạm quyền kiểm soát đối với chiếc khóa riêng tư sẽ luôn luôn là một biến cố thảm họa dẫn đến những hệ lụy phá hoại có mức độ nghiêm trọng hoàn toàn khác biệt nhau, và điều này phụ thuộc một cách vô cùng chặt chẽ vào việc loại hình khóa mật mã nào đã bị phơi bày cũng như thời điểm lịch sử cụ thể mà sự cố rò rỉ đó chính thức xảy ra trên hệ thống.

Sự xâm phạm lộ lọt đối với hệ thống khóa riêng tư nhận dạng IKB được giới chuyên gia đánh giá là một kịch bản rủi ro ác mộng tồi tệ nhất; bởi vì nó lập tức cấp quyền cho phép các nhóm kẻ tấn công có khả năng thực hiện hành vi mạo danh và đóng giả làm thực thể Đan Nguyên để tiếp xúc giao tiếp với bất kỳ một cá nhân nào trên hệ sinh thái mạng lưới: Chúng có thể thoải mái tạo ra vô số tất cả các hàm phép toán trao đổi DH có liên quan mật thiết đến cấu trúc của IKB, tự do ký giả mạo hàng loạt các dải khóa SPKB, và nghiễm nhiên thiết lập nên vô số các phiên liên lạc đàm thoại mà đối tác Mỹ Anh ngây thơ vẫn một mực tin tưởng rằng mình đang kết nối trực tiếp với Đan Nguyên thật sự.

Đây chính là một kịch bản tấn công hủy diệt nghiêm trọng nhất và hoàn toàn không hề có sự tồn tại của bất kỳ một biện pháp kỹ thuật phòng vệ tự động khắc phục nào có thể ứng dụng trong phạm vi quyền hạn của bản thân cấu trúc giao thức mã nguồn – và đây cũng chính là nguyên nhân học thuật cốt lõi giải thích vô cùng đanh thép tại sao cấu trúc hệ thống khóa nhận dạng luôn luôn bắt buộc phải được các nhà sản xuất thiết bị bảo vệ ở mức độ an ninh cực đoan nhất và thường xuyên được yêu cầu phải lưu trữ giấu kín sâu thẳm bên trong những phân vùng bộ nhớ bảo mật cô lập phần cứng chuyên dụng trên các thiết bị di động cá nhân.

Ngược lại, đối với trường hợp nếu như một chiếc khóa tiền một lần OPKB đã được hệ thống sử dụng trong phiên và đã được vi xử lý thực thi lệnh xóa bỏ tiêu hủy đúng theo quy định thiết kế, thì việc sau này kẻ tấn công có may mắn xâm phạm đánh cắp được cả cụm chiếc khóa IKB thiêng liêng lẫn tất cả toàn bộ các dải khóa tiền định kỳ SPKB của Đan Nguyên vẫn hoàn toàn là những nỗ lực vô ích và không bao giờ đủ khả năng để có thể khôi phục dịch ngược lại dải khóa phiên SK của cái phiên đàm thoại đó – bởi vì sự vắng bóng vĩnh viễn của chiếc khóa OPKB đã triệt tiêu hoàn toàn khả năng tính toán ra tham số DH4.

Khi tiến hành mổ xẻ phân tích mô hình niềm tin an ninh đối với hệ thống thiết bị máy chủ, chúng ta sẽ nhận ra một cách rõ ràng rằng hệ thống mạng máy chủ định tuyến trung gian trong cấu trúc của giao thức X3DH chỉ đóng vai trò là một bên tham gia mang tính chất không đáng tin cậy hoàn toàn, thế nhưng nó cũng hoàn toàn không bao giờ bị giới kiến trúc sư coi là một thế lực đối thủ tấn công sở hữu quyền năng cực đại mạnh nhất.

Một hệ thống máy chủ mạng đơn thuần chỉ mang bản chất không trung thực – thông qua các hành vi như cố tình từ chối chuyển tiếp các gói tin truyền tải, hay tìm cách làm chậm trễ tiến trình giao tiếp vô tuyến – thì rốt cuộc nó cũng chỉ có khả năng gây ra sự gián đoạn phá hoại đối với tính khả dụng kết nối mạng lưới của dịch vụ mà tuyệt nhiên không bao giờ có thể bẻ gãy hay phá vỡ được tính toàn vẹn bảo mật nội dung thông điệp truyền tải.

Nếu như thực thể Mỹ Anh và Đan Nguyên đã chủ động thực hiện thành công các bước xác thực chéo danh tính của nhau từ trước, thì cuộc tấn công phá hoại bổ sung duy nhất mà hệ thống máy chủ độc hại này có khả năng thực hiện chỉ là việc cố tình từ chối cung cấp phân phối các dải khóa OPKB, buộc lòng bắt ép tất cả mọi hệ thống phiên liên lạc mạng phải chuyển sang sử dụng loại khóa thay thế SPKB – một hành động tuy làm suy giảm đi đáng kể mức độ vững chắc của tính năng bảo mật chuyển tiếp thời gian nhưng lại hoàn toàn không thể phá vỡ được bức tường ranh giới bảo mật nội dung tức thì.

Để tự bảo vệ mình trước những kẻ tấn công có mưu đồ cố tình làm cạn kiệt kho tàng dự trữ OPKB bằng cách liên tục điều khiển máy móc gửi ồ ạt hàng ngàn yêu cầu truy xuất dữ liệu gói khóa tiền định, hệ thống máy chủ quản trị mạng luôn luôn được khuyến nghị phải chủ động thiết lập và áp dụng các chính sách biện pháp giới hạn băng thông truy cập kiểm soát tần suất truy xuất gọi gói khóa tiền từ cùng một địa chỉ nguồn gốc mạng một cách nghiêm ngặt.

Ngay cả đối với một hệ thống máy chủ mạng viễn thông mang tính chất tích cực độc hại – có khả năng tự mình thay thế khóa SPKB, hay can thiệp phá hoại vào cấu trúc khóa tiền định – thì nó rốt cuộc cũng hoàn toàn bị chặn đứng bất lực trước sức mạnh uy lực của cơ chế chữ ký điện tử: Bất kỳ một nỗ lực thay thế thao túng nào đối với chiếc khóa SPKB mà hoàn toàn không có sự đi kèm của một khối chữ ký IKB hợp lệ chuẩn xác cũng sẽ ngay lập tức bị thiết bị kiểm tra của Mỹ Anh vạch trần phát hiện, và tiến trình giao thức mạng sẽ lập tức bị hủy bỏ vô hiệu hóa hoàn toàn.

image: https://nhavan.org/anh/van/mat-ma-hoc-06.jpg

Cuối cùng, một trong những lỗ hổng kỹ thuật vô cùng tinh vi và cực kỳ hóc búa nhất mà hệ thống xác thực khóa định danh không bao giờ có thể tự động ngăn chặn hoặc giải quyết được chính là cuộc tấn công mang tính chất xã hội học mang tên gán nhầm danh tính, hay còn được giới hacker định danh bằng một thuật ngữ bóng bẩy là cuộc tấn công Kỳ Lân.

Trong mô hình kịch bản cuộc tấn công lừa đảo này, một kẻ tấn công gian xảo mang danh tính Kỳ Lân hoàn toàn có khả năng tráo trở trình bày cung cấp thông tin dấu vân tay khóa nhận dạng hợp lệ của thực thể Đan Nguyên cho nạn nhân Mỹ Anh, và ngang nhiên nói dối khẳng định một cách chắc nịch rằng đó chính là cấu trúc khóa thuộc về sở hữu của chính bản thân Kỳ Lân.

Kết quả của màn kịch đánh lừa tâm lý này là Mỹ Anh sẽ ngây thơ tin tưởng một cách mù quáng rằng bản thân mình đang thực sự thiết lập liên lạc bí mật với đối tác Kỳ Lân, trong khi thực tế phũ phàng là toàn bộ hệ thống gói tin nhắn của cô ấy lại đang được mã hóa và định tuyến gửi thẳng đến cho thiết bị của Đan Nguyên – hoặc có thể theo một chiều hướng nghịch đảo ngược lại.

Đáng sợ thay, bản thân tên lừa đảo Kỳ Lân hoàn toàn không cần phải có bất kỳ một năng lực kỹ thuật nào để phá vỡ các cơ chế mật mã học phức tạp của hệ thống phần mềm, mà tất cả những gì hắn cần làm chỉ đơn giản là việc hắn dám công khai nói dối và thao túng sự tin tưởng của nạn nhân về việc chiếc khóa vật lý nào đang thực sự thuộc về thực thể con người nào.

Biện pháp rào chắn kỹ thuật nhằm mục đích giảm thiểu tối đa xác suất rủi ro xảy ra của kịch bản này là việc hệ thống giao thức luôn luôn yêu cầu phải bổ sung đính kèm thêm các trường thông tin nhận dạng xã hội – như họ tên đầy đủ người dùng, số điện thoại liên lạc cá nhân, hoặc các thuộc tính nhận dạng tiểu sử có thể được người sử dụng xác minh kiểm tra độc lập – vào bên trong cấu trúc của khối dữ liệu liên kết bổ sung AD hoặc vào thẳng bên trong phương trình tiến trình tính toán băm dấu vân tay khóa.

Tuy nhiên, vì hoàn toàn không hề có sự tồn tại của bất kỳ một cơ chế thuật toán phần mềm vi tính nào có khả năng trực tiếp ngăn chặn hoàn toàn việc một kẻ tấn công cố tình nói dối khai khống về các trường thông tin nhận dạng cá nhân tùy ý, nên đây được coi là một điểm giới hạn an ninh cơ bản không thể vượt qua của mọi hệ thống xác thực mật mã phân tán dựa trên nền tảng khóa công khai mà không có sự hậu thuẫn kiểm chứng của một cơ sở hạ tầng khóa công khai PKI tập trung quyền lực.

## Khi nào nhiệm vụ của X3DH kết thúc?

Khi Alice nhấn gửi, điện thoại của Bob có thể vẫn đang tắt. Alice đã có đủ thông tin để chuẩn bị tin đầu tiên, còn Bob chưa hề xử lý tin ấy.

Đến khi lên mạng, máy Bob dùng các khóa riêng tương ứng với những khóa công khai mà Alice đã chọn. Nếu hai bên thu được cùng bí mật và tin đầu tiên được xác thực thành công, Bob có thể đọc lời chào.

Đến đây, X3DH đã làm xong phần việc của mình. Cách cập nhật khóa cho những tin trả lời tiếp theo thuộc về giao thức sử dụng kết quả của X3DH.

Vì vậy, khi một tài liệu nói X3DH cho phép nhắn tin ngoại tuyến, hãy hiểu rằng hai người không phải có mặt cùng lúc. Mỗi thiết bị vẫn cần kết nối để gửi hoặc nhận dữ liệu.

image: https://nhavan.org/anh/van/mat-ma-hoc-01.jpg