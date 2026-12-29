---
pubDatetime: 2020-05-16T10:10:00Z
title: Bài toán Learning With Errors và nền tảng mật mã hậu lượng tử
description: Learning With Errors là bài toán do Oded Regev đề xuất năm 2005, cung cấp nền tảng toán học cho phần lớn mật mã hậu lượng tử hiện đại thông qua quy giảm worst – case từ các bài toán mạng lưới khó nhất đã biết.
image: https://nhavan.org/anh/van/mat-ma-hoc-10.jpg
tags:
  - bao mat
  - mat ma hoc
  - lwe
  - learning with errors
  - module lwe
  - ring lwe
  - mang luoi
  - lattice
  - svp
  - bkz
  - post quantum
  - hau luong tu
  - regev
  - kyber
  - dilithium
  - fhe
  - nguyen dan nguyen
  - nghien cuu bao mat
  - bai toan learning with errors
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_Learning With Errors là bài toán do Oded Regev đề xuất năm 2005, cung cấp nền tảng toán học cho phần lớn mật mã hậu lượng tử hiện đại thông qua quy giảm worst – case từ các bài toán mạng lưới khó nhất đã biết._

## Bối cảnh lịch sử và tầm quan trọng của hệ thống bảo mật Learning With Errors

Trong bối cảnh nền khoa học máy tính lượng tử đang phát triển với tốc độ chóng mặt, bài toán Learning With Errors, thường được cộng đồng khoa học viết tắt là LWE, hiện lên như một ngọn hải đăng soi sáng cho toàn bộ lĩnh vực mật mã học [hậu lượng tử](https://nhavan.vn/bai-viet/giao-thuc-pqxdh) hiện đại.

Công trình nghiên cứu nền tảng này được nhà khoa học xuất chúng Oded Regev chính thức giới thiệu với thế giới vào năm 2005 thông qua bài báo kinh điển mang tựa đề _On Lattices, Learning with Errors, Random Linear Codes, and Cryptography,_ một công trình đã tạo ra tiếng vang lớn và để lại sức ảnh hưởng sâu rộng nhất trong suốt một thập kỷ qua.

Sự đột phá trong [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) toán học và những đóng góp không mệt mỏi cho ngành an toàn thông tin đã giúp tác giả Regev vinh dự nhận được Giải thưởng Gödel danh giá vào năm 2018, khẳng định vị thế không thể phủ nhận của bài toán này. Tầm quan trọng của hệ thống LWE không chỉ dừng lại ở tính ứng dụng thực tiễn trong việc xây dựng các nền tảng phần mềm, mà nó còn mang một giá trị lý thuyết vô cùng to lớn: LWE sở hữu một quy giảm worst – case trực tiếp từ các bài toán mạng lưới được đánh giá là khó nhất mà nhân loại từng biết đến.

Điều này mang lại một sự cam đoan bằng toán học vững chắc rằng, nếu bất kỳ một hệ thống triển khai LWE nào trên thế giới bị bẻ khóa thành công, thì toàn bộ lớp bài toán mạng lưới worst – case cũng sẽ tự động sụp đổ theo; đây là một cấp độ bảo đảm lý thuyết ở mức tuyệt đối mà các hệ thống mật mã [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha) như RSA hay ECC hoàn toàn không thể nào đạt tới được.

image: https://nhavan.org/anh/van/mat-ma-hoc-10.jpg

Điểm khởi nguồn của bài toán LWE xuất phát từ một quan sát toán học mang tính trực giác rất đơn giản nhưng lại chứa đựng hàm ý vô cùng sâu sắc: Việc giải một hệ phương trình tuyến tính trên tập hợp các số nguyên modulo q là một công việc tương đối dễ dàng và nhanh chóng đối với các hệ thống máy tính điện tử, thế nhưng, chỉ cần chúng ta khéo léo thêm vào mỗi phương trình một lượng lỗi nhỏ mang tính ngẫu nhiên, hệ phương trình đó sẽ lập tức biến đổi và trở nên khó giải quyết một cách đột ngột, thậm chí làm bó tay cả những siêu máy tính [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) trong tương lai.

Sự chuyển đổi trạng thái từ cực kỳ dễ sang cực kỳ khó chỉ thông qua việc tiêm nhiễm một lượng lỗi vô cùng nhỏ là một hiện tượng trực giác có vẻ đơn giản, nhưng trên thực tế, nó lại phản ánh một cấu trúc toán học vô cùng sâu sắc có mối liên kết chặt chẽ với bài toán tìm vector ngắn nhất ẩn chứa bên trong mạng lưới đa chiều.

Dù đã được giới học thuật tập trung nghiên cứu miệt mài trong suốt hàng chục năm qua, bài toán mạng lưới này vẫn đứng vững như một thành trì [bất khả xâm phạm](https://nhavan.vn/bai-viet/bat-kha-xam-pham), chưa có bất kỳ một thuật toán phân tích hiệu quả nào được tìm thấy, bất chấp những nỗ lực áp dụng sức mạnh của các thuật toán lượng tử tiên tiến nhất.

Nhiều ý kiến [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) từ giới khoa học máy tính cho rằng việc cố ý đưa lỗi vào hệ thống tính toán sẽ làm giảm độ chính xác và gây ra hiện tượng từ chối dịch vụ cho các ứng dụng thời gian thực. Mặc dù luận điểm này có cơ sở đối với các hệ thống viễn thông truyền thống, nhưng trong lĩnh vực mật mã học, chính sự thiếu chính xác có chủ đích này lại là bức bình phong hoàn hảo nhất để che giấu thông tin bí mật.

Việc [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) một cách cặn kẽ bản chất của bài toán LWE là điều kiện tiên quyết và bắt buộc để chúng ta có thể nắm bắt được lý do tại sao hệ thống Kyber lại an toàn tuyệt đối, tại sao lớp bảo mật đó không thể bị xuyên thủng bởi thuật toán Shor, và tại sao cộng đồng mật mã học toàn cầu lại đặt trọn vẹn niềm tin rằng các hệ thống mật mã dựa trên nền tảng LWE sẽ tiếp tục giữ vững sự an toàn ngay cả khi kỷ nguyên của máy tính lượng tử đã trở nên phổ biến.

image: https://nhavan.org/anh/van/bai-toan-learning-with-errors-02.jpg

## Phân tích cấu trúc toán học cốt lõi và các biến thể của bài toán LWE

Để có thể hiểu được một cách tường tận cấu trúc phức tạp và sức mạnh phòng thủ vượt trội của bài toán LWE, việc phân tích chi tiết các thành phần nền tảng xây dựng nên nó là một yêu cầu mang tính bắt buộc đối với mọi nhà nghiên cứu. Kiến trúc của bài toán này không phải là một khối nguyên khối cứng nhắc, mà thực chất là một [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) được kết nối chặt chẽ từ hàng loạt các quy chuẩn toán học, các ma trận đa chiều, và các bộ phân phối lỗi có vai trò hoàn toàn chuyên biệt.

Phần nội dung dưới đây sẽ lần lượt bóc tách cấu trúc hệ thống này thành ba mảng chính nhằm mang lại một cái nhìn sâu sắc nhất cho giới chuyên môn.

Đầu tiên, chúng ta sẽ đi sâu vào việc mổ xẻ hệ thống phương trình tuyến tính truyền thống và nghệ thuật tiêm nhiễm lỗi, vốn đóng vai trò như bộ khung xương định hình cách thức mà [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con) được che giấu. Tiếp theo, hệ thống biến thể Ring – LWE sẽ được đưa ra ánh sáng để làm rõ cách thức mà các kỹ sư sử dụng cấu trúc đại số để giải quyết bài toán về hiệu suất lưu trữ và tốc độ xử lý.

Cuối cùng, sự xuất hiện của biến thể Module – LWE, sự kết tinh hoàn hảo nhất giữa hiệu năng và độ an toàn, sẽ minh chứng cho sức sáng tạo không ngừng nghỉ của [giới khoa học](https://nhavan.vn/bai-viet/dong-vat-choi-dua) nhằm đưa lý thuyết toán học vào việc bảo vệ các hệ thống mạng thực tiễn.

Sự giao thoa và hoạt động song hành của cả ba thành phần kỹ thuật cốt lõi này chính là chìa khóa giải mã bí ẩn đằng sau khả năng chống chịu bền bỉ của bài toán trước mọi kịch bản tấn công tàn khốc nhất.

### Hệ thống phương trình tuyến tính và nghệ thuật tiêm nhiễm lỗi ngẫu nhiên

Để có thể định nghĩa chính xác và thấu hiểu lý do tại sao bài toán LWE lại trở nên khó giải mã đến như vậy, chúng ta bắt buộc phải nắm vững nền tảng của hệ phương trình tuyến tính hoạt động trên vành số nguyên modulo q, và hiểu được lý do cơ bản khiến cho bài toán này lại được xem là dễ giải trong điều kiện bình thường.

Giả sử chúng ta có một hệ phương trình bao gồm m phương trình và n [ẩn số](https://nhavan.vn/bai-viet/chu-x-bi-an) được ký hiệu từ s₁ cho đến sₙ hoạt động trong môi trường Zq; nhiệm vụ đặt ra là phải tìm ra lời giải chính xác cho các ẩn số này.

Nếu biểu diễn dưới dạng ký hiệu ma trận học, bài toán sẽ yêu cầu tìm một vector s thuộc Zq^n sao cho tích của ma trận A và vector s sẽ cho ra kết quả đúng bằng vector b theo modulo q. Trong toán học máy tính, bài toán tuyến tính thuần túy này thuộc về lớp phức tạp P, nghĩa là nó hoàn toàn có thể được giải quyết một cách triệt để trong khoảng thời gian đa thức vô cùng ngắn gọn thông qua việc áp dụng phương pháp loại Gauss truyền thống.

Hơn thế nữa, trong trường hợp số lượng phương trình m lớn hơn hoặc bằng số lượng ẩn số n và ma trận A đạt được trạng thái hạng đầy đủ, thì lời giải của hệ phương trình, nếu có tồn tại, sẽ là một kết quả duy nhất và hệ thống máy tính chỉ cần tiêu tốn một khoảng thời gian tính toán tương đương với O(n³) phép tính là có thể tìm ra được đáp án.

Điểm thú vị và cũng là bước ngoặt của [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) nằm ở chỗ, ngay cả khi chúng ta cố tình đưa thêm một lượng nhiễu ngẫu nhiên vào vector kết quả b bằng cách biến đổi công thức thành b = As + e, trong đó e đóng vai trò là một vector lỗi được lấy ngẫu nhiên từ một phân phối đã biết trước nhưng lại che giấu giá trị cụ thể, bài toán vẫn có nguy cơ bị giải quyết một cách dễ dàng nếu như lượng lỗi e được tiêm vào là quá nhỏ.

Một số [nhà toán học](https://nhavan.vn/bai-viet/triet-hoc-toan-hoc) giải tích thường đưa ra quan điểm phản biện rằng, nếu phân phối lỗi có độ lệch chuẩn quá nhỏ, các kỹ thuật phân tích xấp xỉ liên tiếp hoàn toàn có thể khôi phục lại vector ẩn ban đầu với xác suất gần như tuyệt đối. Lập luận này hoàn toàn chính xác trong thực tế ứng dụng. Lấy một ví dụ minh họa, nếu mỗi một thành phần cấu tạo nên vector lỗi e chỉ là một số nguyên được chọn ngẫu nhiên trong một khoảng giới hạn từ – B đến B, với B là một giá trị rất nhỏ khi đem so sánh với q, một kẻ tấn công khôn ngoan hoàn toàn có thể sử dụng thủ thuật làm tròn giá trị b về bội số gần nhất của biểu thức q/B, và sau đó dễ dàng giải quyết bài toán tuyến tính đã được khử lỗi bằng chính phương pháp loại Gauss quen thuộc.

Thủ thuật làm tròn này chỉ thực sự phát huy tác dụng chết người của nó khi và chỉ khi lượng lỗi được đưa vào đủ nhỏ để việc làm tròn không dẫn đến việc nhận diện sai lệch các giá trị. Đứng trước kẽ hở đó, bài toán LWE đã được các nhà khoa học thiết kế một cách tinh xảo nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) tiêm vào hệ thống một lượng lỗi đủ lớn để có thể đánh sập mọi nỗ lực áp dụng phương pháp tiếp cận làm tròn của kẻ thù, nhưng đồng thời lượng lỗi đó cũng phải được kiểm soát để luôn nằm trong một giới hạn đủ nhỏ nhằm đảm bảo rằng hệ thống phần mềm vẫn có thể giải mã thông tin một cách chính xác khi được ứng dụng vào các giao thức mật mã học.

Điểm mấu chốt mang tính sinh tử của toàn bộ hệ thống chính là: Lượng lỗi phải đủ lớn để có thể ẩn giấu hoàn toàn các thông tin liên quan đến vector bí mật s, nhưng cũng phải đủ nhỏ để người dùng nắm giữ chìa khóa s có khả năng loại bỏ nhiễu và giải mã [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he). Sự cân bằng nghệ thuật này, nơi mà điều kiện lỗi vừa đủ để che giấu nhưng không quá lớn để gây ra sai sót trong quá trình giải mã, chính là trái tim và là trung tâm của mọi triết lý thiết kế nên các hệ thống bảo mật dựa trên nền tảng LWE, từ những phiên bản đầu tiên của Regev vào năm 2005 cho đến hệ thống Kyber hiện đại ra mắt vào năm 2017.

image: https://nhavan.org/anh/van/mat-ma-hoc-11.jpg

Đi sâu vào khía cạnh định nghĩa chính xác, bài toán LWE được cấu thành và định nghĩa một cách chặt chẽ bởi ba tham số kỹ thuật cốt lõi: Một số nguyên tố q đóng vai trò là modulus, số chiều n của không gian vector, và một phân phối lỗi χ hoạt động trên không gian Zq. Trong các ứng dụng thực tế, phân phối lỗi thường được sử dụng nhiều nhất là phân phối Gaussian rời rạc sở hữu độ lệch chuẩn bằng tích của α và q dành cho tham số α có giá trị nhỏ, hoặc hệ thống cũng có thể sử dụng phân phối nhị thức trung tâm giống hệt như cách mà thuật toán Kyber đang triển khai.

Có hai phiên bản chính của bài toán LWE, trong đó Bài toán tìm kiếm (Search – LWE) yêu cầu hệ thống khi được cung cấp một số lượng đa thức m mẫu dưới dạng (aᵢ, bᵢ), với aᵢ là các vector ngẫu nhiên đồng đều và bᵢ = ⟨aᵢ, s⟩ + eᵢ theo modulo q, phải tìm ra được vector bí mật s. Phiên bản thứ hai, Bài toán quyết định (Decision – LWE), lại yêu cầu một máy trắc nghiệm phải phân biệt được giữa một tập hợp các mẫu LWE được tính toán từ vector bí mật s và một tập hợp các mẫu dữ liệu hoàn toàn ngẫu nhiên đồng đều.

Phiên bản quyết định này đóng một vai trò cực kỳ quan trọng, bởi nó chính là phiên bản được sử dụng làm nền tảng trong mọi phân tích bảo mật của thuật toán Kyber: Nếu bài toán quyết định này đủ khó để không thể bị giải quyết, thì chiếc [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) của hệ thống sẽ luôn trông giống như một chuỗi dữ liệu hoàn toàn ngẫu nhiên đối với bất kỳ kẻ thù nào không nắm giữ vector bí mật s, từ đó đảm bảo một cách tuyệt đối tính bí mật của thông tin.

### Sự ra đời của Ring – LWE và quá trình tối ưu hóa hiệu suất bằng cấu trúc đại số

Mặc dù sở hữu độ an toàn về mặt lý thuyết vô cùng tuyệt vời, phiên bản LWE gốc lại vấp phải một nhược điểm vô cùng lớn về mặt [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) khi được đưa vào triển khai trong thực tế, bởi vì kích thước của chiếc khóa công khai, thực chất là một ma trận A khổng lồ, quá đỗi lớn và các phép nhân ma trận với vector tiêu tốn quá nhiều thời gian xử lý của CPU.

Nhận thức rõ ràng về điểm nghẽn kỹ thuật này, vào năm 2010, nhóm ba nhà khoa học Lyubashevsky, Peikert và Regev đã [hợp tác](https://nhavan.vn/bai-viet/vong-tron-hop-tac) giới thiệu ra thế giới biến thể Ring – LWE, bằng một phương pháp cực kỳ sáng tạo là thay thế không gian vector Zq^n thuần túy bằng một vành đa thức cấu trúc Rq = Zq[X]/(X^n + 1).

Sự chuyển đổi không gian toán học này không làm thay đổi bản chất của bài toán, nhưng nó lại mang đến một sức mạnh xử lý vượt trội nhờ vào việc tận dụng các đặc tính của đại số trừu tượng. Nhiều kỹ sư tối ưu hóa phần cứng đã bày tỏ quan điểm phản biện rằng việc áp dụng đa thức trên các vi điều khiển cấp thấp thiếu tập lệnh nhân vector sẽ làm phình to mã nguồn và gây tràn bộ nhớ đệm.

Tuy nhiên, sự xuất hiện của thuật toán biến đổi số nguyên lý thuyết (NTT) đã đập tan mọi nghi ngờ đó, cho phép tính toán đa thức diễn ra với một tốc độ tiệm cận với [tốc độ ánh sáng](https://nhavan.vn/bai-viet/vu-tru-mo-rong) trên ngay cả những vi xử lý lỗi thời nhất.

Bên trong cấu trúc của biến thể Ring – LWE, bài toán vẫn giữ nguyên được hệ thống cấu trúc tương tự như bản gốc: Hệ thống sẽ cung cấp các mẫu thử dưới dạng đa thức, và nhiệm vụ của người giải là phải tìm ra được đa thức bí mật s. Sự cải thiện mang tính chất cách mạng về mặt hiệu suất nằm ở chỗ: Các phép nhân đa thức phức tạp bên trong vành Rq giờ đây hoàn toàn có thể được hệ thống thực thi thông qua thuật toán NTT trong một khoảng thời gian cực ngắn chỉ tương đương với O(n log n), thay vì phải tiêu tốn một khoảng thời gian khổng lồ lên tới O(n²) dành cho các phép nhân vector thông thường như trước kia.

Hơn thế nữa, chỉ cần một phần tử đa thức a duy nhất nằm trong vành Rq cũng đã đủ khả năng để đại diện cho toàn bộ một hàng dữ liệu khổng lồ của ma trận LWE gốc, giúp cho kích thước lưu trữ của toàn bộ hệ thống được thu gọn một cách đáng kinh ngạc từ O(n²) xuống chỉ còn O(n). Sự kỳ diệu của cấu trúc vành đa thức này còn cho phép hệ thống chỉ cần sử dụng một phần tử a duy nhất là đã có thể tạo ra được n phương trình ẩn số khác nhau, thay vì bắt buộc hệ thống phải khởi tạo và quản lý n phần tử ngẫu nhiên độc lập như trong thuật toán [nguyên thủy](https://nhavan.vn/bai-viet/tien-hoa-don-bao).

Về khía cạnh an toàn thông tin, bằng chứng bảo mật của biến thể Ring – LWE vẫn mang những nét tương đồng mạnh mẽ với phiên bản LWE gốc: Nó sở hữu một quy giảm worst – case vững chắc đi từ bài toán Ring – SVP hoạt động trên các mạng lưới lý tưởng để chuyển đổi về bài toán R – LWE. Tuy nhiên, dưới con mắt khắt khe của giới nghiên cứu [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber), chính cái cấu trúc đại số bổ sung mang tính chất đối xứng hoàn hảo của vành đa thức lại vô tình tạo ra một vài điểm yếu tiềm ẩn mà phiên bản LWE gốc với cấu trúc ngẫu nhiên hoàn toàn không hề mắc phải.

Cụ thể hơn, một kẻ tấn công với kiến thức toán học sâu rộng hoàn toàn có thể tìm cách khai thác cấu trúc lý tưởng của vành Rq để thực hiện thành công các cuộc tấn công bẻ khóa với hiệu suất cao hơn rất nhiều khi áp dụng trên một số lớp tham số cụ thể. Sự lo ngại này đã trở thành hiện thực vào năm 2016, khi một cuộc tấn công do hai nhà nghiên cứu Ducas và Nguyen thực hiện đã chứng minh một cách vô cùng thuyết phục rằng các mạng lưới lý tưởng thực sự có thể bị hệ thống máy tính tấn công một cách hiệu quả hơn rất nhiều so với cấu trúc mạng lưới tổng quát trong một vài trường hợp điều kiện nhất định.

Chính vì lỗ hổng mang tính chất cấu trúc đại số này, Module – LWE – một biến thể mang tính chất lai tạo hoàn hảo giữa phiên bản LWE gốc và Ring – LWE – đã vươn lên trở thành sự lựa chọn được cộng đồng ưu ái hơn rất nhiều so với Ring – LWE thuần túy, và nó đã trở thành nền tảng lõi cho các thiết kế giao thức hiện đại nhất như hệ thống Kyber.

### Module – LWE và sự cân bằng hoàn hảo giữa hiệu năng xử lý với an toàn bảo mật

Được giới thiệu lần đầu tiên bởi hai nhà khoa học Langlois và Stehlé vào năm 2012, biến thể Module – LWE chính là nền tảng toán học cốt lõi mà thuật toán Kyber đình đám đang dựa vào để xây dựng kiến trúc của mình. Thay vì phải gò ép hệ thống làm việc trên một vành đa thức Rq đơn lẻ quá mức rủi ro như R – LWE, hay phải vật lộn với không gian Zq^n thuần túy quá đỗi cồng kềnh như LWE gốc, biến thể M – LWE chọn cách làm việc trên một module Rq^k linh hoạt hơn rất nhiều – bao gồm các vector chứa k thành phần đa thức nằm trong vành Rq.

Module – LWE đã xuất sắc đạt được một sự cân bằng tuyệt mỹ giữa ưu điểm của R – LWE và LWE gốc khi được các chuyên gia đánh giá qua ba chiều kích thước vô cùng quan trọng đối với một hệ thống mật mã. Xét về mặt hiệu suất tính toán: Nhờ vào việc vẫn giữ lại được cấu trúc đa thức đa chiều, thuật toán phân tích NTT vẫn hoàn toàn có thể được hệ thống áp dụng thành công cho các phép nhân bên trong vành Rq, giúp hệ thống duy trì được mức hiệu suất xử lý siêu nhanh gần tương đương với biến thể R – LWE.

Ở một góc nhìn phản biện, một số chuyên gia kiến trúc máy tính cho rằng việc tăng tham số k sẽ làm gia tăng đáng kể số lượng vòng lặp NTT, từ đó gây nghẽn cổ chai trên các vi điều khiển 8 – bit.

Dẫu vậy, sự phát triển của hệ thống phần cứng với các lõi xử lý vector song song đã vô hiệu hóa hoàn toàn điểm yếu này, biến các phép tính module trở thành một dòng chảy dữ liệu mượt mà không độ trễ.

Xét về khía cạnh [bảo mật thông tin](https://nhavan.vn/bai-viet/giao-thuc-signal-protocol): Biến số tham số k, đại diện cho số lượng module, cho phép các kiến trúc sư phần mềm có thể tự do điều chỉnh mức độ bảo mật của hệ thống một cách cực kỳ linh hoạt mà hoàn toàn không cần phải can thiệp hay thay đổi đến chiều dài đa thức n hay modulus q – nếu muốn tăng cường mức độ bảo mật, họ chỉ việc tăng giá trị k lên, và nếu muốn giảm thiểu kích thước gói tin, họ chỉ cần giảm giá trị k xuống.

Sự linh hoạt trong thiết kế tham số này đã mở đường cho các phiên bản Kyber – 512, Kyber – 768 và Kyber – 1024 có thể thoải mái [chia sẻ](https://nhavan.vn/bai-viet/noi-dieu-tham-kin) chung một cấu trúc nền tảng cơ bản và tái sử dụng lại cùng một bộ mã nguồn duy nhất, chỉ khác biệt nhau duy nhất về giá trị của các tham số đầu vào.

Về căn cứ toán học chứng minh bảo mật: Các bằng chứng quy giảm dành riêng cho M – LWE được giới khoa học đánh giá là mạnh mẽ và có sức thuyết phục hơn rất nhiều so với R – LWE, bởi lẽ việc giải quyết bài toán Module – SVP trên mạng lưới module được chứng minh là [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) hơn gấp vạn lần so với bài toán Ring – SVP trên mạng lưới lý tưởng – bởi vì cấu trúc module ít mang những tính chất đặc biệt đối xứng hơn so với cấu trúc lý tưởng, từ đó khiến nó trở nên ít bị tổn thương hơn trước các phương pháp tấn công khai thác tính chất đặc biệt.

Vào năm 2022, một nhóm bao gồm sáu nhà nghiên cứu hàng đầu là Albrecht, Ducas, Herold, Kirshanova, Postlethwaite và Stevens đã hợp lực để hoàn thành một công trình chứng minh toán học quy giảm cực kỳ quan trọng đi từ bài toán Module – SVP worst – case về bài toán M – LWE mức trung bình, với phương pháp tiếp cận tương tự như cách mà Regev đã làm cho LWE gốc.

Công trình quy giảm đồ sộ này đóng vai trò như một bản cam kết vàng, đảm bảo chắc chắn rằng mọi nỗ lực nhằm phá vỡ hệ thống M – LWE đều sẽ đòi hỏi kẻ thù phải giải quyết thành công bài toán Module – SVP trong một trường hợp cấu trúc xấu nhất – một nhiệm vụ được toàn thể giới [khoa học máy tính](https://nhavan.vn/bai-viet/lich-su-mat-ma) thống nhất đánh giá là một điều hoàn toàn bất khả thi đối với bất kỳ một thuật toán cổ điển hay lượng tử nào được nhân loại biết đến ở thời điểm hiện tại.

Sự vững chãi của bằng chứng bảo mật này đã biến M – LWE trở thành ứng cử viên sáng giá nhất, đánh bại mọi đối thủ cạnh tranh như biến thể Learning With Rounding, để chính thức được lựa chọn làm trái tim cho nền tảng bảo mật Kyber, mở ra một kỷ nguyên mới cho ngành an toàn thông tin toàn cầu.

## Đánh giá toàn diện các thuật toán tấn công và phân tích giới hạn an ninh

Một hệ thống mật mã học chỉ thực sự chứng minh được giá trị sinh tồn của nó khi và chỉ khi nó có thể đứng vững trước mọi nỗ lực bẻ khóa điên cuồng nhất từ các thuật toán phân tích tinh vi do [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) tạo ra. Để có thể đưa ra một bản đánh giá chính xác và khách quan nhất về độ an toàn thực sự của các hệ thống mã hóa dựa trên nền tảng LWE, chúng ta không còn cách nào khác là phải đi sâu vào việc phân tích và thấu hiểu nguyên lý hoạt động của các thuật toán tấn công tốt nhất hiện đang tồn tại trên thế giới, cũng như nắm bắt được các ước tính thực nghiệm về chi phí tài nguyên khổng lồ cần thiết để triển khai chúng.

image: https://nhavan.org/anh/van/bai-toan-learning-with-errors-01.jpg

Các phương pháp tấn công này không chỉ đơn thuần là những dòng mã lập trình, mà chúng là kết tinh của [trí tuệ](https://nhavan.vn/bai-viet/lua-chon-thanh-cong) toán học và khả năng khai thác tối đa sức mạnh của phần cứng máy tính. Phần nội dung dưới đây sẽ lần lượt mổ xẻ ba hướng tấn công mang tính đe dọa cao nhất đối với sinh mệnh của LWE. Đầu tiên, chúng ta sẽ giáp mặt với thuật toán tấn công mạng lưới, đại diện bởi cỗ máy nghiền nát dữ liệu BKZ, vốn được xem là mối đe dọa thực tiễn và tốn kém nhất hiện nay.

Tiếp theo, các kỹ thuật tấn công đại số và thống kê sẽ được đưa lên bàn cân để làm rõ những giới hạn cố hữu của chúng khi đối mặt với không gian tham số khổng lồ của hệ thống.

Cuối cùng, và cũng là phần mang tính thời sự nhất, chúng ta sẽ đi tìm lời giải đáp cho một câu hỏi mang tính ám ảnh: Liệu sức mạnh vô song của các siêu máy tính lượng tử có thực sự là một tử huyệt đối với LWE như nó đã từng làm với các thuật toán [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) cổ điển hay không.

### Tấn công giảm mạng lưới và sức mạnh phân tích của thuật toán BKZ

Trong số tất cả các phương thức tấn công đã được giới chuyên gia công bố, hướng tiếp cận mang sức mạnh công phá khủng khiếp nhất và đe dọa trực tiếp nhất đối với sinh mệnh của bài toán LWE chính là kỹ thuật tấn công giảm mạng lưới. Nguyên lý hoạt động của kỹ thuật tấn công mạng lưới này cực kỳ tinh vi: Bắt đầu từ việc thu thập các mẫu dữ liệu LWE đang bay trên đường truyền, những kẻ tấn công sẽ tiến hành xây dựng nên một cấu trúc mạng lưới cụ thể mà ở bên trong không gian đó, vector bí mật s được ngụy trang để tương ứng với một vector có độ dài ngắn nằm bên trong mạng lưới đó, và sau cùng, chúng sẽ huy động toàn bộ sức mạnh của các thuật toán giảm mạng lưới để càn quét và tìm ra chiếc vector ngắn bí mật đó.

Giữ vai trò là một mũi nhọn tiên phong trong chiến lược này, thuật toán BKZ, được hai nhà toán học Schnorr và Euchner hợp tác phát triển lần đầu tiên vào năm 1994 và liên tục được cộng đồng cải tiến vô số lần sau đó, đã vươn lên trở thành thuật toán giảm mạng lưới mang tính thực tế và có hiệu quả phá hoại cao nhất.

Nhiều nhà toán học thuần túy thường đưa ra những luồng phản biện hoài nghi về khả năng hội tụ của BKZ trên các ma trận có số chiều cực lớn, cho rằng nó sẽ bị sa lầy vào các điểm cực tiểu cục bộ.

Mặc dù sự hoài nghi này là có căn cứ toán học, nhưng các phiên bản BKZ hiện đại đã được tích hợp thêm các kỹ thuật nhảy ngẫu nhiên cực kỳ tinh xảo, giúp thuật toán dễ dàng thoát khỏi các bẫy cực tiểu và tiếp tục quá trình tối ưu hóa một cách tàn nhẫn.

Cơ chế hoạt động của thuật toán BKZ vô cùng tinh vi: Nó vận hành bằng cách liên tục và lặp đi lặp lại việc áp dụng thuật toán tìm kiếm vector ngắn trên từng khối dữ liệu nhỏ có kích thước β của không gian cơ sở mạng lưới, từ đó dần dần tinh chỉnh và cải thiện chất lượng của cơ sở dữ liệu. Chi phí tài nguyên tính toán để có thể vận hành trơn tru thuật toán BKZ phụ thuộc một cách cực kỳ mạnh mẽ vào giá trị tham số kích thước khối β: Nếu kẻ tấn công quyết định gia tăng giá trị β để cải thiện chất lượng của kết quả giảm, thì ngay lập tức, chi phí tính toán dành cho thuật toán tìm kiếm vector ngắn trên khối không gian có kích thước β đó sẽ tăng vọt theo một cấp số mũ vô cùng khủng khiếp.

Để có thể ước tính được một cách tương đối chính xác chi phí vận hành của thuật toán BKZ khi nó tấn công vào bài toán LWE với các bộ tham số cụ thể, giới nghiên cứu phải dựa dẫm vào hai phương pháp kinh nghiệm: Phương pháp Giả định Chuỗi Hình học dùng để mô tả lại hành vi của cơ sở dữ liệu sau quá trình giảm BKZ, và việc ước tính mức chi phí SVP trong một không gian có số chiều β là xấp xỉ 2^(0.292β) phép tính.

Dựa trên những công thức tính toán phức tạp này, kết hợp với các bộ tham số thực tế của hệ thống Kyber – 1024, các nhà khoa học đã đưa ra kết luận rằng, mức kích thước khối β tối thiểu cần thiết để một cuộc tấn công có thể đạt được thành công là nằm trong khoảng từ 700 cho đến 800, tương ứng với một mức chi phí tài nguyên tính toán khổng lồ lên tới khoảng 2^219 phép tính.

Con số 2^219 này là một bức tường thành vật lý vượt xa một cách hoàn toàn so với ngưỡng giới hạn thực tế 2^128 mà nền khoa học công nghệ của [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) có thể chạm tới, qua đó khẳng định một cách chắc nịch sự an toàn tuyệt đối của LWE trước sức mạnh tấn công tàn bạo của BKZ.

### Sự thất bại của các kỹ thuật phân tích đại số và thống kê cổ điển

Bên cạnh sức mạnh cơ bắp của tấn công mạng lưới, các kỹ thuật tấn công đại số cũng được giới tin tặc xem như một thứ [vũ khí](https://nhavan.vn/bai-viet/tuyen-truyen-vu-khi) sắc bén cố gắng tìm cách giải quyết hệ thống phương trình LWE thông qua việc sử dụng các kỹ thuật đại số cấp cao như cơ sở Gröbner. Ý tưởng cốt lõi của phương pháp này là cố gắng biến đổi hệ phương trình LWE rối rắm thành một tập hợp các phương trình đa thức có cấu trúc đơn giản hơn để từ đó dễ dàng suy luận ra nghiệm.

Tuy nhiên, giới hạn chết người của phương pháp này lộ diện khi phải đối mặt với các hệ phương trình LWE hoạt động trên môi trường vành số nguyên modulo Zq: Quá trình biến đổi này sẽ trực tiếp dẫn hệ thống đến các bài toán Gröbner sở hữu một độ phức tạp tính toán bùng nổ theo cấp số mũ đối với các bộ tham số thực tế của hệ thống Kyber, khiến cho kỹ thuật tấn công này trên thực tế hoàn toàn không mang lại hiệu quả cao hơn so với việc tấn công càn quét mạng lưới.

Một số nhà giải tích số học đã từng [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) phản biện rằng việc kết hợp cơ sở Gröbner với các thuật toán học máy có thể giảm thiểu không gian tìm kiếm.

Tuy nhiên, các báo cáo thử nghiệm thực tế đã chứng minh rằng sự kết hợp này chỉ mang lại hiệu quả trên các hệ phương trình có số chiều cực thấp, và hoàn toàn bất lực khi phải đối diện với các ma trận khổng lồ của Kyber – 1024, nơi mà lượng bộ nhớ RAM cần thiết để lưu trữ các đa thức trung gian vượt quá tổng dung lượng bộ nhớ của toàn bộ mạng lưới internet toàn cầu gộp lại.

Song song với tấn công đại số, kỹ thuật tấn công phân biệt cũng là một hướng đi nguy hiểm khi nó [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) tìm mọi cách để phân biệt một cách trực tiếp giữa phân phối LWE và một phân phối đồng đều ngẫu nhiên mà không cần phải cất công đi tìm chính xác giá trị của vector s. Thuật toán BKW, ra đời từ tận năm 2003, là một ví dụ điển hình khi nó đã từng đạt được mục tiêu này với một độ phức tạp toán học xấp xỉ 2^(O(n/log n)), một con số tiệm cận tốt hơn rất nhiều so với kỹ thuật tấn công vét cạn thô bạo, nhưng chung quy lại nó vẫn chỉ là một độ phức tạp tăng theo cấp số mũ và chỉ thực sự phát huy hiệu quả khi lượng lỗi được tiêm vào là cực kỳ nhỏ nhặt so với giá trị q. Đứng trước bức tường tham số khổng lồ của hệ thống Kyber, thuật toán BKW già cỗi này hoàn toàn không thể hiện được bất kỳ một ưu thế hiệu quả nào khi đem ra so sánh với cỗ máy BKZ.

Thêm vào đó, một kỹ thuật tấn công nghịch chuyển do hai nhà khoa học Micciancio và Walter giới thiệu vào năm 2021 đã tạo ra một cơn chấn động nhỏ khi nó tìm cách khai thác cấu trúc của bài toán LWE nghịch chuyển. Trong một số báo cáo phân tích, kỹ thuật tấn công nghịch chuyển này được giới chuyên môn đánh giá là có tiềm năng hạ thấp độ an toàn tốt hơn so với BKZ khoảng từ 10 cho đến 20 bit bảo mật đối với một vài bộ tham số cụ thể.

Mặc dù cộng đồng chuyên gia an ninh mạng vẫn đang liên tục tiến hành phân tích để đo lường chính xác sức công phá của tấn công nghịch chuyển lên các tham số Kyber, nhưng các kết quả sơ bộ hiện tại cho thấy nó hoàn toàn không gây ra bất kỳ một mối đe dọa nghiêm trọng nào đến sinh mệnh bảo mật của Kyber – 1024, mà chỉ đơn thuần là một tín hiệu cảnh báo cho thấy các ước tính bảo mật ban đầu có thể sẽ cần phải được hệ thống tinh chỉnh lại đôi chút.

### Sự bất lực của điện toán lượng tử trước bức tường thành LWE

Một trong những câu hỏi mang tính chất thời đại và quan trọng nhất được đặt ra là: Liệu có tồn tại bất kỳ một thuật toán lượng tử nào trên thế giới có khả năng tấn công bài toán LWE với một hiệu suất cao hơn đáng kể so với các thuật toán sử dụng trên máy tính cổ điển hay không? [Câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) dứt khoát và rõ ràng nhất ở thời điểm hiện tại là một chữ không hoàn toàn.

Thuật toán phá mã Shor lừng danh, kẻ hủy diệt của hệ thống RSA, hoàn toàn không có đất dụng võ khi đối mặt với LWE, bởi lẽ cấu trúc của LWE không hề chứa đựng bất kỳ một cấu trúc chu kỳ ẩn nào để [thuật toán Shor](https://nhavan.vn/bai-viet/thuat-toan-shor) có thể bám vào và khai thác.

Trong khi đó, thuật toán Grover, một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) khét tiếng trong việc tăng tốc độ tìm kiếm không gian ngẫu nhiên theo tỷ lệ căn bậc hai, cũng gặp phải bế tắc, bởi vì việc tấn công vét cạn trên hệ thống LWE không chỉ đơn thuần là một bài toán tìm kiếm không gian ngẫu nhiên theo nghĩa đen đơn giản – nó thực chất đòi hỏi kẻ thù phải giải quyết trọn vẹn một bài toán mạng lưới siêu phức tạp mà thuật toán Grover hoàn toàn không thể mang lại bất kỳ một sự cải thiện tốc độ đáng kể nào.

Có một số quan điểm phản biện từ giới [vật lý lượng tử](https://nhavan.vn/bai-viet/vat-the-hanh-tinh) cho rằng năng lực của thuật toán Grover có thể được tối ưu hóa bằng các mạch lượng tử đa chiều, giúp ép chi phí vét cạn xuống mức thấp hơn.

Tuy nhiên, sự bù trừ về thời gian sửa lỗi lượng tử trên các máy tính lượng tử thực tế sẽ tiêu tốn toàn bộ lợi thế về tốc độ đó, biến cuộc tấn công LWE bằng Grover trở thành một dự án khoa học viễn tưởng không có tính khả thi về mặt [kinh tế](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam).

image: https://nhavan.org/anh/van/mat-ma-hoc-12.jpg

Mặc dù vậy, việc nghiên cứu và phát triển các thuật toán lượng tử chuyên biệt để giải quyết bài toán mạng lưới vẫn đang là một chủ đề vô cùng nóng bỏng và thu hút sự chú ý của giới khoa học. Đã có một số thuật toán lượng tử sơ khai được thiết kế dành cho việc tìm kiếm vector ngắn trong không gian con có khả năng cải thiện một chút hệ số hằng số nằm ở phần số mũ – lấy ví dụ, nó có thể kéo giảm từ mức 2^(0.292β) xuống còn 2^(0.265β) đối với thuật toán BKZ khi được kết hợp với bộ tìm kiếm lượng tử.

Sự cải thiện mang tính chất vi mô này đã làm sụt giảm mức bảo mật ước tính của hệ thống Kyber đi một khoảng từ 10 đến 15% khi được tính toán theo thang đo lôgarit – và đây cũng chính là lý do sâu xa giải thích tại sao giới chuyên gia lại ước tính mức bảo mật lượng tử của hệ thống Kyber – 1024 chỉ rơi vào khoảng 230 bit thay vì con số 256 bit hoàn hảo như mức độ bảo mật cổ điển.

Tuy nhiên, cần phải khẳng định mạnh mẽ rằng sự cải thiện này hoàn toàn không tạo ra bất kỳ một sự đột biến mang tính chất cách mạng nào – tuyệt đối không hề có một bước nhảy vọt thần kỳ nào biến một bài toán từ cực kỳ khó trở nên dễ dàng giải quyết giống hệt như cách mà thuật toán Shor đã từng làm với hệ thống mã hóa ECC.

Bất chấp mọi nỗ lực của công nghệ, bài toán LWE vẫn sừng sững như một ngọn núi không thể vượt qua, duy trì độ khó tăng theo cấp số mũ ngay cả khi phải đối mặt với những thuật toán lượng tử mạnh mẽ và tinh vi nhất mà nhân loại từng biết đến.

## Tầm quan trọng chiến lược và hệ sinh thái ứng dụng của LWE

Giá trị của bài toán LWE không chỉ dừng lại ở việc nó là nền tảng toán học duy nhất bảo vệ cho thuật toán Kyber, mà nó còn đóng vai trò như một mỏ neo vững chắc, nuôi dưỡng và phát triển cả một hệ sinh thái vô cùng rộng lớn bao gồm các nguyên thủy mật mã hậu lượng tử, trải dài từ các cơ chế mã hóa công khai, các hệ thống [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa) cho đến công nghệ mã hóa đồng cấu tối tân.

Sự linh hoạt trong cấu trúc toán học của LWE cho phép các kỹ sư phần mềm thoải mái nhào nặn và kiến tạo nên những giao thức bảo mật chưa từng có tiền lệ.

Phần cuối của bức tranh toàn cảnh này sẽ dẫn dắt chúng ta khám phá cách thức mà LWE được biến đổi thành một cỗ máy mã hóa thông tin mạnh mẽ, cách mà biến thể Module – LWE được tích hợp vào trong tiêu chuẩn chữ ký số CRYSTALS – Dilithium để đảm bảo tính toàn vẹn của dữ liệu toàn cầu. Cuối cùng, chúng ta sẽ được chiêm ngưỡng đỉnh cao của nghệ thuật mật mã học: Công nghệ mã hóa đồng cấu toàn phần, một công nghệ mang tính chất cách mạng cho phép thực hiện các phép tính phức tạp ngay trên nền tảng dữ liệu đã bị mã hóa, mở ra một chân trời mới cho điện toán đám mây [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep).

Tất cả những ứng dụng kỳ diệu này đều chia sẻ chung một bộ gen toán học mang tên Learning With Errors, minh chứng cho sức sống mãnh liệt và khả năng thích ứng tuyệt vời của một lý thuyết toán học thuần túy trong kỷ nguyên công nghệ số bùng nổ.

### Cơ chế mã hóa công khai dựa trên sự cân bằng của lỗi toán học

Sơ đồ [mã hóa thông tin](https://nhavan.vn/bai-viet/giao-thuc-hkdf) công khai mang cấu trúc đơn giản nhất được xây dựng từ nền tảng LWE hoạt động dựa trên một quy trình cực kỳ chặt chẽ: Chiếc khóa riêng của người dùng sẽ là một vector s nằm trong không gian Zq^n; trong khi đó, chiếc khóa công khai sẽ là một bộ đôi (A, b = As + e) với ma trận A nằm trong không gian Zq^(m×n) và e là một vector lỗi.

Để tiến hành thao tác mã hóa cho một bit dữ liệu μ, hệ thống sẽ thực hiện việc chọn ngẫu nhiên một vector x, sau đó tính toán ra hai giá trị c₁ và c₂ dựa trên các phép nhân ma trận phức tạp với khóa công khai; và khi tiến hành thao tác giải mã, người nhận sẽ sử dụng chiếc khóa riêng s của mình để thực hiện lệnh làm tròn giá trị c₂ trừ đi s nhân với c₁ nhằm mục đích khôi phục lại bit μ ban đầu.

Quá trình giải mã diễn ra một cách hoàn hảo và chính xác tuyệt đối là nhờ vào sự thật toán học rằng kết quả của c₂ trừ đi s nhân với c₁ sẽ tạo ra một biểu thức có chứa lượng lỗi e, và nếu như lượng lỗi này đủ nhỏ bé, phép tính làm tròn của hệ thống sẽ luôn luôn cho ra một kết quả khôi phục thông tin cực kỳ chuẩn xác.

Các nhà khoa học lý thuyết thông tin thường hay phản biện rằng việc chèn thêm các chuỗi vector ngẫu nhiên x vào bản mã sẽ làm gia tăng kích thước băng thông truyền tải lên gấp nhiều lần so với các hệ thống mã hóa khối.

Mặc dù sự gia tăng băng thông là không thể phủ nhận, nhưng đó là một khoản thuế bắt buộc phải trả để duy trì tính ngẫu nhiên của bản mã, đảm bảo rằng hai thông điệp giống hệt nhau khi được mã hóa sẽ sinh ra hai chuỗi bản mã hoàn toàn khác biệt, từ đó triệt tiêu mọi khả năng [phân tích tần suất](https://nhavan.vn/bai-viet/le-chiffre-indechiffrable) của kẻ thù.

Thuật toán Kyber đình đám thực chất chính là một phiên bản tinh chỉnh vô cùng phức tạp và tinh xảo được phát triển dựa trên ý tưởng cốt lõi này: Nó đã mạnh dạn thay thế không gian Zq truyền thống bằng module Rq^k, sử dụng các đa thức ngẫu nhiên đa chiều thay vì các ma trận ngẫu nhiên cồng kềnh, tích hợp cơ chế nén bản mã siêu việt để làm giảm thiểu tối đa kích thước dữ liệu, và cuối cùng là áp dụng một phép biến đổi toán học đặc biệt để đạt được cấp độ bảo mật cao nhất.

Dù có thay đổi thế nào đi chăng nữa, nguyên lý hoạt động sâu xa nhất của hệ thống vẫn được giữ nguyên vẹn như một chân lý: Hệ thống sẽ luôn thực hiện việc mã hóa thông tin bằng cách cộng thêm dữ liệu vào gần một tổ hợp tuyến tính của chiếc khóa công khai, và sau đó thực hiện việc giải mã thông tin bằng cách trừ đi một tổ hợp tính toán tương tự bằng cách sử dụng chiếc khóa riêng, hoàn toàn dựa dẫm vào đặc tính lượng lỗi nhỏ để đảm bảo kết quả cuối cùng đạt được một độ gần đúng vừa đủ để thuật toán làm tròn có thể thực thi nhiệm vụ của mình một cách hoàn hảo.

Sự thành công của Kyber không đến từ một phát minh toán học từ trên trời rơi xuống, mà nó là kết tinh của một quá trình tinh chỉnh kỹ thuật không mệt mỏi, nơi mà giới hạn của phần cứng và sự hoàn mỹ của toán học lý thuyết được dung hòa một cách xuất sắc nhất.

### Hệ thống chữ ký số CRYSTALS – Dilithium và ứng dụng của mạng lưới module

Bên cạnh lĩnh vực mã hóa văn bản, hệ thống chữ ký số CRYSTALS – Dilithium – một công nghệ đã được Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ chính thức công nhận và tiêu chuẩn hóa cùng thời điểm với thuật toán Kyber vào năm 2024 – cũng là một minh chứng hùng hồn cho sức mạnh của bài toán Module – LWE.

Công nghệ Dilithium thông minh sử dụng nền tảng Module – LWE để kiến tạo nên một sơ đồ cam kết toán học vững chắc, và song song đó, nó ứng dụng thêm bài toán Module – SIS để tự động tạo ra một chữ ký điện tử an toàn theo đúng mô hình Fiat – Shamir khắt khe: Người thực hiện ký số sẽ khởi tạo một cam kết ngẫu nhiên, sau đó nhận lại một thách thức [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) từ hàm băm, và cuối cùng là phản hồi lại bằng một gói dữ liệu phản hồi có khả năng được bất kỳ ai xác minh một cách công khai.

An ninh của toàn bộ hệ thống chữ ký số này hoàn toàn phụ thuộc vào độ khó vô biên của việc tìm kiếm một vector siêu ngắn nằm bên trong mạng lưới module – một bài toán anh em cùng chung một huyết thống với thuật toán Kyber nhưng lại được tiếp cận dưới một góc độ hoàn toàn khác biệt. Nhiều chuyên gia phản biện mã nguồn mở cho rằng việc sử dụng sơ đồ từ chối mẫu trong thuật toán tạo chữ ký của Dilithium có thể dẫn đến hiện tượng rò rỉ kênh kề về thời gian thực thi, tạo cơ hội cho kẻ thù đo đạc thời gian để suy luận khóa.

Để vá lại lỗ hổng này, các kỹ sư Dilithium đã buộc phải lập trình hàm ký số sao cho nó luôn chạy trong một khoảng thời gian hằng số cố định, bất chấp việc dữ liệu đầu vào là gì, từ đó dập tắt mọi hy vọng khai thác bằng phân tích kênh kề.

Mối lương duyên kỹ thuật sâu sắc giữa Kyber và Dilithium nằm ở chỗ cả hai hệ thống này đều chia sẻ chung một cấu trúc mạng lưới module đa chiều và hàng loạt các thành phần kỹ thuật cốt lõi khác, mang lại một lợi thế vô cùng lớn cho phép các lập trình viên có thể triển khai chia sẻ mã nguồn một cách cực kỳ hiệu quả và đồng bộ.

Trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) không xa, khi cơ chế xác thực danh tính lẫn nhau mang tính chất hậu lượng tử được bổ sung vào các giao thức bảo mật tiên tiến, thì công nghệ chữ ký số Dilithium hay FALCON sẽ vươn lên trở thành những sự lựa chọn thay thế mang tính chất tự nhiên và hoàn hảo nhất để bảo vệ mạng lưới internet.

### Biên giới công nghệ mã hóa đồng cấu và một tương lai an toàn tuyệt đối

Điểm đến cuối cùng và cũng là ứng dụng mang tính chất tinh vi, mạnh mẽ và đột phá nhất của bài toán LWE chính là công nghệ mã hóa đồng cấu toàn phần (FHE): Một khả năng kỳ diệu cho phép hệ thống máy tính có thể tiến hành tính toán trực tiếp ngay trên các dữ liệu đã bị mã hóa mà không bao giờ cần phải thực hiện bước giải mã.

Công nghệ FHE đỉnh cao này mang lại khả năng cho phép một máy chủ trung tâm có thể tùy ý xử lý các khối dữ liệu vô cùng nhạy cảm của người tiêu dùng mà không bao giờ có cơ hội nhìn thấy được phần dữ liệu gốc, mở ra hàng loạt các ứng dụng thực tiễn trong mảng điện toán đám mây siêu bảo mật, xử lý truy vấn cơ sở dữ liệu riêng tư và vô vàn các bài toán nan giải về [quyền riêng tư](https://nhavan.vn/bai-viet/rieng-tu-ai) cá nhân khác.

Năm 2009, nhà khoa học Craig Gentry đã làm chấn động thế giới khi ông chứng minh được tính khả thi của một hệ thống FHE đầy đủ thông qua việc ứng dụng sức mạnh của mạng lưới lý tưởng.

Các nền tảng FHE thực tế và hiện đại nhất ngày nay – bao gồm các hệ thống BFV, BGV và CKKS – đều đang được xây dựng hoàn toàn dựa trên cấu trúc vững chắc của Ring – LWE hay Module – LWE. Có những quan điểm phản biện cho rằng độ nhiễu toán học sẽ tăng vọt theo cấp số nhân sau mỗi phép nhân đồng cấu, khiến cho bản mã nhanh chóng trở nên vô dụng.

May mắn thay, kỹ thuật bootstrapping của Gentry đã giải quyết trọn vẹn vấn đề này bằng cách liên tục làm sạch nhiễu của bản mã ngay trong không gian mã hóa, giúp cho các phép tính đồng cấu có thể kéo dài vô tận.

Quy giảm worst – case của LWE đóng vai trò như một bản cam kết vàng, đảm bảo một cách tuyệt đối rằng các nền tảng FHE dựa trên LWE luôn sở hữu một nền tảng bảo mật lý thuyết thuộc hàng mạnh mẽ nhất mà nhân loại đang có – vượt xa và đánh bại mọi hệ thống mật mã truyền thống đang hiện hữu.

Dù cho tốc độ xử lý của FHE dựa trên LWE hiện tại vẫn còn tỏ ra cực kỳ chậm chạp và ì ạch so với các phép tính toán thông thường (chậm hơn khoảng từ 1000 cho đến 1.000.000 lần tùy thuộc vào từng loại ứng dụng cụ thể) và nó vẫn đang là một mảnh đất nghiên cứu vô cùng màu mỡ, nhưng chính sự tồn tại có thật của FHE đã là một minh chứng hùng hồn nhất cho thấy rằng LWE không chỉ đơn thuần là một bài toán khó giải, mà nó thực sự là một cấu trúc toán học chứa đựng sự phong phú vô biên, đủ sức để các nhà khoa học kiến tạo nên những nguyên thủy mật mã mang tính chất cao cấp và vĩ đại nhất của nhân loại.

Learning With Errors thực sự là một trong những phát hiện mang đậm tính lý thuyết và đóng vai trò quan trọng bậc nhất trong biên niên sử của ngành mật mã học thập niên 2000 – 2010: Từ một bài toán mang vẻ bề ngoài cực kỳ đơn giản – một hệ phương trình tuyến tính được tiêm vào một lượng lỗi nhỏ bé – nó đã hóa thân thành một con quái vật có độ khó gắn liền chặt chẽ với bài toán mạng lưới worst – case, một thế lực mà chưa có bất kỳ một thuật toán lượng tử nào được nhân loại biết đến có khả năng giải quyết một cách hiệu quả.

Từ những trang tài liệu đặc tả sơ khai của Regev vào năm 2005 cho đến hệ thống CRYSTALS – Kyber tối tân được NIST chính thức tiêu chuẩn hóa vào năm 2024, đó là một hành trình dài hai thập kỷ đầy mồ hôi và nước mắt đi từ lý thuyết mật mã trừu tượng vươn tới các ứng dụng thực tiễn để bảo vệ an toàn cho hàng tỷ [cuộc trò chuyện](https://nhavan.vn/bai-viet/tro-chuyen-cuoi-doi) trên không gian mạng – một bản anh hùng ca vĩ đại nhất minh chứng cho việc toán học thuần túy đã chuyển mình để trở thành công cụ bảo mật quan trọng và sắc bén nhất của thời đại kỹ thuật số.

image: https://nhavan.org/anh/van/mat-ma-hoc-10.jpg