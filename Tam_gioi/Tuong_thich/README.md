# Tam Giới v0.25.79 · Tương thích

Bản này dựa trên Tam Giới gốc v0.25.78. Cài [`Tam_gioi_Tuong_Thich_v02579.zip`](Tam_gioi_Tuong_Thich_v02579.zip) trong màn **Mods** và mở lại game. Gói dùng mã mod `canh_gioi_hau_hoa_than`, chung với ZIP Tam Giới v0.25.42 trong `MODS`. Chọn một bản Tam Giới cho kiếp đang chơi.

## Sửa lỗi đứng ở màn vẽ bản đồ

Ngoại giới Càn Khôn v0.4.1 thử cấp lại vật phẩm liên tục khi luật Phàm Giới từ chối. Cài [Ngoại giới Càn Khôn v0.4.2](../../MODS/Ngoai_Gioi_Can_Khon_v0.4.2.zip) để thay gói cũ. Khi lần cấp bị từ chối, bản mới đợi lần mở game hoặc chuyển địa đồ tiếp theo.

Nếu đang dùng Tam Giới Tương thích v0.25.78, sau khi thay gói Ngoại giới Càn Khôn, mở game để trình cập nhật tải v0.25.79. Bạn cũng có thể cài ZIP v0.25.79 từ màn **Mods**.

## Gói bổ sung đã duyệt

| ZIP trong `MODS` | Phiên bản |
| --- | --- |
| `Ep_Canh_Gioi_v010.zip` | 0.1.0 |
| `Hon_Phien_v026_DEV.zip` | 0.2.6-dev |
| `Ngoai_Gioi_Can_Khon_v0.4.2.zip` | 0.4.2 |
| `Thu_Canh_Gioi_v010.zip` | 0.1.0 |
| `YCanh_v028.zip` | 0.2.8 |

Bản tương thích đối chiếu mã, phiên bản và SHA-256 của toàn bộ tập tệp đã cài với các ZIP trong bảng. Một gói đã sửa nội dung hoặc nâng phiên bản cần được duyệt lại ở một bản phát hành mới.

Thử trước trong một kiếp phụ để kiểm tra hai mod cùng tác động lên cảnh giới hoặc kinh mạch. Các kiểm tra dữ liệu nhân vật của Tam Giới áp dụng trong lần thử.

## Kênh cập nhật

Bản tương thích đọc `Tam_gioi/Tuong_thich/update.json` của kho Slaydieter. Khi phát hành bản mới, tăng phiên bản và ghi kích thước, SHA-256 cho các tệp ở `update/<phiên bản>/`. Trình cập nhật kiểm tra dữ liệu trước khi ghi gói. Mở lại game để dùng bản đã tải.
