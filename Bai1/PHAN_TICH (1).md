# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                                                  | Kết quả in ra khi hợp lệ                                     | Thông báo trong các bẫy                                                                                                                                                           |
| ----------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1           | number                                                                   | In ra dòng `Tổng: <số đơn> đơn, thu hộ <tổng tiền>` | Số đơn phải nhập là số nguyên, tổng tiền phải lớn hơn hoặc bằng 0                                                                                                    |
| 2           | string với mã, người nhân và quận, còn number với tiền thu hộ | In ra `Đã thêm đơn <mã>. Hiện có <n> đơn`           | Mã đơn không được để trống<br />Mã đơn đã tồn tại<br />Người nhận không được để trống<br />Tiền thu hộ phải là số nguyên và lớn hơn hoặc bằng 0 |
| 3           | string                                                                   | In ra đơn tìm thấy hoặc `Không tìm thấy đơn <mã>`  | Mã đơn không được để trống                                                                                                                                                  |
| 4           | string                                                                   | In ra `Quận <tên> có <k> đơn`                            | Tên quận không được để trống                                                                                                                                                 |
| Menu        | number                                                                   | In ra `Đã lưu ca làm việc. Tạm biệt!`                  | Lựa chọn không hợp lệ, vui lòng nhập từ 1-5                                                                                                                                   |

## 2. Luồng chương trình

HIện thị menu => người dùng chọn chức năng => chức năng hợp lệ thì hiển thị nội dung của chức năng đó, nếu không hợp lệ thì thông báo lỗi và hiện lại menu => sau khi chạy xong chức năng thì hiển thị lại menu để người dùng có thể chọn lại

## 3. Số lần so sánh của tra cứu

| Trường hợp  | 5 đơn mẫu | n đơn |
| -------------- | ------------ | ------- |
| Mã ở đầu   | 1            | 1       |
| Mã ở cuối   | 5            | n       |
| Mã không có | 5            | n       |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do                                                               |
| ----------- | ---------------- | :------------------------------------------------------------------- |
| 1           | O(n)             | Duyệt toàn bộ danh sách và tính tổng tiền                    |
| 2           | O(n)             | Kiểm tra trùng tất cả các đơn sau đó thêm đơn vào cuối |
| 3           | O(n)             | Duyết danh sách từ đầu đến cuối                              |
| 4           | O(n)             | Duyệt toàn bộ danh sách theo quận                               |
