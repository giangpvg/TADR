# Thi thử nghe ngẫu nhiên

## Yêu cầu đã chốt

- Một bài gồm 15 câu: Part 1 chọn tranh (1–5), Part 2 nối thông tin (6–10), Part 3 trắc nghiệm (11–15).
- Part 1 random 5 câu từ nhiều Test trong ngân hàng KET 5–7. Part 2 và Part 3 chọn Test độc lập; mỗi Part giữ nguyên cụm 5 câu của Test được chọn.
- Không thêm audio theo yêu cầu người dùng.
- Giữ nguyên tranh, câu hỏi, bộ lựa chọn và ngữ cảnh của từng câu gốc, đặc biệt là bộ A–H riêng ở Part 2.
- Cho phép thay đổi câu trả lời trước khi nộp. Chỉ chấm điểm, hiện đáp án và giải thích sau khi nộp.

## Thiết kế

- Thêm mục “Thi thử Nghe (15 câu)” trong nhóm Kiểm tra và lối vào từ màn Luyện nghe.
- Thêm view `listening_mock` trong `index.html`, theo giao diện trắng/xanh hiện có.
- Ngân hàng nguồn: `APP_DATA.listening_practice`; giữ nguyên dữ liệu luyện tập.
- Mỗi lần tạo đề, trộn danh sách ID Part 1 rồi lấy 5 ID; chọn Test riêng cho Part 2 và Part 3, rồi lấy nguyên cụm 5 câu của mỗi Part. Không lấy lại câu Part 1 hoặc Test của chính Part tương ứng trong đề ngay trước.
- Part 2 và Part 3 có thể ngẫu nhiên trùng Test; không có ràng buộc buộc hai Part cùng Test hoặc bắt buộc khác Test.
- Lưu ID nguồn thay vì sao chép nội dung; dùng ID này tra câu, đáp án và lựa chọn đúng.
- Phiên hiện tại gồm `questionIds`, `answers`, `submitted`, lưu riêng tại `tadr_listening_mock`.
- Tạo đề, trả lời và nộp bài là các thao tác riêng; nộp xong khóa câu trả lời và tính kết quả từ đáp án nguồn.
- Câu bỏ trống tính 0 điểm. Hiển thị điểm từng Part và tổng trên 15.
- Chuyển trang hoặc tải lại giữ nguyên đề và đáp án. Tạo đề mới thay phiên hiện tại, không có hộp xác nhận.
- Reset toàn bộ phần Nghe cũng xóa phiên thi thử. Các reset từng Part/Test chỉ ảnh hưởng bài luyện tương ứng.
- Không thay đổi bài thi thử 75 phút hoặc lịch sử của bài thi đó.

## Thực hiện và nghiệm thu

| Việc | Ưu tiên | Ước lượng |
|---|---|---|
| Thêm menu/view và giao diện ba Part | P0 | 1 lượt triển khai |
| Random câu, lưu phiên, chọn/sửa đáp án | P0 | 1 lượt triển khai |
| Nộp bài, kết quả, tạo đề mới, tích hợp reset Nghe | P0 | 1 lượt triển khai |
| Kiểm tra trình duyệt desktop/mobile | P0 | 1 lượt xác minh |

- Đề nào cũng có 3 Part × 5 câu, không trùng ID, dữ liệu và lựa chọn khớp nguồn.
- Không có audio trong view mới; không lộ phản hồi đúng/sai hoặc giải thích trước nộp.
- Kiểm tra sửa đáp án, câu bỏ trống, kết quả đúng/sai, khóa sau nộp, tải lại, tạo đề mới và reset Nghe.
- Đảm bảo tiến độ luyện tập và các dữ liệu khác không bị ghi đè.

## Kiểm tra đã thực hiện

- Chạy `python -m unittest discover -s tests -p 'test_listening_mock.py' -v`: 4 kiểm tra trình duyệt đạt.
- Kiểm tra 20 lần đổi đề, cấu trúc 3 × 5 câu, thứ tự trong từng cụm và lựa chọn Test độc lập của Part 2–3, không sửa dữ liệu nguồn.
- Kiểm tra đổi lựa chọn, lưu khi chuyển trang/tải lại, bài đúng hết, bỏ trống, kết quả trộn đúng/sai và khóa sau nộp.
- Kiểm tra reset Nghe, cô lập tiến độ luyện tập/lịch sử bài thi cũ, menu mobile và bố cục desktop/mobile.
- Toàn bộ JavaScript qua kiểm tra cú pháp; không có lỗi runtime hoặc hộp thoại trong các luồng kiểm tra.
- Bài đang lưu giữ nguyên; chọn “Đề ngẫu nhiên mới” để áp dụng cách chọn Test độc lập. Kiểm tra lấy mẫu dùng seed cố định để phát hiện việc buộc chung Test mà không tạo kiểm tra ngẫu nhiên thất thường.
