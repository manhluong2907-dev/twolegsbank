lop = [
    {"msv": "001", "ten": "An", "diem": 9.0},
    {"msv": "002", "ten": "Bình", "diem": 8.5}]
def them_sv():
    print("them svien moi")
    msv = input("msv:")
    ten = input("ten:")
    diem = input("diem:")
    sv_moi = {"msv": msv, "ten": ten, "diem": diem}
    lop.append(sv_moi)
    print("=> Đã thêm sinh viên thành công!")
def tim_sv():
    print("tim svien")
    tim_kiem = input("nhap msv:")
    for svien in lop:
        if svien["msv"] == tim_kiem:
            print(f"ket qua:{svien['ten']}")
            return
    print("khong co svien nay")
def hien_thi():
    for i, sv in enumerate(lop, start = 1):
        print(f"{i}. [MSV: {sv['msv']}] - {sv['ten']}: {sv['diem']} điểm")
while True:
    print("\n========= MENU QUẢN LÝ =========")
    print("1. Thêm sinh viên")
    print("2. Tìm kiếm sinh viên")
    print("3. Hiển thị tất cả điểm số")
    print("4. Thoát")
    
    lua_chon = input("Chọn chức năng (1-4): ")
    
    if lua_chon == '1':
        them_sv()
    elif lua_chon == '2':
        tim_sv()
    elif lua_chon == '3':
        hien_thi()
    elif lua_chon == '4':
        print("Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại.")
