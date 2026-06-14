import math

def display_flights_logistics(flight_list):
    """
    Duyệt danh sách chuyến bay và thống kê số lượng thùng nước khoáng dự phòng.
    """
    if not flight_list:
        print("Hệ thống hiện chưa có chuyến bay nào!")
        return

    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list, start=1):
        passengers = flight["passengers"]
        
        # Áp dụng hàm math.ceil để làm tròn lên số thùng nước dự phòng (cứ 10 khách cần 1 thùng)
        water_blocks = math.ceil(passengers / 10)
        
        print(f"{index}. Mã: {flight['flight_id']:<6} | Khởi hành: {flight['depart_time']} | Số khách: {passengers:<3} | Dự phòng: {water_blocks} thùng nước.")