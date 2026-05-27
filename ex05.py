tong_doanh_thu = 0
tong_so_hoa_don = 0
so_hoa_don_lon = 0

while True:
    lua_chon = input("Bạn có muốn nhập hóa đơn không? Nhấn K/k để dừng, phím khác để tiếp tục: ")

    if lua_chon == "K" or lua_chon == "k":
        break

    hoa_don = int(input("Nhập giá trị hóa đơn: "))

    tong_doanh_thu += hoa_don
    tong_so_hoa_don += 1

    if hoa_don >= 1000000:
        so_hoa_don_lon += 1

print("\n===== BÁO CÁO TỔNG KẾT CA =====")
print("Tổng doanh thu:", tong_doanh_thu, "VND")
print("Tổng số hóa đơn:", tong_so_hoa_don)

if tong_so_hoa_don > 0:
    ty_le_hoa_don_lon = so_hoa_don_lon / tong_so_hoa_don * 100
else:
    ty_le_hoa_don_lon = 0

print("Tỷ lệ hóa đơn lớn:", ty_le_hoa_don_lon, "%")