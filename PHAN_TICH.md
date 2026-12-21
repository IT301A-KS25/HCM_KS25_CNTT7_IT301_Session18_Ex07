# Phân tích và thiết kế: lịch hẹn Vinmec

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch hẹn | Chọn 1 | In lịch theo giờ tăng dần, cùng giờ thì mã tăng dần | Lịch trống: Không còn lịch hẹn |
| 2. Thêm lịch hẹn | Mã hẹn, giờ khám | Thêm lịch và in vị trí | Mã sai: Mã hẹn phải có dạng VM và 4 chữ số; mã trùng: Mã hẹn đã có: <mã>; giờ sai: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00 |
| 3. Gọi bệnh nhân tiếp theo | Chọn 3 | Lấy lịch sớm nhất và in mã, giờ hẹn | Lịch trống: Lỗi: Không còn lịch hẹn |
| 4. Chọn giải pháp | Nhập 1 hoặc 2 | Chuyển giải pháp và giữ nguyên dữ liệu | Sai: Lỗi: Giải pháp phải là 1 hoặc 2 |
| 5. Đo so sánh | Chọn 5 | In thời gian hai giải pháp với n = 100, 200, 400 | Không có |
| 6. Thoát | Chọn 6 | In Tạm biệt! | Sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình
Tạo lịch mẫu bằng make_schedule(), ban đầu sử dụng giải pháp 2.
Hiện menu và nhận lựa chọn.
Chọn xem lịch: gọi snapshot() và in danh sách.
Chọn thêm lịch: nhập mã và giờ, gọi add().
Chọn gọi bệnh nhân: gọi pop_next() để lấy lịch sớm nhất.
Chọn giải pháp: gọi switch() để chuyển đổi nhưng giữ nguyên lịch và mã đã dùng.
Chọn đo: gọi benchmark() để đo thời gian.
Chọn thoát: kết thúc chương trình.

## 3. Hai giải pháp: ý tưởng, hình, mã giả
Giải pháp 1 – ScheduleV1

Thêm lịch hẹn mới vào cuối danh sách.
Dùng Bubble Sort để sắp xếp lại toàn bộ lịch.
Duyệt danh sách tìm vị trí của lịch vừa thêm.
Cách làm đơn giản nhưng phải sắp xếp lại nhiều phần tử sau mỗi lần thêm.

Mã giả:
Thêm lịch mới vào cuối danh sách
Dùng Bubble Sort sắp xếp toàn bộ danh sách
Duyệt danh sách tìm mã vừa thêm
Trả về vị trí + 1

Giải pháp 2 – ScheduleV2

Danh sách luôn được giữ đúng thứ tự.
Dùng tìm kiếm nhị phân để tìm vị trí cần chèn.
Dùng insert() để đưa lịch vào vị trí đó.
Không sắp xếp lại toàn bộ danh sách sau mỗi lần thêm.

Mã giả:
left = 0
right = số lịch hiện có
Trong khi left < right:
    mid = (left + right) // 2
    Nếu lịch tại mid nhỏ hơn lịch mới:
        left = mid + 1
    Ngược lại:
        right = mid
Chèn lịch mới tại left
Trả về left + 1

## 4. Số phép so sánh mỗi lần thêm
| Giải pháp | Cách thực hiện | Độ phức tạp
|---|---|---|
| Giải pháp 1 | Bubble Sort xếp lại danh sách, sau đó tìm vị trí. Xấu nhất khoảng n(n-1)/2 phép so sánh khi xếp. | O(n²)
| Giải pháp 2 | Tìm vị trí bằng tìm kiếm nhị phân, cần khoảng log₂(n) phép so sánh. Chèn vào list có thể phải dịch tối đa n phần tử. | O(n) tổng thời gian, O(log n) phép so sánh tìm vị trí

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm hơn khi lịch dài vì phải xếp lại toàn bộ danh sách. | Nhanh hơn, tìm vị trí bằng tìm kiếm nhị phân. |
| Bộ nhớ | O(n) để lưu danh sách. | O(n) để lưu danh sách. |
| Độ dễ đọc | Dễ hiểu vì thêm cuối rồi sắp xếp. | Cần hiểu thêm tìm kiếm nhị phân. |
| Dễ bảo trì | Cấu trúc đơn giản, dễ sửa. | Các bước tìm vị trí và chèn rõ ràng. |
| Phù hợp bối cảnh | Phù hợp khi số lượng lịch ít. | Phù hợp hệ thống nhận nhiều lịch hẹn liên tục. |

Phiên bản Python, máy đo: Python 3.14.5, win 11 , i3-1115G4

| n | giải pháp 1 (ms) | giải pháp 2 (ms) | 
|---|---|---|---|
| 100 | 14.6 | 0.2 
| 200 | 88.9 | 0.3
| 400 | 615.0 | 1.2

## 6. Lựa chọn
Chọn giải pháp 2 – ScheduleV2.

Hệ thống Vinmec thường xuyên nhận thêm lịch hẹn nên cần tìm vị trí nhanh mà không phải sắp xếp lại toàn bộ danh sách sau mỗi lần thêm.

Giải pháp 2 dùng tìm kiếm nhị phân để tìm vị trí, sau đó chèn lịch vào đúng vị trí. Giải pháp này cũng đáp ứng yêu cầu thêm 5.000 lịch hẹn trong thời gian dưới 2 giây.