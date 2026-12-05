# Thu thập tài nguyên web từ HAR

Dùng Python 3.9 trở lên. Chạy từ thư mục gốc của kho.

```sh
python3 VKTT_core/thu_thap.py VKTT_core/van-kiep-tu-tien.vuhaiquan2k1.workers.dev.har --output /tmp/vktt-offline
python3 VKTT_core/thu_thap.py VKTT_core/van-kiep-tu-tien.vuhaiquan2k1.workers.dev.har --output /tmp/vktt-web --fetch
```

Đầu vào nhận cả ZIP chứa một HAR. Chế độ mặc định chỉ giải mã dữ liệu trong
HAR. `--fetch` tải lại các phản hồi còn thiếu và lần theo tham chiếu tĩnh
trong HTML/JavaScript, gồm import và source map khi có khai báo.
Chương trình chỉ gửi GET HTTPS đến đúng máy chủ game, bỏ URL có query và
không đi theo chuyển hướng hoặc gửi thông tin đăng nhập từ HAR.

Thư mục kết quả chứa tài nguyên và `bao_cao.json` với URL, đường dẫn,
SHA-256 và trạng thái từng mục. Chọn thư mục kết quả mới cho mỗi lần chạy.
Tài nguyên chỉ tải sau thao tác trong game cần được ghi vào HAR mới.
