---
pubDatetime: 2018-09-05T10:10:00Z
title: Thuật toán Double Ratchet và cơ chế mã hóa từng tin nhắn
description: Thuật toán Double Ratchet là cơ chế mã hóa tiên tiến được thiết kế đặc biệt cho các ứng dụng nhắn tin an toàn, với mục tiêu đảm bảo tính bảo mật tối đa trong quá trình trao đổi thông điệp.
image: https://nhavan.org/anh/van/mat-ma-hoc-27.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - ma hoa thong tin
  - bao mat thong tin
  - double ratchet
  - kdf
  - x3dh
  - forward secrecy
  - future secrecy
  - key agreement
  - key agreement protocol
  - shared secret key
  - khoa bi mat chung
  - ma hoa dau cuoi
  - tin nhan ma hoa dau cuoi
  - symmetric ratchet
  - dh ratchet
  - break in recovery
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Thuật toán Double Ratchet là cơ chế mã hóa tiên tiến được thiết kế đặc biệt cho các ứng dụng nhắn tin an toàn, với mục tiêu đảm bảo tính bảo mật tối đa trong quá trình trao đổi thông điệp._

## Giới thiệu tổng quan về thuật toán Double Ratchet và bối cảnh lịch sử của ngành mật mã học

Thuật toán Double Ratchet hiện lên như một cơ chế [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) tiên tiến hàng đầu, được các kỹ sư phần mềm thiết kế một cách đặc biệt dành riêng cho các ứng dụng nhắn tin an toàn trên không gian mạng, với mục tiêu tối thượng là đảm bảo tính bảo mật tối đa trong toàn bộ quá trình trao đổi thông điệp giữa các thiết bị.

Trong các kiến trúc hệ thống thông thường, các bên tham gia [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) thường phải sử dụng một giao thức thỏa thuận khóa tiền trạm, chẳng hạn như giao thức Diffie – Hellman mở rộng ba bước, để có thể đồng thuận về một khóa phiên bí mật chung từ trước.

Ngay sau khi nền tảng ban đầu này được thiết lập vững chắc, thuật toán Double Ratchet sẽ lập tức tiếp quản và vận hành để gửi cũng như nhận các tin nhắn được mã hóa xuyên suốt toàn bộ vòng đời của phiên liên lạc. Nguyên lý hoạt động cốt lõi của thuật toán tinh vi này dựa hoàn toàn vào việc liên tục và không ngừng nghỉ tạo ra các bộ khóa mã hóa hoàn toàn mới trong mỗi một lần trao đổi tin nhắn diễn ra.

Nhờ vào cơ chế đổi mới liên tục này, hệ thống có thể đảm bảo một cách tuyệt đối rằng ngay cả trong trường hợp tồi tệ nhất khi một khóa mã hóa bất kỳ bị tin tặc xâm phạm, tất cả các thông điệp đã được gửi đi trước đó cũng như các thông điệp sẽ được gửi trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) vẫn được bảo vệ một cách an toàn.

Cơ chế đặc thù mang tên _bánh cóc kép_ cho phép các bên liên lạc có thể liên tục làm mới hệ thống khóa mã hóa của mình một cách hoàn toàn độc lập và cực kỳ an toàn. Tên gọi bánh cóc kép được các nhà khoa học lấy cảm hứng trực tiếp từ cơ cấu bánh cóc cơ học trong kỹ thuật chế tạo máy, vốn là một thiết bị vật lý chỉ cho phép chuyển động quay theo một chiều duy nhất và hoàn toàn không thể bị đảo ngược, nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) mô tả một cách hình tượng cách thức mà các khóa mật mã luôn được tiến về phía trước nhưng tuyệt đối không thể nào bị tính toán ngược lại để tìm ra cội nguồn ban đầu.

Việc ứng dụng rộng rãi thuật toán này trên các nền tảng tỷ người dùng đã chứng minh đây không chỉ là một lý thuyết học thuật viển vông, mà là một pháo đài [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) mang tính ứng dụng thực tiễn vô cùng mạnh mẽ.

## Nền tảng kiến trúc và các cơ sở mật mã học cốt lõi của thuật toán Double Ratchet

Để có thể [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) một cách trọn vẹn và tường tận cách thức mà thuật toán Double Ratchet vận hành trong môi trường thực tế, các nhà nghiên cứu cần phải nắm vững ba khái niệm mang tính chất nền tảng của ngành mật mã học hiện đại. Khái niệm đầu tiên chính là chuỗi hàm dẫn xuất khóa, đóng vai trò như một cơ chế sinh khóa tuần tự tuân thủ nghiêm ngặt nguyên tắc một chiều không thể đảo ngược.

Khái niệm thứ hai là bộ tăng khóa đối xứng, quy định chi tiết cách thức mà mỗi một tin nhắn riêng biệt khi được hệ thống tiếp nhận sẽ sở hữu một chiếc khóa mã hóa hoàn toàn độc lập và duy nhất.

Khái niệm cuối cùng, nhưng không kém phần quan trọng, chính là mô hình phiên liên lạc, phác thảo nên cách thức mà hai bên giao tiếp tiến hành tổ chức hệ thống và đồng bộ hóa toàn bộ trạng thái mã hóa của họ trong suốt quá trình trao đổi thông tin kỹ thuật số. Sự kết hợp nhuần nhuyễn và đan xen lẫn nhau giữa ba thành tố cốt lõi này đã kiến tạo nên một mạng lưới phòng thủ đa tầng vô cùng vững chãi, biến thuật toán Double Ratchet trở thành một tiêu chuẩn vàng trong ngành công nghiệp phát triển phần mềm [nhắn tin bảo mật](https://nhavan.vn/bai-viet/nhan-tin-bao-mat).

Nhờ vào kiến trúc phân lớp rõ ràng này, thuật toán không chỉ đơn thuần là một giải pháp mã hóa văn bản thô, mà nó còn tự động thiết lập nên những quy trình luân chuyển dữ liệu toán học cực kỳ phức tạp, ngăn chặn từ xa mọi âm mưu đánh cắp thông tin của các tổ chức tội phạm công nghệ cao. Khi đi sâu vào phân tích từng thành phần, chúng ta sẽ thấy rõ sự tinh tế trong [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) thiết kế của các kiến trúc sư, những người đã tính toán đến mọi kịch bản lỗi hệ thống tồi tệ nhất có thể xảy ra và trang bị sẵn các cơ chế tự động phục hồi cho từng mảnh ghép của bức tranh toàn cảnh mật mã học này.

### Cơ chế vận hành và tính chất bảo mật của chuỗi hàm dẫn xuất khóa

Tổ chức phát triển phần mềm nhắn tin bảo mật định nghĩa [hàm dẫn xuất khóa](https://nhavan.vn/bai-viet/giao-thuc-hkdf) là một hàm mật mã học chuyên biệt, có khả năng nhận vào một khóa hàm bí mật và ngẫu nhiên cùng với một số lượng dữ liệu đầu vào nhất định, sau đó lập tức trả về một khối dữ liệu đầu ra mà mắt thường hay các thuật toán phân tích cơ bản không thể nào phân biệt được với dữ liệu hoàn toàn ngẫu nhiên, với điều kiện tiên quyết là chiếc khóa ban đầu hoàn toàn không bị lộ lọt ra bên ngoài.

Đi sâu vào bản chất toán học, điều này đồng nghĩa với việc một hàm dẫn xuất khóa bắt buộc phải đáp ứng trọn vẹn mọi yêu cầu khắt khe của một hàm giả ngẫu nhiên trong [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber).

Thậm chí, ngay cả trong kịch bản mà chiếc khóa đầu vào không phải là một bí mật hay không mang tính ngẫu nhiên, hàm dẫn xuất khóa vẫn phải tiếp tục cung cấp một hàm băm mật mã an toàn tuyệt đối từ chính chiếc khóa đó và các luồng [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) đầu vào đi kèm.

Các cấu trúc toán học phức tạp như thuật toán băm xác thực thông điệp hoặc hàm dẫn xuất khóa dựa trên băm, khi được hệ thống khởi tạo bằng một thuật toán băm an toàn cấp độ cao như thuật toán băm an toàn 256 bit hoặc 512 bit, đều đáp ứng một cách xuất sắc định nghĩa nghiêm ngặt của hàm dẫn xuất khóa này.

Tài liệu chuyên môn sử dụng thuật ngữ chuỗi hàm dẫn xuất khóa để chỉ một chu trình mà trong đó, một phần dữ liệu đầu ra từ hàm dẫn xuất khóa sẽ được trích xuất ra để sử dụng làm khóa đầu ra chính thức, trong khi phần dữ liệu còn lại sẽ được hệ thống tận dụng để thay thế chính chiếc khóa hàm dẫn xuất ban đầu.

Sau thao tác này, chiếc khóa hàm dẫn xuất hoàn toàn mới này lại có thể tiếp tục được sử dụng cùng với các luồng dữ liệu đầu vào khác trong tương lai. Mỗi một lần hệ thống phát lệnh gọi hàm dẫn xuất khóa bên trong chuỗi liên hoàn này đều được giới chuyên môn gọi bằng thuật ngữ một bước tăng khóa.

Tính tuần tự mang bản chất một chiều của chuỗi hàm dẫn xuất khóa chính là yếu tố then chốt làm nên sức mạnh bảo mật: Nếu một kẻ tấn công biết được khóa hàm dẫn xuất tại một bước thời gian cụ thể, chúng chỉ được phép tính toán tất cả các kết quả đầu ra từ bước thời gian đó trở về sau, nhưng hoàn toàn bất lực trong việc tính toán ngược trở lại bước thời gian liền kề trước đó.

Một số nhà phân tích mật mã học cổ điển từng đưa ra các quan điểm [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) cho rằng việc tái sử dụng một phần đầu ra để làm khóa cho chu kỳ tiếp theo có thể làm suy giảm dần lượng thông tin ngẫu nhiên ban đầu.

Tuy nhiên, các chứng minh toán học hình thức đã bác bỏ hoàn toàn sự lo ngại này, khẳng định rằng nếu hàm nền tảng là một hàm giả ngẫu nhiên chuẩn mực, sự an toàn của hệ thống sẽ luôn được bảo tồn ở mức độ tối đa không thể bị suy giảm theo thời gian.

Chuỗi hàm dẫn xuất khóa được thiết kế để mang trong mình ba thuộc tính bảo mật mang tính chất cốt lõi, tạo nên một hệ thống phòng thủ bề sâu vô cùng hoàn hảo trước mọi hình thái tấn công trên không gian mạng. Thuộc tính thứ nhất chính là khả năng chống chịu bền bỉ trước các tác động ngoại cảnh: Tất cả các khóa đầu ra do hệ thống sinh ra đều trông có vẻ giống hệt như những chuỗi dữ liệu ngẫu nhiên đối với bất kỳ kẻ tấn công nào không nắm giữ khóa hàm bí mật, và điều tuyệt vời là tính chất này vẫn luôn được duy trì ngay cả khi kẻ thù bằng một cách nào đó có thể kiểm soát và thao túng các luồng dữ liệu đầu vào của hàm dẫn xuất khóa.

Thuộc tính cốt lõi thứ hai được biết đến với tên gọi bảo mật tiến về phía trước: Các hệ thống khóa đầu ra đã được sinh ra trong quá khứ vẫn sẽ tiếp tục trông giống như những chuỗi dữ liệu ngẫu nhiên đối với một kẻ thù nguy hiểm, ngay cả khi tại một thời điểm đen tối nào đó trong tương lai, kẻ thù này có thể chiếm đoạt [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) khóa hàm dẫn xuất hiện tại.

Thuộc tính này đóng vai trò như một bức tường lửa không thể xuyên thủng, giúp ngăn chặn triệt để mọi ý đồ giải mã mang tính chất hồi tố nhằm phơi bày toàn bộ nội dung của [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) hội thoại trong quá khứ.

Mặc dù tính năng này vô cùng ưu việt, nhưng giới học thuật cũng không ngừng phản biện và chỉ ra rằng sự an toàn của hệ thống hoàn toàn phụ thuộc vào việc các thiết bị vật lý có thực hiện nghiêm túc lệnh xóa vĩnh viễn dữ liệu rác trong bộ nhớ hay không. Nếu một thiết bị phần cứng bị lỗi phân vùng hoặc hệ điều hành quản lý bộ nhớ yếu kém, các khóa cũ dù đã bị thuật toán đánh dấu loại bỏ vẫn có thể nằm lại dưới dạng văn bản thô trên đĩa cứng, tạo cơ hội vàng cho các cơ quan pháp y kỹ thuật số tiến hành trích xuất và khôi phục.

Sự cảnh báo sắc sảo này đã buộc các nhà phát triển phần mềm nhắn tin phải tích hợp thêm hàng loạt các đoạn mã dọn dẹp bộ nhớ ở mức độ chuyên sâu nhằm ghi đè hàng loạt các dải số không có ý nghĩa lên trên các vùng nhớ nhạy cảm ngay khoảnh khắc chu kỳ tính toán kết thúc. Bằng cách kết hợp khéo léo giữa cấu trúc toán học ưu việt và các biện pháp bảo vệ phần cứng vật lý nghiêm ngặt, khả năng chống chịu và bảo vệ quá khứ của chuỗi hàm dẫn xuất khóa mới thực sự đạt đến cảnh giới cao nhất của ngành an toàn thông tin.

image: https://nhavan.org/anh/van/mat-ma-hoc-27.jpg

Thuộc tính bảo mật cốt lõi thứ ba, và cũng là điểm sáng rực rỡ nhất của toàn bộ hệ thống, chính là khả năng phục hồi thần kỳ sau khi hệ thống bị kẻ thù xâm nhập. Theo đó, các khóa đầu ra trong tương lai vẫn sẽ tiếp tục duy trì trạng thái trông giống như những chuỗi ngẫu nhiên vô nghĩa đối với kẻ thù ngay cả khi kẻ này từng nắm giữ khóa hàm dẫn xuất, với một điều kiện duy nhất là các luồng dữ liệu đầu vào trong tương lai bắt buộc phải có đủ mức độ ngẫu nhiên cần thiết được hệ thống bổ sung vào một cách liên tục.

Chính thuộc tính thứ ba vô giá này là thứ [vũ khí](https://nhavan.vn/bai-viet/tuyen-truyen-vu-khi) bí mật khiến cho thuật toán Double Ratchet vươn lên mạnh mẽ và vượt trội hoàn toàn so với các sơ đồ sinh khóa đơn thuần truyền thống; bởi lẽ hệ thống mạng không chỉ biết cách bảo vệ những bí mật trong quá khứ mà còn sở hữu năng lực tự chữa lành các vết thương bảo mật để hướng về một tương lai an toàn tuyệt đối.

Trong một phiên làm việc thực tế của thuật toán Double Ratchet giữa một người dùng giả định tên là Mỹ Anh và một đối tác tên là Đan Nguyên, mỗi một thiết bị cá nhân sẽ đảm nhận trọng trách lưu trữ một khóa hàm dẫn xuất dành riêng cho ba chuỗi dữ liệu song song: Chuỗi gốc, chuỗi dữ liệu gửi và chuỗi dữ liệu nhận.

Về mặt logic cấu trúc, chuỗi dữ liệu gửi của người dùng Mỹ Anh sẽ được tính toán để khớp nối hoàn hảo với chuỗi dữ liệu nhận của người dùng Đan Nguyên và quá trình ngược lại cũng diễn ra hoàn toàn tương tự. Mỗi khi hai người dùng này thực hiện hành vi trao đổi các tin nhắn kỹ thuật số, họ cũng đồng thời tiến hành trao đổi các [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) Diffie – Hellman hoàn toàn mới, và ngay sau đó, những bí mật đầu ra quý giá của thuật toán Diffie – Hellman sẽ lập tức trở thành nguồn dữ liệu đầu vào cho chuỗi gốc.

Tiếp nối chu trình đó, các chiếc khóa đầu ra từ chuỗi gốc sẽ lần lượt thay phiên nhau trở thành những chiếc khóa hàm dẫn xuất mới tinh dành riêng cho chuỗi dữ liệu gửi và chuỗi dữ liệu nhận, đây chính là cách thức vận hành cơ bản của bộ tăng Diffie – Hellman. Chuỗi dữ liệu gửi và chuỗi dữ liệu nhận sẽ được hệ thống phần mềm cập nhật tự động mỗi khi có một tin nhắn mới được truyền đi hoặc thu về, và các khóa đầu ra của những chuỗi này sẽ được mang đi dùng để thực thi các lệnh mã hóa và giải mã văn bản, tạo nên định nghĩa hoàn chỉnh của bộ tăng khóa đối xứng.

Sự phân chia trách nhiệm rành mạch này đảm bảo rằng mỗi một dòng chảy dữ liệu đều được quản lý bởi một bộ máy toán học riêng biệt, không có sự chồng chéo rủi ro, từ đó tối đa hóa năng lực phòng thủ tổng thể.

image: https://nhavan.org/anh/van/thuat-toan-double-ratchet-01.jpg

### Đặc điểm kỹ thuật và vai trò của bộ tăng khóa đối xứng trong bảo mật chuyển tiếp

Bên trong [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) của thuật toán Double Ratchet, bộ tăng khóa đối xứng đảm nhận một trọng trách vô cùng quan trọng: Đảm bảo rằng mỗi một tin nhắn kỹ thuật số được gửi đi hoặc nhận về đều phải được mã hóa bằng một chiếc khóa tin nhắn hoàn toàn duy nhất và không bao giờ được phép lặp lại. Nguồn gốc của những chiếc khóa tin nhắn chuyên biệt này xuất phát từ việc chúng chính là các khóa đầu ra trực tiếp từ chuỗi hàm dẫn xuất khóa gửi và nhận đã được thiết lập trước đó.

Các khóa hàm dẫn xuất vận hành bên trong những chuỗi dữ liệu này được cộng đồng các nhà phát triển ưu ái gọi bằng thuật ngữ chuyên ngành là khóa chuỗi.

Một đặc điểm mang tính chất sống còn trong kiến trúc này là các luồng dữ liệu đầu vào của hàm dẫn xuất khóa dành riêng cho chuỗi gửi và chuỗi nhận luôn luôn được thiết lập ở trạng thái cố định; hệ thống tuyệt đối không cho phép bất kỳ một yếu tố ngẫu nhiên từ thế giới bên ngoài nào được đưa vào trong quá trình tính toán, và chính vì sự cô lập này, những chuỗi dữ liệu nói trên hoàn toàn không tự mình cung cấp được khả năng phục hồi sau xâm nhập nếu chúng phải hoạt động một cách đơn độc.

Nhìn từ góc độ thiết kế, vai trò của bộ tăng khóa đối xứng được tinh gọn một cách tối đa và mang tính chất vô cùng cụ thể: Nó chỉ cần đảm bảo được rằng mỗi một thông điệp sẽ được mã hóa bằng một chiếc khóa duy nhất có khả năng bị xóa bỏ triệt để ngay sau khi quá trình mã hóa hoặc giải mã kết thúc, qua đó cung cấp một lớp bảo mật chuyển tiếp vững chắc trong phạm vi hẹp của một chuỗi dữ liệu gửi hoặc nhận.

Quá trình tính toán ra khóa chuỗi tiếp theo và khóa tin nhắn từ một khóa chuỗi nhất định trước đó được giới chuyên môn định nghĩa là một bước tăng bên trong cấu trúc của bộ tăng khóa đối xứng.

Sơ đồ hoạt động của quá trình này có thể được hình dung một cách mạch lạc như sau: Khởi nguồn từ một khóa chuỗi tại bước thứ n, hàm dẫn xuất khóa sẽ làm việc để tạo ra đồng thời hai kết quả đầu ra, bao gồm một khóa chuỗi mới dành cho bước thứ n cộng một và một khóa tin nhắn tương ứng với bước thứ n đó.

Khóa chuỗi mới này sẽ được lưu trữ cẩn thận để chuẩn bị sử dụng cho bước tăng kế tiếp trong tương lai, trong khi đó chiếc khóa chuỗi cũ tại bước thứ n sẽ ngay lập tức bị tiêu hủy hoàn toàn khỏi mọi phân vùng bộ nhớ.

Chiếc khóa tin nhắn tại bước thứ n vừa được sinh ra sẽ lập tức được hệ thống mang đi dùng để thực thi lệnh mã hóa cho nội dung tin nhắn thứ n, và nó hoàn toàn có thể bị xóa bỏ vĩnh viễn ngay sau khi hoàn thành nhiệm vụ, hoặc cũng có thể được hệ thống cho phép giữ lại tạm thời trong bộ nhớ đệm nếu phần mềm cần phải xử lý các tin nhắn đến nhưng không tuân theo đúng thứ tự thời gian.

Bởi vì các chiếc khóa tin nhắn này hoàn toàn không được hệ thống sử dụng để tạo ra thêm bất kỳ một chiếc khóa nào khác bên trong chuỗi liên hoàn, chúng mang trong mình một đặc ân là có thể được lưu trữ một cách hoàn toàn độc lập mà không hề gây ra bất kỳ ảnh hưởng [tiêu cực](https://nhavan.vn/bai-viet/cam-xuc-tieu-cuc) nào đến tính bảo mật của tất cả các khóa tin nhắn còn lại trong hệ thống.

Tính chất vật lý độc đáo này, thường được giới chuyên môn ưu ái gọi bằng cái tên sự độc lập của khóa tin nhắn, tỏ ra cực kỳ hữu ích và mang tính ứng dụng thực tiễn rất cao.

Đặt vào một kịch bản giao tiếp mạng thực tế, nếu tin nhắn thứ n không may bị thất lạc trên đường truyền mạng hoặc cập bến trễ hẹn, phần mềm trên thiết bị của người nhận vẫn hoàn toàn có thể tiếp tục tiến bước cho chuỗi nhận của mình nhằm kịp thời xử lý các tin nhắn thứ n cộng một hay thứ n cộng hai mà tuyệt đối không hề đánh mất đi khả năng giải mã đối với tin nhắn thứ n khi tin nhắn này cuối cùng cũng tìm được đường đến đích.

Trong những tình huống như vậy, người nhận chỉ phải thực hiện một thao tác đơn giản là lưu trữ lại chiếc khóa tin nhắn của bước thứ n để dành cho việc sử dụng sau này, trong khi toàn bộ phần còn lại của chuỗi dữ liệu vẫn có thể tự do tiến về phía trước một cách vô cùng bình thường và trơn tru.

Một số quan điểm phản biện từ giới kỹ sư mạng cho rằng việc cho phép tiến chuỗi khi có tin nhắn bị rớt mạng sẽ làm tăng độ phức tạp của khối mã nguồn xử lý luồng dữ liệu, dễ dẫn đến hiện tượng rò rỉ bộ nhớ nếu không được lập trình cẩn thận. Mặc dù sự lo ngại này hoàn toàn có cơ sở, nhưng việc thiết kế một hàng đợi quản lý bộ nhớ thông minh sẽ giải quyết triệt để [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) này, đảm bảo trải nghiệm người dùng luôn mượt mà trong khi vẫn giữ vững pháo đài an ninh cốt lõi của thuật toán.

Sự linh hoạt trong việc tách rời vòng đời của khóa tin nhắn khỏi khóa chuỗi chính là điểm nhấn kiến trúc xuất sắc nhất của phương pháp mã hóa này.

Để duy trì sự ổn định của hệ thống trước các nguy cơ tấn công bằng lưu lượng rác, thuật toán quy định rõ ràng một giới hạn về số lượng khóa tin nhắn được phép lưu trữ chờ trong bộ nhớ, thông qua một hằng số được đặt tên là giới hạn bỏ qua tối đa, nhằm mục đích ngăn chặn một cách hiệu quả các cuộc tấn công từ chối dịch vụ được thực hiện bằng cách cố tình gửi ồ ạt hàng loạt tin nhắn mang số thứ tự vô cùng lớn, qua đó ép buộc thiết bị của người nhận phải liên tục tính toán và lưu trữ quá nhiều khóa vượt quá khả năng chịu đựng của phần cứng.

Giới hạn này đóng vai trò như một van an toàn kỹ thuật, bảo vệ vi xử lý và bộ nhớ tạm thời khỏi hiện tượng quá tải khi hệ thống đối diện với những thế lực thù địch muốn phá hoại tính sẵn sàng của ứng dụng. Nhiều chuyên gia bảo mật thường đưa ra các luồng phản biện trái chiều xung quanh việc thiết lập giá trị cho hằng số giới hạn này.

Nếu đặt con số này ở mức quá thấp, chẳng hạn như chỉ cho phép bỏ qua 10 tin nhắn, hệ thống sẽ trở nên cực kỳ nhạy cảm với tình trạng rớt mạng thông thường, dẫn đến việc liên tục từ chối các tin nhắn hợp lệ của người dùng bị đến trễ do đường truyền kém, từ đó phá hỏng hoàn toàn [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) giao tiếp liên tục.

Ngược lại, nếu thiết lập một giới hạn quá lỏng lẻo, lên đến hàng trăm ngàn tin nhắn bị bỏ qua, một kẻ tấn công gian xảo chỉ cần gửi một gói tin có số thứ tự cực kỳ phi lý, khiến thiết bị mục tiêu phải miệt mài chạy hàng trăm ngàn vòng lặp của hàm dẫn xuất khóa, tiêu tốn toàn bộ tài nguyên pin và đẩy hệ thống vào trạng thái treo cứng hoàn toàn.

Việc tìm kiếm một điểm cân bằng lý tưởng cho giới hạn bỏ qua tối đa này là một bài toán kỹ thuật phức tạp, đòi hỏi các nhà thiết kế phải tiến hành hàng loạt các bài thử nghiệm thực tế trên nhiều điều kiện mạng viễn thông khác nhau, từ đó đúc kết ra một con số tối ưu vừa đảm bảo sự linh hoạt cho người dùng, vừa dựng lên một rào cản vững chắc trước những nỗ lực làm sụp đổ hệ thống bằng sức mạnh tấn công thô bạo.

### Kiến trúc tổ chức mô hình phiên và sự bất đối xứng trong giai đoạn khởi tạo

Quá trình vận hành trơn tru của thuật toán Double Ratchet đòi hỏi một sự chuẩn bị vô cùng kỹ lưỡng ngay từ những giây phút đầu tiên. Trước khi chính thức khởi tạo một phiên làm việc thông qua thuật toán Double Ratchet, điều kiện bắt buộc là cả hai bên tham gia giao tiếp phải đi đến sự thống nhất tuyệt đối về một khóa phiên bí mật chung có độ dài chính xác 32 byte, thông qua việc sử dụng một giao thức thỏa thuận khóa tiền trạm đáng tin cậy như giao thức Diffie – Hellman mở rộng ba bước.

Bên cạnh khóa phiên bí mật chung này, họ cũng bắt buộc phải đạt được sự đồng thuận về chiếc khóa công khai dùng cho thuật toán của một bên tham gia, thông thường sẽ là thiết bị của người dùng Đan Nguyên, người đang ở trạng thái bị động và kiên nhẫn chờ đợi để tiếp nhận tin nhắn đầu tiên gửi đến mình.

Trạng thái khởi động ban đầu luôn mang trong mình một sự không cân xứng rõ rệt giữa hai bên: Người dùng Mỹ Anh, lúc này đang đóng vai trò là một bên chủ động, hoàn toàn có khả năng tiến hành gửi đi các tin nhắn kỹ thuật số ngay lập tức; trong khi đó, thiết bị của người dùng Đan Nguyên lại hoàn toàn không thể gửi đi bất kỳ thông tin nào cho đến khi anh ta nhận được ít nhất một tin nhắn mồi đầu tiên từ phía Mỹ Anh.

Sự bất đối xứng trong giai đoạn ban đầu này thực chất xuất phát từ chính cấu trúc thiết kế sâu xa của bộ tăng Diffie – Hellman: Mỹ Anh bắt buộc phải biết được chiếc khóa công khai dùng cho thuật toán của Đan Nguyên để có thể khởi chạy phép tính Diffie – Hellman đầu tiên và từ đó kiến tạo nên chuỗi dữ liệu gửi ban đầu của chính mình.

Đan Nguyên, ở một diễn biến hoàn toàn ngược lại, vẫn chưa hề biết được khóa công khai dùng cho thuật toán của Mỹ Anh, và do hệ quả tất yếu đó, thiết bị của anh chưa thể nào thiết lập được chuỗi dữ liệu gửi của riêng mình cho đến khi nhận được chỉ thị.

##

Tình trạng bất động này sẽ chỉ kết thúc khi thiết bị của Đan Nguyên tiếp nhận thành công tin nhắn đầu tiên từ Mỹ Anh, một gói tin mang theo chiếc khóa công khai dùng cho thuật toán của cô, và chỉ khi đó Đan Nguyên mới có đủ lượng thông tin cần thiết để khởi chạy bước tăng Diffie – Hellman đầu tiên của riêng mình, từ đó tạo ra chuỗi nhận và chuỗi gửi hoàn toàn độc lập.

Bên trong cấu trúc của một mô hình phiên làm việc chuẩn mực, mỗi một bên tham gia sẽ có trách nhiệm duy trì liên tục một đối tượng trạng thái chuyên biệt chứa đựng toàn bộ các biến số vô cùng cần thiết phục vụ cho quá trình mã hóa và giải mã các luồng tin nhắn.

Đối tượng trạng thái phức tạp này bao gồm vô số các mảnh ghép toán học: Cặp khóa dùng cho thuật toán hiện tại của chính bản thân người dùng, chiếc khóa công khai dùng cho thuật toán của người đối tác, chiếc khóa gốc, khóa chuỗi dữ liệu gửi và nhận, số thứ tự tuần tự của tin nhắn, cùng với một tập hợp các khóa tin nhắn đang trong trạng thái chờ đợi để được hệ thống xử lý.

Trạng thái hệ thống này không bao giờ đứng yên mà sẽ liên tục biến đổi sau mỗi một lần có tin nhắn được gửi đi hoặc nhận về: Các chiếc khóa chuỗi sẽ đều đặn tiến lên một bước mới, và mỗi khi hệ thống tiếp nhận được một chiếc khóa dùng cho thuật toán hoàn toàn mới từ phía đối tác, toàn bộ cấu trúc của chuỗi dữ liệu gửi và nhận sẽ lập tức được thay thế bằng một cơ chế vận hành mới thông qua việc thực hiện một bước tăng Diffie – Hellman.

Quá trình quản lý sự thay đổi liên tục của các biến trạng thái này đòi hỏi hệ điều hành phải cấp phát một luồng xử lý ưu tiên, nhằm đảm bảo không có bất kỳ một sự cố xung đột bộ nhớ nào xảy ra khi có quá nhiều tin nhắn dội đến cùng một lúc.

Các chuyên gia phản biện mã nguồn thường xuyên cảnh báo về hiện tượng tương tranh xử lý nếu phần mềm nhắn tin không sử dụng các cơ chế khóa bộ nhớ phù hợp. Sự bảo đảm toàn vẹn của các biến số bên trong đối tượng trạng thái chính là trái tim duy trì nhịp đập sống còn cho toàn bộ kiến trúc mã hóa động của thuật toán.

Tính đúng đắn và sự an toàn của toàn bộ giao thức phụ thuộc hoàn toàn vào một điều kiện tối thượng: Hai bên giao tiếp phải luôn luôn duy trì được đối tượng trạng thái của mình ở mức độ nhất quán tuyệt đối với nhau. Nếu một bên không may rơi vào tình trạng mất đồng bộ dữ liệu do các nguyên nhân khách quan như lỗi phần cứng vật lý, sự cố sập nguồn đột ngột, hay việc người dùng cố tình khôi phục lại ứng dụng từ một bản sao lưu dữ liệu cũ, tất cả các tin nhắn tiếp theo được truyền tải qua lại sẽ hoàn toàn không thể nào được giải mã thành công, dẫn đến sự đứt gãy hoàn toàn của kênh liên lạc.

Để đối phó với viễn cảnh thảm họa mất đồng bộ này, các hệ thống nhắn tin hiện đại thường xuyên phải tích hợp thêm một cơ chế phục hồi mạnh mẽ ở tầng kiến trúc cao hơn, nhằm tự động hàn gắn lại những rạn nứt trong quá trình đồng bộ hóa giữa các thiết bị đầu cuối. Một số nhà phân tích rủi ro hệ thống đã từng đưa ra các luận điểm phản biện rất sắc bén rằng sự phụ thuộc quá mức vào trạng thái liên tục này chính là một gót chân Achilles của thuật toán.

Khi người dùng thường xuyên chuyển đổi sử dụng ứng dụng giữa điện thoại thông minh, máy tính bảng và máy tính để bàn cá nhân, việc quản lý và đồng bộ hóa đối tượng trạng thái trên nhiều thiết bị đa nền tảng trở thành một bài toán đau đầu về mặt [khoa học máy tính](https://nhavan.vn/bai-viet/lich-su-mat-ma).

Nếu không cẩn trọng, hệ thống có thể vô tình tạo ra các vòng lặp sao chép trạng thái sai lệch, khiến cho tất cả các thiết bị cùng một lúc bị từ chối quyền giải mã. Lời giải cho bài toán này không nằm ở việc nới lỏng các quy tắc an toàn của thuật toán Double Ratchet, mà nằm ở khả năng xây dựng các thuật toán đồng bộ [đám mây](https://nhavan.vn/bai-viet/y-thuc-dam-may) cục bộ có mức độ phân phối tinh vi, đảm bảo rằng mọi thay đổi nhỏ nhất trong đối tượng trạng thái đều được cập nhật theo thời gian thực tới tất cả các thiết bị vật lý thuộc quyền sở hữu của người dùng mà không làm lộ lọt bất kỳ dữ liệu nhạy cảm nào ra máy chủ trung tâm.

## Bộ tăng Diffie – Hellman và cơ chế phục hồi sau xâm phạm trong thuật toán Double Ratchet

Bức tranh tổng thể về khả năng phòng thủ của hệ thống sẽ không bao giờ trọn vẹn nếu chúng ta bỏ qua sự hiện diện mang tính chất quyết định của bộ tăng Diffie – Hellman. Trong khi bộ tăng khóa đối xứng hoàn thành xuất sắc nhiệm vụ bảo vệ tính bí mật tiến về phía trước trong điều kiện hoạt động bình thường, nó lại mang trong mình một điểm yếu chí mạng mang tính cấu trúc: Nếu một kẻ tấn công khôn ngoan bằng cách nào đó đánh cắp thành công các chiếc khóa chuỗi gửi và nhận của một thiết bị mục tiêu, chúng hoàn toàn có đủ năng lực để tính toán ra tất cả các khóa tin nhắn sẽ được tạo ra trong tương lai, từ đó ngang nhiên giải mã toàn bộ luồng tin nhắn sau thời điểm xâm nhập.

Nhận thức rõ ràng về giới hạn nguy hiểm này, các nhà thiết kế thuật toán Double Ratchet đã sáng tạo ra một kiến trúc kết hợp, lồng ghép bộ tăng khóa đối xứng vào bên trong bộ tăng Diffie – Hellman. Sự hòa quyện toán học này cung cấp cho toàn bộ hệ thống một khả năng phục hồi siêu việt sau khi bị xâm nhập, một đặc tính phòng thủ chủ động mà bộ tăng đối xứng đơn thuần hoàn toàn không thể nào tự mình đảm bảo được.

Chức năng của bộ tăng Diffie – Hellman không phải là thay thế vai trò của bộ tăng khóa đối xứng, mà là liên tục tiêm vào hệ thống những liều entropy mới mẻ, xóa nhòa đi mọi dấu vết tính toán mà kẻ thù có thể đã trích xuất được trước đó.

Bằng cách tái thiết lập lại nền tảng bí mật chung sau mỗi chu kỳ giao tiếp thông qua những thuật toán toán học không thể đảo ngược, hệ thống buộc những kẻ tấn công phải không ngừng nỗ lực xâm nhập lại thiết bị từ đầu nếu chúng muốn tiếp tục duy trì khả năng nghe lén. Chính cơ chế tự động hàn gắn vết thương và làm sạch môi trường hoạt động này đã nâng tầm thuật toán lên một vị thế độc tôn, trở thành chuẩn mực không thể thay thế trong các ứng dụng đòi hỏi mức độ bảo vệ [quyền riêng tư](https://nhavan.vn/bai-viet/rieng-tu-ai) cực đoan nhất.

### Nguyên lý ping – pong và khả năng tự phục hồi trạng thái bảo mật của bộ tăng Diffie – Hellman

Để triển khai thành công kiến trúc của bộ tăng Diffie – Hellman trong thực tế, mỗi một bên tham gia hội thoại phải chủ động tạo ra một cặp khóa hoàn toàn mới bao gồm một chiếc khóa công khai và một chiếc khóa riêng rẽ, được giới chuyên môn gọi chung bằng cái tên là cặp khóa tăng hiện tại của hệ thống.

Mỗi một tin nhắn phát đi từ một thiết bị đều bắt buộc phải được mở đầu bằng một đoạn tiêu đề đặc biệt có chứa chiếc khóa công khai tăng hiện tại của người đang trực tiếp gửi thông điệp.

Khi thiết bị tiếp nhận được một chiếc khóa công khai tăng hoàn toàn mới đến từ phía thiết bị đối phương, một quy trình thực thi bước tăng Diffie – Hellman sẽ ngay lập tức được kích hoạt, tiến hành thay thế triệt để cặp khóa tăng hiện tại của bên nhận bằng một cặp khóa mới tinh hoàn toàn. Quy trình luân phiên này đã tạo ra một hành vi giao tiếp mang đặc trưng của trò chơi bóng bàn, trong đó các thiết bị đầu cuối sẽ lần lượt và đều đặn thay thế cặp khóa tăng của chính bản thân mình.

Hành vi luân phiên [thú vị](https://nhavan.vn/bai-viet/chu-x-bi-an) này mang lại một hệ quả bảo mật vô cùng quan trọng và sâu sắc: Một kẻ thù chuyên thực hiện hành vi nghe lén có thể nhân một cơ hội nào đó để tạm thời xâm nhập thành công vào một trong hai thiết bị và biết được chính xác giá trị của chiếc khóa riêng tăng hiện tại, nhưng số phận của chiếc khóa riêng bị lộ đó cuối cùng cũng sẽ bị thay thế bằng một chiếc khóa mới toanh hoàn toàn không hề bị xâm nhập.

Việc liên tục sinh ra cặp khóa mới trên thiết bị vật lý là một bài toán tiêu tốn năng lượng vi xử lý, và một số luận điểm phản biện đã chỉ ra rằng quá trình tạo cặp khóa đường cong sinh ra độ trễ nhất định.

Thế nhưng, với sự phát triển vượt bậc của các dòng chip di động tích hợp bộ tăng tốc phần cứng, thời gian hoàn thành các vòng lặp sinh khóa này chỉ đo bằng vài mili giây, một cái giá quá rẻ để đổi lấy một bức tường thành an ninh không thể bị công phá bằng các phương thức tấn công thông thường.

image: https://nhavan.org/anh/van/mat-ma-hoc-28.jpg

Ngay khi cặp khóa mới an toàn được sinh ra, phép tính Diffie – Hellman được thực thi giữa các cặp khóa tăng mới này sẽ kiến tạo nên một chuỗi dữ liệu đầu ra mà kẻ tấn công hoàn toàn không thể nào biết hay tính toán được, bởi lẽ đầu ra của thuật toán này luôn phụ thuộc đồng thời vào chiếc khóa riêng của bên này lẫn chiếc khóa riêng tương ứng đến từ bên kia, trong khi kẻ tấn công vào lúc này chỉ biết được duy nhất một trong hai mảnh ghép.

Quá trình này đã khắc họa nên định nghĩa cốt lõi của cơ chế tự phục hồi sau khi bị xâm nhập: Chỉ cần sau một số lượng đủ nhiều các bước trao đổi thông tin qua lại, trạng thái bảo mật của hệ thống sẽ tự động được khôi phục lại như lúc ban đầu ngay cả khi người dùng không hề hay biết và hoàn toàn không cần phải thực hiện bất kỳ một hành động can thiệp thủ công nào.

Quá trình khởi tạo ban đầu thường diễn ra một cách không cân xứng: Thiết bị của Mỹ Anh được phần mềm khởi tạo cùng với khóa công khai tăng của thiết bị Đan Nguyên, nhưng ở chiều ngược lại, chiếc khóa công khai tăng của Mỹ Anh lại vẫn chưa được Đan Nguyên ghi nhận.

Đóng vai trò như một bộ phận cấu thành của quá trình khởi tạo, thiết bị của Mỹ Anh sẽ thực hiện một phép tính Diffie – Hellman chéo giữa khóa riêng tăng của cô và khóa công khai tăng của Đan Nguyên nhằm mục đích sinh ra một khối dữ liệu đầu ra đầu tiên của hệ thống. Giới nghiên cứu an ninh mạng phân chia rõ ràng ranh giới giữa một kẻ thù thụ động và một kẻ thù duy trì được quyền truy cập liên tục vào thiết bị của nạn nhân.

Khả năng kỳ diệu của cơ chế tự phục hồi chỉ thực sự phát huy tác dụng tốt nhất đối với những kẻ thù thụ động, tức là những kẻ chỉ có thể âm thầm quan sát trạng thái của hệ thống tại một khoảng thời gian ngắn ngủi rồi lập tức phải rời đi; lúc này, các bước tăng Diffie – Hellman diễn ra tiếp theo sau đó sẽ nhanh chóng dọn dẹp và loại bỏ dần đi mọi ảnh hưởng tiêu cực của đợt xâm nhập đó.

Tuy nhiên, bức tranh an ninh sẽ trở nên tăm tối hơn rất nhiều nếu chúng ta phải đối mặt với một thực tế tàn khốc: Nếu kẻ tấn công bằng một cách nào đó duy trì được quyền truy cập liên tục và sâu sắc vào sâu bên trong thiết bị phần cứng của người dùng, khả năng tự phục hồi của hệ thống sẽ trở nên hoàn toàn vô nghĩa và không còn giữ được tính hiệu quả.

Sự thật phũ phàng này luôn là tâm điểm của các [cuộc tranh luận học thuật](https://nhavan.vn/bai-viet/vo-than-dao-duc), nơi nhiều chuyên gia phản biện khẳng định rằng không một thuật toán phần mềm nào có thể cứu vãn được hệ thống một khi tầng vật lý đã bị kiểm soát toàn diện.

Dù sở hữu cơ chế giảm thiểu thiệt hại tuyệt vời, nhưng việc để lộ chìa khóa bí mật hoặc đánh mất tính toàn vẹn phần cứng của thiết bị sẽ luôn mang lại những tác động tàn khốc và cực kỳ nghiêm trọng đối với an toàn thông tin. Một nhóm tin tặc tinh vi hoàn toàn có thể lợi dụng các chiếc khóa đã bị xâm nhập để ngang nhiên mạo danh chính nạn nhân khi họ khởi tạo các phiên làm việc mới thông qua giao thức thỏa thuận khóa tiền trạm; hoặc chúng có thể âm thầm thay thế chiếc khóa dùng cho thuật toán của bản thân thông qua một cuộc tấn công kẻ đứng giữa duy trì liên tục để tiếp tục quá trình nghe lén luồng dữ liệu.

Đáng sợ hơn cả, chúng có thể tiến hành sửa đổi tận gốc các thuật toán của trình tạo số ngẫu nhiên hoạt động bên trong thiết bị bị xâm nhập, nhằm mục đích khiến cho tất cả các khóa riêng dùng cho thuật toán được sinh ra trong tương lai đều trở nên dễ dàng dự đoán được. Hành vi can thiệp vào lõi tạo số ngẫu nhiên này được giới học thuật đánh giá là một biện pháp tấn công mạng tinh vi nhất và cực kỳ khó để bị phát hiện trong số tất cả các hình thức tấn công đang tồn tại.

Chính vì những rủi ro hiện hữu đó, quy tắc vàng trong an toàn thông tin khuyến cáo rằng, nếu một người dùng có bất kỳ một sự nghi ngờ dù là nhỏ nhất về việc thiết bị phần cứng hoặc các chiếc khóa bí mật của mình đã bị xâm nhập, hành động duy nhất và khẩn cấp nhất là phải ngay lập tức tiến hành thay thế toàn bộ chúng và lập tức phát đi thông báo cảnh báo cho tất cả các đối tác đang liên lạc.

### Vai trò trung gian của chuỗi gốc trong việc quản lý entropy và ngăn chặn phân tích mật mã

Trong cấu trúc toán học của hệ thống, thay vì tiến hành trích xuất trực tiếp các khóa chuỗi ra từ những dữ liệu đầu ra Diffie – Hellman, các [kiến trúc sư](https://nhavan.vn/bai-viet/nhung-ngoi-nha-nho) đã quyết định sử dụng các luồng dữ liệu đầu ra này để làm nguồn đầu vào cho một hàm dẫn xuất khóa được chạy dành riêng cho một hệ thống chuỗi gốc hoàn toàn tách biệt, và chính các chiếc khóa đầu ra từ hệ thống chuỗi gốc trung gian này mới chính thức được hệ thống sử dụng để làm chiếc khóa chuỗi gửi và chiếc khóa chuỗi nhận mới.

Việc chủ động đưa thêm vào hệ thống một lớp chuỗi hàm dẫn xuất khóa trung gian này và đặt nó ở vị trí ở giữa luồng dữ liệu đầu ra Diffie – Hellman và khóa chuỗi đã mang lại một tác dụng vô cùng to lớn trong việc cải thiện đáng kể cả về năng lực chống chịu bền bỉ lẫn khả năng tự phục hồi thần tốc sau những biến cố xâm nhập, ưu việt hơn rất nhiều so với phương án sử dụng trực tiếp các luồng dữ liệu đầu ra cơ bản.

Hệ thống chuỗi gốc mang một đặc tính đặc biệt là nó sẽ luôn được hệ thống phần mềm duy trì hoạt động một cách liên tục không ngừng nghỉ trong suốt khoảng thời gian tồn tại của phiên liên lạc, và nó sẽ chỉ bước tới một nhịp khi và chỉ khi có một bước tăng Diffie – Hellman mới được kích hoạt.

Chiếc khóa gốc đóng một vai trò vô cùng quan trọng như một trạng thái tích lũy tổng hợp của toàn bộ lịch sử các giao dịch trao đổi Diffie – Hellman đã từng diễn ra trong quá khứ: Mỗi một luồng dữ liệu đầu ra hoàn toàn mới sẽ được hệ thống phần mềm trộn lẫn vào bên trong khóa gốc thông qua hàm dẫn xuất khóa, từ đó nhào nặn ra một chiếc khóa gốc mới tinh cùng với một cặp khóa chuỗi gửi và nhận hoàn toàn mới.

Chu trình hoạt động này định nghĩa rằng, một bước tăng Diffie – Hellman hoàn chỉnh và đầy đủ sẽ luôn luôn bao gồm trong nó hai lần thực hiện thao tác cập nhật cho chuỗi hàm dẫn xuất khóa gốc.

Một số quan điểm phản biện cho rằng quá trình hàm băm kép này làm [lãng phí](https://nhavan.vn/bai-viet/quy-tac-5-gio) chu kỳ máy của vi xử lý trên các thiết bị siêu nhỏ vốn có nguồn năng lượng vô cùng hạn hẹp. Dẫu vậy, để đổi lấy một bức tường phòng ngự không thể bị phân tích lùi, giới thiết kế vẫn kiên định bảo vệ cấu trúc này, coi đây là một trong những chuẩn mực không thể bị thỏa hiệp của giao thức.

##

Quá trình phân chia kết quả của hàm băm cũng được quy định một cách rất chặt chẽ: Luồng dữ liệu đầu ra thứ nhất của hàm dẫn xuất khóa trong một bước tăng sẽ lập tức trở thành chiếc khóa chuỗi nhận mới tinh, được hệ thống ưu tiên sử dụng riêng cho chuỗi nhận có sự tương ứng trực tiếp với luồng dữ liệu đầu ra từ chiếc khóa cũ của người đối tác.

Ngay sau đó, luồng dữ liệu đầu ra thứ hai sẽ được gán để trở thành chiếc khóa chuỗi gửi mới tinh, chuyên dùng cho chuỗi dữ liệu gửi đi cùng với cặp khóa vừa mới được thiết bị tự động tạo mới xong.

Sự tinh vi của chuỗi gốc nằm ở chỗ giá trị của chiếc khóa gốc sau mỗi một bước tăng hoàn toàn không thể bị kẻ thù suy luận ngược ra từ các luồng dữ liệu đầu ra đơn lẻ, mà nó luôn phải phụ thuộc chặt chẽ vào toàn bộ chiều dài lịch sử của một chuỗi các luồng dữ liệu đầu ra đã từng diễn ra trước đó. Đây chính là một tính chất toán học mang ý nghĩa thiết yếu sống còn đối với sự sống còn của hệ thống: Ngay cả trong tình huống kẻ tấn công bằng một cách thần kỳ nào đó biết được chính xác luồng dữ liệu đầu ra của một bước tính toán cụ thể nào đó, chúng vẫn hoàn toàn bất lực và không thể nào tính toán ra được chiếc khóa gốc tương ứng đi kèm nếu như chúng không biết được chiếc khóa gốc của bước tính toán liền kề ngay trước đó.

Điều này đã tạo ra một lớp giáp bảo vệ vô hình làm cho mọi nỗ lực tấn công bẻ khóa vào một phần nhỏ của chuỗi dữ liệu hoàn toàn không đủ cơ sở toán học để phá vỡ toàn bộ cấu trúc bảo mật của cả một phiên làm việc. Để có thể thành công, một kẻ tấn công tham vọng bắt buộc phải biết được toàn bộ lịch sử dữ liệu trao đổi tính từ thời điểm bắt đầu phiên liên lạc, hoặc chúng phải tìm cách biết được hệ thống khóa của thiết bị phần cứng ngay tại một thời điểm rất cụ thể và chính xác trong quá khứ.

Cấu trúc này không chỉ đơn thuần là một màng lọc dữ liệu, mà nó thực sự là một cuốn sổ cái lưu trữ mọi biến động của tính ngẫu nhiên, khiến cho bất kỳ sai lệch nào dù là nhỏ nhất trong quá trình tính toán của tin tặc cũng sẽ tạo ra [hiệu ứng cánh bướm](https://nhavan.vn/bai-viet/tu-giet-chinh-minh), phá hỏng hoàn toàn kết quả giải mã văn bản thô ở phần cuối.

Bởi vì toàn bộ các bước tính toán thuộc về bộ tăng Diffie – Hellman đều được trộn lẫn một cách chặt chẽ vào bên trong chiếc khóa gốc, một kẻ thù ẩn danh đang [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) giải mã một phiên liên lạc bằng các phương pháp phân tích mật mã thụ động hoàn toàn có thể đánh mất khả năng nguy hiểm này nếu như chúng không thể quan sát và ghi nhận được một số lượng các chiếc khóa công khai nhất định của hệ thống bộ tăng.

Hiện tượng phòng thủ tự nhiên này thường chỉ xảy ra khi kẻ tấn công gặp phải hạn chế về tầm nhìn và chỉ có khả năng quan sát được một phần lưu lượng dữ liệu mạng của phiên liên lạc: Các bước tăng mà chúng không quan sát được sẽ âm thầm đóng góp một lượng entropy vô cùng lớn vào chiếc khóa gốc, khiến cho kẻ tấn công hoàn toàn không có cách nào để tái tạo lại trạng thái của hệ thống.

Mặc dù tính năng che giấu này tỏ ra rất thú vị, nhưng các chuyên gia bảo mật hàng đầu luôn cảnh báo bằng các [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) phản biện rằng đây tuyệt đối không phải là một biện pháp đối phó mang tính chất đáng tin cậy để chống lại các kỹ thuật phân tích mật mã chuyên sâu, bởi vì trong thế giới thực tế, một kẻ thù cấp quốc gia thường luôn được trang bị đầy đủ các công cụ do thám để có khả năng quan sát toàn bộ lưu lượng dữ liệu mạng chảy qua các đường truyền cáp quang.

Một triết lý bảo mật không bao giờ được phép thay đổi là: Nếu có bất kỳ một điểm yếu chí mạng nào bị các nhà khoa học phát hiện ra bên trong bất kỳ một thuật toán mật mã nền tảng nào mà một phiên giao tiếp đang phụ thuộc vào, thì toàn bộ phiên liên lạc đó phải ngay lập tức bị hệ thống phần mềm hủy bỏ và thay thế bằng một phiên làm việc hoàn toàn mới sử dụng nền tảng mật mã mạnh mẽ hơn, thay vì người dùng cứ cố chấp dựa dẫm vào đặc tính che giấu thụ động mong manh này để tự trấn an bản thân.

Sự phụ thuộc vào tính hoàn hảo của đường truyền mạng để mong đợi kẻ thù bỏ lót gói tin là một canh bạc vô cùng rủi ro và thiếu tính chuyên nghiệp trong lĩnh vực thiết kế kiến trúc an toàn thông tin mạng.

## Quy trình xử lý tin nhắn không theo thứ tự và rủi ro lưu trữ khóa bị bỏ qua

Trong môi trường truyền thông mạng viễn thông thực tế, hiện tượng các gói tin nhắn có thể bị thất lạc hoặc tìm đến thiết bị của người nhận không tuân theo đúng thứ tự thời gian chuẩn là một điều xảy ra vô cùng thường xuyên do sự tác động của các yếu tố nhiễu loạn như độ trễ của cơ sở hạ tầng mạng lưới, việc các gói tin bị hỏng hóc giữa đường truyền, hay những sự cố đứt quãng kết nối mang tính chất tạm thời.

Để đương đầu với sự hỗn loạn này, thuật toán Double Ratchet đã chủ động thiết lập một cơ chế xử lý tình huống cực kỳ tường minh và bao quát toàn diện mọi kịch bản.

Mỗi một đoạn tiêu đề gắn trên tin nhắn đều được thiết kế để chứa đựng hai giá trị tham số bổ sung vô cùng quan trọng: Số thứ tự hiện tại của tin nhắn đang nằm trong chuỗi gửi hiện hành, và thông tin về độ dài tổng cộng của chuỗi dữ liệu gửi ngay trước đó. Thông qua việc đọc và giải mã giá trị độ dài chuỗi trước đó, thiết bị của người nhận sẽ có khả năng nhận biết được chính xác có bao nhiêu tin nhắn đang thuộc quyền quản lý của chuỗi cũ và có bao nhiêu tin nhắn sẽ thuộc về chuỗi mới ngay khi có một bước tăng Diffie – Hellman được hệ thống kích hoạt khởi chạy.

Cơ chế đánh dấu lộ trình thông minh này không chỉ giúp việc định tuyến các chuỗi khóa diễn ra một cách suôn sẻ mà còn ngăn chặn nguy cơ ứng dụng bị treo do không tìm thấy khóa tương ứng. Nhiều ý kiến phản biện từ cộng đồng mã nguồn mở đã đặt [câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi) về tính bảo mật của việc tiết lộ công khai các biến đếm trạng thái này trên phần tiêu đề gói tin không được mã hóa.

Họ lập luận rằng việc phơi bày số lượng tin nhắn trong mỗi chuỗi sẽ tiếp tay cho tin tặc phân tích siêu dữ liệu, từ đó ước lượng được tần suất và khối lượng giao tiếp giữa hai mục tiêu đang bị theo dõi.

Dù sự chỉ trích này là chính xác, nhưng đây là sự đánh đổi không thể tránh khỏi để duy trì khả năng đồng bộ hóa [bất đồng bộ](https://nhavan.vn/bai-viet/giao-thuc-x3dh), vốn là huyết mạch của các nền tảng nhắn tin di động hiện đại hoạt động trên các kết nối mạng di động chập chờn.

Khi thiết bị của người dùng tiếp nhận được một tin nhắn mang theo tín hiệu kích hoạt bước tăng Diffie – Hellman, phần mềm của người nhận sẽ bắt tay vào việc tính toán số lượng các tin nhắn không may bị bỏ qua ở trong chuỗi cũ bằng một công thức toán học vô cùng đơn giản: Lấy độ dài chuỗi trước đó đem trừ đi chiều dài hiện hành của chuỗi nhận, và đồng thời tính toán số lượng tin nhắn bị bỏ qua ở trong chuỗi mới thông qua giá trị tham số thứ tự tin nhắn nằm chễm chệ trên tiêu đề.

Ứng với mỗi một tin nhắn bị hệ thống liệt vào danh sách bỏ qua, phần mềm của người nhận sẽ tự động thực hiện lệnh tính toán ra chiếc khóa tin nhắn tương ứng với nó và sau đó cẩn thận lưu trữ nó vào sâu bên trong một từ điển bộ nhớ, được thiết lập hệ thống chỉ mục rõ ràng dựa trên cặp dữ liệu bao gồm chiếc khóa công khai và số thứ tự của tin nhắn.

Trong những khoảnh khắc mà một tin nhắn từng bị bỏ qua trong quá khứ cuối cùng cũng vượt qua muôn vàn [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) để đến được đích, hàm kiểm tra thử các khóa tin nhắn đã bị bỏ qua sẽ được gọi lên để tiến hành rà soát cuốn từ điển bộ nhớ này và thực hiện lệnh giải mã thông điệp bằng chiếc khóa đã được cất giữ sẵn.

Cơ chế hoạt động bền bỉ này đóng vai trò như một lời bảo đảm vàng, giúp khẳng định rằng sẽ không bao giờ có bất kỳ một tin nhắn nào bị hệ thống đánh mất vĩnh viễn chỉ vì lý do thứ tự giao hàng không diễn ra một cách tuần tự, trong khi phần mềm vẫn luôn xuất sắc duy trì được tất cả các đặc tính bảo mật tối thượng của toàn bộ giao thức.

Khối mã nguồn phụ trách việc phục hồi thứ tự gói tin này được đánh giá là một trong những thành tựu lập trình tinh xảo nhất, bởi nó kết hợp hoàn hảo giữa lý thuyết hàng đợi cấu trúc dữ liệu và các thuật toán tìm kiếm nhị phân tốc độ cao, giúp rút ngắn thời gian rà soát khóa trong từ điển xuống hàng micro giây, đảm bảo quá trình hiển thị tin nhắn tới người dùng cuối luôn diễn ra mượt mà không tì vết.

##

Mặc dù cơ chế lưu trữ các khóa tin nhắn bị bỏ qua mang lại sự tiện lợi vô cùng lớn, nhưng nó cũng đồng thời tạo ra một loạt những rủi ro an ninh mạng nghiêm trọng cần phải được xử lý một cách cực kỳ cẩn trọng trong suốt quá trình triển khai mã nguồn. Rủi ro thứ nhất và cũng là nguy cơ dễ xảy ra nhất chính là việc một kẻ gửi mang dã tâm phá hoại hoàn toàn có thể lợi dụng kẽ hở này để ép buộc thiết bị của người nhận phải lưu trữ một số lượng khổng lồ các khóa tin nhắn bị bỏ qua vào bộ nhớ bằng cách tung ra hàng loạt tin nhắn chứa số thứ tự vô cùng lớn, một thủ đoạn nhằm mục đích gây ra một cuộc tấn công từ chối dịch vụ do làm cạn kiệt hoàn toàn dung lượng lưu trữ cũng như tài nguyên tính toán của con chip.

Rủi ro thứ hai, nguy hiểm và khó lường hơn rất nhiều, liên quan đến các gói tin nhắn bị thất lạc nhưng thực chất lại bị kẻ tấn công theo dõi và ghi lại một cách bí mật trên đường truyền, cho dù những tin nhắn này không bao giờ đến được tay của người nhận. Nếu như kẻ tấn công xảo quyệt đó sau này tiếp tục thực hiện hành vi xâm nhập sâu vào thiết bị của người nhận và chiếm đoạt thành công các chiếc khóa tin nhắn bị bỏ qua đang còn được cất giữ trong từ điển bộ nhớ, chúng hoàn toàn có đủ khả năng để lôi các tin nhắn đã ghi lại trước đó ra và tiến hành giải mã toàn bộ nội dung.

Tuy nhiên, giới chuyên gia phân tích rủi ro cũng trấn an bằng một lời phản biện rằng, xác suất để rủi ro thứ hai này xảy ra trong thực tế là vô cùng nhỏ, bởi vì nó đòi hỏi sự hội tụ đồng thời của hai điều kiện vô cùng khắc nghiệt: Đó là các tin nhắn phải bị kẻ thù chặn đứng ngay trên đường truyền và ngay sau đó, thiết bị của nạn nhân cũng phải bị xâm nhập thành công.

Để chủ động đối phó với những kịch bản xấu nhất này, các ứng dụng nhắn tin thường được khuyến nghị phải thiết lập một giới hạn vô cùng nghiêm ngặt đối với số lượng khóa tin nhắn bị bỏ qua được phép lưu trữ cho mỗi một phiên liên lạc, và đồng thời phải lập trình thêm các bộ đếm thời gian chuyên dụng nhằm tự động xóa sạch các khóa tin nhắn lưu trữ tạm thời này sau một khoảng thời gian chờ hợp lý, từ đó bóp nghẹt mọi cơ hội khai thác của các tổ chức tin tặc chuyên nghiệp.

## Triển khai kỹ thuật, mã hóa tiêu đề và các thách thức an ninh mạng thực tiễn

Việc triển khai một cách chính xác và đúng chuẩn thuật toán Double Ratchet vào trong một môi trường ứng dụng thực tế hoàn toàn không phải là một công việc đơn giản chỉ dừng lại ở mức độ tuân thủ các tài liệu đặc tả của thuật toán, mà nó thực chất còn đòi hỏi các kỹ sư phần mềm phải đưa ra hàng loạt các quyết định mang tính chất kỹ thuật vô cùng quan trọng liên quan đến việc lựa chọn các nền tảng hàm mật mã sơ khai và cách thức tích hợp trơn tru với các giao thức tầng dưới.

Hơn thế nữa, các nhà phát triển còn phải liên tục ghi nhớ và áp dụng những lưu ý mang tính chất đặc thù nhằm đảm bảo an toàn tối đa cho hệ thống khi nó vận hành trong một môi trường internet đầy rẫy sự hỗn loạn và các luồng tấn công không báo trước.

Một khía cạnh triển khai vô cùng nổi bật, mang lại một bước tiến vĩ đại trong việc bảo vệ quyền [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep) của người dùng, chính là sự mở rộng của thuật toán với tính năng mã hóa toàn bộ dữ liệu tiêu đề gói tin. Tính năng mở rộng này không chỉ giúp che giấu nội dung văn bản thuần túy, mà nó còn thiết lập một tấm màn nhung đen kịt bao trùm lên toàn bộ các thông tin siêu dữ liệu kỹ thuật, khiến cho những con mắt dò xét của các hệ thống phân tích lưu lượng mạng toàn cầu hoàn toàn trở nên mù lòa trước những kết nối giao tiếp riêng tư.

Cuối cùng, những khía cạnh vô hình nhưng đầy hiểm họa liên quan đến quản trị bộ nhớ phần cứng vật lý, sự đồng bộ luồng xử lý dữ liệu và nguy cơ từ việc mã nguồn để lộ các dấu vết đặc trưng cấu trúc sẽ là những [bài kiểm tra](https://nhavan.vn/bai-viet/kiem-tra-dao-duc) sinh tử cuối cùng, quyết định xem một nền tảng phần mềm có thực sự xứng đáng mang trên mình danh hiệu bảo mật toàn diện hay không.

Bất kỳ một sự sơ suất nhỏ nào ở chặng đường cuối cùng này cũng sẽ tạo ra một lỗ hổng chí mạng, làm đổ vỡ toàn bộ công sức [xây dựng hệ thống](https://nhavan.vn/bai-viet/xay-dung-truong-ton) phòng thủ bề sâu mà các thuật toán toán học đã cất công kiến tạo.

## Các biến thể mã hóa tiêu đề và biện pháp bảo vệ siêu dữ liệu liên lạc

Phần tiêu đề của một gói tin nhắn thông thường sẽ mang theo các thông tin kỹ thuật như các chiếc khóa công khai dùng cho thuật toán và các giá trị tham số đánh dấu thứ tự. Ở một số trường hợp và bối cảnh giao tiếp đặc biệt, một yêu cầu mang tính chất sống còn được đặt ra là hệ thống bắt buộc phải tiến hành mã hóa luôn cả phần tiêu đề này để đảm bảo rằng những kẻ nghe lén chuyên nghiệp đang ẩn nấp trên mạng internet không thể nào sử dụng các [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) phân tích tự động để xác định xem một tin nhắn bất kỳ đang thuộc về một phiên liên lạc cụ thể nào hay thứ tự thực sự của những gói tin nhắn đang bay lượn trong cùng một phiên hội thoại.

Một số quan điểm phản biện cho rằng việc bảo vệ thông điệp cốt lõi là quá đủ và việc dồn thêm tài nguyên vi xử lý để mã hóa siêu dữ liệu chỉ là hành động dư thừa, làm sụt giảm tốc độ định tuyến của các trạm viễn thông trung gian. Thế nhưng, cộng đồng tình báo mạng toàn cầu đã chứng minh điều ngược lại: Việc một phần tiêu đề chứa đầy các thông số kỹ thuật bị lộ ra bên ngoài hoàn toàn có thể trở thành một vũ khí lợi hại giúp cho kẻ tấn công thực hiện thành công các kỹ thuật phân tích lưu lượng mạng nâng cao, từ đó dễ dàng suy luận ra các thông tin nhạy cảm về thói quen kết nối của mục tiêu ngay cả khi phần nội dung sâu xa của tin nhắn vẫn đang được bảo vệ hoàn toàn nghiêm ngặt.

Bằng cách lập bản đồ các luồng trao đổi tiêu đề, các cơ quan giám sát có thể vẽ nên một bức tranh toàn cảnh về mạng lưới [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) xã hội của một cá nhân, từ đó tạo ra sự uy hiếp tâm lý vô hình dù họ không hề biết hai bên đang nói gì với nhau. Việc mã hóa tiêu đề gói tin, do đó, vươn lên từ một tính năng mở rộng trở thành một yêu cầu bức thiết nhằm triệt tiêu hoàn toàn khả năng khai thác siêu dữ liệu của các hệ thống theo dõi hàng loạt trên toàn cầu.

##

Khi tính năng mã hóa tiêu đề được kích hoạt, mỗi một bên tham gia hội thoại phải chịu trách nhiệm cất giữ một chiếc khóa tiêu đề đối xứng và một chiếc khóa tiêu đề tiếp theo dùng cho cả hai hướng truyền dữ liệu gửi và nhận. Chức năng của chiếc khóa tiêu đề gửi là được mang ra để thực hiện lệnh mã hóa cho toàn bộ phần tiêu đề thuộc về chuỗi dữ liệu gửi đang hoạt động ở thời điểm hiện tại.

Ngay khi hệ thống của người nhận bắt được một gói tin nhắn đang bay tới, việc đầu tiên và quan trọng nhất mà hệ thống phần mềm phải tự động thực hiện là tìm cách liên kết chặt chẽ gói tin nhắn xa lạ này với một phiên làm việc chính xác của thuật toán Double Ratchet đang tồn tại trên máy, bởi lẽ một thiết bị di động thường phải quản lý song song rất nhiều phiên làm việc riêng biệt với nhiều đối tác liên lạc khác nhau trong cùng một khoảng thời gian.

Cách thức chính xác để thực hiện việc liên kết nhận diện phức tạp này thường nằm ngoài phạm vi cốt lõi của các bài viết đặc tả kỹ thuật thuật toán, tuy nhiên, thiết kế của các [giao thức bảo mật](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) tiên tiến đã cung cấp cho cộng đồng lập trình viên một số những ý tưởng định tuyến luồng dữ liệu vô cùng đột phá và đáng học hỏi.

Ngay sau khi quá trình liên kết gói tin nhắn với một phiên làm việc hoàn tất thành công, phần mềm trên thiết bị của người nhận sẽ bắt đầu những nỗ lực đầu tiên để giải mã phần tiêu đề bằng cách sử dụng chiếc khóa tiêu đề nhận, kết hợp cùng chiếc khóa tiêu đề tiếp theo của chính phiên làm việc đó và tận dụng bất kỳ một chiếc khóa tiêu đề dự phòng nào mang tính chất tương ứng với các nhóm tin nhắn đã vô tình bị hệ thống bỏ qua trước đó.

Quá trình cố gắng giải mã đa tầng này là một bài toán tìm kiếm và ghép nối chìa khóa vô cùng phức tạp, đòi hỏi hệ thống phải duy trì một cơ sở dữ liệu khóa tĩnh tại bộ nhớ đệm, đảm bảo tốc độ tra cứu diễn ra mượt mà mà không làm tăng độ trễ mạng tổng thể của các thao tác hồi đáp thông tin.

##

Nếu nỗ lực giải mã trả về kết quả thành công rực rỡ khi sử dụng chiếc khóa tiêu đề tiếp theo, điều đó đóng vai trò như một tín hiệu đèn xanh kỹ thuật báo hiệu cho người nhận biết rằng phần mềm của cô ấy bắt buộc phải ngay lập tức tiến hành thực thi một bước tính toán của bộ tăng Diffie – Hellman. Ngay trong thời gian diễn ra bước tính toán của bộ tăng này, các chiếc khóa tiêu đề tiếp theo sẽ được hệ thống phần mềm thăng cấp để trở thành những chiếc khóa tiêu đề chính thức hiện tại, và đồng thời hệ thống cũng sẽ tự động sản sinh ra những chiếc khóa tiêu đề tiếp theo mới tinh từ nguồn dữ liệu đầu ra bổ sung được trích xuất từ hàm dẫn xuất khóa gốc.

Các hàm mật mã bổ sung được yêu cầu triển khai một cách bắt buộc nhằm phục vụ riêng cho tính năng mã hóa tiêu đề luôn đòi hỏi sự chính xác tuyệt đối, với một nguyên tắc bất di bất dịch là giá trị trạng thái truyền vào lược đồ [mã hóa xác thực](https://nhavan.vn/bai-viet/thuat-toan-aead) phải là một chuỗi giá trị không bao giờ được phép lặp lại, hoặc chí ít nó cũng phải là một giá trị mang tính ngẫu nhiên hoàn toàn không thể lặp lại và được chọn lọc kỹ càng từ một nguồn dữ liệu có chứa ít nhất 128 bit entropy an toàn.

Những luận điểm phản biện thường xuyên nhắm vào việc các chuỗi dữ liệu đầu vào ngẫu nhiên trên các thiết bị di động cấp thấp không thực sự đạt được độ hỗn loạn 128 bit như mong muốn, tạo ra một kẽ hở cho các thuật toán phân tích va chạm giá trị băm.

Để lấp đầy khoảng trống kỹ thuật này, các kỹ sư phần mềm phải dày công thiết kế thêm các khối thu thập entropy ngẫu nhiên từ các cảm biến vật lý của thiết bị như gia tốc kế, con quay hồi chuyển hay thiết bị thu âm, để bổ sung thêm [tính ngẫu nhiên](https://nhavan.vn/bai-viet/su-kien-ngau-nhien) vô giá trị toán học vào trong các bộ sinh số ngẫu nhiên giả của hệ điều hành, từ đó đập tan mọi ý đồ bẻ khóa mã hóa tiêu đề gói tin thông qua việc lợi dụng các lỗ hổng dự đoán giá trị ngẫu nhiên.

## Các lưu ý thiết yếu trong việc quản trị trạng thái và xóa dữ liệu an toàn

Trong thế giới của các ứng dụng nhắn tin bảo mật hoạt động liên tục với cường độ cao, một vấn đề cực kỳ nhức nhối được đặt lên bàn nghị sự của các kiến trúc sư là bài toán về an toàn luồng xử lý; nơi mà trong thực tế, rất nhiều các luồng tiến trình chạy ngầm có thể sẽ đồng loạt cố gắng gửi đi hoặc thu nhận về các thông điệp cùng một lúc, dẫn đến hiện tượng tranh chấp tài nguyên bộ nhớ khi chúng cùng lúc ra lệnh đọc và ghi đè lên đối tượng trạng thái.

Để đảm bảo sự toàn vẹn của dữ liệu, mọi thao tác truy xuất hay chỉnh sửa trên đối tượng trạng thái bắt buộc phải được hệ thống bảo vệ một cách nghiêm ngặt bằng cơ chế khóa trạng thái hoặc các giải pháp lập trình tương đương nhằm duy trì tính nhất quán tuyệt đối cho luồng tính toán.

Giới học thuật phân tích mã nguồn khẳng định rằng, một bước tính toán tăng khóa không hoàn chỉnh diễn ra do bị ngắt quãng giữa chừng bởi một tiến trình hệ thống khác hoàn toàn có thể đẩy toàn bộ đối tượng trạng thái vào một cái bẫy không nhất quán vĩnh viễn không bao giờ có thể tự phục hồi được. Khi một biến trạng thái bị sai lệch dù chỉ là một bit nhị phân, toàn bộ chuỗi thuật toán mã hóa đối xứng phía sau sẽ sinh ra những chiếc khóa vô dụng, biến toàn bộ lịch sử tin nhắn tiếp theo thành một mớ ký tự vô nghĩa không thể cứu vãn.

Những tiếng nói phản biện chỉ trích rằng việc lạm dụng quá nhiều các ổ khóa bộ nhớ sẽ gây ra hiện tượng [thắt cổ chai](https://nhavan.vn/bai-viet/ty-suat-nu-gioi) hiệu suất nghiêm trọng trên các vi xử lý đa nhân hiện đại, làm sụt giảm tốc độ phản hồi của giao diện ứng dụng. Giải pháp hòa hoãn cho cuộc chiến này chính là áp dụng các kiến trúc lập trình bất đồng bộ kết hợp với hàng đợi sự kiện tuần tự một luồng, nơi tất cả các thay đổi trạng thái mật mã học đều được xử lý xếp hàng theo thứ tự thời gian nghiêm ngặt, chấm dứt hoàn toàn hiện tượng tranh đoạt vùng nhớ mà vẫn duy trì được độ phản hồi cực nhanh cho trải nghiệm người dùng cuối.

##

Bên cạnh sự đồng bộ của bộ nhớ tạm, bài toán về lưu trữ bền vững cũng là một thử thách sống còn: Đối tượng trạng thái của hệ thống bắt buộc phải được ghi đè an toàn xuống ổ đĩa cứng hoặc các phương tiện lưu trữ bền vững ngay sau mỗi lần có một sự thay đổi nhỏ xảy ra, và hành động này phải hoàn tất trước khi phần mềm chính thức chấp nhận xác nhận rằng tin nhắn đã được giải mã thành công.

Nếu một sự cố sập nguồn đột ngột ập đến, làm ứng dụng bị tắt ngang ngay sau khi nó vừa mới kịp cập nhật trạng thái mới bên trong bộ nhớ tạm nhưng lại chưa kịp ra lệnh ghi chúng xuống ổ cứng bền vững, thì toàn bộ trạng thái trong bộ nhớ tạm sẽ bị bốc hơi vĩnh viễn, dẫn đến hệ quả là người dùng sẽ hoàn toàn bất lực trong việc giải mã các gói tin nhắn tiếp theo khi khởi động lại ứng dụng.

Nhằm ngăn chặn triệt để thảm họa dữ liệu này, việc triển khai phần mềm nên ưu tiên sử dụng triệt để cơ chế ghi nguyên tử bằng cách ra lệnh ghi toàn bộ dữ liệu vào một tệp tin tạm thời và sau đó nhanh chóng hoán đổi để thay thế tệp tin cấu hình cũ, một thao tác giúp đảm bảo rằng sẽ không bao giờ có một trạng thái dữ liệu nào bị chắp vá không nhất quán trên mặt đĩa.

Các chuyên gia hệ thống tập tin đã nhiều lần đưa ra phản biện rằng trên thực tế, các thuật toán ghi nguyên tử vẫn có xác suất [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung) nhất định nếu bản thân ổ cứng vật lý bị lỗi vi mạch điều khiển hoặc hệ thống tập tin bị hỏng bảng phân bổ.

Dẫu biết rủi ro về phần cứng vật lý là không thể tránh khỏi, nhưng việc sử dụng cơ chế ghi nguyên tử kết hợp với cơ sở dữ liệu có tính năng phục hồi nhật ký ghi chép là những giới hạn cuối cùng mà phần mềm có thể làm để bảo vệ những khối trạng thái sinh tử này khỏi bị đứt gãy do tác động của dòng điện.

image: https://nhavan.org/anh/van/mat-ma-hoc-29.jpg

Một vấn đề gây đau đầu khác dành cho giới lập trình viên bảo mật chính là nhiệm vụ xóa an toàn khóa điện tử: Ngay sau khi một chiếc khóa tin nhắn hay một chiếc khóa chuỗi đã hoàn thành xong sứ mệnh của mình và không còn cần thiết cho bất kỳ tính toán nào nữa, nó bắt buộc phải được hệ thống ra lệnh xóa sạch hoàn toàn khỏi các phân vùng bộ nhớ vật lý, thay vì chỉ đơn thuần là được hệ điều hành giải phóng lại cho không gian chung như các loại dữ liệu thông thường.

Trong môi trường hoạt động của nhiều ngôn ngữ lập trình cấp cao và các nền tảng hệ điều hành hiện đại, các khối dữ liệu dù đã được cấp lệnh giải phóng nhưng nếu chưa bị một dữ liệu khác ghi đè lên thì nó vẫn hoàn toàn có thể bị kẻ thù trích xuất và đọc ngược lại từ vùng nhớ nếu chúng có được đặc quyền truy cập hệ thống ở mức độ thấp.

Để đối phó với thực trạng này, các thư viện mã nguồn mở chuyên dụng về mật mã học thường được thiết kế để cung cấp sẵn các hàm xóa bộ nhớ an toàn chuyên biệt nhằm xử lý triệt để các trường hợp tồn đọng dữ liệu nhạy cảm này.

Việc khôi phục lại các chuỗi dữ liệu đã bị xóa hờ từ các vùng nhớ đệm bằng những công cụ đọc dữ liệu lạnh hay các cuộc tấn công quét vùng nhớ đã giải phóng là một mối đe dọa thường trực đối với bất kỳ ứng dụng nào dám xưng danh là bảo mật. Các học giả phản biện trong lĩnh vực điện toán thường tranh luận rằng việc bắt hệ điều hành liên tục ghi đè số không lên hàng loạt các dải vùng nhớ sẽ làm tăng tần suất hao mòn vật lý cho các thanh RAM tĩnh và làm giảm tuổi thọ của ổ cứng.

Mặc dù luận điểm này có cơ sở khoa học, nhưng trong lăng kính của những người thiết kế hệ thống bảo mật cấp độ cao, tuổi thọ phần cứng là một cái giá quá rẻ mạt so với sinh mạng chính trị và tính mạng [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) nếu những thông điệp bí mật quốc gia bị rò rỉ. Thao tác xóa an toàn bộ nhớ không hề được liệt kê như một yêu cầu bắt buộc bên trong các tài liệu đặc tả toán học của thuật toán, nhưng trong thế giới lập trình phần mềm thực tiễn, nó là một điều kiện mang tính chất thiết yếu và không thể thiếu để một nền tảng có thể tự hào tuyên bố rằng mình thực sự cung cấp được tính chất bảo mật chuyển tiếp theo đúng nghĩa đen vĩ đại nhất của nó.

## Nguy cơ nhận dạng dấu vết triển khai và khuyến nghị thiết lập thuật toán

Nếu toàn bộ cấu trúc kiến trúc của giao thức này được quyết định sử dụng trong một môi trường kết nối mạng ẩn chứa nhiều thực thể ẩn danh, một nguyên tắc tối thượng cần phải được duy trì là các kỹ sư phải đảm bảo rằng tất cả các phiên bản triển khai phần mềm đều phải hoạt động theo một cách thức hoàn toàn giống hệt nhau trong mọi trường hợp và mọi bối cảnh, nhằm mục đích tránh việc vô tình để lộ ra các thông tin nhận dạng đặc trưng thông qua các hành vi mà thế giới bên ngoài có thể dễ dàng đo lường và quan sát được.

Cụ thể hơn vào vấn đề kỹ thuật, nếu có hai bộ mã nguồn triển khai khác nhau nhưng lại quyết định xử lý các tình huống ngoại lệ phát sinh theo những phương thức hoàn toàn khác biệt với nhau, ví dụ điển hình như một bộ mã nguồn quyết định cho phép phần mềm giữ lại tối đa 500 chiếc khóa bị bỏ qua trong bộ nhớ, trong khi bộ mã nguồn của nhóm đối thủ lại chỉ cho phép giữ lại khoảng 200 khóa, thì một kẻ thù nguy hiểm mang vai trò quan sát viên hoàn toàn có thể dựa vào sự chênh lệch này để dễ dàng phân biệt đặc điểm của hai loại thiết bị khách hàng chỉ thông qua việc giám sát cách thức mà chúng phản ứng lại với các kịch bản thả tin nhắn rác vô cùng đặc biệt.

Sự sơ hở trong tư duy thiết kế này đã vô tình tạo ra một dạng lỗ hổng bảo mật phi [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha), nơi siêu dữ liệu về hành vi ứng dụng lại chính là chiếc la bàn chỉ điểm danh tính của tổ chức đứng sau phần mềm đó. Các nhà nghiên cứu bảo mật mạng theo trường phái tự do đã kịch liệt phản biện rằng, việc ép buộc mọi mã nguồn mở phải tuân thủ một khuôn mẫu cứng nhắc sẽ triệt tiêu đi tính sáng tạo và khả năng tối ưu hóa của cộng đồng lập trình viên độc lập.

Tuy nhiên, trong không gian ẩn danh khắc nghiệt, sự khác biệt đồng nghĩa với [cái chết](https://nhavan.vn/bai-viet/quan-cafe-hu-vo), và sự đồng nhất rập khuôn chính là tấm áo tàng hình duy nhất giúp che giấu hàng vạn người dùng dưới cùng một lớp vỏ bọc kỹ thuật số không thể bị nhận diện.

Khi Mỹ Anh và Đan Nguyên đã đồng ý về SK, khóa công khai Ratchet của Đan Nguyên và các giá trị bổ sung này, Mỹ Anh gọi `RatchetInitMỹAnhHE` và Đan Nguyên gọi `RatchetInitĐanNguyênHE`:

##

Def RatchetInitMỹAnhHE(state, SK, DanNguyen_dh_public_key, shared_hka, shared_nhkb):

## State. NHKr = sharednhkb

Def RatchetInitĐanNguyênHE(state, SK, DanNguyen_dh_key_pair, shared_hka, shared_nhkb):

##

Hàm RatchetEncryptHE() được gọi để mã hóa tin nhắn với mã hóa tiêu đề:

##

Hàm RatchetDecryptHE() được gọi để giải mã tin nhắn với mã hóa tiêu đề:

## State. DHRr = header.dh

State. RK, state. CKr, state. NHKr = KDF_RK_HE(state. RK, DH(state. DHRs, state. DHRr))

## State. DHRs = GENERATEDH()

State. RK, state. CKs, state. NHKs = KDF_RK_HE(state. RK, DH(state. DHRs, state. DHRr))

##

Ở bối cảnh đặt ưu tiên ẩn danh lên hàng đầu, mọi phiên bản triển khai thực tế trên thị trường đều được các tổ chức tiêu chuẩn hóa khuyến nghị mạnh mẽ phải tuân thủ một cách chính xác tới từng dấu phẩy các tài liệu đặc tả thuật toán, bắt buộc sử dụng chung một cấu hình giới hạn giống hệt nhau về số lượng khóa tin nhắn bị hệ thống bỏ qua được phép lưu trữ ở bộ nhớ, và phải nhất trí áp dụng chung một chính sách quy định về việc xóa các khóa tin nhắn bị bỏ qua giống hệt nhau cho mọi nền tảng hệ điều hành.

Chính sách quy định về việc tiêu hủy khóa này nên được lập trình dựa trên việc đếm số lượng các sự kiện mang tính chất xác định có thật trong vòng đời kết nối, chẳng hạn như đếm số lượng tin nhắn thực tế đã được tiếp nhận, thay vì dựa dẫm vào các cột mốc đo lường bằng thời gian thực vật lý. Lý do đằng sau quyết định cứng rắn này là bởi vì đồng hồ đếm ngược của các thiết bị phần cứng hoàn toàn có thể bị biến thành một nguồn dữ liệu bóc trần dấu vết nhận dạng khổng lồ khác nếu như các thiết bị của người dùng đang được cấu hình ở những múi giờ địa lý khác nhau hoặc sở hữu những tốc độ dao động của tinh thể thạch anh phần cứng hoàn toàn khác biệt.

Những luận điểm phản biện vô cùng xác đáng từ các chuyên gia phần cứng cho thấy rằng, độ trôi của đồng hồ thời gian thực trên các điện thoại thông minh có thể tạo ra những sai số lên đến vài mili giây mỗi giờ, và chính những độ trễ vi mô này, khi được đối chiếu thông qua mạng internet toàn cầu, sẽ trở thành những mã vạch đặc trưng tố cáo vị trí và chủng loại vi xử lý của nạn nhân.

Bằng cách vứt bỏ hoàn toàn khái niệm thời gian ra khỏi thuật toán dọn dẹp rác, và chỉ tin tưởng vào số đếm sự kiện toán học thuần túy, giao thức đã khéo léo bít lại một trong những lỗ hổng lấy cắp siêu dữ liệu tinh vi nhất mà giới tình báo không gian mạng từng phát minh ra.

image: https://nhavan.org/anh/van/mat-ma-hoc-30.jpg

Nhằm mục đích đạt được trạng thái hoạt động hoàn hảo và an toàn tuyệt đối, hệ thống có một danh sách các thuật toán mật mã nền tảng được khuyến nghị triển khai: Quá trình tạo một cặp khóa mới nên được thiết lập dựa trên kiến trúc của hệ thống đường cong sinh học tiên tiến 25519 hoặc đường cong 448, đồng thời hàm tính toán Diffie – Hellman cũng được khuyến nghị sử dụng luôn dữ liệu đầu ra từ hàm của hai hệ thống đường cong chuyên biệt này.

Việc kết hợp sử dụng hàm dẫn xuất khóa dựa trên băm cùng với thuật toán băm an toàn 256 bit hoặc 512 bit được coi là một sự lựa chọn tuyệt vời nhằm mục đích thiết lập và triển khai cho cơ chế hàm dẫn xuất khóa gốc.

Thêm vào đó, ở tầng mã hóa văn bản thô, thuật toán mã hóa được khuyến nghị là nên thiết lập và triển khai phối hợp cùng với một sơ đồ mã hóa xác thực tích hợp dữ liệu liên quan chuyên biệt dựa trên nền tảng kết hợp của chế độ khối chuỗi mật mã cùng với thuật toán băm xác thực thông điệp, bởi lẽ những sơ đồ mã hóa cao cấp này sẽ cung cấp một số lượng các lớp giáp chống [lạm dụng](https://nhavan.vn/bai-viet/nghia-vu-cha-me) vô cùng cần thiết để ứng phó với trường hợp một chiếc khóa không may bị hệ thống phần mềm vô tình sử dụng đi sử dụng lại nhiều lần.

Nhiều nhà nghiên cứu mật mã học hiện đại đã không ngừng đưa ra những lời phản biện chỉ trích việc giao thức vẫn tiếp tục gắn bó với chế độ mã hóa khối chuỗi mật mã vốn đã bị xem là lỗi thời so với các thuật toán mã hóa dòng tốc độ cao. Thế nhưng, sự bảo thủ này lại là một quyết định mang [tính chiến lược](https://nhavan.vn/bai-viet/khoi-phuc-tu-duy) mang tầm nhìn xa trông rộng; bởi vì độ ổn định vững như bàn thạch và khả năng chống chịu cực tốt trước các lỗi tái sử dụng giá trị dùng một lần của sự kết hợp khối chuỗi và băm xác thực là thứ mà các thuật toán dòng hiện đại không thể nào đảm bảo được 100% trong điều kiện thiết bị di động liên tục mất điện và sập nguồn.

Quyết định lựa chọn hệ thống hàm nền tảng này là một minh chứng hoàn hảo cho sự khôn ngoan của những người thiết kế an ninh mạng: Luôn ưu tiên sự bền bỉ của lớp khiên trước mọi cuộc [khủng hoảng](https://nhavan.vn/bai-viet/khoi-phuc-duc-hanh) hơn là theo đuổi những thứ tốc độ viển vông.

## Tầm quan trọng của thuật toán Double Ratchet trong hệ sinh thái an toàn thông tin

Có thể khẳng định một cách đầy tự hào rằng, thuật toán Double Ratchet thực sự là một trong những thành tựu thiết kế giao thức mạng mang tính biểu tượng và nổi bật nhất trong toàn bộ chiều dài lịch sử của ngành mật mã học ứng dụng thuộc về thập niên 2010. Sự vĩ đại của nó bắt nguồn từ việc kết hợp một cách vô cùng tài tình và hoàn hảo hai cơ chế tăng khóa bổ sung sức mạnh trực tiếp cho nhau: Trong khi bộ tăng khóa đối xứng tận tụy cung cấp một khả năng bảo mật chuyển tiếp với tốc độ xử lý siêu nhanh và mang lại hiệu quả cực cao ở giữa những khoảng thời gian trống của các bước tính toán Diffie – Hellman, thì ở ngay phía sau, bộ tăng Diffie – Hellman lại hùng dũng cung cấp một năng lực phục hồi thần kỳ cho hệ thống sau những cơn bão xâm phạm và đảm nhiệm việc làm mới liên tục lượng entropy hỗn loạn theo từng vòng quay trao đổi dữ liệu.

Sự hòa quyện đỉnh cao này đã giúp hệ thống đạt được đồng thời cả hai thuộc tính bảo mật vĩ đại nhất là bảo mật quá khứ và bảo mật tương lai gói gọn bên trong một cơ chế toán học thống nhất và hoàn mỹ. Lịch sử của ngành khoa học máy tính đã chứng minh rõ ràng rằng, hoàn toàn không có bất kỳ một giao thức truyền thông nào ra đời trước thuật toán Double Ratchet có đủ bản lĩnh để cung cấp cho người dùng trọn vẹn cả hai tính chất an ninh tuyệt đỉnh này một cách có hiệu quả và sở hữu khả năng được triển khai một cách thực tiễn trên quy mô toàn cầu như vậy.

Việc mổ xẻ và thấu hiểu một cách trọn vẹn thuật toán Double Ratchet cũng đồng nghĩa với việc chúng ta có thể thấu hiểu được nguyên lý sâu xa giải thích tại sao mỗi một tin nhắn riêng biệt trên các nền tảng hội thoại bảo mật lại được nâng niu bảo vệ bởi một chiếc khóa riêng của nó, tại sao một cuộc tấn công xâm phạm phần cứng chiếm quyền điều khiển một thiết bị di động lại hoàn toàn bất lực trong việc tiết lộ nội dung của các luồng tin nhắn đã bị chủ nhân xóa đi trong dĩ vãng, và trên hết là tại sao hệ thống máy tính lại có thể tự mình tạo ra một phép màu phục hồi nguyên vẹn về trạng thái an toàn bảo mật ngay sau khi cuộc xâm phạm tàn khốc của kẻ thù vừa mới chính thức chấm dứt.

image: https://nhavan.org/anh/van/mat-ma-hoc-27.jpg