while True:
    new_hires_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if new_hires_count == 0:
        print("Lỗi: Số lượng không được bằng 0. Nếu không có nhân sự mới, vui lòng không dùng phần mềm này.\n")
    elif new_hires_count < 0:
        print("Lỗi: Số lượng không thể là số âm. Vui lòng nhập lại.\n")
    else:
        print("Ghi nhận thành công!")
        break