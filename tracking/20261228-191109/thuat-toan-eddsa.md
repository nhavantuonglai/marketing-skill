---
pubDatetime: 2018-07-09T10:10:00Z
title: Chữ ký số XEdDSA và khả năng tương thích khóa Diffie-Hellman
description: EdDSA là thuật toán chữ ký số tiên tiến sử dụng các đường cong Edwards, được thiết kế nhằm cung cấp hiệu suất cao và tính bảo mật mạnh mẽ. Thuật toán chữ ký số XEdDSA là một trong những hệ thống mật mã học tiên tiến nhất hiện nay, được xây.
image: https://nhavan.org/anh/van/mat-ma-hoc-21.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - ma hoa thong tin
  - bao mat thong tin
  - eddsa
  - xed25519
  - xed448
  - chu ky so
  - duong cong elliptic
  - curve25519
  - curve448
  - elligator 2
  - verifiable random function
  - vrf
  - montgomery curve
  - edwards curve
  - forward secrecy
  - ma hoa dau cuoi
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_EdDSA là thuật toán chữ ký số tiên tiến sử dụng các đường cong Edwards, được thiết kế nhằm cung cấp hiệu suất cao và tính bảo mật mạnh mẽ._

## Bối cảnh ra đời và vai trò cốt lõi của hệ thống chữ ký số XEdDSA

Thuật toán chữ ký số XEdDSA là một trong những hệ thống mật mã học tiên tiến nhất hiện nay, được xây dựng và phát triển dựa trên nền tảng vững chắc của các đường cong Edwards nhằm mục đích cung cấp hiệu suất xử lý vượt trội và tính bảo mật mạnh mẽ cho các ứng dụng truyền thông an toàn. Trong tài liệu đặc tả kỹ thuật, chức năng cốt lõi của thuật toán này là mô tả phương pháp thiết lập và xác minh chữ ký điện tử tương thích hoàn toàn với các định dạng [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) và khóa tư nhân ban đầu vốn chỉ được xác định dành riêng cho các hàm trao đổi khóa Diffie – Hellman hoạt động trên các đường cong elliptic cụ thể như X25519 và X448.

Tổ chức Signal định danh hệ thống sơ đồ chữ ký đột phá này là XEdDSA, hoặc gọi theo tên cụ thể của từng đường cong ứng dụng là XEd25519 và XEd448. Sự tồn tại và phát triển của thuật toán chữ ký số XEdDSA xuất phát từ một bài toán kỹ thuật thực tiễn vô cùng nan giải trong việc quản lý tài nguyên mật mã: Các phép tính Diffie – Hellman [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) hiện nay thiết kế định dạng khóa theo chuẩn Montgomery, trong đó khóa công khai chỉ đơn thuần là một tọa độ u trên phương trình đường cong, trong khi các chuẩn chữ ký EdDSA lại yêu cầu khóa công khai phải là một điểm được nén phức tạp bao gồm cả tọa độ y và một bit dấu.

Sự không tương thích trực tiếp giữa hai định dạng toán học này đã từng buộc các ứng dụng bảo mật phải duy trì song song hai cặp khóa riêng biệt cho hai mục đích khác nhau, tạo ra một gánh nặng khổng lồ về mặt quản lý lưu trữ và gia tăng rủi ro đồng bộ hóa. Bằng cách định nghĩa một phép biến đổi toán học chặt chẽ giữa hai cấu trúc khóa, hệ thống cho phép cùng một cặp khóa Montgomery đảm nhiệm xuất sắc cả hai vai trò trao đổi khóa bí mật và ký số xác thực, mang lại lợi thế tuyệt đối về tốc độ xử lý, tối ưu hóa kích thước dữ liệu và tăng cường khả năng chống lại các cuộc tấn công qua kênh kề so với các thuật toán [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha) như RSA.

Ngoài ra, kiến trúc này còn cung cấp thêm phần mở rộng VXEdDSA, đóng vai trò như một hàm ngẫu nhiên có thể xác minh, cho phép hệ thống sinh ra các giá trị hỗn loạn duy nhất không thể bị dự đoán bởi bất kỳ ai chưa từng tiếp cận với khóa tư nhân.

## Nền tảng toán học và cơ chế chuyển đổi đường cong trong thuật toán chữ ký số XEdDSA

Để có thể nắm bắt và triển khai chính xác các thuật toán ký số cũng như xác minh trong hệ thống chữ ký số XEdDSA, các nhà nghiên cứu và kỹ sư phát triển phần mềm bắt buộc phải [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) sâu sắc nền tảng toán học sơ cấp cùng với hệ thống ký hiệu quy chuẩn được sử dụng xuyên suốt trong các tài liệu đặc tả.

Mọi phép toán mật mã học hiện đại đều được xây dựng trên một bộ khung thông số đường cong elliptic phức tạp, đi kèm với những phép tính đại số trừu tượng trên trường số nguyên tố hữu hạn. Nền tảng này không chỉ dừng lại ở các phương trình đại số đơn thuần, mà còn mở rộng sang các kỹ thuật chuyển đổi hình học tinh vi, cho phép dịch mã [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) qua lại giữa những không gian toán học có cấu trúc hoàn toàn khác biệt.

Đoạn dẫn nhập này sẽ mở ra cái nhìn tổng quan và sâu sắc nhất về hệ thống kiến trúc cốt lõi định hình nên sự thành công của thuật toán. Chúng ta sẽ lần lượt phân tích từng khối thành phần cấu tạo nên hệ thống, bắt đầu từ kiến trúc trường số nguyên tố cơ bản, tiến tới phép biến đổi song hữu tỷ đóng vai trò cầu nối không gian, và cuối cùng là giải phẫu cấu trúc của các hàm băm mật mã học cùng kỹ thuật [phân tách miền](https://nhavan.vn/bai-viet/giao-thuc-hkdf) dữ liệu.

Sự kết hợp nhuần nhuyễn của những yếu tố toán học này chính là chìa khóa giải quyết bài toán tương thích định dạng, tạo tiền đề vững chắc cho mọi hoạt động [bảo mật thông tin](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) ở tầng giao thức.

## Kiến trúc toán học của trường số nguyên tố và đường cong Elliptic

Trong không gian toán học của hệ thống chữ ký số, phép nhân giữa hai số nguyên bất kỳ theo một mô – đun số nguyên tố p sẽ được biểu diễn dưới dạng công thức chuẩn hóa, và khác với các phép tính số học thông thường, phép chia không thể thực hiện trực tiếp mà phải thông qua việc nhân với phần tử nghịch đảo mô – đun.

Điểm đặc biệt trong hệ thống này là hàm tính toán nghịch đảo được định nghĩa nghiêm ngặt để trả về giá trị nghịch đảo của biến đầu vào khi biến đó mang giá trị khác không, và sẽ tự động trả về giá trị không trong trường hợp biến đầu vào bằng không.

Dưới góc độ học thuật, phương pháp để tìm ra phần tử nghịch đảo này dựa hoàn toàn vào một nền tảng toán học kinh điển là định lý Fermat nhỏ, cho phép tính toán nghịch đảo thông qua công thức lũy thừa bậc p trừ hai theo mô – đun p. Định lý Fermat nhỏ không chỉ là một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) lý thuyết trừu tượng, mà nó còn đóng vai trò là xương sống đảm bảo tính đúng đắn và sự an toàn tuyệt đối cho mọi phép tính chia trong không gian trường số nguyên tố, từ đó tạo nền móng vững chắc cho các phép tính cộng trừ điểm phức tạp hơn ở các bước tiếp theo.

Bên cạnh đó, hệ thống cũng quy định rõ ràng việc áp dụng các hàm làm tròn số lên hoặc làm tròn số xuống đến giá trị số nguyên gần nhất nhằm xử lý triệt để các phép chia phân số trong quá trình định cỡ và giới hạn không gian bộ nhớ. Tất cả những quy chuẩn số học khắt khe này tạo thành một môi trường tính toán không sai số, nơi mọi hành vi của dữ liệu đều được kiểm soát và dự đoán chính xác tới từng bit.

##

Tiến sâu hơn vào cấu trúc không gian hình học, một đường cong elliptic bất kỳ khi được ứng dụng vào thuật toán chữ ký số XEdDSA hoặc phần mở rộng VXEdDSA đều phải tuân thủ nghiêm ngặt một bộ thông số kỹ thuật đa chiều được xác định và công bố từ trước. Trọng tâm của hệ thống này bao gồm một điểm cơ sở ký hiệu là B, đóng vai trò là điểm khởi đầu cho mọi phép nhân vô hướng, và một điểm đơn vị ký hiệu là I, hoạt động như giá trị số không trung lập trong mọi phép cộng các điểm tọa độ trên bề mặt đường cong.

Môi trường toán học của đường cong được định hình chặt chẽ bởi số nguyên tố trường p cùng với bậc của điểm cơ sở q, trong đó q bắt buộc phải là một số nguyên tố có giá trị nhỏ hơn p và thỏa mãn điều kiện nhân điểm cơ sở B với q sẽ trả về chính xác điểm đơn vị I. Ngoài ra, cấu trúc hình học này còn bao gồm các tham số định dạng quan trọng khác như hệ số hiệu chỉnh, hằng số đường cong Edwards xoắn, hằng số đường cong Montgomery, và một số nguyên đặc biệt không phải là bình phương theo mô – đun p. Trong không gian này, bất kỳ số nguyên nào tuân theo mô – đun p đều được định nghĩa là một phần tử trường, trong khi một số nguyên tuân theo mô – đun q được định danh là một số vô hướng.

Tập hợp tất cả các cặp phần tử trường này tạo thành các điểm, và mỗi điểm muốn tồn tại hợp lệ thì tọa độ của nó phải thỏa mãn tuyệt đối phương trình đại số đặc thù xác định nên đường cong đó. Hoạt động cốt lõi quyết định đến tính bảo mật vô song của toàn bộ lớp thuật toán này chính là phép nhân vô hướng, một quá trình cộng liên tiếp một điểm hình học với chính nó nhiều lần; và độ khó tính toán vô hạn của bài toán logarit rời rạc nhằm đảo ngược quá trình này chính là bức tường thành toán học kiên cố nhất [bảo vệ dữ liệu](https://nhavan.vn/bai-viet/bao-ve-du-lieu).

##

Để đảm bảo sự đồng bộ tuyệt đối trong quá trình giao tiếp và xử lý tín hiệu giữa các hệ thống máy tính khác biệt, thuật toán chữ ký số thiết lập một hệ thống quy ước ký hiệu và [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) chuỗi byte vô cùng chặt chẽ. Trong các tài liệu nghiên cứu, các biến số nguyên luôn được viết dưới dạng chữ cái in thường, trong khi các điểm trên đường cong elliptic và các biến số cấu trúc vĩ mô khác được biểu diễn bằng chữ cái in hoa.

Các hằng số nguyên cũng tuân theo quy tắc in thường, ngoại trừ một trường hợp ngoại lệ duy nhất là hằng số A của đường cong Montgomery nhằm tuân thủ các quy ước toán học quốc tế chuyên ngành.

Khi một chuỗi byte cần được mã hóa vật lý, chúng sẽ được in đậm và hệ thống quy định sử dụng định dạng lưu trữ little – endian, nghĩa là các byte chứa giá trị nhỏ nhất sẽ được ưu tiên sắp xếp ở vị trí đầu tiên của chuỗi nhớ. Đối với việc mã hóa một điểm vật lý trên đường cong elliptic, thuật toán sẽ tiến hành trích xuất tọa độ y của điểm đó và mã hóa nó dưới dạng một số nguyên theo chuẩn little – endian với độ dài bị trừ đi một bit, sau đó hệ thống sẽ khéo léo chèn thêm một bit đặc biệt vào vị trí cuối cùng để lưu trữ giá trị bit dấu của điểm hình học.

Một trong những khía cạnh tinh tế và quan trọng nhất về mặt an toàn bảo mật là phương thức hệ thống thực hiện các phép so sánh kiểm tra dữ liệu.

Việc kiểm tra tính tương đương giữa hai số nguyên có thể được thực hiện thông qua toán tử logic thông thường, nhưng khi phải đối chiếu hai chuỗi byte nhạy cảm, thuật toán bắt buộc phải gọi một hàm chuyên dụng kiểm tra sự bằng nhau theo một khoảng thời gian cố định và không đổi. Sự phân biệt khắt khe trong cách thức so sánh này là một biện pháp phòng thủ chủ động nhằm triệt tiêu hoàn toàn khả năng kẻ tấn công có thể lợi dụng các kênh rò rỉ thời gian để phân tích và suy đoán từng bit của khóa bí mật.

image: https://nhavan.org/anh/van/thuat-toan-eddsa-01.jpg

## Phép biến đổi song hữu tỷ giữa đường cong Montgomery và Edwards

Trong các hệ thống trao đổi khóa an toàn hiện đại, các phép tính Diffie – Hellman trên đường cong elliptic thường được ưu tiên thực hiện thông qua thuật toán Montgomery ladder – một phương pháp tính toán nhân vô hướng đặc biệt hiệu quả và được tối ưu hóa ở mức độ phần cứng để vận hành mượt mà trên cấu trúc của đường cong Montgomery.

Lợi thế to lớn nhất của phương pháp tiếp cận này không chỉ dừng lại ở tốc độ xử lý nhanh chóng, mà còn nằm ở khả năng chống lại các kênh rò rỉ thời gian một cách hoàn toàn tự nhiên, bởi vì tổng số lượng các phép tính luôn duy trì cố định và không bao giờ phụ thuộc vào giá trị nhạy cảm của số vô hướng đang được sử dụng làm khóa.

Hơn thế nữa, thuật toán này còn mang lại một ưu điểm về mặt cấu trúc vượt trội khi nó cho phép khóa công khai của mỗi bên tham gia chỉ cần biểu diễn dưới dạng một tọa độ u duy nhất thay vì phải lưu trữ toàn bộ các chiều của một điểm hình học, từ đó giúp giảm thiểu tối đa kích thước dữ liệu trên đường truyền mà không đòi hỏi các chu trình giải mã điểm phức tạp.

Tuy nhiên, một [nghịch lý](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) kỹ thuật lớn nảy sinh khi các thuật toán chữ ký điện tử tiêu chuẩn như EdDSA lại được định nghĩa chặt chẽ trên cấu trúc của các đường cong Edwards xoắn, nơi mà một khóa công khai bắt buộc phải là một điểm được nén lại bao gồm cả tọa độ y và một bit dấu đặc trưng để phân biệt các nghiệm của phương trình đại số.

Sự [bất đồng bộ](https://nhavan.vn/bai-viet/giao-thuc-x3dh) sâu sắc về mặt định dạng cấu trúc này đã tạo ra một rào cản kỹ thuật lớn, cản trở việc sử dụng chung tài nguyên mật mã giữa các chức năng bảo mật. Để có thể giải quyết bài toán hội tụ này, các nhà phát triển mật mã học đã thiết kế ra một loạt các hàm chuyển đổi toán học tinh vi để làm cầu nối tương thích giữa hai thế giới đường cong hoàn toàn khác biệt này.

##

Để giải quyết triệt để sự không tương thích giữa định dạng khóa Montgomery và hệ thống chữ ký Edwards, hàm chức năng xử lý toán học mang tên chuyển đổi Montgomery đã được triển khai nhằm thực hiện quá trình biên dịch dữ liệu một cách liền mạch và an toàn. Thuật toán này không chỉ đơn thuần là việc sao chép dữ liệu, mà nó khởi đầu bằng một thao tác thanh lọc kỹ thuật cực kỳ quan trọng: Hệ thống sẽ chủ động loại bỏ toàn bộ các bit dư thừa nằm ở vị trí cao nhất khỏi tọa độ u của khóa công khai, một kỹ thuật thực hành tiêu chuẩn và bắt buộc đối với các khóa hoạt động trên nền tảng Curve25519 nhằm triệt tiêu các đầu vào dị thường có khả năng gây lỗi.

Ngay sau khi chuỗi bit đã được chuẩn hóa [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he), thuật toán sẽ áp dụng một phép biến đổi song hữu tỷ toán học chuyên sâu để tính toán và tái tạo ra tọa độ y tương ứng của điểm đó trên không gian đường cong Edwards. Cuối cùng, và cũng là bước gây nhiều tranh luận nhất trong giới học thuật thiết kế mật mã, hàm chức năng này sẽ chủ động ép giá trị bit dấu của điểm kết quả về mức không một cách cưỡng bức và không điều kiện.

Quyết định kỹ thuật có vẻ khiên cưỡng này thực chất lại xuất phát từ một giới hạn vật lý nội tại của phép biến đổi: Bởi vì hàm chuyển đổi chỉ nhận đầu vào là tọa độ u và hoàn toàn không có bất kỳ thông tin nào về giá trị tọa độ v của đường cong Montgomery ban đầu, hệ thống hoàn toàn bất lực trong việc phân biệt giữa hai khả năng đối xứng của bit dấu trên không gian mới.

Dựa trên ý tưởng toán học đột phá được kế thừa từ các công trình nghiên cứu trước đó, việc ép bit dấu về giá trị không là một sự thỏa hiệp hoàn hảo về mặt đại số, giúp hệ thống luôn tạo ra một điểm đích duy nhất và xác định, tạo tiền đề để đồng bộ hóa các tài sản [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) ở các bước xử lý tiếp theo.

image: https://nhavan.org/anh/van/mat-ma-hoc-21.jpg

Để đảm bảo rằng khóa tư nhân của người dùng có thể tương thích hoàn toàn với phép chuyển đổi bit dấu cưỡng bức này mà không làm phá vỡ các thuộc tính bảo mật, hệ thống đã phải định nghĩa lại cấu trúc của khóa tư nhân trên đường cong Edwards thông qua một hàm chức năng tính toán cặp khóa chuyên biệt.

Cụ thể, khóa tư nhân được xác định nghiêm ngặt là một số vô hướng sao cho khi thực hiện phép nhân với điểm cơ sở, khóa công khai Edwards tương ứng được tạo ra bắt buộc phải mang giá trị bit dấu bằng không. Quá trình tính toán đồng bộ này bắt đầu bằng việc hệ thống nhân khóa tư nhân Montgomery hiện tại với điểm cơ sở của đường cong Edwards để sinh ra một điểm tọa độ trung gian.

Tại cột mốc này, hệ thống sẽ tiến hành gán tọa độ y của khóa công khai mới bằng đúng tọa độ y của điểm trung gian vừa sinh ra, đồng thời mặc định đặt bit dấu khởi tạo bằng không. Sau đó, một phép thử logic cốt lõi sẽ được thực thi: Nếu điểm trung gian được tạo ra ban đầu tình cờ có bit dấu bằng một, thuật toán sẽ tự động ra lệnh điều chỉnh khóa tư nhân Edwards bằng cách lấy số đối của khóa tư nhân Montgomery theo mô – đun của bậc đường cong.

Ngược lại, nếu điểm hình học trung gian đã có sẵn bit dấu bằng không như kỳ vọng, hệ thống sẽ bảo toàn và giữ nguyên giá trị khóa bí mật ban đầu.

Việc tự động phát hiện và điều chỉnh linh hoạt này là một thao tác điều kiện tiên quyết mang tính sống còn để đảm bảo hai hàm chức năng chuyển đổi luôn vận hành một cách tương thích tuyệt đối và không bao giờ xảy ra xung đột: Bất kể xuất phát điểm là gì, cùng một khóa công khai Montgomery sẽ luôn luôn được biên dịch chính xác thành cùng một điểm hình học duy nhất trên đường cong Edwards sau khi hệ thống áp dụng song song các thuật toán này.

## Vai trò của hàm băm mật mã và kỹ thuật phân tách miền

Thuật toán chữ ký số XEdDSA cùng với hệ thống VRF mở rộng đòi hỏi sự hiện diện bắt buộc của một hàm băm mật mã học mạnh mẽ để đảm bảo tính toàn vẹn tuyệt đối của thông điệp và trích xuất tối đa độ hỗn loạn của các khối dữ liệu. Trong thiết kế tiêu chuẩn đã được thống nhất, hệ thống quy định sử dụng thuật toán SHA512 làm hàm băm mặc định, một sự lựa chọn kinh điển của ngành an toàn thông tin nhằm đạt được sự cân bằng hoàn hảo giữa mức độ bảo mật khổng lồ chống lại các cuộc tấn công tìm kiếm va chạm, và [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) xử lý dữ liệu thực tiễn trên các vi kiến trúc phần cứng máy tính hiện đại.

Tài liệu đặc tả kỹ thuật định nghĩa một hàm băm cơ bản là quá trình áp dụng thuật toán mã hóa một chiều lên một chuỗi byte đầu vào có độ dài bất kỳ, từ đó tiến hành tính toán và trả về một số nguyên dài được phân tích, trích xuất dưới định dạng little – endian tiêu chuẩn quốc tế. Xây dựng trên nền tảng của hàm băm cơ bản này cùng với các hằng số toán học đặc trưng của đường cong, thuật toán tiếp tục định nghĩa một họ các hàm băm phái sinh chuyên biệt, được đánh số thứ tự tuần tự bởi các số nguyên không âm, với điều kiện toán học tiên quyết là giá trị tính toán giới hạn phải luôn luôn lớn hơn số nguyên tố trường.

Cụ thể hơn, hàm băm số không sẽ tiến hành băm một chuỗi khởi tạo gồm nhiều byte có giá trị tối đa được đặt ngay phía trước chuỗi byte đầu vào của dữ liệu người dùng; hàm băm số một sẽ tinh chỉnh byte đầu tiên thành một giá trị thấp hơn một đơn vị; và hàm băm số hai sẽ tiếp tục thay đổi giảm dần byte đầu tiên đó.

Cấu trúc phân nhánh logic nhịp nhàng này tạo ra vô số các hàm băm phụ trợ có khả năng tùy biến cao, sẵn sàng phục vụ cho từng [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) bảo mật cụ thể trong toàn bộ vòng đời của giao thức giao tiếp.

Phương trình đường cong Montgomery đối với các điểm _(u, v)_ là _v² = u(u² + Au + 1) (mod p),_ trong đó _A_ là hằng số cụ thể của đường cong. Elligator 2 ánh xạ một số nguyên _r_ thành giá trị _u_ sao cho _u(u² + Au + 1)_ có căn bậc hai _v_ theo modulo _p._

##

Hàm _hash_to_point_ kết hợp băm mật mã với Elligator 2 và phép biến đổi song hữu tỷ để ánh xạ một chuỗi byte tùy ý thành một điểm trên đường cong Edwards:

##

Việc tạo ra một họ các hàm băm đa dạng hoàn toàn không phải là một sự phức tạp hóa hệ thống một cách dư thừa, mà thực chất nó là cốt lõi của một kỹ thuật phòng thủ chuyên sâu mang tên phân tách miền mật mã. Trong bối cảnh các giao thức [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) hiện đại thường xuyên phải xử lý đồng thời nhiều luồng dữ liệu song song với các mục đích khác nhau, kỹ thuật phân tách miền đảm bảo một cách chắc chắn rằng cùng một chuỗi dữ liệu đầu vào khi được đẩy qua các hàm băm khác nhau sẽ luôn luôn sinh ra các chuỗi đầu ra hoàn toàn độc lập và không có bất kỳ sự liên kết toán học nào có thể đoán trước.

Lớp giáp bảo vệ vô hình này được thiết kế tinh xảo để ngăn chặn triệt để các cuộc tấn công chéo miền vô cùng nguy hiểm, trong đó một kẻ thù tinh ranh có thể cố tình trích xuất đầu ra của hàm băm từ một ngữ cảnh bảo mật này và sử dụng nó để ngụy tạo, sao chép hoặc vượt qua cơ chế xác thực trong một ngữ cảnh bảo mật khác hoàn toàn không liên quan.

Để gia cố thêm tính an toàn tuyệt đối cho cơ chế này, hệ thống đảm bảo rằng các hàm băm phái sinh sẽ không bao giờ được phép gọi hàm băm gốc với các bit đầu tiên mang giá trị mã hóa trùng lặp với một số vô hướng hợp lệ hoặc một điểm tọa độ thực tế trên không gian đường cong, bởi vì các bit đầu tiên này luôn được hệ thống thiết lập để mã hóa một số nguyên có giá trị vĩ mô lớn hơn hẳn số nguyên tố trường.

Sự chênh lệch biên độ toán học khổng lồ này triệt tiêu hoàn toàn mọi nguy cơ nhầm lẫn tai hại giữa các tiền tố phân tách miền nhân tạo với các giá trị khối dữ liệu hợp lệ được sinh ra trong quá trình vận hành tự nhiên của ứng dụng.

Hơn nữa, để bảo tồn khả năng mở rộng của toàn bộ [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) bảo mật, hàm băm số không đã được các nhà thiết kế chủ động dành riêng cho các tài liệu đặc tả kỹ thuật khác và tuyệt đối cấm sử dụng trong nội hàm của thuật toán này, từ đó đảm bảo không xảy ra bất kỳ sự xung đột không mong muốn nào với các giao thức mạng đang có ý định tái sử dụng chung một cấu trúc phân tách miền.

Đặc biệt đối với phần mở rộng hệ thống VRF, giao thức còn đòi hỏi một thao tác toán học trừu tượng và phức tạp hơn rất nhiều so với kỹ thuật băm thông điệp thông thường: Đó là quá trình ánh xạ một thông điệp văn bản đầu vào trực tiếp thành một điểm vật lý trên đường cong elliptic, một quá trình được giới học thuật định danh là kỹ thuật băm thành điểm.

Đây là một bài toán hóc búa không hề tầm thường đối với các kỹ sư nghiên cứu mật mã, bởi vì người ta không thể đơn thuần lấy một giá trị băm ngẫu nhiên và ngây thơ giải thích nó như là tọa độ của một điểm hình học hợp lệ, do thực tế phũ phàng là không phải mọi giá trị số nguyên đều có thể may mắn tương ứng với một điểm nằm trên đường cong đó.

Để vượt qua trở ngại toán học khổng lồ này, hệ thống quyết định tích hợp phương pháp toán học Elligator 2, một công cụ ánh xạ xác định cấp cao có khả năng chuyển đổi một số nguyên ngẫu nhiên thành một giá trị tọa độ hợp lệ trên phương trình đường cong Montgomery sao cho đa thức bậc ba liên quan luôn luôn sở hữu một căn bậc hai hợp lệ theo mô – đun của hệ thống.

Hàm băm thành điểm sau đó sẽ kết hợp sức mạnh phân tán của băm mật mã học với thuật toán ánh xạ Elligator hai cùng với phép biến đổi song hữu tỷ để có thể tịnh tiến một chuỗi byte tùy ý thành một điểm tọa độ hoàn chỉnh trên cấu trúc đường cong Edwards.

Một thao tác mang tính chất quyết định sự sống còn ở bước cuối cùng là việc hệ thống bắt buộc phải nhân điểm vừa thu được với hệ số cofactor nhằm đảm bảo một cách chắc chắn rằng điểm đầu ra cuối cùng sẽ ngoan ngoãn thuộc về một tập con có bậc giới hạn được tạo ra bởi điểm cơ sở ban đầu. Đây là một điều kiện toán học thiết yếu để các phép tính chữ ký số tiếp theo hoạt động chính xác, bởi vì nếu bỏ qua bước nhân với hệ số này, điểm kết quả rất có thể sẽ rơi vào một tập con nhỏ hơn, từ đó vô tình mở toang cánh cửa cho các cuộc tấn công cấu trúc nhóm con nhỏ khai thác lỗ hổng.

Cuối cùng, hàm băm số hai được hệ thống ưu tiên lựa chọn sử dụng trong ngữ cảnh này với mục đích phân tách miền dữ liệu, đảm bảo thao tác ánh xạ đặc thù này không bao giờ bị nhầm lẫn với các quy trình băm sinh khóa khác của giao thức liên lạc.

## Thuật toán chữ ký số XEdDSA và cơ chế xác thực toàn vẹn dữ liệu

Thuật toán chữ ký số XEdDSA đóng vai trò như một hệ thống thần kinh trung ương trong toàn bộ [kiến trúc bảo mật](https://nhavan.vn/bai-viet/nhan-tin-bao-mat) của giao thức, chịu trách nhiệm thiết lập các bằng chứng mật mã học không thể chối cãi để xác nhận nguồn gốc và tính toàn vẹn của thông điệp. Sơ đồ chữ ký này không được tạo ra trong một không gian biệt lập, mà nó được thiết kế với mục tiêu tối thượng là cho phép quá trình ký điện tử và xác minh dữ liệu có thể được thực thi trực tiếp trên định dạng khóa Montgomery, một định dạng vốn dĩ chỉ dành riêng cho các tác vụ trao đổi khóa Diffie – Hellman.

Đặc tính tương thích ngược vô tiền khoáng hậu này đã giải quyết triệt để bài toán phân mảnh tài nguyên, loại bỏ hoàn toàn [nhu cầu](https://nhavan.vn/bai-viet/nhu-cau-doc-dao) phải duy trì đồng thời hai cặp khóa tư nhân riêng biệt cho từng mục đích bảo mật khác nhau trên cùng một thiết bị vật lý. Đối với các hệ thống truyền thông đa phương tiện quy mô lớn như Signal Protocol, khả năng dùng chung một bộ khóa duy nhất cho cả hai giao thức cốt lõi là trao đổi khóa và ký số mang lại một lợi thế khổng lồ về mặt kiến trúc phần mềm, giúp giảm thiểu đáng kể độ phức tạp của hệ thống quản lý cơ sở dữ liệu, đồng thời hạn chế tối đa các bề mặt tấn công tiềm tàng sinh ra từ quá trình đồng bộ hóa nhiều loại khóa.

Trong phần phân tích chuyên sâu này, chúng ta sẽ lần lượt bóc tách các lớp cấu trúc bên trong của thuật toán, bắt đầu từ quy trình tính toán hàm ký điện tử, tiến tới phân tích cơ chế xác minh tính hợp lệ của chữ ký tại thiết bị nhận, và cuối cùng là đánh giá toàn diện các đặc tính bảo mật ưu việt giúp hệ thống đứng vững trước những nỗ lực giả mạo tinh vi nhất từ các đối thủ trên không gian mạng.

## Quy trình khởi tạo và thuật toán ký điện tử XEdDSA

Thuật toán ký điện tử XEdDSA được kích hoạt thông qua một quy trình nạp dữ liệu vô cùng khắt khe, đòi hỏi hệ thống phải cung cấp đồng thời ba tham số đầu vào mang tính chất quyết định: Khóa tư nhân Montgomery được ký hiệu là k (đại diện cho một số nguyên tuân theo mô – đun q), thông điệp dữ liệu gốc cần được bảo vệ ký hiệu là M (tồn tại dưới dạng một chuỗi byte cấu trúc), và cuối cùng là một khối dữ liệu ngẫu nhiên bảo mật có dung lượng 64 byte được ký hiệu là Z. Kết quả đầu ra của toàn bộ chuỗi tính toán phức tạp này là một chữ ký điện tử hoàn chỉnh mang định dạng _R || s,_ tạo thành một chuỗi byte có độ dài cố định bằng hai lần tham số b bit, trong đó thành phần R có nhiệm vụ mã hóa một điểm tọa độ vật lý trên bề mặt đường cong elliptic, còn thành phần s đóng vai trò mã hóa một số nguyên toán học theo hệ mô – đun q. Nhìn từ góc độ phân tích kiến trúc mật mã, cấu trúc cốt lõi của thuật toán XEdDSA mô phỏng lại gần như hoàn hảo các nguyên lý nền tảng của sơ đồ chữ ký Schnorr [huyền thoại](https://nhavan.vn/bai-viet/hon-ca-quoc-gia), một chuẩn mực bảo mật đã được giới học thuật chứng minh tính đúng đắn qua nhiều thập kỷ cọ xát thực tiễn.

Điểm khởi đầu của chu trình tính toán này là việc hệ thống áp dụng hàm băm số một để trộn lẫn khóa tư nhân Edwards (đã được chuyển đổi nội bộ), nội dung thông điệp M, và khối entropy bổ sung Z nhằm tạo ra một số vô hướng ngẫu nhiên hoàn toàn mới được định danh là r. Tiếp nối thao tác đó, thiết bị sẽ thực hiện phép nhân vô hướng giữa giá trị r vừa sinh ra và điểm cơ sở B của hệ thống đường cong để định hình nên điểm hình học R, chính là phân nửa đầu tiên cấu thành nên khối chữ ký vật lý.

Sự tinh tế của kiến trúc Schnorr nằm ở chỗ quá trình tạo ra thành phần R này hoàn toàn độc lập với phần nội dung thông điệp ở dạng bản rõ, tạo ra một lớp lá chắn toán học che khuất hoàn toàn mọi nỗ lực phân tích ngược nhằm tìm kiếm mối liên hệ giữa chữ ký và dữ liệu gốc.

##

Thành phần cốt lõi thứ hai định hình nên sức mạnh xác thực của chữ ký điện tử chính là quá trình tính toán ra giá trị thử thách, được hệ thống định danh thông qua biến số h. Thuật toán tiến hành khởi tạo giá trị thử thách h này bằng cách đẩy một chuỗi [dữ liệu liên kết](https://nhavan.vn/bai-viet/thuat-toan-aead) bao gồm điểm tọa độ R vừa được sinh ra, khóa công khai Edwards ký hiệu là A, và toàn bộ nội dung của thông điệp gốc M qua một hàm băm mật mã học tiêu chuẩn, sau đó tiến hành thu gọn kết quả theo hệ mô – đun q. Bước tính toán cuối cùng và cũng là thao tác mang tính chất quyết định nhất của toàn bộ thuật toán ký số là việc thiết lập ra phân nửa còn lại của chữ ký, tức là giá trị số nguyên s, thông qua một phương trình tuyến tính vô cùng thanh lịch: S được tính bằng tổng của số vô hướng ngẫu nhiên r và tích số giữa giá trị thử thách h cùng với khóa tư nhân a. Ý nghĩa bảo mật sâu xa của cấu trúc phương trình toán học này nằm ở khả năng cung cấp một bằng chứng không tiết lộ tri thức (zero – knowledge proof) vô cùng hoàn hảo: Nếu một thực thể thứ ba bất kỳ trên mạng internet nắm giữ trong tay giá trị thử thách h, giá trị thành phần s, và khóa công khai A, họ hoàn toàn có đủ cơ sở toán học để xác minh một cách chắc chắn rằng người tạo ra chữ ký thực sự sở hữu khóa tư nhân a, mà không hề yêu cầu người ký đó phải hé lộ dù chỉ một bit thông tin của khóa tư nhân ra môi trường mạng.

Hơn thế nữa, việc các nhà thiết kế kiến trúc chủ động bổ sung thêm một khối dữ liệu entropy Z độc lập vào quá trình tính toán ra giá trị ngẫu nhiên r là một động thái phòng thủ vô cùng xuất sắc. Sự hiện diện của tham số Z đóng vai trò như một cơ chế ngắt mạch an toàn, ngăn chặn triệt để thảm họa bảo mật xảy ra trong tình huống một hệ thống bị lỗi và vô tình tái sử dụng cùng một giá trị r để ký cho hai thông điệp hoàn toàn khác biệt; một sai lầm chết người trong các thuật toán chữ ký truyền thống có thể tạo điều kiện cho các tin tặc sử dụng các phép toán đại số cơ bản để suy ngược ra toàn bộ khóa tư nhân của nạn nhân.

image: https://nhavan.org/anh/van/mat-ma-hoc-22.jpg

Bên cạnh các cơ chế bảo đảm an toàn dữ liệu, khía cạnh hiệu năng xử lý tính toán của thuật toán cũng là một chủ đề thu hút sự quan tâm và tranh luận sâu rộng trong giới phát triển hệ thống nhúng. Việc thuật toán buộc phải gọi thực thi hàm tính toán cặp khóa _calculate_key_pair_ trong mỗi một lần ký điện tử riêng biệt đã vô tình làm gia tăng đáng kể chi phí tiêu hao tài nguyên xử lý so với thuật toán EdDSA thông thường, bởi vì bên trong ruột của hàm tính toán này bắt buộc phải thực thi một phép nhân vô hướng toàn phần _E = kB_ để thiết lập sự tương thích định dạng.

Phép nhân vô hướng với điểm cơ sở này luôn luôn được xem là một trong những khối thao tác ngốn nhiều tài nguyên bộ nhớ và chu kỳ xung nhịp CPU nhất trong toàn bộ hệ sinh thái của ngành mật mã học đường cong elliptic. Đứng trước giới hạn phần cứng của các thiết bị di động thông minh hay các hệ thống cảm biến kết nối vạn vật (IoT) có tài nguyên năng lượng vô cùng eo hẹp, các nhà thiết kế giao thức đã đề xuất một chiến lược tối ưu hóa kiến trúc phần mềm cực kỳ hiệu quả nhằm giải quyết bài toán nút [thắt cổ chai](https://nhavan.vn/bai-viet/ty-suat-nu-gioi) này.

Đối với các ứng dụng phần mềm có yêu cầu phải ký xác thực hàng loạt các thông điệp liên tiếp nhau trong một khoảng thời gian ngắn, thiết bị của bên gửi hoàn toàn có thể chủ động lưu trữ kết quả của điểm tọa độ E vào trong bộ nhớ đệm tốc độ cao (cache) ngay từ lần tính toán đầu tiên. Hành động lưu vết dữ liệu này là hoàn toàn an toàn về mặt an ninh mạng, bởi vì bản thân điểm E không hề chứa đựng bất kỳ thông tin bí mật nào mà thực chất nó chỉ là một hiện thân toán học tương đương với khóa công khai.

Bằng cách tái sử dụng trực tiếp điểm E từ bộ nhớ đệm cho các lần ký tiếp theo thay vì phải khởi động lại các vòng lặp tính toán khổng lồ, hệ thống vẫn có thể tiếp tục thực hiện các bước điều chỉnh bit dấu và nội suy khóa tư nhân a một cách chính xác, từ đó cắt giảm được hàng chục nghìn chu kỳ tính toán dư thừa và đưa tốc độ ký số của XEdDSA tiệm cận hoàn toàn với hiệu suất của các hệ thống chữ ký truyền thống.

Tuy nhiên, các kỹ sư phần mềm cũng luôn phải đối mặt với một sự đánh đổi hiển nhiên: Việc cấp phát không gian bộ nhớ đệm để lưu trữ các giá trị toán học lớn như điểm E sẽ làm tăng thêm độ phức tạp trong quá trình quản trị vòng đời bộ nhớ, đòi hỏi hệ điều hành phải có các cơ chế dọn dẹp rác (garbage collection) cực kỳ an toàn để tránh hiện tượng rò rỉ dữ liệu vùng nhớ.

## Cơ chế xác minh chữ ký và kiểm tra tính hợp lệ

Khi một gói tin mang theo chữ ký điện tử XEdDSA vượt qua môi trường mạng bất trắc và cập bến thiết bị của người nhận, hệ thống sẽ ngay lập tức kích hoạt một quy trình kiểm tra và xác minh tính hợp lệ mang tính chất đa tầng, với đầu vào bao gồm ba tham số đối xứng: Khóa công khai Montgomery của người gửi được ký hiệu là u (tồn tại dưới dạng một chuỗi byte độ dài b bit), nguyên bản thông điệp cần được đối chiếu M, và bản thân khối chữ ký mang cấu trúc _R || s._ Nếu toàn bộ các khâu kiểm thử toán học vượt qua thành công, hệ thống thuật toán sẽ trả về cờ trạng thái _true_ để cho phép luồng dữ liệu đi tiếp; ngược lại, chỉ cần một sai sót nhỏ nhất ở cấp độ bit, hàm xác minh sẽ lập tức trả về _false_ và tiêu hủy toàn bộ gói tin.

Bước phòng thủ đầu tiên và cũng là cánh cổng an ninh quan trọng nhất trong toàn bộ quy trình này chính là khâu kiểm tra biên độ dữ liệu (boundary check), một kỹ thuật nhằm từ chối thẳng thừng và ngay lập tức mọi dữ liệu đầu vào mang giá trị dị thường hoặc không tuân thủ các quy tắc hình học. Cụ thể, hệ thống sẽ thực hiện các phép so sánh logic để đảm bảo rằng tham số khóa công khai u phải tuyệt đối nhỏ hơn giá trị của số nguyên tố p để có thể được công nhận là một phần tử trường hợp lệ; đồng thời, tọa độ y của điểm hình học R bắt buộc phải nhỏ hơn giới hạn toán học hai lũy thừa p; và giá trị số nguyên s phải nhỏ hơn giới hạn hai lũy thừa q để tránh hiện tượng mang theo các bit rác dư thừa.

Việc thiết lập các chốt chặn kiểm tra biên này không phải là một sự cẩn thận thái quá, mà nó là biện pháp chủ động để ngăn chặn các cuộc tấn công đánh lừa hệ thống dựa trên các giá trị biên đặc biệt, đảm bảo rằng mọi quá trình xác minh sau đó đều diễn ra trong một môi trường toán học thuần khiết và mang tính xác định tuyệt đối.

##

Ngay sau khi gói dữ liệu vượt qua vòng kiểm tra biên độ gắt gao, hệ thống xác minh sẽ tiến hành gọi thực thi hàm chuyển đổi _convert_mont_ để biên dịch trực tiếp khóa công khai Montgomery u của người gửi thành một điểm hình học A nằm trên không gian của đường cong Edwards xoắn. Đây là một bước tịnh tiến dữ liệu bắt buộc, bởi vì toàn bộ các phương trình kiểm chứng của sơ đồ chữ ký đều được xây dựng và giải quyết trên nền tảng hình học của Edwards._

Sau khi hệ thống đã xác nhận một cách chắc chắn rằng điểm A vừa được chuyển đổi thực sự nằm ngoan ngoãn trên bề mặt của phương trình đường cong thông qua hàm kiểm tra _on_curve,_ thuật toán sẽ bắt tay vào việc tái tạo lại giá trị thử thách h. Quá trình tái tạo này diễn ra bằng cách thiết bị nhận tự mình thực hiện lại phép băm mật mã học lên chuỗi dữ liệu liên kết bao gồm điểm R (trích xuất từ chữ ký), điểm A (vừa được chuyển đổi), và thông điệp M, sau đó đối chiếu kết quả băm được theo hệ mô – đun q. Khối thao tác này phản ánh một nguyên lý cốt lõi của ngành mật mã học bất đối xứng: Sự tin cậy không đến từ việc tin tưởng mù quáng vào dữ liệu được truyền tải, mà sự tin cậy được thiết lập thông qua việc tự mình thực hiện lại các phép tính phức tạp độc lập để đối chiếu kết quả._

Việc thiết bị nhận có thể độc lập tính toán ra một giá trị thử thách h giống y hệt với giá trị mà thiết bị gửi đã sử dụng trong lúc ký thông điệp chính là bản lề để kết nối phần xác minh toán học ở bước cuối cùng, đồng thời nó cũng loại trừ hoàn toàn khả năng nội dung của thông điệp M đã bị một kẻ tấn công xen giữa âm thầm thay đổi trên đường truyền tải dữ liệu.

Điểm hội tụ cuối cùng định đoạt số phận của chữ ký điện tử nằm ở việc hệ thống giải quyết một phương trình tuyến tính trên không gian đa chiều để đối chiếu xem phương trình xác minh _sB = R + hA_ có thực sự thỏa mãn mọi điều kiện toán học hay không. Để tối ưu hóa quá trình tính toán trên phần mềm máy tính, phương trình này thường được hệ thống tái cấu trúc lại dưới dạng tính toán một điểm đối chứng độc lập _Rcheck_ thông qua công thức _sB – hA,_ sau đó thực hiện lệnh gọi hàm so sánh chuỗi byte thời gian cố định _bytes_equal_ để đánh giá xem điểm _Rcheck_ vừa tính ra có hoàn toàn trùng khớp từng bit với điểm R đã được cung cấp bên trong gói chữ ký hay không._

Sự đúng đắn và tính kỳ diệu của toàn bộ thuật toán này được bảo chứng bởi tính chất phân phối tuyến tính của phép nhân điểm trên bề mặt đường cong elliptic: Nếu toàn bộ quá trình ký số ban đầu là hoàn toàn hợp pháp và không bị giả mạo, thì thành phần s đã được thiết lập theo đúng tỷ lệ _s = r + ha,_ từ đó dẫn đến hệ quả tất yếu là phép tính _sB_ sẽ tự động phân rã thành _rB + haB,_ và cuối cùng tương đương hoàn toàn với _R + hA._ Sự hoàn hảo trong các hệ thức toán học này là minh chứng hùng hồn nhất cho thấy không một kẻ tấn công nào có thể tạo ra một chữ ký giả mạo vượt qua được cửa ải _Rcheck_ nếu như chúng không thực sự nắm giữ khóa tư nhân a trong tay.

Bất kỳ một sự sai lệch nào trong kết quả so sánh, dù chỉ là một bit dữ liệu duy nhất bị đảo ngược do lỗi vật lý của sóng viễn thông hay do một cuộc tấn công tinh vi nhắm vào việc sửa đổi nội dung thông điệp, đều sẽ dẫn đến sự phá vỡ nghiêm trọng tính cân bằng của phương trình xác minh, khiến cho thiết bị nhận lập tức từ chối và phát ra cảnh báo bảo mật về tính toàn vẹn của dữ liệu liên lạc.

## Đặc tính bảo mật và khả năng chống giả mạo

Sự vững chắc của pháo đài bảo mật mang tên XEdDSA được xây dựng trên một móng nền toán học cực kỳ kiên cố: Giả định về độ khó không thể vượt qua của bài toán [logarit rời rạc](https://nhavan.vn/bai-viet/mat-ma-duong-cong) trên hệ thống đường cong elliptic (được giới học thuật định danh là giả định ECDLP). Về mặt bản chất lý thuyết, giả định này khẳng định một cách mạnh mẽ rằng không một thực thể máy tính nào, dù sở hữu năng lực tính toán siêu việt đến đâu trong khuôn khổ của công nghệ bán dẫn truyền thống, có khả năng tính ngược để tìm ra khóa tư nhân a từ một khóa công khai _A = aB_ trong một khoảng thời gian đa thức có thể chấp nhận được.

Khi được đặt vào trong mô hình phân tích oracle ngẫu nhiên (random oracle model) – một mô hình lý tưởng hóa nơi mà các hàm băm mật mã học được giả định là hoạt động như những cỗ máy phân phối sự ngẫu nhiên hoàn hảo – thuật toán XEdDSA đã được các chuyên gia chứng minh bằng toán học là đạt chuẩn an toàn tuyệt đối theo tiêu chí EUF – CMA (tính không thể giả mạo tồn tại dưới các cuộc tấn công lựa chọn thông điệp).

Tiêu chuẩn an ninh khắt khe này đảm bảo rằng một kẻ tấn công có dã tâm, ngay cả khi chúng được quyền gửi vô số thông điệp tự chọn cho nạn nhân và bình thản quan sát hàng nghìn cặp thông điệp cùng chữ ký hợp lệ được trả về, chúng vẫn hoàn toàn bất lực trong việc tự mình ngụy tạo ra một chữ ký hợp lệ mới cho bất kỳ một thông điệp nào khác chưa từng được nạn nhân ký qua.

Khả năng chống chịu phi thường trước mô hình tấn công thích ứng này chứng tỏ rằng cấu trúc của thuật toán đã ngăn chặn mọi ngõ ngách rò rỉ dữ liệu nhạy cảm, giữ cho giá trị của khóa tư nhân luôn được bao bọc an toàn dưới lớp vỏ bọc vô hình của các hàm băm đa tầng và các phép biến đổi không gian.

## Rv = rBv

H = hash4(A || V || R || Rv || M) (mod q)

##

Một trong những đặc tính bảo mật mang tính triết lý và tạo ra sự khác biệt lớn nhất của kiến trúc XEdDSA so với các phiên bản tiền nhiệm chính là sự áp dụng triệt để [tính ngẫu nhiên](https://nhavan.vn/bai-viet/su-kien-ngau-nhien) vào bên trong cấu trúc của mỗi chữ ký điện tử. Nếu một người dùng thực hiện thao tác ký cùng một nội dung thông điệp hai lần liên tiếp bằng cùng một khóa tư nhân duy nhất, hệ thống XEdDSA sẽ trả về hai kết quả chữ ký hoàn toàn khác biệt nhau về mặt cấu trúc bit, do sự can thiệp trực tiếp của khối dữ liệu entropy Z hoàn toàn ngẫu nhiên trong mỗi phiên làm việc.

Phương pháp tiếp cận [động lực](https://nhavan.vn/bai-viet/dong-luc-noi-so) học này hoàn toàn trái ngược với các thiết kế của sơ đồ chữ ký xác định tuyến tính như chuẩn EdDSA gốc (được mô tả trong tài liệu RFC 8032), nơi mà giá trị cốt lõi r luôn được hệ thống tính toán một cách xác định và cố định từ khóa tư nhân cùng nội dung thông điệp gốc.

Mặc dù trong giới nghiên cứu luôn tồn tại một [cuộc tranh luận nảy lửa](https://nhavan.vn/bai-viet/truyen-cuoi-triet-hoc) về ưu và nhược điểm của hai trường phái thiết kế này: Chữ ký xác định có lợi thế loại bỏ hoàn toàn các thảm họa bảo mật phát sinh từ các bộ sinh số ngẫu nhiên kém chất lượng của hệ điều hành, nhưng lại tồn tại một gót chân Achilles chết người khi rất dễ bị hạ gục bởi các cuộc tấn công khai thác lỗi triển khai bộ nhớ dẫn đến việc vô tình tái sử dụng cùng một giá trị r; trong khi đó, chữ ký ngẫu nhiên đòi hỏi một nguồn cung cấp hỗn loạn liên tục và dồi dào, nhưng lại dựng lên một hàng rào phòng thủ vững chắc chống lại các nỗ lực tấn công yêu cầu nạn nhân ký lặp đi lặp lại một thông điệp để thu thập các biểu hiện vật lý của khóa.

Sự lựa chọn thiết kế của XEdDSA chính là một lời giải hoàn hảo nhằm trung hòa những rủi ro đó.

## Vxeddsaverify(u, M, (V || h || s))

If u >= p or V.y >= 2|p| or h >= 2|q| or s >= 2|q|:

## Rv = sBv – hV

Hcheck = hash4(A || V || R || Rv || M) (mod q)

##

Bằng cách thiết lập một cơ chế băm dữ liệu kết hợp đồng thời cả khóa tư nhân dài hạn, nội dung thông điệp nguyên bản và khối entropy ngẫu nhiên Z để tính toán ra giá trị r, hệ thống XEdDSA đã xuất sắc hội tụ được toàn bộ những ưu điểm vượt trội của cả hai trường phái chữ ký mật mã.

Sự pha trộn đỉnh cao này tạo ra một bức tường lửa kép: Ngay cả khi bộ sinh số ngẫu nhiên của hệ điều hành trên thiết bị di động bị hỏng hóc hoặc bị tin tặc kiểm soát một phần dẫn đến việc chuỗi Z trở nên dễ đoán, chữ ký vẫn duy trì được thuộc tính xác định cơ bản và không bao giờ xảy ra tình trạng tái sử dụng giá trị r sinh tử cho hai thông điệp khác nhau, bởi vì khóa tư nhân và nội dung thông điệp M đã tự thân cung cấp một lượng hỗn loạn nền tảng khổng lồ.

Ở chiều hướng ngược lại, khi nguồn ngẫu nhiên hoạt động ổn định và mạnh mẽ, sự hiện diện của tham số Z sẽ cung cấp một lớp ngụy trang hoàn hảo, làm nhiễu loạn mọi thiết bị đo đạc điện từ và vô hiệu hóa hoàn toàn các kỹ thuật tấn công qua kênh kề (side – channel attacks) vốn dựa vào việc quan sát thời gian tính toán hay mức tiêu thụ điện năng của thiết bị vi xử lý trong các vòng lặp tạo chữ ký.

Sự tinh vi trong [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) thiết kế này thể hiện một sự thấu hiểu sâu sắc của các nhà phát triển Signal Protocol đối với sự khắc nghiệt và bất trắc của môi trường triển khai thực tế, nơi mà các rủi ro bảo mật thường không xuất phát từ những lỗ hổng toán học trừu tượng, mà lại bắt nguồn từ những giới hạn phần cứng và những sai lệch vô tình trong quá trình thực thi các dòng mã lập trình ở tầng thấp nhất của thiết bị.

## Hàm ngẫu nhiên có thể xác minh VXEdDSA và khả năng mở rộng

Hàm ngẫu nhiên có thể xác minh VXEdDSA không chỉ đơn thuần là một bản nâng cấp nhỏ lẻ, mà nó là một bước tiến hóa nhảy vọt, mở rộng giới hạn năng lực của hệ thống chữ ký XEdDSA truyền thống để tạo thành một Primitive mật mã học (khối xây dựng cơ bản) hoàn toàn mới. Trong lĩnh vực an toàn thông tin hiện đại, một hàm ngẫu nhiên có thể xác minh, thường được giới học thuật viết tắt là hệ thống VRF, là một công cụ toán học quyền năng cho phép bất kỳ một hệ thống máy tính nào cũng có khả năng tạo ra một chuỗi đầu ra ngẫu nhiên nhưng lại đi kèm với khả năng tự chứng minh được tính hợp lệ của chính sự ngẫu nhiên đó cho toàn thể công chúng, trong khi tuyệt đối không một thế lực nào khác trên mạng có đủ năng lực để tự ý dự đoán hay tính toán trước được chuỗi đầu ra đó nếu như họ không trực tiếp chiếm quyền kiểm soát khóa tư nhân.

Sự ra đời của phần mở rộng VXEdDSA đã đáp ứng một nhu cầu vô cùng cấp thiết trong các kiến trúc hệ thống mạng phi tập trung và các giao thức bảo mật nhóm, nơi mà tính minh bạch trong quá trình sinh số ngẫu nhiên là điều kiện bắt buộc để thiết lập sự đồng thuận tin cậy, nhưng đồng thời tính bảo mật của các khóa định danh vẫn phải được giữ kín tuyệt đối.

Thay vì phải thiết kế một nền tảng toán học mới mẻ và nặng nề, các kỹ sư mật mã đã khéo léo cài cắm các đặc tính của hàm VRF trực tiếp vào bên trong cấu trúc của khóa Montgomery, biến bộ khóa này trở thành một siêu công cụ đa năng có thể thực hiện mượt mà cùng lúc ba trọng trách vĩ đại: Thỏa thuận khóa bí mật Diffie – Hellman, ký xác thực danh tính qua XEdDSA, và cung cấp sự ngẫu nhiên phi tập trung qua VXEdDSA.

Trong phần phân tích tiếp theo, bài nghiên cứu này sẽ lần lượt giải mã các nguyên lý lý thuyết định hình nên sức mạnh của hệ thống VRF, tiến tới giải phẫu quy trình khởi tạo chuỗi số hỗn loạn, và cuối cùng là đánh giá cơ chế tự động xác minh tính toàn vẹn toán học vô cùng tinh xảo của nó.

## Nền tảng lý thuyết của hàm ngẫu nhiên có thể xác minh

Một cấu trúc hàm ngẫu nhiên có thể xác minh (VRF) được định nghĩa trong các tiêu chuẩn học thuật là một cặp hàm toán học [tương hỗ](https://nhavan.vn/bai-viet/dac-diem-gia-dinh) bao gồm hàm ký và hàm xác minh, chịu sự ràng buộc chặt chẽ của ba thuộc tính cốt lõi không thể tách rời nhằm đảm bảo tính toàn vẹn và mức độ tin cậy tuyệt đối của hệ thống.

Thuộc tính nền tảng đầu tiên và cũng là xương sống của mọi ứng dụng VRF chính là tính duy nhất (uniqueness) của dữ liệu. Tính chất này thiết lập một định lý toán học vững chắc rằng đối với mọi cặp tham số bao gồm một khóa công khai cụ thể và một thông điệp văn bản nhất định, hệ thống không gian đại số chỉ tồn tại duy nhất một giá trị đầu ra VRF được coi là hợp lệ.

Quy định khắt khe này đồng nghĩa với việc hoàn toàn không tồn tại bất kỳ một phương thức nào, dù là tinh vi nhất, có thể giúp một kẻ gian lận tạo ra hai bằng chứng toán học khác biệt nhau cho cùng một thông điệp và cùng một khóa công khai mà vẫn có thể lừa gạt được hàm xác minh chấp nhận cả hai bằng chứng đó rồi trả về hai đầu ra VRF trái ngược nhau.

Sự duy nhất này có ý nghĩa sống còn trong việc ngăn chặn các cuộc tấn công phân chia mạng lưới (split – brain attacks) trong các hệ thống blockchain hoặc cơ sở dữ liệu phân tán, nơi mà các nút mạng độc hại thường cố tình tạo ra nhiều phiên bản sự thật khác nhau để thao túng quá trình đồng thuận tập thể và gây ra sự hỗn loạn trong sổ cái ghi chép.

Bằng cách trói buộc đầu ra vào một giá trị duy nhất mang tính xác định toán học, VRF đóng vai trò như một người trọng tài công tâm, buộc mọi thành viên tham gia mạng lưới phải thống nhất hành động dựa trên một kết quả khách quan không thể bị chối bỏ.

##

Hàm _u_to_y_ thực hiện phép biến đổi song hữu tỷ từ tọa độ Montgomery sang Edwards bằng cách tính:

##

Thuộc tính cốt lõi thứ hai tạo nên sự khác biệt giữa VRF và các hàm băm thông thường là tính giả ngẫu nhiên (pseudorandomness) của chuỗi đầu ra. Đặc tính này cung cấp một bảo đảm an ninh mạnh mẽ rằng giá trị đầu ra VRF cuối cùng sẽ hoàn toàn không thể bị phân biệt được với một chuỗi giá trị ngẫu nhiên thực sự (true random) đối với bất kỳ một hệ thống giám sát hay kẻ tấn công nào không nắm giữ khóa tư nhân và chưa từng có cơ hội tận mắt nhìn thấy bằng chứng xác minh chữ ký của thông điệp đó.

Từ góc độ phân tích mật mã học, điều này ngụ ý rằng nội dung của thông điệp gốc và khóa công khai, dù hoàn toàn phơi bày dưới ánh sáng, cũng không mang lại bất kỳ một manh mối toán học hay lợi thế xác suất nào giúp kẻ tấn công thu hẹp không gian tìm kiếm nhằm dự đoán kết quả đầu ra. Sự bảo vệ hoàn hảo này chống lại các mô hình tấn công nhận diện mẫu (pattern recognition) hay các thuật toán học máy (machine learning) cố gắng nội suy cấu trúc của chuỗi ngẫu nhiên từ các dữ liệu [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu).

Chỉ khi nào bên sở hữu khóa tư nhân chủ động quyết định công bố bằng chứng toán học đính kèm, thì tấm màn bí mật mới được vén lên, cho phép các bên liên quan kiểm chứng sự thật.

Sự kết hợp giữa khả năng giữ bí mật tuyệt đối trong bóng tối và khả năng chứng minh công khai ngoài ánh sáng này đã biến VRF trở thành một công cụ lý tưởng cho các ứng dụng xổ số mã hóa (cryptographic lotteries) hoặc việc bầu chọn lãnh đạo ngẫu nhiên (leader election) trong các giao thức mạng ngang hàng, nơi mà tính công bằng và sự minh bạch phải được đảm bảo tối đa mà không tạo cơ hội cho bất kỳ cá nhân nào có thể can thiệp hay dự đoán trước kết quả để trục lợi cá nhân.

image: https://nhavan.org/anh/van/mat-ma-hoc-23.jpg

Thuộc tính quan trọng cuối cùng hoàn thiện nên tam giác sức mạnh của cấu trúc này chính là tính có thể xác minh (verifiability) công khai. Thuộc tính này trao quyền cho bất kỳ một cá nhân hoặc thiết bị máy tính nào, miễn là họ sở hữu trong tay khóa công khai của người phát hành, đều có khả năng tự động thực hiện quá trình đối chiếu để xác minh một cách độc lập và chắc chắn rằng giá trị đầu ra VRF đã được tính toán một cách trung thực và chính xác từ thông điệp gốc bằng chính khóa tư nhân tương ứng, chứ không phải là một chuỗi số rác được nhặt nhạnh ngẫu nhiên trên mạng.

Sự phân quyền trong quá trình xác minh này giải phóng hệ thống khỏi sự phụ thuộc vào các tổ chức xác thực tập trung, trao lại [niềm tin](https://nhavan.vn/bai-viet/chan-ly-duy-nhat) cho nền tảng toán học thuần túy.

Ứng dụng quan trọng nhất và mang tính cách mạng nhất của chuẩn VRF trong bối cảnh các giao thức truyền thông như Signal Protocol chính là khả năng cho phép các hệ thống phần mềm tạo ra vô số các giá trị ngẫu nhiên có thể kiểm chứng chéo lẫn nhau mà không bao giờ yêu cầu phía thiết bị tạo ra chúng phải phơi bày nguồn gốc bí mật hay phương thức sinh số của mình.

Tính năng phi thường này tỏ ra đặc biệt hữu ích và thiết yếu trong việc xây dựng các giao thức trò chuyện nhóm [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep) và các kiến trúc quản lý định danh ẩn danh, nơi mà cộng đồng mạng lưới cần phải đảm bảo tính nhất quán tuyệt đối và sự không thể giả mạo của mọi luồng dữ liệu truyền tải, nhưng lại bị cấm đoán nghiêm ngặt trong việc tiết lộ bất kỳ một mẩu thông tin bí mật nào có thể dẫn đến việc phơi bày danh tính thật hay các mối quan hệ xã hội của những người tham gia giao tiếp vào không gian mạng mở.

## Thuật toán ký VXEdDSA và quá trình sinh chuỗi ngẫu nhiên

Bước vào phân tích chuyên sâu cấu trúc của thuật toán, quá trình khởi tạo hàm ký VXEdDSA yêu cầu hệ thống cung cấp các khối tham số đầu vào hoàn toàn tương đồng với bộ dữ liệu của thuật toán XEdDSA truyền thống, bao gồm khóa tư nhân, thông điệp bảo mật và khối entropy. Tuy nhiên, sự khác biệt mang tính kiến trúc bắt đầu lộ diện rõ rệt ở định dạng của kết quả đầu ra: Thay vì chỉ sinh ra một chữ ký đơn tuyến, thuật toán VXEdDSA xuất bản một bộ dữ liệu song song bao gồm hai thành phần tách biệt.

Thành phần đầu tiên là một khối chữ ký số khổng lồ mang cấu trúc _V || h || s_ với tổng độ dài được hệ thống quy định lên tới 3b bit, trong đó tham số V đảm nhận nhiệm vụ mã hóa một điểm tọa độ vật lý trên đường cong, còn hai tham số h và s tiếp tục truyền thống mã hóa các số nguyên học theo hệ mô – đun q. Thành phần thứ hai, và cũng là viên ngọc quý giá nhất của toàn bộ quá trình xử lý này, chính là chuỗi byte đầu ra của hàm VRF, được hệ thống ký hiệu là v và sở hữu một độ dài vật lý bằng b bit.

Chuỗi giá trị v này không được tạo ra một cách ngẫu nhiên vô tội vạ, mà nó là kết tinh của một phép tính toán học phức tạp bằng cách nhân trực tiếp điểm tọa độ đầu ra V với hằng số hệ số c của phương trình đường cong, từ đó đảm bảo chuỗi giá trị này mang đầy đủ các đặc tính của một số giả ngẫu nhiên an toàn.

Sự phân tách rạch ròi giữa bản thân chữ ký dùng để làm bằng chứng xác thực và chuỗi giá trị ngẫu nhiên dùng làm dữ liệu đầu vào cho các giao thức khác giúp hệ thống phần mềm có thể linh hoạt hơn trong việc định tuyến và bảo vệ tài nguyên thông tin, ngăn chặn tình trạng lộ lọt dữ liệu chéo giữa các module chức năng.

##

Hàm _u_to_y_ thực hiện phép biến đổi song hữu tỷ bằng cách tính:

##

Điểm mấu chốt tạo nên sự đột phá trong cấu trúc vận hành của thuật toán VXEdDSA, và cũng là nút thắt toán học phân tách nó hoàn toàn khỏi mọi biến thể chữ ký điện tử truyền thống, nằm ở sự xuất hiện của điểm tọa độ Bv. Hệ thống tiến hành định hình điểm Bv này thông qua một lệnh gọi đến hàm tính toán cấp cao _hash_to_point,_ với tham số truyền vào là sự kết hợp của khóa công khai A và nội dung thông điệp M. Kết quả của thao tác này là một điểm tọa độ trên đường cong elliptic được tính toán một cách mang tính xác định tuyệt đối từ các thông tin hoàn toàn công khai, tạo ra một bệ phóng hình học chung cho cả hai phía gửi và nhận.

Ngay sau khi thiết lập được bệ phóng Bv, thuật toán sẽ chỉ định khóa tư nhân a thực hiện một phép nhân vô hướng lên chính điểm này, sinh ra điểm hình học V thông qua phương trình _V = aBv._ Điểm tọa độ V này không chỉ đơn thuần là một biến số trung gian, mà nó vươn lên trở thành nền tảng gốc rễ định đoạt toàn bộ sức mạnh của chuỗi đầu ra VRF: Bởi vì bệ phóng Bv được tính toán một cách công khai minh bạch từ khóa công khai và văn bản thông điệp, nên bất kỳ một cá nhân nào trên mạng lưới cũng có quyền truy cập và tính toán ra Bv một cách chính xác; nhưng điều kỳ diệu là chỉ duy nhất thực thể nắm giữ khóa tư nhân bí mật a mới có đủ năng lực toán học để thực thi phép nhân vô hướng và đẩy Bv vươn tới tọa độ của điểm V. Sự bất đối xứng trong năng lực tính toán này chính là lõi bảo mật, đảm bảo quyền năng tạo ra chuỗi ngẫu nhiên VRF luôn nằm gọn trong tay của chủ sở hữu hợp pháp của bộ khóa, đồng thời biến điểm V trở thành một dấu vân tay [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) độc nhất vô nhị không thể bị sao chép hay làm giả bằng bất kỳ công cụ nào.

Từ tọa độ của điểm V mang đậm dấu ấn cá nhân này, hệ thống sẽ tiến hành các thao tác chiết xuất để thu hoạch chuỗi đầu ra VRF cuối cùng. Thuật toán kích hoạt hàm băm bảo mật số năm – một hàm băm được chỉ định riêng biệt nhằm phân tách miền dữ liệu tránh các xung đột – và áp dụng nó lên giá trị tích của điểm V nhân với hệ số c, để từ đó sinh ra chuỗi byte v mang cấu trúc _v = hash5(cV)_ tuân theo mô – đun giới hạn.

Chuỗi giá trị v này được chứng minh bằng toán học là hoàn toàn duy nhất đối với mỗi một cặp kết hợp cụ thể giữa khóa bảo mật và thông điệp văn bản, bởi vì bản thân điểm tọa độ V vốn đã mang tính duy nhất tuyệt đối do sự ràng buộc của hàm băm thành điểm ở các bước trước.

Hơn thế nữa, tính chất hoàn toàn không thể đoán trước của chuỗi kết quả này được bảo vệ bởi lớp giáp vững chắc của hàm băm số năm, một công cụ có khả năng làm mờ nhạt và xóa sạch mọi dấu vết về cấu trúc hình học của điểm V, biến nó thành một luồng dữ liệu hỗn loạn thuần túy không chứa bất kỳ một manh mối đại số nào.

Thậm chí ngay cả khi một tin tặc có khả năng tiếp cận và phân tích hàng nghìn chuỗi đầu ra v khác nhau, họ cũng không bao giờ có thể tìm ra được bất kỳ một quy luật phân phối thống kê nào để có thể nội suy ngược trở lại phương trình đường cong ban đầu.

Khối lượng tính toán khổng lồ và sự đan xen của các tầng băm bảo mật trong quy trình này đã thiết lập nên một mô hình sinh số giả ngẫu nhiên có độ vững chắc tối đa, sẵn sàng đáp ứng những yêu cầu an ninh mạng khắt khe nhất của thời đại công nghệ số.

## Quy trình xác minh và đánh giá tính hợp lệ của hàm VXEdDSA

Chuyển sang phía bên kia của cầu nối viễn thông, quy trình xác minh tính hợp lệ của gói tin mang chuẩn VXEdDSA là một quá trình xét duyệt đa tầng đòi hỏi sự chính xác tuyệt đối, với đầu vào bắt buộc bao gồm khóa công khai Montgomery u, văn bản thông điệp gốc M, và bộ chữ ký số khổng lồ mang cấu trúc _V || h || s._ Nhằm bảo vệ hệ thống trước các phương thức chèn mã độc vào bộ nhớ, thiết bị nhận sẽ ngay lập tức kích hoạt một loạt các rào chắn kiểm tra biên độ dữ liệu cực kỳ khắt khe: Hệ thống tiến hành kiểm chứng xem khóa công khai u có vi phạm giới hạn số nguyên tố p hay không, tọa độ y của điểm V có vượt quá sức chứa bộ nhớ của hai lũy thừa p hay không, và hai tham số nguyên h cùng s có nằm trong khoảng an toàn của hai lũy thừa q hay không.

Mọi dữ liệu không thỏa mãn các điều kiện biên này sẽ bị hệ thống từ chối vô điều kiện nhằm ngăn ngừa hiện tượng tràn bộ đệm. Nếu các khối dữ liệu vượt qua vòng kiểm tra sơ bộ, thuật toán sẽ gọi hàm chuyển đổi để biến khóa u thành điểm A trên đường cong Edwards, đồng thời tái lập lại bệ phóng Bv thông qua hàm băm thành điểm.

Một thao tác kiểm định mang tính chất sinh tử ở giai đoạn này là việc hệ thống phải thực hiện các phép chiếu toán học để loại bỏ các trường hợp suy biến có thể bị khai thác bởi kẻ tấn công.

Cụ thể, thiết bị sẽ kiểm tra các hệ thức _cA == I,_ _cV == I,_ và _Bv == I;_ nếu bất kỳ một hệ thức nào trả về giá trị đúng, điều đó có nghĩa là điểm A, điểm V hoặc điểm bệ phóng Bv đang mang giá trị của điểm đơn vị I nhân với hệ số, tức là chúng đang nằm gọn bên trong một tập con rất nhỏ của không gian nhóm điểm.

Hiện tượng suy biến toán học này là một lỗ hổng chí mạng có thể mở đường cho các cuộc tấn công cấu trúc nhóm con nhỏ (small subgroup attack), và là một dấu hiệu rõ ràng nhất cho thấy dữ liệu đầu vào đã bị kẻ thù chế tạo một cách đặc biệt nhằm đánh sập hệ thống xác thực, buộc thiết bị phải lập tức hủy bỏ toàn bộ phiên làm việc.

Sau khi đã dọn dẹp sạch sẽ mọi rủi ro tiềm tàng từ các giá trị biên dị thường và các điểm suy biến, hệ thống sẽ tự tin bước vào giai đoạn tái tạo lại các tham số chứng minh để thực hiện đối chiếu cuối cùng. Khối vi xử lý của thiết bị nhận sẽ tự mình thực thi các phép nhân vô hướng phức tạp để tính toán lại điểm tọa độ R thông qua công thức _R = sB – hA,_ và điểm tọa độ thứ cấp Rv thông qua công thức _Rv = sBv – hV._ Quá trình tính toán kép này đảm bảo rằng toàn bộ các mối liên hệ đại số giữa các điểm trong không gian đường cong đều được duy trì sự toàn vẹn.

Kế tiếp, thiết bị nhận tiến hành xây dựng lại giá trị thử thách đối chứng mang tên _hcheck_ bằng cách sử dụng chính hàm băm số bốn để nén chuỗi dữ liệu liên kết bao gồm điểm A, điểm V, điểm R vừa tính được, điểm Rv và thông điệp M, sau đó thu gọn kết quả theo hệ mô – đun q. Đây là khoảnh khắc phán quyết của toàn bộ thuật toán: Hệ thống sẽ gọi hàm kiểm tra tính tương đương của chuỗi byte để xem xét liệu giá trị _hcheck_ vừa được tái thiết lập có khớp hoàn toàn đến từng bit cuối cùng với giá trị h đã được cung cấp bên trong khối chữ ký hay không.

Tầm quan trọng của sự trùng khớp tuyệt đối này không thể bị cường điệu hóa, bởi vì nó là bằng chứng duy nhất và không thể bị làm giả chứng minh rằng tất cả các thao tác tính toán từ phía người gửi, bao gồm cả việc sử dụng đúng khóa tư nhân bí mật, đã được tuân thủ nghiêm ngặt theo đúng đặc tả của chuẩn giao thức mà không hề có sự nhúng tay chỉnh sửa của bất kỳ thế lực trung gian nào.

Nếu như sự khớp nối của giá trị h được xác nhận, hệ thống mới chính thức chuyển sang thực thi lệnh băm _hash5(cV)_ để tái tạo lại giá trị đầu ra VRF v và trả về nó cho các ứng dụng phần mềm tầng trên khai thác. Sự vĩ đại của cơ chế xác minh này, và cũng là bằng chứng bảo mật tối thượng của nó, đều bắt nguồn trực tiếp từ giả định sức mạnh của bài toán ECDLP: Nếu như trong một vũ trụ song song tồn tại hai giá trị điểm V và V' hoàn toàn khác biệt nhau nhưng bằng một cách nào đó lại có thể cùng vượt qua được lưới lọc xác minh của hàm số cho cùng một nội dung thông điệp và khóa công khai, thì dựa vào hệ thức cơ bản _V = aBv_ và _V' = a'Bv,_ các [nhà toán học](https://nhavan.vn/bai-viet/triet-hoc-toan-hoc) hoàn toàn có thể chứng minh được rằng khóa tư nhân a bắt buộc phải tương đương với a' theo giới hạn mô – đun q. Tuy nhiên, kết luận logic này lại lập tức dẫn đến một nghịch lý không thể giải quyết và mâu thuẫn hoàn toàn với nền tảng lý thuyết của bài toán ECDLP nếu như a thực sự khác a'.

Nghịch lý toán học kinh điển này là minh chứng đanh thép và không thể phản bác nhất khẳng định rằng: Việc một kẻ tấn công cố tình tạo ra một chuỗi đầu ra VRF giả mạo (hoặc bất kỳ một bằng chứng xác minh nào khác) mà có thể qua mặt được các hàm kiểm tra của hệ thống là một nhiệm vụ hoàn toàn bất khả thi cả về mặt lý thuyết lẫn khả năng tính toán vật lý.

Tổng kết lại, kiến trúc toàn diện của hệ thống hàm ngẫu nhiên có thể xác minh VXEdDSA không chỉ bổ sung thêm một lớp ngụy trang tuyệt hảo cho thông tin số, mà nó còn tái định nghĩa lại khái niệm về sự tin cậy trong môi trường mạng lưới, nơi mà các thực thể kỹ thuật số hoàn toàn có thể tự chứng minh giá trị của mình thông qua những phương trình đại số minh bạch mà không cần phải tiết lộ bất kỳ bí mật cốt lõi nào của bản thân.

## Phân tích kỹ thuật và khả năng ứng dụng của đường cong Curve25519

Đường cong elliptic Curve25519 hiện đang vươn lên trở thành sự lựa chọn mặc định và phổ biến nhất trên toàn cầu cho việc triển khai hệ thống chữ ký số XEdDSA cũng như hàm ngẫu nhiên có thể xác minh VXEdDSA, qua đó tạo thành hai chuẩn giao thức tương ứng mang tên XEd25519 và VXEd25519. Nền tảng toán học này được thiết kế và công bố bởi nhà mật mã học tài năng Daniel Bernstein (1971) với một tầm nhìn xa trông rộng: Thiết lập một sự cân bằng hoàn hảo và tối ưu hóa đồng thời cho ba yếu tố cốt lõi bao gồm hiệu suất thực thi trên các phần mềm phổ thông, mức độ an toàn trong quá trình triển khai thực tế, và năng lực bảo mật mật mã học ở cấp độ cao nhất.

Sự xuất hiện của đường cong Curve25519 đã phá vỡ thế độc tôn của các chuẩn đường cong do Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ ban hành trước đó, đồng thời giải quyết triệt để những lo ngại của cộng đồng công nghệ về các hằng số toán học không minh bạch có thể chứa đựng các cửa hậu (backdoor) do các cơ quan tình báo cài cắm.

Trong kiến trúc của thuật toán chữ ký, đường cong này không chỉ cung cấp một môi trường đại số vững chắc để các điểm tọa độ tương tác, mà nó còn sở hữu những đặc tính hình học vô cùng đặc biệt cho phép các kỹ sư phần mềm có thể khai thác tối đa sức mạnh của hệ thống phần cứng mà không cần phải viện đến các bộ đồng xử lý mật mã chuyên dụng.

Trong phần phân tích chuyên sâu này, chúng ta sẽ lần lượt bóc tách các lớp cấu trúc của đường cong Curve25519, bắt đầu từ việc giải phẫu hệ thống tham số và phương trình toán học nền tảng, tiến tới đánh giá [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) tương thích ngược vô cùng quan trọng với tiêu chuẩn chữ ký Ed25519 gốc, và cuối cùng là làm rõ những điểm khác biệt mang tính khắt khe trong quy trình xác minh chữ ký nhằm đảm bảo tính nhất quán tuyệt đối trên toàn mạng lưới.

### Cấu trúc tham số và phương trình toán học của đường cong

Hệ thống đường cong Curve25519 định hình môi trường hoạt động cho thuật toán XEdDSA thông qua một bộ tham số toán học được tinh chỉnh cực kỳ khắt khe, bắt đầu bằng việc thiết lập điểm cơ sở B thông qua hàm chuyển đổi toán học _convert_mont_ áp dụng lên giá trị số chín, và xác định điểm đơn vị I nằm tại tọa độ x bằng không và y bằng một. Trái tim của toàn bộ hệ thống đại số này chính là số nguyên tố trường p, mang một giá trị khổng lồ bằng hai lũy thừa hai trăm năm mươi lăm trừ đi mười chín, một con số được giới học thuật phân loại là số nguyên tố Mersenne gần._

Việc lựa chọn một số nguyên tố mang cấu trúc Mersenne gần hoàn toàn không phải là một sự tình cờ ngẫu nhiên, mà nó là một quyết định thiết kế mang [tính chiến lược](https://nhavan.vn/bai-viet/khoi-phuc-tu-duy) nhằm tạo điều kiện cho các trình biên dịch phần mềm có thể thực hiện các bước tối ưu hóa đặc biệt sâu sắc trong quá trình tính toán phép nhân theo mô – đun.

Thay vì phải tiêu tốn hàng nghìn chu kỳ xung nhịp của bộ vi xử lý trung tâm để thực hiện một phép tính chia mô – đun thực sự bằng các thuật toán chia dài truyền thống, các kỹ sư lập trình có thể khéo léo thay thế chúng bằng một chuỗi các phép dịch chuyển bit (bit shift) và các phép cộng số học đơn giản.

Điều này cho phép đường cong Curve25519 đạt được tốc độ khởi tạo chữ ký và trao đổi khóa nhanh đến mức kinh ngạc, ngay cả khi nó phải vận hành trên các nền tảng phần cứng đời cũ hoặc các thiết bị di động không được trang bị các tập lệnh mở rộng dành riêng cho mật mã học.

image: https://nhavan.org/anh/van/mat-ma-hoc-24.jpg

Bên cạnh số nguyên tố trường, kiến trúc của hệ thống còn được định hình bởi tham số bậc của điểm cơ sở q, mang một giá trị số nguyên tố khổng lồ kéo dài hàng chục chữ số, kết hợp cùng với một hệ số hiệu chỉnh (cofactor) c có giá trị bằng tám. Trong không gian hình học này, phương trình đường cong Edwards xoắn tương ứng được biểu diễn dưới dạng đẳng thức _ – x² + y² = 1 + dx²y²,_ với hằng số d mang giá trị âm một trăm hai mươi mốt nghìn sáu trăm sáu mươi lăm chia cho một trăm hai mươi mốt nghìn sáu trăm sáu mươi sáu theo mô – đun p. Để thiết lập khả năng tương tác với các khóa định dạng Montgomery, thuật toán áp dụng một hàm biến đổi mang tên _u_to_y,_ thực hiện phép biến đổi song hữu tỷ từ tọa độ u sang tọa độ y thông qua công thức lấy u trừ một nhân với nghịch đảo mô – đun của u cộng một.

Dưới góc nhìn của toán học giải tích cao cấp, đây chính là một dạng của phép biến đổi phân tuyến Möbius kinh điển, đóng vai trò như một lăng kính hình học kỳ diệu có khả năng ánh xạ và bóp méo không gian, biến một điểm tọa độ nằm trên bề mặt của hình elip Montgomery thành một điểm tương đương nằm trên bề mặt của đường cong Edwards xoắn mà hoàn toàn không làm suy suyển hay rò rỉ bất kỳ một thông tin đại số nào liên quan đến bài toán logarit rời rạc.

Cấu trúc tham số phức tạp này còn được bổ sung thêm hằng số Montgomery A mang giá trị bốn trăm tám mươi sáu nghìn sáu trăm sáu mươi hai, tham số Elligator n mang giá trị bằng hai, cùng với các quy định về độ dài bit chuẩn hóa như độ dài p bằng hai trăm năm mươi lăm, độ dài q bằng hai trăm năm mươi ba, và độ dài lưu trữ vật lý b bằng hai trăm năm mươi sáu bit.

Sự hiện diện của hệ số hiệu chỉnh bằng tám là một chi tiết kỹ thuật vô cùng nhạy cảm và cần được các nhà phát triển phần mềm đặc biệt lưu tâm.

Bởi vì đường cong Curve25519 không tạo ra một nhóm điểm có bậc là một số nguyên tố tuyệt đối, mà nó tạo ra một nhóm điểm mà tổng số lượng các điểm bằng tích của số nguyên tố q và hệ số tám, điều này vô tình tạo ra các tập con nhỏ (small subgroups) bên trong cấu trúc không gian đại số. Nếu một kẻ tấn công khôn ngoan có thể lừa hệ thống tiếp nhận một khóa công khai nằm lọt thỏm bên trong các tập con nhỏ này, chúng có thể buộc hệ thống của nạn nhân tiết lộ một vài bit của khóa tư nhân sau mỗi lần thực hiện phép tính nhân vô hướng.

Chính vì rủi ro rò rỉ thông tin tinh vi này, các hàm chức năng như băm thành điểm trong phần mở rộng VXEdDSA bắt buộc phải thực hiện thao tác nhân điểm kết quả với hệ số hiệu chỉnh c nhằm đẩy điểm đó trở về lại nhóm điểm chính an toàn, bóp nghẹt mọi âm mưu khai thác cấu trúc nhóm con từ trong trứng nước.

### Khả năng tương thích ngược và mối quan hệ với tiêu chuẩn Ed25519

Một trong những thành tựu kỹ thuật vĩ đại nhất và mang tính thực tiễn cao nhất của hệ thống thuật toán XEd25519 chính là khả năng thiết lập một mối quan hệ tương thích ngược vô cùng hoàn hảo với tiêu chuẩn chữ ký Ed25519 truyền thống đang được triển khai rộng rãi trên toàn cầu. Tài liệu đặc tả công bố một mệnh đề toán học quan trọng: Một chữ ký được sinh ra bởi thuật toán XEd25519 hoàn toàn được hệ thống công nhận là một chữ ký Ed25519 hợp lệ và ngược lại, với một điều kiện tiên quyết duy nhất là khóa công khai đi kèm phải được thực hiện phép biến đổi song hữu tỷ trước khi đưa vào hàm đánh giá.

Cụ thể hơn, nếu một hệ thống phần mềm trích xuất khóa tư nhân Montgomery k, sau đó sử dụng hàm tính toán cặp khóa _calculate_key_pair_ để nội suy ra cặp khóa Edwards tương ứng, và cuối cùng tiến hành ký một văn bản thông điệp M bằng thuật toán _xeddsa_sign,_ thì khối chữ ký thu được cuối cùng sẽ hoàn toàn thỏa mãn mọi phương trình kiểm chứng của chuẩn Ed25519 đối với khóa công khai Edwards và thông điệp M đó. Tính chất đối xứng này cũng hoạt động trơn tru ở chiều ngược lại: Mọi chữ ký Ed25519 hợp pháp đang tồn tại trên không gian mạng đều sẽ tự động được hệ thống XEd25519 chấp nhận là hợp lệ, miễn là khóa công khai Edwards tương ứng của chữ ký đó sở hữu một bit dấu mang giá trị bằng không._

Khả năng tương thích ngược đa chiều này mang lại một ý nghĩa vô cùng to lớn về mặt triển khai cơ sở hạ tầng mạng và tích hợp hệ thống sinh thái phần mềm. Trong thực tế ngành công nghiệp phần mềm, có hàng nghìn thư viện mật mã học và các hệ thống máy chủ phân tán đã được lập trình cứng (hard – coded) để hỗ trợ tiêu chuẩn Ed25519 trong suốt nhiều năm qua.

Việc yêu cầu toàn bộ các hệ thống này phải đồng loạt nâng cấp hoặc viết lại mã nguồn để hỗ trợ một chuẩn chữ ký hoàn toàn mới là một [nhiệm vụ bất khả thi](https://nhavan.vn/bai-viet/triet-ly-kaizen) và tiềm ẩn vô số rủi ro gây gián đoạn dịch vụ.

Nhờ có tính chất tương thích của XEd25519, các thư viện mã nguồn mở phổ biến như libsodium hoàn toàn có năng lực xác minh các khối chữ ký do XEd25519 tạo ra mà không cần phải sửa đổi dù chỉ một dòng mã lệnh logic bên trong lõi thuật toán xác minh; hệ thống máy chủ chỉ cần chèn thêm một lớp hàm chức năng trung gian nhỏ bé ở vòng ngoài để thực hiện bước chuyển đổi khóa công khai từ định dạng Montgomery sang định dạng Edwards trước khi đẩy dữ liệu vào bộ máy kiểm chứng.

Điều này giúp các tập đoàn công nghệ và các tổ chức quản trị mạng tiết kiệm được hàng triệu đô la chi phí tái cấu trúc phần mềm, đồng thời rút ngắn đáng kể thời gian đưa các sản phẩm truyền thông bảo mật mới tích hợp khả năng kháng lượng tử ra thị trường đại chúng.

Mặc dù sự tương thích giữa hai hệ thống mang lại những lợi ích không thể phủ nhận, nhưng nó cũng đặt ra một số thách thức kỹ thuật liên quan đến việc xử lý các trường hợp ngoại lệ, đặc biệt là khi đối mặt với rào cản mang tên bit dấu. Trong chuẩn Ed25519, một khóa công khai hợp lệ hoàn toàn có thể sở hữu một bit dấu mang giá trị bằng một, phản ánh một nghiệm hợp pháp khác của phương trình đường cong trên mặt phẳng tọa độ.

Tuy nhiên, do giới hạn của phép biến đổi song hữu tỷ từ nền tảng Montgomery (không có thông tin về [chiều không gian](https://nhavan.vn/bai-viet/ket-cau-thoi-gian) v), hàm chuyển đổi _convert_mont_ của thuật toán XEdDSA luôn luôn áp đặt cưỡng bức bit dấu của mọi khóa công khai phải trở về giá trị bằng không._

Điều này dẫn đến một hệ quả tất yếu là hệ thống XEdDSA sẽ không thể nào xác minh trực tiếp được những chữ ký Ed25519 cũ vốn được ký bởi các khóa công khai có bit dấu bằng một. Đứng trước rào cản này, thay vì [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) bẻ cong các quy tắc đại số, hệ thống buộc phải chấp nhận đây là một giới hạn thiết kế có chủ đích.

Việc ép buộc đồng bộ hóa bit dấu về mức không đảm bảo rằng hệ sinh thái khóa do XEdDSA tạo ra luôn duy trì tính đồng nhất tuyệt đối, ngăn chặn tình trạng phân mảnh định dạng khóa và loại trừ hoàn toàn nguy cơ xảy ra các lỗi không xác định khi nhiều thư viện phần mềm khác nhau cố gắng diễn giải cùng một chuỗi byte dữ liệu theo những cách thức trái ngược nhau.

### Những điểm khác biệt trong quy trình xác minh

Khi nghiên cứu sâu vào quá trình kiểm tra tính hợp lệ của dữ liệu, chúng ta có thể nhận thấy một sự khác biệt sâu sắc về mặt triết lý thiết kế giữa chuẩn Ed25519 gốc và hệ thống XEd25519 hiện đại, đặc biệt là trong mức độ khoan dung đối với các dữ liệu đầu vào mang tính chất dị thường.

Trong các tài liệu mô tả chuẩn Ed25519 truyền thống, các nhà thiết kế đã cố tình để mở một số không gian linh hoạt cho các kỹ sư lập trình tự do tinh chỉnh hành vi của phần mềm trong việc chấp nhận hay từ chối một số loại chữ ký không hoàn toàn hợp lệ về mặt hình thức: Ví dụ như việc cho phép chấp nhận các chữ ký sở hữu tham số s chưa được tối giản hoàn toàn theo quy mô của hệ mô – đun q, hoặc cung cấp quyền tự do lựa chọn xem có nên nhân thêm hệ số hiệu chỉnh c vào trong phương trình xác minh toán học hay không.

Mặc dù sự linh hoạt này tạo ra sự thoải mái nhất định trong việc lập trình, nhưng nó lại vô tình gieo mầm cho một thảm họa về mặt đồng thuận trên quy mô mạng lưới toàn cầu: Các thư viện phần mềm Ed25519 do các nhóm phát triển khác nhau viết ra sẽ có những phản ứng hoàn toàn không nhất quán trong việc phán quyết số phận của cùng một chữ ký.

Hiện tượng một nút mạng thì hân hoan chấp nhận chữ ký trong khi nút mạng khác lại kiên quyết từ chối có thể dẫn đến sự sụp đổ dây chuyền (forking) của các hệ thống cơ sở dữ liệu phân tán hoặc các giao thức đồng thuận theo chuỗi khối.

Nhận thức rõ ràng mối nguy hiểm tiềm tàng từ sự thiếu nhất quán này, các [kiến trúc sư](https://nhavan.vn/bai-viet/nhung-ngoi-nha-nho) của thuật toán XEdDSA đã quyết định xóa bỏ hoàn toàn mọi sự mơ hồ và thiết lập một bộ quy tắc xác minh mang tính chất độc tài và không có ngoại lệ nhằm đảm bảo tính xác định (determinism) tuyệt đối cho hệ thống.

Thuật toán quy định một cách cứng rắn rằng hệ thống phải lập tức từ chối tham số s nếu như hệ thống phát hiện ra nó có chứa các bit dư thừa vượt qua giới hạn không gian, nhưng đồng thời lại không ép buộc khắt khe đến mức bắt nó phải được giảm trừ hoàn toàn xuống mức tối thiểu. Hơn thế nữa, phương trình kiểm chứng tuyến tính bắt buộc phải được thực thi ở trạng thái nguyên bản mà tuyệt đối không được phép nhân thêm hệ số hiệu chỉnh c vào các toán hạng.

Những sự lựa chọn mang tính ép buộc này không phải là những quyết định bốc đồng, mà chúng được tính toán cực kỳ tỉ mỉ để có thể đồng điệu một cách hoàn hảo với hành vi thực tế của đại đa số các thư viện triển khai Ed25519 đang thống trị trên thị trường công nghệ – tiêu biểu nhất là thư viện libsodium và bộ công cụ đánh giá SUPERCOP.

Bằng cách sao chép và tiêu chuẩn hóa chính xác hành vi của những thư viện đầu ngành này, hệ thống XEdDSA đã thành công trong việc né tránh mọi trường hợp biên (edge cases) có khả năng gây ra phản ứng bất đồng bộ giữa các môi trường phần mềm khác nhau. Sự khắt khe và tính xác định này mang một tầm quan trọng mang tính chất sống còn trong bối cảnh các hệ thống liên lạc nhắn tin bảo mật phân tán, nơi mà người gửi sử dụng một thiết bị điện thoại chạy hệ điều hành này, trong khi người nhận lại sử dụng một máy tính cá nhân chạy nền tảng phần mềm khác do một nhóm lập trình viên khác phát triển.

Việc đảm bảo rằng cả hai phía truyền thông đều luôn luôn đưa ra một kết luận đồng nhất về tính hợp lệ của một gói tin chữ ký – bất kể chúng được xử lý bằng ngôn ngữ lập trình nào hay trên kiến trúc phần cứng nào – chính là chất keo kết dính giữ cho toàn bộ mạng lưới viễn thông không bị phân mảnh, duy trì một [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) người dùng liền mạch và một pháo đài bảo mật không có điểm mù trước các cuộc tấn công khai thác lỗi diễn giải dữ liệu.

## Phân tích kiến trúc và mức độ bảo mật của đường cong Curve448

Nếu như đường cong Curve25519 được xem là giải pháp hoàn hảo cho các nhu cầu liên lạc bảo mật thường nhật với tốc độ cao, thì đường cong elliptic Curve448 lại được định vị như một pháo đài [bất khả xâm phạm](https://nhavan.vn/bai-viet/bat-kha-xam-pham) dành riêng cho các thông tin tối mật mang tầm cỡ quốc gia, tạo thành các hệ thống chữ ký XEd448 và hàm ngẫu nhiên VXEd448.

Được kiến tạo bởi nhà toán học xuất chúng Mike Hamburg, đường cong Curve448 mang đến một bước nhảy vọt về cấp độ an toàn, cung cấp một vùng đệm bảo mật khổng lồ lên tới khoảng 224 bit so với mức giới hạn 128 bit của thế hệ trước.

Tuy nhiên, trong thế giới vật lý và toán học, mọi sức mạnh vượt trội đều đòi hỏi một cái giá tương xứng: Việc gia tăng kích thước không gian số đã dẫn đến hệ quả là các khối chữ ký và khóa công khai vật lý trở nên cồng kềnh hơn, đồng thời tốc độ xử lý các phương trình đại số cũng suy giảm một cách rõ rệt.

Bất chấp những đánh đổi về mặt hiệu suất, Curve448 vẫn được Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ trang trọng đưa vào danh sách các đường cong được đặc biệt khuyến nghị trong tiêu chuẩn an toàn FIPS 186 – 5, khẳng định vị thế của nó như một trụ cột vững chắc trong hạ tầng mật mã học hiện đại.

Trong phần phân tích này, chúng ta sẽ lần lượt giải mã các thông số kỹ thuật ẩn sâu bên trong cấu trúc phương trình Goldilocks, thực hiện một phép so sánh toàn diện về năng lực phòng thủ và hiệu năng giữa hai hệ thống đường cong, và cuối cùng là làm sáng tỏ những điểm khác biệt tinh tế trong thiết kế của XEd448 so với các đề xuất xây dựng chữ ký EdDSA khác đang tồn tại trên bản đồ nghiên cứu.

### Thông số kỹ thuật và cấu trúc phương trình đường cong Goldilocks

Kiến trúc toán học của đường cong Curve448 được xây dựng trên một bộ khung tham số đồ sộ, khởi đầu bằng việc thiết lập điểm cơ sở B thông qua hàm chuyển đổi áp dụng lên giá trị số năm, và duy trì điểm đơn vị I tại tọa độ x bằng không và y bằng một tương tự như hệ thống tiền nhiệm. Điểm nhấn làm nên danh tiếng của đường cong này chính là cấu trúc của số nguyên tố trường p, mang một giá trị khổng lồ tương đương với hai lũy thừa bốn trăm bốn mươi tám trừ đi hai lũy thừa hai trăm hai mươi tư rồi trừ tiếp đi một.

Cấu trúc số học đặc biệt này được giới toán học toàn cầu trân trọng gọi bằng cái tên số nguyên tố Goldilocks (Cô bé tóc vàng), một danh xưng ẩn dụ cho sự hoàn hảo _vừa đủ_ của nó: Nó sở hữu một tỷ lệ vàng (golden ratio) vô cùng thuận lợi để các kỹ sư vi mạch có thể thiết kế các mạch phần cứng nhân mô – đun với hiệu suất cực cao, khai thác triệt để độ rộng của các thanh ghi sáu mươi tư bit trên các bộ vi xử lý trung tâm hiện đại mà không bị [lãng phí](https://nhavan.vn/bai-viet/quy-tac-5-gio) không gian hay gây ra độ trễ tràn bộ nhớ.

Tương xứng với số nguyên tố trường, bậc của điểm cơ sở q cũng là một con số nguyên tố khổng lồ bắt đầu bằng hai lũy thừa bốn trăm bốn mươi sáu, đi kèm với một hệ số hiệu chỉnh c được tinh giảm xuống còn giá trị bằng bốn, và tham số Elligator n mang giá trị âm một. Không gian dữ liệu vật lý của hệ thống cũng được mở rộng tương ứng với độ dài p bằng bốn trăm bốn mươi tám, độ dài q bằng bốn trăm bốn mươi sáu, và độ dài lưu trữ khối byte b lên tới bốn trăm năm mươi sáu bit.

Trên nền tảng các thông số vĩ mô này, phương trình đường cong Edwards tương ứng của hệ thống Curve448 được biểu diễn dưới dạng đẳng thức _x² + y² = 1 + dx²y²,_ với hằng số d mang giá trị ba mươi chín nghìn không trăm tám mươi hai chia cho ba mươi chín nghìn không trăm tám mươi mốt theo mô – đun p. Bất kỳ một nhà nghiên cứu mật mã học tinh ý nào cũng sẽ ngay lập tức nhận ra một sự khác biệt vô cùng cơ bản trong phương trình này so với thế hệ đàn em: Trong khi Curve25519 sử dụng số hạng _ – x²_ để tạo ra một đường cong Edwards xoắn (twisted), thì Curve448 lại sử dụng số hạng _x²_ mang dấu dương, định hình nên một cấu trúc đường cong Edwards không xoắn (untwisted).

Sự thay đổi dấu này kéo theo việc hàm chuyển đổi song hữu tỷ _u_to_y_ cũng phải được tinh chỉnh lại theo công thức tính y bằng một cộng u nhân với nghịch đảo mô – đun của một trừ u. Sự khác biệt về mặt cấu trúc này thường gây ra không ít sự hoang mang trong quá trình đào tạo các kỹ sư bảo mật, nhưng thực chất nó chỉ phản ánh hai dạng chuẩn hóa (normalization forms) khác nhau của cùng một lớp phương trình Edwards trong hình học đại số.

Việc loại bỏ sự xoắn trong phương trình hoàn toàn không gây ra bất kỳ [tác động tiêu cực](https://nhavan.vn/bai-viet/tac-dong-tich-cuc) nào đến các thuộc tính an toàn cốt lõi hay làm suy yếu độ khó của bài toán logarit rời rạc, mà nó chỉ đơn thuần là một sự lựa chọn toán học nhằm tối ưu hóa sự tương thích với các thuật toán phân tích đường cong và đơn giản hóa các phép toán cộng điểm trong không gian bốn chiều mở rộng.

### Đánh giá so sánh năng lực bảo mật và hiệu suất với Curve25519

Khi đưa hai hệ thống đường cong lên bàn cân, mức chênh lệch bảo mật từ 128 bit của Curve25519 lên tới 224 bit của Curve448 mang một ý nghĩa sống còn khi [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) đang đứng trước ngưỡng cửa của kỷ nguyên điện toán lượng tử. Trong bối cảnh công nghệ hiện tại, thuật toán lượng tử Grover đã được chứng minh là có khả năng làm giảm một nửa không gian tìm kiếm an toàn của các bài toán khó về bình phương, một mối đe dọa trực tiếp giáng đòn chí mạng vào các hệ thống mã hóa đối xứng và có tác động mạnh mẽ đến các hàm băm.

Dưới sức ép của thuật toán Grover, hàng phòng thủ 128 bit bảo mật cổ điển của Curve25519 sẽ bị đánh sụt thê thảm xuống chỉ còn khoảng 64 bit bảo mật lượng tử – một ngưỡng an toàn quá mong manh và hoàn toàn có thể bị các siêu máy tính trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) gần xuyên thủng bằng sức mạnh tính toán thuần túy.

Ngược lại, với xuất phát điểm khổng lồ là 224 bit bảo mật cổ điển, hệ thống Curve448 ngay cả khi phải hứng chịu sức tàn phá của thuật toán lượng tử cũng vẫn vững vàng duy trì được một rào cản lên tới 112 bit lượng tử. Con số 112 bit này vẫn là một vực thẳm toán học không thể vượt qua đối với bất kỳ hệ thống máy tính lượng tử nào trong nhiều thập kỷ tới.

Đối với các cơ quan an ninh quốc gia, các tổ chức [tài chính](https://nhavan.vn/bai-viet/tien-bac-cua-cai) toàn cầu, hay các hệ thống cần bảo vệ các bí mật quốc gia có vòng đời lưu trữ lên tới hàng thế kỷ, việc lựa chọn Curve448 cung cấp một biên an toàn (safety margin) rộng lớn và vững chãi hơn đáng kể.

Tuy nhiên, định luật [bảo toàn năng lượng](https://nhavan.vn/bai-viet/nang-luong-lam-phat) của vũ trụ công nghệ không cho phép chúng ta đạt được sự an toàn tuyệt đối mà không phải trả giá; trong trường hợp này, cái giá phải trả chính là sự phình to về mặt kích thước dữ liệu và sự suy giảm hiệu năng xử lý. Cụ thể, một khối chữ ký điện tử được sinh ra bởi thuật toán XEd448 có kích thước vật lý lên tới 114 byte, gần gấp đôi so với dung lượng 64 byte khiêm tốn của XEd25519.

Tương tự, kích thước của khóa công khai trên đường cong Goldilocks cũng phình to lên mức 57 byte thay vì 32 byte.

Sự gia tăng về lượng byte truyền tải này, dù có vẻ nhỏ bé trên các đường truyền cáp quang băng thông rộng, nhưng lại trở thành một thảm họa tắc nghẽn mạng lưới khi phải vận hành trên các hệ thống viễn thông vệ tinh, các mạng lưới thiết bị kết nối vạn vật (IoT) băng thông hẹp, hoặc các môi trường vô tuyến có độ nhiễu cao.

Hơn thế nữa, độ phức tạp của các phép nhân điểm trên khối số nguyên tố khổng lồ 448 bit khiến cho tốc độ khởi tạo chữ ký và thời gian xác minh toán học trên các phần mềm ứng dụng thông thường bị chậm đi khoảng bốn đến năm lần so với hệ thống Curve25519.

Dựa trên những phân tích đánh đổi này, giới chuyên gia bảo mật đưa ra một khuyến nghị chiến lược rõ ràng: Đối với hầu hết các nền tảng ứng dụng nhắn tin bảo mật thời gian thực phục vụ hàng tỷ người dùng toàn cầu, mức độ bảo mật kết hợp với tốc độ xử lý xé gió của Curve25519 vẫn là một sự lựa chọn hoàn hảo và vượt trội trong tương lai gần; trong khi đó, Curve448 sẽ là thứ [vũ khí](https://nhavan.vn/bai-viet/tuyen-truyen-vu-khi) chiến lược được cất giữ cẩn thận và chỉ được triển khai cho các hạ tầng trọng yếu, các kho lưu trữ dữ liệu chính phủ, hoặc các hệ thống mạng quân sự đặc biệt lo ngại về kịch bản thu thập dữ liệu giải mã lượng tử trong tương lai xa.

### Điểm khác biệt trong thiết kế so với các đề xuất EdDSA khác

Trong bối cảnh có rất nhiều nhóm nghiên cứu học thuật và các tổ chức tiêu chuẩn hóa khác nhau cùng thi nhau đưa ra các phương án thiết kế để triển khai thuật toán EdDSA trên nền tảng đường cong Curve448, bản đặc tả kỹ thuật của hệ thống XEd448 đã thể hiện một bản lĩnh thiết kế độc lập và khác biệt hoàn toàn ở hai khía cạnh mang tính chất quyết định.

Điểm khác biệt thứ nhất và cũng là nguyên nhân gây ra nhiều [cuộc tranh luận](https://nhavan.vn/bai-viet/van-de-tranh-cai) nảy lửa nhất liên quan đến quyết định lựa chọn hàm băm mật mã học.

Trong khi một số đề xuất kỹ thuật cực đoan khác khuyến nghị việc tích hợp các hàm băm khổng lồ có độ dài đầu ra lên tới 912 bit (tương đương hai lần b) như chuẩn SHAKE256 hoặc các biến thể của hàm Keccak nhằm mục đích tạo ra một tỷ lệ tương xứng giả tạo với kích thước của đường cong, thì các kiến trúc sư của XEd448 lại kiên định giữ lại hàm băm SHA512 truyền thống.

Căn cứ học thuật đằng sau quyết định bị cho là bảo thủ này thực chất lại vô cùng sâu sắc: Các chuyên gia toán học đã chứng minh rằng nếu một hàm băm thực sự đạt được độ an toàn lý tưởng theo thiết kế, thì việc cố tình kéo giãn độ dài đầu ra của nó vượt quá mốc 512 bit cũng hoàn toàn không thể bồi đắp thêm bất kỳ một phần trăm sức mạnh bảo mật nào cho thuật toán chữ ký Curve448.

Nguyên nhân cốt lõi là do ngưỡng chịu đựng bảo mật của toàn bộ thuật toán chữ ký số luôn luôn bị giới hạn và đóng trần bởi độ khó của bài toán logarit rời rạc (ECDLP) trên đường cong đó, chứ không bao giờ bị giới hạn bởi không gian đầu ra khổng lồ của hàm băm.

Bằng cách chọn SHA512, hệ thống XEd448 đã khéo léo giữ lại một kiến trúc phần mềm đơn giản, tận dụng tối đa các thư viện băm đã được tối ưu hóa sẵn trên mọi nền tảng phần cứng, mà không hề phải hy sinh dù chỉ một chút năng lực phòng thủ thực tế.

image: https://nhavan.org/anh/van/mat-ma-hoc-25.jpg

Sự khác biệt chiến lược thứ hai nằm ở quyết định lựa chọn con đường ánh xạ không gian giữa các định dạng đường cong. Một số đề xuất xây dựng EdDSA trên Curve448 của các nhóm học giả khác đã cố gắng phô diễn kỹ năng toán học bằng cách sử dụng các đường cong đẳng chuẩn bậc bốn (4 – isogenous curve) được suy luận từ cấu trúc gốc của hệ thống Goldilocks, thay vì tiếp tục sử dụng phương pháp đường cong tương đương song hữu tỷ (birationally equivalent) truyền thống mà kiến trúc XEdDSA đang áp dụng.

Mặc dù về mặt lý thuyết trừu tượng, cả hai con đường tiếp cận này đều dẫn đến một đích đến tương đương nhau về độ vững chắc bảo mật, nhưng việc thiết lập và giải quyết các phương trình ánh xạ từ định dạng Montgomery của Curve448 sang một hệ không gian đẳng chuẩn bậc bốn lại sở hữu một mức độ phức tạp đại số cao hơn gấp nhiều lần.

Sự phức tạp dư thừa này đòi hỏi các kỹ sư lập trình phải triển khai các đoạn mã nguồn cực kỳ cẩn trọng, thực hiện hàng loạt các vòng kiểm tra bù trừ sai số, và làm tăng nguy cơ xuất hiện các lỗ hổng tràn bộ nhớ không thể lường trước trong quá trình biên dịch phần mềm.

Bằng cách kiên quyết lựa chọn con đường biến đổi song hữu tỷ, các nhà thiết kế XEd448 đã ưu tiên tuyệt đối cho triết lý thiết kế tối giản (simplicity), giúp các đoạn mã nguồn trở nên thanh thoát, dễ đọc, dễ kiểm chứng (audit) và giảm thiểu tối đa rủi ro phát sinh các lỗi triển khai chết người trong môi trường công nghiệp thực tế.

## Các yếu tố tác động đến hiệu suất thực thi của hệ thống thuật toán

Sự thành bại của một giao thức mật mã học trong thế giới công nghệ thực tiễn hiếm khi được quyết định duy nhất bởi vẻ đẹp hoàn mỹ của các phương trình toán học hay mức độ vững chắc của các bằng chứng bảo mật lý thuyết; thay vào đó, khả năng sống sót của nó phụ thuộc tuyệt đối vào hiệu suất thực thi và khả năng tối ưu hóa tài nguyên phần cứng.

Một thuật toán dù có khả năng kháng lại mọi hệ thống máy tính lượng tử nhưng lại mất đến vài giây đồng hồ để xử lý một tin nhắn văn bản ngắn cũng sẽ ngay lập tức bị các nhà phát triển ứng dụng và người dùng cuối đào thải không thương tiếc.

Trong hệ sinh thái của các thuật toán XEdDSA và VXEdDSA, hiệu suất tính toán là một hàm số phức tạp chịu sự tác động đan xen của nhiều biến số kỹ thuật, từ số lượng các phép nhân vô hướng phải thực hiện, chiến lược quản trị vùng nhớ của hệ điều hành, cho đến cấu trúc tập lệnh của các thư viện mã nguồn mở cấp thấp.

Phần trình bày sau đây sẽ không đóng vai trò như một danh sách liệt kê khô khan mọi thủ thuật lập trình, mà nó là một bảng phân tích chuyên sâu nhắm thẳng vào các điểm nghẽn cổ chai (bottlenecks) mang tính chất sống còn nhất mà các kiến trúc sư hệ thống phải đối mặt.

Chúng ta sẽ lần lượt giải phẫu gánh nặng chi phí tính toán khi hệ thống khởi tạo chữ ký, mổ xẻ bài toán hóc búa liên quan đến kỹ thuật tiền băm dữ liệu đối với các tập tin đa phương tiện dung lượng lớn, và cuối cùng là vạch ra các chiến lược tối ưu hóa kiến trúc triển khai ở các tầng thấp nhất của phần cứng nhằm vắt kiệt từng giọt hiệu năng của hệ thống.

### Chi phí tính toán và gánh nặng xử lý khi khởi tạo chữ ký

Như một quy luật đánh đổi không thể tránh khỏi của việc hỗ trợ tính năng dùng chung một bộ khóa, chi phí tính toán tài nguyên khi hệ thống thực thi thuật toán ký số XEdDSA luôn luôn cao hơn một cách đáng kể so với thuật toán EdDSA nguyên bản, và nguyên nhân gốc rễ của sự cồng kềnh này nằm trọn vẹn ở bước gọi hàm _calculate_key_pair._ Hàm chức năng phụ trợ này đã buộc thiết bị vi xử lý phải gánh vác thêm một nhiệm vụ vô cùng nặng nề: Thực thi thêm một phép tính nhân vô hướng toàn phần _E = kB._ Trong toàn bộ vũ trụ của ngành mật mã [học đường](https://nhavan.vn/bai-viet/an-vat-hoc-duong) cong elliptic, phép nhân vô hướng một số nguyên với một điểm cơ sở được công nhận rộng rãi là một trong những khối thao tác ngốn nhiều thời gian và năng lượng điện nhất.

Theo các số liệu đo đạc thực tế trên các dòng chip xử lý phần mềm hiện đại phổ thông, một vòng lặp nhân điểm X25519 sẽ thiêu rụi khoảng từ 100 đến 200 microsecond của hệ thống, và con số này sẽ còn phình to ra gấp hàng chục lần khi thuật toán phải chật vật vận hành trên các nền tảng vi điều khiển cấp thấp hoặc các hệ thống điện thoại thông minh thế hệ cũ bị hạn chế nghiêm trọng về dung lượng bộ nhớ đệm.

Việc đính kèm thêm một khối phép nhân khổng lồ này vào bên trong hàm _calculate_key_pair_ đã trực tiếp kéo lùi hiệu suất, làm gia tăng tổng thời gian cần thiết để xuất bản một chữ ký lên khoảng từ 40% đến 60% so với tốc độ xử lý chớp nhoáng của chuẩn Ed25519.

Để giải cứu các thiết bị di động khỏi sự quá tải do chu kỳ tính toán dư thừa này gây ra, các kỹ sư phần mềm đã phát triển một chiến lược giảm thiểu rủi ro cực kỳ thông minh và đơn giản: Sử dụng kỹ thuật lưu trữ vào bộ nhớ đệm (caching) đối với điểm tọa độ E ngay sau khi nó được sinh ra lần đầu tiên.

Cơ sở toán học cho chiến lược này xuất phát từ một thực tế vô cùng hiển nhiên: Giá trị của phương trình _E = kB_ hoàn toàn chỉ phụ thuộc duy nhất vào biến số của khóa tư nhân k, mà không hề bị thay đổi hay chịu ảnh hưởng bởi nội dung của thông điệp văn bản hay bất kỳ dữ liệu ngẫu nhiên nào khác trong các lần ký tiếp theo.

Nhờ tính chất hằng số tương đối này, giá trị của điểm E có thể được hệ thống tính toán một lần duy nhất tại thời điểm người dùng nhập mật khẩu nạp khóa tư nhân vào trong bộ nhớ bảo mật, và sau đó tái sử dụng lại nó cho hàng nghìn, hàng triệu các phiên ký số kế tiếp. Về khía cạnh an toàn thông tin, việc lưu trữ vĩnh viễn điểm E trong các phân vùng bộ nhớ thông thường của hệ điều hành là một hành vi hoàn toàn an toàn và không vi phạm bất kỳ nguyên tắc bảo mật nào, bởi vì bản thân điểm E hoàn toàn không mang chứa bí mật mà nó chỉ đơn thuần là một hiện thân toán học của khóa công khai, có thể phơi bày cho mọi tiến trình hệ thống đọc được.

Việc triển khai thành công bản vá tối ưu hóa bộ nhớ này sẽ dùng một nhát kiếm cắt đứt hoàn toàn sự chậm trễ (overhead) của hàm chuyển đổi khóa, khôi phục lại tốc độ xé gió của hệ thống và đưa hiệu suất của XEdDSA về trạng thái cân bằng tuyệt đối với các tiêu chuẩn chữ ký điện tử nhanh nhất thế giới.

Thế nhưng, khi ứng dụng bước sang không gian xử lý của hệ thống mở rộng VXEdDSA, bức tranh về hiệu suất lại trở nên vô cùng tăm tối và khắc nghiệt hơn rất nhiều, bởi vì thuật toán này yêu cầu hệ thống phải tính toán bổ sung hai phương trình khổng lồ là điểm bệ phóng _Bv = hash_to_point(A || M)_ và điểm dấu vân tay _V = aBv._ Khác với điểm E có tính chất tĩnh, cả hai điểm tọa độ Bv và V đều bị ràng buộc chặt chẽ và thay đổi liên tục theo từng nội dung thông điệp cụ thể, khiến cho mọi nỗ lực lưu trữ bộ nhớ đệm của các hệ điều hành đều trở nên vô hiệu và vô nghĩa.

Việc thực thi hàm băm thành điểm đòi hỏi bộ vi xử lý phải khởi chạy một thuật toán băm mật mã học nặng nề, kèm theo đó là hàng loạt các phép toán đắt đỏ của thuật toán Elligator hai bao gồm cả việc tính lũy thừa mô – đun để dò tìm căn bậc hai hợp lệ. Tồi tệ hơn nữa, phép tính _V = aBv_ yêu cầu hệ thống phải thực hiện một phép nhân vô hướng toàn phần lên một điểm hình học hoàn toàn không cố định (một điểm không phải là điểm cơ sở tiêu chuẩn), một thao tác toán học nổi tiếng là cực kỳ chậm chạp và tốn kém tài nguyên bởi vì các trình biên dịch không thể nào sử dụng các bảng tra cứu tĩnh đã được tính toán sẵn từ trước trong nhân hệ điều hành để tăng tốc.

Sự dồn nén của các khối tính toán khổng lồ này khiến cho quá trình ký của VXEdDSA trở thành một bài toán thử thách cực đại đối với phần cứng, đòi hỏi các kiến trúc sư ứng dụng phải có những tính toán cân đối cẩn trọng khi quyết định tích hợp tính năng này vào các luồng thông điệp thời gian thực có tần suất cao.

### Bài toán tiền băm dữ liệu đối với các thông điệp dung lượng lớn

Bên cạnh những điểm nghẽn về tốc độ xung nhịp, các hàm chức năng như thuật toán ký và quy trình xác minh của phần mở rộng VXEdDSA – ngoại trừ một ngoại lệ duy nhất là quy trình xác minh của nhánh XEdDSA gốc – đều được lập trình để bắt buộc phải băm toàn bộ nội dung thông điệp đầu vào lên tới hai lần riêng biệt trong các ngữ cảnh toán học hoàn toàn khác nhau.

Yêu cầu thiết kế cứng nhắc này ngay lập tức tạo ra một thảm họa về mặt quản trị tài nguyên đối với các hệ thống phải truyền tải các khối thông điệp có kích thước khổng lồ như tập tin video độ phân giải cao, các kho cơ sở dữ liệu hàng gigabyte, hoặc các gói cập nhật phần mềm mã nguồn đóng.

Nếu như kích thước của một thông điệp vượt quá sức chứa tối đa của bộ nhớ truy cập ngẫu nhiên trên thiết bị người dùng, hệ điều hành sẽ không thể nào nạp toàn bộ nội dung của tập tin đó vào trong một lần đọc duy nhất. Tình huống trớ trêu này buộc các nhà phát triển phần mềm phải đau đầu xây dựng các cơ chế xử lý luồng dữ liệu (streaming) phức tạp hoặc phân mảnh chia nhỏ tập tin thành hàng nghìn khối dữ liệu bé li ti, một việc làm không chỉ gây tổn hao năng lượng hệ thống mà còn làm cho các giao diện lập trình ứng dụng tương tác của hàm ký số trở nên cồng kềnh, khó kiểm soát và dễ phát sinh các lỗi tràn vùng nhớ đệm vô cùng nguy hiểm.

Để thoát khỏi cái bẫy dung lượng này, các kỹ sư thiết kế giao thức mạng thường đi đến một thỏa thuận kỹ thuật mang tên chiến lược tiền băm (prehashing) dành riêng cho các trường dữ liệu mang kích thước lớn. Thay vì bắt buộc bộ máy mật mã phải nhai và nuốt trọn vẹn toàn bộ nội dung của một thư điện tử dài hàng chục megabyte, ứng dụng bảo mật sẽ thực hiện một bước đi khôn ngoan hơn: Nó sử dụng các hàm băm tốc độ cao độc lập để tiền băm nội dung của các tập tin đính kèm nặng nề, và sau đó chỉ cung cấp cho hệ thống chữ ký XEdDSA một cấu trúc siêu dữ liệu nhỏ gọn bao gồm tiêu đề thư, các tham số định tuyến, và chuỗi mã băm đại diện của các tập tin đó.

Chiến lược tiền băm có chọn lọc này đóng vai trò như một van xả áp suất, giúp giải phóng hoàn toàn gánh nặng bộ nhớ cho lõi mật mã, đồng thời xây dựng một lớp hàng rào phòng thủ vững chắc nhằm hạn chế tối đa các tác động tàn phá tiềm tàng từ các chiến dịch tấn công va chạm hàm băm (hash collision attacks).

Cơ chế phòng thủ này hoạt động dựa trên nguyên lý bao bọc kép: Nếu như phần tập tin đính kèm đã được tiền băm có vô tình bị kẻ tấn công tìm ra một tập tin giả mạo có cùng mã băm, chúng vẫn hoàn toàn bất lực trong việc thay đổi hoặc làm giả mạo nội dung của toàn bộ cấu trúc thông điệp bao quát; bởi vì các thành phần cốt lõi như văn bản chính yếu và siêu dữ liệu tiêu đề không hề tham gia vào quá trình tiền băm mà được thuật toán ký bảo vệ trực tiếp bằng khóa tư nhân.

Tuy nhiên, để chiến lược này có thể hoạt động trơn tru trong thực tế, mọi quy ước về việc trường dữ liệu nào được quyền tiền băm và sử dụng thuật toán băm phụ trợ nào đều phải được định nghĩa và thống nhất một cách tuyệt đối minh bạch tại cấp độ kiến trúc giao thức, nhằm tránh một cách triệt để tình trạng bất đồng bộ tai hại dẫn đến việc thiết bị nhận từ chối giải mã gói tin do diễn giải sai cấu trúc dữ liệu.

### Chiến lược tối ưu hóa triển khai phần mềm và phần cứng

Dù kiến trúc toán học có hoàn hảo đến đâu, hiệu năng thực tế của các hệ thống chữ ký XEdDSA và VXEdDSA luôn luôn bị đóng đinh và phụ thuộc một cách mạnh mẽ vào chất lượng lập trình của các thư viện mật mã học đường cong elliptic nằm ở tầng phần mềm nền tảng. Trong thế giới của mã nguồn mở, không phải mọi dòng mã đều được sinh ra bình đẳng.

Các thư viện mật mã học được giới chuyên gia đầu tư nghiên cứu và tối ưu hóa đến mức cực đoan như thư viện libsodium – vốn nổi tiếng với việc sử dụng ngôn ngữ hợp ngữ cấp thấp trên kiến trúc vi xử lý 64 bit kết hợp chặt chẽ với các tập lệnh xử lý đa dữ liệu tiên tiến – hay hệ thống HACL_ – một dự án được kiểm chứng hình thức bằng toán học nghiêm ngặt và sở hữu các bản biên dịch được tinh chỉnh riêng biệt cho từng vi kiến trúc phần cứng – luôn luôn chứng minh được sức mạnh hủy diệt khi cung cấp tốc độ xử lý nhanh hơn gấp nhiều lần so với các bản triển khai viết bằng các ngôn ngữ bậc cao như C thuần túy hay Python._

Thậm chí đối với các nền tảng thiết bị nhúng hạn hẹp tài nguyên sử dụng dòng chip vi điều khiển ARM Cortex – M, việc lựa chọn các thư viện được tinh chỉnh riêng cho vi kiến trúc này cũng mang lại hiệu quả vượt trội. Trong quy trình thiết kế và sản xuất các ứng dụng phần mềm bảo mật, quyết định lựa chọn sử dụng thư viện nền tảng nào được xem là quyết định mang tính chiến lược và có tác động sâu rộng nhất đến trải nghiệm hiệu suất tổng thể của người dùng cuối, hoàn toàn lấn át và vượt trội so với hầu hết các nỗ lực tối ưu hóa thuật toán tủn mủn ở tầng giao thức viễn thông.

Song song với việc khai thác sức mạnh phần cứng, các nhà phát triển hệ thống còn có thể nâng cấp năng lực xử lý ở khía cạnh thiết bị nhận thông qua một kỹ thuật toán học siêu việt mang tên xác minh đồng thời (batch verification). Thay vì bắt buộc bộ vi xử lý phải khởi chạy một vòng lặp kiểm tra tuần tự chậm chạp cho từng khối chữ ký điện tử riêng biệt, hệ thống phần mềm có thể gom nhóm và kiểm tra tính hợp lệ của hàng trăm chữ ký cùng một lúc thông qua một phương trình tuyến tính hóa ngẫu nhiên khổng lồ, qua đó cắt giảm một cách tàn nhẫn số lượng các phép nhân vô hướng đắt đỏ cần thiết phải thi hành.

Dưới góc nhìn của toán học phân tích, để xác minh một tập hợp gồm n chữ ký độc lập, một thuật toán xác minh đồng thời chỉ yêu cầu hệ thống thực thi khoảng chừng n cộng một phép nhân vô hướng, một con số thể hiện sự tiết kiệm tài nguyên kinh ngạc so với mức 2n phép nhân khổng lồ của quy trình xác minh tuần tự truyền thống; kết quả là kỹ thuật này cho phép tăng tốc độ xử lý toàn hệ thống lên tới xấp xỉ hai lần khi giá trị của n đủ lớn.

Tuy nhiên, các kiến trúc sư hệ thống cũng cần phải nhận thức rõ ràng một giới hạn bản chất: Kỹ thuật tối ưu hóa phi thường này chỉ có thể phát huy tác dụng tại các hệ thống máy chủ trung tâm hoặc các thiết bị của người nhận đang bị quá tải bởi việc phải tiếp nhận hàng loạt thông điệp cần xác minh cùng một lúc – nó hoàn toàn vô dụng và không mang lại bất kỳ một đóng góp cải thiện hiệu năng nào cho thiết bị của người gửi, bởi vì bên ký thường chỉ thực hiện thao tác ký một thông điệp riêng lẻ trong một phiên làm việc duy nhất.

## Các yếu tố cốt lõi ảnh hưởng đến tính bảo mật của hệ thống thực tế

Sự kiên cố của một hệ thống mật mã học không chỉ được đo lường bằng các chứng minh toán học trừu tượng trên giấy, mà nó còn được thử lửa qua những cạm bẫy thực tiễn trong quá trình mã hóa phần mềm, nơi mà một sai sót nhỏ bé của lập trình viên có thể làm sụp đổ toàn bộ pháo đài bảo mật trị giá hàng triệu đô la.

Phần trình bày sau đây sẽ đi sâu vào việc giải phẫu các [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) bảo mật vô cùng tinh tế và nhạy cảm nhưng lại đóng vai trò tối quan trọng, đòi hỏi các kỹ sư hệ thống phải xem xét và tuân thủ một cách nghiêm ngặt khi tiến hành tích hợp thuật toán XEdDSA và mở rộng VXEdDSA vào trong các môi trường công nghiệp thực tế.

Các yếu tố được phân tích dưới đây hoàn toàn không phải là những điểm yếu hay lỗ hổng lý thuyết của bản thân cấu trúc thuật toán, mà chúng là những lưu ý mang tính chất sinh tử trong khâu triển khai mã nguồn; nếu các đội ngũ lập trình khinh suất lờ đi những cảnh báo này, họ đang tự tay đào một mồ chôn cho tính bảo mật của toàn bộ hệ thống [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong).

Chúng ta sẽ lần lượt đánh giá mối đe dọa từ các nguồn cấp dữ liệu ngẫu nhiên kém chất lượng đối với cơ chế chữ ký xác định, mổ xẻ tầm quan trọng của việc bắt buộc hệ thống phải thực thi mọi lệnh tính toán theo một thời gian cố định tuyệt đối, và cuối cùng là giải quyết những rủi ro học thuật liên quan đến hành vi tái sử dụng một cặp khóa cho nhiều giao thức truyền thông khác biệt.

Việc thấu hiểu và làm chủ các yếu tố này là điều kiện tiên quyết để biến những phương trình đại số khô khan thành một tấm khiên bảo vệ thực thụ bảo vệ [sinh mạng](https://nhavan.vn/bai-viet/coi-trong-sinh-mang) số của hàng tỷ người dùng.

### Sự phụ thuộc vào đầu vào ngẫu nhiên và rủi ro của chữ ký xác định

Kiến trúc của các chữ ký số XEdDSA và biến thể VXEdDSA thuộc về một trường phái thiết kế đặc biệt mang tên chữ ký ngẫu nhiên, một định dạng yêu cầu các nhà lập trình phần mềm bắt buộc phải cung cấp một khối giá trị bí mật hoàn toàn mới, mang tính hỗn loạn tuyệt đối có dung lượng 64 byte (ký hiệu là Z) cho hệ thống mỗi khi gọi thực thi hàm tính toán chữ ký.

Yêu cầu cung cấp chuỗi Z này không phải là một tham số tùy chọn có thể bỏ qua để tiết kiệm bộ nhớ, mà nó là một điều kiện mang tính chất sinh tử định đoạt sự tồn vong của toàn hệ thống bảo mật.

Lý do sâu xa của sự ép buộc này bắt nguồn trực tiếp từ cấu trúc cốt lõi của thuật toán: Tham số sống còn r được hệ thống nhào nặn và tính toán bằng sự kết hợp của khóa tư nhân a, thông điệp M, và khối entropy Z. Nếu một hệ thống vi xử lý vì lỗi phần cứng hoặc do sự khinh suất của lập trình viên mà vô tình tái sử dụng lại cùng một giá trị r để thực hiện ký số cho hai thông điệp văn bản M1 và M2 hoàn toàn khác biệt nhau, một thảm họa bảo mật mang tính hủy diệt sẽ lập tức xảy ra: Một kẻ tấn công bình thường trên mạng chỉ cần thu thập được hai khối chữ ký này có thể dễ dàng thiết lập hệ phương trình đại số _s1 – s2 = (r + h1_a) – (r + h2_a),_ sau đó đơn giản hóa thành _(h1 – h2)a,_ và cuối cùng dễ dàng nội suy ngược ra toàn bộ khóa tư nhân tối mật a thông qua công thức _a = (s1 – s2) / (h1 – h2)_ theo giới hạn mô – đun q. Chỉ với một sai lầm nhỏ trong việc tái sinh số ngẫu nhiên, bí mật lớn nhất của người dùng đã bị lột trần hoàn toàn trước các kỹ thuật toán học cơ bản cấp ba.

image: https://nhavan.org/anh/van/mat-ma-hoc-26.jpg

Để đối phó với thảm kịch rò rỉ khóa này, thuật toán XEdDSA và người anh em VXEdDSA đã kiên định duy trì ý tưởng thiết kế cốt lõi là tính toán ra giá trị r bằng cách băm trộn lẫn một bí mật tồn tại dài hạn (tức là khóa tư nhân a) với chính nội dung của thông điệp M, nhưng đồng thời lại khôn ngoan bổ sung thêm một khối giá trị ngẫu nhiên Z độc lập vào phương trình để tăng cường mức độ bền vững và khả năng chống chịu của hệ thống.

Phương pháp tiếp cận đa tầng này đã tạo ra một sự kết hợp hoàn mỹ, hội tụ toàn bộ những ưu điểm vượt trội của cả hai trường phái: Nó kế thừa đặc tính chống lỗi của hệ chữ ký xác định (bảo đảm hệ thống không bao giờ tự ý tái sử dụng lại giá trị r đối với cùng một nội dung thông điệp ngay cả trong tình huống cực đoan khi khối entropy Z bị kẻ địch dùng thuật toán học máy đoán trúng được một phần), đồng thời sở hữu sức mạnh ngụy trang của hệ chữ ký ngẫu nhiên (dựng lên một bức tường lửa thép chống lại các chiến dịch tấn công ép buộc nạn nhân phải ký lặp đi lặp lại một tài liệu nhằm mục đích thống kê các biểu hiện vật lý để khai thác thông tin về tham số r).

Mặc dù có được thiết kế hoàn hảo, nhưng toàn bộ cơ chế bảo vệ kép này sẽ trở nên hoàn toàn vô dụng nếu như phần mềm ứng dụng không sử dụng một nguồn cung cấp dữ liệu ngẫu nhiên mật mã học đủ mạnh để kiến tạo ra khối Z. Trong môi trường hoạt động của phần lớn các hệ điều hành máy tính và thiết bị di động hiện đại ngày nay, điều kiện khắt khe này đồng nghĩa với việc các lập trình viên bắt buộc phải truy xuất dữ liệu hỗn loạn từ các giao diện cấp thấp của nhân hệ điều hành như _/dev/urandom_ trên các nền tảng kiến trúc Unix, hoặc gọi hàm _CryptGenRandom_ trên hệ sinh thái Windows.

Các nhà phát triển hệ thống tuyệt đối bị cấm sử dụng các hàm sinh số ngẫu nhiên nội tại thông thường đi kèm với các ngôn ngữ lập trình (như hàm random cơ bản trong C hay Python), bởi vì cấu trúc toán học của chúng mang tính tuần hoàn có thể dự đoán trước và hoàn toàn không đạt đủ chất lượng và tiêu chuẩn hỗn loạn để phục vụ cho các mục đích bảo mật mật mã học quân sự.

### Yêu cầu bắt buộc về thời gian thực thi cố định

Bên cạnh những lỗ hổng về độ ngẫu nhiên, một mối đe dọa vô hình nhưng mang sức tàn phá khủng khiếp không kém luôn rình rập các hệ thống mã hóa chính là các cuộc tấn công qua kênh thời gian (timing side – channel attack). Trong mô hình tấn công cực kỳ tinh vi này, một kẻ thù không cần phải bẻ khóa thuật toán hay đánh cắp dữ liệu trên mạng; chúng chỉ đơn giản là lặng lẽ đứng ngoài và sử dụng các thiết bị đo lường siêu nhạy để đo đạc chính xác thời gian thực thi của bộ vi xử lý sau hàng nghìn lần ký số, từ đó áp dụng các thuật toán thống kê để suy ngược ra từng bit thông tin của khóa tư nhân ẩn giấu bên trong dựa trên những biến động thời gian siêu nhỏ đó.

Để triệt tiêu hoàn toàn khả năng nhận diện mẫu này, mọi thuật toán ký số đều phải tuân thủ nghiêm ngặt một nguyên tắc vàng: Các thao tác tính toán nội bộ tuyệt đối không được phép thực hiện các lệnh truy xuất bộ nhớ khác nhau hoặc tiêu tốn một khoảng thời gian khác nhau tùy thuộc vào nội dung của các thông tin bí mật đang được xử lý.

Yêu cầu khắc nghiệt này được giới học thuật định danh là kỹ thuật triển khai thời gian cố định (constant – time implementation), và nó được xem là điều kiện thiết yếu, là lá chắn vật lý cuối cùng chống lại mọi hình thức dò rỉ dữ liệu qua các biểu hiện điện từ và thời gian của chip xử lý.

Khi áp dụng tiêu chuẩn này vào kiến trúc của thuật toán XEdDSA, các nhà phát triển mã nguồn phải đặc biệt chú ý và soi xét kỹ lưỡng từng dòng lệnh bên trong hàm chức năng _calculate_key_pair,_ nơi tồn tại một rủi ro chí mạng xuất phát từ việc sử dụng các câu lệnh rẽ nhánh có điều kiện (ví dụ như lệnh _if E. s == 1: A = – k_).

Câu lệnh logic tưởng chừng như vô hại này lại vô tình tạo ra một điểm phân kỳ nguy hiểm trong luồng thực thi của bộ vi xử lý, và điểm phân kỳ này lại phụ thuộc trực tiếp vào giá trị của tham số bit dấu _E. s_ – một giá trị vốn được dẫn xuất và chứa đựng mối liên hệ mật thiết với khóa tư nhân k. Nếu như hai nhánh thực thi của câu lệnh điều kiện này tiêu thụ một lượng chu kỳ máy hay khoảng thời gian xử lý lệch nhau dù chỉ một phần nghìn giây, kẻ tấn công tinh xảo hoàn toàn có khả năng sử dụng các mô hình học thống kê để suy luận ra bit dấu của điểm E, và từ vết nứt nhỏ bé đó, chúng sẽ tiến hành thu thập toàn bộ các bit thông tin còn lại về khóa tư nhân k sau nhiều lần đo đạc liên tiếp.

Để vá lỗ hổng rẽ nhánh này, các thực tiễn lập trình an toàn hiện đại bắt buộc các kỹ sư phải loại bỏ hoàn toàn các câu lệnh if thông thường và thay thế chúng bằng phép chọn thời gian cố định (constant – time select, hay còn được biết đến với lệnh hợp ngữ cmov – conditional move) ở tầng vi xử lý nhằm đảm bảo đường ống dữ liệu (pipeline) luôn duy trì một nhịp điệu đồng nhất.

Đáng chú ý hơn nữa, sự nghiêm ngặt trong việc kiểm soát thời gian thực thi không chỉ bị giới hạn ở các khu vực xử lý khóa bí mật, mà nó còn được mở rộng áp dụng cho cả hàm ánh xạ _hash_to_point_ trong phần mở rộng VXEdDSA. Hàm chức năng này sử dụng một chuỗi rẽ nhánh có điều kiện bên trong thuật toán _elligator2_ để thực hiện việc kiểm tra căn bậc hai, và theo khuyến cáo của tổ chức thiết kế, nó vẫn phải được ép buộc thực hiện theo một khoảng thời gian thực thi cố định, bất chấp một thực tế rằng hàm này chỉ đóng vai trò xử lý văn bản thông điệp gốc mà hoàn toàn không hề chạm đến hay liên quan gì đến khóa bí mật.

Lý do sâu xa dẫn đến quyết định thiết kế cẩn trọng thái quá này là bởi vì: Nếu một kẻ tấn công có thể quan sát được sự chênh lệch về thời gian thực thi của hàm băm thành điểm này, chúng hoàn toàn có thể sử dụng dữ liệu đó để suy ra những thông tin quan trọng về cấu trúc hay nội dung của thông điệp đang được ký.

Mặc dù những thông tin về văn bản này có thể không trực tiếp giúp kẻ thù khôi phục lại được khóa tư nhân, nhưng trong những bối cảnh bảo mật nhạy cảm, việc để lọt bất kỳ một siêu dữ liệu (metadata) nào ra bên ngoài cũng có thể dẫn đến việc phá vỡ vỏ bọc ẩn danh của người dùng và tạo ra những lỗ hổng bảo mật thứ cấp không thể lường trước.

### Rủi ro từ việc tái sử dụng khóa và các lưu ý trong triển khai

Một trong những vấn đề gây bối rối nhất đối với các kỹ sư quản trị hệ thống là việc đánh giá mức độ an toàn của hành vi tái sử dụng một cặp khóa duy nhất cho nhiều chức năng bảo mật khác nhau. Trong khuôn khổ của hệ thống XEdDSA, các chuyên gia khẳng định rằng việc sử dụng chung một cặp khóa duy nhất để kiến tạo các khối chữ ký XEdDSA và các chứng minh VXEdDSA trên cùng một thiết bị là một hoạt động hoàn toàn an toàn về mặt mật mã học – tính đến thời điểm hiện tại, cộng đồng khoa học toàn cầu vẫn chưa phát hiện ra bất kỳ một mô hình tấn công lý thuyết hay thực tiễn nào có khả năng khai thác sự kết hợp nội bộ này để khôi phục lại khóa tư nhân gốc hay tự ý giả mạo chữ ký.

Tính bền vững và an toàn của sự kết hợp này xuất phát từ một nền tảng toán học vững chắc: Cả hai sơ đồ thuật toán này đều [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) chung một giả định nền tảng về độ khó của bài toán ECDLP, và quan trọng hơn hết, chúng được thiết kế để sử dụng hệ thống hàm băm nhằm tạo ra một sự phân tách miền dữ liệu đủ mạnh, triệt tiêu mọi khả năng xảy ra các tương tác đại số không mong muốn giữa các luồng xử lý.

Tuy nhiên, khi đẩy ranh giới của việc tái sử dụng khóa đi xa hơn, về mặt lý thuyết thuần túy, trong một số hoàn cảnh mạng lưới được kiểm soát nhất định, các kỹ sư hoàn toàn có thể sử dụng chung một cặp khóa để vừa tạo ra các chữ ký điện tử XEdDSA, vừa đóng vai trò làm tài sản tham gia vào các giao thức thỏa thuận bí mật dựa trên cấu trúc Diffie – Hellman (đây thực chất cũng chính là khát vọng và mục đích thiết kế [nguyên thủy](https://nhavan.vn/bai-viet/tien-hoa-don-bao) dẫn đến sự ra đời của XEdDSA).

Thế nhưng, khi bước ra chiến trường thực tế, việc tùy tiện tái sử dụng khóa chéo giữa các giao thức truyền thông khác biệt luôn luôn là một chủ đề học thuật vô cùng phức tạp và tiềm ẩn vô số bãi mìn, đòi hỏi các nhóm nghiên cứu phải tiến hành những cuộc phân tích chứng minh toán học cực kỳ cẩn trọng cho từng trường hợp áp dụng cụ thể.

Nguyên tắc an toàn tối thượng và mang tính chất chung nhất của ngành mật mã học là: Các hệ thống chỉ được phép tái sử dụng khóa khi và chỉ khi có sẵn một bằng chứng toán học rõ ràng và minh bạch được trích xuất từ các công cụ phân tích hình thức, khẳng định rằng sự kết hợp chéo cụ thể đó không tạo ra bất kỳ một phản ứng phụ hay lỗ hổng nào.

Và tổ chức Signal Protocol đã phải tiêu tốn rất nhiều tài nguyên để hoàn thành việc phân tích hình thức này cho một trường hợp kết hợp duy nhất mang tính sống còn của họ: Sự kết hợp giữa giao thức X3DH (nơi cặp khóa được sử dụng để tiến hành trao đổi Diffie – Hellman) và hệ thống XEdDSA (nơi cùng cặp khóa đó được sử dụng để tiến hành ký xác thực cho các khóa tiền), qua đó chính thức xác nhận trước [giới khoa học](https://nhavan.vn/bai-viet/dong-vat-choi-dua) rằng sự kết hợp độc đáo này là một thành trì an toàn không thể công phá trong giới hạn của bối cảnh giao thức đã được vạch ra.

Cảnh báo này như một hồi chuông nhắc nhở các nhà phát triển phần mềm độc lập rằng họ không nên tự ý và tùy tiện mang cặp khóa đa năng này đi sử dụng chung cho các giao thức mạng khác mà chưa trải qua các bước kiểm chứng toán học độc lập tương đương.

## Kết luận

Sự ra đời của hệ thống chữ ký số XEdDSA và phần mở rộng VXEdDSA không chỉ là một giải pháp tình thế nhằm giải quyết một bài toán thiết kế định dạng tưởng chừng như vô cùng nhỏ bé ở tầng cơ sở, mà nó thực sự đã tạo ra một hệ quả cách mạng mang tính bước ngoặt đối với kiến trúc của các giao thức bảo mật thông tin hiện đại.

Bằng cách cho phép các thiết bị máy tính có thể dùng chung một cặp khóa Montgomery duy nhất để thực thi mượt mà cả hai nhiệm vụ khổng lồ là trao đổi khóa bí mật Diffie – Hellman và thiết lập chữ ký số, thuật toán này đã trực tiếp loại bỏ hoàn toàn nhu cầu phải bảo trì và duy trì hai cặp khóa tư nhân riêng biệt cùng với hai hệ thống cơ sở hạ tầng quản lý giao thức cồng kềnh, phức tạp.

Tư duy thiết kế mang tính đột phá dựa trên nền tảng của phép chuyển đổi song hữu tỷ giữa không gian dạng Montgomery và mặt phẳng Edwards xoắn đã cung cấp một bảo đảm toán học vững chắc rằng tính toàn vẹn của bảo mật được bảo tồn hoàn toàn qua mọi phép chuyển đổi: Tuyệt đối không có bất kỳ một bit thông tin nhạy cảm nào của khóa tư nhân bị tiết lộ thêm ra bên ngoài môi trường, và cũng không có bất kỳ một điểm yếu đại số nào vô tình được tạo ra trong quá trình hệ thống dịch mã giữa hai không gian tọa độ.

Hơn thế nữa, sự xuất hiện của VXEdDSA đã mở rộng giới hạn năng lực của hệ thống lên một tầm cao mới bằng việc trang bị thêm sức mạnh của hàm ngẫu nhiên có thể xác minh, cho phép mạng lưới phi tập trung có khả năng tạo ra các giá trị ngẫu nhiên siêu việt có thể chứng minh công khai là đầu ra hợp pháp của một hàm xác định từ khóa tư nhân và văn bản thông điệp – đặt nền móng vững chắc cho các ứng dụng giao thức tương lai đòi hỏi một nguồn ngẫu nhiên minh bạch và có thể kiểm chứng độc lập.

Việc thấu hiểu tường tận nguyên lý hoạt động của XEdDSA chính là chìa khóa quan trọng nhất để các nhà nghiên cứu có thể hiểu được tại sao các kiến trúc sư của Signal Protocol có khả năng xây dựng toàn bộ một đế chế xác thực thông tin khổng lồ – trải dài từ việc ký xác thực các khóa sơ bộ trong mô hình X3DH truyền thống cho đến việc ký xác thực các khóa đóng gói KEM [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh) trong mô hình PQXDH hiện đại – chỉ dựa trên một loại định dạng khóa duy nhất, qua đó đơn giản hóa một cách đáng kinh ngạc quá trình quản trị vòng đời của khóa mà không bao giờ phải đánh đổi hay hy sinh dù chỉ một phần trăm của thuộc tính bảo mật cốt lõi.

image: https://nhavan.org/anh/van/mat-ma-hoc-21.jpg