import json
import os

file = "data.json"

if os.path.exists(file):
    f = open(file, "r", encoding="utf-8")
    ds_sv = json.load(f)
    f.close()
else:
    ds_sv = []


def luu_file():
    f = open(file, "w", encoding="utf-8")
    json.dump(ds_sv, f, ensure_ascii=False, indent=4)
    f.close()


def tinh_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(tb):
    if tb < 5:
        return "Yếu"
    elif tb < 7:
        return "Trung Bình"
    elif tb < 8:
        return "Khá"
    else:
        return "Giỏi"


while True:

    print("\n===== QUẢN LÝ SINH VIÊN =====")
    print("1. Hiển thị danh sách")
    print("2. Thêm sinh viên")
    print("3. Cập nhật sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách")
    print("7. Thống kê điểm TB")
    print("8. Sinh viên cao nhất / thấp nhất")
    print("9. Phân loại học lực")
    print("0. Thoát")

    chon = input("Nhập lựa chọn: ")

    if chon == "1":

        if len(ds_sv) == 0:
            print("Danh sách trống")
        else:
            print("\nMã SV\tTên\t\tToán\tLý\tHóa\tTB\tXếp loại")

            for sv in ds_sv:
                print(
                    sv["id"], "\t",
                    sv["ten"], "\t",
                    sv["diem_toan"], "\t",
                    sv["diem_ly"], "\t",
                    sv["diem_hoa"], "\t",
                    sv["diem_tb"], "\t",
                    sv["xep_loai"]
                )

    elif chon == "2":

        ma = input("Nhập mã SV: ")

        trung = False

        for sv in ds_sv:
            if sv["id"] == ma:
                trung = True

        if trung:
            print("Mã sinh viên đã tồn tại")
        else:
            ten = input("Nhập tên: ")

            toan = float(input("Nhập điểm Toán: "))
            ly = float(input("Nhập điểm Lý: "))
            hoa = float(input("Nhập điểm Hóa: "))

            if (0 <= toan <= 10 and
                0 <= ly <= 10 and
                0 <= hoa <= 10):

                tb = tinh_tb(toan, ly, hoa)

                sv = {
                    "id": ma,
                    "ten": ten,
                    "diem_toan": toan,
                    "diem_ly": ly,
                    "diem_hoa": hoa,
                    "diem_tb": tb,
                    "xep_loai": xep_loai(tb)
                }

                ds_sv.append(sv)
                luu_file()

                print("Thêm thành công")
            else:
                print("Điểm phải từ 0 đến 10")

    elif chon == "3":

        ma = input("Nhập mã SV cần sửa: ")

        tim = False

        for sv in ds_sv:

            if sv["id"] == ma:

                tim = True

                sv["diem_toan"] = float(input("Điểm Toán mới: "))
                sv["diem_ly"] = float(input("Điểm Lý mới: "))
                sv["diem_hoa"] = float(input("Điểm Hóa mới: "))

                sv["diem_tb"] = tinh_tb(
                    sv["diem_toan"],
                    sv["diem_ly"],
                    sv["diem_hoa"]
                )

                sv["xep_loai"] = xep_loai(sv["diem_tb"])

                luu_file()

                print("Cập nhật thành công")

        if tim == False:
            print("Không tìm thấy sinh viên")

    elif chon == "4":

        ma = input("Nhập mã SV cần xóa: ")

        tim = False

        for sv in ds_sv:

            if sv["id"] == ma:

                tim = True

                xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

                if xac_nhan.lower() == "y":
                    ds_sv.remove(sv)
                    luu_file()
                    print("Đã xóa")
                else:
                    print("Hủy xóa")

                break

        if tim == False:
            print("Không tìm thấy sinh viên")

    elif chon == "5":

        tu_khoa = input("Nhập tên hoặc mã SV: ").lower()

        tim_thay = False

        for sv in ds_sv:

            if (tu_khoa in sv["id"].lower()
                    or tu_khoa in sv["ten"].lower()):

                tim_thay = True

                print(
                    sv["id"],
                    sv["ten"],
                    sv["diem_tb"],
                    sv["xep_loai"]
                )

        if tim_thay == False:
            print("Không tìm thấy")

    elif chon == "6":

        print("1. Sắp xếp theo điểm TB giảm dần")
        print("2. Sắp xếp theo tên A-Z")

        lua_chon = input("Chọn: ")

        if lua_chon == "1":

            ds_sv.sort(
                key=lambda sv: sv["diem_tb"],
                reverse=True
            )

            print("Đã sắp xếp")

        elif lua_chon == "2":

            ds_sv.sort(
                key=lambda sv: sv["ten"]
            )

            print("Đã sắp xếp")

        luu_file()

    elif chon == "7":

        gioi = 0
        kha = 0
        tb = 0
        yeu = 0

        for sv in ds_sv:

            if sv["xep_loai"] == "Giỏi":
                gioi += 1

            elif sv["xep_loai"] == "Khá":
                kha += 1

            elif sv["xep_loai"] == "Trung Bình":
                tb += 1

            else:
                yeu += 1

        print("Giỏi:", gioi)
        print("Khá:", kha)
        print("Trung Bình:", tb)
        print("Yếu:", yeu)

    elif chon == "8":

        if len(ds_sv) > 0:

            max_tb = ds_sv[0]["diem_tb"]
            min_tb = ds_sv[0]["diem_tb"]

            for sv in ds_sv:

                if sv["diem_tb"] > max_tb:
                    max_tb = sv["diem_tb"]

                if sv["diem_tb"] < min_tb:
                    min_tb = sv["diem_tb"]

            print("\nSinh viên điểm cao nhất:")

            for sv in ds_sv:
                if sv["diem_tb"] == max_tb:
                    print(sv["id"], sv["ten"], sv["diem_tb"])

            print("\nSinh viên điểm thấp nhất:")

            for sv in ds_sv:
                if sv["diem_tb"] == min_tb:
                    print(sv["id"], sv["ten"], sv["diem_tb"])

    elif chon == "9":

        for sv in ds_sv:
            print(
                sv["id"],
                "-",
                sv["ten"],
                "-",
                sv["xep_loai"]
            )

    elif chon == "0":

        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")