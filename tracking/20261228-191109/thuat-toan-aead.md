---
pubDatetime: 2021-07-23T10:10:00Z
title: AEAD và mật mã xác thực dữ liệu liên kết trong giao thức hiện đại
description: AEAD là lớp mã hóa hiện đại kết hợp đồng thời tính bí mật và tính toàn vẹn trong một thao tác duy nhất, loại bỏ các lỗ hổng kinh điển xuất hiện khi mã hóa và xác thực được xây dựng riêng biệt rồi ghép lại.
image: https://nhavan.org/anh/van/mat-ma-hoc-31.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - aead
  - mat ma xa thuc
  - du lieu lien ket
  - giao thuc bao mat
  - bao mat hien dai
  - authenticated encryption
  - ma hoa xac thuc
  - aes gcm
  - chacha20 poly1305
  - ind cpa
  - int ctxt
  - associated data
  - authentication tag
  - nonce
  - padding oracle
  - double ratchet
  - forward secrecy
  - post quantum
  - ma hoa doi xung
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_AEAD là lớp mã hóa hiện đại kết hợp đồng thời tính bí mật và tính toàn vẹn trong một thao tác duy nhất, loại bỏ các lỗ hổng kinh điển xuất hiện khi mã hóa và xác thực được xây dựng riêng biệt rồi ghép lại._

## Giới thiệu về mô hình mã hóa xác thực với dữ liệu liên kết

Trong hệ sinh thái phức tạp của các giao thức truyền thông bảo mật hiện đại, hệ thống [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) xác thực với dữ liệu liên kết (Authenticated Encryption with Associated Data) đóng vai trò như một thành lũy cuối cùng, chịu trách nhiệm trực tiếp bảo vệ nội dung thông điệp khi truyền tải qua không gian mạng bất trắc.

Trong kiến trúc tổng thể của giao thức Signal, sau khi quy trình thỏa thuận khóa sơ bộ thiết lập [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) khóa phiên hoạt động, và sau khi hệ thống bánh răng kép tiến hành dẫn xuất ra các khóa tin nhắn riêng biệt cho từng gói dữ liệu đơn lẻ, chính hệ thống mã hóa xác thực với dữ liệu liên kết này là thành phần trực tiếp đảm nhận nhiệm vụ mã hóa nội dung văn bản.

Chức năng cốt lõi của nó là thiết lập một cơ chế kiểm soát nghiêm ngặt, đảm bảo một cách tuyệt đối rằng bất kỳ một sự can thiệp hay thay đổi vật lý nào đối với cấu trúc của bản mã – dù mức độ sai lệch chỉ là một bit [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) duy nhất – cũng sẽ ngay lập tức bị hệ thống nhận diện, phơi bày và từ chối xử lý trong quá trình giải mã.

Thuật ngữ [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) này phản ánh một bản chất kép vô cùng tinh vi: Khía cạnh mã hóa đảm bảo tính bí mật tuyệt đối khiến nội dung thông điệp vĩnh viễn không thể bị đọc hiểu nếu thiếu đi khóa tư nhân hợp lệ; trong khi đó, khía cạnh xác thực thiết lập tính toàn vẹn và chứng minh nguồn gốc rõ ràng, đảm bảo rằng mọi nỗ lực giả mạo hay xáo trộn bản mã từ các thế lực trung gian đều bị phát hiện.

Thành phần dữ liệu liên kết trong hệ thống này mang đến một lớp bảo vệ bổ sung mang [tính chiến lược](https://nhavan.vn/bai-viet/khoi-phuc-tu-duy), cho phép hệ thống tiến hành xác thực tính toàn vẹn cho các khối thông tin bắt buộc phải được truyền tải dưới dạng văn bản rõ cùng với bản mã chính – tiêu biểu như các tiêu đề gói tin viễn thông hay các siêu dữ liệu điều phối giao thức – nhằm đảm bảo rằng chúng không bao giờ bị chỉnh sửa trái phép dù không hề được che giấu bởi các thuật toán mã hóa.

Trong bối cảnh vận hành của hệ thống bánh răng kép, thành phần dữ liệu liên kết này chính là tiêu đề của tin nhắn, nơi chứa đựng [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) của hệ thống bánh răng và số thứ tự đồng bộ – những thông tin mang tính chất định tuyến bắt buộc phải được truyền tải dưới dạng bản rõ để thiết bị của người nhận có thể xác định chính xác phương thức giải mã, nhưng đồng thời lại phải được bảo vệ bằng các thuật toán xác thực mạnh mẽ để ngăn chặn kẻ tấn công tự ý can thiệp và sửa đổi lộ trình.

Quay ngược dòng [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu), trước khi mô hình mã hóa xác thực với dữ liệu liên kết được giới học thuật chuẩn hóa và đưa vào ứng dụng rộng rãi vào đầu những năm hai ngàn, phần lớn các kỹ sư thiết kế mạng thường áp dụng một phương pháp tiếp cận khá ngây thơ: Họ xây dựng chức năng mã hóa và chức năng xác thực như hai khối thành phần hoàn toàn độc lập, sau đó cố gắng ghép nối chúng lại với nhau theo những trình tự tùy ý. Thực tiễn kỹ thuật lỏng lẻo đó đã vô tình tạo ra vô số các lỗ hổng an ninh mạng mang tính thảm họa, và hệ thống mã hóa xác thực với dữ liệu liên kết ra đời như một giải pháp cứu cánh toàn diện, cung cấp một giao diện lập trình duy nhất đã trải qua quá trình phân tích hình thức nghiêm ngặt, đảm bảo cung cấp đồng thời cả hai thuộc tính an toàn trong cùng một thao tác toán học và tuân thủ một trình tự mật mã học chuẩn xác tuyệt đối.

## Nền tảng lý thuyết và những giới hạn của các phương pháp mã hóa truyền thống

Để có thể [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) một cách sâu sắc lý do tại sao hệ thống mã hóa xác thực với dữ liệu liên kết lại được thiết kế theo một cấu trúc chặt chẽ như hiện tại, cũng như nhận thức được tại sao các giải pháp mật mã học đơn giản hơn lại trở nên lỗi thời và không còn đủ khả năng đối phó với các tin tặc hiện đại, các nhà nghiên cứu cần phải bóc tách và phân tích kỹ lưỡng ba trụ cột lý thuyết nền tảng.

Trụ cột thứ nhất tập trung vào việc giải phẫu bài toán mã hóa xác thực [nguyên thủy](https://nhavan.vn/bai-viet/tien-hoa-don-bao) và nhìn nhận lại những điểm yếu mang tính lịch sử của các phương pháp tiếp cận ngây thơ trong quá khứ.

Trụ cột thứ hai đi sâu vào việc định nghĩa và chứng minh tính vững chắc của mô hình bảo mật không thể phân biệt và tính toàn vẹn của bản mã, qua đó phác họa rõ nét những giới hạn an toàn mà một hệ thống mật mã học hiện đại cần phải đạt được. Trụ cột thứ ba tập trung làm rõ vai trò chiến lược của các khối dữ liệu liên kết trong bức tranh tổng thể về một kiến trúc an ninh mạng phòng thủ theo chiều sâu.

Việc nắm vững những kiến thức cơ sở này sẽ tạo ra một lăng kính phân tích sắc bén, giúp chúng ta đánh giá đúng đắn giá trị của những bước tiến công nghệ mà hệ thống mã hóa xác thực mang lại.

Đoạn dẫn nhập này mở ra một lộ trình [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu) chi tiết, nơi những khái niệm trừu tượng sẽ được cụ thể hóa thông qua việc mổ xẻ các mô hình tấn công kinh điển đã từng làm chao đảo thế giới công nghệ.

### Bài toán mã hóa xác thực và sự sụp đổ của các mô hình phân tách

Trong lịch sử phát triển của ngành mật mã học, các thuật toán mã hóa đối xứng thông thường – tiêu biểu như chuẩn mã hóa Advanced Encryption Standard khi được vận hành trong các chế độ liên kết khối bản mã hay chế độ đếm tuần tự – vốn dĩ chỉ được thiết kế để hoàn thành một nhiệm vụ duy nhất: Đảm bảo tính bí mật của dữ liệu, khiến cho những kẻ không nắm giữ khóa giải mã hợp lệ hoàn toàn bất lực trong việc đọc hiểu nội dung của thông điệp.

Tuy nhiên, một lỗ hổng mang tính nhận thức vô cùng nghiêm trọng đã tồn tại trong suốt nhiều thập kỷ: Việc chỉ sử dụng mã hóa đơn thuần hoàn toàn không cung cấp bất kỳ một sự bảo đảm nào về mặt tính toàn vẹn của dữ liệu hay tính xác thực về mặt nguồn gốc của gói tin.

Điều này dẫn đến một kịch bản vô cùng nguy hiểm: Một kẻ tấn công trên không gian mạng, dù hoàn toàn không biết khóa bí mật là gì, vẫn có khả năng tự do can thiệp, xáo trộn và sửa đổi cấu trúc của bản mã theo những tính toán có chủ đích; và thảm họa thực sự xảy ra khi thiết bị của người nhận tiến hành giải mã khối dữ liệu hỗn độn đó, họ sẽ thu nhận được một thông điệp đã bị giả mạo hoặc phá hoại hoàn toàn mà không hề nhận được bất kỳ một cảnh báo an ninh nào từ hệ thống.

Lỗ hổng cấu trúc này đã chứng minh rằng việc che giấu thông tin khỏi những ánh mắt [tò mò](https://nhavan.vn/bai-viet/hoc-tap-hieu-qua) là chưa đủ, hệ thống mạng cần một cơ chế mạnh mẽ hơn để chứng minh rằng khối dữ liệu đang được xử lý thực sự nguyên vẹn và xuất phát từ đúng nguồn cội hợp pháp của nó.

image: https://nhavan.org/anh/van/mat-ma-hoc-31.jpg

Một minh chứng lịch sử kinh điển và tàn khốc nhất cho hệ quả của việc sử dụng mã hóa thiếu đi lớp xác thực tích hợp chính là kỹ thuật khai thác lỗ hổng dự đoán phần đệm. Trong hệ thống mã hóa Advanced Encryption Standard hoạt động ở chế độ liên kết khối bản mã đi kèm với chuẩn đệm PKCS số bảy, các máy chủ nhận dữ liệu thường tiến hành giải mã bản mã trước, và nếu có lỗi xảy ra, chúng sẽ ngây thơ trả về cho người gửi hai thông báo lỗi hoàn toàn khác biệt: Một thông báo dành cho trường hợp cấu trúc phần đệm không hợp lệ, và một thông báo khác dành cho trường hợp lỗi xử lý nội dung văn bản.

Sự khác biệt trong phản hồi tưởng chừng như vô cùng nhỏ bé và vô hại này lại vô tình biến hệ thống máy chủ trở thành một cỗ máy dự đoán giải mã: Kẻ tấn công chỉ việc liên tục gửi đi hàng triệu bản mã đã được chúng vi chỉnh sửa đổi, sau đó bình tĩnh quan sát các loại thông báo lỗi trả về để áp dụng toán học thống kê nhằm suy ngược ra giá trị của từng byte dữ liệu trong bản rõ, hoàn thành cuộc tấn công đánh cắp dữ liệu một cách ngoạn mục mà hoàn toàn không cần phải bẻ gãy hay nắm giữ khóa bí mật.

Cuộc tấn công tinh vi này được [nhà toán học](https://nhavan.vn/bai-viet/triet-hoc-toan-hoc) Serge Vaudenay (1968) chính thức khám phá và công bố vào năm hai ngàn lẻ hai, và sau đó đã được các nhóm tin tặc chứng minh là có khả năng áp dụng phá hoại thực tế trên hàng loạt các giao thức trụ cột của internet, bao gồm cả tiêu chuẩn Bảo mật tầng giao vận phiên bản một chấm không và các nền tảng máy chủ ứng dụng web phổ biến.

Căn nguyên sâu xa của thảm họa an ninh này hoàn toàn không phải do bản thân thuật toán Advanced Encryption Standard yếu kém về mặt nền tảng mật mã, mà nó xuất phát từ một sai lầm chết người trong kiến trúc hệ thống: Việc cho phép hệ thống tiến hành giải mã dữ liệu trước khi thực hiện các bước xác thực tính toàn vẹn đã tạo ra một khe hở để kẻ tấn công khai thác các phản hồi trạng thái từ quá trình xử lý phần đệm.

Một ví dụ khác minh họa cho sự mỏng manh của các phương pháp mã hóa thuần túy là cuộc tấn công lật bit nhắm vào chế độ đếm tuần tự. Trong chế độ hoạt động này, bản mã được hệ thống kiến tạo thông qua một phép toán loại trừ logic (XOR) cực kỳ đơn giản giữa văn bản gốc và một luồng khóa mật mã động.

Nếu một kẻ tấn công tình cờ biết được hoặc có khả năng suy đoán chính xác rằng một byte dữ liệu ở vị trí cụ thể bên trong bản rõ mang một giá trị [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) như khoảng trắng hay ký tự rỗng, chúng hoàn toàn có đủ năng lực toán học để đảo ngược các bit tương ứng trực tiếp ngay trên bản mã truyền tải; hành động can thiệp này sẽ cưỡng bức byte dữ liệu đó biến đổi thành bất kỳ một giá trị mục tiêu nào theo đúng ý đồ của tin tặc sau khi văn bản được hệ thống của nạn nhân giải mã hoàn tất.

Sự nguy hiểm tột độ của phương thức tấn công này nằm ở chỗ kẻ thù không hề cần đến quyền truy cập khóa bí mật hay nắm giữ luồng khóa mật mã – chúng chỉ cần phỏng đoán được cấu trúc của một phần nhỏ bản rõ là đã có thể thực hiện việc thao túng nội dung một cách có chủ đích và cực kỳ chính xác.

Trong các ứng dụng phần mềm đời thực, đặc biệt là các hệ thống sử dụng cookie phiên làm việc được mã hóa hay các giao thức truyền tải tin nhắn tuân theo các định dạng cấu trúc cố định, lỗ hổng này mở toang cánh cửa cho các hành vi giả mạo quyền quản trị viên hoặc thay đổi số tiền giao dịch [tài chính](https://nhavan.vn/bai-viet/tien-bac-cua-cai) mà hệ thống máy chủ của người nhận không tài nào phát hiện ra được dấu vết can thiệp.

Chính hàng loạt những sự cố an ninh chấn động này đã trở thành [động lực](https://nhavan.vn/bai-viet/dong-luc-noi-so) mạnh mẽ, thôi thúc cộng đồng các nhà nghiên cứu mật mã học toàn cầu quyết tâm chuyển hướng sang việc tiêu chuẩn hóa và sử dụng hệ thống mã hóa xác thực với dữ liệu liên kết như một giải pháp mặc định tối ưu, chính thức chấm dứt kỷ nguyên của những nỗ lực chắp vá mã hóa và xác thực theo các cách thức thủ công đầy rủi ro.

### Tiêu chuẩn bảo mật không thể phân biệt và tính toàn vẹn của bản mã

Sự vững chắc và độ tin cậy của hệ thống mã hóa xác thực với dữ liệu liên kết không được xây dựng dựa trên những lời hứa hẹn suông, mà nó được định nghĩa và bảo chứng một cách cực kỳ chính xác thông qua hai mô hình chứng minh toán học bổ trợ cho nhau: Mô hình bảo mật không thể phân biệt dưới tấn công lựa chọn bản rõ nhằm bảo vệ tính bí mật tuyệt đối của luồng thông tin, và mô hình tính toàn vẹn của bản mã nhằm thiết lập tính xác thực không thể chối cãi của dữ liệu.

Mô hình bảo mật không thể phân biệt tiến hành định nghĩa tính bí mật của hệ thống thông qua một kịch bản trò chơi toán học giả định vô cùng khắc nghiệt giữa một kẻ tấn công sở hữu năng lực tính toán siêu việt và một hệ thống thách thức bảo mật.

Trong kịch bản này, kẻ tấn công được cấp quyền tự do gửi bất kỳ một cặp văn bản rõ nào có cùng độ dài kích thước cho hệ thống thách thức, và sau đó chúng sẽ nhận lại một khối bản mã tương ứng với một trong hai văn bản rõ đó đã được hệ thống lựa chọn hoàn toàn ngẫu nhiên. Kẻ tấn công được phép thực hiện vô số các truy vấn mã hóa lựa chọn bản rõ tùy ý cả trước và sau khi chúng nhận được khối bản mã thách thức cốt lõi đó.

Một sơ đồ mã hóa chỉ được giới học thuật công nhận là đạt tiêu chuẩn an toàn trong mô hình này nếu như không tồn tại bất kỳ một thuật toán tấn công thời gian đa thức nào có khả năng suy đoán chính xác xem văn bản rõ nào đã được đem đi mã hóa với một tỷ lệ xác suất thành công cao hơn đáng kể so với việc đoán mò ngẫu nhiên.

Nói một cách dễ hiểu: Khối bản mã đầu ra tuyệt đối không được phép rò rỉ bất kỳ một thông tin cấu trúc nào liên quan đến bản rõ nguyên thủy, ngay cả trong hoàn cảnh tồi tệ nhất khi tin tặc có toàn quyền thao túng và lựa chọn văn bản để hệ thống mã hóa.

Điều kiện tiên quyết mang tính chất nền tảng để một hệ thống có thể đạt được tiêu chuẩn bảo mật này là sơ đồ thuật toán mã hóa bắt buộc phải mang tính chất ngẫu nhiên phân phối – nghĩa là mỗi một lần hệ thống tiến hành mã hóa cùng một nội dung văn bản rõ, nó phải tạo ra một khối bản mã đầu ra hoàn toàn khác biệt nhau về mặt cấu trúc bit.

Song song với việc bảo vệ tính bí mật, mô hình tính toàn vẹn của bản mã cũng thiết lập một rào chắn bảo vệ thông qua một trò chơi toán học thử thách không kém phần khốc liệt: Kẻ tấn công được cấp quyền tự do yêu cầu hệ thống mã hóa bất kỳ một văn bản rõ nào mà chúng muốn, thu thập toàn bộ các khối bản mã tương ứng đó, nhưng mục tiêu tối hậu của chúng là phải tìm cách ngụy tạo ra một khối bản mã hoàn toàn mới mẻ – một khối dữ liệu chưa từng được hệ thống mã hóa hay xử lý trước đó – mà hàm giải mã của hệ thống nạn nhân vẫn ngoan ngoãn chấp nhận và đánh giá là hợp lệ.

image: https://nhavan.org/anh/van/thuat-toan-aead-01.jpg

Một sơ đồ thuật toán mật mã chỉ được coi là đạt tiêu chuẩn an toàn toàn vẹn nếu như không có bất kỳ một kẻ tấn công đa thức nào có đủ khả năng toán học để tạo ra được một khối bản mã giả mạo hợp lệ với một xác suất thành công đáng kể. Điểm cần đặc biệt lưu tâm ở đây là mô hình tính toàn vẹn của bản mã đưa ra các yêu cầu khắt khe và mạnh mẽ hơn rất nhiều so với mô hình tính toàn vẹn của bản rõ [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha): Trong khi các mô hình cũ vẫn tạo khe hở cho phép kẻ tấn công tạo ra các bản mã giả mạo miễn là kết quả giải mã trả về một nội dung văn bản đã từng được lưu chuyển trước đó (điển hình cho các cuộc tấn công phát lại), thì mô hình mới này yêu cầu một cách cứng rắn rằng khối bản mã ngụy tạo phải hoàn toàn mới lạ và chưa từng xuất hiện trên hệ thống mạng.

Các hệ thống mã hóa xác thực với dữ liệu liên kết tiên tiến hiện nay không chỉ đòi hỏi phải đáp ứng trọn vẹn cả hai tính chất lý thuyết này, mà chúng còn bắt buộc phải tích hợp thêm các cơ chế chống phát lại gói tin thông qua việc quản lý chặt chẽ các con số sử dụng một lần.

Đỉnh cao của sự an toàn trong hệ thống mã hóa xác thực, thường được giới chuyên gia ký hiệu là chuẩn bảo mật mã hóa xác thực toàn diện, được định nghĩa một cách chặt chẽ là trạng thái mà hệ thống đạt được đồng thời cả tiêu chuẩn không thể phân biệt và tiêu chuẩn tính toàn vẹn của bản mã. Các nhà mật mã học Phillip Rogaway (1963) và Mihir Bellare đã dày công nghiên cứu và đưa ra những chứng minh toán học thuyết phục rằng hai thuộc tính bảo mật này hoạt động hoàn toàn độc lập với nhau và bổ trợ cho nhau một cách hoàn hảo: Giới kỹ sư hoàn toàn có thể xây dựng một sơ đồ thuật toán đạt chuẩn tính bí mật nhưng lại [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung) thảm hại trong việc bảo vệ tính toàn vẹn, và ngược lại.

Chỉ khi nào một sơ đồ kiến trúc thỏa mãn trọn vẹn cả hai thuộc tính này cùng một lúc, sơ đồ đó mới được công nhận là đủ sức chống chịu an toàn trong một mô hình đối thủ có sức mạnh tối đa – nơi kẻ tấn công không chỉ có quyền tự do lựa chọn văn bản để mã hóa mà còn sở hữu năng lực và dã tâm cố tình giả mạo cấu trúc của bản mã trên đường truyền.

Trong bối cảnh công nghệ viễn thông đang chuẩn bị bước sang kỷ nguyên [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh), sự bền vững của hệ thống mã hóa xác thực lại phải đối mặt với một câu hỏi mang tính sinh tử hoàn toàn mới.

Thuật toán [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) Grover được vận hành trên các siêu máy tính lượng tử tương lai được chứng minh là có khả năng rà quét và tìm kiếm không gian khóa đối xứng với tốc độ kinh hoàng tương đương với hàm căn bậc hai của không gian đó: Một chiến dịch tấn công quét cạn nhắm vào một khóa bí mật có độ dài một trăm hai mươi tám bit sẽ đòi hỏi các máy tính cổ điển hiện tại phải tiêu tốn một số lượng phép tính khổng lồ, nhưng đối với một hệ thống lượng tử, chúng chỉ cần thực hiện số lượng phép tính bằng một nửa số mũ đó.

Chính vì quy luật suy giảm sức mạnh tàn khốc này, để có thể duy trì được một rào cản bảo mật tương đương cấp độ một của chuẩn hậu lượng tử, các khóa mã hóa xác thực bắt buộc phải sở hữu độ dài tối thiểu là hai trăm năm mươi sáu bit – và đây cũng chính là lý do nền tảng giải thích tại sao các giao thức an ninh tối cao luôn luôn khuyến nghị hệ thống ưu tiên sử dụng các thuật toán với khóa dài tối đa thay vì các biến thể khóa ngắn có hiệu năng cao hơn.

### Vai trò chiến lược của dữ liệu liên kết trong kiến trúc bảo mật tổng thể

Sự hiện diện của thành phần dữ liệu liên kết bên trong cấu trúc danh xưng của hệ thống mã hóa xác thực đã giải quyết một cách xuất sắc một bài toán nan giải và vô cùng phổ biến trong quá trình thiết kế các giao thức định tuyến mạng lưới: Hệ thống thường xuyên đối mặt với yêu cầu bắt buộc phải mã hóa để che giấu một số trường dữ liệu nhạy cảm nằm sâu bên trong gói tin, nhưng đồng thời lại phải giữ nguyên một số trường siêu dữ liệu khác ở định dạng văn bản rõ nhằm tạo điều kiện cho các thiết bị hạ tầng trung gian trên mạng lưới – như các bộ định tuyến băng thông rộng hay các máy chủ đại diện – có thể đọc, phân tích và xử lý việc điều hướng tín hiệu mà không cần phải nắm giữ khóa giải mã.

Tuy nhiên, một nghịch lý bảo mật lập tức nảy sinh: Mặc dù các trường siêu dữ liệu này được phép tồn tại dưới dạng văn bản rõ không bị che giấu, nhưng chúng vẫn mang một tầm quan trọng mang tính chất sống còn và bắt buộc phải được bảo vệ nghiêm ngặt chống lại mọi hành vi chỉnh sửa trái phép – bởi lẽ nếu một kẻ tấn công gian xảo có khả năng tự ý thay đổi thông tin trên tiêu đề của gói tin, chúng hoàn toàn có thể ngang nhiên bẻ lái và định tuyến lại toàn bộ thông điệp [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep) đó chuyển hướng đến một thiết bị nhận sai lệch, hoặc chúng có thể độc ác sửa đổi các số thứ tự đồng bộ nhằm mục đích gây ra các lỗi sập hệ thống giải mã, hay thậm chí là can thiệp vào các siêu dữ liệu của giao thức để khai thác các lỗ hổng xử lý logic ở tầng ứng dụng phần mềm.

Khối dữ liệu liên kết được sinh ra chính là để lấp đầy khoảng trống an ninh này; nó là một chuỗi các byte dữ liệu được hệ thống đưa vào quy trình tính toán thẻ xác thực một cách chặt chẽ, nhưng tuyệt đối không bao giờ xuất hiện bên trong khối bản mã đầu ra cuối cùng, qua đó đảm bảo tính minh bạch cho định tuyến nhưng vẫn duy trì được sự toàn vẹn cho dữ liệu.

Khi gói tin cập bến, thiết bị của người nhận có nghĩa vụ phải cung cấp lại chính xác giá trị của khối dữ liệu liên kết đó trong suốt quá trình giải mã; và nếu hệ thống phát hiện ra khối dữ liệu liên kết này có bất kỳ một sự sai lệch nào so với thời điểm mã hóa ban đầu – dù sự khác biệt đó chỉ nhỏ bằng một bit dữ liệu duy nhất – toàn bộ quá trình giải mã sẽ lập tức sụp đổ và khối bản mã đó sẽ bị từ chối truy cập không thương tiếc.

Trong kiến trúc vận hành của hệ thống bánh răng kép, khối dữ liệu liên kết này được hệ thống tính toán và kiến tạo một cách cẩn trọng từ phần dữ liệu liên kết của phiên làm việc tổng thể kết hợp với các siêu dữ liệu nằm trên tiêu đề của từng tin nhắn mã hóa độc lập.

Việc xây dựng một cấu trúc dữ liệu liên kết đa tầng như vậy giúp hệ thống bảo mật đảm bảo đồng thời hai thuộc tính phòng thủ cực kỳ quan trọng: Tính chất phòng thủ thứ nhất đảm bảo rằng bản mã của một tin nhắn chỉ được coi là hợp lệ khi và chỉ khi nó đi kèm với một tiêu đề định tuyến chính xác – một kẻ tấn công dù có tinh vi đến đâu cũng không thể nào thực hiện hành vi tráo đổi bản mã của một tin nhắn này với tiêu đề của một tin nhắn khác nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) vượt qua hệ thống kiểm duyệt; tính chất phòng thủ thứ hai giúp khóa bí mật của phiên làm việc có khả năng trói buộc bản mã đó vào đúng danh tính cụ thể của hai bên tham gia giao tiếp, triệt tiêu hoàn toàn nguy cơ một khối bản mã bị đánh cắp từ một phiên làm việc cũ có thể bị phát lại và chèn ép vào một phiên làm việc mới ngay cả khi chúng đang tình cờ sử dụng chung một khóa tin nhắn.

Tính chất ràng buộc ngữ cảnh không gian và thời gian vô cùng chặt chẽ này của khối dữ liệu liên kết chính là lời giải thích hoàn hảo nhất cho [câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi) tại sao hệ thống mã hóa xác thực lại cung cấp một mức độ an toàn vượt trội hơn rất nhiều so với các phương pháp mã hóa đơn thuần cố gắng kết hợp một cách lỏng lẻo với các mã xác thực thông điệp riêng biệt.

Tuy nhiên, trong quá trình triển khai thực tế, các kỹ sư phần mềm phải đối mặt với một cạm bẫy kỹ thuật cực kỳ tinh vi: Nếu như khối dữ liệu liên kết không được thiết kế và đảm bảo rằng nó có khả năng được phân tích cú pháp (parseable) một cách hoàn toàn duy nhất và không thể hiểu nhầm, hệ thống sẽ ngay lập tức đối diện với nguy cơ phải hứng chịu các cuộc tấn công ghép nối dữ liệu.

Để dễ hình dung, nếu một hệ thống định nghĩa khối dữ liệu liên kết bằng cách đơn giản là ghép nối hai chuỗi dữ liệu A và B lại với nhau mà không hề sử dụng bất kỳ một dấu hiệu phân cách rõ ràng nào hay các tiền tố quy định độ dài cố định, một kẻ tấn công mưu mô hoàn toàn có thể tự mình tạo ra hai chuỗi dữ liệu giả mạo A' và B' sao cho tổng hợp ghép nối của chúng lại tình cờ tạo ra một kết quả y hệt như chuỗi ghép nối của A và B gốc, mặc dù trên thực tế bản thân chuỗi A' hoàn toàn khác biệt với chuỗi A và chuỗi B' hoàn toàn khác biệt với chuỗi B. Sự nhầm lẫn tai hại trong việc diễn giải cú pháp này sẽ phá vỡ hoàn toàn ngữ cảnh an ninh của hệ thống.

Nhằm mục đích khắc phục triệt để lỗ hổng cấu trúc này, các tài liệu đặc tả của giao thức bánh răng kép đã phải định nghĩa một hàm chức năng chuyên biệt có nhiệm vụ mã hóa và đóng gói các tiêu đề thành một chuỗi byte sở hữu cấu trúc phân tích duy nhất tuyệt đối, sau đó mới tiến hành chèn thêm các dữ liệu liên kết vào phía trước cùng với các tiền tố xác định độ dài vô cùng chặt chẽ, tạo nên một khối bê tông dữ liệu nguyên khối không thể bị chia cắt hay hiểu sai bởi bất kỳ một hệ thống máy tính nào.

## Kiến trúc giao diện và các thành phần cốt lõi của hệ thống mã hóa xác thực

Việc chuyển đổi từ các khái niệm lý thuyết mật mã học trừu tượng sang một hệ thống phần mềm có khả năng thực thi thực tế đòi hỏi một kiến trúc giao diện lập trình được thiết kế với độ chính xác và tính khuôn mẫu cao. Hệ thống mã hóa xác thực với dữ liệu liên kết không chỉ đơn thuần là một thuật toán toán học, mà nó là một cỗ máy xử lý dữ liệu phức tạp, được vận hành thông qua một bộ quy tắc [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) đối xứng và cực kỳ khắt khe.

Việc thấu hiểu kiến trúc của giao diện này là điều kiện tiên quyết để các kỹ sư có thể nhúng hệ thống mã hóa vào bên trong các ứng dụng viễn thông mà không vô tình tạo ra các lỗ hổng rò rỉ bộ nhớ.

Trọng tâm của kiến trúc này nằm ở cách thức hệ thống định nghĩa các hàm mã hóa và giải mã, phương thức quản lý các biến số đầu vào mang tính chất nhạy cảm cao, và đặc biệt là cơ chế khởi tạo cùng với việc xác minh các thẻ nhận diện mật mã. Phần phân tích dưới đây sẽ đưa chúng ta đi sâu vào buồng máy của hệ thống, lần lượt mổ xẻ cấu trúc của các hàm xử lý cốt lõi, đánh giá vai trò sinh tử của các biến số sử dụng một lần, và cuối cùng là giải mã các thông số kỹ thuật quyết định đến độ bền vững của thẻ xác thực, qua đó phác họa nên một bức tranh toàn cảnh về cách thức mà một hệ thống mật mã học hiện đại tự bảo vệ mình trước những nỗ lực bẻ khóa không ngừng nghỉ.

## Giao diện mã hóa giải mã và nguyên tắc bất biến của hệ thống

Giao diện vận hành của một hệ thống mã hóa xác thực được thiết kế xoay quanh hai hàm toán học đối xứng nhau, đóng vai trò như hai cánh cửa một chiều kiểm soát toàn bộ luồng dữ liệu ra vào hệ thống. Hàm mã hóa của kiến trúc này yêu cầu người dùng phải cung cấp một cách đầy đủ và chính xác bốn tham số đầu vào biệt lập: Khóa bí mật đối xứng, số sử dụng một lần, khối dữ liệu liên kết, và văn bản rõ nguyên thủy; kết quả trả về của chuỗi tính toán này là một khối bản mã đầu ra duy nhất.

Khóa bí mật trong phương trình này thường là một chuỗi ngẫu nhiên có độ dài hai trăm năm mươi sáu bit, đóng vai trò là trái tim bảo mật của hệ thống; số sử dụng một lần thường chiếm một dung lượng khoảng chín mươi sáu hoặc một trăm hai mươi tám bit; dữ liệu liên kết có thể mang một kích thước tùy ý hoặc thậm chí được để trống; và văn bản rõ cũng không bị giới hạn về mặt độ dài.

Bản mã đầu ra vật lý được hình thành sẽ sở hữu một chiều dài tương đương với kích thước của văn bản rõ ban đầu, nhưng được cộng thêm một phần dung lượng mở rộng để nhúng thẻ xác thực, thường chiếm khoảng một trăm hai mươi tám bit không gian bộ nhớ.

Chiếc thẻ xác thực này không được sinh ra một cách ngẫu nhiên, mà nó là kết tinh toán học được chiết xuất và tính toán tỉ mỉ từ sự kết hợp của toàn bộ bốn tham số đầu vào, sau đó được hàn kín một cách cẩn trọng vào phần đuôi của bản mã đầu ra nhằm tạo thành một khối dữ liệu nguyên khối không thể tách rời.

##

Ở đầu dây bên kia của kết nối viễn thông, hàm giải mã được kích hoạt với một bộ tham số đầu vào tương ứng bao gồm khóa bí mật, số sử dụng một lần, dữ liệu liên kết, cùng với khối bản mã vừa nhận được; hàm này sẽ thực thi một chuỗi các phép thử logic để quyết định xem sẽ trả về nội dung của văn bản rõ hay sẽ phát ra một thông báo lỗi từ chối truy cập.

Nguyên tắc hoạt động bất di bất dịch và quan trọng bậc nhất của hàm giải mã này là nó phải ưu tiên tiến hành bóc tách thẻ xác thực ra khỏi cấu trúc của khối bản mã, sau đó áp dụng các thuật toán kiểm chứng để xác minh tính hợp lệ của thẻ đó đối chiếu với toàn bộ cấu trúc của khối bản mã và khối dữ liệu liên kết.

Chỉ khi và chỉ khi quá trình xác thực này trả về một kết quả thành công tuyệt đối, bộ vi xử lý mới được cấp quyền thực thi các phép toán giải mã lên phần bản mã thực sự để khôi phục lại hình hài của văn bản rõ. Việc tuân thủ một cách mù quáng và cứng nhắc theo trình tự xác thực trước rồi mới tiến hành giải mã sau này chính là điểm khác biệt mang tính chất sinh tử, giúp phân tách hệ thống mã hóa xác thực hiện đại khỏi những phương pháp kết hợp mã hóa thủ công lỏng lẻo trong quá khứ, những phương pháp đã từng mở toang cánh cửa cho các cuộc tấn công khai thác lỗ hổng dự đoán phần đệm tàn phá các hệ thống máy chủ mạng.

##

Một trong những thuộc tính bảo vệ tinh vi và thiết yếu nhất mà kiến trúc mã hóa xác thực mang lại chính là tính không thể uốn nắn (non – malleability) của dữ liệu: Thuộc tính này thiết lập một định lý toán học khẳng định rằng hoàn toàn không tồn tại bất kỳ một thuật toán thời gian đa thức hiệu quả nào có khả năng giúp một kẻ tấn công biến đổi một khối bản mã hợp lệ hiện tại thành một khối bản mã hợp lệ mới mẻ khác mà không cần phải sở hữu khóa bí mật, ngay cả trong trường hợp lý tưởng khi hệ thống cho phép khối bản mã mới đó được quyền giải mã ra một nội dung văn bản hoàn toàn khác biệt.

Thuộc tính phòng thủ này sở hữu một sức mạnh vượt trội hơn hẳn so với các tiêu chuẩn tính toàn vẹn của bản mã thông thường, bởi vì nó dựng lên một bức tường lửa toán học đảm bảo rằng mọi nỗ lực của kẻ tấn công nhằm thay đổi hay uốn nắn cấu trúc của bản mã – dù là thay đổi toàn bộ hay chỉ vi chỉnh một phần nhỏ – đều sẽ bị hệ thống phát hiện và tiêu hủy ngay lập tức.

Khi được đặt vào trong bối cảnh vận hành tốc độ cao của hệ thống bánh răng kép, tính không thể uốn nắn này đóng vai trò như một người lính gác cần mẫn, đảm bảo một cách chắc chắn rằng không một thế lực thù địch nào có thể tự ý can thiệp hay sửa đổi nội dung của các tin nhắn đã được mã hóa theo những mưu đồ có kiểm soát, bất chấp việc chúng có thể nắm rõ mồn một các quy tắc định dạng cấu trúc của văn bản rõ bên dưới.

Đặc tả kiến trúc của hệ thống bánh răng kép đã định nghĩa các hàm chức năng mã hóa và giải mã tuân thủ một cách tuyệt đối theo đúng khuôn mẫu giao diện này, trong đó các khóa tin nhắn sẽ đảm nhận vai trò của khóa bí mật, còn các số sử dụng một lần sẽ được hệ thống linh hoạt xử lý thông qua một trong bốn phương thức kỹ thuật khác nhau nhằm đảm bảo tính độc nhất của mỗi phiên giao tiếp.

### Tầm quan trọng của số sử dụng một lần và rủi ro tái sử dụng

Khái niệm số sử dụng một lần (thường được giới chuyên gia viết tắt là Nonce) đại diện cho một giá trị số học đặc biệt được hệ thống chủ động bơm vào bên trong quy trình mã hóa với một mục đích duy nhất: Đảm bảo rằng mỗi khi hệ thống tiến hành mã hóa cùng một nội dung văn bản rõ bằng cùng một khóa bí mật, nó sẽ luôn luôn sinh ra những khối bản mã đầu ra mang hình hài và cấu trúc bit hoàn toàn khác biệt nhau – đây là một điều kiện toán học tiên quyết và bắt buộc phải có để hệ thống có thể đạt được tiêu chuẩn bảo mật không thể phân biệt dưới tấn công lựa chọn bản rõ.

Một đặc điểm khá [thú vị](https://nhavan.vn/bai-viet/chu-x-bi-an) của tham số này là nó hoàn toàn không yêu cầu phải được che giấu hay bảo mật, và trên thực tế, nó thường xuyên được đính kèm trần trụi cùng với bản mã dưới dạng văn bản rõ để truyền tải qua môi trường internet mở. Quy tắc vàng duy nhất và mang tính chất cấm kỵ tuyệt đối khi làm việc với tham số này là: Hệ thống không bao giờ được phép tái sử dụng lại cùng một con số cho cùng một khóa bí mật trong bất kỳ hoàn cảnh nào.

Hậu quả của việc vi phạm quy tắc cấm kỵ này, dù xuất phát từ lỗi phần mềm hay sự cố phần cứng, thường dẫn đến những thảm họa an ninh mạng vô cùng khốc liệt, tùy thuộc vào đặc tính cấu trúc của từng sơ đồ mã hóa cụ thể.

image: https://nhavan.org/anh/van/mat-ma-hoc-32.jpg

Điển hình như trong hệ thống mã hóa xác thực AES – GCM, hành vi tái sử dụng cùng một cặp khóa bí mật và số sử dụng một lần để mã hóa cho hai khối bản mã khác biệt sẽ vô tình trao cho kẻ tấn công một chiếc chìa khóa vạn năng: Chúng có thể dễ dàng sử dụng phép toán loại trừ logic (XOR) để triệt tiêu hoàn toàn luồng khóa mật mã chung, từ đó trực tiếp bóc tách ra [mối quan hệ](https://nhavan.vn/bai-viet/tinh-ban-tri-tue) cấu trúc giữa hai văn bản rõ nguyên thủy.

Nếu như tin tặc bằng một cách nào đó đã biết trước được nội dung của một trong hai văn bản, hoặc đơn giản là chúng thấu hiểu các quy tắc định dạng của gói tin giao thức, chúng hoàn toàn có đủ cơ sở toán học để khôi phục lại trọn vẹn nội dung của văn bản rõ còn lại mà không gặp bất kỳ một trở ngại nào.

Tình hình thậm chí còn trở nên tồi tệ và tuyệt vọng hơn rất nhiều đối với hệ thống AES – GCM, bởi vì việc tái sử dụng số sử dụng một lần không chỉ làm sụp đổ tính bí mật mà nó còn cho phép kẻ tấn công sử dụng các thuật toán đại số để tính ngược ra khóa xác thực của hệ thống, và một khi khóa xác thực này rơi vào tay giặc, chúng có thể tự do giả mạo và đóng dấu hợp lệ cho bất kỳ một khối bản mã nào mà chúng muốn.

Sự cố nghiêm trọng này được cộng đồng an ninh mạng gọi tên là cuộc tấn công [lạm dụng](https://nhavan.vn/bai-viet/nghia-vu-cha-me) số sử dụng một lần, và nó có sức công phá đủ để nghiền nát hoàn toàn cả hai lớp giáp bảo vệ về tính bí mật và tính toàn vẹn của một hệ thống truyền thông.

Để vượt qua cái bẫy kỹ thuật nguy hiểm này, các kỹ sư thiết kế giao thức Signal đã áp dụng một chiến lược giải quyết vô cùng thanh lịch và tinh tế: Họ khai thác triệt để một đặc tính kiến trúc vốn có của hệ thống bánh răng kép, đó là mỗi một khóa tin nhắn chỉ được cấp phép tồn tại và sử dụng cho đúng một lần truyền tải duy nhất.

Nhờ vào cơ chế sinh khóa độc bản cho từng tin nhắn này, hệ thống hoàn toàn có thể tự tin sử dụng một số sử dụng một lần mang giá trị hằng số cố định (ví dụ như một chuỗi byte toàn số không) mà vẫn đảm bảo an toàn tuyệt đối, bởi vì trên thực tế sẽ không bao giờ có cơ hội cho hai khối bản mã được sinh ra từ cùng một cặp khóa bí mật và số sử dụng một lần cố định đó.

Thiết kế thông minh này không chỉ giúp đơn giản hóa một cách đáng kể độ phức tạp của các thuật toán phần mềm, mà nó còn nhổ bỏ tận gốc rễ toàn bộ những rủi ro an ninh tiềm ẩn liên quan đến việc quản lý vòng đời của số sử dụng một lần – vốn dĩ là nguồn gốc phát sinh của vô số các lỗ hổng bảo mật nghiêm trọng trong các ứng dụng thực tế khi các lập trình viên thiếu kinh nghiệm tái sử dụng các bộ đếm hoặc sử dụng các hàm sinh số ngẫu nhiên kém chất lượng.

Tuy nhiên, trong những ngữ cảnh bảo mật khác – chẳng hạn như cơ chế mã hóa tiêu đề tin nhắn hay quá trình bảo vệ bản mã ban đầu – khi hệ thống bắt buộc phải sử dụng các số ngẫu nhiên, độ dài tối thiểu của chúng phải đạt mốc một trăm hai mươi tám bit nhằm tạo ra một không gian mẫu đủ khổng lồ, giúp vô hiệu hóa hoàn toàn xác suất xảy ra va chạm ngẫu nhiên theo nguyên lý của nghịch lý toán học sinh nhật, đảm bảo sự an toàn cho các mạng lưới viễn thông có lưu lượng dữ liệu cực lớn.

### Thẻ xác thực mật mã và các yêu cầu về độ dài tối thiểu

Sự tồn tại của thẻ xác thực (authentication tag) chính là đường ranh giới kỹ thuật rõ nét nhất phân định đẳng cấp giữa một hệ thống mã hóa xác thực hiện đại và các phương pháp mã hóa đối xứng đơn thuần cổ điển. Thực thể toán học này là một chuỗi giá trị mật mã học sở hữu một độ dài kích thước cố định, được hệ thống cẩn trọng tính toán và chiết xuất từ sự kết hợp hòa quyện của toàn bộ các tham số cấu thành nên gói tin (bao gồm khóa bí mật, số sử dụng một lần, dữ liệu liên kết và cấu trúc của bản mã), sau đó được đính kèm như một dấu niêm phong điện tử vào phần đuôi của bản mã đầu ra.

Khi dữ liệu cập bến, thiết bị của người nhận có nghĩa vụ phải tự mình thực hiện lại toàn bộ các chu trình toán học phức tạp đó để tái tạo ra một thẻ xác thực mới từ các dữ liệu nhận được, sau đó đặt nó lên bàn cân đối chiếu với chiếc thẻ xác thực đã được đính kèm trong gói tin; và cánh cửa giải mã sẽ chỉ thực sự mở ra khi và chỉ khi hai chiếc thẻ này khớp nhau đến từng bit dữ liệu cuối cùng.

Kích thước vật lý của chiếc thẻ xác thực này đóng một vai trò mang tính chất quyết định trong việc định hình xác suất thành công của một kẻ tấn công khi chúng [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) sử dụng các phương pháp thử sai bạo lực (brute – force) để đoán mò và giả mạo một khối bản mã hợp lệ.

Theo các định luật xác suất cơ bản, đối với một chiếc thẻ có độ dài t bit, xác suất để một tin tặc có thể đoán trúng giá trị của thẻ chỉ trong một lần thử duy nhất là một tỷ lệ cực kỳ mỏng manh tương đương với hai lũy thừa âm t. Khi áp dụng tiêu chuẩn thẻ có độ dài một trăm hai mươi tám bit (vốn là một quy chuẩn bắt buộc của các hệ thống mã hóa tiên tiến như AES – GCM hay ChaCha20 – Poly1305), một hệ thống tấn công sẽ phải thực thi một khối lượng công việc khổng lồ tương đương với khoảng hai lũy thừa một trăm hai mươi tám lần thử sai liên tục để có hy vọng tạo ra được một bản mã giả mạo lọt qua được lưới lọc – một mức độ [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) về mặt tính toán tương đương hoàn toàn với việc cố gắng phá vỡ trực tiếp khóa bí mật AES có độ dài một trăm hai mươi tám bit.

Sức mạnh phòng thủ khủng khiếp này là minh chứng rõ ràng nhất giải thích tại sao tất cả các sơ đồ mã hóa xác thực trên thế giới hiện nay đều đồng lòng sử dụng chuẩn thẻ một trăm hai mươi tám bit như một quy chuẩn an toàn mặc định không thể thay thế, và các chuyên gia luôn đưa ra những lời cảnh báo vô cùng nghiêm khắc về việc tuyệt đối không được phép tự ý cắt gọt hay rút ngắn độ dài của thẻ xuống dưới ngưỡng an toàn này.

Mặc dù vậy, trong các tài liệu đặc tả của kiến trúc bánh răng kép, có tồn tại một điều khoản ngoại lệ vô cùng đặc biệt liên quan đến việc cắt giảm dung lượng của thẻ xác thực: Trong trường hợp hệ thống quyết định sử dụng chuẩn mã hóa AES – CBC kết hợp với mã xác thực thông điệp (HMAC), các kỹ sư phần mềm được cấp quyền cắt bớt phần đầu ra của mã xác thực xuống còn một trăm hai mươi tám bit nhằm mục đích tối ưu hóa và giảm thiểu kích thước truyền tải của tin nhắn trên băng thông hẹp, nhưng đi kèm với một mệnh lệnh tuyệt đối là không bao giờ được phép để cho dung lượng của mã xác thực này bị co rút xuống dưới giới hạn sáu mươi tư bit.

Ranh giới sáu mươi tư bit tối thiểu này không phải là một con số được chọn lựa ngẫu nhiên, mà nó là kết quả của các công trình phân tích toán học chuyên sâu: Với một chiếc thẻ sở hữu sáu mươi tư bit bảo vệ, kẻ tấn công vẫn phải đối mặt với một bức tường thành kiên cố đòi hỏi hai lũy thừa sáu mươi tư lần thử sai – một con số vẫn được đánh giá là cung cấp đủ biên độ an toàn trước các cuộc tấn công qua mạng thực tế, bởi vì mỗi một nỗ lực thử sai của tin tặc đều đòi hỏi chúng phải khởi tạo một truy vấn mạng và kiên nhẫn chờ đợi phản hồi từ máy chủ, làm chậm đáng kể tốc độ tấn công.

Tuy nhiên, nếu hệ thống cả gan cắt gọt thẻ xuống dưới ranh giới sáu mươi tư bit này, xác suất giả mạo thành công sẽ ngay lập tức rơi tự do vào vùng nguy hiểm có thể bị khai thác thực tế, đặc biệt là trong bối cảnh các tổ chức tội phạm mạng hiện đại hoàn toàn có khả năng huy động các mạng máy tính ma (botnet) khổng lồ để thực thi hàng triệu truy vấn độc hại song song cùng một lúc.

So sánh với các cơ chế mã xác thực thông điệp đơn thuần cổ điển – vốn thường được thiết kế hoạt động độc lập với quá trình mã hóa và rất dễ bị tách rời nếu kỹ sư lập trình thiếu cẩn trọng – hệ thống mã hóa xác thực hiện đại đã loại bỏ hoàn toàn các rủi ro cấu trúc này bằng cách cung cấp một giao diện nguyên khối thống nhất, biến thẻ xác thực thành một bộ phận nội tại không thể bị chia cắt, qua đó đập tan mọi nỗ lực khai thác tấn công thông qua việc giả mạo độ dài mở rộng.

image: https://nhavan.org/anh/van/thuat-toan-aead-02.jpg

## Phân tích chuyên sâu các sơ đồ mã hóa xác thực phổ biến và tiêu chuẩn lựa chọn thuật toán

Tài liệu đặc tả của giao thức Signal Protocol không chỉ dừng lại ở việc thiết lập các định nghĩa trừu tượng, mà còn đi sâu vào việc đề xuất và chuẩn hóa ba sơ đồ mã hóa xác thực AEAD mang tính ứng dụng thực tiễn cao nhất, được sắp xếp theo một thứ tự ưu tiên giảm dần dựa trên các tiêu chí về khả năng chịu lỗi và hiệu năng xử lý.

Việc lựa chọn một sơ đồ kiến trúc mã hóa không bao giờ là một quyết định dễ dàng hay mang [tính ngẫu nhiên](https://nhavan.vn/bai-viet/su-kien-ngau-nhien), bởi vì mỗi một thuật toán đều sở hữu những thế mạnh vượt trội và những điểm yếu cốt lõi riêng biệt, đòi hỏi các kiến trúc sư hệ thống phải thực hiện những bài toán đánh đổi vô cùng phức tạp giữa sức mạnh phần cứng, tốc độ truyền tải và các rủi ro lạm dụng trong quá trình vận hành.

Bên cạnh các khuyến nghị mang tính đặc thù của giao thức Signal dành riêng cho việc kết hợp chuẩn mã hóa AES với mã xác thực HMAC, bức tranh toàn cảnh của ngành công nghiệp an toàn thông tin toàn cầu hiện nay đang được thống trị tuyệt đối bởi hai sơ đồ mã hóa khổng lồ: Chuẩn mã hóa AES – GCM được sinh ra để thống trị các nền tảng phần cứng cao cấp, và chuẩn mã hóa ChaCha20 – Poly1305 được thiết kế như một vị cứu tinh dành riêng cho các thiết bị di động phân khúc thấp.

Phần trình bày dưới đây sẽ lần lượt mổ xẻ cấu trúc nội tại của cả ba sơ đồ thuật toán này, phân tích sâu sắc các cơ chế vận hành từ khâu sinh khóa đến khâu tính toán thẻ xác thực, đồng thời làm rõ những điều kiện triển khai tối ưu nhất giúp chúng có thể phát huy tối đa sức mạnh phòng thủ trên không gian mạng.

### Cấu trúc và hiệu năng của sơ đồ mã hóa AES – GCM

Sơ đồ mã hóa AES – GCM (thuật ngữ chuyên ngành viết tắt của Galois/Counter Mode) hiện đang giữ vững ngôi vương là tiêu chuẩn mã hóa xác thực AEAD được triển khai rộng rãi và phổ biến nhất trên toàn thế giới, sau khi được Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ chính thức đánh giá và công nhận tiêu chuẩn hóa vào năm hai ngàn lẻ bảy.

Sự bành trướng của tiêu chuẩn này được minh chứng qua việc nó đã được tích hợp sâu vào nhân của hầu hết các [giao thức bảo mật](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) trụ cột của mạng internet hiện đại, bao gồm tiêu chuẩn Bảo mật tầng giao vận phiên bản một chấm hai và một chấm ba, giao thức truyền tải siêu tốc QUIC, chuẩn điều khiển truy cập từ xa SSH, và hệ thống bảo mật tầng mạng IPsec.

Kiến trúc của sơ đồ GCM là một kiệt tác kết hợp hoàn hảo giữa hai thành phần toán học độc lập: Nó sử dụng chế độ đếm tuần tự (CTR mode) của thuật toán AES để thực hiện nhiệm vụ mã hóa luồng văn bản, đồng thời ứng dụng các phép nhân đa thức phức tạp trên [trường hữu hạn](https://nhavan.vn/bai-viet/mat-ma-duong-cong) Galois với không gian hai lũy thừa một trăm hai mươi tám để kiến tạo ra thẻ xác thực toàn vẹn dữ liệu.

Hoạt động của phần mã hóa diễn ra vô cùng trơn tru: Từ số sử dụng một lần và khóa bí mật ban đầu, hệ thống sẽ tự động sản sinh ra một luồng khóa mật mã (keystream) bằng cách mã hóa các khối đếm tuần tự liên tiếp, sau đó áp dụng phép toán loại trừ logic (XOR) trực tiếp lên văn bản rõ để tạo ra bản mã.

Ưu điểm tuyệt đối của phương pháp này là nó hoàn toàn không yêu cầu bất kỳ một kỹ thuật độn dữ liệu (padding) nào, bởi vì phép toán XOR có khả năng xử lý linh hoạt trên từng byte đơn lẻ; tính chất này đã giúp hệ thống AES – GCM tự nhiên miễn nhiễm và miễn trừ hoàn toàn khỏi mọi hình thức tấn công khai thác lỗ hổng dự đoán phần đệm vốn từng gây ám ảnh cho các thế hệ mã hóa trước đó.

Về khía cạnh xác thực, sơ đồ này sử dụng một hàm tính toán tuyến tính vô cùng đặc biệt mang tên GHASH, hoạt động trên trường hữu hạn Galois, để tổng hợp và tính toán thẻ xác thực từ khối dữ liệu liên kết, cấu trúc bản mã, và một khóa xác thực phụ trợ được hệ thống tự động sinh ra từ khóa bí mật nguyên thủy và số sử dụng một lần.

Hàm GHASH sẽ tiến hành tính toán giá trị của một đa thức toán học, trong đó các hệ số của đa thức chính là các khối dữ liệu một trăm hai mươi tám bit được cắt ra từ dữ liệu liên kết và bản mã, sau đó đánh giá toàn bộ kết quả tại điểm của khóa xác thực.

Lợi thế lớn lao nhất khiến AES – GCM đánh bại mọi đối thủ trên thị trường máy chủ và thiết bị cao cấp chính là khả năng tối ưu hóa [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) thông qua sự hỗ trợ trực tiếp từ phần cứng vi mạch: Tất cả các dòng vi xử lý trung tâm kiến trúc x86 – 64 hiện đại ngày nay đều được các nhà sản xuất nhúng sẵn tập lệnh AES – NI, cho phép hệ thống thực thi từng vòng lặp mã hóa AES khổng lồ chỉ trong một chu kỳ lệnh phần cứng duy nhất, đi kèm với tập lệnh PCLMULQDQ giúp tăng tốc độ các phép nhân Galois lên mức tối đa.

Nhờ vào sự hậu thuẫn mạnh mẽ của phần cứng, thuật toán AES – 256 – GCM có thể dễ dàng đạt được một mức thông lượng dữ liệu khổng lồ dao động từ mười đến bốn mươi gigabyte trên mỗi giây trên các máy tính hiện đại – một tốc độ xử lý nhanh hơn rất nhiều so với giới hạn băng thông truyền tải mạng của hầu hết các thiết bị viễn thông và thậm chí còn tiệm cận với tốc độ đọc ghi vật lý của các ổ cứng thể rắn tốc độ cao.

Ngay cả trên chiến trường thiết bị di động, các nhà sản xuất chip ARM cũng đã và đang liên tục trang bị thêm các khối tăng tốc phần cứng tương tự, giúp sơ đồ AES – GCM hoạt động cực kỳ mượt mà và tiết kiệm pin trên các dòng điện thoại thông minh cao cấp.

Tuy nhiên, pháo đài AES – GCM cũng sở hữu một gót chân Achilles chí mạng khiến các kỹ sư bảo mật luôn phải e dè: Đó chính là tính nhạy cảm cực độ đối với các sai sót trong việc quản trị số sử dụng một lần (nonce). Như đã được cảnh báo trong các phân tích lý thuyết, việc vô tình tái sử dụng lại cùng một cặp khóa bí mật và số sử dụng một lần không chỉ đơn thuần làm sụp đổ lớp bảo vệ tính bí mật của văn bản, mà nó còn tạo ra một lỗ hổng đại số vô cùng nghiêm trọng cho phép kẻ tấn công lợi dụng tính tuyến tính của hàm GHASH để tính toán ngược ra khóa xác thực, từ đó tự do giả mạo bất kỳ một khối bản mã nào trên hệ thống mạng.

Điểm yếu thứ hai bắt nguồn từ chính bản chất tuyến tính của phép nhân Galois: Một tin tặc tinh ranh nếu am hiểu sâu sắc về bố cục cấu trúc của khối dữ liệu liên kết và bản mã hoàn toàn có thể lợi dụng các đặc tính đại số này để thực thi một số dạng tấn công đặc thù – tiêu biểu nhất là các cuộc tấn công phân biệt (distinguishing attack) khi hệ thống vô tình mắc lỗi quản lý số sử dụng một lần.

Đứng trước các giới hạn toán học này, giới chuyên gia khuyến cáo rằng đối với các hệ thống sử dụng số ngẫu nhiên có độ dài chín mươi sáu bit, ranh giới an toàn tối đa chỉ dừng lại ở mức khoảng hai lũy thừa ba mươi hai bản mã lưu chuyển dưới cùng một khóa bí mật (do sự khống chế của nghịch lý sinh nhật trên không gian giới hạn), sau đó hệ thống bắt buộc phải tiến hành luân chuyển khóa mới.

May mắn thay, nếu hệ thống có thể nâng cấp và sử dụng số sử dụng một lần với độ dài một trăm hai mươi tám bit, giới hạn an toàn này sẽ được nới rộng lên mức khổng lồ hai lũy thừa sáu mươi tư – một con số thực tế là vô tận và đáp ứng đủ mọi yêu cầu lưu lượng của các ứng dụng mạng lớn nhất hành tinh.

### Kiến trúc ChaCha20 – Poly1305 và nghệ thuật tối ưu hóa phần mềm

Ra đời vào năm hai ngàn mười bốn dưới bàn tay tài hoa của nhà mật mã học Daniel Bernstein, sơ đồ thuật toán ChaCha20 – Poly1305 được công bố như một giải pháp cứu cánh toàn diện, một sự thay thế hoàn hảo dành riêng cho những môi trường phần cứng không được trang bị các tập lệnh tăng tốc độ mã hóa AES.

Sơ đồ kiến trúc này là sự giao thoa kết hợp giữa thuật toán mã hóa luồng ChaCha20 (vốn là một biến thể nâng cấp mạnh mẽ từ thuật toán Salsa20 danh tiếng) và hàm đánh giá xác thực Poly1305.

Trái tim của hệ thống – thuật toán ChaCha20 – được xây dựng dựa trên một cấu trúc toán học vô cùng độc đáo mang tên ARX (viết tắt của Add – Rotate – XOR), trong đó mỗi một bước biến đổi dữ liệu chỉ đơn thuần là việc thực thi một chuỗi các phép toán cộng theo mô – đun ba mươi hai bit, các phép quay dịch chuyển bit, và các phép toán loại trừ logic được sắp xếp theo một ma trận cố định.

Điểm thiên tài trong thiết kế của cấu trúc này là nó đã mạnh dạn loại bỏ hoàn toàn các hộp thay thế (S – box) hay các bảng tra cứu dữ liệu phức tạp; toàn bộ khối lượng tính toán khổng lồ đều được quy về các phép toán số học cấp thấp vận hành trực tiếp trên các thanh ghi số nguyên ba mươi hai bit tiêu chuẩn.

Đặc điểm thiết kế tối giản này mang lại hai hệ quả vô cùng to lớn: Thứ nhất, ChaCha20 miễn nhiễm hoàn toàn với các cuộc tấn công qua kênh thời gian dựa trên bộ nhớ đệm (cache – timing attack) do nó không bao giờ thực hiện các lệnh truy xuất bộ nhớ phụ thuộc vào giá trị dữ liệu bí mật; thứ hai, thuật toán này sở hữu khả năng chạy với tốc độ kinh hoàng trên mọi nền tảng phần cứng chỉ cần sở hữu một bộ xử lý số học logic cơ bản, mà không cần phải đòi hỏi bất kỳ một tập lệnh mở rộng đắt đỏ nào.

## Info = chuỗi cụ thể ứng dụng,

L = 80 – 32 byte enc_key + 32 byte auth_key + 16 byte IV

## Bước 1 – Dẫn xuất khóa con – (Giống bước mã hóa)

Bước 2 – Xác thực: Kiểm tra tag bằng so sánh thời gian cố định

##

Thành phần thứ hai cấu tạo nên hệ thống chính là Poly1305, một hàm xác thực được thiết kế để hoạt động trơn tru trên nền tảng của trường nguyên tố hai lũy thừa một trăm ba mươi trừ đi năm. Khi được cấp phát một khóa ngẫu nhiên hai trăm năm mươi sáu bit, hàm Poly1305 sẽ tiến hành tính toán một phương trình đa thức khổng lồ từ các khối dữ liệu một trăm hai mươi tám bit được băm ra từ thông điệp đầu vào, sau đó đánh giá tại một điểm tọa độ r (được trích xuất từ một nửa đầu của khóa) rồi cộng thêm với tọa độ s (trích xuất từ nửa còn lại), tất cả đều tuân thủ nghiêm ngặt theo hệ mô – đun hai lũy thừa một trăm ba mươi trừ đi năm.

Kết quả tính toán khổng lồ này cuối cùng sẽ được hệ thống cắt gọt lại vừa vặn thành một khối một trăm hai mươi tám bit để làm thẻ xác thực. Trên các môi trường xử lý thuần bằng phần mềm, thuật toán Poly1305 thể hiện một tốc độ vượt trội hơn hẳn so với hàm GHASH của hệ thống AES – GCM, bởi vì phép toán nhân theo mô – đun hai lũy thừa một trăm ba mươi trừ đi năm cho phép các trình biên dịch tối ưu hóa cực tốt khi sử dụng trực tiếp các hàm số học số nguyên sáu mươi tư bit tiêu chuẩn của CPU.

Quy trình kết hợp giữa hai thuật toán này diễn ra vô cùng nhịp nhàng: Khởi đầu từ khóa bí mật và số sử dụng một lần, ChaCha20 sẽ tiến hành sinh ra sáu mươi tư byte đầu tiên của luồng khóa mật mã; ba mươi hai byte đầu tiên sẽ được hệ thống cắt ra làm khóa độc lập cung cấp riêng cho hàm Poly1305, trong khi ba mươi hai byte dư thừa còn lại sẽ bị vứt bỏ không thương tiếc.

Tiếp đó, ChaCha20 mới bắt đầu đếm số tuần tự từ một để sinh ra luồng khóa thực sự dùng để mã hóa văn bản rõ; và cuối cùng Poly1305 sẽ thu thập dữ liệu liên kết cùng với bản mã để nặn ra chiếc thẻ xác thực.

Thiết kế phân tách này cung cấp một sự đảm bảo tuyệt đối rằng khóa xác thực Poly1305 luôn luôn được làm mới hoàn toàn cho mỗi một cặp số sử dụng một lần, đập tan mọi rủi ro tái sử dụng khóa từng ám ảnh các thế hệ mã hóa cũ.

Khi đặt lên bàn cân so sánh thực tế giữa hai gã khổng lồ AES – 256 – GCM và ChaCha20 – Poly1305, kết quả thu được phụ thuộc hoàn toàn vào [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) phần cứng đang vận hành. Trên các nền tảng thiết bị sở hữu tập lệnh AES – NI (như đại đa số các máy tính xách tay cấu hình cao, máy chủ trung tâm dữ liệu và điện thoại thông minh phân khúc cao cấp), thuật toán AES – 256 – GCM dễ dàng nghiền nát đối thủ với tốc độ xử lý nhanh hơn từ hai đến ba lần.

Tuy nhiên, trên mặt trận của các thiết bị không được trang bị bộ tăng tốc phần cứng (bao gồm các dòng điện thoại giá rẻ, thiết bị vi điều khiển công nghiệp, hay các cảm biến IoT nhỏ bé), ChaCha20 – Poly1305 lại thực hiện một cuộc lật đổ ngoạn mục khi thể hiện tốc độ mã hóa nhanh hơn từ hai đến bốn lần so với AES.

[Nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) được thực tế phân mảnh phần cứng này, tập đoàn công nghệ Google đã ra quyết định đưa ChaCha20 – Poly1305 trở thành thuật toán mã hóa được ưu tiên số một trong giao thức TLS 1.3 dành riêng cho hệ điều hành Android, một động thái chiến lược nhằm cải thiện đồng thời cả hiệu suất truy cập mạng lẫn tính năng bảo mật trên hàng tỷ thiết bị di động tầm thấp đang lưu hành trên toàn cầu.

Chuẩn giao thức TLS 1.3 hiện đại cũng đã tích hợp sẵn hỗ trợ cho cả hai sơ đồ này, cho phép các máy chủ và trình duyệt web có thể tự động đàm phán và lựa chọn ra thuật toán tối ưu nhất dựa trên khả năng đáp ứng của phần cứng tại thời điểm khởi tạo kết nối.

## Mô hình AES – CBC kết hợp HMAC trong giao thức Double Ratchet

Mặc dù thị trường công nghệ hiện nay đang chứng kiến sự thống trị tuyệt đối của hai sơ đồ mã hóa hiện đại AES – GCM và ChaCha20 – Poly1305, nhưng bản đặc tả kỹ thuật cốt lõi của giao thức bánh răng kép (Double Ratchet) lại đưa ra một lời khuyến nghị đi ngược lại với số đông: Họ đề xuất sử dụng một sơ đồ cấu trúc được xây dựng thủ công dựa trên chuẩn mã hóa AES – 256 – CBC kết hợp với mã xác thực thông điệp HMAC – SHA256 (hoặc chuẩn cao hơn là SHA512).

Nguyên nhân sâu xa dẫn đến quyết định thiết kế đầy bất ngờ này hoàn toàn không xuất phát từ mong muốn tìm kiếm một hiệu năng xử lý tốc độ cao, mà nó bắt nguồn từ một triết lý phòng thủ cực đoan nhắm vào khả năng chịu lỗi lạm dụng (misuse resistance).

Trong thế giới thực tế, nếu vì một lý do kỹ thuật nào đó mà số sử dụng một lần vô tình bị hệ thống tái sử dụng (mặc dù các nguyên tắc thiết kế đã nghiêm cấm điều này), cấu trúc kết hợp giữa AES – CBC và HMAC lại thể hiện một sức mạnh phòng ngự và khả năng chịu đựng thiệt hại tốt hơn gấp nhiều lần so với hệ thống AES – GCM mỏng manh.

Quy trình kiến tạo sơ đồ mã hóa xác thực thủ công này được tài liệu đặc tả vạch ra thông qua bốn bước vô cùng nghiêm ngặt, bắt đầu bằng việc dẫn xuất ra một bộ ba khóa con (bao gồm khóa mã hóa, khóa xác thực và véc – tơ khởi tạo) thông qua [hàm dẫn xuất khóa](https://nhavan.vn/bai-viet/giao-thuc-hkdf) HKDF sử dụng khóa tin nhắn nguyên thủy làm vật liệu đầu vào.

Sau khi các khóa con đã được định hình, hệ thống sẽ tiến hành mã hóa văn bản rõ bằng thuật toán AES – 256 – CBC kết hợp với kỹ thuật đệm PKCS7, và tiếp đó, hệ thống mới khởi chạy thuật toán HMAC – SHA256 để tính toán ra thẻ xác thực dựa trên dữ liệu liên kết và toàn bộ khối bản mã vừa sinh ra.

image: https://nhavan.org/anh/van/mat-ma-hoc-33.jpg

Quá trình giải mã của sơ đồ này cũng tuân thủ một trình tự phòng thủ nghiêm ngặt không kém: Sau khi tái lập lại bộ ba khóa con từ khóa tin nhắn, thiết bị nhận bắt buộc phải thực thi việc kiểm tra thẻ xác thực bằng một hàm so sánh thời gian cố định tuyệt đối. Chỉ khi và chỉ khi thẻ xác thực được hệ thống chứng minh là hoàn toàn hợp lệ, bộ [máy mã hóa](https://nhavan.vn/bai-viet/co-gioi-bi-mat) mới được phép mở khóa để khôi phục lại văn bản rõ thông qua thuật toán giải mã và gỡ đệm AES – 256 – CBC.

Thiết kế cấu trúc thủ công này hàm chứa một số điểm sáng tạo mang tính đột phá về mặt [kiến trúc bảo mật](https://nhavan.vn/bai-viet/nhan-tin-bao-mat).

Thứ nhất, việc ứng dụng hàm dẫn xuất HKDF để chẻ nhỏ khóa tin nhắn gốc thành các khóa con độc lập đã thiết lập một ranh giới phân tách miền dữ liệu vô cùng vững chắc giữa không gian của khóa mã hóa và không gian của khóa xác thực, qua đó dập tắt mọi nguy cơ xảy ra các cuộc tấn công khai thác lỗ hổng tái sử dụng khóa chéo.

Thứ hai, giá trị của véc – tơ khởi tạo (IV) không được sinh ra bằng các hàm ngẫu nhiên [vô định](https://nhavan.vn/bai-viet/con-duong-thanh-cong), mà nó được hệ thống kiến tạo một cách mang tính xác định từ chính khóa tin nhắn; do khóa tin nhắn luôn mang tính độc nhất cho mỗi một gói tin, véc – tơ khởi tạo cũng tự động trở thành một thực thể độc nhất mà không đòi hỏi hệ thống phải phân bổ thêm băng thông để lưu trữ hay truyền tải qua mạng lưới.

Thứ ba, kiến trúc này tuân thủ một cách mù quáng và triệt để theo mô hình Mã hóa rồi mới Xác thực (Encrypt – then – MAC): Việc tính toán mã HMAC được thực hiện trực tiếp trên bản thân khối bản mã chứ không phải trên văn bản rõ, một thiết kế sinh tử nhằm đảm bảo rằng bất kỳ một mưu đồ xáo trộn hay chỉnh sửa nào nhắm vào bản mã trên đường truyền cũng sẽ bị hệ thống phát hiện và tiêu diệt ngay lập tức trước khi luồng dữ liệu độc hại đó có cơ hội chạm đến các khối vi mạch giải mã.

So sánh tương quan với hệ thống AES – GCM, ưu điểm tỏa sáng nhất của sơ đồ xây dựng thủ công này chính là mức độ chịu lỗi phi thường: Nếu như trong một kịch bản tồi tệ nhất, cùng một véc – tơ khởi tạo lại bị hệ thống vô tình sử dụng chung cho cùng một khóa mã hóa, thiệt hại tối đa mà kẻ tấn công có thể thu hoạch được chỉ là việc phát hiện ra mối tương quan cấu trúc giữa các phần đầu của văn bản rõ (những văn bản rõ có chung phần mở đầu sẽ dẫn đến việc bản mã cũng có chung phần mở đầu), nhưng khóa xác thực độc lập vẫn sẽ đứng vững như một pháo đài, đảm bảo tính toàn vẹn của gói tin không bao giờ bị xâm phạm.

Trong khi đó, với cùng một kịch bản lỗi lầm tương tự, hệ thống AES – GCM sẽ sụp đổ hoàn toàn và phơi bày cả tính bí mật lẫn tính xác thực cho tin tặc khai thác. Đổi lại cho khả năng phòng ngự kiên cố đó, hệ thống này phải chấp nhận những nhược điểm hiển nhiên về mặt hiệu năng xử lý kém hơn và kích thước vật lý của thẻ xác thực cồng kềnh hơn rất nhiều (lên tới ba mươi hai byte của chuẩn HMAC – SHA256 so với chỉ mười sáu byte nhỏ gọn của chuẩn thẻ GCM).

Tuy nhiên, khi được đặt vào trong bối cảnh kiến trúc của các hệ thống nhắn tin bảo mật hiện đại – nơi mà mỗi một gói tin đều đã được trang bị một khóa tin nhắn độc bản hoàn toàn mới – những lợi thế to lớn về khả năng chống chịu lỗi lạm dụng của sơ đồ này được các chuyên gia đánh giá là một sự đánh đổi vô cùng xứng đáng và hoàn toàn phù hợp với tầm nhìn bảo mật dài hạn của giao thức.

## Tích hợp và ứng dụng hệ thống AEAD trong kiến trúc Signal Protocol

Sau khi đã đi sâu vào khám phá các lớp lý thuyết nền tảng và bóc tách cấu trúc nội tại của các sơ đồ mã hóa cụ thể, chúng ta cần phải nhìn nhận và phân tích cách thức hệ thống mã hóa xác thực với dữ liệu liên kết được triển khai thực tiễn tại các điểm nút [giao thông](https://nhavan.vn/bai-viet/xa-lo-lien-my) quan trọng nhất bên trong hệ sinh thái của Signal Protocol.

Hệ thống AEAD không phải là một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) có thể tùy tiện gắp bỏ vào bất kỳ đâu; nó là một mảnh ghép kiến trúc đòi hỏi sự tính toán cẩn trọng về mặt ngữ cảnh, yêu cầu các thông số kỹ thuật đặc thù và mang trong mình những sự khác biệt mang tính triết lý so với các mô hình triển khai mã hóa truyền thống.

Giao thức Signal đã khéo léo cài cắm hệ thống mã hóa xác thực này vào ba mặt trận phòng ngự chủ chốt: Nó là lớp giáp trực tiếp bảo vệ nội dung các tin nhắn luân chuyển trong hệ thống bánh răng kép, nó là người gác đền xác thực cho các thông điệp làm quen ban đầu của quá trình trao đổi khóa X3DH và PQXDH, và nó còn là một thành phần không thể tách rời trong cuộc chiến chống lại các siêu máy tính lượng tử trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac).

Phần trình bày sau đây sẽ lần lượt giải mã các vai trò chiến lược này, vạch trần các cơ chế phòng thủ đa tầng mà AEAD đã thiết lập, đồng thời phân tích sâu sắc các quy trình xử lý lỗi khắt khe nhằm ngăn chặn mọi khả năng rò rỉ thông tin trong môi trường viễn thông đầy sóng gió.

### Cơ chế bảo vệ nội dung trong giao thức Double Ratchet

Bên trong khuôn khổ kiến trúc của hệ thống bánh răng kép, thuật toán mã hóa xác thực với dữ liệu liên kết nắm giữ vai trò là thành phần phòng ngự cuối cùng, trực tiếp bao bọc và che chở cho toàn bộ nội dung của thông điệp trước khi chúng bị ném vào không gian mạng. Trái tim của cơ chế bảo vệ này nằm ở nguyên tắc độc bản: Mỗi một tin nhắn riêng biệt đều được hệ thống cấp phát một khóa tin nhắn mk hoàn toàn mới, được chưng cất từ một bước tiến đơn lẻ của chuỗi hàm dẫn xuất khóa, và hệ thống sẽ thi hành lệnh xóa bỏ vĩnh viễn khóa này ngay lập tức sau khi hoàn thành xong nhiệm vụ mã hóa hoặc giải mã.

Sự cô lập và tính độc lập tuyệt đối giữa các khóa tin nhắn kế tiếp nhau đã thiết lập nên một tiên đề toán học vững chắc: Việc một kẻ tấn công tình cờ đánh cắp hoặc giải mã thành công khóa tin nhắn của gói tin thứ i hoàn toàn không mang lại cho chúng bất kỳ một manh mối toán học hay lợi thế xác suất nào để có thể tính toán ngược ra khóa tin nhắn của các gói tin trước hay sau đó.

Chính nhờ vào sự phân ly khóa học này mà các thuộc tính bảo vệ tối cao của hệ thống bánh răng kép – bao gồm tính bảo mật chuyển tiếp trong quá khứ và tính bảo mật phục hồi trong tương lai – mới có khả năng được hiện thực hóa một cách trọn vẹn ngay tại tầng dữ liệu nội dung của từng văn bản truyền tải.

Khối dữ liệu liên kết trong hệ thống bánh răng kép cũng được thiết kế theo một công thức vô cùng tinh vi thông qua hàm ghép nối dữ liệu: Nó là sự dung hợp chặt chẽ giữa khối dữ liệu liên kết của phiên làm việc tổng thể (thường được trích xuất từ các khóa định danh của quá trình X3DH) và tiêu đề của từng tin nhắn đơn lẻ (chứa đựng khóa công khai bánh răng và các thông số thứ tự đồng bộ mạng).

Cấu trúc dữ liệu liên kết đa hình này gánh vác trên vai hai trọng trách an ninh mạng cùng một lúc: Một mặt, nó trói chặt bản mã vào một định danh phiên làm việc cụ thể nhằm đập tan mọi nỗ lực phát lại gói tin sang các phiên liên lạc khác; mặt khác, nó tạo ra một mối liên kết không thể cắt rời giữa bản mã và tiêu đề của chính tin nhắn đó, vô hiệu hóa hoàn toàn các chiến dịch tấn công tráo đổi tiêu đề từ các gói tin khác nhau trong cùng một luồng giao tiếp.

Sức mạnh của cơ chế phòng thủ kép này tỏa sáng rực rỡ nhất trong các kịch bản tấn công phức tạp: Nếu một tin tặc đánh cắp được hàng loạt các tin nhắn mã hóa trong một phiên làm việc, sau đó cố tình dùng kỹ thuật cắt dán để ghép tiêu đề của tin nhắn này với phần ruột bản mã của tin nhắn khác hòng tạo ra một thông điệp giả mạo có vẻ hợp lệ, toàn bộ quy trình xác thực AEAD của thiết bị nhận sẽ ngay lập tức gióng lên hồi chuông cảnh báo và từ chối xử lý, bởi vì chữ ký toán học của khối dữ liệu liên kết hoàn toàn không trùng khớp với nội dung đã bị xáo trộn.

Quy trình xử lý các lỗi xác thực AEAD trong hệ thống bánh răng kép được thiết lập theo một nguyên tắc giao dịch cực kỳ bảo thủ mang tên _tất cả hoặc không có gì_ (all – or – nothing). Nếu như hàm giải mã trả về một tín hiệu lỗi do quá trình đối chiếu thẻ xác thực thất bại, thiết bị nhận sẽ lập tức phong tỏa mọi hoạt động, tuyệt đối không cho phép cập nhật bất kỳ một tham số nào vào trạng thái của hệ thống bánh răng kép, đồng thời vứt bỏ hoàn toàn khối tin nhắn độc hại đó vào thùng rác.

Nguyên tắc vô cảm này là một quy định bắt buộc phải tuân thủ, bởi vì nếu như hệ thống máy tính hấp tấp tiến hành cập nhật trạng thái hoạt động – ví dụ như vội vã tiến chuỗi hàm dẫn xuất khóa về phía trước hoặc thực thi một bước nhảy bánh răng Diffie – Hellman – trước khi xác thực thành công tính toàn vẹn của tin nhắn, trạng thái nội bộ của thiết bị nhận sẽ ngay lập tức bị lệch nhịp và mất đồng bộ hoàn toàn với thiết bị của người gửi, dẫn đến thảm họa là toàn bộ các tin nhắn được gửi đến sau đó đều sẽ vĩnh viễn không thể nào giải mã được nữa.

Các tài liệu đặc tả kỹ thuật đã giải quyết bài toán đồng bộ hóc búa này thông qua cơ chế quản lý giao dịch ảo: Mọi sự thay đổi về trạng thái cấu hình đều được hệ thống tính toán và thực thi trên một bản sao vùng nhớ tạm thời, và các thông số mới này sẽ chỉ thực sự được hệ thống cam kết ghi đè lên bộ nhớ chính (commit) khi và chỉ khi hàm giải mã AEAD báo cáo rằng toàn bộ khối dữ liệu đã vượt qua vòng kiểm duyệt xác thực thành công.

### Vai trò xác thực trong giao thức X3DH và PQXDH

Trong khuôn khổ của các giao thức trao đổi khóa sơ bộ như X3DH, hệ thống mã hóa xác thực AEAD được triệu hồi để bảo vệ các thông điệp làm quen ban đầu – những gói tin đóng vai trò là những viên gạch đầu tiên thiết lập nên phiên liên lạc của hệ thống bánh răng kép – bằng cách sử dụng chính khóa phiên SK vừa được hai bên thỏa thuận.

Quy trình bảo vệ điểm khởi đầu này mang những sắc thái hoàn toàn khác biệt so với các tin nhắn nối tiếp sau đó: Khóa phiên SK không phải là một khóa tin nhắn dùng một lần đơn thuần, mà nó là hạt giống gốc rễ mang tính chất nền tảng để sinh sôi nảy nở ra toàn bộ chuỗi hệ thống bánh răng kép khổng lồ.

Chính vì sự nhạy cảm tuyệt đối này, khóa thực sự được bơm vào hàm mã hóa AEAD trong tin nhắn ban đầu thường không bao giờ là bản thân khóa SK nguyên thủy, mà nó là một giá trị khóa phái sinh được hệ thống chưng cất từ SK thông qua một hàm băm giả ngẫu nhiên; các tài liệu đặc tả luôn nhấn mạnh một cách nghiêm khắc mệnh lệnh rằng hệ thống chỉ được phép sử dụng khóa mã hóa là SK hoặc là đầu ra của một hàm PRF mật mã được cấp khóa bằng SK.

Kỹ thuật phòng thủ đa tầng này dựng lên một bức tường lửa ngăn cấm khóa gốc SK không bao giờ bị sử dụng trực tiếp dưới tư cách là khóa mã hóa AEAD, qua đó triệt tiêu triệt để mọi rủi ro an ninh phát sinh từ việc một khóa bảo mật cấp cao lại bị lạm dụng và [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) cho nhiều ngữ cảnh toán học khác nhau trên cùng một hệ thống, đồng thời đảm bảo rằng một khóa mã hóa chuyên biệt luôn được dẫn xuất và cô lập dành riêng cho mục đích bảo vệ gói tin khởi tạo.

Khối dữ liệu liên kết tham gia vào quá trình bảo vệ trong giao thức X3DH được định hình bằng cách ghép nối định dạng của hai khóa định danh gốc, và hoàn toàn có thể được hệ thống linh hoạt mở rộng để chứa đựng thêm các thông tin siêu dữ liệu định dạng khác.

Sứ mệnh tối cao của khối dữ liệu liên kết tại điểm khởi đầu này là thiết lập một sợi dây xích toán học trói chặt khối bản mã vào chính xác danh tính của hai thực thể đang tham gia giao tiếp: Nếu như một kẻ tấn công mưu mô tiến hành chặn bắt khối bản mã ban đầu từ một phiên làm việc hợp pháp giữa Mỹ Anh và Đan Nguyên, sau đó dùng thủ đoạn thao túng máy chủ trung gian hòng phát lại khối bản mã đó để ép buộc mở ra một phiên liên lạc giả mạo giữa Mỹ Anh và Kỳ Lân, toàn bộ âm mưu này sẽ bị bẻ gãy ngay tại vòng kiểm duyệt xác thực AEAD.

Nguyên nhân thất bại của tin tặc là do khối dữ liệu liên kết nguyên bản đã chứa sẵn dấu vân tay khóa của Đan Nguyên, một dấu vân tay hoàn toàn không thể nào trùng khớp với dấu vân tay khóa của Kỳ Lân mà hệ thống của Mỹ Anh sẽ tự động cung cấp trong lúc cố gắng giải mã. Đây được xem là một trong những biện pháp rào chắn an ninh mang tính chất sống còn, giúp mạng lưới ngăn chặn triệt để các chiến dịch tấn công phát lại tin nhắn làm quen trong một môi trường viễn thông phức tạp với hàng triệu người dùng trực tuyến.

Tiến bước vào kỷ nguyên của giao thức PQXDH, các nhà phát triển hệ thống lại phải đối mặt và giải quyết thêm một yêu cầu kỹ thuật vô cùng khắt khe liên quan trực tiếp đến cấu trúc của khối dữ liệu liên kết: Nếu như sơ đồ cơ chế đóng gói khóa lượng tử không hỗ trợ tính năng tự động nhúng khóa công khai vào bên trong cấu trúc của bản mã lượng tử (một khiếm khuyết khá phổ biến ở một số thuật toán KEM), hệ thống phần mềm bắt buộc phải thực hiện thao tác thủ công chèn định dạng của khóa công khai lượng tử đó vào sâu bên trong khối dữ liệu liên kết.

Sự ép buộc này hoàn toàn không phải là một chi tiết kỹ thuật thừa thãi, mà nó là một mảnh ghép sinh tử: Nếu khóa công khai lượng tử không được trói buộc một cách hữu hình vào bản mã AEAD thông qua khối dữ liệu liên kết, tin tặc hoàn toàn có thể triển khai chiến thuật tấn công tái mã hóa KEM khét tiếng.

Trong kịch bản tấn công này, chúng sẽ đánh cắp bản mã KEM từ một phiên làm việc đang sử dụng một khóa lượng tử đã bị chúng xâm phạm, sau đó lén lút đóng gói lại chuỗi bí mật chung đó cho một khóa lượng tử hoàn toàn mới và hợp pháp khác.

Nếu bản mã AEAD không mang theo bất kỳ một chứng minh thư nào để xác nhận mối quan hệ với khóa lượng tử gốc, thiết bị của người nhận sẽ trở nên mù lòa, hoàn toàn bất lực trong việc phân biệt giữa các khóa lượng tử với nhau, và cuối cùng sẽ vô tình mở toang cánh cửa đón nhận một phiên liên lạc đã bị kẻ thù thao túng toàn diện.

Bằng cách chèn ép định dạng của khóa lượng tử vào khối dữ liệu liên kết, hệ thống đã tạo ra một mối liên kết bền chặt giữa bản mã AEAD và chính xác chiếc khóa KEM đã được sử dụng, xóa sổ hoàn toàn mọi cơ hội thành công của các cuộc tấn công tái mã hóa tinh vi này.

### Tiêu chuẩn bảo mật đối phó với điện toán lượng tử

Trong bức tranh toàn cảnh về kiến trúc phòng thủ an ninh mạng đối phó với các siêu máy tính trong tương lai, hệ thống mã hóa xác thực AEAD thường bị các chuyên gia đánh giá là một trong những điểm yếu tiềm tàng và dễ tổn thương nhất trong toàn bộ chuỗi bảo mật hậu lượng tử, và việc lựa chọn sai lầm một sơ đồ mã hóa có thể trực tiếp làm sụp đổ toàn bộ nỗ lực xây dựng mức độ bảo vệ thực tế của giao thức PQXDH.

Nguồn cơn của mối đe dọa này xuất phát từ sức mạnh hủy diệt của thuật toán lượng tử Grover, một công cụ toán học có khả năng rà quét và bẻ gãy không gian của các khóa mã hóa đối xứng với một tốc độ kinh hoàng tương đương với căn bậc hai của giới hạn tìm kiếm: Một chiếc khóa AEAD có độ dài một trăm hai mươi tám bit – vốn được coi là [bất khả xâm phạm](https://nhavan.vn/bai-viet/bat-kha-xam-pham) ở thời điểm hiện tại – sẽ ngay lập tức bị hạ cấp và chỉ còn cung cấp được một sức mạnh tương đương với sáu mươi tư bit bảo mật lượng tử, một con số thất bại thảm hại và không thể nào đáp ứng được các tiêu chuẩn khắc nghiệt của ngưỡng NIST Level một (ngưỡng tối thiểu yêu cầu hệ thống phải duy trì được mức độ bảo vệ ít nhất là một trăm hai mươi tám bit lượng tử, tương đương với sức mạnh của chuẩn AES hai trăm năm mươi sáu bit).

Đứng trước họng súng của công nghệ lượng tử, các tài liệu đặc tả của giao thức PQXDH đã ban hành một thiết quân luật: Hệ thống mã hóa xác thực bắt buộc phải cung cấp các bằng chứng toán học chứng minh khả năng duy trì bảo mật không thể phân biệt và tính toàn vẹn của bản mã trong môi trường hậu lượng tử, và chỉ có các thuật toán sở hữu độ dài khóa hai trăm năm mươi sáu bit mới đủ tư cách để được xem xét đáp ứng yêu cầu sinh tử này.

Đứng ở vị trí tiên phong trong cuộc chiến này, chuẩn mã hóa AES – 256 – GCM đã xuất sắc vượt qua các [bài kiểm tra](https://nhavan.vn/bai-viet/kiem-tra-dao-duc) và được Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ cấp chứng nhận đạt chuẩn bảo mật hậu lượng tử cấp độ một: Các nhà khoa học đã tính toán rằng một chiến dịch tấn công phá mã nhắm vào hệ thống AES – 256 bằng thuật toán Grover vẫn sẽ đòi hỏi các siêu máy tính lượng tử phải thực thi khoảng hai lũy thừa một trăm hai mươi tám phép tính toán học khổng lồ – một con số hoàn toàn khớp với định nghĩa của ngưỡng Level 1, tức là nó duy trì được độ khó ít nhất là ngang bằng với việc tìm kiếm không gian khóa AES – 128 bằng các máy tính cổ điển thông thường.

Để hình dung rõ hơn về biên độ an toàn khổng lồ này, một cuộc tấn công quét cạn nhắm vào khóa AES – 256 bằng công nghệ lượng tử sẽ đòi hỏi hai lũy thừa một trăm hai mươi tám phép tính, trong khi đó một cuộc tấn công tương tự nhắm vào khóa AES – 128 chỉ tiêu tốn hai lũy thừa sáu mươi tư [phép tính lượng tử](https://nhavan.vn/bai-viet/luong-tu-song-song) – điều này đồng nghĩa với việc độ khó của thuật toán AES – 256 cao hơn thuật toán AES – 128 trong không gian lượng tử lên tới một hệ số khổng lồ là hai lũy thừa sáu mươi tư lần.

Tiêu chuẩn an toàn Level một của NIST được sinh ra với mục tiêu cốt lõi là thiết lập một rào cản tính toán ít nhất phải khó nhằn như các cuộc tấn công Grover nhắm vào chuẩn AES – 128, tương đương với yêu cầu tối thiểu hai lũy thừa sáu mươi tư phép tính lượng tử, và rõ ràng là chuẩn AES – 256 đã dễ dàng đạp qua cột mốc này với một vùng đệm an toàn vô cùng rộng lớn.

Thế nhưng, bức tranh về an toàn hậu lượng tử vẫn còn chứa đựng một điểm mù vô cùng tế nhị mà giới học thuật vẫn đang đau đầu giải quyết: Mức độ kháng cự lượng tử của toàn hệ thống AES – GCM không chỉ đơn thuần được quyết định bởi độ dài của khóa bí mật, mà nó còn chịu sự chi phối nặng nề bởi độ bền vững của hàm tính toán xác thực GHASH.

Quá trình phân tích khả năng sinh tồn của hàm GHASH trong kỷ nguyên lượng tử vẫn đang là một mặt trận nghiên cứu đầy rẫy sự tranh cãi: Các lý thuyết đã chỉ ra rằng thuật toán lượng tử Simon có khả năng khai thác và đánh sập một số cấu trúc toán học đối xứng nhất định nếu như tin tặc được quyền thao túng và truy vấn hệ thống mã hóa bằng các trạng thái [vật lý lượng tử](https://nhavan.vn/bai-viet/vat-the-hanh-tinh) trực tiếp.

Tuy nhiên, khi các nhà nghiên cứu đưa mô hình tấn công này trở về với bối cảnh vận hành thực tế – nơi mà những kẻ tấn công viễn thông chỉ có khả năng quan sát một cách thụ động các luồng lưu lượng mã hóa ở dạng dữ liệu cổ điển trôi nổi trên mạng internet – hệ thống AES – 256 – GCM vẫn được giới tinh hoa mật mã học toàn cầu công nhận là an toàn tuyệt đối và hoàn toàn xứng đáng với chứng nhận NIST Level 1.

Đây cũng chính là đích đến và là mức độ bảo mật tối cao mà giao thức PQXDH đặt kỳ vọng vào việc tích hợp thành phần AEAD, nhằm dựng lên một phòng tuyến cuối cùng vững chắc nhất trước những mối đe dọa vô hình từ tương lai.

## Nguyên tắc và chiến lược triển khai hệ thống AEAD an toàn

Khoảng trống mênh mông nằm giữa một bản đặc tả lý thuyết mật mã học hoàn mỹ trên giấy và một hệ thống phần mềm AEAD được lập trình an toàn trong thực tế chính là bãi mìn nguy hiểm nhất, nơi ươm mầm cho phần lớn các thảm họa rò rỉ dữ liệu trên thế giới số. Một thuật toán mã hóa dù có sở hữu sức mạnh chống lại cả siêu máy tính lượng tử cũng sẽ trở nên vô giá trị nếu như các kỹ sư phần mềm mắc phải những sai lầm sơ đẳng trong việc quản lý bộ nhớ hoặc xử lý ngoại lệ.

Quá trình triển khai một hệ thống AEAD an toàn không chỉ đòi hỏi sự am hiểu sâu sắc về các phương trình toán học, mà nó còn yêu cầu các lập trình viên phải tuân thủ một cách mù quáng và kỷ luật vào một bộ quy tắc an toàn phần mềm mang tính chất sống còn. Trong phần cuối cùng của bản phân tích chuyên sâu này, chúng ta sẽ lần lượt giải phẫu các nguyên tắc kỹ thuật cốt lõi không bao giờ được phép vi phạm.

Chúng ta sẽ bắt đầu bằng việc mổ xẻ bài toán hóc búa về quản trị số sử dụng một lần trong các mạng lưới thiết bị phân tán, tiến tới việc định hình một quy trình xử lý lỗi xác thực tiêu chuẩn nhằm bóp nghẹt mọi nỗ lực dò rỉ thông tin từ hệ thống, và cuối cùng là đúc kết lại các chiến lược đánh đổi để lựa chọn ra một sơ đồ mã hóa hoàn hảo nhất cho từng bối cảnh triển khai cụ thể.

### Chiến lược quản lý số sử dụng một lần trong môi trường thực tế

Nhiệm vụ quản lý và kiểm soát số sử dụng một lần (nonce) luôn được giới lập trình viên đánh giá là một trong những thử thách thực tiễn gian nan và dễ dẫn đến sai lầm nhất trong quá trình nhúng hệ thống AEAD vào các sản phẩm phần mềm, đặc biệt là khi phải đối mặt với các kiến trúc hệ thống phân tán và hỗ trợ đa thiết bị phức tạp như mạng lưới của Signal Protocol.

Một lý thuyết toán học có vẻ như vô cùng đơn giản – mỗi một cặp khóa bí mật và số sử dụng một lần chỉ được phép kết hợp với nhau đúng một lần duy nhất – lại nhanh chóng biến thành một cơn ác mộng về mặt quản trị logic khi các thiết bị điện tử liên tục bị người dùng khởi động lại đột ngột, khi dữ liệu ứng dụng bị khôi phục từ các bản sao lưu cũ kỹ, hoặc tồi tệ hơn là khi có nhiều tiến trình phần mềm chạy song song cùng cố gắng tranh giành quyền sử dụng chung một khóa bí mật.

Giao thức Signal đã thể hiện một tầm nhìn kiến trúc vượt thời đại khi giải quyết triệt để [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) đau đầu này bằng cách thiết kế hệ thống từ gốc rễ sao cho tham số nonce hoàn toàn không cần phải quản lý: Bởi vì mỗi một khóa tin nhắn mk trong hệ thống bánh răng kép đã được ấn định là chỉ có vòng đời sử dụng cho đúng một lần truyền tải duy nhất, sau đó sẽ bị lệnh phần mềm xóa sổ vĩnh viễn khỏi bộ nhớ.

Không hề tồn tại bất kỳ một cơ chế theo dõi hay đếm số nào bởi vì hệ thống hoàn toàn không cần đến các con số khác biệt khi mà bản thân chiếc khóa mã hóa luôn luôn được làm mới liên tục.

Đây được xem là một thiết kế kiến trúc hoàn mỹ và lý tưởng nhất, nhưng đổi lại, nó đòi hỏi các kỹ sư phải đảm bảo một cách cực kỳ nghiêm ngặt rằng khóa tin nhắn sẽ vĩnh viễn không bao giờ có thể bị hệ thống tái tạo hay khôi phục lại sau khi đã được đưa vào sử dụng – một yêu cầu sinh tử được bảo kê bởi thiết kế một chiều không thể đảo ngược của chuỗi hàm dẫn xuất khóa kết hợp với các kỹ thuật xóa vùng nhớ an toàn ở tầng thấp của hệ điều hành.

Tuy nhiên, đối với những ngữ cảnh giao thức mạng bắt buộc phải sử dụng đến các số sử dụng một lần thực sự – điển hình như trong quy trình mã hóa bảo vệ các siêu dữ liệu tiêu đề hay trong các module phần mềm làm nhiệm vụ mã hóa lưu trữ khóa bảo mật cục bộ – ngành công nghiệp phần mềm thường xuyên phải dựa vào ba chiến lược triển khai kinh điển.

Chiến lược đầu tiên và cũng là chiến lược mang tính rủi ro cao nhất là sử dụng một bộ đếm có lưu trữ trạng thái (stateful counter): Tham số nonce sẽ đóng vai trò như một bộ đếm tăng dần một chiều, xuất phát từ một giá trị ngẫu nhiên và tự động cộng thêm một đơn vị mỗi khi hệ thống thực thi một lệnh mã hóa.

Yêu cầu sống còn của chiến lược này là bộ đếm đó phải được hệ thống lưu trữ một cách vô cùng bền vững trên các ổ cứng vật lý hoặc các bộ nhớ bất biến, và bắt buộc phải được cập nhật giá trị mới theo cơ chế ghi nguyên tử trước khi hàm mã hóa được phép chạy. Rủi ro tàn khốc nhất luôn rình rập mô hình này là: Nếu thiết bị di động đột ngột sập nguồn cạn pin ngay sau khi vừa mã hóa xong một bản tin nhưng hệ thống chưa kịp ghi đè giá trị bộ đếm mới lên ổ cứng, giá trị của bộ đếm sẽ bị lùi ngược lại khi máy khởi động lên, dẫn đến thảm họa tái sử dụng số sử dụng một lần ngay lập tức.

Liều thuốc giải duy nhất cho căn bệnh này là phải thiết kế một cơ chế ghi đĩa nguyên tử không thể gián đoạn: Phần mềm phải khắc sâu giá trị nonce mới vào các phiến đĩa từ trước khi thực thi các thuật toán mã hóa, chứ tuyệt đối không phải là làm điều đó sau khi mọi việc đã xong xuôi.

image: https://nhavan.org/anh/van/mat-ma-hoc-34.jpg

Chiến lược thứ hai được sử dụng rộng rãi là mô hình sinh số ngẫu nhiên (random nonce): Hệ thống sẽ dựa vào các bộ sinh số giả ngẫu nhiên an toàn mật mã học (CSPRNG) để tạo ra một chuỗi hỗn loạn hoàn toàn mới cho mỗi một vòng lặp mã hóa, sau đó đính kèm chuỗi này trực tiếp vào khối bản mã. Điểm cộng lớn nhất của mô hình này là nó giải phóng hệ thống khỏi gánh nặng phải theo dõi và lưu trữ trạng thái trên các thiết bị lưu trữ chậm chạp.

Tuy nhiên, bóng ma của nghịch lý toán học sinh nhật luôn bám đuổi chiến lược này: Nếu hệ thống sử dụng các số ngẫu nhiên có độ dài chín mươi sáu bit và phải xử lý một lưu lượng dữ liệu khổng lồ, nguy cơ xảy ra hiện tượng va chạm (hai số ngẫu nhiên vô tình trùng nhau) sẽ xuất hiện khi hệ thống vượt mốc hai lũy thừa bốn mươi tám bản mã.

Giải pháp duy nhất để hóa giải lời nguyền toán học này là hệ thống phải nâng cấp lên sử dụng số ngẫu nhiên có độ dài một trăm hai mươi tám bit, hoặc phải thiết lập cơ chế buộc hệ thống tự động luân chuyển khóa bí mật mới ngay khi chạm ngưỡng hai lũy thừa ba mươi hai khối bản mã.

Chiến lược thứ ba, và cũng là đỉnh cao của sự an toàn, chính là mô hình số sử dụng một lần tổng hợp (synthetic nonce / SIV): Tham số nonce sẽ được hệ thống tính toán một cách gián tiếp từ mã xác thực của văn bản rõ nguyên thủy và dữ liệu liên kết, tạo ra một cơ chế sinh số mang tính xác định phụ thuộc hoàn toàn vào nội dung của thông điệp.

Việc hai văn bản rõ giống hệt nhau sẽ luôn luôn sinh ra cùng một tham số nonce hoàn toàn không hề phá vỡ các bức tường bảo mật – nó chỉ đơn thuần tiết lộ một siêu dữ liệu nhỏ nhoi rằng hệ thống vừa tiến hành mã hóa cùng một nội dung văn bản hai lần.

Đây chính là nguyên lý vận hành cốt lõi của các sơ đồ chịu lỗi tiên tiến như AES – SIV và AES – GCM – SIV, mang lại khả năng chống chịu và phục hồi tốt nhất trước mọi rủi ro tái sử dụng số lạm dụng trong môi trường khắc nghiệt.

### Quy trình xử lý lỗi xác thực và ngăn chặn rò rỉ thông tin

Trong quá trình xây dựng các ứng dụng bảo mật, việc thiết lập một quy trình xử lý lỗi xác thực AEAD chuẩn mực và đúng đắn là một yêu cầu an ninh mạng mang tính chất bắt buộc tuyệt đối, chứ hoàn toàn không phải là một tùy chọn kỹ thuật có thể bỏ qua cho xong chuyện. Giới chuyên gia bảo mật đã cô đọng lại thành ba quy tắc thép, ba đường ranh giới đỏ mà các lập trình viên không bao giờ được phép dẫm lên nếu không muốn hệ thống của mình trở thành miếng mồi ngon cho các hacker chuyên nghiệp.

Quy tắc thép thứ nhất: Phần mềm tuyệt đối không bao giờ được phép tiết lộ ra ngoài bất kỳ một thông tin phân biệt nào liên quan đến nguyên nhân sâu xa dẫn đến sự thất bại của quá trình xác thực.

Hàm giải mã dữ liệu AEAD bắt buộc phải được thiết kế để chỉ phản hồi lại đúng hai trạng thái câm lặng: Hoặc là thành công (và âm thầm nhả ra văn bản rõ), hoặc là thất bại (và đóng sập cửa mà không đưa ra bất kỳ một lời giải thích nào thêm). Hệ thống bị cấm ngặt việc đưa ra các thông báo phân biệt chi tiết như khóa mã hóa sai, số sử dụng một lần không hợp lệ, dữ liệu liên kết không khớp, bản mã bị thiếu hụt dữ liệu, hay thẻ xác thực bị từ chối – tất cả mọi lỗi lầm, dù nhỏ hay lớn, đều phải được hệ thống gom chung lại và ném ra một thông báo lỗi vô danh duy nhất.

Bất kỳ một sự rò rỉ thông tin phân biệt nào, dù chỉ là một thông báo lỗi khác màu hay một mã lỗi khác số, cũng có thể bị các tin tặc tinh ranh thu thập và sử dụng như một hệ thống oracle chỉ điểm để suy đoán ngược ra các thông tin cấu trúc của khóa bí mật hay văn bản rõ. Hãy luôn ghi nhớ rằng cuộc tấn công khai thác lỗi dự đoán phần đệm kinh điển đã từng làm chao đảo thế giới công nghệ hoàn toàn dựa trên việc các máy chủ ngây thơ phản hồi lại hai loại thông báo lỗi giải mã khác biệt nhau; và cách phòng thủ duy nhất, tối thượng nhất là phải duy trì một sự câm lặng tuyệt đối và không bao giờ phân biệt các loại lỗi.

Quy tắc thép thứ hai đánh trực diện vào các hàm toán học cấp thấp: Quá trình so sánh thẻ xác thực bắt buộc phải được thực hiện thông qua một hàm chạy với thời gian cố định bất biến. Các hàm so sánh chuỗi byte thông thường được tích hợp sẵn trong hầu hết các ngôn ngữ lập trình phổ thông hiện nay luôn được thiết kế để dừng sớm (early exit) ngay tại khoảnh khắc chúng phát hiện ra byte dữ liệu đầu tiên không trùng khớp, một nỗ lực nhằm tiết kiệm tài nguyên máy tính, nhưng lại dẫn đến một hệ quả chết người là tốc độ so sánh sẽ diễn ra nhanh hơn rất nhiều khi không có byte nào khớp và sẽ chạy chậm hơn đáng kể khi có nhiều byte ở phần đầu trùng khớp với nhau.

Lỗ hổng thời gian này là một miếng mồi béo bở cho kẻ tấn công: Chúng có thể sử dụng các phần mềm đo đạc thời gian siêu chính xác để theo dõi tốc độ phản hồi của máy chủ, từ đó áp dụng các thuật toán thống kê để suy đoán ra giá trị chính xác của từng byte dữ liệu bên trong thẻ xác thực hợp pháp, và cuối cùng là tự do giả mạo các khối bản mã mà không hề cần đến khóa bí mật.

Hàm so sánh thời gian cố định (constant – time comparison) được thiết kế để luôn luôn thực hiện việc so sánh quét qua toàn bộ tất cả các byte dữ liệu bất kể kết quả có sai lệch ngay từ đầu hay không, qua đó triệt tiêu hoàn toàn mọi nguy cơ rò rỉ thông tin thông qua các kênh biểu hiện thời gian.

Các kỹ sư phần mềm bắt buộc phải sử dụng các hàm so sánh an toàn được cung cấp sẵn từ các thư viện mật mã học uy tín (chẳng hạn như hàm _CRYPTO_memcmp_ của thư viện OpenSSL hoặc hàm _sodium_memcmp_ của thư viện libsodium); hệ thống tuyệt đối nghiêm cấm việc lập trình viên tự ý triển khai các hàm so sánh thẻ bằng các lệnh _memcmp_ thông thường của hệ điều hành hay tự viết các vòng lặp kiểm tra rẽ nhánh if – break lỏng lẻo.

Quy tắc thép thứ ba, và cũng là chốt chặn an toàn cuối cùng: Hệ thống tuyệt đối không bao giờ được phép thực thi các lệnh giải mã bản mã nếu như quá trình đối chiếu xác thực chưa trả về kết quả thành công. Trình tự vận hành của một hệ thống an toàn phải luôn luôn là: Thực hiện xác thực trước, tiến hành giải mã sau – một chân lý không có bất kỳ một trường hợp ngoại lệ nào.

Ngay cả khi trong một số tình huống đặc thù, việc tiến hành giải mã song song trước có vẻ mang lại những lợi ích to lớn về mặt hiệu năng xử lý (giúp bộ nhớ RAM tránh được việc phải lưu trữ toàn bộ khối bản mã khổng lồ), thì việc đảo lộn thứ tự đó sẽ ngay lập tức mở toang cánh cửa thành trì, mời gọi toàn bộ các lớp tấn công khai thác lỗi dự đoán phần đệm và các chiến dịch tấn công lựa chọn bản mã tàn phá hệ thống.

Trong các sơ đồ mật mã học hiện đại như AES – GCM hay ChaCha20 – Poly1305, thứ tự phòng ngự kiên cố này đã được các nhà thiết kế nhúng thẳng vào sâu bên trong cấu trúc của thuật toán và được thực thi một cách hoàn toàn tự nhiên: Chiếc thẻ xác thực luôn luôn được tính toán và kiểm duyệt trước, sau đó bộ vi xử lý mới được cấp quyền tiếp cận khối giải mã.

Tuy nhiên, đối với các sơ đồ được xây dựng theo phương pháp lắp ghép thủ công như AES – CBC kết hợp HMAC, thứ tự sống còn này hoàn toàn phụ thuộc vào lương tâm và sự cẩn trọng của người lập trình, và nó bắt buộc phải được thể hiện một cách cực kỳ tường minh và cứng rắn trong các dòng mã nguồn của ứng dụng phần mềm.

### Đánh đổi kỹ thuật và lựa chọn sơ đồ kiến trúc phù hợp

Trong thế giới của các giải pháp bảo mật, việc lựa chọn một sơ đồ mã hóa xác thực AEAD luôn là một phương trình đa biến phụ thuộc vào sự giằng co giữa ba yếu tố cốt lõi: Sức mạnh của môi trường phần cứng máy tính, các tiêu chuẩn bảo mật khắt khe của tổ chức, và khả năng chấp nhận các rủi ro liên quan đến lỗi hệ thống.

Sẽ không bao giờ tồn tại một sơ đồ thần thánh nào có khả năng giải quyết hoàn hảo mọi bài toán trên mọi mặt trận.

Thuật toán AES – 256 – GCM sẽ là sự lựa chọn không thể tuyệt vời hơn khi hội tụ đủ các điều kiện sau: Hệ sinh thái phần cứng của dự án được trang bị đầy đủ các tập lệnh tăng tốc AES – NI (phủ sóng hầu hết các dòng máy tính xách tay, hệ thống máy chủ doanh nghiệp và các mẫu điện thoại thông minh phân khúc cao cấp hiện đại); hệ thống đòi hỏi một mức thông lượng dữ liệu cực kỳ khổng lồ (phục vụ các mạng viễn thông băng thông rộng, các kho lưu trữ [đám mây](https://nhavan.vn/bai-viet/y-thuc-dam-may) mã hóa tốc độ cao); và đặc biệt là hệ thống phải được trang bị các cơ chế quản lý số sử dụng một lần hoàn hảo không tì vết (đảm bảo không bao giờ xảy ra các sự cố phần cứng gây khởi động lại đột ngột hay các lỗi phần mềm dẫn đến tái sử dụng số).

Điểm yếu chết người duy nhất của gã khổng lồ này chính là tính nhạy cảm cực độ đối với các sai lầm trong việc quản lý số sử dụng một lần – nhưng khi được nhúng vào trong các kiến trúc phần mềm được thiết kế với độ chính xác cao như hệ thống bánh răng kép (nơi mỗi khóa tin nhắn chỉ được sử dụng cho một lần truyền duy nhất), điểm yếu mang tính lý thuyết này thực chất đã bị triệt tiêu hoàn toàn và không còn tồn tại trên chiến trường thực tế.

Ở một thái cực khác, sơ đồ ChaCha20 – Poly1305 sẽ là một vị cứu tinh hoàn hảo khi các nhà phát triển phải đối mặt với các giới hạn khắc nghiệt: Hệ sinh thái phần cứng hoàn toàn vắng bóng các tập lệnh tăng tốc AES – NI (một thực trạng rất phổ biến trên các dòng điện thoại thông minh giá rẻ, các vi điều khiển công nghiệp cũ kỹ, hay các thiết bị cảm biến IoT nhỏ bé); dự án phần mềm đòi hỏi một lớp bảo vệ vững chắc hơn để chống lại các cuộc tấn công qua kênh thời gian nhắm vào bộ nhớ đệm (cache – timing attack) tinh vi hơn so với chuẩn AES thông thường; hoặc đơn giản là khi các tổ chức yêu cầu phải tự tay triển khai các thuật toán bằng mã nguồn phần mềm thuần túy mà không muốn bị phụ thuộc vào bất kỳ một bộ thư viện đồ sộ nào của bên thứ ba.

Với cùng một chuẩn mực an toàn về mặt lý thuyết toán học, sơ đồ ChaCha20 – Poly1305 có khả năng mang lại một tốc độ xử lý nhanh hơn từ hai đến bốn lần trên các nền tảng phần cứng không được tích hợp vi mạch tăng tốc chuyên dụng, biến nó trở thành một lựa chọn tối ưu về mặt chi phí và năng lượng.

Cuối cùng, các kiến trúc sư hệ thống sẽ phải tìm đến các sơ đồ mang tính phòng thủ cực đoan như AES – SIV hoặc sự kết hợp thủ công giữa AES – CBC và HMAC khi hệ thống rơi vào các hoàn cảnh bất khả kháng: Các quy trình quản lý số sử dụng một lần không thể được đảm bảo an toàn tuyệt đối do các giới hạn về mặt vật lý (ví dụ như các hệ thống phân tán với nhiều nguồn ghi dữ liệu đồng thời, các môi trường máy chủ thường xuyên phải thực hiện khôi phục dữ liệu từ các bản sao lưu cũ, hay các thiết bị IoT kém chất lượng có nguy cơ mất toàn bộ dữ liệu trạng thái bộ nhớ); hoặc khi hệ thống đòi hỏi một sự bảo đảm chắc chắn bằng toán học rằng ngay cả khi thảm họa tái sử dụng số xảy ra, tính toàn vẹn của dữ liệu vẫn phải được giữ vững tuyệt đối (chỉ [chấp nhận rủi ro](https://nhavan.vn/bai-viet/chap-nhan-rui-ro) rò rỉ một phần thông tin rằng hệ thống vừa mã hóa cùng một nội dung văn bản hai lần).

Cái giá phải trả cho mức độ an toàn phi thường này là các khối bản mã sẽ phình to thêm ít nhất mười sáu byte (đối với chuẩn SIV) và hiệu năng xử lý sẽ bị kéo chậm lại một chút. Bản đặc tả của giao thức bánh răng kép đã chủ động nhắc đến sự tồn tại của sơ đồ AES – SIV cũng chính vì những khả năng phòng ngự tuyệt vời này – mặc dù bản thân cấu trúc của hệ thống bánh răng kép đã tự miễn nhiễm với các lỗi lạm dụng số, việc cung cấp thêm tùy chọn sơ đồ SIV là một nước cờ chiến lược nhằm hỗ trợ cho các dự án triển khai trong những môi trường mạng ẩn chứa nhiều rủi ro và bất trắc cao hơn mức bình thường.

Bất luận các tổ chức lựa chọn sơ đồ thuật toán nào, có hai nguyên tắc vàng vĩnh viễn không bao giờ được phép thay đổi: Luôn luôn và bắt buộc phải sử dụng các bản triển khai mã nguồn đã được cộng đồng kiểm toán bảo mật kỹ lưỡng từ các bộ thư viện mật mã học danh tiếng (tuyệt đối cấm các hành vi tự viết lại thuật toán mã hóa), và phải đảm bảo rằng các quy trình xử lý lỗi xác thực luôn luôn tuân thủ một cách nghiêm ngặt ba quy tắc thép đã được vạch ra.

Các thống kê an ninh mạng đã chỉ ra một sự thật phũ phàng: Những lỗ hổng bảo mật liên quan đến hệ thống AEAD trong thế giới thực gần như không bao giờ bắt nguồn từ các điểm yếu toán học của bản thân thuật toán, mà chúng đều là hậu quả trực tiếp từ những sai lầm ngớ ngẩn trong khâu triển khai phần mềm – từ việc cẩu thả tái sử dụng số, sử dụng các hàm so sánh thẻ không tuân thủ thời gian cố định, cho đến sự nôn nóng giải mã văn bản trước khi quá trình xác thực hoàn tất.

## Kết luận

Hệ thống mật mã học xác thực AEAD là một khối kiến trúc tinh xảo và là thành phần thiết yếu cuối cùng đóng sập lại chuỗi bảo mật kiên cố mà các giao thức thỏa thuận khóa sơ bộ X3DH và hệ thống bánh răng kép Double Ratchet đã nhọc công xây dựng. Nếu như giao thức X3DH đảm nhận trọng trách tạo ra một khóa phiên gốc SK mang trong mình sức mạnh xác thực danh tính chéo và khả năng bảo mật chuyển tiếp vững chắc; và nếu như hệ thống Double Ratchet thực hiện nhiệm vụ chẻ nhỏ và dẫn xuất ra các khóa tin nhắn mk độc nhất cho từng luồng văn bản nhằm đảm bảo khả năng tự phục hồi an ninh sau các sự cố xâm phạm; thì hệ thống AEAD chính là lá chắn thép cuối cùng trực tiếp ôm trọn lấy nội dung thông điệp, đảm bảo bằng sức mạnh toán học rằng những dòng chữ đó vĩnh viễn không thể bị đọc lén (đáp ứng tính bí mật tuyệt đối) và hoàn toàn không thể bị xáo trộn hay chỉnh sửa mà không để lại dấu vết (đáp ứng tính toàn vẹn tuyệt đối).

Nếu hệ thống vắng bóng sự hiện diện của lớp giáp AEAD, hoặc nếu như bộ giáp này được các kỹ sư phần mềm triển khai một cách cẩu thả và sai lệch, toàn bộ các tầng bảo vệ đồ sộ và phức tạp nằm ở phía trên hệ thống sẽ ngay lập tức sụp đổ như một lâu đài cát, bất chấp việc các lý thuyết toán học nền tảng của chúng có hoàn hảo đến mức nào đi chăng nữa.

Bài học lịch sử cay đắng và đắt giá nhất được rút ra từ hàng thập kỷ phát triển thăng trầm của các hệ thống AEAD chính là: Việc cố gắng kết hợp hai tính chất mã hóa và xác thực lại với nhau là một bài toán hóc búa vô cùng tinh tế, đòi hỏi một [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) thiết kế hệ thống cẩn trọng và chặt chẽ, chứ hoàn toàn không phải là một trò chơi xếp hình đơn giản bằng cách lấy hai thuật toán tốt nhất trên thị trường rồi tùy tiện gắp bỏ và dán chúng lại với nhau.

Chỉ cần một sai lầm nhỏ bé trong việc đảo lộn thứ tự các bước kết hợp, một sự thiếu sót trong việc thiết lập các ranh giới phân tách miền dữ liệu, một sự bất cẩn khi sử dụng các hàm so sánh thẻ không đồng bộ về mặt thời gian, hay một sự ngây thơ tiết lộ các thông tin trạng thái thông qua các thông báo lỗi giải mã – bất kỳ một điểm khuyết nào trong số những sai lầm trên cũng có đủ sức mạnh để biến một hệ thống mã hóa quân sự tối tân trở thành một thảm họa lỗ hổng an ninh nghiêm trọng nhất.

Sự ra đời của hệ thống mã hóa xác thực AEAD đã giải quyết một cách triệt để và toàn diện tất cả những thách thức kỹ thuật hóc búa này bằng cách đóng gói toàn bộ sự phức tạp của các phương trình đại số vào bên trong một giao diện lập trình vô cùng đơn giản, một giao diện đã trải qua các cuộc sát hạch và phân tích hình thức toán học khắt khe nhất của giới học thuật toàn cầu, nơi mà người dùng phần mềm cuối cùng chỉ cần thực hiện đúng ba nghĩa vụ duy nhất: Bảo vệ khóa bí mật, đảm bảo số sử dụng một lần không bao giờ bị tái sử dụng, và cung cấp các khối dữ liệu liên kết chuẩn xác theo đúng ngữ cảnh giao tiếp của mạng lưới.

image: https://nhavan.org/anh/van/mat-ma-hoc-31.jpg