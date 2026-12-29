---
pubDatetime: 2024-10-14T10:10:00Z
title: Giao thức PQXDH và cơ chế trao đổi khóa hậu lượng tử
description: PQXDH là giao thức trao đổi khóa hậu lượng tử kế thừa kiến trúc X3DH, được thiết kế để bảo vệ tính bí mật thông tin liên lạc ngay cả trước các đối thủ sở hữu máy tính lượng tử trong tương lai.
image: https://nhavan.org/anh/van/mat-ma-hoc-53.jpg
tags:
  - bao mat
  - mat ma hoc
  - signal protocol
  - ma hoa thong tin
  - bao mat thong tin
  - pqxdh
  - post quantum
  - hau luong tu
  - kyber
  - crystals kyber
  - kem
  - key encapsulation mechanism
  - module lwe
  - quantum key
  - active quantum adversaries
  - passive quantum adversaries
  - key compromise
  - forward secrecy
  - ma hoa dau cuoi
  - harvest now decrypt later
  - nguyen dan nguyen
  - nghien cuu bao mat
writing: nghien cuu bao mat
author: nguyen dan nguyen
---

_PQXDH là giao thức trao đổi khóa hậu lượng tử kế thừa kiến trúc X3DH, được thiết kế để bảo vệ tính bí mật thông tin liên lạc ngay cả trước các đối thủ sở hữu máy tính lượng tử trong tương lai._

## Bối cảnh lịch sử và sự cấp thiết của các giải pháp bảo mật kháng lượng tử

Trong bối cảnh nền khoa học máy tính lượng tử đang phát triển với tốc độ chóng mặt, giới nghiên cứu an toàn thông tin toàn cầu đang phải đối mặt với một chiến lược tấn công vô cùng tinh vi mang tên _thu thập ngay bây giờ, giải mã sau._ Bản chất của chiến lược này nằm ở việc các đối thủ, thường là những tổ chức tình báo hoặc các nhóm tin tặc được tài trợ bởi các quốc gia lớn, tiến hành thu thập và lưu trữ một lượng khổng lồ các gói dữ liệu được [mã hóa](https://nhavan.vn/bai-viet/ban-thao-voynich) bằng các tiêu chuẩn mật mã cổ điển hiện hành trên hệ thống mạng toàn cầu.

Mặc dù ở thời điểm hiện tại, những thực thể này hoàn toàn không có khả năng giải mã những dữ liệu đã được thu thập do giới hạn về năng lực tính toán của các hệ thống máy tính điện tử [truyền thống](https://nhavan.vn/bai-viet/chuyen-bay-dot-pha), nhưng mục tiêu cuối cùng của chúng là chờ đợi một cách kiên nhẫn cho đến khi các hệ thống máy tính lượng tử quy mô lớn được thương mại hóa.

Khi một máy tính [lượng tử](https://nhavan.vn/bai-viet/may-gia-toc-hat-chon) đạt đến một số lượng đơn vị thông tin lượng tử đủ lớn và hoạt động ổn định, nó có thể vận hành thuật toán do nhà khoa học Peter Shor (1959) phát minh vào năm 1994, từ đó giải quyết triệt để bài toán logarit rời rạc trong một khoảng thời gian đa thức vô cùng ngắn, qua đó dễ dàng phá vỡ hoàn toàn các hệ thống mật mã nền tảng đường cong elliptic vốn đang đóng vai trò bảo vệ hầu hết các nền tảng liên lạc kỹ thuật số trên toàn cầu.

Hậu quả của kịch bản này là vô cùng thảm khốc và không thể lường trước, bởi lẽ toàn bộ những bí mật quốc gia cốt lõi, thông tin tình báo chiến lược quan trọng, dữ liệu tài chính của các tập đoàn đa quốc gia và cả [quyền riêng tư](https://nhavan.vn/bai-viet/rieng-tu-ai) của hàng tỷ cá nhân trong quá khứ đều sẽ bị phơi bày một cách trần trụi trước mắt kẻ thù.

Đứng trước viễn cảnh đen tối và đầy thách thức đó, sự ra đời của giao thức Post – Quantum Extended Diffie – Hellman không chỉ đơn thuần là một bước tiến mới về mặt kỹ thuật số học mã hóa mà thực sự còn là một đòi hỏi mang tính sống còn đối với sự toàn vẹn của [hệ sinh thái](https://nhavan.vn/bai-viet/so-menh-khung-long) không gian mạng trong tương lai.

Bằng cách tích hợp khéo léo một lớp bảo mật mới được xây dựng dựa trên các cơ chế đóng gói khóa hậu lượng tử, giao thức đổi mới này đã [thành công](https://nhavan.vn/bai-viet/cung-co-quan-he) trong việc xây dựng một rào cản phòng ngự đa tầng vô cùng vững chắc. Sự kết hợp này đảm bảo một cách tuyệt đối rằng ngay cả trong trường hợp xấu nhất khi thành phần mật mã cổ điển bị vô hiệu hóa hoàn toàn bởi các máy tính lượng tử tiên tiến trong tương lai, kẻ tấn công gian xảo vẫn không thể nào tính toán được khóa phiên bí mật dùng chung.

Chính vì lý do mang tính quyết định này, việc tập trung nghiên cứu, hoàn thiện và triển khai kịp thời các giải pháp công nghệ kháng lượng tử đang trở thành ưu tiên hàng đầu, mang tính cấp bách của các tổ chức tiêu chuẩn hóa quốc tế và các nhà phát triển ứng dụng nhắn tin bảo mật trên toàn thế giới nhằm ngăn chặn một cuộc [khủng hoảng](https://nhavan.vn/bai-viet/khoi-phuc-duc-hanh) niềm tin có thể xảy ra.

## Kiến thức nền tảng và các thành phần kỹ thuật cốt lõi của hệ thống mã hóa

Để có thể hiểu được một cách tường tận cấu trúc phức tạp và sức mạnh phòng thủ vượt trội của giao thức Post – Quantum Extended Diffie – Hellman, việc phân tích chi tiết các thành phần nền tảng xây dựng nên nó là một yêu cầu mang tính bắt buộc. Kiến trúc của giao thức này không phải là một khối nguyên khối cứng nhắc, mà thực chất là một hệ sinh thái được kết nối chặt chẽ từ hàng loạt các quy chuẩn toán học, các hàm biến đổi [dữ liệu](https://nhavan.vn/bai-viet/kinh-nghiem-song-con), và các bộ khóa mật mã có vai trò hoàn toàn chuyên biệt.

Phần nội dung dưới đây sẽ lần lượt bóc tách cấu trúc hệ thống này thành ba mảng chính nhằm mang lại một cái nhìn sâu sắc nhất cho giới chuyên môn.

Đầu tiên, chúng ta sẽ đi sâu vào việc mổ xẻ hệ thống các tham số cấu hình tĩnh và các hàm mã hóa nền tảng, vốn đóng vai trò như bộ khung xương định hình cách thức mà dữ liệu được nhào nặn trước khi truyền tải qua không gian mạng. Tiếp theo, hệ thống khóa nền tảng đường cong elliptic sẽ được đưa ra ánh sáng để làm rõ cách thức mà giao thức duy trì lớp bảo vệ truyền thống vững chắc trước các cuộc tấn công của tin tặc sử dụng máy tính điện tử thông thường.

Cuối cùng, và cũng là phần mang tính cách mạng nhất, chính là sự xuất hiện của hệ thống khóa hậu lượng tử, một kiệt tác của ngành toán học hiện đại nhằm vô hiệu hóa sức mạnh khủng khiếp của những chiếc máy tính lượng tử trong [tương lai](https://nhavan.vn/bai-viet/hung-thinh-ao-giac).

Sự giao thoa và hoạt động song hành của cả ba thành phần kỹ thuật cốt lõi này chính là chìa khóa giải mã bí ẩn đằng sau khả năng chống chịu bền bỉ của giao thức trước mọi kịch bản tấn công tàn khốc nhất.

### Hệ thống tham số cấu hình và các hàm mã hóa nền tảng trong giao thức

Trong bất kỳ hệ thống trao đổi thông tin bảo mật nào, việc thiết lập một tiếng nói chung giữa các thiết bị thông qua hệ thống tham số cấu hình đóng vai trò mang tính nền tảng và quyết định đến sự thành bại của toàn bộ quy trình. Đối với giao thức Post – Quantum Extended Diffie – Hellman, sự đồng thuận này không chỉ dừng lại ở các yếu tố cơ bản mà còn mở rộng ra một danh sách dài các tham số phức tạp nhằm đảm bảo tính tương thích tuyệt đối giữa hệ thống cổ điển và hệ thống kháng lượng tử.

Khác biệt hoàn toàn với các cấu trúc giao thức thế hệ trước vốn chỉ yêu cầu xác định loại đường cong toán học, hàm băm một chiều và chuỗi thông tin định danh ứng dụng, hệ thống mới này đòi hỏi các nhà phát triển ứng dụng phải quy định rõ ràng thêm cơ chế đóng gói khóa hậu lượng tử và lược đồ mã hóa xác thực tích hợp dữ liệu liên quan.

Phân tích một cách khách quan, sự gia tăng về số lượng tham số cấu hình mang lại một sự linh hoạt vô cùng lớn, cho phép các hệ thống mạng dễ dàng nâng cấp hoặc thay thế từng thành phần thuật toán riêng lẻ khi có bất kỳ lỗ hổng bảo mật nào bị giới tin tặc khai thác trong tương lai.

Tuy nhiên, ở một góc nhìn [phản biện](https://nhavan.vn/bai-viet/phan-bien-hoai-nghi), chính sự phức tạp này lại tạo ra một bề mặt tấn công tiềm năng lớn hơn đối với các kỹ sư triển khai phần mềm, bởi lẽ chỉ cần một sai sót nhỏ trong việc khớp lệnh các tham số giữa máy chủ trung gian và thiết bị người dùng cuối, toàn bộ quá trình đàm phán khóa phiên bí mật sẽ lập tức sụp đổ.

Để giải quyết triệt để thách thức về tính đồng nhất này, các kiến trúc sư phần mềm đã thiết kế ra các hàm tuần tự hóa dữ liệu chuyên biệt nhằm chuyển đổi các [khóa công khai](https://nhavan.vn/bai-viet/ma-khoa-cong-khai) phức tạp thành những chuỗi byte dữ liệu nhị phân tiêu chuẩn hóa, đi kèm với các mã định danh loại khóa ở ngay byte dữ liệu đầu tiên.

Nhờ vào thiết kế phân tách miền một cách chủ động này, các ứng dụng có thể ngăn chặn hoàn toàn nguy cơ nhầm lẫn tai hại giữa khóa đường cong toán học và khóa đóng gói lượng tử, từ đó xây dựng một nền móng vững chắc cho các giai đoạn xử lý [mật mã học](https://nhavan.vn/bai-viet/giao-thuc-crystals-kyber) chuyên sâu tiếp theo.

| Tên | Định nghĩa |
|------|------------|
| Curve | Một đường cong Montgomery mà XEdDSA được xác định, hiện tại là một trong hai: Curve25519 hoặc curve448. |
| Hash | Hàm băm 256 hoặc 512 bit (Ví dụ: SHA256 hoặc SHA512). |
| Info | Chuỗi ASCII xác định ứng dụng, có độ dài tối thiểu 8 byte. |
| Pqkem | Cơ chế đóng gói khóa hậu lượng tử có tính bảo mật IND – CCA hậu lượng tử (Ví dụ: CRYSTALS – Kyber – 1024). |
| Aead | Lược đồ mã hóa xác thực với dữ liệu liên quan, có tính bảo mật IND – CPA và INT – CTXT hậu lượng tử. |
| EncodeEC | Hàm mã hóa khóa công khai đường cong thành chuỗi byte. |
| DecodeEC | Hàm giải mã chuỗi byte thành khóa công khai đường cong, là hàm nghịch đảo của EncodeEC. |
| EncodeKEM | Hàm mã hóa khóa công khai pqkem thành chuỗi byte. |
| DecodeKEM | Hàm giải mã chuỗi byte thành khóa công khai pqkem, là hàm nghịch đảo của EncodeKEM. |

Đi sâu vào cấu trúc cốt lõi của các tham số mới được bổ sung, cơ chế đóng gói khóa hậu lượng tử nổi lên như một lá chắn thép được thiết kế đặc biệt để đương đầu với những mối đe dọa từ tương lai chưa từng có tiền lệ. Theo tiêu chuẩn do Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ ban hành vào năm 2024, một trong những thuật toán được đề xuất mạnh mẽ nhất là thuật toán mạng tinh thể, vốn cung cấp một mức độ bảo mật tương đương với hàng trăm bit an toàn theo thang đo bảo mật cổ điển và đạt mức cao nhất trong hệ thống phân loại bảo mật lượng tử.

Việc tích hợp thuật toán này vào kiến trúc chung của giao thức không nhằm [mục đích](https://nhavan.vn/bai-viet/muc-dich-giang-sinh) thay thế hoàn toàn các phương thức truyền thống, mà nhằm tạo ra một lớp bảo vệ bổ trợ theo triết lý phòng thủ đa tầng trong an toàn thông tin. Nhiều nhà nghiên cứu mật mã học cực đoan đã từng đặt ra một quan điểm phản biện gay gắt rằng, tại sao giới công nghệ không mạnh dạn loại bỏ hoàn toàn nền tảng đường cong toán học cũ kỹ để chuyển hẳn sang sử dụng một trăm phần trăm nền tảng hậu lượng tử nhằm tối ưu hóa hiệu suất xử lý?

[Lập luận](https://nhavan.vn/bai-viet/chong-lai-cai-chet) này ngay lập tức bị bác bỏ bởi thực tế lịch sử ngành mật mã học đã nhiều lần chứng minh rằng, các thuật toán mới ra đời dù hoàn hảo trên lý thuyết đến đâu vẫn luôn tiềm ẩn những điểm mù toán học chưa được khám phá hết trong quá trình ứng dụng thực tiễn. Do đó, việc duy trì song song cơ chế toán học cổ điển chính là một chiếc phao cứu sinh vững chắc, đảm bảo rằng trong kịch bản tồi tệ nhất khi thuật toán mạng tinh thể bất ngờ bị giới toán học tìm ra điểm yếu chí mạng, tính bí mật của các cuộc hội thoại vẫn được bảo vệ nguyên vẹn nhờ vào độ khó vững bền của bài toán logarit rời rạc trước các loại máy tính điện tử truyền thống.

Sự lựa chọn mang tính thỏa hiệp và cực kỳ cẩn trọng này phản ánh đúng triết lý thiết kế của các chuyên gia an ninh mạng: Không bao giờ đặt toàn bộ [niềm tin](https://nhavan.vn/bai-viet/chan-ly-duy-nhat) vào một thuật toán duy nhất, dù thuật toán đó có được quảng cáo là ưu việt và an toàn đến mức độ nào đi chăng nữa.

image: https://nhavan.org/anh/van/mat-ma-hoc-53.jpg

Bên cạnh cơ chế đóng gói khóa, tham số về lược đồ mã hóa xác thực tích hợp dữ liệu liên quan cũng đóng một vai trò trọng yếu không kém trong việc [bảo vệ tính toàn vẹn](https://nhavan.vn/bai-viet/tien-hoa-thuc-tai) và tính bí mật của các thông điệp ban đầu được trao đổi trên không gian mạng. Lược đồ này thường sử dụng Tiêu chuẩn mã hóa nâng cao với độ dài khóa lên tới hàng trăm bit, kết hợp cùng chế độ hoạt động chuyên biệt để tạo ra một cơ chế mã hóa dòng tốc độ cao và đồng thời sinh ra các thẻ xác thực dữ liệu.

Khi đánh giá dưới lăng kính của [điện toán lượng tử](https://nhavan.vn/bai-viet/thuat-toan-shor), thuật toán tìm kiếm do nhà khoa học Lov Grover (1961) công bố có khả năng đẩy nhanh quá trình tìm kiếm vét cạn trên một không gian khóa đối xứng, làm giảm đi một nửa mức độ bảo mật lý thuyết của bất kỳ thuật toán mã hóa khối nào hiện đang được sử dụng.

Phản biện lại những lo ngại về sự suy giảm sức mạnh này, các nhà thiết kế giao thức đã khéo léo yêu cầu sử dụng cấu hình khóa dài nhất có thể, từ đó đảm bảo rằng ngay cả khi bị thuật toán lượng tử tối ưu hóa bẻ khóa tấn công, không gian khóa còn lại vẫn hoàn toàn vượt quá mọi giới hạn tính toán vật lý có thể đạt được của [nhân loại](https://nhavan.vn/bai-viet/dong-vat-bac-cao) trong nhiều thế kỷ tới.

Thêm vào đó, việc mã hóa xác thực không chỉ nhằm mục đích che giấu nội dung thông điệp khỏi những ánh mắt [tò mò](https://nhavan.vn/bai-viet/hoc-tap-hieu-qua), mà còn đóng vai trò như một cơ chế liên kết chặt chẽ các siêu dữ liệu nhận dạng của cả bên gửi và bên nhận thông qua khối lượng dữ liệu liên kết được xác thực.

Sự liên kết không thể tách rời này mang ý nghĩa phòng thủ cực kỳ to lớn, bởi nó tước đoạt hoàn toàn cơ hội của những kẻ tấn công trung gian có ý định cắt ghép, chỉnh sửa hoặc giả mạo tiêu đề gói tin nhằm đánh lừa các thiết bị đầu cuối.

Chính sự kết hợp tinh tế giữa một thuật toán đóng gói khóa mạnh mẽ và một lược đồ mã hóa xác thực kiên cố đã tạo nên một bệ phóng kỹ thuật hoàn hảo, cho phép giao thức Post – Quantum Extended Diffie – Hellman hoạt động một cách trơn tru, an toàn và chống lại mọi nỗ lực thao túng dữ liệu dù là tinh vi nhất từ các tác nhân độc hại.

### Cơ chế bảo mật vững chắc của hệ thống khóa nền tảng đường cong elliptic

Dù được mệnh danh là một giải pháp tiên phong trong kỷ nguyên lượng tử, nền móng vững chãi giữ cho giao thức Post – Quantum Extended Diffie – Hellman không bị sụp đổ trước các cuộc tấn công giả mạo danh tính lại phụ thuộc hoàn toàn vào hệ thống khóa nền tảng đường cong elliptic truyền thống. Trung tâm của hệ thống phòng ngự cổ điển này chính là các khóa định danh dài hạn của cả bên gửi thông điệp và bên nhận thông điệp, đóng vai trò như một loại giấy phép thông hành [kỹ thuật số](https://nhavan.vn/bai-viet/vo-thuc-tap-the-so) không thể chối cãi.

Những chiếc khóa định danh này không tham gia trực tiếp vào việc mã hóa nội dung văn bản, mà chúng được sử dụng để thực hiện các phép tính toán học phức tạp nhằm xác thực lẫn nhau thông qua một mạng lưới niềm tin đã được xây dựng từ trước.

Đánh giá một cách toàn diện, ưu điểm lớn nhất của khóa định danh nằm ở tính ổn định và sự tiện lợi trong quá trình định tuyến thông tin, cho phép các thiết bị nhận diện nhau ngay cả khi một trong hai bên đang trong trạng thái ngắt kết nối khỏi mạng internet. Tuy nhiên, giới học thuật cũng đưa ra những luồng ý kiến phản biện vô cùng xác đáng về một điểm yếu mang tính cấu trúc của loại khóa này, đó là sự tồn tại quá lâu dài của nó trên bộ nhớ thiết bị vật lý.

Nếu một nhóm tin tặc bằng cách nào đó xâm nhập thành công vào hệ điều hành và đánh cắp được khóa định danh dài hạn này, toàn bộ lớp giáp xác thực của hệ thống sẽ ngay lập tức tan vỡ, cho phép kẻ tấn công đóng giả làm chủ nhân thiết bị trong tất cả các phiên liên lạc diễn ra sau đó mà không gặp phải bất kỳ trở ngại nào.

Để hạn chế tối đa rủi ro thảm họa này, giao thức đã bắt buộc hệ thống không bao giờ được phép sử dụng khóa định danh để tạo ra khóa phiên bí mật một cách trực tiếp, mà chỉ coi nó như một [công cụ](https://nhavan.vn/bai-viet/tiep-nhan-cai-moi) hỗ trợ để ký điện tử hoặc trộn lẫn dữ liệu ngẫu nhiên, qua đó bảo tồn giá trị sinh tồn cốt lõi của danh tính người dùng trong những kịch bản xấu nhất.

Nhằm giảm tải áp lực bảo mật khổng lồ đang đè nặng lên các khóa định danh, [kiến trúc sư](https://nhavan.vn/bai-viet/nhung-ngoi-nha-nho) của giao thức đã sáng tạo ra một thành phần trung gian cực kỳ quan trọng mang tên khóa dự phòng nền tảng đường cong elliptic có chữ ký của bên nhận thông điệp. Không giống như khóa định danh tồn tại vĩnh viễn, khóa dự phòng có chữ ký này được cấp phát một vòng đời khá ngắn ngủi, thường chỉ kéo dài trong khoảng từ một tuần lễ cho đến một tháng trước khi bị hệ thống tự động tiêu hủy và thay thế hoàn toàn bằng một phiên bản mới.

Quy trình ký điện tử lên khóa dự phòng bằng chính khóa định danh dài hạn là một biện pháp kỹ thuật cực kỳ thông minh nhằm thiết lập một chuỗi hành trình của niềm tin, đảm bảo rằng không một máy chủ trung gian độc hại nào có thể tự ý bịa đặt ra các khóa dự phòng giả mạo để lừa gạt thiết bị của người gửi thông điệp.

Một số nhà phân tích bảo mật đã từng nêu lên quan điểm phản biện rằng, việc duy trì các khóa dự phòng này trong một khoảng thời gian vài tuần vẫn là quá dài, tạo ra một cửa sổ cơ hội đủ rộng cho các cuộc tấn công diện rộng có thể thỏa hiệp hệ thống.

Giải thích cho sự đánh đổi này, thiết kế của giao thức chỉ ra rằng nếu thay thế khóa dự phòng quá nhanh, các thiết bị có tốc độ kết nối internet chậm chạp hoặc thường xuyên ngoại tuyến sẽ liên tục bị từ chối dịch vụ do thông điệp của họ sử dụng những bộ khóa đã hết hạn lưu hành từ lâu. Do đó, sự tồn tại của khóa dự phòng có chữ ký thực chất là một nghệ thuật cân bằng mong manh giữa việc cung cấp một mức độ bảo mật tiến về phía trước tương đối an toàn và việc duy trì tính khả dụng xuyên suốt cho một mạng lưới truyền thông không đồng bộ toàn cầu, nơi mà không phải lúc nào các thiết bị cũng có thể đồng thời kết nối trực tuyến cùng một lúc.

| Tên | Định nghĩa |
|------|------------|
| IKA | Khóa định danh của Mỹ Anh. |
| IKB | Khóa định danh của Đan Nguyên. |
| EKA | Khóa tạm thời của Mỹ Anh. |
| SPKB | Khóa dự phòng có chữ ký của Đan Nguyên. |
| (OPKB1, OPKB2… ) | Tập hợp các khóa dự phòng dùng một lần của Đan Nguyên. |

Lớp bảo vệ thứ ba, và cũng là lớp bảo vệ tinh vi nhất trong hệ thống khóa cổ điển, chính là bộ sưu tập các khóa dự phòng nền tảng đường cong elliptic dùng một lần, được thiết kế đặc biệt để cung cấp mức độ bảo mật cao nhất trước các tổ chức tình báo chuyên thực hiện chiến dịch thu thập dữ liệu hàng loạt.

Đúng như tên gọi của mình, mỗi chiếc khóa dùng một lần này sở hữu một định mệnh vô cùng ngắn ngủi: Nó sẽ lập tức bị thiết bị của người nhận xóa bỏ vĩnh viễn khỏi mọi phân vùng bộ nhớ vật lý ngay sau khi thông điệp đầu tiên mã hóa bằng nó được giải mã thành công.

Cơ chế tự hủy này đảm bảo một cách tuyệt đối rằng, ngay cả khi lực lượng hành pháp thu giữ được thiết bị và trích xuất thành công toàn bộ dữ liệu hiện có, họ cũng không tài nào tìm lại được những chiếc khóa đã bị xóa để khôi phục lại các đoạn hội thoại diễn ra trong quá khứ. Mặc dù mang lại lợi ích an ninh to lớn, sự phụ thuộc vào các khóa dùng một lần cũng mang đến những hạn chế thực tiễn mà giới chuyên môn thường xuyên mang ra phản biện.

Điển hình nhất là kịch bản cạn kiệt tài nguyên, khi một máy chủ bị tấn công từ chối dịch vụ thông qua việc hàng vạn thiết bị giả mạo liên tục yêu cầu truy xuất khóa dùng một lần, khiến kho dự trữ khóa của người dùng cạn kiệt nhanh chóng.

Khi kho khóa này hoàn toàn trống rỗng, giao thức Post – Quantum Extended Diffie – Hellman buộc phải rơi vào trạng thái thoái lui, tức là chỉ sử dụng khóa dự phòng có chữ ký để tiếp tục thiết lập kết nối, qua đó đánh mất đi lớp khiên bảo vệ tiến về phía trước mạnh mẽ nhất đối với các đối thủ sử dụng máy tính truyền thống.

Nhận thức rõ ràng về điểm yếu mang tính hệ thống này, các ứng dụng bảo mật luôn phải [tích cực](https://nhavan.vn/bai-viet/vuot-qua-kho-khan) triển khai các biện pháp theo dõi liên tục trạng thái kho khóa trên máy chủ trung gian, và yêu cầu thiết bị người dùng lập tức tải lên hàng loạt khóa dùng một lần mới ngay khi phát hiện số lượng tồn kho giảm xuống dưới ngưỡng an toàn tối thiểu.

### Sự tích hợp mang tính đột phá của cơ chế đóng gói khóa hậu lượng tử

Vượt ra khỏi những giới hạn chật hẹp của nền tảng toán học truyền thống, sự tích hợp của các cơ chế đóng gói khóa hậu lượng tử chính là yếu tố cốt lõi đưa giao thức Post – Quantum Extended Diffie – Hellman vươn lên trở thành một chuẩn mực bảo mật mang tính cách mạng. Tương tự như kiến trúc của hệ thống khóa cổ điển, nền tảng hậu lượng tử này cũng được phân chia thành nhiều cấp độ bảo mật khác nhau, trong đó nền tảng vững chãi nhất đóng vai trò như một lưới an toàn cuối cùng là khóa dự phòng hậu lượng tử cuối cùng có chữ ký của người dùng.

Chức năng chính của chiếc khóa này là thiết lập một rào cản toán học vững chắc dựa trên độ phức tạp của bài toán học với lỗi tinh thể, buộc bất kỳ siêu máy tính lượng tử nào trong tương lai cũng phải tiêu tốn một nguồn tài nguyên tính toán khổng lồ vô vọng để có thể bẻ khóa. Phân tích một cách chi tiết, việc thiết bị người dùng sử dụng chữ ký điện tử cổ điển để xác nhận tính chính danh của khóa hậu lượng tử là một bước đi cực kỳ thận trọng, nhằm đối phó với một máy chủ có dã tâm phân phối các khóa hậu lượng tử giả mạo để thực hiện tấn công nghe lén.

Tuy nhiên, giới nghiên cứu mật mã học quốc tế không ngần ngại chỉ ra một lỗ hổng phản biện nghiêm trọng liên quan đến chiếc khóa dự phòng cuối cùng này: Do đặc tính tái sử dụng trong một khoảng thời gian dài trước khi bị thay thế, nó hoàn toàn bất lực trong việc chống lại các cuộc tấn công phát lại thông điệp.

Một kẻ thù khôn ngoan có thể sao chép nguyên vẹn gói dữ liệu ban đầu và gửi lại hàng ngàn lần cho người nhận, buộc thiết bị của họ phải tính toán ra hàng ngàn khóa phiên bí mật giống hệt nhau, từ đó tạo ra những khe hở chết người trong hệ thống mã hóa đối xứng tiếp theo.

Để vô hiệu hóa nhược điểm này, giao thức bắt buộc các ứng dụng phải tiến hành một quá trình đàm phán khóa liên tục và ngẫu nhiên hóa chuỗi khóa ngay sau khi tin nhắn đầu tiên được tiếp nhận, biến hệ thống từ một cấu trúc tĩnh trở thành một dòng chảy dữ liệu biến thiên không ngừng.

| Tên | Định nghĩa |
|------|------------|
| PQSPKB | Khóa dự phòng KEM hậu lượng tử cuối cùng (_last – resort_) có chữ ký của Đan Nguyên. |
| (PQOPKB1, PQOPKB2… ) | Tập hợp các khóa dự phòng KEM hậu lượng tử dùng một lần có chữ ký của Đan Nguyên. |

Nhằm giải quyết triệt để bài toán về tính bảo mật tiến về phía trước trong môi trường bị đe dọa bởi điện toán lượng tử, các kỹ sư hệ thống đã phát minh ra một khái niệm hoàn toàn mới: Tập hợp các khóa dự phòng hậu lượng tử dùng một lần có chữ ký. Đây được xem là lớp áo giáp tối thượng của toàn bộ giao thức, đảm đương nhiệm vụ vô cùng nặng nề là bảo vệ từng phiên liên lạc riêng biệt khỏi mọi nguy cơ bị truy hồi dữ liệu bởi những cỗ máy tính có sức mạnh vượt xa trí tưởng tượng của [con người](https://nhavan.vn/bai-viet/con-nguoi-tien-hoa) hiện đại.

Giống hệt như nguyên tắc hoạt động của người anh em cổ điển, mỗi chiếc khóa dự phòng hậu lượng tử dùng một lần này cũng mang trong mình mã gen tự hủy, chúng sẽ tan biến vào [hư vô](https://nhavan.vn/bai-viet/sinh-tu-hu-khong) ngay tại khoảnh khắc thiết bị của người nhận hoàn tất quá trình trích xuất bí mật chung hậu lượng tử từ bản mã đóng gói. Khi đối mặt với luồng phản biện cho rằng việc duy trì hàng ngàn chiếc khóa lớn và phức tạp như thế này trên một máy chủ trung gian sẽ tiêu tốn một băng thông mạng khổng lồ và làm trì trệ hệ thống viễn thông, các nhà khoa học đã đưa ra những chứng cứ thực nghiệm đầy sức thuyết phục.

Họ khẳng định rằng, cái giá phải trả cho việc lưu trữ thêm vài megabyte dữ liệu khóa là hoàn toàn không đáng kể so với thảm họa an ninh quốc gia nếu một ngày nào đó các kho dữ liệu mã hóa khổng lồ bị các tổ chức tình báo nước ngoài giải mã thành công bằng công nghệ lượng tử. Sự hiện diện của khóa hậu lượng tử dùng một lần mang lại một sự yên tâm tuyệt đối về mặt toán học: Ngay cả khi kẻ thù đột nhập vào thiết bị, lấy cắp toàn bộ các khóa định danh và khóa dự phòng cuối cùng cùng lúc với việc sở hữu một siêu máy tính lượng tử, chúng vẫn hoàn toàn bó tay trong việc tính toán lại khóa phiên bí mật của những đoạn hội thoại đã trôi qua, bởi mảnh ghép quan trọng nhất đã bị xóa sổ hoàn toàn khỏi vũ trụ vật lý.

Nhìn một cách tổng thể, sự song hành hoạt động giữa hệ thống khóa đường cong elliptic truyền thống và hệ thống khóa hậu lượng tử mới mẻ là một minh chứng hoàn hảo cho nguyên tắc thiết kế cô lập rủi ro trong ngành công nghiệp an toàn thông tin hiện đại. Việc kiến trúc sư giao thức quyết định giữ cho hai luồng xử lý toán học này hoàn toàn độc lập với nhau, chỉ kết hợp kết quả cuối cùng ở bước dẫn xuất khóa, là một chiến lược vô cùng khôn ngoan nhằm tránh hiện tượng hiệu ứng domino khi xảy ra sự cố bảo mật.

Nếu một ngày nào đó, một thiên tài toán học bất ngờ công bố một phương pháp giải bài toán học với lỗi trên mạng tinh thể trong thời gian siêu ngắn, toàn bộ thành phần hậu lượng tử sẽ ngay lập tức trở nên vô giá trị, nhưng hệ thống vẫn không sụp đổ nhờ lớp bảo vệ từ bài toán [logarit rời rạc](https://nhavan.vn/bai-viet/mat-ma-duong-cong) vốn chưa bị phá vỡ trên máy tính cổ điển.

Trái lại, nếu một hệ thống máy tính lượng tử ra đời và phá nát thành phần đường cong toán học, bí mật của các cuộc hội thoại vẫn được chôn vùi an toàn dưới lớp vỏ bọc hậu lượng tử vững chắc chưa từng bị khuất phục.

Dù có một số quan điểm phản biện cho rằng sự lai tạo này làm gia tăng độ trễ xử lý trên các thiết bị di động đời cũ và làm suy giảm [trải nghiệm](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam-2016) người dùng cuối, nhưng thực tiễn triển khai đã cho thấy sức mạnh của các vi xử lý hiện đại hoàn toàn đủ khả năng gánh vác khối lượng tính toán bổ sung này trong thời gian chưa tới vài phần nghìn giây.

Quyết định duy trì một kiến trúc lai song hành không phải là sự thiếu tự tin vào các thuật toán mới, mà chính là sự tôn trọng sâu sắc đối với các nguyên tắc phòng thủ bề sâu, đảm bảo rằng giao thức Post – Quantum Extended Diffie – Hellman sẽ luôn là một thành trì [bất khả xâm phạm](https://nhavan.vn/bai-viet/bat-kha-xam-pham), đứng vững trước thử thách của dòng chảy công nghệ mãnh liệt trong nhiều thập kỷ tới.

## Phân tích chi tiết quy trình vận hành và thỏa thuận khóa phiên bí mật

Sau khi đã thiết lập một nền móng lý thuyết vững chắc với sự kết hợp nhuần nhuyễn giữa mật mã cổ điển và các thành tựu toán học hậu lượng tử, việc đi sâu vào mổ xẻ quy trình vận hành thực tế của giao thức Post – Quantum Extended Diffie – Hellman là một bước đi vô cùng cần thiết để hiểu rõ bản chất của hệ thống.

Khác với các giao thức hội thoại truyền thống đòi hỏi cả hai bên phải trực tuyến cùng một lúc để trao đổi các tham số động, kiến trúc này được thiết kế dựa trên triết lý [giao tiếp](https://nhavan.vn/bai-viet/giao-tiep-khoa-truong) hoàn toàn không đồng bộ, giải quyết một cách xuất sắc rào cản về mặt không gian và thời gian giữa người gửi và người nhận.

Quy trình này được cấu trúc một cách chặt chẽ qua ba giai đoạn mang tính tuần tự nghiêm ngặt, nhưng lại cho phép một độ trễ thời gian tùy ý giữa từng cột mốc. Khởi đầu là giai đoạn thiết lập nền tảng, nơi người dùng đóng vai trò chuẩn bị sẵn sàng một kho tàng vật liệu mật mã đa dạng và công bố chúng lên không gian lưu trữ của máy chủ trung gian.

image: https://nhavan.org/anh/van/giao-thuc-pqxdh-01.jpg

Tiếp theo, khi [nhu cầu](https://nhavan.vn/bai-viet/nhu-cau-doc-dao) giao tiếp phát sinh, người gửi sẽ chủ động khởi tạo phiên làm việc bằng cách thu thập các vật liệu mật mã phù hợp, vận dụng các thuật toán mã hóa tối tân để xây dựng nên một thông điệp ban đầu chứa đựng các bằng chứng toán học vững chắc.

Và cuối cùng, bức tranh sẽ được hoàn thiện tại giai đoạn tiếp nhận, khi người nhận trực tuyến trở lại, tiến hành truy xuất và giải mã thông điệp để xác nhận tính chính danh của khóa phiên bí mật. Mỗi một giai đoạn trong chuỗi quy trình khép kín này đều chứa đựng những rủi ro an ninh tiềm ẩn phức tạp, đòi hỏi các nhà phát triển phải áp dụng hàng loạt các biện pháp kiểm soát và xác minh danh tính chéo vô cùng khắt khe nhằm ngăn chặn mọi ý đồ can thiệp từ bên ngoài.

## Giai đoạn chuẩn bị vật liệu mật mã và công bố thông tin trên máy chủ trung gian

Toàn bộ quá trình đàm phán khóa bí mật phức tạp của giao thức Post – Quantum Extended Diffie – Hellman được khởi động từ một hành động mang tính chất chuẩn bị vô cùng chu đáo từ phía người nhận thông điệp, đó là việc kiến tạo và tải lên các gói khóa vật liệu mật mã. Trong giai đoạn cực kỳ quan trọng này, phần mềm trên thiết bị của người dùng phải liên tục thực thi một chuỗi các hàm tạo số ngẫu nhiên an toàn bằng mật mã để sinh ra hàng loạt các khóa dự phòng và khóa dùng một lần trên cả hai nền tảng đường cong toán học và hậu lượng tử.

Sự khác biệt lớn nhất và cũng là thách thức kỹ thuật [khó khăn](https://nhavan.vn/bai-viet/hy-vong-nghich-canh) nhất so với các giao thức thế hệ trước nằm ở việc quản lý thêm một hệ thống tài nguyên hậu lượng tử vô cùng đồ sộ, đòi hỏi bộ nhớ thiết bị phải phân bổ một cách hợp lý để tránh gây tràn bộ nhớ đệm. Phân tích dưới lăng kính quản trị hệ thống, quá trình này đòi hỏi một năng lực xử lý số học cực kỳ lớn, làm dấy lên những luồng ý kiến phản biện về việc liệu nó có làm hao hụt dung lượng pin của các thiết bị di động có cấu hình thấp một cách nhanh chóng hay không.

Phản ứng trước mối lo ngại hoàn toàn có cơ sở này, các chuyên gia thiết kế kiến trúc phần mềm đã tối ưu hóa mã nguồn bằng cách chỉ kích hoạt quá trình tạo khóa mới vào những thời điểm thiết bị đang cắm sạc hoặc đang kết nối với mạng không dây tốc độ cao, nhằm đảm bảo trải nghiệm liền mạch cho người tiêu dùng.

Nhờ vào sự tính toán tỉ mỉ này, kho vật liệu mật mã luôn được duy trì ở trạng thái dồi dào, sẵn sàng cung cấp cho bất kỳ người gửi nào một bộ khóa hoàn hảo để khởi tạo các phiên liên lạc bảo mật mà không cần phải chờ đợi thiết bị của người nhận phản hồi trực tiếp.

Mỹ Anh xác minh tất cả chữ ký trên gói khóa sơ bộ. Nếu bất kỳ chữ ký nào không hợp lệ, giao thức bị hủy ngay lập tức. Sau khi xác minh thành công, Mỹ Anh tạo cặp khóa tạm thời đường cong mới EKA và thực hiện đóng gói KEM hậu lượng tử:

##

Sau khi tính SK, Mỹ Anh xóa khóa riêng tạm thời, các giá trị DH và SS. Mỹ Anh tính AD:

##

Một trong những quy tắc bất di bất dịch và mang ý nghĩa sống còn trong giai đoạn công bố thông tin này chính là yêu cầu áp đặt các chữ ký điện tử lên toàn bộ các thành phần của hệ thống khóa hậu lượng tử. Nếu như trong các kiến trúc cũ, bộ khóa dùng một lần đường cong elliptic thường bị bỏ ngỏ không cần ký xác nhận vì tính toàn vẹn của nó đã được bảo vệ gián tiếp qua các [hàm dẫn xuất khóa](https://nhavan.vn/bai-viet/giao-thuc-hkdf), thì đối với thế giới hậu lượng tử, sự lỏng lẻo này là một thảm họa không thể chấp nhận được.

Giao thức bắt buộc mọi khóa dự phòng hậu lượng tử dùng một lần phải mang trên mình một chữ ký được tạo ra từ chính khóa định danh dài hạn của người nhận, đi kèm với một chuỗi giá trị ngẫu nhiên riêng biệt để ngăn chặn các nỗ lực suy luận khóa riêng.

Quan điểm phản biện thường đặt ra một câu hỏi vô cùng thực tế: Tại sao phải [lãng phí](https://nhavan.vn/bai-viet/quy-tac-5-gio) thời gian và băng thông để ký hàng ngàn khóa dùng một lần, trong khi xác suất chúng bị sử dụng bởi một máy chủ độc hại là cực kỳ thấp? Câu trả lời nằm ở bản chất tàn nhẫn của môi trường điện toán lượng tử: Một máy chủ độc tài sở hữu máy tính lượng tử có thể dễ dàng tính toán ngược khóa riêng từ khóa định danh, tự ý nhào nặn ra các khóa hậu lượng tử giả mạo không có chữ ký, và đánh lừa người gửi để tiến hành các cuộc tấn công kẻ đứng giữa một cách hoàn hảo.

Bằng cách ép buộc việc kiểm chứng [chữ ký số](https://nhavan.vn/bai-viet/thuat-toan-eddsa) một cách nghiêm ngặt đối với mọi khóa hậu lượng tử được tải về, giao thức đã dựng lên một hàng rào phòng ngự chủ động, cho phép các thiết bị phát hiện và tiêu diệt ngay lập tức những gói tin chứa dấu hiệu giả mạo từ máy chủ trước khi bắt đầu thực hiện các phép tính toán tốn kém tài nguyên.

image: https://nhavan.org/anh/van/mat-ma-hoc-54.jpg

Bên cạnh quá trình tạo và ký xác nhận, việc quản trị vòng đời của các khóa vật liệu mật mã và thiết lập một chiến lược tiêu hủy dữ liệu nghiêm ngặt đóng một vai trò trọng tâm trong việc duy trì đặc tính bảo mật tiến về phía trước. Trên thiết bị của người nhận, các khóa riêng lẻ tương ứng với những khóa công khai đã được tải lên máy chủ trung gian phải được lưu trữ trong một phân vùng bộ nhớ an toàn nhất, được cô lập hoàn toàn khỏi hệ điều hành chung nhằm chống lại các mã độc đánh cắp dữ liệu.

Khi các khóa dự phòng có chữ ký kết thúc chu kỳ hoạt động ngắn ngủi của mình và được thay thế bằng phiên bản mới, giao thức không yêu cầu xóa bỏ khóa riêng cũ ngay tức khắc, mà cho phép một khoảng thời gian ân hạn kéo dài vài ngày.

Nhiều chuyên gia bảo mật theo trường phái cực đoan đã liên tục phản biện rằng, việc giữ lại khóa cũ dù chỉ một phút cũng là một sự thỏa hiệp nguy hiểm đối với nguyên tắc bảo mật tối đa, tạo cơ hội cho kẻ thù khai thác. Mặc dù vậy, hệ thống bắt buộc phải duy trì khoảng thời gian ân hạn này để xử lý những thông điệp bị mắc kẹt do độ trễ của mạng viễn thông toàn cầu, tránh tình trạng hàng loạt tin nhắn hợp lệ bị hệ thống từ chối giải mã chỉ vì khóa công khai tương ứng vừa bị thay thế trước đó vài giây.

Ngược lại, đối với các khóa dự phòng dùng một lần, chiến lược tiêu hủy lại diễn ra một cách tàn khốc và tức thời: Ngay tại khoảnh khắc thuật toán hoàn tất việc giải mã thông điệp và dẫn xuất khóa phiên bí mật, thiết bị sẽ phát lệnh ghi đè dữ liệu ngẫu nhiên lên vùng nhớ chứa khóa riêng dùng một lần, xóa sổ nó vĩnh viễn khỏi mọi không gian vật lý, bất chấp rủi ro có thể gây lỗi nếu quá trình xử lý tiếp theo gặp sự cố phần mềm.

### Tiến trình khởi tạo phiên liên lạc từ phía thiết bị của người gửi thông điệp

Khi người gửi thông điệp quyết định thiết lập một kênh liên lạc an toàn hoàn toàn mới, thiết bị của họ sẽ chủ động thực hiện tiến trình khởi tạo phiên thông qua việc kết nối trực tiếp với máy chủ trung gian để truy xuất một gói khóa vật liệu mật mã hoàn chỉnh của người nhận. Gói dữ liệu quý giá này bao gồm một loạt các mảnh ghép phức tạp: Khóa định danh dài hạn, khóa dự phòng nền tảng đường cong elliptic có chữ ký, một khóa hậu lượng tử được ưu tiên là khóa dùng một lần nếu kho lưu trữ chưa cạn kiệt, cùng với các chuỗi định danh nhận diện tương ứng.

Ngay sau khi tiếp nhận gói dữ liệu, hệ thống không vội vàng thực hiện các phép toán mã hóa, mà phải tiến hành một chu trình xác minh toàn vẹn dữ liệu vô cùng khắt khe đối với tất cả các chữ ký điện tử đính kèm. Mọi lập luận phản biện cho rằng việc xác minh chữ ký làm chậm trễ quá trình trải nghiệm người dùng trong thời đại giao tiếp tức thời đều bị hệ thống bác bỏ một cách kiên quyết, bởi lẽ bất kỳ sự nhân nhượng nào ở bước này cũng đồng nghĩa với việc mở toang cánh cửa cho các cuộc tấn công thao túng gói tin.

Nếu phát hiện ra dù chỉ một sai lệch nhỏ nhất trong quá trình xác thực toán học, chứng tỏ gói khóa đã bị giả mạo trên đường truyền hoặc máy chủ đã cố tình cung cấp dữ liệu độc hại, phần mềm sẽ kích hoạt cơ chế phòng vệ tự động, lập tức hủy bỏ hoàn toàn toàn bộ giao thức đàm phán và phát ra cảnh báo an ninh cho người dùng.

Trái lại, nếu vượt qua được cánh cổng kiểm duyệt khắt khe này, thiết bị sẽ tự động sinh ra một cặp khóa tạm thời mới tinh, sẵn sàng bước vào giai đoạn nhào nặn ra các chuỗi bí mật chung mang tính chất quyết định.

Tại trung tâm của quá trình khởi tạo phiên, thiết bị của người gửi tiến hành thực thi một chuỗi các phép tính toán học phức tạp nhằm thiết lập khóa phiên bí mật chung thông qua một hàm dẫn xuất khóa được thiết kế đặc biệt. Trước tiên, thiết bị sẽ vận dụng cơ chế đóng gói khóa hậu lượng tử để mã hóa một bí mật chung vào bên trong một bản mã hậu lượng tử, đồng thời thực hiện tối đa bốn phép tính nhân vô hướng theo thuật toán Diffie – Hellman cổ điển giữa các cặp khóa khác nhau nhằm xác lập quyền sở hữu danh tính.

Điểm cốt lõi tạo nên sự khác biệt của giao thức Post – Quantum Extended Diffie – Hellman so với các phiên bản tiền nhiệm chính là cách thức hệ thống ghép nối bí mật chung hậu lượng tử vào phần đuôi của chuỗi vật liệu cổ điển trước khi đưa toàn bộ hỗn hợp này đi qua màng lọc của hàm dẫn xuất khóa. Giới học thuật nghiên cứu toán học ứng dụng đã từng đưa ra các phân tích phản biện vô cùng chi tiết, nghi ngờ rằng việc kết hợp trực tiếp hai nguồn entropy hoàn toàn khác biệt về cấu trúc toán học có thể tạo ra những điểm yếu bất ngờ làm suy giảm [tính ngẫu nhiên](https://nhavan.vn/bai-viet/su-kien-ngau-nhien) của chuỗi khóa đầu ra.

Dập tắt mọi nghi ngờ, các [tác giả](https://nhavan.vn/bai-viet/tac-gia-tac-pham-nguoi-doc) của giao thức đã chứng minh bằng toán học hình thức rằng cấu trúc ghép nối liên hoàn này không những không phá vỡ tính độc lập của từng nguồn dữ liệu, mà còn ép buộc bất kỳ thế lực tấn công nào cũng phải đồng thời giải quyết thành công cả bài toán logarit rời rạc siêu khó lẫn bài toán học với lỗi trên mạng tinh thể để có thể truy xuất ngược lại dữ liệu gốc.

Sau khi hàm dẫn xuất khóa hoàn thành sứ mệnh chiết xuất ra khóa phiên bí mật, thiết bị của người gửi sẽ tuân thủ nghiêm ngặt nguyên tắc vệ sinh không gian số bằng cách lập tức tiêu hủy toàn bộ các khóa tạm thời và các biến trung gian, không để lại bất kỳ dấu vết nào trên bộ nhớ RAM.

[Giai đoạn cuối](https://nhavan.vn/bai-viet/ham-luong-cafe) cùng trong quy trình khởi tạo phiên từ phía người gửi là việc xây dựng các khối dữ liệu liên kết được xác thực và tiến hành quá trình mã hóa thông điệp ban đầu trước khi đẩy nó lên hệ thống đường truyền internet toàn cầu. Dữ liệu liên kết này được hình thành bằng cách tuần tự hóa cấu trúc của các khóa định danh dài hạn của cả hai bên giao tiếp, tạo ra một lớp màng bọc thông tin có khả năng chống lại mọi hành vi chỉnh sửa trái phép từ các nút mạng trung gian.

Đặc biệt, để ngăn chặn tận gốc rễ một biến thể tấn công cực kỳ nguy hiểm có tên gọi là tấn công tái mã hóa cơ chế đóng gói khóa, giao thức đã bắt buộc phải đưa thêm toàn bộ cấu trúc byte của khóa công khai hậu lượng tử vào bên trong khối [dữ liệu liên kết](https://nhavan.vn/bai-viet/thuat-toan-aead) này.

Quan điểm phản biện cho rằng thao tác này là thừa thãi và chỉ làm gia tăng kích thước của gói tin ban đầu một cách không cần thiết, đặc biệt là trong bối cảnh các hàm cơ chế đóng gói khóa hiện đại đã tích hợp sẵn tính năng xác thực cục bộ. Mặc dù vậy, thiết kế của giao thức vẫn kiên định với quyết định này, bởi lẽ không phải mọi thuật toán hậu lượng tử được các cơ quan chức năng phê chuẩn đều tự động mang theo khả năng chống tái mã hóa ở cấp độ bản mã.

Bằng cách gắn kết chặt chẽ bản mã hậu lượng tử với một mạng lưới nhận dạng danh tính thông qua lược đồ mã hóa xác thực mạnh mẽ, mọi nỗ lực của kẻ thù nhằm đánh cắp bí mật chung cũ để đóng gói lại cho một phiên liên lạc giả mạo mới đều sẽ trở thành công cốc, bởi thiết bị của người nhận sẽ dễ dàng phát hiện ra sự [bất đồng bộ](https://nhavan.vn/bai-viet/giao-thuc-x3dh) trong khối dữ liệu liên kết và lập tức vô hiệu hóa thông điệp độc hại.

### Quá trình tiếp nhận thông điệp, giải mã và hoàn tất việc xác thực lẫn nhau

Khi thiết bị của người nhận trực tuyến trở lại và tải về được thông điệp ban đầu từ máy chủ trung gian, toàn bộ quy trình tiếp nhận và giải mã sẽ ngay lập tức được khởi động, mở đầu bằng quá trình tra cứu và phân loại các định danh khóa đã được chỉ định. Phần đầu của thông điệp được cấu trúc một cách vô cùng minh bạch, liệt kê rõ ràng các chuỗi định danh nhận diện của từng chiếc khóa dự phòng và khóa dùng một lần mà người gửi đã quyết định sử dụng trong quá trình khởi tạo phiên.

Thông qua các chuỗi định danh này, hệ thống sẽ tiến hành rà soát các phân vùng bộ nhớ an toàn để truy xuất chính xác các khóa riêng lẻ tương ứng, tạo tiền đề toán học cho các bước giải mã chuyên sâu phía sau.

Một trong những lỗ hổng kỹ thuật thường xuyên bị các nhà phân tích lỗi phần mềm mang ra phản biện chính là rủi ro xảy ra hiện tượng xung đột không gian định danh, tức là việc hai khóa vật liệu khác nhau lại tình cờ sinh ra chung một chuỗi nhận diện ngẫu nhiên. Nếu viễn cảnh trớ trêu này thực sự xảy ra trong môi trường vận hành thực tế, thiết bị của người nhận sẽ truy xuất nhầm khóa riêng lẻ, dẫn đến hậu quả tất yếu là toàn bộ quy trình giải mã cơ chế đóng gói khóa hậu lượng tử sẽ ngay lập tức trả về một mã lỗi không thể khắc phục.

Nhận diện rõ ràng rủi ro này, kiến trúc sư của giao thức đã khuyến nghị sử dụng các thuật toán băm tạo định danh có độ dài đủ lớn, kết hợp với các cơ chế kiểm tra tính duy nhất trực tiếp ngay tại thời điểm tạo khóa, từ đó hạ thấp xác suất xảy ra xung đột định danh xuống mức tiệm cận bằng không, đảm bảo độ ổn định tối đa cho trải nghiệm kết nối.

Với các khóa riêng lẻ đã được truy xuất thành công từ bộ nhớ an toàn, thiết bị của người nhận tiến hành thực thi lại một cách độc lập toàn bộ các phép tính toán học mà người gửi đã thực hiện trước đó nhằm dẫn xuất ra khóa phiên bí mật. Điểm xuất phát của tiến trình này là việc sử dụng khóa riêng hậu lượng tử để giải mã bản mã đóng gói, từ đó thu hồi lại bí mật chung lượng tử, tiếp nối bằng việc thực hiện các phép nhân vô hướng của hệ thống đường cong toán học dựa trên nguyên tắc đối xứng của thuật toán Diffie – Hellman.

Sự hoàn hảo của toán học thể hiện ở chỗ, nếu toàn bộ quá trình truyền tải dữ liệu diễn ra một cách minh bạch và không có bất kỳ sự can thiệp ác ý nào từ bên thứ ba, kết quả đầu ra của hàm dẫn xuất khóa trên thiết bị người nhận sẽ giống hệt đến từng byte dữ liệu so với chuỗi khóa trên thiết bị người gửi.

Các chuyên gia đánh giá độc lập từng đưa ra phản biện rằng, việc bắt buộc thiết bị tiếp nhận phải tiến hành lại toàn bộ các phép tính khổng lồ này sẽ tạo ra một khoảng thời gian trễ nhất định, làm suy giảm tốc độ hiển thị tin nhắn đối với người dùng cuối trong các cuộc gọi hoặc hội thoại trực tiếp.

Phản ứng trước [vấn đề](https://nhavan.vn/bai-viet/hieu-sau-van-de) này, các nghiên cứu thực nghiệm đã chứng minh sức mạnh của kiến trúc vi xử lý đa nhân hiện đại, cho phép các thiết bị thực hiện tính toán song song các phép nhân vô hướng và thuật toán mạng tinh thể chỉ trong thời lượng chưa đầy một cái chớp mắt, hoàn toàn không gây ra bất kỳ sự khó chịu nào cho con người.

Độ trễ siêu nhỏ này là một sự đánh đổi hoàn toàn xứng đáng, mang lại một sự cam đoan chắc nịch về mặt toán học rằng khóa phiên bí mật được tạo ra thực sự an toàn và chỉ có duy nhất hai thiết bị hợp pháp mới nắm giữ quyền kiểm soát.

Bước cuối cùng để hoàn thiện vòng cung bảo mật của giao thức Post – Quantum Extended Diffie – Hellman chính là việc hoàn tất quá trình giải mã thông điệp và khởi động các cơ chế dọn dẹp hệ thống. Sử dụng khóa phiên bí mật vừa mới được thiết lập thành công cùng với khối dữ liệu liên kết được tái cấu trúc, thiết bị của người nhận sẽ thử giải mã thân nội dung của gói tin ban đầu thông qua lược đồ mã hóa xác thực.

Nếu kết quả trả về là một lỗi xác thực dữ liệu, phần mềm sẽ kết luận rằng thông điệp đã bị làm sai lệch trên đường truyền hoặc người gửi đã không sử dụng đúng các tham số cấu hình tĩnh, và hệ thống sẽ lạnh lùng hủy bỏ giao thức, đồng thời xóa ngay lập tức khóa phiên bí mật vừa được sinh ra.

Ngược lại, nếu quy trình giải mã diễn ra suôn sẻ và hiển thị ra nội dung thực sự của tin nhắn, thiết bị sẽ ngay lập tức phát lệnh tiêu hủy vĩnh viễn khóa dự phòng dùng một lần và khóa dự phòng hậu lượng tử dùng một lần đã được sử dụng trong phiên, bảo vệ đặc tính tiến về phía trước theo đúng cam kết.

Nhiều chuyên gia thiết kế hệ thống vẫn tỏ ra hoài nghi và phản biện về sự an toàn lâu dài của một khóa phiên tĩnh được tạo ra từ giao thức này nếu nó được tái sử dụng để mã hóa hàng loạt các tin nhắn kế tiếp.

Giải đáp cho lo ngại này, kiến trúc tổng thể quy định rõ ràng rằng giao thức đàm phán khóa ban đầu này chỉ đóng vai trò như một người mở đường, ngay sau khi kết nối thành công, hệ thống sẽ lập tức bàn giao quyền điều khiển cho một giao thức liên lạc tiến hóa liên tục khác, giúp tự động xoay vòng và ngẫu nhiên hóa các bộ khóa cho mỗi tin nhắn gửi đi, từ đó chấm dứt hoàn toàn nguy cơ bị lộ lọt dữ liệu do việc [lạm dụng](https://nhavan.vn/bai-viet/nghia-vu-cha-me) khóa phiên bí mật dài hạn.

## Đánh giá toàn diện về các rủi ro an ninh và giới hạn của hệ thống phòng thủ

Dù được xây dựng dựa trên những thành tựu toán học tinh hoa nhất của nhân loại và được giới hạn bởi hàng loạt quy tắc xác thực khắt khe, không một hệ thống mật mã học nào có thể được xem là một pháo đài bất khả chiến bại trước mọi loại hình tấn công trên không gian mạng. Quá trình đánh giá một cách minh bạch, khách quan và toàn diện về những khiếm khuyết cũng như các rủi ro an ninh tiềm ẩn của giao thức Post – Quantum Extended Diffie – Hellman là một tiêu chuẩn bắt buộc nhằm giúp các tổ chức vận hành [thấu hiểu](https://nhavan.vn/bai-viet/chua-hieu-dan-ong) chính xác năng lực phòng thủ của hệ thống.

Trong phần này, những khía cạnh tối quan trọng về mặt an toàn thông tin sẽ được đưa ra mổ xẻ một cách chi tiết, bắt đầu bằng việc phân tích năng lực bảo vệ tính bí mật tiến về phía trước và sức chống chịu vững vàng của nó trước một đối thủ sử dụng công nghệ điện toán lượng tử mang tính thụ động. Không dừng lại ở những lời ca ngợi, phần phân tích tiếp theo sẽ thẳng thắn đối diện với một lỗ hổng mang tính hệ thống lớn nhất, đó chính là sự mong manh của cơ chế xác thực dựa trên nền tảng toán học cổ điển trước một kẻ thù lượng tử thực hiện chiến thuật tấn công chủ động can thiệp vào đường truyền.

Cuối cùng, việc xem xét các thuộc tính bảo vệ quyền [riêng tư](https://nhavan.vn/bai-viet/rieng-tu-tot-dep) người dùng thông qua khả năng phủ nhận mật mã, kết hợp với việc vạch trần những nguy cơ tiềm tàng phát sinh từ các bộ tạo số ngẫu nhiên kém chất lượng hoặc từ các mánh khóe lừa đảo gán nhầm danh tính, sẽ cung cấp một bức tranh toàn cảnh không hề tô hồng về những thách thức thực tế mà các chuyên gia an ninh mạng đang phải ngày đêm nỗ lực khắc phục.

### Năng lực bảo vệ tiến về phía trước và sự phòng thủ trước đối thủ lượng tử thụ động

Nền tảng giá trị cốt lõi mang lại danh tiếng cho giao thức Post – Quantum Extended Diffie – Hellman chính là năng lực vô song trong việc bảo vệ tính bí mật của các cuộc hội thoại trước sự đe dọa trực tiếp từ chiến lược thu thập trước, giải mã sau của các đối thủ lượng tử thụ động. Định nghĩa về một đối thủ lượng tử thụ động ở đây dùng để chỉ các thế lực, tổ chức tình báo sở hữu máy tính lượng tử có khả năng chạy thuật toán phá vỡ đường cong toán học, nhưng họ chỉ thực hiện việc theo dõi âm thầm, thu thập và ghi chép lại toàn bộ lưu lượng dữ liệu truyền tải qua mạng internet mà không hề có bất kỳ nỗ lực trực tiếp nào nhằm can thiệp, chỉnh sửa hoặc thay thế các gói tin đang bay trên đường truyền.

[Sức mạnh](https://nhavan.vn/bai-viet/bo-lo-tu-tin) phòng ngự chống lại kẻ thù tàng hình này phụ thuộc gần như tuyệt đối vào độ kiên cố của thuật toán học với lỗi trên mạng tinh thể, vốn chưa có bất kỳ thuật toán lượng tử tối ưu nào có thể giải quyết nhanh chóng trong thời gian ngắn. Đứng trước sự tự tin của giới công nghệ, một bộ phận không nhỏ các nhà nghiên cứu toán học thuần túy đã đưa ra các quan điểm phản biện sắc sảo, nhấn mạnh rằng tính an toàn của mật mã mạng tinh thể thực chất chỉ dựa trên niềm tin vào các giả định toán học chưa được chứng minh một cách chặt chẽ, và hoàn toàn có thể xảy ra kịch bản một thiên tài vô danh nào đó tìm ra được lối tắt để giải bài toán này mà không cần đến sức mạnh của máy tính lượng tử.

Dù nhận thức rõ ràng về giả thuyết rủi ro này, các kỹ sư thiết kế phần mềm vẫn buộc phải đặt cược vào thuật toán đã được Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ thẩm định kỹ lưỡng, bởi lẽ trong thế giới thực tại, đây là công cụ phòng vệ tối ưu nhất mà nền khoa học nhân loại đang nắm giữ để bảo vệ các dòng dữ liệu quý giá khỏi những cặp mắt dò xét từ tương lai.

Khi tiến hành đi sâu vào việc phân tích kịch bản xảy ra sự cố lộ lọt khóa riêng vật lý, năng lực bảo vệ tiến về phía trước của toàn bộ hệ thống lại một lần nữa phô diễn sức mạnh thông qua thiết kế của các khóa dự phòng dùng một lần. Giả định rằng một thiết bị di động bị cơ quan hành pháp thu giữ, và thông qua các công cụ trích xuất kỹ thuật số tiên tiến, họ chiếm đoạt thành công toàn bộ các khóa định danh dài hạn, khóa dự phòng nền tảng đường cong elliptic và khóa dự phòng hậu lượng tử cuối cùng đang còn lưu trữ trên ổ cứng.

Tuy nhiên, nếu đoạn hội thoại cần điều tra đã diễn ra trong quá khứ và nó đã kịp thời tiêu thụ một khóa dự phòng dùng một lần và một khóa hậu lượng tử dùng một lần hợp lệ, thì ngay cả khi lực lượng chức năng huy động một siêu máy tính lượng tử, họ vẫn hoàn toàn vô phương trong việc tái tạo lại khóa phiên bí mật cũ.

Sự tuyệt vọng của kẻ tấn công trong trường hợp này bắt nguồn từ việc mảnh ghép dữ liệu cốt lõi đã bị xóa đè vĩnh viễn, tạo ra một bức tường lửa cách ly rủi ro hoàn hảo, giữ cho bí mật của ngày hôm qua không bị phơi bày bởi những sai lầm của ngày hôm nay.

Dẫu vậy, giới học thuật vẫn không ngừng đưa ra những lời phản biện mang tính cảnh báo về kịch bản tồi tệ nhất khi kho dữ liệu khóa dùng một lần trên máy chủ trung gian hoàn toàn cạn kiệt do bị tấn công từ chối dịch vụ. Trong khoảnh khắc hệ thống buộc phải lùi về sử dụng duy nhất chiếc khóa hậu lượng tử cuối cùng, đặc tính bảo mật tiến về phía trước mạnh mẽ nhất sẽ ngay lập tức [biến mất](https://nhavan.vn/bai-viet/lay-lai-ca-tinh); lúc này, nếu khóa dự phòng cuối cùng bị trích xuất kết hợp với sức mạnh lượng tử phá vỡ thành phần cổ điển, toàn bộ dữ liệu mã hóa của các phiên liên lạc sử dụng chung bộ khóa dự phòng đó sẽ lập tức bị phơi bày.

image: https://nhavan.org/anh/van/mat-ma-hoc-55.jpg

Sự toàn vẹn của khả năng phòng thủ trước kẻ thù lượng tử thụ động không chỉ đặt gánh nặng lên vai hệ thống phân phối khóa, mà còn đòi hỏi một sức mạnh tuyệt đối từ lược đồ mã hóa xác thực tích hợp dữ liệu liên quan. Giao thức tin tưởng sử dụng Tiêu chuẩn mã hóa nâng cao với độ dài khóa lớn nhằm vô hiệu hóa nỗ lực bẻ khóa rút ngắn không gian tìm kiếm do thuật toán lượng tử đặc thù tạo ra, giữ cho bản thân nội dung tin nhắn không thể bị xuyên thủng ngay cả khi kẻ thù đã có trong tay máy tính lượng tử.

Ở một góc nhìn khắt khe, nhiều nhà phản biện kỹ thuật đã tỏ ra nghi ngờ về việc duy trì một thuật toán mã hóa đối xứng khối vốn đã ra đời từ vài thập kỷ trước trong kỷ nguyên lượng tử, thay vì phải nghiên cứu và thiết kế ra một lược đồ mã hóa đối xứng hậu lượng tử hoàn toàn mới để đảm bảo tính đồng bộ về mặt lý thuyết.

Giải đáp cho sự nghi ngờ có phần cực đoan này, cộng đồng mật mã học toàn cầu đã đạt được sự đồng thuận cao độ rằng khả năng kháng lượng tử của các thuật toán mã hóa khối truyền thống, đặc biệt là khi sử dụng cấu hình khóa siêu dài, đã vượt xa mức độ an toàn yêu cầu của các chuẩn mực quốc tế, và việc phát minh lại một chiếc bánh xe vốn đang lăn rất tốt là một sự lãng phí tài nguyên nghiên cứu không cần thiết.

Sự phòng thủ toàn diện của giao thức Post – Quantum Extended Diffie – Hellman trước chiến thuật thu thập trước, giải mã sau do đó không dựa trên một viên đạn bạc duy nhất, mà là kết quả của một bản giao hưởng kỹ thuật kết hợp nhuần nhuyễn giữa cơ chế đóng gói khóa phức tạp, chiến lược quản trị vòng đời khóa nghiêm ngặt và một lược đồ mã hóa đối xứng có không gian tìm kiếm vượt ngoài tầm với của công nghệ tính toán lượng tử.

### Những thách thức cốt lõi đối với tính xác thực trước đối thủ lượng tử chủ động

Trái ngược hoàn toàn với thành trì kiên cố chống lại các mối đe dọa mang tính thụ động, giao thức Post – Quantum Extended Diffie – Hellman lại vô tình phơi bày một lỗ hổng mang tính chí mạng trước sự xuất hiện của một đối thủ lượng tử chủ động, tức là những kẻ tấn công có khả năng can thiệp trực tiếp vào luồng dữ liệu mạng theo thời gian thực.

Giới hạn chết người này bắt nguồn từ một quyết định thiết kế mang tính thỏa hiệp: Toàn bộ quy trình xác thực danh tính lẫn nhau giữa hai thiết bị vẫn đang phải phụ thuộc hoàn toàn vào hệ thống khóa nền tảng đường cong toán học cổ điển, thông qua các phép toán Diffie – Hellman để khẳng định quyền sở hữu danh tính.

Nếu một nhóm tin tặc được nhà nước bảo trợ sở hữu một cỗ máy tính lượng tử hoạt động ổn định và tiến hành chặn bắt gói tin ngay trong lúc khởi tạo phiên, chúng có thể dễ dàng giải được bài toán logarit rời rạc trong vài tích tắc, từ đó tính toán ngược ra khóa riêng định danh của người nhận ngay từ khóa công khai có trên máy chủ.

Được trang bị chìa khóa vạn năng này, những kẻ tấn công có thể ngang nhiên đứng giữa cuộc hội thoại, giả mạo hoàn toàn danh tính của người nhận, tự ý sinh ra các thông số giả mạo và đánh lừa thiết bị của người gửi rằng họ đang giao tiếp với một thực thể hợp pháp, biến toàn bộ công sức mã hóa hậu lượng tử phía sau trở thành vô nghĩa.

Các nhà thiết kế giao thức đã từng phải đối mặt với những luồng phản biện vô cùng gay gắt từ giới chuyên môn, chỉ trích họ vì đã tung ra một sản phẩm mang danh xưng kháng lượng tử nhưng thực chất lại bất lực trong việc bảo vệ tính chính danh của người dùng trước một cỗ máy lượng tử thực thụ.

Đứng trước những lời chỉ trích trực diện, tổ chức phát triển giao thức đã thẳng thắn thừa nhận khiếm khuyết mang tính thời đại này và giải thích rằng, sự thỏa hiệp không phải xuất phát từ năng lực hạn chế của họ, mà bắt nguồn từ một khoảng trống to lớn trong hệ sinh thái tiêu chuẩn toán học toàn cầu.

Tại thời điểm hiện tại, cộng đồng khoa học quốc tế vẫn chưa thể đồng thuận và ban hành một tiêu chuẩn nào về cơ chế xác thực danh tính có khả năng kháng lượng tử, đồng thời vẫn duy trì được đặc tính phủ nhận mật mã cần thiết để bảo vệ quyền riêng tư người dùng.

Nếu các kỹ sư vội vàng áp dụng một thuật toán chữ ký điện tử hậu lượng tử thông thường để xác nhận danh tính, họ sẽ vô tình tạo ra những bằng chứng kỹ thuật số không thể chối cãi, từ đó tước đoạt đi khả năng từ chối việc đã từng tham gia vào một cuộc hội thoại của những người dùng có nhu cầu bảo vệ danh tính cá nhân.

Việc đánh đổi một tính năng bảo mật thiết yếu như khả năng phủ nhận chỉ để vá một lỗ hổng trong một tương lai có phần xa xôi là một quyết định tồi tệ theo đánh giá của các chuyên gia bảo vệ quyền lợi người tiêu dùng.

Cho đến khi giới toán học thế giới phát minh ra một loại chữ ký vòng hậu lượng tử hoàn hảo, đáp ứng được mọi tiêu chí khắt khe về cả mặt bảo mật lẫn quyền riêng tư, thì lỗ hổng trước các cuộc tấn công lượng tử chủ động vẫn sẽ phải chấp nhận tồn tại như một vết gợn buồn trong bức tranh toàn cảnh của giao thức Post – Quantum Extended Diffie – Hellman.

Trong khi chờ đợi một giải pháp mang tính đột phá từ giới toán học, các nền tảng ứng dụng đang phải áp dụng những biện pháp đối phó thứ cấp mang tính chất giảm nhẹ rủi ro thông qua các kênh xác minh danh tính bên ngoài băng tần. Quy trình xác minh ngoài băng tần yêu cầu người dùng phải gặp mặt trực tiếp hoặc sử dụng một hệ thống liên lạc độc lập khác để so sánh các chuỗi số an toàn, nhằm đảm bảo rằng khóa định danh đang lưu trữ trên thiết bị thực sự thuộc về đúng chủ nhân của nó chứ không phải là đồ giả mạo do một máy tính lượng tử tạo ra ở giữa đường truyền.

Một điểm sáng đáng chú ý để phản biện lại những sự tuyệt vọng thái quá là chi phí [tài chính](https://nhavan.vn/bai-viet/tien-bac-cua-cai) và thời gian để vận hành một hệ thống tính toán lượng tử bẻ khóa theo thời gian thực đối với từng phiên liên lạc riêng lẻ là cực kỳ đắt đỏ, khiến cho chiến dịch tấn công chủ động diện rộng trở thành một điều gần như bất khả thi trong tương lai gần.

Kẻ thù buộc phải lựa chọn mục tiêu một cách cực kỳ chọn lọc, thường là các nhân vật quan trọng cấp nhà nước, thay vì lãng phí tài nguyên lượng tử để theo dõi những công dân bình thường.

Sự thật phũ phàng này không làm giảm đi tính cấp thiết của việc tìm kiếm một cơ chế xác thực hậu lượng tử thực thụ, nhưng nó cũng nhắc nhở giới chuyên môn rằng an toàn thông tin luôn là một trò chơi mang tính [kinh tế](https://nhavan.vn/bai-viet/bai-hoc-cuoi-nam), nơi mà bức tường phòng thủ hiện tại của giao thức Post – Quantum Extended Diffie – Hellman đã đẩy chi phí tấn công của tin tặc lên một ngưỡng cao đến mức khó có thể biện minh cho hành động của chúng.

### Đặc tính phủ nhận mật mã và các lỗ hổng tiềm ẩn từ yếu tố con người

Khả năng phủ nhận mật mã là một trong những thuộc tính bảo vệ nhân quyền sâu sắc nhất được tích hợp sâu vào bên trong triết lý thiết kế của giao thức Post – Quantum Extended Diffie – Hellman, cho phép những người tham gia giao tiếp có thể tự do trao đổi thông tin mà không bao giờ bị ràng buộc bởi những bằng chứng kỹ thuật số không thể chối cãi.

Cơ chế tuyệt vời này hoạt động dựa trên sự thiếu vắng hoàn toàn của các chữ ký điện tử áp đặt trực tiếp lên từng nội dung thông điệp; thay vào đó, quá trình xác thực chỉ dựa vào các hàm tính toán bí mật chung mà bản thân mỗi bên đều có khả năng tự mình giả mạo nếu họ chỉ sử dụng khóa riêng của chính mình.

Sự tinh tế này đảm bảo rằng, nếu một đoạn hội thoại bị rò rỉ ra công chúng, nạn nhân hoàn toàn có thể lớn tiếng phản bác và khẳng định trước tòa án rằng kẻ tung tin đã tự tạo ra các bằng chứng ngụy tạo từ khóa riêng của chúng, và hoàn toàn không có một thuật toán toán học nào có thể đứng ra chứng minh tính xác thực của luồng thông tin đó.

Các chuyên gia pháp lý theo đường lối bảo thủ đã liên tục đưa ra những lời phản biện gay gắt, cho rằng việc cung cấp cho công dân một khả năng nói dối hoàn hảo về các hoạt động trên không gian mạng sẽ tiếp tay cho các tội phạm hình sự trốn tránh sự trừng phạt của hệ thống [pháp luật](https://nhavan.vn/bai-viet/do-luong-phap-luat), biến các ứng dụng nhắn tin thành thiên đường của sự gian dối.

Đứng vững trước áp lực chính trị, các nhà thiết kế giao thức kiên định lập luận rằng quyền được giao tiếp ẩn danh và quyền không bị kết tội sai dựa trên các dữ liệu máy tính dễ bị thao túng là những quyền cơ bản của con người, và việc xây dựng một hệ thống giám sát không thể chối cãi mới thực sự là một mối đe dọa mang tính hiện sinh đối với một [xã hội](https://nhavan.vn/bai-viet/hoc-cach-that-bai) tự do dân chủ.

Mặc dù có những triết lý bảo vệ người dùng cao đẹp, hệ thống kỹ thuật của giao thức vẫn tiềm ẩn những khiếm khuyết chết người nếu quá trình vận hành gặp phải sự cố cạn kiệt tài nguyên, dẫn đến các cuộc tấn công phát lại thông điệp vô cùng tinh vi. Khi một máy chủ trung gian không thể cung cấp cho thiết bị của người gửi các khóa dự phòng dùng một lần do đã phân phát hết, hệ thống buộc phải lùi về sử dụng khóa dự phòng hậu lượng tử cuối cùng, vốn dĩ không tự động tiêu hủy sau một lần sử dụng.

[Nắm bắt](https://nhavan.vn/bai-viet/nghe-thuat-mo-ho) lấy khe hở tử huyệt này, một kẻ tấn công khôn ngoan có thể âm thầm sao chép lại nguyên vẹn thông điệp ban đầu và liên tục ném nó về phía thiết bị của người nhận hàng chục, thậm chí hàng trăm lần, buộc thiết bị này phải mù quáng tính toán và thiết lập ra hàng trăm khóa phiên bí mật giống hệt nhau một cách vô thức.

Hậu quả của hiện tượng tái sử dụng khóa phiên trong các lược đồ mã hóa đối xứng tiếp theo là một thảm họa không thể bào chữa, bởi lẽ việc mã hóa hai [đoạn văn](https://nhavan.vn/bai-viet/bat-dau-moi-thu) bản khác nhau bằng cùng một bộ khóa mật mã sẽ mở toang cánh cửa cho các thuật toán phân tích logic đơn giản tiến hành bóc tách toàn bộ nội dung văn bản thô.

Những tiếng nói phản biện về sự bất cẩn trong thiết kế cơ chế dự phòng cuối cùng này đã buộc các kiến trúc sư mạng phải yêu cầu việc tích hợp ngay lập tức các giao thức liên lạc tiến hóa (ratcheting) ngay phía sau giai đoạn thiết lập ban đầu, biến chiếc khóa phiên trùng lặp thành một hạt giống ngẫu nhiên hóa liên tục, từ đó vô hiệu hóa hoàn toàn ý đồ khai thác lỗi phát lại của giới tin tặc chuyên nghiệp.

image: https://nhavan.org/anh/van/mat-ma-hoc-56.jpg

Khép lại những vấn đề về kỹ thuật toán học, lỗ hổng lớn nhất và cũng là khó khắc phục nhất của giao thức Post – Quantum Extended Diffie – Hellman lại xuất phát từ chính những mánh khóe [lừa đảo](https://nhavan.vn/bai-viet/phu-nu-nguy-hiem) phi kỹ thuật mang tên cuộc tấn công gán nhầm danh tính, vốn đánh trực diện vào yếu điểm của yếu tố con người.

Trong kịch bản này, một kẻ tấn công gian xảo không cần phải có trong tay bất kỳ một siêu máy tính lượng tử nào; chúng chỉ cần khéo léo can thiệp và cung cấp cho người gửi một chuỗi định danh nhận diện của người nhận hợp pháp, nhưng lại thao túng các kênh thông tin ngoài luồng để khiến người gửi tin tưởng rằng đó là chuỗi định danh của một người bạn khác.

Khi nạn nhân thực hiện thao tác so sánh mã ngoài băng tần, họ sẽ xác nhận chính xác các tham số bảo mật nhưng lại vô tình ấn định niềm tin đó cho sai đối tượng, dẫn đến việc họ an tâm gửi các thông tin tuyệt mật cho một người hoàn toàn xa lạ hoặc cho chính kẻ lừa đảo đang mạo danh. Nhiều nhóm nghiên cứu giải pháp phòng ngừa đã đề xuất phản biện rằng, việc nhúng thêm vô số [thông tin cá nhân](https://nhavan.vn/bai-viet/bao-ve-du-lieu) như số điện thoại, địa chỉ thư điện tử hay số căn cước công dân vào bên trong khối dữ liệu liên kết được xác thực sẽ giải quyết triệt để vấn đề gán nhầm danh tính này, buộc kẻ lừa đảo phải nói dối trên một quy mô lớn và dễ bị phát hiện hơn.

Tuy nhiên, việc thực thi giải pháp này vấp phải sự phản đối kịch liệt từ các nhà hoạt động bảo vệ quyền riêng tư, bởi lẽ việc bắt buộc phải đính kèm hàng loạt dữ liệu nhạy cảm vào từng giao dịch mật mã học sẽ tạo ra những rủi ro lộ lọt thông tin không đáng có trong trường hợp hệ thống gặp sự cố, chứng minh một chân lý không bao giờ thay đổi rằng, không có một hàng rào mã hóa nào đủ sức chống lại sự ngây thơ và những sai lầm trong quá trình phán đoán của chính con người.

## Tầm quan trọng chiến lược và định hướng phát triển của mật mã học trong tương lai

Sự ra đời và quá trình hoàn thiện liên tục của giao thức Post – Quantum Extended Diffie – Hellman đánh dấu một cột mốc lịch sử vĩ đại trong cuộc chiến bảo vệ sự toàn vẹn của dữ liệu trước sự trỗi dậy mạnh mẽ của kỷ nguyên điện toán lượng tử. Bằng việc khéo léo kết hợp sức mạnh phòng thủ vững chãi của nền tảng toán [học đường](https://nhavan.vn/bai-viet/an-vat-hoc-duong) cong cổ điển cùng với khả năng chống chịu vượt thời gian của các thuật toán mạng tinh thể hiện đại, giao thức này đã tạo ra một chuẩn mực thiết kế lai vô cùng xuất sắc, bảo vệ an toàn cho hàng tỷ cuộc hội thoại trên toàn cầu trước mọi chiến dịch thu thập thông tin độc hại của các thế lực thù địch.

Dẫu cho vẫn còn tồn đọng những khiếm khuyết nhất định liên quan đến khả năng xác thực danh tính mạnh mẽ trước các đối thủ lượng tử chủ động, sự chân thành trong việc thừa nhận giới hạn kỹ thuật và những định hướng nghiên cứu minh bạch của đội ngũ phát triển đã củng cố mạnh mẽ niềm tin của cộng đồng học thuật vào tương lai của hệ thống.

Chặng đường phía trước của ngành mật mã học lượng tử ứng dụng vẫn còn rất nhiều chông gai và thử thách khắc nghiệt, đặc biệt là bài toán tìm kiếm sự cân bằng hoàn hảo giữa sức mạnh bảo mật tối đa và việc duy trì quyền lợi ẩn danh hợp pháp cho công dân, đòi hỏi một nỗ lực [hợp tác](https://nhavan.vn/bai-viet/vong-tron-hop-tac) nghiên cứu không ngừng nghỉ từ các bộ óc toán học thiên tài trên khắp thế giới.

Trong một thế giới công nghệ biến đổi không ngừng và ẩn chứa vô số những hiểm họa khôn lường, giao thức Post – Quantum Extended Diffie – Hellman sẽ tiếp tục tỏa sáng rực rỡ, đóng vai trò như một ngọn hải đăng soi đường, dẫn dắt nhân loại tiến bước một cách tự tin và an toàn vào một tương lai số hóa hoàn toàn mới mẻ và đầy hứa hẹn.

image: https://nhavan.org/anh/van/mat-ma-hoc-53.jpg