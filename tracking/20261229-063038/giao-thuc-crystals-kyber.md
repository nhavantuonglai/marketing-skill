---
pubDatetime: 2019-02-21T10:10:00Z
title: CRYSTALS-Kyber và chuẩn ML-KEM của NIST
description: CRYSTALS-Kyber có quan hệ gì với ML-KEM? Tìm hiểu cơ chế đóng gói khóa, tiêu chuẩn FIPS 203 và vai trò của khóa chung trong liên lạc bảo mật.
image: https://nhavan.org/anh/van/mat-ma-hoc-64.jpg
tags:
  - bao mat
  - mat ma hoc
  - khoa hoc mat ma
  - kyber
  - crystals kyber
  - ml kem
  - kem
  - post quantum
  - hau luong tu
  - module lwe
  - ntt
  - fujisaki okamoto
  - nist
  - signal protocol
  - pqxdh
  - ind cca2
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Năm 2024, NIST công bố FIPS 203, tiêu chuẩn cho cơ chế đóng gói khóa ML-KEM phát triển từ CRYSTALS-Kyber. Điều hai bên muốn có sau bước này là một bí mật chung để dùng cho các bước tiếp theo._

## Từ CRYSTALS-Kyber đến tiêu chuẩn FIPS 203

Giả sử hai ứng dụng cần thống nhất một khóa trước khi gửi tài liệu. Một cơ chế đóng gói khóa, viết tắt là KEM, giúp hai bên có được bí mật chung mà không cần chuyển chính tài liệu qua cơ chế này.

CRYSTALS-Kyber là tên phương án được nhóm tác giả gửi tới chương trình tiêu chuẩn hóa của NIST. ML-KEM là tên cơ chế trong tiêu chuẩn FIPS 203 công bố ngày 13 tháng 8 năm 2024.

Hai tên gọi có quan hệ chặt chẽ nhưng không nên dùng thay cho nhau khi nói về một phiên bản phần mềm cụ thể. Tài liệu trước khi tiêu chuẩn hoàn tất có thể mô tả phiên bản Kyber khác với ML-KEM.

Chẳng hạn, khi đọc tài liệu năm 2023 của Signal về [giao thức PQXDH](https://nhavan.vn/bai-viet/giao-thuc-pqxdh), ta gặp tên CRYSTALS-Kyber. Mốc thời gian giúp giải thích vì sao cách gọi ở đó khác tên trong tiêu chuẩn công bố sau này.

## Nền tảng toán học của CRYSTALS-Kyber

Để có thể cung cấp một lớp khiên bảo vệ bất khả xâm phạm trước sức mạnh tính toán kinh hồn của các cỗ máy điện toán lượng tử, hệ thống cơ chế đóng gói khóa CRYSTALS – Kyber không đơn thuần chỉ sử dụng một thuật toán bảo mật duy nhất, mà nó được thiết kế dựa trên sự giao thoa và lồng ghép vô cùng tinh xảo của ba tầng lý thuyết toán học chuyên sâu hoàn toàn khác biệt nhau.

Sự kiến tạo nên pháo đài mật mã học vững chắc này bắt đầu từ việc thiết lập một không gian tính toán đại số trừu tượng mang tên gọi là vành đa thức, nơi mọi dữ liệu đầu vào đều được mã hóa dưới dạng các phương trình biến số phức tạp; tiếp nối theo đó là việc ứng dụng bài toán học với lỗi trên module để tạo ra một mê cung toán học không thể giải mã nhằm thiết lập nên rào cản độ khó cơ sở cốt lõi; và cuối cùng là sự can thiệp của cơ chế biến đổi Fujisaki – Okamoto nhằm nâng cấp toàn diện mức độ an toàn của hệ thống từ khả năng chống chịu thụ động sang năng lực phòng thủ chủ động tối đa.

Ba trụ cột lý thuyết vững chãi này tương tác và bổ trợ lẫn nhau một cách vô cùng hoàn mỹ, tạo ra một cấu trúc hệ thống mã nguồn không chỉ có khả năng đối phó với những hình thái tấn công mạng máy tính truyền thống mà còn vô hiệu hóa hoàn toàn mọi chiến lược phân tích giải mã tinh vi nhất có thể xuất hiện trong một tương lai điện toán lượng tử vô định phía trước.

### Cấu trúc vành đa thức và không gian tính toán mạng lưới module

Không gian tính toán cốt lõi của hệ thống mã hóa CRYSTALS – Kyber được xây dựng một cách tinh vi dựa trên nền tảng của một cấu trúc đại số trừu tượng mang tên gọi là vành đa thức, đóng vai trò như một môi trường toán học an toàn tuyệt đối để thực thi toàn bộ các phép biến đổi mật mã phức tạp.

Cụ thể hơn, toàn bộ hệ thống này vận hành bền bỉ bên trong một vành thương có ký hiệu toán học chuyên ngành là Rq, được định nghĩa một cách chặt chẽ thông qua biểu thức đại số Zq đa thức biến X chia lấy dư cho đa thức biến X lũy thừa hai trăm năm mươi sáu cộng thêm một, đi kèm với các tham số giới hạn nền tảng vô cùng quan trọng là bậc đa thức n bằng hai trăm năm mươi sáu và hệ số modulo q bằng ba nghìn ba trăm hai mươi chín.

Mỗi một phần tử cấu thành nên không gian vành đại số này tồn tại dưới hình thái của một đa thức có bậc cao tối đa đạt đến mức hai trăm năm mươi lăm, trong đó mỗi một hệ số đơn lẻ của đa thức đều bị giới hạn nghiêm ngặt và bắt buộc phải nằm gọn bên trong một khoảng giá trị nguyên dương trải dài từ số không cho đến con số ba nghìn ba trăm hai mươi tám.

Bất kỳ một phép toán nhân đa thức nào diễn ra bên trong môi trường không gian Rq này đều phải tuân thủ một cách triệt để theo nguyên tắc đồng dư thức kép vô cùng khắt khe; điều này có nghĩa là kết quả đầu ra cuối cùng không chỉ phải được tính toán phân tích theo modulo của đa thức biến X lũy thừa hai trăm năm mươi sáu cộng thêm một, mà đồng thời toàn bộ các hệ số của nó cũng phải được thu gọn lại theo đúng tỷ lệ modulo của số nguyên tố q bằng ba nghìn ba trăm hai mươi chín.

Việc lựa chọn con số ba nghìn ba trăm hai mươi chín hoàn toàn không phải là một quyết định mang tính chất ngẫu nhiên bộc phát của các nhà khoa học, mà thực chất đó là một sự tính toán tối ưu hóa vô cùng có chủ đích nhằm mục đích đảm bảo một cách chắc chắn rằng mỗi một hệ số đa thức đều có thể được biểu diễn và nhét vừa khít hoàn hảo vào bên trong một cấu trúc dữ liệu số nguyên có kích thước đúng bằng mười hai bit trên các hệ thống bộ nhớ máy tính hiện đại.

Sự tối ưu hóa thông số đến mức cực đoan này cho phép quá trình lưu trữ vào ổ cứng và truyền tải luồng dữ liệu trên không gian mạng viễn thông diễn ra một cách vô cùng hiệu quả, bởi vì việc thực thi các phép tính toán học modulo ba nghìn ba trăm hai mươi chín trên các nền tảng bộ vi xử lý phần cứng mười sáu bit hoặc phần cứng ba mươi hai bit tiêu chuẩn sẽ tiêu tốn ít năng lượng điện và chu kỳ xung nhịp đồng hồ hơn rất nhiều so với việc phải làm việc với các hệ số nguyên có độ lớn khổng lồ cồng kềnh.

Khi tiến hành kết hợp hai tham số cốt lõi là bậc đa thức n bằng hai trăm năm mươi sáu và modulo q bằng ba nghìn ba trăm hai mươi chín lại với nhau, chúng ta có thể dễ dàng phân tích và tính toán ra được rằng mỗi một phần tử đa thức đơn lẻ cấu thành nên hệ thống cấu trúc CRYSTALS – Kyber sẽ được phần mềm hệ điều hành biểu diễn dưới dạng một khối lượng dữ liệu có kích thước vật lý không gian chính xác bằng ba trăm tám mươi bốn byte, và đây cũng chính là đơn vị đo lường lưu trữ cơ sở tối thiểu bắt buộc đối với mọi thành phần thiết lập mật mã trong toàn bộ mạng lưới giao thức truyền thông an toàn này.

Đặc tính toán học thứ hai và cũng là yếu tố mang tính chất quyết định tạo nên sự thành công vượt trội về mặt hiệu năng xung nhịp của toàn bộ nền tảng mật mã này nằm ở bản chất của đa thức giới hạn không gian tính toán. Đa thức biến X lũy thừa hai trăm năm mươi sáu cộng thêm một thực chất chính là một dạng biểu diễn cụ thể của đa thức cyclotomic thứ năm trăm mười hai, thường được giới chuyên gia toán học hàn lâm ký hiệu một cách trang trọng trong các văn bản học thuật là đa thức Phi thứ năm trăm mười hai của biến số X. Tính chất đại số vô cùng quan trọng và mang tính đột phá kỹ thuật to lớn của đa thức cyclotomic đặc biệt này nằm ở khả năng phân rã một cách hoàn hảo thành một loạt các hệ nhân tử tuyến tính mang bậc nhất khi được tiến hành tính toán trên không gian trường hữu hạn Zq, với một điều kiện ràng buộc tiên quyết là số nguyên tố q phải thỏa mãn phương trình đồng dư thức q đồng dư với số một theo hệ modulo của hai lần biến tham số n. Khi chúng ta tiến hành thực nghiệm thay thế các giá trị tham số thực tế cốt lõi của hệ thống mã hóa vào phương trình lý thuyết đại số này, bao gồm việc đặt q bằng ba nghìn ba trăm hai mươi chín và tham số n bằng hai trăm năm mươi sáu, chúng ta lập tức nhận thấy một cách rõ ràng rằng phép thử đồng dư thức ba nghìn ba trăm hai mươi chín đồng dư với số một theo hệ modulo năm trăm mười hai là hoàn toàn chính xác tuyệt đối, bởi lẽ con số ba nghìn ba trăm hai mươi chín thực chất chính là kết quả của phép toán nhân mười ba với hai trăm năm mươi sáu rồi sau đó cộng thêm một đơn vị.

Sự phân rã hệ đại số tuyệt đẹp và trọn vẹn này hoàn toàn không chỉ mang ý nghĩa chứng minh lý thuyết đơn thuần trên trang giấy, mà nó còn mở ra một cánh cửa kỹ thuật thực tiễn to lớn cho phép các kỹ sư lập trình phần mềm có thể áp dụng trực tiếp thuật toán tối ưu mang tên biến đổi số luận, một kỹ thuật toán học phân tích cấu trúc có bản chất hoàn toàn tương đương với phương pháp biến đổi Fourier nhanh nhưng được thiết kế chuyên biệt để dùng trên các trường số hữu hạn rời rạc.

Nhờ vào việc ứng dụng thành công kỹ thuật thuật toán biến đổi số luận tiên tiến này, toàn bộ thời gian trễ và khối lượng công việc thao tác tính toán cần thiết để một bộ vi xử lý máy tính thực thi trọn vẹn một phép tính nhân đa thức phức tạp đã được hệ thống cắt giảm một cách vô cùng ngoạn mục, chuyển hướng từ một độ phức tạp tính toán đa thức bậc hai với ký hiệu O của tham số n bình phương vô cùng chậm chạp và tiêu tốn tài nguyên sang một cấp độ phức tạp dạng logarit tuyến tính nhẹ nhàng hơn rất nhiều với ký hiệu O của tham số n nhân với logarit của chính tham số n đó.

Sự tối ưu hóa thuật toán mã nguồn tính toán sâu sắc và toàn diện này đã trực tiếp biến cơ chế nền tảng mã hóa này trở thành một trong những hệ thống mật mã học sở hữu tốc độ xử lý phần cứng nhanh nhất và đạt được mức hiệu suất xung nhịp cao nhất trong số toàn bộ các dự án ứng cử viên danh giá cùng tham gia vào quá trình đánh giá tiêu chuẩn hóa bảo mật trên quy mô toàn cầu.

image: https://nhavan.org/anh/van/mat-ma-hoc-64.jpg

Khối xây dựng kiến trúc kỹ thuật cuối cùng để hoàn thiện nên không gian toán học phức tạp của hệ thống mật mã này chính là cấu trúc mạng lưới module, một hệ thống lưới đa chiều phức tạp được kiến tạo một cách tinh xảo từ các tổ hợp khối ma trận và các dải vector mà trong đó mỗi một thành phần cấu trúc đơn lẻ đều là một đa thức trọn vẹn thuộc về không gian vành thương Rq.

Kích thước và quy mô mở rộng thực tế của toàn bộ cấu trúc mạng lưới bảo mật này hoàn toàn không bị đóng đinh cố định mà được hệ thống điều khiển một cách vô cùng linh hoạt thông qua một biến số tham số có ký hiệu là k, đóng vai trò sống còn như một chiếc van điều áp quyết định trực tiếp đến sức mạnh phòng thủ kiên cố của toàn bộ hệ thống tổng thể.

Khi đi sâu vào nghiên cứu phân tích biến thể mã hóa vô cùng mạnh mẽ và tối tân nhất của hệ thống mạng lưới mang tên gọi CRYSTALS – Kyber phiên bản một nghìn không trăm hai mươi tư, vốn dĩ cũng chính là bộ cấu hình tiêu chuẩn an toàn cao nhất được Giao thức Diffie – Hellman mở rộng hậu lượng tử tin tưởng lựa chọn tuyệt đối làm tham số mặc định, biến tham số k này được các chuyên gia kiến trúc sư thiết lập mặc định ở giá trị bằng bốn.

Con số bốn này mang một hàm ý quy chuẩn toán học vô cùng rõ ràng và chặt chẽ: Toàn bộ các dải vector đại diện cho hệ thống dữ liệu khóa mật mã đều sẽ luôn luôn chứa đúng bốn thành phần đa thức hoạt động độc lập, và mọi khối cấu trúc ma trận biến đổi định tuyến cốt lõi đều được thiết kế dưới định dạng một lưới hình vuông có kích thước trải dài bốn nhân bốn phần tử cấu thành.

Toàn bộ các thực thể gói dữ liệu nhạy cảm nhất của một phiên liên lạc truyền thông an toàn, bao gồm toàn bộ cấu trúc định hình khóa công khai dùng để mã hóa thông điệp, hệ thống khóa riêng tư dùng để giải mã tệp tin và cả các đoạn bản mã khối dữ liệu đang truyền tải lơ lửng trên không gian mạng viễn thông, rốt cuộc đều tồn tại và được hệ điều hành nhìn nhận dưới hình thức là các tập hợp vector hoặc ma trận nằm gọn gàng bên trong không gian toán học vành thương Rq lũy thừa biến tham số k này.

Sự tinh tế mang tính ứng dụng thực tiễn kỹ thuật cao của hệ thống cấu trúc mạng lưới module này nằm trọn vẹn ở tính chất tỷ lệ thuận tuyệt đối giữa kích thước dung lượng vật lý của các khối dữ liệu mật mã truyền tải, hiệu suất thời gian xử lý tính toán thực thi của hệ linh kiện vi xử lý và mức độ bảo mật đề kháng tổng thể chống lại các cuộc tấn công hệ thống chuyên nghiệp.

Bằng cách chủ động gia tăng giá trị của biến tham số k trong cấu hình, hệ thống sẽ tự động mở rộng không gian ma trận biến đổi tính toán, khiến cho các phần mềm rà quét tấn công giải mã của tin tặc phải trực tiếp đối mặt với một khối lượng công việc xác suất thống kê tăng lên theo cấp số nhân vô cùng khổng lồ, qua đó lý giải một cách vô cùng rõ ràng và mang tính học thuật thuyết phục cao lý do tại sao biến thể cấu trúc phiên bản một nghìn không trăm hai mươi tư lại có khả năng xuất sắc vượt qua các bài kiểm tra và đạt được Cấp độ bảo vệ thứ năm theo bảng tiêu chuẩn phân loại khắt khe của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ, bỏ xa và vượt trội hoàn toàn so với biến thể phiên bản năm trăm mười hai vốn dĩ chỉ khiêm tốn đạt được ngưỡng tiêu chuẩn an toàn ở Cấp độ bảo vệ thứ nhất cơ bản.

### Module-LWE trong thiết kế Kyber

Tên Module-LWE thường xuất hiện bên cạnh [Learning With Errors](https://nhavan.vn/bai-viet/bai-toan-learning-with-errors). Để đọc đúng tài liệu, cần phân biệt tên bài toán, tên cơ chế đóng gói khóa và số hiệu tiêu chuẩn. FIPS 203 là số hiệu văn bản của NIST, không phải tên một bài toán.

Toàn bộ sinh mệnh bảo mật và tính toàn vẹn hệ thống của cấu trúc CRYSTALS – Kyber được đặt cược và dựa dẫm hoàn toàn vào một giả định khoa học toán học vô cùng vững chắc, đó là niềm tin tuyệt đối vào việc bài toán học với lỗi trên module thực sự là một rào cản tính toán cực kỳ khó khăn và không thể bị giải quyết triệt để bởi bất kỳ một hệ thống thuật toán hiện đại nào.

Bài toán đại số học phức tạp này thực chất chính là một phiên bản mở rộng cấu trúc module nâng cao của bài toán học với lỗi nguyên thủy, một công trình nghiên cứu lý thuyết mật mã vô cùng nổi tiếng do nhà khoa học máy tính Oded Regev đề xuất và công bố rộng rãi trước cộng đồng học thuật thế giới vào năm hai ngàn không trăm lẻ năm.

Trong khuôn khổ đánh giá hệ thống phân tích bảo mật của kiến trúc cơ chế đóng gói khóa này, phiên bản quyết định của bài toán học với lỗi trên module đã được các chuyên gia trực tiếp đưa ra để thử thách giới hạn hệ thống, bằng cách đặt ra một câu hỏi nhận dạng xác suất thống kê vô cùng hóc búa đối với bất kỳ một hệ máy tính siêu cấp nào.

Cụ thể hơn, bộ đề bài toán học này cung cấp cho hệ thống một khối lượng dữ liệu bao gồm một ma trận ngẫu nhiên ký hiệu là A thuộc về không gian vành thương Rq lũy thừa k nhân k, một dải vector dữ liệu ký hiệu là b thuộc về không gian vành thương Rq lũy thừa k, và một hệ số phân phối biến số lỗi ký hiệu bằng chữ cái Hy Lạp là chi, sau đó đưa ra yêu cầu khắt khe buộc hệ thống phải tiến hành phân biệt một cách rõ ràng giữa hai trường hợp giả định hoàn toàn khác biệt nhau.

Trường hợp giả định thứ nhất là khi vector b thực chất chính là kết quả của phương trình tính toán ma trận A nhân với một vector bí mật s cộng thêm một vector biến số lỗi nhỏ e, trong đó toàn bộ vector bí mật s và vector lỗi e đều được hệ thống máy tính âm thầm lấy mẫu trích xuất ra từ phân phối lỗi chi chuyên biệt.

Trường hợp giả định thứ hai hoàn toàn đối lập là khi vector b chỉ đơn thuần là một dải vector dữ liệu hoàn toàn ngẫu nhiên và có tính chất phân phối đồng đều trên toàn bộ không gian số, không hề chứa đựng bất kỳ một quy luật liên kết đại số nào ẩn giấu bên trong.

Nếu như bài toán nhận diện xác suất này thực sự được giới học thuật chứng minh là đủ độ khó, tức là khi hoàn toàn không thể tồn tại bất kỳ một thuật toán đa thức máy tính nào có đủ năng lực tính toán để phân biệt chính xác được hai trường hợp kể trên, thì hệ thống cấu trúc khóa công khai của giao thức bao gồm ma trận A và kết quả phương trình vector b sẽ luôn luôn trông giống như một chuỗi dữ liệu ngẫu nhiên vô nghĩa đối với bất kỳ một kẻ tấn công nghe lén nào không nắm giữ trong tay dải vector bí mật s, qua đó xuất sắc đảm bảo được tính bí mật riêng tư tuyệt đối cho luồng thông tin truyền tải.

Tuy nhiên, đặc điểm lý thuyết mang ý nghĩa trọng đại nhất và tạo nên giá trị học thuật vô giá của bài toán này không nằm ở sự phức tạp của các phương trình đại số biểu diễn, mà nó nằm trọn vẹn ở việc giới khoa học đã chứng minh thành công sự tồn tại của một quá trình quy giảm trường hợp xấu nhất đi từ bài toán học với lỗi trên module quay ngược trở về bài toán vector ngắn nhất trên hệ thống cấu trúc mạng lưới module.

Bài toán truy tìm dải vector ngắn nhất này là một bài toán nền tảng cốt lõi yêu cầu hệ thống phải phân tích và tìm ra được một vector có chiều dài khoảng cách vật lý ngắn nhất tồn tại bên trong một cấu trúc mạng lưới module bất kỳ, một thử thách đại số học trừu tượng đã được cộng đồng các nhà nghiên cứu toán học trên thế giới tập trung nghiên cứu miệt mài trong suốt nhiều thập kỷ ròng rã nhưng cho đến tận thời điểm hiện tại vẫn hoàn toàn chưa có một thuật toán máy tính hiệu quả nào, kể cả là các cỗ máy tính lượng tử tiên tiến nhất, được nhân loại biết đến để có thể giải quyết được nó.

Công trình nghiên cứu chứng minh quy giảm toán học mang tính chất lịch sử này, được phối hợp thực hiện và công bố bởi bộ ba nhà khoa học mật mã hàng đầu thế giới bao gồm Vadim Lyubashevsky, Chris Peikert và Oded Regev, đã đưa ra một lời đảm bảo khoa học chắc chắn như đinh đóng cột về nền tảng an ninh của toàn bộ hệ thống.

Sự đảm bảo toán học này tuyên bố một cách mạnh mẽ rằng: Nếu như trong một tương lai xa xôi nào đó bất ngờ tồn tại một hệ thống thuật toán máy móc siêu cấp có khả năng phá vỡ thành công bài toán học với lỗi trên module ở bất kỳ một phiên bản cấu hình thông số kỹ thuật nào, thì hệ thống thuật toán giải mã siêu việt đó cũng sẽ lập tức có khả năng giải quyết một cách trọn vẹn bài toán vector ngắn nhất trong trường hợp tồi tệ và xấu nhất trên các cấu trúc mạng lưới toán học tương ứng.

Tính chất quy giảm trường hợp xấu nhất này là một viên ngọc vô cùng hiếm có và cực kỳ quý giá trong bầu trời lý thuyết nghiên cứu mật mã học hiện đại, bởi vì nó đóng vai trò như một cỗ máy biến áp lý luận, trực tiếp chuyển hóa toàn bộ nền tảng đảm bảo mức độ bảo mật của hệ thống phần mềm đi từ một giả thuyết chủ quan mong manh sang một bộ bằng chứng suy luận toán học hình thức cực kỳ vững chắc.

Thay vì chỉ dựa vào niềm tin mù quáng rằng chưa có một đội ngũ tin tặc cụ thể nào trên thế giới tìm ra được phương pháp tấn công hiệu quả, hệ thống giờ đây được bảo chứng bằng một định lý khoa học chặt chẽ rằng nếu thực sự có một nhóm kẻ tấn công nào đó có thể bẻ khóa được hệ thống mã nguồn này, thì họ cũng đồng thời sẽ phải giải quyết thành công luôn cả một bài toán trường hợp xấu nhất vốn dĩ đã từng được giới học thuật thế giới nghiên cứu mổ xẻ vô cùng rộng rãi và tuyệt vọng bế tắc trong suốt nửa thế kỷ qua.

Để có thể hiện thực hóa bài toán lý thuyết thành một hệ thống mã nguồn khả thi hoạt động mượt mà trên các thiết bị vi tính, hệ số phân phối lỗi chi bên trong cấu trúc của CRYSTALS – Kyber đã được các kỹ sư phần mềm thiết kế chuyên biệt theo dạng cấu trúc phân phối nhị thức trung tâm, thay vì sử dụng mô hình phân phối lỗi Gaussian liên tục truyền thống vốn luôn bị giới hạn bởi yêu cầu đòi hỏi một mức độ tính toán độ chính xác số học cực kỳ cao và tiêu tốn quá nhiều tài nguyên hệ thống.

Cụ thể hơn khi đi sâu vào quá trình lập trình phân tích, hệ số dữ liệu lỗi bên trong lõi cấu trúc của phiên bản cấu hình một nghìn không trăm hai mươi tư được vi xử lý tạo ra một cách vô cùng tự động thông qua việc thực thi tính toán phương trình đại số trừu tượng bao gồm tổng của các bit b thứ nhất, b thứ hai, b thứ ba và b thứ tư, sau đó đem trừ đi tổng của các bit b thứ năm, b thứ sáu, b thứ bảy và b thứ tám.

Trong phương trình tính toán ngẫu nhiên này, mỗi một biến số b thành phần đều là một đơn vị bit ngẫu nhiên hoàn toàn độc lập, qua đó hệ thống sẽ thành công tạo ra một đường cong phân phối nhị thức trung tâm có khả năng giới hạn chặt chẽ toàn bộ các giá trị kết quả nằm gọn gàng bên trong một khoảng an toàn từ âm bốn cho đến dương bốn.

Đặc điểm hình thái phân phối xác suất thống kê đặc trưng của phương trình này đảm bảo rằng giá trị số không sẽ luôn luôn là kết quả phổ biến và xuất hiện với tần suất dày đặc nhất, trong khi các giá trị nằm ở phía hai đầu biên cực đoan lớn hơn sẽ trở nên vô cùng hiếm gặp và có xác suất xuất hiện cực kỳ thấp.

Sự tinh tế và khéo léo trong nghệ thuật thiết kế thông số mô hình phân phối lỗi này nằm ở việc nó đã xuất sắc đạt được một trạng thái điểm cân bằng hoàn hảo tuyệt đối: Hệ số lỗi sinh ra vừa đủ độ nhỏ bé mỏng manh để có thể đảm bảo quá trình thực thi giải mã thông điệp diễn ra một cách chính xác tuyệt đối mà không bao giờ vô tình làm thay đổi hay làm sai lệch đi các cấu trúc bit thông tin quan trọng sống còn, nhưng đồng thời nó cũng phải mang một khối lượng dữ liệu lỗi vừa đủ độ lớn để có thể đảm bảo một cách chắc chắn rằng bài toán học với lỗi trên module vẫn duy trì được độ khó giải mã toán học tối đa trước những nỗ lực phân tích của tin tặc.

Bởi lẽ, nếu như lượng biến số lỗi được bơm vào hệ thống mang một giá trị quá đỗi nhỏ bé và không đủ mức độ hỗn loạn cần thiết, các hệ thống thuật toán phân tích khai thác cấu trúc mạng lưới hiện đại tinh vi của những nhóm tin tặc chuyên nghiệp sẽ có thể vô cùng dễ dàng bóc tách lớp mặt nạ che đậy dữ liệu, khai thác triệt để những lỗ hổng quy luật để từ đó phá vỡ hoàn toàn bức tường thành bảo vệ toàn vẹn luồng thông tin truyền tải nhạy cảm của toàn bộ cơ chế mã hóa.

### Vai trò của phép biến đổi Fujisaki và Okamoto

Nếu chỉ dừng lại ở khối kiến trúc nguyên thủy cơ sở, hệ thống giao thức CRYSTALS – Kyber, hay còn được các kỹ sư lập trình nội bộ định danh kỹ thuật bằng ký hiệu là hệ mã hóa khóa công khai Kyber chấm CPA, mới chỉ khiêm tốn đạt được một ngưỡng tiêu chuẩn an toàn bảo mật ở mức độ cơ bản mang tên không thể phân biệt dưới tấn công bản rõ lựa chọn.

Mức độ bảo vệ phòng thủ thụ động này chỉ thực sự tỏ ra an toàn và phát huy hiệu quả khi hệ thống phải đối mặt với những kẻ tấn công mang tính chất thụ động truyền thống, tức là những kẻ chỉ có đặc quyền được tùy ý lựa chọn các đoạn bản rõ văn bản thuần túy để yêu cầu hệ thống thực hiện mã hóa, nhưng lại hoàn toàn bị tước bỏ đi đặc quyền truy cập hay khả năng truy vấn vào hệ thống sấm truyền giải mã hộp đen.

Tuy nhiên, trong môi trường không gian mạng internet thực tiễn luôn đầy rẫy sự hỗn loạn và những mối đe dọa thường trực, một hệ thống liên lạc bảo mật tối tân đòi hỏi phải đạt được một cấp độ an toàn cao hơn rất nhiều, cụ thể là ngưỡng tiêu chuẩn bảo mật không thể phân biệt dưới tấn công bản mã lựa chọn thích ứng.

Ở cấp độ an toàn tuyệt đối này, hệ thống thuật toán bắt buộc phải đảm bảo được tính bí mật của thông tin ngay cả trong những kịch bản ác mộng tồi tệ nhất, khi mà các thế lực kẻ tấn công chủ động có khả năng và quyền lực tùy ý truy vấn vào hệ thống sấm truyền giải mã để giải quyết hàng loạt các đoạn bản mã giả mạo trước khi chúng trực tiếp nhận được khối bản mã thách thức mang tính quyết định cuối cùng.

Để có thể thực hiện thành công bước nhảy vọt ngoạn mục về mặt cấp độ bảo mật chống lại các cuộc tấn công chủ động tinh vi này, hệ thống giao thức mã hóa đã quyết định áp dụng một cách toàn diện cơ chế biến đổi Fujisaki – Okamoto cực kỳ nổi tiếng, một công cụ toán học tối tân đã được các chuyên gia tinh chỉnh và thiết kế điều chỉnh vô cùng cẩn trọng để có thể hoạt động hoàn hảo trong một môi trường chịu sự đe dọa của mạng lưới điện toán lượng tử.

Cơ chế hoạt động cốt lõi của biến đổi Fujisaki – Okamoto khi được đặt trong khuôn khổ của mô hình sấm truyền ngẫu nhiên vận hành dựa trên một nguyên tắc ràng buộc dữ liệu mật mã học vô cùng nghiêm ngặt, trực tiếp can thiệp và tái cấu trúc lại toàn bộ quy trình thiết lập mã hóa và giải mã thông tin truyền tải.

Theo nguyên tắc quy định thiết kế này, trước khi thiết bị phần cứng của người gửi có thể chính thức gửi đi khối bản mã dữ liệu cuối cùng vào đường truyền, phần mềm hệ thống bắt buộc phải thực hiện một thao tác cam kết ràng buộc dữ liệu với bản rõ nguyên thủy bằng cách đưa toàn bộ nội dung bản rõ đó chạy qua một chuỗi các hàm băm toán học phức tạp một chiều.

Khi đó, khối lượng bản mã dữ liệu đầu ra không còn được hệ thống tạo ra một cách hoàn toàn phụ thuộc vào các nguồn dữ liệu sinh số ngẫu nhiên thuần túy như các hệ thống truyền thống nữa, mà thay vào đó nó được thiết kế xác định một cách cực kỳ chặt chẽ từ chính nội dung của bản rõ thông điệp kết hợp với kết quả băm dữ liệu vừa thu được; đồng thời, một khối thẻ xác thực mã xác thực thông điệp cũng sẽ tự động được hệ thống tính toán và đính kèm dựa trên cả bản mã lẫn bản rõ.

Điểm mấu chốt tạo nên sức mạnh phòng ngự chủ động của quy trình này nằm ở giai đoạn thiết bị nhận tiến hành giải mã: Thay vì chỉ đơn giản ngây thơ thực thi hàm giải mã và lập tức trả về kết quả cho hệ thống như trước đây, hệ thống sấm truyền giải mã sẽ chỉ tiến hành giải mã khối bản mã nhận được để thu hồi về bản rõ tạm thời, sau đó hệ thống sẽ tiếp tục băm lại khối bản rõ vừa thu được này và tiến hành một bước kiểm tra đối chiếu mã hóa lại.

Hệ thống phần mềm sẽ nghiêm khắc kiểm tra xem liệu khối bản mã được tái tạo lại từ bản rõ vừa giải mã đó có hoàn toàn trùng khớp từng bit dữ liệu với khối bản mã gốc vừa được gửi đến từ mạng lưới viễn thông hay không.

Nếu như hệ thống phát hiện ra bất kỳ một sự sai lệch nào dù là nhỏ bé nhất trong quá trình kiểm tra đối chiếu mã hóa lại, hệ thống sấm truyền giải mã sẽ lập tức kích hoạt cơ chế từ chối xử lý một cách dứt khoát và tuyệt đối không bao giờ trả về bất kỳ một bit thông tin hữu ích nào liên quan đến nội dung ẩn chứa bên trong khối bản mã đó.

Cơ chế từ chối trả lời cực kỳ lạnh lùng và nghiêm ngặt này đóng vai trò như một bức tường lửa cách ly thông tin, ngăn chặn triệt để mọi nỗ lực của những kẻ tấn công bản mã lựa chọn thích ứng đang muốn lợi dụng sự phản hồi của hệ thống sấm truyền giải mã để tiến hành thu thập, thăm dò và chắp vá các mảnh ghép thông tin dữ liệu phục vụ cho mục đích bẻ khóa tấn công hệ thống lưới mạng.

Sự tinh xảo và sắc bén về mặt nghệ thuật lập trình hệ thống mật mã của phiên bản cơ chế biến đổi Fujisaki – Okamoto được áp dụng bên trong cấu trúc cốt lõi của CRYSTALS – Kyber còn được minh họa một cách vô cùng rực rỡ thông qua việc hệ thống này sử dụng một kỹ thuật đánh lừa phân tích vô cùng tinh vi mang tên gọi là giải mã từ chối ngầm.

Thay vì thực hiện hành vi trả về một thông báo mã lỗi hệ thống trực tiếp và rõ ràng mỗi khi phần mềm tự động phát hiện ra một khối bản mã không hợp lệ bị kẻ tấn công can thiệp trên đường truyền, hệ thống sấm truyền giải mã sẽ âm thầm thực thi việc tính toán và trả về một khối lượng giá trị chuỗi số hoàn toàn ngẫu nhiên giả mạo nhưng lại được xác định cấu trúc một cách vô cùng chặt chẽ.

Khối giá trị ngẫu nhiên giả mạo này được vi xử lý tính toán ra bằng cách sử dụng trực tiếp các hàm băm phức tạp lên chính khối bản mã lỗi đó kết hợp với một giá trị khóa bí mật z cực kỳ nhạy cảm luôn được cất giấu sâu thẳm bên trong phân vùng an toàn của thiết bị.

Cơ chế ngụy trang thông tin từ chối ngầm này đảm bảo một cách chắc chắn tuyệt đối rằng kẻ thù tấn công theo dõi đường truyền sẽ vĩnh viễn không bao giờ có thể tự mình phân biệt được sự khác nhau giữa một trường hợp hệ thống tiếp nhận một bản mã không hợp lệ bị lỗi cố ý với một trường hợp hệ thống tiếp nhận một bản mã hoàn toàn hợp lệ nhưng lại giải mã ra một đoạn bản rõ mà kẻ tấn công đó hoàn toàn không hề nắm quyền kiểm soát.

Nguyên nhân lý giải cho sự mù mờ thông tin này vô cùng đơn giản nhưng lại cực kỳ hiệu quả: Đối với con mắt quan sát phân tích mã độc của kẻ tấn công, đầu ra hệ thống trong cả hai trường hợp kể trên đều luôn luôn hiển thị và trông giống hệt như những chuỗi giá trị số liệu ngẫu nhiên vô nghĩa, hoàn toàn không mang theo bất kỳ một manh mối logic đại số nào để có thể tiến hành truy vết.

Kỹ thuật phòng thủ từ chối ngầm che đậy thông tin này đóng một vai trò đặc biệt sống còn và quan trọng đến mức không thể thay thế khi hệ thống được đưa vào đánh giá hoạt động trong khuôn khổ lý thuyết của mô hình sấm truyền ngẫu nhiên lượng tử, nơi mà những kẻ tấn công khai thác lỗi có quyền năng sử dụng các trạng thái tính toán lượng tử siêu vị để tiến hành truy vấn hàng loạt vào hệ thống sấm truyền giải mã.

Nếu hệ thống áp dụng cơ chế từ chối rõ ràng bằng mã lỗi trực diện, nó sẽ lập tức làm rò rỉ ra bên ngoài một khối lượng thông tin trạng thái lượng tử vô cùng tinh tế, tạo ra lỗ hổng chí mạng, nhưng việc áp dụng cơ chế từ chối ngầm đã xuất sắc ngăn chặn triệt để được mọi sự rò rỉ tinh vi đó, biến bằng chứng bảo mật hình thức trong mô hình lượng tử trở thành một trong những điểm mạnh kỹ thuật chói lọi và tự hào nhất của thiết kế cấu trúc mạng lưới module này so với hàng loạt các đối thủ ứng cử viên thiết kế khác từng tham gia tranh tài trong cuộc thi của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ.

## Các thành phần của cơ chế đóng gói khóa

Để có thể hiện thực hóa những khái niệm lý thuyết đại số trừu tượng phức tạp và các cơ chế bảo mật tối tân thành một hệ thống mã nguồn phần mềm có khả năng vận hành trơn tru trên các thiết bị máy tính thực tế, hệ thống cơ chế đóng gói khóa CRYSTALS – Kyber được các chuyên gia kiến trúc sư chia nhỏ và cấu trúc hóa thành ba thuật toán thành phần hoạt động độc lập nhưng liên kết vô cùng chặt chẽ với nhau.

image: https://nhavan.org/anh/van/giao-thuc-crystals-kyber-01.jpg

Ba thuật toán cốt lõi này bao gồm: Thuật toán tạo khóa, thuật toán đóng gói dữ liệu và thuật toán giải gói thông tin, mỗi một khâu đều đóng một vai trò chuyên biệt và không thể thay thế trong việc thiết lập nên một kênh liên lạc an toàn tuyệt đối.

Việc thấu hiểu một cách tường tận, chính xác và sâu sắc cơ chế vận hành chi tiết của từng thuật toán thành phần này chính là điều kiện tiên quyết mang tính chất bắt buộc đối với bất kỳ một nhà nghiên cứu an ninh mạng nào muốn nắm bắt trọn vẹn lý do tại sao nền tảng mạng lưới module này lại có khả năng cung cấp một mức độ an toàn hoàn hảo trước các cuộc tấn công lượng tử, cũng như cách thức mà nó được tinh chỉnh để có thể tích hợp một cách mượt mà vào bên trong Giao thức Diffie – Hellman mở rộng hậu lượng tử.

image: https://nhavan.org/anh/van/giao-thuc-crystals-kyber-02.jpg

Thông qua việc phân tích kỹ lưỡng các bước xử lý mật mã tại mỗi giai đoạn, chúng ta có thể dễ dàng nhận thấy sự tinh tế trong tư duy thiết kế của đội ngũ phát triển, nơi mà mọi phép tính toán học đều được cân nhắc kỹ lưỡng nhằm mục tiêu tối thượng là đạt được điểm cân bằng hoàn mỹ nhất giữa việc thu nhỏ kích thước lưu trữ dữ liệu, tăng cường tốc độ xung nhịp xử lý của hệ thống phần cứng và tối đa hóa khả năng phòng ngự chủ động trước các mối đe dọa không gian mạng tiềm ẩn.

## Thuật toán tạo khóa và chiến lược tối ưu hóa không gian lưu trữ dữ liệu

Thuật toán tạo khóa của hệ thống CRYSTALS – Kyber đóng vai trò như một điểm khởi thủy nền tảng, chịu trách nhiệm chính trong việc sinh ra một cặp khóa [mật mã bất đối xứng](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) bao gồm một khóa công khai để phân phối rộng rãi trên mạng lưới và một khóa riêng tư được cất giấu nghiêm ngặt tại thiết bị phần cứng nội bộ.

Quy trình toán học phức tạp này bắt đầu bằng việc hệ thống phần mềm sẽ yêu cầu tiếp nhận một chuỗi dữ liệu hạt giống đầu vào vô cùng ngẫu nhiên, được trích xuất trực tiếp từ các nguồn tạo số ngẫu nhiên có chất lượng mật mã học ở mức độ cao nhất của hệ điều hành máy tính; sau đó, toàn bộ chuỗi hạt giống nguyên thủy này sẽ được đưa qua bộ lọc của hàm băm an toàn thế hệ thứ ba phiên bản năm trăm mười hai bit để tiến hành phân tách ra thành hai chuỗi giá trị độc lập biệt lập nhau hoàn toàn, được giới chuyên môn ký hiệu bằng hai ký tự Hy Lạp là rô và xích ma.

Chuỗi giá trị rô thứ nhất được hệ thống thuật toán chỉ định chuyên biệt để làm tham số đầu vào cho quá trình khởi tạo ra ma trận A, một ma trận toán học khổng lồ nằm trong không gian vành thương Rq lũy thừa k nhân k thông qua một cơ chế lấy mẫu xác định vô cùng chặt chẽ; trong khi đó, chuỗi giá trị xích ma thứ hai lại được vi xử lý trung tâm sử dụng để tiến hành lấy mẫu ngẫu nhiên sinh ra dải vector bí mật s và dải vector lỗi e tuân theo đúng quy chuẩn của hàm phân phối nhị thức trung tâm.

Kết quả của hệ phương trình đại số cộng các vector lỗi này với tích số ma trận sẽ cho ra đời dải vector t, cấu thành nên một nửa vô cùng quan trọng của chiếc khóa công khai sẽ được phần mềm đóng gói hoàn chỉnh ngay sau đó.

Tuy nhiên, dưới lăng kính phản biện của các chuyên gia phân tích hệ thống bộ nhớ, việc phải liên tục khởi tạo và thao tác với các ma trận đa thức khổng lồ như vậy chắc chắn sẽ trực tiếp gây ra một sự lãng phí tài nguyên bộ nhớ truy cập ngẫu nhiên vô cùng khủng khiếp nếu như không có bất kỳ một giải pháp can thiệp kỹ thuật nào được áp dụng kịp thời.

(Ρ, σ) ← G(seed) – G là hàm băm SHA3 – 512

A ← Sam(ρ) – Lấy mẫu ma trận A ∈ Rq^(k×k) từ ρ

(S, e) ← Sam(σ, η₁) – Lấy mẫu vector bí mật s và lỗi e từ χ_η₁

T ← A·s + e – Tính khóa công khai t

Pk = (t, ρ) – Khóa công khai: T và seed tạo A

Sk = (s, pk, H(pk), z) – Khóa riêng: S cùng thông tin để giải mã

Chính vì nhận thức được rào cản kỹ thuật to lớn đó, các nhà phát triển hệ thống mật mã đã áp dụng một chiến lược tối ưu hóa cấu trúc dữ liệu vô cùng thông minh và mang tính đột phá cao: Thay vì phải trực tiếp lưu trữ toàn bộ khối lượng dữ liệu khổng lồ của ma trận A vào bên trong cấu trúc của khóa công khai, phần mềm ứng dụng sẽ chỉ tiến hành lưu trữ và truyền tải duy nhất chuỗi dữ liệu hạt giống rô vô cùng nhỏ gọn đi kèm với dải vector tính toán t. Bằng cơ chế nén dữ liệu xác định này, bất kỳ một thiết bị máy tính cá nhân nào trên mạng internet khi nhận được chuỗi hạt giống rô đều hoàn toàn có đầy đủ khả năng tự mình tính toán và tái tạo lại được một bản sao ma trận A giống hệt nguyên bản y đúc đến từng bit dữ liệu thông qua việc chạy lại thuật toán lấy mẫu xác định tiêu chuẩn, qua đó trực tiếp giúp hệ thống cắt giảm được một khối lượng khổng lồ không gian lưu trữ và băng thông truyền tải mạng viễn thông vô tuyến.

Cụ thể hơn, nếu không có cơ chế tái tạo xác định này, việc lưu trữ trực tiếp mười sáu khối đa thức khổng lồ của tham số k bằng bốn sẽ tiêu tốn một lượng bộ nhớ vô cùng lớn; nhưng nhờ vào thuật toán tối ưu này, kích thước vật lý của một chiếc khóa công khai thuộc biến thể phiên bản một nghìn không trăm hai mươi tư rốt cuộc chỉ gói gọn lại trong một dung lượng khiêm tốn là 1568 byte, một con số bao gồm 32 byte của chuỗi hạt giống kết hợp với cấu trúc đa thức của dải vector t. Mặc dù nếu đem ra so sánh trực tiếp, kích thước 1568 byte này hiển nhiên vẫn to lớn và cồng kềnh hơn rất nhiều so với dung lượng siêu nhỏ bé chỉ vỏn vẹn 32 byte của các hệ thống khóa sử dụng đường cong elliptic tiêu chuẩn, nhưng nó lại thể hiện một sự ưu việt nhỏ gọn vượt bậc và hoàn toàn ăn đứt so với các hệ thống mật mã khóa công khai truyền thống đang thịnh hành trên thị trường nếu phải đặt chúng trên cùng một bàn cân so sánh ở mức độ bảo mật tương đương, chẳng hạn như hệ thống khóa công khai Rivest – Shamir – Adleman phiên bản mười lăm nghìn ba trăm sáu mươi bit khổng lồ.

Ở một khía cạnh kỹ thuật phức tạp khác, cấu trúc kết cấu nội bộ của chiếc khóa riêng tư lại được các chuyên gia kiến trúc sư thiết kế theo một triết lý lưu trữ dữ liệu hoàn toàn khác biệt, chứa đựng bên trong nó hàng loạt các thành phần toán học vô cùng thiết yếu bao gồm: Dải vector bí mật s dùng cho khâu giải mã dữ liệu trực tiếp, toàn bộ cấu trúc của khóa công khai tương ứng, chuỗi giá trị băm của chiếc khóa công khai đó, và cuối cùng là một chuỗi giá trị ngẫu nhiên bí mật mang ký hiệu z dùng để kích hoạt cơ chế từ chối ngầm.

Việc hệ thống quyết định nhúng toàn bộ cấu trúc của khóa công khai vào sâu bên trong phân vùng dữ liệu của khóa riêng tư là một nước cờ lập trình có chủ đích vô cùng sâu sắc, đảm bảo một cách chắc chắn tuyệt đối rằng thiết bị phần mềm đảm nhận nhiệm vụ giải gói thông tin sẽ luôn luôn có sẵn trong tay mọi nguồn tài nguyên dữ liệu cần thiết để có thể lập tức thực thi cơ chế kiểm tra đối chiếu mã hóa lại của quy trình biến đổi Fujisaki – Okamoto mà không bao giờ cần phải lãng phí thời gian trễ mạng để truy xuất hay yêu cầu bổ sung trạng thái bộ nhớ từ bên ngoài.

Đứng từ một góc độ lý luận phân tích hiệu năng hệ thống phần mềm, một số nhà nghiên cứu có thể đưa ra luận điểm phản biện rằng việc lưu trữ lặp lại toàn bộ khóa công khai bên trong khóa riêng tư là một hình thái dư thừa dữ liệu không đáng có, làm phình to kích thước vật lý của tệp tin khóa riêng tư lên một cách đáng kể; tuy nhiên, sự đánh đổi cấu trúc này lại mang đến một lợi ích thực tiễn to lớn không thể chối cãi về mặt tăng tốc độ tính toán phần cứng máy tính.

Bởi lẽ, trong các môi trường hoạt động yêu cầu khả năng đáp ứng thông lượng mạng viễn thông cực kỳ cao như các hệ thống máy chủ định tuyến trung tâm phân phối tin nhắn, việc vi xử lý có thể lập tức trích xuất ngay các tham số mã hóa công khai trực tiếp từ bộ nhớ đệm nội bộ cục bộ để phục vụ cho thao tác kiểm tra mã xác thực mà không phải thực hiện lệnh truy vấn cơ sở dữ liệu sẽ giúp toàn bộ tiến trình giải gói thông điệp được rút ngắn thời gian xử lý xuống mức tính bằng mili – giây, qua đó củng cố vững chắc nền tảng hiệu suất phản hồi nhanh chóng của toàn bộ kiến trúc an ninh tổng thể.

## Thuật toán đóng gói và cơ chế phòng chống tấn công tái mã hóa thích ứng

Bước chuyển tiếp quan trọng thứ hai trong toàn bộ chuỗi quy trình mật mã của hệ thống CRYSTALS – Kyber chính là sự xuất hiện của thuật toán đóng gói dữ liệu, một cỗ máy toán học phức tạp nhận nhiệm vụ trực tiếp tiêu hóa chiếc khóa công khai của người nhận để từ đó sản sinh ra một khối bản mã an toàn kèm theo một dải bí mật chung cực kỳ nhạy cảm.

Khi một thiết bị di động mong muốn khởi tạo một phiên liên lạc bảo mật hoàn toàn mới, chẳng hạn như trong kịch bản Giao thức Diffie – Hellman mở rộng hậu lượng tử, thuật toán này sẽ ngay lập tức được hệ điều hành kích hoạt và bắt đầu tiến trình bằng việc chỉ định bộ tạo số ngẫu nhiên sinh ra một đoạn bản rõ hoàn toàn ngẫu nhiên có kích thước chuẩn xác là 32 byte, đóng vai trò như một mầm mống hạt giống thông tin nguyên thủy để từ đó chiết xuất ra toàn bộ các dải khóa mã hóa vật lý về sau.

Tiếp nối quy trình đó, hệ thống phần mềm sẽ không trực tiếp lấy mã ngẫu nhiên từ nhân hệ điều hành, mà thay vào đó nó sẽ vận hành một hàm băm mật mã học phức tạp để tiến hành băm kết hợp nội dung của đoạn bản rõ vừa tạo ra với chuỗi giá trị băm của chính chiếc khóa công khai đang được sử dụng; kết quả đầu ra của phép biến đổi toán học một chiều này sẽ là một cặp giá trị bao gồm dải khóa tạm thời và một chuỗi hạt giống ngẫu nhiên xác định mang ký hiệu r. Khối hạt giống r mang tính chất xác định này sau đó sẽ được bơm trực tiếp vào bên trong hàm thuật toán mã hóa nền tảng cơ sở để chi phối toàn bộ tiến trình tạo lỗi ngẫu nhiên và biến đổi ma trận đa thức, từ đó biến đổi đoạn bản rõ 32 byte ban đầu trở thành một khối bản mã phức tạp không thể bị dịch ngược, hoàn tất giai đoạn thiết lập vỏ bọc bảo vệ đầu tiên cho luồng thông tin.

Việc thấu hiểu tường tận cơ chế băm dữ liệu kết hợp liên hoàn này là chìa khóa then chốt để nhận ra được sự chặt chẽ vô cùng tinh vi trong tư duy thiết kế của nền tảng mạng lưới module, nơi mà mọi biến số tham gia vào phương trình đều bị ràng buộc một cách khắt khe với nhau nhằm triệt tiêu hoàn toàn mọi kẽ hở có thể bị tin tặc lợi dụng để thao túng quá trình sinh số giả ngẫu nhiên.

M ← {0,1}^256 – Chọn bản rõ ngẫu nhiên 32 byte

(K̄, r) ← G(m || H(pk)) – Tạo khóa tạm thời và hạt giống ngẫu nhiên

Ct ← Kyber. CPAPKE.Enc(pk, m, r) – Mã hóa m với khóa công khai pk

Sự tinh xảo về mặt lý thuyết toán học và tính ứng dụng bảo mật thực tiễn cốt lõi của toàn bộ thuật toán đóng gói này hoàn toàn nằm ở quyết định thiết kế mang tính chất sống còn: Chuỗi hạt giống ngẫu nhiên r bắt buộc phải được tạo ra thông qua một phương thức xác định hoàn toàn dựa trên bản rõ và khóa công khai, thay vì được lấy trực tiếp từ nguồn sinh số ngẫu nhiên hỗn loạn thuần túy như các hệ thống phần mềm mã hóa đời cũ.

Nguyên lý thiết lập hạt giống xác định này đảm bảo một cách chắc chắn tuyệt đối rằng, nếu như một hệ thống vi tính thực hiện lại thao tác mã hóa đối với cùng một nội dung đoạn bản rõ trên cùng một chiếc khóa công khai mục tiêu, kết quả thuật toán sinh ra sẽ luôn luôn là một khối bản mã giống hệt nhau y đúc đến từng bit dữ liệu duy nhất; một tính chất đóng vai trò là điều kiện tiên quyết bắt buộc phải có để hệ thống sấm truyền giải mã sau này có thể thực thi thành công cơ chế kiểm tra đối chiếu mã hóa lại của quy trình biến đổi Fujisaki – Okamoto.

Hơn thế nữa, việc khéo léo lồng ghép chuỗi giá trị băm của khóa công khai vào bên trong phương trình toán học chiết xuất hạt giống r còn có tác dụng tạo ra một sợi dây liên kết vô hình nhưng cực kỳ kiên cố, ràng buộc chặt chẽ giá trị của dải bí mật chung cuối cùng với một thực thể khóa công khai duy nhất cụ thể trên mạng lưới.

Cơ chế phòng thủ chiều sâu này trực tiếp đánh sập và vô hiệu hóa hoàn toàn mọi chiến dịch tấn công tái mã hóa thích ứng, một hình thức tấn công vô cùng tinh vi nơi mà những kẻ tin tặc sau khi thỏa hiệp thành công và chiếm đoạt được nội dung của đoạn bản rõ từ một phiên liên lạc KEM bị lộ lọt, đã xảo quyệt cố gắng sử dụng lại chính đoạn bản rõ đó để tiến hành thiết lập tái mã hóa và tạo ra các khối bản mã giả mạo nhằm mục đích đánh lừa các hệ thống tài khoản KEM khác đang hoạt động trên cùng một hệ thống mạng viễn thông.

Ở giai đoạn kết xuất dữ liệu cuối cùng của thuật toán đóng gói, dải bí mật chung sẽ được hệ thống phần mềm cẩn trọng tính toán ra thông qua việc đưa dải khóa tạm thời kết hợp với chuỗi giá trị băm của toàn bộ khối bản mã vừa được sinh ra chạy qua một [hàm dẫn xuất khóa](https://nhavan.vn/bai-viet/giao-thuc-hkdf) tiêu chuẩn.

Việc bắt buộc đưa chuỗi giá trị băm của khối bản mã vào làm một trong những tham số đầu vào vô cùng quan trọng của hàm dẫn xuất khóa đảm bảo một cách hoàn hảo rằng dải bí mật chung cuối cùng có tính phụ thuộc toán học tuyệt đối vào từng cấu trúc bit cụ thể của khối bản mã đang chuẩn bị được đẩy đi trên đường truyền vật lý mạng viễn thông internet.

Hệ quả trực tiếp của quy trình thiết kế này là bất kỳ một hành vi can thiệp trái phép nào từ phía mạng lưới tin tặc, dù chỉ là thao tác lén lút thay đổi một bit nhỏ bé nhất bên trong cấu trúc bề mặt của khối bản mã, cũng sẽ lập tức gây ra hiệu ứng toán học dây chuyền khiến cho thiết bị giải mã đầu cuối tính toán ra một dải bí mật chung hoàn toàn khác biệt và trông vô cùng ngẫu nhiên vô nghĩa.

Tầng bảo vệ toán học bổ sung này đóng vai trò như một lớp khiên toàn vẹn dữ liệu nội tại của bản thân cơ chế mã hóa, chủ động bảo vệ tính xác thực của luồng thông tin ngay cả khi gói tin mạng chưa được đưa qua lớp xác thực bên ngoài đến từ các thuật toán [mã hóa xác thực](https://nhavan.vn/bai-viet/thuat-toan-aead) kèm dữ liệu bổ sung.

Xuyên suốt tiến trình mã hóa lõi, khối bản mã tồn tại dưới dạng một cặp đa thức vector được hệ thống chủ động tiến hành thao tác nén dữ liệu nhằm mục đích thu gọn tối đa kích thước vật lý không gian lưu trữ bằng cách nhẫn tâm cắt bỏ đi một lượng lớn các bit mang giá trị thông tin ít quan trọng nhất nằm ở phần đuôi của các hệ số đa thức.

Quy trình nén cắt bớt thông tin này chính là nguyên nhân cơ bản khởi thủy trực tiếp gây ra các lỗi tính toán giải mã vi mô bên trong cấu trúc hệ thống, đồng thời cũng là bài toán giải thích lý do tại sao các chuyên gia mật mã học đã phải dành ra hàng ngàn giờ đồng hồ để tinh chỉnh một cách vô cùng cẩn trọng các biến số tham số giới hạn cấu hình nhằm mục tiêu tối thượng là duy trì sự cân bằng mong manh giữa việc sở hữu một kích thước bản mã nhỏ gọn thân thiện với mạng viễn thông và việc đảm bảo xác suất xảy ra lỗi giải mã thất bại ở một mức độ thấp đến mức gần như không thể tồn tại trong thực tế vận hành.

## Thuật toán giải gói và vai trò trung tâm của cơ chế kiểm tra mã hóa lại

Nằm ở vị trí chốt chặn cuối cùng trong toàn bộ quy trình thiết lập kênh giao tiếp an toàn, thuật toán giải gói thông tin thực thi một chuỗi các thao tác phân tích đại số vô cùng phức tạp, nhận đầu vào là một khối bản mã mã hóa và chiếc khóa riêng tư bí mật để từ đó quyết định xem hệ thống nên trả về dải bí mật chung hợp lệ hay âm thầm kích hoạt cơ chế từ chối xử lý từ chối ngầm bảo vệ hệ thống.

Khi thiết bị phần cứng của người nhận, ví dụ như trong kịch bản ứng dụng mạng liên lạc của người dùng, chính thức tiếp nhận khối bản mã từ hệ thống máy chủ trung tâm định tuyến, bộ vi xử lý sẽ lập tức khởi chạy hàm giải mã cơ sở bằng cách sử dụng dải vector bí mật s để tiến hành giải mã khối bản mã đó, qua đó tạm thời thu hồi lại được một đoạn bản rõ thử nghiệm trong không gian bộ nhớ tạm của hệ điều hành máy tính.

Tuy nhiên, thay vì ngây thơ tin tưởng và trực tiếp sử dụng ngay đoạn bản rõ vừa thu được này như các hệ thống thế hệ cũ, phần mềm thuật toán sẽ tiếp tục tiến hành một bước thao tác mang tính chất cực đoan nhưng lại là cốt lõi sống còn của toàn bộ hệ thống: Nó sử dụng chính đoạn bản rõ thử nghiệm vừa thu được kết hợp với chuỗi giá trị băm của khóa công khai để tiến hành tái tạo lại hoàn toàn chuỗi hạt giống ngẫu nhiên, sau đó đưa toàn bộ các tham số này chạy qua hàm mã hóa một lần nữa nhằm mục đích tạo ra một khối bản mã tái mã hóa hoàn toàn mới.

Toàn bộ chuỗi quy trình thực thi thao tác kiểm tra đối chiếu mã hóa lại ngược xuôi liên tục này chính là trái tim cơ học đập không ngừng nghỉ của cơ chế biến đổi Fujisaki – Okamoto đang ẩn mình sâu bên trong lớp vỏ bọc kiến trúc phần mềm của CRYSTALS – Kyber, trực tiếp biến một thuật toán mã hóa vốn dĩ vô cùng thụ động trở thành một hệ thống pháo đài phân tích chủ động phòng ngự cực kỳ sắc bén.

Việc bắt buộc hệ thống vi tính phải liên tục thực thi lại toàn bộ khối lượng công việc thuật toán phức tạp này hiển nhiên sẽ tiêu tốn thêm một khoảng thời gian xung nhịp đồng hồ xử lý nhất định; tuy nhiên, đối mặt với bối cảnh các phương thức tinh vi của nghệ thuật tấn công mạng phân tích chủ động đang ngày càng bùng nổ, sự đánh đổi hiệu suất nhỏ bé này là một cái giá hoàn toàn xứng đáng và bắt buộc phải trả để có thể kiến tạo nên một tấm khiên bảo vệ sự riêng tư số hóa tuyệt đối vững chắc.

Bước thao tác kiểm tra so sánh tính toàn vẹn dữ liệu mạng giữa khối bản mã gốc được hệ thống nhận về và khối bản mã tái mã hóa vừa được vi xử lý tính toán ra chính là khoảnh khắc sự thật mang tính chất quyết định sinh tử nhất của toàn bộ thuật toán phân tích giải gói. Nếu như khối bản mã nguyên thủy gốc thực sự được thiết bị người gửi khởi tạo một cách hoàn toàn chuẩn mực, trung thực và tuân thủ tuyệt đối theo đúng trình tự các bước giao thức mã hóa đã được tiêu chuẩn hóa, thì hệ thống thuật toán kiểm tra so sánh tính toàn vẹn chắc chắn sẽ trả về một kết quả trùng khớp hoàn hảo tuyệt đối đến từng bit dữ liệu cấu thành giữa hai khối bản mã đang được đặt trên bàn cân đối chiếu.

Ở một kịch bản hoàn toàn đối lập, nếu như có bất kỳ một thế lực tin tặc nào đã ra tay nhúng chàm, giả mạo dữ liệu hay thực hiện các hành vi sửa đổi trực tiếp vào bên trong cấu trúc vật lý của bản mã khi nó đang trên đường di chuyển qua hệ thống cáp quang viễn thông, quá trình giải mã ngây thơ sơ cấp ở bước đầu tiên có thể vẫn sẽ cho ra một đoạn bản rõ thử nghiệm méo mó nào đó, bởi vì lớp bảo vệ sơ cấp vốn dĩ hoàn toàn không hề được thiết kế để bảo vệ tính toàn vẹn thông tin trước sự tấn công chủ động.

Tuy nhiên, ngay tại khoảnh khắc hệ thống thực hiện thao tác mã hóa lại đoạn bản rõ méo mó đó, kết quả đầu ra sinh ra chắc chắn sẽ là một khối bản mã hoàn toàn dị biệt và không hề trùng khớp với khối bản mã gốc đã bị can thiệp, qua đó trực tiếp giúp hệ thống phơi bày và vạch trần ngay lập tức sự tồn tại của mọi nỗ lực thao túng thay đổi dữ liệu trái phép từ phía bên ngoài.

Cơ chế phòng thủ tự động phát hiện giả mạo vô cùng sắc bén này chính là minh chứng kỹ thuật rõ ràng và hùng hồn nhất khẳng định sự ưu việt của tư duy thiết kế bảo mật chủ động, nơi mà hệ thống phần mềm không chỉ biết thụ động chống đỡ mà còn sở hữu khả năng tự mình tiến hành phân tích rà soát, phát hiện và lập tức đập tan mọi chiến dịch tấn công nhắm vào tính toàn vẹn của các gói tin truyền tải trên không gian mạng viễn thông.

image: https://nhavan.org/anh/van/mat-ma-hoc-65.jpg

Đỉnh cao của nghệ thuật phòng thủ lập trình bên trong thuật toán giải gói thông tin được thể hiện một cách chói lọi thông qua quyết định áp dụng cơ chế từ chối xử lý ngầm mỗi khi hệ thống đối chiếu và phát hiện ra sự không trùng khớp giữa hai khối bản mã. Thay vì kích hoạt gửi trả về một chuỗi mã báo lỗi hệ thống rõ ràng như truyền thống, một hành động tuy minh bạch nhưng lại vô tình trở thành chiếc chìa khóa cung cấp manh mối quý giá cho hệ thống dò quét của tin tặc lượng tử, phần mềm ứng dụng sẽ lạnh lùng tiến hành tính toán và thiết lập dải bí mật chung bằng cách đưa chuỗi giá trị khóa bí mật z kết hợp cùng giá trị băm bản mã chạy qua hàm dẫn xuất khóa chuyên dụng.

Khối giá trị đầu ra này đóng vai trò như một bức màn khói ngụy trang vô cùng hoàn hảo, trông hoàn toàn giống như một chuỗi dữ liệu ngẫu nhiên vô nghĩa đối với bất kỳ một cặp mắt quan sát nào từ bên ngoài mạng không hề nắm giữ giá trị khóa bí mật z, nhưng nó lại là một hàm toán học xác định chặt chẽ đối với chính hệ thống thiết bị phần cứng đang nắm giữ chiếc khóa riêng tư gốc.

Điểm mấu chốt mang tầm quan trọng chiến lược sinh tử nhất của kỹ thuật phòng ngự này là nó trực tiếp đẩy kẻ tấn công mạng vào một ngõ cụt thông tin tuyệt vọng, khiến chúng hoàn toàn mất đi năng lực phân biệt sự khác biệt trạng thái giữa việc chúng vừa gửi đi một khối bản mã giả mạo không hợp lệ với việc chúng gửi đi một khối bản mã hợp lệ nhưng bản thân chúng lại không hề nắm được quyền kiểm soát kết quả giải mã đầu ra.

Tính chất ngụy trang xuất ra chuỗi khóa giả ngẫu nhiên xuất sắc này ngay cả trong bối cảnh quá trình giải mã đã thực sự thất bại thảm hại bên trong hệ thống nội bộ, chính là một điều kiện toán học tiên quyết và vô cùng thiết yếu để các hệ thống bằng chứng bảo mật hình thức phân tích ở cấp độ chống tấn công bản mã lựa chọn thích ứng trong môi trường mô hình sấm truyền ngẫu nhiên lượng tử có thể hoạt động chính xác và phát huy toàn bộ hiệu quả, đồng thời cũng là nguyên nhân học thuật cốt lõi giải thích một cách vô cùng cặn kẽ tại sao cơ chế từ chối ngầm này lại luôn được cộng đồng giới khoa học ưu ái và đánh giá cao hơn hẳn so với thiết kế từ chối rõ ràng trong các kiến trúc cơ chế đóng gói khóa điện toán hiện đại ngày nay.

## Thiết lập thông số bảo mật, hiệu suất hoạt động và khả năng đối phó rủi ro

Việc chuyển đổi từ một hệ thống phương trình đại số không gian vành thương phức tạp trên trang giấy lý thuyết trở thành một bộ công cụ thư viện mã nguồn thực tiễn có khả năng bảo vệ an toàn cho hàng tỷ gói tin trên không gian mạng viễn thông toàn cầu đòi hỏi các nhà thiết kế phải đưa ra những quyết định thiết lập thông số cấu hình phần mềm vô cùng tinh tế và khắt khe.

Hệ thống nền tảng CRYSTALS – Kyber không hề áp dụng một mô hình cấu hình tham số cứng nhắc chung cho mọi trường hợp ứng dụng, mà thay vào đó nó chủ động cung cấp một dải ba biến thể thông số linh hoạt hoàn toàn khác biệt nhau, tương ứng trực tiếp với ba cấp độ thang đo tiêu chuẩn bảo mật chính thức do Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ ban hành, qua đó cho phép các nhà kiến trúc hệ thống mạng có thể tự do tiến hành các bước lựa chọn đánh đổi chiến lược sao cho phù hợp nhất với nhu cầu sử dụng thực tế.

Những sự lựa chọn thiết lập này không chỉ quyết định một cách trực tiếp đến giới hạn kích thước vật lý của không gian lưu trữ dữ liệu tệp tin và giới hạn đỉnh hiệu suất xung nhịp phản hồi của bộ vi xử lý máy tính, mà nó còn định hình nên một biên độ an toàn dự phòng kỹ thuật sâu sắc, giúp cho nền tảng toàn bộ hệ thống vẫn luôn duy trì được sức mạnh đề kháng bền bỉ trước sự tiến hóa và nâng cấp không ngừng nghỉ của các mô hình lý thuyết thuật toán tấn công lượng tử trong kỷ nguyên công nghệ tương lai sắp tới.

Bằng việc đi sâu vào phân tích mổ xẻ một cách tường tận các chỉ số so sánh trực tiếp giữa các biến thể hệ thống cấu hình, cũng như việc đánh giá năng lực hoạt động thực tế trên đa dạng các nền tảng thiết bị phần cứng kiến trúc khác nhau, chúng ta sẽ có được một cái nhìn học thuật toàn cảnh, khách quan và chuyên sâu nhất về tính khả thi ứng dụng thực tiễn của giải pháp mã hóa tối tân này.

### Đánh đổi chiến lược giữa ba biến thể thông số và mức độ bảo mật lượng tử

Hệ thống giao thức mã hóa CRYSTALS – Kyber được phát hành chính thức đi kèm với một bộ ba biến thể thông số hệ thống cốt lõi mang tên gọi lần lượt là cấu hình phiên bản năm trăm mười hai, cấu hình phiên bản bảy trăm sáu mươi tám và cấu hình phiên bản một nghìn không trăm hai mươi tư, với mỗi một phiên bản đại diện cho một ngưỡng rào cản tính toán bảo mật và một mức độ tiêu thụ tài nguyên máy tính hoàn toàn khác biệt nhau.

Cấu hình phiên bản thứ nhất được thiết lập với biến tham số mở rộng k bằng hai, thành công đạt được ngưỡng an toàn Cấp độ bảo vệ thứ nhất theo bảng phân loại tiêu chuẩn toàn cầu, cung cấp một sức mạnh phòng thủ kiên cố hoàn toàn tương đương với độ khó của việc sử dụng các hệ thống siêu máy tính cổ điển tân tiến nhất hiện nay để tiến hành thực thi tấn công quét cạn vòng lặp toàn bộ không gian khóa của hệ thống Tiêu chuẩn mã hóa tiên tiến phiên bản một trăm hai mươi tám bit truyền thống.

Trong khi đó, biến thể cấu hình tầm trung phiên bản bảy trăm sáu mươi tám được vận hành với biến tham số k nâng lên bằng ba, xuất sắc đạt được ngưỡng Cấp độ bảo vệ thứ ba, mang đến một sức mạnh bảo mật tương đương hoàn toàn với khối kiến trúc hệ thống Tiêu chuẩn mã hóa tiên tiến phiên bản một trăm chín mươi hai bit, trực tiếp cung cấp cho nền tảng hệ thống một biên độ ranh giới an toàn rộng mở hơn vô cùng đáng kể trước các rủi ro dài hạn.

Nổi bật và mạnh mẽ nhất trong bộ ba kiến trúc này chính là biến thể cấu hình phiên bản một nghìn không trăm hai mươi tư, vận hành với biến tham số k đạt mức tối đa bằng bốn, kiêu hãnh đạt được ngưỡng Cấp độ bảo vệ thứ năm vốn là cột mốc giới hạn an toàn cao nhất trong toàn bộ bảng xếp hạng đo lường của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ, mang lại một lớp khiên bảo vệ bất khả xâm phạm tương đương với kiến trúc Tiêu chuẩn mã hóa tiên tiến hai trăm năm mươi sáu bit vô cùng nổi tiếng, và đây cũng chính là biến thể hệ thống hoàn hảo nhất đã vinh dự được nền tảng Giao thức Diffie – Hellman mở rộng hậu lượng tử lựa chọn tuyệt đối làm tiêu chuẩn mặc định cốt lõi.

Việc các nhà phát triển hệ thống chủ động cung cấp một dải lựa chọn tham số phân cấp rộng rãi như vậy là một chiến lược thiết kế hệ sinh thái vô cùng khôn ngoan, cho phép kiến trúc mã nguồn có thể linh hoạt tương thích và đáp ứng trọn vẹn được mọi nhu cầu bài toán bảo mật vô cùng đa dạng của ngành công nghiệp, đi từ các ứng dụng truyền tải tin nhắn nhẹ nhàng trên vi mạch nhúng nhỏ bé cho đến các hệ thống định tuyến cơ sở dữ liệu quốc gia vô cùng khổng lồ.

| Tham số | Kyber – 512 | Kyber – 768 | Kyber – 1024 |
|---|---|---|---|
| K | 2 | 3 | 4 |
| Mức NIST | Level 1 | Level 3 | Level 5 |
| Bảo mật cổ điển (bit) | ~100 | ~177 | ~256 |
| Bảo mật lượng tử (bit) | ~100 | ~161 | ~230 |
| Kích thước khóa công khai (byte) | 800 | 1184 | 1568 |
| Kích thước khóa riêng (byte) | 1632 | 2400 | 3168 |
| Kích thước bản mã (byte) | 768 | 1088 | 1568 |
| Kích thước bí mật chung (byte) | 32 | 32 | 32 |

Quyết định mang tính chất chiến lược sâu sắc của đội ngũ kỹ sư vận hành Giao thức Diffie – Hellman mở rộng hậu lượng tử khi kiên quyết lựa chọn tích hợp cấu hình biến thể phiên bản một nghìn không trăm hai mươi tư thay vì sử dụng các biến thể phiên bản nhỏ hơn đã phản ánh một cách vô cùng rõ nét triết lý tư duy bảo mật đề cao sự thận trọng cực đoan trong kỷ nguyên biến động công nghệ hiện đại.

Trong bối cảnh bức tranh toàn cảnh của hệ sinh thái mật mã học lượng tử vẫn đang trong những bước đi chập chững khởi đầu tiên phong, và các mô hình lý thuyết kỹ thuật tấn công bẻ khóa cấu trúc mạng lưới module trên thế giới vẫn đang không ngừng được cộng đồng nghiên cứu học thuật cải tiến cập nhật và hoàn thiện theo từng ngày, việc thiết lập duy trì một biên độ ranh giới an toàn dự phòng kỹ thuật càng lớn bao nhiêu thì càng đóng vai trò là một yếu tố ưu tiên tối thượng bấy nhiêu, ngay cả khi quyết định đó buộc hệ thống phải chấp nhận gánh chịu những chi phí gia tăng đáng kể về mặt hạn chế kích thước vật lý không gian lưu trữ và sự sụt giảm hiệu năng xung nhịp thời gian xử lý thực thi phần cứng.

Mặc dù kích thước vật lý của một khối bản mã sinh ra từ cấu hình biến thể phiên bản mạnh nhất này phình to lên đến tận 1568 byte, tạo ra một sự chênh lệch băng thông mạng khổng lồ và một sự đánh đổi lưu lượng truyền tải vô cùng đáng kể nếu phải đem ra so sánh trực tiếp với con số dung lượng kích thước siêu nhỏ bé chỉ vỏn vẹn 32 byte của hệ thống khóa đường cong elliptic truyền thống, nhưng quyết định hy sinh tài nguyên hệ thống này lại hoàn toàn xứng đáng.

Bởi lẽ, trong kiến trúc mạng lưới giao tiếp bảo mật của nền tảng tin nhắn, các thao tác tính toán giải mã cơ chế đóng gói khóa tốn kém này rốt cuộc chỉ bắt buộc phải được kích hoạt và thực thi duy nhất một lần vào ngay tại thời điểm thiết lập thiết bị khởi tạo phiên đàm thoại kết nối ban đầu, hoàn toàn không phải là một tiến trình mã hóa lặp đi lặp lại liên tục cho từng đoạn tin nhắn hội thoại ngắn ngủi phát sinh sau đó; do vậy, chi phí tổn hao băng thông mạng lưới gia tăng này rốt cuộc chỉ xảy ra với một tần suất tương đối thưa thớt và là một rào cản hoàn toàn có thể được hệ thống viễn thông thực tế chấp nhận và xử lý mượt mà.

Ở một góc độ phân tích khoa học hàn lâm sâu sắc hơn, chúng ta cần phải hết sức tỉnh táo để nhận thức một cách vô cùng rõ ràng rằng toàn bộ các con số báo cáo ước tính đo lường về mức độ bảo mật kháng lượng tử cụ thể của biến thể phiên bản một nghìn không trăm hai mươi tư, thường được giới chuyên môn dao động nhận định nằm trong khoảng an toàn trải dài từ hai trăm ba mươi bit cho đến hai trăm năm mươi sáu bit bảo mật lượng tử, thực chất chỉ là những con số ước lượng dựa trên các phương pháp đo lường phân tích kinh nghiệm và phân tích chi phí triển khai thực tế của các mô hình thuật toán tấn công cấu trúc mạng lưới module hiệu quả nhất được nhân loại biết đến tại thời điểm hiện tại.

Cụ thể hơn, toàn bộ hệ thống đo lường ranh giới an toàn bảo mật cấu trúc mạng lưới này đều đang bị ràng buộc và phụ thuộc một cách gần như hoàn toàn vào nền tảng của giả thuyết chuỗi cấp số nhân hình học, một giả định lý thuyết nhằm mô phỏng lại hành vi tiến hóa phức tạp của thuật toán tấn công phân tích mạng lưới Block Korkin – Zolotarev vô cùng nổi tiếng trong giới học thuật bảo mật không gian mạng.

Vì những con số ranh giới bảo mật này hoàn toàn không phải là những định lý bằng chứng chứng minh toán học hình thức tuyệt đối vững chắc, nên bất kỳ một bước nhảy vọt cải tiến đột phá vi mô nào trong việc tối ưu hóa thuật toán phân tích điểm yếu mạng lưới tấn công trong tương lai đều có khả năng trực tiếp làm suy giảm và kéo tụt mức độ đánh giá bảo mật ước tính của toàn bộ hệ thống xuống thấp hơn.

Thực tế lịch sử nghiên cứu phát triển đã chứng minh một cách vô cùng rõ ràng luận điểm này, khi mà mức độ ước tính điểm số bảo mật của hệ thống đã liên tục bị hội đồng đánh giá điều chỉnh cắt giảm nhẹ nhàng mất khoảng từ năm cho đến mười bit an toàn qua từng vòng phân tích chuyên sâu khốc liệt trong cuộc thi của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ, mỗi khi có những nhóm tin tặc học thuật công bố những phương pháp tấn công tối ưu hơn một chút.

Sự biến động trồi sụt về mặt con số đánh giá lý thuyết này chính là nguyên nhân học thuật cốt lõi giải thích vô cùng đanh thép tại sao việc hệ thống quyết định lựa chọn biên độ phòng thủ rộng thênh thang ở mức Cấp độ bảo vệ thứ năm thay vì cố gắng ép mình đạt vừa đủ chuẩn xác mốc ranh giới một trăm hai mươi tám bit lượng tử mong manh lại là một quyết định chiến lược sáng suốt; biên độ ranh giới an toàn dự phòng rộng lớn này sẽ đóng vai trò như một bộ giảm xóc kỹ thuật hoàn hảo, cam đoan một cách chắc chắn rằng dù cho các thế hệ thuật toán tấn công tương lai có tiến bộ nhanh đến đâu chăng nữa, thì năng lực phòng thủ của cấu trúc mạng lưới này cũng sẽ không bao giờ bị chọc thủng và đánh tụt xuống dưới ngưỡng tiêu chuẩn an toàn có thể chấp nhận được của hệ thống mạng liên lạc.

### Hiệu năng thực thi trên đa nền tảng và bài toán băng thông mạng viễn thông

Khi được đưa vào triển khai hoạt động thực tế trên các nền tảng thiết bị phần cứng máy tính để bàn thế hệ mới, được trang bị các dòng vi xử lý kiến trúc ba mươi hai và sáu mươi tư bit hiện đại, cấu trúc thuật toán CRYSTALS – Kyber đã xuất sắc phô diễn một sức mạnh hiệu năng xử lý phần cứng vô cùng ấn tượng và cực kỳ đáng kinh ngạc.

Ngay cả trong những môi trường hoạt động tiêu chuẩn hoàn toàn không được trang bị bất kỳ một lớp tối ưu hóa mã nguồn đặc biệt chuyên sâu nào, biến thể cấu hình nặng nề nhất là phiên bản một nghìn không trăm hai mươi tư vẫn có khả năng duy trì một tốc độ xử lý vô cùng mượt mà, dễ dàng đạt được một mức thông lượng xung nhịp giao động từ hai mươi nghìn cho đến ba mươi nghìn vòng lặp khởi tạo thiết lập khóa hệ thống thành công chỉ trong vỏn vẹn một giây đồng hồ ngắn ngủi; đồng thời, các thuật toán đóng gói và giải gói dữ liệu cũng xuất sắc ghi nhận được những mức thông lượng xử lý hoàn toàn tương đương và không hề kém cạnh.

Sức mạnh tính toán phần mềm này sẽ còn tiếp tục được khuếch đại bùng nổ lên một tầm cao mới, gia tăng hiệu suất cực đại gấp từ ba cho đến năm lần, khi hệ thống mã nguồn được các lập trình viên can thiệp tinh chỉnh tối ưu hóa để tận dụng triệt để sức mạnh của các phần mở rộng vector nâng cao, một công nghệ phần cứng chuyên biệt cho phép bộ vi xử lý có thể thực thi song song đồng loạt hàng loạt các phép biến đổi số luận cực kỳ phức tạp trên cùng lúc tám hoặc thậm chí mười sáu phần tử dữ liệu đa thức.

Nếu chúng ta mang những con số hiệu năng này ra để tiến hành một phép so sánh trực tiếp, mặc dù tốc độ xử lý đỉnh cao của hệ thống cơ chế đóng gói khóa này hiển nhiên vẫn chậm chạp hơn đáng kể, ước tính là chậm hơn gấp khoảng từ mười cho đến hai mươi lần so với tốc độ tính toán chớp nhoáng của các hệ thống khóa đường cong elliptic truyền thống vốn dĩ có khả năng xử lý lên đến hàng trăm ngàn lượt thao tác trong một giây, nhưng trong bối cảnh thực tiễn của các nền tảng siêu ứng dụng giao tiếp nhắn tin trực tuyến hiện đại, mức độ trễ thời gian phản hồi kỹ thuật vô cùng nhỏ bé thường xuyên nằm ở dưới ngưỡng một mili – giây này là một con số kết quả hoàn toàn tối ưu và có thể dễ dàng được cộng đồng người tiêu dùng chấp nhận mà không hề gây ra bất kỳ sự gián đoạn trải nghiệm nào.

Sức mạnh hiệu năng xử lý đáng nể này không chỉ giới hạn bó hẹp trên các hệ thống máy tính cá nhân cố định, mà nó còn tiếp tục được duy trì một cách vô cùng ổn định và mượt mà khi hệ thống giao thức mã nguồn được các nhà phát triển tiến hành biên dịch và đưa vào vận hành trên các môi trường thiết bị di động cá nhân, nơi sử dụng phổ biến các dòng vi xử lý kiến trúc thu gọn tiên tiến.

Trên các hệ thống điện thoại di động thông minh thuộc phân khúc hiệu năng tầm trung trở lên, cấu trúc biến thể phiên bản một nghìn không trăm hai mươi tư hoàn toàn có khả năng thực thi và xử lý trơn tru đạt mức thông lượng dao động trong khoảng từ năm nghìn cho đến mười lăm nghìn thao tác thuật toán tính toán trong mỗi giây đồng hồ, một con số biến thiên phụ thuộc vào chất lượng cụ thể của cấu trúc linh kiện thiết bị và mức độ tối ưu hóa sâu sắc của các thư viện mã nguồn phần mềm.

Đặc biệt, sự ra đời của các thế hệ vi xử lý kiến trúc thu gọn tân tiến mới nhất hiện nay đều đã được nhà sản xuất tích hợp sẵn các tập lệnh mở rộng xử lý đa phương tiện vô cùng mạnh mẽ, cung cấp một nguồn sức mạnh phần cứng vô giá cấp quyền cho phép các tiến trình biến đổi số luận mật mã có thể được vận hành song song hóa một cách cực kỳ hiệu quả, qua đó trực tiếp thúc đẩy cải thiện hiệu suất xung nhịp phần cứng lên một mức độ đột phá vượt bậc so với việc chỉ biên dịch và chạy bằng các dòng lệnh ngôn ngữ lập trình hệ thống cơ bản thuần túy.

Ngay cả khi hệ thống mã nguồn phức tạp này bị ép buộc phải triển khai hoạt động trên những bề mặt vi mạch điều khiển siêu nhỏ có nguồn tài nguyên sức mạnh tính toán và lưu trữ vô cùng eo hẹp, điển hình như các thiết bị thuộc mạng lưới vạn vật kết nối internet, tốc độ xử lý thuật toán dẫu có bị suy giảm nghiêm trọng xuống mức chỉ còn dao động khiêm tốn từ một trăm cho đến năm trăm thao tác hoàn thành trong một giây đồng hồ, thì kết quả thực thi này rốt cuộc vẫn được giới kỹ sư phần mềm đánh giá là một thông số cấu hình hoàn toàn khả thi và có thể áp dụng tốt cho các bài toán ứng dụng thiết bị thông minh không hề đặt nặng yêu cầu về mặt thông lượng truyền tải dữ liệu hệ thống liên tục.

Việc duy trì được một hiệu suất hoạt động tương thích ổn định trải dài trên đa dạng các nền tảng cấu trúc thiết bị phần cứng điện toán hoàn toàn khác biệt nhau như vậy chính là một minh chứng kỹ thuật rõ ràng nhất khẳng định tính linh hoạt và sự ưu việt trong tư duy thiết kế tối ưu hóa của toàn bộ đội ngũ kỹ sư phát triển giải pháp mã hóa hậu lượng tử này.

image: https://nhavan.org/anh/van/mat-ma-hoc-66.jpg

Tuy nhiên, đối mặt với bài toán triển khai thực tiễn trên diện rộng, yếu tố vật lý tạo ra những rào cản thách thức kỹ thuật lớn nhất đối với hệ thống hoàn toàn không nằm ở năng lực tính toán xử lý của linh kiện thiết bị vi xử lý nội bộ, mà nó lại nằm ở sự phình to quá khổ về mặt dung lượng kích thước đóng gói khối dữ liệu mật mã, trực tiếp gây ra những gánh nặng áp lực quá tải khổng lồ lên hệ thống băng thông truyền tải mạng lưới vô tuyến cáp quang.

Khi một thiết bị di động khởi tạo phiên liên lạc theo cấu trúc an toàn của Giao thức Diffie – Hellman mở rộng hậu lượng tử, việc phải nhồi nhét đồng thời cả một khối bản mã đồ sộ 1568 byte kết hợp cùng với một chiếc khóa công khai cũng khổng lồ không kém 1568 byte vào bên trong một gói tin khởi tạo ban đầu đã trực tiếp tạo ra một sự quá tải dung lượng phụ trội vô cùng nặng nề, gia tăng thêm tổng cộng hơn ba kilobyte dữ liệu tải trọng so với khối lượng thiết kế gọn nhẹ chỉ loanh quanh vài chục byte siêu nhỏ bé của các hệ thống thuật toán xác thực mạng di động truyền thống đời cũ.

Trong những điều kiện môi trường lý tưởng khi mà hệ thống cơ sở hạ tầng mạng cáp quang vô tuyến hoạt động ổn định và cực kỳ tốt, việc phải gánh vác thêm ba kilobyte dung lượng dữ liệu phụ trội này hoàn toàn chỉ là một vấn đề kỹ thuật nhỏ nhặt như hạt cát và gần như không bao giờ gây ra bất kỳ một sự chậm trễ mạng viễn thông nào có thể nhận biết được.

Thế nhưng, câu chuyện thực tế lại lập tức biến thành một thảm họa tắc nghẽn dữ liệu hệ thống cục bộ vô cùng nghiêm trọng khi mà các thiết bị đầu cuối này bắt buộc phải nỗ lực thực thi quá trình trao đổi thông tin ở bên trong những vùng khu vực địa hình có chất lượng môi trường kết nối mạng vô tuyến cực kỳ tồi tệ và thiếu tính ổn định; điển hình như khi người dùng đang di chuyển kết nối bằng các trạm phát sóng vô tuyến viễn thông thế hệ thứ ba vô cùng chậm chạp, hay khi phải phụ thuộc hệ thống đường truyền tín hiệu mạng vệ tinh có độ trễ cực cao, hoặc khi số lượng người sử dụng đồng loạt tăng đột biến vượt quá sức chịu đựng của các thiết bị cơ sở hạ tầng mạng đô thị.

Sự quá tải kích thước đóng gói dữ liệu quá lớn này hoàn toàn có khả năng trực tiếp gây ra những hiện tượng lỗi treo kết nối hệ thống, làm sụt giảm nghiêm trọng tốc độ kết nối và trực tiếp tạo ra vô vàn những trải nghiệm tương tác ứng dụng tồi tệ tiêu cực cho người tiêu dùng cuối, buộc các chuyên gia thiết kế kiến trúc phần mềm hệ thống phải luôn luôn đặt bài toán tối ưu hóa lưu lượng băng thông truyền tải mạng này lên vị trí ưu tiên xem xét giải quyết hàng đầu trong mọi bản thiết kế hệ thống giao thức liên lạc.

### Rủi ro kênh kề bên và tầm quan trọng của chiến lược linh hoạt mật mã

Bỏ qua những sự ưu việt về nền tảng kiến trúc mạng lưới không gian toán học trừu tượng cốt lõi, việc triển khai mã nguồn phần mềm hệ thống mật mã học vào thực tế luôn luôn phải đối mặt trực diện với một bóng ma hiểm họa an ninh vật lý vô cùng thực tiễn và nhức nhối mang tên gọi là kỹ thuật tấn công phân tích kênh kề bên.

Đặc biệt đối với kiến trúc cấu trúc của hệ thống CRYSTALS – Kyber, công đoạn hệ thống vi tính thực thi tiến trình giải gói thuật toán dữ liệu, mà trọng tâm nguy hiểm và chí mạng nhất chính là khoảnh khắc thiết bị kích hoạt bước chạy kiểm tra đối chiếu mã hóa lại giữa hai khối bản mã, lại vô tình biến thành một điểm yếu lỗ hổng cấu trúc phần mềm vật lý rò rỉ thông tin cực kỳ nhạy cảm và nghiêm trọng.

Nếu như các đoạn mã lệnh phần mềm lập trình xử lý tính toán trong giai đoạn kiểm tra đối chiếu sinh tử này không được các kỹ sư kiến trúc sư hệ thống thiết kế và viết ra một cách vô cùng cẩn trọng và chặt chẽ nhằm mục đích tuân thủ tuyệt đối theo chuẩn mực nguyên tắc thực thi thời gian xử lý cố định bất biến, hệ thống linh kiện thiết bị vi xử lý sẽ ngay lập tức vô tình để lọt và làm rò rỉ ra không gian môi trường vật lý bên ngoài hàng loạt các tín hiệu dấu vết thông tin kỹ thuật số vô giá; các tín hiệu này có thể tồn tại dưới hình thức là sự biến thiên dao động vi mô của khoảng thời gian trễ thực thi xung nhịp đồng hồ, những biểu đồ nhấp nhô của mức độ tiêu thụ năng lượng điện áp linh kiện phần cứng, hoặc thậm chí là những chùm sóng bức xạ điện từ vô hình phát ra từ thân máy.

Bằng cách vận dụng các trang thiết bị cảm biến chuyên dụng hiện đại kết hợp với những mô hình công cụ toán học phân tích thống kê xác suất vô cùng phức tạp, một nhóm các chuyên gia tin tặc hoàn toàn có dư thừa năng lực để thu thập, đo lường và tiến hành mổ xẻ phân tích độ trễ thời gian hệ thống thực thi lệnh so sánh đối chiếu hai khối bản mã đó, qua đó dần dần thực hiện phép nội suy suy luận và lật tẩy giải mã thành công từng bit dữ liệu nhạy cảm cấu thành nên chiếc khóa riêng tư gốc vô giá đang được bảo vệ giấu kín bên trong phân vùng thiết bị.

Mặc dù tính đến thời điểm hiện tại, toàn bộ các bộ thư viện mã nguồn phần mềm tham chiếu chuẩn mực của hệ thống giao thức này đều đã được tích hợp trang bị đầy đủ các thuật toán lệnh so sánh thực thi thời gian cố định tiêu chuẩn nhằm vô hiệu hóa điểm yếu này, nhưng rủi ro điểm mù an ninh nguy hiểm này vẫn luôn được giới chuyên gia liên tục nhấn mạnh là một yếu tố cốt lõi quan trọng bậc nhất bắt buộc phải được quy trình kiểm thử hệ thống rà soát cực kỳ khắt khe trong mọi phiên bản dự án triển khai tùy biến hệ thống phần mềm của các doanh nghiệp tư nhân.

Khi đặt nền tảng CRYSTALS – Kyber lên bàn cân so sánh học thuật trực tiếp với hàng loạt các dự án ứng cử viên hệ thống KEM tiên tiến khác, chúng ta sẽ càng thấu hiểu rõ nét hơn những lý do sâu sắc khiến cho hệ thống này xuất sắc chiến thắng giành được sự ưu ái tín nhiệm lựa chọn tuyệt đối từ phía cộng đồng an ninh mạng.

Nếu đem ra so sánh với kiến trúc của hệ thống NTRU, một đối thủ sừng sỏ và là một ứng cử viên cực kỳ lâu đời dạn dày kinh nghiệm cũng được xây dựng dựa trên chung một hệ thống nền tảng bảo mật mạng lưới, Kyber đã thể hiện một sự áp đảo học thuật hoàn toàn vượt trội nhờ vào việc sở hữu một bộ hồ sơ bằng chứng quy giảm bảo mật trường hợp xấu nhất vô cùng tường minh, chặt chẽ và không thể chối cãi, một minh chứng khoa học hùng hồn mà cấu trúc nền tảng lâu đời của NTRU hoàn toàn không thể nào đưa ra được.

Không chỉ dừng lại ở đó, hệ thống mã hóa cấu trúc mạng lưới module còn ghi điểm tuyệt đối nhờ vào một triết lý thiết kế mã nguồn kiến trúc phân tầng vô cùng đơn giản, trong sáng và cực kỳ dễ dàng để tiến hành các đợt kiểm toán hệ thống an ninh độc lập, trong khi một số phân nhánh biến thể của hệ thống NTRU lại không may mắn bị các chuyên gia phát hiện ra và công bố tồn tại vô số những điểm yếu lỗ hổng cấu trúc phần mềm nghiêm trọng ngay trong chính các vòng đánh giá sát hạch của cuộc thi tiêu chuẩn hóa bảo mật.

Khi tiếp tục đem ra đối chiếu với hệ thống mật mã McEliece, một hệ thống bảo vệ siêu cấp lâu đời đã được cộng đồng nghiên cứu đánh giá thử thách độ bền bỉ kiên cường trong suốt bốn mươi lăm năm ròng rã và chưa bao giờ từng bị phá vỡ cấu trúc, Kyber lại xuất sắc vươn lên giành lấy một lợi thế vật lý kỹ thuật vô cùng to lớn và mang tính chất sống còn quyết định về mặt dung lượng kích thước đóng gói.

Chiếc khóa công khai của nền tảng McEliece khổng lồ đến mức phình to ra lên tới hàng trăm kilobyte dung lượng bộ nhớ vật lý lưu trữ cồng kềnh, một kích thước dung lượng tải trọng dữ liệu đồ sộ cực kỳ phi thực tế và hoàn toàn không bao giờ có thể được phép tích hợp chấp nhận triển khai hoạt động trên các môi trường hạ tầng mạng lưới hệ thống thông tin liên lạc di động vốn luôn bị giới hạn nghiêm ngặt về mặt tốc độ băng thông viễn thông vô tuyến; và chính sự nhỏ gọn tối ưu về mặt kích thước vật lý không gian đã biến giải pháp kiến trúc mạng lưới module trở thành sự lựa chọn hoàn hảo duy nhất cho Giao thức Diffie – Hellman mở rộng hậu lượng tử.

Thậm chí ngay cả khi phải đối mặt cạnh tranh trực tiếp sinh tử với người anh em họ hàng SABER, một dự án phát triển mạnh mẽ dựa trên nền tảng cơ sở bài toán học với làm tròn trên module, Kyber vẫn xuất sắc đánh bại hoàn toàn đối thủ nhờ vào việc sở hữu một hệ thống cấu trúc bằng chứng bảo mật toán học phòng thủ vững chãi chặt chẽ hơn vô cùng nhiều và đã từng trải qua vô số các vòng thẩm định mổ xẻ đánh giá tính toàn vẹn hệ thống sâu sắc khốc liệt hơn gấp nhiều lần.

Tuy nhiên, trước sự sụp đổ chấn động thảm khốc của hàng loạt các dự án ứng cử viên thuật toán mã hóa tối tân từng lọt vào vòng chung kết cuộc thi của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ, tiêu biểu nhất là hai vụ việc bẻ khóa kinh điển nhắm vào nền tảng ROLLO và hệ thống Rainbow, cộng đồng chuyên gia an ninh không gian mạng đã rút ra được một bài học xương máu vô giá: Ngay cả những hệ thống sơ đồ bảo mật vững chắc tưởng chừng như đã được phân tích mổ xẻ nghiên cứu kỹ lưỡng vô cùng hoàn hảo nhất cũng vẫn luôn luôn tiềm ẩn nguy cơ xuất hiện những điểm mù kỹ thuật lỗ hổng chí mạng không thể nào ngờ tới.

Mặc dù hệ thống kiến trúc mạng lưới module đã vô cùng may mắn an toàn và hoàn toàn không hề bị ảnh hưởng lay động bởi những phương pháp tấn công hệ thống chuyên biệt bẻ khóa các dự án ứng cử viên xấu số kia, nhưng giới học thuật chuyên môn vẫn liên tục khẩn thiết đưa ra những lời cảnh báo sâu sắc và khuyến nghị các kỹ sư phần mềm bắt buộc phải luôn luôn thấm nhuần tư tưởng thực hành triết lý chiến lược linh hoạt mật mã trong mọi quy trình tư duy thiết kế phần mềm hệ thống nền tảng lõi.

Khái niệm chiến lược công nghệ linh hoạt này đặt ra một yêu cầu thiết kế hệ thống tối thượng: Toàn bộ hệ thống cơ sở hạ tầng mạng phần mềm ứng dụng tổng thể bắt buộc phải được các lập trình viên cấu trúc xây dựng theo một mô hình phân hệ module tách biệt, sao cho đội ngũ quản trị kỹ thuật hoàn toàn có khả năng tiến hành tháo gỡ và lập tức thay thế nóng bất kỳ một hệ thống thuật toán cơ chế đóng gói khóa nền tảng nào đang bị lỗi hoặc bị nghi ngờ thỏa hiệp rò rỉ mà không bao giờ cần phải tiến hành đập đi xây lại hoặc làm thay đổi gián đoạn toàn bộ cấu trúc kiến trúc liên lạc mạng lưới hệ thống đang vận hành.

Sự chuẩn bị sẵn sàng một kịch bản dự phòng linh hoạt thay thế chiến lược này không đơn thuần chỉ là một biện pháp đối phó kỹ thuật phòng hờ thụ động, mà thực chất nó chính là một tầm nhìn thiết kế phần mềm vô cùng thông minh mang tính chất chiến lược sống còn cốt lõi; cam đoan một cách chắc chắn tuyệt đối rằng dù cho trong tương lai không xa bất ngờ xuất hiện một công trình nghiên cứu hệ thống thuật toán điện toán lượng tử siêu việt nào đó có khả năng tìm ra điểm yếu chí mạng của bài toán học với lỗi trên module, thì toàn bộ các nền tảng ứng dụng viễn thông an toàn này vẫn luôn có đủ tài nguyên phản ứng kịp thời để tiến hành dịch chuyển cập nhật sang một hệ thống tiêu chuẩn chuẩn mực an toàn mới hoàn toàn mà không bao giờ gây ra bất kỳ một rủi ro khủng hoảng sụp đổ lộ lọt quyền riêng tư bảo mật dữ liệu hàng loạt nào trên quy mô toàn cầu.

## Vai trò của Kyber trong giao thức PQXDH

Việc đưa một cơ chế toán học tiên tiến như CRYSTALS – Kyber vào ứng dụng trong môi trường thực tiễn của siêu ứng dụng nhắn tin toàn cầu hoàn toàn không phải là một quá trình lắp ghép phần mềm cơ học đơn giản, mà nó đòi hỏi một tư duy thiết kế kiến trúc hệ thống vô cùng phức tạp và thận trọng. Giao thức Diffie – Hellman mở rộng hậu lượng tử không chỉ đơn thuần thay thế các thành phần mã hóa cũ bằng các thuật toán mới, mà nó đã sáng tạo ra một cơ chế kết hợp tinh xảo, nơi dải bí mật chung được sinh ra từ kiến trúc mạng lưới module sẽ được hòa quyện và ràng buộc một cách chặt chẽ vào các khối dữ liệu ngữ cảnh cụ thể của từng phiên làm việc số hóa.

Quá trình tích hợp sâu sắc này không chỉ giải quyết trọn vẹn bài toán nâng cấp cấp độ an toàn phòng thủ chống lại hệ thống máy tính lượng tử, mà còn đồng thời vạch ra một mô hình chuẩn mực tối ưu cho việc tổ chức, phân phối và quản lý toàn bộ vòng đời lưu trữ của các bộ khóa mã hóa khổng lồ trên hệ thống máy chủ đám mây viễn thông.

## Cơ chế kết hợp khóa lai và mô hình quản lý kho khóa công khai

Trong hệ thống kiến trúc luồng dữ liệu của Giao thức Diffie – Hellman mở rộng hậu lượng tử, thuật toán cơ chế đóng gói khóa mạng lưới module hoàn toàn không hề được thiết kế lập trình để hoạt động thay thế một cách hoàn toàn độc lập, mà nó được cấu trúc để vận hành song hành phối hợp nhịp nhàng tạo thành một cơ chế phòng thủ bảo vệ khóa lai vô cùng vững chắc.

Thiết bị hệ thống của người khởi tạo phiên liên lạc sẽ trực tiếp tiến hành kích hoạt gọi hàm thuật toán đóng gói bảo mật trên chiếc khóa công khai hậu lượng tử của đối tác để lập tức thu về một khối bản mã kèm theo một dải bí mật chung hoàn toàn mới lạ có kích thước 32 byte.

Điểm nhấn nghệ thuật sáng tạo tuyệt vời và mang tính chất đột phá an ninh nhất của cơ chế tích hợp khóa lai này nằm ở khâu thiết bị vi tính tiến hành thực thi việc tính toán chiết xuất ra khóa phiên chính thức: Dải bí mật chung sinh ra từ cơ chế lượng tử này không hề đứng đơn độc lẻ loi một mình, mà nó sẽ được hệ thống phần mềm cẩn thận nối trực tiếp vào phần đuôi của một chuỗi liên kết dài dằng dặc bao gồm toàn bộ các kết quả dải khóa đầu ra thu được từ hàng loạt các phép tính toán trao đổi thuật toán Diffie – Hellman cổ điển trước đây, tạo thành một chuỗi dữ liệu nguyên liệu đầu vào vô cùng đồ sộ để sau đó bơm trực tiếp vào hàm dẫn xuất khóa dựa trên mã xác thực.

Mục tiêu của thiết kế kết hợp là tránh phụ thuộc hoàn toàn vào một cơ chế mới. Mức bảo vệ thực tế còn tùy thuộc vào cách giao thức kết hợp hai kết quả, xác thực người tham gia và quản lý khóa.

Sự thật phũ phàng là thuật toán lượng tử Shor đã được giới khoa học lý thuyết chứng minh là có khả năng phá vỡ hoàn toàn và đập tan tành cấu trúc phòng ngự của thuật toán Diffie – Hellman truyền thống, nhưng thuật toán siêu việt đó lại hoàn toàn phải chịu bó tay bất lực và không thể nào áp dụng hay giải quyết được bài toán học với lỗi trên module; chính vì vậy, kênh liên lạc của hệ thống vẫn sẽ được bảo vệ an toàn vĩnh viễn trước ánh mắt dò xét rình rập của những kẻ tấn công lượng tử thụ động chuyên nghiệp.

Ở một khía cạnh thiết kế hệ thống bảo mật phòng ngự chiều sâu tầng ngoài vô cùng tinh vi khác, Giao thức Diffie – Hellman mở rộng hậu lượng tử đã mạnh tay thiết lập nên một quy tắc ràng buộc mã hóa hệ thống cực kỳ nghiêm ngặt nhằm mục đích đập tan hoàn toàn từ trong trứng nước mọi nỗ lực khai thác tấn công tái mã hóa luồng dữ liệu thích ứng.

Mặc dù bản thân cấu trúc thuật toán mã nguồn của hệ thống CRYSTALS – Kyber phiên bản một nghìn không trăm hai mươi tư vốn dĩ đã tự mình tích hợp sẵn một cơ chế bảo vệ nội tại tự động ràng buộc giá trị của chiếc khóa công khai vào bên trong cấu trúc của dải bí mật chung thông qua việc sử dụng hàm băm khóa công khai tại tiến trình thuật toán đóng gói dữ liệu, nhưng hệ thống đặc tả tài liệu kỹ thuật của giao thức viễn thông bao trùm vẫn kiên quyết yêu cầu bắt buộc thiết bị phần mềm phải thực thi thêm một bước xác thực nhúng thông tin khóa bổ sung nữa.

Cụ thể hơn, đoạn mã chuỗi thông tin định dạng cấu trúc kỹ thuật của chiếc khóa công khai hậu lượng tử bắt buộc phải được phần mềm mã hóa đưa trực tiếp vào và nhúng sâu bên trong phân vùng dữ liệu bổ sung của cấu trúc thuật toán mã hóa xác thực kèm dữ liệu bổ sung. Cơ chế xác thực thông tin đối chiếu chéo kép khắt khe này trực tiếp ép buộc khối bản mã luồng truyền thông phải gắn kết sinh tử một cách không thể tách rời với đúng một chiếc cơ chế đóng gói khóa mục tiêu duy nhất đã được chỉ định từ trước, tạo ra một lớp hàng rào bảo vệ dự phòng đa tầng hoàn hảo ngăn chặn triệt để mọi hành vi lén lút di dời hay đánh tráo dữ liệu khóa KEM từ bên ngoài hệ thống viễn thông.

Trên thực tế triển khai vận hành, sự cẩn trọng rào trước đón sau này chính là một minh chứng kỹ thuật điển hình sinh động nhất cho triết lý tư duy thiết kế phòng thủ nhiều tầng lớp vững chắc, đề phòng sẵn một kịch bản rủi ro trong tương lai khi mà nếu như hệ thống sơ đồ KEM hiện tại bất ngờ bị hệ thống thay thế bởi một sơ đồ thuật toán thiết kế khác hoàn toàn không còn sở hữu đặc tính tự động ràng buộc nội tại ưu việt này, thì lớp rào chắn xác thực bảo mật bên ngoài vẫn sẽ luôn luôn tiếp tục hoàn thành xuất sắc nhiệm vụ duy trì tính toàn vẹn thông tin cho hệ thống đường truyền mà không tạo ra bất kỳ lỗ hổng nào.

image: https://nhavan.org/anh/van/mat-ma-hoc-26.jpg

Sự trỗi dậy nâng cấp mạnh mẽ của các chuẩn mực tiêu chuẩn bảo mật hệ thống hậu lượng tử cũng kéo theo sự gia tăng áp lực không hề nhỏ lên các mô hình kiến trúc lưu trữ quản lý kho khóa công khai trên các máy chủ đám mây trung tâm dữ liệu. Theo quy chuẩn thiết kế kỹ thuật, mỗi một người dùng mạng phần mềm ứng dụng khi đăng ký sử dụng dịch vụ giờ đây bắt buộc phải tải lên và lưu trữ không chỉ là các hệ thống khóa siêu nhỏ truyền thống, mà còn phải gánh thêm một khối lượng dữ liệu khổng lồ bao gồm một chiếc khóa công khai cấu hình hậu lượng tử dự phòng mang tên gọi tuyến phòng thủ cuối cùng với dung lượng 1568 byte, kèm theo đó là hàng loạt các dải khóa công khai dùng một lần cũng mang cùng một dung lượng đồ sộ 1568 byte tương tự.

Khi tiến hành một phép toán nhân phân tích dung lượng đơn giản cho một kho dự trữ tiêu chuẩn thường xuyên duy trì ổn định từ một trăm cho đến hai trăm chiếc khóa dùng một lần cho mỗi cá nhân tài khoản mạng, tổng khối lượng dữ liệu mà hệ thống máy chủ phân phối trung gian bắt buộc phải gồng mình chịu tải lưu trữ riêng cho thành phần cơ chế đóng gói khóa của mỗi người dùng sẽ lập tức phình to lên một cách khủng khiếp, dao động trong khoảng từ 200 kilobyte cho đến 400 kilobyte, đánh dấu một sự gia tăng tài nguyên bộ nhớ lưu trữ đáng kinh ngạc và tăng vọt gấp rất nhiều lần so với mô hình kiến trúc cũ kỹ của Giao thức Diffie – Hellman mở rộng nguyên thủy.

Đi kèm với những thách thức khổng lồ về mặt dung lượng không gian máy chủ là những yêu cầu đòi hỏi gắt gao về năng lực sức mạnh điện toán bộ vi xử lý thực thi khởi tạo hệ thống khóa; mỗi một chiếc khóa dùng một lần trước khi được phần mềm cho phép đẩy lên hệ thống máy chủ mạng đều bắt buộc phải trải qua một quy trình kiểm duyệt gắn kèm hệ thống [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa) điện tử xác thực vô cùng nghiêm ngặt, sử dụng đến thuật toán chữ ký số đường cong mở rộng cực kỳ tốn kém thời gian thao tác xung nhịp xử lý của hệ thống.

Khi đánh giá chi phí triển khai, cần tính cả dung lượng khóa công khai, dữ liệu phải gửi qua mạng và số phiên mà máy chủ hoặc thiết bị phải xử lý.

## Đọc tên thuật toán cùng phiên bản tiêu chuẩn

Hai cái tên Kyber và ML-KEM phản ánh hai giai đoạn của quá trình tiêu chuẩn hóa. Vì vậy, cần xem tài liệu đang mô tả đề xuất ban đầu hay cơ chế đã được NIST công bố.

Trong cả hai trường hợp, mục tiêu của cơ chế đóng gói khóa là giúp hai bên có được bí mật chung.

Để so sánh chi phí, phải dùng cùng một bộ tham số và phân biệt kích thước khóa với kích thước dữ liệu truyền đi.

Để kiểm tra khả năng tương thích, chỉ đối chiếu tên gọi là chưa đủ. Hai bên còn phải dùng cùng phiên bản đặc tả.

Trong một ứng dụng nhắn tin, kết quả của bước đóng gói khóa còn được xử lý cùng các dữ liệu khác của phiên. Bản thân ML-KEM không đảm nhiệm việc xác nhận danh tính của người ở đầu bên kia.

Khi đối chiếu hai tài liệu, cần kiểm tra tên cơ chế, bộ tham số và phiên bản mà từng tài liệu sử dụng.

Đó cũng là cách tránh nhầm một mô tả lịch sử về Kyber với yêu cầu tương thích của phần mềm dùng FIPS 203.

image: https://nhavan.org/anh/van/mat-ma-hoc-64.jpg