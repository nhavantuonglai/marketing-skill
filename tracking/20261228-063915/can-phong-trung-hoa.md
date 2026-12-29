---
pubDatetime: 2027-01-05T10:10:00Z
title: Căn phòng Trung Hoa, cú pháp, vector nhúng và bài toán neo ký hiệu
description: Não người và mạng Transformer khác nhau ở cấu trúc thời gian, khả năng học và thân thể. Bài viết phân tích rõ cơ chế, bằng chứng, phản biện và giới hạn.
image: https://nhavan.org/anh/van/can-phong-trung-hoa-01.jpg
tags:
  - tri tue nhan tao
  - ai
  - can phong trung hoa
  - cu phap
  - vector
  - bai toan neo ky hieu
  - neo ky hieu
  - nguyen dan nguyen
author: nguyen dan nguyen
---

_Căn phòng Trung Hoa còn đúng với mô hình ngôn ngữ lớn? Phân tích vector nhúng, cơ chế tự chú ý, bài toán neo ký hiệu để biết máy hiểu đến đâu và vì sao._

## Căn phòng Trung Hoa là gì?

Căn phòng Trung Hoa là thí nghiệm tưởng tượng do John Searle (1932 – 2025) công bố năm 1980 để chất vấn một niềm tin lớn: Chỉ cần chạy đúng chương trình, máy tính sẽ thật sự hiểu. Hơn 4 thập niên sau, các [mô hình ngôn ngữ lớn](https://nhavan.vn/bai-viet/nghe-thuat-ai) có thể viết luận, giải toán, dịch thơ và trò chuyện trôi chảy đến mức câu hỏi ấy không còn là trò chơi trí tuệ của giới triết học. Người dạy học phải quyết định nên tin lời giải thích của máy đến đâu. Người viết phải suy nghĩ lại về quyền tác giả. Doanh nghiệp phải xác định ai chịu trách nhiệm khi một câu trả lời nghe rất hợp lý lại sai hoàn toàn. Đằng sau các lựa chọn thực tiễn đó là một vấn đề nền tảng: Thao tác trên ký hiệu có đủ để tạo ra ý nghĩa hay không?

Bài viết đặt [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) của Searle và _bài toán neo ký hiệu_ (symbol grounding problem) do Stevan Harnad (1945) nêu năm 1990 cạnh hai thành phần cốt lõi của kiến trúc hiện đại là vector nhúng (embedding) và cơ chế tự chú ý (self–attention). Luận điểm trung tâm gồm 3 ý:

– Thứ nhất, mô hình hiện đại cho thấy thao tác hình thức có thể tạo ra một cấu trúc quan hệ giữa các khái niệm phong phú hơn rất nhiều so với hình dung thông thường về một quyển sổ luật.

– Thứ hai, sự phong phú về cấu trúc tự nó chưa chứng minh rằng ký hiệu đã nối được với thế giới, càng chưa chứng minh có [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) chủ quan.

– Thứ ba, _hiểu_ không phải một công tắc chỉ có hai trạng thái, mà là tên gọi chung cho nhiều năng lực cần được xét riêng.

Phương pháp được sử dụng là phân tích khái niệm, đối chiếu kiến trúc và khảo sát các phản biện. Bài viết không tìm cách tuyên bố bên nào thắng, mà xác định mỗi lập luận chứng minh được điều gì, bỏ ngỏ điều gì và cần thêm loại bằng chứng nào.

## Từ quyển sổ luật đến phép nhân ma trận

Muốn biết công nghệ mới có làm thay đổi một lập luận cũ hay không, trước hết phải phát biểu đúng lập luận ấy. Nhiều [cuộc tranh luận](https://nhavan.vn/bai-viet/van-de-tranh-cai) đi lạc vì gán cho Searle những điều ông không khẳng định, chẳng hạn rằng máy móc không bao giờ có thể suy nghĩ, hoặc rằng chương trình máy tính không thể làm được việc gì thông minh. Đối tượng phê phán của ông hẹp hơn: quan niệm _trí tuệ nhân tạo mạnh,_ theo đó việc thực thi một chương trình thích hợp tự nó đã đủ để có tâm trí. Cũng cần tách kiến trúc mô hình ngôn ngữ thành từng lớp, bởi mỗi lớp đặt ra một câu hỏi khác nhau. Mã số đầu vào liên quan đến tính tùy tiện của ký hiệu. Vector nhúng liên quan đến quan hệ giữa các đơn vị ngôn ngữ. Cơ chế tự chú ý liên quan đến vai trò của ngữ cảnh. Phần này đi theo đúng trình tự đó: Dựng lại lập luận gốc, xem cách ngôn ngữ trở thành hình học, rồi xét xem cơ chế tính toán theo ngữ cảnh có biến cú pháp thành ngữ nghĩa hay không. Sơ đồ dưới đây tóm lược sự đối ứng.

| Căn phòng Trung Hoa | Mô hình ngôn ngữ lớn |
|---|---|
| Mảnh giấy chữ Hán | Đơn vị từ (token) và mã số |
| Quyển sổ luật | Kiến trúc và trọng số đã học |
| Người làm theo luật | Phần cứng thực thi phép tính |
| Giấy nháp | Biểu diễn trung gian theo ngữ cảnh |
| Mảnh giấy trả ra | Đơn vị từ được sinh ra tiếp theo |

image: https://nhavan.org/anh/van/can-phong-trung-hoa-04.jpg

### Lập luận của Searle, điều được khẳng định và điều còn bỏ ngỏ

Trong phiên bản quen thuộc, một người chỉ biết tiếng Anh ngồi trong phòng đầy những hộp ký hiệu chữ Hán, kèm một quyển chỉ dẫn cách xử lý chúng. Người bên ngoài đưa vào các câu hỏi; người bên trong đối chiếu hình dạng ký hiệu, làm theo chỉ dẫn và đưa ra các [câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) khiến bên ngoài tin rằng trong phòng có người thạo tiếng Trung. Thế nhưng anh ta không biết ký hiệu nào chỉ con ngựa, ký hiệu nào chỉ nỗi buồn. Searle suy ra: Nếu làm đúng chương trình mà người này vẫn không hiểu, thì một máy tính chỉ dựa vào việc chạy chương trình đó cũng không hiểu. Lập luận có thể tóm thành 4 bước. Thứ nhất, chương trình được định nghĩa thuần túy bằng cú pháp. Thứ hai, tâm trí có nội dung ngữ nghĩa. Thứ ba, cú pháp tự thân không cấu thành và cũng không đủ để tạo ra ngữ nghĩa. Thứ tư, do đó việc chạy chương trình không đủ để tạo ra tâm trí. Toàn bộ sức nặng nằm ở tiền đề thứ ba, còn căn phòng là công cụ giúp người đọc cảm nhận tiền đề ấy bằng trực giác. Ai chấp nhận trực giác sẽ thấy kết luận gần như hiển nhiên; ai nghi ngờ nó sẽ cho rằng thí nghiệm đã giả định sẵn điều cần chứng minh.

image: https://nhavan.org/anh/van/can-phong-trung-hoa-01.jpg

Một bản truyện tranh về thí nghiệm này, do Daniel Dennett (1942 – 2024) đặt hàng và Neil Cohn (1980) vẽ, diễn đạt xung đột ấy rất cô đọng. Theo mô tả trong tài liệu gốc của bài viết, khung tranh ở giữa cho thấy chữ Hán đối với người trong phòng chỉ là những nét nguệch ngoạc. Khung cuối đảo ngược tình thế bằng câu hỏi: _Điều gì khiến cô nghĩ rằng tôi hiểu tiếng Anh?_ Câu hỏi chạm đúng vào vấn đề tâm trí của người khác. Chúng ta không quan sát trực tiếp được sự hiểu trong đầu bất kỳ ai; ta suy ra nó từ lời nói, hành động và sự tương đồng giữa họ với mình. Nếu hành vi là bằng chứng đủ cho [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa), vì sao nó không đủ cho máy? Searle có thể đáp rằng với con người, ta còn biết họ sở hữu bộ não có những năng lực nhân quả sinh ra ý thức. Người theo thuyết chức năng (functionalism) lại cho rằng điều quyết định là tổ chức chức năng, không phải chất liệu carbon hay silicon. Câu hỏi trong tranh vì thế không giải quyết tranh luận, nhưng buộc mỗi bên phải nói rõ tiêu chuẩn của mình.

Một điểm dễ nhầm cần được đính chính: quyển sổ của Searle không nhất thiết là một bảng tra cứu tĩnh, mỗi câu hỏi ứng với một câu trả lời soạn sẵn. Nó đại diện cho một chương trình bất kỳ, có thể có nhiều bước, có ghi nhớ trung gian và phức tạp tùy ý. Lập luận về bảng tra cứu khổng lồ gắn rõ hơn với Ned Block (1942), người năm 1981 tưởng tượng một máy chứa sẵn mọi cuộc đối thoại hợp lý để chứng minh rằng hành vi giống người chưa đủ bảo đảm trí tuệ. Phân biệt này rất quan trọng. Nếu cho rằng Searle chỉ công kích bảng tra cứu, ta sẽ dễ kết luận rằng mạng neuron đã vượt qua ông chỉ vì nó không tra bảng. Thực ra Searle chủ ý làm cho lập luận áp dụng được với mọi chương trình, dù đơn giản hay tinh vi. Điều mô hình hiện đại thay đổi là _trực giác_ của [người quan sát](https://nhavan.vn/bai-viet/kinh-nghiem-song-con): khó hình dung một thứ biết suy luận, tự sửa lỗi và nắm ẩn dụ lại chỉ là việc lật trang sổ. Thay đổi trực giác là đáng kể, nhưng chưa phải bác bỏ tiền đề. Muốn bác bỏ, cần chỉ ra cơ chế nào khiến một quá trình tính toán có nội dung, chứ không chỉ cho thấy quá trình ấy phức tạp đến mức nào.

### Mã số và vector nhúng, khi ký hiệu rời rạc trở thành hình học quan hệ

Trước khi đi vào mạng neuron, văn bản được bộ tách từ (tokenizer) chia thành các đơn vị từ (token), có thể là một từ, một phần của từ, một dấu câu hoặc thậm chí vài byte. Mỗi đơn vị được gán một số nguyên định danh. Những cụm như _đau đớn_ hay _ánh nắng_ khi đến mô hình thuần văn bản không mang theo cảm giác rát da hay sắc vàng buổi chiều; chúng là một dãy chỉ số. Bản thân con số cũng không chứa nghĩa: Đơn vị mang số 500 không vì thế mà gần nghĩa với đơn vị mang số 501. Đến đây sự tương đồng với những mảnh giấy chữ Hán lùa qua khe cửa rất rõ. Tuy nhiên, cần thận trọng để không suy diễn quá mức. Văn bản trên màn hình người đọc, xung điện trong dây thần kinh thính giác hay chuỗi mã của một tệp ghi âm cũng đều không tự mang nghĩa nếu tách khỏi hệ thống xử lý chúng. Việc đầu vào là con số vì vậy chưa đủ để kết luận rằng toàn hệ thống không hiểu. [Câu hỏi](https://nhavan.vn/bai-viet/song-cung-cau-hoi) đúng hơn là: Sau khi tiếp nhận các chỉ số ấy, hệ thống tổ chức chúng ra sao, sự tổ chức đó phản ánh điều gì, và nó có liên hệ gì với những thứ nằm ngoài văn bản. Ba câu hỏi này tương ứng với ba tầng phân tích tiếp theo.

Bước tổ chức đầu tiên là ánh xạ mỗi mã số vào một vector trong không gian hàng trăm đến hàng nghìn chiều, ký hiệu là $\mathbb{R}^d$. Ý tưởng nền tảng là giả thuyết phân bố (distributional hypothesis), gắn với Zellig Harris (1909 – 1992) và John Rupert Firth (1890 – 1960). Firth tóm lược rằng ta nhận biết một từ qua những từ thường đi cùng nó. Trong quá trình huấn luyện, các đơn vị có vai trò ngữ cảnh giống nhau có xu hướng được biểu diễn gần nhau. _Mèo_ và _hổ_ thường xuất hiện cạnh những từ về móng vuốt, săn mồi, lông; _gạch_ đi cùng tường, vữa, xây dựng. Từ đó hình thành một bản đồ quan hệ mà không ai phải biên soạn bằng tay. Đây là khác biệt lớn so với nhiều hệ thống ký hiệu cổ điển, nơi quan hệ _hổ thuộc họ mèo_ phải được con người khai báo thành luật. Cần lưu ý rằng trong mô hình hiện đại, vector nhúng ban đầu chỉ là điểm xuất phát. Một từ tiếng Việt có thể bị chia thành nhiều đơn vị, và nghĩa thường chỉ định hình sau khi thông tin được pha trộn qua nhiều tầng tính toán. Nói _mỗi từ có một điểm mang trọn nghĩa_ là cách đơn giản hóa hữu ích cho người mới học, nhưng không chính xác về kỹ thuật.

Ví dụ nổi tiếng nhất về hình học ngữ nghĩa là phép tính:

image: https://nhavan.org/anh/van/cong-thuc-toan-hoc-10.jpg

Phép tính này được phổ biến qua các nghiên cứu năm 2013 của Tomas Mikolov (1982) và cộng sự về vector từ tĩnh, ra đời trước các mô hình ngôn ngữ lớn hiện nay. Nó gợi ý rằng một số quan hệ như giới tính hay vai trò có thể tương ứng gần đúng với các hướng trong không gian. Tuy vậy, đây không phải định luật. Cách đánh giá thông thường loại chính các từ đầu vào khỏi danh sách đáp án, và nhiều quan hệ khác không tuân theo phép cộng trừ gọn gàng như thế; Tal Linzen đã chỉ ra giới hạn này năm 2016. Ví dụ cũng cho thấy một hệ quả [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai): Nếu văn bản huấn luyện thường gắn một nghề với một giới, hình học có thể ghi lại cả định kiến đó. Bản đồ quan hệ do vậy không phải bản sao trung lập của thế giới, mà là dấu vết thống kê của cách một tập hợp người viết đã nói về thế giới. Người làm nội dung, giáo viên và người học đều chịu tác động: Câu trả lời trôi chảy có thể mang theo giả định chưa được kiểm tra. Nếu dữ liệu khác đi, chẳng hạn chủ yếu gồm văn bản tiếng Việt thuộc nhiều vùng miền, bản đồ khái niệm cũng có thể khác đi.

### Cơ chế tự chú ý, quyển sổ luật biết đọc ngữ cảnh

Kiến trúc Transformer do Ashish Vaswani và cộng sự giới thiệu năm 2017 đưa cơ chế tự chú ý vào vị trí trung tâm. Mỗi biểu diễn đầu vào được chiếu thành 3 vector: Truy vấn (query, ký hiệu $Q$), khóa (key, $K$) và giá trị (value, $V$). Công thức cơ bản là:

image: https://nhavan.org/anh/van/cong-thuc-toan-hoc-01.jpg

Tích $QK^{T}$ đo mức tương hợp giữa truy vấn và khóa; phép chia cho $\sqrt{d_k}$ giữ giá trị ở quy mô ổn định; hàm softmax biến điểm số thành các trọng số có tổng bằng 1; sau đó các vector giá trị được trộn theo trọng số ấy. Hãy xét chữ _đường_ trong _ly cà phê ít đường_ và _đi lạc giữa đường phố._ Trong câu đầu, thông tin từ _cà phê_ và _ít_ góp phần đẩy biểu diễn về phía chất tạo ngọt; trong câu sau, _đi lạc_ và _phố_ đẩy nó về phía lối đi. Với mô hình sinh văn bản, mỗi vị trí thường chỉ được nhìn các vị trí đứng trước và chính nó, không nhìn các đơn vị chưa xuất hiện. Nhiều đầu chú ý hoạt động song song, rồi được nối tiếp bởi mạng truyền thẳng và nhiều tầng chồng lên nhau. Nghĩa theo ngữ cảnh là kết quả của toàn bộ chuỗi biến đổi này, không phải của riêng công thức trên.

Cách nói _Transformer thay sổ luật tĩnh bằng sổ luật động_ cần được hiểu đúng. Khi mô hình đã huấn luyện xong và đang trả lời, trọng số thường được giữ nguyên, quy tắc tính toán cũng không đổi. Thứ thay đổi theo từng câu là ma trận mức độ chú ý và các biểu diễn trung gian. Nói cách khác, _luật cố định_ sinh ra _hành vi linh hoạt._ Điều này không hề xa lạ: quy tắc cờ vua cố định nhưng số ván cờ gần như vô tận. So với hệ thống dựa trên các câu lệnh _nếu – thì_ viết tay, khác biệt thực sự nằm ở chỗ quy luật được học từ dữ liệu, phân tán trong hàng tỷ tham số và cho phép khái quát sang những câu chưa từng gặp. Ngoài ra, đầu ra có thể không giống nhau giữa các lần chạy vì người vận hành thường lấy mẫu ngẫu nhiên từ phân bố xác suất, dù phần lõi tính xác suất về nguyên tắc là tất định, ngoại trừ những sai lệch nhỏ do phần cứng. Sự linh hoạt này giải quyết rất tốt nhiều trường hợp đa nghĩa, nhưng vẫn có thể [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung) khi ngữ cảnh mơ hồ, khi dữ liệu thiên lệch hoặc khi câu hỏi đòi hỏi thông tin không có trong đầu vào lẫn trong những gì mô hình đã học.

Vậy cơ chế tự chú ý có làm Căn phòng Trung Hoa sụp đổ không? Về nguyên tắc, mọi phép nhân, cộng và hàm softmax đều có thể được con người thực hiện bằng bút chì, dù mất thời gian không tưởng. Người trong phòng nhận các số, làm phép tính theo trọng số rồi trả ra mã số của đơn vị tiếp theo mà vẫn không biết mình đang viết về cà phê hay đường phố. Searle từng mở rộng thí nghiệm thành _Phòng tập thể dục Trung Hoa_ (Chinese Gym), trong đó nhiều người phối hợp mô phỏng một mạng kết nối, để đáp lại những người cho rằng mạng neuron khác chương trình tuần tự; ông cho rằng không ai trong phòng tập nhờ đó mà hiểu tiếng Trung. Nếu áp dụng cho Transformer, ta được kết luận tương tự. Tuy nhiên, người phản đối có thể hỏi: vì sao trải nghiệm của từng người thực hiện phép tính lại quyết định trải nghiệm của hệ thống được tạo nên từ các phép tính ấy? Thay đổi quy mô và tốc độ không tự động tạo ra ngữ nghĩa, nhưng việc một người không cảm thấy gì cũng không tự động chứng minh toàn bộ tổ chức không có gì. Đây là chỗ thí nghiệm tưởng tượng nhường lại cho một tranh luận về tiêu chuẩn, sẽ được xét ở phần phản biện.

## Bài toán neo ký hiệu, vector có chạm tới thế giới?

Nếu phần trước hỏi liệu thao tác hình thức có đủ cho sự hiểu, thì bài toán của Harnad hỏi cụ thể hơn: Điều gì làm cho một ký hiệu _nói về_ một thứ gì đó, thay vì chỉ nói về các ký hiệu khác? Đây là cầu nối từ trực giác triết học sang một yêu cầu có thể khảo sát bằng thiết kế hệ thống. Một mô hình biết rằng _táo_ thường đi với _đỏ,_ _ngọt,_ _vỏ_ đã nắm được nhiều quan hệ; nhưng quan hệ giữa từ với từ khác quan hệ giữa từ với quả táo trên bàn. Phân biệt này dẫn đến 3 [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de). Thứ nhất, một mạng lưới ký hiệu khép kín có thể tự cấp nghĩa cho mình không. Thứ hai, các tính chất toán học của không gian vector, đặc biệt là khả năng xoay tọa độ, cho ta biết điều gì. Thứ ba, khi bổ sung máy ảnh, âm thanh và cánh tay robot, vòng khép kín đã được mở đến đâu. Phần này lần lượt xử lý 3 vấn đề, đồng thời tách các nghĩa khác nhau của từ _neo_ vốn thường bị trộn lẫn.

### Từ điển đơn ngữ khép kín và vòng quay của ký hiệu

Harnad đề nghị hình dung một người phải học tiếng Trung như ngôn ngữ đầu tiên, trong tay chỉ có một quyển từ điển Trung – Trung, không tranh minh họa, không ai chỉ vào đồ vật. Tra một mục, người ấy nhận được định nghĩa gồm những chữ chưa biết; tra tiếp các chữ đó lại gặp thêm những chữ chưa biết khác. Việc tra cứu có thể kéo dài mãi theo kiểu ngồi đu quay: Đi qua hết ký hiệu này đến ký hiệu khác mà không bao giờ bước xuống đất. Điều Harnad muốn tìm là cách để nghĩa của một hệ thống ký hiệu trở thành _nội tại_ đối với chính hệ thống, thay vì sống nhờ vào cách người ngoài diễn giải. Đề xuất của ông là một số ký hiệu cơ sở phải được neo vào năng lực phân biệt và nhận dạng sự vật thông qua cảm giác; các ký hiệu phức hợp sau đó mới được ghép từ những ký hiệu đã neo. Chẳng hạn, nếu đã nhận ra _ngựa_ và _sọc,_ người học có thể hiểu mô tả _ngựa có sọc_ trước khi nhìn thấy ngựa vằn. Ngôn ngữ nhờ vậy truyền được tri thức mới, nhưng chỉ sau khi đã có vốn liếng ban đầu không đến từ định nghĩa.

Vector nhúng làm phép ẩn dụ này vừa mạnh hơn vừa phức tạp hơn. Một mô hình thuần văn bản không chỉ có vài dòng định nghĩa cho mỗi từ mà học từ hàng nghìn tỷ lần đồng xuất hiện, qua đó nắm được cách [từ ngữ](https://nhavan.vn/bai-viet/trao-doi-von-tu) tham gia vào câu hỏi, lập luận, truyện kể, chỉ dẫn và cuộc trò chuyện. Có thể gọi nó là quyển từ điển đơn ngữ nhiều chiều, song quyển từ điển này ghi lại cách con người sử dụng ngôn ngữ để mô tả thế giới, không chỉ ghi các định nghĩa. Cấu trúc ấy đôi khi phản ánh cấu trúc bên ngoài. Nghiên cứu của Mostafa Abdou và cộng sự năm 2021 cho thấy biểu diễn các từ chỉ màu trong một số mô hình văn bản có tương ứng một phần với cấu trúc không gian màu cảm nhận. Wes Gurnee và Max Tegmark năm 2023 cũng tìm thấy những biểu diễn liên quan đến vị trí địa lý và thời gian có thể giải mã tuyến tính. Dù vậy, tương ứng cấu trúc (structural correspondence) chưa đồng nghĩa với tham chiếu. Một bản vẽ có hình dạng giống bờ biển chỉ trở thành bản đồ khi được liên hệ và sử dụng theo cách thích hợp. Câu hỏi còn lại là chính hệ thống có dùng sự tương ứng ấy để hướng hành vi về thế giới hay không.

Lập luận từ điển khép kín có 2 giới hạn cần được nêu rõ. Một mặt, mô hình thuần văn bản không hoàn toàn cô lập khỏi thế giới: Dữ liệu của nó do những người có thân thể viết ra khi đang quan sát, hành động, đau đớn và thương yêu. Sau huấn luyện ban đầu, nhiều mô hình còn được tinh chỉnh bằng phản hồi của con người, người dùng liên tục đính chính, và một số hệ thống có thể gọi công cụ tìm kiếm hay đọc cảm biến. Có thể lập luận rằng chuỗi nhân quả này truyền một phần khả năng tham chiếu vào hệ thống, giống như ta vẫn nói về một nhân vật [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) chưa từng gặp nhờ chuỗi truyền đạt của người khác. Mặt khác, sự truyền đạt ấy có thể chỉ cho thấy nghĩa được _vay mượn:_ Câu chữ có nghĩa đối với người đọc vì chúng kế thừa thói quen của cộng đồng, nhưng chưa chắc có nghĩa đối với mô hình. Người theo Harnad sẽ nhấn mạnh rằng hệ thống phải tự phân biệt được đối tượng. Người theo quan điểm ngoại tại về nghĩa lại cho rằng tham chiếu vốn dựa nhiều vào cộng đồng ngôn ngữ, như Hilary Putnam (1926 – 2016) đã lập luận về sự phân công lao động ngôn ngữ. Vì thế, kết luận chắc chắn nhất là phép ẩn dụ đặt ra một thách thức, chứ chưa tự giải quyết được nó.

### Toán học chứng minh được phép xoay trực giao đến đâu?

Xét ma trận trực giao $R$ thỏa mãn $R^{T}R=I$. Với hai vector $q$ và $k$ bất kỳ, ta có:

image: https://nhavan.org/anh/van/cong-thuc-toan-hoc-02.jpg

Như vậy, nếu mọi truy vấn và khóa cùng được xoay, mọi tích vô hướng được giữ nguyên, do đó điểm chú ý không đổi. Có thể mở rộng ý tưởng: xoay không gian biểu diễn, đồng thời điều chỉnh ngược các ma trận trọng số đọc vào và ghi ra không gian ấy, để hành vi bên ngoài không thay đổi. Tọa độ thứ nhất, thứ hai hay thứ 500 vì vậy không nhất thiết mang một ý nghĩa riêng. Thông tin có thể nằm ở các hướng, khoảng cách tương đối và cách những phép biến đổi phía sau sử dụng chúng. Tuy nhiên, tài liệu gốc phát biểu rằng cả mạng vẫn hoạt động y hệt sau một phép xoay bất kỳ, và điều đó cần thêm điều kiện. Nhiều mô hình có các thành phần xử lý theo từng tọa độ, chẳng hạn chuẩn hóa theo tầng (layer normalization) với hệ số riêng cho mỗi chiều, hay hàm kích hoạt phi tuyến trong mạng truyền thẳng. Một phép xoay tùy ý không tự động đi qua được những phép toán này. Tính bất biến đúng tuyệt đối cho tích vô hướng, và chỉ đúng cho toàn mạng khi kiến trúc cho phép bù trừ mọi thay đổi tương ứng.

Dù chỉ đúng có điều kiện, phép xoay vẫn là công cụ sư phạm tốt. Nó cho thấy các con số tọa độ không tự thân chỉ vào quả táo, con mèo hay nỗi buồn. Hai hệ thống có thể mang những con số hoàn toàn khác nhau nhưng tổ chức quan hệ giống nhau và hành xử như nhau. Đó là đẳng cấu cấu trúc (structural isomorphism). Nhưng từ đây không thể suy ra ngay rằng hệ thống không có ngữ nghĩa. Giả sử ta đổi cách [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) hoạt động của các tế bào thần kinh trong một mô hình toán học về não, đồng thời sửa tương ứng mọi kết nối để hành vi giữ nguyên; việc mã số có thể thay đổi cũng không chứng minh rằng người ấy không nhìn thấy quả táo. Tính tùy ý của cách ghi khác với sự vắng mặt của quan hệ nhân quả với đối tượng. Khi xoay không gian bên trong, ta vẫn giữ nguyên mối nối giữa đầu vào và đầu ra. Nếu đầu vào là hình ảnh từ máy ảnh, mối nối với ánh sáng vẫn còn; nếu chỉ là văn bản, câu hỏi về neo vẫn còn. Phép xoay do đó chỉ ra _nghĩa không nằm ở từng tọa độ,_ chứ không quyết định _nghĩa có nằm ở tổ chức toàn hệ thống và quan hệ với môi trường hay không._

Phân biệt trên giúp tránh 2 cực đoan thường gặp khi giảng dạy. Cực đoan thứ nhất xem vector như _nghĩa được số hóa,_ như thể chỉ cần mở mô hình, tìm đúng tọa độ là đọc được khái niệm. Thực tế, các nghiên cứu diễn giải cơ chế (mechanistic interpretability) cho thấy một đặc trưng thường phân bố trên nhiều chiều, còn một chiều có thể tham gia nhiều đặc trưng. Cực đoan thứ hai xem mọi con số đều vô nghĩa nên không cần nghiên cứu bên trong. Thực tế, người ta đã xác định được một số hướng biểu diễn mà khi can thiệp vào, hành vi của mô hình thay đổi theo cách dự đoán được. Đây là bằng chứng nhân quả mạnh hơn tương quan đơn thuần, vì nó cho thấy cấu trúc bên trong thật sự được sử dụng. Tuy vậy, sử dụng một biến bên trong để tính toán chưa đủ để khẳng định biến đó tham chiếu đến sự vật bên ngoài, càng chưa nói được gì về cảm nhận. Nếu bối cảnh nghiên cứu là đánh giá độ an toàn, việc tìm thấy hướng biểu diễn có thể đã rất hữu ích. Nếu bối cảnh là triết học tâm trí, cần thêm lý thuyết về nội dung biểu tượng để giải thích vì sao trạng thái ấy nói về điều này chứ không phải điều khác, và khi nào nó nói sai.

### Đa phương thức, robot và những tầng nghĩa của sự neo

Phản biện kỹ thuật mạnh nhất hiện nay đến từ các hệ thống đa phương thức (multimodal). Hình ảnh được chia thành các mảnh rồi biến thành vector; âm thanh được mã hóa thành các đặc trưng theo thời gian; tín hiệu từ khớp và lực của robot có thể được đưa vào cùng quá trình tính toán với ngôn ngữ, thông qua chú ý chéo (cross–attention), không gian chung hoặc học tương phản (contrastive learning). Khi đó, cụm _quả táo đỏ_ có thể tương quan với những mẫu ánh sáng máy ảnh thu được, với vị trí của vật và với động tác gắp. Một lỗi có thể được môi trường phản hồi: Cánh tay gắp trượt, camera thấy quả táo vẫn nằm trên bàn. Đây là khác biệt thực chất so với từ điển đơn ngữ. Tuy nhiên, [người hoài nghi](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi) lưu ý rằng ảnh cuối cùng cũng trở thành số và được đưa vào vòng tính toán, giống như thêm những loại mảnh giấy mới vào căn phòng. Searle đã xét một dạng phản biện này từ năm 1980, gọi là phản biện robot: gắn máy tính vào thân thể máy. Ông đáp rằng người trong phòng có thể nhận tín hiệu từ máy ảnh dưới dạng thêm nhiều ký hiệu mà vẫn không biết chúng là hình ảnh. Câu đáp có trọng lượng, nhưng nó phụ thuộc vào việc ta chấp nhận rằng quan hệ nhân quả giữa toàn hệ thống và môi trường không làm thay đổi điều gì.

image: https://nhavan.org/anh/van/can-phong-trung-hoa-02.jpg

Để không nói chung chung, cần tách nhiều loại neo. Coelho Mollo và Millière đã phân biệt 5 khái niệm neo thường bị trộn lẫn, gồm neo tham chiếu, cảm giác – [vận động](https://nhavan.vn/bai-viet/thuoc-loi-song-xanh), quan hệ, giao tiếp và tri thức. Tài liệu gốc dùng cách chia 3 tầng dễ nhớ hơn, được chuẩn hóa thành bảng sau để phục vụ giảng dạy. Đây là công cụ phân tích của bài viết, không phải thang đo đã được giới nghiên cứu thống nhất.

| Tầng | Câu hỏi kiểm tra | Mô hình thuần văn bản | Hệ đa phương thức hoặc robot |
|---|---|---|---|
| Quan hệ, suy luận | Từ liên hệ với từ và khái niệm khác ra sao? | Năng lực mạnh, không đồng đều | Có |
| Cảm giác – vận động | Có phân biệt và tác động lên vật không? | Rất hạn chế nếu không có công cụ | Có ở mức nhất định |
| Tham chiếu | Trạng thái bên trong có nói đúng hoặc sai về thế giới không? | Đang tranh luận | Đang tranh luận |
| Nội tại, cảm xúc | Sự vật có _quan trọng_ đối với chính hệ thống không? | Chưa có bằng chứng thuyết phục | Chưa có bằng chứng thuyết phục |

Bảng cho thấy bổ sung cảm biến giải quyết tốt một số câu hỏi nhưng không đồng thời giải quyết tất cả. Nó cũng cho thấy câu _mô hình đã được neo_ hay _chưa được neo_ đều thiếu thông tin nếu không nói rõ neo theo nghĩa nào và kiểm tra bằng cách nào.

Kết luận đáng chú ý của Coelho Mollo và Millière đi ngược trực giác phổ biến. Trong bài công bố năm 2026, hai [tác giả](https://nhavan.vn/bai-viet/tac-gia-tac-pham-nguoi-doc) cho rằng neo tham chiếu đạt được khi trạng thái bên trong vừa có quan hệ nhân quả – thông tin phù hợp với thế giới và thỏa thêm điều kiện thứ hai rút từ thuyết ý nghĩa dựa trên chức năng sinh học (teleosemantics), liên quan đến lịch sử chọn lọc làm cho trạng thái ấy có nhiệm vụ mang thông tin. Họ lập luận rằng mô hình ngôn ngữ lớn có thể đáp ứng cả 2 điều kiện, ngay cả khi không đa phương thức hay có thân thể; đồng thời đa phương thức và thân thể không phải điều kiện cần, cũng không phải điều kiện đủ. Các tác giả cũng nói rõ rằng bài của họ không bàn việc các mô hình có hiểu ngôn ngữ hay có thuộc tính tâm trí hay không. Lập luận này là một thách thức trực tiếp đối với ý kiến cho rằng chỉ robot mới thoát được vòng khép kín. Người phản đối có thể chất vấn thuyết nội dung mà hai tác giả chọn: Nếu không chấp nhận rằng huấn luyện và tinh chỉnh tạo ra _chức năng_ theo nghĩa đủ mạnh, kết luận sẽ không đứng vững. Chính sự phụ thuộc vào tiền đề ấy cho thấy vấn đề không thể được quyết định chỉ bằng việc đo điểm số; nó cần cả bằng chứng kỹ thuật lẫn lý thuyết triết học được phát biểu rõ.

## Những phản biện đối với Căn phòng Trung Hoa và giới hạn của chúng

Hai phần trên có thể tạo ấn tượng rằng lập luận hoài nghi luôn chiếm ưu thế: Mã số không tự mang nghĩa, phép toán không tự tạo trải nghiệm, quan hệ giữa từ chưa chắc là quan hệ với vật. Công bằng học thuật đòi hỏi phải đặt những nhận định ấy trước các phản biện mạnh nhất. Căn phòng Trung Hoa dựa vào việc người đọc đồng nhất mình với một người bên trong, rồi từ sự không hiểu của người ấy suy ra sự không hiểu của cả hệ thống. Bước chuyển này có hợp lệ không? Ngoài ra, nhiều khái niệm của chính con người cũng được học qua ngôn ngữ hơn là giác quan, vậy ta có đang đòi hỏi ở máy một tiêu chuẩn cao hơn chính mình không? Phần này xét phản biện hệ thống và khái niệm tính trội, sau đó xem xét bằng chứng thực nghiệm mới cùng quan điểm ngược lại, cuối cùng đối chiếu với nhận thức của con người và rút ra hàm ý cho giáo dục, sáng tác, quản trị. Mỗi phản biện đều được kèm giới hạn của nó, tránh thay một kết luận vội vàng bằng một kết luận vội vàng khác.

### Phản biện hệ thống và câu hỏi về tính trội

Phản biện hệ thống (Systems Reply) cho rằng người trong phòng chỉ là một bộ phận, giống bộ xử lý trong máy tính. Sự hiểu, nếu có, thuộc về toàn hệ gồm người, sổ luật, giấy nháp và quá trình tương tác. Không một tế bào thần kinh riêng lẻ nào trong não hiểu tiếng Việt, cũng không một đầu chú ý riêng lẻ nào hiểu trọn một bài [tiểu luận](https://nhavan.vn/bai-viet/tieu-luan-manh-vun); năng lực ấy xuất hiện ở cấp tổ chức lớn hơn. Đây là lời nhắc đúng đắn về sai lầm quy thuộc tính của bộ phận cho toàn thể và ngược lại. Tuy nhiên, Searle không bỏ qua phản biện này, điều mà tài liệu gốc chưa nêu. Ông đề nghị hãy để người trong phòng học thuộc toàn bộ quyển sổ và tính nhẩm mọi bước. Khi ấy toàn hệ thống nằm trong một con người, mà theo ông người đó vẫn không hiểu tiếng Trung. Người ủng hộ phản biện hệ thống đáp lại rằng bộ não của người đó có thể đang thực thi một hệ thống thứ hai, có tổ chức riêng, mà phần biết tiếng Anh không truy cập được. Câu đáp nhất quán về logic nhưng đòi người đọc chấp nhận một điều phản trực giác: Trong một hộp sọ có thể tồn tại hai chủ thể hiểu khác nhau. Cuộc đối đáp do đó vẫn chưa kết thúc.

Khái niệm tính trội (emergence) thường được dùng để bảo vệ phản biện hệ thống, song cần phân biệt 2 nghĩa. Nghĩa yếu chỉ những tính chất của toàn thể không thấy được khi nhìn từng phần, dù về nguyên tắc vẫn giải thích được từ tương tác giữa các phần; ùn tắc [giao thông](https://nhavan.vn/bai-viet/xa-lo-lien-my) là ví dụ. Nghĩa mạnh chỉ tính chất mới không thể suy ra từ mô tả vật lý của các phần, và việc nó có tồn tại hay không còn gây nhiều tranh cãi. Mô hình ngôn ngữ rõ ràng có những năng lực trội theo nghĩa yếu: khả năng làm theo chỉ dẫn hay dịch không nằm trong một tham số cụ thể nào. Từ đó chưa thể suy ra ý thức trội theo nghĩa mạnh. Nói _nó sẽ xuất hiện khi đủ lớn_ mà không chỉ ra cơ chế và dấu hiệu kiểm tra chỉ đổi tên điều chưa biết. Searle cũng không phủ nhận tính trội: ông cho rằng ý thức là đặc tính sinh học cấp cao của não, như tính lỏng của nước. Điều ông phủ nhận là chỉ riêng việc chạy chương trình đã đủ sinh ra đặc tính ấy. Mô phỏng một cơn bão không làm ướt căn phòng. Người theo thuyết chức năng đáp rằng mô phỏng một phép cộng vẫn là cộng thật. Vậy câu hỏi then chốt là sự hiểu giống cơn mưa hay giống phép cộng.

Sự bất đồng này không chỉ mang tính lý thuyết. Năm 2023, Patrick Butlin, Robert Long và nhiều nhà nghiên cứu khác đã đề xuất đánh giá khả năng có ý thức của hệ thống nhân tạo dựa trên các dấu hiệu rút ra từ những lý thuyết khoa học về ý thức, chẳng hạn xử lý hồi quy, không gian làm việc toàn cục hay khả năng tự giám sát. Họ kết luận rằng các hệ thống được khảo sát khi đó chưa phải ứng viên mạnh, đồng thời không thấy rào cản kỹ thuật hiển nhiên đối với việc [xây dựng hệ thống](https://nhavan.vn/bai-viet/xay-dung-truong-ton) đáp ứng nhiều dấu hiệu hơn. Kết luận ấy đi kèm giả định làm việc rằng tính toán phù hợp có thể đủ cho ý thức, tức là đúng điều Searle bác bỏ. Những người nhấn mạnh nền tảng sinh học, như Anil Seth (1972) hay Antonio Damasio (1944), chú ý đến vai trò của cơ thể sống, sự điều hòa nội môi và cảm xúc. Nếu quan điểm chức năng đúng, câu hỏi về máy có ý thức trở thành câu hỏi về kiến trúc cần đạt. Nếu quan điểm sinh học đúng, mở rộng quy mô tính toán sẽ không thay đổi bản chất vấn đề. Chưa có thí nghiệm nào được chấp nhận rộng rãi để phân xử dứt khoát, nên thái độ hợp lý là công bố rõ giả định, thay vì xem trực giác của riêng mình như dữ kiện.

### Bằng chứng mới và tranh luận giữa cấu trúc, tham chiếu, năng lực

Một thí nghiệm đáng chú ý là mô hình Othello–GPT do Kenneth Li và cộng sự công bố năm 2023. Mô hình chỉ được huấn luyện trên chuỗi các nước đi của cờ Othello, không được cho xem bàn cờ hay luật chơi. Thế nhưng từ trạng thái bên trong, các nhà nghiên cứu khôi phục được thông tin về vị trí quân trên bàn, và khi can thiệp vào biểu diễn ấy, nước đi dự đoán thay đổi theo. Neel Nanda và cộng sự sau đó cho thấy cấu trúc này có thể được đọc bằng phép biến đổi tuyến tính nếu mã hóa theo góc nhìn _quân của mình_ và _quân đối phương._ Kết quả này làm yếu ý kiến cho rằng dự đoán chuỗi chỉ có thể học thống kê bề mặt: Trong trường hợp này, việc dự đoán đã tạo ra một mô hình nội bộ về trạng thái sinh ra chuỗi. Giới hạn cũng cần nêu rõ. Bàn cờ Othello là thế giới nhỏ, đóng, có luật chính xác; thế giới đời sống rộng, mơ hồ và biến động. Một biểu diễn đúng về bàn cờ không bảo đảm mô hình văn bản có bản đồ đầy đủ và nhất quán về xã hội. Nó cũng không nói gì về việc mô hình có trải nghiệm ván cờ hay mong muốn chiến thắng. Bằng chứng này thu hẹp một khoảng cách, không xóa toàn bộ khoảng cách.

Ở phía hoài nghi, Emily Bender (1973) và Alexander Koller năm 2020 lập luận rằng một hệ thống chỉ được huấn luyện trên hình thức ngôn ngữ không có con đường để học nghĩa, hiểu theo quan hệ giữa biểu đạt và ý định [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong). Họ kể về một con bạch tuộc nghe lén đường dây liên lạc giữa hai người trên hai hòn đảo, học cách đáp lại rất khéo, nhưng bất lực khi một người bị gấu tấn công và cần lời chỉ dẫn gắn với đồ vật thật. Năm 2021, Bender cùng Timnit Gebru và đồng tác giả dùng hình ảnh _con vẹt ngẫu nhiên_ để cảnh báo về việc gán ý nghĩa và chủ đích cho văn bản do mô hình tạo ra, đồng thời nêu chi phí môi trường và định kiến trong dữ liệu. Ở phía ngược lại, Steven Piantadosi và Felix Hill năm 2022 cho rằng nghĩa có thể đến từ vai trò khái niệm (conceptual role), tức mạng quan hệ giữa các trạng thái bên trong, không nhất thiết bắt đầu từ tham chiếu. Ba lập trường bất đồng trước hết vì định nghĩa _nghĩa_ khác nhau. Nếu nghĩa là vai trò suy luận, mô hình có thể đã có một phần đáng kể. Nếu nghĩa đòi hỏi tham chiếu và ý định, cần thêm những điều kiện khác. Vì thế, tranh cãi không thể giải quyết chỉ bằng việc đưa thêm ví dụ trả lời đúng hay sai.

image: https://nhavan.org/anh/van/can-phong-trung-hoa-03.jpg

Từ đây có thể đề xuất một khung đánh giá tránh nhị phân _hiểu_ và _không hiểu._ Khung gồm 5 phép thử, mỗi phép thử chỉ chứng minh một phần:

– Suy luận: Hệ thống có rút ra hệ quả đúng và phát hiện mâu thuẫn không?

– Bền vững: Đổi cách diễn đạt, thứ tự hay tên gọi thì kết quả có giữ nguyên không?

– Phản thực: Thay đổi một điều kiện thì câu trả lời có thay đổi đúng hướng không?

– Tương tác: Hệ thống có dùng phản hồi từ môi trường để sửa sai không?

– Cơ chế: Can thiệp vào biểu diễn bên trong có làm hành vi đổi theo dự đoán không?

Một mô hình có thể vượt phép thử thứ nhất nhưng thất bại ở phép thử thứ hai, cho thấy năng lực dựa nhiều vào mẫu quen thuộc. Một robot có thể vượt phép thử thứ tư trong [phòng thí nghiệm](https://nhavan.vn/bai-viet/nguon-goc-su-song) nhưng không khái quát sang môi trường khác. Ngay cả khi vượt cả 5, ta có bằng chứng mạnh về năng lực chức năng, chưa có bằng chứng tự động về trải nghiệm chủ quan. Cách phân tầng này hữu ích cho giảng viên, nhà phát triển và cơ quan quản lý vì gắn mức tin cậy với nhiệm vụ cụ thể. Để dịch một thông báo thông thường, yêu cầu khác hẳn việc tư vấn liều thuốc. Câu hỏi quản trị không nên chờ triết học ngã ngũ mới được trả lời.

### Con người hiểu bằng cách nào và điều đó đặt ra trách nhiệm gì

Con người không kiểm chứng trực tiếp bằng giác quan mọi khái niệm mình dùng. _Lạm phát,_ _cấu trúc tô–pô,_ _lý thuyết trò chơi_ hay _công lý_ được học phần lớn qua định nghĩa, ví dụ, lập luận và vị trí của chúng trong mạng khái niệm. Một người khiếm thị bẩm sinh vẫn có thể dùng từ chỉ màu một cách tinh tế trong nhiều ngữ cảnh, dù trải nghiệm của họ khác người sáng mắt. Điều này cho thấy ngôn ngữ là con đường mạnh mẽ để mở rộng tri thức, và yêu cầu _mọi từ phải được chạm, nhìn trực tiếp_ là quá mức. Lawrence Barsalou (1951) và nhiều nhà nghiên cứu nhận thức nhập thân (embodied cognition) vẫn cho rằng khái niệm, kể cả khái niệm trừu tượng, liên hệ với việc tái hiện các trạng thái cảm giác, hành động và nội cảm; các thuyết khác nhấn mạnh biểu trưng trừu tượng hơn. Khoa học nhận thức chưa thống nhất tỷ lệ đóng góp của từng nguồn. Tài liệu gốc nhận định mạng khái niệm của con người cuối cùng vẫn chạm đáy vào thân thể, ký ức tự sự và đời sống hữu hạn. Đó là một giả thuyết hợp lý để phân biệt con người với mô hình văn bản, nhưng chưa phải phép chứng minh rằng mọi hình thức hiểu đều cần đúng những điều kiện sinh học ấy.

Việc đánh giá qua trò chuyện càng cho thấy cần thận trọng. Alan Turing (1912 – 1954) đề xuất năm 1950 một trò chơi bắt chước, trong đó người hỏi cố phân biệt máy với người qua văn bản. Một nghiên cứu năm 2025 của Cameron Jones và Benjamin Bergen báo cáo rằng trong các cuộc trò chuyện 5 phút theo thể thức ba bên, mô hình GPT–4.5 khi được yêu cầu nhập vai một nhân vật đã được chọn là con người ở khoảng 73% lượt. Kết quả cho thấy khả năng tạo ấn tượng con người trong điều kiện cụ thể, không phải phép đo ý thức; thời gian dài hơn, người hỏi chuyên môn hoặc chỉ dẫn khác có thể cho kết quả khác. Với người dạy viết, điều này thay đổi cách đánh giá: Một văn bản trôi chảy không còn đủ để chứng minh người nộp đã suy nghĩ. Có thể yêu cầu trình bày quá trình, đối chiếu nguồn, bảo vệ lập luận trực tiếp và sửa bài theo tình huống mới. Với nhà văn, câu hỏi không chỉ là máy viết hay đến đâu, mà là ai chọn ý, ai chịu trách nhiệm về sự thật, ai đã trải nghiệm điều được kể và độc giả cần được biết gì về mức độ hỗ trợ của [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi).

Trách nhiệm xã hội cũng không cần đợi câu trả lời cuối cùng về tâm trí. Nếu đánh giá quá cao mô hình, người dùng có thể tin lời khuyên sai, gửi gắm cảm xúc vào một quan hệ mà họ hiểu lầm về bản chất, hoặc đổ trách nhiệm cho _máy tự quyết._ Nếu đánh giá quá thấp, nhà trường và doanh nghiệp có thể bỏ lỡ công cụ hữu ích, chủ quan trước khả năng thuyết phục và tác động tự động hóa, hoặc từ chối nghiên cứu những rủi ro của hệ thống ngày càng phức tạp. Người phát triển nên công bố phạm vi kiểm thử và giới hạn; người triển khai nên giữ sự giám sát của con người ở quyết định hệ trọng; người học nên kiểm tra nguồn, nhất là khi câu trả lời nghe chắc chắn; người làm nội dung nên phân biệt trải nghiệm thật với văn bản mô phỏng trải nghiệm. Trong một trò chơi giải trí, việc người dùng gọi mô hình là _người bạn_ có thể ít rủi ro hơn trong dịch vụ chăm sóc người đang [cô đơn](https://nhavan.vn/bai-viet/co-don-nguy-hiem). Bối cảnh quyết định mức độ cảnh báo cần thiết. Câu hỏi _máy có hiểu không_ quan trọng, nhưng câu hỏi _con người được phép giao điều gì cho máy_ cần câu trả lời ngay, dựa trên độ tin cậy quan sát được, hậu quả của sai sót và khả năng khắc phục.

## Kết luận

Đối chiếu giữa triết học và kiến trúc hiện đại cho thấy Căn phòng Trung Hoa chưa mất giá trị, nhưng không thể được dùng như một câu khẩu hiệu để giải quyết mọi câu hỏi về máy. Bảng sau tổng hợp toàn bài.

| Thành phần triết học | Đối ứng kỹ thuật | Bước tiến so với hệ ký hiệu cổ điển | Câu hỏi còn mở |
|---|---|---|---|
| Ký hiệu chữ Hán | Đơn vị từ và mã số | Học từ dữ liệu, không cần lập từ điển ngữ nghĩa thủ công | Ký hiệu có nội dung nhờ đâu? |
| Quyển sổ luật | Trọng số, tự chú ý, mạng truyền thẳng | Xử lý linh hoạt theo ngữ cảnh, khái quát tốt | Cú pháp có đủ cho ngữ nghĩa không? |
| Từ điển đơn ngữ | Không gian vector nhúng | Tổ chức quan hệ khái niệm phong phú | Quan hệ cấu trúc có thành tham chiếu không? |
| Điểm neo thực tại | Máy ảnh, âm thanh, robot, phản hồi | Sửa sai qua tương tác | Cần thân thể hay chỉ cần quan hệ nhân quả phù hợp? |
| Chủ thể hiểu | Toàn hệ thống | Năng lực trội theo nghĩa yếu | Có trải nghiệm chủ quan không? |

Từ phân tích, có thể rút ra 5 kết luận:

1. Vector nhúng và tự chú ý phá vỡ hình ảnh đơn giản về một hệ thống chỉ ghép ký hiệu rời rạc theo bảng, nhưng chưa bác bỏ tiền đề của Searle, vì lập luận của ông vốn nhắm đến mọi chương trình.

2. Tính bất biến qua phép xoay cho thấy tọa độ riêng lẻ không mang nghĩa, song không tự chứng minh toàn hệ thống vô nghĩa.

3. Đa phương thức và robot mở rộng liên hệ với môi trường, nhưng còn tranh luận chúng là cần, đủ hay không cả hai đối với neo tham chiếu.

4. Phản biện hệ thống và bằng chứng về mô hình thế giới là những thách thức nghiêm túc đối với lập trường hoài nghi.

5. Chưa có căn cứ được thừa nhận rộng rãi để khẳng định các mô hình hiện nay có trải nghiệm chủ quan.

Nhận định của tài liệu gốc rằng mô hình _vẫn ngồi trong căn phòng_ xét về tham chiếu và nội tâm vì thế nên được tách đôi. Về nội tâm, đó là thái độ thận trọng phù hợp với tình trạng bằng chứng. Về tham chiếu, đó là một lập trường có lý lẽ nhưng đang bị tranh luận trực tiếp, không phải điều đã ngã ngũ. Hướng nghiên cứu tiếp theo cần kết hợp thử nghiệm hành vi, can thiệp vào cơ chế bên trong và phát biểu rõ lý thuyết nội dung được sử dụng. Đối với giáo dục và sáng tác, nguyên tắc thực tế là tận dụng năng lực đã được kiểm chứng mà không gán thêm những phẩm chất chưa được chứng minh. Căn phòng Trung Hoa rốt cuộc không chỉ hỏi máy là gì; nó còn buộc chúng ta nói rõ mình muốn nói gì khi dùng từ _hiểu._

### Tài liệu tham khảo chính

– Searle, J. (1980). _Minds, brains, and programs._

– Searle, J. (1990). _Is the brain’s mind a computer program?_

– Turing, A. (1950). _Computing machinery and intelligence._

– Block, N. (1981). _Psychologism and behaviorism._

– Harnad, S. (1990). _The symbol grounding problem._

– Mikolov, T. và cộng sự (2013). _Linguistic regularities in continuous space word representations._

– Vaswani, A. và cộng sự (2017). _Attention is all you need._

– Bender, E. và Koller, A. (2020). _Climbing towards NLU._

– Bender, E. và cộng sự (2021). _On the dangers of stochastic parrots._

– Abdou, M. và cộng sự (2021). _Can language models encode perceptual structure without grounding?_

– Piantadosi, S. và Hill, F. (2022). _Meaning without reference in large language models._

– Li, K. và cộng sự (2023). _Emergent world representations._

– Gurnee, W. và Tegmark, M. (2023). _Language models represent space and time._

– Butlin, P., Long, R. và cộng sự (2023). _Consciousness in artificial intelligence_ .

– Coelho Mollo, D. và Millière, R. (2026). _The vector grounding problem._

– Jones, C. và Bergen, B. (2025). _Large language models pass the Turing test._

image: https://nhavan.org/anh/bia/0001-0230.jpg