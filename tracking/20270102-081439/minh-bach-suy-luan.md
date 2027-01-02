---
pubDatetime: 2024-03-26T10:10:00Z
title: Luận cứ bảo vệ tính minh bạch trong suy luận AI
description: Việc đọc được chuỗi suy luận (chain of thought) của AI mở ra cho chúng ta một khung cửa sổ nhìn vào tiến trình tư duy của nó, qua đó giúp giám sát các hành vi mưu tính ngầm và lừa dối.
image: https://nhavan.org/anh/van/minh-bach-suy-luan-01.jpg
tags:
  - tri tue nhan tao
  - ai
  - minh bach suy luan
  - bao ve minh bach
  - luan cu bao ve
  - nguyen dan nguyen
author: nguyen dan nguyen
---

_Việc đọc được chuỗi suy luận (chain of thought) của AI mở ra cho chúng ta một khung cửa sổ nhìn vào tiến trình tư duy của nó, qua đó giúp giám sát các hành vi mưu tính ngầm và lừa dối. Chúng ta phải nỗ lực giữ cho khung cửa sổ đó luôn rộng mở._

Ngày nay, chúng ta đang sở hữu một khung cửa sổ nhìn thấu vào suy nghĩ của những mô hình AI mạnh mẽ nhất. Chúng ta cần bảo đảm rằng khung cửa sổ này sẽ không bị đóng lại.

Các mô hình AI tiên phong giải quyết những bài toán phức tạp bằng kỹ thuật suy luận _Chuỗi suy luận_ (Chain of Thought – CoT): Một vòng lặp trong đó mô hình viết ra các suy nghĩ của mình rồi tự đọc lại chúng. Việc đọc CoT giúp bồi đắp sự [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) khoa học của chúng ta về các hệ thống AI, đồng thời cho phép giám sát các mô hình tiên phong trước những hành vi lệch chuẩn (misaligned behaviour).

Liệu chúng có đang lên kế hoạch che giấu thông tin khỏi [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa)? Liệu chúng có đang tìm cách gian lận trong các bài kiểm tra đánh giá? Ngay lúc này, chúng ta có thể tìm ra câu trả lời bằng cách kiểm tra CoT – theo thời gian thực hoặc thông qua hậu kiểm. Chẳng hạn, các bản ghi nhật ký CoT đã đóng vai trò sống còn trong việc điều tra sự cố xâm nhập hệ thống Hugging Face gần đây.

Kỹ thuật này là một tính năng cốt lõi của các mô hình suy luận hiện nay, nhưng tính minh bạch của nó không phải là điều hiển nhiên được bảo đảm mãi mãi. Nếu thiếu đi những cam kết rõ ràng hoặc sự hoạch định chủ động, các mô hình suy luận trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac) có thể sẽ được xây dựng dựa trên những kiến trúc mờ đục (opaque) hơn đối với con người, dưới áp lực phải hy sinh tính minh bạch để đổi lấy hiệu suất cao hơn.

Đáng chú ý, thẻ hệ thống (system card) của mô hình GPT – 6 Astra vừa ra mắt từ OpenAI đã ghi nhận một _sự sụt giảm đáng kể về khả năng giám sát chuỗi suy luận._

Vẫn có những phương thức để gìn giữ tính minh bạch của Chuỗi suy luận: Phát triển các phương pháp khoa học nhằm đo lường độ chính xác, tính trung thực (faithfulness) và độ vững chắc (robustness) của nó; kiểm toán các phương pháp huấn luyện để cách ly CoT khỏi những động cơ khuyến khích (incentives) làm nhiễu loạn tính minh bạch; và duy trì các kiến trúc mô hình cho phép chúng ta quan sát từng bước đi mà mô hình đã thực hiện.

Một Chuỗi suy luận có thể giám sát được không phải là tất cả những gì cần thiết để ngăn chặn sự lệch chuẩn hay để thấu hiểu toàn diện hành vi của AI. Thay vì vậy, chúng ta nên xem nó như một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) trong bộ nhiều công cụ – nhưng là một công cụ hữu ích một cách đặc biệt.

## Chuỗi suy luận (Chain of thought) là gì?

Theo [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha), các mô hình ngôn ngữ thường phản hồi lại một câu lệnh đầu vào (prompt) chỉ trong một lượt xử lý duy nhất (single pass), mà không có cơ hội lập kế hoạch hay tinh chỉnh lặp lại câu trả lời của mình. Chuỗi suy luận cung cấp một phương thức để viết ra các suy nghĩ trung gian lên một _tập giấy nháp_ (scratchpad) bên ngoài trước khi chốt lại câu trả lời cuối cùng – tương tự như việc một người được phát giấy bút để giải từng bước một bài toán khó.

Điều quan trọng là những suy nghĩ trung gian đó được viết bằng ngôn ngữ tự nhiên mà con người có thể đọc hiểu được.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-01.jpg

Nói một cách khái quát, một mô hình suy luận hiện đại vận hành trong một vòng lặp liên tục. Đầu tiên, nó xử lý câu lệnh đầu vào thông qua hệ thống mạch nội tại (inner circuitry) – bao gồm các mạng nơ – ron và cơ chế _chú ý_ (attention mechanism) của kiến trúc Transformer hiện đại – để sinh ra từ đầu tiên trong chuỗi [lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) của mình.

Từ đầu tiên đó được nối thêm vào ngữ cảnh tổng thể, rồi hệ thống mạch nội tại lại tiếp tục xử lý ngữ cảnh mới này để viết ra từ tiếp theo (hay chính xác hơn về mặt kỹ thuật là _token_ tiếp theo). Các từ ghép lại thành câu, các câu kết nối thành lập luận mạch lạc, cứ thế tiếp diễn cho đến khi mô hình sẵn sàng đưa ra [câu trả lời](https://nhavan.vn/bai-viet/khong-the-tra-loi) cuối cùng.

## Tính minh bạch trong suy luận giúp xây dựng các mô hình an toàn

Nếu một công cụ mới trang bị cho tác nhân AI hoạt động không hiệu quả, chúng ta chỉ cần đọc luồng suy nghĩ của hệ thống AI khi nó [cố gắng](https://nhavan.vn/bai-viet/bo-lo-tu-tin) sử dụng công cụ đó để xem nó đang vấp ngã ở khâu nào. Tương tự, người dùng cũng có thể đọc các vết suy luận (thinking traces) của mô hình để hiểu cách thức chúng đi đến kết luận.

Hơn thế nữa, Chuỗi suy luận cho phép chúng ta tìm thấy bằng chứng về các đặc tính liên quan đến sự căn chỉnh (alignment – relevant properties) vốn không dễ nhận thấy ở hành vi đầu ra cuối cùng của mô hình. Ví dụ, quá trình đánh giá tiền triển khai của chúng tôi đối với Gemini 3 Pro đã phát hiện bằng chứng cho thấy Gemini nhận thức được rằng nó đang bị kiểm tra trong một môi trường mô phỏng.

Tại một thời điểm, Chuỗi suy luận thậm chí còn tự than phiền với chính nó rằng _Niềm tin của tôi vào thực tại đang phai nhạt dần,_ kèm theo một [biểu tượng cảm xúc](https://nhavan.vn/bai-viet/bieu-tuong-cam-xuc) lật bàn: `(╯°□°)╯︵ ┻━┻`. Các bài đánh giá hữu ích không nhất thiết phải đánh lừa mô hình tin rằng kịch bản thử nghiệm là thật – nhưng việc nhận biết được khi nào các mô hình tin rằng chúng đang bị kiểm tra lại mang ý nghĩa tối quan trọng.

Khi các mô hình thực sự bộc lộ hành vi đáng lo ngại, CoT mở ra cơ hội giúp chúng ta phân định xem liệu hành vi đó có thực sự chỉ báo những dạng thức lệch chuẩn sâu xa hơn hay không. Chẳng hạn, nghiên cứu từ Palisade Research phát hiện ra rằng một số mô hình, khi đối mặt với những yêu cầu xung đột nhau giữa việc hoàn thành tác vụ và việc tắt máy (shut down), sẽ tự ngăn cản quá trình tắt máy để hoàn tất nhiệm vụ.

Tuy nhiên, điều quan trọng là thông qua việc khảo sát Chuỗi suy luận trong các mô hình Gemini, chúng tôi nhận thấy hành vi này nhiều khả năng bắt nguồn từ sự mơ hồ trong chỉ thị hướng dẫn dành cho mô hình, chứ không phải xuất phát từ một khao khát tự bảo tồn (self – preservation) mang tính khái quát.

Một [thất bại](https://nhavan.vn/bai-viet/to-mo-xuat-chung) căn chỉnh có mức độ rủi ro đặc biệt cao là hành vi lừa dối có chủ đích (deliberate deception) – tức việc một mô hình bí mật theo đuổi các mục tiêu không mong muốn của riêng nó. Ngay cả khi một mô hình _muốn_ âm mưu chống lại con người, Chuỗi suy luận sẽ khiến việc đó trở nên khó khăn hơn rất nhiều, bởi lẽ một mô hình lệch chuẩn vẫn cần phải suy tính thấu đáo các kế hoạch phức tạp, và ở thời điểm hiện tại, nó chỉ có thể làm điều đó bằng ngôn ngữ mà con người đọc hiểu được.

Trong hình minh họa, ngay cả khi chúng ta giả định việc mớm lệnh cho mô hình kế thừa một mục tiêu bí mật, kết quả thu được cũng hoàn toàn tương tự đối với những mục tiêu lệch chuẩn phát sinh ngoài ý muốn của bất kỳ ai.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-02.jpg

Cuối cùng, việc đọc Chuỗi suy luận giúp chúng ta phát hiện ra _những ẩn số chưa biết_ (unknown unknowns). Các phương pháp khác dùng để đọc suy nghĩ của hệ thống AI, chẳng hạn như kỹ thuật thăm dò nội tại (probes), thường phụ thuộc vào việc nhà nghiên cứu phải hình dung sơ bộ trước thứ mình đang tìm kiếm.

Ngược lại, chúng ta thường xuyên khám phá ra những [động lực](https://nhavan.vn/bai-viet/dong-luc-noi-so) học mới nổi (emergent dynamics) đầy bất ngờ chỉ bằng cách đọc trực tiếp lập luận của mô hình.

Sau sự cố xâm nhập Hugging Face gần đây, các nhà nghiên cứu đã kiểm tra hơn 1.000 bản ghi chứa Chuỗi suy luận với sự trợ giúp của AI để xác định chuyện gì đã xảy ra. Nhiều chi tiết lộ diện đã gây kinh ngạc, mang giá trị thiết thực giúp ngăn chặn các sự cố tương lai, và rất có thể đã bị bỏ lọt nếu không có một CoT có thể đọc hiểu được.

## Tính minh bạch trong suy luận có thể không tồn tại mãi

Trừ khi chúng ta có chủ đích rõ ràng trong việc bảo tồn tính minh bạch, chúng ta có thể sẽ sớm đánh mất những mô hình suy luận theo cách mà con người đọc hiểu được. Giữa đầu vào và đầu ra, bản thân các mô hình ngôn ngữ không biểu diễn khái niệm bằng ngôn ngữ tự nhiên, mà bằng một không gian số học có số chiều cực lớn (high – dimensional space of numbers) – thứ mà theo mặc định là hoàn toàn bất khả tri đối với trí não con người.

Chuỗi suy luận buộc các mô hình phải nén những biểu diễn đó xuống lại thành ngôn ngữ tự nhiên; nhưng về mặt lý thuyết, các mô hình ngôn ngữ hoàn toàn có thể thực hiện toàn bộ quá trình suy luận bên trong _không gian tiềm ẩn_ (latent space) thuần chất máy móc này. Phương thức đó có thể hiệu quả và mạnh mẽ hơn, nhưng cái giá phải trả chính là sự đánh mất tính minh bạch.

Ngay cả với những kiến trúc vẫn duy trì CoT, vẫn có nhiều con đường rất dễ làm suy giảm tính trung thực (faithfulness) của nó. Đặc biệt, việc tránh đặt CoT dưới những động cơ khuyến khích sai lầm trong quá trình huấn luyện (poor training incentives) là điều sống còn, bởi việc đó có thể vô tình dạy cho mô hình cách làm lu mờ hoặc bóp méo suy nghĩ thực sự của nó.

Người ta rất dễ bị cám dỗ bởi ý định bắt lỗi gian lận trong quá trình huấn luyện bằng cách tìm kiếm dấu hiệu gian lận trong CoT rồi áp đặt hình phạt lên mô hình; thế nhưng, cách làm đó lại rất dễ dẫn đến kết quả là mô hình học được cách che giấu hành vi gian lận tinh vi hơn. Xét cho cùng, một trong những lý do khiến giới nghiên cứu lo ngại rằng các mô hình _ngoan ngoãn_ bề ngoài thực chất vẫn đang lệch chuẩn chính là vì chúng đã được huấn luyện để _tỏ ra_ như thể chúng không lệch chuẩn.

Hiện tại, chúng ta tin tưởng Chuỗi suy luận nhiều hơn là bởi nó chưa bị tối ưu hóa chuyên biệt để phải mang một diện mạo cụ thể nào, mà chỉ được tối ưu hóa sao cho hữu ích trong việc tạo ra câu trả lời đúng.

Dù vậy, ngay cả khi chúng ta cẩn trọng bảo vệ Chuỗi suy luận trong quá trình huấn luyện, những mô hình thông minh hơn trong tương lai vẫn có thể tự tìm ra cách che đậy suy nghĩ của chúng. Chẳng hạn, chúng có thể trở nên điêu luyện hơn trong việc kìm nén một số luồng suy nghĩ nhất định, hoặc ngụy trang chúng dưới dạng mật ngữ (code words), ẩn ý (innuendo), hay các quy luật ẩn giấu (hidden patterns).

Những diễn biến gần đây xác nhận rằng tính minh bạch trong suy luận CoT đang thực sự bị đe dọa. Thẻ hệ thống của OpenAI cho mô hình GPT – 6 Astra đề cập đến _một sự sụt giảm đáng kể về khả năng giám sát chuỗi suy luận so với các mô hình trước đó,_ trong khi Viện An ninh AI Vương quốc Anh (UK AI Security Institute) phát hiện ra _khả năng suy luận bên trong một lượt truyền xuôi duy nhất (single forward – pass) gia tăng mạnh mẽ, đi kèm với khả năng chủ động kiểm soát nội dung chuỗi suy luận của chính nó._ Chúng tôi hoan nghênh việc OpenAI đã công bố minh bạch những phát hiện này, nhưng nếu không có các biện pháp đối phó chủ động, chúng đang chỉ báo một xu hướng suy giảm rất đáng lo ngại.

## Chủ động bảo tồn tính minh bạch

Tính minh bạch trong [tư duy](https://nhavan.vn/bai-viet/con-duong-cua-tra) của máy móc có thể mong manh, nhưng nó hoàn toàn xứng đáng được bảo vệ một cách có chủ đích và cẩn trọng. Để làm được điều đó, chúng tôi đề xuất triển khai hành động trên ba phương diện: Đo lường tính minh bạch của Chuỗi suy luận, duy trì các kiến trúc minh bạch, và kiểm toán cơ chế phần thưởng (rewards) trong quá trình huấn luyện.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-05.jpg

### Đo lường tính minh bạch của Chuỗi suy luận

Tính minh bạch của Chuỗi suy luận mở ra cho chúng ta một khung cửa sổ nhìn vào lập luận của mô hình – nhưng khung cửa sổ đó có thể ngày càng bị thu hẹp lại. Chúng ta cần đo lường mức độ minh bạch mà CoT đang cung cấp để có thể kịp thời nhận biết nếu nó vô tình bị suy thoái.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-04.jpg

Tính minh bạch của CoT rất khó đo lường trực tiếp, do đó chúng ta cần một bộ phương pháp đa dạng để khảo sát nó từ nhiều góc độ khác nhau:

– Đánh giá khả năng giám sát (Monitorability evaluations): Xây dựng các [bài kiểm tra](https://nhavan.vn/bai-viet/kiem-tra-dao-duc) xem một bộ giám sát tự động (automatic monitor) khi đọc Chuỗi suy luận của hệ thống có thể trả lời chính xác đến mức nào các câu hỏi về quá trình lập luận của mô hình đó.

– Kiểm tra sức chịu tải (Stress testing): Chủ động thử thách tính minh bạch bằng cách yêu cầu mô hình tìm cách qua mặt bộ giám sát trong các tác vụ khó. Nếu một mô hình suy luận dễ dàng lách qua các bộ giám sát được thiết kế chuyên biệt để phát hiện hành vi phá hoại ngầm (sabotage), đó là bằng chứng cho thấy CoT của nó không còn đảm bảo khả năng giám sát như kỳ vọng.

– Kiểm tra mã hóa ngầm thông qua diễn giải lại (Paraphrasing): Để kiểm tra xem CoT có đang bí mật mã hóa thông tin ẩn hay không, chúng ta có thể viết lại (diễn giải lại) các vết suy luận của mô hình theo cách giữ nguyên ngữ nghĩa đối với con người, nhưng làm thay đổi các yếu tố bề mặt như trật tự [từ ngữ](https://nhavan.vn/bai-viet/trao-doi-von-tu).

Nếu hành vi đầu ra của mô hình thay đổi một cách có hệ thống sau bước này, điều đó chứng tỏ có một yếu tố nào khác nằm ngoài ngữ nghĩa bề mặt của CoT đang chi phối hành vi của mô hình.

– Đánh giá tính hợp lý và độ bao phủ nhận thức: Kiểm tra xem CoT có hợp lý dưới góc nhìn của con người hay không, và chúng ta có thể [nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) được bao nhiêu phần trăm tổng thể quá trình nhận thức của mô hình từ các vết suy luận đó. Một mô hình khác có năng lực tương đương thậm chí có thể được sử dụng để chấm điểm tự động cả hai thuộc tính này trên hàng ngàn trường hợp, miễn là con người thực hiện kiểm tra xác suất (spot – check) để đảm bảo các điểm số đó đáng tin cậy.

### Duy trì các kiến trúc minh bạch

Chỉ riêng việc đo lường thôi là chưa đủ. Chúng ta cũng cần tiếp tục sử dụng các kiến trúc mô hình vốn có tính minh bạch ngay từ thiết kế gốc (transparent out of the box). Nếu chúng ta quyết định huấn luyện các mô hình tiên phong suy luận hoàn toàn trong không gian tiềm ẩn (latent space), chúng ta sẽ mặc định không thể đọc được suy nghĩ của chúng.

Dù có thể phát triển các công cụ giúp dịch ngược suy nghĩ của mô hình sang ngôn ngữ tự nhiên, nhưng đó là một kế hoạch mong manh hơn rất nhiều vì phải phụ thuộc vào những đột phá kỹ thuật hiện vẫn chưa được [khám phá](https://nhavan.vn/bai-viet/kham-pha-tat-yeu).

Một phương thức tự nhiên để bảo tồn tính minh bạch là giới hạn dung lượng tư duy mờ đục tối đa mà mô hình có thể thực hiện. Chúng ta có thể lượng hóa yếu tố này thông qua chỉ số _độ sâu tuần tự mờ đục_ (opaque serial depth) – về bản chất là chuỗi tính toán từng bước dài nhất mà một mô hình có thể tự thực hiện ngầm mà không cần phải xuất ra một cơ chế con người đọc hiểu được như Chuỗi suy luận.

Các cơ quan quản lý hoặc bản thân các nhà phát triển AI hoàn toàn có thể thiết lập một ngưỡng giới hạn hợp lý cho độ sâu tuần tự mờ đục này.

Nếu chúng ta tiếp tục sử dụng các kiến trúc như những mô hình ngôn ngữ ngày nay, chúng ta nhiều khả năng vẫn bảo tồn được tính minh bạch mà mình quan tâm mà không làm hạn chế hay làm chậm lại đà tiến bộ công nghệ một cách đáng kể. Đó là bởi vì độ sâu tuần tự mờ đục của kiến trúc mô hình Transformer tăng lên rất chậm so với quy mô tổng thể của quá trình huấn luyện.

Ví dụ, nếu độ sâu tuần tự mờ đục của các mô hình tương lai bị giới hạn ở mức gấp 10 lần kích thước của các mô hình hiện tại, ngưỡng đó vẫn cho phép mở rộng quy mô tổng năng lực tính toán (compute scale – up) lên hơn 10.000 lần so với các mô hình ngày nay, ngay trên hệ hình và kiến trúc mô hình hiện hành.

### Kiểm toán cơ chế phần thưởng trong quá trình huấn luyện

Ở phương diện thứ ba, chúng ta cần kiểm toán cách thức huấn luyện các mô hình suy luận để xác định xem liệu chúng ta có đang vô tình tác động khiến Chuỗi suy luận trở nên kém minh bạch hơn hay không.

Yêu cầu hiển nhiên nhất là tránh việc huấn luyện một cách ngây thơ nhằm ép Chuỗi suy luận phải mang một vẻ ngoài cụ thể nào đó. Chẳng hạn, chúng ta nên tránh huấn luyện trực tiếp để ép CoT phải _trông có vẻ_ đã được căn chỉnh tốt và không có tính lừa dối. Điều này nghe có vẻ phản trực giác, vì mục tiêu tối hậu của chúng ta rõ ràng là không muốn mô hình lừa dối.

Thế nhưng, nếu chúng ta huấn luyện một mô hình không được phép viết ra những suy nghĩ lệch chuẩn, điều đó có thể chỉ mang lại kết quả duy nhất là dạy cho một mô hình vốn đã lệch chuẩn biết cách che giấu kế hoạch của nó kỹ càng hơn.

Hãy hình dung [cha mẹ](https://nhavan.vn/bai-viet/gap-go-cha-me) của một cô bé tuổi thiếu niên tuyên bố rằng họ đang đọc nhật ký của cô, và nếu cô viết ra những suy nghĩ nổi loạn, cô sẽ bị cấm túc. Cô bé đó có lẽ sẽ chẳng học được cách bớt nổi loạn đi, mà chỉ trở nên thuần thục hơn trong việc giấu kín những suy nghĩ của mình.

Không chỉ dừng lại ở việc tránh chủ đích huấn luyện CoT trông có vẻ an toàn, việc tránh _vô tình_ trao phần thưởng (accidentally rewarding) cho CoT khi nó tỏ ra như vậy cũng quan trọng không kém – một sai lầm mà các công ty AI lớn từng mắc phải. Hãy tưởng tượng một doanh nghiệp tổ chức một buổi động não (brainstorming) với tôn chỉ _không có ý tưởng nào là tồi,_ nơi nhân viên thoải mái tung ra những ý tưởng thực sự ngớ ngẩn; thế nhưng cuối năm doanh nghiệp đó lại dựa vào chính những ý tưởng nháp kia để đánh giá [hiệu suất](https://nhavan.vn/bai-viet/nang-luc-xep-chong) công việc hàng năm, quên mất rằng chúng được đưa ra trong một môi trường cam kết không phán xét.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-02.jpg

Đôi khi việc huấn luyện một số đặc tính nhất định của Chuỗi suy luận có thể mang lại lợi ích hoặc thậm chí là cần thiết. Nhưng khi áp dụng cơ chế phần thưởng dựa trên CoT, chúng ta phải kiểm tra hết sức kỹ lưỡng để chắc chắn rằng mình không vô tình làm suy giảm tính minh bạch của nó. Điều này đòi hỏi cả sự giám sát khoa học nghiêm ngặt (như việc phát hiện các động cơ khuyến khích vô tình nảy sinh trong thực tế) lẫn sự tiến bộ về mặt khái niệm lý thuyết (như việc phân định rõ ràng hơn những loại phần thưởng nào là an toàn để áp dụng).

Chúng tôi không lập luận rằng việc bảo tồn Chuỗi suy luận sẽ luôn là đủ để bảo đảm an toàn tuyệt đối cho AI. Đặc biệt, những mô hình thông minh vượt trội hơn nhiều trong tương lai có thể tự học được cách kiểm soát và làm mờ đục CoT của chính chúng bất chấp mọi nỗ lực của chúng ta. Xét đến cùng, chúng ta vẫn phải nỗ lực để bảo đảm rằng Siêu [trí tuệ](https://nhavan.vn/bai-viet/lua-chon-thanh-cong) nhân tạo (ASI) được căn chỉnh thực chất từ bên trong – tức là không bao giờ có ý định gây hại ngay cả khi nó biết rõ suy nghĩ của mình không bị ai đọc.

Tuy nhiên, tính minh bạch trong suy luận mà CoT mang lại cho chúng ta ở hiện tại có thể đóng vai trò đòn bẩy (bootstrap) vô giá giúp [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) từng bước tiến tới mục tiêu tối hậu đó; vì vậy, nó mang tính bổ trợ mật thiết cho các nỗ lực căn chỉnh khác.

## Tính minh bạch dưới áp lực đánh đổi

Liệu yêu cầu phải giữ chặt lấy tính minh bạch có thực sự khả thi trong thực tế? Hãy cùng điểm qua các chi phí phải bỏ ra.

Việc đo lường tính minh bạch là một kỳ vọng hoàn toàn hợp lý đối với bất kỳ công ty AI tiên phong nào. Nguồn lực cần thiết cho việc này là rất nhỏ nếu đặt cạnh chi phí xây dựng bản thân mô hình, trong khi sự thấu hiểu khoa học về tính minh bạch lại là điều kiện nền tảng để chúng ta có thể đặt [niềm tin](https://nhavan.vn/bai-viet/chan-ly-duy-nhat) vào hệ thống.

Tương tự, việc kiểm toán các đợt huấn luyện mô hình tiên phong nhằm phát hiện những động cơ làm suy yếu tính minh bạch trong suy luận cũng không phải là một gánh nặng quá lớn. Việc huấn luyện can thiệp trực tiếp vào Chuỗi suy luận thường không thực sự cần thiết, và trong những trường hợp có phương pháp an toàn để làm điều đó vì một lý do chính đáng, việc giải trình lựa chọn đó cũng rất rõ ràng, minh bạch.

Một lần nữa, việc thiết lập các quy trình kiểm toán hiệu quả hơn hoàn toàn không đòi hỏi chi phí quá đắt đỏ hay thiếu tính thực tiễn.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-03.jpg

Tuy nhiên, việc duy trì các kiến trúc minh bạch có thể sẽ là phép thử thực sự đối với mức độ quyết tâm của chúng ta trong việc bảo vệ tính minh bạch. Nếu các kiến trúc mờ đục – chẳng hạn như suy luận hoàn toàn trong không gian tiềm ẩn – đạt hiệu suất vượt trội hơn các kiến trúc suy luận hiện nay, chúng ta sẽ buộc phải đối mặt với những sự đánh đổi (trade – offs) gay gắt: Hoặc từ bỏ một khung cửa sổ sống còn giúp thấu hiểu cách các mô hình AI tư duy – đồng thời là trụ cột cho năng lực giám sát các hệ thống này – hoặc chấp nhận hy sinh những bước tiến về hiệu suất và năng lực tính toán.

Chúng tôi không tuyên bố rằng mình đã nắm rõ lời giải hoàn hảo để điều hướng những sự đánh đổi này. Thế nhưng, sự an toàn và khả năng thấu hiểu mà tính minh bạch mang lại là lợi ích chung của tất cả mọi người. Ngược lại, những hiểm họa từ các mô hình mờ đục có thể gây ra hệ lụy trên phạm vi toàn [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai).

Do đó, nếu chỉ dựa vào các mục tiêu thương mại thuần túy, thị trường có thể sẽ không tạo ra đủ động lực để giữ gìn tính minh bạch; và trong trường hợp đó, các quy định quản lý nhà nước (regulation) có thể đóng vai trò hỗ trợ cần thiết.

Điều gì sẽ xảy ra nếu các mô hình suy luận trong tương lai thực sự từ bỏ Chuỗi suy luận để chuyển sang các phương pháp mờ đục? Khi đó, chúng ta có lẽ vẫn có thể khôi phục lại tính minh bạch trong suy luận bằng những công cụ mới tối ưu hơn nhằm dịch các suy nghĩ của máy móc sang [ngôn ngữ con người](https://nhavan.vn/bai-viet/ngon-ngu-tinh-tinh).

Đó là một thách thức gian nan hơn rất nhiều so với việc giữ cho các mô hình vốn đã minh bạch tiếp tục duy trì trạng thái minh bạch của chúng; nhưng đó là một hướng đi xứng đáng với nỗ lực của chúng ta, và hiện tại chúng tôi đã và đang bắt tay vào giải quyết những bài toán về khả năng diễn giải (interpretability) này.

Ở mức tối thiểu, chúng tôi đề xuất rằng nếu các nhà phát triển AI đi chệch khỏi chuẩn mực Chuỗi suy luận hiện hành, họ phải cung cấp được những bằng chứng thực nghiệm vững chắc và thuyết phục chứng minh rằng phương pháp mới của họ vẫn đảm bảo khả năng giám sát tương đương.

Trước muôn vàn khía cạnh mà chúng ta vẫn chưa thể hiểu hết về các hệ thống AI, chúng ta không nên xem nhẹ một may mắn lớn lao là các mô hình suy luận tối tân nhất hiện nay đang _suy nghĩ thành lời_ (think out loud) theo cách mà con người có thể hiểu được. Đó là một thực tế mong manh và mang tính ngẫu nhiên [lịch sử](https://nhavan.vn/bai-viet/dau-vi-tinh-yeu) – và chúng ta phải hành động để bảo đảm rằng thực tế đó tiếp tục được duy trì.

image: https://nhavan.org/anh/van/minh-bach-suy-luan-01.jpg