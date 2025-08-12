Game Bắn Thiên Thạch Cơ Bản
Giới thiệu
Dự án này là một trò chơi bắn thiên thạch cơ bản được phát triển bằng ngôn ngữ Python sử dụng thư viện Pygame. Trò chơi lấy cảm hứng từ các game cổ điển như Asteroids, nơi người chơi điều khiển tàu vũ trụ để bắn hạ các thiên thạch rơi xuống, tránh va chạm và thu thập vật phẩm tăng sức mạnh.
Tên dự án: Game Bắn Thiên Thạch Cơ Bản

Nhóm phát triển: Nhóm 2

Nguyễn Minh Khang (24-0-00348)
Nguyễn Hán Việt (24-0-30149)
Đặng Minh Đức (24-0-00229)

Trò chơi bao gồm các tính năng chính:

Điều khiển tàu vũ trụ di chuyển và bắn đạn.
Thiên thạch di chuyển ngẫu nhiên và xoay.
Vật phẩm tăng sức mạnh (lá chắn và súng).
Hiệu ứng vụ nổ.
Lưu điểm cao nhất và cài đặt (âm lượng, độ khó).
Menu chính, menu cài đặt, bảng điểm cao, và màn hình kết thúc trò chơi.

Yêu cầu hệ thống

Python: Phiên bản 3.6 trở lên (mã sử dụng Python 3).
Thư viện cần thiết:

Pygame (để xử lý đồ họa, âm thanh và sự kiện).
Không cần thư viện ngoài khác, nhưng mã sử dụng json và os (có sẵn trong Python chuẩn).



Lưu ý: Trò chơi yêu cầu các tài nguyên (assets) như hình ảnh và âm thanh. Các thư mục cần thiết:

assets/ (chứa hình ảnh: starfield.png, playerShip1_orange.png, laserRed16.png, missile.png, các hình meteor, explosion, shield_gold.png, bolt_gold.png, main.png).
sounds/ (chứa âm thanh: menu.ogg, getready.ogg, pew.wav, rocket.ogg, expl3.wav, expl6.wav, rumble1.ogg, tgfcoder-FrozenJam-SeamlessLoop.ogg).

Nếu thiếu tài nguyên, trò chơi có thể không chạy hoặc hiển thị lỗi.
Cài đặt

Cài đặt Python nếu chưa có: Tải từ python.org.
Cài đặt Pygame qua pip:
textpip install pygame

Tải mã nguồn: Sao chép mã Python vào một file, ví dụ main.py.
Đảm bảo cấu trúc thư mục:
textproject_folder/
├── main.py          # Mã nguồn chính
├── assets/          # Thư mục hình ảnh
│   ├── starfield.png
│   ├── playerShip1_orange.png
│   ├── laserRed16.png
│   ├── missile.png
│   ├── meteorBrown_big1.png (và các meteor khác)
│   ├── regularExplosion00.png (và các explosion khác)
│   ├── sonicExplosion00.png (và các player explosion khác)
│   ├── shield_gold.png
│   ├── bolt_gold.png
│   └── main.png     # Hình nền menu
└── sounds/          # Thư mục âm thanh
    ├── menu.ogg
    ├── getready.ogg
    ├── pew.wav
    ├── rocket.ogg
    ├── expl3.wav
    ├── expl6.wav
    ├── rumble1.ogg
    └── tgfcoder-FrozenJam-SeamlessLoop.ogg
Lưu ý: Các file tài nguyên không được cung cấp trong mã, bạn cần tải hoặc tạo chúng dựa trên tên file trong mã.

Cách chạy

Mở terminal hoặc command prompt, di chuyển đến thư mục dự án:
textcd path/to/project_folder

Chạy mã:
textpython main.py
Trò chơi sẽ khởi động với menu chính.

Lưu ý khi chạy:

Cửa sổ trò chơi có kích thước 480x600 pixels.
Đảm bảo không có lỗi đường dẫn file (kiểm tra img_dir và sound_folder trong mã).
Nếu gặp lỗi âm thanh hoặc hình ảnh, kiểm tra xem Pygame đã được cài đúng và tài nguyên tồn tại.
Trò chơi lưu file highscore.json và settings.json trong thư mục hiện tại để lưu điểm cao và cài đặt.

Cách sử dụng và chơi
Menu chính

Nhấn [ENTER] để bắt đầu trò chơi (nhập tên người chơi).
Nhấn [S] để mở menu cài đặt (điều chỉnh âm lượng và độ khó: Easy, Normal, Hard, Dangerous).
Nhấn [T] để xem top 10 điểm cao.
Nhấn [Q] để thoát.

Trong trò chơi

Điều khiển:

Mũi tên Trái/Phải: Di chuyển tàu vũ trụ.
Space: Bắn đạn (hoặc tên lửa nếu có vật phẩm tăng sức mạnh).
ESC: Thoát trò chơi.


Mục tiêu: Bắn hạ thiên thạch để kiếm điểm, tránh va chạm (giảm lá chắn). Thu thập vật phẩm:

Shield (lá chắn vàng): Tăng lá chắn.
Gun (tia sét vàng): Tăng sức mạnh bắn (bắn nhiều đạn hơn).


Thanh trạng thái:

Điểm số ở giữa trên cùng.
Thanh lá chắn ở góc trái trên.
Mạng sống (hình tàu nhỏ) ở góc phải trên.


Kết thúc trò chơi: Khi hết mạng, hiển thị điểm số và kỷ lục. Nhấn [ENTER] quay về menu, [R] chơi lại, [T] xem top điểm.

Độ khó

Easy: Thiên thạch chậm, ít hơn.
Normal: Cân bằng.
Hard: Nhanh hơn, nhiều hơn.
Dangerous: Rất nhanh và dày đặc.

Lưu trữ

Điểm cao lưu trong highscore.json (top 10).
Cài đặt (âm lượng, độ khó) lưu trong settings.json.

Các vấn đề thường gặp

Lỗi "No module named pygame": Cài Pygame qua pip.
Lỗi tải file: Kiểm tra đường dẫn assets/ và sounds/.
Âm thanh không phát: Đảm bảo Pygame mixer được khởi tạo đúng và file âm thanh tồn tại.
Trò chơi lag: Giảm FPS trong mã (mặc định 60) nếu máy yếu.
