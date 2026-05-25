raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n==== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ")
    
    if choice == "1":
      
        print("Chuỗi dữ liệu hiện tại:", raw_input)
        
    elif choice == "2":
       
        parts = raw_input.split(";")
        
       
        ten_raw = parts[0].strip()
        nam_sinh_raw = parts[1].strip()
        
        
        ten_chuan_hoa = ten_raw.title()
        
      
        nam_sinh = int(nam_sinh_raw)
        tuoi = 2026 - nam_sinh
        
        print("Họ tên sau khi chuẩn hóa:", ten_chuan_hoa)
        print("Tuổi:", tuoi)
        
    elif choice == "3":
       
        parts = raw_input.split(";")
        ten_raw = parts[0].strip()
        nam_sinh_raw = parts[1].strip()
        ten_chuan_hoa = ten_raw.title()
        
       
        danh_sach_tu = ten_chuan_hoa.split()
        
       
        ten_chinh = danh_sach_tu[-1].lower()
        
       
        chu_cai_dau = ""
        for i in range(len(danh_sach_tu) - 1):
            tu_hien_tai = danh_sach_tu[i]
            chu_cai_dau = chu_cai_dau + tu_hien_tai[0].lower()
        ma_id = ten_chinh + chu_cai_dau
        email = ma_id + nam_sinh_raw + "@gmail.com"
        
        print("Mã ID:", ma_id)
        print("Email:", email)
        
    elif choice == "4":
        print("Đã thoát chương trình. Hẹn gặp lại!")
        break
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")
