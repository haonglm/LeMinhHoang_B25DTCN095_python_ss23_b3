from datetime import datetime, timedelta

def calculate_flight_eta(flight_list):
    """
    Tìm kiếm chuyến bay theo mã định danh và tính toán thời gian hạ cánh dự kiến.
    """
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == search_id:
            target_flight = flight
            break
            
    if target_flight is None:
        print(f"Lỗi: Không tìm thấy chuyến bay mang mã {search_id}!")
        return

    # Chuyển chuỗi depart_time thành kiểu dữ liệu datetime chuyên dụng
    depart_time_obj = datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    
    # Sử dụng timedelta cộng thêm số phút bay để tìm ra thời gian hạ cánh dự kiến
    eta_obj = depart_time_obj + timedelta(minutes=target_flight["duration_min"])
    
    print(f"-> Chuyến bay {search_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_obj.strftime('%Y-%m-%d %H:%M:%S')}")