# Nguồn cập nhật Tam Giới

Chỉ cập nhật bản trong kho này khi chủ kho yêu cầu.

- [Release ZIP gốc van_gioi](https://github.com/Slaydieter/VAN_KIEP_TU_TIEN/releases/tag/van_gioi)
- [ZIP gốc phiên bản 0.25.42](https://github.com/Slaydieter/VAN_KIEP_TU_TIEN/releases/download/van_gioi/Canh_Gioi_Va_Tam_Gioi_Cong_Dong_0.25.42.zip)
- [Thông báo phiên bản mới chính thức của tác giả](https://github.com/HcmusKHTN/canh-gioi-va-tam-gioi-releases/blob/main/update.json)

Đọc phiên bản trong `mod.yaml` của ZIP đang lưu và đối chiếu trường `from`
trong thông báo của tác giả. Tải các tệp ghi trong thông báo, xác minh
kích thước và SHA-256 rồi thay các tệp đó vào ZIP cài đặt. Giữ tài nguyên
từ ZIP nền để gói cài đặt có đủ bản đồ, ảnh và video. Nếu ZIP đang lưu
thấp hơn bản tối thiểu, lấy bản ZIP đầy đủ phù hợp trước khi ghép.

`Tam_gioi.zip` ở thư mục này là gói cài đặt. Các tệp cập nhật cũng được
lưu riêng để đối chiếu với thông báo của tác giả.

## Bản tương thích

Gói cài và kênh cập nhật của bản tương thích nằm trong
[`Tuong_thich`](Tuong_thich/README.md). Khi nâng bản tương thích từ nguồn
của tác giả, đối chiếu SHA-256 của gói nền và xác minh lại từng ZIP đã duyệt
trong `MODS`. Kiểm thử gói đúng phiên bản, gói sửa nội dung và gói ngoài
danh sách trước khi phát hành manifest mới trên kênh tương thích.
