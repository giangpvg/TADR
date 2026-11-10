# Nền Tảng Ôn Thi Chuẩn Đầu Ra B1 ĐHCQ — Đại Học Thủy Lợi (Local Clone)

Bản clone đầy đủ của nền tảng ôn thi B1 ĐHCQ, bao gồm toàn bộ giao diện, dữ liệu câu hỏi/từ vựng/ngữ pháp (`APP_DATA` nhúng trong `./index.html`) và đầy đủ 39 file âm thanh luyện nghe (`.mp3`).

## Cấu trúc thư mục

```text
.
├── index.html                                      # Giao diện chính & toàn bộ dữ liệu bài tập, đề thi
├── favicon.ico                                     # Icon trang web
├── start.sh                                        # Script khởi chạy local web server
├── 01_De_Thi_Mau_Chuan_B1/
│   └── Audio_Sample_Test/                          # 3 file MP3 Đề thi mẫu chuẩn B1 (Part 1, 2, 3)
└── 02_Luyen_Nghe_Audio_KET/
    ├── KET_5/                                      # 12 file MP3 Cambridge KET 5 (Tests 1-4, Parts 1-3)
    ├── KET_6/                                      # 12 file MP3 Cambridge KET 6 (Tests 1-4, Parts 1-3)
    └── KET_7/                                      # 12 file MP3 Cambridge KET 7 (Tests 1-4, Parts 1-3)
```

## Cách chạy Local

### Cách 1: Dùng script khởi chạy (Khuyên dùng để hỗ trợ đầy đủ tính năng tua/cache âm thanh)

```bash
chmod +x ./start.sh
./start.sh
```

Sau đó mở trình duyệt tại địa chỉ: `http://localhost:8000` (hoặc truyền cổng tùy chọn: `./start.sh 8080`).

### Cách 2: Chạy trực tiếp bằng Python HTTP Server

```bash
python3 -m http.server 8000
```

### Cách 3: Mở trực tiếp file HTML

Mở trực tiếp file `./index.html` bằng trình duyệt (Chrome, Edge, Firefox...).

