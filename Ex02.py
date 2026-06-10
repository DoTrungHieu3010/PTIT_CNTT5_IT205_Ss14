# Biến total_points ở dòng 2: Là biến toàn cục (Global) vì được khai báo ở luồng chính, nằm bên ngoài hàm
# Giải thích lỗi UnboundLocalError: Do bên trong hàm có phép gán total_points, Python tự động coi đây là một biến cục bộ (Local) mới
# Nếu chỉ đọc (print): Chương trình KHÔNG bị lỗi. Python cho phép hàm đọc giá trị của biến toàn cục mà không cần khai báo thêm
# Cách sửa 1: Sử dụng từ khóa global. Dòng lệnh khai báo sẽ là: global total_points
# Cách sửa 2 (Ưu tiên): Hàm nên nhận tham số đầu vào và dùng câu lệnh return để trả về tổng điểm mới sau khi xử lý
# Biến toàn cục lưu tổng điểm hiện tại của khách hàng

total_points = 100

# Hàm cộng điểm thưởng (Dạng Pure Function: Nhận tham số và return kết quả)
def add_reward_points(current_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
    return current_points + points_earned

# Khách mua hàng được thưởng 50 điểm
# Gọi hàm và cập nhật lại giá trị cho biến toàn cục
total_points = add_reward_points(total_points, 50)

# In ra kết quả đúng theo yêu cầu hệ thống
print("Tổng điểm hiện tại của khách hàng:", total_points)