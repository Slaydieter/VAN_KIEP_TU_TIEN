# Thu bản đồ và JavaScript của VKTT

Tiện ích dành cho Chrome hoặc Edge, tải các tệp tĩnh từ tab game và đóng gói thành `VKTT_ban_do_va_JS.zip`.

## Cài và chạy

1. Giải nén toàn bộ ZIP chứa tiện ích.
2. Mở `chrome://extensions` hoặc `edge://extensions`. Bật **Chế độ nhà phát triển** (*Developer mode*), bấm **Tải tiện ích đã giải nén** (*Load unpacked*) và chọn thư mục có `manifest.json`.
3. Mở tab game, bấm biểu tượng mảnh ghép trên thanh công cụ rồi chọn **VKTT – Thu bản đồ và JavaScript**. [Mở game Vạn Kiếp Tu Tiên](https://van-kiep-tu-tien.vuhaiquan2k1.workers.dev/)
4. Chọn phạm vi, bấm **Bắt đầu** rồi **Tải ZIP** khi lượt tải kết thúc. Nút **Dừng** kết thúc lượt tải và giữ các tệp đã nhận để xuất ZIP.
5. Giải nén các thư mục `map` và `assets` trong ZIP kết quả vào `VKTT_core/core`, rồi khởi động lại trình chạy từ `VKTT_core` bằng lệnh `python .\tool\chay_index.py`.

## Phạm vi tải

| Mức zoom | Toàn bộ ảnh | Phần còn thiếu |
| --- | ---: | ---: |
| `z0` | 12 | 0 |
| `z1` | 40 | 10 |
| `z2` | 135 | 39 |
| **Tổng** | **187** | **49** |

Chế độ mặc định **Phần còn thiếu** dựa trên hai bản HAR và các tệp đã lưu trong `VKTT_core` ở commit `687574e`. Chế độ **Cả ba mức zoom** tải đầy đủ các ô ảnh được liệt kê trong `meta.json` của bản đó. Cả hai chế độ đều yêu cầu `assets/index-PbX1uSj9.js`.

ZIP kết quả giữ đường dẫn `map/tiles/z*/…` và `assets/…`. Mở `bao_cao.json` để kiểm tra trạng thái từng đường dẫn, mã HTTP và mã SHA-256 của tệp đã lưu. Khi game trả về HTTP 403, 404 hoặc HTML thay cho WebP hay JavaScript, báo cáo sẽ ghi lỗi ở đường dẫn tương ứng. Tệp JavaScript có thể đổi tên khi game phát hành phiên bản mới.

Tiện ích chỉ hoạt động khi bạn bấm vào nó trên tab game và yêu cầu các đường dẫn tĩnh trong danh sách trên. Thư viện JSZip đi kèm dùng giấy phép MIT trong `vendor/LICENSE-JSZip.txt`.
