""" 

   BẪY 1: NHẬP TRÙNG MÃ CA CẤP CỨU TA SỬU DỤNG CHECK LẠI VỚI HÀM
   BẪY 2: NHẬP TRÙNG MÃ BỆNH NHÂN => NẾU TRÙNG THÌ THÔNG BÁO ĐÃ TỒN TÀI BỆNH NHÂN ĐÓ
   BẪY 3: MÃ BỆNH NHÂN KHÔNG TỒN TẠI => KHÔNG TÌM THẤY BỆNH NHÂN MÃ BN999 !
"""
LINE = "-"*83
blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]
def find_patient_id_patient_list(patients_list, id_wanna_find):
    return next((i for i, value in enumerate(patients_list) if value.split("-")[0].strip() == id_wanna_find), -1)
def check_is_empty(patients_list):
    if not patients_list:
        return True
    return False
def check_is_a_number(numer):
    """
    HÀM ĐỂ CHECK NHẬN CÓ THỂ LÀ SOOS HAY KHÔNG !
    INPUT: BIẾN CẦN CHECK 
    OUTPUT: TRẢ VỀ BIẾN ĐÓ ĐƯỢC ÉP THÀNH INT HOẶC CÓ THỂ LÀ FALSE
    """
    try:
        if(check_is_empty_word(numer)):
            return False
        numer = int(numer)
        return numer
    except:
        return False
def check_is_empty_word(words):
    """ 
    HÀM ĐỂ CHECK XEM CÓ THẺ CHỮ CÓ ĐỂ TRỐNG KHÔNG !
    INPUT: CHỮ CẦN MUỐN CHECK
    OUTPUT: TRUE HOẶC LÀ FALSE NẾU SAI
    """
    if(words.isspace() or not words):
        return True
    return False 

def split_word_to_list(words):
    return words.strip().split("-")

def display_inventory(inventory):
    """ 
        HÀM ĐỂ HIỆN DANH SÁCH BỆNH NHÂN hiến máu
        INPUT: DANH SÁCH BỆNH NHÂN HIẾN MÁU
        OUTPUT: CÓ THỂ IN RA THEO BẢNG HOẶC IN LÀ KHOOGN CÓ BỆNH NHÂN NÀO
    """
    if(check_is_empty(inventory)):
        print("Kho máu hiện chưa có túi máu nào. !")
    else:
        sum_ml = 0
        print(" DANH SÁCH KHO MÁU ".center(83, "-"))
        print(f"{"MÃ TÚI":<10}  | {"NGƯỜI HIẾN":30} | {"NHÓM MÁU":<10} | {"THỂ TÍCH":<10} | {"NGÀY HẾT HẠN":<20}")
        print(LINE)
        for i, value in enumerate(inventory):
            some = split_word_to_list(value)
            if(len(some) == 6):
                some[2] += "-"
                some.pop(3)
            sum_ml += int(some[3])
            print(f"[{some[0] + "]":<10} | {some[1]:<30} | {some[2]:<10} | {some[3] + "ml":<10} | {some[4]:<20} ")
        print(LINE)
        print(f"Tổng thể tích máu trong kho: {sum_ml} ml")
def add_blood_bag(inventory):
    """ 
        HÀM THÊM TÚI MÁU MỚI VÀO DANH SÁCH
        INPUT: NHẬP DANH SÁCH MÁU
        OUTPUT: THÔNG BÁO THÊM THÀNH CÔNG
    """
    print(" TIẾP NHẬN BỆNH NHÂN MỚI ".center(83, "-"))
    while True: 
        blood_code = input("Vui lòng nhập mã túi máU MỚI: ").upper()
        if(check_is_empty_word(blood_code)):
            print("Mã bệnh nhân không được trống !")
            continue
        if(find_patient_id_patient_list(inventory, blood_code) != -1):
            print("Mã TÚI đã tồn tại tỏng hệ thống ! vui lòng kiểm tra lại !")
            continue 
        break 
    while True:
        patient_name = input("Vui lòng nhập tên người hiến: ").title()
        if(check_is_empty_word(patient_name)):
            print("Tên người hiến không được để trống !")
            continue 
        break 
    while True:
        blood_type = input("Vui lòng nhập nhóm máu: ").strip().upper()
        if(check_is_empty_word(blood_type)):
            print("Nhóm máu không được để trống !")
            continue 
        if(blood_type not in ["A+", "A-", "B+", "B-", "AB-", "AB+", "O+", "O-"]):
            print("Vui lòng nhập nhóm máu phù hợp ;-;")
            continue 
        break 
    while True:
        try:
            militer_input = int(input("Vui lòng nhập thể tích: "))
        except ValueError:
            print("Thể tích không đúng với dữ liệu")
            continue
        if(militer_input < 0):
            print("thể thích không được nhỏ hơn 0 !")
            continue        
        break
    while True:
        day_end = input("Vui lòng nhập ngày hết hạn (DD/MM/YYYY): ").strip()
        if(check_is_empty_word(day_end)):
            print("Ngày hết hạn không được để trống !")
            continue 
        break
    inventory.append(f"{blood_code.strip()}-{patient_name.strip()}-{blood_type}-{militer_input}-{day_end}")
    print(
        f"Thành công: Đã nhập túi máu {blood_code} vào kho ! \n"
        "Sau khi chuẩn hóa, dữ liệu được lưu là: \n"
        f"{blood_code.strip()}-{patient_name.strip()}-{blood_type}-{militer_input}-{day_end}"
        )
    print("Tiếp nhận ca cấp cứu mới thành công !")

def update_expiry(inventory):
    """ 
    HÀM ĐỂ CẬP NHẬT LẠI THỜI GIAN HẾT HẠN CỦA TÚI MÁU VÀ CÓ FORMAT LẠI 
    INPUT: DANH SÁCH MÁU
    OUTPUT: THAY ĐỔI ĐƯỢC TÚI MÁU
    """
    print(" GIA HẠN / SỬA NGÀY HẾT HẠN ".center(83, "-"))
    while True: 
        blood_code = input("Vui lòng nhập mã túi máu muốn được gia hạn: ").upper()
        if(check_is_empty_word(blood_code)):
            print("Mã máu không được trống !")
            continue
        if(find_patient_id_patient_list(inventory, blood_code) == -1):
            print("Mã TÚI đã tồn tại tỏng hệ thống ! vui lòng kiểm tra lại !")
            continue 
        break
    
    find_index = find_patient_id_patient_list(inventory, blood_code)
    while True:
        new_day_end = input("Vui lòng nhập ngày hết hạn (DD/MM/YYYY): ").strip()
        if(check_is_empty_word(new_day_end)):
            print("Ngày hết hạn không được để trống !")
            continue 
        break
    curent_part = inventory[find_index].split("-")
    if (len(curent_part) == 6):
        curent_part[2] += "-"
        curent_part.pop(3)
    result  = "-".join([curent_part[0], curent_part[1], curent_part[2],curent_part[3], new_day_end])
    inventory[find_index] = result
    print("Đã cập nhật bệnh thành công !") 
    print(f"Dữ liệu mới được lưu: \n{result}")

def remove_blood_bag(inventory):
    print(" XUẤT / HỦY TÚI MÀU ".center(83, "-"))
    while True: 
        blood_code = input("Vui lòng nhập mã bệnh nhân: ").upper()
        if(check_is_empty_word(blood_code)):
            print("Mã máu không được trống !")
            continue
        if(find_patient_id_patient_list(inventory, blood_code) == -1):
            print("Mã máu không tồn tại !")
            continue 
        break
    find_index = find_patient_id_patient_list(inventory, blood_code)
    while True:
        yes_or_no = input("Bạn có muốn xóa bệnh nhân này (Y - N): ").strip().upper()
        if(not yes_or_no):
            print("Không được để trống !")
            continue 
        if(yes_or_no not in ["Y", "N"]):
            print("Bạn chỉ được nhập Y cho Yes, N cho No !")
            continue 
        break 
    if(yes_or_no == "Y"):
        inventory.pop(find_index)
        print(f"Thành công: Đã xuất túi {blood_code} ra khỏi kho")
    else:
        print("Đã hủy hoàn tác xóa !")
def show_menu():
    """ 
    HÀM HIỆN MENU CHO NGƯỜI DÙNG
    INPUT: KHÔNG CÓ
    OUTPUT: HIỆN MENU CHO NGƯỜI DÙNG ĐỂ NHẬP
    """
    return (input(
        f"==== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ====\n"
        f"[1]. Xem dánh sách túi máu trong kho \n"
        f"[2]. Nhập túi máu mới \n"
        f"[3]. Gia hạn / sửa ngày hết hạn \n"
        f"[4]. Xuất / Hủy túi máu \n"
        f"[5]. Thoát chương trình \n"
        f"===========================================\n"
        f">>> Nhập lựa chọn của bạn: "
        ))
def main():
    """ 
    HÀM THỰC HIỆN CHÍNH THỨC
    INPUT: KHÔNG
    OUTPUT: KHÔNG 
    """
    while True:
        choose = check_is_a_number(show_menu())
        if(not choose):
            print()
            print("Lựa chọn không phù hợp")
            print()
            continue 
        match choose:
            case 1:
                print()
                display_inventory(inventory=blood_inventory)
                print()
            case 2:
                print()
                add_blood_bag(inventory=blood_inventory)
                print()
            case 3:
                print()
                update_expiry(inventory=blood_inventory)
                print()
            case 4:
                print()
                remove_blood_bag(inventory=blood_inventory)
                print()
            case 5:
                print()
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                print()
                break 
            case _:
                print("Lựa chọn không phù hợp !")    
            
if __name__ == "__main__":
    main()