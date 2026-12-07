# Nguồn cập nhật Tam Giới

Chỉ cập nhật bản trong kho này khi chủ kho yêu cầu.

- [Release ZIP gốc van_gioi](https://github.com/Slaydieter/VAN_KIEP_TU_TIEN/releases/tag/van_gioi)
- [ZIP gốc phiên bản 0.25.42](https://github.com/Slaydieter/VAN_KIEP_TU_TIEN/releases/download/van_gioi/Canh_Gioi_Va_Tam_Gioi_Cong_Dong_0.25.42.zip)
- [Release mới nhất của tác giả](https://github.com/HcmusKHTN/canh-gioi-va-tam-gioi-releases/releases/latest)
- [Thông báo phiên bản mới chính thức của tác giả](https://github.com/HcmusKHTN/canh-gioi-va-tam-gioi-releases/blob/main/update.json)

Đọc phiên bản trong `mod.yaml` của ZIP đang lưu và đối chiếu trường `from`
trong thông báo của tác giả. Tải các tệp ghi trong thông báo, xác minh
kích thước và SHA-256 rồi thay các tệp đó vào ZIP cài đặt. Giữ tài nguyên
từ ZIP nền để gói cài đặt có đủ bản đồ, ảnh và video. Nếu ZIP đang lưu
thấp hơn bản tối thiểu, ưu tiên ZIP đầy đủ của phiên bản đích trong release
của tác giả. Đối chiếu SHA-256 của ZIP công bố trên GitHub và các tệp trong
thông báo phiên bản mới.

Gói cài đặt gốc v0.26.01 và gói Tương thích nằm trong GitHub Releases
vì dung lượng của mỗi ZIP vượt giới hạn 100 MiB của một tệp trong nhánh.
`Tam_gioi.zip` ở thư mục này lưu bản v0.25.91. [Tải Tam Giới gốc v0.26.01](https://github.com/Slaydieter/VAN_KIEP_TU_TIEN/releases/download/tam-gioi-v0.26.01/Tam_gioi_v02601.zip)

`main.js`, `mod.yaml` và `README.md` ở thư mục này lấy từ ZIP gốc v0.26.01.

## Bản tương thích

Gói cài và kênh cập nhật của bản tương thích nằm trong
[`Tuong_thich`](Tuong_thich/README.md). Khi nâng bản tương thích từ nguồn
của tác giả, đối chiếu SHA-256 của gói nền và xác minh lại từng ZIP đã duyệt
trong `MODS`. Kiểm thử gói đúng phiên bản, gói sửa nội dung và gói ngoài
danh sách trước khi phát hành manifest mới trên kênh tương thích. Đối chiếu
gói mới với gói Tương thích ở phiên bản `from` để manifest của kênh có đủ
các tệp cần thay khi người chơi cập nhật từ phiên bản đó.
