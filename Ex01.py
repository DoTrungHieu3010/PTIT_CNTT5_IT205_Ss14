# Gán sai tham số: Do truyền theo vị trí, giá trị 15000 bị gán cho discount, và 0.1  bị gán cho shipping_fee
# Sai lệch công thức: Phép nhân trở thành $100000 \times 15000$, tạo ra số trừ quá lớn khiến tổng tiền bị âm nặng 
# Lỗi TypeError: Xảy ra do thực hiện phép cộng giữa order_total (đang là kiểu NoneType) và số nguyên 5000. Python không hỗ trợ phép toán này
# Giá trị của order_total: Mang giá trị None. Vì trong hàm calculate_final_price chỉ dùng print(total) để hiển thị chứ không có câu lệnh return để trả kết quả về
# Khác biệt giữa print và return:print(total): Chỉ hiển thị giá trị ra màn hình, không lưu trữ hay tái sử dụng được
# return total: Thoát hàm và trả về giá trị để gán vào biến hoặc thực hiện các phép tính tiếp theo
# Cách sửa đổi: Thay lệnh print ở cuối hàm thành return total, đồng thời truyền đúng thứ tự đối số khi gọi hàm: calculate_final_price()

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    return total
    
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)