# Phân tích và thiết kế: báo cáo ca Petrolimex

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem nhật ký bơm | Không nhập | Từng dòng mã, nhiên liệu, số lít | Nhật ký rỗng: Nhật ký đang trống. |
| 2. Ghi lần bơm | Nhiên liệu (str), số lít (str) | Đã ghi <mã>: <nhiên liệu> <lít> lít. | Sai loại: Lỗi: Nhiên liệu phải là RON95, E5 hoặc DO; sai lít: Lỗi: Số lít phải từ 0.1 đến 200, tối đa 1 chữ số thập phân |
| 3. Báo cáo ca | Ngưỡng lít (str) | Tổng 3 loại, mã lớn nhất, danh sách từ ngưỡng trở lên | Rỗng trả 0 và không có; bằng nhau lấy mã đầu; ngưỡng sai báo lỗi như parse_liters |
| 4. Đo bản cũ và bản mới | Không nhập | Bảng thời gian (ms) với n = 500, 1000, 2000 | Không có |
| 5. Thoát | Không nhập | Đã chốt ca. Tạm biệt! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Luồng chương trình: Khởi tạo nhật ký mẫu make_log() -> lặp hiện menu chính đọc lựa chọn 1-5 bằng match case -> gọi hàm xử lý tương ứng (nhập sai báo lỗi rồi quay lại menu).

## 2. Phân tích report_slow

| Dòng lệnh | Số node đi qua hoặc phần tử bị chép mỗi lần | Tổng theo n | Lý do |
|---|---|---|---|
| log.count() | n node | n | Duyệt hết danh sách từ head đến None để đếm |
| log.get(i) | i node (chạy lại từ head) | n * (n - 1) / 2 | Mỗi chỉ số i đều phải đi lại từ đầu |
| totals = ... | Chép 3 phần tử của tuple | 3 * n | Tuple không đổi được tại chỗ nên tạo tuple mới mỗi lần |
| over = over + [code] | Chép k phần tử hiện có của over (tối đa n) | Tối đa n * (n + 1) / 2 | Toán tử + tạo list mới và chép lại toàn bộ phần tử cũ |

Big-O thời gian, bộ nhớ phụ: Thời gian là O(n mũ 2) (do log.get(i) và nối list +), bộ nhớ phụ là O(k) với k là số phần tử trong over.

## 3. Thiết kế report_fast và số đo

Thiết kế: Duyệt một lượt duy nhất từ head đến None bằng con trỏ current = current.next, cộng dồn ba biến tổng ron95_dl, e5_dl, do_dl, cập nhật largest khi gặp số decilít lớn hơn hẳn, và dùng over.append(code) để tránh tạo list mới. Độ phức tạp thời gian giảm xuống O(n), bộ nhớ phụ là O(k).

Phiên bản Python, máy đo: Python 3.15.2, MSI GF65

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 2.2 | 0.1 |
| 1.000 | 10.4 | 0.1 |
| 2.000 | 40.7 | 0.2 |

Nhận xét khi n gấp đôi: Bản cũ tăng khoảng 4 lần (2.2 -> 10.4 -> 40.7 ms) đúng với O(n mũ 2); bản mới tăng rất chậm (khoảng 1 đến 2 lần) đúng với O(n).

## Nghiên cứu mở rộng

Node thường lưu thuộc tính ở đâu: Mỗi đối tượng Node thông thường lưu các thuộc tính (value, next) trong một dictionary nội bộ tên là __dict__, nên mỗi node phải cấp phát thêm một bảng băm nhỏ cho __dict__.

__slots__ thay đổi gì, đánh đổi: Khai báo __slots__ = (value, next) giúp Python cấp phát cố định chỗ chứa cho các thuộc tính ngay trong đối tượng và bỏ qua __dict__, giúp giảm đáng kể bộ nhớ. Đánh đổi là không thể tự thêm thuộc tính mới ngoài danh sách đã khai báo trong __slots__.

Kết quả nghien_cuu.py:
- 1 Node thường (cộng __dict__): 344 byte; 1 SlotNode (__slots__): 48 byte.
- Đỉnh tracemalloc 100.000 Node thường: 12.769.232 byte; 100.000 SlotNode: 8.764.928 byte.

Nguồn đã đọc:

1. Google AI
