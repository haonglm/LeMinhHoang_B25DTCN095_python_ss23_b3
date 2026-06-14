from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    """
    Helper function kiểm tra mã chuyến bay đã tồn tại trong danh sách chưa.
    """
    clean_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == clean_id:
            return True
    return False

def add_new_flight(flight_list):
    """
    Tiếp nhận thông tin và thêm một hồ sơ chuyến bay mới vào danh sách.
    """
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    # Bẫy 1: Kiểm tra trùng mã chuyến bay
    flight_id_input = input("Nhập mã chuyến bay: ").strip()
    if flight_id_input == "":
        print("Lỗi: Mã chuyến bay không được để trống!")
        return
        
    if check_duplicate_id(flight_id_input, flight_list):
        print(f"Lỗi: Mã chuyến bay {flight_id_input.upper()} đã tồn tại trên hệ thống!")
        return

    # Vòng lặp validate số lượng hành khách
    while True:
        try:
            passengers_input = input("Nhập số lượng hành khách: ").strip()
            passengers = int(passengers_input)
            if passengers < 0:
                print("Lỗi: Số lượng hành khách phải lớn hơn hoặc bằng 0!")
                continue
            break
        except ValueError:
            print("Lỗi: Số lượng hành khách phải là số nguyên hợp lệ!")

    # Bẫy 2: Validate định dạng ngày tháng cất cánh
    while True:
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
        try:
            # Kiểm tra tính đúng chuẩn của chuỗi thời gian nhập vào
            datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
            break
        except ValueError:
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")

    # Vòng lặp validate số phút bay
    while True:
        try:
            duration_input = input("Nhập số phút bay: ").strip()
            duration_min = int(duration_input)
            if duration_min <= 0:
                print("Lỗi: Số phút bay phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print("Lỗi: Số phút bay phải là số nguyên hợp lệ!")

    # Tạo dictionary bản ghi mới và append vào danh sách toàn cục
    new_flight = {
        "flight_id": flight_id_input.upper(),
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id_input.upper()} thành công!")