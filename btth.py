raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    if not choice.isdigit() or int(choice) not in range(1, 5):
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    choice = int(choice)

    if choice == 1:
        print("\nChuỗi dữ liệu gốc:")
        print(raw_input)
    elif choice == 2:
        parts = raw_input.split(";")
        name_raw = parts[0].strip().title()
        year = int(parts[1].strip())
        age = 2026 - year

        print("\n--- THÔNG TIN CHUẨN HÓA ---")
        print(f"Họ tên: {name_raw}")
        print(f"Năm sinh: {year}")
        print(f"Tuổi: {age}")
    elif choice == 3:
        parts = raw_input.split(";")
        name_raw = parts[0].strip().title()
        year = parts[1].strip()

        name_parts = name_raw.split()
        ho = name_parts[0]
        ten_dem = name_parts[1] if len(name_parts) > 2 else ""
        ten_chinh = name_parts[-1]

        email = (ho[0] + ten_dem[:1] + ten_chinh).lower() + "@company.com"
        id_code = ten_chinh.upper() + year[-2:]
        print("\n===== THẺ THÀNH VIÊN =====")
        print(f"{'Mã ID:':<12}{id_code}")
        print(f"{'Họ tên:':<12}{name_raw}")
        print(f"{'Email:':<12}{email}")
        print(f"{'Năm sinh:':<12}{year}")
        print("===========================")
    elif choice == 4:
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break
