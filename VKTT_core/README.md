# Mở index.html cục bộ

Mở PowerShell trong thư mục `VKTT_core` rồi chạy lệnh sau.

```powershell
python .\chay_index.py
```

Giữ cửa sổ PowerShell mở rồi truy cập [http://127.0.0.1:8765/index.html](http://127.0.0.1:8765/index.html).
Trình chạy phục vụ `index.html` hiện có và tra tài nguyên trong `VKTT_core`,
`vktt-web`, `vktt-offline` và các HAR cùng thư mục. Đường dẫn còn thiếu sẽ được
ghi với mã HTTP 404 trong PowerShell. Bấm `Ctrl+C` để dừng.

Nếu cổng 8765 đang bận, thêm `--port 8766` vào lệnh và mở địa chỉ mà chương trình in ra.

## Thu thập tài nguyên web từ HAR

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
