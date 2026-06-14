from core.logistics import display_flights_logistics
from core.manager import add_new_flight
from utils.time_helper import calculate_flight_eta
from utils.file_helper import initialize_log_directory

# Khởi tạo dữ liệu danh sách các chuyến bay ban đầu
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

if __name__ == '__main__':
    while True:
        print("""
        ===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
        1. Hiển thị lịch trình và Thống kê hậu cần
        2. Tiếp nhận chuyến bay mới
        3. Tính thời gian hạ cánh dự kiến (ETA)
        4. Khởi tạo thư mục lưu trữ log hệ thống
        5. Thoát chương trình
        ==================================================
        """)
        
        # Bẫy 4: Sử dụng cấu trúc chặn lỗi nhập chữ hoặc ký tự rác tại menu chính
        choice_input = input("Nhập lựa chọn của bạn: ").strip()
        
        if not choice_input.isdigit():
            print("Lỗi (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")
            continue
            
        choice = int(choice_input)
        if choice < 1 or choice > 5:
            print("Lỗi (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")
            continue

        # Điều phối luồng gọi hàm tương ứng theo lựa chọn của người dùng
        match choice:
            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case 1:
                display_flights_logistics(flights)
            case 2:
                add_new_flight(flights)
            case 3:
                calculate_flight_eta(flights)
            case 4:
                initialize_log_directory()