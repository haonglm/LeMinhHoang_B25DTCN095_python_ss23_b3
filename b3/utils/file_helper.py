import os

def initialize_log_directory():
    """
    Kiểm tra và tạo thư mục lưu trữ nhật ký bay một cách an toàn.
    """
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    dir_name = "aviation_logs"
    
    # Bẫy 3: Sử dụng os.path.exists để kiểm tra thư mục đã tồn tại từ trước chưa
    if not os.path.exists(dir_name):
        print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(dir_name)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print(f"[SYSTEM] Thư mục '{dir_name}' đã tồn tại, bỏ qua bước khởi tạo.")