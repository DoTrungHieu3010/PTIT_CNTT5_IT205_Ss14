student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def validate_score(score_input):
    """Kiểm tra điểm hợp lệ"""
    score_input = score_input.strip()
    if score_input.count(".") > 1:
        return False
    temp = score_input.replace(".", "", 1)
    if not temp.isdigit():
        return False
    score = float(score_input)
    return 0 <= score <= 10


def find_student_by_id(records, student_id):
    """Tìm sinh viên theo mã"""
    for index, student in enumerate(records):
        if student["student_id"] == student_id:
            return index

    return -1


def calculate_average(student):
    """Tính điểm trung bình"""
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def get_rank(average):
    """Xếp loại học lực"""
    if average >= 8:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def display_grades(records):
    """Hiển thị bảng điểm"""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- BẢNG ĐIỂM SINH VIÊN ---")

    for i, student in enumerate(records, 1):
        average = calculate_average(student)
        rank = get_rank(average)
        print(
            f"{i}. [{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {average:.2f} - {rank}"
        )
    print("---------------------------")


def update_student_score(records):
    """Cập nhật điểm sinh viên"""
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()

    index = find_student_by_id(records, student_id)

    if index == -1:
        print(
            f"Không tìm thấy sinh viên mang mã "
            f"{student_id} trong hệ thống!"
        )
        return

    print("1. Toán")
    print("2. Lý")
    print("3. Hóa")
    subject = input("Chọn môn học: ")
    while True:
        score = input("Nhập điểm mới: ")
        if validate_score(score):
            score = float(score)
            break
        print(
            "Điểm số không hợp lệ. "
            "Vui lòng nhập từ 0 đến 10!"
        )

    if subject == "1":
        records[index]["math"] = score
        subject_name = "Toán"

    elif subject == "2":
        records[index]["physics"] = score
        subject_name = "Lý"

    elif subject == "3":
        records[index]["chemistry"] = score
        subject_name = "Hóa"

    else:
        print("Môn học không hợp lệ!")
        return

    print(f"Đã cập nhật điểm {subject_name} của "
        f"sinh viên '{records[index]['name']}' "
        f"thành {score}")


def generate_report(records):
    """Báo cáo đỗ trượt"""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    passed = 0
    failed = 0

    for student in records:
        average = calculate_average(student)
        if average >= 5:
            passed += 1
        else:
            failed += 1

    total = len(records)

    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn: {passed} sinh viên "
        f"({passed / total * 100:.2f}%)"
    )
    print(
        f"Số lượng trượt: {failed} sinh viên "
        f"({failed / total * 100:.2f}%)"
    )
    print("----------------------")


def find_valedictorian(records):
    """Tìm thủ khoa"""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    max_average = calculate_average(records[0])

    for student in records:
        average = calculate_average(student)
        if average > max_average:
            max_average = average
            top_student = student

    print("--- VINH DANH THỦ KHOA ---")
    print(
        f"Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )
    print(f"Điểm Trung Bình: {max_average:.2f}")
    print(
        "Chúc mừng sinh viên đã đạt thành tích "
        "xuất sắc nhất khóa!"
    )
    print("--------------------------")


def display_menu():
    """Hiển thị menu"""
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")


while True:
    display_menu()

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_grades(student_records)

        case "2":
            update_student_score(student_records)

        case "3":
            generate_report(student_records)

        case "4":
            find_valedictorian(student_records)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")