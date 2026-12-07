# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không cần nhập thêm | In từng đơn dạng <i>. <mã> | <trạng thái> | <tiền> và dòng Tổng: <n> đơn | Danh sách rỗng in Chưa có đơn nào. |
| 2 | raw_code, raw_amount (kiểu str) | Đã nhận đơn <MÃ> (<tiền>). Hiện có <n> đơn. | Lỗi: Mã đơn phải có dạng PC và 4 chữ số; Lỗi: Số tiền phải là số nguyên dương |
| 3 | raw_code (kiểu str) | Đã hủy <k> đơn. | Không có đơn hoặc đơn đã hủy sẵn in Lỗi: Không có đơn <MÃ> đang chờ |
| 4 (3 thao tác) | sub_choice (kiểu str: 1, 2 hoặc 3) | Chọn 1 in Đã bỏ <k> đơn hủy. Còn <n> đơn.; chọn 2 in Đã gộp <k> đơn trùng. Còn <n> đơn.; chọn 3 in Đã đảo thứ tự danh sách. | Danh sách rỗng hoặc 1 đơn chạy bình thường không lỗi; nhập sai menu phụ in Lựa chọn không hợp lệ. |
| Menu | choice (kiểu str) | Chạy chức năng 1 đến 4, chọn 5 in Đã chốt danh sách đơn. Tạm biệt! rồi dừng | Nhập sai (chữ, số ngoài 1-5, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại |

## 2. Luồng chương trình

1. Gọi make_orders() để khởi tạo danh sách orders gồm 9 đơn mẫu ban đầu.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 5 chức năng.
   - Đọc lựa chọn choice người dùng nhập từ bàn phím.
   - Nếu choice là 1: gọi show_orders(orders), kiểm tra nếu rỗng thì báo trống, ngược lại duyệt in từng đơn kèm số thứ tự và tổng số đơn.
   - Nếu choice là 2: đọc mã đơn và số tiền, gọi add_order để kiểm tra định dạng PC + 4 chữ số và tiền nguyên dương; hợp lệ thì thêm cuối list, dính ValueError thì in Lỗi: kèm thông báo.
   - Nếu choice là 3: đọc mã đơn, gọi cancel_order duyệt tìm các đơn có mã khớp đang ở trạng thái MOI để đổi sang HUY; nếu không đổi được đơn nào thì bắt ValueError và in lỗi.
   - Nếu choice là 4: gọi clean_menu(orders) hỏi thao tác 1 (drop_cancelled), 2 (merge_duplicates) hoặc 3 (reverse_in_place) và in kết quả sau khi dọn.
   - Nếu choice là 5: in thông báo chốt danh sách và dùng break thoát chương trình.
   - Trường hợp khác: báo lựa chọn không hợp lệ và lặp lại menu.

## 3. Chạy tay compact

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 (PC1001 - MOI) | 0 -> 1 | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 0 |
| 1 (PC1002 - HUY) | 1 | [PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 0 |
| 2 (PC1003 - MOI) | 1 -> 2 | [PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006] | 2 |
| 3 (PC1003 - MOI) | 2 -> 3 | [PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006] | 4 |
| 4 (PC1004 - HUY) | 3 | [PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006] | 4 |
| 5 (PC1005 - MOI) | 3 -> 4 | [PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006] | 6 |
| 6 (PC1005 - MOI) | 4 -> 5 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006] | 8 |
| 7 (PC1005 - MOI) | 5 -> 6 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006] | 10 |
| 8 (PC1006 - MOI) | 6 -> 7 | [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004] | 12 |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa một đơn hủy phải dịch trái toàn bộ các phần tử đứng sau; nếu có n/2 đơn hủy thì tổng số phần tử bị dịch khoảng n^2 / 4 | O(n^2) |
| Dồn tại chỗ | Chỉ ghi đè hoặc hoán đổi trực tiếp từng đơn MOI về đúng vị trí mới trong 1 lượt duyệt, không dịch mảng nhiều lần (tối đa 2n lần gán) | O(n) |

Vì sao lệnh del orders[k:] ở cuối chỉ chạy một lần là chấp nhận được: Vì toàn bộ các đơn HUY đã được dồn hết về cuối danh sách nên lệnh cắt lát ở đuôi chỉ giải phóng phần tham chiếu dư thừa phía sau mà không phải dịch chuyển bất kỳ phần tử nào đứng trước, chỉ chạy đúng 1 lần nên tổng thời gian thực thi toàn bộ hàm vẫn giữ ở mức tuyến tính O(n).