---
pubDatetime: 2021-10-11T10:10:00Z
title: Mật mã đường cong elliptic và nền tảng bảo mật Signal Protocol
description: Mật mã đường cong elliptic là nền tảng toán học của hầu hết các giao thức bảo mật hiện đại, cho phép thiết lập khóa bí mật chung và tạo chữ ký số với kích thước khóa nhỏ gọn và mức bảo mật vượt trội so với RSA.
image: https://nhavan.org/anh/van/mat-ma-hoc-42.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - duong cong elliptic
  - ecc
  - elliptic curve cryptography
  - curve25519
  - curve448
  - ecdh
  - ecdlp
  - montgomery curve
  - edwards curve
  - nhom abel
  - nhan vo huong
  - scalar multiplication
  - forward secrecy
  - post quantum
  - ma hoa khoa cong khai
  - logarit roi rac
  - nguyen dan nguyen
  - nghien cuu bao mat
  - mat ma duong cong
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Mật mã đường cong elliptic là nền tảng toán học của hầu hết các giao thức bảo mật hiện đại, cho phép thiết lập khóa bí mật chung và tạo chữ ký số với kích thước khóa nhỏ gọn và mức bảo mật vượt trội so với RSA._

## Cuộc cách mạng trong thế giới bảo mật

Mật mã đường cong elliptic (được giới chuyên gia gọi tắt là ECC – _Elliptic Curve Cryptography_) thực chất là một hệ thống mật mã [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) tinh vi được xây dựng hoàn toàn dựa trên cấu trúc đại số của các đường cong elliptic hoạt động trên một trường hữu hạn.

Lật lại những trang biên niên sử của ngành công nghệ thông tin, kể từ thời điểm khái niệm này được hai nhà toán học xuất chúng Neal Koblitz và Victor Miller trình làng một cách hoàn toàn độc lập vào năm 1985, ECC đã vươn lên mạnh mẽ để trở thành một nền tảng kỹ thuật vững chãi không thể thay thế cho hầu hết các [giao thức bảo mật](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol) tiên tiến nhất hiện nay – sự hiện diện của nó trải dài từ giao thức web HTTPS quen thuộc cho đến Signal Protocol siêu bảo mật, từ các mạng lưới blockchain tiền điện tử phi tập trung cho đến những cuốn hộ chiếu điện tử thế hệ mới.

Nếu chúng ta tiến hành mổ xẻ toàn bộ các thành phần cốt lõi cấu thành nên Signal Protocol – bao gồm thuật toán X3DH, cơ chế Double Ratchet, chuẩn XEdDSA và giao thức PQXDH – chúng ta sẽ nhận ra một sự thật rằng tất cả chúng đều đang dựa dẫm một cách trực tiếp vào sức mạnh của ECC để có thể thực hiện [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) các tác vụ trao đổi khóa, ký số điện tử và xác thực danh tính người dùng.

Sự khác biệt mang tính bước ngoặt và quan trọng nhất giúp phân định đẳng cấp của ECC khi đem ra bàn cân so sánh với các hệ thống mật mã khóa công khai thế hệ cũ (điển hình như RSA) chính là hiệu quả bảo mật tối ưu tính trên từng bit khóa. Hãy thử làm một bài toán so sánh đơn giản: Để có thể đạt được một mức bảo mật 128 bit – vốn đang được xem là tiêu chuẩn bảo mật [phổ biến](https://nhavan.vn/bai-viet/giang-sinh-truyen-thong) nhất trên thế giới hiện nay – hệ thống RSA sẽ cồng kềnh yêu cầu một chiếc khóa có độ dài lên tới 3072 bit, trong khi đó, với sự thanh thoát của mình, ECC chỉ cần một chiếc khóa nhỏ gọn 256 bit là đã dư sức hoàn thành nhiệm vụ.

Sự khác biệt khổng lồ về mặt kích thước này không chỉ mang ý nghĩa đơn thuần về mặt tiết kiệm không gian lưu trữ dữ liệu: Một chiếc khóa có kích thước nhỏ hơn đồng nghĩa trực tiếp với việc các thuật toán sẽ tính toán ra kết quả nhanh hơn rất nhiều, thiết bị di động sẽ tiêu thụ ít điện năng hơn để xử lý và lượng băng thông mạng truyền tải cần thiết cũng sẽ nhỏ hơn đáng kể – và đây đều là những yếu tố được xem là mang tính sống còn đối với các nền tảng ứng dụng nhắn tin di động đang phải căng mình xử lý hàng tỷ phiên [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) diễn ra mỗi ngày trên toàn cầu.

Hiểu được cách ECC vận hành chính là chìa khóa tiên quyết để chúng ta có thể nắm bắt được một cách đầy đủ cơ chế mà thuật toán X3DH thiết lập nên khóa phiên, cách mà chuẩn XEdDSA tạo ra và xác minh các chữ ký số, và lý do sâu xa tại sao giao thức PQXDH lại bắt buộc phải bổ sung thêm một thành phần [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh) để có thể chống lại mối đe dọa tàn khốc đến từ thuật toán Shor.

image: https://nhavan.org/anh/van/mat-ma-duong-cong-01.jpg

## Khám phá cấu trúc toán học của đường cong Elliptic

Việc thấu hiểu hệ thống Mật mã đường cong elliptic hoàn toàn không đòi hỏi chúng ta phải là những [nhà toán học](https://nhavan.vn/bai-viet/triet-hoc-toan-hoc) giải tích chuyên nghiệp, nhưng nó lại yêu cầu người học phải nắm thật vững bốn khối kiến thức mang tính chất nền tảng của hình học đại số. Khối kiến thức đầu tiên chính là việc định nghĩa rõ ràng một đường cong elliptic là gì và nó sở hữu một cấu trúc đại số đặc biệt như thế nào.

Tiếp theo, chúng ta phải làm quen với khái niệm trường hữu hạn, một môi trường toán học bị giới hạn khắt khe nơi mà các đường cong này đang cư ngụ và hoạt động. Sau đó, phép cộng điểm – một thao tác hình học kỳ lạ tạo nên cấu trúc nhóm – sẽ được giới thiệu.

Cuối cùng, đỉnh cao của nghệ thuật toán học nằm ở phép nhân vô hướng, một phép toán mang đặc tính một chiều kỳ diệu tạo ra bức tường bảo mật cho toàn bộ ngành mật mã. Phần nội dung tiếp theo sẽ dẫn dắt chúng ta đi sâu vào từng khối kiến thức này.

### Hình học của đường cong Elliptic và sự kỳ diệu của cấu trúc nhóm Abel

Trong toán học, một đường cong elliptic khi được biểu diễn trên trường số thực sẽ được các nhà toán học định nghĩa bằng một phương trình mang định dạng Weierstrass vô cùng ngắn gọn: Y² = x³ + ax + b. Ở trong phương trình này, hai biến số a và b đóng vai trò là các hằng số bắt buộc phải thỏa mãn một điều kiện toán học phi suy biến là 4a³ + 27b² ≠ 0 – chính cái điều kiện nghiêm ngặt này sẽ đứng ra đảm bảo rằng đồ thị của đường cong sẽ không bao giờ xuất hiện các điểm nhọn hay những điểm tự giao cắt lẫn nhau, hay nói một cách dễ hiểu hơn là mỗi một điểm nằm trên đường cong đó sẽ luôn luôn có đúng một và chỉ một tiếp tuyến xác định.

Tập hợp tất cả các điểm mang tọa độ (x, y) thỏa mãn được phương trình trên, khi được ghép chung cùng với một điểm mang tính chất đặc biệt gọi là _điểm vô cực_ hay _điểm đơn vị_ (thường được giới toán học ký hiệu là O hay I), sẽ kết hợp lại tạo thành một cấu trúc đại số hoàn chỉnh có tên gọi là nhóm Abel.

Một số nhà toán học hình học thường tranh luận rằng việc bổ sung điểm [vô cực](https://nhavan.vn/bai-viet/nghich-ly-vo-cuc) là một sự khiên cưỡng phi hình học để thỏa mãn các tiên đề đại số. Tuy nhiên, nếu thiếu đi điểm mút vô hạn này, toàn bộ cấu trúc nhóm sẽ sụp đổ, và các đường cong elliptic sẽ chỉ còn là những đường parabol vô dụng không thể phục vụ cho bất kỳ tính toán mật mã nào.

Yếu tố cốt lõi làm cho cấu trúc đường cong elliptic trở nên cực kỳ hữu dụng trong lĩnh vực [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) là bởi vì cái cấu trúc nhóm này cho phép các nhà khoa học định nghĩa ra một phép toán cộng hình học rất độc đáo thực hiện giữa các điểm. Quy tắc cộng được xác định như sau: Nếu cho hai điểm hoàn toàn phân biệt P và Q cùng nằm trên đường cong, khi chúng ta kẻ một đường thẳng đi qua hai điểm P và Q này, đường thẳng đó chắc chắn sẽ cắt đường cong tại một điểm thứ ba mang tên R'.

Tiếp đó, chúng ta thực hiện thao tác phản chiếu điểm R' qua trục hoành của đồ thị, ta sẽ thu được điểm R, và theo định nghĩa toán học, ta có P + Q = R. Trong trường hợp điểm P và điểm Q trùng nhau (tức P = Q), thay vì kẻ đường nối, chúng ta sẽ sử dụng đường tiếp tuyến tại điểm P. Điểm đơn vị O sẽ đóng một vai trò như một phần tử trung lập: Phép tính P + O sẽ luôn bằng P với mọi điểm P bất kỳ.

Phần tử đối của điểm P có tọa độ (x, y) sẽ là điểm – P mang tọa độ (x, – y) bởi vì đường thẳng nối giữa hai điểm P và – P là một đường thẳng đứng song song với trục tung và nó sẽ cắt đường cong tại điểm vô cực O.

image: https://nhavan.org/anh/van/mat-ma-hoc-42.jpg

Toàn bộ cái cấu trúc nhóm kỳ lạ này hoàn toàn thỏa mãn đầy đủ các tiên đề toán học khắt khe nhất: Nó có tính kết hợp với biểu thức (P + Q) + R luôn bằng P + (Q + R), nó có sự tồn tại của phần tử đơn vị, sự tồn tại của phần tử đối, và quan trọng nhất là tính giao hoán với quy luật P + Q = Q + P. Nhóm giao hoán (được gọi là nhóm Abel) chính là nền tảng toán học vững chắc nhất chống đỡ cho toàn bộ hệ thống mật mã đường cong elliptic.

Trong cấu trúc đó, phép nhân vô hướng được vinh danh là phép toán mang tính chất trung tâm nhất của toàn bộ nền tảng ECC.

Cụ thể, khi cho một số nguyên k và một điểm P, thì phép nhân vô hướng sẽ yêu cầu hệ thống tính toán ra điểm kP = P + P + P +… + P (thực hiện phép cộng k lần liên tiếp). Dù định nghĩa của nó chỉ đơn giản là một phép cộng được lặp đi lặp lại nhiều lần, nhưng trong thực tế vận hành, phép nhân vô hướng này sẽ được hệ thống phần mềm tính toán một cách cực kỳ hiệu quả bằng cách sử dụng phương pháp _bình phương và nhân_ (double – and – add): Hệ thống sẽ tiến hành nhân đôi điểm theo từng bit nhị phân của số k, và nó chỉ thực hiện việc cộng vào kết quả tổng khi và chỉ khi bit nhị phân tương ứng mang giá trị bằng 1.

Thuật toán thông minh này giúp hệ thống có thể tính toán thành công điểm kP trong một khoảng thời gian chỉ là O(log k) số lượng phép cộng điểm thay vì phải thực hiện một khối lượng lên tới O(k) nếu như dùng phương pháp cộng trực tiếp – đây là một sự cải thiện vận tốc khủng khiếp làm giảm thiểu khối lượng công việc từ hàng tỷ phép tính xuống chỉ còn vài trăm phép tính đối với một biến k mang độ dài 256 bit.

### Sự an toàn tuyệt đối khi hoạt động trên trường hữu hạn

Ngành mật mã học trong thực tế không bao giờ sử dụng các đường cong elliptic hoạt động trên tập số thực bởi vì một lý do vô cùng hiển nhiên: Các phép tính toán học liên quan đến số thực luôn luôn chứa đựng những sai số nhất định làm sai lệch kết quả cuối cùng và nó sẽ hoàn toàn không thể đảm bảo được tính toán nhất quán giữa các thiết bị phần cứng khác nhau.

Để khắc phục triệt để [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) này, hệ thống ECC quyết định sử dụng các đường cong elliptic được ánh xạ trên một _trường hữu hạn_ – đây là một tập hợp các số nguyên nằm trong khoảng từ 0 cho đến p – một với p là một số nguyên tố có giá trị rất lớn, và ở bên trong cái không gian này, mọi phép toán đều bắt buộc phải được thực hiện theo nguyên tắc modulo p.

Khi được mang lên hoạt động trên không gian trường hữu hạn GF(p), phương trình đường cong quen thuộc sẽ được biến đổi trở thành dạng y² ≡ x³ + ax + b (mod p) và các điểm toán học có thể thỏa mãn được phương trình này sẽ tụ họp lại để tạo thành một tập hợp có kích thước hữu hạn. Phép cộng điểm vẫn tiếp tục được hệ thống định nghĩa dựa theo đúng cùng một quy tắc hình học như trước nhưng giờ đây nó sẽ được thực hiện tính toán theo phép modulo p, điều này sẽ cho ra một kết quả luôn luôn là một số nguyên nằm gọn trong khoảng giới hạn [0, p – 1].

Nhờ vào sự giới hạn không gian này, các phép tính sẽ luôn mang lại độ chính xác tuyệt đối và cực kỳ nhất quán, hoàn toàn không bị phụ thuộc vào kiến trúc thiết kế của vi xử lý phần cứng hay độ chính xác của các thuật toán xử lý phép tính số thực.

Tổng số lượng các điểm nằm trên đường cong (được ký hiệu bằng biểu thức #E(GF(p))) sẽ có giá trị xấp xỉ bằng con số p dựa theo chứng minh của định lý Hasse: |#E(GF(p)) – (p+1)| ≤ 2√p. Tập hợp các điểm này sẽ được cấu trúc lại để tạo thành một nhóm con có bậc là q (chỉ số lượng phần tử có trong nhóm) là một số nguyên tố hoặc là một số gần nguyên tố.

Điểm cơ sở B sẽ được các [kiến trúc sư](https://nhavan.vn/bai-viet/nhung-ngoi-nha-nho) chọn lọc một cách khéo léo sao cho nó thỏa mãn được phương trình qB = O (tương đương với điểm đơn vị), điều này mang một ý nghĩa sâu xa là mọi điểm có định dạng kB với tham số k chạy từ một cho đến q đều sẽ là những điểm có tọa độ khác nhau hoàn toàn và chúng sẽ tạo thành một mô hình nhóm vòng sở hữu bậc q. Sức mạnh bảo mật của mật mã xuất phát hoàn toàn từ độ khó vô biên của bài toán logarit rời rạc đường cong elliptic (được gọi tắt là ECDLP): Khi kẻ thù được cho biết trước điểm cơ sở B, điểm công khai Q = kB và bậc của nhóm là q, bài toán sẽ thách thức chúng hãy tìm ra con số nguyên bí mật k. Mặc dù chiều đi của phép nhân vô hướng tiến (tức là tính điểm từ k → kB) diễn ra cực kỳ nhanh chóng (chỉ mất vài mili giây trên các hệ thống phần cứng hiện đại), nhưng bài toán ở chiều ngược lại (tức là tính ngược từ kB, B → k) cho đến tận ngày nay vẫn hoàn toàn không có bất kỳ một thuật toán nào có khả năng giải quyết một cách hiệu quả hơn phương pháp tấn công brute – force theo căn bậc hai.

Khi đối mặt với một nhóm bậc q có kích thước 256 bit, thuật toán brute – force sẽ yêu cầu kẻ thù phải thực hiện khoảng 2^128 phép tính – đây là một con số khổng lồ thậm chí còn lớn hơn cả tổng số lượng nguyên tử đang tồn tại trong vũ trụ quan sát được, và nó hoàn toàn vượt ngoài mọi khả năng tính toán của mọi hệ thống siêu máy tính đang hiện có cũng như trong viễn cảnh của một [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) gần.

Những người theo chủ nghĩa hoài nghi [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) thường phản biện rằng sự tự tin vào độ khó của ECDLP là mù quáng, bởi thuật toán Shor hoàn toàn có thể bẻ gãy nó. Đây là một sự thật không thể phủ nhận.

Dẫu vậy, khoảng cách từ thuật toán trên giấy đến một cỗ máy lượng tử thực sự có hàng triệu qubit đủ để phá ECC vẫn là một câu chuyện của vài chục năm nữa, và trong thời gian chờ đợi đó, ECDLP vẫn là tấm khiên vững chãi nhất mà [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) sở hữu.

## Cơ chế thỏa thuận khóa và các đường cong tiêu chuẩn

Việc thiết lập một kênh [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) an toàn trên một đường truyền không an toàn luôn là bài toán hóc búa nhất của an ninh mạng. Giải pháp hoàn hảo cho bài toán này chính là sự kết hợp giữa thuật toán Diffie – Hellman và sức mạnh của ECC. Chúng ta sẽ cùng nhau tìm hiểu cách hai bên có thể tự tạo ra một bí mật chung mà không bao giờ cần phải gửi trực tiếp bí mật đó qua mạng internet.

Không dừng lại ở đó, bài viết sẽ giới thiệu chi tiết về hai trong số những đường cong nổi tiếng và an toàn nhất thế giới hiện nay: Curve25519, một kiệt tác của sự minh bạch và hiệu năng, cùng với Curve448, một pháo đài sinh ra để chống lại những mối đe dọa trong tương lai xa. Sự lựa chọn đường cong không bao giờ là một quyết định ngẫu nhiên, mà nó là kết quả của hàng ngàn giờ phân tích và tranh luận của cộng đồng mật mã học toàn cầu.

### Sự kỳ diệu của trao đổi khóa Diffie – Hellman đường cong elliptic

Giao thức ECDH mang lại một khả năng kỳ diệu cho phép hai bên giao tiếp có thể thiết lập thành công một [khóa bí mật chung](https://nhavan.vn/bai-viet/giao-thuc-x3dh) thông qua một kênh đường truyền hoàn toàn không an toàn mà tuyệt đối không cần phải thực hiện bất kỳ một hành vi trao đổi bí mật trực tiếp nào.

Kịch bản giao thức này hoạt động một cách nhịp nhàng như sau với hai người dùng giả định là Mỹ Anh và Đan Nguyên: Hai bên sẽ phải đi đến một sự thống nhất từ trước về việc sẽ sử dụng đường cong elliptic nào, sử dụng điểm cơ sở B nào và thông số bậc nhóm q là bao nhiêu – và đặc biệt là tất cả khối lượng thông tin cơ bản này hoàn toàn mang tính chất công khai.

Kế tiếp, người dùng Mỹ Anh sẽ tiến hành chọn lựa ngẫu nhiên một con số nguyên a nằm gọn trong khoảng [1, q – 1] để sử dụng làm khóa riêng của mình, hệ thống của cô sẽ tính toán ra điểm A = aB để dùng làm khóa công khai và sau đó gửi điểm A này cho Đan Nguyên. Ở đầu dây bên kia, Đan Nguyên cũng sẽ thực hiện một quy trình tương tự khi chọn ra một chiếc khóa riêng b, tính toán ra điểm B_pub = bB và gửi ngược lại cho Mỹ Anh._

Điểm mấu chốt của giao thức là lúc Mỹ Anh sử dụng chiếc khóa riêng a để tiến hành tính toán điểm S = aB_pub = a(bB) = abB; và song song đó, Đan Nguyên cũng dùng chiếc khóa b của mình để tính ra điểm S = bA = b(aB) = abB. Thật kỳ diệu, cả hai người dùng tuy thực hiện các phép tính hoàn toàn độc lập nhưng cuối cùng lại cùng đạt được chung một điểm S = abB – và cái điểm S chung này chính là cái bí mật chung vô giá mà họ cần tìm._

Tính an toàn tuyệt đối của cơ chế ECDH này được đặt cược hoàn toàn vào độ khó của bài toán ECDLP: Một kẻ tấn công đứng giữa có thể dễ dàng dùng mắt quan sát bắt được điểm A = aB và điểm B_pub = bB trên đường truyền, thế nhưng chúng hoàn toàn bất lực và không thể nào tính ra được điểm abB nếu như chúng không biết được con số a hay con số b. Nếu như bằng một phép màu nào đó kẻ thù có thể giải được bài toán ECDLP để tìm ra số a từ điểm A hay tìm ra số b từ điểm B_pub, thì kẻ tấn công đó sẽ dễ dàng phá vỡ tung toàn bộ giao thức.

Tuy nhiên, nếu như hệ thống sử dụng các đường cong được các chuyên gia chọn lọc một cách đúng đắn và sở hữu kích thước đủ lớn, thì bài toán ECDLP sẽ hiện nguyên hình là một bài toán không hề có bất kỳ một lời giải hiệu quả nào đã được [giới khoa học](https://nhavan.vn/bai-viet/dong-vat-choi-dua) biết đến trên môi trường máy tính cổ điển. Nằm sâu bên trong bộ đặc tả kỹ thuật của Signal Protocol, cơ chế ECDH này thường xuyên xuất hiện một cách âm thầm dưới định dạng của một hàm tính toán DH(PK1, PK2) nằm trong thuật toán X3DH và cơ chế Double Ratchet.

### Sự minh bạch của Curve25519 và bài toán niềm tin trong thiết kế đường cong

Bên trong [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) của Signal Protocol, các kỹ sư đã quyết định chỉ tin dùng duy nhất hai đường cong mang tính chất cụ thể: Curve25519 được ưu tiên sử dụng làm mặc định cho hầu hết mọi trường hợp thông thường và đường cong Curve448 sẽ được triệu hồi khi nào hệ thống đòi hỏi phải có một mức độ bảo mật cao cấp hơn.

Cả hai đường cong danh tiếng này đều có chung một nguồn gốc là thuộc vào họ _đường cong Montgomery_ – một định dạng cực kỳ đặc biệt sở hữu vô số những ưu điểm vượt trội về mặt kỹ thuật nếu đem ra so sánh với dạng phương trình Weierstrass ngắn gọn [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha).

Đường cong Curve25519 là một kiệt tác được nhà thiết kế Daniel Bernstein trực tiếp tạo ra và chính thức công bố trước thế giới vào năm 2006 mang theo một triết lý thiết kế vô cùng vĩ đại: _Bảo mật qua thiết kế minh bạch_ (security through transparency). Dựa theo triết lý này, toàn bộ mọi quyết định trong khâu thiết kế của Curve25519 đều được ông ghi chép lại một cách cẩn thận và giải thích một cách công khai cho toàn thế giới, hoàn toàn không có bất kỳ một thông số kỹ thuật nào được ông chọn lựa theo một cái cách bí ẩn có thể tiềm ẩn rủi ro của việc chứa chấp một cánh cửa hậu backdoor.

Đây được xem là một hành động phản ứng vô cùng trực tiếp và mạnh mẽ để chống lại sự lo ngại sâu sắc của giới bảo mật rằng có một số đường cong do tổ chức NIST ban hành (mà đặc biệt nhất là trường hợp của đường cong P – 256) rất có thể đã bị các cơ quan tình báo thiết kế một cách có chủ đích hòng làm cho nó yếu hơn so với vỏ bọc bề ngoài – và sự lo ngại này đã càng được củng cố thêm [niềm tin](https://nhavan.vn/bai-viet/chan-ly-duy-nhat) mạnh mẽ bởi vụ rò rỉ chấn động của Edward Snowden vào năm 2013 liên quan đến một chương trình bí mật can thiệp của tổ chức NSA vào việc định hình các tiêu chuẩn mật mã.

Một số nhà phân tích chính trị cho rằng việc nghi ngờ các tiêu chuẩn của NIST là một [thuyết âm mưu](https://nhavan.vn/bai-viet/bo-nao-thuc-te) thái quá.

Tuy nhiên, trong lĩnh vực mật mã học, sự hoang tưởng là một đức tính cần thiết, và việc chỉ tin tưởng vào những tham số có thể tự mình kiểm chứng như của Bernstein là một quyết định hoàn toàn hợp lý.

Phương trình của đường cong Montgomery định nghĩa nên Curve25519 có dạng cụ thể là y² = x³ + 486662x² + x hoạt động trên một trường số GF(2²⁵⁵ – 19). Con số nguyên tố p = 2²⁵⁵ – 19 này đã được các chuyên gia chọn mặt gửi vàng bởi vì hai lý do mang đậm tính chất kỹ thuật: Nguyên do thứ nhất là do nó có định dạng số Mersenne gần, một đặc điểm toán học cho phép hệ thống phần mềm có thể thực hiện việc giảm phép tính modulo một cách cực kỳ hiệu quả thông qua việc sử dụng các phép dịch bit (bit shift) tốc độ cao thay vì phải sử dụng các phép chia toán học thực sự vốn dĩ cực kỳ chậm chạp; nguyên do thứ hai nằm ở chỗ các phần tử thuộc trường có kích thước 256 bit này lại có thể nằm vừa vặn một cách hoàn hảo với cấu trúc của các thanh ghi 64 bit trên các dòng CPU hiện đại ngày nay, mở ra một cơ hội cho phép các lập trình viên tối ưu hóa tốc độ xử lý phần mềm lên mức tối đa.

Hằng số A có giá trị bằng 486662 được [tác giả](https://nhavan.vn/bai-viet/tac-gia-tac-pham-nguoi-doc) chọn lựa bởi vì nó là một giá trị nhỏ nhất (nằm trong một danh sách các ứng viên nhất định đã qua sàng lọc) nhưng lại có đủ sức đảm bảo rằng đường cong sẽ hoàn toàn không mang những điểm yếu đã biết nào và có một hệ số nhúng đủ lớn để chống lại các phương pháp tấn công hiện hành.

Đường cong Curve25519 sở hữu một bậc nhóm n được tính bằng biểu thức 8q với điều kiện q là một con số nguyên tố có kích thước 252 bit, đi kèm theo là một hệ số _cofactor c = 8._ Việc hệ thống tồn tại một giá trị n có chứa một thừa số nhỏ (có giá trị bằng 8) là một điểm yếu đòi hỏi các kỹ sư phải xử lý vô cùng cẩn thận: Bởi vì các điểm mang bậc thấp (chẳng hạn như bậc 1, 2, 4, hay 8) sẽ có nguy cơ tụ họp lại tạo thành một nhóm con có kích thước cực nhỏ, và điều này sẽ tạo cơ hội cho một số các phương pháp tấn công lợi dụng nhóm con nhỏ có thể được kẻ thù thực hiện thành công nếu như hệ thống không có màng lọc để loại bỏ chúng ra.

Để giải quyết bài toán này trong thực tế, các phép nhân vô hướng bên trong thuật toán X25519 (tức là thuật toán ECDH chạy trên đường cong Curve25519) sẽ thực hiện việc tự động xử lý rủi ro này bằng một chiêu thức là luôn luôn tiến hành nhân số vô hướng k với một hệ số tám trước khi bắt tay vào việc tính toán – một kỹ thuật chuyên ngành được gọi bằng thuật ngữ _clamping_ và nó làm nhiệm vụ đảm bảo chắc chắn rằng mọi kết quả trả về sẽ luôn luôn nằm ngoan ngoãn trong một nhóm con có bậc nguyên tố q. Mức bảo mật vững chắc 128 bit của đường cong Curve25519 này xuất phát trực tiếp từ việc nó sở hữu một bậc q mang kích thước 252 bit: Với thông số này thì thuật toán tấn công tàn bạo Pollard's rho cũng sẽ phải trầy trật cần đến khoảng 2^126 phép tính mới có thể mong giải được bài toán ECDLP.

image: https://nhavan.org/anh/van/mat-ma-hoc-43.jpg

Điểm tạo nên ưu thế nổi bật nhất của đường cong Curve25519 chính là mức [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) cực khủng khi triển khai trên phần mềm. Các phép tính của chuẩn X25519 đã được các nhà lập trình tối ưu hóa một cách đặc biệt nhất: Thuật toán mang tên Montgomery ladder làm nhiệm vụ tính toán nhân vô hướng mà lại chỉ yêu cầu phải cần đến mỗi tọa độ u của điểm (mà hoàn toàn không hề cần phải ngó ngàng đến tọa độ v), giúp cho hệ thống lẩn tránh hoàn toàn khỏi việc phải sử dụng các phép tính tìm căn bậc hai và thực hiện phép chia modulo tốn kém tài nguyên một cách thảm hại.

Kết quả mang lại là một thuật toán X25519 có tốc độ chạy nhanh hơn gấp khoảng 10 lần nếu đem ra so sánh với giao thức ECDH chạy trên nền đường cong P – 256 của NIST khi được triển khai bằng các phần mềm thuần túy, và nó còn được trang bị thêm khả năng miễn nhiễm chống lại phương pháp tấn công kênh thời gian một cách cực kỳ tự nhiên bởi vì tổng số lượng các phép tính mà nó phải thực hiện hoàn toàn không hề phụ thuộc vào độ lớn giá trị của con số vô hướng k.

### Curve448 và hàng rào phòng thủ trước sức mạnh lượng tử

Đường cong Curve448 là một kiệt tác kiến trúc được nhà nghiên cứu Mike Hamburg thiết kế và chính thức trình làng trước thế giới vào năm 2015. Tên gọi của đường cong này được lấy cảm hứng và xuất phát trực tiếp từ con số nguyên tố cấu thành nên trường của nó là p = 2⁴⁴⁸ – 2²²⁴ – một – một con số nguyên tố vô cùng độc đáo còn được giới học thuật ưu ái gọi là số nguyên tố Goldilocks nhờ vào một cấu trúc phân mảnh đặc biệt của nó.

Phương trình của đường cong Montgomery này mang định dạng là y² = x³ + 156326x² + x và nó hoạt động trên môi trường trường số GF(p). Với độ phức tạp của mình, Curve448 mang lại cho hệ thống một khả năng cung cấp một mức bảo vệ vào khoảng 224 bit bảo mật – một con số được đánh giá là cao hơn một cách đáng kể nếu so với mức 128 bit khiêm tốn của Curve25519.

Sự chênh lệch to lớn về độ dài bảo mật này sẽ thể hiện những ý nghĩa thực tiễn cực kỳ quan trọng khi được xét trong hai ngữ cảnh hoạt động chuyên biệt: Ngữ cảnh thứ nhất là dành cho các hệ thống ứng dụng đặc thù yêu cầu phải bảo vệ khối [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) của người dùng trong một khoảng thời gian chờ đợi rất dài (có thể lên đến hàng chục năm ròng rã), và ngữ cảnh thứ hai là dành cho các bối cảnh hệ thống đang bày tỏ sự lo ngại sâu sắc về sự xuất hiện của các siêu máy tính lượng tử.

Khi xét đến mối đe dọa lượng tử, thuật toán Grover của máy tính lượng tử có khả năng làm giảm đi một cách tàn bạo mức độ bảo mật của hệ thống bằng cách đưa nó về mức bình phương: Một hệ thống mang mức 128 bit cổ điển sẽ nhanh chóng bị tụt hạng → chỉ còn 64 bit lượng tử (đây là một ngưỡng bị coi là hoàn toàn không đủ an toàn để tiếp tục sử dụng); trong khi đó, một hệ thống mạnh mẽ với 224 bit cổ điển sẽ có sự cầm cự tốt hơn khi giảm → xuống còn 112 bit lượng tử (ở mức này thì nó vẫn còn có thể thỏa mãn và đạt được tiêu chuẩn Level ba của viện NIST).

Đây cũng chính là lý do cốt lõi giải thích tại sao giao thức PQXDH lại hào phóng cung cấp việc hỗ trợ đường cong Curve448 như một sự lựa chọn thay thế hấp dẫn nằm song hành bên cạnh Curve25519 để sẵn sàng phục vụ cho các hệ thống triển khai mang tính chất quan trọng cần có một biên độ an toàn cực lớn để có thể đứng vững trước các mối đe dọa bùng nổ đến từ công nghệ lượng tử.

Tuy nhiên, mọi sự an toàn đều đi kèm với một cái giá phải trả: Sự đánh đổi cực lớn của việc áp dụng Curve448 khi mang ra so sánh với Curve25519 chính là một hiệu suất hoạt động thấp hơn rõ rệt và sự phình to kích thước của các gói dữ liệu. Cụ thể, một chiếc khóa công khai X448 sẽ nặng tới 56 byte (to hơn hẳn so với kích thước nhỏ gọn 32 byte của chuẩn X25519), một chuỗi chữ ký XEd448 sẽ cồng kềnh lên tới 114 byte (so với 64 byte), và điều tồi tệ nhất là tốc độ tính toán phản hồi của nó sẽ bị chậm hơn rơi vào khoảng từ ba đến bốn lần.

Chính vì sự thật phũ phàng này, trong việc triển khai trên môi trường thực tế, Signal Protocol cũng như hầu hết tất cả các phần mềm ứng dụng thông dụng hiện tại đều ưu tiên chọn Curve25519 để làm bộ thông số mặc định; còn đối với đường cong Curve448 thì nó chỉ được nhà phát triển cung cấp và cất giấu như một tùy chọn nâng cao chỉ dành để phục vụ cho các bối cảnh vận hành mang tính chất đặc biệt và nhạy cảm.

## Hình thái hình học và tính thống nhất của các phép toán trên Curve

Một chi tiết kỹ thuật mang tính nghệ thuật cao trong kiến trúc của Signal Protocol là việc nó không bao giờ áp dụng một cách cứng nhắc chỉ một phương trình duy nhất, mà thay vào đó, hệ thống sử dụng cực kỳ khôn khéo đến hai dạng thức biểu diễn toán học hoàn toàn khác nhau để mô tả cho cùng một đường cong elliptic: Hệ thống sẽ gọi ra dạng phương trình Montgomery để phục vụ riêng cho khâu trao đổi khóa Diffie – Hellman, và rồi chuyển sang gọi dạng phương trình Edwards xoắn (twisted Edwards) để thực thi việc tạo [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa).

Phương trình của đường cong Montgomery thường mang một hình hài có dạng By² = x³ + Ax² + x kết hợp với những hệ số cấu thành A và B đặc trưng. Hình thái phương trình đặc thù này tỏ ra cực kỳ phù hợp và vừa vặn một cách hoàn hảo cho các phép tính thuộc về giao thức Diffie – Hellman bởi vì thuật toán tối ưu hóa Montgomery ladder khi hoạt động chỉ đòi hỏi duy nhất tọa độ x (mà trong các văn bản ký hiệu của nền tảng Signal Protocol thì nó thường được gọi là tọa độ u) để có thể tính toán ra được phép nhân vô hướng, hoàn toàn lờ đi và không cần sử dụng đến giá trị của tọa độ y. Điều này đã mang lại cho hệ thống hai lợi ích vô giá trong thực tiễn: Chiếc khóa công khai giờ đây hoàn toàn có thể được hệ thống biểu diễn cực kỳ thu gọn bằng một dãy số dung lượng 32 byte thay vì một dãy số 64 byte cồng kềnh (đối với việc sử dụng một điểm tọa độ đầy đủ), và quá trình thực hiện phép tính toán của hệ thống sẽ hoàn toàn không bao giờ vấp phải việc phải xác định giá trị của hàm căn bậc hai modulo p – một dạng phép tính được mệnh danh là tốn kém nhất và chậm chạp nhất trong [toàn bộ hệ sinh thái](https://nhavan.vn/bai-viet/sac-mau-dai-duong) của ECC.

Hơn thế nữa, thuật toán Montgomery ladder là một dạng thuật toán nhân vô hướng được viết ra với một [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) đặc biệt dành riêng cho dạng Montgomery. Thay vì chỉ thực hiện việc theo dõi thụ động trên một điểm và sau đó thực hiện lệnh nhân đôi hay lệnh cộng tùy theo trạng thái giá trị của từng bit trong số vô hướng (giống y như trong cách mà thuật toán double – and – add tiêu chuẩn vẫn làm), thì Montgomery ladder lại chọn cách tinh ranh hơn là theo dõi đồng thời cùng lúc hai điểm liên tiếp và bắt buộc thực hiện _một phép toán nhân đôi đi kèm với một phép toán cộng_ áp dụng cho mỗi một bit bất chấp việc giá trị của bit nhị phân đó đang mang giá trị là 0 hay 1.

Nhờ vào mẹo thiết kế đó, thuật toán này sẽ có một số lượng thời gian phép tính luôn được cố định một cách hoàn toàn và đặc biệt không bao giờ bị phụ thuộc vào yếu tố giá trị của các con số vô hướng – đây được gọi là một tính chất _thời gian cố định_ (constant – time) đóng vai trò cực kỳ quan trọng trong việc bảo vệ hệ thống nhằm chống lại các cuộc tấn công theo dõi kênh thời gian.

Có ý kiến phản biện từ phía kỹ sư tối ưu hóa phần mềm rằng việc bắt buộc CPU phải chạy cả lệnh nhân đôi và lệnh cộng dẫu chỉ cần một trong hai là một sự [lãng phí](https://nhavan.vn/bai-viet/quy-tac-5-gio) xung nhịp không cần thiết.

Tuy nhiên, sự _lãng phí_ này là một khoản bảo hiểm bắt buộc phải trả; nếu không có nó, các hệ thống trinh sát thời gian có thể dễ dàng đoán ra khóa bí mật chỉ bằng cách đo lường thời gian chênh lệch vài vi giây giữa các phép tính.

Đường cong Edwards xoắn (twisted Edwards) mang một phương trình tổng quát có dạng ax² + y² = 1 + dx²y² đi kèm với một điều kiện ràng buộc là a ≠ d. Khi chúng ta thiết lập thông số a = – 1, thì phương trình dạng này sẽ chính thức được các chuyên gia gọi tên là đường cong Edwards xoắn (twisted Edwards) và nó cũng chính là định dạng đường cong mà Signal Protocol đã quyết định đem ra dùng để vận hành cho hệ thống chữ ký điện tử Ed25519 và công nghệ XEdDSA.

Việc sử dụng định dạng đường cong Edwards mang theo một ưu điểm vượt trội vô cùng quan trọng: Đó là các luật về cộng điểm trên đồ thị mang tính chất hoàn toàn _thống nhất_ (unified) – tức là hệ thống chỉ cần dùng chung một công thức toán học duy nhất là đã có thể áp dụng thành công cho tất cả mọi cặp điểm nằm trên tọa độ, kể cả trong một trường hợp đặc biệt là lấy một điểm đem cộng với chính bản thân nó (phép tính nhân đôi).

Sự thống nhất trong công thức này đã giúp cho quá trình triển khai mã nguồn trở nên đơn giản hơn rất nhiều và qua đó cũng góp phần giúp các nhà phát triển loại bỏ hoàn toàn đi các trường hợp lỗi đặc biệt có thể tiềm ẩn bên trong các thuật toán phức tạp.

## Rủi ro lượng tử và nghệ thuật triển khai ECC an toàn

Mặc dù là một tuyệt tác toán học, nhưng mọi bức tường bảo mật của mạng lưới ECC đều được xây dựng hoàn toàn và đứng vững trên một giả định mong manh duy nhất: Rằng nền khoa học của [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) không hề có hay tồn tại một loại thuật toán nào có khả năng giải quyết được bài toán hóc búa ECDLP một cách hiệu quả.

Sự thật là cái giả định cổ xưa này có thể luôn đúng đắn đối với các cỗ máy tính cổ điển, thế nhưng nó sẽ lập tức bị phản bác và trở nên sai bét hoàn toàn nếu như hệ thống phải đối đầu với một cỗ máy tính lượng tử sở hữu đủ [sức mạnh](https://nhavan.vn/bai-viet/bo-lo-tu-tin). Sự sụp đổ của giả định này buộc giới công nghệ phải nhìn nhận lại các phương pháp bảo vệ truyền thống và tuân thủ các quy tắc triển khai nghiêm ngặt.

### Cuộc lật đổ của máy tính lượng tử

Vào năm 1994, nhà toán học Peter Shor đã công bố việc ông vừa phát minh ra một siêu thuật toán lượng tử có khả năng xử lý bài toán tìm kiếm chu kỳ chỉ trong một khoảng thời gian đa thức ngắn ngủi, và kinh khủng hơn là ông đã chứng minh được rằng cả bài toán phân tích nhân tử dùng trong mã RSA lẫn bài toán logarit rời rạc (bao gồm luôn cả bài toán ECDLP) đều hoàn toàn có thể được quy giảm về thành một bài toán tìm chu kỳ một cách dễ dàng.

Việc này đã dẫn đến một hệ quả mang tính thực tiếp vô cùng kinh hoàng: Một cỗ máy tính lượng tử nếu đạt đủ một kích thước khổng lồ và mắc ít lỗi sẽ hoàn toàn có dư khả năng để chạy mượt mà [thuật toán Shor](https://nhavan.vn/bai-viet/thuat-toan-shor) nhằm mục đích giải quyết gọn gàng bài toán ECDLP trong thời gian đa thức, và hành động này sẽ phá vỡ nát hoàn toàn mọi sự bảo mật của thế giới ECC.

Những [người hoài nghi](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) vẫn thường đưa ra phản biện rằng thuật toán Shor đòi hỏi một sự đồng bộ trạng thái quá mức lý tưởng, điều không thể đạt được trong các hệ thống vật lý đầy nhiễu. Dù hiện tại đúng là vậy, sự đầu tư hàng tỷ đô la của các chính phủ vào công nghệ sửa lỗi lượng tử (QEC) hứa hẹn sẽ đập tan các rào cản vật lý này trong tương lai gần.

Dù thời khắc lượng tử vẫn chưa gõ cửa, nhưng chính chiến lược tấn công _thu thập trước, giải mã sau_ đã và đang là lý do đanh thép giải thích tại sao mối đe dọa bùng nổ lượng tử lại là một mối nguy hiểm hiện hữu ngay từ lúc này: Bọn tội phạm tấn công hoàn toàn có thể đang ra sức ghi chép lại toàn bộ luồng lưu lượng truyền tải mã hóa của hiện tại – kể cả những phiên mã hóa giao thức ECDH và X3DH – và chúng sẽ kiên nhẫn nằm chờ đợi cho đến khi một chiếc máy tính lượng tử đạt đủ sức mạnh để bẻ gãy bài toán ECDLP trong tương lai sẽ ra đời.

Do đó, toàn bộ kho tàng [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) liên lạc dù đã được bảo vệ bằng lớp giáp ECC thuần túy nhất cũng đều sẽ đối diện với nguy cơ bị kẻ gian lôi ra giải mã hồi tố.

Đây cũng chính là nguồn [động lực](https://nhavan.vn/bai-viet/dong-luc-noi-so) và là sự giải thích thỏa đáng nhất cho sự ra đời của PQXDH: Bằng cách việc mang hệ thống CRYSTALS – Kyber được thiết kế dựa dẫm trên nền tảng Module – LWE – một dạng bài toán mà thuật toán Shor hoàn toàn không có khả năng giải quyết – vào bổ sung cho cấu trúc, PQXDH sẽ giúp cho người dùng được đảm bảo một sự an toàn rằng ngay cả khi trong trường hợp bài toán ECDLP có bị cỗ máy lượng tử phá vỡ trong tương lai, thì hệ thống khóa SK bảo vệ các phiên làm việc của hiện tại vẫn sẽ được an toàn và bảo mật tuyệt đối.

### Nguyên tắc sống còn trong việc triển khai phần mềm

Việc chỉ hiểu được đống lý thuyết hàn lâm của ECC là hoàn toàn chưa đủ – nếu như khâu triển khai phần mềm không được thực hiện một cách cẩn trọng và đúng đắn thì nó hoàn toàn có nguy cơ phá vỡ mọi quy chuẩn bảo mật cho dù bản thân thuật toán đó về mặt lý thuyết là cực kỳ an toàn. Có những nguyên tắc vàng trong quá trình triển khai mà các kỹ sư không bao giờ được phép làm ngơ.

Đầu tiên là yêu cầu về việc các phép nhân vô hướng diễn ra bên trong hệ thống ECC bắt buộc phải được các lập trình viên triển khai tuân thủ theo nguyên lý _thời gian cố định_ (constant – time): Điều này có nghĩa là tổng số lượng các phép tính và kể cả các cấu trúc mẫu truy cập đi vào bộ nhớ không bao giờ được phép có sự phụ thuộc vào các giá trị của tham số vô hướng k (tức là chiếc khóa riêng).

Nếu như bỏ qua điều kiện này, một kẻ tấn công có tay nghề hoàn toàn có thể tiến hành đo đạc chính xác thời gian thực thi của rất nhiều lần hệ thống thực hiện ký số hay tính toán DH để từ đó sử dụng các [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) phân tích thống kê hòng suy luận ngược ra được bit của khóa riêng – hành vi này được xếp vào loại tấn công nguy hiểm _kênh thời gian_ (timing side – channel attack).

image: https://nhavan.org/anh/van/mat-ma-hoc-44.jpg

Tiếp đến là nguyên tắc về khâu xóa bộ nhớ an toàn và việc quản lý nghiêm ngặt vòng đời của các khóa. Những chiếc khóa riêng hoạt động trong ECC phải luôn luôn được hệ thống cất giữ lưu trữ ở những vùng an toàn nhất và chúng bắt buộc phải bị ra lệnh xóa đi ngay lập tức khi không còn mục đích sử dụng.

Thao tác xóa thông thường thông qua việc ra lệnh giải phóng bộ nhớ của hệ điều hành là hoàn toàn không bao giờ đủ sự an toàn: Những dữ liệu nhạy cảm đó hoàn toàn có thể vẫn còn nằm vất vưởng trôi nổi bên trong hệ thống bộ nhớ RAM cho đến khi nào chúng bị một luồng dữ liệu mới tràn vào ghi đè lên, và trong suốt cái khoảng thời gian hớ hênh đó chúng hoàn toàn có nguy cơ bị kẻ xấu khai thác thông qua các cuộc tấn công cold boot hay bị quét phân tích từ hệ thống swap file.

Cách giải quyết duy nhất và triệt để cho vấn đề này là các ứng dụng phải sử dụng đến những hàm _xóa an toàn_ (như hàm secure_memset hay hàm memzero_explicit) chuyên dụng để thực hiện việc ghi đè trực tiếp lên vùng bộ nhớ đó bằng những giá trị dữ liệu ngẫu nhiên hay một mảng toàn các số 0 trước khi lệnh giải phóng được thực thi.

Cuối cùng, nguyên tắc tối quan trọng nhất khi tiến hành công tác triển khai kỹ thuật ECC là nhà phát triển _không bao giờ được phép tự mình thiết kế ra một đường cong._ Quy trình để có thể thiết kế ra một đường cong elliptic thực sự an toàn luôn luôn yêu cầu phải có một quá trình kiểm tra gắt gao hàng chục những điều kiện kỹ thuật phức tạp – kéo dài từ khâu xét hệ số nhúng cho đến việc phân tích cấu trúc nhóm đến việc kiểm tra khả năng chống chịu lại các cuộc tấn công đặc biệt – mà ngay cả đối với những chuyên gia đầu ngành trong lĩnh vực mật mã dày dạn kinh nghiệm chiến trường nhất cũng hoàn toàn có nguy cơ bị bỏ sót.

Để đảm bảo an toàn, các lập trình viên chỉ nên tin tưởng và dùng các đường cong đã được sự kiểm duyệt và đánh giá kỹ lưỡng bởi toàn bộ cộng đồng mật mã thế giới: Ví dụ như Curve25519 và Curve448 của bộ đôi Bernstein/Hamburg. Mọi sự cố chấp tự sáng tạo trong hệ thống an ninh mạng đều sẽ phải trả giá bằng sự đổ vỡ của dữ liệu [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep).

image: https://nhavan.org/anh/van/mat-ma-hoc-42.jpg