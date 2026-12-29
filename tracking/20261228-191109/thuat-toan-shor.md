---
pubDatetime: 2019-04-12T10:10:00Z
title: Thuật toán Shor và mối đe dọa với mật mã đường cong elliptic
description: Thuật toán Shor, công bố năm 1994, chứng minh rằng một máy tính lượng tử đủ mạnh có thể giải bài toán phân tích nhân tử và bài toán logarit rời rạc trong thời gian đa thức, phá vỡ hoàn toàn RSA, Diffie – Hellman và mật mã đường cong.
image: https://nhavan.org/anh/van/mat-ma-hoc-07.jpg
tags:
  - bao mat
  - mat ma hoc
  - thuat toan shor
  - dien toan luong tu
  - quantum computing
  - post quantum
  - hau luong tu
  - ecc
  - rsa
  - qft
  - hidden subgroup
  - harvest now decrypt later
  - grover
  - signal protocol
  - pqxdh
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Thuật toán Shor, công bố năm 1994, chứng minh rằng một máy tính lượng tử đủ mạnh có thể giải bài toán phân tích nhân tử và bài toán logarit rời rạc trong thời gian đa thức, phá vỡ hoàn toàn RSA, Diffie – Hellman và mật mã đường cong._

_Thuật toán Shor, công bố năm 1994, chứng minh rằng một máy tính lượng tử đủ mạnh có thể giải bài toán phân tích nhân tử và bài toán logarit rời rạc trong thời gian đa thức, phá vỡ hoàn toàn RSA, Diffie – Hellman và mật mã đường cong elliptic mà không ảnh hưởng đến bảo mật của các sơ đồ dựa trên mạng lưới như LWE và Kyber._

## Một phát kiến làm rung chuyển giới bảo mật

Khi nhắc đến những thành tựu vĩ đại nhất trong [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) phát triển của khoa học máy tính lý thuyết, thuật toán Shor luôn chiếm một vị trí độc tôn và mang tầm ảnh hưởng thực tiễn sâu rộng đến mức chưa từng có. Được nhà khoa học thiên tài Peter Shor công bố vào năm 1994 trong khoảng thời gian ông làm việc tại phòng thí nghiệm danh tiếng Bell Labs, thuật toán này không chỉ đơn thuần là một công trình toán học xuất sắc mà nó thực sự là một quả bom ném thẳng vào trung tâm của ngành công nghiệp an toàn thông tin toàn cầu.

Thuật toán Shor đã đưa ra một chứng minh toán học sắc bén không thể chối cãi: Nếu nhân loại có khả năng chế tạo ra một hệ thống máy tính [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) sở hữu đủ một số lượng lớn các qubit đạt chất lượng cao, thì những bài toán toán học được xem là bất khả thi đối với máy tính cổ điển như bài toán phân tích nhân tử số nguyên siêu lớn và bài toán logarit rời rạc – vốn đang là trụ cột nền tảng chống đỡ cho sự an toàn của hệ thống RSA, giao thức Diffie – Hellman và toàn bộ mật mã đường cong elliptic – sẽ bị giải quyết gọn gàng trong một khoảng thời gian cực ngắn được tính bằng hàm đa thức.

Trong một thế giới kỹ thuật số hiện đại, nơi mà hầu như toàn bộ cơ sở hạ tầng bảo mật trọng yếu nhất của mạng internet toàn cầu đang sống dựa hoàn toàn vào độ khó [bất khả xâm phạm](https://nhavan.vn/bai-viet/bat-kha-xam-pham) của hai bài toán kể trên, thuật toán Shor đã hiện diện và tạo ra một mối đe dọa mang tính chất hủy diệt tiềm tàng với một quy mô rộng lớn chưa từng được ghi nhận trong lịch sử.

Tầm vóc vĩ đại của thuật toán Shor không chỉ được đo đếm bằng những phép tính kỹ thuật phức tạp bên trong nó, mà còn nằm ở những chân lý sâu xa mà nó đã bóc trần về bản chất thực sự của sự an toàn trong mật mã học. Thực tế đã phơi bày rằng toàn bộ các hệ thống như RSA, Diffie – Hellman và ECC – những bức tường thành đã kiên cường bảo vệ cho hầu hết các luồng giao tiếp điện tử của [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) trong suốt hàng thập kỷ qua – thực chất lại đang được xây dựng hoàn toàn trên một giả định mong manh: Rằng một mô hình máy tính vật lý cụ thể (được định nghĩa là máy tính cổ điển theo mô hình Turing) sẽ không bao giờ có khả năng giải quyết một cách hiệu quả một số những bài toán toán học nhất định.

Bằng sức mạnh của lượng tử, thuật toán Shor đã đập tan giả định đó, chứng minh rằng nó hoàn toàn sai lầm khi được đặt vào trong một mô hình tính toán mang tính chất mở rộng và đa chiều hơn (máy tính lượng tử). Sự sụp đổ của một niềm tin đã tạo ra một áp lực khổng lồ, ép buộc toàn thể cộng đồng mật mã học thế giới phải lao vào một cuộc đua tìm kiếm những bài toán toán học mới khó nhằn hơn – những bài toán phải chứng minh được độ khó tuyệt đối ngay cả khi phải đối mặt với một mô hình tính toán hùng mạnh nhất mà trí tưởng tượng của [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) có thể hình dung ra – để làm một nền móng vững chãi mới cho bảo mật.

Đó cũng chính là nguồn gốc sâu xa dẫn đến sự ra đời của bài toán LWE, nền tảng tinh vi CRYSTALS – Kyber và mở ra cả một kỷ nguyên rực rỡ của ngành mật mã [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh) đang được cả thế giới hướng tới.

## Nền tảng vật lý lượng tử và cơ chế vận hành của thuật toán Shor

Để có thể thực sự thấu hiểu được sự đáng sợ và cơ chế phá mã thần sầu của thuật toán Shor, chúng ta không thể chỉ nhìn vào các công thức toán học khô khan mà bắt buộc phải nắm vững những khái niệm cốt lõi nhất của bộ môn điện toán lượng tử. Khác biệt hoàn toàn với thế giới nhị phân đơn điệu của máy tính [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha), thế giới lượng tử được vận hành bởi những quy luật vật lý kỳ lạ và đầy ma thuật.

Phần nội dung tiếp theo sẽ dẫn dắt người đọc bước vào thế giới vi mô này, bắt đầu bằng việc giải mã khái niệm Qubit và trạng thái chồng chập, thứ mang lại khả năng tính toán song song vượt ngoài sức tưởng tượng.

Tiếp đó, chúng ta sẽ đi sâu vào trái tim của thuật toán Shor: Biến đổi lượng tử Fourier, một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) toán học siêu việt dùng để tìm kiếm các chu kỳ ẩn giấu. Cuối cùng, hiện tượng vướng víu lượng tử, sợi dây liên kết vô hình giữa các hạt hạt vi mô, sẽ được làm sáng tỏ để hiểu rõ cách thức mà thông tin được luân chuyển và xử lý bên trong một cỗ máy tính lượng tử thực thụ.

image: https://nhavan.org/anh/van/thuat-toan-shor-01.jpg

## Qubit, trạng thái chồng chập đa chiều và sức mạnh song song vô hạn

Trong thế giới máy tính cổ điển, một bit thông tin truyền thống chỉ có thể tồn tại ở một trong hai trạng thái duy nhất: Hoặc là 0, hoặc là 1. Tuy nhiên, Qubit (viết tắt của quantum bit) đã mang đến một sự tổng quát hóa khái niệm này bằng các định luật của [cơ học lượng tử](https://nhavan.vn/bai-viet/hoa-hop-luong-tu): Trạng thái vật lý của một qubit được biểu diễn bằng một vector đơn vị nằm lơ lửng bên trong một không gian số phức hai chiều, và nó thường được các nhà khoa học ký hiệu dưới dạng toán học là |ψ⟩ = α|0⟩ + β|1⟩, trong đó hai biến số α và β là các số phức bắt buộc phải thỏa mãn một điều kiện nghiêm ngặt là |α|² + |β|² = 1.

Điều kỳ diệu xảy ra khi chúng ta thực hiện thao tác đo đạc một qubit: Kết quả thu được sẽ là giá trị 0 với một xác suất bằng |α|², hoặc sẽ là giá trị một với một xác suất bằng |β|² – và ngay sau khoảnh khắc bị đo đạc, trạng thái lượng tử của qubit sẽ lập tức _sụp đổ_ (collapse) và biến thành một trạng thái nhị phân tĩnh tương ứng.

Thế nhưng, khoảng thời gian kỳ diệu nhất là khoảng thời gian nằm trước khi quá trình đo đạc diễn ra: Lúc này, một qubit được cho là đang nằm ở trạng thái _chồng chập_ (superposition), nghĩa là nó đang đồng thời mang trong mình đặc tính của cả hai trạng thái 0 và một cùng một lúc.

##

Khi chúng ta mở rộng quy mô và liên kết một hệ thống bao gồm n qubit lại với nhau, không gian trạng thái của hệ thống này sẽ bùng nổ để trở thành một không gian tích tensor có n chiều, bao hàm tới 2^n trạng thái cơ sở độc lập: Được mô tả bằng công thức |ψ⟩ = Σ_{x ∈ {0, 1}^n} α_x |x⟩ với điều kiện tiên quyết là Σ|α_x|² = 1._

Bản chất của công thức này chỉ ra rằng, một hệ thống chứa n qubit có khả năng đồng thời tồn tại ở trạng thái chồng chập của tất cả 2^n trạng thái cơ sở – để dễ hình dung, nếu chúng ta có n = 300 qubit, thì số lượng trạng thái chồng chập này sẽ là một con số khổng lồ, thậm chí còn lớn hơn cả tổng số lượng các nguyên tử đang tồn tại trong toàn bộ vũ trụ mà con người có thể quan sát được.

Sức mạnh tính toán hủy diệt của một cỗ máy tính lượng tử chính là bắt nguồn từ khả năng kỳ diệu này: Nó cho phép hệ thống áp dụng một _biến đổi lượng tử_ lên trên toàn bộ trạng thái chồng chập chứa 2^n trạng thái cơ sở một cách đồng thời chỉ trong một nhịp thao tác duy nhất – đây là một hình thức song song hóa [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) vô tiền khoáng hậu mà không một hệ thống máy tính siêu cấp cổ điển nào có thể nằm mơ tới được.

Mặc dù mang sức mạnh thần thánh, nhưng hệ thống này lại bị trói buộc bởi một giới hạn vật lý vô cùng nghiệt ngã: Hành động đo lường lượng tử sẽ phá hủy hoàn toàn trạng thái chồng chập của hệ thống. Dù cho một hệ thống đang ở trạng thái chồng chập của hàng vạn 2^n trạng thái khác nhau, thì quá trình đo đạc bằng thiết bị vật lý cũng chỉ có thể đưa ra cho chúng ta _một_ kết quả cụ thể duy nhất tương ứng với một xác suất |α_x|². Hoàn toàn không có bất kỳ một cách thức nào cho phép chúng ta có thể đọc ra được toàn bộ 2^n giá trị dữ liệu đó cùng một lúc._

Do đó, nghệ thuật và độ khó trong việc thiết kế một thuật toán lượng tử chính là làm thế nào để các kỹ sư có thể sắp xếp và điều chỉnh các biên độ của trạng thái chồng chập một cách khéo léo, sao cho những trạng thái chứa đựng đáp án đúng đắn mà chúng ta mong muốn sẽ sở hữu một biên độ xác suất cực kỳ lớn, trong khi đó những trạng thái chứa đáp án sai lệch không mong muốn sẽ bị ép phải tự triệt tiêu lẫn nhau (thông qua hiện tượng giao thoa hủy, destructive interference) ngay trong thời điểm đo lường – những kỹ thuật tinh xảo này được giới chuyên môn gọi bằng thuật ngữ _tăng cường giao thoa_ (constructive interference) và _triệt tiêu giao thoa_ (destructive interference).

### Biến đổi lượng tử Fourier và chìa khóa giải mã bài toán chu kỳ

Trái tim và cũng là bộ não trung tâm của thuật toán Shor chính là công cụ Biến đổi lượng tử Fourier (QFT – Quantum Fourier Transform). Về mặt bản chất, QFT thực chất là một phiên bản lượng tử hóa siêu việt của công cụ biến đổi Fourier rời rạc (DFT) quen thuộc trong toán học cổ điển, mang chức năng ánh xạ một cơ sở tính toán thông thường sang một cơ sở tính toán theo không gian Fourier.

Công thức định nghĩa của QFT hoạt động trên không gian N chiều được mô tả như sau: QFT|j⟩ = (1/√N) Σ_{k=0}^{N – 1} e^(2πijk/N) |k⟩._

Điểm đột phá của QFT là nó có thể được các máy tính lượng tử thực thi chỉ bằng một lượng khoảng O(log²N) phép tính cổng lượng tử – một sự cắt giảm tài nguyên kinh ngạc nếu đem so sánh với mức O(N log N) phép tính mà thuật toán FFT trên máy tính cổ điển phải thực hiện. Tuy nhiên, một số kỹ sư xử lý tín hiệu số thường [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) rằng QFT không thể thay thế FFT trong các ứng dụng nén âm thanh hoặc xử lý hình ảnh vì QFT không xuất ra một phổ tần số liên tục mà chỉ cho phép đo xác suất.

Điều này hoàn toàn đúng, việc áp dụng QFT đòi hỏi một quy trình thiết lập trạng thái vô cùng phức tạp, không giống như việc nạp một mảng dữ liệu vào FFT. Thế nhưng, QFT có nghĩa là hệ thống cho phép thực hiện việc biến đổi Fourier trực tiếp trên _một trạng thái chồng chập_ chứa N trạng thái khác nhau trong một khoảng thời gian siêu ngắn chỉ là O(log²N).

Sức mạnh thực sự của QFT được phô diễn khi nó được dùng để giải quyết Bài toán tìm chu kỳ (period finding) một cách cực kỳ hiệu quả: Giả sử chúng ta có một hàm số f: Z → Z mang một chu kỳ tuần hoàn là r (điều này có nghĩa là f(x + r) = f(x) luôn đúng cho mọi giá trị x), và nhiệm vụ đặt ra là hãy tìm ra giá trị của r. Thuật toán lượng tử sẽ xử lý bài toán này thông qua một trình tự các bước như sau: Đầu tiên, hệ thống sẽ chuẩn bị một trạng thái chồng chập đồng đều chứa tất cả các giá trị đầu vào |x⟩; tiếp theo, hệ thống sẽ thực hiện tính toán giá trị f(x) và lưu nó vào một thanh ghi thứ hai (đồng thời tạo ra sự vướng víu giữa hai thanh ghi này); bước thứ ba, hệ thống sẽ tiến hành đo đạc thanh ghi thứ hai (hành động này sẽ làm sụp đổ thanh ghi đầu tiên và biến nó trở về trạng thái chồng chập của tất cả các giá trị x nào có cùng chung một giá trị f(x)); sau đó, hệ thống sẽ áp dụng QFT trực tiếp lên trên thanh ghi đầu tiên; và cuối cùng, hệ thống sẽ thực hiện việc đo đạc và thu lấy kết quả – với một xác suất [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) cực kỳ cao, kết quả thu được sẽ luôn là một con số nằm rất gần với một bội số của N/r, từ đó cho phép các nhà khoa học dễ dàng suy luận ra chính xác giá trị của r thông qua phương pháp toán học phân số tiếp liên (continued fractions).

Toàn bộ cái quá trình tính toán phức tạp này chỉ đòi hỏi một mức chi phí tài nguyên là O(log³N) phép tính cổng lượng tử – một mức thời gian nằm trong giới hạn đa thức nếu so với độ dài bit của con số N. Đây thực sự là một bước tiến mang tính chất đột phá lịch sử: Bởi vì nếu sử dụng phương pháp máy tính cổ điển để tìm chu kỳ hàm, hệ thống sẽ cần phải tiêu tốn một khoảng thời gian lên đến O(√r) phép tính (tương đương với mức độ khó của một cuộc tấn công sinh nhật) – một mức thời gian sẽ bùng nổ theo cấp số mũ mỗi khi giá trị của r trở nên lớn hơn.

QFT đã làm nên phép màu khi nó thành công kéo giảm độ phức tạp từ cấp số mũ chết người trở về mức độ đa thức ngoan ngoãn nhờ vào việc khai thác triệt để hiện tượng giao thoa lượng tử.

### Sợi dây liên kết kiến tạo sức mạnh

Khái niệm Vướng víu lượng tử (quantum entanglement) dùng để mô tả một hiện tượng vật lý kỳ lạ nơi mà trạng thái của hai hay nhiều qubit không thể nào được miêu tả một cách độc lập và tách biệt khỏi nhau. Một ví dụ mang tính chất kinh điển và đơn giản nhất cho hiện tượng này là Trạng thái Bell, được biểu diễn bằng công thức (|00⟩ + |11⟩)/√2: Khi chúng ta thực hiện đo đạc qubit đầu tiên, nó có thể cho ra kết quả là 0 hay một với một xác suất cơ hội chia đều bằng nhau, nhưng điều đáng sợ là bất kể kết quả của qubit thứ nhất là gì đi chăng nữa, thì ngay lập tức khi chúng ta đo đạc qubit thứ hai, nó cũng sẽ cho ra một kết quả giống y hệt như vậy – dẫu cho hai qubit này đang bị cách ly và đặt ở những vị trí cách xa nhau hàng vạn dặm về mặt không gian vật lý.

Khi được áp dụng vào bên trong thuật toán Shor, hiện tượng vướng víu này được các nhà thiết kế sử dụng như một sợi dây liên kết vô hình giữa thanh ghi chứa dữ liệu đầu vào và thanh ghi chứa dữ liệu hàm tính toán: Ngay sau khi hệ thống hoàn tất việc tính toán f(x) đồng loạt cho tất cả các giá trị x cùng một lúc, hai thanh ghi này sẽ bị trói buộc và vướng víu vào nhau – điều này có nghĩa là chỉ cần chúng ta biết được giá trị hiện tại của thanh ghi hàm thì ngay lập tức chúng ta sẽ xác định được chính xác trạng thái chồng chập nào của thanh ghi đầu vào vẫn còn đang được giữ lại.

Trong quá trình vận hành, khi hệ thống thực hiện đo đạc trên thanh ghi hàm và nhận về được một giá trị cụ thể y = f(x₀), toàn bộ thanh ghi đầu vào sẽ lập tức bị ép phải sụp đổ và đưa về một trạng thái chồng chập đồng đều chứa tất cả các giá trị x thỏa mãn điều kiện f(x) = y – về mặt toán học, điều này tương đương với việc tập hợp tất cả các phần tử đang cùng nằm trong một lớp tương đương theo modulo của chu kỳ r. Bước sụp đổ có chủ đích này chính là một sự chuẩn bị hoàn hảo và không thể tuyệt vời hơn để dọn đường cho thuật toán QFT có thể tiến vào và trích xuất thành công những thông tin vô giá về chu kỳ.

## Phân tích tác động của thuật toán Shor lên các hệ thống mã hóa

Tuy mang trong mình một sức mạnh tính toán kinh hồn bạt vía, nhưng thuật toán Shor lại không hề chọn cách tiếp cận trực diện bằng bạo lực. Thay vì trực tiếp nhúng tay vào việc giải quyết bài toán phân tích nhân tử hay bài toán [logarit rời rạc](https://nhavan.vn/bai-viet/mat-ma-duong-cong) một cách thô bạo, sự tài tình của thuật toán Shor nằm ở chỗ nó khéo léo quy giảm những bài toán phức tạp này về thành một bài toán tìm chu kỳ cơ bản, nơi mà công cụ QFT có thể phát huy tối đa sức mạnh giải quyết vô cùng hiệu quả.

Phần nội dung dưới đây sẽ mổ xẻ chi tiết quá trình quy giảm này đối với hai hệ thống [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) nền tảng nhất của mạng internet.

Trước tiên, hệ thống RSA lừng danh sẽ bị đưa lên bàn mổ để xem xét cách thức mà thuật toán Shor biến việc tìm nhân tử trở thành một trò chơi tìm chu kỳ đơn giản. Sau đó, chúng ta sẽ hướng mũi dùi vào các hệ thống mã hóa dựa trên nền tảng đường cong elliptic và giao thức Diffie – Hellman, để chứng kiến sự sụp đổ của bài toán logarit rời rạc trước sức mạnh toán học không thể cản phá của công nghệ lượng tử.

### Sự sụp đổ của hệ thống RSA dưới góc nhìn của thuật toán Shor

Bức tường bảo mật kiên cố của hệ thống mã hóa RSA bao năm qua hoàn toàn dựa dẫm vào độ khó khổng lồ của việc phân tích một con số N = p × q (là tích của hai số nguyên tố cực kỳ lớn) thành các nhân tử cấu thành p và q. Bằng [trí tuệ](https://nhavan.vn/bai-viet/lua-chon-thanh-cong) của mình, nhà khoa học Shor đã đưa ra một chứng minh khẳng định rằng quá trình phân tích nhân tử này hoàn toàn có thể được quy giảm về thành một bài toán tìm chu kỳ thông qua một chuỗi các bước cực kỳ logic như sau:

– Bước 1: Hệ thống sẽ chọn ngẫu nhiên một con số a nằm trong khoảng từ [2, N – 1]. Nếu như hàm ước chung lớn nhất gcd(a, N) trả về kết quả lớn hơn 1, thì xin chúc mừng, chúng ta đã tình cờ tìm được ngay nhân tử của N (dù trường hợp này cực kỳ hiếm khi xảy ra và trong thực tế triển khai thường bị bỏ qua).

Tuy nhiên, nếu kết quả ngược lại, hệ thống sẽ tiến hành thiết lập và xét một hàm số f(x) = aˣ (mod N) – và đặc tính của hàm này là nó sẽ luôn tuần hoàn với một chu kỳ r được xác định là bậc nhỏ nhất của a theo modulo N.

– Bước 2: Hệ thống sẽ huy động công cụ QFT chạy trên máy tính lượng tử để truy tìm ra giá trị của r trong một khoảng thời gian ngắn tương đương hàm đa thức.

– Bước 3: Nếu như giá trị r tìm được là một số lẻ hoặc thỏa mãn điều kiện a^(r/2) ≡ – 1 (mod N), hệ thống sẽ phải thực hiện lại từ đầu với một con số a hoàn toàn khác. Nếu không vướng phải điều kiện trên, toán học đã chứng minh được rằng với một xác suất cơ hội lên đến ít nhất là 1/2, chắc chắn ít nhất một trong hai phép tính gcd(a^(r/2) – 1, N) hay gcd(a^(r/2) + 1, N) sẽ mang lại kết quả là một nhân tử không hề tầm thường của N. Toàn bộ quá trình tính toán tìm ước chung lớn nhất GCD này cũng chỉ tiêu tốn một khoảng thời gian cỏn con là O(log²N).

Tổng kết lại toàn bộ chu trình, thuật toán Shor sẽ chỉ cần một lượng tài nguyên là O(log³N) [phép tính lượng tử](https://nhavan.vn/bai-viet/luong-tu-song-song) để có thể phơi bày nhân tử ẩn giấu của con số N – một khoảng thời gian được đánh giá là thời gian đa thức nếu tính theo số lượng bit của con số N đó. Sự kinh khủng của con số này sẽ hiển hiện rõ ràng nhất khi chúng ta đem nó ra so sánh với thuật toán phân tích nhân tử chạy trên máy tính cổ điển được đánh giá là tốt nhất hiện nay (thuật toán General Number Field Sieve – GNFS) đang sở hữu một độ phức tạp khủng khiếp lên tới exp(O((log N)^(1/3) × (log log N)^(2/3))) – một sự bùng nổ thời gian theo cấp số mũ phụ.

Sự chênh lệch này là một sự cải thiện vận tốc đáng sợ theo cấp số mũ: Để bẻ khóa một hệ thống RSA – 2048, thuật toán GNFS trên máy tính cổ điển sẽ cần khoảng 2^100 phép tính rườm rà, trong khi đó, thuật toán Shor chỉ yêu cầu một khối lượng công việc bé nhỏ vào khoảng log³(2^2048) ≈ (2048)³ ≈ 10^10 phép tính lượng tử – một nhiệm vụ hoàn toàn mang tính chất khả thi và dễ dàng thực hiện đối với các nền tảng phần cứng lượng tử sẽ xuất hiện trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) không xa.

Rất nhiều nhà mật mã học cổ điển từng đưa ra các phân tích phản biện nhằm cứu vãn tình thế, [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) rằng chi phí để duy trì trạng thái vướng víu lượng tử cho hàng nghìn qubit trong thời gian chạy QFT sẽ tiêu tốn một lượng năng lượng lớn hơn cả việc dùng siêu máy tính chạy GNFS.

Dẫu vậy, các tiến bộ về vật liệu siêu dẫn đang ngày càng giảm thiểu chi phí năng lượng này, biến lập luận phản biện trên trở thành một hy vọng mong manh bị thời gian bào mòn.

image: https://nhavan.org/anh/van/mat-ma-hoc-07.jpg

Chứng minh toán học giải thích nguyên lý tại sao bước thứ ba lại có thể hoạt động thành công được xây dựng dựa trên lý thuyết số sơ cấp: Nếu như r là bậc của số a theo modulo N = p × q, và nếu như r là một số chẵn kết hợp với điều kiện a^(r/2) ≢ – 1 (mod N), thì dựa theo Bổ đề Trung Hoa (Chinese Remainder Theorem), giá trị a^(r/2) được xác định chính là một căn bậc hai không tầm thường của con số một theo modulo N. Xét trong không gian Zₙ, phương trình x² ≡ một (mod N) sẽ luôn có bốn nghiệm phân biệt: X ≡ ±1 (mod p) và x ≡ ±1 (mod q), tương ứng với sự tồn tại của bốn nghiệm nằm trong Zₙ.

Nếu như giá trị a^(r/2) rơi vào trường hợp là một trong hai nghiệm không tầm thường đó (có nghĩa là nó ≢ ±1 (mod N)), thì kết quả của phép tính gcd(a^(r/2) ± 1, N) chắc chắn sẽ lôi ra ánh sáng nhân tử p hay nhân tử q của hệ thống.

### Sự vô hiệu hóa đối với giao thức Diffie – Hellman và nền tảng ECC

Khối tảng đá bảo vệ sự an toàn cho giao thức Diffie – Hellman và hệ thống ECC bao năm qua luôn được đặt trên vai của độ khó bài toán logarit rời rạc: Giả sử có một nhóm G (có thể là một nhóm nhân hoạt động theo modulo của một số nguyên tố, hay phức tạp hơn là một nhóm điểm nằm trên một đường cong elliptic), đi kèm với phần tử sinh g và một giá trị h = g^x, nhiệm vụ là hãy tìm ra cho bằng được giá trị [ẩn số](https://nhavan.vn/bai-viet/chu-x-bi-an) x. Dưới lăng kính của thuật toán Shor, bài toán logarit rời rạc này sẽ bị giải quyết gọn gàng bằng một biến thể tương tự như cách nó đã phân tích nhân tử:

Về bản chất toán học, bài toán logarit rời rạc có thể được coi là hoàn toàn tương đương với việc đi tìm một chu kỳ tuần hoàn của hàm số f(j, k) = g^j × h^(−k) (mod p) hoạt động trên không gian nhóm Z × Z. Hàm số này sở hữu một chu kỳ (r, x) trong đó biến số r chính là bậc của phần tử g. Thông qua kỹ thuật chuẩn bị một trạng thái chồng chập đồng đều bao trùm trên cả hai [chiều không gian](https://nhavan.vn/bai-viet/ket-cau-thoi-gian) và tiến hành áp dụng công cụ QFT phiên bản hai chiều, thuật toán Shor sẽ nhẹ nhàng tìm ra được giá trị (r, x) trong một giới hạn thời gian cực ngắn chỉ là O(log³p) – một lượng thông tin đã là quá đủ để có thể phục hồi lại giá trị x = log_g(h) một cách trọn vẹn. Nếu xét với điều kiện |G| = q (đại diện cho bậc của nhóm), thuật toán Shor có thể tiêu diệt bài toán logarit rời rạc chỉ trong vòng O(log³q) phép tính lượng tử._

Để hình dung sự đáng sợ này trong thực tế, đối với hệ thống mã hóa ECC đang hoạt động trên nền tảng Curve25519 (với q ≈ 2^252), thuật toán Shor sẽ chỉ tiêu tốn một con số khoảng (252)³ ≈ 10^7 phép tính lượng tử – một sự đối lập hoàn toàn đến mức nực cười khi so sánh với kỹ thuật tấn công brute – force cổ điển tốn kém phải cần đến 2^126 phép tính.

Đây quả thực là một sự cải thiện mang tính chất hủy diệt theo cấp số mũ khổng lồ.

Để thực thi điều này, thuật toán Shor sẽ cần được cung cấp khoảng 2330 qubit hoạt động trong điều kiện lý tưởng không mắc lỗi để có thể giải quyết thành công bài toán logarit rời rạc ECC 256 bit; và nếu tính trong điều kiện các qubit vật lý vẫn còn tỷ lệ lỗi như hiện tại (~0.1%), thì [giới khoa học](https://nhavan.vn/bai-viet/dong-vat-choi-dua) ước tính sẽ cần một cỗ máy sở hữu khoảng từ ba đến 20 triệu qubit vật lý để có thể chạy thuật toán Shor ở một mức độ đủ độ tin cậy.

Điểm mấu chốt không thể phủ nhận ở đây là thuật toán Shor _thực sự_ và _chắc chắn_ áp dụng được cho cả hai loại bài toán phân tích nhân tử và logarit rời rạc – bởi vì cả hai bài toán này đều mang trong mình một cấu trúc ẩn có dạng tuần hoàn chu kỳ nằm bên trong một nhóm Abel, một môi trường mà công cụ QFT sinh ra để khai thác và tỏa sáng.

Những lập luận này tuyệt đối không phải là một dạng giả thuyết nằm trên giấy mà nó là những kết quả toán học đã được chứng minh một cách chặt chẽ và không thể phản bác.

Dẫu cho các hệ thống phần cứng lượng tử ở thời điểm hiện tại vẫn chưa thể đạt tới sức mạnh cần thiết để tiến hành tấn công trực tiếp vào các hệ thống ECC đang hoạt động trong thực tế, nhưng tính đúng đắn và sức công phá của thuật toán này là điều mà không một nhà khoa học nào dám buông lời nghi ngờ.

image: https://nhavan.org/anh/van/thuat-toan-shor-02.jpg

## Nguyên lý sinh tồn của hệ thống LWE và Kyber trước bão lượng tử

Một câu hỏi mang tính chất then chốt và sống còn thường xuyên được đặt ra khi xem xét bối cảnh hoạt động của giao thức Signal Protocol: Tại sao thuật toán Shor với sức mạnh vô song có thể phá vỡ tan nát hệ thống ECC (vốn là nền tảng cốt lõi của giao thức X3DH) nhưng nó lại hoàn toàn bất lực và không thể nào phá vỡ được hệ thống Module – LWE (vốn là nền tảng sức mạnh của [thuật toán Kyber](https://nhavan.vn/bai-viet/bai-toan-learning-with-errors) được sử dụng trong PQXDH)?

Việc tìm ra lời giải cho câu hỏi này sẽ giúp chúng ta [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) được ranh giới mong manh giữa sự sống và cái chết của các hệ thống mật mã trong kỷ nguyên lượng tử.

Phần tiếp theo sẽ tập trung phân tích sâu vào cấu trúc toán học của các hệ thống, chỉ ra lý do tại sao cấu trúc nhóm ẩn lại là một điểm yếu chết người mà các thuật toán mã hóa thế hệ cũ mắc phải, và cách thức mà bài toán LWE đã né tránh được lưỡi hái tử thần của Shor. Tiếp đó, chúng ta cũng sẽ tìm hiểu về thuật toán Grover, một đối thủ lượng tử khác, để xem liệu nó có thể tạo ra được sức công phá khủng khiếp nào đối với Kyber hay không.

Cuối cùng, bóng ma của thuật toán Simon, một mối đe dọa mang tính chất lý thuyết đối với các hệ thống mật mã đối xứng, sẽ được đưa ra xem xét nhằm cung cấp một cái nhìn toàn diện nhất về năng lực phòng thủ của các hệ thống trước mọi phương thức tấn công lượng tử.

### Sự vắng bóng của cấu trúc nhóm ẩn trong LWE

Thuật toán Shor, dù mạnh mẽ đến đâu, thực chất lại là một dạng thuật toán mang tính chất đặc thù được thiết kế để nhắm riêng vào một mục tiêu duy nhất: Giải quyết Bài toán _Tìm Nhóm Con Ẩn_ (Hidden Subgroup Problem – HSP) hoạt động trên các nhóm Abel. Định nghĩa của bài toán này như sau: Giả sử có một nhóm Abel G và một hàm số f: G → S mang giá trị là một hằng số khi xét trên các lớp tương đương (cosets) của một nhóm con ẩn H < G, thì bài toán HSP sẽ yêu cầu người giải phải tìm ra cho bằng được nhóm H đó.

Sức mạnh của công cụ QFT khi hoạt động trên nhóm Abel G là nó có thể giải quyết gọn gàng bài toán này trong một khoảng thời gian giới hạn bằng hàm đa thức.

Trong toán học, bài toán phân tích nhân tử hoàn toàn có thể được quy đổi về thành một dạng bài toán HSP hoạt động trên tập hợp Z (tức là nhóm số nguyên chứa phép cộng): Bậc của một số a tính theo modulo N sẽ chính là chu kỳ tuần hoàn của hàm số f(x) = aˣ (mod N), và nó mang sự tương ứng trực tiếp với nhóm con ẩn H = rZ < Z. Tương tự như vậy, bài toán logarit rời rạc cũng có thể bị quy đổi về thành bài toán HSP hoạt động trên tập Z × Z: Lúc này nhóm con ẩn sẽ có định dạng là H = {(j, k): G^j × h^(−k) = 1} < Z × Z, được hệ thống sinh ra bởi một vector (r, x).

Đặc điểm chung chết người của cả hai bài toán này là chúng đều là những bài toán HSP hoạt động trên nền tảng nhóm Abel và do đó, công cụ QFT hoàn toàn có khả năng giải quyết được chúng.

Điều làm nên sự vĩ đại và bất tử của bài toán LWE chính là việc nó _hoàn toàn không chứa đựng bất kỳ một cấu trúc nhóm con ẩn nào._ Bản chất của bài toán LWE là yêu cầu người giải phải phân biệt được sự khác nhau giữa một phân phối có dạng (A, As + e) với một dạng (A, b_random) – và đây tuyệt đối không phải là một dạng bài toán liên quan đến việc tìm kiếm chu kỳ hay nhóm con. Trong thế giới toán học, hoàn toàn không có một cách thức tự nhiên nào có thể giúp cho kẻ thù xây dựng được một hàm số f có tính chất chu kỳ được xuất phát từ bài toán LWE._

Những kẻ tấn công hoàn toàn không có cơ hội để có thể ép bài toán LWE nằm dưới một định dạng HSP và do hệ quả tất yếu đó, công cụ QFT siêu việt trở thành một thứ vô dụng không thể giúp ích được gì. Phải nhấn mạnh rằng, toàn bộ sức mạnh hủy diệt của thuật toán Shor đều được khơi nguồn và đến từ khả năng khai thác cấu trúc nhóm ẩn – nếu như không có sự tồn tại của cấu trúc đó, thuật toán Shor sẽ chỉ là một mớ lý thuyết vô dụng.

Có những nhà nghiên cứu lượng tử bảo thủ lập luận rằng có thể tồn tại những thuật toán lượng tử chưa được [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu) có khả năng khai thác cấu trúc của mạng lưới đa chiều.

Tuy nhiên, hàng thập kỷ nghiên cứu chuyên sâu đã chứng minh rằng các nỗ lực ánh xạ không gian mạng lưới vào các bộ biến đổi lượng tử đều dẫn đến sự phân tán xác suất không thể kiểm soát, triệt tiêu hoàn toàn hy vọng về một thuật toán tối ưu hóa tương tự Shor.

Bài toán SVP (Shortest Vector Problem) hoạt động trên các mạng lưới cũng sở hữu một đặc tính tuyệt vời tương tự là không hề mang trong mình cấu trúc nhóm con ẩn theo một định nghĩa có thể giải quyết được bằng sức mạnh của QFT. Mặc dù trong giới học thuật đã có một số những nỗ lực [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) nhằm quy giảm bài toán SVP này về thành một dạng bài toán HSP hoạt động trên các nhóm không phải là Abel (non – abelian HSP) – ví dụ như nghiên cứu của hai nhà khoa học Regev và Wittek vào năm 2012 đã đưa ra bằng chứng cho thấy SVP có thể được quy giảm về thành một dạng _dihedral HSP_ – thế nhưng, một sự thật đáng mừng là cho đến nay vẫn hoàn toàn không có bất kỳ một thuật toán lượng tử nào hoạt động hiệu quả được con người tìm ra để giải quyết bài toán non – abelian HSP, kể cả đó là bài toán dihedral HSP.

### Giới hạn sức mạnh của thuật toán Grover trước hệ thống LWE

Bên cạnh Shor, thuật toán Grover (do nhà khoa học Lov Grover phát minh vào năm 1996) cũng là một cái tên đáng gờm, nó là một loại thuật toán lượng tử mang tính chất tổng quát giúp gia tăng tốc độ tìm kiếm trong một không gian ngẫu nhiên, kéo giảm mức độ từ O(N) xuống chỉ còn O(√N). Tuy nhiên, cần phải nhìn nhận rõ ràng rằng đây chỉ là một sự cải thiện đạt mức độ bậc hai, chứ hoàn toàn không mang tầm vóc của một sự cải thiện mang tính nhảy vọt theo cấp số mũ giống như thuật toán Shor.

Thuật toán Grover có đặc tính linh hoạt cao khi nó có thể áp dụng được cho bất kỳ một dạng bài toán tìm kiếm trên không gian ngẫu nhiên nào, bao hàm cả các cuộc tấn công vét cạn brute – force nhắm vào hệ thống khóa đối xứng, các hàm băm và đương nhiên là cả bài toán LWE.

Ảnh hưởng mà thuật toán Grover có thể gây ra cho hệ thống LWE được tính toán như sau: Một cuộc tấn công vét cạn brute – force nhằm truy tìm vector bí mật s nằm trong không gian Zq^n sẽ đòi hỏi một lượng tài nguyên là O(q^n) phép tính nếu chạy trên máy tính cổ điển, nhưng con số này sẽ giảm xuống chỉ còn O(q^(n/2)) phép tính lượng tử nếu kẻ tấn công sử dụng thuật toán Grover.

Tuy nhiên, trong thực tế triển khai với các con số tham số n = 1024 và q = 3329 được thiết lập trong hệ thống Kyber – 1024, thì cả hai khối lượng tính toán khổng lồ q^1024 lẫn q^512 đều là những con số nằm ngoài trí tưởng tượng và hoàn toàn không thể nào tính toán nổi trong thế giới thực tế – khoảng cách giữa chúng vẫn luôn là một khoảng cách chạy theo cấp số mũ của biến n, chứ không phải chỉ là một hệ số cố định nhỏ bé.

Sự xuất hiện của thuật toán Grover thực chất chỉ khiến cho mức độ bảo mật ước tính của hệ thống bị sụt giảm theo một hệ số bằng một nửa số lượng bit – ví dụ như với hệ thống Kyber – 1024, mức độ bảo mật sẽ bị giảm từ mốc 256 bit cổ điển tụt xuống còn khoảng 128 bit lượng tử (nếu tính toán một cách chính xác hơn, thì mức độ này sẽ rơi vào khoảng 178 đến 230 bit tùy thuộc theo từng phương pháp đo lường, bởi vì các thuật toán tấn công hệ thống mạng lưới mang lại kết quả tốt nhất hiện nay hoàn toàn không phải là các thuật toán brute – force đơn giản).

Một điều cực kỳ quan trọng mà mọi kỹ sư cần phải phân biệt rõ ràng: Tác động của thuật toán Shor giáng đòn lên hệ thống ECC là việc kéo hệ thống từ trạng thái _an toàn thực tiễn_ (với 2^126 phép tính, không thể nào bị thực hiện) rơi tự do xuống trạng thái _không hề an toàn_ (chỉ với 2^7 phép tính, một tác vụ hoàn toàn vô cùng khả thi) – đây là một sự suy giảm mang tính tàn phá theo cấp số mũ.

Trong khi đó, tác động mà thuật toán Grover có thể gây ra đối với hệ thống Kyber chỉ đơn thuần là việc kéo nó từ một trạng thái _an toàn thực tiễn_ (với 2^256 phép tính) chuyển sang một trạng thái _vẫn duy trì được mức an toàn thực tiễn_ (với 2^128 phép tính) – sự suy giảm này chỉ mang tính hệ số bề mặt nhưng về bản chất, khối lượng tính toán vẫn hoàn toàn nằm ngoài tầm với của các cỗ máy tính hiện đại.

Đây thực sự là một sự khác biệt sâu sắc về mặt bản chất và phân loại (qualitative difference), chứ không chỉ đơn thuần là một cuộc đua về số lượng: Trong khi thuật toán Shor đẩy toàn bộ sinh mệnh của ECC vào một mối đe dọa mang tính thực sự sống còn; thì thuật toán Grover chỉ mang ý nghĩa cảnh báo, đòi hỏi các nhà phát triển phải chú ý và chọn các mức tham số cho LWE lớn hơn một chút để luôn giữ được khoảng cách an toàn.

### Sự vô hại của thuật toán Simon trong các mô hình tấn công thực tiễn

Thuật toán Simon (do nhà khoa học Daniel Simon sáng tạo ra vào năm 1994) là một loại thuật toán lượng tử có khả năng giải quyết một dạng bài toán tìm chu kỳ mang tính chất đặc biệt chỉ trong một giới hạn thời gian tuyến tính, mang lại một tốc độ nhanh hơn theo hàm mũ so với bất kỳ một thuật toán cổ điển nào nếu giải quyết cùng một dạng bài toán đó.

Vai trò của thuật toán Simon mang một ý nghĩa cực kỳ quan trọng trong chuyên ngành lý thuyết độ phức tạp lượng tử, bởi vì nó chính là dạng bài toán đầu tiên mang lại một chứng minh khẳng định về sự _chia tách_ (separation) cực kỳ rõ ràng giữa hai không gian BPP (tức là không gian đa thức cổ điển mang tính xác suất) và không gian BQP (tức là không gian đa thức lượng tử).

Thuật toán Simon được cho là có mang theo một vài tác động tiềm tàng có thể gây tổn hại lên một số các sơ đồ mật mã đối xứng nhất định nếu xét trong một mô hình tấn công lượng tử được đánh giá là mạnh mẽ nhất – đó là mô hình _truy cập chồng chập lượng tử_ (quantum superposition access – QSA), một môi trường giả định trong đó kẻ thù có khả năng tùy ý thực hiện các truy vấn hướng vào các oracle mã hóa bằng các loại trạng thái lượng tử siêu vị.

Một vài bản phân tích chuyên sâu đã chỉ ra rằng các hệ thống mã hóa nổi tiếng như AES, giao thức GHASH (được tích hợp bên trong hệ thống AES – GCM) và một vài dạng sơ đồ MAC hoàn toàn có thể bị kẻ thù phân biệt hoặc bị giả mạo một cách dễ dàng nếu chúng hoạt động trong môi trường mô hình QSA. Tuy nhiên, một điểm yếu cực lớn là việc xây dựng một mô hình QSA trong thực tế lại là một mô hình tấn công mang đậm tính chất [khoa học viễn tưởng](https://nhavan.vn/bai-viet/khoa-hoc-vien-tuong) và vô cùng phi thực tế: Trong một cuộc tấn công thực tế, một kẻ thù chỉ có thể âm thầm quan sát các luồng lưu lượng mạng bằng các công cụ cổ điển, chúng hoàn toàn không có bất kỳ một khả năng vật lý nào để tiến hành truy vấn các oracle mã hóa bằng một trạng thái lượng tử cao cấp.

Nếu chúng ta đặt bài toán vào trong một mô hình tấn công mang tính thực tiễn và [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) hơn (mô hình _truy cập lượng tử vào dữ liệu công khai, truy cập cổ điển vào oracle_), thì sức mạnh của thuật toán Simon hoàn toàn không có cơ sở nào để áp dụng được, và kết quả là thuật toán mã hóa AES – 256 vẫn sẽ sừng sững an toàn ở một mức độ 128 bit lượng tử nhờ vào hàng rào của thuật toán Grover.

Hệ thống bài toán LWE khi được đặt vào trong môi trường mô hình QSA cũng đã được rất nhiều nhóm nhà nghiên cứu tiến hành phân tích và mổ xẻ; kết quả hiện tại thu được đã chứng minh rõ ràng rằng hoàn toàn không có bất kỳ một cuộc tấn công QSA nào có thể mang lại hiệu quả cao hơn một cách đáng kể nếu mang ra so sánh với những thuật toán tấn công hệ thống mạng lưới cổ điển mang lại [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) tốt nhất.

Đây chính là bằng chứng đanh thép cho thấy tính chất bảo thủ cực kỳ kiên cố của nền tảng LWE: Nó không những vững vàng an toàn tuyệt đối khi đối mặt với các mô hình tấn công hoạt động trong thực tế, mà nó còn thể hiện một năng lực kháng cự cực kỳ xuất sắc ngay cả khi bị đặt vào trong những mô hình tấn công mang tính chất lý thuyết mạnh mẽ và khắc nghiệt hơn rất nhiều.

Một vài luận điểm phản biện mang tính báo động cho rằng các tiến bộ về bộ lặp lượng tử (quantum repeater) có thể biến mô hình QSA thành hiện thực trong mạng lưới internet tương lai.

Dù điều này có thể xảy ra trong một tầm nhìn vài chục năm tới, sự an toàn nội tại của LWE vẫn là một chiếc phao cứu sinh vững chắc, đảm bảo dữ liệu không bị thỏa hiệp ngay cả trên một hạ tầng mạng bị lượng tử hóa hoàn toàn.

## Tình hình thực tiễn và dự báo tương lai của kỷ nguyên điện toán lượng tử

Để có thể hiểu và đánh giá đúng được mức độ đe dọa thực sự của cuộc cách mạng điện toán lượng tử, chúng ta bắt buộc phải có một cái nhìn khách quan và thực tế về khoảng cách công nghệ khổng lồ giữa những cỗ máy tính lượng tử non trẻ hiện tại với cái ngưỡng sức mạnh kinh khủng cần thiết để có thể kích hoạt thành công thuật toán Shor nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) phá vỡ hệ thống ECC.

Mặc dù những đột phá trong [phòng thí nghiệm](https://nhavan.vn/bai-viet/nguon-goc-su-song) luôn là những tiêu điểm hấp dẫn trên mặt báo, nhưng hành trình biến một lý thuyết lượng tử trở thành một thiết bị phần cứng hoạt động ổn định là một bài toán kéo dài nhiều thập kỷ. Phần dưới đây sẽ khắc họa lại những rào cản vật lý khổng lồ mà các kỹ sư điện toán lượng tử đang phải đối mặt.

Không chỉ dừng lại ở các thách thức kỹ thuật, chúng ta sẽ xem xét một nguy cơ hiện hữu và trực tiếp hơn rất nhiều: Chiến lược thu thập trước giải mã sau của các tổ chức tình báo, một mối đe dọa đang âm thầm tích tụ từng ngày. Cuối cùng, việc điểm qua các xu hướng phát triển và các mốc thời gian dự kiến của các ông lớn công nghệ sẽ giúp cung cấp một bức tranh toàn cảnh về cuộc chạy đua vũ trang lượng tử trên quy mô toàn cầu.

### Khoảng cách khổng lồ từ lý thuyết toán học đến ứng dụng thực hành

Để thuật toán Shor có thể vận hành trơn tru, một cỗ máy tính lượng tử cần phải đáp ứng được các yêu cầu vô cùng khắc nghiệt: Nó phải sở hữu một lượng qubit cực kỳ lớn; với một tỷ lệ lỗi vật lý trên từng qubit cực kỳ thấp; nó phải duy trì được tính kết hợp lượng tử (coherence time) đủ dài để thuật toán có thể hoàn tất; và cấu trúc của mạch lượng tử (quantum circuit) cũng phải đủ sâu để có thể gánh vác được toàn bộ các phép tính phức tạp của thuật toán QFT và hàm oracle.

Nếu nhìn vào bức tranh thực tế hiện tại, thì khoảng cách kỹ thuật giữa những yêu cầu khắt khe này với các hệ thống phần cứng đang có là một khoảng trống khổng lồ đến mức choáng ngợp.

Để có thể chạy thành công thuật toán Shor với tham vọng phá vỡ nền tảng RSA – 2048 hay hệ thống ECC – 256, cỗ máy sẽ đòi hỏi một lượng qubit rơi vào khoảng 2000 đến 4000 _qubit logic_ không bao giờ mắc lỗi. Mỗi một qubit logic này lại phải được xây dựng và hình thành từ việc kết hợp rất nhiều các _qubit vật lý_ thông qua các hệ thống mã sửa lỗi lượng tử tinh vi (Quantum Error Correction – QEC).

Nếu xét trong điều kiện tỷ lệ lỗi trên mỗi qubit vật lý điển hình như hiện nay (rơi vào khoảng ~0.1 đến 1%) và sử dụng kiến trúc mã sửa lỗi bề mặt (surface code) phổ biến nhất, thì các nhà khoa học tính toán rằng sẽ cần từ khoảng 1000 cho đến 10000 qubit vật lý để có thể bảo kê và tạo ra một qubit logic – tức là về tổng thể, hệ thống sẽ cần một số lượng từ ba đến 20 triệu qubit vật lý hoạt động đồng bộ để có thể chạy thuật toán Shor nhằm mục đích phá vỡ được hệ thống ECC – 256.

Nhiều [nhà vật lý](https://nhavan.vn/bai-viet/vat-ly-y-thuc) thực nghiệm phản biện rằng việc thu nhỏ và kiểm soát hàng triệu qubit trong một môi trường làm lạnh siêu độ không tuyệt đối là một bài toán kỹ thuật không tưởng, có thể mất hàng thế kỷ để giải quyết.

Sự tự tin của họ dựa trên rào cản về nhiễu lượng tử (quantum decoherence), một yếu tố mà ngay cả những cỗ máy tối tân nhất hiện nay vẫn chưa thể khống chế được.

Hãy nhìn vào cỗ máy tính lượng tử hoạt động trong thực tế mang quy mô lớn nhất tính đến năm 2024: Cỗ máy mang tên IBM Condor (chỉ sở hữu 1121 qubit vật lý), hay phiên bản IBM Heron (với 133 qubit nhưng có tỷ lệ mắc lỗi thấp hơn một cách đáng kể). Hệ thống máy Google Willow (với vỏn vẹn 105 qubit) tuy đã chứng minh được khả năng QEC có thể kéo giảm tỷ lệ mắc lỗi theo một cấp số mũ mỗi khi hệ thống được tích hợp thêm qubit – một cột mốc bước ngoặt cực kỳ quan trọng về việc chứng minh tính đúng đắn của nguyên lý hoạt động.

Thế nhưng, con đường đi từ con số vài trăm qubit vật lý nhỏ bé hiện tại cho đến mục tiêu khổng lồ từ ba đến 20 triệu qubit vật lý cần thiết vẫn là một khoảng cách xa vời vợi.

Kể cả khi chúng ta áp dụng một viễn cảnh phát triển với tốc độ lạc quan nhất (giả định rằng số lượng qubit sẽ tăng lên gấp đôi sau mỗi chu kỳ 18 tháng, một điều kiện tương tự như định luật Moore trong kỷ nguyên bán điện tử), thì một cỗ máy tính lượng tử có đủ sức mạnh để chọc thủng ECC – 256 cũng chỉ có khả năng lộ diện sớm nhất vào [giai đoạn cuối](https://nhavan.vn/bai-viet/ham-luong-cafe) những năm 2030 hoặc đầu những năm 2040 – và đây chỉ là một ước tính mang tính chất cực kỳ lạc quan, chứ hoàn toàn không phải là một dự báo có tính chắc chắn.

### Nguy cơ nhãn tiền từ chiến lược tình báo thu thập trước, giải mã sau

Mặc dù viễn cảnh về một mối đe dọa bị tấn công bằng máy tính lượng tử trực tiếp vẫn còn là một viễn cảnh xa xôi về mặt thời gian, nhưng việc các thế lực ngầm đang ráo riết triển khai một chiến lược mang tên _thu thập trước, giải mã sau_ (harvest now, decrypt later – HNDL) đã lập tức tạo ra một mối đe dọa mang tính hiện hữu và trực tiếp ngay từ ngày hôm nay.

Mọi cơ quan tình báo cấp quốc gia được trang bị [tài chính](https://nhavan.vn/bai-viet/tien-bac-cua-cai) khổng lồ hay các tổ chức tội phạm không gian mạng hoàn toàn có thể đang tiến hành một chiến dịch ghi lại toàn bộ mọi lưu lượng mạng TLS, lưu lượng SSH và các nội dung tin nhắn mã hóa quý giá ngay tại thời điểm hiện tại, với một tham vọng to lớn là sẽ có thể giải mã được toàn bộ mớ dữ liệu hỗn độn đó khi những cỗ máy tính lượng tử sở hữu đủ sức mạnh chính thức xuất hiện trên thế giới.

Mối đe dọa khủng khiếp này sẽ trở nên đặc biệt nghiêm trọng và đáng sợ nhất khi nó nhắm vào các nhóm dữ liệu có yếu tố _thời gian bảo mật cực kỳ dài_ (long security horizon): Thông tin mang tính chất tình báo an ninh nhà nước hoàn toàn có thể sẽ phải cần được giữ kín với một mức bảo mật kéo dài từ 20 đến 30 năm; các hồ sơ về dữ liệu y tế cá nhân thì lại yêu cầu phải được bảo mật suốt cả đời của một con người; trong khi các tài liệu liên quan đến sở hữu trí tuệ công nghệ thì cần phải được bảo mật tuyệt đối cho đến khi sản phẩm hoàn chỉnh được đưa ra thị trường.

Nếu như một cỗ máy tính lượng tử đủ sức mạnh thực sự xuất hiện trong vòng 20 năm nữa, thì mọi thông tin quan trọng được bảo vệ bằng lớp vỏ bọc ECC ngày hôm nay sẽ hoàn toàn bị lôi ra ánh sáng trong khoảng thời gian 20 năm đó – một khoảng thời gian chờ quá dài và quá rủi ro đối với rất nhiều các ứng dụng lưu trữ tài liệu nhạy cảm.

Sự phản biện thường thấy từ giới doanh nghiệp là chi phí để nâng cấp lên các thuật toán hậu lượng tử ngay lập tức là quá cao, ảnh hưởng đến lợi nhuận ngắn hạn. Tuy nhiên, việc trì hoãn này đồng nghĩa với việc họ đang đánh cược bằng chính tài sản trí tuệ sinh tử của mình vào một tương lai không thể đoán trước.

image: https://nhavan.org/anh/van/mat-ma-hoc-08.jpg

Nền tảng giao thức Signal Protocol và các hệ thống ứng dụng nhắn tin nói chung đang phải tìm cách đối mặt với mối đe dọa HNDL này theo một phương pháp vô cùng đặc biệt: Mặc dù bản thân nội dung của từng tin nhắn có thể sẽ không còn giữ được tính chất nhạy cảm sau rất nhiều năm trôi qua, nhưng khối lượng siêu dữ liệu gắn liền với nó (chẳng hạn như ai đã nói chuyện với ai, vào thời điểm nào, và với một mức tần suất ra sao) thì hoàn toàn có thể vẫn mang lại sự nhạy cảm và hoàn toàn có thể bị bại lộ thông qua các công cụ phân tích lưu lượng mạng ngay cả khi phần nội dung văn bản bên trong đang được bảo vệ bằng lớp mã hóa.

Đây chính là động lực sống còn và là lý do giải thích tại sao tổ chức Signal Foundation đã có một quyết định mang tính chiến lược khi tiến hành tích hợp hệ thống Kyber vào thẳng trong nền tảng PQXDH _ngay từ bây giờ_ thay vì mang [tư tưởng](https://nhavan.vn/bai-viet/nghi-ngo-nhan-thuc) há miệng chờ sung cho đến khi mối đe dọa lượng tử lù lù xuất hiện trước mặt – việc tung ra các biện pháp bảo vệ ngay từ hôm nay để chống lại các hành vi ghi hình dữ liệu lén lút của ngày hôm nay là một phương sách duy nhất và tối ưu nhất nhằm chặn đứng hoàn toàn âm mưu HNDL.

### Toàn cảnh chạy đua công nghệ lượng tử và các rào cản kỹ thuật

Cuộc chạy đua trong việc nghiên cứu và phát triển công nghệ điện toán lượng tử đang được tăng tốc một cách cực kỳ mạnh mẽ trên rất nhiều bình diện công nghệ. Xét về góc độ nghiên cứu qubit vật lý: Tập đoàn IBM đã từng mạnh miệng cam kết một lộ trình đầy tham vọng là sẽ đạt tới mốc 100.000 qubit vào năm 2033.

Ông lớn Google cũng đã có một bước đi chứng minh sức mạnh khi chỉ ra rằng hệ thống QEC có thể làm giảm tỷ lệ lỗi theo một cấp số mũ mỗi khi họ tích hợp thêm nhiều qubit vật lý vào trong con chip Willow ra mắt năm 2024 – đây là một bước đột phá mang tầm vóc cực kỳ quan trọng chứng tỏ rằng lý thuyết QEC thực sự có thể hoạt động trong một môi trường thực tiễn, chứ không chỉ còn là những ảo ảnh nằm trên giấy.

Một loạt các công ty công nghệ khởi nghiệp mang tính đột phá mới như PsiQuantum (với công nghệ photonic qubit), IonQ (với công nghệ trapped ion), Quantinuum (với công nghệ ion trap) hay Microsoft (với công nghệ topological qubit) cũng đang ra sức tiến hành phát triển hàng loạt các dạng kiến trúc qubit khác nhau mang theo từng đặc tính lỗi và mức coherence time vô cùng khác biệt.

Mặc dù vậy, số lượng của các qubit lại chỉ là một trong số rất nhiều các yếu tố then chốt khác. Hàng loạt các thách thức và rào cản kỹ thuật khổng lồ khác vẫn chưa tìm được phương pháp giải quyết một cách hoàn toàn và triệt để, có thể kể đến như: Thông số coherence time yêu cầu phải đạt được độ dài đủ lớn để có thể gánh vác và chạy được một mạch thuật toán sâu (hiện tại thì thời gian này chỉ đang được đo đếm bằng các đơn vị ngắn ngủi như mili giây cho đến vài giây, đòi hỏi các kỹ sư phải tìm cách kéo dài nó ra một cách đáng kể); khả năng tạo ra sự kết nối giữa các qubit với nhau (ở thời điểm hiện tại thì hầu hết mọi kiến trúc phổ biến chỉ có thể cho phép các qubit đứng gần nhau thiết lập kết nối một cách trực tiếp, trong khi đó để xây dựng các mạch thuật toán sâu thì sẽ bắt buộc phải cần đến sự xuất hiện của rất nhiều các swap gates và chính điều này sẽ làm tăng nguy cơ xảy ra lỗi của hệ thống); và [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) đau đầu về mức overhead của hệ thống QEC (để hệ thống có thể đạt được một quy mô mang tính thực tiễn thì tỷ lệ chuyển đổi giữa qubit vật lý/logic bắt buộc phải được kéo giảm xuống mức cực thấp).

Một đánh giá mang tính chất thực tế và đi sát với tình hình nhất là các dự báo đến từ phần lớn các chuyên gia mật mã học và các nhà khoa học [vật lý lượng tử](https://nhavan.vn/bai-viet/vat-the-hanh-tinh) hàng đầu: Một hệ thống máy tính lượng tử sở hữu đủ một sức mạnh khổng lồ để có thể đập tan RSA – 2048 và hệ thống ECC – 256 hoàn toàn có thể sẽ được trình làng ở một cột mốc thời gian rơi vào khoảng từ 2035 đến 2050 nếu như các tiến bộ khoa học vẫn tiếp tục duy trì được một tốc độ phát triển chóng mặt như hiện tại, nhưng thời điểm này hoàn toàn có thể sẽ bị lùi lại và diễn ra trễ hơn một cách đáng kể nếu như ngành công nghệ vô tình vấp phải những trở ngại kỹ thuật khổng lồ không thể lường trước.

Việc tính toán và dự đoán tương lai là một bài toán khó, và giới khoa học luôn phải chuẩn bị tâm lý không thể loại trừ bất kỳ một khả năng nào: Dù là viễn cảnh máy tính lượng tử sẽ xuất hiện sớm hơn rất nhiều so với mọi lời dự kiến hay là viễn cảnh nó sẽ không bao giờ xuất hiện trong vòng vài thập kỷ sắp tới do vướng phải những [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) kỹ thuật vô danh mà con người chưa thể nhận thức ra được.

## Công cuộc tái thiết cấu trúc mật mã toàn cầu và sự trỗi dậy của thế hệ hậu lượng tử

Bóng ma đe dọa mang tính hủy diệt từ thuật toán Shor đã vô tình tạo ra một cú hích khổng lồ, kích hoạt một trong những nỗ lực tái cấu trúc và chuẩn hóa vĩ đại nhất trong toàn bộ lịch sử của ngành [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber), với một thành tựu kết tinh cuối cùng là hàng loạt các tiêu chuẩn mật mã học hậu lượng tử thuộc thế hệ đầu tiên đã được thế giới chính thức công bố vào năm 2024.

Cuộc chạy đua này không chỉ là một cuộc đấu trí trên mặt trận lý thuyết, mà nó là một cuộc chuyển giao công nghệ mang tính chất sống còn của toàn thể nhân loại nhằm thoát khỏi sự diệt vong [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so).

### Kỷ nguyên tiêu chuẩn hóa của NIST và các trụ cột bảo mật mới

Vào năm 2016, tổ chức danh tiếng NIST đã chính thức thổi còi phát động một cuộc thi tiêu chuẩn hóa các thuật toán mật mã hậu lượng tử mang tầm cỡ quốc tế với một mục tiêu duy nhất là tìm kiếm và vinh danh những thuật toán dạng KEM và các hệ thống [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa) sở hữu một khả năng an toàn tuyệt đối trước mọi làn sóng tấn công của máy tính lượng tử.

Cuộc thi lịch sử này đã tiếp nhận một số lượng khổng lồ lên tới 69 bản đề xuất được gửi đến từ vô số các nhóm nghiên cứu tinh hoa trên khắp thế giới, các bản đề xuất này đã phải trải qua một quy trình sàng lọc và đánh giá bao gồm bốn vòng phân [tích cực](https://nhavan.vn/bai-viet/vuot-qua-kho-khan) kỳ kỹ lưỡng kéo dài trong suốt bảy năm ròng rã.

Đến tháng tám năm 2024, tổ chức NIST đã có thông báo chính thức công bố ba tiêu chuẩn cốt lõi đầu tiên của nhân loại:

– Chuẩn FIPS 203 (mang tên ML – KEM / CRYSTALS – Kyber): Đây là một cơ chế chuyên biệt dùng để đóng gói khóa hoạt động dựa trên nền tảng vững chắc của bài toán Module – LWE, và đây cũng chính là cơ chế đang được sử dụng bên trong hệ thống PQXDH.

– Chuẩn FIPS 204 (mang tên ML – DSA / CRYSTALS – Dilithium): Đây là một sơ đồ tạo chữ ký điện tử kỹ thuật số hoạt động dựa trên cả hai nền tảng Module – LWE và Module – SIS.

– Chuẩn FIPS 205 (mang tên SLH – DSA / SPHINCS+): Đây là một sơ đồ tạo chữ ký điện tử kỹ thuật số hoạt động dựa trên nguyên lý của các hàm băm, hệ thống này hoàn toàn không dựa dẫm vào lý thuyết mạng lưới – từ đó nó cung cấp một sự đa dạng hóa vô cùng quý giá cho các nền tảng bảo mật.

Không chỉ dừng lại ở ba tiêu chuẩn vàng kể trên, tổ chức NIST cũng đang bận rộn với công tác tiêu chuẩn hóa hệ thống FALCON (một dạng chữ ký điện tử hoạt động dựa trên nền tảng NTRU lattice) và không ngừng tiến hành phân tích hàng loạt các ứng cử viên KEM tiềm năng bổ sung khác như hệ thống HQC (hoạt động dựa trên các loại mã sửa lỗi) nhằm mục đích cung cấp và mở rộng khả năng đa dạng hóa tối đa cho các hệ thống.

Mức độ đa dạng hóa này là một minh chứng cho sự tồn tại của một ý thức chiến lược cực kỳ sáng suốt: Nếu như trong tương lai tăm tối sau này, giới khoa học đột nhiên phát hiện ra một điểm yếu chết người nào đó nằm trong một họ bài toán bất kỳ (như trường hợp một kỹ thuật tấn công mạng lưới mới lạ đột nhiên xuất hiện và mang lại hiệu quả cao hơn rất nhiều so với mọi dự kiến ban đầu), thì [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) các thuật toán mật mã của nhân loại vẫn còn sở hữu các sự lựa chọn thay thế hoàn hảo được xây dựng dựa trên những hệ thống nền tảng toán học khác biệt.

Sự cẩn trọng này đánh gục những quan điểm phản biện cho rằng NIST đang quá tham lam khi tiêu chuẩn hóa quá nhiều hệ thống cùng một lúc, gây bối rối cho giới lập trình viên.

An ninh mạng không phải là nơi dành cho những sự độc quyền, mà là nơi sự đa dạng sẽ đảm bảo sinh mệnh cho toàn bộ mạng lưới nếu một ngày nào đó bức tường chính bị chọc thủng.

### Thử thách trong việc triển khai và khả năng thích ứng linh hoạt

Quá trình chuyển giao một cách êm ái từ thế giới của các thuật toán mật mã cổ điển bước sang thế giới của các thuật toán mật mã hậu lượng tử thực sự là một bài toán hóc búa về cả khía cạnh kỹ thuật phức tạp lẫn khâu tổ chức hậu cần trên một quy mô toàn cầu. Ngay cả đối với TLS – giao thức đóng vai trò làm khung xương sống bảo mật phổ biến nhất của mạng lưới internet – cũng sẽ bắt buộc phải trải qua quá trình cập nhật toàn diện để có khả năng hỗ trợ trơn tru các thuật toán KEM thế hệ mới mang theo những đòi hỏi về kích thước khóa và kích thước bản mã lớn hơn rất nhiều so với trước đây.

Sự chuyển mình này không hề dễ dàng khi mà các loại thiết bị nhúng nhỏ gọn (embedded devices), các hệ thống thiết bị IoT siêu nhỏ và các dòng phần cứng lỗi thời hoàn toàn có khả năng sẽ không được trang bị đủ tài nguyên tính toán để có thể chạy mượt mà hệ thống thuật toán Kyber – 1024. Quá trình này đòi hỏi tất cả các hệ thống phần mềm phải thực hiện việc thay thế một cách đồng bộ đối với cả hệ thống khóa đối xứng, khóa không đối xứng và cơ sở chữ ký số – và các chuyên gia cảnh báo rằng đây sẽ là một quá trình gian nan và đầy chông gai có thể phải kéo dài từ năm đến 10 năm nữa.

Nền tảng Signal Protocol và tổ chức Signal Foundation đã chứng tỏ được bản lĩnh của mình khi luôn đi đầu trong quá trình chuyển giao rực rỡ này: Giao thức PQXDH đã được họ chủ động tích hợp sâu vào bên trong các ứng dụng Signal app bắt đầu từ năm 2023, mang lại sự bảo vệ tiên phong cho toàn bộ các phiên làm việc mới ngay từ ngày hôm nay.

Phương pháp áp dụng mô hình hybrid lai tạo (kết hợp một cách hài hòa giữa thuật toán ECC cổ điển mạnh mẽ và hệ thống Kyber hậu lượng tử) là một cách tiếp cận cực kỳ sáng suốt và đúng đắn ở trong giai đoạn đang chuyển tiếp lịch sử này: Nó giúp hệ thống duy trì được mức độ bảo mật vững vàng hiện tại trước mọi hành vi của các đối thủ cổ điển, trong khi vẫn xuất sắc bổ sung thêm lớp màng bảo vệ an toàn trước bất kỳ một đối thủ lượng tử thụ động nào, và nguyên tắc tối thượng là nó tuyệt đối không bao giờ đánh đổi đi sự an toàn của bảo mật cổ điển chỉ để cố gắng đạt được mức độ bảo mật lượng tử.

Một bài học kinh nghiệm cực kỳ quan trọng và vô giá rút ra được từ chính những gì mà thuật toán Shor đã gây ra là việc thiết kế nên một hệ thống mật mã đòi hỏi nó cần phải luôn mang trong mình _tính linh hoạt mật mã_ (crypto agility) – một năng lực đặc biệt cho phép các kỹ sư có thể dễ dàng thay thế thuật toán mật mã cốt lõi vào những lúc cần thiết mà không bao giờ phải cất công đi đập bỏ và thiết kế lại toàn bộ kiến trúc của hệ thống.

Kiến trúc Signal Protocol đã phô diễn một cách xuất sắc điều này thông qua việc thiết kế các hệ thống tham số: Ví dụ tham số _pqkem_ là một loại tham số cho phép lập trình viên có thể thay đổi linh hoạt, nó mở ra một con đường cho phép hệ thống dễ dàng chuyển đổi từ thuật toán Kyber sang sử dụng bất kỳ một loại thuật toán KEM nào khác trong tương lai nếu như tình thế bắt buộc; tham số _curve_ cũng là một dạng tham số tương tự được thiết kế để cho phép quá trình chuyển đổi các loại đường cong; và mọi thứ diễn ra hoàn toàn tương tự đối với các hệ thống tham số như _hash_ và _aead._

Tính linh hoạt crypto agility này mang một ý nghĩa đặc biệt quan trọng bởi vì sự an toàn tuyệt đối của một hệ thống mật mã không bao giờ là vĩnh viễn: Hệ thống RSA – 512 đã từng có một thời huy hoàng được coi là đủ an toàn, nhưng rồi thế giới cũng phải ngậm ngùi nâng nó lên chuẩn RSA – 1024, RSA – 2048 và hiện tại là một tiêu chuẩn mới RSA – 3072; các hệ thống MD5 và SHA – 1 cũng đã từng là những gã khổng lồ được tin dùng rộng rãi, thế nhưng nay chúng đều đã bị loại bỏ không thương tiếc.

Ngành công nghiệp mật mã hậu lượng tử chắc chắn rồi cũng sẽ phải trải qua một quy trình đào thải và tiến hóa tương tự khi mà cộng đồng chuyên gia mật mã học ngày càng hiểu một cách sâu sắc hơn về bản chất của các loại thuật toán tấn công hệ thống mạng lưới và nhất là khi những cỗ máy tính lượng tử thực tế ra đời sẽ cung cấp một nền tảng thực nghiệm benchmark một cách sinh động.

Chỉ có những hệ thống nào được thiết kế thông minh với một tính linh hoạt crypto agility cực kỳ cao mới có thể dễ dàng thích ứng với dòng chảy thời gian; còn đối với những hệ thống bảo thủ được thiết kế theo kiểu thuật toán hardcode cứng nhắc thì chắc chắn chúng sẽ gặp phải những rắc rối và khó khăn mang tính chất nghiêm trọng khi môi trường thay đổi.

## Kết luận

Thuật toán Shor sẽ mãi mãi được vinh danh là một trong những thành tựu về mặt lý thuyết mang lại những giá trị quan trọng nhất trong suốt chiều dài lịch sử của ngành khoa học máy tính: Nó đã mang đến một chứng minh vô cùng hùng hồn cho thấy rằng nếu như chúng ta thực hiện việc thay thế mô hình máy tính cổ điển già cỗi bằng một cỗ máy tính lượng tử đầy sức mạnh, thì bức tường thành bảo mật của toàn bộ cơ sở hạ tầng nền tảng [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) hiện đại nhất của nhân loại – bao gồm RSA, Diffie – Hellman, ECC – sẽ sụp đổ một cách hoàn toàn và không thể cứu vãn.

Và cần phải hiểu rõ rằng đó không chỉ là sự suy yếu, mà đó thực sự là một sự sụp đổ kinh hoàng: Từ một hệ thống an toàn ở mức bảo mật 2^128 phép tính sẽ tuột dốc không phanh xuống mức độ vô dụng chỉ với 2^7 phép tính – một sự trượt dài theo cấp số mũ tàn nhẫn mà không bao giờ có thể được con người bù đắp lại bằng những phương pháp thô sơ như tăng kích thước của khóa mã hóa.

image: https://nhavan.org/anh/van/mat-ma-hoc-09.jpg

Dẫu cho mối đe dọa mang tính hiện sinh này ở thời điểm hiện tại vẫn chưa thể lập tức xảy ra trên thực tế bởi vì các hệ thống phần cứng lượng tử trên thế giới vẫn còn đang thiếu hụt một khối lượng từ ba đến 20 triệu qubit vật lý đạt chất lượng cao nếu so sánh với ngưỡng ngưỡng an toàn cần thiết. Nhưng sự thâm hiểm của chiến lược HNDL – thu thập ghi lại toàn bộ dữ liệu của ngày hôm nay, với ý đồ giải mã chúng về sau – đã tạo ra một mối đe dọa vô cùng hiện hữu và nguy hiểm ngay từ những giây phút này đối với tất cả những khối lượng thông tin đòi hỏi việc phải được bảo mật xuyên suốt nhiều thập kỷ.

Đây chính là lý do mạnh mẽ nhất giải thích tại sao sự ra đời của giao thức PQXDH và hệ thống Kyber – 1024 lại mang ý nghĩa đặc biệt quan trọng, không phải vì những cỗ máy tính lượng tử hủy diệt đã đứng chực chờ ở ngay ngưỡng cửa, mà là bởi vì việc thiết lập các phương thức bảo vệ của ngày hôm nay là con đường duy nhất để ngăn chặn thảm họa giải mã sẽ xảy ra vào ngày mai.

Và một điều mang ý nghĩa quan trọng nhất mà tất cả mọi người cần phải khắc cốt ghi tâm: Thuật toán Shor dù mang sức mạnh hủy diệt nhưng nó hoàn toàn không thể phá vỡ được mọi hệ thống mật mã trên đời – sức mạnh của nó chỉ giới hạn ở việc phá vỡ được đúng các sơ đồ mã hóa có chứa đựng cấu trúc nhóm con ẩn mà thuật toán QFT có thể lợi dụng để khai thác.

Hệ thống Module – LWE may mắn thay lại hoàn toàn không hề có chứa cấu trúc tử huyệt đó.

Tính đến hiện tại, giới khoa học chưa tìm ra bất kỳ một thuật toán lượng tử nào có khả năng giải quyết được hệ thống Module – LWE một cách hiệu quả hơn đáng kể so với phương pháp tấn công brute – force truyền thống, và ngay cả thuật toán mạnh mẽ như Grover cũng chỉ có thể khiến mức bảo mật bị giảm đi theo một hệ số bằng phân nửa số lượng bit – một sự giảm sút vẫn hoàn toàn nằm trong tầm kiểm soát để bộ tham số thiết lập của Kyber – 1024 vẫn có thể tự hào kiên cường đứng vững ở một mức độ an toàn là 230+ bit lượng tử.

Đây chính là nền tảng căn cứ toán học về mặt lý thuyết cũng như thực tiễn vững chắc nhất để tổ chức Signal Protocol đưa ra một quyết định mang [tính chiến lược](https://nhavan.vn/bai-viet/khoi-phuc-tu-duy) lịch sử: Việc tích hợp Kyber vào hệ thống hoàn toàn không phải vì lo sợ Shor là một mối đe dọa xảy ra ngay lập tức, mà là bởi vì chiến dịch gián điệp HNDL mới chính là một mối đe dọa mang tính thực sự của ngày hôm nay, và quan trọng hơn hết, Kyber hiện đang là một giải pháp công nghệ kỹ thuật tối ưu và hoàn hảo nhất mà nhân loại đang có trong tay để đối phó với tương lai.

image: https://nhavan.org/anh/van/mat-ma-hoc-07.jpg