# Mở game cục bộ

Mở PowerShell trong thư mục `VKTT_core` rồi chạy lệnh sau.

```powershell
python .\tool\chay_index.py
```

Giữ cửa sổ PowerShell mở rồi vào [http://127.0.0.1:8765/index.html](http://127.0.0.1:8765/index.html).
Trình chạy dùng `VKTT_core/core` làm thư mục gốc của trang. Ví dụ, yêu cầu
`/map/tiles/meta.json` sẽ đọc `core/map/tiles/meta.json`. Đường dẫn còn
thiếu được ghi mã HTTP 404 trong PowerShell. Bấm `Ctrl+C` để dừng.

Nếu cổng 8765 đang bận, thêm `--port 8766` vào lệnh và mở địa chỉ mà chương trình in ra.

## Tiện ích Chrome và Edge

Hai gói tiện ích trong `tool/extensions` thu ảnh hoặc ô bản đồ từ tab game.
Đưa các thư mục tài nguyên trong ZIP kết quả, như `img`, `map` và `assets`,
vào `VKTT_core/core` theo đường dẫn của chúng. Bảng báo cáo của lượt thu có thể
lưu ở `tool/luu_tru/bao_cao`. Khởi động lại trình chạy sau khi bổ sung tệp.

## Thu thập tài nguyên web từ HAR

Dùng Python 3.9 trở lên. Chạy từ thư mục `VKTT_core`.

```powershell
python .\tool\thu_thap.py .\tool\luu_tru\har\van-kiep-tu-tien.vuhaiquan2k1.workers.dev.har --output .\tool\luu_tru\vktt-offline
python .\tool\thu_thap.py .\tool\luu_tru\har\van-kiep-tu-tien.vuhaiquan2k1.workers.dev.har --output .\tool\luu_tru\vktt-web --fetch
```

Đầu vào nhận cả ZIP chứa một HAR. Chế độ mặc định chỉ giải mã dữ liệu trong
HAR. `--fetch` tải lại các phản hồi còn thiếu và lần theo tham chiếu tĩnh
trong HTML/JavaScript, gồm import và source map khi có khai báo.
Chương trình chỉ gửi GET HTTPS đến đúng máy chủ game, bỏ URL có query và
không đi theo chuyển hướng hoặc gửi thông tin đăng nhập từ HAR.

Thư mục kết quả chứa tài nguyên và `bao_cao.json` với URL, đường dẫn,
SHA-256 và trạng thái từng mục. Chọn thư mục kết quả mới cho mỗi lần chạy.
Tài nguyên chỉ tải sau thao tác trong game cần được ghi vào HAR mới.

Hai HAR gốc nằm trong `tool/luu_tru/har`. Các báo cáo trong
`tool/luu_tru/bao_cao` giữ đường dẫn của tệp tại thời điểm thu thập.
